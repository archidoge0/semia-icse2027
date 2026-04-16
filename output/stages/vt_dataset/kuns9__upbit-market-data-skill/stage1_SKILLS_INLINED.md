# Upbit Market Data Skill

A CLI-based OpenClaw skill that fetches quotation/market data from the Upbit Open API.

This skill is designed to be executed via **OpenClaw `exec`** (run-once). It supports:
- Trading pair (market) list
- Candles (second/minute/day/week/month/year)
- Recent trades
- Tickers (by trading pairs / by quote currency)
- Orderbooks
- Watchlist tickers (from config)

All responses are JSON:
- Success → stdout: `{ "ok": true, "result": ... }`
- Error   → stderr: `{ "ok": false, "error": { ... } }` and exit code `1`

---

## Requirements

- Node.js **18+** (uses built-in `fetch`)
- NPM

---

## Installation

```bash
npm install
```

---

## Configuration (JSON)

Create `config/config.json`.

Example:

```json
{
  "upbit": {
    "baseUrl": "https://api.upbit.com",
    "accessKey": "",
    "secretKey": ""
  },
  "watchlist": ["KRW-BTC", "KRW-ETH", "KRW-SOL"]
}
```

### Config path override

Default path:
- `config/config.json`

Override at runtime:

```bash
node skill.js tickers --markets=KRW-BTC --config=./config/config.json
```

---

## CLI Grammar

General format:

```bash
node skill.js <command> [subcommand] [--option=value]
```

Rules:
1. `<command>` is required.
2. `[subcommand]` is optional and **MUST NOT** start with `--`.
3. Options must be provided as `--key=value` or `--key value`.
4. Outputs are always JSON.

---

## STRICT MODE (Recommended for OpenClaw)

OpenClaw/LLM agents may reorder arguments when generating CLI calls. To prevent confusion, enable **strict mode**.

### Enable strict mode

Add `--strict=true` to the command:

```bash
node skill.js tickers --markets=KRW-BTC,KRW-ETH --strict=true
```

### Strict mode rules (hard requirements)

When `--strict=true`:

1. Candle type **MUST** appear immediately after `candles`:
   - ✅ `node skill.js candles minutes --market=KRW-ETH --unit=5 --strict=true`
   - ❌ `node skill.js candles --market=KRW-ETH minutes --unit=5 --strict=true`
2. Candle type **MUST NOT** be passed as an option (do not use `--type=` in strict mode).
3. For non-candles commands, `subcommand` must be omitted.
4. Any unexpected positional arguments (extra words not starting with `--`) will cause an error.

Why strict mode helps:
- It forces a single canonical command shape, making it far harder for OpenClaw/LLM to generate ambiguous or reordered invocations.

---

## Commands

### 1) List trading pairs (markets)

```bash
node skill.js pairs --details=true --strict=true
```

---

### 2) Candles (CRITICAL STRUCTURE)

Candles require a **candle type immediately after `candles`**.

#### Canonical structure

```bash
node skill.js candles <type> --market=<MARKET> [options]
```

Where `<type>` MUST be one of:
- `seconds`
- `minutes`
- `days`
- `weeks`
- `months`
- `years`

⚠️ `<type>` is NOT passed as `--unit`.  
⚠️ `<type>` must appear immediately after `candles`.

#### Minutes candles (5-minute example)

```bash
node skill.js candles minutes --market=KRW-ETH --unit=5 --count=100 --strict=true
```

Allowed minute units:
`1, 3, 5, 10, 15, 30, 60, 240`

#### Other candles

```bash
node skill.js candles seconds --market=KRW-BTC --count=200 --strict=true
node skill.js candles days    --market=KRW-BTC --count=50  --strict=true
node skill.js candles weeks   --market=KRW-BTC --count=30  --strict=true
node skill.js candles months  --market=KRW-BTC --count=12  --strict=true
node skill.js candles years   --market=KRW-BTC --count=5   --strict=true
```

#### Incorrect examples (DO NOT USE)

```bash
# ❌ type passed as option
node skill.js candles --unit=minutes --market=KRW-ETH

# ❌ type after options
node skill.js candles --market=KRW-ETH minutes --unit=5
```

---

### 3) Recent trades

```bash
node skill.js trades --market=KRW-BTC --count=50 --strict=true
```

