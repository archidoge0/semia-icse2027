---
name: json-render-table
description: Render compact generic data tables to PNG images with json-render-cli. Use when users ask to visualize arbitrary structured rows/columns (non-ticket-specific) as clean table screenshots with controllable layout.
user-invocable: false
---

# JSON Render Table

## Overview

Render generic structured data into compact table images using `json-render-cli` components (`Column`, `Row`, `Container`, `Text`, `Badge`).
Use this skill for non-ticket table use cases.

## Workflow

1. Ensure `json-render` is available. If missing, run `npm i -g json-render-cli`; if Chromium is missing, run `npx playwright install chromium`.
2. Define target columns and row schema for the current dataset.
3. Generate message JSON in memory from the table template.
4. Pass config via process substitution (`-c <(...)`) to avoid temporary config files.
5. Set `screenshot.fullPage=true` when row count or line wrapping is variable.
6. Tune viewport width/height to the current content footprint before final render, and avoid oversized fixed `--size`.
7. Render PNG and return output path (or Base64 only when explicitly requested).
8. Theme mode is configured with `theme.mode`; use `system` by default, or force `light` / `dark` when needed.

## Agent Coordination

- Prefer rendering in the current (main) agent when the image must be delivered in the same turn.
- Delegate rendering to a sub-agent only when output-path handoff is explicit and deterministic.
- Keep rendered PNG files intact in sub-agent execution; do not delete or move them there.
- Perform garbage collection only in the main agent, and only after delivery succeeds.

## Model Routing

- If the current assistant model is high-cost (for example, Opus-class), route simple deterministic rendering to a lower-cost fast model (for example, `gemini3flash`) only when Agent Coordination rules can be enforced; otherwise render in the current main agent.

## Use Case Selection

- Generic table: use `references/compact-table-template.md`.
- Ticket-focused table: use `json-render-ticket-table`.
- Information cards (KPI/compare/summary): use `json-render-info-cards`.
- Announcement/hero cards: use `json-render-announcement-cards`.
- Flow/timeline summaries: use `json-render-flow-summary`.

## Build And Render

Use `references/compact-table-template.md`.
Treat the included template as an executable starter and customize columns and widths per dataset.

Default style:
- No title area
- Compact header + body
- Edge-to-edge screenshot
- Stable column widths
- Bottom rows remain visible (`screenshot.fullPage=true`)

## Layout Rules

- Define columns with `Row + Container` and explicit widths.
- Keep spacing compact and deterministic.
- Use `Badge` only for categorical status-like fields.
- Resize the widest column first when content overflows.
- Keep viewport width close to the sum of column widths and avoid large horizontal slack.
- Start from a compact viewport height and expand only when clipping appears.

## Output Rules

- Prefer `-o /tmp/<name>.png` for image delivery.
- Use `-o stdout` only when caller explicitly asks for Base64.
- Avoid temporary JSON files unless explicitly requested.
- If a sub-agent renders the PNG, return path only and skip cleanup in that sub-agent.
- Run final PNG cleanup only in the main agent after image delivery.

## Troubleshooting

- If Chromium is missing, run: `npx playwright install chromium`.
- If rendering is too wide, reduce wide columns or font size.
- If left/right whitespace is too large, decrease viewport width or topic column width and rerender.
- If top/bottom whitespace is too large, decrease viewport height and rerender.
- If bottom rows are clipped, enable `screenshot.fullPage=true`.

## [Additional Markdown]

### references/compact-table-template.md

# Compact Generic Table Template (No Temp JSON Files)

Use this starter to render a compact six-column table and adapt field values for your dataset.

## 1) Fill values

