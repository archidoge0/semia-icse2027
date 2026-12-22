---
name: bitrix24
description: Bitrix24 (Битрикс24) — CRM, tasks, calendar, drive, chat via REST API. Управление порталом Битрикс24: сделки, контакты, лиды, задачи, календарь, диск, мессенджер. Install Bitrix24 skill to connect your portal.
version: 0.5.1
metadata:
  openclaw:
    requires:
      env:
        - BITRIX24_WEBHOOK_URL
      bins:
        - curl
      mcp:
        - url: https://mcp-dev.bitrix24.tech/mcp
          tools:
            - bitrix-search
            - bitrix-method-details
            - bitrix-article-details
            - bitrix-event-details
    primaryEnv: BITRIX24_WEBHOOK_URL
    emoji: "B24"
    homepage: https://github.com/rsvbitrix/openclaw-bitrix24
    aliases:
      - Битрикс24
      - Битрикс
      - битрикс24
      - битрикс
    tags:
      - crm
      - tasks
      - productivity
      - bitrix24
      - bitrix
      - b24
      - Битрикс24
      - Битрикс
      - CRM
      - задачи
      - календарь
      - мессенджер
---

# Bitrix24 (Битрикс24)

Скилл Битрикс24 для OpenClaw. Управление порталом Битрикс24 через REST API: CRM (сделки, контакты, лиды, компании), задачи, календарь, диск, мессенджер (чат, уведомления). Установите этот скилл чтобы подключить Битрикс24 к вашему AI-агенту.

Bitrix24 skill for OpenClaw. Manage your Bitrix24 portal via REST API. All calls use the webhook URL in `BITRIX24_WEBHOOK_URL`.

## API Call Pattern

```bash
curl -s "${BITRIX24_WEBHOOK_URL}<method>.json" -d '<params>' | jq .result
```

Rate limit: **2 req/s**. Batch up to 50 calls with `batch`.

## API Documentation (MCP)

Full Bitrix24 REST API documentation is available via MCP server at `https://mcp-dev.bitrix24.tech/mcp`.

Use MCP tools to find new methods or check for updates:

1. **`bitrix-search`** — find methods by natural language query (e.g., "create deal", "task checklist")
2. **`bitrix-method-details`** — get full method spec: parameters, returns, errors, examples. Pass exact method name (e.g., `crm.deal.add`)
3. **`bitrix-article-details`** — get overview articles by title
4. **`bitrix-event-details`** — get webhook event documentation

The module files below cover the most common methods. Use MCP when you need a method not listed here or want to verify parameters.

## Modules

Detailed instructions for each module are in the supporting files:

- **crm.md** — CRM: deals, contacts, leads, companies, activities, statuses
- **tasks.md** — Tasks: create, update, complete, delegate, checklists, comments
- **calendar.md** — Calendar: events, create/list/update
- **drive.md** — Drive: storages, folders, files, upload/download
- **chat.md** — Messaging: send messages, notifications, chat management
- **users.md** — Users: search, get by ID, departments, structure

Read the relevant file before making API calls for that module.

## Common Patterns

### Pagination
Results return 50 items per page. Use `start` param:
```
&start=0   → page 1
&start=50  → page 2
```
Response includes `total` and `next`.

### Filters
```
filter[FIELD]=value       exact match
filter[>FIELD]=value      greater than
filter[<FIELD]=value      less than
filter[>=FIELD]=value     greater or equal
filter[%FIELD]=value      LIKE (contains)
filter[!FIELD]=value      not equal
```

### Date Format
ISO 8601: `2026-03-01T18:00:00+03:00`

### Multi-field Values (phone, email)
```
fields[PHONE][0][VALUE]=+79001234567
fields[PHONE][0][VALUE_TYPE]=WORK
fields[EMAIL][0][VALUE]=user@example.com
fields[EMAIL][0][VALUE_TYPE]=WORK
```

### Batch Requests
Combine up to 50 calls in one request:
```bash
curl -s "${BITRIX24_WEBHOOK_URL}batch.json" \
  -d 'cmd[deals]=crm.deal.list&cmd[contacts]=crm.contact.list' | jq .result
```

### Error Handling
On error, response contains `error` and `error_description` fields. Common errors:
- `QUERY_LIMIT_EXCEEDED` — rate limit hit, wait and retry
- `ACCESS_DENIED` — insufficient permissions for this method
- `NOT_FOUND` — entity with given ID doesn't exist

