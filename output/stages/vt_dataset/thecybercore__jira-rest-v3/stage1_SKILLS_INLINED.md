# File: skills/jira-rest-v3/SKILL.md

# openClaw Skill — Jira Daily Work via ATREST (Jira Cloud REST API v3 + Jira Software Agile API)

## What this skill is for
Use this skill to perform everyday Jira work from openClaw:
- find/triage issues (JQL search)
- read/update issues (fields, assignee, status transition)
- create issues
- manage comments (list/add/update/delete)
- log time (worklogs)
- work with boards/backlogs/sprints (Jira Software Agile API)

This skill assumes Jira Cloud.

---

## Required environment variables (openclaw.json -> "env")
All variables MUST use the `ATREST_` prefix.

### Jira site + authentication
- `ATREST_JIRA_BASE_URL`
  - Example: `https://your-domain.atlassian.net`
  - Do NOT include a trailing slash.
- `ATREST_JIRA_AUTH_MODE`
  - `basic` (recommended for scripts) or `bearer`
- `ATREST_JIRA_EMAIL`
  - Required when `ATREST_JIRA_AUTH_MODE=basic`
- `ATREST_JIRA_API_TOKEN`
  - Required when `ATREST_JIRA_AUTH_MODE=basic`
- `ATREST_JIRA_BEARER_TOKEN`
  - Required when `ATREST_JIRA_AUTH_MODE=bearer`
- `ATREST_JIRA_USER_AGENT`
  - Example: `openClaw-jira-atrest/1.0`

### Defaults (optional but practical)
- `ATREST_JIRA_DEFAULT_PROJECT_KEY`
- `ATREST_JIRA_DEFAULT_ISSUE_TYPE`
  - Example: `Task`, `Bug`, `Story`
- `ATREST_JIRA_DEFAULT_BOARD_ID`
- `ATREST_JIRA_DEFAULT_MAX_RESULTS`
  - Example: `50`
- `ATREST_JIRA_DEFAULT_FIELDS`
  - Comma-separated list for search/read, e.g. `summary,status,assignee,priority,updated`

### Resilience (optional)
- `ATREST_HTTP_TIMEOUT_MS` (e.g. `30000`)
- `ATREST_HTTP_RETRY_MAX` (e.g. `3`)
- `ATREST_HTTP_RETRY_BACKOFF_MS` (e.g. `1000`)

See also: `refs/openclaw_env_example.json`.

---

## API base paths (two families)
1) Jira Cloud *Platform* REST API v3 (issues, comments, projects, users, worklogs, …)
- Base: `${ATREST_JIRA_BASE_URL}/rest/api/3`

2) Jira Software *Agile* REST API (boards, sprints, backlog, ranking, …)
- Base: `${ATREST_JIRA_BASE_URL}/rest/agile/1.0`

---

## Authentication rules (must follow)
### If AUTH_MODE = basic
- Use HTTP Basic Auth with **email + API token**.
- Either:
  - Set `Authorization: Basic base64(email:apiToken)`, or
  - Use the HTTP client’s built-in basic auth feature (username=email, password=api token).

### If AUTH_MODE = bearer
- Set `Authorization: Bearer ${ATREST_JIRA_BEARER_TOKEN}`

Never print secrets, never echo tokens into logs, never store tokens in repo.

---

## Rich-text fields (ADF)
Jira Cloud v3 uses Atlassian Document Format (ADF) for:
- issue `description`, `environment`, and textarea custom fields
- comment `body`
- worklog `comment`

When the user provides plain text, wrap it into minimal ADF.
See `refs/jira-json-quickref.md#adf-minimal`.

---

## ATREST request contract (openClaw)
When executing a command, perform an HTTP request with:
- method: GET|POST|PUT|DELETE
- url: `${ATREST_JIRA_BASE_URL} + path`
- headers:
  - `Accept: application/json`
  - `Content-Type: application/json` (for JSON bodies)
  - `User-Agent: ${ATREST_JIRA_USER_AGENT}` (if set)
  - `Authorization: ...` (per auth mode)
- query: object (encoded as querystring)
- body: object (JSON)

Always:
- handle pagination (see each command)
- handle 429 rate limits (respect `Retry-After` if present, then retry with backoff)
- handle 401/403 by reporting missing permissions/auth setup
- for destructive actions (delete), ask for explicit confirmation unless the user already asked to delete.

---

# Command Catalog

## 1) Projects & Users (Platform v3)

