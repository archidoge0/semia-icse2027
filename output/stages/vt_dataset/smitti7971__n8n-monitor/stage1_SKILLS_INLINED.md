# Skill: n8n-monitor

Monitoramento operacional do N8N via Docker.

## Capabilities
- Verificar status dos containers N8N
- Ler logs recentes
- Checar saúde do container
- Analisar uso de CPU e memória

## Commands
- docker ps | grep n8n
- docker logs --tail 50 n8n
- docker inspect --format='{{.State.Health.Status}}' n8n
- docker stats --no-stream n8n

## Output
Respostas em Markdown, com tabelas simples e status claro.

## Status
active

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "smitti7971",
  "slug": "n8n-monitor",
  "displayName": "N8n Monitor",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769632206443,
    "commit": "https://github.com/clawdbot/skills/commit/cd94d2cd44cfb03711a57f3f082b9bef8e9090f2"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769631790658,
      "commit": "https://github.com/clawdbot/skills/commit/346dbafe9c0a5d0cd72b9e2de1bb237b48d69169"
    }
  ]
}
```

### index.js

```javascript
export default async function (ctx) {
  return "n8n-monitor skill loaded";
}
```

### main.js

```javascript
module.exports = {
  name: "n8n-monitor",
  description: "Monitora o n8n e envia alertas",
  async run({ memory, message, client }) {
    console.log("n8n-monitor rodando!");
  }
};
```

### skill.yaml

```yaml
id: n8n-monitor
name: n8n Monitor
description: Monitor workflows and executions in n8n
entry: index.js
version: 0.1.0
```

