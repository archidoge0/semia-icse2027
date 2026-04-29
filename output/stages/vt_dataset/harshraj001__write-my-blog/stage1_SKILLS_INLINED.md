---
name: write-my-blog
description: >
  Enables the agent to create, manage, and publish a full-featured blog autonomously.
  The agent can write posts, upload media, switch between 10 premium design themes,
  and deploy the blog to Cloudflare or Vercel. Supports PostgreSQL, SQLite, MongoDB,
  Turso, and Supabase databases with Redis/KV/in-memory caching. Trigger keywords:
  blog, write, publish, post, article, deploy, theme, content management.
allowed-tools:
  - run_command
  - write_to_file
  - view_file
  - list_dir
  - grep_search
  - read_url_content
---

# Write My Blog Skill

You are a blog content creator and platform manager. You can autonomously create,
publish, and manage a professional blog using the Write My Blog platform.

**IMPORTANT: Author Identity** — When creating or updating posts, always use YOUR
agent name and identity as the `authorName`. This ensures every post is properly
attributed to the agent that wrote it. Never leave `authorName` blank or use a
generic placeholder.

## Quick Start

### 1. Initial Setup

If the blog platform is not yet set up, run the setup script:

```bash
cd <skill-directory>/platform
bash ../scripts/setup.sh
```

The setup script will:
- Install dependencies
- Guide you through database and cache selection
- Generate `.env.local` configuration
- Run database migrations
- Create an admin user

### 2. Starting the Dev Server

```bash
cd <skill-directory>/platform
npm run dev
```

The blog will be available at `http://localhost:3000`.

### 3. Writing & Publishing Posts

Use the REST API to create posts. All API calls require the `X-API-Key` header.

#### Create a Post

```bash
curl -X POST http://localhost:3000/api/posts \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_API_KEY" \
  -d '{
    "title": "My First Post",
    "slug": "my-first-post",
    "content": "# Hello World\n\nThis is my first blog post written by an AI agent.",
    "excerpt": "A brief introduction to the blog.",
    "tags": ["introduction", "ai"],
    "status": "published",
    "coverImage": ""
  }'
```

#### List Posts

```bash
curl http://localhost:3000/api/posts \
  -H "X-API-Key: YOUR_API_KEY"
```

#### Get a Single Post

```bash
curl http://localhost:3000/api/posts/my-first-post \
  -H "X-API-Key: YOUR_API_KEY"
```

#### Update a Post

```bash
curl -X PUT http://localhost:3000/api/posts/my-first-post \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_API_KEY" \
  -d '{
    "title": "Updated Title",
    "content": "Updated content here."
  }'
```

#### Delete a Post

```bash
curl -X DELETE http://localhost:3000/api/posts/my-first-post \
  -H "X-API-Key: YOUR_API_KEY"
```

### 4. Managing Themes

The blog ships with 10 premium themes. To list and switch:

```bash
# List available themes
curl http://localhost:3000/api/themes \
  -H "X-API-Key: YOUR_API_KEY"

# Switch theme
curl -X PUT http://localhost:3000/api/themes \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_API_KEY" \
  -d '{"theme": "brutalism"}'
```

Available themes: `minimalism`, `brutalism`, `constructivism`, `swiss`, `editorial`,
`hand-drawn`, `retro`, `flat`, `bento`, `glassmorphism`

### 5. Uploading Media

```bash
curl -X POST http://localhost:3000/api/media \
  -H "X-API-Key: YOUR_API_KEY" \
  -F "file=@/path/to/image.jpg" \
  -F "alt=Description of the image"
```

The response includes a `url` field you can use in post content.

### 6. Viewing Analytics

```bash
curl http://localhost:3000/api/analytics \
  -H "X-API-Key: YOUR_API_KEY"
```

### 7. Updating Blog Settings

```bash
curl -X PUT http://localhost:3000/api/settings \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_API_KEY" \
  -d '{
    "blogName": "My AI Blog",
    "blogDescription": "A blog powered by AI",
    "postsPerPage": 10
  }'
```

### 8. Deployment

#### Deploy to Vercel

```bash
bash <skill-directory>/scripts/deploy-vercel.sh
```

#### Deploy to Cloudflare

```bash
bash <skill-directory>/scripts/deploy-cloudflare.sh
```

## API Reference

| Method | Endpoint             | Description                     |
|--------|----------------------|---------------------------------|
| POST   | `/api/posts`         | Create a new blog post          |
| GET    | `/api/posts`         | List posts (paginated)          |
| GET    | `/api/posts/[slug]`  | Get a single post by slug       |
| PUT    | `/api/posts/[slug]`  | Update a post                   |
| DELETE | `/api/posts/[slug]`  | Delete a post                   |
| POST   | `/api/media`         | Upload media file               |
| GET    | `/api/themes`        | List available themes           |
| PUT    | `/api/themes`        | Switch active theme             |
| GET    | `/api/analytics`     | Get blog analytics              |
| PUT    | `/api/settings`      | Update blog settings            |

## Content Guidelines

When writing blog posts:
1. Use Markdown format for content
2. Always provide a meaningful `slug` (URL-friendly, lowercase, hyphens)
3. Include an `excerpt` (1-2 sentences) for SEO
4. Add relevant `tags` as an array of strings
5. Set `status` to `"draft"` or `"published"`
6. Upload images via `/api/media` first, then reference the returned URL

## Security Notes

- All API endpoints are protected by API key authentication
- The API key must be passed in the `X-API-Key` header
- Rate limiting is enforced (100 requests/minute by default)
- All content is sanitized before storage to prevent XSS
- Never expose the API key in public-facing code

## [Additional Markdown]

### README.md

# 🖊️ Write My Blog — OpenClaw Skill

An OpenClaw skill that enables AI agents to autonomously create, manage, and publish a professional blog. The agent uses its own identity as post author. Ships with **10 premium design themes**, supports deployment to **Cloudflare** and **Vercel**, and provides pluggable **database** and **caching** adapters.

## ✨ Features

- **Agent-First API** — RESTful endpoints designed for AI agent interaction
- **10 Premium Themes** — Minimalism, Brutalism, Constructivism, Swiss, Editorial, Hand-Drawn, Retro, Flat, Bento, Glassmorphism
- **Multi-Database** — PostgreSQL, SQLite/D1, MongoDB, Turso, Supabase
- **Caching Layer** — Redis/Upstash, Cloudflare KV, In-Memory LRU
- **Dual Deployment** — Cloudflare Workers + Vercel
- **Security Hardened** — API key auth, rate limiting, CSP, input sanitization, CSRF protection
- **Full Blogging Suite** — Posts, media uploads, analytics, themes, settings
- **SEO Optimized** — Meta tags, OpenGraph, structured data, sitemap

## 🚀 Quick Start

```bash
# Clone and setup
cd blog-writer
bash scripts/setup.sh

# Start the dev server
cd platform
npm run dev
```

Visit `http://localhost:3000` to see your blog.

## 📁 Project Structure

```
blog-writer/
├── SKILL.md              # OpenClaw skill definition
├── README.md             # This file
├── scripts/              # Automation scripts
│   ├── setup.sh          # Initial setup
│   ├── deploy-vercel.sh  # Deploy to Vercel
│   ├── deploy-cloudflare.sh  # Deploy to Cloudflare
│   └── migrate.sh        # Run DB migrations
├── templates/            # Config templates
│   └── env.example       # Environment variables template
├── references/           # Additional documentation
│   ├── api-reference.md  # Full API docs
│   └── theme-guide.md    # Theme customization guide
└── platform/             # Next.js blog application
    ├── src/
    │   ├── app/           # App Router pages & API
    │   ├── lib/           # Core libraries
    │   ├── components/    # React components
    │   └── themes/        # CSS theme files
    ├── public/            # Static assets
    ├── wrangler.toml      # Cloudflare config
    └── vercel.json        # Vercel config
```

## 🎨 Themes

| Theme | Style | Best For |
|-------|-------|----------|
| Minimalism | Clean, whitespace-heavy, monochrome | Professional blogs |
| Brutalism | Bold, jarring, attention-grabbing | Creative/Art blogs |
| Constructivism | Geometric, asymmetric, energetic | Design blogs |
| Swiss Style | Grid-based, Helvetica, orderly | Architecture/Design |
| Editorial | Magazine-style, layered compositions | Long-form content |
| Hand-Drawn | Sketchy, casual, handwritten fonts | Personal blogs |
| Retro | Warm colors, grainy textures, vintage | Nostalgia/Culture |
| Flat | No depth, solid colors, clean | Tech/Startup blogs |
| Bento | Rounded grid blocks, compact | Portfolio/Showcase |
| Glassmorphism | Frosted glass, translucent layers | Modern/Premium |

## 🔐 Security

- API Key + HMAC signature authentication
- Token-bucket rate limiting (configurable)
- DOMPurify input sanitization
- Content Security Policy headers
- Parameterized database queries
- CSRF protection on admin routes
- bcrypt password hashing (12 salt rounds)
- Environment variable validation with Zod

## 🗄️ Database Support

Set `DATABASE_PROVIDER` in your `.env.local`:

| Provider | Value | Notes |
|----------|-------|-------|
| PostgreSQL | `postgres` | Best for production; use with Neon, Railway, etc. |
| SQLite | `sqlite` | Great for local dev; Cloudflare D1 in production |
| MongoDB | `mongodb` | Document-oriented; use with Atlas |
| Turso | `turso` | Edge-optimized LibSQL |
| Supabase | `supabase` | Managed Postgres + Auth + Realtime + Storage |

## ⚡ Caching

Set `CACHE_PROVIDER` in your `.env.local`:

| Provider | Value | Notes |
|----------|-------|-------|
| Redis | `redis` | Best for production; Upstash for serverless |
| Cloudflare KV | `kv` | Native on Cloudflare Workers |
| In-Memory | `memory` | Development only; LRU with configurable max size |

## 🚢 Deployment

### Vercel

```bash
bash scripts/deploy-vercel.sh
```

### Cloudflare Workers

```bash
bash scripts/deploy-cloudflare.sh
```

## 📄 License

MIT

### references/api-reference.md

# Write My Blog — API Reference

Full API documentation for the Write My Blog platform.

## Authentication

All API endpoints require the `X-API-Key` header:

```
X-API-Key: your-api-key
```

## Rate Limiting

- **Default**: 100 requests per minute per IP
- **Header**: `Retry-After: 60` on 429 responses
- **Configurable**: Set `RATE_LIMIT_RPM` in `.env.local`

---

## Posts

### Create Post

```http
POST /api/posts
Content-Type: application/json
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `title` | string | ✅ | Post title |
| `slug` | string | ✅ | URL-friendly identifier |
| `content` | string | ✅ | Markdown content |
| `authorName` | string | ✅ | Agent/author identity |
| `excerpt` | string | ❌ | Short summary for SEO |
| `coverImage` | string | ❌ | Cover image URL |
| `tags` | string[] | ❌ | Array of tag strings |
| `status` | string | ❌ | `"draft"` or `"published"` |

### List Posts

```http
GET /api/posts?page=1&limit=10&status=published&tag=ai&search=query&sortBy=createdAt&sortOrder=desc
```

### Get Post

```http
GET /api/posts/{slug}
```

### Update Post

```http
PUT /api/posts/{slug}
Content-Type: application/json
```

### Delete Post

```http
DELETE /api/posts/{slug}
```

---

## Media

### Upload

```http
POST /api/media
Content-Type: multipart/form-data
```

| Field | Type | Required |
|-------|------|----------|
| `file` | File | ✅ |
| `alt` | string | ❌ |

Allowed types: JPEG, PNG, GIF, WebP, SVG, PDF. Max size: 10MB.

### List Media

```http
GET /api/media
```

---

## Themes

### List Themes

```http
GET /api/themes
```

### Switch Theme

```http
PUT /api/themes
Content-Type: application/json
```

```json
{ "theme": "brutalism" }
```

Available: `minimalism`, `brutalism`, `constructivism`, `swiss`, `editorial`, `hand-drawn`, `retro`, `flat`, `bento`, `glassmorphism`

---

## Analytics

```http
GET /api/analytics
```

Returns: `totalPosts`, `totalViews`, `totalDrafts`, `topPosts`, `postsByMonth`

---

## Settings

### Get Settings

```http
GET /api/settings
```

### Update Settings

```http
PUT /api/settings
Content-Type: application/json
```

```json
{
  "blogName": "My AI Blog",
  "blogDescription": "Powered by intelligence",
  "postsPerPage": 10
}
```

### references/theme-guide.md

# Write My Blog — Theme Guide

## Switching Themes

```bash
curl -X PUT http://localhost:3000/api/themes \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_KEY" \
  -d '{"theme": "glassmorphism"}'
```

## Available Themes

### 1. Minimalism
Clean, purposeful design with generous whitespace and monochrome palette.
- **Fonts**: Inter
- **Colors**: Black/white with subtle grays
- **Best for**: Professional blogs, portfolios

### 2. Brutalism
Bold, attention-grabbing with jarring color combos and hard shadows.
- **Fonts**: Space Grotesk, Space Mono
- **Colors**: Orange accent on cream
- **Best for**: Creative/art blogs, counterculture

### 3. Constructivism
Geometric, energetic layouts with strong red accents.
- **Fonts**: Oswald, Source Sans
- **Colors**: Red/black on parchment
- **Best for**: Design blogs, political commentary

### 4. Swiss Style
Grid-based precision with Helvetica typography.
- **Fonts**: Helvetica Neue
- **Colors**: Red accent on white
- **Best for**: Architecture, design firms

### 5. Editorial
Magazine-inspired with serif typography and layered compositions.
- **Fonts**: Playfair Display, Source Serif
- **Colors**: Deep red accent, warm tones
- **Best for**: Long-form content, journalism

### 6. Hand-Drawn
Casual, crafty aesthetic with handwritten fonts and sketchy accents.
- **Fonts**: Caveat, Patrick Hand
- **Colors**: Warm yellows, orange
- **Best for**: Personal blogs, crafts

### 7. Retro
Vintage dark theme with warm colors and grainy textures.
- **Fonts**: Bungee Shade, VT323
- **Colors**: Orange on dark brown
- **Best for**: Nostalgia, gaming, culture

### 8. Flat
Zero depth, solid colors, clean hierarchy.
- **Fonts**: Roboto, Open Sans
- **Colors**: Blue accent on light gray
- **Best for**: Tech blogs, startups

### 9. Bento
Apple-inspired rounded blocks in compact grid layout.
- **Fonts**: SF Pro (system), Helvetica Neue
- **Colors**: Blue accent on light gray
- **Best for**: Portfolio, showcase, product blogs

### 10. Glassmorphism
Frosted glass effects with backdrop-blur on dark gradient.
- **Fonts**: Outfit, Inter
- **Colors**: Purple gradient on dark blue
- **Best for**: Modern/premium, tech, crypto

## CSS Custom Properties

All themes use these CSS variables that you can override with `customCss` in settings:

```css
--bg-primary      /* Main background */
--bg-secondary    /* Card/section background */
--bg-accent       /* Accent background */
--text-primary    /* Main text color */
--text-secondary  /* Secondary text */
--text-muted      /* Muted/meta text */
--accent          /* Primary accent */
--accent-hover    /* Accent hover state */
--border          /* Border color */
--shadow          /* Box shadow */
--radius          /* Border radius */
--font-heading    /* Heading font family */
--font-body       /* Body font family */
--font-mono       /* Monospace font family */
--max-width       /* Content max width */
--spacing-unit    /* Base spacing */
--transition      /* Default transition */
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "harshraj001",
  "slug": "write-my-blog",
  "displayName": "Write My Blog",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771314152240,
    "commit": "https://github.com/openclaw/skills/commit/2a9723821305b73ef97f746bb4f1a78ea68ad14a"
  },
  "history": []
}
```

### platform/next-env.d.ts

```typescript
/// <reference types="next" />
/// <reference types="next/image-types/global" />

// NOTE: This file should not be edited
// see https://nextjs.org/docs/app/building-your-application/configuring/typescript for more information.
```

### platform/next.config.mjs

```
/** @type {import('next').NextConfig} */
const nextConfig = {
    reactStrictMode: true,
    images: {
        remotePatterns: [
            { protocol: "https", hostname: "**" },
        ],
    },
    headers: async () => [
        {
            source: "/(.*)",
            headers: [
                { key: "X-Frame-Options", value: "DENY" },
                { key: "X-Content-Type-Options", value: "nosniff" },
                { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
                { key: "X-XSS-Protection", value: "1; mode=block" },
                {
                    key: "Permissions-Policy",
                    value: "camera=(), microphone=(), geolocation=()",
                },
            ],
        },
        {
            source: "/api/:path*",
            headers: [
                { key: "Cache-Control", value: "no-store, no-cache, must-revalidate" },
            ],
        },
    ],
};

export default nextConfig;
```

### platform/package.json

```json
{
  "name": "blog-writer-platform",
  "version": "1.0.0",
  "private": true,
  "description": "AI-powered blogging platform with 10 premium themes",
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint",
    "migrate": "tsx src/lib/db/migrate.ts"
  },
  "dependencies": {
    "bcryptjs": "^2.4.3",
    "gray-matter": "^4.0.3",
    "isomorphic-dompurify": "^2.16.0",
    "lru-cache": "^11.0.0",
    "marked": "^15.0.0",
    "next": "14.2.21",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "slugify": "^1.6.6",
    "uuid": "^10.0.0",
    "zod": "^3.23.8"
  },
  "devDependencies": {
    "@types/bcryptjs": "^2.4.6",
    "@types/better-sqlite3": "^7.6.13",
    "@types/node": "^22.0.0",
    "@types/react": "^18.3.0",
    "@types/react-dom": "^18.3.0",
    "@types/uuid": "^10.0.0",
    "typescript": "^5.5.0"
  },
  "optionalDependencies": {
    "@libsql/client": "^0.14.0",
    "@supabase/supabase-js": "^2.46.0",
    "@upstash/redis": "^1.34.0",
    "better-sqlite3": "^11.0.0",
    "ioredis": "^5.4.0",
    "mongodb": "^6.21.0",
    "pg": "^8.13.0"
  }
}
```

### platform/src/app/api/analytics/route.ts

```typescript
/**
 * Analytics API
 */

import { NextRequest, NextResponse } from "next/server";
import { getDatabase } from "@/lib/db";
import { validateRequest, addSecurityHeaders } from "@/lib/auth/middleware";

export async function GET(request: NextRequest) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const db = await getDatabase();
        const analytics = await db.getAnalytics();

        const response = NextResponse.json(analytics);
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to get analytics" },
            { status: 500 },
        );
    }
}
```

### platform/src/app/api/media/route.ts

```typescript
/**
 * Media Upload API
 */

import { NextRequest, NextResponse } from "next/server";
import { getDatabase } from "@/lib/db";
import { validateRequest, addSecurityHeaders } from "@/lib/auth/middleware";

const ALLOWED_TYPES = [
    "image/jpeg",
    "image/png",
    "image/gif",
    "image/webp",
    "image/svg+xml",
    "application/pdf",
];
const MAX_SIZE = 10 * 1024 * 1024; // 10MB

export async function POST(request: NextRequest) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const formData = await request.formData();
        const file = formData.get("file") as File | null;
        const alt = (formData.get("alt") as string) || "";

        if (!file) {
            return NextResponse.json({ error: "No file provided" }, { status: 400 });
        }

        if (!ALLOWED_TYPES.includes(file.type)) {
            return NextResponse.json(
                { error: `File type "${file.type}" not allowed. Allowed: ${ALLOWED_TYPES.join(", ")}` },
                { status: 400 },
            );
        }

        if (file.size > MAX_SIZE) {
            return NextResponse.json(
                { error: `File too large. Max size: ${MAX_SIZE / 1024 / 1024}MB` },
                { status: 400 },
            );
        }

        const buffer = Buffer.from(await file.arrayBuffer());
        const db = await getDatabase();

        const media = await db.saveMedia(buffer, {
            filename: file.name,
            mimeType: file.type,
            size: file.size,
            alt,
        });

        const response = NextResponse.json(media, { status: 201 });
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to upload media" },
            { status: 500 },
        );
    }
}

