---
name: brave-headless
description:
  Headless web search and content extraction via the Brave Search API.
  Features exponential-backoff retry, circuit breaker fault isolation, bounded-concurrency
  parallel page fetching, structured leveled logging, and smart paragraph-boundary truncation.
  No browser required. Use for web research, documentation lookup, URL content extraction,
  and any workflow requiring scriptable, non-interactive web search.
version: 0.2.0
license: MIT
compatibility: Requires Node.js >= 20 and npm. Works on macOS and Linux.
metadata:
  author: kelexine
  homepage: https://github.com/kelexine/brave-headless
  openclaw:
    requires:
      env:
        - BRAVE_API_KEY
      bins:
        - node
        - npm
    primaryEnv: BRAVE_API_KEY
    emoji: "🔍"
    homepage: https://github.com/kelexine/brave-headless
    os:
      - macos
      - linux
    install:
      - kind: node
        package: "@mozilla/readability"
        bins: []
      - kind: node
        package: jsdom
        bins: []
      - kind: node
        package: turndown
        bins: []
      - kind: node
        package: turndown-plugin-gfm
        bins: []
---

# brave-search

Headless web search and content extraction via the Brave Search API.

## Setup

Run once before first use:

```bash
cd <skill-root>
npm ci
```

Required environment variable:

```bash
export BRAVE_API_KEY="your-key-here"
```

Get a free API key at [brave.com/search/api](https://brave.com/search/api).

## Usage

### Search

```bash
node scripts/search.js "query"                        # Basic (5 results)
node scripts/search.js "query" -n 10                  # Up to 20 results
node scripts/search.js "query" --content              # Include page content
node scripts/search.js "query" -n 3 --content         # Combined
node scripts/search.js "query" --json                 # Newline-delimited JSON
node scripts/search.js --help                         # Full options + env vars
```

### Extract page content

```bash
node scripts/content.js https://example.com/article
node scripts/content.js https://example.com/article --json
node scripts/content.js https://example.com/article --max-length 8000
```

## Output format (plain text)

```
--- Result 1 ---
Title:   Page Title
URL:     https://example.com/page
Snippet: Description from Brave Search
Content:
  # Page Title

  Extracted markdown content...

--- Result 2 ---
...
```

Pass `--json` to get one JSON object per line instead, suitable for piping.

## Exit codes

| Code | Meaning                                          |
|------|--------------------------------------------------|
| `0`  | Success                                          |
| `1`  | Invalid input or configuration error             |
| `2`  | Page had no extractable content (`content.js`)   |
| `130`| Interrupted (SIGINT)                             |

## Configuration (environment variables)

All behaviour is configurable without touching code:

| Variable               | Default  | Description                                    |
|------------------------|----------|------------------------------------------------|
| `BRAVE_API_KEY`        | —        | **Required.** Brave Search subscription token  |
| `LOG_LEVEL`            | `info`   | `debug` · `info` · `warn` · `error` · `silent` |
| `LOG_JSON`             | `false`  | Emit logs as newline-delimited JSON to stderr  |
| `FETCH_TIMEOUT_MS`     | `15000`  | Per-page fetch timeout                         |
| `SEARCH_TIMEOUT_MS`    | `10000`  | Brave API call timeout                         |
| `MAX_CONTENT_LENGTH`   | `5000`   | Max chars of extracted content                 |
| `MAX_RETRY_ATTEMPTS`   | `3`      | Retry attempts on transient errors             |
| `RETRY_BASE_DELAY_MS`  | `500`    | Base delay for exponential backoff             |
| `RETRY_MAX_DELAY_MS`   | `30000`  | Backoff delay cap                              |
| `CONCURRENCY_LIMIT`    | `3`      | Parallel page fetches when `--content` is set  |
| `CB_FAILURE_THRESHOLD` | `5`      | Consecutive failures before circuit opens      |
| `CB_RESET_TIMEOUT_MS`  | `60000`  | Circuit breaker reset window                   |

All variables are validated at startup — misconfigured runs fail immediately with a descriptive
list of every bad value rather than crashing mid-execution.

## Architecture

See [`references/ARCHITECTURE.md`](references/ARCHITECTURE.md) for a full module breakdown.

```
scripts/
├── search.js            ← Search CLI entry point
├── content.js           ← Content extraction CLI entry point
├── content-fetcher.js   ← HTTP fetch + Readability + DOM fallback
├── config.js            ← Schema-validated env config
├── circuit-breaker.js   ← Fault isolation (CLOSED → OPEN → HALF_OPEN)
├── retry.js             ← Exponential backoff with full jitter
├── concurrency.js       ← Bounded parallel execution pool
├── utils.js             ← htmlToMarkdown, smartTruncate, parseURL
├── logger.js            ← Structured leveled logger → stderr
└── errors.js            ← Typed error hierarchy
```

## [Additional Markdown]

### ARCHITECTURE.md

# Architecture Reference

Headless brave-search v0.2.0 — kelexine <https://github.com/kelexine>

## Module map

```
scripts/
├── search.js            CLI entry — search
├── content.js           CLI entry — content extraction
├── content-fetcher.js   Fetch + parse pipeline
├── config.js            Env validation + typed config
├── circuit-breaker.js   Three-state fault isolation
├── retry.js             Backoff + retry orchestration
├── concurrency.js       Bounded concurrency pool
├── utils.js             htmlToMarkdown, smartTruncate, parseURL
├── logger.js            Structured leveled logger
└── errors.js            Typed error hierarchy
```

## Error hierarchy (`errors.js`)

```
BraveSearchError          Base. Adds: code, context, timestamp, toJSON()
├── ValidationError       Bad env vars or CLI args            VALIDATION_ERROR
├── NetworkError          DNS / timeout / connection refused  NETWORK_ERROR
├── APIError              Non-2xx HTTP response               API_ERROR
│   └── RateLimitError    HTTP 429. Adds: retryAfter (s)      RATE_LIMIT_ERROR
├── ParseError            HTML/Markdown parse failure         PARSE_ERROR
└── CircuitBreakerError   Breaker is OPEN, request rejected   CIRCUIT_BREAKER_OPEN
```

Every error carries a machine-readable `code` string so callers can make typed decisions
without matching on message strings.

## Config validation (`config.js`)

Environment variables are validated against a typed schema at startup. Each field has:

- `required` — fail at startup if missing
- `default` — fallback value
- `enum` — allowlist of valid values
- `parse` — type coercion (e.g. `Number`)
- `validate` — range/constraint check returning `string | null`
- `description` — human-readable label shown in error output

Validation failures accumulate all errors and throw a single `ValidationError` listing
every issue at once rather than failing on the first mismatch.

`config.js` exports two surfaces:

- `config` — lazily evaluated, no API key required (safe to import anywhere)
- `requireConfig()` — validates API key presence; call once at CLI startup

## Retry (`retry.js`)

`withRetry(fn, opts)` wraps any async function with:

- Configurable attempt count (`MAX_RETRY_ATTEMPTS`)
- **Full jitter** exponential backoff: delay = random(0, min(maxDelay, base × 2^(attempt-1)))
  This prevents thundering-herd when many concurrent requests fail simultaneously.
- `Retry-After` header awareness for `RateLimitError` — respects the server's own hint
- Pluggable `shouldRetry(err, attempt) => boolean` predicate
- Default predicate: retry on `NetworkError`, HTTP 429, HTTP 5xx. Never retry 4xx client errors.

## Circuit Breaker (`circuit-breaker.js`)

Three-state finite state machine:

```
CLOSED ──(threshold failures)──► OPEN ──(resetTimeout ms)──► HALF_OPEN
  ▲                                                               │
  └──────────────(successThreshold successes)────────────────────┘
```

- **CLOSED**: Normal operation. Failure count is tracked.
- **OPEN**: All requests are immediately rejected with `CircuitBreakerError`.
  After `resetTimeout` ms, transitions to HALF_OPEN.
- **HALF_OPEN**: One probe request is let through. On success, the success counter
  increments; once `successThreshold` consecutive successes are seen, the breaker
  closes. On any failure, it immediately reopens.

4xx client errors (except 429) never count as failures — they signal a problem with
the request, not with the service.

## Concurrency Pool (`concurrency.js`)

`ConcurrencyPool` is a promise-queue that limits simultaneous in-flight async tasks.

Key methods:

- `pool.run(fn)` — schedule `fn` when a slot is available
- `ConcurrencyPool.map(items, fn, limit)` — like `Promise.all` but bounded; preserves order
- `ConcurrencyPool.mapSettled(items, fn, limit)` — like `Promise.allSettled` but bounded

`search.js` uses `mapSettled` for `--content` fetches so one failing page never blocks
or cancels the remaining results.

## Content Extraction (`content-fetcher.js`)

Two-strategy extraction pipeline per URL:

1. **Mozilla Readability** — high-quality article extraction; produces clean prose,
   drops navigation/ads/boilerplate automatically. If the parsed content is ≥ 100 chars,
   use it.

2. **DOM fallback** — if Readability yields nothing, prune noise selectors
   (`script`, `style`, `nav`, `header`, `footer`, `aside`, cookie banners, ads),
   then try a prioritized list of content container selectors
   (`main`, `article`, `[role='main']`, `.post-content`, …).

Both paths emit Markdown via `htmlToMarkdown()` then pass through `smartTruncate()`.

## Smart Truncation (`utils.js`)

Hard character limits split mid-sentence and confuse agents. `smartTruncate(text, maxChars)`
snaps to the nearest boundary (in order of preference):

1. Last `\n\n` (paragraph break) within the window and above 50% of budget
2. Last sentence-ending punctuation (`.` `!` `?`) followed by whitespace
3. Last word boundary (space)
4. Hard cut at `maxChars` as absolute last resort

All truncated outputs are suffixed with `…`.

## Logger (`logger.js`)

Writes to **stderr** exclusively, keeping stdout clean for piped output.

- Leveled: `debug < info < warn < error < silent`
- Controlled by `LOG_LEVEL` env var
- TTY-aware ANSI colors in interactive terminals; no escape codes in pipes
- JSON mode (`LOG_JSON=true`) emits newline-delimited JSON for log aggregators
- `logger.child("label")` creates a prefixed sub-logger for per-module context


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kelexine",
  "slug": "brave-headless",
  "displayName": "Headless Brave Browser",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771525721132,
    "commit": "https://github.com/openclaw/skills/commit/6b5366611288e429015b35cf3f43a50103affe36"
  },
  "history": []
}
```

### package.json

```json
{
	"name": "brave-headless",
	"version": "0.2.0",
	"type": "module",
	"description": "Enterprise-grade Headless web search and content extraction via Brave Search API",
	"author": "kelexine <https://github.com/kelexine>",
	"license": "MIT",
	"engines": {
		"node": ">=20.0.0"
	},
	"bin": {
		"search":  "./search.js",
		"content": "./content.js"
	},
	"dependencies": {
		"@mozilla/readability": "^0.6.0",
		"jsdom":                "^27.0.1",
		"turndown":             "^7.2.2",
		"turndown-plugin-gfm":  "^1.0.2"
	}
}
```

### scripts/circuit-breaker.js

```javascript
/**
 * @file circuit-breaker.js
 * @author kelexine <https://github.com/kelexine>
 * @description Circuit breaker pattern to prevent cascading failures against
 *              an unstable upstream service.
 *
 *              States:
 *                CLOSED    — Normal operation. Failures are counted.
 *                OPEN      — Requests are rejected immediately. Resets after timeout.
 *                HALF_OPEN — One probe request is allowed through to test recovery.
 */
