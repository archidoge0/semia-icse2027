---
name: prometheus
description: Query Prometheus monitoring data to check server metrics, resource usage, and system health. Use when the user asks about server status, disk space, CPU/memory usage, network stats, or any metrics collected by Prometheus. Supports HTTP Basic Auth via environment variables.
---

# Prometheus Skill

Query Prometheus monitoring data to get insights about your infrastructure.

## Environment Variables

Set in `.env` file:
- `PROMETHEUS_URL` - Prometheus server URL (e.g., `http://localhost:9090`)
- `PROMETHEUS_USER` - HTTP Basic Auth username (optional)
- `PROMETHEUS_PASSWORD` - HTTP Basic Auth password (optional)

## Usage

### Query Metrics

Use the CLI to run PromQL queries:

```bash
source .env && node scripts/cli.js query '<promql_query>'
```

### Common Examples

**Disk space usage:**
```bash
node scripts/cli.js query '100 - (node_filesystem_avail_bytes / node_filesystem_size_bytes * 100)'
```

**CPU usage:**
```bash
node scripts/cli.js query '100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)'
```

**Memory usage:**
```bash
node scripts/cli.js query '(node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / node_memory_MemTotal_bytes * 100'
```

**Load average:**
```bash
node scripts/cli.js query 'node_load1'
```

### List Metrics

Find available metrics matching a pattern:

```bash
node scripts/cli.js metrics 'node_memory_*'
```

### Series Discovery

Find time series by label selectors:

```bash
node scripts/cli.js series '{__name__=~"node_cpu_.*", instance=~".*:9100"}'
```

### Get Labels

List label names:

```bash
node scripts/cli.js labels
```

List values for a specific label:

```bash
node scripts/cli.js label-values instance
```

## Output Format

All commands output JSON for easy parsing. Use `jq` for pretty printing:

```bash
node scripts/cli.js query 'up' | jq .
```

## Common Queries Reference

| Metric | PromQL Query |
|--------|--------------|
| Disk free % | `node_filesystem_avail_bytes / node_filesystem_size_bytes * 100` |
| Disk used % | `100 - (node_filesystem_avail_bytes / node_filesystem_size_bytes * 100)` |
| CPU idle % | `avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100` |
| Memory used % | `(node_memory_MemTotal_bytes - node_memory_MemAvailable_bytes) / node_memory_MemTotal_bytes * 100` |
| Network RX | `rate(node_network_receive_bytes_total[5m])` |
| Network TX | `rate(node_network_transmit_bytes_total[5m])` |
| Uptime | `node_time_seconds - node_boot_time_seconds` |
| Service up | `up` |

## Notes

- Time range defaults to last 1 hour for instant queries
- Use range queries `[5m]` for rate calculations
- All queries return JSON with `data.result` containing the results
- Instance labels typically show `host:port` format

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "akellacom",
  "slug": "prometheus",
  "displayName": "Prometheus",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770680251127,
    "commit": "https://github.com/openclaw/skills/commit/6567ada814180129bf375a7c6847e593e6089101"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "prometheus-cli",
  "version": "1.0.0",
  "description": "CLI for querying Prometheus monitoring data",
  "type": "module",
  "engines": {
    "node": ">=18.0.0"
  },
  "scripts": {
    "query": "node scripts/cli.js query",
    "labels": "node scripts/cli.js labels",
    "alerts": "node scripts/cli.js alerts",
    "targets": "node scripts/cli.js targets"
  }
}
```

### scripts/cli.js

```javascript
#!/usr/bin/env node

/**
 * Prometheus CLI - Query Prometheus monitoring data
 * 
 * Usage:
 *   node cli.js query '<promql>'              - Run instant query
 *   node cli.js range '<promql>' <start> <end> - Run range query
 *   node cli.js labels                        - List label names
 *   node cli.js label-values <label>          - Get values for label
 *   node cli.js series '<selector>'           - Find time series
 *   node cli.js metrics [pattern]             - Get metrics metadata
 *   node cli.js alerts                        - Get active alerts
 *   node cli.js targets                       - Get scrape targets
 * 
 * Environment variables:
 *   PROMETHEUS_URL      - Prometheus server URL (required)
 *   PROMETHEUS_USER     - HTTP Basic Auth username (optional)
 *   PROMETHEUS_PASSWORD - HTTP Basic Auth password (optional)
 */

import { 
  instantQuery, 
  rangeQuery, 
  getLabels, 
  getLabelValues, 
  getSeries, 
  getMetadata,
  getAlerts,
  getTargets
} from './query.js';

