---
name: octolens
description: Query and analyze brand mentions from Octolens API. Use when the user wants to fetch mentions, track keywords, filter by source platforms (Twitter, Reddit, GitHub, LinkedIn, etc.), sentiment analysis, or analyze social media engagement. Supports complex filtering with AND/OR logic, date ranges, follower counts, and bookmarks.
license: MIT
metadata:
  author: octolens
  version: "1.0"
compatibility: Requires Node.js 18+ (for fetch API) and access to the internet
allowed-tools: Node Read
---

# Octolens API Skill

## When to use this skill

Use this skill when the user needs to:
- Fetch brand mentions from social media and other platforms
- Filter mentions by source (Twitter, Reddit, GitHub, LinkedIn, YouTube, HackerNews, DevTO, StackOverflow, Bluesky, newsletters, podcasts)
- Analyze sentiment (positive, neutral, negative)
- Filter by author follower count or engagement
- Search for specific keywords or tags
- Query mentions by date range
- List available keywords or saved views
- Apply complex filtering logic with AND/OR conditions

## API Authentication

The Octolens API requires a Bearer token for authentication. The user should provide their API key, which you'll use in the `Authorization` header:

```
Authorization: Bearer YOUR_API_KEY
```

**Important**: Always ask the user for their API key before making any API calls. Store it in a variable for subsequent requests.

## Base URL

All API endpoints use the base URL: `https://app.octolens.com/api/v1`

## Rate Limits

- **Limit**: 500 requests per hour
- **Check headers**: `X-RateLimit-*` headers indicate current usage

## Available Endpoints

### 1. POST /mentions

Fetch mentions matching keywords with optional filtering. Returns posts sorted by timestamp (newest first).

**Key Parameters:**
- `limit` (number, 1-100): Maximum results to return (default: 20)
- `cursor` (string): Pagination cursor from previous response
- `includeAll` (boolean): Include low-relevance posts (default: false)
- `view` (number): View ID to use for filtering
- `filters` (object): Filter criteria (see filtering section)

**Example Response:**
```json
{
  "data": [
    {
      "id": "abc123",
      "url": "https://twitter.com/user/status/123",
      "body": "Just discovered @YourProduct - this is exactly what I needed!",
      "source": "twitter",
      "timestamp": "2024-01-15T10:30:00Z",
      "author": "user123",
      "authorName": "John Doe",
      "authorFollowers": 5420,
      "relevance": "relevant",
      "sentiment": "positive",
      "language": "en",
      "tags": ["feature-request"],
      "keywords": [{ "id": 1, "keyword": "YourProduct" }],
      "bookmarked": false,
      "engaged": false
    }
  ],
  "cursor": "eyJsYXN0SWQiOiAiYWJjMTIzIn0="
}
```

### 2. GET /keywords

List all keywords configured for the organization.

**Example Response:**
```json
{
  "data": [
    {
      "id": 1,
      "keyword": "YourProduct",
      "platforms": ["twitter", "reddit", "github"],
      "color": "#6366f1",
      "paused": false,
      "context": "Our main product name"
    }
  ]
}
```

### 3. GET /views

List all saved views (pre-configured filters).

**Example Response:**
```json
{
  "data": [
    {
      "id": 1,
      "name": "High Priority",
      "icon": "star",
      "filters": {
        "sentiment": ["positive", "negative"],
        "source": ["twitter"]
      },
      "createdAt": "2024-01-01T00:00:00Z"
    }
  ]
}
```

## Filtering Mentions

The `/mentions` endpoint supports powerful filtering with two modes:

### Simple Mode (Implicit AND)

Put fields directly in filters. All conditions are ANDed together.

```json
{
  "filters": {
    "source": ["twitter", "linkedin"],
    "sentiment": ["positive"],
    "minXFollowers": 1000
  }
}
```
→ `source IN (twitter, linkedin) AND sentiment = positive AND followers ≥ 1000`

### Exclusions

Prefix any array field with ! to exclude values:

```json
{
  "filters": {
    "source": ["twitter"],
    "!keyword": [5, 6]
  }
}
```
→ `source = twitter AND keyword NOT IN (5, 6)`

### Advanced Mode (AND/OR Groups)

Use `operator` and `groups` for complex logic:

```json
{
  "filters": {
    "operator": "AND",
    "groups": [
      {
        "operator": "OR",
        "conditions": [
          { "source": ["twitter"] },
          { "source": ["linkedin"] }
        ]
      },
      {
        "operator": "AND",
        "conditions": [
          { "sentiment": ["positive"] },
          { "!tag": ["spam"] }
        ]
      }
    ]
  }
}
```
→ `(source = twitter OR source = linkedin) AND (sentiment = positive AND tag ≠ spam)`

### Available Filter Fields

| Field | Type | Description |
|-------|------|-------------|
| `source` | string[] | Platforms: twitter, reddit, github, linkedin, youtube, hackernews, devto, stackoverflow, bluesky, newsletter, podcast |
| `sentiment` | string[] | Values: positive, neutral, negative |
| `keyword` | string[] | Keyword IDs (get from /keywords endpoint) |
| `language` | string[] | ISO 639-1 codes: en, es, fr, de, pt, it, nl, ja, ko, zh |
| `tag` | string[] | Tag names |
| `bookmarked` | boolean | Filter bookmarked (true) or non-bookmarked (false) posts |
| `engaged` | boolean | Filter engaged (true) or non-engaged (false) posts |
| `minXFollowers` | number | Minimum Twitter follower count |
| `maxXFollowers` | number | Maximum Twitter follower count |
| `startDate` | string | ISO 8601 format (e.g., "2024-01-15T00:00:00Z") |
| `endDate` | string | ISO 8601 format |

## Using the Bundled Scripts

This skill includes helper scripts for common operations. Use them to quickly interact with the API:

### Fetch Mentions
```bash
node scripts/fetch-mentions.js YOUR_API_KEY [limit] [includeAll]
```

### List Keywords
```bash
node scripts/list-keywords.js YOUR_API_KEY
```

### List Views
```bash
node scripts/list-views.js YOUR_API_KEY
```

### Custom Filter Query
```bash
node scripts/query-mentions.js YOUR_API_KEY '{"source": ["twitter"], "sentiment": ["positive"]}' [limit]
```

### Advanced Query
```bash
node scripts/advanced-query.js YOUR_API_KEY [limit]
```

## Best Practices

