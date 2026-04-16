---
name: fatsecret
description: FatSecret nutrition API integration for food search, nutritional lookup, barcode scanning, recipe search, and food diary logging. Use when user needs to find nutritional information for foods, search the food database, scan product barcodes, look up calories/macros/micronutrients, search for healthy recipes, or log meals to their FatSecret diary.
metadata:
  credentials:
    required:
      - name: FATSECRET_CONSUMER_KEY
        description: FatSecret API Consumer Key (get from platform.fatsecret.com)
      - name: FATSECRET_CONSUMER_SECRET
        description: FatSecret API Consumer Secret
    optional:
      - name: FATSECRET_PROXY
        description: SOCKS5 proxy URL if FatSecret requires IP whitelisting (e.g., socks5://127.0.0.1:1080)
      - name: FATSECRET_CONFIG_DIR
        description: Custom config directory (default ~/.config/fatsecret). Use for persistent storage in containers.
---

# FatSecret Nutrition API

Complete integration with FatSecret for food data lookup AND diary logging.

## ⚠️ Authentication Methods

This skill supports **two authentication methods** for different use cases:

| Method | Use Case | User Login Required | Capabilities |
|--------|----------|---------------------|--------------|
| **OAuth2** (client_credentials) | Read-only access | ❌ No | Food search, barcode lookup, recipes |
| **OAuth1** (3-legged) | Full access | ✅ Yes (one-time PIN) | All above + diary logging |

### Which to use?
- **Just searching foods?** → OAuth2 (simpler, no user login)
- **Logging to user's diary?** → OAuth1 (requires user authorization)

## 🚀 Quick Start

### 1. Get API Credentials
1. Go to https://platform.fatsecret.com
2. Register an application
3. Copy your **Consumer Key** and **Consumer Secret**

### 2. Save Credentials
```bash
mkdir -p ~/.config/fatsecret
cat > ~/.config/fatsecret/config.json << EOF
{
  "consumer_key": "YOUR_CONSUMER_KEY",
  "consumer_secret": "YOUR_CONSUMER_SECRET"
}
EOF
```

### 3. Install Dependencies
```bash
cd /path/to/fatsecret-skill
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4a. For Read-Only (OAuth2) - No user login needed
```bash
# Search works immediately
./scripts/fatsecret-cli.sh search "chicken breast"
```

### 4b. For Diary Logging (OAuth1) - One-time user authorization
```bash
# Run authentication flow
./scripts/fatsecret-cli.sh auth

# Follow prompts:
# 1. Visit the authorization URL
# 2. Log in with FatSecret account
# 3. Authorize the app
# 4. Enter the PIN shown

# Now you can log foods
./scripts/fatsecret-cli.sh quick egg 3 Breakfast
```

## 📋 CLI Commands

| Command | Auth Required | Description |
|---------|---------------|-------------|
| `search <query>` | OAuth2 | Search foods |
| `barcode <code>` | OAuth2 | Barcode lookup |
| `recipes <query>` | OAuth2 | Search recipes |
| `auth` | - | Run OAuth1 authentication |
| `log` | OAuth1 | Add food to diary (interactive) |
| `quick <food> [qty] [meal]` | OAuth1 | Quick log to diary |

## 🤖 Agent Integration

### For OpenClaw Agents

```python
from scripts.fatsecret_agent_helper import (
    get_authentication_flow,
    complete_authentication_flow,
    save_user_credentials
)

# Check authentication status
state = get_authentication_flow()

if state["status"] == "need_credentials":
    # Ask user for Consumer Key/Secret
    # Save with: save_user_credentials(key, secret)
    pass

elif state["status"] == "need_authorization":
    # Show authorization URL to user
    url = state["authorization_url"]
    # User visits URL, authorizes, gets PIN
    # Complete with: complete_authentication_flow(pin)
    pass

elif state["status"] == "already_authenticated":
    # Ready to use diary functions
    from scripts.fatsecret_diary_simple import quick_log
    quick_log("egg", quantity=3, meal="Breakfast")
```

### Agent Helper Functions

| Function | Description |
|----------|-------------|
| `get_authentication_flow()` | Check status, returns next step |
| `save_user_credentials(key, secret)` | Save API credentials |
| `complete_authentication_flow(pin)` | Complete OAuth1 with PIN |
| `quick_log(food, qty, meal)` | Log food to diary |
| `log_food(food_id, serving_id, grams_or_ml, meal, name)` | Precise logging |
| `search_food(query, tokens)` | Search foods |

### ⚠️ IMPORTANT: How `grams_or_ml` Works

The `grams_or_ml` parameter (called `number_of_units` in FatSecret API) is the **ACTUAL amount**, not a multiplier!

```python
# ❌ WRONG - This logs only 1.56 grams (7 kcal)!
log_food(food_id, serving_100g_id, 1.56, "Breakfast", "Cookies")

# ✅ CORRECT - This logs 156 grams (741 kcal)
log_food(food_id, serving_100g_id, 156, "Breakfast", "Cookies")
```

**Examples:**
| What you want | Serving type | grams_or_ml value |
|---------------|--------------|-------------------|
| 156g of cookies | "100g" serving | `156` |
| 200ml of milk | "100ml" serving | `200` |
| 3 eggs | "1 large egg" serving | `3` |
| 2 slices of bread | "1 slice" serving | `2` |

## 🔐 Credential Storage

All credentials and tokens are stored locally:

| File | Contents | Created By |
|------|----------|------------|
| `$CONFIG_DIR/config.json` | Consumer Key/Secret | User (manual) |
| `$CONFIG_DIR/oauth1_access_tokens.json` | OAuth1 access tokens | `auth` command |
| `$CONFIG_DIR/token.json` | OAuth2 token (auto-refreshed) | OAuth2 client |

Where `$CONFIG_DIR` is `~/.config/fatsecret` by default, or the value of `FATSECRET_CONFIG_DIR` if set.

**To revoke access:** Delete the config folder and revoke app access from your FatSecret account settings.

### 🐳 Container/Docker Environments

In containerized environments (Docker, OpenClaw sandbox), `~/.config/` may not persist across restarts. Use `FATSECRET_CONFIG_DIR` to point to a persistent volume:

```bash
# Set env var to persistent directory
export FATSECRET_CONFIG_DIR="/home/node/clawd/config/fatsecret"

# Or prefix commands
FATSECRET_CONFIG_DIR="/persistent/path" ./scripts/fatsecret-cli.sh auth
```

**OpenClaw example** - add to your shell init or AGENTS.md:
```bash
export FATSECRET_CONFIG_DIR="/home/node/clawd/config/fatsecret"
```

## 🌐 Proxy Configuration (Optional)

Some FatSecret API plans require IP whitelisting. If needed, set a proxy:

```bash
# Environment variable
export FATSECRET_PROXY="socks5://127.0.0.1:1080"

# Or in config.json
{
  "consumer_key": "...",
  "consumer_secret": "...",
  "proxy": "socks5://127.0.0.1:1080"
}
```

**If you don't need a proxy:** The skill works without it. Proxy is only required if FatSecret blocks your IP.

## 🌍 Open Food Facts (Alternative)

For European products, use the free Open Food Facts API (no authentication):

```python
from scripts.openfoodfacts_client import OpenFoodFactsClient

off = OpenFoodFactsClient(country="it")
products = off.search("barilla")
product = off.get_product("8076800105735")  # Barcode
```

## 📁 File Structure

```
fatsecret/
├── SKILL.md                      # This documentation
├── README.md                     # GitHub/ClawHub readme
├── requirements.txt              # Python: requests, requests[socks]
├── scripts/
│   ├── fatsecret-cli.sh          # Main CLI (bash wrapper)
│   ├── fatsecret_auth.py         # OAuth1 3-legged authentication
│   ├── fatsecret_agent_helper.py # Helper functions for agents
│   ├── fatsecret_diary_simple.py # Diary logging (OAuth1)
│   ├── fatsecret_client.py       # OAuth2 client (read-only)
│   └── openfoodfacts_client.py   # Open Food Facts client
└── examples/
    └── agent_usage_example.py    # Agent integration example
```

## ⚠️ Security Notes

1. **Credentials are stored locally** in `~/.config/fatsecret/`
2. **OAuth1 tokens don't expire** unless you revoke them
3. **OAuth1 grants full access** to your FatSecret diary (read + write)
4. **To uninstall safely:** Delete `~/.config/fatsecret/` and revoke app from FatSecret account

## 🔗 References

- FatSecret API: https://platform.fatsecret.com/docs
- OAuth1 Guide: https://platform.fatsecret.com/docs/guides/authentication/oauth1/three-legged
- Open Food Facts: https://wiki.openfoodfacts.org/API
## Changelog

### v1.0.1 (2026-02-20)
- Fixed OAuth2 client - now uses OAuth1 for all operations (food search + diary)
- Unified authentication: single OAuth1 flow works for both read and write operations
- Removed broken OAuth2 implementation

## [Additional Markdown]

### README.md

# FatSecret Skill for OpenClaw

Complete FatSecret nutrition API integration with food search, barcode lookup, recipes, and **diary logging**.

## ✨ Features

- 🔍 **Food Search** - Search FatSecret's extensive database
- 📦 **Barcode Lookup** - Scan product barcodes
- 🍳 **Recipe Search** - Find healthy recipes
- 📝 **Diary Logging** - Log meals to your FatSecret account
- 🤖 **Agent Ready** - Helper functions for OpenClaw agents
- 🇪🇺 **Open Food Facts** - European product database (free, no auth)

## 🔐 Authentication

| Method | Use Case | User Login |
|--------|----------|------------|
| OAuth2 | Read-only (search, barcode) | ❌ No |
| OAuth1 | Full access (+ diary logging) | ✅ Yes (one-time) |

## ⚡ Quick Start

### 1. Install
```bash
clawhub install fatsecret
cd skills/fatsecret
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure
Get credentials from https://platform.fatsecret.com

```bash
mkdir -p ~/.config/fatsecret
cat > ~/.config/fatsecret/config.json << EOF
{
  "consumer_key": "YOUR_KEY",
  "consumer_secret": "YOUR_SECRET"
}
EOF
```

### 3. Use

**Search (works immediately):**
```bash
./scripts/fatsecret-cli.sh search "chicken breast"
```

**Diary logging (requires one-time auth):**
```bash
./scripts/fatsecret-cli.sh auth  # Follow prompts
./scripts/fatsecret-cli.sh quick egg 3 Breakfast
```

## 📋 CLI Commands

```bash
./scripts/fatsecret-cli.sh search "oatmeal"     # Search foods
./scripts/fatsecret-cli.sh barcode 0041270003490 # Barcode lookup
./scripts/fatsecret-cli.sh recipes "low carb"   # Recipe search
./scripts/fatsecret-cli.sh auth                  # OAuth1 setup
./scripts/fatsecret-cli.sh log                   # Interactive diary
./scripts/fatsecret-cli.sh quick egg 3 Breakfast # Quick log
```

## 🤖 Agent Integration

```python
from scripts.fatsecret_agent_helper import (
    get_authentication_flow,
    save_user_credentials,
    complete_authentication_flow
)
from scripts.fatsecret_diary_simple import quick_log

# Check status
state = get_authentication_flow()

# Handle authentication flow
if state["status"] == "need_credentials":
    save_user_credentials(consumer_key, consumer_secret)
elif state["status"] == "need_authorization":
    # Show state["authorization_url"] to user, get PIN
    complete_authentication_flow(pin)

# Log food
quick_log("egg", quantity=3, meal="Breakfast")
```

## 🔧 Optional: Proxy Setup

Only needed if FatSecret blocks your IP:

```bash
export FATSECRET_PROXY="socks5://127.0.0.1:1080"
```

## 🐳 Container Environments

In Docker/containers, `~/.config/` may not persist. Use `FATSECRET_CONFIG_DIR`:

```bash
export FATSECRET_CONFIG_DIR="/persistent/path/fatsecret"
```

## 📁 Files

All stored in `$FATSECRET_CONFIG_DIR` (default: `~/.config/fatsecret`):

- `config.json` - Your API credentials
- `oauth1_access_tokens.json` - OAuth1 tokens (after auth)
- `token.json` - OAuth2 token (auto-refreshed)

**To uninstall:** Delete the config folder and revoke app from FatSecret account.

## 📄 License

MIT

## 🔗 Links

- [FatSecret API](https://platform.fatsecret.com)
- [Open Food Facts](https://openfoodfacts.org)

### references/api.md

# FatSecret API Reference

## Authentication

FatSecret uses OAuth1 for authentication. Required credentials:
- `consumer_key`: Your API consumer key
- `consumer_secret`: Your API consumer secret

Get credentials at: https://platform.fatsecret.com/register

## Configuration

Store credentials in `$CONFIG_DIR/config.json`:
```json
{
  "consumer_key": "your_key_here",
  "consumer_secret": "your_secret_here"
}
```

Where `$CONFIG_DIR` is:
- Default: `~/.config/fatsecret/`
- Or set `FATSECRET_CONFIG_DIR` env var (recommended for containers)

## API Methods

### Food Search & Lookup

#### foods.search
Search foods by keyword.

Parameters:
- `search_expression`: Search query (required)
- `page_number`: Page index, 0-based (default: 0)
- `max_results`: Results per page, max 50 (default: 20)

Response contains `foods.food[]` array with:
- `food_id`: Unique identifier
- `food_name`: Name
- `brand_name`: Brand (if applicable)
- `food_type`: "Brand" or "Generic"
- `food_description`: Brief nutrition summary

#### food.get.v4
Get detailed food information.

Parameters:
- `food_id`: FatSecret food ID (required)

Response contains `food` object with:
- Basic info (name, brand, type)
- `servings.serving[]`: Array of serving sizes with full nutrition data

Serving nutrition fields:
- `calories`, `protein`, `carbohydrate`, `fat`
- `saturated_fat`, `polyunsaturated_fat`, `monounsaturated_fat`
- `cholesterol`, `sodium`, `potassium`
- `fiber`, `sugar`
- `vitamin_a`, `vitamin_c`, `calcium`, `iron`

#### food.find_id_for_barcode
Lookup food by UPC/EAN barcode.

Parameters:
- `barcode`: Product barcode (required)

Response contains `food_id.value` with the food ID.

#### foods.autocomplete
Get search suggestions.

Parameters:
- `expression`: Partial search term
- `max_results`: Max suggestions (default: 10)

### Recipe Methods

#### recipes.search.v3
Search recipes.

Parameters:
- `search_expression`: Search query
- `page_number`: Page index
- `max_results`: Results per page

#### recipe.get.v2
Get recipe details.

Parameters:
- `recipe_id`: Recipe ID

Response includes ingredients, directions, and nutrition.

## Rate Limits

- Basic tier: 5,000 calls/day
- Premier tier: Unlimited

## Error Codes

| Code | Meaning |
|------|---------|
| 2 | Missing required parameter |
| 3 | Invalid parameter value |
| 4 | Invalid API method |
| 5 | Invalid consumer key |
| 8 | Invalid signature |
| 9 | Rate limit exceeded |
| 106 | Food/barcode not found |
| 107 | Recipe not found |

## Regional Data

Basic tier: US dataset only
Premier tier: 56+ countries including Italy (IT)

To request Italian data, add `region=IT` parameter (Premier only).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "f-liva",
  "slug": "fatsecret",
  "displayName": "Fatsecret",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771603004728,
    "commit": "https://github.com/openclaw/skills/commit/b349f6bd9f617dac01457ca464bdc4907e1b275e"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1771496711059,
      "commit": "https://github.com/openclaw/skills/commit/f2d5fb18b11c970b3f68818f290f8c22052a0e34"
    }
  ]
}
```

### examples/agent_usage_example.py

```python
#!/usr/bin/env python3
"""
Example of how an OpenClaw agent uses the FatSecret skill.
This shows the complete user interaction flow.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.fatsecret_agent_helper import (
    get_authentication_flow,
    complete_authentication_flow,
    save_user_credentials
)
from scripts.fatsecret_diary_simple import quick_log, load_tokens

class FatSecretAgent:
    """Example agent using FatSecret skill."""
    
    def __init__(self):
        self.user_id = None
        self.state = "initial"
    
    def send_message(self, message: str):
        """Simulate sending message to user."""
        print(f"🤖 AGENT → {message}")
    
    def get_user_input(self, prompt: str) -> str:
        """Simulate receiving user input."""
        print(f"👤 USER ← {prompt}")
        # In a real agent, this would wait for user response
        # For this example, we simulate input
        if "PIN" in prompt:
            return "123456"  # Simulated PIN
        elif "Consumer Key" in prompt:
            return "77cf230fbbf54a1da062204d168faee3"  # Simulated key
        elif "Consumer Secret" in prompt:
            return "c48fa65779554fdbb3060a3a3684d4e0"  # Simulated secret
        else:
            return "simulated_input"
    
    async def handle_fatsecret_setup(self):
        """Handle complete FatSecret setup."""
        self.send_message("Starting FatSecret setup!")
        
        # Step 1: Check status
        self.send_message("Checking if you're already connected to FatSecret...")
        state = get_authentication_flow()
        
        if state["status"] == "already_authenticated":
            self.send_message(state["message"])
            self.send_message(state["test_result"]["message"])
            return True
        
        elif state["status"] == "need_credentials":
            self.send_message("I need your FatSecret credentials.")
            
            # Ask for consumer key
            consumer_key = await self.get_user_input("Enter Consumer Key:")
            
            # Ask for consumer secret
            consumer_secret = await self.get_user_input("Enter Consumer Secret:")
            
            # Save credentials
            self.send_message("Saving your credentials...")
            result = save_user_credentials(consumer_key, consumer_secret)
            
            if result["status"] != "success":
                self.send_message(result["message"])
                return False
            
            self.send_message("✅ Credentials saved!")
        
        # Step 2: Start OAuth1 authentication
        self.send_message("Starting OAuth1 authentication...")
        state = get_authentication_flow()
        
        if state["status"] == "need_authorization":
            self.send_message("You need to authorize the application:")
            self.send_message(f"🔗 Visit: {state['authorization_url']}")
            self.send_message("After authorizing, send me the PIN you see.")
            
            # Wait for PIN from user
            pin = await self.get_user_input("Enter the PIN from FatSecret:")
            
            # Complete authentication
            self.send_message("Completing authentication with the PIN...")
            result = complete_authentication_flow(pin)
            
            if result["status"] == "authenticated":
                self.send_message("✅ Authentication complete!")
                self.send_message(result["test_result"]["message"])
                return True
            else:
                self.send_message(f"❌ Error: {result['message']}")
                return False
        
        else:
            self.send_message(f"Unexpected status: {state['status']}")
            self.send_message(state["message"])
            return False
    
    async def log_breakfast(self):
        """Log standard breakfast."""
        self.send_message("Logging your standard breakfast to FatSecret...")
        
        try:
            # Use quick_log to add 3 eggs
            success = quick_log("egg", quantity=3, meal="Breakfast")
            
            if success:
                self.send_message("✅ Breakfast logged! 3 eggs added to diary.")
                
                # Show nutritional summary
                self.send_message("""
