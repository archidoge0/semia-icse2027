# Data Format Converter

在不同数据格式间转换：CSV、JSON、XML、YAML、TOML 等。

## 功能

- CSV ↔ JSON 转换
- JSON ↔ YAML 转换
- XML ↔ JSON 转换
- TOML ↔ JSON 转换
- 批量转换

## 触发词

- "格式转换"
- "格式互转"
- "convert format"
- "csv to json"

## 支持格式

| 输入 | 输出 |
|------|------|
| CSV | JSON |
| JSON | YAML |
| YAML | JSON |
| XML | JSON |
| TOML | JSON |

## 示例

```
输入 (CSV):
name,age
John,30
Jane,25

输出 (JSON):
[
  {"name": "John", "age": "30"},
  {"name": "Jane", "age": "25"}
]
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "data-format-converter",
  "displayName": "Data Format Converter",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771733345116,
    "commit": "https://github.com/openclaw/skills/commit/4a982979b3d8e797334ba8fd1b48c79e80761b34"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: data_format_converter

convert_format(data: string, from: string, to: string) => string

## Trigger Patterns
- 格式转换
- 格式互转
- convert format
- csv to json

## Implementation

在不同数据格式间转换：CSV、JSON、XML、YAML、TOML 等。

```javascript
function convertFormat(data, from, to) {
  const converters = {
    'csv->json': (csv) => {
      const lines = csv.split('\n');
      const headers = lines[0].split(',');
      return JSON.stringify(lines.slice(1).map(line => 
        Object.fromEntries(line.split(',').map((v, i) => [headers[i], v]))
      ), null, 2);
    },
    'json->yaml': (json) => {
      const obj = typeof json === 'string' ? JSON.parse(json) : json;
      return Object.entries(obj).map(([k, v]) => `${k}: ${JSON.stringify(v)}`).join('\n');
    },
    'yaml->json': (yaml) => JSON.stringify(parseYaml(yaml), null, 2),
    'xml->json': (xml) => JSON.stringify(parseXml(xml), null, 2)
  };
  
  const key = `${from}->${to}`;
  return converters[key]?.(data) || `Unsupported conversion: ${key}`;
}
```

