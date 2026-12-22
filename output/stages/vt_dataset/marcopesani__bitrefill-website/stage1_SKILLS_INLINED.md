---
name: bitrefill-website
description: "Help users accomplish tasks on Bitrefill (bitrefill.com): browse and search gift cards, mobile top-ups, and eSIMs; get product and pricing info; buy and pay with crypto or card; redeem, activate, or use purchases. Use when the user mentions Bitrefill, gift cards, phone top-up, eSIM for travel, or paying with Bitcoin/Lightning for digital goods."
metadata:
  author: bitrefill
  version: "1.1"
---

# Bitrefill Website Skill

Use this skill when the user wants to do anything on **Bitrefill** (bitrefill.com): learn about products, search, compare, buy, or use what they bought. Bitrefill sells digital goods (gift cards, mobile top-ups, eSIMs) and offers Bitcoin/Lightning services; payment can be crypto or card. All products are delivered digitally and usually instantly.

## When to Use This Skill

Activate when the user:
- Mentions **Bitrefill** or bitrefill.com
- Wants to **buy** gift cards, mobile top-up, or eSIM (with crypto or card)
- Asks how to **search**, **find**, or **compare** products on Bitrefill
- Needs **information** (pricing, availability, country restrictions, denominations)

If the request is vague (e.g. "I need a gift"), ask what type of product and for whom (country/interests).

## Quick Decision: What Does the User Want to Do?

```
User intent?
├─ Learn what Bitrefill offers / product types     → See "Product types at a glance" below; details in references/product-types.md
├─ Search or browse for a product                 → references/search-and-browse.md
└─ Get detailed info (price, country, how it works)→ references/search-and-browse.md
```

## Product Types at a Glance

| Product type | What it is | Main URL | Load details when needed |
|--------------|------------|----------|---------------------------|
| **Gift cards** | Digital gift cards (shopping, streaming, gaming, food, travel) | bitrefill.com/{country}/{lang}/gift-cards/ | references/product-types.md, references/supported-categories.md |
| **Mobile top-ups** | Prepaid airtime/data for a phone number (200+ countries) | bitrefill.com/refill/ | references/product-types.md |
| **eSIMs** | Travel data plans (data-only, QR activation, 190+ countries) | bitrefill.com/esim/all-destinations or bitrefill.com/{country}/{lang}/esims/ | references/product-types.md |
| **Bitcoin / Lightning** | Channel opening, liquidity, payment tools | bitrefill.com (relevant sections) | references/product-types.md (brief) |
| **Account & Auth** | Signup, login, password reset, referral program | bitrefill.com/signup, /login | references/account-and-auth.md |

**Critical:** Many products are **country- or region-specific**. Always confirm or infer the user's country (and, for top-ups, carrier) before recommending a product or flow.

- **Country in URL:** The first path segment is **country**, the second is **language** (e.g. `/us/en/gift-cards/`, `/mx/es/gift-cards/`). The country segment filters the **inventory shown** to gift cards usable in that country. To see a specific country's inventory, use that country in the URL.
- **Geolock:** Purchasability is enforced at **IP level**, not by the URL. If a product is not purchasable, it is due to the user's IP/location, not the country chosen in the URL.

## Task Flows (High Level)

### Browse or search

1. Identify **product type** (gift card / top-up / eSIM) and **country** (and carrier for top-ups if known).
2. For **quick discovery** of gift cards, send the user directly to search results: `https://www.bitrefill.com/{country}/{lang}/gift-cards/?q={query}` (e.g. `https://www.bitrefill.com/us/en/gift-cards/?q=amazon`) — no need to navigate from the home page.
3. For **eSIM discovery by destination**, send the user to **bitrefill.com/esim/all-destinations** to browse 190+ countries/regions.
4. Otherwise direct to the right section or use site search; help filter by category, brand, or amount.
5. For depth (categories, brands, denominations): **references/search-and-browse.md**, **references/supported-categories.md**.
6. **Category = path.** To list a category (or subcategory), use `/{country}/{lang}/gift-cards/{category-slug}/`.
7. **Subcategories:** Some categories have subcategories (e.g. travel → flights, train, bus). Same path pattern; slug = subcategory.
8. **Listings filters & sort:** Gift-card listings (all / category / subcategory) support query params: **filters** — `redemptionMethod` (online|instore), `minRating` (2–5), `minRewards` (1–10 cashback); **sort** — `s=2` (A–Z), `s=3` (recently added), `s=4` (cashback); default = popularity. See references/search-and-browse.md.

