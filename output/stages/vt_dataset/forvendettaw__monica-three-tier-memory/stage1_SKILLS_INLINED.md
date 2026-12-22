---
name: memory-manager
description: 三级记忆管理系统 (Three-Tier Memory Management)。用于管理 AI 代理的短期、中期、长期记忆。包括：(1) 滑动窗口式短期记忆，(2) 自动摘要生成中期记忆，(3) 向量检索长期记忆 (RAG)。当需要管理对话历史、优化上下文、构建个人知识库、或实现记忆持久化时使用此 Skill。
---

# Memory Manager Skill

管理 AI 代理的三级记忆系统：短期（滑动窗口）、中期（自动摘要）、长期（向量检索）。

## 快速开始

```bash
# 初始化记忆系统
python3 scripts/memory_manager.py init

# 添加短期记忆
python3 scripts/memory_manager.py add --type short --content "用户喜欢黑色"

# 查询记忆
python3 scripts/memory_manager.py search "用户的偏好"
```

## 架构概览

| 层级 | 存储位置 | 触发条件 | 用途 |
|------|----------|----------|------|
| 短期 | `memory/sliding-window.json` | 实时 | 保持当前对话连贯 |
| 中期 | `memory/summaries/` | Token 阈值 | 压缩历史，保留大意 |
| 长期 | `memory/vector-store/` | 语义检索 | 永久记忆，RAG |

## 核心功能

### 1. 短期记忆：滑动窗口

- 配置：`config/window_size`（默认 10 条）
- 逻辑：FIFO 队列，超出则丢弃最旧消息
- 文件：`memory/sliding-window.json`

### 2. 中期记忆：自动摘要

- 触发：当前 token > `config/summary_threshold`（默认 4000）
- 模型：使用廉价模型（如 GPT-3.5-Haiku）
- 输出：`memory/summaries/YYYY-MM-DD.json`

### 3. 长期记忆：向量检索

- 后端：ChromaDB（本地向量库）
- 存：对话结束/摘要生成后自动向量化存储
- 取：每次查询前先检索相关记忆

## 配置文件

创建 `memory/config.yaml`：

```yaml
memory:
  short_term:
    enabled: true
    window_size: 10
    max_tokens: 2000

  medium_term:
    enabled: true
    summary_threshold: 4000
    summary_model: "glm-4-flash"  # 或 gpt-3.5-turbo

  long_term:
    enabled: true
    backend: "chromadb"
    top_k: 3
    min_relevance: 0.7
```

## 使用场景

- **新对话开始**：先 `search` 长期记忆，注入相关上下文
- **对话中**：自动管理短期/中期记忆，超阈值自动摘要
- **对话结束**：将重要信息存入长期记忆

## 详细用法

See [REFERENCES.md](references/references.md) for complete command reference.

## [Additional Markdown]

### references/references.md

# Memory Manager - 详细命令参考

## 命令总览

| 命令 | 说明 | 示例 |
|------|------|------|
| `init` | 初始化记忆系统 | `python3 memory_manager.py init` |
| `add` | 添加记忆 | `python3 memory_manager.py add --type short --content "内容"` |
| `search` | 搜索长期记忆 | `python3 memory_manager.py search "查询"` |
| `summary` | 手动触发摘要 | `python3 memory_manager.py summary` |
| `status` | 查看状态 | `python3 memory_manager.py status` |
| `window` | 查看短期窗口 | `python3 memory_manager.py window` |

## add 命令详情

### 添加短期记忆
```bash
python3 memory_manager.py add --type short --content "用户喜欢黑色高定"
```

### 添加中期记忆
```bash
python3 memory_manager.py add --type medium --content "今天讨论了项目架构"
```

### 添加长期记忆
```bash
python3 memory_manager.py add --type long --content "用户的名字是 Lei Zong"
```

## search 命令详情

```bash
# 基础搜索
python3 memory_manager.py search "用户的偏好"

# 指定返回数量
python3 memory_manager.py search "项目进度" --top-k 5
```

## 配置文件详解

`memory/config.yaml`:

```yaml
memory:
  short_term:
    enabled: true           # 是否启用
    window_size: 10         # 滑动窗口大小
    max_tokens: 2000        # 最大 token 数

  medium_term:
    enabled: true           # 是否启用
    summary_threshold: 4000  # 触发摘要的 token 阈值
    summary_model: "glm-4-flash"  # 摘要模型

  long_term:
    enabled: true           # 是否启用
    backend: "chromadb"     # 向量库后端
    top_k: 3                # 检索返回数量
    min_relevance: 0.7      # 最小相似度
```

## 集成到 OpenClaw

在 Skill 中调用：

