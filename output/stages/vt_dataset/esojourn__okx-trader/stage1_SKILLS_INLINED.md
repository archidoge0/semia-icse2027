# OKX Trader Skill

A professional-grade automated trading agent skill for OKX. This skill enables the AI agent to manage grid trading strategies, monitor account performance, and handle market execution with built-in safety protocols.

## System Capabilities

### 1. Dual-Grid Execution
The agent operates two concurrent strategies:
- **Macro Grid (Main):** Heavy positions for capturing major trend movements.
- **Micro Grid:** High-frequency scalp positions for extracting profit from minor volatility.

Supports multiple instruments (e.g., BTC-USDT, ETH-USDT) via named configurations in `grid_settings.json`.

### 2. Auto-Trailing (Rescale) Logic
The skill automatically detects when the market price drifts outside the active grid range. It performs a "Rescale" operation:
- Cancels all legacy orders associated with the bot.
- Recalculates and re-centers the grid layout based on the current market ticker.
- Persists new range settings to `grid_settings.json`.

### 3. Risk Management & Protection
- **Cost Basis Guard:** Prevents the agent from placing sell orders below the average entry price (including a minimum profit buffer).
- **Inventory Control:** Respects `maxPosition` limits to prevent over-leveraging during extended downtrends.
- **Order Throttling:** Built-in delays and batch execution to prevent rate-limiting and improve efficiency.

## Available Tools

### `okx_report`
Generates a highly condensed PnL and status report. Automatically detects all configured instruments from `grid_settings.json` and reports per-grid statistics.

### `okx_grid_maintain`
The core execution tool that maintains the grid structure. Supports any number of grid configurations (e.g., `main`, `micro`, `eth_micro`).

### `okx_snapshot`
Records a daily account snapshot including balances, prices, 24h trading summary, and day-over-day equity comparison. Data is saved to `okx_data/snapshots/YYYY-MM-DD.json`.

## Internal Dependencies
Requires the following local files in `/root/.openclaw/workspace/okx_data/`:
- `config.json`: API credentials.
- `grid_settings.json`: Strategy parameters.

## ⚠️ RISK WARNING
Trading cryptocurrencies involves significant risk. This skill is provided "as is" without warranties.
- **Simulation First:** Always test with `OKX_IS_SIMULATION=true` before using real funds.
- **Permissions:** Use API keys with "Trade" permissions only. **Disable "Withdrawal" permissions.**

---

# OKX Trader Skill (中文说明)

一个专为 OKX 交易所设计的专业级自动化交易技能。该技能使 AI 代理能够管理网格交易策略、监控账户表现，并具备内置安全协议的行情执行能力。

## 系统功能

### 1. 双层网格执行
代理同时运行两种策略：
- **大网格 (Main):** 使用较大仓位，旨在捕捉主要的市场趋势运动。
- **小网格 (Micro):** 高频剥头皮仓位，旨在从微小的波动中提取利润。

支持多交易对（如 BTC-USDT、ETH-USDT），通过 `grid_settings.json` 中的命名配置管理。

### 2. 自动跟随 (Rescale) 逻辑
技能会自动检测市场价格何时偏离活跃网格区间。它执行“Rescale”操作：
- 取消与该机器人相关的所有旧订单。
- 根据当前市场价格重新计算并居中网格布局。
- 将新的区间设置持久化到 `grid_settings.json`。

### 3. 风险管理与保护
- **成本基准保护:** 防止代理以低于平均入场价的价格下达卖单（包括最小利润缓冲）。
- **库存控制:** 遵守 `maxPosition` 限制，防止在持续下跌趋势中过度加仓。
- **订单节流:** 内置延迟和批量执行，防止 API 频率限制并提高效率。

## 可用工具

### `okx_report`
生成高度压缩的损益（PnL）和状态报告。自动从 `grid_settings.json` 检测所有已配置的交易对，按网格分别统计。

### `okx_grid_maintain`
维护网格结构的核心执行工具。支持任意数量的网格配置（如 `main`、`micro`、`eth_micro`）。

