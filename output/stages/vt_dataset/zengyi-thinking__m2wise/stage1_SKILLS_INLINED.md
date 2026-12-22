---
name: m2wise
description: Memory-to-Wisdom Engine for AI agents. Use this skill to give yourself long-term memory, extract user preferences/facts from conversations, and track wisdom evolution.
emoji: 🧠
requires:
  bins: [python3, pip, m2wise-mcp]
  env: [OPENAI_API_KEY, M2WISE_SILICONFLOW_API_KEY]
---

# M2Wise - Memory-to-Wisdom Engine

> This is a skill for the OpenClaw AI Agent to enable long-term memory and self-evolving wisdom.

## 🎯 Purpose

As an AI agent, you inherently lack persistent memory across distinct sessions. The M2Wise skill bridges this gap. It allows you to:
1. **Extract and store** memories (facts, preferences, commitments) from user conversations.
2. **Retrieve** contextual memories and aggregated wisdom before answering.
3. **Consolidate** raw memories into overarching "Wisdom" (rules, schemas, and skills) during idle time.

## 🚦 When to Use This Skill

You should proactively invoke this skill in the following scenarios:
- **User expresses a preference**: e.g., "I prefer short answers", "Don't use emojis."
- **User shares a personal fact**: e.g., "I work as a Python developer", "I live in Beijing."
- **User asks you to remember**: e.g., "Remember that I hate spam."
- **Before answering complex questions**: To recall the user's past preferences or facts to personalize your response.

## 🛠️ How to Use (Agent Instructions)

You can interact with M2Wise via its Python SDK. Use your shell/execution environment to run these scripts snippet by snippet.

### 1. Installation Requirements
Make sure the environment has M2Wise installed before calling its Python API:
```bash
pip install m2wise[all]
```

### 2. Saving Memories (Online Phase)
When you detect a fact or preference in the conversation, run a quick python script to save it:
```python
from m2wise_sdk import M2WiseSDK

sdk = M2WiseSDK()
# Extract and save the user's message
sdk.add_message("current_user_id", "I prefer concise Chinese answers for technical questions")
```

### 3. Retrieving Context (Online Phase)
Before fulfilling a user's request, fetch their relevant memories:
```python
from m2wise_sdk import M2WiseSDK

sdk = M2WiseSDK()
context = sdk.get_context("current_user_id", "How should I answer this technical question?")
print("Retrieved Context:", context)
```
*Action: Read the output of this script and adapt your final response to the user based on the retrieved context.*

### 4. Background Processing (Sleep & Dream)
It is a good practice to trigger memory consolidation periodically (e.g., at the end of a long task).
```python
from m2wise_sdk import M2WiseSDK

sdk = M2WiseSDK()
# Sleep: Extracts memories and groups them into Wisdom Drafts
sdk.trigger_sleep("current_user_id")

# Dream: Verifies drafts against counterexamples and publishes them
sdk.trigger_dream("current_user_id")
```

## 🧩 MCP Server Alternative

If your OpenClaw runtime supports MCP (Model Context Protocol), you can start the M2Wise MCP server and use its native tools instead of writing Python scripts:

```bash
# Start the MCP server
m2wise-mcp --data-dir ./data
```

**Available MCP Tools:**
- `m2wise_add`: Add memory from conversation.
- `m2wise_search`: Search memories and wisdom.
- `m2wise_sleep`: Generate wisdom drafts.
- `m2wise_dream`: Verify and publish wisdom.

## 🧠 Memory and Wisdom Types You Will Encounter

- **Memories**: `preference` (likes/dislikes), `fact` (states/attributes), `commitment` (future actions).
- **Wisdoms**: `principle` (interaction guidelines), `schema` (behavioral patterns), `skill` (operational tactics).

## 🚀 Best Practices

