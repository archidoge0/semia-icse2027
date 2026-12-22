---
name: nimble-web-search
description: >
  Real-time web intelligence powered by Nimble Search API. Perform intelligent web searches with 8 specialized focus modes (general, coding, news, academic, shopping, social, geo, location).
  This skill provides real-time search results when you need to search the web, find current information, discover URLs, research topics, or gather up-to-date data.
  Use when: searching for information, finding recent news, looking up academic papers, searching for coding examples, finding shopping results, discovering social media posts, researching topics, or getting latest real-time data.
license: MIT
metadata:
  version: "0.1.0"
  author: Nimbleway
  repository: https://github.com/Nimbleway/agent-skills
---

# Nimble Web Search

Real-time web intelligence using Nimble Search API with specialized focus modes and AI-powered result synthesis.

## Prerequisites

**Nimble API Key Required** - Get your key at https://www.nimbleway.com/

### Configuration

Set the `NIMBLE_API_KEY` environment variable using your platform's method:

**Claude Code:**
```json
// ~/.claude/settings.json
{
  "env": {
    "NIMBLE_API_KEY": "your-api-key-here"
  }
}
```

**VS Code/GitHub Copilot:**
- Add to `.github/skills/` directory in your repository
- Or use GitHub Actions secrets for the copilot environment

**Shell/Terminal:**
```bash
export NIMBLE_API_KEY="your-api-key-here"
```

**Any Platform:**
The skill checks for the `NIMBLE_API_KEY` environment variable regardless of how you set it.

### API Key Validation

**IMPORTANT: Before making any search request, verify the API key is configured:**

```bash
# Check if API key is set
if [ -z "$NIMBLE_API_KEY" ]; then
  echo "❌ Error: NIMBLE_API_KEY not configured"
  echo ""
  echo "Get your API key: https://www.nimbleway.com/"
  echo ""
  echo "Configure using your platform's method:"
  echo "- Claude Code: Add to ~/.claude/settings.json"
  echo "- GitHub Copilot: Use GitHub Actions secrets"
  echo "- Shell: export NIMBLE_API_KEY=\"your-key\""
  echo ""
  echo "Do NOT fall back to other search tools - guide the user to configure first."
  exit 1
fi
```

## Overview

Nimble Search provides real-time web intelligence with 8 specialized focus modes optimized for different types of queries. Get instant access to current web data with AI-powered answer generation, deep content extraction, URL discovery, and smart filtering by domain and date.

**IMPORTANT: Always Specify These Parameters**

When using this skill, **always explicitly set** the following parameters in your requests:

- `deep_search`: **Default to `false`** for 5-10x faster responses
  - **Use `false` (FAST MODE - 1-3 seconds):** For 95% of use cases - URL discovery, research, comparisons, answer generation
  - **Use `true` (DEEP MODE - 5-15 seconds):** Only when you specifically need full page content extracted for archiving or detailed analysis

- `focus`: **Default to `"general"`** for broad searches
  - Change to specific mode (`coding`, `news`, `academic`, `shopping`, `social`, `geo`, `location`) for targeted results

- `max_results`: **Default to `10`** - Balanced speed and coverage

**Performance Awareness:** By explicitly setting `deep_search: false`, you're choosing fast mode and should expect results in 1-3 seconds. If you set `deep_search: true`, expect 5-15 seconds response time.

### Quick Start

Use the wrapper script for the simplest experience:

```bash
# ALWAYS specify deep_search explicitly
./scripts/search.sh '{
  "query": "React hooks",
  "deep_search": false
}'
```

The script automatically handles authentication, tracking headers, and output formatting.

### When to Use Each Mode

**Use `deep_search: false` (FAST MODE - 1-3 seconds) - Default for 95% of cases:**
- ✅ Finding URLs and discovering resources
- ✅ Research and topic exploration
- ✅ Answer generation and summaries
- ✅ Product comparisons
- ✅ News monitoring
- ✅ Any time you DON'T need full article text

**Use `deep_search: true` (DEEP MODE - 5-15 seconds) - Only when specifically needed:**
- 📄 Archiving full article content
- 📄 Extracting complete documentation
- 📄 Building text datasets
- 📄 Processing full page content for analysis

**Decision Rule:** If you're not sure, use `deep_search: false`. You can always re-run with `true` if needed.

## Core Capabilities

### Focus Modes

Choose the appropriate focus mode based on your query type:

1. **general** - Default mode for broad web searches
2. **coding** - Real-time access to technical documentation, code examples, programming resources
3. **news** - Real-time news articles, current events, breaking stories
4. **academic** - Research papers, scholarly articles, academic resources
5. **shopping** - Real-time product searches, e-commerce results, price comparisons
6. **social** - Real-time social media posts, discussions, trending community content
7. **geo** - Location-based searches, geographic information
8. **location** - Local business searches, place-specific queries

### Search Features

**LLM Answer Generation**
- Request AI-generated answers synthesized from search results
- Powered by Claude for high-quality summaries
- Include citations to source URLs
- Best for: Research questions, topic overviews, comparative analysis

**URL Discovery**
- Extract 1-20 most relevant URLs for a query
- Useful for building reading lists and reference collections
- Returns URLs with titles and descriptions
- Best for: Resource gathering, link building, research preparation

**Deep Content Extraction**
- **Default (Recommended):** `deep_search=false` - Fastest response, returns titles, descriptions, and URLs
- **Optional:** `deep_search=true` - Slower, extracts full page content
- **Important:** Most use cases work perfectly with `deep_search=false` (the default)
- Available formats when deep_search=true: markdown, plain_text, simplified_html
- Only enable deep search for: Detailed content analysis, archiving, or comprehensive text extraction needs

**Domain Filtering**
- Include specific domains (e.g., github.com, stackoverflow.com)
- Exclude domains to remove unwanted sources
- Combine multiple domains for focused searches
- Best for: Targeted research, brand monitoring, competitive analysis

**Time Filtering**
- **Recommended:** Use `time_range` for real-time recency filtering (hour, day, week, month, year)
- **Alternative:** Use `start_date`/`end_date` for precise date ranges (YYYY-MM-DD)
- Note: `time_range` and date filters are mutually exclusive
- Best for: Real-time news monitoring, recent developments, temporal analysis

## Usage Patterns

