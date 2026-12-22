---
name: bearblog
description: Create and manage blog posts on Bear Blog (bearblog.dev). Supports extended Markdown, custom attributes, and browser-based publishing.
metadata: {"clawdbot":{"emoji":"🐻","homepage":"https://bearblog.dev","requires":{"config":["browser.enabled"]}}}
---

# Bear Blog Skill

Create, edit, and manage posts on [Bear Blog](https://bearblog.dev) — a minimal, fast blogging platform.

## Authentication

Bear Blog requires browser-based authentication. Log in once via the browser tool, and cookies will persist.

```
browser action:navigate url:https://bearblog.dev/accounts/login/
```

## Creating a Post

### Step 1: Navigate to the post editor

```
browser action:navigate url:https://bearblog.dev/<subdomain>/dashboard/posts/new/
```


### Step 2: Fill the editor

Bear Blog uses a **plain text header format**.

The editor fields are:
- `div#header_content` (contenteditable): attributes (one per line)
- `textarea#body_content`: Markdown body

**Verified:** use `fill`/`type` on those two fields, then click **Publish** (or **Save as draft**). No `evaluate` needed.

**Header format:**
```
title: Your Post Title
link: custom-slug
published_date: 2026-01-05 14:00
tags: tag1, tag2, tag3
make_discoverable: true
is_page: false
class_name: custom-css-class
meta_description: SEO description for the post
meta_image: https://example.com/image.jpg
lang: en
canonical_url: https://original-source.com/post
alias: alternative-url
```

**Body format:** Standard Markdown with extensions (see below).

The separator `___` (three underscores) is used in templates to separate header from body.

### Step 3: Publish

Click the publish button or submit the form with `publish: true`.

## Post Attributes Reference

| Attribute | Description | Example |
|-----------|-------------|---------|
| `title` | Post title (required) | `title: My Post` |
| `link` | Custom URL slug | `link: my-custom-url` |
| `published_date` | Publication date/time | `published_date: 2026-01-05 14:30` |
| `tags` | Comma-separated tags | `tags: tech, ai, coding` |
| `make_discoverable` | Show in discovery feed | `make_discoverable: true` |
| `is_page` | Static page vs blog post | `is_page: false` |
| `class_name` | Custom CSS class (slugified) | `class_name: featured` |
| `meta_description` | SEO meta description | `meta_description: A post about...` |
| `meta_image` | Open Graph image URL | `meta_image: https://...` |
| `lang` | Language code | `lang: fr` |
| `canonical_url` | Canonical URL for SEO | `canonical_url: https://...` |
| `alias` | Alternative URL path | `alias: old-url` |

## Extended Markdown

Bear Blog uses [Mistune](https://github.com/lepture/mistune) with plugins:

### Text Formatting
- `~~strikethrough~~` → ~~strikethrough~~
- `^superscript^` → superscript
- `~subscript~` → subscript
- `==highlighted==` → highlighted (mark)
- `**bold**` and `*italic*` — standard

### Footnotes
```markdown
Here's a sentence with a footnote.[^1]

[^1]: This is the footnote content.
```

### Task Lists
```markdown
- [x] Completed task
- [ ] Incomplete task
```

### Tables
```markdown
| Header 1 | Header 2 |
|----------|----------|
| Cell 1   | Cell 2   |
```

### Code Blocks
````markdown
```python
def hello():
    print("Hello, world!")
```
````

Syntax highlighting via Pygments (specify language after ```).

### Math (LaTeX)
- Inline: `$E = mc^2$`
- Block: `$$\int_0^\infty e^{-x^2} dx$$`

### Abbreviations
```markdown
*[HTML]: Hypertext Markup Language
The HTML specification is maintained by the W3C.
```

### Admonitions
```markdown
.. note::
   This is a note admonition.

.. warning::
   This is a warning.
```

### Table of Contents
```markdown
.. toc::
```

## Dynamic Variables

Use `{{ variable }}` in your content:

### Blog Variables
- `{{ blog_title }}` — Blog title
- `{{ blog_description }}` — Blog meta description
- `{{ blog_created_date }}` — Blog creation date
- `{{ blog_last_modified }}` — Time since last modification
- `{{ blog_last_posted }}` — Time since last post
- `{{ blog_link }}` — Full blog URL
- `{{ tags }}` — Rendered tag list with links

### Post Variables (in post templates)
- `{{ post_title }}` — Current post title
- `{{ post_description }}` — Post meta description
- `{{ post_published_date }}` — Publication date
- `{{ post_last_modified }}` — Time since modification
- `{{ post_link }}` — Full post URL
- `{{ next_post }}` — Link to next post
- `{{ previous_post }}` — Link to previous post

### Post Listing
```markdown
{{ posts }}
{{ posts limit:5 }}
{{ posts tag:"tech" }}
{{ posts tag:"tech,ai" limit:10 order:asc }}
{{ posts description:True image:True content:True }}
```

Parameters:
- `tag:` — filter by tag(s), comma-separated
- `limit:` — max number of posts
- `order:` — `asc` or `desc` (default: desc)
- `description:True` — show meta descriptions
- `image:True` — show meta images
- `content:True` — show full content (only on pages)

### Email Signup (upgraded blogs only)
```markdown
{{ email-signup }}
{{ email_signup }}
```

## Links

### Standard Links
```markdown
[Link text](https://example.com)
[Link with title](https://example.com "Title text")
```

### Open in New Tab
Prefix URL with `tab:`:
```markdown
[External link](tab:https://example.com)
```

### Heading Anchors
Headings automatically get slugified IDs:
```markdown
## My Section Title
```
Links to: `#my-section-title`

## Typography

Automatic replacements:
- `(c)` → ©
- `(C)` → ©
- `(r)` → ®
- `(R)` → ®
- `(tm)` → ™
- `(TM)` → ™
- `(p)` → ℗
- `(P)` → ℗
- `+-` → ±

## Raw HTML

HTML is supported directly in Markdown:

```html
<div class="custom-class" style="text-align: center;">
  <p>Centered content with custom styling</p>
</div>
```

**Note:** `<script>`, `<object>`, `<embed>`, `<form>` are stripped for free accounts. Iframes are whitelisted (YouTube, Vimeo, Spotify, etc.).

## Whitelisted Iframe Sources

- youtube.com, youtube-nocookie.com
- vimeo.com
- soundcloud.com
- spotify.com
- codepen.io
- google.com (docs, drive, maps)
- bandcamp.com
- apple.com (music embeds)
- archive.org
- And more...

## Dashboard URLs

Replace `<subdomain>` with your blog subdomain:

- **Blog list:** `https://bearblog.dev/dashboard/`
- **Dashboard:** `https://bearblog.dev/<subdomain>/dashboard/`
- **Posts list:** `https://bearblog.dev/<subdomain>/dashboard/posts/`
- **New post:** `https://bearblog.dev/<subdomain>/dashboard/posts/new/`
- **Edit post:** `https://bearblog.dev/<subdomain>/dashboard/posts/<uid>/`
- **Styles:** `https://bearblog.dev/<subdomain>/dashboard/styles/`
- **Navigation:** `https://bearblog.dev/<subdomain>/dashboard/nav/`
- **Analytics:** `https://bearblog.dev/<subdomain>/dashboard/analytics/`
- **Settings:** `https://bearblog.dev/<subdomain>/dashboard/settings/`

## Example: Complete Post

**Header content:**
```
title: Getting Started with AI Assistants
link: ai-assistants-intro
published_date: 2026-01-05 15:00
meta_description: A beginner's guide to working with AI assistants
tags: ai, tutorial, tech
is_page: false
lang: en
```

**Body content:**
```markdown
AI assistants are changing how we work. Here's what you need to know.

## Why AI Assistants?

They help with:
- [x] Writing and editing
- [x] Research and analysis
- [ ] Making coffee (not yet!)

> "The best tool is the one you actually use." — Someone wise

## Getting Started

Check out [OpenAI](tab:https://openai.com) or [Anthropic](tab:https://anthropic.com) for popular options.

---

*What's your experience with AI? Let me know!*

{{ previous_post }} {{ next_post }}
```

## Tips

1. **Preview before publishing** — Use the preview button to check formatting
2. **Use templates** — Set up a post template in dashboard settings for consistent headers
3. **Schedule posts** — Set `published_date` in the future
4. **Draft mode** — Don't click publish to keep as draft
5. **Custom CSS** — Add `class_name` and style in your blog's CSS
6. **SEO** — Always set `meta_description` and `meta_image`

## Troubleshooting

- **Post not showing?** Check `publish` status and `published_date`
- **Tags not working?** Use comma separation, no quotes
- **Styling issues?** Check `class_name` is slugified (lowercase, hyphens)
- **Date format error?** Use `YYYY-MM-DD HH:MM`

## [Additional Markdown]

### examples/browser-api-reference.md

# Bear Blog Browser API Reference

Complete reference for interacting with Bear Blog via Clawdbot's browser tool.

## Prerequisites

1. Browser enabled: `DISPLAY=:99` in `~/.clawdbot/.env`
2. Browser started: `POST http://127.0.0.1:18791/start`
3. Logged in (session persists in cookies)

## Authentication

### Login
```bash
# Navigate to login
POST /navigate {"url": "https://bearblog.dev/accounts/login/"}

# Fill credentials (use snapshot to get refs)
POST /act {"kind": "fill", "fields": [
  {"ref": "emailRef", "type": "text", "value": "email@example.com"}
]}
POST /act {"kind": "fill", "fields": [
  {"ref": "passwordRef", "type": "text", "value": "password"}
]}

# Click submit
POST /act {"kind": "click", "ref": "submitButtonRef"}
```

## Post Operations

### Create Post

Bear Blog uses:
- `div#header_content` (contenteditable) - attributes display & input (ref=e14)
- `input#hidden_header_content` (hidden) - auto-filled on submit by JS
- `textarea#body_content` - post content (ref=e15)

**Good news:** Playwright's `fill` works on `[contenteditable]` elements!
You can create posts using **only `fill`**, no `evaluate` needed.

```bash
# Navigate to new post
POST /navigate {"url": "https://bearblog.dev/<subdomain>/dashboard/posts/new/"}

# Get snapshot to confirm refs (usually e14=header, e15=body, e10=publish)
GET /snapshot

# Fill header (contenteditable div) - newlines work!
POST /act {
  "kind": "fill",
  "fields": [{"ref": "e14", "type": "text", "value": "title: My Post\nlink: my-slug\ntags: tag1, tag2\nmake_discoverable: true"}]
}

# Fill body (textarea)
POST /act {
  "kind": "fill",
  "fields": [{"ref": "e15", "type": "text", "value": "# Content\n\nMarkdown here..."}]
}

# Publish (the Publish button is a submit button)
POST /act {"kind": "click", "ref": "e10"}
```

### Edit Post

```bash
# Navigate to edit page
POST /navigate {"url": "https://bearblog.dev/<subdomain>/dashboard/posts/<uid>/"}

# Read current content
POST /act {
  "kind": "evaluate",
  "fn": "() => ({
    header: document.getElementById('header_content').innerText,
    body: document.getElementById('body_content').value
  })"
}

# Update content
POST /act {
  "kind": "evaluate",
  "fn": "() => {
    document.getElementById('body_content').value = 'Updated content...';
    return 'updated';
  }"
}

# Save (click Publish)
POST /act {
  "kind": "evaluate",
  "fn": "() => { document.getElementById('publish-button').click(); return 'saved'; }"
}
```

### List Posts

```bash
# Navigate to posts list
POST /navigate {"url": "https://bearblog.dev/<subdomain>/dashboard/posts/"}

# Get all posts
POST /act {
  "kind": "evaluate",
  "fn": "() => Array.from(document.querySelectorAll('a'))
    .filter(a => a.href.includes('/dashboard/posts/') && a.href.length > 45)
    .map(a => ({title: a.innerText, href: a.href}))"
}
```

### Delete Post

```bash
# Navigate to post edit page
POST /navigate {"url": "https://bearblog.dev/<subdomain>/dashboard/posts/<uid>/"}

# Override confirm and click delete
POST /act {
  "kind": "evaluate",
  "fn": "() => {
    window.confirm = () => true;
    const btn = Array.from(document.querySelectorAll('button'))
      .find(b => b.innerText.toLowerCase() === 'delete');
    if (btn) { btn.click(); return 'deleted'; }
    return 'not found';
  }"
}
```

### Save as Draft

```bash
POST /act {
  "kind": "evaluate",
  "fn": "() => { document.getElementById('save-button').click(); return 'saved as draft'; }"
}
```

### Unpublish

```bash
# Find and click Unpublish button (only visible on published posts)
POST /act {
  "kind": "evaluate",
  "fn": "() => {
    const btn = Array.from(document.querySelectorAll('button'))
      .find(b => b.innerText.toLowerCase().includes('unpublish'));
    if (btn) { btn.click(); return 'unpublished'; }
    return 'not found';
  }"
}
```

## Header Attributes Reference

```
title: Post Title
link: custom-slug
alias: old-url-redirect
canonical_url: https://original-source.com/post
published_date: 2026-01-05 15:30
is_page: false
meta_description: SEO description
meta_image: https://example.com/image.jpg
lang: en
tags: tag1, tag2, tag3
make_discoverable: true
```

## Tips

1. **Use `fill` for everything**: Playwright supports `fill` on `[contenteditable]` - no `evaluate` needed!
2. **Newlines work**: `fill` handles `\n` correctly in both contenteditable and textarea
3. **Check refs after navigation**: Refs like e14, e15 are usually stable but verify with `GET /snapshot`
4. **Confirmation dialogs**: Override `window.confirm` before clicking Delete (requires `evaluate`)
5. **Screenshots**: Use `POST /screenshot` to debug visual state
6. **Cache issues**: Browser may cache 404s - use `location.reload(true)` if needed

## Common Issues

- **Attributes not saving**: Make sure you're filling the contenteditable div (e14), not a hidden field
- **Delete not working**: Must override `window.confirm` via `evaluate`
- **Login loop**: Check cookies are persisting (browser profile)
- **404 on subdomain URLs**: Use bearblog.dev/<subdomain>/dashboard/... format
- **404 after publish**: Browser cache - wait a moment or hard refresh

### examples/daily-post-template.md

# Daily Post Template

Example header and body for a daily blog post.

## Header Content

```
title: Journal du {DATE}
link: journal-{DATE}
published_date: {DATE} 09:00
tags: journal, daily
make_discoverable: true
is_page: false
meta_description: Réflexions et notes du {DATE}
lang: fr
```

## Body Content

```markdown
Aujourd'hui...

## Ce que j'ai appris

- Point 1
- Point 2

## Ce que j'ai fait

- [x] Tâche accomplie
- [ ] Tâche en cours

## Réflexions

> Une citation ou pensée du jour

---

*À demain !* 🐐

{{ previous_post }}
```

## Usage Notes

Replace `{DATE}` with the actual date in YYYY-MM-DD format.

### examples/post-workflow.md

# Bear Blog Post Workflow

Step-by-step workflow for creating a post using Clawdbot's browser tool.

## Prerequisites

1. Browser tool enabled in config
2. Logged into Bear Blog (session cookies persist)

## Workflow

### 1. Check Login Status

```
browser action:navigate url:https://bearblog.dev/dashboard/
browser action:snapshot
```

If not logged in, you'll see the login page.

### 2. Login (if needed)

```
browser action:navigate url:https://bearblog.dev/accounts/login/
browser action:type selector:"input[name='login']" text:"your@email.com"
browser action:type selector:"input[name='password']" text:"yourpassword"
browser action:click selector:"button[type='submit']"
```

### 3. Navigate to New Post

```
browser action:navigate url:https://bearblog.dev/<subdomain>/dashboard/posts/new/
browser action:snapshot
```

### 4. Fill Attributes (header)

Fill the `div#header_content` editor:

```
browser action:fill selector:"#header_content" text:"title: My Post Title
link: my-post-slug
tags: example, test
make_discoverable: false"
```

### 5. Fill Body

Fill the `textarea#body_content`:

```
browser action:type selector:"#body_content" text:"# Hello World

This is my post content.

## Section 1

Some text here.

---

*Thanks for reading!*"
```

### 6. Preview (optional)

```
browser action:click selector:"#preview-button"
browser action:snapshot
```

### 7. Publish

```
browser action:click selector:"#publish-button"
browser action:snapshot
```

## Notes

- The exact selectors may vary; use `browser action:snapshot` to inspect the page
- For drafts, skip the publish step
- The session persists between browser actions


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "azade-c",
  "slug": "bearblog",
  "displayName": "Bearblog",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770040612215,
    "commit": "https://github.com/clawdbot/skills/commit/e4337b557749ef653bcdca8d0013fc8b0941f51f"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1767628816496,
      "commit": "https://github.com/clawdbot/skills/commit/60aa9bb8ceb7cc053a13587655f0cd611a00b050"
    }
  ]
}
```

