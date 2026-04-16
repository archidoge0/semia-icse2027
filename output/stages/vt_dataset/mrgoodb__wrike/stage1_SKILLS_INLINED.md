---
name: wrike
description: Manage projects, tasks, and workflows via Wrike API. Create tasks, update statuses, and track work.
metadata: {"clawdbot":{"emoji":"📊","requires":{"env":["WRIKE_ACCESS_TOKEN"]}}}
---
# Wrike
Project management platform.
## Environment
```bash
export WRIKE_ACCESS_TOKEN="xxxxxxxxxx"
```
## List Folders
```bash
curl "https://www.wrike.com/api/v4/folders" -H "Authorization: Bearer $WRIKE_ACCESS_TOKEN"
```
## Create Task
```bash
curl -X POST "https://www.wrike.com/api/v4/folders/{folderId}/tasks" \
  -H "Authorization: Bearer $WRIKE_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "New Task", "status": "Active"}'
```
## List Tasks
```bash
curl "https://www.wrike.com/api/v4/tasks" -H "Authorization: Bearer $WRIKE_ACCESS_TOKEN"
```
## Links
- Docs: https://developers.wrike.com

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mrgoodb",
  "slug": "wrike",
  "displayName": "Wrike",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769780994539,
    "commit": "https://github.com/clawdbot/skills/commit/f82cb1d3590e806a2a1b6e19c5c3ff4affec610f"
  },
  "history": []
}
```