1. **Always ask for the API key** before making requests
2. **Use views** when possible to leverage pre-configured filters
3. **Start with simple filters** and add complexity as needed
4. **Check rate limits** in response headers (`X-RateLimit-*`)
5. **Use pagination** with cursor for large result sets
6. **Dates must be ISO 8601** format (e.g., "2024-01-15T00:00:00Z")
7. **Get keyword IDs** from `/keywords` endpoint before filtering by keyword
8. **Use exclusions** (!) to filter out unwanted content
9. **Combine includeAll=false** with relevance filtering for quality results

## Common Use Cases

### Find positive Twitter mentions with high followers
```json
{
  "limit": 20,
  "filters": {
    "source": ["twitter"],
    "sentiment": ["positive"],
    "minXFollowers": 1000
  }
}
```

### Exclude spam and get Reddit + GitHub mentions
```json
{
  "limit": 50,
  "filters": {
    "source": ["reddit", "github"],
    "!tag": ["spam", "irrelevant"]
  }
}
```

### Complex query: (Twitter OR LinkedIn) AND positive sentiment, last 7 days
```json
{
  "limit": 30,
  "filters": {
    "operator": "AND",
    "groups": [
      {
        "operator": "OR",
        "conditions": [
          { "source": ["twitter"] },
          { "source": ["linkedin"] }
        ]
      },
      {
        "operator": "AND",
        "conditions": [
          { "sentiment": ["positive"] },
          { "startDate": "2024-01-20T00:00:00Z" }
        ]
      }
    ]
  }
}
```

## Error Handling

| Status | Error | Description |
|--------|-------|-------------|
| 401 | unauthorized | Missing or invalid API key |
| 403 | forbidden | Valid key but no permission |
| 404 | not_found | Resource (e.g., view ID) not found |
| 429 | rate_limit_exceeded | Too many requests |
| 400 | invalid_request | Malformed request body |
| 500 | internal_error | Server error, retry later |

## Step-by-Step Workflow

When a user asks to query Octolens data:

1. **Ask for API key** if not already provided
2. **Understand the request**: What are they looking for?
3. **Determine filters needed**: Source, sentiment, date range, etc.
4. **Check if a view applies**: List views first if user mentions saved filters
5. **Build the query**: Use simple mode first, advanced mode for complex logic
6. **Execute the request**: Use bundled Node.js scripts or fetch API directly
7. **Parse results**: Extract key information (author, body, sentiment, source)
8. **Handle pagination**: If more results needed, use cursor from response
9. **Present findings**: Summarize insights, highlight patterns

## Examples

### Example 1: Simple Query
**User**: "Show me positive mentions from Twitter in the last 7 days"

**Action** (using bundled script):
```bash
node scripts/query-mentions.js YOUR_API_KEY '{"source": ["twitter"], "sentiment": ["positive"], "startDate": "2024-01-20T00:00:00Z"}'
```

