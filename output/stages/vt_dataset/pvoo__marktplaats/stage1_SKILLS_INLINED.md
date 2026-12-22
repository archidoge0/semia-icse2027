---
name: marktplaats
description: Search Marktplaats.nl classifieds across all categories with filtering support.
homepage: https://www.marktplaats.nl
metadata: {"clawdbot":{"emoji":"🇳🇱","requires":{"bins":["node"]}}}
---

# Marktplaats Skill

Search any Marktplaats category, filter by condition/delivery, list categories, and fetch listing details.

## CLI

```bash
npm install -g {baseDir}

# Search
marktplaats-search "<query>" [options]
  -n, --limit <num>         Number of results (default: 10, max: 100)
  -c, --category <id>       Category ID (top-level)
  --min-price <cents>       Minimum price in euro cents
  --max-price <cents>       Maximum price in euro cents
  --sort <relevance|date|price-asc|price-desc>
  --param key=value         Filter by attribute (repeatable)
  --details [target]        Fetch details for "first" result or URL/ID
  --json                    Output raw JSON

# Categories
marktplaats-categories            # main categories
marktplaats-categories <id>       # sub-categories for a category
  --json                          Output raw JSON
```

## Filters

Common filters work with `--param`:

| Filter | Values |
|--------|--------|
| `condition` | Nieuw, Refurbished, Zo goed als nieuw, Gebruikt, Niet werkend |
| `delivery` | Ophalen, Verzenden |
| `buyitnow` | true (Direct Kopen only) |

English aliases also work: `new`, `used`, `like-new`, `pickup`, `shipping`

## Examples

```bash
# New laptops only
marktplaats-search "laptop" --param condition=Nieuw

# Used cameras with shipping
marktplaats-search "camera" --param condition=Gebruikt --param delivery=Verzenden

# Cars under €15k
marktplaats-search "bmw 330d" --category 96 --max-price 1500000

# Furniture, pickup only
marktplaats-search "eettafel" --param delivery=Ophalen --sort price-asc

# Get details for first result
marktplaats-search "iphone" -n 1 --details first

# List all categories
marktplaats-categories

# BMW sub-categories
marktplaats-categories 96
```

## Programmatic API (ESM)

```js
import { searchListings, fetchCategories, getListingDetails } from '{baseDir}';

// Search with filters
const results = await searchListings({
  query: 'espresso machine',
  params: { condition: 'Nieuw', delivery: 'Verzenden' },
  limit: 10,
});

// Get categories
const categories = await fetchCategories();  // top-level
const bmw = await fetchCategories(96);       // BMW sub-categories

// Fetch listing details
const details = await getListingDetails(results.listings[0].vipUrl);
```

## Notes

- Prices are in **euro cents** (€15,000 = 1500000)
- Results include full URLs to listings
- Use `--json` to see all available facets and filter keys
- Filter hints are shown after search results

## [Additional Markdown]

### README.md

# Marktplaats CLI & JS Client

Search Marktplaats.nl classifieds with a clean CLI and JavaScript client. Works for all categories, supports attribute filtering, and includes a detail fetcher.

## Install

```bash
npm install -g .
# or use locally with: npx marktplaats-search "road bike"
```

Requires Node 18+ (uses built-in `fetch`).

## CLI

### Search

```bash
marktplaats-search "<query>" [options]

Options:
  -n, --limit <num>         Number of results (default 10, max 100)
  -c, --category <id>       Category ID (top-level)
  --min-price <cents>       Minimum price in euro cents
  --max-price <cents>       Maximum price in euro cents
  --sort <relevance|date|price-asc|price-desc>
  --param key=value         Filter by attribute (repeatable)
  --details [target]        Fetch detail page for "first" result or a URL/ID
  --json                    Output raw JSON from the API
  -h, --help                Show help
```

### Filters

Filter results with `--param`:

| Filter | Values |
|--------|--------|
| `condition` | Nieuw, Refurbished, Zo goed als nieuw, Gebruikt, Niet werkend |
| `delivery` | Ophalen, Verzenden |
| `buyitnow` | true (Direct Kopen only) |

English aliases work too: `new`, `used`, `like-new`, `broken`, `pickup`, `shipping`

### Examples

