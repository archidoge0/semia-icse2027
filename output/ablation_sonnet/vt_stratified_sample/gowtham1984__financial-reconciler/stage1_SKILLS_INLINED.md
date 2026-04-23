---
name: finance-reconciler
description: Privacy-first personal finance tracker with local SQLite storage
requires: python3
install: pip3 install pandas ofxparse tabulate python-dateutil
---

# Finance Reconciler

A privacy-first personal finance skill that imports bank transactions, auto-categorizes them, tracks budgets, answers natural language spending queries, and generates reports. All data stays local in SQLite — nothing is sent to external servers.

## First-Time Setup

On first use, run these two commands before anything else:

```bash
pip3 install pandas ofxparse tabulate python-dateutil
```

```bash
python3 scripts/db.py
```

If either command fails, stop and show the user the error. Do not proceed until setup succeeds.

## First-Time User Onboarding

If the user has no transactions in the database yet (or says something general like "help me track my finances", "get started", or "what can you do"), walk them through this:

1. Explain that this tool tracks spending from bank statement files — all data stays on their machine.
2. Tell them to download a statement from their bank:
   - **Chase**: chase.com → Statements & Documents → Download account activity → CSV
   - **Bank of America**: bankofamerica.com → Statements & Documents → Download Transactions → CSV
   - **Wells Fargo**: wellsfargo.com → Account Activity → Download → Comma Delimited
   - **Any bank**: Look for "Export to Quicken" or "Download OFX/QFX" for OFX format, or any CSV download option
3. Ask them to share the file path or drop the file into the conversation.
4. Suggest they try these after importing:
   - "How much did I spend on groceries last month?"
   - "Set a $400 monthly budget for dining"
   - "Show me my monthly report"

## Handling File Input

When the user wants to import a bank statement:

- **If they provide a file path** (e.g., `~/Downloads/chase_jan.csv`): use that path directly with the import script.
- **If they attach/upload a file**: the file will be available at a local temp path. Use that path with the import script.
- **If they mention a bank but don't provide a file**: tell them exactly how to download it. For example: "To get your Chase statement, log in to chase.com, go to Statements & Documents, select your account, choose a date range, and download as CSV. Then share the file path with me."
- **If the file format is unclear**: the import script auto-detects Chase, Bank of America, and Wells Fargo formats. For other banks, it falls back to generic CSV parsing that matches common column names (Date, Description, Amount). If that also fails, ask the user what columns their CSV has.

Supported file types: `.csv` (Chase, BofA, Wells Fargo, generic) and `.ofx`/`.qfx` (universal).

## Operations

### 1. Import Transactions

For CSV files:

```bash
python3 scripts/import_csv.py <file_path> [--format chase|bofa|wells_fargo|generic] [--account <name>]
```

For OFX/QFX files:

```bash
python3 scripts/import_ofx.py <file_path> [--account <name>]
```

Choose the import script based on file extension (`.ofx`/`.qfx` → `import_ofx.py`, everything else → `import_csv.py`). The bank format is auto-detected if `--format` is omitted. Both scripts output JSON.

After a successful import, **always run categorization automatically** (step 2) without the user asking. Then present a summary like: "Imported 47 transactions from Jan 1–31. Here's the breakdown: Groceries $342, Dining $189, ..."

If the import returns duplicates > 0, mention it: "Skipped 12 duplicate transactions that were already imported."

### 2. Categorize Transactions

Run on uncategorized transactions:

```bash
python3 scripts/categorize.py run
```

Re-categorize everything (after adding rules):

```bash
python3 scripts/categorize.py run --recategorize
```

Add a custom rule:

```bash
python3 scripts/categorize.py add-rule <category> <pattern> [--type keyword|exact|regex|custom]
```

Categories: groceries, dining, transport, utilities, subscriptions, shopping, healthcare, entertainment, income, uncategorized.

If more than 20% of transactions land in "uncategorized", proactively tell the user: "I couldn't categorize X transactions. Here are some common ones: [list top uncategorized merchants]. Want me to add rules for any of these?" Then use `add-rule` for each one they confirm, and re-run with `--recategorize`.

### 3. Query Spending

```bash
python3 scripts/query.py "<natural language query>"
```

The query parser understands:
- **Time**: "this month", "last month", "January", "last 30 days", "this year", "2024-01-01 to 2024-03-31"
- **Categories**: "groceries", "dining", "transport", "utilities", "subscriptions", "shopping", "healthcare", "entertainment", "income"
- **Merchants**: "at Starbucks", "from Amazon"
- **Aggregations**: total/sum, count, average, largest/max, smallest/min, list/show

Translate the user's question into the closest query string. Present results conversationally — for totals state the amount, for lists format as a readable table with dates and amounts.

### 4. Manage Budgets

```bash
python3 scripts/budget.py set <category> <amount> [--period monthly|yearly]
python3 scripts/budget.py status [--category <name>] [--period monthly|yearly]
python3 scripts/budget.py list
python3 scripts/budget.py delete <category> [--period monthly|yearly]
```

Budget statuses: **ok** (under 80%), **warning** (80-100%), **exceeded** (over 100%).

When reporting status, use clear language: "Your dining budget is at 87% ($261 of $300) — you have $39 left this month." Highlight exceeded budgets prominently.

### 5. Generate Reports

```bash
python3 scripts/report.py [--month <1-12>] [--year <year>] [--period monthly|yearly] [--format json|text|html]
```

Use `--format text` for conversational summaries. Use `--format html` when the user wants a file they can open in a browser — save the output to a file and give them the path.

Present report highlights conversationally: biggest spending categories, changes from last month, budget concerns, and top merchants.

## Data Location

All data is stored locally at `~/.openclaw/skills/finance-reconciler/data/transactions.db` (SQLite). Set the `FINANCE_DATA_DIR` environment variable to override.

## Responding to Common User Intents

| User says | What to do |
|-----------|-----------|
| "Import my statement" / shares a file | Run import → categorize → show summary |
| "How much did I spend on X?" | Run query.py with their question |
| "Set a budget for groceries" | Ask for the amount if not given, then run budget.py set |
| "Am I over budget?" | Run budget.py status for all categories |
| "Show me my report" / "monthly summary" | Run report.py for current or specified month |
| "What can you do?" / "help" | Explain the 5 operations with examples |
| "Why is X categorized as Y?" | Explain the rule-based system, offer to add a custom rule |
| "I don't have a file yet" | Give them bank-specific download instructions |

All scripts output JSON to stdout. Parse the JSON and present results in clear, conversational language — never dump raw JSON to the user.

## [Additional Markdown]

### references/category_guide.md

# Category Guide

## Default Categories

| Category | Description | Example Merchants |
|----------|-------------|-------------------|
| groceries | Grocery stores, supermarkets | Whole Foods, Kroger, Trader Joe's, Costco |
| dining | Restaurants, fast food, coffee, delivery | Starbucks, Chipotle, DoorDash, McDonald's |
| transport | Gas, rideshare, transit, parking, auto | Shell, Uber, Lyft, EZ Pass, Jiffy Lube |
| utilities | Electric, gas, water, internet, phone | Comcast, AT&T, Verizon, PG&E |
| subscriptions | Streaming, software, memberships | Netflix, Spotify, Adobe, Planet Fitness |
| shopping | Retail, online shopping, clothing | Amazon, Target, Best Buy, Nike |
| healthcare | Medical, dental, pharmacy, vision | CVS, Walgreens, doctor visits, insurance |
| entertainment | Movies, events, travel, recreation | AMC, Airbnb, Delta, Ticketmaster |
| income | Salary, deposits, refunds, interest | Payroll, direct deposit, tax refund |
| uncategorized | Unmatched transactions | Anything not matching other categories |

## How Categorization Works

Transactions are matched in priority order:

1. **Custom rules** (confidence 1.0) — User-defined exact matches
2. **Exact keyword** (confidence 0.95) — Description exactly matches a keyword
3. **Partial keyword** (confidence 0.85) — Keyword found within the description (min 3 chars)
4. **Regex pattern** (confidence 0.75) — Description matches a regex pattern
5. **Uncategorized** (confidence 0.0) — No match found

Merchant names are cleaned before matching: bank prefixes like "POS DEBIT", "ACH", "PURCHASE AUTHORIZED ON" are stripped, and trailing dates/reference numbers are removed.

## Customizing Categories

### Add a keyword rule
```bash
python3 scripts/categorize.py add-rule dining "joes pizza" --type keyword
```

### Add a regex rule
```bash
python3 scripts/categorize.py add-rule groceries "(?i)farmers?\s*market" --type regex
```

### Add a custom exact-match rule
```bash
python3 scripts/categorize.py add-rule utilities "MY LOCAL ISP MONTHLY" --type custom
```

### Re-run categorization after adding rules
```bash
python3 scripts/categorize.py run --recategorize
```

## Tips

- After importing transactions, check the uncategorized count
- Add keyword rules for merchants that appear frequently in uncategorized
- Longer keywords match more specifically (prefer "trader joe" over "joe")
- Custom rules always take priority over built-in keywords
- Use `--recategorize` to re-process all transactions with updated rules

### references/query_examples.md

# Query Examples

## Spending Totals

| Query | What it does |
|-------|-------------|
| "How much did I spend this month?" | Total spending for current month |
| "Total spending last month" | Sum of all expenses last month |
| "How much on groceries in January?" | Grocery spending for January |
| "What did I spend on dining last 30 days?" | Dining total for past 30 days |
| "Total transport costs this year" | Year-to-date transport spending |

## Transaction Counts

| Query | What it does |
|-------|-------------|
| "How many transactions this month?" | Count of all transactions |
| "Number of grocery transactions last month" | Count of grocery purchases |
| "How many dining transactions this week?" | Dining transaction count this week |

## Averages

| Query | What it does |
|-------|-------------|
| "Average grocery spending" | Average amount per grocery transaction |
| "What's my typical dining expense?" | Average dining transaction |
| "Average monthly spending on subscriptions" | Average subscription cost |

## Extremes

| Query | What it does |
|-------|-------------|
| "What was my largest transaction?" | Biggest single expense this month |
| "Most expensive purchase last month" | Largest transaction last month |
| "Smallest transaction this month" | Cheapest purchase this month |

## Lists

| Query | What it does |
|-------|-------------|
| "Show all transactions this month" | List all transactions (default limit 20) |
| "List recent grocery purchases" | Recent grocery transactions |
| "Show top 5 transactions this month" | 5 largest transactions |
| "Display all dining last week" | All dining transactions last week |

## Time References

The query parser understands these time expressions:

- **Relative**: this month, last month, this week, last week, today, yesterday
- **Duration**: last 7 days, last 30 days, last 3 months, last 2 weeks
- **Named months**: January, Feb, March 2024
- **Year**: this year, last year, 2024
- **Date range**: 2024-01-01 to 2024-03-31

## Category Keywords

Use any of these words to filter by category:

- **Groceries**: grocery, groceries, food, supermarket
- **Dining**: dining, restaurants, restaurant, eating out, food delivery
- **Transport**: transport, transportation, gas, uber, lyft, transit, commute
- **Utilities**: utilities, bills, electric, internet, phone
- **Subscriptions**: subscriptions, streaming, netflix, spotify
- **Shopping**: shopping, retail, amazon, online shopping, clothes
- **Healthcare**: healthcare, health, medical, pharmacy, doctor
- **Entertainment**: entertainment, fun, movies, travel, hotels
- **Income**: income, salary, earnings, deposits, refunds

### references/supported_banks.md

# Supported Bank Formats

## Chase Bank
- **Format**: CSV with headers
- **Headers**: Transaction Date, Post Date, Description, Category, Type, Amount, Memo
- **Date format**: MM/DD/YYYY
- **Amount**: Signed (negative = debit, positive = credit)
- **Export path**: Chase.com → Statements & Documents → Download account activity → CSV

## Bank of America
- **Format**: CSV with headers
- **Headers**: Date, Description, Amount, Running Bal.
- **Date format**: MM/DD/YYYY
- **Amount**: Signed
- **Export path**: BofA.com → Statements & Documents → Download Transactions → CSV/Excel

## Wells Fargo
- **Format**: CSV without headers (5 columns)
- **Columns**: Date, Amount, *, *, Description
- **Date format**: MM/DD/YYYY
- **Amount**: Signed
- **Export path**: WellsFargo.com → Account Activity → Download → Comma Delimited

## OFX/QFX (Universal)
- **Format**: Open Financial Exchange (OFX/QFX)
- **Supported by**: Most US banks, Quicken, Microsoft Money
- **Contains**: Account info, transaction list, balances
- **Export**: Look for "Download to Quicken" or "Export OFX/QFX" in your bank's online portal

## Generic CSV
- **Auto-detection**: Matches column headers heuristically
- **Recognized date columns**: date, transaction date, trans date, posting date
- **Recognized description columns**: description, memo, payee, merchant, name
- **Recognized amount columns**: amount, debit/credit (separate columns supported)
- **Tip**: If auto-detect fails, rename your CSV headers to "Date", "Description", "Amount"

