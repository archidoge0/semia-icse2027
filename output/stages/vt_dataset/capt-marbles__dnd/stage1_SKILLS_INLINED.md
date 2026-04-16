---
name: dnd
description: D&D 5e toolkit for players and DMs. Roll dice, look up spells and monsters, generate characters, create encounters, and spawn NPCs. Uses the official D&D 5e SRD API.
version: 1.0.0
author: captmarbles
---

# D&D 5e Toolkit

Your complete Dungeons & Dragons 5th Edition assistant! Look up spells, monsters, roll dice, generate characters, encounters, and NPCs.

## Features

🎲 **Dice Roller** - Roll any dice with modifiers  
✨ **Spell Lookup** - Search the entire SRD spell list  
👹 **Monster Stats** - Get full stat blocks for any creature  
⚔️ **Character Generator** - Random characters with stats  
🗡️ **Encounter Builder** - Generate balanced encounters by CR  
👤 **NPC Generator** - Create random NPCs with personality  

## Usage

All commands use the `dnd.py` script.

### Roll Dice

```bash
# Roll 2d6 with +3 modifier
python3 dnd.py roll 2d6+3

# Roll d20
python3 dnd.py roll 1d20

# Roll with negative modifier
python3 dnd.py roll 1d20-2

# Roll multiple dice
python3 dnd.py roll 8d6
```

**Output:**
```
🎲 Rolling 2d6+3
   Rolls: [4 + 5] +3
   Total: 12
```

### Look Up Spells

```bash
# Search for a spell
python3 dnd.py spell --search fireball

# Direct lookup
python3 dnd.py spell fire-bolt

# List all spells
python3 dnd.py spell --list
```

**Output:**
```
✨ Fireball
   Level: 3 Evocation
   Casting Time: 1 action
   Range: 150 feet
   Components: V, S, M
   Duration: Instantaneous
   
   A bright streak flashes from your pointing finger to a point 
   you choose within range and then blossoms with a low roar into 
   an explosion of flame...
```

### Look Up Monsters

```bash
# Search for a monster
python3 dnd.py monster --search dragon

# Direct lookup
python3 dnd.py monster ancient-red-dragon

# List all monsters
python3 dnd.py monster --list
```

**Output:**
```
👹 Adult Red Dragon
   Huge Dragon, chaotic evil
   CR 17 (18,000 XP)
   
   AC: 19
   HP: 256 (19d12+133)
   Speed: walk 40 ft., climb 40 ft., fly 80 ft.
   
   STR 27 | DEX 10 | CON 25
   INT 16 | WIS 13 | CHA 21
   
   Special Abilities:
   • Legendary Resistance (3/Day): If the dragon fails a saving throw...
   
   Actions:
   • Multiattack: The dragon can use its Frightful Presence...
```

### Generate Random Character

```bash
# Generate character with rolled stats
python3 dnd.py character
```

**Output:**
```
⚔️  Elara
   Race: Elf
   Class: Wizard
   
   Stats:
   STR: 10 (+0)
   DEX: 15 (+2)
   CON: 12 (+1)
   INT: 16 (+3)
   WIS: 13 (+1)
   CHA: 8 (-1)
```

### Generate Random Encounter

```bash
# Generate encounter with challenge rating
python3 dnd.py encounter --cr 5

# Random CR
python3 dnd.py encounter
```

**Output:**
```
🎲 Random Encounter (CR ~5)

   2x Troll (CR 5)
      AC 15, HP 84
   1x Ogre (CR 2)
      AC 11, HP 59
```

### Generate Random NPC

```bash
python3 dnd.py npc
```

**Output:**
```
👤 Finn Shadowend
   Race: Halfling
   Occupation: Merchant
   Trait: Curious
```

## Example Prompts for Clawdbot