**Alternative** (using fetch API directly):
```javascript
const response = await fetch('https://app.octolens.com/api/v1/mentions', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${API_KEY}`,
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    limit: 20,
    filters: {
      source: ['twitter'],
      sentiment: ['positive'],
      startDate: '2024-01-20T00:00:00Z',
    },
  }),
});
const data = await response.json();
```

### Example 2: Advanced Query
**User**: "Find mentions from Reddit or GitHub, exclude spam tag, with positive or neutral sentiment"

**Action** (using bundled script):
```bash
node scripts/query-mentions.js YOUR_API_KEY '{"operator": "AND", "groups": [{"operator": "OR", "conditions": [{"source": ["reddit"]}, {"source": ["github"]}]}, {"operator": "OR", "conditions": [{"sentiment": ["positive"]}, {"sentiment": ["neutral"]}]}, {"operator": "AND", "conditions": [{"!tag": ["spam"]}]}]}'
```

**Alternative** (using fetch API directly):
```javascript
const response = await fetch('https://app.octolens.com/api/v1/mentions', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${API_KEY}`,
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    limit: 30,
    filters: {
      operator: 'AND',
      groups: [
        {
          operator: 'OR',
          conditions: [
            { source: ['reddit'] },
            { source: ['github'] },
          ],
        },
        {
          operator: 'OR',
          conditions: [
            { sentiment: ['positive'] },
            { sentiment: ['neutral'] },
          ],
        },
        {
          operator: 'AND',
          conditions: [
            { '!tag': ['spam'] },
          ],
        },
      ],
    },
  }),
});
const data = await response.json();
```

### Example 3: Get Keywords First
**User**: "Show mentions for our main product keyword"

**Actions**:
1. First, list keywords:
```bash
node scripts/list-keywords.js YOUR_API_KEY
```

2. Then query mentions with the keyword ID:
```bash
node scripts/query-mentions.js YOUR_API_KEY '{"keyword": [1]}'
```

## Tips for Agents

- **Use bundled scripts**: The Node.js scripts handle JSON parsing automatically
- **Cache keywords**: After fetching keywords once, remember them for the session
- **Explain filters**: When using complex filters, explain the logic to the user
- **Show examples**: When users are unsure, show example filter structures
- **Paginate wisely**: Ask if user wants more results before fetching next page
- **Summarize insights**: Don't just dump data, provide analysis (sentiment trends, top authors, platform distribution)

## [Additional Markdown]

### references/EXAMPLES.md

# Octolens API Usage Examples

This document provides real-world examples and workflows for common Octolens API use cases.

## Table of Contents

1. [Basic Queries](#basic-queries)
2. [Sentiment Analysis](#sentiment-analysis)
3. [Influencer Tracking](#influencer-tracking)
4. [Competitor Monitoring](#competitor-monitoring)
5. [Campaign Tracking](#campaign-tracking)
6. [Product Feedback Collection](#product-feedback-collection)
7. [Multi-Platform Analysis](#multi-platform-analysis)
8. [Pagination Workflows](#pagination-workflows)

---

## Basic Queries

### Example 1: Get Latest Mentions

Fetch the 20 most recent mentions:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 20
  }'
```

### Example 2: List All Keywords

```bash
curl "https://app.octolens.com/api/v1/keywords" \
  -H "Authorization: Bearer ${API_KEY}"
```

Response:
```json
{
  "data": [
    {"id": 1, "keyword": "MyProduct", "platforms": ["twitter", "reddit"]},
    {"id": 2, "keyword": "MyBrand", "platforms": ["twitter", "linkedin"]},
    {"id": 3, "keyword": "CompetitorA", "platforms": ["twitter"]}
  ]
}
```

### Example 3: List Saved Views

```bash
curl "https://app.octolens.com/api/v1/views" \
  -H "Authorization: Bearer ${API_KEY}"
```

---

## Sentiment Analysis

### Example 4: Positive Mentions Only

Get all positive sentiment mentions:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 50,
    "filters": {
      "sentiment": ["positive"]
    }
  }'
```

### Example 5: Negative Feedback Analysis

Get negative mentions to identify issues:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 30,
    "filters": {
      "sentiment": ["negative"],
      "engaged": false
    }
  }'
```

### Example 6: Sentiment Distribution

Get equal samples of each sentiment:

**Positive:**
```json
{"limit": 20, "filters": {"sentiment": ["positive"]}}
```

**Neutral:**
```json
{"limit": 20, "filters": {"sentiment": ["neutral"]}}
```

**Negative:**
```json
{"limit": 20, "filters": {"sentiment": ["negative"]}}
```

Then aggregate and analyze the distribution.

---

## Influencer Tracking

### Example 7: High-Follower Positive Mentions

Find positive mentions from accounts with 10k+ followers:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 25,
    "filters": {
      "sentiment": ["positive"],
      "minXFollowers": 10000,
      "source": ["twitter"]
    }
  }'
```

### Example 8: Micro-Influencer Engagement

Target micro-influencers (1k-10k followers):

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 50,
    "filters": {
      "minXFollowers": 1000,
      "maxXFollowers": 10000,
      "sentiment": ["positive", "neutral"],
      "engaged": false
    }
  }'
```

### Example 9: Macro-Influencer Mentions

Track macro-influencers (100k+ followers):

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 10,
    "filters": {
      "minXFollowers": 100000,
      "source": ["twitter", "linkedin"]
    }
  }'
```

---

## Competitor Monitoring

### Example 10: Track Competitor Mentions

Assuming keyword ID 5 is a competitor:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 30,
    "filters": {
      "keyword": [5],
      "sentiment": ["negative"]
    }
  }'
```

### Example 11: Compare Your Brand vs Competitor

**Your mentions:**
```json
{
  "limit": 50,
  "filters": {
    "keyword": [1],
    "sentiment": ["positive"]
  }
}
```

**Competitor mentions:**
```json
{
  "limit": 50,
  "filters": {
    "keyword": [5],
    "sentiment": ["positive"]
  }
}
```

Compare counts and sentiment distribution.

### Example 12: Exclude Competitor Noise

Get your mentions, excluding competitor discussions:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 40,
    "filters": {
      "keyword": [1, 2],
      "!keyword": [5, 6, 7]
    }
  }'
```

---

## Campaign Tracking

### Example 13: Product Launch Campaign

Track mentions during launch week:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 100,
    "filters": {
      "startDate": "2024-01-15T00:00:00Z",
      "endDate": "2024-01-21T23:59:59Z",
      "source": ["twitter", "linkedin", "hackernews"]
    }
  }'
```

### Example 14: Daily Campaign Monitoring

Get today's mentions (generate date dynamically):

```bash
#!/bin/bash
TODAY=$(date -u +"%Y-%m-%dT00:00:00Z")

curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{
    \"limit\": 50,
    \"filters\": {
      \"startDate\": \"$TODAY\"
    }
  }"
```

### Example 15: Weekly Digest

Get last 7 days of positive mentions:

```bash
#!/bin/bash
SEVEN_DAYS_AGO=$(date -u -v-7d +"%Y-%m-%dT%H:%M:%SZ")

curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{
    \"limit\": 100,
    \"filters\": {
      \"startDate\": \"$SEVEN_DAYS_AGO\",
      \"sentiment\": [\"positive\"]
    }
  }"
```

---

## Product Feedback Collection

### Example 16: Feature Request Identification

Get mentions tagged as feature requests:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 50,
    "filters": {
      "tag": ["feature-request"],
      "source": ["twitter", "reddit", "github"]
    }
  }'
```

### Example 17: Bug Reports

Find potential bug reports (negative sentiment + specific sources):

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 30,
    "filters": {
      "sentiment": ["negative"],
      "source": ["github", "stackoverflow", "reddit"],
      "!tag": ["spam"]
    }
  }'
```

### Example 18: Unengaged High-Priority Feedback

Find important feedback you haven't responded to:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 20,
    "filters": {
      "engaged": false,
      "minXFollowers": 1000,
      "sentiment": ["positive", "neutral"],
      "!tag": ["spam", "irrelevant"]
    }
  }'
```

---

## Multi-Platform Analysis

### Example 19: Developer Community Mentions

Get mentions from developer platforms:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 50,
    "filters": {
      "source": ["github", "stackoverflow", "hackernews", "devto"],
      "language": ["en"]
    }
  }'
```

### Example 20: Social Media vs Forums

Compare social media and forum discussions:

**Social media:**
```json
{
  "limit": 50,
  "filters": {
    "source": ["twitter", "linkedin", "bluesky"]
  }
}
```

**Forums:**
```json
{
  "limit": 50,
  "filters": {
    "source": ["reddit", "hackernews", "stackoverflow"]
  }
}
```

### Example 21: Exclude Low-Quality Platforms

Focus on high-quality sources:

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 40,
    "filters": {
      "source": ["twitter", "linkedin", "hackernews"],
      "!tag": ["spam", "bot"],
      "minXFollowers": 500
    }
  }'
```

---

## Pagination Workflows

### Example 22: Fetch All Results with Pagination

```bash
#!/bin/bash

API_KEY="your_api_key_here"
CURSOR=""
PAGE=1

while true; do
  echo "Fetching page $PAGE..."

  if [ -z "$CURSOR" ]; then
    RESPONSE=$(curl -s -X POST "https://app.octolens.com/api/v1/mentions" \
      -H "Authorization: Bearer ${API_KEY}" \
      -H "Content-Type: application/json" \
      -d '{
        "limit": 100,
        "filters": {"sentiment": ["positive"]}
      }')
  else
    RESPONSE=$(curl -s -X POST "https://app.octolens.com/api/v1/mentions" \
      -H "Authorization: Bearer ${API_KEY}" \
      -H "Content-Type: application/json" \
      -d "{
        \"limit\": 100,
        \"cursor\": \"$CURSOR\",
        \"filters\": {\"sentiment\": [\"positive\"]}
      }")
  fi

  # Extract data
  echo "$RESPONSE" | jq '.data[]' >> all_mentions.json

  # Get next cursor
  NEXT_CURSOR=$(echo "$RESPONSE" | jq -r '.cursor // empty')

  if [ -z "$NEXT_CURSOR" ]; then
    echo "No more pages. Done!"
    break
  fi

  CURSOR="$NEXT_CURSOR"
  PAGE=$((PAGE + 1))

  # Rate limit protection
  sleep 1
done
```

