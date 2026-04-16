---
name: curated-search
description: Domain-restricted full-text search over curated technical documentation
version: 1.0.7
author: qsmtco
license: MIT
homepage: https://github.com/openclaw/curated-search
metadata:
  openclaw:
    requires:
      bins: ["node"]
    emoji: "🔍"
---

# Curated Search Skill

## Summary
Domain-restricted full-text search over a curated whitelist of technical documentation (MDN, Python docs, etc.). Provides clean, authoritative results without web spam.

## External Endpoints

This skill does **not** call any external network endpoints during search operations. The crawler optionally makes outbound HTTP requests during index builds (one‑time setup), but those are user‑initiated (`npm run crawl`) and respect the configured domain whitelist.

## Security & Privacy

- **Search is fully local** – After the index is built, all queries run offline; no data leaves your machine.
- **Crawling is optional and whitelist‑scoped** – The crawler only accesses domains you explicitly list in `config.yaml`. It respects `robots.txt` and configurable delays.
- **No telemetry** – No usage data is transmitted externally.
- **Configuration** is read from local `config.yaml` and the index file in `data/`.

## Model Invocation Note

The `curated-search.search` tool is invoked **only when the user explicitly calls it**. It does not run autonomously. OpenClaw calls the tool handler (`scripts/search.js`) when the user asks to search the curated index.

## Trust Statement

By using this skill, you trust that the code operates locally and only crawls domains you approve. The skill does not send your queries or workspace data to any third party. Review the open‑source implementation before installing.

---

## Tool: curated-search.search

Search the curated index.

### Parameters

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| `query` | string | yes | — | Search query terms |
| `limit` | number | no | 5 | Maximum results (capped by config.max_limit, typically 100) |
| `domain` | string | no | null | Filter to specific domain (e.g., `docs.python.org`) |
| `min_score` | number | no | 0.0 | Minimum relevance score (0.0–1.0); filters out low-quality matches |
| `offset` | number | no | 0 | Pagination offset (skip first N results) |

### Response

JSON array of result objects:

```json
[
  {
    "title": "Python Tutorial",
    "url": "https://docs.python.org/3/tutorial/",
    "snippet": "Python is an easy to learn, powerful programming language...",
    "domain": "docs.python.org",
    "score": 0.87,
    "crawled_at": 1707712345678
  }
]
```

**Fields:**
- `title` — Document title (cleaned)
- `url` — Source URL (canonical)
- `snippet` — Excerpt (~200 chars) from content
- `domain` — Hostname of source
- `score` — BM25 relevance score (higher is better; not normalized 0–1 but typically 0–1 range)
- `crawled_at` — Unix timestamp when page was crawled

### Example Agent Calls

```
search CuratedSearch for "python tutorial"
search CuratedSearch for "async await" limit=3 domain=developer.mozilla.org
search CuratedSearch for "linux man page" min_score=0.3
```

### Errors

If an error occurs, the tool exits non-zero and prints a JSON error object to stderr, e.g.:

```json
{
  "error": "index_not_found",
  "message": "Search index not found. The index has not been built yet.",
  "suggestion": "Run the crawler first: npm run crawl",
  "details": { "path": "data/index.json" }
}
```

Common error codes:

| Code | Meaning | Suggested Fix |
|------|---------|---------------|
| `config_missing` | Configuration file not found | Specify `--config` path or ensure config.yaml exists |
| `config_invalid` | YAML parsing failed | Check syntax in config.yaml |
| `config_missing_index_path` | `index.path` not set | Add index.path to config |
| `index_not_found` | Index file missing | Run `npm run crawl` to build index |
| `index_corrupted` | Index file incompatible or corrupted | Rebuild index with `npm run crawl` |
| `index_init_failed` | Unexpected index initialization error | Check permissions, reinstall dependencies |
| `missing_query` | No query provided | Provide `--query` argument |
| `query_too_long` | Query exceeds 1000 characters | Shorten the query |
| `limit_exceeded` | Limit > config.max_limit | Use a smaller limit |
| `invalid_domain` | Domain filter malformed | Use format like `docs.python.org` |
| `conflicting_flags` | Mutually exclusive flags used (e.g., `--stats` with `--query`) | Use flags correctly |
| `stats_failed` | Could not retrieve index stats | Ensure index is accessible |
| `search_failed` | Search execution threw an error | Check query and index integrity |

## Configuration

Edit `config.yaml` in the skill directory. Key sections:

- `domains` — whitelist of allowed domains (required)
- `seeds` — starting URLs for crawling
- `crawl` — depth, delay, timeout, max_documents
- `content` — min_content_length, max_content_length
- `index` — path to index files
- `search` — default_limit, max_limit, min_score

See `README.md` for full configuration docs.

## Support

- Full documentation: `README.md`
- Technical specs: `specs/`
- Build plan: `PLAN.md`
- Contributor guide: `CONTRIBUTING.md`
- Issues: Report on GitHub (or via OpenClaw maintainers)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.org/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.7] - 2026-02-18

### Fixed

- **Security manifests:** Added security manifest headers to all executable scripts (`scripts/search.js`, `scripts/crawl.js`, `scripts/validate-config.js`, `scripts/health-check.js`, `scripts/curated_search`, `scripts/publish-clean.sh`) declaring environment variables, external endpoints, and file access patterns
- **Compliance:** Updated to meet ClawHub security guidelines for script documentation

---

## [1.0.6] - 2026-02-18

### Fixed

- **Publishing compliance:** Added required sections to `SKILL.md` (External Endpoints, Security & Privacy, Model Invocation Note, Trust Statement)
- **Updated frontmatter:** Added `version`, `author`, `license`, `homepage`, and `emoji` to meet ClawHub manifest standards
- **Removed conflicting manifest:** Deleted `skill.json` to avoid duplicate manifest issues; `SKILL.md` is now the sole source of truth
- **Improved .clawhubignore:** Excluded root-level test files (`test*.js`, `test-indexer.js`, `test-mini.js`) and `jest.config.js` to prevent “suspicious” flags from unused code in the bundle
- **Removed unused test artifacts** from packaging

---

## [1.0.5] - 2026-02-14

### Security
- Added `metadata.openclaw.requires.bins: ["node"]` to SKILL.md to declare Node.js runtime requirement
- This resolves ClawHub security scan "suspicious" flag due to missing required binaries declaration

## [1.0.4] - 2026-02-14

### Security
- **Removed legacy network server component** (`src/search-api.js`) that was never used but present in repo, reducing attack surface
- Updated README.md to remove legacy references
- Improved `.clawhubignore` to exclude internal audit files (`*AUDIT*.md`, `*CRITICAL*.md`, `SYS_*`, `YACY_*`, etc.)
- No functional changes to the search tool

## [1.0.3] - 2026-02-14

### Security
- Fixed accidental inclusion of internal audit documents in published package
- Updated `.clawhubignore` to exclude `*AUDIT*.md`, `*CRITICAL*.md`, `SYS_*`, `YACY_*`, and related internal notes
- No functional changes to the skill itself

## [1.0.0] - 2025-02-12

### Added
- First public release of Curated Search
- Domain-restricted crawling with curated whitelist
- Full-text search over MiniSearch index
- OpenClaw native integration
- Configurable crawl parameters (depth, delay, timeout)
- Content extraction with site-specific selectors
- Robots.txt compliance and rate limiting
- State checkpointing and resume
- Health monitoring and graceful shutdown
- Jest test suite with coverage targets
- Comprehensive documentation (README, SKILL, deployment)

---

**Note:** This changelog starts with the initial release (1.0.0). Future updates will list changes under `[Unreleased]` and move versions downward.

### CONTRIBUTING.md

# Contributing to Curated Search

Thank you for your interest in improving Curated Search! This document provides guidelines and instructions for contributing.

## Areas of Contribution

### 1. Adding New Domains

The curated whitelist is the core product. When adding a new domain:

**a. Evaluate Quality & Authority**
- Prefer official documentation (e.g., `docs.python.org`, `developer.mozilla.org`)
- Avoid marketing-heavy homepages; target specific `/docs/`, `/api/` sections
- Consider maintenance burden: stable sites are better than ones that change structure frequently

**b. Update `config.yaml`**
- Add the domain to the `domains:` list
- Add one or more seed URLs under `seeds:` that point directly to content-rich pages

**c. Add Site-Specific Content Extraction (if needed)**
If the domain requires custom selectors or cleanup:
- Open `src/content-extractor.js`
- Add the domain to `detectContentType` mapping
- Implement extraction in the appropriate method (`extractMDN`, `extractGeneric`, or new dedicated method)
- Add corresponding test fixtures in `test/fixtures/`

**d. Document Rationale**
Update `DOMAIN_GUIDE.md` with a new entry explaining:
- What the domain provides
- Why it's valuable
- Any special crawl considerations (rate limits, blocking, depth)

**e. Test**
```bash
# Create a small config with just the new domain and shallow depth
npm run crawl
# Verify index contains documents and search works
node scripts/search.js --query="test" --pretty
```

### 2. Code Style & Testing

**Style:**
- Use consistent indentation (2 spaces)
- Prefer explicit variable names
- Add JSDoc comments for public functions
- Keep functions small and focused

**Testing:**
- All new functionality must include unit tests
- Update existing tests when modifying behavior
- Aim to maintain or increase coverage
- Use fixtures in `test/fixtures/` for HTML content extraction tests

Run tests frequently:
```bash
npm test
```

### 3. Pull Request Process

1. Fork the repository and create a feature branch
2. Make your changes with clear, concise commit messages
3. Ensure all tests pass (`npm test`)
4. Update documentation (README, SKILL.md, DOMAIN_GUIDE.md) as needed
5. Submit a pull request with a description of the changes and rationale
6. Address any review feedback

### 4. Reporting Issues

When filing issues, include:
- A clear description of the problem
- Steps to reproduce (including config snippets, sample URLs)
- Expected vs actual behavior
- Relevant logs or error output
- Environment details (OS, Node version)

## Development Setup

```bash
# Clone and install dependencies
npm ci

# Run tests
npm test

# Run a small crawl for manual testing (edit config.yaml first)
npm run crawl

# Search the index
node scripts/search.js --query="your query"
```

## Key Files

- `src/crawler.js` — main crawler orchestration
- `src/content-extractor.js` — HTML → text pipeline
- `src/indexer.js` — MiniSearch wrapper
- `src/url-normalizer.js` — canonicalization and SSRF prevention
- `src/rate-limiter.js` — per-host politeness
- `scripts/search.js` — CLI tool
- `config.yaml` — default configuration

## Philosophy

- The whitelist is a feature, not a limitation. Quality over quantity.
- Respect target sites: obey robots.txt, use reasonable delays, and don't hammer servers.
- Keep the implementation simple and maintainable.
- Document decisions and assumptions.

Questions? Open an issue or reach out.

### DOMAIN_GUIDE.md

# Curated Search - Domain Guide

**Purpose:** Documenting why each domain is whitelisted, what content it provides, and how to crawl it effectively.

**Last Updated:** 2026-02-12

---

## Domain Categories

### Programming Languages & Runtimes

#### Python (python.org)
**What:** Official Python documentation and resources
**Why:** Definitive source for Python standard library, language reference, tutorials
**Priority:** Critical
**Crawl Strategy:**
- Seed: `/doc/` paths
- Depth: 3 (extensive docs hierarchy)
- Note: Well-structured, crawler-friendly

#### Node.js (nodejs.org)
**What:** Node.js runtime documentation
**Why:** JavaScript server-side runtime docs, API reference
**Priority:** High
**Crawl Strategy:**
- Seed: `/docs/` paths
- Depth: 2
- Note: Modern site structure, responsive

---

### Web Development

#### MDN Web Docs (developer.mozilla.org)
**What:** Mozilla Developer Network - HTML, CSS, JavaScript, Web APIs
**Why:** The gold standard for web platform documentation
**Priority:** Critical
**Crawl Strategy:**
- Seed: `/en-US/docs/Web/` (language-agnostic paths)
- Depth: 3
- Note: Massive site, focus on Web/API section
- Caution: Respect robots.txt, very popular site

---

### System Administration & Linux

#### Linux man pages (man7.org)
**What:** Linux man pages, system calls, library functions
**Why:** Authoritative Linux C API and system documentation
**Priority:** High
**Crawl Strategy:**
- Seed: `/linux/man-pages/` paths
- Depth: 2
- Note: Text-heavy, technical content

#### Linux.die.net
**What:** Alternative Linux man pages with search
**Why:** Backup/alternative for Linux docs
**Priority:** Medium
**Crawl Strategy:**
- Seed: `/man/` paths
- Depth: 2
- Note: May overlap with man7.org, dedupe by URL

---

### Q&A and Community Knowledge

#### Stack Overflow (stackoverflow.com)
**What:** Programming Q&A community
**Why:** Millions of practical solutions, code examples
**Priority:** High (but tricky)
**Crawl Strategy:**
- Seed: `/questions/tagged/` specific tags
- Depth: 1 (question pages have related links)
- Note: Aggressive anti-scraping, may require careful throttling
- Alternative: Consider StackPrinter links for better crawling
**Caution:** High load site, very sensitive to crawling

---

### Reference & Encyclopedia

#### Wikipedia (en.wikipedia.org)
**What:** Collaborative encyclopedia, technical topics
**Why:** Broad technical overview, theory, concepts
**Priority:** Medium
**Crawl Strategy:**
- Seed: `/wiki/` pages for specific tech topics
- Depth: 2
- Note: Focus on Computing/Technology categories
- Caution: Very large, use depth limits strictly

---

### Platforms & Code Repositories

#### GitHub (github.com)
**What:** Code repositories, READMEs, documentation
**Why:** Actual code, real-world examples, library docs
**Priority:** Medium-High
**Crawl Strategy:**
- Seed: Specific repo paths, not root
- Depth: 1 (follow links within repos)
- Note: Most content is dynamic, focus on README.md files
- Alternative: Use raw.githubusercontent.com for markdown files
**Caution:** Rate limits apply, respect API guidelines

---

### Self-Documented

#### OpenClaw Docs (docs.openclaw.ai)
**What:** OpenClaw documentation
**Why:** Self-documenting the system
**Priority:** Low (dogfooding)
**Crawl Strategy:**
- Seed: Root and navigation pages
- Depth: 2
**Note:** Validate during testing

---

### Commercial (Optional/Experimental)

#### Amazon (amazon.com, amzn.to)
**What:** Product pages, reviews
**Why:** Hardware specs, technology product info
**Priority:** Low
**Crawl Strategy:**
- Seed: `/s?k=technology+keywords` search results
- Depth: 1
- Note: Heavy anti-scraping, may not be feasible
**Caution:** Consider removing if blocked consistently

---

## Domain Risk Assessment

| Domain | Blocking Risk | Content Quality | Maintenance Burden |
|--------|---------------|-----------------|-------------------|
| python.org | Low | High | Low |
| nodejs.org | Low | High | Low |
| developer.mozilla.org | Medium | Critical | Low |
| man7.org | Low | High | Low |
| stackoverflow.com | High | High | Medium |
| github.com | Medium | High | Medium |
| wikipedia.org | Low | Medium | Low |
| amazon.com | High | Low | High |

**Recommendation:** Start with Low/Medium risk domains for MVP. Add high-risk ones later with fallback strategies.

---

## Seed URL Strategy

**Don't crawl homepages.** They're usually:
- Marketing content (not searchable docs)
- Navigation-heavy (lots of links, little text)
- Rate-limited or monitored for abuse

**Instead, target:**

| Domain Type | Good Seed URL Pattern | Example |
|-------------|----------------------|---------|
| Documentation | `/docs/`, `/doc/`, `/guide/` | `https://docs.python.org/3/` |
| API Reference | `/api/`, `/reference/` | `https://nodejs.org/api/` |
| Wiki-style | `/wiki/` prefix | `https://en.wikipedia.org/wiki/Python_(programming_language)` |
| Knowledge Base | `/kb/`, `/help/` | `https://help.github.com/` |
| Questions | `/questions/`, `/q/` | `https://stackoverflow.com/questions/tagged/python` |

---

## Fallback Strategies

**When a domain blocks crawling:**

1. **Try alternative paths:**
   - `docs.example.com` instead of `example.com/docs`
   - `developer.example.com` for API docs
   - `support.example.com` for KB articles

2. **Use mirror sites:**
   - MDN: Multiple language mirrors available
   - Man pages: Multiple hosting sites

3. **Stack Overflow alternatives:**
   - Use StackPrinter URLs (text-only version)
   - Example: `http://stackprinter.appspot.com/export?question=123&service=stackoverflow&language=en&hideAnswers=false&width=640`

4. **GitHub alternatives:**
   - Raw content: `raw.githubusercontent.com`
   - GitHub Pages: `username.github.io/repo`

5. **Accept defeat:**
   - If a site consistently blocks with 403/429
   - Document in DOMAIN_GUIDE.md
   - Consider removing from whitelist

---

## Content Deduplication

**Challenge:** Same content appears on multiple domains

**Examples:**
- Man pages: man7.org vs linux.die.net
- Python docs: docs.python.org vs multiple mirrors
- Wikipedia: Language-specific vs mobile versions

**Strategy:**
- Normalize URLs (strip mobile prefixes)
- Hash content and skip duplicates
- Prefer canonical URLs (rel="canonical")
- Index only one authoritative source

---

## Updating This Guide

**When adding a new domain:**
1. Add to appropriate category section
2. Document rationale (what, why, priority)
3. Add crawl strategy notes
4. Update risk assessment table
5. Test seed URLs before enabling in production

**When a domain stops working:**
1. Document failure mode (403, 429, timeout)
2. Try fallback strategies
3. If consistently failing, consider removal
4. Update risk assessment

---

**Rule:** When in doubt, prefer quality over quantity. Ten well-indexed domains beat a hundred poorly scraped ones.

### IMPLEMENTATION_SUMMARY_2026-02-12.md

# Implementation Summary: Critical Gaps Addressed

**Date:** 2026-02-12  
**Scope:** Content Extraction (3.2), URL Normalization (3.1), Rate Limiting (3.3)  
**Status:** Core functionality implemented and integrated