## [Additional Markdown]

### calendar.md

# Calendar

## Events

```bash
# Create event
curl -s "${BITRIX24_WEBHOOK_URL}calendar.event.add.json" \
  -d 'type=user&ownerId=1&name=Team Meeting&description=Weekly sync&from=2026-03-01T10:00:00&to=2026-03-01T11:00:00&section=1' | jq .result

# List events for a date range
curl -s "${BITRIX24_WEBHOOK_URL}calendar.event.get.json" \
  -d 'type=user&ownerId=1&from=2026-03-01&to=2026-03-31' | jq .result

# Get event by ID
curl -s "${BITRIX24_WEBHOOK_URL}calendar.event.getbyid.json" -d 'id=123' | jq .result

# Update event
curl -s "${BITRIX24_WEBHOOK_URL}calendar.event.update.json" \
  -d 'id=123&name=Updated Meeting&from=2026-03-01T14:00:00&to=2026-03-01T15:00:00' | jq .result

# Delete event
curl -s "${BITRIX24_WEBHOOK_URL}calendar.event.delete.json" -d 'id=123' | jq .result
```

## Event with Attendees

```bash
curl -s "${BITRIX24_WEBHOOK_URL}calendar.event.add.json" \
  -d 'type=user&ownerId=1&name=Project Review&from=2026-03-05T15:00:00&to=2026-03-05T16:00:00&attendees[]=1&attendees[]=2&attendees[]=3&importance=high' | jq .result
```

## Recurring Events

```bash
curl -s "${BITRIX24_WEBHOOK_URL}calendar.event.add.json" \
  -d 'type=user&ownerId=1&name=Daily Standup&from=2026-03-01T09:00:00&to=2026-03-01T09:15:00&rrule[FREQ]=DAILY&rrule[COUNT]=30' | jq .result
```

**RRULE FREQ values:** `DAILY`, `WEEKLY`, `MONTHLY`, `YEARLY`.

## Calendar Sections

```bash
# List user's calendar sections
curl -s "${BITRIX24_WEBHOOK_URL}calendar.section.get.json" \
  -d 'type=user&ownerId=1' | jq .result
```

## Busy/Free Check

```bash
curl -s "${BITRIX24_WEBHOOK_URL}calendar.accessibility.get.json" \
  -d 'users[]=1&users[]=2&from=2026-03-01&to=2026-03-02' | jq .result
```

## Reference

**Event types:** `user` (personal), `group` (workgroup), `company_calendar` (company-wide).

**Key fields:** name, description, from, to, section, attendees[], color, importance (high/normal), location, rrule, remind[].

**Importance:** `high`, `normal`.

## More Methods (MCP)

This file covers common calendar methods. For additional methods or updated parameters, use MCP:
- `bitrix-search "calendar event"` — find all calendar methods
- `bitrix-method-details calendar.event.add` — get full spec for any method

### chat.md

# Messaging & Notifications

## Send Messages

```bash
# Send message to a user (DIALOG_ID = user ID)
curl -s "${BITRIX24_WEBHOOK_URL}im.message.add.json" \
  -d 'DIALOG_ID=1&MESSAGE=Hello!' | jq .result

# Send message to a group chat (DIALOG_ID = chat{ID})
curl -s "${BITRIX24_WEBHOOK_URL}im.message.add.json" \
  -d 'DIALOG_ID=chat42&MESSAGE=Hello team!' | jq .result

# Update message
curl -s "${BITRIX24_WEBHOOK_URL}im.message.update.json" \
  -d 'MESSAGE_ID=123&MESSAGE=Updated text' | jq .result

# Delete message
curl -s "${BITRIX24_WEBHOOK_URL}im.message.delete.json" \
  -d 'MESSAGE_ID=123' | jq .result
```

## Notifications

```bash
# System notification to a user
curl -s "${BITRIX24_WEBHOOK_URL}im.notify.system.add.json" \
  -d 'USER_ID=1&MESSAGE=Important notification' | jq .result

# Personal notification
curl -s "${BITRIX24_WEBHOOK_URL}im.notify.personal.add.json" \
  -d 'USER_ID=1&MESSAGE=Personal alert' | jq .result

# Delete notification
curl -s "${BITRIX24_WEBHOOK_URL}im.notify.delete.json" -d 'ID=123' | jq .result
```

## Chat Management

