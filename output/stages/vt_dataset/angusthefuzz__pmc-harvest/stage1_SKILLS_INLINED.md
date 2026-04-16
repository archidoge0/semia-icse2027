---
name: pmc-harvest
description: Fetch articles from PubMed Central using NCBI APIs. Search journals, retrieve full text via OAI-PMH, batch harvest for RAG pipelines. No API key required.
version: 1.0.0
author: Ania
metadata:
  clawdbot:
    emoji: "📚"
    requires:
      bins: ["node"]
---

# PMC Harvest

Fetch full-text articles from PubMed Central using official NCBI APIs.

## Features

- **E-utilities search** — Find articles by journal, year, query
- **OAI-PMH full text** — Retrieve complete article XML (open access only)
- **Batch harvesting** — Process multiple journals at once
- **Abstract fetch** — Lightweight retrieval for review queues
- **No API key required** — Uses public NCBI APIs (rate-limited)

## Usage

```bash
# Search a journal
node {baseDir}/scripts/pmc-harvest.js --search "J Stroke[journal]" --year 2025

# Fetch full text for a specific article
node {baseDir}/scripts/pmc-harvest.js --fetch PMC12345678

# Batch harvest from multiple journals
node {baseDir}/scripts/pmc-harvest.js --harvest journals.json --year 2025

# Test with known journals
node {baseDir}/scripts/pmc-harvest.js --test
```

## Options

| Flag | Description |
|------|-------------|
| `--search <query>` | PMC search query (use journal[name] format) |
| `--year <year>` | Filter by publication year |
| `--max <n>` | Max results (default: 100) |
| `--fetch <pmcid>` | Fetch full text for specific PMCID |
| `--harvest <file>` | Batch harvest from JSON journal list |
| `--test` | Run test with sample journals |

## Programmatic API

```javascript
const pmc = require('{baseDir}/lib/api.js');

// Search
const { count, pmcids } = await pmc.searchJournal('"J Stroke"[journal]', { year: 2025 });

// Get summaries
const summaries = await pmc.getSummaries(pmcids);

// Fetch full text
const { available, xml, reason } = await pmc.fetchFullText('PMC12345678');

// Parse JATS XML
const { title, abstract, body } = pmc.parseJATS(xml);

// Fetch abstract only (lightweight)
const { title, abstract } = await pmc.fetchAbstract('PMC12345678');
```

## Journal Query Examples

```javascript
const queries = {
  'Stroke': '"Stroke"[journal]',
  'Journal of Stroke': '"J Stroke"[journal]',
  'Stroke & Vascular Neurology': '"Stroke Vasc Neurol"[journal]',
  'European Stroke Journal': '"Eur Stroke J"[journal]',
  'BMC Neurology': '"BMC Neurol"[journal]'
};
```

## Limitations

- **OAI-PMH only returns open-access articles** — restricted content unavailable
- **Rate limits** — ~3 requests/second without API key
- **Peak hours** — NCBI recommends avoiding 5AM-9PM ET for large batches

## API Reference

This skill wraps NCBI's official APIs:

- **E-utilities**: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils`
  - `esearch.fcgi` — Search PMC
  - `esummary.fcgi` — Get article metadata
- **OAI-PMH**: `https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh`
  - `GetRecord` — Fetch full text XML

Full docs: https://www.ncbi.nlm.nih.gov/books/NBK25501/

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "angusthefuzz",
  "slug": "pmc-harvest",
  "displayName": "PMC Harvest",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771094361198,
    "commit": "https://github.com/openclaw/skills/commit/a345ff98c54df42f4ec5b92d960b13a560067f1a"
  },
  "history": []
}
```

### lib/api.js