### Example 23: Collect Until Date

Fetch mentions until reaching a specific date:

```bash
#!/bin/bash

API_KEY="your_api_key_here"
TARGET_DATE="2024-01-01T00:00:00Z"
CURSOR=""

while true; do
  if [ -z "$CURSOR" ]; then
    RESPONSE=$(curl -s -X POST "https://app.octolens.com/api/v1/mentions" \
      -H "Authorization: Bearer ${API_KEY}" \
      -H "Content-Type: application/json" \
      -d '{"limit": 100}')
  else
    RESPONSE=$(curl -s -X POST "https://app.octolens.com/api/v1/mentions" \
      -H "Authorization: Bearer ${API_KEY}" \
      -H "Content-Type: application/json" \
      -d "{\"limit\": 100, \"cursor\": \"$CURSOR\"}")
  fi

  # Get oldest timestamp in this page
  OLDEST=$(echo "$RESPONSE" | jq -r '.data[-1].timestamp // empty')

  if [ -z "$OLDEST" ]; then
    echo "No more data"
    break
  fi

  # Save data
  echo "$RESPONSE" | jq '.data[]' >> mentions.json

  # Check if we've reached target date
  if [[ "$OLDEST" < "$TARGET_DATE" ]]; then
    echo "Reached target date: $TARGET_DATE"
    break
  fi

  CURSOR=$(echo "$RESPONSE" | jq -r '.cursor // empty')
  if [ -z "$CURSOR" ]; then
    break
  fi

  sleep 1
done
```

---

## Advanced Workflows

### Example 24: Sentiment Analysis Report

Generate a sentiment report:

```bash
#!/bin/bash

API_KEY="your_api_key_here"

echo "Fetching sentiment data..."

POSITIVE=$(curl -s -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"limit": 100, "filters": {"sentiment": ["positive"]}}' \
  | jq '.data | length')

NEUTRAL=$(curl -s -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"limit": 100, "filters": {"sentiment": ["neutral"]}}' \
  | jq '.data | length')

NEGATIVE=$(curl -s -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{"limit": 100, "filters": {"sentiment": ["negative"]}}' \
  | jq '.data | length')

TOTAL=$((POSITIVE + NEUTRAL + NEGATIVE))

echo "Sentiment Report:"
echo "================="
echo "Positive: $POSITIVE ($((POSITIVE * 100 / TOTAL))%)"
echo "Neutral:  $NEUTRAL ($((NEUTRAL * 100 / TOTAL))%)"
echo "Negative: $NEGATIVE ($((NEGATIVE * 100 / TOTAL))%)"
echo "Total:    $TOTAL"
```

### Example 25: Top Influencers Report

Find top influencers mentioning your brand:

```bash
#!/bin/bash

API_KEY="your_api_key_here"

curl -s -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 100,
    "filters": {
      "minXFollowers": 10000,
      "sentiment": ["positive", "neutral"]
    }
  }' | jq -r '.data[] | "\(.authorFollowers)\t\(.authorName)\t\(.url)"' \
  | sort -rn \
  | head -20
```

### Example 26: Daily Alert for Negative Mentions

Set up a daily alert:

```bash
#!/bin/bash

API_KEY="your_api_key_here"
TODAY=$(date -u +"%Y-%m-%dT00:00:00Z")

NEGATIVE_COUNT=$(curl -s -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer ${API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{
    \"limit\": 100,
    \"filters\": {
      \"sentiment\": [\"negative\"],
      \"startDate\": \"$TODAY\"
    }
  }" | jq '.data | length')

if [ "$NEGATIVE_COUNT" -gt 0 ]; then
  echo "⚠️  Alert: $NEGATIVE_COUNT negative mentions today!"
  # Send notification (e.g., email, Slack, etc.)
else
  echo "✅ No negative mentions today"
fi
```

---

## Tips for Complex Queries

1. **Break down complex requirements**: Start with simple filters, then combine
2. **Test incrementally**: Add one filter at a time
3. **Use jq for analysis**: Pipe responses through jq for data extraction
4. **Cache keyword IDs**: Fetch once, reuse in filters
5. **Handle pagination**: Always check for cursor in responses
6. **Rate limit awareness**: Add delays between requests in loops
7. **Date calculations**: Use shell date utilities for dynamic date ranges
8. **Combine with views**: Start with a view, then add additional filters

### references/FILTERS.md

# Octolens Filter Reference Guide

This document provides comprehensive documentation on filtering mentions in the Octolens API.

## Filter Modes

The Octolens API supports two filtering modes: **Simple Mode** and **Advanced Mode**.

### Simple Mode (Implicit AND)

In simple mode, all filter conditions are combined with AND logic. Just place fields directly in the `filters` object.

**Structure:**
```json
{
  "filters": {
    "field1": ["value1", "value2"],
    "field2": ["value3"],
    "field3": value
  }
}
```

**Logic:** `field1 IN (value1, value2) AND field2 = value3 AND field3 = value`

**Example:**
```json
{
  "filters": {
    "source": ["twitter", "linkedin"],
    "sentiment": ["positive"],
    "minXFollowers": 1000
  }
}
```

This translates to:
```
source IN (twitter, linkedin)
AND sentiment = positive
AND follower_count >= 1000
```

### Advanced Mode (AND/OR Groups)

Advanced mode allows you to create complex nested logic with AND/OR operators.

**Structure:**
```json
{
  "filters": {
    "operator": "AND",
    "groups": [
      {
        "operator": "OR",
        "conditions": [
          { "field1": ["value1"] },
          { "field2": ["value2"] }
        ]
      },
      {
        "operator": "AND",
        "conditions": [
          { "field3": ["value3"] },
          { "field4": ["value4"] }
        ]
      }
    ]
  }
}
```

**Top-level operator**: Combines all groups (AND/OR)
**Group operator**: Combines conditions within a group (AND/OR)

**Example:**
```json
{
  "filters": {
    "operator": "AND",
    "groups": [
      {
        "operator": "OR",
        "conditions": [
          { "source": ["twitter"] },
          { "source": ["linkedin"] }
        ]
      },
      {
        "operator": "AND",
        "conditions": [
          { "sentiment": ["positive"] },
          { "!tag": ["spam"] }
        ]
      }
    ]
  }
}
```

This translates to:
```
(source = twitter OR source = linkedin)
AND
(sentiment = positive AND tag != spam)
```

## Exclusion Operator (!)

You can exclude values by prefixing the field name with `!`. This works in both simple and advanced mode.