import { CircuitBreakerError } from "./errors.js";
import { logger as rootLogger } from "./logger.js";

const STATES = Object.freeze({ CLOSED: "CLOSED", OPEN: "OPEN", HALF_OPEN: "HALF_OPEN" });

export class CircuitBreaker {
	/**
	 * @param {object} opts
	 * @param {string} [opts.name="default"]          - Breaker label for logs
	 * @param {number} [opts.threshold=5]             - Consecutive failures to open
	 * @param {number} [opts.resetTimeout=60000]      - ms before entering HALF_OPEN
	 * @param {number} [opts.successThreshold=2]      - Successes needed to close from HALF_OPEN
	 */
	constructor({
		name             = "default",
		threshold        = 5,
		resetTimeout     = 60_000,
		successThreshold = 2,
	} = {}) {
		this.name             = name;
		this.threshold        = threshold;
		this.resetTimeout     = resetTimeout;
		this.successThreshold = successThreshold;

		this._state          = STATES.CLOSED;
		this._failureCount   = 0;
		this._successCount   = 0;
		this._nextAttemptAt  = 0;

		this._log = rootLogger.child(`cb:${name}`);
	}

	/**
	 * Execute `fn` through the breaker.
	 * @template T
	 * @param {() => Promise<T>} fn
	 * @returns {Promise<T>}
	 */
	async call(fn) {
		if (this._state === STATES.OPEN) {
			if (Date.now() < this._nextAttemptAt) {
				const waitMs = this._nextAttemptAt - Date.now();
				throw new CircuitBreakerError({ breaker: this.name, retryInMs: waitMs });
			}
			this._transition(STATES.HALF_OPEN);
		}

		try {
			const result = await fn();
			this._onSuccess();
			return result;
		} catch (err) {
			this._onFailure(err);
			throw err;
		}
	}