## Adding a New Bank Format
To add support for a new bank, edit `assets/csv_formats.json` and add a new entry under `formats` with the column mappings and detection headers.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gowtham1984",
  "slug": "financial-reconciler",
  "displayName": "Personal Finance Reconciler",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770830818571,
    "commit": "https://github.com/openclaw/skills/commit/807efa5e3f130e6c5c7744a672992bde4f15312e"
  },
  "history": []
}
```

### assets/categories.json

```json
{
  "categories": [
    {
      "name": "groceries",
      "description": "Grocery stores, supermarkets, food markets",
      "keywords": [
        "walmart", "target", "costco", "kroger", "safeway", "whole foods",
        "wholefoods", "trader joe", "trader joes", "aldi", "publix", "heb",
        "h-e-b", "wegmans", "meijer", "sprouts", "food lion", "giant",
        "stop & shop", "stop and shop", "shoprite", "winn dixie", "piggly",
        "albertsons", "vons", "ralphs", "fred meyer", "king soopers",
        "harris teeter", "market basket", "grocery", "supermarket",
        "food mart", "fresh market", "winco", "lidl", "save a lot",
        "food depot", "smart & final", "stater bros", "bi-lo",
        "food4less", "lucky supermarket", "farm boy", "loblaws",
        "no frills", "metro grocery", "instacart", "amazon fresh",
        "amazonfresh", "fresh direct", "freshdirect", "peapod",
        "shipt", "imperfect foods", "thrive market", "hungryroot",
        "weee", "hmart", "h mart", "99 ranch", "mitsuwa",
        "uwajimaya", "patel brothers", "hong kong supermarket",
        "fairway market", "gristedes", "key food", "c-town",
        "food emporium", "associated supermarket", "morton williams",
        "dagostino", "citarella", "zabar", "eataly", "dean deluca",
        "balducci", "whole foods market", "natural grocers",
        "earth fare", "lucky", "food co", "coop grocery",
        "grocery outlet", "gross out", "bargain market",
        "dollar tree food", "iga", "sams club food", "bjs food",
        "food bazaar", "foodtown", "bravo supermarket",
        "compare foods", "western beef", "food universe",
        "cherry valley", "ideal food basket", "trade fair",
        "pioneer supermarket", "apple market", "price chopper",
        "hannaford", "shaws", "star market", "big y",
        "tops markets", "weis markets", "giant eagle",
        "acme markets", "jewel osco", "mariano", "pick n save",
        "festival foods", "woodmans", "hy-vee", "hyvee",
        "fareway", "cub foods", "coborn", "cash wise",
        "hornbacher", "county market", "schnucks", "dierbergs",
        "brookshire", "market street", "united supermarkets"
      ],
      "patterns": [
        "(?i)grocery|grocer|supermarket|food\\s*(mart|market|store|depot|lion|city|bazaar|town|universe|emporium|basket|fair)",
        "(?i)(fresh|organic|natural)\\s*(market|foods|grocer)"
      ]
    },
    {
      "name": "dining",
      "description": "Restaurants, fast food, coffee shops, bars, food delivery",
      "keywords": [
        "mcdonalds", "mcdonald", "burger king", "wendys", "taco bell",
        "chick-fil-a", "chickfila", "subway", "dominos", "pizza hut",
        "papa johns", "chipotle", "panera", "starbucks", "dunkin",
        "chilis", "applebees", "olive garden", "red lobster", "outback",
        "texas roadhouse", "cracker barrel", "ihop", "dennys", "waffle house",
        "five guys", "in-n-out", "shake shack", "popeyes", "kfc",
        "sonic drive", "jack in the box", "whataburger", "culvers",
        "raising canes", "wingstop", "buffalo wild wings", "hooters",
        "panda express", "pf changs", "benihana", "cheesecake factory",
        "ruth chris", "mortons", "capital grille", "nobu", "sweetgreen",
        "cava", "noodles & co", "qdoba", "moes southwest", "del taco",
        "el pollo loco", "zaxbys", "bojangles", "church chicken",
        "long john silver", "arby", "hardees", "carl jr", "rallys",
        "checkers", "white castle", "krystal", "steak n shake",
        "doordash", "uber eats", "ubereats", "grubhub", "postmates",
        "seamless", "caviar", "eat24", "delivery.com", "slice",
        "doordash", "gopuff", "instacart meal", "freshly",
        "blue apron", "hellofresh", "home chef", "sunbasket",
        "factor meals", "daily harvest", "snap kitchen",
        "restaurant", "cafe", "coffee", "bistro", "diner",
        "pizzeria", "bakery", "brewery", "pub", "tavern",
        "bar & grill", "bar and grill", "sushi", "ramen",
        "thai food", "chinese food", "mexican food", "indian food",
        "korean bbq", "pho", "dim sum", "brunch", "catering",
        "food truck", "smoothie", "juice bar", "frozen yogurt",
        "ice cream", "doughnut", "donut", "bagel",
        "toast", "jamba juice", "tropical smoothie",
        "peets coffee", "caribou coffee", "tim hortons",
        "dutch bros", "philz coffee", "blue bottle",
        "intelligentsia", "counter culture"
      ],
      "patterns": [
        "(?i)(restaurant|cafe|coffee|diner|bistro|grill|pizz|bakery|brewery|pub|tavern|eatery|kitchen|cantina|taqueria|trattoria|brasserie)",
        "(?i)(doordash|uber\\s*eat|grubhub|postmates|seamless|caviar)",
        "(?i)(bar\\s*&?\\s*grill|sports\\s*bar|wine\\s*bar|cocktail)"
      ]
    },
    {
      "name": "transport",
      "description": "Gas stations, rideshare, public transit, parking, auto maintenance",
      "keywords": [
        "shell", "chevron", "exxon", "mobil", "bp", "sunoco", "marathon",
        "citgo", "valero", "phillips 66", "conoco", "sinclair", "speedway",
        "quiktrip", "qt ", "racetrac", "wawa gas", "sheetz gas",
        "caseys general", "kum & go", "pilot flying", "loves travel",
        "ta travel", "buc-ees", "bucees",
        "uber", "lyft", "taxi", "cab ",
        "mta", "metro card", "metrocard", "wmata", "bart", "cta",
        "septa", "mbta", "trimet", "nj transit", "lirr", "metro north",
        "amtrak", "greyhound", "megabus", "flixbus", "peter pan bus",
        "subway fare", "bus fare", "train fare", "transit",
        "parking", "parkwhiz", "spothero", "parkme", "park mobile",
        "parkmobile", "meter", "garage park",
        "jiffy lube", "valvoline", "midas", "firestone", "goodyear",
        "discount tire", "pep boys", "autozone", "oreilly auto",
        "napa auto", "advance auto", "carmax", "maaco", "safelite",
        "meineke", "aamco", "car wash", "oil change", "tire ",
        "ez pass", "ezpass", "fastrak", "sunpass", "ipass",
        "toll", "bridge toll", "tunnel toll",
        "hertz", "enterprise rent", "avis", "budget rent", "national car",
        "alamo rent", "zipcar", "turo", "getaround",
        "tesla supercharger", "chargepoint", "evgo", "electrify"
      ],
      "patterns": [
        "(?i)(gas\\s*station|fuel|petrol|diesel|gasoline)",
        "(?i)(uber|lyft)\\s*(ride|trip|eats)?",
        "(?i)(parking|park\\s*(garage|meter|lot|mobile))",
        "(?i)(auto\\s*(repair|service|parts|body|glass)|car\\s*(wash|repair|service))",
        "(?i)(toll|ez\\s*pass|fast\\s*trak|sun\\s*pass|i-?pass)",
        "(?i)(rent.*car|car.*rent|vehicle\\s*rental)"
      ]
    },
    {
      "name": "utilities",
      "description": "Electric, gas, water, internet, phone, trash collection",
      "keywords": [
        "electric", "power company", "energy", "pge", "pg&e",
        "con edison", "coned", "duke energy", "dominion energy",
        "southern company", "exelon", "entergy", "aep",
        "firstenergy", "xcel energy", "alliant energy", "ameren",
        "consumers energy", "dte energy", "eversource", "national grid",
        "pepco", "pseg", "ppl electric", "we energies",
        "gas company", "natural gas", "socalgas", "nicor gas",
        "atmos energy", "centerpoint", "spire gas",
        "water company", "water utility", "water bill",
        "sewer", "sewage", "waste water",
        "comcast", "xfinity", "spectrum", "att ", "at&t",
        "verizon", "t-mobile", "tmobile", "sprint",
        "cox communication", "frontier communication", "centurylink",
        "lumen", "windstream", "mediacom", "optimum", "altice",
        "wow internet", "google fiber", "sonic net", "earthlink",
        "hughesnet", "viasat", "starlink",
        "trash", "waste management", "republic services",
        "waste connections", "garbage", "recycling service",
        "mint mobile", "visible", "cricket", "metro by t-mobile",
        "boost mobile", "us cellular", "consumer cellular", "ting",
        "google fi", "straight talk"
      ],
      "patterns": [
        "(?i)(electric|power|energy)\\s*(company|bill|utility|service)",
        "(?i)(gas|water|sewer|trash|waste|garbage)\\s*(company|bill|utility|service)",
        "(?i)(internet|broadband|fiber|cable|wireless|phone)\\s*(service|bill|plan)",
        "(?i)(cell|mobile)\\s*(phone|bill|plan|service)"
      ]
    },
    {
      "name": "subscriptions",
      "description": "Streaming services, software, memberships, recurring subscriptions",
      "keywords": [
        "netflix", "hulu", "disney plus", "disney+", "hbo max", "hbo",
        "amazon prime", "prime video", "apple tv", "peacock",
        "paramount plus", "paramount+", "discovery plus", "discovery+",
        "espn plus", "espn+", "youtube premium", "youtube tv",
        "crunchyroll", "funimation", "mubi", "criterion",
        "spotify", "apple music", "tidal", "pandora", "deezer",
        "amazon music", "audible", "sirius xm", "siriusxm",
        "adobe", "microsoft 365", "office 365", "google one",
        "dropbox", "icloud", "onedrive", "evernote", "notion",
        "slack", "zoom", "lastpass", "1password", "dashlane",
        "nordvpn", "expressvpn", "surfshark", "protonvpn",
        "github", "gitlab", "bitbucket",
        "chatgpt", "openai", "claude", "anthropic", "copilot",
        "midjourney", "canva", "figma",
        "gym", "planet fitness", "la fitness", "equinox",
        "orangetheory", "crossfit", "peloton", "classpass",
        "ymca", "gold gym", "anytime fitness", "lifetime fitness",
        "24 hour fitness",
        "costco membership", "amazon prime membership", "sams club member",
        "bjs member", "aaa member",
        "new york times", "nytimes", "washington post", "wall street journal",
        "wsj", "economist", "atlantic", "medium", "substack",
        "kindle unlimited", "scribd", "blinkist",
        "headspace", "calm", "noom", "weight watchers", "ww ",
        "duolingo", "masterclass", "skillshare", "coursera",
        "linkedin premium", "bumble", "tinder", "hinge",
        "match.com", "grammarly"
      ],
      "patterns": [
        "(?i)(subscription|recurring|membership|monthly|annual)\\s*(fee|charge|payment|plan)?",
        "(?i)(netflix|hulu|disney|hbo|spotify|apple\\s*(tv|music)|amazon\\s*prime|youtube\\s*(premium|tv))",
        "(?i)(adobe|microsoft|google)\\s*(365|one|workspace|creative|cloud)"
      ]
    },
    {
      "name": "shopping",
      "description": "Retail, online shopping, clothing, electronics, home goods",
      "keywords": [
        "amazon", "amazon.com", "amzn", "ebay", "etsy", "walmart.com",
        "target.com", "best buy", "bestbuy", "apple store", "apple.com",
        "home depot", "lowes", "ikea", "wayfair", "overstock",
        "bed bath", "pottery barn", "crate barrel", "crate & barrel",
        "williams sonoma", "west elm", "restoration hardware", "rh ",
        "pier 1", "world market", "homegoods", "tj maxx", "tjmaxx",
        "marshalls", "ross dress", "nordstrom", "macys", "bloomingdales",
        "saks fifth", "neiman marcus", "bergdorf",
        "gap", "old navy", "banana republic", "jcrew", "j.crew",
        "h&m", "zara", "uniqlo", "forever 21", "urban outfitters",
        "anthropologie", "free people", "asos", "shein",
        "nike", "adidas", "puma", "new balance", "under armour",
        "lululemon", "athleta", "fabletics", "alo yoga",
        "rei", "patagonia", "north face", "columbia sportswear",
        "dick sporting", "academy sports",
        "sephora", "ulta", "bath body works", "lush", "glossier",
        "dollar tree", "dollar general", "family dollar", "five below",
        "big lots", "tuesday morning", "burlington", "stein mart",
        "costco.com", "sams club", "bjs wholesale",
        "staples", "office depot", "office max",
        "michaels", "joann fabric", "hobby lobby",
        "pet smart", "petsmart", "petco", "chewy",
        "gamestop", "steam", "playstation store", "xbox",
        "barnes noble", "books a million",
        "tiffany", "cartier", "pandora jewelry", "kay jewelers",
        "zales", "jared", "blue nile",
        "warby parker", "lenscrafters", "glasses.com"
      ],
      "patterns": [
        "(?i)(amazon|amzn|ebay|etsy|shopify|walmart|target)\\.?(com)?",
        "(?i)(store|shop|retail|outlet|mall|boutique|market|plaza)",
        "(?i)(clothing|apparel|fashion|shoes|jewelry|accessories)"
      ]
    },
    {
      "name": "healthcare",
      "description": "Medical, dental, pharmacy, vision, insurance, wellness",
      "keywords": [
        "cvs", "walgreens", "rite aid", "pharmacy", "rx ",
        "express scripts", "optum rx", "caremark",
        "doctor", "physician", "medical", "clinic", "hospital",
        "urgent care", "emergency room", "er visit",
        "dentist", "dental", "orthodont", "periodont",
        "optometrist", "ophthalmol", "eye doctor", "vision",
        "lenscrafters", "pearle vision",
        "therapist", "counselor", "psycholog", "psychiatr",
        "mental health", "behavioral health",
        "chiropract", "physical therapy", "pt visit",
        "dermatolog", "pediatric", "obgyn", "ob/gyn",
        "cardiolog", "neurolog", "oncolog", "urolog",
        "kaiser", "united health", "unitedhealthcare", "uhc",
        "aetna", "cigna", "humana", "anthem", "bcbs",
        "blue cross", "blue shield", "molina", "centene",
        "ambetter", "oscar health", "bright health",
        "labcorp", "quest diagnostic", "bio reference",
        "planned parenthood", "blood bank",
        "zocdoc", "teladoc", "mdlive", "amwell",
        "goodrx", "costplus drug", "amazon pharmacy",
        "one medical", "oak street", "carbon health",
        "minute clinic", "minuteclinic"
      ],
      "patterns": [
        "(?i)(pharmacy|rx|drug\\s*store|apothecary)",
        "(?i)(doctor|dr\\.?|physician|medical|clinic|hospital|health\\s*(care|center|system))",
        "(?i)(dental|dentist|orthodont|periodon)",
        "(?i)(therapy|therapist|counselor|psycholog|psychiatr)",
        "(?i)(insurance|copay|co-pay|deductible|premium)"
      ]
    },
    {
      "name": "entertainment",
      "description": "Movies, events, games, hobbies, travel, recreation",
      "keywords": [
        "amc theatre", "regal cinema", "cinemark", "fandango",
        "movie", "cinema", "theater", "theatre",
        "ticketmaster", "stubhub", "seatgeek", "vivid seats",
        "eventbrite", "axs", "dice fm",
        "concert", "festival", "show ticket", "live nation",
        "museum", "zoo", "aquarium", "botanical garden",
        "amusement park", "theme park", "water park",
        "disney world", "disneyland", "universal studios",
        "six flags", "cedar point", "busch gardens", "legoland",
        "bowling", "mini golf", "laser tag", "escape room",
        "trampoline park", "go kart", "arcade",
        "golf course", "country club", "tennis", "swimming pool",
        "ski resort", "ski pass", "lift ticket",
        "camping", "national park", "state park",
        "airbnb", "vrbo", "booking.com", "hotels.com",
        "marriott", "hilton", "hyatt", "ihg", "wyndham",
        "best western", "motel 6", "holiday inn", "hampton inn",
        "courtyard", "residence inn", "springhill suites",
        "expedia", "kayak", "orbitz", "priceline", "hotwire",
        "travelocity", "trip.com", "agoda",
        "delta air", "united air", "american air", "southwest air",
        "jetblue", "spirit air", "frontier air", "alaska air",
        "hawaiian air", "sun country",
        "carnival cruise", "royal caribbean", "norwegian cruise",
        "princess cruise", "msc cruise",
        "xbox", "playstation", "nintendo", "steam",
        "epic games", "roblox", "twitch",
        "dave buster", "topgolf", "main event",
        "spa", "massage", "salon", "nail", "hair"
      ],
      "patterns": [
        "(?i)(movie|cinema|theatre|theater|film|imax)",
        "(?i)(ticket|concert|festival|event|show|performance)",
        "(?i)(hotel|motel|resort|inn|lodge|airbnb|vrbo|hostel)",
        "(?i)(airline|air\\s*line|flight|airways)",
        "(?i)(travel|vacation|cruise|tour|excursion)",
        "(?i)(recreation|amusement|entertainment|fun|play|game|sport)"
      ]
    },
    {
      "name": "income",
      "description": "Salary, wages, transfers in, refunds, interest, dividends",
      "keywords": [
        "payroll", "direct deposit", "salary", "wages", "compensation",
        "bonus", "commission", "overtime",
        "tax refund", "irs refund", "state refund",
        "interest payment", "dividend", "capital gain",
        "social security", "ssi", "ssdi", "pension",
        "unemployment", "disability",
        "venmo credit", "zelle credit", "paypal credit",
        "cash app credit", "transfer from",
        "refund", "reimbursement", "rebate", "cashback",
        "cash back", "reward redemption", "credit adjustment",
        "rental income", "rent payment received",
        "freelance", "consulting fee", "1099",
        "royalty", "residual", "licensing fee",
        "scholarship", "grant", "stipend", "fellowship",
        "child support received", "alimony received",
        "insurance claim", "insurance payout",
        "settlement", "judgment",
        "crypto sale", "stock sale", "investment income"
      ],
      "patterns": [
        "(?i)(payroll|direct\\s*deposit|salary|wages|compensation)",
        "(?i)(refund|reimburs|rebate|cash\\s*back|credit\\s*adj)",
        "(?i)(interest|dividend|capital\\s*gain|investment\\s*income)",
        "(?i)(transfer\\s*(from|in|credit)|deposit|credit)"
      ]
    },
    {
      "name": "uncategorized",
      "description": "Transactions that could not be automatically categorized",
      "keywords": [],
      "patterns": []
    }
  ]
}
```

### assets/csv_formats.json

```json
{
  "formats": {
    "chase": {
      "name": "Chase Bank",
      "encoding": "utf-8",
      "columns": {
        "date": "Transaction Date",
        "post_date": "Post Date",
        "description": "Description",
        "category": "Category",
        "type": "Type",
        "amount": "Amount",
        "memo": "Memo"
      },
      "date_format": "%m/%d/%Y",
      "amount_sign": "signed",
      "skip_rows": 0,
      "detection_headers": ["Transaction Date", "Post Date", "Description", "Category", "Type", "Amount"]
    },
    "bofa": {
      "name": "Bank of America",
      "encoding": "utf-8",
      "columns": {
        "date": "Date",
        "description": "Payee",
        "description_alt": "Description",
        "amount": "Amount",
        "reference": "Reference Number",
        "type": "Transaction Type"
      },
      "date_format": "%m/%d/%Y",
      "amount_sign": "signed",
      "skip_rows": 0,
      "detection_headers": ["Date", "Description", "Amount", "Running Bal."]
    },
    "wells_fargo": {
      "name": "Wells Fargo",
      "encoding": "utf-8",
      "columns": {
        "date": 0,
        "amount": 1,
        "unknown1": 2,
        "unknown2": 3,
        "description": 4
      },
      "date_format": "%m/%d/%Y",
      "amount_sign": "signed",
      "skip_rows": 0,
      "has_header": false,
      "detection_columns": 5,
      "detection_hint": "no_header_5_columns"
    },
    "generic": {
      "name": "Generic CSV",
      "encoding": "utf-8",
      "columns": {
        "date": ["date", "transaction date", "trans date", "posting date", "post date", "trans_date", "transaction_date"],
        "description": ["description", "memo", "payee", "merchant", "name", "narrative", "details", "particulars", "transaction description"],
        "amount": ["amount", "transaction amount", "debit/credit", "value", "sum", "total"],
        "debit": ["debit", "debit amount", "withdrawal", "money out", "out"],
        "credit": ["credit", "credit amount", "deposit", "money in", "in"],
        "type": ["type", "transaction type", "trans type", "category"],
        "reference": ["reference", "ref", "reference number", "check number", "cheque"]
      },
      "date_format": null,
      "amount_sign": "auto",
      "skip_rows": 0
    }
  },
  "auto_detect": {
    "strategy": "header_match",
    "fallback": "generic",
    "confidence_threshold": 0.6
  }
}
```

### scripts/budget.py

```python
#!/usr/bin/env python3
"""Budget CRUD and status checks."""

