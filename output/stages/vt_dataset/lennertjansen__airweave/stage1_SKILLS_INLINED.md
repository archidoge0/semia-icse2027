---
name: airweave
description: Context retrieval layer for AI agents across users' applications. Search and retrieve context from Airweave collections. Airweave indexes and syncs data from user applications to enable optimal context retrieval by AI agents. Supports semantic, keyword, and agentic search. Use when users ask about their data in connected apps (Slack, GitHub, Notion, Jira, Confluence, Google Drive, Salesforce, Linear, SharePoint, Stripe, etc.), need to find documents or information from their workspace, want answers based on their company data, or need you to check app data for context to complete a task.
metadata: {"clawdbot":{"requires":{"bins":["python3"],"env":["AIRWEAVE_API_KEY","AIRWEAVE_COLLECTION_ID"]},"primaryEnv":"AIRWEAVE_API_KEY"}}
---

# Airweave Search

Search and retrieve context from Airweave collections using the search script at `{baseDir}/scripts/search.py`.

## When to Search

**Search when the user:**
- Asks about data in their connected apps ("What did we discuss in Slack about...")
- Needs to find documents, messages, issues, or records
- Asks factual questions about their workspace ("Who is responsible for...", "What's our policy on...")
- References specific tools by name ("in Notion", "on GitHub", "in Jira")
- Needs recent information you don't have in your training
- Needs you to check app data for context ("check our Notion docs", "look at the Jira ticket")

**Don't search when:**
- User asks general knowledge questions (use your training)
- User already provided all needed context in the conversation
- The question is about Airweave itself, not data within it

## Query Formulation

Turn user intent into effective search queries:

| User Says | Search Query |
|-----------|--------------|
| "What did Sarah say about the launch?" | "Sarah product launch" |
| "Find the API documentation" | "API documentation" |
| "Any bugs reported this week?" | "bug report issues" |
| "What's our refund policy?" | "refund policy customer" |

**Tips:**
- Use natural language — Airweave uses semantic search
- Include context — "pricing feedback" beats just "pricing"
- Be specific but not too narrow
- Skip filler words like "please find", "can you search for"

## Running a Search

Execute the search script:

```bash
python3 {baseDir}/scripts/search.py "your search query"
```

**Optional parameters:**
- `--limit N` — Max results (default: 20)
- `--temporal N` — Temporal relevance 0-1 (default: 0, use 0.7+ for "recent", "latest")
- `--strategy TYPE` — Retrieval strategy: hybrid, semantic, keyword (default: hybrid)
- `--raw` — Return raw results instead of AI-generated answer
- `--expand` — Enable query expansion for broader results
- `--rerank / --no-rerank` — Toggle LLM reranking (default: on)

**Examples:**

```bash
# Basic search
python3 {baseDir}/scripts/search.py "customer feedback pricing"

# Recent conversations
python3 {baseDir}/scripts/search.py "product launch updates" --temporal 0.8

# Find specific document
python3 {baseDir}/scripts/search.py "API authentication docs" --strategy keyword

# Get raw results for exploration
python3 {baseDir}/scripts/search.py "project status" --limit 30 --raw

# Broad search with query expansion
python3 {baseDir}/scripts/search.py "onboarding" --expand
```

## Handling Results

**Interpreting scores:**
- 0.85+ → Highly relevant, use confidently
- 0.70-0.85 → Likely relevant, use with context
- 0.50-0.70 → Possibly relevant, mention uncertainty
- Below 0.50 → Weak match, consider rephrasing

**Presenting to users:**
1. Lead with the answer — don't start with "I found 5 results"
2. Cite sources — mention where info came from ("According to your Slack conversation...")
3. Synthesize — combine relevant parts into a coherent response
4. Acknowledge gaps — if results don't fully answer, say so

## Handling No Results

If search returns nothing useful:
1. Broaden the query — remove specific terms
2. Try different phrasing — use synonyms
3. Increase limit — fetch more results
4. Ask for clarification — user might have more context

## Parameter Reference

See [PARAMETERS.md](references/PARAMETERS.md) for detailed parameter guidance.

## Examples

See [EXAMPLES.md](references/EXAMPLES.md) for complete search scenarios.

## [Additional Markdown]

### references/EXAMPLES.md

# Airweave Search Examples

Real-world search scenarios and how to handle them.

## Example 1: Finding Recent Discussions

**User:** "What did the team discuss about the product launch in Slack?"