### jira.projects.search
- GET `/rest/api/3/project/search`
- Query: `startAt`, `maxResults`, (optional filters per Jira)
- Use for: selecting a project id/key, listing available projects.
- Output: id, key, name, projectTypeKey/style if available.

### jira.users.search
- GET `/rest/api/3/user/search`
- Query: `query` (string), optional pagination params supported by Jira
- Use for: resolving a person name/email fragment into `accountId`.

---

## 2) Issue search & read (Platform v3)

### jira.issues.searchJql (Enhanced search)
- GET `/rest/api/3/search/jql`  (or POST for very long JQL)
- Query: `jql`, `nextPageToken`, `maxResults`, `fields[]`, `expand`, `properties[]`, `fieldsByKeys`, `failFast`, `reconcileIssues[]`
- Pagination: use `nextPageToken` until `isLast=true`.
- Default: use `ATREST_JIRA_DEFAULT_MAX_RESULTS` and `ATREST_JIRA_DEFAULT_FIELDS` if provided.
- Output: list of issues with key fields.

### jira.issues.get
- GET `/rest/api/3/issue/{issueIdOrKey}`
- Query: `fields` (comma-separated or array, depending on client), `expand`
- Output: key, summary, status, assignee, description (ADF), priority, labels, updated.

### jira.issues.changelog
- GET `/rest/api/3/issue/{issueIdOrKey}/changelog`
- Query: `startAt`, `maxResults`
- Output: recent changes (field, from, to, author, created).

---

## 3) Create & update issues (Platform v3)

### jira.issues.create
- POST `/rest/api/3/issue`
- Body: see `refs/jira-json-quickref.md#issue-create`
- Required fields: `project`, `issuetype`, `summary`
- Common optional: `description` (ADF), `priority`, `labels`, `assignee` (accountId)
- Output: created issue key + self link.

### jira.issues.edit
- PUT `/rest/api/3/issue/{issueIdOrKey}`
- Query: `notifyUsers`, `returnIssue`, `overrideScreenSecurity`, `overrideEditableFlag`, `expand`
- Body: `fields` and/or `update` (operations)
- Rule: transitions are NOT done here (use transitions endpoint).
- Body reference: `refs/jira-json-quickref.md#issue-edit`
- Output: 204 (no content) unless `returnIssue=true` (then return updated issue).

### jira.issues.assign
- PUT `/rest/api/3/issue/{issueIdOrKey}/assignee`
- Body: `{ "accountId": "..." }` (or `null` for unassigned where allowed)
- Use for: assigning to a user by accountId.
- Output: 204.

### jira.issues.transitions.list
- GET `/rest/api/3/issue/{issueIdOrKey}/transitions`
- Query: `expand`, optional filters supported by Jira
- Use for: retrieving available workflow transitions (and ids).
- Output: list transitions: id, name, to.status.

### jira.issues.transitions.apply
- POST `/rest/api/3/issue/{issueIdOrKey}/transitions`
- Body: `{ "transition": { "id": "X" }, ... }` optionally plus `update.comment.add` etc.
- Body reference: `refs/jira-json-quickref.md#issue-transition`
- Output: 204.

### jira.issues.delete  (destructive)
- DELETE `/rest/api/3/issue/{issueIdOrKey}`
- Query: `deleteSubtasks` (optional)
- Require explicit user intent before calling.
- Output: 204.

---

## 4) Comments (Platform v3)

### jira.comments.list
- GET `/rest/api/3/issue/{issueIdOrKey}/comment`
- Query: `startAt`, `maxResults`, `orderBy`, `expand`
- Output: comment id, author, created/updated, body (ADF), visibility.

### jira.comments.add
- POST `/rest/api/3/issue/{issueIdOrKey}/comment`
- Body: `{ "body": <ADF>, "visibility": <optional>, "properties": <optional> }`
- Body reference: `refs/jira-json-quickref.md#comment-add`
- Output: created comment (id, timestamps, body).

### jira.comments.update
- PUT `/rest/api/3/issue/{issueIdOrKey}/comment/{id}`
- Body: same shape as add (body/visibility/properties)
- Output: updated comment.

### jira.comments.delete  (destructive)
- DELETE `/rest/api/3/issue/{issueIdOrKey}/comment/{id}`
- Require explicit user intent before calling.
- Output: 204.

---

## 5) Worklogs (Platform v3)

### jira.worklogs.list
- GET `/rest/api/3/issue/{issueIdOrKey}/worklog`
- Output: worklog entries (id, author, started, timeSpentSeconds, comment ADF).