---

### 4) Tickers by trading pairs

```bash
node skill.js tickers --markets=KRW-BTC,KRW-ETH,KRW-SOL --strict=true
```

---

### 5) Tickers by quote currency

```bash
node skill.js quote-tickers --quote=KRW,BTC --strict=true
```

---

### 6) Orderbooks

```bash
node skill.js orderbook --markets=KRW-BTC --level=100000 --count=15 --strict=true
```

---

### 7) Watchlist tickers (from config)

```bash
node skill.js watchlist --strict=true
```

---

## Error handling & rate limits

Upbit may respond with:
- 429: Too Many Requests
- 418: Request blocked
- 400: Bad request

The skill passes Upbit error payloads (when present) under `error.upbit`.

Reference:
https://docs.upbit.com/kr/reference/rest-api-guide

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kuns9",
  "slug": "upbit-market-data-skill",
  "displayName": "UPBIT market data get skill",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771110156756,
    "commit": "https://github.com/openclaw/skills/commit/143f73a39a2c202d5b8f92aee2ad3c24141bbd73"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "upbit-market-data-skill",
  "version": "1.0.1",
  "private": true,
  "type": "commonjs",
  "main": "skill.js",
  "scripts": {
    "start": "node skill.js"
  },
  "dependencies": {
    "jsonwebtoken": "^9.0.2",
    "uuid": "^10.0.0"
  }
}
```

### skill.js

```javascript
#!/usr/bin/env node

const { parseArgs } = require("./src/utils/args");
const { upbit } = require("./src/upbit/endpoints");
const { UpbitError } = require("./src/upbit/errors");
const { loadConfig } = require("./src/config");

function isStrict(options) {
  return options.strict === "true" || options.strict === true;
}

function assertNoExtraPositionals(options) {
  if (Array.isArray(options._) && options._.length > 0) {
    throw new UpbitError("Unexpected positional arguments in strict mode", { extra: options._ });
  }
}

function resolveCandleType(subcommand, options, strict) {
  if (strict) {
    if (!subcommand || String(subcommand).startsWith("--")) {
      throw new UpbitError("Missing candle type: seconds|minutes|days|weeks|months|years");
    }
    if (options.type) {
      throw new UpbitError("Do not use --type in strict mode. Use: candles <type> ...");
    }
    return String(subcommand);
  }

  return (
    (subcommand && !String(subcommand).startsWith("--") ? String(subcommand) : undefined) ||
    (options.type ? String(options.type) : undefined) ||
    (Array.isArray(options._) ? options._.find((x) => typeof x === "string" && !x.startsWith("--")) : undefined)
  );
}

async function main() {
  const { command, subcommand, options } = parseArgs(process.argv.slice(2));
  const strict = isStrict(options);

  if (options.config) {
    process.env.UPBIT_SKILL_CONFIG = String(options.config);
  }

  try {
    if (!command) throw new UpbitError("No command provided");

    let result;

    switch (command) {
      case "pairs": {
        if (strict) assertNoExtraPositionals(options);
        result = await upbit.listTradingPairs({
          is_details: options.details === "true" || options.details === true
        });
        break;
      }

      case "candles": {
        const type = resolveCandleType(subcommand, options, strict);
        if (!type) throw new UpbitError("Missing candle type: seconds|minutes|days|weeks|months|years");
        if (strict) assertNoExtraPositionals(options);
        result = await upbit.listCandles(type, options);
        break;
      }

      case "trades": {
        if (strict) assertNoExtraPositionals(options);
        result = await upbit.recentTrades({
          market: options.market,
          count: options.count,
          to: options.to,
          cursor: options.cursor,
          daysAgo: options.daysAgo
        });
        break;
      }

      case "tickers": {
        if (strict) assertNoExtraPositionals(options);
        result = await upbit.tickersByPairs({ markets: options.markets });
        break;
      }

      case "quote-tickers": {
        if (strict) assertNoExtraPositionals(options);
        result = await upbit.tickersByMarket({ quote: options.quote });
        break;
      }

      case "orderbook": {
        if (strict) assertNoExtraPositionals(options);
        result = await upbit.orderbooks({
          markets: options.markets,
          level: options.level,
          count: options.count
        });
        break;
      }

      case "watchlist": {
        if (strict) assertNoExtraPositionals(options);
        const cfg = loadConfig();
        const markets = Array.isArray(cfg.watchlist) ? cfg.watchlist.join(",") : "";
        if (!markets) throw new UpbitError("watchlist is empty in config");
        result = await upbit.tickersByPairs({ markets });
        break;
      }

      default:
        throw new UpbitError(
          `Unknown command: ${command}\n` +
            `Try:\n` +
            `  pairs --details=true --strict=true\n` +
            `  candles minutes --market=KRW-ETH --unit=5 --count=100 --strict=true\n` +
            `  trades --market=KRW-BTC --count=50 --strict=true\n` +
            `  tickers --markets=KRW-BTC,KRW-ETH --strict=true\n` +
            `  quote-tickers --quote=KRW,BTC --strict=true\n` +
            `  orderbook --markets=KRW-BTC --level=100000 --count=15 --strict=true\n` +
            `  watchlist --strict=true\n`
        );
    }

    process.stdout.write(JSON.stringify({ ok: true, result }, null, 2) + "\\n");
  } catch (err) {
    const e = UpbitError.from(err);
    process.stderr.write(JSON.stringify({ ok: false, error: e.toJSON() }, null, 2) + "\\n");
    process.exit(1);
  }
}