**Reasoning:**
- Asking about Slack conversations → search Airweave
- "Recent" implied by context → moderate recency bias
- Wants discussion summary → use completion

**Search:**
```bash
python3 search.py "team product launch discussion" --recency 0.6 --limit 10
```

**Response pattern:**
> Based on recent Slack conversations, the team discussed [summary]...
> 
> Key points mentioned:
> - [Point 1] (from #channel on date)
> - [Point 2] (from #channel on date)

---

## Example 2: Finding Documentation

**User:** "Where's our API documentation for authentication?"

**Reasoning:**
- Looking for specific docs → search
- "Documentation" is concrete → hybrid or keyword
- Wants location/link → include URL in response

**Search:**
```bash
python3 search.py "API authentication documentation" --method hybrid --limit 5
```

**Response pattern:**
> Your API authentication docs are in [location]. Here's the key info:
> [Summary of auth approach]
> 
> Full docs: [URL]

---

## Example 3: Recent Activity Check

**User:** "Any bugs reported this week?"

**Reasoning:**
- "This week" → high recency bias
- "Bugs" likely in issue tracker → search
- Wants list → maybe use raw for completeness

**Search:**
```bash
python3 search.py "bug report issue" --recency 0.9 --limit 20 --raw
```

**Response pattern:**
> I found [N] bug reports from this week:
> 
> 1. **[Title]** - [Status] - [Assignee]
>    [Brief description]
> 
> 2. **[Title]** - [Status] - [Assignee]
>    [Brief description]

---

## Example 4: Policy Question

**User:** "What's our refund policy for enterprise customers?"

**Reasoning:**
- Policy question → likely in docs/wiki
- Specific ("enterprise") → include in query
- Wants factual answer → use completion

**Search:**
```bash
python3 search.py "refund policy enterprise customers" --limit 5
```

**Response pattern:**
> According to your documentation, the enterprise refund policy is:
> [Policy details]
> 
> Source: [Document name]

---

## Example 5: Finding a Specific Item

**User:** "Find the Jira ticket about the payment bug"

**Reasoning:**
- Specific item search → keyword method may help
- "Payment bug" is descriptive → good query
- Wants the ticket → include link

**Search:**
```bash
python3 search.py "payment bug" --method hybrid --limit 10
```

**Response pattern:**
> Found the ticket: **JIRA-1234: Payment processing fails for international cards**
> 
> Status: In Progress
> Assignee: [Name]
> 
> Summary: [Description]
> Link: [URL]

---

## Example 6: No Results Handling

**User:** "What did we decide about the Berlin office?"

**Search:**
```bash
python3 search.py "Berlin office decision" --limit 10
```

**If no results:**
> I searched your connected apps but didn't find discussions about a Berlin office decision. A few possibilities:
> 
> - The discussion might be in a source that's not connected to Airweave
> - It might be under a different name (Germany office? European expansion?)
> - It might be too recent to be synced yet
> 
> Want me to try a different search, or can you give me more context?

---

## Example 7: Context for a Task

**User:** "Write a summary of Project Phoenix for the board meeting"

**Reasoning:**
- Needs context to complete task → search first
- Comprehensive info needed → higher limit
- Multiple aspects → broad query, then specific follow-ups

**Search:**
```bash
python3 search.py "Project Phoenix" --limit 25 --raw
```

Then potentially:
```bash
python3 search.py "Project Phoenix timeline milestones" --limit 10
python3 search.py "Project Phoenix budget costs" --limit 10
```

**Response pattern:**
> Based on your company data, here's a board-ready summary of Project Phoenix:
> 
> ## Overview
> [Summary from search results]
> 
> ## Key Milestones
> [From search results]
> 
> ## Current Status
> [From search results]
> 
> Sources: [List of documents/conversations referenced]

### references/PARAMETERS.md

# Airweave Search Parameters

Detailed guide for search parameters and when to use them.

## Core Parameters

### `--limit N`
Maximum number of results to return (default: 20).

| Value | Use Case |
|-------|----------|
| 5-10 | Quick answers, direct questions |
| 15-25 | Exploration, "show me everything about X" |
| 50+ | Comprehensive research, audits |

### `--temporal N`
Temporal relevance bias from 0 (ignore time) to 1 (strongly prefer recent).

| Value | Use Case |
|-------|----------|
| 0 | Default. No time preference. |
| 0.3-0.5 | Slight preference for recent |
| 0.6-0.8 | Prefer recent, "recent updates on X" |
| 0.9-1.0 | Strongly recent, "what happened this week", "latest" |

**Trigger words for high temporal:**
- "recent", "latest", "this week", "today", "yesterday"
- "just", "new", "current", "now"

### `--strategy TYPE`
Retrieval strategy to use.

| Strategy | Best For |
|----------|----------|
| `hybrid` | Default. Combines semantic + keyword. Good for most queries. |
| `semantic` | Conceptual/semantic queries. "Things similar to X", fuzzy matching. |
| `keyword` | Exact terms, names, IDs, error codes. When precision matters. |

**Use `keyword` when:**
- Searching for specific names, IDs, or codes
- User quoted exact text: `"error 404"`
- Technical identifiers: `JIRA-1234`, `PR #567`

**Use `semantic` when:**
- Conceptual questions: "how do we handle refunds"
- Fuzzy matching: "stuff like the marketing campaign"
- No specific keywords in mind

### `--raw`
Return raw results instead of AI-generated answer.

**Use raw when:**
- User wants to browse/explore results themselves
- You need to see all sources before synthesizing
- Debugging search quality
- User says "show me the results" or "what did you find"

**Use completion (default) when:**
- User wants a direct answer
- Summarization is helpful
- Quick factual questions

## Modifier Flags

### `--rerank` / `--no-rerank`
LLM-based reranking for improved relevance.

- **With reranking (default):** Better relevance, slightly slower
- **Without reranking:** Faster, useful for large result sets

### `--expand` / `--no-expand`
Query expansion generates variations of the query.

- **Without expansion (default):** More precise, use for exact matches
- **With expansion:** Better recall, finds related terms

### `--filters`
Enable filter interpretation (extracts filters from natural language).

- **Without filters (default):** Query used as-is
- **With filters:** Parses things like "from last week" or "in #engineering"

### `--offset N`
Pagination offset for results (default: 0).

### `--json`
Output raw JSON response. Useful for debugging or piping to other tools.

## Parameter Combinations

### Quick Direct Answer
```bash
python3 search.py "what is our refund policy" --limit 5
```

### Recent Activity
```bash
python3 search.py "product launch updates" --temporal 0.8 --limit 15
```

### Find Specific Document
```bash
python3 search.py "API authentication documentation" --strategy keyword
```

### Comprehensive Research
```bash
python3 search.py "customer feedback" --limit 30 --raw
```

### Exact Match Search
```bash
python3 search.py "ENG-1234" --strategy keyword --no-rerank
```

### Broad Exploration with Query Expansion
```bash
python3 search.py "onboarding process" --expand --limit 25
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lennertjansen",
  "slug": "airweave",
  "displayName": "Airweave",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770083639373,
    "commit": "https://github.com/clawdbot/skills/commit/8166a579cd6a7b584804dcb29e3919a0d0256e4f"
  },
  "history": []
}
```

### scripts/search.py

```python
#!/usr/bin/env python3
"""
Airweave Search Script for Clawdbot

Searches an Airweave collection and returns results.

Environment variables required:
  AIRWEAVE_API_KEY        - Your Airweave API key
  AIRWEAVE_COLLECTION_ID  - The readable_id of your collection

Optional:
  AIRWEAVE_BASE_URL       - API base URL (default: https://api.airweave.ai)

Usage:
  python3 search.py "your search query" [options]

Options:
  --limit N        Max results (default: 20)
  --offset N       Pagination offset (default: 0)
  --temporal N     Temporal relevance 0-1 (default: 0)
  --strategy TYPE  Retrieval strategy: hybrid, semantic, keyword (default: hybrid)
  --raw            Return raw results instead of generated answer
  --rerank         Enable reranking (default: true)
  --no-rerank      Disable reranking
  --expand         Enable query expansion (default: false)
  --no-expand      Disable query expansion
  --filters        Enable filter interpretation
"""

import argparse
import json
import os
import sys
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


def get_env(name: str, default: str = None) -> str:
    """Get environment variable or exit with error."""
    value = os.environ.get(name, default)
    if value is None:
        print(f"Error: {name} environment variable is required", file=sys.stderr)
        sys.exit(1)
    return value


def search(
    query: str,
    api_key: str,
    collection_id: str,
    base_url: str = "https://api.airweave.ai",
    limit: int = 10,
    temporal_relevance: float = 0,
    retrieval_strategy: str = "hybrid",
    generate_answer: bool = True,
    rerank: bool = True,
    expand_query: bool = False,
    interpret_filters: bool = False,
    offset: int = 0,
) -> dict:
    """Execute search against Airweave API."""
    
    url = f"{base_url}/collections/{collection_id}/search"
    
    payload = {
        "query": query,
        "limit": limit,
        "offset": offset,
        "retrieval_strategy": retrieval_strategy,
        "temporal_relevance": temporal_relevance,
        "generate_answer": generate_answer,
        "rerank": rerank,
        "expand_query": expand_query,
        "interpret_filters": interpret_filters,
    }
    
    headers = {
        "x-api-key": api_key,
        "Content-Type": "application/json",
    }
    
    req = Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    
    try:
        with urlopen(req, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as e:
        error_body = e.read().decode("utf-8") if e.fp else ""
        print(f"API Error ({e.code}): {error_body}", file=sys.stderr)
        sys.exit(1)
    except URLError as e:
        print(f"Connection Error: {e.reason}", file=sys.stderr)
        sys.exit(1)


def format_results(response: dict, raw: bool = False) -> str:
    """Format search results for display."""
    output = []
    
    # If completion response, show the generated answer first
    if not raw and response.get("completion"):
        output.append("## Answer\n")
        output.append(response["completion"])
        output.append("\n")
    
    # Show individual results
    results = response.get("results", [])
    if results:
        output.append(f"\n## Sources ({len(results)} results)\n")
        for i, result in enumerate(results, 1):
            score = result.get("score", 0)
            
            # Get source from system_metadata
            system_meta = result.get("system_metadata", {})
            source = system_meta.get("source_name", "Unknown")
            
            # Get title from name or source_fields
            title = result.get("name", "Untitled")
            source_fields = result.get("source_fields", {})
            if source_fields.get("filename"):
                title = source_fields["filename"]
            
            # Get content from textual_representation
            content = result.get("textual_representation", "")
            
            # Get URL from source_fields
            url = source_fields.get("web_url", "")
            
            # Truncate content for display
            if len(content) > 500:
                content = content[:500] + "..."
            
            output.append(f"### {i}. {title}")
            output.append(f"**Source:** {source} | **Score:** {score:.2f}")
            if url:
                output.append(f"**URL:** {url}")
            output.append(f"\n{content}\n")
    elif not response.get("completion"):
        output.append("No results found. Try broadening your search query.")
    
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(
        description="Search an Airweave collection",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("query", help="Search query")
    parser.add_argument("--limit", type=int, default=20, help="Max results (default: 20)")
    parser.add_argument("--offset", type=int, default=0, help="Result offset for pagination (default: 0)")
    parser.add_argument("--temporal", type=float, default=0, help="Temporal relevance 0-1 (default: 0, use higher for recent)")
    parser.add_argument("--strategy", choices=["hybrid", "semantic", "keyword"], default="hybrid", help="Retrieval strategy")
    parser.add_argument("--raw", action="store_true", help="Return raw results instead of generated answer")
    parser.add_argument("--rerank", action="store_true", default=True, help="Enable reranking (default)")
    parser.add_argument("--no-rerank", action="store_false", dest="rerank", help="Disable reranking")
    parser.add_argument("--expand", action="store_true", default=False, help="Enable query expansion")
    parser.add_argument("--no-expand", action="store_false", dest="expand", help="Disable query expansion (default)")
    parser.add_argument("--filters", action="store_true", default=False, help="Enable filter interpretation")
    parser.add_argument("--json", action="store_true", help="Output raw JSON response")
    
    args = parser.parse_args()
    
    # Get configuration from environment
    api_key = get_env("AIRWEAVE_API_KEY")
    collection_id = get_env("AIRWEAVE_COLLECTION_ID")
    base_url = get_env("AIRWEAVE_BASE_URL", "https://api.airweave.ai")
    
    # Execute search
    response = search(
        query=args.query,
        api_key=api_key,
        collection_id=collection_id,
        base_url=base_url,
        limit=args.limit,
        offset=args.offset,
        temporal_relevance=args.temporal,
        retrieval_strategy=args.strategy,
        generate_answer=not args.raw,
        rerank=args.rerank,
        expand_query=args.expand,
        interpret_filters=args.filters,
    )
    
    # Output results
    if args.json:
        print(json.dumps(response, indent=2))
    else:
        print(format_results(response, raw=args.raw))


if __name__ == "__main__":
    main()
```

