---
name: tpm-copilot
description: "AI-powered operating system for Technical Program Managers and Project Managers. Pulls data from Jira, Linear, GitHub, and calendars to auto-generate status reports, track risks and blockers, manage meeting workflows, map dependencies, and deliver stakeholder dashboards. Use when: (1) generating status reports or program updates, (2) tracking risks, blockers, or stale tickets, (3) preparing meeting agendas or extracting action items, (4) mapping cross-team dependencies, (5) creating stakeholder dashboards, (6) monitoring sprint health or velocity, (7) writing executive summaries, or (8) automating any TPM/PM workflow."
---

# TPM Copilot

Your AI program management operator. Pulls from Jira, Linear, GitHub, and calendars — synthesizes everything into status reports, risk alerts, meeting prep, and stakeholder dashboards.

## Setup

### Dependencies

```bash
pip3 install requests
```

For GitHub: install `gh` CLI and authenticate (`gh auth login`).

### API Connections (configure in `config.json`)

- **Jira** — `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN` (Atlassian API token)
- **Linear** — `LINEAR_API_KEY`
- **GitHub** — uses `gh` CLI (already authenticated) or `GITHUB_TOKEN`
- **Slack** — `SLACK_WEBHOOK_URL` (for report delivery)
- **Calendar** — iCal URL or Google Calendar API

Not all required — skill adapts to what's configured.

### Workspace

```
tpm/
├── config.json           # API keys, project settings, team config
├── programs/             # Per-program data
│   └── program-name/
│       ├── config.json   # Program-specific settings (board IDs, repos, teams)
│       ├── reports/      # Generated status reports
│       ├── risks/        # Risk register snapshots
│       └── dependencies/ # Dependency maps
├── templates/            # Report templates
├── meetings/             # Meeting notes and action items
└── state.json            # Persistent state (last check timestamps, etc.)
```

Run `scripts/init-workspace.sh` to create this structure.

## Core Workflows

### 1. Status Report Generator

The flagship workflow. Pulls from all connected tools, generates audience-specific reports.

```bash
scripts/status-report.sh --program "my-program" --audience exec
scripts/status-report.sh --program "my-program" --audience eng
scripts/status-report.sh --program "my-program" --audience full
scripts/status-report.sh --program "my-program" --audience exec --deliver slack
```

**Data pulled:**
- Jira/Linear: sprint progress, tickets by status, velocity, blockers, recent completions
- GitHub: PRs merged/open/stale, CI status, release tags
- Calendar: upcoming milestones, meetings this week

**Audience formats:**
- **exec** — 3-5 bullet executive summary, RAG status per workstream, top risks, key decisions needed. Under 200 words.
- **eng** — sprint metrics, PR review queue, blockers, velocity trends, upcoming deadlines
- **full** — comprehensive program update with all sections, dependencies, action items

**Delivery options:**
- stdout (default) — prints to terminal
- slack — posts to configured webhook
- email — sends via Resend/SMTP
- confluence — creates/updates a Confluence page
- file — saves to `programs/<name>/reports/`

### 2. Risk & Blocker Radar

Proactive scanning for problems before they become crises.

```bash
scripts/risk-radar.sh --program "my-program"
scripts/risk-radar.sh --program "my-program" --alert     # Send alerts for new risks
scripts/risk-radar.sh --program "my-program" --history    # Show risk trends
```

**Auto-detected risks:**
- **Stale tickets** — no updates in N days (configurable, default 5)
- **Blocked tickets** — status = blocked, or flagged
- **PR review bottlenecks** — PRs open >48h without review
- **Sprint scope creep** — tickets added mid-sprint
- **Missed commitments** — tickets rolled over from previous sprint
- **CI failures** — broken builds on main branch
- **Dependency delays** — upstream team's deliverables slipping

**Risk register** maintained as JSON in `programs/<name>/risks/`:
```json
{
  "id": "RISK-001",
  "severity": "high",
  "category": "delivery",
  "title": "Auth service migration blocked on Team B API",
  "detected_at": "2026-02-24",
  "source": "jira_blocked_ticket",
  "ticket": "PROJ-1234",
  "status": "open",
  "mitigation": "",
  "owner": ""
}
```

### 3. Meeting Autopilot

Automate meeting prep, notes processing, and follow-up tracking.

```bash
scripts/meeting-prep.sh --program "my-program" --type standup
scripts/meeting-prep.sh --program "my-program" --type sprint-review
scripts/meeting-prep.sh --program "my-program" --type exec-sync
scripts/meeting-prep.sh --program "my-program" --type program-review

scripts/process-notes.sh --file meeting-notes.md         # Extract action items
scripts/action-tracker.sh --program "my-program"          # Show overdue actions
scripts/action-tracker.sh --program "my-program" --create-tickets  # Create Jira tickets for actions
```

**Meeting types and auto-generated agendas:**
- **standup** — yesterday's completions, today's focus, blockers (from Jira)
- **sprint-review** — sprint metrics, completed work, demos, carry-over items
- **exec-sync** — program RAG, top risks, decisions needed, timeline status
- **program-review** — full workstream status, dependencies, resource needs

**Notes processing:**
- Parse markdown notes for action items (lines starting with `AI:`, `TODO:`, `ACTION:`, or `[ ]`)
- Extract owners and due dates
- Optionally create Jira/Linear tickets
- Track completion status across meetings

### 4. Dependency Tracker

Map and monitor cross-team dependencies.

```bash
scripts/dependency-map.sh --program "my-program"           # Generate dependency map
scripts/dependency-map.sh --program "my-program" --check   # Check for slips
scripts/dependency-map.sh --program "my-program" --alert   # Alert on at-risk dependencies
```

**Sources:**
- Jira issue links (blocks/is-blocked-by)
- Jira/Linear labels (e.g., `depends-on:team-b`)
- Manual entries in `programs/<name>/dependencies/deps.json`

**Output:**
- Markdown dependency table with status
- Critical path highlighting
- Alert when upstream dependencies slip

### 5. Program Dashboard

Quick terminal dashboard for program health.

```bash
scripts/dashboard.sh --program "my-program"
```

Shows:
- Overall RAG status
- Sprint progress (% complete, days remaining)
- Open risks by severity
- PR review queue
- Upcoming milestones
- Action items overdue

## Configuration

### Program Config (`programs/<name>/config.json`)

```json
{
  "name": "Project Phoenix",
  "workstreams": [
    {
      "name": "Backend",
      "jira_project": "PHX",
      "jira_board_id": "123",
      "github_repos": ["org/backend-api"],
      "team_lead": "Alice"
    },
    {
      "name": "Frontend",
      "jira_project": "PHX",
      "jira_board_id": "124",
      "github_repos": ["org/web-app"],
      "team_lead": "Bob"
    }
  ],
  "milestones": [
    {"name": "Alpha Release", "date": "2026-03-15", "status": "on-track"},
    {"name": "Beta Release", "date": "2026-04-30", "status": "on-track"}
  ],
  "stakeholders": {
    "exec": ["vp-eng@company.com"],
    "eng": ["#eng-phoenix-slack-channel"],
    "full": ["phoenix-team@company.com"]
  },
  "settings": {
    "stale_ticket_days": 5,
    "pr_review_threshold_hours": 48,
    "sprint_length_weeks": 2,
    "tracker": "jira"
  }
}
```

### Tracker Selection

Set `settings.tracker` to `"jira"` or `"linear"`. Scripts auto-adapt API calls accordingly.

## Cron Integration

- **Daily standup prep** — generate at 8:30 AM before standup
- **Daily risk scan** — run at end of day, alert on new risks
- **Weekly status report** — generate and deliver Monday AM
- **Action item follow-up** — check overdue items daily
- **Sprint boundary** — auto-generate sprint review data on last day of sprint

## References

- `references/jira-setup.md` — Jira API authentication and project configuration
- `references/linear-setup.md` — Linear API setup and GraphQL queries
- `references/report-templates.md` — Customizing report formats and sections
- `references/risk-categories.md` — Risk taxonomy and severity definitions

## [Additional Markdown]

### references/jira-setup.md

# Jira API Setup

## 1. Get API Token
1. Go to https://id.atlassian.com/manage-profile/security/api-tokens
2. Click "Create API token"
3. Name it "TPM Copilot"
4. Copy the token

## 2. Find Your Base URL
Your Jira Cloud URL: `https://yourcompany.atlassian.net`

## 3. Configure
In `tpm/config.json`:
```json
{
  "jira": {
    "base_url": "https://yourcompany.atlassian.net",
    "email": "you@company.com",
    "api_token": "your-api-token"
  }
}
```

Or environment variables:
```bash
export JIRA_BASE_URL="https://yourcompany.atlassian.net"
export JIRA_EMAIL="you@company.com"
export JIRA_API_TOKEN="your-api-token"
```

## 4. Program Config
In `tpm/programs/<name>/config.json`, set per-workstream:
```json
{
  "workstreams": [
    {
      "name": "Backend",
      "jira_project": "BACK",
      "jira_board_id": "123"
    }
  ]
}
```

## Finding Board IDs
```bash
curl -s "https://yourcompany.atlassian.net/rest/agile/1.0/board" \
  -u "email:token" | python3 -m json.tool
```

## JQL Queries Used
- Sprint progress: `project = X AND sprint in openSprints()`
- Blockers: `project = X AND (status = Blocked OR labels = blocked)`
- Stale: `project = X AND updated < "-5d" AND status NOT IN (Done, Closed)`
- Recent: `project = X AND status changed to Done AFTER -7d`
- Scope creep: `project = X AND sprint in openSprints() AND created > -3d`

## Rate Limits
- Basic auth: 100 requests/minute
- Recommended: cache responses, batch where possible

### references/linear-setup.md

# Linear API Setup

## 1. Get API Key
1. Go to Linear → Settings → API → Personal API keys
2. Create a new key
3. Copy it

