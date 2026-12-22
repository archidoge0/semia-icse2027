---
name: strapi
description: Manage Strapi CMS content through the official @strapi/client SDK. CRUD on collection types, single types, and media files. Upload files to media library. Introspect content type schemas, relations, and components. Manage i18n locales and localized content (translations). Draft/publish workflow. Configure edit form layout (field order, sizes, labels). Manage end users, roles, and authentication. Use when the user asks about Strapi, headless CMS, content management, managing articles, blog posts, pages, entries, media files, upload images, upload from URL, download and upload, translations, localization, publishing, drafts, content types, schemas, form layout, edit view, users, roles, permissions, authentication, login, register, REST API, or creating/updating/deleting CMS content.
metadata: {"openclaw": {"emoji": "🔵", "requires": {"bins": ["node"], "env": ["STRAPI_API_TOKEN", "STRAPI_BASE_URL"]}, "primaryEnv": "STRAPI_API_TOKEN", "install": [{"id": "node", "kind": "node", "package": ".", "bins": ["node"], "label": "Install Strapi skill dependencies"}]}}
---

# Strapi CMS Skill

Manage content in a Strapi headless CMS instance via the official `@strapi/client` SDK.

## Setup

During installation, enter your **Strapi API Token** in the API Key field.
Then add `STRAPI_BASE_URL` to the `env` section:

```json5
{
  skills: {
    entries: {
      strapi: {
        enabled: true,
        apiKey: "your-strapi-api-token",     // → STRAPI_API_TOKEN
        env: {
          STRAPI_BASE_URL: "http://localhost:1337/api"
        }
      }
    }
  }
}
```

## Capabilities

- **Collection types**: find, findOne, create, update, delete entries
- **Single types**: find, update, delete the document
- **Content introspection**: discover types, schemas, components, relations, inspect real data
- **Schema management**: create/update/delete content types, components, fields (destructive)
- **Form layout**: configure edit form field order, sizes, labels, descriptions (local/dev only)
- **Draft & publish**: list drafts, publish, unpublish, create as draft or published
- **Files**: list, get, upload (local path or URL), update metadata, delete media files
- **Users & Permissions**: list, create, update, delete end users; view roles; login, register, password reset
- **Locales (i18n)**: list, create, delete locales
- **Localized content**: CRUD per locale, translation status, fetch all locales at once
- **Raw fetch**: direct HTTP to any Strapi endpoint

## Usage

See [instructions.md](instructions.md) for full agent instructions.
See [examples/usage.md](examples/usage.md) for conversation examples.

## [Additional Markdown]

### README.md

# Strapi CMS Skill for OpenClaw