**Examples:**

```json
// Exclude spam and irrelevant tags
{
  "filters": {
    "!tag": ["spam", "irrelevant"]
  }
}
```

```json
// Get Twitter mentions, excluding keywords 5 and 6
{
  "filters": {
    "source": ["twitter"],
    "!keyword": [5, 6]
  }
}
```

```json
// Everything except negative sentiment
{
  "filters": {
    "!sentiment": ["negative"]
  }
}
```

## Available Filter Fields

### source (string[])

Filter by platform/source of the mention.

**Values:**
- `twitter` - Twitter/X posts
- `reddit` - Reddit posts and comments
- `github` - GitHub issues, PRs, discussions
- `linkedin` - LinkedIn posts
- `youtube` - YouTube comments
- `hackernews` - Hacker News posts and comments
- `devto` - Dev.to articles and comments
- `stackoverflow` - Stack Overflow questions/answers
- `bluesky` - Bluesky posts
- `newsletter` - Newsletter mentions
- `podcast` - Podcast mentions

**Examples:**
```json
// Social media only
{"source": ["twitter", "linkedin", "bluesky"]}

// Developer platforms
{"source": ["github", "stackoverflow", "hackernews"]}

// Exclude Reddit
{"!source": ["reddit"]}
```

### sentiment (string[])

Filter by sentiment analysis result.

**Values:**
- `positive` - Positive sentiment
- `neutral` - Neutral sentiment
- `negative` - Negative sentiment

**Examples:**
```json
// Positive only
{"sentiment": ["positive"]}

// Positive or neutral
{"sentiment": ["positive", "neutral"]}

// Exclude negative
{"!sentiment": ["negative"]}
```

### keyword (string[])

Filter by specific keyword IDs. Use the `/keywords` endpoint to get available keyword IDs.

**Type:** Array of keyword IDs (numbers as strings or numbers)

**Examples:**
```json
// Mentions of keyword 1
{"keyword": [1]}

// Mentions of keywords 1, 2, or 3
{"keyword": [1, 2, 3]}

// Exclude keyword 5
{"!keyword": [5]}
```

**Workflow:**
1. First call `GET /api/v1/keywords` to get keyword IDs
2. Then use those IDs in your filter

### language (string[])

Filter by language of the post (ISO 639-1 codes).

**Values:**
- `en` - English
- `es` - Spanish
- `fr` - French
- `de` - German
- `pt` - Portuguese
- `it` - Italian
- `nl` - Dutch
- `ja` - Japanese
- `ko` - Korean
- `zh` - Chinese

**Examples:**
```json
// English only
{"language": ["en"]}

// English or Spanish
{"language": ["en", "es"]}

// Exclude Japanese
{"!language": ["ja"]}
```

### tag (string[])

Filter by tags applied to mentions.

**Type:** Array of tag names (strings)

**Examples:**
```json
// Feature requests only
{"tag": ["feature-request"]}

// High priority or bug tags
{"tag": ["high-priority", "bug"]}

// Exclude spam
{"!tag": ["spam"]}
```

### bookmarked (boolean)

Filter by bookmark status.

**Values:**
- `true` - Only bookmarked mentions
- `false` - Only non-bookmarked mentions

**Examples:**
```json
// Only bookmarked
{"bookmarked": true}

// Only non-bookmarked
{"bookmarked": false}
```

### engaged (boolean)

Filter by engagement status.

