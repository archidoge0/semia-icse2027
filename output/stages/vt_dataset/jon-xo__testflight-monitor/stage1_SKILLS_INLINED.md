---
name: testflight-seat-monitor
description: Monitor available TestFlight beta slots with smart app lookups and silent batch checking. Get alerted when slots open up.
metadata: {"clawdbot":{"emoji":"🎯","os":["darwin","linux"]}}
---

# TestFlight Seat Monitor

Monitor available TestFlight beta slots with smart app name lookups and silent batch checking. Get alerted only when seats open up.

## What It Does

- **Lookup TestFlight codes** → app names using community data
- **Check single URLs** for immediate status
- **Batch monitoring** with state tracking (silent by default)
- **Only alerts on changes** (full → available)
- **Configurable intervals** (30min - 3hr recommended)

## Why This Exists

TestFlight betas fill up fast. This skill:
- Monitors multiple betas in one job
- Stays silent unless something changes
- Uses human-readable app names (not cryptic codes)
- Tracks state across checks to detect transitions

## Installation

```bash
clawhub install testflight-monitor
```

Or clone from GitHub:
```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/jon-xo/testflight-monitor-skill.git testflight-monitor
cd testflight-monitor
```

## Initial Setup

⚠️ **Important:** `config/batch-config.json` is user-specific and NOT shipped with defaults.

### 1. Initialize your config (one time)

```bash
cp config/batch-config.example.json config/batch-config.json
```

### 2. Add your TestFlight URLs

```bash
./testflight-monitor.sh add https://testflight.apple.com/join/YOUR_CODE_HERE
./testflight-monitor.sh add https://testflight.apple.com/join/ANOTHER_CODE
./testflight-monitor.sh list
```

### 3. Verify it works

```bash
./testflight-monitor.sh batch
# Output: SILENT: No status changes detected. (or alert if available)
```

## Quick Start

```bash
# Every hour check
openclaw cron add \
  --name "TestFlight Monitor" \
  --every 60m \
  --target isolated \
  --message "Run TestFlight batch check: ~/.openclaw/workspace/skills/testflight-monitor/testflight-monitor.sh batch. If output contains 'SILENT', reply NO_REPLY. Otherwise announce the findings."
```

## Quick Start

### 4. Set up automated monitoring (cron - optional)

```bash
# Check every hour, silent unless slots open
openclaw cron add \
  --name "TestFlight Monitor" \
  --every 60m \
  --target isolated \
  --message "Run: ~/.openclaw/workspace/skills/testflight-monitor/testflight-monitor.sh batch. If output contains 'SILENT', reply NO_REPLY. Otherwise announce the findings."
```

## Commands

### Core Commands

**lookup** `<code>`  
Look up app name by TestFlight code
```bash
./testflight-monitor.sh lookup BnjD4BEf
# Output: OpenClaw iOS
```

**check** `<url>`  
Check single TestFlight URL for availability
```bash
./testflight-monitor.sh check https://testflight.apple.com/join/BnjD4BEf
# Output: Status: full | App: OpenClaw iOS
```

**batch**  
Check all configured URLs (silent unless status changed)
```bash
./testflight-monitor.sh batch
# Output: SILENT: No status changes detected.
# Or: 🎉 **OpenClaw iOS** beta now has open slots! https://...
```

### Configuration Commands

**list**  
Show all monitored URLs with app names
```bash
./testflight-monitor.sh list
```

**add** `<url>`  
Add URL to batch monitoring
```bash
./testflight-monitor.sh add https://testflight.apple.com/join/Sq8bYSnJ
```

**remove** `<url>`  
Remove URL from batch monitoring
```bash
./testflight-monitor.sh remove https://testflight.apple.com/join/Sq8bYSnJ
```

**config**  
Show batch configuration (JSON)
```bash
./testflight-monitor.sh config
```

**state**  
Show current state (last known status for each app)
```bash
./testflight-monitor.sh state
```

### Maintenance Commands

**update-lookup**  
Refresh lookup table from awesome-testflight-link
```bash
./testflight-monitor.sh update-lookup
# Run weekly to keep app names current
```

## Architecture

```
testflight-monitor/
├── testflight-monitor.sh       # Main CLI (entry point)
├── lib/                         # Modular components
│   ├── lookup.sh               # Code → app name resolver
│   ├── check-single.sh         # Single URL checker
│   └── check-batch.sh          # Batch checker (silent mode)
├── config/                      # Configuration & state
│   ├── testflight-codes.json  # Community lookup table (~859 apps)
│   ├── custom-codes.json      # User overrides (private betas)
│   ├── batch-config.json      # Monitoring configuration
│   └── batch-state.json       # State tracking
├── tools/                       # Utilities
│   └── update-lookup.sh       # Refresh lookup table
└── SKILL.md                     # This file
```

## Configuration Files

### batch-config.json

**User-specific monitoring list.** Not shipped with defaults; created during initial setup.

Example structure:
```json
{
  "links": [
    "https://testflight.apple.com/join/YOUR_CODE_1",
    "https://testflight.apple.com/join/YOUR_CODE_2"
  ],
  "interval_minutes": 60
}
```

**Manage via CLI:**
```bash
./testflight-monitor.sh add <url>
./testflight-monitor.sh remove <url>
./testflight-monitor.sh list
```

**Or edit directly** (`config/batch-config.json`)

### custom-codes.json

Add private betas not in the community list:
```json
{
  "BnjD4BEf": "OpenClaw iOS",
  "YOUR_CODE": "Your App Name"
}
```

## Silent by Default

The batch checker only outputs when status changes:
- **full → available:** 🎉 Alert!
- **full → full:** Silent
- **available → full:** Silent (you already got in, or missed it)

This prevents notification spam while keeping you informed.

## Data Sources