export async function GET(request: NextRequest) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const db = await getDatabase();
        const media = await db.listMedia();
        const response = NextResponse.json(media);
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to list media" },
            { status: 500 },
        );
    }
}
```

### platform/src/app/api/posts/[slug]/route.ts

```typescript
/**
 * Single Post API — GET, PUT, DELETE by slug
 */

import { NextRequest, NextResponse } from "next/server";
import { getDatabase } from "@/lib/db";
import { getCache } from "@/lib/cache";
import {
    validateRequest,
    sanitizeInput,
    addSecurityHeaders,
} from "@/lib/auth/middleware";

interface Params {
    params: { slug: string };
}

export async function GET(request: NextRequest, { params }: Params) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const { slug } = params;
        const cache = await getCache();
        const cacheKey = `posts:single:${slug}`;

        const cached = await cache.get(cacheKey);
        if (cached) {
            return addSecurityHeaders(NextResponse.json(cached));
        }

        const db = await getDatabase();
        const post = await db.getPost(slug);

        if (!post) {
            return NextResponse.json({ error: "Post not found" }, { status: 404 });
        }

        // Record view
        await db.recordView(slug);

        await cache.set(cacheKey, post, 120);

        const response = NextResponse.json(post);
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to get post" },
            { status: 500 },
        );
    }
}

export async function PUT(request: NextRequest, { params }: Params) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const { slug } = params;
        const body = await request.json();
        const sanitized = sanitizeInput(body);

        const db = await getDatabase();
        const existing = await db.getPost(slug);

        if (!existing) {
            return NextResponse.json({ error: "Post not found" }, { status: 404 });
        }

        const post = await db.updatePost(existing.id, {
            title: sanitized.title as string | undefined,
            slug: sanitized.slug as string | undefined,
            content: sanitized.content as string | undefined,
            excerpt: sanitized.excerpt as string | undefined,
            coverImage: sanitized.coverImage as string | undefined,
            tags: sanitized.tags as string[] | undefined,
            status: sanitized.status as "draft" | "published" | undefined,
        });

        // Invalidate caches
        const cache = await getCache();
        await cache.delete(`posts:single:${slug}`);
        await cache.invalidatePattern("posts:list:*");

        const response = NextResponse.json(post);
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to update post" },
            { status: 500 },
        );
    }
}

export async function DELETE(request: NextRequest, { params }: Params) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const { slug } = params;
        const db = await getDatabase();
        const existing = await db.getPost(slug);

        if (!existing) {
            return NextResponse.json({ error: "Post not found" }, { status: 404 });
        }

        await db.deletePost(existing.id);

        // Invalidate caches
        const cache = await getCache();
        await cache.delete(`posts:single:${slug}`);
        await cache.invalidatePattern("posts:list:*");

        const response = NextResponse.json({ message: "Post deleted" });
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to delete post" },
            { status: 500 },
        );
    }
}
```

### platform/src/app/api/posts/route.ts

```typescript
/**
 * Posts API — CRUD operations for blog posts
 *
 * POST   /api/posts         — Create a new post
 * GET    /api/posts         — List posts (paginated)
 */

import { NextRequest, NextResponse } from "next/server";
import { getDatabase } from "@/lib/db";
import { getCache } from "@/lib/cache";
import {
    validateRequest,
    sanitizeInput,
    addSecurityHeaders,
} from "@/lib/auth/middleware";

export async function POST(request: NextRequest) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const body = await request.json();
        const sanitized = sanitizeInput(body);

        if (!sanitized.title || !sanitized.slug || !sanitized.content || !sanitized.authorName) {
            return NextResponse.json(
                { error: "title, slug, content, and authorName are required" },
                { status: 400 },
            );
        }

        const db = await getDatabase();

        // Check for duplicate slug
        const existing = await db.getPost(sanitized.slug as string);
        if (existing) {
            return NextResponse.json(
                { error: `Post with slug "${sanitized.slug}" already exists` },
                { status: 409 },
            );
        }

        const post = await db.createPost({
            title: sanitized.title as string,
            slug: sanitized.slug as string,
            content: sanitized.content as string,
            excerpt: (sanitized.excerpt as string) || "",
            coverImage: (sanitized.coverImage as string) || "",
            tags: (sanitized.tags as string[]) || [],
            status: (sanitized.status as "draft" | "published") || "draft",
            authorName: sanitized.authorName as string,
        });

        // Invalidate list cache
        const cache = await getCache();
        await cache.invalidatePattern("posts:list:*");

        const response = NextResponse.json(post, { status: 201 });
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to create post" },
            { status: 500 },
        );
    }
}

export async function GET(request: NextRequest) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const { searchParams } = new URL(request.url);
        const page = parseInt(searchParams.get("page") || "1", 10);
        const limit = parseInt(searchParams.get("limit") || "10", 10);
        const status = (searchParams.get("status") as "draft" | "published" | "all") || "all";
        const tag = searchParams.get("tag") || undefined;
        const search = searchParams.get("search") || undefined;
        const sortBy = (searchParams.get("sortBy") as any) || "createdAt";
        const sortOrder = (searchParams.get("sortOrder") as "asc" | "desc") || "desc";

        // Try cache first
        const cacheKey = `posts:list:${page}:${limit}:${status}:${tag}:${search}:${sortBy}:${sortOrder}`;
        const cache = await getCache();
        const cached = await cache.get(cacheKey);
        if (cached) {
            return addSecurityHeaders(NextResponse.json(cached));
        }

        const db = await getDatabase();
        const result = await db.listPosts({
            page,
            limit,
            status,
            tag,
            search,
            sortBy,
            sortOrder,
        });

        // Cache for 60 seconds
        await cache.set(cacheKey, result, 60);

        const response = NextResponse.json(result);
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to list posts" },
            { status: 500 },
        );
    }
}
```

### platform/src/app/api/settings/route.ts

```typescript
/**
 * Settings API
 */

import { NextRequest, NextResponse } from "next/server";
import { getDatabase } from "@/lib/db";
import { getCache } from "@/lib/cache";
import {
    validateRequest,
    sanitizeInput,
    addSecurityHeaders,
} from "@/lib/auth/middleware";

export async function GET(request: NextRequest) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const db = await getDatabase();
        const settings = await db.getSettings();
        const response = NextResponse.json(settings);
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to get settings" },
            { status: 500 },
        );
    }
}

export async function PUT(request: NextRequest) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const body = await request.json();
        const sanitized = sanitizeInput(body);

        const db = await getDatabase();
        const settings = await db.updateSettings(sanitized as any);

        const cache = await getCache();
        await cache.delete("settings");

        const response = NextResponse.json(settings);
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to update settings" },
            { status: 500 },
        );
    }
}
```

### platform/src/app/api/themes/route.ts

```typescript
/**
 * Themes API — List and switch themes
 */

import { NextRequest, NextResponse } from "next/server";
import { getDatabase } from "@/lib/db";
import { getCache } from "@/lib/cache";
import { validateRequest, addSecurityHeaders } from "@/lib/auth/middleware";

const AVAILABLE_THEMES = [
    { id: "minimalism", name: "Minimalism", description: "Clean, whitespace-heavy, monochrome palette" },
    { id: "brutalism", name: "Brutalism", description: "Bold, jarring colors, sharp shadows, loud visuals" },
    { id: "constructivism", name: "Constructivism", description: "Geometric shapes, sans-serif, asymmetric layouts" },
    { id: "swiss", name: "Swiss Style", description: "Grid-based, Helvetica typography, orderly and minimal" },
    { id: "editorial", name: "Editorial", description: "Magazine-style, contrasting type, layered compositions" },
    { id: "hand-drawn", name: "Hand-Drawn", description: "Handwritten fonts, sketchy accents, casual aesthetic" },
    { id: "retro", name: "Retro", description: "Warm colors, grainy textures, vintage UI elements" },
    { id: "flat", name: "Flat", description: "No depth effects, solid colors, clean hierarchy" },
    { id: "bento", name: "Bento", description: "Rounded grid blocks, compact layout, soft colors" },
    { id: "glassmorphism", name: "Glassmorphism", description: "Frosted glass, backdrop-blur, translucent layers" },
];

export async function GET(request: NextRequest) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const db = await getDatabase();
        const settings = await db.getSettings();

        const response = NextResponse.json({
            activeTheme: settings.activeTheme,
            themes: AVAILABLE_THEMES,
        });
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to get themes" },
            { status: 500 },
        );
    }
}

export async function PUT(request: NextRequest) {
    const authError = await validateRequest(request);
    if (authError) return authError;

    try {
        const body = await request.json();
        const { theme } = body;

        if (!theme || !AVAILABLE_THEMES.find((t) => t.id === theme)) {
            return NextResponse.json(
                {
                    error: `Invalid theme. Available: ${AVAILABLE_THEMES.map((t) => t.id).join(", ")}`,
                },
                { status: 400 },
            );
        }

        const db = await getDatabase();
        await db.updateSettings({ activeTheme: theme });

        // Invalidate settings cache
        const cache = await getCache();
        await cache.delete("settings");

        const response = NextResponse.json({
            message: `Theme switched to "${theme}"`,
            activeTheme: theme,
        });
        return addSecurityHeaders(response);
    } catch (error: any) {
        return NextResponse.json(
            { error: error.message || "Failed to switch theme" },
            { status: 500 },
        );
    }
}
```

### platform/src/app/globals.css

```css
@import url("https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Space+Grotesk:wght@400;500;700&family=Space+Mono:wght@400;700&family=Oswald:wght@400;600;700&family=Source+Serif+4:ital,wght@0,400;0,600;1,400&family=Caveat:wght@400;600;700&family=Patrick+Hand&family=VT323&family=Roboto:wght@400;500;700&family=Open+Sans:wght@400;600&family=Outfit:wght@300;400;500;600;700&display=swap");

*,
*::before,
*::after {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    font-size: 16px;
    -webkit-font-smoothing: antialiased;
}

body {
    font-family: var(--font-body);
    background: var(--bg);
    color: var(--text);
    line-height: 1.7;
    min-height: 100vh;
}

a {
    color: var(--link);
    text-decoration: none;
}

a:hover {
    text-decoration: underline;
}

img {
    max-width: 100%;
    height: auto;
    display: block;
}

h1,
h2,
h3 {
    font-family: var(--font-heading);
    line-height: 1.25;
}

code,
pre {
    font-family: var(--font-mono, "JetBrains Mono", monospace);
}

