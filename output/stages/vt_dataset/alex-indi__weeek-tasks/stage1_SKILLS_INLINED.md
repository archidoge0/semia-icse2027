---
name: weeek-tasks
description: "Управление задачами WEEEK через Public API (Task Manager): получать список задач, создавать/обновлять/завершать задачи, перемещать между досками/колонками, получать список досок и колонок. Использовать при интеграции с WEEEK API и работе с задачами/досками/колонками."
---

# WEEEK задачи

## Быстрый старт

1. Установить переменные окружения:
   - `WEEEK_TOKEN` — токен авторизации
   - `WEEEK_USER_ID` — ваш ID в WEEEK (опционально)
2. Использовать `scripts/weeek_api.py` для операций.
3. Для справки по эндпоинтам читать `references/api.md`.

## Скрипт

### Получить задачи

```bash
python scripts/weeek_api.py list-tasks --day DD.MM.YYYY --board-id ID_доски --board-column-id ID_колонки
```

### Создать задачу

```bash
python scripts/weeek_api.py create-task --title "Задача" --day DD.MM.YYYY --no-locations
```

Если нужна привязка к проекту/доске — передать `project_id/board_id/board_column_id` или JSON:

```bash
python scripts/weeek_api.py create-task --title "Задача" --locations-json '[{"boardId":ID_доски,"boardColumnId":ID_колонки}]'
```

### Обновить задачу

```bash
python scripts/weeek_api.py update-task ID_задачи --title "Новый заголовок" --priority 2
```

### Завершить / вернуть

```bash
python scripts/weeek_api.py complete-task ID_задачи
python scripts/weeek_api.py uncomplete-task ID_задачи
```

### Переместить

```bash
python scripts/weeek_api.py move-board ID_задачи --board-id ID_доски
python scripts/weeek_api.py move-board-column ID_задачи --board-column-id ID_колонки
```

### Списки проектов/досок/колонок

```bash
python scripts/weeek_api.py list-projects
python scripts/weeek_api.py list-boards --project-id ID_проекта
python scripts/weeek_api.py list-board-columns --board-id ID_доски
```

ID можно получить через `list-projects`, `list-boards`, `list-board-columns`.

## Ограничения и вопросы

- Формат `day` в docs указан как `string`; точный формат подтвердить у пользователя.
- По умолчанию создаются «датные» задачи без привязки к проектам/доскам (`--no-locations`).
- Если задан `WEEEK_USER_ID`, он автоматически ставится в `userId` и `assignees` при создании.

## [Additional Markdown]

### references/api.md

# WEEEK Public API (извлечённые данные)

База: `https://api.weeek.net/public/v1`

## Задачи (Task Manager)

### Список задач
`GET /tm/tasks`
Параметры: `day`, `userId`, `projectId`, `completed`, `boardId`, `boardColumnId`, `type`, `priority`, `tags[]`, `search`, `perPage`, `offset`, `sortBy` (`name|type|priority|duration|overdue|created|date|start`, для desc — с `-`), `startDate`, `endDate` (оба в формате `dd.mm.yyyy` и обязательны вместе), `all`.

Ответ 200: `{ success: boolean, tasks: object[], hasMore: boolean }`

### Создать задачу
`POST /tm/tasks`
Тело: `locations` (object[] **required** в docs), `title`, `description`, `day`, `parentId`, `userId`, `type` (action|meet|call), `priority` (0..3), `customFields` (map id → value).

Пример `locations`: `{ "projectId": 5, "boardId": 19, "boardColumnId": 58 }`

На практике у пользователя есть задачи без `locations`. В скрипте это поддержано через `--no-locations` (передаётся пустой массив).

### Обновить задачу
`PUT /tm/tasks/{id}`
Тело: `title`, `priority`, `type`, `startDate`, `dueDate`, `startDateTime`, `dueDateTime`, `duration`, `tags`, `customFields`.

### Завершить / возобновить
`POST /tm/tasks/{id}/complete`
`POST /tm/tasks/{id}/uncomplete`

### Перемещение
`POST /tm/tasks/{id}/board` (body: `boardId`)
`POST /tm/tasks/{id}/board-column` (body: `boardColumnId`)