```javascript
/**
 * PMC Harvest API Client
 * Direct NCBI API access - no API key required
 */

const https = require('https');
const zlib = require('zlib');
const { URL } = require('url');

const EUTILS_BASE = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils';
const OAI_BASE = 'https://pmc.ncbi.nlm.nih.gov/api/oai/v1/mh/';

// Rate limiting: NCBI requires 3 requests/second max without API key
const NCBI_DELAY_MS = 400;
let lastRequestTime = 0;

const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));

async function rateLimitedGet(url) {
  const now = Date.now();
  const elapsed = now - lastRequestTime;
  if (elapsed < NCBI_DELAY_MS) {
    await sleep(NCBI_DELAY_MS - elapsed);
  }
  lastRequestTime = Date.now();
  return httpGet(url);
}

/**
 * HTTP GET with redirect following and gzip handling
 */
function httpGet(url, redirects = 0) {
  return new Promise((resolve, reject) => {
    if (redirects > 5) {
      reject(new Error('Too many redirects'));
      return;
    }
    
    const parsedUrl = new URL(url);
    const options = {
      hostname: parsedUrl.hostname,
      path: parsedUrl.pathname + parsedUrl.search,
      method: 'GET',
      headers: {
        'Accept': '*/*',
        'Accept-Encoding': 'gzip, deflate',
        'User-Agent': 'PMC-Harvest/1.0'
      }
    };
    
    https.get(options, (res) => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        const location = res.headers.location;
        const redirectUrl = location.startsWith('http') ? location : new URL(location, parsedUrl.origin).href;
        return httpGet(redirectUrl, redirects + 1).then(resolve).catch(reject);
      }
      
      let stream = res;
      const encoding = res.headers['content-encoding'];
      if (encoding === 'gzip') {
        stream = res.pipe(zlib.createGunzip());
      } else if (encoding === 'deflate') {
        stream = res.pipe(zlib.createInflate());
      }
      
      let data = '';
      stream.on('data', chunk => data += chunk);
      stream.on('end', () => {
        if (res.statusCode >= 200 && res.statusCode < 300) {
          resolve(data);
        } else {
          reject(new Error(`HTTP ${res.statusCode}`));
        }
      });
      stream.on('error', reject);
    }).on('error', reject);
  });
}

/**
 * Search PMC for articles
 * @param {string} query - Search query (e.g., "J Stroke[journal]")
 * @param {object} options - { year, retmax, retstart }
 */
async function searchPMC(query, options = {}) {
  const { year, retmax = 100, retstart = 0 } = options;
  
  let fullQuery = query;
  if (year) {
    fullQuery += ` AND ${year}[pdat]`;
  }
  
  const params = new URLSearchParams({
    db: 'pmc',
    term: fullQuery,
    retmax,
    retstart,
    retmode: 'json',
    sort: 'pub_date'
  });
  
  const url = `${EUTILS_BASE}/esearch.fcgi?${params}`;
  const data = await rateLimitedGet(url);
  const json = JSON.parse(data);
  
  const count = parseInt(json.esearchresult?.count || 0);
  const ids = json.esearchresult?.idlist || [];
  const pmcids = ids.map(id => `PMC${id}`);
  
  return { count, pmcids, query: fullQuery };
}

/**
 * Get article summaries
 * @param {string[]} pmcids - Array of PMC IDs
 */
async function getSummaries(pmcids) {
  if (pmcids.length === 0) return [];
  
  const batchSize = 200;
  const results = [];
  
  for (let i = 0; i < pmcids.length; i += batchSize) {
    const batch = pmcids.slice(i, i + batchSize);
    const numericIds = batch.map(id => id.replace(/^PMC/i, ''));
    
    const params = new URLSearchParams({
      db: 'pmc',
      id: numericIds.join(','),
      retmode: 'json'
    });
    
    const url = `${EUTILS_BASE}/esummary.fcgi?${params}`;
    const data = await rateLimitedGet(url);
    const json = JSON.parse(data);
    
    const summaries = Object.entries(json.result || {})
      .filter(([key]) => key !== 'uids')
      .map(([uid, article]) => ({
        pmcid: `PMC${uid}`,
        title: article.title,
        authors: article.authors?.map(a => a.name).join(', '),
        journal: article.fulljournalname,
        pubdate: article.pubdate,
        pmid: article.articleids?.find(id => id.idtype === 'pmid')?.value,
        url: `https://pmc.ncbi.nlm.nih.gov/articles/PMC${uid}/`
      }));
    
    results.push(...summaries);
  }
  
  return results;
}

/**
 * Fetch full text from OAI-PMH
 * @param {string} pmcid - PMC ID (e.g., "PMC12345678")
 */
async function fetchFullText(pmcid) {
  const numericId = pmcid.replace(/^PMC/i, '');
  const identifier = `oai:pubmedcentral.nih.gov:${numericId}`;
  
  const params = new URLSearchParams({
    verb: 'GetRecord',
    identifier,
    metadataPrefix: 'pmc'
  });
  
  const url = `${OAI_BASE}?${params}`;
  const xml = await httpGet(url);
  
  if (xml.includes('<error code="cannotDisseminateFormat"')) {
    return { pmcid, available: false, reason: 'restricted' };
  }
  if (xml.includes('<error')) {
    const match = xml.match(/<error[^>]*>(.*?)<\/error>/s);
    return { pmcid, available: false, reason: match?.[1] || 'unknown error' };
  }
  
  return { pmcid, available: true, xml };
}

