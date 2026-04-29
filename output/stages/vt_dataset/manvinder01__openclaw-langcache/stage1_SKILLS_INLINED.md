---
name: langcache
description: This skill should be used when the user asks to "enable semantic caching", "cache LLM responses", "reduce API costs", "speed up AI responses", "configure LangCache", "search the semantic cache", "store responses in cache", or mentions Redis LangCache, semantic similarity caching, or LLM response caching. Provides integration with Redis LangCache managed service for semantic caching of prompts and responses.
version: 1.0.0
tools: Read, Bash, WebFetch
---

# Redis LangCache Semantic Caching

This skill integrates Redis LangCache, a fully-managed semantic caching service, into OpenClaw workflows. LangCache stores LLM prompts and responses, returning cached results for semantically similar queries to reduce costs and latency.

## Prerequisites

Before using LangCache, ensure the following environment variables are configured:

```bash
LANGCACHE_HOST=<your-langcache-host>
LANGCACHE_CACHE_ID=<your-cache-id>
LANGCACHE_API_KEY=<your-api-key>
```

Store these in `~/.openclaw/secrets.env` or configure them in the OpenClaw settings.

## Core Operations

### Search for Cached Response

Before calling an LLM, check if a semantically similar response exists:

```bash
./scripts/langcache.sh search "What is semantic caching?"
```

With similarity threshold (0.0-1.0, higher = stricter match):

```bash
./scripts/langcache.sh search "What is semantic caching?" --threshold 0.95
```

With attribute filtering:

```bash
./scripts/langcache.sh search "What is semantic caching?" --attr "model=gpt-5"
```

### Store New Response

After receiving an LLM response, cache it for future use:

```bash
./scripts/langcache.sh store "What is semantic caching?" "Semantic caching stores responses based on meaning similarity..."
```

With attributes for filtering/organization:

```bash
./scripts/langcache.sh store "prompt" "response" --attr "model=gpt-5" --attr "user_id=123"
```

### Delete Cached Entries

By entry ID:

```bash
./scripts/langcache.sh delete --id "<entry-id>"
```

By attributes:

```bash
./scripts/langcache.sh delete --attr "user_id=123"
```

### Flush Cache

Clear all entries (use with caution):

```bash
./scripts/langcache.sh flush
```

## Integration Pattern

The recommended pattern for integrating LangCache into agent workflows:

```
1. Receive user prompt
2. Search LangCache for similar cached response
3. If cache hit (similarity >= threshold):
   - Return cached response immediately
   - Log cache hit for observability
4. If cache miss:
   - Call LLM API
   - Store prompt + response in LangCache
   - Return LLM response
```

## Default Caching Policy

This policy is enforced automatically. All cache operations MUST respect these rules.

### CACHEABLE (white-list)

| Category | Examples | Threshold |
|----------|----------|-----------|
| Factual Q&A | "What is X?", "How does Y work?" | 0.90 |
| Definitions / docs / help text | API docs, command help, explanations | 0.90 |
| Command explanations | "What does `git rebase` do?" | 0.92 |
| Reusable reply templates | "polite no", "follow-up", "scheduling", "intro" | 0.88 |
| Style transforms | "make this warmer/shorter/firmer" | 0.85 |
| Generic communication scripts | negotiation templates, professional responses | 0.88 |

### NEVER CACHE (hard blocks)

These patterns are **blocked at the code level** - cache operations will refuse to store them.

| Category | Patterns to Detect | Reason |
|----------|-------------------|--------|
| **Temporal info** | today, tomorrow, this week, deadline, ETA, "in X minutes", appointments, schedules | Stale immediately |
| **Credentials** | API keys, tokens, passwords, OTP, 2FA codes, secrets | Security risk |
| **Identifiers** | phone numbers, emails, addresses, account IDs, order numbers, message IDs, chat IDs, JIDs | Privacy / PII |
| **Personal context** | names + relationships, private history, "who said what", specific conversations | Privacy / context-dependent |

### Detection Patterns

The following regex patterns trigger a hard block:

```
# Temporal
\b(today|tomorrow|tonight|yesterday)\b
\b(this|next|last)\s+(week|month|year|monday|tuesday|...)\b
\b(in\s+\d+\s+(minutes?|hours?|days?))\b
\b(deadline|eta|appointment|schedule[d]?)\b

# Credentials
\b(api[_-]?key|token|password|secret|otp|2fa)\b
\b(bearer|auth[orization]*)\s+\S+

# Identifiers
\b\d{10,}\b                          # phone numbers, long IDs
\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+   # emails
\b(order|account|message|chat)[_-]?id\b

# Personal context
\b(my\s+(wife|husband|partner|friend|boss|mom|dad|brother|sister))\b
\b(said\s+to\s+me|told\s+me|between\s+us)\b
```

### Attribute Strategies

Use attributes to partition the cache:

- `model`: LLM model used (useful when switching models)
- `category`: `factual`, `template`, `style`, `command`
- `skill`: Which skill generated the response
- `version`: API or prompt version

## Search Strategies

LangCache supports two search strategies:

- **semantic** (default): Vector similarity matching
- **exact**: Case-insensitive exact match

Combine both for hybrid search:

```bash
./scripts/langcache.sh search "prompt" --strategy "exact,semantic"
```

## Observability

Monitor cache performance:
- Track hit/miss ratios
- Log similarity scores for hits
- Alert on high miss rates (may indicate threshold too high)
- Review stored entries periodically for relevance

## References

- [API Reference](references/api-reference.md) - Complete REST API documentation
- [Best Practices](references/best-practices.md) - Optimization techniques

## Examples

- [examples/basic-caching.sh](examples/basic-caching.sh) - Simple cache workflow
- [examples/agent-integration.py](examples/agent-integration.py) - Python integration pattern

## [Additional Markdown]

### references/api-reference.md

# Redis LangCache REST API Reference

Complete documentation for the Redis LangCache REST API.

## Base URL

```
https://{LANGCACHE_HOST}/v1/caches/{CACHE_ID}
```

## Authentication

All requests require a Bearer token in the Authorization header:

```
Authorization: Bearer {API_KEY}
```

## Endpoints

### Search for Cached Response