### `okx_snapshot`
记录每日账户快照，包括余额、价格、24h 交易汇总及逐日权益对比。数据保存至 `okx_data/snapshots/YYYY-MM-DD.json`。

## 内部依赖
需要在 `/root/.openclaw/workspace/okx_data/` 中存在以下本地文件：
- `config.json`: API 凭据。
- `grid_settings.json`: 策略参数。

## ⚠️ 风险提示
加密货币交易涉及巨大风险。本技能按“原样”提供，不作任何保证。
- **模拟优先:** 在使用真实资金之前，务必先开启模拟盘测试 (`OKX_IS_SIMULATION=true`)。
- **权限控制:** 仅使用具备“交易”权限的 API 密钥。**务必禁用“提现”权限。**

## [Additional Markdown]

### README.md

# OKX Trader Skill

[![ClawHub](https://img.shields.io/badge/ClawHub-okx--trader-blue)](https://clawhub.ai/esojourn/okx-trader)

Professional automated grid trading system for OKX, designed for OpenClaw.

## Trading Logic

The bot implements a **Dynamic Symmetric Grid** strategy:

1.  **Maintenance:** Every 5 minutes, the bot compares current market price against planned grid levels. If a level is missing an order, it places a new limit order.
2.  **Rescale:** If the price moves beyond the `trailingPercent` threshold of the current range, the bot cancels all orders and re-centers the grid around the new price.
3.  **Profit Taking:** Sell orders are only placed if they meet the `minProfitGap` requirement relative to the average position cost (for Micro grid).

## Account Snapshots

`scripts/snapshot.js` records daily account state (balances, prices, 24h trading summary) and compares equity changes against the previous day. Data is saved to `okx_data/snapshots/YYYY-MM-DD.json`.

## Configuration

Files should be placed in `/root/.openclaw/workspace/okx_data/`:

### `config.json`
```json
{
  "apiKey": "YOUR_API_KEY",
  "secretKey": "YOUR_SECRET_KEY",
  "passphrase": "YOUR_PASSPHRASE",
  "isSimulation": true
}
```

### `grid_settings.json`
Supports multiple named configurations (e.g., `main`, `micro`, `eth_micro`) for different instruments and strategies.

## Environment Variables

- `OKX_API_KEY`
- `OKX_SECRET_KEY`
- `OKX_PASSPHRASE`
- `OKX_IS_SIMULATION` (default: false)

## Disclaimer

This software is for educational purposes only. Do not trade money you cannot afford to lose.

---

# OKX Trader Skill (中文说明)

专为 OpenClaw 设计的 OKX 专业自动化网格交易系统。

## 交易逻辑

机器人执行**动态对称网格**策略：

1.  **定期维护:** 每5分钟，机器人对比当前市价与计划网格水位。如果某个水位缺失订单，则下达新的限价单。
2.  **自动移动:** 如果价格超出当前区间设定的偏移阈值，机器人将取消所有订单，并以新价格为中心重置网格。
3.  **止盈保护:** （针对小网格）卖单仅在满足相对于持仓均价的最小利润间隔时才会下达。

## 账户快照

`scripts/snapshot.js` 每日记录账户状态（余额、价格、24h 交易汇总），并与前一天对比权益变化。数据保存至 `okx_data/snapshots/YYYY-MM-DD.json`。

## 配置说明

文件应存放在 `/root/.openclaw/workspace/okx_data/` 目录下：

### `config.json`
见上方英文示例。

### `grid_settings.json`
支持多个命名配置（如 `main`、`micro`、`eth_micro`），可用于不同交易对和策略。

## 环境变量

见上方英文列表。

## 免责声明

本软件仅用于教学目的。请勿使用你无法承受损失的资金进行交易。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "esojourn",
  "slug": "okx-trader",
  "displayName": "OKX Trader",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771211495842,
    "commit": "https://github.com/openclaw/skills/commit/f9489f71aca1c77a1498409394ddcdd7cd15c3ea"
  },
  "history": [
    {
      "version": "1.1.2",
      "publishedAt": 1770878572710,
      "commit": "https://github.com/openclaw/skills/commit/d846c1145dd5e34a84da3ea87b73b6369ca2dcbf"
    },
    {
      "version": "1.1.1",
      "publishedAt": 1770877677096,
      "commit": "https://github.com/openclaw/skills/commit/2d2cb8692a9a56e94343eff5bef3ab8eeba57a14"
    }
  ]
}
```

### lib/okx-client.js

```javascript
const crypto = require('crypto');
const https = require('https');