/**
 * Parse JATS XML to extract content
 */
function parseJATS(xml) {
  const stripTags = (s) => s?.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim() || '';
  
  const titleMatch = xml.match(/<article-title[^>]*>(.*?)<\/article-title>/s);
  const abstractMatch = xml.match(/<abstract[^>]*>(.*?)<\/abstract>/s);
  const bodyMatch = xml.match(/<body[^>]*>(.*?)<\/body>/s);
  const keywordMatches = xml.matchAll(/<kwd[^>]*>(.*?)<\/kwd>/gs);
  const articleTypeMatch = xml.match(/<article[^>]*article-type="([^"]+)"/);
  
  return {
    title: stripTags(titleMatch?.[1]),
    abstract: stripTags(abstractMatch?.[1]),
    body: stripTags(bodyMatch?.[1]),
    keywords: [...keywordMatches].map(m => stripTags(m[1])).filter(Boolean),
    articleType: articleTypeMatch?.[1] || 'research'
  };
}

/**
 * Fetch abstract only (lightweight)
 */
async function fetchAbstract(pmcid) {
  const result = await fetchFullText(pmcid);
  
  if (!result.available) {
    return { pmcid, error: result.reason };
  }
  
  const parsed = parseJATS(result.xml);
  return {
    pmcid,
    title: parsed.title,
    abstract: parsed.abstract,
    articleType: parsed.articleType,
    keywords: parsed.keywords
  };
}

/**
 * Batch harvest from multiple journals
 */
async function harvestJournals(journals, options = {}) {
  const { year } = options;
  const allArticles = [];
  
  for (const journal of journals) {
    const { count, pmcids } = await searchPMC(journal.query, { year, retmax: 500 });
    
    if (pmcids.length > 0) {
      const summaries = await getSummaries(pmcids);
      summaries.forEach(s => {
        allArticles.push({ ...s, journalKey: journal.name });
      });
    }
    
    await sleep(NCBI_DELAY_MS * 2);
  }
  
  return allArticles;
}

module.exports = {
  searchPMC,
  getSummaries,
  fetchFullText,
  fetchAbstract,
  parseJATS,
  harvestJournals,
  httpGet
};
```

### scripts/pmc-harvest.js

```javascript
#!/usr/bin/env node
/**
 * PMC Harvest CLI
 * Fetch articles from PubMed Central using NCBI APIs
 * 
 * Usage:
 *   node pmc-harvest.js --search "J Stroke[journal]" --year 2025
 *   node pmc-harvest.js --fetch PMC12345678
 *   node pmc-harvest.js --test
 */

const pmc = require('../lib/api.js');

// ANSI colors
const c = {
  green: '\x1b[32m',
  red: '\x1b[31m',
  yellow: '\x1b[33m',
  cyan: '\x1b[36m',
  dim: '\x1b[2m',
  reset: '\x1b[0m',
};

function log(msg, color = 'reset') {
  console.log(`${c[color]}${msg}${c.reset}`);
}

function error(msg) {
  console.error(`${c.red}Error: ${msg}${c.reset}`);
  process.exit(1);
}

function printUsage() {
  console.log(`
${c.cyan}PMC Harvest${c.reset} - Full text retrieval from PubMed Central

${c.yellow}Usage:${c.reset}
  node pmc-harvest.js <command> [options]

${c.yellow}Commands:${c.reset}
  search    Search PMC for articles
  fetch     Fetch full text for a PMCID
  test      Run test with sample journals

${c.yellow}Options:${c.reset}
  --query <text>     Search query (e.g., "J Stroke[journal]")
  --year <year>      Filter by publication year
  --max <n>          Max results (default: 100)
  --pmcid <id>       PMC ID to fetch

${c.yellow}Examples:${c.reset}
  node pmc-harvest.js search --query "J Stroke[journal]" --year 2025
  node pmc-harvest.js fetch --pmcid PMC12345678
  node pmc-harvest.js test
`);
}

