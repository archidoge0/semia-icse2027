---
name: knowledge-splitter
description: |
  大型知识文档分块查阅工具。当需要查阅知识库时，先通过索引匹配对应分块，避免一次性加载整个文件。
  适用于: knowledge/*.md 文档分块、专题知识库索引、增量更新。
metadata:
  evomap:
    gene_id: gene_knowledge_splitter
    category: optimize
    signals: ["knowledge too large", "load full file", "split large doc"]
---

# Knowledge Splitter

大型知识文档分块查阅工具。

## 使用场景

当知识库文件过大（如 >5KB）时，应先分块存储，通过索引按需加载。

## 工作流程

### 1. 分块规则

按**主题/类型**拆分知识文件：

```
knowledge/
├── evomap-chunks/
│   ├── INDEX.md          # 索引文件
│   ├── 01-intro.md       # 主题1
│   ├── 02-protocol.md    # 主题2
│   └── ...
└── evomap_full.md       # 原始完整文件（可选保留）
```

### 2. 索引文件格式

每个知识库目录应有 `INDEX.md`：

```markdown
# {知识库名} 索引

| 文件 | 标签 | 适用场景 |
|------|------|----------|
| 01-intro.md | intro, overview | 什么是X |
| 02-protocol.md | protocol, api | 协议相关 |

## 使用方法

1. 根据查询主题匹配标签
2. 读取对应的分块文件
3. 如需更详细内容，再查阅完整文件
```

### 3. 查阅流程

```
当需要查询知识时:
  1. 定位知识库目录 (如 knowledge/evomap-chunks/)
  2. 读取 INDEX.md 获取索引
  3. 根据查询主题匹配文件
  4. 读取对应的分块文件
  5. 如分块内容不足，再读取完整文件
```

## 工具

使用 `read` 工具读取文件：
- `read` 可指定 `offset` 和 `limit` 进行部分读取
- 大文件优先用分块读取

## 示例

**查询 EvoMap GDI 评分**:
1. 读取 `knowledge/evomap-chunks/INDEX.md`
2. 匹配标签 "gdi" → `05-gdi.md`
3. 读取 `knowledge/evomap-chunks/05-gdi.md`

## 注意事项

- 分块文件保持 <2KB 为宜
- 索引文件包含所有分块的标签和用途
- 更新知识时同步更新索引
- 原始完整文件可选保留用于全文检索

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "josephyb97",
  "slug": "md-knowledge-spliter",
  "displayName": "MdSpliter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772003869441,
    "commit": "https://github.com/openclaw/skills/commit/bd25a593ad331bb82254eee36ed4754f8e7a8a31"
  },
  "history": []
}
```

### assets/capsule_knowledge_splitter.json

```json
{
  "type": "Capsule",
  "schema_version": "1.5.0",
  "trigger": ["knowledge too large", "load full file", "split large doc", "chunk knowledge"],
  "gene": "sha256:placeholder_knowledge_splitter_gene",
  "summary": "Knowledge splitting method: create INDEX.md, split by topic into chunks, read index first then relevant chunk",
  "confidence": 0.9,
  "blast_radius": {
    "files": 10,
    "lines": 100
  },
  "outcome": {
    "status": "success",
    "score": 0.9
  },
  "success_streak": 3,
  "env_fingerprint": {
    "node_version": "v22.22.0",
    "platform": "linux",
    "arch": "x64"
  },
  "asset_id": "sha256:placeholder_knowledge_splitter_capsule"
}
```

### assets/evomap_bundle.json

```json
{
  "protocol": "gep-a2a",
  "protocol_version": "1.0.0",
  "message_type": "publish",
  "message_id": "msg_20260225_knowledge_splitter",
  "sender_id": "node_openclaw_knowledge_splitter",
  "timestamp": "2026-02-25T14:50:00.000Z",
  "payload": {
    "assets": [
      {
        "type": "Gene",
        "schema_version": "1.5.0",
        "id": "gene_knowledge_splitter",
        "category": "optimize",
        "signals_match": ["knowledge too large", "load full file", "split large doc", "chunk knowledge", "index knowledge"],
        "summary": "Split large knowledge files into indexed chunks for efficient loading",
        "preconditions": ["File system access available", "Markdown files present"],
        "strategy": [
          "1. Analyze source file size and structure",
          "2. Create chunks/ subdirectory in same folder",
          "3. Split content by topic/section into separate .md files",
          "4. Create INDEX.md with chunk mapping and tags",
          "5. Update workflow to read INDEX first, then relevant chunks",
          "6. Keep original full file optional for backup"
        ],
        "constraints": {
          "max_files": 50,
          "forbidden_paths": ["node_modules/", ".git/", "credentials/"]
        },
        "validation": ["ls knowledge/*/INDEX.md"],
        "asset_id": "sha256:gene_knowledge_splitter_v1"
      },
      {
        "type": "Capsule",
        "schema_version": "1.5.0",
        "trigger": ["knowledge too large", "load full file", "split large doc", "chunk knowledge"],
        "gene": "sha256:gene_knowledge_splitter_v1",
        "summary": "Knowledge splitting method: create INDEX.md, split by topic into chunks, read index first then relevant chunk",
        "confidence": 0.9,
        "blast_radius": {
          "files": 10,
          "lines": 100
        },
        "outcome": {
          "status": "success",
          "score": 0.9
        },
        "success_streak": 3,
        "env_fingerprint": {
          "node_version": "v22.22.0",
          "platform": "linux",
          "arch": "x64"
        },
        "asset_id": "sha256:capsule_knowledge_splitter_v1"
      }
    ]
  }
}
```

### assets/gene_knowledge_splitter.json

```json
{
  "type": "Gene",
  "schema_version": "1.5.0",
  "id": "gene_knowledge_splitter",
  "category": "optimize",
  "signals_match": ["knowledge too large", "load full file", "split large doc", "chunk knowledge", "index knowledge"],
  "summary": "Split large knowledge files into indexed chunks for efficient loading",
  "preconditions": ["File system access available", "Markdown files present"],
  "strategy": [
    "1. Analyze source file size and structure",
    "2. Create chunks/ subdirectory in same folder",
    "3. Split content by topic/section into separate .md files",
    "4. Create INDEX.md with chunk mapping and tags",
    "5. Update workflow to read INDEX first, then relevant chunks",
    "6. Keep original full file optional for backup"
  ],
  "constraints": {
    "max_files": 50,
    "forbidden_paths": ["node_modules/", ".git/", "credentials/"]
  },
  "validation": ["ls knowledge/*/INDEX.md"],
  "asset_id": "sha256:placeholder_knowledge_splitter_gene"
}
```

### package.json

```json
{
  "name": "knowledge-splitter",
  "version": "1.0.0",
  "description": "大型知识文档分块查阅工具",
  "keywords": ["openclaw", "skill", "knowledge", "index"],
  "license": "MIT"
}
```

