---
name: trading-upbit-skill
description: Upbit automated trading (aggressive breakout) with cron-friendly run-once commands, TopVolume monitoring, and percent-based budget splitting.
user-invocable: true
metadata: {"version":"13.1.0","author":"Kuns9","type":"automated-trading","openclaw":{"requires":{"bins":["node"],"env":["UPBIT_ACCESS_KEY","UPBIT_SECRET_KEY"]},"primaryEnv":"UPBIT_ACCESS_KEY"}}
---

# trading-upbit-skill

Upbit automated trading skill for OpenClaw and local execution.


## What to consider before installing (Security)

This skill implements an automated Upbit trading bot and requires Upbit API keys. Before installing or handing over production keys:

1) **Inspect critical files**:
   - `scripts/execution/upbitClient.js` (Upbit HTTP client)
   - `scripts/config/index.js` (config + secrets loading)
   - `skill.js` (CLI entrypoint)

2) **Run in dry-run mode first**:
   - Set `execution.dryRun=true`
   - Run `node skill.js smoke_test`, `node skill.js monitor_once`, `node skill.js worker_once`

3) **Use the platform secret store**:
   - Provide keys via environment variables (OpenClaw Skills Config / secret store):
     - `UPBIT_OPEN_API_ACCESS_KEY`
     - `UPBIT_OPEN_API_SECRET_KEY`
   - Avoid storing secrets in `config.json`.

4) **Limit key permissions during testing**:
   - Use minimal funds / a test account where possible.
   - Monitor your Upbit account activity closely.

5) **Quick self-check**:
   - Run `node skill.js security_check` to scan the repository for hard-coded external URLs (allowlist: `api.upbit.com`).

Security notes:
- This skill **does not include telemetry** and **does not upload data** by design.
- The Upbit API base URL is **allowlisted** to `https://api.upbit.com/v1` and redirects are disabled.

## What it does

- Monitors markets (watchlist + optional TopVolume)
- Generates BUY/SELL events in `resources/events.json`
- Processes events in a worker (places orders or dry-run), and persists positions in `resources/positions.json`
- Designed for **cron**: `monitor_once` and `worker_once` are **run-once** commands

## Commands

### monitor_once
Run one monitoring cycle, enqueue events.

- `node skill.js monitor_once`

### worker_once
Process pending events (BUY/SELL), update positions.

- `node skill.js worker_once`

### smoke_test
Validate config and public endpoints (no trading).

- `node skill.js smoke_test`

## Budget Policy (v13)

Order sizing can be set to a **percentage of available KRW**, split equally across multiple buys in the same worker run.

```json
{
  "trading": {
    "budgetPolicy": {
      "mode": "balance_pct_split",
      "pct": 0.3,
      "reserveKRW": 0,
      "minOrderKRW": 5000,
      "roundToKRW": 1000
    }
  }
}
```

Behavior:
- totalBudget = floor((availableKRW - reserveKRW) * pct)
- if there are N BUY_SIGNALs pending, perOrderKRW = floor(totalBudget / N) rounded down to `roundToKRW`

## Cron (recommended)

Monitor (every 5 minutes):
- `cd <skillRoot> && node skill.js monitor_once`

Worker (every 1 minute):
- `cd <skillRoot> && node skill.js worker_once`

## Files

Required:
- `config.json` (do not commit)

Auto-created:
- `resources/events.json`
- `resources/positions.json`
- `resources/topVolumeCache.json`
- `resources/nearCounter.json`
- `resources/heartbeat.json`

Testing utilities:
- `scripts/tests/*` (see README_TESTING.md)

## [Additional Markdown]

### README.md

# trading-upbit-skill (v13)

Upbit automated trading skill designed for OpenClaw cron operation.


## What to consider before installing (Security)

This skill implements an automated Upbit trading bot and requires Upbit API keys. Before installing or handing over production keys:

1) **Inspect critical files**:
   - `scripts/execution/upbitClient.js` (Upbit HTTP client)
   - `scripts/config/index.js` (config + secrets loading)
   - `skill.js` (CLI entrypoint)

2) **Run in dry-run mode first**:
   - Set `execution.dryRun=true`
   - Run `node skill.js smoke_test`, `node skill.js monitor_once`, `node skill.js worker_once`

3) **Use the platform secret store**:
   - Provide keys via environment variables (OpenClaw Skills Config / secret store):
     - `UPBIT_OPEN_API_ACCESS_KEY`
     - `UPBIT_OPEN_API_SECRET_KEY`
   - Avoid storing secrets in `config.json`.

4) **Limit key permissions during testing**:
   - Use minimal funds / a test account where possible.
   - Monitor your Upbit account activity closely.

5) **Quick self-check**:
   - Run `node skill.js security_check` to scan the repository for hard-coded external URLs (allowlist: `api.upbit.com`).

Security notes:
- This skill **does not include telemetry** and **does not upload data** by design.
- The Upbit API base URL is **allowlisted** to `https://api.upbit.com/v1` and redirects are disabled.

## Install

```bash
cd /Users/sgyeo/.openclaw/workspace/skills/trading-upbit-skill
npm install
```

## Configure

## Credentials (ClawHub / OpenClaw)

This skill needs Upbit API credentials.

### Option A (recommended): OpenClaw skills-config env
Inject secrets via OpenClaw Skills Config so you don't store keys in files.

Edit `~/.openclaw/openclaw.json` (JSON5) and add:

```json5
{
  skills: {
    entries: {
      "trading-upbit-skill": {
        env: {
          UPBIT_ACCESS_KEY: "YOUR_UPBIT_ACCESS_KEY",
          UPBIT_SECRET_KEY: "YOUR_UPBIT_SECRET_KEY"
        }
      }
    }
  }
}
```

### Option B (local dev): config.json
You can also put keys in `config.json`:

```json
{
  "upbit": {
    "accessKey": "YOUR_UPBIT_ACCESS_KEY",
    "secretKey": "YOUR_UPBIT_SECRET_KEY"
  }
}
```

**Never commit or upload `config.json`.** It is included in `.gitignore` by default.


Create `config.json` in the skill root (DO NOT COMMIT). Start from `config.example.json`.

### Recommended config (budget % + split)

```json
{
  "upbit": {
    "accessKey": "YOUR_UPBIT_ACCESS_KEY",
    "secretKey": "YOUR_UPBIT_SECRET_KEY"
  },
  "trading": {
    "watchlist": ["KRW-BTC", "KRW-ETH", "KRW-SOL"],
    "monitorHoldings": true,
    "topVolume": {
      "enabled": true,
      "quote": "KRW",
      "topN": 10,
      "metric": "acc_trade_price_24h",
      "refreshMs": 900000
    },
    "excludeMarkets": ["KRW-USDT"],
    "budgetPolicy": {
      "mode": "balance_pct_split",
      "pct": 0.3,
      "reserveKRW": 0,
      "minOrderKRW": 5000,
      "roundToKRW": 1000
    },
    "aggressive": {
      "enabled": true,
      "entryNearThreshold": 0.99,
      "momentumCandles": 3,
      "momentumBullMin": 2,
      "takeProfitHard": 0.03,
      "trailingActivateAt": 0.01,
      "trailingStop": 0.01,
      "stopLoss": -0.02
    },
    "maxPositions": 5
  },
  "execution": {
    "dryRun": true
  },
  "logging": { "level": "info" }
}
```

## Run locally

```bash
node skill.js smoke_test
node skill.js monitor_once
node skill.js worker_once
```

## OpenClaw Cron (recommended)

Monitor (5m):
```bash
openclaw cron add   --name "Upbit Monitor 5m"   --cron "*/5 * * * *"   --tz "Asia/Seoul"   --session isolated   --command "cd /Users/sgyeo/.openclaw/workspace/skills/trading-upbit-skill && node skill.js monitor_once"   --delivery none
```

Worker (1m):
```bash
openclaw cron add   --name "Upbit Worker 1m"   --cron "* * * * *"   --tz "Asia/Seoul"   --session isolated   --command "cd /Users/sgyeo/.openclaw/workspace/skills/trading-upbit-skill && node skill.js worker_once"   --delivery none
```

## Testing synthetic BUY/SELL

See `README_TESTING.md`.

Quick test:
```bash
node scripts/tests/inject_buy_signal.js --market KRW-XRP --budget 10000 --price 2330 --target 2310 --ratio 1.008 --breakout true --near false --momentum true
node scripts/tests/run_worker_once.js
```

## Risk notice

This code can place real orders on Upbit. Use at your own risk.
Test with `execution.dryRun=true` first.

### SECURITY.md

# Security

See README.md section "What to consider before installing (Security)".


## [Inlined Source Files]

### .gitignore

```
# secrets
config.json
.env

# node
node_modules
npm-debug.log*
yarn-debug.log*
yarn-error.log*
```

### _meta.json

```json
{
  "owner": "kuns9",
  "slug": "trading-upbit-skill",
  "displayName": "Trading upbit skill",
  "latest": {
    "version": "1.0.14",
    "publishedAt": 1771164868264,
    "commit": "https://github.com/openclaw/skills/commit/6252babaa24fb85cbe8c53aad8962a822b94d7dc"
  },
  "history": [
    {
      "version": "1.0.12",
      "publishedAt": 1771159968983,
      "commit": "https://github.com/openclaw/skills/commit/0d144bab130075fd90368e4e60870b98479d71b1"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771081723508,
      "commit": "https://github.com/openclaw/skills/commit/4af7a066af25b0b0d05a4a19a51759c9fa812a54"
    }
  ]
}
```

### config.example.json

```json
{
  "upbit": {},
  "trading": {
    "watchlist": [
      "KRW-BTC",
      "KRW-ETH",
      "KRW-SOL"
    ],
    "monitorHoldings": true,
    "scanUniverse": "watchlist",
    "excludeMarkets": [
      "KRW-USDT"
    ],
    "topVolume": {
      "enabled": true,
      "quote": "KRW",
      "topN": 10,
      "metric": "acc_trade_price_24h",
      "refreshMs": 900000
    },
    "volatilityBreakout": {
      "k": 0.5
    },
    "breakoutNearThreshold": 0.98,
    "emitWatchEvents": false,
    "maxPositions": 5,
    "aggressive": {
      "enabled": true,
      "entryNearThreshold": 0.99,
      "momentumCandles": 3,
      "momentumBullMin": 2,
      "pressure": {
        "enabled": true,
        "candleUnitMinutes": 5,
        "candles": 5,
        "buyMin": 2,
        "sellMin": 3,
        "sellReduceRatio": 0.5,
        "sellReduceMinKrw": 5000,
        "entryMode": "filter",
        "requireOneHourBull": true
      },
      "takeProfitHard": 0.03,
      "trailingActivateAt": 0.01,
      "trailingStop": 0.01,
      "stopLoss": -0.02,
      "reentryCooldownMinutes": 30
    },
    "budgetPolicy": {
      "mode": "balance_pct_split",
      "pct": 0.3,
      "reserveKRW": 0,
      "minOrderKRW": 5000,
      "roundToKRW": 1000
    },
    "eventDedupe": {
      "ttlMs": 3600000,
      "byType": {
        "BUY_SIGNAL": 600000,
        "STOPLOSS_HIT": 300000,
        "TARGET_HIT": 300000,
        "TRAILING_STOP_HIT": 180000,
        "TAKEPROFIT_HARD": 300000,
        "SELL_PRESSURE_HIT": 300000,
        "WATCH_CANDIDATE": 600000
      }
    }
  },
  "execution": {
    "dryRun": true
  },
  "logging": {
    "level": "info"
  }
}
```

### package.json

```json
{
  "name": "trading-upbit-skill",
  "version": "13.1.0",
  "description": "",
  "main": "skill.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1",
    "smoke": "node skill.js smoke_test",
    "monitor:once": "node skill.js monitor_once",
    "worker:once": "node skill.js worker_once"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "type": "commonjs",
  "dependencies": {
    "axios": "^1.13.5",
    "jsonwebtoken": "^9.0.3",
    "uuid": "^13.0.0"
  },
  "bin": {
    "trading-upbit-skill": "skill.js"
  }
}
```

### scripts/config/index.js

