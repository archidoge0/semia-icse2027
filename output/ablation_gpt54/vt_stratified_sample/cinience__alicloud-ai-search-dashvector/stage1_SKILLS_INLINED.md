---
name: alicloud-ai-search-dashvector
description: Build vector retrieval with DashVector using the Python SDK. Use when creating collections, upserting docs, and running similarity search with filters in Claude Code/Codex.
---

Category: provider

# DashVector Vector Search

Use DashVector to manage collections and perform vector similarity search with optional filters and sparse vectors.

## Prerequisites

- Install SDK (recommended in a venv to avoid PEP 668 limits):

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install dashvector
```
- Provide credentials and endpoint via environment variables:
  - `DASHVECTOR_API_KEY`
  - `DASHVECTOR_ENDPOINT` (cluster endpoint)

## Normalized operations

### Create collection
- `name` (str)
- `dimension` (int)
- `metric` (str: `cosine` | `dotproduct` | `euclidean`)
- `fields_schema` (optional dict of field types)

### Upsert docs
- `docs` list of `{id, vector, fields}` or tuples
- Supports `sparse_vector` and multi-vector collections

### Query docs
- `vector` or `id` (one required; if both empty, only filter is applied)
- `topk` (int)
- `filter` (SQL-like where clause)
- `output_fields` (list of field names)
- `include_vector` (bool)

## Quickstart (Python SDK)

```python
import os
import dashvector
from dashvector import Doc

client = dashvector.Client(
    api_key=os.getenv("DASHVECTOR_API_KEY"),
    endpoint=os.getenv("DASHVECTOR_ENDPOINT"),
)

# 1) Create a collection
ret = client.create(
    name="docs",
    dimension=768,
    metric="cosine",
    fields_schema={"title": str, "source": str, "chunk": int},
)
assert ret

# 2) Upsert docs
collection = client.get(name="docs")
ret = collection.upsert(
    [
        Doc(id="1", vector=[0.01] * 768, fields={"title": "Intro", "source": "kb", "chunk": 0}),
        Doc(id="2", vector=[0.02] * 768, fields={"title": "FAQ", "source": "kb", "chunk": 1}),
    ]
)
assert ret

# 3) Query
ret = collection.query(
    vector=[0.01] * 768,
    topk=5,
    filter="source = 'kb' AND chunk >= 0",
    output_fields=["title", "source", "chunk"],
    include_vector=False,
)
for doc in ret:
    print(doc.id, doc.fields)
```

## Script quickstart

```bash
python skills/ai/search/alicloud-ai-search-dashvector/scripts/quickstart.py
```

Environment variables:

- `DASHVECTOR_API_KEY`
- `DASHVECTOR_ENDPOINT`
- `DASHVECTOR_COLLECTION` (optional)
- `DASHVECTOR_DIMENSION` (optional)

Optional args: `--collection`, `--dimension`, `--topk`, `--filter`.

## Notes for Claude Code/Codex

- Prefer `upsert` for idempotent ingestion.
- Keep `dimension` aligned to your embedding model output size.
- Use filters to enforce tenant or dataset scoping.
- If using sparse vectors, pass `sparse_vector={token_id: weight, ...}` when upserting/querying.

## Error handling

- 401/403: invalid `DASHVECTOR_API_KEY`
- 400: invalid collection schema or dimension mismatch
- 429/5xx: retry with exponential backoff

## References

- DashVector Python SDK: `Client.create`, `Collection.upsert`, `Collection.query`

- Source list: `references/sources.md`

## [Additional Markdown]

### references/sources.md

官方文档来源（用于后续更新）
============================

- （暂无外部文档链接）


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-ai-search-dashvector",
  "displayName": "Alicloud Ai Search Dashvector",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770973177946,
    "commit": "https://github.com/openclaw/skills/commit/618d52c981d116dbc7d9ea6d55fabd7b7e330e49"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770768434283,
      "commit": "https://github.com/openclaw/skills/commit/f5e7483588a11eae1cef800c83938310ac250ca5"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud AI Search DashVector"
  short_description: "DashVector collection and similarity search"
  default_prompt: "Use $alicloud-ai-search-dashvector to complete this ai/search task on Alibaba Cloud."
```

### scripts/quickstart.py

```python
import argparse
import os
import sys

import dashvector
from dashvector import Doc


def get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if not value:
        print(f"Missing env var: {name}", file=sys.stderr)
        sys.exit(1)
    return value


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="DashVector quickstart")
    parser.add_argument("--collection", default=os.getenv("DASHVECTOR_COLLECTION", "docs"))
    parser.add_argument("--dimension", type=int, default=int(os.getenv("DASHVECTOR_DIMENSION", "8")))
    parser.add_argument("--topk", type=int, default=5)
    parser.add_argument("--filter", default="source = 'kb' AND chunk >= 0")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    api_key = get_env("DASHVECTOR_API_KEY")
    endpoint = get_env("DASHVECTOR_ENDPOINT")

    client = dashvector.Client(api_key=api_key, endpoint=endpoint)

    print("Creating collection...")
    ret = client.create(
        name=args.collection,
        dimension=args.dimension,
        metric="cosine",
        fields_schema={"source": str, "chunk": int},
    )
    if not ret:
        raise RuntimeError("create collection failed")

    collection = client.get(name=args.collection)
    print("Upserting docs...")
    docs = [
        Doc(id="1", vector=[0.01] * args.dimension, fields={"source": "kb", "chunk": 0}),
        Doc(id="2", vector=[0.02] * args.dimension, fields={"source": "kb", "chunk": 1}),
    ]
    ret = collection.upsert(docs)
    if not ret:
        raise RuntimeError("upsert failed")

    print("Querying...")
    ret = collection.query(
        vector=[0.01] * args.dimension,
        topk=args.topk,
        filter=args.filter,
        output_fields=["source", "chunk"],
        include_vector=False,
    )
    for doc in ret:
        print(doc.id, doc.fields)


if __name__ == "__main__":
    main()
```

