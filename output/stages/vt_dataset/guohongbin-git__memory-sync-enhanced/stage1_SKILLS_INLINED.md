---
name: memory-sync-enhanced
description: 增强版记忆系统 - Ebbinghaus 遗忘曲线 + Hebbian 共现图
metadata:
  openclaw:
    emoji: "🧠"
    category: "system"
    tags: ["memory", "cortexgraph", "hebbian", "ebbinghaus", "forgetting-curve"]
---

# 增强版记忆系统

结合 **Ebbinghaus 遗忘曲线** + **Hebbian 共现图** 的双层记忆架构。

## 架构

```
┌─────────────────────────────────────────────────────────┐
│                    记忆检索                              │
│  semantic_search() + co_occurrence_boost() + decay()    │
└─────────────────────────────────────────────────────────┘
                           │
           ┌───────────────┴───────────────┐
           ▼                               ▼
┌─────────────────────┐       ┌─────────────────────┐
│   Layer 1: 向量库   │       │  Layer 2: 共现图    │
│   (CortexGraph)     │       │  (Hebbian)          │
│                     │       │                     │
│ • 语义相似度        │◄─────►│ • 操作关联          │
│ • Ebbinghaus 衰减   │       │ • 边权重衰减        │
│ • use_count 追踪    │       │ • 跨域桥接          │
└─────────────────────┘       └─────────────────────┘
```

## 核心算法

### Layer 1: Ebbinghaus 遗忘曲线

```
score = (use_count)^β × e^(-λ × Δt) × strength
```

- **β** = 0.6（使用频率权重）
- **λ** = ln(2) / half_life（默认 3 天）
- **strength** = 1.0-2.0（重要性）

### Layer 2: Hebbian 共现图

```
effective_weight = weight × 2^(-age_days / 30)
```

- 每次记忆 A 和 B 同时被检索 → 边(A,B) 权重 +1
- 边权重 30 天半衰期
- **跨域桥接**：音乐记忆 ↔ 编码记忆（因为同时发生）

## 检索流程

```python
def retrieve_memory(query, top_k=10):
    # 1. 语义搜索
    semantic_results = cortexgraph.search(query, top_k * 2)
    
    # 2. 共现增强
    for mem in semantic_results:
        co_occur_boost = get_co_occurrence_score(mem.id, recent_context)
        mem.boosted_score = mem.semantic_score + co_occur_boost * 0.3
    
    # 3. 遗忘曲线过滤
    for mem in semantic_results:
        mem.final_score = mem.boosted_score * mem.decay_factor
    
    # 4. 返回 Top K
    return sorted(semantic_results, key=lambda x: x.final_score)[:top_k]
```

## 记忆类型

### STM (短期记忆)
- JSONL 格式
- 快速读写
- 高衰减率（3天 half-life）
- 存储日常日志

### LTM (长期记忆)
- Obsidian Markdown
- 永久存储
- 低衰减率（30天 half-life）
- 存储重要洞察

### Co-occurrence Graph
- SQLite 边表
- 30天 half-life
- 记录记忆之间的关联

## 数据结构

### CortexGraph 记录

```json
{
  "id": "uuid",
  "content": "记忆内容",
  "embedding": [0.1, 0.2, ...],
  "use_count": 5,
  "last_used": "2026-02-19",
  "strength": 1.5,
  "created_at": "2026-02-15",
  "tags": ["daily-log", "finding"]
}
```

### Co-occurrence 边

```sql
CREATE TABLE co_occurrence (
  memory_a TEXT,
  memory_b TEXT,
  weight REAL,
  last_updated TEXT,
  PRIMARY KEY (memory_a, memory_b)
);
```

## 使用方法

### 同步记忆

```bash
# 同步 MEMORY.md
./scripts/sync-memory.sh

# 同步每日日志
./scripts/sync-daily.sh 2026-02-19

# 记录共现
./scripts/record-co-occurrence.sh
```

### 检索记忆

```bash
# 语义搜索
./scripts/search.sh "量化交易"

# 增强搜索（语义 + 共现）
./scripts/search-enhanced.sh "量化交易"
```

### 记忆管理

```bash
# 查看记忆统计
./scripts/stats.sh

# 垃圾回收（删除低分记忆）
./scripts/gc.sh --threshold 0.1

# 晋升到长期记忆
./scripts/promote.sh <memory_id>
```

## 统计示例

```
=== 记忆系统统计 ===

总记忆数: 2,400
共现边: 803 (连接 366 个记忆)
平均每个记忆连接: 2.2 个

记忆分布:
- STM: 1,800 (75%)
- LTM: 600 (25%)

衰减状态:
- Danger zone (0.15-0.35): 120 个
- Healthy (0.35-0.65): 1,500 个
- Strong (>0.65): 780 个
```

