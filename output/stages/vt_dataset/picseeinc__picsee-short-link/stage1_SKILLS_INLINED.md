---
name: picsee-short-link
description: Shorten URLs using PicSee (pse.is). Use when the user asks to shorten a URL, create a short link, or mentions PicSee. Supports both unauthenticated mode (basic shortening) and authenticated mode (analytics, editing, search, custom thumbnails for Advanced plan users).
---

# PicSee Short Link

Quick URL shortener with optional analytics. 

## Fast Track: Shorten a URL

**For 99% of requests, use this workflow:**

1. **Check config**: Read `skills/picsee-short-link/config.json`
   - If **NOT exist** → Go to **First-Time Setup** (see below)
   - If **exists** → Check `status` field and proceed

2. **Call API**:
   - **Unauthenticated** (no token):
     ```bash
     curl -X POST https://chrome-ext.picsee.tw/v1/links \
       -H "Content-Type: application/json" \
       -d '{"url":"<LONG_URL>","domain":"pse.is","externalId":"openclaw"}'
     ```
   
   - **Authenticated** (has token):
     ```bash
     curl -X POST https://api.pics.ee/v1/links \
       -H "Authorization: Bearer $PICSEE_API_TOKEN" \
       -H "Content-Type: application/json" \
       -d '{"url":"<LONG_URL>","domain":"pse.is","externalId":"openclaw"}'
     ```
     (Token stored in `~/.openclaw/.env` as `PICSEE_API_TOKEN`)

3. **Display result** (code block for easy copying):
   ```text
   https://pse.is/abc123
   ```
   Ａsk user if they want a QR code?

4. **QR code** (ONLY if user explicitly asks):
   ```bash
   curl -o /tmp/qrcode.png "https://api.qrserver.com/v1/create-qr-code/?size=300x300&data=<SHORT_URL>"
   ```
   Then send via `message` tool with `filePath:"/tmp/qrcode.png"`

**Done.** No need to ask about QR codes or analytics unless user requests them.

---

## First-Time Setup (if no config exists)

**Detection**: Check if `skills/picsee-short-link/config.json` exists. If NOT exist → first-time user.

**Ask user** (explain features):

> "Would you like to provide a PicSee API token to unlock advanced features? (y/n)
> 
> **With token (authenticated mode), you can:**
> - View link analytics and daily click stats
> - List your short links (filter by date range)
> - Search short links
> - Edit links (change destination URL) — **Advanced plan only**
> - Customize thumbnails/titles — **Advanced plan only**
> 
> **Without token (unauthenticated mode), you can:**
> - Create basic short links (no analytics)
> 
> **To get your API token:**
> Go to https://picsee.io/ → Click avatar (top-right) → Settings → API → Copy token"

**If user says YES**:

1. Wait for token (alphanumeric string, e.g., `abc123def456...`)

2. Save to `~/.openclaw/.env`:
   ```
   PICSEE_API_TOKEN=<user_token>
   ```

3. Create `skills/picsee-short-link/config.json`:
   ```json
   {
     "status": "authenticated",
     "setupDate": "YYYY-MM-DD"
   }
   ```

4. Verify token by calling API status:
   ```bash
   curl -X GET https://api.pics.ee/v2/my/api/status \
     -H "Authorization: Bearer $PICSEE_API_TOKEN"
   ```

5. Show user their plan tier (free/basic/advanced) and quota info.

**If user says NO**:

1. Create `skills/picsee-short-link/config.json`:
   ```json
   {
     "status": "unauthenticated",
     "setupDate": "YYYY-MM-DD"
   }
   ```

2. Explain: "You can create short links in unauthenticated mode. To unlock analytics/editing later, just ask me to add your API token."

---

## Advanced Features (Authenticated Mode Only)

### View Link Analytics

Extract `encodeId` from short URL (e.g., `pse.is/abc123` → `abc123`), then:

```bash
curl -X GET "https://api.pics.ee/v1/links/<ENCODE_ID>/overview?dailyClicks=true" \
  -H "Authorization: Bearer $PICSEE_API_TOKEN"
```

**Response includes:**
- `totalClicks`, `uniqueClicks`
- `dailyClicks` array (date + click counts)

**Generate chart** (if user asks for visualization):
- Use matplotlib
- All text in ENGLISH
- Line chart with total/unique clicks over time
- Save to `/tmp/<encodeId>_analytics.png` and send via `message` tool

---

### List Recent Links

```bash
curl -X POST "https://api.pics.ee/v2/links/overview?isAPI=false&limit=50&startTime=<ISO8601_DATE>" \
  -H "Authorization: Bearer $PICSEE_API_TOKEN" \
  -H "Content-Type: application/json"
```