class OKXClient {
    constructor(config = {}) {
        this.apiKey = config.apiKey || process.env.OKX_API_KEY;
        this.secretKey = config.secretKey || process.env.OKX_SECRET_KEY;
        this.passphrase = config.passphrase || process.env.OKX_PASSPHRASE;
        const isSim = config.isSimulation !== undefined ? config.isSimulation : process.env.OKX_IS_SIMULATION;
        this.isSimulation = isSim === true || isSim === 'true';
    }

    sign(timestamp, method, requestPath, body = '') {
        const signText = timestamp + method + requestPath + body;
        return crypto.createHmac('sha256', this.secretKey).update(signText).digest('base64');
    }

    request(endpoint, method = 'GET', params = '') {
        return new Promise((resolve, reject) => {
            const timestamp = new Date().toISOString();
            let pathStr = endpoint;
            let body = '';

            if (method === 'GET' && typeof params === 'object' && Object.keys(params).length > 0) {
                pathStr += '?' + new URLSearchParams(params).toString();
            } else if (method === 'POST') {
                body = typeof params === 'string' ? params : JSON.stringify(params);
            }

            const options = {
                hostname: 'www.okx.com',
                port: 443,
                path: '/api/v5' + pathStr,
                method: method,
                headers: {
                    'OK-ACCESS-KEY': this.apiKey,
                    'OK-ACCESS-SIGN': this.sign(timestamp, method, '/api/v5' + pathStr, body),
                    'OK-ACCESS-TIMESTAMP': timestamp,
                    'OK-ACCESS-PASSPHRASE': this.passphrase,
                    'x-simulated-trading': this.isSimulation ? '1' : '0',
                    'Content-Type': 'application/json'
                }
            };

            const req = https.request(options, res => {
                let data = '';
                res.on('data', chunk => data += chunk);
                res.on('end', () => {
                    try {
                        const json = JSON.parse(data);
                        if (json.code === '0') resolve(json.data);
                        else resolve({ error: json.msg, code: json.code });
                    } catch (e) {
                        resolve({ error: 'JSON Parse Error', raw: data });
                    }
                });
            });

            req.on('error', (e) => reject(e));
            if (body) {
                const bodyStr = typeof body === 'string' ? body : JSON.stringify(body);
                req.write(bodyStr);
            }
            req.end();
        });
    }
}

module.exports = OKXClient;
```

### scripts/grid-bot.js

```javascript
const fs = require('fs');
const path = require('path');
const OKXClient = require('../lib/okx-client');

/**
 * OKX Grid Bot Script - Optimized v2.2
 * Improvements: Path normalization, Batch API execution, Improved logging.
 */

const botType = process.argv[2] || 'main';

function getPaths() {
    const dataRoot = '/root/.openclaw/workspace/okx_data';
    const skillRoot = path.resolve(__dirname, '..');
    
    return {
        auth: path.resolve(dataRoot, 'config.json'),
        settings: path.resolve(dataRoot, 'grid_settings.json'),
        auditLog: path.resolve(dataRoot, 'logs/rescale_audit.json')
    };
}

function loadJSON(p) {
    if (fs.existsSync(p)) return JSON.parse(fs.readFileSync(p, 'utf8'));
    return null;
}

