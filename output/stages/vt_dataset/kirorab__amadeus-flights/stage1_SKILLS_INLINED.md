---
name: flights
description: Query flight offers (price, schedule, availability) via Amadeus API. Use when user asks about flight/机票/航班 prices, schedules, or availability.
metadata: {"openclaw":{"emoji":"✈️","requires":{"bins":["node"],"env":["AMADEUS_API_KEY","AMADEUS_API_SECRET"]}}}
---

# Flight Query (Amadeus)

Query real-time flight offers including price, schedule, stops, and seat availability.

## Setup

Set environment variables (or hardcoded defaults are used):

```bash
export AMADEUS_API_KEY=your_key
export AMADEUS_API_SECRET=your_secret
# For production (real data):
export AMADEUS_BASE_URL=https://api.amadeus.com
```

## Query Flights

```bash
node {baseDir}/scripts/query.mjs <FROM_IATA> <TO_IATA> [-d YYYY-MM-DD] [options]
```

### Examples

```bash
# Hong Kong to Shanghai
node {baseDir}/scripts/query.mjs HKG PVG -d 2026-02-25

# Direct flights only
node {baseDir}/scripts/query.mjs SWA HGH -d 2026-02-24 --direct

# Business class
node {baseDir}/scripts/query.mjs HKG PVG -d 2026-02-25 -c BUSINESS

# JSON output
node {baseDir}/scripts/query.mjs HKG PVG -d 2026-02-25 --json
```

### Options

- `-d, --date <YYYY-MM-DD>`: Departure date (default: today)
- `-a, --adults <n>`: Number of adults (default: 1)
- `-c, --class <class>`: ECONOMY, PREMIUM_ECONOMY, BUSINESS, FIRST
- `--direct`: Non-stop flights only
- `-n, --max <n>`: Max results (default: 20)
- `--currency <code>`: Currency code (default: CNY)
- `--json`: Raw JSON output

## Airport Lookup

```bash
node {baseDir}/scripts/airports.mjs 揭阳    # → SWA
node {baseDir}/scripts/airports.mjs 杭州    # → HGH
node {baseDir}/scripts/airports.mjs tokyo   # API lookup
```

Built-in mappings for 40+ Chinese cities. Falls back to Amadeus API for others.

## Notes

- Test environment returns simulated data; production returns real prices
- Switch to production: set `AMADEUS_BASE_URL=https://api.amadeus.com`
- Free tier: 2000 calls/month (production)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kirorab",
  "slug": "amadeus-flights",
  "displayName": "Amadeus Flight Query",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771825805878,
    "commit": "https://github.com/openclaw/skills/commit/46e53d634fe11391520876a2a0376b8fd868b660"
  },
  "history": []
}
```

### scripts/airports.mjs

```
#!/usr/bin/env node
// Lookup airport IATA codes via Amadeus API
const API_KEY = process.env.AMADEUS_API_KEY || 'nK2MnRGXXe9hL9leXxitRTcunkuTGxvK';
const API_SECRET = process.env.AMADEUS_API_SECRET || '8YBuqJY1txzZN4l0';
const BASE = process.env.AMADEUS_BASE_URL || 'https://test.api.amadeus.com';

const keyword = process.argv[2];
if (!keyword) {
  console.error('Usage: airports.mjs <city or airport name>');
  console.error('Example: airports.mjs 揭阳');
  process.exit(1);
}

