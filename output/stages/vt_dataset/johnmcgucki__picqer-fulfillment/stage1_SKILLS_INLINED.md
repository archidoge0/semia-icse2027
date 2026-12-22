# FutureFulfillment Picqer Dashboard v2

JSON-only API for dashboard data. No markdown responses.

## Commands

All commands return JSON. No chat explanations.

### `dashboard.fetch`
Returns complete DashboardData object with KPIs, picklists, stock, and revenue.

**Input:** `{ "command": "dashboard.fetch", "filters": { "dateFrom": "2024-01-01", "dateTo": "2024-01-31", "picker": "", "client": "" } }`

### `picklists.fetch`
Returns only picklists data (open, closed, picker stats).

**Input:** `{ "command": "picklists.fetch", "filters": {} }`

### `stock.fetch`
Returns stock movements with slow/fast mover categorization.

**Input:** `{ "command": "stock.fetch", "filters": {} }`

### `revenue.fetch`
Returns revenue per client for sell-stock clients.

**Input:** `{ "command": "revenue.fetch", "filters": {} }`

## Response Format

Always returns JSON. Example success:
```json
{
  "kpis": { "openPicklists": 42, "closedPicklists": 128, ... },
  "picklists": { "open": [...], "closed": [...], "pickerStats": [...] },
  "stock": { "rows": [...] },
  "revenue": { "perClient": [...] },
  "filtersUsed": { ... }
}
```

Example error:
```json
{ "error": "Picqer API not configured" }
```

## Security

- API key only in local .env file
- No credentials in OpenClaw config
- Access via Tailscale only

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "johnmcgucki",
  "slug": "picqer-fulfillment",
  "displayName": "honor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770854375104,
    "commit": "https://github.com/openclaw/skills/commit/55683109a301e36d7d5b55f20ebefd2ce30db9c8"
  },
  "history": []
}
```

### cron.ts

```typescript
import { processDashboardData } from './tools/data-processor.js';

// Auto-refresh every 5 minutes
const REFRESH_INTERVAL = 5 * 60 * 1000; // 5 minutes in ms

async function syncData() {
  try {
    console.log('🔄 Syncing Picqer data...');
    await processDashboardData();
    console.log('✅ Picqer data synced at', new Date().toISOString());
  } catch (e) {
    console.error('❌ Sync failed:', e);
  }
}

// Initial sync
syncData();

// Schedule recurring sync
setInterval(syncData, REFRESH_INTERVAL);

console.log('📊 FutureFulfillment Dashboard auto-refresh started (5 min intervals)');
```

### env.ts

```typescript
import 'dotenv/config';

export function getPicqerConfig() {
  const subdomain = process.env.PICQER_SUBDOMAIN;
  const apiKey = process.env.PICQER_API_KEY;
  
  if (!subdomain || !apiKey) {
    throw new Error('Picqer API not configured. Set PICQER_SUBDOMAIN and PICQER_API_KEY in .env');
  }
  
  return { subdomain, apiKey };
}
```

### index.ts

```typescript
import { Skill, Context } from '@openclaw/sdk';
import { fetchDashboardData, DashboardFilters } from './tools/data-processor.js';

export default class FutureFulfillmentDashboardSkill extends Skill {
  name = 'futurefulfillment-dashboard';
  description = 'Data API for FutureFulfillment Picqer dashboard (JSON only).';

