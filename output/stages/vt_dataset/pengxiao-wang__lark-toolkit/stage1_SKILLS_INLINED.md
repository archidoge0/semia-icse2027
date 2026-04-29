---
name: lark-toolkit
description: "Comprehensive Lark/Feishu API skill for OpenClaw agents. Covers all Lark operations via three access paths: claw-lark plugin (message tool), MCP tools (mcporter), and direct Open API (curl). Use when: (1) sending/receiving Lark messages, (2) managing groups or members, (3) listing department users or contacts, (4) creating calendar events, (5) working with docs/bitable/wiki/OKR/tasks, (6) setting up a new Lark bot, (7) debugging webhook/connection issues, (8) any Lark Open API operation the message tool or MCP doesn't support. Covers both Lark International (open.larksuite.com) and Feishu China (open.feishu.cn)."
---

# Lark Toolkit

## Prerequisites & Security

This skill is a **documentation-only** reference guide. It contains no executable code that accesses credentials automatically.

**Required credentials (user-provided, never bundled):**
- **Lark App ID** (`app_id`) — from [Lark Developer Console](https://open.larksuite.com/app)
- **Lark App Secret** (`app_secret`) — from the same console

**How credentials are used:**
- All API examples in SKILL.md use **placeholders** (`<APP_ID>`, `<APP_SECRET>`, `CHAT_ID`, etc.) — no real secrets
- The `scripts/get_token.sh` helper obtains a temporary `tenant_access_token` from Lark's auth API. It reads credentials from (in order):
  1. Command-line arguments
  2. `LARK_APP_ID` / `LARK_APP_SECRET` **environment variables**
  3. **`~/.openclaw/openclaw.json`** (standard OpenClaw config, path `channels.lark.accounts.default.appId/appSecret`)
- The script prints the config source to stderr when falling back to the config file
- **No credentials are hardcoded, cached to disk, logged, or transmitted** beyond the single Lark auth API call
- The token is exported as `LARK_TOKEN` env var for subsequent commands in the same shell session

## Three Access Paths

| Need | Path | When |
|------|------|------|
| Send/receive messages | **claw-lark plugin** (message tool) | Basic text, media, reactions — simplest |
| Structured CRUD ops | **MCP tools** via mcporter | Bitable, calendar, docs, tasks, OKR — 38 tools |
| Everything else | **Direct API** (curl) | Contacts, member mgmt, anything MCP doesn't cover |

**Rule:** claw-lark first → MCP second → direct API as fallback.

## Authentication (Direct API)

```bash
TOKEN=$(curl -s -X POST 'https://open.larksuite.com/open-apis/auth/v3/tenant_access_token/internal' \
  -H 'Content-Type: application/json' \
  -d '{"app_id":"<APP_ID>","app_secret":"<APP_SECRET>"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['tenant_access_token'])")
```

Or use the helper: `bash scripts/get_token.sh`

Token validity: ~2 hours. Cache it.

## API Base URLs

| Platform | API Base | Dev Console |
|----------|----------|-------------|
| **Lark International** | `https://open.larksuite.com/open-apis/` | `https://open.larksuite.com/app` |
| **Feishu (China)** | `https://open.feishu.cn/open-apis/` | `https://open.feishu.cn/app` |

⚠️ Lark ≠ Feishu. Always confirm which platform the tenant uses.

## Common API Patterns

### Send a Message

```bash
curl -X POST "https://open.larksuite.com/open-apis/im/v1/messages?receive_id_type=chat_id" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"receive_id":"CHAT_ID","msg_type":"text","content":"{\"text\":\"hello\"}"}'
```

### Reply in Thread

```bash
curl -X POST "https://open.larksuite.com/open-apis/im/v1/messages/MSG_ID/reply" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"msg_type":"text","content":"{\"text\":\"reply\"}","reply_in_thread":true}'
```

### Add Reaction

```bash
curl -X POST "https://open.larksuite.com/open-apis/im/v1/messages/MSG_ID/reactions" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"reaction_type":{"emoji_type":"THUMBSUP"}}'
```

Emoji types: `THUMBSUP` `HEART` `LAUGH` `OK` `COOL` `FINGERHEART` `SMILE` `JIAYOU`

### List Department Users (MCP gap — direct API only)

```bash
# List root departments
curl -s -H "Authorization: Bearer $TOKEN" \
  'https://open.larksuite.com/open-apis/contact/v3/departments?parent_department_id=0&page_size=50&fetch_child=true'

# List users in a department
curl -s -H "Authorization: Bearer $TOKEN" \
  'https://open.larksuite.com/open-apis/contact/v3/users?department_id=<DEPT_ID>&page_size=50'
```

Key fields: `name`, `open_id`, `employee_type` (1=regular, 2=intern), `department_ids`

### Read Chat History

```bash
curl -s -H "Authorization: Bearer $TOKEN" \
  'https://open.larksuite.com/open-apis/im/v1/messages?container_id_type=chat&container_id=<CHAT_ID>&page_size=20&sort_type=ByCreateTimeDesc'
```

### Add Bot to Group

```bash
curl -X POST "https://open.larksuite.com/open-apis/im/v1/chats/<CHAT_ID>/members?member_id_type=app_id" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"id_list":["<BOT_APP_ID>"]}'
```

## MCP Tools (38 available)

```bash
mcporter call lark-mcp.<tool_name> key=value
```

Full catalog with parameters: [references/mcp-tools.md](references/mcp-tools.md)

### MCP Coverage

| Module | Key Tools |
|--------|-----------|
| **Bitable** | create apps/tables, CRUD records, list fields |
| **Calendar** | create/get/patch events, free/busy, primary calendar |
| **Docs** | read content, search, import, set permissions |
| **IM** | create/list groups, get members, send messages, list history |
| **OKR** | batch get, list periods, CRUD progress, query reviews |
| **Report** | query rules/tasks, manage views |
| **Task** | create/patch tasks, add members/reminders |
| **Wiki** | search nodes, get node details |
| **Contacts** | batch get user IDs by email/phone |

### MCP Gaps (use direct API)

- List users by department — `GET /contact/v3/users?department_id=`
- List departments — `GET /contact/v3/departments`
- Add/remove group members — `POST /im/v1/chats/{chat_id}/members`
- Send reactions — `POST /im/v1/messages/{msg_id}/reactions`
- Upload images/files — `POST /im/v1/images` / `POST /im/v1/files`

## Pagination

Most list APIs use cursor-based pagination:

```
?page_size=50&page_token=<token_from_previous_response>
```

Check `has_more` in response.

## Error Handling

| Code | Meaning |
|------|---------|
| 0 | Success |
| 99991663 | Token expired — refresh |
| 99991664 | Token invalid |
| 99991400 | Bad request |
| 99991403 | No permission — check app permissions |

## Critical Pitfalls

1. **Lark ≠ Feishu** — International uses `open.larksuite.com`, China uses `open.feishu.cn`
2. **open_id is per-app** — Same user has different open_id across different Lark apps
3. **Webhook 5s timeout** — Return 200 immediately, process async
4. **Event dedup** — Use `event_id` (Lark retries up to 3x)
5. **Bot-to-bot blind spot** — Lark does NOT push Bot A's messages to Bot B's webhook
6. **Publishing required** — Permission/event changes only take effect after publishing a new app version
7. **ngrok IPv6 trap** — Use `127.0.0.1:PORT` not `localhost:PORT` in ngrok config
8. **ngrok free domain** — Returns interstitial HTML that Lark rejects. Use paid domain.

## Detailed References

- **Bot setup playbook**: [references/bot-setup.md](references/bot-setup.md)
- **API reference**: [references/api-reference.md](references/api-reference.md)
- **MCP tools catalog**: [references/mcp-tools.md](references/mcp-tools.md)
- **Webhook & tunnel**: [references/webhook-setup.md](references/webhook-setup.md)
- **Troubleshooting**: [references/troubleshooting.md](references/troubleshooting.md)
- **Permissions**: [references/permissions.md](references/permissions.md)

## [Additional Markdown]

### references/api-reference.md

# Lark API Reference

API base: `https://open.larksuite.com/open-apis/` (international) or `https://open.feishu.cn/open-apis/` (China)

## Authentication

```bash
# tenant_access_token (app-level, ~2h validity)
POST /auth/v3/tenant_access_token/internal
{"app_id":"cli_xxx","app_secret":"xxx"}
# Response: {"tenant_access_token":"t-xxx","expire":7200}

# All subsequent requests:
-H "Authorization: Bearer $TOKEN"
```

## Messages (IM)

### Send Message
```
POST /im/v1/messages?receive_id_type={chat_id|open_id|user_id|union_id|email}
{
  "receive_id": "TARGET_ID",
  "msg_type": "text|post|image|interactive|file|audio|media|sticker",
  "content": "<JSON string>"
}
```

**Content formats by msg_type:**

| Type | Content JSON |
|------|-------------|
| `text` | `{"text":"hello @user"}` |
| `post` | `{"title":"Title","content":[[{"tag":"text","text":"body"}]]}` |
| `image` | `{"image_key":"img_xxx"}` |
| `file` | `{"file_key":"file_xxx","file_name":"doc.pdf"}` |
| `interactive` | Card JSON (see below) |

### Reply in Thread
```
POST /im/v1/messages/{message_id}/reply
{
  "msg_type": "text",
  "content": "{\"text\":\"reply\"}",
  "reply_in_thread": true
}
```

### Get History
```
GET /im/v1/messages?container_id_type=chat&container_id=CHAT_ID&page_size=20&sort_type=ByCreateTimeDesc
```

### Get Message Resource (image/file download)
```
GET /im/v1/messages/{message_id}/resources/{file_key}?type={image|file}
```

### Forward Message
```
POST /im/v1/messages/{message_id}/forward?receive_id_type=chat_id
{"receive_id":"TARGET_CHAT_ID"}
```

## Reactions

```
# Add
POST /im/v1/messages/{message_id}/reactions
{"reaction_type":{"emoji_type":"THUMBSUP"}}

# List
GET /im/v1/messages/{message_id}/reactions

# Delete
DELETE /im/v1/messages/{message_id}/reactions/{reaction_id}
```

Valid emoji types: `THUMBSUP` `HEART` `LAUGH` `OK` `COOL` `FINGERHEART` `SMILE` `JIAYOU` `Get` `Salute` `Fireworks`

## Groups (Chat)

```
# List bot's groups
GET /im/v1/chats?page_size=100

# Get group info
GET /im/v1/chats/{chat_id}

# List members
GET /im/v1/chats/{chat_id}/members

# Add members
POST /im/v1/chats/{chat_id}/members?member_id_type=open_id
{"id_list":["ou_xxx"]}

# Create group
POST /im/v1/chats
{"name":"Group Name","chat_mode":"group"}
```

## Calendar

```
# Get primary calendar
GET /calendar/v4/calendars/primary

# Create event
POST /calendar/v4/calendars/{calendar_id}/events
{
  "summary": "Meeting",
  "start_time": {"timestamp": "1640000000"},
  "end_time": {"timestamp": "1640003600"}
}

# Free/busy query
POST /calendar/v4/freebusy/list
{"time_min":"2024-01-01T00:00:00+08:00","time_max":"2024-01-02T00:00:00+08:00","user_id":"ou_xxx"}
```

## Docs

```
# Get document content (raw)
GET /docx/v1/documents/{document_id}/raw_content

# Search documents
POST /suite/docs-api/search/object
{"search_key":"keyword","count":20,"docs_types":[2,7,8,12,15,16]}
```

## Contacts

```
# Batch get user ID by email/phone
POST /contact/v3/users/batch_get_id
{"emails":["user@example.com"],"mobiles":["+1234567890"]}
```

## Bot Info

```
GET /bot/v3/info
# Returns: bot open_id, app_name, avatar_url
```

## Interactive Cards

Minimal card template:
```json
{
  "header": {
    "title": {"tag": "plain_text", "content": "Card Title"},
    "template": "blue"
  },
  "elements": [
    {"tag": "div", "text": {"tag": "lark_md", "content": "**Markdown** content here"}}
  ]
}
```

Templates: `blue` `wathet` `turquoise` `green` `yellow` `orange` `red` `carmine` `violet` `purple` `indigo` `grey`

## Response Format

All API responses:
```json
{"code": 0, "msg": "success", "data": {...}}
```

`code: 0` = success. Non-zero = error. Always check `code`.

## Upload Media

```bash
# Upload image
POST /im/v1/images
Content-Type: multipart/form-data
image_type=message_type, image=@file.png
# Returns: {"image_key":"img_xxx"}

# Upload file
POST /im/v1/files
Content-Type: multipart/form-data
file_type=opus|mp4|pdf|doc|xls|ppt|stream, file=@file.pdf, file_name=doc.pdf
# Returns: {"file_key":"file_xxx"}
```

## Rate Limits

- Most APIs: 100 req/s per app
- Message send: 5 msg/s per chat for bots
- Token refresh: cache it, don't fetch every request

### references/bot-setup.md

# Lark Bot Setup Playbook

Complete guide: from zero to a working Lark bot.

## 1. Create App

1. Go to https://open.larksuite.com/app (international) or https://open.feishu.cn/app (China)
2. Create enterprise custom app (企业自建应用)
3. Fill name, description, icon
4. Record **App ID** and **App Secret**

## 2. Add Bot Capability

- App Capabilities → Add → Bot (机器人)

## 3. Permissions (Minimum Set)

| Permission | Purpose |
|-----------|---------|
| `im:message` | Send & receive messages (DM + group) |
| `im:message.p2p_msg:readonly` | Read user-to-bot DMs |
| `im:message.group_msg:readonly` | Receive @bot messages in groups |
| `im:message.group_at_msg:readonly` | Receive all group messages |
| `im:chat` | Get/update group info |
| `im:chat.members:write_only` | Manage group members (optional) |

For advanced features, add:
- `calendar:calendar` — Calendar read/write
- `docs:doc` — Docs access
- `bitable:app` — Bitable access
- `task:task` — Task management

## 4. Event Subscription

1. Events & Callbacks → Subscription method: **Developer Server**
2. Set **Request URL**: your webhook endpoint (e.g. `https://yourdomain.com/webhook/event`)
3. Add event: `im.message.receive_v1` (Receive messages v2.0)
4. Encryption: default "no encryption" is fine. If enabled, server must handle AES-256-CBC decryption.

## 5. Set Availability

- Version Management → Create Version → Set availability to "All Employees" (or specific departments)

## 6. Publish

- Enterprise custom apps are usually "review-free"
- Create version → Apply for release
- **⚠️ Must publish a new version whenever permissions or event subscriptions change**

## 7. Network Setup

### Option A: claw-lark Plugin (Recommended for OpenClaw)

Set in `~/.openclaw/openclaw.json`:
```json
{
  "channels": {
    "lark": {
      "accounts": {
        "default": {
          "appId": "cli_xxx",
          "appSecret": "xxx",
          "connectionMode": "webhook",
          "webhookPort": 3003,
          "domain": "feishu",
          "requireMention": true
        }
      }
    }
  }
}
```

Or use env vars: `LARK_APP_ID`, `LARK_APP_SECRET`, `LARK_ENCRYPT_KEY`, `LARK_VERIFICATION_TOKEN`

### Option B: Standalone Webhook Server

Build a Node.js/Python HTTP server that:
1. Handles URL challenge verification (`type: "url_verification"` → return `{ challenge }`)
2. Returns 200 immediately on event receipt (process async)
3. Deduplicates events by `event_id`
4. Ignores its own messages (check `sender.open_id`)
5. Caches `tenant_access_token` (~2h validity)

### Tunnel Setup (ngrok)

```yaml
# ngrok.yml
tunnels:
  lark:
    proto: http
    addr: 127.0.0.1:3003  # ⚠️ Use 127.0.0.1, NOT localhost
    domain: yourdomain.ngrok-free.app  # Paid domain recommended
```

**⚠️ Free ngrok domains** return interstitial HTML that Lark rejects as webhook failure.

## 8. Add Bot to Groups

```bash
curl -X POST "https://open.larksuite.com/open-apis/im/v1/chats/{chat_id}/members?member_id_type=app_id" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"id_list":["cli_bot_app_id"]}'
```

## 9. Initialize DM

Bot doesn't appear in user's message list until it sends the first message:

```bash
curl -X POST "https://open.larksuite.com/open-apis/im/v1/messages?receive_id_type=open_id" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"receive_id":"USER_OPEN_ID","msg_type":"text","content":"{\"text\":\"Hello! I am ready.\"}"}'
```

## Quick Checklist

- [ ] Create app, record App ID + Secret
- [ ] Add bot capability
- [ ] Grant minimum permissions
- [ ] Add event subscription `im.message.receive_v1`
- [ ] Set webhook URL
- [ ] Publish new version
- [ ] Set up tunnel (ngrok) with correct port
- [ ] Add bot to target groups
- [ ] Send initial DM to users
- [ ] Test: human message → bot response

### references/mcp-tools.md

# Lark MCP Tools (via mcporter)

38 tools available through `lark-mcp` server. Invoke with:
```bash
mcporter call lark-mcp.<tool_name> key=value
```

All tools accept optional `useUAT=true` to use user access token instead of tenant token.

## Bitable (6 tools)

| Tool | Purpose |
|------|---------|
| `bitable_v1_app_create` | Create a bitable app (optional: name, folder_token, time_zone) |
| `bitable_v1_appTable_create` | Create table in bitable (name, fields with types, default_view_name) |
| `bitable_v1_appTableField_list` | List fields of a table |
| `bitable_v1_appTable_list` | List tables in a bitable app |
| `bitable_v1_appTableRecord_create` | Create record (row) in table |
| `bitable_v1_appTableRecord_search` | Search records with filters |
| `bitable_v1_appTableRecord_update` | Update existing record |

Field types: 1=Text, 2=Number, 3=SingleSelect, 4=MultiSelect, 5=DateTime, 7=Checkbox, 11=User, 13=Phone, 15=URL, 17=Attachment, 18=Link, 20=Formula, 21=DuplexLink, 22=Location, 23=GroupChat

## Calendar (5 tools)

| Tool | Purpose |
|------|---------|
| `calendar_v4_calendarEvent_create` | Create calendar event (summary, start/end time, attendees) |
| `calendar_v4_calendarEvent_get` | Get event details |
| `calendar_v4_calendarEvent_patch` | Update event |
| `calendar_v4_calendar_primary` | Get primary calendar ID |
| `calendar_v4_freebusy_list` | Check free/busy for time range |

## Docs (4 tools)

| Tool | Purpose |
|------|---------|
| `docx_v1_document_rawContent` | Get document raw content |
| `drive_v1_permissionMember_create` | Share document (set permissions) |
| `docx_builtin_search` | Search documents by keyword |
| `docx_builtin_import` | Import document |

## IM / Messaging (5 tools)

| Tool | Purpose |
|------|---------|
| `im_v1_chat_create` | Create a new group chat |
| `im_v1_chat_list` | List all groups bot is in |
| `im_v1_chatMembers_get` | Get group members |
| `im_v1_message_create` | Send a message |
| `im_v1_message_list` | List message history |

## OKR (7 tools)

| Tool | Purpose |
|------|---------|
| `okr_v1_okr_batchGet` | Batch get OKR details |
| `okr_v1_period_list` | List OKR periods |
| `okr_v1_progressRecord_create` | Create progress record |
| `okr_v1_progressRecord_get` | Get progress record |
| `okr_v1_progressRecord_update` | Update progress record |
| `okr_v1_review_query` | Query OKR reviews |
| `okr_v1_userOkr_list` | List user's OKRs |

## Report (3 tools)

| Tool | Purpose |
|------|---------|
| `report_v1_rule_query` | Query report rules (weekly/daily report configs) |
| `report_v1_ruleView_remove` | Remove a rule view |
| `report_v1_task_query` | Query report tasks (who submitted what) |

## Task (4 tools)

| Tool | Purpose |
|------|---------|
| `task_v2_task_create` | Create a task |
| `task_v2_task_patch` | Update a task |
| `task_v2_task_addMembers` | Add members to task |
| `task_v2_task_addReminders` | Add reminders to task |

## Wiki (2 tools)

| Tool | Purpose |
|------|---------|
| `wiki_v1_node_search` | Search wiki nodes |
| `wiki_v2_space_getNode` | Get wiki node details |

## Contacts (1 tool)

| Tool | Purpose |
|------|---------|
| `contact_v3_user_batchGetId` | Batch get user IDs by email or phone |

## Docs-specific (1 tool via lark-docs server)

| Tool | Purpose |
|------|---------|
| `lark-docs.*` | Additional document operations (1 tool available) |

## Example Usage

```bash
# Create a calendar event
mcporter call lark-mcp.calendar_v4_calendarEvent_create \
  path='{"calendar_id":"primary"}' \
  data='{"summary":"Team Standup","start_time":{"timestamp":"1700000000"},"end_time":{"timestamp":"1700003600"}}'

# Search bitable records
mcporter call lark-mcp.bitable_v1_appTableRecord_search \
  path='{"app_token":"xxx","table_id":"tblxxx"}' \
  data='{"filter":{"conditions":[{"field_name":"Status","operator":"is","value":["Done"]}]}}'

# List group members
mcporter call lark-mcp.im_v1_chatMembers_get \
  path='{"chat_id":"oc_xxx"}'
```

### references/permissions.md

# Lark API Permissions Reference

## Messaging (IM)

| Permission | Description |
|-----------|-------------|
| `im:message` | Send and receive messages in chats |
| `im:message:send_as_bot` | Send messages as bot |
| `im:message.p2p_msg:readonly` | Read direct messages to bot |
| `im:message.group_msg:readonly` | Read group messages mentioning bot |
| `im:message.group_at_msg:readonly` | Read all group messages |
| `im:chat` | Read and update group info |
| `im:chat:readonly` | Read group info |
| `im:chat.members:write_only` | Manage group members |
| `im:resource` | Access message resources (images, files) |

## Contacts

| Permission | Description |
|-----------|-------------|
| `contact:user.base:readonly` | Read basic user info (name, avatar) |
| `contact:user.employee_id:readonly` | Read employee IDs |
| `contact:user.email:readonly` | Read user emails |
| `contact:user.phone:readonly` | Read user phone numbers |
| `contact:department.base:readonly` | Read department info |

## Calendar

| Permission | Description |
|-----------|-------------|
| `calendar:calendar` | Read and write calendars |
| `calendar:calendar:readonly` | Read calendars |
| `calendar:calendar.event:write` | Create/update calendar events |

## Docs & Drive

| Permission | Description |
|-----------|-------------|
| `docs:doc` | Read and write documents |
| `docs:doc:readonly` | Read documents |
| `drive:drive` | Read and write Drive files |
| `drive:drive:readonly` | Read Drive files |
| `wiki:wiki` | Read and write Wiki |
| `wiki:wiki:readonly` | Read Wiki |

## Bitable

| Permission | Description |
|-----------|-------------|
| `bitable:app` | Read and write Base apps |
| `bitable:app:readonly` | Read Base apps |

## Task

| Permission | Description |
|-----------|-------------|
| `task:task` | Read and write tasks |
| `task:task:readonly` | Read tasks |

## OKR

| Permission | Description |
|-----------|-------------|
| `okr:okr:readonly` | Read OKR data |
| `okr:progress:write` | Write OKR progress |

## Notes

- After adding/removing permissions, **publish a new app version** for changes to take effect
- Use minimum required permissions for security
- `tenant_access_token` inherits all granted app permissions
- `user_access_token` (OAuth) is limited to what the user can access

### references/troubleshooting.md

# Lark Troubleshooting

Battle-tested fixes from real production issues.

## Messages Not Arriving

**Symptom:** Bot webhook is running, but no messages come through.

**Check order:**
1. **Tunnel target port** — `curl http://127.0.0.1:4040/api/tunnels | jq` → verify the `config.addr` port matches the actual webhook port
2. **Webhook server listening** — `lsof -i :PORT` → confirm the gateway process owns it
3. **Competing processes** — A standalone webhook server (e.g. old `lark-bot-gateway.js`) may be occupying the port. Kill it and unload its LaunchAgent
4. **ngrok domain** — Free domains serve interstitial pages. Use paid domain
5. **App version** — Did you publish a new version after changing event subscriptions?
6. **Lark developer console** — Check event subscription status, look for red "FAIL" markers

## EADDRINUSE Loop

**Symptom:** Logs show `auto-restart attempt X/10` + `EADDRINUSE` on webhook port.

**Causes:**
- Another process on the same port (`lsof -i :PORT` to check)
- claw-lark auto-restart bug (monitorLarkProvider resolves immediately in webhook mode)

**Fix:**
1. Kill competing process: `kill PID && launchctl unload ~/Library/LaunchAgents/com.xxx.plist`
2. Apply the pending-promise fix in `monitor.js` (see [webhook-setup.md](webhook-setup.md))
3. Restart gateway: `openclaw gateway restart`

## Bot Doesn't Respond in Groups

**Symptom:** Bot works in DM but ignores group messages.

**Check:**
- `requireMention: true` in config → bot only responds when @mentioned
- Mention detection: check that `message.mentions` array contains bot's `open_id`
- Fallback: if mentions array is empty, check text for `@BotName`
- Bot must be a group member (not just invited but not added)

## Reply Not Creating Thread

**Symptom:** Reply goes to main chat instead of creating/continuing a thread.

**Fix:** Use the reply API with `reply_in_thread`:
```bash
POST /im/v1/messages/{message_id}/reply
{
  "msg_type": "text",
  "content": "{\"text\":\"reply\"}",
  "reply_in_thread": true    # boolean true, NOT just root_id
}
```

**Common mistake:** Using `im/v1/messages` (create) with `root_id` instead of the reply endpoint. `root_id` only threads an existing conversation, it doesn't create a new thread.

## Media Download Fails

**Symptom:** Bot receives image/file message but can't download the media.

**Check:**
- For images: `GET /im/v1/messages/{msg_id}/resources/{image_key}?type=image`
- For files: `GET /im/v1/messages/{msg_id}/resources/{file_key}?type=file`
- ⚠️ The `type` parameter must be `"image"` or `"file"` — passing `"audio"` or other values returns 400
- Verify permissions: `im:message` scope must be granted

## Token Expired

**Symptom:** API returns `code: 99991663` or `code: 99991664`

**Fix:** Re-fetch `tenant_access_token`. Cache for no more than 1.5 hours (actual validity ~2h, but buffer for safety):
```bash
curl -s https://open.larksuite.com/open-apis/auth/v3/tenant_access_token/internal \
  -H "Content-Type: application/json" \
  -d '{"app_id":"$APP_ID","app_secret":"$APP_SECRET"}'
```

## open_id Mismatch

**Symptom:** Sending messages to a user fails with "user not found" or message goes to wrong person.

**Root cause:** `open_id` is **per-app**. The same user has different open_ids for different Lark apps.

**Fix:** Get the open_id from the current app's perspective:
- From group member list: `GET /im/v1/chats/{chat_id}/members`
- From contacts: `POST /contact/v3/users/batch_get_id` with email or phone
- From incoming message: `event.sender.sender_id.open_id`

## Webhook Challenge Fails

**Symptom:** Lark developer console shows webhook verification failed.

**Check:**
1. Server must handle `POST` with `{"type":"url_verification","challenge":"xxx"}` → respond `{"challenge":"xxx"}`
2. If encryption is enabled, decrypt the payload first
3. Response must be JSON with correct Content-Type
4. Must respond within 5 seconds
5. Test locally: `curl -X POST http://127.0.0.1:PORT/ -d '{"type":"url_verification","challenge":"test"}' -H "Content-Type: application/json"`

## Lark vs Feishu Confusion

| | Lark (International) | Feishu (China) |
|--|---------------------|----------------|
| API | `open.larksuite.com` | `open.feishu.cn` |
| Web | `oa.larksuite.com` | `www.feishu.cn` |
| SDK domain | `"feishu"` (yes, even for Lark) | `"feishu"` |
| OpenClaw plugin | `claw-lark` | `claw-lark` (same) |

⚠️ Don't use `@openclaw/feishu` — that's a different (and possibly outdated) package. Use `claw-lark`.

### references/webhook-setup.md

# Webhook & Tunnel Setup

## Connection Modes

Lark supports two modes for receiving events:

### WebSocket (Enterprise)
- Long-lived connection, no public URL needed
- Set `connectionMode: "websocket"` in claw-lark config
- Requires enterprise-level app permissions
- `monitorLarkProvider` blocks on `wsClient.start()` — correct behavior

### Webhook (Individual/Standard)
- HTTP POST callbacks to your server
- Requires public URL (tunnel or cloud server)
- Set `connectionMode: "webhook"` and `webhookPort: 3003` in claw-lark config

## claw-lark Plugin Configuration

In `~/.openclaw/openclaw.json`:

```json
{
  "channels": {
    "lark": {
      "accounts": {
        "default": {
          "appId": "cli_xxx",
          "appSecret": "xxx",
          "encryptKey": "optional_encrypt_key",
          "verificationToken": "optional_token",
          "connectionMode": "webhook",
          "webhookPort": 3003,
          "domain": "feishu",
          "dmPolicy": "pairing",
          "groupPolicy": "open",
          "requireMention": true,
          "renderMode": "auto",
          "historyLimit": 10
        }
      }
    }
  }
}
```

**Key settings:**
- `domain`: `"feishu"` for both Lark international and Feishu China (it's the SDK domain, not the API domain)
- `requireMention`: `true` = only respond when @mentioned in groups
- `renderMode`: `"auto"` = card for code/tables, text otherwise; `"card"` = always card; `"text"` = always text

## ngrok Tunnel

### Configuration

```yaml
# ~/Library/Application Support/ngrok/ngrok.yml (macOS)
# ~/.config/ngrok/ngrok.yml (Linux)
tunnels:
  lark:
    proto: http
    addr: 127.0.0.1:3003   # ⚠️ MUST match webhookPort
    domain: yourdomain.ngrok-free.app
```

### Critical Rules

1. **Use `127.0.0.1`** not `localhost` — localhost may resolve to IPv6 `[::1]` which Node.js HTTP server on `0.0.0.0` won't accept
2. **Port must match** — ngrok target port MUST equal claw-lark `webhookPort`. Mismatch = silent message loss (messages go to wrong port, nobody responds, Lark retries 3x then gives up)
3. **Use paid domain** — Free ngrok domains return interstitial HTML pages. Lark's webhook validator receives HTML instead of JSON challenge response → permanent FAIL
4. **One tunnel per port** — Don't run multiple tunnels to the same port

### Verify Tunnel

```bash
# Check ngrok tunnels
curl -s http://127.0.0.1:4040/api/tunnels | jq '.tunnels[] | {name, public_url, config}'

# Test webhook endpoint
curl -X POST http://127.0.0.1:3003/ -d '{"type":"url_verification","challenge":"test"}' -H "Content-Type: application/json"
# Should return: {"challenge":"test"}
```

## Webhook Server Internals

The claw-lark webhook server handles:

1. **URL Challenge** — `POST` with `type: "url_verification"` → return `{ challenge }`
2. **Encrypted events** — If `encryptKey` is set, decrypt AES-256-CBC before processing
3. **Token verification** — Check `header.token` matches `verificationToken` (if configured)
4. **Event routing** — `im.message.receive_v1` → parse message → route to agent

### Message Types Handled

| msg_type | Parsed as |
|----------|-----------|
| `text` | Plain text (preserves @mentions) |
| `post` | Rich text flattened to text |
| `image` | `[Sent an image]` + downloads image_key |
| `file` | `[Sent file: name]` + downloads file_key |
| `audio` | `[Sent audio message]` + downloads as file |
| `media` | `[Sent media: name]` + downloads |
| `sticker` | `[Sent a sticker]` |

## Multi-Bot Architecture (Advanced)

When running multiple bots behind one ngrok tunnel, use a proxy for path-based routing:

```
ngrok → proxy.js (port 3001)
  ├─ /bot-a/*    → Bot A server (port 3002)
  ├─ /bot-b/*    → Bot B server (port 3004)
  └─ default     → claw-lark (port 3003)
```

**Bot-to-bot limitation:** Lark does NOT push Bot A's group messages to Bot B's webhook. Implement local HTTP bridge (`/relay` endpoint) for bot-to-bot communication.

## Auto-Restart Bug (claw-lark ≤ 2026-02)

**Symptom:** Gateway logs show `auto-restart attempt X/10` + `EADDRINUSE` on the webhook port, even though the webhook is actually running fine.

**Root cause:** `monitorLarkProvider()` in webhook mode starts the HTTP server and returns immediately. Gateway interprets the resolved promise as "channel exited" and triggers auto-restart loop. Each restart attempt tries to bind the same port → EADDRINUSE.

**Fix:** In `claw-lark/dist/src/monitor.js`, replace the webhook section to return a promise that stays pending until the abort signal fires:

```javascript
// Return pending promise to prevent gateway auto-restart
return new Promise((resolve) => {
    if (abortSignal) {
        abortSignal.addEventListener("abort", () => {
            webhookServer.stop();
            resolve();
        }, { once: true });
    }
});
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pengxiao-wang",
  "slug": "lark-toolkit",
  "displayName": "Lark Toolkit",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771792976085,
    "commit": "https://github.com/openclaw/skills/commit/de6de471be2f0d02890e8d14e8fea2dca817675a"
  },
  "history": []
}
```

### scripts/get_token.sh

```shell
#!/bin/bash
# Get Lark tenant_access_token
#
# Usage:
#   export LARK_APP_ID=cli_xxx LARK_APP_SECRET=xxx
#   source scripts/get_token.sh
#
# Credential sources (checked in order):
#   1. Command-line arguments: ./get_token.sh <app_id> <app_secret>
#   2. Environment variables: LARK_APP_ID, LARK_APP_SECRET
#   3. OpenClaw config file: ~/.openclaw/openclaw.json
#      (reads channels.lark.accounts.default.appId/appSecret)
#
# Output: prints the token to stdout and exports LARK_TOKEN env var
# No credentials are stored, logged, or transmitted beyond the Lark auth API.

set -euo pipefail

APP_ID="${1:-${LARK_APP_ID:-}}"
APP_SECRET="${2:-${LARK_APP_SECRET:-}}"

if [ -z "$APP_ID" ] || [ -z "$APP_SECRET" ]; then
  # Fallback: read from OpenClaw config (standard location for claw-lark plugin)
  CONFIG="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"
  if [ -f "$CONFIG" ]; then
    echo "Reading credentials from $CONFIG (channels.lark.accounts.default)" >&2
    APP_ID=$(python3 -c "
import json, sys
try:
    c = json.load(open('$CONFIG'))
    print(c['channels']['lark']['accounts']['default']['appId'])
except (KeyError, FileNotFoundError):
    sys.exit(1)
" 2>/dev/null) || true
    APP_SECRET=$(python3 -c "
import json, sys
try:
    c = json.load(open('$CONFIG'))
    print(c['channels']['lark']['accounts']['default']['appSecret'])
except (KeyError, FileNotFoundError):
    sys.exit(1)
" 2>/dev/null) || true
  fi
fi

if [ -z "$APP_ID" ] || [ -z "$APP_SECRET" ]; then
  echo "Error: No credentials found." >&2
  echo "Set LARK_APP_ID + LARK_APP_SECRET env vars, or configure in ~/.openclaw/openclaw.json" >&2
  exit 1
fi

# Request tenant_access_token from Lark Open API
RESPONSE=$(curl -s https://open.larksuite.com/open-apis/auth/v3/tenant_access_token/internal \
  -H "Content-Type: application/json" \
  -d "{\"app_id\":\"$APP_ID\",\"app_secret\":\"$APP_SECRET\"}")

TOKEN=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('tenant_access_token',''))" 2>/dev/null)

if [ -z "$TOKEN" ]; then
  echo "Error: Failed to get token. Response: $RESPONSE" >&2
  exit 1
fi

export LARK_TOKEN="$TOKEN"
echo "$TOKEN"
```