🍳 Breakfast summary:
• 3 eggs (Breakfast)
• Smoothie: banana + orange + kiwi + 15g chia + 40g oats

📊 Estimated total: 668 kcal
🥩 29g protein | 🍚 86g carbs | 🥑 23.5g fat
""")
                return True
            else:
                self.send_message("❌ Error logging breakfast.")
                return False
                
        except Exception as e:
            self.send_message(f"❌ Error: {type(e).__name__}: {e}")
            return False
    
    async def search_food(self, query: str):
        """Search for a food."""
        self.send_message(f"🔍 Searching: {query}")
        
        from scripts.fatsecret_diary_simple import load_tokens, search_food
        
        tokens = load_tokens()
        if not tokens:
            self.send_message("❌ Not authenticated. Run setup first.")
            return
        
        foods = search_food(query, tokens, max_results=3)
        
        if not foods:
            self.send_message("❌ No results found.")
            return
        
        self.send_message(f"📋 Found {len(foods)} results:")
        
        for i, food in enumerate(foods, 1):
            name = food.get("food_name", "Unknown")
            brand = food.get("brand_name", "")
            brand_str = f" ({brand})" if brand else ""
            food_id = food.get("food_id")
            
            self.send_message(f"{i}. {name}{brand_str} (ID: {food_id})")
    
    async def interactive_log(self):
        """Interactive mode for logging foods."""
        self.send_message("Starting interactive diary mode...")
        
        # Import here to avoid circular dependencies
        import subprocess
        import os
        
        script_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        script_path = os.path.join(script_dir, "scripts", "fatsecret_diary_simple.py")
        
        # Run interactive script
        result = subprocess.run(
            [sys.executable, script_path],
            cwd=script_dir,
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            self.send_message("✅ Operation complete!")
            # Could parse output to show to user
        else:
            self.send_message(f"❌ Error: {result.stderr}")

async def main():
    """Example complete flow."""
    agent = FatSecretAgent()
    
    print("="*60)
    print("EXAMPLE: Agent using FatSecret skill")
    print("="*60)
    
    # 1. Setup authentication
    print("\n1. 🔐 Authentication Setup")
    print("-"*40)
    success = await agent.handle_fatsecret_setup()
    
    if not success:
        print("❌ Setup failed.")
        return
    
    # 2. Log breakfast
    print("\n2. 🍳 Logging Breakfast")
    print("-"*40)
    await agent.log_breakfast()
    
    # 3. Search food
    print("\n3. 🔍 Searching Food")
    print("-"*40)
    await agent.search_food("chicken breast")
    
    # 4. Interactive mode
    print("\n4. 📝 Interactive Mode")
    print("-"*40)
    # await agent.interactive_log()  # Commented for example
    
    print("\n" + "="*60)
    print("✅ Example complete!")
    print("="*60)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

### requirements.txt

```text
pyfatsecret>=0.2.0
requests>=2.31.0
requests[socks]>=2.31.0
```

### scripts/fatsecret-cli.sh

```shell
#!/bin/bash
# CLI wrapper for FatSecret - Unified interface for all functions

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_PATH="$SCRIPT_DIR/../venv"
PYTHON_PATH="$VENV_PATH/bin/python3"

# Use persistent config directory (for containers/Docker)
export FATSECRET_CONFIG_DIR="${FATSECRET_CONFIG_DIR:-/home/node/clawd/config/fatsecret}"

# Activate virtual environment
source "$VENV_PATH/bin/activate"

# Help function
show_help() {
    echo "FatSecret CLI - Unified Interface"
    echo "=================================="
    echo ""
    echo "USAGE:"
    echo "  $0 <command> [arguments]"
    echo ""
    echo "COMMANDS:"
    echo "  auth           - OAuth1 authentication (first time)"
    echo "  search <query> - Search foods"
    echo "  log            - Add food to diary (interactive)"
    echo "  quick <name> [quantity] [meal] - Quick log"
    echo "  barcode <code> - Barcode lookup"
    echo "  recipes <query> - Search recipes"
    echo "  help           - Show this help"
    echo ""
    echo "EXAMPLES:"
    echo "  $0 auth"
    echo "  $0 search \"chicken breast\""
    echo "  $0 log"
    echo "  $0 quick egg 3 Breakfast"
    echo "  $0 barcode 0041270003490"
    echo ""
}

# Check if virtual environment exists
if [ ! -f "$PYTHON_PATH" ]; then
    echo "❌ Virtual environment not found!"
    echo "Run: cd $(dirname "$SCRIPT_DIR") && python3 -m venv venv"
    echo "Then: pip install -r requirements.txt"
    exit 1
fi

# Check arguments
if [ $# -eq 0 ]; then
    show_help
    deactivate
    exit 0
fi

COMMAND="$1"
shift

case "$COMMAND" in
    auth|authentication)
        echo "🔐 Starting OAuth1 authentication..."
        "$PYTHON_PATH" "$SCRIPT_DIR/fatsecret_auth.py"
        ;;
    
    search)
        if [ $# -eq 0 ]; then
            echo "❌ Specify a search query"
            echo "Example: $0 search \"chicken breast\""
            deactivate
            exit 1
        fi
        QUERY="$1"
        MAX_RESULTS="${2:-5}"
        echo "🔍 Searching: $QUERY"
        "$PYTHON_PATH" -c "
import sys
sys.path.insert(0, '$SCRIPT_DIR')
from fatsecret_diary_simple import load_tokens, search_food
tokens = load_tokens()
if tokens:
    foods = search_food('$QUERY', tokens, $MAX_RESULTS)
    if foods:
        for i, food in enumerate(foods, 1):
            name = food.get('food_name', 'Unknown')
            brand = food.get('brand_name', '')
            brand_str = f' ({brand})' if brand else ''
            print(f'{i}. {name}{brand_str} (ID: {food.get(\"food_id\")})')
    else:
        print('❌ No results found')
else:
    print('❌ Tokens not found. Run first: $0 auth')
"
        ;;
    
    log|diary)
        echo "📝 Interactive diary mode..."
        "$PYTHON_PATH" "$SCRIPT_DIR/fatsecret_diary_simple.py"
        ;;
    
    quick)
        if [ $# -eq 0 ]; then
            echo "❌ Specify a food"
            echo "Example: $0 quick egg 3 Breakfast"
            deactivate
            exit 1
        fi
        FOOD="$1"
        QUANTITY="${2:-1}"
        MEAL="${3:-Breakfast}"
        echo "⚡ Quick log: $QUANTITY x $FOOD ($MEAL)"
        "$PYTHON_PATH" "$SCRIPT_DIR/fatsecret_diary_simple.py" "$FOOD" "$QUANTITY" "$MEAL"
        ;;
    
    barcode)
        if [ $# -eq 0 ]; then
            echo "❌ Specify a barcode"
            echo "Example: $0 barcode 0041270003490"
            deactivate
            exit 1
        fi
        BARCODE="$1"
        echo "📦 Searching barcode: $BARCODE"
        "$PYTHON_PATH" -c "
import sys
sys.path.insert(0, '$SCRIPT_DIR')
from fatsecret_client import FatSecretClient
fs = FatSecretClient()
result = fs.search_foods('$BARCODE', search_type='barcode')
if result and 'foods' in result and 'food' in result['foods']:
    food = result['foods']['food']
    if isinstance(food, list):
        food = food[0]
    print(f'✅ Found: {food.get(\"food_name\")}')
    print(f'   Brand: {food.get(\"brand_name\", \"-\")}')
    print(f'   ID: {food.get(\"food_id\")}')
else:
    print('❌ Product not found')
"
        ;;
    
    recipes)
        if [ $# -eq 0 ]; then
            echo "❌ Specify a recipe query"
            echo "Example: $0 recipes \"low carb dinner\""
            deactivate
            exit 1
        fi
        QUERY="$1"
        echo "🍳 Searching recipes: $QUERY"
        "$PYTHON_PATH" -c "
import sys
sys.path.insert(0, '$SCRIPT_DIR')
from fatsecret_client import FatSecretClient
fs = FatSecretClient()
result = fs.search_recipes('$QUERY')
if result and 'recipes' in result and 'recipe' in result['recipes']:
    recipes = result['recipes']['recipe']
    if not isinstance(recipes, list):
        recipes = [recipes]
    for i, recipe in enumerate(recipes[:5], 1):
        name = recipe.get('recipe_name', 'Unknown')
        desc = recipe.get('recipe_description', '')[:100]
        print(f'{i}. {name}')
        if desc:
            print(f'   {desc}...')
else:
    print('❌ No recipes found')
"
        ;;
    
    help|--help|-h)
        show_help
        ;;
    
    *)
        echo "❌ Unknown command: $COMMAND"
        show_help
        ;;
esac

# Deactivate virtual environment
deactivate
```

### scripts/fatsecret_agent_helper.py

```python
#!/usr/bin/env python3
"""
Helper for OpenClaw agents to manage FatSecret flow automatically.
The agent uses these functions to guide the user through authentication.
"""

import json
import os
import sys
import time
import hashlib
import hmac
import base64
import urllib.parse
import requests
from typing import Dict, Optional, Tuple

# Configuration - use FATSECRET_CONFIG_DIR env var for persistent storage in containers
CONFIG_DIR = os.environ.get("FATSECRET_CONFIG_DIR", os.path.expanduser("~/.config/fatsecret"))
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")
TOKENS_FILE = os.path.join(CONFIG_DIR, "oauth1_access_tokens.json")

# OAuth1 URLs
REQUEST_TOKEN_URL = "https://authentication.fatsecret.com/oauth/request_token"
AUTHORIZE_URL = "https://authentication.fatsecret.com/oauth/authorize"
ACCESS_TOKEN_URL = "https://authentication.fatsecret.com/oauth/access_token"

# Proxy configuration (optional)
def get_proxies():
    """Get proxy configuration from environment or config file."""
    proxy_url = os.environ.get("FATSECRET_PROXY")
    if not proxy_url and os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE) as f:
                config = json.load(f)
                proxy_url = config.get("proxy")
        except:
            pass
    if proxy_url:
        return {"http": proxy_url, "https": proxy_url}
    return None  # No proxy by default

PROXIES = get_proxies()

class FatSecretAgentHelper:
    """Helper for agents to manage FatSecret authentication."""
    
    def __init__(self):
        self.consumer_key = None
        self.consumer_secret = None
        self.request_token = None
        self.request_token_secret = None
        self.access_token = None
        self.access_token_secret = None
        
    def save_credentials(self, consumer_key: str, consumer_secret: str) -> bool:
        """Save credentials provided by user."""
        try:
            os.makedirs(CONFIG_DIR, exist_ok=True)
            
            config = {
                "consumer_key": consumer_key,
                "consumer_secret": consumer_secret,
                "saved_at": time.time(),
                "saved_at_human": time.ctime()
            }
            
            with open(CONFIG_FILE, 'w') as f:
                json.dump(config, f, indent=2)
            
            self.consumer_key = consumer_key
            self.consumer_secret = consumer_secret
            
            print(f"✅ Credentials saved to: {CONFIG_FILE}")
            return True
            
        except Exception as e:
            print(f"❌ Error saving credentials: {e}")
            return False
    
    def load_credentials(self) -> bool:
        """Load saved credentials."""
        try:
            if not os.path.exists(CONFIG_FILE):
                return False
            
            with open(CONFIG_FILE) as f:
                config = json.load(f)
            
            self.consumer_key = config.get("consumer_key")
            self.consumer_secret = config.get("consumer_secret")
            
            if not self.consumer_key or not self.consumer_secret:
                return False
            
            return True
            
        except Exception as e:
            print(f"❌ Error loading credentials: {e}")
            return False
    
    def load_tokens(self) -> bool:
        """Load saved access tokens."""
        try:
            if not os.path.exists(TOKENS_FILE):
                return False
            
            with open(TOKENS_FILE) as f:
                tokens = json.load(f)
            
            self.access_token = tokens.get("access_token")
            self.access_token_secret = tokens.get("access_token_secret")
            self.consumer_key = tokens.get("consumer_key", self.consumer_key)
            self.consumer_secret = tokens.get("consumer_secret", self.consumer_secret)
            
            if not self.access_token or not self.access_token_secret:
                return False
            
            return True
            
        except Exception:
            return False
    
    def is_authenticated(self) -> bool:
        """Check if user is already authenticated."""
        return self.load_tokens()
    
    def start_authentication(self) -> Dict:
        """
        Start authentication flow.
        Returns a dict with status and required data.
        """
        # Check credentials
        if not self.load_credentials():
            return {
                "status": "need_credentials",
                "message": "FatSecret credentials not found. Please provide them."
            }
        
        # Get request token
        success, token, token_secret = self._get_request_token()
        if not success:
            return {
                "status": "error",
                "message": f"Error getting request token: {token}"  # token contains error message
            }
        
        self.request_token = token
        self.request_token_secret = token_secret
        
        # Generate authorization URL
        auth_url = f"{AUTHORIZE_URL}?oauth_token={token}"
        
        return {
            "status": "need_authorization",
            "message": "Visit the URL to authorize the app, then send me the PIN.",
            "authorization_url": auth_url,
            "request_token": token
        }
    
    def complete_authentication(self, pin: str) -> Dict:
        """
        Complete authentication with PIN provided by user.
        """
        if not self.request_token or not self.request_token_secret:
            return {
                "status": "error",
                "message": "Request token not found. Start authentication first."
            }
        
        # Get access token
        success, access_token, access_token_secret = self._get_access_token(pin)
        if not success:
            return {
                "status": "error",
                "message": f"Error getting access token: {access_token}"  # access_token contains error message
            }
        
        self.access_token = access_token
        self.access_token_secret = access_token_secret
        
        # Save tokens
        save_success = self._save_tokens(access_token, access_token_secret)
        
        return {
            "status": "authenticated" if save_success else "error",
            "message": "✅ Authentication complete! Tokens saved." if save_success else "❌ Error saving tokens.",
            "access_token": access_token,
            "access_token_secret": access_token_secret
        }
    
    def _make_oauth_request(self, method: str, url: str, params: Dict, token_secret: str = "") -> requests.Response:
        """Create an OAuth1 signed request."""
        # Add standard OAuth parameters
        oauth_params = {
            "oauth_consumer_key": self.consumer_key,
            "oauth_signature_method": "HMAC-SHA1",
            "oauth_timestamp": str(int(time.time())),
            "oauth_nonce": hashlib.md5(str(time.time()).encode()).hexdigest(),
            "oauth_version": "1.0"
        }
        
        # Add oauth_token if present
        if "oauth_token" in params:
            oauth_params["oauth_token"] = params["oauth_token"]
        
        # Combine all parameters
        all_params = {**params, **oauth_params}
        
        # Sort parameters
        sorted_params = sorted(all_params.items())
        
        # Create signature string
        parameter_string = "&".join([f"{k}={urllib.parse.quote(str(v), safe='')}" for k, v in sorted_params])
        base_string = f"{method}&{urllib.parse.quote(url, safe='')}&{urllib.parse.quote(parameter_string, safe='')}"
        
        # Calculate signature
        signing_key = f"{self.consumer_secret}&{token_secret}"
        signature = base64.b64encode(hmac.new(signing_key.encode(), base_string.encode(), hashlib.sha1).digest()).decode()
        
        # Add signature
        oauth_params["oauth_signature"] = signature
        
        # Create Authorization header
        auth_header = "OAuth " + ", ".join([f'{k}="{urllib.parse.quote(str(v), safe="")}"' for k, v in oauth_params.items()])
        
        headers = {
            "Authorization": auth_header,
            "Content-Type": "application/x-www-form-urlencoded"
        }
        
        # Make request
        if method == "GET":
            response = requests.get(url, params=params, headers=headers, proxies=PROXIES)
        else:  # POST
            response = requests.post(url, data=params, headers=headers, proxies=PROXIES)
        
        return response
    
    def _get_request_token(self) -> Tuple[bool, str, str]:
        """Get request token."""
        params = {
            "oauth_callback": "oob",
            "oauth_consumer_key": self.consumer_key
        }
        
        try:
            response = self._make_oauth_request("POST", REQUEST_TOKEN_URL, params, "")
            
            if response.status_code != 200:
                return False, f"HTTP {response.status_code}: {response.text}", ""
            
            # Parse response
            response_params = dict(urllib.parse.parse_qsl(response.text))
            oauth_token = response_params.get("oauth_token")
            oauth_token_secret = response_params.get("oauth_token_secret")
            
            if not oauth_token or not oauth_token_secret:
                return False, "Tokens not received in response", ""
            
            return True, oauth_token, oauth_token_secret
            
        except Exception as e:
            return False, f"Exception: {type(e).__name__}: {e}", ""
    
    def _get_access_token(self, pin: str) -> Tuple[bool, str, str]:
        """Get access token with PIN."""
        params = {
            "oauth_token": self.request_token,
            "oauth_verifier": pin,
            "oauth_consumer_key": self.consumer_key
        }
        
        try:
            response = self._make_oauth_request("GET", ACCESS_TOKEN_URL, params, self.request_token_secret)
            
            if response.status_code != 200:
                return False, f"HTTP {response.status_code}: {response.text}", ""
            
            # Parse response
            response_params = dict(urllib.parse.parse_qsl(response.text))
            access_token = response_params.get("oauth_token")
            access_token_secret = response_params.get("oauth_token_secret")
            
            if not access_token or not access_token_secret:
                return False, "Access tokens not received", ""
            
            return True, access_token, access_token_secret
            
        except Exception as e:
            return False, f"Exception: {type(e).__name__}: {e}", ""
    
    def _save_tokens(self, access_token: str, access_token_secret: str) -> bool:
        """Save access tokens."""
        try:
            os.makedirs(CONFIG_DIR, exist_ok=True)
            
            token_data = {
                "access_token": access_token,
                "access_token_secret": access_token_secret,
                "consumer_key": self.consumer_key,
                "consumer_secret": self.consumer_secret,
                "created": time.time(),
                "created_human": time.ctime()
            }
            
            with open(TOKENS_FILE, 'w') as f:
                json.dump(token_data, f, indent=2)
            
            return True
            
        except Exception as e:
            print(f"❌ Error saving tokens: {e}")
            return False
    
    def test_connection(self) -> Dict:
        """Test API connection with current tokens."""
        if not self.load_tokens():
            return {
                "status": "error",
                "message": "Tokens not found. Please authenticate first."
            }
        
        params = {
            "format": "json",
            "method": "foods.search",
            "search_expression": "apple",
            "max_results": "1",
            "oauth_token": self.access_token,
            "oauth_consumer_key": self.consumer_key
        }
        
        try:
            response = self._make_oauth_request("GET", "https://platform.fatsecret.com/rest/server.api", 
                                              params, self.access_token_secret)
            
            if response.status_code == 200:
                data = response.json()
                if "foods" in data and "food" in data["foods"]:
                    food = data["foods"]["food"]
                    if isinstance(food, list):
                        food = food[0]
                    food_name = food.get("food_name", "Unknown")
                    
                    return {
                        "status": "success",
                        "message": f"✅ Connection OK! Example: {food_name}"
                    }
            
            return {
                "status": "error",
                "message": f"❌ API Error: {response.status_code} - {response.text[:200]}"
            }
            
        except Exception as e:
            return {
                "status": "error",
                "message": f"❌ Exception: {type(e).__name__}: {e}"
            }

# Utility functions for agents
def get_authentication_flow() -> Dict:
    """
    Main function for agents - handles entire flow.
    Returns current status and required actions.
    """
    helper = FatSecretAgentHelper()
    
    # Check if already authenticated
    if helper.is_authenticated():
        test = helper.test_connection()
        if test["status"] == "success":
            return {
                "status": "already_authenticated",
                "message": "✅ Already connected to FatSecret!",
                "test_result": test
            }
        else:
            # Tokens invalid, need re-authentication
            return {
                "status": "need_reauthentication",
                "message": "Tokens invalid. New authentication required."
            }
    
    # Check credentials
    if not helper.load_credentials():
        return {
            "status": "need_credentials",
            "message": "I need your FatSecret credentials.",
            "instructions": """
