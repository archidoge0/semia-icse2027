---
name: ghost
description: "Ghost CMS content management via Admin API v5.x. Use when: (1) creating, editing, or publishing blog posts or static pages, (2) managing tags, (3) uploading images, (4) reading member/newsletter/tier info, (5) checking site settings. NOT for: theme management (needs Ghost CLI), webhook config, email sending (auto on publish), content import/export (use Ghost Admin UI), or multi-site setups."
homepage: https://github.com/rwx-g/openclaw-skill-ghost
compatibility: Python 3.9+ · requests · network access to Ghost instance · Admin API Key
metadata:
  {
    "openclaw": {
      "emoji": "👻",
      "requires": { "env": ["GHOST_URL", "GHOST_ADMIN_KEY"] },
      "primaryEnv": "GHOST_ADMIN_KEY"
    }
  }
ontology:
  reads: []
  writes: [posts, pages, tags, images, members]
---

# Ghost Skill

Full Ghost Admin API v5 client. HS256 JWT auth via stdlib — no external dependencies beyond `requests`.
Credentials: `~/.openclaw/secrets/ghost_creds` · Config: `config.json` in skill dir.

## Trigger phrases

Load this skill immediately when the user says anything like:

- "create / write / draft a blog post / article"
- "publish this post / article", "make this live on Ghost"
- "update / edit [post title or slug]", "change the title of my post"
- "unpublish / revert to draft [post]"
- "create / add a tag", "list my tags on Ghost"
- "create / update / publish a page"
- "upload this image to Ghost"
- "list my posts / drafts", "show me what's in draft"
- "schedule this post for [date]"
- "what's on my Ghost site?", "show site info"

## Quick Start

```bash
python3 scripts/ghost.py config    # verify credentials + active config
python3 scripts/ghost.py site      # test connection + show site info
python3 scripts/ghost.py posts --limit 3 --fields "id,title,status"
```

## Setup

```bash
pip install requests           # install dependency first (setup.py does not run pip)
python3 scripts/setup.py       # interactive: credentials + permissions + connection test
python3 scripts/init.py        # validate all configured permissions against live instance
```

> init.py only runs write/delete tests when `allow_delete=true`. When `allow_delete=false`, write tests are skipped — no test artifacts are created, so none can be left behind.

**Manual** — `~/.openclaw/secrets/ghost_creds` (chmod 600):
```
GHOST_URL=https://your-ghost.example.com
GHOST_ADMIN_KEY=id:secret_hex
```
Admin API Key: Ghost Admin → Settings → Integrations → Add custom integration → copy **Admin API Key**.

**config.json** — behavior restrictions:

| Key | Default | Effect |
|-----|---------|--------|
| `allow_publish` | `true` | allow status=published (false = drafts only) |
| `allow_delete` | `false` | allow delete posts/pages/tags |
| `allow_member_access` | `false` | enable member read/write |
| `default_status` | `"draft"` | status applied when not specified |
| `default_tags` | `[]` | tags always merged into new posts |
| `readonly_mode` | `false` | override: block all writes |

## Module usage

```python
from scripts.ghost import GhostClient
gc = GhostClient()
post = gc.create_post("My Title", html="<p>Body</p>", status="draft")
gc.publish_post(post["id"])
```

## CLI reference

```bash
# Posts
python3 scripts/ghost.py posts --status published --limit 10
python3 scripts/ghost.py posts --tag devops --fields "id,title,published_at"
python3 scripts/ghost.py post <id_or_slug>
python3 scripts/ghost.py post-create "Title" --html "<p>...</p>" --status draft
python3 scripts/ghost.py post-create "Title" --html-file body.html --tags "DevOps,Linux"
python3 scripts/ghost.py post-create "Title" --html-file body.html --feature-image "https://..."
python3 scripts/ghost.py post-update <id> --fields-json '{"title":"New","custom_excerpt":"..."}'
python3 scripts/ghost.py post-publish <id>
python3 scripts/ghost.py post-unpublish <id>
python3 scripts/ghost.py post-delete <id>          # requires allow_delete: true

# Pages
python3 scripts/ghost.py pages
python3 scripts/ghost.py page-create "About" --html "<p>...</p>"
python3 scripts/ghost.py page-publish <id>

# Tags
python3 scripts/ghost.py tags
python3 scripts/ghost.py tag-create "DevOps" --slug devops --desc "DevOps content"
python3 scripts/ghost.py tag-delete <id>           # requires allow_delete: true

# Images
python3 scripts/ghost.py image-upload ./image.png --alt "Description"

# Members & newsletters (read)
python3 scripts/ghost.py members --limit 20        # requires allow_member_access: true
python3 scripts/ghost.py newsletters
python3 scripts/ghost.py tiers

# Account
python3 scripts/ghost.py site
python3 scripts/ghost.py me
python3 scripts/ghost.py config
```

## Templates

### Draft → review → publish
```python
gc = GhostClient()
# 1. Create draft
post = gc.create_post(
    title="My Article",
    html=article_html,
    tags=[{"name": "DevOps"}, {"name": "Linux"}],
    meta_description="Short SEO description",
    status="draft",
)
draft_url = f"{gc.base_url}/ghost/#/editor/post/{post['id']}"
# 2. Return preview link to user for review
# → f"Draft created: {draft_url}"
# 3. After user approval:
gc.publish_post(post["id"])
# → f"Published: {post['url']}"
```

### Research → structured post
```python
# Create a post with full SEO metadata
post = gc.create_post(
    title="Why Rust is Taking Over Systems Programming",
    html=content_html,
    custom_excerpt="A technical deep-dive into Rust's memory model and adoption trends.",
    meta_title="Rust Systems Programming 2025",
    meta_description="Why Rust is replacing C++ in systems programming in 2025.",
    og_title="Rust is Taking Over Systems Programming",
    tags=[{"name": "Rust"}, {"name": "Systems"}],
    feature_image="https://example.com/rust.png",
    status="draft",
)
```

### Content audit by tag
```python
result = gc.list_posts(limit="all", tag="devops", fields="id,title,status,published_at")
posts  = result["posts"]
drafts    = [p for p in posts if p["status"] == "draft"]
published = [p for p in posts if p["status"] == "published"]
# → summarize backlog for user
```

### Batch tag creation
```python
for name in ["DevOps", "Security", "Linux", "Cloud"]:
    try:
        gc.create_tag(name, slug=name.lower())
    except Exception:
        pass  # already exists
```

## Ideas
- Set `allow_publish: false` + `default_status: draft` for a "suggest only" mode
- Use `default_tags` in config for auto-tagging (e.g. always add "AI-assisted")
- Draft from a research summary, share preview link, publish after human review
- List `posts --status draft` to surface the content backlog for triage
- Upload a feature image first, then embed the returned URL in post HTML

## Notes
- **`updated_at` conflict guard**: `update_post`/`update_page` auto-fetches `updated_at` if omitted.
- **HTML content**: Ghost v5 stores Lexical internally but `html` import works perfectly for agent-generated content.
- **`allow_publish: false`**: Status is silently capped to `"draft"` — no error raised.
- **JWT tokens**: Generated fresh per request (5-min TTL), no caching needed.
- **Slug**: Auto-generated from title if omitted. Override with `--slug` for clean URLs.

## Combine with

| Skill | Workflow |
|-------|----------|
| **summarize** | Summarize a URL / PDF → draft a Ghost post from the summary |
| **tavily-search** | Research a topic → structured Ghost draft with sources |
| **nextcloud** | Save draft `.md` to NC → review → publish to Ghost |
| **gmail** | Forward a newsletter / article → draft Ghost post from it |
| **api-gateway (linkedin)** | Publish Ghost post → cross-post excerpt to LinkedIn |

## API reference
See `references/api.md` for endpoint details, NQL filters, field list, and error codes.

## Troubleshooting
See `references/troubleshooting.md` for common errors and fixes.

## [Additional Markdown]

### README.md

# 👻 openclaw-skill-ghost

