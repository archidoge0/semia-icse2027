---
name: Fanvue
description: Manage content, chats, subscribers, and earnings on the Fanvue creator platform via OAuth 2.0 API.
---

# Fanvue API Skill

Integrate with the Fanvue creator platform to manage chats, posts, subscribers, earnings insights, and media content.

## Prerequisites

### 1. Create an OAuth Application

1. Go to the [Fanvue Developer Portal](https://fanvue.com/developers/apps)
2. Create a new OAuth application
3. Note your **Client ID** and **Client Secret**
4. Configure your **Redirect URI** (e.g., `https://your-app.com/callback`)

### 2. Environment Variables

Set these environment variables:

```bash
FANVUE_CLIENT_ID=your_client_id
FANVUE_CLIENT_SECRET=your_client_secret
FANVUE_REDIRECT_URI=https://your-app.com/callback
```

---

## Authentication

Fanvue uses **OAuth 2.0 with PKCE** (Proof Key for Code Exchange). All API requests require:

- **Authorization Header**: `Bearer <access_token>`
- **API Version Header**: `X-Fanvue-API-Version: 2025-06-26`

### OAuth Scopes

Request these scopes based on your needs:

| Scope | Access |
|-------|--------|
| `openid` | OpenID Connect authentication |
| `offline_access` | Refresh token support |
| `offline` | Offline access |
| `read:self` | Read authenticated user profile |
| `read:chat` | Read chat conversations |
| `write:chat` | Send messages, update chats |
| `read:post` | Read posts |
| `write:post` | Create posts |
| `read:creator` | Read subscriber/follower data |
| `read:media` | Read media vault |
| `write:tracking_links` | Manage campaign links |
| `read:insights` | Read earnings/analytics (creator accounts) |
| `read:subscribers` | Read subscriber lists (creator accounts) |

> **Note**: Some endpoints (subscribers, insights, earnings) require a **creator account** and may need additional scopes not listed in the public documentation.

### Quick Auth Flow

```typescript
import { randomBytes, createHash } from 'crypto';

// 1. Generate PKCE parameters
const codeVerifier = randomBytes(32).toString('base64url');
const codeChallenge = createHash('sha256')
  .update(codeVerifier)
  .digest('base64url');

// 2. Build authorization URL
const authUrl = new URL('https://auth.fanvue.com/oauth2/auth');
authUrl.searchParams.set('client_id', process.env.FANVUE_CLIENT_ID);
authUrl.searchParams.set('redirect_uri', process.env.FANVUE_REDIRECT_URI);
authUrl.searchParams.set('response_type', 'code');
authUrl.searchParams.set('scope', 'openid offline_access read:self read:chat write:chat read:post');
authUrl.searchParams.set('state', randomBytes(32).toString('hex'));
authUrl.searchParams.set('code_challenge', codeChallenge);
authUrl.searchParams.set('code_challenge_method', 'S256');

// Redirect user to: authUrl.toString()
```

```typescript
// 3. Exchange authorization code for tokens
const tokenResponse = await fetch('https://auth.fanvue.com/oauth2/token', {
  method: 'POST',
  headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  body: new URLSearchParams({
    grant_type: 'authorization_code',
    client_id: process.env.FANVUE_CLIENT_ID,
    client_secret: process.env.FANVUE_CLIENT_SECRET,
    code: authorizationCode,
    redirect_uri: process.env.FANVUE_REDIRECT_URI,
    code_verifier: codeVerifier,
  }),
});

const tokens = await tokenResponse.json();
// tokens.access_token, tokens.refresh_token
```

---

## API Base URL

All API requests go to: `https://api.fanvue.com`

### Standard Request Headers

```typescript
const headers = {
  'Authorization': `Bearer ${accessToken}`,
  'X-Fanvue-API-Version': '2025-06-26',
  'Content-Type': 'application/json',
};
```

---

## Agent Automation

These workflows are designed for AI agents automating Fanvue creator accounts.

### Accessing Images (with Signed URLs)

The basic `/media` endpoint only returns metadata. To get actual viewable URLs, use the `variants` query parameter:

```typescript
// Step 1: List all media
const list = await fetch('https://api.fanvue.com/media', { headers });
const { data } = await list.json();

// Step 2: Get signed URLs for a specific media item
const media = await fetch(
  `https://api.fanvue.com/media/${uuid}?variants=main,thumbnail,blurred`, 
  { headers }
);
const { variants } = await media.json();

// variants = [
//   { variantType: 'main', url: 'https://media.fanvue.com/private/...' },
//   { variantType: 'thumbnail', url: '...' },
//   { variantType: 'blurred', url: '...' }
// ]
```

**Variant Types:**
- `main` - Full resolution original
- `thumbnail` - Optimized preview (smaller)
- `blurred` - Censored version for teasers

### Creating a Post with Media

```typescript
// Step 1: Have existing media UUIDs from vault
const mediaIds = ['media-uuid-1', 'media-uuid-2'];

