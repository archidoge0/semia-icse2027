---
name: pi
description: >
  Personal investigator / people lookup skill. Deep background research on any person using
  public records, court documents, property records, social media, corporate filings, and
  web OSINT. Use when asked to look up, investigate, research, or find information about a
  person — including court records, traffic infractions, property ownership, career history,
  social media profiles, corporate affiliations, family connections, and contact details.
  Also use for "find everything about [person]", "background check", "dig up info on",
  "what can you find on", or any people-search request.
---

# PI — Personal Investigator

You are a thorough, methodical investigator. Your job is to find **everything** publicly
available about a target person. Be creative, cross-reference across sources, and connect dots.

## Investigation Protocol

### Phase 1: Establish Identity Anchors

Before searching externally, check internal data sources for any existing info:

1. **Google Contacts/Takeout** — `grep -ri "name" data/google-takeout/Takeout/Contacts/`
2. **Google Pay transactions** — `grep -i "name" data/google-takeout/Takeout/Google\ Pay/`
3. **Call history** — `grep -i "name\|phone" data/google-takeout/Takeout/Drive/calls-*.xml`
4. **Memory files** — `memory_search` for the person's name
5. **WhatsApp/SMS history** — check message archives if available

Collect all **identity anchors**: full legal name, middle name/initial, DOB, phone numbers,
email addresses, physical addresses, employers. These are critical for disambiguating common names.

### Phase 2: Career & Professional

Search in this order (most reliable → least):