  async execute(context: Context) {
    try {
      const { command, filters } = context.input as { 
        command: string; 
        filters?: DashboardFilters;
      };

      switch (command) {
        case 'dashboard.fetch':
          return await fetchDashboardData(filters || {});

        case 'picklists.fetch':
          return (await fetchDashboardData(filters || {})).picklists;

        case 'stock.fetch':
          return (await fetchDashboardData(filters || {})).stock;

        case 'revenue.fetch':
          return (await fetchDashboardData(filters || {})).revenue;

        default:
          return { error: `Unknown command: ${command}` };
      }
    } catch (error: any) {
      return { 
        error: error.message || 'Unknown error',
        timestamp: new Date().toISOString()
      };
    }
  }
}
```

### package.json

```json
{
  "name": "picqer-fulfillment",
  "version": "2.0.0",
  "description": "FutureFulfillment Picqer Dashboard v2 - JSON API",
  "type": "module",
  "scripts": {
    "build": "tsc",
    "dev": "tsc --watch",
    "test": "node --experimental-specifier-resolution=node dist/test.js"
  },
  "dependencies": {
    "@openclaw/sdk": "^1.0.0",
    "dotenv": "^16.3.1"
  },
  "devDependencies": {
    "@types/node": "^20.0.0",
    "typescript": "^5.0.0"
  }
}
```

### tools/dashboard-renderer.ts

```typescript
export function renderKPIs(data: any) {
  return `
## 📊 FutureFulfillment KPIs

| Metric | Value |
|--------|-------|
| Open Picklists | ${data.open_count} |
| Closed Today | ${data.closed_today} |
| Pickers Active | ${data.active_pickers} |
| Stock Movements | ${data.stock_moves} |
`;
}

export function renderPickerStats(pickers: any[]) {
  return `
## 👤 Picker Performance (Today)

| Picker | Open | Closed | Total | Efficiency |
|--------|------|--------|-------|------------|
${pickers.map(p => `| ${p.name} | ${p.open} | ${p.closed} | ${p.total} | ${p.efficiency}% |`).join('\n')}
`;
}

export function renderStockTable(movements: any[]) {
  return `
## 📦 Stock Movements by Client (Sortable)

| Client | Stock In | Stock Out | Net | Value |
|--------|----------|-----------|-----|-------|
${movements.map(m => `| ${m.client} | +${m.in} | -${m.out} | ${m.net > 0 ? `+${m.net}` : m.net} | €${m.value} |`).join('\n')}
`;
}
```

### tools/data-processor.ts

```typescript
import { PicqerAPI } from './picqer-api.js';

// Thresholds for mover classification
const FAST_MOVER_THRESHOLD = 50;
const SLOW_MOVER_THRESHOLD = 5;

// Clients whose stock we sell (configurable)
const SELL_STOCK_CLIENTS = ['Nike', 'Adidas', 'Puma', 'Reebok', 'New Balance'];

export interface DashboardFilters {
  dateFrom?: string; // ISO date
  dateTo?: string;
  picker?: string;
  client?: string;
}

export interface DashboardData {
  kpis: {
    openPicklists: number;
    closedPicklists: number;
    totalRevenue: number;
    activeClients: number;
    activePickers: number;
  };
  picklists: {
    open: any[];
    closed: any[];
    pickerStats: PickerStat[];
  };
  stock: {
    rows: StockRow[];
  };
  revenue: {
    perClient: RevenueClient[];
  };
  filtersUsed: DashboardFilters;
}

interface PickerStat {
  name: string;
  openCount: number;
  closedCount: number;
  total: number;
  efficiency: number;
}

interface StockRow {
  client: string;
  sku: string;
  productName: string;
  stockIn: number;
  stockOut: number;
  netMovement: number;
  value: number;
  speedCategory: 'fast' | 'slow' | 'normal';
}

interface RevenueClient {
  client: string;
  totalRevenue: number;
  orderCount: number;
  avgOrderValue: number;
  shippingOptions: { name: string; count: number }[];
}

export async function fetchDashboardData(filters: DashboardFilters): Promise<DashboardData> {
  const api = new PicqerAPI();

  // 1. Fetch raw data
  const [openPicklists, closedPicklists, stockMovements, orders] = await Promise.all([
    api.getPicklists({ status: 'open', ...filters }),
    api.getPicklists({ status: 'closed', ...filters }),
    api.getStockMovements(filters),
    api.getOrders(filters)
  ]);

  // 2. Process data
  const pickerStats = processPickerStats(openPicklists, closedPicklists);
  const stockRows = processStockMovements(stockMovements);
  const revenueData = processRevenue(orders);

  // 3. Compute KPIs
  const kpis = {
    openPicklists: openPicklists.length,
    closedPicklists: closedPicklists.length,
    totalRevenue: revenueData.reduce((sum, r) => sum + r.totalRevenue, 0),
    activeClients: new Set([
      ...openPicklists.map((p: any) => p.customer_name),
      ...closedPicklists.map((p: any) => p.customer_name),
      ...stockRows.map(s => s.client)
    ]).size,
    activePickers: pickerStats.length
  };

  return {
    kpis,
    picklists: {
      open: openPicklists,
      closed: closedPicklists,
      pickerStats
    },
    stock: {
      rows: stockRows
    },
    revenue: {
      perClient: revenueData
    },
    filtersUsed: filters
  };
}