## Tips and Common Pitfalls

- **Country first:** Use the country in the URL to show the right inventory (cards usable in that country). Region-locked products (e.g. Amazon US vs UK) are the main source of errors — align product country with the user's.
- **Geolock vs URL:** Whether a product can be bought is determined by the user's IP (geolock), not by the country in the URL. The URL only controls which inventory is listed.
- **Refunds:** Digital goods are typically non-refundable once delivered; set expectations before purchase.

## Agent Tools

Use the right tool for each task:

| Tool | When to use |
|------|-------------|
| **Official API** (`api.bitrefill.com/v2`) | Primary for product search, product details, purchases, order management. Requires auth (Bearer token or Basic auth). See [docs.bitrefill.com](https://docs.bitrefill.com) for full reference. |
| **MCP endpoint** (`api.bitrefill.com/mcp`) | For Claude Code integration. Provides search-products, product-details, buy-products, list-invoices, list-orders tools via JSON-RPC/SSE. Connect with: `claude mcp add --transport http bitrefill https://api.bitrefill.com/mcp` |
| **Chrome DevTools** | Only for visual flows not covered by the API: signup, login, account creation, visual page inspection. |
| **NOT recommended: scraping** | Cloudflare blocks all automated access to www.bitrefill.com. Do not use firecrawl or direct scraping — requests return 403. |

> **How we verified:** URLs and flows verified via chrome-devtools + API probing on bitrefill.com (2026-02-19).

## References

Load only when the agent needs more detail:

| Reference | Use when |
|-----------|----------|
| [product-types](references/product-types.md) | Explaining gift cards vs top-ups vs eSIMs, or how each works on the site |
| [search-and-browse](references/search-and-browse.md) | User wants to find or filter products |
| [supported-categories](references/supported-categories.md) | Listing categories or popular brands (gift cards, etc.) |

## [Additional Markdown]

### references/product-types.md

# Product Types on Bitrefill

Bitrefill offers four main product families. Use this reference when the user needs to understand what each type is, where to find it on the site, or how it works.

## Gift Cards

**What they are:** Digital gift cards for brands (shopping, streaming, gaming, food, travel). Delivered as redeemable codes, usually by email and on the order page.

**On the site:** bitrefill.com/{country}/{lang}/gift-cards/ — filter by category, country, or search by brand.

**Important:**
- **Region-locked:** Most brands have per-country cards (e.g. Amazon US, UK, DE). Always match the user's (or recipient's) country.
- **Denominations:** Fixed tiers (e.g. $25, $50) or custom amounts depending on brand. Shown on each product page.
- **Use:** User redeems the code on the brand's website or app. See references/use-and-activate.md.

**Categories (from API):** automobiles, top-products, retail, apparel, health-beauty, home, electronics, pets, food, restaurants, food-delivery, streaming, games, travel, entertainment, and many more. Full list: references/supported-categories.md.

---

## Mobile Top-ups

**What they are:** Prepaid airtime (and sometimes data bundles) applied directly to a phone number. Available in 200+ countries.

**On the site:** bitrefill.com/refill/ — select country, then carrier, then amount.

**Important:**
- **Carrier and number:** User must provide the phone number and (if needed) select the correct carrier. The site often detects carrier from number.
- **Denominations:** Vary by carrier and country; shown after selecting carrier.
- **Refill subcategories (from API):** refill, data, pin, bundles, dth.
- **Delivery:** Airtime is applied to the number shortly after payment (usually minutes).
- **Use:** No code to redeem; confirm balance on the phone or carrier account. See references/use-and-activate.md.

