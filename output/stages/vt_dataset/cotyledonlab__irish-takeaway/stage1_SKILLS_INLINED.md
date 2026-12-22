---
name: irish-takeaway
description: Find nearby takeaways in Ireland and browse menus via Deliveroo/Just Eat. Uses Google Places API for discovery and browser automation for menu scraping.
metadata: {"clawdbot":{"emoji":"🍕","requires":{"bins":["goplaces"],"env":["GOOGLE_PLACES_API_KEY"]}}}
---

# Irish Takeaway Finder 🍕🇮🇪

Find nearby takeaways and get their menus from Deliveroo or Just Eat.

## Prerequisites

- `goplaces` CLI installed (`brew install steipete/tap/goplaces`)
- `GOOGLE_PLACES_API_KEY` environment variable set
- Browser tool available

## Workflow

### Step 1: Find Nearby Takeaways

Use goplaces to search for restaurants near a location:

```bash
# Search by coordinates (negative longitude needs = syntax)
goplaces search "takeaway" --lat=53.7179 --lng=-6.3561 --radius-m=3000 --limit=10

# Search by cuisine
goplaces search "chinese takeaway" --lat=53.7179 --lng=-6.3561 --radius-m=2000

# Filter by rating
goplaces search "pizza" --lat=53.7179 --lng=-6.3561 --min-rating=4 --open-now
```

Common location coordinates for Ireland:
- **Drogheda**: 53.7179, -6.3561
- **Dublin City**: 53.3498, -6.2603
- **Cork**: 51.8985, -8.4756
- **Galway**: 53.2707, -9.0568

### Step 2: Get Deliveroo Menu (Browser Automation)

1. Start browser and navigate to Deliveroo:
```
browser action=start target=host
browser action=navigate targetUrl="https://deliveroo.ie/" target=host
```

2. Accept cookies if prompted (look for "Accept all" button)

3. Enter location in address search box:
```
browser action=act request={"kind": "type", "ref": "<textbox-ref>", "text": "Drogheda, Co. Louth"}
```

4. Select location from autocomplete dropdown

5. Find and click on restaurant from list

6. Take snapshot to extract menu items - look for:
   - Category headings (h2)
   - Item buttons with name, description, price
   - Allergen info in item descriptions

### Step 3: Parse Menu Data

Menu items typically appear as buttons with structure:
- **Name**: In paragraph element
- **Description**: In text content
- **Price**: Usually "€X.XX" format
- **Allergens**: Listed after description (Gluten, Milk, etc.)

### Example Conversation Flow

User: "What takeaways are near me in Drogheda?"
→ Run goplaces search, present top 5-10 results with ratings

User: "Show me the menu for Mizzoni's"
→ Browser to Deliveroo → search → click restaurant → snapshot → parse menu

User: "What pizzas do they have?"
→ Filter menu items by category, present pizza options with prices

### Just Eat Alternative

If restaurant not on Deliveroo, try Just Eat:
```
browser action=navigate targetUrl="https://www.just-eat.ie/" target=host
```

Similar flow: enter postcode/address → browse restaurants → click for menu

### Tips

- Always dismiss cookie banners first
- Wait for autocomplete suggestions before clicking
- Some restaurants have "Limited order tracking" - still works for menu viewing
- Prices include allergen info in descriptions
- Use snapshot with compact=true for cleaner output

### Menu Categories to Look For

- Meal Deals & Special Offers
- Pizzas (by size: Small/Medium/Large/XL/Wagon Wheel)
- Starters
- Pasta
- Burgers
- Sides
- Desserts
- Drinks

## Future Enhancements

- [ ] Twilio voice integration for phone ordering
- [ ] Price comparison across platforms
- [ ] Favorite restaurants memory
- [ ] Order history tracking

## [Additional Markdown]

### README.md

# 🍕 Irish Takeaway Finder

A Clawdbot skill for finding nearby takeaways in Ireland and browsing their menus.

## Features

- 🔍 **Find nearby takeaways** using Google Places API
- 📋 **Browse menus** via Deliveroo/Just Eat browser automation
- 🇮🇪 **Irish-focused** with pre-configured town coordinates
- ⭐ **Filter by rating**, cuisine type, and open status

## Setup

1. Install goplaces: `brew install steipete/tap/goplaces`
2. Set API key: `export GOOGLE_PLACES_API_KEY="your-key"`

## Quick Search

```bash
# Find takeaways in Drogheda
./search-takeaways.sh drogheda

# Find pizza places in Dublin
./search-takeaways.sh dublin pizza

# Find Chinese food in Cork within 2km
./search-takeaways.sh cork chinese 2000
```

## Supported Locations

- Drogheda, Dublin, Cork, Galway, Limerick
- Waterford, Dundalk, Swords, Navan, Bray

## Menu Browsing

The skill uses browser automation to:
1. Navigate to Deliveroo.ie or Just-Eat.ie
2. Enter your location
3. Find and select the restaurant
4. Extract the full menu with prices

See SKILL.md for detailed browser automation workflow.

## Roadmap

- [ ] Twilio voice ordering integration
- [ ] Price comparison across platforms
- [ ] Order favorites/history
- [ ] Direct ordering support

---

Made with 👻 by OhMyClawd


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cotyledonlab",
  "slug": "irish-takeaway",
  "displayName": "Irish Takeaway Finder",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1768582793215,
    "commit": "https://github.com/clawdbot/skills/commit/f4df90c147133038b2da410b166dad7b981590cd"
  },
  "history": []
}
```

### search-takeaways.sh

```shell
#!/bin/bash
# Search for takeaways near a location in Ireland
# Usage: ./search-takeaways.sh [location_name] [cuisine] [radius_m]
#
# Examples:
#   ./search-takeaways.sh drogheda
#   ./search-takeaways.sh dublin pizza 2000
#   ./search-takeaways.sh cork chinese 3000

set -e

# Default values
LOCATION=$(echo "${1:-drogheda}" | tr '[:upper:]' '[:lower:]')
CUISINE="${2:-takeaway}"
RADIUS="${3:-3000}"

# Get coordinates for location
case "$LOCATION" in
  drogheda)  LAT=53.7179; LNG=-6.3561 ;;
  dublin)    LAT=53.3498; LNG=-6.2603 ;;
  cork)      LAT=51.8985; LNG=-8.4756 ;;
  galway)    LAT=53.2707; LNG=-9.0568 ;;
  limerick)  LAT=52.6638; LNG=-8.6267 ;;
  waterford) LAT=52.2593; LNG=-7.1101 ;;
  dundalk)   LAT=54.0048; LNG=-6.4027 ;;
  swords)    LAT=53.4597; LNG=-6.2181 ;;
  navan)     LAT=53.6528; LNG=-6.6814 ;;
  bray)      LAT=53.2009; LNG=-6.0987 ;;
  *)
    echo "Unknown location: $LOCATION"
    echo "Known locations: drogheda, dublin, cork, galway, limerick, waterford, dundalk, swords, navan, bray"
    exit 1
    ;;
esac

echo "🍕 Searching for '$CUISINE' near $LOCATION (${LAT}, ${LNG})..."
echo ""

# Check for API key
if [ -z "$GOOGLE_PLACES_API_KEY" ]; then
  echo "❌ GOOGLE_PLACES_API_KEY not set"
  exit 1
fi

# Run search
goplaces search "$CUISINE" --lat="$LAT" --lng="$LNG" --radius-m="$RADIUS" --limit=10 --open-now 2>/dev/null || \
goplaces search "$CUISINE" --lat="$LAT" --lng="$LNG" --radius-m="$RADIUS" --limit=10
```