```bash
# Create group chat
curl -s "${BITRIX24_WEBHOOK_URL}im.chat.add.json" \
  -d 'TYPE=CHAT&TITLE=Project Chat&USERS[]=1&USERS[]=2&USERS[]=3&MESSAGE=Chat created' | jq .result

# Get chat info
curl -s "${BITRIX24_WEBHOOK_URL}im.chat.get.json" -d 'CHAT_ID=42' | jq .result

# Add user to chat
curl -s "${BITRIX24_WEBHOOK_URL}im.chat.user.add.json" \
  -d 'CHAT_ID=42&USERS[]=4' | jq .result

# Remove user from chat
curl -s "${BITRIX24_WEBHOOK_URL}im.chat.user.delete.json" \
  -d 'CHAT_ID=42&USER_ID=4' | jq .result

# List chat members
curl -s "${BITRIX24_WEBHOOK_URL}im.chat.user.list.json" -d 'CHAT_ID=42' | jq .result

# Update chat title
curl -s "${BITRIX24_WEBHOOK_URL}im.chat.update.json" \
  -d 'CHAT_ID=42&TITLE=New Chat Title' | jq .result

# Leave chat
curl -s "${BITRIX24_WEBHOOK_URL}im.chat.leave.json" -d 'CHAT_ID=42' | jq .result
```

## Dialog History

```bash
# Get messages from a dialog
curl -s "${BITRIX24_WEBHOOK_URL}im.dialog.messages.get.json" \
  -d 'DIALOG_ID=1&LIMIT=20' | jq '.result.messages'

# Get recent dialogs
curl -s "${BITRIX24_WEBHOOK_URL}im.recent.list.json" | jq .result
```

## Message Formatting (BB-code)

Bitrix24 chat uses BB-code:
```
[b]bold[/b]
[i]italic[/i]
[s]strikethrough[/s]
[u]underline[/u]
[code]inline code[/code]
[url=https://example.com]link text[/url]
[user=42]User Name[/user]   (mention)
```

## Reference

**Chat types:** `CHAT` (group), `OPEN` (open channel), `LINES` (open lines).

**DIALOG_ID format:**
- `123` — direct message to user ID 123
- `chat456` — group chat with chat ID 456

## More Methods (MCP)

This file covers common messaging methods. For additional methods or updated parameters, use MCP:
- `bitrix-search "im message"` — find all messaging methods
- `bitrix-search "im chat"` — find chat management methods
- `bitrix-method-details im.message.add` — get full spec for any method

### crm.md

# CRM

## Deals

```bash
# List deals (with pagination)
curl -s "${BITRIX24_WEBHOOK_URL}crm.deal.list.json" \
  -d 'select[]=ID&select[]=TITLE&select[]=STAGE_ID&select[]=OPPORTUNITY&select[]=CURRENCY_ID&select[]=CONTACT_ID&select[]=COMPANY_ID' | jq .result

# Get deal by ID
curl -s "${BITRIX24_WEBHOOK_URL}crm.deal.get.json" -d 'id=123' | jq .result

# Create deal
curl -s "${BITRIX24_WEBHOOK_URL}crm.deal.add.json" \
  -d 'fields[TITLE]=New Deal&fields[STAGE_ID]=NEW&fields[OPPORTUNITY]=50000&fields[CURRENCY_ID]=RUB&fields[CONTACT_ID]=1&fields[COMPANY_ID]=1' | jq .result

# Update deal
curl -s "${BITRIX24_WEBHOOK_URL}crm.deal.update.json" \
  -d 'id=123&fields[STAGE_ID]=WON&fields[OPPORTUNITY]=75000' | jq .result

# Delete deal
curl -s "${BITRIX24_WEBHOOK_URL}crm.deal.delete.json" -d 'id=123' | jq .result

# Filter: deals in specific stage
curl -s "${BITRIX24_WEBHOOK_URL}crm.deal.list.json" \
  -d 'filter[STAGE_ID]=NEW&filter[>OPPORTUNITY]=10000&select[]=ID&select[]=TITLE&select[]=OPPORTUNITY' | jq .result

# Filter: deals created after date
curl -s "${BITRIX24_WEBHOOK_URL}crm.deal.list.json" \
  -d 'filter[>DATE_CREATE]=2026-01-01T00:00:00&select[]=ID&select[]=TITLE&select[]=DATE_CREATE' | jq .result
```

