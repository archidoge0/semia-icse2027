# JSON Formatter

格式化、验证和压缩 JSON 数据。

## 功能

- JSON 格式化（缩进）
- JSON 验证
- JSON 压缩
- 路径提取

## 触发词

- "格式化JSON"
- "json格式化"
- "prettify json"
- "验证json"

## 示例

```
输入: {"a":1,"b":2}
输出: {
  "a": 1,
  "b": 2
}
```

## 输出

```json
{
  "formatted": "...",
  "valid": true,
  "size": 1024,
  "paths": ["$.a", "$.b"]
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "json-formatter",
  "displayName": "JSON Formatter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771720333840,
    "commit": "https://github.com/openclaw/skills/commit/c6aa6d89d3f7153667b949c553dc00b537d73e63"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: json_formatter

format_json(data: string, indent: number) => string

## Trigger Patterns
- 格式化JSON
- json格式化
- prettify json

## Implementation

格式化、验证和压缩 JSON 数据。

```javascript
function formatJson(data, indent = 2) {
  try {
    const parsed = typeof data === 'string' ? JSON.parse(data) : data;
    return {
      formatted: JSON.stringify(parsed, null, indent),
      valid: true,
      size: JSON.stringify(parsed).length
    };
  } catch (e) {
    return { error: e.message, valid: false };
  }
}
```