Manage your Strapi headless CMS content directly through [OpenClaw](https://github.com/open-claw) using the official [@strapi/client](https://github.com/strapi/client) SDK.

## Features

- **Collection types** — full CRUD (find, findOne, create, update, delete)
- **Single types** — find, update, delete
- **Content introspection** — discover types, schemas, components, relations; inspect real data shape
- **Schema management** — create/update/delete content types, components, fields (local/dev only; production blocks this)
- **Form layout** — configure edit form field order, sizes, labels, descriptions (local/dev only)
- **Draft & publish** — list drafts/published, publish, unpublish, create as draft or published
- **Media library** — list, get, upload, update metadata, delete files
- **Users & Permissions** — end-user CRUD, roles, authentication (login, register, password reset)
- **Locales (i18n)** — list, create, delete locales
- **Localized content** — CRUD per locale, translation status, fetch all locales at once
- **Raw fetch** — direct HTTP requests to any Strapi endpoint

## Requirements

- Node.js >= 18
- Strapi v5 instance with API token

## Installation

### From ClawHub

```bash
openclaw skills install strapi
```

### Manual

```bash
git clone https://github.com/open-claw/strapi.git ~/.openclaw/skills/strapi
cd ~/.openclaw/skills/strapi
npm install
```

## Configuration

During installation, enter your **Strapi API Token** in the API Key field.
Then add `STRAPI_BASE_URL` to the `env` section in `~/.openclaw/openclaw.json`:

| Variable | Required | Description |
|----------|----------|-------------|
| `STRAPI_API_TOKEN` | yes | Strapi API token (entered as API Key during install) |
| `STRAPI_BASE_URL` | yes | Strapi API endpoint (e.g. `http://localhost:1337/api`) |

```json5
{
  skills: {
    entries: {
      strapi: {
        enabled: true,
        apiKey: "your-strapi-api-token",     // → STRAPI_API_TOKEN
        env: {
          STRAPI_BASE_URL: "http://localhost:1337/api"
        }
      }
    }
  }
}
```

Or as system environment variables:

```bash
export STRAPI_API_TOKEN="your-api-token-here"
export STRAPI_BASE_URL="http://localhost:1337/api"
```

## Usage

All commands follow the pattern:

```bash
npx tsx src/index.ts <domain> <action> [args...]
```

### Content introspection

Understand your data model before creating or editing content.

```bash
# List all content types with fields, constraints, relations
npx tsx src/index.ts content types

# Detailed schema for a specific type
npx tsx src/index.ts content schema article

# List all reusable components
npx tsx src/index.ts content components

# Specific component schema
npx tsx src/index.ts content component shared.seo

# Relation map between content types
npx tsx src/index.ts content relations

# Inspect a real entry with all relations populated
npx tsx src/index.ts content inspect articles
npx tsx src/index.ts content inspect articles abc123
npx tsx src/index.ts content inspect homepage          # single types work too
```

### Schema management (content types & components)

> **Warning:** These operations modify the database schema and trigger a Strapi restart.
> **Only works on local/dev Strapi instances.** Production and cloud deployments
> block schema modifications via API — if you get a 403 error, create the content
> type in the Strapi admin panel and use `collection create` to populate data.

```bash
# Create a collection type
npx tsx src/index.ts schema create-type '{"contentType":{"displayName":"Review","singularName":"review","pluralName":"reviews","attributes":{"title":{"type":"string","required":true},"rating":{"type":"integer","min":1,"max":5}}}}'

# Add a field to an existing type
npx tsx src/index.ts schema add-field api::article.article summary '{"type":"text","maxLength":500}'

# Remove a field
npx tsx src/index.ts schema remove-field api::article.article summary

# Delete a content type
npx tsx src/index.ts schema delete-type api::review.review

# Create a component
npx tsx src/index.ts schema create-component '{"component":{"category":"shared","displayName":"FAQ","attributes":{"question":{"type":"string","required":true},"answer":{"type":"richtext"}}}}'

# Delete a component
npx tsx src/index.ts schema delete-component shared.faq
```

### Edit form layout

> **Only works on local/dev Strapi.** Production deployments block this API.

```bash
# Get current form layout
npx tsx src/index.ts layout get api::article.article

# Change a field's label and size
npx tsx src/index.ts layout set-field api::article.article title '{"edit":{"label":"Article Title","size":6}}'

# Reorder fields (12-column grid)
npx tsx src/index.ts layout reorder api::article.article '[[{"name":"title","size":6},{"name":"slug","size":6}],[{"name":"content","size":12}]]'
```

### Draft & publish workflow

```bash
npx tsx src/index.ts content drafts articles
npx tsx src/index.ts content published articles
npx tsx src/index.ts content publish articles abc123
npx tsx src/index.ts content unpublish articles abc123
npx tsx src/index.ts content create-draft articles '{"title":"WIP"}'
npx tsx src/index.ts content create-published articles '{"title":"Ready","content":"..."}'
```

### Collection types

```bash
npx tsx src/index.ts collection find articles
npx tsx src/index.ts collection find articles '{"sort":"title:asc","populate":"*"}'
npx tsx src/index.ts collection findOne articles abc123
npx tsx src/index.ts collection create articles '{"title":"New Post","content":"Hello"}'
npx tsx src/index.ts collection update articles abc123 '{"title":"Updated"}'
npx tsx src/index.ts collection delete articles abc123
```

### Single types

```bash
npx tsx src/index.ts single find homepage
npx tsx src/index.ts single update homepage '{"title":"Welcome"}'
npx tsx src/index.ts single delete homepage
```

### Media files

```bash
npx tsx src/index.ts files find
npx tsx src/index.ts files findOne 1
npx tsx src/index.ts files update 1 '{"name":"new-name","alternativeText":"Alt text"}'
npx tsx src/index.ts files delete 1

# Upload from local file
npx tsx src/index.ts files upload ./hero.jpg '{"alternativeText":"Hero image"}'

# Upload from URL
npx tsx src/index.ts files upload https://example.com/photo.png '{"alternativeText":"Downloaded photo"}'

# Upload and link to a content entry
npx tsx src/index.ts files upload ./cover.png '{"alternativeText":"Cover"}' '{"ref":"api::article.article","refId":"abc123","field":"cover"}'
```

### Users & Permissions

```bash
# List / get users
npx tsx src/index.ts users find
npx tsx src/index.ts users findOne 3
npx tsx src/index.ts users me

# Create / update / delete
npx tsx src/index.ts users create '{"username":"jane","email":"jane@example.com","password":"Str0ng!Pass","role":1}'
npx tsx src/index.ts users update 3 '{"blocked":false}'
npx tsx src/index.ts users delete 3

# Roles
npx tsx src/index.ts users roles
npx tsx src/index.ts users role 1

# Auth
npx tsx src/index.ts users login '{"identifier":"user@example.com","password":"pass123"}'
npx tsx src/index.ts users register '{"username":"new","email":"new@example.com","password":"Str0ng!Pass"}'
npx tsx src/index.ts users forgot-password '{"email":"user@example.com"}'
```

### Locales (i18n)

```bash
npx tsx src/index.ts locale list
npx tsx src/index.ts locale get fr
npx tsx src/index.ts locale create '{"name":"French","code":"fr","isDefault":false}'
npx tsx src/index.ts locale delete 3
```

### Localized content (translations)

```bash
# Get content in a specific locale
npx tsx src/index.ts localize get collection articles fr
npx tsx src/index.ts localize get collection articles fr abc123
npx tsx src/index.ts localize get single homepage es

# Get content in ALL locales
npx tsx src/index.ts localize get-all collection articles abc123
npx tsx src/index.ts localize get-all single homepage

# Translation status
npx tsx src/index.ts localize status collection articles abc123

# Create/update/delete translations
npx tsx src/index.ts localize create collection articles fr '{"title":"Bonjour"}'
npx tsx src/index.ts localize update collection articles fr abc123 '{"title":"Titre"}'
npx tsx src/index.ts localize delete collection articles fr abc123
```

### Raw fetch

```bash
npx tsx src/index.ts fetch GET /content-type-builder/content-types
npx tsx src/index.ts fetch POST /custom-endpoint '{"key":"value"}'
```

## Query Parameters

| Parameter    | Description              | Example                                     |
|-------------|--------------------------|---------------------------------------------|
| `sort`      | Sort by field(s)         | `"title:asc"` or `["title:asc","date:desc"]` |
| `filters`   | Filter entries           | `{"title":{"$contains":"hello"}}`           |
| `populate`  | Include relations        | `"*"` or `["author","category"]`            |
| `fields`    | Select specific fields   | `["title","content"]`                       |
| `pagination`| Paginate results         | `{"page":1,"pageSize":25}`                  |
| `locale`    | Content locale           | `"en"`, `"fr"`                              |
| `status`    | Draft or published       | `"draft"`, `"published"`                    |

## Project Structure

```
strapi/
├── claw.json            # OpenClaw skill manifest
├── SKILL.md             # Skill metadata and gating
├── instructions.md      # Agent instructions
├── README.md
├── LICENSE
├── package.json
├── tsconfig.json
├── examples/
│   └── usage.md         # Conversation examples
└── src/
    ├── index.ts         # CLI entry point and router
    ├── client.ts        # Strapi client factory
    ├── types.ts         # Shared TypeScript interfaces
    └── handlers/
        ├── collection.ts  # Collection type CRUD
        ├── single.ts      # Single type operations
        ├── content.ts     # Schema introspection + draft/publish
        ├── schema.ts      # Content type & component CRUD (destructive)
        ├── layout.ts      # Edit form layout configuration
        ├── files.ts       # Media library operations + upload
        ├── users.ts       # Users & Permissions + auth
        ├── locale.ts      # i18n locale management
        └── localize.ts    # Localized content operations
```

## License

MIT

### examples/usage.md

# Strapi Skill — Conversation Examples

## 1. Discover content types

**User:** What content types do I have in Strapi?

```bash
cd {baseDir} && npx tsx src/index.ts content types
```

**Agent responds:** Your Strapi instance has 3 content types:
- **Article** (collection, localized, draft & publish) — title, slug, content, author, category, cover
- **Category** (collection) — name, slug, description
- **Homepage** (single, localized) — title, hero, seo

---

## 2. Understand data structure before editing

**User:** I need to create some articles. What fields do they have?

```bash
cd {baseDir} && npx tsx src/index.ts content schema article
```

**Agent responds:** Article has the following fields:
- **title** (string, required, maxLength: 255)
- **slug** (string, unique)
- **content** (richtext, localized)
- **excerpt** (text, maxLength: 500)
- **author** (relation: manyToOne → api::author.author)
- **category** (relation: manyToOne → api::category.category)
- **cover** (media)

Fields marked "required" must be provided when creating.

---

## 3. Explore relations and components

**User:** How are my content types connected?

```bash
cd {baseDir} && npx tsx src/index.ts content relations
```

**Agent responds:** Relation map:
- Article → Author (manyToOne)
- Article → Category (manyToOne)
- Article → Tag (manyToMany)
- Homepage → Featured Articles (oneToMany)

**User:** The homepage has a "seo" component. What fields does it have?

```bash
cd {baseDir} && npx tsx src/index.ts content component shared.seo
```

**Agent responds:** Component `shared.seo`:
- **metaTitle** (string, required, maxLength: 60)
- **metaDescription** (string, maxLength: 160)
- **keywords** (text)
- **canonicalURL** (string)

---

## 4. Inspect real data shape

**User:** Show me what an actual article looks like

```bash
cd {baseDir} && npx tsx src/index.ts content inspect articles
```

**Agent responds:** Sample article with populated relations:
```json
{
  "documentId": "abc123",
  "title": "Getting Started",
  "content": "...",
  "author": { "documentId": "auth1", "name": "John Doe" },
  "category": { "documentId": "cat1", "name": "Tutorials" },
  "cover": { "url": "/uploads/cover.jpg" },
  "publishedAt": "2026-01-15T10:00:00Z",
  "locale": "en"
}
```

---

## 5. Create and publish content

**User:** Create a draft article, then publish it

```bash
cd {baseDir} && npx tsx src/index.ts content create-draft articles '{"title":"Draft Post","content":"Work in progress..."}'
```

**Agent responds:** Created draft article (ID: xyz789, publishedAt: null).

**User:** Publish it now

```bash
cd {baseDir} && npx tsx src/index.ts content publish articles xyz789
```

**Agent responds:** Article "Draft Post" is now published.

---

## 6. Review drafts and published content

**User:** Show me all unpublished articles

```bash
cd {baseDir} && npx tsx src/index.ts content drafts articles '{"sort":"updatedAt:desc","populate":"author"}'
```

**Agent responds:** You have 4 draft articles: ...

---

## 7. CRUD on collection types

**User:** Create a new article titled "Getting Started"

```bash
cd {baseDir} && npx tsx src/index.ts collection create articles '{"title":"Getting Started","content":"Welcome to our blog"}'
```

**User:** Update its title

```bash
cd {baseDir} && npx tsx src/index.ts collection update articles xyz789 '{"title":"Quick Start Guide"}'
```

---

## 8. Single types

**User:** Update the homepage title

```bash
cd {baseDir} && npx tsx src/index.ts single update homepage '{"title":"Welcome to Our Site"}'
```

---

## 9. Media files

**User:** Show me all images in the media library

```bash
cd {baseDir} && npx tsx src/index.ts files find '{"filters":{"mime":{"$contains":"image"}}}'
```

**User:** Update alt text for file #5

```bash
cd {baseDir} && npx tsx src/index.ts files update 5 '{"alternativeText":"Team photo 2026"}'
```

---

## 10. Manage locales

**User:** What locales are configured?

```bash
cd {baseDir} && npx tsx src/index.ts locale list
```

**Agent responds:** 2 locales: English (en, default) and French (fr).

**User:** Add German

```bash
cd {baseDir} && npx tsx src/index.ts locale create '{"name":"German (Germany)","code":"de","isDefault":false}'
```

---

## 11. Check translation status

**User:** Which languages does article abc123 have?

```bash
cd {baseDir} && npx tsx src/index.ts localize status collection articles abc123
```

**Agent responds:** Translations for abc123:
- English (en) — exists, updated 2026-01-15
- French (fr) — exists, updated 2026-02-01
- German (de) — missing

---

## 12. Translate content

**User:** Create a French version of article abc123

```bash
cd {baseDir} && npx tsx src/index.ts localize get collection articles en abc123
cd {baseDir} && npx tsx src/index.ts localize create collection articles fr '{"title":"Pour commencer","content":"Bienvenue"}'
```

---

## 13. Get all translations

**User:** Show the homepage in all languages

```bash
cd {baseDir} && npx tsx src/index.ts localize get-all single homepage
```

**Agent responds:** Homepage across 3 locales:
- **en**: "Welcome to Our Site"
- **fr**: "Bienvenue sur notre site"
- **de**: (not translated)

---

## 14. Complex filters

**User:** Find articles by "John" containing "typescript" in the title

```bash
cd {baseDir} && npx tsx src/index.ts collection find articles '{"filters":{"$and":[{"author":{"name":{"$eq":"John"}}},{"title":{"$containsi":"typescript"}}]},"locale":"en","populate":["author","category"]}'
```

---

## 15. Upload files

**User:** Upload a hero image for the homepage

```bash
cd {baseDir} && npx tsx src/index.ts files upload /tmp/hero.jpg '{"name":"homepage-hero","alternativeText":"Hero banner image"}'
```

**Agent responds:** Uploaded file "homepage-hero" (ID: 42, URL: /uploads/hero_abc123.jpg).

**User:** Download this image from the web and upload it to Strapi: https://example.com/banner.jpg

```bash
cd {baseDir} && npx tsx src/index.ts files upload https://example.com/banner.jpg '{"alternativeText":"Banner from web"}'
```

**Agent responds:** Downloaded and uploaded "banner.jpg" (ID: 43, URL: /uploads/banner_def456.jpg).

**User:** Attach it as the cover of article xyz789

```bash
cd {baseDir} && npx tsx src/index.ts files upload /tmp/cover.png '{"alternativeText":"Article cover"}' '{"ref":"api::article.article","refId":"xyz789","field":"cover"}'
```

---

## 16. Manage end users

**User:** Show me all registered users

```bash
cd {baseDir} && npx tsx src/index.ts users find
```

**Agent responds:** 12 end users found. 10 confirmed, 2 pending confirmation.

**User:** Create a new user for the newsletter team

```bash
cd {baseDir} && npx tsx src/index.ts users create '{"username":"newsletter-editor","email":"editor@example.com","password":"Str0ng!Pass123","role":1,"confirmed":true}'
```

**User:** Block user #5

```bash
cd {baseDir} && npx tsx src/index.ts users update 5 '{"blocked":true}'
```

---

## 17. Roles and permissions

**User:** What roles are available for end users?

```bash
cd {baseDir} && npx tsx src/index.ts users roles
```

**Agent responds:** 3 end-user roles:
- **Public** (ID: 2) — unauthenticated access
- **Authenticated** (ID: 1) — default for logged-in users
- **Editor** (ID: 3) — custom role with article editing permissions

**User:** What can the Editor role do?

```bash
cd {baseDir} && npx tsx src/index.ts users role 3
```

---

## 18. Schema management (dev mode)

**User:** Create a "Review" collection type with title, rating, and body

```bash
cd {baseDir} && npx tsx src/index.ts schema create-type '{"contentType":{"displayName":"Review","singularName":"review","pluralName":"reviews","kind":"collectionType","attributes":{"title":{"type":"string","required":true},"rating":{"type":"integer","min":1,"max":5},"body":{"type":"richtext"}}}}'
```

**Agent responds:** ⚠️ This modifies the database schema. Strapi will restart.
Created content type "Review" (api::review.review).

**User:** Add a "summary" field to articles

```bash
cd {baseDir} && npx tsx src/index.ts schema add-field api::article.article summary '{"type":"text","maxLength":500}'
```

---

## 19. Configure form layout (dev mode)

**User:** Show me how the article edit form is laid out

```bash
cd {baseDir} && npx tsx src/index.ts layout get api::article.article
```

**User:** Put title and slug on one row, content full-width below

```bash
cd {baseDir} && npx tsx src/index.ts layout reorder api::article.article '[[{"name":"title","size":6},{"name":"slug","size":6}],[{"name":"content","size":12}],[{"name":"cover","size":6},{"name":"category","size":6}]]'
```

**User:** Change the label of the title field to "Article Title"

```bash
cd {baseDir} && npx tsx src/index.ts layout set-field api::article.article title '{"edit":{"label":"Article Title","description":"Main heading of the article"}}'
```

---

## 20. Raw API call

**User:** List all content types via raw API

```bash
cd {baseDir} && npx tsx src/index.ts fetch GET /content-type-builder/content-types
```

### instructions.md

# Strapi CMS — Agent Instructions

You can manage content in a Strapi headless CMS. The Strapi instance is
configured via environment variables `STRAPI_API_TOKEN` and `STRAPI_BASE_URL`.

All operations go through `{baseDir}/src/index.ts` which wraps the
`@strapi/client` SDK.

## Important rules

**NEVER change field types to control visual layout.** If the user asks to
reorder fields, make fields full-width, put fields on the same row, or change
how the edit form looks — use the `layout` domain (`layout reorder`,
`layout set-field`). Do NOT change field types (e.g. `string` → `text`) or
schema to affect visual appearance. Schema changes alter data structure and
validation; layout changes only affect the admin panel form.

## Available commands

Run commands via `exec`:

```bash
cd {baseDir} && npx tsx src/index.ts <command> [args...]
```

### Collection types

```bash
# List entries (with optional query params as JSON)
npx tsx src/index.ts collection find <resource> [queryParams]

# Get single entry by document ID
npx tsx src/index.ts collection findOne <resource> <documentID> [queryParams]

# Create entry (data as JSON)
npx tsx src/index.ts collection create <resource> <data> [queryParams]

# Update entry
npx tsx src/index.ts collection update <resource> <documentID> <data> [queryParams]

# Delete entry
npx tsx src/index.ts collection delete <resource> <documentID> [queryParams]
```

**resource** is the plural API name (e.g. `articles`, `categories`, `users`).

### Single types

```bash
npx tsx src/index.ts single find <resource> [queryParams]
npx tsx src/index.ts single update <resource> <data> [queryParams]
npx tsx src/index.ts single delete <resource> [queryParams]
```

**resource** is the singular API name (e.g. `homepage`, `about`).

### Content management

Use the `content` domain to understand the data model, discover content types
and their structure, manage drafts and publishing.

**IMPORTANT: Before creating or editing any content, ALWAYS run `content schema`
first to understand the exact fields, their types, constraints, and relations.
This prevents errors from passing wrong field names or invalid data.**

#### Discover data structure

```bash
# List ALL content types with their fields, types, required flags, relations
npx tsx src/index.ts content types

# Get detailed schema for a specific type — shows every field with:
# type, required, unique, default, min/max, enum values, relations, localized
npx tsx src/index.ts content schema article

# List all reusable components (used in component/dynamic zone fields)
npx tsx src/index.ts content components

# Get a specific component's schema
npx tsx src/index.ts content component shared.seo

# See ALL relations between content types (relation graph)
npx tsx src/index.ts content relations

# Fetch a real entry with all relations populated — see actual data shape
npx tsx src/index.ts content inspect articles
npx tsx src/index.ts content inspect articles abc123
npx tsx src/index.ts content inspect homepage           # single types work too
```

**What `schema` returns for each field:**
- `type` — string, richtext, integer, relation, component, dynamiczone, media, etc.
- `required` — whether the field must be provided
- `unique` — whether the value must be unique
- `default` — default value if any
- `minLength`/`maxLength` — string length constraints
- `min`/`max` — numeric range constraints
- `allowedValues` — enum options (the only valid values)
- `relation`/`target` — for relations: type (oneToOne, oneToMany, etc.) and target content type
- `component`/`repeatable` — for component fields: which component and if it's an array
- `components` — for dynamic zones: list of allowed components
- `localized` — whether the field is translatable (i18n)

#### Drafts and publishing

```bash
# List all draft entries
npx tsx src/index.ts content drafts articles
npx tsx src/index.ts content drafts articles '{"sort":"updatedAt:desc"}'

# List all published entries
npx tsx src/index.ts content published articles

# Publish a draft
npx tsx src/index.ts content publish articles abc123

# Unpublish (revert to draft)
npx tsx src/index.ts content unpublish articles abc123

# Create as draft (default behavior)
npx tsx src/index.ts content create-draft articles '{"title":"Work in progress"}'

# Create and immediately publish
npx tsx src/index.ts content create-published articles '{"title":"Ready to go","content":"..."}'
```

The `publishedAt` field in responses is `null` for drafts.

#### Recommended workflow for agents

1. `content types` — discover what content types exist
2. `content schema <type>` — understand fields, types, constraints, relations
3. `content components` — if schema has component/dynamiczone fields, inspect them
4. `content relations` — understand how types connect to each other
5. `content inspect <resource>` — see a real data example with populated relations
6. Now you know the exact shape — proceed with create/update operations

### Schema management (content types & components)

**⚠️ DANGEROUS: These operations modify the database schema. Strapi restarts
after every change. Always confirm with the user before executing.**

**IMPORTANT: Schema write operations only work on local/dev Strapi instances.
Production and cloud deployments (Strapi Cloud, Docker, etc.) block schema
modifications via API. If a schema command returns 403 or an empty response,
tell the user:**
- The Strapi instance does not allow schema changes via API
- They need to create the content type manually in the Strapi admin panel
- Once the type exists, you can populate it with data using `collection create`

```bash
# Create a new collection type
npx tsx src/index.ts schema create-type '{"contentType":{"displayName":"Review","singularName":"review","pluralName":"reviews","kind":"collectionType","attributes":{"title":{"type":"string","required":true},"rating":{"type":"integer","min":1,"max":5},"body":{"type":"richtext"}}}}'

# Create a single type
npx tsx src/index.ts schema create-type '{"contentType":{"displayName":"Settings","singularName":"setting","pluralName":"settings","kind":"singleType","attributes":{"siteName":{"type":"string"},"maintenance":{"type":"boolean","default":false}}}}'

# Update a content type (full schema required — use content schema <apiID> first)
npx tsx src/index.ts schema update-type api::review.review '{"contentType":{...full schema...}}'

# Delete a content type and ALL its data
npx tsx src/index.ts schema delete-type api::review.review

# Add a single field to an existing content type
npx tsx src/index.ts schema add-field api::article.article summary '{"type":"text","maxLength":500}'

# Remove a field (and its data)
npx tsx src/index.ts schema remove-field api::article.article summary

# Create a reusable component
npx tsx src/index.ts schema create-component '{"component":{"category":"shared","displayName":"FAQ","attributes":{"question":{"type":"string","required":true},"answer":{"type":"richtext"}}}}'

# Update a component
npx tsx src/index.ts schema update-component shared.faq '{"component":{"category":"shared","displayName":"FAQ Item","attributes":{...}}}'

# Delete a component
npx tsx src/index.ts schema delete-component shared.faq
```

**Recommended workflow for schema changes:**

1. `content schema <type>` — read current schema first
2. `schema add-field` or `schema remove-field` — for single field changes
3. `schema update-type` — for complex changes (pass the full updated schema)
4. Wait for Strapi to restart (10–30 seconds)
5. `content schema <type>` — verify the change applied

**If a schema command fails with HTTP 403 or "unauthorized":**
The Strapi instance does not allow schema modifications via API. This is
the expected behavior on production and cloud deployments. Offer the user
two options:
1. **Admin panel** — go to Strapi admin → Content-Type Builder, create the
   content type or component manually with the required fields, then you can
   populate data via `collection create`
2. **Dev mode** — switch Strapi to local/dev mode where the Content-Type
   Builder API allows write operations, then retry the command

**Available field types:** string, text, richtext, integer, biginteger, float,
decimal, boolean, date, time, datetime, json, uid, email, password,
enumeration, relation, component, dynamiczone, media.

### Edit form layout (field order, sizes, metadata)

**Only works on local/dev Strapi instances.** Production deployments block
layout configuration via API.

```bash
# Get the current edit form layout for a content type
npx tsx src/index.ts layout get api::article.article

# Get layout for a component
npx tsx src/index.ts layout get-component shared.seo

# Update a single field's display settings (label, description, placeholder, size)
npx tsx src/index.ts layout set-field api::article.article title '{"edit":{"label":"Article Title","description":"Main heading of the article","size":6}}'

# Reorder fields in the edit form (12-column grid, sizes per row must sum to 12)
npx tsx src/index.ts layout reorder api::article.article '[[{"name":"title","size":6},{"name":"slug","size":6}],[{"name":"content","size":12}],[{"name":"cover","size":6},{"name":"category","size":6}]]'

# Full layout update (edit rows + list columns + field metadata)
npx tsx src/index.ts layout update api::article.article '{"layouts":{"edit":[[{"name":"title","size":6},{"name":"slug","size":6}],[{"name":"content","size":12}]],"list":["title","createdAt","updatedAt"]},"metadatas":{"title":{"edit":{"label":"Title","visible":true,"editable":true}}}}'

# Update component layout
npx tsx src/index.ts layout update-component shared.seo '{"layouts":{"edit":[[{"name":"metaTitle","size":6},{"name":"metaDescription","size":6}]]}}'
```

**Typical use case — stack fields vertically, pair only coordinates:**

```bash
# All fields full-width (size:12) EXCEPT latitude+longitude side by side (size:6 each)
npx tsx src/index.ts layout reorder api::reception-address.reception-address '[[{"name":"name","size":12}],[{"name":"address","size":12}],[{"name":"description","size":12}],[{"name":"latitude","size":6},{"name":"longitude","size":6}]]'
```

This puts each field on its own row (full width) except lat/lng which share a row.
**No schema changes needed** — field types stay the same, only visual layout changes.

**Recommended workflow:**

1. `layout get <uid>` — read current layout first to see field names, sizes, order
2. `layout set-field` — for changing a single field's label/description/size
3. `layout reorder` — for reordering fields (each row is an array of `{name, size}`)
4. `layout update` — for complex changes (full replacement of layouts + metadatas)

**Edit layout grid:** Strapi uses a 12-column grid. Field `size` values in a row
must sum to 12. Common sizes: 12 (full width), 6 (half), 4 (third), 3 (quarter).

**Field metadata properties (edit):**
- `label` — display label in the form
- `description` — help text below the field
- `placeholder` — placeholder text for text inputs
- `visible` — whether the field is shown in the edit form
- `editable` — whether the field can be edited
- `mainField` — for relation fields, which field of the related type to display
- `size` — column width (1–12)

**Field metadata properties (list):**
- `label` — column header in list view
- `searchable` — whether the field is searchable in list view
- `sortable` — whether the column is sortable

**If layout commands fail with 403:** Offer the user two options:
1. **Admin panel** — configure the layout in Strapi admin → Content-Type
   Builder → select the type → Configure the view
2. **Dev mode** — switch Strapi to local/dev mode where the API allows
   layout configuration, then retry the command

### Files (Media Library)

```bash
npx tsx src/index.ts files find [queryParams]
npx tsx src/index.ts files findOne <fileID>
npx tsx src/index.ts files update <fileID> <fileInfo>
npx tsx src/index.ts files delete <fileID>

# Upload from local filesystem
npx tsx src/index.ts files upload /path/to/image.jpg

# Upload from URL
npx tsx src/index.ts files upload https://example.com/photo.png

# Upload with metadata (name, alt text, caption)
npx tsx src/index.ts files upload /path/to/hero.png '{"name":"homepage-hero","alternativeText":"Hero banner","caption":"Main page hero image"}'

# Upload from URL with metadata
npx tsx src/index.ts files upload https://example.com/banner.jpg '{"alternativeText":"Banner image"}'

# Upload and link to a content entry (attach cover image to an article)
npx tsx src/index.ts files upload /path/to/cover.jpg '{"alternativeText":"Article cover"}' '{"ref":"api::article.article","refId":"abc123","field":"cover"}'
```

**Upload parameters:**
- `source` (required) — local file path OR URL (`http://` / `https://`)
- `fileInfo` (optional) — JSON with `name`, `alternativeText`, `caption`
- `linkInfo` (optional) — JSON with `ref` (content type UID), `refId` (document ID), `field` (media field name)

When uploading from URL, the file is downloaded first and then uploaded to Strapi.
MIME type is detected from the URL's Content-Type header (with fallback to file extension).
Files uploaded via API are placed in the "API Uploads" folder in Strapi's Media Library.

### Users & Permissions

Manage end users (not admin users), their roles, and authentication.

```bash
# List all end users
npx tsx src/index.ts users find

# List with filters (e.g. only confirmed users)
npx tsx src/index.ts users find '{"confirmed":"true"}'

# Get a specific user
npx tsx src/index.ts users findOne 3

# Get current authenticated user
npx tsx src/index.ts users me

# Create a new end user
npx tsx src/index.ts users create '{"username":"jane","email":"jane@example.com","password":"Str0ng!Pass","role":1}'

# Update user
npx tsx src/index.ts users update 3 '{"blocked":false,"confirmed":true}'

# Delete user
npx tsx src/index.ts users delete 3

# Count users
npx tsx src/index.ts users count
```

**Roles management:**

```bash
# List all end-user roles (Public, Authenticated, custom)
npx tsx src/index.ts users roles

# Get role details with its permissions
npx tsx src/index.ts users role 1
```

**Authentication (for front-end user flows):**

```bash
# Login — returns JWT token and user data
npx tsx src/index.ts users login '{"identifier":"user@example.com","password":"password123"}'

# Register a new end user (if signups are enabled)
npx tsx src/index.ts users register '{"username":"newuser","email":"new@example.com","password":"Str0ng!Pass"}'

# Request password reset email
npx tsx src/index.ts users forgot-password '{"email":"user@example.com"}'

# Reset password with token from email
npx tsx src/index.ts users reset-password '{"code":"resetToken","password":"NewPass!123","passwordConfirmation":"NewPass!123"}'
```

**Important notes:**
- `users find/findOne/create/update/delete` require the API token to have
  permissions for "Users-permissions" → "User" actions
- `users login/register` work without authentication (public endpoints)
- `identifier` in login can be either email or username
- The `role` field in create/update is the numeric role ID (get IDs from `users roles`)

### Locales (i18n)

```bash
# List all configured locales
npx tsx src/index.ts locale list

# Get a specific locale by ID or code
npx tsx src/index.ts locale get fr
npx tsx src/index.ts locale get 2

# Create a new locale
npx tsx src/index.ts locale create '{"name":"French (France)","code":"fr","isDefault":false}'

# Delete a locale by ID
npx tsx src/index.ts locale delete 3
```

Locale codes follow ISO format (e.g. `en`, `fr`, `de`, `es`, `uk`, `ja`, `zh`).
Locales must exist in Strapi before you can create or query localized content.

### Localized content (translations)

Use the `localize` domain for all translation workflows. It provides locale-first
commands that are clearer than passing `locale` as a query param.

```bash
# Get content in a specific locale
npx tsx src/index.ts localize get collection articles fr
npx tsx src/index.ts localize get collection articles fr abc123
npx tsx src/index.ts localize get single homepage es

# Get content in ALL configured locales at once
npx tsx src/index.ts localize get-all collection articles abc123
npx tsx src/index.ts localize get-all single homepage

# Check translation status — which locales exist for a document
npx tsx src/index.ts localize status collection articles abc123
npx tsx src/index.ts localize status single homepage

# Create a localized version
npx tsx src/index.ts localize create collection articles fr '{"title":"Bonjour"}'
npx tsx src/index.ts localize create single homepage es '{"title":"Bienvenidos"}'

# Update a localized version
npx tsx src/index.ts localize update collection articles fr abc123 '{"title":"Titre mis à jour"}'
npx tsx src/index.ts localize update single homepage es '{"title":"Página principal"}'

# Delete a specific locale version only
npx tsx src/index.ts localize delete collection articles fr abc123
npx tsx src/index.ts localize delete single homepage fr
```

**Workflow for translating content:**

1. Use `localize status` to see which locales exist for a document
2. Use `localize get` to read the source locale content
3. Use `localize create` or `localize update` to write the translation
4. Use `localize get-all` to verify all translations

### Raw fetch

```bash
npx tsx src/index.ts fetch <method> <path> [body]
```

Example: `npx tsx src/index.ts fetch GET /content-type-builder/content-types`

## JSON arguments

Pass JSON arguments as single-quoted strings:

```bash
npx tsx src/index.ts collection find articles '{"sort":"title","locale":"en"}'
npx tsx src/index.ts collection create articles '{"title":"Hello","content":"World"}'
```

## Query parameters reference

Strapi supports these query params for `find`:
- `sort` — field or array of fields (`title:asc`, `createdAt:desc`)
- `filters` — nested filter object (`{"title":{"$contains":"hello"}}`)
- `populate` — relations to include (`*` for all, or specific field names)
- `fields` — select specific fields
- `pagination` — `{"page":1,"pageSize":25}` or `{"start":0,"limit":25}`
- `locale` — content locale
- `status` — `draft` or `published`

## Error handling

All commands print JSON to stdout. On success you get the Strapi response.
On error you get `{"error": "message"}`. Check the output before proceeding.

## Important notes

- The `users` collection (users-permissions plugin) has a different API contract.
  The SDK handles this automatically — no `data` wrapper needed.
- File upload is not supported through this CLI. Use the Strapi admin panel
  or direct HTTP multipart requests for uploading new files.
- Always use `populate` to include relations in responses — Strapi does not
  include them by default.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ilya-ryzhov",
  "slug": "strapi",
  "displayName": "Strapi CMS",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771457315792,
    "commit": "https://github.com/openclaw/skills/commit/0ad807d6f1480e67b02b1e97ebea084e6b3d44ff"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "strapi",
  "version": "1.0.0",
  "description": "Manage Strapi CMS content via the official @strapi/client SDK. CRUD on collections, single types, media files; i18n locales and translations; content type introspection (schemas, relations, components); draft/publish workflow.",
  "author": "open-claw",
  "license": "MIT",
  "permissions": ["network"],
  "entry": "instructions.md",
  "tags": [
    "strapi",
    "cms",
    "headless-cms",
    "content-management",
    "api",
    "i18n",
    "localization",
    "developer-tools"
  ],
  "models": ["claude-*", "gpt-*", "gemini-*"],
  "minOpenClawVersion": "0.8.0",
  "config": {
    "STRAPI_API_TOKEN": {
      "type": "string",
      "required": true,
      "secret": true,
      "label": "API Token",
      "description": "Strapi API token with Full Access or custom permissions"
    },
    "STRAPI_BASE_URL": {
      "type": "string",
      "required": true,
      "label": "Strapi API URL",
      "placeholder": "http://localhost:1337/api",
      "description": "Base URL of your Strapi API endpoint (including /api)"
    }
  }
}
```

### package.json

```json
{
  "name": "@openclaw-skills/strapi",
  "version": "1.0.0",
  "description": "OpenClaw skill for managing Strapi CMS content — CRUD, i18n, schema introspection, draft/publish workflow",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/open-claw/strapi.git"
  },
  "keywords": [
    "openclaw",
    "strapi",
    "cms",
    "headless-cms",
    "i18n"
  ],
  "engines": {
    "node": ">=18.0.0"
  },
  "scripts": {
    "build": "tsc",
    "start": "tsx src/index.ts",
    "typecheck": "tsc --noEmit"
  },
  "dependencies": {
    "@strapi/client": "^1.6.1"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "tsx": "^4.0.0",
    "typescript": "^5.7.0"
  }
}
```

### src/client.ts

```typescript
import { strapi } from '@strapi/client';