---

## eSIMs

**What they are:** Data-only travel plans. User installs an eSIM via QR code; no physical SIM. For use when traveling (190+ countries).

**On the site:** Browse all: bitrefill.com/esim/all-destinations. Locale listing and product pages: bitrefill.com/{country}/{lang}/esims/. Single product URLs follow `/{country}/{lang}/esims/bitrefill-esim-{destination-slug}/` (e.g. Japan, Global, Taiwan).

**Important:**
- **Data only:** No voice/SMS; data only.
- **Durations:** e.g. 1, 7, 15, 30 days; data caps vary (e.g. 1GB to unlimited).
- **Regional plans:** Some plans cover multiple countries (e.g. Europe, Asia).
- **Activation:** QR code provided after purchase; install eSIM before or during travel. Compatible with most modern smartphones (e.g. iPhone XS+, recent Android). See references/use-and-activate.md.

---

## Bitcoin & Lightning Services

**What they are:** Services for Bitcoin and Lightning Network users (e.g. channel opening, liquidity, payment tools).

**On the site:** Relevant sections linked from the main site and product catalog. Less central than gift cards, top-ups, and eSIMs for typical “buy something” flows.

**When to mention:** If the user asks about paying with Bitcoin or Lightning, point to checkout options (see references/buy-and-checkout.md). If they ask specifically about Lightning channels or liquidity, direct them to the Bitcoin/Lightning sections on bitrefill.com.

---

## Account & Authentication

**What it is:** Signup, login, password reset, and account management on Bitrefill.

**On the site:** bitrefill.com/signup and bitrefill.com/login (no locale prefix on auth pages).

**When to mention:** If the user wants to create an account, log in, reset a password, access order history, or use the referral program. See references/account-and-auth.md for full details.

### references/search-and-browse.md

# Search and Browse on Bitrefill

Use this reference when the user wants to **find** a product: search by brand, browse by category, or filter by country/amount.

## Entry Points by Product Type

| Product type      | Main URL                              | How to narrow down |
|-------------------|---------------------------------------|---------------------|
| Gift cards        | bitrefill.com/{country}/{lang}/gift-cards/ | Category, country, brand search |
| Mobile top-ups    | bitrefill.com/refill/                 | Country → carrier → amount |
| eSIMs             | bitrefill.com/{country}/{lang}/esims/ | Country/region → data/duration |
| eSIM all-destinations | bitrefill.com/esim/all-destinations | Browse 190+ countries/regions; then open locale-specific product page |
| All categories    | bitrefill.com/categories              | Overview of everything |

## Country in URL vs Geolock

- **Country in URL:** URL path is **country** then **language** (e.g. `/us/en/gift-cards/`, `/mx/es/gift-cards/`). The country segment **filters which gift cards are listed** — only those usable in that country. To see a specific country's inventory, use that country as the first path segment.
- **Geolock:** Enforced at **IP level**. Whether a product is purchasable depends on the user's IP/location, not on the country in the URL. A product may appear in the listing but be unavailable at checkout if the user's IP is outside the allowed region.

## How to Search

- **Quick discovery (direct URL):** Use `https://www.bitrefill.com/{country}/{lang}/gift-cards/?q={query}` — e.g. `https://www.bitrefill.com/us/en/gift-cards/?q=amazon`. The page **prioritizes in-country products** but **shows results from all countries**. Search covers **gift cards, phone top-ups, and eSIMs**.
- **Site search:** Use the search on bitrefill.com (brand names, product names) to jump to relevant product pages.
- **Gift cards:** Search by brand or browse categories. Use the **country in the URL** to focus on cards usable in that country (in-country results are prioritized).
- **Top-ups:** No generic "search"; at bitrefill.com/refill/, user selects **country** first, then **carrier** (or enter number for carrier detection), then **amount**.
- **eSIMs:** Filter by **destination country or region**, then by **data size** and **validity** (e.g. 7 days, 30 days).

## eSIM discovery