async function main() {
  const args = process.argv.slice(2);
  
  if (args.length === 0 || args[0] === '--help' || args[0] === '-h') {
    printUsage();
    process.exit(0);
  }
  
  const command = args[0];
  
  // Parse options
  const getOpt = (name) => {
    const idx = args.indexOf(name);
    return idx >= 0 ? args[idx + 1] : null;
  };
  
  try {
    switch (command) {
      case 'search':
        await cmdSearch({
          query: getOpt('--query'),
          year: getOpt('--year'),
          max: getOpt('--max') || 100
        });
        break;
        
      case 'fetch':
        await cmdFetch({ pmcid: getOpt('--pmcid') });
        break;
        
      case 'test':
        await cmdTest();
        break;
        
      default:
        // Support legacy flag format too
        if (command === '--search') {
          await cmdSearch({
            query: args[1],
            year: getOpt('--year'),
            max: getOpt('--max') || 100
          });
        } else if (command === '--fetch') {
          await cmdFetch({ pmcid: args[1] });
        } else if (command === '--test') {
          await cmdTest();
        } else {
          error(`Unknown command: ${command}`);
        }
    }
  } catch (e) {
    error(e.message);
  }
}

async function cmdSearch(options) {
  if (!options.query) error('--query required');
  
  const year = options.year ? parseInt(options.year) : null;
  const max = parseInt(options.max);
  
  log(`\n🔍 Searching PMC: ${options.query}${year ? ` (${year})` : ''}`, 'cyan');
  
  const result = await pmc.searchPMC(options.query, { year, retmax: max });
  log(`   Found ${result.count} articles\n`, 'yellow');
  
  if (result.pmcids.length > 0) {
    const summaries = await pmc.getSummaries(result.pmcids);
    
    summaries.forEach((s, i) => {
      console.log(`  ${i + 1}. ${c.cyan}${s.pmcid}${c.reset} - ${s.title?.substring(0, 60)}...`);
      console.log(`     ${c.dim}${s.journal} | ${s.pubdate}${c.reset}`);
    });
  }
}

async function cmdFetch(options) {
  if (!options.pmcid) error('--pmcid required');
  
  const pmcid = options.pmcid.startsWith('PMC') ? options.pmcid : `PMC${options.pmcid}`;
  
  log(`\n📥 Fetching full text: ${pmcid}`, 'cyan');
  
  const result = await pmc.fetchFullText(pmcid);
  
  if (!result.available) {
    log(`   ⚠️  Not available: ${result.reason}`, 'yellow');
    return;
  }
  
  const parsed = pmc.parseJATS(result.xml);
  
  log(`\n📄 ${parsed.title}`, 'green');
  console.log(`   ${c.dim}Type: ${parsed.articleType} | Keywords: ${parsed.keywords?.slice(0, 5).join(', ') || 'none'}${c.reset}`);
  
  console.log(`\n${c.yellow}Abstract:${c.reset}`);
  console.log(parsed.abstract?.substring(0, 500) + (parsed.abstract?.length > 500 ? '...' : ''));
  
  console.log(`\n${c.dim}Body: ${(parsed.body?.length || 0).toLocaleString()} characters${c.reset}`);
}

async function cmdTest() {
  log('\n🧪 Testing with Journal of Stroke, 2025...\n', 'cyan');
  
  const result = await pmc.searchPMC('"J Stroke"[journal]', { year: 2025, retmax: 10 });
  
  if (result.pmcids.length === 0) {
    log('No articles found', 'yellow');
    return;
  }
  
  const summaries = await pmc.getSummaries(result.pmcids);
  
  log(`📚 Sample articles (${summaries.length}):`, 'green');
  summaries.forEach((s, i) => {
    console.log(`   ${i + 1}. ${c.cyan}${s.pmcid}${c.reset} - ${s.title?.substring(0, 50)}...`);
  });
  
  // Test full text fetch on first
  log('\n🔬 Testing full text fetch...', 'cyan');
  const fullText = await pmc.fetchFullText(summaries[0].pmcid);
  
  if (fullText.available) {
    const parsed = pmc.parseJATS(fullText.xml);
    log(`✅ Success: ${parsed.title?.substring(0, 60)}...`, 'green');
    log(`   Body: ${(parsed.body?.length || 0).toLocaleString()} chars`, 'dim');
  } else {
    log(`⚠️  Full text not available: ${fullText.reason}`, 'yellow');
  }
}

main();
```

