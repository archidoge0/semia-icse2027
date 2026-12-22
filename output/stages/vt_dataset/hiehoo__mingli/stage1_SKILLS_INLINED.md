---
name: mingli
description: "Mingli (命理) — Multi-system daily horoscope: Western astrology (natal chart + transits), Ba-Zi / Four Pillars (Bát Tự), numerology, I Ching (Kinh Dịch). Kerykeion + astronomyapi.com. Telegram delivery."
version: 2.0.0
---

# Mingli 命理

Multi-system divination skill: Western astrology (Placidus houses, precise aspects), Ba-Zi / Four Pillars (Ngu Hanh), numerology (LifePath + personal cycles), and I Ching (hexagram + SPARK). Delivered daily via Telegram cron or on-demand.

## Modes

| Mode | Description | Trigger |
|------|-------------|---------|
| **Setup** | Register birth data, compute all charts | "set up my horoscope" |
| **Daily** | Automated 4-system horoscope via cron | Cron schedule |
| **On-demand** | Instant horoscope | "my horoscope", "horoscope now" |
| **I Ching** | Hexagram reading (random or manual) | "cast I Ching", "throw hexagram" |
| **Manage** | Pause/resume/change time | "pause horoscope", "change horoscope time" |

## Scripts

```bash
# Western natal chart (kerykeion — houses, aspects, nodes)
.claude/skills/.venv/bin/python3 .claude/skills/mingli/scripts/calculate-western-natal-chart-using-kerykeion.py \
  --date 2000-03-25 --time 12:00 --tz "Asia/Saigon" --lat 21.0245 --lon 105.84117 --name "User"

# Ba-Zi Four Pillars + Western zodiac
.claude/skills/.venv/bin/python3 .claude/skills/mingli/scripts/calculate-bazi.py \
  --date 1990-05-15 --time 14:30 --tz "Asia/Saigon"

# Planetary positions (astronomyapi.com fallback for transit data)
.claude/skills/.venv/bin/python3 .claude/skills/mingli/scripts/fetch-planetary-positions.py \
  --lat 10.8231 --lon 106.6297

# Numerology — LifePath, Birthday, Attitude, Challenges, Pinnacles, Personal cycles
.claude/skills/.venv/bin/python3 .claude/skills/mingli/scripts/calculate-numerology.py \
  --date 2000-03-25

# I Ching hexagram casting
.claude/skills/.venv/bin/python3 .claude/skills/mingli/scripts/cast-i-ching-hexagram.py --mode random
.claude/skills/.venv/bin/python3 .claude/skills/mingli/scripts/cast-i-ching-hexagram.py \
  --mode manual --upper Kan --lower Kun --moving 2,1
```

## Setup Mode

1. Ask for: **birth date** (YYYY-MM-DD), **birth time** (HH:MM), **birth city** (lat/lon + timezone)
2. Ask for: **Telegram chat ID**, **preferred delivery time** + **timezone**
3. Run all calculation scripts: natal chart, Ba-Zi, numerology
4. Write results to `~/clawd/memory/horoscope-users.md` (include lat/lon, LifePath number)
5. Create daily cron job
6. Confirm: Western sign + ASC + Ba-Zi Day Master + LifePath + delivery schedule

## Daily Mode

Cron triggers 4 scripts → all JSON fed to LLM → compose multi-system horoscope → Telegram.

See `references/horoscope-prompt-template.md` for full agentTurn message.

## On-Demand Mode

Trigger: "my horoscope", "horoscope now", "what's my horoscope today"

Same flow, inline (not isolated session). Includes daily I Ching hexagram.

## I Ching Mode

Trigger: "cast I Ching", "throw hexagram", "que Kinh Dich"

- **Random cast:** 3-coin method, cryptographic randomness
- **Manual input:** User provides upper/lower trigrams + moving lines
- Output: primary hexagram, moving lines, transformed hexagram, SPARK summary

## Management Commands

| Command | Action |
|---------|--------|
| "pause horoscope" | Disable cron job |
| "resume horoscope" | Enable cron job |
| "change horoscope time to 7am" | Update cron schedule |
| "remove horoscope" | Delete cron job + memory entry |

## Cron Delivery

One cron job per user: `horoscope-daily-{username}`

```json
{
  "name": "horoscope-daily-{username}",
  "enabled": true,
  "schedule": { "kind": "cron", "expr": "0 {hour} * * *", "tz": "{timezone}" },
  "sessionTarget": "isolated",
  "payload": {
    "kind": "agentTurn",
    "message": "[prompt from references/horoscope-prompt-template.md]",
    "model": "claude-sonnet-4-20250514",
    "timeoutSeconds": 180,
    "deliver": true,
    "channel": "telegram",
    "to": "{telegram_chat_id}"
  },
  "isolation": { "postToMainPrefix": "Horoscope delivered", "postToMainMode": "summary" }
}
```

## State Tracking

File: `state/users.json` — maps usernames to cron job IDs.

## Error Handling

- **kerykeion fails:** Fallback to `fetch-planetary-positions.py` (API-based, no houses)
- **API down:** LLM generates horoscope from zodiac knowledge only
- **Memory missing:** Prompt user to run setup first
- **I Ching data missing:** Generate hexagram from embedded trigram math only

## References

- `references/astronomyapi-reference.md` - API auth + endpoints
- `references/zodiac-reference.md` - Western + Chinese zodiac tables, stems, branches
- `references/horoscope-prompt-template.md` - LLM prompt for daily generation
- `references/i-ching-64-hexagrams.json` - 64 hexagrams with Chinese/Vietnamese names

## Dependencies

- **kerykeion** (pip) — natal chart, houses, aspects. Install: `pip install kerykeion`
- **astronomyapi.com** — env: `ASTRONOMY_APP_ID`, `ASTRONOMY_APP_SECRET`
- All other scripts: Python stdlib only

## [Additional Markdown]

### references/astronomyapi-reference.md

# AstronomyAPI Reference

**Base URL:** `https://api.astronomyapi.com`
**Auth:** Basic Auth — `base64(applicationId:applicationSecret)`
**Env vars:** `ASTRONOMY_APP_ID`, `ASTRONOMY_APP_SECRET`

## Endpoints

### Planetary Positions
`GET /api/v2/bodies/positions`

Params: `latitude`, `longitude`, `elevation`, `from_date`, `to_date`, `time`

Returns: ecliptic longitude/latitude, RA/Dec, distance for each body.

### Single Body
`GET /api/v2/bodies/positions/:body`

Same params; returns single body in tabular format.

### Moon Phase
`POST /api/v2/studio/moon-phase`

Body: `{ "format": "png", "style": { "moonStyle": "sketch", "backgroundStyle": "stars" }, "observer": { "latitude": N, "longitude": N } }`

Returns: moon phase image URL.

## Bodies Available

Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune, Pluto

## Rate Limits

- Free tier, IP-based limits
- 429 on excess — retry with backoff
- Daily single-call pattern well within limits

## Notes

- Returns **astronomical** data, not astrological
- Zodiac sign calculation done locally from ecliptic longitude
- Retrograde detection: compare today vs yesterday longitude
- Aspect detection: calculate angular separation between planets

### references/horoscope-prompt-template.md

# Horoscope Prompt Template

## agentTurn Message (Daily Cron)