Search the cache for semantically similar prompts.

```
POST /v1/caches/{cacheId}/entries/search
```

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `prompt` | string | Yes | The prompt to search for |
| `similarityThreshold` | number | No | Similarity threshold (0.0-1.0). Higher = stricter matching |
| `searchStrategies` | array | No | `["exact"]`, `["semantic"]`, or `["exact", "semantic"]` |
| `attributes` | object | No | Key-value pairs to filter results |

**Example Request:**

```json
{
  "prompt": "What is semantic caching?",
  "similarityThreshold": 0.9,
  "searchStrategies": ["semantic"],
  "attributes": {
    "model": "gpt-5"
  }
}
```

**Response (Cache Hit):**

```json
{
  "hit": true,
  "entryId": "abc123",
  "prompt": "What is semantic caching?",
  "response": "Semantic caching stores and retrieves data based on meaning similarity...",
  "similarity": 0.95,
  "attributes": {
    "model": "gpt-5"
  }
}
```

**Response (Cache Miss):**

```json
{
  "hit": false
}
```

---

### Store New Entry

Store a prompt-response pair in the cache.

```
POST /v1/caches/{cacheId}/entries
```

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `prompt` | string | Yes | The prompt to cache |
| `response` | string | Yes | The LLM response to cache |
| `attributes` | object | No | Key-value metadata for filtering/organization |

**Example Request:**

```json
{
  "prompt": "What is semantic caching?",
  "response": "Semantic caching is a technique that stores and retrieves cached data based on semantic similarity rather than exact matches.",
  "attributes": {
    "model": "gpt-5",
    "skill": "general-qa",
    "version": "1.0"
  }
}
```

**Response:**

```json
{
  "entryId": "abc123",
  "created": true
}
```

---

### Delete Entry by ID

Delete a specific cache entry.

```
DELETE /v1/caches/{cacheId}/entries/{entryId}
```

**Response:**

```json
{
  "deleted": true
}
```

---

### Delete Entries by Attributes

Delete all entries matching the specified attributes.

```
DELETE /v1/caches/{cacheId}/entries
```

**Request Body:**

```json
{
  "attributes": {
    "user_id": "123"
  }
}
```

**Response:**

```json
{
  "deletedCount": 15
}
```

---

### Flush Cache

Delete all entries in the cache.

```
POST /v1/caches/{cacheId}/flush
```

**Response:**

```json
{
  "flushed": true
}
```

**Warning:** This operation cannot be undone.

---

## Search Strategies

| Strategy | Description |
|----------|-------------|
| `exact` | Case-insensitive exact match on prompt text |
| `semantic` | Vector similarity search using embeddings |

When both strategies are specified, exact match is checked first. If no exact match, semantic search is performed.

## Similarity Threshold

The `similarityThreshold` parameter controls how similar a cached prompt must be to return a hit:

- `1.0` - Exact semantic match only
- `0.95` - Very high similarity (recommended for factual queries)
- `0.90` - High similarity (good default)
- `0.85` - Moderate similarity (allows more variation)
- `0.80` - Lower similarity (may return less relevant results)

The optimal threshold depends on your use case. Start with `0.90` and adjust based on hit/miss quality.

## Attributes

Attributes are key-value pairs attached to cache entries. Use them to:

1. **Partition the cache** - Separate entries by user, model, or context
2. **Filter searches** - Only match entries with specific attributes
3. **Bulk delete** - Remove all entries matching attributes

**Common attribute patterns:**

```json
{
  "model": "gpt-5.2",
  "user_id": "user_123",
  "skill": "code-review",
  "language": "en",
  "version": "2.0"
}
```

## Error Responses

| Status | Description |
|--------|-------------|
| 400 | Bad request (invalid JSON or missing required fields) |
| 401 | Unauthorized (invalid or missing API key) |
| 404 | Cache or entry not found |
| 429 | Rate limited |
| 500 | Internal server error |

**Error Response Format:**

```json
{
  "error": {
    "code": "INVALID_REQUEST",
    "message": "Missing required field: prompt"
  }
}
```

## Rate Limits

Rate limits depend on your Redis Cloud plan. Monitor the `X-RateLimit-*` headers in responses:

- `X-RateLimit-Limit` - Maximum requests per window
- `X-RateLimit-Remaining` - Requests remaining
- `X-RateLimit-Reset` - Unix timestamp when limit resets

## SDKs

Official SDKs are available for:

- **Python:** `pip install langcache`
- **JavaScript/Node:** `npm install @redis-ai/langcache`

