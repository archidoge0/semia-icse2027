---
name: flowmind
description: Manage productivity with FlowMind — goals, tasks (with subtasks), notes, people, and tags via REST API. Use when the user wants to create, list, update, or delete goals, tasks, notes, contacts, or tags; manage focus/priorities; track progress; or organize their productivity workspace through FlowMind.
---

# FlowMind

[FlowMind](https://flowmind.life/) is a personalized productivity workspace that brings your goals, tasks, notes, and contacts together in one place. Unlike rigid project management tools, FlowMind adapts to how you actually think and work — linking tasks to bigger goals, tagging by energy level and focus needs, and giving you a clear view of what matters most right now. Beyond task management, FlowMind helps you nurture your network, schedule meetings, and track habits — all the pieces of a productive life that usually live in separate apps. Best of all, most features are accessible through natural language via AI, so you can manage your workflow just by saying what you need.

## Setup

Set these in your agent config or environment:
- `FLOWMIND_API_KEY` — Bearer token from your FlowMind account (Settings → API Keys)
- Base URL: `https://flowmind.life/api/v1`

All requests use `Authorization: Bearer <FLOWMIND_API_KEY>` and `Content-Type: application/json`.

## Quick Reference

### Goals
```
GET    /goals              — list (filter: status, category, pinned; sort: title, target_date, progress)
POST   /goals              — create (required: title)
GET    /goals/:id          — get
PATCH  /goals/:id          — update
DELETE /goals/:id          — delete
GET    /goals/:id/tasks    — list tasks for goal
```
Fields: title, description, status (active/completed/archived), category (business/career/health/personal/learning/financial), target_date, progress (0-100), pinned

### Tasks
```
GET    /tasks              — list (filter: status, priority, energy_level, goal_id, person_id, due_date_from/to, focused, focus_today)
POST   /tasks              — create (required: title)
GET    /tasks/:id          — get
PATCH  /tasks/:id          — update
DELETE /tasks/:id          — delete
GET    /tasks/:id/subtasks — list subtasks
POST   /tasks/:id/subtasks — create subtask
```
Fields: title, description, status (todo/in_progress/completed/archived), priority (low/medium/high/urgent), energy_level (low/medium/high), due_date, scheduled_time, goal_id, person_id, parent_task_id, estimated_minutes, actual_minutes, pinned, focused, focus_today, focus_order, icon

### Notes
```
GET    /notes    — list (filter: category, task_id, pinned)
POST   /notes    — create (required: title)
GET    /notes/:id
PATCH  /notes/:id
DELETE /notes/:id
```
Fields: title, content, category, task_id, is_protected, pinned

### People
```
GET    /people             — list (filter: relationship_type, tag_id, search)
POST   /people             — create (required: name)
GET    /people/:id
PATCH  /people/:id
DELETE /people/:id
GET    /people/:id/tags    — list tags
POST   /people/:id/tags    — add tag (body: {tag_id})
DELETE /people/:id/tags/:tagId
```
Fields: name, email, phone, company, role, relationship_type (business/colleague/friend/family/mentor/client/partner/other), notes, birth_month, birth_day, location, last_met_date

### Tags
```
GET    /tags    — list (sort: name, created_at)
POST   /tags    — create (required: name; optional: color)
GET    /tags/:id
PATCH  /tags/:id
DELETE /tags/:id
```

## Pagination & Sorting
- `page` (default 1), `limit` (default 20, max 100)
- `sort` field name, `order=asc|desc`

## Response Format
```json
{ "data": [...], "meta": { "pagination": { "page": 1, "limit": 20, "total": 42, "totalPages": 3, "hasMore": true } } }
```

## Error Handling
Errors return `{ "error": { "code": "...", "message": "...", "details": [] } }`. Codes: BAD_REQUEST, UNAUTHORIZED, NOT_FOUND, VALIDATION_ERROR, RATE_LIMITED.

## Common Workflows

**Daily focus**: `GET /tasks?focus_today=true` to see today's focus list. Toggle with `PATCH /tasks/:id { "focus_today": true }`.

**Goal tracking**: Create a goal, link tasks via `goal_id`, check progress with `GET /goals/:id`.

**Meeting prep**: `GET /people/:id` + `GET /tasks?person_id=:id` to review context before meetings.

For full API details, see [references/api.md](references/api.md).

## [Additional Markdown]

### references/api.md

# FlowMind API Reference

**Base URL:** `https://flowmind.life/api/v1`
**Auth:** Bearer token (`Authorization: Bearer <API_KEY>`)

## Goals

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /goals | List goals (filter: status, category, pinned; sort: created_at, updated_at, title, target_date, progress) |
| POST | /goals | Create goal (required: title; optional: description, status, category, target_date, progress, pinned) |
| GET | /goals/:id | Get a goal |
| PATCH | /goals/:id | Update a goal |
| DELETE | /goals/:id | Delete a goal |
| GET | /goals/:id/tasks | List tasks for a goal |

**Fields:** id, title, description, status (active/completed/archived), category (business/career/health/personal/learning/financial), target_date, progress (0-100), pinned, created_at, updated_at

## Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /tasks | List tasks (filter: status, priority, energy_level, goal_id, person_id, parent_task_id, due_date_from/to, pinned, focused, focus_today) |
| POST | /tasks | Create task (required: title) |
| GET | /tasks/:id | Get a task |
| PATCH | /tasks/:id | Update a task |
| DELETE | /tasks/:id | Delete a task |
| GET | /tasks/:id/subtasks | List subtasks |
| POST | /tasks/:id/subtasks | Create subtask |

**Fields:** id, title, description, status (todo/in_progress/completed/archived), priority (low/medium/high/urgent), energy_level (low/medium/high), due_date, scheduled_time, goal_id, person_id, parent_task_id, estimated_minutes, actual_minutes, pinned, focused, focus_today, focus_order, icon, created_at, updated_at

## Notes

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /notes | List notes (filter: category, task_id, pinned) |
| POST | /notes | Create note (required: title) |
| GET | /notes/:id | Get a note |
| PATCH | /notes/:id | Update a note |
| DELETE | /notes/:id | Delete a note |

**Fields:** id, title, content, category, task_id, is_protected, pinned, created_at

## People

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /people | List people (filter: relationship_type, tag_id, search) |
| POST | /people | Create person (required: name) |
| GET | /people/:id | Get a person |
| PATCH | /people/:id | Update a person |
| DELETE | /people/:id | Delete a person |
| GET | /people/:id/tags | List tags for person |
| POST | /people/:id/tags | Add tag to person (body: {tag_id}) |
| DELETE | /people/:id/tags/:tagId | Remove tag from person |

**Fields:** id, name, email, phone, company, role, relationship_type (business/colleague/friend/family/mentor/client/partner/other), notes, avatar_url, birth_month, birth_day, zodiac_sign, mbti_type, location, latitude, longitude, last_met_date, created_at, updated_at

## Tags

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /tags | List tags (sort: name, created_at) |
| POST | /tags | Create tag (required: name; optional: color) |
| GET | /tags/:id | Get a tag |
| PATCH | /tags/:id | Update a tag |
| DELETE | /tags/:id | Delete a tag |

**Fields:** id, name, color, created_at

## Common Parameters
- Pagination: `page` (default 1), `limit` (default 20, max 100)
- Sort order: `order=asc|desc` (default desc)
- Responses: `{ data: ..., meta: { pagination: { page, limit, total, totalPages, hasMore } } }`
- Errors: `{ error: { code, message, details[] } }`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fancygobot",
  "slug": "flowmind",
  "displayName": "FlowMind",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1769852295339,
    "commit": "https://github.com/clawdbot/skills/commit/9e4fcfebbc7df950312e97b68339453bdddfa440"
  },
  "history": []
}
```