```python
import subprocess

# 添加短期记忆
subprocess.run([
    'python3', 
    'skills/memory-manager/scripts/memory_manager.py',
    'add', '--type', 'short', '--content', user_message
])

# 搜索记忆
result = subprocess.run([
    'python3',
    'skills/memory-manager/scripts/memory_manager.py',
    'search', user_query,
    '--top-k', '3'
], capture_output=True, text=True)
```

## 数据结构

### sliding-window.json
```json
{
  "messages": [
    {"content": "...", "timestamp": "2026-02-16T14:00:00", "metadata": {}}
  ],
  "updated_at": "2026-02-16T14:30:00"
}
```

### summaries/YYYY-MM-DD.json
```json
{
  "date": "2026-02-16",
  "summaries": [
    {"content": "...", "type": "auto-summary", "timestamp": "..."}
  ]
}
```

### Vector Store (ChromaDB)
- Collection: `memory`
- Document: 原始文本
- Metadata: timestamp, tags, source


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "forvendettaw",
  "slug": "monica-three-tier-memory",
  "displayName": "Three Tier Memory",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771225406367,
    "commit": "https://github.com/openclaw/skills/commit/da12b0638bea8bd1468e336a5d444b03b44f2f96"
  },
  "history": []
}
```

### scripts/memory_manager.py

```python
#!/usr/bin/env python3
"""
Memory Manager - 三级记忆管理系统
Three-Tier Memory Management System

Usage:
    python3 memory_manager.py init                    # 初始化记忆系统
    python3 memory_manager.py add --type short --content "内容"   # 添加短期记忆
    python3 memory_manager.py add --type medium --content "内容"  # 添加中期记忆
    python3 memory_manager.py add --type long --content "内容"   # 添加长期记忆
    python3 memory_manager.py search "查询内容"       # 搜索长期记忆
    python3 memory_manager.py summary                # 手动触发摘要
    python3 memory_manager.py status                 # 查看记忆状态
    python3 memory_manager.py window                  # 查看短期记忆窗口
"""

import os
import sys
import json
import argparse
from datetime import datetime
from pathlib import Path

# 配置路径
WORKSPACE_DIR = Path(os.environ.get('WORKSPACE_DIR', '/Users/scott/.openclaw/workspace'))
MEMORY_DIR = WORKSPACE_DIR / 'memory'
CONFIG_FILE = MEMORY_DIR / 'config.yaml'
SLIDING_WINDOW_FILE = MEMORY_DIR / 'sliding-window.json'
SUMMARIES_DIR = MEMORY_DIR / 'summaries'
VECTOR_STORE_DIR = MEMORY_DIR / 'vector-store'

# 默认配置
DEFAULT_CONFIG = {
    'memory': {
        'short_term': {
            'enabled': True,
            'window_size': 10,
            'max_tokens': 2000
        },
        'medium_term': {
            'enabled': True,
            'summary_threshold': 4000,
            'summary_model': 'glm-4-flash'
        },
        'long_term': {
            'enabled': True,
            'backend': 'chromadb',
            'top_k': 3,
            'min_relevance': 0.7
        }
    }
}


def ensure_dirs():
    """确保必要的目录存在"""
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    SUMMARIES_DIR.mkdir(parents=True, exist_ok=True)
    VECTOR_STORE_DIR.mkdir(parents=True, exist_ok=True)


def load_config() -> dict:
    """加载配置文件"""
    config_json = CONFIG_FILE.with_suffix('.json')
    if config_json.exists():
        with open(config_json, 'r') as f:
            return json.load(f)
    return DEFAULT_CONFIG


def save_config(config: dict):
    """保存配置文件"""
    # 使用 JSON 而非 YAML，减少依赖
    config_json = CONFIG_FILE.with_suffix('.json')
    with open(config_json, 'w') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    print(f"✓ 已保存配置: {config_json}")


def init_memory_system():
    """初始化记忆系统"""
    ensure_dirs()
    
    # 创建配置文件
    if not CONFIG_FILE.exists():
        save_config(DEFAULT_CONFIG)
        print(f"✓ 已创建配置文件: {CONFIG_FILE}")
    
    # 创建短期记忆文件
    if not SLIDING_WINDOW_FILE.exists():
        with open(SLIDING_WINDOW_FILE, 'w') as f:
            json.dump({'messages': [], 'updated_at': datetime.now().isoformat()}, f, indent=2, ensure_ascii=False)
        print(f"✓ 已创建短期记忆: {SLIDING_WINDOW_FILE}")
    
    print(f"✓ 记忆系统初始化完成")
    print(f"  短期记忆: {SLIDING_WINDOW_FILE}")
    print(f"  中期记忆: {SUMMARIES_DIR}")
    print(f"  长期记忆: {VECTOR_STORE_DIR}")
    return True