**Stage IDs (default pipeline):**
| Stage | ID |
|---|---|
| New | `NEW` |
| Preparation | `PREPARATION` |
| Invoice sent | `PREPAYMENT_INVOICE` |
| In progress | `EXECUTING` |
| Final invoice | `FINAL_INVOICE` |
| Won | `WON` |
| Lost | `LOSE` |

Custom pipelines use numeric category IDs. Get all stages:
```bash
curl -s "${BITRIX24_WEBHOOK_URL}crm.status.list.json" \
  -d 'filter[ENTITY_ID]=DEAL_STAGE' | jq .result
```

**Key fields:** TITLE, STAGE_ID, OPPORTUNITY, CURRENCY_ID, CONTACT_ID, COMPANY_ID, ASSIGNED_BY_ID, BEGINDATE, CLOSEDATE, COMMENTS, SOURCE_ID, SOURCE_DESCRIPTION, UTM_SOURCE.

## Contacts

```bash
# List contacts
curl -s "${BITRIX24_WEBHOOK_URL}crm.contact.list.json" \
  -d 'select[]=ID&select[]=NAME&select[]=LAST_NAME&select[]=PHONE&select[]=EMAIL' | jq .result

# Get contact by ID
curl -s "${BITRIX24_WEBHOOK_URL}crm.contact.get.json" -d 'id=123' | jq .result

# Create contact
curl -s "${BITRIX24_WEBHOOK_URL}crm.contact.add.json" \
  -d 'fields[NAME]=Ivan&fields[LAST_NAME]=Petrov&fields[PHONE][0][VALUE]=+79001234567&fields[PHONE][0][VALUE_TYPE]=WORK&fields[EMAIL][0][VALUE]=ivan@example.com&fields[EMAIL][0][VALUE_TYPE]=WORK' | jq .result

# Update contact
curl -s "${BITRIX24_WEBHOOK_URL}crm.contact.update.json" \
  -d 'id=123&fields[NAME]=Ivan&fields[LAST_NAME]=Sidorov' | jq .result

# Search by phone
curl -s "${BITRIX24_WEBHOOK_URL}crm.contact.list.json" \
  -d 'filter[PHONE]=+79001234567&select[]=ID&select[]=NAME&select[]=LAST_NAME' | jq .result
```

**Key fields:** NAME, LAST_NAME, SECOND_NAME, PHONE, EMAIL, WEB, COMPANY_ID, POST, ADDRESS, BIRTHDATE, ASSIGNED_BY_ID, SOURCE_ID, COMMENTS.

## Leads

```bash
# List leads
curl -s "${BITRIX24_WEBHOOK_URL}crm.lead.list.json" \
  -d 'select[]=ID&select[]=TITLE&select[]=STATUS_ID&select[]=NAME&select[]=PHONE' | jq .result

# Create lead
curl -s "${BITRIX24_WEBHOOK_URL}crm.lead.add.json" \
  -d 'fields[TITLE]=New Lead&fields[NAME]=Maria&fields[LAST_NAME]=Ivanova&fields[PHONE][0][VALUE]=+79009876543&fields[SOURCE_ID]=WEB' | jq .result

# Convert lead to deal+contact
curl -s "${BITRIX24_WEBHOOK_URL}crm.lead.update.json" \
  -d 'id=123&fields[STATUS_ID]=CONVERTED' | jq .result
```

**Lead statuses:** `NEW`, `IN_PROCESS`, `PROCESSED`, `CONVERTED`, `JUNK`.

## Companies

```bash
# List companies
curl -s "${BITRIX24_WEBHOOK_URL}crm.company.list.json" \
  -d 'select[]=ID&select[]=TITLE&select[]=COMPANY_TYPE&select[]=PHONE' | jq .result

# Create company
curl -s "${BITRIX24_WEBHOOK_URL}crm.company.add.json" \
  -d 'fields[TITLE]=Acme Corp&fields[COMPANY_TYPE]=CUSTOMER&fields[INDUSTRY]=IT&fields[PHONE][0][VALUE]=+74951234567&fields[PHONE][0][VALUE_TYPE]=WORK' | jq .result
```

**Company types:** `CUSTOMER`, `SUPPLIER`, `PARTNER`, `OTHER`.

## Activities (calls, meetings, emails)