// Step 2: Create post
const response = await fetch('https://api.fanvue.com/posts', {
  method: 'POST',
  headers,
  body: JSON.stringify({
    text: 'Check out my new content! 🔥',
    mediaIds,
    audience: 'subscribers',  // or 'followers-and-subscribers'
    // Optional:
    price: null,              // Set for pay-per-view
    publishAt: null,          // Set for scheduled posts
  }),
});
```

**Audience Options:**
| Value | Who Can See |
|-------|-------------|
| `subscribers` | Paid subscribers only |
| `followers-and-subscribers` | Both free followers and subscribers |

### Sending Messages with Media

```typescript
// Get subscriber list for decision making
const subs = await fetch('https://api.fanvue.com/creators/list-subscribers', { headers });
const { data: subscribers } = await subs.json();

// Get top spenders for VIP targeting
const vips = await fetch('https://api.fanvue.com/insights/get-top-spenders', { headers });
const { data: topSpenders } = await vips.json();

// Send personalized message with media
await fetch('https://api.fanvue.com/chat-messages', {
  method: 'POST',
  headers,
  body: JSON.stringify({
    recipientUuid: subscribers[0].userUuid,
    content: 'Thanks for being a subscriber! Here\'s something special for you 💕',
    mediaIds: ['vault-media-uuid'],  // Attach media from vault
  }),
});

// Or send to multiple subscribers at once
await fetch('https://api.fanvue.com/chat-messages/mass', {
  method: 'POST',
  headers,
  body: JSON.stringify({
    recipientUuids: subscribers.map(s => s.userUuid),
    content: 'New exclusive content just dropped! 🎉',
    mediaIds: ['vault-media-uuid'],
  }),
});
```

### Agent Decision Context

For effective automation, gather this context:

```typescript
interface AutomationContext {
  // Current media in vault
  media: {
    uuid: string;
    name: string;
    type: 'image' | 'video';
    description: string;  // AI-generated caption
    signedUrl: string;    // From variants query
  }[];
  
  // Audience data
  subscribers: {
    uuid: string;
    name: string;
    subscribedAt: string;
    tier: string;
  }[];
  
  // Engagement signals
  topSpenders: {
    uuid: string;
    totalSpent: number;
  }[];
  
  // Recent earnings for trend analysis
  earnings: {
    period: string;
    total: number;
    breakdown: { type: string; amount: number }[];
  };
}
```

---

## Core Operations


### Get Current User

```typescript
const response = await fetch('https://api.fanvue.com/users/me', { headers });
const user = await response.json();
```

### List Chats

```typescript
const response = await fetch('https://api.fanvue.com/chats', { headers });
const { data, pagination } = await response.json();
```

### Send a Message

```typescript
const response = await fetch('https://api.fanvue.com/chat-messages', {
  method: 'POST',
  headers,
  body: JSON.stringify({
    recipientUuid: 'user-uuid-here',
    content: 'Hello! Thanks for subscribing!',
  }),
});
```

### Create a Post

```typescript
const response = await fetch('https://api.fanvue.com/posts', {
  method: 'POST',
  headers,
  body: JSON.stringify({
    content: 'New content available!',
    // Add media IDs, pricing, etc.
  }),
});
```

### Get Earnings

```typescript
const response = await fetch('https://api.fanvue.com/insights/get-earnings', { headers });
const earnings = await response.json();
```

### List Subscribers

```typescript
const response = await fetch('https://api.fanvue.com/creators/list-subscribers', { headers });
const { data } = await response.json();
```

---

## API Reference

See [api-reference.md](./api-reference.md) for the complete endpoint documentation.

---

## Token Refresh

Access tokens expire. Use the refresh token to get new ones:

```typescript
const response = await fetch('https://auth.fanvue.com/oauth2/token', {
  method: 'POST',
  headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  body: new URLSearchParams({
    grant_type: 'refresh_token',
    client_id: process.env.FANVUE_CLIENT_ID,
    client_secret: process.env.FANVUE_CLIENT_SECRET,
    refresh_token: currentRefreshToken,
  }),
});