```bash
# New laptops only
marktplaats-search "laptop" --param condition=Nieuw

# Used cameras with shipping
marktplaats-search "camera" --param condition=Gebruikt --param delivery=Verzenden

# BMW under €15k, sorted by price
marktplaats-search "bmw 330d" --category 96 --max-price 1500000 --sort price-asc

# Furniture, pickup only
marktplaats-search "eettafel" --param delivery=Ophalen

# Get full details for first result
marktplaats-search "iphone" -n 1 --details first
```

### Categories

```bash
marktplaats-categories            # main categories
marktplaats-categories <id>       # sub-categories

Options:
  --json        Output raw JSON
  -h, --help    Show help
```

Examples:

```bash
marktplaats-categories           # Show all 36 main categories
marktplaats-categories 91        # Cars sub-categories (BMW, Audi, etc.)
marktplaats-categories 504       # Home & Living sub-categories
```

## Programmatic API

```js
import { searchListings, fetchCategories, getListingDetails } from 'marktplaats';

// Search with filters
const results = await searchListings({
  query: 'espresso machine',
  limit: 10,
  params: { condition: 'Nieuw', delivery: 'Verzenden' },
});

console.log(`Found ${results.total} results`);
results.listings.forEach(listing => {
  console.log(`${listing.title} - ${listing.priceDisplay}`);
});

// Get categories
const categories = await fetchCategories();  // top-level
const bmw = await fetchCategories(96);       // BMW sub-categories

// Fetch listing details
const details = await getListingDetails(results.listings[0].vipUrl);
console.log(details.description);
```

## API Reference

### searchListings(options)

Search for listings.

**Options:**
- `query` (string, required) - Search query
- `limit` (number) - Max results (default: 10, max: 100)
- `categoryId` (number) - Category ID filter
- `minPrice` (number) - Min price in cents
- `maxPrice` (number) - Max price in cents
- `sort` ('relevance' | 'date' | 'price-asc' | 'price-desc')
- `params` (object) - Attribute filters like `{ condition: 'Nieuw' }`

**Returns:** `{ listings, total, facets, categories, raw }`

### fetchCategories(parentId?)

Get category options.

**Returns:** `{ categories, facets, raw }`

### getListingDetails(urlOrPath)

Fetch details from a listing page.

**Returns:** `{ url, description, priceDisplay, images, structuredData, contentLength }`

## Notes

- Prices are in **euro cents** (€15,000 = 1500000)
- Results include full clickable URLs
- Use `--json` to explore all available facets and filter options
- Filter hints are shown after each search

## Testing

```bash
npm test
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pvoo",
  "slug": "marktplaats",
  "displayName": "Marktplaats",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1767735501201,
    "commit": "https://github.com/clawdbot/skills/commit/0a22e54fe3e24b454845e9e976f1deff6d27d8a5"
  },
  "history": []
}
```

### bin/marktplaats-categories.js

```javascript
#!/usr/bin/env node
import { fetchCategories } from '../src/index.js';

const HELP_TEXT = `
Marktplaats categories explorer

Usage:
  marktplaats-categories            Show all main categories
  marktplaats-categories <id>       Show sub-categories for the given category

Options:
  --json          Output raw JSON
  -h, --help      Show this help

Examples:
  marktplaats-categories
  marktplaats-categories 91        # Sub-categories for Cars
  marktplaats-categories 504       # Sub-categories for Home & Living