- *"Roll 2d20 with advantage"* (I'll roll twice!)
- *"Look up the Fireball spell"*
- *"Show me stats for a Beholder"*
- *"Generate a random character"*
- *"Create an encounter for level 5 party"*
- *"Give me an NPC for my tavern scene"*

## JSON Output

Add `--json` to any command for structured output:

```bash
python3 dnd.py roll 2d6 --json
python3 dnd.py spell --search fireball --json
python3 dnd.py character --json
```

## API Source

Uses the official [D&D 5e API](https://www.dnd5eapi.co/) which includes all System Reference Document (SRD) content.

## Tips

- **Spell names** use lowercase with hyphens: `fireball`, `magic-missile`, `cure-wounds`
- **Monster names** same format: `ancient-red-dragon`, `goblin`, `beholder`
- **Search** if unsure of exact name: `--search dragon` will show all dragons
- **Dice format** is flexible: `1d20`, `2d6+5`, `3d8-2`, `100d100`

## Future Ideas

- Initiative tracker
- Treasure generator
- Quest/plot hook generator
- Random dungeon generator
- Party manager
- Campaign notes

Enjoy your adventure! 🐉⚔️✨

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "capt-marbles",
  "slug": "dnd",
  "displayName": "D&D 5e Toolkit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769538624209,
    "commit": "https://github.com/openclaw/skills/commit/2f1ad01867397a726895fe2856b9d52f94a385ad"
  },
  "history": []
}
```

### dnd.py

```python
#!/usr/bin/env python3
"""
D&D 5e Toolkit - Character gen, spells, monsters, dice, and DM tools
Uses the D&D 5e API: https://www.dnd5eapi.co/
"""

import argparse
import json
import random
import sys
import urllib.request
import urllib.error
from typing import List, Dict, Optional

API_BASE = "https://www.dnd5eapi.co/api"