1. **Be Proactive**: Don't wait for the user to explicitly say "remember this". If they state a strong preference, save it using `sdk.add_message()`.
2. **Context First**: For ambiguous requests, always query the memory bank first.
3. **Consolidate Often**: Run `trigger_sleep()` and `trigger_dream()` after completing a major task to ensure your wisdom evolves and stays clean.

## 🔗 Resources

- **GitHub Repository**: https://github.com/zengyi-thinking/M2Wise.git
- **Installation via OpenClaw (ClawHub)**:
  ```bash
  npx clawdhub@latest install m2wise
  ```

## [Additional Markdown]

### EXAMPLES.md

# M2Wise Examples

## Basic Examples

### Example 1: Minimal Setup

```python
from m2wise import M2Wise, M2WiseConfig

# Create engine
engine = M2Wise(config=M2WiseConfig())

# Add single message
engine.add([{"role": "user", "content": "I like coffee"}], user_id="bob")

# Search
bundle = engine.search("drinks", user_id="bob")
```

### Example 2: Full Workflow

```python
from m2wise import M2Wise, M2WiseConfig

engine = M2Wise(config=M2WiseConfig(data_dir="./data"))

# Add conversation history
conversations = [
    {"role": "user", "content": "I prefer short responses"},
    {"role": "assistant", "content": "Got it!"},
    {"role": "user", "content": "Don't use technical jargon"},
    {"role": "assistant", "content": "Understood"},
    {"role": "user", "content": "Examples help me learn"},
]
engine.add(conversations, user_id="alice")

# Generate wisdom
engine.sleep(user_id="alice")

# Publish wisdom
engine.dream(user_id="alice")

# List wisdom
for w in engine.list_wisdom(user_id="alice"):
    print(f"[{w.kind}] {w.statement}")
```

### Example 3: Using SDK

```python
from m2wise_sdk import M2WiseSDK

sdk = M2WiseSDK()

# Simple message addition
sdk.add_message("alice", "I'm a Python developer")
sdk.add_message("alice", "I work on backend")

# Get context for response generation
context = sdk.get_context("alice", "user is asking about APIs")

# Trigger wisdom
sdk.trigger_sleep("alice")
sdk.trigger_dream("alice")

# Get stats
stats = sdk.get_stats("alice")
print(f"Memory count: {stats['memory_count']}")
```

## Configuration Examples

### Example 4: SiliconFlow (Chinese Models)

```python
from m2wise import M2Wise, M2WiseConfig
import os

config = M2WiseConfig(
    data_dir="./data",
    embedder="siliconflow",
    embedder_model="BAAI/bge-large-zh-v1.5",
    vector_store="faiss",
    similarity_threshold=0.7,
)

os.environ["M2WISE_SILICONFLOW_API_KEY"] = "your-api-key"
engine = M2Wise(config=config)
```

### Example 5: PostgreSQL with pgvector

```python
from m2wise import M2Wise, M2WiseConfig

config = M2WiseConfig(
    data_dir="./data",
    embedder="openai",
    vector_store="postgres",
    # PostgreSQL connection
    db_host="localhost",
    db_port=5432,
    db_name="m2wise",
    db_user="user",
    db_password="password",
)

engine = M2Wise(config=config)
```

### Example 6: Custom Embedder

```python
from m2wise import M2Wise, M2WiseConfig
from m2wise.llm import LocalEmbedder

embedder = LocalEmbedder(
    base_url="http://localhost:11434",
    model="mxbai-embed-large"
)

config = M2WiseConfig(
    data_dir="./data",
    embedder=embedder,
)

engine = M2Wise(config=config)
```

## Advanced Examples

### Example 7: Memory Filtering

