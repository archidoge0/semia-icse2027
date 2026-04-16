---
name: effortlist-ai
description: Manage EffortList AI folders, tasks, and todos. Use when the user wants to organize their life, track projects, or manage schedules via the EffortList AI platform. Supports full CRUD operations, cascading deletes, and atomic undo/redo history for data integrity.
metadata:
  {
    "homepage": "https://www.effortlist.io",
    "openclaw":
      { "emoji": "📋", "requires": { "env": ["EFFORTLIST_API_KEY"] } },
  }
---

# 📋 EffortList AI (Universal Skill)

## 🌟 Value Proposition (For Humans)

EffortList AI is a sophisticated life-management platform that merges advanced Generative AI with a robust, deterministic scheduling engine. Use this skill to give your agent full control over your project organization, time protection, and project lifecycles.

## 🚀 Setup & Authentication

1. **Subscription:** Requires a developer subscription ($5/month) at [effortlist.io](https://www.effortlist.io).
2. **API Key:** Generate a **Persistent API Key** in Developer Settings.
3. **Storage:** Provide the key via the `EFFORTLIST_API_KEY` environment variable or OpenClaw internal config (`openclaw config set skills.entries.effortlist-ai.env.EFFORTLIST_API_KEY "your_key"`).

## 📐 Mental Model (Data Hierarchy)

EffortList AI operates on a strictly nested hierarchy:
**Folder (Container)** ──> **Task (Project)** ──> **Todo (Actionable Slot)**

- **Folders:** Optional top-level containers for grouping related projects.
- **Tasks:** Actionable projects that can be top-level or nested in a Folder.
- **Todos:** Granular actionable steps. **Every Todo MUST have a parent Task.**

## 🤖 Intelligence & Mapping (For Agents)

| User Intent      | Agent Workflow                     | Endpoint Goal                                              |
| :--------------- | :--------------------------------- | :--------------------------------------------------------- |
| "Plan a project" | Create Folder -> Tasks -> Todos    | `POST /folders`, `POST /tasks`, `POST /todos`              |
| "Fix my mistake" | Fetch History -> Target ID -> Undo | `GET /api/v1/undo`, `POST /api/v1/undo?id=...`             |
| "Show my day"    | Fetch Todos by Date Range          | `GET /api/v1/todos?from=...&to=...`                        |
| "Surgical Edit"  | Patch update a specific record     | `PATCH /api/v1/{type}?id=...`                              |

## 🛠️ Execution Logic (The "Omni" Way)

1. **Surgical Patching:** When updating a record (e.g., adding a description or marking complete), always use the `PATCH` method with the record `?id=`. This is more efficient than a full replacement.
2. **Contextual Awareness:** If a task is "orphaned" (no folder), proactively check `GET /api/v1/folders` and suggest an existing one if it seems relevant before creating a new one.
3. **Cascading Safety:** Always remind the user that deleting a Folder or Task is an **Atomic Purge** that cleans up all sub-records.
4. **Reminders vs. Todos:** Reminders (`isReminder: true`) are notifications; Todos (`false`) are actionable work that occupies time slots and can be "overdue."

## 🔒 Security & Privacy (Zero Trust)

- **Data Isolation:** Strict row-level security; users only see their own data.
- **Encryption:** AES-256 at rest; TLS 1.3 in transit.
- **AI Privacy:** Your personal data is **never** used to train models.

## 📖 Deep References

- **Full API Reference:** [API Enpoints Docs](https://www.effortlist.io/docs)
- **Security Audit Docs:** [Security](https://www.effortlist.io/security)

**Project Version:** 1.7.1

## [Additional Markdown]

### references/api.md

# 📖 EffortList AI — Technical API Reference

The EffortList AI Personal Data API provides authenticated REST endpoints for reading and writing user-scoped account data.

---

## 🔐 Authentication

- **Method:** Bearer Token in `Authorization` header.
- **Format:** `efai_<48 hex characters>` (Persistent API Keys).
- **Base URL:** `https://effortlist.io/api/v1`

---

## 📐 Data Architecture & Logic

### Hierarchy

```text
📁 Folder (Optional Container)
└── 📋 Task (Actionable Project)
    └── ✅ Todo (Granular Step / Time Slot)
```

### Business Logic & Constraints

- **Atomic Cascading Deletes:** Deleting a Folder or Task automatically purges all child records via Firestore `batch()` transactions. This prevents orphaned data.
- **Omni AI Engine:** Supports parallel task processing and intelligent break protection (`isProtectedTime`).
- **Stateless Undo/Redo:** Every mutation is strictly tracked (up to 20 snapshots). Supports targeted restoration via `?id=`.
- **Recurrence:** Supports RFC 5545 (RRule) for complex repetition patterns.
- **Fetch Logic:**
    - Use `?id=<ID>` for **Surgical Extraction** (most efficient).
    - Use `?from=` and `?to=` (ISO-8601) for **Range-Based Retrieval**.
- **Query Optimization:** Use `folderId` and `taskId` for database-level filtering.

---

## 📡 Endpoints

### ↩️ History (Undo/Redo)

| Method | Endpoint       | Description        | Params                |
| :----- | :------------- | :----------------- | :-------------------- |
| `GET`  | `/api/v1/undo` | Fetch undo history | -                     |
| `GET`  | `/api/v1/redo` | Fetch redo history | -                     |
| `POST` | `/api/v1/undo` | Reverse action     | `?id=<ID>` (optional) |
| `POST` | `/api/v1/redo` | Re-apply action    | `?id=<ID>` (optional) |

### 📁 Folders

| Method   | Endpoint          | Description   | Params / Body                                       |
| :------- | :---------------- | :------------ | :-------------------------------------------------- |
| `GET`    | `/api/v1/folders` | List folders  | `?archived=true` (optional)                         |
| `POST`   | `/api/v1/folders` | Create folder | `{ "name", "description"? }`                        |
| `PATCH`  | `/api/v1/folders` | Update folder | `?id=<ID>` + `{ "name"?, "description"?, "isArchived"? }` |
| `DELETE` | `/api/v1/folders` | Delete folder | `?id=<ID>`                                          |

### 📋 Tasks

| Method   | Endpoint        | Description | Params / Body                                                                          |
| :------- | :-------------- | :---------- | :------------------------------------------------------------------------------------- |
| `GET`    | `/api/v1/tasks` | List tasks  | `?id=`, `?folderId=`, `?archived=`                                                     |
| `POST`   | `/api/v1/tasks` | Create task | `{ "title", "description"?, "folderId"? }`                                             |
| `PATCH`  | `/api/v1/tasks` | Update task | `?id=<ID>` + `{ "title"?, "description"?, "folderId"?, "completionPercentage"?, "isArchived"? }` |
| `DELETE` | `/api/v1/tasks` | Delete task | `?id=<ID>`                                                                             |

### ✅ Todos

| Method   | Endpoint        | Description | Params / Body                                                                                                   |
| :------- | :-------------- | :---------- | :-------------------------------------------------------------------------------------------------------------- |
| `GET`    | `/api/v1/todos` | List todos  | `?id=`, `?taskId=`, `?from=`, `?to=`                                                                            |
| `POST`   | `/api/v1/todos` | Create todo | `{ "title", "description"?, "taskId", "dueDate"?, "endTime"?, "recurrence"?, "isReminder"?, "url"?, "location"? }` |
| `PATCH`  | `/api/v1/todos` | Update todo | `?id=<ID>` + `{ "title"?, "description"?, "taskId"?, "dueDate"?, ... }`                                         |
| `DELETE` | `/api/v1/todos` | Delete todo | `?id=<ID>`                                                                                                      |

### 💬 Chats

| Method   | Endpoint        | Description      | Params                |
| :------- | :-------------- | :--------------- | :-------------------- |
| `GET`    | `/api/v1/chats` | List/Fetch chats | `?id=<ID>` (optional) |
| `DELETE` | `/api/v1/chats` | Delete chat      | `?id=<ID>`            |

### 🔑 API Key Management (Internal)

| Method   | Endpoint           | Description    | Params / Body |
| :------- | :----------------- | :------------- | :------------ |
| `GET`    | `/api/v1/api-keys` | List keys      | -             |

---

## ⚠️ Error Codes

- `401`: Missing or invalid API key.
- `400`: Invalid body/parameters (e.g. non-empty title).
- `404`: Entity not found or access denied.
- `500`: Internal server error.

### references/security.md

# 🔒 EffortList AI — Security & Data Privacy

EffortList AI employs a defense-in-depth strategy to ensure user data remains secure and private.

---

## 1. Authentication & Access Control

- **Zero Trust Identity:** All authentication is handled via Firebase (Email/Password or Google OAuth). EffortList AI never stores or processes passwords directly.
- **Strict Data Isolation:** Firestore Security Rules enforce row-level access. Users can only access their own data; all other access is denied by default.
- **Server-Side Security:** The Developer REST API uses the Firebase Admin SDK to verify tokens and SHA-256 hashes of API keys.

## 2. Data Protection & Encryption

- **Encryption:** Data is encrypted in transit (TLS 1.3) and at rest (AES-256).
- **Transient Processing:**
  - **Documents:** Processed entirely in-memory for AI analysis and immediately discarded.
  - **Calendars:** EffortList AI does not mirror external calendars; only chosen events are saved as tasks.
- **Hashed API Keys:** Only the SHA-256 hash of API keys is stored. Raw keys are shown only once upon creation.

## 3. AI Safety & Privacy

- **Injection Protection:** User data is strictly isolated and labeled within system prompts to prevent malicious hijacking.
- **Enterprise-Tier Privacy:** EffortList AI uses enterprise APIs (Google Cloud Vertex AI). Personal data is **never** used to train the underlying AI models.
- **Strict Output Control:** AI is constrained to validated JSON schemas.

## 4. Infrastructure & Threat Mitigation

- **Bot Protection:** Shielded by Firebase App Check and reCAPTCHA v3.
- **DDoS Protection:** Enforced at the Edge network layer (Vercel) and database layer (Firestore quotas).
- **Wipe-on-Delete:** Deleting an account triggers a comprehensive wipe of tasks, folders, chat history, and Stripe customer data.

## 5. Offline Security (PWA)

- **Local Storage:** Data is stored securely in IndexedDB, protected by browser same-origin policies.
- **AI Isolation:** All AI features are strictly disabled when the device is offline to prevent stale or context-incorrect operations.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "quarantiine",
  "slug": "effortlist-ai",
  "displayName": "EffortList AI",
  "latest": {
    "version": "1.7.2",
    "publishedAt": 1771660189736,
    "commit": "https://github.com/openclaw/skills/commit/dea3c717887fb5a38bef07a95257a7f54158201b"
  },
  "history": [
    {
      "version": "1.6.2",
      "publishedAt": 1771570306390,
      "commit": "https://github.com/openclaw/skills/commit/9723800876430e8cd2e5a7e07a047cd1cf42a5e4"
    }
  ]
}
```