```
Generate a personalized daily horoscope for {user_name}.

Step 1: Read birth data
- memory_search "horoscope {user_name}"
- Extract: western sign, Ba-Zi chart, day master, five elements, telegram chat ID

Step 2: Get planetary data
- Run: python3 .claude/skills/daily-horoscope/scripts/fetch-planetary-positions.py --lat {lat} --lon {lon}
- If script fails, skip transit section and use general zodiac knowledge only

Step 3: Calculate today's Ba-Zi
- Run: python3 .claude/skills/daily-horoscope/scripts/calculate-bazi.py --date {today} --time 12:00 --tz "{tz}"
- Extract today's day pillar for interaction analysis

Step 4: Compose horoscope using this format:

---
{zodiac_emoji} {Western_Sign} Daily Horoscope — {user_name}
{formatted_date}

**Sun Sign Reading**
[3-4 sentences about {western_sign} today. Reference specific planet transits from Step 2. Focus on the most impactful transit for this sign. Be specific, not vague.]

**Ba-Zi / Bat Tu Daily Analysis**
Day Master: {day_master_viet} ({element}, {polarity})
Today's Pillar: {today_stem_viet} {today_branch_viet} ({element} {animal})
Element Flow: [Explain if today's elements generate (tuong sinh) or destroy (tuong khac) the Day Master]
Branch Relation: [Check natal branches vs today's branch for harmony (hop), clash (xung), or punishment (hinh)]
Advice: [1 sentence practical advice based on element interaction]

**Key Transits**
[List 2-3 most significant aspects from planetary data]
- {Planet1} {aspect} {Planet2}: {1-sentence meaning}

**Moon in {sign} ({phase})**
[1-2 sentences emotional/intuitive guidance based on moon sign and phase]

Lucky: {color} | {number} | {element_to_favor}
---

Step 5: Send via telegram_actions to {chat_id}

IMPORTANT:
- Use ONLY the planetary data provided by the script. Do not invent positions.
- Keep total length 150-250 words.
- Tone: warm, insightful, practical. Not vague fortune-cookie style.
- Include both Vietnamese and English terms for Ba-Zi concepts.
```

## Fallback Prompt (No API Data)

```
Generate a personalized daily horoscope for {user_name}.

Step 1: Read birth data from memory (memory_search "horoscope {user_name}")
Step 2: planetary script unavailable today. Skip specific transits.
Step 3: Calculate today's Ba-Zi pillar.

Compose horoscope using general zodiac knowledge for {western_sign}.
Focus on Ba-Zi analysis (Day Master interaction with today's pillar).
Omit "Key Transits" section. Keep other sections.
Note at bottom: "Transit data unavailable today — general reading."
```

## Variable Substitution

| Variable | Source | Example |
|----------|--------|---------|
| `{user_name}` | Memory file | "Hieu" |
| `{western_sign}` | Memory file | "Taurus" |
| `{day_master_viet}` | Memory file | "Canh" |
| `{lat}`, `{lon}` | Birth city coords | 10.82, 106.63 |
| `{tz}` | Memory file | "Asia/Saigon" |
| `{chat_id}` | Memory file | "-100123456789" |
| `{today}` | Runtime | "2026-02-02" |
| `{formatted_date}` | Runtime | "Sunday, February 2, 2026" |

## Zodiac Emoji Map

Aries: ram, Taurus: bull, Gemini: twins, Cancer: crab, Leo: lion, Virgo: woman,
Libra: scales, Scorpio: scorpion, Sagittarius: bow, Capricorn: goat, Aquarius: water,
Pisces: fish

### references/zodiac-reference.md

# Zodiac Reference

## Western Zodiac (Tropical)

| Sign | Date Range | Ecliptic Longitude | Element | Ruler |
|------|-----------|-------------------|---------|-------|
| Aries | Mar 21 - Apr 19 | 0-30 | Fire | Mars |
| Taurus | Apr 20 - May 20 | 30-60 | Earth | Venus |
| Gemini | May 21 - Jun 20 | 60-90 | Air | Mercury |
| Cancer | Jun 21 - Jul 22 | 90-120 | Water | Moon |
| Leo | Jul 23 - Aug 22 | 120-150 | Fire | Sun |
| Virgo | Aug 23 - Sep 22 | 150-180 | Earth | Mercury |
| Libra | Sep 23 - Oct 22 | 180-210 | Air | Venus |
| Scorpio | Oct 23 - Nov 21 | 210-240 | Water | Pluto/Mars |
| Sagittarius | Nov 22 - Dec 21 | 240-270 | Fire | Jupiter |
| Capricorn | Dec 22 - Jan 19 | 270-300 | Earth | Saturn |
| Aquarius | Jan 20 - Feb 18 | 300-330 | Air | Uranus/Saturn |
| Pisces | Feb 19 - Mar 20 | 330-360 | Water | Neptune/Jupiter |

## Chinese Zodiac (12 Animals)

Formula: `(year - 4) % 12` → index into cycle

| Index | Animal | Vietnamese |
|-------|--------|-----------|
| 0 | Rat | Tý |
| 1 | Ox | Sửu |
| 2 | Tiger | Dần |
| 3 | Rabbit | Mão |
| 4 | Dragon | Thìn |
| 5 | Snake | Tỵ |
| 6 | Horse | Ngọ |
| 7 | Goat | Mùi |
| 8 | Monkey | Thân |
| 9 | Rooster | Dậu |
| 10 | Dog | Tuất |
| 11 | Pig | Hợi |

## Heavenly Stems (Thiên Can)

| Index | Chinese | Vietnamese | Element | Polarity |
|-------|---------|-----------|---------|----------|
| 0 | 甲 | Giáp | Wood | Yang (+) |
| 1 | 乙 | Ất | Wood | Yin (-) |
| 2 | 丙 | Bính | Fire | Yang (+) |
| 3 | 丁 | Đinh | Fire | Yin (-) |
| 4 | 戊 | Mậu | Earth | Yang (+) |
| 5 | 己 | Kỷ | Earth | Yin (-) |
| 6 | 庚 | Canh | Metal | Yang (+) |
| 7 | 辛 | Tân | Metal | Yin (-) |
| 8 | 壬 | Nhâm | Water | Yang (+) |
| 9 | 癸 | Quý | Water | Yin (-) |

## Earthly Branches (Địa Chi)

| Index | Chinese | Vietnamese | Animal | Element |
|-------|---------|-----------|--------|---------|
| 0 | 子 | Tý | Rat | Water |
| 1 | 丑 | Sửu | Ox | Earth |
| 2 | 寅 | Dần | Tiger | Wood |
| 3 | 卯 | Mão | Rabbit | Wood |
| 4 | 辰 | Thìn | Dragon | Earth |
| 5 | 巳 | Tỵ | Snake | Fire |
| 6 | 午 | Ngọ | Horse | Fire |
| 7 | 未 | Mùi | Goat | Earth |
| 8 | 申 | Thân | Monkey | Metal |
| 9 | 酉 | Dậu | Rooster | Metal |
| 10 | 戌 | Tuất | Dog | Earth |
| 11 | 亥 | Hợi | Pig | Water |

## Five Elements (Ngu Hanh)

### Generation Cycle (Tuong Sinh)
Wood -> Fire -> Earth -> Metal -> Water -> Wood

### Destruction Cycle (Tuong Khac)
Wood -> Earth -> Water -> Fire -> Metal -> Wood

## Branch Relations

### Six Harmonies (Luc Hop)
Ty-Suu, Dan-Hoi, Mao-Tuat, Thin-Dau, Ty-Than, Ngo-Mui