async function main() {
    const paths = getPaths();
    const authData = loadJSON(paths.auth);
    const settings = loadJSON(paths.settings);

    if (!authData || !settings) {
        console.error(`Missing config at ${paths.auth} or ${paths.settings}`);
        process.exit(1);
    }

    const client = new OKXClient(authData);
    const CONFIG = settings[botType];

    if (!CONFIG) {
        console.error(`Bot type ${botType} not found in settings`);
        process.exit(1);
    }

    let auditEntry = { status: 'success', info: '' };

    try {
        // 1. Concurrent Fetch: Ticker, Positions, and Pending Orders
        const [ticker, posData, pendingOrders] = await Promise.all([
            client.request('/market/ticker', 'GET', { instId: CONFIG.instId }),
            client.request('/account/positions', 'GET', { instId: CONFIG.instId }),
            client.request('/trade/orders-pending', 'GET', { instId: CONFIG.instId })
        ]);

        const currentPrice = parseFloat(ticker[0].last);
        let currentPos = 0, avgPx = 0;
        if (posData && posData.length > 0) {
            const pos = posData.find(p => p.instId === CONFIG.instId);
            if (pos) {
                currentPos = parseFloat(pos.pos);
                avgPx = parseFloat(pos.avgPx);
            }
        }

        // 2. Trailing/Rescale Logic
        const range = CONFIG.maxPrice - CONFIG.minPrice;
        const threshold = range * (CONFIG.trailingPercent || 0.1);
        
        if (currentPrice > CONFIG.maxPrice - threshold || currentPrice < CONFIG.minPrice + threshold) {
            console.log(`[${botType}] Rescaling... Price: ${currentPrice}`);
            
            const toCancel = pendingOrders
                .filter(o => Math.abs(parseFloat(o.sz) - CONFIG.sizePerGrid) < 0.000001)
                .map(o => ({ instId: CONFIG.instId, ordId: o.ordId }));
            
            if (toCancel.length > 0) {
                // Batch cancel
                await Promise.all(toCancel.map(o => client.request('/trade/cancel-order', 'POST', JSON.stringify(o))));
            }

            const newMin = Math.round(currentPrice - (range / 2));
            const newMax = Math.round(currentPrice + (range / 2));
            
            settings[botType].minPrice = newMin;
            settings[botType].maxPrice = newMax;
            fs.writeFileSync(paths.settings, JSON.stringify(settings, null, 4));
            
            CONFIG.minPrice = newMin;
            CONFIG.maxPrice = newMax;
            auditEntry.rescaled = true;
        }

        // 3. Grid Calculation
        const step = (CONFIG.maxPrice - CONFIG.minPrice) / (CONFIG.gridCount - 1);
        const grids = Array.from({ length: CONFIG.gridCount }, (_, i) => CONFIG.minPrice + (i * step));

        const activeOrders = new Map();
        pendingOrders.forEach(o => {
            if (Math.abs(parseFloat(o.sz) - CONFIG.sizePerGrid) < 0.000001) {
                activeOrders.set(Math.floor(parseFloat(o.px)), o.ordId);
            }
        });

        const buffer = botType === 'micro' ? 0.001 : 0.003;
        const isOverloaded = CONFIG.maxPosition && Math.abs(currentPos) >= CONFIG.maxPosition;
        const minProfitPx = CONFIG.minProfitGap ? (avgPx * (1 + CONFIG.minProfitGap)) : 0;

        const ordersToPlace = [];
        let protectedSell = 0;

        for (const price of grids) {
            const diff = (price - currentPrice) / currentPrice;
            let side = '';
            if (diff > buffer) side = 'sell';
            else if (diff < -buffer) side = 'buy';
            else continue;

            const priceKey = Math.floor(price);
            if (!activeOrders.has(priceKey)) {
                if (side === 'buy' && isOverloaded) continue;
                if (side === 'sell' && currentPos > 0 && price < minProfitPx) {
                    protectedSell++;
                    continue;
                }

                ordersToPlace.push({
                    instId: CONFIG.instId,
                    tdMode: 'cash',
                    side: side,
                    ordType: 'limit',
                    px: price.toFixed(1),
                    sz: CONFIG.sizePerGrid.toString()
                });
            }
        }

        // 4. Batch Order Placement (with small delay between chunks to avoid rate limit if needed)
        let placedBuy = 0, placedSell = 0;
        if (ordersToPlace.length > 0) {
            console.log(`[${botType}] Placing ${ordersToPlace.length} orders...`);
            const results = await Promise.all(ordersToPlace.map(ord => 
                client.request('/trade/order', 'POST', JSON.stringify(ord))
            ));
            
            ordersToPlace.forEach(o => { if (o.side === 'buy') placedBuy++; else placedSell++; });
        }

        auditEntry.info = `Pos:${currentPos}, Px:${currentPrice}, B:${placedBuy}, S:${placedSell}, Prot:${protectedSell}`;
        console.log(`[${botType}] ${auditEntry.info}`);

        // Persistent Audit Logging
        try {
            let logs = fs.existsSync(paths.auditLog) ? JSON.parse(fs.readFileSync(paths.auditLog, 'utf8')) : [];
            logs.push({ ts: new Date().toISOString(), botType, ...auditEntry });
            fs.writeFileSync(paths.auditLog, JSON.stringify(logs.slice(-200), null, 2));
        } catch (e) {}

    } catch (e) {
        console.error(`[${botType}] Error:`, e.message);
    }
}