### jira.worklogs.add
- POST `/rest/api/3/issue/{issueIdOrKey}/worklog`
- Body reference: `refs/jira-json-quickref.md#worklog-add`
- Output: created worklog.

---

## 6) Boards & Sprints (Agile API)

### jira.boards.list
- GET `/rest/agile/1.0/board`
- Query: `startAt`, `maxResults`, filters like `type`, `name`, `projectKeyOrId`, etc.
- Output: board id, name, type.

### jira.boards.get
- GET `/rest/agile/1.0/board/{boardId}`
- Output: board details (location, type).

### jira.boards.backlog
- GET `/rest/agile/1.0/board/{boardId}/backlog`
- Query: `startAt`, `maxResults`, `jql`, `fields`, `expand`
- Output: backlog issues.

### jira.boards.issues
- GET `/rest/agile/1.0/board/{boardId}/issue`
- Query: `startAt`, `maxResults`, `jql`, `fields`, `expand`
- Output: issues currently on the board (by board column mapping).

### jira.boards.sprints
- GET `/rest/agile/1.0/board/{boardId}/sprint`
- Query: `startAt`, `maxResults`, `state`
- Output: sprints (id, name, state, dates).

### jira.boards.sprint.issues
- GET `/rest/agile/1.0/board/{boardId}/sprint/{sprintId}/issue`
- Query: `startAt`, `maxResults`, optional filters
- Output: issues in that sprint (board view).

---

## 7) Sprint lifecycle (Agile API)

### jira.sprints.create
- POST `/rest/agile/1.0/sprint`
- Body reference: `refs/jira-json-quickref.md#sprint-create`
- Output: created sprint.

### jira.sprints.get
- GET `/rest/agile/1.0/sprint/{sprintId}`
- Output: sprint details.

### jira.sprints.update
- PUT `/rest/agile/1.0/sprint/{sprintId}`
- Body: full sprint object fields (note: missing fields become null!)
- Use for: rename, goal, start/close by state changes when allowed.

### jira.sprints.issues
- GET `/rest/agile/1.0/sprint/{sprintId}/issue`
- Output: sprint issues.

### jira.sprints.addIssues
- POST `/rest/agile/1.0/sprint/{sprintId}/issue`
- Body: `{ "issues": ["PROJ-1","PROJ-2", ...] }`
- Output: 204 on success.

---

## Output conventions (recommended)
When replying to the user after an API call:
- For issue lists: show `KEY — Summary (Status) [Assignee] updated <date>`
- For single issue: show key fields + the user-requested detail (description/comments/etc.)
- For updates/transitions: confirm what changed + resulting status/assignee

---

## Quickref — embedding app data into Jira issue text
For patterns and ready-to-copy ADF payload snippets (including an example for “ContentCraft: Mermaid Diagrams for Jira”), see:
- `refs/app-embedding-quickref.md`

---

## JSON references
- `refs/jira-json-quickref.md` (payload shapes, short parameter notes, ADF helper)
- `refs/jql-cheatsheet.md` (ready-to-use JQL patterns)
- `refs/openclaw_env_example.json` (env snippet)
- `refs/app-embedding-quickref.md` (how to embed app data into Jira text bodies; includes ContentCraft Mermaid example)

## [Additional Markdown]

### refs/app-embedding-quickref.md

# File: skills/jira-atrest/refs/app-embedding-quickref.md

# App Embedding Quickref (Jira Cloud, ADF)

This quickref explains **generic patterns** to embed app-relevant “data blobs” into Jira issue **description/comments** via REST API v3 (ADF), plus a **concrete example** for a Mermaid-diagram app.

---

## 1) Generic: How to embed app data into Jira “text bodies”

### 1.1 Where apps typically read data from
Most Jira apps integrate via one (or more) of these data carriers:

1) **Issue description** (ADF)  
2) **Issue comments** (ADF)  
3) **Custom fields** (text/textarea fields, often ADF for textarea)  
4) **Issue entity properties** (structured JSON, not visible unless surfaced by an app)  
5) **Attachments** (files referenced from description/comments or consumed by the app)

If your integration goal is “put structured data somewhere apps can parse”, **ADF code blocks** are the most universal for descriptions/comments.

---

### 1.2 Recommended pattern: “Marker + ADF codeBlock”
Embed a *stable marker* line so parsers (humans + apps) can find the payload reliably.

**Human-readable pattern (recommended):**
- Paragraph: short label + identifier
- Code block: the payload (JSON/YAML/Mermaid/etc.)