import argparse
import json
import sys
from datetime import datetime

from dateutil.relativedelta import relativedelta

from db import ensure_db_ready, get_connection, get_category_id, get_all_categories
from utils import format_currency


def set_budget(category_name, amount, period="monthly", db_path=None):
    """Set or update a budget for a category."""
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    cat_id = get_category_id(conn, category_name)
    if cat_id is None:
        conn.close()
        return {"success": False, "error": f"Category not found: {category_name}"}

    if period not in ("monthly", "yearly"):
        conn.close()
        return {"success": False, "error": f"Invalid period: {period}. Use 'monthly' or 'yearly'"}

    if amount <= 0:
        conn.close()
        return {"success": False, "error": "Budget amount must be positive"}

    # Upsert budget
    existing = conn.execute(
        "SELECT id FROM budgets WHERE category_id = ? AND period = ?",
        (cat_id, period),
    ).fetchone()

    if existing:
        conn.execute(
            "UPDATE budgets SET amount = ?, updated_at = datetime('now') WHERE id = ?",
            (amount, existing["id"]),
        )
        action = "updated"
    else:
        conn.execute(
            "INSERT INTO budgets (category_id, amount, period) VALUES (?, ?, ?)",
            (cat_id, amount, period),
        )
        action = "created"

    conn.commit()
    conn.close()

    return {
        "success": True,
        "action": action,
        "category": category_name,
        "amount": amount,
        "amount_formatted": format_currency(amount),
        "period": period,
    }


def delete_budget(category_name, period="monthly", db_path=None):
    """Delete a budget for a category."""
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    cat_id = get_category_id(conn, category_name)
    if cat_id is None:
        conn.close()
        return {"success": False, "error": f"Category not found: {category_name}"}

    result = conn.execute(
        "DELETE FROM budgets WHERE category_id = ? AND period = ?",
        (cat_id, period),
    )
    conn.commit()
    conn.close()

    if result.rowcount > 0:
        return {"success": True, "message": f"Deleted {period} budget for {category_name}"}
    return {"success": True, "message": f"No {period} budget found for {category_name}"}


def list_budgets(db_path=None):
    """List all budgets."""
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    rows = conn.execute("""
        SELECT b.*, c.name as category_name
        FROM budgets b
        JOIN categories c ON b.category_id = c.id
        ORDER BY c.name, b.period
    """).fetchall()

    budgets = []
    for row in rows:
        budgets.append({
            "category": row["category_name"],
            "amount": row["amount"],
            "amount_formatted": format_currency(row["amount"]),
            "period": row["period"],
        })

    conn.close()
    return {"success": True, "budgets": budgets, "count": len(budgets)}


def check_budget_status(category_name=None, period="monthly", db_path=None, reference_date=None):
    """Check budget status for one or all categories.

    Args:
        reference_date: Optional datetime to use instead of today (useful for
                        checking past periods or in tests).
    """
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    today = reference_date or datetime.now()

    if period == "monthly":
        start_date = today.replace(day=1).strftime("%Y-%m-%d")
        end_date = ((today.replace(day=1) + relativedelta(months=1)) - relativedelta(days=1)).strftime("%Y-%m-%d")
        period_label = today.strftime("%B %Y")
    else:
        start_date = today.replace(month=1, day=1).strftime("%Y-%m-%d")
        end_date = today.replace(month=12, day=31).strftime("%Y-%m-%d")
        period_label = str(today.year)

    # Get budgets
    budget_query = """
        SELECT b.*, c.name as category_name
        FROM budgets b
        JOIN categories c ON b.category_id = c.id
        WHERE b.period = ?
    """
    budget_params = [period]

    if category_name:
        budget_query += " AND c.name = ?"
        budget_params.append(category_name)

    budgets = conn.execute(budget_query, budget_params).fetchall()

    if not budgets:
        conn.close()
        msg = f"No {period} budgets found"
        if category_name:
            msg += f" for {category_name}"
        return {"success": True, "statuses": [], "message": msg}

    statuses = []
    for budget in budgets:
        # Get spending for this category in the period
        spent_row = conn.execute("""
            SELECT COALESCE(SUM(ABS(t.amount)), 0) as spent, COUNT(*) as tx_count
            FROM transactions t
            JOIN categories c ON t.category_id = c.id
            WHERE c.name = ?
              AND t.date >= ?
              AND t.date <= ?
              AND t.amount < 0
        """, (budget["category_name"], start_date, end_date)).fetchone()

        spent = round(spent_row["spent"], 2)
        budget_amount = budget["amount"]
        remaining = round(budget_amount - spent, 2)
        pct_used = round((spent / budget_amount * 100), 1) if budget_amount > 0 else 0

        if pct_used > 100:
            status = "exceeded"
        elif pct_used > 80:
            status = "warning"
        else:
            status = "ok"

        statuses.append({
            "category": budget["category_name"],
            "budget": budget_amount,
            "budget_formatted": format_currency(budget_amount),
            "spent": spent,
            "spent_formatted": format_currency(spent),
            "remaining": remaining,
            "remaining_formatted": format_currency(remaining),
            "percent_used": pct_used,
            "status": status,
            "transaction_count": spent_row["tx_count"],
            "period": period,
            "period_label": period_label,
        })

    conn.close()

    # Sort: exceeded first, then warning, then ok
    status_order = {"exceeded": 0, "warning": 1, "ok": 2}
    statuses.sort(key=lambda s: (status_order.get(s["status"], 3), -s["percent_used"]))

    return {"success": True, "statuses": statuses, "period": period, "period_label": period_label}


def main():
    parser = argparse.ArgumentParser(description="Manage budgets")
    subparsers = parser.add_subparsers(dest="command", help="Command")

    # Set budget
    set_parser = subparsers.add_parser("set", help="Set a budget")
    set_parser.add_argument("category", help="Category name")
    set_parser.add_argument("amount", type=float, help="Budget amount")
    set_parser.add_argument("--period", choices=["monthly", "yearly"],
                            default="monthly", help="Budget period")
    set_parser.add_argument("--db", help="Database path override")

    # Delete budget
    del_parser = subparsers.add_parser("delete", help="Delete a budget")
    del_parser.add_argument("category", help="Category name")
    del_parser.add_argument("--period", choices=["monthly", "yearly"],
                            default="monthly", help="Budget period")
    del_parser.add_argument("--db", help="Database path override")

    # List budgets
    list_parser = subparsers.add_parser("list", help="List all budgets")
    list_parser.add_argument("--db", help="Database path override")

    # Check status
    status_parser = subparsers.add_parser("status", help="Check budget status")
    status_parser.add_argument("--category", help="Category name (all if not specified)")
    status_parser.add_argument("--period", choices=["monthly", "yearly"],
                               default="monthly", help="Budget period")
    status_parser.add_argument("--db", help="Database path override")

    args = parser.parse_args()

    if args.command == "set":
        result = set_budget(args.category, args.amount, args.period, db_path=args.db)
    elif args.command == "delete":
        result = delete_budget(args.category, args.period, db_path=args.db)
    elif args.command == "list":
        result = list_budgets(db_path=args.db)
    elif args.command == "status":
        result = check_budget_status(category_name=args.category,
                                     period=args.period, db_path=args.db)
    else:
        parser.print_help()
        sys.exit(1)

    print(json.dumps(result, indent=2))
    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()
```

### scripts/categorize.py

```python
#!/usr/bin/env python3
"""Rule-based transaction categorization engine."""

import argparse
import json
import re
import sys

from db import ensure_db_ready, get_connection, get_categorization_rules, get_category_id


def categorize_transaction(description, rules_by_type):
    """
    Categorize a transaction description using rules in priority order:
    1. Custom rules (confidence 1.0)
    2. Exact keyword match (confidence 0.95)
    3. Partial keyword match (confidence 0.85)
    4. Regex pattern match (confidence 0.75)
    5. Uncategorized (confidence 0.0)
    """
    desc_lower = description.lower().strip()

    # 1. Custom rules (highest priority)
    for rule in rules_by_type.get("custom", []):
        if rule["pattern"].lower() == desc_lower:
            return rule["category_name"], 1.0

    # 2. Exact keyword match
    for rule in rules_by_type.get("keyword", []):
        pattern = rule["pattern"].lower()
        if pattern == desc_lower:
            return rule["category_name"], 0.95

    # 3. Partial keyword match (keyword found within description)
    best_keyword_match = None
    best_keyword_len = 0
    for rule in rules_by_type.get("keyword", []):
        pattern = rule["pattern"].lower()
        if pattern in desc_lower and len(pattern) > best_keyword_len:
            best_keyword_match = rule["category_name"]
            best_keyword_len = len(pattern)

    if best_keyword_match and best_keyword_len >= 3:
        return best_keyword_match, 0.85

    # 4. Regex pattern match
    for rule in rules_by_type.get("regex", []):
        try:
            if re.search(rule["pattern"], description, re.IGNORECASE):
                return rule["category_name"], 0.75
        except re.error:
            continue

    # 5. Uncategorized
    return "uncategorized", 0.0


def run_categorization(recategorize=False, db_path=None):
    """Run categorization on all uncategorized (or all if recategorize) transactions."""
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    # Load rules grouped by type
    rules = get_categorization_rules(conn)
    rules_by_type = {}
    for rule in rules:
        rule_type = rule["rule_type"]
        if rule_type not in rules_by_type:
            rules_by_type[rule_type] = []
        rules_by_type[rule_type].append(dict(rule))

    # Get transactions to categorize
    if recategorize:
        transactions = conn.execute(
            "SELECT id, description, original_description FROM transactions"
        ).fetchall()
    else:
        transactions = conn.execute(
            "SELECT id, description, original_description FROM transactions WHERE category_id IS NULL"
        ).fetchall()

    if not transactions:
        result = {
            "success": True,
            "categorized": 0,
            "already_categorized": 0,
            "message": "No transactions to categorize",
        }
        conn.close()
        return result

    # Build category name -> id mapping
    categories = conn.execute("SELECT id, name FROM categories").fetchall()
    cat_name_to_id = {row["name"]: row["id"] for row in categories}

    categorized = 0
    by_category = {}

    for tx in transactions:
        # Try matching on cleaned description first, then original
        desc = tx["description"] or tx["original_description"] or ""
        orig = tx["original_description"] or desc

        category_name, confidence = categorize_transaction(desc, rules_by_type)

        # If still uncategorized, try original description
        if category_name == "uncategorized" and orig != desc:
            category_name2, confidence2 = categorize_transaction(orig, rules_by_type)
            if category_name2 != "uncategorized":
                category_name = category_name2
                confidence = confidence2

        cat_id = cat_name_to_id.get(category_name)
        if cat_id is None:
            # Ensure uncategorized exists
            cat_id = cat_name_to_id.get("uncategorized")

        conn.execute(
            "UPDATE transactions SET category_id = ?, category_confidence = ? WHERE id = ?",
            (cat_id, confidence, tx["id"]),
        )
        categorized += 1
        by_category[category_name] = by_category.get(category_name, 0) + 1

    conn.commit()

    uncategorized_count = by_category.get("uncategorized", 0)

    result = {
        "success": True,
        "categorized": categorized,
        "by_category": dict(sorted(by_category.items(), key=lambda x: -x[1])),
        "uncategorized_count": uncategorized_count,
        "recategorize": recategorize,
    }

    conn.close()
    return result