```javascript
const fs = require('fs');
const path = require('path');

function readJson(filePath) {
  const raw = fs.readFileSync(filePath, 'utf8');
  return JSON.parse(raw);
}

function assertString(name, v) {
  if (typeof v !== 'string' || v.trim().length === 0) {
    throw new Error(`Invalid config: ${name} must be a non-empty string`);
  }
}

function assertNumber(name, v) {
  if (typeof v !== 'number' || Number.isNaN(v)) {
    throw new Error(`Invalid config: ${name} must be a number`);
  }
}

function assertArray(name, v) {
  if (!Array.isArray(v)) {
    throw new Error(`Invalid config: ${name} must be an array`);
  }
}

function assertBoolean(name, v) {
  if (typeof v !== 'boolean') {
    throw new Error(`Invalid config: ${name} must be a boolean`);
  }
}

function parseWatchlistEnv(v) {
  if (!v || typeof v !== 'string') return null;
  const list = v.split(',').map(s => s.trim()).filter(Boolean);
  return list.length ? list : null;
}

/**
 * loadConfig
 *
 * ClawHub/OpenClaw friendly:
 * - Secrets should NOT be stored in config.json.
 * - Reads Upbit keys from environment variables first:
 *   UPBIT_OPEN_API_ACCESS_KEY / UPBIT_OPEN_API_SECRET_KEY
 * - config.json is optional; if missing, we fall back to config.example.json for defaults.
 */
function loadConfig() {
  const projectRoot = path.resolve(__dirname, '..', '..');
  const cfgPath = path.join(projectRoot, 'config.json');
  const examplePath = path.join(projectRoot, 'config.example.json');

  /** base config without secrets */
  let cfg = {};
  if (fs.existsSync(cfgPath)) {
    cfg = readJson(cfgPath);
  } else if (fs.existsSync(examplePath)) {
    cfg = readJson(examplePath);
  }

  cfg.upbit = cfg.upbit || {};
  cfg.trading = cfg.trading || {};
  cfg.execution = cfg.execution || {};
  cfg.logging = cfg.logging || {};
  cfg.aggressive = cfg.aggressive || {};

  // ---- Secrets (ENV first) ----
  const envAccessKey = process.env.UPBIT_OPEN_API_ACCESS_KEY || process.env.UPBIT_ACCESS_KEY;
  const envSecretKey = process.env.UPBIT_OPEN_API_SECRET_KEY || process.env.UPBIT_SECRET_KEY;

  if (envAccessKey) cfg.upbit.accessKey = envAccessKey;
  if (envSecretKey) cfg.upbit.secretKey = envSecretKey;

  // If still missing, give a very explicit error message (ClawHub warning mitigation)
  if (!cfg?.upbit?.accessKey || !cfg?.upbit?.secretKey) {
    const hint = `Missing Upbit API credentials. Set environment variables:
  - UPBIT_OPEN_API_ACCESS_KEY
  - UPBIT_OPEN_API_SECRET_KEY
(Recommended: store secrets in OpenClaw Skills Config / secret store, not in config.json.)`;
    throw new Error(hint);
  }

  assertString('upbit.accessKey', cfg.upbit.accessKey);
  assertString('upbit.secretKey', cfg.upbit.secretKey);

  // ---- Defaults / non-secret settings ----
  // WATCHLIST env overrides config
  const wlEnv = parseWatchlistEnv(process.env.WATCHLIST);
  cfg.trading.watchlist = wlEnv || cfg.trading.watchlist || ['KRW-BTC', 'KRW-ETH', 'KRW-SOL'];
  assertArray('trading.watchlist', cfg.trading.watchlist);

  cfg.trading.scanIntervalMs = cfg.trading.scanIntervalMs ?? 300000;
  cfg.trading.priceCheckIntervalMs = cfg.trading.priceCheckIntervalMs ?? 10000;
  assertNumber('trading.scanIntervalMs', cfg.trading.scanIntervalMs);
  assertNumber('trading.priceCheckIntervalMs', cfg.trading.priceCheckIntervalMs);

  cfg.trading.targetProfit = cfg.trading.targetProfit ?? 0.05;
  cfg.trading.stopLoss = cfg.trading.stopLoss ?? -0.05;
  assertNumber('trading.targetProfit', cfg.trading.targetProfit);
  assertNumber('trading.stopLoss', cfg.trading.stopLoss);

  cfg.trading.budgetKRW = cfg.trading.budgetKRW ?? 10000;
  assertNumber('trading.budgetKRW', cfg.trading.budgetKRW);

  cfg.trading.maxPositions = cfg.trading.maxPositions ?? 3;
  assertNumber('trading.maxPositions', cfg.trading.maxPositions);

  cfg.trading.k = cfg.trading.k ?? 0.5;
  assertNumber('trading.k', cfg.trading.k);

  cfg.execution.dryRun = cfg.execution.dryRun ?? true;
  assertBoolean('execution.dryRun', cfg.execution.dryRun);

  cfg.execution.minOrderKrw = cfg.execution.minOrderKrw ?? 5000;
  assertNumber('execution.minOrderKrw', cfg.execution.minOrderKrw);

  cfg.execution.slippageBps = cfg.execution.slippageBps ?? 30;
  assertNumber('execution.slippageBps', cfg.execution.slippageBps);

  cfg.execution.maxRetries = cfg.execution.maxRetries ?? 3;
  assertNumber('execution.maxRetries', cfg.execution.maxRetries);

  cfg.logging.verbose = cfg.logging.verbose ?? true;
  assertBoolean('logging.verbose', cfg.logging.verbose);

  // Aggressive strategy / pressure options (defaults are safe)
  cfg.aggressive.enabled = cfg.aggressive.enabled ?? false;
  assertBoolean('aggressive.enabled', cfg.aggressive.enabled);

  cfg.aggressive.reentryCooldownMinutes = cfg.aggressive.reentryCooldownMinutes ?? 30;
  assertNumber('aggressive.reentryCooldownMinutes', cfg.aggressive.reentryCooldownMinutes);

  cfg.aggressive.pressure = cfg.aggressive.pressure || {};
  cfg.aggressive.pressure.enabled = cfg.aggressive.pressure.enabled ?? true;
  assertBoolean('aggressive.pressure.enabled', cfg.aggressive.pressure.enabled);

  cfg.aggressive.pressure.candleUnitMinutes = cfg.aggressive.pressure.candleUnitMinutes ?? 5;
  cfg.aggressive.pressure.candles = cfg.aggressive.pressure.candles ?? 5;
  cfg.aggressive.pressure.buyMin = cfg.aggressive.pressure.buyMin ?? 2;
  cfg.aggressive.pressure.sellMin = cfg.aggressive.pressure.sellMin ?? 3;

  assertNumber('aggressive.pressure.candleUnitMinutes', cfg.aggressive.pressure.candleUnitMinutes);
  assertNumber('aggressive.pressure.candles', cfg.aggressive.pressure.candles);
  assertNumber('aggressive.pressure.buyMin', cfg.aggressive.pressure.buyMin);
  assertNumber('aggressive.pressure.sellMin', cfg.aggressive.pressure.sellMin);

  cfg.aggressive.pressure.entryMode = cfg.aggressive.pressure.entryMode || 'filter';
  cfg.aggressive.pressure.requireOneHourBull = cfg.aggressive.pressure.requireOneHourBull ?? true;
  assertBoolean('aggressive.pressure.requireOneHourBull', cfg.aggressive.pressure.requireOneHourBull);

  cfg.aggressive.pressure.sellReduceRatio = cfg.aggressive.pressure.sellReduceRatio ?? 0.5;
  cfg.aggressive.pressure.sellReduceMinKrw = cfg.aggressive.pressure.sellReduceMinKrw ?? 5000;
  assertNumber('aggressive.pressure.sellReduceRatio', cfg.aggressive.pressure.sellReduceRatio);
  assertNumber('aggressive.pressure.sellReduceMinKrw', cfg.aggressive.pressure.sellReduceMinKrw);

  // Event dedupe (default TTLs)
  cfg.eventDedupe = cfg.eventDedupe || {};
  cfg.eventDedupe.ttlMs = cfg.eventDedupe.ttlMs ?? 3600000;
  assertNumber('eventDedupe.ttlMs', cfg.eventDedupe.ttlMs);

  cfg.eventDedupe.byType = cfg.eventDedupe.byType || {};
  cfg.eventDedupe.byType.STOPLOSS_HIT = cfg.eventDedupe.byType.STOPLOSS_HIT ?? 300000; // 5m
  cfg.eventDedupe.byType.SELL_PRESSURE_HIT = cfg.eventDedupe.byType.SELL_PRESSURE_HIT ?? 300000;

  // Everything else can remain as-is in the JSON files (we don't hard-fail unknown fields).
  return cfg;
}

module.exports = { loadConfig };
```

### scripts/data/api-client.js

```javascript
const axios = require('axios');

/**
 * Public API client for Upbit endpoints (no auth).
 * - Retries on 429 / 5xx with exponential backoff
 * - Keeps interface minimal: request({ method, url, params, headers })
 */
async function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

async function request(opts, retry = 5) {
  const { method, url, params, headers } = opts;
  const maxRetry = Math.max(0, retry);

  let attempt = 0;
  while (true) {
    try {
      const res = await axios({
        method,
        url,
        params,
        headers,
        timeout: 15000,
      });
      return res.data;
    } catch (err) {
      const status = err?.response?.status;
      const isRetryable = status === 429 || (status >= 500 && status < 600) || !status;
      if (!isRetryable || attempt >= maxRetry) {
        const msg = err?.response?.data?.error?.message || err.message;
        throw new Error(`Upbit public request failed (${status || 'NO_STATUS'}): ${msg}`);
      }

      // Rate limit: Upbit provides remaining-req header sometimes; simplest is backoff.
      const backoff = Math.min(2000 * Math.pow(2, attempt), 30000);
      await sleep(backoff);
      attempt += 1;
    }
  }
}

module.exports = { request };
```

### scripts/data/marketData.js

```javascript
const { request } = require('./api-client');

/**
 * 업비트 공용 시세 조회 모듈 (market.js)
 */

const BASE_URL = 'https://api.upbit.com/v1';

/**
 * 마켓 코드 조회 (전체 종목 리스트)
 */
async function getMarkets(filterKRW = true) {
    const data = await request({
        method: 'get',
        url: `${BASE_URL}/market/all?isDetails=false`
    });

    return filterKRW ? data.filter(m => m.market.startsWith('KRW-')) : data;
}

/**
 * 캔들 조회 (통합 함수)
 */
async function getCandles(unit, market, count = 1, subUnit = 1) {
    let url = `${BASE_URL}/candles/${unit}`;
    if (unit === 'minutes') {
        url += `/${subUnit}`;
    }

    return request({
        method: 'get',
        url,
        params: { market, count }
    });
}

/**
 * 현재가 정보 조회 (Ticker)
 */
async function getTickers(markets) {
    const marketsStr = Array.isArray(markets) ? markets.join(',') : markets;
    return request({
        method: 'get',
        url: `${BASE_URL}/ticker`,
        params: { markets: marketsStr }
    });
}

/**
 * 호가 조회 (Orderbook)
 */
async function getOrderbooks(markets) {
    const marketsStr = Array.isArray(markets) ? markets.join(',') : markets;
    return request({
        method: 'get',
        url: `${BASE_URL}/orderbook`,
        params: { markets: marketsStr }
    });
}

module.exports = {
    getMarkets,
    getCandles,
    getTickers,
    getOrderbooks
};

// 테스트 코드
if (require.main === module) {
    (async () => {
        try {
            console.log('--- Market Module Test ---');
            const btcTicker = await getTickers('KRW-BTC');
            console.log('BTC Ticker:', btcTicker[0].trade_price);

            const krwMarkets = await getMarkets();
            console.log('KRW Markets Count:', krwMarkets.length);
        } catch (err) {
            console.error('Test Failed:', err.message);
        }
    })();
}
```

### scripts/execution/orderService.js

```javascript
/**
 * 주문 서비스 (orderService.js)
 * - 시장가 매수(Price) / 시장가 매도(Market) 최적화
 * - UpbitClient를 이용한 실제 API 호출
 */

const { Logger } = require('./upbitClient');

class OrderService {
    constructor(upbitClient) {
        this.client = upbitClient;
    }

    /**
     * 시장가 매수 (Entry)
     * @param {string} market - 마켓 코드
     * @param {number} totalKRW - 총 주문 금액
     */
    async placeMarketBuy(market, totalKRW) {
        Logger.info(`[BUY] 시장가 매수 시도: ${market} - ${totalKRW.toLocaleString()} KRW`);

        // 시장가 매수는 ord_type: 'price'
        // volume은 없어야 하며 price가 총 KRW 금액이 됨
        const orderData = {
            market,
            side: 'bid',
            price: totalKRW.toString(),
            ord_type: 'price'
        };

        return this.client.request('POST', '/orders', orderData);
    }

    /**
     * 시장가 매도 (Exit)
     * @param {string} market - 마켓 코드
     * @param {number} volume - 매도 수량
     */
    async placeMarketSell(market, volume) {
        Logger.info(`[SELL] 시장가 매도 시도: ${market} - ${volume}`);

        // 시장가 매도는 ord_type: 'market'
        // price는 없어야 하며 volume이 수량이 됨
        const orderData = {
            market,
            side: 'ask',
            volume: volume.toString(),
            ord_type: 'market'
        };

        return this.client.request('POST', '/orders', orderData);
    }

    /**
     * 주문 조회
     */
    async getOrder(uuid) {
        return this.client.request('GET', '/order', {}, { uuid });
    }

    /**
     * 주문 취소
     */
    async cancelOrder(uuid) {
        return this.client.request('DELETE', '/order', {}, { uuid });
    }
}

module.exports = OrderService;
```