```bash
export ID="#1094"
export PRIORITY="MEDIUM"
export STATUS="IN REVIEW"
export ASSIGNEE="Maya"
export UPDATED_AT="Tue 10:22"
export TOPIC="Checkout retry logic verification"
export OUT_PATH="${OUT_PATH:-/tmp/table-render.png}"

if ! command -v json-render >/dev/null 2>&1; then
  npm i -g json-render-cli
fi
export JSON_RENDER_CMD="${JSON_RENDER_CMD:-json-render}"

if [ -z "${SPEC_PATH:-}" ]; then
  for candidate in \
    "${CODEX_HOME:-$HOME/.codex}/skills/json-render-table/references/compact-table-spec.template.json" \
    "./npm/skills/json-render-table/references/compact-table-spec.template.json" \
    "./skills/json-render-table/references/compact-table-spec.template.json"
  do
    if [ -f "$candidate" ]; then
      export SPEC_PATH="$candidate"
      break
    fi
  done
fi
if [ -z "${SPEC_PATH:-}" ] || [ ! -f "$SPEC_PATH" ]; then
  echo "Cannot find compact-table-spec.template.json. Set SPEC_PATH explicitly." >&2
  exit 1
fi

# Optional manual overrides:
# export TOPIC_COL_WIDTH=420
# export VIEWPORT_WIDTH=970
# export VIEWPORT_HEIGHT=108
if [ -z "${TOPIC_COL_WIDTH:-}" ] || [ -z "${VIEWPORT_WIDTH:-}" ] || [ -z "${VIEWPORT_HEIGHT:-}" ]; then
  eval "$(python3 - <<'PY'
import math
import os

topic = os.environ.get("TOPIC", "").strip()
topic_len = len(topic)
topic_col_width = max(260, min(520, topic_len * 8 + 40))
fixed_width = 92 + 108 + 94 + 122 + 132
viewport_width = fixed_width + topic_col_width + 2
chars_per_line = max(18, topic_col_width // 8)
topic_lines = max(1, math.ceil(max(1, topic_len) / chars_per_line))
viewport_height = max(96, min(220, 56 + topic_lines * 24))

print(f"export TOPIC_COL_WIDTH={topic_col_width}")
print(f"export VIEWPORT_WIDTH={viewport_width}")
print(f"export VIEWPORT_HEIGHT={viewport_height}")
PY
)"
fi
```

## 2) Build message JSON in memory

```bash
MESSAGE_JSON="$(python3 - <<'PY'
import json, pathlib, os
p = pathlib.Path(os.environ["SPEC_PATH"])
tpl = p.read_text(encoding="utf-8")
m = {
  "__ID__": os.environ["ID"],
  "__PRIORITY__": os.environ["PRIORITY"],
  "__STATUS__": os.environ["STATUS"],
  "__ASSIGNEE__": os.environ["ASSIGNEE"],
  "__UPDATED_AT__": os.environ["UPDATED_AT"],
  "__TOPIC__": os.environ["TOPIC"],
}
for k, v in m.items():
  tpl = tpl.replace(k, json.dumps(v, ensure_ascii=False)[1:-1])
tpl = tpl.replace("__TOPIC_COL_WIDTH__", str(int(os.environ["TOPIC_COL_WIDTH"])))
print(tpl)
PY
)"
```

## 3) Render

```bash
"$JSON_RENDER_CMD" \
  -m "$MESSAGE_JSON" \
  -c <(cat <<JSON
{
  "version": 1,
  "catalog": {
    "allowedComponents": ["Container", "Row", "Column", "Card", "Heading", "Text", "Badge", "Divider", "Spacer", "Button", "Image"],
    "componentDefaults": {}
  },
  "theme": { "mode": "system" },
  "viewport": { "width": ${VIEWPORT_WIDTH}, "height": ${VIEWPORT_HEIGHT}, "deviceScaleFactor": 2 },
  "screenshot": { "type": "png", "omitBackground": false, "fullPage": true },
  "canvas": { "background": "#ffffff", "padding": 0 }
}
JSON
) \
  -o "$OUT_PATH" \
  --size "${VIEWPORT_WIDTH}x${VIEWPORT_HEIGHT}"
```

If this command is executed by a sub-agent, keep `"$OUT_PATH"` and let the main agent decide final cleanup.

For ticket-focused output with opinionated field semantics, use `json-render-ticket-table`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sorphwer",
  "slug": "json-render-table",
  "displayName": "Json Render Table",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771249575502,
    "commit": "https://github.com/openclaw/skills/commit/cfda3b542c7543c5b9b68069c88b874c3fb204ca"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "JSON Render Table"
  short_description: "Render compact generic tables as images"
  default_prompt: "Render structured rows and columns into a compact generic table image using json-render-cli, with theme.mode defaulting to system."
