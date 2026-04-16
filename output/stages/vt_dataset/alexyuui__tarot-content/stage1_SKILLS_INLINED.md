---
name: tarot-content
description: Generate tarot × astrology content for social media — weekly horoscope scripts, tarot spreads, video scripts, and cover art. Use when asked to "create tarot content", "weekly horoscope", "tarot reading script", "zodiac video", "astrology content calendar", "tarot spread design", or "horoscope video script". Supports 12-sign weekly readings, event-driven specials (retrogrades, eclipses, conjunctions), and multi-platform formatting (YouTube Shorts, TikTok, Instagram, blog).
---

# Tarot Content Generator

Create professional tarot × astrology content for social media at scale.

## Capabilities

1. **Weekly 12-Sign Readings** — Scripted horoscope videos with tarot card pulls
2. **Event-Driven Specials** — Content for major transits (retrogrades, eclipses, conjunctions)
3. **Tarot Spreads** — Custom spread designs with interpretation frameworks
4. **Video Scripts** — TTS-ready scripts with screen text cues
5. **Cover Art** — Pillow-generated thumbnails optimized for mobile
6. **Content Calendar** — Automated scheduling based on astrological events

## Quick Start

### Weekly 12-Sign Reading

```
Generate a weekly tarot reading for all 12 signs.
Date range: {start} to {end}
Style: conversational, no jargon
Format: video script with screen text cues
```

The agent will:
1. Pull real ephemeris data (planetary positions, aspects)
2. Map transits to each sign's house system
3. Pull tarot cards (Challenge / Guidance / Blessing spread)
4. Write scripts in a natural, engaging voice

### Event-Driven Special

```
Create a special video about {transit/event}.
Example: Saturn conjunct Neptune in Aries
Include: what it means, historical context, 12-sign breakdown
```

## Content Framework

### The 3-Card Spread (Challenge / Guidance / Blessing)

A proven framework for weekly readings:

| Position | Meaning | Tone |
|----------|---------|------|
| Challenge | What to watch out for | Honest, not scary |
| Guidance | What to focus on | Actionable advice |
| Blessing | What's coming | Hopeful, encouraging |

### Script Structure (per sign, 60-90 seconds)

```
1. Opening hook (5s) — "Hey {Sign}, this week is about..."
2. Transit context (10s) — What planets are doing in their house
3. Card 1: Challenge (15s) — The obstacle + real-life scenario
4. Card 2: Guidance (15s) — Practical advice
5. Card 3: Blessing (10s) — The reward / positive outcome
6. CTA (5s) — "Follow for your sign's weekly reading"
```

### Writing Style Guidelines

- **Say it like a friend, not a fortune teller** — "You might feel stuck" not "The cards reveal stagnation"
- **Use scenarios** — "That coworker drama? Time to set boundaries" not "Conflict in relationships"
- **Numbers in words** — "twenty twenty-six" not "2026" (TTS-friendly)
- **Avoid fear-mongering** — Even tough cards get a constructive spin
- **No clichés** — Ban "the universe has a plan", "trust the process", "everything happens for a reason"

## Ephemeris Data

### Using pyswisseph (recommended)

```python
import swisseph as swe
from datetime import datetime

def get_planet_position(planet_id, dt):
    """Get planet longitude in zodiac."""
    jd = swe.julday(dt.year, dt.month, dt.day, dt.hour + dt.minute/60)
    pos = swe.calc_ut(jd, planet_id)[0]
    longitude = pos[0]
    sign_num = int(longitude / 30)
    degree = longitude % 30
    signs = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo',
             'Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']
    return signs[sign_num], degree

# Planet IDs: SUN=0, MOON=1, MERCURY=2, VENUS=3, MARS=4,
#             JUPITER=5, SATURN=6, URANUS=7, NEPTUNE=8, PLUTO=9
```

### Install
```bash
pip install pyswisseph
```

## Cover Art Generation

### Pillow-based covers (no AI text artifacts)