### scripts/execution/tradeExecutor.js

```javascript
/**
 * 통합 매매 실행자 (tradeExecutor.js)
 * - 리스크 관리 확인
 * - 주문 실행 및 상태 전이 (PositionsRepo 활용)
 */

const { Logger } = require('./upbitClient');
const riskManager = require('../risk/riskManager');
const positionsRepo = require('../state/positionsRepo');

function getLastActionTsForMarket(positions, market) {
    let maxTs = 0;
    for (const p of (positions || [])) {
        if (p.market !== market) continue;
        const times = [p?.entry?.openedAt, p?.entry?.createdAt, p?.exit?.closedAt, p?.exit?.triggeredAt].filter(Boolean);
        for (const t of times) {
            const ts = new Date(t).getTime();
            if (Number.isFinite(ts) && ts > maxTs) maxTs = ts;
        }
    }
    return maxTs;
}

class TradeExecutor {
    constructor(orderService, opts = {}) {
        this.orderService = orderService;
        this.dryRun = !!opts.dryRun;
        this.reentryCooldownMs = Number(opts.reentryCooldownMs || 0);
    }

    async execute(event) {
        Logger.info(`[EXECUTOR] start type=${event.type} market=${event.market}`);

        // 1) Risk evaluation (may call Upbit chance/accounts)
        const riskResult = await riskManager.evaluate(this.orderService.client, event);
        if (!riskResult.allow) {
            Logger.warn(`[EXECUTOR] skip reason=${riskResult.reason} detail=${riskResult.detail || ''}`);
            return { ok: false, disposition: 'SKIP', reason: riskResult.reason, detail: riskResult.detail || '' };
        }

        // 2) State transitions + order execution
        if (event.type === 'BUY_SIGNAL') {
            const data = await positionsRepo.load();
            if (data.positions.some(p => p.market === event.market && (p.state === 'OPEN' || p.state === 'ENTRY_PENDING'))) {
                Logger.warn(`[EXECUTOR] skip duplicate position market=${event.market}`);
                return { ok: false, disposition: 'SKIP', reason: 'DUPLICATE_POSITION' };
            }
            // Re-entry cooldown guard (defense-in-depth)
            if (this.reentryCooldownMs > 0) {
                const lastTs = getLastActionTsForMarket(data.positions, event.market);
                const nowTs = Date.now();
                if (lastTs > 0 && (nowTs - lastTs) < this.reentryCooldownMs) {
                    Logger.warn(`[EXECUTOR] skip cooldown market=${event.market} ageMs=${nowTs - lastTs} < cooldownMs=${this.reentryCooldownMs}`);
                    return { ok: false, disposition: 'SKIP', reason: 'REENTRY_COOLDOWN' };
                }
            }


            const pending = await positionsRepo.createEntryPending(event.market, event.meta?.strategy || 'unknown', riskResult.budgetKRW);

            const orderResult = this.dryRun
                ? { uuid: `dry_buy_${Date.now()}`, market: event.market, price: event?.payload?.price, volume: null }
                : await this.orderService.placeMarketBuy(event.market, riskResult.budgetKRW);

            Logger.info(this.dryRun
                ? `[EXECUTOR] DRYRUN buy uuid=${orderResult.uuid}`
                : `[EXECUTOR] buy placed uuid=${orderResult.uuid}`);

            await positionsRepo.updateToOpen(event.market, orderResult);
            return { ok: true, disposition: 'DONE', action: 'BUY', uuid: orderResult.uuid };
        }

        if (event.type === 'TARGET_HIT' || event.type === 'STOPLOSS_HIT' || event.type === 'TRAILING_STOP_HIT' || event.type === 'TAKEPROFIT_HARD' || event.type === 'SELL_PRESSURE_HIT') {
            const isPartial = (event.type === 'SELL_PRESSURE_HIT') && Number(riskResult?.ratio || 1) < 1;

            if (!isPartial) {
                await positionsRepo.updateToExitPending(event.market, event.type);
            }

            const orderResult = this.dryRun
                ? { uuid: `dry_sell_${Date.now()}`, market: event.market, volume: riskResult.volume }
                : await this.orderService.placeMarketSell(event.market, riskResult.volume);

            Logger.info(this.dryRun
                ? `[EXECUTOR] DRYRUN sell uuid=${orderResult.uuid} volume=${riskResult.volume}${isPartial ? ` ratio=${riskResult.ratio}` : ''}`
                : `[EXECUTOR] sell placed uuid=${orderResult.uuid} volume=${riskResult.volume}${isPartial ? ` ratio=${riskResult.ratio}` : ''}`);

            if (isPartial) {
                await positionsRepo.recordPartialExit(event.market, orderResult, event.type, riskResult.ratio, { meta: event.meta || null });
                return { ok: true, disposition: 'DONE_PARTIAL', action: 'SELL_PARTIAL', uuid: orderResult.uuid, ratio: riskResult.ratio };
            }

            await positionsRepo.updateToClosed(event.market, orderResult);
            return { ok: true, disposition: 'DONE', action: 'SELL', uuid: orderResult.uuid };
        }

        return { ok: false, disposition: 'SKIP', reason: 'UNKNOWN_EVENT_TYPE' };
    }
}

module.exports = TradeExecutor;
```

### scripts/execution/upbitClient.js

```javascript
const axios = require('axios');
const jwt = require('jsonwebtoken');
const { v4: uuidv4 } = require('uuid');
const crypto = require('crypto');
const querystring = require('querystring');

/**
 * Upbit 클라이언트 (upbitClient.js)
 * - 인증 헤더 생성
 * - Rate Limit (429) 자동 재시도
 * - 표준 에러 로깅
 */

const Logger = {
    info: (msg) => console.log(`[${new Date().toLocaleString()}] [UPBIT-CLIENT] ${msg}`),
    warn: (msg) => console.warn(`[${new Date().toLocaleString()}] [UPBIT-WARN] ${msg}`),
    error: (msg) => console.error(`[${new Date().toLocaleString()}] [UPBIT-ERR] ${msg}`),
};

class UpbitClient {
    constructor(accessKey, secretKey) {
        this.accessKey = accessKey;
        this.secretKey = secretKey;
        this.baseUrl = 'https://api.upbit.com/v1';
        // Security: do not allow changing API host (ClawHub safety)
        const allowedHost = 'api.upbit.com';
        const u = new URL(this.baseUrl);
        if (u.protocol !== 'https:' || u.host !== allowedHost) {
            throw new Error(`Blocked baseUrl: ${this.baseUrl} (allowed: https://${allowedHost}/v1)`);
        }

        this.api = axios.create({
            baseURL: this.baseUrl,
            timeout: 10000,
            maxRedirects: 0,
            headers: { 'Content-Type': 'application/json' } // 권장되는 JSON 헤더
        });

        this._setupInterceptors();
    }

    _createAuthHeader(queryParams = {}) {
        const payload = {
            access_key: this.accessKey,
            nonce: uuidv4(),
        };

        const query = querystring.stringify(queryParams);
        if (query) {
            const hash = crypto.createHash('sha512');
            const queryHash = hash.update(query, 'utf-8').digest('hex');
            payload.query_hash = queryHash;
            payload.query_hash_alg = 'SHA512';
        }

        const token = jwt.sign(payload, this.secretKey, { algorithm: 'HS512' });
        return `Bearer ${token}`;
    }

    _setupInterceptors() {
        this.api.interceptors.response.use(
            (response) => response,
            async (error) => {
                const { config, response } = error;
                if (response && response.status === 429) {
                    const remainingSec = parseFloat(response.headers['remaining-second']) || 1;
                    const waitTime = (remainingSec + 0.5) * 1000;
                    Logger.warn(`Rate Limit(429) 도달. ${waitTime}ms 후 재시도...`);
                    await new Promise(resolve => setTimeout(resolve, waitTime));
                    return this.api(config);
                }

                const upbitError = response?.data?.error;
                if (upbitError) {
                    Logger.error(`API Error [${response.status}] (${upbitError.name}): ${upbitError.message}`);
                } else {
                    Logger.error(`Network/HTTP Error: ${error.message}`);
                }
                return Promise.reject(error);
            }
        );
    }

    async request(method, url, data = {}, params = {}) {
        const isAuthRequest = url.startsWith('/orders') || url.startsWith('/accounts') || url.startsWith('/order');
        const headers = {};

        if (isAuthRequest) {
            // POST의 경우 data가 query_hash 대상, GET의 경우 params가 대상
            const authParams = method.toLowerCase() === 'get' ? params : data;
            headers.Authorization = this._createAuthHeader(authParams);
        }

        try {
            const response = await this.api({
                method,
                url,
                data: method.toLowerCase() === 'get' ? undefined : data,
                params,
                headers
            });
            return response.data;
        } catch (err) {
            throw err;
        }
    }
}

module.exports = { UpbitClient, Logger };
```

### scripts/indicators/indicators.js

```javascript
#!/usr/bin/env node
/**
 * 기술적 지표 계산 모듈 (V2 - 최적화 및 표준화 버전)
 */

/**
 * 데이터 정제 유틸리티
 * @param {any[]} data - 입력 데이터
 * @param {Object} options - { newestFirst: false }
 */
function sanitizePrices(data, options = {}) {
  if (!Array.isArray(data)) return [];

  const { newestFirst = false } = options;
  let prices = data.map(v => {
    if (typeof v === 'object' && v !== null && 'close' in v) return Number(v.close);
    return Number(v);
  });

  // NaN, Infinity 제거
  prices = prices.filter(v => Number.isFinite(v));

  if (newestFirst) {
    prices.reverse();
  }

  return prices;
}

/**
 * 캔들 데이터 정제 유틸리티 (ATR 등용)
 */
function sanitizeCandles(data, options = {}) {
  if (!Array.isArray(data)) return [];
  const { newestFirst = false } = options;

  let candles = data.map(c => ({
    high: Number(c.high),
    low: Number(c.low),
    close: Number(c.close),
    open: Number(c.open)
  })).filter(c =>
    Number.isFinite(c.high) &&
    Number.isFinite(c.low) &&
    Number.isFinite(c.close)
  );

  if (newestFirst) {
    candles.reverse();
  }
  return candles;
}

/**
 * RSI (Relative Strength Index)
 */
function calculateRSI(data, period = 14, options = {}) {
  const prices = sanitizePrices(data, options);
  if (prices.length < period + 1) return { value: null };

  let gains = 0;
  let losses = 0;

  for (let i = 1; i <= period; i++) {
    const change = prices[i] - prices[i - 1];
    if (change > 0) gains += change;
    else losses -= change;
  }

  let avgGain = gains / period;
  let avgLoss = losses / period;

  for (let i = period + 1; i < prices.length; i++) {
    const change = prices[i] - prices[i - 1];
    if (change > 0) {
      avgGain = (avgGain * (period - 1) + change) / period;
      avgLoss = (avgLoss * (period - 1)) / period;
    } else {
      avgGain = (avgGain * (period - 1)) / period;
      avgLoss = (avgLoss * (period - 1) - change) / period;
    }
  }

  if (avgLoss === 0) return { value: 100, meta: { avgGain, avgLoss } };
  if (avgGain === 0) return { value: 0, meta: { avgGain, avgLoss } };

  const rs = avgGain / avgLoss;
  const rsi = 100 - (100 / (1 + rs));
  return { value: rsi, meta: { avgGain, avgLoss } };
}

/**
 * EMA (지수이동평균) - O(N)
 */
function calculateEMA(data, period, options = {}) {
  const prices = sanitizePrices(data, options);
  const { returnSeries = false } = options;
  if (prices.length < period) return returnSeries ? [] : { value: null };

  const multiplier = 2 / (period + 1);
  let ema = prices.slice(0, period).reduce((a, b) => a + b, 0) / period;
  const series = [ema];

  for (let i = period; i < prices.length; i++) {
    ema = (prices[i] - ema) * multiplier + ema;
    if (returnSeries) series.push(ema);
  }

  return returnSeries ? series : { value: ema };
}

/**
 * MACD (Moving Average Convergence Divergence) - O(N)
 */
function calculateMACD(data, fastPeriod = 12, slowPeriod = 26, signalPeriod = 9, options = {}) {
  const prices = sanitizePrices(data, options);
  if (prices.length < slowPeriod + signalPeriod) return { value: null };

  const fastEMAs = calculateEMA(prices, fastPeriod, { returnSeries: true });
  const slowEMAs = calculateEMA(prices, slowPeriod, { returnSeries: true });

  const diff = slowPeriod - fastPeriod;
  const macdLine = [];
  for (let i = 0; i < slowEMAs.length; i++) {
    macdLine.push(fastEMAs[i + diff] - slowEMAs[i]);
  }

  const signalLineSeries = calculateEMA(macdLine, signalPeriod, { returnSeries: true });
  const currentMACD = macdLine[macdLine.length - 1];
  const currentSignal = signalLineSeries[signalLineSeries.length - 1];

  return {
    value: currentMACD,
    signal: currentSignal,
    histogram: currentMACD - currentSignal,
    meta: { fastPeriod, slowPeriod, signalPeriod }
  };
}