// Common Chinese city → IATA mappings (Amadeus may not support Chinese search well)
const CN_AIRPORTS = {
  '北京': ['PEK', 'PKX'], '上海': ['PVG', 'SHA'], '广州': ['CAN'], '深圳': ['SZX'],
  '成都': ['CTU', 'TFU'], '重庆': ['CKG'], '杭州': ['HGH'], '南京': ['NKG'],
  '武汉': ['WUH'], '西安': ['XIY'], '长沙': ['CSX'], '昆明': ['KMG'],
  '厦门': ['XMN'], '青岛': ['TAO'], '大连': ['DLC'], '天津': ['TSN'],
  '郑州': ['CGO'], '沈阳': ['SHE'], '哈尔滨': ['HRB'], '海口': ['HAK'],
  '三亚': ['SYX'], '贵阳': ['KWE'], '南宁': ['NNG'], '福州': ['FOC'],
  '济南': ['TNA'], '合肥': ['HFE'], '太原': ['TYN'], '乌鲁木齐': ['URC'],
  '兰州': ['LHW'], '银川': ['INC'], '西宁': ['XNN'], '呼和浩特': ['HET'],
  '拉萨': ['LXA'], '珠海': ['ZUH'], '温州': ['WNZ'], '宁波': ['NGB'],
  '无锡': ['WUX'], '揭阳': ['SWA'], '潮汕': ['SWA'], '汕头': ['SWA'],
  '香港': ['HKG'], '澳门': ['MFM'], '台北': ['TPE', 'TSA'],
  // International
  '东京': ['NRT', 'HND'], '首尔': ['ICN', 'GMP'], '新加坡': ['SIN'],
  '曼谷': ['BKK', 'DMK'], '吉隆坡': ['KUL'], '伦敦': ['LHR', 'LGW'],
  '纽约': ['JFK', 'EWR'], '洛杉矶': ['LAX'], '巴黎': ['CDG', 'ORY'],
};

// Check local mapping first
const local = CN_AIRPORTS[keyword];
if (local) {
  console.log(`${keyword} → ${local.join(', ')}`);
  process.exit(0);
}

// If it's already an IATA code
if (/^[A-Z]{3}$/i.test(keyword)) {
  console.log(keyword.toUpperCase());
  process.exit(0);
}

// Fallback: Amadeus API
async function getToken() {
  const res = await fetch(`${BASE}/v1/security/oauth2/token`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: `grant_type=client_credentials&client_id=${API_KEY}&client_secret=${API_SECRET}`,
  });
  return (await res.json()).access_token;
}

const token = await getToken();
const res = await fetch(`${BASE}/v1/reference-data/locations?subType=AIRPORT,CITY&keyword=${encodeURIComponent(keyword)}&page[limit]=5`, {
  headers: { 'Authorization': `Bearer ${token}` },
});
const data = await res.json();

if (data.data?.length) {
  for (const loc of data.data) {
    console.log(`${loc.name} (${loc.iataCode}) - ${loc.address?.cityName || ''}, ${loc.address?.countryName || ''}`);
  }
} else {
  console.error(`No airports found for: ${keyword}`);
  process.exit(1);
}
```

### scripts/query.mjs

```
#!/usr/bin/env node
// Query flights via Amadeus API
import { parseArgs } from 'node:util';

const API_KEY = process.env.AMADEUS_API_KEY || 'nK2MnRGXXe9hL9leXxitRTcunkuTGxvK';
const API_SECRET = process.env.AMADEUS_API_SECRET || '8YBuqJY1txzZN4l0';
const BASE = process.env.AMADEUS_BASE_URL || 'https://test.api.amadeus.com'; // Change to https://api.amadeus.com for production

const { values, positionals } = parseArgs({
  options: {
    date: { type: 'string', short: 'd' },
    adults: { type: 'string', short: 'a', default: '1' },
    class: { type: 'string', short: 'c', default: '' }, // ECONOMY, PREMIUM_ECONOMY, BUSINESS, FIRST
    direct: { type: 'boolean', default: false },
    max: { type: 'string', short: 'n', default: '20' },
    json: { type: 'boolean', default: false },
    currency: { type: 'string', default: 'CNY' },
  },
  allowPositionals: true,
  strict: false,
});

const [from, to] = positionals;
if (!from || !to) {
  console.error('Usage: query.mjs <FROM_IATA> <TO_IATA> [-d YYYY-MM-DD] [--direct] [-c ECONOMY|BUSINESS]');
  console.error('Example: query.mjs HKG PVG -d 2026-02-25');
  console.error('         query.mjs SWA HGH -d 2026-02-24 --direct');
  process.exit(1);
}

const date = values.date || new Date().toLocaleDateString('sv-SE', { timeZone: 'Asia/Shanghai' });