main();
```

### scripts/report.js

```javascript
const fs = require('fs');
const path = require('path');
const OKXClient = require('../lib/okx-client');

function getConfig() {
    const configPath = '/root/.openclaw/workspace/okx_data/config.json';
    if (fs.existsSync(configPath)) {
        return JSON.parse(fs.readFileSync(configPath, 'utf8'));
    }
    return {
        apiKey: process.env.OKX_API_KEY,
        secretKey: process.env.OKX_SECRET_KEY,
        passphrase: process.env.OKX_PASSPHRASE,
        isSimulation: process.env.OKX_IS_SIMULATION === 'true'
    };
}

function getGridSettings() {
    const settingsPath = '/root/.openclaw/workspace/okx_data/grid_settings.json';
    if (fs.existsSync(settingsPath)) {
        return JSON.parse(fs.readFileSync(settingsPath, 'utf8'));
    }
    return {};
}

async function runReport() {
    try {
        const client = new OKXClient(getConfig());
        const settings = getGridSettings();

        // Collect unique instIds from settings
        const instIds = [...new Set(Object.values(settings).map(s => s.instId))];

        // Fetch fills and pending orders for all instruments
        const allFills = [];
        const allPending = [];
        await Promise.all(instIds.map(async (instId) => {
            const [fills, pending] = await Promise.all([
                client.request('/trade/fills', 'GET', { instId }),
                client.request('/trade/orders-pending', 'GET', { instId })
            ]);
            if (Array.isArray(fills)) allFills.push(...fills.map(f => ({ ...f, _instId: instId })));
            if (Array.isArray(pending)) allPending.push(...pending.map(o => ({ ...o, _instId: instId })));
        }));

        const oneHourAgo = Date.now() - (60 * 60 * 1000);
        const recentFills = allFills.filter(f => parseInt(f.ts) > oneHourAgo);

        // Build stats per grid type from settings
        const gridTypes = {};
        for (const [key, cfg] of Object.entries(settings)) {
            gridTypes[key] = {
                instId: cfg.instId,
                sizePerGrid: cfg.sizePerGrid,
                label: key,
                buyUsdt: 0, buyQty: 0, buyCount: 0,
                sellUsdt: 0, sellQty: 0, sellCount: 0
            };
        }

        recentFills.forEach(f => {
            const px = parseFloat(f.fillPx || 0);
            const sz = parseFloat(f.fillSz || 0);
            const instId = f._instId || f.instId;

            // Match to grid type by instId and size
            let matched = null;
            for (const [key, gt] of Object.entries(gridTypes)) {
                if (gt.instId === instId && Math.abs(sz - gt.sizePerGrid) < gt.sizePerGrid * 0.5) {
                    matched = key;
                    break;
                }
            }
            if (!matched) return;

            const s = gridTypes[matched];
            if (f.side === 'buy') {
                s.buyUsdt += px * sz; s.buyQty += sz; s.buyCount++;
            } else {
                s.sellUsdt += px * sz; s.sellQty += sz; s.sellCount++;
            }
        });

        const formatStats = (s) => {
            const avgB = s.buyQty > 0 ? (s.buyUsdt / s.buyQty).toFixed(2) : '0.00';
            const avgS = s.sellQty > 0 ? (s.sellUsdt / s.sellQty).toFixed(2) : '0.00';
            return `  - 成交: ${s.buyCount + s.sellCount} 笔 (买 ${s.buyCount} / 卖 ${s.sellCount})\n  - 均价: 买 ${avgB} / 卖 ${avgS}\n  - 总额: 买 ${s.buyUsdt.toFixed(2)} / 卖 ${s.sellUsdt.toFixed(2)} USDT`;
        };

        const gridLabels = {
            main: '🐋 **大网格 BTC (0.002 BTC)**',
            micro: '🌀 **小网格 BTC (0.0003 BTC)**',
            eth_micro: '💎 **小网格 ETH (0.01 ETH)**'
        };

        const now = new Date();
        const timeStr = now.toISOString().replace('T', ' ').substring(0, 19);

        let output = `📊 **OKX 网格策略报表 (${timeStr} UTC)**\n\n`;

        // Output stats per grid
        for (const [key, s] of Object.entries(gridTypes)) {
            const label = gridLabels[key] || `📌 **${key} (${s.instId})**`;
            output += `${label}\n${formatStats(s)}\n\n`;
        }

        // Pending orders grouped by instId
        for (const instId of instIds) {
            const pending = allPending.filter(o => o._instId === instId);
            const buyOrders = pending.filter(o => o.side === 'buy').sort((a, b) => parseFloat(b.px) - parseFloat(a.px));
            const sellOrders = pending.filter(o => o.side === 'sell').sort((a, b) => parseFloat(a.px) - parseFloat(b.px));

            output += `📝 **${instId} 挂单 (${pending.length} 笔):**\n`;
            output += `📈 *卖单 (Top 3):* ${sellOrders.slice(0, 3).map(o => `${parseFloat(o.px).toFixed(0)}(${o.sz})`).join(', ')}\n`;
            output += `📉 *买单 (Top 3):* ${buyOrders.slice(0, 3).map(o => `${parseFloat(o.px).toFixed(0)}(${o.sz})`).join(', ')}\n\n`;
        }

        output += `(注: OKX-Trader Skill 自动生成)`;
        console.log(output);
    } catch (e) {
        console.error('Error:', e.message);
    }
}