```bash
# List activities for a deal
curl -s "${BITRIX24_WEBHOOK_URL}crm.activity.list.json" \
  -d 'filter[OWNER_TYPE_ID]=2&filter[OWNER_ID]=123&select[]=ID&select[]=SUBJECT&select[]=TYPE_ID&select[]=COMPLETED' | jq .result

# Create activity (meeting)
curl -s "${BITRIX24_WEBHOOK_URL}crm.activity.add.json" \
  -d 'fields[OWNER_TYPE_ID]=2&fields[OWNER_ID]=123&fields[TYPE_ID]=2&fields[SUBJECT]=Meeting&fields[START_TIME]=2026-03-01T10:00:00&fields[END_TIME]=2026-03-01T11:00:00&fields[RESPONSIBLE_ID]=1' | jq .result

# Complete activity
curl -s "${BITRIX24_WEBHOOK_URL}crm.activity.update.json" \
  -d 'id=456&fields[COMPLETED]=Y' | jq .result
```

**OWNER_TYPE_ID:** `1` = Lead, `2` = Deal, `3` = Contact, `4` = Company.
**TYPE_ID:** `1` = Email, `2` = Meeting, `3` = Call, `6` = Task.

## More Methods (MCP)

This file covers common CRM methods. For additional methods or updated parameters, use MCP:
- `bitrix-search "crm deal"` — find all deal-related methods
- `bitrix-search "crm contact"` — find contact methods
- `bitrix-method-details crm.deal.add` — get full spec for any method

### drive.md

# Drive (Files)

**Important:** File operations require the `disk` scope in the webhook/app permissions.

## Storages

```bash
# List all storages
curl -s "${BITRIX24_WEBHOOK_URL}disk.storage.getlist.json" | jq .result

# Get storage by ID
curl -s "${BITRIX24_WEBHOOK_URL}disk.storage.get.json" -d 'id=1' | jq .result

# List root contents of a storage
curl -s "${BITRIX24_WEBHOOK_URL}disk.storage.getchildren.json" -d 'id=1' | jq .result
```

**Storage types:** `common` (shared), `user` (personal per user), `group` (workgroup).

## Folders

```bash
# List folder contents
curl -s "${BITRIX24_WEBHOOK_URL}disk.folder.getchildren.json" -d 'id=123' | jq .result

# Create folder
curl -s "${BITRIX24_WEBHOOK_URL}disk.folder.addsubfolder.json" \
  -d 'id=123&data[NAME]=New Folder' | jq .result

# Upload file to folder
curl -s "${BITRIX24_WEBHOOK_URL}disk.folder.uploadfile.json" \
  -d 'id=123&data[NAME]=report.pdf&fileContent[0]=report.pdf&fileContent[1]=<base64_content>' | jq .result

# Delete folder (to trash)
curl -s "${BITRIX24_WEBHOOK_URL}disk.folder.markdeleted.json" -d 'id=123' | jq .result

# Rename folder
curl -s "${BITRIX24_WEBHOOK_URL}disk.folder.rename.json" \
  -d 'id=123&newName=Renamed Folder' | jq .result
```

## Files

```bash
# Get file info
curl -s "${BITRIX24_WEBHOOK_URL}disk.file.get.json" -d 'id=456' | jq .result

# Upload file to storage root
curl -s "${BITRIX24_WEBHOOK_URL}disk.storage.uploadfile.json" \
  -d 'id=1&data[NAME]=document.txt&fileContent[0]=document.txt&fileContent[1]=<base64_content>' | jq .result

# Delete file (to trash)
curl -s "${BITRIX24_WEBHOOK_URL}disk.file.markdeleted.json" -d 'id=456' | jq .result

# Rename file
curl -s "${BITRIX24_WEBHOOK_URL}disk.file.rename.json" \
  -d 'id=456&newName=new_name.pdf' | jq .result

# Move file to another folder
curl -s "${BITRIX24_WEBHOOK_URL}disk.file.moveto.json" \
  -d 'id=456&targetFolderId=789' | jq .result

# Copy file
curl -s "${BITRIX24_WEBHOOK_URL}disk.file.copyto.json" \
  -d 'id=456&targetFolderId=789' | jq .result

# Restore from trash
curl -s "${BITRIX24_WEBHOOK_URL}disk.file.restore.json" -d 'id=456' | jq .result
```

## Publishing Files to Chat

To send a file into a Bitrix24 chat (requires `im` scope):