Please provide:
1. Consumer Key
2. Consumer Secret

Get them from: https://platform.fatsecret.com
"""
        }
    
    # Start authentication
    return helper.start_authentication()

def complete_authentication_flow(pin: str) -> Dict:
    """Complete authentication with PIN."""
    helper = FatSecretAgentHelper()
    
    if not helper.load_credentials():
        return {
            "status": "error",
            "message": "Credentials not found. Please provide them first."
        }
    
    # Note: in a real agent, state should be maintained between calls
    # For simplicity, we assume start_authentication was called before
    
    result = helper.complete_authentication(pin)
    
    if result["status"] == "authenticated":
        # Test connection
        test = helper.test_connection()
        result["test_result"] = test
    
    return result

def save_user_credentials(consumer_key: str, consumer_secret: str) -> Dict:
    """Save credentials provided by user."""
    helper = FatSecretAgentHelper()
    
    success = helper.save_credentials(consumer_key, consumer_secret)
    
    if success:
        return {
            "status": "success",
            "message": "✅ Credentials saved!",
            "next_step": "Start OAuth1 authentication"
        }
    else:
        return {
            "status": "error",
            "message": "❌ Error saving credentials"
        }

if __name__ == "__main__":
    # Script test
    print("🧪 Test FatSecret Agent Helper")
    print("="*50)
    
    # Check status
    print("\n1. Check authentication status:")
    state = get_authentication_flow()
    print(f"   Status: {state['status']}")
    print(f"   Message: {state['message']}")
    
    if state["status"] == "need_credentials":
        print("\n2. Simulating credential save...")
        # This is just a test - in production agent would ask user
        test_result = save_user_credentials("test_key", "test_secret")
        print(f"   Result: {test_result['message']}")
    
    print("\n✅ Test complete.")
```

### scripts/fatsecret_auth.py

```python
#!/usr/bin/env python3
"""
Simple OAuth1 3-legged authentication script for FatSecret.
Guides the user step-by-step to obtain access tokens.
"""

import json
import os
import sys
import time
import hashlib
import hmac
import base64
import urllib.parse
import requests

# Configuration - use FATSECRET_CONFIG_DIR env var for persistent storage in containers
CONFIG_DIR = os.environ.get("FATSECRET_CONFIG_DIR", os.path.expanduser("~/.config/fatsecret"))
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")
TOKENS_FILE = os.path.join(CONFIG_DIR, "oauth1_access_tokens.json")

# OAuth1 URLs
REQUEST_TOKEN_URL = "https://authentication.fatsecret.com/oauth/request_token"
AUTHORIZE_URL = "https://authentication.fatsecret.com/oauth/authorize"
ACCESS_TOKEN_URL = "https://authentication.fatsecret.com/oauth/access_token"

# Proxy configuration (optional - only if FatSecret requires IP whitelisting)
def get_proxies():
    """Get proxy configuration from environment or config file."""
    proxy_url = os.environ.get("FATSECRET_PROXY")
    if not proxy_url and os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE) as f:
                config = json.load(f)
                proxy_url = config.get("proxy")
        except:
            pass
    if proxy_url:
        return {"http": proxy_url, "https": proxy_url}
    return None  # No proxy by default

PROXIES = get_proxies()

def load_config():
    """Load configuration."""
    if not os.path.exists(CONFIG_FILE):
        print("❌ Configuration not found!")
        print(f"Create file: {CONFIG_FILE}")
        print("""