function processPickerStats(openPicklists: any[], closedPicklists: any[]): PickerStat[] {
  const pickerMap = new Map<string, { open: number; closed: number }>();

  // Process open
  openPicklists.forEach((pl: any) => {
    const picker = pl.assigned_to || 'Unassigned';
    if (!pickerMap.has(picker)) {
      pickerMap.set(picker, { open: 0, closed: 0 });
    }
    pickerMap.get(picker)!.open++;
  });

  // Process closed
  closedPicklists.forEach((pl: any) => {
    const picker = pl.assigned_to || 'Unassigned';
    if (!pickerMap.has(picker)) {
      pickerMap.set(picker, { open: 0, closed: 0 });
    }
    pickerMap.get(picker)!.closed++;
  });

  // Calculate stats
  return Array.from(pickerMap.entries()).map(([name, stats]) => {
    const total = stats.open + stats.closed;
    return {
      name,
      openCount: stats.open,
      closedCount: stats.closed,
      total,
      efficiency: total > 0 ? Math.round((stats.closed / total) * 100) : 0
    };
  }).sort((a, b) => b.efficiency - a.efficiency);
}

function processStockMovements(movements: any[]): StockRow[] {
  const stockMap = new Map<string, {
    client: string;
    sku: string;
    productName: string;
    in: number;
    out: number;
    value: number;
  }>();

  movements.forEach((move: any) => {
    const key = `${move.client_name || 'Unknown'}_${move.productcode || 'N/A'}`;
    
    if (!stockMap.has(key)) {
      stockMap.set(key, {
        client: move.client_name || 'Unknown',
        sku: move.productcode || 'N/A',
        productName: move.product_name || 'Unknown Product',
        in: 0,
        out: 0,
        value: 0
      });
    }

    const stats = stockMap.get(key)!;
    
    if (move.type === 'in' || move.amount > 0) {
      stats.in += Math.abs(move.amount || 0);
    } else {
      stats.out += Math.abs(move.amount || 0);
    }
    
    stats.value += move.value || 0;
  });

  return Array.from(stockMap.values()).map(stats => {
    const netMovement = stats.in - stats.out;
    let speedCategory: 'fast' | 'slow' | 'normal' = 'normal';
    
    if (netMovement >= FAST_MOVER_THRESHOLD) {
      speedCategory = 'fast';
    } else if (netMovement <= SLOW_MOVER_THRESHOLD) {
      speedCategory = 'slow';
    }

    return {
      client: stats.client,
      sku: stats.sku,
      productName: stats.productName,
      stockIn: stats.in,
      stockOut: stats.out,
      netMovement,
      value: stats.value,
      speedCategory
    };
  }).sort((a, b) => b.netMovement - a.netMovement);
}