export type StrapiClient = ReturnType<typeof strapi>;

export function createClient(): StrapiClient {
  const baseURL = process.env.STRAPI_BASE_URL;
  const auth = process.env.STRAPI_API_TOKEN;

  if (!baseURL) {
    throw new Error('STRAPI_BASE_URL environment variable is not set. Set it in openclaw.json under skills.entries.strapi.env');
  }

  if (!auth) {
    throw new Error('STRAPI_API_TOKEN environment variable is not set. Enter it as API Key during skill installation');
  }

  return strapi({ baseURL, auth });
}

/**
 * client.fetch() returns a raw Response object, not parsed JSON.
 * This helper checks the status code and calls .json() on the response.
 */
export async function fetchJson<T = unknown>(
  client: StrapiClient,
  path: string,
  init?: RequestInit
): Promise<T> {
  const response = await client.fetch(path, init);
  const resp = response as unknown as Response;
  if (!resp.ok) {
    let detail = '';
    try { detail = await resp.text(); } catch { /* ignore */ }
    throw new Error(`HTTP ${resp.status} ${resp.statusText}${detail ? ': ' + detail : ''}`);
  }
  return resp.json() as Promise<T>;
}
```

### src/handlers/collection.ts

```typescript
import type { StrapiClient } from '../client.js';