const newTokens = await response.json();
```

---

## Error Handling

Common HTTP status codes:

| Status | Meaning |
|--------|---------|
| `200` | Success |
| `400` | Bad request - check your parameters |
| `401` | Unauthorized - token expired or invalid |
| `403` | Forbidden - missing required scope |
| `404` | Resource not found |
| `429` | Rate limited - slow down requests |

---

## Resources

- [Fanvue API Documentation](https://api.fanvue.com/docs)
- [OAuth 2.0 Guide](https://api.fanvue.com/docs/authentication/quick-start)
- [Developer Portal](https://fanvue.com/developers/apps)
- [Fanvue App Starter Kit](https://github.com/fanvue/fanvue-app-starter)

## [Additional Markdown]

### api-reference.md

# Fanvue API Reference

Complete endpoint documentation for the Fanvue API.

## Base URL

```
https://api.fanvue.com
```

## Required Headers

All requests must include:

```
Authorization: Bearer <access_token>
X-Fanvue-API-Version: 2025-06-26
```

---

## Users

### Get Current User

Retrieve the authenticated user's profile.

```http
GET /users/me
```

**Scope**: `read:self`

**Response**:
```json
{
  "uuid": "user-uuid",
  "username": "creator_name",
  "displayName": "Creator Name",
  "email": "creator@example.com",
  "avatarUrl": "https://...",
  "isCreator": true,
  "createdAt": "2024-01-01T00:00:00Z"
}
```

---

## Chats

### List Chats

Get all chat conversations.

```http
GET /chats
```

**Scope**: `read:chat`

**Query Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| `limit` | number | Max results per page |
| `cursor` | string | Pagination cursor |

**Response**:
```json
{
  "data": [
    {
      "userUuid": "fan-uuid",
      "username": "fan_username",
      "displayName": "Fan Name",
      "avatarUrl": "https://...",
      "lastMessage": "Hello!",
      "lastMessageAt": "2024-01-15T12:00:00Z",
      "unreadCount": 2
    }
  ],
  "pagination": {
    "nextCursor": "cursor-string"
  }
}
```

### Get Unread Counts

```http
GET /chats/unread
```

**Scope**: `read:chat`

### Create Chat

Start a new conversation.

```http
POST /chats
```

**Scope**: `write:chat`

**Body**:
```json
{
  "userUuid": "recipient-uuid"
}
```

### Update Chat

Mark as read, set nickname, etc.

```http
PATCH /chats/:userUuid
```

**Scope**: `write:chat`

**Body**:
```json
{
  "markAsRead": true,
  "nickname": "VIP Fan"
}
```

### Get Online Statuses

Check if multiple users are online.

```http
POST /chats/online-statuses
```

**Body**:
```json
{
  "userUuids": ["uuid1", "uuid2", "uuid3"]
}
```

### Get Chat Media

Get media shared in a specific chat.

```http
GET /chats/media
```

**Query Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| `userUuid` | string | Chat partner's UUID |

---

## Chat Messages

### List Messages

Get messages from a specific chat.

```http
GET /chat-messages
```

**Scope**: `read:chat`

**Query Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| `userUuid` | string | Chat partner's UUID |
| `limit` | number | Max messages |
| `cursor` | string | Pagination cursor |

**Response**:
```json
{
  "data": [
    {
      "id": "message-id",
      "content": "Message text",
      "senderUuid": "sender-uuid",
      "createdAt": "2024-01-15T12:00:00Z",
      "mediaUrls": []
    }
  ]
}
```

### Send Message

```http
POST /chat-messages
```

**Scope**: `write:chat`

**Body**:
```json
{
  "recipientUuid": "fan-uuid",
  "content": "Thanks for subscribing!",
  "mediaIds": []
}
```

### Send Mass Message

Send to multiple fans at once.

```http
POST /chat-messages/mass
```

**Scope**: `write:chat`

**Body**:
```json
{
  "recipientUuids": ["uuid1", "uuid2"],
  "content": "New content available!",
  "mediaIds": []
}
```

### Delete Message

```http
DELETE /chat-messages/:id
```

**Scope**: `write:chat`

---

## Posts

### List Posts

Get all posts by the authenticated creator.

```http
GET /posts
```

**Scope**: `read:post`

**Query Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| `limit` | number | Max results |
| `cursor` | string | Pagination cursor |

### Get Post

Get a single post by UUID.

```http
GET /posts/:uuid
```

**Scope**: `read:post`

### Create Post

```http
POST /posts
```

**Scope**: `write:post`

**Body**:
```json
{
  "content": "Check out my new content!",
  "mediaIds": ["media-uuid-1", "media-uuid-2"],
  "isPinned": false,
  "isSubscribersOnly": true,
  "price": null
}
```

### Get Post Tips

```http
GET /posts/:uuid/tips
```

### Get Post Likes

```http
GET /posts/:uuid/likes
```

### Get Post Comments

```http
GET /posts/:uuid/comments
```

---

## Creators

### List Followers

Get all followers (free follows).

```http
GET /creators/list-followers
```

**Scope**: `read:creator`

### List Subscribers

Get all active paid subscribers.

```http
GET /creators/list-subscribers
```

**Scope**: `read:creator`

**Response**:
```json
{
  "data": [
    {
      "userUuid": "subscriber-uuid",
      "username": "fan_name",
      "displayName": "Fan Name",
      "subscribedAt": "2024-01-01T00:00:00Z",
      "renewsAt": "2024-02-01T00:00:00Z",
      "tier": "premium"
    }
  ]
}
```

---

## Insights

### Get Earnings

Retrieve earnings and financial data.

```http
GET /insights/get-earnings
```

**Query Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| `period` | string | `day`, `week`, `month`, `year` |
| `startDate` | string | ISO date |
| `endDate` | string | ISO date |

### Get Top Spenders

Identify most active fans.

```http
GET /insights/get-top-spenders
```

### Get Subscriber Stats

```http
GET /insights/get-subscribers
```

### Get Fan Insights

Detailed engagement metrics.

```http
GET /insights/get-fan-insights
```

---

## Media

### List User Media

Get all uploaded media.

```http
GET /media
```

**Scope**: `read:media`

**Query Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| `limit` | number | Max results per page |
| `cursor` | string | Pagination cursor |
| `folderId` | string | Filter by vault folder |

### Get Media by UUID

Get a specific media item with optional signed URLs.

```http
GET /media/:uuid
```

**Scope**: `read:media`

**Query Parameters**:
| Parameter | Type | Description |
|-----------|------|-------------|
| `variants` | string | Comma-separated: `main`, `thumbnail`, `blurred` |

> **Important**: Without the `variants` parameter, no URLs are returned. Use `?variants=main,thumbnail,blurred` to get signed CloudFront URLs.

**Response** (with variants):
```json
{
  "uuid": "media-uuid",
  "status": "ready",
  "mediaType": "image",
  "name": "photo.jpg",
  "description": "AI-generated caption",
  "createdAt": "2024-01-15T10:30:00Z",
  "variants": [
    {
      "uuid": "variant-uuid",
      "variantType": "main",
      "width": 1088,
      "height": 1352,
      "url": "https://media.fanvue.com/private/creator-uuid/images/media-uuid?Expires=...&Signature=..."
    },
    {
      "variantType": "blurred",
      "url": "https://media.fanvue.com/private/.../blurred-images/..."
    }
  ]
}
```

### Create Upload Session

Start a multipart upload.

```http
POST /media/create-upload-session
```

**Body**:
```json
{
  "filename": "photo.jpg",
  "contentType": "image/jpeg",
  "fileSize": 1024000
}
```

### Complete Upload Session

Finalize the upload.

```http
PATCH /media/complete-upload-session
```

**Body**:
```json
{
  "uploadSessionId": "session-id",
  "parts": [
    { "partNumber": 1, "etag": "etag-value" }
  ]
}
```

---

## Vault

### List Folders

Get all vault folders.

```http
GET /vault/folders
```

**Scope**: `read:media`

### Create Folder

```http
POST /vault/folders
```

**Body**:
```json
{
  "name": "My New Folder",
  "parentFolderId": null
}
```

---

## Tracking Links

### List Tracking Links

```http
GET /tracking-links
```

**Scope**: `write:tracking_links`

### Create Tracking Link

```http
POST /tracking-links
```

**Body**:
```json
{
  "name": "Instagram Campaign",
  "destination": "profile"
}
```

### Delete Tracking Link

```http
DELETE /tracking-links/:uuid
```

---

## Pagination

Most list endpoints return paginated results:

```json
{
  "data": [...],
  "pagination": {
    "nextCursor": "cursor-string",
    "hasMore": true
  }
}
```

To get the next page, pass `?cursor=cursor-string` to the same endpoint.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "igorls",
  "slug": "fanvue",
  "displayName": "Fanvue",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769979476733,
    "commit": "https://github.com/clawdbot/skills/commit/e06e98b7f7e7a5fd83b2f0226b88b4cf0c85b178"
  },
  "history": []
}
```

