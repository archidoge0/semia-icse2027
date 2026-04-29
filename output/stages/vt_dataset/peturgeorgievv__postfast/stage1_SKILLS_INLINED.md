---
name: postfast
description: Schedule and manage social media posts across TikTok, Instagram, Facebook, X (Twitter), YouTube, LinkedIn, Threads, Bluesky, and Pinterest using the PostFast API. Use when the user wants to schedule social media posts, manage social media content, upload media for social posting, list connected social accounts, check scheduled posts, delete scheduled posts, cross-post content to multiple platforms, or automate their social media workflow. PostFast is a SaaS tool — no self-hosting required.
homepage: https://postfa.st
metadata: {"openclaw":{"emoji":"⚡","primaryEnv":"POSTFAST_API_KEY","requires":{"env":["POSTFAST_API_KEY"]}}}
---

# PostFast

Schedule social media posts across 9 platforms from one API. SaaS — no self-hosting needed.

## Setup

1. Sign up at https://app.postfa.st/register
2. Go to Workspace Settings → generate an API key
3. Set the environment variable:
   ```bash
   export POSTFAST_API_KEY="your-api-key"
   ```

Base URL: `https://api.postfa.st`
Auth header: `pf-api-key: $POSTFAST_API_KEY`

## Core Workflow

### 1. List connected accounts

```bash
curl -s -H "pf-api-key: $POSTFAST_API_KEY" https://api.postfa.st/social-media/my-social-accounts
```

Returns array of `{ id, platform, platformUsername, displayName }`. Save the `id` — it's the `socialMediaId` for posting.

### 2. Schedule a text post (no media)

```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "content": "Your post text here",
      "mediaItems": [],
      "scheduledAt": "2025-06-15T10:00:00.000Z",
      "socialMediaId": "ACCOUNT_ID_HERE"
    }],
    "controls": {}
  }'
```

### 3. Schedule a post with media (3-step flow)

**Step A** — Get signed upload URLs:
```bash
curl -X POST https://api.postfa.st/file/get-signed-upload-urls \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "contentType": "image/png", "count": 1 }'
```
Returns `[{ "key": "image/uuid.png", "signedUrl": "https://..." }]`.

**Step B** — Upload file to S3:
```bash
curl -X PUT "SIGNED_URL_HERE" \
  -H "Content-Type: image/png" \
  --data-binary @/path/to/file.png
```

**Step C** — Create post with media key:
```bash
curl -X POST https://api.postfa.st/social-posts \
  -H "pf-api-key: $POSTFAST_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "posts": [{
      "content": "Post with image!",
      "mediaItems": [{ "key": "image/uuid.png", "type": "IMAGE", "sortOrder": 0 }],
      "scheduledAt": "2025-06-15T10:00:00.000Z",
      "socialMediaId": "ACCOUNT_ID_HERE"
    }],
    "controls": {}
  }'
```

For video: use `contentType: "video/mp4"`, `type: "VIDEO"`, key prefix `video/`.

### 4. List scheduled posts

```bash
curl -s -H "pf-api-key: $POSTFAST_API_KEY" https://api.postfa.st/social-posts
```

### 5. Delete a scheduled post

```bash
curl -X DELETE -H "pf-api-key: $POSTFAST_API_KEY" https://api.postfa.st/social-posts/POST_ID
```

### 6. Cross-post to multiple platforms

Include multiple entries in the `posts` array, each with a different `socialMediaId`. They share the same `controls` and `mediaItems` keys.

## Platform-Specific Controls

Pass these in the `controls` object. See [references/platform-controls.md](references/platform-controls.md) for full details.

| Platform | Key Controls |
|---|---|
| **TikTok** | `tiktokPrivacy`, `tiktokAllowComments`, `tiktokAllowDuet`, `tiktokAllowStitch`, `tiktokIsDraft`, `tiktokBrandContent`, `tiktokAutoAddMusic` |
| **Instagram** | `instagramPublishType` (TIMELINE/STORY/REEL), `instagramPostToGrid`, `instagramCollaborators` |
| **Facebook** | `facebookContentType` (POST/REEL/STORY) |
| **YouTube** | `youtubeIsShort`, `youtubeTitle`, `youtubePrivacy`, `youtubePlaylistId`, `youtubeTags`, `youtubeMadeForKids` |
| **LinkedIn** | `linkedinAttachmentKey`, `linkedinAttachmentTitle` (for document posts) |
| **X (Twitter)** | `xQuoteTweetUrl` (for quote tweets) |
| **Pinterest** | `pinterestBoardId` (required), `pinterestLink` |
| **Bluesky** | No platform-specific controls — text + images only |
| **Threads** | No platform-specific controls — text + images/video |

