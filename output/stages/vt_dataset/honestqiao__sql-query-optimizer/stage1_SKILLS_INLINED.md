# SQL Query Optimizer

分析并优化 SQL 查询，提升数据库性能。

## 功能

- 查询性能分析
- 索引建议
- 执行计划解读
- SQL 优化建议

## 触发词

- "SQL优化"
- "查询优化"
- "sql optimization"
- "慢查询"

## 检测问题

```sql
-- 检测 SELECT * 问题
SELECT * FROM users WHERE id = 1;

-- 检测缺少 LIMIT
SELECT name FROM users;

-- 检测前导通配符
SELECT * FROM users WHERE name LIKE '%john%';
```

## 优化建议

1. 避免 SELECT *，只查询需要的列
2. 添加 WHERE 条件和 LIMIT
3. 避免 LIKE 前导通配符
4. 使用索引列
5. 避免嵌套子查询
6. 使用 EXPLAIN 分析执行计划

## 输出示例

```json
{
  "original": "SELECT * FROM users WHERE name LIKE '%john%'",
  "suggestions": [
    "避免使用 SELECT *，只查询需要的列",
    "避免 LIKE 前导通配符",
    "添加 LIMIT 限制返回数量"
  ],
  "optimized": "SELECT id, name FROM users WHERE name LIKE '%john%' LIMIT 100"
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "sql-query-optimizer",
  "displayName": "SQL Query Optimizer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771733285741,
    "commit": "https://github.com/openclaw/skills/commit/e96ff4a7b3a67551dab86ccdd88736127207ed43"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: sql_query_optimizer

optimize_sql(query: string, db_type: string) => object

## Trigger Patterns
- SQL优化
- 查询优化
- sql optimization

## Implementation

分析并优化 SQL 查询。

```javascript
function optimizeSql(query, dbType = 'mysql') {
  const suggestions = [];
  
  // 检测常见问题
  if (query.toLowerCase().includes('select *')) {
    suggestions.push('避免使用 SELECT *，只查询需要的列');
  }
  
  if (!query.toLowerCase().includes('where') && !query.toLowerCase().includes('limit')) {
    suggestions.push('建议添加 WHERE 条件和 LIMIT');
  }
  
  if (query.toLowerCase().includes('like \'%')) {
    suggestions.push('避免 LIKE \'%xxx\' 前导通配符');
  }
  
  return {
    original: query,
    suggestions,
    optimized: applySuggestions(query, suggestions)
  };
}
```