/**
 * Bollinger Bands
 */
function calculateBollingerBands(data, period = 20, multiplier = 2, options = {}) {
  const prices = sanitizePrices(data, options);
  if (prices.length < period) return { value: null };

  const slice = prices.slice(-period);
  const ma = slice.reduce((a, b) => a + b, 0) / period;
  const squaredDiffs = slice.map(p => Math.pow(p - ma, 2));
  const variance = squaredDiffs.reduce((a, b) => a + b, 0) / period;
  const stdDev = Math.sqrt(variance);

  if (stdDev === 0) {
    return { value: ma, upper: ma, lower: ma, meta: { stdDev: 0 } };
  }

  return {
    value: ma,
    upper: ma + (multiplier * stdDev),
    lower: ma - (multiplier * stdDev),
    meta: { stdDev, period, multiplier }
  };
}

/**
 * ATR (Average True Range)
 */
function calculateATR(data, period = 14, options = {}) {
  const candles = sanitizeCandles(data, options);
  if (candles.length < period + 1) return { value: null };

  const trs = [];
  for (let i = 1; i < candles.length; i++) {
    const tr = Math.max(
      candles[i].high - candles[i].low,
      Math.abs(candles[i].high - candles[i - 1].close),
      Math.abs(candles[i].low - candles[i - 1].close)
    );
    trs.push(tr);
  }

  let atr = trs.slice(0, period).reduce((a, b) => a + b, 0) / period;
  for (let i = period; i < trs.length; i++) {
    atr = (atr * (period - 1) + trs[i]) / period;
  }

  return { value: atr, meta: { period } };
}

module.exports = {
  sanitizePrices,
  sanitizeCandles,
  calculateRSI,
  calculateEMA,
  calculateMACD,
  calculateBollingerBands,
  calculateATR
};

// CLI 및 단위 테스트
if (require.main === module) {
  const args = process.argv.slice(2);
  const isJson = args.includes('--json');
  const newestFirst = args.includes('--newest-first');

  const testPrices = [
    44, 44.5, 43.5, 44.5, 44, 43.5, 44, 44.5, 44, 43.5,
    44.5, 45, 45.5, 46, 45.5, 46, 46.5, 47, 46.5, 47,
    47.5, 48, 48.5, 49, 48.5, 48, 47.5, 47, 46.5, 46,
    45.5, 45, 44.5, 44, 43.5, 43, 42.5, 42, 41.5, 41
  ];

  const testCandles = testPrices.map(p => ({ high: p + 1, low: p - 1, close: p }));

  const results = {
    rsi: calculateRSI(testPrices, 14, { newestFirst }),
    macd: calculateMACD(testPrices, 12, 26, 9, { newestFirst }),
    atr: calculateATR(testCandles, 14, { newestFirst }),
    bb: calculateBollingerBands(testPrices, 20, 2, { newestFirst })
  };

  if (isJson) {
    console.log(JSON.stringify(results, null, 2));
  } else {
    console.log('=== Indicators V2 Unit Tests ===');
    console.log('데이터 방향:', newestFirst ? '최신 -> 과거' : '과거 -> 최신');
    console.log('RSI(14):', results.rsi.value?.toFixed(2));
    console.log('MACD Line:', results.macd.value?.toFixed(2));
    console.log('MACD Signal:', results.macd.signal?.toFixed(2));
    console.log('ATR(14):', results.atr.value?.toFixed(2));
    console.log('BB Upper:', results.bb.upper?.toFixed(2));
  }
}
```

### scripts/risk/budgetPolicy.js

```javascript
/**
 * Budget policy helper: percent of KRW balance, split equally across multiple BUYs.
 */
function floorTo(n, step) {
  if (!Number.isFinite(n)) return 0;
  if (!Number.isFinite(step) || step <= 1) return Math.floor(n);
  return Math.floor(n / step) * step;
}

/**
 * Decide how many BUY events to process and how much KRW per order.
 */
function computeSplitBudget(availableKRW, buyCount, policy) {
  const pct = Number(policy?.pct ?? 0.3);
  const reserveKRW = Number(policy?.reserveKRW ?? 0);
  const minOrderKRW = Number(policy?.minOrderKRW ?? 5000);
  const roundToKRW = Number(policy?.roundToKRW ?? 1000);

  const usable = Math.max(0, Math.floor(availableKRW) - reserveKRW);
  const totalBudget = Math.max(0, Math.floor(usable * pct));

  if (buyCount <= 0) {
    return { totalBudget, usableKRW: usable, perOrderKRW: 0, processCount: 0 };
  }

  const maxAffordable = minOrderKRW > 0 ? Math.floor(totalBudget / minOrderKRW) : buyCount;
  const processCount = Math.max(0, Math.min(buyCount, maxAffordable));

  if (processCount <= 0) {
    return { totalBudget, usableKRW: usable, perOrderKRW: 0, processCount: 0 };
  }

  const rawPer = totalBudget / processCount;
  const perOrder = floorTo(rawPer, roundToKRW);

  if (perOrder < minOrderKRW) {
    const fallbackCount = Math.floor(totalBudget / minOrderKRW);
    const finalCount = Math.max(0, Math.min(buyCount, fallbackCount));
    if (finalCount <= 0) return { totalBudget, usableKRW: usable, perOrderKRW: 0, processCount: 0 };
    return { totalBudget, usableKRW: usable, perOrderKRW: minOrderKRW, processCount: finalCount };
  }

  return { totalBudget, usableKRW: usable, perOrderKRW: perOrder, processCount };
}

module.exports = { computeSplitBudget };
```

### scripts/risk/riskManager.js

```javascript
/**
 * 리스크 관리 모듈 (riskManager.js)
 * - 잔고 확인 및 주문 가능 여부 판단
 * - 최소 주문 금액(min_total) 필터
 * - 사이징 정책
 */

const { Logger } = require('../execution/upbitClient');
const { loadConfig } = require('../config');

const cfg = loadConfig();

class RiskManager {
    /**
     * 주문 실행 전 리스크 검증
     * @param {Object} upbitClient - UpbitClient 인스턴스
     * @param {Object} event - 처리하려는 이벤트
     */
    async evaluate(upbitClient, event) {
        try {
            // 1. 주문 가능 정보 조회 (orders/chance)
            const chance = await upbitClient.request('GET', '/orders/chance', {}, { market: event.market });

            const bidFee = parseFloat(chance.bid_fee);
            const askFee = parseFloat(chance.ask_fee);
            const krwBalance = parseFloat(chance.bid_account.balance);
            const minTotal = parseFloat(chance.market.bid.min_total); // 최소 주문 금액 (KRW)

            if (event.type === 'BUY_SIGNAL') {
                const budget = event.budgetKRW || 10000; // 기본 1만원 또는 설정값

                // 잔고 부족 확인
                if (krwBalance < budget) {
                    return { allow: false, reason: 'INSUFFICIENT_BALANCE', detail: `잔고부족: ${krwBalance.toLocaleString()} KRW` };
                }

                // 최소 주문 금액 미달 확인
                if (budget < minTotal) {
                    return { allow: false, reason: 'UNDER_MIN_TOTAL', detail: `최소주문금액 미달: ${budget} < ${minTotal}` };
                }

                return { allow: true, budgetKRW: budget, fee: bidFee };
            }

            if (
                event.type === 'TARGET_HIT' ||
                event.type === 'STOPLOSS_HIT' ||
                event.type === 'TRAILING_STOP_HIT' ||
                event.type === 'TAKEPROFIT_HARD' ||
                event.type === 'SELL_PRESSURE_HIT'
            ) {
                // 매도의 경우 보유 수량 확인 (accounts)
                const accounts = await upbitClient.request('GET', '/accounts');
                const currency = event.market.split('-')[1];
                const asset = accounts.find(a => a.currency === currency);

                if (!asset || parseFloat(asset.balance) <= 0) {
                    return { allow: false, reason: 'NO_ASSET_TO_SELL' };
                }

                const fullVol = parseFloat(asset.balance);

                // Optional: partial sell for SELL_PRESSURE_HIT (reduce-only)
                let ratio = 1;
                if (event.type === 'SELL_PRESSURE_HIT') {
                    const r = Number(cfg.trading?.aggressive?.pressure?.sellReduceRatio ?? 1);
                    if (Number.isFinite(r) && r > 0 && r < 1) ratio = r;
                }

                let volume = fullVol * ratio;
                // Sell min_total guard (best-effort). Upbit /orders/chance exposes ask.min_total.
                const minSellTotal = parseFloat(chance?.market?.ask?.min_total ?? chance?.market?.bid?.min_total ?? minTotal);
                const current = Number(event?.meta?.current ?? event?.payload?.price ?? 0);
                if (Number.isFinite(current) && current > 0 && Number.isFinite(minSellTotal) && minSellTotal > 0) {
                    const est = current * volume;
                    if (est < minSellTotal) {
                        const fullEst = current * fullVol;
                        if (fullEst >= minSellTotal) {
                            // fallback: sell full position if partial would be rejected
                            volume = fullVol;
                            ratio = 1;
                        } else {
                            return { allow: false, reason: 'UNDER_MIN_TOTAL_SELL', detail: `추정매도금액 미달: ${est} < ${minSellTotal}` };
                        }
                    }
                }

                // Optional local minimum for pressure-based reduce sells
                if (event.type === 'SELL_PRESSURE_HIT') {
                    const localMin = Number(cfg.trading?.aggressive?.pressure?.sellReduceMinKrw ?? 0);
                    if (Number.isFinite(localMin) && localMin > 0 && Number.isFinite(current) && current > 0) {
                        const est = current * volume;
                        if (est < localMin) {
                            const fullEst = current * fullVol;
                            if (fullEst >= localMin) {
                                volume = fullVol;
                                ratio = 1;
                            } else {
                                return { allow: false, reason: 'UNDER_LOCAL_MIN_SELL', detail: `설정 최소매도금액 미달: ${est} < ${localMin}` };
                            }
                        }
                    }
                }

                return { allow: true, volume, fee: askFee, ratio };
            }

            return { allow: false, reason: 'UNKNOWN_EVENT_TYPE' };
        } catch (err) {
            Logger.error(`Risk Evaluation Failed: ${err.message}`);
            return { allow: false, reason: 'ERROR', detail: err.message };
        }
    }
}

module.exports = new RiskManager();
```

### scripts/security/securityCheck.js

```javascript
const fs = require('fs');
const path = require('path');

/**
 * securityCheck
 *
 * Lightweight static scan to help users verify:
 * - No unexpected remote endpoints are embedded in the codebase
 * - Upbit API host is allowlisted (api.upbit.com)
 *
 * Notes:
 * - This is NOT a formal security audit.
 * - It only scans for obvious URL strings.
 */
function securityCheck() {
  const projectRoot = path.resolve(__dirname, '..', '..');
  const allowHosts = new Set(['api.upbit.com']);

  const findings = [];

  function walk(dir) {
    for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, ent.name);
      if (ent.isDirectory()) {
        // skip node_modules and .git if present
        if (ent.name === 'node_modules' || ent.name === '.git') continue;
        walk(full);
      } else if (ent.isFile()) {
        if (!/\.(js|md|json)$/.test(ent.name)) continue;
        const txt = fs.readFileSync(full, 'utf8');
        const urls = txt.match(/https?:\/\/[^\s'"\)\]]+/g) || [];
        for (const url of urls) {
          try {
            const u = new URL(url);
            if (!allowHosts.has(u.host)) {
              findings.push({ file: path.relative(projectRoot, full), url });
            }
          } catch {
            // ignore
          }
        }
      }
    }
  }

  walk(projectRoot);

  return { ok: findings.length === 0, allowHosts: Array.from(allowHosts), findings };
}

module.exports = { securityCheck };
```

### scripts/state/lock.js

```javascript
const fs = require('fs').promises;

/**
 * Very small file-based lock.
 * - Designed for cron jobs: prevent overlapping runs.
 * - Uses a TTL so stale locks won't block forever.
 */

async function acquireLock(lockFile, ttlMs, meta = {}) {
  const now = Date.now();
  try {
    const raw = await fs.readFile(lockFile, 'utf8');
    const cur = JSON.parse(raw);
    const acquiredAt = new Date(cur.acquiredAt || 0).getTime();
    const age = now - acquiredAt;
    if (cur && acquiredAt && age < ttlMs) {
      return { ok: false, reason: 'LOCKED', ageMs: age, holder: cur };
    }
  } catch {
    // missing/invalid lock → can acquire
  }

  const payload = {
    acquiredAt: new Date(now).toISOString(),
    pid: process.pid,
    ...meta,
  };

  await fs.writeFile(lockFile, JSON.stringify(payload, null, 2), 'utf8');
  return { ok: true, holder: payload };
}