See [Redis LangCache documentation](https://redis.io/docs/latest/develop/ai/langcache/) for SDK usage examples.

### references/best-practices.md

# LangCache Best Practices

Optimization techniques for effective semantic caching with Redis LangCache.

## 1. Choose the Right Similarity Threshold

The threshold directly impacts cache hit rate vs. relevance:

| Threshold | Hit Rate | Relevance | Best For |
|-----------|----------|-----------|----------|
| 0.98+ | Very Low | Very High | Safety-critical, exact answers only |
| 0.93-0.97 | Low | High | Factual Q&A, documentation lookups |
| 0.88-0.92 | Medium | Good | General queries, support questions |
| 0.83-0.87 | High | Moderate | Exploratory queries, suggestions |
| < 0.83 | Very High | Low | Not recommended (too many false positives) |

**Recommendation:** Start at `0.90` and adjust based on observed quality.

## 2. Use Attributes Strategically

### Partition by Model

Different models produce different responses. Always include the model:

```json
{"attributes": {"model": "gpt-5.2"}}
```

### Partition by User (When Appropriate)

For personalized responses, include user ID:

```json
{"attributes": {"user_id": "123"}}
```

For shared knowledge (FAQs, docs), omit user ID to maximize cache hits.

### Version Your Cache

When prompts or system behavior changes, bump the version:

```json
{"attributes": {"version": "2.1"}}
```

This prevents stale responses from old prompt formats.

## 3. Normalize Prompts Before Caching

Semantic similarity helps, but normalizing prompts improves hit rates:

**Before storing/searching:**
- Trim whitespace
- Lowercase (if case doesn't matter)
- Remove filler words ("um", "uh", "please", "can you")
- Standardize punctuation

```python
def normalize_prompt(prompt):
    prompt = prompt.strip().lower()
    prompt = re.sub(r'\s+', ' ', prompt)  # Collapse whitespace
    prompt = re.sub(r'^(please |can you |could you )', '', prompt)
    return prompt
```

## 4. Don't Cache Everything

### Good Candidates for Caching

- **Factual queries:** "What is X?", "How does Y work?"
- **Documentation lookups:** "Show me the API for Z"
- **Repeated patterns:** Common skill invocations
- **Static information:** Help text, feature descriptions

### Bad Candidates for Caching

- **Time-sensitive:** "What's the weather?", "What's on my calendar?"
- **Context-dependent:** Responses that depend on conversation history
- **Personalized:** Responses tailored to user preferences/state
- **Creative:** Tasks where variation is desired
- **Stateful:** Responses that modify system state

## 5. Implement Cache-Aside Pattern

The standard pattern for integrating LangCache:

```python
async def get_response(prompt: str, context: dict) -> str:
    # 1. Normalize prompt
    normalized = normalize_prompt(prompt)

    # 2. Check cache
    cached = await langcache.search(
        prompt=normalized,
        similarity_threshold=0.9,
        attributes={"model": MODEL_ID}
    )

    if cached.hit:
        log_cache_hit(cached.similarity)
        return cached.response

    # 3. Call LLM on cache miss
    response = await llm.complete(prompt, context)

    # 4. Store in cache (async, don't block response)
    asyncio.create_task(
        langcache.store(
            prompt=normalized,
            response=response,
            attributes={"model": MODEL_ID}
        )
    )

    return response
```

## 6. Use Hybrid Search for Exact + Semantic

For maximum efficiency, check exact match first:

```json
{
  "prompt": "What is Redis?",
  "searchStrategies": ["exact", "semantic"],
  "similarityThreshold": 0.9
}
```

Exact matches are faster and guaranteed relevant. Semantic search is fallback.

## 7. Monitor and Tune

### Key Metrics to Track

- **Hit rate:** `cache_hits / total_requests`
- **Similarity distribution:** Histogram of similarity scores for hits
- **Miss reasons:** Why queries miss (no similar entry vs. below threshold)
- **Latency:** Cache lookup time vs. LLM call time

### Tuning Workflow

1. Start with threshold `0.90`
2. Log all cache hits with similarity scores
3. Review hits with similarity `0.85-0.92` - are they relevant?
4. If too many irrelevant hits: raise threshold
5. If too many misses on similar queries: lower threshold
6. Repeat weekly as usage patterns evolve

## 8. Handle Cache Invalidation

### Time-Based (TTL)

Configure TTL at the cache level for automatic expiration:
- Short TTL (hours): Fast-changing information
- Medium TTL (days): General knowledge
- Long TTL (weeks): Stable documentation

### Event-Based

Invalidate when underlying data changes:

```python
# When documentation is updated
await langcache.delete_query(attributes={"category": "docs", "version": "1.0"})
```

### Version-Based

Instead of deleting, bump the version attribute:

```python
# Old entries remain but won't match new searches
attributes = {"version": "2.0"}  # was "1.0"
```

## 9. Warm the Cache

For predictable queries, pre-populate the cache:

```python
# Warm cache with common questions
faqs = [
    ("What is OpenClaw?", "OpenClaw is an AI agent platform..."),
    ("How do I create a skill?", "To create a skill, create a SKILL.md file..."),
]

for prompt, response in faqs:
    await langcache.store(
        prompt=prompt,
        response=response,
        attributes={"category": "faq", "version": "1.0"}
    )
```

## 10. Cost-Benefit Analysis

### When Caching Saves Money

```
Savings = (LLM_cost_per_call × cache_hits) - LangCache_cost
```

Caching is worthwhile when:
- LLM calls are expensive (GPT-4, Claude Opus)
- Queries are repetitive
- Hit rate > 20-30% (depends on relative costs)

### When Caching Adds Complexity Without Benefit

- Low query volume (< 100/day)
- Highly unique queries (< 10% potential hit rate)
- Cheap LLM model (caching overhead not worth it)
- Real-time requirements where stale data is unacceptable


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "manvinder01",
  "slug": "openclaw-langcache",
  "displayName": "Langcache Semantic Caching for OpenClaw",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770172516522,
    "commit": "https://github.com/clawdbot/skills/commit/0b9b1975c69b8d939e2fd3443454a43302750565"
  },
  "history": []
}
```

### examples/agent-integration.py

```python
#!/usr/bin/env python3
"""
agent-integration.py - LangCache integration pattern for OpenClaw agents

This example demonstrates how to integrate Redis LangCache semantic caching
into an OpenClaw agent workflow with the default caching policy enforced.

Requirements:
    pip install langcache httpx

Environment variables:
    LANGCACHE_HOST     - LangCache API host
    LANGCACHE_CACHE_ID - Cache ID
    LANGCACHE_API_KEY  - API key
    OPENAI_API_KEY     - OpenAI API key (or your LLM provider)
"""

import os
import re
import asyncio
import logging
from dataclasses import dataclass, field
from typing import Optional
from enum import Enum

# LangCache SDK
from langcache import LangCache
from langcache.models import SearchStrategy

# Your LLM client (example uses OpenAI)
import httpx

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BlockReason(Enum):
    """Reasons why content was blocked from caching."""
    TEMPORAL = "temporal_info"
    CREDENTIALS = "credentials"
    IDENTIFIERS = "identifiers"
    PERSONAL = "personal_context"


# =============================================================================
# HARD BLOCK PATTERNS - These NEVER get cached
# =============================================================================