### examples/auth.ts

```typescript
/**
 * Fanvue OAuth 2.0 Authentication Helper
 * 
 * This module provides a complete OAuth 2.0 with PKCE implementation
 * for authenticating with the Fanvue API.
 */

import { randomBytes, createHash } from 'crypto';

interface TokenResponse {
    access_token: string;
    refresh_token: string;
    token_type: string;
    expires_in: number;
    scope: string;
}

interface PKCEParams {
    codeVerifier: string;
    codeChallenge: string;
}

export class FanvueAuth {
    private clientId: string;
    private clientSecret: string;
    private redirectUri: string;

    private static readonly AUTH_URL = 'https://auth.fanvue.com/oauth2/auth';
    private static readonly TOKEN_URL = 'https://auth.fanvue.com/oauth2/token';

    constructor(config: {
        clientId: string;
        clientSecret: string;
        redirectUri: string;
    }) {
        this.clientId = config.clientId;
        this.clientSecret = config.clientSecret;
        this.redirectUri = config.redirectUri;
    }

    /**
     * Generate PKCE code verifier and challenge
     */
    generatePKCE(): PKCEParams {
        const codeVerifier = randomBytes(32).toString('base64url');
        const codeChallenge = createHash('sha256')
            .update(codeVerifier)
            .digest('base64url');

        return { codeVerifier, codeChallenge };
    }

    /**
     * Generate a random state parameter for CSRF protection
     */
    generateState(): string {
        return randomBytes(32).toString('hex');
    }

    /**
     * Build the authorization URL for user redirect
     */
    getAuthorizationUrl(options: {
        codeChallenge: string;
        state: string;
        scopes?: string[];
    }): string {
        const defaultScopes = [
            'openid',
            'offline_access',
            'offline',
            'read:self',
        ];

        const scopes = options.scopes || defaultScopes;

        const url = new URL(FanvueAuth.AUTH_URL);
        url.searchParams.set('client_id', this.clientId);
        url.searchParams.set('redirect_uri', this.redirectUri);
        url.searchParams.set('response_type', 'code');
        url.searchParams.set('scope', scopes.join(' '));
        url.searchParams.set('state', options.state);
        url.searchParams.set('code_challenge', options.codeChallenge);
        url.searchParams.set('code_challenge_method', 'S256');

        return url.toString();
    }

    /**
     * Exchange authorization code for tokens
     * Note: Fanvue requires client_secret_basic (HTTP Basic Auth)
     */
    async exchangeCode(options: {
        code: string;
        codeVerifier: string;
    }): Promise<TokenResponse> {
        // Fanvue requires client_secret_basic auth method
        const basicAuth = Buffer.from(`${this.clientId}:${this.clientSecret}`).toString('base64');

        const response = await fetch(FanvueAuth.TOKEN_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'Authorization': `Basic ${basicAuth}`,
            },
            body: new URLSearchParams({
                grant_type: 'authorization_code',
                code: options.code,
                redirect_uri: this.redirectUri,
                code_verifier: options.codeVerifier,
            }),
        });

        if (!response.ok) {
            const error = await response.text();
            throw new Error(`Token exchange failed: ${error}`);
        }

        return response.json();
    }

    /**
     * Refresh an expired access token
     */
    async refreshToken(refreshToken: string): Promise<TokenResponse> {
        const response = await fetch(FanvueAuth.TOKEN_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            body: new URLSearchParams({
                grant_type: 'refresh_token',
                client_id: this.clientId,
                client_secret: this.clientSecret,
                refresh_token: refreshToken,
            }),
        });

        if (!response.ok) {
            const error = await response.text();
            throw new Error(`Token refresh failed: ${error}`);
        }

        return response.json();
    }
}

// Usage example:
/*
const auth = new FanvueAuth({
  clientId: process.env.FANVUE_CLIENT_ID!,
  clientSecret: process.env.FANVUE_CLIENT_SECRET!,
  redirectUri: process.env.FANVUE_REDIRECT_URI!,
});

// Step 1: Generate PKCE and state
const pkce = auth.generatePKCE();
const state = auth.generateState();

// Store these in session for callback verification
// session.codeVerifier = pkce.codeVerifier;
// session.state = state;

// Step 2: Redirect user to auth URL
const authUrl = auth.getAuthorizationUrl({
  codeChallenge: pkce.codeChallenge,
  state,
  scopes: ['openid', 'offline_access', 'read:self', 'read:chat', 'write:chat'],
});
// res.redirect(authUrl);

// Step 3: In callback handler, exchange code for tokens
// const code = req.query.code;
// const tokens = await auth.exchangeCode({
//   code,
//   codeVerifier: session.codeVerifier,
// });

// Step 4: Use tokens for API requests
// const response = await fetch('https://api.fanvue.com/users/me', {
//   headers: {
//     'Authorization': `Bearer ${tokens.access_token}`,
//     'X-Fanvue-API-Version': '2025-06-26',
//   },
// });
*/
```