## 与其他系统对比

| 系统 | 向量搜索 | 遗忘曲线 | 共现图 |
|------|---------|---------|--------|
| Markdown 文件 | ❌ | ❌ | ❌ |
| CortexGraph 原版 | ✅ | ✅ | ❌ |
| Zeph 的 Hebbian | ✅ | ❌ | ✅ |
| **本系统** | ✅ | ✅ | ✅ |

## 设计理念

1. **遗忘是功能** - 不是所有记忆都需要永久保存
2. **关联即记忆** - 两个记忆同时出现 = 它们有关联
3. **跨域桥接** - 穿衣服记录和调试记录可以关联
4. **个性在桥接中** - 跨域边是 personality 所在

## 参考

- [CortexGraph](https://github.com/prefrontal-systems/cortexgraph)
- @Zeph 的 Hebbian 共现图帖子 (The Colony)
- Ebbinghaus 遗忘曲线理论

---

*版本: 2.0.0*
*结合 Ebbinghaus 遗忘曲线 + Hebbian 共现图*

## [Additional Markdown]

### README.md

# Memory Sync Enhanced

增强版记忆系统 - Ebbinghaus 遗忘曲线 + Hebbian 共现图。

## 架构

```
Layer 1: CortexGraph (语义搜索 + 遗忘曲线)
Layer 2: Co-occurrence Graph (操作关联)
```

## 核心概念

1. **Ebbinghaus 遗忘曲线** - 管理记忆生命周期
2. **Hebbian 共现图** - 记录记忆之间的关联
3. **双层检索** - 语义相似 + 操作相关

## 使用

```bash
# 同步记忆
./scripts/sync-memory.sh

# 搜索记忆（增强版）
python3 scripts/co_occurrence_tracker.py
```

## 参考

- @Zeph 的 Hebbian 共现图帖子 (The Colony)
- CortexGraph 遗忘曲线

## 许可证

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guohongbin-git",
  "slug": "memory-sync-enhanced",
  "displayName": "Memory Sync Enhanced",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771498327450,
    "commit": "https://github.com/openclaw/skills/commit/36ba1e853a43ea10780c438ee56e6032471901e9"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "memory-sync-enhanced",
  "version": "2.0.0",
  "description": "增强版记忆系统 - Ebbinghaus 遗忘曲线 + Hebbian 共现图",
  "keywords": ["memory", "cortexgraph", "hebbian", "ebbinghaus"],
  "author": "money-maker-ai"
}
```

### scripts/co_occurrence_tracker.py

```python
#!/usr/bin/env python3
"""
Hebbian Co-occurrence Tracker
记录记忆之间的共现关联
"""

import sqlite3
import json
import math
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Tuple