const command = process.argv[2];

function output(data) {
  console.log(JSON.stringify(data, null, 2));
}

function errorExit(message) {
  console.error(`Error: ${message}`);
  process.exit(1);
}

async function main() {
  try {
    switch (command) {
      case 'query':
      case 'q': {
        const queryStr = process.argv[3];
        if (!queryStr) errorExit('Query string required');
        const result = await instantQuery(queryStr);
        output(result);
        break;
      }

      case 'range':
      case 'r': {
        const queryStr = process.argv[3];
        const start = process.argv[4];
        const end = process.argv[5];
        const step = parseInt(process.argv[6]) || 60;
        if (!queryStr || !start || !end) {
          errorExit('Usage: range <query> <start> <end> [step]');
        }
        const result = await rangeQuery(queryStr, start, end, step);
        output(result);
        break;
      }

      case 'labels':
      case 'l': {
        const result = await getLabels();
        output(result);
        break;
      }

      case 'label-values':
      case 'lv': {
        const label = process.argv[3];
        if (!label) errorExit('Label name required');
        const result = await getLabelValues(label);
        output(result);
        break;
      }

      case 'series':
      case 's': {
        const match = process.argv[3];
        if (!match) errorExit('Series selector required (e.g., \'{__name__=\"up\"}\')');
        const result = await getSeries(match);
        output(result);
        break;
      }

      case 'metrics':
      case 'm': {
        const pattern = process.argv[3] || '';
        const result = await getMetadata(pattern);
        output(result);
        break;
      }

      case 'alerts':
      case 'a': {
        const result = await getAlerts();
        output(result);
        break;
      }

      case 'targets':
      case 't': {
        const result = await getTargets();
        output(result);
        break;
      }

      case 'help':
      case 'h':
      case '--help':
      case '-h':
      default: {
        console.log(`
Prometheus CLI - Query Prometheus monitoring data

Commands:
  query <promql>           Run instant query
  range <q> <start> <end>  Run range query (timestamps in RFC3339 or Unix)
  labels                   List all label names
  label-values <label>     Get values for a specific label
  series <selector>        Find time series by label matchers
  metrics [pattern]        Get metrics metadata
  alerts                   Get active alerts
  targets                  Get scrape targets

Environment variables:
  PROMETHEUS_URL           Prometheus server URL (required)
  PROMETHEUS_USER          HTTP Basic Auth username (optional)
  PROMETHEUS_PASSWORD      HTTP Basic Auth password (optional)

Examples:
  node cli.js query 'up'
  node cli.js query '100 - (node_filesystem_avail_bytes / node_filesystem_size_bytes * 100)'
  node cli.js labels
  node cli.js label-values instance
  node cli.js series '{__name__=~"node_cpu_.*"}'
`);
        break;
      }
    }
  } catch (err) {
    errorExit(err.message);
  }
}

main();
```

### scripts/common.js

```javascript
/**
 * Common utilities for Prometheus API client
 */

/**
 * Get environment variable with optional default
 * @param {string} name - Environment variable name
 * @param {string} defaultValue - Default value if not set
 * @returns {string}
 */
export function getEnv(name, defaultValue = '') {
  return process.env[name] || defaultValue;
}

/**
 * Get Prometheus base URL from environment
 * @returns {string}
 */
export function getPrometheusUrl() {
  const url = getEnv('PROMETHEUS_URL');
  if (!url) {
    throw new Error('PROMETHEUS_URL environment variable is required');
  }
  return url.replace(/\/$/, ''); // Remove trailing slash
}

/**
 * Create authentication headers if credentials are provided
 * @returns {Object} Headers object
 */
export function createAuthHeader() {
  const headers = {
    'Accept': 'application/json'
  };
  
  const user = getEnv('PROMETHEUS_USER');
  const password = getEnv('PROMETHEUS_PASSWORD');
  
  if (user && password) {
    const auth = Buffer.from(`${user}:${password}`).toString('base64');
    headers['Authorization'] = `Basic ${auth}`;
  }
  
  return headers;
}

/**
 * Build full URL for API endpoint
 * @param {string} path - API path
 * @returns {string} Full URL
 */
export function buildUrl(path) {
  return `${getPrometheusUrl()}${path}`;
}

/**
 * Handle API response and parse JSON
 * @param {Response} response - Fetch response
 * @returns {Promise<any>} Parsed response data
 */