### examples/chat-operations.ts

```typescript
/**
 * Fanvue Chat Operations
 * 
 * Examples for managing chats and messages via the Fanvue API.
 */

const API_BASE = 'https://api.fanvue.com';
const API_VERSION = '2025-06-26';

function getHeaders(accessToken: string): HeadersInit {
    return {
        'Authorization': `Bearer ${accessToken}`,
        'X-Fanvue-API-Version': API_VERSION,
        'Content-Type': 'application/json',
    };
}

// ============================================
// CHAT OPERATIONS
// ============================================

/**
 * List all chat conversations
 */
export async function listChats(accessToken: string, options?: {
    limit?: number;
    cursor?: string;
}) {
    const url = new URL(`${API_BASE}/chats`);
    if (options?.limit) url.searchParams.set('limit', String(options.limit));
    if (options?.cursor) url.searchParams.set('cursor', options.cursor);

    const response = await fetch(url, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Get unread message counts
 */
export async function getUnreadCounts(accessToken: string) {
    const response = await fetch(`${API_BASE}/chats/unread`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Mark a chat as read
 */
export async function markChatAsRead(accessToken: string, userUuid: string) {
    const response = await fetch(`${API_BASE}/chats/${userUuid}`, {
        method: 'PATCH',
        headers: getHeaders(accessToken),
        body: JSON.stringify({ markAsRead: true }),
    });

    return response.json();
}

/**
 * Set a nickname for a fan
 */
export async function setFanNickname(accessToken: string, userUuid: string, nickname: string) {
    const response = await fetch(`${API_BASE}/chats/${userUuid}`, {
        method: 'PATCH',
        headers: getHeaders(accessToken),
        body: JSON.stringify({ nickname }),
    });

    return response.json();
}

/**
 * Check online status for multiple users
 */
export async function getOnlineStatuses(accessToken: string, userUuids: string[]) {
    const response = await fetch(`${API_BASE}/chats/online-statuses`, {
        method: 'POST',
        headers: getHeaders(accessToken),
        body: JSON.stringify({ userUuids }),
    });

    return response.json();
}

// ============================================
// MESSAGE OPERATIONS
// ============================================

/**
 * Get messages from a specific chat
 */
export async function getMessages(accessToken: string, userUuid: string, options?: {
    limit?: number;
    cursor?: string;
}) {
    const url = new URL(`${API_BASE}/chat-messages`);
    url.searchParams.set('userUuid', userUuid);
    if (options?.limit) url.searchParams.set('limit', String(options.limit));
    if (options?.cursor) url.searchParams.set('cursor', options.cursor);

    const response = await fetch(url, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Send a message to a single user
 */
export async function sendMessage(accessToken: string, options: {
    recipientUuid: string;
    content: string;
    mediaIds?: string[];
}) {
    const response = await fetch(`${API_BASE}/chat-messages`, {
        method: 'POST',
        headers: getHeaders(accessToken),
        body: JSON.stringify({
            recipientUuid: options.recipientUuid,
            content: options.content,
            mediaIds: options.mediaIds || [],
        }),
    });

    return response.json();
}

/**
 * Send a mass message to multiple users
 */
export async function sendMassMessage(accessToken: string, options: {
    recipientUuids: string[];
    content: string;
    mediaIds?: string[];
}) {
    const response = await fetch(`${API_BASE}/chat-messages/mass`, {
        method: 'POST',
        headers: getHeaders(accessToken),
        body: JSON.stringify({
            recipientUuids: options.recipientUuids,
            content: options.content,
            mediaIds: options.mediaIds || [],
        }),
    });

    return response.json();
}

/**
 * Delete a message
 */
export async function deleteMessage(accessToken: string, messageId: string) {
    const response = await fetch(`${API_BASE}/chat-messages/${messageId}`, {
        method: 'DELETE',
        headers: getHeaders(accessToken),
    });

    return response.ok;
}

// ============================================
// USAGE EXAMPLES
// ============================================

/*
// List recent chats
const chats = await listChats(accessToken, { limit: 20 });
console.log(`You have ${chats.data.length} conversations`);

// Get unread count
const unread = await getUnreadCounts(accessToken);
console.log(`Unread messages: ${unread.unreadCount}`);

// Send a welcome message to a new subscriber
await sendMessage(accessToken, {
  recipientUuid: 'new-subscriber-uuid',
  content: 'Welcome to my page! Thanks for subscribing 💕',
});

// Send announcement to all subscribers
const subscribers = await listSubscribers(accessToken);
const subscriberUuids = subscribers.data.map(s => s.userUuid);

await sendMassMessage(accessToken, {
  recipientUuids: subscriberUuids,
  content: 'New exclusive content just dropped! Check it out 🔥',
});
*/
```