	_onSuccess() {
		this._failureCount = 0;
		this._successCount++;

		if (this._state === STATES.HALF_OPEN) {
			if (this._successCount >= this.successThreshold) {
				this._log.info("Service recovered — circuit CLOSED");
				this._successCount = 0;
				this._transition(STATES.CLOSED);
			}
		}
	}

	_onFailure(err) {
		// Never trip on client errors (4xx except 429)
		const status = err.status;
		if (status && status < 500 && status !== 429) return;

		this._successCount = 0;
		this._failureCount++;

		const shouldOpen =
			this._failureCount >= this.threshold || this._state === STATES.HALF_OPEN;

		if (shouldOpen) {
			this._nextAttemptAt = Date.now() + this.resetTimeout;
			this._log.error("Circuit OPENED — too many failures", {
				failures:  this._failureCount,
				resetAt:   new Date(this._nextAttemptAt).toISOString(),
			});
			this._transition(STATES.OPEN);
		}
	}

	_transition(state) {
		this._state = state;
	}

	get state() { return this._state; }
	get isOpen() { return this._state === STATES.OPEN; }
}
```

### scripts/concurrency.js

```javascript
/**
 * @file concurrency.js
 * @author kelexine <https://github.com/kelexine>
 * @description Bounded concurrency pool — runs at most `limit` async tasks
 *              simultaneously. Queues excess work until capacity is free.
 *              Fully results-ordered: output indices match input indices.
 */

export class ConcurrencyPool {
	/**
	 * @param {number} limit - Max simultaneous in-flight tasks
	 */
	constructor(limit) {
		if (!Number.isInteger(limit) || limit < 1) {
			throw new RangeError(`ConcurrencyPool limit must be a positive integer, got: ${limit}`);
		}
		this.limit  = limit;
		this._active = 0;
		this._queue  = [];
	}

	/**
	 * Schedule `fn` to run as soon as a slot is available.
	 * @template T
	 * @param {() => Promise<T>} fn
	 * @returns {Promise<T>}
	 */
	run(fn) {
		return new Promise((resolve, reject) => {
			const task = async () => {
				this._active++;
				try {
					resolve(await fn());
				} catch (err) {
					reject(err);
				} finally {
					this._active--;
					this._drain();
				}
			};

			if (this._active < this.limit) {
				task();
			} else {
				this._queue.push(task);
			}
		});
	}

	_drain() {
		if (this._queue.length > 0 && this._active < this.limit) {
			this._queue.shift()();
		}
	}

	/** Current queue depth (waiting tasks). */
	get pending() {
		return this._queue.length;
	}

	/** Current in-flight task count. */
	get running() {
		return this._active;
	}

	/**
	 * Map over an array with bounded concurrency.
	 * Results are returned in the same order as input.
	 *
	 * @template T, R
	 * @param {T[]}                              items
	 * @param {(item: T, i: number) => Promise<R>} fn
	 * @param {number}                           limit
	 * @returns {Promise<R[]>}
	 */
	static map(items, fn, limit) {
		const pool = new ConcurrencyPool(limit);
		return Promise.all(items.map((item, i) => pool.run(() => fn(item, i))));
	}

	/**
	 * Like `map` but uses `Promise.allSettled` — never throws, returns
	 * `{ status, value?, reason? }[]` in input order.
	 *
	 * @template T, R
	 * @param {T[]}                              items
	 * @param {(item: T, i: number) => Promise<R>} fn
	 * @param {number}                           limit
	 * @returns {Promise<PromiseSettledResult<R>[]>}
	 */
	static mapSettled(items, fn, limit) {
		const pool = new ConcurrencyPool(limit);
		return Promise.allSettled(items.map((item, i) => pool.run(() => fn(item, i))));
	}
}
```

### scripts/config.js

```javascript
/**
 * @file config.js
 * @author kelexine <https://github.com/kelexine>
 * @description Centralized configuration with environment variable validation,
 *              typed parsing, and descriptive startup errors.
 */
import { ValidationError } from "./errors.js";

/**
 * @typedef {object} EnvSchema
 * @property {boolean}  [required]    - Fail hard at startup if missing
 * @property {string}   [default]     - Fallback raw string value
 * @property {string}   [description] - Human-readable description
 * @property {string[]} [enum]        - Allowed values
 * @property {Function} [parse]       - Transform raw string to final type
 * @property {Function} [validate]    - Additional validation (returns string | null)
 */

/** @type {Record<string, EnvSchema>} */
const SCHEMA = {
	BRAVE_API_KEY: {
		required: true,
		description: "Brave Search API subscription token",
	},
	LOG_LEVEL: {
		default: "info",
		enum: ["debug", "info", "warn", "error", "silent"],
		description: "Minimum log level",
	},
	LOG_JSON: {
		default: "false",
		enum: ["true", "false"],
		description: "Emit logs as newline-delimited JSON",
	},

	// Timeouts
	FETCH_TIMEOUT_MS: {
		default: "15000",
		parse: Number,
		validate: (v) => (v > 0 ? null : "must be a positive integer"),
		description: "Timeout (ms) for individual page fetches",
	},
	SEARCH_TIMEOUT_MS: {
		default: "10000",
		parse: Number,
		validate: (v) => (v > 0 ? null : "must be a positive integer"),
		description: "Timeout (ms) for Brave Search API calls",
	},

	// Content
	MAX_CONTENT_LENGTH: {
		default: "5000",
		parse: Number,
		validate: (v) => (v >= 100 ? null : "must be >= 100"),
		description: "Max characters of extracted page content",
	},

	// Retry
	MAX_RETRY_ATTEMPTS: {
		default: "3",
		parse: Number,
		validate: (v) => (v >= 1 && v <= 10 ? null : "must be between 1 and 10"),
		description: "Max retry attempts for transient failures",
	},
	RETRY_BASE_DELAY_MS: {
		default: "500",
		parse: Number,
		validate: (v) => (v >= 0 ? null : "must be >= 0"),
		description: "Base delay (ms) for exponential backoff",
	},
	RETRY_MAX_DELAY_MS: {
		default: "30000",
		parse: Number,
		validate: (v) => (v >= 0 ? null : "must be >= 0"),
		description: "Maximum delay cap (ms) for backoff",
	},

	// Concurrency
	CONCURRENCY_LIMIT: {
		default: "3",
		parse: Number,
		validate: (v) => (v >= 1 && v <= 20 ? null : "must be between 1 and 20"),
		description: "Max simultaneous content-fetch requests",
	},

	// Circuit Breaker
	CB_FAILURE_THRESHOLD: {
		default: "5",
		parse: Number,
		validate: (v) => (v >= 1 ? null : "must be >= 1"),
		description: "Consecutive failures before opening circuit breaker",
	},
	CB_RESET_TIMEOUT_MS: {
		default: "60000",
		parse: Number,
		validate: (v) => (v >= 1000 ? null : "must be >= 1000"),
		description: "Time (ms) before circuit breaker attempts recovery",
	},
};