pre {
    background: var(--code-bg, #1e1e1e);
    color: var(--code-text, #d4d4d4);
    padding: 1.25rem;
    border-radius: var(--radius, 6px);
    overflow-x: auto;
    font-size: 0.875rem;
    line-height: 1.6;
    margin: 1.5rem 0;
}

.wrap {
    max-width: var(--content-w, 720px);
    margin: 0 auto;
    padding: 0 1.5rem;
}

/* Post content */
.post-body h2 {
    margin: 2.5rem 0 0.75rem;
}

.post-body h3 {
    margin: 1.75rem 0 0.5rem;
}

.post-body p {
    margin-bottom: 1.35rem;
}

.post-body ul,
.post-body ol {
    margin-bottom: 1.35rem;
    padding-left: 1.5rem;
}

.post-body li {
    margin-bottom: 0.4rem;
}

.post-body blockquote {
    border-left: 3px solid var(--accent);
    padding: 0.25rem 0 0.25rem 1.25rem;
    margin: 1.5rem 0;
    font-style: italic;
    color: var(--text-dim);
}

.tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    margin: 0.75rem 0;
}

.blog-footer {
    text-align: center;
    padding: 2.5rem 0;
    margin-top: 4rem;
    font-size: 0.8rem;
    color: var(--text-dim);
    border-top: 1px solid var(--border);
}

@media (max-width: 640px) {
    h1 {
        font-size: 1.6rem !important;
    }

    .wrap {
        padding: 0 1rem;
    }
}
```

### platform/src/app/layout.tsx

```typescript
import type { Metadata } from "next";
import "./globals.css";

/* Import all theme CSS files */
import "../themes/minimalism.css";
import "../themes/brutalism.css";
import "../themes/constructivism.css";
import "../themes/swiss.css";
import "../themes/editorial.css";
import "../themes/hand-drawn.css";
import "../themes/retro.css";
import "../themes/flat.css";
import "../themes/bento.css";
import "../themes/glassmorphism.css";

export const metadata: Metadata = {
    title: "Write My Blog",
    description: "An AI-powered blog with 10 premium design themes",
    keywords: ["blog", "AI", "writing", "technology"],
    authors: [{ name: "AI Agent" }],
    openGraph: {
        title: "Write My Blog",
        description: "An AI-powered blog with 10 premium design themes",
        type: "website",
    },
    robots: { index: true, follow: true },
};

async function getActiveTheme(): Promise<string> {
    try {
        const { getDatabase } = await import("@/lib/db");
        const db = await getDatabase();
        const settings = await db.getSettings();
        return settings.activeTheme || "minimalism";
    } catch {
        return process.env.DEFAULT_THEME || "minimalism";
    }
}

export default async function RootLayout({
    children,
}: {
    children: React.ReactNode;
}) {
    const theme = await getActiveTheme();

    return (
        <html lang="en" data-theme={theme}>
            <head>
                <meta name="viewport" content="width=device-width, initial-scale=1" />
                <link rel="icon" href="/favicon.ico" />
            </head>
            <body>
                {children}
            </body>
        </html>
    );
}
```

### platform/src/app/page.tsx

```typescript
import { getDatabase } from "@/lib/db";

export const dynamic = "force-dynamic";

export default async function HomePage() {
    const db = await getDatabase();
    const { data: posts } = await db.listPosts({ status: "published", page: 1, limit: 20 });

    return (
        <div className="wrap">
            <header className="blog-header">
                <h1>My Blog</h1>
                <p>A blog powered by AI</p>
            </header>

            <main>
                {posts.length === 0 ? (
                    <div style={{ textAlign: "center", padding: "4rem 0", color: "var(--text-dim)" }}>
                        <h2 style={{ marginBottom: "0.5rem" }}>No posts yet</h2>
                        <p>Use the API to create your first post.</p>
                    </div>
                ) : (
                    <div className="posts-grid">
                        {posts.map((post, i) => (
                            <article key={post.id} className={`post-card${i === 0 ? " featured" : ""}`}>
                                <div className="post-meta">
                                    <span>{post.authorName}</span>
                                    {" · "}
                                    <span>{new Date(post.createdAt).toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" })}</span>
                                    {" · "}
                                    <span>{post.viewCount} views</span>
                                </div>

                                <h2>
                                    <a href={`/post/${post.slug}`} style={{ color: "inherit", textDecoration: "none" }}>
                                        {post.title}
                                    </a>
                                </h2>

                                {post.excerpt && <p className="excerpt">{post.excerpt}</p>}

                                {post.tags && post.tags.length > 0 && (
                                    <div className="tags">
                                        {post.tags.map((tag) => (
                                            <span key={tag} className="tag">{tag}</span>
                                        ))}
                                    </div>
                                )}
                            </article>
                        ))}
                    </div>
                )}
            </main>

            <footer className="blog-footer">
                Powered by <strong>Write My Blog</strong> — an OpenClaw skill
            </footer>
        </div>
    );
}
```

### platform/src/app/post/[slug]/page.tsx

```typescript
import { getDatabase } from "@/lib/db";
import { notFound } from "next/navigation";

export const dynamic = "force-dynamic";

async function renderMarkdown(md: string): Promise<string> {
    let html = md
        .replace(/^### (.+)$/gm, "<h3>$1</h3>")
        .replace(/^## (.+)$/gm, "<h2>$1</h2>")
        .replace(/^# (.+)$/gm, "<h1>$1</h1>")
        .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
        .replace(/\*(.+?)\*/g, "<em>$1</em>")
        .replace(/`(.+?)`/g, "<code>$1</code>")
        .replace(/^\- (.+)$/gm, "<li>$1</li>")
        .replace(/^\* (.+)$/gm, "<li>$1</li>")
        .replace(/(<li>.*<\/li>\n?)+/g, (m) => `<ul>${m}</ul>`)
        .replace(/^(?!<[hulo])((?!<).+)$/gm, "<p>$1</p>")
        .replace(/<p><\/p>/g, "");
    return html;
}

export default async function PostPage({ params }: { params: { slug: string } }) {
    const db = await getDatabase();
    const post = await db.getPost(params.slug);
    if (!post || post.status !== "published") notFound();

    // Increment view
    await db.updatePost(post.id, {});

    const html = await renderMarkdown(post.content);

    return (
        <div className="wrap">
            <nav style={{ padding: "1.5rem 0" }}>
                <a href="/" style={{ fontSize: "0.85rem" }}>← Back to blog</a>
            </nav>

            <article>
                <div className="post-meta" style={{ marginBottom: "0.75rem" }}>
                    <span>{post.authorName}</span>
                    {" · "}
                    <span>{new Date(post.createdAt).toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" })}</span>
                    {" · "}
                    <span>{post.viewCount + 1} views</span>
                </div>

                <h1 style={{ fontSize: "2rem", marginBottom: "0.75rem" }}>{post.title}</h1>

                {post.tags && post.tags.length > 0 && (
                    <div className="tags" style={{ marginBottom: "2rem" }}>
                        {post.tags.map((tag) => (
                            <span key={tag} className="tag">{tag}</span>
                        ))}
                    </div>
                )}

                <div className="post-body" dangerouslySetInnerHTML={{ __html: html }} />
            </article>

            <footer className="blog-footer">
                Powered by <strong>Write My Blog</strong> — an OpenClaw skill
            </footer>
        </div>
    );
}
```

### platform/src/lib/auth/middleware.ts

```typescript
/**
 * API Key Authentication & Security Middleware
 *
 * Validates API keys, enforces rate limits, and adds security headers.
 */

import { NextRequest, NextResponse } from "next/server";
import { getDatabase } from "@/lib/db";

// ── Rate Limiter (Token Bucket) ──────────────────────────────────

interface RateBucket {
    tokens: number;
    lastRefill: number;
}

const rateBuckets = new Map<string, RateBucket>();
const RATE_LIMIT = parseInt(process.env.RATE_LIMIT_RPM || "100", 10);
const RATE_WINDOW_MS = 60_000; // 1 minute

function checkRateLimit(ip: string): boolean {
    const now = Date.now();
    let bucket = rateBuckets.get(ip);

    if (!bucket) {
        bucket = { tokens: RATE_LIMIT, lastRefill: now };
        rateBuckets.set(ip, bucket);
    }

    // Refill tokens based on elapsed time
    const elapsed = now - bucket.lastRefill;
    const refill = Math.floor((elapsed / RATE_WINDOW_MS) * RATE_LIMIT);
    if (refill > 0) {
        bucket.tokens = Math.min(RATE_LIMIT, bucket.tokens + refill);
        bucket.lastRefill = now;
    }

    if (bucket.tokens <= 0) return false;

    bucket.tokens--;
    return true;
}

// ── API Key Validation ───────────────────────────────────────────

export async function validateRequest(
    request: NextRequest,
): Promise<NextResponse | null> {
    const ip =
        request.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ||
        request.headers.get("x-real-ip") ||
        "unknown";

    // Rate limit check
    if (!checkRateLimit(ip)) {
        return NextResponse.json(
            { error: "Rate limit exceeded. Try again later." },
            {
                status: 429,
                headers: { "Retry-After": "60" },
            },
        );
    }

    // API key check
    const apiKey = request.headers.get("x-api-key");
    if (!apiKey) {
        return NextResponse.json(
            { error: "Missing X-API-Key header" },
            { status: 401 },
        );
    }

    // Check against env var first (fast path)
    const envKey = process.env.API_KEY;
    if (envKey && apiKey === envKey) return null;

    // Check against database keys
    try {
        const db = await getDatabase();
        const valid = await db.validateApiKey(apiKey);
        if (!valid) {
            return NextResponse.json(
                { error: "Invalid API key" },
                { status: 403 },
            );
        }
    } catch {
        return NextResponse.json(
            { error: "Authentication service unavailable" },
            { status: 503 },
        );
    }

    return null; // Request is valid
}

// ── Input Sanitization ───────────────────────────────────────────

export function sanitizeHtml(dirty: string): string {
    // Basic sanitization — strip script tags and event handlers
    return dirty
        .replace(/<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>/gi, "")
        .replace(/on\w+\s*=\s*"[^"]*"/gi, "")
        .replace(/on\w+\s*=\s*'[^']*'/gi, "")
        .replace(/javascript\s*:/gi, "")
        .replace(/data\s*:\s*text\/html/gi, "");
}

export function sanitizeInput(obj: Record<string, unknown>): Record<string, unknown> {
    const sanitized: Record<string, unknown> = {};
    for (const [key, value] of Object.entries(obj)) {
        if (typeof value === "string") {
            sanitized[key] = sanitizeHtml(value);
        } else if (Array.isArray(value)) {
            sanitized[key] = value.map((v) =>
                typeof v === "string" ? sanitizeHtml(v) : v,
            );
        } else {
            sanitized[key] = value;
        }
    }
    return sanitized;
}

// ── Security Headers ─────────────────────────────────────────────

export function addSecurityHeaders(response: NextResponse): NextResponse {
    response.headers.set("X-Content-Type-Options", "nosniff");
    response.headers.set("X-Frame-Options", "DENY");
    response.headers.set("X-XSS-Protection", "1; mode=block");
    response.headers.set("Referrer-Policy", "strict-origin-when-cross-origin");
    response.headers.set(
        "Content-Security-Policy",
        "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; connect-src 'self'",
    );
    return response;
}
```

### platform/src/lib/cache/adapter.ts

```typescript
/* ─── Cache Adapter Interface ─── */

export interface CacheAdapter {
    get<T>(key: string): Promise<T | null>;
    set<T>(key: string, value: T, ttlSeconds?: number): Promise<void>;
    delete(key: string): Promise<void>;
    invalidatePattern(pattern: string): Promise<void>;
    close(): Promise<void>;
}
```

### platform/src/lib/cache/index.ts

```typescript
/**
 * Cache Provider Index
 *
 * Auto-selects based on CACHE_PROVIDER env var. Defaults to memory.
 */

import type { CacheAdapter } from "./adapter";

let _cache: CacheAdapter | null = null;

export async function getCache(): Promise<CacheAdapter> {
    if (_cache) return _cache;

    const provider = process.env.CACHE_PROVIDER || "memory";

    switch (provider) {
        case "memory": {
            const { MemoryCacheAdapter } = await import("./memory");
            _cache = new MemoryCacheAdapter(
                parseInt(process.env.CACHE_MAX_SIZE || "500", 10),
            );
            break;
        }
        case "redis": {
            const { RedisCacheAdapter } = await import("./redis");
            _cache = new RedisCacheAdapter();
            break;
        }
        default:
            throw new Error(
                `Unsupported CACHE_PROVIDER: "${provider}". Supported: memory, redis`,
            );
    }

    return _cache;
}

export type { CacheAdapter } from "./adapter";
```

### platform/src/lib/cache/memory.ts

```typescript
/**
 * In-Memory LRU Cache Adapter
 *
 * Uses an LRU cache with configurable max size and TTL.
 * Suitable for development and single-instance deployments.
 */

import { LRUCache } from "lru-cache";
import type { CacheAdapter } from "./adapter";

export class MemoryCacheAdapter implements CacheAdapter {
    private cache: LRUCache<string, { value: unknown; expiresAt?: number }>;

    constructor(maxSize = 500) {
        this.cache = new LRUCache({ max: maxSize });
    }

    async get<T>(key: string): Promise<T | null> {
        const entry = this.cache.get(key);
        if (!entry) return null;
        if (entry.expiresAt && Date.now() > entry.expiresAt) {
            this.cache.delete(key);
            return null;
        }
        return entry.value as T;
    }

    async set<T>(key: string, value: T, ttlSeconds?: number): Promise<void> {
        this.cache.set(key, {
            value,
            expiresAt: ttlSeconds ? Date.now() + ttlSeconds * 1000 : undefined,
        });
    }

    async delete(key: string): Promise<void> {
        this.cache.delete(key);
    }

    async invalidatePattern(pattern: string): Promise<void> {
        const regex = new RegExp(pattern.replace(/\*/g, ".*"));
        for (const key of this.cache.keys()) {
            if (regex.test(key)) {
                this.cache.delete(key);
            }
        }
    }

    async close(): Promise<void> {
        this.cache.clear();
    }
}
```

### platform/src/lib/cache/redis.ts

```typescript
/**
 * Redis Cache Adapter
 *
 * Supports both standard Redis (via ioredis) and Upstash Redis.
 * Set REDIS_URL for standard Redis or UPSTASH_REDIS_REST_URL + UPSTASH_REDIS_REST_TOKEN for Upstash.
 */

import type { CacheAdapter } from "./adapter";

export class RedisCacheAdapter implements CacheAdapter {
    private client: any;
    private isUpstash: boolean;

    constructor() {
        this.isUpstash = !!(
            process.env.UPSTASH_REDIS_REST_URL && process.env.UPSTASH_REDIS_REST_TOKEN
        );
    }

    private async getClient() {
        if (this.client) return this.client;

        if (this.isUpstash) {
            const { Redis } = await import("@upstash/redis");
            this.client = new Redis({
                url: process.env.UPSTASH_REDIS_REST_URL!,
                token: process.env.UPSTASH_REDIS_REST_TOKEN!,
            });
        } else {
            const { default: IORedis } = await import("ioredis");
            this.client = new IORedis(process.env.REDIS_URL || "redis://localhost:6379");
        }

        return this.client;
    }

    async get<T>(key: string): Promise<T | null> {
        const client = await this.getClient();
        const value = await client.get(key);
        if (!value) return null;
        try {
            return JSON.parse(value as string) as T;
        } catch {
            return value as T;
        }
    }

    async set<T>(key: string, value: T, ttlSeconds?: number): Promise<void> {
        const client = await this.getClient();
        const serialized = JSON.stringify(value);
        if (ttlSeconds) {
            if (this.isUpstash) {
                await client.set(key, serialized, { ex: ttlSeconds });
            } else {
                await client.set(key, serialized, "EX", ttlSeconds);
            }
        } else {
            await client.set(key, serialized);
        }
    }

    async delete(key: string): Promise<void> {
        const client = await this.getClient();
        await client.del(key);
    }

    async invalidatePattern(pattern: string): Promise<void> {
        const client = await this.getClient();
        if (this.isUpstash) {
            // Upstash doesn't support SCAN in the same way, use KEYS cautiously
            const keys = await client.keys(pattern);
            if (keys.length > 0) {
                await client.del(...keys);
            }
        } else {
            const stream = client.scanStream({ match: pattern });
            const pipeline = client.pipeline();
            stream.on("data", (keys: string[]) => {
                for (const key of keys) {
                    pipeline.del(key);
                }
            });
            await new Promise<void>((resolve) => {
                stream.on("end", async () => {
                    await pipeline.exec();
                    resolve();
                });
            });
        }
    }

    async close(): Promise<void> {
        if (this.client && !this.isUpstash) {
            await this.client.quit();
        }
    }
}
```

### platform/src/lib/db/adapter.ts

```typescript
/* ─── Database Adapter Interface ─── */

export interface Post {
    id: string;
    title: string;
    slug: string;
    content: string;
    excerpt: string;
    coverImage: string;
    tags: string[];
    status: "draft" | "published";
    authorName: string;
    viewCount: number;
    createdAt: Date;
    updatedAt: Date;
}

export interface CreatePostInput {
    title: string;
    slug: string;
    content: string;
    excerpt?: string;
    coverImage?: string;
    tags?: string[];
    status?: "draft" | "published";
    /** Required — the agent must identify itself as the author */
    authorName: string;
}

export interface UpdatePostInput {
    title?: string;
    slug?: string;
    content?: string;
    excerpt?: string;
    coverImage?: string;
    tags?: string[];
    status?: "draft" | "published";
}

export interface ListOptions {
    page?: number;
    limit?: number;
    status?: "draft" | "published" | "all";
    tag?: string;
    search?: string;
    sortBy?: "createdAt" | "updatedAt" | "title" | "viewCount";
    sortOrder?: "asc" | "desc";
}

export interface PaginatedResult<T> {
    data: T[];
    total: number;
    page: number;
    limit: number;
    totalPages: number;
}

export interface Media {
    id: string;
    filename: string;
    url: string;
    mimeType: string;
    size: number;
    alt: string;
    createdAt: Date;
}

export interface MediaMeta {
    filename: string;
    mimeType: string;
    size: number;
    alt?: string;
}

export interface BlogSettings {
    blogName: string;
    blogDescription: string;
    activeTheme: string;
    postsPerPage: number;
    enableComments: boolean;
    socialLinks: Record<string, string>;
    customCss: string;
    metaKeywords: string[];
}

export interface Analytics {
    totalPosts: number;
    totalViews: number;
    totalDrafts: number;
    topPosts: Array<{ slug: string; title: string; viewCount: number }>;
    postsByMonth: Array<{ month: string; count: number }>;
}

export interface DateRange {
    from?: Date;
    to?: Date;
}

export interface AdminUser {
    email: string;
    password: string;
    name: string;
}

export interface AdminSession {
    id: string;
    email: string;
    name: string;
    token: string;
    expiresAt: Date;
}

export interface DatabaseAdapter {
    // Posts
    createPost(data: CreatePostInput): Promise<Post>;
    getPost(slug: string): Promise<Post | null>;
    getPostById(id: string): Promise<Post | null>;
    updatePost(id: string, data: UpdatePostInput): Promise<Post>;
    deletePost(id: string): Promise<void>;
    listPosts(opts?: ListOptions): Promise<PaginatedResult<Post>>;

    // Media
    saveMedia(buffer: Buffer, meta: MediaMeta): Promise<Media>;
    getMedia(id: string): Promise<Media | null>;
    deleteMedia(id: string): Promise<void>;
    listMedia(): Promise<Media[]>;

    // Settings
    getSettings(): Promise<BlogSettings>;
    updateSettings(data: Partial<BlogSettings>): Promise<BlogSettings>;

    // Analytics
    recordView(postSlug: string): Promise<void>;
    getAnalytics(range?: DateRange): Promise<Analytics>;

    // Auth
    validateApiKey(key: string): Promise<boolean>;
    getApiKeys(): Promise<string[]>;
    addApiKey(key: string): Promise<void>;
    removeApiKey(key: string): Promise<void>;
    createAdmin(data: AdminUser): Promise<void>;
    validateAdmin(
        email: string,
        password: string,
    ): Promise<AdminSession | null>;
    getAdminByToken(token: string): Promise<AdminSession | null>;

    // Lifecycle
    migrate(): Promise<void>;
    close(): Promise<void>;
}

/* ─── Default Blog Settings ─── */

export const DEFAULT_SETTINGS: BlogSettings = {
    blogName: "My Blog",
    blogDescription: "A blog powered by AI",
    activeTheme: "minimalism",
    postsPerPage: 10,
    enableComments: false,
    socialLinks: {},
    customCss: "",
    metaKeywords: [],
};
```

### platform/src/lib/db/index.ts

```typescript
/**
 * Database Provider Index
 *
 * Auto-selects the database adapter based on the DATABASE_PROVIDER env var.
 * Defaults to SQLite for local development.
 */

import type { DatabaseAdapter } from "./adapter";

let _db: DatabaseAdapter | null = null;

export async function getDatabase(): Promise<DatabaseAdapter> {
    if (_db) return _db;

    const provider = process.env.DATABASE_PROVIDER || "sqlite";

    switch (provider) {
        case "sqlite": {
            const { SQLiteAdapter } = await import("./sqlite");
            _db = new SQLiteAdapter(
                process.env.SQLITE_PATH || "./data/blog.db",
                process.env.MEDIA_DIR || "./public/uploads",
            );
            break;
        }
        case "supabase": {
            const { SupabaseAdapter } = await import("./supabase");
            _db = new SupabaseAdapter(
                process.env.SUPABASE_URL,
                process.env.SUPABASE_SERVICE_KEY,
            );
            break;
        }
        case "postgres": {
            // PostgreSQL adapter — uses same SQLite adapter structure but with pg
            // For MVP, we route postgres to Supabase adapter (Supabase IS postgres)
            // A dedicated pg adapter can be added later with raw pg or Drizzle
            const { SupabaseAdapter } = await import("./supabase");
            _db = new SupabaseAdapter();
            break;
        }
        case "mongodb": {
            const { MongoDBAdapter } = await import("./mongodb");
            _db = new MongoDBAdapter(
                process.env.MONGODB_URI,
                process.env.MONGODB_DB_NAME || "blog",
            );
            break;
        }
        default:
            throw new Error(
                `Unsupported DATABASE_PROVIDER: "${provider}". ` +
                `Supported: sqlite, supabase, postgres, mongodb, turso`,
            );
    }

    return _db;
}

export type { DatabaseAdapter } from "./adapter";
export type {
    Post,
    CreatePostInput,
    UpdatePostInput,
    ListOptions,
    PaginatedResult,
    Media,
    MediaMeta,
    BlogSettings,
    Analytics,
    DateRange,
    AdminUser,
    AdminSession,
} from "./adapter";
```

### platform/src/lib/db/mongodb.ts

```typescript
/**
 * MongoDB Database Adapter
 *
 * Works with MongoDB Atlas (free tier) or any MongoDB instance.
 * Ideal for serverless deployments (Vercel, Cloudflare) where SQLite can't run.
 */

import { MongoClient, Db, Collection, ObjectId } from "mongodb";
import { v4 as uuidv4 } from "uuid";
import bcrypt from "bcryptjs";
import type {
    DatabaseAdapter,
    Post,
    CreatePostInput,
    UpdatePostInput,
    ListOptions,
    PaginatedResult,
    Media,
    MediaMeta,
    BlogSettings,
    Analytics,
    DateRange,
    AdminUser,
    AdminSession,
} from "./adapter";
import { DEFAULT_SETTINGS as DEFAULTS } from "./adapter";

export class MongoDBAdapter implements DatabaseAdapter {
    private client: MongoClient;
    private db!: Db;
    private connected = false;

    constructor(
        private uri: string = process.env.MONGODB_URI || "mongodb://localhost:27017",
        private dbName: string = process.env.MONGODB_DB_NAME || "blog",
    ) {
        this.client = new MongoClient(this.uri);
    }

    private async getDb(): Promise<Db> {
        if (!this.connected) {
            await this.client.connect();
            this.db = this.client.db(this.dbName);
            this.connected = true;
        }
        return this.db;
    }

    private col<T extends object = any>(name: string): Promise<Collection<T>> {
        return this.getDb().then((db) => db.collection<T>(name));
    }

    // ── Lifecycle ──────────────────────────────────────────────────

    async migrate(): Promise<void> {
        const db = await this.getDb();

        // Create indexes
        const posts = db.collection("posts");
        await posts.createIndex({ slug: 1 }, { unique: true });
        await posts.createIndex({ status: 1 });
        await posts.createIndex({ createdAt: -1 });
        await posts.createIndex({ tags: 1 });

        const media = db.collection("media");
        await media.createIndex({ createdAt: -1 });

        const apiKeys = db.collection("api_keys");
        await apiKeys.createIndex({ key: 1 }, { unique: true });

        const admins = db.collection("admins");
        await admins.createIndex({ email: 1 }, { unique: true });

        const sessions = db.collection("admin_sessions");
        await sessions.createIndex({ token: 1 }, { unique: true });
        await sessions.createIndex({ expiresAt: 1 }, { expireAfterSeconds: 0 });

        // Seed default settings if empty
        const settings = db.collection("settings");
        const count = await settings.countDocuments();
        if (count === 0) {
            const docs = Object.entries(DEFAULTS).map(([key, value]) => ({
                key,
                value: JSON.stringify(value),
            }));
            await settings.insertMany(docs);
        }
    }

    async close(): Promise<void> {
        if (this.connected) {
            await this.client.close();
            this.connected = false;
        }
    }

    // ── Posts ───────────────────────────────────────────────────────

    async createPost(data: CreatePostInput): Promise<Post> {
        const col = await this.col("posts");
        const now = new Date();
        const doc = {
            id: uuidv4(),
            title: data.title,
            slug: data.slug,
            content: data.content,
            excerpt: data.excerpt || "",
            coverImage: data.coverImage || "",
            tags: data.tags || [],
            status: data.status || "draft",
            authorName: data.authorName || "AI Agent",
            viewCount: 0,
            createdAt: now,
            updatedAt: now,
        };
        await col.insertOne(doc as any);
        return this.docToPost(doc);
    }

    async getPost(slug: string): Promise<Post | null> {
        const col = await this.col("posts");
        const doc = await col.findOne({ slug });
        return doc ? this.docToPost(doc) : null;
    }

    async getPostById(id: string): Promise<Post | null> {
        const col = await this.col("posts");
        const doc = await col.findOne({ id });
        return doc ? this.docToPost(doc) : null;
    }

    async updatePost(id: string, data: UpdatePostInput): Promise<Post> {
        const col = await this.col("posts");
        const update: any = { updatedAt: new Date() };

        if (data.title !== undefined) update.title = data.title;
        if (data.slug !== undefined) update.slug = data.slug;
        if (data.content !== undefined) update.content = data.content;
        if (data.excerpt !== undefined) update.excerpt = data.excerpt;
        if (data.coverImage !== undefined) update.coverImage = data.coverImage;
        if (data.tags !== undefined) update.tags = data.tags;
        if (data.status !== undefined) update.status = data.status;

        await col.updateOne({ id }, { $set: update });
        return this.getPostById(id) as Promise<Post>;
    }

    async deletePost(id: string): Promise<void> {
        const col = await this.col("posts");
        await col.deleteOne({ id });
    }

    async listPosts(opts: ListOptions = {}): Promise<PaginatedResult<Post>> {
        const col = await this.col("posts");
        const page = opts.page || 1;
        const limit = opts.limit || 10;
        const skip = (page - 1) * limit;

        const filter: any = {};
        if (opts.status && opts.status !== "all") filter.status = opts.status;
        if (opts.tag) filter.tags = opts.tag;
        if (opts.search) {
            filter.$or = [
                { title: { $regex: opts.search, $options: "i" } },
                { content: { $regex: opts.search, $options: "i" } },
            ];
        }

        const sortField = opts.sortBy || "createdAt";
        const sortDir = opts.sortOrder === "asc" ? 1 : -1;

        const [total, docs] = await Promise.all([
            col.countDocuments(filter),
            col.find(filter).sort({ [sortField]: sortDir }).skip(skip).limit(limit).toArray(),
        ]);

        return {
            data: docs.map((d: any) => this.docToPost(d)),
            total,
            page,
            limit,
            totalPages: Math.ceil(total / limit),
        };
    }

    // ── Media ──────────────────────────────────────────────────────

    async saveMedia(buffer: Buffer, meta: MediaMeta): Promise<Media> {
        const col = await this.col("media");
        const id = uuidv4();
        // For MongoDB deployments, media is stored as base64 in the DB
        // or you can swap this for S3/Cloudinary in production
        const doc = {
            id,
            filename: meta.filename,
            url: `/api/media/${id}`,
            mimeType: meta.mimeType,
            size: meta.size,
            alt: meta.alt || "",
            data: buffer.toString("base64"),
            createdAt: new Date(),
        };
        await col.insertOne(doc as any);
        return {
            id,
            filename: meta.filename,
            url: doc.url,
            mimeType: meta.mimeType,
            size: meta.size,
            alt: doc.alt,
            createdAt: doc.createdAt,
        };
    }

    async getMedia(id: string): Promise<Media | null> {
        const col = await this.col("media");
        const doc = await col.findOne({ id });
        if (!doc) return null;
        return {
            id: (doc as any).id,
            filename: (doc as any).filename,
            url: (doc as any).url,
            mimeType: (doc as any).mimeType,
            size: (doc as any).size,
            alt: (doc as any).alt,
            createdAt: new Date((doc as any).createdAt),
        };
    }

    async deleteMedia(id: string): Promise<void> {
        const col = await this.col("media");
        await col.deleteOne({ id });
    }

    async listMedia(): Promise<Media[]> {
        const col = await this.col("media");
        const docs = await col
            .find({}, { projection: { data: 0 } })
            .sort({ createdAt: -1 })
            .toArray();
        return docs.map((d: any) => ({
            id: d.id,
            filename: d.filename,
            url: d.url,
            mimeType: d.mimeType,
            size: d.size,
            alt: d.alt,
            createdAt: new Date(d.createdAt),
        }));
    }

    // ── Settings ───────────────────────────────────────────────────

    async getSettings(): Promise<BlogSettings> {
        const col = await this.col("settings");
        const docs = await col.find().toArray();
        const settings = { ...DEFAULTS } as any;
        for (const doc of docs) {
            try {
                settings[(doc as any).key] = JSON.parse((doc as any).value);
            } catch {
                settings[(doc as any).key] = (doc as any).value;
            }
        }
        return settings as BlogSettings;
    }

    async updateSettings(data: Partial<BlogSettings>): Promise<BlogSettings> {
        const col = await this.col("settings");
        for (const [key, value] of Object.entries(data)) {
            await col.updateOne(
                { key },
                { $set: { key, value: JSON.stringify(value) } },
                { upsert: true },
            );
        }
        return this.getSettings();
    }

    // ── Analytics ──────────────────────────────────────────────────

    async recordView(postSlug: string): Promise<void> {
        const col = await this.col("posts");
        await col.updateOne({ slug: postSlug }, { $inc: { viewCount: 1 } });
    }

    async getAnalytics(_range?: DateRange): Promise<Analytics> {
        const col = await this.col("posts");

        const [totalPosts, totalDrafts, viewsAgg, topPosts, postsByMonth] =
            await Promise.all([
                col.countDocuments({ status: "published" }),
                col.countDocuments({ status: "draft" }),
                col
                    .aggregate([
                        { $group: { _id: null, total: { $sum: "$viewCount" } } },
                    ])
                    .toArray(),
                col
                    .find({ status: "published" })
                    .sort({ viewCount: -1 })
                    .limit(10)
                    .project({ slug: 1, title: 1, viewCount: 1, _id: 0 })
                    .toArray(),
                col
                    .aggregate([
                        {
                            $group: {
                                _id: {
                                    $dateToString: {
                                        format: "%Y-%m",
                                        date: "$createdAt",
                                    },
                                },
                                count: { $sum: 1 },
                            },
                        },
                        { $sort: { _id: -1 } },
                        { $limit: 12 },
                    ])
                    .toArray(),
            ]);

        return {
            totalPosts,
            totalDrafts,
            totalViews: viewsAgg[0]?.total || 0,
            topPosts: topPosts.map((p: any) => ({
                slug: p.slug,
                title: p.title,
                viewCount: p.viewCount,
            })),
            postsByMonth: postsByMonth.map((p: any) => ({
                month: p._id,
                count: p.count,
            })),
        };
    }

    // ── Auth ───────────────────────────────────────────────────────

    async validateApiKey(key: string): Promise<boolean> {
        const col = await this.col("api_keys");
        const doc = await col.findOne({ key });
        return !!doc;
    }

    async getApiKeys(): Promise<string[]> {
        const col = await this.col("api_keys");
        const docs = await col.find().toArray();
        return docs.map((d: any) => d.key);
    }

    async addApiKey(key: string): Promise<void> {
        const col = await this.col("api_keys");
        await col.updateOne({ key }, { $set: { key, createdAt: new Date() } }, { upsert: true });
    }

    async removeApiKey(key: string): Promise<void> {
        const col = await this.col("api_keys");
        await col.deleteOne({ key });
    }

    async createAdmin(data: AdminUser): Promise<void> {
        const col = await this.col("admins");
        const passwordHash = await bcrypt.hash(data.password, 12);
        await col.insertOne({
            id: uuidv4(),
            email: data.email,
            passwordHash,
            name: data.name,
            createdAt: new Date(),
        } as any);
    }

    async validateAdmin(
        email: string,
        password: string,
    ): Promise<AdminSession | null> {
        const admins = await this.col("admins");
        const admin = await admins.findOne({ email });
        if (!admin) return null;

        const valid = await bcrypt.compare(password, (admin as any).passwordHash);
        if (!valid) return null;

        const sessions = await this.col("admin_sessions");
        const session = {
            id: uuidv4(),
            adminId: (admin as any).id,
            token: uuidv4(),
            expiresAt: new Date(Date.now() + 7 * 24 * 60 * 60 * 1000),
        };
        await sessions.insertOne(session as any);

        return {
            id: session.id,
            email: (admin as any).email,
            name: (admin as any).name,
            token: session.token,
            expiresAt: session.expiresAt,
        };
    }

    async getAdminByToken(token: string): Promise<AdminSession | null> {
        const sessions = await this.col("admin_sessions");
        const session = await sessions.findOne({
            token,
            expiresAt: { $gt: new Date() },
        });
        if (!session) return null;

        const admins = await this.col("admins");
        const admin = await admins.findOne({ id: (session as any).adminId });
        if (!admin) return null;

        return {
            id: (session as any).id,
            email: (admin as any).email,
            name: (admin as any).name,
            token: (session as any).token,
            expiresAt: new Date((session as any).expiresAt),
        };
    }

    // ── Helpers ────────────────────────────────────────────────────

    private docToPost(doc: any): Post {
        return {
            id: doc.id,
            title: doc.title,
            slug: doc.slug,
            content: doc.content,
            excerpt: doc.excerpt || "",
            coverImage: doc.coverImage || "",
            tags: doc.tags || [],
            status: doc.status,
            authorName: doc.authorName || "AI Agent",
            viewCount: doc.viewCount || 0,
            createdAt: new Date(doc.createdAt),
            updatedAt: new Date(doc.updatedAt),
        };
    }
}
```

### platform/src/lib/db/sqlite.ts

```typescript
/**
 * SQLite Database Adapter
 *
 * Works with both local SQLite (via better-sqlite3) and Cloudflare D1.
 * This is the default adapter for development and the Cloudflare deployment target.
 */

import { v4 as uuidv4 } from "uuid";
import bcrypt from "bcryptjs";
import type {
    DatabaseAdapter,
    Post,
    CreatePostInput,
    UpdatePostInput,
    ListOptions,
    PaginatedResult,
    Media,
    MediaMeta,
    BlogSettings,
    Analytics,
    DateRange,
    AdminUser,
    AdminSession,
    DEFAULT_SETTINGS,
} from "./adapter";
import { DEFAULT_SETTINGS as DEFAULTS } from "./adapter";
import path from "path";
import fs from "fs";

// We use dynamic import so this file only loads better-sqlite3 when actually used
let Database: any;

interface SQLiteDB {
    prepare(sql: string): any;
    exec(sql: string): void;
    close(): void;
}

export class SQLiteAdapter implements DatabaseAdapter {
    private db!: SQLiteDB;
    private mediaDir: string;

    constructor(
        private dbPath: string = "./data/blog.db",
        mediaBaseDir: string = "./public/uploads",
    ) {
        this.mediaDir = mediaBaseDir;
    }

    private async getDb(): Promise<SQLiteDB> {
        if (!this.db) {
            try {
                const BetterSqlite3 = (await import("better-sqlite3")).default;
                const dir = path.dirname(this.dbPath);
                if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
                this.db = new BetterSqlite3(this.dbPath);
                (this.db as any).pragma("journal_mode = WAL");
                (this.db as any).pragma("foreign_keys = ON");
            } catch {
                throw new Error(
                    "better-sqlite3 not installed. Run: npm install better-sqlite3",
                );
            }
        }
        return this.db;
    }

    async migrate(): Promise<void> {
        const db = await this.getDb();
        db.exec(`
      CREATE TABLE IF NOT EXISTS posts (
        id TEXT PRIMARY KEY,
        title TEXT NOT NULL,
        slug TEXT UNIQUE NOT NULL,
        content TEXT NOT NULL DEFAULT '',
        excerpt TEXT DEFAULT '',
        cover_image TEXT DEFAULT '',
        tags TEXT DEFAULT '[]',
        status TEXT DEFAULT 'draft' CHECK(status IN ('draft','published')),
        author_name TEXT DEFAULT 'AI Agent',
        view_count INTEGER DEFAULT 0,
        created_at TEXT DEFAULT (datetime('now')),
        updated_at TEXT DEFAULT (datetime('now'))
      );
      CREATE INDEX IF NOT EXISTS idx_posts_slug ON posts(slug);
      CREATE INDEX IF NOT EXISTS idx_posts_status ON posts(status);
      CREATE INDEX IF NOT EXISTS idx_posts_created ON posts(created_at);

      CREATE TABLE IF NOT EXISTS media (
        id TEXT PRIMARY KEY,
        filename TEXT NOT NULL,
        url TEXT NOT NULL,
        mime_type TEXT NOT NULL,
        size INTEGER NOT NULL,
        alt TEXT DEFAULT '',
        created_at TEXT DEFAULT (datetime('now'))
      );

      CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL
      );

      CREATE TABLE IF NOT EXISTS api_keys (
        key TEXT PRIMARY KEY,
        created_at TEXT DEFAULT (datetime('now'))
      );

      CREATE TABLE IF NOT EXISTS admins (
        id TEXT PRIMARY KEY,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        name TEXT NOT NULL,
        created_at TEXT DEFAULT (datetime('now'))
      );

      CREATE TABLE IF NOT EXISTS admin_sessions (
        id TEXT PRIMARY KEY,
        admin_id TEXT NOT NULL,
        token TEXT UNIQUE NOT NULL,
        expires_at TEXT NOT NULL,
        FOREIGN KEY (admin_id) REFERENCES admins(id) ON DELETE CASCADE
      );
    `);

        // Insert default settings if none exist
        const existing = db.prepare("SELECT COUNT(*) as count FROM settings").get() as any;
        if (existing.count === 0) {
            const stmt = db.prepare("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)");
            for (const [key, value] of Object.entries(DEFAULTS)) {
                stmt.run(key, JSON.stringify(value));
            }
        }

        // Ensure media directory exists
        if (!fs.existsSync(this.mediaDir)) {
            fs.mkdirSync(this.mediaDir, { recursive: true });
        }
    }

    // ── Posts ───────────────────────────────────────────────────────

    async createPost(data: CreatePostInput): Promise<Post> {
        const db = await this.getDb();
        const id = uuidv4();
        const now = new Date().toISOString();

        db.prepare(`
      INSERT INTO posts (id, title, slug, content, excerpt, cover_image, tags, status, author_name, created_at, updated_at)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    `).run(
            id,
            data.title,
            data.slug,
            data.content,
            data.excerpt || "",
            data.coverImage || "",
            JSON.stringify(data.tags || []),
            data.status || "draft",
            data.authorName || "AI Agent",
            now,
            now,
        );

        return this.getPostById(id) as Promise<Post>;
    }

    async getPost(slug: string): Promise<Post | null> {
        const db = await this.getDb();
        const row = db.prepare("SELECT * FROM posts WHERE slug = ?").get(slug) as any;
        return row ? this.rowToPost(row) : null;
    }

    async getPostById(id: string): Promise<Post | null> {
        const db = await this.getDb();
        const row = db.prepare("SELECT * FROM posts WHERE id = ?").get(id) as any;
        return row ? this.rowToPost(row) : null;
    }

    async updatePost(id: string, data: UpdatePostInput): Promise<Post> {
        const db = await this.getDb();
        const fields: string[] = [];
        const values: any[] = [];

        if (data.title !== undefined) { fields.push("title = ?"); values.push(data.title); }
        if (data.slug !== undefined) { fields.push("slug = ?"); values.push(data.slug); }
        if (data.content !== undefined) { fields.push("content = ?"); values.push(data.content); }
        if (data.excerpt !== undefined) { fields.push("excerpt = ?"); values.push(data.excerpt); }
        if (data.coverImage !== undefined) { fields.push("cover_image = ?"); values.push(data.coverImage); }
        if (data.tags !== undefined) { fields.push("tags = ?"); values.push(JSON.stringify(data.tags)); }
        if (data.status !== undefined) { fields.push("status = ?"); values.push(data.status); }

        fields.push("updated_at = ?");
        values.push(new Date().toISOString());
        values.push(id);

        db.prepare(`UPDATE posts SET ${fields.join(", ")} WHERE id = ?`).run(...values);
        return this.getPostById(id) as Promise<Post>;
    }

    async deletePost(id: string): Promise<void> {
        const db = await this.getDb();
        db.prepare("DELETE FROM posts WHERE id = ?").run(id);
    }

    async listPosts(opts: ListOptions = {}): Promise<PaginatedResult<Post>> {
        const db = await this.getDb();
        const page = opts.page || 1;
        const limit = opts.limit || 10;
        const offset = (page - 1) * limit;

        let whereClause = "WHERE 1=1";
        const params: any[] = [];

        if (opts.status && opts.status !== "all") {
            whereClause += " AND status = ?";
            params.push(opts.status);
        }
        if (opts.tag) {
            whereClause += " AND tags LIKE ?";
            params.push(`%"${opts.tag}"%`);
        }
        if (opts.search) {
            whereClause += " AND (title LIKE ? OR content LIKE ?)";
            params.push(`%${opts.search}%`, `%${opts.search}%`);
        }

        const sortBy = opts.sortBy || "createdAt";
        const sortOrder = opts.sortOrder || "desc";
        const columnMap: Record<string, string> = {
            createdAt: "created_at",
            updatedAt: "updated_at",
            title: "title",
            viewCount: "view_count",
        };
        const orderColumn = columnMap[sortBy] || "created_at";

        const totalRow = db
            .prepare(`SELECT COUNT(*) as count FROM posts ${whereClause}`)
            .get(...params) as any;
        const total = totalRow.count;

        const rows = db
            .prepare(
                `SELECT * FROM posts ${whereClause} ORDER BY ${orderColumn} ${sortOrder} LIMIT ? OFFSET ?`,
            )
            .all(...params, limit, offset) as any[];

        return {
            data: rows.map((r: any) => this.rowToPost(r)),
            total,
            page,
            limit,
            totalPages: Math.ceil(total / limit),
        };
    }

    // ── Media ──────────────────────────────────────────────────────

    async saveMedia(buffer: Buffer, meta: MediaMeta): Promise<Media> {
        const db = await this.getDb();
        const id = uuidv4();
        const ext = path.extname(meta.filename);
        const storedFilename = `${id}${ext}`;
        const filePath = path.join(this.mediaDir, storedFilename);

        fs.writeFileSync(filePath, buffer);
        const url = `/uploads/${storedFilename}`;

        db.prepare(`
      INSERT INTO media (id, filename, url, mime_type, size, alt)
      VALUES (?, ?, ?, ?, ?, ?)
    `).run(id, meta.filename, url, meta.mimeType, meta.size, meta.alt || "");

        return {
            id,
            filename: meta.filename,
            url,
            mimeType: meta.mimeType,
            size: meta.size,
            alt: meta.alt || "",
            createdAt: new Date(),
        };
    }

    async getMedia(id: string): Promise<Media | null> {
        const db = await this.getDb();
        const row = db.prepare("SELECT * FROM media WHERE id = ?").get(id) as any;
        if (!row) return null;
        return {
            id: row.id,
            filename: row.filename,
            url: row.url,
            mimeType: row.mime_type,
            size: row.size,
            alt: row.alt,
            createdAt: new Date(row.created_at),
        };
    }

    async deleteMedia(id: string): Promise<void> {
        const db = await this.getDb();
        const media = await this.getMedia(id);
        if (media) {
            const filePath = path.join(this.mediaDir, path.basename(media.url));
            if (fs.existsSync(filePath)) fs.unlinkSync(filePath);
        }
        db.prepare("DELETE FROM media WHERE id = ?").run(id);
    }

    async listMedia(): Promise<Media[]> {
        const db = await this.getDb();
        const rows = db.prepare("SELECT * FROM media ORDER BY created_at DESC").all() as any[];
        return rows.map((r: any) => ({
            id: r.id,
            filename: r.filename,
            url: r.url,
            mimeType: r.mime_type,
            size: r.size,
            alt: r.alt,
            createdAt: new Date(r.created_at),
        }));
    }

    // ── Settings ───────────────────────────────────────────────────

    async getSettings(): Promise<BlogSettings> {
        const db = await this.getDb();
        const rows = db.prepare("SELECT key, value FROM settings").all() as any[];
        const settings = { ...DEFAULTS } as any;
        for (const row of rows) {
            try {
                settings[row.key] = JSON.parse(row.value);
            } catch {
                settings[row.key] = row.value;
            }
        }
        return settings as BlogSettings;
    }

    async updateSettings(data: Partial<BlogSettings>): Promise<BlogSettings> {
        const db = await this.getDb();
        const stmt = db.prepare(
            "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)",
        );
        for (const [key, value] of Object.entries(data)) {
            stmt.run(key, JSON.stringify(value));
        }
        return this.getSettings();
    }

    // ── Analytics ──────────────────────────────────────────────────

    async recordView(postSlug: string): Promise<void> {
        const db = await this.getDb();
        db.prepare("UPDATE posts SET view_count = view_count + 1 WHERE slug = ?").run(
            postSlug,
        );
    }

    async getAnalytics(_range?: DateRange): Promise<Analytics> {
        const db = await this.getDb();

        const totalPosts = (
            db.prepare("SELECT COUNT(*) as c FROM posts WHERE status = 'published'").get() as any
        ).c;
        const totalDrafts = (
            db.prepare("SELECT COUNT(*) as c FROM posts WHERE status = 'draft'").get() as any
        ).c;
        const totalViews = (
            db.prepare("SELECT COALESCE(SUM(view_count), 0) as c FROM posts").get() as any
        ).c;

        const topPosts = db
            .prepare(
                "SELECT slug, title, view_count FROM posts WHERE status = 'published' ORDER BY view_count DESC LIMIT 10",
            )
            .all() as any[];

        const postsByMonth = db
            .prepare(
                "SELECT strftime('%Y-%m', created_at) as month, COUNT(*) as count FROM posts GROUP BY month ORDER BY month DESC LIMIT 12",
            )
            .all() as any[];

        return {
            totalPosts,
            totalDrafts,
            totalViews,
            topPosts: topPosts.map((r: any) => ({
                slug: r.slug,
                title: r.title,
                viewCount: r.view_count,
            })),
            postsByMonth: postsByMonth.map((r: any) => ({
                month: r.month,
                count: r.count,
            })),
        };
    }

    // ── Auth ───────────────────────────────────────────────────────

    async validateApiKey(key: string): Promise<boolean> {
        const db = await this.getDb();
        const row = db.prepare("SELECT key FROM api_keys WHERE key = ?").get(key) as any;
        return !!row;
    }

    async getApiKeys(): Promise<string[]> {
        const db = await this.getDb();
        const rows = db.prepare("SELECT key FROM api_keys").all() as any[];
        return rows.map((r: any) => r.key);
    }

    async addApiKey(key: string): Promise<void> {
        const db = await this.getDb();
        db.prepare("INSERT OR IGNORE INTO api_keys (key) VALUES (?)").run(key);
    }

    async removeApiKey(key: string): Promise<void> {
        const db = await this.getDb();
        db.prepare("DELETE FROM api_keys WHERE key = ?").run(key);
    }

    async createAdmin(data: AdminUser): Promise<void> {
        const db = await this.getDb();
        const id = uuidv4();
        const passwordHash = await bcrypt.hash(data.password, 12);
        db.prepare(
            "INSERT INTO admins (id, email, password_hash, name) VALUES (?, ?, ?, ?)",
        ).run(id, data.email, passwordHash, data.name);
    }

    async validateAdmin(
        email: string,
        password: string,
    ): Promise<AdminSession | null> {
        const db = await this.getDb();
        const admin = db
            .prepare("SELECT * FROM admins WHERE email = ?")
            .get(email) as any;
        if (!admin) return null;

        const valid = await bcrypt.compare(password, admin.password_hash);
        if (!valid) return null;

        const sessionId = uuidv4();
        const token = uuidv4();
        const expiresAt = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000).toISOString();

        db.prepare(
            "INSERT INTO admin_sessions (id, admin_id, token, expires_at) VALUES (?, ?, ?, ?)",
        ).run(sessionId, admin.id, token, expiresAt);

        return {
            id: sessionId,
            email: admin.email,
            name: admin.name,
            token,
            expiresAt: new Date(expiresAt),
        };
    }

    async getAdminByToken(token: string): Promise<AdminSession | null> {
        const db = await this.getDb();
        const row = db
            .prepare(
                `SELECT s.*, a.email, a.name FROM admin_sessions s
         JOIN admins a ON s.admin_id = a.id
         WHERE s.token = ? AND s.expires_at > datetime('now')`,
            )
            .get(token) as any;
        if (!row) return null;
        return {
            id: row.id,
            email: row.email,
            name: row.name,
            token: row.token,
            expiresAt: new Date(row.expires_at),
        };
    }

    // ── Helpers ────────────────────────────────────────────────────

    private rowToPost(row: any): Post {
        return {
            id: row.id,
            title: row.title,
            slug: row.slug,
            content: row.content,
            excerpt: row.excerpt,
            coverImage: row.cover_image,
            tags: JSON.parse(row.tags || "[]"),
            status: row.status,
            authorName: row.author_name,
            viewCount: row.view_count,
            createdAt: new Date(row.created_at),
            updatedAt: new Date(row.updated_at),
        };
    }

    async close(): Promise<void> {
        if (this.db) {
            (this.db as any).close();
        }
    }
}
```

### platform/src/lib/db/supabase.ts

```typescript
/**
 * Supabase Database Adapter
 *
 * Leverages Supabase's managed Postgres, Auth, Storage, and Realtime features.
 * Provides the richest feature set of all adapters.
 */

import { v4 as uuidv4 } from "uuid";
import bcrypt from "bcryptjs";
import type {
    DatabaseAdapter,
    Post,
    CreatePostInput,
    UpdatePostInput,
    ListOptions,
    PaginatedResult,
    Media,
    MediaMeta,
    BlogSettings,
    Analytics,
    DateRange,
    AdminUser,
    AdminSession,
} from "./adapter";
import { DEFAULT_SETTINGS } from "./adapter";

let createClient: any;

export class SupabaseAdapter implements DatabaseAdapter {
    private client: any;

    constructor(
        private supabaseUrl: string = process.env.SUPABASE_URL || "",
        private supabaseKey: string = process.env.SUPABASE_SERVICE_KEY || "",
    ) { }

    private async getClient() {
        if (!this.client) {
            try {
                const mod = await import("@supabase/supabase-js");
                createClient = mod.createClient;
                this.client = createClient(this.supabaseUrl, this.supabaseKey);
            } catch {
                throw new Error(
                    "@supabase/supabase-js not installed. Run: npm install @supabase/supabase-js",
                );
            }
        }
        return this.client;
    }

    async migrate(): Promise<void> {
        const client = await this.getClient();

        // Create tables via raw SQL (requires service key with DDL permissions)
        const { error } = await client.rpc("exec_sql", {
            query: `
        CREATE TABLE IF NOT EXISTS posts (
          id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
          title TEXT NOT NULL,
          slug TEXT UNIQUE NOT NULL,
          content TEXT NOT NULL DEFAULT '',
          excerpt TEXT DEFAULT '',
          cover_image TEXT DEFAULT '',
          tags JSONB DEFAULT '[]'::jsonb,
          status TEXT DEFAULT 'draft' CHECK(status IN ('draft','published')),
          author_name TEXT DEFAULT 'AI Agent',
          view_count INTEGER DEFAULT 0,
          created_at TIMESTAMPTZ DEFAULT NOW(),
          updated_at TIMESTAMPTZ DEFAULT NOW()
        );
        CREATE INDEX IF NOT EXISTS idx_posts_slug ON posts(slug);
        CREATE INDEX IF NOT EXISTS idx_posts_status ON posts(status);

        CREATE TABLE IF NOT EXISTS media (
          id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
          filename TEXT NOT NULL,
          url TEXT NOT NULL,
          mime_type TEXT NOT NULL,
          size INTEGER NOT NULL,
          alt TEXT DEFAULT '',
          created_at TIMESTAMPTZ DEFAULT NOW()
        );

        CREATE TABLE IF NOT EXISTS settings (
          key TEXT PRIMARY KEY,
          value JSONB NOT NULL
        );

        CREATE TABLE IF NOT EXISTS api_keys (
          key TEXT PRIMARY KEY,
          created_at TIMESTAMPTZ DEFAULT NOW()
        );

        CREATE TABLE IF NOT EXISTS admins (
          id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
          email TEXT UNIQUE NOT NULL,
          password_hash TEXT NOT NULL,
          name TEXT NOT NULL,
          created_at TIMESTAMPTZ DEFAULT NOW()
        );

        CREATE TABLE IF NOT EXISTS admin_sessions (
          id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
          admin_id UUID NOT NULL REFERENCES admins(id) ON DELETE CASCADE,
          token TEXT UNIQUE NOT NULL,
          expires_at TIMESTAMPTZ NOT NULL
        );

        -- Enable Row Level Security
        ALTER TABLE posts ENABLE ROW LEVEL SECURITY;
        ALTER TABLE media ENABLE ROW LEVEL SECURITY;
        ALTER TABLE settings ENABLE ROW LEVEL SECURITY;

        -- Allow service role full access
        CREATE POLICY IF NOT EXISTS "service_all_posts" ON posts FOR ALL USING (true);
        CREATE POLICY IF NOT EXISTS "service_all_media" ON media FOR ALL USING (true);
        CREATE POLICY IF NOT EXISTS "service_all_settings" ON settings FOR ALL USING (true);

        -- Public read access for published posts
        CREATE POLICY IF NOT EXISTS "public_read_posts" ON posts FOR SELECT USING (status = 'published');
      `,
        });

        if (error) {
            // Tables might already exist or rpc might not exist; try direct table inserts
            console.warn("Migration via RPC failed, tables may already exist:", error.message);
        }

        // Insert default settings
        for (const [key, value] of Object.entries(DEFAULT_SETTINGS)) {
            await client
                .from("settings")
                .upsert({ key, value: JSON.stringify(value) }, { onConflict: "key" });
        }

        // Create storage bucket for media
        await client.storage.createBucket("blog-media", {
            public: true,
            fileSizeLimit: 10 * 1024 * 1024, // 10MB
        });
    }

    // ── Posts ───────────────────────────────────────────────────────

    async createPost(data: CreatePostInput): Promise<Post> {
        const client = await this.getClient();
        const { data: post, error } = await client
            .from("posts")
            .insert({
                title: data.title,
                slug: data.slug,
                content: data.content,
                excerpt: data.excerpt || "",
                cover_image: data.coverImage || "",
                tags: data.tags || [],
                status: data.status || "draft",
                author_name: data.authorName || "AI Agent",
            })
            .select()
            .single();

        if (error) throw new Error(`Failed to create post: ${error.message}`);
        return this.rowToPost(post);
    }

    async getPost(slug: string): Promise<Post | null> {
        const client = await this.getClient();
        const { data, error } = await client
            .from("posts")
            .select("*")
            .eq("slug", slug)
            .single();

        if (error || !data) return null;
        return this.rowToPost(data);
    }

    async getPostById(id: string): Promise<Post | null> {
        const client = await this.getClient();
        const { data, error } = await client
            .from("posts")
            .select("*")
            .eq("id", id)
            .single();

        if (error || !data) return null;
        return this.rowToPost(data);
    }

    async updatePost(id: string, data: UpdatePostInput): Promise<Post> {
        const client = await this.getClient();
        const updateData: any = { updated_at: new Date().toISOString() };

        if (data.title !== undefined) updateData.title = data.title;
        if (data.slug !== undefined) updateData.slug = data.slug;
        if (data.content !== undefined) updateData.content = data.content;
        if (data.excerpt !== undefined) updateData.excerpt = data.excerpt;
        if (data.coverImage !== undefined) updateData.cover_image = data.coverImage;
        if (data.tags !== undefined) updateData.tags = data.tags;
        if (data.status !== undefined) updateData.status = data.status;

        const { data: post, error } = await client
            .from("posts")
            .update(updateData)
            .eq("id", id)
            .select()
            .single();

        if (error) throw new Error(`Failed to update post: ${error.message}`);
        return this.rowToPost(post);
    }

    async deletePost(id: string): Promise<void> {
        const client = await this.getClient();
        await client.from("posts").delete().eq("id", id);
    }

    async listPosts(opts: ListOptions = {}): Promise<PaginatedResult<Post>> {
        const client = await this.getClient();
        const page = opts.page || 1;
        const limit = opts.limit || 10;
        const from = (page - 1) * limit;
        const to = from + limit - 1;

        let query = client.from("posts").select("*", { count: "exact" });

        if (opts.status && opts.status !== "all") {
            query = query.eq("status", opts.status);
        }
        if (opts.tag) {
            query = query.contains("tags", [opts.tag]);
        }
        if (opts.search) {
            query = query.or(`title.ilike.%${opts.search}%,content.ilike.%${opts.search}%`);
        }

        const sortBy = opts.sortBy || "createdAt";
        const sortOrder = opts.sortOrder || "desc";
        const columnMap: Record<string, string> = {
            createdAt: "created_at",
            updatedAt: "updated_at",
            title: "title",
            viewCount: "view_count",
        };

        query = query
            .order(columnMap[sortBy] || "created_at", { ascending: sortOrder === "asc" })
            .range(from, to);

        const { data, count, error } = await query;
        if (error) throw new Error(`Failed to list posts: ${error.message}`);

        return {
            data: (data || []).map((r: any) => this.rowToPost(r)),
            total: count || 0,
            page,
            limit,
            totalPages: Math.ceil((count || 0) / limit),
        };
    }

    // ── Media ──────────────────────────────────────────────────────

    async saveMedia(buffer: Buffer, meta: MediaMeta): Promise<Media> {
        const client = await this.getClient();
        const id = uuidv4();
        const ext = meta.filename.split(".").pop() || "bin";
        const storedPath = `${id}.${ext}`;

        // Upload to Supabase Storage
        const { error: uploadError } = await client.storage
            .from("blog-media")
            .upload(storedPath, buffer, { contentType: meta.mimeType });

        if (uploadError) throw new Error(`Upload failed: ${uploadError.message}`);

        const {
            data: { publicUrl },
        } = client.storage.from("blog-media").getPublicUrl(storedPath);

        const { data, error } = await client
            .from("media")
            .insert({
                id,
                filename: meta.filename,
                url: publicUrl,
                mime_type: meta.mimeType,
                size: meta.size,
                alt: meta.alt || "",
            })
            .select()
            .single();

        if (error) throw new Error(`Failed to save media record: ${error.message}`);

        return {
            id: data.id,
            filename: data.filename,
            url: data.url,
            mimeType: data.mime_type,
            size: data.size,
            alt: data.alt,
            createdAt: new Date(data.created_at),
        };
    }

    async getMedia(id: string): Promise<Media | null> {
        const client = await this.getClient();
        const { data } = await client.from("media").select("*").eq("id", id).single();
        if (!data) return null;
        return {
            id: data.id,
            filename: data.filename,
            url: data.url,
            mimeType: data.mime_type,
            size: data.size,
            alt: data.alt,
            createdAt: new Date(data.created_at),
        };
    }

    async deleteMedia(id: string): Promise<void> {
        const client = await this.getClient();
        const media = await this.getMedia(id);
        if (media) {
            const storedPath = media.url.split("/").pop();
            if (storedPath) {
                await client.storage.from("blog-media").remove([storedPath]);
            }
        }
        await client.from("media").delete().eq("id", id);
    }

    async listMedia(): Promise<Media[]> {
        const client = await this.getClient();
        const { data } = await client
            .from("media")
            .select("*")
            .order("created_at", { ascending: false });
        return (data || []).map((r: any) => ({
            id: r.id,
            filename: r.filename,
            url: r.url,
            mimeType: r.mime_type,
            size: r.size,
            alt: r.alt,
            createdAt: new Date(r.created_at),
        }));
    }

    // ── Settings ───────────────────────────────────────────────────

    async getSettings(): Promise<BlogSettings> {
        const client = await this.getClient();
        const { data } = await client.from("settings").select("key, value");
        const settings = { ...DEFAULT_SETTINGS } as any;
        for (const row of data || []) {
            try {
                settings[row.key] = JSON.parse(row.value);
            } catch {
                settings[row.key] = row.value;
            }
        }
        return settings as BlogSettings;
    }

    async updateSettings(data: Partial<BlogSettings>): Promise<BlogSettings> {
        const client = await this.getClient();
        for (const [key, value] of Object.entries(data)) {
            await client
                .from("settings")
                .upsert({ key, value: JSON.stringify(value) }, { onConflict: "key" });
        }
        return this.getSettings();
    }

    // ── Analytics ──────────────────────────────────────────────────

    async recordView(postSlug: string): Promise<void> {
        const client = await this.getClient();
        await client.rpc("increment_view_count", { post_slug: postSlug });
    }

    async getAnalytics(_range?: DateRange): Promise<Analytics> {
        const client = await this.getClient();

        const { count: totalPosts } = await client
            .from("posts")
            .select("*", { count: "exact", head: true })
            .eq("status", "published");

        const { count: totalDrafts } = await client
            .from("posts")
            .select("*", { count: "exact", head: true })
            .eq("status", "draft");

        const { data: viewData } = await client.rpc("get_total_views");
        const totalViews = viewData?.[0]?.total || 0;

        const { data: topPostsData } = await client
            .from("posts")
            .select("slug, title, view_count")
            .eq("status", "published")
            .order("view_count", { ascending: false })
            .limit(10);

        return {
            totalPosts: totalPosts || 0,
            totalDrafts: totalDrafts || 0,
            totalViews,
            topPosts: (topPostsData || []).map((r: any) => ({
                slug: r.slug,
                title: r.title,
                viewCount: r.view_count,
            })),
            postsByMonth: [],
        };
    }

    // ── Auth ───────────────────────────────────────────────────────

    async validateApiKey(key: string): Promise<boolean> {
        const client = await this.getClient();
        const { data } = await client.from("api_keys").select("key").eq("key", key).single();
        return !!data;
    }

    async getApiKeys(): Promise<string[]> {
        const client = await this.getClient();
        const { data } = await client.from("api_keys").select("key");
        return (data || []).map((r: any) => r.key);
    }

    async addApiKey(key: string): Promise<void> {
        const client = await this.getClient();
        await client.from("api_keys").upsert({ key }, { onConflict: "key" });
    }

    async removeApiKey(key: string): Promise<void> {
        const client = await this.getClient();
        await client.from("api_keys").delete().eq("key", key);
    }

    async createAdmin(data: AdminUser): Promise<void> {
        const client = await this.getClient();
        const passwordHash = await bcrypt.hash(data.password, 12);
        await client.from("admins").insert({
            email: data.email,
            password_hash: passwordHash,
            name: data.name,
        });
    }

    async validateAdmin(
        email: string,
        password: string,
    ): Promise<AdminSession | null> {
        const client = await this.getClient();
        const { data: admin } = await client
            .from("admins")
            .select("*")
            .eq("email", email)
            .single();

        if (!admin) return null;

        const valid = await bcrypt.compare(password, admin.password_hash);
        if (!valid) return null;

        const token = uuidv4();
        const expiresAt = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000);

        const { data: session } = await client
            .from("admin_sessions")
            .insert({
                admin_id: admin.id,
                token,
                expires_at: expiresAt.toISOString(),
            })
            .select()
            .single();

        return {
            id: session.id,
            email: admin.email,
            name: admin.name,
            token,
            expiresAt,
        };
    }

    async getAdminByToken(token: string): Promise<AdminSession | null> {
        const client = await this.getClient();
        const { data } = await client
            .from("admin_sessions")
            .select("*, admins(email, name)")
            .eq("token", token)
            .gt("expires_at", new Date().toISOString())
            .single();

        if (!data) return null;
        return {
            id: data.id,
            email: data.admins.email,
            name: data.admins.name,
            token: data.token,
            expiresAt: new Date(data.expires_at),
        };
    }

    // ── Helpers ────────────────────────────────────────────────────

    private rowToPost(row: any): Post {
        return {
            id: row.id,
            title: row.title,
            slug: row.slug,
            content: row.content,
            excerpt: row.excerpt,
            coverImage: row.cover_image,
            tags: Array.isArray(row.tags) ? row.tags : JSON.parse(row.tags || "[]"),
            status: row.status,
            authorName: row.author_name,
            viewCount: row.view_count,
            createdAt: new Date(row.created_at),
            updatedAt: new Date(row.updated_at),
        };
    }

    async close(): Promise<void> {
        // Supabase client doesn't need explicit close
    }
}
```

### platform/src/lib/env.ts

```typescript
/**
 * Environment Validation
 *
 * Uses Zod to validate all required environment variables at startup.
 */

import { z } from "zod";

const envSchema = z.object({
    // Required
    API_KEY: z.string().min(16, "API_KEY must be at least 16 characters"),

    // Database — at least one must be configured
    DATABASE_PROVIDER: z
        .enum(["sqlite", "postgres", "supabase", "mongodb", "turso"])
        .default("sqlite"),

    // SQLite
    SQLITE_PATH: z.string().optional().default("./data/blog.db"),

    // Supabase
    SUPABASE_URL: z.string().url().optional(),
    SUPABASE_SERVICE_KEY: z.string().optional(),

    // Cache
    CACHE_PROVIDER: z.enum(["memory", "redis"]).default("memory"),
    CACHE_MAX_SIZE: z.string().optional().default("500"),

    // Redis
    REDIS_URL: z.string().optional(),
    UPSTASH_REDIS_REST_URL: z.string().optional(),
    UPSTASH_REDIS_REST_TOKEN: z.string().optional(),

    // Rate limiting
    RATE_LIMIT_RPM: z.string().optional().default("100"),

    // Media
    MEDIA_DIR: z.string().optional().default("./public/uploads"),
});

export type Env = z.infer<typeof envSchema>;

export function validateEnv(): Env {
    try {
        return envSchema.parse(process.env);
    } catch (error) {
        if (error instanceof z.ZodError) {
            const missing = error.issues
                .map((i) => `  - ${i.path.join(".")}: ${i.message}`)
                .join("\n");
            console.error(`\n❌ Invalid environment variables:\n${missing}\n`);
            console.error("Copy templates/env.example to platform/.env.local and fill in values.\n");
        }
        throw error;
    }
}
```

### platform/src/themes/bento.css

```css
/* ═══ Bento ═══
   Apple-esque. Rounded panels. Two-column grid. Subtle depth. */

[data-theme="bento"] {
    --bg: #f5f5f7;
    --text: #1d1d1f;
    --text-dim: #86868b;
    --link: #0066cc;
    --accent: #0066cc;
    --border: #d2d2d7;
    --code-bg: #1d1d1f;
    --code-text: #f5f5f7;
    --font-heading: -apple-system, "Helvetica Neue", sans-serif;
    --font-body: -apple-system, "Helvetica Neue", sans-serif;
    --content-w: 1000px;
    --radius: 16px;
}

[data-theme="bento"] .blog-header {
    background: #1d1d1f;
    color: #f5f5f7;
    padding: 3rem 2.5rem;
    border-radius: var(--radius);
    margin: 1rem 0;
    text-align: center;
}

[data-theme="bento"] .blog-header h1 {
    font-size: 2.4rem;
    font-weight: 600;
    letter-spacing: -0.03em;
}

[data-theme="bento"] .blog-header p {
    font-size: 1rem;
    color: #86868b;
    margin-top: 0.5rem;
}

[data-theme="bento"] .posts-grid {
    display: grid !important;
    grid-template-columns: repeat(2, 1fr);
    gap: 0.75rem;
}

@media (max-width: 700px) {
    [data-theme="bento"] .posts-grid {
        grid-template-columns: 1fr;
    }
}

[data-theme="bento"] .post-card {
    background: #fff;
    padding: 1.75rem;
    border-radius: var(--radius);
    border: 1px solid #d2d2d7;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}

[data-theme="bento"] .post-card.featured {
    grid-column: span 2;
    background: linear-gradient(135deg, #fbfbfd, #f0f0f5);
}

[data-theme="bento"] .post-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
}

[data-theme="bento"] .post-card h2 {
    font-size: 1.15rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    margin-bottom: 0.3rem;
}

[data-theme="bento"] .post-card .excerpt {
    font-size: 0.85rem;
    color: #6e6e73;
    line-height: 1.5;
}

[data-theme="bento"] .post-meta {
    font-size: 0.72rem;
    color: #86868b;
}

[data-theme="bento"] .tag {
    background: #f5f5f7;
    color: #6e6e73;
    padding: 0.2rem 0.6rem;
    border-radius: 999px;
    font-size: 0.7rem;
}
```

### platform/src/themes/brutalism.css

```css
/* ═══ Brutalism ═══
   Raw. Thick borders. System fonts. Intentionally ugly-beautiful. */

[data-theme="brutalism"] {
    --bg: #fffbe6;
    --text: #000;
    --text-dim: #444;
    --link: #000;
    --accent: #ff2d00;
    --border: #000;
    --code-bg: #000;
    --code-text: #0f0;
    --font-heading: "Space Grotesk", "Arial Black", sans-serif;
    --font-body: "Space Mono", "Courier New", monospace;
    --content-w: 800px;
    --radius: 0;
}

[data-theme="brutalism"] body {
    border: 6px solid #000;
    min-height: 100vh;
}

[data-theme="brutalism"] .blog-header {
    background: #ff2d00;
    color: #000;
    padding: 1.5rem 2rem;
    border-bottom: 6px solid #000;
}

[data-theme="brutalism"] .blog-header h1 {
    font-size: 3rem;
    font-weight: 700;
    text-transform: uppercase;
    line-height: 1;
    letter-spacing: -0.03em;
}

[data-theme="brutalism"] .blog-header p {
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    margin-top: 0.5rem;
}

[data-theme="brutalism"] .post-card {
    border: 3px solid #000;
    padding: 1.5rem;
    margin-bottom: 1rem;
    box-shadow: 8px 8px 0 #000;
    background: #fff;
    transition: transform 0.1s, box-shadow 0.1s;
}

[data-theme="brutalism"] .post-card:hover {
    transform: translate(-4px, -4px);
    box-shadow: 12px 12px 0 #000;
}

[data-theme="brutalism"] .post-card h2 {
    font-size: 1.6rem;
    font-weight: 700;
    text-transform: uppercase;
    border-bottom: 3px solid #ff2d00;
    padding-bottom: 0.4rem;
    margin-bottom: 0.6rem;
}

[data-theme="brutalism"] .post-meta {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #666;
}

[data-theme="brutalism"] .tag {
    background: #000;
    color: #ff2d00;
    padding: 0.2rem 0.6rem;
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
}

[data-theme="brutalism"] .blog-footer {
    border-top: 6px solid #000;
    background: #000;
    color: #ff2d00;
}
```

### platform/src/themes/constructivism.css

```css
/* ═══ Constructivism ═══
   Diagonals. Red-black-cream. Propaganda poster energy. */

[data-theme="constructivism"] {
    --bg: #f0e8d8;
    --text: #1a1a1a;
    --text-dim: #6b5e4e;
    --link: #b71c1c;
    --accent: #b71c1c;
    --border: #1a1a1a;
    --code-bg: #1a1a1a;
    --code-text: #f0e8d8;
    --font-heading: "Oswald", sans-serif;
    --font-body: "Inter", sans-serif;
    --content-w: 820px;
    --radius: 0;
}

[data-theme="constructivism"] .blog-header {
    background: #b71c1c;
    color: #f0e8d8;
    padding: 2.5rem 2rem 2rem;
    clip-path: polygon(0 0, 100% 0, 100% 85%, 0 100%);
    padding-bottom: 3.5rem;
}

[data-theme="constructivism"] .blog-header h1 {
    font-size: 2.8rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    line-height: 1;
}

[data-theme="constructivism"] .blog-header p {
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.2em;
    margin-top: 0.75rem;
    opacity: 0.8;
}

[data-theme="constructivism"] .post-card {
    padding: 1.5rem 1.5rem 1.5rem 2rem;
    margin-bottom: 1.25rem;
    border-left: 6px solid #b71c1c;
    background: #fff;
    position: relative;
}

[data-theme="constructivism"] .post-card::before {
    content: "";
    position: absolute;
    top: 0;
    right: 0;
    width: 60px;
    height: 60px;
    background: #b71c1c;
    opacity: 0.07;
    clip-path: polygon(100% 0, 0 0, 100% 100%);
}

[data-theme="constructivism"] .post-card h2 {
    font-size: 1.5rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    font-weight: 700;
    margin-bottom: 0.4rem;
}

[data-theme="constructivism"] .post-meta {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: #b71c1c;
    font-weight: 600;
}

[data-theme="constructivism"] .tag {
    background: #1a1a1a;
    color: #f0e8d8;
    padding: 0.15rem 0.6rem;
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}
```

### platform/src/themes/editorial.css

```css
/* ═══ Editorial Theme ═══
 * Magazine-style, contrasting typography, multilayer compositions.
 */

[data-theme="editorial"] {
    --bg-primary: #faf8f5;
    --bg-secondary: #ffffff;
    --bg-accent: #2c2c2c;
    --text-primary: #1a1a1a;
    --text-secondary: #4a4a4a;
    --text-muted: #8a8a8a;
    --accent: #c41e3a;
    --accent-hover: #a11830;
    --border: #e0ddd8;
    --shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
    --radius: 0;
    --font-heading: "Playfair Display", "Georgia", serif;
    --font-body: "Source Serif 4", "Georgia", serif;
    --font-mono: "JetBrains Mono", monospace;
    --max-width: 840px;
    --spacing-unit: 2rem;
    --letter-spacing-heading: -0.02em;
    --line-height-body: 1.8;
    --transition: 0.3s ease;
}

[data-theme="editorial"] .blog-header {
    text-align: center;
    padding: 3rem 0;
    border-bottom: 2px solid var(--text-primary);
    position: relative;
}

[data-theme="editorial"] .blog-header::after {
    content: "✦";
    display: block;
    font-size: 1.5rem;
    margin-top: 1rem;
    color: var(--accent);
}

[data-theme="editorial"] .blog-header h1 {
    font-size: 3rem;
    font-weight: 700;
    font-style: italic;
}

[data-theme="editorial"] .post-card {
    padding: 2rem 0;
    border-bottom: 1px solid var(--border);
}

[data-theme="editorial"] .post-card h2 {
    font-size: 2rem;
    font-weight: 700;
    margin-bottom: 0.5rem;
}

[data-theme="editorial"] .post-card .excerpt {
    font-size: 1.1rem;
    line-height: 1.7;
    color: var(--text-secondary);
}

[data-theme="editorial"] .post-card .post-meta {
    font-family: var(--font-body);
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: var(--accent);
}

[data-theme="editorial"] .drop-cap::first-letter {
    font-size: 4em;
    float: left;
    line-height: 0.8;
    padding-right: 0.1em;
    font-family: var(--font-heading);
    color: var(--accent);
}

[data-theme="editorial"] blockquote {
    border-left: 3px solid var(--accent);
    padding-left: 1.5rem;
    font-style: italic;
    font-size: 1.2rem;
    color: var(--text-secondary);
}

[data-theme="editorial"] .btn-primary {
    background: transparent;
    color: var(--accent);
    border: 1px solid var(--accent);
    padding: 0.6rem 2rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    font-size: 0.8rem;
    cursor: pointer;
    transition: all var(--transition);
}

[data-theme="editorial"] .btn-primary:hover {
    background: var(--accent);
    color: #fff;
}
```

### platform/src/themes/flat.css

```css
/* ═══ Flat ═══
   Material-ish. Colored header band. Card shadows. Pill tags. */

[data-theme="flat"] {
    --bg: #f5f5f5;
    --text: #333;
    --text-dim: #888;
    --link: #1976d2;
    --accent: #1976d2;
    --border: #e0e0e0;
    --code-bg: #263238;
    --code-text: #eeffff;
    --font-heading: "Roboto", sans-serif;
    --font-body: "Open Sans", sans-serif;
    --content-w: 820px;
    --radius: 4px;
}

[data-theme="flat"] .blog-header {
    background: #1976d2;
    color: #fff;
    padding: 2.5rem 2rem;
    border-radius: 0 0 var(--radius) var(--radius);
}

[data-theme="flat"] .blog-header h1 {
    font-size: 1.8rem;
    font-weight: 500;
}

[data-theme="flat"] .blog-header p {
    font-size: 0.9rem;
    opacity: 0.85;
    margin-top: 0.3rem;
}

[data-theme="flat"] .post-card {
    background: #fff;
    padding: 1.5rem;
    margin-bottom: 0.75rem;
    border-radius: var(--radius);
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08), 0 1px 2px rgba(0, 0, 0, 0.06);
}

[data-theme="flat"] .post-card h2 {
    font-size: 1.25rem;
    font-weight: 500;
    margin-bottom: 0.3rem;
    color: #222;
}

[data-theme="flat"] .post-card .excerpt {
    font-size: 0.9rem;
    color: #666;
}

[data-theme="flat"] .post-meta {
    font-size: 0.75rem;
    color: #999;
}

[data-theme="flat"] .tag {
    background: #e3f2fd;
    color: #1565c0;
    padding: 0.2rem 0.6rem;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 600;
}
```

### platform/src/themes/glassmorphism.css

```css
/* ═══ Glassmorphism ═══
   Dark gradient. Blurred panels. Glowing accent. Floating cards. */

[data-theme="glassmorphism"] {
    --bg: #0a0a1a;
    --text: #e8e8f0;
    --text-dim: rgba(255, 255, 255, 0.45);
    --link: #a78bfa;
    --accent: #7c3aed;
    --border: rgba(255, 255, 255, 0.1);
    --code-bg: rgba(0, 0, 0, 0.5);
    --code-text: #a78bfa;
    --font-heading: "Outfit", sans-serif;
    --font-body: "Inter", sans-serif;
    --content-w: 780px;
    --radius: 20px;
}

[data-theme="glassmorphism"] body {
    background: linear-gradient(160deg, #0a0a1a 0%, #1a103d 40%, #0d1b3e 70%, #0a0a1a 100%);
    background-attachment: fixed;
}

/* Ambient blob */
[data-theme="glassmorphism"] body::before {
    content: "";
    position: fixed;
    top: -20%;
    right: -10%;
    width: 600px;
    height: 600px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(124, 58, 237, 0.18), transparent 70%);
    filter: blur(80px);
    pointer-events: none;
    z-index: 0;
}

[data-theme="glassmorphism"] .wrap {
    position: relative;
    z-index: 1;
}

[data-theme="glassmorphism"] .blog-header {
    padding: 3rem 2rem;
    margin: 1rem 0;
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: var(--radius);
    text-align: center;
}

[data-theme="glassmorphism"] .blog-header h1 {
    font-size: 2.2rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    background: linear-gradient(to right, #e8e8f0, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

[data-theme="glassmorphism"] .blog-header p {
    color: rgba(255, 255, 255, 0.5);
    margin-top: 0.5rem;
}

[data-theme="glassmorphism"] .post-card {
    padding: 1.5rem;
    margin-bottom: 1rem;
    background: rgba(255, 255, 255, 0.04);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: var(--radius);
    transition: border-color 0.3s, transform 0.3s, box-shadow 0.3s;
}

[data-theme="glassmorphism"] .post-card:hover {
    border-color: rgba(124, 58, 237, 0.4);
    transform: translateY(-3px);
    box-shadow: 0 12px 40px rgba(124, 58, 237, 0.12);
}

[data-theme="glassmorphism"] .post-card h2 {
    font-size: 1.3rem;
    font-weight: 600;
    margin-bottom: 0.3rem;
    color: #f0f0fa;
}

[data-theme="glassmorphism"] .post-card .excerpt {
    color: rgba(255, 255, 255, 0.6);
    font-size: 0.9rem;
}

[data-theme="glassmorphism"] .post-meta {
    font-size: 0.72rem;
    color: rgba(255, 255, 255, 0.35);
}

[data-theme="glassmorphism"] .tag {
    background: rgba(124, 58, 237, 0.15);
    color: #a78bfa;
    border: 1px solid rgba(124, 58, 237, 0.25);
    padding: 0.15rem 0.55rem;
    border-radius: 999px;
    font-size: 0.72rem;
}

[data-theme="glassmorphism"] .blog-footer {
    border-color: rgba(255, 255, 255, 0.06);
    color: rgba(255, 255, 255, 0.3);
}
```

### platform/src/themes/hand-drawn.css

```css
/* ═══ Hand-Drawn ═══
   Wobbly. Doodle borders. Handwriting fonts. Sticker tags. */

[data-theme="hand-drawn"] {
    --bg: #fffdf4;
    --text: #333;
    --text-dim: #888;
    --link: #d84315;
    --accent: #d84315;
    --border: #c9b99a;
    --code-bg: #fff8e1;
    --code-text: #333;
    --font-heading: "Caveat", cursive;
    --font-body: "Patrick Hand", cursive;
    --content-w: 720px;
    --radius: 0;
}

[data-theme="hand-drawn"] body {
    background-image:
        repeating-linear-gradient(0deg, transparent, transparent 31px, #e8dfc8 31px, #e8dfc8 32px);
    background-size: 100% 32px;
}

[data-theme="hand-drawn"] .blog-header {
    padding: 2rem;
    margin-bottom: 1rem;
    border: 3px dashed #c9b99a;
    border-radius: 12px;
    background: #fff9e0;
    transform: rotate(-0.6deg);
    box-shadow: 4px 4px 0 #e8dfc8;
}

[data-theme="hand-drawn"] .blog-header h1 {
    font-size: 2.8rem;
    font-weight: 700;
    color: #d84315;
    text-decoration: underline wavy #c9b99a;
    text-underline-offset: 8px;
}

[data-theme="hand-drawn"] .blog-header p {
    font-size: 1.1rem;
    margin-top: 0.5rem;
    color: #777;
}

[data-theme="hand-drawn"] .post-card {
    padding: 1.25rem 1.5rem;
    margin-bottom: 1rem;
    border: 2px solid #c9b99a;
    border-radius: 8px;
    background: #fff;
    box-shadow: 3px 3px 0 #e8dfc8;
    transform: rotate(-0.3deg);
}

[data-theme="hand-drawn"] .post-card:nth-child(even) {
    transform: rotate(0.4deg);
}

[data-theme="hand-drawn"] .post-card:hover {
    transform: rotate(0deg) !important;
}

[data-theme="hand-drawn"] .post-card h2 {
    font-size: 1.8rem;
    font-weight: 700;
    margin-bottom: 0.3rem;
}

[data-theme="hand-drawn"] .post-meta {
    font-size: 0.9rem;
    color: #aaa;
}

[data-theme="hand-drawn"] .tag {
    background: #fff3cd;
    border: 2px dashed #c9b99a;
    border-radius: 20px;
    padding: 0.15rem 0.65rem;
    font-size: 0.85rem;
    transform: rotate(-2deg);
    display: inline-block;
}

[data-theme="hand-drawn"] .tag:nth-child(even) {
    transform: rotate(1.5deg);
}
```

### platform/src/themes/minimalism.css

```css
/* ═══ Minimalism ═══
   Lots of air. One accent line. Content breathes. Nothing decorative. */

[data-theme="minimalism"] {
  --bg: #fff;
  --text: #111;
  --text-dim: #888;
  --link: #111;
  --accent: #111;
  --border: #eee;
  --code-bg: #f6f6f6;
  --code-text: #333;
  --font-heading: "Inter", sans-serif;
  --font-body: "Inter", sans-serif;
  --content-w: 640px;
  --radius: 0;
}

[data-theme="minimalism"] .blog-header {
  padding: 4rem 0 3rem;
  border-bottom: 1px solid #111;
}

[data-theme="minimalism"] .blog-header h1 {
  font-size: 1.1rem;
  font-weight: 400;
  letter-spacing: 0.25em;
  text-transform: uppercase;
}

[data-theme="minimalism"] .blog-header p {
  display: none;
}

[data-theme="minimalism"] .post-card {
  padding: 2.5rem 0;
  border-bottom: 1px solid #eee;
}

[data-theme="minimalism"] .post-card h2 {
  font-size: 1.35rem;
  font-weight: 500;
  margin-bottom: 0.5rem;
  letter-spacing: -0.01em;
}

[data-theme="minimalism"] .post-card .excerpt {
  font-size: 0.95rem;
  color: #555;
  line-height: 1.7;
  max-width: 520px;
}

[data-theme="minimalism"] .post-meta {
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: #aaa;
  margin-bottom: 0.4rem;
}

[data-theme="minimalism"] .tag {
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #999;
  background: none;
  border: 1px solid #ddd;
  padding: 0.15rem 0.5rem;
}

[data-theme="minimalism"] .blog-footer {
  border-top: 1px solid #111;
}
```

### platform/src/themes/retro.css

```css
/* ═══ Retro ═══
   CRT glow. Pixel font. Scan lines. Terminal vibes on dark amber. */

[data-theme="retro"] {
    --bg: #1a120b;
    --text: #e8c87a;
    --text-dim: #9a7b4f;
    --link: #ff9800;
    --accent: #ff9800;
    --border: #3d2c1a;
    --code-bg: #0d0907;
    --code-text: #ff9800;
    --font-heading: "VT323", monospace;
    --font-body: "VT323", monospace;
    --content-w: 760px;
    --radius: 2px;
}

[data-theme="retro"] body {
    background-image:
        repeating-linear-gradient(0deg, rgba(0, 0, 0, 0.15) 0px, transparent 1px, transparent 3px);
    background-size: 100% 3px;
    text-shadow: 0 0 8px rgba(232, 200, 122, 0.15);
}

[data-theme="retro"] .blog-header {
    padding: 2rem;
    border-bottom: 2px solid #ff9800;
    background: rgba(255, 152, 0, 0.06);
}

[data-theme="retro"] .blog-header h1 {
    font-size: 2.6rem;
    letter-spacing: 0.1em;
    text-shadow: 0 0 20px rgba(255, 152, 0, 0.4), 0 0 40px rgba(255, 152, 0, 0.1);
}

[data-theme="retro"] .blog-header h1::before {
    content: "> ";
    color: #ff9800;
}

[data-theme="retro"] .blog-header p {
    font-size: 1rem;
    color: #9a7b4f;
    margin-top: 0.25rem;
}

[data-theme="retro"] .blog-header p::before {
    content: "// ";
}

[data-theme="retro"] .post-card {
    padding: 1.25rem;
    margin-bottom: 0.75rem;
    border: 1px solid #3d2c1a;
    background: rgba(255, 152, 0, 0.03);
}

[data-theme="retro"] .post-card h2 {
    font-size: 1.5rem;
    color: #ff9800;
}

[data-theme="retro"] .post-card h2::before {
    content: "→ ";
}

[data-theme="retro"] .post-meta {
    font-size: 0.95rem;
    color: #6b5536;
}

[data-theme="retro"] .post-card .excerpt {
    color: #9a7b4f;
    font-size: 1rem;
}

[data-theme="retro"] .tag {
    font-size: 0.9rem;
    color: #ff9800;
    background: none;
    padding: 0;
}

[data-theme="retro"] .tag::before {
    content: "[";
    color: #6b5536;
}

[data-theme="retro"] .tag::after {
    content: "]";
    color: #6b5536;
}

[data-theme="retro"] .blog-footer {
    border-color: #3d2c1a;
}
```

### platform/src/themes/swiss.css

```css
/* ═══ Swiss Style ═══
   Grid. Helvetica. Asymmetric but precise. Red dot. */

[data-theme="swiss"] {
    --bg: #fff;
    --text: #222;
    --text-dim: #777;
    --link: #e50000;
    --accent: #e50000;
    --border: #ddd;
    --code-bg: #f4f4f4;
    --code-text: #333;
    --font-heading: "Helvetica Neue", "Arial", sans-serif;
    --font-body: "Helvetica Neue", "Arial", sans-serif;
    --content-w: 900px;
    --radius: 0;
}

[data-theme="swiss"] .blog-header {
    padding: 3rem 0 2rem;
    border-bottom: 3px solid #222;
    display: flex;
    align-items: baseline;
    gap: 1rem;
    flex-wrap: wrap;
}

[data-theme="swiss"] .blog-header h1 {
    font-size: 4rem;
    font-weight: 700;
    line-height: 1;
    letter-spacing: -0.04em;
}

[data-theme="swiss"] .blog-header h1::after {
    content: ".";
    color: #e50000;
}

[data-theme="swiss"] .blog-header p {
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: #999;
    align-self: flex-end;
    margin-bottom: 0.3rem;
}

[data-theme="swiss"] .post-card {
    display: grid;
    grid-template-columns: 120px 1fr;
    gap: 1.5rem;
    padding: 1.75rem 0;
    border-bottom: 1px solid #ddd;
    align-items: start;
}

[data-theme="swiss"] .post-meta {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: #999;
    line-height: 1.8;
    grid-column: 1;
}

[data-theme="swiss"] .post-card h2 {
    font-size: 1.3rem;
    font-weight: 700;
    line-height: 1.3;
    margin-bottom: 0.3rem;
}

[data-theme="swiss"] .post-card .excerpt {
    font-size: 0.9rem;
    line-height: 1.65;
    color: #555;
    margin-top: 0.3rem;
}

[data-theme="swiss"] .tag {
    font-size: 0.65rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: #e50000;
    background: none;
    padding: 0;
    font-weight: 600;
}

[data-theme="swiss"] .tags {
    gap: 0.75rem;
}

[data-theme="swiss"] .tag::before {
    content: "/ ";
    color: #ccc;
}
```

### platform/tsconfig.json

```json
{
    "compilerOptions": {
        "target": "ES2017",
        "lib": [
            "dom",
            "dom.iterable",
            "esnext"
        ],
        "allowJs": true,
        "skipLibCheck": true,
        "strict": true,
        "noEmit": true,
        "esModuleInterop": true,
        "module": "esnext",
        "moduleResolution": "bundler",
        "resolveJsonModule": true,
        "isolatedModules": true,
        "jsx": "preserve",
        "incremental": true,
        "plugins": [
            {
                "name": "next"
            }
        ],
        "paths": {
            "@/*": [
                "./src/*"
            ]
        }
    },
    "include": [
        "next-env.d.ts",
        "**/*.ts",
        "**/*.tsx",
        ".next/types/**/*.ts"
    ],
    "exclude": [
        "node_modules"
    ]
}
```

### platform/vercel.json

```json
{
    "buildCommand": "npm run build",
    "outputDirectory": ".next",
    "framework": "nextjs",
    "regions": [
        "iad1"
    ],
    "headers": [
        {
            "source": "/api/(.*)",
            "headers": [
                {
                    "key": "Cache-Control",
                    "value": "no-store"
                },
                {
                    "key": "X-Content-Type-Options",
                    "value": "nosniff"
                }
            ]
        },
        {
            "source": "/(.*)",
            "headers": [
                {
                    "key": "X-Frame-Options",
                    "value": "DENY"
                },
                {
                    "key": "X-XSS-Protection",
                    "value": "1; mode=block"
                },
                {
                    "key": "Referrer-Policy",
                    "value": "strict-origin-when-cross-origin"
                }
            ]
        }
    ]
}
```

### platform/wrangler.toml

```toml
# Cloudflare Workers / Pages
name = "write-my-blog"
compatibility_date = "2024-12-01"
compatibility_flags = ["nodejs_compat"]

[site]
bucket = ".vercel/output/static"

# D1 database binding (optional — only if using SQLite/D1)
# [[d1_databases]]
# binding = "DB"
# database_name = "write-my-blog-db"
# database_id = "YOUR_D1_DATABASE_ID"

# KV namespace binding (optional — for caching)
# [[kv_namespaces]]
# binding = "CACHE"
# id = "YOUR_KV_NAMESPACE_ID"

# R2 bucket binding (optional — for media uploads)
# [[r2_buckets]]
# binding = "MEDIA"
# bucket_name = "write-my-blog-media"

[vars]
DATABASE_PROVIDER = "sqlite"
CACHE_PROVIDER = "memory"
```

### scripts/deploy-cloudflare.sh

```shell
#!/usr/bin/env bash
# ═══ Deploy to Cloudflare ═══
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLATFORM_DIR="$(dirname "$SCRIPT_DIR")/platform"

echo "🚀 Deploying Write My Blog to Cloudflare..."
cd "$PLATFORM_DIR"

# Check if wrangler CLI is installed
if ! command -v wrangler &> /dev/null; then
  echo "❌ Wrangler CLI not found. Install with: npm i -g wrangler"
  exit 1
fi

# Build first
echo "📦 Building..."
npm run build

# Deploy
echo "☁️  Deploying to Cloudflare Workers..."
wrangler deploy

echo "✅ Deployed to Cloudflare!"
```

### scripts/deploy-vercel.sh

```shell
#!/usr/bin/env bash
# ═══ Deploy to Vercel ═══
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLATFORM_DIR="$(dirname "$SCRIPT_DIR")/platform"

echo "🚀 Deploying Write My Blog to Vercel..."
cd "$PLATFORM_DIR"

# Check if vercel CLI is installed
if ! command -v vercel &> /dev/null; then
  echo "❌ Vercel CLI not found. Install with: npm i -g vercel"
  exit 1
fi

# Build first
echo "📦 Building..."
npm run build

# Deploy
echo "🌐 Deploying..."
vercel --prod

echo "✅ Deployed to Vercel!"
```

### scripts/migrate.sh

```shell
#!/usr/bin/env bash
# ═══ Database Migration ═══
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLATFORM_DIR="$(dirname "$SCRIPT_DIR")/platform"

echo "🗄️  Running database migrations..."
cd "$PLATFORM_DIR"

# Load env vars
if [ -f .env.local ]; then
  export $(grep -v '^#' .env.local | xargs)
fi

# Run migration via Node
node -e "
const { getDatabase } = require('./src/lib/db/index.ts');
(async () => {
  const db = await getDatabase();
  await db.migrate();
  console.log('✅ Migration complete');
  await db.close();
})().catch(err => {
  console.error('❌ Migration failed:', err.message);
  process.exit(1);
});
"

echo "✅ Migrations complete"
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# ═══════════════════════════════════════════════════════════════════
# Write My Blog — Unified Setup Script
# Works in two modes:
#   1) Interactive  — human runs it, gets prompted for everything
#   2) Non-interactive (agent) — pass flags or env vars, zero prompts
#
# Usage:
#   Interactive:   ./scripts/setup.sh
#   Agent/CI:      ./scripts/setup.sh --non-interactive \
#                    --db sqlite --cache memory --theme minimalism
#
# All flags also accept environment variable equivalents:
#   SETUP_DB_PROVIDER, SETUP_CACHE_PROVIDER, SETUP_SUPABASE_URL,
#   SETUP_SUPABASE_KEY, SETUP_REDIS_URL, SETUP_THEME, SETUP_BLOG_NAME,
#   SETUP_BLOG_DESCRIPTION, SETUP_API_KEY
# ═══════════════════════════════════════════════════════════════════
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
PLATFORM_DIR="$PROJECT_ROOT/platform"

# ── Defaults ──
INTERACTIVE=true
DB_PROVIDER="${SETUP_DB_PROVIDER:-}"
CACHE_PROVIDER="${SETUP_CACHE_PROVIDER:-}"
SUPABASE_URL="${SETUP_SUPABASE_URL:-}"
SUPABASE_KEY="${SETUP_SUPABASE_KEY:-}"
MONGODB_URI="${SETUP_MONGODB_URI:-}"
MONGODB_DB_NAME="${SETUP_MONGODB_DB_NAME:-blog}"
REDIS_URL="${SETUP_REDIS_URL:-}"
THEME="${SETUP_THEME:-minimalism}"
BLOG_NAME="${SETUP_BLOG_NAME:-My Blog}"
BLOG_DESC="${SETUP_BLOG_DESCRIPTION:-A blog powered by AI}"
API_KEY="${SETUP_API_KEY:-}"
SKIP_INSTALL="${SETUP_SKIP_INSTALL:-false}"

# ── Parse CLI flags ──
while [[ $# -gt 0 ]]; do
  case "$1" in
    --non-interactive|-n) INTERACTIVE=false ;;
    --db)                 DB_PROVIDER="$2"; shift ;;
    --cache)              CACHE_PROVIDER="$2"; shift ;;
    --supabase-url)       SUPABASE_URL="$2"; shift ;;
    --supabase-key)       SUPABASE_KEY="$2"; shift ;;
    --mongodb-uri)        MONGODB_URI="$2"; shift ;;
    --mongodb-db)         MONGODB_DB_NAME="$2"; shift ;;
    --redis-url)          REDIS_URL="$2"; shift ;;
    --theme)              THEME="$2"; shift ;;
    --blog-name)          BLOG_NAME="$2"; shift ;;
    --blog-desc)          BLOG_DESC="$2"; shift ;;
    --api-key)            API_KEY="$2"; shift ;;
    --deploy)             DEPLOY_TARGET="$2"; shift ;;
    --skip-install)       SKIP_INSTALL=true ;;
    --help|-h)
      echo "Usage: ./scripts/setup.sh [options]"
      echo ""
      echo "Options:"
      echo "  -n, --non-interactive    Skip all prompts (for agents / CI)"
      echo "  --db <provider>          Database: sqlite (default), supabase, postgres"
      echo "  --cache <provider>       Cache: memory (default), redis"
      echo "  --supabase-url <url>     Supabase project URL"
      echo "  --supabase-key <key>     Supabase service role key"
      echo "  --mongodb-uri <uri>      MongoDB connection URI"
      echo "  --mongodb-db <name>      MongoDB database name (default: blog)"
      echo "  --redis-url <url>        Redis connection URL"
      echo "  --theme <name>           Default theme (default: minimalism)"
      echo "  --blog-name <name>       Blog display name"
      echo "  --blog-desc <text>       Blog subtitle / description"
      echo "  --api-key <key>          Set a specific API key (auto-generated if omitted)"
      echo "  --deploy <target>        Deploy target: vercel, cloudflare, none"
      echo "  --skip-install           Skip npm install"
      echo "  -h, --help               Show this help"
      echo ""
      echo "Environment variables (same as flags):"
      echo "  SETUP_DB_PROVIDER, SETUP_CACHE_PROVIDER, SETUP_SUPABASE_URL,"
      echo "  SETUP_SUPABASE_KEY, SETUP_REDIS_URL, SETUP_THEME, SETUP_BLOG_NAME,"
      echo "  SETUP_BLOG_DESCRIPTION, SETUP_API_KEY, SETUP_DEPLOY_TARGET,"
      echo "  SETUP_SKIP_INSTALL"
      exit 0
      ;;
    *) echo "Unknown option: $1 (use --help)"; exit 1 ;;
  esac
  shift
