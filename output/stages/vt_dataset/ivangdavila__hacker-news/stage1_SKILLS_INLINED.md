---
name: Hacker News
slug: hacker-news
version: 1.0.0
description: Search and browse Hacker News with API access to stories, comments, users, and hiring threads.
metadata: {"clawdbot":{"emoji":"🟠","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| API endpoints | `api.md` |
| Search patterns | `search.md` |

## Core Rules

### 1. Two APIs Available
| API | Use Case | Base URL |
|-----|----------|----------|
| Official HN API | Single items, real-time | `https://hacker-news.firebaseio.com/v0` |
| Algolia Search | Full-text search, filters | `https://hn.algolia.com/api/v1` |

### 2. Official API Endpoints
- `/topstories.json` — top 500 story IDs
- `/newstories.json` — newest 500 story IDs  
- `/beststories.json` — best stories
- `/askstories.json` — Ask HN
- `/showstories.json` — Show HN
- `/jobstories.json` — job postings
- `/item/{id}.json` — story/comment details
- `/user/{username}.json` — user profile

### 3. Algolia Search Syntax
```
/search?query=TERM&tags=TAG&numericFilters=FILTER
```

**Tags (combinable with AND):**
- `story`, `comment`, `poll`, `job`, `ask_hn`, `show_hn`
- `author_USERNAME` — posts by user
- `story_ID` — comments on story

**Numeric filters:**
- `created_at_i>TIMESTAMP` — after date
- `points>N` — minimum points
- `num_comments>N` — minimum comments

### 4. Common Patterns
| Request | Endpoint |
|---------|----------|
| Frontpage | Official `/topstories.json` → fetch first 30 items |
| Search posts | Algolia `/search?query=X&tags=story` |
| User's posts | Algolia `/search?tags=author_USERNAME` |
| Who is hiring? | Algolia `/search?query=who is hiring&tags=story,author_whoishiring` |
| Comments on story | Algolia `/search?tags=comment,story_ID` |
| This week's top | Algolia `/search?tags=story&numericFilters=created_at_i>WEEK_TS` |

### 5. Response Handling
- Official API returns IDs → batch fetch items (parallelize)
- Algolia returns full objects with `hits[]` array
- Story object: `id`, `title`, `url`, `score`, `by`, `time`, `descendants` (comment count)
- Comment object: `id`, `text`, `by`, `parent`, `time`

### 6. Rate Limits
- Official API: No auth required, generous limits
- Algolia: 10,000 requests/hour (no key needed)
- Always paginate large results (`page=N`, `hitsPerPage=N`)

### 7. Gotchas
- `url` is null for Ask HN/Show HN text posts — use `text` field instead
- `deleted` and `dead` items exist — check before displaying
- Timestamps are Unix seconds, not milliseconds
- Algolia `objectID` = HN item `id` (as string)

## [Additional Markdown]

### api.md

# HN API Reference

## Official Firebase API

Base: `https://hacker-news.firebaseio.com/v0`

### Story Lists (return arrays of IDs)
```bash
# Top 500 stories
curl https://hacker-news.firebaseio.com/v0/topstories.json

# Newest 500
curl https://hacker-news.firebaseio.com/v0/newstories.json

# Best stories
curl https://hacker-news.firebaseio.com/v0/beststories.json

# Ask HN
curl https://hacker-news.firebaseio.com/v0/askstories.json

# Show HN
curl https://hacker-news.firebaseio.com/v0/showstories.json

# Jobs
curl https://hacker-news.firebaseio.com/v0/jobstories.json
```

### Single Item
```bash
curl https://hacker-news.firebaseio.com/v0/item/12345.json
```

Response:
```json
{
  "id": 12345,
  "type": "story",
  "by": "username",
  "time": 1234567890,
  "title": "Title here",
  "url": "https://example.com",
  "score": 150,
  "descendants": 42,
  "kids": [12346, 12347]
}
```

### User Profile
```bash
curl https://hacker-news.firebaseio.com/v0/user/pg.json
```

Response:
```json
{
  "id": "pg",
  "created": 1160418092,
  "karma": 157236,
  "about": "Bio here",
  "submitted": [1234, 5678]
}
```

## Algolia Search API

Base: `https://hn.algolia.com/api/v1`

### Search Stories
```bash
# Basic search
curl "https://hn.algolia.com/api/v1/search?query=rust"

# With filters
curl "https://hn.algolia.com/api/v1/search?query=rust&tags=story&numericFilters=points>100"
```

### Search by Date (sorted by date, not relevance)
```bash
curl "https://hn.algolia.com/api/v1/search_by_date?tags=story&numericFilters=created_at_i>1700000000"
```

### Pagination
```bash
curl "https://hn.algolia.com/api/v1/search?query=AI&page=2&hitsPerPage=50"
```

### Get Single Item
```bash
curl "https://hn.algolia.com/api/v1/items/12345"
```

### Get User
```bash
curl "https://hn.algolia.com/api/v1/users/pg"
```

### search.md

# HN Search Patterns

## Tag Combinations

Tags combine with AND logic. Use `(tag1,tag2)` for OR within groups.

### Content Types
- `story` — stories only
- `comment` — comments only
- `poll` — polls
- `job` — job postings
- `ask_hn` — Ask HN posts
- `show_hn` — Show HN posts

### Author Filter
- `author_USERNAME` — all posts by user

### Story Context
- `story_ID` — comments on specific story

## Numeric Filters

Use `numericFilters` parameter with operators: `<`, `>`, `<=`, `>=`, `=`

### Date Filtering
```bash
# Posts from last 24 hours
numericFilters=created_at_i>$(date -d '24 hours ago' +%s)

# Posts from last week
numericFilters=created_at_i>$(date -d '7 days ago' +%s)

# Posts in date range
numericFilters=created_at_i>1700000000,created_at_i<1701000000
```

### Score Filtering
```bash
# High-scoring posts
numericFilters=points>100

# Very popular
numericFilters=points>500

# Combine with date
numericFilters=points>100,created_at_i>1700000000
```

### Comment Count
```bash
# Highly discussed
numericFilters=num_comments>50
```

## Common Queries

### Who is Hiring Threads
```bash
curl "https://hn.algolia.com/api/v1/search?query=who%20is%20hiring&tags=story,author_whoishiring&hitsPerPage=12"
```

### Who Wants to be Hired
```bash
curl "https://hn.algolia.com/api/v1/search?query=who%20wants%20to%20be%20hired&tags=story,author_whoishiring"
```

### Freelancer Threads
```bash
curl "https://hn.algolia.com/api/v1/search?query=freelancer&tags=story,author_whoishiring"
```

### Top Posts This Month
```bash
MONTH_AGO=$(date -d '30 days ago' +%s)
curl "https://hn.algolia.com/api/v1/search?tags=story&numericFilters=created_at_i>$MONTH_AGO,points>200"
```

### User's Top Posts
```bash
curl "https://hn.algolia.com/api/v1/search?tags=author_USERNAME,story&numericFilters=points>50"
```

### Comments Mentioning Term
```bash
curl "https://hn.algolia.com/api/v1/search?query=TERM&tags=comment"
```

### Front Page Items (Alternative)
```bash
curl "https://hn.algolia.com/api/v1/search?tags=front_page"
```

## Response Structure

```json
{
  "hits": [
    {
      "objectID": "12345",
      "title": "Story Title",
      "url": "https://example.com",
      "author": "username",
      "points": 150,
      "num_comments": 42,
      "created_at_i": 1234567890,
      "_tags": ["story", "author_username"]
    }
  ],
  "nbHits": 1000,
  "page": 0,
  "nbPages": 50,
  "hitsPerPage": 20
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "hacker-news",
  "displayName": "Hacker News",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771188289737,
    "commit": "https://github.com/openclaw/skills/commit/a9895b39cb15e296950104066132428c6d087f4b"
  },
  "history": []
}
```

