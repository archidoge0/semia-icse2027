---
name: plant-tracker
description: Personal plant and garden management for gardeners. Track your plants, set care schedules, and monitor growth. Use when you need to manage your garden, track watering/fertilizing schedules, or maintain plant inventories. Security: file exports are restricted to safe directories only (workspace, home, /tmp). Perfect for home gardeners, indoor plant enthusiasts, and anyone growing their own food.
---

# Plant Tracker

Manage your plants and garden with structured tracking and care schedules.

## Quick Start

### Add a plant to your collection
```bash
plant_tracker.py add "<plant_name>" --species "<species>" --location "<location>"
```

### List all plants
```bash
plant_tracker.py list
```

### Show plant details
```bash
plant_tracker.py show "<plant_name>"
```

### Record care (watering, fertilizing, etc.)
```bash
plant_tracker.py care "<plant_name>" --action "<action>" [notes]
```

### Search plants
```bash
plant_tracker.py search "<query>"
```

### Export plant data
```bash
plant_tracker.py export "<output_file>"
```

## Usage Patterns

### For indoor plant collections
Track houseplants with care schedules:
```bash
# Add your plants
plant_tracker.py add "Snake Plant" --species "Sansevieria trifasciata" --location "Living Room - North Window"
plant_tracker.py add "Monstera" --species "Monstera deliciosa" --location "Bedroom - East Window"
plant_tracker.py add "Pothos" --species "Epipremnum aureum" --location "Bathroom"

# Record watering
plant_tracker.py care "Snake Plant" --action "water" "Watered thoroughly, let drain"
plant_tracker.py care "Monstera" --action "water" "Watered until runoff, humidity 60%"

# Check what needs attention
plant_tracker.py list
```

### For vegetable gardens
Track your edible plants with planting dates and harvests:
```bash
# Add vegetables
plant_tracker.py add "Tomatoes" --species "Solanum lycopersicum" --location "Backyard - Bed 3" --planted "2026-04-15"
plant_tracker.py add "Basil" --species "Ocimum basilicum" --location "Backyard - Container" --planted "2026-05-01"
plant_tracker.py add "Lettuce" --species "Lactuca sativa" --location "Front Yard - Raised Bed" --planted "2026-04-20"

# Record care and harvests
plant_tracker.py care "Tomatoes" --action "water" "Deep watering, weather hot"
plant_tracker.py care "Tomatoes" --action "fertilize" "Added organic tomato fertilizer"
plant_tracker.py care "Basil" --action "harvest" "Harvested 20 leaves for pesto"

# See what's ready to harvest
plant_tracker.py search "harvest"
```

### For flower gardens
Track ornamental plants and seasonal care:
```bash
# Add flowers
plant_tracker.py add "Roses" --species "Rosa" --location "Front Garden" --planted "2025-03-10"
plant_tracker.py add "Lavender" --species "Lavandula" --location "Side Garden" --planted "2025-04-20"
plant_tracker.py add "Sunflowers" --species "Helianthus annuus" --location "Backyard" --planted "2026-05-15"

# Record seasonal care
plant_tracker.py care "Roses" --action "prune" "Spring pruning, removed dead wood"
plant_tracker.py care "Lavender" --action "prune" "Post-bloom pruning to encourage new growth"
plant_tracker.py care "Sunflowers" --action "harvest" "Harvested seeds for next year"
```

### For multi-garden management
Track plants across different locations:
```bash
# Indoor plants
plant_tracker.py add "Peace Lily" --location "Living Room"
plant_tracker.py add "Fiddle Leaf Fig" --location "Bedroom"

# Outdoor beds
plant_tracker.py add "Peppers" --location "Backyard - Bed 1"
plant_tracker.py add "Carrots" --location "Backyard - Bed 2"

# Community garden plot
plant_tracker.py add "Squash" --location "Community Plot A - Row 3"

# Filter by location
plant_tracker.py search "Bedroom"
plant_tracker.py search "Backyard"
```

## Actions Reference

### Available care actions
- `water` - Watering schedule
- `fertilize` - Adding nutrients/compost
- `prune` - Trimming and shaping
- `harvest` - Collecting fruits/vegetables/herbs
- `repot` - Moving to a larger container
- `plant` - Initial planting or transplanting
- `pesticide` - Pest treatment
- `inspect` - General health check
- `note` - General observation

## Security

### Path Validation
The `export` function validates output paths to prevent malicious writes:
- ✅ Allowed: `~/.openclaw/workspace/`, `/tmp/`, and home directory
- ❌ Blocked: System paths (`/etc/`, `/usr/`, `/var/`, etc.)
- ❌ Blocked: Sensitive dotfiles (`~/.bashrc`, `~/.ssh`, etc.)