---

## Overview

Addressed the three critical gaps identified in `SYS_AUDIT_CRITICAL.md`:

1. **Content Extraction** — built full pipeline with type detection, boilerplate removal, code preservation, quality validation
2. **URL Normalization** — canonicalization with tracking param stripping, trailing slash removal, SSRF prevention
3. **Rate Limiter** — per-host delay with robots.txt awareness

All components integrated into `src/crawler.js`. Indexer updated to accept precomputed excerpts.

---

## Files Created

| File | Purpose |
|------|---------|
| `src/content-extractor.js` | Full content extraction pipeline per Phase 3.2 spec |
| `src/url-normalizer.js` | URL canonicalization + SSRF prevention (Phase 3.1) |
| `src/rate-limiter.js` | Per-host rate limiting (Phase 3.3) |

---

## Files Modified

| File | Changes |
|------|---------|
| `src/crawler.js` | - Added ContentExtractor, urlNormalizer, RateLimiter imports<br>- Constructor: `this.extractor`, `this.rateLimiter`<br>- Main loop: replaced global delay with `await this.rateLimiter.waitForSlot(hostname)`<br>- `enqueue`: now normalizes URL, checks SSRF, uses `urlNormalizer.isWhitelisted`<br>- `parseHtml`: uses ContentExtractor, preserves `excerpt`, `quality`, `type`<br>- Added `getCrawlDelay` method for robots.txt delay<br>- Removed obsolete `isAllowedDomain` method |
| `src/indexer.js` | `addDocument`: use provided `doc.excerpt` if present, else generate |
| `package.json` | Added `"marked": "^12.0.0"` dependency for GitHub raw markdown |
| `skill.yaml` | Previously updated to Phase 5 spec (5 parameters) — unchanged |

---

## Implementation Details

### Content Extractor (`src/content-extractor.js`)

**Pipeline:**
1. Detect type (MDN, Python docs, Wikipedia, GitHub HTML/raw, StackPrinter, manpage, generic)
2. Remove boilerplate (nav, footer, aside, ads, cookie banners, etc.)
3. Extract title (priority: `<title>`, `<h1>`, og:title, twitter:title, `<h2>`, first sentence)
4. Extract content by type with site-specific cleanup
5. Normalize whitespace; preserve code blocks (`<pre><code>` → ` ``` `, `<code>` → `` ` ``)
6. Generate excerpt (first 200 chars, sentence boundary, code blocks stripped)
7. Validate quality: min 500 chars, error page patterns, stub patterns

**Site-specific strategies:**
- **MDN:** Remove `aside.interactive`, `.document-toc`
- **Wikipedia:** Remove `.infobox`, `.navbox`, `#See_also` section
- **GitHub raw:** Use `marked` to parse markdown → HTML → text
- **StackPrinter:** Return full body text (could parse Q&A later)
- **Man pages:** Extract from `<pre>`, strip headers/footers, parse NAME for title

**Fallbacks:**
- Generic selectors → text density scoring → body with boilerplate removal

### URL Normalizer (`src/url-normalizer.js`)

**Normalization steps:**
- Allow only `http:`/`https:`
- Lowercase hostname; strip trailing dot
- Remove default ports (`:80`, `:443`)
- Remove trailing slash (except root)
- Strip tracking params: `utm_*`, `fbclid`, `gclid`, `ref`, `_ga`, `_gid`, etc.
- Remove fragment
- Returns `null` for invalid URLs

**SSRF prevention:**
- `isBlockedHost` checks IP against private ranges: 127.0.0.0/8, 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 169.254.0.0/16, 0.0.0.0/8, IPv6 loopback/unique-local/link-local, 100.64.0.0/10, 192.0.0.0/24

**Whitelist check:** Suffix match (exact or subdomain)

### Rate Limiter (`src/rate-limiter.js`)

- Per-host buckets: `Map<hostname, {lastRequest}>`
- `waitForSlot(hostname)` enforces delay via setTimeout
- `getDelay(hostname)` returns `Math.max(config.delay, robotsCrawlDelay*1000)`
- `getCrawlDelay` delegated to crawler's robots manager (async)

**Integration:** Main loop now `await this.rateLimiter.waitForSlot(hostname)` before each fetch.

---

## Integration Notes

- Crawler's `enqueue` now expects raw URLs and normalizes internally; duplicates prevented by normalized form.
- SSRF check uses `urlNormalizer.isBlockedHost` on hostname after normalization.
- `parseHtml` returns structured object with `title`, `content`, `excerpt`, `quality`, `type`, `links`, etc.
- Indexer accepts optional `excerpt`; uses provided or generates from content.
- No global delay anymore; rate limiting is per-host and respects robots.txt.

---

## Testing Status

The test suite is comprehensive with 128 passing tests covering:
- Unit tests for indexer, URL normalizer, content extractor, rate limiter, crawler, search tool, config validation
- Integration tests for search tool and config validation
- All site-specific content extraction fixtures (7 types) are present and passing
- Robots.txt caching with TTL (24h) tested in politeness tests
- Rate limiter per-host delay and robots delay integration tested

All tests pass consistently. Coverage includes core functionality and edge cases.

---

## Known Gaps / Future Enhancements

