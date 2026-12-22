---
name: plausible-analytics
description: Query and analyze website analytics from Plausible Analytics. Use when you need to check real-time visitors, get page views and visitor statistics for a time period, analyze traffic sources or top pages, examine geographic distribution, or generate analytics reports and insights for websites tracked with Plausible Analytics.
metadata:
  openclaw:
    requires:
      env:
        - PLAUSIBLE_API_KEY
      bins:
        - node
    primaryEnv: PLAUSIBLE_API_KEY
---

# Plausible Analytics

## Overview

Retrieve and analyze website analytics data from Plausible Analytics API. Supports real-time visitor tracking, historical statistics, traffic source analysis, and detailed breakdowns by page, source, or country.

## Quick Start

All scripts require `PLAUSIBLE_API_KEY` environment variable. Site ID can be provided via `PLAUSIBLE_SITE_ID` environment variable or as a script argument.

```bash
# Set API key
export PLAUSIBLE_API_KEY="your-api-key"

# Quick example: Get today's stats
node scripts/stats.mjs example.com --period day
```

## Real-Time Visitors

Check how many people are currently viewing your site:

```bash
node scripts/realtime.mjs <site-id>
```

Example output:
```json
{
  "visitors": 42
}
```

## Statistics

Get page views, visitors, bounce rate, and visit duration for a time period:

```bash
node scripts/stats.mjs <site-id> [--period day|7d|30d|month|6mo|12mo] [--date YYYY-MM-DD]
```

Parameters:
- `period` - Time period to query (default: `day`)
- `date` - Specific date for the period (default: today)

Example:
```bash
# Get today's stats
node scripts/stats.mjs example.com

# Get last 7 days
node scripts/stats.mjs example.com --period 7d

# Get stats for a specific month
node scripts/stats.mjs example.com --period month --date 2026-02-01
```

Example output:
```json
{
  "results": {
    "visitors": {
      "value": 1234
    },
    "pageviews": {
      "value": 5678
    },
    "bounce_rate": {
      "value": 45
    },
    "visit_duration": {
      "value": 180
    }
  }
}
```

## Detailed Breakdown

Analyze traffic by specific dimensions (pages, sources, countries, etc.):

```bash
node scripts/breakdown.mjs <site-id> <property> [--period day|7d|30d] [--limit N]
```

Properties:
- `visit:source` - Traffic sources (Google, Twitter, direct, etc.)
- `visit:referrer` - Referring URLs
- `visit:utm_medium` / `visit:utm_source` / `visit:utm_campaign` - UTM parameters
- `visit:device` - Desktop vs Mobile
- `visit:browser` - Browser breakdown
- `visit:os` - Operating system
- `visit:country` - Countries
- `event:page` - Top pages

Example:
```bash
# Top 10 pages in the last 7 days
node scripts/breakdown.mjs example.com event:page --period 7d --limit 10

# Traffic sources today
node scripts/breakdown.mjs example.com visit:source

# Countries in the last 30 days
node scripts/breakdown.mjs example.com visit:country --period 30d
```

Example output:
```json
{
  "results": [
    {
      "page": "/",
      "visitors": 542,
      "pageviews": 1024
    },
    {
      "page": "/about",
      "visitors": 123,
      "pageviews": 145
    }
  ]
}
```

## Environment Variables

- `PLAUSIBLE_API_KEY` (required) - Your Plausible API key
- `PLAUSIBLE_SITE_ID` (optional) - Default site ID to use

## Resources

### scripts/

- `stats.mjs` - Aggregate statistics for a time period
- `realtime.mjs` - Current visitor count
- `breakdown.mjs` - Detailed breakdown by dimension

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chloepark85",
  "slug": "plausible-analytics",
  "displayName": "Plausible Analytics",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771214798729,
    "commit": "https://github.com/openclaw/skills/commit/81d37b213a6cea3cad3c13c36173c5c45d5c636e"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771214178440,
      "commit": "https://github.com/openclaw/skills/commit/43699204eae36c8e8de5095373571ddce1c3bd5d"
    }
  ]
}
```

### scripts/breakdown.mjs

```
#!/usr/bin/env node

/**
 * Get detailed breakdown for a Plausible Analytics site
 * Usage: node breakdown.mjs <site-id> <property> [--period day|7d|30d] [--limit N]
 * 
 * Properties:
 *   event:page - Top pages
 *   visit:source - Traffic sources
 *   visit:referrer - Referring URLs
 *   visit:utm_medium, visit:utm_source, visit:utm_campaign - UTM parameters
 *   visit:device - Desktop vs Mobile
 *   visit:browser - Browser breakdown
 *   visit:os - Operating system
 *   visit:country - Countries
 * 
 * Requires: PLAUSIBLE_API_KEY environment variable
 */

const apiKey = process.env.PLAUSIBLE_API_KEY;

if (!apiKey) {
  console.error('Missing PLAUSIBLE_API_KEY environment variable');
  process.exit(1);
}