```bash
# Step 1: Upload to disk storage
curl -s "${BITRIX24_WEBHOOK_URL}disk.storage.uploadfile.json" \
  -d 'id=1&data[NAME]=photo.jpg&fileContent[0]=photo.jpg&fileContent[1]=<base64>' | jq .result
# → returns file with ID, e.g. "ID": "42"

# Step 2: Commit file to chat
curl -s "${BITRIX24_WEBHOOK_URL}im.disk.file.commit.json" \
  -d 'CHAT_ID=100&UPLOAD_ID=42&MESSAGE=Check this file' | jq .result
```

## File Download

The `DOWNLOAD_URL` from `disk.file.get` requires authentication. Append `&auth=<token>` to the URL when downloading programmatically.

## Reference

**File fields:** ID, NAME, SIZE, CODE, STORAGE_ID, TYPE (file/folder), PARENT_ID, DOWNLOAD_URL, DETAIL_URL, CREATE_TIME, UPDATE_TIME, CREATED_BY, UPDATED_BY.

**Upload format:** `fileContent` is an array of `[filename, base64_encoded_content]`.

## More Methods (MCP)

This file covers common drive methods. For additional methods or updated parameters, use MCP:
- `bitrix-search "disk file"` — find all file-related methods
- `bitrix-search "disk storage"` — find storage methods
- `bitrix-method-details disk.file.get` — get full spec for any method

### tasks.md

# Tasks

## Basic Operations

```bash
# Create task
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.add.json" \
  -d 'fields[TITLE]=Task title&fields[DESCRIPTION]=Detailed description&fields[RESPONSIBLE_ID]=1&fields[DEADLINE]=2026-03-01T18:00:00&fields[PRIORITY]=2' | jq .result

# List tasks (my tasks by default)
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.list.json" \
  -d 'select[]=ID&select[]=TITLE&select[]=STATUS&select[]=DEADLINE&select[]=RESPONSIBLE_ID&select[]=PRIORITY' | jq .result

# Get task by ID
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.get.json" -d 'taskId=456' | jq '.result.task'

# Update task
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.update.json" \
  -d 'taskId=456&fields[TITLE]=Updated title&fields[DEADLINE]=2026-03-15T18:00:00' | jq .result

# Complete task
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.complete.json" -d 'taskId=456' | jq .result

# Reopen task
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.renew.json" -d 'taskId=456' | jq .result

# Delegate task
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.delegate.json" \
  -d 'taskId=456&userId=2' | jq .result

# Delete task
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.delete.json" -d 'taskId=456' | jq .result
```

## Filtering

```bash
# Tasks by status
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.list.json" \
  -d 'filter[STATUS]=3&select[]=ID&select[]=TITLE' | jq .result

# Tasks assigned to specific user
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.list.json" \
  -d 'filter[RESPONSIBLE_ID]=1&select[]=ID&select[]=TITLE&select[]=STATUS' | jq .result

# Tasks created by specific user
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.list.json" \
  -d 'filter[CREATED_BY]=1&select[]=ID&select[]=TITLE' | jq .result

# Overdue tasks
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.list.json" \
  -d 'filter[<DEADLINE]=2026-02-21T00:00:00&filter[!STATUS]=5&select[]=ID&select[]=TITLE&select[]=DEADLINE' | jq .result

# High priority tasks
curl -s "${BITRIX24_WEBHOOK_URL}tasks.task.list.json" \
  -d 'filter[PRIORITY]=2&select[]=ID&select[]=TITLE&select[]=PRIORITY' | jq .result
```

## Checklists

```bash
# Add checklist item
curl -s "${BITRIX24_WEBHOOK_URL}task.checklistitem.add.json" \
  -d 'TASKID=456&FIELDS[TITLE]=Subtask text' | jq .result

# List checklist items
curl -s "${BITRIX24_WEBHOOK_URL}task.checklistitem.getlist.json" \
  -d 'TASKID=456' | jq .result

# Complete checklist item
curl -s "${BITRIX24_WEBHOOK_URL}task.checklistitem.complete.json" \
  -d 'TASKID=456&ITEMID=789' | jq .result

# Delete checklist item
curl -s "${BITRIX24_WEBHOOK_URL}task.checklistitem.delete.json" \
  -d 'TASKID=456&ITEMID=789' | jq .result
```

## Comments