### Six Clashes (Luc Xung)
Ty-Ngo, Suu-Mui, Dan-Than, Mao-Dau, Thin-Tuat, Ty-Hoi

## Zodiac Emojis

Western: Aries=ram, Taurus=bull, Gemini=twins, Cancer=crab, Leo=lion, Virgo=maiden, Libra=scales, Scorpio=scorpion, Sagittarius=archer, Capricorn=goat, Aquarius=water-bearer, Pisces=fish

Chinese: Rat=mouse, Ox=ox, Tiger=tiger, Rabbit=rabbit, Dragon=dragon, Snake=snake, Horse=horse, Goat=goat, Monkey=monkey, Rooster=rooster, Dog=dog, Pig=pig


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hiehoo",
  "slug": "mingli",
  "displayName": "AsianSeeker - Openclaw FortuneTeller",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770029292103,
    "commit": "https://github.com/clawdbot/skills/commit/bc9dd0804bd3dd5e5277680151156b121c74d961"
  },
  "history": []
}
```

### references/i-ching-64-hexagrams.json

```json
[
  {"num":1,"name":"Qian","viet":"Càn","meaning":"The Creative","upper":"Qian","lower":"Qian","element":"Heaven/Heaven","keyword":"Strength"},
  {"num":2,"name":"Kun","viet":"Khôn","meaning":"The Receptive","upper":"Kun","lower":"Kun","element":"Earth/Earth","keyword":"Devotion"},
  {"num":3,"name":"Zhun","viet":"Truân","meaning":"Difficulty at Beginning","upper":"Kan","lower":"Zhen","element":"Water/Thunder","keyword":"Sprouting"},
  {"num":4,"name":"Meng","viet":"Mông","meaning":"Youthful Folly","upper":"Gen","lower":"Kan","element":"Mountain/Water","keyword":"Learning"},
  {"num":5,"name":"Xu","viet":"Nhu","meaning":"Waiting","upper":"Kan","lower":"Qian","element":"Water/Heaven","keyword":"Patience"},
  {"num":6,"name":"Song","viet":"Tụng","meaning":"Conflict","upper":"Qian","lower":"Kan","element":"Heaven/Water","keyword":"Dispute"},
  {"num":7,"name":"Shi","viet":"Sư","meaning":"The Army","upper":"Kun","lower":"Kan","element":"Earth/Water","keyword":"Discipline"},
  {"num":8,"name":"Bi","viet":"Tỷ","meaning":"Holding Together","upper":"Kan","lower":"Kun","element":"Water/Earth","keyword":"Union"},
  {"num":9,"name":"Xiao Chu","viet":"Tiểu Súc","meaning":"Small Taming","upper":"Xun","lower":"Qian","element":"Wind/Heaven","keyword":"Restraint"},
  {"num":10,"name":"Lu","viet":"Lý","meaning":"Treading","upper":"Qian","lower":"Dui","element":"Heaven/Lake","keyword":"Conduct"},
  {"num":11,"name":"Tai","viet":"Thái","meaning":"Peace","upper":"Kun","lower":"Qian","element":"Earth/Heaven","keyword":"Prosperity"},
  {"num":12,"name":"Pi","viet":"Bĩ","meaning":"Standstill","upper":"Qian","lower":"Kun","element":"Heaven/Earth","keyword":"Stagnation"},
  {"num":13,"name":"Tong Ren","viet":"Đồng Nhân","meaning":"Fellowship","upper":"Qian","lower":"Li","element":"Heaven/Fire","keyword":"Community"},
  {"num":14,"name":"Da You","viet":"Đại Hữu","meaning":"Great Possession","upper":"Li","lower":"Qian","element":"Fire/Heaven","keyword":"Abundance"},
  {"num":15,"name":"Qian","viet":"Khiêm","meaning":"Modesty","upper":"Kun","lower":"Gen","element":"Earth/Mountain","keyword":"Humility"},
  {"num":16,"name":"Yu","viet":"Dự","meaning":"Enthusiasm","upper":"Zhen","lower":"Kun","element":"Thunder/Earth","keyword":"Delight"},
  {"num":17,"name":"Sui","viet":"Tùy","meaning":"Following","upper":"Dui","lower":"Zhen","element":"Lake/Thunder","keyword":"Adaptation"},
  {"num":18,"name":"Gu","viet":"Cổ","meaning":"Work on Decay","upper":"Gen","lower":"Xun","element":"Mountain/Wind","keyword":"Repair"},
  {"num":19,"name":"Lin","viet":"Lâm","meaning":"Approach","upper":"Kun","lower":"Dui","element":"Earth/Lake","keyword":"Advance"},
  {"num":20,"name":"Guan","viet":"Quán","meaning":"Contemplation","upper":"Xun","lower":"Kun","element":"Wind/Earth","keyword":"Observation"},
  {"num":21,"name":"Shi He","viet":"Phệ Hạp","meaning":"Biting Through","upper":"Li","lower":"Zhen","element":"Fire/Thunder","keyword":"Reform"},
  {"num":22,"name":"Bi","viet":"Bí","meaning":"Grace","upper":"Gen","lower":"Li","element":"Mountain/Fire","keyword":"Beauty"},
  {"num":23,"name":"Bo","viet":"Bác","meaning":"Splitting Apart","upper":"Gen","lower":"Kun","element":"Mountain/Earth","keyword":"Erosion"},
  {"num":24,"name":"Fu","viet":"Phục","meaning":"Return","upper":"Kun","lower":"Zhen","element":"Earth/Thunder","keyword":"Renewal"},
  {"num":25,"name":"Wu Wang","viet":"Vô Vọng","meaning":"Innocence","upper":"Qian","lower":"Zhen","element":"Heaven/Thunder","keyword":"Sincerity"},
  {"num":26,"name":"Da Chu","viet":"Đại Súc","meaning":"Great Taming","upper":"Gen","lower":"Qian","element":"Mountain/Heaven","keyword":"Accumulation"},
  {"num":27,"name":"Yi","viet":"Di","meaning":"Nourishment","upper":"Gen","lower":"Zhen","element":"Mountain/Thunder","keyword":"Sustenance"},
  {"num":28,"name":"Da Guo","viet":"Đại Quá","meaning":"Great Exceeding","upper":"Dui","lower":"Xun","element":"Lake/Wind","keyword":"Excess"},
  {"num":29,"name":"Kan","viet":"Khảm","meaning":"The Abysmal","upper":"Kan","lower":"Kan","element":"Water/Water","keyword":"Danger"},
  {"num":30,"name":"Li","viet":"Ly","meaning":"The Clinging","upper":"Li","lower":"Li","element":"Fire/Fire","keyword":"Clarity"},
  {"num":31,"name":"Xian","viet":"Hàm","meaning":"Influence","upper":"Dui","lower":"Gen","element":"Lake/Mountain","keyword":"Attraction"},
  {"num":32,"name":"Heng","viet":"Hằng","meaning":"Duration","upper":"Zhen","lower":"Xun","element":"Thunder/Wind","keyword":"Perseverance"},
  {"num":33,"name":"Dun","viet":"Độn","meaning":"Retreat","upper":"Qian","lower":"Gen","element":"Heaven/Mountain","keyword":"Withdrawal"},
  {"num":34,"name":"Da Zhuang","viet":"Đại Tráng","meaning":"Great Power","upper":"Zhen","lower":"Qian","element":"Thunder/Heaven","keyword":"Vigor"},
  {"num":35,"name":"Jin","viet":"Tấn","meaning":"Progress","upper":"Li","lower":"Kun","element":"Fire/Earth","keyword":"Advancement"},
  {"num":36,"name":"Ming Yi","viet":"Minh Di","meaning":"Darkening of Light","upper":"Kun","lower":"Li","element":"Earth/Fire","keyword":"Concealment"},
  {"num":37,"name":"Jia Ren","viet":"Gia Nhân","meaning":"The Family","upper":"Xun","lower":"Li","element":"Wind/Fire","keyword":"Household"},
  {"num":38,"name":"Kui","viet":"Khuê","meaning":"Opposition","upper":"Li","lower":"Dui","element":"Fire/Lake","keyword":"Divergence"},
  {"num":39,"name":"Jian","viet":"Kiển","meaning":"Obstruction","upper":"Kan","lower":"Gen","element":"Water/Mountain","keyword":"Obstacle"},
  {"num":40,"name":"Xie","viet":"Giải","meaning":"Deliverance","upper":"Zhen","lower":"Kan","element":"Thunder/Water","keyword":"Release"},
  {"num":41,"name":"Sun","viet":"Tổn","meaning":"Decrease","upper":"Gen","lower":"Dui","element":"Mountain/Lake","keyword":"Sacrifice"},
  {"num":42,"name":"Yi","viet":"Ích","meaning":"Increase","upper":"Xun","lower":"Zhen","element":"Wind/Thunder","keyword":"Benefit"},
  {"num":43,"name":"Guai","viet":"Quải","meaning":"Breakthrough","upper":"Dui","lower":"Qian","element":"Lake/Heaven","keyword":"Resolution"},
  {"num":44,"name":"Gou","viet":"Cấu","meaning":"Coming to Meet","upper":"Qian","lower":"Xun","element":"Heaven/Wind","keyword":"Encounter"},
  {"num":45,"name":"Cui","viet":"Tụy","meaning":"Gathering Together","upper":"Dui","lower":"Kun","element":"Lake/Earth","keyword":"Assembly"},
  {"num":46,"name":"Sheng","viet":"Thăng","meaning":"Pushing Upward","upper":"Kun","lower":"Xun","element":"Earth/Wind","keyword":"Ascent"},
  {"num":47,"name":"Kun","viet":"Khốn","meaning":"Oppression","upper":"Dui","lower":"Kan","element":"Lake/Water","keyword":"Exhaustion"},
  {"num":48,"name":"Jing","viet":"Tỉnh","meaning":"The Well","upper":"Kan","lower":"Xun","element":"Water/Wind","keyword":"Source"},
  {"num":49,"name":"Ge","viet":"Cách","meaning":"Revolution","upper":"Dui","lower":"Li","element":"Lake/Fire","keyword":"Change"},
  {"num":50,"name":"Ding","viet":"Đỉnh","meaning":"The Cauldron","upper":"Li","lower":"Xun","element":"Fire/Wind","keyword":"Transformation"},
  {"num":51,"name":"Zhen","viet":"Chấn","meaning":"The Arousing","upper":"Zhen","lower":"Zhen","element":"Thunder/Thunder","keyword":"Shock"},
  {"num":52,"name":"Gen","viet":"Cấn","meaning":"Keeping Still","upper":"Gen","lower":"Gen","element":"Mountain/Mountain","keyword":"Stillness"},
  {"num":53,"name":"Jian","viet":"Tiệm","meaning":"Development","upper":"Xun","lower":"Gen","element":"Wind/Mountain","keyword":"Gradual"},
  {"num":54,"name":"Gui Mei","viet":"Quy Muội","meaning":"Marrying Maiden","upper":"Zhen","lower":"Dui","element":"Thunder/Lake","keyword":"Affinity"},
  {"num":55,"name":"Feng","viet":"Phong","meaning":"Abundance","upper":"Zhen","lower":"Li","element":"Thunder/Fire","keyword":"Fullness"},
  {"num":56,"name":"Lu","viet":"Lữ","meaning":"The Wanderer","upper":"Li","lower":"Gen","element":"Fire/Mountain","keyword":"Travel"},
  {"num":57,"name":"Xun","viet":"Tốn","meaning":"The Gentle","upper":"Xun","lower":"Xun","element":"Wind/Wind","keyword":"Penetration"},
  {"num":58,"name":"Dui","viet":"Đoài","meaning":"The Joyous","upper":"Dui","lower":"Dui","element":"Lake/Lake","keyword":"Joy"},
  {"num":59,"name":"Huan","viet":"Hoán","meaning":"Dispersion","upper":"Xun","lower":"Kan","element":"Wind/Water","keyword":"Dissolution"},
  {"num":60,"name":"Jie","viet":"Tiết","meaning":"Limitation","upper":"Kan","lower":"Dui","element":"Water/Lake","keyword":"Moderation"},
  {"num":61,"name":"Zhong Fu","viet":"Trung Phu","meaning":"Inner Truth","upper":"Xun","lower":"Dui","element":"Wind/Lake","keyword":"Sincerity"},
  {"num":62,"name":"Xiao Guo","viet":"Tiểu Quá","meaning":"Small Exceeding","upper":"Zhen","lower":"Gen","element":"Thunder/Mountain","keyword":"Detail"},
  {"num":63,"name":"Ji Ji","viet":"Ký Tế","meaning":"After Completion","upper":"Kan","lower":"Li","element":"Water/Fire","keyword":"Fulfillment"},
  {"num":64,"name":"Wei Ji","viet":"Vị Tế","meaning":"Before Completion","upper":"Li","lower":"Kan","element":"Fire/Water","keyword":"Transition"}
]
```

### scripts/calculate-bazi.py

```python
#!/usr/bin/env python3
"""Ba-Zi (Four Pillars) Calculator - Western zodiac & Ba-Zi chart from birth date/time."""
import argparse
import json
from datetime import datetime
from zoneinfo import ZoneInfo