/**
 * Parse and validate environment variables against the schema.
 * @param {boolean} [requireApiKey=true]
 * @returns {Record<string, any>}
 */
function buildConfig(requireApiKey = true) {
	const errors = [];
	const cfg = {};

	for (const [key, def] of Object.entries(SCHEMA)) {
		const raw = process.env[key];

		if (!raw && def.required && requireApiKey) {
			errors.push(`${key}: required — ${def.description}`);
			continue;
		}

		const value = raw ?? def.default ?? "";

		if (def.enum && value && !def.enum.includes(value)) {
			errors.push(`${key}: invalid value "${value}" — must be one of [${def.enum.join(", ")}]`);
			continue;
		}

		const parsed = def.parse ? def.parse(value) : value;

		if (def.parse && isNaN(parsed)) {
			errors.push(`${key}: "${value}" is not a valid number`);
			continue;
		}

		if (def.validate) {
			const msg = def.validate(parsed);
			if (msg) {
				errors.push(`${key}: ${msg}`);
				continue;
			}
		}

		cfg[key] = parsed;
	}

	if (errors.length > 0) {
		throw new ValidationError(
			`Configuration validation failed:\n${errors.map((e) => `  ✗ ${e}`).join("\n")}\n\nSet these as environment variables and retry.`,
		);
	}

	return cfg;
}

// Lazily evaluated — API key is only enforced at call time, not on import.
export const config = buildConfig(false);

/**
 * Validate that the API key is present and return full config.
 * Call this once at the start of any command that requires Brave API access.
 */
export function requireConfig() {
	return buildConfig(true);
}
```

### scripts/content-fetcher.js

```javascript
/**
 * @file content-fetcher.js
 * @author kelexine <https://github.com/kelexine>
 * @description Core page-fetch and content-extraction pipeline with retry,
 *              structured errors, validated URL handling, and smart truncation.
 */
import { Readability } from "@mozilla/readability";
import { JSDOM }       from "jsdom";
import { config }      from "./config.js";
import { NetworkError, ParseError } from "./errors.js";
import { logger as rootLogger }     from "./logger.js";
import { withRetry }                from "./retry.js";
import { htmlToMarkdown, smartTruncate, parseURL } from "./utils.js";

const log = rootLogger.child("fetcher");

/** HTML elements that are purely structural / navigation noise. */
const NOISE_SELECTORS = [
	"script", "style", "noscript", "template",
	"nav", "header", "footer", "aside", "iframe",
	"[role='banner']", "[role='navigation']", "[role='complementary']",
	".cookie-banner", "#cookie-notice", ".ad", ".advertisement",
].join(", ");

/** Selectors for primary content containers (precedence order). */
const CONTENT_SELECTORS = [
	"main",
	"article",
	"[role='main']",
	".post-content",
	".article-body",
	".entry-content",
	"#content",
	".content",
];

/**
 * @typedef {object} FetchResult
 * @property {string} content - Extracted Markdown text
 * @property {string} title   - Page title (may be empty)
 * @property {string} url     - Final (post-redirect) URL
 * @property {string} method  - Extraction method: "readability" | "fallback"
 */

/**
 * Fetch a URL and extract its readable content as Markdown.
 *
 * @param {string}  rawUrl              - Target URL (must be http/https)
 * @param {object}  [opts]
 * @param {number}  [opts.maxLength]    - Override MAX_CONTENT_LENGTH
 * @param {boolean} [opts.retry=true]   - Enable retry on transient failures
 * @returns {Promise<FetchResult | null>} null if extraction yields no content
 */
export async function fetchPageContent(rawUrl, { maxLength, retry = true } = {}) {
	const { valid, url, error } = parseURL(rawUrl);
	if (!valid) {
		log.warn("Skipping invalid URL", { url: rawUrl, reason: error });
		return null;
	}

	const maxLen = maxLength ?? config.MAX_CONTENT_LENGTH;
	const doFetch = () => _fetchAndExtract(url.toString(), maxLen);

	try {
		if (retry) {
			return await withRetry(doFetch, {
				attempts:  config.MAX_RETRY_ATTEMPTS,
				baseDelay: config.RETRY_BASE_DELAY_MS,
				maxDelay:  config.RETRY_MAX_DELAY_MS,
				context:   `fetch(${url.hostname})`,
			});
		}
		return await doFetch();
	} catch (err) {
		// Content fetching is best-effort in bulk scenarios — log but don't throw
		log.debug("Content fetch failed", { url: url.toString(), code: err.code, error: err.message });
		return null;
	}
}

/**
 * @param {string} url
 * @param {number} maxLen
 * @returns {Promise<FetchResult | null>}
 */
async function _fetchAndExtract(url, maxLen) {
	let html;
	let finalUrl = url;

	try {
		const response = await fetch(url, {
			headers: {
				"User-Agent": "Mozilla/5.0 (compatible; BraveSearchBot/2.0; +https://github.com/kelexine)",
				"Accept":          "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
				"Accept-Language": "en-US,en;q=0.9",
				"Accept-Encoding": "gzip, deflate, br",
			},
			signal: AbortSignal.timeout(config.FETCH_TIMEOUT_MS),
			redirect: "follow",
		});

		finalUrl = response.url ?? url;

		if (!response.ok) {
			throw new NetworkError(`HTTP ${response.status} ${response.statusText}`, {
				url,
				status: response.status,
			});
		}

		const contentType = response.headers.get("content-type") ?? "";
		if (!contentType.includes("html") && !contentType.includes("xml")) {
			log.debug("Skipping non-HTML response", { url, contentType });
			return null;
		}

		html = await response.text();
	} catch (err) {
		if (err.name === "TimeoutError" || err.name === "AbortError") {
			throw new NetworkError(`Request timed out after ${config.FETCH_TIMEOUT_MS}ms`, { url });
		}
		if (err instanceof NetworkError) throw err;
		throw new NetworkError(err.message, { url, cause: err.name });
	}

	return _extractContent(html, finalUrl, maxLen);
}