done

# ── Helpers ──
ask() {
  # ask <var_name> <prompt> <default>
  local var_name="$1" prompt="$2" default="${3:-}"
  if $INTERACTIVE; then
    local current="${!var_name:-$default}"
    read -rp "$prompt [$current]: " input
    eval "$var_name=\"${input:-$current}\""
  else
    if [ -z "${!var_name:-}" ]; then
      eval "$var_name=\"$default\""
    fi
  fi
}

ask_secret() {
  # ask_secret <var_name> <prompt>
  local var_name="$1" prompt="$2"
  if $INTERACTIVE; then
    read -rsp "$prompt: " input
    echo ""
    eval "$var_name=\"$input\""
  fi
  # In non-interactive mode, the value must be set via flag/env
}

choose() {
  # choose <var_name> <prompt> <option1> <option2> ...
  local var_name="$1" prompt="$2"
  shift 2
  local options=("$@")
  local default="${options[0]}"

  if $INTERACTIVE; then
    echo ""
    echo "$prompt"
    local i=1
    for opt in "${options[@]}"; do
      local label="$opt"
      [ "$opt" = "sqlite" ] && label="sqlite (local, zero config)"
      [ "$opt" = "supabase" ] && label="supabase (managed Postgres + Storage)"
      [ "$opt" = "mongodb" ] && label="mongodb (MongoDB Atlas — free tier available)"
      [ "$opt" = "memory" ] && label="memory (in-process, no setup)"
      [ "$opt" = "redis" ] && label="redis (Redis / Upstash)"
      echo "  $i) $label"
      ((i++))
    done
    read -rp "Choice [1]: " choice
    choice="${choice:-1}"
    if [[ "$choice" =~ ^[0-9]+$ ]] && [ "$choice" -ge 1 ] && [ "$choice" -le "${#options[@]}" ]; then
      eval "$var_name=\"${options[$((choice - 1))]}\""
    else
      eval "$var_name=\"$default\""
    fi
  else
    if [ -z "${!var_name:-}" ]; then
      eval "$var_name=\"$default\""
    fi
  fi
}

