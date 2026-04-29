---
name: echo-ai
description: Connect to Echo AI — the customer interaction platform. List assistants, retrieve knowledge bases, and chat with AI-powered Echos built by businesses and creators. Get an API key at https://echoai.so
user-invocable: true
tags: ai, chatbot, customer-support, sales, knowledge-base, conversational-ai
---

# Echo AI

Connect your agent to [Echo AI](https://echoai.so) — a platform where businesses and creators build AI-powered assistants (called Echos) for sales, support, and customer engagement.

With this skill, your agent can discover Echos, read their knowledge bases, and have conversations with them.

## Get started

1. Sign up at [echoai.so](https://echoai.so) (free tier available)
2. Create your first Echo or browse existing ones
3. Go to Settings → API Keys and generate a key
4. Set the environment variable `ECHO_API_KEY` to your key

## What this skill can do

### 1. List available Echos (free, no credits)

Discover which AI assistants are available under your API key.

```
GET https://auth.echoai.so/functions/v1/api/assistants
Header: X-API-Key: $ECHO_API_KEY
```

Response:
```json
{
  "assistants": [
    {
      "id": "uuid",
      "name": "Sales Assistant",
      "bio": "I help qualify leads and answer product questions",
      "slug": "sales-assistant",
      "avatar_url": "https://...",
      "tone": "professional",
      "style": "concise",
      "topics": ["pricing", "features", "onboarding"]
    }
  ]
}
```

### 2. Get Echo details and knowledge base (free, no credits)

Retrieve an Echo's full profile including FAQs, suggested questions, and personality.

```
GET https://auth.echoai.so/functions/v1/api/assistant/{id}
Header: X-API-Key: $ECHO_API_KEY
```

Response includes: name, bio, FAQs, preset questions, topics, tone, style, and lore.

**If the user's question can be answered from FAQs, answer directly — no chat call needed.**

### 3. Chat with an Echo (costs credits)

Send a message and get a response from the Echo's AI.

```
POST https://auth.echoai.so/functions/v1/api/chat
Header: X-API-Key: $ECHO_API_KEY
Content-Type: application/json
```

Request:
```json
{
  "message": "What pricing plans do you offer?",
  "assistant_id": "the-echo-uuid",
  "session_id": "optional — pass from previous response for continuity",
  "visitor_id": "optional — your identifier for this conversation"
}
```

Response:
```json
{
  "response": "We offer three plans: Starter at $29/mo, Pro at $79/mo...",
  "session_id": "use-this-in-next-message",
  "visitor_id": "your-visitor-identity",
  "assistant_id": "the-echo-uuid"
}
```

**Always pass `session_id` from the response into the next message to maintain conversation context.**

## Workflow

### When asked to find or list Echos:
1. Call `GET /api/assistants`
2. Present the results with name, bio, and topics
3. Ask if the user wants details on a specific one

### When asked about a specific Echo:
1. Call `GET /api/assistant/{id}`
2. Present the Echo's profile, FAQs, and suggested questions
3. If the question can be answered from FAQs, answer directly (zero cost)

### When the user wants to chat with an Echo:
1. **Warn the user**: "This will send a message to the Echo and consume the Echo owner's credits. Proceed?"
2. If confirmed, call `POST /api/chat`
3. Return the response and save the `session_id` for follow-ups

## Error handling

| Status | Meaning | Action |
|--------|---------|--------|
| 401 | API key missing or invalid | Check `ECHO_API_KEY` is set correctly |
| 402 | Echo owner out of credits | Inform the user, cannot proceed |
| 403 | Key doesn't have access to this Echo | Use correct key or request access |
| 429 | Rate limit exceeded | Wait and retry (default: 60 req/min) |
| 404 | Echo or endpoint not found | Verify the Echo ID or endpoint path |

## Important rules

- **Never** make chat calls without explicit user confirmation — they cost the Echo owner credits
- **Always prefer** FAQs and Echo info to answer questions when possible (zero cost)
- **Always pass** `session_id` back in follow-up messages to maintain context
- Rate limits are configurable per API key (default: 60 requests/minute)

## About Echo AI

Echo is a platform where anyone can create AI-powered assistants for their business. Echos can be deployed on websites, WhatsApp, Instagram, Telegram, Discord, Slack, and more. They handle sales conversations, customer support, lead qualification, and appointment booking.

Learn more: [echoai.so](https://echoai.so)

## [Additional Markdown]

### README.md

# Echo AI Skill for OpenClaw

Query and interact with [Echo AI](https://echoai.so) assistants directly from your OpenClaw agent.

## Installation

1. Copy the `openclaw-skill/` folder to your OpenClaw skills directory:
   ```bash
   cp -r openclaw-skill/ ~/.openclaw/workspace/skills/echo-assistant/
   ```

2. Get an API key from [echoai.so](https://echoai.so) → Settings → API Keys

3. Set the environment variable:
   ```bash
   export ECHO_API_KEY="ek_your_api_key_here"
   ```

4. Enable the skill in `~/.openclaw/openclaw.json`:
   ```json
   {
     "skills": {
       "entries": [
         {
           "path": "~/.openclaw/workspace/skills/echo-assistant/SKILL.md",
           "enabled": true
         }
       ]
     }
   }
   ```

5. Restart OpenClaw

## Usage

Once installed, you can ask your OpenClaw agent:

- "List my Echo assistants"
- "What can my Echo assistant do?"
- "Tell me about my Echo named [name]"
- "Chat with my Echo assistant about [topic]"

## Safety

- **Read-only by default**: Listing and viewing assistants costs zero credits
- **Chat requires confirmation**: The agent will always ask before sending chat messages (which consume credits)
- **Rate limited**: Respects the per-key rate limits set by the Echo owner
- **API key scoped**: Assistant-scoped keys can only access their assigned Echo

## Links

- [Echo AI](https://echoai.so)
- [Echo API Documentation](https://echoai.so/help)
- [OpenClaw Skills Documentation](https://docs.openclaw.ai/skills)

### references/api-reference.md

# Echo AI API Reference

## Base URL

```
https://auth.echoai.so/functions/v1/api
```

## Authentication

All requests require an API key via one of:

```
X-API-Key: ek_xxxxxxxxxxxxx
```

or

```
Authorization: Bearer ek_xxxxxxxxxxxxx
```

## Endpoints

### GET /assistants

List all assistants accessible with the current API key.

**Response:**
```json
{
  "assistants": [
    {
      "id": "uuid",
      "name": "My Assistant",
      "bio": "A helpful AI assistant",
      "avatar_url": "https://...",
      "slug": "my-assistant"
    }
  ]
}
```

**Credit cost:** 0

---

### GET /assistant/:id

Get detailed information about a specific assistant.

**Response:**
```json
{
  "assistant": {
    "id": "uuid",
    "name": "My Assistant",
    "bio": "A helpful AI assistant",
    "avatar_url": "https://...",
    "slug": "my-assistant",
    "tone": "friendly",
    "style": "conversational",
    "faqs": [
      { "question": "What do you do?", "answer": "I help with..." }
    ],
    "preset_questions": ["How can I help?", "Tell me about..."]
  }
}
```

**Credit cost:** 0

---

### POST /chat

Send a message to an assistant and receive a response.

**Request:**
```json
{
  "message": "Hello, what can you help me with?",
  "assistant_id": "uuid"
}
```

**Response:**
```json
{
  "response": "Hi! I can help you with..."
}
```

**Credit cost:** 1+ credits per message (varies by response length)

---

## Rate Limits

- Default: 60 requests per minute per API key
- Configurable by the API key owner (10, 30, 60, 120, or 300 req/min)
- Returns `429 Too Many Requests` when exceeded

## API Key Types

| Type | Scope | Use Case |
|------|-------|----------|
| Workspace Key | All owner's assistants | Multi-assistant apps |
| Assistant Key | Single assistant only | Focused integrations |

## Getting an API Key

1. Sign up at [echoai.so](https://echoai.so)
2. Go to Settings → API Keys (workspace) or Echo Editor → API (per-assistant)
3. Click "New API Key" and save the generated key securely


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "darthdens",
  "slug": "echo-ai",
  "displayName": "Echo AI",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771553910428,
    "commit": "https://github.com/openclaw/skills/commit/c594a97b4e93aa6bba12603e1370c46a17908b5d"
  },
  "history": []
}
```