/**
 * Extract readable content from HTML, trying Readability first then DOM fallback.
 * @param {string} html
 * @param {string} url
 * @param {number} maxLen
 * @returns {FetchResult | null}
 */
function _extractContent(html, url, maxLen) {
	let dom;
	try {
		dom = new JSDOM(html, { url });
	} catch (err) {
		throw new ParseError(`Failed to parse HTML: ${err.message}`, { url });
	}

	const doc = dom.window.document;

	// ── Strategy 1: Mozilla Readability ──────────────────────────────────────
	try {
		const reader  = new Readability(doc.cloneNode(true));
		const article = reader.parse();

		if (article?.content?.trim()) {
			const markdown = htmlToMarkdown(article.content);
			if (markdown.length >= 100) {
				log.debug("Extracted via Readability", { url, chars: markdown.length });
				return {
					content: smartTruncate(markdown, maxLen),
					title:   article.title ?? "",
					url:     finalUrl(url),
					method:  "readability",
				};
			}
		}
	} catch (err) {
		log.debug("Readability failed, trying fallback", { url, error: err.message });
	}

	// ── Strategy 2: Targeted DOM extraction ──────────────────────────────────
	doc.querySelectorAll(NOISE_SELECTORS).forEach((el) => el.remove());

	let contentEl = null;
	for (const selector of CONTENT_SELECTORS) {
		contentEl = doc.querySelector(selector);
		if (contentEl) break;
	}

	const source = contentEl ?? doc.body;
	if (!source) return null;

	const markdown = htmlToMarkdown(source.innerHTML ?? "");

	if (markdown.length < 100) {
		log.debug("Insufficient content extracted", { url, chars: markdown.length });
		return null;
	}

	log.debug("Extracted via DOM fallback", { url, chars: markdown.length });
	return {
		content: smartTruncate(markdown, maxLen),
		title:   doc.title ?? "",
		url:     finalUrl(url),
		method:  "fallback",
	};
}

function finalUrl(url) {
	try { return new URL(url).toString(); }
	catch { return url; }
}
```

### scripts/content.js

```javascript
#!/usr/bin/env node
/**
 * @file content.js
 * @author kelexine <https://github.com/kelexine>
 * @description CLI tool to extract readable Markdown content from a webpage.
 *              Validates the URL, retries on transient failures, and exits with
 *              meaningful status codes for use in scripts and pipelines.
 */
import { parseArgs } from "node:util";
import process       from "node:process";
import { config }    from "./config.js";
import { ValidationError } from "./errors.js";
import { logger }          from "./logger.js";
import { fetchPageContent } from "./content-fetcher.js";
import { parseURL }         from "./utils.js";

// ── Argument parsing ─────────────────────────────────────────────────────────

const CLI_OPTIONS = {
	json: { type: "boolean", short: "j", default: false },
	help: { type: "boolean", short: "h", default: false },
	"max-length": { type: "string", default: String(config.MAX_CONTENT_LENGTH) },
};

let args;
try {
	args = parseArgs({ args: process.argv.slice(2), options: CLI_OPTIONS, allowPositionals: true });
} catch (e) {
	console.error(`Argument error: ${e.message}`);
	process.exit(1);
}

if (args.values.help) {
	console.log(`
Usage: content.js <url> [options]

Options:
  -j, --json          Output result as JSON (includes title, url, method)
  --max-length <n>    Max characters of extracted content (default: ${config.MAX_CONTENT_LENGTH})
  -h, --help          Show this help message

Exit codes:
  0  — Content extracted successfully
  1  — Unrecoverable error (bad URL, config issue)
  2  — Content could not be extracted from this page
  130 — Interrupted (SIGINT)

Examples:
  content.js https://example.com/article
  content.js https://docs.nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick --json
`);
	process.exit(0);
}

const rawUrl = args.positionals[0];

// ── Validate URL ──────────────────────────────────────────────────────────────

if (!rawUrl) {
	console.error("Error: A URL is required.");
	console.error("Usage: content.js <url> [--json] [--max-length <n>]");
	process.exit(1);
}

const { valid, error: urlError } = parseURL(rawUrl);
if (!valid) {
	console.error(`Error: ${urlError}`);
	process.exit(1);
}

const maxLength = parseInt(args.values["max-length"], 10);
if (isNaN(maxLength) || maxLength < 100) {
	console.error("Error: --max-length must be an integer >= 100.");
	process.exit(1);
}

// ── Main ──────────────────────────────────────────────────────────────────────

process.on("SIGINT",  () => { logger.info("Interrupted"); process.exit(130); });
process.on("SIGTERM", () => { logger.info("Terminated");  process.exit(143); });

logger.info("Fetching content", { url: rawUrl });

try {
	const result = await fetchPageContent(rawUrl, { maxLength, retry: true });

	if (!result) {
		console.error("Error: Could not extract readable content from this page.");
		console.error("The page may require JavaScript, be behind a login, or contain no parseable text.");
		process.exit(2);
	}

	if (args.values.json) {
		console.log(JSON.stringify({
			title:   result.title,
			url:     result.url,
			method:  result.method,
			content: result.content,
		}, null, 2));
	} else {
		if (result.title) {
			console.log(`# ${result.title}\n`);
		}
		console.log(result.content);
	}

	process.exit(0);

} catch (err) {
	if (err instanceof ValidationError) {
		console.error(err.message);
		process.exit(1);
	}
	logger.error("Unhandled error", { error: err.message, code: err.code });
	console.error(`Error: ${err.message}`);
	process.exit(1);
}
```

### scripts/errors.js

```javascript
/**
 * @file errors.js
 * @author kelexine <https://github.com/kelexine>
 * @description Structured error hierarchy for typed, contextual error handling.
 */

/**
 * Base error class. All application errors extend this.
 */
export class BraveSearchError extends Error {
	/**
	 * @param {string} message
	 * @param {string} code    - Machine-readable error code
	 * @param {object} context - Arbitrary metadata for diagnostics
	 */
	constructor(message, code = "UNKNOWN_ERROR", context = {}) {
		super(message);
		this.name = this.constructor.name;
		this.code = code;
		this.context = context;
		this.timestamp = new Date().toISOString();
		Error.captureStackTrace?.(this, this.constructor);
	}

	toJSON() {
		return {
			name: this.name,
			code: this.code,
			message: this.message,
			context: this.context,
			timestamp: this.timestamp,
		};
	}
}