main();

```

### src/config.js

```javascript
const fs = require("fs");
const path = require("path");
const { UpbitError } = require("./upbit/errors");

const DEFAULT_PATH = path.join(__dirname, "..", "config", "config.json");

let cachedConfig = null;

function loadConfig() {
  if (cachedConfig) return cachedConfig;

  const configPath = process.env.UPBIT_SKILL_CONFIG
    ? path.resolve(process.env.UPBIT_SKILL_CONFIG)
    : DEFAULT_PATH;

  if (!fs.existsSync(configPath)) {
    throw new UpbitError(`Config file not found: ${configPath}`);
  }

  const raw = fs.readFileSync(configPath, "utf8");
  try {
    cachedConfig = JSON.parse(raw);
  } catch (err) {
    throw new UpbitError("Invalid JSON format in config file", { configPath });
  }

  return cachedConfig;
}

module.exports = { loadConfig };

```

### src/upbit/auth.js

```javascript
const crypto = require("crypto");
const jwt = require("jsonwebtoken");
const { v4: uuidv4 } = require("uuid");
const { loadConfig } = require("../config");
const { UpbitError } = require("./errors");

/**
 * Upbit JWT auth reference:
 * https://docs.upbit.com/kr/reference/auth
 */
function createJwt({ queryString = "" } = {}) {
  const cfg = loadConfig();
  const accessKey = cfg?.upbit?.accessKey;
  const secretKey = cfg?.upbit?.secretKey;

  if (!accessKey || !secretKey) {
    throw new UpbitError("Missing upbit.accessKey / upbit.secretKey in config");
  }

  const payload = {
    access_key: accessKey,
    nonce: uuidv4()
  };

  if (queryString) {
    const queryHash = crypto.createHash("sha512").update(queryString, "utf8").digest("hex");
    payload.query_hash = queryHash;
    payload.query_hash_alg = "SHA512";
  }

  return jwt.sign(payload, secretKey, { algorithm: "HS512" });
}

module.exports = { createJwt };

```

### src/upbit/client.js

```javascript
const { loadConfig } = require("../config");
const { UpbitError } = require("./errors");
const { createJwt } = require("./auth");

function buildQuery(params = {}) {
  const esc = encodeURIComponent;
  const items = [];

  for (const [k, v] of Object.entries(params)) {
    if (v === undefined || v === null || v === "") continue;
    items.push(`${esc(k)}=${esc(String(v))}`);
  }

  return items.join("&");
}

async function request({ method = "GET", path, query, authRequired = false }) {
  const cfg = loadConfig();
  const baseUrl = cfg?.upbit?.baseUrl || "https://api.upbit.com";

  const qs = buildQuery(query);
  const url = `${baseUrl}${path}${qs ? `?${qs}` : ""}`;

  const headers = { Accept: "application/json" };

  if (authRequired) {
    const token = createJwt({ queryString: qs });
    headers["Authorization"] = `Bearer ${token}`;
  }

  const res = await fetch(url, { method, headers });
  const text = await res.text();

  let data = null;
  try {
    data = text ? JSON.parse(text) : null;
  } catch {
    data = { raw: text };
  }

  if (!res.ok) {
    const upbitErr = data?.error;
    throw new UpbitError(`HTTP ${res.status}`, { status: res.status, upbit: upbitErr || data, url });
  }

  return data;
}