## Доски

### Список досок
`GET /tm/boards` (query: `projectId`)

## Колонки досок

### Список колонок
`GET /tm/board-columns` (query: `boardId`)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alex-indi",
  "slug": "weeek-tasks",
  "displayName": "weeek-tasks",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770065306990,
    "commit": "https://github.com/clawdbot/skills/commit/5dd9a222898253b01c66557292b6ec0336810984"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "@openclaw/weeek-tasks",
  "version": "1.0.0",
  "description": "WEEEK задачи через Public API",
  "keywords": ["weeek", "tasks", "api", "integration"],
  "author": "alex-indi",
  "license": "MIT",
  "openclaw": {
    "skill": {
      "name": "weeek-tasks",
      "type": "script",
      "scripts": {
        "weeek_api": "./scripts/weeek_api.py"
      }
    }
  }
}
```

### scripts/weeek_api.py

```python
#!/usr/bin/env python3
import os
import json
import argparse
import urllib.parse
import urllib.request

BASE_URL = "https://api.weeek.net/public/v1"


def request(method, path, params=None, body=None):
    token = os.environ.get("WEEEK_TOKEN")
    if not token:
        raise SystemExit("WEEEK_TOKEN не задан в окружении")

    url = BASE_URL + path
    if params:
        query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None}, doseq=True)
        url = url + ("?" + query if query else "")

    data = None
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    if body is not None:
        data = json.dumps(body).encode("utf-8")

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req) as resp:
        raw = resp.read().decode("utf-8")
        if not raw:
            return None
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return raw


def cmd_list_tasks(args):
    params = {
        "day": args.day,
        "userId": args.user_id,
        "projectId": args.project_id,
        "completed": args.completed,
        "boardId": args.board_id,
        "boardColumnId": args.board_column_id,
        "type": args.type,
        "priority": args.priority,
        "tags": args.tags,
        "search": args.search,
        "perPage": args.per_page,
        "offset": args.offset,
        "sortBy": args.sort_by,
        "startDate": args.start_date,
        "endDate": args.end_date,
        "all": args.all,
    }
    print(json.dumps(request("GET", "/tm/tasks", params=params), ensure_ascii=False, indent=2))


def cmd_create_task(args):
    locations = None
    if args.locations_json:
        locations = json.loads(args.locations_json)
    elif args.board_id or args.board_column_id or args.project_id:
        loc = {}
        if args.project_id is not None:
            loc["projectId"] = args.project_id
        if args.board_id is not None:
            loc["boardId"] = args.board_id
        if args.board_column_id is not None:
            loc["boardColumnId"] = args.board_column_id
        locations = [loc]
    elif args.no_locations:
        locations = []

    default_user_id = os.environ.get("WEEEK_USER_ID")
    user_id = args.user_id or default_user_id
    assignees = None
    if user_id:
        assignees = [user_id]

    body = {
        "locations": locations,
        "title": args.title,
        "description": args.description,
        "day": args.day,
        "parentId": args.parent_id,
        "userId": user_id,
        "assignees": assignees,
        "type": args.type,
        "priority": args.priority,
        "customFields": json.loads(args.custom_fields_json) if args.custom_fields_json else None,
    }
    body = {k: v for k, v in body.items() if v is not None}
    print(json.dumps(request("POST", "/tm/tasks", body=body), ensure_ascii=False, indent=2))


def cmd_update_task(args):
    body = {
        "title": args.title,
        "priority": args.priority,
        "type": args.type,
        "startDate": args.start_date,
        "dueDate": args.due_date,
        "startDateTime": args.start_datetime,
        "dueDateTime": args.due_datetime,
        "duration": args.duration,
        "tags": args.tags,
        "customFields": json.loads(args.custom_fields_json) if args.custom_fields_json else None,
    }
    body = {k: v for k, v in body.items() if v is not None}
    print(json.dumps(request("PUT", f"/tm/tasks/{args.id}", body=body), ensure_ascii=False, indent=2))


def cmd_complete(args):
    print(json.dumps(request("POST", f"/tm/tasks/{args.id}/complete"), ensure_ascii=False, indent=2))


