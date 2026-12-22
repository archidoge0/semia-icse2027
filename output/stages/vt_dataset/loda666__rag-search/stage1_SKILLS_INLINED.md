# rag-search

Minimal RAG search skill for backend retrieval.

## ⚠️ Important

**This skill is intended to be used as a backend retrieval component and should not be invoked directly by end users.**

Use `occupational_health_qa` or `occupational_health_report_writer` for direct user requests.

## Usage

```
你：调用 rag-search，查询"GBZ 2.1-2019 苯 职业接触限值"
```

## Returns

Returns structured search results with:
- `content`: Original text from the document
- `source`: File name / standard number
- `clause`: Clause number (if available)
- `regulation_level`: Regulation level (国家法律/国家标准/行业标准/etc)
- `score`: Relevance score (0-1)

## Example Response

```json
{
  "results": [
    {
      "content": "苯的时间加权平均容许浓度（PC-TWA）为6 mg/m³...",
      "source": "GBZ 2.1-2019.pdf",
      "clause": "第4.1条",
      "regulation_level": "国家标准",
      "score": 0.93
    }
  ]
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "loda666",
  "slug": "rag-search",
  "displayName": "RAG Search",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770437660268,
    "commit": "https://github.com/openclaw/skills/commit/f6becb7b97f8f73ebbffd52e8b25845d35cfe539"
  },
  "history": []
}
```

### handler.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RAG Search Skill - Minimal RAG retrieval tool

调用现有 search_pipeline.py 执行向量检索
不总结、不改写、不推理，只返回原文检索结果
"""

import sys
import json
from pathlib import Path

# 导入现有检索系统
sys.path.insert(0, '/root/.openclaw/workspace/rag_system/scripts')


def run(query: str, top_k: int = 5) -> dict:
    """
    执行向量检索
    
    Args:
        query: 查询文本
        top_k: 返回结果数量
    
    Returns:
        {
            "results": [
                {
                    "content": "原文内容",
                    "source": "文件名",
                    "page": 1,
                    "score": 0.87
                }
            ],
            "error": null
        }
    """
    try:
        from search_pipeline import SearchPipeline, LiteVectorStore
        from embedding_client import QwenEmbeddingClient, QwenRerankClient
        
        db_path = "/root/.openclaw/workspace/rag_system/data/vectors.db"
        
        # Step 1: 向量召回
        store = LiteVectorStore(db_path)
        emb_client = QwenEmbeddingClient()
        query_emb = emb_client.embed_text(query)
        recall = store.search(query_emb, n_results=min(top_k * 4, 20))
        
        # 准备文档
        documents = [r['content'][:800] for r in recall]
        
        # Step 2: 尝试 Rerank
        rerank_client = QwenRerankClient()
        reranked = rerank_client.rerank(query, documents, top_n=top_k)
        
        # 如果 Rerank 失败，使用召回结果
        if reranked and len(reranked) > 0:
            results = []
            for item in reranked:
                idx = item.get('index', -1)
                if 0 <= idx < len(recall):
                    r = recall[idx]
                    results.append({
                        "content": r['content'],
                        "source": r['metadata'].get('file_name', '')[:30] if r.get('metadata') else "",
                        "clause": "",
                        "regulation_level": r['metadata'].get('regulation_level', '') if r.get('metadata') else "",
                        "score": round(item['score'], 4)
                    })
        else:
            # 回退到向量召回结果
            results = []
            for r in recall[:top_k]:
                results.append({
                    "content": r['content'],
                    "source": r['metadata'].get('file_name', '')[:30] if r.get('metadata') else "",
                    "clause": "",
                    "regulation_level": r['metadata'].get('regulation_level', '') if r.get('metadata') else "",
                    "score": round(r['score'], 4)
                })
        
        return {
            "results": results,
            "error": None,
            "query": query,
            "count": len(results),
            "method": "rerank" if reranked and len(reranked) > 0 else "recall"
        }
        
    except Exception as e:
        return {
            "results": [],
            "error": str(e),
            "query": query,
            "count": 0,
            "method": "error"
        }


if __name__ == "__main__":
    # 命令行测试
    if len(sys.argv) < 2:
        print("用法: python handler.py <查询内容> [top_k]")
        sys.exit(1)
    
    query = sys.argv[1]
    top_k = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    
    result = run(query, top_k)
    print(json.dumps(result, ensure_ascii=False, indent=2))
```

### schema.json

```json
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "description": "检索查询内容，如法规名称、条款关键词"
    },
    "top_k": {
      "type": "number",
      "description": "返回结果数量",
      "default": 5
    }
  },
  "required": ["query"],
  "result": {
    "type": "object",
    "properties": {
      "results": {
        "type": "array",
        "description": 向量检索返回的原文结果",
        "items": {
          "type": "object",
          "properties": {
            "content": {
              "type": "string",
              "description": "原文内容"
            },
            "source": {
              "type": "string",
              "description": "文件来源"
            },
            "clause": {
              "type": "string",
              "description": "条款编号"
            },
            "regulation_level": {
              "type": "string",
              "description": "法规级别"
            },
            "score": {
              "type": "number",
              "description": "相似度分数"
            }
          }
        }
      },
      "error": {
        "type": "string",
        "description": "错误信息"
      },
      "query": {
        "type": "string",
        "description": "原始查询"
      },
      "count": {
        "type": "number",
        "description": "结果数量"
      },
      "method": {
        "type": "string",
        "description": "检索方法：rerank 或 recall"
      }
    }
  }
}
```

### skill.yaml

```yaml
name: rag-search
display_name: RAG Search
version: 0.1.0
description: Minimal RAG search skill for querying local vector knowledge base. Returns original text with citations for occupational health regulations.
entry: handler.py
tags:
  - rag
  - search
  - knowledge-base
  - 职业卫生
inputs:
  query:
    type: string
    description: 检索查询内容，如法规名称、条款关键词
    required: true
  top_k:
    type: number
    description: 返回结果数量
    default: 5
outputs:
  results:
    type: array
    description: 向量检索返回的原文结果
  error:
    type: string
    description: 错误信息
```