/** Thrown when environment variables or CLI arguments are invalid. */
export class ValidationError extends BraveSearchError {
	constructor(message, context = {}) {
		super(message, "VALIDATION_ERROR", context);
	}
}

/** Thrown on network-level failures (DNS, timeout, connection refused). */
export class NetworkError extends BraveSearchError {
	constructor(message, context = {}) {
		super(message, "NETWORK_ERROR", context);
	}
}

/** Thrown when an upstream HTTP API returns a non-success status. */
export class APIError extends BraveSearchError {
	/**
	 * @param {string} message
	 * @param {number} status  - HTTP status code
	 * @param {object} context
	 */
	constructor(message, status, context = {}) {
		super(message, "API_ERROR", { status, ...context });
		this.status = status;
	}
}

/** Thrown specifically on HTTP 429 responses. Carries a retryAfter hint. */
export class RateLimitError extends APIError {
	/**
	 * @param {number|null} retryAfter - Seconds to wait before retrying
	 * @param {object}      context
	 */
	constructor(retryAfter = null, context = {}) {
		super("Rate limit exceeded", 429, context);
		this.code = "RATE_LIMIT_ERROR";
		this.retryAfter = retryAfter;
	}
}

/** Thrown when HTML/Markdown parsing fails. */
export class ParseError extends BraveSearchError {
	constructor(message, context = {}) {
		super(message, "PARSE_ERROR", context);
	}
}

/** Thrown when the circuit breaker is open and requests are blocked. */
export class CircuitBreakerError extends BraveSearchError {
	constructor(context = {}) {
		super("Circuit breaker is OPEN — service temporarily unavailable", "CIRCUIT_BREAKER_OPEN", context);
	}
}
```

### scripts/logger.js

```javascript
/**
 * @file logger.js
 * @author kelexine <https://github.com/kelexine>
 * @description Structured, leveled logger. Writes to stderr to keep stdout
 *              clean for tool output. Supports plain (TTY-colored) and JSON modes.
 */

const LEVELS = Object.freeze({ debug: 0, info: 1, warn: 2, error: 3, silent: 4 });

const ANSI = Object.freeze({
	debug: "\x1b[36m",  // cyan
	info:  "\x1b[32m",  // green
	warn:  "\x1b[33m",  // yellow
	error: "\x1b[31m",  // red
	reset: "\x1b[0m",
	dim:   "\x1b[2m",
	bold:  "\x1b[1m",
});

class Logger {
	/**
	 * @param {object}  opts
	 * @param {string}  opts.level    - Minimum level to emit
	 * @param {boolean} opts.json     - Emit newline-delimited JSON
	 * @param {string}  [opts.prefix] - Optional prefix / child label
	 */
	constructor({ level = "info", json = false, prefix = "" } = {}) {
		this.level  = LEVELS[level] ?? LEVELS.info;
		this.json   = json;
		this.prefix = prefix;
		this.isTTY  = process.stderr.isTTY ?? false;
	}

	_shouldLog(level) {
		return LEVELS[level] >= this.level;
	}

	_format(level, message, meta = {}) {
		const ts = new Date().toISOString();

		if (this.json) {
			const entry = { ts, level, message };
			if (this.prefix) entry.logger = this.prefix;
			if (Object.keys(meta).length) entry.meta = meta;
			return JSON.stringify(entry);
		}

		const c     = this.isTTY ? ANSI[level] : "";
		const reset = this.isTTY ? ANSI.reset   : "";
		const dim   = this.isTTY ? ANSI.dim      : "";
		const tag   = this.prefix ? ` [${this.prefix}]` : "";
		const metaStr = Object.keys(meta).length
			? `  ${dim}${JSON.stringify(meta)}${reset}`
			: "";

		return `${dim}${ts}${reset} ${c}${level.toUpperCase().padEnd(5)}${reset}${tag} ${message}${metaStr}`;
	}

	_emit(level, message, meta = {}) {
		if (!this._shouldLog(level)) return;
		process.stderr.write(this._format(level, message, meta) + "\n");
	}

	debug(message, meta) { this._emit("debug", message, meta); }
	info (message, meta) { this._emit("info",  message, meta); }
	warn (message, meta) { this._emit("warn",  message, meta); }
	error(message, meta) { this._emit("error", message, meta); }

	/** Create a child logger that inherits settings but adds a label. */
	child(prefix) {
		return new Logger({ level: Object.keys(LEVELS).find(k => LEVELS[k] === this.level), json: this.json, prefix });
	}
}

export const logger = new Logger({
	level: process.env.LOG_LEVEL ?? "info",
	json:  process.env.LOG_JSON  === "true",
});
```

### scripts/retry.js

```javascript
/**
 * @file retry.js
 * @author kelexine <https://github.com/kelexine>
 * @description Exponential backoff retry with full jitter, Retry-After header
 *              support, and pluggable retry predicates.
 */
import { RateLimitError } from "./errors.js";
import { logger as rootLogger } from "./logger.js";

const log = rootLogger.child("retry");

/**
 * Execute `fn` with automatic retries on transient failures.
 *
 * @template T
 * @param {(attempt: number) => Promise<T>} fn
 * @param {object}   opts
 * @param {number}   [opts.attempts=3]         - Maximum total attempts
 * @param {number}   [opts.baseDelay=500]       - Base delay for backoff (ms)
 * @param {number}   [opts.maxDelay=30000]      - Max delay cap (ms)
 * @param {Function} [opts.shouldRetry]         - (err, attempt) => boolean
 * @param {string}   [opts.context="operation"] - Label for log messages
 * @returns {Promise<T>}
 */
export async function withRetry(fn, {
	attempts   = 3,
	baseDelay  = 500,
	maxDelay   = 30_000,
	shouldRetry = defaultShouldRetry,
	context    = "operation",
} = {}) {
	let lastError;

	for (let attempt = 1; attempt <= attempts; attempt++) {
		try {
			return await fn(attempt);
		} catch (err) {
			lastError = err;

			const isLast   = attempt === attempts;
			const canRetry = shouldRetry(err, attempt);

			if (isLast || !canRetry) {
				log.debug(`Giving up on ${context}`, { attempt, reason: err.message });
				throw err;
			}

			// Respect Retry-After header for rate-limit errors
			const delay = err instanceof RateLimitError && err.retryAfter != null
				? err.retryAfter * 1000
				: jitteredDelay(attempt, baseDelay, maxDelay);

			log.warn(`Retrying ${context}`, {
				attempt,
				maxAttempts: attempts,
				delayMs:     delay,
				error:       err.message,
			});

			await sleep(delay);
		}
	}

	throw lastError;
}