export async function handleCollection(
  client: StrapiClient,
  action: string,
  args: string[]
): Promise<unknown> {
  const resource = args[0];
  if (!resource) {
    throw new Error('Collection resource name is required (e.g. "articles")');
  }

  const manager = client.collection(resource);

  switch (action) {
    case 'find': {
      const params = args[1] ? JSON.parse(args[1]) : undefined;
      return manager.find(params);
    }

    case 'findOne': {
      const documentID = args[1];
      if (!documentID) {
        throw new Error('Document ID is required for findOne');
      }
      const params = args[2] ? JSON.parse(args[2]) : undefined;
      return manager.findOne(documentID, params);
    }

    case 'create': {
      const data = args[1];
      if (!data) {
        throw new Error('Data JSON is required for create');
      }
      const params = args[2] ? JSON.parse(args[2]) : undefined;
      return manager.create(JSON.parse(data), params);
    }

    case 'update': {
      const documentID = args[1];
      const data = args[2];
      if (!documentID || !data) {
        throw new Error('Document ID and data JSON are required for update');
      }
      const params = args[3] ? JSON.parse(args[3]) : undefined;
      return manager.update(documentID, JSON.parse(data), params);
    }

    case 'delete': {
      const documentID = args[1];
      if (!documentID) {
        throw new Error('Document ID is required for delete');
      }
      const params = args[2] ? JSON.parse(args[2]) : undefined;
      return manager.delete(documentID, params);
    }

    default:
      throw new Error(
        `Unknown collection action: "${action}". Use: find, findOne, create, update, delete`
      );
  }
}
```

### src/handlers/content.ts

```typescript
import type { StrapiClient } from '../client.js';
import { fetchJson } from '../client.js';

interface Attribute {
  type: string;
  required?: boolean;
  unique?: boolean;
  default?: unknown;
  minLength?: number;
  maxLength?: number;
  min?: number;
  max?: number;
  enum?: string[];
  private?: boolean;
  configurable?: boolean;
  relation?: string;
  target?: string;
  mappedBy?: string;
  inversedBy?: string;
  component?: string;
  components?: string[];
  repeatable?: boolean;
  pluginOptions?: Record<string, unknown>;
  [key: string]: unknown;
}

interface ContentType {
  uid: string;
  apiID: string;
  schema: {
    singularName: string;
    pluralName: string;
    displayName: string;
    kind: 'collectionType' | 'singleType';
    draftAndPublish: boolean;
    pluginOptions?: { i18n?: { localized?: boolean } };
    attributes: Record<string, Attribute>;
  };
}

interface ComponentType {
  uid: string;
  category: string;
  schema: {
    displayName: string;
    attributes: Record<string, Attribute>;
  };
}

interface ContentTypesResponse {
  data: ContentType[];
}

interface ComponentsResponse {
  data: ComponentType[];
}

function describeField(name: string, attr: Attribute) {
  const info: Record<string, unknown> = {
    name,
    type: attr.type,
  };

  if (attr.required) info.required = true;
  if (attr.unique) info.unique = true;
  if (attr.default !== undefined) info.default = attr.default;
  if (attr.private) info.private = true;

  if (attr.minLength !== undefined) info.minLength = attr.minLength;
  if (attr.maxLength !== undefined) info.maxLength = attr.maxLength;
  if (attr.min !== undefined) info.min = attr.min;
  if (attr.max !== undefined) info.max = attr.max;
  if (attr.enum) info.allowedValues = attr.enum;

  if (attr.type === 'relation') {
    info.relation = attr.relation;
    info.target = attr.target;
    if (attr.mappedBy) info.mappedBy = attr.mappedBy;
    if (attr.inversedBy) info.inversedBy = attr.inversedBy;
  }

  if (attr.type === 'component') {
    info.component = attr.component;
    info.repeatable = attr.repeatable ?? false;
  }

  if (attr.type === 'dynamiczone') {
    info.components = attr.components;
  }

  const i18n = attr.pluginOptions?.i18n as { localized?: boolean } | undefined;
  if (i18n?.localized) {
    info.localized = true;
  }

  return info;
}

async function fetchContentTypes(client: StrapiClient): Promise<ContentType[]> {
  const response = await fetchJson<ContentTypesResponse>(
    client,
    '/content-type-builder/content-types',
    { method: 'GET' }
  );
  return response.data;
}

async function findContentType(
  client: StrapiClient,
  apiID: string
): Promise<ContentType> {
  const allTypes = await fetchContentTypes(client);
  const ct = allTypes.find(
    (t) =>
      t.apiID === apiID ||
      t.schema.singularName === apiID ||
      t.schema.pluralName === apiID
  );
  if (!ct) {
    throw new Error(`Content type "${apiID}" not found`);
  }
  return ct;
}