async function releaseLock(lockFile) {
  try {
    await fs.unlink(lockFile);
  } catch {
    // ignore
  }
}

module.exports = { acquireLock, releaseLock };
```

### scripts/state/positionsRepo.js

```javascript
const fs = require('fs').promises;
const { getResourcePaths, ensureResources } = require('./resources');

/**
 * Positions repository
 * - Manages position state machine:
 *   FLAT -> ENTRY_PENDING -> OPEN -> EXIT_PENDING -> CLOSED
 */

const POSITIONS_FILE = getResourcePaths().positionsFile;

class PositionsRepo {
  async load() {
    await ensureResources().catch(() => {});
    try {
      const data = await fs.readFile(POSITIONS_FILE, 'utf8');
      const parsed = JSON.parse(data);
      if (!parsed || typeof parsed !== 'object') return { positions: [] };
      if (!Array.isArray(parsed.positions)) parsed.positions = [];
      return parsed;
    } catch {
      return { positions: [] };
    }
  }

  async save(data) {
    await ensureResources().catch(() => {});
    await fs.writeFile(POSITIONS_FILE, JSON.stringify(data, null, 2), 'utf8');
  }

  async createEntryPending(market, strategy, budget) {
    const data = await this.load();
    const newPos = {
      id: `pos_${Date.now()}`,
      market,
      state: 'ENTRY_PENDING',
      entry: { budgetKRW: budget, createdAt: new Date().toISOString() },
      meta: { strategy },
    };
    data.positions.push(newPos);
    await this.save(data);
    return newPos;
  }

  async updateToOpen(market, orderResult) {
    const data = await this.load();
    const pos = data.positions.find(p => p.market === market && p.state === 'ENTRY_PENDING');
    if (!pos) return;
    pos.state = 'OPEN';
    pos.entry.orderUuid = orderResult.uuid;
    // NOTE:
    // For market-buy (ord_type='price'), Upbit returns `price` as the KRW amount field, not the filled average price.
    // The true avg fill price should be derived from /order(trades) or /accounts(avg_buy_price).
    // We keep this field as a best-effort hint only.
    pos.entry.avgFillPrice = Number(orderResult?.avgFillPrice || orderResult?.trade_price || 0);
    pos.entry.openedAt = new Date().toISOString();

    // trailing state
    pos.exit = pos.exit || {};
    const base = Number(pos.entry.avgFillPrice || 0);
    pos.exit.peakPrice = Number.isFinite(Number(pos.exit.peakPrice)) ? pos.exit.peakPrice : base;
    pos.exit.trailingActive = !!pos.exit.trailingActive;

    await this.save(data);
  }

  /**
   * Import an OPEN position from /accounts.
   * - This allows the monitor/worker to manage assets bought outside this bot
   *   (manual trades, previous runs, partial fills, etc.).
   */
  async importOpenFromAccounts(market, avgBuyPrice, meta = {}) {
    const data = await this.load();
    const exists = data.positions.find(p => p.market === market && (p.state === 'OPEN' || p.state === 'ENTRY_PENDING' || p.state === 'EXIT_PENDING'));
    if (exists) return exists;

    const newPos = {
      id: `pos_import_${Date.now()}`,
      market,
      state: 'OPEN',
      entry: {
        budgetKRW: null,
        orderUuid: null,
        avgFillPrice: Number(avgBuyPrice || 0),
        openedAt: null,
        importedAt: new Date().toISOString(),
      },
      meta: { strategy: 'imported', ...meta },
      exit: { peakPrice: Number(avgBuyPrice || 0), trailingActive: false },
    };

    data.positions.push(newPos);
    await this.save(data);
    return newPos;
  }

  async updatePeak(market, currentPrice, opts = {}) {
    const data = await this.load();
    const pos = data.positions.find(p => p.market === market && p.state === 'OPEN');
    if (!pos) return;

    pos.exit = pos.exit || {};
    const peak = Number(pos.exit.peakPrice || pos.entry?.avgFillPrice || 0);
    if (!Number.isFinite(peak) || peak <= 0) {
      pos.exit.peakPrice = currentPrice;
    } else if (currentPrice > peak) {
      pos.exit.peakPrice = currentPrice;
    }
    if (opts.activate === true) pos.exit.trailingActive = true;

    await this.save(data);
  }

  async updateToExitPending(market, reason) {
    const data = await this.load();
    const pos = data.positions.find(p => p.market === market && p.state === 'OPEN');
    if (!pos) return;
    pos.state = 'EXIT_PENDING';
    pos.exit = { ...(pos.exit || {}), reason, triggeredAt: new Date().toISOString() };
    await this.save(data);
  }

  async updateToClosed(market, orderResult) {
    const data = await this.load();
    const pos = data.positions.find(p => p.market === market && p.state === 'EXIT_PENDING');
    if (!pos) return;
    pos.state = 'CLOSED';
    pos.exit = { ...(pos.exit || {}), orderUuid: orderResult.uuid, closedAt: new Date().toISOString() };
    await this.save(data);
  }

  /**
   * Record a partial exit (reduce-only) without closing the position.
   * - Used for aggressive SELL_PRESSURE_HIT partial sells.
   */
  async recordPartialExit(market, orderResult, reason, ratio, meta = {}) {
    const data = await this.load();
    const pos = data.positions.find(p => p.market === market && p.state === 'OPEN');
    if (!pos) return;

    pos.exit = pos.exit || {};
    pos.exit.partials = Array.isArray(pos.exit.partials) ? pos.exit.partials : [];
    pos.exit.partials.push({
      reason,
      ratio: Number(ratio || 0),
      orderUuid: orderResult?.uuid || null,
      volume: orderResult?.volume || null,
      createdAt: new Date().toISOString(),
      meta,
    });
    pos.exit.lastPartialAt = new Date().toISOString();
    pos.exit.lastPartialReason = reason;

    await this.save(data);
  }
}

module.exports = new PositionsRepo();
```

### scripts/state/resources.js

```javascript
const fs = require('fs').promises;
const path = require('path');

/**
 * Resolve project root robustly.
 * - Never rely on process.cwd() because OpenClaw Cron agentTurn may execute from a different CWD.
 * - This file lives at: <root>/scripts/state/resources.js
 */
function getProjectRoot() {
  return path.resolve(__dirname, '..', '..');
}

function getResourcesDir() {
  return path.join(getProjectRoot(), 'resources');
}

function getResourcePaths() {
  const dir = getResourcesDir();
  return {
    dir,
    eventsFile: path.join(dir, 'events.json'),
    positionsFile: path.join(dir, 'positions.json'),
    topVolumeCacheFile: path.join(dir, 'topVolumeCache.json'),
    nearCounterFile: path.join(dir, 'nearCounter.json'),
    heartbeatFile: path.join(dir, 'heartbeat.json'),
    monitorLockFile: path.join(dir, 'lock_monitor.json'),
    workerLockFile: path.join(dir, 'lock_worker.json'),
  };
}

/**
 * Ensure local resource files exist.
 * This is safe for both local runs and OpenClaw Cron runs.
 */
async function ensureResources() {
  const { dir, eventsFile, positionsFile, topVolumeCacheFile, nearCounterFile, heartbeatFile } = getResourcePaths();
  await fs.mkdir(dir, { recursive: true });

  // Create empty JSON stores if missing
  await fs.access(eventsFile).catch(async () => {
    await fs.writeFile(eventsFile, '[]', 'utf8');
  });

  await fs.access(positionsFile).catch(async () => {
    await fs.writeFile(positionsFile, JSON.stringify({ positions: [] }, null, 2), 'utf8');
  });

  await fs.access(topVolumeCacheFile).catch(async () => {
    await fs.writeFile(topVolumeCacheFile, JSON.stringify({ updatedAt: 0, markets: [] }, null, 2), 'utf8');
  });

  await fs.access(nearCounterFile).catch(async () => {
    await fs.writeFile(nearCounterFile, JSON.stringify({ updatedAt: 0, counts: {} }, null, 2), 'utf8');
  });

  await fs.access(heartbeatFile).catch(async () => {
    await fs.writeFile(heartbeatFile, JSON.stringify({ lastRunAt: null, lastSummary: null }, null, 2), 'utf8');
  });

  return getResourcePaths();
}

module.exports = { ensureResources, getResourcesDir, getResourcePaths };
```

### scripts/strategies/strategies.js

```javascript
/**
 * 매매 전략 모듈
 */

/**
 * 변동성 돌파 전략 (Volatility Breakout Strategy)
 * @param {Object} currentCandle - 현재가 포함된 캔들 { open, high, low, close }
 * @param {number} prevRange - 전일 고가 - 전일 저가
 * @param {number} k - 변동성 계수 (기본 0.5)
 */
function volatilityBreakout(currentCandle, prevRange, k = 0.5) {
    const targetPrice = currentCandle.open + (prevRange * k);
    return {
        targetPrice,
        signal: currentCandle.close > targetPrice ? 'BUY' : 'HOLD',
        isBreakout: currentCandle.high > targetPrice,
        meta: { prevRange, k }
    };
}

module.exports = {
    volatilityBreakout
};
```

### scripts/tests/common.js

```javascript
\
const fs = require("fs");
const path = require("path");

function projectRoot() {
  // this file lives in <skillRoot>/scripts/tests/
  return path.resolve(__dirname, "..", "..");
}

function resourcesDir() {
  return path.join(projectRoot(), "resources");
}

function ensureResources() {
  const dir = resourcesDir();
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
  const files = ["events.json", "positions.json"];
  for (const f of files) {
    const p = path.join(dir, f);
    if (!fs.existsSync(p)) {
      fs.writeFileSync(p, f === "events.json" ? "[]\n" : JSON.stringify({ positions: [] }, null, 2) + "\n", "utf8");
    }
  }
  return dir;
}

function readJson(filePath, fallback) {
  try {
    return JSON.parse(fs.readFileSync(filePath, "utf8"));
  } catch {
    return fallback;
  }
}

function writeJson(filePath, obj) {
  fs.writeFileSync(filePath, JSON.stringify(obj, null, 2) + "\n", "utf8");
}

function nowISO() {
  return new Date().toISOString();
}

function makeId(prefix="evt") {
  return `${prefix}_${Date.now()}_${Math.random().toString(16).slice(2, 8)}`;
}

module.exports = {
  projectRoot,
  resourcesDir,
  ensureResources,
  readJson,
  writeJson,
  nowISO,
  makeId,
};
```

### scripts/tests/inject_buy_signal.js

```javascript
\
/**
 * Inject a synthetic BUY_SIGNAL event to resources/events.json.
 *
 * Usage:
 *   node scripts/tests/inject_buy_signal.js --market KRW-XRP --budget 10000 --price 2300 --target 2310 --ratio 0.995 --breakout false --near true --momentum true
 *
 * Notes:
 * - This does NOT place a real order by itself. It just writes a pending event.
 * - Run: node skill.js worker_once  (or run_worker_once.js) to process it.
 */
const path = require("path");
const { ensureResources, readJson, writeJson, nowISO, makeId } = require("./common");

function arg(name, def) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx === -1) return def;
  const v = process.argv[idx + 1];
  if (v === undefined) return def;
  return v;
}
function boolArg(name, def) {
  const v = arg(name, undefined);
  if (v === undefined) return def;
  return v === "true" || v === "1" || v === "yes";
}
function numArg(name, def) {
  const v = arg(name, undefined);
  if (v === undefined) return def;
  const n = Number(v);
  return Number.isFinite(n) ? n : def;
}

const market = arg("market", "KRW-XRP");
const budgetKRW = numArg("budget", 10000);
const price = numArg("price", NaN);
const targetPrice = numArg("target", NaN);
const ratio = numArg("ratio", NaN);
const breakout = boolArg("breakout", false);
const near = boolArg("near", true);
const momentumOk = boolArg("momentum", true);

const dir = ensureResources();
const eventsPath = path.join(dir, "events.json");
const events = readJson(eventsPath, []);

const evt = {
  id: makeId("evt"),
  type: "BUY_SIGNAL",
  market,
  budgetKRW,
  payload: {
    price: Number.isFinite(price) ? price : undefined,
    targetPrice: Number.isFinite(targetPrice) ? targetPrice : undefined,
    ratio: Number.isFinite(ratio) ? ratio : undefined,
    breakout,
    near,
    momentumOk,
    injected: true
  },
  meta: { strategy: "InjectedTest" },
  dedupeKey: `BUY_SIGNAL:${market}:INJECTED`,
  processed: false,
  createdAt: nowISO()
};

events.push(evt);
writeJson(eventsPath, events);

console.log(`[TEST] Injected BUY_SIGNAL -> ${eventsPath}`);
console.log(JSON.stringify(evt, null, 2));
```

### scripts/tests/inject_sell_signal.js

```javascript
\
/**
 * Inject a synthetic SELL_SIGNAL event to resources/events.json.
 *
 * Usage:
 *   node scripts/tests/inject_sell_signal.js --market KRW-ETH --reason MANUAL_TEST
 *
 * Run worker to process:
 *   node skill.js worker_once
 */
