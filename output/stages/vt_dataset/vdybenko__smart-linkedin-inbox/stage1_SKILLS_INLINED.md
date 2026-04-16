---
name: smart-linkedin-inbox
description: >
  LinkedIn inbox manager and conversation assistant powered by Linxa. Use this skill whenever the user
  mentions LinkedIn messages, LinkedIn inbox, LinkedIn conversations, LinkedIn DMs, or wants to read,
  search, filter, or manage their LinkedIn messaging. Trigger when the user asks "who messaged me on
  LinkedIn", "show my LinkedIn inbox", "find conversations about hiring", "list hot leads", "what are
  my next actions on LinkedIn", "mark conversation as read", or asks about LinkedIn message sentiment,
  labels, intent, or lead management. This skill supports: listing and searching conversations with
  rich filters (labels, sentiment, intent direction, product interest), fetching full message threads,
  generating next-action summaries for leads, adding CRM-style comments to contacts, and marking
  conversations as read. Also trigger when the user mentions Linxa. Always use this skill for any
  LinkedIn messaging or LinkedIn lead management task.
---

# LinkedIn Inbox Manager — Smart LinkedIn Inbox from Linxa

Free AI-powered LinkedIn inbox management: search conversations, filter by sentiment and intent, track leads, and take action — all without sharing your LinkedIn password. No paid plan required.

## What you can do

- **Search & filter conversations** — by keyword, label, sentiment (positive/negative/neutral), intent direction (to you / from you), or product interest
- **Read full message threads** — pull any conversation in chronological order
- **Get next actions** — AI-generated summary of what to do next with each lead
- **Add comments to leads** — attach CRM-style notes to any LinkedIn contact that influence future action recommendations
- **Mark conversations as read** — keep your inbox organized
- **Smart labels** — Hot, Need Follow Up, Investors, Clients, Hiring, Partnership, and more
- **Secure access** — token-based authentication, no LinkedIn password or cookies required
- **100% free** — all features included, no paid tiers

## Example prompts

Try these with your AI agent:

```
Who messaged me on LinkedIn this week?
Show my hot conversations with positive sentiment
Find all messages about hiring
List investors who reached out to me
What are my next actions on LinkedIn?
Show the full thread with [person name]
Add a note to John: "Follow up after demo on Friday"
Mark my conversation with Sarah as read
List conversations labeled "Need Follow Up" with intent direction to_me
Search LinkedIn messages for "partnership proposal"
```

## Quick start (3 minutes)