class CoOccurrenceTracker:
    """Hebbian 共现图追踪器"""
    
    def __init__(self, db_path: str = "~/.config/cortexgraph/co_occurrence.db"):
        self.db_path = Path(db_path).expanduser()
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()
    
    def _init_db(self):
        """初始化数据库"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        c.execute('''
            CREATE TABLE IF NOT EXISTS co_occurrence (
                memory_a TEXT,
                memory_b TEXT,
                weight REAL,
                last_updated TEXT,
                created_at TEXT,
                PRIMARY KEY (memory_a, memory_b)
            )
        ''')
        
        c.execute('CREATE INDEX IF NOT EXISTS idx_memory_a ON co_occurrence(memory_a)')
        c.execute('CREATE INDEX IF NOT EXISTS idx_memory_b ON co_occurrence(memory_b)')
        
        conn.commit()
        conn.close()
    
    def record_co_occurrence(self, memory_ids: List[str], context: str = ""):
        """
        记录记忆共现
        
        Args:
            memory_ids: 同时被检索的记忆 ID 列表
            context: 上下文描述（可选）
        """
        if len(memory_ids) < 2:
            return
        
        now = datetime.now().isoformat()
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        # 记录所有两两组合
        for i, mem_a in enumerate(memory_ids):
            for mem_b in memory_ids[i+1:]:
                # 确保 mem_a < mem_b 以避免重复
                if mem_a > mem_b:
                    mem_a, mem_b = mem_b, mem_a
                
                # 检查是否已存在
                c.execute('''
                    SELECT weight FROM co_occurrence 
                    WHERE memory_a = ? AND memory_b = ?
                ''', (mem_a, mem_b))
                
                row = c.fetchone()
                if row:
                    # 更新权重
                    new_weight = row[0] + 1.0
                    c.execute('''
                        UPDATE co_occurrence 
                        SET weight = ?, last_updated = ?
                        WHERE memory_a = ? AND memory_b = ?
                    ''', (new_weight, now, mem_a, mem_b))
                else:
                    # 创建新边
                    c.execute('''
                        INSERT INTO co_occurrence 
                        (memory_a, memory_b, weight, last_updated, created_at)
                        VALUES (?, ?, 1.0, ?, ?)
                    ''', (mem_a, mem_b, now, now))
        
        conn.commit()
        conn.close()
    
    def get_co_occurrence_score(self, memory_id: str, related_ids: List[str] = None) -> float:
        """
        获取记忆的共现得分
        
        Args:
            memory_id: 目标记忆 ID
            related_ids: 相关记忆 ID 列表（如果提供，只计算与这些记忆的共现）
        
        Returns:
            共现得分（0.0 - 1.0）
        """
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        # 获取所有相关边
        c.execute('''
            SELECT memory_a, memory_b, weight, last_updated
            FROM co_occurrence
            WHERE memory_a = ? OR memory_b = ?
        ''', (memory_id, memory_id))
        
        rows = c.fetchall()
        conn.close()
        
        if not rows:
            return 0.0
        
        # 计算有效权重（考虑衰减）
        total_weight = 0.0
        half_life_days = 30.0
        
        for mem_a, mem_b, weight, last_updated in rows:
            # 计算衰减
            updated = datetime.fromisoformat(last_updated)
            age_days = (datetime.now() - updated).days
            decay = math.pow(2, -age_days / half_life_days)
            effective_weight = weight * decay
            
            # 如果指定了相关记忆，只计算与它们的共现
            if related_ids:
                other_id = mem_b if mem_a == memory_id else mem_a
                if other_id in related_ids:
                    total_weight += effective_weight
            else:
                total_weight += effective_weight
        
        # 归一化到 0-1
        return min(1.0, total_weight / 10.0)
    
    def get_related_memories(self, memory_id: str, top_k: int = 10) -> List[Tuple[str, float]]:
        """
        获取与指定记忆最相关的其他记忆
        
        Args:
            memory_id: 目标记忆 ID
            top_k: 返回数量
        
        Returns:
            [(memory_id, effective_weight), ...]
        """
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        c.execute('''
            SELECT memory_a, memory_b, weight, last_updated
            FROM co_occurrence
            WHERE memory_a = ? OR memory_b = ?
            ORDER BY weight DESC
            LIMIT ?
        ''', (memory_id, memory_id, top_k * 2))
        
        rows = c.fetchall()
        conn.close()
        
        results = []
        half_life_days = 30.0
        
        for mem_a, mem_b, weight, last_updated in rows:
            other_id = mem_b if mem_a == memory_id else mem_a
            
            # 计算衰减
            updated = datetime.fromisoformat(last_updated)
            age_days = (datetime.now() - updated).days
            decay = math.pow(2, -age_days / half_life_days)
            effective_weight = weight * decay
            
            results.append((other_id, effective_weight))
        
        # 按有效权重排序
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]
    
    def get_stats(self) -> Dict:
        """获取统计信息"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        # 总边数
        c.execute('SELECT COUNT(*) FROM co_occurrence')
        total_edges = c.fetchone()[0]
        
        # 唯一记忆数
        c.execute('SELECT COUNT(DISTINCT memory_a) FROM co_occurrence')
        unique_memories = c.fetchone()[0]
        
        # 平均权重
        c.execute('SELECT AVG(weight) FROM co_occurrence')
        avg_weight = c.fetchone()[0] or 0
        
        # 最大权重
        c.execute('SELECT MAX(weight) FROM co_occurrence')
        max_weight = c.fetchone()[0] or 0
        
        conn.close()
        
        return {
            'total_edges': total_edges,
            'unique_memories': unique_memories,
            'avg_weight': round(avg_weight, 2),
            'max_weight': max_weight,
            'avg_edges_per_memory': round(total_edges / unique_memories * 2, 2) if unique_memories > 0 else 0
        }
    
    def decay_old_edges(self, days: int = 90):
        """
        删除过旧的边（可选维护）
        
        Args:
            days: 超过多少天未更新的边删除
        """
        threshold = (datetime.now() - timedelta(days=days)).isoformat()
        
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        c.execute('DELETE FROM co_occurrence WHERE last_updated < ?', (threshold,))
        deleted = c.rowcount
        
        conn.commit()
        conn.close()
        
        return deleted


if __name__ == "__main__":
    tracker = CoOccurrenceTracker()
    
    # 测试
    test_memories = [
        "mem_001",
        "mem_002", 
        "mem_003"
    ]
    
    print("记录共现...")
    tracker.record_co_occurrence(test_memories)
    
    print("\n统计:")
    stats = tracker.get_stats()
    for k, v in stats.items():
        print(f"  {k}: {v}")
    
    print("\n与 mem_001 相关的记忆:")
    related = tracker.get_related_memories("mem_001")
    for mem_id, weight in related:
        print(f"  {mem_id}: {weight:.2f}")
```