```python
from PIL import Image, ImageDraw, ImageFont
import os

def generate_cover(sign, hook_text, date_range, colors, output_path):
    """Generate a 1080x1920 Shorts cover."""
    W, H = 1080, 1920
    img = Image.new('RGB', (W, H))
    draw = ImageDraw.Draw(img)

    # Gradient background
    for y in range(H):
        r = int(colors[0][0] + (colors[1][0]-colors[0][0]) * y/H)
        g = int(colors[0][1] + (colors[1][1]-colors[0][1]) * y/H)
        b = int(colors[0][2] + (colors[1][2]-colors[0][2]) * y/H)
        draw.line([(0,y),(W,y)], fill=(r,g,b))

    # Load fonts (adjust paths for your system)
    font_lg = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 120)
    font_md = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 56)
    font_sm = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)

    # Sign name (large, centered)
    draw.text((W//2, H*0.35), sign.upper(), font=font_lg, fill='white', anchor='mm')

    # Date range
    draw.text((W//2, H*0.48), date_range, font=font_md, fill=(255,215,0), anchor='mm')

    # Hook text
    draw.text((W//2, H*0.62), hook_text, font=font_md, fill='white', anchor='mm')

    # Brand
    draw.text((W//2, H*0.78), "WEEKLY TAROT", font=font_sm, fill=(200,200,200), anchor='mm')

    img.save(output_path, quality=95)

# Color schemes per sign
SIGN_COLORS = {
    'aries':       [(220,50,30),  (120,20,60)],
    'taurus':      [(30,120,50),  (15,60,30)],
    'gemini':      [(230,200,40), (180,120,20)],
    'cancer':      [(150,180,220),(60,80,140)],
    'leo':         [(240,170,30), (200,100,10)],
    'virgo':       [(80,140,80),  (40,80,50)],
    'libra':       [(200,160,200),(120,80,150)],
    'scorpio':     [(140,20,40),  (60,10,40)],
    'sagittarius': [(160,80,180), (100,40,120)],
    'capricorn':   [(80,60,50),   (30,25,20)],
    'aquarius':    [(40,100,220), (20,50,140)],
    'pisces':      [(160,130,200),(80,60,130)],
}
```

### Cover Rules
- ⚠️ **Never use Unicode zodiac symbols** (♈♉ etc.) — most fonts render them as ☒
- Use English sign names in large text instead
- Text must be readable at thumbnail size (phone screen)
- Keep important elements away from bottom 15% (YouTube UI overlay)

## Content Calendar

### Weekly Cycle
| Day | Content | Platform |
|-----|---------|----------|
| Mon | 12 sign readings (video) | YouTube Shorts, TikTok |
| Wed | Mid-week energy check | Instagram Reel |
| Fri | Weekend tarot pull | TikTok, Shorts |

### Event-Driven (auto-detect from ephemeris)
- Mercury Retrograde → "Survival guide" series
- Full/New Moon → Moon ritual + tarot spread
- Eclipse season → "Eclipse portal" specials
- Major conjunctions → Deep-dive explainer + 12-sign impact

## Sensitive Content Notes

Platform content policies vary. Avoid:
- Health/medical claims ("this card says you'll recover")
- Financial advice ("invest now, Jupiter says so")
- Fear-inducing predictions ("danger ahead", "death card means...")
- Always frame readings as reflection tools, not predictions

## [Additional Markdown]

### references/tarot-cards.md

# Tarot Card Reference

## Major Arcana (22 cards)

| # | Card | Keywords (Upright) | Keywords (Reversed) |
|---|------|--------------------|---------------------|
| 0 | The Fool | New beginnings, spontaneity, leap of faith | Recklessness, fear of change |
| 1 | The Magician | Manifestation, resourcefulness, power | Manipulation, untapped potential |
| 2 | The High Priestess | Intuition, inner knowing, mystery | Secrets, disconnection from self |
| 3 | The Empress | Abundance, nurturing, creativity | Dependence, creative block |
| 4 | The Emperor | Structure, authority, stability | Rigidity, control issues |
| 5 | The Hierophant | Tradition, guidance, conformity | Rebellion, unorthodox approaches |
| 6 | The Lovers | Choice, partnership, alignment | Misalignment, avoidance |
| 7 | The Chariot | Willpower, determination, control | Lack of direction, aggression |
| 8 | Strength | Courage, patience, inner power | Self-doubt, weakness |
| 9 | The Hermit | Solitude, reflection, wisdom | Isolation, withdrawal |
| 10 | Wheel of Fortune | Change, cycles, fate | Bad luck, resistance to change |
| 11 | Justice | Fairness, truth, accountability | Dishonesty, imbalance |
| 12 | The Hanged Man | Surrender, new perspective, pause | Stalling, martyrdom |
| 13 | Death | Transformation, ending, transition | Resistance to change, stagnation |
| 14 | Temperance | Balance, moderation, patience | Excess, imbalance |
| 15 | The Devil | Bondage, materialism, shadow self | Breaking free, reclaiming power |
| 16 | The Tower | Upheaval, revelation, sudden change | Avoidance of disaster, fear of change |
| 17 | The Star | Hope, renewal, inspiration | Despair, disconnection |
| 18 | The Moon | Illusion, fear, subconscious | Clarity emerging, release of fear |
| 19 | The Sun | Joy, success, vitality | Temporary sadness, lack of clarity |
| 20 | Judgement | Awakening, reckoning, rebirth | Self-doubt, refusal to learn |
| 21 | The World | Completion, achievement, wholeness | Incompletion, shortcuts |

## Suit Associations (Minor Arcana)

| Suit | Element | Domain | Energy |
|------|---------|--------|--------|
| Wands | Fire | Creativity, passion, career | Action, ambition |
| Cups | Water | Emotions, relationships, intuition | Feeling, connection |
| Swords | Air | Intellect, conflict, truth | Thought, communication |
| Pentacles | Earth | Material, finance, health | Stability, manifestation |

## House-Sign Mapping (for transit readings)