/**
 * Default retry predicate — retries on network errors, 429, and 5xx.
 * Does NOT retry on 4xx client errors (except 429).
 */
function defaultShouldRetry(err, _attempt) {
	if (err.code === "NETWORK_ERROR") return true;
	if (err.status === 429)           return true;
	if (err.status >= 500)            return true;
	return false;
}

/**
 * Full-jitter exponential delay:
 * random value in [0, min(maxDelay, baseDelay * 2^(attempt-1))]
 * This avoids thundering-herd on simultaneous retries.
 */
function jitteredDelay(attempt, base, max) {
	const ceiling = Math.min(max, base * 2 ** (attempt - 1));
	return Math.floor(Math.random() * ceiling);
}

function sleep(ms) {
	return new Promise((resolve) => setTimeout(resolve, ms));
}
```

### scripts/search.js

```javascript
#!/usr/bin/env node
/**
 * @file search.js
 * @author kelexine <https://github.com/kelexine>
 * @description CLI tool for Brave Search with parallel content extraction,
 *              retry, circuit breaker protection, and structured output.
 */
import { parseArgs }        from "node:util";
import process              from "node:process";
import { requireConfig }    from "./config.js";
import { APIError, RateLimitError, ValidationError } from "./errors.js";
import { logger }           from "./logger.js";
import { withRetry }        from "./retry.js";
import { CircuitBreaker }   from "./circuit-breaker.js";
import { ConcurrencyPool }  from "./concurrency.js";
import { fetchPageContent } from "./content-fetcher.js";
import { stripHtml }        from "./utils.js";

// ── Argument parsing ─────────────────────────────────────────────────────────

const CLI_OPTIONS = {
	content: { type: "boolean", short: "c", default: false },
	n:       { type: "string",  short: "n", default: "5"   },
	json:    { type: "boolean", short: "j", default: false  },
	help:    { type: "boolean", short: "h", default: false  },
};

let args;
try {
	args = parseArgs({ args: process.argv.slice(2), options: CLI_OPTIONS, allowPositionals: true });
} catch (e) {
	console.error(`Argument error: ${e.message}`);
	console.error('Run with --help for usage.');
	process.exit(1);
}

if (args.values.help) {
	console.log(`
Usage: search.js <query> [options]

Options:
  -n <num>         Number of results (1–20, default: 5)
  -c, --content    Fetch and include full page content as Markdown
  -j, --json       Output results as newline-delimited JSON
  -h, --help       Show this help message

Environment variables:
  BRAVE_API_KEY       (required) Brave Search API key
  LOG_LEVEL           debug | info | warn | error | silent  (default: info)
  LOG_JSON            true | false  (default: false)
  CONCURRENCY_LIMIT   Max parallel page fetches  (default: 3)
  FETCH_TIMEOUT_MS    Per-page fetch timeout in ms  (default: 15000)
  SEARCH_TIMEOUT_MS   Brave API timeout in ms  (default: 10000)
  MAX_CONTENT_LENGTH  Max chars of extracted content  (default: 5000)
  MAX_RETRY_ATTEMPTS  Retry attempts on transient errors  (default: 3)

Examples:
  search.js "OpenAI GPT-5 release"
  search.js "Node.js streams" -n 10 --content
  search.js "Rust async" -n 3 --content --json
`);
	process.exit(0);
}

const query = args.positionals.join(" ").trim();

if (!query) {
	console.error("Error: A search query is required.");
	console.error("Usage: search.js <query> [-n <num>] [-c] [-j]");
	process.exit(1);
}

const numResults = parseInt(args.values.n, 10);
if (isNaN(numResults) || numResults < 1 || numResults > 20) {
	console.error("Error: -n must be an integer between 1 and 20.");
	process.exit(1);
}

// ── Config & startup ─────────────────────────────────────────────────────────

let cfg;
try {
	cfg = requireConfig();
} catch (err) {
	if (err instanceof ValidationError) {
		console.error(err.message);
	} else {
		console.error(`Startup error: ${err.message}`);
	}
	process.exit(1);
}

const outputJson  = args.values.json;
const fetchContent = args.values.content;

// Circuit breaker shared for the lifetime of this process
const breaker = new CircuitBreaker({
	name:             "brave-api",
	threshold:        cfg.CB_FAILURE_THRESHOLD,
	resetTimeout:     cfg.CB_RESET_TIMEOUT_MS,
});

// ── Brave API call ────────────────────────────────────────────────────────────

/**
 * @param {string} searchQuery
 * @param {number} count
 * @returns {Promise<Array>}
 */
async function fetchBraveResults(searchQuery, count) {
	return withRetry(
		async () => breaker.call(async () => {
			const url = new URL("https://api.search.brave.com/res/v1/web/search");
			url.searchParams.set("q",     searchQuery);
			url.searchParams.set("count", String(Math.min(count, 20)));

			const response = await fetch(url.toString(), {
				headers: {
					"Accept":              "application/json",
					"Accept-Encoding":     "gzip",
					"X-Subscription-Token": cfg.BRAVE_API_KEY,
				},
				signal: AbortSignal.timeout(cfg.SEARCH_TIMEOUT_MS),
			});

			if (response.status === 429) {
				const retryAfter = parseInt(response.headers.get("Retry-After") ?? "0", 10) || null;
				throw new RateLimitError(retryAfter, { query: searchQuery });
			}

			if (!response.ok) {
				const body = await response.text().catch(() => "");
				throw new APIError(`Brave API error: ${body || response.statusText}`, response.status);
			}

			const data = await response.json();
			return data.web?.results ?? [];
		}),
		{
			attempts:  cfg.MAX_RETRY_ATTEMPTS,
			baseDelay: cfg.RETRY_BASE_DELAY_MS,
			maxDelay:  cfg.RETRY_MAX_DELAY_MS,
			context:   "brave-search",
		},
	);
}

// ── Output helpers ────────────────────────────────────────────────────────────

function printResult(result, index) {
	if (outputJson) {
		console.log(JSON.stringify(result));
		return;
	}

	console.log(`--- Result ${index + 1} ---`);
	console.log(`Title:   ${result.title}`);
	console.log(`URL:     ${result.url}`);
	console.log(`Snippet: ${result.snippet}`);

	if (result.content != null) {
		if (result.content) {
			console.log(`Content:\n${result.content}`);
		} else {
			console.log(`Content: [Could not extract readable content]`);
		}
	}

	console.log("");
}

// ── Main ──────────────────────────────────────────────────────────────────────