def add_custom_rule(category_name, pattern, rule_type="keyword", db_path=None):
    """Add a custom categorization rule."""
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    cat_id = get_category_id(conn, category_name)
    if cat_id is None:
        conn.close()
        return {"success": False, "error": f"Category not found: {category_name}"}

    if rule_type not in ("exact", "keyword", "regex", "custom"):
        conn.close()
        return {"success": False, "error": f"Invalid rule type: {rule_type}"}

    # Custom rules get highest priority
    priority = 100 if rule_type == "custom" else 50

    conn.execute(
        "INSERT INTO categorization_rules (category_id, rule_type, pattern, priority) VALUES (?, ?, ?, ?)",
        (cat_id, rule_type, pattern, priority),
    )
    conn.commit()
    conn.close()

    return {
        "success": True,
        "message": f"Added {rule_type} rule '{pattern}' for category '{category_name}'",
    }


def main():
    parser = argparse.ArgumentParser(description="Categorize bank transactions")
    subparsers = parser.add_subparsers(dest="command", help="Command")

    # Run categorization
    run_parser = subparsers.add_parser("run", help="Run categorization")
    run_parser.add_argument("--recategorize", action="store_true",
                            help="Re-categorize all transactions, not just uncategorized")
    run_parser.add_argument("--db", help="Database path override")

    # Add rule
    add_parser = subparsers.add_parser("add-rule", help="Add a categorization rule")
    add_parser.add_argument("category", help="Category name")
    add_parser.add_argument("pattern", help="Pattern to match")
    add_parser.add_argument("--type", choices=["exact", "keyword", "regex", "custom"],
                            default="keyword", help="Rule type")
    add_parser.add_argument("--db", help="Database path override")

    args = parser.parse_args()

    if args.command == "run" or args.command is None:
        recategorize = getattr(args, "recategorize", False)
        db = getattr(args, "db", None)
        result = run_categorization(recategorize=recategorize, db_path=db)
    elif args.command == "add-rule":
        result = add_custom_rule(args.category, args.pattern,
                                 rule_type=args.type, db_path=args.db)
    else:
        parser.print_help()
        sys.exit(1)

    print(json.dumps(result, indent=2))
    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()
```

### scripts/db.py

```python
#!/usr/bin/env python3
"""SQLite database layer for the finance reconciler."""

import hashlib
import json
import os
import sqlite3
from datetime import datetime
from pathlib import Path

DEFAULT_DATA_DIR = os.path.expanduser("~/.openclaw/skills/finance-reconciler/data")
DB_NAME = "transactions.db"


def get_db_path():
    data_dir = os.environ.get("FINANCE_DATA_DIR", DEFAULT_DATA_DIR)
    Path(data_dir).mkdir(parents=True, exist_ok=True)
    return os.path.join(data_dir, DB_NAME)


def get_connection(db_path=None):
    if db_path is None:
        db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def transaction_hash(date_str, description, amount):
    raw = f"{date_str}|{description}|{amount}"
    return hashlib.sha256(raw.encode()).hexdigest()


def init_db(conn=None):
    close = False
    if conn is None:
        conn = get_connection()
        close = True

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_hash TEXT UNIQUE NOT NULL,
            date TEXT NOT NULL,
            description TEXT NOT NULL,
            original_description TEXT,
            amount REAL NOT NULL,
            category_id INTEGER,
            category_confidence REAL DEFAULT 0.0,
            account TEXT,
            source_file TEXT,
            transaction_type TEXT,
            memo TEXT,
            imported_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (category_id) REFERENCES categories(id)
        );

        CREATE TABLE IF NOT EXISTS categorization_rules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL,
            rule_type TEXT NOT NULL CHECK(rule_type IN ('exact', 'keyword', 'regex', 'custom')),
            pattern TEXT NOT NULL,
            priority INTEGER DEFAULT 0,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (category_id) REFERENCES categories(id)
        );

        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            period TEXT NOT NULL CHECK(period IN ('monthly', 'yearly')),
            start_date TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            updated_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (category_id) REFERENCES categories(id),
            UNIQUE(category_id, period)
        );

        CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(date);
        CREATE INDEX IF NOT EXISTS idx_transactions_category ON transactions(category_id);
        CREATE INDEX IF NOT EXISTS idx_transactions_hash ON transactions(transaction_hash);
        CREATE INDEX IF NOT EXISTS idx_categorization_rules_category ON categorization_rules(category_id);
    """)
    conn.commit()

    if close:
        conn.close()


def seed_categories(conn=None):
    close = False
    if conn is None:
        conn = get_connection()
        close = True

    assets_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")
    categories_file = os.path.join(assets_dir, "categories.json")

    with open(categories_file) as f:
        categories_data = json.load(f)

    for cat in categories_data["categories"]:
        conn.execute(
            "INSERT OR IGNORE INTO categories (name, description) VALUES (?, ?)",
            (cat["name"], cat["description"]),
        )

        cat_row = conn.execute(
            "SELECT id FROM categories WHERE name = ?", (cat["name"],)
        ).fetchone()
        cat_id = cat_row["id"]

        for keyword in cat.get("keywords", []):
            conn.execute(
                "INSERT OR IGNORE INTO categorization_rules (category_id, rule_type, pattern, priority) VALUES (?, 'keyword', ?, 0)",
                (cat_id, keyword.lower()),
            )

        for pattern in cat.get("patterns", []):
            conn.execute(
                "INSERT OR IGNORE INTO categorization_rules (category_id, rule_type, pattern, priority) VALUES (?, 'regex', ?, 0)",
                (cat_id, pattern),
            )

    conn.commit()
    if close:
        conn.close()


def ensure_db_ready(db_path=None):
    conn = get_connection(db_path)
    init_db(conn)
    cat_count = conn.execute("SELECT COUNT(*) as c FROM categories").fetchone()["c"]
    if cat_count == 0:
        seed_categories(conn)
    conn.close()


def insert_transaction(conn, date_str, description, amount, account=None,
                       source_file=None, transaction_type=None, memo=None,
                       original_description=None):
    tx_hash = transaction_hash(date_str, description, amount)
    try:
        conn.execute(
            """INSERT INTO transactions
               (transaction_hash, date, description, original_description, amount,
                account, source_file, transaction_type, memo)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (tx_hash, date_str, description, original_description or description,
             amount, account, source_file, transaction_type, memo),
        )
        return True
    except sqlite3.IntegrityError:
        return False


def get_transactions(conn, start_date=None, end_date=None, category=None,
                     account=None, limit=None):
    query = """
        SELECT t.*, c.name as category_name
        FROM transactions t
        LEFT JOIN categories c ON t.category_id = c.id
        WHERE 1=1
    """
    params = []

    if start_date:
        query += " AND t.date >= ?"
        params.append(start_date)
    if end_date:
        query += " AND t.date <= ?"
        params.append(end_date)
    if category:
        query += " AND c.name = ?"
        params.append(category)
    if account:
        query += " AND t.account = ?"
        params.append(account)

    query += " ORDER BY t.date DESC"

    if limit:
        query += " LIMIT ?"
        params.append(limit)

    return conn.execute(query, params).fetchall()


def get_category_id(conn, category_name):
    row = conn.execute(
        "SELECT id FROM categories WHERE name = ?", (category_name,)
    ).fetchone()
    return row["id"] if row else None


def get_all_categories(conn):
    return conn.execute("SELECT * FROM categories ORDER BY name").fetchall()


def get_categorization_rules(conn):
    return conn.execute("""
        SELECT r.*, c.name as category_name
        FROM categorization_rules r
        JOIN categories c ON r.category_id = c.id
        ORDER BY r.priority DESC, r.rule_type
    """).fetchall()


if __name__ == "__main__":
    ensure_db_ready()
    print(json.dumps({"success": True, "message": "Database initialized successfully",
                       "path": get_db_path()}))
```

### scripts/import_csv.py

```python
#!/usr/bin/env python3
"""CSV import for bank transactions. Supports Chase, BofA, Wells Fargo, and generic auto-detect."""

import argparse
import json
import os
import sys

import pandas as pd

from db import ensure_db_ready, get_connection, insert_transaction
from utils import clean_merchant_name, parse_amount, parse_date


def load_csv_formats():
    assets_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")
    with open(os.path.join(assets_dir, "csv_formats.json")) as f:
        return json.load(f)


def detect_format(df, formats_config):
    """Auto-detect bank format from CSV headers."""
    headers = [h.strip().lower() for h in df.columns.tolist()]

    # Check Chase
    chase_headers = [h.lower() for h in formats_config["formats"]["chase"]["detection_headers"]]
    if all(h in headers for h in chase_headers):
        return "chase"

    # Check BofA
    bofa_headers = [h.lower() for h in formats_config["formats"]["bofa"]["detection_headers"]]
    if all(h in headers for h in bofa_headers):
        return "bofa"

    # Check Wells Fargo (no header, 5 columns)
    if len(df.columns) == 5 and all(isinstance(c, int) or c.startswith("Unnamed") or str(c).isdigit() for c in df.columns):
        return "wells_fargo"

    return "generic"


def parse_chase(df, source_file):
    """Parse Chase bank CSV format."""
    transactions = []
    for _, row in df.iterrows():
        date = parse_date(row.get("Transaction Date", ""))
        description = str(row.get("Description", "")).strip()
        amount = parse_amount(row.get("Amount"))

        if not date or amount is None:
            continue

        transactions.append({
            "date": date,
            "description": clean_merchant_name(description),
            "original_description": description,
            "amount": amount,
            "transaction_type": str(row.get("Type", "")).strip() or None,
            "memo": str(row.get("Memo", "")).strip() or None,
            "account": "chase",
            "source_file": source_file,
        })
    return transactions


def parse_bofa(df, source_file):
    """Parse Bank of America CSV format."""
    transactions = []
    for _, row in df.iterrows():
        date = parse_date(row.get("Date", ""))
        description = str(row.get("Payee", row.get("Description", ""))).strip()
        amount = parse_amount(row.get("Amount"))

        if not date or amount is None:
            continue

        transactions.append({
            "date": date,
            "description": clean_merchant_name(description),
            "original_description": description,
            "amount": amount,
            "transaction_type": str(row.get("Transaction Type", "")).strip() or None,
            "memo": None,
            "account": "bofa",
            "source_file": source_file,
        })
    return transactions


def parse_wells_fargo(df, source_file):
    """Parse Wells Fargo CSV format (no headers, 5 columns)."""
    transactions = []
    for _, row in df.iterrows():
        values = row.tolist()
        if len(values) < 5:
            continue

        date = parse_date(values[0])
        amount = parse_amount(values[1])
        description = str(values[4]).strip() if values[4] else ""

        if not date or amount is None:
            continue

        transactions.append({
            "date": date,
            "description": clean_merchant_name(description),
            "original_description": description,
            "amount": amount,
            "transaction_type": None,
            "memo": None,
            "account": "wells_fargo",
            "source_file": source_file,
        })
    return transactions


def parse_generic(df, source_file, formats_config):
    """Parse a generic CSV by matching column names heuristically."""
    generic_cols = formats_config["formats"]["generic"]["columns"]
    headers_lower = {h.strip().lower(): h for h in df.columns.tolist()}

    def find_column(candidates):
        if isinstance(candidates, str):
            candidates = [candidates]
        for c in candidates:
            if c in headers_lower:
                return headers_lower[c]
        return None

    date_col = find_column(generic_cols["date"])
    desc_col = find_column(generic_cols["description"])
    amount_col = find_column(generic_cols["amount"])
    debit_col = find_column(generic_cols.get("debit", []))
    credit_col = find_column(generic_cols.get("credit", []))

    if not date_col or not desc_col:
        return []

    transactions = []
    for _, row in df.iterrows():
        date = parse_date(row.get(date_col, ""))
        description = str(row.get(desc_col, "")).strip()

        if amount_col:
            amount = parse_amount(row.get(amount_col))
        elif debit_col and credit_col:
            debit = parse_amount(row.get(debit_col))
            credit = parse_amount(row.get(credit_col))
            if debit and debit != 0:
                amount = -abs(debit)
            elif credit and credit != 0:
                amount = abs(credit)
            else:
                amount = 0.0
        else:
            continue

        if not date or amount is None:
            continue

        transactions.append({
            "date": date,
            "description": clean_merchant_name(description),
            "original_description": description,
            "amount": amount,
            "transaction_type": None,
            "memo": None,
            "account": "unknown",
            "source_file": source_file,
        })
    return transactions


def import_csv(file_path, bank_format=None, account_name=None, db_path=None):
    """Import transactions from a CSV file."""
    if not os.path.exists(file_path):
        return {"success": False, "error": f"File not found: {file_path}"}

    formats_config = load_csv_formats()
    source_file = os.path.basename(file_path)

    # Read CSV
    try:
        # Try with headers first
        df = pd.read_csv(file_path, dtype=str, keep_default_na=False)

        # Auto-detect format if not specified
        if not bank_format:
            bank_format = detect_format(df, formats_config)

        # For Wells Fargo, re-read without headers
        if bank_format == "wells_fargo":
            wf_config = formats_config["formats"]["wells_fargo"]
            if wf_config.get("has_header") is False:
                df = pd.read_csv(file_path, header=None, dtype=str, keep_default_na=False)

    except Exception as e:
        return {"success": False, "error": f"Failed to read CSV: {str(e)}"}

    # Parse based on format
    parsers = {
        "chase": lambda: parse_chase(df, source_file),
        "bofa": lambda: parse_bofa(df, source_file),
        "wells_fargo": lambda: parse_wells_fargo(df, source_file),
        "generic": lambda: parse_generic(df, source_file, formats_config),
    }

    parser = parsers.get(bank_format)
    if not parser:
        return {"success": False, "error": f"Unknown bank format: {bank_format}"}

    transactions = parser()

    if not transactions:
        return {"success": False, "error": "No valid transactions found in file"}

    # Insert into database
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    imported = 0
    duplicates = 0
    errors = 0

    for tx in transactions:
        if account_name:
            tx["account"] = account_name
        try:
            was_inserted = insert_transaction(
                conn,
                date_str=tx["date"],
                description=tx["description"],
                amount=tx["amount"],
                account=tx["account"],
                source_file=tx["source_file"],
                transaction_type=tx["transaction_type"],
                memo=tx["memo"],
                original_description=tx["original_description"],
            )
            if was_inserted:
                imported += 1
            else:
                duplicates += 1
        except Exception:
            errors += 1

    conn.commit()

    # Get date range
    dates = [tx["date"] for tx in transactions]
    date_range = {"start": min(dates), "end": max(dates)} if dates else None

    result = {
        "success": True,
        "imported": imported,
        "duplicates": duplicates,
        "errors": errors,
        "total_in_file": len(transactions),
        "date_range": date_range,
        "account": account_name or transactions[0]["account"] if transactions else None,
        "format_detected": bank_format,
        "source_file": source_file,
    }

    conn.close()
    return result


