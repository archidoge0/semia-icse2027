# PersistentMind

**Persistent, searchable, context-aware memory for AI agents. Store what matters. Never lose context again.**

Free and open-source (MIT License) • Zero dependencies • Works locally • No API keys required

---

## Why This Skill?

AI agents forget everything between sessions. Every time you start a new conversation, you repeat the same context: your preferences, your project setup, corrections to previous mistakes, procedures you've documented. This skill solves that permanently.

### Problems it solves:
- Agents forget user preferences between sessions
- Same mistakes repeated because corrections aren't persisted
- Project context has to be re-explained every time
- No way to build up a team knowledge base over time

---

## Core Concepts

### Memory Types

| Type | Use For | Example |
|------|---------|---------|
| `fact` | Factual information | "Database is PostgreSQL 16" |
| `preference` | User preferences | "User prefers concise responses" |
| `procedure` | How-to steps | "Run migrations with: poetry run alembic upgrade head" |
| `correction` | Mistakes + fixes | "Never use wildcard imports — CI will fail" |
| `context` | Background info | "This is a B2B SaaS product for HR teams" |
| `relationship` | How things relate | "AuthService depends on UserRepository" |
| `reminder` | Notes for later | "Check with team before changing DB schema" |

### Memory Scopes

| Scope | Persists | Use For |
|-------|----------|---------|
| `global` | Always | Cross-project preferences, universal rules |
| `project` | Within project | Project-specific facts, procedures, corrections |
| `session` | Current session only | Temporary working notes |

---

## Features

### 1. Store Memories

```python
from persistentmind import PersistentMind, MemoryType, MemoryScope

mm = PersistentMind(project="my-app")

# Critical correction — will always surface first in context
mm.remember(
    "Never use wildcard imports — the linter will fail CI",
    memory_type=MemoryType.CORRECTION,
    scope=MemoryScope.PROJECT,
    importance=10.0,
    tags=["linting", "ci", "imports"]
)

# Global preference — applies everywhere
mm.remember(
    "User prefers code examples over long explanations",
    memory_type=MemoryType.PREFERENCE,
    scope=MemoryScope.GLOBAL,
    importance=8.0
)

# Auto-tags extracted from content automatically if you don't specify
mm.remember(
    "The Stripe API key is in .env as STRIPE_SECRET_KEY",
    memory_type=MemoryType.FACT,
    scope=MemoryScope.PROJECT,
    importance=9.0
)
```

### 2. Search Memories

```python
# Full-text search with relevance scoring
results = mm.recall("database migrations")
for r in results:
    print(f"[{r.relevance_score:.2f}] [{r.memory.memory_type}] {r.memory.content}")

# Search with filters
results = mm.recall("imports", type_filter="correction", min_importance=7.0)

# Get by type
corrections = mm.recall_by_type(MemoryType.CORRECTION)

# Get by tag
db_memories = mm.recall_by_tag("database")
```

### 3. Inject Context Into Prompts

```python
# Get a formatted context block to prepend to any prompt
context = mm.get_context(project="my-app", max_tokens_estimate=1500)

prompt = f"""
{context}

---

User request: {user_input}
"""
```

Output:
```
# Relevant Memory Context

⚠️ [CORRECTION] Never use wildcard imports — the linter will fail CI
⚙️ [PREFERENCE] User prefers code examples over long explanations
📌 [FACT] The Stripe API key is in .env as STRIPE_SECRET_KEY
📋 [PROCEDURE] Run migrations with: poetry run alembic upgrade head
```

Corrections always surface first. Importance score determines ranking.

### 4. Memory Management

```python
# Update an existing memory
mm.update_memory(memory_id="mem_abc123", importance=9.0, tags=["critical"])

# Archive a memory (soft delete)
mm.forget("mem_abc123")

# Permanently delete
mm.forget("mem_abc123", permanent=True)

# Expire automatically after N days
mm.remember("Temp token: abc...", expires_in_days=7)
```

### 5. Deduplication

```python
# Find near-duplicate memories (dry run — just report)
groups = mm.consolidate(dry_run=True)
for g in groups:
    print(f"Found {g['count']} similar memories:")
    for m in g['memories']:
        print(f"  - {m['content']}")

# Actually merge them
mm.consolidate(dry_run=False)
```

### 6. Team Sharing

```python
# Export your memory set
mm.export_memories("team_memories.json")

# Import a colleague's memories
mm.import_memories("team_memories.json")
```

### 7. Summary & Stats

```python
print(mm.format_summary())
```