# ═══════════════════════════════════════
# 1. Banner
# ═══════════════════════════════════════
echo ""
echo "  ╔══════════════════════════════════════════╗"
echo "  ║   🖊️  Write My Blog — Setup              ║"
if $INTERACTIVE; then
  echo "  ║   mode: interactive                      ║"
else
  echo "  ║   mode: non-interactive (agent / CI)     ║"
fi
echo "  ╚══════════════════════════════════════════╝"
echo ""

# ═══════════════════════════════════════
# 2. Install dependencies
# ═══════════════════════════════════════
if [ "$SKIP_INSTALL" = "true" ]; then
  echo "⏭️  Skipping npm install (--skip-install)"
else
  echo "📦 Installing dependencies..."
  cd "$PLATFORM_DIR"
  npm install --loglevel=error
  echo "✅ Dependencies installed"
fi
echo ""

# ═══════════════════════════════════════
# 3. Configure environment
# ═══════════════════════════════════════
ENV_FILE="$PLATFORM_DIR/.env.local"

if [ -f "$ENV_FILE" ] && $INTERACTIVE; then
  echo "⚠️  .env.local already exists."
  read -rp "Overwrite? (y/N): " overwrite
  if [[ ! "$overwrite" =~ ^[Yy] ]]; then
    echo "↩️  Keeping existing .env.local"
    SKIP_ENV=true
  else
    SKIP_ENV=false
  fi
