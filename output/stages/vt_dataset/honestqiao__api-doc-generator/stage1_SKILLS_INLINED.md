# API Doc Generator

自动从代码生成 API 文档。

## 功能

- 分析代码中的函数/方法签名
- 自动提取参数和返回值类型
- 生成 OpenAPI/Swagger 格式文档
- 支持 Python、JavaScript、TypeScript、Go

## 触发词

- "生成API文档"
- "API文档"
- "生成接口文档"
- "openapi"
- "swagger"

## 示例

```
用户: 帮我把这个Python函数生成API文档
助手: (使用此skill生成OpenAPI文档)
```

## 输出格式

```json
{
  "openapi": "3.0.0",
  "info": { "title": "API", "version": "1.0.0" },
  "paths": {
    "/users": {
      "get": {
        "summary": "获取用户列表",
        "parameters": [...],
        "responses": { "200": {...} }
      }
    }
  }
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "honestqiao",
  "slug": "api-doc-generator",
  "displayName": "API Doc Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771715673848,
    "commit": "https://github.com/openclaw/skills/commit/6ba2df44ab457ac2222ba369488abe730c20a191"
  },
  "history": []
}
```

### skill.yaml

```yaml
# Skill: api_doc_generator

generate_api_doc(code: string, format: string) => string

## Trigger Patterns
- 生成API文档
- API文档
- 生成接口文档
- openapi
- swagger

## Implementation

分析代码中的函数/方法签名，生成 OpenAPI/Swagger 格式的 API 文档。

```javascript
function generateApiDoc(code, format = 'openapi') {
  // 提取函数签名
  const functions = code.match(/def \w+\([^)]*\)|function \w+\([^)]*\)|const \w+ = \([^)]*\)/g);
  
  let doc = {
    openapi: '3.0.0',
    paths: {}
  };
  
  for (const fn of functions) {
    doc.paths['/' + fn.name] = {
      get: {
        summary: fn.name,
        parameters: extractParams(fn)
      }
    };
  }
  
  return JSON.stringify(doc, null, 2);
}
```
```

