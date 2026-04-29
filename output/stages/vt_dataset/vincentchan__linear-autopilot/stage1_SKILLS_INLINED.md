---
name: linear-autopilot
version: 1.0.2
description: Automate Linear task processing with Discord notifications and git sync. Use when setting up a kanban-to-agent workflow where Linear tasks trigger Clawdbot actions via Discord. Handles task intake, status updates, DM notifications, and auto-push to git. Supports any task type - research, content creation, code tasks, or custom workflows.
author: vincentchan
---

# Linear Autopilot

> **🔒 Security Note:** This skill mentions API keys, tokens, and webhook URLs because it teaches you how to set up integrations with Linear, Discord, and automation services (Make.com, Pipedream, Zapier). These are necessary for the tutorial — the skill does NOT collect or transmit your credentials. All setup happens on your local machine and the services you configure.

Automated pipeline: **Linear → Webhook Service → Discord → Clawdbot → Git**

Tasks created in Linear automatically trigger Clawdbot processing with real-time notifications and git sync for Obsidian/local access.

## Free Tier Limitations

Before setup, be aware of free plan limits:

| Service | Free Tier Limits | Recommendation |
|---------|------------------|----------------|
| **Linear** | 250 issues, unlimited members | Sufficient for most personal/small team use |
| **Make.com** | 1,000 ops/month, 2 scenarios, 15-min interval | ✅ **Best free option** — generous limits |
| **Pipedream** | ~100 credits (unclear reset), instant triggers | Good if you need real-time, burns credits fast |
| **Zapier** | 100 tasks/month, 5 zaps, 15-min polling, **no webhooks** | ⚠️ Paid plan required for this workflow |

**Important notes:**
- **Make.com** offers 1,000 ops/month free — our recommendation for free tier users
- **Pipedream** has instant webhooks but limited free credits that deplete quickly
- **Zapier** free plan does NOT support webhooks. You need a paid Zapier plan (Starter+)
- For budget-conscious users: **use Make.com**

## Setup

### 1. Configure Linear API

Run setup to store your Linear API key:

```bash
mkdir -p ~/.clawdbot
echo "LINEAR_API_KEY=lin_api_xxxxx" > ~/.clawdbot/linear.env
```

Get your API key from: Linear → Settings → API → Personal API keys

### 2. Get Linear IDs

Find your team and state IDs:

```bash
./scripts/linear-api.sh teams    # Get team ID
./scripts/linear-api.sh states   # Get state IDs (Todo, In Progress, Done)
```

Update `~/.clawdbot/linear-config.json`:

```json
{
  "teamId": "your-team-id",
  "states": {
    "todo": "state-id-for-todo",
    "inProgress": "state-id-for-in-progress",
    "done": "state-id-for-done"
  },
  "discord": {
    "notifyUserId": "your-discord-user-id",
    "taskChannelId": "your-linear-tasks-channel-id"
  },
  "git": {
    "autoPush": true,
    "commitPrefix": "task:"
  }
}
```

### 3. Set Up Webhook Service

Choose your preferred automation platform:

#### Option A: Make.com (Recommended for free tier)
- 1,000 operations/month free
- 15-minute minimum interval on free tier
- See `references/make-setup.md` for step-by-step guide

Quick setup:
1. Create scenario at make.com
2. Add Linear "Watch Issues" trigger
3. Add filter: state.name = "Todo"
4. Add Discord webhook action
5. Activate scenario

#### Option B: Pipedream (If you need instant triggers)
- Instant webhook triggers
- Limited free credits (deplete fast)
- See `references/pipedream-setup.md` for step-by-step guide

Quick setup:
1. Create workflow at pipedream.com with HTTP webhook trigger
2. Add Linear webhook pointing to your Pipedream URL
3. Add Discord "Send Message" step with Clawdbot bot token
4. Message template:
   ```
   <@BOT_ID>
   📋 New task: {{steps.trigger.event.data.title}}
     Status: {{steps.trigger.event.data.state.name}}
     ID: {{steps.trigger.event.data.identifier}}
   ```