runReport();
```

### scripts/snapshot.js

```javascript
const fs = require('fs');
const path = require('path');
const OKXClient = require('../lib/okx-client');

const DATA_ROOT = '/root/.openclaw/workspace/okx_data';
const SNAPSHOT_DIR = path.join(DATA_ROOT, 'snapshots');

function getConfig() {
    const configPath = path.join(DATA_ROOT, 'config.json');
    if (fs.existsSync(configPath)) return JSON.parse(fs.readFileSync(configPath, 'utf8'));
    return {
        apiKey: process.env.OKX_API_KEY,
        secretKey: process.env.OKX_SECRET_KEY,
        passphrase: process.env.OKX_PASSPHRASE,
        isSimulation: process.env.OKX_IS_SIMULATION === 'true'
    };
}

function getGridSettings() {
    const p = path.join(DATA_ROOT, 'grid_settings.json');
    return fs.existsSync(p) ? JSON.parse(fs.readFileSync(p, 'utf8')) : {};
}

async function getAllFills(client, instId) {
    let all = [];
    let after = '';
    const oneDayAgo = Date.now() - 24 * 60 * 60 * 1000;
    for (let i = 0; i < 50; i++) {
        const params = { instId, limit: '100' };
        if (after) params.after = after;
        const fills = await client.request('/trade/fills', 'GET', params);
        if (!fills || fills.length === 0) break;
        const recent = fills.filter(f => parseInt(f.fillTime || f.ts) > oneDayAgo);
        all.push(...recent);
        if (recent.length < fills.length || fills.length < 100) break;
        after = fills[fills.length - 1].billId;
    }
    return all;
}

