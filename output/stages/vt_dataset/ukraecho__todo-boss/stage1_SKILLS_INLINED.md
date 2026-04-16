# todo-boss

## Purpose
Task capture + delegation tracking + daily remaining-work report for Telegram.
NO web browsing, NO web search, NO external lookups.

## Data store
Append-only log: ~/.openclaw/workspace/data/todo/tasks.jsonl
Derived state cache (optional): ~/.openclaw/workspace/data/todo/state.json

## Commands (Telegram)
- /todo <text> : create a task draft from free text
- /todo_done <id> : mark done
- /todo_list : list open tasks (grouped by owner, then due date)
- /todo_delegated : list tasks I assigned to others that are still open (include history)
- /todo_report : daily report (same as list, but concise)

## Extraction rules (very important)
When user sends /todo <text>:
1) Extract: title, owner, due_date (YYYY-MM-DD or natural language), priority (optional), notes.
2) If owner OR due_date is missing/ambiguous:
   - Ask a follow-up question in Telegram.
   - Store as status="draft" with missing_fields=[...].
   - Do NOT finalize as "open" until both are confirmed.
3) If owner/due_date are present:
   - Create status="open"
4) Always echo back a confirmation summary: id, title, owner, due_date, status.

## Default assumptions
- If owner missing: ask "누가 담당할까요? (본인/팀원 이름)"
- If due_date missing: ask "납기는 언제로 할까요?"
- Timezone: Asia/Seoul.

## History
Any update must append an event to tasks.jsonl:
- created / finalized / updated / done / reopened
Include: timestamp, actor(user), previous values, new values.

## Hard constraints
- Never call web tools.
- Never require API keys.
- Keep replies short and action-oriented.

## Execution
When receiving /todo:
- Call: ~/.openclaw/workspace/skills/todo-boss/add_task.sh "<full user text after /todo>"
- Reply to user with the script output.

## Follow-up policy (strict)
Only ask these two questions if missing:
1) "담당자(owner)는 누구로 할까요?"
2) "납기(due)는 언제로 할까요?"

Do NOT ask about content details, background, meeting context, or email structure.
This skill is a task tracker, not a planning assistant.

If the user asks for planning or drafting, answer briefly but still capture the task by asking owner/due if missing.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ukraecho",
  "slug": "todo-boss",
  "displayName": "Todo Boss",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771160908715,
    "commit": "https://github.com/openclaw/skills/commit/54a42b408557d9789245c53a363a94384035fa29"
  },
  "history": []
}
```

### add_task.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

DATA_DIR="$HOME/.openclaw/workspace/data/todo"
LOG="$DATA_DIR/tasks.jsonl"
mkdir -p "$DATA_DIR"
touch "$LOG"

# 입력은 한 줄로 들어온다고 가정
TEXT="${1:-}"

# 간단 파싱: owner: / due: 패턴이 있으면 추출
OWNER="$(echo "$TEXT" | sed -n 's/.*owner:\([^/]*\).*/\1/p' | xargs || true)"
DUE="$(echo "$TEXT" | sed -n 's/.*due:\([^/]*\).*/\1/p' | xargs || true)"

TITLE="$(echo "$TEXT" | sed 's/\/ *owner:.*//; s/\/ *due:.*//;' | xargs)"

ID="$(date +%y%m%d-%H%M%S)-$RANDOM"
TS="$(date -Iseconds)"

# JSON 기록
python3 - <<PY >> "$LOG"
import json
event = {
  "id": "$ID",
  "ts": "$TS",
  "title": "$TITLE",
  "owner": "$OWNER" if "$OWNER" else None,
  "due": "$DUE" if "$DUE" else None,
  "status": "draft" if (not "$OWNER" or not "$DUE") else "open",
  "raw": "$TEXT"
}
print(json.dumps(event, ensure_ascii=False))
PY

# 결과 출력(텔레그램으로 보여줄 문구)
if [ -z "$OWNER" ] || [ -z "$DUE" ]; then
  echo "✅ 임시 저장(draft) 완료: $ID
- 제목: $TITLE
- 담당: ${OWNER:-미정}
- 납기: ${DUE:-미정}

담당자(owner)와 납기(due)를 알려줘야 확정 저장(open)할 수 있어!
예) /todo $TITLE / owner:홍길동 / due:내일 18:00"
else
  echo "✅ 저장 완료(open): $ID
- 제목: $TITLE
- 담당: $OWNER
- 납기: $DUE"
fi
```