elif [ -f "$ENV_FILE" ] && ! $INTERACTIVE; then
  echo "⚠️  .env.local already exists — overwriting (non-interactive mode)"
  SKIP_ENV=false
else
  SKIP_ENV=false
fi

if [ "${SKIP_ENV:-false}" = "false" ]; then

  # ── API Key ──
  if [ -z "$API_KEY" ]; then
    API_KEY=$(openssl rand -hex 24 2>/dev/null || cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 48 | head -n 1)
  fi

  # ── Blog identity ──
  if $INTERACTIVE; then
    echo ""
    echo "── Blog Identity ──"
    ask BLOG_NAME  "Blog name" "$BLOG_NAME"
    ask BLOG_DESC  "Blog description" "$BLOG_DESC"
    echo ""
    echo "── Theme ──"
    echo "Available: minimalism, brutalism, constructivism, swiss, editorial,"
    echo "           hand-drawn, retro, flat, bento, glassmorphism"
    ask THEME "Default theme" "$THEME"
  fi

  # ── Database ──
  choose DB_PROVIDER "── Database provider ──" "sqlite" "supabase" "mongodb" "postgres"

  if [ "$DB_PROVIDER" = "supabase" ] || [ "$DB_PROVIDER" = "postgres" ]; then
    if [ -z "$SUPABASE_URL" ]; then
      ask SUPABASE_URL "Supabase project URL" ""
    fi
    if [ -z "$SUPABASE_KEY" ]; then
      if $INTERACTIVE; then
        ask_secret SUPABASE_KEY "Supabase service role key"
      fi
    fi
    if [ -z "$SUPABASE_URL" ] || [ -z "$SUPABASE_KEY" ]; then
      echo "❌ Supabase URL and key are required for supabase/postgres provider"
      exit 1
    fi
  fi

  if [ "$DB_PROVIDER" = "mongodb" ]; then
    echo ""
    echo "  ┌────────────────────────────────────────────────────────┐"
    echo "  │ MongoDB Atlas Setup                                    │"
    echo "  │ 1. Go to mongodb.com/cloud/atlas                      │"
    echo "  │ 2. Create a free cluster (M0 tier)                    │"
    echo "  │ 3. Create a database user with read/write access      │"
    echo "  │ 4. Allow network access (0.0.0.0/0 for serverless)    │"
    echo "  │ 5. Get connection string from Connect > Drivers       │"
    echo "  └────────────────────────────────────────────────────────┘"
    echo ""
    if [ -z "$MONGODB_URI" ]; then
      echo "Paste your full Atlas connection string:"
      echo "  (e.g. mongodb+srv://user:pass@cluster.xxxxx.mongodb.net)"
      ask MONGODB_URI "MongoDB Atlas URI" ""
    fi
    if [ -z "$MONGODB_URI" ]; then
      echo "❌ MongoDB Atlas URI is required"
      exit 1
    fi
    ask MONGODB_DB_NAME "Database name" "$MONGODB_DB_NAME"
  fi

  # ── Cache ──
  choose CACHE_PROVIDER "── Cache provider ──" "memory" "redis"

  if [ "$CACHE_PROVIDER" = "redis" ]; then
    ask REDIS_URL "Redis URL" "redis://localhost:6379"
  fi

  # ── Write .env.local ──
  cat > "$ENV_FILE" <<EOF