def api_get(endpoint: str) -> Dict:
    """Make GET request to D&D 5e API."""
    url = f"{API_BASE}{endpoint}"
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            return json.loads(response.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        print(f"API Error {e.code}: {e.reason}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Network error: {e.reason}", file=sys.stderr)
        sys.exit(1)


def roll_dice(dice_str: str) -> Dict:
    """Roll dice in XdY+Z format. Returns {rolls, total, modifier}"""
    # Parse XdY+Z or XdY-Z or XdY
    import re
    match = re.match(r'(\d+)d(\d+)([+-]\d+)?', dice_str.lower())
    if not match:
        print(f"Invalid dice format: {dice_str}. Use format like '2d6', '1d20+5', '3d8-2'", file=sys.stderr)
        sys.exit(1)
    
    num_dice = int(match.group(1))
    die_size = int(match.group(2))
    modifier = int(match.group(3) or 0)
    
    rolls = [random.randint(1, die_size) for _ in range(num_dice)]
    total = sum(rolls) + modifier
    
    return {
        'dice': dice_str,
        'rolls': rolls,
        'modifier': modifier,
        'total': total
    }


def cmd_roll(args):
    """Roll dice."""
    result = roll_dice(args.dice)
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        rolls_str = ' + '.join(map(str, result['rolls']))
        mod_str = f" {result['modifier']:+d}" if result['modifier'] != 0 else ""
        print(f"🎲 Rolling {result['dice']}")
        print(f"   Rolls: [{rolls_str}]{mod_str}")
        print(f"   Total: {result['total']}")


def cmd_spell(args):
    """Look up a spell."""
    # Get spell list if searching
    if args.search:
        data = api_get("/spells")
        spells = [s for s in data['results'] if args.search.lower() in s['name'].lower()]
        if not spells:
            print(f"No spells found matching: {args.search}", file=sys.stderr)
            sys.exit(1)
        if len(spells) > 1 and not args.list:
            print(f"Multiple spells found. Use --list or be more specific:")
            for spell in spells[:10]:
                print(f"  - {spell['name']}")
            sys.exit(0)
        spell_index = spells[0]['index']
    elif args.list:
        data = api_get("/spells")
        for spell in data['results']:
            print(spell['name'])
        return
    else:
        # Direct lookup by index (lowercase, hyphens)
        spell_index = args.name.lower().replace(' ', '-')
    
    # Get spell details
    spell = api_get(f"/spells/{spell_index}")
    
    if args.json:
        print(json.dumps(spell, indent=2))
    else:
        print(f"✨ {spell['name']}")
        print(f"   Level: {spell['level']} {spell['school']['name']}")
        print(f"   Casting Time: {spell['casting_time']}")
        print(f"   Range: {spell['range']}")
        print(f"   Components: {', '.join(spell.get('components', []))}")
        print(f"   Duration: {spell['duration']}")
        if spell.get('concentration'):
            print(f"   Concentration: Yes")
        if spell.get('ritual'):
            print(f"   Ritual: Yes")
        print(f"\n   {' '.join(spell['desc'])}")
        if spell.get('higher_level'):
            print(f"\n   At Higher Levels: {' '.join(spell['higher_level'])}")


def cmd_monster(args):
    """Look up a monster."""
    if args.list:
        data = api_get("/monsters")
        for monster in data['results']:
            print(monster['name'])
        return
    
    if args.search:
        data = api_get("/monsters")
        monsters = [m for m in data['results'] if args.search.lower() in m['name'].lower()]
        if not monsters:
            print(f"No monsters found matching: {args.search}", file=sys.stderr)
            sys.exit(1)
        if len(monsters) > 1:
            print(f"Multiple monsters found. Be more specific:")
            for monster in monsters[:10]:
                print(f"  - {monster['name']}")
            sys.exit(0)
        monster_index = monsters[0]['index']
    else:
        monster_index = args.name.lower().replace(' ', '-')
    
    # Get monster details
    monster = api_get(f"/monsters/{monster_index}")
    
    if args.json:
        print(json.dumps(monster, indent=2))
    else:
        print(f"👹 {monster['name']}")
        print(f"   {monster['size']} {monster['type']}, {monster['alignment']}")
        print(f"   CR {monster['challenge_rating']} ({monster['xp']} XP)")
        print(f"\n   AC: {monster['armor_class'][0]['value']}")
        print(f"   HP: {monster['hit_points']} ({monster['hit_dice']})")
        print(f"   Speed: {', '.join(f'{k} {v}' for k, v in monster['speed'].items())}")
        print(f"\n   STR {monster['strength']} | DEX {monster['dexterity']} | CON {monster['constitution']}")
        print(f"   INT {monster['intelligence']} | WIS {monster['wisdom']} | CHA {monster['charisma']}")
        
        if monster.get('special_abilities'):
            print(f"\n   Special Abilities:")
            for ability in monster['special_abilities'][:3]:
                print(f"   • {ability['name']}: {ability['desc']}")
        
        if monster.get('actions'):
            print(f"\n   Actions:")
            for action in monster['actions'][:3]:
                print(f"   • {action['name']}: {action['desc']}")


def cmd_character(args):
    """Generate random character."""
    # Get races and classes
    races = api_get("/races")['results']
    classes = api_get("/classes")['results']
    
    race = random.choice(races)
    char_class = random.choice(classes)
    
    # Roll stats
    stats = {
        'STR': sum(sorted([random.randint(1, 6) for _ in range(4)])[1:]),
        'DEX': sum(sorted([random.randint(1, 6) for _ in range(4)])[1:]),
        'CON': sum(sorted([random.randint(1, 6) for _ in range(4)])[1:]),
        'INT': sum(sorted([random.randint(1, 6) for _ in range(4)])[1:]),
        'WIS': sum(sorted([random.randint(1, 6) for _ in range(4)])[1:]),
        'CHA': sum(sorted([random.randint(1, 6) for _ in range(4)])[1:])
    }
    
    # Random name
    first_names = ['Aldric', 'Brynn', 'Cedric', 'Elara', 'Finn', 'Gwen', 'Hilda', 'Ivan', 'Jora', 'Kael', 'Luna', 'Magnus']
    name = random.choice(first_names)
    
    if args.json:
        print(json.dumps({
            'name': name,
            'race': race['name'],
            'class': char_class['name'],
            'stats': stats
        }, indent=2))
    else:
        print(f"⚔️  {name}")
        print(f"   Race: {race['name']}")
        print(f"   Class: {char_class['name']}")
        print(f"\n   Stats:")
        for stat, value in stats.items():
            modifier = (value - 10) // 2
            print(f"   {stat}: {value} ({modifier:+d})")


def cmd_encounter(args):
    """Generate random encounter."""
    cr = args.cr or random.choice([0.5, 1, 2, 3, 5])
    
    # Get monsters
    data = api_get("/monsters")
    all_monsters = data['results']
    
    # Filter by CR (approximately)
    suitable = []
    for m in all_monsters:
        monster = api_get(f"/monsters/{m['index']}")
        if abs(monster['challenge_rating'] - cr) <= 2:
            suitable.append(monster)
    
    if not suitable:
        print(f"No monsters found near CR {cr}", file=sys.stderr)
        sys.exit(1)
    
    # Pick 1-3 monsters
    num_monsters = random.randint(1, 3)
    encounter = random.sample(suitable, min(num_monsters, len(suitable)))
    
    print(f"🎲 Random Encounter (CR ~{cr})\n")
    for monster in encounter:
        count = random.randint(1, 4) if monster['challenge_rating'] < 1 else random.randint(1, 2)
        print(f"   {count}x {monster['name']} (CR {monster['challenge_rating']})")
        print(f"      AC {monster['armor_class'][0]['value']}, HP {monster['hit_points']}")


def cmd_npc(args):
    """Generate random NPC."""
    first_names = ['Aldric', 'Brynn', 'Cedric', 'Elara', 'Finn', 'Gwendolyn', 'Hilda', 'Ivan', 'Jora', 'Kael']
    last_names = ['Blackwood', 'Stormwind', 'Ironforge', 'Moonwhisper', 'Shadowend', 'Brightblade', 'Darkwater']
    
    races = ['Human', 'Elf', 'Dwarf', 'Halfling', 'Gnome', 'Half-Orc', 'Tiefling', 'Dragonborn']
    occupations = ['Blacksmith', 'Tavern Keeper', 'Merchant', 'Guard', 'Wizard', 'Cleric', 'Farmer', 'Noble', 'Thief', 'Bard']
    traits = ['friendly', 'suspicious', 'greedy', 'helpful', 'fearful', 'arrogant', 'curious', 'wise', 'grumpy', 'cheerful']
    
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    race = random.choice(races)
    occupation = random.choice(occupations)
    trait = random.choice(traits)
    
    print(f"👤 {name}")
    print(f"   Race: {race}")
    print(f"   Occupation: {occupation}")
    print(f"   Trait: {trait.capitalize()}")


def main():
    parser = argparse.ArgumentParser(
        description="D&D 5e Toolkit - Characters, spells, monsters, dice, and more",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  dnd.py roll 2d6+3
  dnd.py roll 1d20
  dnd.py spell --search fireball
  dnd.py monster --search dragon
  dnd.py character
  dnd.py encounter --cr 5
  dnd.py npc
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', required=True)
    
    # Roll dice
    roll = subparsers.add_parser('roll', help='Roll dice (XdY+Z format)')
    roll.add_argument('dice', help='Dice to roll (e.g., 2d6, 1d20+5, 3d8-2)')
    roll.add_argument('--json', action='store_true', help='JSON output')
    
    # Spell lookup
    spell = subparsers.add_parser('spell', help='Look up a spell')
    spell.add_argument('name', nargs='?', help='Spell name')
    spell.add_argument('--search', '-s', help='Search for spell')
    spell.add_argument('--list', '-l', action='store_true', help='List all spells')
    spell.add_argument('--json', action='store_true', help='JSON output')
    
    # Monster lookup
    monster = subparsers.add_parser('monster', help='Look up a monster')
    monster.add_argument('name', nargs='?', help='Monster name')
    monster.add_argument('--search', '-s', help='Search for monster')
    monster.add_argument('--list', '-l', action='store_true', help='List all monsters')
    monster.add_argument('--json', action='store_true', help='JSON output')
    
    # Character generator
    char = subparsers.add_parser('character', help='Generate random character')
    char.add_argument('--json', action='store_true', help='JSON output')
    
    # Encounter generator
    encounter = subparsers.add_parser('encounter', help='Generate random encounter')
    encounter.add_argument('--cr', type=float, help='Challenge rating')
    
    # NPC generator
    npc = subparsers.add_parser('npc', help='Generate random NPC')
    
    args = parser.parse_args()
    
    commands = {
        'roll': cmd_roll,
        'spell': cmd_spell,
        'monster': cmd_monster,
        'character': cmd_character,
        'encounter': cmd_encounter,
        'npc': cmd_npc,
    }
    
    commands[args.command](args)


if __name__ == '__main__':
    main()
```

