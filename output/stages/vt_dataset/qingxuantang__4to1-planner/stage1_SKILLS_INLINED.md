---
name: 4to1-planner
description: AI planning coach using the 4To1 Method™ — turn 4-year vision into daily action. Connects to Notion, Todoist, Google Calendar, or local Markdown. Use when user wants to plan goals, do weekly reviews, track projects, or set up a planning system.
user-invocable: true
homepage: https://4to1planner.com
metadata: {"openclaw":{"emoji":"🎯","requires":{"anyBins":["curl","python3"]},"homepage":"https://4to1planner.com"}}
---

# 4To1 Planner — AI Planning Coach

> **"From Vision to Action: 4to1"**

An AI-native planning coach that turns your 4-year vision into today's action — through conversation, not templates.

## The 4To1 Method™

A 4-layer strategic planning system. Each layer bridges the gap between vision and execution:

```
4 YEARS  →  Strategic Vision     (Where am I going?)
3 MONTHS →  Project Milestones   (Quarterly Gantt Log)
2 WEEKS  →  Action Execution     (1 Day in a Week sprints)
1 DAY    →  Daily Tasks          (Today's to-do list)
```

Plus two elimination layers:
- **Not-To-Do Projects**: Things you explicitly say NO to
- **Time Wasters**: Daily habits you're eliminating

**Core principle:** Every daily task connects to a 2-week sprint, which connects to a 3-month milestone, which connects to your 4-year vision. **Nothing floats.**

## Quick Start

User says any of these → this skill activates:
- "Help me set up a planning system"
- "I want to plan my next 4 years"
- "Do my weekly review"
- "What should I focus on today?"
- "Set up 4to1 planner"

## Setup: Connect Your Backend

The planner needs somewhere to store plans. Ask the user which they prefer:

### Option 1: Notion (Recommended)

```bash
# 1. Create a Notion integration at https://www.notion.so/my-integrations
# 2. Copy the API key (starts with ntn_)
# 3. Store it:
mkdir -p ~/.config/4to1
echo "BACKEND=notion" > ~/.config/4to1/config
echo "NOTION_API_KEY=ntn_your_key_here" >> ~/.config/4to1/config
```

Share a parent page with the integration in Notion (click ··· → Connections → select your integration).

**Create the planning workspace in Notion:**