#### Option B: Zapier (If you have a paid account)
- 100 tasks/month on free (very limited)
- Native Linear + Discord integrations
- See `references/zapier-setup.md` for step-by-step guide

Quick setup:
1. Create Zap: Linear (New Issue) → Discord (Send Channel Message)
2. Use webhook or bot integration for Discord
3. Map Linear fields to message template

### 4. Configure Discord Channel

Ensure Clawdbot listens to your task channel. In `clawdbot.json`:

```json
{
  "channels": {
    "discord": {
      "guilds": {
        "YOUR_GUILD_ID": {
          "channels": {
            "YOUR_TASK_CHANNEL_ID": {
              "allow": true,
              "requireMention": false
            }
          }
        }
      }
    }
  }
}
```

## Task Processing Workflow

When a task arrives in the Discord channel:

### 1. Acknowledge
- Reply in channel confirming receipt

### 2. Notify User via DM
```
Use message tool:
- action: send
- target: [user ID from config]
- message: "📋 New task: [ID] - [title]. Starting now..."
```

### 3. Process Task
- Update Linear status → "In Progress" via `./scripts/linear-api.sh start [task-id]`
- Execute the task (spawn sub-agent if complex)
- Save outputs to appropriate location (research/, content/, etc.)

### 4. Complete
- Update Linear status → "Done" via `./scripts/linear-api.sh done [task-id]`
- Add comment with results via `./scripts/linear-api.sh comment [task-id] "[summary]"`
- Send completion DM to user

### 5. Git Sync (if enabled)
```bash
git add [output files]
git commit -m "task: [ID] - [title]"
git push
```

## Script Reference

`scripts/linear-api.sh` commands:

| Command | Description |
|---------|-------------|
| `teams` | List teams and IDs |
| `states` | List workflow states |
| `get [id]` | Get task details |
| `pending` | List pending tasks |
| `start [id]` | Mark as In Progress |
| `done [id]` | Mark as Done |
| `comment [id] "text"` | Add comment to task |

## Example Task Types

This workflow handles any task type:

- **Research**: Spawn sub-agent, save to `research/[topic].md`
- **Content creation**: Generate drafts, save to `content/`
- **Code tasks**: Write/modify code, commit changes
- **Data processing**: Run scripts, output results
- **Custom**: Define your own output patterns

## Troubleshooting

**Tasks not triggering?**
- Check Pipedream workflow is enabled
- Verify Discord channel is in Clawdbot config
- Ensure `allowBots: true` if using webhook

**Linear API errors?**
- Verify API key in `~/.clawdbot/linear.env`
- Check team/state IDs are correct

**Git push failing?**
- Ensure git remote is configured
- Check SSH key or credentials

## [Additional Markdown]

### references/make-setup.md

# Make.com Setup Guide

Step-by-step guide to connect Linear → Discord via Make.com (formerly Integromat).

> ✅ **Recommended for free tier** - Make.com offers 1,000 operations/month free vs Pipedream's 100 credits. Better value for light usage.

## Create Scenario