| House | Natural Sign | Life Area |
|-------|-------------|-----------|
| 1st | Aries | Self, identity, appearance |
| 2nd | Taurus | Money, values, self-worth |
| 3rd | Gemini | Communication, learning, siblings |
| 4th | Cancer | Home, family, roots |
| 5th | Leo | Creativity, romance, children |
| 6th | Virgo | Health, daily routine, service |
| 7th | Libra | Partnerships, marriage, contracts |
| 8th | Scorpio | Shared resources, transformation, intimacy |
| 9th | Sagittarius | Philosophy, travel, higher education |
| 10th | Capricorn | Career, public image, authority |
| 11th | Aquarius | Friends, groups, future vision |
| 12th | Pisces | Subconscious, spirituality, hidden things |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alexyuui",
  "slug": "tarot-content",
  "displayName": "Tarot Content",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771724428280,
    "commit": "https://github.com/openclaw/skills/commit/98ebb5cc906336bc75c910ac4b3cc8640abd0219"
  },
  "history": []
}
```

### scripts/ephemeris_helper.py

```python
#!/usr/bin/env python3
"""
Ephemeris helper — fetch planetary positions and major aspects.
Requires: pip install pyswisseph
"""

import swisseph as swe
from datetime import datetime, timedelta

SIGNS = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo',
         'Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces']

PLANETS = {
    'Sun': swe.SUN, 'Moon': swe.MOON, 'Mercury': swe.MERCURY,
    'Venus': swe.VENUS, 'Mars': swe.MARS, 'Jupiter': swe.JUPITER,
    'Saturn': swe.SATURN, 'Uranus': swe.URANUS, 'Neptune': swe.NEPTUNE,
    'Pluto': swe.PLUTO
}

ASPECTS = {
    'conjunction': 0, 'sextile': 60, 'square': 90,
    'trine': 120, 'opposition': 180
}
ASPECT_ORBS = {
    'conjunction': 8, 'sextile': 6, 'square': 7,
    'trine': 8, 'opposition': 8
}


def get_julian_day(dt):
    """Convert datetime to Julian day."""
    return swe.julday(dt.year, dt.month, dt.day, dt.hour + dt.minute / 60.0)


def get_planet_position(planet_id, dt):
    """Return (sign, degree, longitude) for a planet at given datetime."""
    jd = get_julian_day(dt)
    result = swe.calc_ut(jd, planet_id)
    lon = result[0][0]
    sign_idx = int(lon / 30)
    degree = lon % 30
    return SIGNS[sign_idx], degree, lon


def get_all_positions(dt):
    """Get all planet positions at a given datetime."""
    positions = {}
    for name, pid in PLANETS.items():
        sign, deg, lon = get_planet_position(pid, dt)
        positions[name] = {
            'sign': sign, 'degree': round(deg, 2), 'longitude': round(lon, 4)
        }
    return positions


def find_aspects(dt, orb_factor=1.0):
    """Find all major aspects between planets."""
    positions = get_all_positions(dt)
    planet_names = list(positions.keys())
    aspects_found = []

    for i in range(len(planet_names)):
        for j in range(i + 1, len(planet_names)):
            p1, p2 = planet_names[i], planet_names[j]
            lon1 = positions[p1]['longitude']
            lon2 = positions[p2]['longitude']
            diff = abs(lon1 - lon2)
            if diff > 180:
                diff = 360 - diff

            for aspect_name, angle in ASPECTS.items():
                orb = ASPECT_ORBS[aspect_name] * orb_factor
                if abs(diff - angle) <= orb:
                    aspects_found.append({
                        'planet1': p1, 'planet2': p2,
                        'aspect': aspect_name,
                        'orb': round(abs(diff - angle), 2),
                        'exact_diff': round(diff, 2)
                    })

    return aspects_found


def weekly_summary(start_date):
    """Generate a weekly planetary summary."""
    positions_start = get_all_positions(start_date)
    end_date = start_date + timedelta(days=7)
    positions_end = get_all_positions(end_date)
    aspects = find_aspects(start_date + timedelta(days=3))  # mid-week aspects

    sign_changes = []
    for planet in PLANETS:
        if positions_start[planet]['sign'] != positions_end[planet]['sign']:
            sign_changes.append({
                'planet': planet,
                'from': positions_start[planet]['sign'],
                'to': positions_end[planet]['sign']
            })

    return {
        'start': start_date.isoformat(),
        'end': end_date.isoformat(),
        'positions': positions_start,
        'aspects': aspects,
        'sign_changes': sign_changes
    }


if __name__ == '__main__':
    import json
    now = datetime.utcnow()
    print("=== Planetary Positions ===")
    for name, data in get_all_positions(now).items():
        print(f"  {name:10s}: {data['sign']:13s} {data['degree']:6.2f}°")

    print("\n=== Major Aspects ===")
    for a in find_aspects(now):
        print(f"  {a['planet1']} {a['aspect']} {a['planet2']} (orb: {a['orb']}°)")

    print("\n=== Weekly Summary (JSON) ===")
    summary = weekly_summary(now)
    print(json.dumps(summary, indent=2, default=str))
```