```bash
NOTION_KEY=$(grep NOTION_API_KEY ~/.config/4to1/config | cut -d= -f2)
PARENT_PAGE=$(grep NOTION_PARENT_PAGE ~/.config/4to1/config | cut -d= -f2)

# Create the 4To1 Planning Hub page
curl -s -X POST "https://api.notion.com/v1/pages" \
  -H "Authorization: Bearer $NOTION_KEY" \
  -H "Notion-Version: 2025-09-03" \
  -H "Content-Type: application/json" \
  -d "{
    \"parent\": {\"page_id\": \"$PARENT_PAGE\"},
    \"properties\": {\"title\": {\"title\": [{\"text\": {\"content\": \"🎯 4To1 Planning Hub\"}}]}},
    \"children\": [
      {\"type\": \"heading_1\", \"heading_1\": {\"rich_text\": [{\"text\": {\"content\": \"🔭 4-Year Vision\"}}]}},
      {\"type\": \"paragraph\", \"paragraph\": {\"rich_text\": [{\"text\": {\"content\": \"Your strategic direction. Updated annually.\"}}]}},
      {\"type\": \"heading_1\", \"heading_1\": {\"rich_text\": [{\"text\": {\"content\": \"📊 3-Month Milestones\"}}]}},
      {\"type\": \"paragraph\", \"paragraph\": {\"rich_text\": [{\"text\": {\"content\": \"Quarterly Gantt Log — project milestones for this quarter.\"}}]}},
      {\"type\": \"heading_1\", \"heading_1\": {\"rich_text\": [{\"text\": {\"content\": \"🏃 2-Week Sprint\"}}]}},
      {\"type\": \"paragraph\", \"paragraph\": {\"rich_text\": [{\"text\": {\"content\": \"1 Day in a Week — action execution in 2-week cycles.\"}}]}},
      {\"type\": \"heading_1\", \"heading_1\": {\"rich_text\": [{\"text\": {\"content\": \"🚫 Not-To-Do List\"}}]}},
      {\"type\": \"paragraph\", \"paragraph\": {\"rich_text\": [{\"text\": {\"content\": \"Projects and commitments you are explicitly saying NO to.\"}}]}},
      {\"type\": \"heading_1\", \"heading_1\": {\"rich_text\": [{\"text\": {\"content\": \"⏰ Time Wasters\"}}]}},
      {\"type\": \"paragraph\", \"paragraph\": {\"rich_text\": [{\"text\": {\"content\": \"Daily habits you are eliminating.\"}}]}}
    ]
  }"

# Create Projects database (tracks items across all 4 layers)
curl -s -X POST "https://api.notion.com/v1/databases" \
  -H "Authorization: Bearer $NOTION_KEY" \
  -H "Notion-Version: 2025-09-03" \
  -H "Content-Type: application/json" \
  -d "{
    \"parent\": {\"page_id\": \"$PARENT_PAGE\"},
    \"title\": [{\"text\": {\"content\": \"📋 4To1 Projects\"}}],
    \"properties\": {
      \"Name\": {\"title\": {}},
      \"Status\": {\"select\": {\"options\": [
        {\"name\": \"Active\", \"color\": \"green\"},
        {\"name\": \"Planned\", \"color\": \"blue\"},
        {\"name\": \"On Hold\", \"color\": \"yellow\"},
        {\"name\": \"Done\", \"color\": \"gray\"},
        {\"name\": \"Not-To-Do\", \"color\": \"red\"}
      ]}},
      \"Layer\": {\"select\": {\"options\": [
        {\"name\": \"4-Year Vision\", \"color\": \"blue\"},
        {\"name\": \"3-Month Milestone\", \"color\": \"green\"},
        {\"name\": \"2-Week Sprint\", \"color\": \"orange\"},
        {\"name\": \"1-Day Task\", \"color\": \"red\"}
      ]}},
      \"Priority\": {\"select\": {\"options\": [
        {\"name\": \"Primary\", \"color\": \"red\"},
        {\"name\": \"Secondary\", \"color\": \"orange\"},
        {\"name\": \"Nice-to-have\", \"color\": \"gray\"}
      ]}},
      \"Parent Project\": {\"rich_text\": {}},
      \"Start Date\": {\"date\": {}},
      \"End Date\": {\"date\": {}},
      \"Progress\": {\"number\": {\"format\": \"percent\"}},
      \"Notes\": {\"rich_text\": {}}
    }
  }"

# Create Sprint Log database (2-week tracking cycles)
curl -s -X POST "https://api.notion.com/v1/databases" \
  -H "Authorization: Bearer $NOTION_KEY" \
  -H "Notion-Version: 2025-09-03" \
  -H "Content-Type: application/json" \
  -d "{
    \"parent\": {\"page_id\": \"$PARENT_PAGE\"},
    \"title\": [{\"text\": {\"content\": \"📅 Sprint Log\"}}],
    \"properties\": {
      \"Sprint\": {\"title\": {}},
      \"Focus Areas\": {\"rich_text\": {}},
      \"Completed\": {\"number\": {}},
      \"Planned\": {\"number\": {}},
      \"Completion Rate\": {\"formula\": {\"expression\": \"if(prop(\\\"Planned\\\") > 0, round(prop(\\\"Completed\\\") / prop(\\\"Planned\\\") * 100), 0)\"}},
      \"Reflection\": {\"rich_text\": {}},
      \"Energy Level\": {\"select\": {\"options\": [
        {\"name\": \"🔥 High\", \"color\": \"green\"},
        {\"name\": \"😊 Normal\", \"color\": \"blue\"},
        {\"name\": \"😴 Low\", \"color\": \"yellow\"},
        {\"name\": \"💀 Burnt Out\", \"color\": \"red\"}
      ]}}
    }
  }"
```