**Values:**
- `true` - Only engaged mentions (you've replied/interacted)
- `false` - Only non-engaged mentions

**Examples:**
```json
// Only engaged
{"engaged": true}

// Only non-engaged
{"engaged": false}
```

### minXFollowers (number)

Minimum Twitter/X follower count for the author.

**Type:** Number (integer)

**Examples:**
```json
// Authors with at least 1000 followers
{"minXFollowers": 1000}

// Influencers (10k+)
{"minXFollowers": 10000}
```

### maxXFollowers (number)

Maximum Twitter/X follower count for the author.

**Type:** Number (integer)

**Examples:**
```json
// Small accounts only (under 1000)
{"maxXFollowers": 1000}

// Range: 1000-10000 followers
{"minXFollowers": 1000, "maxXFollowers": 10000}
```

### startDate (string)

Only return mentions from this date onwards.

**Format:** ISO 8601 timestamp (e.g., `2024-01-15T00:00:00Z`)

**Examples:**
```json
// From January 1, 2024 onwards
{"startDate": "2024-01-01T00:00:00Z"}

// Last 7 days (calculate dynamically)
{"startDate": "2024-01-20T00:00:00Z"}
```

### endDate (string)

Only return mentions up to this date.

**Format:** ISO 8601 timestamp (e.g., `2024-01-31T23:59:59Z`)

**Examples:**
```json
// Up to January 31, 2024
{"endDate": "2024-01-31T23:59:59Z"}

// Specific date range
{
  "startDate": "2024-01-01T00:00:00Z",
  "endDate": "2024-01-31T23:59:59Z"
}
```

## Common Filter Patterns

### Pattern 1: Platform-Specific Sentiment Analysis

Get positive mentions from Twitter only:
```json
{
  "filters": {
    "source": ["twitter"],
    "sentiment": ["positive"]
  }
}
```

### Pattern 2: High-Value Engagement Opportunities

Positive or neutral mentions from high-follower accounts:
```json
{
  "filters": {
    "sentiment": ["positive", "neutral"],
    "minXFollowers": 5000,
    "engaged": false
  }
}
```

### Pattern 3: Quality Content Filter

Exclude low-quality content:
```json
{
  "filters": {
    "!tag": ["spam", "irrelevant", "bot"],
    "!sentiment": ["negative"]
  }
}
```

### Pattern 4: Developer Community Feedback

Get feedback from developer platforms:
```json
{
  "filters": {
    "source": ["github", "stackoverflow", "hackernews", "reddit"],
    "language": ["en"]
  }
}
```

### Pattern 5: Time-Bound Campaign Tracking

Track mentions during a specific campaign period:
```json
{
  "filters": {
    "startDate": "2024-01-15T00:00:00Z",
    "endDate": "2024-01-31T23:59:59Z",
    "sentiment": ["positive", "neutral"]
  }
}
```

### Pattern 6: Competitor Keyword Exclusion

Your keywords, but not competitors:
```json
{
  "filters": {
    "keyword": [1, 2],
    "!keyword": [10, 11],
    "source": ["twitter", "linkedin"]
  }
}
```

### Pattern 7: Multilingual Content

Content in specific languages:
```json
{
  "filters": {
    "language": ["en", "es", "pt"],
    "sentiment": ["positive"]
  }
}
```

## Advanced Filter Examples

### Example 1: Complex Platform Logic

Get mentions from (Twitter OR LinkedIn) AND (positive OR neutral) AND NOT spam:

```json
{
  "filters": {
    "operator": "AND",
    "groups": [
      {
        "operator": "OR",
        "conditions": [
          { "source": ["twitter"] },
          { "source": ["linkedin"] }
        ]
      },
      {
        "operator": "OR",
        "conditions": [
          { "sentiment": ["positive"] },
          { "sentiment": ["neutral"] }
        ]
      },
      {
        "operator": "AND",
        "conditions": [
          { "!tag": ["spam"] }
        ]
      }
    ]
  }
}
```

### Example 2: Multi-Source with Follower Tiers

Different follower requirements for different platforms:

This requires multiple queries, as you can't mix follower counts for different sources in one query:

**Query 1** - Twitter micro-influencers:
```json
{
  "filters": {
    "source": ["twitter"],
    "minXFollowers": 1000,
    "maxXFollowers": 10000
  }
}
```

**Query 2** - Reddit posts (no follower filter):
```json
{
  "filters": {
    "source": ["reddit"]
  }
}
```

### Example 3: Feature Request Pipeline

Unengaged positive feature requests from the last 30 days:

```json
{
  "filters": {
    "operator": "AND",
    "groups": [
      {
        "operator": "AND",
        "conditions": [
          { "tag": ["feature-request"] },
          { "engaged": false },
          { "sentiment": ["positive", "neutral"] }
        ]
      },
      {
        "operator": "AND",
        "conditions": [
          { "startDate": "2024-01-01T00:00:00Z" }
        ]
      }
    ]
  }
}
```

### Example 4: International Campaign

Multi-language positive mentions from social platforms:

```json
{
  "filters": {
    "operator": "AND",
    "groups": [
      {
        "operator": "OR",
        "conditions": [
          { "source": ["twitter"] },
          { "source": ["linkedin"] },
          { "source": ["bluesky"] }
        ]
      },
      {
        "operator": "OR",
        "conditions": [
          { "language": ["en"] },
          { "language": ["es"] },
          { "language": ["pt"] }
        ]
      },
      {
        "operator": "AND",
        "conditions": [
          { "sentiment": ["positive"] }
        ]
      }
    ]
  }
}
```

## Filter Optimization Tips

1. **Start Simple**: Begin with simple mode filters and add complexity only when needed
2. **Use Exclusions**: Often easier to exclude unwanted content than include everything wanted
3. **Layer Filters**: Apply broad filters first (source, date), then narrow down (sentiment, tags)
4. **Test Incrementally**: Add one filter at a time to see its effect
5. **Leverage Views**: Save common filter combinations as views for reuse
6. **Check Response Counts**: If you get zero results, remove filters one by one to find the issue
7. **Follower Filters**: Apply carefully - not all platforms have follower counts
8. **Date Formats**: Always use ISO 8601 format with timezone (Z for UTC)

## Troubleshooting Filters

### No Results Returned

1. Check each filter individually
2. Verify keyword IDs exist (call `/keywords`)
3. Ensure date ranges are valid (startDate < endDate)
4. Check for contradictory filters (e.g., `sentiment: ["positive"]` and `!sentiment: ["positive"]`)

### Too Many Results

1. Add more restrictive filters (minXFollowers, sentiment)
2. Narrow date range
3. Exclude low-quality tags
4. Use `includeAll: false` to filter out low-relevance mentions

### Unexpected Results

1. Check for case sensitivity in tag names
2. Verify source names are lowercase
3. Ensure language codes are ISO 639-1 (two-letter)
4. Check that keyword IDs match your organization's keywords

## API Request Examples

### cURL Example

```bash
curl -X POST "https://app.octolens.com/api/v1/mentions" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "limit": 20,
    "filters": {
      "source": ["twitter"],
      "sentiment": ["positive"],
      "minXFollowers": 1000,
      "!tag": ["spam"]
    }
  }'
```

### Python Example

```python
import requests

api_key = "YOUR_API_KEY"
url = "https://app.octolens.com/api/v1/mentions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

payload = {
    "limit": 20,
    "filters": {
        "source": ["twitter", "linkedin"],
        "sentiment": ["positive"],
        "startDate": "2024-01-01T00:00:00Z"
    }
}

response = requests.post(url, json=payload, headers=headers)
data = response.json()
```

### JavaScript Example

```javascript
const apiKey = 'YOUR_API_KEY';
const url = 'https://app.octolens.com/api/v1/mentions';

const response = await fetch(url, {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${apiKey}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    limit: 20,
    filters: {
      source: ['twitter'],
      sentiment: ['positive', 'neutral'],
      minXFollowers: 5000
    }
  })
});

const data = await response.json();
```

### scripts/README.md

# Octolens API Scripts

These Node.js scripts provide quick access to the Octolens API. All scripts require Node.js 18+ (for fetch API support).

## Prerequisites

```bash
# Check Node.js version (requires 18+)
node --version

# Install Node.js if needed (macOS)
brew install node

# Install Node.js if needed (Ubuntu/Debian)
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs
```

## Available Scripts

### 1. fetch-mentions.js

Fetch mentions with basic parameters.

```bash
node scripts/fetch-mentions.js YOUR_API_KEY [limit] [includeAll]
```

**Parameters:**
- `YOUR_API_KEY` (required): Your Octolens API key
- `limit` (optional, default: 20): Number of results to return (1-100)
- `includeAll` (optional, default: false): Include low-relevance posts

**Examples:**
```bash
# Fetch 20 mentions (default)
node scripts/fetch-mentions.js your_api_key_here

# Fetch 50 mentions
node scripts/fetch-mentions.js your_api_key_here 50

# Fetch 30 mentions including low-relevance posts
node scripts/fetch-mentions.js your_api_key_here 30 true
```

### 2. list-keywords.js

List all keywords configured for your organization.

```bash
node scripts/list-keywords.js YOUR_API_KEY
```

**Example:**
```bash
node scripts/list-keywords.js your_api_key_here
```

### 3. list-views.js

List all saved views (pre-configured filters).

```bash
node scripts/list-views.js YOUR_API_KEY
```

**Example:**
```bash
node scripts/list-views.js your_api_key_here
```

### 4. query-mentions.js

Query mentions with custom filter JSON.

```bash
node scripts/query-mentions.js YOUR_API_KEY '{"filter": "json"}' [limit]
```

**Examples:**
```bash
# Filter by source
node scripts/query-mentions.js your_api_key_here '{"source": ["twitter", "reddit"]}'

# Filter by sentiment
node scripts/query-mentions.js your_api_key_here '{"sentiment": ["positive"]}'

# Multiple filters (implicit AND)
node scripts/query-mentions.js your_api_key_here '{"source": ["twitter"], "sentiment": ["positive"], "minXFollowers": 1000}'

# With exclusion
node scripts/query-mentions.js your_api_key_here '{"source": ["twitter"], "!tag": ["spam"]}'

# Date range
node scripts/query-mentions.js your_api_key_here '{"startDate": "2024-01-01T00:00:00Z", "endDate": "2024-01-31T23:59:59Z"}'

# Combine multiple filters
node scripts/query-mentions.js your_api_key_here '{
  "source": ["twitter", "linkedin"],
  "sentiment": ["positive"],
  "minXFollowers": 500,
  "startDate": "2024-01-20T00:00:00Z"
}'
```

### 5. advanced-query.js

Query with complex AND/OR logic (demonstrates advanced filtering).

```bash
node scripts/advanced-query.js YOUR_API_KEY [limit]
```

**Default query**: `(Twitter OR Reddit) AND (Positive sentiment) AND NOT spam`

**Example:**
```bash
# Use default query with 20 results
node scripts/advanced-query.js your_api_key_here

# Use default query with 50 results
node scripts/advanced-query.js your_api_key_here 50
```

## Filter Fields Reference

| Field | Type | Values |
|-------|------|--------|
| `source` | array | twitter, reddit, github, linkedin, youtube, hackernews, devto, stackoverflow, bluesky, newsletter, podcast |
| `sentiment` | array | positive, neutral, negative |
| `keyword` | array | Keyword IDs (get from list-keywords.js) |
| `language` | array | en, es, fr, de, pt, it, nl, ja, ko, zh |
| `tag` | array | Tag names |
| `bookmarked` | boolean | true or false |
| `engaged` | boolean | true or false |
| `minXFollowers` | number | Minimum follower count |
| `maxXFollowers` | number | Maximum follower count |
| `startDate` | string | ISO 8601 format |
| `endDate` | string | ISO 8601 format |

## Exclusions

Prefix any array field with `!` to exclude values:

```bash
# Exclude spam tag
node scripts/query-mentions.js your_api_key_here '{"!tag": ["spam"]}'

# Exclude specific keywords
node scripts/query-mentions.js your_api_key_here '{"!keyword": [5, 6]}'

# Exclude negative sentiment
node scripts/query-mentions.js your_api_key_here '{"!sentiment": ["negative"]}'
```

## Advanced Filtering

For complex AND/OR logic, use the `operator` and `groups` structure:

```json
{
  "operator": "AND",
  "groups": [
    {
      "operator": "OR",
      "conditions": [
        { "source": ["twitter"] },
        { "source": ["reddit"] }
      ]
    },
    {
      "operator": "AND",
      "conditions": [
        { "sentiment": ["positive"] },
        { "!tag": ["spam"] }
      ]
    }
  ]
}
```

## Tips

1. **JSON formatting**: Scripts automatically format JSON output with proper indentation
2. **Save responses**: Pipe output to a file: `node scripts/fetch-mentions.js key > results.json`
3. **Chain with jq**: Extract specific fields: `node scripts/list-keywords.js key | jq '.data[].keyword'`
4. **Error handling**: Scripts exit with non-zero code on error, check exit codes in your workflows
5. **Node.js version**: Requires Node.js 18+ for native fetch API support

## Common Patterns

### Get positive mentions from high-follower accounts
```bash
node scripts/query-mentions.js your_api_key_here '{
  "sentiment": ["positive"],
  "minXFollowers": 10000
}'
```

### Get recent mentions (last 7 days)
```bash
# Calculate date 7 days ago (macOS)
START_DATE=$(date -u -v-7d +"%Y-%m-%dT%H:%M:%SZ")
node scripts/query-mentions.js your_api_key_here "{\"startDate\": \"$START_DATE\"}"

# Calculate date 7 days ago (Linux)
START_DATE=$(date -u -d '7 days ago' +"%Y-%m-%dT%H:%M:%SZ")
node scripts/query-mentions.js your_api_key_here "{\"startDate\": \"$START_DATE\"}"
```

### Filter by specific keyword
```bash
# First get keyword IDs
node scripts/list-keywords.js your_api_key_here | jq '.data[] | {id, keyword}'

# Then filter by keyword ID
node scripts/query-mentions.js your_api_key_here '{"keyword": [1]}'
```

### Exclude negative sentiment and spam
```bash
node scripts/query-mentions.js your_api_key_here '{
  "!sentiment": ["negative"],
  "!tag": ["spam", "irrelevant"]
}'
```

## Troubleshooting

### "fetch is not defined" or "fetch is not a function"
You need Node.js 18+. Check your version: `node --version`. Upgrade if needed.

### "unauthorized" error
Check your API key is correct and has proper permissions

### "rate_limit_exceeded" error
You've hit the 500 requests/hour limit. Wait for the rate limit to reset.

### Invalid JSON
Ensure your filter JSON is properly formatted. Test with: `echo '{"source": ["twitter"]}' | node -e "console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0, 'utf-8')), null, 2))"`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "garrrikkotua",
  "slug": "octolens",
  "displayName": "Octolens",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769438724919,
    "commit": "https://github.com/clawdbot/skills/commit/c287ffd35804f55a6afc22adf45dd56b37d1b091"
  },
  "history": []
}
```

### scripts/advanced-query.js

```javascript
#!/usr/bin/env node