```python
from m2wise import M2Wise, M2WiseConfig

engine = M2Wise(config=M2WiseConfig(data_dir="./data"))

# Add various memories
engine.add([{"role": "user", "content": "I love coffee"}], user_id="bob")
engine.add([{"role": "user", "content": "I'm a designer"}], user_id="bob")
engine.add([{"role": "user", "content": "Remember: I hate spam"}], user_id="bob")

# Search specific type
bundle = engine.search("drinks", user_id="bob")

# Filter results
preferences = [m for m in bundle.memories if m.type == "preference"]
facts = [m for m in bundle.memories if m.type == "fact"]
```

### Example 8: Wisdom Application

```python
from m2wise import M2Wise, M2WiseConfig

engine = M2Wise(config=M2WiseConfig(data_dir="./data"))

# Ensure wisdom exists
engine.sleep(user_id="alice")
engine.dream(user_id="alice")

# When generating response
def generate_response(query, user_id):
    bundle = engine.search(query, user_id=user_id)

    # Apply principles
    principles = [w for w in bundle.wisdom if w.kind == "principle"]
    for p in principles:
        if evaluate_condition(p.applicability.when, query):
            apply_wisdom(p)

    # Build context
    context = bundle.as_prompt()
    return context
```

### Example 9: Privacy / Forget

```python
from m2wise import M2Wise, M2WiseConfig

engine = M2Wise(config=M2WiseConfig(data_dir="./data"))

# Add sensitive data
engine.add([{"role": "user", "content": "My password is secret123"}], user_id="alice")

# Find it
bundle = engine.search("password", user_id="alice")
memory_id = bundle.memories[0].id if bundle.memories else None

# Delete
if memory_id:
    engine.forget(user_id="alice", memory_id=memory_id)

# Or delete all wisdom
# engine.forget(user_id="alice", wisdom_id="all")
```

### Example 10: Event Graph

```python
from m2wise import M2Wise, M2WiseConfig

engine = M2Wise(config=M2WiseConfig(data_dir="./data"))

# Add conversation with events
engine.add([
    {"role": "user", "content": "I started learning Python"},
    {"role": "user", "content": "Now I'm building a web app"},
    {"role": "user", "content": "The app uses Flask"},
], user_id="alice")

# Search with event expansion
bundle = engine.search(
    query="programming",
    user_id="alice",
    expand_events=True  # Enable graph expansion
)
```

### Example 11: Async Processing

```python
import asyncio
from m2wise import M2Wise, M2WiseConfig
from m2wise.wisdom.performance import AsyncProcessor

async def process_users():
    engine = M2Wise(config=M2WiseConfig(data_dir="./data"))
    processor = AsyncProcessor(max_concurrent=10)

    users = ["alice", "bob", "charlie"]
    queries = ["hello", "help", "update"]

    # Create search tasks
    tasks = [
        engine.search(q, u)
        for u in users
        for q in queries
    ]

    # Process in parallel
    results = await processor.process_batch_async(tasks)
    return results

results = asyncio.run(process_users())
```

### Example 12: FastAPI Integration

```python
from fastapi import FastAPI
from m2wise import M2Wise, M2WiseConfig

app = FastAPI()
engine = M2Wise(config=M2WiseConfig(data_dir="./data"))

@app.post("/memory/add")
def add_memory(user_id: str, message: str):
    engine.add([{"role": "user", "content": message}], user_id=user_id)
    return {"status": "ok"}

@app.get("/memory/search")
def search_memory(user_id: str, query: str):
    bundle = engine.search(query, user_id=user_id)
    return {
        "memories": [m.dict() for m in bundle.memories],
        "wisdom": [w.dict() for w in bundle.wisdom]
    }

@app.post("/wisdom/sleep")
def sleep(user_id: str):
    return engine.sleep(user_id).__dict__

@app.post("/wisdom/dream")
def dream(user_id: str):
    return engine.dream(user_id).__dict__
```

### Example 13: Adapter Usage