const args = process.argv.slice(2);
const siteId = args[0] || process.env.PLAUSIBLE_SITE_ID;
const property = args[1];

if (!siteId || !property) {
  console.error('Usage: node breakdown.mjs <site-id> <property> [--period day|7d|30d] [--limit N]');
  console.error('\nAvailable properties:');
  console.error('  event:page - Top pages');
  console.error('  visit:source - Traffic sources');
  console.error('  visit:referrer - Referring URLs');
  console.error('  visit:utm_medium, visit:utm_source, visit:utm_campaign - UTM parameters');
  console.error('  visit:device - Desktop vs Mobile');
  console.error('  visit:browser - Browser breakdown');
  console.error('  visit:os - Operating system');
  console.error('  visit:country - Countries');
  process.exit(1);
}

// Parse arguments
let period = 'day';
let limit = 10;

for (let i = 2; i < args.length; i++) {
  if (args[i] === '--period' && args[i + 1]) {
    period = args[i + 1];
    i++;
  } else if (args[i] === '--limit' && args[i + 1]) {
    limit = parseInt(args[i + 1], 10);
    i++;
  }
}

// Build URL
const params = new URLSearchParams({
  site_id: siteId,
  period: period,
  property: property,
  limit: limit.toString()
});

const url = `https://plausible.io/api/v1/stats/breakdown?${params.toString()}`;

try {
  const response = await fetch(url, {
    headers: {
      'Authorization': `Bearer ${apiKey}`
    }
  });

  if (!response.ok) {
    const errorText = await response.text();
    console.error(`API error (${response.status}): ${errorText}`);
    process.exit(1);
  }

  const data = await response.json();
  console.log(JSON.stringify({ results: data.results }, null, 2));
} catch (error) {
  console.error(`Failed to fetch breakdown: ${error.message}`);
  process.exit(1);
}
```

### scripts/realtime.mjs

```
#!/usr/bin/env node

/**
 * Get real-time visitor count for a Plausible Analytics site
 * Usage: node realtime.mjs <site-id>
 * 
 * Requires: PLAUSIBLE_API_KEY environment variable
 */

const apiKey = process.env.PLAUSIBLE_API_KEY;

if (!apiKey) {
  console.error('Missing PLAUSIBLE_API_KEY environment variable');
  process.exit(1);
}

const siteId = process.argv[2] || process.env.PLAUSIBLE_SITE_ID;

if (!siteId) {
  console.error('Usage: node realtime.mjs <site-id>');
  process.exit(1);
}

const url = `https://plausible.io/api/v1/stats/realtime/visitors?site_id=${encodeURIComponent(siteId)}`;

try {
  const response = await fetch(url, {
    headers: {
      'Authorization': `Bearer ${apiKey}`
    }
  });

  if (!response.ok) {
    const errorText = await response.text();
    console.error(`API error (${response.status}): ${errorText}`);
    process.exit(1);
  }

  const data = await response.json();
  console.log(JSON.stringify({ visitors: data }, null, 2));
} catch (error) {
  console.error(`Failed to fetch realtime visitors: ${error.message}`);
  process.exit(1);
}
```

### scripts/stats.mjs

```
#!/usr/bin/env node

/**
 * Get aggregate statistics for a Plausible Analytics site
 * Usage: node stats.mjs <site-id> [--period day|7d|30d|month|6mo|12mo] [--date YYYY-MM-DD]
 * 
 * Requires: PLAUSIBLE_API_KEY environment variable
 */

const apiKey = process.env.PLAUSIBLE_API_KEY;

if (!apiKey) {
  console.error('Missing PLAUSIBLE_API_KEY environment variable');
  process.exit(1);
}

const args = process.argv.slice(2);
const siteId = args[0] || process.env.PLAUSIBLE_SITE_ID;

if (!siteId) {
  console.error('Usage: node stats.mjs <site-id> [--period day|7d|30d|month|6mo|12mo] [--date YYYY-MM-DD]');
  process.exit(1);
}

// Parse arguments
let period = 'day';
let date = null;

for (let i = 1; i < args.length; i++) {
  if (args[i] === '--period' && args[i + 1]) {
    period = args[i + 1];
    i++;
  } else if (args[i] === '--date' && args[i + 1]) {
    date = args[i + 1];
    i++;
  }
}

// Build URL
const params = new URLSearchParams({
  site_id: siteId,
  period: period,
  metrics: 'visitors,pageviews,bounce_rate,visit_duration'
});

if (date) {
  params.append('date', date);
}

const url = `https://plausible.io/api/v1/stats/aggregate?${params.toString()}`;

try {
  const response = await fetch(url, {
    headers: {
      'Authorization': `Bearer ${apiKey}`
    }
  });

  if (!response.ok) {
    const errorText = await response.text();
    console.error(`API error (${response.status}): ${errorText}`);
    process.exit(1);
  }

  const data = await response.json();
  console.log(JSON.stringify({ results: data.results }, null, 2));
} catch (error) {
  console.error(`Failed to fetch stats: ${error.message}`);
  process.exit(1);
}
```