## Data Storage

- All plant data is stored in: `~/.openclaw/workspace/plants_db.json`
- Each plant tracks: name, species, location, planting date, care history
- Care history includes: action, timestamp, notes
- JSON format makes it easy to backup or migrate

## Search Features

- Case-insensitive search across all plants
- Matches plant names, species, locations, and care notes
- Shows full plant details with care history
- Perfect for finding specific plants or care patterns

## Examples

### New garden setup
```bash
# Plan and track your new garden
plant_tracker.py add "Tomatoes - Beefsteak" --species "Solanum lycopersicum" --location "Backyard - Bed 1" --planted "2026-04-15"
plant_tracker.py add "Tomatoes - Cherry" --species "Solanum lycopersicum" --location "Backyard - Bed 1" --planted "2026-04-15"
plant_tracker.py add "Bell Peppers" --species "Capsicum annuum" --location "Backyard - Bed 2" --planted "2026-04-20"
plant_tracker.py add "Cucumbers" --species "Cucumis sativus" --location "Trellis - South Wall" --planted "2026-05-01"

# Export your garden plan
plant_tracker.py export "~/garden-planting-plan.md"
```

### Weekly garden maintenance
```bash
# Check your garden
plant_tracker.py list

# Record this week's care
plant_tracker.py care "Tomatoes - Beefsteak" --action "water" "Deep watering, mulch added"
plant_tracker.py care "Bell Peppers" --action "fertilize" "Added compost, plants look healthy"
plant_tracker.py care "Cucumbers" --action "inspect" "Found aphids on some leaves, treated with neem oil"
```

### Track growth and yields
```bash
# Record harvests
plant_tracker.py care "Tomatoes - Cherry" --action "harvest" "Harvested 2 cups, sweet and juicy"
plant_tracker.py care "Bell Peppers" --action "harvest" "Harvested 3 peppers, good size"
plant_tracker.py care "Cucumbers" --action "harvest" "Harvested 5 cucumbers, about 15cm each"

# Review harvest history
plant_tracker.py search "harvest"
```

## Best Practices

1. **Use descriptive names** - "Tomatoes - Beefsteak" not just "Tomatoes"
2. **Include planting dates** - helps track age and harvest windows
3. **Be specific with locations** - "Backyard - Bed 1" not just "Garden"
4. **Record care regularly** - builds history for future reference
5. **Note observations** - pests, diseases, flowering, fruiting
6. **Export regularly** - backup your plant data

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "johstracke",
  "slug": "plant-tracker",
  "displayName": "Plant Tracker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770548107791,
    "commit": "https://github.com/openclaw/skills/commit/3be66fc1677b6b09b7b716223dace790b9aba517"
  },
  "history": []
}
```

### scripts/plant_tracker.py

```python
#!/usr/bin/env python3
"""
Plant tracker - stores and manages plant information and care schedules.
Usage: python3 plant_tracker.py add "<name>" --species "<species>" --location "<location>"
       python3 plant_tracker.py list
       python3 plant_tracker.py show "<name>"
       python3 plant_tracker.py care "<name>" --action "<action>" [notes]
       python3 plant_tracker.py search "<query>"
       python3 plant_tracker.py export <output_file>
"""

import json
import sys
import argparse
from pathlib import Path
from datetime import datetime

DB_PATH = Path.home() / ".openclaw" / "workspace" / "plants_db.json"

VALID_ACTIONS = [
    "water", "fertilize", "prune", "harvest", "repot",
    "plant", "pesticide", "inspect", "note"
]

def load_db():
    """Load plant database from JSON file."""
    if not DB_PATH.exists():
        return {"plants": {}}
    try:
        with open(DB_PATH, 'r') as f:
            return json.load(f)
    except:
        return {"plants": {}}