## Helper Endpoints

- **Pinterest boards**: `GET /social-media/{id}/pinterest-boards` → returns `[{ boardId, name }]`
- **YouTube playlists**: `GET /social-media/{id}/youtube-playlists` → returns `[{ playlistId, title }]`

## Rate Limits

- 60/min, 150/5min, 300/hour, 2000/day per API key
- Check `X-RateLimit-Remaining-*` headers
- 429 = rate limited, check `Retry-After-*` header

## Media Specs Quick Reference

| Platform | Images | Video | Carousel |
|---|---|---|---|
| TikTok | Carousels only | ≤250MB, MP4/MOV, 3s-10min | 2-35 images |
| Instagram | JPEG/PNG | ≤1GB, 3-90s (Reels) | Up to 10 |
| Facebook | ≤30MB, JPG/PNG | 1 per post | Up to 10 images |
| YouTube | — | Shorts ≤3min, H.264 | — |
| LinkedIn | Up to 9 | ≤10min | Up to 9, or documents (PDF/PPTX/DOCX) |
| X (Twitter) | Up to 4 | — | — |
| Pinterest | 2:3 ratio ideal | Supported | 2-5 images |
| Bluesky | Up to 4 | Not supported | — |
| Threads | Supported | Supported | Up to 10 |

## Tips for the Agent

- Always call `my-social-accounts` first to get valid `socialMediaId` values.
- For media posts, complete the full 3-step upload flow (signed URL → S3 PUT → create post).
- `scheduledAt` must be ISO 8601 UTC and in the future.
- Pinterest always requires `pinterestBoardId` — fetch boards first.
- LinkedIn documents use `linkedinAttachmentKey` instead of `mediaItems`.
- For carousels, include multiple items in `mediaItems` with sequential `sortOrder`.
- TikTok video thumbnails: set `coverTimestamp` (seconds) in `mediaItems`.

## [Additional Markdown]

### README-PUBLISHING-GUIDE.md

# PostFast OpenClaw Skill — Publishing Guide

## What's in this folder

```
postfast/
├── SKILL.md                           # The actual skill (this is what gets published)
├── references/
│   ├── api-reference.md               # Full API endpoint docs
│   └── platform-controls.md           # All platform-specific settings
├── blog-post-openclaw-skill.md        # Blog post draft for postfa.st
└── README-PUBLISHING-GUIDE.md         # This file (don't publish this)
```

---

## Step 1: Test the Skill (YOU ARE HERE)

The skill is now installed at `skills/postfast/` and configured with your API key.
Start a new session (`/new`) and test these prompts:

1. "Show me my connected social media accounts"
2. "What posts do I have scheduled?"
3. "Schedule a test post to Facebook for next Monday at 10am: Testing PostFast + OpenClaw integration!"
4. "Delete that scheduled post"

If everything works → move to Step 2.

---

## Step 2: Publish to ClawHub

No GitHub repo needed — ClawHub publishes directly from a local folder.

**On your machine:**

1. **Install ClawHub CLI:**
   ```bash
   npm i -g clawhub
   ```

2. **Login** (requires GitHub account, at least 1 week old):
   ```bash
   clawhub login
   ```
   This opens a browser for GitHub OAuth.

3. **Unzip and publish:**
   ```bash
   unzip postfast-skill-v1.0.0.zip
   cd postfast-clean

   clawhub publish . \
     --slug postfast \
     --name "PostFast" \
     --version 1.0.0 \
     --changelog "Initial release: schedule posts to 9 platforms via PostFast API" \
     --tags latest
   ```

4. **Verify it's live:**
   ```bash
   clawhub search "postfast"
   ```

---

## Step 3: Publish the Blog Post