export async function handleResponse(response) {
  if (!response.ok) {
    const text = await response.text().catch(() => 'Unknown error');
    throw new Error(`HTTP ${response.status}: ${text}`);
  }
  
  const data = await response.json();
  
  if (data.status !== 'success') {
    throw new Error(`Prometheus error: ${data.error || 'Unknown error'}`);
  }
  
  return data.data;
}

/**
 * Format bytes to human readable string
 * @param {number} bytes - Bytes to format
 * @returns {string} Formatted string
 */
export function formatBytes(bytes) {
  if (bytes === 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB', 'TB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

/**
 * Format seconds to human readable duration
 * @param {number} seconds - Seconds to format
 * @returns {string} Formatted string
 */
export function formatDuration(seconds) {
  const days = Math.floor(seconds / 86400);
  const hours = Math.floor((seconds % 86400) / 3600);
  const mins = Math.floor((seconds % 3600) / 60);
  
  if (days > 0) return `${days}d ${hours}h`;
  if (hours > 0) return `${hours}h ${mins}m`;
  return `${mins}m`;
}
```

### scripts/query.js

```javascript
import { getEnv, createAuthHeader, handleResponse, buildUrl } from './common.js';

/**
 * Execute instant query against Prometheus
 * @param {string} query - PromQL query string
 * @param {string} time - Optional Unix timestamp
 * @returns {Promise<Object>} Query result
 */
export async function instantQuery(query, time = null) {
  const url = buildUrl('/api/v1/query');
  const params = new URLSearchParams({ query });
  if (time) params.append('time', time);
  
  const response = await fetch(`${url}?${params}`, {
    headers: createAuthHeader()
  });
  
  return handleResponse(response);
}

/**
 * Execute range query against Prometheus
 * @param {string} query - PromQL query string
 * @param {string} start - Start time (RFC3339 or Unix timestamp)
 * @param {string} end - End time (RFC3339 or Unix timestamp)
 * @param {number} step - Query resolution step width in seconds
 * @returns {Promise<Object>} Query result
 */
export async function rangeQuery(query, start, end, step = 60) {
  const url = buildUrl('/api/v1/query_range');
  const params = new URLSearchParams({ query, start, end, step: String(step) });
  
  const response = await fetch(`${url}?${params}`, {
    headers: createAuthHeader()
  });
  
  return handleResponse(response);
}

/**
 * Get label names
 * @returns {Promise<string[]>} Array of label names
 */
export async function getLabels() {
  const url = buildUrl('/api/v1/labels');
  
  const response = await fetch(url, {
    headers: createAuthHeader()
  });
  
  return handleResponse(response);
}

/**
 * Get values for a specific label
 * @param {string} label - Label name
 * @returns {Promise<string[]>} Array of label values
 */
export async function getLabelValues(label) {
  const url = buildUrl(`/api/v1/label/${encodeURIComponent(label)}/values`);
  
  const response = await fetch(url, {
    headers: createAuthHeader()
  });
  
  return handleResponse(response);
}

/**
 * Find time series by label matchers
 * @param {string} match - Series selector (e.g., '{__name__="up"}')
 * @param {string} start - Optional start time
 * @param {string} end - Optional end time
 * @returns {Promise<Object[]>} Array of series
 */
export async function getSeries(match, start = null, end = null) {
  const url = buildUrl('/api/v1/series');
  const params = new URLSearchParams();
  params.append('match[]', match);
  if (start) params.append('start', start);
  if (end) params.append('end', end);
  
  const response = await fetch(`${url}?${params}`, {
    headers: createAuthHeader()
  });
  
  return handleResponse(response);
}

/**
 * Get metadata about metrics
 * @param {string} metric - Optional metric name to filter
 * @returns {Promise<Object>} Metrics metadata
 */
export async function getMetadata(metric = '') {
  const url = buildUrl('/api/v1/metadata');
  const params = metric ? `?metric=${encodeURIComponent(metric)}` : '';
  
  const response = await fetch(`${url}${params}`, {
    headers: createAuthHeader()
  });
  
  return handleResponse(response);
}

/**
 * Get current alerts
 * @returns {Promise<Object>} Active alerts
 */
export async function getAlerts() {
  const url = buildUrl('/api/v1/alerts');
  
  const response = await fetch(url, {
    headers: createAuthHeader()
  });
  
  return handleResponse(response);
}

/**
 * Get target discovery status
 * @returns {Promise<Object>} Scrape targets
 */
export async function getTargets() {
  const url = buildUrl('/api/v1/targets');
  
  const response = await fetch(url, {
    headers: createAuthHeader()
  });
  
  return handleResponse(response);
}
```