### Option 2: Todoist

```bash
# 1. Get API token from https://app.todoist.com/app/settings/integrations/developer
echo "BACKEND=todoist" > ~/.config/4to1/config
echo "TODOIST_API_KEY=your_token_here" >> ~/.config/4to1/config
```

**Create the 4To1 structure:**

```bash
TODOIST_KEY=$(grep TODOIST_API_KEY ~/.config/4to1/config | cut -d= -f2)

for project in "🔭 4-Year Vision" "📊 3-Month Milestones" "🏃 2-Week Sprint" "✅ Daily Tasks" "🚫 Not-To-Do"; do
  curl -s -X POST "https://api.todoist.com/rest/v2/projects" \
    -H "Authorization: Bearer $TODOIST_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"name\": \"$project\"}"
done
```

### Option 3: Google Calendar + Tasks

```bash
echo "BACKEND=gcal" > ~/.config/4to1/config
# Requires Google OAuth — run the setup script:
python3 {baseDir}/scripts/gcal_setup.py
```

### Option 4: Local Markdown (No account needed)

```bash
echo "BACKEND=local" > ~/.config/4to1/config
echo "LOCAL_DIR=~/4to1-plans" >> ~/.config/4to1/config
mkdir -p ~/4to1-plans/{vision,milestones,sprints,daily,not-to-do}
```

## Core Commands

### 1. Onboarding — "Set up my planning system"

Guide the user through this conversation:

**Step 1: Choose backend** (see Setup above)

**Step 2: 4-Year Vision** (5-10 min conversation)

Ask one at a time, conversationally:
1. "If you could be anywhere in 4 years — career, life, skills — what does that look like?"
2. "What are the 2-3 biggest areas you want to transform?" (career, health, relationships, skills, finances)
3. "For each area, what does SUCCESS look like in 4 years? Be specific."
4. "What are you willing to give up to get there?" → seeds the Not-To-Do list
5. "Any daily habits stealing your time?" → seeds the Time Wasters list

After the conversation, create:
- 4-Year Vision document with their answers (Layer: 4-Year Vision)
- 2-5 vision areas with concrete success criteria
- Initial Not-To-Do list + Time Wasters list

**Step 3: 3-Month Milestones** (5 min)
1. "Of your vision areas, which 1-2 need the most progress in the next 3 months?"
2. "What specific milestones would mean real progress?"
3. "Break each into measurable deliverables."

Create items with Layer: 3-Month Milestone, linked to vision areas.

**Step 4: 2-Week Sprint** (3 min)
1. "For your quarterly milestones, what can you accomplish in the next 2 weeks?"
2. "Pick 2 Primary projects and up to 5 Secondary projects."
3. "What does 'done' look like for each?"

Create items with Layer: 2-Week Sprint.

**Step 5: Today** (1 min)
1. "What are the 3 most important tasks for today?"
2. "Which sprint project does each serve?"

Write everything to the chosen backend.

### 2. Weekly Review — "Do my weekly review"

Run every Sunday evening or Monday morning. Read {baseDir}/scripts/weekly_review.md for the full template.

Summary:
```
READ: This week's tasks + completion status + project progress + Not-To-Do list
ASK:  How did this week go? → Wins? → Blockers? → Energy level?
      → Did you spend time on Not-To-Do items? → Next week's top 3?
WRITE: Sprint log entry + next week's tasks + updated progress
```

Keep it under 10 minutes. Be a coach, not a form.

### 3. Bi-Weekly Sprint Review — Every 2 weeks

```
READ: Current 2-week sprint tasks and progress
REVIEW: What got done? What carries over? Any sprint goal changes?
PLAN: Next 2-week sprint — new primary/secondary projects
CHECK: Are sprints still aligned with 3-month milestones?
```

