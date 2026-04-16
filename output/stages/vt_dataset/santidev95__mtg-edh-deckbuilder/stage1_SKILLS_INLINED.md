---
name: scryfall-mtg
description: "Search and retrieve Magic: The Gathering card data using the Scryfall API. Use this skill when the user asks about MTG cards, wants to search for cards by name, type, color, mana cost, oracle text, set, or any other card attribute. Also use for getting card images, prices, rulings, legality information, or random cards. Triggers include mentions of MTG, Magic, Magic: The Gathering, card names, deck building questions, or requests for card information."
---

# Scryfall MTG Card Search

Search for Magic: The Gathering cards using the Scryfall API.

## API Overview

Base URL: `https://api.scryfall.com`

**Required Headers:**
```python
headers = {
    "User-Agent": "OpenClawMTGSkill/1.0",
    "Accept": "application/json"
}
```

**Rate Limiting:** Insert 50-100ms delay between requests (max 10 req/sec).

## Core Endpoints

### Search Cards
```
GET /cards/search?q={query}
```

Parameters:
- `q` (required): Fulltext search query
- `unique`: cards|art|prints (default: cards)
- `order`: name|set|released|rarity|color|usd|tix|eur|cmc|power|toughness|edhrec|penny|artist|review
- `dir`: auto|asc|desc
- `page`: Page number for pagination

### Named Card Lookup
```
GET /cards/named?exact={name}
GET /cards/named?fuzzy={name}
```

Use `fuzzy` for partial matches (e.g., "jac bele" → "Jace Beleren").
Add `&set={code}` to limit to specific set.

### Random Card
```
GET /cards/random
GET /cards/random?q={query}
```

### Card by ID
```
GET /cards/{id}
GET /cards/{set_code}/{collector_number}
```

### Autocomplete
```
GET /cards/autocomplete?q={partial_name}
```

Returns up to 20 card name suggestions.

## Search Syntax Reference

See `references/search_syntax.md` for the complete search syntax guide.

**Quick examples:**
- `c:red pow=3` - Red cards with power 3
- `t:merfolk t:legend` - Legendary merfolk
- `o:"draw a card"` - Cards with "draw a card" in text
- `cmc=3 r:rare` - 3-mana rares
- `e:dom` - Cards from Dominaria
- `f:standard` - Standard legal cards
- `usd<1` - Cards under $1

## Implementation

Use the provided script for common operations:

```bash
python3 scripts/scryfall_search.py search "lightning bolt"
python3 scripts/scryfall_search.py named --exact "Black Lotus"
python3 scripts/scryfall_search.py random
python3 scripts/scryfall_search.py random --query "t:dragon"
```

Or make direct API calls with proper headers and rate limiting.

## Card Object Key Fields

When displaying card info, prioritize these fields:
- `name`, `mana_cost`, `type_line`
- `oracle_text`, `power`, `toughness`
- `image_uris.normal` (for card image)
- `prices.usd`, `prices.usd_foil`
- `legalities` (format legality)
- `set_name`, `rarity`

For double-faced cards, check `card_faces` array.

## Error Handling

- 404: Card not found
- 422: Invalid search query
- 429: Rate limited (wait and retry)

Always validate responses have `object` field; if `object: "error"`, check `details` for message.

## [Additional Markdown]

### references/search_syntax.md

# Scryfall Search Syntax Reference