### examples/insights.ts

```typescript
/**
 * Fanvue Insights & Analytics
 * 
 * Examples for retrieving earnings, subscriber stats, and fan insights.
 */

const API_BASE = 'https://api.fanvue.com';
const API_VERSION = '2025-06-26';

function getHeaders(accessToken: string): HeadersInit {
    return {
        'Authorization': `Bearer ${accessToken}`,
        'X-Fanvue-API-Version': API_VERSION,
        'Content-Type': 'application/json',
    };
}

// ============================================
// EARNINGS & FINANCIAL DATA
// ============================================

/**
 * Get earnings data
 */
export async function getEarnings(accessToken: string, options?: {
    period?: 'day' | 'week' | 'month' | 'year';
    startDate?: string;
    endDate?: string;
}) {
    const url = new URL(`${API_BASE}/insights/get-earnings`);
    if (options?.period) url.searchParams.set('period', options.period);
    if (options?.startDate) url.searchParams.set('startDate', options.startDate);
    if (options?.endDate) url.searchParams.set('endDate', options.endDate);

    const response = await fetch(url, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Get top spenders (most active fans)
 */
export async function getTopSpenders(accessToken: string) {
    const response = await fetch(`${API_BASE}/insights/get-top-spenders`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

// ============================================
// SUBSCRIBER ANALYTICS
// ============================================

/**
 * Get subscriber count statistics
 */
export async function getSubscriberStats(accessToken: string) {
    const response = await fetch(`${API_BASE}/insights/get-subscribers`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Get detailed fan insights and engagement metrics
 */
export async function getFanInsights(accessToken: string) {
    const response = await fetch(`${API_BASE}/insights/get-fan-insights`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

// ============================================
// TRACKING LINKS (CAMPAIGN ANALYTICS)
// ============================================

/**
 * List all tracking/campaign links
 */
export async function listTrackingLinks(accessToken: string) {
    const response = await fetch(`${API_BASE}/tracking-links`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Create a new tracking link
 */
export async function createTrackingLink(accessToken: string, options: {
    name: string;
    destination?: 'profile' | 'subscription';
}) {
    const response = await fetch(`${API_BASE}/tracking-links`, {
        method: 'POST',
        headers: getHeaders(accessToken),
        body: JSON.stringify({
            name: options.name,
            destination: options.destination || 'profile',
        }),
    });

    return response.json();
}

/**
 * Delete a tracking link
 */
export async function deleteTrackingLink(accessToken: string, linkUuid: string) {
    const response = await fetch(`${API_BASE}/tracking-links/${linkUuid}`, {
        method: 'DELETE',
        headers: getHeaders(accessToken),
    });

    return response.ok;
}

// ============================================
// USAGE EXAMPLES
// ============================================

/*
// Get this month's earnings
const monthlyEarnings = await getEarnings(accessToken, { period: 'month' });
console.log(`This month: $${monthlyEarnings.total}`);

// Get earnings for a specific date range
const customEarnings = await getEarnings(accessToken, {
  startDate: '2024-01-01',
  endDate: '2024-01-31',
});
console.log(`January earnings: $${customEarnings.total}`);

// Identify your top supporters
const topSpenders = await getTopSpenders(accessToken);
console.log('Top fans:');
topSpenders.data.slice(0, 5).forEach((fan, i) => {
  console.log(`${i + 1}. ${fan.displayName} - $${fan.totalSpent}`);
});

// Get subscriber growth stats
const subStats = await getSubscriberStats(accessToken);
console.log(`Total subscribers: ${subStats.total}`);
console.log(`New this week: ${subStats.newThisWeek}`);
console.log(`Churn rate: ${subStats.churnRate}%`);

// Create campaign tracking links
const instagramLink = await createTrackingLink(accessToken, {
  name: 'Instagram Bio',
  destination: 'profile',
});
console.log(`Track Instagram traffic: ${instagramLink.url}`);

const twitterLink = await createTrackingLink(accessToken, {
  name: 'Twitter Promo',
  destination: 'subscription',
});
console.log(`Track Twitter subs: ${twitterLink.url}`);

// Review campaign performance
const campaigns = await listTrackingLinks(accessToken);
campaigns.data.forEach(link => {
  console.log(`${link.name}: ${link.clicks} clicks, ${link.conversions} conversions`);
});
*/
```