## 2. Configure
In `tpm/config.json`:
```json
{
  "tracker": "linear",
  "linear": {
    "api_key": "lin_api_xxxxx"
  }
}
```

Or: `export LINEAR_API_KEY="lin_api_xxxxx"`

## 3. Finding Team IDs
```bash
curl -s https://api.linear.app/graphql \
  -H "Authorization: lin_api_xxxxx" \
  -H "Content-Type: application/json" \
  -d '{"query": "{ teams { nodes { id name } } }"}' | python3 -m json.tool
```

## 4. Program Config
```json
{
  "workstreams": [
    {
      "name": "Backend",
      "linear_team_id": "team-uuid-here"
    }
  ]
}
```

## GraphQL Queries Used

### Active Cycle (Sprint)
```graphql
query($teamId: String!) {
  team(id: $teamId) {
    activeCycle {
      progress
      endsAt
      issues {
        nodes { title identifier state { name } assignee { name } updatedAt }
      }
    }
  }
}
```

### Blocked Issues
```graphql
query($teamId: String!) {
  team(id: $teamId) {
    issues(filter: { labels: { name: { eq: "blocked" } } }) {
      nodes { title identifier assignee { name } }
    }
  }
}
```

## Rate Limits
- 1,500 requests per hour per key
- GraphQL complexity limit: 10,000 per query

### references/report-templates.md

# Report Templates & Customization

## Audience Formats

### Executive Summary (`--audience exec`)
Target: VPs, C-suite, stakeholders who need the 30-second version.
- RAG status per workstream (Red/Amber/Green)
- 3-5 bullet key highlights
- Top risks (max 3)
- Decisions needed from leadership
- Upcoming milestones
- **Under 200 words total**

### Engineering Update (`--audience eng`)
Target: Engineering leads, tech leads, ICs who need sprint details.
- Sprint progress by status category
- Completed items (last 7 days)
- Current blockers with owners
- Stale ticket warnings
- PR review queue (needs-review flagged)
- CI health status

### Full Program Update (`--audience full`)
Target: Program stakeholders, cross-functional partners.
- Overall RAG with per-workstream detail
- Status tables per workstream
- Complete issue lists (done, blocked, stale)
- GitHub metrics per repo
- Milestone tracking table
- Full risk register
- Dependency status

## RAG Status Logic

Automatic RAG calculation per workstream:

- **🔴 RED**: 3+ blockers OR <30% sprint completion
- **🟡 AMBER**: 1+ blockers OR 3+ stale tickets OR <60% sprint completion
- **🟢 GREEN**: No blockers, minimal stale tickets, >60% completion

Override: add `"rag_override": "red"` to workstream config for manual control.

## Customizing Reports

### Add custom sections
Edit program config `report_sections`:
```json
{
  "report_sections": {
    "exec": ["rag", "highlights", "risks", "milestones", "decisions"],
    "eng": ["sprint", "completed", "blockers", "stale", "github"],
    "full": ["rag", "sprint", "completed", "blockers", "stale", "github", "milestones", "risks", "dependencies"]
  }
}
```

### Custom delivery
Add to program config:
```json
{
  "delivery": {
    "exec": {"via": "email", "to": ["vp@company.com"]},
    "eng": {"via": "slack", "channel": "#eng-updates"},
    "full": {"via": "confluence", "space": "ENG", "page_title": "Program Status"}
  }
}
```

### references/risk-categories.md

# Risk Categories & Severity

## Severity Levels

### 🔴 Critical
- Program timeline at immediate risk
- Blocking multiple teams
- Requires executive escalation
- Examples: key person departure, critical dependency failure, security incident

### 🟠 High
- Likely to cause delay if not addressed within 1-2 days
- Blocking at least one team member
- Examples: blocked tickets, CI failures on main, missed sprint commitments

### 🟡 Medium
- Could cause delay if not addressed within a sprint
- Quality or velocity concern
- Examples: stale tickets, PR review bottlenecks, scope creep

### 🔵 Low
- Informational, worth tracking
- No immediate impact
- Examples: tech debt accumulation, minor process gaps

## Auto-Detected Risk Categories

| Category | Source | Default Severity | Trigger |
|----------|--------|-----------------|---------|
| `blocker` | Jira/Linear | High | Ticket status = Blocked |
| `delivery` | Jira/Linear | Medium | N+ stale tickets in sprint |
| `scope` | Jira/Linear | Medium | 5+ tickets added mid-sprint |
| `review_bottleneck` | GitHub | Medium | PRs open > threshold hours |
| `ci` | GitHub | High | 2+ consecutive CI failures on main |
| `dependency` | Jira links | High | Upstream dependency not complete |

## Manual Risk Entry

Add to `programs/<name>/risks/register.json`:
```json
{
  "id": "RISK-MANUAL-001",
  "severity": "high",
  "category": "resource",
  "title": "Senior engineer on PTO weeks 10-11, no backup for auth service",
  "detected_at": "2026-02-24",
  "source": "manual",
  "status": "open",
  "mitigation": "Cross-training session scheduled for week 9",
  "owner": "Alice"
}
```

## Risk Lifecycle
1. **Detected** — auto-scan or manual entry
2. **Open** — actively being tracked
3. **Mitigated** — mitigation in place, monitoring
4. **Resolved** — no longer a risk
5. **Accepted** — acknowledged, no action planned


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "reighlan",
  "slug": "tpm-copilot",
  "displayName": "TPM Copilot",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771970763036,
    "commit": "https://github.com/openclaw/skills/commit/dc74b1d9d4f37d82f9ebf1de63298c15eafe92ca"
  },
  "history": []
}
```

### scripts/action-tracker.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PROGRAM=""
CREATE_TICKETS=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --program) PROGRAM="$2"; shift 2 ;;
    --create-tickets) CREATE_TICKETS=true; shift ;;
    *) shift ;;
  esac
done

BASE_DIR="${TPM_DIR:-$HOME/.openclaw/workspace/tpm}"

export TPM_BASE_DIR="$BASE_DIR"
export TPM_CREATE_TICKETS="$CREATE_TICKETS"

python3 << 'PYEOF'
import json, os, sys
from datetime import datetime

base_dir = os.environ["TPM_BASE_DIR"]
create_tickets = os.environ["TPM_CREATE_TICKETS"] == "true"

actions_file = os.path.join(base_dir, "meetings", "actions.json")
if not os.path.exists(actions_file):
    print("No action items tracked yet. Run process-notes.sh on meeting notes first.")
    sys.exit(0)

with open(actions_file) as f:
    actions = json.load(f)

now = datetime.now().strftime("%Y-%m-%d")

open_actions = [a for a in actions if a.get("status") != "done"]
overdue = [a for a in open_actions if a.get("due_date") and a["due_date"] < now]
due_today = [a for a in open_actions if a.get("due_date") == now]
upcoming = [a for a in open_actions if a.get("due_date", "9999") > now]
no_date = [a for a in open_actions if not a.get("due_date")]
done = [a for a in actions if a.get("status") == "done"]

print("📋 Action Item Tracker")
print("=" * 50)
print(f"   Total: {len(actions)} | Open: {len(open_actions)} | Done: {len(done)} | Overdue: {len(overdue)}")
print()

if overdue:
    print("🔴 OVERDUE:")
    for a in overdue:
        print(f"   ❗ {a['description']}")
        print(f"      Owner: {a.get('owner', '?')} | Due: {a['due_date']} | From: {os.path.basename(a.get('source_file', '?'))}")
    print()

if due_today:
    print("🟡 DUE TODAY:")
    for a in due_today:
        print(f"   ⏰ {a['description']}")
        print(f"      Owner: {a.get('owner', '?')}")
    print()

if upcoming:
    print("🟢 UPCOMING:")
    for a in sorted(upcoming, key=lambda x: x.get("due_date", "9999"))[:10]:
        print(f"   📌 {a['description']}")
        print(f"      Owner: {a.get('owner', '?')} | Due: {a.get('due_date', 'no date')}")
    print()

if no_date:
    print(f"⚪ NO DUE DATE ({len(no_date)}):")
    for a in no_date[:5]:
        print(f"   • {a['description']} → {a.get('owner', '?')}")
    if len(no_date) > 5:
        print(f"   ... and {len(no_date) - 5} more")
    print()

if create_tickets:
    print("🎫 Creating Jira tickets for open action items...")
    # Load global config for Jira
    gc_path = os.path.join(base_dir, "config.json")
    global_config = {}
    if os.path.exists(gc_path):
        with open(gc_path) as f: global_config = json.load(f)
    
    jira_config = global_config.get("jira", {})
    jira_url = jira_config.get("base_url", "") or os.environ.get("JIRA_BASE_URL", "")
    jira_email = jira_config.get("email", "") or os.environ.get("JIRA_EMAIL", "")
    jira_token = jira_config.get("api_token", "") or os.environ.get("JIRA_API_TOKEN", "")
    
    if not all([jira_url, jira_email, jira_token]):
        print("   ⚠️ Jira not configured. Set JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN")
    else:
        import requests
        auth = (jira_email, jira_token)
        created = 0
        for a in open_actions:
            if a.get("jira_ticket"):
                continue
            try:
                resp = requests.post(
                    f"{jira_url}/rest/api/3/issue",
                    auth=auth,
                    headers={"Content-Type": "application/json"},
                    json={
                        "fields": {
                            "project": {"key": a.get("project", "TASK")},
                            "summary": f"[Action Item] {a['description'][:200]}",
                            "issuetype": {"name": "Task"},
                            "description": {
                                "type": "doc", "version": 1,
                                "content": [{"type": "paragraph", "content": [{"type": "text", "text": f"From meeting notes: {a.get('source_file', '?')}\nOwner: {a.get('owner', '?')}\nDue: {a.get('due_date', '?')}"}]}]
                            }
                        }
                    },
                    timeout=10
                )
                if resp.status_code in (200, 201):
                    ticket_key = resp.json().get("key", "?")
                    a["jira_ticket"] = ticket_key
                    created += 1
                    print(f"   ✅ {ticket_key}: {a['description'][:60]}")
            except Exception as e:
                print(f"   ❌ Failed: {e}")
        
        # Save updated actions
        with open(actions_file, "w") as f:
            json.dump(actions, f, indent=2)
        print(f"\n   Created {created} Jira tickets")
PYEOF
```