- **Link density quality check** — not implemented (would require original element structure before text conversion). Low priority.
- **Index hash consistency check on resume** — optional; currently not performed.
- **Content hash deduplication** — future improvement (spec notes it's optional for MVP).
- **RateLimiter metrics exposure** — could add counters/observability for monitoring.
- **Documentation** — CONTRIBUTING.md not yet created (per Phase 7 spec).
- **Skill error code reference** — SKILL.md could be expanded to list all possible error codes from search tool.

---

## How to Verify

```bash
# Install dependencies (including marked)
npm ci

# Create a config.yaml with small whitelist and seeds
# Then run:
npm run crawl
```

Observe logs for quality metrics, check `data/index.json` for content structure.

---

**End of summary**

### PLAN.md

# Curated Search Skill - Build Plan

**Purpose:** Domain-restricted search system that indexes only trusted technical sources, providing clean, authoritative results for OpenClaw agents and human users.

**Core Philosophy:** The whitelist curation is the product. Keep implementation simple, ship fast, iterate based on usage.

---

## Phase 1: Foundation & Configuration

**Goal:** Lock in the domain whitelist and crawl parameters that define what we search.

1. **Curate Domain Whitelist**
   - Define authoritative sources (docs, repos, wikis, Q&A sites)
   - Categorize by topic (programming, sysadmin, web dev, etc.)
   - Document rationale for each domain

2. **Design Config Schema**
   - YAML structure for domains, crawl settings, index paths
   - Environment-specific overrides (dev vs prod)
   - Validation rules (required fields, value ranges)

3. **Seed URL Strategy**
   - Identify entry points for each domain (not just homepages)
   - Prioritize high-value paths (/docs, /api, /wiki)
   - Plan for domains that block crawlers (fallback strategies)

---

## Phase 2: Core Indexer (The Library)

**Goal:** Build the searchable document store with zero external dependencies.

1. **Implement Document Model**
   - Fields: url, title, content, excerpt, domain, crawled_at, depth
   - Compute excerpt (first 200 chars + ellipsis)
   - Validate URLs and normalize

2. **Integrate MiniSearch**
   - Configure index fields (title, content, domain)
   - Set up stored fields (url, domain, excerpt, crawled_at)
   - Design serialization format (JSON persistence)

3. **Build CRUD Operations**
   - `addDocument(doc)` - index new content
   - `removeByUrl(url)` - purge outdated entries
   - `search(query, opts)` - BM25 ranked results
   - `getStats()` - document count, domains, last crawl

4. **Persistence Layer**
   - Save index to JSON on changes
   - Load index on startup
   - Handle corruption gracefully (rebuild if needed)

---

## Phase 3: Domain-Restricted Crawler

**Goal:** Polite, focused crawler that respects boundaries and stays on whitelist.

1. **URL Discovery**
   - Extract links from HTML using JSDOM
   - Normalize URLs (resolve relative, strip fragments)
   - Filter: whitelist domains only, respect max depth

2. **Content Extraction**
   - Parse HTML to extract title and main text
   - Strip boilerplate (nav, footers, ads where possible)
   - Handle different content types (docs, READMEs, wikis)

3. **Politeness Controls**
   - robots.txt parsing and respect
   - Rate limiting per host (configurable delay)
   - User agent identification
   - Request timeout handling

4. **Orchestration**
   - Breadth-first crawling with depth tracking
   - Resume capability (save crawl state)
   - Incremental updates (only crawl changed content)
   - Graceful shutdown (finish current batch, save state)

---

## Phase 4: Search Tool Interface

**Goal:** Simple CLI tool that OpenClaw can invoke directly.

1. **Argument Parsing**
   - `--query="search terms"` (required)
   - `--limit=N` (default 5)
   - `--domain=example.com` (optional filter)

2. **Query Execution**
   - Load index from disk
   - Execute search with filters
   - Format results as JSON array

3. **Error Handling**
   - Empty index → return empty array (not error)
   - Missing config → clear error message
   - Malformed query → sanitize and attempt

4. **Performance**
   - Target: <500ms for index load + search
   - Optimize: cache index in memory for multiple calls? (future)

---

## Phase 5: OpenClaw Integration

**Goal:** Register as a native skill with proper metadata.

1. **Skill Manifest (skill.yaml)**
   - Tool definition with parameters
   - Command mapping to search script
   - Timeout and return type specifications

2. **Wrapper Scripts**
   - Ensure Node.js executable permissions
   - Handle path resolution relative to skill directory
   - Set working directory correctly

3. **Registration**
   - Copy/link skill to OpenClaw skills directory
   - Verify tool appears in `openclaw tools list`
   - Test invocation from agent

---

## Phase 6: Testing & Validation

**Goal:** Prove it works end-to-end before relying on it.

1. **Unit Tests**
   - Indexer: add, search, remove, persist
   - Crawler: URL filtering, robots.txt parsing
   - Config: validation, loading

2. **Smoke Tests**
   - Crawl single domain, shallow depth (depth=1)
   - Verify documents appear in index
   - Search returns expected results

3. **Integration Tests**
   - Full crawl of 2-3 domains
   - Query across different domains
   - Filter by domain works correctly
   - Empty queries handled gracefully

4. **Load Tests** (optional)
   - Index 10k documents, measure search latency
   - Verify memory usage stays bounded

---

## Phase 7: Documentation

**Goal:** Clear docs for setup, usage, and contribution.

1. **README.md** (public)
   - What this is and why it exists
   - Quick start (install, configure, run)
   - Architecture overview
   - Troubleshooting common issues

2. **SKILL.md** (OpenClaw reference)
   - Tool specification for agent
   - Example queries
   - Response format reference

3. **CONTRIBUTING.md** (future)
   - How to add new domains
   - Code style and testing
   - Submitting PRs

---

## Phase 8: Deployment & Operations

**Goal:** Run continuously without manual intervention.

1. **Initial Index Build**
   - Run full crawl of all whitelisted domains
   - Monitor for failures or blocks
   - Verify index size and search quality

2. **Update Strategy**
   - Schedule: Weekly re-crawls? Triggered updates?
   - Incremental vs full rebuild
   - Backup/snapshot index before updates

3. **Monitoring**
   - Log crawl success/failure rates
   - Track index size growth over time
   - Alert on crawl failures or search errors

4. **Maintenance**
   - Remove dead domains from whitelist
   - Add new authoritative sources
   - Prune old/outdated documents

---

## Future Enhancements (Post-MVP)

**Only after core system is stable and in daily use:**

1. **Semantic Search**
   - Vector embeddings (sentence-transformers)
   - Hybrid keyword + semantic ranking
   - Requires: embedding model, vector DB

2. **Web UI**
   - Simple search interface for humans
   - Results with previews and snippets

3. **Federation**
   - Share curated indexes between trusted OpenClaw instances
   - Index exchange format
   - Distributed crawling (avoid hammering same sites)

4. **Advanced Crawling**
   - Sitemap.xml parsing
   - RSS/Atom feed monitoring for updates
   - API-based content (GitHub API, etc.)

5. **Performance Optimization**
   - Persistent API server (if load demands it)
   - In-memory index caching
   - Connection pooling for crawls

---

## Success Criteria

**MVP is complete when:**

- [ ] All whitelisted domains crawled successfully (depth=2)
- [ ] Index contains >1000 documents from >5 domains
- [ ] Search tool returns relevant results in <1 second
- [ ] OpenClaw agent can invoke tool and get useful answers
- [ ] Documentation is clear enough for another human to set up

**Quality metrics:**
- Search result relevance (subjective: "did I find what I needed?")
- Crawl completion rate (% of domains successfully indexed)
- System uptime (no crashes during normal operation)
- Maintenance burden (hours per week to keep running)

---

## File Locations

This plan: `skills/curated-search/PLAN.md`

Implementation will reside in: `skills/curated-search/`
- `config.yaml` - Domain whitelist and settings
- `src/indexer.js` - Search index library
- `src/crawler.js` - Domain-restricted crawler
- `scripts/search.js` - CLI tool for OpenClaw
- `skill.yaml` - OpenClaw skill manifest
- `README.md` - Public documentation
- `SKILL.md` - Agent reference

---

**Philosophy Check:**

- Complexity should match the problem. Don't build a search engine, build a curated index.
- The whitelist is a feature, not a limitation. Embrace it.
- Working beats perfect. Ship the MVP, improve incrementally.
- Document assumptions. The next person (or future you) needs context.

### README.md

# Curated Search

A domain-restricted search skill for OpenClaw that indexes only trusted technical documentation. Replace generic web search with authoritative, spam-free results.

[![Tests](https://github.com/openclaw/curated-search/actions/workflows/test.yml/badge.svg)](https://github.com/openclaw/curated-search/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Features

- **Whitelist-based crawling** — only trusted domains (MDN, Python docs, Node.js, etc.)
- **Respects robots.txt** — polite crawling with configurable delay
- **BM25 full-text search** — powered by MiniSearch (pure JavaScript, no DB)
- **No persistent server** — CLI tool invoked per query (simple, reliable)
- **Works offline** — after initial crawl, no external calls needed
- **OpenClaw native** — seamless agent integration

## Quick Start

```bash
# 1. Install dependencies
npm install

# 2. Edit config.yaml (optional — customize domains/ seeds)
# 3. Build the index (crawl whitelisted sites)
npm run crawl

# 4. Test search
node scripts/search.js --query="python tutorial" --limit=5
```

Expected output (JSON):
```json
[
  {
    "title": "Python Tutorial",
    "url": "https://docs.python.org/3/tutorial/",
    "snippet": "Python is an easy to learn...",
    "domain": "docs.python.org",
    "score": 0.87,
    "crawled_at": 1707712345678
  }
]
```

**Real example from a populated index:**
```json
{
  "query": "python",
  "total": 56,
  "results": [
    {
      "title": "What’s new in Python 3.14 — Python 3.14.3 documentation",
      "url": "https://docs.python.org/whatsnew/3.14.html",
      "domain": "docs.python.org",
      "snippet": "What’s new in Python 3.14¶ Editors: Adam Turner and Hugo van Kemenade This article explains the new features in Python 3.14...",
      "score": 8.809,
      "crawled_at": 1771044132217
    }
  ],
  "took_ms": 4,
  "limit": 5,
  "offset": 0
}
```

## OpenClaw Integration

1. Copy/link skill to OpenClaw skills directory:
   ```bash
   # Already in workspace: ~/.openclaw/workspace/skills/curated-search/
   # Ensure OpenClaw is configured to load workspace skills
   ```

2. Reload OpenClaw:
   ```bash
   openclaw gateway restart
   ```

3. Verify tool is discovered:
   ```bash
   openclaw tools list | grep curated
   # Should show: curated-search.search
   ```

4. Use in chat:
   ```
   User: search CuratedSearch for "python async await"
   Agent: [calls tool and returns results]
   ```

## Configuration

Edit `config.yaml` to customize behavior:

```yaml
# ====================
# DOMAIN WHITELIST
# ====================
# Only these domains will be crawled and indexed.
domains:
  - docs.python.org
  - developer.mozilla.org
  - nodejs.org
  - man7.org
  - en.wikipedia.org
  - github.com
  - docs.openclaw.ai
  # ... add more

# ====================
# SEED URLS
# ====================
# Starting points for crawling. Use specific docs pages not just homepages.
seeds:
  - "https://docs.python.org/3/tutorial/"
  - "https://developer.mozilla.org/en-US/docs/Web/JavaScript"
  - "https://nodejs.org/api/"

# ====================
# CRAWL SETTINGS
# ====================
crawl:
  depth: 2                  # 0 = seeds only, 1 = immediate links, 2 = recommended
  delay: 1000               # milliseconds between requests to same host (polite)
  timeout: 30               # HTTP request timeout (seconds)
  user_agent: "CuratedSearch/1.0 (OpenClaw Bot; +https://github.com/openclaw/openclaw)"
  max_documents: 10000      # stop after indexing this many pages
  concurrent_requests: 1    # keep 1 for politeness
  respect_robots: true      # obey robots.txt

# ====================
# SEARCH SETTINGS
# ====================
search:
  default_limit: 10
  max_limit: 100
  min_score: 0.0

# ====================
# LOGGING
# ====================
logging:
  level: "info"             # debug, info, warn, error
  file: "logs/curated-search.log"
  console: true
```

After editing `config.yaml`, the **search tool** picks up changes immediately. The **crawler** (`npm run crawl`) uses the config on next run.

## How It Works

```
OpenClaw Agent
    ↓ (tool call)
node scripts/search.js --query="python" --limit=5
    ↓
loads data/index.json (MiniSearch)
    ↓
BM25 search with optional filters (domain, minScore)
    ↓
returns JSON array of results
```

The crawler (`npm run crawl`) populates the index:

```
seeds → fetch → extract content → index → save → repeat until depth or max_documents
```

No server is running between queries — each tool invocation loads the index fresh (fast, <500ms on warm cache).

## Performance

- Index load (cold): ~200–500ms (10k docs)
- Search latency: <50ms (10k docs)
- Index size: ~100–200 KB per 1k documents
- Crawl time: depends on delay and depth (e.g., 10k docs @ delay=1s ≈ 3 hours)

## Troubleshooting

| Issue | Likely Cause | Fix |
|-------|--------------|-----|
| "Index not found" | No `data/index.json` | Run `npm run crawl` first |
| Empty results | Index doesn't contain query terms | Check domain whitelist, seeds, increase depth |
| Slow first query | Cold OS cache | Subsequent queries faster; consider warm-up |
| Tool not listed | Skill not in OpenClaw path or `skill.yaml` syntax error | `openclaw gateway restart`, check `skill.yaml` |
| Permission denied | OpenClaw user can't read skill dir | `chmod o+rx` skill directory or run OpenClaw as same user |

## Development

### Run Tests

```bash
# Install dev dependencies first
npm install

# Unit + integration (fast)
npm test

# Unit with coverage
npm run test:unit

# Integration only
npm run test:integration

# End-to-end (requires crawler implemented)
npm run test:e2e

# Benchmarks
npm run bench
```

### Project Structure

```
curated-search/
├── config.yaml           # Domain whitelist, crawl & search settings
├── skill.yaml            # OpenClaw skill manifest
├── package.json
├── README.md
├── SKILL.md              # Agent reference
├── PLAN.md               # Build plan (phases)
├── specs/                # Detailed technical specs
│   ├── PHASE-3-1-URL-DISCOVERY.md
│   ├── PHASE-3-2-CONTENT-EXTRACTION.md
│   ├── PHASE-3-3-POLITENESS-CONTROLS.md
│   ├── PHASE-3-4-ORCHESTRATION.md
│   ├── PHASE-4-SEARCH-TOOL-INTERFACE.md
│   ├── PHASE-5-OPENCLAW-INTEGRATION.md
│   ├── PHASE-6-TESTING-VALIDATION.md
│   ├── PHASE-7-DOCUMENTATION.md
│   └── PHASE-8-DEPLOYMENT-OPERATIONS.md
├── scripts/
│   └── search.js         # CLI tool (OpenClaw invokes this)
├── src/
│   ├── indexer.js        # MiniSearch wrapper, persistence
│   ├── crawler.js        # Domain-restricted crawler with politeness
│   ├── content-extractor.js
│   ├── url-normalizer.js
│   └── rate-limiter.js
├── test/
│   ├── unit/
│   ├── integration/
│   ├── e2e/
│   └── benchmarks/
├── data/
│   ├── index.json        # Search index (MiniSearch)
│   ├── index-docs.json   # Full documents (persisted)
│   └── crawl-state.json  # Crawler state for resume
└── logs/
    └── curated-search.log
```

## Adding New Domains

1. Edit `config.yaml`: add domain to `domains:` list (e.g., `- react.dev`)
2. Add corresponding seed URLs under `seeds:` (e.g., `"https://react.dev/learn"`)
3. Re-run crawl: `npm run crawl`

## License

MIT — see `LICENSE` file.

## Credits

- Built for OpenClaw
- Full-text search by [MiniSearch](https://github.com/lucaong/minisearch)
- Design: whitelist curation as the product

### SECURITY_INCIDENT_2026-02-14.md

# Security Incident Report & Remediation

**Date:** 2026-02-14  
**Reporter:** VirusTotal (scan of ClawHub skill)  
**Skill:** curated-search v1.0.3  
**Classification:** Suspicious (attack surface: unused network server component)  

---

## Issue

The published skill bundle contained `src/search-api.js`, a fully functional HTTP/Unix socket server that is:
- **Not referenced** by the skill's `package.json` (main entry is `scripts/search.js`)
- **Not used** by the CLI tool or OpenClaw integration
- **Documented** in README as "legacy — not used"
- **Present** in the distributed package due to `.clawhubignore` not excluding `src/` files

If a user misconfigured their skill handler to use this server, it would expose a network listener with potential SSRF/other risks. While the code itself includes SSRF prevention, the *presence* of an unused server is a security liability and causes false-positive "suspicious" flags.

---

## Root Cause

- Legacy refactoring: `search-api.js` was replaced by CLI tool but not deleted
- `.clawhubignore` excluded only build artifacts, not source files or specific internal docs
- The file remained in the repository and was included in published tarballs

---

## Actions Taken

### 1. Immediate Containment
- ✅ Deleted `src/search-api.js` from repository
- ✅ Removed legacy reference in README.md
- ✅ Updated `.clawhubignore` to exclude:
  - `*AUDIT*.md`, `*CRITICAL*.md`, `*GAP*.md`
  - `SYS_*`, `YACY_*` (internal audit/research docs)
  - `securityaudit/`
- ✅ Prepared clean publish version 1.0.4

### 2. Registry Cleanup
- ✅ Deleted duplicate skill `curated-search-skill` (v1.0.0)
- ⚠️ Published v1.0.3 (first attempt succeeded but later registry checks showed "not found")
- ⏳ Rate limit prevented immediate republish; will retry with v1.0.4 after cooldown

### 3. Documentation
- ✅ Updated `CHANGELOG.md` with security fixes
- ✅ Created `SECURITY_INCIDENT_2026-02-14.md` (this file)
- ✅ Updated `IMPLEMENTATION_PLAN.md` to add security review step for future publishes

---

## Current State

| File | Status |
|------|--------|
| `src/search-api.js` | DELETED |
| `README.md` | Cleaned (no legacy reference) |
| `.clawhubignore` | Updated with comprehensive exclusions |
| `package.json` | Version bumped to 1.0.4 |
| `CHANGELOG.md` | Updated with security fixes |

**ClawHub status:**
- `curated-search-skill` → DELETED
- `curated-search` → *pending clean publish* (rate limited)

---

## Next Steps

1. **Wait for rate limit** (~1-2 hours from 08:49 PST)
2. **Run publish script** (see `scripts/publish-clean.sh`) or manually:
   ```bash
   clawhub publish /home/q/.openclaw/workspace/skills/curated-search \
     --slug curated-search \
     --name "Curated Search" \
     --version 1.0.4 \
     --changelog "Security: removed unused search-api.js server component and related references. Cleaned .clawhubignore to exclude all internal audit files." \
     --no-input
   ```
3. **Verify** published bundle does NOT contain `search-api.js` or any internal audit files
4. **Update MEMORY.md** with this incident and resolution

---

## Prevention

Going forward, before any `clawhub publish`:
- Run `git status` to check for unexpected files
- Review `.clawhubignore` coverage
- Inspect the tarball: `tar -tzf $(clawhub pack ...)` if needed
- Ensure only `scripts/`, `src/` (excluding legacy), `config.yaml` (template), `README.md`, `SKILL.md`, `CHANGELOG.md` are included

---

**Resolved by:** Lieutenant Qrusher  
**Approved by:** Captain JAQ

### docs/deployment.md

# Deployment & Operations Guide

This guide covers running Curated Search in production-like environments: setup as a service, monitoring, backups, updates, and maintenance.

---

## 1. Installation Scenarios

### 1.1 Manual / Development

Already covered in `README.md`. Clone/copy skill, `npm install`, configure, `npm run crawl`.

### 1.2 System-wide (ClawHub)

Future: `openclaw skill install curated-search` will automate this.

---

## 2. Running the Crawler Periodically

The index needs to be refreshed periodically to capture updates. You can run the crawler:

- **Manually**: `npm run crawl`
- **Via cron**: Simple and effective
- **Via systemd timer**: Better logging, restart on failure

### 2.1 Cron Job (Simple)

```bash
# crontab -e (for user 'q')
0 2 * * 0 cd /home/q/.openclaw/workspace/skills/curated-search && /usr/bin/npm run crawl >> /var/log/curated-search/crawl.log 2>&1
```

Runs weekly at 2 AM Sunday. Adjust as needed.

### 2.2 systemd Timer (Recommended)

Provides structured logging, restart on failure, and status monitoring.

**Service file** (`systemd/curated-search-crawler.service`):

```ini
[Unit]
Description=Curated Search Crawler
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
User=q
WorkingDirectory=/home/q/.openclaw/workspace/skills/curated-search
ExecStart=/usr/bin/npm run crawl
# Standard output goes to journal
StandardOutput=journal
StandardError=journal
# Resource limits (optional)
MemoryLimit=500M
CPUQuota=50%
# On failure, don't retry immediately (timer controls next run)
```

**Timer file** (`systemd/curated-search-crawler.timer`):

```ini
[Unit]
Description=Weekly crawl of Curated Search index
Requires=curated-search-crawler.service

[Timer]
# Run weekly on Sunday at 2:00 AM
OnCalendar=weekly
Persistent=true
# Also run 5 minutes after boot if missed
OnBootSec=5min

[Install]
WantedBy=timers.target
```

**Install**:

```bash
# Copy to systemd directory (as root)
sudo cp systemd/curated-search-crawler.service systemd/curated-search-crawler.timer /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now curated-search-crawler.timer
```

**Check status**:

```bash
systemctl status curated-search-crawler.timer
systemctl list-timers | grep curated
journalctl -u curated-search-crawler.service -f
```

---

## 3. OpenClaw Integration Persistence

OpenClaw loads the skill at startup. No separate daemon is needed for search queries.

**Ensure**:
- Skill directory is in OpenClaw's skill search path (workspace or global)
- `skill.yaml` is valid
- OpenClaw has been restarted after adding/changing skill

**Verification**:
```bash
openclaw tools list | grep curated-search
```

---

## 4. Logging

- **Crawler** (when run via systemd or cron): logs go to journal or file (redirection)
- **Search tool**: verbose logs go to stderr; OpenClaw captures these in its own logs
- **Application logs**: See `logs/curated-search.log` if configured (see `config.yaml`)

**Log rotation**: If writing to file, set up logrotate:

`/etc/logrotate.d/curated-search`:
```
/home/q/.openclaw/workspace/skills/curated-search/logs/*.log {
  daily
  rotate 7
  compress
  missingok
  notifempty
  create 640 q q
  sharedscripts
  postrotate
    systemctl reload openclaw > /dev/null 2>&1 || true
  endscript
}
```

---

## 5. Backup & Recovery

### 5.1 What to Back Up

- `config.yaml` — your domain whitelist and settings
- `data/index.json` and `data/index-docs.json` — the search index
- `data/crawl-state.json` — crawler resume state (optional)
- `logs/` — for historical analysis (optional)

Do **not** back up `node_modules/` (reinstall with `npm ci`).

### 5.2 Backup Command

```bash
tar -czf /backup/curated-search-$(date +%Y%m%d).tar.gz \
  --exclude=node_modules \
  --exclude=data/tmp \
  /home/q/.openclaw/workspace/skills/curated-search/
```

Store backups off-disk or remote.

### 5.3 Recovery Steps

1. Stop OpenClaw (optional)
2. Restore tarball: `tar -xzf backup.tar.gz -C /home/q/.openclaw/workspace/skills/`
3. Reinstall dependencies: `npm ci`
4. Restart OpenClaw if stopped
5. Test search: `openclaw tool curated-search.search --query="test"`

If index is corrupted:
```bash
rm data/index.json data/index-docs.json
npm run crawl
```

---

## 6. Health Monitoring

### 6.1 Manual Health Check

Run the search tool with a known query:

```bash
node scripts/search.js --query="test" --limit=1
```

Exit 0 and JSON output means healthy.

### 6.2 Automated Health Check Script

`scripts/health-check.js`:

```javascript
#!/usr/bin/env node
const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const skillDir = path.resolve(__dirname, '..');

function fail(msg) {
  console.error('FAIL:', msg);
  process.exit(1);
}

// 1. Check index exists
const indexPath = path.join(skillDir, 'data', 'index.json');
if (!fs.existsSync(indexPath)) fail('Index missing');

// 2. Quick query test
try {
  const out = execSync('node scripts/search.js --query="test" --limit=1', {
    cwd: skillDir,
    encoding: 'utf8'
  });
  const res = JSON.parse(out);
  if (!Array.isArray(res)) fail('Invalid response format');
  console.log('OK: Index healthy');
} catch (e) {
  fail('Search failed: ' + e.message);
}
```

Make it executable: `chmod +x scripts/health-check.js`

**Cron check** (every hour):
```
0 * * * * /home/q/.openclaw/workspace/skills/curated-search/scripts/health-check.js || echo "ALERT: CuratedSearch down" | mail -s "CuratedSearch Alert" you@example.com
```

---

## 7. Updates & Versioning

### 7.1 Skill Versioning

Follow semantic versioning in `skill.yaml`. Update version on breaking changes.

### 7.2 Updating From Git

```bash
cd /home/q/.openclaw/workspace/skills/curated-search
git pull origin main
npm ci                    # install new dependencies
# If config schema changed, merge config.yaml carefully
openclaw gateway restart
```

### 7.3 Rollback

```bash
git checkout v1.0.0
npm ci
openclaw gateway restart
```

Or restore from backup.

---

## 8. Performance Tuning

| Symptom | Likely Cause | Adjustment |
|---------|--------------|------------|
| Slow search | Cold index (first query) | Acceptable; subsequent fast |
| Slow search (persistent) | Index too large for memory | Reduce `max_documents` or upgrade RAM |
| Crawl takes days | Low `delay` + many domains | Increase `delay` to avoid blocking, or accept long crawl |
| No results | Whitelist too narrow, depth too low | Add domains to `domains`, increase `depth` |
| Blocked by sites | `delay` too aggressive | Increase `delay` (e.g., 2000ms) |

---

## 9. Security & Permissions

- Skill directory readable by OpenClaw user
- `config.yaml` may contain domain lists (no secrets)
- Crawler respects robots.txt; does not hammer servers
- No external network calls from search tool (pure local file read)

Recommended permissions:
```bash
chmod 750 ~/.openclaw/workspace/skills/curated-search
chmod 640 config.yaml
chmod 600 data/*.json  # optional
```

---

## 10. Disaster Scenarios

| Scenario | Recovery |
|----------|----------|
| Disk failure | Restore from backup (config + index) |
| Index corrupted | Delete `data/index*.json` and re-run `npm run crawl` |
| OpenClaw config lost | Re-link skill dir, restart OpenClaw |
| Node upgrade breaks | Use nvm to pin Node version; test upgrades in staging first |

---

## 11. Monitoring Metrics

Track these (manually or via script):

- **Index size** (`du -h data/index.json`)
- **Crawl duration** (log timestamp)
- **Documents indexed** (from stats in crawl log)
- **Search latency** (measure with `time node scripts/search.js --query=test`)
- **Disk free** (`df -h` on data partition)

---

## 12. Maintenance Schedule

- **Daily**: Nothing (unless crawler running continuously)
- **Weekly** (after timer crawl): Check cron/systemd logs for errors; verify disk space
- **Monthly**: Review domain whitelist (remove dead domains, add new ones); check index growth; test backup restore
- **Quarterly**: Full re-crawl (delete index first) to clear accumulated artifacts; update dependencies (`npm update` then test)

---

## 13. Additional Resources

- `README.md` — main user guide
- `SKILL.md` — agent reference
- `PLAN.md` — original build plan
- `specs/` — detailed technical specs (Phases 1–8)

---

**End of Deployment Guide**

### skill.md

# Curated Search Skill

## Summary
Domain-restricted full-text search over a curated whitelist of technical documentation (MDN, Python docs, etc.). Provides clean, authoritative results without web spam.

## Tool: curated-search.search

Search the curated index.

### Parameters

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| `query` | string | yes | — | Search query terms |
| `limit` | number | no | 5 | Maximum results (capped by config.max_limit, typically 100) |
| `domain` | string | no | null | Filter to specific domain (e.g., `docs.python.org`) |
| `min_score` | number | no | 0.0 | Minimum relevance score (0.0–1.0); filters out low-quality matches |
| `offset` | number | no | 0 | Pagination offset (skip first N results) |

### Response

JSON array of result objects:

```json
[
  {
    "title": "Python Tutorial",
    "url": "https://docs.python.org/3/tutorial/",
    "snippet": "Python is an easy to learn, powerful programming language...",
    "domain": "docs.python.org",
    "score": 0.87,
    "crawled_at": 1707712345678
  }
]
```

**Fields:**
- `title` — Document title (cleaned)
- `url` — Source URL (canonical)
- `snippet` — Excerpt (~200 chars) from content
- `domain` — Hostname of source
- `score` — BM25 relevance score (higher is better; not normalized 0–1 but typically 0–1 range)
- `crawled_at` — Unix timestamp when page was crawled

### Example Agent Calls

```
search CuratedSearch for "python tutorial"
search CuratedSearch for "async await" limit=3 domain=developer.mozilla.org
search CuratedSearch for "linux man page" min_score=0.3
```

### Errors

If an error occurs, the tool exits non-zero and prints a JSON error object to stderr, e.g.:

```json
{
  "error": "index_not_found",
  "message": "Search index not found. The index has not been built yet.",
  "suggestion": "Run the crawler first: npm run crawl",
  "details": { "path": "data/index.json" }
}
```

Common error codes:

| Code | Meaning | Suggested Fix |
|------|---------|---------------|
| `config_missing` | Configuration file not found | Specify `--config` path or ensure config.yaml exists |
| `config_invalid` | YAML parsing failed | Check syntax in config.yaml |
| `config_missing_index_path` | `index.path` not set | Add index.path to config |
| `index_not_found` | Index file missing | Run `npm run crawl` to build index |
| `index_corrupted` | Index file incompatible or corrupted | Rebuild index with `npm run crawl` |
| `index_init_failed` | Unexpected index initialization error | Check permissions, reinstall dependencies |
| `missing_query` | No query provided | Provide `--query` argument |
| `query_too_long` | Query exceeds 1000 characters | Shorten the query |
| `limit_exceeded` | Limit > config.max_limit | Use a smaller limit |
| `invalid_domain` | Domain filter malformed | Use format like `docs.python.org` |
| `conflicting_flags` | Mutually exclusive flags used (e.g., `--stats` with `--query`) | Use flags correctly |
| `stats_failed` | Could not retrieve index stats | Ensure index is accessible |
| `search_failed` | Search execution threw an error | Check query and index integrity |

## Configuration

Edit `config.yaml` in the skill directory. Key sections:

- `domains` — whitelist of allowed domains (required)
- `seeds` — starting URLs for crawling
- `crawl` — depth, delay, timeout, max_documents
- `content` — min_content_length, max_content_length
- `index` — path to index files
- `search` — default_limit, max_limit, min_score

See `README.md` for full configuration docs.

## Support

- Full documentation: `README.md`
- Technical specs: `specs/`
- Build plan: `PLAN.md`
- Contributor guide: `CONTRIBUTING.md`
- Issues: Report on GitHub (or via OpenClaw maintainers)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qsmtco",
  "slug": "curated-search",
  "displayName": "Curated Search",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1771391861901,
    "commit": "https://github.com/openclaw/skills/commit/c23d8f27d1c57d70fdcb4a8b7caebc57e326d358"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1771100762578,
      "commit": "https://github.com/openclaw/skills/commit/ece0ebc835f0cd54cc99142b42e1f550c3547517"
    },
    {
      "version": "1.0.4",
      "publishedAt": 1771097215461,
      "commit": "https://github.com/openclaw/skills/commit/9bdcce147bf3d0866e67de816e3668153c9e2b24"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771087689258,
      "commit": "https://github.com/openclaw/skills/commit/b426d9bb40341f1680f0c5b27d9282543ff37df1"
    }
  ]
}
```

### config.yaml

```yaml
# Curated Search Configuration
# Edit this file to customize domains and crawl behavior
# See DOMAIN_GUIDE.md for rationale behind each domain

# =============================================================================
# DOMAIN WHITELIST
# =============================================================================
# These are the ONLY domains allowed in the search index.
# Crawler will reject any URL not matching these domains.

domains:
  # --- Programming Languages & Runtimes ---
  - python.org                    # Official Python docs
  - docs.python.org               # Python documentation subdomain
  - nodejs.org                    # Node.js runtime documentation
  - docs.nodejs.org               # Node docs subdomain (if exists)
  
  # --- Web Development ---
  - developer.mozilla.org         # MDN Web Docs (HTML, CSS, JS, Web APIs)
  
  # --- System Administration & Linux ---
  - man7.org                      # Linux man pages (system calls, C APIs)
  - linux.die.net                 # Alternative Linux man pages
  
  # --- Q&A and Community ---
  - stackoverflow.com             # Programming Q&A (high value, use carefully)
  - stackprinter.appspot.com      # Stack Overflow text-only (crawl-friendly)
  
  # --- Code Repositories ---
  - github.com                    # Code repos, READMEs
  - raw.githubusercontent.com     # Raw markdown files from GitHub
  
  # --- Encyclopedia & Reference ---
  - en.wikipedia.org              # Wikipedia (Computing/Technology topics)
  
  # --- Self-Documentation ---
  - docs.openclaw.ai              # OpenClaw own docs

# =============================================================================
# SEED URLS (Start Points for Crawling)
# =============================================================================
# These are the entry points where crawling begins.
# Using specific docs paths instead of homepages for better content.

seeds:
  # Python documentation
  - "https://docs.python.org/3/"
  - "https://docs.python.org/3/library/"
  - "https://docs.python.org/3/tutorial/"
  
  # Node.js documentation
  - "https://nodejs.org/api/"
  - "https://nodejs.org/docs/"
  
  # MDN Web Docs (focus on JavaScript and Web APIs)
  - "https://developer.mozilla.org/en-US/docs/Web/JavaScript"
  - "https://developer.mozilla.org/en-US/docs/Web/API"
  - "https://developer.mozilla.org/en-US/docs/Web/HTML"
  - "https://developer.mozilla.org/en-US/docs/Web/CSS"
  
  # Linux man pages
  - "https://man7.org/linux/man-pages/"
  - "https://linux.die.net/man/"
  
  # Stack Overflow (specific tags via text-friendly StackPrinter)
  # Note: These are examples. Full SO crawling requires different strategy.
  - "http://stackprinter.appspot.com/export?service=stackoverflow&language=en&width=640&height=800&tag=python&height=10"
  
  # GitHub (specific high-value repos - examples)
  - "https://github.com/nodejs/node/blob/main/README.md"
  - "https://github.com/python/cpython/blob/main/README.rst"
  
  # Wikipedia (Computing category entry point)
  - "https://en.wikipedia.org/wiki/Computer_programming"
  - "https://en.wikipedia.org/wiki/Linux"
  - "https://en.wikipedia.org/wiki/JavaScript"
  
  # OpenClaw docs
  - "https://docs.openclaw.ai/"

# =============================================================================
# CRAWL SETTINGS
# =============================================================================

crawl:
  # Depth: How many link hops from seeds to follow
  # 0 = index seeds only
  # 1 = seeds + direct links
  # 2 = recommended for MVP (covers most docs sites)
  # 3+ = deep crawl (use with caution)
  depth: 2
  
  # Delay: Milliseconds between requests to same host
  # 1000ms = 1 second = 60 requests/minute (polite)
  # 500ms = 120 requests/minute (aggressive, use on your own sites only)
  delay: 1000
  
  # Timeout: Seconds before giving up on a request
  timeout: 30
  
  # User agent: Identify yourself properly
  user_agent: "CuratedSearch/1.0 (OpenClaw Bot; +https://github.com/openclaw/openclaw)"
  
  # Max documents: Stop after indexing this many pages
  # Protects against runaway crawls
  max_documents: 10000
  
  # Concurrent requests: Parallel fetches per domain
  # 1 = sequential (safest for unknown sites)
  # 2-3 = moderate (use with known good sites)
  # 5+ = aggressive (risk of being blocked)
  concurrent_requests: 1
  
  # Respect robots.txt: Should we honor robots.txt disallow rules?
  respect_robots: true

# =============================================================================
# CONTENT FILTERING
# =============================================================================

# URL patterns to NEVER index (regular expressions)
# These are skipped regardless of domain
skip_patterns:
  - '^/search'                    # Internal search pages
  - '^/login'                     # Login forms
  - '^/logout'                    # Logout links
  - '^/admin'                     # Admin areas
  - '^/user/'                     # User profile pages (often low value)
  - '\.(pdf|zip|tar|gz|rar|exe|dmg|pkg|deb|rpm)$'  # Binary downloads
  - '\.(jpg|jpeg|png|gif|svg|ico|woff|woff2|ttf|eot)$'  # Images/fonts
  - '\.(css|js|map)$'             # Static assets
  - '\?(source|ref|utm)_'         # Tracking parameters
  - '#'                           # Fragment-only URLs
  - '/tag/'                       # Tag pages (often duplicate content)
  - '/category/'                  # Category listings (often duplicate)

# Content must be at least this many characters to be indexed
min_content_length: 200

# Maximum content size to index (characters)
# Prevents indexing huge pages (PDFs rendered as HTML, etc.)
max_content_length: 50000

# =============================================================================
# INDEX SETTINGS
# =============================================================================

index:
  # Path to index files (relative to skill directory)
  # Format: JSON files (MiniSearch serialized format)
  path: "data/index"
  
  # Auto-save: Save index after every N documents
  # 0 = only save at end of crawl
  # 10 = save frequently (slower but safer)
  # 100 = balanced
  auto_save_after: 100

# =============================================================================
# SEARCH SETTINGS
# =============================================================================

search:
  # Default result limit for queries
  default_limit: 10
  
  # Maximum results allowed per query
  max_limit: 100
  
  # Minimum score threshold for results
  # Results below this score are filtered out
  # 0.0 = no filtering
  # 0.3 = moderate quality filter
  min_score: 0.0

# =============================================================================
# LOGGING
# =============================================================================

logging:
  # Log level: debug, info, warn, error
  level: "info"
  
  # Log file path (relative to skill directory)
  file: "logs/curated-search.log"
  
  # Also print to console?
  console: true

# =============================================================================
# ENVIRONMENT OVERRIDES
# =============================================================================
# Uncomment to override for specific environments
# 
# development:
#   crawl:
#     depth: 1
#     delay: 100
#   logging:
#     level: "debug"
#
# production:
#   crawl:
#     depth: 2
#     delay: 2000
#     max_documents: 50000
#   logging:
#     level: "warn"
#     file: "/var/log/curated-search.log"
```

### package.json

```json
{
  "name": "curated-search",
  "version": "1.0.5",
  "description": "Domain-restricted full-text search for OpenClaw",
  "main": "scripts/search.js",
  "bin": {
    "curated-search": "./scripts/search.js"
  },
  "scripts": {
    "search": "node scripts/search.js",
    "crawl": "node scripts/crawl.js",
    "test": "jest --coverage=false",
    "test:unit": "jest --testPathPattern=unit --coverage",
    "test:integration": "jest --testPathPattern=integration",
    "test:e2e": "node test/e2e/run.js",
    "test:all": "npm run test:unit && npm run test:integration && npm run test:e2e",
    "bench": "node test/benchmarks/search-bench.js"
  },
  "keywords": [
    "openclaw",
    "search",
    "crawler",
    "curated"
  ],
  "author": "Qrusher",
  "license": "MIT",
  "devDependencies": {
    "jest": "^29.7.0",
    "tmp": "^0.2.1",
    "nock": "^13.4.0"
  },
  "dependencies": {
    "jsdom": "^24.0.0",
    "marked": "^12.0.0",
    "minimist": "^1.2.8",
    "minisearch": "^6.3.0",
    "node-fetch": "^2.6.7",
    "robots-parser": "^2.2.1",
    "yaml": "^2.3.4"
  }
}
```

### scripts/crawl.js

```javascript
#!/usr/bin/env node
// SECURITY MANIFEST:
//   Environment variables accessed: NONE
//   External endpoints called: User-configured domains from config.yaml during crawling (whitelist only)
//   Local files read: config.yaml
//   Local files written: data/index/*
/**
 * Curated Crawler Runner
 *
 * Entry point for `npm run crawl`.
 * Loads config, initializes indexer, starts crawler.
 */

const fs = require('fs');
const path = require('path');
const yaml = require('yaml');
const CuratedCrawler = require('../src/crawler');
const Indexer = require('../src/indexer');

async function main() {
  try {
    // Load configuration
    const configPath = path.resolve(__dirname, '..', 'config.yaml');
    if (!fs.existsSync(configPath)) {
      console.error(`Configuration not found: ${configPath}`);
      process.exit(1);
    }

    const yamlStr = fs.readFileSync(configPath, 'utf8');
    const config = yaml.parse(yamlStr);

    // Ensure index directory exists
    const indexPath = path.isAbsolute(config.index.path)
      ? config.index.path
      : path.resolve(__dirname, '..', config.index.path);
    const indexDir = path.dirname(indexPath);
    if (!fs.existsSync(indexDir)) {
      fs.mkdirSync(indexDir, { recursive: true });
    }

    // Initialize indexer
    const indexer = new Indexer({ ...config.index, path: indexPath });
    indexer.open();

    // Initialize and start crawler
    const crawler = new CuratedCrawler(config, indexer);
    await crawler.start();

    // Note: crawler.start() calls finalize() which exits the process on completion.
    // But if it rejects, we catch below.
  } catch (error) {
    console.error('Crawler failed:', error);
    process.exit(1);
  }
}

main();
```

### scripts/health-check.js

```javascript
#!/usr/bin/env node
// SECURITY MANIFEST:
//   Environment variables accessed: NONE
//   External endpoints called: NONE (checks local index and may invoke local search tool)
//   Local files read: config.yaml, data/index/*
//   Local files written: NONE
/**
 * Health check for Curated Search skill
 *
 * Verifies index exists and search tool returns valid results.
 * Exit 0 = healthy, non-zero = failure.
 */

const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const skillDir = path.resolve(__dirname, '..');

function fail(msg) {
  console.error(`[ERROR] ${msg}`);
  process.exit(1);
}

function log(msg) {
  console.log(`[INFO] ${msg}`);
}

// 1. Check index files exist
const indexPath = path.join(skillDir, 'data', 'index.json');
const docsPath = path.join(skillDir, 'data', 'index-docs.json');

if (!fs.existsSync(indexPath)) {
  fail('Index missing: ' + indexPath);
}
if (!fs.existsSync(docsPath)) {
  fail('Documents file missing: ' + docsPath);
}

// 2. Run quick query
try {
  const result = spawnSync(process.execPath || 'node', [
    path.join(skillDir, 'scripts', 'search.js'),
    '--query=test',
    '--limit=1'
  ], {
    cwd: skillDir,
    encoding: 'utf8',
    env: process.env
  });

  if (result.exitCode !== 0) {
    fail('Search tool exited ' + result.exitCode + ': ' + result.stderr);
  }

  const output = JSON.parse(result.stdout);
  if (!Array.isArray(output)) {
    fail('Invalid output format (expected array)');
  }

  log('Index healthy: ' + output.length + ' results returned');
} catch (e) {
  fail('Health check exception: ' + e.message);
}

log('All checks passed');
process.exit(0);
```

### scripts/publish-clean.sh

```shell
#!/bin/bash
# SECURITY MANIFEST:
#   Environment variables accessed: NONE (except those used by clawhub CLI)
#   External endpoints called: ClawHub registry API (publish)
#   Local files read: skill directory, config files
#   Local files written: none
#
# Republish curated-search after remediation
# Run this after rate limit resets (wait ~1-2 hours)

cd /home/q/.openclaw/workspace/skills/curated-search

# Ensure version is 1.0.4 (increment from 1.0.3)
# Update package.json and CHANGELOG.md first if needed

clawhub publish . \
  --slug curated-search \
  --name "Curated Search" \
  --version 1.0.4 \
  --changelog "Security: removed unused search-api.js server component and related references. Cleaned .clawhubignore to exclude all internal audit files." \
  --no-input
```

### scripts/search.js

```javascript
#!/usr/bin/env node
// SECURITY MANIFEST:
//   Environment variables accessed: NONE
//   External endpoints called: NONE (search operates on local index only)
//   Local files read: config.yaml, data/index/*
//   Local files written: NONE
/**
 * Curated Search Tool - Phase 4 Implementation
 *
 * Command-line search interface for OpenClaw.
 * Loads index, executes queries, returns JSON results.
 *
 * @version 1.0.0
 */

const fs = require('fs');
const path = require('path');
const yaml = require('yaml');
const MiniSearch = require('minisearch');
const Indexer = require('../src/indexer');

// ============================================================================
// CONSTANTS
// ============================================================================

const VERSION = '1.0.0';
const DEFAULT_CONFIG_PATH = path.resolve(__dirname, '..', 'config.yaml');
const DEFAULT_INDEX_PATH = 'data/index';
const MAX_LIMIT_HARD = 1000; // Internal safety cap
const MAX_QUERY_LENGTH = 1000;
const DEFAULT_LIMIT = 10;

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Print help message to stderr
 */
function printHelp() {
  const help = `
Curated Search Tool v${VERSION}
Usage: node scripts/search.js [options] [--query "search terms"]

Options:
  -q, --query <string>       Search query (required unless --stats or --help)
  -l, --limit <number>       Maximum results (default: ${DEFAULT_LIMIT}, max: config.max_limit)
  -d, --domain <string>      Filter to specific domain (e.g., docs.python.org)
  --min-score <number>       Minimum score threshold (0.0 - 1.0)
  --offset <number>         Pagination offset (default: 0)
  --pretty                 Pretty-print JSON output
  --verbose                Show timing and debug information
  --config <path>          Path to config.yaml (default: ${DEFAULT_CONFIG_PATH})
  --stats                  Show index statistics
  --version               Show version information
  --help                  Show this help message

Examples:
  node scripts/search.js --query="python tutorial" --limit=5
  node scripts/search.js "javascript closure" --domain=developer.mozilla.org
  node scripts/search.js --stats

Exit codes:
  0  Success (even if zero results)
  1  Error (missing query, invalid args, etc.)
  2  Configuration error
  3  Index corruption or missing
`;
  console.error(help);
  process.exit(0);
}

/**
 * Print version to stderr
 */
function printVersion() {
  console.error(`Curated Search Tool ${VERSION}`);
  try {
    const pkgPath = path.resolve(__dirname, 'node_modules', 'minisearch', 'package.json');
    const pkg = JSON.parse(fs.readFileSync(pkgPath, 'utf8'));
    console.error('MiniSearch: ' + pkg.version);
  } catch (e) {
    console.error('MiniSearch: (unable to determine version)');
  }
  process.exit(0);
}

/**
 * Format output JSON (pretty or compact)
 */
function formatOutput(data, pretty = false) {
  if (pretty) {
    return JSON.stringify(data, null, 2);
  }
  return JSON.stringify(data);
}

/**
 * Write error message to stderr and exit
 */
function errorExit(code, details) {
  const errorObj = {
    error: details.code,
    message: details.message,
    ...(details.suggestion && { suggestion: details.suggestion }),
    ...(details.details && { details: details.details })
  };
  console.error(JSON.stringify(errorObj));
  process.exit(code);
}

/**
 * Validate domain format (simple check)
 */
function isValidDomain(domain) {
  // Very basic: should have at least one dot and no spaces
  return typeof domain === 'string' &&
         domain.length > 0 &&
         domain.includes('.') &&
         !domain.includes(' ') &&
         !domain.startsWith('.') &&
         !domain.endsWith('.');
}

/**
 * Get effective limit (apply hard cap)
 */
function getEffectiveLimit(userLimit, configLimit, hardCap = MAX_LIMIT_HARD) {
  const effective = userLimit || configLimit || DEFAULT_LIMIT;
  return Math.min(effective, hardCap);
}

// ============================================================================
// ARGUMENT PARSING
// ============================================================================

// Use minimist for robust parsing
const minimist = require('minimist');

const args = minimist(process.argv.slice(2), {
  string: ['query', 'domain', 'config'],
  number: ['limit', 'min-score', 'offset'],
  boolean: ['pretty', 'verbose', 'stats', 'version', 'help'],
  alias: {
    q: 'query',
    l: 'limit',
    d: 'domain',
    v: 'verbose',
    h: 'help'
  },
  default: {
    limit: DEFAULT_LIMIT,
    'min-score': 0,
    offset: 0
  }
});

// ============================================================================
// EARLY EXIT FLAGS (before heavy work)
// ============================================================================

if (args.help) {
  printHelp();
}

if (args.version) {
  printVersion();
}

// ============================================================================
// LOAD CONFIGURATION
// ============================================================================

let config;
const configPath = args.config || DEFAULT_CONFIG_PATH;

try {
  if (!fs.existsSync(configPath)) {
    errorExit(2, {
      code: 'config_missing',
      message: `Configuration file not found: ${configPath}`,
      suggestion: 'Ensure you are running from the skill directory or specify --config path'
    });
  }

  const yamlStr = fs.readFileSync(configPath, 'utf8');
  config = yaml.parse(yamlStr);
} catch (e) {
  errorExit(2, {
    code: 'config_invalid',
    message: `Failed to parse configuration: ${e.message}`,
    suggestion: 'Check YAML syntax in config.yaml',
    details: { path: configPath, error: e.message }
  });
}

// Config sanity checks
if (!config.index || !config.index.path) {
  errorExit(2, {
    code: 'config_missing_index_path',
    message: 'Configuration missing index.path',
    suggestion: 'Add index.path to config.yaml'
  });
}

if (!config.search) {
  config.search = {};
}

// ============================================================================
// VALIDATION
// ============================================================================

const validationErrors = [];

// Query validation
if (!args.stats && !args.query) {
  validationErrors.push({
    code: 'missing_query',
    message: 'Search query is required (use --query or positional argument)',
    suggestion: 'curated-search --query="python" or curated-search "python"'
  });
}

if (args.query && typeof args.query === 'string' && args.query.length > MAX_QUERY_LENGTH) {
  validationErrors.push({
    code: 'query_too_long',
    message: `Query exceeds ${MAX_QUERY_LENGTH} character limit`,
    suggestion: 'Shorten your query',
    details: { length: args.query.length }
  });
}

// Limit validation
const effectiveLimit = getEffectiveLimit(args.limit, config.search.default_limit);
if (args.limit && args.limit > (config.search.max_limit || 100)) {
  validationErrors.push({
    code: 'limit_exceeded',
    message: `Limit cannot exceed ${config.search.max_limit || 100}`,
    suggestion: `Use --limit <= ${config.search.max_limit || 100}`
  });
}

// Domain validation
if (args.domain && !isValidDomain(args.domain)) {
  validationErrors.push({
    code: 'invalid_domain',
    message: `Invalid domain format: ${args.domain}`,
    suggestion: 'Use format like "docs.python.org" (no protocol)'
  });
}

// Mutually exclusive flags
if (args.stats && args.query) {
  validationErrors.push({
    code: 'conflicting_flags',
    message: 'Cannot use --stats with --query',
    suggestion: 'Use --stats alone to show index statistics'
  });
}

// Report validation errors
if (validationErrors.length > 0) {
  errorExit(1, validationErrors[0]);
}

// ============================================================================
// INITIALIZE INDEXER
// ============================================================================

let indexer;
try {
  // Resolve index path (relative to skill directory)
  const indexPath = path.isAbsolute(config.index.path)
    ? config.index.path
    : path.resolve(__dirname, '..', config.index.path);

  // Check index file exists
  const indexFile = indexPath + '.json';
  if (!fs.existsSync(indexFile)) {
    errorExit(3, {
      code: 'index_not_found',
      message: 'Search index not found. The index has not been built yet.',
      suggestion: 'Run the crawler first: npm run crawl',
      details: { path: indexFile }
    });
  }

  // Create indexer with resolved path
  const indexerConfig = { ...config.index, path: indexPath };
  indexer = new Indexer(indexerConfig);

  const loaded = indexer.open();
  // Note: open() returns false if it created a fresh index (no existing data)
  // That's okay for search (we'll get zero results)
} catch (e) {
  // Distinguish corruption errors
  if (e.message && e.message.includes('loadJSON')) {
    errorExit(3, {
      code: 'index_corrupted',
      message: 'Index file is corrupted or incompatible with this version',
      suggestion: 'Rebuild the index by running: npm run crawl',
      details: { error: e.message }
    });
  }

  console.error(JSON.stringify({
    error: 'index_init_failed',
    message: `Failed to initialize index: ${e.message}`,
    suggestion: 'Check index files and permissions'
  }));
  process.exit(1);
}

// ============================================================================
// HANDLE --stats MODE
// ============================================================================

if (args.stats) {
  try {
    const stats = indexer.getStats();
    const output = {
      documents: stats.documents,
      domains: stats.domain_breakdown ? Object.keys(stats.domain_breakdown).length : stats.domains,
      domain_breakdown: stats.domain_breakdown || {},
      oldest_crawl: stats.oldest_crawl ? new Date(stats.oldest_crawl).toISOString() : null,
      newest_crawl: stats.newest_crawl ? new Date(stats.newest_crawl).toISOString() : null,
      index_path: config.index.path
    };
    console.log(formatOutput(output, args.pretty));
    indexer.close();
    process.exit(0);
  } catch (e) {
    errorExit(1, {
      code: 'stats_failed',
      message: `Failed to get statistics: ${e.message}`
    });
  }
}

// ============================================================================
// PERFORM SEARCH
// ============================================================================

const startTime = Date.now();

try {
  // Prepare search options
  const searchOptions = {
    limit: effectiveLimit,
    offset: args.offset || 0,
    minScore: args['min-score'] !== undefined ? args['min-score'] : (config.search.min_score || 0)
  };

  if (args.domain) {
    searchOptions.domainFilter = args.domain;
  }

  // Execute search
  const result = indexer.search(args.query, searchOptions);

  // Build response
  const response = {
    query: args.query,
    total: result.total,
    results: result.results,
    took_ms: Date.now() - startTime,
    limit: effectiveLimit,
    offset: searchOptions.offset
  };

  // Output on stdout
  console.log(formatOutput(response, args.pretty));

  // Verbose logging to stderr
  if (args.verbose) {
    console.error(`[INFO] Search completed in ${response.took_ms}ms`);
    console.error(`[INFO] Query: "${args.query}"`);
    console.error(`[INFO] Options: ${JSON.stringify(searchOptions)}`);
    console.error(`[INFO] Found ${result.total} results, returning ${result.results.length} (limit ${effectiveLimit})`);
  }

  indexer.close();
  process.exit(0);

} catch (e) {
  console.error(JSON.stringify({
    error: 'search_failed',
    message: `Search execution failed: ${e.message}`,
    suggestion: 'Check query syntax and index integrity',
    details: { query: args.query, stack: args.verbose ? e.stack : undefined }
  }));
  indexer.close();
  process.exit(1);
}
```

### scripts/validate-config.js

```javascript
#!/usr/bin/env node
// SECURITY MANIFEST:
//   Environment variables accessed: NONE
//   External endpoints called: NONE
//   Local files read: config.yaml
//   Local files written: NONE
/**
 * Config Validator
 *
 * Validates config.yaml for:
 * - Required fields present
 * - Domain/seeds consistency
 * - Value ranges reasonable
 * - Seed URLs match whitelisted domains
 */

const fs = require('fs');
const path = require('path');
const yaml = require('yaml');

// Parse --config argument to override default config path
let configPath = path.resolve(__dirname, '..', 'config.yaml');
const args = process.argv.slice(2);
const configIdx = args.indexOf('--config');
if (configIdx !== -1 && args[configIdx + 1]) {
  configPath = path.resolve(args[configIdx + 1]);
}

const errors = [];
const warnings = [];

function validate() {
  console.log('Validating configuration...\n');

  // Check file exists
  if (!fs.existsSync(configPath)) {
    errors.push(`Config file not found: ${configPath}`);
    return;
  }

  // Parse YAML
  let config;
  try {
    const yamlStr = fs.readFileSync(configPath, 'utf8');
    config = yaml.parse(yamlStr);
  } catch (e) {
    errors.push(`YAML parse error: ${e.message}`);
    return;
  }

  // Required top-level sections
  const required = ['domains', 'seeds', 'crawl', 'index', 'search'];
  for (const key of required) {
    if (!config[key]) {
      errors.push(`Missing required section: ${key}`);
    }
  }

  // Validate domains
  if (config.domains) {
    if (!Array.isArray(config.domains) || config.domains.length === 0) {
      errors.push('domains must be a non-empty array');
    } else {
      // Check for duplicates
      const unique = new Set(config.domains);
      if (unique.size !== config.domains.length) {
        warnings.push('Duplicate domains detected');
      }

      // Validate domain format (simple check)
      config.domains.forEach((domain, i) => {
        if (!domain.includes('.')) {
          errors.push(`Invalid domain format at index ${i}: ${domain}`);
        }
        if (domain.startsWith('http://') || domain.startsWith('https://')) {
          errors.push(`Domain should NOT include protocol, remove 'https://': ${domain}`);
        }
      });
    }
  }

  // Validate seeds
  if (config.seeds) {
    if (!Array.isArray(config.seeds) || config.seeds.length === 0) {
      errors.push('seeds must be a non-empty array');
    } else {
      // Check each seed URL matches a whitelisted domain
      if (config.domains) {
        config.seeds.forEach((seed, i) => {
          try {
            const url = new URL(seed);
            const hostname = url.hostname;
            
            // Check if this hostname or its parent domain is whitelisted
            const isWhitelisted = config.domains.some(domain => {
              return hostname === domain || hostname.endsWith('.' + domain);
            });
            
            if (!isWhitelisted) {
              errors.push(`Seed ${i} hostname '${hostname}' not in domain whitelist: ${seed}`);
            }
          } catch (e) {
            errors.push(`Invalid URL at seeds[${i}]: ${seed}`);
          }
        });
      }
    }
  }

  // Validate crawl settings
  if (config.crawl) {
    const c = config.crawl;
    
    if (typeof c.depth !== 'number' || c.depth < 0 || c.depth > 5) {
      errors.push('crawl.depth must be a number between 0 and 5');
    }
    
    if (typeof c.delay !== 'number' || c.delay < 0) {
      errors.push('crawl.delay must be a non-negative number (milliseconds)');
    }
    
    if (typeof c.timeout !== 'number' || c.timeout < 1) {
      errors.push('crawl.timeout must be a positive number (seconds)');
    }
    
    if (typeof c.max_documents !== 'number' || c.max_documents < 1) {
      errors.push('crawl.max_documents must be a positive number');
    }
    
    if (typeof c.concurrent_requests !== 'number' || c.concurrent_requests < 1) {
      errors.push('crawl.concurrent_requests must be at least 1');
    }
    
    // Warnings for aggressive settings
    if (c.delay < 500) {
      warnings.push(`crawl.delay is very low (${c.delay}ms) - risk of being blocked`);
    }
    
    if (c.concurrent_requests > 3) {
      warnings.push(`crawl.concurrent_requests is high (${c.concurrent_requests})`);
    }
    
    if (c.depth > 3) {
      warnings.push(`crawl.depth is high (${c.depth}) - will crawl extensively`);
    }
  }

  // Validate index settings
  if (config.index) {
    if (!config.index.path) {
      errors.push('index.path is required');
    }
    
    if (config.index.auto_save_after !== undefined) {
      if (typeof config.index.auto_save_after !== 'number' || config.index.auto_save_after < 0) {
        errors.push('index.auto_save_after must be a non-negative number');
      }
    }
    
    if (config.index.min_content_length !== undefined && config.index.min_content_length < 50) {
      warnings.push('index.min_content_length is very low - may index navigation pages');
    }
  }

  // Validate search settings
  if (config.search) {
    if (config.search.default_limit !== undefined) {
      const dl = config.search.default_limit;
      if (typeof dl !== 'number' || dl < 1 || dl > 100) {
        errors.push('search.default_limit must be between 1 and 100');
      }
    }
    
    if (config.search.max_limit !== undefined) {
      const ml = config.search.max_limit;
      if (typeof ml !== 'number' || ml < 1) {
        errors.push('search.max_limit must be a positive number');
      }
    }

    // Cross-field validation: default_limit <= max_limit
    if (config.search.default_limit !== undefined && config.search.max_limit !== undefined) {
      if (config.search.default_limit > config.search.max_limit) {
        errors.push('search.default_limit cannot exceed search.max_limit');
      }
    }
  }

  // Report results
  console.log('--- Validation Results ---\n');
  
  if (errors.length === 0 && warnings.length === 0) {
    console.log('✅ Configuration is valid!\n');
    console.log(`Domains configured: ${config.domains.length}`);
    console.log(`Seed URLs configured: ${config.seeds.length}`);
    console.log(`Max crawl depth: ${config.crawl.depth}`);
    console.log(`Crawl delay: ${config.crawl.delay}ms`);
    console.log(`Max documents: ${config.crawl.max_documents}`);
    return 0;
  }

  if (errors.length > 0) {
    console.error(`❌ ERRORS (${errors.length}):\n`);
    errors.forEach(e => console.error(`  • ${e}`));
    console.error('');
  }
  
  if (warnings.length > 0) {
    console.error(`⚠️  WARNINGS (${warnings.length}):\n`);
    warnings.forEach(w => console.error(`  • ${w}`));
    console.error('');
  }

  return errors.length > 0 ? 1 : 0;
}

const exitCode = validate();
process.exit(exitCode);
```

### skill.yaml

```yaml
# Curated Search Skill Manifest
# OpenClaw skill definition

name: "curated-search"
version: "1.0.5"
description: "Domain-restricted full-text search over curated technical documentation"
author: "Qrusher"
license: "MIT"

# Tool definitions
tools:
  - name: "search"
    description: "Search the curated index for technical documentation"
    parameters:
      - name: "query"
        type: "string"
        required: true
        description: "Search query terms"
      - name: "limit"
        type: "number"
        required: false
        default: 5
        description: "Maximum results (capped by config.max_limit)"
      - name: "domain"
        type: "string"
        required: false
        description: "Filter to specific domain (e.g., docs.python.org)"
      - name: "min_score"
        type: "number"
        required: false
        default: 0.0
        description: "Minimum relevance score (0.0-1.0)"
      - name: "offset"
        type: "number"
        required: false
        default: 0
        description: "Pagination offset"
    command: "node scripts/search.js"
    return_type: "json"
    timeout: 30
    success_exit_codes: [0]

# Dependencies (informational - not auto-installed by OpenClaw)
requirements:
  - "minisearch"
  - "minimist"
  - "yaml"
  - "robots-parser"
  - "node-fetch"
  - "jsdom"

# Setup instructions (for manual installation)
setup:
  - "npm install"
  - "npm run crawl   # optional: build initial index"
  - "echo 'Skill is ready once index is built'"

# Optional: config defaults can be overridden per-install
config:
  index:
    path: "data/index"
  search:
    default_limit: 10
    max_limit: 100
    min_score: 0.0
```

### src/content-extractor.js

```javascript
/**
 * Content Extractor - Phase 3.2 Implementation
 *
 * Converts raw HTML into clean, searchable text content.
 * Implements full pipeline: type detection, boilerplate removal, title extraction,
 * content extraction with code preservation, excerpt generation, quality validation.
 */

const { JSDOM } = require('jsdom');
const { marked } = require('marked');

class ContentExtractor {
  constructor(config) {
    this.config = config;
    this.minContentLength = config.content?.min_content_length || 500;
    this.maxContentLength = config.content?.max_content_length || 50000;
  }

  // ============================================================================
  // MAIN ENTRY POINT
  // ============================================================================

  /**
   * Extract content from HTML
   * @param {string} html - Raw HTML
   * @param {string} url - Source URL
   * @returns {Object} { title, content, excerpt, quality, type, issues }
   */
  async extract(html, url) {
    const dom = new JSDOM(html, { url });
    const doc = dom.window.document;

    // 1. Detect content type
    const type = this.detectContentType(doc, url);

    // 2. Remove boilerplate (clone to avoid mutating original)
    const cleanedDoc = this.removeBoilerplate(doc.cloneNode(true));

    // 3. Extract title with priority
    const title = this.extractTitle(cleanedDoc, url);

    // 4. Extract main content based on type
    let content = await this.extractContent(cleanedDoc, type, url);

    if (!content || content.length < 100) {
      // Fallback: body with boilerplate removal
      content = this.extractBodyFallback(cleanedDoc);
    }

    // 5. Normalize content (whitespace, code preservation)
    content = this.normalizeContent(content);

    // 6. Truncate if too long (reserve space for ellipsis)
    if (content.length > this.maxContentLength) {
      const ellipsis = '...';
      const max = this.maxContentLength;
      // Ensure we leave room for ellipsis
      const truncateLen = Math.max(max - ellipsis.length, 0);
      content = content.substring(0, truncateLen).trim() + ellipsis;
    }

    // 7. Generate excerpt (without code blocks)
    const excerpt = this.generateExcerpt(content);

    // 8. Quality validation
    const validation = this.validateQuality(content, title, url);

    return {
      title,
      content,
      excerpt,
      quality: validation.quality,
      type,
      issues: validation.issues,
      url
    };
  }

  // ============================================================================
  // 1. CONTENT TYPE DETECTION
  // ============================================================================

  detectContentType(doc, url) {
    try {
      const urlObj = new URL(url);
      const hostname = urlObj.hostname;

      // Order matters: check special hosts first
      if (hostname === 'raw.githubusercontent.com') {
        return 'github_markdown';
      }

      if (hostname === 'stackprinter.appspot.com') {
        return 'stackprinter';
      }

      // Site-specific map
      const siteMap = {
        'developer.mozilla.org': 'mdn',
        'docs.python.org': 'python_docs',
        'nodejs.org': 'node_docs',
        'en.wikipedia.org': 'wikipedia',
        'github.com': 'github_html',
        'stackoverflow.com': 'stackoverflow',
        'man7.org': 'manpage',
        'linux.die.net': 'manpage',
        'docs.openclaw.ai': 'generic'
      };

      return siteMap[hostname] || 'generic';
    } catch (e) {
      return 'generic';
    }
  }

  // ============================================================================
  // 2. BOILERPLATE REMOVAL
  // ============================================================================

  removeBoilerplate(element) {
    // Elements that should always be removed
    const selectors = [
      // Navigation
      'nav', 'header', 'footer',
      '[role="navigation"]', '[role="banner"]', '[role="contentinfo"]',
      '.navbar', '.nav', '.menu', '.breadcrumb', '.breadcrumbs',
      // Sidebars
      'aside', '.sidebar', '.side-bar', '[role="complementary"]',
      // Ads & promos
      '.ad', '.advertisement', '.ads', '.advert',
      '[class*="advert"]', '[id*="ad"]',
      // UI elements
      '.cookie-banner', '.cookie-consent', '.gdpr',
      '.newsletter-signup', '.subscribe',
      '.social-share', '.share-buttons',
      '.comment-form', '#comments', '.discussion',
      // Metadata areas
      '.meta', '.metadata', '.byline',
      '.author-info', '.post-meta',
      '.published-date', '.modified-date',
      // Related content (often duplicate)
      '.related-articles', '.read-more', '.see-also',
      '.similar-pages', '.recommended', '.popular-posts',
      // Scripts, styles, media
      'script', 'style', 'noscript',
      'iframe', 'object', 'embed', 'video', 'audio',
      // Hidden
      '[hidden]',
      '[style*="display: none"]',
      '[style*="visibility: hidden"]',
      '[aria-hidden="true"]'
    ];

    selectors.forEach(selector => {
      try {
        element.querySelectorAll(selector).forEach(el => el.remove());
      } catch (e) {
        // ignore invalid selectors
      }
    });

    return element;
  }

  // ============================================================================
  // 3. TITLE EXTRACTION (Priority Order)
  // ============================================================================

  extractTitle(doc, url) {
    const hostname = new URL(url).hostname;

    // 1. <title> tag
    let title = doc.querySelector('title')?.textContent.trim() || '';

    // 2. <h1> if exactly one
    if (!title) {
      const h1s = doc.querySelectorAll('h1');
      if (h1s.length === 1) {
        title = h1s[0].textContent.trim();
      }
    }

    // 3. OpenGraph meta
    if (!title) {
      const og = doc.querySelector('meta[property="og:title"]');
      if (og) title = og.getAttribute('content')?.trim() || '';
    }

    // 4. Twitter meta
    if (!title) {
      const tw = doc.querySelector('meta[name="twitter:title"]');
      if (tw) title = tw.getAttribute('content')?.trim() || '';
    }

    // 5. First <h2>
    if (!title) {
      const h2 = doc.querySelector('h2');
      if (h2) title = h2.textContent.trim();
    }

    // 6. First sentence of content (fallback)
    if (!title) {
      const bodyText = doc.body?.textContent.trim() || '';
      // Special case for raw GitHub markdown: use first line as title (before newline)
      if (hostname.includes('raw.githubusercontent.com')) {
        // Take first non-empty line; if it starts with '#', strip only the leading '#'
        const lines = bodyText.split('\n').map(l => l.trim()).filter(l => l.length > 0);
        const firstLine = lines[0] || '';
        // Only strip leading '#', preserve rest (e.g., "Node.js")
        title = firstLine.replace(/^#+\s*/, '').trim();
      } else {
        const firstSentence = bodyText.split(/[.!?]/)[0];
        title = firstSentence.substring(0, 150);
      }
    }

    // Clean title: remove site suffixes
    title = this.cleanTitle(title, hostname);

    // Length limit
    if (title.length > 150) {
      title = title.substring(0, 147) + '...';
    }

    return title.trim();
  }

  cleanTitle(title, hostname) {
    if (!title) return '';

    // Site-specific suffix patterns
    const suffixPatterns = [
      new RegExp(` - ${hostname}$`, 'i'),
      new RegExp(` \\| ${hostname}$`, 'i'),
      new RegExp(` — ${hostname}$`, 'i'),
      new RegExp(` :: ${hostname}$`, 'i'),
      / - Documentation$/i,
      / - MDN$/i,
      / - Wikipedia$/i,
      / · GitHub$/i,
      / \| Docs$/i
    ];

    for (const pattern of suffixPatterns) {
      title = title.replace(pattern, '');
    }

    return title.trim();
  }

  // ============================================================================
  // 4. CONTENT EXTRACTION BY TYPE
  // ============================================================================

  async extractContent(doc, type, url) {
    switch (type) {
      case 'mdn':
        return this.extractMDN(doc);
      case 'python_docs':
        return this.extractPythonDocs(doc);
      case 'wikipedia':
        return this.extractWikipedia(doc);
      case 'github_html':
        return this.extractGitHubHTML(doc);
      case 'github_markdown':
        return this.extractGitHubMarkdown(doc, url);
      case 'stackprinter':
        return this.extractStackPrinter(doc);
      case 'manpage':
        return this.extractManPage(doc);
      case 'generic':
      default:
        return this.extractGeneric(doc);
    }
  }

  extractMDN(doc) {
    const selectors = [
      'article.main-page-content',
      '#content article',
      'article'
    ];

    const el = this.selectFirst(doc, selectors);
    if (!el) return null;

    // MDN-specific cleanup
    el.querySelectorAll('aside.interactive, .document-toc').forEach(e => e.remove());

    return this.elementToText(el);
  }

  extractPythonDocs(doc) {
    const selectors = [
      '.body',
      'div.document',
      'div.bodywrapper > div.body',
      '[role="main"]'
    ];
    const el = this.selectFirst(doc, selectors);
    return el ? this.elementToText(el) : null;
  }

  extractWikipedia(doc) {
    const selectors = [
      '#mw-content-text',
      '.mw-parser-output'
    ];
    const el = this.selectFirst(doc, selectors);
    if (!el) return null;

    // Remove infobox, navbox, See also
    el.querySelectorAll('.infobox, .navbox, #See_also').forEach(e => {
      const section = e.closest('div, section');
      if (section) section.remove();
      else e.remove();
    });

    return this.elementToText(el);
  }

  extractGitHubHTML(doc) {
    const selectors = [
      '.markdown-body',
      '.repository-content .Box'
    ];
    const el = this.selectFirst(doc, selectors);
    return el ? this.elementToText(el) : null;
  }

  extractGitHubMarkdown(doc, url) {
    // Raw markdown from raw.githubusercontent.com: keep as plain text to preserve code fences
    const markdown = doc.body?.textContent.trim() || '';
    return markdown || null;
  }

  extractStackPrinter(doc) {
    // StackPrinter pages: entire body is Q&A text
    const body = doc.body?.textContent.trim() || '';
    // Could parse into separate docs, but for now return whole body
    return body;
  }

  extractManPage(doc) {
    // Find <pre> with man page content
    const pre = doc.querySelector('pre.manpage, pre.man-text, pre');
    if (!pre) return null;

    let text = pre.textContent;

    // Strip headers/footers
    text = text.replace(/^Manual page.*$/gm, '');
    text = text.replace(/^Linux man-pages.*$/gm, '');
    text = text.replace(/^\s*Page \d+.*$/gm, '');

    // Extract title from NAME section
    const nameMatch = text.match(/NAME\s+(.+?)\s+-\s+(.+)/s);
    if (nameMatch) {
      // Title will be set separately; content includes full man page
    }

    return text.trim();
  }

  extractGeneric(doc) {
    const selectors = [
      'article',
      'main',
      '[role="main"]',
      '.content',
      '.main-content',
      '#content',
      '.documentation',
      'section',
      '.body',
      '.post-content',
      'div.content-wrapper',
      'div.container > div.row'
    ];

    const el = this.selectFirst(doc, selectors);
    if (el && el.textContent.length > 500) {
      return this.elementToText(el);
    }

    // Fallback: text density scoring
    return this.extractByTextDensity(doc);
  }

  selectFirst(doc, selectors) {
    for (const selector of selectors) {
      const el = doc.querySelector(selector);
      if (el && el.textContent.trim().length > 500) {
        return el;
      }
    }
    return null;
  }

  extractByTextDensity(doc) {
    const candidates = doc.querySelectorAll('div, article, section');
    let bestElement = null;
    let bestScore = -Infinity;

    for (const element of candidates) {
      const score = this.scoreElement(element);
      if (score > bestScore) {
        bestScore = score;
        bestElement = element;
      }
    }

    if (bestElement && bestScore > 0.5) {
      return this.elementToText(bestElement);
    }

    return null;
  }

  scoreElement(element) {
    const text = element.textContent.trim();
    const textLength = text.length;

    // Count child elements (excluding script/style)
    const tags = element.querySelectorAll('*:not(script):not(style):not(svg)');
    const tagCount = tags.length;

    // Link density
    const links = element.querySelectorAll('a');
    const linkCount = links.length;
    const linkDensity = linkCount / (textLength / 100 + 1);

    // Score: more text, fewer tags, lower link density
    return textLength / (tagCount + linkDensity * 20 + 1);
  }

  extractBodyFallback(doc) {
    const body = doc.body?.cloneNode(true) || doc.documentElement.cloneNode(true);

    // Remove obvious boilerplate
    const removals = ['nav', 'header', 'footer', 'aside', '.sidebar', 'script', 'style', '.ad'];
    removals.forEach(sel => {
      try {
        body.querySelectorAll(sel).forEach(el => el.remove());
      } catch (e) {}
    });

    return body.textContent.trim().replace(/\s+/g, ' ');
  }

  // ============================================================================
  // 5. TEXT NORMALIZATION & CODE PRESERVATION
  // ============================================================================

  normalizeContent(content) {
    if (!content) return '';

    // We need to preserve code blocks. Assuming content may already have
    // ``` markers from elementToText, we only collapse whitespace outside code.
    // Split by code blocks, normalize text parts, reassemble.

    const parts = content.split(/(```[\s\S]*?```)/g);

    return parts.map(part => {
      if (part.startsWith('```') && part.endsWith('```')) {
        return part; // Leave code blocks untouched
      }
      // Normalize whitespace in text
      return part
        .replace(/\s+/g, ' ')           // Collapse whitespace
        .replace(/\n\s*\n/g, '\n')      // Preserve paragraph breaks
        .replace(/[\u200B-\u200D\uFEFF]/g, ''); // Remove zero-width spaces
    }).join('').trim();
  }

  elementToText(element) {
    let content = '';

    function traverse(node) {
      if (node.nodeType === 3) {
        // Text node
        content += node.textContent;
      } else if (node.nodeType === 1) {
        // Element node
        const tag = node.tagName.toLowerCase();

        if (tag === 'pre') {
          // Code block
          const code = node.textContent;
          content += '\n```\n' + code.trim() + '\n```\n';
        } else if (tag === 'code') {
          // Inline code (if not inside pre)
          const parent = node.parentElement?.tagName.toLowerCase();
          if (parent !== 'pre') {
            content += '`' + node.textContent.trim() + '`';
          }
        } else if (tag === 'br') {
          content += '\n';
        } else {
          // Recurse
          node.childNodes.forEach(traverse);
        }
      }
    }

    traverse(element);
    return content.trim();
  }

  // ============================================================================
  // 6. EXCERPT GENERATION
  // ============================================================================

  generateExcerpt(content, maxLength = 200) {
    if (!content) return '';

    // Remove code blocks for excerpt
    const textOnly = content.replace(/```[\s\S]*?```/g, '');

    if (textOnly.length <= maxLength) {
      return textOnly;
    }

    // Truncate to maxLength
    let truncated = textOnly.substring(0, maxLength);

    // Find last sentence boundary
    const lastPeriod = truncated.lastIndexOf('. ');
    const lastQuestion = truncated.lastIndexOf('? ');
    const lastExclamation = truncated.lastIndexOf('! ');

    const cutoff = Math.max(lastPeriod, lastQuestion, lastExclamation);

    if (cutoff > maxLength * 0.5) {
      return truncated.substring(0, cutoff + 1) + '...';
    }

    // Otherwise cut at word boundary
    const lastSpace = truncated.lastIndexOf(' ');
    if (lastSpace > maxLength * 0.7) {
      return truncated.substring(0, lastSpace) + '...';
    }

    return truncated + '...';
  }

  // ============================================================================
  // 7. QUALITY VALIDATION
  // ============================================================================

  validateQuality(content, title, url) {
    const issues = [];
    const contentLower = (content + ' ' + title).toLowerCase();

    // Length check
    if (content.length < this.minContentLength) {
      issues.push({
        level: 'warn',
        code: 'content_too_short',
        length: content.length,
        message: `Content too short (${content.length} < ${this.minContentLength})`
      });
    }

    // Error page detection
    const ERROR_PATTERNS = [
      /page not found/i,
      /404 not found/i,
      /error 404/i,
      /content not available/i,
      /access denied/i,
      /login required/i,
      /sign in to/i,
      /this page does not exist/i,
      /the page you requested was not found/i,
      /we couldn't find that page/i
    ];

    if (ERROR_PATTERNS.some(pattern => pattern.test(contentLower))) {
      issues.push({
        level: 'error',
        code: 'error_page',
        message: 'Detected error page patterns'
      });
    }

    // Stub detection
    const STUB_PATTERNS = [
      /this article is a stub/i,
      /this section needs expansion/i,
      /help improve this article/i,
      /placeholder page/i,
      /to be written/i,
      /coming soon/i,
      /under construction/i
    ];

    if (STUB_PATTERNS.some(pattern => pattern.test(contentLower))) {
      issues.push({
        level: 'warn',
        code: 'stub_content',
        message: 'Detected stub/placeholder content'
      });
    }

    // Link density
    const linkCount = (content.match(/\[/g) || []).length; // approximate markdown links? Actually we should count <a> but content is plain text now
    // Better: compute from original element before conversion
    // For now, skip link density (needs original element)

    // Determine overall quality
    let quality = 'high';
    if (issues.some(i => i.level === 'error')) {
      quality = 'low';
    } else if (issues.some(i => i.level === 'warn')) {
      quality = 'medium';
    }

    return {
      quality,
      issues
    };
  }
}

module.exports = ContentExtractor;
```

### src/crawler.js

```javascript
/**
 * Curated Crawler - Enhanced with Orchestration (Phase 3.4)
 *
 * Domain-restricted web crawler with politeness, robots.txt, state persistence,
 * checkpoint/resume, signal handling, health monitoring, and graceful shutdown.
 *
 * Architecture:
 *   State machine: IDLE → RUNNING → STOPPING → STOPPED
 *   Persistence: saves queue, seen set, stats every N docs + time interval
 *   Health: windowed error rate, recent success tracking
 */

// Use global fetch (Node 18+) directly; tests may mock it.
const fs = require('fs');
const path = require('path');
const RobotsParser = require('robots-parser');
const ContentExtractor = require('./content-extractor');
const urlNormalizer = require('./url-normalizer');
const RateLimiter = require('./rate-limiter');

class CuratedCrawler {
  constructor(config, indexer) {
    this.config = config;
    this.indexer = indexer;
    this.log = this.createLogger();
    this.extractor = new ContentExtractor(config);
    this.rateLimiter = new RateLimiter(config, this); // 'this' provides getRobotsParser

    // State file path
    this.statePath = path.resolve(__dirname, '..', 'data', 'crawl-state.json');
    this.stateDir = path.dirname(this.statePath);
    if (!fs.existsSync(this.stateDir)) {
      fs.mkdirSync(this.stateDir, { recursive: true });
    }

    // Load or initialize state
    this.state = this.loadState();

    // Queue and seen derived from state
    this.queue = this.state.queue ? [...this.state.queue] : [];
    this.seen = new Set(this.state.seen ? Object.keys(this.state.seen) : []);

    // Stats (merge persisted stats with runtime)
    this.stats = { ...this.state.stats, recentErrors: [], recentRequests: 0, recentErrorCount: 0 };

    this.robotsCache = new Map();
    this.running = false;
    this.startTime = null;
    this.lastCheckpoint = Date.now();

    // Shutdown handling
    this.shutdownRequested = false;
    this.shutdownReason = null;
    this.setupSignalHandlers();

    // Checkpoint configuration
    this.checkpointInterval = 5 * 60 * 1000; // 5 minutes
    this.autoSaveAfter = this.config.index?.auto_save_after || 100;
  }

  createLogger() {
    const levels = { debug: 0, info: 1, warn: 2, error: 3 };
    const level = levels[this.config.logging?.level || 'info'] || 1;

    return (msg, lvl = 'info', meta = {}) => {
      if (levels[lvl] >= level) {
        const timestamp = new Date().toISOString();
        const metaStr = Object.keys(meta).length ? ` ${JSON.stringify(meta)}` : '';
        console.log(`[${timestamp}] [${lvl.toUpperCase()}] ${msg}${metaStr}`);
      }
    };
  }

  // ============================================================================
  // STATE PERSISTENCE
  // ============================================================================

  loadState() {
    if (!fs.existsSync(this.statePath)) {
      this.log('No saved state found, starting fresh', 'info');
      return this.createFreshState();
    }

    try {
      const raw = fs.readFileSync(this.statePath, 'utf8');
      const state = JSON.parse(raw);
      this.log(`Resuming from state: ${state.stats?.documentsIndexed || 0} docs indexed, ${state.queue?.length || 0} queued`, 'info');
      return state;
    } catch (e) {
      this.log(`Corrupted state file, starting fresh: ${e.message}`, 'warn');
      fs.renameSync(this.statePath, this.statePath + '.corrupt');
      return this.createFreshState();
    }
  }

  createFreshState() {
    return {
      version: 1,
      createdAt: Date.now(),
      updatedAt: Date.now(),
      queue: [],
      seen: {},
      failed: {},
      robotsCache: {},
      stats: {
        started: Date.now(),
        documentsIndexed: 0,
        requestsMade: 0,
        urlsExtracted: 0,
        errors: 0,
        robotsBlocked: 0,
        rejectedDocuments: 0,
        maxDepthReached: 0,
        domainBreakdown: {}
      },
      lastCheckpoint: Date.now()
    };
  }

  saveState() {
    try {
      // Truncate queue and seen to prevent unbounded growth
      const truncatedQueue = this.queue.slice(0, 10000);
      const seenEntries = Array.from(this.seen).map(url => ({ url, seenAt: Date.now() }));
      const truncatedSeen = seenEntries.slice(0, 50000);

      const state = {
        ...this.state,
        queue: truncatedQueue.map(item => ({ url: item.url, depth: item.depth })),
        seen: Object.fromEntries(truncatedSeen.map(entry => [entry.url, entry.seenAt])),
        failed: this.state.failed, // keep as-is (could truncate)
        robotsCache: this.robotsCache, // Could truncate to recent 100
        stats: this.stats,
        updatedAt: Date.now(),
        lastCheckpoint: Date.now()
      };

      const tempPath = this.statePath + '.tmp';
      fs.writeFileSync(tempPath, JSON.stringify(state, null, 2));
      fs.renameSync(tempPath, this.statePath);

      this.lastCheckpoint = Date.now();
      this.log(`Checkpoint saved: queue=${this.queue.length}, seen=${this.seen.size}, indexed=${this.stats.documentsIndexed}`, 'debug');
    } catch (e) {
      this.log(`Failed to save checkpoint: ${e.message}`, 'error');
    }
  }

  // ============================================================================
  // SIGNAL HANDLING
  // ============================================================================

  setupSignalHandlers() {
    process.on('SIGINT', this.handleSignal.bind(this, 'SIGINT'));
    process.on('SIGTERM', this.handleSignal.bind(this, 'SIGTERM'));
  }

  handleSignal(signal) {
    if (this.shutdownRequested) {
      this.log('Force exit (second signal)', 'warn');
      process.exit(1);
    }

    this.shutdownRequested = true;
    this.shutdownReason = signal;
    this.log(`Received ${signal}, initiating graceful shutdown...`, 'info');
    this.stop();
  }

  // ============================================================================
  // HEALTH MONITORING
  // ============================================================================

  updateHealthMetrics(success = false) {
    const now = Date.now();
    this.stats.recentRequests++;

    if (success) {
      this.stats.lastSuccessTime = now;
      this.stats.recentErrorCount = 0;
      this.stats.recentErrors = [];
    } else {
      this.stats.recentErrorCount++;
      this.stats.recentErrors.push({ time: now });
    }

    // Keep only last 100 requests
    if (this.stats.recentRequests > 100) {
      this.stats.recentRequests = 100;
      this.stats.recentErrorCount = Math.min(this.stats.recentErrorCount, 100);
    }
  }

  isHealthy() {
    const recentFailRate = this.stats.recentRequests > 0
      ? this.stats.recentErrorCount / this.stats.recentRequests
      : 0;

    const fiveMinAgo = Date.now() - 5 * 60 * 1000;
    const hasRecentSuccess = this.stats.lastSuccessTime && this.stats.lastSuccessTime > fiveMinAgo;

    // Stop conditions
    if (recentFailRate > 0.7 && !hasRecentSuccess) {
      return { healthy: false, reason: `High failure rate (${(recentFailRate*100).toFixed(1)}%) with no recent success` };
    }

    if (this.stats.recentErrors.length > 20 && this.stats.recentErrorCount > 10) {
      const errorTypes = new Set(this.stats.recentErrors.map(e => e.type)).size;
      if (errorTypes === 1) {
        return { healthy: false, reason: 'Repeated identical errors' };
      }
    }

    return { healthy: true };
  }

  /**
   * Check if a URL's domain is allowed by the whitelist
   * @param {string} urlStr - URL to check
   * @returns {boolean}
   */
  isAllowedDomain(urlStr) {
    try {
      const { hostname } = new URL(urlStr);
      // Strip leading www.
      const cleanHost = hostname.replace(/^www\./i, '');
      // Check against whitelist: exact match or subdomain match
      return this.config.domains.some(allowed => {
        return cleanHost === allowed || cleanHost.endsWith('.' + allowed);
      });
    } catch {
      return false;
    }
  }

  // ============================================================================
  // CHECKPOINT & AUTO-SAVE
  // ============================================================================

  maybeCheckpoint(force = false) {
    const now = Date.now();
    const timeSinceLast = now - this.lastCheckpoint;

    if (force || (this.stats.documentsIndexed % this.autoSaveAfter === 0) || timeSinceLast > this.checkpointInterval) {
      this.saveState();
      this.indexer.save(); // Persist index to disk
    }
  }

  // ============================================================================
  // COMPLETION DETECTION
  // ============================================================================

  isCompletion() {
    if (this.queue.length === 0) {
      return { complete: true, reason: 'Queue exhausted', success: true };
    }

    if (this.stats.documentsIndexed >= this.config.crawl.max_documents) {
      return { complete: true, reason: `Reached max_documents (${this.config.crawl.max_documents})`, success: true };
    }

    return { complete: false };
  }

  // ============================================================================
  // ROBOTS PARSER (CACHED) - with 24h TTL
  // ============================================================================

  async getRobotsParser(domain) {
    const now = Date.now();
    const cached = this.robotsCache.get(domain);
    if (cached) {
      const age = now - cached.fetchedAt;
      const ttl = 24 * 60 * 60 * 1000; // 24 hours
      if (age < ttl) {
        return cached.parser;
      } else {
        this.robotsCache.delete(domain); // expired
      }
    }

    const robotsUrl = `https://${domain}/robots.txt`;
    try {
      const resp = await fetch(robotsUrl, { timeout: 10000 });
      let parser;
      if (resp.ok) {
        const body = await resp.text();
        parser = RobotsParser(robotsUrl, body);
      } else {
        parser = RobotsParser(robotsUrl, '');
      }
      this.robotsCache.set(domain, { parser, fetchedAt: Date.now() });
      return parser;
    } catch (e) {
      this.log(`Failed to fetch robots.txt for ${domain}: ${e.message}`, 'warn');
      const parser = RobotsParser(robotsUrl, '');
      this.robotsCache.set(domain, { parser, fetchedAt: Date.now() });
      return parser;
    }
  }

  /**
   * Get crawl delay for a host from robots.txt (seconds)
   * Returns null if not specified
   * @param {string} hostname
   * @returns {Promise<number|null>}
   */
  async getCrawlDelay(hostname) {
    const parser = await this.getRobotsParser(hostname);
    return parser.getCrawlDelay(this.config.crawl.user_agent);
  }

  // ============================================================================
  // QUEUE MANAGEMENT
  // ============================================================================

  enqueue(rawUrl, depth = 0) {
    // Normalize URL first
    const normalized = urlNormalizer.normalizeUrl(rawUrl);
    if (!normalized) {
      return false;
    }

    // Check if already seen
    if (this.seen.has(normalized)) {
      return false;
    }

    // SSRF prevention: block private IP ranges
    try {
      const parsed = new URL(normalized);
      if (urlNormalizer.isBlockedHost(parsed.hostname)) {
        this.log(`Blocked private IP/host: ${parsed.hostname} (SSRF prevention)`, 'warn');
        return false;
      }
    } catch (e) {
      return false;
    }

    // Domain whitelist check
    if (!urlNormalizer.isWhitelisted(normalized, this.config.domains)) {
      this.stats.skipped_domain = (this.stats.skipped_domain || 0) + 1;
      return false;
    }

    // Depth check
    if (depth > this.config.crawl.depth) {
      return false;
    }

    this.seen.add(normalized);
    this.queue.push({ url: normalized, depth });
    this.stats.queued = (this.stats.queued || 0) + 1;
    return true;
  }

  // ============================================================================
  // FETCH WITH RETRY (Politeness - Phase 3.3)
  // ============================================================================

  async fetchWithRetry(url, options = {}, maxRetries = 3) {
    let attempt = 0;
    const isRetryable = (error, response) => {
      if (response && response.status >= 500) return true;
      if (error && ['ETIMEDOUT', 'ECONNRESET', 'ECONNREFUSED', 'ENETUNREACH', 'EHOSTUNREACH', 'EAI_AGAIN'].includes(error.code)) {
        return true;
      }
      return false;
    };

    while (attempt <= maxRetries) {
      try {
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), (this.config.crawl.timeout || 30) * 1000);

        const resp = await fetch(url, {
          ...options,
          signal: controller.signal,
          headers: {
            'User-Agent': this.config.crawl.user_agent,
            ...options.headers
          }
        });
        clearTimeout(timeoutId);

        if (resp.status === 429) {
          const retryAfterHeader = resp.headers.get('Retry-After');
          let delay = 0;
          if (retryAfterHeader) {
            const seconds = parseInt(retryAfterHeader, 10);
            if (!isNaN(seconds)) {
              delay = seconds * 1000;
            } else {
              const date = new Date(retryAfterHeader);
              if (!isNaN(date.getTime())) {
                delay = date.getTime() - Date.now();
              }
            }
          }
          if (delay <= 0) delay = Math.pow(2, attempt) * 1000;

          if (attempt === maxRetries) {
            throw new Error(`Max retries (429) for ${url}`);
          }

          this.log(`429 Too Many Requests for ${url}, retry ${attempt + 1}/${maxRetries} after ${delay}ms`, 'warn');
          await new Promise(resolve => setTimeout(resolve, delay));
          attempt++;
          continue;
        }

        // Treat any other non-OK status as error
        if (!resp.ok) {
          const error = new Error(`HTTP error ${resp.status}`);
          error.status = resp.status;
          throw error;
        }

        return resp;
      } catch (error) {
        if (attempt === maxRetries || !isRetryable(error, null)) {
          throw error;
        }
        const delay = Math.pow(2, attempt) * 1000;
        this.log(`Fetch error ${url}: ${error.message}, retry ${attempt + 1}/${maxRetries} after ${delay}ms`, 'warn');
        await new Promise(resolve => setTimeout(resolve, delay));
        attempt++;
      }
    }
  }

  // ============================================================================
  // FETCH & PARSE
  // ============================================================================

  async fetchUrl(url, depth) {
    try {
      const resp = await this.fetchWithRetry(url);

      if (!resp.ok) {
        this.log(`HTTP ${resp.status} ${url}`, 'warn');
        return null;
      }

      const contentType = resp.headers.get('content-type') || '';
      if (!contentType.includes('text/html')) {
        this.log(`Skipping non-HTML: ${contentType} ${url}`, 'debug');
        return null;
      }

      const html = await resp.text();
      this.stats.requestsMade = (this.stats.requestsMade || 0) + 1;

      return this.parseHtml(url, html, depth);
    } catch (e) {
      this.stats.errors = (this.stats.errors || 0) + 1;
      this.log(`Fetch failed ${url}: ${e.message}`, 'warn');
      return null;
    }
  }

  /**
   * Parse HTML, extract title, content, excerpt, and links
   * Uses ContentExtractor for high-quality extraction
   */
  async parseHtml(url, html, depth) {
    try {
      // Use ContentExtractor for title and content
      const extracted = await this.extractor.extract(html, url);
      const hostname = new URL(url).hostname;

      // Extract links separately (still needed for crawl)
      const links = [];
      const { JSDOM } = require('jsdom');
      const dom = new JSDOM(html, { url });
      const doc = dom.window.document;
      const anchors = doc.querySelectorAll('a[href]');
      for (const a of anchors) {
        try {
          const href = a.getAttribute('href');
          if (!href || href.startsWith('#') || href.startsWith('javascript:') || href.startsWith('mailto:')) continue;
          const absolute = new URL(href, url).href;
          links.push(absolute);
        } catch (e) {
          // ignore malformed
        }
      }

      return {
        url,
        title: extracted.title,
        content: extracted.content,
        excerpt: extracted.excerpt,
        quality: extracted.quality,
        issues: extracted.issues,
        type: extracted.type,
        domain: hostname,
        depth,
        links
      };
    } catch (e) {
      this.log(`Parse failed ${url}: ${e.message}`, 'error');
      return null;
    }
  }

  // ============================================================================
  // INDEXING
  // ============================================================================

  async indexDocument(doc) {
    try {
      this.indexer.addDocument(doc);
      this.stats.documentsIndexed = (this.stats.documentsIndexed || 0) + 1;
      this.stats.urlsExtracted = (this.stats.urlsExtracted || 0) + (doc.links?.length || 0);
      this.stats.domainBreakdown = this.stats.domainBreakdown || {};
      this.stats.domainBreakdown[doc.domain] = (this.stats.domainBreakdown[doc.domain] || 0) + 1;

      const maxDepth = this.stats.maxDepthReached || 0;
      if (doc.depth > maxDepth) {
        this.stats.maxDepthReached = doc.depth;
      }

      this.log(`Indexed: ${doc.title || doc.url} (${doc.domain})`, 'info');

      // Auto-save checkpoint
      this.maybeCheckpoint();
    } catch (e) {
      this.stats.errors = (this.stats.errors || 0) + 1;
      this.log(`Index failed ${doc.url}: ${e.message}`, 'error');
    }
  }

  // ============================================================================
  // MAIN CRAWL LOOP
  // ============================================================================

  async crawl() {
    this.running = true;
    this.startTime = Date.now();
    this.log(`Crawler started: ${this.queue.length} URLs queued, ${this.seen.size} seen`, 'info');

    while (this.running && this.queue.length > 0) {
      const { url, depth } = this.queue.shift();

      // Check completion conditions
      if (this.stats.documentsIndexed >= this.config.crawl.max_documents) {
        this.log(`Reached max_documents (${this.config.crawl.max_documents})`, 'info');
        break;
      }

      // Determine hostname for rate limiting
      let hostname = null;
      try {
        const parsedUrl = new URL(url);
        hostname = parsedUrl.hostname;
      } catch (e) {
        this.log(`Invalid URL, skipping: ${url}`, 'warn');
        this.updateHealthMetrics(false);
        continue;
      }

      // Politeness: per-host rate limiting
      await this.rateLimiter.waitForSlot(hostname);

      // Robots.txt check
      try {
        const robots = await this.getRobotsParser(hostname);
        if (this.config.crawl.respect_robots && !robots.isAllowed(url, this.config.crawl.user_agent)) {
          this.stats.robotsBlocked = (this.stats.robotsBlocked || 0) + 1;
          this.log(`Robots denied: ${url}`, 'debug');
          this.updateHealthMetrics(false);
          continue;
        }
      } catch (e) {
        this.log(`Robots check failed for ${hostname}: ${e.message}`, 'warn');
        // Continue anyway (permissive)
      }

      // Fetch and process
      const result = await this.fetchUrl(url, depth);
      if (result) {
        await this.indexDocument(result);

        // Enqueue links if within depth
        if (depth < this.config.crawl.depth) {
          for (const link of result.links) {
            this.enqueue(link, depth + 1);
          }
        }
        this.updateHealthMetrics(true);
      } else {
        this.updateHealthMetrics(false);
      }

      // Periodic checkpoint (time-based)
      this.maybeCheckpoint();

      // Health check
      const health = this.isHealthy();
      if (!health.healthy) {
        this.log(`Stopping due to health: ${health.reason}`, 'error');
        break;
      }
    }

    await this.finalize();
  }

  async finalize() {
    this.running = false;
    const completion = this.isCompletion();
    const duration = Date.now() - this.startTime;

    // Save index and state before exit
    this.indexer.save();
    this.saveState(); // Final checkpoint

    this.log(`Crawler ${completion.success ? 'completed' : 'stopped'}: ${completion.reason}`, 'info');
    this.log(`Duration: ${(duration/1000).toFixed(1)}s, Indexed: ${this.stats.documentsIndexed}, Fetched: ${this.stats.requestsMade}, Errors: ${this.stats.errors}`, 'info');

    // Simple stats printed
    console.log(`
=== Crawl Statistics ===
Documents indexed: ${this.stats.documentsIndexed}
Requests made: ${this.stats.requestsMade}
URLs extracted: ${this.stats.urlsExtracted}
Errors: ${this.stats.errors}
Robots blocked: ${this.stats.robotsBlocked || 0}
Skipped (domain): ${this.stats.skipped_domain || 0}
Max depth reached: ${this.stats.maxDepthReached || 0}
Domain breakdown:
${Object.entries(this.stats.domainBreakdown || {}).map(([d, c]) => `  ${d}: ${c}`).join('\n')}
========================
    `);

    // Exit cleanly
    process.exit(0);
  }

  // ============================================================================
  // PUBLIC API
  // ============================================================================

  stop() {
    if (this.running) {
      this.log('Stopping crawl...', 'info');
      this.saveState(); // Save before exit
    }
  }

  async start() {
    // If starting fresh, initialize seeds
    if (this.queue.length === 0) {
      this.log('Initializing crawl seeds', 'info');
      for (const seed of this.config.seeds) {
        this.enqueue(seed, 0);
      }
    }

    await this.crawl();
  }
}

module.exports = CuratedCrawler;
```

### src/indexer.js

```javascript
/**
 * Indexer Module
 *
 * Manages full-text search index using MiniSearch (pure JS, no native deps).
 * Core library for the Curated Search skill.
 *
 * Features:
 * - BM25 ranked full-text search
 * - Domain-filtered queries
 * - JSON persistence
 * - URL validation and normalization
 * - Document excerpt generation
 */

const MiniSearch = require('minisearch');
const path = require('path');
const fs = require('fs');

class Indexer {
  /**
   * Create a new Indexer instance
   * @param {Object} config - Configuration object
   * @param {string} config.path - Path to index files (without extension)
   */
  constructor(config) {
    if (!config || !config.path) {
      throw new Error('Indexer requires config.path');
    }
    
    this.config = config;
    this.indexPath = path.resolve(config.path + '.json');
    this.docsPath = path.resolve(config.path + '-docs.json');
    this.index = null;
    this.documents = new Map(); // url -> full document
    this.pendingSaves = 0;
    
    // Ensure data directory exists
    const dbDir = path.dirname(this.indexPath);
    if (!fs.existsSync(dbDir)) {
      fs.mkdirSync(dbDir, { recursive: true });
    }
  }

  /**
   * Initialize or load existing index from disk
   * @returns {boolean} True if loaded existing index, false if created new
   */
  open() {
    // Try to load existing index
    if (fs.existsSync(this.indexPath) && fs.existsSync(this.docsPath)) {
      try {
        const indexData = fs.readFileSync(this.indexPath, 'utf8');
        const indexObj = JSON.parse(indexData);
        
        // Load with same options used to create
        this.index = MiniSearch.loadJSON(indexData, {
          fields: ['title', 'content', 'domain'],
          storeFields: ['url', 'title', 'domain', 'excerpt', 'crawled_at', 'depth'],
          idField: 'url'
        });
        
        const docsData = fs.readFileSync(this.docsPath, 'utf8');
        const docsArray = JSON.parse(docsData);
        
        this.documents.clear();
        for (const doc of docsArray) {
          if (this._validateDocument(doc)) {
            this.documents.set(doc.url, doc);
          }
        }
        
        console.error(`[Indexer] Loaded ${this.documents.size} documents from ${this.indexPath}`);
        return true;
      } catch (e) {
        console.error(`[Indexer] Failed to load index: ${e.message}`);
        console.error('[Indexer] Starting with fresh index');
        this._createNewIndex();
        return false;
      }
    } else {
      this._createNewIndex();
      return false;
    }
  }

  /**
   * Create a fresh empty index
   * @private
   */
  _createNewIndex() {
    this.index = new MiniSearch({
      fields: ['title', 'content', 'domain'],
      storeFields: ['url', 'title', 'domain', 'excerpt', 'crawled_at', 'depth'],
      idField: 'url'
    });
    this.documents = new Map();
  }

  /**
   * Validate a document object
   * @private
   * @param {Object} doc - Document to validate
   * @returns {boolean} True if valid
   */
  _validateDocument(doc) {
    if (!doc || typeof doc !== 'object') return false;
    if (!doc.url || typeof doc.url !== 'string') return false;
    if (!doc.title || typeof doc.title !== 'string') return false;
    return true;
  }

  /**
   * Normalize and validate a URL
   * @private
   * @param {string} url - URL to normalize
   * @returns {string|null} Normalized URL or null if invalid
   */
  _normalizeUrl(url) {
    try {
      // Parse and reconstruct to normalize
      const parsed = new URL(url);
      
      // Remove fragment (hash)
      parsed.hash = '';
      
      // Normalize trailing slash
      let pathname = parsed.pathname;
      if (pathname.length > 1 && pathname.endsWith('/')) {
        parsed.pathname = pathname.slice(0, -1);
      }
      
      // Remove default ports
      if (parsed.port === '80' && parsed.protocol === 'http:') parsed.port = '';
      if (parsed.port === '443' && parsed.protocol === 'https:') parsed.port = '';
      
      return parsed.toString();
    } catch (e) {
      return null;
    }
  }

  /**
   * Generate excerpt from content
   * @private
   * @param {string} content - Full content
   * @param {number} maxLength - Maximum excerpt length (default 200)
   * @returns {string} Truncated excerpt
   */
  _createExcerpt(content, maxLength = 200) {
    if (!content || typeof content !== 'string') return '';
    if (content.length <= maxLength) return content;
    return content.substring(0, maxLength).trim() + '...';
  }

  /**
   * Add or update a single document
   * @param {Object} doc - Document to add
   * @param {string} doc.url - Document URL (required)
   * @param {string} doc.title - Document title (required)
   * @param {string} doc.content - Full text content
   * @param {string} doc.domain - Domain name
   * @param {number} doc.depth - Crawl depth
   * @returns {Object} The indexed document
   */
  addDocument(doc) {
    if (!doc || typeof doc !== 'object') {
      throw new Error('addDocument requires a document object');
    }
    
    // Validate and normalize URL
    const normalizedUrl = this._normalizeUrl(doc.url);
    if (!normalizedUrl) {
      throw new Error(`Invalid URL: ${doc.url}`);
    }
    
    if (!doc.title || typeof doc.title !== 'string' || doc.title.trim().length === 0) {
      throw new Error('Document must have a non-empty title');
    }
    
    // Build the document
    const content = doc.content || '';
    const document = {
      id: normalizedUrl,   // Provide explicit id for MiniSearch compatibility
      url: normalizedUrl,
      title: doc.title.trim(),
      content: content,
      excerpt: doc.excerpt || this._createExcerpt(content),
      domain: doc.domain || new URL(normalizedUrl).hostname,
      crawled_at: typeof doc.crawled_at === 'number' ? doc.crawled_at : Date.now(),
      depth: typeof doc.depth === 'number' ? doc.depth : 0
    };

    // If document with same URL exists, remove first (MiniSearch does not auto-replace)
    if (this.documents.has(normalizedUrl)) {
      this.index.remove({ url: normalizedUrl });
    }

    // Add to MiniSearch
    try {
      this.index.add(document);
      this.documents.set(normalizedUrl, document);
    } catch (e) {
      throw new Error(`Failed to index document: ${e.message}`);
    }
    
    return document;
  }

  /**
   * Add multiple documents in batch (more efficient)
   * @param {Array<Object>} docs - Array of documents
   * @returns {number} Number of documents successfully added
   */
  addDocuments(docs) {
    if (!Array.isArray(docs)) {
      throw new Error('addDocuments requires an array');
    }
    
    let added = 0;
    const errors = [];
    
    for (const doc of docs) {
      try {
        this.addDocument(doc);
        added++;
      } catch (e) {
        errors.push(`${doc.url || 'unknown'}: ${e.message}`);
      }
    }
    
    if (errors.length > 0) {
      console.warn(`[Indexer] ${errors.length} documents failed:`, errors.slice(0, 3).join(', '));
    }
    
    return added;
  }

  /**
   * Remove a document by URL
   * @param {string} url - URL of document to remove
   * @returns {boolean} True if document was removed, false if not found
   */
  removeByUrl(url) {
    const normalizedUrl = this._normalizeUrl(url);
    if (!normalizedUrl) return false;
    
    if (!this.documents.has(normalizedUrl)) {
      return false;
    }
    
    try {
      this.index.remove({ url: normalizedUrl });
      this.documents.delete(normalizedUrl);
      return true;
    } catch (e) {
      console.error(`[Indexer] Failed to remove ${normalizedUrl}: ${e.message}`);
      return false;
    }
  }

  /**
   * Check if a document exists
   * @param {string} url - URL to check
   * @returns {boolean} True if document exists in index
   */
  hasDocument(url) {
    const normalizedUrl = this._normalizeUrl(url);
    return normalizedUrl ? this.documents.has(normalizedUrl) : false;
  }

  /**
   * Get a single document by URL
   * @param {string} url - Document URL
   * @returns {Object|null} Document or null if not found
   */
  getDocument(url) {
    const normalizedUrl = this._normalizeUrl(url);
    return normalizedUrl ? this.documents.get(normalizedUrl) || null : null;
  }

  /**
   * Search the index
   * @param {string} query - Search query
   * @param {Object} options - Search options
   * @param {number} options.limit - Maximum results (default 10)
   * @param {number} options.offset - Skip first N results (default 0)
   * @param {string} options.domainFilter - Filter to specific domain
   * @param {number} options.minScore - Minimum score threshold (default 0)
   * @returns {Object} {total: number, results: Array}
   */
  search(query, options = {}) {
    if (!query || typeof query !== 'string') {
      return { total: 0, results: [] };
    }
    
    const {
      limit = 10,
      offset = 0,
      domainFilter = null,
      minScore = 0
    } = options;
    
    // Get raw results from MiniSearch
    let results = this.index.search(query, {
      prefix: true, // Enable prefix matching for partial words
      fuzzy: 0.2   // Light fuzziness for typos
    });
    
    // Apply score filter
    if (minScore > 0) {
      results = results.filter(r => r.score >= minScore);
    }
    
    // Apply domain filter
    if (domainFilter) {
      results = results.filter(r => r.domain === domainFilter);
    }
    
    // Get total before pagination
    const total = results.length;
    
    // Apply pagination
    const paged = results.slice(offset, offset + limit);
    
    // Transform to clean output format
    const transformed = paged.map(r => ({
      title: r.title,
      url: r.url,
      domain: r.domain,
      snippet: r.excerpt || '',
      score: Math.round(r.score * 1000) / 1000, // Round to 3 decimals
      crawled_at: r.crawled_at
    }));
    
    return { total, results: transformed };
  }

  /**
   * Get detailed statistics about the index
   * @returns {Object} Statistics
   */
  getStats() {
    const docs = Array.from(this.documents.values());
    const count = docs.length;
    
    if (count === 0) {
      return {
        documents: 0,
        domains: 0,
        newest_crawl: null,
        oldest_crawl: null,
        domain_breakdown: {}
      };
    }
    
    const domains = new Set(docs.map(d => d.domain));
    const timestamps = docs.map(d => d.crawled_at);
    
    // Domain breakdown
    const domainBreakdown = {};
    for (const doc of docs) {
      domainBreakdown[doc.domain] = (domainBreakdown[doc.domain] || 0) + 1;
    }
    
    return {
      documents: count,
      domains: domains.size,
      newest_crawl: Math.max(...timestamps),
      oldest_crawl: Math.min(...timestamps),
      domain_breakdown: domainBreakdown
    };
  }

  /**
   * Get all domains in the index
   * @returns {Array<string>} Sorted list of unique domains
   */
  getDomains() {
    const domains = new Set();
    for (const doc of this.documents.values()) {
      domains.add(doc.domain);
    }
    return Array.from(domains).sort();
  }

  /**
   * Save index to disk (synchronous)
   * @returns {boolean} True on success
   */
  save() {
    try {
      // Create temp files first for atomicity
      const tempIndex = this.indexPath + '.tmp';
      const tempDocs = this.docsPath + '.tmp';
      
      // Serialize index
      const indexJson = this.index.toJSON();
      fs.writeFileSync(tempIndex, JSON.stringify(indexJson, null, 0));
      
      // Serialize documents
      const docsArray = Array.from(this.documents.values());
      fs.writeFileSync(tempDocs, JSON.stringify(docsArray, null, 0));
      
      // Atomic rename
      fs.renameSync(tempIndex, this.indexPath);
      fs.renameSync(tempDocs, this.docsPath);
      
      return true;
    } catch (e) {
      console.error('[Indexer] Save failed:', e.message);
      return false;
    }
  }

  /**
   * Save index asynchronously (non-blocking)
   * @returns {Promise<boolean>}
   */
  async saveAsync() {
    return new Promise((resolve) => {
      try {
        const result = this.save();
        resolve(result);
      } catch (e) {
        console.error('[Indexer] Async save failed:', e.message);
        resolve(false);
      }
    });
  }

  /**
   * Clear all documents from the index
   * @param {boolean} deleteFiles - Also delete saved files (default false)
   */
  clear(deleteFiles = false) {
    this._createNewIndex();
    
    if (deleteFiles) {
      try {
        if (fs.existsSync(this.indexPath)) {
          fs.unlinkSync(this.indexPath);
        }
        if (fs.existsSync(this.docsPath)) {
          fs.unlinkSync(this.docsPath);
        }
      } catch (e) {
        console.error('[Indexer] Failed to delete files:', e.message);
      }
    }
  }

  /**
   * Close the indexer (save pending changes)
   */
  close() {
    this.save();
    console.error(`[Indexer] Closed (${this.documents.size} documents)`);
  }
}

module.exports = Indexer;
```

### src/rate-limiter.js

```javascript
/**
 * Rate Limiter - Phase 3.3
 *
 * Per-host rate limiting with configurable delay and robots.txt crawl-delay.
 * Ensures politeness by spacing requests to the same host.
 */

class RateLimiter {
  constructor(config, robotsManager) {
    this.config = config;
    this.robotsManager = robotsManager;
    this.buckets = new Map(); // hostname -> { lastRequest: timestamp }
  }

  /**
   * Wait until it's acceptable to make a request to the given host
   * @param {string} hostname - Hostname (no scheme, no path)
   */
  async waitForSlot(hostname) {
    const now = Date.now();
    const bucket = this.buckets.get(hostname) || { lastRequest: 0 };
    const delay = await this.getDelay(hostname);
    const timeSinceLast = now - bucket.lastRequest;

    if (timeSinceLast < delay) {
      const waitTime = delay - timeSinceLast;
      await new Promise(resolve => setTimeout(resolve, waitTime));
    }

    bucket.lastRequest = Date.now();
    this.buckets.set(hostname, bucket);
  }

  /**
   * Compute effective delay for a host (ms)
   * Uses Math.max(config delay, robots crawl-delay) to be lenient (more conservative)
   * @param {string} hostname
   * @returns {Promise<number>} Delay in milliseconds
   */
  async getDelay(hostname) {
    const baseDelay = this.config.crawl.delay;
    // robotsManager.getCrawlDelay may be async if it needs to fetch
    const robotsDelay = await this.robotsManager.getCrawlDelay(hostname);
    if (robotsDelay) {
      // robots.txt delay is in seconds, convert to ms
      return Math.max(baseDelay, robotsDelay * 1000);
    }
    return baseDelay;
  }
}

module.exports = RateLimiter;
```

### src/url-normalizer.js

```javascript
/**
 * URL Normalization and Security (Phase 3.1)
 *
 * Provides functions to:
 * - Normalize URLs to canonical form
 * - Detect and block private IP ranges (SSRF prevention)
 * - Strip tracking parameters
 */

const { URL } = require('url');

// Tracking parameters to strip (common analytics/campaign params)
const TRACKING_PARAMS = new Set([
  'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content',
  'fbclid', 'gclid', 'ref', 'referrer', 'source', 'campaign',
  'mc_cid', 'mc_eid', '_ga', '_gid', '_ym_uid', 'yclid',
  'msclkid', 'igshid', 'si', '_kx'
]);

// Private/reserved IP ranges (RFC 1918 and special purpose)
const BLOCKED_IP_PATTERNS = [
  /^127\./,                    // 127.0.0.0/8 (loopback)
  /^10\./,                     // 10.0.0.0/8 (private)
  /^172\.(1[6-9]|2[0-9]|3[0-1])\./,  // 172.16.0.0/12 (private)
  /^192\.168\./,               // 192.168.0.0/16 (private)
  /^169\.254\./,               // 169.254.0.0/16 (link-local)
  /^0\./,                      // 0.0.0.0/8 (current network)
  /^::1$/,                     // IPv6 loopback
  /^fc00:/i,                   // IPv6 unique local (fc00::/7)
  /^fe80:/i,                   // IPv6 link-local
  /^100\.64\./,                // 100.64.0.0/10 (carrier-grade NAT)
  /^192\.0\.0\./               // 192.0.0.0/24 (reserved)
];

/**
 * Normalize a URL to canonical form
 * Steps:
 * 1. Parse URL
 * 2. Lowercase hostname
 * 3. Remove trailing dot from hostname
 * 4. Remove default ports (:80 for http, :443 for https)
 * 5. Resolve relative paths (done before calling this usually)
 * 6. Remove trailing slash from path
 * 7. Strip tracking parameters
 * 8. Remove fragment
 * 9. Convert IDN to punycode (handled by URL constructor)
 *
 * @param {string} urlStr - URL to normalize (absolute)
 * @returns {string|null} Normalized URL or null if invalid
 */
function normalizeUrl(urlStr) {
  try {
    const parsed = new URL(urlStr);

    // Protocol: only allow http/https
    if (!['http:', 'https:'].includes(parsed.protocol)) {
      return null;
    }

    // Lowercase hostname
    parsed.hostname = parsed.hostname.toLowerCase();

    // Remove trailing dot (shouldn't happen but be safe)
    if (parsed.hostname.endsWith('.')) {
      parsed.hostname = parsed.hostname.slice(0, -1);
    }

    // Remove default ports
    if ((parsed.protocol === 'http:' && parsed.port === '80') ||
        (parsed.protocol === 'https:' && parsed.port === '443')) {
      parsed.port = '';
    }

    // Remove trailing slash from pathname (except root "/")
    if (parsed.pathname.length > 1 && parsed.pathname.endsWith('/')) {
      parsed.pathname = parsed.pathname.slice(0, -1);
    }

    // Strip tracking parameters
    for (const param of TRACKING_PARAMS) {
      if (parsed.searchParams.has(param)) {
        parsed.searchParams.delete(param);
      }
    }

    // Remove empty query string
    if (parsed.search === '?') {
      parsed.search = '';
    }

    // Remove fragment
    parsed.hash = '';

    return parsed.toString();
  } catch (e) {
    return null;
  }
}

/**
 * Check if a hostname/IP is in a blocked private range
 * @param {string} hostname - Hostname or IP address
 * @returns {boolean} True if blocked
 */
function isBlockedHost(hostname) {
  // If it's an IPv4 address
  if (/^\d+\.\d+\.\d+\.\d+$/.test(hostname)) {
    return BLOCKED_IP_PATTERNS.some(pattern => pattern.test(hostname));
  }

  // If it's an IPv6 address (simplified check)
  if (hostname.includes(':') && /^[0-9a-fA-F:]+$/.test(hostname.replace(/:/g, ''))) {
    // For simplicity, check if hostname looks like IPv6 and matches patterns
    // A full IPv6 parser would be better but this catches common private ranges
    // Also catch IPv6 unique local (fc00::/7) by checking for fc/fd prefix
    if (/^f[cd]/i.test(hostname)) return true;
    return BLOCKED_IP_PATTERNS.some(pattern => pattern.test(hostname));
  }

  // Hostnames (domain names) are not blocked
  return false;
}

/**
 * Check if URL's hostname is in a blocked IP range
 * @param {string} urlStr - URL to check
 * @returns {boolean} True if blocked
 */
function isUrlBlocked(urlStr) {
  try {
    const parsed = new URL(urlStr);
    return isBlockedHost(parsed.hostname);
  } catch (e) {
    return true; // Invalid URL is blocked
  }
}

/**
 * Extract hostname from URL and check if it's whitelisted
 * @param {string} urlStr - URL to check
 * @param {Array<string>} whitelist - Array of allowed domains
 * @returns {boolean} True if domain is whitelisted
 */
function isWhitelisted(urlStr, whitelist) {
  try {
    const parsed = new URL(urlStr);
    const hostname = parsed.hostname.toLowerCase();
    
    // Check suffix match: exact or subdomain
    for (const domain of whitelist) {
      const domainLower = domain.toLowerCase();
      if (hostname === domainLower || hostname.endsWith('.' + domainLower)) {
        return true;
      }
    }
    return false;
  } catch (e) {
    return false;
  }
}

module.exports = {
  normalizeUrl,
  isBlockedHost,
  isUrlBlocked,
  isWhitelisted,
  TRACKING_PARAMS,
  BLOCKED_IP_PATTERNS
};
```