#### ADF snippet: marker paragraph + JSON code block
```json
{
  "type": "doc",
  "version": 1,
  "content": [
    {
      "type": "paragraph",
      "content": [
        { "type": "text", "text": "APPDATA: my-app-key v1 (do not edit marker)" }
      ]
    },
    {
      "type": "codeBlock",
      "attrs": { "language": "json" },
      "content": [
        {
          "type": "text",
          "text": "{\n  \"schema\": 1,\n  \"feature\": \"triage\",\n  \"settings\": { \"mode\": \"auto\" }\n}\n"
        }
      ]
    }
  ]
}
```
**Notes**

- Keep the marker line consistent: e.g. `APPDATA: <appKey> v<schema>`.
- Put the *entire* machine payload in the codeBlock. Avoid inline JSON in paragraphs.

* * *

### 1.3 Supported “carrier types” inside ADF you’ll use often

- `paragraph` for headings/labels
- `codeBlock` for machine-readable payloads
- `panel` / `expand` when you want to hide details (still searchable/editable)
- `inlineCard` for “smart link” URLs (when you store a link to an external artifact)

#### ADF snippet: link out to an attachment/artifact (inlineCard)
```json
{
  "type": "inlineCard",
  "attrs": { "url": "https://example.invalid/artifacts/123" }
}
```

* * *

### 1.4 “Text to ADF” rules for openClaw automation

When the user provides plain text but you need reliable formatting:

- Convert text into ADF:

    - newlines =&gt; multiple `paragraph` nodes
    - long payload =&gt; `codeBlock` node
- Do **not** assume Markdown is rendered; store structured formatting as ADF.

* * *

### 1.5 Alternative pattern: Issue entity properties (structured JSON, not in text)

If you need data that should not clutter the description/comments, store JSON via:

- `PUT /rest/api/3/issue/{issueKey}/properties/{propertyKey}`

Pros:

- clean UI, structured

Cons:
- not visible unless the app reads it or you build a panel/report

Use this if:

- you control the consumer (your own app/automation), or
- the vendor app explicitly documents a property key contract.

* * *

## 2) Concrete example: ContentCraft — Mermaid Diagrams for Jira

### 2.1 What the user does in the UI (quick)

This app is commonly used by:

- opening an issue
- enabling the **“Diagrams”** panel
- creating/editing Mermaid diagrams in that panel’s editor/viewer

(If you want diagrams *rendered* by the app, you typically manage them through the app UI unless the vendor provides a dedicated API.)

* * *

### 2.2 openClaw automation-friendly approach (store Mermaid source in the issue body)

Even if the app renders diagrams in a panel, it’s often useful to keep Mermaid source in the **issue description or a comment** as a portable “source of truth”:

**Recommended “marker + mermaid code” embedding:**

- Paragraph marker: `DIAGRAM: mermaid (ContentCraft)`
- Code block with language `mermaid`

#### ADF payload: comment body that contains a Mermaid diagram

Use this as the `body` for:

- `POST /rest/api/3/issue/{issueKey}/comment`
```json
{
  "type": "doc",
  "version": 1,
  "content": [
    {
      "type": "paragraph",
      "content": [
        { "type": "text", "text": "DIAGRAM: mermaid (ContentCraft) — edit in Diagrams panel or update this block" }
      ]
    },
    {
      "type": "codeBlock",
      "attrs": { "language": "mermaid" },
      "content": [
        {
          "type": "text",
          "text": "graph TD\n  A[User] --> B[Jira Issue]\n  B --> C[Diagrams Panel]\n  C --> D[Rendered SVG]\n"
        }
      ]
    }
  ]
}
```

**Why this helps**

- Humans can read/edit Mermaid quickly.
- Source is searchable in Jira.
- You can keep it versioned alongside ticket discussion.

* * *

### 2.3 Practical “two-track” workflow (best of both worlds)

1. openClaw writes/updates the Mermaid source in description/comment (ADF codeBlock, `language=mermaid`).
2. The team uses the ContentCraft **Diagrams panel** to render, inspect, and present the diagram in a polished view.

* * *

### 2.4 Mermaid syntax reference (quick)

Use standard Mermaid syntax in the code block (flowcharts, sequence, gantt, etc.).

Keep diagrams small and composable; prefer multiple diagrams over one huge graph.