```python
from m2wise.adapter import AdapterManager, Mem0Adapter, LettaAdapter

# Register adapters
manager = AdapterManager()
manager.register("mem0", Mem0Adapter())
manager.register("letta", LettaAdapter())

# Convert from mem0 format
mem0_memory = {"user_id": "alice", "content": "I like coffee"}
standard = manager.to_standard("mem0", mem0_memory)

# Convert to Letta format
wisdom = engine.list_wisdom(user_id="alice")[0]
letta_format = manager.from_standard("letta", wisdom)
```

### Example 14: MCP Tools

When using MCP server:

```
# Add memory
m2wise_add(user_id="alice", message="I prefer Chinese responses")

# Search
m2wise_search(user_id="alice", query="programming")

# Generate wisdom
m2wise_sleep(user_id="alice")

# Publish wisdom
m2wise_dream(user_id="alice")

# List wisdom
m2wise_list_wisdom(user_id="alice")

# Get statistics
m2wise_stats(user_id="alice")

# Delete memory
m2wise_forget(user_id="alice", memory_id="mem_xxx")
```

### Example 15: Custom Confidence Evaluation

```python
from m2wise.wisdom.performance import CachedSimilarityCalculator
from m2wise.schema.memory import MemoryScores

def custom_confidence(memory, user_history):
    # Base confidence
    base = memory.scores.confidence

    # Boost from repeated mentions
    frequency_bonus = min(0.1, user_history.count(memory.content) * 0.02)

    # Recency boost
    recency_bonus = 0.05 if memory.updated_at > last_week else 0

    return min(1.0, base + frequency_bonus + recency_bonus)
```

### REFERENCE.md

# M2Wise Reference

This document provides an index to all M2Wise reference documentation.

## Table of Contents

- [API Reference](references/api.md) - Core classes and methods
- [Memory System](references/memory.md) - Memory types and extraction
- [Wisdom System](references/wisdom.md) - Wisdom generation and evolution
- [EXAMPLES.md](EXAMPLES.md) - Usage examples

---

## Quick Links

### Installation

```bash
pip install m2wise
```

### Environment Variables

```bash
# OpenAI
export OPENAI_API_KEY="sk-..."

# SiliconFlow (recommended for Chinese)
export M2WISE_SILICONFLOW_API_KEY="sk-..."
```

### Basic Usage

```python
from m2wise import M2Wise, M2WiseConfig

engine = M2Wise(config=M2WiseConfig(data_dir="./data"))

# Add conversation
engine.add([{"role": "user", "content": "I prefer concise answers"}], user_id="alice")

# Search
bundle = engine.search("query", user_id="alice")

# Generate wisdom
engine.sleep(user_id="alice")

# Publish wisdom
engine.dream(user_id="alice")
```

### Configuration Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `data_dir` | str | "./data" | Storage directory |
| `embedder` | str | "openai" | Embedding provider |
| `vector_store` | str | "faiss" | Vector storage |
| `similarity_threshold` | float | 0.7 | Retrieval threshold |

### Memory Types

| Type | Description |
|------|-------------|
| `preference` | User preferences |
| `fact` | Factual information |
| `explicit` | Direct memory requests |
| `commitment` | User commitments |

### Wisdom Types

| Type | Description |
|------|-------------|
| `principle` | Interaction principles |
| `schema` | Behavioral patterns |
| `skill` | Operational skills |
| `causal_hypothesis` | Causal assumptions |

### Core Methods

| Method | Description |
|--------|-------------|
| `engine.add()` | Add conversation to memory |
| `engine.search()` | Search memories and wisdom |
| `engine.sleep()` | Generate wisdom drafts |
| `engine.dream()` | Verify and publish wisdom |
| `engine.list_wisdom()` | List all wisdom |
| `engine.forget()` | Delete memory or wisdom |

---

## Additional Resources

- GitHub: https://github.com/your-repo/m2wise
- PyPI: https://pypi.org/project/m2wise/
- Documentation: See project docs/

---

For complete API details, see [references/api.md](references/api.md)
For memory system details, see [references/memory.md](references/memory.md)
For wisdom system details, see [references/wisdom.md](references/wisdom.md)