export async function handleContent(
  client: StrapiClient,
  action: string,
  args: string[]
): Promise<unknown> {
  switch (action) {
    case 'types': {
      const allTypes = await fetchContentTypes(client);
      return allTypes
        .filter((ct) => ct.uid.startsWith('api::'))
        .map((ct) => {
          const i18n = ct.schema.pluginOptions?.i18n;
          return {
            uid: ct.uid,
            apiID: ct.apiID,
            displayName: ct.schema.displayName,
            kind: ct.schema.kind,
            pluralName: ct.schema.pluralName,
            singularName: ct.schema.singularName,
            draftAndPublish: ct.schema.draftAndPublish,
            localized: !!i18n?.localized,
            fields: Object.entries(ct.schema.attributes).map(([name, attr]) =>
              describeField(name, attr)
            ),
          };
        });
    }

    case 'schema': {
      const apiID = args[0];
      if (!apiID) {
        throw new Error('API ID is required (e.g. "article", "restaurant")');
      }

      const ct = await findContentType(client, apiID);
      const i18n = ct.schema.pluginOptions?.i18n;

      return {
        uid: ct.uid,
        apiID: ct.apiID,
        displayName: ct.schema.displayName,
        kind: ct.schema.kind,
        draftAndPublish: ct.schema.draftAndPublish,
        localized: !!i18n?.localized,
        fields: Object.entries(ct.schema.attributes).map(([name, attr]) =>
          describeField(name, attr)
        ),
      };
    }

    case 'components': {
      const response = await fetchJson<ComponentsResponse>(
        client,
        '/content-type-builder/components',
        { method: 'GET' }
      );

      return response.data.map((comp) => ({
        uid: comp.uid,
        category: comp.category,
        displayName: comp.schema.displayName,
        fields: Object.entries(comp.schema.attributes).map(([name, attr]) =>
          describeField(name, attr)
        ),
      }));
    }

    case 'component': {
      const compUid = args[0];
      if (!compUid) {
        throw new Error('Component UID is required (e.g. "shared.seo")');
      }

      const response = await fetchJson<ComponentsResponse>(
        client,
        '/content-type-builder/components',
        { method: 'GET' }
      );

      const comp = response.data.find((c) => c.uid === compUid);
      if (!comp) {
        throw new Error(`Component "${compUid}" not found`);
      }

      return {
        uid: comp.uid,
        category: comp.category,
        displayName: comp.schema.displayName,
        fields: Object.entries(comp.schema.attributes).map(([name, attr]) =>
          describeField(name, attr)
        ),
      };
    }

    case 'relations': {
      const allTypes = await fetchContentTypes(client);
      const apiTypes = allTypes.filter((ct) => ct.uid.startsWith('api::'));

      const relations: Array<{
        from: string;
        field: string;
        relation: string;
        to: string;
      }> = [];

      for (const ct of apiTypes) {
        for (const [fieldName, attr] of Object.entries(ct.schema.attributes)) {
          if (attr.type === 'relation' && attr.target) {
            relations.push({
              from: ct.schema.displayName,
              field: fieldName,
              relation: attr.relation ?? 'unknown',
              to: attr.target,
            });
          }
        }
      }

      return relations;
    }

    case 'inspect': {
      const resource = args[0];
      if (!resource) {
        throw new Error('Resource name is required (e.g. "articles")');
      }

      const ct = await findContentType(client, resource);
      const isSingle = ct.schema.kind === 'singleType';
      const documentId = args[1];

      if (isSingle) {
        return client.single(resource).find({ populate: '*' });
      }

      if (documentId) {
        return client.collection(resource).findOne(documentId, { populate: '*' });
      }

      return client.collection(resource).find({
        populate: '*',
        pagination: { page: 1, pageSize: 1 },
      });
    }

    case 'drafts': {
      const resource = args[0];
      if (!resource) {
        throw new Error('Resource name is required (e.g. "articles")');
      }
      const extraParams = args[1] ? JSON.parse(args[1]) : {};
      return client
        .collection(resource)
        .find({ ...extraParams, status: 'draft' });
    }

    case 'published': {
      const resource = args[0];
      if (!resource) {
        throw new Error('Resource name is required (e.g. "articles")');
      }
      const extraParams = args[1] ? JSON.parse(args[1]) : {};
      return client
        .collection(resource)
        .find({ ...extraParams, status: 'published' });
    }

    case 'publish': {
      const resource = args[0];
      const documentId = args[1];
      if (!resource || !documentId) {
        throw new Error('Resource and document ID are required');
      }
      const extraParams = args[2] ? JSON.parse(args[2]) : {};
      return client
        .collection(resource)
        .update(documentId, {}, { ...extraParams, status: 'published' });
    }

    case 'unpublish': {
      const resource = args[0];
      const documentId = args[1];
      if (!resource || !documentId) {
        throw new Error('Resource and document ID are required');
      }
      const extraParams = args[2] ? JSON.parse(args[2]) : {};
      return client
        .collection(resource)
        .update(documentId, {}, { ...extraParams, status: 'draft' });
    }

    case 'create-draft': {
      const resource = args[0];
      const data = args[1];
      if (!resource || !data) {
        throw new Error('Resource and data JSON are required');
      }
      return client.collection(resource).create(JSON.parse(data));
    }

    case 'create-published': {
      const resource = args[0];
      const data = args[1];
      if (!resource || !data) {
        throw new Error('Resource and data JSON are required');
      }
      return client
        .collection(resource)
        .create(JSON.parse(data), { status: 'published' });
    }

    default:
      throw new Error(
        `Unknown content action: "${action}". Use: types, schema, components, component, relations, inspect, drafts, published, publish, unpublish, create-draft, create-published`
      );
  }
}
```

### src/handlers/files.ts

```typescript
import { readFileSync, existsSync } from 'node:fs';
import { basename } from 'node:path';
import type { StrapiClient } from '../client.js';
import { fetchJson } from '../client.js';

const MIME_MAP: Record<string, string> = {
  jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png',
  gif: 'image/gif', webp: 'image/webp', svg: 'image/svg+xml',
  pdf: 'application/pdf', doc: 'application/msword',
  docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  xls: 'application/vnd.ms-excel',
  xlsx: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
  mp4: 'video/mp4', webm: 'video/webm', mp3: 'audio/mpeg',
  json: 'application/json', txt: 'text/plain', csv: 'text/csv',
  zip: 'application/zip',
};

function getMimeType(name: string): string {
  const ext = name.split('.').pop()?.toLowerCase() ?? '';
  return MIME_MAP[ext] ?? 'application/octet-stream';
}

function isUrl(source: string): boolean {
  return /^https?:\/\//i.test(source);
}

function extractFileName(source: string): string {
  if (isUrl(source)) {
    const urlPath = new URL(source).pathname;
    const name = basename(urlPath);
    return name || 'download';
  }
  return basename(source);
}

async function fetchFileFromUrl(url: string): Promise<{ buffer: ArrayBuffer; mimeType: string; fileName: string }> {
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`Failed to download file from ${url}: HTTP ${response.status} ${response.statusText}`);
  }
  const contentType = response.headers.get('content-type');
  const fileName = extractFileName(url);
  const mimeType = contentType?.split(';')[0]?.trim() || getMimeType(fileName);
  const buffer = await response.arrayBuffer();
  return { buffer, mimeType, fileName };
}

export async function handleFiles(
  client: StrapiClient,
  action: string,
  args: string[]
): Promise<unknown> {
  const files = client.files;

  switch (action) {
    case 'find': {
      const params = args[0] ? JSON.parse(args[0]) : undefined;
      return files.find(params);
    }

    case 'findOne': {
      const fileId = args[0];
      if (!fileId) {
        throw new Error('File ID is required for findOne');
      }
      return files.findOne(Number(fileId));
    }

    case 'upload': {
      const source = args[0];
      if (!source) {
        throw new Error(
          'Usage: files upload <source> [fileInfo] [linkInfo]\n' +
          'source: local file path OR URL (http:// or https://)\n' +
          'fileInfo (optional): JSON with name, alternativeText, caption\n' +
          '  e.g. \'{"name":"hero","alternativeText":"Hero image","caption":"Main banner"}\'\n' +
          'linkInfo (optional): JSON to link file to an entry\n' +
          '  e.g. \'{"ref":"api::article.article","refId":"abc123","field":"cover"}\''
        );
      }

      let fileData: ArrayBuffer;
      let fileName: string;
      let mimeType: string;

      if (isUrl(source)) {
        const downloaded = await fetchFileFromUrl(source);
        fileData = downloaded.buffer;
        fileName = downloaded.fileName;
        mimeType = downloaded.mimeType;
      } else {
        if (!existsSync(source)) {
          throw new Error(`File not found: ${source}`);
        }
        const buffer = readFileSync(source);
        fileData = buffer.buffer.slice(buffer.byteOffset, buffer.byteOffset + buffer.byteLength);
        fileName = basename(source);
        mimeType = getMimeType(source);
      }

      const blob = new Blob([fileData], { type: mimeType });
      const formData = new FormData();
      formData.append('files', blob, fileName);

      if (args[1]) {
        const fileInfo = JSON.parse(args[1]) as Record<string, string>;
        formData.append('fileInfo', JSON.stringify(fileInfo));
      }

      if (args[2]) {
        const linkInfo = JSON.parse(args[2]) as Record<string, string>;
        if (linkInfo.ref) formData.append('ref', linkInfo.ref);
        if (linkInfo.refId) formData.append('refId', linkInfo.refId);
        if (linkInfo.field) formData.append('field', linkInfo.field);
      }

      return fetchJson(client, '/upload', {
        method: 'POST',
        body: formData as unknown as RequestInit['body'],
      });
    }

    case 'update': {
      const fileId = args[0];
      const fileInfo = args[1];
      if (!fileId || !fileInfo) {
        throw new Error('File ID and fileInfo JSON are required for update');
      }
      return files.update(Number(fileId), JSON.parse(fileInfo));
    }

    case 'delete': {
      const fileId = args[0];
      if (!fileId) {
        throw new Error('File ID is required for delete');
      }
      return files.delete(Number(fileId));
    }

    default:
      throw new Error(
        `Unknown files action: "${action}". Use: find, findOne, upload, update, delete`
      );
  }
}
```

### src/handlers/layout.ts

```typescript
import type { StrapiClient } from '../client.js';
import { fetchJson } from '../client.js';

const READONLY_HINT =
  'Layout configuration is not available on this Strapi instance (HTTP 403). ' +
  'Two options: ' +
  '1) Configure form layout in the Strapi admin panel → Content-Type Builder → select the type → Configure the view. ' +
  '2) Switch Strapi to local/dev mode where the Content-Type Builder API allows write operations.';

async function layoutFetch<T = unknown>(
  client: StrapiClient,
  path: string,
  init?: RequestInit
): Promise<T> {
  try {
    return await fetchJson<T>(client, path, init);
  } catch (err: unknown) {
    const msg = err instanceof Error ? err.message : String(err);
    if (/40[13]|forbidden|unauthorized/i.test(msg)) {
      throw new Error(READONLY_HINT);
    }
    throw err;
  }
}

interface FieldMetadata {
  edit?: {
    label?: string;
    description?: string;
    placeholder?: string;
    visible?: boolean;
    editable?: boolean;
    mainField?: string;
    size?: number;
  };
  list?: {
    label?: string;
    searchable?: boolean;
    sortable?: boolean;
  };
}

interface LayoutField {
  name: string;
  size: number;
}

interface LayoutRow {
  fields: LayoutField[];
}