> OpenClaw skill — Ghost CMS content management via Admin API v5

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-skill-blue)](https://openclaw.ai)
[![ClawHub](https://img.shields.io/badge/ClawHub-ghost--admin-green)](https://clawhub.ai/Romain-Grosos/ghost-admin)

Full Ghost Admin API v5 client for OpenClaw agents. Covers posts, pages, tags, images, members, and newsletters. JWT auth generated from stdlib — no external dependencies beyond `requests`. Includes interactive setup wizard, connection + permission validation, and a behavior restriction system via `config.json`.

## Install

```bash
clawhub install ghost-admin
```

Or manually:

```bash
git clone https://github.com/rwx-g/openclaw-skill-ghost \
  ~/.openclaw/workspace/skills/ghost
```

## Setup

```bash
pip install requests           # install dependency first
python3 scripts/setup.py       # credentials + permissions + connection test
python3 scripts/init.py        # validate all configured permissions
```

You'll need a Ghost **Admin API Key**: Ghost Admin → Settings → Integrations → Add custom integration.

> init.py only runs write/delete tests when `allow_delete=true`. When `allow_delete=false`, write tests are skipped — no artifacts are created and none can be left on your instance.

## What it can do

| Category | Operations |
|----------|-----------|
| Posts | create, read, update, publish, unpublish, list |
| Pages | create, read, update, publish, unpublish, list |
| Tags | create, read, update, delete, list |
| Images | upload (jpg, png, gif, svg, webp) |
| Members | list, create, update, delete (opt-in) |
| Newsletters | list, read |
| Tiers | list |
| Site | read settings, version |

## Configuration

Credentials → `~/.openclaw/secrets/ghost_creds` (chmod 600, never committed)

Required variables (set by `setup.py` or manually):

```
GHOST_URL=https://your-site.com
GHOST_ADMIN_KEY=key_id:secret_hex
```

Behavior → `config.json` in skill directory:

```json
{
  "allow_publish": false,
  "allow_delete": false,
  "allow_member_access": false,
  "default_status": "draft",
  "default_tags": [],
  "readonly_mode": false
}
```

## Requirements

- Python 3.9+
- `requests` — install with `pip install requests` before running setup.py
- Network access to Ghost instance (self-hosted or Ghost Pro)

> **Note:** setup.py does not run `pip` automatically. Install dependencies manually before setup.

## Documentation

- [SKILL.md](SKILL.md) — full skill instructions, CLI reference, templates
- [references/api.md](references/api.md) — Ghost Admin API endpoint reference + NQL filters
- [references/troubleshooting.md](references/troubleshooting.md) — common errors and fixes

## License

[MIT](LICENSE)

### references/api.md

# Ghost Admin API Reference

Read this file when you need details on specific endpoints, field names, filters,
or error codes not covered by the main SKILL.md.

## Table of Contents
1. [Base URL & Auth](#1-base-url--auth)
2. [JWT Generation](#2-jwt-generation)
3. [Posts](#3-posts)
4. [Pages](#4-pages)
5. [Tags](#5-tags)
6. [Images & Media](#6-images--media)
7. [Members](#7-members)
8. [Newsletters](#8-newsletters)
9. [Tiers](#9-tiers)
10. [Site & Users](#10-site--users)
11. [Filtering & Pagination](#11-filtering--pagination)
12. [Post / Page Fields](#12-post--page-fields)
13. [Error Codes](#13-error-codes)

---

## 1. Base URL & Auth

```
Base URL : {GHOST_URL}/ghost/api/admin
Headers  :
  Authorization : Ghost {jwt_token}
  Accept-Version: v5.0
  Content-Type  : application/json  (for POST/PUT)
```

---

## 2. JWT Generation

Admin API Key format: `{id}:{secret_hex}` (copy from Ghost Admin → Integrations).

```python
import hmac, hashlib, base64, json, time

def b64url(data): return base64.urlsafe_b64encode(data).rstrip(b"=").decode()
def make_jwt(key_id, secret_hex):
    now = int(time.time())
    h = b64url(json.dumps({"alg":"HS256","typ":"JWT","kid":key_id}, separators=(",",":")).encode())
    p = b64url(json.dumps({"iat":now,"exp":now+300,"aud":"/admin/"}, separators=(",",":")).encode())
    sig = hmac.new(bytes.fromhex(secret_hex), f"{h}.{p}".encode(), hashlib.sha256).digest()
    return f"{h}.{p}.{b64url(sig)}"
```

Tokens expire in 5 minutes. Generate a fresh token per request.

---

## 3. Posts

### GET /posts — List posts
```
Params:
  limit   : int    — default 15, max 'all'
  page    : int    — default 1
  filter  : string — NQL filter (see §11)
  order   : string — "published_at desc" (default)
  include : string — comma-separated: "tags,authors,tiers"
  fields  : string — comma-separated field names (projection)
  formats : string — "html,lexical,mobiledoc,plaintext"
Returns: { posts: [...], meta: { pagination: { page, limit, pages, total, next, prev } } }
```

### GET /posts/{id} — Get by ID
### GET /posts/slug/{slug} — Get by slug

### POST /posts — Create post
```json
{
  "posts": [{
    "title":             "string (required)",
    "html":              "string — HTML content (converted to Lexical internally)",
    "lexical":           "string — Lexical JSON (preferred for Ghost v5)",
    "status":            "draft | published | scheduled",
    "tags":              [{"name": "tag-name"} | {"id": "tag-id"}],
    "authors":           [{"id": "author-id"}],
    "featured":          false,
    "slug":              "string — auto-generated if omitted",
    "custom_excerpt":    "string",
    "meta_title":        "string",
    "meta_description":  "string",
    "og_title":          "string",
    "og_description":    "string",
    "twitter_title":     "string",
    "twitter_description":"string",
    "feature_image":     "string — URL",
    "published_at":      "ISO 8601 — required when status=scheduled",
    "visibility":        "public | members | paid | tiers",
    "canonical_url":     "string"
  }]
}
Returns: { posts: [created_post] }
```

### PUT /posts/{id} — Update post
```
Body: { "posts": [{ "updated_at": "ISO 8601 (required)", ...fields }] }
Note: updated_at must match the current value to prevent conflicts. Fetch it first.
```

### DELETE /posts/{id}
```
Status: 204 No Content
```

---

## 4. Pages

Identical schema to Posts. Endpoints:
- `GET /pages`, `GET /pages/{id}`, `GET /pages/slug/{slug}`
- `POST /pages`, `PUT /pages/{id}`, `DELETE /pages/{id}`

Pages do not have tags/newsletters/email settings by default.

---

## 5. Tags

### GET /tags — List tags
```
Params: limit, page, include="count.posts", filter, order
Returns: { tags: [...], meta: { pagination: {...} } }
```

### GET /tags/{id} | GET /tags/slug/{slug}

### POST /tags — Create tag
```json
{
  "tags": [{
    "name":             "string (required)",
    "slug":             "string — auto-generated if omitted",
    "description":      "string",
    "feature_image":    "string — URL",
    "visibility":       "public | internal",
    "meta_title":       "string",
    "meta_description": "string",
    "og_title":         "string",
    "twitter_title":    "string",
    "accent_color":     "#hex"
  }]
}
```

### PUT /tags/{id} — Update tag (no updated_at required)
### DELETE /tags/{id} — Status 204

---

## 6. Images & Media

### POST /images/upload — Upload image
```
Content-Type: multipart/form-data
Fields:
  file     : binary (jpg, png, gif, svg, webp)
  purpose  : "image" (default) | "profile_image" | "icon"
  alt      : string (optional alt text)
  ref      : string (optional reference/filename hint)
Returns: { images: [{ url, ref }] }
```

### POST /media/upload — Upload video/audio
```
Same multipart format. Supported: mp4, webm, ogv, mp3, wav, ogg, m4a.
Returns: { media: [{ url, ref }] }
```

### POST /files/upload — Upload any file
```
Returns: { files: [{ url, ref }] }
```

---

## 7. Members

Requires `allow_member_access: true` in config.json.

### GET /members
```
Params: limit, page, filter, order, include="newsletters,labels,subscriptions"
Filter examples:
  subscribed:true
  status:paid
  label:[my-label]
```

### GET /members/{id}
### POST /members
```json
{ "members": [{ "email": "required", "name": "string", "note": "string",
                "labels": [{"name":"label"}], "newsletters": [{"id":"id"}] }] }
```

### PUT /members/{id}
### DELETE /members/{id} — Status 204

---

## 8. Newsletters

### GET /newsletters
```
Params: limit, filter, include="count.members,count.posts"
```
### GET /newsletters/{id}
### POST /newsletters — Create newsletter (name required)
### PUT /newsletters/{id} — Update newsletter

---

## 9. Tiers

### GET /tiers
```
Params: limit, include="monthly_price,yearly_price,benefits"
Returns active and archived tiers (subscription plans)
```

---

## 10. Site & Users

### GET /site
```
Returns: { site: { title, description, url, version, ... } }
```

### GET /users — List users (authors/staff)
### GET /users/{id} | GET /users/me
```
include: "roles,count.posts"
```

---

## 11. Filtering & Pagination

Ghost uses **NQL (Nangular Query Language)** for filtering.

### NQL syntax
```
filter=status:published
filter=status:published+featured:true
filter=status:[draft,scheduled]
filter=tag:devops
filter=published_at:>'2024-01-01'
filter=title:~'linux'           # contains
```

### Operators
| Op | Meaning |
|----|---------|
| `:` | equals |
| `:-` | not equals |
| `:>` / `:<` | greater/less than |
| `:>=` / `:<=` | gte / lte |
| `:~` | contains |
| `+` | AND |
| `,` | OR |
| `[a,b]` | IN |

### Pagination
```json
"meta": {
  "pagination": {
    "page": 1, "limit": 15,
    "pages": 4, "total": 52,
    "next": 2, "prev": null
  }
}
```
Use `limit=all` to retrieve everything (use with caution on large sites).

---

## 12. Post / Page Fields

Key fields returned in list/get responses:

| Field | Type | Notes |
|-------|------|-------|
| `id` | string | 24-char hex ID |
| `uuid` | string | UUID |
| `title` | string | |
| `slug` | string | URL-safe identifier |
| `html` | string | Rendered HTML (included with `formats=html`) |
| `lexical` | string | JSON string (Lexical editor format) |
| `status` | string | `draft`, `published`, `scheduled` |
| `visibility` | string | `public`, `members`, `paid` |
| `featured` | bool | |
| `published_at` | ISO 8601 | null if draft |
| `updated_at` | ISO 8601 | **Required for PUT requests** |
| `created_at` | ISO 8601 | |
| `url` | string | Full public URL |
| `excerpt` | string | Auto-generated from content |
| `custom_excerpt` | string | Manual excerpt |
| `reading_time` | int | Minutes |
| `tags` | array | `[{id, name, slug, ...}]` |
| `authors` | array | `[{id, name, slug, ...}]` |
| `feature_image` | string | Cover image URL |
| `meta_title` | string | SEO title |
| `meta_description` | string | SEO description |
| `og_title` / `og_description` | string | Open Graph |
| `twitter_title` / `twitter_description` | string | Twitter card |
| `canonical_url` | string | |
| `email_only` | bool | Send to members but don't publish publicly |

---

## 13. Error Codes

### HTTP status codes
| Code | Meaning |
|------|---------|
| 200 | OK |
| 201 | Created |
| 204 | No Content (DELETE success) |
| 400 | Bad Request — malformed body, missing fields |
| 401 | Unauthorized — invalid or expired JWT |
| 403 | Forbidden — insufficient permissions |
| 404 | Not Found |
| 409 | Conflict — slug already exists, or `updated_at` mismatch on PUT |
| 422 | Validation Failed — see errors array |
| 429 | Rate Limited |
| 500 | Internal Server Error |

### Error response format
```json
{
  "errors": [{
    "message": "human-readable message",
    "context": "additional context",
    "type": "ValidationError | NotFoundError | UnauthorizedError | ...",
    "details": null,
    "property": "field name if applicable",
    "help": "docs URL",
    "code": "ERROR_CODE",
    "id": "error-uuid"
  }]
}
```

### Common `updated_at` conflict (409)
Always fetch the post before updating to get the current `updated_at`.
Ghost uses optimistic locking to prevent overwriting concurrent edits.

### references/troubleshooting.md

# Ghost Skill — Troubleshooting

## Credentials missing

```
GhostError: Credentials missing. Set GHOST_URL / GHOST_ADMIN_KEY in
~/.openclaw/secrets/ghost_creds or as environment variables.
```
→ Run `python3 scripts/setup.py` or create the file manually (see SKILL.md).

---

## Invalid Admin API Key format

```
GhostError: GHOST_ADMIN_KEY must be in format 'id:secret_hex'
```
Cause: key copied incorrectly or truncated.

Fix: re-copy from Ghost Admin → Settings → Integrations → your integration → **Admin API Key**.
The format is exactly `<24-char-hex-id>:<64-char-hex-secret>`.

---

## 401 Unauthorized

Cause: JWT expired, wrong key, or key revoked.

Fixes:
- JWT tokens are generated fresh per request (5-min TTL) — expiry shouldn't be the issue
- Verify the key is still active: Ghost Admin → Integrations → check the integration exists
- Confirm `secret_hex` is valid hex: `python3 -c "bytes.fromhex('your_secret')"`
- Confirm the `GHOST_URL` doesn't have a trailing slash

---

## 404 Not Found

Cause: wrong URL, Ghost not running, or resource deleted.

Fixes:
- Test: `python3 scripts/ghost.py site` — if this fails, the URL or Ghost itself is the problem
- Ensure `GHOST_URL` points to the Ghost root, e.g. `https://blog.example.com` not `https://blog.example.com/ghost`
- For get by slug: slug may have changed after a title update

---

## 409 Conflict — updated_at mismatch

```json
{"errors": [{"type": "ConflictError", "message": "Saving failed! ..."}]}
```
Cause: `updated_at` sent in the PUT request doesn't match the current value (optimistic locking).

Fix: the skill's `update_post`/`update_page` auto-fetches `updated_at` if not provided.
If calling manually, always fetch first:
```python
post = gc.get_post(post_id)
gc.update_post(post_id, updated_at=post["updated_at"], title="New Title")
```

---

## 409 Conflict — slug already exists

Cause: trying to create a post/tag with a slug that already exists.

Fix: either omit `slug` (Ghost auto-increments: `my-post-2`), or use a unique slug explicitly.

---

## 422 Validation Failed

Cause: missing required field or invalid value.

Common cases:
- `POST /posts` without `title` → add title
- Invalid `status` value → use `draft`, `published`, or `scheduled`
- `scheduled` without `published_at` → add a future ISO 8601 timestamp

---

## PermissionDeniedError: allow_publish

```
PermissionDeniedError: allow_publish is disabled in config.json
```
→ Either set `allow_publish: true` in `config.json`, or use `status: "draft"`.

---

## PermissionDeniedError: allow_delete

```
PermissionDeniedError: allow_delete is disabled in config.json
```
→ Set `allow_delete: true` in `config.json` if deletion is intentional.

---

## PermissionDeniedError: allow_member_access

```
PermissionDeniedError: allow_member_access is disabled in config.json
```
→ Set `allow_member_access: true` in `config.json` to enable member operations.

---

## HTML content not rendering

Cause: `html` field sent but Ghost isn't converting it properly.

Notes:
- Ghost v5 stores content as Lexical JSON internally
- When you `POST` with `html`, Ghost converts it via its mobiledoc/lexical importer
- Ensure HTML is valid and well-formed — unclosed tags can cause silent failures
- To retrieve rendered HTML: add `?formats=html` to GET requests

Fix:
```python
gc.get_post(post_id)  # default doesn't include html
# Request HTML explicitly:
import requests
r = requests.get(f"{gc.api_url}/posts/{post_id}?formats=html", headers=gc._headers())
```

---

## Image upload fails

Cause: unsupported format, file too large, or storage full.

Supported formats: jpg, jpeg, png, gif, svg, webp.
Max size: depends on Ghost config (default ~25MB).

Fix:
```bash
python3 scripts/ghost.py image-upload ./image.png --alt "Description"
# returns {"url": "https://...", "ref": "..."}
```

---

## Members endpoint returns 403

Cause: the integration/API key doesn't have member access, or Ghost plan doesn't include it.

Fix: verify the integration has member access in Ghost Admin → Integrations.
Also check `allow_member_access: true` in `config.json`.

---

## Rate limiting (429)

Ghost Admin API has no official rate limits for self-hosted instances.
If you hit 429, it may be from a reverse proxy (nginx/Caddy rate limiting).

Fix: add delays between requests if batch-processing large volumes.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "romain-grosos",
  "slug": "ghost-admin",
  "displayName": "Ghost Admin",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1771838910239,
    "commit": "https://github.com/openclaw/skills/commit/f4870f6dcf5eb54c7e4d47c4777eaa4543623576"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1771801843601,
      "commit": "https://github.com/openclaw/skills/commit/7db22c72f41adda9929953e2aa1f3bdf61a7cf67"
    }
  ]
}
```

### config.json

```json
{
  "allow_publish": false,
  "allow_delete": false,
  "allow_member_access": false,
  "default_status": "draft",
  "default_tags": [],
  "readonly_mode": false
}
```

### scripts/ghost.py

```python
#!/usr/bin/env python3
"""
ghost.py — Ghost CMS Admin API client for OpenClaw
Skill: ghost | https://clawhub.ai

Supports Ghost Admin API v5.x (self-hosted and Ghost Pro).
Auth: JWT generated from Admin API Key (no external dependencies).

Config  : <skill_dir>/config.json
Secrets : ~/.openclaw/secrets/ghost_creds  (GHOST_URL, GHOST_ADMIN_KEY)

GHOST_ADMIN_KEY format: <id>:<secret_hex>
  → Ghost Admin → Integrations → Add custom integration → Admin API Key
"""

import base64
import hashlib
import hmac
import json
import os
import sys
import time
from pathlib import Path
from urllib.parse import urljoin

import requests

# ─── Paths ─────────────────────────────────────────────────────────────────────

SKILL_DIR   = Path(__file__).resolve().parent.parent
CONFIG_FILE = SKILL_DIR / "config.json"
CREDS_FILE  = Path.home() / ".openclaw" / "secrets" / "ghost_creds"

_DEFAULT_CONFIG = {
    "allow_publish":       True,
    "allow_delete":        False,
    "allow_member_access": False,
    "default_status":      "draft",
    "default_tags":        [],
    "readonly_mode":       False,
}

# ─── Config & credentials ──────────────────────────────────────────────────────

def _load_config() -> dict:
    cfg = dict(_DEFAULT_CONFIG)
    if CONFIG_FILE.exists():
        try:
            cfg.update(json.loads(CONFIG_FILE.read_text()))
        except Exception:
            pass
    return cfg


def _load_creds() -> dict:
    creds = {}
    if CREDS_FILE.exists():
        for line in CREDS_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                creds[k.strip()] = v.strip()
    for k in ("GHOST_URL", "GHOST_ADMIN_KEY"):
        if k in os.environ:
            creds[k] = os.environ[k]
    return creds


# ─── JWT (stdlib only, no PyJWT needed) ────────────────────────────────────────

def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _make_jwt(key_id: str, secret_hex: str) -> str:
    """Generate a short-lived HS256 JWT for Ghost Admin API auth."""
    now = int(time.time())
    header  = {"alg": "HS256", "typ": "JWT", "kid": key_id}
    payload = {"iat": now, "exp": now + 300, "aud": "/admin/"}
    h = _b64url(json.dumps(header,  separators=(",", ":")).encode())
    p = _b64url(json.dumps(payload, separators=(",", ":")).encode())
    msg    = f"{h}.{p}".encode()
    secret = bytes.fromhex(secret_hex)
    sig    = hmac.new(secret, msg, hashlib.sha256).digest()
    return f"{h}.{p}.{_b64url(sig)}"


# ─── Exceptions ────────────────────────────────────────────────────────────────

class GhostError(RuntimeError):
    pass

class PermissionDeniedError(GhostError):
    pass


# ─── Client ────────────────────────────────────────────────────────────────────

class GhostClient:
    """
    Ghost Admin API v5 client.
    All write/delete/publish operations respect config.json restrictions.
    JWT tokens are generated fresh per request (5-min TTL, stateless).
    """

    def __init__(self, url: str = None, admin_key: str = None):
        creds = _load_creds()
        self.cfg      = _load_config()
        raw_url       = url       or creds.get("GHOST_URL",       "")
        raw_key       = admin_key or creds.get("GHOST_ADMIN_KEY", "")
        if not raw_url or not raw_key:
            raise GhostError(
                "Credentials missing. Set GHOST_URL / GHOST_ADMIN_KEY in "
                f"{CREDS_FILE} or as environment variables."
            )
        self.base_url = raw_url.rstrip("/")
        self.api_url  = f"{self.base_url}/ghost/api/admin"
        parts = raw_key.split(":")
        if len(parts) != 2:
            raise GhostError(
                "GHOST_ADMIN_KEY must be in format 'id:secret_hex' "
                "(found in Ghost Admin → Integrations)"
            )
        self._key_id, self._secret_hex = parts

    def _headers(self) -> dict:
        """Fresh JWT headers for every request."""
        token = _make_jwt(self._key_id, self._secret_hex)
        return {
            "Authorization": f"Ghost {token}",
            "Content-Type":  "application/json",
            "Accept-Version": "v5.0",
        }

    def _get(self, endpoint: str, params: dict = None) -> dict:
        r = requests.get(
            f"{self.api_url}/{endpoint.lstrip('/')}",
            headers=self._headers(), params=params or {},
        )
        r.raise_for_status()
        return r.json()

    def _post(self, endpoint: str, payload: dict, params: dict = None) -> dict:
        self._check_write()
        r = requests.post(
            f"{self.api_url}/{endpoint.lstrip('/')}",
            headers=self._headers(), json=payload, params=params,
        )
        r.raise_for_status()
        return r.json()

    def _put(self, endpoint: str, payload: dict, params: dict = None) -> dict:
        self._check_write()
        r = requests.put(
            f"{self.api_url}/{endpoint.lstrip('/')}",
            headers=self._headers(), json=payload, params=params,
        )
        r.raise_for_status()
        return r.json()

    def _delete(self, endpoint: str) -> bool:
        self._check_delete()
        r = requests.delete(
            f"{self.api_url}/{endpoint.lstrip('/')}",
            headers=self._headers(),
        )
        r.raise_for_status()
        return True

    # ── Config enforcement ─────────────────────────────────────────────────────

    def _check_write(self):
        if self.cfg.get("readonly_mode"):
            raise PermissionDeniedError("readonly_mode is enabled in config.json")

    def _check_delete(self):
        if self.cfg.get("readonly_mode"):
            raise PermissionDeniedError("readonly_mode is enabled in config.json")
        if not self.cfg.get("allow_delete", False):
            raise PermissionDeniedError("allow_delete is disabled in config.json")

    def _check_members(self):
        if not self.cfg.get("allow_member_access", False):
            raise PermissionDeniedError("allow_member_access is disabled in config.json")

    def _resolve_status(self, requested_status: str) -> str:
        """Enforce allow_publish: if False, cap status at 'draft'."""
        if requested_status == "published" and not self.cfg.get("allow_publish", True):
            return "draft"
        if requested_status is None:
            return self.cfg.get("default_status", "draft")
        return requested_status

    def _apply_default_tags(self, tags: list) -> list:
        """Merge default_tags from config into the tag list."""
        defaults = self.cfg.get("default_tags", [])
        if not defaults:
            return tags or []
        existing_names = {t.get("name", "").lower() for t in (tags or [])}
        for dt in defaults:
            name = dt if isinstance(dt, str) else dt.get("name", "")
            if name.lower() not in existing_names:
                (tags := (tags or [])).append({"name": name})
        return tags or []

    # ── Site ───────────────────────────────────────────────────────────────────

    def get_site(self) -> dict:
        """Return site metadata."""
        return self._get("site").get("site", {})

    # ── Posts ──────────────────────────────────────────────────────────────────

    def list_posts(
        self,
        limit: int = 15,
        page: int = 1,
        status: str = "all",
        tag: str = None,
        order: str = "published_at desc",
        fields: str = None,
    ) -> dict:
        """
        List posts. Returns {posts: [...], meta: {pagination: {...}}}.
        status: 'published' | 'draft' | 'scheduled' | 'all'
        """
        params = {"limit": limit, "page": page, "order": order}
        if status != "all": params["filter"] = f"status:{status}"
        if tag:             params["filter"] = (params.get("filter", "") + f"+tag:{tag}").lstrip("+")
        if fields:          params["fields"] = fields
        return self._get("posts", params)

    def get_post(self, id_or_slug: str) -> dict:
        """Get a single post by ID or slug."""
        # Try by ID first, then by slug
        if len(id_or_slug) == 24 and id_or_slug.isalnum():
            return self._get(f"posts/{id_or_slug}").get("posts", [{}])[0]
        return self._get(f"posts/slug/{id_or_slug}").get("posts", [{}])[0]

    def create_post(
        self,
        title: str,
        html: str = None,
        lexical: str = None,
        status: str = None,
        tags: list = None,
        featured: bool = False,
        custom_excerpt: str = None,
        meta_title: str = None,
        meta_description: str = None,
        slug: str = None,
        published_at: str = None,
        og_title: str = None,
        og_description: str = None,
        twitter_title: str = None,
        twitter_description: str = None,
        feature_image: str = None,
        **extra,
    ) -> dict:
        """Create a new post. Returns the created post dict."""
        post = {
            "title":   title,
            "status":  self._resolve_status(status),
            "featured": featured,
            "tags":    self._apply_default_tags(tags),
        }
        if html            is not None: post["html"]             = html
        if lexical         is not None: post["lexical"]          = lexical
        if custom_excerpt  is not None: post["custom_excerpt"]   = custom_excerpt
        if meta_title      is not None: post["meta_title"]       = meta_title
        if meta_description is not None: post["meta_description"] = meta_description
        if slug            is not None: post["slug"]             = slug
        if published_at    is not None: post["published_at"]     = published_at
        if og_title        is not None: post["og_title"]         = og_title
        if og_description  is not None: post["og_description"]   = og_description
        if twitter_title   is not None: post["twitter_title"]    = twitter_title
        if twitter_description is not None: post["twitter_description"] = twitter_description
        if feature_image   is not None: post["feature_image"]    = feature_image
        post.update(extra)
        params = {"source": "html"} if html is not None else None
        result = self._post("posts", {"posts": [post]}, params=params)
        return result.get("posts", [{}])[0]

    def update_post(self, post_id: str, updated_at: str = None, **fields) -> dict:
        """
        Update a post. updated_at is required by Ghost to prevent conflicts.
        If not provided, it's fetched automatically.
        Pass ?source=html automatically when an html field is included.
        """
        if updated_at is None:
            existing = self.get_post(post_id)
            updated_at = existing.get("updated_at")
        if "status" in fields:
            fields["status"] = self._resolve_status(fields["status"])
        payload = {"updated_at": updated_at, **fields}
        params = {"source": "html"} if "html" in fields else None
        result  = self._put(f"posts/{post_id}", {"posts": [payload]}, params=params)
        return result.get("posts", [{}])[0]

    def delete_post(self, post_id: str) -> bool:
        """Delete a post permanently."""
        return self._delete(f"posts/{post_id}")

    def publish_post(self, post_id: str) -> dict:
        """Publish a draft post."""
        if not self.cfg.get("allow_publish", True):
            raise PermissionDeniedError("allow_publish is disabled in config.json")
        return self.update_post(post_id, status="published")

    def unpublish_post(self, post_id: str) -> dict:
        """Revert a published post to draft."""
        return self.update_post(post_id, status="draft")

    # ── Pages ──────────────────────────────────────────────────────────────────
    # Ghost pages share the same schema as posts, just different endpoint.

    def list_pages(self, limit: int = 15, page: int = 1, status: str = "all") -> dict:
        params = {"limit": limit, "page": page}
        if status != "all": params["filter"] = f"status:{status}"
        return self._get("pages", params)

    def get_page(self, id_or_slug: str) -> dict:
        if len(id_or_slug) == 24 and id_or_slug.isalnum():
            return self._get(f"pages/{id_or_slug}").get("pages", [{}])[0]
        return self._get(f"pages/slug/{id_or_slug}").get("pages", [{}])[0]

    def create_page(self, title: str, html: str = None, status: str = None, **fields) -> dict:
        page = {
            "title":  title,
            "status": self._resolve_status(status),
        }
        if html is not None: page["html"] = html
        page.update(fields)
        params = {"source": "html"} if html is not None else None
        return self._post("pages", {"pages": [page]}, params=params).get("pages", [{}])[0]

    def update_page(self, page_id: str, updated_at: str = None, **fields) -> dict:
        if updated_at is None:
            updated_at = self.get_page(page_id).get("updated_at")
        if "status" in fields:
            fields["status"] = self._resolve_status(fields["status"])
        params = {"source": "html"} if "html" in fields else None
        return self._put(f"pages/{page_id}", {"pages": [{"updated_at": updated_at, **fields}]}, params=params).get("pages", [{}])[0]

    def delete_page(self, page_id: str) -> bool:
        return self._delete(f"pages/{page_id}")

    def publish_page(self, page_id: str) -> dict:
        if not self.cfg.get("allow_publish", True):
            raise PermissionDeniedError("allow_publish is disabled in config.json")
        return self.update_page(page_id, status="published")

    def unpublish_page(self, page_id: str) -> dict:
        return self.update_page(page_id, status="draft")

    # ── Tags ───────────────────────────────────────────────────────────────────

    def list_tags(self, limit: int = 50, page: int = 1, include_count: bool = True) -> dict:
        params = {"limit": limit, "page": page}
        if include_count: params["include"] = "count.posts"
        return self._get("tags", params)

    def get_tag(self, id_or_slug: str) -> dict:
        if len(id_or_slug) == 24 and id_or_slug.isalnum():
            return self._get(f"tags/{id_or_slug}").get("tags", [{}])[0]
        return self._get(f"tags/slug/{id_or_slug}").get("tags", [{}])[0]

    def create_tag(
        self,
        name: str,
        slug: str = None,
        description: str = None,
        meta_title: str = None,
        meta_description: str = None,
        accent_color: str = None,
    ) -> dict:
        tag = {"name": name}
        if slug:             tag["slug"]             = slug
        if description:      tag["description"]      = description
        if meta_title:       tag["meta_title"]       = meta_title
        if meta_description: tag["meta_description"] = meta_description
        if accent_color:     tag["accent_color"]     = accent_color
        return self._post("tags", {"tags": [tag]}).get("tags", [{}])[0]

    def update_tag(self, tag_id: str, **fields) -> dict:
        return self._put(f"tags/{tag_id}", {"tags": [fields]}).get("tags", [{}])[0]

    def delete_tag(self, tag_id: str) -> bool:
        return self._delete(f"tags/{tag_id}")

    # ── Images ─────────────────────────────────────────────────────────────────

    def upload_image(self, file_path: str, alt_text: str = None, ref: str = None) -> dict:
        """
        Upload an image to Ghost. Returns {url, ref}.
        Supports: jpg, jpeg, png, gif, svg, webp
        """
        self._check_write()
        path = Path(file_path)
        mime_map = {
            ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".png": "image/png",  ".gif":  "image/gif",
            ".svg": "image/svg+xml", ".webp": "image/webp",
        }
        mime = mime_map.get(path.suffix.lower(), "application/octet-stream")
        token = _make_jwt(self._key_id, self._secret_hex)
        headers = {"Authorization": f"Ghost {token}", "Accept-Version": "v5.0"}
        files   = {"file": (path.name, path.read_bytes(), mime)}
        data    = {}
        if alt_text: data["alt"] = alt_text
        if ref:      data["ref"] = ref
        r = requests.post(
            f"{self.api_url}/images/upload",
            headers=headers, files=files, data=data,
        )
        r.raise_for_status()
        return r.json().get("images", [{}])[0]

    # ── Members ────────────────────────────────────────────────────────────────

    def list_members(self, limit: int = 15, page: int = 1, filter_str: str = None) -> dict:
        """List members. Requires allow_member_access: true in config."""
        self._check_members()
        params = {"limit": limit, "page": page}
        if filter_str: params["filter"] = filter_str
        return self._get("members", params)

    def get_member(self, member_id: str) -> dict:
        self._check_members()
        return self._get(f"members/{member_id}").get("members", [{}])[0]

    def create_member(self, email: str, name: str = None, **fields) -> dict:
        self._check_members()
        member = {"email": email}
        if name: member["name"] = name
        member.update(fields)
        return self._post("members", {"members": [member]}).get("members", [{}])[0]

    def update_member(self, member_id: str, **fields) -> dict:
        self._check_members()
        return self._put(f"members/{member_id}", {"members": [fields]}).get("members", [{}])[0]

    def delete_member(self, member_id: str) -> bool:
        self._check_members()
        self._check_delete()
        return self._delete(f"members/{member_id}")

    # ── Newsletters ────────────────────────────────────────────────────────────

    def list_newsletters(self, limit: int = 15) -> dict:
        return self._get("newsletters", {"limit": limit})

    def get_newsletter(self, newsletter_id: str) -> dict:
        return self._get(f"newsletters/{newsletter_id}").get("newsletters", [{}])[0]

    # ── Tiers ──────────────────────────────────────────────────────────────────

    def list_tiers(self, include: str = "monthly_price,yearly_price,benefits") -> dict:
        return self._get("tiers", {"limit": "all", "include": include})

    # ── Users (read-only) ──────────────────────────────────────────────────────

    def list_users(self, limit: int = 15) -> dict:
        return self._get("users", {"limit": limit})

    def get_user(self, user_id: str = "me") -> dict:
        return self._get(f"users/{user_id}").get("users", [{}])[0]

    # ── Config info ────────────────────────────────────────────────────────────

    def get_config_info(self) -> dict:
        return {
            "config_file":        str(CONFIG_FILE),
            "config_file_exists": CONFIG_FILE.exists(),
            "creds_file":         str(CREDS_FILE),
            "creds_file_exists":  CREDS_FILE.exists(),
            "active_config":      self.cfg,
            "ghost_url":          self.base_url,
            "key_id":             self._key_id,
        }


# ─── CLI ───────────────────────────────────────────────────────────────────────

def _cli():
    import argparse

    p = argparse.ArgumentParser(
        description="Ghost Admin API CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Credentials: ~/.openclaw/secrets/ghost_creds (GHOST_URL / GHOST_ADMIN_KEY)"
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    def _add(name, help_):
        return sub.add_parser(name, help=help_)

    # Site
    _add("site",       "Show site info")
    _add("config",     "Show active config + creds source")

    # Posts
    sp = _add("posts",         "List posts")
    sp.add_argument("--limit",  type=int, default=15)
    sp.add_argument("--page",   type=int, default=1)
    sp.add_argument("--status", default="all")
    sp.add_argument("--tag",    default=None)
    sp.add_argument("--fields", default=None)

    sp = _add("post",          "Get a post by ID or slug"); sp.add_argument("id_or_slug")

    sp = _add("post-create",   "Create a post")
    sp.add_argument("title")
    sp.add_argument("--html",           default=None)
    sp.add_argument("--html-file",      default=None, help="Read HTML from file")
    sp.add_argument("--status",         default=None, help="draft|published|scheduled")
    sp.add_argument("--tags",           default=None, help="Comma-separated tag names")
    sp.add_argument("--featured",       action="store_true")
    sp.add_argument("--excerpt",        default=None)
    sp.add_argument("--meta-title",     default=None)
    sp.add_argument("--meta-desc",      default=None)
    sp.add_argument("--slug",           default=None)
    sp.add_argument("--feature-image",  default=None, help="URL of the feature/hero image")

    sp = _add("post-update",   "Update a post"); sp.add_argument("post_id"); sp.add_argument("--fields-json", required=True)
    sp = _add("post-delete",   "Delete a post"); sp.add_argument("post_id")
    sp = _add("post-publish",  "Publish a post"); sp.add_argument("post_id")
    sp = _add("post-unpublish","Revert post to draft"); sp.add_argument("post_id")

    # Pages
    sp = _add("pages",         "List pages"); sp.add_argument("--limit", type=int, default=15); sp.add_argument("--status", default="all")
    sp = _add("page",          "Get a page"); sp.add_argument("id_or_slug")
    sp = _add("page-create",   "Create a page"); sp.add_argument("title"); sp.add_argument("--html", default=None); sp.add_argument("--status", default=None)
    sp = _add("page-update",   "Update a page"); sp.add_argument("page_id"); sp.add_argument("--fields-json", required=True)
    sp = _add("page-delete",   "Delete a page"); sp.add_argument("page_id")
    sp = _add("page-publish",  "Publish a page"); sp.add_argument("page_id")
    sp = _add("page-unpublish","Revert page to draft"); sp.add_argument("page_id")

    # Tags
    sp = _add("tags",          "List tags"); sp.add_argument("--limit", type=int, default=50)
    sp = _add("tag",           "Get a tag"); sp.add_argument("id_or_slug")
    sp = _add("tag-create",    "Create a tag"); sp.add_argument("name"); sp.add_argument("--slug", default=None); sp.add_argument("--desc", default=None)
    sp = _add("tag-update",    "Update a tag"); sp.add_argument("tag_id"); sp.add_argument("--fields-json", required=True)
    sp = _add("tag-delete",    "Delete a tag"); sp.add_argument("tag_id")

    # Images
    sp = _add("image-upload",  "Upload an image"); sp.add_argument("file"); sp.add_argument("--alt", default=None); sp.add_argument("--ref", default=None)

    # Members
    sp = _add("members",       "List members (requires allow_member_access)"); sp.add_argument("--limit", type=int, default=15)
    sp = _add("member",        "Get a member"); sp.add_argument("member_id")

    # Newsletters
    _add("newsletters",        "List newsletters")

    # Tiers
    _add("tiers",              "List tiers/plans")

    # Users
    _add("me",                 "Show current API user")

    args = p.parse_args()
    gc   = GhostClient()

    def jout(obj):
        print(json.dumps(obj, ensure_ascii=False, indent=2, default=str))

    if args.cmd == "site":
        jout(gc.get_site())

    elif args.cmd == "config":
        jout(gc.get_config_info())

    elif args.cmd == "posts":
        jout(gc.list_posts(limit=args.limit, page=args.page, status=args.status,
                           tag=args.tag, fields=args.fields))

    elif args.cmd == "post":
        jout(gc.get_post(args.id_or_slug))

    elif args.cmd == "post-create":
        html = args.html
        if args.html_file:
            html = Path(args.html_file).read_text()
        tags = [{"name": t.strip()} for t in args.tags.split(",")] if args.tags else None
        jout(gc.create_post(
            title=args.title, html=html, status=args.status, tags=tags,
            featured=args.featured, custom_excerpt=args.excerpt,
            meta_title=args.meta_title, meta_description=args.meta_desc,
            slug=args.slug,
            feature_image=args.feature_image,
        ))

    elif args.cmd == "post-update":
        fields = json.loads(args.fields_json)
        jout(gc.update_post(args.post_id, **fields))

    elif args.cmd == "post-delete":
        gc.delete_post(args.post_id); print(f"✓ post {args.post_id} deleted")

    elif args.cmd == "post-publish":
        jout(gc.publish_post(args.post_id))

    elif args.cmd == "post-unpublish":
        jout(gc.unpublish_post(args.post_id))

    elif args.cmd == "pages":
        jout(gc.list_pages(limit=args.limit, status=args.status))

    elif args.cmd == "page":
        jout(gc.get_page(args.id_or_slug))

    elif args.cmd == "page-create":
        jout(gc.create_page(title=args.title, html=args.html, status=args.status))

    elif args.cmd == "page-update":
        jout(gc.update_page(args.page_id, **json.loads(args.fields_json)))

    elif args.cmd == "page-delete":
        gc.delete_page(args.page_id); print(f"✓ page {args.page_id} deleted")

    elif args.cmd == "page-publish":
        jout(gc.publish_page(args.page_id))

    elif args.cmd == "page-unpublish":
        jout(gc.unpublish_page(args.page_id))

    elif args.cmd == "tags":
        jout(gc.list_tags(limit=args.limit))

    elif args.cmd == "tag":
        jout(gc.get_tag(args.id_or_slug))

    elif args.cmd == "tag-create":
        jout(gc.create_tag(args.name, slug=args.slug, description=args.desc))

    elif args.cmd == "tag-update":
        jout(gc.update_tag(args.tag_id, **json.loads(args.fields_json)))

    elif args.cmd == "tag-delete":
        gc.delete_tag(args.tag_id); print(f"✓ tag {args.tag_id} deleted")

    elif args.cmd == "image-upload":
        jout(gc.upload_image(args.file, alt_text=args.alt, ref=args.ref))

    elif args.cmd == "members":
        jout(gc.list_members(limit=args.limit))

    elif args.cmd == "member":
        jout(gc.get_member(args.member_id))

    elif args.cmd == "newsletters":
        jout(gc.list_newsletters())

    elif args.cmd == "tiers":
        jout(gc.list_tiers())

    elif args.cmd == "me":
        jout(gc.get_user("me"))


if __name__ == "__main__":
    _cli()
```

### scripts/init.py

```python
#!/usr/bin/env python3
"""
init.py — Validate the Ghost skill configuration.
Tests connection and permissions against the live instance.

Write tests (create/update/delete) are only run when allow_delete=true.
This guarantees no test artifacts are ever left on the Ghost instance.

Usage: python3 scripts/init.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ghost import GhostClient, GhostError, PermissionDeniedError

SKILL_DIR   = Path(__file__).resolve().parent.parent
CONFIG_FILE = SKILL_DIR / "config.json"
CREDS_FILE  = Path.home() / ".openclaw" / "secrets" / "ghost_creds"


TEST_TITLE = "[skill-init-test] DELETE ME"
TEST_TAG   = "__skill-init-test__"


class Results:
    def __init__(self):
        self.passed  = []
        self.failed  = []
        self.skipped = []

    def ok(self, label: str, detail: str = ""):
        self.passed.append(label)
        suffix = f"  {detail}" if detail else ""
        print(f"  ✓  {label}{suffix}")

    def fail(self, label: str, reason: str = ""):
        self.failed.append(label)
        suffix = f"  → {reason}" if reason else ""
        print(f"  ✗  {label}{suffix}")

    def skip(self, label: str, reason: str = ""):
        self.skipped.append(label)
        print(f"  ~  {label}  (skipped: {reason})")

    def summary(self):
        total   = len(self.passed) + len(self.failed)
        skipped = len(self.skipped)
        print(f"\n  {len(self.passed)}/{total} checks passed", end="")
        if skipped:
            print(f", {skipped} skipped (disabled in config)", end="")
        print()
        if self.failed:
            print("\n  Failed checks:")
            for f in self.failed:
                print(f"    ✗  {f}")


def main():
    print("┌─────────────────────────────────────────┐")
    print("│   Ghost Skill — Init Check              │")
    print("└─────────────────────────────────────────┘")

    # ── Pre-flight ─────────────────────────────────────────────────────────────
    if not CREDS_FILE.exists():
        print(f"\n✗ Credentials not found: {CREDS_FILE}")
        print("  Run setup.py first:  python3 scripts/setup.py")
        sys.exit(1)

    try:
        gc = GhostClient()
    except GhostError as e:
        print(f"\n✗ {e}")
        sys.exit(1)

    cfg = gc.cfg
    ro           = cfg.get("readonly_mode", False)
    allow_delete = cfg.get("allow_delete", False)
    # Write tests require allow_delete=true to guarantee cleanup — no orphan artifacts.
    can_write_test = allow_delete and not ro

    r = Results()
    test_post_id = None
    test_tag_id  = None

    # ── 1. Connection + site info ──────────────────────────────────────────────
    print("\n● Connection\n")
    try:
        site = gc.get_site()
        r.ok("Connect", f"site=\"{site.get('title','?')}\"  version={site.get('version','?')}")
    except Exception as e:
        r.fail("Connect", str(e))
        print("\n  Cannot proceed without a valid connection. Check credentials.")
        r.summary()
        sys.exit(1)

    # ── 2. Read ────────────────────────────────────────────────────────────────
    print("\n● Read permissions\n")
    try:
        result = gc.list_posts(limit=1, status="all", fields="id,title,status")
        total  = result.get("meta", {}).get("pagination", {}).get("total", "?")
        r.ok("Read posts", f"{total} post(s) on this instance")
    except Exception as e:
        r.fail("Read posts", str(e))

    try:
        result = gc.list_tags(limit=1)
        total  = result.get("meta", {}).get("pagination", {}).get("total", "?")
        r.ok("Read tags", f"{total} tag(s) on this instance")
    except Exception as e:
        r.fail("Read tags", str(e))

    # ── 3–6. Write + Delete (only when allow_delete=true) ─────────────────────
    print("\n● Write / Delete permissions\n")

    if ro:
        r.skip("Write (create draft)",   "readonly_mode=true")
        r.skip("Write (update post)",    "readonly_mode=true")
        r.skip("Publish / Unpublish",    "readonly_mode=true")
        r.skip("Write (create tag)",     "readonly_mode=true")
        r.skip("Delete (post + tag)",    "readonly_mode=true")

    elif not allow_delete:
        # Cannot guarantee cleanup → skip all write tests to avoid orphan artifacts.
        r.skip("Write (create draft)",   "allow_delete=false (write test skipped — no cleanup possible)")
        r.skip("Write (update post)",    "allow_delete=false")
        r.skip("Publish / Unpublish",    "allow_publish=true" if cfg.get("allow_publish", True) else "allow_publish=false")
        r.skip("Write (create tag)",     "allow_delete=false (write test skipped — no cleanup possible)")
        r.skip("Delete (post + tag)",    "allow_delete=false")
        print(f"\n  ℹ  Write tests skipped: allow_delete=false ensures no test artifacts")
        print(f"     are left on the instance. Write access will be confirmed on first use.")

    else:
        # allow_delete=true — safe to create and clean up test artifacts.

        # 3. Create draft post
        try:
            post = gc.create_post(
                title=TEST_TITLE,
                html="<p>Automated skill init check — safe to delete.</p>",
                status="draft",
            )
            test_post_id = post.get("id")
            r.ok("Write (create draft)", f"id={test_post_id}")
        except Exception as e:
            r.fail("Write (create draft)", str(e))

        # 4. Update
        if test_post_id:
            try:
                gc.update_post(test_post_id, custom_excerpt="init check excerpt")
                r.ok("Write (update post)")
            except Exception as e:
                r.fail("Write (update post)", str(e))

        # 5. Publish / Unpublish
        if not cfg.get("allow_publish", True):
            r.skip("Publish / Unpublish", "allow_publish=false")
        elif test_post_id:
            try:
                gc.publish_post(test_post_id)
                r.ok("Publish post")
            except Exception as e:
                r.fail("Publish post", str(e))
            try:
                gc.unpublish_post(test_post_id)
                r.ok("Unpublish post (→ draft)")
            except Exception as e:
                r.fail("Unpublish post", str(e))
        else:
            r.skip("Publish / Unpublish", "no test post created (write check failed)")

        # 6. Create tag
        try:
            tag = gc.create_tag(TEST_TAG, description="skill init test — safe to delete")
            test_tag_id = tag.get("id")
            r.ok("Write (create tag)", f"id={test_tag_id}")
        except Exception as e:
            r.fail("Write (create tag)", str(e))

        # Cleanup — delete test artifacts (guaranteed since allow_delete=true)
        if test_post_id:
            try:
                gc.delete_post(test_post_id)
                test_post_id = None
                r.ok("Delete (test post)")
            except Exception as e:
                r.fail("Delete (test post)", str(e))
                print(f"     ⚠  Manual cleanup needed: Ghost Admin > Posts > delete \"{TEST_TITLE}\"")

        if test_tag_id:
            try:
                gc.delete_tag(test_tag_id)
                test_tag_id = None
                r.ok("Delete (test tag)")
            except Exception as e:
                r.fail("Delete (test tag)", str(e))
                print(f"     ⚠  Manual cleanup needed: Ghost Admin > Tags > delete \"{TEST_TAG}\"")

    # ── 7. Members ─────────────────────────────────────────────────────────────
    print("\n● Optional permissions\n")

    if not cfg.get("allow_member_access", False):
        r.skip("Members (list)", "allow_member_access=false")
    else:
        try:
            result = gc.list_members(limit=1)
            total  = result.get("meta", {}).get("pagination", {}).get("total", "?")
            r.ok("Members (list)", f"{total} member(s)")
        except Exception as e:
            r.fail("Members (list)", str(e))

    # ── Summary ────────────────────────────────────────────────────────────────
    print("\n┌─────────────────────────────────────────┐")
    print("│   Init check complete                   │")
    print("└─────────────────────────────────────────┘")
    r.summary()

    if r.failed:
        print("\n  Review config.json and ghost_creds, then re-run setup.py.\n")
        sys.exit(1)
    else:
        print("\n  Skill is ready to use. ✓\n")


if __name__ == "__main__":
    main()
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""
setup.py — Interactive setup for the Ghost skill.
Run this after installing the skill to configure credentials and behavior.

Usage: python3 scripts/setup.py
"""

import base64
import hashlib
import hmac
import json
import sys
import time
from pathlib import Path

# No subprocess usage in this file — pip installs must be done manually.

SKILL_DIR   = Path(__file__).resolve().parent.parent
CONFIG_FILE = SKILL_DIR / "config.json"
CREDS_FILE  = Path.home() / ".openclaw" / "secrets" / "ghost_creds"

# ─── Dependency check ─────────────────────────────────────────────────────────

def _ensure_requests():
    try:
        import requests  # noqa: F401
    except ImportError:
        print("✗ Missing dependency: 'requests' is not installed.")
        print("  Install it with:  pip install requests")
        print("  Then re-run:      python3 scripts/setup.py")
        sys.exit(1)

_ensure_requests()

_DEFAULT_CONFIG = {
    "allow_publish":       True,
    "allow_delete":        False,
    "allow_member_access": False,
    "default_status":      "draft",
    "default_tags":        [],
    "readonly_mode":       False,
}


def _ask(prompt: str, default: str = "", secret: bool = False) -> str:
    display = f"[{'***' if secret else default}] " if default else ""
    try:
        if secret:
            import getpass
            val = getpass.getpass(f"  {prompt} {display}: ")
        else:
            val = input(f"  {prompt} {display}: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nAborted.")
        sys.exit(0)
    return val if val else default


def _ask_bool(prompt: str, default: bool, hint: str = "") -> bool:
    default_str = "Y/n" if default else "y/N"
    hint_str    = f"  ({hint})" if hint else ""
    try:
        val = input(f"  {prompt}{hint_str} [{default_str}]: ").strip().lower()
    except (KeyboardInterrupt, EOFError):
        print("\nAborted.")
        sys.exit(0)
    return (val.startswith("y") if val else default)


def _load_existing_creds() -> dict:
    creds = {}
    if CREDS_FILE.exists():
        for line in CREDS_FILE.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                creds[k.strip()] = v.strip()
    return creds


def _load_existing_config() -> dict:
    cfg = dict(_DEFAULT_CONFIG)
    if CONFIG_FILE.exists():
        try:
            cfg.update(json.loads(CONFIG_FILE.read_text()))
        except Exception:
            pass
    return cfg


def _write_creds(ghost_url: str, admin_key: str):
    CREDS_FILE.parent.mkdir(parents=True, exist_ok=True)
    CREDS_FILE.write_text(f"GHOST_URL={ghost_url}\nGHOST_ADMIN_KEY={admin_key}\n")
    CREDS_FILE.chmod(0o600)


def _write_config(cfg: dict):
    CONFIG_FILE.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _make_jwt(key_id: str, secret_hex: str) -> str:
    now = int(time.time())
    header  = {"alg": "HS256", "typ": "JWT", "kid": key_id}
    payload = {"iat": now, "exp": now + 300, "aud": "/admin/"}
    h = _b64url(json.dumps(header,  separators=(",", ":")).encode())
    p = _b64url(json.dumps(payload, separators=(",", ":")).encode())
    sig = hmac.new(bytes.fromhex(secret_hex), f"{h}.{p}".encode(), hashlib.sha256).digest()
    return f"{h}.{p}.{_b64url(sig)}"


def _test_connection(ghost_url: str, admin_key: str) -> tuple:
    """Returns (success: bool, info: str)."""
    try:
        import requests
        parts = admin_key.split(":")
        if len(parts) != 2:
            return False, "Invalid key format (expected id:secret_hex)"
        try:
            bytes.fromhex(parts[1])
        except ValueError:
            return False, "Invalid key: secret part is not valid hex"
        token = _make_jwt(parts[0], parts[1])
        r = requests.get(
            f"{ghost_url.rstrip('/')}/ghost/api/admin/site",
            headers={"Authorization": f"Ghost {token}", "Accept-Version": "v5.0"},
            timeout=10,
        )
        if r.status_code == 200:
            title = r.json().get("site", {}).get("title", "Ghost")
            return True, title
        return False, f"HTTP {r.status_code}: {r.text[:120]}"
    except Exception as e:
        return False, str(e)


def main():
    print("┌─────────────────────────────────────────┐")
    print("│   Ghost Skill — Setup                   │")
    print("└─────────────────────────────────────────┘")

    # ── Step 1: Credentials ────────────────────────────────────────────────────
    print("\n● Step 1/2 — Credentials\n")

    existing = _load_existing_creds()
    ghost_url = admin_key = ""

    if existing:
        print(f"  Existing credentials found in {CREDS_FILE}")
        if not _ask_bool("Update credentials?", default=False):
            ghost_url = existing.get("GHOST_URL",       "")
            admin_key = existing.get("GHOST_ADMIN_KEY", "")
            print("  → Keeping existing credentials.")
        else:
            existing = {}

    if not existing:
        print(f"  Credentials will be saved to {CREDS_FILE} (chmod 600)\n")
        print("  To get your Admin API Key:")
        print("  → Ghost Admin → Settings → Integrations")
        print("  → Add custom integration (or select existing)")
        print("  → Copy the Admin API Key  (format: id:secret_hex)\n")

        ghost_url = _ask("Ghost URL", default="https://your-ghost.example.com").rstrip("/")
        admin_key = _ask("Admin API Key (id:secret_hex)", secret=True)

        print("\n  Testing connection...", end=" ", flush=True)
        ok, info = _test_connection(ghost_url, admin_key)
        if ok:
            print(f"✓ Connected — site: \"{info}\"")
        else:
            print(f"✗ Failed — {info}")
            if not _ask_bool("  Save credentials anyway?", default=False):
                print("  Aborted — no files written.")
                sys.exit(1)

        _write_creds(ghost_url, admin_key)
        print(f"  ✓ Saved to {CREDS_FILE}")

    # ── Step 2: Permissions ────────────────────────────────────────────────────
    print("\n● Step 2/2 — Permissions\n")
    print("  Configure what operations the agent is allowed to perform.\n")

    cfg = _load_existing_config()

    print("  ── Content creation & editing ──")
    cfg["allow_publish"] = _ask_bool(
        "Allow publishing posts and pages?",
        default=cfg.get("allow_publish", True),
        hint="false = drafts only, agent cannot publish",
    )
    cfg["allow_delete"] = _ask_bool(
        "Allow deleting posts, pages, and tags?",
        default=cfg.get("allow_delete", False),
        hint="recommended: false unless you trust the agent fully",
    )

    print("\n  ── Default behavior ──")
    status_input = _ask(
        "Default status for new posts/pages",
        default=cfg.get("default_status", "draft"),
    ).lower()
    cfg["default_status"] = status_input if status_input in ("draft", "published", "scheduled") else "draft"

    tags_raw = _ask(
        "Default tags always added to new posts (comma-separated, leave empty = none)",
        default=",".join(
            t if isinstance(t, str) else t.get("name", "")
            for t in cfg.get("default_tags", [])
        ),
    )
    cfg["default_tags"] = [t.strip() for t in tags_raw.split(",") if t.strip()] if tags_raw.strip() else []

    print("\n  ── Optional access ──")
    cfg["allow_member_access"] = _ask_bool(
        "Allow reading and writing member data?",
        default=cfg.get("allow_member_access", False),
        hint="required for member list, creation, update",
    )

    print("\n  ── Safety ──")
    cfg["readonly_mode"] = _ask_bool(
        "Enable readonly mode? (overrides all above — no writes at all)",
        default=cfg.get("readonly_mode", False),
    )

    _write_config(cfg)
    print(f"\n  ✓ Config saved to {CONFIG_FILE}")

    # ── Summary ────────────────────────────────────────────────────────────────
    print("\n┌─────────────────────────────────────────┐")
    print("│   Setup complete ✓                      │")
    print("└─────────────────────────────────────────┘")
    print(f"\n  Instance       : {ghost_url}")
    ro = cfg['readonly_mode']
    print(f"  Publish        : {'✓' if cfg['allow_publish']       and not ro else '✗'}")
    print(f"  Delete         : {'✓' if cfg['allow_delete']        and not ro else '✗'}")
    print(f"  Member access  : {'✓' if cfg['allow_member_access'] and not ro else '✗'}")
    print(f"  Default status : {cfg['default_status']}")
    tags_display = ", ".join(
        t if isinstance(t, str) else t.get("name", "") for t in cfg["default_tags"]
    ) or "(none)"
    print(f"  Default tags   : {tags_display}")
    print(f"  Readonly       : {'⚠ ON — all writes blocked' if ro else '✗ off'}")
    print()
    print("  Run init.py to validate that all permissions work:")
    print("    python3 scripts/init.py")
    print()


if __name__ == "__main__":
    main()
```