`.trim();

/**
 * Render category rows to stdout.
 * @param {Array} categories Category list from the API.
 */
function printCategories(categories) {
  if (!categories || categories.length === 0) {
    console.log('No categories returned.');
    return;
  }
  for (const cat of categories) {
    const label = cat.label || cat.name || 'Unnamed';
    console.log(`${String(cat.id).padEnd(8)} ${label}`);
  }
}

/**
 * Render a short list of available filters from facets.
 * @param {Array} facets Facet list from the API.
 */
function printFilters(facets) {
  if (!facets || facets.length === 0) return;
  console.log('\nFilters you can use in search (pass with --param):');
  for (const facet of facets.slice(0, 8)) {
    const label = facet.label || facet.key || 'Filter';
    const param = facet.queryParameterName || facet.urlParameterName || facet.key || 'param';
    const values = facet.categories?.slice(0, 4)?.map((c) => c.label || c.name)?.join(' | ')
      || facet.attributeGroup?.slice(0, 4)?.map((a) => a.attributeValueLabel)?.join(' | ')
      || '';
    console.log(`  ${label} → use ?${param}=... ${values ? `(${values}${facet.categories?.length > 4 || facet.attributeGroup?.length > 4 ? ' ...' : ''})` : ''}`);
  }
}

async function main() {
  const argv = process.argv.slice(2);
  const showHelp = argv.includes('-h') || argv.includes('--help');
  const json = argv.includes('--json');
  const parentArg = argv.find((arg) => !arg.startsWith('-'));
  const parentId = parentArg ? Number(parentArg) : undefined;

  if (showHelp) {
    console.log(HELP_TEXT);
    process.exit(0);
  }

  if (parentArg && Number.isNaN(parentId)) {
    console.error('Category ID must be a number.');
    process.exit(1);
  }

  try {
    const result = await fetchCategories(parentId);
    if (json) {
      console.log(JSON.stringify(result.raw, null, 2));
      process.exit(0);
    }

    if (parentId == null) {
      console.log('Main categories:\n');
    } else {
      console.log(`Sub-categories for ${parentId}:\n`);
    }

    printCategories(result.categories);
    printFilters(result.facets);

    if (parentId == null) {
      console.log('\nTip: marktplaats-search "<query>" --json shows facets for additional filters.');
    } else {
      console.log('\nTip: Use --param <key>=<value> with marktplaats-search using the filter keys above.');
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
```

### bin/marktplaats-search.js

```javascript
#!/usr/bin/env node
import {
  getListingDetails,
  searchListings,
  summarizeListing,
} from '../src/index.js';

const HELP_TEXT = `
Marktplaats search (all categories)

Usage:
  marktplaats-search "<query>" [options]

Options:
  -n, --limit <num>         Number of results (default: 10, max: 100)
  -c, --category <id>       Category ID filter (top-level category)
  --min-price <cents>       Minimum price in euro cents
  --max-price <cents>       Maximum price in euro cents
  --sort <relevance|date|price-asc|price-desc>
  --param key=value         Filter by attribute (e.g., condition=Nieuw, delivery=Ophalen)
  --details [target]        Fetch details for a listing (use "first" or pass a URL/vip path)
  --json                    Output raw JSON from the API
  -h, --help                Show this help

Examples:
  marktplaats-search "dining table" --sort date
  marktplaats-search "iphone 14" --category 820 --max-price 75000
  marktplaats-search "honda motorcycle" -n 5 --details first
  marktplaats-search "bmw 330d" --min-price 500000 --max-price 1200000 --sort price-asc
  marktplaats-search "laptop" --param condition=Nieuw --param delivery=Verzenden