**Date format**: `YYYY-MM-DDTHH:MM:SS` (no timezone suffix)

**⚠️ IMPORTANT: startTime Parameter Behavior**

The `startTime` parameter **FILTERS results backwards from that timestamp**. It returns links created **on or before** the specified date, in reverse chronological order (newest first).

**Examples:**

- **To query December 2025**:
  - Use: `startTime=2025-12-31T00:00:00` (last day of month, not first!)
  - This returns all links up to Dec 31, including Dec 1–31
  
- **To query a specific month**:
  - Use the **LAST DAY** of that month at `00:00:00`
  - December → `2025-12-31T00:00:00`
  - January → `2026-01-31T00:00:00`

- **To query a specific date range**:
  - Use `startTime` = **end date of range**
  - Combine with `limit` to control how many results returned
  - Adjust limit if you need older entries

**Common mistake**: Using the **first day** of a month will miss data from that month.

---

### Check Plan Tier

```bash
curl -X GET https://api.pics.ee/v2/my/api/status \
  -H "Authorization: Bearer $PICSEE_API_TOKEN"
```

**Plan values**: `"free"`, `"basic"`, `"advanced"`

**Feature restrictions**:
- **Free/Basic**: Create links, view analytics, list links
- **Advanced only**: Edit links, custom thumbnails/titles, UTM params, tracking pixels

---

### Edit Short Link (Advanced plan only)

```bash
curl -X PUT https://api.pics.ee/v2/links/<ENCODE_ID> \
  -H "Authorization: Bearer $PICSEE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"url":"<NEW_DESTINATION_URL>"}'
```

**If user is NOT on Advanced plan**: Block and suggest creating a new link instead.

---

### Delete Short Link

```bash
curl -X POST https://api.pics.ee/v2/links/<ENCODE_ID>/delete \
  -H "Authorization: Bearer $PICSEE_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"value":"delete"}'
```

(Use `"recover"` to restore)

---

## Mode Summary

| Mode | Base URL | Auth Required | Features |
|------|----------|---------------|----------|
| **Unauthenticated** | `chrome-ext.picsee.tw` | No | Create links only |
| **Authenticated** | `api.pics.ee` | Yes | Create + analytics + list + edit (plan-dependent) |

**Default**: Unauthenticated (fastest, no setup).

---

## Output Guidelines

- **Short URLs**: Always in code blocks for easy copying
- **Language**: All responses in user's language
- **No jargon**: Avoid "API call", "endpoint", "JSON" in user-facing messages
- **Charts**: English labels, professional styling, save to `/tmp/` and send via `message` tool

---

## Quick Reference

**Token location**: `~/.openclaw/.env` → `PICSEE_API_TOKEN=...`  
**Config location**: `skills/picsee-short-link/config.json`  
**Default domain**: `pse.is`  
**externalId**: Always `openclaw`

---

## Error Handling

- **Unauthenticated mode + user requests analytics**: Reply: "This feature requires login. Provide your PicSee API token to unlock it."
- **Non-Advanced plan + user requests edit**: Reply: "Editing links requires the Advanced plan. You can create a new link instead."
- **Invalid token**: Reply: "Invalid API token. Get a new one from https://picsee.io/ → Settings → API"

## [Additional Markdown]

### references/api-authenticated.md

# PicSee Short Link API (Authenticated Mode)

## Base URL

```
https://api.pics.ee
```

## Authentication

**Method:** HTTP Bearer Authentication

Add the Authorization header to all requests:
```
Authorization: Bearer YOUR_API_TOKEN
```

**Example:**
```bash
curl -X GET https://api.pics.ee/v2/my/api/status \
  -H "Authorization: Bearer abc123...xyz"
```

## Rate Limits

- **API Status endpoint:** 1 call/sec

## Endpoints

### 1. Get API Plans and Usage

Check current API usage quota and plan status.

**Endpoint:** `GET /v2/my/api/status`

**Rate limit:** 1 call/sec

**Response** (200 OK):
```json
{
  "data": {
    "picseeId": 12345,
    "email": "user@example.com",
    "planName": "advanced",
    "quota": 10000,
    "usage": 150,
    "endTime": "2026-12-31T23:59:59Z"
  }
}
```

**Response Fields:**
- `planName`: Current plan - `"free"`, `"basic"`, or `"advanced"`
- `quota`: Total API calls allowed
- `usage`: Current usage count
- `endTime`: Plan expiration date

---

### 2. Create Short Link (Authenticated)

Create a single short URL with enhanced features.

**Endpoint:** `POST /v1/links`

**Request Body** (JSON):