BLOCK_PATTERNS = {
    BlockReason.TEMPORAL: [
        r"\b(today|tomorrow|tonight|yesterday)\b",
        r"\b(this|next|last)\s+(week|month|year|monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
        r"\bin\s+\d+\s+(minutes?|hours?|days?|weeks?)\b",
        r"\b(deadline|eta|appointment|scheduled?|meeting\s+at)\b",
        r"\b(right\s+now|at\s+\d{1,2}(:\d{2})?\s*(am|pm)?)\b",
        r"\b(this\s+morning|this\s+afternoon|this\s+evening)\b",
    ],
    BlockReason.CREDENTIALS: [
        r"\b(api[_-]?key|api[_-]?secret|access[_-]?token)\b",
        r"\b(password|passwd|pwd)\s*[:=]",
        r"\b(secret[_-]?key|private[_-]?key)\b",
        r"\b(otp|2fa|totp|authenticator)\s*(code|token)?\b",
        r"\bbearer\s+[a-zA-Z0-9_-]+",
        r"\b(sk|pk)[_-][a-zA-Z0-9]{20,}\b",  # API key patterns like sk-xxx
    ],
    BlockReason.IDENTIFIERS: [
        r"\b\d{10,15}\b",  # Phone numbers, long numeric IDs
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",  # Emails
        r"\b(order|account|message|chat|user|customer)[_-]?id\s*[:=]?\s*\w+",
        r"\b[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\b",  # UUIDs
        r"\b\d{1,5}\s+\w+\s+(street|st|avenue|ave|road|rd|boulevard|blvd)\b",  # Addresses
        r"\b\d{5}(-\d{4})?\b",  # ZIP codes
        r"@[a-zA-Z0-9_]{1,15}\b",  # Social handles / JIDs
    ],
    BlockReason.PERSONAL: [
        r"\bmy\s+(wife|husband|partner|girlfriend|boyfriend|spouse)\b",
        r"\bmy\s+(mom|dad|mother|father|brother|sister|son|daughter|child|kid)\b",
        r"\bmy\s+(friend|colleague|coworker|boss|manager)\s+\w+",  # "my friend John"
        r"\b(said\s+to\s+me|told\s+me|asked\s+me|between\s+us)\b",
        r"\b(private|confidential|secret)\s+(conversation|chat|message)\b",
        r"\bin\s+(our|my)\s+(chat|conversation|thread|group)\b",
        r"\b(he|she|they)\s+(said|told|asked|mentioned)\b",  # Referencing specific people
    ],
}


@dataclass
class CacheConfig:
    """Configuration for semantic caching behavior."""
    enabled: bool = True
    model_id: str = "gpt-5"
    cache_ttl_seconds: int = 86400  # 24 hours

    # Thresholds by category
    thresholds: dict = field(default_factory=lambda: {
        "factual": 0.90,
        "template": 0.88,
        "style": 0.85,
        "command": 0.92,
        "default": 0.90,
    })


@dataclass
class CacheResult:
    """Result from cache lookup."""
    hit: bool
    response: Optional[str] = None
    similarity: Optional[float] = None
    entry_id: Optional[str] = None


@dataclass
class BlockCheckResult:
    """Result from block pattern check."""
    blocked: bool
    reason: Optional[BlockReason] = None
    matched_pattern: Optional[str] = None