/**
 * Query mentions with advanced AND/OR filter groups
 * Usage: node advanced-query.js YOUR_API_KEY [limit]
 */

const API_BASE_URL = 'https://app.octolens.com/api/v1';

async function advancedQuery(apiKey, limit = 20) {
  const url = `${API_BASE_URL}/mentions`;
  
  const filters = {
    operator: 'AND',
    groups: [
      {
        operator: 'OR',
        conditions: [
          { source: ['twitter'] },
          { source: ['reddit'] },
        ],
      },
      {
        operator: 'AND',
        conditions: [
          { sentiment: ['positive'] },
          { '!tag': ['spam'] },
        ],
      },
    ],
  };

  const response = await fetch(url, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${apiKey}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      limit: parseInt(limit),
      filters: filters,
    }),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ error: 'Unknown error' }));
    throw new Error(`API Error: ${response.status} - ${JSON.stringify(error)}`);
  }

  return await response.json();
}

async function main() {
  const args = process.argv.slice(2);
  const apiKey = args[0];
  const limit = args[1] || 20;

  if (!apiKey) {
    console.error('Error: API key required');
    console.error(`Usage: ${process.argv[1]} YOUR_API_KEY [limit]`);
    process.exit(1);
  }

  try {
    console.log('Querying mentions with advanced filters...');
    console.log('Query: (Twitter OR Reddit) AND (Positive sentiment) AND NOT spam');
    const result = await advancedQuery(apiKey, limit);
    console.log(JSON.stringify(result, null, 2));
    console.log('\n✓ Request complete');
  } catch (error) {
    console.error('Error:', error.message);
    process.exit(1);
  }
}