const path = require("path");
const { ensureResources, readJson, writeJson, nowISO, makeId } = require("./common");

function arg(name, def) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx === -1) return def;
  const v = process.argv[idx + 1];
  return v === undefined ? def : v;
}

const market = arg("market", "KRW-ETH");
const reason = arg("reason", "MANUAL_TEST");

const dir = ensureResources();
const eventsPath = path.join(dir, "events.json");
const events = readJson(eventsPath, []);

const evt = {
  id: makeId("evt"),
  type: "SELL_SIGNAL",
  market,
  payload: { reason, injected: true },
  meta: { strategy: "InjectedTest" },
  dedupeKey: `SELL_SIGNAL:${market}:INJECTED`,
  processed: false,
  createdAt: nowISO()
};

events.push(evt);
writeJson(eventsPath, events);

console.log(`[TEST] Injected SELL_SIGNAL -> ${eventsPath}`);
console.log(JSON.stringify(evt, null, 2));
```

### scripts/tests/run_worker_once.js

```javascript
\
/**
 * Convenience runner: runs the skill worker_once from project root.
 *
 * Usage:
 *   node scripts/tests/run_worker_once.js
 */
const { spawnSync } = require("child_process");
const path = require("path");
const { projectRoot } = require("./common");

const root = projectRoot();
const cmd = process.platform === "win32" ? "node.exe" : "node";
const args = ["skill.js", "worker_once"];

console.log(`[TEST] Running worker_once: ${cmd} ${args.join(" ")} (cwd=${root})`);
const r = spawnSync(cmd, args, { cwd: root, stdio: "inherit" });
process.exit(r.status ?? 0);
```

### scripts/tests/set_position.js

```javascript
\
/**
 * Add or update a synthetic position in resources/positions.json (for SELL tests).
 *
 * Usage:
 *   node scripts/tests/set_position.js --market KRW-XRP --amount 5 --avgBuy 2300 --peak 2350
 */
const path = require("path");
const { ensureResources, readJson, writeJson, nowISO } = require("./common");

function arg(name, def) {
  const idx = process.argv.indexOf(`--${name}`);
  if (idx === -1) return def;
  const v = process.argv[idx + 1];
  return v === undefined ? def : v;
}
function numArg(name, def) {
  const v = arg(name, undefined);
  if (v === undefined) return def;
  const n = Number(v);
  return Number.isFinite(n) ? n : def;
}

const market = arg("market", "KRW-XRP");
const amount = numArg("amount", 1);
const avgBuy = numArg("avgBuy", 2300);
const peak = numArg("peak", avgBuy);

const dir = ensureResources();
const posPath = path.join(dir, "positions.json");
const doc = readJson(posPath, { positions: [] });

let p = doc.positions.find(x => x.market === market);
if (!p) {
  p = { market };
  doc.positions.push(p);
}
p.amount = amount;
p.avgBuyPrice = avgBuy;
p.peakPrice = peak;
p.updatedAt = nowISO();
p.injected = true;

writeJson(posPath, doc);

console.log(`[TEST] Set position for ${market} -> ${posPath}`);
console.log(JSON.stringify(p, null, 2));
```

### scripts/workers/eventWorker.js

```javascript
/**
 * Event Worker (worker_once)
 * - Consumes resources/events.json
 * - Executes trades via TradeExecutor (OrderService + RiskManager + PositionsRepo)
 * - Marks events processed with result payload
 *
 * Important:
 * - Do NOT rely on process.cwd() (OpenClaw cron may run with different CWD)
 * - Use scripts/state/resources.js for stable paths
 */

const fs = require('fs').promises;
const { loadConfig } = require('../config');
const { UpbitClient, Logger } = require('../execution/upbitClient');
const OrderService = require('../execution/orderService');
const TradeExecutor = require('../execution/tradeExecutor');
const { ensureResources, getResourcePaths } = require('../state/resources');
const { acquireLock, releaseLock } = require('../state/lock');

const cfg = loadConfig();
const ACCESS_KEY = cfg.upbit.accessKey;
const SECRET_KEY = cfg.upbit.secretKey;

const PATHS = getResourcePaths();
const EVENTS_FILE = PATHS.eventsFile;
const WORKER_LOCK_FILE = PATHS.workerLockFile;

const LOCK_TTL_MS = cfg.trading?.workerLockTtlMs || 120000;

async function readEvents() {
  await ensureResources();
  try {
    const raw = await fs.readFile(EVENTS_FILE, 'utf8');
    const arr = JSON.parse(raw);
    return Array.isArray(arr) ? arr : [];
  } catch {
    return [];
  }
}

async function writeEvents(events) {
  await ensureResources();
  await fs.writeFile(EVENTS_FILE, JSON.stringify(events, null, 2), 'utf8');
}

function shouldProcess(e) {
  if (!e || e.processed) return false;
  // Guard: avoid re-trying forever on broken events
  const attempts = Number(e.attempts || 0);
  const maxAttempts = cfg.execution?.maxEventAttempts ?? 5;
  return attempts < maxAttempts;
}

async function workerOnce() {
  const _paths = await ensureResources();
  Logger.info(`[paths] projectRoot=${_paths.dir.replace(/\\resources$/, '')} resourcesDir=${_paths.dir}`);

  const lock = await acquireLock(WORKER_LOCK_FILE, LOCK_TTL_MS, { kind: 'worker' });
  if (!lock.ok) {
    Logger.warn(`LOCKED worker (ageMs=${lock.ageMs}) - skip`);
    return;
  }

  const started = Date.now();
  try {
    const events = await readEvents();
    const pending = events.filter(shouldProcess);
    Logger.info(`[worker] pending=${pending.length}`);

    if (pending.length === 0) {
      Logger.info('SUMMARY worker pending=0 processed=0 skipped=0 errors=0');
      return;
    }

    const client = new UpbitClient(ACCESS_KEY, SECRET_KEY);
    const orderService = new OrderService(client);
    const cooldownMin = Number(cfg.trading?.aggressive?.reentryCooldownMinutes || 0);
    const cooldownMs = cooldownMin > 0 ? cooldownMin * 60000 : 0;
    const executor = new TradeExecutor(orderService, { dryRun: !!cfg.execution?.dryRun, reentryCooldownMs: cooldownMs });

    let processed = 0;
    let skipped = 0;
    let errors = 0;

    // Event priority: ensure urgent exits fire before other actions.
    const priority = {
      STOPLOSS_HIT: 0,
      SELL_PRESSURE_HIT: 1,
      TRAILING_STOP_HIT: 2,
      TARGET_HIT: 3,
      TAKEPROFIT_HARD: 3,
      BUY_SIGNAL: 10,
    };

    // Process by priority, then chronological order (createdAt)
    pending.sort((a, b) => {
      const pa = priority[a.type] ?? 5;
      const pb = priority[b.type] ?? 5;
      if (pa !== pb) return pa - pb;
      return new Date(a.createdAt || 0).getTime() - new Date(b.createdAt || 0).getTime();
    });

    for (const e of pending) {
      e.attempts = Number(e.attempts || 0) + 1;
      e.lastAttemptAt = new Date().toISOString();

      try {
        const res = await executor.execute(e);
        e.processed = true;
        e.processedAt = new Date().toISOString();
        e.result = res;
        processed += 1;
      } catch (ex) {
        e.lastError = String(ex?.message || ex);
        Logger.error(`[worker] ERROR id=${e.id} type=${e.type} market=${e.market} msg=${e.lastError}`);
        errors += 1;
        // Keep unprocessed so it can retry (up to maxEventAttempts)
      }
    }

    // mark events array back
    await writeEvents(events);

    const dur = Date.now() - started;
    Logger.info(`[worker] processed=${processed} skipped=${skipped} errors=${errors} durationMs=${dur}`);
    Logger.info(`SUMMARY worker pending=${pending.length} processed=${processed} skipped=${skipped} errors=${errors} durationMs=${dur}`);
  } finally {
    await releaseLock(WORKER_LOCK_FILE);
  }
}

function workerLoop() {
  const interval = cfg.execution?.eventPollIntervalMs ?? 5000;
  (async function loop() {
    await workerOnce();
    setTimeout(loop, interval);
  })();
}

module.exports = { workerOnce, workerLoop };

if (require.main === module) {
  workerOnce().catch(e => {
    Logger.error(`Worker Fatal: ${e?.stack || e}`);
    process.exit(1);
  });
}
```

### scripts/workers/monitor.js

```javascript
/**
 * 새 아키텍처 기반 모니터 (monitor.js)
 * - 포지션 실시간 감시 (State-Aware)
 * - 주기적 시장 스캔
 */

const { UpbitClient, Logger } = require('../execution/upbitClient');
const marketData = require('../data/marketData');
const positionsRepo = require('../state/positionsRepo');
const strategies = require('../strategies/strategies');
const fs = require('fs').promises;
const path = require('path');
const { loadConfig } = require('../config');
const { ensureResources, getResourcePaths } = require('../state/resources');
const { acquireLock, releaseLock } = require('../state/lock');

const cfg = loadConfig();
const ACCESS_KEY = cfg.upbit.accessKey;
const SECRET_KEY = cfg.upbit.secretKey;
const EVENTS_FILE = getResourcePaths().eventsFile;
const TOPVOL_CACHE_FILE = getResourcePaths().topVolumeCacheFile;
const NEAR_COUNTER_FILE = getResourcePaths().nearCounterFile;
const HEARTBEAT_FILE = getResourcePaths().heartbeatFile;
const MONITOR_LOCK_FILE = getResourcePaths().monitorLockFile;
const IS_DEBUG = (cfg.logging?.level || 'info').toLowerCase() === 'debug';

const CONFIG = {
    priceCheckInterval: cfg.trading.priceCheckIntervalMs,
    scanInterval: cfg.trading.scanIntervalMs,
    watchlist: cfg.trading.watchlist,
    targetProfit: cfg.trading.targetProfit,
    stopLoss: cfg.trading.stopLoss,
    k: cfg.trading.volatilityBreakout.k,
    scanUniverse: cfg.trading.scanUniverse,
    topVolume: cfg.trading.topVolume,
    breakoutNearThreshold: cfg.trading.breakoutNearThreshold,
    emitWatchEvents: cfg.trading.emitWatchEvents,
    excludeMarkets: cfg.trading.excludeMarkets || [],
    lockTtlMs: cfg.trading.monitorLockTtlMs || 120000,
    eventDedupe: cfg.trading.eventDedupe || {},
};

const client = new UpbitClient(ACCESS_KEY, SECRET_KEY);
let lastScanTime = 0;

function safeNum(v, fallback = 0) {
    const n = Number(v);
    return Number.isFinite(n) ? n : fallback;
}

function quoteMarketFromCurrency(currency) {
    const quote = (cfg.trading?.topVolume?.quote || 'KRW').toUpperCase();
    return `${quote}-${currency}`;
}

async function fetchAccountsSafe() {
    try {
        return await client.request('GET', '/accounts');
    } catch (e) {
        Logger.error(`[accounts] fetch failed: ${e?.message || e}`);
        return [];
    }
}

function buildAccountIndex(accounts) {
    const idx = {};
    for (const a of (accounts || [])) {
        const currency = a?.currency;
        if (!currency || currency === 'KRW') continue;
        const market = quoteMarketFromCurrency(currency);
        idx[market] = {
            currency,
            balance: safeNum(a.balance, 0),
            locked: safeNum(a.locked, 0),
            avgBuyPrice: safeNum(a.avg_buy_price, 0),
        };
    }
    return idx;
}

async function syncPositionsFromAccounts(accountIndex) {
    // Import holdings into positions so exit logic can be applied consistently.
    const excluded = new Set((CONFIG.excludeMarkets || []).map(String));
    const markets = Object.keys(accountIndex || {}).filter(m => !excluded.has(m));
    for (const market of markets) {
        const info = accountIndex[market];
        if (!info) continue;
        const qty = safeNum(info.balance, 0);
        if (qty <= 0) continue;
        // Create an OPEN position if this bot does not know about it.
        await positionsRepo.importOpenFromAccounts(market, info.avgBuyPrice, { source: 'accounts' });
    }
}

function computePressureCounts(candles = []) {
    const bull = (candles || []).filter(c => safeNum(c.trade_price) > safeNum(c.opening_price)).length;
    const bear = (candles || []).filter(c => safeNum(c.trade_price) < safeNum(c.opening_price)).length;
    return { bull, bear, total: (candles || []).length };
}

async function readNearCounter() {
    await ensureResources();
    const raw = await fs.readFile(NEAR_COUNTER_FILE, 'utf8').catch(() => null);
    if (!raw) return { updatedAt: 0, counts: {} };
    try { return JSON.parse(raw); } catch { return { updatedAt: 0, counts: {} }; }
}

async function writeNearCounter(obj) {
    await ensureResources();
    await fs.writeFile(NEAR_COUNTER_FILE, JSON.stringify(obj, null, 2), 'utf8');
}