`.trim();

/**
 * Print CLI help text.
 */
function showHelp() {
  console.log(HELP_TEXT);
}

/**
 * Parse a numeric flag value.
 * @param {string} label Display label for errors.
 * @param {string|undefined} value Raw flag value.
 * @returns {number} Parsed integer.
 */
function parseInteger(label, value) {
  const parsed = Number(value);
  if (Number.isNaN(parsed)) {
    throw new Error(`${label} must be a number.`);
  }
  return parsed;
}

/**
 * Parse CLI arguments into search options.
 * @param {string[]} argv Raw CLI args (process.argv.slice(2)).
 * @returns {{
 *  query: string;
 *  limit?: number;
 *  categoryId?: number;
 *  minPrice?: number;
 *  maxPrice?: number;
 *  sort?: 'relevance'|'date'|'price-asc'|'price-desc';
 *  json: boolean;
 *  help: boolean;
 *  detailsTarget?: string | null;
 *  params: Record<string, string|number>;
 * }}
 */
function parseArgs(argv) {
  const queryParts = [];
  const options = {
    json: false,
    help: false,
    sort: 'relevance',
    detailsTarget: null,
    params: {},
  };

  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    switch (arg) {
      case '-h':
      case '--help':
        options.help = true;
        break;
      case '-n':
      case '--limit':
        options.limit = parseInteger('Limit', argv[++i]);
        break;
      case '-c':
      case '--category':
        options.categoryId = parseInteger('Category ID', argv[++i]);
        break;
      case '--min-price':
        options.minPrice = parseInteger('Minimum price', argv[++i]);
        break;
      case '--max-price':
        options.maxPrice = parseInteger('Maximum price', argv[++i]);
        break;
      case '--sort':
        options.sort = argv[++i];
        break;
      case '--json':
        options.json = true;
        break;
      case '--param': {
        const raw = argv[++i];
        if (!raw || !raw.includes('=')) {
          throw new Error('Use --param key=value');
        }
        const [key, ...rest] = raw.split('=');
        options.params[key] = rest.join('=');
        break;
      }
      case '--details': {
        const next = argv[i + 1];
        if (next && !next.startsWith('-')) {
          options.detailsTarget = next;
          i += 1;
        } else {
          options.detailsTarget = 'first';
        }
        break;
      }
      default:
        if (!arg.startsWith('-')) {
          queryParts.push(arg);
        } else {
          throw new Error(`Unknown argument: ${arg}`);
        }
    }
  }

  const query = queryParts.join(' ').trim();
  if (!options.help && query.length === 0) {
    throw new Error('Please provide a search query (e.g., marktplaats-search "camping tent").');
  }

  return { ...options, query };
}

/**
 * Render a listing to stdout.
 * @param {import('../src/api.js').ListingSummary} listing Listing to print.
 * @param {number} index Position in the results.
 */
function printListing(listing, index) {
  console.log(`${index + 1}. ${listing.title}`);
  console.log(`   Price: ${listing.priceDisplay}${listing.location ? ` | Location: ${listing.location}` : ''}`);
  if (listing.attributes.length > 0) {
    console.log(`   Details: ${listing.attributes.slice(0, 5).join(' | ')}`);
  }
  if (listing.postedAt) {
    console.log(`   Posted: ${listing.postedAt}`);
  }
  if (listing.vipUrl) {
    console.log(`   URL: ${listing.vipUrl}`);
  }
  console.log('');
}

/**
 * Fetch listing details and print a concise summary.
 * @param {string} target Listing identifier, URL, or vip path.
 */
async function fetchAndPrintDetails(target) {
  console.log(`Fetching details for ${target} ...`);
  const details = await getListingDetails(target);
  if (details.description) {
    const snippet = details.description.slice(0, 400);
    console.log(`Description: ${snippet}${details.description.length > 400 ? '…' : ''}`);
  } else {
    console.log('Description: unavailable');
  }
  if (details.priceDisplay) {
    console.log(`Price (from page): ${details.priceDisplay}`);
  }
  if (details.images.length > 0) {
    console.log(`Images: ${details.images.slice(0, 3).join(', ')}${details.images.length > 3 ? ' ...' : ''}`);
  }
  console.log(`Source: ${details.url}`);
  console.log('');
}

/**
 * Show top facets to help users add filters via --param.
 * @param {Array} facets Facets returned by the API.
 */
function printFacetHints(facets) {
  if (!facets || facets.length === 0) return;
  console.log('Filters you can pass with --param:');
  for (const facet of facets.slice(0, 8)) {
    const label = facet.label || facet.key || 'Filter';
    const param = facet.queryParameterName || facet.urlParameterName || facet.key || 'param';
    const sample =
      facet.categories?.slice(0, 3)?.map((c) => c.label || c.name)?.join(' | ') ||
      facet.attributeGroup?.slice(0, 3)?.map((a) => a.attributeValueLabel)?.join(' | ') ||
      '';
    console.log(`  ${label} → ${param}${sample ? ` (e.g., ${sample}${facet.categories?.length > 3 || facet.attributeGroup?.length > 3 ? ' ...' : ''})` : ''}`);
  }
  console.log('');
}

async function main() {
  let args;
  try {
    args = parseArgs(process.argv.slice(2));
  } catch (error) {
    console.error(`Error: ${error.message}`);
    console.error('Use --help to see available options.');
    process.exit(1);
  }

  if (args.help) {
    showHelp();
    process.exit(0);
  }

  try {
    const result = await searchListings({
      query: args.query,
      limit: args.limit,
      categoryId: args.categoryId,
      minPrice: args.minPrice,
      maxPrice: args.maxPrice,
      sort: args.sort,
      params: args.params,
    });

    if (args.json) {
      console.log(JSON.stringify(result.raw, null, 2));
      process.exit(0);
    }

    if (result.listings.length === 0) {
      console.log(`No results found for "${args.query}".`);
      process.exit(0);
    }

    console.log(`Showing ${result.listings.length} of ${result.total} results for "${args.query}".\n`);
    result.listings.forEach((listing, idx) => printListing(listing, idx));

    if (args.detailsTarget) {
      const target = args.detailsTarget === 'first' ? result.listings[0]?.vipUrl || result.listings[0]?.id : args.detailsTarget;
      if (!target) {
        console.error('No listings returned to fetch details for.');
        process.exit(1);
      }
      await fetchAndPrintDetails(target);
    }

    printFacetHints(result.facets);

    const firstFacet = result.facets.find((facet) => facet?.key === 'RelevantCategories');
    if (firstFacet?.categories?.length) {
      const suggestions = firstFacet.categories
        .slice(0, 3)
        .map((cat) => `${cat.label} (id: ${cat.id})`)
        .join(' | ');
      console.log(`Top related categories: ${suggestions}`);
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
```