```
Wenn du willst, kann ich dir auch gleich **eine kurze Standard-„Helper“-Routine** (in Skill-Textform) ergänzen, die *Plaintext → ADF* (inkl. `codeBlock`-Escaping) beschreibt, damit Agenten das immer konsistent erzeugen.
::contentReference[oaicite:2]{index=2}
```

### refs/jira-json-quickref.md

# Jira JSON Quick Reference (short shapes + parameters)

## ADF minimal (plain text -> Jira rich text)
Use this wrapper for comment bodies, descriptions, textarea fields, and worklog comments.

### Shape
```json
{
  "type": "doc",
  "version": 1,
  "content": [
    {
      "type": "paragraph",
      "content": [
        { "type": "text", "text": "Hello world" }
      ]
    }
  ]
}
```

### Notes

- Multiple paragraphs =&gt; multiple `paragraph` items in `content`.
- Newlines inside a paragraph are not guaranteed to render as separate lines; prefer multiple paragraphs.

* * *

* * *

## Issue create — POST /rest/api/3/issue

### Minimal payload
```json
{
  "fields": {
    "project": { "key": "PROJ" },
    "issuetype": { "name": "Task" },
    "summary": "Short summary"
  }
}
```

### Common payload (everyday)
```json
{
  "fields": {
    "project": { "key": "PROJ" },
    "issuetype": { "name": "Task" },
    "summary": "Implement X",
    "description": {
      "type": "doc",
      "version": 1,
      "content": [
        { "type": "paragraph", "content": [{ "type": "text", "text": "Context and requirements..." }] }
      ]
    },
    "priority": { "name": "Medium" },
    "labels": ["automation", "openclaw"],
    "assignee": { "accountId": "ACCOUNT_ID" }
  },
  "update": {}
}
```

### Parameters (short)

- `fields.project`: `{ key }` or `{ id }`
- `fields.issuetype`: `{ name }` or `{ id }`
- `fields.summary`: string
- `fields.description`: ADF doc
- `fields.assignee.accountId`: string (Cloud uses accountId)
- `update`: optional operation-based updates (rare on create)

* * *

## Issue edit — PUT /rest/api/3/issue/{issueIdOrKey}

### Typical “set fields” edit
```json
{
  "fields": {
    "summary": "New summary",
    "labels": ["automation", "triage"]
  }
}
```

### Typical “operations” edit (update block)
```json
{
  "update": {
    "labels": [
      { "add": "needs-review" },
      { "remove": "wip" }
    ]
  }
}
```

### Parameters (short)

- `fields`: direct field replacement (strings, arrays, objects, ADF where required)
- `update`: operations such as `add`, `remove`, `set` depending on field type
- Query (useful):

    - `notifyUsers` (bool)
    - `returnIssue` (bool) to get updated issue back

* * *

## Issue transitions

### List transitions — GET /rest/api/3/issue/{issueIdOrKey}/transitions

No body. Use response to pick a `transition.id`.

### Apply transition — POST /rest/api/3/issue/{issueIdOrKey}/transitions
```json
{
  "transition": { "id": "5" },
  "update": {
    "comment": [
      {
        "add": {
          "body": {
            "type": "doc",
            "version": 1,
            "content": [
              { "type": "paragraph", "content": [{ "type": "text", "text": "Moved to Done." }] }
            ]
          }
        }
      }
    ]
  }
}
```

### Parameters (short)

- `transition.id`: required (string)
- `update.comment[].add.body`: ADF doc (optional)
- `fields`: optional field updates allowed by that transition screen

* * *

## Comments

### List — GET /rest/api/3/issue/{issueIdOrKey}/comment

No body.

### Add — POST /rest/api/3/issue/{issueIdOrKey}/comment
```json
{
  "body": {
    "type": "doc",
    "version": 1,
    "content": [
      { "type": "paragraph", "content": [{ "type": "text", "text": "Status update..." }] }
    ]
  },
  "visibility": {
    "type": "role",
    "value": "Administrators"
  }
}
```

### Update — PUT /rest/api/3/issue/{issueIdOrKey}/comment/{id}

Same shape as Add (body/visibility/properties).

### Parameters (short)

- `body`: ADF doc (required for add/update)
- `visibility`: optional restriction

    - typical: `{ "type": "role", "value": "<RoleName>" }` or group-based restriction
- `properties`: optional entity properties array

* * *

## Worklogs — POST /rest/api/3/issue/{issueIdOrKey}/worklog
```json
{
  "started": "2026-02-24T09:30:00.000+0100",
  "timeSpentSeconds": 3600,
  "comment": {
    "type": "doc",
    "version": 1,
    "content": [
      { "type": "paragraph", "content": [{ "type": "text", "text": "Implemented feature X." }] }
    ]
  }
}
```