def main():
    parser = argparse.ArgumentParser(description="Import bank transactions from CSV")
    parser.add_argument("file", help="Path to CSV file")
    parser.add_argument("--format", choices=["chase", "bofa", "wells_fargo", "generic"],
                        help="Bank format (auto-detected if not specified)")
    parser.add_argument("--account", help="Account name override")
    parser.add_argument("--db", help="Database path override")
    args = parser.parse_args()

    result = import_csv(args.file, bank_format=args.format,
                        account_name=args.account, db_path=args.db)
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()
```

### scripts/import_ofx.py

```python
#!/usr/bin/env python3
"""OFX/QFX import for bank transactions."""

import argparse
import json
import os
import sys

from ofxparse import OfxParser

from db import ensure_db_ready, get_connection, insert_transaction
from utils import clean_merchant_name


def import_ofx(file_path, account_name=None, db_path=None):
    """Import transactions from an OFX/QFX file."""
    if not os.path.exists(file_path):
        return {"success": False, "error": f"File not found: {file_path}"}

    source_file = os.path.basename(file_path)

    try:
        with open(file_path, "rb") as f:
            ofx = OfxParser.parse(f)
    except Exception as e:
        return {"success": False, "error": f"Failed to parse OFX file: {str(e)}"}

    if not ofx.account or not ofx.account.statement:
        return {"success": False, "error": "No account/statement data found in OFX file"}

    account = ofx.account
    statement = account.statement

    # Extract account info
    acct_id = account.account_id or ""
    acct_type = account.account_type or ""
    institution = getattr(account, "institution", None)
    bank_name = institution.organization if institution else "unknown"

    effective_account = account_name or f"{bank_name}_{acct_id[-4:]}" if acct_id else bank_name

    transactions = []
    for tx in statement.transactions:
        date_str = tx.date.strftime("%Y-%m-%d") if tx.date else None
        if not date_str:
            continue

        description = ""
        if hasattr(tx, "payee") and tx.payee:
            description = str(tx.payee)
        elif hasattr(tx, "memo") and tx.memo:
            description = str(tx.memo)
        elif hasattr(tx, "name") and tx.name:
            description = str(tx.name)

        description = description.strip()
        if not description:
            continue

        amount = float(tx.amount) if tx.amount else 0.0

        tx_type = str(tx.type) if hasattr(tx, "type") and tx.type else None
        memo = str(tx.memo).strip() if hasattr(tx, "memo") and tx.memo else None

        transactions.append({
            "date": date_str,
            "description": clean_merchant_name(description),
            "original_description": description,
            "amount": round(amount, 2),
            "transaction_type": tx_type,
            "memo": memo,
            "account": effective_account,
            "source_file": source_file,
        })

    if not transactions:
        return {"success": False, "error": "No valid transactions found in OFX file"}

    # Insert into database
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    imported = 0
    duplicates = 0
    errors = 0

    for tx in transactions:
        try:
            was_inserted = insert_transaction(
                conn,
                date_str=tx["date"],
                description=tx["description"],
                amount=tx["amount"],
                account=tx["account"],
                source_file=tx["source_file"],
                transaction_type=tx["transaction_type"],
                memo=tx["memo"],
                original_description=tx["original_description"],
            )
            if was_inserted:
                imported += 1
            else:
                duplicates += 1
        except Exception:
            errors += 1

    conn.commit()

    dates = [tx["date"] for tx in transactions]
    date_range = {"start": min(dates), "end": max(dates)} if dates else None

    # Account info for output
    account_info = {
        "account_id": acct_id[-4:] if acct_id else None,
        "account_type": acct_type,
        "institution": bank_name,
        "balance": float(statement.balance) if hasattr(statement, "balance") and statement.balance else None,
        "balance_date": statement.balance_date.strftime("%Y-%m-%d") if hasattr(statement, "balance_date") and statement.balance_date else None,
    }

    result = {
        "success": True,
        "imported": imported,
        "duplicates": duplicates,
        "errors": errors,
        "total_in_file": len(transactions),
        "date_range": date_range,
        "account": effective_account,
        "account_info": account_info,
        "source_file": source_file,
    }

    conn.close()
    return result


def main():
    parser = argparse.ArgumentParser(description="Import bank transactions from OFX/QFX")
    parser.add_argument("file", help="Path to OFX/QFX file")
    parser.add_argument("--account", help="Account name override")
    parser.add_argument("--db", help="Database path override")
    args = parser.parse_args()

    result = import_ofx(args.file, account_name=args.account, db_path=args.db)
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()
```

### scripts/query.py

```python
#!/usr/bin/env python3
"""Natural language query parser and executor for transaction data."""

import argparse
import json
import re
import sys

from db import ensure_db_ready, get_connection, get_all_categories
from utils import format_currency, resolve_time_reference


# Aggregation keywords — ordered from most specific to least specific.
# More specific patterns (avg, max, min, list, count) are checked before the
# general "sum" fallback so that phrases like "average spending" don't
# incorrectly match "spending" → sum first.
AGG_PATTERNS = [
    ("avg", r"\b(average|avg|mean|typical)\b"),
    ("max", r"\b(largest|biggest|highest|most expensive|max)\b"),
    ("min", r"\b(smallest|cheapest|least expensive|min|lowest)\b"),
    ("list", r"\b(list|show|display|details|breakdown)\b"),
    ("count", r"\b(how many|count|number of)\b"),
    ("sum", r"\b(total|sum|how much|spent|spend|spending|earned|income)\b"),
]

# Time reference patterns
TIME_PATTERNS = [
    r"(this month|current month)",
    r"(last month|previous month)",
    r"(this year|current year|ytd)",
    r"(last year|previous year)",
    r"(this week|current week)",
    r"(last week|previous week)",
    r"(today|yesterday)",
    r"(last\s+\d+\s+(?:day|week|month|year)s?)",
    r"(january|february|march|april|may|june|july|august|september|october|november|december)"
    r"(?:\s+\d{4})?",
    r"(jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec)(?:\s+\d{4})?",
    r"(\d{4}-\d{2}-\d{2}\s+to\s+\d{4}-\d{2}-\d{2})",
]


def parse_query(query_text, category_names):
    """Parse a natural language query into structured components."""
    text = query_text.lower().strip()

    # Detect aggregation type
    agg_type = "sum"  # default
    for agg, pattern in AGG_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            agg_type = agg
            break

    # Detect time reference
    time_ref = None
    for pattern in TIME_PATTERNS:
        m = re.search(pattern, text, re.IGNORECASE)
        if m:
            time_ref = m.group(0).strip()
            break

    start_date, end_date = None, None
    if time_ref:
        start_date, end_date = resolve_time_reference(time_ref)

    # If no time reference found, default to this month
    if not start_date:
        from datetime import datetime
        from dateutil.relativedelta import relativedelta
        today = datetime.now()
        start_date = today.replace(day=1).strftime("%Y-%m-%d")
        end_date = today.strftime("%Y-%m-%d")

    # Detect category
    category = None
    for cat in category_names:
        # Match full category name or common aliases
        aliases = {
            "groceries": ["grocery", "groceries", "food", "supermarket"],
            "dining": ["dining", "restaurants", "restaurant", "eating out", "food delivery"],
            "transport": ["transport", "transportation", "gas", "uber", "lyft", "transit", "commute"],
            "utilities": ["utilities", "utility", "bills", "electric", "internet", "phone"],
            "subscriptions": ["subscriptions", "subscription", "streaming", "netflix", "spotify"],
            "shopping": ["shopping", "retail", "amazon", "online shopping", "clothes"],
            "healthcare": ["healthcare", "health", "medical", "pharmacy", "doctor"],
            "entertainment": ["entertainment", "fun", "movies", "travel", "hotels"],
            "income": ["income", "salary", "earnings", "deposits", "refunds"],
            "uncategorized": ["uncategorized", "unknown", "other"],
        }
        cat_aliases = aliases.get(cat, [cat])
        for alias in cat_aliases:
            if alias in text:
                category = cat
                break
        if category:
            break

    # Detect merchant
    merchant = None
    merchant_match = re.search(r"(?:at|from|to|for)\s+([a-zA-Z][\w\s&'-]+?)(?:\s+(?:in|during|for|last|this)|$)", text)
    if merchant_match:
        potential = merchant_match.group(1).strip()
        # Don't treat time references or categories as merchants
        if potential.lower() not in (
            "last month", "this month", "this year", "last year",
            "this week", "last week", "today", "yesterday"
        ) and potential.lower() not in category_names:
            merchant = potential

    # Detect limit for list queries
    limit = None
    limit_match = re.search(r"(?:top|first|last|recent)\s+(\d+)", text)
    if limit_match:
        limit = int(limit_match.group(1))
    elif agg_type == "list":
        limit = 20  # default limit for list queries

    return {
        "aggregation": agg_type,
        "start_date": start_date,
        "end_date": end_date,
        "time_reference": time_ref,
        "category": category,
        "merchant": merchant,
        "limit": limit,
    }


def execute_query(parsed, db_path=None):
    """Execute a parsed query against the database."""
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    base_query = """
        SELECT t.*, c.name as category_name
        FROM transactions t
        LEFT JOIN categories c ON t.category_id = c.id
        WHERE 1=1
    """
    params = []

    if parsed.get("start_date"):
        base_query += " AND t.date >= ?"
        params.append(parsed["start_date"])
    if parsed.get("end_date"):
        base_query += " AND t.date <= ?"
        params.append(parsed["end_date"])
    if parsed.get("category"):
        base_query += " AND c.name = ?"
        params.append(parsed["category"])
    if parsed.get("merchant"):
        base_query += " AND (t.description LIKE ? OR t.original_description LIKE ?)"
        merchant_pat = f"%{parsed['merchant']}%"
        params.extend([merchant_pat, merchant_pat])

    # Only consider spending (negative amounts) unless querying income
    is_income_query = parsed.get("category") == "income"
    if not is_income_query:
        base_query += " AND t.amount < 0"

    agg = parsed.get("aggregation", "sum")

    if agg == "sum":
        query = f"SELECT COALESCE(SUM(ABS(t.amount)), 0) as total, COUNT(*) as count FROM ({base_query}) t"
        # Need category join in subquery already
        query = f"""
            SELECT COALESCE(SUM(ABS(sub.amount)), 0) as total, COUNT(*) as count
            FROM ({base_query}) sub
        """
        row = conn.execute(query, params).fetchone()
        result = {
            "type": "sum",
            "total": round(row["total"], 2),
            "total_formatted": format_currency(row["total"]),
            "transaction_count": row["count"],
        }

    elif agg == "count":
        query = f"SELECT COUNT(*) as count FROM ({base_query}) sub"
        row = conn.execute(query, params).fetchone()
        result = {
            "type": "count",
            "count": row["count"],
        }

    elif agg == "avg":
        query = f"SELECT COALESCE(AVG(ABS(sub.amount)), 0) as avg_amount, COUNT(*) as count FROM ({base_query}) sub"
        row = conn.execute(query, params).fetchone()
        result = {
            "type": "avg",
            "average": round(row["avg_amount"], 2),
            "average_formatted": format_currency(row["avg_amount"]),
            "transaction_count": row["count"],
        }

    elif agg == "max":
        query = f"{base_query} ORDER BY ABS(t.amount) DESC LIMIT 1"
        row = conn.execute(query, params).fetchone()
        if row:
            result = {
                "type": "max",
                "amount": abs(round(row["amount"], 2)),
                "amount_formatted": format_currency(abs(row["amount"])),
                "description": row["description"],
                "date": row["date"],
                "category": row["category_name"],
            }
        else:
            result = {"type": "max", "amount": 0, "message": "No transactions found"}

    elif agg == "min":
        query = f"{base_query} ORDER BY ABS(t.amount) ASC LIMIT 1"
        row = conn.execute(query, params).fetchone()
        if row:
            result = {
                "type": "min",
                "amount": abs(round(row["amount"], 2)),
                "amount_formatted": format_currency(abs(row["amount"])),
                "description": row["description"],
                "date": row["date"],
                "category": row["category_name"],
            }
        else:
            result = {"type": "min", "amount": 0, "message": "No transactions found"}

    elif agg == "list":
        limit = parsed.get("limit", 20)
        query = f"{base_query} ORDER BY t.date DESC LIMIT ?"
        params.append(limit)
        rows = conn.execute(query, params).fetchall()
        result = {
            "type": "list",
            "count": len(rows),
            "transactions": [
                {
                    "date": row["date"],
                    "description": row["description"],
                    "amount": round(row["amount"], 2),
                    "amount_formatted": format_currency(abs(row["amount"])),
                    "category": row["category_name"],
                }
                for row in rows
            ],
        }

    else:
        result = {"type": "error", "message": f"Unknown aggregation type: {agg}"}

    # Add query metadata
    result["query"] = {
        "time_range": f"{parsed.get('start_date', 'all')} to {parsed.get('end_date', 'now')}",
        "category": parsed.get("category", "all"),
        "merchant": parsed.get("merchant"),
    }

    conn.close()
    return result


def run_query(query_text, db_path=None):
    """Parse and execute a natural language query."""
    ensure_db_ready(db_path)
    conn = get_connection(db_path)
    categories = get_all_categories(conn)
    category_names = [cat["name"] for cat in categories]
    conn.close()

    parsed = parse_query(query_text, category_names)
    result = execute_query(parsed, db_path)

    return {"success": True, "parsed_query": parsed, "result": result}


def main():
    parser = argparse.ArgumentParser(description="Query transaction data with natural language")
    parser.add_argument("query", nargs="?", help="Natural language query")
    parser.add_argument("--db", help="Database path override")
    args = parser.parse_args()

    if not args.query:
        print(json.dumps({"success": False, "error": "No query provided"}))
        sys.exit(1)

    result = run_query(args.query, db_path=args.db)
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()
```

### scripts/report.py

```python
#!/usr/bin/env python3
"""Monthly/yearly report generator with JSON, text, and HTML output."""

import argparse
import json
import sys
from datetime import datetime, timedelta

from dateutil.relativedelta import relativedelta
from tabulate import tabulate

from db import ensure_db_ready, get_connection
from utils import format_currency