### scripts/add-program.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

NAME=""
TRACKER=""
PROJECT=""
REPO=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --name) NAME="$2"; shift 2 ;;
    --tracker) TRACKER="$2"; shift 2 ;;
    --project) PROJECT="$2"; shift 2 ;;
    --repo) REPO="$2"; shift 2 ;;
    *) shift ;;
  esac
done

[ -z "$NAME" ] && { echo "Usage: add-program.sh --name <slug> [--tracker jira|linear] [--project KEY] [--repo owner/repo]"; exit 1; }

BASE_DIR="${TPM_DIR:-$HOME/.openclaw/workspace/tpm}"
PROG_DIR="$BASE_DIR/programs/$NAME"

mkdir -p "$PROG_DIR"/{reports,risks,dependencies}

if [ ! -f "$PROG_DIR/config.json" ]; then
  DISPLAY_NAME=$(echo "$NAME" | sed 's/-/ /g' | awk '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) tolower(substr($i,2));}1')
  cat > "$PROG_DIR/config.json" << EOF
{
  "name": "$DISPLAY_NAME",
  "slug": "$NAME",
  "tracker": "${TRACKER:-jira}",
  "workstreams": [
    {
      "name": "Main",
      "jira_project": "${PROJECT:-}",
      "jira_board_id": "",
      "linear_team_id": "",
      "github_repos": [$([ -n "$REPO" ] && echo "\"$REPO\"" || echo "")],
      "team_lead": ""
    }
  ],
  "milestones": [],
  "stakeholders": {
    "exec": [],
    "eng": [],
    "full": []
  },
  "settings": {
    "stale_ticket_days": 5,
    "pr_review_threshold_hours": 48,
    "sprint_length_weeks": 2
  }
}
EOF
fi

echo "✅ Program added: $NAME"
echo "   Directory: $PROG_DIR"
echo "   Edit $PROG_DIR/config.json to configure workstreams, repos, and milestones"
```

### scripts/dashboard.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PROGRAM=""
[ "$1" = "--program" ] && PROGRAM="$2" || PROGRAM="${1:-}"

[ -z "$PROGRAM" ] && { echo "Usage: dashboard.sh --program <name>"; exit 1; }

BASE_DIR="${TPM_DIR:-$HOME/.openclaw/workspace/tpm}"
PROG_DIR="$BASE_DIR/programs/$PROGRAM"

[ ! -d "$PROG_DIR" ] && { echo "❌ Program not found: $PROGRAM"; exit 1; }

export TPM_BASE_DIR="$BASE_DIR"
export TPM_PROG_DIR="$PROG_DIR"

python3 << 'PYEOF'
import json, os, glob
from datetime import datetime

base_dir = os.environ["TPM_BASE_DIR"]
prog_dir = os.environ["TPM_PROG_DIR"]

prog_config = {}
pc_path = os.path.join(prog_dir, "config.json")
if os.path.exists(pc_path):
    with open(pc_path) as f: prog_config = json.load(f)

name = prog_config.get("name", "Unknown")
now = datetime.now()

# Risks
risks = []
register_path = os.path.join(prog_dir, "risks", "register.json")
if os.path.exists(register_path):
    with open(register_path) as f: risks = json.load(f)
open_risks = [r for r in risks if r.get("status") == "open"]
critical = len([r for r in open_risks if r.get("severity") in ("critical", "high")])

# Actions
actions = []
actions_path = os.path.join(base_dir, "meetings", "actions.json")
if os.path.exists(actions_path):
    with open(actions_path) as f: actions = json.load(f)
overdue = len([a for a in actions if a.get("status") != "done" and a.get("due_date", "9999") < now.strftime("%Y-%m-%d")])

# Reports
reports = glob.glob(os.path.join(prog_dir, "reports", "*.md"))

# Dependencies
deps = []
deps_path = os.path.join(prog_dir, "dependencies", "deps.json")
if os.path.exists(deps_path):
    with open(deps_path) as f: deps = json.load(f)
at_risk_deps = len([d for d in deps if d.get("from_status", "").lower() not in ("done", "closed", "resolved")])

# State
state = {}
state_path = os.path.join(base_dir, "state.json")
if os.path.exists(state_path):
    with open(state_path) as f: state = json.load(f)

W = 48
print("┌" + "─" * W + "┐")
print(f"│{'📊 ' + name:^{W+1}s}│")
print(f"│{now.strftime('%A, %B %d, %Y'):^{W}s}│")
print("├" + "─" * W + "┤")

# Workstreams
ws_list = prog_config.get("workstreams", [])
if ws_list:
    print(f"│  {'Workstreams':40s}      │")
    print(f"│  {'─' * 42}      │")
    for ws in ws_list:
        lead = ws.get("team_lead", "TBD")
        repos = len(ws.get("github_repos", []))
        tracker_key = ws.get("jira_project") or ws.get("linear_team_id") or "?"
        line = f"{ws.get('name', '?')} ({tracker_key}) — {lead}"
        print(f"│  {line:44s}    │")

print("├" + "─" * W + "┤")

# Risks
risk_color = "🔴" if critical > 0 else "🟡" if open_risks else "🟢"
print(f"│  {risk_color} Risks: {len(open_risks)} open ({critical} high/critical)       │")

# Actions
action_color = "🔴" if overdue > 0 else "🟢"
open_actions = len([a for a in actions if a.get("status") != "done"])
print(f"│  {action_color} Actions: {open_actions} open ({overdue} overdue)             │")

# Dependencies
dep_color = "🔴" if at_risk_deps > 0 else "🟢"
print(f"│  {dep_color} Dependencies: {len(deps)} tracked ({at_risk_deps} at risk)     │")

# Milestones
milestones = prog_config.get("milestones", [])
upcoming = [m for m in milestones if m.get("date", "") >= now.strftime("%Y-%m-%d")]
if upcoming:
    print("├" + "─" * W + "┤")
    print(f"│  {'Upcoming Milestones':44s}    │")
    for m in upcoming[:3]:
        status = m.get("status", "TBD")
        emoji = "🟢" if status == "on-track" else "🟡" if status == "at-risk" else "🔴" if status == "behind" else "⚪"
        days = (datetime.strptime(m["date"], "%Y-%m-%d") - now).days
        line = f"{emoji} {m['name']} — {m['date']} ({days}d)"
        print(f"│  {line:46s}  │")

print("├" + "─" * W + "┤")
last_report = state.get("last_status_report", "never")
last_scan = state.get("last_risk_scan", "never")
if last_report != "never":
    last_report = datetime.fromisoformat(last_report).strftime("%b %d %H:%M")
if last_scan != "never":
    last_scan = datetime.fromisoformat(last_scan).strftime("%b %d %H:%M")
print(f"│  Last report: {last_report:14s} Last scan: {last_scan:11s} │")
print(f"│  Reports generated: {len(reports):<27d} │")
print("└" + "─" * W + "┘")
PYEOF
```

### scripts/dependency-map.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PROGRAM=""
CHECK=false
ALERT=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --program) PROGRAM="$2"; shift 2 ;;
    --check) CHECK=true; shift ;;
    --alert) ALERT=true; shift ;;
    *) shift ;;
  esac
done

[ -z "$PROGRAM" ] && { echo "Usage: dependency-map.sh --program <name> [--check] [--alert]"; exit 1; }

BASE_DIR="${TPM_DIR:-$HOME/.openclaw/workspace/tpm}"
PROG_DIR="$BASE_DIR/programs/$PROGRAM"

[ ! -d "$PROG_DIR" ] && { echo "❌ Program not found: $PROGRAM"; exit 1; }

export TPM_BASE_DIR="$BASE_DIR"
export TPM_PROG_DIR="$PROG_DIR"
export TPM_CHECK="$CHECK"
export TPM_ALERT="$ALERT"

python3 << 'PYEOF'
import json, os, sys
from datetime import datetime

try:
    import requests
except ImportError:
    print("pip3 install requests"); sys.exit(1)

base_dir = os.environ["TPM_BASE_DIR"]
prog_dir = os.environ["TPM_PROG_DIR"]
do_check = os.environ["TPM_CHECK"] == "true"
do_alert = os.environ["TPM_ALERT"] == "true"

global_config = {}
gc_path = os.path.join(base_dir, "config.json")
if os.path.exists(gc_path):
    with open(gc_path) as f: global_config = json.load(f)

prog_config = {}
pc_path = os.path.join(prog_dir, "config.json")
if os.path.exists(pc_path):
    with open(pc_path) as f: prog_config = json.load(f)

deps_dir = os.path.join(prog_dir, "dependencies")
os.makedirs(deps_dir, exist_ok=True)
deps_file = os.path.join(deps_dir, "deps.json")

# Load manual dependencies
dependencies = []
if os.path.exists(deps_file):
    with open(deps_file) as f: dependencies = json.load(f)

# Auto-discover from Jira issue links
jira_config = global_config.get("jira", {})
jira_url = jira_config.get("base_url", "") or os.environ.get("JIRA_BASE_URL", "")
jira_email = jira_config.get("email", "") or os.environ.get("JIRA_EMAIL", "")
jira_token = jira_config.get("api_token", "") or os.environ.get("JIRA_API_TOKEN", "")