def add_short_term_memory(content: str, metadata: dict = None):
    """添加短期记忆（滑动窗口）"""
    config = load_config()
    window_size = config['memory']['short_term']['window_size']
    
    with open(SLIDING_WINDOW_FILE, 'r') as f:
        data = json.load(f)
    
    messages = data.get('messages', [])
    
    # 添加新消息
    new_message = {
        'content': content,
        'timestamp': datetime.now().isoformat(),
        'metadata': metadata or {}
    }
    messages.append(new_message)
    
    # 滑动窗口：保持最近 N 条
    if len(messages) > window_size:
        messages = messages[-window_size:]
    
    data['messages'] = messages
    data['updated_at'] = datetime.now().isoformat()
    
    with open(SLIDING_WINDOW_FILE, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"✓ 已添加短期记忆，当前窗口: {len(messages)}/{window_size}")
    return True


def get_short_term_memory() -> list:
    """获取短期记忆"""
    if not SLIDING_WINDOW_FILE.exists():
        return []
    with open(SLIDING_WINDOW_FILE, 'r') as f:
        data = json.load(f)
    return data.get('messages', [])


def add_medium_term_memory(content: str, summary_type: str = 'auto'):
    """添加中期记忆（摘要）"""
    date_str = datetime.now().strftime('%Y-%m-%d')
    summary_file = SUMMARIES_DIR / f'{date_str}.json'
    
    if summary_file.exists():
        with open(summary_file, 'r') as f:
            data = json.load(f)
    else:
        data = {'summaries': [], 'date': date_str}
    
    new_summary = {
        'content': content,
        'type': summary_type,
        'timestamp': datetime.now().isoformat()
    }
    data['summaries'].append(new_summary)
    
    with open(summary_file, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"✓ 已添加中期记忆: {summary_file}")
    return True


def get_medium_term_memory(days: int = 7) -> list:
    """获取中期记忆（最近 N 天）"""
    summaries = []
    cutoff = datetime.now().timestamp() - (days * 24 * 3600)
    
    for f in SUMMARIES_DIR.glob('*.json'):
        if f.stat().st_mtime > cutoff:
            with open(f, 'r') as fp:
                data = json.load(fp)
                summaries.extend(data.get('summaries', []))
    
    return summaries


def init_vector_store():
    """初始化向量存储"""
    try:
        import chromadb
        from chromadb.config import Settings
    except ImportError:
        print("✗ 需要安装 chromadb: pip install chromadb")
        return False
    
    client = chromadb.PersistentClient(path=str(VECTOR_STORE_DIR))
    
    # 创建或获取集合
    try:
        collection = client.get_collection("memory")
    except:
        collection = client.create_collection("memory", metadata={"description": "Long-term memory store"})
    
    return client, collection


def add_long_term_memory(content: str, metadata: dict = None):
    """添加长期记忆（向量存储）"""
    try:
        import chromadb
        from chromadb.config import Settings
    except ImportError:
        print("✗ 需要安装 chromadb: pip install chromadb")
        return False
    
    client = chromadb.PersistentClient(path=str(VECTOR_STORE_DIR))
    
    try:
        collection = client.get_collection("memory")
    except:
        collection = client.create_collection("memory")
    
    # 生成 ID
    memory_id = f"mem_{datetime.now().strftime('%Y%m%d_%H%M%S_%f')}"
    
    # 添加到向量库（这里用内容本身作为 metadata，实际生产环境需要 embedding）
    collection.add(
        documents=[content],
        ids=[memory_id],
        metadatas=[metadata or {'timestamp': datetime.now().isoformat()}]
    )
    
    print(f"✓ 已添加长期记忆: {memory_id}")
    return True


def search_long_term_memory(query: str, top_k: int = 3) -> list:
    """搜索长期记忆"""
    try:
        import chromadb
    except ImportError:
        print("✗ 需要安装 chromadb: pip install chromadb")
        return []
    
    client = chromadb.PersistentClient(path=str(VECTOR_STORE_DIR))
    
    try:
        collection = client.get_collection("memory")
    except:
        return []
    
    # 搜索
    results = collection.query(
        query_texts=[query],
        n_results=top_k
    )
    
    memories = []
    if results and results.get('documents'):
        for i, doc in enumerate(results['documents'][0]):
            memories.append({
                'content': doc,
                'id': results['ids'][0][i],
                'distance': results['distances'][0][i] if 'distances' in results else None
            })
    
    return memories