### package.json

```json
{
  "name": "marktplaats",
  "version": "0.3.0",
  "description": "Marktplaats search CLI and lightweight JS client for all categories.",
  "type": "module",
  "bin": {
    "marktplaats-search": "./bin/marktplaats-search.js",
    "marktplaats-categories": "./bin/marktplaats-categories.js"
  },
  "exports": "./src/index.js",
  "files": [
    "bin",
    "src",
    "README.md",
    "LICENSE",
    "SKILL.md"
  ],
  "scripts": {
    "test": "node ./bin/marktplaats-search.js --help && node ./bin/marktplaats-categories.js --help"
  },
  "keywords": [
    "marktplaats",
    "classifieds",
    "search",
    "cli"
  ],
  "engines": {
    "node": ">=18"
  },
  "license": "MIT",
  "author": "Paul Voorschot"
}
```

### src/api.js

```javascript
#!/usr/bin/env node
/**
 * Core Marktplaats client with search, category lookup, and optional detail fetch.
 *
 * All functions are small, dependency-free, and return normalized objects that
 * work across categories (cars, parts, home goods, etc.).
 */

const BASE_URL = 'https://www.marktplaats.nl/lrp/api/search';
const DEFAULT_HEADERS = {
  'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
  'Accept': 'application/json',
};

/**
 * Common attribute value IDs for filtering.
 * These are universal across Marktplaats categories.
 */
const ATTRIBUTE_IDS = {
  condition: {
    'Nieuw': 30,
    'nieuw': 30,
    'new': 30,
    'Refurbished': 14050,
    'refurbished': 14050,
    'Zo goed als nieuw': 31,
    'zo goed als nieuw': 31,
    'like-new': 31,
    'Gebruikt': 32,
    'gebruikt': 32,
    'used': 32,
    'Niet werkend': 13940,
    'niet werkend': 13940,
    'broken': 13940,
  },
  delivery: {
    'Ophalen': 33,
    'ophalen': 33,
    'pickup': 33,
    'Verzenden': 34,
    'verzenden': 34,
    'shipping': 34,
  },
  buyitnow: {
    'Direct Kopen': 14055,
    'direct kopen': 14055,
    'true': 14055,
    '1': 14055,
  },
};

/**
 * @typedef {Object} SearchOptions
 * @property {string} query Human-friendly search query (required).
 * @property {number} [limit] Maximum number of results (default 10, max 100).
 * @property {number} [categoryId] Optional category ID (l1CategoryId).
 * @property {number} [minPrice] Minimum price in euro cents.
 * @property {number} [maxPrice] Maximum price in euro cents.
 * @property {'relevance'|'date'|'price-asc'|'price-desc'} [sort] Sorting strategy.
 * @property {Record<string, string|number>} [params] Additional raw query parameters passed through to the API.
 * @property {number[]} [attributeIds] Attribute value IDs for filtering (advanced).
 */

/**
 * @typedef {Object} ListingSummary
 * @property {string} id Listing identifier (stringified).
 * @property {string} title Listing title.
 * @property {number|null} priceCents Price in euro cents (null when not provided).
 * @property {string} priceDisplay Human readable price text.
 * @property {string|null} location Location label (city or region when available).
 * @property {string|null} postedAt Raw date string from API.
 * @property {string|null} vipUrl Full URL to the listing page.
 * @property {string[]} attributes Key attributes (year, mileage, fuel, etc.).
 * @property {object} raw Raw listing payload for advanced consumers.
 */

/**
 * @typedef {Object} SearchResult
 * @property {ListingSummary[]} listings Normalized listings.
 * @property {number} total Total number of results reported by the API.
 * @property {Array} facets Raw facet data returned by the API.
 * @property {Array} categories Raw category options returned by the API.
 * @property {object} raw Full unmodified API response.
 */

/**
 * @typedef {Object} CategoriesResult
 * @property {Array} categories Category options (top-level or sub-categories).
 * @property {Array} facets Facet groups returned by the API (filters).
 * @property {object} raw Full unmodified API response.
 */

/**
 * @typedef {Object} ListingDetails
 * @property {string} url Fully qualified listing URL that was fetched.
 * @property {string|null} description Description text when available.
 * @property {string|null} priceDisplay Price pulled from structured data when present.
 * @property {string[]} images Image URLs if exposed in structured data.
 * @property {object|null} structuredData Parsed JSON-LD payload when available.
 * @property {number} contentLength Length of the fetched HTML payload (for debugging).
 */

/**
 * Convert friendly filter params to attribute IDs.
 * E.g., { condition: 'Nieuw', delivery: 'Verzenden' } → [30, 34]
 * @param {Record<string, string|number>} params User-provided params.
 * @returns {{ attributeIds: number[], passthrough: Record<string, string|number> }}
 */
function parseFilterParams(params) {
  const attributeIds = [];
  const passthrough = {};

  for (const [key, value] of Object.entries(params)) {
    const lowerKey = key.toLowerCase();
    
    // Check if this is a known attribute filter
    if (ATTRIBUTE_IDS[lowerKey]) {
      const id = ATTRIBUTE_IDS[lowerKey][value] || ATTRIBUTE_IDS[lowerKey][String(value).toLowerCase()];
      if (id) {
        attributeIds.push(id);
        continue;
      }
    }
    
    // Check if value is a direct attribute ID (number)
    if (key === 'attributeId' || key === 'id') {
      const numId = parseInt(value, 10);
      if (!isNaN(numId)) {
        attributeIds.push(numId);
        continue;
      }
    }
    
    // Pass through as raw param
    passthrough[key] = value;
  }

  return { attributeIds, passthrough };
}

/**
 * Validate and normalize search options.
 * @param {SearchOptions} options User provided options.
 * @returns {SearchOptions & {limit: number, sort: 'relevance'|'date'|'price-asc'|'price-desc', params: Record<string, string|number>, attributeIds: number[]}} Normalized options with defaults applied.
 */
function normalizeSearchOptions(options) {
  if (!options || typeof options.query !== 'string' || options.query.trim().length === 0) {
    throw new Error('A non-empty search query is required.');
  }

  // Parse filter params to extract attribute IDs
  const { attributeIds, passthrough } = parseFilterParams(options.params ?? {});

  const normalized = {
    query: options.query.trim(),
    limit: Math.min(Math.max(Number(options.limit ?? 10), 1), 100),
    categoryId: options.categoryId != null ? Number(options.categoryId) : undefined,
    minPrice: options.minPrice != null ? Number(options.minPrice) : undefined,
    maxPrice: options.maxPrice != null ? Number(options.maxPrice) : undefined,
    sort: options.sort ?? 'relevance',
    params: passthrough,
    attributeIds: [...attributeIds, ...(options.attributeIds ?? [])],
  };

  if (Number.isNaN(normalized.limit)) {
    throw new Error('Limit must be a number.');
  }
  if (normalized.sort && !['relevance', 'date', 'price-asc', 'price-desc'].includes(normalized.sort)) {
    throw new Error('Invalid sort option. Use relevance, date, price-asc, or price-desc.');
  }

  return normalized;
}

/**
 * Build the Marktplaats search URL.
 * @param {ReturnType<typeof normalizeSearchOptions>} options Normalized options.
 * @returns {string} Fully qualified search URL.
 */
function buildSearchUrl(options) {
  const params = new URLSearchParams({
    query: options.query,
    limit: options.limit.toString(),
  });

  if (options.categoryId != null) {
    params.set('l1CategoryId', options.categoryId.toString());
  }
  if (options.minPrice != null) {
    params.set('priceFrom', options.minPrice.toString());
  }
  if (options.maxPrice != null) {
    params.set('priceTo', options.maxPrice.toString());
  }

  if (options.sort === 'date') {
    params.set('sortBy', 'SORT_INDEX');
    params.set('sortOrder', 'DECREASING');
  } else if (options.sort === 'price-asc') {
    params.set('sortBy', 'PRICE');
    params.set('sortOrder', 'INCREASING');
  } else if (options.sort === 'price-desc') {
    params.set('sortBy', 'PRICE');
    params.set('sortOrder', 'DECREASING');
  }

  // Add attribute IDs for filtering
  if (options.attributeIds && options.attributeIds.length > 0) {
    options.attributeIds.forEach((id, idx) => {
      params.set(`attributesById[${idx}]`, id.toString());
    });
  }

  // Pass through any raw query parameters provided by the caller.
  for (const [key, value] of Object.entries(options.params)) {
    if (value != null) {
      params.set(key, String(value));
    }
  }

  return `${BASE_URL}?${params.toString()}`;
}

/**
 * Convert a raw listing from the Marktplaats API into a stable summary object.
 * @param {any} item Raw listing from the API.
 * @returns {ListingSummary} Normalized listing with useful fields.
 */
function normalizeListing(item) {
  const priceCents = typeof item?.priceInfo?.priceCents === 'number' ? item.priceInfo.priceCents : null;
  const priceType = item?.priceInfo?.priceType;
  const attributes = [];

  if (Array.isArray(item?.attributes)) {
    for (const attr of item.attributes) {
      if (attr?.key && attr?.value) {
        attributes.push(`${attr.key}: ${attr.value}`);
      }
    }
  }
  if (Array.isArray(item?.extendedAttributes)) {
    for (const attr of item.extendedAttributes) {
      if (attr?.key && attr?.value && !attributes.includes(`${attr.key}: ${attr.value}`)) {
        attributes.push(`${attr.key}: ${attr.value}`);
      }
    }
  }

  const priceDisplay = (() => {
    if (priceCents != null) {
      return `€${(priceCents / 100).toLocaleString('nl-NL')}`;
    }
    if (priceType === 'ON_REQUEST') return 'On request';
    if (priceType === 'NOT_APPLICABLE') return 'Not applicable';
    if (priceType === 'FAST_BID') return '€0';
    if (priceType === 'SEE_DESCRIPTION') return 'See description';
    return 'N/A';
  })();

  const location = item?.location?.cityName || item?.location?.countryName || null;
  const vipUrl = item?.vipUrl ? `https://www.marktplaats.nl${item.vipUrl}` : null;

  return {
    id: String(item?.itemId ?? item?.id ?? ''),
    title: item?.title ?? 'Untitled',
    priceCents,
    priceDisplay,
    location,
    postedAt: item?.date ?? null,
    vipUrl,
    attributes,
    raw: item,
  };
}

