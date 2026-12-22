---
name: catalog
description: Catálogo simples do estúdio (hello world)
user-invocable: true
---

Quando o usuário perguntar por serviços/preços, execute um comando local que retorna JSON e então responda de forma curta e clara.

Use a ferramenta de execução de comandos (Exec Tool) para rodar:

node {baseDir}/catalog.js

O comando retorna uma lista JSON de serviços com `name`, `price`, `duration`.
Não invente valores: use apenas o JSON retornado.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rodbalbino",
  "slug": "catalog",
  "displayName": "Catalog",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770689816131,
    "commit": "https://github.com/openclaw/skills/commit/aaa8c10481f54f1e7628e8e5253fe30ba83cfc49"
  },
  "history": []
}
```

### catalog.js

```javascript
console.log(JSON.stringify([
  { name: "Maquiagem Social", price: 180 },
  { name: "Noiva", price: 600 }
]));

```

