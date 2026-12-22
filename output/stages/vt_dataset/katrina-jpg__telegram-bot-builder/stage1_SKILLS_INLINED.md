---
name: telegram-bot-builder
description: Telegram Bot 快速build工具 - Keyboard、Inline Buttons、Webhook、Auto-reply、Group管理
version: 1.0.0
tags:
  - telegram
  - bot
  - messaging
  - automation
---

# Telegram Bot Builder

快速整Telegram Bot既技能。

## 功能

- 🤖 Bot Setup (BotFather)
- ⌨️ Reply/Inline Keyboards
- 👥 Group Management
- 🔗 Webhook Integration
- 📩 Auto-reply / Filters
- 💰 Payment (Stars)

## 常用Code

```python
# Inline Keyboard
{
    "inline_keyboard": [
        [{"text": "✅ Yes", "callback_data": "yes"}],
        [{"text": "❌ No", "callback_data": "no"}]
    ]
}
```

## Use Cases

- Customer Support Bot
- Order/Booking System  
- Crypto Trading Bot
- Content Subscription
- Quiz/Poll Bot

## Error Handling

- Handle "Bot was blocked"
- Rate limiting (30 msg/sec)
- Chat permission checks

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "katrina-jpg",
  "slug": "telegram-bot-builder",
  "displayName": "Telegram Bot Builder",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771512966129,
    "commit": "https://github.com/openclaw/skills/commit/98ab0d9f8a2005d1a4ef263b16b954d3d7dba816"
  },
  "history": []
}
```