## Table of Contents
1. [Card Names](#card-names)
2. [Colors and Color Identity](#colors-and-color-identity)
3. [Card Types](#card-types)
4. [Oracle Text](#oracle-text)
5. [Mana Costs and CMC](#mana-costs-and-cmc)
6. [Power and Toughness](#power-and-toughness)
7. [Rarity](#rarity)
8. [Sets and Blocks](#sets-and-blocks)
9. [Format Legality](#format-legality)
10. [Prices](#prices)
11. [Comparisons and Operators](#comparisons-and-operators)

## Card Names

| Syntax | Description | Example |
|--------|-------------|---------|
| `name` or `!name` | Cards containing word | `lightning` |
| `!"exact name"` | Exact name match | `!"Lightning Bolt"` |

## Colors and Color Identity

| Syntax | Description | Example |
|--------|-------------|---------|
| `c:` or `color:` | Card color | `c:red`, `c:uw` |
| `id:` or `identity:` | Color identity | `id:golgari` |
| `c>=` `c<=` `c=` | Color comparisons | `c>=rg` |
| `c:m` or `c:multicolor` | Multicolored cards | `c:m` |
| `c:c` or `c:colorless` | Colorless cards | `c:c` |

**Color shortcuts:** w=white, u=blue, b=black, r=red, g=green, c=colorless

**Guild/clan names:** azorius, dimir, rakdos, gruul, selesnya, orzhov, izzet, golgari, boros, simic, esper, grixis, jund, naya, bant, abzan, jeskai, sultai, mardu, temur

## Card Types

| Syntax | Description | Example |
|--------|-------------|---------|
| `t:` or `type:` | Card type | `t:creature`, `t:instant` |
| `t:legendary` | Legendary cards | `t:legendary t:creature` |

Supports: creature, instant, sorcery, artifact, enchantment, land, planeswalker, battle, tribal, and all subtypes (goblin, elf, equipment, aura, etc.)

## Oracle Text

| Syntax | Description | Example |
|--------|-------------|---------|
| `o:` or `oracle:` | Text contains | `o:flying` |
| `o:"exact phrase"` | Exact phrase | `o:"draw a card"` |
| `fo:` | Full oracle (all faces) | `fo:transform` |

## Mana Costs and CMC

| Syntax | Description | Example |
|--------|-------------|---------|
| `m:` or `mana:` | Mana cost contains | `m:2ww` |
| `m:` with symbols | Hybrid, phyrexian | `m:{w/u}`, `m:{g/p}` |
| `cmc:` or `mv:` | Mana value | `cmc=3`, `cmc>=5` |

## Power and Toughness

| Syntax | Description | Example |
|--------|-------------|---------|
| `pow:` or `power:` | Power | `pow=3`, `pow>=5` |
| `tou:` or `toughness:` | Toughness | `tou<=2` |
| `pt:` | Combined P/T | `pt=3/3` |
| `loy:` | Loyalty | `loy>=4` |

## Rarity

| Syntax | Description | Example |
|--------|-------------|---------|
| `r:` or `rarity:` | Rarity | `r:mythic` |

Values: common, uncommon, rare, mythic, special, bonus

## Sets and Blocks

| Syntax | Description | Example |
|--------|-------------|---------|
| `e:` or `set:` | Set code | `e:dom`, `e:neo` |
| `b:` or `block:` | Block | `b:zendikar` |
| `st:` | Set type | `st:commander` |
| `in:` | Printed in set | `in:lea` |
| `is:reprint` | Is a reprint | `is:reprint` |
| `is:unique` | Only one printing | `is:unique` |

## Format Legality

| Syntax | Description | Example |
|--------|-------------|---------|
| `f:` or `format:` | Legal in format | `f:standard` |
| `banned:` | Banned in format | `banned:modern` |
| `restricted:` | Restricted in format | `restricted:vintage` |

Formats: standard, pioneer, modern, legacy, vintage, pauper, commander, oathbreaker, brawl, historic, alchemy, penny

## Prices

| Syntax | Description | Example |
|--------|-------------|---------|
| `usd:` | USD price | `usd>=10`, `usd<1` |
| `eur:` | EUR price | `eur<=5` |
| `tix:` | MTGO tix price | `tix>2` |

## Comparisons and Operators

| Operator | Meaning |
|----------|---------|
| `=` | Equal to |
| `!=` | Not equal to |
| `<` | Less than |
| `>` | Greater than |
| `<=` | Less than or equal |
| `>=` | Greater than or equal |
| `:` | Contains/includes |

**Boolean operators:**
- `AND` or space: Both conditions (default)
- `OR`: Either condition
- `-` or `NOT`: Exclude
- `()`: Grouping

**Examples:**
```
t:creature c:red pow>=4         # Red creatures with 4+ power
t:instant OR t:sorcery f:modern # Modern legal instants/sorceries
-t:creature c:green             # Green non-creatures
(t:goblin OR t:elf) cmc<=2      # Cheap goblins or elves
```

## Special Filters

| Syntax | Description |
|--------|-------------|
| `is:commander` | Can be commander |
| `is:spell` | Non-land cards |
| `is:permanent` | Permanent cards |
| `is:historic` | Legendary, artifact, or saga |
| `is:vanilla` | No rules text |
| `is:modal` | Modal cards |
| `is:split` | Split cards |
| `is:flip` | Flip cards |
| `is:transform` | Transform cards |
| `is:meld` | Meld cards |
| `is:leveler` | Level up cards |
| `has:watermark` | Has watermark |
| `new:art` | New art in set |
| `new:flavor` | New flavor text |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "santidev95",
  "slug": "mtg-edh-deckbuilder",
  "displayName": "mtg-edh-deckbuilder",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770308871530,
    "commit": "https://github.com/clawdbot/skills/commit/c5efd835239dba23a57ef9d316eaf31394ccad46"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770224878640,
      "commit": "https://github.com/clawdbot/skills/commit/d8704f3e8f8decaf1516d8215bf97aea10a79523"
    }
  ]
}
```

### scripts/scryfall_search.py

```python
#!/usr/bin/env python3
"""
Scryfall MTG Card Search Script

A command-line tool for searching Magic: The Gathering cards using the Scryfall API.

Usage:
    python3 scryfall_search.py search "query"           # Search cards
    python3 scryfall_search.py named --exact "name"     # Exact name lookup
    python3 scryfall_search.py named --fuzzy "name"     # Fuzzy name lookup  
    python3 scryfall_search.py random                   # Random card
    python3 scryfall_search.py random --query "t:dragon" # Random with filter
    python3 scryfall_search.py autocomplete "partial"   # Autocomplete names
    python3 scryfall_search.py card "set/number"        # Card by set/number
"""

import argparse
import json
import sys
import time
import urllib.request
import urllib.parse
import urllib.error
from typing import Optional, Dict, Any, List

BASE_URL = "https://api.scryfall.com"
HEADERS = {
    "User-Agent": "OpenClawMTGSkill/1.0",
    "Accept": "application/json"
}
RATE_LIMIT_DELAY = 0.1  # 100ms between requests


def make_request(url: str) -> Dict[str, Any]:
    """Make a request to the Scryfall API with proper headers and error handling."""
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.loads(response.read().decode('utf-8'))
            time.sleep(RATE_LIMIT_DELAY)
            return data
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8')
        try:
            error_data = json.loads(error_body)
            return error_data
        except json.JSONDecodeError:
            return {"object": "error", "status": e.code, "details": str(e)}
    except urllib.error.URLError as e:
        return {"object": "error", "details": f"Network error: {e.reason}"}


def search_cards(query: str, unique: str = "cards", order: str = "name", 
                 direction: str = "auto", page: int = 1) -> Dict[str, Any]:
    """Search for cards using Scryfall's fulltext search."""
    params = urllib.parse.urlencode({
        "q": query,
        "unique": unique,
        "order": order,
        "dir": direction,
        "page": page
    })
    url = f"{BASE_URL}/cards/search?{params}"
    return make_request(url)


def get_named_card(name: str, exact: bool = True, set_code: Optional[str] = None) -> Dict[str, Any]:
    """Get a card by exact or fuzzy name match."""
    param_key = "exact" if exact else "fuzzy"
    params = {param_key: name}
    if set_code:
        params["set"] = set_code
    query = urllib.parse.urlencode(params)
    url = f"{BASE_URL}/cards/named?{query}"
    return make_request(url)


def get_random_card(query: Optional[str] = None) -> Dict[str, Any]:
    """Get a random card, optionally filtered by query."""
    url = f"{BASE_URL}/cards/random"
    if query:
        params = urllib.parse.urlencode({"q": query})
        url = f"{url}?{params}"
    return make_request(url)


def get_autocomplete(partial: str) -> Dict[str, Any]:
    """Get card name autocomplete suggestions."""
    params = urllib.parse.urlencode({"q": partial})
    url = f"{BASE_URL}/cards/autocomplete?{params}"
    return make_request(url)


def get_card_by_set_number(set_code: str, collector_number: str, 
                           lang: Optional[str] = None) -> Dict[str, Any]:
    """Get a card by set code and collector number."""
    url = f"{BASE_URL}/cards/{set_code}/{collector_number}"
    if lang:
        url = f"{url}/{lang}"
    return make_request(url)


def get_card_by_id(card_id: str) -> Dict[str, Any]:
    """Get a card by Scryfall ID."""
    url = f"{BASE_URL}/cards/{card_id}"
    return make_request(url)


def format_card(card: Dict[str, Any], verbose: bool = False) -> str:
    """Format a card object for display."""
    lines = []
    
    # Handle double-faced cards
    if "card_faces" in card and card.get("layout") in ["transform", "modal_dfc", "reversible_card"]:
        for i, face in enumerate(card["card_faces"]):
            if i > 0:
                lines.append("\n--- BACK FACE ---")
            lines.append(f"Name: {face.get('name', 'N/A')}")
            lines.append(f"Mana Cost: {face.get('mana_cost', 'N/A')}")
            lines.append(f"Type: {face.get('type_line', 'N/A')}")
            if face.get('oracle_text'):
                lines.append(f"Text: {face['oracle_text']}")
            if face.get('power') and face.get('toughness'):
                lines.append(f"P/T: {face['power']}/{face['toughness']}")
            if face.get('loyalty'):
                lines.append(f"Loyalty: {face['loyalty']}")
    else:
        lines.append(f"Name: {card.get('name', 'N/A')}")
        lines.append(f"Mana Cost: {card.get('mana_cost', 'N/A')}")
        lines.append(f"Type: {card.get('type_line', 'N/A')}")
        if card.get('oracle_text'):
            lines.append(f"Text: {card['oracle_text']}")
        if card.get('power') and card.get('toughness'):
            lines.append(f"P/T: {card['power']}/{card['toughness']}")
        if card.get('loyalty'):
            lines.append(f"Loyalty: {card['loyalty']}")
    
    # Common fields
    lines.append(f"Set: {card.get('set_name', 'N/A')} ({card.get('set', 'N/A').upper()})")
    lines.append(f"Rarity: {card.get('rarity', 'N/A').title()}")
    
    if verbose:
        # Prices
        prices = card.get('prices', {})
        if prices.get('usd'):
            lines.append(f"Price (USD): ${prices['usd']}")
        if prices.get('usd_foil'):
            lines.append(f"Price (Foil): ${prices['usd_foil']}")
        
        # Legalities
        legalities = card.get('legalities', {})
        legal_formats = [fmt for fmt, status in legalities.items() if status == 'legal']
        if legal_formats:
            lines.append(f"Legal in: {', '.join(legal_formats)}")
        
        # Image
        if card.get('image_uris', {}).get('normal'):
            lines.append(f"Image: {card['image_uris']['normal']}")
        elif card.get('card_faces') and card['card_faces'][0].get('image_uris', {}).get('normal'):
            lines.append(f"Image (Front): {card['card_faces'][0]['image_uris']['normal']}")
    
    return "\n".join(lines)


def format_search_results(data: Dict[str, Any], verbose: bool = False) -> str:
    """Format search results for display."""
    if data.get("object") == "error":
        return f"Error: {data.get('details', 'Unknown error')}"
    
    cards = data.get("data", [])
    total = data.get("total_cards", len(cards))
    has_more = data.get("has_more", False)
    
    lines = [f"Found {total} card(s):\n"]
    
    for card in cards:
        lines.append(format_card(card, verbose))
        lines.append("-" * 40)
    
    if has_more:
        lines.append(f"\n[More results available - use --page to paginate]")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Search Magic: The Gathering cards via Scryfall API")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")
    
    # Search command
    search_parser = subparsers.add_parser("search", help="Search cards with a query")
    search_parser.add_argument("query", help="Search query (Scryfall syntax)")
    search_parser.add_argument("--unique", choices=["cards", "art", "prints"], default="cards")
    search_parser.add_argument("--order", default="name")
    search_parser.add_argument("--dir", choices=["auto", "asc", "desc"], default="auto")
    search_parser.add_argument("--page", type=int, default=1)
    search_parser.add_argument("-v", "--verbose", action="store_true")
    
    # Named card command
    named_parser = subparsers.add_parser("named", help="Get card by name")
    named_group = named_parser.add_mutually_exclusive_group(required=True)
    named_group.add_argument("--exact", help="Exact card name")
    named_group.add_argument("--fuzzy", help="Fuzzy card name match")
    named_parser.add_argument("--set", help="Limit to specific set code")
    named_parser.add_argument("-v", "--verbose", action="store_true")
    
    # Random card command
    random_parser = subparsers.add_parser("random", help="Get a random card")
    random_parser.add_argument("--query", "-q", help="Filter query for random card")
    random_parser.add_argument("-v", "--verbose", action="store_true")
    
    # Autocomplete command
    auto_parser = subparsers.add_parser("autocomplete", help="Get card name suggestions")
    auto_parser.add_argument("partial", help="Partial card name")
    
    # Card by set/number command
    card_parser = subparsers.add_parser("card", help="Get card by set and collector number")
    card_parser.add_argument("identifier", help="Card identifier as 'set/number' (e.g., 'dom/1')")
    card_parser.add_argument("--lang", help="Language code (e.g., 'ja' for Japanese)")
    card_parser.add_argument("-v", "--verbose", action="store_true")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    if args.command == "search":
        result = search_cards(args.query, args.unique, args.order, args.dir, args.page)
        print(format_search_results(result, args.verbose))
    
    elif args.command == "named":
        name = args.exact or args.fuzzy
        exact = args.exact is not None
        result = get_named_card(name, exact, args.set)
        if result.get("object") == "error":
            print(f"Error: {result.get('details', 'Card not found')}")
        else:
            print(format_card(result, args.verbose))
    
    elif args.command == "random":
        result = get_random_card(args.query)
        if result.get("object") == "error":
            print(f"Error: {result.get('details', 'Failed to get random card')}")
        else:
            print(format_card(result, args.verbose))
    
    elif args.command == "autocomplete":
        result = get_autocomplete(args.partial)
        if result.get("object") == "error":
            print(f"Error: {result.get('details', 'Autocomplete failed')}")
        else:
            suggestions = result.get("data", [])
            print(f"Suggestions for '{args.partial}':")
            for name in suggestions:
                print(f"  - {name}")
    
    elif args.command == "card":
        parts = args.identifier.split("/")
        if len(parts) != 2:
            print("Error: Identifier must be in format 'set/number' (e.g., 'dom/1')")
            sys.exit(1)
        set_code, number = parts
        result = get_card_by_set_number(set_code, number, args.lang)
        if result.get("object") == "error":
            print(f"Error: {result.get('details', 'Card not found')}")
        else:
            print(format_card(result, args.verbose))


if __name__ == "__main__":
    main()
```