### references/api.md

# M2Wise API Reference

## Core Classes

### M2Wise

Main engine class for memory and wisdom management.

```python
from m2wise import M2Wise, M2WiseConfig
```

#### Constructor

```python
M2Wise(config: M2WiseConfig)
```

#### Methods

##### add()

Add conversation messages to memory.

```python
def add(
    self,
    messages: list[dict],
    user_id: str,
    session_id: str | None = None
) -> None
```

**Parameters:**
- `messages`: List of message dicts with `role` and `content`
- `user_id`: Unique user identifier
- `session_id`: Optional session identifier

**Example:**
```python
engine.add(
    [
        {"role": "user", "content": "I prefer concise answers"},
        {"role": "assistant", "content": "OK, I'll keep it brief."}
    ],
    user_id="alice",
    session_id="chat_001"
)
```

##### search()

Search memories and wisdom.

```python
def search(
    self,
    query: str,
    user_id: str,
    top_k: int = 10
) -> RetrievalBundle
```

**Parameters:**
- `query`: Search query string
- `user_id`: User identifier
- `top_k`: Number of results to return

**Returns:** `RetrievalBundle` with `.memories`, `.wisdom`, `.as_prompt()`

##### sleep()

Generate wisdom drafts (Sleep phase).

```python
def sleep(
    self,
    user_id: str,
    force: bool = False
) -> SleepReport
```

**Parameters:**
- `user_id`: User identifier
- `force`: Force regeneration even if recent

**Returns:** `SleepReport` with `.drafts_created`, `.memories_processed`

##### dream()

Verify and publish wisdom (Dream phase).

```python
def dream(
    self,
    user_id: str
) -> DreamReport
```

**Parameters:**
- `user_id`: User identifier

**Returns:** `DreamReport` with `.published`, `.updated`, `.conflicts_resolved`

##### forget()

Delete memory or wisdom.

```python
def forget(
    self,
    user_id: str,
    memory_id: str | None = None,
    wisdom_id: str | None = None
) -> None
```

##### list_wisdom()

List all wisdom for user.

```python
def list_wisdom(
    self,
    user_id: str,
    kind: str | None = None
) -> list[WisdomObject]
```

---

### M2WiseConfig

Configuration for M2Wise engine.

```python
from m2wise import M2WiseConfig
```

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `data_dir` | str | "./data" | Storage directory |
| `embedder` | str | "openai" | Embedding provider |
| `embedder_model` | str | "text-embedding-3-small" | Embedding model |
| `vector_store` | str | "faiss" | Vector storage backend |
| `graph_store` | str | "networkx" | Graph storage backend |
| `similarity_threshold` | float | 0.7 | Retrieval threshold (0.0-1.0) |
| `max_memories` | int | 100 | Max memories to retrieve |
| `auto_sleep` | bool | False | Auto-trigger sleep after add |
| `auto_dream` | bool | False | Auto-trigger dream after sleep |
| `cache_enabled` | bool | True | Enable caching |
| `cache_ttl` | int | 3600 | Cache TTL in seconds |

---

### RetrievalBundle

Return type for search operations.

```python
bundle = engine.search("query", user_id="alice")
```

**Properties:**
- `memories`: List[MemoryRecord]
- `wisdom`: List[WisdomObject]
- `as_prompt()`: str - Convert to prompt string

---

### SleepReport

Return type for sleep operation.

```python
report = engine.sleep(user_id="alice")
```

**Properties:**
- `drafts_created`: int - Number of drafts created
- `memories_processed`: int - Memories processed

---

### DreamReport

Return type for dream operation.

```python
report = engine.dream(user_id="alice")
```

**Properties:**
- `published`: int - Number of wisdoms published
- `updated`: int - Number of wisdoms updated
- `conflicts_resolved`: int - Conflicts resolved

### references/memory.md