if jira_url and jira_email and jira_token:
    auth = (jira_email, jira_token)
    for ws in prog_config.get("workstreams", []):
        project = ws.get("jira_project", "")
        if not project: continue
        try:
            resp = requests.get(
                f"{jira_url}/rest/api/3/search",
                auth=auth,
                params={
                    "jql": f'project = {project} AND issuefunction in linkedIssuesOf("project = {project}", "is blocked by")',
                    "maxResults": 50,
                    "fields": "summary,issuelinks,status"
                },
                timeout=15
            )
            if resp.status_code == 200:
                for issue in resp.json().get("issues", []):
                    for link in issue["fields"].get("issuelinks", []):
                        if link.get("type", {}).get("name") == "Blocks":
                            blocker = link.get("inwardIssue", {})
                            if blocker:
                                dep = {
                                    "from_ticket": blocker.get("key", "?"),
                                    "from_summary": blocker.get("fields", {}).get("summary", ""),
                                    "from_status": blocker.get("fields", {}).get("status", {}).get("name", "?"),
                                    "to_ticket": issue["key"],
                                    "to_summary": issue["fields"].get("summary", ""),
                                    "to_status": issue["fields"].get("status", {}).get("name", "?"),
                                    "type": "blocks",
                                    "source": "jira_link",
                                }
                                # Deduplicate
                                if not any(d.get("from_ticket") == dep["from_ticket"] and d.get("to_ticket") == dep["to_ticket"] for d in dependencies):
                                    dependencies.append(dep)
        except:
            pass

program_name = prog_config.get("name", "Unknown")
print(f"🔗 Dependency Map — {program_name}")
print("=" * 50)

if not dependencies:
    print("   No dependencies found.")
    print("   Add manually to: dependencies/deps.json")
    print('   Format: [{"from_ticket": "X-1", "to_ticket": "Y-2", "type": "blocks", "from_status": "In Progress"}]')
    sys.exit(0)

# Display
at_risk = []
for d in dependencies:
    from_status = d.get("from_status", "?")
    blocked = from_status.lower() not in ("done", "closed", "resolved")
    
    if blocked:
        icon = "🔴"
        at_risk.append(d)
    else:
        icon = "🟢"
    
    print(f"\n   {icon} {d.get('from_ticket', '?')} → blocks → {d.get('to_ticket', '?')}")
    print(f"      Upstream: {d.get('from_summary', '?')[:60]} [{from_status}]")
    print(f"      Blocked:  {d.get('to_summary', '?')[:60]} [{d.get('to_status', '?')}]")

print(f"\n   Total: {len(dependencies)} dependencies | At risk: {len(at_risk)}")

if do_check and at_risk:
    print(f"\n   ⚠️ {len(at_risk)} dependency(ies) at risk — upstream not complete:")
    for d in at_risk:
        print(f"      • {d['from_ticket']} [{d.get('from_status', '?')}] blocking {d['to_ticket']}")

# Save discovered dependencies
with open(deps_file, "w") as f:
    json.dump(dependencies, f, indent=2)

# Alert
if do_alert and at_risk:
    webhook = global_config.get("slack", {}).get("webhook_url", "") or os.environ.get("SLACK_WEBHOOK_URL", "")
    if webhook:
        text = f"🔗 *Dependency Alert — {program_name}*\n\n{len(at_risk)} at-risk dependencies:\n\n"
        for d in at_risk:
            text += f"• {d['from_ticket']} [{d.get('from_status','?')}] → blocks → {d['to_ticket']}\n"
        try:
            requests.post(webhook, json={"text": text}, timeout=10)
            print("\n   📤 Alert sent to Slack")
        except:
            pass
PYEOF
```

### scripts/init-workspace.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="${TPM_DIR:-$HOME/.openclaw/workspace/tpm}"

echo "Initializing TPM Copilot workspace at: $BASE_DIR"
mkdir -p "$BASE_DIR"/{programs,templates,meetings}

if [ ! -f "$BASE_DIR/config.json" ]; then
  cat > "$BASE_DIR/config.json" << 'EOF'
{
  "tracker": "jira",
  "jira": {
    "base_url": "",
    "email": "",
    "api_token": ""
  },
  "linear": {
    "api_key": ""
  },
  "github": {
    "token": "",
    "method": "gh_cli"
  },
  "slack": {
    "webhook_url": ""
  },
  "email": {
    "provider": "resend",
    "api_key": "",
    "from": ""
  },
  "defaults": {
    "stale_ticket_days": 5,
    "pr_review_threshold_hours": 48,
    "sprint_length_weeks": 2
  }
}
EOF
  echo "Created config.json"
fi

if [ ! -f "$BASE_DIR/state.json" ]; then
  echo '{"last_risk_scan": null, "last_status_report": null, "last_action_check": null}' > "$BASE_DIR/state.json"
  echo "Created state.json"
fi

echo "✅ TPM Copilot workspace initialized"
echo ""
echo "Next: scripts/add-program.sh --name my-program --tracker jira --project PHX"
```

### scripts/meeting-prep.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PROGRAM=""
TYPE="standup"

while [[ $# -gt 0 ]]; do
  case $1 in
    --program) PROGRAM="$2"; shift 2 ;;
    --type) TYPE="$2"; shift 2 ;;
    *) shift ;;
  esac
done

[ -z "$PROGRAM" ] && { echo "Usage: meeting-prep.sh --program <name> --type <standup|sprint-review|exec-sync|program-review>"; exit 1; }

BASE_DIR="${TPM_DIR:-$HOME/.openclaw/workspace/tpm}"
PROG_DIR="$BASE_DIR/programs/$PROGRAM"

[ ! -d "$PROG_DIR" ] && { echo "❌ Program not found: $PROGRAM"; exit 1; }

export TPM_BASE_DIR="$BASE_DIR"
export TPM_PROG_DIR="$PROG_DIR"
export TPM_MEETING_TYPE="$TYPE"

python3 << 'PYEOF'
import json, os, sys, subprocess
from datetime import datetime, timedelta

try:
    import requests
except ImportError:
    print("pip3 install requests"); sys.exit(1)

base_dir = os.environ["TPM_BASE_DIR"]
prog_dir = os.environ["TPM_PROG_DIR"]
meeting_type = os.environ["TPM_MEETING_TYPE"]

global_config = {}
gc_path = os.path.join(base_dir, "config.json")
if os.path.exists(gc_path):
    with open(gc_path) as f: global_config = json.load(f)

prog_config = {}
pc_path = os.path.join(prog_dir, "config.json")
if os.path.exists(pc_path):
    with open(pc_path) as f: prog_config = json.load(f)

program_name = prog_config.get("name", "Unknown")
now = datetime.now()
agenda = ""

# Quick data pull (lighter than full status report)
jira_config = global_config.get("jira", {})
jira_url = jira_config.get("base_url", "") or os.environ.get("JIRA_BASE_URL", "")
jira_email = jira_config.get("email", "") or os.environ.get("JIRA_EMAIL", "")
jira_token = jira_config.get("api_token", "") or os.environ.get("JIRA_API_TOKEN", "")

recent = []
in_progress = []
blockers = []

if jira_url and jira_email and jira_token:
    auth = (jira_email, jira_token)
    for ws in prog_config.get("workstreams", []):
        project = ws.get("jira_project", "")
        if not project: continue
        try:
            # Recently completed
            resp = requests.get(
                f"{jira_url}/rest/api/3/search",
                auth=auth,
                params={"jql": f'project = {project} AND status changed to Done AFTER -1d', "maxResults": 10, "fields": "summary,assignee"},
                timeout=10
            )
            if resp.status_code == 200:
                for i in resp.json().get("issues", []):
                    recent.append({"key": i["key"], "summary": i["fields"]["summary"], "assignee": (i["fields"].get("assignee") or {}).get("displayName", "?")})
            
            # In progress
            resp2 = requests.get(
                f"{jira_url}/rest/api/3/search",
                auth=auth,
                params={"jql": f'project = {project} AND status = "In Progress" AND sprint in openSprints()', "maxResults": 20, "fields": "summary,assignee"},
                timeout=10
            )
            if resp2.status_code == 200:
                for i in resp2.json().get("issues", []):
                    in_progress.append({"key": i["key"], "summary": i["fields"]["summary"], "assignee": (i["fields"].get("assignee") or {}).get("displayName", "?")})
            
            # Blockers
            resp3 = requests.get(
                f"{jira_url}/rest/api/3/search",
                auth=auth,
                params={"jql": f'project = {project} AND (status = Blocked OR labels = blocked) AND status != Done', "maxResults": 10, "fields": "summary,assignee"},
                timeout=10
            )
            if resp3.status_code == 200:
                for i in resp3.json().get("issues", []):
                    blockers.append({"key": i["key"], "summary": i["fields"]["summary"], "assignee": (i["fields"].get("assignee") or {}).get("displayName", "?")})
        except:
            pass

# Check for overdue action items
actions_file = os.path.join(base_dir, "meetings", "actions.json")
overdue_actions = []
if os.path.exists(actions_file):
    with open(actions_file) as f:
        actions = json.load(f)
    for a in actions:
        if a.get("status") != "done" and a.get("due_date", "9999") < now.strftime("%Y-%m-%d"):
            overdue_actions.append(a)

# Risk register
register_path = os.path.join(prog_dir, "risks", "register.json")
open_risks = []
if os.path.exists(register_path):
    with open(register_path) as f:
        open_risks = [r for r in json.load(f) if r.get("status") == "open"]

