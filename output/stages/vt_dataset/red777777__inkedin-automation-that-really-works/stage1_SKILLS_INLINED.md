---
name: linkedin-automation
description: LinkedIn automation — post (with image upload), comment (with @mentions), edit/delete comments, repost, read feed, analytics, like monitoring, engagement tracking, and content calendar with approval workflow. Uses Playwright with persistent browser profile. Use for any LinkedIn task including content strategy, scheduled publishing, engagement analysis, and audience growth.
---

# LinkedIn Automation

> **Author:** Community Contributors
>
> ⚠️ **DISCLAIMER — PERSONAL USE ONLY**
> This skill is provided for **personal, non-commercial use only**. It automates your own LinkedIn account for personal productivity and engagement. Do NOT use this skill for spam, mass outreach, scraping other users' data, or any commercial automation service. Use responsibly and in accordance with [LinkedIn's User Agreement](https://www.linkedin.com/legal/user-agreement). The author assumes no liability for misuse or account restrictions.

Automate LinkedIn interactions via headless Playwright browser with a persistent session.

## Prerequisites

- Python 3.10+ with Playwright installed (`pip install playwright && playwright install chromium`)
- A logged-in LinkedIn browser session (persistent Chromium profile)
- Adjust paths in `scripts/lib/browser.py` to match your setup

## Commands

```bash
CLI={baseDir}/scripts/linkedin.py

# Check if session is valid
python3 $CLI check-session

# Read feed
python3 $CLI feed --count 5

# Create a post (text only)
python3 $CLI post --text "Hello world"

# Create a post with image (handles LinkedIn's image editor modal automatically)
python3 $CLI post --text "Hello world" --image /path/to/image.png

# Comment on a post (supports @Mentions — see below)
python3 $CLI comment --url "https://linkedin.com/feed/update/..." --text "Great insight @Betina Weiler!"

# Edit a comment (match by text fragment)
python3 $CLI edit-comment --url "https://..." --match "old text" --text "new text"

# Delete a comment
python3 $CLI delete-comment --url "https://..." --match "text to identify"

# Repost with thoughts
python3 $CLI repost --url "https://..." --thoughts "My take..."

# Engagement analytics for recent posts
python3 $CLI analytics --count 10

# Profile-level stats (followers, views)
python3 $CLI profile-stats

# Monitor your likes for new ones (for comment suggestions)
python3 $CLI scan-likes --count 15

# Scrape someone's activity
python3 $CLI activity --profile-url "https://linkedin.com/in/someone/" --count 5
```

All commands output JSON. Enable debug logging: `LINKEDIN_DEBUG=1`.

## @Mentions

Comments support `@FirstName LastName` syntax. The skill:
1. Types `@FirstName` → waits for typeahead dropdown
2. Progressively types last name letter by letter if needed
3. Clicks the match only if first+last name both match
4. Falls back to plain text if person not found (returns `mention_failed` warning)

Check `mentions` in the JSON result to see if mentions succeeded.

## Like Monitor

The `scan-likes` command checks your recent likes/reactions activity and returns any **new likes since the last check**. State is persisted to avoid duplicate alerts. Ideal for cron/heartbeat integration:

```
# In HEARTBEAT.md or cron job:
python3 $CLI scan-likes → if new likes found → suggest comment for each
```

## ⚠️ Golden Rule

**NEVER post, comment, repost, edit, or delete anything without EXPLICIT user approval.**

Always show the user exactly what will be posted and get a clear "yes" before executing. Read-only actions (feed, analytics, check-session, scan-likes) are safe to run freely.

## Content Calendar (Scheduled Publishing)

Full approval-based publishing workflow with auto-posting. See **[references/content-calendar.md](references/content-calendar.md)** for setup.

- **Webhook** (`scripts/cc-webhook.py`): Receives approve/edit/skip from a frontend UI
- **Auto-apply**: Simple edits (`"old text -> new text"`) applied instantly by webhook
- **Agent processing**: Complex edits flagged for AI-powered text rewriting
- **Auto-post**: Approved posts past their scheduled time are posted automatically via cron
- **Image strategy**: Real photos + AI-generated story overlays (not stock photos)

```bash
# Start the webhook (or install as systemd service)
python3 scripts/cc-webhook.py

# Env vars for config:
# CC_DATA_FILE=/path/to/cc-data.json
# CC_ACTIONS_FILE=/path/to/actions.json
# CC_WEBHOOK_PORT=8401
```

## Content Strategy & Engagement

- **[references/content-strategy.md](references/content-strategy.md)** — Hook formulas, post structure, posting times, hashtag strategy, 4-1-1 rule
- **[references/engagement.md](references/engagement.md)** — Algorithm signals, comment quality formula, rate limits, weekly routine
- **[references/dom-patterns.md](references/dom-patterns.md)** — Known LinkedIn DOM patterns for troubleshooting
- **[references/content-calendar.md](references/content-calendar.md)** — Content calendar setup, data format, webhook API

## Rate Limits

| Action | Daily Max | Weekly Max |
|--------|----------|-----------|
| Posts | 2–3 | 10–15 |
| Comments | 20–30 | — |
| Likes | 100 | — |
| Connection requests | 30 | 100 |

## Setup

1. Install dependencies: `pip install playwright && playwright install chromium`
2. Configure browser profile path in `scripts/lib/browser.py` (or set `LINKEDIN_BROWSER_PROFILE` env var)
3. Log in to LinkedIn manually once (the session persists)
4. Run `python3 scripts/linkedin.py check-session` to verify
5. **Learn your voice:** Run `python3 scripts/linkedin.py learn-profile` — this scans your recent posts and comments to learn your tone, topics, language, and style. The agent uses this profile when suggesting comments/posts so they sound like **you**, not like a generic bot.

## Voice & Style

On first setup, `learn-profile` analyzes your content and saves a style profile (`~/.linkedin-style.json`) containing:
- **Language** (de/en/mixed)
- **Tone** (casual / professional / professional-friendly)
- **Emoji usage** (heavy / moderate / minimal)
- **Top hashtags** you use
- **Sample posts and comments** for voice reference

The agent should ALWAYS read this profile (`get-style`) before drafting any comment or post suggestion. Never impose a foreign voice — match the user's natural style.

## Post Age Warning

**CRITICAL:** Before suggesting a comment on any post, check how old the post is:
- **< 2 weeks:** Safe to comment
- **> 2 weeks:** Warn the user explicitly ("⚠️ This post is X weeks old — commenting on old posts can look like bot behavior. Still want to?")
- **> 1 month:** Strongly discourage unless there's a specific reason

Commenting on old posts makes it look like you're mining someone's history with a bot. Always flag post age.

## Troubleshooting

- **Session expired**: Log in again via browser profile
- **Selectors broken**: LinkedIn updates UI frequently — check `references/dom-patterns.md` and update `scripts/lib/selectors.py`
- **Debug screenshots**: Saved to `/tmp/linkedin_debug_*.png` on failure

## [Additional Markdown]

### references/content-calendar.md

# Content Calendar Integration

Schedule and auto-publish LinkedIn posts via an approval workflow.

## Architecture

```
Content Calendar (HTML) → Webhook (Python) → cc-data.json → Agent → LinkedIn Post
```

1. **Frontend** (`content-calendar.html`): LinkedIn-style preview with Approve/Edit/Skip buttons
2. **Webhook** (`cc-webhook.py`): Receives actions, updates `cc-data.json`, flags edits for agent
3. **Agent Cron**: Every 5 min, checks for pending edits and approved posts past schedule
4. **LinkedIn Skill**: Posts via Playwright automation

## Data Format (`cc-data.json`)

```json
{
  "posts": {
    "w1-1b": {
      "day": "Tue Feb 4",
      "type": "post",
      "status": "draft|ready|approved|edit-requested|posted",
      "title": "Post Title",
      "text": "Full post text...",
      "tags": ["#VibeCoding", "#AI"],
      "image": "overlay-image.png",
      "scheduledTime": "2026-02-04T09:00:00+01:00",
      "scheduledLabel": "Tue 4 Feb · 09:00",
      "editNotes": []
    }
  }
}
```

## Status Flow

```
draft → ready → approved → posted
         ↑        ↓
         └── edit-requested
```

## Webhook Endpoints

- `POST /api/actions` — Receive approve/edit/skip from frontend
- `PUT /api/actions` — Agent updates post content (text, status, image)
- `GET /api/actions` — Get action log
- `GET /data` — Get current cc-data.json

## Edit Processing

Simple edits (`"old text -> new text"`) are auto-applied by the webhook.
Complex natural-language edits are flagged for agent processing via a pending file.

## Auto-Posting

When a post has `status: "approved"` and `scheduledTime` is in the past:
```bash
cd {skill_dir} && python3 scripts/linkedin.py post --text "..." --image /path/to/image.png
```

Then update status to `"posted"` via PUT.

## Image Strategy

Posts use **real photos with AI-generated story overlays** (via Gemini nano-banana-pro-preview or similar):
- Base: Real portrait photo of the author
- Overlay: Screens, data visualizations, text related to the post topic
- Result: Professional, authentic look — not stock photos, not pure AI faces

## Webhook Setup

```bash
# Install as systemd service
sudo cp cc-webhook.service /etc/systemd/system/
sudo systemctl enable --now cc-webhook

# Nginx proxy (optional)
location /api/actions {
    proxy_pass http://127.0.0.1:8401;
}
```

### references/content-strategy.md

# LinkedIn Content Strategy

## Hook Mastery

First line is everything — LinkedIn truncates after ~140 chars.

**Strong hooks:**
- "I got fired yesterday." (shock)
- "Stop doing [common practice]." (contrarian)
- "The best advice I ignored for 5 years:" (curiosity)
- "Unpopular opinion:" (debate trigger)
- Direct statement + emoji for pattern interrupt

**Weak hooks (avoid):**
- "I'm excited to announce..."
- "Happy to share..."
- "Check out this article..."

## Post Structure

```
Hook line (grab attention)

Short paragraph (context)

• Bullet point 1
• Bullet point 2
• Bullet point 3

One-liner insight

Call to action or question
```

**Character counts:**
- Ideal post: 1,200–1,500 characters
- Max before "see more": ~140 characters
- Max total: 3,000 characters

## Best Posting Times (CET/CEST)

| Region | Best Times | Best Days |
|--------|-----------|-----------|
| DACH | 07:00–09:00 | Di–Do |
| US East | 13:00–15:00 | Di–Do |
| US West | 16:00–18:00 | Di–Do |
| Global | 08:00–09:00 CET | Di–Mi |

Rule: Post when your audience starts their workday.

## Content Pillars

Pick 3–4 and rotate:

1. **Educational** — Tips, how-tos, frameworks
2. **Personal Stories** — Failures, lessons, wins
3. **Industry Insights** — Trends, analysis, predictions (AI, digital transformation)
4. **Engagement Posts** — Questions, polls, debates

Example rotation:
- Monday: Educational
- Wednesday: Personal Story
- Friday: Engagement/Question

## The 4-1-1 Rule

For every 6 posts:
- 4 educational/value posts
- 1 soft promotion (case study, achievement)
- 1 hard promotion (product, service, hiring)

## Hashtag Strategy

- Use 3–5 hashtags at END of post
- Mix reach levels:
  - 1 broad (#leadership, #ai — 10M+ followers)
  - 2 medium (#digitaltransformation, #aistrategy — 1M)
  - 1–2 niche (#creditrisk, #fintechleadership — 50K)

## Post Formats That Perform

| Format | Engagement | Best For |
|--------|-----------|----------|
| Carousel/PDF | Very high | Frameworks, step-by-step |
| Poll | High | Quick engagement boost |
| Text-only | High | Stories, opinions |
| Image + text | Medium-high | Visual concepts |
| Link posts | Low | Driving traffic (algorithm deprioritizes) |
| Video | Variable | Personal brand, tutorials |

## Engagement Multipliers

- **Reply to every comment** within 1 hour = 2x reach
- **Tag 1–2 people** only if genuinely relevant
- **First comment strategy**: Add context/link in your own first comment
- **Cross-promote**: Share to Twitter/X, repurpose top posts

### references/dom-patterns.md

# LinkedIn DOM Patterns Reference

Known DOM patterns as of 2024/2025. LinkedIn frequently changes these — update when selectors break.

## Feed Items
- `[data-view-name="feed-full-update"]` — primary feed item wrapper
- `.feed-shared-update-v2` — alternative feed item class
- `[data-urn*="activity"]` — items with activity URN

## Post Text
- `.feed-shared-update-v2__description` — post description
- `.update-components-text` — text component
- `.break-words span[dir="ltr"]` — text spans

## Author
- `.update-components-actor__name span[aria-hidden="true"]` — author display name
- `.update-components-actor__title span` — fallback
- `a.update-components-actor__meta-link span` — meta link

## Post URL
- `a[href*="/feed/update/"]` — direct feed update links
- `a[href*="activity"]` — activity links

## Comment Box
- `[data-placeholder*="Kommentar"]` — German placeholder
- `[data-placeholder*="comment"]` — English placeholder
- `.comments-comment-texteditor [role="textbox"]` — role-based
- `.comments-comment-box [role="textbox"]` — box variant
- `.comments-comment-texteditor .ql-editor` — Quill editor
- `.comments-comment-texteditor [contenteditable="true"]` — contenteditable

## Submit Button (Comment)
- `button.comments-comment-box__submit-button` — class-based
- `button[aria-label*="Posten"]` — German aria
- `button[aria-label*="Post"]` — English aria
- `button[aria-label*="Absenden"]` — German "send"
- `button[class*="submit"]` — generic fallback
- Text content: "posten", "post", "absenden"

## Start Post Button
- `button.share-box-feed-entry__trigger` — feed trigger
- `button[aria-label*="Beitrag"]` — German
- `button[aria-label*="Start a post"]` — English

## Post Submit (Modal)
- `button.share-actions__primary-action` — primary action
- `.share-actions button[aria-label*="Posten"]` — German
- `.share-actions button[aria-label*="Post"]` — English

## Comment Menu (3-dot)
- `button[aria-label*="Weitere Aktionen"]` — German "More actions"
- `button[aria-label*="More actions"]` — English
- `button[aria-label*="Optionen"]` — German "Options"
- Small buttons with SVG icons (< 50px width) near comment text

## Menu Items
- `[role="menuitem"]` — standard menu items
- `[role="option"]` — option items
- Text matches: "Löschen"/"Delete", "Bearbeiten"/"Edit"

## Repost Button
- `button[aria-label*="Repost"]` — English
- `button[aria-label*="Erneut"]` — German "again"
- `button[aria-label*="teilen"]` — German "share"

## Mention/Autocomplete Dropdown
- `[role="option"]` — dropdown items
- `[role="listbox"] li` — listbox items
- `[class*="mention"] li` — mention-specific
- `[class*="typeahead"] li` — typeahead suggestions

## Confirm Dialogs
- Buttons with text "Löschen"/"Delete"/"Ja" in modal dialogs
- Usually standard `<button>` elements

### references/engagement.md

# LinkedIn Engagement Guide

## Algorithm Signals (ranked by weight)

1. **Comments** — weighted ~10x more than likes
2. **Dwell time** — how long people read your post
3. **Saves** — signals high value content
4. **Early engagement** — first 60 min is critical
5. **Replies to comments** — keeps post in feeds longer
6. **Shares** — lower weight than comments

## Comment Strategy

### Quality Comment Formula

```
[Acknowledgment] + [Your perspective/experience] + [Question or extension]
```

**Examples:**

> "This resonates. In my experience, [related insight]. Have you found [question]?"

> "Interesting take. I'd push back slightly on [point] because [reason]. What do you think about [alternative]?"

> "Went through something similar. The game-changer for me was [insight]."

### Comment Timing
- **Golden hour**: Comment within 60 min of posting
- **Sweet spot targets**: Posts with 5–50 comments (not viral yet, not dead)
- **Engage up**: Comment on people 1–2 levels above you

### What NOT to comment
- "Great post!" (bot behavior)
- Generic emoji-only reactions
- Copy-paste templates
- Self-promotional plugs

## Connection Growth

### Warm Outreach Template
```
Hey [Name],

Loved your post about [topic] — especially [specific point].

I'm [brief intro] and we share interest in [overlap].

Would love to connect and follow your content.

[Your name]
```

### Connection Limits
- 100 requests/week (safe)
- 200/week (LinkedIn warning zone)
- 300+/week (restriction risk)
- Space: 20–30/day max

## Rate Limits (Stay Under)

| Action | Daily Max | Weekly Max |
|--------|----------|-----------|
| Posts | 2–3 | 10–15 |
| Comments | 20–30 | — |
| Likes | 100 | — |
| Connection requests | 30 | 100 |
| Profile views | Natural pace | — |
| InMails | 25 | — |

## Weekly Engagement Routine

| Day | Activity | Time |
|-----|----------|------|
| Daily | 15–20 comments on feed | 30 min |
| Daily | Reply to all comments on own posts | 15 min |
| Mon/Wed/Fri | Post content | 15 min |
| Tue/Thu | Send connection requests | 15 min |
| Sunday | Review analytics, plan week | 30 min |

Total: ~1 hour/day for serious growth.

## Metrics to Track

**Weekly:**
- Impressions (reach)
- Engagement rate (engagement / impressions)
- Profile views
- Follower growth

**Monthly:**
- Top performing posts (themes, formats)
- Best posting times for YOUR audience
- DM conversations started
- Connection acceptance rate


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "red777777",
  "slug": "inkedin-automation-that-really-works",
  "displayName": "Linkedin - automation",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770196667094,
    "commit": "https://github.com/clawdbot/skills/commit/3eff9db38bbb6373f2cec029ef7898ad752d890a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769967543883,
      "commit": "https://github.com/clawdbot/skills/commit/cb9541986c5b045f74662cecf11de75876ee84f0"
    }
  ]
}
```

### scripts/cc-webhook.py

```python
#!/usr/bin/env python3
"""Content Calendar webhook — receives approve/edit/skip actions, updates cc-data.json.
Deploy as systemd service. Configure paths via env vars or edit defaults below."""
import json, os, re
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime

# Configure these for your setup
ACTIONS_FILE = os.environ.get("CC_ACTIONS_FILE", os.path.expanduser("~/clawd/content-calendar-actions.json"))
DATA_FILE = os.environ.get("CC_DATA_FILE", "/var/www/preview/cc-data.json")
WAKE_FILE = os.environ.get("CC_WAKE_FILE", os.path.expanduser("~/clawd/content-calendar-pending.json"))
PORT = int(os.environ.get("CC_WEBHOOK_PORT", "8401"))

def load_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except:
        return [] if 'actions' in path else {"posts": {}}

def save_json(path, data):
    with open(path, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

class Handler(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')

    def do_OPTIONS(self):
        self.send_response(200)
        self._cors()
        self.end_headers()

    def do_GET(self):
        if self.path.startswith('/data'):
            data = load_json(DATA_FILE)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self._cors()
            self.end_headers()
            self.wfile.write(json.dumps(data, ensure_ascii=False).encode())
        else:
            actions = load_json(ACTIONS_FILE)
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self._cors()
            self.end_headers()
            self.wfile.write(json.dumps(actions, ensure_ascii=False).encode())

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length).decode()
        try:
            data = json.loads(body)
        except:
            self.send_response(400)
            self.end_headers()
            return

        data['received_at'] = datetime.now().isoformat()

        # Log to actions file
        actions = load_json(ACTIONS_FILE)
        actions.append(data)
        save_json(ACTIONS_FILE, actions)

        # Update cc-data.json based on action type
        cc_data = load_json(DATA_FILE)
        post_id = data.get('postId')
        action_type = data.get('type')
        applied = False

        if post_id and post_id in cc_data.get('posts', {}):
            post = cc_data['posts'][post_id]

            if action_type == 'status':
                post['status'] = data.get('status', post.get('status'))

            elif action_type == 'edit':
                note = data.get('note', '')
                # Auto-apply simple "X -> Y" edits
                if '->' in note:
                    parts = note.split('->', 1)
                    old_text = parts[0].strip().rstrip(':').strip()
                    new_text = parts[1].strip()
                    if old_text and new_text and old_text in post.get('text', ''):
                        post['text'] = post['text'].replace(old_text, new_text)
                        post['status'] = 'ready'
                        applied = True

                if not applied:
                    # Complex edit — flag for agent processing
                    post['status'] = 'edit-requested'
                    if 'editNotes' not in post:
                        post['editNotes'] = []
                    post['editNotes'].append({
                        'note': note,
                        'timestamp': data.get('timestamp', datetime.now().isoformat())
                    })
                    try:
                        with open(WAKE_FILE, 'w') as wf:
                            json.dump({
                                'type': 'edit', 'postId': post_id,
                                'note': note, 'timestamp': datetime.now().isoformat()
                            }, wf)
                    except:
                        pass

            save_json(DATA_FILE, cc_data)

        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self._cors()
        self.end_headers()
        self.wfile.write(json.dumps({"ok": True, "auto_applied": applied}).encode())

    def do_PUT(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length).decode()
        try:
            data = json.loads(body)
        except:
            self.send_response(400)
            self.end_headers()
            return

        cc_data = load_json(DATA_FILE)
        post_id = data.get('postId')

        if post_id and post_id in cc_data.get('posts', {}):
            post = cc_data['posts'][post_id]
            for key in ['text', 'title', 'image', 'status', 'tags', 'subtitle']:
                if key in data:
                    post[key] = data[key]
            save_json(DATA_FILE, cc_data)

        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self._cors()
        self.end_headers()
        self.wfile.write(json.dumps({"ok": True}).encode())

    def log_message(self, format, *args):
        pass

if __name__ == '__main__':
    server = HTTPServer(('127.0.0.1', PORT), Handler)
    print(f"CC webhook listening on :{PORT}")
    server.serve_forever()
```

### scripts/lib/__init__.py

```python
# LinkedIn automation library
```

### scripts/lib/actions.py

```python
#!/usr/bin/env python3
"""High-level LinkedIn actions with error handling and retry logic."""
import re, time, json, logging, os
from datetime import datetime

from .browser import browser_session, is_logged_in
from . import selectors

# Pattern: @FirstName LastName (2+ word names supported)
MENTION_RE = re.compile(r'@([A-Z\u00C0-\u024F][a-z\u00C0-\u024F]+(?:\s+[A-Z\u00C0-\u024F][a-z\u00C0-\u024F]+)+)')

log = logging.getLogger("linkedin.actions")


def _debug_screenshot(page, name="error"):
    """Save a debug screenshot on failure."""
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"/tmp/linkedin_debug_{name}_{ts}.png"
    try:
        page.screenshot(path=path)
        return path
    except Exception:
        return None


def _result(success=True, **kwargs):
    return {"success": success, **kwargs}


def _error(msg, screenshot=None):
    r = {"success": False, "error": msg}
    if screenshot:
        r["debug_screenshot"] = screenshot
    return r


def _require_login(page):
    """Check login, raise if not logged in."""
    if not is_logged_in(page):
        raise RuntimeError("Not logged in to LinkedIn")


def _type_with_mentions(page, textbox, text, typing_delay=40):
    """Type text into a textbox, handling @Mentions via the typeahead dropdown.

    Splits text on @Mention patterns, types plain segments normally,
    and uses selectors.insert_mention() for each mention.

    Returns list of mention results.
    """
    mention_results = []
    # Split text into segments: alternating plain text and mention names
    parts = MENTION_RE.split(text)
    # parts is: [before_1, name_1, between_1_2, name_2, ..., after_last]
    # Even indices = plain text, odd indices = captured mention names

    for i, part in enumerate(parts):
        if not part:
            continue
        if i % 2 == 0:
            # Plain text segment — type line by line
            lines = part.split('\n')
            for j, line in enumerate(lines):
                if line:
                    textbox.type(line, delay=typing_delay)
                if j < len(lines) - 1:
                    textbox.press('Enter')
            time.sleep(0.3)
        else:
            # Mention name — use the typeahead flow
            result = selectors.insert_mention(page, textbox, part)
            mention_results.append(result)
            log.info(f"Mention '{part}': {result}")

    return mention_results


def create_post(text, image_path=None):
    """Create a new LinkedIn post."""
    with browser_session() as (ctx, page):
        _require_login(page)
        try:
            btn = selectors.find_start_post_button(page)
            btn.click()
            time.sleep(2)

            editor = selectors.find_post_editor(page)
            editor.click()
            time.sleep(0.5)
            _type_with_mentions(page, editor, text, typing_delay=30)
            time.sleep(1)

            if image_path and os.path.exists(image_path):
                try:
                    page.click('[aria-label="Add media"], [aria-label*="Medien"]', timeout=5000)
                    time.sleep(1)
                    page.set_input_files('input[type="file"]', image_path)
                    time.sleep(3)
                    # LinkedIn may show an image editor modal — click "Weiter"/"Next"/"Done" to proceed
                    time.sleep(2)
                    for selector in [
                        'button:has-text("Weiter")',
                        'button:has-text("Next")',
                        'button:has-text("Done")',
                        'button:has-text("Fertig")',
                        'button[aria-label*="Weiter"]',
                        'button[aria-label*="Next"]',
                        '[data-test-modal-close-btn]',
                    ]:
                        try:
                            loc = page.locator(selector).first
                            if loc.is_visible(timeout=2000):
                                loc.click()
                                time.sleep(2)
                                log.info(f"Clicked image editor button: {selector}")
                                break
                        except Exception:
                            continue
                except Exception as e:
                    log.warning(f"Image upload failed: {e}")

            submit = selectors.find_post_submit_button(page)
            # Handle both locator and coords dict (JS fallback)
            if isinstance(submit, dict) and 'x' in submit:
                page.mouse.click(submit['x'], submit['y'])
            else:
                submit.click()
            time.sleep(3)
            return _result(action="post")

        except Exception as e:
            ss = _debug_screenshot(page, "post")
            return _error(str(e), ss)


def comment_on_post(post_url, comment_text):
    """Comment on a specific LinkedIn post."""
    with browser_session() as (ctx, page):
        _require_login(page)
        try:
            page.goto(post_url, wait_until="domcontentloaded", timeout=30000)
            time.sleep(3)

            # Click comment button to open comment area
            try:
                comment_btn = page.locator('button[aria-label*="Comment"], button[aria-label*="Kommentar"]').first
                comment_btn.click()
                time.sleep(2)
            except Exception:
                pass  # Comment box may already be visible

            box = selectors.find_comment_box(page)
            box.click()
            time.sleep(0.5)

            mention_results = _type_with_mentions(page, box, comment_text)
            time.sleep(1)

            selectors.find_submit_button(page)
            time.sleep(3)
            return _result(action="comment", url=post_url, mentions=mention_results)

        except Exception as e:
            ss = _debug_screenshot(page, "comment")
            return _error(str(e), ss)


def delete_comment(post_url, match_text):
    """Delete a comment on a post identified by text fragment."""
    with browser_session() as (ctx, page):
        _require_login(page)
        try:
            page.goto(post_url, wait_until="domcontentloaded", timeout=30000)
            time.sleep(3)

            # Expand comments
            try:
                page.locator('button[aria-label*="Comment"], button[aria-label*="Kommentar"]').first.click()
                time.sleep(2)
            except Exception:
                pass

            # Scroll to load comments
            page.evaluate("window.scrollBy(0, 500)")
            time.sleep(2)

            # Find and click the comment's menu
            selectors.find_comment_menu_button(page, match_text)
            time.sleep(1)

            # Click delete
            selectors.find_menu_option(page, ["Löschen", "Delete", "Kommentar löschen"])
            time.sleep(2)

            # Confirm delete dialog
            try:
                selectors.find_menu_option(page, ["Löschen", "Delete", "Ja"])
            except Exception:
                pass
            time.sleep(2)
            return _result(action="delete_comment", url=post_url, matched=match_text)

        except Exception as e:
            ss = _debug_screenshot(page, "delete_comment")
            return _error(str(e), ss)


def edit_comment(post_url, match_text, new_text):
    """Edit a comment on a post identified by text fragment."""
    with browser_session() as (ctx, page):
        _require_login(page)
        try:
            page.goto(post_url, wait_until="domcontentloaded", timeout=30000)
            time.sleep(3)

            try:
                page.locator('button[aria-label*="Comment"], button[aria-label*="Kommentar"]').first.click()
                time.sleep(2)
            except Exception:
                pass

            page.evaluate("window.scrollBy(0, 500)")
            time.sleep(2)

            selectors.find_comment_menu_button(page, match_text)
            time.sleep(1)

            selectors.find_menu_option(page, ["Bearbeiten", "Edit", "Kommentar bearbeiten"])
            time.sleep(2)

            # Clear existing text and type new
            box = selectors.find_comment_box(page)
            box.click()
            time.sleep(0.5)
            # Select all and delete
            page.keyboard.press("Control+a")
            time.sleep(0.3)
            page.keyboard.press("Delete")
            time.sleep(0.5)
            _type_with_mentions(page, box, new_text, typing_delay=35)
            time.sleep(1)

            # Save/submit edit
            selectors.find_submit_button(page)
            time.sleep(3)
            return _result(action="edit_comment", url=post_url, matched=match_text)

        except Exception as e:
            ss = _debug_screenshot(page, "edit_comment")
            return _error(str(e), ss)


def repost_with_thoughts(post_url, thoughts):
    """Repost a LinkedIn post with commentary."""
    with browser_session() as (ctx, page):
        _require_login(page)
        try:
            page.goto(post_url, wait_until="domcontentloaded", timeout=30000)
            time.sleep(3)

            btn = selectors.find_repost_button(page)
            btn.click()
            time.sleep(2)

            # Click "Repost with your thoughts"
            selectors.find_menu_option(page, [
                "Repost with your thoughts",
                "Mit eigenem Kommentar reposten",
                "Mit eigenen Gedanken reposten",
            ])
            time.sleep(2)

            editor = selectors.find_post_editor(page)
            editor.click()
            time.sleep(0.5)
            _type_with_mentions(page, editor, thoughts, typing_delay=30)
            time.sleep(1)

            submit = selectors.find_post_submit_button(page)
            submit.click()
            time.sleep(3)
            return _result(action="repost", url=post_url)

        except Exception as e:
            ss = _debug_screenshot(page, "repost")
            return _error(str(e), ss)
```

### scripts/lib/analytics.py

```python
#!/usr/bin/env python3
"""LinkedIn analytics — extract engagement stats from recent posts."""
import time, json, logging

from .browser import browser_session, is_logged_in

log = logging.getLogger("linkedin.analytics")


def get_post_analytics(count=10):
    """Scrape engagement stats from your recent LinkedIn posts.
    
    Returns list of posts with impressions, likes, comments, reposts.
    """
    with browser_session() as (ctx, page):
        if not is_logged_in(page):
            return {"success": False, "error": "Not logged in"}

        # Navigate to own post activity
        # First get our profile slug
        page.goto("https://www.linkedin.com/feed/", wait_until="domcontentloaded", timeout=30000)
        time.sleep(3)

        profile_slug = page.evaluate("""() => {
            const links = document.querySelectorAll('a[href*="/in/"]');
            for (const l of links) {
                const h = l.getAttribute('href');
                if (h && h.includes('/in/') && !h.includes('miniProfile')) {
                    const match = h.match(/\\/in\\/([^/?]+)/);
                    return match ? match[1] : null;
                }
            }
            return null;
        }""")

        if not profile_slug:
            return {"success": False, "error": "Could not determine profile slug"}

        page.goto(f"https://www.linkedin.com/in/{profile_slug}/recent-activity/all/",
                  wait_until="domcontentloaded", timeout=30000)
        time.sleep(5)

        # Scroll to load more posts
        for _ in range(min(count // 3, 5)):
            page.evaluate("window.scrollBy(0, 2000)")
            time.sleep(2)

        # Extract post data
        posts = page.evaluate(f"""() => {{
            const items = document.querySelectorAll('[data-view-name="feed-full-update"]');
            const results = [];
            const limit = {count};

            for (let i = 0; i < Math.min(items.length, limit); i++) {{
                const item = items[i];
                const post = {{}};

                // Post text (first 200 chars)
                try {{
                    const textEl = item.querySelector('.feed-shared-update-v2__description, [class*="update-components-text"], span[dir="ltr"]');
                    post.text = textEl ? textEl.innerText.substring(0, 200).trim() : '';
                }} catch(e) {{ post.text = ''; }}

                // Reactions count
                try {{
                    const reactEl = item.querySelector('[class*="social-details-social-counts__reactions-count"], button[aria-label*="Reaktion"], span[class*="reactions-count"]');
                    post.reactions = reactEl ? parseInt(reactEl.innerText.replace(/\\D/g, '')) || 0 : 0;
                }} catch(e) {{ post.reactions = 0; }}

                // Comments count
                try {{
                    const commentEl = item.querySelector('button[aria-label*="Kommentar"], button[aria-label*="comment"]');
                    const label = commentEl ? commentEl.getAttribute('aria-label') || '' : '';
                    const match = label.match(/(\\d+)/);
                    post.comments = match ? parseInt(match[1]) : 0;
                }} catch(e) {{ post.comments = 0; }}

                // Reposts count
                try {{
                    const repostEl = item.querySelector('button[aria-label*="Repost"], button[aria-label*="Erneut"]');
                    const label = repostEl ? repostEl.getAttribute('aria-label') || '' : '';
                    const match = label.match(/(\\d+)/);
                    post.reposts = match ? parseInt(match[1]) : 0;
                }} catch(e) {{ post.reposts = 0; }}

                // Timestamp
                try {{
                    const timeEl = item.querySelector('time, [class*="actor__sub-description"] span');
                    post.time = timeEl ? timeEl.innerText.trim() : '';
                }} catch(e) {{ post.time = ''; }}

                post.engagement = post.reactions + post.comments * 3 + post.reposts * 2;
                results.push(post);
            }}
            return results;
        }}""")

        # Summary stats
        total_reactions = sum(p.get("reactions", 0) for p in posts)
        total_comments = sum(p.get("comments", 0) for p in posts)
        total_reposts = sum(p.get("reposts", 0) for p in posts)
        avg_engagement = sum(p.get("engagement", 0) for p in posts) / max(len(posts), 1)

        # Sort by engagement to find top posts
        top_posts = sorted(posts, key=lambda p: p.get("engagement", 0), reverse=True)[:3]

        return {
            "success": True,
            "profile": profile_slug,
            "post_count": len(posts),
            "summary": {
                "total_reactions": total_reactions,
                "total_comments": total_comments,
                "total_reposts": total_reposts,
                "avg_engagement_score": round(avg_engagement, 1),
            },
            "top_posts": top_posts,
            "all_posts": posts,
        }


def get_profile_stats():
    """Get profile-level stats (followers, views)."""
    with browser_session() as (ctx, page):
        if not is_logged_in(page):
            return {"success": False, "error": "Not logged in"}

        page.goto("https://www.linkedin.com/dashboard/", wait_until="domcontentloaded", timeout=30000)
        time.sleep(4)

        stats = page.evaluate("""() => {
            const result = {};
            const cards = document.querySelectorAll('[class*="analytics-card"], [class*="dashboard-card"], .pv-recent-activity-section');
            for (const card of cards) {
                const text = card.innerText || '';
                // Profile views
                if (text.includes('Profilbesuche') || text.includes('Profile viewers') || text.includes('profile views')) {
                    const match = text.match(/(\\d[\\d.,]*)/);
                    if (match) result.profile_views = match[1];
                }
                // Post impressions
                if (text.includes('Impressionen') || text.includes('impressions')) {
                    const match = text.match(/(\\d[\\d.,]*)/);
                    if (match) result.impressions = match[1];
                }
                // Search appearances
                if (text.includes('Suchauftritte') || text.includes('search appearances')) {
                    const match = text.match(/(\\d[\\d.,]*)/);
                    if (match) result.search_appearances = match[1];
                }
            }
            
            // Follower count
            const followerEls = document.querySelectorAll('*');
            for (const el of followerEls) {
                if (el.children.length === 0 && el.textContent.match(/\\d+.*Follower/)) {
                    const match = el.textContent.match(/(\\d[\\d.,]*)/);
                    if (match) result.followers = match[1];
                    break;
                }
            }
            return result;
        }""")

        return {"success": True, **stats}
```

### scripts/lib/browser.py

```python
#!/usr/bin/env python3
"""Browser lifecycle management for LinkedIn automation."""
import sys, time, json, os
from pathlib import Path
from contextlib import contextmanager

# If using a venv, ensure Playwright is importable
VENV_PW = os.environ.get("LINKEDIN_VENV_PACKAGES", "")
if os.path.isdir(VENV_PW) and VENV_PW not in sys.path:
    sys.path.insert(0, VENV_PW)

from playwright.sync_api import sync_playwright

# Configure via env vars or defaults
PROFILE_DIR = os.environ.get("LINKEDIN_BROWSER_PROFILE", os.path.expanduser("~/.linkedin-browser"))
HEADLESS = True
VIEWPORT = {"width": 1280, "height": 900}
LOCALE = "de-DE"
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"


def get_browser(headless=None):
    """Launch browser with persistent LinkedIn session. Returns (pw, context)."""
    if headless is None:
        headless = HEADLESS
    pw = sync_playwright().start()
    ctx = pw.chromium.launch_persistent_context(
        PROFILE_DIR,
        headless=headless,
        args=["--no-sandbox", "--disable-blink-features=AutomationControlled"],
        user_agent=USER_AGENT,
        viewport=VIEWPORT,
        locale=LOCALE,
    )
    return pw, ctx


@contextmanager
def browser_session(headless=None):
    """Context manager for browser lifecycle. Yields (context, page)."""
    pw, ctx = get_browser(headless)
    page = ctx.new_page()
    try:
        yield ctx, page
    finally:
        ctx.close()
        pw.stop()


def is_logged_in(page):
    """Check if we're logged into LinkedIn. Navigates to feed."""
    page.goto("https://www.linkedin.com/feed/", wait_until="domcontentloaded", timeout=30000)
    time.sleep(3)
    url = page.url
    if "/login" in url or "/checkpoint" in url or "authwall" in url:
        return False
    try:
        page.wait_for_selector('[data-view-name="feed-full-update"]', timeout=8000)
        return True
    except Exception:
        return "feed" in url and "/login" not in url


def check_session():
    """Check session validity. Returns JSON result."""
    with browser_session() as (ctx, page):
        logged_in = is_logged_in(page)
        profile_name = ""
        if logged_in:
            try:
                el = page.locator('.feed-identity-module__actor-meta a').first
                profile_name = el.inner_text(timeout=3000).strip()
            except Exception:
                pass
        return {"success": True, "logged_in": logged_in, "profile": profile_name, "url": page.url}
```

### scripts/lib/feed.py

```python
#!/usr/bin/env python3
"""LinkedIn feed reading and scanning."""
import time, logging

from .browser import browser_session, is_logged_in
from . import selectors

log = logging.getLogger("linkedin.feed")

# JS extraction runs inside the browser — resilient to class name changes
EXTRACT_POST_JS = """el => {
    // Author: first <strong> inside a profile link
    const links = el.querySelectorAll('a[href*="/in/"]');
    let author = '';
    for (const l of links) {
        const strong = l.querySelector('strong');
        if (strong) { author = strong.innerText.trim(); break; }
    }

    // Text: find the main content span (longest meaningful text block, skip header)
    let text = '';
    // Try span[dir=ltr] first (common LinkedIn pattern)
    const spans = el.querySelectorAll('span[dir="ltr"]');
    for (const s of spans) {
        const t = s.innerText ? s.innerText.trim() : '';
        if (t.length > text.length && t.length > 20) text = t;
    }
    // Fallback to any text container
    if (!text) {
        const blocks = el.querySelectorAll('p, div');
        for (const b of blocks) {
            const t = b.innerText ? b.innerText.trim() : '';
            if (t.length > text.length && t.length > 20 && t.length < 3000) text = t;
        }
    }

    // URL: activity/update link
    let url = '';
    const actLink = el.querySelector('a[href*="/feed/update/"]');
    if (actLink) url = actLink.href;
    if (!url) {
        const actLink2 = el.querySelector('a[href*="activity"]');
        if (actLink2 && actLink2.href.includes('linkedin.com')) url = actLink2.href;
    }

    return {author, text: text.substring(0, 500), url};
}"""


def read_feed(count=10):
    """Read the LinkedIn feed and return post summaries."""
    with browser_session() as (ctx, page):
        if not is_logged_in(page):
            return {"success": False, "error": "Not logged in"}

        posts = []
        try:
            # Scroll to load posts
            for _ in range(min(3, max(1, count // 3))):
                page.evaluate("window.scrollBy(0, 1000)")
                time.sleep(1.5)

            items = selectors.find_feed_items(page)

            for item in items[:count]:
                try:
                    data = item.evaluate(EXTRACT_POST_JS)
                    if data.get("author") or (data.get("text") and len(data["text"]) > 20):
                        posts.append({
                            "author": data.get("author", "").strip(),
                            "text": data.get("text", "").strip(),
                            "url": data.get("url", ""),
                        })
                except Exception:
                    continue

            return {"success": True, "posts": posts, "count": len(posts)}

        except Exception as e:
            return {"success": False, "error": str(e)}
```

### scripts/lib/like_monitor.py

```python
#!/usr/bin/env python3
"""Monitor Andreas' LinkedIn likes and return new ones since last check."""
import time, json, logging, os

from .browser import browser_session, is_logged_in

log = logging.getLogger("linkedin.like_monitor")

STATE_FILE = os.environ.get("LINKEDIN_LIKES_STATE", os.path.expanduser("~/.linkedin-likes-state.json"))


def _load_state():
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"seen_likes": []}


def _save_state(state):
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def scan_recent_likes(max_items=15):
    """Scan the user's recent reactions/likes activity page.
    
    Returns: {new_likes: [...], all_likes: [...]}
    Each like: {author, text, url, time}
    """
    with browser_session() as (ctx, page):
        if not is_logged_in(page):
            return {"success": False, "error": "Not logged in"}
        
        # Get profile slug
        page.goto("https://www.linkedin.com/feed/", wait_until="domcontentloaded", timeout=30000)
        time.sleep(3)
        slug = page.evaluate("""() => {
            const links = document.querySelectorAll('a[href*="/in/"]');
            for (const l of links) {
                const h = l.getAttribute('href');
                if (h && h.includes('/in/') && !h.includes('miniProfile')) {
                    const m = h.match(/\\/in\\/([^/?]+)/);
                    return m ? m[1] : null;
                }
            }
            return null;
        }""")
        
        if not slug:
            return {"success": False, "error": "Could not find profile slug"}
        
        # Go to reactions activity page
        page.goto(f"https://www.linkedin.com/in/{slug}/recent-activity/reactions/",
                  wait_until="domcontentloaded", timeout=30000)
        time.sleep(5)
        
        # Scroll a bit
        for _ in range(2):
            page.evaluate("window.scrollBy(0, 1500)")
            time.sleep(2)
        
        # Extract liked posts
        # The reactions page format is:
        # "Nummer des Feedbeitrags X"
        # "Andreas Kulpa gefällt das" / "Andreas Kulpa gefällt Xs Kommentar"
        # "Author Name"  (repeated twice — display name)
        # "   • 2." (connection degree)
        # "Job Title" (repeated)
        # "Time •"
        likes = page.evaluate(f"""() => {{
            const items = document.querySelectorAll('[data-view-name="feed-full-update"]');
            const results = [];
            const limit = {max_items};
            
            for (let i = 0; i < Math.min(items.length, limit); i++) {{
                const item = items[i];
                const text = item.innerText || '';
                const lines = text.split('\\n').map(l => l.trim()).filter(l => l);
                
                let author = '';
                let postText = '';
                let postTime = '';
                let foundGefaellt = false;
                
                for (let j = 0; j < Math.min(lines.length, 20); j++) {{
                    const line = lines[j];
                    
                    // Skip metadata lines
                    if (line.startsWith('Nummer des')) continue;
                    if (line.includes('gefällt')) {{ foundGefaellt = true; continue; }}
                    if (!foundGefaellt) continue;
                    
                    // Skip UI elements
                    if (line === 'Folgen' || line.includes('Zur Website')) continue;
                    if (line.match(/^• \\d/) || line.match(/^(Premium|Verifiziert)/) || line.includes('Follower')) continue;
                    if (line.includes('Alle Mitglieder')) continue;
                    
                    // Time line
                    const timeMatch = line.match(/^(\\d+ (?:Tag|Std|Min|Woche|Monat|Sek).*?)(?:\\s*•|$)/);
                    if (timeMatch) {{ postTime = timeMatch[1].trim(); continue; }}
                    if (line.match(/^vor \\d+/)) continue; // "vor 2 Tagen" duplicate
                    if (line === 'Jetzt') {{ postTime = 'Jetzt'; continue; }}
                    
                    // Author: first name-like line (3-50 chars, not a title)
                    if (!author && line.length >= 3 && line.length < 50 && !line.includes('|') && !line.includes('@')) {{
                        author = line;
                        continue;
                    }}
                    // Skip duplicate author name
                    if (line === author) continue;
                    
                    // Post text: first substantial line after author
                    if (author && !postText && line.length > 30 && !line.includes('Head of') && !line.includes('CEO') && !line.includes('Founder')) {{
                        postText = line.substring(0, 300);
                        break;
                    }}
                }}
                
                if (author && author !== 'Andreas Kulpa') {{
                    const link = item.querySelector('a[href*="activity"]');
                    const url = link ? link.getAttribute('href') : '';
                    
                    results.push({{
                        author,
                        text: postText,
                        time: postTime,
                        url: url.startsWith('/') ? 'https://www.linkedin.com' + url : url
                    }});
                }}
            }}
            return results;
        }}""")
        
        # Compare with state to find NEW likes
        state = _load_state()
        seen = set(state.get("seen_likes", []))
        
        new_likes = []
        for like in likes:
            key = like["author"] + ":" + like["text"][:50]
            if key not in seen:
                new_likes.append(like)
                seen.add(key)
        
        # Update state
        # Keep only last 100 entries to prevent bloat
        state["seen_likes"] = list(seen)[-100:]
        state["last_check"] = int(time.time())
        _save_state(state)
        
        return {
            "success": True,
            "new_likes": new_likes,
            "total_scanned": len(likes),
            "new_count": len(new_likes),
        }
```

### scripts/lib/profile.py

```python
#!/usr/bin/env python3
"""LinkedIn profile and activity page scraping."""
import time, logging

from .browser import browser_session, is_logged_in

log = logging.getLogger("linkedin.profile")


def scrape_activity(profile_url, count=10):
    """Scrape recent activity/posts from a LinkedIn profile."""
    with browser_session() as (ctx, page):
        if not is_logged_in(page):
            return {"success": False, "error": "Not logged in"}

        try:
            # Ensure we hit the activity page
            activity_url = profile_url.rstrip("/")
            if "/recent-activity" not in activity_url:
                activity_url += "/recent-activity/all/"

            page.goto(activity_url, wait_until="domcontentloaded", timeout=30000)
            time.sleep(4)

            posts = []
            for _ in range(max(3, count // 2)):
                page.evaluate("window.scrollBy(0, 1500)")
                time.sleep(2)

            items = page.locator('[data-view-name="feed-full-update"], .feed-shared-update-v2').all()

            for item in items[:count]:
                try:
                    text = ""
                    url = ""
                    for sel in ['.break-words span[dir="ltr"]', '.update-components-text', '.feed-shared-update-v2__description']:
                        try:
                            text = item.locator(sel).first.inner_text(timeout=2000).strip()[:500]
                            if text:
                                break
                        except Exception:
                            continue

                    try:
                        href = item.locator('a[href*="/feed/update/"], a[href*="activity"]').first.get_attribute("href", timeout=2000)
                        if href:
                            url = href if href.startswith("http") else "https://www.linkedin.com" + href
                    except Exception:
                        pass

                    if text:
                        posts.append({"text": text, "url": url})
                except Exception:
                    continue

            return {"success": True, "posts": posts, "count": len(posts), "profile_url": profile_url}

        except Exception as e:
            return {"success": False, "error": str(e)}
```

### scripts/lib/selectors.py

```python
#!/usr/bin/env python3
"""Resilient selector engine for LinkedIn DOM elements.

Each 'intent' (e.g. find_comment_box) tries multiple selector strategies
in order and logs which one succeeded.
"""
import time, logging

log = logging.getLogger("linkedin.selectors")


class SelectorFailed(Exception):
    """All selector strategies exhausted."""
    pass


def _try_strategies(page, strategies, timeout=10000, label="element"):
    """Try a list of (name, selector) pairs. Returns first matching locator."""
    for name, selector in strategies:
        try:
            loc = page.locator(selector).first
            loc.wait_for(state="visible", timeout=timeout // len(strategies))
            log.debug(f"[{label}] Strategy '{name}' succeeded: {selector}")
            return loc
        except Exception:
            continue
    raise SelectorFailed(f"Could not find {label} after trying {len(strategies)} strategies")


def _try_js_strategies(page, js_fns, timeout=10, label="element"):
    """Try JS-based strategies with polling. Each fn returns element or null."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        for name, js in js_fns:
            result = page.evaluate(js)
            if result:
                log.debug(f"[{label}] JS strategy '{name}' succeeded")
                return result
        time.sleep(0.5)
    raise SelectorFailed(f"Could not find {label} via JS after {timeout}s")


def find_comment_box(page, timeout=10000):
    """Find the comment text input box."""
    strategies = [
        ("placeholder-de", '[data-placeholder*="Kommentar"]'),
        ("placeholder-en", '[data-placeholder*="comment"]'),
        ("role-textbox-comments", '.comments-comment-texteditor [role="textbox"]'),
        ("role-textbox-box", '.comments-comment-box [role="textbox"]'),
        ("ql-editor", '.comments-comment-texteditor .ql-editor'),
        ("contenteditable", '.comments-comment-texteditor [contenteditable="true"]'),
        ("role-textbox-last", '[role="textbox"]'),
    ]
    return _try_strategies(page, strategies, timeout=timeout, label="comment_box")


def find_submit_button(page, timeout=8000):
    """Find the comment submit/post button."""
    strategies = [
        ("class-submit", 'button.comments-comment-box__submit-button'),
        ("aria-posten", 'button[aria-label*="Posten"]'),
        ("aria-post", 'button[aria-label*="Post"]'),
        ("aria-submit", 'button[aria-label*="Submit"]'),
        ("aria-absenden", 'button[aria-label*="Absenden"]'),
        ("aria-kommentar-posten", 'button[aria-label*="Kommentar posten"]'),
    ]
    try:
        return _try_strategies(page, strategies, timeout=timeout, label="submit_button")
    except SelectorFailed:
        # JS fallback: find by text content
        page.evaluate("""() => {
            const btns = document.querySelectorAll('button');
            for (const btn of btns) {
                const t = btn.textContent.trim().toLowerCase();
                if (t === 'posten' || t === 'post' || t === 'absenden') {
                    btn.click(); return true;
                }
            }
            const sub = document.querySelector('button[class*="submit"]');
            if (sub) { sub.click(); return true; }
            return false;
        }""")
        return None  # Already clicked via JS


def find_post_editor(page, timeout=10000):
    """Find the main post creation editor textbox."""
    strategies = [
        ("placeholder-de-moechten", '[data-placeholder*="möchten"]'),
        ("placeholder-en", '[data-placeholder="What do you want to talk about?"]'),
        ("placeholder-de-alt", '[data-placeholder*="möchtest du"]'),
        ("share-creation-editor", '.share-creation-state__text-editor'),
        ("share-textbox", '.share-creation-state__text-editor [role="textbox"]'),
        ("ql-editor", '.ql-editor[contenteditable="true"]'),
    ]
    return _try_strategies(page, strategies, timeout=timeout, label="post_editor")


def find_start_post_button(page, timeout=10000):
    """Find the 'Start a post' trigger on the feed."""
    strategies = [
        ("class-trigger", 'button.share-box-feed-entry__trigger'),
        ("share-box-top-bar", '.share-box-feed-entry__top-bar'),
        ("placeholder-beitrag", '[placeholder*="Beitrag"]'),
        ("text-beitrag-beginnen", ':text("Beitrag beginnen")'),
        ("text-start-post", ':text("Start a post")'),
    ]
    return _try_strategies(page, strategies, timeout=timeout, label="start_post")


def find_post_submit_button(page, timeout=8000):
    """Find the post submit button in the post creation modal."""
    strategies = [
        ("class-primary", 'button.share-actions__primary-action'),
        ("share-actions-posten", '.share-actions button:has-text("Posten")'),
        ("share-actions-post", '.share-actions button:has-text("Post")'),
    ]
    return _try_strategies(page, strategies, timeout=timeout, label="post_submit")


def find_comment_menu_button(page, comment_text_fragment, timeout=10):
    """Find the 3-dot menu button for a specific comment (identified by text fragment)."""
    js_fns = [
        ("walk-up-aria", f"""() => {{
            const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
            while (walker.nextNode()) {{
                if (walker.currentNode.textContent.includes({repr(comment_text_fragment)})) {{
                    let el = walker.currentNode.parentElement;
                    for (let i = 0; i < 20; i++) {{
                        if (!el) break;
                        const btn = el.querySelector('button[aria-label*="Weitere Aktionen"], button[aria-label*="More actions"], button[aria-label*="Optionen"]');
                        if (btn) {{ btn.scrollIntoView({{block: "center"}}); btn.click(); return true; }}
                        el = el.parentElement;
                    }}
                }}
            }}
            return false;
        }}"""),
        ("walk-up-dots", f"""() => {{
            const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
            while (walker.nextNode()) {{
                if (walker.currentNode.textContent.includes({repr(comment_text_fragment)})) {{
                    let el = walker.currentNode.parentElement;
                    for (let i = 0; i < 20; i++) {{
                        if (!el) break;
                        const btns = el.querySelectorAll('button');
                        for (const b of btns) {{
                            const svg = b.querySelector('svg');
                            if (svg && b.offsetWidth < 50) {{ b.scrollIntoView({{block: "center"}}); b.click(); return true; }}
                        }}
                        el = el.parentElement;
                    }}
                }}
            }}
            return false;
        }}"""),
    ]
    return _try_js_strategies(page, js_fns, timeout=timeout, label="comment_menu")


def find_menu_option(page, option_texts, timeout=8):
    """Find and click a menu option by text (tries multiple labels).
    option_texts: list of strings like ['Löschen', 'Delete', 'Kommentar löschen']
    """
    text_checks = " || ".join(f't === {repr(t.lower())}' for t in option_texts)
    js_fns = [
        ("menuitem", f"""() => {{
            const items = document.querySelectorAll('[role="menuitem"], [role="option"]');
            for (const item of items) {{
                const t = item.textContent.trim().toLowerCase();
                if ({text_checks}) {{ item.click(); return true; }}
            }}
            return false;
        }}"""),
        ("any-element", f"""() => {{
            const items = document.querySelectorAll('span, div, button, li');
            for (const item of items) {{
                const t = item.textContent.trim().toLowerCase();
                if ({text_checks}) {{ item.click(); return true; }}
            }}
            return false;
        }}"""),
    ]
    return _try_js_strategies(page, js_fns, timeout=timeout, label="menu_option")


def find_repost_button(page, timeout=10000):
    """Find the repost button on a post."""
    strategies = [
        ("aria-repost", 'button[aria-label*="Repost"]'),
        ("aria-erneut", 'button[aria-label*="Erneut"]'),
        ("aria-teilen", 'button[aria-label*="teilen"]'),
    ]
    return _try_strategies(page, strategies, timeout=timeout, label="repost_button")


def find_feed_items(page):
    """Find all feed items on the current page."""
    strategies = [
        ("data-view", '[data-view-name="feed-full-update"]'),
        ("feed-update", '.feed-shared-update-v2'),
        ("update-comp", '[data-urn*="activity"]'),
    ]
    for name, selector in strategies:
        items = page.locator(selector).all()
        if items:
            log.debug(f"[feed_items] Strategy '{name}' found {len(items)} items")
            return items
    return []


def click_confirmed(page, locator_or_selector, verify_fn=None, timeout=5000, retries=2):
    """Click an element and optionally verify a state change.
    verify_fn: callable(page) -> bool, called after click to confirm state changed.
    """
    for attempt in range(retries + 1):
        try:
            if isinstance(locator_or_selector, str):
                loc = page.locator(locator_or_selector).first
            else:
                loc = locator_or_selector
            loc.click(timeout=timeout)
            if verify_fn is None:
                return True
            time.sleep(1)
            if verify_fn(page):
                return True
        except Exception:
            if attempt == retries:
                raise
        time.sleep(1)
    return False


TYPEAHEAD_SELECTORS = [
    '[role="listbox"]',
    '.mentions-typeahead',
    'ul.typeahead-results',
    '.basic-typeahead__triggered-content',
    '[class*="typeahead"]',
    '[class*="mention"][class*="dropdown"]',
    '[class*="mention"][class*="list"]',
]


def _wait_for_typeahead(page, timeout_ms=4000):
    """Wait for the mention/typeahead dropdown to appear. Returns True if found."""
    combined = ", ".join(TYPEAHEAD_SELECTORS)
    try:
        page.wait_for_selector(combined, state="visible", timeout=timeout_ms)
        log.debug("[typeahead] Dropdown appeared via combined selector")
        return True
    except Exception:
        pass
    # Fallback: check each individually (some may be dynamic)
    for sel in TYPEAHEAD_SELECTORS:
        try:
            page.wait_for_selector(sel, state="visible", timeout=500)
            log.debug(f"[typeahead] Dropdown appeared via fallback: {sel}")
            return True
        except Exception:
            continue
    return False


def _click_typeahead_match(page, full_name):
    """Find and click the matching person in the typeahead dropdown.
    full_name: e.g. 'Betina Weiler' — matches if dropdown item contains both parts.
    Returns True if clicked successfully.
    """
    parts = [p.strip().lower() for p in full_name.split() if p.strip()]
    # Build a JS check: item text must contain ALL name parts
    checks = " && ".join(f"t.includes({repr(p)})" for p in parts)

    js = f"""() => {{
        // First find the typeahead/dropdown container to scope our search
        const dropdownSelectors = [
            '[role="listbox"]',
            '[class*="typeahead"][class*="content"]',
            '[class*="typeahead"][class*="result"]',
            '[class*="mention"][class*="dropdown"]',
            '[class*="mention"][class*="list"]',
            '[class*="basic-typeahead"]',
        ];
        
        // Strategy 1: Search within a found dropdown container
        for (const dropSel of dropdownSelectors) {{
            const dropdown = document.querySelector(dropSel);
            if (dropdown && dropdown.offsetHeight > 0) {{
                const items = dropdown.querySelectorAll('li, [role="option"], div[id]');
                for (const item of items) {{
                    const t = (item.textContent || '').toLowerCase();
                    if ({checks}) {{
                        item.scrollIntoView({{block: 'center'}});
                        item.click();
                        return {{clicked: true, strategy: 'scoped:' + dropSel, text: item.textContent.trim().substring(0, 80)}};
                    }}
                }}
            }}
        }}
        
        // Strategy 2: role=option anywhere (these are specifically dropdown items)
        const options = document.querySelectorAll('[role="option"]');
        for (const item of options) {{
            const t = (item.textContent || '').toLowerCase();
            if ({checks}) {{
                item.scrollIntoView({{block: 'center'}});
                item.click();
                return {{clicked: true, strategy: '[role=option]', text: item.textContent.trim().substring(0, 80)}};
            }}
        }}
        
        return {{clicked: false}};
    }}"""
    result = page.evaluate(js)
    if result.get("clicked"):
        log.debug(f"[typeahead] Clicked match: {result.get('text')} via {result.get('strategy')}")
        return True
    return False


def _verify_mention_inserted(page):
    """Check if a mention chip/token was inserted (typeahead should be gone)."""
    # Check typeahead is gone
    combined = ", ".join(TYPEAHEAD_SELECTORS)
    try:
        page.wait_for_selector(combined, state="hidden", timeout=2000)
    except Exception:
        pass  # May already be hidden

    # Check for mention chip in the editor
    has_chip = page.evaluate("""() => {
        // LinkedIn wraps mentions in special elements
        const chips = document.querySelectorAll(
            '[data-entity-type="MINI_PROFILE"], ' +
            '[class*="mention"][contenteditable="false"], ' +
            'a[data-attribute-index], ' +
            '.ql-mention, ' +
            '[data-mention-id], ' +
            'span[data-id][contenteditable="false"]'
        );
        return chips.length > 0;
    }""")
    return has_chip


def _backspace_text(page, count):
    """Press Backspace N times to erase typed text."""
    for _ in range(count):
        page.keyboard.press("Backspace")
        time.sleep(0.05)


def insert_mention(page, textbox, full_name, max_retries=2):
    """Insert an @mention by triggering the typeahead dropdown and selecting the person.

    Args:
        page: Playwright page
        textbox: The textbox locator (must already be focused/clicked)
        full_name: Full name to mention, e.g. 'Betina Weiler'
        max_retries: Number of retry attempts if dropdown doesn't appear

    Returns:
        dict with {success: bool, method: str, ...}
    """
    first_name = full_name.split()[0]
    trigger_text = f"@{first_name}"

    for attempt in range(max_retries + 1):
        log.debug(f"[mention] Attempt {attempt + 1}: typing '{trigger_text}'")

        # Step 1: Type @ + first name slowly
        textbox.type(trigger_text, delay=100)
        time.sleep(0.5)

        # Step 2: Wait for typeahead dropdown
        dropdown_appeared = _wait_for_typeahead(page, timeout_ms=4000)

        if not dropdown_appeared:
            log.debug(f"[mention] Dropdown didn't appear on attempt {attempt + 1}")
            if attempt < max_retries:
                _backspace_text(page, len(trigger_text))
                time.sleep(1)
                continue
            else:
                log.warning(f"[mention] All retries exhausted, typing as plain text")
                remaining = full_name[len(first_name):]
                if remaining:
                    textbox.type(remaining, delay=50)
                return {"success": False, "method": "plain_text",
                        "reason": "typeahead never appeared"}

        # Step 3: Check if person is already visible with just first name
        time.sleep(0.5)
        clicked = _click_typeahead_match(page, full_name)

        if not clicked and len(full_name.split()) > 1:
            # Step 3b: Progressively type last name, letter by letter
            last_name = " ".join(full_name.split()[1:])
            log.debug(f"[mention] Not found with first name, typing last name progressively: '{last_name}'")
            textbox.type(" ", delay=50)
            time.sleep(0.5)

            for i, char in enumerate(last_name):
                textbox.type(char, delay=100)
                time.sleep(1.0)  # Let dropdown update

                # Re-check dropdown after each letter
                if not _wait_for_typeahead(page, timeout_ms=1500):
                    log.debug(f"[mention] Dropdown disappeared after typing '{last_name[:i+1]}'")
                    continue

                clicked = _click_typeahead_match(page, full_name)
                if clicked:
                    log.info(f"[mention] Found after typing '{last_name[:i+1]}' of last name")
                    break

        if not clicked:
            log.debug(f"[mention] No matching item for '{full_name}' in dropdown after progressive typing")
            # Backspace everything and type as plain text
            typed_total = len(trigger_text) + 1 + len(last_name) if len(full_name.split()) > 1 else len(trigger_text)
            _backspace_text(page, typed_total)
            time.sleep(0.3)
            page.keyboard.press("Escape")
            time.sleep(0.3)
            textbox.type(full_name, delay=30)
            return {"success": False, "method": "plain_text",
                    "reason": f"no match for '{full_name}' in typeahead",
                    "mention_failed": full_name}

        # Step 4: Verify mention chip was inserted
        time.sleep(0.8)
        chip_found = _verify_mention_inserted(page)
        log.debug(f"[mention] Chip verification: {chip_found}")

        # Add a trailing space after the mention
        textbox.press("End")
        time.sleep(0.1)
        textbox.type(" ", delay=50)

        return {"success": True, "method": "typeahead_chip" if chip_found else "typeahead_click",
                "name": full_name, "attempt": attempt + 1}

    # Should not reach here
    return {"success": False, "method": "unknown", "reason": "exhausted retries"}


def find_article_title_field(page, timeout=10000):
    """Find the article title input field."""
    strategies = [
        ("placeholder-titel", '[placeholder="Titel"]'),
        ("placeholder-title", '[placeholder="Title"]'),
        ("h1-contenteditable", 'h1[contenteditable="true"]'),
        ("article-title", '.article-editor__title [contenteditable="true"]'),
    ]
    return _try_strategies(page, strategies, timeout=timeout, label="article_title")


def find_article_body_field(page, timeout=10000):
    """Find the article body editor field."""
    strategies = [
        ("placeholder-text-de", '[data-placeholder*="Text hier ein"]'),
        ("placeholder-story", '[data-placeholder*="story"]'),
        ("article-content", '.article-editor__content [contenteditable="true"]'),
        ("prosemirror", '.ProseMirror[contenteditable="true"]'),
    ]
    try:
        return _try_strategies(page, strategies, timeout=timeout, label="article_body")
    except SelectorFailed:
        # JS fallback: find the second contenteditable (first is title)
        result = page.evaluate("""() => {
            const ces = document.querySelectorAll('[contenteditable="true"]');
            // Skip title (usually first or has h1-like styling)
            for (let i = 0; i < ces.length; i++) {
                const el = ces[i];
                // Body is usually larger and not h1
                if (el.tagName !== 'H1' && el.offsetHeight > 100) {
                    return {found: true, index: i};
                }
            }
            // Fallback: just return second contenteditable
            if (ces.length >= 2) {
                return {found: true, index: 1};
            }
            return {found: false};
        }""")
        if result.get("found"):
            log.debug(f"[article_body] JS fallback found at index {result['index']}")
            return page.locator('[contenteditable="true"]').nth(result['index'])
        raise SelectorFailed("Could not find article body editor")


def find_article_next_button(page, timeout=8000):
    """Find the 'Weiter'/'Next' button in article editor."""
    strategies = [
        ("text-weiter", 'button:has-text("Weiter")'),
        ("text-next", 'button:has-text("Next")'),
        ("aria-weiter", 'button[aria-label*="Weiter"]'),
    ]
    return _try_strategies(page, strategies, timeout=timeout, label="article_next")


def find_article_publish_button(page, timeout=8000):
    """Find the 'Veröffentlichen'/'Publish' button for articles."""
    strategies = [
        ("text-veroeffentlichen", 'button:has-text("Veröffentlichen")'),
        ("text-publish", 'button:has-text("Publish")'),
        ("aria-publish", 'button[aria-label*="Publish"]'),
    ]
    return _try_strategies(page, strategies, timeout=timeout, label="article_publish")


def click_by_coords(page, coords, wait_after=1.0):
    """Click at coordinates returned by JS fallback strategies."""
    if isinstance(coords, dict) and 'x' in coords and 'y' in coords:
        page.mouse.click(coords['x'], coords['y'])
        time.sleep(wait_after)
        return True
    return False
```

### scripts/lib/style_learner.py

```python
#!/usr/bin/env python3
"""Learn the user's LinkedIn voice: tone, topics, and style from their recent posts."""
import time, json, logging, os

from .browser import browser_session, is_logged_in

log = logging.getLogger("linkedin.style_learner")

STYLE_FILE = os.environ.get("LINKEDIN_STYLE_FILE", os.path.expanduser("~/.linkedin-style.json"))


def _load_style():
    try:
        with open(STYLE_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def _save_style(style):
    os.makedirs(os.path.dirname(STYLE_FILE) if os.path.dirname(STYLE_FILE) else ".", exist_ok=True)
    with open(STYLE_FILE, "w") as f:
        json.dump(style, f, ensure_ascii=False, indent=2)


def get_style():
    """Return the learned style profile, or None if not yet learned."""
    return _load_style()


def learn_profile(post_count=15):
    """Scan the user's recent LinkedIn posts and comments to learn their voice.
    
    Extracts:
    - Topics they write about
    - Tone/style patterns (formal vs casual, emoji usage, language)
    - Typical post length and structure
    - Hashtags they use
    - Language (de/en/mixed)
    
    Returns the style profile dict and saves it to STYLE_FILE.
    """
    with browser_session() as (ctx, page):
        if not is_logged_in(page):
            return {"success": False, "error": "Not logged in"}
        
        # Get profile slug
        page.goto("https://www.linkedin.com/feed/", wait_until="domcontentloaded", timeout=30000)
        time.sleep(3)
        
        profile_info = page.evaluate("""() => {
            const links = document.querySelectorAll('a[href*="/in/"]');
            let slug = null;
            for (const l of links) {
                const h = l.getAttribute('href');
                if (h && h.includes('/in/') && !h.includes('miniProfile')) {
                    const m = h.match(/\\/in\\/([^/?]+)/);
                    if (m) { slug = m[1]; break; }
                }
            }
            // Get display name
            let name = '';
            try {
                const nameEl = document.querySelector('.feed-identity-module__actor-meta a, [class*="identity"] a');
                name = nameEl ? nameEl.innerText.trim() : '';
            } catch(e) {}
            
            return {slug, name};
        }""")
        
        slug = profile_info.get("slug")
        display_name = profile_info.get("name", "")
        
        if not slug:
            return {"success": False, "error": "Could not determine profile slug"}
        
        # Scan recent posts
        page.goto(f"https://www.linkedin.com/in/{slug}/recent-activity/all/",
                  wait_until="domcontentloaded", timeout=30000)
        time.sleep(5)
        
        # Scroll to load posts
        for _ in range(min(post_count // 3 + 1, 6)):
            page.evaluate("window.scrollBy(0, 2000)")
            time.sleep(2)
        
        posts = page.evaluate(f"""() => {{
            const items = document.querySelectorAll('[data-view-name="feed-full-update"]');
            const results = [];
            const limit = {post_count};
            
            for (let i = 0; i < Math.min(items.length, limit); i++) {{
                const item = items[i];
                const textEls = item.querySelectorAll('span[dir="ltr"]');
                let postText = '';
                for (const el of textEls) {{
                    if (el.innerText.length > 30) {{
                        postText = el.innerText.trim();
                        break;
                    }}
                }}
                if (postText) results.push(postText);
            }}
            return results;
        }}""")
        
        # Also scan recent comments
        page.goto(f"https://www.linkedin.com/in/{slug}/recent-activity/comments/",
                  wait_until="domcontentloaded", timeout=30000)
        time.sleep(5)
        
        for _ in range(2):
            page.evaluate("window.scrollBy(0, 1500)")
            time.sleep(2)
        
        comments_raw = page.evaluate("""() => {
            const items = document.querySelectorAll('[data-view-name="feed-full-update"]');
            const results = [];
            for (let i = 0; i < Math.min(items.length, 10); i++) {
                const text = items[i].innerText || '';
                // Extract just the comment part (after the post context)
                const lines = text.split('\\n').filter(l => l.trim().length > 20);
                // Comments are usually in the latter part
                if (lines.length > 3) {
                    results.push(lines.slice(-3).join(' ').substring(0, 500));
                }
            }
            return results;
        }""")
        
        # Analyze the collected content
        all_content = posts + comments_raw
        
        if not all_content:
            return {"success": False, "error": "No posts or comments found to analyze"}
        
        # Basic analysis
        total_chars = sum(len(p) for p in posts) if posts else 0
        avg_post_length = total_chars // max(len(posts), 1)
        
        # Detect language
        de_words = ["und", "der", "die", "das", "ist", "ein", "für", "mit", "auf", "nicht", "sich", "wir"]
        en_words = ["the", "and", "for", "with", "that", "this", "from", "have", "are", "but", "not", "you"]
        
        all_text = " ".join(all_content).lower()
        de_count = sum(1 for w in de_words if f" {w} " in all_text)
        en_count = sum(1 for w in en_words if f" {w} " in all_text)
        
        if de_count > en_count * 2:
            language = "de"
        elif en_count > de_count * 2:
            language = "en"
        else:
            language = "mixed"
        
        # Detect emoji usage
        import re
        emoji_pattern = re.compile(
            "[\U0001F600-\U0001F64F\U0001F300-\U0001F5FF\U0001F680-\U0001F6FF"
            "\U0001F1E0-\U0001F1FF\U00002702-\U000027B0\U0001F900-\U0001F9FF"
            "\U0001FA00-\U0001FA6F\U0001FA70-\U0001FAFF\U00002600-\U000026FF]+",
            re.UNICODE
        )
        emoji_count = sum(len(emoji_pattern.findall(p)) for p in all_content)
        emoji_density = emoji_count / max(len(all_content), 1)
        
        # Detect hashtags
        hashtag_pattern = re.compile(r'#\w+')
        all_hashtags = []
        for p in posts:
            all_hashtags.extend(hashtag_pattern.findall(p))
        
        # Detect formality (exclamation marks, questions, casual markers)
        exclamation_count = sum(p.count("!") for p in all_content)
        question_count = sum(p.count("?") for p in all_content)
        casual_markers = sum(1 for p in all_content for m in ["😄", "😂", "🤣", "lol", "haha", "😜", "💪", "🔥", "🚀"] if m.lower() in p.lower())
        
        # Build style profile
        style = {
            "success": True,
            "profile_slug": slug,
            "display_name": display_name,
            "posts_analyzed": len(posts),
            "comments_analyzed": len(comments_raw),
            "language": language,
            "avg_post_length": avg_post_length,
            "emoji_usage": "heavy" if emoji_density > 0.3 else "moderate" if emoji_density > 0.1 else "minimal",
            "tone": "casual" if casual_markers > 3 or exclamation_count > len(all_content) else "professional" if casual_markers == 0 else "professional-friendly",
            "uses_hashtags": len(all_hashtags) > 0,
            "top_hashtags": list(dict.fromkeys(all_hashtags))[:10],  # unique, ordered
            "sample_posts": [p[:300] for p in posts[:5]],
            "sample_comments": [c[:200] for c in comments_raw[:3]],
        }
        
        _save_style(style)
        
        return style
```

### scripts/linkedin.py

```python
#!/usr/bin/env python3
"""LinkedIn automation CLI — single entry point for all actions."""
import sys, os, json, argparse, logging

# Ensure lib is importable
sys.path.insert(0, os.path.dirname(__file__))

from lib.browser import check_session
from lib.actions import create_post, comment_on_post, delete_comment, edit_comment, repost_with_thoughts
from lib.feed import read_feed
from lib.profile import scrape_activity
from lib.analytics import get_post_analytics, get_profile_stats
from lib.like_monitor import scan_recent_likes
from lib.style_learner import learn_profile, get_style


def main():
    parser = argparse.ArgumentParser(description="LinkedIn automation CLI")
    sub = parser.add_subparsers(dest="action")

    # check-session
    sub.add_parser("check-session", help="Check if LinkedIn session is valid")

    # feed
    p_feed = sub.add_parser("feed", help="Read LinkedIn feed")
    p_feed.add_argument("--count", type=int, default=10)

    # post
    p_post = sub.add_parser("post", help="Create a new post")
    p_post.add_argument("--text", required=True)
    p_post.add_argument("--image", default=None)

    # comment
    p_comment = sub.add_parser("comment", help="Comment on a post")
    p_comment.add_argument("--url", required=True)
    p_comment.add_argument("--text", required=True)

    # delete-comment
    p_del = sub.add_parser("delete-comment", help="Delete a comment by text match")
    p_del.add_argument("--url", required=True)
    p_del.add_argument("--match", required=True, help="Text fragment to identify the comment")

    # edit-comment
    p_edit = sub.add_parser("edit-comment", help="Edit a comment by text match")
    p_edit.add_argument("--url", required=True)
    p_edit.add_argument("--match", required=True, help="Text fragment to identify the comment")
    p_edit.add_argument("--text", required=True, help="New comment text")

    # repost
    p_repost = sub.add_parser("repost", help="Repost with your thoughts")
    p_repost.add_argument("--url", required=True)
    p_repost.add_argument("--thoughts", required=True)

    # activity
    p_activity = sub.add_parser("activity", help="Scrape profile activity")
    p_activity.add_argument("--profile-url", required=True)
    p_activity.add_argument("--count", type=int, default=10)

    # analytics
    p_analytics = sub.add_parser("analytics", help="Get engagement stats for recent posts")
    p_analytics.add_argument("--count", type=int, default=10)

    # profile-stats
    sub.add_parser("profile-stats", help="Get profile-level stats (views, followers)")

    # scan-likes
    p_likes = sub.add_parser("scan-likes", help="Scan recent likes for new ones since last check")
    p_likes.add_argument("--count", type=int, default=15)

    # learn-profile
    p_learn = sub.add_parser("learn-profile", help="Scan your posts/comments to learn your voice and topics")
    p_learn.add_argument("--count", type=int, default=15)

    # get-style
    sub.add_parser("get-style", help="Show the learned style profile")

    args = parser.parse_args()

    if os.environ.get("LINKEDIN_DEBUG"):
        logging.basicConfig(level=logging.DEBUG)

    if not args.action:
        parser.print_help()
        sys.exit(1)

    if args.action == "check-session":
        result = check_session()
    elif args.action == "feed":
        result = read_feed(args.count)
    elif args.action == "post":
        result = create_post(args.text, args.image)
    elif args.action == "comment":
        result = comment_on_post(args.url, args.text)
    elif args.action == "delete-comment":
        result = delete_comment(args.url, args.match)
    elif args.action == "edit-comment":
        result = edit_comment(args.url, args.match, args.text)
    elif args.action == "repost":
        result = repost_with_thoughts(args.url, args.thoughts)
    elif args.action == "activity":
        result = scrape_activity(args.profile_url, args.count)
    elif args.action == "analytics":
        result = get_post_analytics(args.count)
    elif args.action == "profile-stats":
        result = get_profile_stats()
    elif args.action == "scan-likes":
        result = scan_recent_likes(args.count)
    elif args.action == "learn-profile":
        result = learn_profile(args.count)
    elif args.action == "get-style":
        result = get_style() or {"error": "No style learned yet. Run: linkedin.py learn-profile"}
    else:
        parser.print_help()
        sys.exit(1)

    print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
```

### scripts/requirements.txt

```text
playwright>=1.40.0
```