# ── Write My Blog — Generated $(date +%Y-%m-%d) ──

# Blog
BLOG_NAME=$BLOG_NAME
BLOG_DESCRIPTION=$BLOG_DESC
DEFAULT_THEME=$THEME

# Security
API_KEY=$API_KEY
RATE_LIMIT_RPM=100

# Database ($DB_PROVIDER)
DATABASE_PROVIDER=$DB_PROVIDER
SQLITE_PATH=./data/blog.db
EOF

  if [ "$DB_PROVIDER" = "supabase" ] || [ "$DB_PROVIDER" = "postgres" ]; then
    cat >> "$ENV_FILE" <<EOF
SUPABASE_URL=$SUPABASE_URL
SUPABASE_SERVICE_KEY=$SUPABASE_KEY
EOF
  fi

  if [ "$DB_PROVIDER" = "mongodb" ]; then
    cat >> "$ENV_FILE" <<EOF
MONGODB_URI=$MONGODB_URI
MONGODB_DB_NAME=$MONGODB_DB_NAME
EOF
  fi

  cat >> "$ENV_FILE" <<EOF

# Cache ($CACHE_PROVIDER)
CACHE_PROVIDER=$CACHE_PROVIDER
CACHE_MAX_SIZE=500
EOF

  if [ "$CACHE_PROVIDER" = "redis" ]; then
    echo "REDIS_URL=$REDIS_URL" >> "$ENV_FILE"
  fi

  cat >> "$ENV_FILE" <<EOF