if meeting_type == "standup":
    agenda += f"# Daily Standup — {program_name}\n"
    agenda += f"**{now.strftime('%A, %B %d, %Y')}**\n\n"
    
    agenda += "## ✅ Completed Yesterday\n\n"
    if recent:
        for r in recent:
            agenda += f"- {r['key']}: {r['summary']} ({r['assignee']})\n"
    else:
        agenda += "- *(Pull from team updates)*\n"
    
    agenda += "\n## 🔄 In Progress Today\n\n"
    if in_progress:
        for i in in_progress:
            agenda += f"- {i['key']}: {i['summary']} → {i['assignee']}\n"
    else:
        agenda += "- *(No items in progress)*\n"
    
    agenda += "\n## 🚫 Blockers\n\n"
    if blockers:
        for b in blockers:
            agenda += f"- {b['key']}: {b['summary']} → {b['assignee']}\n"
    else:
        agenda += "- None 🎉\n"
    
    if overdue_actions:
        agenda += f"\n## ⚠️ Overdue Action Items ({len(overdue_actions)})\n\n"
        for a in overdue_actions:
            agenda += f"- {a.get('description', '?')} → {a.get('owner', '?')} (due: {a.get('due_date', '?')})\n"

elif meeting_type == "sprint-review":
    agenda += f"# Sprint Review — {program_name}\n"
    agenda += f"**{now.strftime('%B %d, %Y')}**\n\n"
    
    agenda += "## Sprint Summary\n\n"
    agenda += "- Completed: *(auto-filled from Jira when connected)*\n"
    agenda += "- Carried over: *(tickets not done)*\n"
    agenda += "- Velocity: *(story points completed vs committed)*\n\n"
    
    agenda += "## Completed Work\n\n"
    if recent:
        for r in recent:
            agenda += f"- ✅ {r['key']}: {r['summary']}\n"
    
    agenda += "\n## Demos\n\n"
    agenda += "1. *(Add demo items)*\n\n"
    
    agenda += "## Carry-Over Items\n\n"
    if in_progress:
        for i in in_progress:
            agenda += f"- ⏳ {i['key']}: {i['summary']} → {i['assignee']}\n"
    
    agenda += "\n## Discussion\n\n"
    agenda += "- What went well?\n- What could improve?\n- Action items for next sprint?\n"

elif meeting_type == "exec-sync":
    agenda += f"# Executive Sync — {program_name}\n"
    agenda += f"**{now.strftime('%B %d, %Y')}**\n\n"
    
    agenda += "## Program Status (RAG)\n\n"
    agenda += "- *(Overall RAG — update from latest status report)*\n\n"
    
    agenda += "## Top Risks\n\n"
    if open_risks:
        for r in sorted(open_risks, key=lambda x: {"critical": 0, "high": 1, "medium": 2}.get(x.get("severity", "low"), 3))[:5]:
            sev = {"critical": "🔴", "high": "🟠", "medium": "🟡"}.get(r["severity"], "🔵")
            agenda += f"- {sev} {r['title']}\n"
    else:
        agenda += "- No active risks\n"
    
    agenda += "\n## Decisions Needed\n\n"
    agenda += "1. *(Add decisions requiring exec input)*\n\n"
    
    milestones = prog_config.get("milestones", [])
    upcoming = [m for m in milestones if m.get("date", "") >= now.strftime("%Y-%m-%d")]
    if upcoming:
        agenda += "## Upcoming Milestones\n\n"
        for m in upcoming[:3]:
            agenda += f"- **{m['name']}** — {m['date']} ({m.get('status', 'TBD')})\n"
    
    agenda += "\n## Resource / Dependency Asks\n\n"
    agenda += "- *(Any asks for exec help)*\n"

elif meeting_type == "program-review":
    agenda += f"# Program Review — {program_name}\n"
    agenda += f"**{now.strftime('%B %d, %Y')}**\n\n"
    
    agenda += "## Workstream Status\n\n"
    for ws in prog_config.get("workstreams", []):
        agenda += f"### {ws.get('name', '?')}\n"
        agenda += f"- Lead: {ws.get('team_lead', 'TBD')}\n"
        agenda += f"- Status: *(update)*\n"
        agenda += f"- Key accomplishments:\n- Upcoming work:\n- Risks:\n\n"
    
    agenda += "## Cross-Team Dependencies\n\n"
    agenda += "- *(Review dependency map)*\n\n"
    
    agenda += "## Risks & Mitigations\n\n"
    if open_risks:
        for r in open_risks:
            agenda += f"- {r['title']} — mitigation: {r.get('mitigation', 'TBD')}\n"
    
    agenda += "\n## Timeline Review\n\n"
    for m in prog_config.get("milestones", []):
        emoji = "✅" if m.get("status") == "complete" else "🟢" if m.get("status") == "on-track" else "🟡"
        agenda += f"- {emoji} {m['name']} — {m['date']}\n"
    
    agenda += "\n## Action Items\n\n"
    agenda += "- *(Capture during meeting)*\n"

agenda += f"\n---\n*Prepared by TPM Copilot — {now.strftime('%Y-%m-%d %H:%M')}*\n"

print(agenda)

# Save to meetings directory
meetings_dir = os.path.join(base_dir, "meetings")
os.makedirs(meetings_dir, exist_ok=True)
filename = f"{meeting_type}-{now.strftime('%Y%m%d')}.md"
with open(os.path.join(meetings_dir, filename), "w") as f:
    f.write(agenda)
print(f"\n📁 Saved: meetings/{filename}")
PYEOF
```

### scripts/process-notes.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

FILE=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --file) FILE="$2"; shift 2 ;;
    *) FILE="$1"; shift ;;
  esac
done

[ -z "$FILE" ] || [ ! -f "$FILE" ] && { echo "Usage: process-notes.sh --file <meeting-notes.md>"; exit 1; }

BASE_DIR="${TPM_DIR:-$HOME/.openclaw/workspace/tpm}"

export TPM_BASE_DIR="$BASE_DIR"
export TPM_NOTES_FILE="$FILE"

python3 << 'PYEOF'
import json, os, re
from datetime import datetime, timedelta

base_dir = os.environ["TPM_BASE_DIR"]
notes_file = os.environ["TPM_NOTES_FILE"]

with open(notes_file) as f:
    content = f.read()

# Extract action items using common patterns
patterns = [
    r'(?:^|\n)\s*(?:AI|ACTION|TODO|ACTION ITEM)[:\s]+(.+?)(?:\n|$)',
    r'(?:^|\n)\s*\[\s*\]\s+(.+?)(?:\n|$)',
    r'(?:^|\n)\s*-\s*\*\*ACTION\*\*[:\s]*(.+?)(?:\n|$)',
]

raw_actions = []
for pattern in patterns:
    matches = re.findall(pattern, content, re.IGNORECASE | re.MULTILINE)
    raw_actions.extend(matches)

# Deduplicate
seen = set()
actions = []
for a in raw_actions:
    a = a.strip()
    if a and a not in seen:
        seen.add(a)
        
        # Try to extract owner (look for @name, "→ name", "- name", "(owner: name)")
        owner = ""
        owner_match = re.search(r'[@→→]\s*(\w+)', a) or re.search(r'\((?:owner|assigned)[:\s]*([^)]+)\)', a, re.IGNORECASE)
        if owner_match:
            owner = owner_match.group(1).strip()
        
        # Try to extract due date
        due = ""
        due_match = re.search(r'(?:by|due|before)[:\s]*(\d{4}-\d{2}-\d{2}|\w+ \d{1,2})', a, re.IGNORECASE)
        if due_match:
            due = due_match.group(1)
        elif re.search(r'(?:today|eod)', a, re.IGNORECASE):
            due = datetime.now().strftime("%Y-%m-%d")
        elif re.search(r'(?:tomorrow)', a, re.IGNORECASE):
            due = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        elif re.search(r'(?:this week|eow)', a, re.IGNORECASE):
            days_until_friday = (4 - datetime.now().weekday()) % 7
            due = (datetime.now() + timedelta(days=days_until_friday)).strftime("%Y-%m-%d")
        
        actions.append({
            "description": a,
            "owner": owner,
            "due_date": due,
            "status": "open",
            "source_file": notes_file,
            "extracted_at": datetime.now().isoformat(),
        })

print(f"📝 Processed: {notes_file}")
print(f"   Found {len(actions)} action item(s):\n")

for i, a in enumerate(actions, 1):
    owner_str = f" → {a['owner']}" if a['owner'] else ""
    due_str = f" (due: {a['due_date']})" if a['due_date'] else ""
    print(f"   {i}. {a['description']}{owner_str}{due_str}")

# Save/append to actions tracker
actions_file = os.path.join(base_dir, "meetings", "actions.json")
existing = []
if os.path.exists(actions_file):
    with open(actions_file) as f:
        existing = json.load(f)

existing.extend(actions)
os.makedirs(os.path.dirname(actions_file), exist_ok=True)
with open(actions_file, "w") as f:
    json.dump(existing, f, indent=2)

print(f"\n   ✅ Added to action tracker ({len(existing)} total items)")
print(f"   Run action-tracker.sh to view all items")
PYEOF
```

### scripts/risk-radar.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PROGRAM=""
ALERT=false
HISTORY=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --program) PROGRAM="$2"; shift 2 ;;
    --alert) ALERT=true; shift ;;
    --history) HISTORY=true; shift ;;
    *) shift ;;
  esac
done

[ -z "$PROGRAM" ] && { echo "Usage: risk-radar.sh --program <name> [--alert] [--history]"; exit 1; }

BASE_DIR="${TPM_DIR:-$HOME/.openclaw/workspace/tpm}"
PROG_DIR="$BASE_DIR/programs/$PROGRAM"

[ ! -d "$PROG_DIR" ] && { echo "❌ Program not found: $PROGRAM"; exit 1; }

export TPM_BASE_DIR="$BASE_DIR"
export TPM_PROG_DIR="$PROG_DIR"
export TPM_ALERT="$ALERT"
export TPM_HISTORY="$HISTORY"

python3 << 'PYEOF'
import json, os, sys, subprocess, hashlib
from datetime import datetime, timedelta

try:
    import requests
except ImportError:
    print("pip3 install requests"); sys.exit(1)