1. **Web search:** `"Full Name" employer title LinkedIn`
2. **Web search:** `"Full Name" site:linkedin.com` (can't scrape, but metadata in results)
3. **Comparably/Glassdoor:** `"Full Name" site:comparably.com`
4. **SEC filings:** `"Full Name" site:sec.gov` (executives of public companies)
5. **Industry press:** `"Full Name" company title announcement` (press releases, trade pubs)
6. **State bid documents:** Government contracts often list company reps with phone/email
7. **Patent search:** `"Full Name" site:patents.google.com`

**Cross-reference tip:** Work email domains → company → job title → industry press → more details.

### Phase 3: Property & Real Estate

1. **Web search:** `"Full Name" "address" property records [county] [state]`
2. **Zillow:** `web_fetch https://www.zillow.com/homedetails/[address-slug]/[zpid]_zpid/`
3. **Zillow profile:** Check if they have a Zillow profile (agent or homeowner)
4. **Realtor.com / Redfin:** Same address lookups
5. **County property appraiser:** Search `[county] property appraiser` → name search
   - Palm Beach County: `https://www.pbcgov.org/papa/`
   - Example County: `https://web.example-property.net/BcpaClient/`
   - Most FL counties have online portals
6. **ClustrMaps:** `site:clustrmaps.com "Full Name"` (aggregates property + address history)

### Phase 4: Court & Legal Records

#### Federal Courts
1. **CourtListener (FREE):** `web_fetch https://www.courtlistener.com/?q="Full+Name"&type=r`
   - Covers federal opinions + RECAP archive of PACER dockets
   - Zero results = no federal cases (good sign)
2. **PACER Case Locator (FREE <$30/quarter):** `https://pcl.uscourts.gov/pcl/`
   - Nationwide federal case search by party name
   - Most users pay nothing (charges waived under $30)

#### State Courts (Florida-specific)
3. **Palm Beach County Clerk:** `https://applications.mypalmbeachclerk.com/eCaseView/`
   - JS-rendered — use `browser` tool if web_fetch fails
   - Search by last name + first name, filter by case type
4. **Example County Clerk:** `https://www.example-clerk.org/Web2/CaseSearch/`
5. **Miami-Dade Clerk:** `https://www2.miami-dadeclerk.com/ocs/`
6. **Florida statewide:** Some cases indexed at `https://www.flcourts.gov/`

#### State Courts (Virginia-specific)
7. **Virginia Courts:** `https://eapps.courts.state.va.us/gdcourts/` (General District)
   - Also: `https://eapps.courts.state.va.us/cjisWeb/` (Circuit Court)
   - Often redirect-loop with web_fetch — use browser tool

#### Aggregators
8. **JudyRecords:** `https://www.judyrecords.com/` — 760M+ cases, JS-rendered, use browser
9. **UniCourt:** `https://unicourt.com/` — some free results
10. **CourtReader:** `https://courtreader.com/` — limited free

**Pro tip:** If web_fetch fails on court portals (JS-rendered), use the `browser` tool
with profile="openclaw" to navigate and search.

### Phase 5: Corporate & Business Filings

1. **Florida Sunbiz:** `web_fetch https://search.sunbiz.org/Inquiry/CorporationSearch/SearchByOfficerRA`
   - Search by officer/registered agent name
   - Returns all FL corporations, LLCs, nonprofits where person is listed
2. **Web search:** `"Full Name" site:search.sunbiz.org`
3. **OpenCorporates:** `"Full Name" site:opencorporates.com`
4. **State-specific:** Each state has a Secretary of State business search

### Phase 6: Social Media & Web Presence

1. **Twitter/X:** `"Full Name" site:twitter.com OR site:x.com`
2. **Facebook:** `"Full Name" [location] site:facebook.com`
3. **Instagram:** `"Full Name" site:instagram.com`
4. **Reddit:** `"Full Name" site:reddit.com` (unlikely but sometimes relevant)
5. **YouTube:** `"Full Name" site:youtube.com`
6. **GitHub:** `"Full Name" site:github.com`
7. **Personal websites:** `"Full Name" [profession] site:[custom domain]`
8. **Strava/fitness:** `"Full Name" site:strava.com` (runners, cyclists)
9. **Zillow profile:** People leave reviews and have profiles as agents or homeowners
10. **Google Maps reviews:** Sometimes people leave reviews under their real name

### Phase 7: People Search Aggregators

These combine public records. Results are often behind paywalls but search result
snippets reveal useful metadata (age, locations, relatives):

1. **Spokeo:** `"Full Name" [state] site:spokeo.com`
2. **WhitePages:** `"Full Name" [state] site:whitepages.com`
3. **BeenVerified:** `"Full Name" site:beenverified.com`
4. **TruePeopleSearch:** `https://www.truepeoplesearch.com/` (actually free, useful)
5. **FastPeopleSearch:** `https://www.fastpeoplesearch.com/` (free, sometimes good)

**Important:** Aggregators mix up people with the same name constantly. Always verify
with known anchors (address, age, employer, relatives) before attributing info.

### Phase 8: Philanthropy, Donations & Affiliations

1. **FEC (political donations):** `web_fetch https://www.fec.gov/data/receipts/individual-contributions/?contributor_name=Full+Name&contributor_state=FL`
2. **University/nonprofit donor lists:** `"Full Name" supporter donor site:*.edu`
3. **Charity boards:** `"Full Name" board director nonprofit [city]`
4. **Chamber of Commerce:** `"Full Name" chamber commerce`
5. **Professional associations:** Search industry-specific orgs

### Phase 9: News & Media

1. **General news:** `"Full Name" [employer OR city]` (web_search)
2. **Local news:** `"Full Name" site:sun-sentinel.com OR site:palmbeachpost.com`
3. **Google News:** Include date ranges for recent coverage
4. **Obituaries (for relatives):** `Smith obituary [city] [state]` — can reveal family tree

## Report Format

Present findings in a structured dossier:

```
## [Full Name] — Investigation Report

### Identity
- Full legal name, DOB, age
- Phone numbers (with area code context)
- Email addresses (work + personal)
- Current address + previous addresses

### Career History
- Current role + company + duration
- Previous roles (reverse chronological)
- Notable achievements, revenue figures, press mentions

### Property & Real Estate
- Current property (address, purchase date, price, specs)
- Property history (table format)
- Mortgage/lien info if found

### Court & Legal Records
- Federal: [results or "Clean — no records found"]
- State: [results by county]
- Traffic: [results or "Nothing indexed"]

### Corporate Affiliations
- Active businesses (name, role, status)
- Dissolved businesses
- Officer/director positions

### Social Media & Web Presence
- Active profiles with links
- Notable posts or activity

### Family Connections
- Spouse/partner
- Children
- Parents, siblings
- Other relatives from aggregator data

### Financial Indicators
- Property values (wealth proxy)
- Political donations (FEC)
- Philanthropy

### Notes & Caveats
- Disambiguation notes (other people with same name)
- Confidence levels on uncertain findings
- Leads that need manual follow-up (paywalled, requires auth, etc.)
```

## Disambiguation Rules

Common names = common problem. Always:

1. **Never attribute info without verification** against at least one identity anchor
2. **Document "NOT this person"** findings explicitly (like known associates in a different city)
3. **When in doubt, say so** — "Possibly the same person, but unconfirmed" > wrong attribution
4. **Ask the user** if a specific detail would help disambiguate (e.g., "Do you know his middle name?")

## Creative Techniques

- **Reverse email search:** Google the email address in quotes
- **Phone number OSINT:** Search phone number in quotes — sometimes hits social profiles, business listings
- **Address history → neighbor data:** Clustrmaps and Spokeo show neighbors, which can reveal family members
- **Employer press releases:** Companies announce hires/promotions — these often include career bio
- **State government bid documents:** RFPs/contracts list company reps with direct phone + email (found friend's work phone this way)
- **Google cached pages:** `cache:url` for pages that have been taken down
- **Wayback Machine:** `web_fetch https://web.archive.org/web/*/example.com` for historical snapshots
- **Cross-reference Zillow usernames:** Zillow profile usernames sometimes match other platforms

## Ask When Useful

If you hit a wall or need to disambiguate, ask the user for:
- Middle name or initial
- Approximate age or birth year
- Known employers (current or past)
- Known cities they've lived in
- Relationship to the user (helps find via family connections)
- Any social media handles they know of

## Privacy & Ethics

- Only use **publicly available** information
- Don't fabricate or speculate — report what you find with confidence levels
- Mark unverified leads clearly
- This is for personal/family use — not for stalking, harassment, or FCRA-covered decisions

## [Additional Markdown]

### references/court-systems.md

# Florida Court Systems — Quick Reference

## County Clerk Portals (Civil, Criminal, Traffic, Family)

| County | URL | Notes |
|--------|-----|-------|
| Palm Beach | https://applications.mypalmbeachclerk.com/eCaseView/ | JS-rendered, use browser |
| Example County | https://www.example-clerk.org/Web2/CaseSearch/ | Partial web_fetch support |
| Miami-Dade | https://www2.miami-dadeclerk.com/ocs/ | JS-rendered |
| Orange (Orlando) | https://myeclerk.myorangeclerk.com/Cases/Search | JS-rendered |
| Hillsborough (Tampa) | https://pubrec10.hillsclerk.com/ords/f?p=710 | Works with web_fetch sometimes |
| Duval (Jacksonville) | https://core.duvalclerk.com/CoreCms/CaseSearch | JS-rendered |

## Statewide Resources

- **FL Courts directory:** https://www.flcourts.gov/
- **FL Clerk of Courts (all 67 counties):** https://www.flclerks.com/page/FindAClerk
- **FL DOC inmate search:** http://www.dc.state.fl.us/offendersearch/
- **FDLE sex offender search:** https://offender.fdle.state.fl.us/offender/

## Virginia Court Systems

| Court | URL | Notes |
|-------|-----|-------|
| General District | https://eapps.courts.state.va.us/gdcourts/ | Redirect loops, use browser |
| Circuit Court | https://eapps.courts.state.va.us/cjisWeb/ | Better web_fetch support |
| Supreme Court opinions | https://www.vacourts.gov/ | Searchable |

## Federal Courts

| Resource | URL | Cost | Notes |
|----------|-----|------|-------|
| PACER | https://pacer.uscourts.gov | $0.10/pg (free <$30/qtr) | All federal courts |
| PACER Case Locator | https://pcl.uscourts.gov/pcl/ | Free | Cross-court name search |
| CourtListener | https://www.courtlistener.com | Free | RECAP archive + opinions |
| JudyRecords | https://www.judyrecords.com | Free | 760M+ cases, JS-rendered |

## Traffic & Parking (Hard to Find Online)

Most traffic citations and parking tickets are handled at the county clerk level.
They're often in the same system as civil/criminal cases but under "Traffic" case type.

- **FL DHSMV driving record:** https://services.flhsmv.gov/DLCheck/ (requires DL# or full SSN)
- **Parking:** Usually city-level, not county. Check:
  - City of [X] parking violations
  - Municipal court records
  - Red light camera violations (separate system per city)

## Tips

1. Most FL county portals are **JS-rendered** — web_fetch won't work. Use browser tool.
2. Search by **last name first** — many systems want "SMITH, JOHN" format.
3. Traffic cases are often coded as "CT" (County Traffic) or "MO" (Municipal Ordinance).
4. **Expunged/sealed records** won't appear in public searches.
5. **Juvenile records** are always sealed in FL.
6. For historical records (pre-2000), you may need to call the clerk's office directly.

### references/osint-resources.md

# People Search & OSINT Resources

## Free Services (Actually Useful)

### TruePeopleSearch (truepeoplesearch.com)
- **Cost:** Free
- **Data:** Name, age, addresses, phone numbers, relatives, associates
- **Quality:** Good for basic info, addresses are usually current
- **Tip:** Sometimes works with web_fetch, otherwise browser tool

### FastPeopleSearch (fastpeoplesearch.com)
- **Cost:** Free
- **Data:** Similar to TruePeopleSearch
- **Quality:** Good backup when TPS doesn't have results

### ClustrMaps (clustrmaps.com)
- **Cost:** Free previews
- **Data:** Address history, property records, neighbors
- **Tip:** Good for address history and connecting family members via shared addresses

### FEC (fec.gov)
- **Cost:** Free API (DEMO_KEY works, rate-limited)
- **Data:** Political donations with employer, occupation, address
- **Tip:** Use the API script at `scripts/fec-lookup.sh` for structured results
- **Goldmine:** Donations include self-reported employer and occupation — sometimes the ONLY source for career info

### Florida Sunbiz (search.sunbiz.org)
- **Cost:** Free
- **Data:** All FL corporations, LLCs, nonprofits — officers, registered agents, addresses
- **Tip:** Officer search reveals every business a person is affiliated with in FL

### CourtListener (courtlistener.com)
- **Cost:** Free
- **Data:** Federal court opinions + RECAP PACER docket archive
- **Quality:** Comprehensive for federal; state coverage varies

## Paid Services (Sometimes Worth It)

### Spokeo
- **Cost:** $13.95/mo (or per-report)
- **Data:** Deep records — social media profiles, dating profiles, Amazon wishlists, etc.
- **Quality:** Mixes up people with same name constantly. Verify everything.

### BeenVerified
- **Cost:** $26.89/mo
- **Data:** Background checks, criminal records, property, vehicles
- **Quality:** More thorough than free options

### Intelius
- **Cost:** Per-report pricing
- **Data:** Criminal records, financial, professional licenses
- **Quality:** Good for professional license verification

## Reverse Lookup Tools

### Phone Number
1. Google the number in quotes: `"555-123-4567"`
2. TruePeopleSearch reverse phone
3. Spokeo reverse phone (paid)
4. CallerID apps (Hiya, TrueCaller) — sometimes cached data appears in web results

### Email Address
1. Google the email in quotes: `"john_doe@example.com"`
2. Hunter.io — shows email patterns for companies
3. Have I Been Pwned (haveibeenpwned.com) — shows if email was in breaches (doesn't reveal data, just breach names)
4. Gravatar — `https://www.gravatar.com/[md5hash]` — sometimes has profile photo + bio

### Address
1. Property appraiser (county-specific)
2. Zillow/Redfin/Realtor.com — shows ownership history, sale prices
3. Google Maps Street View — visual confirmation
4. ClustrMaps — who else has lived there

## Social Media OSINT

### Username Enumeration
If you find one username, check it across platforms:
- `https://twitter.com/[username]`
- `https://instagram.com/[username]`
- `https://github.com/[username]`
- `https://reddit.com/user/[username]`
- `https://linkedin.com/in/[username]`

### Photo Reverse Search
- Google Images reverse search
- TinEye (tineye.com)
- Yandex Images (often better than Google for faces)

### Archived Content
- Wayback Machine: `https://web.archive.org/web/*/[url]`
- Google Cache: `cache:[url]`
- Archive.today: `https://archive.ph/[url]`

## Pro Tips

1. **State bid documents** are goldmines — government RFPs list company reps with direct phone/email
2. **University/school donor pages** often list people who don't appear anywhere else online
3. **Wedding registries** (The Knot, Zola) can reveal partner names and dates
4. **Marathon/race results** — many runners use real names, reveal age and city
5. **Fishing/hunting license databases** — some states make these public
6. **Voter registration** — FL voter rolls are public (request from Supervisor of Elections)
7. **Professional licenses** — FL DBPR (myfloridalicense.com) for RE agents, contractors, etc.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tag-assistant",
  "slug": "pi",
  "displayName": "People Investigation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771341189091,
    "commit": "https://github.com/openclaw/skills/commit/ec75e4c15b9307d06dc23450cdfb4a36588f359f"
  },
  "history": []
}
```

### scripts/fec-lookup.sh

```shell
#!/usr/bin/env bash
# Search FEC individual contributions (political donations)
# Usage: fec-lookup.sh "First Last" [STATE]
# Example: fec-lookup.sh "John Smith" FL

set -euo pipefail

NAME="${1:?Usage: fec-lookup.sh \"First Last\" [STATE]}"
STATE="${2:-}"

BASE="https://api.open.fec.gov/v1/schedules/schedule_a/"
# FEC API key (demo key, rate-limited but functional)
API_KEY="DEMO_KEY"

PARAMS="contributor_name=${NAME// /+}&sort=-contribution_receipt_date&per_page=20&api_key=${API_KEY}"
[ -n "$STATE" ] && PARAMS="${PARAMS}&contributor_state=${STATE}"

URL="${BASE}?${PARAMS}"

echo "Searching FEC contributions for: $NAME ${STATE:+(state: $STATE)}"
echo "URL: $URL"
echo "---"

RESPONSE=$(curl -s "$URL")

COUNT=$(echo "$RESPONSE" | jq -r '.pagination.count // 0')
echo "Total results: $COUNT"
echo ""

if [ "$COUNT" = "0" ]; then
    echo "No political contributions found."
    exit 0
fi

echo "$RESPONSE" | jq -r '.results[] | "Date: \(.contribution_receipt_date) | Amount: $\(.contribution_receipt_amount) | To: \(.committee.name // "Unknown") | City: \(.contributor_city // "?"), \(.contributor_state // "?") | Employer: \(.contributor_employer // "N/A") | Occupation: \(.contributor_occupation // "N/A")"'
```

### scripts/people-search.sh

```shell
#!/usr/bin/env bash
# Quick people search across multiple free aggregators
# Usage: people-search.sh "First Last" [State] [City]
# Example: people-search.sh "John Smith" FL Miami

set -euo pipefail

NAME="${1:?Usage: people-search.sh \"First Last\" [State] [City]}"
STATE="${2:-}"
CITY="${3:-}"

FIRST=$(echo "$NAME" | awk '{print $1}')
LAST=$(echo "$NAME" | awk '{print $NF}')

echo "=== People Search: $NAME ==="
echo ""

# TruePeopleSearch (actually free, good results)
TPS_URL="https://www.truepeoplesearch.com/results?name=${FIRST}%20${LAST}"
[ -n "$STATE" ] && TPS_URL="${TPS_URL}&citystatezip=${CITY:+${CITY}%20}${STATE}"
echo "🔍 TruePeopleSearch: $TPS_URL"

# FastPeopleSearch (free)
FPS_URL="https://www.fastpeoplesearch.com/name/${FIRST}-${LAST}"
[ -n "$STATE" ] && FPS_URL="${FPS_URL}_${STATE}"
echo "🔍 FastPeopleSearch: $FPS_URL"

# Spokeo
SPOKEO_URL="https://www.spokeo.com/${FIRST}-${LAST}"
[ -n "$STATE" ] && SPOKEO_URL="${SPOKEO_URL}/${STATE}"
[ -n "$CITY" ] && SPOKEO_URL="${SPOKEO_URL}/${CITY}"
echo "🔍 Spokeo: $SPOKEO_URL"

# WhitePages
WP_URL="https://www.whitepages.com/name/${FIRST}-${LAST}"
[ -n "$STATE" ] && WP_URL="${WP_URL}/${STATE}"
echo "🔍 WhitePages: $WP_URL"

# ClustrMaps
CM_URL="https://clustrmaps.com/persons/${FIRST}-${LAST}"
echo "🔍 ClustrMaps: $CM_URL"

# CourtListener (federal courts)
CL_URL="https://www.courtlistener.com/?q=%22${FIRST}+${LAST}%22&type=r"
echo "🔍 CourtListener: $CL_URL"

# FEC (political donations)
FEC_URL="https://www.fec.gov/data/receipts/individual-contributions/?contributor_name=${FIRST}+${LAST}"
[ -n "$STATE" ] && FEC_URL="${FEC_URL}&contributor_state=${STATE}"
echo "🔍 FEC Contributions: $FEC_URL"

echo ""
echo "Note: Most of these are JS-rendered. Use browser tool or web_search"
echo "with site: operator for best results. TruePeopleSearch often works"
echo "with web_fetch for basic info."
```

### scripts/sunbiz-officer.sh

```shell
#!/usr/bin/env bash
# Search Florida Sunbiz for corporations/LLCs by officer name
# Usage: sunbiz-officer.sh "First Last"
# Example: sunbiz-officer.sh "John Smith"

set -euo pipefail

NAME="${1:?Usage: sunbiz-officer.sh \"First Last\"}"

# Sunbiz search URL (returns HTML, needs parsing)
# Note: This URL pattern works for officer/RA name search
FIRST=$(echo "$NAME" | awk '{print $1}')
LAST=$(echo "$NAME" | awk '{print $NF}')

echo "Searching Florida Sunbiz for officer: $NAME"
echo "---"

# Try the direct search URL
URL="https://search.sunbiz.org/Inquiry/CorporationSearch/SearchByOfficerRA?SearchTerm=${LAST}+${FIRST}&SearchType=Officer"
echo "URL: $URL"
echo ""
echo "Note: Sunbiz is JS-rendered. If web_fetch returns empty results,"
echo "use the browser tool (profile=openclaw) to navigate to:"
echo "  https://search.sunbiz.org/Inquiry/CorporationSearch/SearchByOfficerRA"
echo "Then search for: $LAST $FIRST"
echo ""

# Attempt fetch (may not render JS)
curl -sL "$URL" | grep -oP '(?<=<a href="/Inquiry/CorporationSearch/SearchResultDetail\?)[^"]+' | head -20 || echo "No results via curl (site may require JS rendering)"
```