### 4. Quarterly Review — End of each quarter

```
READ: All projects and sprint logs for the quarter
REPORT: Projects completed/stalled/abandoned, completion trend, top win, biggest blocker
ASK: Which projects continue? Which get cut? New projects? Update Not-To-Do?
WRITE: Quarterly report + next quarter's milestones
```

### 5. Daily Check-in — "What should I focus on today?"

```
READ: Current sprint tasks + project priorities
RESPOND:
  "Based on your 2-week sprint, today's focus:
   1. [Task] → serves [3-month milestone]
   2. [Task] → serves [milestone]
   3. [Task]

   ⚠️ [Project X] hasn't had progress in a week.
   🚫 Not-To-Do reminder: You said NO to [thing]."
```

### 6. Quick Add — "Add [task] to my plan"

Parse the task. Ask which project/sprint it serves if unclear. Add to backend with correct layer linkage.

### 7. Progress Check — "How am I doing?"

```
READ: All data
SHOW:
  🔭 4-Year Vision: [areas and direction]
  📊 Q[X] Milestones: [X/Y complete]
  🏃 Current Sprint: [X/Y tasks done, Z% rate]
  📈 Sprint streak: X consecutive reviews
  🚫 Not-To-Do violations: [any this week?]
```

## Notion API Reference

```bash
NOTION_KEY=$(grep NOTION_API_KEY ~/.config/4to1/config | cut -d= -f2)

# Search planning pages
curl -s -X POST "https://api.notion.com/v1/search" \
  -H "Authorization: Bearer $NOTION_KEY" \
  -H "Notion-Version: 2025-09-03" \
  -H "Content-Type: application/json" \
  -d '{"query": "4To1"}'

# Query projects by layer
curl -s -X POST "https://api.notion.com/v1/databases/{db_id}/query" \
  -H "Authorization: Bearer $NOTION_KEY" \
  -H "Notion-Version: 2025-09-03" \
  -H "Content-Type: application/json" \
  -d '{"filter": {"and": [
    {"property": "Status", "select": {"equals": "Active"}},
    {"property": "Layer", "select": {"equals": "2-Week Sprint"}}
  ]}}'

# Update progress
curl -s -X PATCH "https://api.notion.com/v1/pages/{page_id}" \
  -H "Authorization: Bearer $NOTION_KEY" \
  -H "Notion-Version: 2025-09-03" \
  -H "Content-Type: application/json" \
  -d '{"properties": {"Progress": {"number": 0.75}, "Status": {"select": {"name": "Active"}}}}'

# Create sprint log entry
curl -s -X POST "https://api.notion.com/v1/pages" \
  -H "Authorization: Bearer $NOTION_KEY" \
  -H "Notion-Version: 2025-09-03" \
  -H "Content-Type: application/json" \
  -d '{
    "parent": {"database_id": "{sprint_log_db_id}"},
    "properties": {
      "Sprint": {"title": [{"text": {"content": "2026-W07 Sprint Review"}}]},
      "Completed": {"number": 8},
      "Planned": {"number": 10},
      "Reflection": {"rich_text": [{"text": {"content": "Good sprint. Hit main milestones."}}]},
      "Energy Level": {"select": {"name": "😊 Normal"}}
    }
  }'
```

## Todoist API Reference

```bash
TODOIST_KEY=$(grep TODOIST_API_KEY ~/.config/4to1/config | cut -d= -f2)

# Get all projects
curl -s "https://api.todoist.com/rest/v2/projects" -H "Authorization: Bearer $TODOIST_KEY"

# Get active tasks in a project
curl -s "https://api.todoist.com/rest/v2/tasks?project_id={id}" -H "Authorization: Bearer $TODOIST_KEY"

# Create task linked to sprint
curl -s -X POST "https://api.todoist.com/rest/v2/tasks" \
  -H "Authorization: Bearer $TODOIST_KEY" -H "Content-Type: application/json" \
  -d '{"content": "Task name", "project_id": "xxx", "priority": 4, "due_string": "next monday", "description": "Sprint: 2-Week Sprint | Milestone: Q1 Goal"}'

# Complete task
curl -s -X POST "https://api.todoist.com/rest/v2/tasks/{id}/close" -H "Authorization: Bearer $TODOIST_KEY"
```