main();
```

### scripts/fetch-mentions.js

```javascript
#!/usr/bin/env node

/**
 * Fetch mentions from Octolens API
 * Usage: node fetch-mentions.js YOUR_API_KEY [limit] [includeAll]
 */

const API_BASE_URL = 'https://app.octolens.com/api/v1';

async function fetchMentions(apiKey, limit = 20, includeAll = false) {
  const url = `${API_BASE_URL}/mentions`;
  
  const response = await fetch(url, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${apiKey}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      limit: parseInt(limit),
      includeAll: includeAll === 'true' || includeAll === true,
    }),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ error: 'Unknown error' }));
    throw new Error(`API Error: ${response.status} - ${JSON.stringify(error)}`);
  }

  return await response.json();
}

async function main() {
  const args = process.argv.slice(2);
  const apiKey = args[0];
  const limit = args[1] || 20;
  const includeAll = args[2] || false;

  if (!apiKey) {
    console.error('Error: API key required');
    console.error(`Usage: ${process.argv[1]} YOUR_API_KEY [limit] [includeAll]`);
    process.exit(1);
  }

  try {
    console.log(`Fetching mentions (limit: ${limit}, includeAll: ${includeAll})...`);
    const result = await fetchMentions(apiKey, limit, includeAll);
    console.log(JSON.stringify(result, null, 2));
    console.log('\n✓ Request complete');
  } catch (error) {
    console.error('Error:', error.message);
    process.exit(1);
  }
}

main();
```

### scripts/list-keywords.js

```javascript
#!/usr/bin/env node

/**
 * List all keywords from Octolens API
 * Usage: node list-keywords.js YOUR_API_KEY
 */

const API_BASE_URL = 'https://app.octolens.com/api/v1';

async function listKeywords(apiKey) {
  const url = `${API_BASE_URL}/keywords`;
  
  const response = await fetch(url, {
    method: 'GET',
    headers: {
      'Authorization': `Bearer ${apiKey}`,
    },
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ error: 'Unknown error' }));
    throw new Error(`API Error: ${response.status} - ${JSON.stringify(error)}`);
  }

  return await response.json();
}

async function main() {
  const args = process.argv.slice(2);
  const apiKey = args[0];

  if (!apiKey) {
    console.error('Error: API key required');
    console.error(`Usage: ${process.argv[1]} YOUR_API_KEY`);
    process.exit(1);
  }

  try {
    console.log('Fetching keywords...');
    const result = await listKeywords(apiKey);
    console.log(JSON.stringify(result, null, 2));
    console.log('\n✓ Request complete');
  } catch (error) {
    console.error('Error:', error.message);
    process.exit(1);
  }
}

main();
```

### scripts/list-views.js

```javascript
#!/usr/bin/env node

/**
 * List all saved views from Octolens API
 * Usage: node list-views.js YOUR_API_KEY
 */

const API_BASE_URL = 'https://app.octolens.com/api/v1';

async function listViews(apiKey) {
  const url = `${API_BASE_URL}/views`;
  
  const response = await fetch(url, {
    method: 'GET',
    headers: {
      'Authorization': `Bearer ${apiKey}`,
    },
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ error: 'Unknown error' }));
    throw new Error(`API Error: ${response.status} - ${JSON.stringify(error)}`);
  }

  return await response.json();
}

async function main() {
  const args = process.argv.slice(2);
  const apiKey = args[0];

  if (!apiKey) {
    console.error('Error: API key required');
    console.error(`Usage: ${process.argv[1]} YOUR_API_KEY`);
    process.exit(1);
  }

  try {
    console.log('Fetching views...');
    const result = await listViews(apiKey);
    console.log(JSON.stringify(result, null, 2));
    console.log('\n✓ Request complete');
  } catch (error) {
    console.error('Error:', error.message);
    process.exit(1);
  }
}

main();
```

### scripts/query-mentions.js

```javascript
#!/usr/bin/env node

/**
 * Query mentions with custom filters
 * Usage: node query-mentions.js YOUR_API_KEY '{"source": ["twitter"], "sentiment": ["positive"]}'
 */

const API_BASE_URL = 'https://app.octolens.com/api/v1';

async function queryMentions(apiKey, filters, limit = 20) {
  const url = `${API_BASE_URL}/mentions`;
  
  const response = await fetch(url, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${apiKey}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      limit: parseInt(limit),
      filters: filters,
    }),
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ error: 'Unknown error' }));
    throw new Error(`API Error: ${response.status} - ${JSON.stringify(error)}`);
  }

  return await response.json();
}

async function main() {
  const args = process.argv.slice(2);
  const apiKey = args[0];
  const filtersJson = args[1];
  const limit = args[2] || 20;

  if (!apiKey || !filtersJson) {
    console.error('Error: API key and filters required');
    console.error(`Usage: ${process.argv[1]} YOUR_API_KEY '{"source": ["twitter"]}'`);
    console.error('');
    console.error('Example filters:');
    console.error('  Simple: \'{"source": ["twitter"], "sentiment": ["positive"]}\'');
    console.error('  With exclusion: \'{"source": ["twitter"], "!tag": ["spam"]}\'');
    console.error('  Date range: \'{"startDate": "2024-01-01T00:00:00Z", "endDate": "2024-01-31T23:59:59Z"}\'');
    process.exit(1);
  }

  let filters;
  try {
    filters = JSON.parse(filtersJson);
  } catch (error) {
    console.error('Error: Invalid JSON in filters argument');
    console.error(error.message);
    process.exit(1);
  }

  try {
    console.log('Querying mentions with custom filters...');
    const result = await queryMentions(apiKey, filters, limit);
    console.log(JSON.stringify(result, null, 2));
    console.log('\n✓ Request complete');
  } catch (error) {
    console.error('Error:', error.message);
    process.exit(1);
  }
}

main();
```