```
🧠 Total Active Memories: 24  |  Archived: 3
   Avg Importance: 7.4/10

📊 BY TYPE
  • correction             4
  • fact                   8
  • preference             5
  • procedure              4
  • context                3
```

---

## Importance Scoring Guide

| Score | Use When |
|-------|----------|
| 10 | Critical — never violate (e.g. security rules, CI requirements) |
| 8-9 | Important — strong preference or key fact |
| 5-7 | Useful but not critical |
| 1-4 | Nice to know, low priority |

---

## API Reference

### `PersistentMind(storage_path, project, session_id, auto_cleanup_days)`
Initialize. Data stored in `.persistentmind/` by default.

### `remember(content, memory_type, scope, tags, importance, project, expires_in_days, source)`
Store a new memory. Returns `Memory` object.

### `recall(query, scope_filter, type_filter, project_filter, limit, min_importance)`
Search memories. Returns `List[MemorySearchResult]` sorted by relevance.

### `recall_by_type(memory_type, limit)`
Get all memories of a specific type, sorted by importance.

### `recall_by_tag(tag, limit)`
Get all memories with a specific tag.

### `get_context(project, max_tokens_estimate)`
Get formatted context block for prompt injection. Corrections surfaced first.

### `update_memory(memory_id, content, importance, tags)`
Update an existing memory's fields.

### `forget(memory_id, permanent)`
Archive (default) or permanently delete a memory.

### `consolidate(dry_run)`
Find near-duplicate memories. Set `dry_run=False` to merge them.

### `get_stats()`
Return memory statistics dictionary.

### `format_summary()`
Human-readable memory summary.

### `export_memories(output_file, include_archived)`
Export to JSON for backup or team sharing.

### `import_memories(input_file, overwrite_duplicates)`
Import from JSON export file.

---

## Privacy & Security

- ✅ **Zero telemetry** — No data sent anywhere
- ✅ **Local-only storage** — Everything in `.persistentmind/` on your machine
- ✅ **No API keys required** — Zero credentials needed
- ✅ **No authentication** — No accounts or logins
- ✅ **Full transparency** — MIT licensed, source code included

---

## Changelog

### [1.0.0] - 2026-02-16

- ✨ Initial release — PersistentMind
- ✨ 7 memory types: fact, preference, procedure, context, correction, relationship, reminder
- ✨ 3 scopes: global, project, session
- ✨ Full-text search with relevance scoring, importance boosting, recency decay
- ✨ Prompt context injection via `get_context()`
- ✨ Automatic tag extraction from content
- ✨ Memory consolidation for deduplication
- ✨ Export/import for team sharing
- ✨ Auto-expiry and stale session cleanup
- ✨ Zero dependencies, local-only storage, MIT licensed

---

**Last Updated**: February 16, 2026
**Current Version**: 1.0.0
**Status**: Active & Community-Maintained

© 2026 UnisAI Community

## [Additional Markdown]

### LICENSE.md

# MIT License

Copyright © 2026 UnisAI Community

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---

## You are free to:

✅ **Use** — Use for any purpose, commercial or personal
✅ **Modify** — Change the code and create derivatives
✅ **Distribute** — Share with others
✅ **Sublicense** — Include in your own projects with your own license
✅ **Review** — Read, audit, and reverse-engineer the source code

## The only requirements are:

1. Include a copy of this license in distributions
2. Include the copyright notice above

---

**Privacy note:** This skill stores all memory data locally on your machine in `.persistentmind/`. It makes no external network calls and requires no API keys.

### README.md

# PersistentMind

> Persistent, searchable memory for AI agents. Never repeat yourself again.