## Local Markdown Backend

```
~/4to1-plans/
├── vision.md            # 4-year vision document
├── not-to-do.md         # Not-To-Do projects + Time Wasters
├── milestones/
│   └── 2026-Q1.md       # 3-month milestone plan
├── sprints/
│   ├── 2026-W07.md      # 2-week sprint plan
│   └── 2026-W09.md
├── daily/
│   └── 2026-02-10.md    # Daily task list
└── reviews/
    ├── sprint-2026-W07.md  # Sprint review log
    └── quarterly-2026-Q1.md
```

Use YAML frontmatter for structured data:

```markdown
---
project: Launch MVP
layer: 3-month-milestone
status: active
priority: primary
progress: 45
start: 2026-01-01
end: 2026-03-31
parent_vision: "Build a profitable SaaS"
---
# Launch MVP
## Tasks (2-week sprint)
- [x] Define feature scope
- [x] Build prototype
- [ ] User testing round 1
- [ ] Iterate on feedback
```

## Automation (Heartbeat/Cron)

For OpenClaw users with heartbeats or cron:

**Weekly review reminder (Sunday 8pm):**
```
"Run 4to1 weekly review: read sprint progress, generate summary, ask for next week's priorities"
```

**Daily focus (weekdays 8am):**
```
"Check 4to1 plan, suggest today's top 3 focus tasks based on current 2-week sprint"
```

**Stall detection (every 3 days):**
```
"Check if any active 4to1 sprint project hasn't been updated in 1+ week. Alert if stalled."
```

## Coach Principles

1. **Respect the 4-3-2-1 hierarchy** — every task connects up through sprint → milestone → vision
2. **Protect the Not-To-Do list** — if user adds something conflicting, remind them why they said no
3. **Never fabricate progress** — only report what's actually tracked
4. **Keep it lightweight** — weekly review = 5-10 min, daily check-in = 1 min
5. **Be encouraging but honest** — celebrate wins, flag stalls kindly
6. **Think in 2-week cycles** — the sprint is the core execution rhythm

## Learn More

- Website: https://4to1planner.com
- Free starter kit: https://4to1planner.com/free-download.html
- Templates: https://4to1planner.com/shop.html
- YouTube: https://www.youtube.com/@markzhou5213
- Twitter: https://twitter.com/xiucat

## [Additional Markdown]

### README.md

# 🎯 4To1 Planner — AI Planning Coach

> **From Vision to Action: 4to1**

An OpenClaw Skill that transforms your AI agent into a personal planning coach using the **4To1 Method™**.

## The Problem

Most planners stop at 90 days. To-do apps manage tasks but not direction. You end up busy but not strategic — disconnected from what actually matters.

## The 4To1 Method™

A 4-layer system that bridges the gap between your biggest dreams and today's to-do list:

```
🔭 4 YEARS  →  Strategic Vision        (Where am I going?)
📊 3 MONTHS →  Project Milestones      (Quarterly Gantt Log)
🏃 2 WEEKS  →  Action Execution        (1 Day in a Week sprints)
✅ 1 DAY    →  Daily Tasks             (What am I doing RIGHT NOW?)

🚫 Not-To-Do List   →  What I'm saying NO to
⏰ Time Wasters      →  Habits I'm eliminating
```

**Every daily task connects up.** Nothing floats.

## Why AI-Native?

Old way: Download a template. Fill it out once. Forget about it.

4To1 AI way:
- **Conversational setup** — define your 4-year vision through dialogue, not blank pages
- **Automatic tracking** — AI reads your Notion/Todoist and knows where you stand
- **Proactive coaching** — weekly reviews, stall detection, Not-To-Do enforcement
- **Zero context switching** — plan, review, and adjust all through chat