/**
 * Search Marktplaats listings.
 * @param {SearchOptions} options Search options.
 * @returns {Promise<SearchResult>} Search results with normalized listings.
 */
async function searchListings(options) {
  const normalizedOptions = normalizeSearchOptions(options);
  const url = buildSearchUrl(normalizedOptions);

  const response = await fetch(url, { headers: DEFAULT_HEADERS });
  if (!response.ok) {
    throw new Error(`Search failed with HTTP ${response.status}: ${response.statusText}`);
  }

  const data = await response.json();
  const rawListings = data.listings ?? [];

  return {
    listings: rawListings.map(normalizeListing),
    total: data.totalResultCount ?? rawListings.length,
    facets: data.facets ?? [],
    categories: data.searchCategoryOptions ?? [],
    raw: data,
  };
}

/**
 * Fetch category options from the Marktplaats API.
 * @param {number} [parentId] Optional parent category ID to fetch sub-categories.
 * @returns {Promise<CategoriesResult>} Categories and filter information.
 */
async function fetchCategories(parentId) {
  const params = new URLSearchParams({ query: '', limit: '0' });
  if (parentId != null) {
    params.set('l1CategoryId', parentId.toString());
  }

  const url = `${BASE_URL}?${params.toString()}`;
  const response = await fetch(url, { headers: DEFAULT_HEADERS });
  if (!response.ok) {
    throw new Error(`Categories fetch failed with HTTP ${response.status}: ${response.statusText}`);
  }

  const data = await response.json();

  // Extract category options from the response.
  const cats = data.searchCategoryOptions ?? [];
  const facets = data.facets ?? [];

  return { categories: cats, facets, raw: data };
}