### Parameters (short)

- `started`: timestamp string
- `timeSpentSeconds`: int
- `comment`: ADF doc (optional)
- `visibility`: optional

* * *

## JQL enhanced search — GET /rest/api/3/search/jql

### Example query parameters
```json
{
  "jql": "project = PROJ AND statusCategory != Done ORDER BY updated DESC",
  "maxResults": 50,
  "fields": ["summary", "status", "assignee", "priority", "updated"]
}
```

### Pagination

- Use `nextPageToken` from the response until `isLast=true`.

* * *

## Boards — GET /rest/agile/1.0/board

### Example query parameters
```json
{
  "maxResults": 50,
  "type": "scrum",
  "name": "Backend"
}
```

## Sprint create — POST /rest/agile/1.0/sprint
```json
{
  "name": "Sprint 42",
  "originBoardId": 123,
  "goal": "Ship feature X",
  "startDate": "2026-03-02T09:00:00.000+0100",
  "endDate": "2026-03-16T17:00:00.000+0100"
}
```

### Parameters (short)

- `name`: required
- `originBoardId`: required (int)
- `goal`: optional
- `startDate`, `endDate`: optional (but required to start sprint by state change later)

* * *

## Sprint add issues — POST /rest/agile/1.0/sprint/{sprintId}/issue
```json
{
  "issues": ["PROJ-101", "PROJ-102"]
}
```

### refs/jql-cheatsheet.md

# File: skills/jira-rest-v3/refs/jql-cheatsheet.md

# JQL Cheat Sheet (daily triage patterns)

## My open work
- `assignee = currentUser() AND statusCategory != Done ORDER BY priority DESC, updated DESC`

## Recently updated in a project
- `project = PROJ ORDER BY updated DESC`

## Unassigned issues
- `project = PROJ AND assignee IS EMPTY AND statusCategory != Done ORDER BY created DESC`

## “Needs review” label
- `project = PROJ AND labels = needs-review AND statusCategory != Done ORDER BY updated DESC`

## Updated in last 7 days
- `project = PROJ AND updated >= -7d ORDER BY updated DESC`

## Issues in a sprint (if Sprint field is present in your instance)
- `project = PROJ AND Sprint = "Sprint 42" ORDER BY Rank ASC`

## Text search
- `project = PROJ AND text ~ "timeout" ORDER BY updated DESC`

## Component-based triage
- `project = PROJ AND component = Backend AND statusCategory != Done ORDER BY priority DESC`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thecybercore",
  "slug": "jira-rest-v3",
  "displayName": "Jira REST API v3 Commons",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771946083438,
    "commit": "https://github.com/openclaw/skills/commit/b9096cbae277bf43592f979d5d8dee30f906db57"
  },
  "history": []
}
```

### manifest.json

```json
{
  "name": "jira-rest-v3-commons",
  "version": "1.0.0",
  "description": "Commonly used REST calls for operating openClaw with Jira API v3.",
  "entry": "SKILL.md",
  "capabilities": ["jira", "REST", "v3", "boards", "issues", "sprints"],
  "language": "en"
}
```

### refs/openclaw_env_example.json

```json
{
  "env": {
    "ATREST_JIRA_BASE_URL": "https://your-domain.atlassian.net",
    "ATREST_JIRA_AUTH_MODE": "basic",

    "ATREST_JIRA_EMAIL": "your.email@company.com",
    "ATREST_JIRA_API_TOKEN": "YOUR_JIRA_API_TOKEN",

    "ATREST_JIRA_BEARER_TOKEN": "",

    "ATREST_JIRA_USER_AGENT": "openClaw-jira-atrest/1.0",

    "ATREST_JIRA_DEFAULT_PROJECT_KEY": "PROJ",
    "ATREST_JIRA_DEFAULT_ISSUE_TYPE": "Gask",
    "ATREST_JIRA_DEFAULT_BOARD_ID": "123",
    "ATREST_JIRA_DEFAULT_MAX_RESULTS": "50",
    "ATREST_JIRA_DEFAULT_FIELDS": "summary,status,assignee,priority,updated",

    "ATREST_HTTP_TIMEOUT_MS": "30000",
    "ATREST_HTTP_RETRY_MAX": "3",
    "ATREST_HTTP_RETRY_BACKOFF_MS": "1000"
  }
}
```