All examples below use the `./scripts/search.sh` wrapper for simplicity. For raw API usage, see the [API Integration](#api-integration) section.

### Basic Search

Quick search in fast mode (ALWAYS specify deep_search explicitly):

```bash
./scripts/search.sh '{
  "query": "React Server Components tutorial",
  "deep_search": false
}'
```

For technical content, specify coding focus (still fast mode):

```bash
./scripts/search.sh '{
  "query": "React Server Components tutorial",
  "focus": "coding",
  "deep_search": false
}'
```

### Research with AI Summary

Get synthesized insights from multiple sources (fast mode works great with answer generation):

```bash
./scripts/search.sh '{
  "query": "impact of AI on software development 2026",
  "deep_search": false,
  "include_answer": true
}'
```

### Domain-Specific Search

Target specific authoritative sources (fast mode):

```bash
./scripts/search.sh '{
  "query": "async await patterns",
  "focus": "coding",
  "deep_search": false,
  "include_domains": ["github.com", "stackoverflow.com", "dev.to"],
  "max_results": 8
}'
```

### Real-Time News Monitoring

Track current events and breaking news as they happen (fast mode):

```bash
./scripts/search.sh '{
  "query": "latest developments in quantum computing",
  "focus": "news",
  "deep_search": false,
  "time_range": "week",
  "max_results": 15,
  "include_answer": true
}'
```

### Academic Research - Fast Mode (Recommended)

Find and synthesize scholarly content using fast mode:

```bash
./scripts/search.sh '{
  "query": "machine learning interpretability methods",
  "focus": "academic",
  "deep_search": false,
  "max_results": 20,
  "include_answer": true
}'
```

**When to use deep mode:** Only use `"deep_search": true` if you need full paper content extracted for archiving:

```bash
./scripts/search.sh '{
  "query": "machine learning interpretability methods",
  "focus": "academic",
  "deep_search": true,
  "max_results": 5,
  "output_format": "markdown"
}'
```
**Note:** Deep mode is 5-15x slower. Use only when specifically needed.

### Real-Time Shopping Research

Compare products and current prices (fast mode):

```bash
./scripts/search.sh '{
  "query": "best mechanical keyboards for programming",
  "focus": "shopping",
  "deep_search": false,
  "max_results": 10,
  "include_answer": true
}'
```

## Parallel Search Strategies

### When to Use Parallel Searches

Run multiple real-time searches in parallel when:
- **Comparing perspectives**: Search the same topic across different focus modes
- **Multi-faceted research**: Investigate different aspects of a topic simultaneously
- **Competitive analysis**: Search multiple domains or competitors at once
- **Real-time monitoring**: Track multiple topics or keywords concurrently
- **Cross-validation**: Verify information across different source types in real-time

### Implementation Methods

**Method 1: Background Processes (Recommended)**

Run multiple searches concurrently using the wrapper script:

```bash
# Start multiple searches in parallel
./scripts/search.sh '{"query": "React", "focus": "coding"}' > react_coding.json &
./scripts/search.sh '{"query": "React", "focus": "news"}' > react_news.json &
./scripts/search.sh '{"query": "React", "focus": "academic"}' > react_academic.json &

# Wait for all to complete
wait

# Combine results
jq -s '.' react_*.json > combined_results.json
```

**Method 2: Loop with xargs (Controlled Parallelism)**

Process multiple queries with rate limiting:

```bash
# Create queries file
cat > queries.txt <<EOF
{"query": "AI frameworks", "focus": "coding"}
{"query": "AI regulation", "focus": "news"}
{"query": "AI research", "focus": "academic"}
EOF

# Run with max 3 parallel processes
cat queries.txt | xargs -n1 -P3 -I{} ./scripts/search.sh '{}'
```

**Method 3: Focus Mode Comparison**

Search the same query across different focus modes:

```bash
QUERY="artificial intelligence trends"

for focus in "general" "coding" "news" "academic"; do
  (
    ./scripts/search.sh "{\"query\": \"$QUERY\", \"focus\": \"$focus\"}" \
      > "${focus}_results.json"
  ) &
done

wait
echo "All searches complete!"
```

### Best Practices for Parallel Execution

1. **Rate Limiting**: Limit parallel requests to 3-5 to avoid overwhelming the API
   - Use `xargs -P3` to set maximum concurrent requests
   - Check your API tier limits before increasing parallelism

2. **Error Handling**: Capture and handle failures gracefully
   ```bash
   ./scripts/search.sh '{"query": "test"}' || echo "Search failed" >> errors.log
   ```

3. **Result Aggregation**: Combine results after all searches complete
   ```bash
   # Wait for all searches
   wait

   # Merge JSON results
   jq -s 'map(.results) | flatten' result*.json > combined.json
   ```

4. **Progress Tracking**: Monitor completion status
   ```bash
   echo "Running 5 parallel searches..."

   for i in {1..5}; do
     ./scripts/search.sh "{\"query\": \"query$i\"}" > "result$i.json" &
   done

   wait
   echo "All searches complete!"
   ```

### Example: Multi-Perspective Research

```bash
#!/bin/bash
# Research a topic across multiple focus modes simultaneously

QUERY="artificial intelligence code generation"
OUTPUT_DIR="./search_results"
mkdir -p "$OUTPUT_DIR"

# Run searches in parallel across different focus modes
for focus in "general" "coding" "news" "academic"; do
  (
    ./scripts/search.sh "{
      \"query\": \"$QUERY\",
      \"focus\": \"$focus\",
      \"max_results\": 10
    }" > "$OUTPUT_DIR/${focus}_results.json"
  ) &
done

# Wait for all searches to complete
wait

# Aggregate and analyze results
jq -s '{
  general: .[0].results,
  coding: .[1].results,
  news: .[2].results,
  academic: .[3].results
}' "$OUTPUT_DIR"/*.json > "$OUTPUT_DIR/combined_analysis.json"

echo "✓ Multi-perspective search complete"
```

### Performance Considerations

- **Optimal Parallelism**: 3-5 concurrent requests balances speed and API limits
- **Memory Usage**: Each parallel request consumes memory; monitor for large result sets
- **Network Bandwidth**: Parallel requests can saturate bandwidth on slow connections
- **API Costs**: More parallel requests = faster API quota consumption

### When NOT to Use Parallel Searches

- Single, focused query with one clear answer
- Sequential research where each search informs the next
- API quota is limited or expensive
- Results need to be processed before next search
- Simple URL collection that doesn't require multiple perspectives

## API Integration

**Note:** For most use cases, use the `./scripts/search.sh` wrapper script shown in [Usage Patterns](#usage-patterns). The raw API examples below are for advanced users who need direct API access or custom integration.

### Required Configuration

**Before making any API request, always validate the API key is configured:**

```bash
# Validate API key is set
if [ -z "$NIMBLE_API_KEY" ]; then
  echo "❌ Nimble API key not configured."
  echo "Get your key at https://www.nimbleway.com/"
  echo ""
  echo "Set NIMBLE_API_KEY environment variable using your platform's method."
  exit 1
fi
```

The skill requires the `NIMBLE_API_KEY` environment variable. See [Prerequisites](#prerequisites) for platform-specific setup instructions.

Get your API key at: https://www.nimbleway.com/

### API Endpoint

```
POST https://nimble-retriever.webit.live/search
```

### Request Format

```json
{
  "query": "search query string",  // REQUIRED
  "focus": "general",  // OPTIONAL: default "general" | coding|news|academic|shopping|social|geo|location
  "max_results": 10,  // OPTIONAL: default 10 (range: 1-100)
  "include_answer": false,  // OPTIONAL: default false
  "deep_search": false,  // OPTIONAL: default false (RECOMMENDED: keep false for speed)
  "output_format": "markdown",  // OPTIONAL: default "markdown" | plain_text|simplified_html
  "include_domains": ["domain1.com"],  // OPTIONAL: default [] (no filter)
  "exclude_domains": ["domain3.com"],  // OPTIONAL: default [] (no filter)
  "time_range": "week",  // OPTIONAL: hour|day|week|month|year
  "start_date": "2026-01-01",  // OPTIONAL: Use time_range OR start_date/end_date (not both)
  "end_date": "2026-12-31"  // OPTIONAL
}
```

**Key Defaults:**
- `focus`: `"general"` - Change to specific mode for targeted results
- `deep_search`: `false` - Keep false unless you need full page content
- `max_results`: `10` - Balanced speed and coverage

### Response Format

```json
{
  "results": [
    {
      "url": "https://example.com/page",
      "title": "Page Title",
      "description": "Page description",
      "content": "Full page content (if deep_search=true)",
      "published_date": "2026-01-15"
    }
  ],
  "include_answer": "AI-generated summary (if include_answer=true)",
  "urls": ["url1", "url2", "url3"],
  "total_results": 10
}
```

## Best Practices

### Focus Mode Selection

**Use `coding` for:**
- Programming questions
- Technical documentation
- Code examples and tutorials
- API references
- Framework guides

**Use `news` for:**
- Real-time current events
- Breaking stories as they happen
- Recent announcements
- Trending topics
- Time-sensitive information

**Use `academic` for:**
- Research papers
- Scholarly articles
- Scientific studies
- Academic journals
- Citations and references

**Use `shopping` for:**
- Product searches
- Price comparisons
- E-commerce research
- Product reviews
- Buying guides

**Use `social` for:**
- Real-time social media monitoring
- Live community discussions
- Current user-generated content
- Trending hashtags and topics
- Real-time public sentiment

**Use `geo` for:**
- Geographic information
- Regional data
- Maps and locations
- Area-specific queries

**Use `location` for:**
- Local business searches
- Place-specific information
- Nearby services
- Regional recommendations

### Result Limits

- **Quick searches**: 5-10 results for fast overview
- **Comprehensive research**: 15-20 results for depth
- **Answer generation**: 10-15 results for balanced synthesis
- **URL collection**: 20 results for comprehensive resource list

### When to Use LLM Answers

✅ **Use LLM answers when:**
- You need a synthesized overview of a topic
- Comparing multiple sources or approaches
- Summarizing recent developments
- Answering specific questions
- Creating research summaries

❌ **Skip LLM answers when:**
- You just need a list of URLs
- Building a reference collection
- Speed is critical
- You want to analyze sources manually
- Original source text is needed

### Content Extraction

**Default (Recommended): `deep_search=false`**

The default setting works for 95% of use cases:
- ✅ Fastest response times
- ✅ Returns titles, descriptions, URLs
- ✅ Works perfectly with `include_answer=true`
- ✅ Sufficient for research, comparisons, and URL discovery

**Only use `deep_search=true` when you specifically need:**
- Full page content extraction
- Archiving complete articles
- Processing full text for analysis
- Building comprehensive datasets

**Performance impact:**
- `deep_search=false`: ~1-3 seconds
- `deep_search=true`: ~5-15 seconds (significantly slower)

## Error Handling

### Common Issues

**Authentication Failed**
- Verify NIMBLE_API_KEY is set correctly
- Check API key is active at nimbleway.com
- Ensure key has search API access

**Rate Limiting**
- Reduce max_results
- Add delays between requests
- Check your plan limits
- Consider upgrading API tier

**No Results**
- Try different focus mode
- Broaden search query
- Remove domain filters
- Adjust date filters

**Timeout Errors**
- Reduce max_results
- Disable deep content extraction
- Simplify query
- Try again after brief delay

## Performance Tips

1. **Use Defaults**: Keep `deep_search=false` (default) for 5-10x faster responses
2. **Start Simple**: Begin with just `{"query": "..."}` - defaults work great
3. **Choose Right Focus**: Proper focus mode dramatically improves relevance (default: "general")
4. **Optimize Result Count**: Default of 10 results balances speed and coverage
5. **Domain Filtering**: Pre-filter sources for faster, more relevant results
6. **Avoid Deep Search**: Only enable `deep_search=true` when you truly need full content
7. **Batch Queries**: Group related searches to minimize API calls
8. **Cache Results**: Store results locally when appropriate

## Integration Examples

See the `examples/` directory for detailed integration patterns:
- `basic-search.md` - Simple search implementation
- `deep-research.md` - Multi-step research workflow
- `competitive-analysis.md` - Domain-specific research pattern

See `references/` directory for detailed documentation:
- `focus-modes.md` - Complete focus mode guide
- `search-strategies.md` - Advanced search patterns
- `api-reference.md` - Full API documentation

## Scripts

### search.sh - Main Search Wrapper

The recommended way to use the Nimble Search API:

```bash
./scripts/search.sh '{"query": "your search", "focus": "coding"}'
```

**Features:**
- Automatic authentication with `$NIMBLE_API_KEY`
- Platform detection (claude-code, github-copilot, vscode, cli)
- Request tracking headers for analytics
- JSON validation and error handling
- Formatted output with `jq`

**Usage:**
```bash
# Basic search
./scripts/search.sh '{"query": "React hooks"}'

# With all options
./scripts/search.sh '{
  "query": "AI frameworks",
  "focus": "coding",
  "max_results": 15,
  "include_answer": true,
  "include_domains": ["github.com"]
}'
```

### validate-query.sh - API Configuration Test

Test your API configuration and connectivity:

```bash
./scripts/validate-query.sh "test query" general
```

This verifies:
- API key is configured
- Endpoint is accessible
- Response format is correct
- Focus mode is supported


## [Additional Markdown]

### examples/basic-search.md

# Basic Search Examples

Simple search patterns for common use cases.

## Prerequisites

**Nimble API Key Required** - Get your key at https://www.nimbleway.com/

Set the `NIMBLE_API_KEY` environment variable using your platform's method:
- **Claude Code:** `~/.claude/settings.json` with `env` object
- **VS Code/GitHub Copilot:** GitHub Actions secrets
- **Shell:** `export NIMBLE_API_KEY="your-key"`

The examples below assume `$NIMBLE_API_KEY` is set.

## Quick Code Lookup

**Scenario**: Need to find code examples for a programming concept

```bash
curl -X POST https://nimble-retriever.webit.live/search \
  -H "Authorization: Bearer $NIMBLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "async await error handling in TypeScript",
    "focus": "coding",
    "max_results": 5,
    "include_answer": false,
    "deep_search": false
  }'
```

**Why this works:**
- `focus: coding` targets programming resources
- `max_results: 5` quick results for fast reference
- `deep_search: false` fastest response (titles and URLs only)
- `include_answer: false` just need URLs to examples

## Current News Summary

**Scenario**: Get a summary of recent developments

```bash
curl -X POST https://nimble-retriever.webit.live/search \
  -H "Authorization: Bearer $NIMBLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "latest AI breakthroughs January 2026",
    "focus": "news",
    "max_results": 10,
    "include_answer": true,
    "deep_search": false,
    "time_range": "month"
  }'
```

**Why this works:**
- `focus: news` prioritizes news sources
- `include_answer: true` generates summary (works with deep_search=false)
- `deep_search: false` faster response using snippets for answer generation
- `time_range: month` ensures recency (last 30 days)
- `max_results: 10` enough for good synthesis

## Product Research

**Scenario**: Research products before purchase

```bash
curl -X POST https://nimble-retriever.webit.live/search \
  -H "Authorization: Bearer $NIMBLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "best ergonomic keyboard for programming 2026",
    "focus": "shopping",
    "max_results": 8,
    "include_answer": true
  }'
```

**Why this works:**
- `focus: shopping` targets product pages
- `answer: true` synthesizes recommendations
- `max_results: 8` balanced coverage

## Academic Paper Discovery

**Scenario**: Find research papers on a topic

```bash
curl -X POST https://nimble-retriever.webit.live/search \
  -H "Authorization: Bearer $NIMBLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "neural network interpretability methods 2025",
    "focus": "academic",
    "max_results": 15,
    "include_answer": false,
    "include_domains": ["arxiv.org", "scholar.google.com"]
  }'
```

**Why this works:**
- `focus: academic` targets scholarly content
- `include_domains` ensures quality sources
- `answer: false` want to read papers directly
- `max_results: 15` comprehensive coverage

## Social Media Monitoring

**Scenario**: Track social sentiment on a topic

```bash
curl -X POST https://nimble-retriever.webit.live/search \
  -H "Authorization: Bearer $NIMBLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "developer reactions to new framework release",
    "focus": "social",
    "max_results": 12,
    "include_answer": false,
    "include_domains": ["reddit.com", "twitter.com", "news.ycombinator.com"]
  }'
```

**Why this works:**
- `focus: social` targets social platforms
- `include_domains` specific communities
- `answer: false` want to see individual opinions
- `max_results: 12` diverse perspectives

## Local Business Search

**Scenario**: Find local businesses or services

```bash
curl -X POST https://nimble-retriever.webit.live/search \
  -H "Authorization: Bearer $NIMBLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "coffee shops with WiFi near downtown Seattle",
    "focus": "location",
    "max_results": 10,
    "include_answer": false
  }'
```

**Why this works:**
- `focus: location` targets local results
- Specific location in query
- `answer: false` want list of options

## Python Integration

```python
import requests
import os

class NimbleSearch:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('NIMBLE_API_KEY')
        self.base_url = "https://nimble-retriever.webit.live/search"

    def search(self, query, focus="general", max_results=10, **kwargs):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "query": query,
            "focus": focus,
            "max_results": max_results,
            **kwargs
        }

        response = requests.post(self.base_url, json=data, headers=headers)
        response.raise_for_status()
        return response.json()

# Usage Examples

client = NimbleSearch()

# Code search
results = client.search(
    "React hooks best practices",
    focus="coding",
    max_results=5
)

# News with answer and time filter
results = client.search(
    "AI regulation updates 2026",
    focus="news",
    max_results=10,
    include_answer=True,
    time_range="month"
)

# Shopping research
results = client.search(
    "mechanical keyboard recommendations",
    focus="shopping",
    max_results=8,
    include_answer=True
)

# Academic search with domain filter
results = client.search(
    "quantum computing error correction",
    focus="academic",
    max_results=15,
    include_domains=["arxiv.org", "nature.com"]
)
```

## JavaScript Integration

```javascript
class NimbleSearch {
  constructor(apiKey) {
    this.apiKey = apiKey || process.env.NIMBLE_API_KEY;
    this.baseUrl = 'https://nimble-retriever.webit.live/search';
  }

  async search(query, options = {}) {
    const {
      focus = 'general',
      maxResults = 10,
      ...otherOptions
    } = options;

    const response = await fetch(this.baseUrl, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        query,
        focus,
        max_results: maxResults,
        ...otherOptions
      })
    });

    if (!response.ok) {
      throw new Error(`Search failed: ${response.statusText}`);
    }

    return response.json();
  }
}

// Usage Examples

const client = new NimbleSearch();

// Code search
const codeResults = await client.search(
  'React hooks best practices',
  { focus: 'coding', maxResults: 5 }
);

// News with answer
const newsResults = await client.search(
  'AI regulation updates 2026',
  {
    focus: 'news',
    maxResults: 10,
    answer: true,
    dateFilter: '2026-01-01'
  }
);

// Shopping research
const shoppingResults = await client.search(
  'mechanical keyboard recommendations',
  {
    focus: 'shopping',
    maxResults: 8,
    answer: true
  }
);
```

## Common Patterns

### Pattern 1: Quick Answer

When you need a fast answer to a question:

```json
{
  "query": "what are React Server Components",
  "focus": "coding",
  "max_results": 10,
  "include_answer": true,
  "deep_search": false
}
```

### Pattern 2: URL Collection

When building a resource list:

```json
{
  "query": "TypeScript advanced tutorials",
  "focus": "coding",
  "max_results": 15,
  "include_answer": false,
  "deep_search": false
}
```

### Pattern 3: Deep Research

When you need comprehensive analysis:

```json
{
  "query": "microservices architecture patterns",
  "focus": "coding",
  "max_results": 20,
  "include_answer": true,
  "deep_search": true,
  "output_format": "markdown"
}
```

### Pattern 4: Filtered Search

When targeting specific sources:

```json
{
  "query": "GraphQL vs REST comparison",
  "focus": "coding",
  "max_results": 10,
  "include_answer": true,
  "include_domains": [
    "apollo.com",
    "graphql.org",
    "www.howtographql.com"
  ]
}
```

### Pattern 5: Recent Content

When freshness matters:

```json
{
  "query": "JavaScript features 2026",
  "focus": "coding",
  "max_results": 12,
  "include_answer": true,
  "time_range": "year"
}
```

## Error Handling

```python
def safe_search(query, focus="general", max_results=10):
    try:
        client = NimbleSearch()
        return client.search(query, focus, max_results)
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 401:
            print("Authentication failed. Check your API key.")
        elif e.response.status_code == 429:
            print("Rate limit exceeded. Please wait and retry.")
        elif e.response.status_code == 400:
            print(f"Invalid request: {e.response.json()['error']['message']}")
        else:
            print(f"Unexpected error: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return None

# Usage
results = safe_search("Python async patterns", "coding", 5)
if results:
    print(f"Found {results['total_results']} results")
```

## Tips for Success

1. **Match focus to query type**: coding for programming, news for current events
2. **Start with 10 results**: Balance between coverage and speed
3. **Use answer generation**: When synthesizing information
4. **Filter domains**: For higher quality and relevance
5. **Add date filters**: For time-sensitive queries
6. **Handle errors gracefully**: Always implement proper error handling
7. **Cache results**: Avoid duplicate API calls
8. **Test queries**: Start simple, iterate based on results

### examples/competitive-analysis.md

# Competitive Analysis Patterns

Workflows for competitive intelligence and market analysis.

## Prerequisites

**Nimble API Key Required** - Get your key at https://www.nimbleway.com/

Set the `NIMBLE_API_KEY` environment variable using your platform's method:
- **Claude Code:** `~/.claude/settings.json` with `env` object
- **VS Code/GitHub Copilot:** GitHub Actions secrets
- **Shell:** `export NIMBLE_API_KEY="your-key"`

## Brand Monitoring

```python
def monitor_brand(brand_name, competitors=None):
    """Track brand mentions and competitive positioning"""

    # Brand news and updates
    brand_news = client.search(
        f"{brand_name} latest news announcements",
        focus="news",
        max_results=15,
        time_range="month",
        include_answer=True
    )

    # Social sentiment
    social_sentiment = client.search(
        f"{brand_name} customer opinions reviews",
        focus="social",
        max_results=12,
        include_domains=["twitter.com", "reddit.com"]
    )

    # Competitor comparison
    if competitors:
        competitor_query = f"{brand_name} vs {' vs '.join(competitors)}"
        comparison = client.search(
            competitor_query,
            focus="general",
            max_results=10,
            include_answer=True
        )
    else:
        comparison = None

    return {
        "recent_news": brand_news['answer'],
        "social_mentions": [r['title'] for r in social_sentiment['results']],
        "competitive_comparison": comparison['answer'] if comparison else None
    }
```

## Product Comparison

```python
def compare_products(product_a, product_b, category):
    """Detailed product comparison across multiple dimensions"""

    # Feature comparison
    features = client.search(
        f"{product_a} vs {product_b} features comparison {category}",
        focus="shopping",
        max_results=10,
        include_answer=True
    )

    # User reviews
    reviews_a = client.search(
        f"{product_a} user reviews {category}",
        focus="social",
        max_results=8,
        include_domains=["reddit.com", "amazon.com", "g2.com"]
    )

    reviews_b = client.search(
        f"{product_b} user reviews {category}",
        focus="social",
        max_results=8,
        include_domains=["reddit.com", "amazon.com", "g2.com"]
    )

    # Expert opinions
    expert = client.search(
        f"{product_a} {product_b} expert review {category}",
        focus="general",
        max_results=10,
        include_answer=True
    )

    return {
        "feature_comparison": features['answer'],
        "product_a_reviews": [r['title'] for r in reviews_a['results']],
        "product_b_reviews": [r['title'] for r in reviews_b['results']],
        "expert_analysis": expert['answer']
    }
```

## Market Share Analysis

```python
def analyze_market_share(industry, top_players):
    """Analyze market positioning and share"""

    # Industry overview
    overview = client.search(
        f"{industry} market overview leaders",
        focus="general",
        max_results=12,
        include_answer=True
    )

    # Recent market shifts
    trends = client.search(
        f"{industry} market trends changes 2026",
        focus="news",
        max_results=15,
        start_date="2025-10-01",
        include_answer=True
    )

    # Individual player analysis
    player_data = {}
    for player in top_players:
        data = client.search(
            f"{player} {industry} market position",
            focus="news",
            max_results=8,
            include_answer=True
        )
        player_data[player] = data['answer']

    return {
        "market_overview": overview['answer'],
        "recent_trends": trends['answer'],
        "players": player_data
    }
```

## Technical Stack Analysis

```python
def analyze_tech_stack(company_name):
    """Analyze company's technology choices"""

    # Technology stack
    stack = client.search(
        f"{company_name} technology stack architecture",
        focus="coding",
        max_results=10,
        include_domains=["stackshare.io", "github.com", "builtwith.com"]
    )

    # Developer practices
    practices = client.search(
        f"{company_name} engineering practices culture",
        focus="coding",
        max_results=10,
        include_answer=True
    )

    # Open source presence
    opensource = client.search(
        f"{company_name} open source projects contributions",
        focus="coding",
        max_results=12,
        include_domains=["github.com", "gitlab.com"]
    )

    return {
        "tech_stack": [r['url'] for r in stack['results']],
        "engineering_practices": practices['answer'],
        "opensource_presence": [r['title'] for r in opensource['results']]
    }
```

### examples/deep-research.md

# Deep Research Workflow

Multi-step research patterns for comprehensive analysis.

## Prerequisites

**Nimble API Key Required** - Get your key at https://www.nimbleway.com/

Set the `NIMBLE_API_KEY` environment variable using your platform's method:
- **Claude Code:** `~/.claude/settings.json` with `env` object
- **VS Code/GitHub Copilot:** GitHub Actions secrets
- **Shell:** `export NIMBLE_API_KEY="your-key"`

The examples below assume `$NIMBLE_API_KEY` is set.

## Complete Research Workflow

### Scenario: Researching a New Technology

**Step 1: Overview (General Understanding)**

```python
# Get broad understanding of the topic
overview = client.search(
    "Svelte 5 web framework overview and features",
    focus="general",
    max_results=10,
    include_answer=True
)

print("Overview:", overview['answer'])
```

**Step 2: Technical Deep Dive**

```python
# Get technical details and code examples
technical = client.search(
    "Svelte 5 runes and reactivity system examples",
    focus="coding",
    max_results=15,
    include_answer=False,
    deep_search=True,
    include_domains=["svelte.dev", "github.com"]
)

# Analyze full content from official docs
for result in technical['results']:
    if result.get('content'):
        analyze_technical_content(result['content'])
```

**Step 3: Recent Developments**

```python
# Check latest news and updates
news = client.search(
    "Svelte 5 latest updates and releases 2026",
    focus="news",
    max_results=8,
    include_answer=True,
    time_range="month"
)

print("Recent developments:", news['answer'])
```

**Step 4: Community Sentiment**

```python
# Get developer opinions and experiences
community = client.search(
    "Svelte 5 developer experiences and opinions",
    focus="social",
    max_results=12,
    include_domains=["reddit.com", "news.ycombinator.com", "dev.to"]
)

# Analyze community feedback
for result in community['results']:
    print(f"Community: {result['title']} - {result['url']}")
```

**Step 5: Academic/Research Context**

```python
# Find research papers or in-depth analysis
research = client.search(
    "frontend framework performance comparisons",
    focus="academic",
    max_results=10,
    include_answer=True,
    include_domains=["arxiv.org", "scholar.google.com"]
)

print("Research findings:", research['answer'])
```

**Step 6: Synthesis**

```python
def synthesize_research(overview, technical, news, community, research):
    """Combine all findings into comprehensive report"""
    report = {
        "overview": overview['answer'],
        "technical_resources": [r['url'] for r in technical['results']],
        "recent_developments": news['answer'],
        "community_sentiment": [r['title'] for r in community['results']],
        "research_findings": research['answer']
    }
    return report

final_report = synthesize_research(overview, technical, news, community, research)
```

## Comparative Analysis Workflow

### Scenario: Comparing Two Technologies

```python
def compare_technologies(tech_a, tech_b):
    """Deep comparison of two technologies"""

    # Step 1: Individual overviews
    overview_a = client.search(
        f"{tech_a} features and capabilities",
        focus="coding",
        max_results=10,
        include_answer=True
    )

    overview_b = client.search(
        f"{tech_b} features and capabilities",
        focus="coding",
        max_results=10,
        include_answer=True
    )

    # Step 2: Direct comparison
    comparison = client.search(
        f"{tech_a} vs {tech_b} comparison",
        focus="coding",
        max_results=15,
        include_answer=True,
        deep_search=True
    )

    # Step 3: Performance benchmarks
    performance = client.search(
        f"{tech_a} {tech_b} performance benchmarks",
        focus="coding",
        max_results=10,
        include_domains=["github.com", "benchmarks.org"]
    )

    # Step 4: Community preferences
    community = client.search(
        f"{tech_a} vs {tech_b} developer opinions",
        focus="social",
        max_results=12,
        include_domains=["reddit.com", "news.ycombinator.com"]
    )

    # Step 5: Recent trends
    trends = client.search(
        f"{tech_a} {tech_b} adoption trends 2026",
        focus="news",
        max_results=8,
        time_range="month",
        include_answer=True
    )

    return {
        "tech_a_overview": overview_a['answer'],
        "tech_b_overview": overview_b['answer'],
        "comparison": comparison['answer'],
        "performance_links": [r['url'] for r in performance['results']],
        "community_opinions": [r['title'] for r in community['results']],
        "trends": trends['answer']
    }

# Usage
report = compare_technologies("React", "Vue.js")
```

## Market Research Workflow

### Scenario: Understanding a Market Space

```python
def market_research(topic, industry):
    """Comprehensive market research"""

    # Step 1: Market overview
    overview = client.search(
        f"{topic} market overview {industry}",
        focus="general",
        max_results=12,
        include_answer=True
    )

    # Step 2: Recent news and trends
    trends = client.search(
        f"{topic} {industry} trends 2026",
        focus="news",
        max_results=15,
        include_answer=True,
        start_date="2025-10-01"
    )

    # Step 3: Academic research
    research = client.search(
        f"{topic} {industry} research analysis",
        focus="academic",
        max_results=10,
        include_answer=True
    )

    # Step 4: Product landscape
    products = client.search(
        f"{topic} {industry} products and solutions",
        focus="shopping",
        max_results=12,
        include_answer=True
    )

    # Step 5: Social sentiment
    sentiment = client.search(
        f"{topic} {industry} discussions",
        focus="social",
        max_results=10,
        include_domains=["linkedin.com", "twitter.com"]
    )

    return {
        "market_overview": overview['answer'],
        "trends": trends['answer'],
        "research_insights": research['answer'],
        "product_landscape": products['answer'],
        "social_sentiment": [r['title'] for r in sentiment['results']]
    }

# Usage
report = market_research("AI agents", "software development")
```

## Problem-Solving Workflow

### Scenario: Debugging Complex Issue

```python
def debug_issue(error_message, context):
    """Multi-angle approach to solving technical problems"""

    # Step 1: Direct error search
    exact_match = client.search(
        f'"{error_message}" {context}',
        focus="coding",
        max_results=8,
        include_domains=["stackoverflow.com", "github.com"]
    )

    # Step 2: Broader search if no exact matches
    if exact_match['total_results'] < 3:
        broader = client.search(
            f"{context} common errors and solutions",
            focus="coding",
            max_results=12,
            include_answer=True
        )
    else:
        broader = None

    # Step 3: Official documentation
    docs = client.search(
        f"{context} documentation error handling",
        focus="coding",
        max_results=5,
        include_domains=["official-docs.com"]  # Replace with actual domain
    )

    # Step 4: Community discussions
    community = client.search(
        f"{error_message} {context}",
        focus="social",
        max_results=8,
        include_domains=["reddit.com", "dev.to"]
    )

    # Step 5: Recent solutions
    recent = client.search(
        f"{error_message} {context} fix",
        focus="coding",
        max_results=8,
        time_range="month",  # Recent solutions
        include_answer=True
    )

    return {
        "exact_matches": [r['url'] for r in exact_match['results']],
        "broader_context": broader['answer'] if broader else None,
        "official_docs": [r['url'] for r in docs['results']],
        "community_discussions": [r['url'] for r in community['results']],
        "recent_solutions": recent['answer']
    }

# Usage
solutions = debug_issue(
    "TypeError: Cannot read property 'map' of undefined",
    "React components"
)
```

## Learning Path Workflow

### Scenario: Creating a Learning Plan

```python
def create_learning_path(topic, skill_level="beginner"):
    """Build comprehensive learning resources"""

    # Step 1: Beginner resources
    if skill_level == "beginner":
        beginner = client.search(
            f"{topic} tutorial for beginners",
            focus="coding",
            max_results=12,
            include_answer=False,
            deep_search=True
        )
    else:
        beginner = None

    # Step 2: Core concepts
    concepts = client.search(
        f"{topic} core concepts and fundamentals",
        focus="coding",
        max_results=15,
        include_answer=True,
        deep_search=True
    )

    # Step 3: Practical examples
    examples = client.search(
        f"{topic} practical examples and projects",
        focus="coding",
        max_results=15,
        include_domains=["github.com", "codepen.io"]
    )

    # Step 4: Best practices
    best_practices = client.search(
        f"{topic} best practices and patterns",
        focus="coding",
        max_results=10,
        include_answer=True
    )

    # Step 5: Advanced topics
    advanced = client.search(
        f"{topic} advanced techniques",
        focus="coding",
        max_results=10,
        include_answer=True
    )

    # Step 6: Recent developments
    latest = client.search(
        f"{topic} latest features 2026",
        focus="news",
        max_results=8,
        time_range="month"
    )

    return {
        "beginner_resources": [r['url'] for r in beginner['results']] if beginner else [],
        "core_concepts": concepts['answer'],
        "practical_examples": [r['url'] for r in examples['results']],
        "best_practices": best_practices['answer'],
        "advanced_topics": advanced['answer'],
        "latest_updates": [r['title'] for r in latest['results']]
    }

# Usage
learning_plan = create_learning_path("GraphQL", skill_level="intermediate")
```

## Competitive Analysis Workflow

### Scenario: Analyzing Competitors

```python
def competitive_analysis(company_name, industry):
    """Analyze company and competitive landscape"""

    # Step 1: Company overview
    company = client.search(
        f"{company_name} company overview products",
        focus="general",
        max_results=10,
        include_answer=True,
        include_domains=[f"{company_name.lower()}.com"]
    )

    # Step 2: News and updates
    news = client.search(
        f"{company_name} news updates",
        focus="news",
        max_results=15,
        start_date="2025-10-01",
        include_answer=True
    )

    # Step 3: Competitive landscape
    competitors = client.search(
        f"{company_name} competitors {industry}",
        focus="general",
        max_results=12,
        include_answer=True
    )

    # Step 4: Customer sentiment
    sentiment = client.search(
        f"{company_name} reviews customer feedback",
        focus="social",
        max_results=15,
        include_domains=["reddit.com", "trustpilot.com", "g2.com"]
    )

    # Step 5: Technical analysis (if tech company)
    if industry in ["software", "tech", "saas"]:
        technical = client.search(
            f"{company_name} technical architecture stack",
            focus="coding",
            max_results=8,
            include_domains=["stackshare.io", "github.com"]
        )
    else:
        technical = None

    # Step 6: Market position
    market = client.search(
        f"{company_name} market share {industry}",
        focus="news",
        max_results=10,
        include_answer=True
    )

    return {
        "company_overview": company['answer'],
        "recent_news": news['answer'],
        "competitive_landscape": competitors['answer'],
        "customer_sentiment": [r['title'] for r in sentiment['results']],
        "technical_stack": [r['url'] for r in technical['results']] if technical else [],
        "market_position": market['answer']
    }

# Usage
analysis = competitive_analysis("Anthropic", "AI")
```

## Tips for Deep Research

1. **Start Broad, Then Narrow**: Begin with general searches, progressively focus
2. **Mix Focus Modes**: Combine different perspectives (coding, news, social, academic)
3. **Enable Content Extraction**: For key resources you'll analyze deeply
4. **Use Domain Filters**: Target authoritative sources for quality
5. **Check Multiple Timeframes**: Recent + historical for complete picture
6. **Generate Answers Strategically**: For synthesis steps, not collection steps
7. **Cache Intermediate Results**: Save API calls and enable re-analysis
8. **Document Findings**: Build structured reports from multiple searches
9. **Iterate Based on Results**: Let findings guide next search steps
10. **Synthesize at End**: Combine all perspectives for final analysis

## Performance Considerations

- **Parallel Searches**: Run independent searches concurrently
- **Progressive Loading**: Start with summaries, drill down as needed
- **Result Caching**: Store and reuse results across sessions
- **Smart Extraction**: Only extract content when you'll analyze it
- **Batch Similar Queries**: Group related searches together
- **Monitor API Usage**: Track costs for multi-step workflows

### references/api-reference.md

# Nimble Search API Reference

Complete API documentation for the Nimble Search endpoint.

## Prerequisites

**Nimble API Key Required** - Get your key at https://www.nimbleway.com/

Set the `NIMBLE_API_KEY` environment variable:

- **Claude Code:** Add to `~/.claude/settings.json` in `env` object
- **VS Code/GitHub Copilot:** Use GitHub Actions secrets or repository config
- **Shell:** `export NIMBLE_API_KEY="your-api-key-here"`

The skill works with any platform that supports environment variables.

## Authentication

All requests require an API key passed in the Authorization header:

```bash
Authorization: Bearer $NIMBLE_API_KEY
```

**Always validate the API key before making requests:**

```bash
if [ -z "$NIMBLE_API_KEY" ]; then
  echo "❌ Error: NIMBLE_API_KEY not configured"
  echo "Get your key at https://www.nimbleway.com/"
  echo "Set using your platform's environment variable method"
  exit 1
fi
```

## Endpoint

```
POST https://nimble-retriever.webit.live/search
```

## Request Parameters

### Required Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `query` | string | Search query (max 500 characters) |

### Optional Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `focus` | string | `"general"` | Search focus mode: `general`, `coding`, `news`, `academic`, `shopping`, `social`, `geo`, `location` |
| `max_results` | integer | `10` | Number of results to return (1-100) |
| `include_answer` | boolean | `false` | Generate AI-powered answer from results |
| `deep_search` | boolean | `true` | **Recommended: `false`** for fastest response. Set `true` only when full page content is needed |
| `output_format` | string | `"markdown"` | Content format: `markdown`, `plain_text`, `simplified_html` |
| `include_domains` | array | `[]` | Only include results from these domains (max 50) |
| `exclude_domains` | array | `[]` | Exclude results from these domains (max 50) |
| `time_range` | string | `null` | **Recommended:** Filter by recency: `hour`, `day`, `week`, `month`, `year` |
| `start_date` | string | `null` | Filter results after this date (YYYY-MM-DD or YYYY). Mutually exclusive with `time_range` |
| `end_date` | string | `null` | Filter results before this date (YYYY-MM-DD or YYYY). Mutually exclusive with `time_range` |
| `content_type` | array | `[]` | Filter by file type (general focus only): `pdf`, `docx`, `documents`, etc. |
| `max_subagents` | integer | `3` | Max parallel subagents for shopping/social/geo (1-5) |
| `locale` | string | `"en"` | Search language locale |
| `country` | string | `"US"` | Search country code |

## Request Example

```bash
curl -X POST https://nimble-retriever.webit.live/search \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "React Server Components tutorial",
    "focus": "coding",
    "max_results": 10,
    "include_answer": true,
    "deep_search": false,
    "time_range": "month",
    "include_domains": ["reactjs.org", "nextjs.org"]
  }'
```

## Time Filtering

### Using time_range (Recommended)

For simple recency filtering, use `time_range` - it's the easiest way to filter results by how recent they are:

```json
{
  "query": "AI developments",
  "focus": "news",
  "time_range": "week"
}
```

**Available values:**
- `"hour"` - Last hour
- `"day"` - Last 24 hours
- `"week"` - Last 7 days
- `"month"` - Last 30 days
- `"year"` - Last 365 days

### Using start_date and end_date (Alternative)

For precise date ranges, use `start_date` and `end_date`:

```json
{
  "query": "tech trends 2026",
  "focus": "general",
  "start_date": "2026-01-01",
  "end_date": "2026-06-30"
}
```

**Date formats:**
- Full date: `YYYY-MM-DD` (e.g., `"2026-01-15"`)
- Year only: `YYYY` (e.g., `"2026"`)

**Important:** `time_range` and date filters (`start_date`/`end_date`) are **mutually exclusive**. Using both will result in an error. `time_range` takes precedence and is recommended for most use cases.

## Deep Search Configuration

### When to use deep_search=false (Recommended)

Use `deep_search=false` for **fastest response** times:

```json
{
  "query": "React hooks tutorial",
  "focus": "coding",
  "deep_search": false
}
```

**Returns:** Title, description/snippet, URL for each result

**Best for:**
- Quick reference lookups
- URL discovery
- Fast research scans
- Answer generation (works with snippets)
- Resource collection

### When to use deep_search=true

Use `deep_search=true` only when you need **full page content**:

```json
{
  "query": "API documentation",
  "focus": "coding",
  "deep_search": true,
  "output_format": "markdown"
}
```

**Returns:** Full page content + title, description, URL

**Best for:**
- Detailed content analysis
- Text extraction and archiving
- Processing full documentation
- Building comprehensive datasets

**Performance note:** `deep_search=true` takes significantly longer as it fetches and parses full page content.

## Response Format

### Success Response (200 OK)

```json
{
  "status": "success",
  "query": "React Server Components tutorial",
  "focus": "coding",
  "total_results": 10,
  "results": [
    {
      "url": "https://reactjs.org/blog/2023/03/22/react-labs-what-we-have-been-working-on-march-2023.html",
      "title": "React Labs: What We've Been Working On – March 2023",
      "description": "An update on React Server Components and what we've learned...",
      "content": "Full page content in markdown format (if deep_search=true)",
      "published_date": "2023-03-22T00:00:00Z",
      "domain": "reactjs.org"
    }
  ],
  "include_answer": "React Server Components (RSC) is a new feature that allows...",
  "urls": [
    "https://reactjs.org/blog/2023/03/22/...",
    "https://nextjs.org/docs/app/building-your-application/..."
  ],
  "processing_time_ms": 1247
}
```

### Error Response

```json
{
  "status": "error",
  "error": {
    "code": "INVALID_PARAMETER",
    "message": "max_results must be between 1 and 20",
    "parameter": "max_results"
  }
}
```

## Response Fields

### Root Level

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | `"success"` or `"error"` |
| `query` | string | Original search query |
| `focus` | string | Focus mode used |
| `total_results` | integer | Number of results returned |
| `results` | array | Array of search result objects |
| `answer` | string | AI-generated answer (if `include_answer=true`) |
| `urls` | array | List of result URLs |
| `processing_time_ms` | integer | Processing time in milliseconds |

### Result Object

| Field | Type | Description |
|-------|------|-------------|
| `url` | string | Result URL |
| `title` | string | Page title |
| `description` | string | Page description/snippet |
| `content` | string | Full page content (if `deep_search=true`) |
| `published_date` | string | Publication date (ISO 8601) |
| `domain` | string | Domain name |

## Error Codes

| Code | HTTP Status | Description | Solution |
|------|------------|-------------|----------|
| `AUTHENTICATION_FAILED` | 401 | Invalid or missing API key | Check API key is correct and active |
| `RATE_LIMIT_EXCEEDED` | 429 | Too many requests | Wait and retry, or upgrade plan |
| `INVALID_PARAMETER` | 400 | Invalid parameter value | Check parameter format and constraints |
| `QUERY_TOO_LONG` | 400 | Query exceeds max length | Shorten query to ≤500 characters |
| `INVALID_FOCUS_MODE` | 400 | Unknown focus mode | Use valid focus mode |
| `INVALID_DATE_FORMAT` | 400 | Invalid start_date format | Use ISO 8601 format (YYYY-MM-DD) |
| `MAX_RESULTS_EXCEEDED` | 400 | max_results too large | Set max_results between 1-20 |
| `TIMEOUT` | 504 | Request timed out | Retry with fewer results |
| `INTERNAL_ERROR` | 500 | Server error | Retry with exponential backoff |

## Rate Limits

Rate limits vary by plan:

| Plan | Requests/Min | Requests/Day |
|------|-------------|--------------|
| Free | 10 | 100 |
| Basic | 60 | 1,000 |
| Pro | 300 | 10,000 |
| Enterprise | Custom | Custom |

Rate limit headers included in response:

```
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 45
X-RateLimit-Reset: 1640000000
```

## Best Practices

### Performance Optimization

1. **Start Small**: Begin with 10 results, increase if needed
2. **Cache Results**: Store results locally when appropriate
3. **Batch Queries**: Group related queries
4. **Use Focus Modes**: Dramatically improves relevance
5. **Domain Filtering**: Reduces noise, speeds up processing

### Cost Optimization

1. **Disable Content Extraction**: Only use when needed
2. **Minimize max_results**: More results = higher cost
3. **Skip Answer Generation**: When not synthesizing
4. **Smart Retries**: Don't retry immediately on errors
5. **Result Caching**: Avoid duplicate queries

### Quality Optimization

1. **Choose Right Focus**: Critical for relevance
2. **Specific Queries**: More context = better results
3. **Domain Filtering**: Target authoritative sources
4. **Date Filtering**: For time-sensitive queries
5. **Content Extraction**: For deeper analysis

## Code Examples

### Python

```python
import requests
import os

def nimble_search(query, focus="general", max_results=10):
    url = "https://nimble-retriever.webit.live/search"
    headers = {
        "Authorization": f"Bearer {os.getenv('NIMBLE_API_KEY')}",
        "Content-Type": "application/json"
    }
    data = {
        "query": query,
        "focus": focus,
        "max_results": max_results,
        "include_answer": True
    }

    response = requests.post(url, json=data, headers=headers)
    response.raise_for_status()
    return response.json()

# Usage
results = nimble_search("React hooks tutorial", focus="coding", max_results=5)
print(results["answer"])
for result in results["results"]:
    print(f"{result['title']}: {result['url']}")
```

### Node.js

```javascript
const axios = require('axios');

async function nimbleSearch(query, focus = 'general', maxResults = 10) {
  const url = 'https://nimble-retriever.webit.live/search';
  const headers = {
    'Authorization': `Bearer ${process.env.NIMBLE_API_KEY}`,
    'Content-Type': 'application/json'
  };
  const data = {
    query,
    focus,
    max_results: maxResults,
    answer: true
  };

  const response = await axios.post(url, data, { headers });
  return response.data;
}

// Usage
const results = await nimbleSearch('React hooks tutorial', 'coding', 5);
console.log(results.answer);
results.results.forEach(result => {
  console.log(`${result.title}: ${result.url}`);
});
```

### cURL

```bash
#!/bin/bash

QUERY="React hooks tutorial"
FOCUS="coding"
MAX_RESULTS=5

curl -X POST https://nimble-retriever.webit.live/search \
  -H "Authorization: Bearer $NIMBLE_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
  "query": "$QUERY",
  "focus": "$FOCUS",
  "max_results": $MAX_RESULTS,
  "include_answer": true
}
EOF
```

## Advanced Usage

### Parallel Searches

Run multiple searches concurrently for different perspectives:

```python
import asyncio
import aiohttp

async def parallel_search(queries):
    async with aiohttp.ClientSession() as session:
        tasks = [search_async(session, q) for q in queries]
        return await asyncio.gather(*tasks)

# Search with multiple focus modes
queries = [
    {"query": "AI frameworks", "focus": "coding"},
    {"query": "AI frameworks", "focus": "news"},
    {"query": "AI frameworks", "focus": "academic"}
]
results = await parallel_search(queries)
```

### Retry Logic

Implement exponential backoff for reliability:

```python
import time

def search_with_retry(query, max_retries=3):
    for attempt in range(max_retries):
        try:
            return nimble_search(query)
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:  # Rate limit
                wait_time = 2 ** attempt
                time.sleep(wait_time)
            else:
                raise
    raise Exception("Max retries exceeded")
```

### Response Caching

Cache results to avoid duplicate API calls:

```python
from functools import lru_cache
import hashlib
import json

@lru_cache(maxsize=100)
def cached_search(query, focus="general", max_results=10):
    return nimble_search(query, focus, max_results)

# Or use file-based caching
def file_cached_search(query, focus="general"):
    cache_key = hashlib.md5(f"{query}{focus}".encode()).hexdigest()
    cache_file = f"cache/{cache_key}.json"

    if os.path.exists(cache_file):
        with open(cache_file) as f:
            return json.load(f)

    results = nimble_search(query, focus)

    with open(cache_file, 'w') as f:
        json.dump(results, f)

    return results
```

## Troubleshooting

### Common Issues

**Issue: No results returned**
- Solution: Broaden query, try different focus mode, check domain filters

**Issue: Slow response times**
- Solution: Reduce max_results, disable content extraction, try simpler query

**Issue: Poor result relevance**
- Solution: Use more specific focus mode, add domain filters, refine query

**Issue: Rate limit errors**
- Solution: Add delays, reduce request frequency, upgrade plan

**Issue: Timeout errors**
- Solution: Reduce max_results, disable deep extraction, retry with backoff

### Debug Mode

Enable debug logging to troubleshoot:

```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

def nimble_search_debug(query, **kwargs):
    logger.debug(f"Search query: {query}")
    logger.debug(f"Parameters: {kwargs}")

    try:
        response = nimble_search(query, **kwargs)
        logger.debug(f"Results: {len(response['results'])} found")
        return response
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        raise
```

## Changelog

### Version 1.0.0 (Current)
- Initial release
- 8 focus modes
- LLM answer generation
- Deep content extraction
- Domain and date filtering

## Support

- Documentation: https://docs.nimbleway.com/nimble-sdk/search-api
- API Status: https://status.nimbleway.com
- Support: support@nimbleway.com
- Community: https://community.nimbleway.com

### references/focus-modes.md

# Focus Modes - Complete Guide

Nimble Search provides 8 specialized focus modes, each optimized with different ranking algorithms, source preferences, and result filtering to match specific query types.

## Mode Selection Decision Tree

```
Is this a programming/technical question?
├─ YES → coding
│
└─ NO → Is this time-sensitive or about current events?
    ├─ YES → news
    │
    └─ NO → Is this academic/scientific?
        ├─ YES → academic
        │
        └─ NO → Is this about products/shopping?
            ├─ YES → shopping
            │
            └─ NO → Is this about social media/community?
                ├─ YES → social
                │
                └─ NO → Is this about a location/place?
                    ├─ YES → location
                    │
                    └─ NO → Is this geographic/regional?
                        ├─ YES → geo
                        │
                        └─ NO → general
```

## Detailed Mode Reference

### 1. General Mode

**Best for:** Broad web searches, informational queries, general knowledge

**Characteristics:**
- Balanced ranking across diverse sources
- Includes websites, blogs, forums, documentation
- No specific source preference
- Good for exploratory searches

**Source Types:**
- General websites
- Blogs and articles
- Wikipedia and knowledge bases
- Documentation sites
- Forums and Q&A sites

**Example Queries:**
- "How does photosynthesis work"
- "History of the Roman Empire"
- "Best practices for remote work"
- "Explanation of blockchain technology"
- "Tips for learning a new language"

**When to Use:**
- Topic overviews
- General information gathering
- Exploratory research
- Multi-domain queries
- Unclear categorization

**Performance:**
- Response Time: Fast (1-2 seconds)
- Result Quality: Balanced
- Source Diversity: High

---

### 2. Coding Mode

**Best for:** Programming questions, technical documentation, code examples

**Characteristics:**
- Prioritizes technical content
- Ranks Stack Overflow, GitHub, dev blogs highly
- Filters for code-related content
- Optimized for technical accuracy

**Source Types:**
- Stack Overflow
- GitHub repositories
- Official documentation
- Dev.to, Medium technical blogs
- API references
- Programming tutorials

**Example Queries:**
- "React Server Components example"
- "How to implement async/await in Python"
- "TypeScript generic constraints tutorial"
- "Best practices for REST API design"
- "Docker compose multi-container setup"
- "JavaScript promise error handling"

**When to Use:**
- Programming questions
- Code examples needed
- Technical documentation
- API usage help
- Framework/library research
- Bug troubleshooting

**Performance:**
- Response Time: Fast (1-2 seconds)
- Result Quality: High for technical content
- Source Diversity: Medium (focused on dev platforms)

**Pro Tips:**
- Include language/framework name in query
- Be specific about version if relevant
- Add "example" or "tutorial" for code samples
- Use "best practices" for architectural guidance

---

### 3. News Mode

**Best for:** Current events, breaking news, recent announcements

**Characteristics:**
- Prioritizes recent content (hours to days old)
- Ranks news sites and publications highly
- Temporal relevance is primary factor
- Filters for journalistic content

**Source Types:**
- News websites (CNN, BBC, Reuters, etc.)
- Tech news (TechCrunch, The Verge, Ars Technica)
- Industry publications
- Press releases
- News aggregators

**Example Queries:**
- "Latest developments in artificial intelligence"
- "Recent quantum computing breakthroughs"
- "Today's stock market analysis"
- "Breaking news about space exploration"
- "Recent changes to privacy regulations"

**When to Use:**
- Current events research
- Breaking news monitoring
- Trending topic analysis
- Recent announcements
- Time-sensitive information
- Market updates

**Performance:**
- Response Time: Medium (2-3 seconds)
- Result Quality: High for recent content
- Recency: Excellent (hours to days)

**Pro Tips:**
- Use date filters for precise timeframes
- Add "latest", "recent", "breaking" to queries
- Specify timeframe (e.g., "last 24 hours")
- Check published dates in results

---

### 4. Academic Mode

**Best for:** Scholarly research, scientific papers, academic resources

**Characteristics:**
- Prioritizes peer-reviewed content
- Ranks academic databases highly
- Filters for scholarly writing
- Emphasizes citations and references

**Source Types:**
- Google Scholar
- ArXiv preprints
- PubMed articles
- University websites
- Research institution publications
- Academic journals

**Example Queries:**
- "Machine learning interpretability methods"
- "Climate change impact on biodiversity"
- "Quantum entanglement research papers"
- "Cognitive behavioral therapy effectiveness studies"
- "Neural network architecture comparisons"

**When to Use:**
- Research paper discovery
- Literature reviews
- Scientific evidence gathering
- Academic citations needed
- Peer-reviewed content required
- Scholarly analysis

**Performance:**
- Response Time: Medium (2-4 seconds)
- Result Quality: Very High (peer-reviewed)
- Source Authority: Excellent

**Pro Tips:**
- Include scientific terminology
- Add research keywords (study, analysis, review)
- Specify field/domain for better results
- Use author names if known
- Include year range for temporal filtering

---

### 5. Shopping Mode

**Best for:** Product searches, price comparisons, e-commerce research

**Characteristics:**
- Prioritizes e-commerce sites
- Includes product specifications
- Filters for shopping-relevant content
- May include pricing information

**Source Types:**
- E-commerce sites (Amazon, eBay, etc.)
- Retailer websites
- Product review sites
- Price comparison tools
- Shopping aggregators

**Example Queries:**
- "Best mechanical keyboards for programming"
- "Affordable noise-canceling headphones"
- "Standing desk reviews and comparisons"
- "Laptop recommendations for video editing"
- "Ergonomic office chair options"

**When to Use:**
- Product research
- Price comparison
- Shopping recommendations
- Product reviews
- Spec comparisons
- Purchase decisions

**Performance:**
- Response Time: Medium (2-3 seconds)
- Result Quality: High for products
- Price Accuracy: Varies by source

**Pro Tips:**
- Include product category
- Add specifications (size, features)
- Use "best", "top", "affordable" for recommendations
- Specify use case for targeted results
- Add "review" for detailed analysis

---

### 6. Social Mode

**Best for:** Social media content, community discussions, trending topics

**Characteristics:**
- Prioritizes social platforms
- Includes real-time content
- Filters for user-generated content
- Captures community sentiment

**Source Types:**
- Twitter/X posts
- Reddit discussions
- LinkedIn content
- YouTube videos
- Facebook posts (public)
- TikTok (where accessible)

**Example Queries:**
- "Twitter reactions to new AI announcement"
- "Reddit discussions about remote work"
- "Social media trends in 2026"
- "Community feedback on latest iPhone"
- "Viral posts about climate action"

**When to Use:**
- Social media monitoring
- Public sentiment analysis
- Trending topic discovery
- Community discussions
- User opinions and reactions
- Viral content research

**Performance:**
- Response Time: Medium (2-4 seconds)
- Result Quality: Variable (user-generated)
- Recency: Excellent (real-time)

**Pro Tips:**
- Include platform name if targeting specific network
- Use hashtags in queries
- Add "trending" for popular content
- Specify topic for focused results
- Check timestamps for recency

---

### 7. Geo Mode

**Best for:** Geographic information, regional data, area-specific queries

**Characteristics:**
- Prioritizes geographic content
- Includes maps and location data
- Filters for regional relevance
- Emphasizes spatial information

**Source Types:**
- Geographic databases
- Government websites
- Regional information sites
- Travel resources
- Local news (for area context)

**Example Queries:**
- "Population density of European cities"
- "Climate patterns in Pacific Northwest"
- "Geographic features of Sahara Desert"
- "Regional economic data for Southeast Asia"
- "Topography of Himalayan mountain range"

**When to Use:**
- Geographic research
- Regional data gathering
- Area comparisons
- Spatial analysis
- Environmental studies
- Demographic research

**Performance:**
- Response Time: Medium (2-3 seconds)
- Result Quality: High for geographic data
- Geographic Accuracy: Excellent

**Pro Tips:**
- Include specific location names
- Add geographic terms (region, area, zone)
- Specify data type (population, climate, etc.)
- Use proper place names
- Add context (urban, rural, coastal, etc.)

---

### 8. Location Mode

**Best for:** Local business searches, place-specific information, nearby services

**Characteristics:**
- Prioritizes local businesses
- Includes address and contact info
- Filters for place-specific content
- Emphasizes proximity and relevance

**Source Types:**
- Google Maps data
- Business directories
- Review platforms (Yelp, TripAdvisor)
- Local websites
- Business listings

**Example Queries:**
- "Italian restaurants in downtown Seattle"
- "Yoga studios near Central Park"
- "Bookstores in San Francisco Bay Area"
- "Coffee shops with WiFi in Austin"
- "Hiking trails near Denver"

**When to Use:**
- Local business discovery
- Place recommendations
- Nearby services
- Location-specific info
- Business contact details
- Review aggregation

**Performance:**
- Response Time: Medium (2-4 seconds)
- Result Quality: High for local content
- Location Accuracy: Excellent

**Pro Tips:**
- Include specific location (city, neighborhood)
- Add business type or category
- Use "near", "in", "around" for location context
- Specify features (WiFi, parking, outdoor seating)
- Add "reviews" for ratings and feedback

---

## Mode Comparison Table

| Mode | Best Use Case | Speed | Source Focus | Recency Weight | Depth |
|------|--------------|-------|--------------|----------------|-------|
| general | Broad searches | Fast | Diverse | Medium | Medium |
| coding | Programming | Fast | Dev platforms | Low | High |
| news | Current events | Medium | News sites | Very High | Medium |
| academic | Research | Medium | Scholarly | Low | Very High |
| shopping | Products | Medium | E-commerce | Medium | Medium |
| social | Social media | Medium | Social platforms | Very High | Low |
| geo | Geographic data | Medium | Geographic | Low | High |
| location | Local business | Medium | Business listings | Medium | Medium |

## Combining Focus Modes

For complex research tasks, consider sequential searches with different focus modes:

**Example: Comprehensive AI Framework Research**

1. **coding** - "AI agent frameworks comparison" → Technical details
2. **news** - "recent AI agent framework releases" → Latest developments
3. **academic** - "autonomous agent architecture research" → Theoretical foundations
4. **social** - "developer opinions on AI frameworks" → Community feedback

**Example: Product Research**

1. **shopping** - "4K monitors for programming" → Product options
2. **coding** - "optimal monitor setup for developers" → Technical requirements
3. **social** - "Reddit recommendations for programming monitors" → User experiences

## Advanced Tips

### Mode-Specific Query Optimization

**For coding mode:**
- Include framework/library versions
- Add error messages for debugging
- Use technical jargon freely
- Specify programming language

**For news mode:**
- Add temporal keywords (today, recent, latest)
- Include industry/sector for focused results
- Use headline-style phrasing
- Specify geographic region if relevant

**For academic mode:**
- Use precise scientific terminology
- Include methodology keywords (meta-analysis, RCT, etc.)
- Add author names if known
- Specify publication timeframe

**For shopping mode:**
- Include budget constraints (affordable, premium)
- Add use case (for gaming, for travel, etc.)
- Specify key features
- Use comparison keywords (vs, versus, compared to)

### When Multiple Modes Apply

If a query could fit multiple modes:

1. **Start with the most specific mode** (e.g., coding over general)
2. **Consider your primary need** (code example → coding; recent news → news)
3. **Try both modes** if results are unsatisfactory
4. **Use general mode** only as fallback

### Testing and Iteration

- **Test focus mode impact**: Run same query with different modes
- **Compare result quality**: Evaluate relevance and usefulness
- **Adjust based on results**: Switch modes if needed
- **Document patterns**: Note which modes work best for your use cases

## Mode-Specific Limitations

**General Mode**
- May lack depth in specialized topics
- Diverse results can dilute relevance
- Less optimized for any specific domain

**Coding Mode**
- May miss non-technical context
- Limited for theoretical computer science
- Best for practical programming, not algorithms research

**News Mode**
- Historical events get low relevance
- Academic papers ranked lower
- Optimized for recency over depth

**Academic Mode**
- Slower than other modes
- May be too formal for practical guides
- Limited access to paywalled content

**Shopping Mode**
- Affiliate content may dominate
- Price info may be outdated
- Review authenticity varies

**Social Mode**
- Content quality highly variable
- May include misinformation
- Context often missing
- Temporal context critical

**Geo Mode**
- Less relevant for local businesses
- May be too broad for specific places
- Better for regions than addresses

**Location Mode**
- Requires location context
- Business info may be outdated
- Limited to public listings
- Reviews may not be current

## Conclusion

Choosing the right focus mode is crucial for search quality. When in doubt:

1. Start with the most specific relevant mode
2. Use general mode as a fallback
3. Try 2-3 modes for important research
4. Document what works for your use cases

The investment in choosing the right focus mode pays dividends in result relevance and research efficiency.

### references/search-strategies.md

# Search Strategies - Best Practices

Advanced strategies for effective web research using Nimble Search API.

## Table of Contents

1. [Query Construction](#query-construction)
2. [Multi-Step Research](#multi-step-research)
3. [Domain Filtering](#domain-filtering)
4. [Temporal Strategies](#temporal-strategies)
5. [Result Optimization](#result-optimization)
6. [Answer Generation](#answer-generation)
7. [Content Extraction](#content-extraction)
8. [Error Recovery](#error-recovery)

---

## Query Construction

### Principles of Effective Queries

**Be Specific**
- ❌ "machine learning"
- ✅ "supervised learning algorithms for image classification"

**Include Context**
- ❌ "async patterns"
- ✅ "async/await error handling patterns in Node.js"

**Use Natural Language**
- ❌ "kubernetes +deployment -docker"
- ✅ "how to deploy applications to Kubernetes without Docker"

**Specify Intent**
- Add "tutorial", "example", "guide" for learning
- Add "comparison", "vs", "alternatives" for evaluation
- Add "best practices", "patterns" for architectural guidance

### Query Patterns by Goal

**Learning New Technology**
```
Pattern: "[Technology] [concept] tutorial with examples"
Example: "React hooks tutorial with practical examples"
Focus: coding
Max Results: 10
Answer: false (want multiple perspectives)
```

**Troubleshooting**
```
Pattern: "[Error message] [context] solution"
Example: "CORS error in Next.js API routes solution"
Focus: coding
Max Results: 5-8
Answer: true (want synthesis of solutions)
```

**Research Overview**
```
Pattern: "comprehensive guide to [topic] in [year]"
Example: "comprehensive guide to AI agent frameworks in 2026"
Focus: general or coding
Max Results: 15
Answer: true
Extract Content: true
```

**Comparative Analysis**
```
Pattern: "[Option A] vs [Option B] comparison [context]"
Example: "PostgreSQL vs MySQL for high-traffic applications"
Focus: coding
Max Results: 10
Answer: true
Domain Filter: ["stackoverflow.com", "dba.stackexchange.com"]
```

**Current Events**
```
Pattern: "latest [topic] [timeframe]"
Example: "latest quantum computing breakthroughs 2026"
Focus: news
Max Results: 15
Date Filter: last 30 days
Answer: true
```

---

## Multi-Step Research

### Progressive Research Strategy

Break complex research into sequential steps:

**Step 1: Overview**
- Focus: general
- Goal: Understand landscape
- Result Limit: 10-15
- Answer: true
- Extract: false

**Step 2: Deep Dive**
- Focus: specific mode (coding, academic, etc.)
- Goal: Detailed information
- Result Limit: 15-20
- Answer: false (analyzing sources)
- Extract: true

**Step 3: Current State**
- Focus: news
- Goal: Recent developments
- Result Limit: 10
- Answer: true
- Date Filter: recent

**Step 4: Community Insights**
- Focus: social
- Goal: Real-world experiences
- Result Limit: 10-15
- Answer: false (reviewing discussions)

### Example: Research New Framework

```
# Step 1: Technical Overview
Query: "Svelte 5 complete guide and features"
Focus: coding
Max Results: 12
Answer: true
Extract Content: false

# Step 2: Code Examples
Query: "Svelte 5 runes and state management examples"
Focus: coding
Max Results: 10
Domain Filter: ["svelte.dev", "github.com"]
Answer: false
Extract Content: true

# Step 3: Recent Updates
Query: "Svelte 5 latest changes and updates"
Focus: news
Max Results: 8
Date Filter: last 60 days
Answer: true

# Step 4: Developer Opinions
Query: "developer experiences with Svelte 5"
Focus: social
Max Results: 10
Domain Filter: ["reddit.com", "news.ycombinator.com"]
Answer: false
```

### Research Workflows

**Academic Research Workflow**

```
1. Literature Discovery (academic mode)
   → Identify key papers and authors

2. Citation Tracking (general mode)
   → "papers citing [key paper title]"

3. Methodology Review (academic mode)
   → "[methodology] applied to [domain]"

4. Current Developments (news mode)
   → "recent research in [field]"

5. Synthesis
   → Generate comprehensive answer from all steps
```

**Product Selection Workflow**

```
1. Category Overview (shopping mode)
   → "[product category] options and features"

2. Technical Requirements (coding mode, if technical)
   → "technical specifications for [product]"

3. User Reviews (social mode)
   → "[product] user experiences and reviews"

4. Price Comparison (shopping mode)
   → "best deals on [product]"

5. Final Decision
   → Synthesize findings with answer generation
```

---

## Domain Filtering

### Strategic Domain Usage

**Include Domains: When to Use**

Use `include_domains` to:
- Focus on authoritative sources
- Target specific platforms
- Ensure source quality
- Reduce noise in results

**Example Use Cases**

**Technical Documentation**
```json
{
  "include_domains": [
    "docs.python.org",
    "developer.mozilla.org",
    "reactjs.org"
  ]
}
```

**Open Source Research**
```json
{
  "include_domains": [
    "github.com",
    "gitlab.com",
    "bitbucket.org"
  ]
}
```

**Academic Sources**
```json
{
  "include_domains": [
    "scholar.google.com",
    "arxiv.org",
    "pubmed.ncbi.nlm.nih.gov"
  ]
}
```

**News Outlets**
```json
{
  "include_domains": [
    "reuters.com",
    "apnews.com",
    "bbc.com",
    "npr.org"
  ]
}
```

### Exclude Domains: When to Use

Use `exclude_domains` to:
- Remove spam or low-quality sites
- Filter out specific competitors
- Avoid paywalled content
- Eliminate duplicate sources

**Example Use Cases**

**Avoid Aggregators**
```json
{
  "exclude_domains": [
    "pinterest.com",
    "quora.com"
  ]
}
```

**Skip Paywalls**
```json
{
  "exclude_domains": [
    "medium.com",
    "nytimes.com"
  ]
}
```

**Competitive Research**
```json
{
  "exclude_domains": [
    "competitor1.com",
    "competitor2.com"
  ]
}
```

### Domain Filter Strategies

**Authoritative Sources Pattern**

Combine trusted domains with broad query:

```json
{
  "query": "best practices for API design",
  "focus": "coding",
  "include_domains": [
    "swagger.io",
    "martinfowler.com",
    "developers.google.com",
    "aws.amazon.com"
  ],
  "max_results": 10
}
```

**Platform-Specific Research**

Target specific platforms:

```json
{
  "query": "async programming patterns discussion",
  "focus": "social",
  "include_domains": [
    "reddit.com",
    "news.ycombinator.com",
    "dev.to"
  ],
  "max_results": 15
}
```

**Quality Control Pattern**

Exclude known low-quality sources:

```json
{
  "query": "web development tutorials",
  "focus": "coding",
  "exclude_domains": [
    "w3schools.com",  // if you prefer other sources
    "tutorialspoint.com"
  ],
  "max_results": 12
}
```

---

## Temporal Strategies

### Time Filtering Approaches

**Using time_range (Recommended)**

For simple recency filtering, use `time_range` - better UX:

```json
{
  "query": "AI agent frameworks",
  "focus": "coding",
  "time_range": "month",  // last 30 days
  "max_results": 10
}
```

Available values: `hour`, `day`, `week`, `month`, `year`

**News Monitoring with time_range**

For current events:

```json
{
  "query": "quantum computing developments",
  "focus": "news",
  "time_range": "week",  // last 7 days
  "max_results": 20
}
```

**Using start_date/end_date (Alternative)**

For precise date ranges:

```json
{
  "query": "React trends Q1 2026",
  "focus": "coding",
  "start_date": "2026-01-01",  // From January 1st
  "end_date": "2026-03-31",    // Until March 31st
  "max_results": 15
}
```

**Important:** `time_range` and `start_date`/`end_date` are mutually exclusive.

### Time-Based Research Patterns

**Trend Analysis**

Compare different time periods:

```
# Current State
Query: "serverless architecture trends"
Date Filter: 2026-01-01
Focus: news

# Historical Context
Query: "serverless architecture adoption"
Date Filter: 2024-01-01
Focus: general

# Compare results to identify trends
```

**Technology Evolution**

Track how documentation changes:

```
# Latest Version
Query: "Python 3.12 new features"
Date Filter: 2025-01-01
Focus: coding

# Previous Version
Query: "Python 3.11 features"
Date Filter: 2024-01-01
Focus: coding
```

---

## Result Optimization

### Max Results Guidelines

**Quick Reference (5-10 results)**
- Fast searches
- Known topic
- Specific question
- Time-sensitive queries

**Standard Research (10-15 results)**
- Moderate depth needed
- Balanced speed/coverage
- Most use cases
- Comparison tasks

**Comprehensive Research (15-20 results)**
- Deep analysis required
- Multiple perspectives needed
- Academic research
- Unknown territory

**Budget Considerations**

More results = higher cost:
- Start with fewer results
- Increase if needed
- Use answer generation to synthesize fewer sources
- Cache results to avoid re-fetching

### Result Quality Optimization

**Technique 1: Iterative Refinement**

```
1. Initial Search (10 results)
2. Analyze quality
3. Refine query based on results
4. Search again with refined query
5. Compare and synthesize
```

**Technique 2: Multi-Query Approach**

```
Run parallel searches with variations:
- Different focus modes
- Different phrasings
- Different date ranges
- Merge and deduplicate results
```

**Technique 3: Hierarchical Search**

```
1. Broad query (general understanding)
2. Specific queries (deep dives)
3. Related queries (peripheral knowledge)
4. Synthesis (combine all insights)
```

---

## Answer Generation

### When to Generate Answers

**✅ Generate answers for:**

1. **Synthesis Tasks**
   - Combining multiple sources
   - Comparative analysis
   - Summarizing developments

2. **Overview Requests**
   - Topic introductions
   - Concept explanations
   - "What is X?" queries

3. **Decision Support**
   - "Should I use X or Y?"
   - "Best approach for Z?"
   - Recommendation requests

4. **Current Events**
   - News summaries
   - Trend analysis
   - Recent developments

**❌ Skip answers for:**

1. **Resource Collection**
   - Building reading lists
   - Gathering references
   - Link aggregation

2. **Original Source Needed**
   - Legal/regulatory info
   - Academic citations
   - Official documentation

3. **Manual Analysis Required**
   - Deep technical review
   - Code analysis
   - Detailed comparison

4. **Speed Critical**
   - Quick lookups
   - Simple fact checks
   - URL discovery only

### Answer Quality Tips

**Provide Context in Query**

❌ Poor: "machine learning"
✅ Good: "explain machine learning concepts for software engineers with examples"

**Specify Answer Format**

- Add "with examples" for concrete cases
- Add "step-by-step" for procedures
- Add "comparison" for evaluations
- Add "pros and cons" for balanced view

**Optimize Result Count**

- 10-15 results: Good answer quality
- 5-8 results: Fast but may lack depth
- 15-20 results: Comprehensive but slower

**Combine with Content Extraction**

For best answers, enable content extraction:

```json
{
  "query": "comprehensive guide to Web Workers",
  "focus": "coding",
  "max_results": 12,
  "include_answer": true,
  "deep_search": true  // More context for better answers
}
```

---

## Content Extraction

### When to Extract Content

**✅ Extract content for:**

1. **Deep Analysis**
   - Detailed research
   - Content archiving
   - Full-text search
   - Data collection

2. **Answer Generation**
   - Better LLM context
   - Improved synthesis
   - Complete information

3. **Offline Usage**
   - Save for later
   - Build knowledge base
   - Archive research

**❌ Skip extraction for:**

1. **Quick Searches**
   - URL collection only
   - Fast overview
   - Title/description sufficient

2. **Link Building**
   - Reference lists
   - Resource compilation
   - Bookmark gathering

3. **Cost/Speed Concerns**
   - High-volume searches
   - Tight budgets
   - Time-sensitive queries

### Parsing Format Selection

**Markdown (Recommended Default)**
- Best readability
- Preserves structure
- Good for LLM processing
- Maintains links

**Plain Text**
- Fastest processing
- Smallest size
- Strip all formatting
- Best for analysis/indexing

**Simplified HTML**
- Preserves some structure
- Good for display
- Maintains semantic elements
- Useful for republishing

### Extraction Strategies

**Progressive Extraction**

```
1. Search without extraction (get URLs)
2. Review titles/descriptions
3. Extract content for promising URLs only
4. Analyze extracted content
```

**Selective Extraction**

```json
{
  "query": "React performance optimization",
  "focus": "coding",
  "max_results": 15,
  "deep_search": true,
  "include_domains": [
    "reactjs.org",  // Only extract from trusted sources
    "web.dev"
  ]
}
```

---

## Error Recovery

### Common Error Scenarios

**No Results Found**

Recovery strategies:
1. Broaden query (remove specific terms)
2. Try different focus mode
3. Remove domain filters
4. Adjust date filter
5. Check for typos

**Timeout / Slow Response**

Recovery strategies:
1. Reduce max_results
2. Disable content extraction
3. Remove deep content options
4. Try simpler query
5. Retry after delay

**Rate Limit Exceeded**

Recovery strategies:
1. Add delays between requests
2. Reduce result counts
3. Cache results
4. Batch queries
5. Upgrade API tier

**Poor Result Quality**

Recovery strategies:
1. Change focus mode
2. Add domain filters
3. Refine query phrasing
4. Add more context
5. Use multi-step approach

### Retry Logic

**Exponential Backoff Pattern**

```
Attempt 1: Immediate
Attempt 2: Wait 1 second
Attempt 3: Wait 2 seconds
Attempt 4: Wait 4 seconds
Attempt 5: Wait 8 seconds
Max Attempts: 5
```

**Progressive Simplification**

```
Try 1: Full query with all options
Try 2: Remove content extraction
Try 3: Reduce max_results by half
Try 4: Remove domain filters
Try 5: Simplify query, basic options
```

### Error Handling Best Practices

1. **Log Errors**: Track failures for pattern analysis
2. **Graceful Degradation**: Fallback to simpler searches
3. **User Feedback**: Inform about issues and retries
4. **Cache Successes**: Save good results
5. **Monitor Patterns**: Identify systematic issues

---

## Advanced Patterns

### The Research Sandwich

Combine multiple strategies:

```
1. Broad Overview (general, 10 results, answer)
2. Specific Deep Dives (specific focus, 15 results, extract)
3. Current State (news, 8 results, answer)
4. Synthesis (combine all findings)
```

### The Domain Ladder

Progress through source quality:

```
1. General web (general focus)
2. Curated domains (with include filter)
3. Official docs only (strict domain filter)
4. Primary sources (academic/official)
```

### The Time Machine

Temporal analysis pattern:

```
1. Current (last 30 days)
2. Recent (last year)
3. Historical (2+ years ago)
4. Compare evolution
```

---

## Conclusion

Effective search strategies combine:
- Thoughtful query construction
- Appropriate focus mode selection
- Strategic domain filtering
- Smart result optimization
- Intentional answer generation
- Selective content extraction
- Robust error handling

Master these patterns to maximize research efficiency and result quality.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ilchemla",
  "slug": "nimble-web-search",
  "displayName": "Nimble Web Search",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769952963857,
    "commit": "https://github.com/clawdbot/skills/commit/21185669fc6e63114c1f5c7999b7451adb166921"
  },
  "history": []
}
```

### scripts/search.sh

```shell
#!/usr/bin/env bash
# Nimble Web Search - Agent Skill Wrapper
# Usage: ./scripts/search.sh '{"query": "...", "focus": "general", "max_results": 10}'

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

print_error() {
    echo -e "${RED}Error: $1${NC}" >&2
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}" >&2
}

# Check if input provided
if [ $# -eq 0 ]; then
    echo "Usage: $0 '<json>'"
    echo ""
    echo "Examples:"
    echo "  $0 '{\"query\": \"React hooks\", \"focus\": \"coding\"}'"
    echo "  $0 '{\"query\": \"AI news\", \"focus\": \"news\", \"max_results\": 15}'"
    echo "  $0 '{\"query\": \"research papers\", \"focus\": \"academic\", \"include_answer\": true}'"
    echo ""
    echo "Available focus modes:"
    echo "  general, coding, news, academic, shopping, social, geo, location"
    exit 1
fi

JSON_INPUT="$1"

# Validate API key
if [ -z "${NIMBLE_API_KEY:-}" ]; then
    print_error "NIMBLE_API_KEY environment variable not set"
    echo ""
    echo "Get your API key at: https://www.nimbleway.com/"
    echo ""
    echo "Configure using your platform's method:"
    echo "  Claude Code: Add to ~/.claude/settings.json"
    echo '  {"env": {"NIMBLE_API_KEY": "your-key"}}'
    echo ""
    echo "  Shell: export NIMBLE_API_KEY=\"your-key\""
    exit 1
fi

# Validate JSON syntax
if ! echo "$JSON_INPUT" | jq empty 2>/dev/null; then
    print_error "Invalid JSON syntax"
    echo ""
    echo "Example valid JSON:"
    echo '  {"query": "search term", "focus": "general"}'
    exit 1
fi

# Validate required field
if ! echo "$JSON_INPUT" | jq -e '.query' >/dev/null 2>&1; then
    print_error "Missing required field: query"
    echo ""
    echo "The 'query' field is required in your JSON input"
    exit 1
fi

# Add performance-optimized defaults if not specified
# deep_search defaults to false for 5-10x faster responses
JSON_WITH_DEFAULTS=$(echo "$JSON_INPUT" | jq '. + {deep_search: (.deep_search // false)}')

# Auto-detect platform
detect_platform() {
    if [ -n "${CLAUDE_CODE_VERSION:-}" ]; then
        echo "claude-code"
    elif [ -n "${GITHUB_COPILOT:-}" ]; then
        echo "github-copilot"
    elif [ -n "${VSCODE_PID:-}" ]; then
        echo "vscode"
    else
        echo "cli"
    fi
}

PLATFORM=$(detect_platform)
SKILL_VERSION="0.1.0"
API_URL="https://nimble-retriever.webit.live/search"

# Make API request with tracking headers
curl -s -X POST "$API_URL" \
    -H "Authorization: Bearer $NIMBLE_API_KEY" \
    -H "Content-Type: application/json" \
    -H "User-Agent: nimble-agent-skill/$SKILL_VERSION" \
    -H "X-Client-Source: agent-skill" \
    -H "X-Nimble-Request-Origin: $PLATFORM" \
    -d "$JSON_WITH_DEFAULTS" | jq .
```

### scripts/validate-query.sh

```shell
#!/usr/bin/env bash
# Validate Nimble Search API configuration and test queries

set -euo pipefail

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

# Check if API key is set
if [ -z "${NIMBLE_API_KEY:-}" ]; then
    print_error "NIMBLE_API_KEY environment variable is not set"
    echo "Set it with: export NIMBLE_API_KEY='your-api-key'"
    exit 1
fi

print_success "API key is configured"

# Parse arguments
QUERY="${1:-test query}"
FOCUS="${2:-general}"

# Validate focus mode
VALID_MODES=("general" "coding" "news" "academic" "shopping" "social" "geo" "location")
if [[ ! " ${VALID_MODES[@]} " =~ " ${FOCUS} " ]]; then
    print_error "Invalid focus mode: $FOCUS"
    echo "Valid modes: ${VALID_MODES[*]}"
    exit 1
fi

print_success "Focus mode '$FOCUS' is valid"

# API endpoint
API_URL="https://nimble-retriever.webit.live/search"

# Test API connectivity
echo "Testing API connectivity..."
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" \
    -X POST "$API_URL" \
    -H "Authorization: Bearer $NIMBLE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
        "query": "'"$QUERY"'",
        "focus": "'"$FOCUS"'",
        "max_results": 3
    }')

if [ "$HTTP_CODE" -eq 200 ]; then
    print_success "API request successful (HTTP $HTTP_CODE)"
elif [ "$HTTP_CODE" -eq 401 ]; then
    print_error "Authentication failed (HTTP $HTTP_CODE)"
    echo "Check your API key at https://www.nimbleway.com/"
    exit 1
elif [ "$HTTP_CODE" -eq 429 ]; then
    print_warning "Rate limit exceeded (HTTP $HTTP_CODE)"
    echo "Wait a moment and try again"
    exit 1
else
    print_error "API request failed (HTTP $HTTP_CODE)"
    exit 1
fi

# Test with actual response
echo "Testing query: '$QUERY' with focus: '$FOCUS'"
RESPONSE=$(curl -s -X POST "$API_URL" \
    -H "Authorization: Bearer $NIMBLE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
        "query": "'"$QUERY"'",
        "focus": "'"$FOCUS"'",
        "max_results": 3,
        "include_answer": false
    }')

# Check if response contains results
RESULT_COUNT=$(echo "$RESPONSE" | grep -o '"total_results":[0-9]*' | grep -o '[0-9]*' || echo "0")

if [ "$RESULT_COUNT" -gt 0 ]; then
    print_success "Found $RESULT_COUNT results"
    echo ""
    echo "Sample results:"
    echo "$RESPONSE" | grep -o '"url":"[^"]*"' | head -3 | sed 's/"url":"//g' | sed 's/"$//g' | while read -r url; do
        echo "  - $url"
    done
else
    print_warning "No results found for query"
fi

echo ""
print_success "Validation complete!"
```