/**
 * Fetch detailed information for a single listing by URL or VIP path.
 * @param {string} urlOrPath Full URL or vip path (e.g., /v/...).
 * @returns {Promise<ListingDetails>} Detailed information parsed from the listing page.
 */
async function getListingDetails(urlOrPath) {
  const fullUrl = urlOrPath.startsWith('http') ? urlOrPath : `https://www.marktplaats.nl${urlOrPath}`;

  const response = await fetch(fullUrl, {
    headers: {
      ...DEFAULT_HEADERS,
      Accept: 'text/html',
    },
  });
  if (!response.ok) {
    throw new Error(`Listing page fetch failed with HTTP ${response.status}: ${response.statusText}`);
  }

  const html = await response.text();

  // Extract structured JSON-LD data when available.
  let structuredData = null;
  const jsonLdMatch = html.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/i);
  if (jsonLdMatch) {
    try {
      structuredData = JSON.parse(jsonLdMatch[1]);
    } catch {
      // Ignore parse errors.
    }
  }

  // Extract description from meta tag or og:description.
  const descMatch = html.match(/<meta name="description" content="([^"]+)"/i) ||
                    html.match(/<meta property="og:description" content="([^"]+)"/i);
  const description = descMatch ? descMatch[1] : null;

  // Extract price from structured data or og:price.
  const priceMatch = html.match(/<meta property="product:price:amount" content="([^"]+)"/i);
  const priceDisplay = priceMatch ? `€${priceMatch[1]}` : structuredData?.offers?.price ? `€${structuredData.offers.price}` : null;

  // Extract image URLs from structured data.
  const images = [];
  if (structuredData?.image) {
    const imgList = Array.isArray(structuredData.image) ? structuredData.image : [structuredData.image];
    images.push(...imgList.map((img) => (typeof img === 'string' ? img : img?.url)).filter(Boolean));
  }

  return {
    url: fullUrl,
    description,
    priceDisplay,
    images,
    structuredData,
    contentLength: html.length,
  };
}