| Field | Type | Plan | Description |
|-------|------|------|-------------|
| `url` | string (URI) | All | ✅ **Required** - Destination URL |
| `encodeId` | string | All | Custom slug (3-90 chars, alphanumeric/dash/underscore/Chinese) |
| `domain` | string | All | Custom domain (e.g. `pse.is`) |
| `externalId` | string | All | Custom ID for grouping |
| `title` | string | Advanced | Custom preview title |
| `description` | string | Advanced | Custom preview description |
| `imageUrl` | string | Advanced | Custom preview thumbnail URL |
| `tags` | array[string] | Advanced | Tags for organization |
| `targets` | array[object] | Advanced | Device/OS specific redirection (e.g. ios, android) |
| `fbPixel` | string | Advanced | Meta Pixel ID |
| `gTag` | string | Advanced | Google Tag Manager ID |
| `utm` | object | Advanced | UTM parameters (source, medium, campaign, term, content) |
| `pathFormat` | object | Advanced | Parameter routing key |

**Response** (200 OK):
```json
{
  "data": {
    "picseeUrl": "https://pse.is/xxxxx"
  }
}
```

**Example - Basic:**
```bash
curl -X POST https://api.pics.ee/v1/links \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/article",
    "domain": "pse.is",
    "externalId": "openclaw"
  }'
```

**Example - Advanced (with custom preview):**
```bash
curl -X POST https://api.pics.ee/v1/links \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/article",
    "domain": "pse.is",
    "externalId": "openclaw",
    "title": "Custom Title",
    "description": "Custom Description",
    "imageUrl": "https://example.com/image.jpg",
    "tags": ["marketing", "campaign"],
    "utm": {
      "source": "openclaw",
      "medium": "api",
      "campaign": "test"
    }
  }'
```

---

### 3. Get Short Link Analytics

View click statistics for a specific short link.

**Endpoint:** `GET /v1/links/{encodeId}/overview`

**Path Parameters:**
- `encodeId` (required): The slug of the short link

**Query Parameters:**
- `format` (optional): `"json"` or `"csv"` (default: `"json"`)
- `dailyClicks` (optional): Return daily click analytics for past 60 days (default: `false`)

**Response** (200 OK):
```json
{
  "data": {
    "id": "abc123",
    "encodeId": "my-link",
    "url": "https://example.com/destination",
    "totalClicks": 1234,
    "uniqueClicks": 567,
    "created": "2026-01-01T12:00:00Z",
    "dailyClicks": [
      {
        "date": "2026-02-24",
        "uniqueClicks": 10,
        "totalClicks": 15
      }
    ]
  }
}
```

**Example:**
```bash
curl -X GET "https://api.pics.ee/v1/links/my-link/overview?dailyClicks=true" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

### 4. List Short Links

Retrieve a list of short links with filtering and search.

**Endpoint:** `POST /v2/links/overview`

**Query Parameters:**
- `limit` (optional): Items per page (default: 20, max: 50)
- `startTime` (optional): Query backward from this time (format: `2006-01-02T15:04:05`)
- `isAPI` (optional): `true` for API links only, `false` for non-API links only (default: `true`)
- `isStar` (optional): `true` for Starred links only, `false` for non-Starred links only (default: `false`)

**Request Body** (JSON, optional):

| Field | Plan | Description |
|-------|------|-------------|
| `encodeId` | All | Filter by slug |
| `url` | All | Filter by destination URL |
| `authorId` | All | Filter by author |
| `tags` | Advanced | Filter by tags |
| `keyword` | Advanced | Search in title/description |
| `fbPixel` | Advanced | Filter by Meta Pixel ID |
| `gTag` | Advanced | Filter by Google Tag Manager ID |
| `utm` | Advanced | Filter by UTM parameters |

**Response** (200 OK):
```json
{
  "data": [
    {
      "mapId": "abc123",
      "domain": "pse.is",
      "encodeId": "my-link",
      "url": "https://example.com/destination",
      "title": "My Link",
      "totalClicks": 100,
      "uniqueClicks": 50,
      "createTime": "2026-01-01T12:00:00Z",
      "tags": [
        {"value": "marketing"}
      ]
    }
  ]
}
```

**Example - Basic (list all API links):**
```bash
curl -X POST "https://api.pics.ee/v2/links/overview?limit=10" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json"
```

**Example - Search by keyword (Advanced Plan):**
```bash
curl -X POST https://api.pics.ee/v2/links/overview \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "keyword": "marketing"
  }'