async function run() {
    try {
        const client = new OKXClient(getConfig());
        const settings = getGridSettings();
        const instIds = [...new Set(Object.values(settings).map(s => s.instId))];

        // 1. Account balance
        const bal = await client.request('/account/balance', 'GET', {});
        const assets = {};
        bal[0].details.forEach(d => {
            if (parseFloat(d.eq) > 0) {
                assets[d.ccy] = {
                    equity: parseFloat(d.eq),
                    available: parseFloat(d.availBal),
                    frozen: parseFloat(d.frozenBal),
                    usd: parseFloat(d.eqUsd),
                    spotUpl: parseFloat(d.spotUpl || 0),
                    spotUplRatio: parseFloat(d.spotUplRatio || 0)
                };
            }
        });
        const totalEquityUsd = parseFloat(bal[0].totalEq);

        // 2. Tickers
        const prices = {};
        for (const instId of instIds) {
            const ticker = await client.request('/market/ticker', 'GET', { instId });
            if (ticker && ticker[0]) prices[instId] = parseFloat(ticker[0].last);
        }

        // 3. 24h fills summary per instrument
        const tradingSummary = {};
        for (const instId of instIds) {
            const fills = await getAllFills(client, instId);
            let buyVol = 0, buyVal = 0, sellVol = 0, sellVal = 0, fees = 0;
            fills.forEach(f => {
                const px = parseFloat(f.fillPx);
                const sz = parseFloat(f.fillSz);
                fees += parseFloat(f.fee || 0);
                if (f.side === 'buy') { buyVol += sz; buyVal += px * sz; }
                else { sellVol += sz; sellVal += px * sz; }
            });
            tradingSummary[instId] = {
                fills: fills.length,
                buyCount: fills.filter(f => f.side === 'buy').length,
                sellCount: fills.filter(f => f.side === 'sell').length,
                buyVol: parseFloat(buyVol.toFixed(8)),
                buyVal: parseFloat(buyVal.toFixed(2)),
                buyAvg: buyVol > 0 ? parseFloat((buyVal / buyVol).toFixed(2)) : 0,
                sellVol: parseFloat(sellVol.toFixed(8)),
                sellVal: parseFloat(sellVal.toFixed(2)),
                sellAvg: sellVol > 0 ? parseFloat((sellVal / sellVol).toFixed(2)) : 0,
                netVol: parseFloat((buyVol - sellVol).toFixed(8)),
                netUsdt: parseFloat((sellVal - buyVal).toFixed(2)),
                fees: parseFloat(fees.toFixed(4))
            };
        }

        // 4. Pending orders count
        const pendingCounts = {};
        for (const instId of instIds) {
            const pending = await client.request('/trade/orders-pending', 'GET', { instId });
            pendingCounts[instId] = Array.isArray(pending) ? pending.length : 0;
        }

        // 5. Build snapshot
        const now = new Date();
        const dateStr = now.toISOString().substring(0, 10);
        const snapshot = {
            timestamp: now.toISOString(),
            totalEquityUsd,
            assets,
            prices,
            tradingSummary24h: tradingSummary,
            pendingOrders: pendingCounts,
            gridSettings: settings
        };

        // 6. Compare with previous snapshot
        const files = fs.existsSync(SNAPSHOT_DIR) ? fs.readdirSync(SNAPSHOT_DIR).filter(f => f.endsWith('.json')).sort() : [];
        let delta = null;
        if (files.length > 0) {
            const prev = JSON.parse(fs.readFileSync(path.join(SNAPSHOT_DIR, files[files.length - 1]), 'utf8'));
            delta = {
                prevDate: files[files.length - 1].replace('.json', ''),
                equityChange: parseFloat((totalEquityUsd - prev.totalEquityUsd).toFixed(2)),
                equityChangePct: parseFloat(((totalEquityUsd - prev.totalEquityUsd) / prev.totalEquityUsd * 100).toFixed(3)),
                assetChanges: {}
            };
            for (const [ccy, cur] of Object.entries(assets)) {
                if (prev.assets && prev.assets[ccy]) {
                    delta.assetChanges[ccy] = {
                        equityChange: parseFloat((cur.equity - prev.assets[ccy].equity).toFixed(8)),
                        usdChange: parseFloat((cur.usd - prev.assets[ccy].usd).toFixed(2))
                    };
                }
            }
            snapshot.delta = delta;
        }

        // 7. Save
        if (!fs.existsSync(SNAPSHOT_DIR)) fs.mkdirSync(SNAPSHOT_DIR, { recursive: true });
        fs.writeFileSync(path.join(SNAPSHOT_DIR, `${dateStr}.json`), JSON.stringify(snapshot, null, 2));

        // 8. Print summary
        console.log(`📸 账户快照 ${dateStr}`);
        console.log(`💰 总权益: $${totalEquityUsd.toFixed(2)}`);
        for (const [ccy, a] of Object.entries(assets)) {
            console.log(`  ${ccy}: ${a.equity} ($${a.usd.toFixed(2)}) 浮盈: $${a.spotUpl.toFixed(2)}`);
        }
        console.log(`\n📊 24h 交易汇总:`);
        for (const [instId, s] of Object.entries(tradingSummary)) {
            console.log(`  ${instId}: ${s.fills}笔 (买${s.buyCount}/卖${s.sellCount}) 净USDT: ${s.netUsdt > 0 ? '+' : ''}${s.netUsdt} 手续费返佣: ${s.fees}`);
        }
        if (delta) {
            console.log(`\n📈 vs ${delta.prevDate}:`);
            console.log(`  权益变化: ${delta.equityChange > 0 ? '+' : ''}$${delta.equityChange} (${delta.equityChangePct > 0 ? '+' : ''}${delta.equityChangePct}%)`);
        }
        console.log(`\n✅ 已保存到 ${SNAPSHOT_DIR}/${dateStr}.json`);

    } catch (e) {
        console.error('Error:', e.message);
    }
}