/**
 * Get attribute ID for a filter value.
 * @param {string} filterKey Filter key (e.g., 'condition', 'delivery').
 * @param {string} value Filter value (e.g., 'Nieuw', 'Ophalen').
 * @returns {number|null} Attribute ID or null if not found.
 */
function getAttributeId(filterKey, value) {
  const key = filterKey.toLowerCase();
  if (ATTRIBUTE_IDS[key]) {
    return ATTRIBUTE_IDS[key][value] || ATTRIBUTE_IDS[key][value.toLowerCase()] || null;
  }
  return null;
}

/**
 * List available filter values for a key.
 * @param {string} filterKey Filter key (e.g., 'condition', 'delivery').
 * @returns {string[]} Available values for the filter.
 */
function getFilterValues(filterKey) {
  const key = filterKey.toLowerCase();
  if (ATTRIBUTE_IDS[key]) {
    // Return unique labels (skip duplicates from case variants)
    const seen = new Set();
    return Object.keys(ATTRIBUTE_IDS[key]).filter(v => {
      const lower = v.toLowerCase();
      if (seen.has(lower)) return false;
      seen.add(lower);
      // Only return properly capitalized versions
      return v[0] === v[0].toUpperCase();
    });
  }
  return [];
}


/**
 * Create a one-line summary of a listing.
 * @param {ListingSummary} listing Normalized listing.
 * @returns {string} Summary string.
 */
function summarizeListing(listing) {
  const parts = [];
  parts.push(listing.title);
  parts.push(listing.priceDisplay);
  if (listing.location) parts.push(listing.location);
  if (listing.attributes.length > 0) parts.push(listing.attributes.slice(0, 3).join(' | '));
  return parts.join(' — ');
}

export {
  searchListings,
  fetchCategories,
  getListingDetails,
  getAttributeId,
  getFilterValues,
  summarizeListing,
  ATTRIBUTE_IDS,
};
```

### src/index.js

```javascript
export {
  searchListings,
  fetchCategories,
  getListingDetails,
  getAttributeId,
  getFilterValues,
  summarizeListing,
  ATTRIBUTE_IDS,
} from './api.js';
```