1. Go to [make.com](https://make.com) and sign up (free)
2. Click **Create a new scenario**

## Step 1: Add Linear Trigger

1. Click the **+** button in the center
2. Search for **Linear** → Select **Watch Issues**
3. Click **Create a connection**:
   - Go to Linear → Settings → API → Personal API keys
   - Create new key, copy it
   - Paste into Make, name the connection
4. Configure the trigger:
   - **Team**: Select your team
   - **Limit**: 10 (how many to fetch per run)
   - Click **OK**

## Step 2: Add Filter (Important!)

Click the dotted line after Linear module:

1. Click **Set up a filter**
2. Label: "Only Todo tasks"
3. Condition:
   - Field: `state` → `name`
   - Operator: **Text operators: Equal to**
   - Value: `Todo`

This ensures only tasks in "Todo" status trigger the workflow.

## Step 3: Add Discord Webhook

1. Click **+** after the filter
2. Search for **Discord** → Select **Send a Message to a Channel via Webhook**
3. Create Discord webhook:
   - In Discord: Go to your #linear-tasks channel
   - Edit Channel → Integrations → Webhooks → **New Webhook**
   - Name it "Linear Tasks" or similar
   - Copy the webhook URL
4. Back in Make:
   - **Webhook URL**: Paste the Discord webhook URL
   - **Content**:
   ```
   <@YOUR_BOT_ID>
   📋 New task: {{1.title}}
     Status: {{1.state.name}}
     ID: {{1.identifier}}
   ```
   Replace `YOUR_BOT_ID` with your Clawdbot Discord bot's user ID.

## Step 4: Test

1. Click **Run once** (bottom left)
2. Go to Linear, create a test task with status "Todo"
3. Check Discord for the message
4. Verify Clawdbot responds

## Step 5: Activate

1. Toggle the scenario **ON** (bottom left switch)
2. Set schedule: **Immediately** for real-time, or choose interval
3. Click **Save**

## Flow Diagram

```
Linear (new/updated issue)
    ↓
Filter (state.name = "Todo")
    ↓
Discord Webhook → #linear-tasks
    ↓
Clawdbot processes task
```

## Free Tier Limits

| Feature | Make.com Free |
|---------|---------------|
| Operations | 1,000/month |
| Scenarios | 2 active |
| Interval | 15 minutes minimum |
| Data transfer | 100MB |

For typical task automation (a few tasks per day), 1,000 ops/month is plenty.

## Troubleshooting

### Tasks not triggering
- Check scenario is turned ON (green toggle)
- Verify Linear connection is valid
- Check filter condition (state.name = "Todo")
- Run manually with **Run once** to debug

### Discord message not appearing
- Verify webhook URL is correct
- Test webhook directly with curl:
  ```bash
  curl -X POST -H "Content-Type: application/json" \
    -d '{"content":"Test message"}' \
    YOUR_WEBHOOK_URL
  ```

### Filter not working
- Check spelling: "Todo" is case-sensitive
- Use **state** → **name** (not state.id)

## Comparison: Make vs Pipedream

| Feature | Make.com | Pipedream |
|---------|----------|-----------|
| Free operations | 1,000/month | 100 total (unclear reset) |
| Minimum interval | 15 min (free) | Instant |
| UI complexity | Moderate | Simpler |
| Linear integration | Native | Native |

**Verdict**: Make.com is better value for free tier. Pipedream is simpler if you're paying.

### references/pipedream-setup.md

# Pipedream Setup Guide

Step-by-step guide to connect Linear → Discord via Pipedream.

## Create Pipedream Workflow

1. Go to [pipedream.com](https://pipedream.com) and sign in
2. Click **New Workflow**
3. Name it "Linear to Discord" or similar

## Step 1: HTTP Webhook Trigger

1. Select **HTTP / Webhook** as trigger
2. Choose **HTTP Requests**
3. Copy the webhook URL (you'll need this for Linear)

## Step 2: Add Filters (Recommended)

Add filters to reduce noise and only process relevant events.

### Filter 1: Action Type

Only trigger on create/update (ignore deletes, archives, etc.):

1. Click **+** to add step
2. Choose **Filter**
3. Condition: `{{steps.trigger.event.body.action}}` is in `create, update`

### Filter 2: Task Status = Todo

Only notify when tasks enter "Todo" status (ready for processing):

1. Click **+** to add another Filter step
2. Condition: `{{steps.trigger.event.body.data.state.name}}` equals `Todo`

**Why this matters:**
- Ignores tasks still in Backlog (not ready)
- Ignores status changes to In Progress/Done (you'll handle those)
- Prevents duplicate notifications when you update the task
- Only fires when a task is moved to "Todo" = ready for Clawdbot

### Combined Logic

With both filters, Clawdbot only gets notified when:
- A new task is created with status "Todo", OR
- An existing task is moved to "Todo" status

This is the cleanest workflow: drag task to "Todo" in Linear → Clawdbot picks it up.

## Step 3: Discord Send Message

1. Click **+** to add step
2. Search for **Discord Bot** → **Send Message**
3. Connect your Discord bot account (use Clawdbot's bot token)
4. Configure:

**Guild:** Select your server (or leave empty for DM)

**Channel:** Your #linear-tasks channel ID

**Message:**
```
<@YOUR_BOT_ID>
📋 New task: {{steps.trigger.event.body.data.title}}
  Status: {{steps.trigger.event.body.data.state.name}}
  ID: {{steps.trigger.event.body.data.identifier}}
```

Replace `YOUR_BOT_ID` with your Clawdbot Discord bot's user ID.

## Step 4: Deploy

1. Click **Deploy** in top right
2. Your workflow is now live

## Configure Linear Webhook

1. Go to Linear → Settings → API → Webhooks
2. Click **New Webhook**
3. Configure:
   - **Label:** "Pipedream Discord"
   - **URL:** Your Pipedream webhook URL
   - **Team:** Select your team
   - **Events:** Check "Issues" (creates/updates)
4. Click **Create Webhook**

## Test

1. Create a new task in Linear
2. Check Pipedream workflow logs
3. Verify message appears in Discord channel
4. Confirm Clawdbot responds

## Troubleshooting

### Webhook not firing
- Check Linear webhook is enabled
- Verify URL is correct
- Check Pipedream workflow is deployed

### Discord message not sending
- Verify bot token is valid
- Check bot has permission to send in channel
- Confirm channel ID is correct

### Wrong data in message
- Check Pipedream step data explorer
- Verify field paths (e.g., `body.data.title` vs `event.data.title`)

## Advanced: Task Updates

To also notify on status changes, add another filter branch:

```
steps.trigger.event.body.action === "update" &&
steps.trigger.event.body.data.state !== steps.trigger.event.body.previousData?.state
```

This sends notifications when task status changes (e.g., moved to Done).

### references/zapier-setup.md

# Zapier Setup Guide

Step-by-step guide to connect Linear → Discord via Zapier.

> ⚠️ **Paid Plan Required:** Zapier free plan does not include webhooks or instant triggers. You need **Zapier Starter ($19.99/mo)** or higher for real-time Linear integration. If you're on free tier, use Pipedream instead.

## Create Zap

1. Go to [zapier.com](https://zapier.com) and sign in
2. Click **Create Zap**
3. Name it "Linear to Discord"

## Step 1: Trigger - Linear

1. Search for **Linear** app
2. Choose **New Issue** as trigger event
3. Connect your Linear account (OAuth)
4. Select your workspace and team
5. Test trigger to confirm connection

## Step 2: Action - Discord

1. Click **+** to add action
2. Search for **Discord**
3. Choose **Send Channel Message**
4. Connect your Discord bot:
   - Use **Webhooks by Zapier** for simpler setup, OR
   - Use **Discord Bot** integration with your Clawdbot token

### Option A: Discord Webhook (Simpler)

1. In Discord, go to your #linear-tasks channel
2. Edit Channel → Integrations → Webhooks → New Webhook
3. Copy webhook URL
4. In Zapier, use **Webhooks by Zapier** → **POST**
5. URL: Your Discord webhook URL
6. Payload:
```json
{
  "content": "<@YOUR_BOT_ID>\n📋 New task: {{title}}\n  Status: {{state_name}}\n  ID: {{identifier}}"
}
```

### Option B: Discord Bot (Direct)

1. In Zapier, choose Discord → Send Channel Message
2. Connect using Clawdbot's bot token
3. Channel: Your #linear-tasks channel
4. Message:
```
<@YOUR_BOT_ID>
📋 New task: {{1. Title}}
  Status: {{1. State Name}}
  ID: {{1. Identifier}}
```

## Step 3: Turn On

1. Test the Zap
2. Click **Publish** or **Turn On**

## Field Mapping Reference

Linear fields available in Zapier:

| Zapier Field | Description |
|--------------|-------------|
| `{{1. Title}}` | Task title |
| `{{1. Identifier}}` | Task ID (e.g., BAG-12) |
| `{{1. Description}}` | Task description |
| `{{1. State Name}}` | Current status |
| `{{1. Priority}}` | Priority level |
| `{{1. URL}}` | Link to task in Linear |

## Filters (Recommended)

Add filters to reduce noise and only process tasks ready for Clawdbot.

### Filter: Task Status = Todo

1. Add **Filter by Zapier** between trigger and action
2. Condition: `State Name` exactly matches `Todo`

**Why this matters:**
- Ignores tasks still in Backlog (not ready)
- Only fires when task is in "Todo" = ready for processing
- Prevents wasted Zapier tasks on irrelevant events

### For Task Updates (Optional Zap)

If you create a separate Zap for "Issue Updated in Linear":

1. Add Filter: `State Name` exactly matches `Todo`
2. This catches tasks moved to Todo from Backlog

**Recommended workflow:** Drag task to "Todo" in Linear → Clawdbot picks it up.

## Test

1. Create a new task in Linear
2. Check Zapier task history
3. Verify message appears in Discord
4. Confirm Clawdbot responds

## Troubleshooting

### Zap not triggering
- Check Zap is turned on
- Verify Linear account is connected
- Check Zapier task history for errors

### Discord message not sending
- Verify webhook URL or bot token
- Check bot has channel permissions
- Test webhook with curl first

### Rate limits
- Free Zapier: 100 tasks/month
- Consider batching or upgrading if heavy usage


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vincentchan",
  "slug": "linear-autopilot",
  "displayName": "Linear Autopilot",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771054387721,
    "commit": "https://github.com/openclaw/skills/commit/23689a404eac561e6224f4d3695e0453d6f905d1"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1769582642262,
      "commit": "https://github.com/clawdbot/skills/commit/ee56cba72f9db959f2f89969416f5040c28b1d85"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1769555935085,
      "commit": "https://github.com/clawdbot/skills/commit/1ef5723fa17659405a12987024f22355bc20f94d"
    }
  ]
}
```

### scripts/linear-api.sh

```shell
#!/bin/bash
# Linear API Helper Script
# Part of linear-autopilot skill

set -e

# Load API key
if [ -f ~/.clawdbot/linear.env ]; then
  source ~/.clawdbot/linear.env
elif [ -n "$LINEAR_API_KEY" ]; then
  : # Already set
else
  echo "Error: LINEAR_API_KEY not found"
  echo "Run: echo 'LINEAR_API_KEY=lin_api_xxx' > ~/.clawdbot/linear.env"
  exit 1
fi

# Load config if exists
CONFIG_FILE=~/.clawdbot/linear-config.json
if [ -f "$CONFIG_FILE" ]; then
  TEAM_ID=$(jq -r '.teamId // empty' "$CONFIG_FILE" 2>/dev/null)
  STATE_TODO=$(jq -r '.states.todo // empty' "$CONFIG_FILE" 2>/dev/null)
  STATE_IN_PROGRESS=$(jq -r '.states.inProgress // empty' "$CONFIG_FILE" 2>/dev/null)
  STATE_DONE=$(jq -r '.states.done // empty' "$CONFIG_FILE" 2>/dev/null)
fi

graphql() {
  local query="$1"
  curl -s -X POST https://api.linear.app/graphql \
    -H "Content-Type: application/json" \
    -H "Authorization: $LINEAR_API_KEY" \
    -d "{\"query\": \"$query\"}"
}

list_teams() {
  graphql "{ teams { nodes { id name } } }" | jq '.data.teams.nodes'
}

list_states() {
  if [ -z "$TEAM_ID" ]; then
    echo "Error: teamId not set in config"
    exit 1
  fi
  graphql "{ team(id: \\\"$TEAM_ID\\\") { states { nodes { id name type } } } }" | jq '.data.team.states.nodes'
}

get_task() {
  local task_id="$1"
  graphql "{ issue(id: \\\"$task_id\\\") { id identifier title description state { name } priority labels { nodes { name } } } }"
}

get_task_by_identifier() {
  local identifier="$1"
  graphql "{ issueSearch(query: \\\"$identifier\\\", first: 1) { nodes { id identifier title description state { name } } } }" | jq '.data.issueSearch.nodes[0]'
}

get_pending() {
  if [ -z "$TEAM_ID" ]; then
    echo "Error: teamId not set in config"
    exit 1
  fi
  graphql "{ team(id: \\\"$TEAM_ID\\\") { issues(filter: { state: { type: { in: [\\\"backlog\\\", \\\"unstarted\\\"] } } }, first: 50) { nodes { id identifier title state { name } } } } }" | jq '.data.team.issues.nodes'
}

update_status() {
  local task_id="$1"
  local state_id="$2"
  graphql "mutation { issueUpdate(id: \\\"$task_id\\\", input: { stateId: \\\"$state_id\\\" }) { success issue { identifier state { name } } } }"
}

start_task() {
  local task_id="$1"
  if [ -z "$STATE_IN_PROGRESS" ]; then
    echo "Error: states.inProgress not set in config"
    exit 1
  fi
  # Handle BAG-XX format
  if [[ "$task_id" == *-* ]]; then
    task_id=$(get_task_by_identifier "$task_id" | jq -r '.id')
  fi
  update_status "$task_id" "$STATE_IN_PROGRESS"
}

complete_task() {
  local task_id="$1"
  if [ -z "$STATE_DONE" ]; then
    echo "Error: states.done not set in config"
    exit 1
  fi
  if [[ "$task_id" == *-* ]]; then
    task_id=$(get_task_by_identifier "$task_id" | jq -r '.id')
  fi
  update_status "$task_id" "$STATE_DONE"
}

add_comment() {
  local task_id="$1"
  local comment="$2"
  if [[ "$task_id" == *-* ]]; then
    task_id=$(get_task_by_identifier "$task_id" | jq -r '.id')
  fi
  local escaped=$(echo "$comment" | sed 's/"/\\"/g' | sed ':a;N;$!ba;s/\n/\\n/g')
  graphql "mutation { commentCreate(input: { issueId: \\\"$task_id\\\", body: \\\"$escaped\\\" }) { success } }"
}

case "$1" in
  teams) list_teams ;;
  states) list_states ;;
  get) get_task "$2" ;;
  find) get_task_by_identifier "$2" ;;
  pending) get_pending ;;
  start) start_task "$2" ;;
  done) complete_task "$2" ;;
  comment) add_comment "$2" "$3" ;;
  help|--help|-h|"")
    echo "Linear API Helper - linear-autopilot skill"
    echo ""
    echo "Setup:"
    echo "  echo 'LINEAR_API_KEY=lin_api_xxx' > ~/.clawdbot/linear.env"
    echo ""
    echo "Commands:"
    echo "  teams              List teams and IDs"
    echo "  states             List workflow states for configured team"
    echo "  get <id>           Get task by Linear ID"
    echo "  find <identifier>  Get task by identifier (e.g., BAG-12)"
    echo "  pending            List pending tasks"
    echo "  start <id>         Mark task as In Progress"
    echo "  done <id>          Mark task as Done"
    echo "  comment <id> <text> Add comment to task"
    ;;
  *)
    echo "Unknown command: $1"
    echo "Run '$0 help' for usage"
    exit 1
    ;;
esac
```