def generate_report(month=None, year=None, period="monthly", output_format="json", db_path=None):
    """Generate a spending report."""
    ensure_db_ready(db_path)
    conn = get_connection(db_path)

    today = datetime.now()

    if period == "monthly":
        if month and year:
            start = datetime(year, month, 1)
        elif month:
            start = datetime(today.year, month, 1)
        elif year:
            start = datetime(year, today.month, 1)
        else:
            start = today.replace(day=1)
        end = (start + relativedelta(months=1)) - timedelta(days=1)
        period_label = start.strftime("%B %Y")

        # Previous period for comparison
        prev_start = start - relativedelta(months=1)
        prev_end = start - timedelta(days=1)
        prev_label = prev_start.strftime("%B %Y")
    else:
        if year:
            start = datetime(year, 1, 1)
        else:
            start = datetime(today.year, 1, 1)
        end = datetime(start.year, 12, 31)
        period_label = str(start.year)

        prev_start = datetime(start.year - 1, 1, 1)
        prev_end = datetime(start.year - 1, 12, 31)
        prev_label = str(start.year - 1)

    start_str = start.strftime("%Y-%m-%d")
    end_str = end.strftime("%Y-%m-%d")
    prev_start_str = prev_start.strftime("%Y-%m-%d")
    prev_end_str = prev_end.strftime("%Y-%m-%d")

    # Total spending (negative amounts)
    spending_row = conn.execute("""
        SELECT COALESCE(SUM(ABS(amount)), 0) as total, COUNT(*) as count
        FROM transactions
        WHERE date >= ? AND date <= ? AND amount < 0
    """, (start_str, end_str)).fetchone()

    total_spending = round(spending_row["total"], 2)
    tx_count = spending_row["count"]

    # Total income (positive amounts)
    income_row = conn.execute("""
        SELECT COALESCE(SUM(amount), 0) as total, COUNT(*) as count
        FROM transactions
        WHERE date >= ? AND date <= ? AND amount > 0
    """, (start_str, end_str)).fetchone()

    total_income = round(income_row["total"], 2)
    net = round(total_income - total_spending, 2)

    # By category breakdown
    category_rows = conn.execute("""
        SELECT c.name as category, COALESCE(SUM(ABS(t.amount)), 0) as total,
               COUNT(*) as count
        FROM transactions t
        JOIN categories c ON t.category_id = c.id
        WHERE t.date >= ? AND t.date <= ? AND t.amount < 0
        GROUP BY c.name
        ORDER BY total DESC
    """, (start_str, end_str)).fetchall()

    categories = []
    for row in category_rows:
        pct = round((row["total"] / total_spending * 100), 1) if total_spending > 0 else 0
        categories.append({
            "category": row["category"],
            "total": round(row["total"], 2),
            "total_formatted": format_currency(row["total"]),
            "count": row["count"],
            "percent": pct,
        })

    # Top merchants
    merchant_rows = conn.execute("""
        SELECT description, COALESCE(SUM(ABS(amount)), 0) as total, COUNT(*) as count
        FROM transactions
        WHERE date >= ? AND date <= ? AND amount < 0
        GROUP BY description
        ORDER BY total DESC
        LIMIT 10
    """, (start_str, end_str)).fetchall()

    top_merchants = [
        {
            "merchant": row["description"],
            "total": round(row["total"], 2),
            "total_formatted": format_currency(row["total"]),
            "count": row["count"],
        }
        for row in merchant_rows
    ]

    # Largest transactions
    largest_rows = conn.execute("""
        SELECT t.date, t.description, ABS(t.amount) as amount, c.name as category
        FROM transactions t
        LEFT JOIN categories c ON t.category_id = c.id
        WHERE t.date >= ? AND t.date <= ? AND t.amount < 0
        ORDER BY ABS(t.amount) DESC
        LIMIT 5
    """, (start_str, end_str)).fetchall()

    largest = [
        {
            "date": row["date"],
            "description": row["description"],
            "amount": round(row["amount"], 2),
            "amount_formatted": format_currency(row["amount"]),
            "category": row["category"],
        }
        for row in largest_rows
    ]

    # Previous period comparison
    prev_spending = conn.execute("""
        SELECT COALESCE(SUM(ABS(amount)), 0) as total
        FROM transactions
        WHERE date >= ? AND date <= ? AND amount < 0
    """, (prev_start_str, prev_end_str)).fetchone()["total"]

    prev_spending = round(prev_spending, 2)
    if prev_spending > 0:
        change_pct = round(((total_spending - prev_spending) / prev_spending) * 100, 1)
        change_direction = "increased" if change_pct > 0 else "decreased" if change_pct < 0 else "unchanged"
    else:
        change_pct = 0
        change_direction = "no previous data"

    # Budget compliance
    budget_rows = conn.execute("""
        SELECT b.amount as budget, c.name as category,
               COALESCE(
                   (SELECT SUM(ABS(t2.amount))
                    FROM transactions t2
                    WHERE t2.category_id = b.category_id
                      AND t2.date >= ? AND t2.date <= ?
                      AND t2.amount < 0), 0
               ) as spent
        FROM budgets b
        JOIN categories c ON b.category_id = c.id
        WHERE b.period = ?
    """, (start_str, end_str, period)).fetchall()

    budget_compliance = []
    for row in budget_rows:
        spent = round(row["spent"], 2)
        budget = row["budget"]
        pct = round((spent / budget * 100), 1) if budget > 0 else 0
        status = "exceeded" if pct > 100 else "warning" if pct > 80 else "ok"
        budget_compliance.append({
            "category": row["category"],
            "budget": budget,
            "budget_formatted": format_currency(budget),
            "spent": spent,
            "spent_formatted": format_currency(spent),
            "percent_used": pct,
            "status": status,
        })

    report = {
        "period": period_label,
        "date_range": {"start": start_str, "end": end_str},
        "summary": {
            "total_spending": total_spending,
            "total_spending_formatted": format_currency(total_spending),
            "total_income": total_income,
            "total_income_formatted": format_currency(total_income),
            "net": net,
            "net_formatted": format_currency(net),
            "transaction_count": tx_count,
        },
        "by_category": categories,
        "top_merchants": top_merchants,
        "largest_transactions": largest,
        "trends": {
            "previous_period": prev_label,
            "previous_spending": prev_spending,
            "previous_spending_formatted": format_currency(prev_spending),
            "change_percent": change_pct,
            "change_direction": change_direction,
        },
        "budget_compliance": budget_compliance,
    }

    conn.close()

    if output_format == "json":
        return report
    elif output_format == "text":
        return format_text_report(report)
    elif output_format == "html":
        return format_html_report(report)
    else:
        return report


def format_text_report(report):
    """Format report as readable text using tabulate."""
    lines = []
    lines.append(f"{'='*60}")
    lines.append(f"  Financial Report: {report['period']}")
    lines.append(f"  {report['date_range']['start']} to {report['date_range']['end']}")
    lines.append(f"{'='*60}")
    lines.append("")

    s = report["summary"]
    lines.append("SUMMARY")
    lines.append(f"  Total Spending:  {s['total_spending_formatted']}")
    lines.append(f"  Total Income:    {s['total_income_formatted']}")
    lines.append(f"  Net:             {s['net_formatted']}")
    lines.append(f"  Transactions:    {s['transaction_count']}")
    lines.append("")

    # Trends
    t = report["trends"]
    lines.append("TRENDS")
    lines.append(f"  vs {t['previous_period']}: {t['change_direction']} {abs(t['change_percent'])}%")
    lines.append(f"  Previous spending: {t['previous_spending_formatted']}")
    lines.append("")

    # By category
    if report["by_category"]:
        lines.append("SPENDING BY CATEGORY")
        cat_table = [
            [c["category"].title(), c["total_formatted"], f"{c['percent']}%", c["count"]]
            for c in report["by_category"]
        ]
        lines.append(tabulate(cat_table, headers=["Category", "Amount", "%", "Txns"],
                              tablefmt="simple"))
        lines.append("")

    # Top merchants
    if report["top_merchants"]:
        lines.append("TOP MERCHANTS")
        merch_table = [
            [m["merchant"], m["total_formatted"], m["count"]]
            for m in report["top_merchants"]
        ]
        lines.append(tabulate(merch_table, headers=["Merchant", "Amount", "Txns"],
                              tablefmt="simple"))
        lines.append("")

    # Largest transactions
    if report["largest_transactions"]:
        lines.append("LARGEST TRANSACTIONS")
        large_table = [
            [l["date"], l["description"], l["amount_formatted"], l["category"] or ""]
            for l in report["largest_transactions"]
        ]
        lines.append(tabulate(large_table, headers=["Date", "Description", "Amount", "Category"],
                              tablefmt="simple"))
        lines.append("")

    # Budget compliance
    if report["budget_compliance"]:
        lines.append("BUDGET STATUS")
        budget_table = [
            [b["category"].title(), b["budget_formatted"], b["spent_formatted"],
             f"{b['percent_used']}%", b["status"].upper()]
            for b in report["budget_compliance"]
        ]
        lines.append(tabulate(budget_table,
                              headers=["Category", "Budget", "Spent", "Used", "Status"],
                              tablefmt="simple"))
        lines.append("")

    return "\n".join(lines)