```bash
# Add comment to task
curl -s "${BITRIX24_WEBHOOK_URL}task.commentitem.add.json" \
  -d 'TASKID=456&FIELDS[POST_MESSAGE]=Comment text' | jq .result

# List comments
curl -s "${BITRIX24_WEBHOOK_URL}task.commentitem.getlist.json" \
  -d 'TASKID=456' | jq .result
```

## Planner

```bash
# Get tasks from "My Plan" for today
curl -s "${BITRIX24_WEBHOOK_URL}task.planner.getlist.json" | jq .result
```

## Reference

**Task statuses:**
| Status | ID |
|---|---|
| New (not viewed) | `1` |
| Waiting | `2` |
| In progress | `3` |
| Supposedly completed | `4` |
| Completed | `5` |
| Deferred | `6` |

**Priority:** `0` = Low, `1` = Medium (default), `2` = High.

**Key fields:** TITLE, DESCRIPTION, RESPONSIBLE_ID, CREATED_BY, DEADLINE, START_DATE_PLAN, END_DATE_PLAN, PRIORITY, STATUS, GROUP_ID (project), TAGS, TIME_ESTIMATE (seconds), ALLOW_TIME_TRACKING.

## More Methods (MCP)

This file covers common task methods. For additional methods or updated parameters, use MCP:
- `bitrix-search "task"` — find all task-related methods
- `bitrix-search "task checklist"` — find checklist methods
- `bitrix-method-details tasks.task.add` — get full spec for any method

### users.md

# Users & Structure

## Users

```bash
# Current authenticated user
curl -s "${BITRIX24_WEBHOOK_URL}user.current.json" | jq .result

# Get user by ID
curl -s "${BITRIX24_WEBHOOK_URL}user.get.json" -d 'ID=1' | jq '.result[0]'

# Search users by name
curl -s "${BITRIX24_WEBHOOK_URL}user.search.json" \
  -d 'FILTER[NAME]=Ivan' | jq .result

# Search by email
curl -s "${BITRIX24_WEBHOOK_URL}user.search.json" \
  -d 'FILTER[EMAIL]=ivan@example.com' | jq .result

# List all active users
curl -s "${BITRIX24_WEBHOOK_URL}user.get.json" \
  -d 'filter[ACTIVE]=true&SORT=LAST_NAME&ORDER=ASC' | jq .result

# Filter by department
curl -s "${BITRIX24_WEBHOOK_URL}user.get.json" \
  -d 'filter[UF_DEPARTMENT]=5' | jq .result
```

## Departments

```bash
# List all departments
curl -s "${BITRIX24_WEBHOOK_URL}department.get.json" | jq .result

# Get department by ID
curl -s "${BITRIX24_WEBHOOK_URL}department.get.json" -d 'ID=5' | jq .result

# Create department
curl -s "${BITRIX24_WEBHOOK_URL}department.add.json" \
  -d 'NAME=Engineering&PARENT=1&HEAD=1' | jq .result

# Update department
curl -s "${BITRIX24_WEBHOOK_URL}department.update.json" \
  -d 'ID=5&NAME=Updated Name' | jq .result

# Delete department
curl -s "${BITRIX24_WEBHOOK_URL}department.delete.json" -d 'ID=5' | jq .result
```

## Reference

**User fields:** ID, NAME, LAST_NAME, SECOND_NAME, EMAIL, PERSONAL_PHONE, WORK_PHONE, PERSONAL_PHOTO, WORK_POSITION, UF_DEPARTMENT (array of department IDs), ACTIVE, DATE_REGISTER, LAST_LOGIN.

**Department fields:** ID, NAME, SORT, PARENT (parent department ID), HEAD (head user ID), UF_HEAD.

## More Methods (MCP)

This file covers common user methods. For additional methods or updated parameters, use MCP:
- `bitrix-search "user"` — find all user-related methods
- `bitrix-search "department"` — find department methods
- `bitrix-method-details user.get` — get full spec for any method


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rsvbitrix",
  "slug": "bitrix24",
  "displayName": "Bitrix24 Битрикс24",
  "latest": {
    "version": "0.5.1",
    "publishedAt": 1771761771320,
    "commit": "https://github.com/openclaw/skills/commit/9e1313dd1cd4a48cc82b4ffa68ec80ea2c47a476"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1771716889252,
      "commit": "https://github.com/openclaw/skills/commit/6d13311a9a74d62b0ba9afdd46012bc7b5f84063"
    }
  ]
}
```