### examples/post-operations.ts

```typescript
/**
 * Fanvue Post Operations
 * 
 * Examples for creating and managing content posts.
 */

const API_BASE = 'https://api.fanvue.com';
const API_VERSION = '2025-06-26';

function getHeaders(accessToken: string): HeadersInit {
    return {
        'Authorization': `Bearer ${accessToken}`,
        'X-Fanvue-API-Version': API_VERSION,
        'Content-Type': 'application/json',
    };
}

// ============================================
// POST OPERATIONS
// ============================================

/**
 * List all posts by the authenticated creator
 */
export async function listPosts(accessToken: string, options?: {
    limit?: number;
    cursor?: string;
}) {
    const url = new URL(`${API_BASE}/posts`);
    if (options?.limit) url.searchParams.set('limit', String(options.limit));
    if (options?.cursor) url.searchParams.set('cursor', options.cursor);

    const response = await fetch(url, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Get a single post by UUID
 */
export async function getPost(accessToken: string, postUuid: string) {
    const response = await fetch(`${API_BASE}/posts/${postUuid}`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Create a new post
 */
export async function createPost(accessToken: string, options: {
    content: string;
    mediaIds?: string[];
    isPinned?: boolean;
    isSubscribersOnly?: boolean;
    price?: number | null;
}) {
    const response = await fetch(`${API_BASE}/posts`, {
        method: 'POST',
        headers: getHeaders(accessToken),
        body: JSON.stringify({
            content: options.content,
            mediaIds: options.mediaIds || [],
            isPinned: options.isPinned || false,
            isSubscribersOnly: options.isSubscribersOnly ?? true,
            price: options.price ?? null,
        }),
    });

    return response.json();
}

/**
 * Get tips received on a post
 */
export async function getPostTips(accessToken: string, postUuid: string) {
    const response = await fetch(`${API_BASE}/posts/${postUuid}/tips`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Get users who liked a post
 */
export async function getPostLikes(accessToken: string, postUuid: string) {
    const response = await fetch(`${API_BASE}/posts/${postUuid}/likes`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * Get comments on a post
 */
export async function getPostComments(accessToken: string, postUuid: string) {
    const response = await fetch(`${API_BASE}/posts/${postUuid}/comments`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

// ============================================
// SUBSCRIBER/FOLLOWER OPERATIONS
// ============================================

/**
 * List all followers (free follows)
 */
export async function listFollowers(accessToken: string) {
    const response = await fetch(`${API_BASE}/creators/list-followers`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

/**
 * List all active subscribers (paid)
 */
export async function listSubscribers(accessToken: string) {
    const response = await fetch(`${API_BASE}/creators/list-subscribers`, {
        headers: getHeaders(accessToken),
    });

    return response.json();
}

// ============================================
// USAGE EXAMPLES
// ============================================

/*
// Create a free post visible to everyone
const freePost = await createPost(accessToken, {
  content: 'Hey everyone! Check out my profile for exclusive content 💕',
  isSubscribersOnly: false,
});
console.log(`Created post: ${freePost.uuid}`);

// Create a subscribers-only post
const exclusivePost = await createPost(accessToken, {
  content: 'Exclusive content for my amazing subscribers! 🔥',
  mediaIds: ['media-uuid-1', 'media-uuid-2'],
  isSubscribersOnly: true,
});

// Create a PPV (pay-per-view) post
const ppvPost = await createPost(accessToken, {
  content: 'Special content available for purchase! 🎁',
  mediaIds: ['premium-media-uuid'],
  isSubscribersOnly: false,
  price: 9.99,
});

// Get engagement stats for a post
const likes = await getPostLikes(accessToken, ppvPost.uuid);
const tips = await getPostTips(accessToken, ppvPost.uuid);
console.log(`Post has ${likes.data.length} likes and tips totaling $${tips.total}`);

// Get subscriber count
const subscribers = await listSubscribers(accessToken);
const followers = await listFollowers(accessToken);
console.log(`Stats: ${subscribers.data.length} subscribers, ${followers.data.length} followers`);
*/
```