async function writeHeartbeat(summary) {
    await ensureResources();
    let prev = {};
    try {
        const raw = await fs.readFile(HEARTBEAT_FILE, 'utf8');
        prev = JSON.parse(raw);
    } catch {
        prev = {};
    }
    const payload = {
        ...prev,
        lastRunAt: new Date().toISOString(),
        lastSummary: summary,
    };
    await fs.writeFile(HEARTBEAT_FILE, JSON.stringify(payload, null, 2), 'utf8');
}

async function updateHeartbeat(fields) {
    await ensureResources();
    let prev = {};
    try {
        const raw = await fs.readFile(HEARTBEAT_FILE, 'utf8');
        prev = JSON.parse(raw);
    } catch {
        prev = {};
    }
    const payload = {
        ...prev,
        ...fields,
    };
    await fs.writeFile(HEARTBEAT_FILE, JSON.stringify(payload, null, 2), 'utf8');
}

async function addEvent(event) {
    try {
        const _paths = await ensureResources();
        Logger.info(`[paths] projectRoot=${_paths.dir.replace(/\\resources$/, '')} resourcesDir=${_paths.dir}`);
        const data = await fs.readFile(EVENTS_FILE, 'utf8').catch(() => '[]');
        const events = JSON.parse(data);
        const dedupeKey = `${event.type}:${event.market}`;

        // Dedupe: prevent spamming same (type,market) within TTL.
        // IMPORTANT: Dedupe even if the previous event was already processed.
        // In dryRun, /accounts holdings don't change, so the same STOPLOSS can be detected repeatedly.
        // In real trading, a successful sell should remove the holding/position, so this is safe.
        const dedupeCfg = (CONFIG.eventDedupe || {});
        const ttlMs = Number((dedupeCfg.byType && dedupeCfg.byType[event.type]) ?? dedupeCfg.ttlMs ?? 3600000);
        const since = Date.now() - (Number.isFinite(ttlMs) && ttlMs > 0 ? ttlMs : 0);
        if (ttlMs > 0 && events.some(e => e.dedupeKey === dedupeKey && new Date(e.createdAt).getTime() > since)) {
            if (IS_DEBUG) Logger.info(`[event] deduped type=${event.type} market=${event.market} ttlMs=${ttlMs}`);
            return;
        }

        events.push({
            id: `evt_${Date.now()}`,
            ...event,
            dedupeKey,
            processed: false,
            createdAt: new Date().toISOString()
        });
        await fs.writeFile(EVENTS_FILE, JSON.stringify(events, null, 2));
        Logger.warn(`📢 이벤트 등록: ${event.type} - ${event.market}`);
    } catch (err) {
        Logger.error(`Event Save Error: ${err.message}`);
    }
}


async function readTopVolCache() {
    await ensureResources();
    const raw = await fs.readFile(TOPVOL_CACHE_FILE, 'utf8').catch(() => null);
    if (!raw) return { updatedAt: 0, markets: [] };
    try { return JSON.parse(raw); } catch { return { updatedAt: 0, markets: [] }; }
}

async function writeTopVolCache(obj) {
    await ensureResources();
    await fs.writeFile(TOPVOL_CACHE_FILE, JSON.stringify(obj, null, 2), 'utf8');
}

async function getTopVolumeMarkets() {
    const tv = CONFIG.topVolume || {};
    if (!tv.enabled) return [];

    const now = Date.now();
    const cache = await readTopVolCache();
    if (cache.updatedAt && (now - cache.updatedAt) < (tv.refreshMs || 300000) && Array.isArray(cache.markets) && cache.markets.length > 0) {
        return cache.markets;
    }

    // 1) load markets (quote filter)
    const all = await marketData.getMarkets(false);
    const quote = (tv.quote || 'KRW').toUpperCase();
    const markets = all.map(m => m.market).filter(m => m.startsWith(`${quote}-`));

    // 2) fetch tickers in batches (Upbit supports multiple markets per call; keep it safe)
    const metric = tv.metric || 'acc_trade_price_24h';
    const batchSize = 100;
    let tickers = [];
    for (let i = 0; i < markets.length; i += batchSize) {
        const part = markets.slice(i, i + batchSize);
        const res = await marketData.getTickers(part);
        if (Array.isArray(res)) tickers = tickers.concat(res);
    }

    // 3) sort & pick topN
    const topN = Math.max(1, Math.floor(tv.topN || 10));
    const ranked = tickers
        .filter(t => typeof t?.[metric] === 'number')
        .sort((a, b) => b[metric] - a[metric])
        .slice(0, topN)
        .map(t => t.market);

    const excluded = new Set((CONFIG.excludeMarkets || []).map(String));
    const filteredRanked = ranked.filter(m => !excluded.has(m));

    await writeTopVolCache({ updatedAt: now, quote, metric, topN, markets: filteredRanked });
    Logger.info(`🏆 [TopVolume] refreshed (quote=${quote}, metric=${metric}, topN=${topN}) -> ${filteredRanked.join(', ')}`);
    return filteredRanked;
}

async function scanMarkets(priceMapHint = {}, scanList = null, openMarkets = new Set(), openCount = 0, lastActionMap = {}, cooldownMs = 0) {
    const universeLabel = (Array.isArray(scanList) && scanList.length > 0) ? `custom(${scanList.length})` : CONFIG.scanUniverse;
    Logger.info(`🔍 시장 스캔 시작... (universe=${universeLabel})`);
    try {
        const markets = (CONFIG.scanUniverse === 'allKrw')
            ? await marketData.getMarkets(true)
            : (Array.isArray(scanList) && scanList.length > 0
                ? scanList.map(market => ({ market }))
                : CONFIG.watchlist.map(market => ({ market })));

        const excluded = new Set((CONFIG.excludeMarkets || []).map(String));

        let scanned = 0;
        let breakoutCandidates = 0;
        let nearCandidates = 0;
        let nearBull = 0;
        let breakoutBull = 0;
        let signals = 0;

        const nearCounter = await readNearCounter();
        const counts = nearCounter.counts || {};

        // track which markets were seen in this scan
        const seen = new Set();

        for (const m of markets) {
            if (excluded.has(m.market)) continue;
            scanned += 1;
            seen.add(m.market);
            // 전략 체크 로직 (Day + 60m 확인)
            // (기존 monitor.js 로직 재활용)
            const dayCandles = await marketData.getCandles('days', m.market, 2);
            if (dayCandles.length < 2) continue;

            const current = {
                open: dayCandles[0].opening_price,
                high: dayCandles[0].high_price,
                low: dayCandles[0].low_price,
                close: (priceMapHint[m.market] ?? dayCandles[0].trade_price)
            };
            const range = dayCandles[1].high_price - dayCandles[1].low_price;

            const result = strategies.volatilityBreakout(current, range, CONFIG.k);
            const last = current.close;
            const target = result.targetPrice;
            const ratio = (typeof target === 'number' && target > 0) ? (last / target) : 0;
            const breakout = (result.signal === 'BUY');
            const aggressive = !!cfg.trading?.aggressive?.enabled;
            const entryNearTh = aggressive ? (cfg.trading.aggressive.entryNearThreshold ?? 0.99) : CONFIG.breakoutNearThreshold;
            const near = (!breakout && ratio >= entryNearTh);

            // momentum filter (aggressive): 5-minute candles
let momentumOk = true;
if (cfg.trading?.aggressive?.enabled && (breakout || near || ratio >= cfg.trading.aggressive.entryNearThreshold)) {
    momentumOk = false;
    const mc = Math.max(2, Math.min(10, cfg.trading.aggressive.momentumCandles || 3));
    const mb = Math.max(1, Math.min(mc, cfg.trading.aggressive.momentumBullMin || 2));
    const m5 = await marketData.getCandles('minutes', m.market, mc, 5);
    if (Array.isArray(m5) && m5.length > 0) {
        const bull = m5.filter(c => c.trade_price > c.opening_price).length;
        momentumOk = bull >= mb;
    }
}

// Only fetch 60m candle for candidates to reduce API calls

            let oneHourBull = false;
            if (breakout || near) {
                const sub = await marketData.getCandles('minutes', m.market, 1, 60);
                oneHourBull = Array.isArray(sub) && sub[0] ? (sub[0].trade_price > sub[0].opening_price) : false;
            }

            // order-flow pressure (aggressive)
            let pressure = { bull: 0, bear: 0, total: 0 };
            let buyPressureOk = true;
            if (aggressive && cfg.trading?.aggressive?.pressure?.enabled && (breakout || near || ratio >= cfg.trading.aggressive.entryNearThreshold)) {
                const p = cfg.trading.aggressive.pressure;
                const unit = Math.max(1, Math.min(30, p.candleUnitMinutes ?? 5));
                const pc = Math.max(1, Math.min(50, p.candles ?? 5));
                const m5 = await marketData.getCandles('minutes', m.market, pc, unit);
                pressure = computePressureCounts(m5);
                const buyMin = Math.max(1, Math.min(pc, p.buyMin ?? 2));
                buyPressureOk = pressure.bull >= buyMin;
            }

            if (breakout || near) breakoutCandidates += 1;
            if (near) {
                nearCandidates += 1;
                counts[m.market] = (counts[m.market] || 0) + 1;
                if (oneHourBull) nearBull += 1;
            } else {
                // reset if not near
                counts[m.market] = 0;
            }

            if (breakout && oneHourBull) breakoutBull += 1;

            if (IS_DEBUG) {
                Logger.info(
                    `  [scan] ${m.market} last=${Number(last).toLocaleString()} ` +
                    `target=${Number(target).toLocaleString()} ratio=${ratio.toFixed(4)} ` +
                    `breakout=${breakout} near=${near} 1hBull=${oneHourBull}` +
                    (cfg.trading?.aggressive?.enabled ? ` momentumOk=${momentumOk}` : ``) +
                    ((aggressive && cfg.trading?.aggressive?.pressure?.enabled) ? ` pressure(buy=${pressure.bull}/${pressure.total}, sell=${pressure.bear}/${pressure.total}, buyOk=${buyPressureOk})` : ``)
                );
            } else if (breakout || near) {
                // In info level, only show candidates (breakout or near-breakout)
                Logger.info(
                    `  [candidate] ${m.market} last=${Number(last).toLocaleString()} ` +
                    `target=${Number(target).toLocaleString()} ratio=${ratio.toFixed(4)} ` +
                    `breakout=${breakout} near=${near} 1hBull=${oneHourBull}` +
                    (cfg.trading?.aggressive?.enabled ? ` momentumOk=${momentumOk}` : ``) +
                    ((aggressive && cfg.trading?.aggressive?.pressure?.enabled) ? ` pressure(buy=${pressure.bull}/${pressure.total}, sell=${pressure.bear}/${pressure.total}, buyOk=${buyPressureOk})` : ``)
                );
            }


            if (near && CONFIG.emitWatchEvents) {
                await addEvent({
                    type: 'WATCH_CANDIDATE',
                    market: m.market,
                    payload: { price: last, targetPrice: target, ratio },
                    meta: { reason: 'NEAR_BREAKOUT', breakoutNearThreshold: CONFIG.breakoutNearThreshold }
                });
            }

// BUY decision
// Base: breakout + 1hBull
// Aggressive: (breakout/near) + momentumOk + buyPressureOk (+ optional pressure-only mode)
let wantEntry = (breakout);
if (aggressive && cfg.trading?.aggressive?.pressure?.enabled) {
    const p = cfg.trading.aggressive.pressure;
    if (p.entryMode === 'pressure_only') {
        const require1h = (p.requireOneHourBull ?? true);
        wantEntry = buyPressureOk && (!require1h || oneHourBull);
    } else {
        wantEntry = (breakout || near) && momentumOk && buyPressureOk;
    }
} else {
    wantEntry = (breakout) || (aggressive && near && momentumOk);
}
if (wantEntry) {
    // portfolio cap / duplicate guard
    if (openMarkets.has(m.market)) {
        if (IS_DEBUG) Logger.info(`  [scan] ${m.market} already has an open/pending position (skip)`);
    } else if (openCount >= (cfg.trading.maxPositions || 5)) {
        Logger.warn(`  [scan] ${m.market} maxPositions reached (${openCount}) - skip`);
    } else if (!oneHourBull) {
        if (IS_DEBUG) Logger.info(`  [scan] ${m.market} entryCandidate but 1hBull=false (skip)`);
    } else {
        const nowTs = Date.now();
        const lastTs = Number(lastActionMap?.[m.market] || 0);
        if (cooldownMs > 0 && lastTs > 0 && (nowTs - lastTs) < cooldownMs) {
            Logger.warn(`  [scan] ${m.market} reentry cooldown active (ageMs=${nowTs - lastTs} < cooldownMs=${cooldownMs}) - skip`);
        } else {
        await addEvent({
            type: 'BUY_SIGNAL',
            market: m.market,
            budgetKRW: cfg.trading.budgetKRW,
            payload: { price: current.close, targetPrice: result.targetPrice, ratio, breakout, near, momentumOk, pressure },
            meta: { strategy: aggressive ? 'AggressiveBreakout' : 'VolatilityBreakout' }
        });
        signals += 1;
        Logger.warn(`EVENT BUY_SIGNAL ${JSON.stringify({ market: m.market, price: current.close, targetPrice: result.targetPrice, ratio: Number(ratio.toFixed(4)), breakout, near, momentumOk, pressure })}`);
        openCount += 1;
        openMarkets.add(m.market);
        }
    }
}

        }

        // Reset counters for markets not seen this scan (optional hygiene)
        for (const key of Object.keys(counts)) {
            if (!seen.has(key)) counts[key] = 0;
        }

        await writeNearCounter({ updatedAt: Date.now(), counts });

        const summary = {
            scanned,
            breakoutCandidates,
            nearCandidates,
            nearBull,
            breakoutBull,
            signals,
        };
        Logger.info(`시장 스캔 완료 (scanned=${scanned}, breakoutCandidates=${breakoutCandidates}, near=${nearCandidates}, nearBull=${nearBull}, breakoutBull=${breakoutBull}, signals=${signals})`);
        // Always write heartbeat so operators can verify cron execution
        await writeHeartbeat(summary);

        // Last line: stable summary for OpenClaw run history
        Logger.info(`SUMMARY scanned=${scanned} breakoutCandidates=${breakoutCandidates} near=${nearCandidates} nearBull=${nearBull} breakoutBull=${breakoutBull} signals=${signals}`);
    } catch (err) {
        Logger.error(`Scan Error: ${err.message}`);
    }
}