def generate_summary(messages: list) -> str:
    """
    生成摘要（调用 LLM）
    注意：这里需要接入实际的 LLM API
    """
    # TODO: 接入实际 LLM
    # 示例使用本地简单实现
    if not messages:
        return ""
    
    content_preview = "\n".join([m.get('content', '')[:100] for m in messages])
    summary = f"[自动摘要] {len(messages)} 条消息的总结。预览: {content_preview[:200]}..."
    
    return summary


def trigger_summary():
    """手动触发摘要"""
    config = load_config()
    
    if not config['memory']['medium_term']['enabled']:
        print("✗ 中期记忆未启用")
        return False
    
    # 获取短期记忆
    short_memories = get_short_term_memory()
    
    if not short_memories:
        print("没有需要摘要的短期记忆")
        return True
    
    # 生成摘要
    summary = generate_summary(short_memories)
    
    # 存储为中期记忆
    add_medium_term_memory(summary, 'auto-summary')
    
    # 清空短期记忆（可选）
    with open(SLIDING_WINDOW_FILE, 'w') as f:
        json.dump({'messages': [], 'updated_at': datetime.now().isoformat()}, f, indent=2, ensure_ascii=False)
    
    print(f"✓ 摘要生成完成，已归档 {len(short_memories)} 条短期记忆")
    return True


def show_status():
    """显示记忆状态"""
    config = load_config()
    
    print("\n=== 记忆系统状态 ===\n")
    
    # 短期记忆
    short_memories = get_short_term_memory()
    window_size = config['memory']['short_term']['window_size']
    print(f"📝 短期记忆: {len(short_memories)}/{window_size} 条")
    if short_memories:
        latest = short_memories[-1]
        print(f"   最新: {latest.get('content', '')[:50]}...")
    
    # 中期记忆
    medium_memories = get_medium_term_memory()
    print(f"\n📋 中期记忆: {len(medium_memories)} 条 (最近7天)")
    
    # 长期记忆
    try:
        import chromadb
        client = chromadb.PersistentClient(path=str(VECTOR_STORE_DIR))
        collection = client.get_collection("memory")
        long_count = collection.count()
        print(f"\n🧠 长期记忆: {long_count} 条")
    except:
        print(f"\n🧠 长期记忆: 0 条")
    
    print()
    return True


def show_window():
    """显示短期记忆窗口"""
    messages = get_short_term_memory()
    
    if not messages:
        print("短期记忆为空")
        return True
    
    print(f"\n=== 短期记忆窗口 ({len(messages)} 条) ===\n")
    for i, msg in enumerate(messages):
        content = msg.get('content', '')
        timestamp = msg.get('timestamp', '')
        preview = content[:80] + '...' if len(content) > 80 else content
        print(f"{i+1}. [{timestamp[:19]}] {preview}")
    
    print()
    return True


def main():
    parser = argparse.ArgumentParser(description='Memory Manager - 三级记忆管理系统')
    parser.add_argument('command', choices=['init', 'add', 'search', 'summary', 'status', 'window'],
                        help='命令')
    parser.add_argument('--type', choices=['short', 'medium', 'long'], default='short',
                        help='记忆类型')
    parser.add_argument('--content', '-c', type=str,
                        help='记忆内容')
    parser.add_argument('--query', '-q', type=str,
                        help='搜索查询')
    parser.add_argument('--top-k', type=int, default=3,
                        help='返回结果数量')
    parser.add_argument('--days', type=int, default=7,
                        help='查询天数（中期记忆）')
    
    args = parser.parse_args()
    
    ensure_dirs()
    
    if args.command == 'init':
        return init_memory_system()
    
    elif args.command == 'add':
        if not args.content:
            print("✗ 需要指定 --content")
            return False
        
        if args.type == 'short':
            return add_short_term_memory(args.content)
        elif args.type == 'medium':
            return add_medium_term_memory(args.content)
        elif args.type == 'long':
            return add_long_term_memory(args.content)
    
    elif args.command == 'search':
        if not args.query:
            print("✗ 需要指定 --query")
            return False
        
        results = search_long_term_memory(args.query, args.top_k)
        
        if not results:
            print("未找到相关记忆")
            return True
        
        print(f"\n=== 搜索结果 ({len(results)} 条) ===\n")
        for i, r in enumerate(results):
            dist_info = f" (相似度: {1-r['distance']:.2f})" if r.get('distance') else ""
            print(f"{i+1}.{dist_info}")
            print(f"   {r['content'][:200]}...")
            print()
        
        return True
    
    elif args.command == 'summary':
        return trigger_summary()
    
    elif args.command == 'status':
        return show_status()
    
    elif args.command == 'window':
        return show_window()
    
    return False


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
```

