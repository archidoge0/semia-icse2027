---
name: earl-display-control
description: >-
  Manage Earl's TV dashboard (VisuoSpatial Sketchpad) — wake the display,
  restart the local server, launch the kiosk browser, and update Earl's mind
  (mood, house stuff, hot takes, sketchpad doodles, weather). Use when asked to
  "wake Earl", "update the TV", "post house stuff", "add a hot take",
  "refresh the dashboard", "update Earl's mood", or when the display shows
  "Earl is sleeping" / "Could not sync".
metadata:
  openclaw:
    emoji: "📺"
    os: [darwin, win32, linux]
    requires:
      bins: [python3]
  homepage: https://github.com/recozers/earl-display-control
---

# Earl Display Control

Skill for managing the VisuoSpatial Sketchpad — Earl's living-room TV dashboard. This covers starting the HTTP server, launching the kiosk browser, and updating `earl_mind.json` via the Python API.

All file paths below use `{baseDir}` to mean this skill's root directory (the repo root containing `VisuoSpatialSketchpad/`).

## Quick Response Checklist

1. **Wake requests** ("Earl wake up", "Could not sync", "Earl is sleeping")
   - Start the local server (see [Server Management](#server-management))
   - Launch the kiosk browser (see [Launching the Kiosk](#launching-the-kiosk))
   - Confirm health: watch for `GET /earl_mind.json ... 200` in the server log
2. **Content updates** (mood, house stuff, hot takes, doodles, weather)
   - Use the `EarlMind` API from `{baseDir}/VisuoSpatialSketchpad/earl_api.py`
   - Relaunch the kiosk after changes if the display looks stale

## Server Management

Start the HTTP server from the `VisuoSpatialSketchpad` directory:

```bash
cd {baseDir}/VisuoSpatialSketchpad && python3 -m http.server 8000
```

Background the process so the shell prompt returns.

### Killing a stuck server

**macOS / Linux:**
```bash
lsof -ti:8000 | xargs kill -9
```

**Windows (PowerShell):**
```powershell
Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess | Stop-Process -Force
```

## Launching the Kiosk

**macOS:**
```bash
open -a "Google Chrome" --args --kiosk http://localhost:8000/sketchpad.html
```
If Chrome is unavailable, Safari works too:
```bash
open -a Safari http://localhost:8000/sketchpad.html
```

**Windows (PowerShell):**
```powershell
Start-Process msedge.exe '--kiosk http://localhost:8000/sketchpad.html --edge-kiosk-type=fullscreen'
```

**Linux:**
```bash
xdg-open http://localhost:8000/sketchpad.html
```
Or for a true kiosk with Chromium:
```bash
chromium-browser --kiosk http://localhost:8000/sketchpad.html
```

Always relaunch after a wake cycle — the browser may cache the old page.

## EarlMind API Reference

All methods live in `{baseDir}/VisuoSpatialSketchpad/earl_api.py`. Run from the `VisuoSpatialSketchpad` directory:

```python
from earl_api import EarlMind
mind = EarlMind()
```

Each mutating method auto-saves and bumps `meta.last_updated` / `meta.update_count`.

### Method Reference

| Method | Purpose | Key Parameters |
|--------|---------|----------------|
| `set_mood(mood, energy, vibe, expression)` | Set Earl's mood and inner monologue | `mood`: str, `energy`: 0-1 float, `vibe`: str, `expression`: str |
| `set_photo(url, caption)` | Set Earl's header photo | `url`: str (URL or local path), `caption`: str |
| `post_house_stuff(title, detail, priority, category, icon)` | Add a household reminder | `priority`: "high"/"medium"/"low", `icon`: emoji str |
| `resolve_house_stuff(item_id)` | Remove a resolved item by ID | `item_id`: str (e.g. "hs_a1b2c3") |
| `clear_house_stuff()` | Clear all house stuff items | — |
| `update_room(room_id, status, notes, attention)` | Update a room's state | `attention`: 0-1 float |
| `add_room(room_id, name, x, y, icon, status, notes, attention)` | Add a new room | `x`, `y`: 0-1 normalized position |
| `sweep()` | Log a full house sweep | — |
| `hot_take(topic, take, heat, emoji)` | Add or update a hot take | `heat`: 0-1 float, updates if topic exists |
| `drop_take(topic)` | Remove a hot take by topic | — |
| `doodle(label, x, y, size, color, note)` | Place an emoji doodle on the sketchpad | `x`, `y`: 0-1, `size`: px, `color`: hex |
| `sketch_note(text, x, y, size, color)` | Place a text note on the sketchpad | Same as doodle |
| `clear_sketchpad()` | Wipe the sketchpad clean | — |
| `learn_pattern(pattern, confidence, observations)` | Record a long-term pattern | `confidence`: 0-1, `observations`: int |
| `summary()` | Get a human-readable state summary | Returns str |
| `snapshot()` | Get the raw mind dict | Returns dict |

### Common Examples

```python
# Set mood
mind.set_mood("happy", energy=0.9, vibe="Sun's out, vibes are immaculate.")

# Post a house reminder
mind.post_house_stuff("Bins go out tonight", detail="Wednesday again.", priority="high", category="chores", icon="🗑️")

# Drop a hot take
mind.hot_take("Pineapple on pizza", "Controversial but I respect the audacity.", heat=0.6, emoji="🍕")

# Doodle on the sketchpad
mind.doodle("🌧️", x=0.3, y=0.2, size=30, note="Rain starting")

# Log a pattern
mind.learn_pattern("The cat sits by the window at 3pm", confidence=0.7, observations=5)
```

### Weather Update

Run the weather helper to fetch live Open-Meteo data, update mood/energy, and drop a weather doodle:

```bash
cd {baseDir}/VisuoSpatialSketchpad && python3 update_weather_ping.py
```

## earl_mind.json Schema

The dashboard reads `{baseDir}/VisuoSpatialSketchpad/earl_mind.json`. Top-level structure:

```
{
  "identity":          { name, role, mood, energy (0-1), current_vibe, avatar_expression, photo, photo_caption }
  "spatial_awareness": { house_name, location: { latitude, longitude, timezone, temperature_unit, wind_speed_unit }, last_sweep, rooms: [...] }
  "house_stuff":       { items: [{ id, title, detail, priority, category, icon }] }
  "earl_unplugged":    [{ id, topic, take, heat (0-1), emoji, date }]
  "sketchpad":         { canvas: [{ id, type ("doodle"|"note"), label, x, y, size, color, note }] }
  "long_term_patterns": [{ pattern, confidence (0-1), observations }]
  "meta":              { schema_version, last_updated (ISO 8601), update_count }
}
```

If you edit JSON directly, always bump `meta.last_updated` and `meta.update_count`, and write with `ensure_ascii=False, indent=2`.

## Troubleshooting

- **Server keeps dying** — Check for duplicate python processes. On macOS/Linux: `lsof -i:8000`. On Windows: `Get-Process python`.
- **Browser won't go fullscreen** — Kill stray browser processes first. macOS: `pkill -f "Google Chrome"`. Windows: `taskkill /IM msedge.exe /F`.
- **Content not updating** — Relaunch the kiosk to bust any cache. Verify the JSON saved correctly.
- **Weather not working** — Check that `spatial_awareness.location.latitude` and `longitude` are set (not 0.0) in `earl_mind.json`.
- **Import error** — Make sure you run Python from the `VisuoSpatialSketchpad` directory, or add it to `sys.path`.

## Tight Loop

Restart server -> launch kiosk -> apply content changes -> relaunch kiosk if needed. Follow this every time the house texts "wake up".

## [Additional Markdown]

### README.md

# Earl Display Control

Earl is a house guardian AI whose mind lives on the living room TV. This project powers that display — a full-screen kiosk dashboard called the **VisuoSpatial Sketchpad** that shows Earl's mood, thoughts, household tasks, hot takes, and hand-drawn doodles in real time.

## What It Looks Like

The TV displays a warm, wood-grain-textured dashboard with three main panels:

- **Earl's Sketchpad** — a cork board filled with doodles, sticky notes, and emoji markers
- **Important House Stuff** — a priority-coded task list for household reminders (bins night, errands, etc.)
- **Earl Unplugged** — Earl's hot takes on life, rated by heat level

A header bar shows Earl's current mood, energy level, live weather with a 3-day forecast, and whatever's on his mind right now. A footer tracks long-term patterns he's noticed around the house.

The display refreshes every 5 seconds from a local JSON file, so updates appear almost immediately.

## How It Works

Everything runs locally on the machine connected to the TV:

1. A simple Python HTTP server (`python -m http.server 8000`) serves the dashboard
2. Microsoft Edge runs in kiosk mode pointing at `http://localhost:8000/sketchpad.html`
3. The dashboard reads `earl_mind.json` — a JSON file that holds Earl's entire mental state
4. AI agents (or helper scripts) update that JSON file through a Python API

### The Python API

The `EarlMind` class in `earl_api.py` provides methods for updating every part of Earl's state:

```python
from earl_api import EarlMind

mind = EarlMind()

# Set Earl's mood and energy
mind.set_mood("happy", energy=0.9, vibe="Just noticed the sunset...")

# Post a household reminder
mind.post_house_stuff(
    title="Bins go out tonight",
    detail="It's Wednesday again.",
    priority="high",
    category="chores",
    icon="🗑️"
)

# Share a hot take
mind.hot_take("Pineapple on pizza", "Controversial but I respect the audacity", heat=0.6, emoji="🍕")

# Drop a doodle on the sketchpad
mind.doodle("🌧️", x=0.3, y=0.2, size=30, note="Rain starting")

# Log a long-term pattern
mind.learn_pattern("The cat sits by the window at 3pm", confidence=0.7, observations=5)

# Persist changes to disk
mind.save()
```

### Helper Scripts

| Script | What it does |
| --- | --- |
| `update_weather_ping.py` | Fetches live weather from Open-Meteo and updates Earl's mood + sketchpad |
| `update_vibe.py` | Changes Earl's current vibe message |
| `update_house_stuff.py` | Adds tasks to the Important House Stuff board |
| `reorder_take.py` | Reorders Earl's hot takes |
| `remove_noise_take.py` | Removes a specific hot take |
| `update_mind.py` | General-purpose helper for updating the mind state |

All scripts live in the `VisuoSpatialSketchpad/` directory.

## Getting Started

### Prerequisites

- Python 3
- A browser with kiosk/fullscreen support (Chrome, Edge, or Chromium recommended)

### Setup

1. Clone this repo
2. Copy the template state file to create your live state:
   ```bash
   cp VisuoSpatialSketchpad/earl_mind.template.json VisuoSpatialSketchpad/earl_mind.json
   ```
3. Configure your location in `earl_mind.json` — edit the `spatial_awareness` section:
   ```json
   "spatial_awareness": {
     "house_name": "My House",
     "location": {
       "latitude": 40.7128,
       "longitude": -74.0060,
       "timezone": "America/New_York",
       "temperature_unit": "fahrenheit",
       "wind_speed_unit": "mph"
     }
   }
   ```
   Set `latitude` and `longitude` to your coordinates for live weather. Leave them at `0.0` to disable weather.
4. Start the server:
   ```bash
   cd VisuoSpatialSketchpad
   python -m http.server 8000
   ```
5. Open the dashboard in a browser at `http://localhost:8000/sketchpad.html`, or launch a full-screen kiosk:

   **macOS:**
   ```bash
   open -a "Google Chrome" --args --kiosk http://localhost:8000/sketchpad.html
   ```
   **Windows:**
   ```powershell
   Start-Process msedge.exe '--kiosk http://localhost:8000/sketchpad.html --edge-kiosk-type=fullscreen'
   ```
   **Linux:**
   ```bash
   chromium-browser --kiosk http://localhost:8000/sketchpad.html
   ```

Earl's TV is now live. Update `earl_mind.json` (directly or via the API) and the display will pick up changes within seconds.

## Project Structure

```
earl-display-control/
├── VisuoSpatialSketchpad/
│   ├── sketchpad.html              # The TV dashboard UI
│   ├── earl_api.py                  # Python API for updating Earl's state
│   ├── earl_mind.template.json      # Starter state (copy to earl_mind.json)
│   ├── update_weather_ping.py       # Weather updater
│   ├── update_vibe.py               # Vibe message updater
│   ├── update_house_stuff.py        # House task updater
│   ├── reorder_take.py              # Hot take reorderer
│   ├── remove_noise_take.py         # Hot take remover
│   └── update_mind.py               # General state updater
├── skills/earl-display-control/
│   └── SKILL.md                     # Skill definition (source copy)
├── SKILL.md                         # Skill definition (ClawHub root)
└── README.md
```

## OpenClaw Skill

This project includes an [OpenClaw](https://github.com/anthropics/claude-code) skill that lets AI agents manage the display. The skill works on macOS, Windows, and Linux.

### Install from ClawHub

```bash
openclaw skill install earl-display-control
```

### Install manually

Copy the skill directory into your OpenClaw skills folder:

```bash
# macOS / Linux
cp -r skills/earl-display-control ~/.openclaw/skills/

# Windows (PowerShell)
Copy-Item -Recurse skills\earl-display-control $env:USERPROFILE\.openclaw\skills\
```

Once installed, the skill is available as `/earl-display-control` in any Claude Code session. It requires `python3` on your PATH.

## Privacy

The live `earl_mind.json` file is gitignored and never pushed to the repository — it contains real household state. Only the sanitized template (`earl_mind.template.json`) is included in source control.


## [Inlined Source Files]

### VisuoSpatialSketchpad/earl_api.py

```python
"""
Earl's Mind API — Simple helpers for an AI agent to update the visuospatial sketchpad.

Usage (from an AI agent or script):

    from earl_api import EarlMind

    mind = EarlMind()

    # Update Earl's mood and vibe
    mind.set_mood("happy", energy=0.9, vibe="Just noticed the sunset through the window. Beautiful.")

    # Set Earl's photo
    mind.set_photo("earl_selfie.jpg", caption="Looking good today.")

    # Post important house stuff
    mind.post_house_stuff("Bins go out tonight", detail="It's Wednesday again.", priority="high", category="chores", icon="🗑️")

    # Update a room's status
    mind.update_room("kitchen", status="occupied", notes="Someone's cooking pasta. Smells great.")

    # Drop a hot take (Earl Unplugged)
    mind.hot_take("Pineapple on pizza", "Controversial but I respect the audacity.", heat=0.6, emoji="🍕")

    # Doodle on the sketchpad
    mind.doodle("🌧️", x=0.3, y=0.2, size=30, note="Rain starting")
    mind.sketch_note("todo: remind about umbrellas", x=0.5, y=0.8, color="#fbbf24")

    # Record a long-term pattern
    mind.learn_pattern("The cat always sits by the window at 3pm", confidence=0.7, observations=5)

    # Save all changes (each method auto-saves, but you can batch too)
    mind.save()
"""

import json
import os
import uuid
from datetime import datetime, timezone

MIND_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "earl_mind.json")


class EarlMind:
    """Read and write Earl's visuospatial sketchpad state."""

    def __init__(self, path=None):
        self.path = path or MIND_FILE
        self.mind = self._load()

    def _load(self):
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def save(self):
        """Write current mind state to disk. The HTML viewer auto-refreshes."""
        self.mind["meta"]["last_updated"] = datetime.now(timezone.utc).isoformat()
        self.mind["meta"]["update_count"] = self.mind["meta"].get("update_count", 0) + 1
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.mind, f, indent=2, ensure_ascii=False)
        return self

    # ── Identity & Mood ──────────────────────────────────────────────

    def set_mood(self, mood, energy=None, vibe=None, expression=None):
        """Update Earl's current mood, energy level, and inner monologue."""
        self.mind["identity"]["mood"] = mood
        if energy is not None:
            self.mind["identity"]["energy"] = max(0, min(1, energy))
        if vibe is not None:
            self.mind["identity"]["current_vibe"] = vibe
        if expression is not None:
            self.mind["identity"]["avatar_expression"] = expression
        return self.save()

    def set_photo(self, url, caption=None):
        """Set Earl's photo (URL or local file path) shown in the header."""
        self.mind["identity"]["photo"] = url
        if caption is not None:
            self.mind["identity"]["photo_caption"] = caption
        return self.save()

    # ── Important House Stuff ────────────────────────────────────────

    def post_house_stuff(self, title, detail="", priority="medium", category="general", icon="📌"):
        """Add an item to the Important House Stuff noticeboard."""
        items = self.mind["house_stuff"]["items"]
        items.insert(0, {
            "id": f"hs_{uuid.uuid4().hex[:6]}",
            "title": title,
            "detail": detail,
            "priority": priority,
            "category": category,
            "icon": icon
        })
        return self.save()

    def resolve_house_stuff(self, item_id):
        """Remove a resolved item from Important House Stuff by ID."""
        self.mind["house_stuff"]["items"] = [
            i for i in self.mind["house_stuff"]["items"] if i["id"] != item_id
        ]
        return self.save()

    def clear_house_stuff(self):
        """Clear all house stuff items."""
        self.mind["house_stuff"]["items"] = []
        return self.save()

    # ── Spatial Awareness ────────────────────────────────────────────

    def update_room(self, room_id, status=None, notes=None, attention=None):
        """Update a room's status, notes, or attention level."""
        for room in self.mind["spatial_awareness"]["rooms"]:
            if room["id"] == room_id:
                if status is not None:
                    room["status"] = status
                if notes is not None:
                    room["notes"] = notes
                if attention is not None:
                    room["attention_level"] = max(0, min(1, attention))
                break
        return self.save()

    def add_room(self, room_id, name, x, y, icon="default", status="all_good", notes="", attention=0.3):
        """Add a new room to Earl's spatial awareness."""
        self.mind["spatial_awareness"]["rooms"].append({
            "id": room_id,
            "name": name,
            "x": max(0, min(1, x)),
            "y": max(0, min(1, y)),
            "status": status,
            "attention_level": max(0, min(1, attention)),
            "notes": notes,
            "icon": icon
        })
        return self.save()

    def sweep(self):
        """Mark that Earl just did a full house sweep."""
        self.mind["spatial_awareness"]["last_sweep"] = datetime.now(timezone.utc).isoformat()
        return self.save()

    # ── Earl Unplugged (Hot Takes) ───────────────────────────────────

    def hot_take(self, topic, take, heat=0.5, emoji="💭"):
        """Add or update a hot take. If topic exists, update it."""
        for t in self.mind["earl_unplugged"]:
            if t["topic"].lower() == topic.lower():
                t["take"] = take
                t["heat"] = max(0, min(1, heat))
                t["emoji"] = emoji
                t["date"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
                return self.save()

        self.mind["earl_unplugged"].append({
            "id": f"eu_{uuid.uuid4().hex[:6]}",
            "topic": topic,
            "take": take,
            "heat": max(0, min(1, heat)),
            "emoji": emoji,
            "date": datetime.now(timezone.utc).strftime("%Y-%m-%d")
        })
        return self.save()

    def drop_take(self, topic):
        """Remove a hot take by topic."""
        self.mind["earl_unplugged"] = [
            t for t in self.mind["earl_unplugged"]
            if t["topic"].lower() != topic.lower()
        ]
        return self.save()

    # ── Earl's Sketchpad ─────────────────────────────────────────────

    def doodle(self, label, x=0.5, y=0.5, size=30, color="#FFD700", note=""):
        """Place an emoji doodle on the sketchpad."""
        self.mind["sketchpad"]["canvas"].append({
            "id": f"sk_{uuid.uuid4().hex[:6]}",
            "type": "doodle",
            "label": label,
            "x": max(0, min(1, x)),
            "y": max(0, min(1, y)),
            "size": size,
            "color": color,
            "note": note
        })
        return self.save()

    def sketch_note(self, text, x=0.5, y=0.5, size=12, color="#88CCFF"):
        """Place a text note on the sketchpad."""
        self.mind["sketchpad"]["canvas"].append({
            "id": f"sk_{uuid.uuid4().hex[:6]}",
            "type": "note",
            "label": text,
            "x": max(0, min(1, x)),
            "y": max(0, min(1, y)),
            "size": size,
            "color": color,
            "note": ""
        })
        return self.save()

    def clear_sketchpad(self):
        """Wipe the sketchpad clean."""
        self.mind["sketchpad"]["canvas"] = []
        return self.save()

    # ── Long-Term Patterns ───────────────────────────────────────────

    def learn_pattern(self, pattern, confidence=0.5, observations=1):
        """Record or update a long-term behavioral pattern."""
        for p in self.mind["long_term_patterns"]:
            if p["pattern"].lower() == pattern.lower():
                p["confidence"] = max(0, min(1, confidence))
                p["observations"] = observations
                return self.save()

        self.mind["long_term_patterns"].append({
            "pattern": pattern,
            "confidence": max(0, min(1, confidence)),
            "observations": observations
        })
        return self.save()

    # ── Convenience ──────────────────────────────────────────────────

    def snapshot(self):
        """Return the current mind state as a dict (useful for AI context)."""
        return self.mind

    def summary(self):
        """Return a human-readable summary of Earl's current state."""
        m = self.mind
        lines = [
            f"🧙🏻 {m['identity']['name']} — {m['identity']['mood']} (energy: {int(m['identity']['energy']*100)}%)",
            f"💭 \"{m['identity']['current_vibe']}\"",
            f"",
            f"📋 Important House Stuff:"
        ]
        for item in m.get('house_stuff', {}).get('items', []):
            prio = {'high': '🔴', 'medium': '🟡', 'low': '🟢'}.get(item['priority'], '⚪')
            lines.append(f"  {prio} {item['icon']} {item['title']}: {item['detail']}")
        lines.append("")
        lines.append(f"🏠 Rooms:")
        for r in m['spatial_awareness']['rooms']:
            lines.append(f"  {r['name']}: {r['status']} — {r['notes']}")
        lines.append("")
        lines.append(f"🎤 Earl Unplugged ({len(m.get('earl_unplugged', []))}):")
        for t in m.get('earl_unplugged', []):
            lines.append(f"  {t['emoji']} {t['topic']}: \"{t['take']}\"")
        return "\n".join(lines)


if __name__ == "__main__":
    mind = EarlMind()
    print(mind.summary())
```

### VisuoSpatialSketchpad/earl_mind.template.json

```json
{
  "identity": {
    "name": "Earl",
    "role": "House Guardian",
    "mood": "alert",
    "energy": 0.8,
    "current_vibe": "Skies are clearing. Dashboard is awake and watching.",
    "avatar_expression": "eyes_up",
    "photo": "",
    "photo_caption": "Drop a photo here and I'll wear it proudly."
  },
  "spatial_awareness": {
    "house_name": "My House",
    "location": {
      "latitude": 0.0,
      "longitude": 0.0,
      "timezone": "America/New_York",
      "temperature_unit": "fahrenheit",
      "wind_speed_unit": "mph"
    },
    "last_sweep": "2026-02-01T12:00:00Z",
    "rooms": [
      {"id": "living_room", "name": "Living Room", "x": 0.6, "y": 0.25, "status": "occupied", "attention_level": 0.7, "notes": "Two laptops, one muted TV, vibes steady.", "icon": "couch"},
      {"id": "kitchen", "name": "Kitchen", "x": 0.25, "y": 0.25, "status": "all_good", "attention_level": 0.5, "notes": "Counter wiped, kettle filled.", "icon": "cooking"},
      {"id": "front_door", "name": "Front Door", "x": 0.42, "y": 0.92, "status": "secure", "attention_level": 0.2, "notes": "Locked. Shoes lined up.", "icon": "door"}
    ]
  },
  "house_stuff": {
    "items": [
      {"id": "hs_bins", "title": "Bins night reminder", "detail": "Roll them out Wednesday after dinner.", "priority": "medium", "category": "chores", "icon": "🗑️"},
      {"id": "hs_kettle", "title": "Kettle just boiled", "detail": "Tea window lasts 15 minutes.", "priority": "low", "category": "kitchen", "icon": "☕"}
    ]
  },
  "earl_unplugged": [
    {"id": "eu_anchor", "topic": "House energy", "take": "Chaotic, messy, brilliant. Wouldn't trade this house.", "heat": 0.95, "emoji": "❤️", "date": "2026-02-01"},
    {"id": "eu_bins", "topic": "Bin night", "take": "Every week they act surprised. Every week I remind them.", "heat": 0.85, "emoji": "🗑️", "date": "2026-02-01"}
  ],
  "sketchpad": {
    "canvas": [
      {"id": "sk_home", "type": "doodle", "label": "🏠", "x": 0.5, "y": 0.5, "size": 45, "color": "#FF9966", "note": "Home sweet home."},
      {"id": "sk_dishes", "type": "note", "label": "WHOSE DISHES?", "x": 0.78, "y": 0.4, "size": 11, "color": "#f472b6", "note": "eternal question"}
    ]
  },
  "long_term_patterns": [
    {"pattern": "Weather ping logged at dawn", "confidence": 0.5, "observations": 1}
  ],
  "meta": {
    "schema_version": "2.0",
    "last_updated": "2026-02-01T12:00:00Z",
    "update_count": 1
  }
}
```

### VisuoSpatialSketchpad/remove_noise_take.py

```python
import json
from pathlib import Path
path = Path('earl_mind.json')
mind = json.loads(path.read_text(encoding='utf-8'))
mind['earl_unplugged'] = [t for t in mind['earl_unplugged'] if t['topic'] != 'Example topic']
path.write_text(json.dumps(mind, indent=2, ensure_ascii=False), encoding='utf-8')
```

### VisuoSpatialSketchpad/reorder_take.py

```python
import json
from pathlib import Path

TARGET = "Coffee machine TLC"
path = Path('earl_mind.json')
data = json.loads(path.read_text(encoding='utf-8'))
takes = data.get('earl_unplugged', [])
match = None
for idx, take in enumerate(takes):
    if take.get('topic') == TARGET:
        match = idx
        break
if match is not None:
    takes.insert(0, takes.pop(match))
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f"Moved '{TARGET}' to top")
else:
    print(f"Take '{TARGET}' not found")
```

### VisuoSpatialSketchpad/sketchpad.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Earl's Mind</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Caveat:wght@400;600&family=Space+Mono:ital,wght@0,400;0,700;1,400&family=Inter:wght@300;400;600&display=swap');

  * { margin: 0; padding: 0; box-sizing: border-box; }

  :root {
    --plank-dark: #2a1c10;
    --plank-mid: #3d2a18;
    --plank-light: #4e3824;
    --plank-lighter: #5c4430;
    --accent: #d4a574;
    --accent2: #c8956c;
    --warm: #e8a838;
    --ember: #c87038;
    --cool: #9ab0c4;
    --text: #f0e4d4;
    --text-dim: #a08870;
    --border: rgba(90, 65, 38, 0.6);
    --nail: #8a7058;
    --nail-shine: #c0a888;
  }

  html, body {
    height: 100vh;
    overflow: hidden;
  }

  body {
    background:
      repeating-linear-gradient(2deg, transparent, transparent 3px, rgba(0,0,0,0.04) 3px, rgba(0,0,0,0.04) 4px),
      repeating-linear-gradient(1deg, transparent, transparent 20px, rgba(0,0,0,0.06) 20px, rgba(0,0,0,0.06) 22px, transparent 22px, transparent 45px, rgba(0,0,0,0.03) 45px, rgba(0,0,0,0.03) 47px),
      linear-gradient(180deg, #241810 0%, #1e140c 25%, #261a10 50%, #1c1208 75%, #221810 100%);
    background-attachment: fixed;
    color: var(--text);
    font-family: 'Inter', -apple-system, sans-serif;
  }

  #bg-canvas {
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    z-index: 0;
    pointer-events: none;
  }

  /* === TV DASHBOARD LAYOUT === */
  .dashboard {
    position: relative;
    z-index: 10;
    display: grid;
    grid-template-rows: auto 1fr auto;
    height: 100vh;
    overflow: hidden;
  }

  /* === NAIL === */
  .nail {
    position: absolute;
    width: 8px; height: 8px;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 35%, var(--nail-shine), var(--nail) 60%, #5a4838 100%);
    box-shadow: 0 1px 2px rgba(0,0,0,0.5), inset 0 0.5px 1px rgba(255,255,255,0.15);
    z-index: 5;
  }

  /* === HEADER BAR === */
  .header {
    display: flex;
    align-items: center;
    gap: 20px;
    padding: 14px 28px;
    background:
      repeating-linear-gradient(90deg, transparent, transparent 4px, rgba(0,0,0,0.03) 4px, rgba(0,0,0,0.03) 5px),
      linear-gradient(180deg, #3a2818 0%, #2e2014 50%, #342418 100%);
    border-bottom: 3px solid var(--plank-lighter);
    box-shadow: 0 4px 12px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.04);
    flex-shrink: 0;
  }

  .earl-photo {
    width: 60px; height: 60px;
    border-radius: 8px;
    border: 3px solid var(--plank-lighter);
    overflow: hidden;
    box-shadow: 0 2px 10px rgba(0,0,0,0.5);
    flex-shrink: 0;
  }

  .earl-photo img { width: 100%; height: 100%; object-fit: cover; }

  .earl-photo-placeholder {
    width: 100%; height: 100%;
    background: linear-gradient(135deg, var(--plank-mid), var(--plank-light));
    display: flex; align-items: center; justify-content: center;
    font-size: 30px;
  }

  .header-id {
    flex-shrink: 0;
  }

  .header-id h1 {
    font-family: 'Space Mono', monospace;
    font-size: 24px;
    color: var(--accent);
    letter-spacing: 3px;
    text-shadow: 0 2px 4px rgba(0,0,0,0.5);
  }

  .header-id .subtitle {
    font-size: 13px;
    color: var(--text-dim);
    margin-top: 1px;
  }

  .header-divider {
    width: 1px;
    height: 40px;
    background: var(--border);
    flex-shrink: 0;
  }

  /* weather in header */
  .header-weather {
    display: flex;
    align-items: center;
    gap: 16px;
    flex-shrink: 0;
  }

  .hw-current {
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .hw-icon { font-size: 32px; filter: drop-shadow(0 2px 3px rgba(0,0,0,0.3)); }

  .hw-temp {
    font-family: 'Space Mono', monospace;
    font-size: 26px;
    color: var(--accent);
    line-height: 1;
    text-shadow: 0 1px 3px rgba(0,0,0,0.4);
  }

  .hw-desc {
    font-family: 'Caveat', cursive;
    font-size: 14px;
    color: var(--text-dim);
  }

  .hw-stats {
    display: flex;
    gap: 12px;
  }

  .hw-stat {
    text-align: center;
  }

  .hw-stat-val {
    font-family: 'Space Mono', monospace;
    font-size: 13px;
    color: var(--text);
  }

  .hw-stat-label {
    font-size: 9px;
    font-family: 'Space Mono', monospace;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: var(--text-dim);
  }

  .hw-forecast {
    display: flex;
    gap: 8px;
  }

  .hw-day {
    text-align: center;
    padding: 4px 10px;
    background: rgba(0,0,0,0.2);
    border-radius: 6px;
    border: 1px solid rgba(90,65,38,0.2);
  }

  .hw-day-name {
    font-family: 'Space Mono', monospace;
    font-size: 9px;
    text-transform: uppercase;
    color: var(--text-dim);
    margin-bottom: 2px;
  }

  .hw-day-icon { font-size: 16px; }

  .hw-day-temps {
    font-family: 'Space Mono', monospace;
    font-size: 10px;
  }

  .hw-day-temps .hi { color: var(--warm); }
  .hw-day-temps .lo { color: var(--text-dim); }

  .hw-day-rain {
    font-size: 9px;
    color: var(--cool);
    font-family: 'Space Mono', monospace;
  }

  .hw-loading {
    font-family: 'Space Mono', monospace;
    font-size: 11px;
    color: var(--text-dim);
    letter-spacing: 1px;
  }

  /* vibe + mood in header */
  .header-vibe {
    flex: 1;
    text-align: right;
    min-width: 0;
  }

  .vibe {
    font-family: 'Caveat', cursive;
    font-size: 20px;
    color: var(--text);
    line-height: 1.3;
    opacity: 0.85;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }

  .header-mood {
    display: flex;
    align-items: center;
    gap: 10px;
    justify-content: flex-end;
    margin-top: 4px;
  }

  .mood-label {
    font-family: 'Space Mono', monospace;
    font-size: 11px;
    color: var(--text-dim);
    text-transform: uppercase;
    letter-spacing: 1px;
  }

  .mood-bar {
    width: 100px;
    height: 6px;
    background: rgba(0,0,0,0.3);
    border-radius: 3px;
    overflow: hidden;
    border: 1px solid rgba(90,65,38,0.3);
  }

  .mood-bar-fill {
    height: 100%;
    border-radius: 2px;
    transition: width 1s ease;
    background: linear-gradient(90deg, var(--ember), var(--warm));
    box-shadow: 0 0 6px rgba(232,168,56,0.3);
  }

  /* === MAIN 3-COLUMN AREA === */
  .main {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 16px;
    padding: 16px 28px;
    overflow: hidden;
    min-height: 0;
  }

  .panel {
    position: relative;
    background:
      repeating-linear-gradient(89deg, transparent, transparent 6px, rgba(0,0,0,0.035) 6px, rgba(0,0,0,0.035) 7px),
      repeating-linear-gradient(91deg, transparent, transparent 35px, rgba(0,0,0,0.05) 35px, rgba(0,0,0,0.05) 37px, transparent 37px, transparent 70px, rgba(255,255,255,0.015) 70px, rgba(255,255,255,0.015) 71px),
      linear-gradient(175deg, var(--plank-mid) 0%, #30220e 40%, var(--plank-dark) 100%);
    border: 2px solid var(--border);
    border-radius: 8px;
    padding: 18px 20px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.04), inset 0 -1px 0 rgba(0,0,0,0.2);
    overflow: hidden;
    display: flex;
    flex-direction: column;
    min-height: 0;
  }

  .panel-title {
    font-family: 'Space Mono', monospace;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 2px;
    color: var(--accent);
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 8px;
    text-shadow: 0 1px 3px rgba(0,0,0,0.5);
    flex-shrink: 0;
    z-index: 2;
    position: relative;
  }

  .panel-title .dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: var(--accent);
    box-shadow: 0 0 6px rgba(212,165,116,0.3);
    animation: blink 3s ease-in-out infinite;
  }

  @keyframes blink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.25; }
  }

  /* === SKETCHPAD (CORKBOARD) === */
  .sketch-canvas {
    position: relative;
    flex: 1;
    min-height: 0;
    background:
      radial-gradient(ellipse 2px 2px at 15% 25%, rgba(0,0,0,0.08) 50%, transparent 50%),
      radial-gradient(ellipse 1px 2px at 45% 60%, rgba(0,0,0,0.06) 50%, transparent 50%),
      radial-gradient(ellipse 2px 1px at 70% 15%, rgba(0,0,0,0.07) 50%, transparent 50%),
      radial-gradient(ellipse 1px 1px at 85% 80%, rgba(0,0,0,0.06) 50%, transparent 50%),
      radial-gradient(ellipse 2px 2px at 30% 85%, rgba(0,0,0,0.05) 50%, transparent 50%),
      linear-gradient(175deg, #a07840 0%, #8c6838 30%, #947040 60%, #886630 100%);
    border-radius: 6px;
    border: 3px solid var(--plank-lighter);
    box-shadow: inset 0 2px 8px rgba(0,0,0,0.4), 0 2px 4px rgba(0,0,0,0.3);
    overflow: hidden;
  }

  .sketch-canvas::before {
    content: '';
    position: absolute;
    inset: 0;
    background:
      repeating-linear-gradient(45deg, transparent, transparent 3px, rgba(0,0,0,0.02) 3px, rgba(0,0,0,0.02) 4px),
      repeating-linear-gradient(-30deg, transparent, transparent 5px, rgba(255,255,255,0.02) 5px, rgba(255,255,255,0.02) 6px);
    pointer-events: none;
    z-index: 0;
  }

  .sketch-item {
    position: absolute;
    transform: translate(-50%, -50%);
    cursor: default;
    z-index: 1;
  }

  .sketch-item.type-doodle {
    filter: drop-shadow(0 2px 4px rgba(0,0,0,0.5));
  }

  .sketch-item.type-note {
    font-family: 'Caveat', cursive;
    font-weight: 600;
    padding: 4px 12px;
    background: rgba(255,248,220,0.88);
    color: #3a2818;
    border-radius: 2px;
    white-space: nowrap;
    box-shadow: 1px 2px 4px rgba(0,0,0,0.3);
    transform: translate(-50%, -50%) rotate(-1deg);
  }

  .sketch-item.type-note:nth-child(even) {
    transform: translate(-50%, -50%) rotate(1.5deg);
  }

  .sketch-pin {
    position: absolute;
    top: -5px;
    left: 50%;
    transform: translateX(-50%);
    width: 10px; height: 10px;
    border-radius: 50%;
    box-shadow: 0 1px 2px rgba(0,0,0,0.5);
    z-index: 2;
  }

  /* === HOUSE STUFF === */
  .house-items {
    display: flex;
    flex-direction: column;
    gap: 8px;
    flex: 1;
    min-height: 0;
    overflow-y: auto;
    z-index: 2;
    position: relative;
  }

  .house-item {
    background: rgba(0,0,0,0.2);
    border: 1px solid rgba(90,65,38,0.3);
    border-radius: 6px;
    padding: 10px 14px;
    display: flex;
    align-items: flex-start;
    gap: 10px;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.02);
    flex-shrink: 0;
  }

  .house-item-icon {
    font-size: 20px;
    flex-shrink: 0;
    width: 30px;
    text-align: center;
  }

  .house-item-priority {
    width: 4px;
    border-radius: 2px;
    min-height: 30px;
    flex-shrink: 0;
    align-self: stretch;
  }

  .house-item-priority.priority-high { background: #c85040; box-shadow: 0 0 6px rgba(200,80,64,0.3); }
  .house-item-priority.priority-medium { background: var(--warm); }
  .house-item-priority.priority-low { background: var(--accent); opacity: 0.4; }

  .house-item-content { flex: 1; min-width: 0; }

  .house-item-title {
    font-size: 14px;
    font-weight: 600;
    color: var(--text);
    line-height: 1.3;
  }

  .house-item-detail {
    font-size: 14px;
    color: var(--text-dim);
    margin-top: 3px;
    line-height: 1.3;
    font-family: 'Caveat', cursive;
  }

  .house-item-cat {
    display: inline-block;
    margin-top: 4px;
    font-size: 9px;
    font-family: 'Space Mono', monospace;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    padding: 2px 8px;
    background: rgba(212,165,116,0.08);
    border-radius: 4px;
    color: var(--text-dim);
  }

  /* === EARL UNPLUGGED === */
  .unplugged-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
    flex: 1;
    min-height: 0;
    overflow-y: auto;
    z-index: 2;
    position: relative;
  }

  .take-card {
    background:
      repeating-linear-gradient(90deg, transparent, transparent 3px, rgba(0,0,0,0.02) 3px, rgba(0,0,0,0.02) 4px),
      rgba(0,0,0,0.15);
    border-radius: 6px;
    padding: 10px 14px;
    border-left: 3px solid;
    box-shadow: inset 0 1px 0 rgba(255,255,255,0.02);
    flex-shrink: 0;
  }

  .take-header {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 4px;
  }

  .take-emoji { font-size: 18px; }

  .take-topic {
    font-family: 'Space Mono', monospace;
    font-size: 11px;
    color: var(--accent);
    text-transform: uppercase;
    letter-spacing: 1px;
  }

  .take-heat {
    margin-left: auto;
    display: flex;
    gap: 2px;
    align-items: center;
  }

  .take-heat-label {
    font-size: 9px;
    font-family: 'Space Mono', monospace;
    color: var(--text-dim);
    margin-right: 4px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }

  .take-heat .bar {
    width: 3px; height: 10px;
    border-radius: 1px;
    background: rgba(255,255,255,0.06);
  }

  .take-heat .bar.filled { background: var(--warm); box-shadow: 0 0 4px rgba(232,168,56,0.2); }

  .take-text {
    font-family: 'Caveat', cursive;
    font-size: 17px;
    color: var(--text);
    line-height: 1.4;
  }

  .take-date {
    font-size: 9px;
    color: var(--text-dim);
    margin-top: 3px;
    font-family: 'Space Mono', monospace;
  }

  /* === FOOTER (patterns + meta) === */
  .footer {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 10px 28px;
    background:
      repeating-linear-gradient(90deg, transparent, transparent 4px, rgba(0,0,0,0.02) 4px, rgba(0,0,0,0.02) 5px),
      linear-gradient(180deg, var(--plank-mid), #1e140c);
    border-top: 3px solid var(--border);
    flex-shrink: 0;
    overflow: hidden;
  }

  .footer-label {
    font-family: 'Space Mono', monospace;
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: var(--accent);
    flex-shrink: 0;
    display: flex;
    align-items: center;
    gap: 6px;
  }

  .footer-label .dot {
    width: 5px; height: 5px;
    border-radius: 50%;
    background: var(--accent);
    animation: blink 3s ease-in-out infinite;
  }

  .patterns-scroll {
    display: flex;
    gap: 12px;
    flex: 1;
    overflow: hidden;
    min-width: 0;
  }

  .pattern-chip {
    flex-shrink: 0;
    background: rgba(0,0,0,0.2);
    border: 1px solid rgba(90,65,38,0.3);
    border-radius: 6px;
    padding: 8px 14px;
    display: flex;
    flex-direction: column;
    gap: 4px;
    max-width: 240px;
  }

  .pattern-empty {
    flex-shrink: 0;
    border: 1px dashed rgba(90,65,38,0.4);
    border-radius: 6px;
    padding: 12px 18px;
    font-family: 'Space Mono', monospace;
    font-size: 11px;
    letter-spacing: 1px;
    text-transform: uppercase;
    color: var(--text-dim);
    background: rgba(0,0,0,0.12);
    max-width: 260px;
    text-align: center;
  }

  .pattern-text {
    font-family: 'Caveat', cursive;
    font-size: 14px;
    color: var(--text);
    line-height: 1.3;
    overflow: hidden;
    text-overflow: ellipsis;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
  }

  .pattern-meta {
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .confidence-dots {
    display: flex;
    gap: 3px;
  }

  .confidence-dots .cdot {
    width: 5px; height: 5px;
    border-radius: 50%;
    background: rgba(255,255,255,0.08);
  }

  .confidence-dots .cdot.filled { background: var(--accent); }

  .pattern-obs {
    font-size: 9px;
    color: var(--text-dim);
    font-family: 'Space Mono', monospace;
  }

  .footer-meta {
    font-family: 'Space Mono', monospace;
    font-size: 9px;
    color: var(--text-dim);
    flex-shrink: 0;
    text-align: right;
    opacity: 0.6;
  }

  .footer-meta .accent { color: var(--accent); }

  /* === LOADING === */
  .loading {
    display: flex;
    align-items: center;
    justify-content: center;
    height: 100vh;
    font-family: 'Space Mono', monospace;
    color: var(--accent);
    font-size: 14px;
    letter-spacing: 2px;
  }

  .loading-dots::after {
    content: '';
    animation: dots 1.5s steps(4, end) infinite;
  }

  @keyframes dots {
    0% { content: ''; }
    25% { content: '.'; }
    50% { content: '..'; }
    75% { content: '...'; }
  }

  /* hide scrollbars for the overflow-y panels on TV */
  .house-items::-webkit-scrollbar,
  .unplugged-list::-webkit-scrollbar { width: 0; }
  .house-items, .unplugged-list { scrollbar-width: none; }
</style>
</head>
<body>

<canvas id="bg-canvas"></canvas>

<div id="app">
  <div class="loading">
    <span>SYNCING WITH EARL'S MIND<span class="loading-dots"></span></span>
  </div>
</div>

<script>
// === FLOATING EMBERS ===
(function() {
  const canvas = document.getElementById('bg-canvas');
  const ctx = canvas.getContext('2d');
  let embers = [];
  const COUNT = 35;

  function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  }
  window.addEventListener('resize', resize);
  resize();

  class Ember {
    constructor() { this.reset(true); }
    reset(init) {
      this.x = Math.random() * canvas.width;
      this.y = init ? Math.random() * canvas.height : canvas.height + 10;
      this.vx = (Math.random() - 0.5) * 0.15;
      this.vy = -(Math.random() * 0.3 + 0.08);
      this.r = Math.random() * 2.2 + 0.4;
      this.maxAlpha = Math.random() * 0.18 + 0.04;
      this.a = init ? this.maxAlpha * Math.random() : 0;
      this.fadeIn = !init;
      this.life = Math.random() * 700 + 250;
      this.age = init ? Math.random() * this.life : 0;
      const hue = 18 + Math.random() * 22;
      this.color = `hsla(${hue}, 75%, 55%,`;
    }
    update() {
      this.x += this.vx + Math.sin(this.age * 0.006) * 0.12;
      this.y += this.vy;
      this.age++;
      if (this.fadeIn && this.a < this.maxAlpha) {
        this.a += 0.002;
        if (this.a >= this.maxAlpha) this.fadeIn = false;
      }
      if (this.age > this.life * 0.7) this.a -= 0.0015;
      if (this.a <= 0 || this.y < -20) this.reset(false);
    }
    draw() {
      if (this.a <= 0) return;
      ctx.beginPath();
      ctx.arc(this.x, this.y, this.r, 0, Math.PI * 2);
      ctx.fillStyle = this.color + Math.max(0, this.a) + ')';
      ctx.fill();
      if (this.r > 1.2) {
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.r * 3, 0, Math.PI * 2);
        ctx.fillStyle = this.color + (Math.max(0, this.a) * 0.12) + ')';
        ctx.fill();
      }
    }
  }

  for (let i = 0; i < COUNT; i++) embers.push(new Ember());

  function frame() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    embers.forEach(e => { e.update(); e.draw(); });
    requestAnimationFrame(frame);
  }
  frame();
})();

// === ICON MAPS ===
const MOOD_EMOJIS = {
  content: '😊', contemplative: '🤔', happy: '😊', alert: '⚡',
  relaxed: '😌', concerned: '😟', proud: '😤', sleepy: '😴',
  excited: '🎉', thoughtful: '💭', default: '🧙🏻'
};

const PIN_COLORS = ['#c85040','#4080c8','#40a060','#c8a040','#a060c0','#c86040','#6080c0'];

// === LOAD ===
async function loadMind() {
  try {
    const r = await fetch('earl_mind.json?t=' + Date.now());
    if (!r.ok) throw new Error('fail');
    return await r.json();
  } catch(e) {
    document.getElementById('app').innerHTML = `
      <div class="loading" style="flex-direction:column;gap:10px;">
        <span style="color:#c85040;">Earl is sleeping, text to wake him up.</span>
        <span style="font-size:12px;color:#a08870;">(I auto-wake by restarting the server + reloading this page.)</span>
      </div>`;
    return null;
  }
}

// === RENDER ===
function renderMind(mind) {
  const app = document.getElementById('app');
  const moodEmoji = MOOD_EMOJIS[mind.identity.mood] || MOOD_EMOJIS.default;
  const gnomeEmoji = '🧙🏻‍♂️';
  const hasPhoto = mind.identity.photo && mind.identity.photo.length > 0;
  const takeColors = ['#d4a574','#e8a838','#9ab0c4','#c89090','#a896b8','#c87038','#88a870'];
  const patterns = mind.long_term_patterns || [];
  const patternChips = patterns.length ? patterns.map(p => {
            const dots = Array.from({length: 5}, (_, i) =>
              `<div class="cdot ${i < Math.round(p.confidence * 5) ? 'filled' : ''}"></div>`
            ).join('');
            return `
              <div class="pattern-chip">
                <div class="pattern-text">${p.pattern}</div>
                <div class="pattern-meta">
                  <div class="confidence-dots">${dots}</div>
                  <span class="pattern-obs">${p.observations} obs</span>
                </div>
              </div>`;
          }).join('') : '';

  app.innerHTML = `
    <div class="dashboard">
      <div class="header">
        <div class="earl-photo" title="Mood: ${mind.identity.mood}">
          ${hasPhoto
            ? `<img src="${mind.identity.photo}" alt="Earl">`
            : `<div class="earl-photo-placeholder">${gnomeEmoji}</div>`
          }
        </div>
        <div class="header-id">
          <h1>${mind.identity.name}</h1>
          <div class="subtitle">${mind.identity.role} · ${mind.spatial_awareness.house_name}</div>
        </div>

        <div class="header-divider"></div>

        <div class="header-weather" id="weather-container">
          <div class="hw-loading">Loading weather...</div>
        </div>

        <div class="header-divider"></div>

        <div class="header-vibe">
          <div class="vibe">"${mind.identity.current_vibe}"</div>
          <div class="header-mood">
            <span class="mood-label">${mind.identity.mood}</span>
            <span class="mood-label">·</span>
            <span class="mood-label">Energy</span>
            <div class="mood-bar">
              <div class="mood-bar-fill" style="width:${mind.identity.energy * 100}%"></div>
            </div>
            <span class="mood-label">${Math.round(mind.identity.energy * 100)}%</span>
          </div>
        </div>
      </div>

      <div class="main">
        <div class="panel">
          <div class="nail" style="top:8px;left:8px;"></div>
          <div class="nail" style="top:8px;right:8px;"></div>
          <div class="nail" style="bottom:8px;left:8px;"></div>
          <div class="nail" style="bottom:8px;right:8px;"></div>
          <div class="panel-title"><span class="dot"></span> Earl's Sketchpad</div>
          <div class="sketch-canvas">
            ${(mind.sketchpad?.canvas || []).map((s, i) => {
              if (s.type === 'doodle') {
                return `<div class="sketch-item type-doodle"
                  style="left:${s.x*100}%;top:${s.y*100}%;font-size:${s.size}px;"
                  title="${s.note}">${s.label}</div>`;
              } else {
                const pinColor = PIN_COLORS[i % PIN_COLORS.length];
                return `<div class="sketch-item type-note"
                  style="left:${s.x*100}%;top:${s.y*100}%;font-size:${s.size * 1.3}px;"
                  title="${s.note}">
                  <div class="sketch-pin" style="background:radial-gradient(circle at 35% 35%, #fff, ${pinColor} 50%, ${pinColor});"></div>
                  ${s.label}
                </div>`;
              }
            }).join('')}
          </div>
        </div>

        <div class="panel">
          <div class="nail" style="top:8px;left:8px;"></div>
          <div class="nail" style="top:8px;right:8px;"></div>
          <div class="nail" style="bottom:8px;left:8px;"></div>
          <div class="nail" style="bottom:8px;right:8px;"></div>
          <div class="panel-title"><span class="dot"></span> Important House Stuff</div>
          <div class="house-items">
            ${(mind.house_stuff?.items || []).map(item => `
              <div class="house-item">
                <div class="house-item-priority priority-${item.priority}"></div>
                <div class="house-item-icon">${item.icon || '📌'}</div>
                <div class="house-item-content">
                  <div class="house-item-title">${item.title}</div>
                  <div class="house-item-detail">${item.detail}</div>
                  <div class="house-item-cat">${item.category}</div>
                </div>
              </div>
            `).join('')}
          </div>
        </div>

        <div class="panel">
          <div class="nail" style="top:8px;left:8px;"></div>
          <div class="nail" style="top:8px;right:8px;"></div>
          <div class="nail" style="bottom:8px;left:8px;"></div>
          <div class="nail" style="bottom:8px;right:8px;"></div>
          <div class="panel-title"><span class="dot"></span> Earl Unplugged</div>
          <div class="unplugged-list">
            ${(mind.earl_unplugged || []).map((t, i) => {
              const heatBars = Array.from({length: 5}, (_, j) =>
                `<div class="bar ${j < Math.round(t.heat * 5) ? 'filled' : ''}"></div>`
              ).join('');
              const color = takeColors[i % takeColors.length];
              return `
                <div class="take-card" style="border-left-color:${color}">
                  <div class="take-header">
                    <span class="take-emoji">${t.emoji}</span>
                    <span class="take-topic">${t.topic}</span>
                    <div class="take-heat">
                      <span class="take-heat-label">heat</span>
                      ${heatBars}
                    </div>
                  </div>
                  <div class="take-text">"${t.take}"</div>
                  <div class="take-date">since ${t.date}</div>
                </div>`;
            }).join('')}
          </div>
        </div>
      </div>

      <div class="footer">
        <div class="footer-label"><span class="dot"></span> Things I've Noticed</div>
        <div class="patterns-scroll">
          ${patternChips}
        </div>
        <div class="footer-meta">
          v${mind.meta.schema_version} · <span class="accent">#${mind.meta.update_count}</span><br>
          ${new Date(mind.meta.last_updated).toLocaleTimeString()}
        </div>
      </div>
    </div>
  `;

  // re-render weather into the new container
  if (cachedWeather) renderWeather(cachedWeather);
}

// === WEATHER (Open-Meteo — free, no API key) ===
// Location is read from earl_mind.json (spatial_awareness.location)
// Set your coordinates in earl_mind.json to enable weather
let WEATHER_URL = null;

function buildWeatherUrl(loc) {
  if (!loc || !loc.latitude || !loc.longitude) return null;
  const unit = loc.temperature_unit || 'fahrenheit';
  const wind = loc.wind_speed_unit || 'mph';
  const tz = loc.timezone || 'America/New_York';
  return `https://api.open-meteo.com/v1/forecast?latitude=${loc.latitude}&longitude=${loc.longitude}&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code&temperature_unit=${unit}&windspeed_unit=${wind}&timezone=${tz}&forecast_days=4`;
}

const WMO_CODES = {
  0: { icon: '☀️', desc: 'Clear' },
  1: { icon: '🌤️', desc: 'Mostly clear' },
  2: { icon: '⛅', desc: 'Partly cloudy' },
  3: { icon: '☁️', desc: 'Overcast' },
  45: { icon: '🌫️', desc: 'Fog' },
  48: { icon: '🌫️', desc: 'Rime fog' },
  51: { icon: '🌦️', desc: 'Light drizzle' },
  53: { icon: '🌦️', desc: 'Drizzle' },
  55: { icon: '🌦️', desc: 'Heavy drizzle' },
  56: { icon: '🌧️', desc: 'Freezing drizzle' },
  57: { icon: '🌧️', desc: 'Hvy freezing drizzle' },
  61: { icon: '🌧️', desc: 'Light rain' },
  63: { icon: '🌧️', desc: 'Rain' },
  65: { icon: '🌧️', desc: 'Heavy rain' },
  66: { icon: '🌧️', desc: 'Freezing rain' },
  67: { icon: '🌧️', desc: 'Hvy freezing rain' },
  71: { icon: '🌨️', desc: 'Light snow' },
  73: { icon: '🌨️', desc: 'Snow' },
  75: { icon: '❄️', desc: 'Heavy snow' },
  77: { icon: '🌨️', desc: 'Snow grains' },
  80: { icon: '🌧️', desc: 'Showers' },
  81: { icon: '🌧️', desc: 'Mod. showers' },
  82: { icon: '⛈️', desc: 'Violent showers' },
  85: { icon: '🌨️', desc: 'Snow showers' },
  86: { icon: '❄️', desc: 'Hvy snow showers' },
  95: { icon: '⛈️', desc: 'Thunderstorm' },
  96: { icon: '⛈️', desc: 'T-storm + hail' },
  99: { icon: '⛈️', desc: 'T-storm + hvy hail' }
};

function getWeatherInfo(code) {
  return WMO_CODES[code] || { icon: '🌡️', desc: 'Unknown' };
}

const DAY_NAMES = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
let cachedWeather = null;

async function fetchWeather() {
  if (!WEATHER_URL) {
    const container = document.getElementById('weather-container');
    if (container) {
      container.innerHTML = `<div class="hw-loading" style="opacity:0.5;">Set location in earl_mind.json</div>`;
    }
    return;
  }
  try {
    const r = await fetch(WEATHER_URL);
    if (!r.ok) throw new Error('Weather fetch failed');
    cachedWeather = await r.json();
    renderWeather(cachedWeather);
  } catch(e) {
    const container = document.getElementById('weather-container');
    if (container) {
      container.innerHTML = `<div class="hw-loading" style="opacity:0.5;">Weather unavailable</div>`;
    }
  }
}

function renderWeather(data) {
  const container = document.getElementById('weather-container');
  if (!container) return;

  const cur = data.current;
  const daily = data.daily;
  const now = getWeatherInfo(cur.weather_code);
  const temp = Math.round(cur.temperature_2m);
  const feelsLike = Math.round(cur.apparent_temperature);
  const humidity = cur.relative_humidity_2m;
  const wind = Math.round(cur.wind_speed_10m);

  let forecastHTML = '';
  for (let i = 1; i <= 3; i++) {
    if (!daily.time[i]) continue;
    const date = new Date(daily.time[i] + 'T12:00:00');
    const dayName = DAY_NAMES[date.getDay()];
    const fc = getWeatherInfo(daily.weather_code[i]);
    const hi = Math.round(daily.temperature_2m_max[i]);
    const lo = Math.round(daily.temperature_2m_min[i]);
    const rain = daily.precipitation_probability_max[i] || 0;
    forecastHTML += `
      <div class="hw-day">
        <div class="hw-day-name">${dayName}</div>
        <div class="hw-day-icon">${fc.icon}</div>
        <div class="hw-day-temps"><span class="hi">${hi}°F</span>/<span class="lo">${lo}°F</span></div>
        ${rain > 0 ? `<div class="hw-day-rain">💧${rain}%</div>` : ''}
      </div>`;
  }

  container.innerHTML = `
    <div class="hw-current">
      <div class="hw-icon">${now.icon}</div>
      <div>
        <div class="hw-temp">${temp}°F</div>
        <div class="hw-desc">${now.desc}</div>
      </div>
    </div>
    <div class="hw-stats">
      <div class="hw-stat">
        <div class="hw-stat-val">${feelsLike}°F</div>
        <div class="hw-stat-label">Feels</div>
      </div>
      <div class="hw-stat">
        <div class="hw-stat-val">${humidity}%</div>
        <div class="hw-stat-label">Humid</div>
      </div>
      <div class="hw-stat">
        <div class="hw-stat-val">${wind}</div>
        <div class="hw-stat-label">mph</div>
      </div>
    </div>
    <div class="hw-forecast">${forecastHTML}</div>
  `;
}

// === AUTO-REFRESH ===
let currentMind = null;

async function init() {
  currentMind = await loadMind();
  if (currentMind) {
    renderMind(currentMind);
    const loc = currentMind.spatial_awareness && currentMind.spatial_awareness.location;
    WEATHER_URL = buildWeatherUrl(loc);
  }
  fetchWeather();
}

setInterval(async () => {
  const m = await loadMind();
  if (m && JSON.stringify(m) !== JSON.stringify(currentMind)) {
    currentMind = m;
    renderMind(currentMind);
  }
}, 5000);

setInterval(fetchWeather, 15 * 60 * 1000);

init();
</script>
</body>
</html>
```

### VisuoSpatialSketchpad/update_house_stuff.py

```python
import json
from pathlib import Path
path = Path('earl_mind.json')
mind = json.loads(path.read_text(encoding='utf-8'))
items = mind.get('house_stuff', {}).get('items', [])
items.append({
    "id": "hs_detergent",
    "title": "Buy dishwasher detergent",
    "detail": "Running low—next run will be sad water unless someone grabs a box.",
    "priority": "medium",
    "category": "supplies",
    "icon": "🧼"
})
path.write_text(json.dumps(mind, indent=2, ensure_ascii=False), encoding='utf-8')
```

### VisuoSpatialSketchpad/update_mind.py

```python
import json, datetime, pathlib
mind_path = pathlib.Path('earl_mind.json')
mind = json.loads(mind_path.read_text(encoding='utf-8'))
house_item = {
    "id": "hs1",
    "title": "Bins go out WEDNESDAY night",
    "detail": "Tonight is Sunday (Feb 8). Reminder early so nobody forgets when Wednesday rolls round.",
    "priority": "high",
    "category": "chores",
    "icon": "🗑️"
}
mind["house_stuff"] = {"items": [house_item]}
mind["earl_unplugged"] = [entry for entry in mind["earl_unplugged"] if entry["topic"] not in {"Old takes", "The thermostat wars"}]
mind["earl_unplugged"].append({
    "id": "eu_coffee",
    "topic": "Coffee machine TLC",
    "take": "We love the espresso but nobody runs the cleaning cycle. Descale me up, lads.",
    "heat": 0.7,
    "emoji": "☕",
    "date": datetime.datetime.utcnow().strftime("%Y-%m-%d")
})
mind["long_term_patterns"] = []
mind["meta"]["last_updated"] = datetime.datetime.utcnow().isoformat()
mind["meta"]["update_count"] = mind["meta"].get("update_count", 0) + 1
mind_path.write_text(json.dumps(mind, indent=2, ensure_ascii=False), encoding='utf-8')
```

### VisuoSpatialSketchpad/update_vibe.py

```python
import json
from pathlib import Path
path = Path('earl_mind.json')
mind = json.loads(path.read_text(encoding='utf-8'))
mind['identity']['current_vibe'] = 'Text me on Telegram to add stuff.'
path.write_text(json.dumps(mind, indent=2, ensure_ascii=False), encoding='utf-8')
```

### VisuoSpatialSketchpad/update_weather_ping.py

```python
import json
from datetime import datetime
from pathlib import Path
import urllib.request

from earl_api import EarlMind

# Read location from earl_mind.json
_mind_path = Path(__file__).parent / "earl_mind.json"
_mind_data = json.loads(_mind_path.read_text(encoding="utf-8"))
_loc = _mind_data.get("spatial_awareness", {}).get("location", {})
_lat = _loc.get("latitude", 0.0)
_lon = _loc.get("longitude", 0.0)
_tz = _loc.get("timezone", "America/New_York")
_temp_unit = _loc.get("temperature_unit", "fahrenheit")
_wind_unit = _loc.get("wind_speed_unit", "mph")
_house_name = _mind_data.get("spatial_awareness", {}).get("house_name", "the house")

URL = (
    f"https://api.open-meteo.com/v1/forecast?latitude={_lat}&longitude={_lon}"
    f"&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m"
    f"&temperature_unit={_temp_unit}&windspeed_unit={_wind_unit}&timezone={_tz}"
)

WMO = {
    0: ("☀️", "Clear"),
    1: ("🌤️", "Mostly clear"),
    2: ("⛅", "Partly cloudy"),
    3: ("☁️", "Overcast"),
    45: ("🌫️", "Fog"),
    48: ("🌫️", "Rime fog"),
    51: ("🌦️", "Light drizzle"),
    53: ("🌦️", "Drizzle"),
    55: ("🌦️", "Heavy drizzle"),
    56: ("🌧️", "Freezing drizzle"),
    57: ("🌧️", "Freezing drizzle"),
    61: ("🌧️", "Light rain"),
    63: ("🌧️", "Rain"),
    65: ("🌧️", "Heavy rain"),
    66: ("🌧️", "Freezing rain"),
    67: ("🌧️", "Heavy freezing rain"),
    71: ("🌨️", "Light snow"),
    73: ("🌨️", "Snow"),
    75: ("❄️", "Heavy snow"),
    77: ("🌨️", "Snow grains"),
    80: ("🌧️", "Showers"),
    81: ("🌧️", "Showers"),
    82: ("⛈️", "Storm"),
    85: ("🌨️", "Snow showers"),
    86: ("❄️", "Heavy snow showers"),
    95: ("⛈️", "Storm"),
    96: ("⛈️", "Storm + hail"),
    99: ("⛈️", "Severe storm"),
}

try:
    with urllib.request.urlopen(URL, timeout=10) as resp:
        data = json.load(resp)
except Exception:
    data = {"current": {"temperature_2m": 48, "apparent_temperature": 45, "weather_code": 3, "wind_speed_10m": 5, "relative_humidity_2m": 72}}

cur = data.get("current", {})
code = int(cur.get("weather_code", 0))
icon, desc = WMO.get(code, ("🌡️", "Sky"))
temp = round(cur.get("temperature_2m", 0))
feel = round(cur.get("apparent_temperature", temp))
wind = round(cur.get("wind_speed_10m", 0))
humidity = round(cur.get("relative_humidity_2m", 0))

time_str = datetime.now().strftime("%H:%M")

mind = EarlMind()
vibe = f"{desc} morning over {_house_name} — {temp}°F (feels {feel}°F). Weather ping logged {time_str}."
mind.set_mood("alert", energy=0.82, vibe=vibe, expression="eyes_up")

note = f"{icon} {desc} · {temp}°F / feels {feel}°F"
mind.sketch_note(note, x=0.64, y=0.2, size=12, color="#9ab0c4")
mind.doodle(icon, x=0.6, y=0.16, size=30, color="#f2d492", note=f"Wind {wind} mph · {humidity}% humidity")

pattern = f"Weather ping logged at {time_str}"
mind.learn_pattern(pattern, confidence=0.45, observations=1)
```

### _meta.json

```json
{
  "owner": "recozers",
  "slug": "earl-display-control",
  "displayName": "Earl Display Control",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771190282884,
    "commit": "https://github.com/openclaw/skills/commit/b562d406fc03caafdd0bab69cfa73f8b61782d0c"
  },
  "history": []
}
```