async function monitor() {
    try {
        await ensureResources();

        // 1) Always sync holdings from /accounts so exits work even if positions.json is stale.
        const accounts = await fetchAccountsSafe();
        const accountIndex = buildAccountIndex(accounts);
        await syncPositionsFromAccounts(accountIndex);

        const data = await positionsRepo.load();
        const positions = (data.positions || []).filter(p => p.state === 'OPEN');

        // optional hint map for scanMarkets to avoid extra price calls
        const priceMap = {};

        // 시세 실시간 출력
        const topVolMarkets = await getTopVolumeMarkets();
        const monitorHoldings = (cfg.trading.monitorHoldings ?? true);
        const base = [
            ...(monitorHoldings ? positions.map(p => p.market) : []),
            ...CONFIG.watchlist,
            ...topVolMarkets
        ];
        const excluded = new Set((CONFIG.excludeMarkets || []).map(String));
        const combined = [...new Set(base)].filter(m => !excluded.has(m));
        const combinedToScan = combined;
        if (combined.length > 0) {
            const tickers = await marketData.getTickers(combined);
            // Keep identifiers ASCII-only to avoid runtime issues across environments
            tickers.forEach(t => { priceMap[t.market] = t.trade_price; });

            Logger.info(`👀 [Watch] ${CONFIG.watchlist.map(m => `${m.split('-')[1]}: ${priceMap[m]?.toLocaleString()}`).join(' | ')}`);

            await updateHeartbeat({
                lastWatchAt: new Date().toISOString(),
                lastWatch: CONFIG.watchlist.reduce((acc, m) => {
                    acc[m] = priceMap[m] ?? null;
                    return acc;
                }, {})
            });

            if ((CONFIG.topVolume?.enabled) && topVolMarkets.length > 0) {
                const tv = CONFIG.topVolume;
                Logger.info(`🏆 [TopVolume] ${tv.metric || 'acc_trade_price_24h'} Top${tv.topN || topVolMarkets.length}: ${topVolMarkets.map(m => m.split('-')[1]).join(', ')}`);
            }


            for (const pos of positions) {
                const current = priceMap[pos.market];
                if (!current) continue;
                const acct = accountIndex[pos.market];
                const entry = (acct?.avgBuyPrice && acct.avgBuyPrice > 0) ? acct.avgBuyPrice : pos.entry.avgFillPrice;
                const pnl = (entry && entry > 0) ? (current - entry) / entry : null;

                // Always compute/display pressure for holdings when aggressive pressure is enabled.
                // This also enables SELL_PRESSURE_HIT even when avg_buy_price is missing (airdrops/dust/etc.).
                if (cfg.trading?.aggressive?.enabled && cfg.trading?.aggressive?.pressure?.enabled) {
                    const p = cfg.trading.aggressive.pressure;
                    const unit = Math.max(1, Math.min(30, p.candleUnitMinutes ?? 5));
                    const pc = Math.max(1, Math.min(50, p.candles ?? 5));
                    const m5 = await marketData.getCandles('minutes', pos.market, pc, unit);
                    const pressure = computePressureCounts(m5);
                    const sellMin = Math.max(1, Math.min(pc, p.sellMin ?? 3));
                    const sellOk = pressure.bear >= sellMin;
                    Logger.info(`🧭 [HoldPressure] ${pos.market}: pressure(buy=${pressure.bull}/${pc}, sell=${pressure.bear}/${pc}, sellOk=${sellOk})`);

                    if (sellOk) {
                        // If PnL is available, STOPLOSS should still win when below SL.
                        const sl = cfg.trading.aggressive.stopLoss ?? -0.02;
                        if (typeof pnl === 'number' && pnl <= sl) {
                            await addEvent({ type: 'STOPLOSS_HIT', market: pos.market, meta: { pnl, entry, current } });
                        } else {
                            await addEvent({ type: 'SELL_PRESSURE_HIT', market: pos.market, meta: { pressure, pnl, entry, current } });
                        }
                        continue;
                    }
                }

                if (!entry || entry <= 0) {
                    Logger.warn(`[Hold] ${pos.market}: missing entry price; skip pnl-based exits`);
                    continue;
                }

                Logger.info(`💰 [Hold] ${pos.market}: ${current.toLocaleString()}원 (${(pnl * 100).toFixed(2)}%)`);

// Exit logic
if (cfg.trading?.aggressive?.enabled) {
    const ag = cfg.trading.aggressive;
    const tpHard = ag.takeProfitHard ?? 0.03;
    const tp = ag.targetProfit ?? 0.02;
    const sl = ag.stopLoss ?? -0.02;
    const actAt = ag.trailingActivateAt ?? 0.01;
    const tStop = ag.trailingStop ?? 0.01;

    // update peak price & activate trailing if conditions met
    if (pnl >= actAt) {
        await positionsRepo.updatePeak(pos.market, current, { activate: true });
    } else {
        await positionsRepo.updatePeak(pos.market, current, { activate: false });
    }

    // reload position to read peak/trailingActive (cheap local file read)
    const latest = await positionsRepo.load();
    const p2 = (latest.positions || []).find(p => p.market === pos.market && p.state === 'OPEN');
    const peak = Number(p2?.exit?.peakPrice || current);
    const trailingActive = !!p2?.exit?.trailingActive;

    if (pnl >= tpHard) {
        await addEvent({ type: 'TAKEPROFIT_HARD', market: pos.market });
    } else if (trailingActive && peak > 0) {
        const drawdown = (peak - current) / peak;
        if (drawdown >= tStop && pnl >= tp) {
            await addEvent({ type: 'TRAILING_STOP_HIT', market: pos.market, meta: { peakPrice: peak, drawdown } });
        }
    } else if (pnl <= sl) {
        await addEvent({ type: 'STOPLOSS_HIT', market: pos.market });
    }
} else {
    if (pnl >= CONFIG.targetProfit) {
        await addEvent({ type: 'TARGET_HIT', market: pos.market });
    } else if (pnl <= CONFIG.stopLoss) {
        await addEvent({ type: 'STOPLOSS_HIT', market: pos.market });
    }
}

            }
        }

        if (Date.now() - lastScanTime > CONFIG.scanInterval) {
            // Re-entry cooldown guard (aggressive)
            const cooldownMin = Number(cfg.trading?.aggressive?.reentryCooldownMinutes || 0);
            const cooldownMs = cooldownMin > 0 ? cooldownMin * 60000 : 0;
            const lastActionMap = {};
            for (const p of (data.positions || [])) {
                const times = [p?.entry?.openedAt, p?.entry?.createdAt, p?.exit?.closedAt, p?.exit?.triggeredAt].filter(Boolean);
                if (!times.length) continue;
                let maxTs = 0;
                for (const t of times) {
                    const ts = new Date(t).getTime();
                    if (Number.isFinite(ts) && ts > maxTs) maxTs = ts;
                }
                if (maxTs > 0) lastActionMap[p.market] = Math.max(lastActionMap[p.market] || 0, maxTs);
            }

            await scanMarkets(priceMap, combinedToScan, new Set(positions.map(p => p.market)), positions.length, lastActionMap, cooldownMs);
            lastScanTime = Date.now();
        }
    } catch (err) {
        Logger.error(`Monitor Error: ${err.message}`);
    }
}

async function monitorOnce() {
    const _paths = await ensureResources();
    Logger.info(`[paths] projectRoot=${_paths.dir.replace(/\resources$/, '')} resourcesDir=${_paths.dir}`);

    // prevent overlapping runs
    const lock = await acquireLock(MONITOR_LOCK_FILE, CONFIG.lockTtlMs, { kind: 'monitor' });
    if (!lock.ok) {
        Logger.warn(`LOCKED monitor (ageMs=${lock.ageMs}) - skip`);
        return;
    }
    const started = Date.now();
    try {
        await monitor();
        const dur = Date.now() - started;
        Logger.info(`DURATION monitorMs=${dur}`);
    } finally {
        await releaseLock(MONITOR_LOCK_FILE);
    }
}

function monitorLoop() {
    (async function loop() {
        await monitor();
        setTimeout(loop, CONFIG.priceCheckInterval);
    })();
}

module.exports = { monitorOnce, monitorLoop };

if (require.main === module) {
    Logger.info('🚀 Monitor Engine Started');
    monitorLoop();
}
```

### skill.js

```javascript
#!/usr/bin/env node
/**
 * OpenClaw entrypoint (skill.js)
 *
 * Commands:
 *   node skill.js monitor_once
 *   node skill.js monitor_loop
 *   node skill.js worker_once
 *   node skill.js worker_loop
 *   node skill.js smoke_test
 *
 * Config:
 *   - secrets via env (recommended): UPBIT_OPEN_API_ACCESS_KEY / UPBIT_OPEN_API_SECRET_KEY
 *   - config.json is optional; non-secret defaults can come from config.example.json
 */

const { Logger } = require('./scripts/execution/upbitClient');
const { loadConfig } = require('./scripts/config');
const { ensureResources } = require('./scripts/state/resources');
const { securityCheck } = require('./scripts/security/securityCheck');

function printHelp() {
  console.log(`Usage: node skill.js <command>

Commands:
  monitor_once   Run market scan + position check once (recommended for cron)
  monitor_loop   Run monitor loop (local/dev)
  worker_once    Process events once (recommended for cron)
  worker_loop    Run worker loop (local/dev)
  smoke_test     Validate config + hit public endpoints (no trading)

Files:
  config.json          required (do not commit)
  config.example.json  template

Examples:
  node skill.js smoke_test
  node skill.js monitor_once
  node skill.js worker_once
`);
}

async function smokeTest() {
  const cfg = loadConfig();
  const marketData = require('./scripts/data/marketData');

  Logger.info(`[smoke_test] watchlist=${cfg.trading.watchlist.join(',')}`);
  const tickers = await marketData.getTickers(cfg.trading.watchlist);
  for (const t of tickers) {
    Logger.info(`[ticker] ${t.market} ${t.trade_price}`);
  }
  Logger.info('[smoke_test] OK');
}

async function main() {
  const cmd = process.argv[2];

  if (cmd === 'security_check') {
    const result = securityCheck();
    console.log(JSON.stringify(result, null, 2));
    process.exit(result.ok ? 0 : 2);
  }
  if (!cmd || cmd === '-h' || cmd === '--help') {
    printHelp();
    process.exit(0);
  }

  try {
    // Validate config early
    loadConfig();

    // Ensure local state stores exist (resources/events.json, resources/positions.json)
    await ensureResources();

    if (cmd === 'monitor_once') {
      const { monitorOnce } = require('./scripts/workers/monitor');
      await monitorOnce();
      return;
    }
    if (cmd === 'monitor_loop') {
      const { monitorLoop } = require('./scripts/workers/monitor');
      monitorLoop();
      return;
    }
    if (cmd === 'worker_once') {
      const { workerOnce } = require('./scripts/workers/eventWorker');
      await workerOnce();
      return;
    }
    if (cmd === 'worker_loop') {
      const { workerLoop } = require('./scripts/workers/eventWorker');
      workerLoop();
      return;
    }
    if (cmd === 'smoke_test') {
      await smokeTest();
      return;
    }

    Logger.error(`Unknown command: ${cmd}`);
    printHelp();
    process.exit(1);
  } catch (err) {
    Logger.error(err?.stack || err?.message || String(err));
    process.exit(1);
  }
}

main();
```