module.exports = { request };

```

### src/upbit/endpoints.js

```javascript
const { request } = require("./client");
const { UpbitError } = require("./errors");

function requireOpt(name, v) {
  if (v === undefined || v === null || v === "") throw new UpbitError(`Missing required option: --${name}`);
}

const upbit = {
  async listTradingPairs({ is_details = false } = {}) {
    return request({
      path: "/v1/market/all",
      query: { is_details }
    });
  },

  async listCandles(type, opts = {}) {
    const market = opts.market;
    requireOpt("market", market);

    const count = opts.count ?? 200;
    const to = opts.to;

    let path = "";
    const query = { market, count, to };

    switch (type) {
      case "seconds":
        path = "/v1/candles/seconds";
        break;

      case "minutes": {
        const unit = Number(opts.unit ?? 1);
        const allowed = new Set([1, 3, 5, 10, 15, 30, 60, 240]);
        if (!allowed.has(unit)) throw new UpbitError("Invalid --unit for minutes. Allowed: 1,3,5,10,15,30,60,240");
        path = `/v1/candles/minutes/${unit}`;
        break;
      }

      case "days":
        path = "/v1/candles/days";
        if (opts.converting_price_unit) query.converting_price_unit = opts.converting_price_unit;
        break;

      case "weeks":
        path = "/v1/candles/weeks";
        break;

      case "months":
        path = "/v1/candles/months";
        break;

      case "years":
        path = "/v1/candles/years";
        break;

      default:
        throw new UpbitError(`Unknown candle type: ${type}`);
    }

    return request({ path, query });
  },

  async recentTrades({ market, count = 50, to, cursor, daysAgo } = {}) {
    requireOpt("market", market);
    return request({
      path: "/v1/trades/ticks",
      query: { market, count, to, cursor, daysAgo }
    });
  },

  async tickersByPairs({ markets } = {}) {
    requireOpt("markets", markets);
    return request({
      path: "/v1/ticker",
      query: { markets }
    });
  },

  async tickersByMarket({ quote } = {}) {
    requireOpt("quote", quote);
    return request({
      path: "/v1/ticker/all",
      query: { quote_currencies: quote }
    });
  },

  async orderbooks({ markets, level, count } = {}) {
    requireOpt("markets", markets);
    return request({
      path: "/v1/orderbook",
      query: { markets, level, count }
    });
  }
};

module.exports = { upbit };

```

### src/upbit/errors.js

```javascript
class UpbitError extends Error {
  constructor(message, extra = {}) {
    super(message);
    this.name = "UpbitError";
    this.extra = extra;
  }

  toJSON() {
    return { name: this.name, message: this.message, ...this.extra };
  }

  static from(err) {
    if (err instanceof UpbitError) return err;
    return new UpbitError(err?.message || "Unknown error", { raw: String(err) });
  }
}

module.exports = { UpbitError };

```

### src/utils/args.js

```javascript
function parseArgs(argv) {
  if (!argv || argv.length === 0) {
    return { command: undefined, subcommand: undefined, options: {} };
  }

  const command = argv[0];

  let subcommand;
  let restStartIndex = 1;

  // subcommand is only valid if it does NOT start with "--"
  if (argv[1] && !argv[1].startsWith("--")) {
    subcommand = argv[1];
    restStartIndex = 2;
  }

  const rest = argv.slice(restStartIndex);
  const options = { _: [] };

  for (let i = 0; i < rest.length; i++) {
    const item = rest[i];

    if (!item.startsWith("--")) {
      options._.push(item);
      continue;
    }

    const eq = item.indexOf("=");
    if (eq !== -1) {
      const key = item.slice(2, eq);
      const value = item.slice(eq + 1);
      options[key] = value;
      continue;
    }

    const key = item.slice(2);
    const next = rest[i + 1];

    if (next && !next.startsWith("--")) {
      options[key] = next;
      i++;
    } else {
      options[key] = true;
    }
  }

  return { command, subcommand, options };
}

module.exports = { parseArgs };

```