- For "which countries/regions exist" or "browse all eSIMs": send the user to **https://www.bitrefill.com/esim/all-destinations**.
- From that hub, "View plans" links go to `/{country}/{lang}/esims/bitrefill-esim-{slug}/` (locale may differ by user; slug is country/region name in kebab-case, e.g. `bitrefill-esim-japan`, `bitrefill-esim-global`, `bitrefill-esim-taiwan`).

## Listing Filters and Sort (Gift Cards)

Applicable to **all gift-card listings** (all gift cards, category, or subcategory), e.g. `/{country}/{lang}/gift-cards/` or `/{country}/{lang}/gift-cards/food/`.

| Param | Values | Description |
|-------|--------|-------------|
| `redemptionMethod` | `online`, `instore` | Redemption method filter |
| `minRating` | `2`, `3`, `4`, `5` | Minimum review vote (stars) |
| `minRewards` | `1`–`10` | Minimum cashback (rewards) |
| `s` | `2` = A–Z, `3` = recently added, `4` = cashback | Sort; default = popularity |

**Example:** `https://www.bitrefill.com/us/en/gift-cards/food/?minRating=5&minRewards=4&redemptionMethod=instore`  
**Sort example:** `https://www.bitrefill.com/us/en/gift-cards/?s=2` (A–Z).

## Filters That Matter

1. **Country / region**  
   Set via **URL** (first path segment = country, e.g. `/us/en/`) to show inventory for that country. Most gift cards and all top-ups/eSIMs are country- or region-specific. Establish the user's country (and for top-ups, carrier) before recommending a product.

2. **Category (gift cards)**  
   Shopping, Entertainment, Gaming, Food & Delivery, Travel, etc. Helps when the user says "streaming" or "gaming" rather than a brand. See references/supported-categories.md for full list.

3. **Brand**  
   When the user names a brand (e.g. Amazon, Steam), search or go directly to that brand’s page and then check country/denomination.

4. **Denomination / amount**  
   Shown on the product page. For gift cards, fixed or custom; for top-ups, carrier-specific; for eSIMs, data + duration.

## Suggested Flow for the Agent

1. **Clarify:** Product type (gift card / top-up / eSIM) and country (and carrier for top-ups if possible).
2. **Direct:** Send user to the right URL (gift-cards, refill, esims) or use search.
3. **Remind:** Check country and (for gift cards) denomination so the card is usable for the recipient.

## URL Patterns

Bitrefill uses different URL patterns depending on the page:

- **Category listing (gift cards):** `/{country}/{lang}/gift-cards/{category-slug}/` — use the path for a category or subcategory (e.g. `/us/en/gift-cards/flights/`). Do not use `?category=...` for “only this category”; it can return the full catalog filtered. Add listing filters/sort as query params (see "Listing Filters and Sort" above).
- **Locale-prefixed:** `/{country}/{lang}/gift-cards/`, `/{country}/{lang}/esims/`. Single eSIM: `/{country}/{lang}/esims/bitrefill-esim-{destination-slug}/`. Product: `/{country}/{lang}/gift-cards/{product-slug}/`.
- **Query-param locale:** `/refill/?hl=it`, `/card/?hl=it` — older pages use `?hl=` parameter
- **No locale:** `/login`, `/signup`, `/refer-a-friend`, `/blog/`, `/esim/all-destinations` (eSIM hub)

For “which X are supported” or “how does this work,” use **help.bitrefill.com** or the product page; category pages often don’t expose full product/coverage lists in static HTML.

## Internal Search Endpoint

The site uses `/api/omni` as its internal product search endpoint (browser-only, requires cookies). For programmatic access, use the official API at `api.bitrefill.com/v2` instead.

For a full list of categories and popular brands, use references/supported-categories.md.

### references/supported-categories.md

# Supported Product Categories