config.json content:
{
  "consumer_key": "YOUR_CONSUMER_KEY",
  "consumer_secret": "YOUR_CONSUMER_SECRET"
}
""")
        sys.exit(1)
    
    with open(CONFIG_FILE) as f:
        config = json.load(f)
    
    consumer_key = config.get("consumer_key")
    consumer_secret = config.get("consumer_secret")
    
    if not consumer_key or not consumer_secret:
        print("❌ Missing credentials in configuration file!")
        sys.exit(1)
    
    return consumer_key, consumer_secret

def make_oauth_request(method, url, params, consumer_key, consumer_secret, token_secret=""):
    """Create an OAuth1 signed request."""
    # Add standard OAuth parameters
    oauth_params = {
        "oauth_consumer_key": consumer_key,
        "oauth_signature_method": "HMAC-SHA1",
        "oauth_timestamp": str(int(time.time())),
        "oauth_nonce": hashlib.md5(str(time.time()).encode()).hexdigest(),
        "oauth_version": "1.0"
    }
    
    # Add oauth_token if present
    if "oauth_token" in params:
        oauth_params["oauth_token"] = params["oauth_token"]
    
    # Combine all parameters
    all_params = {**params, **oauth_params}
    
    # Sort parameters
    sorted_params = sorted(all_params.items())
    
    # Create signature string
    parameter_string = "&".join([f"{k}={urllib.parse.quote(str(v), safe='')}" for k, v in sorted_params])
    base_string = f"{method}&{urllib.parse.quote(url, safe='')}&{urllib.parse.quote(parameter_string, safe='')}"
    
    # Calculate signature
    signing_key = f"{consumer_secret}&{token_secret}"
    signature = base64.b64encode(hmac.new(signing_key.encode(), base_string.encode(), hashlib.sha1).digest()).decode()
    
    # Add signature
    oauth_params["oauth_signature"] = signature
    
    # Create Authorization header
    auth_header = "OAuth " + ", ".join([f'{k}="{urllib.parse.quote(str(v), safe="")}"' for k, v in oauth_params.items()])
    
    headers = {
        "Authorization": auth_header,
        "Content-Type": "application/x-www-form-urlencoded"
    }
    
    # Make request
    if method == "GET":
        response = requests.get(url, params=params, headers=headers, proxies=PROXIES)
    else:  # POST
        response = requests.post(url, data=params, headers=headers, proxies=PROXIES)
    
    return response

def step1_get_request_token(consumer_key, consumer_secret):
    """Step 1: Get request token."""
    print("\n" + "="*60)
    print("STEP 1: Getting Request Token")
    print("="*60)
    
    params = {
        "oauth_callback": "oob",  # out-of-band (no callback URL)
        "oauth_consumer_key": consumer_key
    }
    
    print("Requesting...")
    response = make_oauth_request("POST", REQUEST_TOKEN_URL, params, consumer_key, consumer_secret)
    
    if response.status_code != 200:
        print(f"❌ Error: {response.status_code}")
        print(f"Response: {response.text}")
        return None, None
    
    # Parse response
    response_params = dict(urllib.parse.parse_qsl(response.text))
    oauth_token = response_params.get("oauth_token")
    oauth_token_secret = response_params.get("oauth_token_secret")
    
    if not oauth_token or not oauth_token_secret:
        print("❌ Tokens not received in response!")
        return None, None
    
    print(f"✅ Request Token: {oauth_token}")
    print(f"✅ Request Token Secret: {oauth_token_secret}")
    
    return oauth_token, oauth_token_secret

def step2_get_authorization_url(oauth_token):
    """Step 2: Generate authorization URL."""
    print("\n" + "="*60)
    print("STEP 2: User Authorization")
    print("="*60)
    
    auth_url = f"{AUTHORIZE_URL}?oauth_token={oauth_token}"
    
    print("🔗 Authorization URL:")
    print(f"\n{auth_url}\n")
    print("📋 Instructions:")
    print("1. Visit the URL above in your browser")
    print("2. Log in with your FatSecret account (if not already logged in)")
    print("3. Authorize the application")
    print("4. Copy the PIN/verifier code shown")
    
    return auth_url

def step3_get_access_token(consumer_key, consumer_secret, oauth_token, oauth_token_secret):
    """Step 3: Get access token with PIN."""
    print("\n" + "="*60)
    print("STEP 3: Getting Access Token")
    print("="*60)
    
    # Ask user for PIN
    verifier = input("\nEnter the PIN/verifier code: ").strip()
    
    if not verifier:
        print("❌ PIN not provided!")
        return None, None
    
    params = {
        "oauth_token": oauth_token,
        "oauth_verifier": verifier,
        "oauth_consumer_key": consumer_key
    }
    
    print("Requesting...")
    response = make_oauth_request("GET", ACCESS_TOKEN_URL, params, consumer_key, consumer_secret, oauth_token_secret)
    
    if response.status_code != 200:
        print(f"❌ Error: {response.status_code}")
        print(f"Response: {response.text}")
        return None, None
    
    # Parse response
    response_params = dict(urllib.parse.parse_qsl(response.text))
    access_token = response_params.get("oauth_token")
    access_token_secret = response_params.get("oauth_token_secret")
    
    if not access_token or not access_token_secret:
        print("❌ Access tokens not received!")
        return None, None
    
    print(f"✅ Access Token: {access_token}")
    print(f"✅ Access Token Secret: {access_token_secret}")
    
    return access_token, access_token_secret

def save_tokens(access_token, access_token_secret, consumer_key, consumer_secret):
    """Save access tokens."""
    print("\n" + "="*60)
    print("STEP 4: Saving Tokens")
    print("="*60)
    
    token_data = {
        "access_token": access_token,
        "access_token_secret": access_token_secret,
        "consumer_key": consumer_key,
        "consumer_secret": consumer_secret,
        "created": time.time(),
        "created_human": time.ctime()
    }
    
    # Create directory if needed
    os.makedirs(CONFIG_DIR, exist_ok=True)
    
    # Save file
    with open(TOKENS_FILE, 'w') as f:
        json.dump(token_data, f, indent=2)
    
    print(f"✅ Tokens saved to: {TOKENS_FILE}")
    print("\n🔐 These tokens allow you to:")
    print("   - Read your food diary")
    print("   - Add foods to diary")
    print("   - Access your personal data")
    
    return TOKENS_FILE

def test_api_access(consumer_key, consumer_secret, access_token, access_token_secret):
    """Test API access."""
    print("\n" + "="*60)
    print("TEST: Verifying API Access")
    print("="*60)
    
    params = {
        "format": "json",
        "method": "foods.search",
        "search_expression": "apple",
        "max_results": "1",
        "oauth_token": access_token,
        "oauth_consumer_key": consumer_key
    }
    
    response = make_oauth_request("GET", "https://platform.fatsecret.com/rest/server.api", 
                                 params, consumer_key, consumer_secret, access_token_secret)
    
    if response.status_code == 200:
        print("✅ API connection successful!")
        data = response.json()
        if "foods" in data and "food" in data["foods"]:
            food = data["foods"]["food"]
            if isinstance(food, list):
                food = food[0]
            print(f"   Example: {food.get('food_name')}")
    else:
        print(f"❌ API error: {response.status_code}")
        print(f"   Message: {response.text[:200]}")

def main():
    """Main authentication flow."""
    print("="*60)
    print("FATSECRET OAuth1 3-LEGGED AUTHENTICATION")
    print("="*60)
    print("\nThis script guides you step-by-step through OAuth1 authentication")
    print("to access your FatSecret diary.\n")
    
    # Note about proxy
    if PROXIES:
        print(f"ℹ️  Using proxy: {PROXIES.get('http')}\n")
    else:
        print("ℹ️  No proxy configured (set FATSECRET_PROXY if needed)\n")
    
    # Load configuration
    consumer_key, consumer_secret = load_config()
    print(f"✅ Configuration loaded from: {CONFIG_FILE}")
    
    # Step 1: Request token
    oauth_token, oauth_token_secret = step1_get_request_token(consumer_key, consumer_secret)
    if not oauth_token:
        return
    
    # Step 2: Authorization URL
    auth_url = step2_get_authorization_url(oauth_token)
    
    # Pause to let user authorize
    input("\nPress ENTER when you have authorized the app and have the PIN...")
    
    # Step 3: Access token
    access_token, access_token_secret = step3_get_access_token(
        consumer_key, consumer_secret, oauth_token, oauth_token_secret
    )
    if not access_token:
        return
    
    # Step 4: Save tokens
    tokens_file = save_tokens(access_token, access_token_secret, consumer_key, consumer_secret)
    
    # Step 5: Test API
    test_api_access(consumer_key, consumer_secret, access_token, access_token_secret)
    
    print("\n" + "="*60)
    print("✅ AUTHENTICATION COMPLETE!")
    print("="*60)
    print("\nYou can now use the tokens to:")
    print("1. Search foods")
    print("2. Add foods to diary")
    print("3. Read your food diary")
    print(f"\nTokens saved in: {tokens_file}")

def load_tokens():
    """Load saved tokens (for use in other scripts)."""
    if not os.path.exists(TOKENS_FILE):
        return None
    
    with open(TOKENS_FILE) as f:
        return json.load(f)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Operation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {type(e).__name__}: {e}")
        sys.exit(1)
```

### scripts/fatsecret_client.py

```python
#!/usr/bin/env python3
"""
FatSecret API Client using OAuth1 (same credentials as diary)
"""
import json
import os
from requests_oauthlib import OAuth1Session

CONFIG_DIR = os.environ.get("FATSECRET_CONFIG_DIR", os.path.expanduser("~/.config/fatsecret"))
CONFIG_PATH = os.path.join(CONFIG_DIR, "config.json")

class FatSecretClient:
    """FatSecret API client with OAuth1."""
    
    API_URL = "https://platform.fatsecret.com/rest/server.api"
    
    def __init__(self):
        """Initialize with OAuth1 credentials from config."""
        with open(CONFIG_PATH) as f:
            config = json.load(f)
        
        self.oauth = OAuth1Session(
            config['consumer_key'],
            client_secret=config['consumer_secret'],
            resource_owner_key=config['access_token'],
            resource_owner_secret=config['access_token_secret']
        )
        self.proxy = config.get('proxy')
        self.proxies = {'http': self.proxy, 'https': self.proxy} if self.proxy else None
    
    def _request(self, method: str, **params):
        """Make API request."""
        params['method'] = method
        params['format'] = 'json'
        
        r = self.oauth.get(self.API_URL, params=params, proxies=self.proxies)
        r.raise_for_status()
        return r.json()
    
    def search_foods(self, query: str, max_results: int = 50):
        """Search foods by query."""
        data = self._request('foods.search', search_expression=query, max_results=max_results)
        return data.get('foods', {}).get('food', [])
    
    def get_food(self, food_id: int):
        """Get food details by ID."""
        return self._request('food.get.v2', food_id=food_id)

if __name__ == '__main__':
    import sys
    client = FatSecretClient()
    
    if len(sys.argv) > 1:
        query = ' '.join(sys.argv[1:])
        results = client.search_foods(query, max_results=5)
        print(json.dumps(results, indent=2))
    else:
        print("Usage: python3 fatsecret_client_oauth1.py <search query>")
```

### scripts/fatsecret_diary_simple.py

```python
#!/usr/bin/env python3
"""
Simplified script to add foods to the FatSecret diary.
"""

import json
import os
import sys
import time
import hashlib
import hmac
import base64
import urllib.parse
import requests
from datetime import datetime

# Configuration - use FATSECRET_CONFIG_DIR env var for persistent storage in containers
CONFIG_DIR = os.environ.get("FATSECRET_CONFIG_DIR", os.path.expanduser("~/.config/fatsecret"))
TOKENS_FILE = os.path.join(CONFIG_DIR, "oauth1_access_tokens.json")
API_URL = "https://platform.fatsecret.com/rest/server.api"

# Proxy configuration (optional)
def get_proxies():
    """Get proxy configuration from environment or config file."""
    proxy_url = os.environ.get("FATSECRET_PROXY")
    if not proxy_url and os.path.exists(TOKENS_FILE):
        try:
            with open(TOKENS_FILE) as f:
                tokens = json.load(f)
                proxy_url = tokens.get("proxy")
        except:
            pass
    if not proxy_url:
        config_file = os.path.join(CONFIG_DIR, "config.json")
        if os.path.exists(config_file):
            try:
                with open(config_file) as f:
                    config = json.load(f)
                    proxy_url = config.get("proxy")
            except:
                pass
    if proxy_url:
        return {"http": proxy_url, "https": proxy_url}
    return None  # No proxy by default

PROXIES = get_proxies()

def load_tokens():
    """Load access tokens."""
    if not os.path.exists(TOKENS_FILE):
        print("❌ Tokens not found!")
        print(f"Run first: python3 fatsecret_auth.py")
        return None
    
    with open(TOKENS_FILE) as f:
        tokens = json.load(f)
    
    required = ["access_token", "access_token_secret", "consumer_key", "consumer_secret"]
    for key in required:
        if key not in tokens:
            print(f"❌ Missing token: {key}")
            return None
    
    return tokens

def make_oauth_request(method, params, tokens):
    """Make an OAuth1 signed request."""
    consumer_key = tokens["consumer_key"]
    consumer_secret = tokens["consumer_secret"]
    access_token = tokens["access_token"]
    access_token_secret = tokens["access_token_secret"]
    
    # Add OAuth parameters
    oauth_params = {
        "oauth_consumer_key": consumer_key,
        "oauth_token": access_token,
        "oauth_signature_method": "HMAC-SHA1",
        "oauth_timestamp": str(int(time.time())),
        "oauth_nonce": hashlib.md5(str(time.time()).encode()).hexdigest(),
        "oauth_version": "1.0"
    }
    
    # Combine all parameters
    all_params = {**params, **oauth_params}
    
    # Sort parameters
    sorted_params = sorted(all_params.items())
    
    # Create signature string
    parameter_string = "&".join([f"{k}={urllib.parse.quote(str(v), safe='')}" for k, v in sorted_params])
    base_string = f"{method}&{urllib.parse.quote(API_URL, safe='')}&{urllib.parse.quote(parameter_string, safe='')}"
    
    # Calculate signature
    signing_key = f"{consumer_secret}&{access_token_secret}"
    signature = base64.b64encode(hmac.new(signing_key.encode(), base_string.encode(), hashlib.sha1).digest()).decode()
    
    # Add signature
    oauth_params["oauth_signature"] = signature
    
    # Create Authorization header
    auth_header = "OAuth " + ", ".join([f'{k}="{urllib.parse.quote(str(v), safe="")}"' for k, v in oauth_params.items()])
    
    headers = {
        "Authorization": auth_header
    }
    
    # Make request
    if method == "GET":
        response = requests.get(API_URL, params=params, headers=headers, proxies=PROXIES)
    else:  # POST
        response = requests.post(API_URL, data=params, headers=headers, proxies=PROXIES)
    
    return response

def search_food(query, tokens, max_results=5):
    """Search for a food."""
    print(f"🔍 Searching: {query}")
    
    params = {
        "format": "json",
        "method": "foods.search",
        "search_expression": query,
        "max_results": str(max_results)
    }
    
    response = make_oauth_request("GET", params, tokens)
    
    if response.status_code != 200:
        print(f"❌ Search error: {response.status_code}")
        return []
    
    data = response.json()
    if "foods" not in data or "food" not in data["foods"]:
        return []
    
    foods = data["foods"]["food"]
    if not isinstance(foods, list):
        foods = [foods]
    
    return foods

def get_food_details(food_id, tokens):
    """Get food details."""
    params = {
        "format": "json",
        "method": "food.get.v4",
        "food_id": food_id
    }
    
    response = make_oauth_request("GET", params, tokens)
    
    if response.status_code != 200:
        print(f"❌ Details error: {response.status_code}")
        return None
    
    data = response.json()
    return data.get("food")

def log_food(food_id, serving_id, grams_or_ml, meal="Breakfast", food_entry_name=None, tokens=None):
    """
    Add a food to the diary.
    
    IMPORTANT: grams_or_ml is the ACTUAL amount in grams or ml, NOT a multiplier!
    
    Example:
        - To log 156g of cookies with a "100g" serving: grams_or_ml = 156
        - To log 200ml of milk with a "100ml" serving: grams_or_ml = 200
        - To log 2 eggs with a "1 large egg" serving: grams_or_ml = 2
    
    Args:
        food_id: FatSecret food ID
        serving_id: FatSecret serving ID (defines the unit: g, ml, piece, etc.)
        grams_or_ml: Actual amount in the serving's unit (grams, ml, or count)
        meal: "Breakfast", "Lunch", "Dinner", or "Snack"
        food_entry_name: Display name for the entry
        tokens: OAuth tokens (loaded automatically if None)
    """
    if tokens is None:
        tokens = load_tokens()
        if not tokens:
            return False
    
    if food_entry_name is None:
        food_entry_name = f"Food {food_id}"
    
    # Warning if value seems suspiciously low (likely a multiplier mistake)
    if grams_or_ml < 10 and grams_or_ml != int(grams_or_ml):
        print(f"⚠️  WARNING: grams_or_ml={grams_or_ml} seems low!")
        print(f"   Remember: this is the ACTUAL amount (g/ml), not a multiplier.")
        print(f"   For 156g, use grams_or_ml=156, NOT 1.56")
    
    params = {
        "format": "json",
        "method": "food_entry.create",
        "food_id": food_id,
        "serving_id": serving_id,
        "number_of_units": str(grams_or_ml),
        "meal": meal,
        "food_entry_name": food_entry_name
    }
    
    print(f"📝 Logging: {food_entry_name} ({grams_or_ml}g/ml)")
    response = make_oauth_request("POST", params, tokens)
    
    if response.status_code != 200:
        print(f"❌ Error: {response.status_code}")
        print(f"   Message: {response.text}")
        return False
    
    data = response.json()
    if "food_entry_id" in data:
        entry_id = data["food_entry_id"].get("value")
        print(f"✅ Logged! Entry ID: {entry_id}")
        return True
    else:
        print(f"❌ Unexpected response: {data}")
    
    return False

def interactive_log():
    """Interactive mode to log foods."""
    print("="*60)
    print("FATSECRET DIARY - LOG FOODS")
    print("="*60)
    
    # Load tokens
    tokens = load_tokens()
    if not tokens:
        return
    
    print(f"✅ Tokens loaded from: {TOKENS_FILE}")
    
    # Search food
    query = input("\n🔍 Search food: ").strip()
    if not query:
        print("❌ No search query specified")
        return
    
    foods = search_food(query, tokens)
    
    if not foods:
        print("❌ No results found")
        return
    
    # Show results
    print(f"\n📋 Results found ({len(foods)}):")
    for i, food in enumerate(foods[:10], 1):
        food_id = food.get("food_id")
        food_name = food.get("food_name", "Unknown")
        food_type = food.get("food_type", "")
        brand = food.get("brand_name", "")
        
        brand_str = f" ({brand})" if brand else ""
        type_str = f" [{food_type}]" if food_type else ""
        
        print(f"{i}. {food_name}{brand_str}{type_str} (ID: {food_id})")
    
    # Select food
    try:
        choice = int(input(f"\nSelect food (1-{len(foods)}): ")) - 1
        if choice < 0 or choice >= len(foods):
            print("❌ Invalid choice")
            return
    except ValueError:
        print("❌ Enter a valid number")
        return
    
    selected_food = foods[choice]
    food_id = selected_food.get("food_id")
    food_name = selected_food.get("food_name", "Food")
    
    # Get details (for servings)
    print(f"\n📊 Getting details for: {food_name}")
    food_details = get_food_details(food_id, tokens)
    
    if not food_details or "servings" not in food_details or "serving" not in food_details["servings"]:
        print("❌ Cannot get servings")
        return
    
    servings = food_details["servings"]["serving"]
    if not isinstance(servings, list):
        servings = [servings]
    
    # Show servings
    print(f"\n🍽️  Available servings:")
    for i, serving in enumerate(servings[:10], 1):
        serving_id = serving.get("serving_id")
        description = serving.get("serving_description", "Unknown")
        calories = serving.get("calories", "?")
        
        print(f"{i}. {description} ({calories} kcal)")
    
    # Select serving
    try:
        serving_choice = int(input(f"\nSelect serving (1-{len(servings)}): ")) - 1
        if serving_choice < 0 or serving_choice >= len(servings):
            print("❌ Invalid choice")
            return
    except ValueError:
        print("❌ Enter a valid number")
        return
    
    selected_serving = servings[serving_choice]
    serving_id = selected_serving.get("serving_id")
    serving_desc = selected_serving.get("serving_description", "Serving")
    
    # Quantity
    try:
        quantity = float(input(f"\nQuantity (how many '{serving_desc}'): "))
        if quantity <= 0:
            print("❌ Quantity must be > 0")
            return
    except ValueError:
        print("❌ Enter a valid number")
        return
    
    # Meal
    print("\n🍽️  Available meals:")
    meals = ["Breakfast", "Lunch", "Dinner", "Snack"]
    for i, meal in enumerate(meals, 1):
        print(f"{i}. {meal}")
    
    try:
        meal_choice = int(input(f"\nSelect meal (1-{len(meals)}): ")) - 1
        if meal_choice < 0 or meal_choice >= len(meals):
            meal_choice = 0  # Default to Breakfast
    except ValueError:
        meal_choice = 0
    
    meal = meals[meal_choice]
    
    # Entry name
    food_entry_name = input(f"\nEntry name (default: '{food_name}'): ").strip()
    if not food_entry_name:
        food_entry_name = food_name
    
    # Confirm
    print(f"\n📋 Summary:")
    print(f"   Food: {food_name}")
    print(f"   Serving: {serving_desc}")
    print(f"   Quantity: {quantity}")
    print(f"   Meal: {meal}")
    print(f"   Entry name: {food_entry_name}")
    
    confirm = input("\nConfirm entry? (y/n): ").strip().lower()
    if confirm != 'y':
        print("❌ Operation cancelled")
        return
    
    # Log
    success = log_food(food_id, serving_id, quantity, meal, food_entry_name, tokens)
    
    if success:
        print(f"\n✅ {food_entry_name} added to diary ({meal})")
    else:
        print(f"\n❌ Error adding to diary")

def quick_log(food_name, quantity=1, meal="Breakfast"):
    """
    Quick log for common foods.
    
    NOTE: 'quantity' here is passed directly to FatSecret as number_of_units.
    - For countable items (eggs, apples): quantity = count (e.g., 3 eggs)
    - For weighted items with "100g" serving: quantity = grams (e.g., 150 for 150g)
    
    For precise logging with grams, use log_food() directly.
    """
    tokens = load_tokens()
    if not tokens:
        return False
    
    # Search food
    foods = search_food(food_name, tokens, max_results=3)
    if not foods:
        print(f"❌ '{food_name}' not found")
        return False
    
    # Take first result
    food = foods[0]
    food_id = food.get("food_id")
    food_name_display = food.get("food_name", food_name)
    
    # Get details
    food_details = get_food_details(food_id, tokens)
    if not food_details or "servings" not in food_details or "serving" not in food_details["servings"]:
        print(f"❌ Cannot get servings for '{food_name}'")
        return False
    
    servings = food_details["servings"]["serving"]
    if not isinstance(servings, list):
        servings = [servings]
    
    # Prefer countable servings (1 egg, 1 piece) over weight-based (100g)
    serving = servings[0]
    for s in servings:
        desc = s.get("serving_description", "").lower()
        if any(word in desc for word in ["1 ", "piece", "egg", "slice", "cup"]):
            serving = s
            break
    
    serving_id = serving.get("serving_id")
    serving_desc = serving.get("serving_description", "")
    
    print(f"ℹ️  Using serving: {serving_desc}")
    
    # Log
    return log_food(food_id, serving_id, quantity, meal, food_name_display, tokens)

def main():
    """Main menu."""
    print("="*60)
    print("FATSECRET DIARY TOOL")
    print("="*60)
    print("\n1. Interactive mode")
    print("2. Quick log (e.g.: 'python3 fatsecret_diary_simple.py egg 3')")
    print("3. Exit")
    
    choice = input("\nChoice: ").strip()
    
    if choice == "1":
        interactive_log()
    elif choice == "2" and len(sys.argv) > 1:
        # Command line usage: python3 script.py "egg" 3 "Breakfast"
        food_name = sys.argv[1]
        quantity = float(sys.argv[2]) if len(sys.argv) > 2 else 1
        meal = sys.argv[3] if len(sys.argv) > 3 else "Breakfast"
        
        print(f"\nQuick log: {quantity}x {food_name} ({meal})")
        success = quick_log(food_name, quantity, meal)
        
        if success:
            print(f"✅ {food_name} added to diary!")
        else:
            print(f"❌ Error adding {food_name}")
    else:
        print("Goodbye!")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Non-interactive mode
        food_name = sys.argv[1]
        quantity = float(sys.argv[2]) if len(sys.argv) > 2 else 1
        meal = sys.argv[3] if len(sys.argv) > 3 else "Breakfast"
        
        print(f"Quick log: {quantity}x {food_name} ({meal})")
        success = quick_log(food_name, quantity, meal)
        
        if success:
            print(f"✅ {food_name} added to diary!")
        else:
            print(f"❌ Error adding {food_name}")
    else:
        # Interactive mode
        main()
```

### scripts/openfoodfacts_client.py

```python
#!/usr/bin/env python3
"""
Open Food Facts API Client
Free, no authentication required, European/Italian products included.
"""

import json
import sys
from typing import Optional

try:
    import requests
except ImportError:
    print("Error: requests library required")
    sys.exit(1)


class OpenFoodFactsClient:
    """Open Food Facts API client - completely free, no auth needed."""
    
    # Use Italian instance for better local product coverage
    BASE_URL = "https://world.openfoodfacts.org"
    IT_URL = "https://it.openfoodfacts.org"
    
    def __init__(self, country: str = "world"):
        """Initialize client.
        
        Args:
            country: Country code (it, world, us, fr, etc.)
        """
        if country == "it":
            self.base_url = self.IT_URL
        else:
            self.base_url = f"https://{country}.openfoodfacts.org" if country != "world" else self.BASE_URL
    
    def search(self, query: str, page: int = 1, page_size: int = 20) -> dict:
        """Search products by name.
        
        Args:
            query: Search term
            page: Page number (1-indexed)
            page_size: Results per page
        
        Returns:
            Dict with products
        """
        response = requests.get(
            f"{self.base_url}/cgi/search.pl",
            params={
                "search_terms": query,
                "search_simple": 1,
                "action": "process",
                "json": 1,
                "page": page,
                "page_size": page_size
            },
            headers={"User-Agent": "OpenClaw/1.0"}
        )
        response.raise_for_status()
        return response.json()
    
    def get_product(self, barcode: str) -> dict:
        """Get product by barcode.
        
        Args:
            barcode: Product barcode (EAN/UPC)
        
        Returns:
            Dict with product data
        """
        response = requests.get(
            f"{self.base_url}/api/v2/product/{barcode}.json",
            headers={"User-Agent": "OpenClaw/1.0"}
        )
        response.raise_for_status()
        data = response.json()
        if data.get("status") == 0:
            raise Exception(f"Product not found: {barcode}")
        return data


def extract_nutrition(product: dict) -> dict:
    """Extract nutrition info from OFF product."""
    nutriments = product.get("nutriments", {})
    return {
        "name": product.get("product_name", "Unknown"),
        "brand": product.get("brands", ""),
        "quantity": product.get("quantity", ""),
        "serving_size": product.get("serving_size", ""),
        "per_100g": {
            "calories": nutriments.get("energy-kcal_100g", nutriments.get("energy_100g", "?")),
            "protein": nutriments.get("proteins_100g", "?"),
            "carbs": nutriments.get("carbohydrates_100g", "?"),
            "fat": nutriments.get("fat_100g", "?"),
            "fiber": nutriments.get("fiber_100g", "?"),
            "sugar": nutriments.get("sugars_100g", "?"),
            "salt": nutriments.get("salt_100g", "?"),
        },
        "per_serving": {
            "calories": nutriments.get("energy-kcal_serving", "?"),
            "protein": nutriments.get("proteins_serving", "?"),
            "carbs": nutriments.get("carbohydrates_serving", "?"),
            "fat": nutriments.get("fat_serving", "?"),
        } if nutriments.get("energy-kcal_serving") else None
    }


def format_product(product: dict) -> str:
    """Format product for display."""
    nutr = extract_nutrition(product)
    lines = [
        f"**{nutr['name']}**",
        f"Brand: {nutr['brand'] or 'N/A'}",
        f"Quantity: {nutr['quantity'] or 'N/A'}",
    ]
    
    p = nutr["per_100g"]
    lines.append(f"\nPer 100g:")
    lines.append(f"  {p['calories']} kcal | P {p['protein']}g | C {p['carbs']}g | F {p['fat']}g")
    if p.get('fiber') and p['fiber'] != '?':
        lines.append(f"  Fiber: {p['fiber']}g | Sugar: {p['sugar']}g")
    
    if nutr["per_serving"]:
        s = nutr["per_serving"]
        lines.append(f"\nPer serving ({nutr['serving_size']}):")
        lines.append(f"  {s['calories']} kcal | P {s['protein']}g | C {s['carbs']}g | F {s['fat']}g")
    
    return "\n".join(lines)


def format_search_results(data: dict) -> str:
    """Format search results for display."""
    products = data.get("products", [])
    count = data.get("count", len(products))
    lines = [f"Found {count} results:\n"]
    
    for p in products[:10]:
        name = p.get("product_name", "Unknown")
        brand = p.get("brands", "")
        barcode = p.get("code", "")
        nutr = p.get("nutriments", {})
        kcal = nutr.get("energy-kcal_100g", "?")
        
        brand_str = f" ({brand})" if brand else ""
        lines.append(f"• [{barcode}] {name}{brand_str}")
        lines.append(f"  Per 100g: {kcal} kcal")
    
    return "\n".join(lines)


# ==================== CLI ====================

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Open Food Facts CLI")
    subparsers = parser.add_subparsers(dest="command", help="Command")
    
    # Search command
    search_p = subparsers.add_parser("search", help="Search products")
    search_p.add_argument("query", help="Search term")
    search_p.add_argument("--country", default="it", help="Country (it, world, us, etc.)")
    search_p.add_argument("--max", type=int, default=10)
    search_p.add_argument("--json", action="store_true")
    
    # Barcode command
    barcode_p = subparsers.add_parser("barcode", help="Lookup by barcode")
    barcode_p.add_argument("barcode", help="Product barcode")
    barcode_p.add_argument("--json", action="store_true")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        if args.command == "search":
            client = OpenFoodFactsClient(country=args.country)
            result = client.search(args.query, page_size=args.max)
            if args.json:
                print(json.dumps(result, indent=2))
            else:
                print(format_search_results(result))
        
        elif args.command == "barcode":
            client = OpenFoodFactsClient()
            result = client.get_product(args.barcode)
            if args.json:
                print(json.dumps(result, indent=2))
            else:
                print(format_product(result.get("product", {})))
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
```