# Memory Subsystem

## Overview

M2Wise extracts and manages different types of memories from conversations.

## Memory Types

### Preference

User's explicit preferences and likes/dislikes.

**Detection patterns:**
- "I prefer..."
- "I like..."
- "I don't like..."
- "Please use..."
- "Don't use..."

**Example:**
```python
memory = {
    "type": "preference",
    "content": "User prefers concise Chinese answers",
    "canonical_key": "prefers_concise_chinese",
    "confidence": 0.95
}
```

### Fact

Factual information about the user.

**Detection patterns:**
- "I'm a..."
- "I work as..."
- "I have..."
- "I'm from..."

**Example:**
```python
memory = {
    "type": "fact",
    "content": "User is a software engineer with 5 years experience",
    "canonical_key": "software_engineer",
    "confidence": 0.9
}
```

### Explicit

Direct requests to remember something.

**Detection patterns:**
- "Remember that..."
- "Don't forget..."
- "Note that..."

**Example:**
```python
memory = {
    "type": "explicit",
    "content": "User hates spam emails",
    "canonical_key": "hates_spam",
    "confidence": 0.95
}
```

### Commitment

User's promises and commitments.

**Detection patterns:**
- "I will..."
- "I promise..."
- "I'm going to..."

**Example:**
```python
memory = {
    "type": "commitment",
    "content": "User will exercise every morning",
    "canonical_key": "exercise_morning",
    "deadline": "2025-12-31",
    "confidence": 0.85
}
```

## Memory Fields

```python
{
    "id": "mem_xxx",              # Unique identifier
    "user_id": "alice",           # User identifier
    "type": "preference",         # Memory type
    "content": "User likes coffee", # Raw content
    "canonical_key": "likes_coffee", # Normalized key
    "entities": ["coffee"],        # Extracted entities
    "tags": ["preference", "drink"], # Tags
    "scores": {
        "confidence": 0.95,       # Extraction confidence
        "importance": 0.8,        # Importance score
        "relevance": 0.9          # Relevance to query
    },
    "status": "active",           # active, archived, deleted
    "created_at": 1234567890,    # Unix timestamp
    "updated_at": 1234567890
}
```

## Memory Extraction

### How It Works

1. **Input**: Conversation messages
2. **Processing**: LLM extracts memories based on prompt templates
3. **Deduplication**: Similar memories are merged
4. **Storage**: Memories saved with embeddings

### Extraction Prompt

The extraction uses optimized prompts with few-shot learning:

```python
OPTIMIZED_PROMPT = """你是M2Wise记忆提取专家...

## 提取规则
- 只提取明确的用户偏好、事实、承诺
- 不提取讨论话题、问题、泛泛而谈

## 示例
### 正面示例
对话: "我喜欢喝咖啡，每天早上必须来一杯"
提取: {preference, 0.95}

### 负面示例
对话: "你觉得AI会取代程序员吗？"
提取: [] (讨论话题，不提取)
"""
```

## Memory Scoring

### Confidence Score

Based on:
- Extraction clarity
- User confirmation count
- Time decay

### Importance Score

Based on:
- Frequency of mention
- Emotional intensity
- Uniqueness

### Relevance Score

Calculated at retrieval time based on:
- Query similarity
- Recency
- Wisdom alignment

### references/wisdom.md

# Wisdom Subsystem

## Overview

M2Wise generates, verifies, and evolves wisdom from accumulated memories.

## Wisdom Types

### Principle

Interaction principles derived from user preferences.

**Example:**
```python
wisdom = {
    "kind": "principle",
    "statement": "Prefer concise Chinese answers for technical questions",
    "confidence": 0.9,
    "applicability": {
        "when": "intent='technical' AND language='chinese'",
        "unless": "user requests detailed explanation"
    }
}
```

### Schema

Behavioral patterns observed from user behavior.