base_dir = os.environ["TPM_BASE_DIR"]
prog_dir = os.environ["TPM_PROG_DIR"]
do_alert = os.environ["TPM_ALERT"] == "true"
show_history = os.environ["TPM_HISTORY"] == "true"

global_config = {}
gc_path = os.path.join(base_dir, "config.json")
if os.path.exists(gc_path):
    with open(gc_path) as f: global_config = json.load(f)

prog_config = {}
pc_path = os.path.join(prog_dir, "config.json")
if os.path.exists(pc_path):
    with open(pc_path) as f: prog_config = json.load(f)

risks_dir = os.path.join(prog_dir, "risks")
os.makedirs(risks_dir, exist_ok=True)

# Load existing risk register
register_path = os.path.join(risks_dir, "register.json")
existing_risks = []
if os.path.exists(register_path):
    with open(register_path) as f: existing_risks = json.load(f)
existing_ids = {r["id"] for r in existing_risks}

if show_history:
    print(f"📊 Risk History — {prog_config.get('name', 'Unknown')}")
    print("=" * 50)
    if not existing_risks:
        print("   No risks recorded yet.")
    for r in sorted(existing_risks, key=lambda x: {"critical": 0, "high": 1, "medium": 2, "low": 3}.get(x.get("severity", "low"), 4)):
        status_icon = "🔴" if r["status"] == "open" else "🟢"
        sev = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🔵"}.get(r.get("severity", "low"), "⚪")
        print(f"   {status_icon} {sev} {r['id']}: {r['title']}")
        print(f"      Category: {r.get('category', '?')} | Detected: {r.get('detected_at', '?')} | Source: {r.get('source', '?')}")
        if r.get("mitigation"):
            print(f"      Mitigation: {r['mitigation']}")
        print()
    sys.exit(0)

# ========== SCAN FOR NEW RISKS ==========

new_risks = []
now = datetime.utcnow()
settings = prog_config.get("settings", {})
stale_days = settings.get("stale_ticket_days", 5)
pr_threshold = settings.get("pr_review_threshold_hours", 48)
tracker = prog_config.get("tracker", global_config.get("tracker", "jira"))

def make_risk_id(source, key):
    return "RISK-" + hashlib.md5(f"{source}:{key}".encode()).hexdigest()[:8].upper()

# --- Jira Risks ---
jira_config = global_config.get("jira", {})
jira_url = jira_config.get("base_url", "") or os.environ.get("JIRA_BASE_URL", "")
jira_email = jira_config.get("email", "") or os.environ.get("JIRA_EMAIL", "")
jira_token = jira_config.get("api_token", "") or os.environ.get("JIRA_API_TOKEN", "")

if jira_url and jira_email and jira_token and tracker == "jira":
    auth = (jira_email, jira_token)
    
    for ws in prog_config.get("workstreams", []):
        project = ws.get("jira_project", "")
        if not project: continue
        
        try:
            # Blocked tickets
            resp = requests.get(
                f"{jira_url}/rest/api/3/search",
                auth=auth,
                params={"jql": f'project = {project} AND (status = Blocked OR labels = blocked) AND status != Done', "maxResults": 50, "fields": "summary,assignee,updated"},
                timeout=10
            )
            if resp.status_code == 200:
                for issue in resp.json().get("issues", []):
                    rid = make_risk_id("jira_blocked", issue["key"])
                    if rid not in existing_ids:
                        new_risks.append({
                            "id": rid, "severity": "high", "category": "blocker",
                            "title": f"{issue['key']}: {issue['fields'].get('summary', '')}",
                            "detected_at": now.strftime("%Y-%m-%d"), "source": "jira_blocked",
                            "ticket": issue["key"], "status": "open", "mitigation": "", "owner": ""
                        })
            
            # Stale tickets
            cutoff = (now - timedelta(days=stale_days)).strftime("%Y-%m-%d")
            resp2 = requests.get(
                f"{jira_url}/rest/api/3/search",
                auth=auth,
                params={"jql": f'project = {project} AND updated < "{cutoff}" AND status NOT IN (Done, Closed) AND sprint in openSprints()', "maxResults": 50, "fields": "summary,updated"},
                timeout=10
            )
            if resp2.status_code == 200:
                stale_count = len(resp2.json().get("issues", []))
                if stale_count >= 3:
                    rid = make_risk_id("stale_tickets", f"{project}_{now.strftime('%Y%W')}")
                    if rid not in existing_ids:
                        new_risks.append({
                            "id": rid, "severity": "medium", "category": "delivery",
                            "title": f"{stale_count} stale tickets in {project} (no update in {stale_days}+ days)",
                            "detected_at": now.strftime("%Y-%m-%d"), "source": "stale_scan",
                            "status": "open", "mitigation": "", "owner": ""
                        })
            
            # Sprint scope creep (tickets added after sprint start)
            resp3 = requests.get(
                f"{jira_url}/rest/api/3/search",
                auth=auth,
                params={"jql": f'project = {project} AND sprint in openSprints() AND created > -3d', "maxResults": 20, "fields": "summary"},
                timeout=10
            )
            if resp3.status_code == 200:
                added_count = len(resp3.json().get("issues", []))
                if added_count >= 5:
                    rid = make_risk_id("scope_creep", f"{project}_{now.strftime('%Y%W')}")
                    if rid not in existing_ids:
                        new_risks.append({
                            "id": rid, "severity": "medium", "category": "scope",
                            "title": f"Scope creep: {added_count} tickets added to active sprint in {project}",
                            "detected_at": now.strftime("%Y-%m-%d"), "source": "scope_creep",
                            "status": "open", "mitigation": "", "owner": ""
                        })
        except Exception as e:
            pass

# --- GitHub Risks ---
for ws in prog_config.get("workstreams", []):
    for repo in ws.get("github_repos", []):
        if not repo: continue
        try:
            # Stale PRs
            result = subprocess.run(
                ["gh", "pr", "list", "--repo", repo, "--state", "open", "--json", "number,title,createdAt,reviewDecision"],
                capture_output=True, text=True, timeout=10
            )
            if result.returncode == 0:
                prs = json.loads(result.stdout)
                stale_prs = []
                for pr in prs:
                    created = datetime.fromisoformat(pr["createdAt"].replace("Z", "+00:00")).replace(tzinfo=None)
                    age = (now - created).total_seconds() / 3600
                    if age > pr_threshold and pr.get("reviewDecision") != "APPROVED":
                        stale_prs.append(pr)
                
                if stale_prs:
                    rid = make_risk_id("pr_bottleneck", f"{repo}_{now.strftime('%Y%W')}")
                    if rid not in existing_ids:
                        new_risks.append({
                            "id": rid, "severity": "medium", "category": "review_bottleneck",
                            "title": f"{len(stale_prs)} PRs waiting review >{pr_threshold}h in {repo}",
                            "detected_at": now.strftime("%Y-%m-%d"), "source": "github_pr_scan",
                            "status": "open", "mitigation": "", "owner": ""
                        })
            
            # CI failures
            result2 = subprocess.run(
                ["gh", "run", "list", "--repo", repo, "--branch", "main", "--limit", "3", "--json", "conclusion"],
                capture_output=True, text=True, timeout=10
            )
            if result2.returncode == 0:
                runs = json.loads(result2.stdout)
                failures = [r for r in runs if r.get("conclusion") == "failure"]
                if len(failures) >= 2:
                    rid = make_risk_id("ci_failure", f"{repo}_{now.strftime('%Y%W')}")
                    if rid not in existing_ids:
                        new_risks.append({
                            "id": rid, "severity": "high", "category": "ci",
                            "title": f"CI repeatedly failing on main branch in {repo}",
                            "detected_at": now.strftime("%Y-%m-%d"), "source": "github_ci_scan",
                            "status": "open", "mitigation": "", "owner": ""
                        })
        except:
            pass

# ========== OUTPUT ==========

program_name = prog_config.get("name", "Unknown")
print(f"🛡️  Risk Radar — {program_name}")
print("=" * 50)

all_open = [r for r in existing_risks if r["status"] == "open"] + new_risks

if not all_open and not new_risks:
    print("   ✅ No active risks detected. All clear!")
else:
    if new_risks:
        print(f"\n   🆕 {len(new_risks)} new risk(s) detected:\n")
        for r in new_risks:
            sev = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🔵"}.get(r["severity"], "⚪")
            print(f"   {sev} {r['id']}: {r['title']}")
    
    existing_open = [r for r in existing_risks if r["status"] == "open"]
    if existing_open:
        print(f"\n   📋 {len(existing_open)} existing open risk(s):\n")
        for r in existing_open:
            sev = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🔵"}.get(r["severity"], "⚪")
            print(f"   {sev} {r['id']}: {r['title']}")

    print(f"\n   Summary: {len(new_risks)} new | {len(existing_open)} existing | {len([r for r in existing_risks if r['status'] == 'resolved'])} resolved")

# Save updated register
updated_register = existing_risks + new_risks
with open(register_path, "w") as f:
    json.dump(updated_register, f, indent=2)

# Alert if requested
if do_alert and new_risks:
    webhook = global_config.get("slack", {}).get("webhook_url", "") or os.environ.get("SLACK_WEBHOOK_URL", "")
    if webhook:
        alert_text = f"🛡️ *Risk Radar Alert — {program_name}*\n\n{len(new_risks)} new risk(s) detected:\n\n"
        for r in new_risks:
            alert_text += f"• [{r['severity'].upper()}] {r['title']}\n"
        try:
            requests.post(webhook, json={"text": alert_text}, timeout=10)
            print(f"\n   📤 Alert sent to Slack")
        except:
            pass

# Update state
state_path = os.path.join(base_dir, "state.json")
state = {}
if os.path.exists(state_path):
    with open(state_path) as f: state = json.load(f)
state["last_risk_scan"] = now.isoformat()
with open(state_path, "w") as f:
    json.dump(state, f, indent=2)
