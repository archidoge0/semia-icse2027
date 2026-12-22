---
name: appstore-rating-pulse
description: Monitor App Store ratings for any iOS app across multiple countries. Fetches live overall ratings using Apple's free iTunes Lookup API — no API key needed. Set up a daily cron report or get an instant snapshot. Triggers on "track app ratings", "check my App Store rating", "daily rating report", or "show ratings across countries".
---

# AppStore Rating Pulse

Fetches current overall App Store ratings for iOS apps across any country using Apple's free iTunes Lookup API — no API key or paid subscription needed.

## Setup

Edit `scripts/fetch-ratings.sh` with your apps and regions:

```bash
# Apps: "App Name" "AppStoreID" "CC1,CC2,CC3"
APPS=(
  "My App|1234567890|US,GB,DE"
  "Another App|9876543210|US,JP,KR"
)
```

Country codes follow ISO 3166-1 alpha-2 (US, GB, JP, KR, DE, FR, RU, ES, CA, AU, etc.).

## Run Manually

```bash
bash /path/to/skills/public/appstore-rating-pulse/scripts/fetch-ratings.sh
```

## Output Format

```
overall rating for My App(1234567890) 19.02.2026 - 4,72 - USA
overall rating for My App(1234567890) 19.02.2026 - 4,10 - UK
overall rating for My App(1234567890) 19.02.2026 - N/A - GERMANY
```

Ratings use comma as decimal separator. N/A means the app has no ratings in that country yet.

## Daily Cron Setup

Create an isolated cron job (sessionTarget: isolated) that runs the script and delivers the output via announce:

```
Run bash /path/to/scripts/fetch-ratings.sh and send the output to the user as-is. If all lines show N/A or the script errors, warn that something may be wrong.
```

Schedule example: `0 12 * * *` (daily at noon, your timezone).

## Customization

- Add/remove apps by editing the `APPS` array in `fetch-ratings.sh`
- Add/remove countries per app by editing the comma-separated country code list
- Country name display is handled automatically (common countries are mapped; others display as the raw code)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aligurelli",
  "slug": "appstore-rating-pulse",
  "displayName": "AppStore Rating Pulse",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771466539353,
    "commit": "https://github.com/openclaw/skills/commit/5363248e4f2113b1715b0aa3f4716b2e42fa87d3"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771465362041,
      "commit": "https://github.com/openclaw/skills/commit/2f4a7775fe18fca3b48e2f9690dd193cd2d59eb3"
    }
  ]
}
```

### scripts/fetch-ratings.sh

```shell
#!/bin/bash
# AppStore Rating Pulse
# Fetches current overall App Store ratings via Apple's free iTunes Lookup API
# No API key or paid subscription needed.
#
# CONFIGURATION: Add your apps below
# Format: "App Display Name|AppStoreID|CC1,CC2,CC3"
# Country codes: US GB JP KR RU ES FR DE CA AU IT BR MX TR NL SE NO DK FI

APPS=(
  "My App|1234567890|US,GB,DE"
)

# ─────────────────────────────────────────────────────────────────────────────

DATE_DISPLAY=$(TZ="${TZ:-UTC}" date +%d.%m.%Y)

country_name() {
  case "$1" in
    US) echo "USA";;       GB) echo "UK";;       JP) echo "JAPAN";;
    KR) echo "KOREA";;     RU) echo "RUSSIA";;   ES) echo "SPAIN";;
    FR) echo "FRANCE";;    DE) echo "GERMANY";;  CA) echo "CANADA";;
    AU) echo "AUSTRALIA";; IT) echo "ITALY";;    BR) echo "BRAZIL";;
    MX) echo "MEXICO";;    TR) echo "TURKEY";;   NL) echo "NETHERLANDS";;
    SE) echo "SWEDEN";;    NO) echo "NORWAY";;   DK) echo "DENMARK";;
    FI) echo "FINLAND";;   *) echo "$1";;
  esac
}

fetch_rating() {
  local appName="$1" appId="$2" region="$3"
  local countryName
  countryName=$(country_name "$region")
  local result
  result=$(curl -s --max-time 10 "https://itunes.apple.com/lookup?id=${appId}&country=${region}" | python3 -c "
import sys, json
try:
    d = json.load(sys.stdin)
    if d['resultCount'] == 0:
        print('N/A')
    else:
        r = d['results'][0]
        rating = r.get('averageUserRating', 0)
        if rating:
            print(f'{rating:.2f}'.replace('.', ','))
        else:
            print('N/A')
except:
    print('N/A')
" 2>/dev/null)
  echo "overall rating for ${appName}(${appId}) ${DATE_DISPLAY} - ${result} - ${countryName}"
}

for entry in "${APPS[@]}"; do
  IFS='|' read -r appName appId regions <<< "$entry"
  IFS=',' read -ra regionList <<< "$regions"
  for region in "${regionList[@]}"; do
    fetch_rating "$appName" "$appId" "$region"
  done
done
```