# 10 Heavenly Stems
STEMS = [
    {"zh": "甲", "viet": "Giáp", "element": "Wood", "polarity": "Yang"},
    {"zh": "乙", "viet": "Ất", "element": "Wood", "polarity": "Yin"},
    {"zh": "丙", "viet": "Bính", "element": "Fire", "polarity": "Yang"},
    {"zh": "丁", "viet": "Đinh", "element": "Fire", "polarity": "Yin"},
    {"zh": "戊", "viet": "Mậu", "element": "Earth", "polarity": "Yang"},
    {"zh": "己", "viet": "Kỷ", "element": "Earth", "polarity": "Yin"},
    {"zh": "庚", "viet": "Canh", "element": "Metal", "polarity": "Yang"},
    {"zh": "辛", "viet": "Tân", "element": "Metal", "polarity": "Yin"},
    {"zh": "壬", "viet": "Nhâm", "element": "Water", "polarity": "Yang"},
    {"zh": "癸", "viet": "Quý", "element": "Water", "polarity": "Yin"},
]
# 12 Earthly Branches
BRANCHES = [
    {"zh": "子", "viet": "Tý", "animal": "Rat", "element": "Water"},
    {"zh": "丑", "viet": "Sửu", "animal": "Ox", "element": "Earth"},
    {"zh": "寅", "viet": "Dần", "animal": "Tiger", "element": "Wood"},
    {"zh": "卯", "viet": "Mão", "animal": "Rabbit", "element": "Wood"},
    {"zh": "辰", "viet": "Thìn", "animal": "Dragon", "element": "Earth"},
    {"zh": "巳", "viet": "Tỵ", "animal": "Snake", "element": "Fire"},
    {"zh": "午", "viet": "Ngọ", "animal": "Horse", "element": "Fire"},
    {"zh": "未", "viet": "Mùi", "animal": "Goat", "element": "Earth"},
    {"zh": "申", "viet": "Thân", "animal": "Monkey", "element": "Metal"},
    {"zh": "酉", "viet": "Dậu", "animal": "Rooster", "element": "Metal"},
    {"zh": "戌", "viet": "Tuất", "animal": "Dog", "element": "Earth"},
    {"zh": "亥", "viet": "Hợi", "animal": "Pig", "element": "Water"},
]
# Western Zodiac signs (tropical dates)
WESTERN_SIGNS = [
    ("Capricorn", (12, 22), (1, 19)), ("Aquarius", (1, 20), (2, 18)),
    ("Pisces", (2, 19), (3, 20)), ("Aries", (3, 21), (4, 19)),
    ("Taurus", (4, 20), (5, 20)), ("Gemini", (5, 21), (6, 20)),
    ("Cancer", (6, 21), (7, 22)), ("Leo", (7, 23), (8, 22)),
    ("Virgo", (8, 23), (9, 22)), ("Libra", (9, 23), (10, 22)),
    ("Scorpio", (10, 23), (11, 21)), ("Sagittarius", (11, 22), (12, 21)),
]