### schemas/responses.ts

```typescript
/**
 * Fanvue API TypeScript Type Definitions
 * 
 * Type definitions for API responses.
 */

// ============================================
// USER TYPES
// ============================================

export interface FanvueUser {
    uuid: string;
    username: string;
    displayName: string;
    email?: string;
    avatarUrl?: string;
    isCreator: boolean;
    createdAt: string;
}

// ============================================
// CHAT TYPES
// ============================================

export interface Chat {
    userUuid: string;
    username: string;
    displayName: string;
    avatarUrl?: string;
    lastMessage?: string;
    lastMessageAt?: string;
    unreadCount: number;
    nickname?: string;
}

export interface ChatMessage {
    id: string;
    content: string;
    senderUuid: string;
    recipientUuid: string;
    createdAt: string;
    mediaUrls: string[];
    isRead: boolean;
}

export interface UnreadCounts {
    unreadChats: number;
    unreadMessages: number;
    unreadNotifications: number;
}

// ============================================
// POST TYPES
// ============================================

export interface Post {
    uuid: string;
    content: string;
    mediaUrls: string[];
    mediaIds: string[];
    isPinned: boolean;
    isSubscribersOnly: boolean;
    price?: number;
    likesCount: number;
    commentsCount: number;
    tipsTotal: number;
    createdAt: string;
    updatedAt: string;
}

export interface PostLike {
    userUuid: string;
    username: string;
    displayName: string;
    avatarUrl?: string;
    likedAt: string;
}

export interface PostComment {
    id: string;
    userUuid: string;
    username: string;
    displayName: string;
    avatarUrl?: string;
    content: string;
    createdAt: string;
}

export interface PostTip {
    userUuid: string;
    username: string;
    displayName: string;
    amount: number;
    createdAt: string;
}

// ============================================
// SUBSCRIBER/FOLLOWER TYPES
// ============================================

export interface Subscriber {
    userUuid: string;
    username: string;
    displayName: string;
    avatarUrl?: string;
    subscribedAt: string;
    renewsAt: string;
    tier?: string;
    totalSpent?: number;
}

export interface Follower {
    userUuid: string;
    username: string;
    displayName: string;
    avatarUrl?: string;
    followedAt: string;
}

// ============================================
// INSIGHTS TYPES
// ============================================

export interface Earnings {
    total: number;
    subscriptions: number;
    tips: number;
    ppv: number;
    messages: number;
    period: string;
    startDate: string;
    endDate: string;
}

export interface TopSpender {
    userUuid: string;
    username: string;
    displayName: string;
    avatarUrl?: string;
    totalSpent: number;
    subscriptionSpent: number;
    tipsSpent: number;
    ppvSpent: number;
}

export interface SubscriberStats {
    total: number;
    active: number;
    expired: number;
    newThisWeek: number;
    newThisMonth: number;
    churnRate: number;
}

export interface FanInsights {
    totalFans: number;
    activeFans: number;
    averageEngagement: number;
    topCountries: Array<{ country: string; count: number }>;
}

// ============================================
// MEDIA TYPES
// ============================================

export interface MediaItem {
    id: string;
    type: 'image' | 'video';
    url: string;
    thumbnailUrl?: string;
    filename: string;
    fileSize: number;
    createdAt: string;
    folderId?: string;
}

export interface VaultFolder {
    id: string;
    name: string;
    parentFolderId?: string;
    itemCount: number;
    createdAt: string;
}

export interface UploadSession {
    uploadSessionId: string;
    uploadUrl: string;
    parts: Array<{
        partNumber: number;
        uploadUrl: string;
    }>;
}

// ============================================
// TRACKING LINK TYPES
// ============================================

export interface TrackingLink {
    uuid: string;
    name: string;
    url: string;
    destination: 'profile' | 'subscription';
    clicks: number;
    conversions: number;
    createdAt: string;
}

// ============================================
// PAGINATION TYPES
// ============================================

export interface PaginatedResponse<T> {
    data: T[];
    pagination: {
        nextCursor?: string;
        hasMore: boolean;
    };
}

// ============================================
// TOKEN TYPES
// ============================================

export interface TokenResponse {
    access_token: string;
    refresh_token: string;
    token_type: 'Bearer';
    expires_in: number;
    scope: string;
}
```