Categories sourced from the Bitrefill `/api/omni` response. For the latest offerings and availability, always check [bitrefill.com](https://www.bitrefill.com).

## Gift Cards

Digital gift cards for popular brands, delivered as redeemable codes.

### Categories (from API)

| Category slug | Description |
|---------------|-------------|
| automobiles | Automotive brands |
| top-products | Most popular products |
| all-gift-cards | All available gift cards |
| retail | General retail stores |
| apparel | Clothing and fashion |
| health-beauty | Health and beauty products |
| home | Home and household |
| electronics | Electronics and tech |
| pets | Pet supplies and services |
| food | Food and groceries |
| restaurants | Restaurant gift cards |
| food-delivery | Food delivery services |
| payment-cards | Prepaid payment cards |
| multi-brand | Multi-brand / multi-store cards |
| groceries | Grocery stores |
| streaming | Streaming services (video, music) |
| games | Gaming platforms and credits |
| travel | General travel |
| flights | Flight bookings |
| cruises | Cruise bookings |
| train | Train travel |
| bus | Bus travel |
| car-rental | Car rental services |
| pharmacy | Pharmacy and drugstores |
| music | Music services and stores |
| entertainment | Entertainment and media |
| literature | Books and reading |
| experiences | Experience gifts |
| gifts | General gift options |
| voip | VoIP and calling services |
| utility-bills | Utility bill payments |
| digital-wallet | Digital wallet top-ups |
| online-marketplaces | Online marketplace credits |
| online-travel-agencies | OTA credits (Booking, etc.) |
| accommodation | Hotel and accommodation |
| department-stores | Department store cards |
| sports-n-outdoors | Sports and outdoor brands |
| phone-services | Phone service credits |
| transportation | Transportation services |
| gasoline | Fuel and gas stations |
| vpn | VPN service subscriptions |
| payment-voucher | Payment vouchers |
| kids | Kids and family |
| amazon | Amazon gift cards (all regions) |
| bitcoin | Bitcoin-related products |
| game-stores | Game store credits |
| in-game-currencies | In-game currency top-ups |
| cosmetics | Cosmetics and beauty |
| spa | Spa and wellness |
| natural-herbal-care | Natural and herbal care |
| electricity | Electricity bill payments |

Availability is per country. Many brands have region-specific cards (e.g. Amazon US, UK, DE).

## Mobile Top-ups (Refills)

Prepaid airtime and data for mobile numbers in 200+ countries.

### Subcategories (from API)

| Category slug | Description |
|---------------|-------------|
| refill | Standard airtime top-up |
| data | Data-only packages |
| pin | PIN-based top-ups |
| bundles | Combined voice + data bundles |
| dth | Direct-to-home (TV recharge) |

- Most major carriers supported.
- Top-up is applied to the phone number.
- Denominations vary by carrier and country.

## eSIMs

Travel data plans for 190+ countries.

- **Discovery hub:** Full list and browse by All / Country / Region at **bitrefill.com/esim/all-destinations**.
- Product slugs are kebab-case (e.g. `bitrefill-esim-japan`, `bitrefill-esim-global`, `bitrefill-esim-taiwan`).
- Data-only (no voice/SMS).
- Durations: e.g. 1, 7, 15, 30 days; data from around 1GB to unlimited.
- Regional plans (e.g. Europe, Asia, Americas).
- Activate via QR code; install before or during travel.
- Compatible with most modern smartphones (e.g. iPhone XS+, recent Android).

## Bitcoin & Lightning Services

- Lightning channel opening and liquidity services.
- Bitcoin payment processing tools.

## General Notes

- **Country restrictions:** Many products are region-locked. Verify the user's country matches the product.
- **Denominations:** Gift card values typically from about $5 to $500, depending on brand.
- **Currency:** Prices can be shown in the user's local currency; crypto is converted at checkout.
- **Catalog changes:** Bitrefill adds and updates brands and products; use the site or API for the current catalog.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "marcopesani",
  "slug": "bitrefill-website",
  "displayName": "Shop on Bitrefill",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771519313037,
    "commit": "https://github.com/openclaw/skills/commit/63de19386d92a920adeb4834446196e8fce1b90d"
  },
  "history": []
}
```