PYEOF
```

### scripts/status-report.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

PROGRAM=""
AUDIENCE="full"
DELIVER="stdout"

while [[ $# -gt 0 ]]; do
  case $1 in
    --program) PROGRAM="$2"; shift 2 ;;
    --audience) AUDIENCE="$2"; shift 2 ;;
    --deliver) DELIVER="$2"; shift 2 ;;
    *) shift ;;
  esac
done

[ -z "$PROGRAM" ] && { echo "Usage: status-report.sh --program <name> [--audience exec|eng|full] [--deliver stdout|slack|email|file]"; exit 1; }

BASE_DIR="${TPM_DIR:-$HOME/.openclaw/workspace/tpm}"
PROG_DIR="$BASE_DIR/programs/$PROGRAM"

[ ! -d "$PROG_DIR" ] && { echo "❌ Program not found: $PROGRAM. Run add-program.sh first."; exit 1; }

export TPM_BASE_DIR="$BASE_DIR"
export TPM_PROG_DIR="$PROG_DIR"
export TPM_AUDIENCE="$AUDIENCE"
export TPM_DELIVER="$DELIVER"

python3 << 'PYEOF'
import json, os, sys, subprocess, re
from datetime import datetime, timedelta
from urllib.parse import urljoin

base_dir = os.environ["TPM_BASE_DIR"]
prog_dir = os.environ["TPM_PROG_DIR"]
audience = os.environ["TPM_AUDIENCE"]
deliver = os.environ["TPM_DELIVER"]

try:
    import requests
except ImportError:
    print("pip3 install requests")
    sys.exit(1)

# Load configs
global_config = {}
gc_path = os.path.join(base_dir, "config.json")
if os.path.exists(gc_path):
    with open(gc_path) as f:
        global_config = json.load(f)

prog_config = {}
pc_path = os.path.join(prog_dir, "config.json")
if os.path.exists(pc_path):
    with open(pc_path) as f:
        prog_config = json.load(f)

program_name = prog_config.get("name", "Unknown Program")
tracker = prog_config.get("tracker", global_config.get("tracker", "jira"))
workstreams = prog_config.get("workstreams", [])
milestones = prog_config.get("milestones", [])

# ========== DATA COLLECTION ==========

data = {
    "jira": {},
    "github": {},
    "milestones": milestones,
    "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
}

# --- JIRA DATA ---
jira_config = global_config.get("jira", {})
jira_url = jira_config.get("base_url", "") or os.environ.get("JIRA_BASE_URL", "")
jira_email = jira_config.get("email", "") or os.environ.get("JIRA_EMAIL", "")
jira_token = jira_config.get("api_token", "") or os.environ.get("JIRA_API_TOKEN", "")

if jira_url and jira_email and jira_token and tracker == "jira":
    auth = (jira_email, jira_token)
    headers = {"Accept": "application/json"}
    
    for ws in workstreams:
        project = ws.get("jira_project", "")
        if not project:
            continue
        
        ws_name = ws.get("name", project)
        ws_data = {"name": ws_name, "tickets": {}, "blockers": [], "recent_completions": [], "stale": []}
        
        try:
            # Get ticket counts by status
            jql = f'project = {project} AND sprint in openSprints()'
            resp = requests.get(
                f"{jira_url}/rest/api/3/search",
                auth=auth, headers=headers,
                params={"jql": jql, "maxResults": 100, "fields": "status,summary,assignee,updated,priority,labels"},
                timeout=15
            )
            
            if resp.status_code == 200:
                issues = resp.json().get("issues", [])
                status_counts = {}
                stale_days = prog_config.get("settings", {}).get("stale_ticket_days", 5)
                cutoff = datetime.utcnow() - timedelta(days=stale_days)
                
                for issue in issues:
                    fields = issue.get("fields", {})
                    status = fields.get("status", {}).get("name", "Unknown")
                    status_counts[status] = status_counts.get(status, 0) + 1
                    
                    # Check for blockers
                    labels = [l for l in fields.get("labels", [])]
                    if status.lower() in ("blocked", "impediment") or "blocked" in [l.lower() for l in labels]:
                        ws_data["blockers"].append({
                            "key": issue["key"],
                            "summary": fields.get("summary", ""),
                            "assignee": (fields.get("assignee") or {}).get("displayName", "Unassigned"),
                        })
                    
                    # Check for stale tickets
                    updated = fields.get("updated", "")
                    if updated:
                        updated_dt = datetime.fromisoformat(updated.replace("Z", "+00:00")).replace(tzinfo=None)
                        if updated_dt < cutoff and status.lower() not in ("done", "closed", "resolved"):
                            ws_data["stale"].append({
                                "key": issue["key"],
                                "summary": fields.get("summary", ""),
                                "days_stale": (datetime.utcnow() - updated_dt).days,
                            })
                
                ws_data["tickets"] = status_counts
                ws_data["total"] = len(issues)
                ws_data["done"] = sum(v for k, v in status_counts.items() if k.lower() in ("done", "closed", "resolved"))
                
            # Recent completions (last 7 days)
            jql_done = f'project = {project} AND status changed to Done AFTER -7d ORDER BY updated DESC'
            resp2 = requests.get(
                f"{jira_url}/rest/api/3/search",
                auth=auth, headers=headers,
                params={"jql": jql_done, "maxResults": 10, "fields": "summary,assignee"},
                timeout=10
            )
            if resp2.status_code == 200:
                for issue in resp2.json().get("issues", []):
                    ws_data["recent_completions"].append({
                        "key": issue["key"],
                        "summary": issue["fields"].get("summary", ""),
                    })
                    
        except Exception as e:
            ws_data["error"] = str(e)
        
        data["jira"][ws_name] = ws_data

# --- LINEAR DATA ---
linear_key = global_config.get("linear", {}).get("api_key", "") or os.environ.get("LINEAR_API_KEY", "")

if linear_key and tracker == "linear":
    for ws in workstreams:
        team_id = ws.get("linear_team_id", "")
        if not team_id:
            continue
        
        ws_name = ws.get("name", team_id)
        ws_data = {"name": ws_name, "tickets": {}, "blockers": [], "recent_completions": [], "stale": []}
        
        try:
            query = """
            query($teamId: String!) {
              team(id: $teamId) {
                activeCycle {
                  issues { nodes { title identifier state { name } assignee { name } updatedAt labels { nodes { name } } } }
                  progress
                  endsAt
                }
              }
            }
            """
            resp = requests.post(
                "https://api.linear.app/graphql",
                headers={"Authorization": linear_key, "Content-Type": "application/json"},
                json={"query": query, "variables": {"teamId": team_id}},
                timeout=15
            )
            if resp.status_code == 200:
                cycle = resp.json().get("data", {}).get("team", {}).get("activeCycle", {})
                if cycle:
                    issues = cycle.get("issues", {}).get("nodes", [])
                    status_counts = {}
                    for issue in issues:
                        state = issue.get("state", {}).get("name", "Unknown")
                        status_counts[state] = status_counts.get(state, 0) + 1
                        
                        labels = [n.get("name", "").lower() for n in issue.get("labels", {}).get("nodes", [])]
                        if "blocked" in labels or state.lower() == "blocked":
                            ws_data["blockers"].append({
                                "key": issue.get("identifier", ""),
                                "summary": issue.get("title", ""),
                                "assignee": (issue.get("assignee") or {}).get("name", "Unassigned"),
                            })
                    
                    ws_data["tickets"] = status_counts
                    ws_data["total"] = len(issues)
                    ws_data["progress"] = cycle.get("progress", 0)
                    ws_data["ends_at"] = cycle.get("endsAt", "")
        except Exception as e:
            ws_data["error"] = str(e)
        
        data["jira"][ws_name] = ws_data  # Same structure regardless of tracker

# --- GITHUB DATA ---
for ws in workstreams:
    repos = ws.get("github_repos", [])
    for repo in repos:
        if not repo:
            continue
        
        gh_data = {"repo": repo, "prs_open": [], "prs_merged_7d": 0, "ci_status": "unknown"}
        
        try:
            # Open PRs
            result = subprocess.run(
                ["gh", "pr", "list", "--repo", repo, "--state", "open", "--json", "number,title,author,createdAt,reviewDecision,url", "--limit", "20"],
                capture_output=True, text=True, timeout=10
            )
            if result.returncode == 0:
                prs = json.loads(result.stdout)
                threshold = timedelta(hours=prog_config.get("settings", {}).get("pr_review_threshold_hours", 48))
                now = datetime.utcnow()
                
                for pr in prs:
                    created = datetime.fromisoformat(pr["createdAt"].replace("Z", "+00:00")).replace(tzinfo=None)
                    age_hours = (now - created).total_seconds() / 3600
                    gh_data["prs_open"].append({
                        "number": pr["number"],
                        "title": pr["title"],
                        "author": pr.get("author", {}).get("login", "unknown"),
                        "age_hours": round(age_hours),
                        "needs_review": pr.get("reviewDecision") != "APPROVED" and age_hours > threshold.total_seconds() / 3600,
                        "url": pr.get("url", ""),
                    })
            
            # Merged PRs last 7 days
            result2 = subprocess.run(
                ["gh", "pr", "list", "--repo", repo, "--state", "merged", "--json", "number", "--limit", "50",
                 "--search", f"merged:>{(datetime.utcnow() - timedelta(days=7)).strftime('%Y-%m-%d')}"],
                capture_output=True, text=True, timeout=10
            )
            if result2.returncode == 0:
                gh_data["prs_merged_7d"] = len(json.loads(result2.stdout))
            
            # CI status on main
            result3 = subprocess.run(
                ["gh", "run", "list", "--repo", repo, "--branch", "main", "--limit", "1", "--json", "conclusion"],
                capture_output=True, text=True, timeout=10
            )
            if result3.returncode == 0:
                runs = json.loads(result3.stdout)
                if runs:
                    gh_data["ci_status"] = runs[0].get("conclusion", "unknown")
                    
        except Exception as e:
            gh_data["error"] = str(e)
        
        data["github"][repo] = gh_data

# ========== REPORT GENERATION ==========

now = datetime.now()
report = ""

def rag_status(ws_data):
    """Determine RAG status for a workstream."""
    blockers = len(ws_data.get("blockers", []))
    stale = len(ws_data.get("stale", []))
    total = ws_data.get("total", 0)
    done = ws_data.get("done", 0)
    
    if blockers >= 3 or (total > 0 and done / total < 0.3):
        return "🔴 RED"
    elif blockers >= 1 or stale >= 3 or (total > 0 and done / total < 0.6):
        return "🟡 AMBER"
    else:
        return "🟢 GREEN"

if audience == "exec":
    report += f"# {program_name} — Executive Summary\n"
    report += f"**{now.strftime('%B %d, %Y')}**\n\n"
    
    # Overall RAG
    all_ws = list(data["jira"].values())
    total_blockers = sum(len(ws.get("blockers", [])) for ws in all_ws)
    
    report += "## Program Status\n\n"
    for ws_data in all_ws:
        rag = rag_status(ws_data)
        total = ws_data.get("total", 0)
        done = ws_data.get("done", 0)
        pct = f"{done}/{total}" if total else "N/A"
        report += f"- {rag} **{ws_data['name']}** — {pct} sprint items complete\n"
    
    report += "\n## Key Highlights\n\n"
    total_completed = sum(len(ws.get("recent_completions", [])) for ws in all_ws)
    report += f"- {total_completed} items completed in the last 7 days\n"
    
    for repo, gh in data["github"].items():
        report += f"- {gh.get('prs_merged_7d', 0)} PRs merged ({repo})\n"
    
    if total_blockers > 0:
        report += f"\n## ⚠️ Risks & Blockers ({total_blockers})\n\n"
        for ws_data in all_ws:
            for b in ws_data.get("blockers", []):
                report += f"- **{b['key']}**: {b['summary']} (owner: {b['assignee']})\n"
    
    # Milestones
    upcoming = [m for m in milestones if m.get("date", "") >= now.strftime("%Y-%m-%d")]
    if upcoming:
        report += "\n## Upcoming Milestones\n\n"
        for m in upcoming[:5]:
            report += f"- **{m['name']}** — {m['date']} ({m.get('status', 'TBD')})\n"
    
    report += "\n## Decisions Needed\n\n"
    report += "- *(Add decisions requiring exec input)*\n"

elif audience == "eng":
    report += f"# {program_name} — Engineering Update\n"
    report += f"**{now.strftime('%B %d, %Y')}**\n\n"
    
    for ws_data in all_ws if 'all_ws' in dir() else data["jira"].values():
        report += f"## {ws_data['name']}\n\n"
        report += f"**Sprint Progress:** "
        tickets = ws_data.get("tickets", {})
        if tickets:
            report += " | ".join(f"{status}: {count}" for status, count in sorted(tickets.items()))
        report += "\n\n"
        
        # Recent completions
        completions = ws_data.get("recent_completions", [])
        if completions:
            report += "**Completed (7d):**\n"
            for c in completions[:8]:
                report += f"- ✅ {c['key']}: {c['summary']}\n"
            report += "\n"
        
        # Blockers
        blockers = ws_data.get("blockers", [])
        if blockers:
            report += "**🚫 Blockers:**\n"
            for b in blockers:
                report += f"- {b['key']}: {b['summary']} → {b['assignee']}\n"
            report += "\n"
        
        # Stale tickets
        stale = ws_data.get("stale", [])
        if stale:
            report += f"**⚠️ Stale ({len(stale)} tickets, no update in {prog_config.get('settings', {}).get('stale_ticket_days', 5)}+ days):**\n"
            for s in stale[:5]:
                report += f"- {s['key']}: {s['summary']} ({s['days_stale']}d stale)\n"
            report += "\n"
    
    # GitHub
    for repo, gh in data["github"].items():
        report += f"## GitHub: {repo}\n\n"
        report += f"- PRs merged (7d): {gh.get('prs_merged_7d', 0)}\n"
        report += f"- PRs open: {len(gh.get('prs_open', []))}\n"
        report += f"- CI (main): {gh.get('ci_status', 'unknown')}\n"
        
        needs_review = [pr for pr in gh.get("prs_open", []) if pr.get("needs_review")]
        if needs_review:
            report += f"\n**🔍 Needs Review ({len(needs_review)}):**\n"
            for pr in needs_review:
                report += f"- #{pr['number']}: {pr['title']} ({pr['age_hours']}h old) — {pr['author']}\n"
        report += "\n"

else:  # full
    report += f"# {program_name} — Program Status Report\n"
    report += f"**{now.strftime('%B %d, %Y')}**\n\n"
    
    report += "## Overall Status\n\n"
    for ws_data in data["jira"].values():
        rag = rag_status(ws_data)
        report += f"- {rag} **{ws_data['name']}**\n"
    report += "\n"
    
    # Full details per workstream
    for ws_data in data["jira"].values():
        report += f"## {ws_data['name']}\n\n"
        tickets = ws_data.get("tickets", {})
        if tickets:
            report += "| Status | Count |\n|--------|-------|\n"
            for status, count in sorted(tickets.items()):
                report += f"| {status} | {count} |\n"
            report += "\n"
        
        completions = ws_data.get("recent_completions", [])
        if completions:
            report += "**Completed (7d):**\n"
            for c in completions:
                report += f"- ✅ {c['key']}: {c['summary']}\n"
            report += "\n"
        
        blockers = ws_data.get("blockers", [])
        if blockers:
            report += "**Blockers:**\n"
            for b in blockers:
                report += f"- 🚫 {b['key']}: {b['summary']} → {b['assignee']}\n"
            report += "\n"
        
        stale = ws_data.get("stale", [])
        if stale:
            report += f"**Stale Tickets:**\n"
            for s in stale:
                report += f"- ⚠️ {s['key']}: {s['summary']} ({s['days_stale']}d)\n"
            report += "\n"
    
    # GitHub
    for repo, gh in data["github"].items():
        report += f"## GitHub: {repo}\n\n"
        report += f"- Merged (7d): {gh.get('prs_merged_7d', 0)} | Open: {len(gh.get('prs_open', []))} | CI: {gh.get('ci_status', 'unknown')}\n\n"
        
        for pr in gh.get("prs_open", []):
            flag = "🔍" if pr.get("needs_review") else "  "
            report += f"  {flag} #{pr['number']}: {pr['title']} ({pr['age_hours']}h) — @{pr['author']}\n"
        report += "\n"
    
    # Milestones
    if milestones:
        report += "## Milestones\n\n"
        for m in milestones:
            emoji = "✅" if m.get("status") == "complete" else "🟢" if m.get("status") == "on-track" else "🟡" if m.get("status") == "at-risk" else "🔴"
            report += f"- {emoji} **{m['name']}** — {m['date']} ({m.get('status', 'TBD')})\n"
        report += "\n"
    
    # Risks summary
    all_blockers = []
    for ws_data in data["jira"].values():
        all_blockers.extend(ws_data.get("blockers", []))
    if all_blockers:
        report += "## Risk Register\n\n"
        for b in all_blockers:
            report += f"- **{b['key']}**: {b['summary']} (owner: {b['assignee']})\n"
        report += "\n"

report += f"\n---\n*Generated by TPM Copilot — {now.strftime('%Y-%m-%d %H:%M')}*\n"

# ========== DELIVERY ==========

if deliver == "stdout":
    print(report)

elif deliver == "file":
    timestamp = now.strftime("%Y%m%d-%H%M")
    report_path = os.path.join(prog_dir, "reports", f"{audience}-{timestamp}.md")
    with open(report_path, "w") as f:
        f.write(report)
    print(f"✅ Report saved: {report_path}")

elif deliver == "slack":
    webhook = global_config.get("slack", {}).get("webhook_url", "") or os.environ.get("SLACK_WEBHOOK_URL", "")
    if webhook:
        try:
            # Truncate for Slack
            text = report if len(report) < 3500 else report[:3500] + "\n\n... [truncated]"
            resp = requests.post(webhook, json={"text": text}, timeout=10)
            print(f"✅ Delivered to Slack ({resp.status_code})")
        except Exception as e:
            print(f"❌ Slack delivery failed: {e}")
            print(report)
    else:
        print("⚠️ No SLACK_WEBHOOK_URL configured. Printing to stdout.")
        print(report)

elif deliver == "email":
    email_config = global_config.get("email", {})
    resend_key = email_config.get("api_key", "") or os.environ.get("RESEND_API_KEY", "")
    stakeholders = prog_config.get("stakeholders", {}).get(audience, [])
    
    if resend_key and stakeholders:
        for recipient in stakeholders:
            if "@" in recipient:
                try:
                    resp = requests.post(
                        "https://api.resend.com/emails",
                        headers={"Authorization": f"Bearer {resend_key}", "Content-Type": "application/json"},
                        json={
                            "from": f"TPM Copilot <{email_config.get('from', 'delivered@resend.dev')}>",
                            "to": [recipient],
                            "subject": f"{program_name} — {audience.title()} Status Update ({now.strftime('%b %d')})",
                            "text": report,
                        },
                        timeout=10
                    )
                    print(f"✅ Emailed to {recipient}")
                except Exception as e:
                    print(f"❌ Email failed for {recipient}: {e}")
    else:
        print("⚠️ Email not configured or no stakeholders set. Printing to stdout.")
        print(report)

# Save state
state_path = os.path.join(base_dir, "state.json")
state = {}
if os.path.exists(state_path):
    with open(state_path) as f:
        state = json.load(f)
state["last_status_report"] = now.isoformat()
with open(state_path, "w") as f:
    json.dump(state, f, indent=2)
PYEOF
```