def save_db(db):
    """Save plant database to JSON file."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(DB_PATH, 'w') as f:
        json.dump(db, f, indent=2)

def add_plant(name, species=None, location=None, planted=None, notes=None):
    """Add a plant to the database."""
    db = load_db()
    plants = db["plants"]

    if name in plants:
        print(f"❌ Plant '{name}' already exists. Use 'show' to view details.")
        return False

    plants[name] = {
        "species": species,
        "location": location,
        "planted": planted,
        "notes": notes,
        "created": datetime.now().isoformat(),
        "care_history": []
    }

    save_db(db)
    print(f"✓ Added plant: {name}")
    if species:
        print(f"  Species: {species}")
    if location:
        print(f"  Location: {location}")
    if planted:
        print(f"  Planted: {planted}")
    return True

def list_plants():
    """List all plants."""
    db = load_db()
    plants = db["plants"]

    if not plants:
        print("🌱 No plants in your collection yet.")
        print("   Use 'add' to start tracking your plants.")
        return

    print("\n🌿 Your Plants:")
    print("-" * 70)
    for name, data in sorted(plants.items()):
        species = f" ({data['species']})" if data.get('species') else ""
        location = f" | 📍 {data['location']}" if data.get('location') else ""
        care_count = len(data.get('care_history', []))
        last_care = ""
        if care_count > 0:
            last_care = f" | Last: {data['care_history'][-1]['action']}"
        print(f"  • {name}{species}{location}{last_care}")
    print()

def show_plant(name):
    """Show detailed information for a plant."""
    db = load_db()
    plants = db["plants"]

    if name not in plants:
        print(f"❌ Plant '{name}' not found.")
        print("   Use 'list' to see all plants.")
        return False

    data = plants[name]
    print(f"\n🌿 {name}")
    print("=" * 70)

    if data.get('species'):
        print(f"Species:     {data['species']}")
    if data.get('location'):
        print(f"Location:    {data['location']}")
    if data.get('planted'):
        print(f"Planted:     {data['planted']}")
    print(f"Added:       {data['created'][:10]}")

    if data.get('notes'):
        print(f"\nNotes: {data['notes']}")

    care_history = data.get('care_history', [])
    if care_history:
        print(f"\n📝 Care History ({len(care_history)} entries):")
        print("-" * 70)
        # Show last 10 entries in reverse order
        recent = list(reversed(care_history))[-10:]
        for entry in recent:
            ts = entry["timestamp"][:19].replace("T", " ")
            action = entry["action"]
            notes = f" - {entry['notes']}" if entry.get('notes') else ""
            print(f"  {ts} | {action.upper()}{notes}")
        if len(care_history) > 10:
            print(f"  ... and {len(care_history) - 10} more entries")
    else:
        print(f"\n📝 No care history yet.")

    print()
    return True

def record_care(name, action, notes=None):
    """Record care action for a plant."""
    db = load_db()
    plants = db["plants"]

    if name not in plants:
        print(f"❌ Plant '{name}' not found.")
        print("   Use 'list' to see all plants.")
        return False

    if action not in VALID_ACTIONS:
        print(f"❌ Invalid action: {action}")
        print(f"   Valid actions: {', '.join(VALID_ACTIONS)}")
        return False

    entry = {
        "action": action,
        "timestamp": datetime.now().isoformat(),
        "notes": notes
    }

    plants[name]["care_history"].append(entry)
    save_db(db)
    print(f"✓ Recorded {action} for {name}")
    if notes:
        print(f"  Note: {notes}")
    return True

def search(query):
    """Search plants by name, species, location, or care notes."""
    db = load_db()
    plants = db["plants"]

    if not plants:
        print("🌱 No plants to search.")
        return

    query_lower = query.lower()
    results = []

    for name, data in plants.items():
        matches = []

        # Search plant name
        if query_lower in name.lower():
            matches.append("name")

        # Search species
        if data.get('species') and query_lower in data['species'].lower():
            matches.append("species")

        # Search location
        if data.get('location') and query_lower in data['location'].lower():
            matches.append("location")

        # Search care history
        for entry in data.get('care_history', []):
            if query_lower in entry.get('action', '').lower():
                matches.append("care")
            if entry.get('notes') and query_lower in entry['notes'].lower():
                matches.append("care")

        if matches:
            results.append({
                "name": name,
                "data": data,
                "matches": set(matches)
            })

    if not results:
        print(f"🔍 No results for '{query}'")
        return

    print(f"\n🔍 Search results for '{query}':")
    print("-" * 70)
    for r in results:
        matches_str = ", ".join(sorted(r["matches"]))
        print(f"\n  🌿 {r['name']} (matched: {matches_str})")
        if r['data'].get('species'):
            print(f"     Species: {r['data']['species']}")
        if r['data'].get('location'):
            print(f"     Location: {r['data']['location']}")
    print()

def export_plants(output_file):
    """Export all plants to a markdown file."""
    db = load_db()
    plants = db["plants"]

    if not plants:
        print("🌱 No plants to export.")
        return False

    # Security: Validate output path
    output_path = Path(output_file)
    if not is_safe_path(output_path):
        print(f"❌ Security error: Cannot write to '{output_path}'")
        print("   Path must be within workspace or home directory (not system paths)")
        return False

    # Ensure parent directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)

    md = f"# Plant Collection\n\n"
    md += f"**Total Plants:** {len(plants)}\n"
    md += f"**Exported:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
    md += "---\n\n"

    for name, data in sorted(plants.items()):
        md += f"## {name}\n\n"
        if data.get('species'):
            md += f"**Species:** {data['species']}\n\n"
        if data.get('location'):
            md += f"**Location:** {data['location']}\n\n"
        if data.get('planted'):
            md += f"**Planted:** {data['planted']}\n\n"
        if data.get('notes'):
            md += f"**Notes:** {data['notes']}\n\n"

        care_history = data.get('care_history', [])
        if care_history:
            md += f"**Care History ({len(care_history)} entries):**\n\n"
            for entry in care_history[-20:]:  # Last 20 entries
                ts = entry["timestamp"][:19].replace("T", " ")
                action = entry["action"]
                notes = f" - {entry['notes']}" if entry.get('notes') else ""
                md += f"- {ts}: {action.upper()}{notes}\n"
            if len(care_history) > 20:
                md += f"- ... and {len(care_history) - 20} more entries\n"
            md += "\n"

        md += "---\n\n"

    output_path.write_text(md)
    print(f"✓ Exported {len(plants)} plants to {output_path}")
    return True

def is_safe_path(filepath):
    """Check if file path is within safe directories (workspace, home, or /tmp)."""
    try:
        path = Path(filepath).expanduser().resolve()
        workspace = Path.home() / ".openclaw" / "workspace"
        home = Path.home()
        tmp = Path("/tmp")

        path_str = str(path)
        workspace_str = str(workspace.resolve())
        home_str = str(home.resolve())
        tmp_str = str(tmp.resolve())

        in_workspace = path_str.startswith(workspace_str)
        in_home = path_str.startswith(home_str)
        in_tmp = path_str.startswith(tmp_str)

        # Block system paths
        system_dirs = ["/etc", "/usr", "/var", "/root", "/bin", "/sbin", "/lib", "/lib64", "/opt", "/boot", "/proc", "/sys"]
        blocked = any(path_str.startswith(d) for d in system_dirs)

        # Block sensitive dotfiles in home directory
        sensitive_patterns = [".ssh", ".bashrc", ".zshrc", ".profile", ".bash_profile", ".config/autostart"]
        for pattern in sensitive_patterns:
            if pattern in path_str:
                blocked = True
                break

        return (in_workspace or in_tmp or in_home) and not blocked
    except Exception:
        return False

def main():
    if len(sys.argv) < 2:
        print("Plant Tracker - Usage:")
        print("  add <name> [--species S] [--location L] [--planted D] [--notes N]")
        print("  list                           - List all plants")
        print("  show <name>                   - Show plant details")
        print("  care <name> --action A [notes] - Record care action")
        print("  search <query>                - Search plants")
        print("  export <output_file>           - Export plants to markdown")
        print("\nValid actions:", ", ".join(VALID_ACTIONS))
        return

    command = sys.argv[1]

    if command == "add":
        parser = argparse.ArgumentParser(description="Add a plant")
        parser.add_argument("name", help="Plant name")
        parser.add_argument("--species", help="Plant species")
        parser.add_argument("--location", help="Plant location")
        parser.add_argument("--planted", help="Date planted")
        parser.add_argument("--notes", help="Additional notes")
        args = parser.parse_args(sys.argv[2:])
        add_plant(args.name, args.species, args.location, args.planted, args.notes)

    elif command == "list":
        list_plants()

    elif command == "show":
        if len(sys.argv) < 3:
            print("Usage: show <name>")
            return
        show_plant(sys.argv[2])

    elif command == "care":
        parser = argparse.ArgumentParser(description="Record care action")
        parser.add_argument("name", help="Plant name")
        parser.add_argument("--action", required=True, help="Care action")
        parser.add_argument("notes", nargs='?', help="Care notes")
        args = parser.parse_args(sys.argv[2:])
        record_care(args.name, args.action, args.notes)

    elif command == "search":
        if len(sys.argv) < 3:
            print("Usage: search <query>")
            return
        search(sys.argv[2])

    elif command == "export":
        if len(sys.argv) < 3:
            print("Usage: export <output_file>")
            return
        export_plants(sys.argv[2])

    else:
        print(f"❌ Unknown command: {command}")

if __name__ == "__main__":
    main()
```

