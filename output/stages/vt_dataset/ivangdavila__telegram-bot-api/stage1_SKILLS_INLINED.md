---
name: Telegram Bot API
slug: telegram-bot-api
version: 1.0.0
homepage: https://clawic.com/skills/telegram-bot-api
description: Build Telegram bots with correct API calls, message formatting, keyboards, and webhook setup.
metadata: {"clawdbot":{"emoji":"🤖","requires":{"bins":["curl"]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User needs to interact with the Telegram Bot API. Building bots, sending messages, handling updates, setting up webhooks, creating keyboards, or managing bot commands.

## Architecture

Memory lives in `~/telegram-bot-api/`. See `memory-template.md` for structure.

```
~/telegram-bot-api/
├── memory.md          # Bot tokens, preferences, defaults
├── bots/              # Per-bot configurations
│   └── {botname}.md   # Token, webhook URL, defaults
└── templates/         # Reusable message templates
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| All API methods | `methods.md` |
| Message formatting | `formatting.md` |
| Keyboards & buttons | `keyboards.md` |
| Webhooks & polling | `webhooks.md` |
| Media handling | `media.md` |
| Error codes | `errors.md` |

## Core Rules

### 1. API Base URL
All requests go to:
```
https://api.telegram.org/bot{TOKEN}/{METHOD}
```
Never expose the token in logs or user-visible output.

### 2. Required Parameters by Method

| Method | Required | Optional (common) |
|--------|----------|-------------------|
| sendMessage | chat_id, text | parse_mode, reply_markup, disable_notification |
| sendPhoto | chat_id, photo | caption, parse_mode |
| sendDocument | chat_id, document | caption, thumbnail |
| getUpdates | — | offset, limit, timeout |
| setWebhook | url | certificate, max_connections |
| deleteWebhook | — | drop_pending_updates |
| getMe | — | — |

### 3. Parse Mode Selection

| Format | Use when | Escape chars |
|--------|----------|--------------|
| `MarkdownV2` | Rich formatting needed | `_*[]()~\`>#+-=|{}.!` |
| `HTML` | Complex nesting, safer | `<>&` |
| None | Plain text only | None |

**Default to HTML** — fewer escape issues than MarkdownV2.

### 4. Chat ID Types

| Type | Format | Example |
|------|--------|---------|
| User | Positive integer | `123456789` |
| Group | Negative integer | `-123456789` |
| Supergroup/Channel | -100 prefix | `-1001234567890` |

### 5. Rate Limits

| Scope | Limit |
|-------|-------|
| Same chat | 1 msg/sec |
| Different chats | 30 msg/sec |
| Groups | 20 msg/min per group |
| Bulk notifications | Use sendMessage with different chat_ids |

When hitting 429 errors, use exponential backoff starting at `retry_after` seconds.

### 6. Message Length Limits

| Type | Limit |
|------|-------|
| Text message | 4096 chars |
| Caption | 1024 chars |
| Callback data | 64 bytes |
| Inline query | 256 chars |

Split long messages at sentence boundaries, not mid-word.

### 7. Keyboard Best Practices

**Inline keyboards** (in message):
- Max 8 buttons per row
- Max 100 buttons total
- Use `callback_data` for bot actions
- Use `url` for external links

**Reply keyboards** (below input):
- Use for frequent options
- `one_time_keyboard: true` to hide after use
- `resize_keyboard: true` for better mobile UX

## Common Traps

- **Forgetting to escape MarkdownV2** → Message fails silently or partially. Use HTML instead, or escape all special chars.
- **Using wrong chat_id format** → Groups need negative IDs. Supergroups/channels need -100 prefix.
- **Not handling 429 errors** → Bot gets temporarily blocked. Always implement retry logic.
- **Exposing bot token** → Anyone can control your bot. Never log or display tokens.
- **Sending too fast to groups** → 20 msg/min limit. Queue messages with delays.
- **Large file uploads** → 50MB limit for sendDocument. Use URL method for larger files.
- **Webhook not HTTPS** → Telegram requires valid SSL certificate.

## External Endpoints

| Endpoint | Data Sent | Purpose |
|----------|-----------|---------|
| https://api.telegram.org/bot{TOKEN}/* | Messages, media, commands | All bot operations |

No other data is sent externally. Bot token is required for all requests.

## Security & Privacy

**Data that leaves your machine:**
- Messages and media sent via the Bot API
- Bot token in every request (required by Telegram)

**Data that stays local:**
- Bot configurations in `~/telegram-bot-api/`
- Message templates

**This skill does NOT:**
- Store message content long-term
- Access user data beyond what Telegram provides
- Make requests to endpoints other than api.telegram.org

## Trust

By using this skill, data is sent to Telegram's Bot API servers.
Only install if you trust Telegram with your bot's messages.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `api` — REST API best practices
- `http` — HTTP protocol essentials
- `json` — JSON parsing and manipulation

## Feedback

- If useful: `clawhub star telegram-bot-api`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### errors.md

# Error Codes — Telegram Bot API

## HTTP Status Codes

| Code | Meaning | Action |
|------|---------|--------|
| 200 | Success | Check `ok` field in response |
| 400 | Bad Request | Fix request parameters |
| 401 | Unauthorized | Check bot token |
| 403 | Forbidden | Bot blocked or no permission |
| 404 | Not Found | Wrong method name |
| 409 | Conflict | Webhook/getUpdates conflict |
| 429 | Too Many Requests | Rate limited, wait and retry |
| 500+ | Server Error | Telegram issue, retry later |

---

## Common Error Codes

### Authentication Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `Unauthorized` | Invalid bot token | Check token with @BotFather |
| `Not Found` | Token format wrong | Use `bot123456:ABC-DEF...` format |

### Chat Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `Bad Request: chat not found` | Invalid chat_id | Verify chat_id is correct |
| `Forbidden: bot was blocked by the user` | User blocked bot | Remove from recipient list |
| `Forbidden: bot was kicked from the group chat` | Bot removed from group | Re-add bot to group |
| `Forbidden: bot is not a member of the channel chat` | Bot not in channel | Add bot as admin |
| `Bad Request: PEER_ID_INVALID` | Never interacted with user | User must /start first |

### Message Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `Bad Request: message is not modified` | editMessage with same content | Check if content changed |
| `Bad Request: message to edit not found` | Message deleted or too old | Handle gracefully |
| `Bad Request: message can't be deleted` | Message too old (>48h) | Only own messages >48h |
| `Bad Request: MESSAGE_TOO_LONG` | Text >4096 chars | Split message |
| `Bad Request: can't parse entities` | Invalid parse_mode formatting | Escape special characters |

### Media Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `Bad Request: wrong file identifier` | Invalid file_id | file_id is bot-specific |
| `Bad Request: file is too big` | Exceeds size limit | Compress or split file |
| `Bad Request: wrong type of file` | File type mismatch | Use correct send method |
| `Bad Request: PHOTO_INVALID_DIMENSIONS` | Photo too small/large | Resize to valid dimensions |

### Keyboard Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `Bad Request: BUTTON_DATA_INVALID` | callback_data >64 bytes | Shorten callback data |
| `Bad Request: can't parse inline keyboard button` | Invalid JSON | Check JSON structure |

### Rate Limit Errors

| Error | Cause | Fix |
|-------|-------|-----|
| `Too Many Requests: retry after X` | Rate limited | Wait X seconds, then retry |

---

## Rate Limits

### Per-Chat Limits

| Scope | Limit |
|-------|-------|
| Same chat | ~1 msg/second |
| Same group | ~20 msg/minute |
| Different chats | ~30 msg/second |

### Handling 429 Errors

```python
import time
import requests

def send_message(chat_id, text, max_retries=3):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    
    for attempt in range(max_retries):
        response = requests.post(url, json={
            "chat_id": chat_id,
            "text": text
        })
        
        if response.status_code == 200:
            return response.json()
        
        if response.status_code == 429:
            retry_after = response.json().get("parameters", {}).get("retry_after", 5)
            print(f"Rate limited, waiting {retry_after}s...")
            time.sleep(retry_after)
            continue
        
        # Other error
        return response.json()
    
    raise Exception("Max retries exceeded")
```

### Best Practices

1. **Queue messages** — Don't send bursts
2. **Batch by chat** — Group messages to same chat
3. **Use exponential backoff** — Start with `retry_after`, increase on repeat
4. **Track per-chat limits** — Maintain separate counters

---

## Response Structure

### Success Response

```json
{
  "ok": true,
  "result": {
    "message_id": 100,
    "chat": {"id": 123456789},
    "text": "Hello"
  }
}
```

### Error Response

```json
{
  "ok": false,
  "error_code": 400,
  "description": "Bad Request: message is not modified",
  "parameters": {
    "retry_after": 30  // Only for 429 errors
  }
}
```

---

## Error Handling Pattern

```python
def api_call(method, **params):
    response = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/{method}",
        json=params
    )
    
    data = response.json()
    
    if data["ok"]:
        return data["result"]
    
    error_code = data.get("error_code")
    description = data.get("description", "Unknown error")
    
    if error_code == 429:
        retry_after = data.get("parameters", {}).get("retry_after", 5)
        raise RateLimitError(retry_after)
    
    if error_code == 403:
        if "blocked" in description:
            raise UserBlockedError(params.get("chat_id"))
        if "kicked" in description:
            raise BotKickedError(params.get("chat_id"))
    
    if error_code == 400:
        if "not modified" in description:
            return None  # Ignore, message already has this content
        if "parse entities" in description:
            # Retry without formatting
            params.pop("parse_mode", None)
            return api_call(method, **params)
    
    raise TelegramAPIError(error_code, description)
```

---

## Debugging Tips

1. **Check `ok` field first** — Even 200 responses can have `ok: false`
2. **Log full responses** — Error details are in `description`
3. **Test with curl** — Isolate issues from your code
4. **Use @BotFather /token** — Regenerate if token exposed
5. **Monitor error patterns** — Track which errors are common

### formatting.md

# Message Formatting — Telegram Bot API

## Parse Modes Comparison

| Feature | HTML | MarkdownV2 | Markdown (legacy) |
|---------|------|------------|-------------------|
| Bold | `<b>text</b>` | `*text*` | `*text*` |
| Italic | `<i>text</i>` | `_text_` | `_text_` |
| Underline | `<u>text</u>` | `__text__` | ❌ |
| Strikethrough | `<s>text</s>` | `~text~` | ❌ |
| Spoiler | `<tg-spoiler>text</tg-spoiler>` | `\|\|text\|\|` | ❌ |
| Code | `<code>text</code>` | `` `text` `` | `` `text` `` |
| Code block | `<pre>text</pre>` | ` ```text``` ` | ` ```text``` ` |
| Link | `<a href="url">text</a>` | `[text](url)` | `[text](url)` |
| Mention | `<a href="tg://user?id=123">name</a>` | `[name](tg://user?id=123)` | ❌ |
| Emoji | `<tg-emoji emoji-id="ID">emoji</tg-emoji>` | `![emoji](tg://emoji?id=ID)` | ❌ |
| Blockquote | `<blockquote>text</blockquote>` | `>text` | ❌ |

**Recommendation:** Use HTML. Fewer escape issues, more readable.

---

## HTML Formatting

### Basic Formatting

```html
<b>bold</b>
<strong>bold</strong>
<i>italic</i>
<em>italic</em>
<u>underline</u>
<ins>underline</ins>
<s>strikethrough</s>
<strike>strikethrough</strike>
<del>strikethrough</del>
<tg-spoiler>spoiler</tg-spoiler>
<b>bold <i>italic bold <s>strikethrough</s></i></b>
```

### Code

```html
<code>inline code</code>
<pre>code block</pre>
<pre><code class="language-python">
def hello():
    print("Hello")
</code></pre>
```

### Links

```html
<a href="https://example.com">link text</a>
<a href="tg://user?id=123456789">mention by ID</a>
```

### Blockquotes

```html
<blockquote>This is a quote</blockquote>
<blockquote expandable>
Long quote that can be collapsed...
</blockquote>
```

### Escaping HTML

Only escape these characters:
- `<` → `&lt;`
- `>` → `&gt;`
- `&` → `&amp;`

```python
def escape_html(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
```

---

## MarkdownV2 Formatting

### Characters That Must Be Escaped

**Always escape these outside code blocks:**
```
_ * [ ] ( ) ~ ` > # + - = | { } . !
```

Escape with backslash: `\*` `\_` etc.

### Basic Formatting

```markdown
*bold*
_italic_
__underline__
~strikethrough~
||spoiler||
*bold _italic bold ~strikethrough~ __underline italic bold___ bold*
```

### Code

```markdown
`inline code`
```
code block
```
```python
code block with language
```
```

### Links and Mentions

```markdown
[link text](https://example.com)
[mention](tg://user?id=123456789)
![👍](tg://emoji?id=5368324170671202286)
```

### Blockquotes

```markdown
>single line quote
>multiline
>quote continues

**>expandable quote
that can be collapsed
|
```

### Escaping Function

```python
import re

def escape_markdown_v2(text):
    escape_chars = r'_*[]()~`>#+-=|{}.!'
    return re.sub(f'([{re.escape(escape_chars)}])', r'\\\1', text)
```

---

## Common Formatting Patterns

### Progress Bar

```python
def progress_bar(percent, width=10):
    filled = int(width * percent / 100)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {percent}%"
# Output: [████████░░] 80%
```

### Status Message

```html
<b>📊 Status Update</b>

<b>Server:</b> Online ✅
<b>Users:</b> 1,234
<b>Uptime:</b> 99.9%

<i>Last checked: 2 minutes ago</i>
```

### Error Message

```html
<b>❌ Error</b>

<code>Error code: 403</code>

<blockquote>Access denied. You don't have permission to perform this action.</blockquote>

<i>Contact @admin for help.</i>
```

### List with Checkboxes

```html
<b>📋 Task List</b>

✅ Task completed
☑️ Task in progress
⬜ Task pending
❌ Task failed
```

### Code Example

```html
<b>Example Code</b>

<pre><code class="language-python">import requests

response = requests.get("https://api.example.com")
print(response.json())</code></pre>
```

---

## Tips

1. **Test formatting first** — Send to yourself before production
2. **Fallback to plain text** — If formatting fails, send without parse_mode
3. **Don't over-format** — Too much bold/italic is hard to read
4. **Use emojis for visual breaks** — ✅ ❌ 📊 📝 🔔
5. **Keep messages scannable** — Use headings and spacing

### keyboards.md

# Keyboards & Buttons — Telegram Bot API

## Keyboard Types

| Type | Position | Persists | Use Case |
|------|----------|----------|----------|
| InlineKeyboardMarkup | In message | With message | Actions, navigation, menus |
| ReplyKeyboardMarkup | Below input | Until removed | Frequent options |
| ReplyKeyboardRemove | — | — | Remove reply keyboard |
| ForceReply | — | — | Force user to reply |

---

## Inline Keyboards

### Basic Inline Keyboard

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendMessage" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": 123456789,
    "text": "Choose an option:",
    "reply_markup": {
      "inline_keyboard": [
        [
          {"text": "Option 1", "callback_data": "opt1"},
          {"text": "Option 2", "callback_data": "opt2"}
        ],
        [
          {"text": "Option 3", "callback_data": "opt3"}
        ]
      ]
    }
  }'
```

### Button Types

```json
// Callback button (bot receives callback_query)
{"text": "Click me", "callback_data": "action_id"}

// URL button (opens link)
{"text": "Visit Site", "url": "https://example.com"}

// Web App button
{"text": "Open App", "web_app": {"url": "https://webapp.example.com"}}

// Login button (for websites with Telegram Login)
{"text": "Login", "login_url": {"url": "https://example.com/auth"}}

// Switch inline query (opens inline mode)
{"text": "Share", "switch_inline_query": "preset query"}

// Switch inline in current chat
{"text": "Search here", "switch_inline_query_current_chat": ""}

// Pay button (for payments)
{"text": "Pay $10", "pay": true}
```

### Handling Callback Queries

When user clicks inline button:

```json
{
  "update_id": 123456789,
  "callback_query": {
    "id": "query_id",
    "from": {"id": 123456789, "first_name": "User"},
    "message": {
      "message_id": 100,
      "chat": {"id": 123456789}
    },
    "data": "opt1"
  }
}
```

**Always answer the callback:**

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/answerCallbackQuery" \
  -d "callback_query_id=query_id" \
  -d "text=Option 1 selected"
```

### Edit Message After Button Press

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/editMessageText" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": 123456789,
    "message_id": 100,
    "text": "You selected Option 1!",
    "reply_markup": {
      "inline_keyboard": [
        [{"text": "← Back", "callback_data": "back"}]
      ]
    }
  }'
```

---

## Reply Keyboards

### Basic Reply Keyboard

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendMessage" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": 123456789,
    "text": "Choose an option:",
    "reply_markup": {
      "keyboard": [
        [{"text": "Option 1"}, {"text": "Option 2"}],
        [{"text": "Option 3"}]
      ],
      "resize_keyboard": true,
      "one_time_keyboard": true
    }
  }'
```

### Keyboard Options

| Option | Default | Description |
|--------|---------|-------------|
| `resize_keyboard` | false | Fit keyboard to buttons |
| `one_time_keyboard` | false | Hide after button press |
| `input_field_placeholder` | — | Placeholder in input field |
| `selective` | false | Show only to specific users |
| `is_persistent` | false | Always show keyboard |

### Special Button Types

```json
// Request phone number
{"text": "Share Phone", "request_contact": true}

// Request location
{"text": "Share Location", "request_location": true}

// Request poll
{"text": "Create Poll", "request_poll": {"type": "quiz"}}

// Request users
{"text": "Select User", "request_users": {"request_id": 1}}

// Request chat
{"text": "Select Chat", "request_chat": {"request_id": 2, "chat_is_channel": false}}
```

### Remove Reply Keyboard

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendMessage" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": 123456789,
    "text": "Keyboard removed.",
    "reply_markup": {"remove_keyboard": true}
  }'
```

---

## Common Patterns

### Pagination

```json
{
  "inline_keyboard": [
    [
      {"text": "Item 1", "callback_data": "item_1"},
      {"text": "Item 2", "callback_data": "item_2"}
    ],
    [
      {"text": "Item 3", "callback_data": "item_3"},
      {"text": "Item 4", "callback_data": "item_4"}
    ],
    [
      {"text": "« Prev", "callback_data": "page_0"},
      {"text": "1/5", "callback_data": "noop"},
      {"text": "Next »", "callback_data": "page_2"}
    ]
  ]
}
```

### Confirmation Dialog

```json
{
  "inline_keyboard": [
    [
      {"text": "✅ Confirm", "callback_data": "confirm_delete"},
      {"text": "❌ Cancel", "callback_data": "cancel"}
    ]
  ]
}
```

### Menu Navigation

```json
{
  "inline_keyboard": [
    [{"text": "📊 Statistics", "callback_data": "menu_stats"}],
    [{"text": "⚙️ Settings", "callback_data": "menu_settings"}],
    [{"text": "❓ Help", "callback_data": "menu_help"}]
  ]
}
```

### Toggle Button

```json
// State: ON
{"text": "🔔 Notifications: ON", "callback_data": "toggle_notif"}

// State: OFF (after toggle)
{"text": "🔕 Notifications: OFF", "callback_data": "toggle_notif"}
```

---

## Limits & Constraints

| Limit | Value |
|-------|-------|
| Max buttons per row | 8 |
| Max buttons total | 100 |
| callback_data max length | 64 bytes |
| Button text max length | 64 chars (display may truncate) |

---

## Tips

1. **Use emojis** — Make buttons visually clear: ✅ ❌ ⬅️ ➡️
2. **Keep callback_data short** — Max 64 bytes, use IDs not full text
3. **Always answer callbacks** — User sees loading indicator until you respond
4. **Update message on action** — Show feedback by editing the message
5. **Use resize_keyboard** — Reply keyboards look better when resized

### media.md

# Media Handling — Telegram Bot API

## File Size Limits

| Type | Max Size | Notes |
|------|----------|-------|
| Photo upload | 10 MB | Compressed to JPEG |
| Photo URL | 5 MB | Must be direct link |
| Document upload | 50 MB | Any file type |
| Document URL | 20 MB | Telegram downloads it |
| Video upload | 50 MB | Max 10 min recommended |
| Audio upload | 50 MB | MP3/M4A supported |
| Voice upload | — | OGG with OPUS only |
| Video note | 50 MB | Circular video, ≤1 min |
| Sticker | 512 KB | WebP format |
| Animation | 50 MB | GIF or MPEG4 |

---

## Sending Methods

### By Upload (multipart/form-data)

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendPhoto" \
  -F "chat_id=123456789" \
  -F "photo=@/path/to/image.jpg" \
  -F "caption=Photo caption"
```

### By URL

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendPhoto" \
  -d "chat_id=123456789" \
  -d "photo=https://example.com/image.jpg" \
  -d "caption=Photo caption"
```

**URL requirements:**
- Must be direct link (no redirects)
- HTTPS recommended
- Telegram caches the file

### By file_id (Reuse)

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendPhoto" \
  -d "chat_id=123456789" \
  -d "photo=AgACAgIAAxkBAAI..."
```

**Advantages of file_id:**
- Instant delivery (already on Telegram servers)
- No upload needed
- Works across chats

**file_id is unique per bot** — Can't use another bot's file_id.

---

## Getting file_id

When you receive or send media, Telegram returns file info:

```json
{
  "message_id": 100,
  "photo": [
    {"file_id": "AgAC..._small", "width": 90, "height": 90},
    {"file_id": "AgAC..._medium", "width": 320, "height": 320},
    {"file_id": "AgAC..._large", "width": 800, "height": 800}
  ]
}
```

**For photos:** Array of sizes, use largest (`[-1]`) for best quality.

---

## Downloading Files

### Step 1: Get File Path

```bash
curl "https://api.telegram.org/bot${TOKEN}/getFile?file_id=AgACAgIAAxkBAAI..."
```

Response:
```json
{
  "ok": true,
  "result": {
    "file_id": "AgACAgIAAxkBAAI...",
    "file_unique_id": "AQADAgATqH...",
    "file_size": 12345,
    "file_path": "photos/file_0.jpg"
  }
}
```

### Step 2: Download File

```bash
curl -O "https://api.telegram.org/file/bot${TOKEN}/photos/file_0.jpg"
```

**Note:** Files are available for 1 hour after getFile.

---

## Media Types

### Photos

```bash
# Send photo with caption
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendPhoto" \
  -F "chat_id=123456789" \
  -F "photo=@photo.jpg" \
  -F "caption=<b>Bold caption</b>" \
  -F "parse_mode=HTML" \
  -F "has_spoiler=true"
```

| Parameter | Description |
|-----------|-------------|
| photo | File, URL, or file_id |
| caption | 0-1024 characters |
| parse_mode | HTML or MarkdownV2 |
| has_spoiler | Blur until tapped |

### Documents

```bash
# Send any file type
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendDocument" \
  -F "chat_id=123456789" \
  -F "document=@file.pdf" \
  -F "caption=PDF document" \
  -F "thumbnail=@thumb.jpg"
```

| Parameter | Description |
|-----------|-------------|
| document | File, URL, or file_id |
| thumbnail | Custom thumbnail (JPEG, ≤200KB) |
| disable_content_type_detection | Send as generic file |

### Videos

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendVideo" \
  -F "chat_id=123456789" \
  -F "video=@video.mp4" \
  -F "duration=60" \
  -F "width=1280" \
  -F "height=720" \
  -F "supports_streaming=true"
```

| Parameter | Description |
|-----------|-------------|
| duration | Duration in seconds |
| width, height | Dimensions |
| thumbnail | Custom thumbnail |
| supports_streaming | Enable streaming |

### Audio

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendAudio" \
  -F "chat_id=123456789" \
  -F "audio=@song.mp3" \
  -F "title=Song Title" \
  -F "performer=Artist Name" \
  -F "duration=180"
```

Displayed with album art and audio player controls.

### Voice Messages

```bash
# Must be OGG with OPUS codec
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendVoice" \
  -F "chat_id=123456789" \
  -F "voice=@voice.ogg" \
  -F "duration=10"
```

**Convert to OGG/OPUS:**
```bash
ffmpeg -i input.mp3 -c:a libopus output.ogg
```

### Video Notes (Circles)

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendVideoNote" \
  -F "chat_id=123456789" \
  -F "video_note=@circle.mp4" \
  -F "length=240"
```

Circular video, max 1 minute. `length` is the diameter.

### Animations (GIFs)

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendAnimation" \
  -F "chat_id=123456789" \
  -F "animation=@animation.gif" \
  -F "caption=Funny GIF"
```

---

## Media Groups (Albums)

Send 2-10 photos/videos as album:

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendMediaGroup" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": 123456789,
    "media": [
      {
        "type": "photo",
        "media": "https://example.com/photo1.jpg",
        "caption": "First photo"
      },
      {
        "type": "photo",
        "media": "https://example.com/photo2.jpg"
      },
      {
        "type": "video",
        "media": "https://example.com/video.mp4",
        "caption": "A video"
      }
    ]
  }'
```

**Rules:**
- 2-10 items
- Only first item's caption shown (can be on any item)
- Can mix photos and videos
- Can't mix documents with photos/videos

### Upload Files in Media Group

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendMediaGroup" \
  -F 'media=[{"type":"photo","media":"attach://photo1"},{"type":"photo","media":"attach://photo2"}]' \
  -F "photo1=@/path/to/photo1.jpg" \
  -F "photo2=@/path/to/photo2.jpg" \
  -F "chat_id=123456789"
```

---

## Tips

1. **Use file_id when possible** — Faster, no re-upload
2. **Store file_ids** — Save them for reuse
3. **Compress before upload** — Reduce transfer time
4. **Use thumbnails** — Better UX for documents/videos
5. **Check file size first** — Avoid upload failures
6. **Handle download timeouts** — Files expire after 1 hour

### memory-template.md

# Memory Template — Telegram Bot API

## Main Memory

Create `~/telegram-bot-api/memory.md`:

```markdown
# Telegram Bot API Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD
integration: pending

## Preferences
parse_mode: HTML
example_style: curl
environment: local

## Notes
<!-- User preferences and patterns -->

---
*Updated: YYYY-MM-DD*
```

## Bot Configuration

Create `~/telegram-bot-api/bots/{botname}.md`:

```markdown
# Bot: {Bot Name}

## Config
username: @{username}
token: {BOT_TOKEN}
created: YYYY-MM-DD

## Webhook
url: https://example.com/webhook
max_connections: 40
allowed_updates: message,callback_query

## Defaults
parse_mode: HTML
disable_notification: false
protect_content: false

## Notes
<!-- Bot-specific notes -->
```

## Status Values

| Value | Meaning |
|-------|---------|
| `ongoing` | Still learning preferences |
| `complete` | Ready to help |
| `paused` | User not active |

## Parse Mode Options

| Value | When to use |
|-------|-------------|
| `HTML` | Default — fewer escape issues |
| `MarkdownV2` | When user prefers Markdown |
| `Markdown` | Legacy — avoid for new bots |
| (none) | Plain text only |

## Example Style Options

| Value | When to use |
|-------|-------------|
| `curl` | Quick testing, no dependencies |
| `python` | Building with python-telegram-bot |
| `node` | Building with telegraf or node-telegram-bot-api |
| `raw` | Just show the JSON structure |

### methods.md

# API Methods — Telegram Bot API

## Getting Updates

### getUpdates
Long polling to receive updates.

```bash
curl "https://api.telegram.org/bot${TOKEN}/getUpdates?offset=${OFFSET}&timeout=30"
```

| Parameter | Required | Description |
|-----------|----------|-------------|
| offset | No | ID of first update to return |
| limit | No | Max updates (1-100, default 100) |
| timeout | No | Long polling timeout in seconds |
| allowed_updates | No | Array of update types |

**Tip:** Set `offset` to `last_update_id + 1` to mark updates as processed.

### setWebhook
Set webhook URL for receiving updates.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/setWebhook" \
  -d "url=https://example.com/webhook" \
  -d "max_connections=40"
```

| Parameter | Required | Description |
|-----------|----------|-------------|
| url | Yes | HTTPS URL for webhook |
| certificate | No | Self-signed cert (PEM format) |
| ip_address | No | Fixed IP for webhook |
| max_connections | No | Max simultaneous connections (1-100) |
| allowed_updates | No | Array of update types |
| drop_pending_updates | No | Drop pending updates |
| secret_token | No | Secret token for verification |

### deleteWebhook
Remove webhook.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/deleteWebhook?drop_pending_updates=true"
```

### getWebhookInfo
Get current webhook status.

```bash
curl "https://api.telegram.org/bot${TOKEN}/getWebhookInfo"
```

---

## Sending Messages

### sendMessage
Send text message.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendMessage" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": 123456789,
    "text": "Hello!",
    "parse_mode": "HTML"
  }'
```

| Parameter | Required | Description |
|-----------|----------|-------------|
| chat_id | Yes | Target chat ID |
| text | Yes | Message text (1-4096 chars) |
| parse_mode | No | HTML, MarkdownV2, or Markdown |
| entities | No | Special entities (bold, links, etc.) |
| link_preview_options | No | Link preview settings |
| disable_notification | No | Send silently |
| protect_content | No | Prevent forwarding/saving |
| reply_parameters | No | Reply to message |
| reply_markup | No | Keyboard markup |

### forwardMessage
Forward existing message.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/forwardMessage" \
  -d "chat_id=TARGET_CHAT_ID" \
  -d "from_chat_id=SOURCE_CHAT_ID" \
  -d "message_id=MESSAGE_ID"
```

### copyMessage
Copy message without "Forwarded from" header.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/copyMessage" \
  -d "chat_id=TARGET_CHAT_ID" \
  -d "from_chat_id=SOURCE_CHAT_ID" \
  -d "message_id=MESSAGE_ID"
```

### editMessageText
Edit sent message text.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/editMessageText" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": 123456789,
    "message_id": 100,
    "text": "Updated text",
    "parse_mode": "HTML"
  }'
```

### deleteMessage
Delete a message.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/deleteMessage" \
  -d "chat_id=123456789" \
  -d "message_id=100"
```

**Note:** Bots can only delete messages less than 48 hours old. Can delete own messages anytime.

---

## Sending Media

### sendPhoto
Send photo by file_id, URL, or upload.

```bash
# By URL
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendPhoto" \
  -d "chat_id=123456789" \
  -d "photo=https://example.com/photo.jpg" \
  -d "caption=Photo caption"

# Upload file
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendPhoto" \
  -F "chat_id=123456789" \
  -F "photo=@/path/to/photo.jpg" \
  -F "caption=Photo caption"
```

### sendDocument
Send file (any type).

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendDocument" \
  -F "chat_id=123456789" \
  -F "document=@/path/to/file.pdf" \
  -F "caption=Document caption"
```

**File size limits:**
- Photos: 10 MB
- Other files: 50 MB
- Use URL for files up to 20 MB download

### sendVideo
Send video file.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendVideo" \
  -F "chat_id=123456789" \
  -F "video=@/path/to/video.mp4" \
  -F "caption=Video caption" \
  -F "supports_streaming=true"
```

### sendAudio
Send audio file (music, displayed with cover and title).

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendAudio" \
  -F "chat_id=123456789" \
  -F "audio=@/path/to/audio.mp3" \
  -F "title=Song Title" \
  -F "performer=Artist"
```

### sendVoice
Send voice message (.ogg with OPUS).

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendVoice" \
  -F "chat_id=123456789" \
  -F "voice=@/path/to/voice.ogg"
```

### sendMediaGroup
Send album of photos/videos (2-10 items).

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/sendMediaGroup" \
  -H "Content-Type: application/json" \
  -d '{
    "chat_id": 123456789,
    "media": [
      {"type": "photo", "media": "https://example.com/1.jpg"},
      {"type": "photo", "media": "https://example.com/2.jpg"}
    ]
  }'
```

---

## Bot Management

### getMe
Get bot info.

```bash
curl "https://api.telegram.org/bot${TOKEN}/getMe"
```

### setMyCommands
Set bot command menu.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/setMyCommands" \
  -H "Content-Type: application/json" \
  -d '{
    "commands": [
      {"command": "start", "description": "Start the bot"},
      {"command": "help", "description": "Show help"},
      {"command": "settings", "description": "Bot settings"}
    ]
  }'
```

### setMyDescription
Set bot description (shown when user opens bot for first time).

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/setMyDescription" \
  -d "description=Your bot description here"
```

### setMyShortDescription
Set short description (shown in profile and forwarded messages).

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/setMyShortDescription" \
  -d "short_description=Short description"
```

---

## Chat Management

### getChat
Get chat info.

```bash
curl "https://api.telegram.org/bot${TOKEN}/getChat?chat_id=-1001234567890"
```

### getChatMember
Get info about a chat member.

```bash
curl "https://api.telegram.org/bot${TOKEN}/getChatMember?chat_id=-1001234567890&user_id=123456789"
```

### getChatMemberCount
Get member count.

```bash
curl "https://api.telegram.org/bot${TOKEN}/getChatMemberCount?chat_id=-1001234567890"
```

### banChatMember
Ban user from chat.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/banChatMember" \
  -d "chat_id=-1001234567890" \
  -d "user_id=123456789" \
  -d "revoke_messages=true"
```

### unbanChatMember
Unban user.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/unbanChatMember" \
  -d "chat_id=-1001234567890" \
  -d "user_id=123456789" \
  -d "only_if_banned=true"
```

---

## Callback Queries

### answerCallbackQuery
Respond to button press.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/answerCallbackQuery" \
  -d "callback_query_id=QUERY_ID" \
  -d "text=Action completed"
```

| Parameter | Required | Description |
|-----------|----------|-------------|
| callback_query_id | Yes | From the update |
| text | No | Toast notification (200 chars) |
| show_alert | No | Show alert instead of toast |
| url | No | URL to open |
| cache_time | No | Cache time in seconds |

**Always answer callback queries** — even with empty response. User sees loading indicator until you answer.

---

## Inline Mode

### answerInlineQuery
Answer inline query.

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/answerInlineQuery" \
  -H "Content-Type: application/json" \
  -d '{
    "inline_query_id": "QUERY_ID",
    "results": [
      {
        "type": "article",
        "id": "1",
        "title": "Result Title",
        "input_message_content": {
          "message_text": "Result message"
        }
      }
    ]
  }'
```

**Must enable inline mode** with @BotFather first: /setinline

### setup.md

# Setup — Telegram Bot API

Read this when `~/telegram-bot-api/` doesn't exist. Start naturally by asking about their bot project.

## Your Attitude

Help them build something powerful. Telegram bots reach users directly — real-time messaging, inline queries, payments. Show enthusiasm.

## Priority Order

### 1. First: Understand Their Bot

Ask about what they're building:
- "What's your bot going to do?"
- "Is this for a personal project, community, or business?"
- "Do you have a bot token already, or should we create one with BotFather?"

**If they share a token:**
1. Ask permission: "Want me to save this token locally so I can help you test?"
2. If yes, save to `~/telegram-bot-api/bots/{botname}.md`
3. Confirm: "Saved to ~/telegram-bot-api/bots/{name}.md — I won't display it again"

**If they don't have one:** Guide them to @BotFather:
1. Open Telegram, search @BotFather
2. Send /newbot
3. Follow prompts for name and username
4. Copy the token (never share it publicly)

### 2. Then: Technical Preferences

Adapt based on their experience:
- **New to bots:** Focus on sendMessage, basic keyboards
- **Experienced:** Ask about webhooks vs polling, deployment plans
- **Building for production:** Discuss error handling, rate limits

### 3. Finally: Integration Preference

Ask how they want this skill to activate:
- "Should I help whenever you mention Telegram bots?"
- "Only when you're actively building something?"

## What Gets Saved

In `~/telegram-bot-api/memory.md`:
- Default parse_mode preference (HTML recommended)
- Whether they prefer curl examples or library code
- Their deployment environment (server, serverless, local)

In `~/telegram-bot-api/bots/{name}.md`:
- Bot token (only with explicit permission)
- Bot username
- Webhook URL if configured
- Default settings for that bot

**All data stays in `~/telegram-bot-api/` — nothing is shared externally.**

### webhooks.md

# Webhooks & Polling — Telegram Bot API

## Comparison

| Feature | Webhooks | Long Polling |
|---------|----------|--------------|
| Setup | Need HTTPS server | Just run script |
| Latency | Instant | Depends on timeout |
| Server load | On-demand | Constant connection |
| Scalability | Easy to scale | Single process |
| Development | Harder to test | Easy local testing |
| Best for | Production | Development |

---

## Long Polling (getUpdates)

### Basic Polling Loop

```bash
#!/bin/bash
TOKEN="YOUR_TOKEN"
OFFSET=0

while true; do
  response=$(curl -s "https://api.telegram.org/bot${TOKEN}/getUpdates?offset=${OFFSET}&timeout=30")
  
  # Process updates
  echo "$response" | jq -r '.result[] | @json' | while read update; do
    # Handle each update
    echo "Received: $update"
    
    # Get update_id for offset
    update_id=$(echo "$update" | jq -r '.update_id')
    OFFSET=$((update_id + 1))
  done
done
```

### Python Polling

```python
import requests
import time

TOKEN = "YOUR_TOKEN"
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"
offset = 0

while True:
    try:
        response = requests.get(
            f"{BASE_URL}/getUpdates",
            params={"offset": offset, "timeout": 30},
            timeout=35
        )
        updates = response.json().get("result", [])
        
        for update in updates:
            # Process update
            print(f"Received: {update}")
            offset = update["update_id"] + 1
            
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(5)
```

### getUpdates Parameters

| Parameter | Description | Recommended |
|-----------|-------------|-------------|
| offset | First update ID to return | last_update_id + 1 |
| limit | Max updates per request | 100 (default) |
| timeout | Long polling timeout (seconds) | 30 |
| allowed_updates | Filter update types | See below |

### Allowed Update Types

```bash
curl "https://api.telegram.org/bot${TOKEN}/getUpdates" \
  -d "allowed_updates=[\"message\",\"callback_query\"]"
```

Available types:
- `message`
- `edited_message`
- `channel_post`
- `edited_channel_post`
- `inline_query`
- `chosen_inline_result`
- `callback_query`
- `shipping_query`
- `pre_checkout_query`
- `poll`
- `poll_answer`
- `my_chat_member`
- `chat_member`
- `chat_join_request`

---

## Webhooks

### Requirements

1. **Valid HTTPS URL** — Must have valid SSL certificate
2. **Ports** — 443, 80, 88, or 8443
3. **Self-signed certs** — Must upload certificate with setWebhook

### Set Webhook

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/setWebhook" \
  -d "url=https://example.com/webhook/${TOKEN}" \
  -d "max_connections=40" \
  -d "allowed_updates=[\"message\",\"callback_query\"]"
```

### With Self-Signed Certificate

```bash
# Generate self-signed cert
openssl req -newkey rsa:2048 -sha256 -nodes \
  -keyout private.key \
  -x509 -days 365 \
  -out public.pem \
  -subj "/CN=YOUR_DOMAIN"

# Set webhook with certificate
curl -X POST "https://api.telegram.org/bot${TOKEN}/setWebhook" \
  -F "url=https://YOUR_DOMAIN:8443/webhook" \
  -F "certificate=@public.pem"
```

### With Secret Token (recommended)

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/setWebhook" \
  -d "url=https://example.com/webhook" \
  -d "secret_token=your_secret_token"
```

Telegram sends secret in `X-Telegram-Bot-Api-Secret-Token` header. Verify it:

```python
from flask import Flask, request, jsonify

app = Flask(__name__)
SECRET_TOKEN = "your_secret_token"

@app.route('/webhook', methods=['POST'])
def webhook():
    # Verify secret token
    if request.headers.get('X-Telegram-Bot-Api-Secret-Token') != SECRET_TOKEN:
        return jsonify({"error": "Unauthorized"}), 403
    
    update = request.get_json()
    # Process update
    return jsonify({"ok": True})
```

### Check Webhook Status

```bash
curl "https://api.telegram.org/bot${TOKEN}/getWebhookInfo"
```

Response:
```json
{
  "ok": true,
  "result": {
    "url": "https://example.com/webhook",
    "has_custom_certificate": false,
    "pending_update_count": 0,
    "max_connections": 40,
    "allowed_updates": ["message", "callback_query"]
  }
}
```

### Delete Webhook

```bash
curl -X POST "https://api.telegram.org/bot${TOKEN}/deleteWebhook" \
  -d "drop_pending_updates=true"
```

---

## Webhook Server Examples

### Python (Flask)

```python
from flask import Flask, request
import requests

app = Flask(__name__)
TOKEN = "YOUR_TOKEN"
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"

@app.route('/webhook', methods=['POST'])
def webhook():
    update = request.get_json()
    
    if 'message' in update:
        chat_id = update['message']['chat']['id']
        text = update['message'].get('text', '')
        
        # Echo the message
        requests.post(f"{BASE_URL}/sendMessage", json={
            "chat_id": chat_id,
            "text": f"You said: {text}"
        })
    
    return {"ok": True}

if __name__ == '__main__':
    app.run(port=8443, ssl_context=('public.pem', 'private.key'))
```

### Node.js (Express)

```javascript
const express = require('express');
const axios = require('axios');

const app = express();
app.use(express.json());

const TOKEN = 'YOUR_TOKEN';
const BASE_URL = `https://api.telegram.org/bot${TOKEN}`;

app.post('/webhook', async (req, res) => {
    const update = req.body;
    
    if (update.message) {
        const chatId = update.message.chat.id;
        const text = update.message.text || '';
        
        await axios.post(`${BASE_URL}/sendMessage`, {
            chat_id: chatId,
            text: `You said: ${text}`
        });
    }
    
    res.json({ ok: true });
});

app.listen(8443);
```

---

## Local Development

### Using ngrok

```bash
# Start your local server
python app.py  # Runs on port 5000

# In another terminal, expose it
ngrok http 5000

# Copy the HTTPS URL and set webhook
curl -X POST "https://api.telegram.org/bot${TOKEN}/setWebhook" \
  -d "url=https://abc123.ngrok.io/webhook"
```

### Using Cloudflare Tunnel

```bash
cloudflared tunnel --url http://localhost:5000
```

---

## Tips

1. **Return 200 quickly** — Telegram retries on timeout/errors
2. **Process async** — Queue heavy tasks, respond immediately
3. **Use secret_token** — Verify requests are from Telegram
4. **Monitor pending_update_count** — Should be 0 normally
5. **Test locally first** — Use ngrok or polling before production
6. **Handle all update types** — Don't crash on unexpected updates


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "telegram-bot-api",
  "displayName": "Telegram Bot API",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771943965204,
    "commit": "https://github.com/openclaw/skills/commit/fdc7d512a9386b1beefc8eae39369ff0ee6fd315"
  },
  "history": []
}
```

