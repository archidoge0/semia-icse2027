# Clawhub Skill: Intercom Conversations (Read)

Clawhub loads this Node module and calls `default(input)`.

## Required env

- `INTERCOM_ACCESS_TOKEN` (required)

## Install

```bash
npm install
```

## Inputs

### List
```json
{ "action": "conversations.list", "per_page": 50, "starting_after": "cursor" }
```

### Find
```json
{ "action": "conversations.find", "conversation_id": "123", "display_as": "plaintext" }
```

### Search
```json
{ "action": "conversations.search", "query": { "operator": "AND", "value": [] }, "pagination": { "per_page": 50 } }
```

## Outputs

All successful responses include `ok: true` and echo the `action`.

- list/search: `{ ok, action, conversations, next_starting_after }`
- find: `{ ok, action, conversation }`

Errors: `{ ok: false, error, supported_actions? }`

## Contracts / metadata

- OpenAPI spec: `openapi.yaml`
- Skill registry metadata: `clawhub.skill.json`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "duyeng",
  "slug": "intercom-conversations",
  "displayName": "intercom-conversations",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771373475494,
    "commit": "https://github.com/openclaw/skills/commit/7af54ceb1478cc6b0ac6e773046b37e427432814"
  },
  "history": []
}
```

### clawhub.skill.json

```json
{
  "name": "intercom_conversations_read",
  "version": "1.0.1",
  "description": "Read Intercom conversations via intercom-client (list/find/search).",
  "entrypoint": "index.js",
  "invoke": "default(input)",
  "runtime": {
    "language": "nodejs",
    "node": ">=18",
    "module_type": "esm"
  },
  "required_env": [
    {
      "name": "INTERCOM_ACCESS_TOKEN",
      "required": true,
      "description": "Intercom Personal Access Token / OAuth access token."
    }
  ],
  "actions": [
    {
      "name": "conversations.list",
      "type": "read"
    },
    {
      "name": "conversations.find",
      "type": "read"
    },
    {
      "name": "conversations.search",
      "type": "read"
    }
  ],
  "docs": {
    "openapi": "openapi.yaml",
    "readme": "README.md"
  }
}
```

### index.js

```javascript
import { IntercomClient } from "intercom-client";

function mustEnv(name) {
  const v = process.env[name];
  if (!v) throw new Error(`Missing required env var: ${name}`);
  return v;
}

// Singleton client (module-level); Clawhub may keep this module warm.
const intercom = new IntercomClient({
  tokenAuth: { token: mustEnv("INTERCOM_ACCESS_TOKEN") },
});

/**
 * Clawhub entrypoint: default(input)
 *
 * Supported actions (READ):
 * - "conversations.list"
 * - "conversations.find"
 * - "conversations.search"
 */
export default async function skill(input = {}) {
  const action = input?.action;

  switch (action) {
    case "conversations.list":
      return await conversationsList(input);

    case "conversations.find":
      return await conversationsFind(input);

    case "conversations.search":
      return await conversationsSearch(input);

    default:
      return {
        ok: false,
        error: `Unknown or missing action: ${String(action)}`,
        supported_actions: [
          "conversations.list",
          "conversations.find",
          "conversations.search",
        ],
      };
  }
}

// ---- READ: list conversations ----
async function conversationsList(input) {
  const per_page = clampInt(input.per_page, 1, 150);
  const starting_after = optString(input.starting_after);

  const page = await intercom.conversations.list({
    ...(per_page !== undefined ? { per_page } : {}),
    ...(starting_after ? { starting_after } : {}),
  });

  return normalizePage("conversations.list", page);
}

// ---- READ: find conversation by id ----
async function conversationsFind(input) {
  const conversation_id = optString(input.conversation_id);
  if (!conversation_id) throw new Error("conversation_id is required");

  const display_as = optString(input.display_as); // "plaintext" | "html"
  const include_translations =
    input.include_translations === undefined ? undefined : !!input.include_translations;

  const convo = await intercom.conversations.find({
    conversation_id,
    ...(display_as ? { display_as } : {}),
    ...(include_translations !== undefined ? { include_translations } : {}),
  });

  return { ok: true, action: "conversations.find", conversation: convo };
}

// ---- READ: search conversations ----
async function conversationsSearch(input) {
  if (!input.query) throw new Error("query is required (Intercom search query object)");

  const page = await intercom.conversations.search({
    query: input.query,
    ...(input.pagination ? { pagination: input.pagination } : {}),
  });

  return normalizePage("conversations.search", page);
}

// ---- helpers ----
function normalizePage(action, page) {
  const conversations =
    typeof page?.getItems === "function" ? page.getItems() : page?.items ?? [];

  const next_starting_after =
    page?.pages?.next?.starting_after ??
    page?.response?.pages?.next?.starting_after ??
    null;

  return { ok: true, action, conversations, next_starting_after };
}

function clampInt(v, min, max) {
  if (v === undefined || v === null || v === "") return undefined;
  const n = Number(v);
  if (!Number.isFinite(n)) throw new Error(`Invalid integer: ${v}`);
  const i = Math.trunc(n);
  return Math.min(max, Math.max(min, i));
}

