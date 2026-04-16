---
name: p-api
summary: Complete WhatsApp automation API with microservices architecture. Send messages, interactive buttons, lists, carousels, polls, manage instances, groups, catalogs and webhooks. Features Admin Panel (free), Phone Calls, RCS Messaging, SMS, Virtual Numbers (Pro).
description: Integration with P-API for WhatsApp automation. Use to send messages (text, image, video, audio, documents), interactive messages (buttons, lists, carousel, polls), manage WhatsApp instances, groups, product catalogs and webhooks. Triggers: whatsapp, papi, p-api, send whatsapp message, create instance, QR code, whatsapp buttons, whatsapp list, carousel, poll.
---

# P-API - WhatsApp Connections Hub

![P-API Logo](https://papi.api.br/logo-official.png)

**The WhatsApp automation you've been waiting for.**

Complete redesign with microservices architecture — modular, scalable, and independent.

🌐 **Official Website:** https://papi.api.br  
🤝 **Partner:** [Mundo Automatik](https://mundoautomatik.com/)

---

## 📑 Table of Contents

1. [Features](#-features)
2. [Configuration](#%EF%B8%8F-configuration)
3. [Authentication](#-authentication)
4. [Main Endpoints](#-main-endpoints)
5. [Detailed References](#-detailed-references)
6. [Credits](#-credits)

---

## ✨ Features

### 📊 Admin Panel (Free)
- Multi-language interface (PT-BR, EN, ES)
- Instance management
- Real-time monitoring
- Behavior configuration
- Usage statistics

### 🔥 Pro Features

| Feature | Capabilities |
|---------|--------------|
| 📞 **Phone Calls** | Chip-based calls, WhatsApp calls, Extension system, Call management |
| 💬 **RCS Messaging** | Rich media sending, Buttons & carousels, Read receipts, Typing indicator |
| 📱 **Call Center** | Chip rotation (30 ports), Bulk SMS sending, Configurable rate limiting |
| ✉️ **Professional SMS** | Individual/bulk sending, Smart chip rotation, Port configuration |
| 🔢 **Virtual Numbers** | Instant purchase, Auto activation, Full management |

---

## ⚙️ Configuration

Before using, configure in TOOLS.md:

```markdown
### P-API (WhatsApp)
- Base URL: https://your-server.com
- API Key: your-api-key
- Default Instance: instance-name
```

## 🔐 Authentication

All requests require the `x-api-key` header:

```bash
curl -X GET "https://your-server.com/api/instances" \
  -H "x-api-key: YOUR_KEY"
```

---

## 📡 Main Endpoints

### Instances
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/instances` | List all instances |
| POST | `/api/instances` | Create instance `{"id": "name"}` |
| GET | `/api/instances/:id/qr` | Get QR code |
| GET | `/api/instances/:id/status` | Instance status |
| DELETE | `/api/instances/:id` | Remove instance |

### Send Messages

JID format: `5511999999999@s.whatsapp.net`

| Type | Endpoint | Required Fields |
|------|----------|-----------------|
| Text | `POST /send-text` | `jid`, `text` |
| Image | `POST /send-image` | `jid`, `url` or `base64`, `caption` |
| Video | `POST /send-video` | `jid`, `url` or `base64` |
| Audio | `POST /send-audio` | `jid`, `url`, `ptt` |
| Document | `POST /send-document` | `jid`, `url`, `filename` |
| Location | `POST /send-location` | `jid`, `latitude`, `longitude` |
| Contact | `POST /send-contact` | `jid`, `name`, `phone` |
| Sticker | `POST /send-sticker` | `jid`, `url` |
| Reaction | `POST /send-reaction` | `jid`, `messageId`, `emoji` |

### Interactive Messages

| Type | Endpoint | Description |
|------|----------|-------------|
| Buttons | `POST /send-buttons` | quick_reply, cta_url, cta_call, cta_copy |
| List | `POST /send-list` | Menu with sections |
| Carousel | `POST /send-carousel` | Sliding cards (mobile only) |
| Poll | `POST /send-poll` | Voting up to 12 options |

### Groups

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/groups/create` | Create group |
| GET | `/groups/:groupId/metadata` | Group info |
| POST | `/groups/:groupId/participants` | Manage members (add/remove/promote/demote) |

### Webhook

```json
POST /api/instances/:id/webhook
{
  "url": "https://your-server/webhook",
  "enabled": true,
  "events": ["messages", "status"]
}
```

---

## 📚 Detailed References

| File | Content |
|------|---------|
| `references/interactive.md` | Buttons, lists, carousel, polls examples |
| `references/groups.md` | Group management |
| `references/catalog.md` | Product catalog |
| `references/integrations.md` | Typebot, Chatwoot integrations |

---

## 👥 Credits

**Developed by:** Pastorini  
**Website:** https://papi.api.br  
**Partner:** [Mundo Automatik](https://mundoautomatik.com/)  
**Skill maintained by:** @rafacpti23

## [Additional Markdown]

### references/catalog.md

# Catálogo de Produtos - Pastorini API

Requer conta WhatsApp Business com catálogo configurado.

## Listar Produtos

```bash
GET /api/instances/:id/catalog?limit=100&cursor=abc123
```

Resposta:
```json
{
  "success": true,
  "productsCount": 15,
  "products": [
    {
      "id": "produto_001",
      "name": "Camiseta Básica",
      "description": "100% algodão",
      "price": 4990,
      "currency": "BRL",
      "imageUrl": "https://..."
    }
  ],
  "nextPageCursor": "abc123..."
}
```

**Nota:** Preço em centavos (4990 = R$ 49,90)

## Ver Catálogo de Outro Número

```bash
GET /api/instances/:id/catalog/:number
# Exemplo: GET /api/instances/minha-instancia/catalog/5511888888888
```

## Criar Produto

```bash
POST /api/instances/:id/catalog/product
```

```json
{
  "name": "Camiseta Premium",
  "description": "100% algodão, várias cores",
  "price": 7990,
  "currency": "BRL",
  "imageUrl": "https://exemplo.com/camiseta.jpg",
  "url": "https://loja.com/camiseta",
  "retailerId": "SKU-001",
  "isHidden": false
}
```

## Atualizar Produto

```bash
PUT /api/instances/:id/catalog/product/:productId
```

```json
{
  "price": 5990,
  "description": "Promoção! 25% OFF"
}
```

## Remover Produto

```bash
DELETE /api/instances/:id/catalog/product/:productId
```

## Coleções (Categorias)

### Listar Coleções

```bash
GET /api/instances/:id/catalog/collections
```

### Criar Coleção

```bash
POST /api/instances/:id/catalog/collection
```

```json
{
  "name": "Promoções de Verão",
  "productIds": ["produto_001", "produto_002", "produto_003"]
}
```

### Remover Coleção

```bash
DELETE /api/instances/:id/catalog/collection/:collectionId
```

Os produtos não são deletados, apenas removidos da coleção.

## Enviar Produtos

### Múltiplos Produtos

```bash
POST /api/instances/:id/send-products
```

```json
{
  "jid": "5511999999999@s.whatsapp.net",
  "productIds": ["produto_001", "produto_002"],
  "title": "Ofertas da Semana",
  "body": "Confira!",
  "footer": "Frete grátis"
}
```

### Produto Único

```bash
POST /api/instances/:id/send-product
```

```json
{
  "jid": "5511999999999@s.whatsapp.net",
  "productId": "produto_001",
  "body": "Olha esse produto!",
  "footer": "Frete grátis"
}
```

### references/groups.md

# Grupos - Pastorini API

## Criar Grupo

```bash
POST /api/instances/:id/groups/create
```

```json
{
  "name": "Meu Grupo",
  "participants": [
    "5511999999999@s.whatsapp.net",
    "5511888888888@s.whatsapp.net"
  ]
}
```

## Listar Grupos

```bash
GET /api/instances/:id/groups
```

## Metadados do Grupo

```bash
GET /api/instances/:id/groups/:groupId/metadata
```

Retorna: nome, descrição, participantes, admins, etc.

## Código de Convite

```bash
GET /api/instances/:id/groups/:groupId/invite-code
```

## Gerenciar Participantes

```bash
POST /api/instances/:id/groups/:groupId/participants
```

### Adicionar

```json
{"action": "add", "participants": ["5511999999999@s.whatsapp.net"]}
```

### Remover

```json
{"action": "remove", "participants": ["5511999999999@s.whatsapp.net"]}
```

### Promover a Admin

```json
{"action": "promote", "participants": ["5511999999999@s.whatsapp.net"]}
```

### Rebaixar de Admin

```json
{"action": "demote", "participants": ["5511999999999@s.whatsapp.net"]}
```

## Configurações do Grupo

```bash
PUT /api/instances/:id/groups/:groupId/settings
```

```json
{
  "subject": "Novo Nome do Grupo",
  "description": "Descrição do grupo",
  "announce": true,
  "restrict": true
}
```

- `announce: true` = apenas admins enviam mensagens
- `restrict: true` = apenas admins editam info

## Sair do Grupo

```bash
POST /api/instances/:id/groups/:groupId/leave
```

## Formato do Group ID

O ID de grupo sempre termina em `@g.us`:
- Exemplo: `-1001234567890@g.us` ou `120363123456789012@g.us`

### references/integrations.md

# Integrações - Pastorini API

## Typebot

Conecta ao Typebot para fluxos de conversação automatizados.

### Configurar

```bash
POST /api/instances/:id/integrations/typebot
```

```json
{
  "enabled": true,
  "url": "https://typebot.seudominio.com",
  "typebot": "atendimento-vendas",
  "expire": 30,
  "keywordFinish": "#sair",
  "keywordRestart": "#reiniciar",
  "unknownMessage": "Não entendi. Digite #sair para atendente.",
  "stopBotFromMe": true,
  "debounceTime": 3000,
  "triggerType": "keyword",
  "triggerOperator": "contains",
  "triggerValue": "oi|olá|bom dia|boa tarde"
}
```

**Parâmetros:**
- `expire` — minutos para expirar sessão (0 = não expira)
- `triggerType` — `all`, `keyword` ou `none`
- `triggerOperator` — `contains`, `equals`, `startsWith`, `endsWith`, `regex`
- `debounceTime` — agrupa mensagens rápidas (ms)

### Obter Configuração

```bash
GET /api/instances/:id/integrations/typebot
```

## Chatwoot

Conecta ao Chatwoot para atendimento humano.

### Configurar

```bash
POST /api/instances/:id/integrations/chatwoot
```

```json
{
  "enabled": true,
  "url": "https://chatwoot.seudominio.com",
  "accountId": "1",
  "token": "seu_api_access_token",
  "nameInbox": "WhatsApp - Vendas",
  "autoCreateInbox": true,
  "webhookUrl": "https://api.seudominio.com",
  "signMsg": true,
  "signDelimiter": "\n\n",
  "reopenConversation": true,
  "conversationPending": false,
  "mergeBrazilContacts": true
}
```

**Parâmetros:**
- `signMsg` — assinar mensagens com nome do agente
- `reopenConversation` — reabrir ao receber nova mensagem
- `mergeBrazilContacts` — mesclar contatos com/sem 9º dígito

### Obter Configuração

```bash
GET /api/instances/:id/integrations/chatwoot
```

### Webhook Chatwoot

Endpoint que recebe mensagens do Chatwoot (configurado automaticamente):

```bash
POST /api/instances/:id/chatwoot/webhook
```

## Webhook Genérico

### Configurar

```bash
POST /api/instances/:id/webhook
```

```json
{
  "url": "https://seu-servidor.com/webhook",
  "enabled": true,
  "events": ["messages", "status", "message_reaction", "group_update"]
}
```

### Obter Configuração

```bash
GET /api/instances/:id/webhook
```

### Headers Recebidos

```
Content-Type: application/json
X-Instance-ID: minha-instancia
X-Event-Type: messages | message_status | message_reaction | ...
```

## WebSocket

Alternativa ao webhook com conexão persistente.

### Configurar

```bash
POST /api/instances/:id/websocket
```

```json
{
  "url": "wss://seu-servidor.com/ws",
  "enabled": true,
  "events": ["messages", "connection", "qr"]
}
```

### Obter Configuração

```bash
GET /api/instances/:id/websocket
```

### references/interactive.md

# Mensagens Interativas - Pastorini API

## Botões (send-buttons)

Até 3 botões por mensagem. Funciona em Web, iOS e Android.

```bash
POST /api/instances/:id/send-buttons
```

### Tipos de Botões

```json
// Resposta rápida
{"type": "quick_reply", "displayText": "Sim", "id": "btn_sim"}

// URL
{"type": "cta_url", "displayText": "Visitar Site", "url": "https://google.com"}

// Ligação
{"type": "cta_call", "displayText": "Ligar", "phoneNumber": "+5511999999999"}

// Copiar código (PIX, cupom)
{"type": "cta_copy", "displayText": "📋 Copiar PIX", "copyCode": "00020126..."}
```

### Exemplo Completo

```json
{
  "jid": "5511999999999@s.whatsapp.net",
  "text": "Como posso ajudar?",
  "footer": "Atendimento 24h",
  "buttons": [
    {"type": "quick_reply", "displayText": "🛒 Comprar", "id": "comprar"},
    {"type": "quick_reply", "displayText": "🔧 Suporte", "id": "suporte"},
    {"type": "cta_url", "displayText": "🌐 Site", "url": "https://loja.com"}
  ]
}
```

## Lista (send-list)

Menu com seções organizadas. Ideal para muitas opções.

```bash
POST /api/instances/:id/send-list
```

```json
{
  "jid": "5511999999999@s.whatsapp.net",
  "title": "Menu Principal",
  "text": "Escolha uma opção:",
  "footer": "Delivery 24h",
  "buttonText": "Ver Opções",
  "sections": [
    {
      "title": "🍔 Lanches",
      "rows": [
        {"title": "X-Burger", "description": "R$ 25,00", "rowId": "xburger"},
        {"title": "X-Bacon", "description": "R$ 30,00", "rowId": "xbacon"}
      ]
    },
    {
      "title": "🥤 Bebidas",
      "rows": [
        {"title": "Refrigerante", "description": "R$ 6,00", "rowId": "refri"},
        {"title": "Suco", "description": "R$ 8,00", "rowId": "suco"}
      ]
    }
  ]
}
```

## Carrossel (send-carousel)

Cards deslizantes com imagem e botões. **Só funciona no celular!**

```bash
POST /api/instances/:id/send-carousel
```

```json
{
  "jid": "5511999999999@s.whatsapp.net",
  "title": "🛍️ Ofertas",
  "body": "Confira nossos produtos!",
  "footer": "Loja Virtual",
  "cards": [
    {
      "imageUrl": "https://exemplo.com/img1.jpg",
      "title": "📱 iPhone 15",
      "body": "256GB - Titânio",
      "footer": "R$ 8.999",
      "buttons": [
        {"id": "comprar_iphone", "title": "🛒 Comprar"},
        {"id": "info_iphone", "title": "📋 Detalhes"}
      ]
    },
    {
      "imageUrl": "https://exemplo.com/img2.jpg",
      "title": "💻 MacBook",
      "body": "M3 - 256GB SSD",
      "footer": "R$ 12.499",
      "buttons": [
        {"id": "comprar_mac", "title": "🛒 Comprar"}
      ]
    }
  ]
}
```

## Enquete (send-poll)

Votação interativa. Funciona em celular e desktop.

```bash
POST /api/instances/:id/send-poll
```

```json
{
  "jid": "5511999999999@s.whatsapp.net",
  "name": "Qual sua linguagem favorita?",
  "options": ["JavaScript", "Python", "TypeScript", "Go"],
  "selectableCount": 1
}
```

- `selectableCount: 1` = escolha única
- `selectableCount: 0` = múltipla escolha

## Produtos do Catálogo

### Múltiplos produtos (send-products)

```json
{
  "jid": "5511999999999@s.whatsapp.net",
  "productIds": ["produto_001", "produto_002"],
  "title": "Ofertas da Semana",
  "body": "Produtos em promoção!"
}
```

### Produto único (send-product)

```json
{
  "jid": "5511999999999@s.whatsapp.net",
  "productId": "produto_001",
  "body": "Olha esse produto!",
  "footer": "Frete grátis"
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rafacpti23",
  "slug": "p-api",
  "displayName": "P-API - WhatsApp API",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1770509702905,
    "commit": "https://github.com/openclaw/skills/commit/6ce15dd03700896dd769de8bbba6ade7c9166207"
  },
  "history": []
}
```