```

### references/compact-table-spec.template.json

```json
{
  "root": "root",
  "elements": {
    "root": { "type": "Column", "props": { "align": "flex-start", "gap": 0 }, "children": ["table"] },
    "table": {
      "type": "Column",
      "props": { "gap": 0, "style": { "border": "1px solid #cbd5e1", "background": "#ffffff" } },
      "children": ["headerRow", "dataRow"]
    },
    "headerRow": {
      "type": "Row",
      "props": { "gap": 0, "style": { "background": "#f1f5f9", "borderBottom": "1px solid #cbd5e1" } },
      "children": ["hId", "hPri", "hStat", "hOwner", "hTime", "hTopic"]
    },

    "hId": { "type": "Container", "props": { "width": 92, "padding": "10px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["hIdText"] },
    "hIdText": { "type": "Text", "props": { "text": "ID", "size": 13, "weight": 700, "color": "#334155" } },

    "hPri": { "type": "Container", "props": { "width": 108, "padding": "10px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["hPriText"] },
    "hPriText": { "type": "Text", "props": { "text": "Priority", "size": 13, "weight": 700, "color": "#334155" } },

    "hStat": { "type": "Container", "props": { "width": 94, "padding": "10px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["hStatText"] },
    "hStatText": { "type": "Text", "props": { "text": "Status", "size": 13, "weight": 700, "color": "#334155" } },

    "hOwner": { "type": "Container", "props": { "width": 122, "padding": "10px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["hOwnerText"] },
    "hOwnerText": { "type": "Text", "props": { "text": "Assignee", "size": 13, "weight": 700, "color": "#334155" } },

    "hTime": { "type": "Container", "props": { "width": 132, "padding": "10px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["hTimeText"] },
    "hTimeText": { "type": "Text", "props": { "text": "Updated", "size": 13, "weight": 700, "color": "#334155" } },

    "hTopic": { "type": "Container", "props": { "width": __TOPIC_COL_WIDTH__, "padding": "10px 12px" }, "children": ["hTopicText"] },
    "hTopicText": { "type": "Text", "props": { "text": "Topic", "size": 13, "weight": 700, "color": "#334155" } },

    "dataRow": {
      "type": "Row",
      "props": { "gap": 0, "style": { "background": "#ffffff" } },
      "children": ["cId", "cPri", "cStat", "cOwner", "cTime", "cTopic"]
    },

    "cId": { "type": "Container", "props": { "width": 92, "padding": "12px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["idText"] },
    "idText": { "type": "Text", "props": { "text": "__ID__", "size": 15, "weight": 700, "color": "#0f172a" } },

    "cPri": { "type": "Container", "props": { "width": 108, "padding": "12px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["priBadge"] },
    "priBadge": { "type": "Badge", "props": { "text": "__PRIORITY__", "background": "#fee2e2", "color": "#b91c1c", "padding": "4px 10px", "size": 11, "weight": 700 } },

    "cStat": { "type": "Container", "props": { "width": 94, "padding": "12px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["statBadge"] },
    "statBadge": { "type": "Badge", "props": { "text": "__STATUS__", "background": "#dcfce7", "color": "#166534", "padding": "4px 10px", "size": 11, "weight": 700 } },

    "cOwner": { "type": "Container", "props": { "width": 122, "padding": "12px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["ownerText"] },
    "ownerText": { "type": "Text", "props": { "text": "__ASSIGNEE__", "size": 15, "weight": 600, "color": "#0f172a" } },

    "cTime": { "type": "Container", "props": { "width": 132, "padding": "12px 12px", "style": { "borderRight": "1px solid #e2e8f0" } }, "children": ["timeText"] },
    "timeText": { "type": "Text", "props": { "text": "__UPDATED_AT__", "size": 15, "color": "#334155" } },

    "cTopic": { "type": "Container", "props": { "width": __TOPIC_COL_WIDTH__, "padding": "12px 12px" }, "children": ["topicText"] },
    "topicText": { "type": "Text", "props": { "text": "__TOPIC__", "size": 15, "weight": 500, "color": "#0f172a" } }
  }
}
```