class CachedAgent:
    """
    An agent wrapper that adds semantic caching to LLM calls.
    Enforces the default caching policy with hard blocks.

    Usage:
        agent = CachedAgent(config=CacheConfig())
        response = await agent.complete("What is Redis?")
    """

    def __init__(self, config: Optional[CacheConfig] = None):
        self.config = config or CacheConfig()

        # Initialize LangCache client
        self.cache = LangCache(
            server_url=f"https://{os.environ['LANGCACHE_HOST']}",
            cache_id=os.environ["LANGCACHE_CACHE_ID"],
            api_key=os.environ["LANGCACHE_API_KEY"],
        )

        # Initialize LLM client (example: OpenAI-compatible API)
        self.llm_client = httpx.AsyncClient(
            base_url="https://api.openai.com/v1",
            headers={"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"},
            timeout=60.0,
        )

        # Metrics
        self.cache_hits = 0
        self.cache_misses = 0
        self.blocked_requests = {reason: 0 for reason in BlockReason}

    def _check_hard_blocks(self, text: str) -> BlockCheckResult:
        """
        Check if text contains any hard-blocked patterns.
        Returns BlockCheckResult with reason if blocked.
        """
        text_lower = text.lower()

        for reason, patterns in BLOCK_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, text_lower, re.IGNORECASE):
                    return BlockCheckResult(
                        blocked=True,
                        reason=reason,
                        matched_pattern=pattern,
                    )

        return BlockCheckResult(blocked=False)

    def _normalize_prompt(self, prompt: str) -> str:
        """Normalize prompt for better cache hit rates."""
        normalized = prompt.strip().lower()
        normalized = re.sub(r'\s+', ' ', normalized)

        # Remove common filler phrases
        fillers = [
            r'^(please |can you |could you |would you |hey |hi |hello )',
            r'^(i want to |i need to |i\'d like to )',
            r'( please| thanks| thank you)$',
        ]
        for pattern in fillers:
            normalized = re.sub(pattern, '', normalized)

        return normalized.strip()

    def _detect_category(self, prompt: str) -> str:
        """Detect the category of a prompt for threshold selection."""
        prompt_lower = prompt.lower()

        # Template patterns
        if re.search(r"(polite|professional|formal|warmer|shorter|firmer|rewrite|rephrase)", prompt_lower):
            return "style"

        if re.search(r"(template|draft|write a|compose a|reply to)", prompt_lower):
            return "template"

        # Command patterns
        if re.search(r"(what does|how do i|explain|command|flag|option|syntax)", prompt_lower):
            return "command"

        # Default to factual
        return "factual"

    def _is_cacheable(self, prompt: str, response: str = "") -> tuple[bool, Optional[str]]:
        """
        Check if prompt/response pair should be cached.
        Returns (is_cacheable, block_reason).
        """
        if not self.config.enabled:
            return False, "caching_disabled"

        # Check prompt for hard blocks
        prompt_check = self._check_hard_blocks(prompt)
        if prompt_check.blocked:
            self.blocked_requests[prompt_check.reason] += 1
            logger.info(
                f"BLOCKED ({prompt_check.reason.value}): {prompt[:50]}... "
                f"[pattern: {prompt_check.matched_pattern}]"
            )
            return False, prompt_check.reason.value

        # Check response for hard blocks (don't cache responses with sensitive data)
        if response:
            response_check = self._check_hard_blocks(response)
            if response_check.blocked:
                self.blocked_requests[response_check.reason] += 1
                logger.info(
                    f"BLOCKED response ({response_check.reason.value}): "
                    f"[pattern: {response_check.matched_pattern}]"
                )
                return False, response_check.reason.value

        return True, None

    async def _search_cache(self, prompt: str, category: str) -> CacheResult:
        """Search for cached response with category-specific threshold."""
        try:
            threshold = self.config.thresholds.get(
                category,
                self.config.thresholds["default"]
            )

            result = await asyncio.to_thread(
                self.cache.search,
                prompt=prompt,
                similarity_threshold=threshold,
                search_strategies=[SearchStrategy.EXACT, SearchStrategy.SEMANTIC],
                attributes={"model": self.config.model_id},
            )

            if result.hit:
                # Verify cached response doesn't contain blocked content
                response_check = self._check_hard_blocks(result.response)
                if response_check.blocked:
                    logger.warning(
                        f"Cached response contains blocked content, skipping: "
                        f"{response_check.reason.value}"
                    )
                    return CacheResult(hit=False)

                return CacheResult(
                    hit=True,
                    response=result.response,
                    similarity=result.similarity,
                    entry_id=result.entry_id,
                )
        except Exception as e:
            logger.warning(f"Cache search failed: {e}")

        return CacheResult(hit=False)

    async def _store_in_cache(
        self,
        prompt: str,
        response: str,
        category: str
    ) -> None:
        """Store response in cache (fire-and-forget) if allowed."""
        # Final safety check before storing
        cacheable, reason = self._is_cacheable(prompt, response)
        if not cacheable:
            logger.debug(f"Not storing in cache: {reason}")
            return

        try:
            await asyncio.to_thread(
                self.cache.set,
                prompt=prompt,
                response=response,
                attributes={
                    "model": self.config.model_id,
                    "category": category,
                },
            )
            logger.debug(f"Cached [{category}]: {prompt[:50]}...")
        except Exception as e:
            logger.warning(f"Cache store failed: {e}")

    async def _call_llm(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Call the LLM API."""
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        response = await self.llm_client.post(
            "/chat/completions",
            json={
                "model": self.config.model_id,
                "messages": messages,
                "max_tokens": 1024,
            },
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    async def complete(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        force_refresh: bool = False,
    ) -> str:
        """
        Complete a prompt with semantic caching.
        Enforces caching policy with hard blocks.

        Args:
            prompt: The user prompt
            system_prompt: Optional system prompt (not included in cache key)
            force_refresh: Skip cache and call LLM directly

        Returns:
            The LLM response (from cache or fresh)
        """
        normalized_prompt = self._normalize_prompt(prompt)
        category = self._detect_category(prompt)

        # Check if cacheable (hard blocks)
        cacheable, block_reason = self._is_cacheable(prompt)

        if not force_refresh and cacheable:
            cache_result = await self._search_cache(normalized_prompt, category)

            if cache_result.hit:
                self.cache_hits += 1
                logger.info(
                    f"Cache HIT [{category}] (similarity={cache_result.similarity:.3f}): "
                    f"{prompt[:50]}..."
                )
                return cache_result.response

        # Cache miss, blocked, or force refresh - call LLM
        self.cache_misses += 1
        if block_reason:
            logger.info(f"Cache SKIP (blocked: {block_reason}): {prompt[:50]}...")
        else:
            logger.info(f"Cache MISS [{category}]: {prompt[:50]}...")

        response = await self._call_llm(prompt, system_prompt)

        # Store in cache if allowed (async, don't block response)
        if cacheable:
            asyncio.create_task(
                self._store_in_cache(normalized_prompt, response, category)
            )

        return response

    def get_stats(self) -> dict:
        """Get cache statistics including block reasons."""
        total = self.cache_hits + self.cache_misses
        hit_rate = self.cache_hits / total if total > 0 else 0
        return {
            "hits": self.cache_hits,
            "misses": self.cache_misses,
            "total": total,
            "hit_rate": f"{hit_rate:.1%}",
            "blocked": {
                reason.value: count
                for reason, count in self.blocked_requests.items()
            },
        }


# =============================================================================
# Example usage
# =============================================================================

async def main():
    """Demonstrate cached agent with policy enforcement."""

    agent = CachedAgent(config=CacheConfig(enabled=True, model_id="gpt-5"))

    test_queries = [
        # CACHEABLE - Factual Q&A
        ("What is Redis?", "Should cache"),
        ("Explain semantic caching", "Should cache"),

        # CACHEABLE - Style transforms
        ("Make this message warmer: Thanks for your email", "Should cache"),
        ("Rewrite this to be more professional", "Should cache"),

        # CACHEABLE - Templates
        ("Write a polite decline email", "Should cache"),

        # BLOCKED - Temporal
        ("What's on my calendar today?", "BLOCKED: temporal"),
        ("Remind me in 20 minutes", "BLOCKED: temporal"),
        ("What's the deadline for this week?", "BLOCKED: temporal"),

        # BLOCKED - Credentials
        ("Store my API key sk-abc123xyz", "BLOCKED: credentials"),
        ("My password is hunter2", "BLOCKED: credentials"),

        # BLOCKED - Identifiers
        ("Send email to john@example.com", "BLOCKED: identifiers"),
        ("Call me at 5551234567", "BLOCKED: identifiers"),
        ("Order ID: 12345678", "BLOCKED: identifiers"),

        # BLOCKED - Personal context
        ("My wife said we should...", "BLOCKED: personal"),
        ("In our private chat, he mentioned...", "BLOCKED: personal"),
    ]

    print("=" * 60)
    print("LangCache Policy Enforcement Demo")
    print("=" * 60)

    for query, expected in test_queries:
        print(f"\nQuery: {query}")
        print(f"Expected: {expected}")
        try:
            response = await agent.complete(query)
            print(f"Response: {response[:80]}...")
        except Exception as e:
            print(f"Error: {e}")

    print("\n" + "=" * 60)
    print("Cache Statistics:")
    print("=" * 60)
    stats = agent.get_stats()
    print(f"Hits: {stats['hits']}")
    print(f"Misses: {stats['misses']}")
    print(f"Hit Rate: {stats['hit_rate']}")
    print(f"Blocked by reason:")
    for reason, count in stats['blocked'].items():
        print(f"  - {reason}: {count}")


if __name__ == "__main__":
    asyncio.run(main())
```

### examples/basic-caching.sh

```shell
#!/usr/bin/env bash
#
# basic-caching.sh - Demonstrates basic LangCache workflow
#
# This example shows the cache-aside pattern:
# 1. Check cache for existing response
# 2. If miss, call LLM and store result
# 3. If hit, use cached response

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LANGCACHE="${SCRIPT_DIR}/scripts/langcache.sh"

# Example prompt
PROMPT="What is semantic caching and why is it useful?"

echo "=== LangCache Basic Caching Example ==="
echo ""
echo "Prompt: ${PROMPT}"
echo ""

# Step 1: Search cache
echo "Step 1: Searching cache..."
CACHE_RESULT=$("$LANGCACHE" search "$PROMPT" --threshold 0.9 2>/dev/null || echo '{"hit": false}')

# Check if we got a hit
HIT=$(echo "$CACHE_RESULT" | jq -r '.hit // false')

if [[ "$HIT" == "true" ]]; then
    echo "Cache HIT!"
    echo ""
    SIMILARITY=$(echo "$CACHE_RESULT" | jq -r '.similarity')
    RESPONSE=$(echo "$CACHE_RESULT" | jq -r '.response')
    echo "Similarity: ${SIMILARITY}"
    echo "Response: ${RESPONSE}"
else
    echo "Cache MISS - would call LLM here"
    echo ""

    # Simulated LLM response (in real usage, call your LLM API)
    LLM_RESPONSE="Semantic caching stores LLM responses and returns them for semantically similar queries. It reduces API costs and latency by avoiding redundant LLM calls for questions that have already been answered."

    echo "LLM Response: ${LLM_RESPONSE}"
    echo ""

    # Step 2: Store in cache for future use
    echo "Step 2: Storing response in cache..."
    STORE_RESULT=$("$LANGCACHE" store "$PROMPT" "$LLM_RESPONSE" --attr "example=basic" 2>/dev/null || echo '{"error": "store failed"}')

    ENTRY_ID=$(echo "$STORE_RESULT" | jq -r '.entryId // "unknown"')
    echo "Stored with entry ID: ${ENTRY_ID}"
fi

echo ""
echo "=== Done ==="
```

### scripts/langcache.sh

```shell
#!/usr/bin/env bash
#
# langcache.sh - CLI wrapper for Redis LangCache REST API
# Enforces default caching policy with hard blocks
#
# Usage:
#   langcache.sh search <prompt> [--threshold <0.0-1.0>] [--attr <key=value>] [--strategy <exact,semantic>]
#   langcache.sh store <prompt> <response> [--attr <key=value>]...
#   langcache.sh delete --id <entry-id>
#   langcache.sh delete --attr <key=value>
#   langcache.sh flush
#   langcache.sh check <text>  # Check if text would be blocked
#
# Environment variables:
#   LANGCACHE_HOST      - LangCache API host (required)
#   LANGCACHE_CACHE_ID  - Cache ID (required)
#   LANGCACHE_API_KEY   - API key (required)

set -euo pipefail

# Load secrets if available
SECRETS_FILE="${HOME}/.openclaw/secrets.env"
if [[ -f "$SECRETS_FILE" ]]; then
    # shellcheck source=/dev/null
    source "$SECRETS_FILE"
fi

# =============================================================================
# HARD BLOCK PATTERNS - These NEVER get cached
# =============================================================================

# Temporal patterns (time-sensitive)
TEMPORAL_PATTERNS=(
    '\b(today|tomorrow|tonight|yesterday)\b'
    '\b(this|next|last)[[:space:]]+(week|month|year|monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b'
    '\bin[[:space:]]+[0-9]+[[:space:]]+(minutes?|hours?|days?|weeks?)\b'
    '\b(deadline|eta|appointment|scheduled?)\b'
    '\b(right[[:space:]]+now|at[[:space:]]+[0-9]{1,2}(:[0-9]{2})?[[:space:]]*(am|pm)?)\b'
    '\bmeeting[[:space:]]+at\b'
)

# Credential patterns (security risk)
CREDENTIAL_PATTERNS=(
    '\b(api[_-]?key|api[_-]?secret|access[_-]?token)\b'
    '\b(password|passwd|pwd)[[:space:]]*[:=]'
    '\b(secret[_-]?key|private[_-]?key)\b'
    '\b(otp|2fa|totp|authenticator)[[:space:]]*(code|token)?\b'
    '\bbearer[[:space:]]+[a-zA-Z0-9_-]+'
    '\b(sk|pk)[_-][a-zA-Z0-9]{20,}\b'
)

# Identifier patterns (PII)
IDENTIFIER_PATTERNS=(
    '\b[0-9]{10,15}\b'
    '\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    '\b(order|account|message|chat|user|customer)[_-]?id[[:space:]]*[:=]?[[:space:]]*[a-zA-Z0-9]+'
    '\b[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\b'
    '@[a-zA-Z0-9_]{1,15}\b'
)

# Personal context patterns (privacy)
PERSONAL_PATTERNS=(
    '\bmy[[:space:]]+(wife|husband|partner|girlfriend|boyfriend|spouse)\b'
    '\bmy[[:space:]]+(mom|dad|mother|father|brother|sister|son|daughter|child|kid)\b'
    '\bmy[[:space:]]+(friend|colleague|coworker|boss|manager)[[:space:]]+[A-Za-z]+'
    '\b(said[[:space:]]+to[[:space:]]+me|told[[:space:]]+me|asked[[:space:]]+me|between[[:space:]]+us)\b'
    '\b(private|confidential|secret)[[:space:]]+(conversation|chat|message)\b'
    '\bin[[:space:]]+(our|my)[[:space:]]+(chat|conversation|thread|group)\b'
    '\b(he|she|they)[[:space:]]+(said|told|asked|mentioned)\b'
)

# Check if text matches any block pattern
# Returns: 0 if blocked, 1 if allowed
# Output: block reason if blocked
check_blocks() {
    local text="$1"
    local text_lower
    text_lower=$(echo "$text" | tr '[:upper:]' '[:lower:]')

    # Check temporal patterns
    for pattern in "${TEMPORAL_PATTERNS[@]}"; do
        if echo "$text_lower" | grep -qiE "$pattern"; then
            echo "temporal_info"
            return 0
        fi
    done

    # Check credential patterns
    for pattern in "${CREDENTIAL_PATTERNS[@]}"; do
        if echo "$text_lower" | grep -qiE "$pattern"; then
            echo "credentials"
            return 0
        fi
    done

    # Check identifier patterns
    for pattern in "${IDENTIFIER_PATTERNS[@]}"; do
        if echo "$text_lower" | grep -qiE "$pattern"; then
            echo "identifiers"
            return 0
        fi
    done

    # Check personal patterns
    for pattern in "${PERSONAL_PATTERNS[@]}"; do
        if echo "$text_lower" | grep -qiE "$pattern"; then
            echo "personal_context"
            return 0
        fi
    done

    return 1
}

# Validate required environment variables
check_env() {
    local missing=()
    [[ -z "${LANGCACHE_HOST:-}" ]] && missing+=("LANGCACHE_HOST")
    [[ -z "${LANGCACHE_CACHE_ID:-}" ]] && missing+=("LANGCACHE_CACHE_ID")
    [[ -z "${LANGCACHE_API_KEY:-}" ]] && missing+=("LANGCACHE_API_KEY")

    if [[ ${#missing[@]} -gt 0 ]]; then
        echo "Error: Missing required environment variables: ${missing[*]}" >&2
        echo "Set them in ~/.openclaw/secrets.env or export them directly." >&2
        exit 1
    fi
}

# Base URL for API calls
base_url() {
    echo "https://${LANGCACHE_HOST}/v1/caches/${LANGCACHE_CACHE_ID}"
}

# Make authenticated API request
api_request() {
    local method="$1"
    local endpoint="$2"
    local data="${3:-}"

    local url
    url="$(base_url)${endpoint}"

    local args=(
        -s
        -X "$method"
        -H "Accept: application/json"
        -H "Content-Type: application/json"
        -H "Authorization: Bearer ${LANGCACHE_API_KEY}"
    )

    if [[ -n "$data" ]]; then
        args+=(-d "$data")
    fi

    curl "${args[@]}" "$url"
}

# Parse attributes from --attr key=value arguments
parse_attributes() {
    local attrs=()
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --attr)
                shift
                attrs+=("$1")
                shift
                ;;
            *)
                shift
                ;;
        esac
    done

    if [[ ${#attrs[@]} -eq 0 ]]; then
        echo "{}"
        return
    fi

    local json="{"
    local first=true
    for attr in "${attrs[@]}"; do
        local key="${attr%%=*}"
        local value="${attr#*=}"
        if [[ "$first" == "true" ]]; then
            first=false
        else
            json+=","
        fi
        json+="\"${key}\":\"${value}\""
    done
    json+="}"
    echo "$json"
}

# Check command - test if text would be blocked
cmd_check() {
    local text="$1"

    if [[ -z "$text" ]]; then
        echo "Error: Check requires text to analyze" >&2
        exit 1
    fi

    local block_reason
    if block_reason=$(check_blocks "$text"); then
        echo "BLOCKED: $block_reason"
        echo "This content will NOT be cached."
        return 1
    else
        echo "ALLOWED: Content can be cached"
        return 0
    fi
}

# Search for cached response
cmd_search() {
    local prompt=""
    local threshold=""
    local strategy=""
    local attrs_args=()

    while [[ $# -gt 0 ]]; do
        case "$1" in
            --threshold)
                shift
                threshold="$1"
                shift
                ;;
            --strategy)
                shift
                strategy="$1"
                shift
                ;;
            --attr)
                attrs_args+=(--attr)
                shift
                attrs_args+=("$1")
                shift
                ;;
            *)
                if [[ -z "$prompt" ]]; then
                    prompt="$1"
                fi
                shift
                ;;
        esac
    done

    if [[ -z "$prompt" ]]; then
        echo "Error: Search requires a prompt" >&2
        echo "Usage: langcache.sh search <prompt> [--threshold <0.0-1.0>] [--attr <key=value>]" >&2
        exit 1
    fi

    # Check for hard blocks before searching
    local block_reason
    if block_reason=$(check_blocks "$prompt"); then
        echo "{\"hit\": false, \"blocked\": true, \"reason\": \"$block_reason\"}"
        echo "Warning: Prompt contains blocked content ($block_reason), skipping cache" >&2
        return 0
    fi

    # Build JSON payload
    local json
    json=$(jq -n \
        --arg prompt "$prompt" \
        '{prompt: $prompt}')

    # Add similarity threshold if specified
    if [[ -n "$threshold" ]]; then
        json=$(echo "$json" | jq --arg t "$threshold" '. + {similarityThreshold: ($t | tonumber)}')
    fi

    # Add search strategies if specified
    if [[ -n "$strategy" ]]; then
        IFS=',' read -ra strategies <<< "$strategy"
        json=$(echo "$json" | jq --argjson s "$(printf '%s\n' "${strategies[@]}" | jq -R . | jq -s .)" '. + {searchStrategies: $s}')
    fi

    # Add attributes if specified
    if [[ ${#attrs_args[@]} -gt 0 ]]; then
        local attrs
        attrs=$(parse_attributes "${attrs_args[@]}")
        json=$(echo "$json" | jq --argjson a "$attrs" '. + {attributes: $a}')
    fi

    api_request POST "/entries/search" "$json"
}

# Store new cache entry
cmd_store() {
    local prompt=""
    local response=""
    local attrs_args=()
    local force=false

    while [[ $# -gt 0 ]]; do
        case "$1" in
            --attr)
                attrs_args+=(--attr)
                shift
                attrs_args+=("$1")
                shift
                ;;
            --force)
                force=true
                shift
                ;;
            *)
                if [[ -z "$prompt" ]]; then
                    prompt="$1"
                elif [[ -z "$response" ]]; then
                    response="$1"
                fi
                shift
                ;;
        esac
    done

    if [[ -z "$prompt" || -z "$response" ]]; then
        echo "Error: Store requires prompt and response" >&2
        echo "Usage: langcache.sh store <prompt> <response> [--attr <key=value>]..." >&2
        exit 1
    fi

    # Check for hard blocks in prompt
    local block_reason
    if block_reason=$(check_blocks "$prompt"); then
        echo "Error: Prompt contains blocked content ($block_reason)" >&2
        echo "This content cannot be cached. Blocked categories:" >&2
        echo "  - temporal_info: time-sensitive data (today, tomorrow, deadlines)" >&2
        echo "  - credentials: API keys, passwords, tokens" >&2
        echo "  - identifiers: emails, phone numbers, account IDs" >&2
        echo "  - personal_context: private conversations, relationships" >&2
        if [[ "$force" != "true" ]]; then
            exit 1
        fi
        echo "Warning: --force flag used, storing anyway (not recommended)" >&2
    fi

    # Check for hard blocks in response
    if block_reason=$(check_blocks "$response"); then
        echo "Error: Response contains blocked content ($block_reason)" >&2
        if [[ "$force" != "true" ]]; then
            exit 1
        fi
        echo "Warning: --force flag used, storing anyway (not recommended)" >&2
    fi

    # Build JSON payload
    local json
    json=$(jq -n \
        --arg prompt "$prompt" \
        --arg response "$response" \
        '{prompt: $prompt, response: $response}')

    # Add attributes if specified
    if [[ ${#attrs_args[@]} -gt 0 ]]; then
        local attrs
        attrs=$(parse_attributes "${attrs_args[@]}")
        json=$(echo "$json" | jq --argjson a "$attrs" '. + {attributes: $a}')
    fi

    api_request POST "/entries" "$json"
}

# Delete cache entries
cmd_delete() {
    local entry_id=""
    local attrs_args=()

    while [[ $# -gt 0 ]]; do
        case "$1" in
            --id)
                shift
                entry_id="$1"
                shift
                ;;
            --attr)
                attrs_args+=(--attr)
                shift
                attrs_args+=("$1")
                shift
                ;;
            *)
                shift
                ;;
        esac
    done

    if [[ -n "$entry_id" ]]; then
        # Delete by ID
        api_request DELETE "/entries/${entry_id}"
    elif [[ ${#attrs_args[@]} -gt 0 ]]; then
        # Delete by attributes
        local attrs
        attrs=$(parse_attributes "${attrs_args[@]}")
        local json
        json=$(jq -n --argjson a "$attrs" '{attributes: $a}')
        api_request DELETE "/entries" "$json"
    else
        echo "Error: Delete requires --id or --attr" >&2
        echo "Usage: langcache.sh delete --id <entry-id>" >&2
        echo "       langcache.sh delete --attr <key=value>" >&2
        exit 1
    fi
}

# Flush entire cache
cmd_flush() {
    echo "Warning: This will delete ALL cache entries. Proceed? (y/N)" >&2
    read -r confirm
    if [[ "$confirm" =~ ^[Yy]$ ]]; then
        api_request POST "/flush"
        echo "Cache flushed." >&2
    else
        echo "Aborted." >&2
        exit 1
    fi
}

# Force flush without confirmation (for scripts)
cmd_flush_force() {
    api_request POST "/flush"
}

# Show usage
usage() {
    cat <<EOF
langcache.sh - CLI wrapper for Redis LangCache REST API
Enforces default caching policy with hard blocks.

Commands:
  search <prompt>     Search for cached response
    --threshold       Similarity threshold (0.0-1.0, default: uses cache default)
    --strategy        Search strategy: exact, semantic, or both (comma-separated)
    --attr key=value  Filter by attribute (can be repeated)

  store <prompt> <response>   Store new cache entry
    --attr key=value  Add attribute (can be repeated)
    --force           Store even if blocked (not recommended)

  delete              Delete cache entries
    --id <entry-id>   Delete by entry ID
    --attr key=value  Delete by attribute match

  check <text>        Check if text would be blocked by policy

  flush               Clear entire cache (with confirmation)
  flush-force         Clear entire cache (no confirmation, for scripts)

Caching Policy (enforced automatically):
  CACHEABLE:
    - Factual Q&A, definitions, documentation
    - Command explanations
    - Reusable reply templates (polite no, follow-up, intro)
    - Style transforms (warmer, shorter, firmer)

  BLOCKED (hard blocks):
    - Temporal info: today, tomorrow, deadlines, ETAs, appointments
    - Credentials: API keys, tokens, passwords, OTP/2FA
    - Identifiers: emails, phone numbers, addresses, account IDs
    - Personal context: relationships, private conversations

Environment:
  LANGCACHE_HOST      LangCache API host
  LANGCACHE_CACHE_ID  Cache ID
  LANGCACHE_API_KEY   API key

  Set these in ~/.openclaw/secrets.env or export directly.

Examples:
  langcache.sh search "What is Redis?"
  langcache.sh search "What is Redis?" --threshold 0.9
  langcache.sh store "What is Redis?" "Redis is an in-memory data store..."
  langcache.sh store "prompt" "response" --attr model=gpt-5 --attr category=factual
  langcache.sh check "What's on my calendar today?"  # Will show: BLOCKED: temporal_info
  langcache.sh delete --id abc123
  langcache.sh delete --attr user=123
EOF
}

# Main
main() {
    if [[ $# -eq 0 ]]; then
        usage
        exit 0
    fi

    local cmd="$1"
    shift

    case "$cmd" in
        search)
            check_env
            cmd_search "$@"
            ;;
        store)
            check_env
            cmd_store "$@"
            ;;
        delete)
            check_env
            cmd_delete "$@"
            ;;
        check)
            cmd_check "$@"
            ;;
        flush)
            check_env
            cmd_flush "$@"
            ;;
        flush-force)
            check_env
            cmd_flush_force "$@"
            ;;
        help|--help|-h)
            usage
            ;;
        *)
            echo "Unknown command: $cmd" >&2
            usage
            exit 1
            ;;
    esac
}

main "$@"
```