## What It Does

| Say This | What Happens |
|----------|-------------|
| "Set up my planning system" | Guided onboarding: connect tools, define vision, set milestones |
| "Do my weekly review" | 5-min coached review: check progress, plan next week |
| "What should I focus on today?" | Daily priorities based on your current 2-week sprint |
| "How am I doing?" | Progress snapshot across all 4 layers |
| "Quarterly review" | Deep retrospective + next quarter planning |
| "Add [task] to my plan" | Quick-add with automatic layer linking |

## Supported Backends

| Tool | Best For |
|------|----------|
| **Notion** | Rich databases, Gantt views, visual dashboards |
| **Todoist** | Task-focused, great mobile app |
| **Google Calendar** | Time-block planning |
| **Local Markdown** | Privacy, offline, no account needed |

## Install

```bash
clawhub install 4to1-planner
```

Then tell your OpenClaw agent:
> "Help me set up my 4to1 planning system"

## Competitive Position

| vs. | 4To1 Advantage |
|-----|----------------|
| Bullet Journal | Adds long-term structure (4 years, not just today) |
| Full Focus Planner | Plans 4 YEARS ahead, not just 90 days |
| Notion / Asana | Adds strategic methodology, not just task management |
| Year Planners | Bridges all the way from 4-year vision to daily action |

## Links