def get_western_sign(month, day):
    for sign, (start_m, start_d), (end_m, end_d) in WESTERN_SIGNS:
        if start_m == end_m and month == start_m and start_d <= day <= end_d:
            return sign
        elif (month == start_m and day >= start_d) or (month == end_m and day <= end_d):
            return sign
    return "Capricorn"

def julian_day_number(year, month, day):
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    return day + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045

def calculate_year_pillar(year):
    return (year - 4) % 10, (year - 4) % 12

def calculate_month_pillar(year_stem_idx, month):
    month_to_branch = {2:2, 3:3, 4:4, 5:5, 6:6, 7:7, 8:8, 9:9, 10:10, 11:11, 12:0, 1:1}
    branch_idx = month_to_branch[month]
    base_stem = [2, 4, 6, 8, 0][year_stem_idx % 5]
    stem_idx = (base_stem + branch_idx - 2) % 10
    return stem_idx, branch_idx

def calculate_day_pillar(year, month, day):
    jdn = julian_day_number(year, month, day)
    return (jdn + 9) % 10, (jdn + 1) % 12

def calculate_hour_pillar(day_stem_idx, hour, minute):
    branch_idx = ((hour + 1) // 2) % 12
    base_stem = [0, 2, 4, 6, 8][day_stem_idx % 5]
    return (base_stem + branch_idx) % 10, branch_idx

def format_pillar(stem_idx, branch_idx):
    stem, branch = STEMS[stem_idx], BRANCHES[branch_idx]
    return {"stem": stem["zh"], "branch": branch["zh"],
            "viet": f"{stem['viet']} {branch['viet']}",
            "english": f"{stem['element']} {branch['animal']}"}

def calculate_five_elements(year_stem, year_branch, month_stem, month_branch,
                           day_stem, day_branch, hour_stem, hour_branch):
    elements = {"Wood": 0, "Fire": 0, "Earth": 0, "Metal": 0, "Water": 0}
    for stem_idx in [year_stem, month_stem, day_stem, hour_stem]:
        elements[STEMS[stem_idx]["element"]] += 1
    for branch_idx in [year_branch, month_branch, day_branch, hour_branch]:
        elements[BRANCHES[branch_idx]["element"]] += 1
    return elements

def analyze_elements(elements):
    lacking = [e for e, count in elements.items() if count == 0]
    strong = [e for e, count in elements.items() if count >= 3]
    parts = []
    if lacking: parts.append(f"Lacks {', '.join(lacking)}")
    if strong: parts.append(f"Strong in {', '.join(strong)}")
    return ". ".join(parts) if parts else "Balanced elements."

def calculate_bazi(date_str, time_str, tz_str):
    tz = ZoneInfo(tz_str)
    dt = datetime.fromisoformat(f"{date_str}T{time_str}").replace(tzinfo=tz)
    year, month, day, hour, minute = dt.year, dt.month, dt.day, dt.hour, dt.minute

    western_sign = get_western_sign(month, day)
    year_stem, year_branch = calculate_year_pillar(year)
    month_stem, month_branch = calculate_month_pillar(year_stem, month)
    day_stem, day_branch = calculate_day_pillar(year, month, day)
    hour_stem, hour_branch = calculate_hour_pillar(day_stem, hour, minute)

    bazi_chart = {"year": format_pillar(year_stem, year_branch),
                  "month": format_pillar(month_stem, month_branch),
                  "day": format_pillar(day_stem, day_branch),
                  "hour": format_pillar(hour_stem, hour_branch)}

    day_master_stem = STEMS[day_stem]
    day_master = {"chinese": day_master_stem["zh"], "viet": day_master_stem["viet"],
                  "element": day_master_stem["element"], "polarity": day_master_stem["polarity"]}

    elements = calculate_five_elements(year_stem, year_branch, month_stem, month_branch,
                                       day_stem, day_branch, hour_stem, hour_branch)

    return {"western_sign": western_sign, "bazi_chart": bazi_chart,
            "day_master": day_master, "five_elements": elements,
            "element_analysis": analyze_elements(elements)}

def main():
    parser = argparse.ArgumentParser(description="Calculate Ba-Zi chart")
    parser.add_argument("--date", required=True, help="Birth date (YYYY-MM-DD)")
    parser.add_argument("--time", required=True, help="Birth time (HH:MM)")
    parser.add_argument("--tz", required=True, help="Timezone (e.g., Asia/Saigon)")
    args = parser.parse_args()
    try:
        result = calculate_bazi(args.date, args.time, args.tz)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        exit(1)

if __name__ == "__main__":
    main()
```

### scripts/calculate-numerology.py

```python
#!/usr/bin/env python3
"""
Numerology calculations script (stdlib only).
Calculates Life Path, Birthday, Attitude, Challenges, Pinnacles, and Personal cycles.
"""

import argparse
import json
import sys
from datetime import datetime


def reduce(n):
    """
    Reduce number to single digit or master number (11, 22, 33).
    Example: 1990 → 1+9+9+0=19 → 1+9=10 → 1+0=1
    """
    if n in (11, 22, 33):
        return n

    while n > 9:
        n = sum(int(digit) for digit in str(n))
        if n in (11, 22, 33):
            return n

    return n


def calculate_life_path(year, month, day):
    """
    Life Path: reduce(full birth date digits).
    Example: 2000-03-25 → 2+0+0+0+0+3+2+5=12 → 1+2=3
    """
    total = sum(int(d) for d in f"{year:04d}{month:02d}{day:02d}")
    return reduce(total)


def calculate_birthday(day):
    """
    Birthday: reduce(day).
    Example: 25 → 2+5=7
    """
    return reduce(day)


def calculate_attitude(month, day):
    """
    Attitude: reduce(month + day).
    Example: 3+25=28 → 2+8=10 → 1+0=1
    """
    return reduce(month + day)


def calculate_challenges(year, month, day):
    """
    Challenges (4 levels):
    - C1 = abs(reduce(month) - reduce(day))
    - C2 = abs(reduce(day) - reduce(year))
    - C3 = abs(C1 - C2)
    - C4 = abs(reduce(month) - reduce(year))
    """
    rm = reduce(month)
    rd = reduce(day)
    ry = reduce(year)

    c1 = abs(rm - rd)
    c2 = abs(rd - ry)
    c3 = abs(c1 - c2)
    c4 = abs(rm - ry)

    return [c1, c2, c3, c4]


def calculate_pinnacles(year, month, day):
    """
    Pinnacles (4 levels):
    - P1 = reduce(month + day)
    - P2 = reduce(day + year)
    - P3 = reduce(P1 + P2)
    - P4 = reduce(month + year)
    """
    p1 = reduce(month + day)
    p2 = reduce(day + year)
    p3 = reduce(p1 + p2)
    p4 = reduce(month + year)

    return [p1, p2, p3, p4]


def calculate_personal_cycles(birth_month, birth_day, current_date):
    """
    Calculate Personal Year, Month, and Day.
    - Personal Year: reduce(birth_month + birth_day + current_year)
    - Personal Month: reduce(personal_year + current_month)
    - Personal Day: reduce(personal_month + current_day)
    """
    current_year = current_date.year
    current_month = current_date.month
    current_day = current_date.day

    personal_year = reduce(birth_month + birth_day + current_year)
    personal_month = reduce(personal_year + current_month)
    personal_day = reduce(personal_month + current_day)

    return personal_year, personal_month, personal_day


def get_number_meaning(number):
    """Get keyword meaning for numerology number."""
    meanings = {
        1: "Leadership",
        2: "Partnership",
        3: "Creativity",
        4: "Foundation",
        5: "Change",
        6: "Harmony",
        7: "Wisdom",
        8: "Power",
        9: "Completion",
        11: "Intuition",
        22: "Master Builder",
        33: "Master Teacher"
    }
    return meanings.get(number, "Unknown")


def main():
    parser = argparse.ArgumentParser(
        description="Calculate numerology numbers from birth date"
    )
    parser.add_argument(
        "--date",
        required=True,
        help="Birth date in YYYY-MM-DD format"
    )

    args = parser.parse_args()

    try:
        birth_date = datetime.strptime(args.date, "%Y-%m-%d")
    except ValueError:
        print(f"Error: Invalid date format. Use YYYY-MM-DD", file=sys.stderr)
        sys.exit(1)

    year = birth_date.year
    month = birth_date.month
    day = birth_date.day

    # Calculate core numbers
    life_path = calculate_life_path(year, month, day)
    birthday = calculate_birthday(day)
    attitude = calculate_attitude(month, day)
    challenges = calculate_challenges(year, month, day)
    pinnacles = calculate_pinnacles(year, month, day)

    # Calculate personal cycles (using today's date)
    today = datetime.now()
    personal_year, personal_month, personal_day = calculate_personal_cycles(
        month, day, today
    )

    # Build result
    result = {
        "birth_date": args.date,
        "life_path": {
            "number": life_path,
            "meaning": get_number_meaning(life_path)
        },
        "birthday": {
            "number": birthday,
            "meaning": get_number_meaning(birthday)
        },
        "attitude": {
            "number": attitude,
            "meaning": get_number_meaning(attitude)
        },
        "challenges": challenges,
        "pinnacles": pinnacles,
        "personal_year": {
            "number": personal_year,
            "meaning": get_number_meaning(personal_year)
        },
        "personal_month": {
            "number": personal_month,
            "meaning": get_number_meaning(personal_month)
        },
        "personal_day": {
            "number": personal_day,
            "meaning": get_number_meaning(personal_day)
        }
    }

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/calculate-western-natal-chart-using-kerykeion.py

```python
#!/usr/bin/env python3
"""
Calculate Western natal chart using kerykeion library.
Outputs JSON format compatible with Tiger's structure.
"""

import argparse
import json
import sys
from datetime import datetime
from typing import Dict, List, Any

try:
    from kerykeion import AstrologicalSubject, NatalAspects
except ImportError as e:
    print(json.dumps({"error": f"kerykeion not installed: {e}", "fallback": True}))
    sys.exit(1)


def calculate_aspects(subject: AstrologicalSubject) -> List[Dict[str, Any]]:
    """Calculate aspects between planets."""
    aspects_list = []

    try:
        # Use kerykeion's aspect calculator
        natal_aspects = NatalAspects(subject)

        # Map aspect types
        aspect_map = {
            0: "conjunction",
            60: "sextile",
            90: "square",
            120: "trine",
            180: "opposition"
        }

        # Extract aspects from kerykeion
        for aspect in natal_aspects.all_aspects:
            aspect_type = aspect_map.get(aspect["aspect_degrees"], "unknown")
            aspects_list.append({
                "from": aspect["p1_name"],
                "to": aspect["p2_name"],
                "type": aspect_type,
                "orb": abs(aspect["orbit"])
            })
    except Exception as e:
        # Fallback: manual aspect calculation
        planets = [
            ("Sun", subject.sun),
            ("Moon", subject.moon),
            ("Mercury", subject.mercury),
            ("Venus", subject.venus),
            ("Mars", subject.mars),
            ("Jupiter", subject.jupiter),
            ("Saturn", subject.saturn),
            ("Uranus", subject.uranus),
            ("Neptune", subject.neptune),
            ("Pluto", subject.pluto)
        ]

        # Calculate aspects manually
        for i, (name1, planet1) in enumerate(planets):
            for name2, planet2 in planets[i+1:]:
                lon1 = planet1.abs_pos
                lon2 = planet2.abs_pos

                angle = abs(lon1 - lon2)
                if angle > 180:
                    angle = 360 - angle

                # Check major aspects with orbs
                aspect_checks = [
                    (0, 8, "conjunction"),
                    (60, 6, "sextile"),
                    (90, 8, "square"),
                    (120, 8, "trine"),
                    (180, 8, "opposition")
                ]

                for aspect_angle, orb_limit, aspect_type in aspect_checks:
                    orb = abs(angle - aspect_angle)
                    if orb <= orb_limit:
                        aspects_list.append({
                            "from": name1,
                            "to": name2,
                            "type": aspect_type,
                            "orb": round(orb, 2)
                        })

    return aspects_list


SIGN_FULL = {"Ari": "Aries", "Tau": "Taurus", "Gem": "Gemini", "Can": "Cancer",
             "Leo": "Leo", "Vir": "Virgo", "Lib": "Libra", "Sco": "Scorpio",
             "Sag": "Sagittarius", "Cap": "Capricorn", "Aqu": "Aquarius", "Pis": "Pisces"}
HOUSE_ATTRS = ["first_house", "second_house", "third_house", "fourth_house",
               "fifth_house", "sixth_house", "seventh_house", "eighth_house",
               "ninth_house", "tenth_house", "eleventh_house", "twelfth_house"]


def full_sign(abbr):
    return SIGN_FULL.get(abbr, abbr)


def get_planet_data(planet_obj) -> Dict[str, Any]:
    """Extract planet data in required format."""
    return {
        "lon": round(planet_obj.abs_pos, 2),
        "sign": full_sign(planet_obj.sign),
        "degree_in_sign": round(planet_obj.position, 2),
        "house": planet_obj.house,
        "retrograde": planet_obj.retrograde
    }


def calculate_natal_chart(date_str, time_str, timezone, lat, lon, name):
    """Calculate full natal chart."""
    try:
        dt = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
        subject = AstrologicalSubject(
            name=name, year=dt.year, month=dt.month, day=dt.day,
            hour=dt.hour, minute=dt.minute, city="", lat=lat, lng=lon, tz_str=timezone
        )

        # House cusps from named attributes
        cusps = [round(getattr(subject, h).abs_pos, 2) for h in HOUSE_ATTRS]

        # Planets
        planet_names = ["sun", "moon", "mercury", "venus", "mars",
                        "jupiter", "saturn", "uranus", "neptune", "pluto"]
        bodies = {}
        for pname in planet_names:
            obj = getattr(subject, pname)
            bodies[pname.capitalize()] = get_planet_data(obj)

        # Lunar node (v5 API)
        node = getattr(subject, "mean_north_lunar_node", None)
        if node is None:
            node = getattr(subject, "mean_node", None)
        if node:
            bodies["North Node"] = get_planet_data(node)

        aspects = calculate_aspects(subject)

        return {
            "meta": {"zodiac": "tropical", "house_system": subject.houses_system_name},
            "geo": {"lat": lat, "lon": lon},
            "houses": {
                "asc": round(subject.first_house.abs_pos, 2),
                "mc": round(subject.tenth_house.abs_pos, 2),
                "cusps": cusps,
            },
            "bodies": bodies,
            "aspects": aspects,
        }
    except Exception as e:
        return {"error": str(e), "fallback": True}


def main():
    parser = argparse.ArgumentParser(description="Calculate Western natal chart")
    parser.add_argument("--date", required=True, help="Birth date (YYYY-MM-DD)")
    parser.add_argument("--time", required=True, help="Birth time (HH:MM)")
    parser.add_argument("--tz", required=True, help="Timezone (e.g., 'Asia/Saigon')")
    parser.add_argument("--lat", required=True, type=float, help="Latitude")
    parser.add_argument("--lon", required=True, type=float, help="Longitude")
    parser.add_argument("--name", required=True, help="Person's name")

    args = parser.parse_args()

    result = calculate_natal_chart(
        args.date,
        args.time,
        args.tz,
        args.lat,
        args.lon,
        args.name
    )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/cast-i-ching-hexagram.py

```python
#!/usr/bin/env python3
"""
I Ching hexagram casting — random (3-coin method) or manual input.
Usage:
  Random: python cast-i-ching-hexagram.py --mode random
  Manual: python cast-i-ching-hexagram.py --mode manual --upper Kan --lower Kun --moving 2,1
"""
import argparse
import json
import secrets
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
HEXAGRAM_FILE = SCRIPT_DIR.parent / "references" / "i-ching-64-hexagrams.json"

# 8 trigrams: name -> binary (bottom to top: line1, line2, line3)
# Yang=1, Yin=0
TRIGRAMS = {
    "Qian": (1, 1, 1), "Dui": (1, 1, 0), "Li": (1, 0, 1), "Zhen": (1, 0, 0),
    "Xun": (0, 1, 1), "Kan": (0, 1, 0), "Gen": (0, 0, 1), "Kun": (0, 0, 0),
}
# Reverse: binary tuple -> trigram name
BINARY_TO_TRIGRAM = {v: k for k, v in TRIGRAMS.items()}


def load_hexagrams():
    """Load 64 hexagrams from JSON file."""
    with open(HEXAGRAM_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    # Index by (upper, lower) trigram pair
    by_pair = {}
    by_num = {}
    for h in data:
        by_pair[(h["upper"], h["lower"])] = h
        by_num[h["num"]] = h
    return by_pair, by_num


def coin_toss_line():
    """Three-coin method: toss 3 coins, return (value, is_moving).
    Heads=3, Tails=2. Sum: 6=old yin(moving), 7=young yang, 8=young yin, 9=old yang(moving).
    """
    total = sum(3 if secrets.randbelow(2) else 2 for _ in range(3))
    yang = total in (7, 9)  # yang line
    moving = total in (6, 9)  # changing line
    return int(yang), moving


def cast_random():
    """Cast 6 lines using 3-coin method. Returns (lines, moving_positions)."""
    lines = []
    moving = []
    for i in range(6):
        yang, is_moving = coin_toss_line()
        lines.append(yang)
        if is_moving:
            moving.append(i + 1)  # 1-indexed
    return lines, moving


def lines_to_trigrams(lines):
    """Convert 6 lines to (lower_trigram, upper_trigram) names."""
    lower = tuple(lines[0:3])
    upper = tuple(lines[3:6])
    lower_name = BINARY_TO_TRIGRAM.get(lower, "Unknown")
    upper_name = BINARY_TO_TRIGRAM.get(upper, "Unknown")
    return upper_name, lower_name


def apply_moving_lines(lines, moving_positions):
    """Flip moving lines to get transformed hexagram."""
    transformed = list(lines)
    for pos in moving_positions:
        idx = pos - 1  # convert to 0-indexed
        transformed[idx] = 1 - transformed[idx]
    return transformed


def build_spark(primary, transformed, moving_positions):
    """Generate SPARK summary: Status/Problem/Advantage/Action/Prospect."""
    return {
        "status": primary.get("keyword", ""),
        "problem": f"Moving lines at {moving_positions}" if moving_positions else "No moving lines — stable",
        "advantage": primary.get("meaning", ""),
        "action": f"Transition toward {transformed['keyword']}" if transformed else "Maintain current course",
        "prospect": transformed.get("meaning", primary.get("meaning", "")),
    }


def main():
    parser = argparse.ArgumentParser(description="I Ching hexagram casting")
    parser.add_argument("--mode", choices=["random", "manual"], default="random")
    parser.add_argument("--upper", help="Upper trigram name (manual mode)")
    parser.add_argument("--lower", help="Lower trigram name (manual mode)")
    parser.add_argument("--moving", help="Moving line positions, comma-separated (e.g., 2,1)")
    args = parser.parse_args()

    by_pair, by_num = load_hexagrams()

    if args.mode == "manual":
        if not args.upper or not args.lower:
            print(json.dumps({"error": "Manual mode requires --upper and --lower trigrams"}))
            sys.exit(1)
        upper, lower = args.upper, args.lower
        if upper not in TRIGRAMS or lower not in TRIGRAMS:
            print(json.dumps({"error": f"Unknown trigram. Valid: {list(TRIGRAMS.keys())}"}))
            sys.exit(1)
        # Build lines from trigrams
        lines = list(TRIGRAMS[lower]) + list(TRIGRAMS[upper])
        moving_positions = [int(x) for x in args.moving.split(",")] if args.moving else []
    else:
        lines, moving_positions = cast_random()
        upper, lower = lines_to_trigrams(lines)

    # Lookup primary hexagram
    primary = by_pair.get((upper, lower))
    if not primary:
        print(json.dumps({"error": f"Hexagram not found for {upper}/{lower}"}))
        sys.exit(1)

    # Calculate transformed hexagram
    transformed = None
    if moving_positions:
        t_lines = apply_moving_lines(lines, moving_positions)
        t_upper, t_lower = lines_to_trigrams(t_lines)
        transformed = by_pair.get((t_upper, t_lower))

    result = {
        "primary": {
            "number": primary["num"], "name": primary["name"],
            "viet": primary["viet"], "meaning": primary["meaning"],
            "upper_trigram": upper, "lower_trigram": lower,
            "keyword": primary["keyword"],
        },
        "moving_lines": moving_positions,
        "transformed": {
            "number": transformed["num"], "name": transformed["name"],
            "viet": transformed["viet"], "meaning": transformed["meaning"],
            "upper_trigram": transformed["upper"], "lower_trigram": transformed["lower"],
            "keyword": transformed["keyword"],
        } if transformed else None,
        "spark": build_spark(primary, transformed or primary, moving_positions),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/fetch-planetary-positions.py

```python
#!/usr/bin/env python3
"""
Fetch planetary positions from astronomyapi.com and output zodiac transit data.
Usage: python fetch-planetary-positions.py --lat 10.82 --lon 106.63
Env: ASTRONOMY_APP_ID, ASTRONOMY_APP_SECRET
"""

import argparse
import base64
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from urllib.request import urlopen, Request
from urllib.error import URLError

API_BASE = "https://api.astronomyapi.com/api/v2"
SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]
PLANETS = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]
ASPECTS = {"conjunction": 0, "sextile": 60, "square": 90, "trine": 120, "opposition": 180}
ASPECT_ORBS = {"conjunction": 8, "sextile": 6, "square": 7, "trine": 8, "opposition": 8}


def get_auth_header():
    """Build Basic Auth header from env vars."""
    app_id = os.environ.get("ASTRONOMY_APP_ID", "")
    app_secret = os.environ.get("ASTRONOMY_APP_SECRET", "")
    if not app_id or not app_secret:
        return None
    token = base64.b64encode(f"{app_id}:{app_secret}".encode()).decode()
    return f"Basic {token}"


def longitude_to_sign(lon_deg):
    """Convert ecliptic longitude to zodiac sign + degree."""
    sign_idx = int(lon_deg / 30) % 12
    degree_in_sign = round(lon_deg % 30, 1)
    return SIGNS[sign_idx], degree_in_sign


def fetch_positions(date_str, lat, lon, auth):
    """Fetch body positions for a given date."""
    url = (
        f"{API_BASE}/bodies/positions"
        f"?latitude={lat}&longitude={lon}&elevation=0"
        f"&from_date={date_str}&to_date={date_str}&time=12:00:00"
    )
    req = Request(url, headers={"Authorization": auth})
    try:
        with urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode())
    except (URLError, json.JSONDecodeError) as e:
        print(json.dumps({"error": str(e), "fallback": True}), file=sys.stderr)
        return None


def parse_planet_data(data):
    """Extract planet positions from API response. Returns dict of name -> ecliptic longitude."""
    positions = {}
    if not data or "data" not in data:
        return positions
    rows = data["data"].get("table", {}).get("rows", [])
    for row in rows:
        body_id = row.get("entry", {}).get("id", "").lower()
        if body_id not in PLANETS:
            continue
        cells = row.get("cells", [])
        if not cells:
            continue
        # Use first cell (single date query)
        cell = cells[0]
        # Try ecliptic longitude first, fall back to RA conversion
        ecl = cell.get("position", {}).get("ecliptic", {})
        lon = ecl.get("longitude", {})
        if isinstance(lon, dict):
            # Format: {"degrees": "315", "minutes": "23", "seconds": "45"}
            deg = float(lon.get("degrees", 0))
            mins = float(lon.get("minutes", 0))
            secs = float(lon.get("seconds", 0))
            positions[body_id] = deg + mins / 60 + secs / 3600
        elif isinstance(lon, (int, float)):
            positions[body_id] = float(lon)
        else:
            # Fallback: try equatorial RA and approximate (rough)
            eq = cell.get("position", {}).get("equatorial", {})
            ra_h = float(eq.get("rightAscension", {}).get("hours", 0))
            # Very rough RA->ecliptic: ecliptic_lon ~ RA_degrees (ignores obliquity)
            positions[body_id] = (ra_h * 15) % 360
    return positions


def detect_aspects(positions):
    """Detect major aspects between planet pairs."""
    aspects_found = []
    planet_names = list(positions.keys())
    for i in range(len(planet_names)):
        for j in range(i + 1, len(planet_names)):
            p1, p2 = planet_names[i], planet_names[j]
            diff = abs(positions[p1] - positions[p2])
            if diff > 180:
                diff = 360 - diff
            for aspect_name, angle in ASPECTS.items():
                orb = abs(diff - angle)
                if orb <= ASPECT_ORBS[aspect_name]:
                    aspects_found.append({
                        "planet1": p1.capitalize(), "planet2": p2.capitalize(),
                        "aspect": aspect_name, "orb": round(orb, 1),
                    })
    return aspects_found


def build_output(today_pos, yesterday_pos):
    """Build final JSON output with signs, retrograde, aspects."""
    planets = []
    for name in PLANETS:
        if name not in today_pos:
            continue
        lon = today_pos[name]
        sign, degree = longitude_to_sign(lon)
        retrograde = False
        if name in yesterday_pos and name not in ("sun", "moon"):
            delta = today_pos[name] - yesterday_pos[name]
            # Handle 360 wraparound
            if delta > 180:
                delta -= 360
            elif delta < -180:
                delta += 360
            retrograde = delta < 0
        planets.append({
            "name": name.capitalize(), "sign": sign,
            "degree": degree, "retrograde": retrograde,
        })

    # Moon phase approximation from elongation (Sun-Moon angle)
    moon_info = {}
    if "moon" in today_pos and "sun" in today_pos:
        elong = (today_pos["moon"] - today_pos["sun"]) % 360
        sign, degree = longitude_to_sign(today_pos["moon"])
        phase = _moon_phase_name(elong)
        moon_info = {"phase": phase, "illumination": round(abs(180 - elong) / 180, 2), "sign": sign}

    return {
        "date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "planets": planets,
        "moon": moon_info,
        "aspects": detect_aspects(today_pos),
    }


def _moon_phase_name(elong):
    """Approximate moon phase name from Sun-Moon elongation."""
    phases = ["New Moon", "Waxing Crescent", "First Quarter", "Waxing Gibbous",
              "Full Moon", "Waning Gibbous", "Last Quarter", "Waning Crescent"]
    return phases[int(elong / 45) % 8]


def main():
    parser = argparse.ArgumentParser(description="Fetch planetary positions for horoscope")
    parser.add_argument("--lat", type=float, default=0.0, help="Observer latitude")
    parser.add_argument("--lon", type=float, default=0.0, help="Observer longitude")
    args = parser.parse_args()

    auth = get_auth_header()
    if not auth:
        print(json.dumps({"error": "Missing ASTRONOMY_APP_ID or ASTRONOMY_APP_SECRET", "fallback": True}))
        sys.exit(1)

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    yesterday = (datetime.now(timezone.utc) - timedelta(days=1)).strftime("%Y-%m-%d")

    today_data = fetch_positions(today, args.lat, args.lon, auth)
    yesterday_data = fetch_positions(yesterday, args.lat, args.lon, auth)

    today_pos = parse_planet_data(today_data) if today_data else {}
    yesterday_pos = parse_planet_data(yesterday_data) if yesterday_data else {}

    if not today_pos:
        print(json.dumps({"error": "No planetary data retrieved", "fallback": True, "date": today}))
        sys.exit(1)

    result = build_output(today_pos, yesterday_pos)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