process.on("SIGINT",  () => { logger.info("Interrupted"); process.exit(130); });
process.on("SIGTERM", () => { logger.info("Terminated");  process.exit(143); });

try {
	logger.info("Searching", { query, n: numResults, content: fetchContent });

	const raw = await fetchBraveResults(query, numResults);

	if (raw.length === 0) {
		logger.warn("No results found", { query });
		process.exit(0);
	}

	logger.info(`Found ${raw.length} results`);

	// Build base result objects
	const results = raw.slice(0, numResults).map((r) => ({
		title:   stripHtml(r.title       ?? ""),
		url:     r.url                   ?? "",
		snippet: stripHtml(r.description ?? ""),
		...(fetchContent ? { content: null } : {}),
	}));

	// Fetch content in parallel with bounded concurrency
	if (fetchContent) {
		logger.info(`Fetching content for ${results.length} pages`, { concurrency: cfg.CONCURRENCY_LIMIT });

		const contentResults = await ConcurrencyPool.mapSettled(
			results,
			async (result) => fetchPageContent(result.url),
			cfg.CONCURRENCY_LIMIT,
		);

		contentResults.forEach((settled, i) => {
			if (settled.status === "fulfilled" && settled.value) {
				results[i].content = settled.value.content;
			} else {
				results[i].content = "";
			}
		});
	}

	results.forEach(printResult);

} catch (err) {
	if (err instanceof ValidationError) {
		console.error(err.message);
		process.exit(1);
	}
	logger.error("Search failed", { error: err.message, code: err.code });
	console.error(`Error: ${err.message}`);
	process.exit(1);
}
```

### scripts/utils.js

```javascript
/**
 * @file utils.js
 * @author kelexine <https://github.com/kelexine>
 * @description Shared utilities: HTML-to-Markdown conversion and smart content
 *              truncation that preserves paragraph boundaries.
 */
import TurndownService from "turndown";
import { gfm } from "turndown-plugin-gfm";

let _td = null;

/**
 * Lazily initialize and return a configured TurndownService.
 * Shared instance — safe because Turndown has no mutable request state.
 */
function getTurndown() {
	if (_td) return _td;

	_td = new TurndownService({
		headingStyle:     "atx",
		codeBlockStyle:   "fenced",
		hr:               "---",
		bulletListMarker: "-",
	});

	_td.use(gfm);

	// Drop empty anchor tags produced by icon fonts / decorative links
	_td.addRule("removeEmptyAnchors", {
		filter:      (node) => node.nodeName === "A" && !node.textContent?.trim(),
		replacement: () => "",
	});

	// Collapse data-URI images — they bloat output and carry no textual value
	_td.addRule("removeDataUriImages", {
		filter: (node) =>
			node.nodeName === "IMG" &&
			(node.getAttribute("src") ?? "").startsWith("data:"),
		replacement: () => "",
	});

	return _td;
}

/**
 * Convert an HTML fragment to GitHub-Flavored Markdown.
 * @param {string} html
 * @returns {string}
 */
export function htmlToMarkdown(html) {
	if (!html?.trim()) return "";

	return getTurndown()
		.turndown(html)
		// Remove orphaned empty markdown links left by icon or image-only anchors
		.replace(/\[\\?\[\s*\\?\]\]\([^)]*\)/g, "")
		// Collapse 3+ blank lines to 2
		.replace(/\n{3,}/g, "\n\n")
		.trim();
}

/**
 * Truncate `text` to at most `maxChars` characters, snapping to the nearest
 * paragraph boundary. Appends a truncation indicator when cut.
 *
 * Strategy (in order of preference):
 *   1. If text fits, return as-is.
 *   2. Snap to last double-newline (paragraph break) within the window.
 *   3. Snap to last sentence-ending punctuation (.!?) followed by whitespace.
 *   4. Snap to last word boundary.
 *   5. Hard-cut at maxChars.
 *
 * @param {string} text
 * @param {number} maxChars
 * @returns {string}
 */
export function smartTruncate(text, maxChars) {
	if (!text || text.length <= maxChars) return text;

	const window = text.slice(0, maxChars);
	const minCut = Math.floor(maxChars * 0.5); // Never cut below 50% of budget

	// 1. Paragraph boundary
	const paraBreak = window.lastIndexOf("\n\n");
	if (paraBreak >= minCut) {
		return window.slice(0, paraBreak).trimEnd() + "\n\n\u2026"; // …
	}

	// 2. Sentence boundary — scan backwards
	for (let i = window.length - 1; i >= minCut; i--) {
		const ch   = window[i];
		const next = window[i + 1];
		if ((ch === "." || ch === "!" || ch === "?") && (!next || /\s/.test(next))) {
			return window.slice(0, i + 1).trimEnd() + " \u2026";
		}
	}

	// 3. Word boundary
	const lastSpace = window.lastIndexOf(" ");
	if (lastSpace >= minCut) {
		return window.slice(0, lastSpace).trimEnd() + " \u2026";
	}

	// 4. Hard cut
	return window.trimEnd() + " \u2026";
}

/**
 * Strip HTML tags and decode common HTML entities from a string.
 * Used to sanitize Brave API snippets/titles which contain inline markup
 * (e.g. <strong> for query-match highlighting) and encoded characters.
 *
 * @param {string} html
 * @returns {string}
 */
export function stripHtml(html) {
	if (!html) return "";
	return html
		.replace(/<[^>]+>/g, "")           // Remove all HTML tags
		.replace(/&amp;/g,   "&")
		.replace(/&lt;/g,    "<")
		.replace(/&gt;/g,    ">")
		.replace(/&quot;/g,  '"')
		.replace(/&#39;/g,   "'")
		.replace(/&nbsp;/g,  " ")
		.replace(/&#(\d+);/g, (_, code) => String.fromCharCode(Number(code)))
		.replace(/\s+/g, " ")
		.trim();
}

/**
 * Validate that a string is a fully-qualified HTTP/HTTPS URL.
 * @param {string} input
 * @returns {{ valid: boolean; url?: URL; error?: string }}
 */
export function parseURL(input) {
	if (!input?.trim()) {
		return { valid: false, error: "URL must not be empty" };
	}
	try {
		const url = new URL(input);
		if (url.protocol !== "http:" && url.protocol !== "https:") {
			return { valid: false, error: `Unsupported protocol: "${url.protocol}". Only http and https are allowed.` };
		}
		return { valid: true, url };
	} catch {
		return { valid: false, error: `"${input}" is not a valid URL. Hint: include the scheme, e.g. https://example.com` };
	}
}
```