1. Take the `blog-post-openclaw-skill.md` file
2. Adapt it to your blog CMS format (whatever postfa.st uses)
3. **Create a featured image** — suggestions:
   - PostFast logo + OpenClaw 🦞 logo side by side
   - Use Canva: clean background, both logos, "Schedule Posts with AI" subtitle
   - Dimensions: 1200×630 (standard OG image)
4. **SEO metadata:**
   - **Title:** "How to Schedule Social Media Posts with AI Using PostFast and OpenClaw"
   - **Description:** "Use the PostFast skill for OpenClaw to schedule posts to TikTok, Instagram, Facebook, X, YouTube, LinkedIn, Threads, Bluesky, and Pinterest with natural language commands."
   - **Slug:** `/blog/openclaw-skill` or `/blog/schedule-posts-with-ai-openclaw`
   - **Keywords:** schedule social media posts AI, OpenClaw social media, PostFast OpenClaw skill, AI social media scheduling
5. Publish it

---

## Step 4: Promote

1. **OpenClaw Discord** (https://discord.com/invite/clawd):
   - Post in #showcase or #skills channel
   - Brief message: "Just published a PostFast skill for scheduling social media to 9 platforms — `clawhub install postfast`. No self-hosting needed, SaaS API."

2. **X / Twitter:**
   - "Just shipped a PostFast skill for @OpenClaw 🦞 — schedule posts to TikTok, Instagram, YouTube, LinkedIn & more with AI. No self-hosting needed. `clawhub install postfast`"

3. **Reddit** (r/selfhosted, r/sideproject, r/SaaS):
   - Share the blog post link

4. **Update PostFast homepage:**
   - Consider adding "OpenClaw Integration" to the integrations section (alongside Canva)

---

## How Users Install & Use the Skill

This is what you tell users in docs/blog/README:

### Installation

```bash
# Install the ClawHub CLI (if not already)
npm i -g clawhub

# Install the PostFast skill
clawhub install postfast
```

### Configuration

Get your API key from PostFast → Workspace Settings → Generate API Key.

**Option A** — Environment variable:
```bash
export POSTFAST_API_KEY="your-api-key"
```

**Option B** — OpenClaw config (`~/.openclaw/openclaw.json`):
```json
{
  "skills": {
    "entries": {
      "postfast": {
        "enabled": true,
        "apiKey": "your-api-key"
      }
    }
  }
}
```

Start a new OpenClaw session to pick up the skill.

### Usage Examples

Just talk to your AI assistant:

- "Show me my social media accounts"
- "Schedule a TikTok video for tomorrow at 3pm with duets disabled"
- "Post this image to Instagram as a Reel and Facebook at the same time"
- "What's scheduled for this week?"
- "Pin this to my Recipes board on Pinterest with a link to my blog"
- "Delete my last scheduled post"

---

## Future Updates

To publish a new version:
```bash
clawhub publish ./postfast-openclaw-skill \
  --slug postfast \
  --version 1.1.0 \
  --changelog "Added XYZ" \
  --tags latest
```

Users update with:
```bash
clawhub update postfast
```

### blog-post-openclaw-skill.md

# How to Schedule Social Media Posts with AI Using PostFast and OpenClaw

Managing social media across multiple platforms is a time sink. You open the scheduler, pick your accounts, write your caption, upload your media, set the time, and repeat for every platform. Now multiply that by every post, every week. It adds up fast.

What if you could just tell your AI assistant what to post and when, and it handled the rest?

That's exactly what the PostFast skill for OpenClaw enables. Schedule posts to TikTok, Instagram, Facebook, X, YouTube, LinkedIn, Threads, Bluesky, and Pinterest through natural conversation. No interface switching, no clicking through menus. Just say what you want and your AI does it.

## What You'll Learn

- What OpenClaw is and why it matters for marketers
- How the PostFast skill works
- How to install and configure it in minutes
- Real-world examples of AI-powered social media scheduling
- Why this approach beats the traditional workflow

## What is OpenClaw?

[OpenClaw](https://openclaw.ai) is an open-source AI personal assistant with over 157,000 GitHub stars. It runs on your own device and connects to the messaging platforms you already use — WhatsApp, Telegram, Slack, Discord, and more.

What makes OpenClaw powerful for marketers is its skill system. Skills are plugins that teach the assistant how to use specific tools and APIs. The [ClawHub marketplace](https://clawhub.ai) hosts hundreds of community-built skills, and PostFast is now one of them.

Think of it as having a personal social media manager that lives in your terminal (or your chat app) and never sleeps.

## The PostFast Skill for OpenClaw

The PostFast skill connects your OpenClaw assistant directly to the [PostFast API](https://postfa.st/docs). Once installed, you can manage your entire social media workflow through conversational commands.

### What It Can Do

With the PostFast skill installed, your AI assistant can:

- **Schedule posts** to any of the 9 supported platforms
- **Upload media** — images, videos, carousels, and documents
- **Cross-post** the same content to multiple platforms simultaneously
- **List your connected accounts** and see what's scheduled
- **Delete scheduled posts** you've changed your mind about
- **Handle platform-specific settings** like TikTok privacy controls, Instagram Reels vs Stories, YouTube Shorts, Pinterest board selection, and more

The skill knows the full PostFast API, including the multi-step media upload workflow. You don't need to think about signed URLs or S3 uploads. Just tell it what to post and where.

### Why PostFast vs Other Social Media Skills?

There are a few social media scheduling skills on ClawHub already. Here's why PostFast stands out:

- **No self-hosting required.** Competitors like Mixpost and Postiz require you to run your own server infrastructure. PostFast is SaaS — sign up, get an API key, and you're done in 60 seconds.

- **Deep platform controls.** PostFast exposes platform-specific settings that other tools don't: TikTok duet/stitch toggles, Instagram collaborators, YouTube playlist integration, Pinterest board targeting, and LinkedIn document posts.

- **9 platforms, one API.** TikTok, Instagram, Facebook, X (Twitter), YouTube, LinkedIn, Threads, Bluesky, and Pinterest. All from a single, unified API.

- **Battle-tested API.** PostFast's API supports the full content lifecycle: upload media, schedule posts, manage accounts, and clean up. It's the same API that powers the [PostFast web app](https://app.postfa.st).

## How to Install the PostFast Skill

Getting started takes about two minutes.

### Prerequisites

- A working [OpenClaw](https://openclaw.ai) installation
- The [ClawHub CLI](https://docs.openclaw.ai/tools/clawhub) installed (`npm i -g clawhub`)
- A [PostFast account](https://app.postfa.st/register) (free 7-day trial available)

### Step 1: Install the Skill

Open your terminal and run:

```bash
clawhub install postfast
```

That's it. The skill is downloaded and ready.

### Step 2: Get Your API Key

1. Log in to [PostFast](https://app.postfa.st)
2. Go to **Workspace Settings**
3. Click **Generate API Key**
4. Copy the key

### Step 3: Configure OpenClaw

Add your API key to your OpenClaw configuration. You can either set it as an environment variable:

```bash
export POSTFAST_API_KEY="your-api-key-here"
```

Or add it to your `openclaw.json` config:

```json
{
  "skills": {
    "entries": {
      "postfast": {
        "enabled": true,
        "apiKey": "your-api-key-here"
      }
    }
  }
}
```

### Step 4: Verify the Connection

Start a new OpenClaw session and ask:

> "Show me my connected social media accounts"

If everything is configured correctly, your assistant will list all the social accounts connected to your PostFast workspace.

## Real-World Usage Examples

Here's where things get exciting. Instead of navigating interfaces, you just talk.

### Quick Post Scheduling

> "Schedule a post to my LinkedIn for tomorrow at 9am: We just hit 1,000 customers! Here's what we learned along the way. Thread below 👇 #startup #milestone"

Your assistant calls the PostFast API, creates the post, and confirms the schedule. Done.

### Cross-Platform Publishing

> "Post this to Instagram as a Reel, TikTok, and YouTube Shorts at 3pm today: Quick tip — batch your content creation into one session per week. You'll save 5+ hours. Trust me."

The skill handles the platform-specific settings automatically: `instagramPublishType: "REEL"`, `youtubeIsShort: true`, and the right TikTok defaults. One message, three platforms.

### Media Uploads

> "Upload this image and schedule it as a Pinterest pin to my 'Marketing Tips' board with a link to postfa.st/blog"

The assistant handles the full 3-step flow behind the scenes: gets a signed upload URL, uploads your image, and creates the pin with the right board ID and destination link.

### Content Calendar Check

> "What do I have scheduled for this week?"

Get a quick overview of your upcoming posts without opening any dashboard.

### TikTok with Specific Controls

> "Schedule a TikTok video for Friday at 6pm. Set it to public, disable duets, enable stitches, and mark it as branded content."

The skill knows every TikTok API parameter and maps your natural language to the right controls.

### LinkedIn Document Post

> "Upload this PDF and post it to LinkedIn with the title 'Q1 Marketing Playbook' and the caption: Our complete Q1 strategy in 12 slides. Save this for later."

Document posts on LinkedIn display as swipeable carousels and consistently outperform regular image posts for educational content.

## How It Works Under the Hood

For the technically curious, here's what happens when you tell your AI to schedule a post:

1. **Account lookup** — The skill calls `GET /social-media/my-social-accounts` to find the right account ID for the platform you mentioned.

2. **Media upload** (if needed) — Requests a signed upload URL via `POST /file/get-signed-upload-urls`, uploads your file directly to storage, and captures the media key.

3. **Post creation** — Calls `POST /social-posts` with your content, media keys, schedule time, target account, and any platform-specific controls.

4. **Confirmation** — Reports back the scheduled post ID and details.

The entire PostFast API is documented in the skill's reference files, so your AI assistant always knows the right endpoints, parameters, and constraints for every platform.

## Security and Privacy

Your PostFast API key stays on your machine. OpenClaw runs locally, and the skill communicates directly with the PostFast API over HTTPS. No data passes through ClawHub or any intermediary.

A few best practices:

- **Use workspace-scoped API keys.** Each PostFast API key is tied to a single workspace, limiting access to only the accounts in that workspace.
- **Review the skill before enabling it.** The PostFast skill is open source and published by the PostFast team. You can inspect every line of the SKILL.md and reference files.
- **Rotate keys periodically.** You can regenerate your API key in PostFast Workspace Settings at any time.

## Getting Started

Ready to schedule social media posts with AI?

1. **[Sign up for PostFast](https://app.postfa.st/register?source=blog-openclaw)** — Free 7-day trial, no credit card required
2. **[Install OpenClaw](https://openclaw.ai)** — Open-source AI assistant
3. **Install the skill:** `clawhub install postfast`
4. **Start posting** — Just tell your AI what to schedule

Stop switching between tabs. Start telling your AI what to post.

---

*PostFast is a social media scheduling tool that helps creators, brands, and agencies publish content across 9 platforms from one dashboard. [Learn more about our features](https://postfa.st/features) or [explore the API](https://postfa.st/docs).*

### references/api-reference.md

# PostFast API Reference

Base URL: `https://api.postfa.st`
Auth: `pf-api-key` header with workspace API key.

## Endpoints

### GET /social-media/my-social-accounts

List all connected social media accounts.

**Response:**
```json
[
  {
    "id": "6a87b56e-ba73-4696-a415-3d524f1a92f8",
    "platform": "FACEBOOK",
    "platformUsername": "johndoe",
    "displayName": "John's Page"
  }
]
```

Platform values: `TIKTOK`, `INSTAGRAM`, `FACEBOOK`, `X`, `YOUTUBE`, `LINKEDIN`, `THREADS`, `BLUESKY`, `PINTEREST`

### GET /social-media/:id/pinterest-boards

Get Pinterest boards for a connected account.

**Response:**
```json
[{ "boardId": "1234567890123456789", "name": "My Recipes" }]
```

### GET /social-media/:id/youtube-playlists

Get YouTube playlists for a connected account.

**Response:**
```json
[{ "playlistId": "PLrAXtmErZgOe...", "title": "My Tutorials" }]
```

### POST /file/get-signed-upload-urls

Get pre-signed S3 URLs for media upload.

**Request:**
```json
{ "contentType": "image/png", "count": 1 }
```

Supported content types: `image/png`, `image/jpeg`, `image/jpg`, `image/gif`, `image/webp`, `video/mp4`, `video/quicktime`, `application/pdf`, `application/vnd.openxmlformats-officedocument.wordprocessingml.document`, `application/vnd.openxmlformats-officedocument.presentationml.presentation`

**Response:**
```json
[{ "key": "image/a1b2c3d4-e5f6-7890-1234-567890abcdef.png", "signedUrl": "https://s3..." }]
```

Then PUT the raw file to `signedUrl` with matching `Content-Type` header.

### GET /social-posts

List scheduled posts.

**Response:**
```json
{
  "data": [...],
  "totalCount": 25,
  "pageInfo": { "page": 1, "hasNextPage": true, "perPage": 10 }
}
```

### POST /social-posts

Create/schedule one or more posts.

**Request:**
```json
{
  "posts": [
    {
      "content": "Post text with #hashtags",
      "mediaItems": [
        {
          "key": "image/uuid.png",
          "type": "IMAGE",
          "sortOrder": 0
        }
      ],
      "scheduledAt": "2025-06-15T10:00:00.000Z",
      "socialMediaId": "account-uuid"
    }
  ],
  "controls": {
    "tiktokPrivacy": "PUBLIC",
    "instagramPublishType": "REEL"
  }
}
```

**Post fields:**
- `content` (string, required): Post text/caption
- `mediaItems` (array): Media attachments. Each has `key` (from upload), `type` (`IMAGE`/`VIDEO`), `sortOrder` (int)
- `scheduledAt` (string, required): ISO 8601 UTC datetime, must be in the future
- `socialMediaId` (string, required): Target account ID from `/my-social-accounts`

**mediaItems extra fields:**
- `coverTimestamp` (string): TikTok video thumbnail, seconds (e.g., `"3"`)

**controls**: Platform-specific settings. See platform-controls.md for all options.

**Cross-posting**: Add multiple objects to the `posts` array, each with different `socialMediaId`. The `controls` object applies to all posts in the batch.

**Response:**
```json
{ "postIds": ["uuid-1", "uuid-2"] }
```

One ID per entry in the `posts` array.

### DELETE /social-posts/:id

Delete a scheduled post by ID.

**Response:**
```json
{ "deleted": true }
```

## Error Responses

- `400` — Bad request (missing fields, invalid data)
- `401` — Invalid or missing API key
- `403` — Forbidden (insufficient permissions)
- `404` — Resource not found
- `429` — Rate limit exceeded

## Rate Limits

Per API key (workspace):
- 60 requests/minute
- 150 requests/5 minutes
- 300 requests/hour
- 2,000 requests/day

Response headers: `X-RateLimit-Limit-*`, `X-RateLimit-Remaining-*`, `X-RateLimit-Reset-*`, `Retry-After-*`

### references/platform-controls.md

# Platform-Specific Controls Reference

All controls are passed in the `controls` object of `POST /social-posts`.

## TikTok

| Parameter | Type | Default | Description |
|---|---|---|---|
| `tiktokPrivacy` | string | `PUBLIC` | `PUBLIC`, `MUTUAL_FRIENDS`, `ONLY_ME` |
| `tiktokAllowComments` | boolean | `true` | Allow comments |
| `tiktokAllowDuet` | boolean | `true` | Allow duets |
| `tiktokAllowStitch` | boolean | `true` | Allow stitches |
| `tiktokBrandOrganic` | boolean | `false` | Self-promotional content |
| `tiktokBrandContent` | boolean | `false` | Sponsored/partnership content |
| `tiktokAutoAddMusic` | boolean | `false` | Auto-add background music |
| `tiktokIsDraft` | boolean | `false` | Save as draft (appears in TikTok app only) |

**Media notes:**
- Video: MP4/MOV, H.264, ≤250MB, 3s-10min. Best: 15-30s, 1080×1920 (9:16)
- Carousels: 2-35 images (photo slideshows)
- `coverTimestamp` in mediaItems: seconds into video for thumbnail (e.g., `"3"`)
- Caption: max 2,200 characters

## Instagram

| Parameter | Type | Default | Description |
|---|---|---|---|
| `instagramPublishType` | string | `TIMELINE` | `TIMELINE`, `STORY`, `REEL` |
| `instagramPostToGrid` | boolean | `true` | Show Reel on profile grid |
| `instagramCollaborators` | string[] | `[]` | Usernames (without @), max 3 |

**Content types:**
- **TIMELINE**: Feed posts. Single image, carousel (up to 10), or video
- **STORY**: 24-hour temporary content. Image or video
- **REEL**: Short-form video, 3-90 seconds, 9:16 recommended. Gets algorithm boost (2-3x reach vs feed)

**Media notes:**
- Video: ≤1GB for Reels
- Carousels: up to 10 images or videos

## Facebook

| Parameter | Type | Default | Description |
|---|---|---|---|
| `facebookContentType` | string | `POST` | `POST`, `REEL`, `STORY` |

**Content types:**
- **POST**: Permanent feed content. Up to 10 images OR 1 video. Text limit: 63,206 chars
- **REEL**: Short-form vertical video
- **STORY**: 24-hour temporary content

**Media notes:**
- Images: JPG/PNG, ≤30MB each, up to 10 per post
- Cannot mix images and videos in same post

## YouTube

| Parameter | Type | Default | Description |
|---|---|---|---|
| `youtubeIsShort` | boolean | `true` | Publish as YouTube Short |
| `youtubeTitle` | string | — | Video title (max 100 chars). Falls back to first 100 chars of content |
| `youtubePrivacy` | string | `PUBLIC` | `PUBLIC`, `UNLISTED`, `PRIVATE` |
| `youtubePlaylistId` | string | — | Add to playlist after publishing. Get IDs from `GET /social-media/{id}/youtube-playlists` |
| `youtubeMadeForKids` | boolean | `false` | COPPA compliance flag |
| `youtubeTags` | string[] | `[]` | Video tags |

**Media notes:**
- Shorts: up to 3 minutes (as of Oct 2024), 9:16 or 1:1
- Copyrighted music limits Shorts to 60 seconds
- H.264 video codec with AAC audio recommended

## LinkedIn

| Parameter | Type | Default | Description |
|---|---|---|---|
| `linkedinAttachmentKey` | string | — | S3 key for document post (from `/file/get-signed-upload-urls`). Format: `file/{uuid}.{ext}` |
| `linkedinAttachmentTitle` | string | `Document` | Display title for document |

**Content types:**
- Regular posts: text + images (up to 9) or video (up to 10 min)
- Document posts: PDF, PPTX, DOCX (display as swipeable carousels). Use `linkedinAttachmentKey` instead of `mediaItems`. ≤60MB
- Cannot mix documents with regular media

**Tips:**
- Character limit: 3,000 (under 1,300 performs better)
- Put links in comments, not post body (LinkedIn deprioritizes external links)
- 3-5 hashtags max

## X (Twitter)

| Parameter | Type | Default | Description |
|---|---|---|---|
| `xQuoteTweetUrl` | string | — | URL of tweet to quote. Accepts x.com, twitter.com, mobile.twitter.com |

**Notes:**
- Character limit: 280
- Up to 4 images per post
- Cannot use `xQuoteTweetUrl` and retweet together
- Quoted tweet must be public

## Pinterest

| Parameter | Type | Default | Description |
|---|---|---|---|
| `pinterestBoardId` | string | **required** | Board to pin to. Get IDs from `GET /social-media/{id}/pinterest-boards` |
| `pinterestLink` | string | — | Destination URL when pin is clicked |

**Content parsing:**
- First line of `content` → pin title (max 100 chars)
- Remaining lines → pin description (max 800 chars)

**Media notes:**
- Ideal aspect ratio: 2:3 (1000×1500)
- Carousels: 2-5 static images only (no video in carousels)

## Bluesky

No platform-specific controls.

**Notes:**
- Character limit: 300
- Up to 4 images
- No video support via API
- URLs auto-generate link cards
- No edit after publishing

## Threads

No platform-specific controls.

**Notes:**
- Text + images + video supported
- Carousels: up to 10 images


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "peturgeorgievv",
  "slug": "postfast",
  "displayName": "PostFast",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770897649490,
    "commit": "https://github.com/openclaw/skills/commit/96b4643cc27be5477e6c50695edb12ddc5bf2b4f"
  },
  "history": []
}
```