def cmd_uncomplete(args):
    print(json.dumps(request("POST", f"/tm/tasks/{args.id}/uncomplete"), ensure_ascii=False, indent=2))


def cmd_move_board(args):
    body = {"boardId": args.board_id}
    print(json.dumps(request("POST", f"/tm/tasks/{args.id}/board", body=body), ensure_ascii=False, indent=2))


def cmd_move_board_column(args):
    body = {"boardColumnId": args.board_column_id}
    print(json.dumps(request("POST", f"/tm/tasks/{args.id}/board-column", body=body), ensure_ascii=False, indent=2))


def cmd_list_projects(args):
    print(json.dumps(request("GET", "/tm/projects"), ensure_ascii=False, indent=2))


def cmd_list_boards(args):
    params = {"projectId": args.project_id}
    print(json.dumps(request("GET", "/tm/boards", params=params), ensure_ascii=False, indent=2))


def cmd_list_board_columns(args):
    params = {"boardId": args.board_id}
    print(json.dumps(request("GET", "/tm/board-columns", params=params), ensure_ascii=False, indent=2))


parser = argparse.ArgumentParser(description="WEEEK Public API (tasks/boards/columns)")
sub = parser.add_subparsers(dest="cmd", required=True)

p = sub.add_parser("list-tasks")
p.add_argument("--day")
p.add_argument("--user-id")
p.add_argument("--project-id", type=int)
p.add_argument("--completed")
p.add_argument("--board-id", type=int)
p.add_argument("--board-column-id", type=int)
p.add_argument("--type")
p.add_argument("--priority", type=int)
p.add_argument("--tags", nargs="*")
p.add_argument("--search")
p.add_argument("--per-page", type=int)
p.add_argument("--offset", type=int)
p.add_argument("--sort-by")
p.add_argument("--start-date")
p.add_argument("--end-date")
p.add_argument("--all")
p.set_defaults(func=cmd_list_tasks)

p = sub.add_parser("create-task")
p.add_argument("--title", required=True)
p.add_argument("--description")
p.add_argument("--day")
p.add_argument("--parent-id", type=int)
p.add_argument("--user-id")
p.add_argument("--type")
p.add_argument("--priority", type=int)
p.add_argument("--custom-fields-json")
p.add_argument("--locations-json")
p.add_argument("--no-locations", action="store_true")
p.add_argument("--project-id", type=int)
p.add_argument("--board-id", type=int)
p.add_argument("--board-column-id", type=int)
p.set_defaults(func=cmd_create_task)

p = sub.add_parser("update-task")
p.add_argument("id", type=int)
p.add_argument("--title")
p.add_argument("--priority", type=int)
p.add_argument("--type")
p.add_argument("--start-date")
p.add_argument("--due-date")
p.add_argument("--start-datetime")
p.add_argument("--due-datetime")
p.add_argument("--duration", type=int)
p.add_argument("--tags", nargs="*")
p.add_argument("--custom-fields-json")
p.set_defaults(func=cmd_update_task)

p = sub.add_parser("complete-task")
p.add_argument("id", type=int)
p.set_defaults(func=cmd_complete)

p = sub.add_parser("uncomplete-task")
p.add_argument("id", type=int)
p.set_defaults(func=cmd_uncomplete)

p = sub.add_parser("move-board")
p.add_argument("id", type=int)
p.add_argument("--board-id", type=int, required=True)
p.set_defaults(func=cmd_move_board)

p = sub.add_parser("move-board-column")
p.add_argument("id", type=int)
p.add_argument("--board-column-id", type=int, required=True)
p.set_defaults(func=cmd_move_board_column)

p = sub.add_parser("list-projects")
p.set_defaults(func=cmd_list_projects)

p = sub.add_parser("list-boards")
p.add_argument("--project-id", type=int)
p.set_defaults(func=cmd_list_boards)

p = sub.add_parser("list-board-columns")
p.add_argument("--board-id", type=int, required=True)
p.set_defaults(func=cmd_list_board_columns)

args = parser.parse_args()
args.func(args)
```