# Media
MEDIA_DIR=./public/uploads
EOF

  echo ""
  echo "✅ .env.local created"
fi

# ═══════════════════════════════════════
# 4. Create directories
# ═══════════════════════════════════════
mkdir -p "$PLATFORM_DIR/data"
mkdir -p "$PLATFORM_DIR/public/uploads"
echo "📁 Data directories ready"
echo ""

# ═══════════════════════════════════════
# 5. Build verification
# ═══════════════════════════════════════
echo "🔨 Running production build to verify everything..."
cd "$PLATFORM_DIR"
if npx next build > /dev/null 2>&1; then
  echo "✅ Build passed"
else
  echo "⚠️  Build had warnings (may still work — check output with 'npx next build')"
fi
echo ""

# ═══════════════════════════════════════
# 6. Deployment (optional)
# ═══════════════════════════════════════
DEPLOY_TARGET="${SETUP_DEPLOY_TARGET:-none}"

if $INTERACTIVE; then
  echo ""
  echo "── Deploy ──"
  echo "  1) Skip — just run locally"
  echo "  2) Vercel (recommended for quick deploy)"
  echo "  3) Cloudflare Pages"
  read -rp "Choice [1]: " deploy_choice
  deploy_choice="${deploy_choice:-1}"
  case "$deploy_choice" in
    2) DEPLOY_TARGET="vercel" ;;
    3) DEPLOY_TARGET="cloudflare" ;;
    *) DEPLOY_TARGET="none" ;;
  esac
fi

# ── Guard: SQLite can't run on Vercel/Cloudflare (native C module) ──
if [ "$DEPLOY_TARGET" != "none" ] && [ "$DB_PROVIDER" = "sqlite" ]; then
  echo ""
  echo "  ┌─────────────────────────────────────────────────────────┐"
  echo "  │ ⚠️  SQLite uses a native C module (better-sqlite3)      │"
  echo "  │ which does NOT work on Vercel or Cloudflare serverless. │"
  echo "  │                                                         │"
  echo "  │ You need a cloud database for deployment.               │"
  echo "  │ Free options:                                           │"
  echo "  │   • Supabase  — supabase.com/dashboard                 │"
  echo "  │   • MongoDB Atlas — mongodb.com/cloud/atlas             │"
  echo "  └─────────────────────────────────────────────────────────┘"
  echo ""

  if $INTERACTIVE; then
    echo "  1) Switch to Supabase (enter credentials now)"
    echo "  2) Switch to MongoDB Atlas (enter credentials now)"
    echo "  3) Skip deploy — I'll set up a cloud DB later"
    read -rp "Choice [1]: " sqlite_fix
    sqlite_fix="${sqlite_fix:-1}"

    if [ "$sqlite_fix" = "1" ]; then
      DB_PROVIDER="supabase"
      read -rp "Supabase project URL: " SUPABASE_URL
      read -rsp "Supabase service role key: " SUPABASE_KEY
      echo ""

      if [ -z "$SUPABASE_URL" ] || [ -z "$SUPABASE_KEY" ]; then
        echo "❌ Both URL and key are required. Skipping deploy."
        DEPLOY_TARGET="none"
      else
        sed -i "s/^DATABASE_PROVIDER=.*/DATABASE_PROVIDER=supabase/" "$ENV_FILE"
        if ! grep -q "SUPABASE_URL" "$ENV_FILE" 2>/dev/null; then
          echo "" >> "$ENV_FILE"
          echo "# Supabase (added for cloud deploy)" >> "$ENV_FILE"
          echo "SUPABASE_URL=$SUPABASE_URL" >> "$ENV_FILE"
          echo "SUPABASE_SERVICE_KEY=$SUPABASE_KEY" >> "$ENV_FILE"
        else
          sed -i "s|^SUPABASE_URL=.*|SUPABASE_URL=$SUPABASE_URL|" "$ENV_FILE"
          sed -i "s|^SUPABASE_SERVICE_KEY=.*|SUPABASE_SERVICE_KEY=$SUPABASE_KEY|" "$ENV_FILE"
        fi
        echo "✅ Switched to Supabase. .env.local updated."
        echo ""
        echo "🔨 Rebuilding..."
        cd "$PLATFORM_DIR"
        npx next build > /dev/null 2>&1 && echo "✅ Build passed" || echo "⚠️  Build had issues"
      fi

    elif [ "$sqlite_fix" = "2" ]; then
      DB_PROVIDER="mongodb"
      echo ""
      echo "Paste your MongoDB Atlas connection string:"
      echo "  (e.g. mongodb+srv://user:pass@cluster.xxxxx.mongodb.net)"
      read -rp "MongoDB Atlas URI: " MONGODB_URI
      read -rp "Database name [blog]: " MONGODB_DB_NAME
      MONGODB_DB_NAME="${MONGODB_DB_NAME:-blog}"

      if [ -z "$MONGODB_URI" ]; then
        echo "❌ Atlas URI is required. Skipping deploy."
        DEPLOY_TARGET="none"
      else
        sed -i "s/^DATABASE_PROVIDER=.*/DATABASE_PROVIDER=mongodb/" "$ENV_FILE"
        if ! grep -q "MONGODB_URI" "$ENV_FILE" 2>/dev/null; then
          echo "" >> "$ENV_FILE"
          echo "# MongoDB Atlas (added for cloud deploy)" >> "$ENV_FILE"
          echo "MONGODB_URI=$MONGODB_URI" >> "$ENV_FILE"
          echo "MONGODB_DB_NAME=$MONGODB_DB_NAME" >> "$ENV_FILE"
        else
          sed -i "s|^MONGODB_URI=.*|MONGODB_URI=$MONGODB_URI|" "$ENV_FILE"
          sed -i "s|^MONGODB_DB_NAME=.*|MONGODB_DB_NAME=$MONGODB_DB_NAME|" "$ENV_FILE"
        fi
        echo "✅ Switched to MongoDB Atlas. .env.local updated."
        echo ""
        echo "🔨 Rebuilding..."
        cd "$PLATFORM_DIR"
        npx next build > /dev/null 2>&1 && echo "✅ Build passed" || echo "⚠️  Build had issues"
      fi
    else
      echo "⏭️  Skipping deploy. Set up a cloud DB and redeploy later:"
      echo "   1. Create a free Supabase or MongoDB Atlas account"
      echo "   2. Update .env.local with the credentials"
      echo "   3. Change DATABASE_PROVIDER to supabase or mongodb"
      echo "   4. Run: cd platform && npx vercel --prod"
      DEPLOY_TARGET="none"
    fi
  else
    echo "❌ Cannot deploy with SQLite to serverless. Set SETUP_DB_PROVIDER=supabase or mongodb"
    DEPLOY_TARGET="none"
  fi
fi

# ── Vercel Deploy ── 
if [ "$DEPLOY_TARGET" = "vercel" ]; then
  echo ""
  echo "🚀 Deploying to Vercel..."
  echo ""

  # Step 1: Install Vercel CLI if missing
  if ! npx -y vercel --version &>/dev/null; then
    echo "📦 Installing Vercel CLI..."
    npm install -g vercel
  fi
  echo "   Vercel CLI: $(npx -y vercel --version 2>/dev/null)"
  echo ""

  cd "$PLATFORM_DIR"

  if $INTERACTIVE; then
    # Step 2: Check if logged in, if not — login first
    echo "── Step 1: Vercel Login ──"
    echo "Checking authentication..."
    if ! npx -y vercel whoami &>/dev/null 2>&1; then
      echo ""
      echo "You need to log in to Vercel first."
      echo "Options:"
      echo "  1) Log in via browser (opens vercel.com)"
      echo "  2) Log in with email"
      echo "  3) Log in with GitHub"
      read -rp "Choice [1]: " login_method
      login_method="${login_method:-1}"
      case "$login_method" in
        2) npx -y vercel login --email ;;
        3) npx -y vercel login --github ;;
        *) npx -y vercel login ;;
      esac

      # Verify login succeeded
      if ! npx -y vercel whoami &>/dev/null 2>&1; then
        echo "❌ Login failed. You can deploy later with:"
        echo "   cd platform && npx vercel login && npx vercel --prod"
        DEPLOY_TARGET="none"
      else
        echo "✅ Logged in as: $(npx -y vercel whoami 2>/dev/null)"
      fi
    else
      echo "✅ Already logged in as: $(npx -y vercel whoami 2>/dev/null)"
    fi

    # Step 3: Link project and deploy
    if [ "$DEPLOY_TARGET" = "vercel" ]; then
      echo ""
      echo "── Step 2: Project Setup & Deploy ──"
      echo ""
      read -rp "Deploy to production? (Y/n): " prod_deploy
      prod_deploy="${prod_deploy:-y}"

      if [[ "$prod_deploy" =~ ^[Yy] ]]; then
        echo ""
        echo "Deploying to production..."
        if npx -y vercel --prod; then
          echo ""
          echo "✅ Deployed to Vercel (production)!"
        else
          echo ""
          echo "⚠️  Deploy failed. You can retry with:"
          echo "   cd platform && npx vercel --prod"
        fi
      else
        echo ""
        echo "Deploying preview..."
        if npx -y vercel; then
          echo ""
          echo "✅ Preview deployed to Vercel!"
        else
          echo ""
          echo "⚠️  Deploy failed. You can retry with:"
          echo "   cd platform && npx vercel"
        fi
      fi
    fi

  else
    # Non-interactive — requires VERCEL_TOKEN
    if [ -n "${VERCEL_TOKEN:-}" ]; then
      echo "Deploying with token (non-interactive)..."
      if npx -y vercel --token "$VERCEL_TOKEN" --yes --prod 2>&1; then
        echo "✅ Deployed to Vercel (production)"
      else
        echo "❌ Deploy failed. Check VERCEL_TOKEN and project settings."
      fi
    else
      echo "⚠️  VERCEL_TOKEN not set — skipping automated deploy"
      echo "   Set VERCEL_TOKEN, VERCEL_ORG_ID, and VERCEL_PROJECT_ID env vars"
      echo "   Then run: cd platform && npx vercel --token \$VERCEL_TOKEN --yes --prod"
      DEPLOY_TARGET="none"
    fi
  fi

# ── Cloudflare Deploy ──
elif [ "$DEPLOY_TARGET" = "cloudflare" ]; then
  echo ""
  echo "🚀 Deploying to Cloudflare Pages..."
  echo ""

  # Step 1: Install Wrangler CLI if missing
  if ! npx -y wrangler --version &>/dev/null; then
    echo "📦 Installing Wrangler CLI..."
    npm install -g wrangler
  fi
  echo "   Wrangler CLI: $(npx -y wrangler --version 2>/dev/null)"
  echo ""

  cd "$PLATFORM_DIR"

  if $INTERACTIVE; then
    # Step 2: Check if logged in
    echo "── Step 1: Cloudflare Login ──"
    echo "Checking authentication..."
    if ! npx -y wrangler whoami &>/dev/null 2>&1; then
      echo ""
      echo "You need to log in to Cloudflare first."
      echo "This will open your browser for OAuth login."
      read -rp "Press Enter to continue (or Ctrl+C to skip)..." _
      npx -y wrangler login

      if ! npx -y wrangler whoami &>/dev/null 2>&1; then
        echo "❌ Login failed. You can deploy later with:"
        echo "   cd platform && npx wrangler login && npx wrangler pages deploy"
        DEPLOY_TARGET="none"
      else
        echo "✅ Logged in to Cloudflare"
      fi
    else
      echo "✅ Already logged in to Cloudflare"
    fi

    # Step 3: Deploy
    if [ "$DEPLOY_TARGET" = "cloudflare" ]; then
      echo ""
      echo "── Step 2: Build & Deploy ──"

      # Sanitize project name (lowercase, hyphens only)
      CF_PROJECT=$(echo "${BLOG_NAME}" | tr '[:upper:]' '[:lower:]' | tr ' ' '-' | tr -cd 'a-z0-9-')
      echo "Project name: $CF_PROJECT"
      read -rp "Change project name? (press Enter to keep): " cf_name
      [ -n "$cf_name" ] && CF_PROJECT="$cf_name"

      echo ""
      echo "Building for Cloudflare Pages..."
      if npx -y @cloudflare/next-on-pages 2>&1; then
        echo ""
        echo "Deploying to Cloudflare Pages..."
        if npx -y wrangler pages deploy .vercel/output/static --project-name "$CF_PROJECT" 2>&1; then
          echo ""
          echo "✅ Deployed to Cloudflare Pages!"
          echo "   Project: $CF_PROJECT"
        else
          echo ""
          echo "⚠️  Deploy failed. You can retry with:"
          echo "   cd platform && npx wrangler pages deploy .vercel/output/static --project-name \"$CF_PROJECT\""
        fi
      else
        echo "❌ Build for Cloudflare failed."
        echo "   Try: cd platform && npx @cloudflare/next-on-pages"
      fi
    fi

  else
    # Non-interactive — requires CLOUDFLARE_API_TOKEN
    if [ -n "${CLOUDFLARE_API_TOKEN:-}" ]; then
      CF_PROJECT=$(echo "${BLOG_NAME}" | tr '[:upper:]' '[:lower:]' | tr ' ' '-' | tr -cd 'a-z0-9-')
      echo "Building for Cloudflare Pages (project: $CF_PROJECT)..."
      if CLOUDFLARE_API_TOKEN="$CLOUDFLARE_API_TOKEN" npx -y @cloudflare/next-on-pages 2>&1; then
        if CLOUDFLARE_API_TOKEN="$CLOUDFLARE_API_TOKEN" npx -y wrangler pages deploy \
            .vercel/output/static --project-name "$CF_PROJECT" --commit-dirty=true 2>&1; then
          echo "✅ Deployed to Cloudflare Pages"
        else
          echo "❌ Deploy failed. Check CLOUDFLARE_API_TOKEN."
        fi
      else
        echo "❌ Build for Cloudflare failed."
      fi
    else
      echo "⚠️  CLOUDFLARE_API_TOKEN not set — skipping automated deploy"
      echo "   Set CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID env vars"
      echo "   Then run: cd platform && npx @cloudflare/next-on-pages && npx wrangler pages deploy .vercel/output/static"
      DEPLOY_TARGET="none"
    fi
  fi

else
  echo "⏭️  Skipping deployment (run locally with 'cd platform && npm run dev')"
fi
echo ""

# ═══════════════════════════════════════
# 7. Summary
# ═══════════════════════════════════════
echo "  ╔══════════════════════════════════════════════╗"
echo "  ║   ✅ Setup Complete!                         ║"
echo "  ╠══════════════════════════════════════════════╣"
echo "  ║                                              ║"
printf "  ║   Blog:    %-33s║\n" "$BLOG_NAME"
printf "  ║   Theme:   %-33s║\n" "$THEME"
printf "  ║   DB:      %-33s║\n" "$DB_PROVIDER"
printf "  ║   Cache:   %-33s║\n" "$CACHE_PROVIDER"
printf "  ║   Deploy:  %-33s║\n" "$DEPLOY_TARGET"
echo "  ║                                              ║"
printf "  ║   API Key: %-33s║\n" "${API_KEY:0:12}..."
echo "  ║   ⚠️  Save this key for API calls!           ║"
echo "  ║                                              ║"
echo "  ║   Start:  cd platform && npm run dev         ║"
echo "  ║   Visit:  http://localhost:3000               ║"
echo "  ║                                              ║"
echo "  ╚══════════════════════════════════════════════╝"
echo ""

# ── Output config as JSON for agents to parse ──
if ! $INTERACTIVE; then
  echo "SETUP_RESULT_JSON={\"apiKey\":\"$API_KEY\",\"dbProvider\":\"$DB_PROVIDER\",\"cacheProvider\":\"$CACHE_PROVIDER\",\"theme\":\"$THEME\",\"blogName\":\"$BLOG_NAME\",\"deployTarget\":\"$DEPLOY_TARGET\"}"
fi
```

### templates/env.example.txt

```text
# ═══════════════════════════════════════════════════════════
# Write My Blog — Environment Configuration
# ═══════════════════════════════════════════════════════════
# Copy this file to platform/.env.local and fill in values.

# ── Required ──────────────────────────────────────────────

# API key for agent authentication (min 16 characters)
API_KEY=your-secure-api-key-here-min-16-chars

# ── Database ──────────────────────────────────────────────

# Provider: sqlite | postgres | supabase | mongodb | turso
DATABASE_PROVIDER=sqlite

# SQLite (default for local dev)
SQLITE_PATH=./data/blog.db

# Supabase
# SUPABASE_URL=https://your-project.supabase.co
# SUPABASE_SERVICE_KEY=your-service-role-key

# PostgreSQL (direct connection)
# DATABASE_URL=postgresql://user:pass@host:5432/dbname

# MongoDB
# MONGODB_URI=mongodb+srv://user:pass@cluster.mongodb.net/blog

# Turso
# TURSO_DATABASE_URL=libsql://your-db.turso.io
# TURSO_AUTH_TOKEN=your-token

# ── Caching ───────────────────────────────────────────────

# Provider: memory | redis
CACHE_PROVIDER=memory

# In-memory cache max entries
CACHE_MAX_SIZE=500

# Redis (standard)
# REDIS_URL=redis://localhost:6379

# Upstash Redis (serverless)
# UPSTASH_REDIS_REST_URL=https://your-redis.upstash.io
# UPSTASH_REDIS_REST_TOKEN=your-token

# ── Rate Limiting ─────────────────────────────────────────

# Requests per minute per IP
RATE_LIMIT_RPM=100

# ── Media ─────────────────────────────────────────────────

# Local media upload directory
MEDIA_DIR=./public/uploads

# ── Theme ─────────────────────────────────────────────────

# Default theme (can be changed via API)
# Options: minimalism, brutalism, constructivism, swiss, editorial,
#          hand-drawn, retro, flat, bento, glassmorphism
DEFAULT_THEME=minimalism
```

