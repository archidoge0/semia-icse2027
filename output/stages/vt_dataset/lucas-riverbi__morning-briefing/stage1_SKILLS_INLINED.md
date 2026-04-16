---
name: morning-briefing
description: Generate personalized morning report with today's reminders, Notion tasks (undone), and vault storage. Use when user asks for morning briefing, daily summary, or &quot;today's plan&quot;. Pulls from Apple Reminders (as calendar proxy) and Notion tasks DB (set NOTION_TASKS_DB or specify DB ID).

## [Additional Markdown]

### README.md

## Usage Examples\n- &quot;Morning briefing&quot;\n- &quot;Daily report for 2026-01-28&quot;\n\nTriggers remindctl today + Notion query + vault_add_note.

### references/USAGE.md

# When to Read\n- Customizing briefing (add weather, email scan).\n\n## Config\n- NOTION_TASKS_DB: Your tasks DB ID (e.g., from Notion URL).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lucas-riverbi",
  "slug": "morning-briefing",
  "displayName": "Morning Briefing",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769716127631,
    "commit": "https://github.com/clawdbot/skills/commit/b5c0bae394bae6f9d058b5416a420cfb5829aa26"
  },
  "history": []
}
```

### scripts/generate-briefing.sh

```shell
#!/bin/bash\nset -e\n\ndate=${1:-$(date +%Y-%m-%d)}\nnotion_db=${NOTION_TASKS_DB:-}\n\ncat &lt;&lt; EOF\n📅 Morning Briefing for ${date}\n\n⏰ REMINDERS (Today)\nEOF\n\nremindctl today --plain | awk -F'\\t' '{print &quot;  &quot; substr(\$1,1,8) &quot; - &quot; \$5}' || echo &quot;  No reminders&quot;\n\necho\n\necho 📝 NOTION TASKS\necho\n\nif [ -n &quot;$notion_db&quot; ]; then\n  NOTION_KEY=\\$(cat ~/.config/notion/api_key)\n  curl -s -X POST &quot;https://api.notion.com/v1/databases/$notion_db/query&quot; \\\n    -H &quot;Authorization: Bearer \\$NOTION_KEY&quot; \\\n    -H &quot;Notion-Version: 2022-06-28&quot; \\\n    -H &quot;Content-Type: application/json&quot; \\\n    -d '{\"filter\": {\"property\": \"Status\", \"select\": {\"does_not_equal\": \"Done\"}}}' | \\\n  jq -r '.results[] | \"  [ ] \" + (.properties.Name.title[0].plain_text // &quot;Untitled&quot;)'\nelse\n  echo &quot;  Set NOTION_TASKS_DB env or specify DB ID&quot;\nfi\n\n# Output to stdout for Clawdbot to capture/use\n
```