// Get OAuth token
async function getToken() {
  const res = await fetch(`${BASE}/v1/security/oauth2/token`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: `grant_type=client_credentials&client_id=${API_KEY}&client_secret=${API_SECRET}`,
  });
  const data = await res.json();
  if (!data.access_token) {
    console.error('Auth failed:', JSON.stringify(data));
    process.exit(1);
  }
  return data.access_token;
}

// Search flights
async function searchFlights(token) {
  const params = new URLSearchParams({
    originLocationCode: from.toUpperCase(),
    destinationLocationCode: to.toUpperCase(),
    departureDate: date,
    adults: values.adults,
    max: values.max,
    currencyCode: values.currency,
  });
  if (values.direct) params.set('nonStop', 'true');
  if (values.class) params.set('travelClass', values.class.toUpperCase());

  const url = `${BASE}/v2/shopping/flight-offers?${params}`;
  console.error(`Searching: ${from.toUpperCase()} → ${to.toUpperCase()} on ${date}...`);

  const res = await fetch(url, {
    headers: { 'Authorization': `Bearer ${token}` },
  });
  const data = await res.json();

  if (data.errors) {
    console.error('API Error:', JSON.stringify(data.errors, null, 2));
    process.exit(1);
  }
  return data;
}

// Format duration: PT2H30M → 2h30m
function fmtDuration(iso) {
  if (!iso) return '--';
  return iso.replace('PT', '').replace('H', 'h').replace('M', 'm').toLowerCase();
}

// Format time: 2026-02-25T13:15:00 → 13:15
function fmtTime(dt) {
  if (!dt) return '--';
  return dt.split('T')[1]?.slice(0, 5) || dt;
}

function fmtDate(dt) {
  if (!dt) return '';
  return dt.split('T')[0];
}

const token = await getToken();
const result = await searchFlights(token);

if (values.json) {
  console.log(JSON.stringify(result, null, 2));
  process.exit(0);
}

const offers = result.data || [];
const dictionaries = result.dictionaries || {};
const carriers = dictionaries.carriers || {};

if (offers.length === 0) {
  console.log(`No flights found: ${from.toUpperCase()} → ${to.toUpperCase()} on ${date}`);
  process.exit(0);
}

console.log(`\n${from.toUpperCase()} → ${to.toUpperCase()} | ${date} | ${offers.length} offers\n`);
console.log(`| 航空公司 | 航班号 | 出发→到达 | 飞行时间 | 经停 | 价格(${values.currency}) | 舱位 | 余座 |`);
console.log('|----------|--------|-----------|----------|------|--------|------|------|');

for (const offer of offers) {
  const itin = offer.itineraries?.[0];
  if (!itin) continue;

  const segments = itin.segments || [];
  const first = segments[0];
  const last = segments[segments.length - 1];

  const airline = carriers[first?.carrierCode] || first?.carrierCode || '?';
  const flightNo = `${first?.carrierCode}${first?.number}`;
  const depart = fmtTime(first?.departure?.at);
  const arrive = fmtTime(last?.arrival?.at);
  const duration = fmtDuration(itin.duration);
  const stops = segments.length - 1;
  const stopsText = stops === 0 ? '直飞' : `经停${stops}次`;
  const price = `${offer.price?.total || '?'}`;
  const cabin = first?.travelerPricings?.[0]?.fareDetailsBySegment?.[0]?.cabin ||
    offer.travelerPricings?.[0]?.fareDetailsBySegment?.[0]?.cabin || '';
  const seats = offer.numberOfBookableSeats || '?';

  // Cross-day indicator
  const departDate = fmtDate(first?.departure?.at);
  const arriveDate = fmtDate(last?.arrival?.at);
  const crossDay = arriveDate > departDate ? '+1' : '';

  console.log(`| ${airline} | ${flightNo} | ${depart}→${arrive}${crossDay} | ${duration} | ${stopsText} | ¥${price} | ${cabin} | ${seats} |`);
}

console.log(`\n> 数据来源: Amadeus ${BASE.includes('test') ? '(测试环境-模拟数据)' : '(生产环境-实时数据)'}`);
```