function processRevenue(orders: any[]): RevenueClient[] {
  const clientMap = new Map<string, {
    totalRevenue: number;
    orderCount: number;
    shippingOptions: Map<string, number>;
  }>();

  orders.forEach((order: any) => {
    const client = order.customer_name || 'Unknown';
    
    // Only include clients whose stock we sell
    const isSellStockClient = SELL_STOCK_CLIENTS.some(c => 
      client.toLowerCase().includes(c.toLowerCase())
    );
    
    if (!isSellStockClient) return;

    if (!clientMap.has(client)) {
      clientMap.set(client, {
        totalRevenue: 0,
        orderCount: 0,
        shippingOptions: new Map()
      });
    }

    const stats = clientMap.get(client)!;
    stats.totalRevenue += order.totalprice || 0;
    stats.orderCount++;

    const shippingMethod = order.shipping_method || 'Unknown';
    stats.shippingOptions.set(
      shippingMethod, 
      (stats.shippingOptions.get(shippingMethod) || 0) + 1
    );
  });

  return Array.from(clientMap.entries()).map(([client, stats]) => ({
    client,
    totalRevenue: stats.totalRevenue,
    orderCount: stats.orderCount,
    avgOrderValue: stats.orderCount > 0 ? stats.totalRevenue / stats.orderCount : 0,
    shippingOptions: Array.from(stats.shippingOptions.entries())
      .map(([name, count]) => ({ name, count }))
      .sort((a, b) => b.count - a.count)
  })).sort((a, b) => b.totalRevenue - a.totalRevenue);
}
```

### tools/picqer-api.ts

```typescript
import { getPicqerConfig } from '../env.js';

export class PicqerAPI {
  private async apiRequest(path: string, searchParams?: Record<string, string>) {
    const { subdomain, apiKey } = getPicqerConfig();
    const url = new URL(`https://${subdomain}.picqer.com/api/v1${path}`);
    
    if (searchParams) {
      Object.entries(searchParams).forEach(([k, v]) => {
        if (v) url.searchParams.set(k, v);
      });
    }

    const res = await fetch(url.toString(), {
      headers: {
        'Authorization': `Basic ${Buffer.from(`${apiKey}:`).toString('base64')}`,
        'User-Agent': 'FutureFulfillment-Dashboard (internal)'
      }
    });

    if (!res.ok) {
      throw new Error(`Picqer API ${path} failed: ${res.status} ${res.statusText}`);
    }
    return res.json();
  }

  // Picklists
  async getPicklists(params?: { status?: 'open' | 'closed'; dateFrom?: string; dateTo?: string; picker?: string }) {
    const searchParams: Record<string, string> = {};
    if (params?.status) searchParams.status = params.status;
    if (params?.dateFrom) searchParams.datefrom = params.dateFrom;
    if (params?.dateTo) searchParams.dateto = params.dateTo;
    
    const data = await this.apiRequest('/picklists', searchParams);
    
    // Client-side filter for picker if specified
    if (params?.picker && Array.isArray(data)) {
      return data.filter((pl: any) => 
        (pl.assigned_to || '').toLowerCase().includes(params.picker!.toLowerCase())
      );
    }
    return data;
  }

  // Stock movements
  async getStockMovements(params?: { dateFrom?: string; dateTo?: string; client?: string }) {
    const searchParams: Record<string, string> = {};
    if (params?.dateFrom) searchParams.datefrom = params.dateFrom;
    if (params?.dateTo) searchParams.dateto = params.dateTo;
    
    const data = await this.apiRequest('/stock_movements', searchParams);
    
    // Client-side filter for client if specified
    if (params?.client && Array.isArray(data)) {
      return data.filter((sm: any) => 
        (sm.client_name || '').toLowerCase().includes(params.client!.toLowerCase())
      );
    }
    return data;
  }

  // Orders (for revenue)
  async getOrders(params?: { dateFrom?: string; dateTo?: string; client?: string }) {
    const searchParams: Record<string, string> = {};
    if (params?.dateFrom) searchParams.datefrom = params.dateFrom;
    if (params?.dateTo) searchParams.dateto = params.dateTo;
    
    const data = await this.apiRequest('/orders', searchParams);
    
    if (params?.client && Array.isArray(data)) {
      return data.filter((o: any) => 
        (o.customer_name || '').toLowerCase().includes(params.client!.toLowerCase())
      );
    }
    return data;
  }

  // Clients
  async getClients() {
    return this.apiRequest('/customers');
  }

  // Products (for value calculations)
    async getProducts() {
    return this.apiRequest('/products');
  }
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "node",
    "outDir": "./dist",
    "rootDir": "./",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "declaration": true,
    "resolveJsonModule": true
  },
  "include": ["**/*.ts"],
  "exclude": ["node_modules", "dist"]
}
```