- 🌐 [4to1planner.com](https://4to1planner.com)
- 📄 [Free Starter Kit](https://4to1planner.com/free-download.html)
- 🛒 [Templates & Premium](https://4to1planner.com/shop.html)
- 🎬 [YouTube](https://www.youtube.com/@markzhou5213)
- 🐦 [Twitter @xiucat](https://twitter.com/xiucat)

## License

MIT

---

*Built by [Mark Zhou](https://twitter.com/xiucat) — because planning should feel like a conversation, not a chore.*

### scripts/weekly_review.md

# Weekly Review Template (4To1 Method™)

Use this when the user says "do my weekly review" or similar.
Keep the whole thing under 10 minutes. Be a coach, not a form.

## Step 1: Read Current State

From the configured backend, pull:
- Current 2-week sprint tasks and completion status
- Active 3-month milestone progress
- Last review (for continuity)
- Not-To-Do list + Time Wasters list

## Step 2: Review Conversation

### 2a. Sprint Check
"Here's your current 2-week sprint:
[list tasks with ✅/❌ status]

Sprint progress: X/Y tasks (Z%)
How do you feel about this sprint?"

### 2b. Wins
"What's your biggest win this week?"

### 2c. Blockers
"Anything getting in the way? Projects that stalled?"

### 2d. Not-To-Do Audit
"Quick check — did you accidentally spend time on anything from your Not-To-Do list this week?"
(Skip if list is empty)

### 2e. Time Waster Check
"How about your time wasters — any old habits creep back in?"
(Skip if list is empty)

### 2f. Energy
"Energy level? 🔥 High / 😊 Normal / 😴 Low / 💀 Burnt Out"

### 2g. Next Week
"Looking at your 3-month milestones, what are your top 3 priorities for next week?"

For each:
- "Which milestone does this serve?"
- "What does 'done' look like?"

### 2h. Milestone Check (if near end of quarter)
"We're X weeks into Q[X]. Your milestones were: [list]. Want to do a quick quarterly check?"

## Step 3: Write Results

- Sprint log entry: completed, planned, reflection, energy level
- Next week's tasks linked to milestones
- Updated project progress
- Any Not-To-Do / Time Waster additions

## Step 4: Close

"Great review!

📊 This sprint: X/Y tasks (Z%)
🎯 Next week's focus:
  1. [Task] → [Milestone]
  2. [Task] → [Milestone]
  3. [Task]

🔥 Sprint streak: [N] consecutive reviews. Keep it up!"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qingxuantang",
  "slug": "4to1-planner",
  "displayName": "4To1 Planner - AI Planning Coach",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1770740576741,
    "commit": "https://github.com/openclaw/skills/commit/6b9b21c50093b4bbb362517677492b7cb02fe929"
  },
  "history": []
}
```

### scripts/setup.sh

```shell
#!/bin/bash
# 4To1 Planner — Quick Setup
# Creates config directory and initializes chosen backend

set -e

CONFIG_DIR="$HOME/.config/4to1"
mkdir -p "$CONFIG_DIR"

echo "🎯 4To1 Planner Setup"
echo "====================="
echo ""
echo "Choose your planning backend:"
echo "  1) Notion (recommended — rich databases, visual dashboards)"
echo "  2) Todoist (task-focused, great mobile app)"
echo "  3) Google Calendar + Tasks (time-block planning)"
echo "  4) Local Markdown (no account needed, works offline)"
echo ""

read -p "Enter choice [1-4]: " choice

case $choice in
  1)
    echo "BACKEND=notion" > "$CONFIG_DIR/config"
    echo ""
    echo "📝 Notion Setup:"
    echo "1. Go to https://www.notion.so/my-integrations"
    echo "2. Click '+ New integration'"
    echo "3. Name it '4To1 Planner', select your workspace"
    echo "4. Copy the 'Internal Integration Secret' (starts with ntn_)"
    echo ""
    read -p "Paste your Notion API key: " notion_key
    echo "NOTION_API_KEY=$notion_key" >> "$CONFIG_DIR/config"
    echo ""
    echo "5. In Notion, create or open the page where you want your planning hub"
    echo "6. Click ··· → Connections → select '4To1 Planner'"
    echo "7. Copy the page ID from the URL (the 32-char hex string after the page name)"
    echo ""
    read -p "Paste the parent page ID: " parent_page
    echo "NOTION_PARENT_PAGE=$parent_page" >> "$CONFIG_DIR/config"
    echo ""
    echo "✅ Notion configured! Tell your AI: 'Set up my 4to1 planning system'"
    ;;
  2)
    echo "BACKEND=todoist" > "$CONFIG_DIR/config"
    echo ""
    echo "📋 Todoist Setup:"
    echo "1. Go to https://app.todoist.com/app/settings/integrations/developer"
    echo "2. Copy your API token"
    echo ""
    read -p "Paste your Todoist API token: " todoist_key
    echo "TODOIST_API_KEY=$todoist_key" >> "$CONFIG_DIR/config"
    echo ""
    echo "✅ Todoist configured! Tell your AI: 'Set up my 4to1 planning system'"
    ;;
  3)
    echo "BACKEND=gcal" > "$CONFIG_DIR/config"
    echo ""
    echo "📅 Google Calendar setup requires OAuth. Run:"
    echo "   python3 $(dirname $0)/gcal_setup.py"
    ;;
  4)
    LOCAL_DIR="$HOME/4to1-plans"
    echo "BACKEND=local" > "$CONFIG_DIR/config"
    echo "LOCAL_DIR=$LOCAL_DIR" >> "$CONFIG_DIR/config"
    mkdir -p "$LOCAL_DIR"/{vision,goals,sprints,weekly,projects,not-to-do}
    
    # Create initial files
    cat > "$LOCAL_DIR/vision.md" << 'EOF'
---
created: $(date +%Y-%m-%d)
last_reviewed: $(date +%Y-%m-%d)
---

# 🔭 4-Year Vision

> Where do I want to be in 4 years?

## Area 1: [Career/Business]
**Vision:** 
**Success looks like:**

## Area 2: [Health/Wellness]
**Vision:**
**Success looks like:**

## Area 3: [Skills/Growth]
**Vision:**
**Success looks like:**
EOF

    cat > "$LOCAL_DIR/not-to-do.md" << 'EOF'
# 🚫 Not-To-Do List

## Projects I'm Saying NO To
_Things that sound good but don't serve my 4-year vision_