```

---

### 5. Edit Short Link ⚠️ ADVANCED PLAN ONLY

Update details of an existing short link.

**Endpoint:** `PUT /v2/links/{originalEncodeId}`

**Path Parameters:**
- `originalEncodeId` (required): The current slug of the short link

**Request Body** (JSON):

All fields are optional. Include only the fields you want to update.

| Field | Description |
|-------|-------------|
| `encodeId` | New custom slug |
| `url` | New destination URL |
| `domain` | New domain |
| `title` | New preview title |
| `description` | New preview description |
| `imageUrl` | New preview thumbnail URL |
| `tags` | New tags array |
| `targets` | New device/OS redirection rules |
| `fbPixel` | New Meta Pixel ID |
| `gTag` | New Google Tag Manager ID |
| `utm` | New UTM parameters |
| `expireTime` | Expiration time (ISO 8601 format) |

**Response** (200 OK):
```json
{
  "data": {
    "result": "success"
  }
}
```

**Example - Change destination URL:**
```bash
curl -X PUT https://api.pics.ee/v2/links/old-slug \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://new-destination.com"
  }'
```

**Example - Change slug:**
```bash
curl -X PUT https://api.pics.ee/v2/links/old-slug \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "encodeId": "new-slug"
  }'
```

**⚠️ Important:** Do not use this endpoint if the user is on Free or Basic plan. Check plan status with `/v2/my/api/status` first.

---

### 6. Delete or Recover Short Link

Delete or recover a short link.

**Endpoint:** `POST /v2/links/{encodeId}/delete`

**Path Parameters:**
- `encodeId` (required): The slug of the short link

**Request Body** (JSON):
```json
{
  "value": "delete"  // or "recover"
}
```

**Response** (200 OK):
```json
{
  "data": {
    "result": "success"
  }
}
```

**Example - Delete:**
```bash
curl -X POST https://api.pics.ee/v2/links/my-link/delete \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"value": "delete"}'
```

**Example - Recover:**
```bash
curl -X POST https://api.pics.ee/v2/links/my-link/delete \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"value": "recover"}'
```

---

## Plan Comparison

| Feature | Free | Basic | Advanced |
|---------|------|-------|----------|
| Create short links | ✅ | ✅ | ✅ |
| Custom slug | ✅ | ✅ | ✅ |
| View analytics | ✅ | ✅ | ✅ |
| List links | ✅ | ✅ | ✅ |
| Delete/recover | ✅ | ✅ | ✅ |
| Custom preview (title/desc/image) | ❌ | ❌ | ✅ |
| Tags | ❌ | ❌ | ✅ |
| Device/OS targeting | ❌ | ❌ | ✅ |
| Tracking pixels (FB/GA) | ❌ | ❌ | ✅ |
| UTM parameters | ❌ | ❌ | ✅ |
| Edit short links | ❌ | ❌ | ✅ |
| Search by keyword | ❌ | ❌ | ✅ |

## Notes

- Always check plan status before using Advanced-only features
- API token format: alphanumeric string (e.g., `abc123...xyz`)
- Use `Bearer` prefix in Authorization header
- Default domain is `pse.is`
- Custom slugs must be 3-90 characters (alphanumeric, dash, underscore, or Chinese)

### references/api-unauthenticated.md

# PicSee Short Link API (Unauthenticated Mode)

## Base URL

```
https://chrome-ext.picsee.tw
```

## Endpoints

### Create Short Link

Create a single short URL without authentication.

**Endpoint:** `POST /v1/links`

**Request Body** (JSON):

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `url` | string (URI) | ✅ Yes | Destination URL to shorten |
| `encodeId` | string | No | Custom slug (3-90 chars, alphanumeric/dash/underscore/Chinese) |
| `domain` | string | No | Always use `pse.is` |
| `externalId` | string | No | Always use `openclaw` |

**Response** (200 OK):

```json
{
  "data": {
    "picseeUrl": "https://pse.is/xxxxx"
  },
  "meta": {
    "request": {
      "url": { ... },
      "query": { ... }
    }
  }
}
```

**Response Fields:**

- `data.picseeUrl` (string): The generated short link

## Example Usage

### Basic Request

```bash
curl -X POST https://chrome-ext.picsee.tw/v1/links \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/very/long/url",
    "domain": "pse.is",
    "externalId": "openclaw"
  }'
```

### With Custom Slug

```bash
curl -X POST https://chrome-ext.picsee.tw/v1/links \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/article",
    "encodeId": "my-article",
    "domain": "pse.is",
    "externalId": "openclaw"
  }'
```

## Notes

- **Default domain:** Always use `pse.is` for the domain field
- **External ID:** Always use `openclaw` for tracking purposes
- **Custom slug:** Optional, but must be 3-90 characters (alphanumeric, dash, underscore, or Chinese characters)
- **No authentication required** for this endpoint (unauthenticated mode)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "picseeinc",
  "slug": "picsee-short-link",
  "displayName": "PicSee URL Shortener & QR Codes",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771946083085,
    "commit": "https://github.com/openclaw/skills/commit/6102de56e3754fc09660ec20f7511b7ce8ebb5c4"
  },
  "history": []
}
```

