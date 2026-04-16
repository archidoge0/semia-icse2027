---
name: qianfan-knowledgebase-search
description: Search knowledge from Qianfan Knowledgebase. Use this when you need to retrieve information from user's private knowledge bases on Baidu Qianfan platform.
metadata: { "openclaw": { "emoji": "📚",  "requires": { "bins": ["python3"], "env":["BAIDU_API_KEY", "QIANFAN_KNOWLEDGEBASE_IDS"]},"primaryEnv":"BAIDU_API_KEY" } }
---

# Qianfan Knowledgebase Search Skill

Search and retrieve knowledge from Baidu Qianfan platform knowledge bases. Supports semantic search, fulltext search, hybrid search, and reranking.

## Workflow

1. The skill executes the Python script located at `search.py`
2. The script makes a POST request to the Qianfan Knowledgebase Search API
3. The API returns structured search results with chunks, scores, and metadata

## Environment Variables

| env | required | description |
|-----|----------|-------------|
| BAIDU_API_KEY | yes | Qianfan platform API Key |
| QIANFAN_KNOWLEDGEBASE_IDS | no | Knowledgebase IDs, comma-separated (used if not specified in request) |

## Parameters

#### request body structure
| param | type | required | default | description |
|-------|------|----------|---------|-------------|
| query | str | yes | | Search query content |
| knowledgebase_ids | list[str] | no | | Knowledgebase ID list (uses env var if not specified) |
| top_k | int | no | 6 | Number of chunks to return, range [1, 40] |
| score_threshold | float | no | 0.4 | Score threshold for filtering, range [0, 1] |
| enable_graph | bool | no | false | Enable knowledge graph |
| enable_expansion | bool | no | false | Return expanded chunks |
| recall | obj | no | | Recall strategy configuration |
| +recall.type | str | no | hybrid | Recall type: fulltext/semantic/hybrid |
| +recall.top_k | int | no | 100 | Recall phase top_k, range [1, 400] |
| +recall.vec_weight | float | no | 0.75 | Vector weight when type=hybrid, range [0, 1] |
| rerank | obj | no | | Rerank configuration |
| +rerank.enable | bool | no | true | Enable reranking |
| +rerank.top_n | int | no | 20 | Rerank top_n, range [1, 40] |

> Note: Use flattened parameter names in input (e.g., `recall_type`, `recall_top_k`), the script will convert to nested structure automatically.

## Example Usage

```bash
# Configure knowledgebase IDs via environment variable
export BAIDU_API_KEY="your_api_key"
export QIANFAN_KNOWLEDGEBASE_IDS="kb_id_1,kb_id_2"
python3 skills/qianfan-knowledgebase-search/search.py '{"query":"请介绍下千帆大模型知识库"}'
```

```bash
# Or specify knowledgebase IDs in request parameters
python3 skills/qianfan-knowledgebase-search/search.py '{"query":"如何使用API","knowledgebase_ids":["kb_id_1","kb_id_2"],"top_k":10,"recall_type":"hybrid","rerank_enable":true}'
```

## Response Structure

Response contains the following fields:

- **id**: Request unique identifier
- **created_at**: Request timestamp
- **total_count**: Total number of chunks returned
- **chunks**: Chunk list
  - **chunk_id**: Chunk unique identifier
  - **content**: Chunk content (supports text/figure/table/graph types)
  - **rerank**: Rerank score and position
  - **recall**: Recall score and position
  - **meta**: Metadata (chunk_type, tokens, word_count, doc_info, etc.)
  - **neighbors**: Related chunks

## Current Status

The Qianfan Knowledgebase Search skill is fully functional and can be used to retrieve knowledge from private knowledge bases on the Baidu Qianfan platform.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hannatao",
  "slug": "qianfan-knowledgebase-search",
  "displayName": "Qianfan KnowledgeBase Search",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770642696625,
    "commit": "https://github.com/openclaw/skills/commit/eb36c74fc736ef18196014d28e77dad3d02660e1"
  },
  "history": []
}
```

### search.py

```python
"""
千帆知识库搜索 Skill

该 Skill 用于从用户在千帆平台的知识库中进行知识检索。
"""
import sys
import json
import requests
import os


def knowledgebase_search(api_key: str, request_body: dict):
    """执行知识库搜索

    Args:
        api_key: 千帆平台的 API Key
        request_body: 请求体字典

    Returns:
        API 响应的 JSON 数据
    """
    url = "https://qianfan.baidubce.com/v2/knowledgebases/search"

    headers = {
        "Authorization": "Bearer %s" % api_key,
        "X-Appbuilder-From": "openclaw",
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=request_body, headers=headers)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python search.py <json_request_body>")
        sys.exit(1)

    query_input = sys.argv[1]
    parse_data = {}
    try:
        parse_data = json.loads(query_input)
        print(f"success parse request body: {parse_data}")
    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}")
        sys.exit(1)

    # 验证必要参数
    if "query" not in parse_data:
        print("Error: query must be present in request body.")
        sys.exit(1)

    # 从环境变量获取 API Key
    api_key = os.getenv("BAIDU_API_KEY")
    if not api_key:
        print("Error: BAIDU_API_KEY must be set in environment.")
        sys.exit(1)

    # 获取知识库 ID：优先使用请求参数，否则使用环境变量
    knowledgebase_ids = parse_data.get("knowledgebase_ids")
    if not knowledgebase_ids:
        env_kb_ids = os.getenv("QIANFAN_KNOWLEDGEBASE_IDS")
        if env_kb_ids:
            # 支持逗号分隔的多个ID
            knowledgebase_ids = [kb_id.strip() for kb_id in env_kb_ids.split(",") if kb_id.strip()]

    if not knowledgebase_ids:
        print("Error: knowledgebase_ids must be present in request body or QIANFAN_KNOWLEDGEBASE_IDS environment variable.")
        sys.exit(1)

    # 构建请求体
    request_body = {
        "query": [{"type": "text", "text": parse_data["query"]}],
        "knowledgebase_ids": knowledgebase_ids,
        "recall": {
            "type": parse_data.get("recall_type", "hybrid"),
            "top_k": parse_data.get("recall_top_k", 100)
        },
        "rerank": {
            "enable": parse_data.get("rerank_enable", True),
            "top_n": parse_data.get("rerank_top_n", 20)
        },
        "top_k": parse_data.get("top_k", 6),
        "score_threshold": parse_data.get("score_threshold", 0.4)
    }

    # 仅在 hybrid 模式下添加 vec_weight
    if request_body["recall"]["type"] == "hybrid":
        request_body["recall"]["vec_weight"] = parse_data.get("vec_weight", 0.75)

    if "enable_graph" in parse_data:
        request_body["enable_graph"] = parse_data["enable_graph"]

    if "enable_expansion" in parse_data:
        request_body["enable_expansion"] = parse_data["enable_expansion"]

    try:
        results = knowledgebase_search(api_key, request_body)
        print(json.dumps(results, indent=2, ensure_ascii=False))
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)
```