**Lookup table:** [awesome-testflight-link](https://github.com/pluwen/awesome-testflight-link)  
- Community-maintained list of 800+ public TestFlight betas
- Updated via `update-lookup` command
- Recommended: refresh weekly

**Custom codes:** User-defined in `config/custom-codes.json`  
- For private betas not in the community list
- Higher priority than community list

## Dependencies

- `curl` - Fetch TestFlight pages
- `jq` - JSON processing
- `bash` - Shell scripting (macOS/Linux)

## Examples

### Monitor OpenClaw iOS Beta

```bash
cd ~/.openclaw/workspace/skills/testflight-monitor
./testflight-monitor.sh add https://testflight.apple.com/join/BnjD4BEf
./testflight-monitor.sh batch
```

### Check Multiple Apps

```bash
./testflight-monitor.sh add https://testflight.apple.com/join/Sq8bYSnJ  # Duolingo
./testflight-monitor.sh add https://testflight.apple.com/join/b9jMyOWt  # Reddit
./testflight-monitor.sh list
```

### Manual Status Check

```bash
./testflight-monitor.sh check https://testflight.apple.com/join/BnjD4BEf
```

## Contributing

**GitHub:** https://github.com/jon-xo/testflight-monitor-skill  
**Issues:** Report bugs or request features  
**Pull Requests:** Improvements welcome

## License

MIT License - see LICENSE file

## Credits

- Built for [OpenClaw](https://openclaw.ai)
- Lookup data from [awesome-testflight-link](https://github.com/pluwen/awesome-testflight-link)
- Inspired by the need to catch beta slots without notification spam

## Version History

**1.0.0** (2026-02-11)
- Initial release
- Unified architecture (lookup + single + batch in one skill)
- Silent-by-default batch monitoring
- CLI-based configuration
- Community lookup table integration

## [Additional Markdown]

### README.md

# TestFlight Seat Monitor

> Monitor available TestFlight beta slots with smart lookups and silent batch checking. Get alerted only when slots actually open up.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-blue)](https://clawhub.com)

## Features

- 🔍 **Smart Lookups** - Maps cryptic TestFlight codes → readable app names
- 🔕 **Silent by Default** - Only alerts when slots actually open (no spam)
- 📦 **Batch Monitoring** - Check multiple apps in one run
- 📊 **State Tracking** - Detects status changes (full → available)
- ⚙️ **Configurable** - CLI-based config, customizable intervals
- 🎯 **Community Data** - Uses 800+ app names from awesome-testflight-link

## Quick Start

### Install via ClawHub

```bash
clawhub install testflight-monitor
```

### Or Clone from GitHub

```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/jon-xo/testflight-monitor-skill.git testflight-monitor
```

### Add URLs to Monitor

```bash
cd testflight-monitor
./testflight-monitor.sh add https://testflight.apple.com/join/BnjD4BEf
./testflight-monitor.sh list
```

### Set Up Automated Monitoring

```bash
openclaw cron add \
  --name "TestFlight Monitor" \
  --every 60m \
  --target isolated \
  --message "Run: ~/.openclaw/workspace/skills/testflight-monitor/testflight-monitor.sh batch. If output contains 'SILENT', reply NO_REPLY. Otherwise announce the findings."
```

## Usage

```bash
# Look up an app name
./testflight-monitor.sh lookup BnjD4BEf
# → OpenClaw iOS

# Check a single URL
./testflight-monitor.sh check https://testflight.apple.com/join/BnjD4BEf
# → Status: full | App: OpenClaw iOS

# Run batch check
./testflight-monitor.sh batch
# → SILENT: No status changes detected.
# OR
# → 🎉 **OpenClaw iOS** beta now has open slots! https://...

# List monitored apps
./testflight-monitor.sh list

# Add/remove URLs
./testflight-monitor.sh add <url>
./testflight-monitor.sh remove <url>
```

## How It Works

1. **Fetch** TestFlight page via curl
2. **Parse** HTML for availability indicators
3. **Track** status in `config/batch-state.json`
4. **Alert** only on transitions (full → available)
5. **Lookup** app names from community data

## Why This Exists

TestFlight betas fill up **fast**. You need:
- ✅ Automated monitoring (not manual checking)
- ✅ Smart notifications (only when slots open)
- ✅ Readable app names (not `BnjD4BEf`)
- ✅ Batch efficiency (one job for many apps)

This skill does all that.

## Architecture

```
testflight-monitor/
├── testflight-monitor.sh       # Main CLI
├── lib/                         # Modular components
│   ├── lookup.sh               # Code → name resolver
│   ├── check-single.sh         # Single URL checker
│   └── check-batch.sh          # Batch checker
├── config/                      # Config & state
│   ├── testflight-codes.json  # Community lookup (~859 apps)
│   ├── custom-codes.json      # User overrides
│   ├── batch-config.json      # Monitoring config
│   └── batch-state.json       # State tracking
└── tools/
    └── update-lookup.sh       # Refresh lookup table
```

## Configuration

### Add Private Beta

Edit `config/custom-codes.json`:
```json
{
  "YOUR_CODE": "Your App Name"
}
```

### Change Check Interval

Edit `config/batch-config.json`:
```json
{
  "links": [...],
  "interval_minutes": 30
}
```

Valid: 30-180 minutes

## Data Sources

- **Lookup table:** [awesome-testflight-link](https://github.com/pluwen/awesome-testflight-link) (800+ apps)
- **Custom codes:** User-defined in `config/custom-codes.json`

## Requirements

- **OpenClaw** (agent runtime)
- `curl` (fetch pages)
- `jq` (JSON processing)
- `bash` (macOS/Linux)

## Contributing

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License - see [LICENSE](LICENSE) file

## Credits

- Built for [OpenClaw](https://openclaw.ai)
- Lookup data from [awesome-testflight-link](https://github.com/pluwen/awesome-testflight-link)
- Inspired by the universal struggle to catch beta slots

## Links

- **ClawHub:** https://clawhub.com/jon-xo/testflight-monitor
- **OpenClaw Docs:** https://docs.openclaw.ai
- **Report Issues:** https://github.com/jon-xo/testflight-monitor-skill/issues

---

Made with ❤️ for the OpenClaw community


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jon-xo",
  "slug": "testflight-monitor",
  "displayName": "TestFlight Seat Monitor",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771414633653,
    "commit": "https://github.com/openclaw/skills/commit/3d15a9ac8680c8e0d8af6f2cf7498669c85b92e9"
  },
  "history": []
}
```

### config/batch-config.example.json

```json
{
  "links": [
    "https://testflight.apple.com/join/EXAMPLE1",
    "https://testflight.apple.com/join/EXAMPLE2"
  ],
  "interval_minutes": 60,
  "comment": "interval_minutes: 30-180 (30min to 3hr). Copy this file to batch-config.json and add your own TestFlight URLs."
}
```

### config/batch-config.json

```json
{
  "links": [
    "https://testflight.apple.com/join/b9jMyOWt"
  ],
  "interval_minutes": 60,
  "comment": "Example: Reddit beta (b9jMyOWt). Add your own URLs with: ./testflight-monitor.sh add <url>"
}
```

### config/testflight-codes.json

```json
{
  "fZRiD1zt": "AdGuard VPN",
  "wRiLlWPE": "Airmail - Your Mail With You",
  "4hBEKHHg": "AmazFaces",
  "xwvLPc6o": "AnyList",
  "3WThmhQu": "ArcBreaker: Ringfall Arena",
  "IM4jE5XY": "BeReal",
  "Hxex2M6J": "Binge: Movies and Shows",
  "XvAUCdaW": "Blanc Note",
  "t1xT7SXk": "Bonvo.Ski - 3D Ski &amp; Snowboard",
  "Trcbh1o3": "Brave",
  "DOpMcusn": "Buffer: Social Media Manager",
  "fAcjDDUu": "Calendery - 极简农历天气日历",
  "An0RiOFF": "Cash App",
  "RD9jGH9S": "Cell to Singularity",
  "3DtJwCzt": "CFlareDNS - Cloudflare DNS",
  "ky5bRwMY": "Chanyan",
  "TL68k0Sp": "CharMap",
  "E7AnyPlA": "Cheatsheet",
  "eUpweBZV": "CodeAgents Mobile",
  "TEnBWi68": "Collabora Office",
  "xxEw2j1X": "ColorSlurp",
  "4vmNqTE8": "Dash Calc",
  "NXLBigzY": "Day One Journal",
  "FvufwHrV": "Debit & Credit",
  "e7mCOEeg": "Deezer",
  "EOPEVoDA": "Documents by Readdle",
  "81Geh1jh": "Downcast",
  "k4JX7jYx": "Drippi: Liquid Timer",
  "lCeTuDKM": "Element Messenger",
  "uZbeZCOi": "Element X - Secure Chat & Call",
  "mX1G5TQi": "Ellie - Daily Planner",
  "t6xnU9H3": "Erasee: Background Remover",
  "sOCDYE65": "Everlog",
  "b6GatWTY": "Fedicat",
  "03ER1aUo": "Feedly",
  "ixRrWfQL": "feeeed",
  "fV4oQYJD": "Film Logbook beta",
  "ywiozhph": "Filmlog",
  "qtUnSjJp": "Firewalla",
  "zEAwGlrV": "FotMob Live Soccer Scores",
  "SGGCxyRp": "FRITZ!App Fon",
  "kzVJhIg1": "FRITZ!App Smart Home",
  "bZIZeB4N": "Fugl",
  "tJu81Sch": "Gaming for Peace-GAP",
  "NLskzwi5": "GitHub",
  "T96F9wYq": "Go Map!!",
  "gRhGuXzI": "Graphite: Photo to Sketch App beta",
  "6CcTotfX": "GroupMe",
  "rFLkfNSu": "Hadge",
  "g5FcLFJQ": "Health Export",
  "1AlPbnLZ": "Home Assistant",
  "Y9yo0X5t": "IMDb: Movies & TV Shows",
  "JrqR9vkv": "Intuit Credit Karma",
  "eD9uChwY": "IT之家",
  "2lm7vHBS": "Jira Cloud by Atlassian",
  "thdxEjTZ": "JSTV",
  "gPYINGCJ": "Keka",
  "VQkpfqDN": "Kodi Remote beta",
  "syX6IOJF": "Life360: Find Friends & Family beta",
  "TYoQEz4T": "LIFX",
  "ebSjPU84": "Mastodon",
  "ONuHkBRv": "Maxthon Cloud Web Browser",
  "bqo4smK7": "Me@Walmart",
  "Coqmmppd": "Microsoft Authenticator",
  "YAKT5ew9": "Microsoft Bing Search",
  "HSWkbCxV": "Microsoft Whiteboard",
  "79Azm1hZ": "Mindustry",
  "sBDlEXYr": "Minecraft: Education Edition beta",
  "IuJCuaVk": "Mini Forge: Paint Rack",
  "TgcHSGwb": "MiniBili",
  "lLLlgHpB": "Monal - XMPP Chat",
  "2NZLBFyb": "Monzo Bank - Mobile Banking",
  "c6NtF2xP": "Moon FM - The Podcasts App",
  "yApyT263": "Moshi: SSH &amp; MOSH Terminal",
  "jR1MsqSt": "MuseoTrack",
  "U0v1rBE5": "MyFRITZ!App",
  "ldBwapIg": "NS Travel Planner",
  "n65TDvGb": "ntv Nachrichten",
  "v3SGNpM5": "Nubank",
  "nj2tUB4s": "OneWeekFocus - 时间记录与节奏可视化",
  "t3k1AVL3": "Opera GX",
  "ASrCFVHB": "Opera Touch web browser",
  "kbVm551z": "Orange Intelligence",
  "NPhd6XTF": "Oura",
  "raZGq35o": "Pablo - AI Voice Chat",
  "fMeg6C4A": "Parcel - Delivery Tracking",
  "qCCdSLT1": "PCalc",
  "6IMUtZ8n": "PDF Viewer Pro by PSPDFKit",
  "NkF46PRd": "Potatso",
  "ctQoX4vC": "Property Finder",
  "GiTMzX3I": "Proton Pass",
  "3yl2MSbw": "Proton VPN: Fast & Secure",
  "vkwfdWM0": "Pushover Notifications",
  "myFEz6DW": "PushUp Workout Daily at Home",
  "GPJZwnh9": "Qobuz",
  "mwhcPqxJ": "Quizlet",
  "OZ1B4sTS": "RainViewer: Live Weather Radar",
  "NSeQo22d": "Readwise Reader beta",
  "oqrinjQB": "Revolut - Radically Better",
  "yQNmMRwB": "Ride Wait Times",
  "3gcYeoMr": "RocketChat",
  "loHFrEV1": "Ruuvi Station",
  "PxpSW79P": "Shadow PC beta",
  "1SsBDNCj": "SHARE NOW (car2go & DriveNow)",
  "8FHtd1Jq": "Signal - Private Messenger",
  "SKef9a7B": "Skeypr App",
  "QE3kgqJ2": "Slack",
  "tCeANbZi": "Sleep Cycle - Sleep Tracker beta",
  "8RcEFqFF": "Sleep Cycle alarm clock",
  "a0zXMXbA": "Smart Post: Schedule Media",
  "O2wj7i0x": "Spark Mail - Email by Readdle",
  "SHDm9HrJ": "Spectra - System Monitor",
  "T1JruCw4": "SpotiCar",
  "5hmQk6ba": "Star Wander - AR Night Sky Map",
  "Ecz0xXvf": "StarPlayrX",
  "64yNbkhM": "Studious: Focus Timer",
  "MnuClabg": "Termius – SSH client",
  "gfiSREAr": "The New York Times",
  "ER3hRBSz": "Thunderbird: Free Your Inbox",
  "ACkjB1Xh": "Time for Coffee!",
  "2xC6J4zN": "TP-Link Deco",
  "UDzzeGjK": "TravelTracker Beta",
  "cRWMcQsr": "Trello — Organize anything!",
  "2dTbntXZ": "Tuttii Beta",
  "8vRKFAiY": "Twitch Beta",
  "r7ehG0dQ": "Ulysses",
  "YKH3kGpt": "Unicode Keyboard",
  "Pkd9a658": "UniFi",
  "mFlnyMv3": "UTM Remote Virtual Machines",
  "fJBKUFNX": "VeSync",
  "ZdC5U0fR": "VFeed",
  "q6gm0qgr": "VLC media player",
  "2LslNUOW": "Weibo intl. beta",
  "Z0AU0KXC": "Wikipedia",
  "vkLIflUJ": "Windows App Mobile",
  "oKib5JOq": "Windscribe VPN",
  "AkJQt8Pw": "WordPress",
  "5zhB7sRP": "YACReader",
  "6Ya9E8jU": "Zombies Endless",
  "YYfh75TS": "书墨",
  "grxohdR3": "事线 - 串事成线",
  "RDuRYxRE": "优酷视频HD",
  "u07lq6bj": "喜马拉雅FM",
  "d6MQLpKY": "希沃白板",
  "lSZdpEPH": "搜狗输入法",
  "vWQPDFQU": "滴答清单 TickTick",
  "tZIfgySI": "百度输入法",
  "sIj5iOoj": "网易爆米花",
  "ZkSx6V4m": "西瓜视频",
  "mAE3jS7i": "豆包",
  "YthnpWFf": "豆包",
  "w5En3SPV": "豆瓣",
  "Bh2Bo9ab": "豆瓣阅读",
  "TX6YlL2B": "迅雷浏览器",
  "XWYSZMaS": "酷我音乐",
  "ckShCX1T": "酷我音乐-好音质用酷我",
  "IOgbaxds": "酷狗概念版",
  "DdscKm1S": "酷狗概念版",
  "6cnKUyZ8": "酷狗音乐",
  "gFZnVU2t": "钱迹记账-无广告自动记账软件 &amp; 预算 &amp; 资产管理",
  "JfpY3pHe": "闲鱼",
  "rEzEtRf2": "香肠派对(先行服)",
  "KjmVWFnT": "1Blocker",
  "fzDLkIVK": "1Password - Password Manager beta",
  "PMfu4nmW": "AdGuard  — adblock&privacy beta",
  "TFhYeUyJ": "AliExpress - Shopping App beta",
  "4Jc5hX2s": "all 4 hue (for Philips Hue)",
  "H82FVVt6": "CardioBot - Heart Rate Monitor",
  "CLwjLxWl": "Damus",
  "gdE4pRzI": "Discord",
  "LBZaRq4I": "Dropbox",
  "Sq8bYSnJ": "Duolingo",
  "AzU6kAzX": "Egern beta",
  "ew2SUX7n": "Eimi: Daily Cards",
  "C1a3MRG4": "Facebook",
  "njVWbUm0": "Facebook Messenger",
  "y4etT8Ht": "Finance Bay",
  "JdsubPZs": "Firefox Beta",
  "vbfCKamq": "FRITZ!App WLAN",
  "LPQmtkUs": "Google Chrome",
  "eO265vw7": "Grindr - Gay Dating & Chat",
  "dsNjHxjb": "Hiddify Proxy &amp; VPN",
  "97i7KM8O": "iSH Shell",
  "pyzrz0oT": "Just Timers",
  "clHxFnLa": "Lock Launcher beta",
  "4x1P5Tnx": "MEGA",
  "JkU2rh21": "Microsoft Edge",
  "3lIiz1eZ": "Microsoft Excel",
  "KNyadcIZ": "Microsoft Loop beta",
  "eHAKJBtM": "Microsoft Office",
  "LtgPLzrQ": "Microsoft OneDrive",
  "uDgoqfGS": "Microsoft OneNote",
  "QkU4VS1s": "Microsoft Outlook",
  "a9Ef0N3g": "Microsoft PowerPoint",
  "yhIhAvjp": "Microsoft SwiftKey Keyboard",
  "hw76phYi": "Microsoft Word",
  "qC1ZnReJ": "Minecraft Preview",
  "lsd9mugy": "Mixing Station",
  "yYjKTTlT": "MLBB Beta",
  "jOahtut6": "MSN (Start)",
  "uaazZoIc": "Music Harbor",
  "iHcEgAaT": "Norton",
  "YSo8aVCS": "Notion",
  "iPWLRpZu": "Onion Browser",
  "90DvGBOE": "Onion Browser",
  "37azzGPG": "Overcast beta",
  "aaSgUXmq": "Pedal - Your cycling companion",
  "ffIBkq35": "Pinterest beta",
  "MY6JTzix": "Plex",
  "RKN8upW7": "ProgTV",
  "R5FNGUl3": "QQ beta",
  "VCIvwk2g": "Quantumult X",
  "kBS5mVao": "Reading List - Book Tracker",
  "b9jMyOWt": "Reddit",
  "p7hGbZUR": "Snapchat",
  "1SyedSId": "Spotify - Music and Podcasts",
  "7lt2tesn": "Spotify: Music and Podcasts",
  "8BOPXsGz": "Steam iOS beta",
  "u6iogfd0": "Telegram Messenger",
  "eP0BTwVi": "Television Time",
  "pLmKZJKw": "TikTok",
  "MnsYnB0s": "TikTok -Global Video Community",
  "l72L1OK3": "waipu.tv",
  "oscYikr0": "WhatsApp Business",
  "dfUeaFHS": "Xbox",
  "8oUnDzMQ": "Xbox Family Settings beta",
  "9KR0Xx7E": "和风天气 - 可视化天气 beta",
  "K4pM1kHu": "哔哩哔哩",
  "wA5dBeFr": "喵滴-强大Markdown编辑器、笔记本、日记、待办",
  "5MWjLpYl": "微信读书",
  "iSTXkF4K": "微信输入法",
  "mOxZm1dD": "我的世界-网易",
  "ZILJgZhU": "抖音",
  "Hm0miNz8": "抖音",
  "dTUO1uyt": "番茄小说",
  "GgBqXAqm": "百度贴吧",
  "TX83Mn7J": "知乎",
  "Rfr1mzqS": "红果短剧",
  "9JaSzwSN": "腾讯视频HD",
  "wUz8czx3": "豆包输入法",
  "C9b7GypS": "高德地图",
  "QKqitFwc": "1.1.1.1: Faster Internet",
  "Sl7m9yyz": "1.1.1.1: Faster Internet beta",
  "flDiG5AU": "1Password - Password Manager",
  "oYw0jTD6": "1TouchAssist",
  "McBV96Wi": "2Do - Todo List, Tasks & Notes",
  "S2q4mD2b": "9GAG: Best LOL Pics & GIFs",
  "3aArQFMQ": "A.BIG.T IV",
  "cbUVu5XI": "A2IPNS",
  "XqF1FkBg": "AdGuard",
  "NXxMcB4Y": "Aerivo",
  "fKa07bUP": "Aethyn Physics",
  "iOtnNjbL": "Affinity Designer Beta",
  "upWelHF7": "Affinity Photo Beta",
  "wL0ZRXln": "Airchat for AirPods",
  "E7U0UsBs": "AirPlay 便捷切换工具",
  "cGjLJ4UV": "Airport: Discover TestFlights",
  "FsXXat52": "Allegory",
  "9orkRXOg": "Almost Impossible! 2",
  "UuNbE9lN": "Amazon Flex",
  "RorSFmpx": "Andrana Project",
  "i37NXl07": "Angelia",
  "LzjySbQx": "Anubis - API Debug & Inspect",
  "8uVQrfHu": "AppRaven 2.0",
  "V6vpApGX": "Area51: A Client for Reddit",
  "2J53lBua": "Art Wallpapers Daily",
  "Npva2kOl": "Artstudio Pro: Draw Paint Edit",
  "7KV7rZ88": "AsK LaVOISiEr",
  "wLLhCLRz": "Attrct-The Story Dating App",
  "5tEPyIU2": "Axie infinity",
  "QXCgM6bu": "Balance Ethereum Wallet",
  "h4FdKDMN": "BalloonPopp-AR",
  "F7OpC9rE": "Banana Racer",
  "zzuhcMKX": "BarWave Test",
  "Q7KRct77": "battle fruit",
  "2ZowJ3D3": "Beatwave",
  "kONQhQtO": "Bello: Safety app for cyclists",
  "ICUaKS17": "BeSafe",
  "avYAAwEt": "BestOf-Private Travelogue",
  "w8t2guSQ": "Beyond Meditation",
  "wR1gUJES": "Bika CG",
  "Xl4dYFb8": "Binfinder",
  "B4geEYHD": "Binfinder: Find litter bins",
  "vhS1cy14": "Birdie",
  "yTLqj9Xn": "Bitbip",
  "S4OQEYYQ": "Bitwarden Beta",
  "595lFH7U": "Bitwarden Password Manager",
  "XwVRKYO2": "BlackBerry Messenger (BBM)",
  "qKO8XM0a": "BLKJCK",
  "sEhTauWo": "Blox Defense",
  "8KtgcwC6": "BlueWallet-Bitcoin wallet",
  "I15FOWfa": "Bonga KE",
  "Wq7G1vFL": "Booklover",
  "YtYvxaKN": "Brass",
  "9mqMgFjT": "Breveto",
  "WEwS789J": "Budget-Your Money",
  "U4GabrwT": "Build Me This: Parts to Profit",
  "tQxoMlir": "BULVRD",
  "En0eJsFg": "Calculator Q",
  "tC44BniC": "Calendars 5 by Readdle",
  "xsWM17VW": "Capsule-Podcast Player",
  "iuqvxbc1": "Cards-Business Card Scanner",
  "rhsofJcx": "CARROT Fit",
  "lignIX4A": "Catch Benefits",
  "rGDBZ3hs": "Cats & Dogs",
  "b3anlTqH": "Cats In Space! Galactic Mice",
  "6KLsLMFG": "Champion of the Fields",
  "CO4pDu2I": "ChargeDesk",
  "0pHRZcVD": "ChastiKey",
  "LynavX3T": "ChatSpot Chat",
  "K120Muoy": "Chirp for",
  "J5QPqXKO": "Choc",
  "7gH8i3pN": "CHUNE",
  "wcY5wC6H": "Cinema Time",
  "0Ip6r1tw": "Classic Euchre",
  "qQJqMDfX": "Clear 2 (Preview) beta",
  "rG93mFo8": "Clipchamp Dev",
  "CUClR0rD": "Close Cross",
  "LiFkmauz": "Cloud Baby Monitor",
  "WNoEZnby": "Coinsafe Testnet Beta",
  "jltUDv6i": "Coinstack App",
  "GolUdK05": "ColdCrypto",
  "7JecM2hD": "Color Capture",
  "uWKe9m1h": "Color Defense",
  "AShWXMYH": "Comet",
  "2RQUId5L": "Companies – Search and Create",
  "BP8yM5kF": "Confluence by Atlassian",
  "W8RcBWhh": "Controller for HomeKit",
  "PljUX6Cv": "Cordia",
  "4IHpEYnz": "Cortana",
  "3aUpFGCc": "Count In Days",
  "deIWaole": "Count It Off-Setlist Metronome",
  "PNtubmae": "Countdown",
  "SLukAeyA": "Countdown Collection",
  "bKTfTrvV": "Cover Screenshot",
  "Lz7WXfXS": "Craft Docs",
  "dU2r1pkq": "Cs Music Player",
  "uOLgKHRN": "Custom Contacts 2",
  "jbtHPQBm": "Cypher-secret word game",
  "Q37kksaC": "DailyTown",
  "q7EMTnCR": "DAMA",
  "vBUJMAu4": "Dapp Pocket",
  "kpKtyijY": "Dark Noise",
  "oyTaqKjv": "Dark Odds",
  "mzR3XvHe": "Darkroom – Photo Editor",
  "m70iDDkZ": "Depther-Filters and Bokeh",
  "19gnJJSh": "Desk Clock (World Clock)",
  "XocX8UGc": "detektor.fm",
  "hmgmpkX1": "Deuce - Tennis Scorekeeper",
  "7Wq8VRLQ": "DEV Community",
  "qYu3ptEV": "DevSwitch",
  "p7fUhVk3": "Dig Girl",
  "OOrSaq4J": "Dog Scanner",
  "gYn8g7oj": "Drift Music",
  "70uu42Cu": "Droplets",
  "CdEXgjst": "DropZap World",
  "CxAwe5r2": "DS video",
  "OBG12W8K": "Dust-Beta",
  "4MJtN4FB": "dystopia for reddit",
  "SmfNOeJ2": "Eastwatch",
  "3ZTdq2Kv": "Emoji Stickers Pack",
  "TExm457d": "EncryptoTel.SIP",
  "hIec0gli": "Enpass Password Manager",
  "4O9GPjMk": "Eternal Love M",
  "NRswe1IZ": "F1ATV",
  "UqEC1ibq": "Facebook Light",
  "GFoIW08E": "faced.io",
  "NLrhkf2U": "FanFiction.Net",
  "haPQdDs9": "Fast Camera",
  "xsSlT2sX": "FE File Explorer Pro",
  "ynrJI46U": "Feedbin",
  "ceqvetXz": "Feedelio",
  "DcxRQdP9": "Feedly Lab",
  "YBFNq1bw": "Feeds - All the Web, One Feed",
  "poQA1Iml": "Fenix for",
  "xPGpKq8Z": "Feud",
  "xt9cIUk1": "Fight Back to the 80's Match 3",
  "dH8lkFZi": "Firefox Focus",
  "YSaEbc8C": "FlexicX",
  "2g7cQfvC": "Fleх beta",
  "ruyYHU5E": "Flipabit",
  "9ZixcXRI": "FLOCK INC.",
  "Ioh7cC6o": "flomo浮墨",
  "R7lKtZdJ": "Flow Work",
  "flHFdltG": "FlowNote - powerful note-taking app",
  "h1eKzSHI": "Fly THIS!",
  "JaRYx1fE": "FM Radio x Radddio App",
  "ZfyeFB1S": "fmoji",
  "gBcR6FXj": "Focus Buddy",
  "RkiJ5aNH": "Focus Today",
  "Z9E1CC6t": "Football Live Mobile",
  "e8svukxw": "Forecastic",
  "OMICWT0H": "Foreignrap",
  "E5l94av3": "Foxieee",
  "q9vICEOv": "Freebox",
  "Zl2czQO2": "FRITZ!App TV",
  "HktpUEoB": "FullPlayer",
  "WdjtLFsf": "GAMEE - Play with your friends",
  "fdJQnYQ2": "Garadget 2",
  "miOgmpZa": "GawkBox",
  "DY9eVh5z": "Gboard – Google Keyboard",
  "6pXqBFre": "GE Tracker-OSRS Flipping",
  "mmJ9mS6M": "GIFwrapped",
  "QIVXLkkn": "GitHawk for GitHub",
  "qfPzqQM0": "GitHub HyperList",
  "TR0BJdqU": "Gizer",
  "hTa12wLY": "Gospel Living",
  "xajXBrHT": "Grape for GitHub",
  "NQYMABMU": "GreenLit Audiobook Player",
  "PyXo0ZW7": "Grid: Create Pointillist Art",
  "v29eXz9t": "Grocery-Smart Grocery List",
  "5k0dF9zs": "GROM - Get Rid of Minions",
  "h3xyVeII": "Grow",
  "Apcb3YLW": "Guide Meditation",
  "sNzdmo2n": "Habitify: Habit Tracker & Goal beta",
  "VUPzZpkc": "Hanami",
  "JUOB0hwr": "HandCash (BETA)",
  "KxmTfa2j": "HappySteps",
  "F2vK7xo4": "Harbour - Docker manager beta",
  "NFZKSNEf": "Hashnode: Dev Community beta",
  "X28MEDeC": "Hashtag: Tags For Instagram",
  "svD0JS3Z": "HealthFace",
  "3KXnoB7K": "HealthView",
  "pkrdVu0n": "Herald: Latest News",
  "xjc2fPds": "Heroic Mayhem",
  "YqMTA9lr": "Hexer – Hex File Viewer",
  "ixTrfIgF": "HexT",
  "igNR5W26": "HeyShare: Send files to anyone",
  "Abrd4mE4": "Highlights - Export PDF Notes",
  "DHWvp32z": "Hints",
  "By8fKrxM": "Hipstamatic X Analog Camera",
  "pv5dbYgF": "Hire by Google",
  "cF8AmszV": "Hock",
  "UslXTcn2": "Holo Ball",
  "XCUga7ko": "Home Assistant Companion",
  "FJBAvb3C": "HomeBot for Shortcuts",
  "VPPkrWxh": "Homely",
  "bKAEdVG3": "Hotspot VPN Tor Browser Proxy",
  "fyoNbvVR": "Howdoo",
  "0D8fsnCt": "hoxel",
  "zqM3XLXZ": "HPCalc",
  "4Qt2lIm5": "HTTP Catcher",
  "k4alzQk3": "HungryEx: Middleware for grocery delivery",
  "K57owAmM": "i2Ray-V2Ray Proxy Manager",
  "hnyqQHH0": "iCertifi",
  "lNC9vsQM": "Icon Simulator beta",
  "SGPJ8FJK": "Idle Space: Cargo Empire",
  "Lgmzxy7Y": "IFTTT",
  "IKvyp2JU": "ImgPlay-GIF Maker",
  "Qd42y5Pw": "Imgur - Meme & GIF Maker",
  "UfFvXd50": "Impulse-Rhythm Metronome",
  "In6e3GcJ": "infltr - Infinite Filters",
  "8N5C8UrM": "Inspect Browser",
  "72eyUWVE": "Instagram",
  "tmKoQL3t": "iRime输入法-小鹤双拼五笔郑码输入法 beta",
  "C57z8lm0": "Jetsam",
  "6JbjYbSY": "Jira Server by Atlassian",
  "Lw2oQr4I": "Jobamax",
  "Z1TMhVJT": "Jrni",
  "fHI8igli": "JSBox - Learn to Code",
  "Tiz07eKj": "Juno Rocks",
  "pietJpfN": "Jyotish Computer",
  "61zjD0e6": "K Music Player 3 Ultimate",
  "B614PCKN": "kakeibo",
  "lpnVgcmV": "KARMA: Social Network For Good",
  "yst7K78b": "Kaspersky Security Cloud",
  "cw8X7LeO": "Katunizer",
  "vxCluwBF": "KDE Connect",
  "VnGZhjsZ": "Ketro",
  "Uy465Q3m": "KeyCalc - Retro Calculator",
  "zboNKVYO": "KidText.me",
  "IdFRwmNy": "Kitsunebi - Proxy Utility",
  "1qnxMTjA": "Krdz",
  "2rYDVMbb": "Krystal Kart AR",
  "wlZmOo9t": "KyPass 4 密码管理",
  "DpujKg3U": "Launch Center Pro",
  "mnjOJPgH": "Launchify: Lock Screen Widgets beta",
  "Fo7UwpZy": "Learn Lite: US State Capitals",
  "1BMKN5ai": "LeCoinDuProf",
  "bExxpaX1": "Lenna - Video Library Player",
  "k9bRluZc": "Letter Letter",
  "jdn0uHJk": "Libertypool",
  "OCwgLvSH": "Lisit",
  "XPvCW9JH": "Listen 籁声",
  "U5GSqwEP": "LittleBeat",
  "qKnsQiRL": "Live Traffic Map and Weather",
  "0V62RIGt": "Local Japan",
  "uyGm1uJr": "Lock Screen Contact Widgets beta",
  "0trOIdJj": "Locus",
  "KRf4e4A8": "Loiter",
  "23LA2tmX": "Loon",
  "bCLmQKfQ": "Love2D Game Maker",
  "InHLjuQA": "Lucky Horoscope",
  "66c1wW8y": "Mammoth: for Mastodon",
  "FWOdp61T": "Map Pilot for DJI",
  "pglWN65b": "MasjidPal",
  "7Ar9dmp4": "Matso",
  "37BftFj2": "Maze Machine",
  "QvKyRJ8x": "Meditation Timer Zenzitizer",
  "Qusn9Bkt": "MFC Deck",
  "PIojYHhU": "Microcosm – AR Voxel Drawing",
  "AYVtbvfc": "Microsoft Defender: Security",
  "KsuaylTZ": "Microsoft Designer beta",
  "ocBZp14V": "Microsoft Dynamics 365",
  "FL3caOg6": "Microsoft Lists",
  "w1GVbaMO": "Microsoft Loop beta",
  "PTbaSXrf": "Microsoft Stream",
  "JSq3UkAz": "Microsoft To-Do",
  "wpAW2GRx": "Mixtapes: Music Player",
  "qUEu2p3L": "MK播放器",
  "AJlrDMao": "Mojo - Create Video Stories",
  "577qd3yM": "Monorail Blue",
  "l4T6f5I4": "Mood.",
  "KzXnect8": "Moto-Motorcycle Specs",
  "5VemL4Sm": "Moye beta",
  "wgXjVEh8": "Mume VPN",
  "EIEOkKJV": "Music Year in Review",
  "VUvMtXzG": "Musicoin",
  "7yLzN5td": "Musixmatch Lyrics Finder",
  "DJoozd8u": "My Movies 4 Pro - Movie & TV",
  "V4zOhaAT": "my ToDo",
  "vnMy8s64": "myNotes-Dark Themed Note App",
  "Jj3B6vQ8": "MyPal",
  "BScDI9fh": "Myphysique",
  "n5A7ceuK": "Möbius Sync - Syncthing iOS",
  "9qB4yqkL": "Nano for Reddit",
  "xHGrkViR": "Nearby AI - GPT AI Prompts",
  "5Mh4hVpS": "NetNewsWire",
  "742YC03J": "NetShuttle-ShadowsocksR tool",
  "7GMwTEZw": "Netwa - spy for Whatsapp",
  "7sus3M6q": "Newsbite",
  "y4Dif3WF": "Newstats",
  "GjNbfo2a": "Nextcloud",
  "e07wV6pl": "Nicegram",
  "Axzxh79q": "Nimian Legends : Vandgels",
  "GtYCStfi": "NixWallet",
  "ulV8RPis": "NoiseHub",
  "i4g2QrrG": "NOS",
  "DGHcr3A1": "NoSeen for Facebook Messenger",
  "md5HRQKd": "NoteBox-Simple Powerful",
  "mrSbc937": "NotePlan - Markdown Calendar",
  "PaoEJuBG": "NoteStorm",
  "zNLNVYtN": "NSScreencast",
  "f3moqRS1": "Obsidian - Connected Notes beta",
  "Lsk0kvr2": "OffScreen - Less Screen Time",
  "67C9v9VB": "OldOS",
  "64UtNygq": "OldOS 10 beta",
  "8PToNbaS": "OldOS 12 beta",
  "pqGYp7ve": "OldOS 6",
  "xqSLy94a": "Omlet Arcade",
  "kCQcVTpf": "OmniFocus 3",
  "kOOQHIoR": "OmniPlan 3",
  "uf3ISy0e": "OmniPlan 4",
  "Dqh55OBl": "Onedox: For household bills",
  "oIVZQhx1": "OneProxy",
  "TLomK0Vy": "OnlyTalk - 你和她/他的专属语聊",
  "MFsXqm7F": "OpenVPN Connect",
  "v1tyM5yU": "OSM Completionist",
  "wXtE44KZ": "OSM Surveyor",
  "TE5w6ZDS": "Ouchie",
  "ZnLxusWe": "Outbank–360° Banking",
  "NFhBJlx3": "Outcast for Watch",
  "ua0oicPc": "Overcast",
  "xZR12ufn": "Overdue: another to-do app",
  "Oktj0iKv": "ownCloud",
  "a4jRO20r": "Owto",
  "PjTA9kxr": "Pagico Mobile",
  "ZkRM0dla": "Palette Cam",
  "xcYfHdB1": "Panda Writer",
  "YiCQfQv3": "Paptter",
  "BUsyXf0e": "Password AR",
  "UE75wprO": "PDF Expert: PDF Editor",
  "1KDD1Gqr": "Peerlist",
  "Sk5N5oJV": "Percent App",
  "vjNaxsFb": "Phone Call Notes: VoxNote",
  "IuKvZwqy": "Phosphor",
  "eDPJ91Xt": "Piano – Note Taking",
  "vWjowKge": "Picable",
  "fQQrtZMS": "Pigeon",
  "apGxTqB1": "Pillow",
  "4zAP9kBW": "Planet Runners",
  "vYqAc3Lf": "Plant Identifier & Care",
  "8TOnyruA": "Playerly",
  "qd3PcztN": "PlayMe-Social Competitions",
  "JrFLzCvU": "Pocketflix-Vertical Films",
  "4qfWwXvP": "Pockity",
  "lbhsX2dY": "PokeRater",
  "98X2u19n": "PopCin",
  "hKI4xKRj": "Power 9 – Magic: The Gathering",
  "uNlhFG0m": "PPSSPP - PSP emulator",
  "8SxXknzD": "ProtonMail - Encrypted Email",
  "2Z6pGpNN": "Pulsr",
  "ljT6fD34": "Pungo Wallet",
  "jq94pGGN": "PushNotifier client",
  "qDkBu2ur": "Pythonista 3",
  "Kts3HqEj": "Pyto-Python IDE",
  "P5UOcDLa": "QR File Transfer",
  "B4BYAvTy": "Quiz Viajero",
  "yelwsUGl": "Quizland",
  "rMvVgTFC": "R.I.D.E",
  "S7tXxfKK": "Rad Trails!",
  "JjPmPBK5": "Rapchat",
  "T9AgTf4F": "RAPGOD.ai",
  "KgQRsv5c": "RBVEA Web",
  "iow1BtFD": "REAL Shuffle Player PRO",
  "aOhasBMk": "Really Bad Chess",
  "YuXc2asc": "Recall-Secure Photo Storage",
  "nNT4O8vg": "RetailBox",
  "IjV5V0zL": "Retro 2",
  "NnU8jU3m": "Retro Flight",
  "1BHkrtFP": "Retro Music Player",
  "62GT0oIl": "Ride with GPS",
  "1G3zEeId": "rific: Tweet Your Way beta",
  "CtqNdLDe": "rIPTV",
  "mfxR5OPR": "Road Trip",
  "E95QFTjb": "Robob-The Game",
  "hFqPbJDA": "Rocambole",
  "ORz3QWRv": "RocketSim for Xcode",
  "srkYDsAE": "RoomScan Pro",
  "Dc1K5L3N": "Royal Commando",
  "kID8pcDh": "RulikSelfie",
  "6sQnjseB": "S-AR",
  "HLKh7Jx9": "S.Mario beta",
  "KwboYTNt": "S1 Mufu",
  "pBGgMKw2": "Sabertooth for Mastodon",
  "IjXpQtAo": "Salam",
  "uwrch7rF": "SALY-Machine Learning",
  "BEd12vi5": "Sangoma Meet",
  "6YzgDpdZ": "Scanner Pro－OCR Scanning & Fax",
  "5avcwZpk": "Scavengar – Easy AR Creation",
  "Nf1dKOBG": "Screen Mirroring - 1001 TVs",
  "soRRXSyT": "Screens",
  "uN1vTqxk": "Scriptable",
  "mE5hKgqL": "Scruge",
  "JytrujtQ": "SG Transit",
  "KQHREyGa": "Shade-Pro Shader Editor",
  "2zWsHa9a": "ShadowCoel",
  "eKumKU50": "SHAREit - Connect & Transfer",
  "a4CATJ0K": "Sheeping Around CCG",
  "4nss4sdk": "Shu - Magic File Viewer beta",
  "nT69xbrU": "SideCoach",
  "Zm4lMILC": "SIMO : MATLAB programming app",
  "I5ZvVKyh": "Simple Tasks 2",
  "zyByZSX8": "SimpleTix Box Office",
  "4W3Kfb7j": "Sins Raid",
  "l31tKFJF": "Skies Of Chaos",
  "vnSIsolv": "Skype For iPad",
  "fB5IkJT7": "Skype For iPhone",
  "M7ChDyZx": "Slide for Reddit",
  "bQz911w3": "SM.MS",
  "53f970RC": "Smooz Browser",
  "0j5e7uc0": "Snackroach",
  "nOZ0d7n7": "Snapthread",
  "lQu46sXI": "Social Dummy",
  "HEZbtISZ": "SocialBuzz-Social Network",
  "dwXDCbv7": "Sonic Compass",
  "rBWP4hPz": "Soulver",
  "Vlb55Wtr": "Soulver 3",
  "pglwyYBC": "Sous Vide °Celsius",
  "UZCCWbHA": "Space Browser",
  "mFLqaDY5": "Spartan Runner X",
  "r6kZKMzv": "Speck - Web Playground",
  "Ks9a8MlH": "SpeedCN - 海外VPN网络加速器",
  "plMhyWoV": "Spend Together",
  "qsfCtbEy": "Spendee Budget Money Tracker",
  "hgN6jGHY": "Spendy",
  "ygPhVWba": "Spider Solitaire Card Game",
  "EeNKSIBZ": "SSRVPN",
  "5WU4HTVy": "Stadtfahrt",
  "x9KBfSnP": "Stand Up: Fitness Tracking",
  "xdRzm6et": "Standard Notes",
  "3uIaRydA": "Stats Tracker for PUBG",
  "VUT5t0ks": "Stealth - Private Cloud Storage",
  "aGB35pbv": "Stealth VPN",
  "lTQYgfEg": "Stitcher for Podcasts",
  "rfWbdRvr": "Stop Motion Studio Pro",
  "OqYBblCA": "Streaks Workout",
  "auxSqon8": "Stream - An RSS Reader",
  "j0WQVihy": "Stream Status",
  "BTZRrfEX": "Strike",
  "dGjdmtXH": "sudo crabs",
  "D2nUIMEN": "Swaptize App",
  "FT9n1ncG": "SweeLOL",
  "Ib5WleeA": "T7 Chicken Plus",
  "ZnTGTn2A": "Tappy Engine",
  "t7m9f4dR": "Tarkeeb",
  "JyqxBPFf": "Task Flow: To-Do List & Tasks",
  "1X8lXUJI": "Teamup Calendar",
  "wzyzzspP": "Tee-Timer",
  "LQ2GXZag": "TelePlus",
  "yo6Od7Pt": "Textulator iMessage",
  "xQBEhm4o": "The Hot Cross Bun",
  "9i9YT2LU": "The Real Estate Answers App",
  "wArXdacJ": "Thor",
  "ixgcTmzv": "Tidal",
  "wGEkmFU9": "Tik-App",
  "OTGrzX7C": "TikTok Now",
  "8NvVXGgp": "Time:Calc",
  "lZN7Ovt4": "tippin wallet",
  "7o1Q4Q8p": "To Dot",
  "Rkh83mtc": "Torus.wallet",
  "7BF3A3uz": "TouchViZ",
  "PEdzUki1": "Tour-Trip Planning Made Easy",
  "yqpELkne": "Tower Defense Y2K18",
  "tv9dt6po": "TrackMyTour",
  "sY14cetk": "Trackpet",
  "it3JyrDn": "TransitAR",
  "u4DHLMj1": "tripmind",
  "4JYxJDSY": "TRLX",
  "EvXKvGti": "Truecaller",
  "7s1wL3HL": "Träning",
  "YsHONy5I": "ttte for",
  "nTNSXGV3": "Tumblr",
  "dqMoJObA": "Tunna - Xray/V2ray Proxy Utility",
  "9gbYAJLB": "TunSafe VPN",
  "hjKkDsc4": "TV Time – #1 Show Tracker",
  "3EsotSOl": "Twitter",
  "eu5rogJB": "Ulry",
  "AYfPX1Ut": "umami Analytics",
  "DsyFXwI2": "Umnico",
  "SzYMef0F": "Underlist",
  "Z4GkEGfR": "Unionistas CF",
  "7Kvdt0E9": "UniversalCoin",
  "srPJRks9": "univy",
  "qbYJl8sX": "Unomo",
  "g6EBWpjP": "Unwind",
  "pgni34xJ": "Up – File transfer & sharing",
  "60QsOvQ1": "uPic",
  "ofzlBtgu": "USA Jeans",
  "eo2yZvOc": "UTG-Up To Game",
  "cvx4MQuh": "V2LF",
  "chE3dS7n": "Vantage Calendar",
  "ihYruvVN": "ViciniT",
  "bbyXP6Lx": "VLC for Mobile",
  "J3GUr5tM": "Voice Dream Reader",
  "o85e2EHN": "Voqab - Vocabulary Training App",
  "OWn8sRoP": "Vox Pods",
  "hoTrTqiZ": "VPN Tracker",
  "kxbZ1fnk": "Vrumble",
  "wx9CLYdl": "Wall am I",
  "73Pvd1wL": "wallabag 2",
  "TOPQxoP8": "Wanna Kicks",
  "aDd1SGCs": "Wasder",
  "Qw4ofB3c": "Water Tracker: WaterMinder beta",
  "UwWiycH2": "WaterMinder",
  "PnKidEdF": "Wax for iPhone",
  "dFF860Jn": "Weather Up ▴",
  "kAvJV2Gp": "WeatherKit",
  "89c3PPBD": "WeChat Beta",
  "jtBRluFe": "WhaleBlue",
  "udovXNsR": "WhaleBlue",
  "s4rTJVPb": "WhatsApp Messenger",
  "mQX0NKjP": "Widget Wizard",
  "P93jBr23": "Wikiloc Outdoor Navigation GPS",
  "q4ha2nsh": "Windows App Mobile",
  "YkdEItQi": "Wipr 2",
  "63I19SDT": "WireGuard",
  "HvCrp5Th": "Wissen PDF reader",
  "PPv76wiR": "Wizard Paint",
  "8wa9T053": "World Clock Time Widget",
  "UZ4tYFb6": "WOW: Wars of Wanon",
  "cJbVQ4HE": "Wraldpyk’s Blackjack",
  "IEuDHfby": "Wristruments for Guitar",
  "8cHsaMrX": "X",
  "wytcNylk": "Xbox Game Pass",
  "Yxf3M3Kf": "Xbuddy",
  "f3nwgini": "XP App",
  "Xl5oqplp": "Xzen",
  "drGYCl49": "Yala!",
  "eruM03qY": "Yamble",
  "sWspgco2": "Yamble",
  "NevhdobC": "yoto: you only talk once",
  "WkFVO020": "YouWorth for LinkedIn™",
  "etMYrqRF": "YTCount – Subscriber Count",
  "xCgwh5WX": "Yuri beta",
  "ZKkTYBsm": "Zakop-unofficial Wykop app",
  "P32C380R": "Zap - Lightning Wallet",
  "0wbi7WuC": "中关村在线",
  "yjtogTGe": "企鹅电竞",
  "lk3b4aCF": "千牛",
  "KyZUvXYo": "后续 - 有记忆的新闻",
  "Fwa9TCKU": "哔哩哔哩 HD",
  "ShoYW2yH": "天猫",
  "7U4YKpl2": "寒梅",
  "aqoXcoG3": "小記",
  "LeuKqKYX": "捷径社区",
  "Pl4jm65I": "易有云",
  "UIW76yDz": "枕边语pillowtalk-服务器监控工具",
  "dNThSezF": "树洞(sudo)",
  "TThGL9RX": "淘宝",
  "qMCQlMiZ": "熊猫吃短信",
  "PUlWiCNO": "熊猫吃短信 - 垃圾短信过滤 beta",
  "alLbf0ju": "爱奇艺",
  "23FPuktF": "爱阅书香",
  "N0bwYmVR": "番组计划",
  "A0HM2av9": "百度网盘 HD",
  "fJgR5Y2O": "百度网盘青春版",
  "0x2bROvq": "石头阅读",
  "sPJTq8Ff": "票夹",
  "976Esk4W": "程序员做饭指南",
  "qlNiqNNA": "简书",
  "G08IwVFs": "网易云音乐 HD",
  "k02d3pgQ": "网盘搜索",
  "P7p592l7": "讯飞输入法",
  "gbcprIXM": "豌豆多多",
  "vAEklLsb": "迅雷",
  "yi8oG8bi": "阿里云盘",
  "uCsUGsvN": "黑匣子 Player",
  "8XhFnQlp": "Adobe Acrobat Reader: Edit PDF",
  "Gu9kI6ky": "CapCut - Video Editor",
  "PYYu2Cco": "Elytra",
  "HzErGQWT": "Momento - GIF Maker & Creator",
  "qQzBVHZs": "Monosnap - screenshot editor",
  "DHJexhQq": "Notes Plus",
  "g1ygf6P7": "Affinity Designer 2 iPad Beta",
  "xxEw2j1X": "ColorSlurp",
  "81Geh1jh": "Downcast",
  "mX1G5TQi": "Ellie - Daily Planner",
  "1AlPbnLZ": "Home Assistant",
  "thdxEjTZ": "JSTV",
  "c6NtF2xP": "Moon FM - The Podcasts App",
  "qCCdSLT1": "PCalc",
  "SHDm9HrJ": "Spectra - System Monitor",
  "fJBKUFNX": "VeSync",
  "q6gm0qgr": "VLC media player",
  "gFZnVU2t": "钱迹记账-无广告自动记账软件 &amp; 预算 &amp; 资产管理",
  "dsNjHxjb": "Hiddify Proxy &amp; VPN",
  "PapsDHQ3": "Brutify",
  "xxEw2j1X": "ColorSlurp",
  "TkBNQZP2": "Distill Player",
  "GhPcOrwa": "Drafts",
  "4GWAwNsU": "Focus – Productivity Timer",
  "1AlPbnLZ": "Home Assistant",
  "tGH2m5vf": "Monal - XMPP Chatting",
  "JTWaYdDX": "Odak - Menu Bar Timer",
  "qqTPmvCd": "PixelHQ",
  "ZYsBYMhT": "Pricing Manager",
  "yQNmMRwB": "Ride Wait Times",
  "yXfSFBFp": "SwiftServer - Monitoring &amp; SSH",
  "Cg7UTrme": "UTM Virtual Machines",
  "QN934ULR": "APTV-Mac beta",
  "epg3cusH": "Batch Clipboard",
  "WHIbsose": "Caffeine Utility",
  "pm1jk978": "iCost记账-快速简洁好用的记账理财助手&amp;记账软件",
  "Tqr03a4h": "MenubarX",
  "CtKY8RYh": "WPS Office for PC",
  "7raK338Y": "Code Piper",
  "kpKtyijY": "Dark Noise",
  "GfswMZn4": "Parcel",
  "IjXpQtAo": "Salam",
  "Dm6lqUW7": "Shapr3D",
  "krUFQpyJ": "WhatsApp Messenger",
  "thdxEjTZ": "JSTV",
  "EkFJsGvX": "UniFi Protect",
  "32EqU7Sw": "zilazila",
  "QWne6G6V": "糖葫芦浏览器",
  "2oZuwSHJ": "Angel Live - tvOS",
  "VCIvwk2g": "Quantumult X",
  "7lt2tesn": "Spotify: Music and Podcasts"
}
```

### lib/check-batch.sh

```shell
#!/bin/bash
# Batch check multiple TestFlight links, silent unless status changes

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
STATE_FILE="$SKILL_ROOT/config/batch-state.json"
CONFIG_FILE="$SKILL_ROOT/config/batch-config.json"
LOOKUP="$SCRIPT_DIR/lookup.sh"
CHECKER="$SCRIPT_DIR/check-single.sh"

# Initialize state file if it doesn't exist
if [[ ! -f "$STATE_FILE" ]]; then
  echo '{}' > "$STATE_FILE"
fi

# Initialize config file if it doesn't exist
if [[ ! -f "$CONFIG_FILE" ]]; then
  echo '{"links":[],"interval_minutes":60}' > "$CONFIG_FILE"
fi

# Read tracked links from config
TRACKED_LINKS=$(jq -r '.links[]' "$CONFIG_FILE" 2>/dev/null || echo "")

if [[ -z "$TRACKED_LINKS" ]]; then
  echo "No TestFlight URLs configured for monitoring."
  echo "Add URLs with: testflight-monitor.sh add <url>"
  exit 0
fi

CHANGES=()

while IFS= read -r URL; do
  # Extract code from URL
  CODE=$(echo "$URL" | grep -oE '[A-Za-z0-9]{8}$')
  
  # Look up app name
  APP_NAME=$("$LOOKUP" "$CODE" 2>/dev/null || echo "$CODE")
  
  # Check current status (suppress output)
  if bash "$CHECKER" "$URL" 2>&1 | grep -q "AVAILABLE"; then
    CURRENT_STATUS="available"
  else
    CURRENT_STATUS="full"
  fi
  
  # Get previous status
  PREV_STATUS=$(jq -r --arg code "$CODE" '.[$code] // "unknown"' "$STATE_FILE")
  
  # Detect change
  if [[ "$PREV_STATUS" == "full" && "$CURRENT_STATUS" == "available" ]]; then
    CHANGES+=("🎉 **$APP_NAME** beta now has open slots! $URL")
  elif [[ "$PREV_STATUS" == "unknown" && "$CURRENT_STATUS" == "available" ]]; then
    CHANGES+=("🎉 **$APP_NAME** beta has open slots! $URL")
  fi
  
  # Update state
  jq --arg code "$CODE" --arg status "$CURRENT_STATUS" '.[$code] = $status' "$STATE_FILE" > "$STATE_FILE.tmp"
  mv "$STATE_FILE.tmp" "$STATE_FILE"
  
done <<< "$TRACKED_LINKS"

# Output
if [[ ${#CHANGES[@]} -gt 0 ]]; then
  echo "TestFlight Status Changes:"
  echo ""
  for change in "${CHANGES[@]}"; do
    echo "$change"
  done
else
  echo "SILENT: No status changes detected."
fi
```

### lib/check-single.sh

```shell
#!/bin/bash
# Check a single TestFlight URL for availability

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
LOOKUP="$SCRIPT_DIR/lookup.sh"

URL="${1:-}"

if [[ -z "$URL" ]]; then
  echo "Usage: check-single.sh <testflight-url>" >&2
  exit 1
fi

# Extract code from URL
CODE=$(echo "$URL" | grep -oE '[A-Za-z0-9]{8}$' || true)

if [[ -z "$CODE" ]]; then
  echo "Error: Invalid TestFlight URL: $URL" >&2
  exit 1
fi

# Look up app name
APP_NAME=$("$LOOKUP" "$CODE" 2>/dev/null || echo "Beta $CODE")

echo "Checking $URL..."

# Fetch the page
HTML=$(curl -sSL -H "User-Agent: Mozilla/5.0" "$URL" 2>&1 || true)

# Check for availability indicators
if echo "$HTML" | grep -qi "This beta is full"; then
  STATUS="full"
  echo "Status: full | App: $APP_NAME"
  exit 0
elif echo "$HTML" | grep -qi "This beta isn't accepting"; then
  STATUS="full"
  echo "Status: full | App: $APP_NAME"
  exit 0
elif echo "$HTML" | grep -qi "Start Testing"; then
  STATUS="available"
  echo "Status: AVAILABLE ✓ | App: $APP_NAME"
  echo ""
  echo "🎉 Open slots available! Join now: $URL"
  exit 0
elif echo "$HTML" | grep -qi "Join the .* beta"; then
  STATUS="available"
  echo "Status: AVAILABLE ✓ | App: $APP_NAME"
  echo ""
  echo "🎉 Open slots available! Join now: $URL"
  exit 0
else
  # Unknown state - might be rate limited or page changed
  echo "Status: unknown | App: $APP_NAME"
  echo "Warning: Could not determine status (rate limit or page change?)"
  exit 2
fi
```

### lib/lookup.sh

```shell
#!/bin/bash
# Look up TestFlight app name by code

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
CUSTOM_CODES="$SKILL_ROOT/config/custom-codes.json"
CODES_FILE="$SKILL_ROOT/config/testflight-codes.json"

CODE="${1:-}"

if [[ -z "$CODE" ]]; then
  echo "Usage: lookup.sh <code>" >&2
  exit 1
fi

if [[ ! -f "$CODES_FILE" ]]; then
  echo "Error: $CODES_FILE not found. Run update-lookup first." >&2
  exit 1
fi

# Check custom codes first (for private betas)
if [[ -f "$CUSTOM_CODES" ]]; then
  CUSTOM_NAME=$(jq -r --arg code "$CODE" '.[$code] // null' "$CUSTOM_CODES")
  if [[ "$CUSTOM_NAME" != "null" ]]; then
    echo "$CUSTOM_NAME"
    exit 0
  fi
fi

# Fall back to awesome-testflight-link list
APP_NAME=$(jq -r --arg code "$CODE" '.[$code] // "Unknown"' "$CODES_FILE")

if [[ "$APP_NAME" == "Unknown" ]]; then
  echo "$CODE"  # Return code itself if not found
  exit 0
fi

echo "$APP_NAME"
```

### manifest.json

```json
{
  "name": "TestFlight Seat Monitor",
  "slug": "testflight-monitor",
  "version": "1.0.1",
  "description": "Monitor TestFlight beta availability with smart app lookups and silent batch checking",
  "author": "jon-xo",
  "license": "MIT",
  "repository": "https://github.com/jon-xo/testflight-monitor-skill",
  "main": "testflight-monitor.sh",
  "keywords": ["testflight", "beta", "monitoring", "automation"],
  "skill": {
    "capabilities": ["monitoring", "notifications"]
  }
}
```

### testflight-monitor.sh

```shell
#!/bin/bash
# TestFlight Monitor - Main CLI entry point
# Usage: testflight-monitor.sh <command> [args...]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LIB_DIR="$SCRIPT_DIR/lib"

# Commands
CMD_LOOKUP="$LIB_DIR/lookup.sh"
CMD_CHECK_SINGLE="$LIB_DIR/check-single.sh"
CMD_CHECK_BATCH="$LIB_DIR/check-batch.sh"
CMD_UPDATE_LOOKUP="$SCRIPT_DIR/tools/update-lookup.sh"

usage() {
  cat << EOF
TestFlight Monitor v1.0.0
Monitor TestFlight beta availability with smart lookups and batch checking

USAGE:
  testflight-monitor.sh <command> [args...]

COMMANDS:
  lookup <code>              Look up app name by TestFlight code
  check <url>                Check single TestFlight URL for availability
  batch                      Check all configured URLs (silent unless changed)
  update-lookup              Refresh lookup table from awesome-testflight-link
  config                     Show batch configuration
  add <url>                  Add URL to batch monitoring
  remove <url>               Remove URL from batch monitoring
  list                       List all monitored URLs
  state                      Show current state (last known status)
  help                       Show this help

EXAMPLES:
  # Look up an app name
  testflight-monitor.sh lookup BnjD4BEf

  # Check a single URL
  testflight-monitor.sh check https://testflight.apple.com/join/BnjD4BEf

  # Run batch check (for cron)
  testflight-monitor.sh batch

  # Add URL to monitoring
  testflight-monitor.sh add https://testflight.apple.com/join/Sq8bYSnJ

  # List monitored apps
  testflight-monitor.sh list

  # Update lookup table
  testflight-monitor.sh update-lookup

For more details, see SKILL.md
EOF
}

case "${1:-help}" in
  lookup)
    [[ $# -lt 2 ]] && { echo "Error: lookup requires a code"; exit 1; }
    exec "$CMD_LOOKUP" "$2"
    ;;
  
  check)
    [[ $# -lt 2 ]] && { echo "Error: check requires a URL"; exit 1; }
    exec "$CMD_CHECK_SINGLE" "$2"
    ;;
  
  batch)
    exec "$CMD_CHECK_BATCH"
    ;;
  
  update-lookup)
    exec "$CMD_UPDATE_LOOKUP"
    ;;
  
  config)
    cat "$SCRIPT_DIR/config/batch-config.json"
    ;;
  
  add)
    [[ $# -lt 2 ]] && { echo "Error: add requires a URL"; exit 1; }
    URL="$2"
    jq --arg url "$URL" '.links += [$url] | .links |= unique' "$SCRIPT_DIR/config/batch-config.json" > "$SCRIPT_DIR/config/batch-config.json.tmp"
    mv "$SCRIPT_DIR/config/batch-config.json.tmp" "$SCRIPT_DIR/config/batch-config.json"
    echo "✓ Added: $URL"
    ;;
  
  remove)
    [[ $# -lt 2 ]] && { echo "Error: remove requires a URL"; exit 1; }
    URL="$2"
    jq --arg url "$URL" '.links -= [$url]' "$SCRIPT_DIR/config/batch-config.json" > "$SCRIPT_DIR/config/batch-config.json.tmp"
    mv "$SCRIPT_DIR/config/batch-config.json.tmp" "$SCRIPT_DIR/config/batch-config.json"
    echo "✓ Removed: $URL"
    ;;
  
  list)
    echo "Monitored TestFlight Apps:"
    jq -r '.links[]' "$SCRIPT_DIR/config/batch-config.json" | while read -r url; do
      CODE=$(echo "$url" | grep -oE '[A-Za-z0-9]{8}$')
      APP_NAME=$("$CMD_LOOKUP" "$CODE" 2>/dev/null || echo "$CODE")
      echo "  - $APP_NAME ($url)"
    done
    ;;
  
  state)
    cat "$SCRIPT_DIR/config/batch-state.json"
    ;;
  
  help|--help|-h)
    usage
    ;;
  
  *)
    echo "Error: Unknown command '$1'"
    echo ""
    usage
    exit 1
    ;;
esac
```

### tools/update-lookup.sh

```shell
#!/bin/bash
# Update TestFlight lookup table from awesome-testflight-link repo

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
OUTPUT_FILE="$SKILL_ROOT/config/testflight-codes.json"
REPO_URL="https://raw.githubusercontent.com/pluwen/awesome-testflight-link/main/README.md"

echo "Fetching awesome-testflight-link README..."
README=$(curl -sSL "$REPO_URL")

echo "Parsing TestFlight codes..."

# Extract all TestFlight links and app names from markdown tables
# Format: | App Name | [link](https://testflight.apple.com/join/CODE) | Status | Date |
echo "$README" | grep -oE '\| [^|]+ \| \[https://testflight\.apple\.com/join/[A-Za-z0-9]+\]' | \
  sed -E 's/\| ([^|]+) \| \[https:\/\/testflight\.apple\.com\/join\/([A-Za-z0-9]+)\]/\2|\1/' | \
  awk -F'|' '
    BEGIN { print "{" }
    NR > 1 { print "," }
    {
      # Trim whitespace from app name
      gsub(/^[ \t]+|[ \t]+$/, "", $2)
      # Escape quotes in app name
      gsub(/"/, "\\\"", $2)
      printf "  \"%s\": \"%s\"", $1, $2
    }
    END { print "\n}" }
  ' > "$OUTPUT_FILE"

COUNT=$(grep -c '"' "$OUTPUT_FILE" || true)
echo "✓ Extracted $COUNT TestFlight codes to $OUTPUT_FILE"
```