interface LayoutConfiguration {
  uid: string;
  settings: Record<string, unknown>;
  metadatas: Record<string, FieldMetadata>;
  layouts: {
    edit: LayoutRow[];
    list: string[];
  };
}

interface ConfigurationResponse {
  data: LayoutConfiguration;
}

interface ConfigurationUpdatePayload {
  layouts?: {
    edit?: LayoutRow[];
    list?: string[];
  };
  metadatas?: Record<string, FieldMetadata>;
  settings?: Record<string, unknown>;
}

export async function handleLayout(
  client: StrapiClient,
  action: string,
  args: string[]
): Promise<unknown> {
  switch (action) {
    case 'get': {
      const uid = args[0];
      if (!uid) {
        throw new Error(
          'Usage: layout get <uid>\n' +
          'uid: full content type UID like "api::article.article"\n' +
          'Returns: edit form layout (field order, sizes, grouping), list view columns, and field metadata'
        );
      }

      const config = await layoutFetch<ConfigurationResponse>(
        client,
        `/content-type-builder/content-types/${uid}/configuration`
      );

      return {
        uid,
        editLayout: config.data.layouts.edit,
        listLayout: config.data.layouts.list,
        fieldMetadata: config.data.metadatas,
        settings: config.data.settings,
      };
    }

    case 'get-component': {
      const uid = args[0];
      if (!uid) {
        throw new Error(
          'Usage: layout get-component <uid>\n' +
          'uid: component UID like "shared.seo"'
        );
      }

      const config = await layoutFetch<ConfigurationResponse>(
        client,
        `/content-type-builder/components/${uid}/configuration`
      );

      return {
        uid,
        editLayout: config.data.layouts.edit,
        listLayout: config.data.layouts.list,
        fieldMetadata: config.data.metadatas,
        settings: config.data.settings,
      };
    }

    case 'update': {
      const uid = args[0];
      const raw = args[1];
      if (!uid || !raw) {
        throw new Error(
          'Usage: layout update <uid> <payload>\n' +
          'uid: full content type UID like "api::article.article"\n' +
          'Payload example:\n' +
          '{\n' +
          '  "layouts": {\n' +
          '    "edit": [\n' +
          '      [{"name":"title","size":6},{"name":"slug","size":6}],\n' +
          '      [{"name":"content","size":12}]\n' +
          '    ],\n' +
          '    "list": ["title","createdAt","updatedAt"]\n' +
          '  },\n' +
          '  "metadatas": {\n' +
          '    "title": {"edit":{"label":"Article Title","description":"Main heading","visible":true,"editable":true}}\n' +
          '  }\n' +
          '}'
        );
      }

      let payload: ConfigurationUpdatePayload;
      try {
        payload = JSON.parse(raw) as ConfigurationUpdatePayload;
      } catch {
        throw new Error('Invalid JSON payload. Must be a valid JSON string with layouts and/or metadatas.');
      }

      return {
        warning: 'This will change the edit form layout in Strapi admin panel. Only works on local/dev instances.',
        result: await layoutFetch(
          client,
          `/content-type-builder/content-types/${uid}/configuration`,
          {
            method: 'PUT',
            body: JSON.stringify(payload),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    case 'update-component': {
      const uid = args[0];
      const raw = args[1];
      if (!uid || !raw) {
        throw new Error(
          'Usage: layout update-component <uid> <payload>\n' +
          'uid: component UID like "shared.seo"\n' +
          'Payload: same format as "layout update"'
        );
      }

      let payload: ConfigurationUpdatePayload;
      try {
        payload = JSON.parse(raw) as ConfigurationUpdatePayload;
      } catch {
        throw new Error('Invalid JSON payload. Must be a valid JSON string with layouts and/or metadatas.');
      }

      return {
        warning: 'This will change the component form layout in Strapi admin panel. Only works on local/dev instances.',
        result: await layoutFetch(
          client,
          `/content-type-builder/components/${uid}/configuration`,
          {
            method: 'PUT',
            body: JSON.stringify(payload),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    case 'set-field': {
      const uid = args[0];
      const fieldName = args[1];
      const raw = args[2];
      if (!uid || !fieldName || !raw) {
        throw new Error(
          'Usage: layout set-field <uid> <fieldName> <metadata>\n' +
          'Example: layout set-field api::article.article title \'{"edit":{"label":"Article Title","description":"Enter the main heading","size":6}}\''
        );
      }

      let meta: FieldMetadata;
      try {
        meta = JSON.parse(raw) as FieldMetadata;
      } catch {
        throw new Error('Invalid JSON for field metadata.');
      }

      const current = await layoutFetch<ConfigurationResponse>(
        client,
        `/content-type-builder/content-types/${uid}/configuration`
      );

      const updatedMetadatas = {
        ...current.data.metadatas,
        [fieldName]: {
          ...current.data.metadatas[fieldName],
          ...meta,
          edit: {
            ...current.data.metadatas[fieldName]?.edit,
            ...meta.edit,
          },
          list: {
            ...current.data.metadatas[fieldName]?.list,
            ...meta.list,
          },
        },
      };

      return {
        warning: 'This will change field display settings. Only works on local/dev instances.',
        field: fieldName,
        metadata: meta,
        result: await layoutFetch(
          client,
          `/content-type-builder/content-types/${uid}/configuration`,
          {
            method: 'PUT',
            body: JSON.stringify({
              layouts: current.data.layouts,
              metadatas: updatedMetadatas,
              settings: current.data.settings,
            }),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    case 'reorder': {
      const uid = args[0];
      const raw = args[1];
      if (!uid || !raw) {
        throw new Error(
          'Usage: layout reorder <uid> <editLayout>\n' +
          'editLayout: array of rows, each row is an array of {name, size} objects\n' +
          'Example: layout reorder api::article.article \'[[{"name":"title","size":6},{"name":"slug","size":6}],[{"name":"content","size":12}]]\'\n' +
          'Field sizes must sum to 12 per row (12-column grid)'
        );
      }

      let editLayout: LayoutRow[];
      try {
        const parsed = JSON.parse(raw) as Array<Array<{ name: string; size: number }>>;
        editLayout = parsed.map((row) => ({ fields: row }));
      } catch {
        throw new Error('Invalid JSON for edit layout. Expected array of rows: [[{"name":"field","size":6},...],...]');
      }

      const current = await layoutFetch<ConfigurationResponse>(
        client,
        `/content-type-builder/content-types/${uid}/configuration`
      );

      return {
        warning: 'This will reorder fields in the edit form. Only works on local/dev instances.',
        result: await layoutFetch(
          client,
          `/content-type-builder/content-types/${uid}/configuration`,
          {
            method: 'PUT',
            body: JSON.stringify({
              layouts: {
                edit: editLayout,
                list: current.data.layouts.list,
              },
              metadatas: current.data.metadatas,
              settings: current.data.settings,
            }),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    default:
      throw new Error(
        `Unknown layout action: "${action}". ` +
        'Use: get, get-component, update, update-component, set-field, reorder'
      );
  }
}
```

### src/handlers/locale.ts

```typescript
import type { StrapiClient } from '../client.js';
import { fetchJson } from '../client.js';
import type { StrapiLocale } from '../types.js';

export async function handleLocale(
  client: StrapiClient,
  action: string,
  args: string[]
): Promise<unknown> {
  switch (action) {
    case 'list': {
      return fetchJson<StrapiLocale[]>(client, '/i18n/locales', { method: 'GET' });
    }

    case 'get': {
      const localeId = args[0];
      if (!localeId) {
        throw new Error('Locale ID is required for get');
      }
      const locales = await fetchJson<StrapiLocale[]>(client, '/i18n/locales', { method: 'GET' });
      const found = locales.find(
        (l) => String(l.id) === localeId || l.code === localeId
      );
      if (!found) {
        throw new Error(`Locale "${localeId}" not found`);
      }
      return found;
    }

    case 'create': {
      const data = args[0];
      if (!data) {
        throw new Error(
          'Data JSON is required for create (e.g. {"name":"French","code":"fr","isDefault":false})'
        );
      }
      return fetchJson(client, '/i18n/locales', {
        method: 'POST',
        body: data,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    case 'delete': {
      const localeId = args[0];
      if (!localeId) {
        throw new Error('Locale ID is required for delete');
      }
      return fetchJson(client, `/i18n/locales/${localeId}`, { method: 'DELETE' });
    }

    default:
      throw new Error(
        `Unknown locale action: "${action}". Use: list, get, create, delete`
      );
  }
}
```

### src/handlers/localize.ts

```typescript
import type { StrapiClient } from '../client.js';
import { fetchJson } from '../client.js';
import type { StrapiLocale } from '../types.js';

interface StrapiEntry {
  documentId?: string;
  locale?: string;
  [key: string]: unknown;
}

interface StrapiResponse {
  data: StrapiEntry | StrapiEntry[];
  meta?: unknown;
}

async function getLocales(client: StrapiClient): Promise<StrapiLocale[]> {
  return fetchJson<StrapiLocale[]>(client, '/i18n/locales', { method: 'GET' });
}

async function fetchForLocale(
  client: StrapiClient,
  type: 'collection' | 'single',
  resource: string,
  locale: string,
  extraParams?: Record<string, unknown>,
  documentId?: string
): Promise<unknown> {
  const params = { locale, ...extraParams };

  if (type === 'collection') {
    const manager = client.collection(resource);
    if (documentId) {
      return manager.findOne(documentId, params);
    }
    return manager.find(params);
  }

  return client.single(resource).find(params);
}

export async function handleLocalize(
  client: StrapiClient,
  action: string,
  args: string[]
): Promise<unknown> {
  switch (action) {
    case 'get': {
      const type = args[0] as 'collection' | 'single';
      const resource = args[1];
      const locale = args[2];

      if (!type || !resource || !locale) {
        throw new Error(
          'Usage: localize get <collection|single> <resource> <locale> [documentID] [queryParams]'
        );
      }

      const documentId = type === 'collection' ? args[3] : undefined;
      const paramsArg = type === 'collection' ? args[4] : args[3];
      const extraParams = paramsArg ? JSON.parse(paramsArg) : undefined;

      return fetchForLocale(client, type, resource, locale, extraParams, documentId);
    }

    case 'get-all': {
      const type = args[0] as 'collection' | 'single';
      const resource = args[1];
      const documentId = type === 'collection' ? args[2] : undefined;
      const paramsArg = type === 'collection' ? args[3] : args[2];
      const extraParams = paramsArg ? JSON.parse(paramsArg) : undefined;

      if (!type || !resource) {
        throw new Error(
          'Usage: localize get-all <collection|single> <resource> [documentID] [queryParams]'
        );
      }

      const locales = await getLocales(client);
      const results: Record<string, unknown> = {};

      for (const loc of locales) {
        try {
          results[loc.code] = await fetchForLocale(
            client, type, resource, loc.code, extraParams, documentId
          );
        } catch {
          results[loc.code] = null;
        }
      }

      return { locales: locales.map((l) => l.code), content: results };
    }

    case 'create': {
      const type = args[0] as 'collection' | 'single';
      const resource = args[1];
      const locale = args[2];
      const data = args[3];

      if (!type || !resource || !locale || !data) {
        throw new Error(
          'Usage: localize create <collection|single> <resource> <locale> <data>'
        );
      }

      if (type === 'collection') {
        return client.collection(resource).create(JSON.parse(data), { locale });
      }

      return client.single(resource).update(JSON.parse(data), { locale });
    }

    case 'update': {
      const type = args[0] as 'collection' | 'single';
      const resource = args[1];
      const locale = args[2];

      if (type === 'collection') {
        const documentId = args[3];
        const data = args[4];
        if (!resource || !locale || !documentId || !data) {
          throw new Error(
            'Usage: localize update collection <resource> <locale> <documentID> <data>'
          );
        }
        return client.collection(resource).update(documentId, JSON.parse(data), { locale });
      }

      const data = args[3];
      if (!resource || !locale || !data) {
        throw new Error(
          'Usage: localize update single <resource> <locale> <data>'
        );
      }
      return client.single(resource).update(JSON.parse(data), { locale });
    }

    case 'delete': {
      const type = args[0] as 'collection' | 'single';
      const resource = args[1];
      const locale = args[2];

      if (!type || !resource || !locale) {
        throw new Error(
          'Usage: localize delete <collection|single> <resource> <locale> [documentID]'
        );
      }

      if (type === 'collection') {
        const documentId = args[3];
        if (!documentId) {
          throw new Error(
            'Usage: localize delete collection <resource> <locale> <documentID>'
          );
        }
        return client.collection(resource).delete(documentId, { locale });
      }

      return client.single(resource).delete({ locale });
    }

    case 'status': {
      const type = args[0] as 'collection' | 'single';
      const resource = args[1];
      const documentId = type === 'collection' ? args[2] : undefined;

      if (!type || !resource || (type === 'collection' && !documentId)) {
        throw new Error(
          'Usage: localize status <collection|single> <resource> [documentID]'
        );
      }

      const locales = await getLocales(client);
      const status: Record<string, { exists: boolean; updatedAt?: string }> = {};

      for (const loc of locales) {
        try {
          const result = await fetchForLocale(
            client, type, resource, loc.code, { fields: ['updatedAt'] }, documentId
          ) as StrapiResponse;

          const entry = Array.isArray(result.data) ? result.data[0] : result.data;
          status[loc.code] = {
            exists: !!entry,
            updatedAt: entry?.updatedAt as string | undefined,
          };
        } catch {
          status[loc.code] = { exists: false };
        }
      }

      return {
        resource,
        documentId: documentId ?? null,
        locales: locales.map((l) => ({
          code: l.code,
          name: l.name,
          isDefault: l.isDefault,
        })),
        translations: status,
      };
    }

    default:
      throw new Error(
        `Unknown localize action: "${action}". Use: get, get-all, create, update, delete, status`
      );
  }
}
```

### src/handlers/schema.ts

```typescript
import type { StrapiClient } from '../client.js';
import { fetchJson } from '../client.js';

const WARNING =
  '⚠️  This is a DESTRUCTIVE operation that modifies the database schema. ' +
  'Strapi will restart after changes. ' +
  'This may not work on production/cloud deployments.';

const READONLY_HINT =
  'Schema write operations are not available on this Strapi instance (HTTP 403). ' +
  'Two options: ' +
  '1) Create the content type manually in the Strapi admin panel (Content-Type Builder), then use "collection create" to populate data. ' +
  '2) Switch Strapi to local/dev mode where the Content-Type Builder API allows write operations.';

async function schemaFetch<T = unknown>(
  client: StrapiClient,
  path: string,
  init: RequestInit
): Promise<T> {
  try {
    return await fetchJson<T>(client, path, init);
  } catch (err: unknown) {
    const msg = err instanceof Error ? err.message : String(err);
    if (/40[13]|forbidden|unauthorized/i.test(msg)) {
      throw new Error(READONLY_HINT);
    }
    throw err;
  }
}

interface ContentTypePayload {
  contentType: {
    displayName: string;
    singularName: string;
    pluralName: string;
    kind?: 'collectionType' | 'singleType';
    draftAndPublish?: boolean;
    description?: string;
    pluginOptions?: Record<string, unknown>;
    attributes: Record<string, unknown>;
  };
}

interface ComponentPayload {
  component: {
    category: string;
    displayName: string;
    icon?: string;
    attributes: Record<string, unknown>;
  };
}

interface ContentTypeResponse {
  data: {
    uid: string;
    [key: string]: unknown;
  };
}

interface ComponentResponse {
  data: {
    uid: string;
    [key: string]: unknown;
  };
}

function parsePayload<T>(raw: string, label: string): T {
  try {
    return JSON.parse(raw) as T;
  } catch {
    throw new Error(`Invalid JSON for ${label}. Must be a valid JSON string.`);
  }
}

export async function handleSchema(
  client: StrapiClient,
  action: string,
  args: string[]
): Promise<unknown> {
  switch (action) {
    // ─── Content Types ───

    case 'create-type': {
      const raw = args[0];
      if (!raw) {
        throw new Error(
          'Usage: schema create-type <payload>\n' +
          'Payload: {"contentType":{"displayName":"Review","singularName":"review","pluralName":"reviews","attributes":{"title":{"type":"string","required":true},"rating":{"type":"integer","min":1,"max":5}}}}'
        );
      }
      const payload = parsePayload<ContentTypePayload>(raw, 'content type');
      if (!payload.contentType?.displayName || !payload.contentType?.attributes) {
        throw new Error('Payload must include contentType.displayName and contentType.attributes');
      }

      return {
        warning: WARNING,
        result: await schemaFetch<ContentTypeResponse>(
          client,
          '/content-type-builder/content-types',
          {
            method: 'POST',
            body: JSON.stringify(payload),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    case 'update-type': {
      const uid = args[0];
      const raw = args[1];
      if (!uid || !raw) {
        throw new Error(
          'Usage: schema update-type <uid> <payload>\n' +
          'uid: full UID like "api::review.review"\n' +
          'Payload: {"contentType":{"displayName":"Review","singularName":"review","pluralName":"reviews","attributes":{...}}}'
        );
      }
      const payload = parsePayload<ContentTypePayload>(raw, 'content type');

      return {
        warning: WARNING,
        result: await schemaFetch(
          client,
          `/content-type-builder/content-types/${uid}`,
          {
            method: 'PUT',
            body: JSON.stringify(payload),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    case 'delete-type': {
      const uid = args[0];
      if (!uid) {
        throw new Error('Usage: schema delete-type <uid>  (e.g. "api::review.review")');
      }
      if (!uid.startsWith('api::')) {
        throw new Error('Only user-defined types (api::*) can be deleted');
      }

      return {
        warning: WARNING + ' Content type and ALL its data will be permanently deleted.',
        result: await schemaFetch(
          client,
          `/content-type-builder/content-types/${uid}`,
          { method: 'DELETE' }
        ),
      };
    }

    // ─── Components ───

    case 'create-component': {
      const raw = args[0];
      if (!raw) {
        throw new Error(
          'Usage: schema create-component <payload>\n' +
          'Payload: {"component":{"category":"shared","displayName":"FAQ","attributes":{"question":{"type":"string","required":true},"answer":{"type":"richtext"}}}}'
        );
      }
      const payload = parsePayload<ComponentPayload>(raw, 'component');
      if (!payload.component?.category || !payload.component?.displayName) {
        throw new Error('Payload must include component.category and component.displayName');
      }

      return {
        warning: WARNING,
        result: await schemaFetch<ComponentResponse>(
          client,
          '/content-type-builder/components',
          {
            method: 'POST',
            body: JSON.stringify(payload),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    case 'update-component': {
      const uid = args[0];
      const raw = args[1];
      if (!uid || !raw) {
        throw new Error(
          'Usage: schema update-component <uid> <payload>\n' +
          'uid: component UID like "shared.faq"\n' +
          'Payload: {"component":{"category":"shared","displayName":"FAQ","attributes":{...}}}'
        );
      }
      const payload = parsePayload<ComponentPayload>(raw, 'component');

      return {
        warning: WARNING,
        result: await schemaFetch(
          client,
          `/content-type-builder/components/${uid}`,
          {
            method: 'PUT',
            body: JSON.stringify(payload),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    case 'delete-component': {
      const uid = args[0];
      if (!uid) {
        throw new Error('Usage: schema delete-component <uid>  (e.g. "shared.faq")');
      }

      return {
        warning: WARNING + ' Component and all its usages will be removed.',
        result: await schemaFetch(
          client,
          `/content-type-builder/components/${uid}`,
          { method: 'DELETE' }
        ),
      };
    }

    // ─── Field-level helpers ───

    case 'add-field': {
      const uid = args[0];
      const fieldName = args[1];
      const fieldDef = args[2];
      if (!uid || !fieldName || !fieldDef) {
        throw new Error(
          'Usage: schema add-field <uid> <fieldName> <fieldDefinition>\n' +
          'Example: schema add-field api::article.article summary \'{"type":"text","maxLength":500}\''
        );
      }

      const currentTypes = await fetchJson<{ data: Array<{ uid: string; schema: { attributes: Record<string, unknown>; [key: string]: unknown } }> }>(
        client,
        '/content-type-builder/content-types',
        { method: 'GET' }
      );

      const ct = currentTypes.data.find((t) => t.uid === uid);
      if (!ct) {
        throw new Error(`Content type "${uid}" not found`);
      }

      const field = parsePayload<Record<string, unknown>>(fieldDef, 'field definition');
      const updatedAttributes = { ...ct.schema.attributes, [fieldName]: field };

      const { attributes: _, ...schemaRest } = ct.schema;
      const payload = {
        contentType: {
          ...schemaRest,
          attributes: updatedAttributes,
        },
      };

      return {
        warning: WARNING,
        field: { name: fieldName, definition: field },
        result: await schemaFetch(
          client,
          `/content-type-builder/content-types/${uid}`,
          {
            method: 'PUT',
            body: JSON.stringify(payload),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    case 'remove-field': {
      const uid = args[0];
      const fieldName = args[1];
      if (!uid || !fieldName) {
        throw new Error('Usage: schema remove-field <uid> <fieldName>');
      }

      const currentTypes = await fetchJson<{ data: Array<{ uid: string; schema: { attributes: Record<string, unknown>; [key: string]: unknown } }> }>(
        client,
        '/content-type-builder/content-types',
        { method: 'GET' }
      );

      const ct = currentTypes.data.find((t) => t.uid === uid);
      if (!ct) {
        throw new Error(`Content type "${uid}" not found`);
      }

      if (!(fieldName in ct.schema.attributes)) {
        throw new Error(`Field "${fieldName}" not found in ${uid}`);
      }

      const { [fieldName]: removed, ...remainingAttributes } = ct.schema.attributes;
      void removed;

      const { attributes: _, ...schemaRest } = ct.schema;
      const payload = {
        contentType: {
          ...schemaRest,
          attributes: remainingAttributes,
        },
      };

      return {
        warning: WARNING + ` Field "${fieldName}" and its data will be permanently deleted.`,
        result: await schemaFetch(
          client,
          `/content-type-builder/content-types/${uid}`,
          {
            method: 'PUT',
            body: JSON.stringify(payload),
            headers: { 'Content-Type': 'application/json' },
          }
        ),
      };
    }

    default:
      throw new Error(
        `Unknown schema action: "${action}". Use: create-type, update-type, delete-type, create-component, update-component, delete-component, add-field, remove-field`
      );
  }
}
```

### src/handlers/single.ts

```typescript
import type { StrapiClient } from '../client.js';

export async function handleSingle(
  client: StrapiClient,
  action: string,
  args: string[]
): Promise<unknown> {
  const resource = args[0];
  if (!resource) {
    throw new Error('Single type resource name is required (e.g. "homepage")');
  }

  const manager = client.single(resource);

  switch (action) {
    case 'find': {
      const params = args[1] ? JSON.parse(args[1]) : undefined;
      return manager.find(params);
    }

    case 'update': {
      const data = args[1];
      if (!data) {
        throw new Error('Data JSON is required for update');
      }
      const params = args[2] ? JSON.parse(args[2]) : undefined;
      return manager.update(JSON.parse(data), params);
    }

    case 'delete': {
      const params = args[1] ? JSON.parse(args[1]) : undefined;
      return manager.delete(params);
    }

    default:
      throw new Error(
        `Unknown single type action: "${action}". Use: find, update, delete`
      );
  }
}
```

### src/handlers/users.ts

```typescript
import type { StrapiClient } from '../client.js';
import { fetchJson } from '../client.js';

export async function handleUsers(
  client: StrapiClient,
  action: string,
  args: string[]
): Promise<unknown> {
  switch (action) {
    // ─── User CRUD ───

    case 'find': {
      const params = args[0] ? `?${new URLSearchParams(JSON.parse(args[0]) as Record<string, string>)}` : '';
      return fetchJson(client, `/users${params}`);
    }

    case 'findOne': {
      const id = args[0];
      if (!id) throw new Error('Usage: users findOne <userID>');
      return fetchJson(client, `/users/${id}`);
    }

    case 'me': {
      return fetchJson(client, '/users/me');
    }

    case 'create': {
      const raw = args[0];
      if (!raw) {
        throw new Error(
          'Usage: users create <data>\n' +
          'Required fields: username, email, password\n' +
          'Optional: role (role ID), confirmed, blocked\n' +
          'Example: \'{"username":"jane","email":"jane@example.com","password":"Str0ng!Pass","role":1}\''
        );
      }
      return fetchJson(client, '/users', {
        method: 'POST',
        body: raw,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    case 'update': {
      const id = args[0];
      const raw = args[1];
      if (!id || !raw) {
        throw new Error(
          'Usage: users update <userID> <data>\n' +
          'Example: \'{"email":"new@example.com","blocked":false}\''
        );
      }
      return fetchJson(client, `/users/${id}`, {
        method: 'PUT',
        body: raw,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    case 'delete': {
      const id = args[0];
      if (!id) throw new Error('Usage: users delete <userID>');
      return fetchJson(client, `/users/${id}`, { method: 'DELETE' });
    }

    // ─── Roles ───

    case 'roles': {
      return fetchJson(client, '/users-permissions/roles');
    }

    case 'role': {
      const id = args[0];
      if (!id) throw new Error('Usage: users role <roleID>');
      return fetchJson(client, `/users-permissions/roles/${id}`);
    }

    // ─── Authentication ───

    case 'login': {
      const raw = args[0];
      if (!raw) {
        throw new Error(
          'Usage: users login <credentials>\n' +
          'Example: \'{"identifier":"user@example.com","password":"password123"}\'\n' +
          'identifier can be email or username'
        );
      }
      return fetchJson(client, '/auth/local', {
        method: 'POST',
        body: raw,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    case 'register': {
      const raw = args[0];
      if (!raw) {
        throw new Error(
          'Usage: users register <data>\n' +
          'Required: username, email, password\n' +
          'Example: \'{"username":"newuser","email":"new@example.com","password":"Str0ng!Pass"}\''
        );
      }
      return fetchJson(client, '/auth/local/register', {
        method: 'POST',
        body: raw,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    case 'forgot-password': {
      const raw = args[0];
      if (!raw) {
        throw new Error(
          'Usage: users forgot-password <data>\n' +
          'Example: \'{"email":"user@example.com"}\''
        );
      }
      return fetchJson(client, '/auth/forgot-password', {
        method: 'POST',
        body: raw,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    case 'reset-password': {
      const raw = args[0];
      if (!raw) {
        throw new Error(
          'Usage: users reset-password <data>\n' +
          'Example: \'{"code":"resetToken","password":"NewStr0ng!Pass","passwordConfirmation":"NewStr0ng!Pass"}\''
        );
      }
      return fetchJson(client, '/auth/reset-password', {
        method: 'POST',
        body: raw,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    // ─── Count ───

    case 'count': {
      return fetchJson(client, '/users/count');
    }

    default:
      throw new Error(
        `Unknown users action: "${action}". Use: find, findOne, me, create, update, delete, roles, role, count, login, register, forgot-password, reset-password`
      );
  }
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { createClient, fetchJson } from './client.js';
import { handleCollection } from './handlers/collection.js';
import { handleSingle } from './handlers/single.js';
import { handleFiles } from './handlers/files.js';
import { handleLocale } from './handlers/locale.js';
import { handleLocalize } from './handlers/localize.js';
import { handleContent } from './handlers/content.js';
import { handleSchema } from './handlers/schema.js';
import { handleLayout } from './handlers/layout.js';
import { handleUsers } from './handlers/users.js';

function printUsage(): void {
  const usage = `
Strapi CMS Skill — CLI Interface

Usage:
  npx tsx src/index.ts <domain> <action> [args...]

Domains:
  collection  Manage collection-type content (articles, categories, users, etc.)
  single      Manage single-type content (homepage, about, etc.)
  content     Content management (types, schemas, drafts, publishing)
  schema      Modify data structure (content types, components, fields) ⚠️  DESTRUCTIVE
  layout      Manage edit form layout (field order, sizes, metadata) ⚠️  LOCAL/DEV ONLY
  files       Manage media library files (including upload)
  users       Users & Permissions (CRUD, roles, auth)
  locale      Manage i18n locales (list, create, delete)
  localize    Work with localized content (translations)
  fetch       Raw HTTP request to Strapi API

Collection actions:
  find <resource> [queryParams]
  findOne <resource> <documentID> [queryParams]
  create <resource> <data> [queryParams]
  update <resource> <documentID> <data> [queryParams]
  delete <resource> <documentID> [queryParams]

Single type actions:
  find <resource> [queryParams]
  update <resource> <data> [queryParams]
  delete <resource> [queryParams]

Files actions:
  find [queryParams]
  findOne <fileID>
  upload <source> [fileInfo] [linkInfo]     Upload a file (local path or URL)
  update <fileID> <fileInfo>
  delete <fileID>

Users & Permissions actions:
  find [queryParams]                        List end users
  findOne <userID>                          Get user by ID
  me                                        Get current authenticated user
  create <data>                             Create a new end user
  update <userID> <data>                    Update end user
  delete <userID>                           Delete end user
  count                                     Count end users
  roles                                     List all end-user roles
  role <roleID>                             Get role details with permissions
  login <credentials>                       Authenticate (returns JWT)
  register <data>                           Register a new end user
  forgot-password <data>                    Request password reset email
  reset-password <data>                     Reset password with token

Content management actions:
  types                                  List all content types with fields, relations, constraints
  schema <apiID>                         Detailed schema: field types, required, enums, relations
  components                             List all reusable components
  component <uid>                        Detailed component schema (e.g. "shared.seo")
  relations                              Map of all relations between content types
  inspect <resource> [documentID]        Fetch real entry with populated relations (collections & singles)
  drafts <resource> [queryParams]        Get all draft entries
  published <resource> [queryParams]     Get all published entries
  publish <resource> <documentID>        Publish a draft
  unpublish <resource> <documentID>      Unpublish (revert to draft)
  create-draft <resource> <data>         Create as draft (default)
  create-published <resource> <data>     Create and immediately publish

Schema actions (⚠️  modifies database, triggers Strapi restart):
  create-type <payload>                  Create a new content type
  update-type <uid> <payload>            Update content type schema
  delete-type <uid>                      Delete content type and ALL its data
  create-component <payload>             Create a new component
  update-component <uid> <payload>       Update component schema
  delete-component <uid>                 Delete a component
  add-field <uid> <fieldName> <fieldDef> Add a field to a content type
  remove-field <uid> <fieldName>         Remove a field (and its data) from a content type

Layout actions (edit form configuration, ⚠️  local/dev only):
  get <uid>                                Get edit form layout for a content type
  get-component <uid>                      Get form layout for a component
  update <uid> <payload>                   Update full layout (edit rows, list columns, field metadata)
  update-component <uid> <payload>         Update component layout
  set-field <uid> <fieldName> <metadata>   Update display settings for a single field
  reorder <uid> <editLayout>               Reorder fields in the edit form (12-column grid)

Locale actions (i18n):
  list
  get <localeID|code>
  create <data>                          e.g. '{"name":"French","code":"fr","isDefault":false}'
  delete <localeID>

Localize actions (translations):
  get <collection|single> <resource> <locale> [documentID] [queryParams]
  get-all <collection|single> <resource> [documentID] [queryParams]
  create <collection|single> <resource> <locale> <data>
  update <collection|single> <resource> <locale> <documentID> <data>   (collection)
  update single <resource> <locale> <data>                              (single type)
  delete <collection|single> <resource> <locale> [documentID]
  status <collection|single> <resource> [documentID]

Fetch:
  fetch <METHOD> <path> [body]

All JSON arguments should be valid JSON strings.

Environment:
  STRAPI_API_TOKEN  Strapi API token (required)
  STRAPI_BASE_URL   Strapi API base URL (required)
`.trim();

  console.log(usage);
}

async function handleFetch(
  client: ReturnType<typeof createClient>,
  args: string[]
): Promise<unknown> {
  const method = (args[0] ?? 'GET').toUpperCase();
  const path = args[1];

  if (!path) {
    throw new Error('Path is required for fetch (e.g. /content-type-builder/content-types)');
  }

  const options: RequestInit = { method };

  if (args[2] && ['POST', 'PUT', 'PATCH'].includes(method)) {
    options.body = args[2];
    options.headers = { 'Content-Type': 'application/json' };
  }

  return fetchJson(client, path, options);
}

async function main(): Promise<void> {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === '--help' || args[0] === '-h') {
    printUsage();
    process.exit(0);
  }

  const domain = args[0];
  const action = args[1];
  const restArgs = args.slice(2);

  if (!action && domain !== 'fetch') {
    throw new Error(`Action is required. Run with --help for usage.`);
  }

  const client = createClient();
  let result: unknown;

  switch (domain) {
    case 'collection':
      result = await handleCollection(client, action, restArgs);
      break;

    case 'single':
      result = await handleSingle(client, action, restArgs);
      break;

    case 'files':
      result = await handleFiles(client, action, restArgs);
      break;

    case 'locale':
      result = await handleLocale(client, action, restArgs);
      break;

    case 'localize':
      result = await handleLocalize(client, action, restArgs);
      break;

    case 'content':
      result = await handleContent(client, action, restArgs);
      break;

    case 'schema':
      result = await handleSchema(client, action, restArgs);
      break;

    case 'layout':
      result = await handleLayout(client, action, restArgs);
      break;

    case 'users':
      result = await handleUsers(client, action, restArgs);
      break;

    case 'fetch':
      result = await handleFetch(client, args.slice(1));
      break;

    default:
      throw new Error(
        `Unknown domain: "${domain}". Use: collection, single, content, schema, layout, files, users, locale, localize, fetch`
      );
  }

  console.log(JSON.stringify(result, null, 2));
}

main().catch((error: Error) => {
  const msg = error.message ?? String(error);
  const baseURL = process.env.STRAPI_BASE_URL;

  if (/ECONNREFUSED|ENOTFOUND|ETIMEDOUT|fetch failed/i.test(msg)) {
    console.error(JSON.stringify({
      error: `Cannot connect to Strapi at ${baseURL ?? '(not set)'}. Verify that STRAPI_BASE_URL is correct and the Strapi server is running.`,
      details: msg,
    }));
  } else {
    console.error(JSON.stringify({ error: msg }));
  }

  process.exit(1);
});
```

### src/types.ts

```typescript
export interface StrapiLocale {
  id: number;
  name: string;
  code: string;
  isDefault: boolean;
  createdAt?: string;
  updatedAt?: string;
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "moduleResolution": "Node16",
    "lib": ["ES2022"],
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