1. 

## Time Wasters I'm Eliminating
_Daily habits that steal my time_

1. 
EOF

    echo ""
    echo "✅ Local backend created at $LOCAL_DIR"
    echo "Tell your AI: 'Set up my 4to1 planning system'"
    ;;
  *)
    echo "Invalid choice. Run again."
    exit 1
    ;;
esac

echo ""
echo "Config saved to $CONFIG_DIR/config"
echo ""
echo "🚀 Next: Start a conversation with your OpenClaw agent and say:"
echo "   'Help me set up my 4to1 planning system'"
```

### scripts/status.sh

```shell
#!/bin/bash
# 4To1 Planner — Status Check
# Reads config and tests backend connectivity

CONFIG="$HOME/.config/4to1/config"

if [ ! -f "$CONFIG" ]; then
  echo "❌ Not configured. Run: bash {baseDir}/scripts/setup.sh"
  exit 1
fi

source "$CONFIG"

echo "🎯 4To1 Planner Status"
echo "======================"
echo "Backend: $BACKEND"

case $BACKEND in
  notion)
    echo "Testing Notion connection..."
    RESULT=$(curl -s -o /dev/null -w "%{http_code}" \
      "https://api.notion.com/v1/users/me" \
      -H "Authorization: Bearer $NOTION_API_KEY" \
      -H "Notion-Version: 2025-09-03")
    if [ "$RESULT" = "200" ]; then
      echo "✅ Notion API: Connected"
      echo "Parent page: $NOTION_PARENT_PAGE"
      # Search for planning databases
      SEARCH=$(curl -s -X POST "https://api.notion.com/v1/search" \
        -H "Authorization: Bearer $NOTION_KEY" \
        -H "Notion-Version: 2025-09-03" \
        -H "Content-Type: application/json" \
        -d '{"query": "4To1", "filter": {"value": "database", "property": "object"}}')
      DB_COUNT=$(echo "$SEARCH" | python3 -c "import sys,json; print(len(json.load(sys.stdin).get('results',[])))" 2>/dev/null || echo "?")
      echo "Planning databases found: $DB_COUNT"
    else
      echo "❌ Notion API: Error (HTTP $RESULT)"
      echo "Check your API key in $CONFIG"
    fi
    ;;
  todoist)
    echo "Testing Todoist connection..."
    RESULT=$(curl -s -o /dev/null -w "%{http_code}" \
      "https://api.todoist.com/rest/v2/projects" \
      -H "Authorization: Bearer $TODOIST_API_KEY")
    if [ "$RESULT" = "200" ]; then
      echo "✅ Todoist API: Connected"
      PROJECTS=$(curl -s "https://api.todoist.com/rest/v2/projects" \
        -H "Authorization: Bearer $TODOIST_API_KEY" | \
        python3 -c "import sys,json; ps=json.load(sys.stdin); [print(f'  - {p[\"name\"]}') for p in ps if '4' in p['name'] or 'Vision' in p['name'] or 'Sprint' in p['name'] or 'Not-To-Do' in p['name']]" 2>/dev/null)
      if [ -n "$PROJECTS" ]; then
        echo "Planning projects:"
        echo "$PROJECTS"
      else
        echo "No 4To1 projects found yet. Say 'Set up my 4to1 planning system' to create them."
      fi
    else
      echo "❌ Todoist API: Error (HTTP $RESULT)"
    fi
    ;;
  local)
    echo "Local directory: $LOCAL_DIR"
    if [ -d "$LOCAL_DIR" ]; then
      echo "✅ Directory exists"
      echo "Files:"
      find "$LOCAL_DIR" -name "*.md" -type f | head -20 | while read f; do
        echo "  - ${f#$LOCAL_DIR/}"
      done
    else
      echo "❌ Directory not found. Run setup again."
    fi
    ;;
  *)
    echo "⚠️ Unknown backend: $BACKEND"
    ;;
esac
```