**Example:**
```python
wisdom = {
    "kind": "schema",
    "statement": "Technical questions need concrete examples",
    "confidence": 0.85
}
```

### Skill

Operational skills extracted from user expertise.

**Example:**
```python
wisdom = {
    "kind": "skill",
    "statement": "Use tmux for managing long-running terminal sessions",
    "confidence": 0.8
}
```

### Causal Hypothesis

Causal assumptions from recurring patterns.

**Example:**
```python
wisdom = {
    "kind": "causal_hypothesis",
    "statement": "User repeatedly postpones tasks they find boring, not urgent",
    "confidence": 0.7
}
```

## Wisdom Generation (Sleep Phase)

### Process

1. **Memory Collection**: Gather active memories
2. **Clustering**: Group related memories
3. **Draft Generation**: Create wisdom drafts from clusters
4. **Storage**: Save drafts for verification

### Generation Methods

#### From Preferences

```python
# Input: User preference memories
memories = [
    {"type": "preference", "content": "I like concise answers"},
    {"type": "preference", "content": "Don't use jargon"}
]

# Output: Wisdom draft
draft = {
    "kind": "principle",
    "statement": "Prefer concise, jargon-free answers"
}
```

#### From Facts

```python
# Input: User fact memories
memories = [
    {"type": "fact", "content": "User is a Python developer"},
    {"type": "fact", "content": "User works on backend systems"}
]

# Output: Wisdom draft
draft = {
    "kind": "schema",
    "statement": "Technical explanations can assume Python knowledge"
}
```

## Wisdom Verification (Dream Phase)

### Counterexample Mining

Identifies cases where wisdom doesn't apply:

```python
# Example counterexample
counterexample = {
    "memory_id": "mem_xxx",
    "context": "User asked about cooking",
    "why": "Technical principle doesn't apply to cooking discussion"
}
```

### Verification Process

1. **Selection**: Choose draft for verification
2. **Mining**: Find counterexamples
3. **Analysis**: Evaluate evidence vs counterevidence
4. **Decision**: Publish, revise, or reject

## Self-Evolution

### Confidence Tracking

Wisdom confidence updates based on:

- **Hit Rate**: How often wisdom is applicable
- **Success Rate**: How often applied wisdom worked
- **Time Decay**: Older data has less weight

### Evolution Triggers

| Trigger | Action |
|---------|--------|
| Low hit rate | Decrease confidence |
| High success rate | Increase confidence |
| New evidence | Recalculate confidence |
| Conflict detected | Mark for review |

## Wisdom Fields

```python
{
    "id": "wiz_xxx",                    # Unique identifier
    "user_id": "alice",                 # User identifier
    "kind": "principle",               # Wisdom type
    "statement": "Prefer concise answers", # Wisdom text
    "applicability": {
        "when": "query contains technical", # When to apply
        "unless": "user asks for details"   # When not to apply
    },
    "confidence": 0.9,                # Confidence score
    "version": 1,                     # Version number
    "evidence": [                      # Supporting memories
        {"memory_id": "mem_xxx", "why": "User preference"}
    ],
    "counterevidence": [],             # Contradicting memories
    "created_at": 1234567890,
    "last_validated_at": 1234567890,
    "hit_count": 10,
    "success_count": 9
}
```

## Applicability Conditions

### Condition Types

```python
# Equality
Condition.eq("intent", "technical")

# Contains
Condition.contains("entities", "python")

# Tag presence
Condition.tag_has("language")

# Always true
Condition.true()
```

### Combining Conditions

```python
# AND
Condition.and_(cond1, cond2)

# OR
Condition.or_(cond1, cond2)

# NOT
Condition.not_(cond1)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zengyi-thinking",
  "slug": "m2wise",
  "displayName": "M2Wise",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771687251650,
    "commit": "https://github.com/openclaw/skills/commit/3972eadef6adf957d40c0b9efc29f77a6eb2551c"
  },
  "history": []
}
```