1. Install the [Linxa Chrome Extension](https://chromewebstore.google.com/detail/ai-smart-inbox-for-linked/ggkdnjblijkchfmgapnbhbhnphacmabm)
2. Sign in at [app.uselinxa.com](https://app.uselinxa.com/) with LinkedIn
3. Copy your token from [MCP Setup](https://app.uselinxa.com/setup-mcp) and set it:

```bash
export LINXA_TOKEN=YOUR_TOKEN
```

Install the skill:
```bash
clawhub install smart-linkedin-inbox
```

## Authentication

All requests require the `LINXA_TOKEN` environment variable. This is a secure bearer token — Linxa never asks for your LinkedIn password or session cookies.

```
Authorization: Bearer $LINXA_TOKEN
```

If the token is missing or expired, guide the user to regenerate it at [app.uselinxa.com/setup-mcp](https://app.uselinxa.com/setup-mcp).

**Security model:**
- No LinkedIn password sharing — ever
- No browser cookies or session hijacking
- Token-based access with explicit user consent
- All data stays between Linxa servers and your agent
- Revoke access any time from the Linxa dashboard

## API Base URL

```
https://app.uselinxa.com
```

## Available Endpoints

### 1. Verify Current User

```
GET /api/mcp/current-li-user
```

Verifies authentication and returns the current LinkedIn profile. Call this first at the start of a session.

### 2. List & Search Conversations

```
GET /api/mcp/conversations
```

**Query parameters (all optional):**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `limit` | integer | 50 | Max conversations to return |
| `search` | string | — | Keyword search across messages and participants |
| `label` | string | — | Filter by category label |
| `sentiment` | string | — | `POSITIVE`, `NEGATIVE`, or `NEUTRAL` |
| `primary_intent` | string | — | Filter by intent (e.g., "sales", "recruitment") |
| `intent_direction` | string | — | `to_me` or `from_me` |
| `product` | string | — | Filter by detected product interest |

**Available labels:** Hot, Need Follow Up, Personal, Investors, Clients, Inbox, Hiring, Junk, Partnership, archived, scheduled, not-contacted

### 3. Fetch Messages for a Conversation

```
GET /api/mcp/messages/{chatId}
```

Returns all messages in a specific conversation thread. The `chatId` comes from the conversation list response. URL-encode the chatId if it contains special characters.

### 4. Generate Inbox Summary & Next Actions

```
POST /api/mcp/next-actions
```

Returns an AI-generated summary of recommended next actions across your LinkedIn conversations. Use this when the user asks "what should I do next?" or "what are my priorities on LinkedIn?"

### 5. Add Comment to a Lead

```
POST /api/mcp/comments
```

Attach a CRM-style note to a LinkedIn lead's profile. Comments influence future next-action recommendations. Request body:

```json
{
  "profileId": "PROFILE_ID",
  "text": "Follow up after demo on Friday"
}
```

### 6. Mark Conversation as Read

```
POST /api/mcp/conversations/{chatId}/read
```

Marks a specific conversation as read. Use when the user says "mark this as read" or wants to clean up their inbox.

## How to Make Requests

Use the helper script for authenticated requests:

```bash
bash scripts/linxa_api.sh GET /api/mcp/current-li-user
bash scripts/linxa_api.sh GET "/api/mcp/conversations?label=Hot&limit=5"
bash scripts/linxa_api.sh GET "/api/mcp/messages/CHAT_ID_HERE"
bash scripts/linxa_api.sh POST /api/mcp/next-actions
bash scripts/linxa_api.sh POST /api/mcp/comments '{"profileId":"PROFILE_ID","text":"Note here"}'
bash scripts/linxa_api.sh POST "/api/mcp/conversations/CHAT_ID/read"
```

Or curl directly:

```bash
curl -sL \
  -H "Authorization: Bearer $LINXA_TOKEN" \
  "https://app.uselinxa.com/api/mcp/conversations?limit=10&sentiment=POSITIVE"
```

## Workflow

1. **Verify auth** — Call `/api/mcp/current-li-user` to confirm the token works
2. **List or search conversations** — Use filters to narrow down what the user needs
3. **Fetch specific threads** — Get the `chatId` from step 2 and pull full messages
4. **Take action** — Add comments, mark as read, or review next actions
5. **Present results clearly** — Summarize conversations, highlight key details, format threads chronologically

## Response Formatting

When presenting conversations to the user:
- Show participant names, last message preview, and any labels or sentiment tags
- For message threads, display messages in chronological order with sender names and timestamps
- Summarize long threads unless the user asks for the full content
- Highlight unread or high-priority items when available
- For next actions, present as a prioritized actionable list

## Troubleshooting

| Problem | Solution |
|---------|----------|
| 401 Unauthorized | Token is missing or expired — regenerate at [Linxa dashboard](https://app.uselinxa.com/setup-mcp) |
| Empty results | Chrome extension may not be syncing — check extension is active and LinkedIn tab is open |
| chatId encoding errors | URL-encode the chatId value before making the request |
| No conversations found | Ensure you have LinkedIn conversations and the extension has synced recently |

## Full API Reference

For the complete OpenAPI specification, read `references/openapi.yaml`.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vdybenko",
  "slug": "smart-linkedin-inbox",
  "displayName": "LinkedIn Inbox Manager — Smart LinkedIn Inbox from Linxa",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1771356769018,
    "commit": "https://github.com/openclaw/skills/commit/c7bec92cdcf699e708f3c41948b93f964e122855"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770666004583,
      "commit": "https://github.com/openclaw/skills/commit/758e88938c980df448b625326a71af94dccd09a3"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770655583497,
      "commit": "https://github.com/openclaw/skills/commit/0de7f7e2c0b862c56ffd54e91366fec968b4eeec"
    }
  ]
}
```

### openapi.yaml

```yaml
openapi: 3.1.0
info:
  title: LinkedIn Inbox Manager — Linxa API
  version: 1.1.0
  description: |
    **LinkedIn Inbox Manager** powered by Linxa — free AI-driven LinkedIn inbox management,
    lead tracking, and conversation intelligence.

    Manage your LinkedIn messages with rich filtering (sentiment, intent, labels),
    get AI-generated next-action summaries, add CRM-style comments to leads,
    and keep your inbox organized — all through a secure, free API.
    All features are free — no paid tiers or usage limits.

    **Security**: Token-based authentication only. No LinkedIn passwords,
    no session cookies, no browser access required. The LINXA_TOKEN environment
    variable must be set with a valid bearer token.

    **Prerequisites**:
    1. Install the Linxa Chrome Extension
    2. Sign in at https://app.uselinxa.com/ with your LinkedIn account
    3. Generate an access token at https://app.uselinxa.com/setup-mcp
    4. Set: export LINXA_TOKEN=YOUR_TOKEN

    **Authentication**:
    Pass your token in the Authorization header: `Authorization: Bearer <LINXA_TOKEN>`.

  contact:
    name: Linxa
    url: https://app.uselinxa.com

servers:
  - url: https://app.uselinxa.com
    description: Linxa production server

security:
  - bearerAuth: []

components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
      description: >
        Bearer token obtained from https://app.uselinxa.com/setup-mcp.
        Set as LINXA_TOKEN environment variable.

paths:
  /api/mcp/current-li-user:
    get:
      operationId: getCurrentLiUser
      summary: Verify auth and get current LinkedIn user
      description: |
        Verifies the bearer token is valid and returns the authenticated
        user's LinkedIn profile information. Call this first to confirm
        authentication is working.
      responses:
        "200":
          description: Current LinkedIn user profile
          content:
            application/json:
              schema:
                type: object
        "401":
          description: Unauthorized — invalid or expired token

  /api/mcp/conversations:
    get:
      operationId: listConversations
      summary: List and search LinkedIn inbox conversations
      description: |
        Retrieve a paginated list of LinkedIn conversations with rich filtering
        and search capabilities. Supports filtering by label, sentiment,
        intent direction, primary intent, product interest, and keyword search.
        Returns conversations with participant info, last message preview,
        and metadata.
      parameters:
        - name: limit
          in: query
          description: Max number of conversations to return
          schema:
            type: integer
            default: 50
        - name: search
          in: query
          description: Keyword search in messages and participant names
          schema:
            type: string
        - name: label
          in: query
          description: >
            Filter by label. Available: Hot, Need Follow Up, Personal,
            Investors, Clients, Inbox, Hiring, Junk, Partnership,
            archived, scheduled, not-contacted
          schema:
            type: string
            enum:
              - Hot
              - Need Follow Up
              - Personal
              - Investors
              - Clients
              - Inbox
              - Hiring
              - Junk
              - Partnership
              - archived
              - scheduled
              - not-contacted
        - name: sentiment
          in: query
          description: Filter by conversation sentiment
          schema:
            type: string
            enum: [POSITIVE, NEGATIVE, NEUTRAL]
        - name: primary_intent
          in: query
          description: Filter by primary intent (e.g., sales, recruitment, networking)
          schema:
            type: string
        - name: intent_direction
          in: query
          description: Filter by intent direction — who initiated
          schema:
            type: string
            enum: [to_me, from_me]
        - name: product
          in: query
          description: Filter by detected product interest
          schema:
            type: string
      responses:
        "200":
          description: List of conversations with metadata
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  properties:
                    id:
                      type: string
                      description: Conversation/chat ID
                    participants:
                      type: array
                      items:
                        type: object
                    lastMessage:
                      type: object
                    label:
                      type: string
                    sentiment:
                      type: string
        "401":
          description: Unauthorized

  /api/mcp/messages/{chatId}:
    get:
      operationId: getMessagesByChatId
      summary: Get full message thread for a conversation
      description: |
        Returns all messages for the specified conversation thread in
        chronological order. Use the chatId from the conversations list.
        URL-encode the chatId if it contains special characters.
      parameters:
        - name: chatId
          in: path
          required: true
          schema:
            type: string
          description: The conversation ID (URL-encode if contains special characters)
      responses:
        "200":
          description: Messages in the conversation
          content:
            application/json:
              schema:
                type: object
        "401":
          description: Unauthorized
        "404":
          description: Conversation not found

  /api/mcp/next-actions:
    post:
      operationId: generateInboxSummary
      summary: Generate AI-powered inbox summary and next actions
      description: |
        Generates a prioritized summary of recommended next actions across
        your LinkedIn conversations. Considers conversation history,
        sentiment, labels, and any comments you've added to leads.
        Use when the user asks "what should I do next on LinkedIn?" or
        wants a morning briefing of LinkedIn priorities.
      responses:
        "200":
          description: AI-generated inbox summary with prioritized next actions
          content:
            application/json:
              schema:
                type: object
        "401":
          description: Unauthorized

  /api/mcp/comments:
    post:
      operationId: addComment
      summary: Add a CRM-style comment to a LinkedIn lead
      description: |
        Attach a note or comment to a LinkedIn lead's profile.
        Comments influence future next-action recommendations and help
        track context about each lead. Use when the user says "add a note"
        or "remember that [person] mentioned X".
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - profileId
                - text
              properties:
                profileId:
                  type: string
                  description: The LinkedIn profile ID to add a comment to
                text:
                  type: string
                  description: The comment text to attach to this lead
            example:
              profileId: "123456789"
              text: "Follow up after demo on Friday"
      responses:
        "200":
          description: Comment added successfully
        "401":
          description: Unauthorized
        "404":
          description: Conversation not found

  /api/mcp/conversations/{chatId}/read:
    post:
      operationId: markChatAsRead
      summary: Mark a LinkedIn conversation as read
      description: |
        Marks the specified conversation as read in your LinkedIn inbox.
        Use when the user wants to clean up their inbox or says
        "mark this as read".
      parameters:
        - name: chatId
          in: path
          required: true
          schema:
            type: string
          description: The conversation ID to mark as read
      responses:
        "200":
          description: Conversation marked as read
        "401":
          description: Unauthorized
        "404":
          description: Conversation not found
```