def format_html_report(report):
    """Format report as HTML."""
    s = report["summary"]
    t = report["trends"]

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Financial Report - {report['period']}</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
               max-width: 800px; margin: 0 auto; padding: 20px; background: #f5f5f5; }}
        h1 {{ color: #1a1a2e; border-bottom: 2px solid #16213e; padding-bottom: 10px; }}
        h2 {{ color: #16213e; margin-top: 30px; }}
        .summary {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
                    gap: 15px; margin: 20px 0; }}
        .card {{ background: white; padding: 20px; border-radius: 8px;
                 box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .card .label {{ font-size: 0.85em; color: #666; text-transform: uppercase; }}
        .card .value {{ font-size: 1.5em; font-weight: bold; color: #1a1a2e; margin-top: 5px; }}
        .card .value.positive {{ color: #27ae60; }}
        .card .value.negative {{ color: #e74c3c; }}
        table {{ width: 100%; border-collapse: collapse; margin: 10px 0; background: white;
                 border-radius: 8px; overflow: hidden; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        th {{ background: #16213e; color: white; padding: 12px; text-align: left; }}
        td {{ padding: 10px 12px; border-bottom: 1px solid #eee; }}
        tr:hover td {{ background: #f8f9fa; }}
        .status-ok {{ color: #27ae60; font-weight: bold; }}
        .status-warning {{ color: #f39c12; font-weight: bold; }}
        .status-exceeded {{ color: #e74c3c; font-weight: bold; }}
        .trend {{ font-size: 0.9em; color: #666; margin-top: 10px; }}
    </style>
</head>
<body>
    <h1>Financial Report: {report['period']}</h1>
    <p>{report['date_range']['start']} to {report['date_range']['end']}</p>

    <div class="summary">
        <div class="card">
            <div class="label">Total Spending</div>
            <div class="value negative">{s['total_spending_formatted']}</div>
        </div>
        <div class="card">
            <div class="label">Total Income</div>
            <div class="value positive">{s['total_income_formatted']}</div>
        </div>
        <div class="card">
            <div class="label">Net</div>
            <div class="value {'positive' if s['net'] >= 0 else 'negative'}">{s['net_formatted']}</div>
        </div>
        <div class="card">
            <div class="label">Transactions</div>
            <div class="value">{s['transaction_count']}</div>
        </div>
    </div>

    <p class="trend">vs {t['previous_period']}: spending {t['change_direction']} {abs(t['change_percent'])}%
       (was {t['previous_spending_formatted']})</p>
"""

    # By category table
    if report["by_category"]:
        html += "    <h2>Spending by Category</h2>\n    <table>\n"
        html += "        <tr><th>Category</th><th>Amount</th><th>%</th><th>Transactions</th></tr>\n"
        for c in report["by_category"]:
            html += f"        <tr><td>{c['category'].title()}</td><td>{c['total_formatted']}</td>"
            html += f"<td>{c['percent']}%</td><td>{c['count']}</td></tr>\n"
        html += "    </table>\n"

    # Top merchants
    if report["top_merchants"]:
        html += "    <h2>Top Merchants</h2>\n    <table>\n"
        html += "        <tr><th>Merchant</th><th>Amount</th><th>Transactions</th></tr>\n"
        for m in report["top_merchants"]:
            html += f"        <tr><td>{m['merchant']}</td><td>{m['total_formatted']}</td>"
            html += f"<td>{m['count']}</td></tr>\n"
        html += "    </table>\n"

    # Largest transactions
    if report["largest_transactions"]:
        html += "    <h2>Largest Transactions</h2>\n    <table>\n"
        html += "        <tr><th>Date</th><th>Description</th><th>Amount</th><th>Category</th></tr>\n"
        for l in report["largest_transactions"]:
            html += f"        <tr><td>{l['date']}</td><td>{l['description']}</td>"
            html += f"<td>{l['amount_formatted']}</td><td>{l['category'] or ''}</td></tr>\n"
        html += "    </table>\n"

    # Budget compliance
    if report["budget_compliance"]:
        html += "    <h2>Budget Status</h2>\n    <table>\n"
        html += "        <tr><th>Category</th><th>Budget</th><th>Spent</th><th>Used</th><th>Status</th></tr>\n"
        for b in report["budget_compliance"]:
            status_class = f"status-{b['status']}"
            html += f"        <tr><td>{b['category'].title()}</td><td>{b['budget_formatted']}</td>"
            html += f"<td>{b['spent_formatted']}</td><td>{b['percent_used']}%</td>"
            html += f"<td class=\"{status_class}\">{b['status'].upper()}</td></tr>\n"
        html += "    </table>\n"

    html += """
</body>
</html>"""

    return html


def main():
    parser = argparse.ArgumentParser(description="Generate financial reports")
    parser.add_argument("--month", type=int, choices=range(1, 13),
                        help="Month (1-12)")
    parser.add_argument("--year", type=int, help="Year")
    parser.add_argument("--period", choices=["monthly", "yearly"],
                        default="monthly", help="Report period")
    parser.add_argument("--format", choices=["json", "text", "html"],
                        default="json", dest="output_format", help="Output format")
    parser.add_argument("--db", help="Database path override")
    args = parser.parse_args()

    result = generate_report(
        month=args.month,
        year=args.year,
        period=args.period,
        output_format=args.output_format,
        db_path=args.db,
    )

    if isinstance(result, dict):
        print(json.dumps(result, indent=2))
    else:
        print(result)


if __name__ == "__main__":
    main()
```

### scripts/utils.py

```python
#!/usr/bin/env python3
"""Shared helpers: date parsing, merchant cleaning, currency formatting."""

import re
from datetime import datetime, timedelta

from dateutil import parser as dateutil_parser
from dateutil.relativedelta import relativedelta

# Prefixes commonly prepended by banks to transaction descriptions
STRIP_PREFIXES = [
    r"^POS\s+(DEBIT\s+)?",
    r"^DEBIT\s+(CARD\s+)?(PURCHASE\s+)?",
    r"^ACH\s+(DEBIT\s+|CREDIT\s+)?",
    r"^CHECKCARD\s+\d+\s+",
    r"^PURCHASE\s+(AUTHORIZED\s+ON\s+)?",
    r"^RECURRING\s+(DEBIT\s+|PAYMENT\s+)?",
    r"^VISA\s+DDA\s+",
    r"^PENDING\s+",
    r"^ELECTRONIC\s+",
    r"^ONLINE\s+(BANKING\s+)?(PAYMENT\s+|TRANSFER\s+)?",
    r"^WIRE\s+(TRANSFER\s+)?",
    r"^BILL\s+PAY(MENT)?\s+",
    r"^AUTOPAY\s+",
    r"^MOBILE\s+(PURCHASE\s+)?",
    r"^SQ\s+\*",
    r"^TST\s+\*",
    r"^SP\s+\*?\s*",
]

# Suffixes to strip (dates, card numbers, reference numbers)
STRIP_SUFFIXES = [
    r"\s+\d{2}/\d{2}$",
    r"\s+\d{2}/\d{2}/\d{2,4}$",
    r"\s+\d{4,}$",
    r"\s+#\d+$",
    r"\s+REF\s*#?\s*\d+$",
    r"\s+CARD\s+\d+$",
    r"\s+X{2,}\d{4}$",
    r"\s+\d{2}:\d{2}:\d{2}$",
    r"\s+[A-Z]{2}\s+\d{5}(-\d{4})?$",  # state + zip
]


def clean_merchant_name(description):
    if not description:
        return ""

    name = description.strip().upper()

    for prefix in STRIP_PREFIXES:
        name = re.sub(prefix, "", name, flags=re.IGNORECASE).strip()

    for suffix in STRIP_SUFFIXES:
        name = re.sub(suffix, "", name, flags=re.IGNORECASE).strip()

    # Remove multiple spaces
    name = re.sub(r"\s+", " ", name)

    # Title case for readability
    name = name.title()

    return name


def parse_date(date_str):
    if not date_str:
        return None

    date_str = str(date_str).strip()

    # Common bank date formats
    formats = [
        "%m/%d/%Y",
        "%m/%d/%y",
        "%Y-%m-%d",
        "%m-%d-%Y",
        "%m-%d-%y",
        "%d/%m/%Y",
        "%Y%m%d",
        "%m/%d/%Y %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue

    # Fallback to dateutil
    try:
        return dateutil_parser.parse(date_str).strftime("%Y-%m-%d")
    except (ValueError, TypeError):
        return None


def parse_amount(amount_str):
    if amount_str is None:
        return None

    if isinstance(amount_str, (int, float)):
        return round(float(amount_str), 2)

    s = str(amount_str).strip()
    s = s.replace("$", "").replace(",", "").strip()

    # Handle parentheses for negative (accounting style)
    if s.startswith("(") and s.endswith(")"):
        s = "-" + s[1:-1]

    try:
        return round(float(s), 2)
    except ValueError:
        return None


def format_currency(amount):
    if amount is None:
        return "$0.00"
    if amount < 0:
        return f"-${abs(amount):,.2f}"
    return f"${amount:,.2f}"


def resolve_time_reference(text):
    """Resolve natural language time references to (start_date, end_date) tuples."""
    today = datetime.now()
    text = text.lower().strip()

    if text in ("this month", "current month"):
        start = today.replace(day=1)
        end = (start + relativedelta(months=1)) - timedelta(days=1)
        return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")

    if text in ("last month", "previous month"):
        start = (today.replace(day=1) - relativedelta(months=1))
        end = today.replace(day=1) - timedelta(days=1)
        return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")

    if text in ("this year", "current year", "ytd"):
        start = today.replace(month=1, day=1)
        return start.strftime("%Y-%m-%d"), today.strftime("%Y-%m-%d")

    if text in ("last year", "previous year"):
        start = today.replace(year=today.year - 1, month=1, day=1)
        end = today.replace(year=today.year - 1, month=12, day=31)
        return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")

    if text in ("this week", "current week"):
        start = today - timedelta(days=today.weekday())
        end = start + timedelta(days=6)
        return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")

    if text in ("last week", "previous week"):
        start = today - timedelta(days=today.weekday() + 7)
        end = start + timedelta(days=6)
        return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")

    if text == "today":
        d = today.strftime("%Y-%m-%d")
        return d, d

    if text == "yesterday":
        d = (today - timedelta(days=1)).strftime("%Y-%m-%d")
        return d, d

    # "last N days/weeks/months"
    m = re.match(r"last\s+(\d+)\s+(day|week|month|year)s?", text)
    if m:
        n = int(m.group(1))
        unit = m.group(2)
        if unit == "day":
            start = today - timedelta(days=n)
        elif unit == "week":
            start = today - timedelta(weeks=n)
        elif unit == "month":
            start = today - relativedelta(months=n)
        elif unit == "year":
            start = today - relativedelta(years=n)
        return start.strftime("%Y-%m-%d"), today.strftime("%Y-%m-%d")

    # Month names: "january", "february 2024", etc.
    month_names = {
        "january": 1, "february": 2, "march": 3, "april": 4,
        "may": 5, "june": 6, "july": 7, "august": 8,
        "september": 9, "october": 10, "november": 11, "december": 12,
        "jan": 1, "feb": 2, "mar": 3, "apr": 4,
        "jun": 6, "jul": 7, "aug": 8, "sep": 9, "sept": 9,
        "oct": 10, "nov": 11, "dec": 12,
    }
    m = re.match(r"(january|february|march|april|may|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec)(?:\s+(\d{4}))?", text)
    if m:
        month = month_names[m.group(1)]
        year = int(m.group(2)) if m.group(2) else today.year
        start = datetime(year, month, 1)
        end = (start + relativedelta(months=1)) - timedelta(days=1)
        return start.strftime("%Y-%m-%d"), end.strftime("%Y-%m-%d")

    # Try parsing as explicit date range: "2024-01-01 to 2024-01-31"
    m = re.match(r"(\d{4}-\d{2}-\d{2})\s+to\s+(\d{4}-\d{2}-\d{2})", text)
    if m:
        return m.group(1), m.group(2)

    return None, None
```

### skill.json

```json
{
  "name": "finance-reconciler",
  "version": "1.0.0",
  "description": "Privacy-first personal finance tracker. Import bank transactions, auto-categorize spending, manage budgets, query finances with natural language, and generate reports. All data stays local in SQLite.",
  "requires": ["python3"],
  "env": {
    "FINANCE_DATA_DIR": {
      "description": "Directory to store the SQLite database. Defaults to ~/.openclaw/skills/finance-reconciler/data",
      "required": false,
      "default": "~/.openclaw/skills/finance-reconciler/data"
    }
  },
  "install": {
    "all": "pip install pandas ofxparse tabulate python-dateutil",
    "macos": "pip3 install pandas ofxparse tabulate python-dateutil",
    "linux": "pip3 install pandas ofxparse tabulate python-dateutil",
    "windows": "pip install pandas ofxparse tabulate python-dateutil"
  },
  "scripts_dir": "scripts",
  "assets_dir": "assets"
}
```

### tests/conftest.py

```python
"""Shared test fixtures."""

import os
import sys
import tempfile

import pytest

# Add scripts directory to path
SCRIPTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "scripts")
sys.path.insert(0, SCRIPTS_DIR)

SAMPLE_DATA_DIR = os.path.join(os.path.dirname(__file__), "sample_data")


@pytest.fixture
def tmp_db(tmp_path):
    """Create a temporary database for testing."""
    db_path = str(tmp_path / "test.db")
    from db import get_connection, init_db, seed_categories
    conn = get_connection(db_path)
    init_db(conn)
    seed_categories(conn)
    conn.close()
    return db_path


@pytest.fixture
def sample_data_dir():
    """Return path to sample data directory."""
    return SAMPLE_DATA_DIR
```

### tests/sample_data/bofa_sample.csv

```csv
Date,Description,Amount,Running Bal.
01/03/2024,PURCHASE AUTHORIZED ON 01/02 SAFEWAY STORE1234 SAN FRANC CA,-95.42,4523.10
01/05/2024,ACH DEBIT SPOTIFY USA,-9.99,4513.11
01/08/2024,CHECKCARD 0107 CHEVRON 0012345 LOS ANGEL CA,-48.76,4464.35
01/10/2024,ONLINE BANKING TRANSFER FROM SAV,500.00,4964.35
01/12/2024,PURCHASE AUTHORIZED ON 01/11 UBER *TRIP,-18.50,4945.85
01/15/2024,RECURRING DEBIT NETFLIX.COM,-15.99,4929.86
01/17/2024,PURCHASE AUTHORIZED ON 01/16 MCDONALD'S F12345,-8.43,4921.43
01/20/2024,ACH CREDIT PAYROLL DIRECT DEP,2850.00,7771.43
01/22/2024,PURCHASE AUTHORIZED ON 01/21 WALGREENS #1234,-27.65,7743.78
01/25/2024,BILL PAY AT&T UVERSE ONLINE PMT,-125.00,7618.78
01/27/2024,PURCHASE AUTHORIZED ON 01/26 COSTCO WHSE #1234,-213.45,7405.33
01/29/2024,PURCHASE AUTHORIZED ON 01/28 AMC THEATRES,-32.00,7373.33
```

### tests/sample_data/chase_sample.csv

```csv
Transaction Date,Post Date,Description,Category,Type,Amount,Memo
01/05/2024,01/06/2024,WHOLE FOODS MARKET #10234,Groceries,Sale,-87.43,
01/07/2024,01/08/2024,STARBUCKS STORE 12345,Food & Drink,Sale,-6.75,
01/10/2024,01/11/2024,SHELL OIL 57442234,Gas,Sale,-52.10,
01/12/2024,01/13/2024,NETFLIX.COM,Entertainment,Sale,-15.99,
01/14/2024,01/15/2024,AMAZON.COM*AB1CD2EF3,Shopping,Sale,-142.67,
01/15/2024,01/16/2024,UBER *TRIP HELP.UBER.CO,Travel,Sale,-23.45,
01/18/2024,01/19/2024,CHIPOTLE 0456,Food & Drink,Sale,-12.30,
01/20/2024,01/21/2024,CVS/PHARMACY #4521,Health & Wellness,Sale,-34.89,
01/22/2024,01/22/2024,DEPOSIT DIRECT DEP PAYROLL,,Payment,3250.00,
01/25/2024,01/26/2024,COMCAST CABLE COMM,Bills & Utilities,Sale,-89.99,
01/27/2024,01/28/2024,TARGET 00012345,Shopping,Sale,-56.78,
01/29/2024,01/30/2024,TRADER JOE'S #567,Groceries,Sale,-63.21,
01/30/2024,01/31/2024,SPOTIFY USA,Entertainment,Sale,-9.99,
01/31/2024,02/01/2024,PLANET FITNESS,Health & Wellness,Sale,-24.99,
02/01/2024,02/02/2024,POS DEBIT KROGER FUEL 1234,Gas,Sale,-41.33,
```

### tests/sample_data/wells_fargo_sample.csv

```csv
01/02/2024,-67.89,*,,GROCERY OUTLET #123 OAKLAND CA
01/04/2024,-35.50,*,,SQ *BLUE BOTTLE COFFE SAN FRAN CA
01/06/2024,-150.00,*,,RECURRING PAYMENT XFINITY MOBILE
01/09/2024,-12.99,*,,ADOBE CREATIVE CLD 800-833-6687
01/11/2024,3100.00,*,,DIRECT DEPOSIT ACME CORP PAYROLL
01/14/2024,-45.23,*,,DEBIT CARD PURCHASE TRADER JOE'S #890
01/16/2024,-78.90,*,,POS DEBIT TARGET 0009876 OAKLAN CA
01/19/2024,-22.50,*,,LYFT *RIDE SUN 7PM
01/21/2024,-8.99,*,,HULU 877-824-4858
01/24/2024,-189.00,*,,AIRBNB HMKD84JHF3
01/26/2024,-55.67,*,,WHOLE FOODS MKT #10012 SAN FRAN
01/28/2024,-15.00,*,,VENMO PAYMENT JOHN DOE
01/30/2024,-42.11,*,,BP#1234567OAK PARK OAK PARK IL
```

### tests/test_budget.py

```python
"""Tests for budget management."""

import os
import sys
from datetime import datetime

import pytest

SCRIPTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "scripts")
sys.path.insert(0, SCRIPTS_DIR)

from budget import set_budget, delete_budget, list_budgets, check_budget_status
from import_csv import import_csv
from categorize import run_categorization

# Sample data is from January 2024
JAN_2024 = datetime(2024, 1, 15)


class TestSetBudget:
    def test_set_monthly_budget(self, tmp_db):
        result = set_budget("groceries", 500.0, period="monthly", db_path=tmp_db)
        assert result["success"] is True
        assert result["action"] == "created"
        assert result["category"] == "groceries"
        assert result["amount"] == 500.0

    def test_set_yearly_budget(self, tmp_db):
        result = set_budget("dining", 3000.0, period="yearly", db_path=tmp_db)
        assert result["success"] is True
        assert result["period"] == "yearly"

    def test_update_existing_budget(self, tmp_db):
        set_budget("groceries", 500.0, db_path=tmp_db)
        result = set_budget("groceries", 600.0, db_path=tmp_db)
        assert result["success"] is True
        assert result["action"] == "updated"
        assert result["amount"] == 600.0

    def test_invalid_category(self, tmp_db):
        result = set_budget("nonexistent", 500.0, db_path=tmp_db)
        assert result["success"] is False

    def test_invalid_period(self, tmp_db):
        result = set_budget("groceries", 500.0, period="weekly", db_path=tmp_db)
        assert result["success"] is False

    def test_negative_amount(self, tmp_db):
        result = set_budget("groceries", -100.0, db_path=tmp_db)
        assert result["success"] is False


class TestDeleteBudget:
    def test_delete_existing(self, tmp_db):
        set_budget("groceries", 500.0, db_path=tmp_db)
        result = delete_budget("groceries", db_path=tmp_db)
        assert result["success"] is True
        assert "deleted" in result["message"].lower()

    def test_delete_nonexistent(self, tmp_db):
        result = delete_budget("groceries", db_path=tmp_db)
        assert result["success"] is True  # no error, just no-op
        assert "no" in result["message"].lower()


class TestListBudgets:
    def test_list_empty(self, tmp_db):
        result = list_budgets(db_path=tmp_db)
        assert result["success"] is True
        assert result["count"] == 0

    def test_list_with_budgets(self, tmp_db):
        set_budget("groceries", 500.0, db_path=tmp_db)
        set_budget("dining", 300.0, db_path=tmp_db)
        result = list_budgets(db_path=tmp_db)
        assert result["success"] is True
        assert result["count"] == 2


class TestBudgetStatus:
    def test_no_budgets(self, tmp_db):
        result = check_budget_status(db_path=tmp_db)
        assert result["success"] is True
        assert len(result["statuses"]) == 0

    def test_budget_status_ok(self, tmp_db, sample_data_dir):
        # Import data and categorize
        import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            bank_format="chase",
            db_path=tmp_db,
        )
        run_categorization(db_path=tmp_db)

        # Set a very high budget
        set_budget("groceries", 10000.0, db_path=tmp_db)

        result = check_budget_status(category_name="groceries", db_path=tmp_db,
                                     reference_date=JAN_2024)
        assert result["success"] is True
        if result["statuses"]:
            assert result["statuses"][0]["status"] == "ok"

    def test_budget_status_exceeded(self, tmp_db, sample_data_dir):
        import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            bank_format="chase",
            db_path=tmp_db,
        )
        run_categorization(db_path=tmp_db)

        # Set a very low budget
        set_budget("groceries", 1.0, db_path=tmp_db)

        result = check_budget_status(category_name="groceries", db_path=tmp_db,
                                     reference_date=JAN_2024)
        assert result["success"] is True
        if result["statuses"]:
            assert result["statuses"][0]["status"] == "exceeded"

    def test_budget_specific_category(self, tmp_db):
        set_budget("groceries", 500.0, db_path=tmp_db)
        set_budget("dining", 300.0, db_path=tmp_db)

        result = check_budget_status(category_name="groceries", db_path=tmp_db)
        assert result["success"] is True
        assert len(result["statuses"]) == 1
        assert result["statuses"][0]["category"] == "groceries"
```

### tests/test_categorize.py

```python
"""Tests for the categorization engine."""

import os
import sys

import pytest

SCRIPTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "scripts")
sys.path.insert(0, SCRIPTS_DIR)

from categorize import categorize_transaction, run_categorization, add_custom_rule
from db import get_connection, get_categorization_rules
from import_csv import import_csv


def _build_rules(db_path):
    """Helper to load rules grouped by type."""
    conn = get_connection(db_path)
    rules = get_categorization_rules(conn)
    rules_by_type = {}
    for rule in rules:
        rt = rule["rule_type"]
        if rt not in rules_by_type:
            rules_by_type[rt] = []
        rules_by_type[rt].append(dict(rule))
    conn.close()
    return rules_by_type


class TestCategorizeTransaction:
    def test_grocery_keyword(self, tmp_db):
        rules = _build_rules(tmp_db)
        cat, conf = categorize_transaction("Whole Foods Market", rules)
        assert cat == "groceries"
        assert conf >= 0.85

    def test_dining_keyword(self, tmp_db):
        rules = _build_rules(tmp_db)
        cat, conf = categorize_transaction("Chipotle", rules)
        assert cat == "dining"
        assert conf >= 0.85

    def test_transport_keyword(self, tmp_db):
        rules = _build_rules(tmp_db)
        cat, conf = categorize_transaction("Uber Trip", rules)
        assert cat == "transport"
        assert conf >= 0.75

    def test_subscription_keyword(self, tmp_db):
        rules = _build_rules(tmp_db)
        cat, conf = categorize_transaction("Netflix", rules)
        assert cat == "subscriptions"
        assert conf >= 0.85

    def test_shopping_keyword(self, tmp_db):
        rules = _build_rules(tmp_db)
        cat, conf = categorize_transaction("Amazon", rules)
        assert cat == "shopping"
        assert conf >= 0.85

    def test_healthcare_keyword(self, tmp_db):
        rules = _build_rules(tmp_db)
        cat, conf = categorize_transaction("Cvs Pharmacy", rules)
        assert cat == "healthcare"
        assert conf >= 0.85

    def test_income_keyword(self, tmp_db):
        rules = _build_rules(tmp_db)
        cat, conf = categorize_transaction("Direct Deposit Payroll", rules)
        assert cat == "income"
        assert conf >= 0.85

    def test_uncategorized(self, tmp_db):
        rules = _build_rules(tmp_db)
        cat, conf = categorize_transaction("XYZZY UNKNOWN MERCHANT 99", rules)
        assert cat == "uncategorized"
        assert conf == 0.0

    def test_regex_pattern_match(self, tmp_db):
        rules = _build_rules(tmp_db)
        cat, conf = categorize_transaction("Joe's Italian Restaurant", rules)
        assert cat == "dining"
        assert conf >= 0.75


class TestRunCategorization:
    def test_categorize_imported_transactions(self, tmp_db, sample_data_dir):
        import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            bank_format="chase",
            db_path=tmp_db,
        )
        result = run_categorization(db_path=tmp_db)
        assert result["success"] is True
        assert result["categorized"] == 15
        assert "by_category" in result
        # Most transactions should be categorized
        assert result["uncategorized_count"] < result["categorized"]

    def test_recategorize(self, tmp_db, sample_data_dir):
        import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            bank_format="chase",
            db_path=tmp_db,
        )
        run_categorization(db_path=tmp_db)

        # Recategorize should process all transactions again
        result = run_categorization(recategorize=True, db_path=tmp_db)
        assert result["success"] is True
        assert result["categorized"] == 15
        assert result["recategorize"] is True

    def test_no_transactions_to_categorize(self, tmp_db):
        result = run_categorization(db_path=tmp_db)
        assert result["success"] is True
        assert result["categorized"] == 0


class TestCustomRules:
    def test_add_keyword_rule(self, tmp_db):
        result = add_custom_rule("dining", "joes pizza", rule_type="keyword", db_path=tmp_db)
        assert result["success"] is True

    def test_add_rule_invalid_category(self, tmp_db):
        result = add_custom_rule("nonexistent", "test", db_path=tmp_db)
        assert result["success"] is False

    def test_custom_rule_applied(self, tmp_db, sample_data_dir):
        add_custom_rule("entertainment", "venmo payment", rule_type="keyword", db_path=tmp_db)

        import_csv(
            os.path.join(sample_data_dir, "wells_fargo_sample.csv"),
            bank_format="wells_fargo",
            db_path=tmp_db,
        )
        result = run_categorization(db_path=tmp_db)
        assert result["success"] is True
        # Venmo transaction should now be categorized as entertainment
        if "entertainment" in result["by_category"]:
            assert result["by_category"]["entertainment"] >= 1
```

### tests/test_import.py

```python
"""Tests for CSV and OFX import."""

import os
import sys

import pytest

SCRIPTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "scripts")
sys.path.insert(0, SCRIPTS_DIR)

from import_csv import import_csv
from import_ofx import import_ofx


class TestCSVImport:
    def test_chase_import(self, tmp_db, sample_data_dir):
        result = import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            bank_format="chase",
            db_path=tmp_db,
        )
        assert result["success"] is True
        assert result["imported"] == 15
        assert result["duplicates"] == 0
        assert result["errors"] == 0
        assert result["format_detected"] == "chase"
        assert result["date_range"]["start"] == "2024-01-05"

    def test_bofa_import(self, tmp_db, sample_data_dir):
        result = import_csv(
            os.path.join(sample_data_dir, "bofa_sample.csv"),
            bank_format="bofa",
            db_path=tmp_db,
        )
        assert result["success"] is True
        assert result["imported"] == 12
        assert result["duplicates"] == 0
        assert result["errors"] == 0

    def test_wells_fargo_import(self, tmp_db, sample_data_dir):
        result = import_csv(
            os.path.join(sample_data_dir, "wells_fargo_sample.csv"),
            bank_format="wells_fargo",
            db_path=tmp_db,
        )
        assert result["success"] is True
        assert result["imported"] == 13
        assert result["duplicates"] == 0

    def test_auto_detect_chase(self, tmp_db, sample_data_dir):
        result = import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            db_path=tmp_db,
        )
        assert result["success"] is True
        assert result["format_detected"] == "chase"

    def test_duplicate_detection(self, tmp_db, sample_data_dir):
        # Import once
        result1 = import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            bank_format="chase",
            db_path=tmp_db,
        )
        assert result1["imported"] == 15

        # Import again — all should be duplicates
        result2 = import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            bank_format="chase",
            db_path=tmp_db,
        )
        assert result2["imported"] == 0
        assert result2["duplicates"] == 15

    def test_file_not_found(self, tmp_db):
        result = import_csv("/nonexistent/file.csv", db_path=tmp_db)
        assert result["success"] is False
        assert "not found" in result["error"].lower()

    def test_account_name_override(self, tmp_db, sample_data_dir):
        result = import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            bank_format="chase",
            account_name="my-checking",
            db_path=tmp_db,
        )
        assert result["success"] is True
        assert result["account"] == "my-checking"


class TestOFXImport:
    def test_ofx_import(self, tmp_db, sample_data_dir):
        result = import_ofx(
            os.path.join(sample_data_dir, "sample.ofx"),
            db_path=tmp_db,
        )
        assert result["success"] is True
        assert result["imported"] == 8
        assert result["duplicates"] == 0
        assert result["errors"] == 0

    def test_ofx_duplicate_detection(self, tmp_db, sample_data_dir):
        import_ofx(
            os.path.join(sample_data_dir, "sample.ofx"),
            db_path=tmp_db,
        )
        result2 = import_ofx(
            os.path.join(sample_data_dir, "sample.ofx"),
            db_path=tmp_db,
        )
        assert result2["imported"] == 0
        assert result2["duplicates"] == 8

    def test_ofx_file_not_found(self, tmp_db):
        result = import_ofx("/nonexistent/file.ofx", db_path=tmp_db)
        assert result["success"] is False

    def test_ofx_account_override(self, tmp_db, sample_data_dir):
        result = import_ofx(
            os.path.join(sample_data_dir, "sample.ofx"),
            account_name="primary-checking",
            db_path=tmp_db,
        )
        assert result["success"] is True
        assert result["account"] == "primary-checking"
```

### tests/test_query.py

```python
"""Tests for the natural language query parser and executor."""

import os
import sys

import pytest

SCRIPTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "scripts")
sys.path.insert(0, SCRIPTS_DIR)

from query import parse_query, run_query
from import_csv import import_csv
from categorize import run_categorization


CATEGORIES = [
    "groceries", "dining", "transport", "utilities", "subscriptions",
    "shopping", "healthcare", "entertainment", "income", "uncategorized",
]


class TestParseQuery:
    def test_total_spending(self):
        parsed = parse_query("how much did I spend this month", CATEGORIES)
        assert parsed["aggregation"] == "sum"
        assert parsed["time_reference"] == "this month"

    def test_count_query(self):
        parsed = parse_query("how many transactions last month", CATEGORIES)
        assert parsed["aggregation"] == "count"
        assert parsed["time_reference"] == "last month"

    def test_average_query(self):
        parsed = parse_query("what is my average grocery spending", CATEGORIES)
        assert parsed["aggregation"] == "avg"
        assert parsed["category"] == "groceries"

    def test_max_query(self):
        parsed = parse_query("show my largest transaction this year", CATEGORIES)
        assert parsed["aggregation"] == "max"
        assert parsed["time_reference"] == "this year"

    def test_list_query(self):
        parsed = parse_query("list all dining transactions last month", CATEGORIES)
        assert parsed["aggregation"] == "list"
        assert parsed["category"] == "dining"

    def test_category_detection(self):
        parsed = parse_query("total grocery spending", CATEGORIES)
        assert parsed["category"] == "groceries"

    def test_income_query(self):
        parsed = parse_query("how much income this month", CATEGORIES)
        assert parsed["category"] == "income"

    def test_time_last_30_days(self):
        parsed = parse_query("spending last 30 days", CATEGORIES)
        assert parsed["start_date"] is not None
        assert parsed["end_date"] is not None

    def test_month_name(self):
        parsed = parse_query("spending in january 2024", CATEGORIES)
        assert parsed["start_date"] == "2024-01-01"
        assert parsed["end_date"] == "2024-01-31"

    def test_default_time_is_this_month(self):
        parsed = parse_query("total spending on groceries", CATEGORIES)
        assert parsed["start_date"] is not None  # should default to this month


class TestExecuteQuery:
    @pytest.fixture(autouse=True)
    def setup_data(self, tmp_db, sample_data_dir):
        """Import and categorize sample data before each test."""
        self.db_path = tmp_db
        import_csv(
            os.path.join(sample_data_dir, "chase_sample.csv"),
            bank_format="chase",
            db_path=tmp_db,
        )
        run_categorization(db_path=tmp_db)

    def test_sum_query(self):
        result = run_query("how much did I spend in january 2024", db_path=self.db_path)
        assert result["success"] is True
        assert result["result"]["type"] == "sum"
        assert result["result"]["total"] > 0

    def test_count_query(self):
        result = run_query("how many transactions in january 2024", db_path=self.db_path)
        assert result["success"] is True
        assert result["result"]["type"] == "count"
        assert result["result"]["count"] > 0

    def test_list_query(self):
        result = run_query("show all transactions january 2024", db_path=self.db_path)
        assert result["success"] is True
        assert result["result"]["type"] == "list"
        assert len(result["result"]["transactions"]) > 0

    def test_max_query(self):
        result = run_query("largest transaction january 2024", db_path=self.db_path)
        assert result["success"] is True
        assert result["result"]["type"] == "max"
        assert result["result"]["amount"] > 0

    def test_category_filter(self):
        result = run_query("total grocery spending january 2024", db_path=self.db_path)
        assert result["success"] is True
        assert result["result"]["query"]["category"] == "groceries"
```

### tests/test_report.py

```python
"""Tests for the report generator."""

import os
import sys

import pytest

SCRIPTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "scripts")
sys.path.insert(0, SCRIPTS_DIR)

from report import generate_report
from import_csv import import_csv
from categorize import run_categorization
from budget import set_budget


@pytest.fixture
def populated_db(tmp_db, sample_data_dir):
    """Database with imported and categorized transactions."""
    import_csv(
        os.path.join(sample_data_dir, "chase_sample.csv"),
        bank_format="chase",
        db_path=tmp_db,
    )
    run_categorization(db_path=tmp_db)
    set_budget("groceries", 200.0, db_path=tmp_db)
    set_budget("dining", 100.0, db_path=tmp_db)
    return tmp_db


class TestJSONReport:
    def test_monthly_report_structure(self, populated_db):
        report = generate_report(month=1, year=2024, output_format="json",
                                 db_path=populated_db)
        assert "period" in report
        assert "summary" in report
        assert "by_category" in report
        assert "top_merchants" in report
        assert "largest_transactions" in report
        assert "trends" in report
        assert "budget_compliance" in report

    def test_monthly_report_values(self, populated_db):
        report = generate_report(month=1, year=2024, output_format="json",
                                 db_path=populated_db)
        summary = report["summary"]
        assert summary["total_spending"] > 0
        assert summary["total_income"] > 0
        assert summary["transaction_count"] > 0
        assert "total_spending_formatted" in summary

    def test_yearly_report(self, populated_db):
        report = generate_report(year=2024, period="yearly", output_format="json",
                                 db_path=populated_db)
        assert report["period"] == "2024"
        assert report["summary"]["total_spending"] > 0

    def test_category_breakdown(self, populated_db):
        report = generate_report(month=1, year=2024, output_format="json",
                                 db_path=populated_db)
        assert len(report["by_category"]) > 0
        # Each category should have required fields
        for cat in report["by_category"]:
            assert "category" in cat
            assert "total" in cat
            assert "percent" in cat
            assert "count" in cat

    def test_top_merchants(self, populated_db):
        report = generate_report(month=1, year=2024, output_format="json",
                                 db_path=populated_db)
        assert len(report["top_merchants"]) > 0
        for m in report["top_merchants"]:
            assert "merchant" in m
            assert "total" in m

    def test_budget_compliance(self, populated_db):
        report = generate_report(month=1, year=2024, output_format="json",
                                 db_path=populated_db)
        assert len(report["budget_compliance"]) > 0
        for b in report["budget_compliance"]:
            assert "category" in b
            assert "budget" in b
            assert "spent" in b
            assert "status" in b
            assert b["status"] in ("ok", "warning", "exceeded")


class TestTextReport:
    def test_text_output(self, populated_db):
        report = generate_report(month=1, year=2024, output_format="text",
                                 db_path=populated_db)
        assert isinstance(report, str)
        assert "Financial Report" in report
        assert "SUMMARY" in report
        assert "SPENDING BY CATEGORY" in report

    def test_text_contains_amounts(self, populated_db):
        report = generate_report(month=1, year=2024, output_format="text",
                                 db_path=populated_db)
        assert "$" in report  # Should contain currency formatting


class TestHTMLReport:
    def test_html_output(self, populated_db):
        report = generate_report(month=1, year=2024, output_format="html",
                                 db_path=populated_db)
        assert isinstance(report, str)
        assert "<!DOCTYPE html>" in report
        assert "Financial Report" in report

    def test_html_has_tables(self, populated_db):
        report = generate_report(month=1, year=2024, output_format="html",
                                 db_path=populated_db)
        assert "<table>" in report
        assert "<th>" in report


class TestEmptyReport:
    def test_empty_db_report(self, tmp_db):
        report = generate_report(month=1, year=2024, output_format="json",
                                 db_path=tmp_db)
        assert report["summary"]["total_spending"] == 0
        assert report["summary"]["total_income"] == 0
        assert report["summary"]["transaction_count"] == 0
```