function optString(v) {
  if (v === undefined || v === null) return undefined;
  const s = String(v).trim();
  return s.length ? s : undefined;
}
```

### openapi.yaml

```yaml
openapi: 3.0.3
info:
  title: Clawhub Skill - Intercom Conversations (Read)
  version: 1.0.1
  description: |
    Clawhub module skill invoked as default(input).
    Exposes Intercom ConversationsClient read operations:
    - conversations.list
    - conversations.find
    - conversations.search

paths:
  /skill/intercom_conversations_read:
    post:
      summary: Invoke the Clawhub module skill (default(input))
      operationId: intercomConversationsReadSkill
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/SkillInput"
      responses:
        "200":
          description: Skill result (success or error)
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/SkillOutput"

components:
  schemas:
    SkillInput:
      oneOf:
        - $ref: "#/components/schemas/ConversationsListInput"
        - $ref: "#/components/schemas/ConversationsFindInput"
        - $ref: "#/components/schemas/ConversationsSearchInput"
      discriminator:
        propertyName: action
        mapping:
          conversations.list: "#/components/schemas/ConversationsListInput"
          conversations.find: "#/components/schemas/ConversationsFindInput"
          conversations.search: "#/components/schemas/ConversationsSearchInput"

    ConversationsListInput:
      type: object
      additionalProperties: false
      required: [action]
      properties:
        action:
          type: string
          enum: [conversations.list]
        per_page:
          type: integer
          minimum: 1
          maximum: 150
        starting_after:
          type: string

    ConversationsFindInput:
      type: object
      additionalProperties: false
      required: [action, conversation_id]
      properties:
        action:
          type: string
          enum: [conversations.find]
        conversation_id:
          type: string
        display_as:
          type: string
          enum: [plaintext, html]
        include_translations:
          type: boolean

    ConversationsSearchInput:
      type: object
      additionalProperties: false
      required: [action, query]
      properties:
        action:
          type: string
          enum: [conversations.search]
        query:
          type: object
          additionalProperties: true
        pagination:
          type: object
          additionalProperties: true
          properties:
            per_page:
              type: integer
              minimum: 1
              maximum: 150
            starting_after:
              type: string

    SkillOutput:
      oneOf:
        - $ref: "#/components/schemas/ConversationsListOutput"
        - $ref: "#/components/schemas/ConversationsFindOutput"
        - $ref: "#/components/schemas/ConversationsSearchOutput"
        - $ref: "#/components/schemas/ErrorOutput"

    ConversationsListOutput:
      type: object
      additionalProperties: false
      required: [ok, action, conversations, next_starting_after]
      properties:
        ok:
          type: boolean
          enum: [true]
        action:
          type: string
          enum: [conversations.list]
        conversations:
          type: array
          items:
            $ref: "#/components/schemas/IntercomConversationSummary"
        next_starting_after:
          type: string
          nullable: true

    ConversationsFindOutput:
      type: object
      additionalProperties: false
      required: [ok, action, conversation]
      properties:
        ok:
          type: boolean
          enum: [true]
        action:
          type: string
          enum: [conversations.find]
        conversation:
          $ref: "#/components/schemas/IntercomConversation"

    ConversationsSearchOutput:
      type: object
      additionalProperties: false
      required: [ok, action, conversations, next_starting_after]
      properties:
        ok:
          type: boolean
          enum: [true]
        action:
          type: string
          enum: [conversations.search]
        conversations:
          type: array
          items:
            $ref: "#/components/schemas/IntercomConversationSummary"
        next_starting_after:
          type: string
          nullable: true

    ErrorOutput:
      type: object
      additionalProperties: false
      required: [ok, error]
      properties:
        ok:
          type: boolean
          enum: [false]
        action:
          type: string
          nullable: true
        error:
          type: string
        details:
          type: object
          nullable: true
          additionalProperties: true
        supported_actions:
          type: array
          nullable: true
          items:
            type: string

    IntercomConversationSummary:
      type: object
      additionalProperties: true
      properties:
        id:
          type: string
        type:
          type: string
        created_at:
          type: integer
        updated_at:
          type: integer
        state:
          type: string
        title:
          type: string

    IntercomConversation:
      type: object
      additionalProperties: true
      properties:
        id:
          type: string
        type:
          type: string
        title:
          type: string
        state:
          type: string
        conversation_parts:
          type: object
          additionalProperties: true
```

### package.json

```json
{
  "name": "@clawhub/skill-intercom-conversations-read",
  "version": "1.0.1",
  "description": "Clawhub skill that reads Intercom conversations via intercom-client: list, find, search.",
  "type": "module",
  "main": "./index.js",
  "exports": {
    ".": "./index.js"
  },
  "files": [
    "index.js",
    "openapi.yaml",
    "SKILL.md",
    "clawhub.skill.json"
  ],
  "engines": {
    "node": ">=18"
  },
  "dependencies": {
    "intercom-client": "^6.0.0"
  },
  "license": "MIT",
  "private": true
}
```