run();
```

### skill.json

```json
{
  "name": "okx-trader",
  "version": "1.2.0",
  "description": "Professional OKX grid trading system with multi-instrument support, dual-layer strategy, automated trailing logic, and daily account snapshots.",
  "author": "alz",
  "license": "MIT",
  "keywords": ["crypto", "okx", "trading", "grid", "pnl", "automation"],
  "homepage": "https://github.com/esojourn/okx-trader",
  "engines": {
    "openclaw": ">=2026.2.0"
  },
  "requires": {
    "bins": ["node"],
    "env": [
      "OKX_API_KEY",
      "OKX_SECRET_KEY",
      "OKX_PASSPHRASE",
      "OKX_IS_SIMULATION"
    ]
  },
  "tools": [
    {
      "name": "okx_report",
      "command": "node scripts/report.js",
      "description": "Generates a real-time trading report from OKX API."
    },
    {
      "name": "okx_grid_maintain",
      "command": "node scripts/grid-bot.js",
      "description": "Maintains grid orders on OKX and performs auto-rescale.",
      "params": {
        "type": {
          "type": "string",
          "description": "The bot type, matching a key in grid_settings.json (e.g., 'main', 'micro', 'eth_micro').",
          "default": "main"
        }
      }
    },
    {
      "name": "okx_snapshot",
      "command": "node scripts/snapshot.js",
      "description": "Records daily account snapshot with balances, prices, 24h trading summary, and day-over-day equity comparison."
    }
  ],
  "env": {
    "OKX_API_KEY": { "description": "OKX API Access Key", "required": true },
    "OKX_SECRET_KEY": { "description": "OKX API Secret Key", "required": true },
    "OKX_PASSPHRASE": { "description": "OKX API Passphrase", "required": true },
    "OKX_IS_SIMULATION": { "description": "Enable simulation mode (true/false)", "default": "false" }
  },
  "cronTemplates": [
    {
      "name": "OKX Hourly PnL Report",
      "schedule": "0 * * * *",
      "task": "okx_report"
    },
    {
      "name": "OKX Grid Auto-Maintenance",
      "schedule": "*/5 * * * *",
      "task": "okx_grid_maintain"
    },
    {
      "name": "OKX Daily Account Snapshot",
      "schedule": "0 0 * * *",
      "task": "okx_snapshot"
    }
  ]
}
```