[![Version](https://img.shields.io/badge/version-1.0.0-blue)](https://github.com/vedantsingh60/persistentmind/releases)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE.md)
[![VirusTotal](https://img.shields.io/badge/VirusTotal-0%2F77-brightgreen)](https://github.com/vedantsingh60/persistentmind)
[![ClawhHub](https://img.shields.io/badge/ClawhHub-Memory%20Manager-orange)](https://clawhub.ai/unisai/persistentmind)

Give your AI agent a persistent memory across sessions and projects. Store facts, preferences, corrections, and procedures — then inject them directly into prompts so your agent always has the right context.

---

## What It Does

- **Persistent Memory** — Survives across sessions, projects, and restarts
- **7 Memory Types** — facts, preferences, procedures, corrections, context, relationships, reminders
- **3 Scopes** — global (cross-project), project, or session
- **Smart Search** — Full-text search with relevance scoring and importance boosting
- **Prompt Injection** — `get_context()` returns a formatted block ready for AI prompts
- **Auto-Tagging** — Extracts tags from content automatically
- **Deduplication** — `consolidate()` merges near-duplicate memories
- **Export/Import** — Share memory sets with teammates

---

## Quick Start

No installation needed — pure Python, zero dependencies.

```python
from persistentmind import PersistentMind, MemoryType, MemoryScope

mm = PersistentMind(project="my-app")

# Store a correction (highest priority in context)
mm.remember(
    "Never use wildcard imports — the linter will fail CI",
    memory_type=MemoryType.CORRECTION,
    scope=MemoryScope.PROJECT,
    importance=10.0,
    tags=["linting", "ci"]
)

# Store a user preference
mm.remember(
    "User prefers concise responses under 200 words",
    memory_type=MemoryType.PREFERENCE,
    scope=MemoryScope.GLOBAL,
    importance=8.0
)

# Store a procedure
mm.remember(
    "To run migrations: poetry run alembic upgrade head",
    memory_type=MemoryType.PROCEDURE,
    scope=MemoryScope.PROJECT,
    importance=7.0,
    tags=["alembic", "migrations"]
)

# Search memories
results = mm.recall("database migrations")
for r in results:
    print(f"[{r.relevance_score:.2f}] {r.memory.content}")

# Inject context into an AI prompt
context = mm.get_context()
prompt = f"{context}\n\nUser request: {user_input}"
```

---

## Memory Types

| Type | Use For |
|------|---------|
| `fact` | Factual information about the project or domain |
| `preference` | User preferences and communication style |
| `procedure` | Step-by-step instructions for recurring tasks |
| `correction` | Mistakes made + the correct approach |
| `context` | Background information agents need |
| `relationship` | How things relate to each other |
| `reminder` | Time-sensitive or important notes |

## Memory Scopes

| Scope | Persistence |
|-------|-------------|
| `global` | Across all projects and sessions |
| `project` | Within a specific named project |
| `session` | Current session only (auto-archived when stale) |

---

## Example Output

```
# Relevant Memory Context

⚠️ [CORRECTION] Never use wildcard imports — the linter will fail CI (tags: linting, ci)
⚙️ [PREFERENCE] User prefers concise responses under 200 words (tags: response-style)
📋 [PROCEDURE] To run migrations: poetry run alembic upgrade head (tags: alembic, migrations)
📌 [FACT] Database uses PostgreSQL 16. Connection string in .env as DATABASE_URL
```

---

## API Reference

| Method | Description |
|--------|-------------|
| `remember(content, type, scope, tags, importance)` | Store a new memory |
| `recall(query, scope_filter, type_filter, limit)` | Search memories by relevance |
| `recall_by_type(memory_type)` | Get all memories of a type |
| `recall_by_tag(tag)` | Get all memories with a tag |
| `get_context(project, max_tokens_estimate)` | Get prompt-ready context block |
| `update_memory(id, content, importance, tags)` | Update an existing memory |
| `forget(id, permanent)` | Archive or delete a memory |
| `consolidate(dry_run)` | Find and merge duplicates |
| `export_memories(output_file)` | Export to JSON |
| `import_memories(input_file)` | Import from JSON |
| `get_stats()` | Memory statistics |

---

## Privacy & Security

- **Local-only** — all memory stored in `.persistentmind/` on your machine
- **No external calls** — works completely offline
- **No API keys required** — zero credentials needed
- **Full transparency** — MIT licensed, source code included

---

## Available on ClawhHub

Install directly via [ClawhHub](https://clawhub.ai/unisai/persistentmind) for integration with Claude Code and OpenClaw.

---

## License

MIT License — see [LICENSE.md](LICENSE.md) for details.

© 2026 UnisAI Community


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vedantsingh60",
  "slug": "persisent-mind",
  "displayName": "Persistent Mind",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771272047875,
    "commit": "https://github.com/openclaw/skills/commit/10b878612b5e621853b908a251d22fc04d7bfdb9"
  },
  "history": []
}
```

### manifest.yaml

```yaml
name: "PersistentMind"
id: "persistentmind"
version: "1.0.0"
description: "Persistent, searchable, context-aware memory for AI agents. Store facts, preferences, corrections, and procedures across sessions and projects. Inject memory context directly into prompts. Zero dependencies, local-only, MIT licensed."

homepage: "https://unisai.vercel.app"
repository: "https://github.com/vedantsingh60/persistentmind"
source: "included"
required_env_vars: []
primary_credential: "None — works locally with no API keys required"

runtime: "local"
execution: "python"

intellectual_property:
  license: "MIT"
  license_file: "LICENSE.md"
  copyright: "© 2026 UnisAI Community"
  distribution: "clawhub-and-forks-allowed"
  source_code_access: "included"
  modification: "allowed"
  reverse_engineering: "allowed"

author:
  company: "UnisAI Community"
  contact: "support@unisai.vercel.app"
  website: "https://unisai.vercel.app"

category: "agent-framework"
tags:
  - "memory"
  - "persistence"
  - "context"
  - "agent"
  - "knowledge-base"
  - "search"
  - "open-source"
  - "claude-agent"

pricing:
  model: "free"

dependencies:
  python: ">=3.9"
  packages: []
  note: "Zero external dependencies. Pure Python standard library only."

security:
  data_retention: "local-only"
  data_flow: "no-external-calls"
  privacy_policy: "All memory stored locally in .persistentmind/ directory — nothing sent externally"
  terms_of_service: "MIT License"

capabilities:
  functions:
    - name: "remember"
      description: "Store a new memory with type, scope, tags, and importance"
      parameters:
        content:
          type: "string"
          description: "The information to remember"
          required: true
        memory_type:
          type: "string"
          description: "fact, preference, procedure, context, correction, relationship, reminder"
          required: false
        scope:
          type: "string"
          description: "global, project, or session"
          required: false
        tags:
          type: "array"
          description: "List of searchable tags"
          required: false
        importance:
          type: "number"
          description: "1-10 importance score"
          required: false

    - name: "recall"
      description: "Search memories by content, tags, or type with relevance scoring"
      parameters:
        query:
          type: "string"
          description: "Search term(s)"
          required: true
        scope_filter:
          type: "string"
          required: false
        type_filter:
          type: "string"
          required: false
        limit:
          type: "integer"
          required: false

    - name: "getContext"
      description: "Get a formatted memory context block ready for prompt injection"
      parameters:
        project:
          type: "string"
          required: false
        max_tokens_estimate:
          type: "integer"
          required: false

    - name: "forget"
      description: "Archive or permanently delete a memory"
      parameters:
        memory_id:
          type: "string"
          required: true
        permanent:
          type: "boolean"
          required: false

    - name: "consolidate"
      description: "Find and merge near-duplicate memories"
      parameters:
        dry_run:
          type: "boolean"
          required: false

    - name: "exportMemories"
      description: "Export all memories to a JSON file for backup or team sharing"

    - name: "importMemories"
      description: "Import memories from a JSON export file"

environment_variables: []

support:
  support_email: "support@unisai.vercel.app"
  website: "https://unisai.vercel.app"
  github: "https://github.com/vedantsingh60/persistentmind"
  documentation: "See SKILL.md in this package"
  response_time: "Community supported"

restrictions:
  - "None — MIT Licensed"

changelog:
  "1.0.0":
    - "✨ Initial release — PersistentMind"
    - "✨ 7 memory types: fact, preference, procedure, context, correction, relationship, reminder"
    - "✨ 3 scopes: global, project, session"
    - "✨ Full-text search with relevance scoring and importance boosting"
    - "✨ Prompt context injection via get_context()"
    - "✨ Auto-tag extraction from content"
    - "✨ Memory consolidation for deduplication"
    - "✨ Export/import for team sharing"
    - "✨ Auto-expiry and stale session cleanup"
    - "✨ Zero dependencies, local-only storage, MIT licensed"

metadata:
  status: "active"
  created_at: "2026-02-16T00:00:00Z"
  updated_at: "2026-02-16T00:00:00Z"
  maturity: "production"
  maintenance: "community-maintained"
  required_credentials: "None"
  compatibility:
    - "Claude Code"
    - "OpenClaw v1.0+"
    - "ClawhHub v2.0+"
  security_audit: "Source code included and MIT licensed — review and modify freely"
```

### persistentmind.py

```python
#!/usr/bin/env python3
"""
PersistentMind v1.0.0
Persistent, searchable, context-aware memory for AI agents and workflows.

Free and open-source (MIT Licensed)
No external dependencies. Works locally — no API keys required.

Features:
  - Store and retrieve memories with semantic tags
  - Context-scoped memory (project, session, global)
  - Automatic relevance scoring and decay
  - Memory consolidation — merge duplicates
  - Full-text search with ranking
  - Export/import for team sharing
"""

import json
import os
import re
from dataclasses import dataclass, asdict, field
from typing import Optional, List, Dict, Tuple
from datetime import datetime, timedelta
from pathlib import Path
from enum import Enum


class MemoryScope(str, Enum):
    GLOBAL = "global"        # Persists across all projects and sessions
    PROJECT = "project"      # Scoped to a specific project
    SESSION = "session"      # Temporary, current session only


class MemoryType(str, Enum):
    FACT = "fact"                    # Factual information
    PREFERENCE = "preference"        # User preferences and settings
    PROCEDURE = "procedure"          # How to do something (steps)
    CONTEXT = "context"              # Background context
    CORRECTION = "correction"        # Something that was wrong + the fix
    RELATIONSHIP = "relationship"    # How things relate to each other
    REMINDER = "reminder"            # Something to remember for later


@dataclass
class Memory:
    """A single memory entry"""
    id: str
    timestamp: str
    content: str
    memory_type: str           # MemoryType value
    scope: str                 # MemoryScope value
    tags: List[str]
    project: Optional[str] = None
    session_id: Optional[str] = None
    source: str = "user"       # "user", "agent", "auto"
    importance: float = 5.0    # 1-10 scale
    access_count: int = 0
    last_accessed: Optional[str] = None
    related_ids: List[str] = field(default_factory=list)
    expires_at: Optional[str] = None   # ISO datetime, None = never expires
    archived: bool = False


@dataclass
class MemorySearchResult:
    """A search result with relevance score"""
    memory: Memory
    relevance_score: float
    matched_fields: List[str]


class PersistentMind:
    """
    Persistent, searchable memory for AI agents and Claude Code workflows.

    Designed for:
    - Remembering user preferences across sessions
    - Storing project context that agents need repeatedly
    - Capturing corrections so mistakes aren't repeated
    - Building a knowledge base that improves over time

    All data is stored locally in JSON files. Zero external dependencies.
    """

    def __init__(
        self,
        storage_path: str = ".persistentmind",
        project: Optional[str] = None,
        session_id: Optional[str] = None,
        auto_cleanup_days: int = 90,
    ):
        """
        Initialize the memory manager.

        Args:
            storage_path: Directory for local storage
            project: Current project name (for project-scoped memories)
            session_id: Current session ID (auto-generated if not provided)
            auto_cleanup_days: Auto-archive memories not accessed in this many days
        """
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)
        self.project = project
        self.session_id = session_id or self._generate_id("session")
        self.auto_cleanup_days = auto_cleanup_days

        self.memories_file = self.storage_path / "memories.json"
        self.memories: List[Memory] = self._load_memories()

        # Auto-cleanup expired memories on init
        self._cleanup_expired()

    # ------------------------------------------------------------------
    # Core CRUD
    # ------------------------------------------------------------------

    def remember(
        self,
        content: str,
        memory_type: str = MemoryType.FACT,
        scope: str = MemoryScope.PROJECT,
        tags: Optional[List[str]] = None,
        importance: float = 5.0,
        project: Optional[str] = None,
        expires_in_days: Optional[int] = None,
        source: str = "user",
    ) -> Memory:
        """
        Store a new memory.

        Args:
            content: The information to remember
            memory_type: Type of memory (fact, preference, procedure, etc.)
            scope: global / project / session
            tags: List of searchable tags
            importance: 1-10 importance score (10 = critical)
            project: Project name (defaults to current project)
            expires_in_days: Auto-expire after this many days (None = permanent)
            source: "user", "agent", or "auto"

        Returns:
            Memory object
        """
        expires_at = None
        if expires_in_days:
            expires_at = (datetime.now() + timedelta(days=expires_in_days)).isoformat()

        memory = Memory(
            id=self._generate_id("mem"),
            timestamp=datetime.now().isoformat(),
            content=content,
            memory_type=memory_type,
            scope=scope,
            tags=tags or self._auto_extract_tags(content),
            project=project or self.project,
            session_id=self.session_id if scope == MemoryScope.SESSION else None,
            source=source,
            importance=max(1.0, min(10.0, importance)),
            expires_at=expires_at,
        )

        # Check for near-duplicate and warn
        similar = self._find_similar(content)
        if similar:
            print(f"ℹ️  Similar memory exists (ID: {similar.id}). Storing anyway. Consider using update_memory() instead.")

        self.memories.append(memory)
        self._save_memories()
        print(f"✅ Memory stored: {memory.id} [{memory_type}]")
        return memory

    def recall(
        self,
        query: str,
        scope_filter: Optional[str] = None,
        type_filter: Optional[str] = None,
        project_filter: Optional[str] = None,
        limit: int = 10,
        min_importance: float = 0.0,
    ) -> List[MemorySearchResult]:
        """
        Search memories by content, tags, or type.

        Args:
            query: Search term(s)
            scope_filter: Filter by scope (global/project/session)
            type_filter: Filter by memory type
            project_filter: Filter by project name
            limit: Max results to return
            min_importance: Only return memories >= this importance

        Returns:
            List of MemorySearchResult sorted by relevance
        """
        candidates = [m for m in self.memories if not m.archived]

        if scope_filter:
            candidates = [m for m in candidates if m.scope == scope_filter]
        if type_filter:
            candidates = [m for m in candidates if m.memory_type == type_filter]
        if project_filter:
            candidates = [m for m in candidates if m.project == project_filter]
        if min_importance > 0:
            candidates = [m for m in candidates if m.importance >= min_importance]

        # Score each candidate
        scored = []
        query_terms = query.lower().split()
        for memory in candidates:
            score, matched = self._score_memory(memory, query_terms)
            if score > 0:
                scored.append(MemorySearchResult(memory=memory, relevance_score=score, matched_fields=matched))

        # Sort by relevance then importance
        scored.sort(key=lambda x: (x.relevance_score, x.memory.importance), reverse=True)
        results = scored[:limit]

        # Update access count
        for result in results:
            result.memory.access_count += 1
            result.memory.last_accessed = datetime.now().isoformat()
        self._save_memories()

        return results

    def recall_by_type(self, memory_type: str, limit: int = 20) -> List[Memory]:
        """Get all memories of a specific type."""
        results = [m for m in self.memories if m.memory_type == memory_type and not m.archived]
        return sorted(results, key=lambda m: m.importance, reverse=True)[:limit]

    def recall_by_tag(self, tag: str, limit: int = 20) -> List[Memory]:
        """Get all memories with a specific tag."""
        tag_lower = tag.lower()
        results = [m for m in self.memories if any(t.lower() == tag_lower for t in m.tags) and not m.archived]
        return sorted(results, key=lambda m: m.importance, reverse=True)[:limit]

    def get_context(self, project: Optional[str] = None, max_tokens_estimate: int = 2000) -> str:
        """
        Get a formatted context block of the most relevant memories.
        Designed to be injected into AI prompts.

        Args:
            project: Project to get context for (defaults to current)
            max_tokens_estimate: Rough token limit for context block

        Returns:
            Formatted string ready for prompt injection
        """
        proj = project or self.project
        memories = [m for m in self.memories if not m.archived and (
            m.scope == MemoryScope.GLOBAL or
            (m.scope == MemoryScope.PROJECT and m.project == proj) or
            (m.scope == MemoryScope.SESSION and m.session_id == self.session_id)
        )]

        # Sort: corrections first (most important), then by importance desc
        memories.sort(key=lambda m: (
            0 if m.memory_type == MemoryType.CORRECTION else 1,
            -m.importance
        ))

        lines = ["# Relevant Memory Context\n"]
        char_budget = max_tokens_estimate * 4  # rough 4 chars/token estimate
        used = 0

        for m in memories:
            type_icon = {
                "fact": "📌", "preference": "⚙️", "procedure": "📋",
                "context": "🗂️", "correction": "⚠️", "relationship": "🔗", "reminder": "🔔"
            }.get(m.memory_type, "•")
            line = f"{type_icon} [{m.memory_type.upper()}] {m.content}"
            if m.tags:
                line += f" (tags: {', '.join(m.tags)})"
            line += "\n"

            used += len(line)
            if used > char_budget:
                lines.append(f"... ({len(memories) - len(lines) + 1} more memories truncated)")
                break
            lines.append(line)

        return "\n".join(lines)

    def update_memory(self, memory_id: str, content: str = None, importance: float = None, tags: List[str] = None) -> Optional[Memory]:
        """Update an existing memory."""
        for memory in self.memories:
            if memory.id == memory_id:
                if content:
                    memory.content = content
                if importance is not None:
                    memory.importance = max(1.0, min(10.0, importance))
                if tags is not None:
                    memory.tags = tags
                self._save_memories()
                print(f"✅ Memory updated: {memory_id}")
                return memory
        print(f"⚠️  Memory not found: {memory_id}")
        return None

    def forget(self, memory_id: str, permanent: bool = False) -> bool:
        """
        Archive (soft-delete) or permanently delete a memory.

        Args:
            memory_id: ID of memory to forget
            permanent: If True, permanently delete. Default is archive.
        """
        for i, memory in enumerate(self.memories):
            if memory.id == memory_id:
                if permanent:
                    self.memories.pop(i)
                    print(f"🗑️  Memory permanently deleted: {memory_id}")
                else:
                    memory.archived = True
                    print(f"📦 Memory archived: {memory_id}")
                self._save_memories()
                return True
        return False

    def consolidate(self, dry_run: bool = True) -> List[Dict]:
        """
        Find near-duplicate memories and suggest consolidation.

        Args:
            dry_run: If True, only report duplicates. If False, merge them.

        Returns:
            List of duplicate groups found
        """
        active = [m for m in self.memories if not m.archived]
        groups = []
        checked = set()

        for i, mem in enumerate(active):
            if mem.id in checked:
                continue
            group = [mem]
            for j, other in enumerate(active[i + 1:], i + 1):
                if other.id in checked:
                    continue
                if self._similarity_score(mem.content, other.content) > 0.6:
                    group.append(other)
                    checked.add(other.id)

            if len(group) > 1:
                groups.append({
                    "count": len(group),
                    "memories": [{"id": m.id, "content": m.content[:80]} for m in group],
                    "suggested_merge": group[0].content,
                })
                if not dry_run:
                    # Keep highest importance, archive the rest
                    keeper = max(group, key=lambda m: m.importance)
                    for m in group:
                        if m.id != keeper.id:
                            m.archived = True
                    print(f"🔀 Merged {len(group)} memories into {keeper.id}")

        if not dry_run:
            self._save_memories()

        return groups

    # ------------------------------------------------------------------
    # Stats & export
    # ------------------------------------------------------------------

    def get_stats(self) -> Dict:
        """Get memory statistics."""
        active = [m for m in self.memories if not m.archived]
        by_type: Dict[str, int] = {}
        by_scope: Dict[str, int] = {}
        for m in active:
            by_type[m.memory_type] = by_type.get(m.memory_type, 0) + 1
            by_scope[m.scope] = by_scope.get(m.scope, 0) + 1

        return {
            "total_memories": len(active),
            "archived": len([m for m in self.memories if m.archived]),
            "by_type": by_type,
            "by_scope": by_scope,
            "avg_importance": round(sum(m.importance for m in active) / len(active), 2) if active else 0,
            "most_accessed": sorted(active, key=lambda m: m.access_count, reverse=True)[:3],
        }

    def format_summary(self) -> str:
        """Format a human-readable memory summary."""
        stats = self.get_stats()
        recent = sorted([m for m in self.memories if not m.archived],
                        key=lambda m: m.timestamp, reverse=True)[:5]

        output = f"""
╔═══════════════════════════════════════════════════════════════╗
║               MEMORY MANAGER — SUMMARY                        ║
╚═══════════════════════════════════════════════════════════════╝

🧠 Total Active Memories: {stats['total_memories']}  |  Archived: {stats['archived']}
   Avg Importance: {stats['avg_importance']}/10

📊 BY TYPE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        for t, count in stats["by_type"].items():
            output += f"  • {t:<20} {count}\n"

        output += f"""
📋 RECENT MEMORIES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        for m in recent:
            output += f"  [{m.memory_type}] {m.content[:70]}{'...' if len(m.content) > 70 else ''}\n"

        return output

    def export_memories(self, output_file: str = "memories_export.json", include_archived: bool = False):
        """Export memories to a JSON file for sharing or backup."""
        to_export = self.memories if include_archived else [m for m in self.memories if not m.archived]
        data = {
            "exported_at": datetime.now().isoformat(),
            "total": len(to_export),
            "memories": [asdict(m) for m in to_export],
        }
        with open(output_file, "w") as f:
            json.dump(data, f, indent=2)
        print(f"📁 Exported {len(to_export)} memories to {output_file}")

    def import_memories(self, input_file: str, overwrite_duplicates: bool = False):
        """Import memories from a JSON export file."""
        with open(input_file) as f:
            data = json.load(f)

        existing_ids = {m.id for m in self.memories}
        imported = 0
        skipped = 0
        for item in data.get("memories", []):
            if item["id"] in existing_ids:
                if overwrite_duplicates:
                    self.memories = [m for m in self.memories if m.id != item["id"]]
                else:
                    skipped += 1
                    continue
            self.memories.append(Memory(**item))
            imported += 1

        self._save_memories()
        print(f"📥 Imported {imported} memories ({skipped} skipped as duplicates)")

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _score_memory(self, memory: Memory, query_terms: List[str]) -> Tuple[float, List[str]]:
        """Score a memory against query terms. Returns (score, matched_fields)."""
        score = 0.0
        matched = []

        content_lower = memory.content.lower()
        tags_lower = [t.lower() for t in memory.tags]
        type_lower = memory.memory_type.lower()

        for term in query_terms:
            if term in content_lower:
                score += 2.0
                if "content" not in matched:
                    matched.append("content")
            if any(term in tag for tag in tags_lower):
                score += 1.5
                if "tags" not in matched:
                    matched.append("tags")
            if term in type_lower:
                score += 0.5
                if "type" not in matched:
                    matched.append("type")

        if score > 0:
            # Boost by importance
            score *= (memory.importance / 5.0)
            # Boost corrections (critical to surface)
            if memory.memory_type == MemoryType.CORRECTION:
                score *= 1.3
            # Decay by recency (older = slight penalty)
            days_old = (datetime.now() - datetime.fromisoformat(memory.timestamp)).days
            if days_old > 30:
                score *= max(0.5, 1.0 - (days_old / 365) * 0.3)

        return round(score, 4), matched

    def _find_similar(self, content: str) -> Optional[Memory]:
        """Find an existing memory with similar content."""
        for m in self.memories:
            if not m.archived and self._similarity_score(content, m.content) > 0.8:
                return m
        return None

    def _similarity_score(self, a: str, b: str) -> float:
        """Simple word-overlap similarity score."""
        words_a = set(re.sub(r'[^a-z0-9\s]', '', a.lower()).split())
        words_b = set(re.sub(r'[^a-z0-9\s]', '', b.lower()).split())
        if not words_a or not words_b:
            return 0.0
        intersection = words_a & words_b
        union = words_a | words_b
        return len(intersection) / len(union)

    def _auto_extract_tags(self, content: str) -> List[str]:
        """Auto-extract likely tags from content."""
        # Extract capitalized words, tech terms, and quoted phrases
        tags = []
        # Quoted phrases
        tags += re.findall(r'"([^"]+)"', content)
        # Capitalized proper nouns (skip start of sentence)
        words = content.split()
        for i, word in enumerate(words[1:], 1):
            clean = re.sub(r'[^a-zA-Z0-9]', '', word)
            if clean and clean[0].isupper() and len(clean) > 2:
                tags.append(clean.lower())
        # Common tech patterns
        tech = re.findall(r'\b(?:api|sdk|python|js|ts|react|claude|gpt|gemini|openai|anthropic|github|docker|aws|gcp)\b', content.lower())
        tags += tech
        return list(dict.fromkeys(tags))[:8]  # dedupe, max 8 tags

    def _cleanup_expired(self):
        """Archive expired and stale memories."""
        now = datetime.now()
        changed = False
        for memory in self.memories:
            if memory.archived:
                continue
            if memory.expires_at and datetime.fromisoformat(memory.expires_at) < now:
                memory.archived = True
                changed = True
            elif memory.last_accessed and self.auto_cleanup_days:
                last = datetime.fromisoformat(memory.last_accessed)
                if (now - last).days > self.auto_cleanup_days and memory.scope == MemoryScope.SESSION:
                    memory.archived = True
                    changed = True
        if changed:
            self._save_memories()

    def _load_memories(self) -> List[Memory]:
        if not self.memories_file.exists():
            return []
        try:
            with open(self.memories_file) as f:
                return [Memory(**item) for item in json.load(f)]
        except Exception as e:
            print(f"Warning: Could not load memories: {e}")
            return []

    def _save_memories(self):
        with open(self.memories_file, "w") as f:
            json.dump([asdict(m) for m in self.memories], f, indent=2)

    def _generate_id(self, prefix: str) -> str:
        import uuid
        return f"{prefix}_{uuid.uuid4().hex[:8]}"


# ---------------------------------------------------------------------------
# Example / demo
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    mm = PersistentMind(project="my-app")

    # Store different types of memories
    mm.remember(
        "User prefers concise responses under 200 words",
        memory_type=MemoryType.PREFERENCE,
        scope=MemoryScope.GLOBAL,
        importance=8.0,
        tags=["response-style", "user-preference"]
    )

    mm.remember(
        "The database uses PostgreSQL 16. Connection string is in .env as DATABASE_URL",
        memory_type=MemoryType.FACT,
        scope=MemoryScope.PROJECT,
        importance=9.0,
        tags=["database", "postgresql", "config"]
    )

    mm.remember(
        "Never use wildcard imports — the linter will fail the CI check",
        memory_type=MemoryType.CORRECTION,
        scope=MemoryScope.PROJECT,
        importance=10.0,
        tags=["linting", "ci", "imports"]
    )

    mm.remember(
        "To run migrations: poetry run alembic upgrade head",
        memory_type=MemoryType.PROCEDURE,
        scope=MemoryScope.PROJECT,
        importance=7.0,
        tags=["alembic", "migrations", "database"]
    )

    # Search
    print("\n🔍 Search: 'database'")
    results = mm.recall("database")
    for r in results:
        print(f"  [{r.relevance_score:.2f}] {r.memory.content[:60]}...")

    # Get context for prompt injection
    print("\n📋 CONTEXT BLOCK (for prompt injection):")
    print(mm.get_context())

    # Summary
    print(mm.format_summary())
```

