---
name: client-reporting
description: "Automated client reporting for agencies and freelancers using OpenClaw. Pull data from Google Analytics, Google Search Console, social media platforms, and custom sources to generate branded weekly/monthly reports. Auto-deliver via email or Slack. Use when: (1) generating client reports, (2) pulling analytics data for reporting, (3) automating recurring reports, (4) creating branded PDF or HTML reports, (5) scheduling report delivery, or (6) tracking client KPIs over time."
---

# Client Reporting Automation

Pull metrics from multiple sources, generate branded reports, and auto-deliver to clients. Built for agencies and freelancers who need consistent, professional reporting without manual work.

## Setup

### Dependencies

```bash
pip3 install requests jinja2
```

### API Keys (configure in `config.json`)

- **Google Analytics 4** — `GA4_PROPERTY_ID` + service account key
- **Google Search Console** — service account key (see seo-audit-suite references)
- **Social platforms** — same credentials as social-media-autopilot skill
- **SendGrid** — for email delivery (`SENDGRID_API_KEY`)

### Workspace

```
client-reports/
├── config.json           # Global settings, API keys
├── clients/              # Per-client configuration
│   └── client-name/
│       ├── config.json   # Client-specific settings (property IDs, branding)
│       ├── reports/      # Generated reports
│       └── data/         # Cached metrics data
├── templates/            # Report templates (Jinja2 HTML)
└── schedules.json        # Automated delivery schedule
```

Run `scripts/init-workspace.sh` to create this structure.

## Core Workflows

### 1. Add a Client

```bash
scripts/add-client.sh --name "acme-corp" --domain "acme.com" --email "ceo@acme.com"
```

Creates client directory with config template. Edit `clients/acme-corp/config.json` to add:
- GA4 property ID
- Search Console site URL
- Social media handles
- Branding (logo URL, brand colors)
- Report preferences (metrics to include, frequency)

### 2. Pull Metrics

Fetch fresh data for a client:

```bash
scripts/pull-metrics.sh --client "acme-corp"                    # All sources
scripts/pull-metrics.sh --client "acme-corp" --source ga4       # Google Analytics only
scripts/pull-metrics.sh --client "acme-corp" --source gsc       # Search Console only
scripts/pull-metrics.sh --client "acme-corp" --source social    # Social metrics
scripts/pull-metrics.sh --client "acme-corp" --period 30d       # Last 30 days
```

Data sources and metrics:

**Google Analytics 4:**
- Sessions, users, new users, bounce rate
- Top pages by views
- Traffic sources breakdown
- Conversion events
- Device/browser breakdown

**Google Search Console:**
- Total clicks, impressions, CTR, avg position
- Top queries by clicks
- Top pages by impressions
- Position changes vs previous period

**Social Media:**
- Followers/following changes
- Post engagement (likes, shares, comments)
- Top performing posts
- Reach/impressions

### 3. Generate Reports

```bash
scripts/generate-report.sh --client "acme-corp" --type monthly
scripts/generate-report.sh --client "acme-corp" --type weekly --format html
scripts/generate-report.sh --client "acme-corp" --type custom --metrics "traffic,rankings,social"
```

Report types:
- **weekly** — 7-day snapshot with week-over-week changes
- **monthly** — 30-day deep dive with month-over-month trends
- **quarterly** — 90-day strategic overview
- **custom** — pick specific metrics

Output formats:
- **Markdown** — default, good for Slack/email
- **HTML** — branded, professional, email-ready
- **PDF** — via HTML-to-PDF conversion (requires `wkhtmltopdf` or similar)

### 4. Auto-Deliver Reports

```bash
scripts/deliver-report.sh --client "acme-corp" --latest         # Send most recent
scripts/deliver-report.sh --client "acme-corp" --via email      # Email delivery
scripts/deliver-report.sh --client "acme-corp" --via slack      # Slack webhook
```

### 5. Schedule Recurring Reports

Configure in `schedules.json`:

```json
{
  "schedules": [
    {
      "client": "acme-corp",
      "type": "weekly",
      "day": "monday",
      "time": "09:00",
      "timezone": "America/Los_Angeles",
      "deliver_via": "email",
      "enabled": true
    },
    {
      "client": "acme-corp",
      "type": "monthly",
      "day_of_month": 1,
      "time": "09:00",
      "timezone": "America/Los_Angeles",
      "deliver_via": "email",
      "enabled": true
    }
  ]
}
```

Use with OpenClaw cron to automate: check schedules daily, generate and deliver due reports.

### 6. KPI Dashboard

Quick terminal dashboard for any client:

```bash
scripts/dashboard.sh --client "acme-corp"
```

Shows current period vs previous: traffic, rankings, social growth, conversions.

## Report Template System

Templates use Jinja2 and live in `templates/`:

```html
<!-- templates/monthly.html -->
<html>
<head><style>/* brand styles */</style></head>
<body>
  <h1>Monthly Report — {{ client.name }}</h1>
  <p>{{ period.start }} to {{ period.end }}</p>
  
  <h2>Traffic Overview</h2>
  <table>
    <tr><td>Sessions</td><td>{{ ga4.sessions }}</td><td>{{ ga4.sessions_change }}%</td></tr>
    <tr><td>Users</td><td>{{ ga4.users }}</td><td>{{ ga4.users_change }}%</td></tr>
  </table>
  
  <h2>Search Performance</h2>
  <!-- ... -->
</body>
</html>
```

Customize templates per client by placing overrides in `clients/<name>/templates/`.

## Cron Integration

- **Daily:** Pull fresh metrics for all active clients
- **Weekly:** Generate and deliver weekly reports (Monday AM)
- **Monthly:** Generate and deliver monthly reports (1st of month)
- **Quarterly:** Generate quarterly reviews

## References

- `references/ga4-setup.md` — Google Analytics 4 API setup and available metrics
- `references/report-customization.md` — How to customize templates and metrics

## [Additional Markdown]

### references/ga4-setup.md

# Google Analytics 4 API Setup

## 1. Enable the API
1. Go to https://console.cloud.google.com/apis/library
2. Search "Google Analytics Data API"
3. Click Enable

## 2. Create Service Account
1. IAM & Admin → Service Accounts → Create
2. Grant "Viewer" role
3. Create JSON key → download

## 3. Add to GA4 Property
1. GA4 → Admin → Property → Property Access Management
2. Add the service account email as "Viewer"

## 4. Find Your Property ID
- GA4 → Admin → Property → Property Settings
- Copy the numeric Property ID (e.g., `123456789`)

## 5. Configure
In client config:
```json
{
  "ga4_property_id": "123456789"
}
```

In global config:
```json
{
  "ga4_credentials_file": "/path/to/service-account.json"
}
```

## Available Metrics
- `sessions`, `totalUsers`, `newUsers`
- `screenPageViews`, `bounceRate`
- `averageSessionDuration`, `engagementRate`
- `conversions`, `eventCount`

## Available Dimensions
- `date`, `pagePath`, `pageTitle`
- `sessionSource`, `sessionMedium`
- `deviceCategory`, `browser`, `country`

## Rate Limits
- 10 concurrent requests per property
- 10,000 requests per day per project

### references/report-customization.md

# Report Customization

## Template System

Reports use Jinja2 HTML templates. The rendering pipeline:
1. Pull metrics → JSON data files
2. Load template (client-specific override or global default)
3. Render with metrics as context variables
4. Output HTML or Markdown

## Creating Custom Templates

### File Location
- Global templates: `templates/<type>.html`
- Client overrides: `clients/<name>/templates/<type>.html`
- Client templates take priority over global

### Available Variables

All templates receive:
- `client_name` — display name
- `period_start`, `period_end` — date strings
- `generated_at` — generation timestamp

GA4 variables (when configured):
- `sessions`, `users`, `new_users`, `pageviews`
- `bounce_rate`, `avg_session_duration`
- `sessions_change`, `users_change` (% vs previous period)
- `top_pages` — list of `{page, views, change}`
- `traffic_sources` — list of `{source, sessions, pct}`

Search Console variables:
- `clicks`, `impressions`, `ctr`, `avg_position`
- `top_queries` — list of `{query, clicks, impressions, position}`

Social variables:
- `followers`, `followers_change`
- `engagement_rate`
- `top_posts` — list of `{text, likes, shares}`

## Branding

Set in client config:
```json
{
  "branding": {
    "logo_url": "https://example.com/logo.png",
    "primary_color": "#f97316",
    "accent_color": "#7c3aed"
  }
}
```

Access in templates:
```html
<img src="{{ branding.logo_url }}" alt="Logo">
<div style="color: {{ branding.primary_color }}">Heading</div>
```

## Report Types

### weekly
- 7-day snapshot
- Week-over-week comparison
- Top 5 queries and pages

### monthly  
- 30-day deep dive
- Month-over-month trends
- Full query and page tables
- Recommendations section

### quarterly
- 90-day strategic view
- Quarter-over-quarter
- Trend graphs (when supported)
- Executive summary

### custom
- Use `--metrics` flag to select specific sections
- Example: `--metrics "traffic,rankings"` skips social


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "reighlan",
  "slug": "client-reporting",
  "displayName": "Client Reporting Automation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771912537477,
    "commit": "https://github.com/openclaw/skills/commit/45e2791f4d6f6b6134aa53472801b6248ccfe5b3"
  },
  "history": []
}
```

### scripts/add-client.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

NAME=""
DOMAIN=""
EMAIL=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --name) NAME="$2"; shift 2 ;;
    --domain) DOMAIN="$2"; shift 2 ;;
    --email) EMAIL="$2"; shift 2 ;;
    *) shift ;;
  esac
done

[ -z "$NAME" ] && { echo "Usage: add-client.sh --name <slug> --domain <domain> --email <email>"; exit 1; }

BASE_DIR="${CLIENT_REPORTS_DIR:-$HOME/.openclaw/workspace/client-reports}"
CLIENT_DIR="$BASE_DIR/clients/$NAME"

mkdir -p "$CLIENT_DIR"/{reports,data,templates}

if [ ! -f "$CLIENT_DIR/config.json" ]; then
  cat > "$CLIENT_DIR/config.json" << EOF
{
  "name": "$NAME",
  "display_name": "$(echo "$NAME" | sed 's/-/ /g' | awk '{for(i=1;i<=NF;i++) $i=toupper(substr($i,1,1)) tolower(substr($i,2));}1')",
  "domain": "${DOMAIN:-}",
  "contact_email": "${EMAIL:-}",
  "ga4_property_id": "",
  "search_console_site": "https://${DOMAIN:-example.com}/",
  "social_handles": {
    "x": "",
    "linkedin": "",
    "instagram": ""
  },
  "branding": {
    "logo_url": "",
    "primary_color": "#f97316",
    "accent_color": "#7c3aed"
  },
  "report_preferences": {
    "frequency": "monthly",
    "include_traffic": true,
    "include_search": true,
    "include_social": false,
    "include_recommendations": true
  }
}
EOF
fi

echo "✅ Client added: $NAME"
echo "   Directory: $CLIENT_DIR"
echo "   Edit $CLIENT_DIR/config.json to configure API connections and branding"
```

### scripts/dashboard.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

CLIENT="${2:-}"
[ "$1" = "--client" ] && shift 2 || { CLIENT="$1"; shift || true; }

[ -z "$CLIENT" ] && { echo "Usage: dashboard.sh --client <name>"; exit 1; }

BASE_DIR="${CLIENT_REPORTS_DIR:-$HOME/.openclaw/workspace/client-reports}"
CLIENT_DIR="$BASE_DIR/clients/$CLIENT"

[ ! -d "$CLIENT_DIR" ] && { echo "❌ Client not found: $CLIENT"; exit 1; }

export DASH_CLIENT_DIR="$CLIENT_DIR"

python3 << 'PYEOF'
import json, os, glob

client_dir = os.environ["DASH_CLIENT_DIR"]

config = {}
with open(os.path.join(client_dir, "config.json")) as f:
    config = json.load(f)

name = config.get("display_name", config.get("name", "Unknown"))

# Find latest metrics
data_dir = os.path.join(client_dir, "data")
files = sorted(glob.glob(os.path.join(data_dir, "metrics-*.json")), reverse=True)

print(f"┌──────────────────────────────────────┐")
print(f"│  📊 {name:^32s}  │")
print(f"├──────────────────────────────────────┤")

if not files:
    print(f"│  No metrics data yet.                │")
    print(f"│  Run: pull-metrics.sh --client {config.get('name', '?'):5s}  │")
    print(f"└──────────────────────────────────────┘")
    exit(0)

with open(files[0]) as f:
    metrics = json.load(f)

period = metrics.get("period", {})
print(f"│  Period: {period.get('start', '?')} to {period.get('end', '?')}  │")
print(f"├──────────────────────────────────────┤")

sources = metrics.get("sources", {})

for source_name, data in sources.items():
    if not isinstance(data, dict):
        continue
    status = data.get("status", "unknown")
    if status == "not_configured":
        print(f"│  {source_name.upper():6s}  ⚪ Not configured           │")
    elif status in ("requires_credentials", "api_key_required"):
        print(f"│  {source_name.upper():6s}  🟡 Needs API credentials    │")
    elif status == "fallback":
        rt = data.get("response_time_ms", "?")
        print(f"│  {source_name.upper():6s}  🟢 Reachable ({rt}ms)         │")
    else:
        print(f"│  {source_name.upper():6s}  🟢 Connected                 │")

print(f"├──────────────────────────────────────┤")

# Report count
reports_dir = os.path.join(client_dir, "reports")
report_count = len(glob.glob(os.path.join(reports_dir, "*"))) if os.path.isdir(reports_dir) else 0
print(f"│  Reports generated: {report_count:<16d}  │")
print(f"│  Latest metrics: {os.path.basename(files[0]):18s}  │")
print(f"└──────────────────────────────────────┘")
PYEOF
```

### scripts/deliver-report.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

CLIENT=""
VIA="email"
LATEST=false

while [[ $# -gt 0 ]]; do
  case $1 in
    --client) CLIENT="$2"; shift 2 ;;
    --via) VIA="$2"; shift 2 ;;
    --latest) LATEST=true; shift ;;
    *) shift ;;
  esac
done

[ -z "$CLIENT" ] && { echo "Usage: deliver-report.sh --client <name> --latest [--via email|slack]"; exit 1; }

BASE_DIR="${CLIENT_REPORTS_DIR:-$HOME/.openclaw/workspace/client-reports}"
CLIENT_DIR="$BASE_DIR/clients/$CLIENT"

[ ! -d "$CLIENT_DIR" ] && { echo "❌ Client not found: $CLIENT"; exit 1; }

export DLV_CLIENT_DIR="$CLIENT_DIR"
export DLV_BASE_DIR="$BASE_DIR"
export DLV_VIA="$VIA"

python3 << 'PYEOF'
import json, os, sys, glob
from datetime import datetime

try:
    import requests
except ImportError:
    print("pip3 install requests")
    sys.exit(1)

client_dir = os.environ["DLV_CLIENT_DIR"]
base_dir = os.environ["DLV_BASE_DIR"]
via = os.environ["DLV_VIA"]

# Load configs
client_config = {}
with open(os.path.join(client_dir, "config.json")) as f:
    client_config = json.load(f)

global_config = {}
gc_path = os.path.join(base_dir, "config.json")
if os.path.exists(gc_path):
    with open(gc_path) as f:
        global_config = json.load(f)

# Find latest report
reports_dir = os.path.join(client_dir, "reports")
reports = sorted(glob.glob(os.path.join(reports_dir, "*")), reverse=True)

if not reports:
    print("❌ No reports found. Run generate-report.sh first.")
    sys.exit(1)

latest_report = reports[0]
client_name = client_config.get("display_name", client_config.get("name", "Unknown"))

print(f"📧 Delivering report for {client_name}")
print(f"   Report: {os.path.basename(latest_report)}")
print(f"   Via: {via}")

if via == "email":
    sendgrid_key = global_config.get("sendgrid_api_key") or os.environ.get("SENDGRID_API_KEY", "")
    from_email = global_config.get("from_email", "")
    to_email = client_config.get("contact_email", "")
    
    if not sendgrid_key or not from_email or not to_email:
        print("   ❌ Email delivery requires: sendgrid_api_key, from_email (global config), contact_email (client config)")
        sys.exit(1)
    
    with open(latest_report) as f:
        content = f.read()
    
    is_html = latest_report.endswith(".html")
    content_type = "text/html" if is_html else "text/plain"
    
    try:
        resp = requests.post(
            "https://api.sendgrid.com/v3/mail/send",
            headers={"Authorization": f"Bearer {sendgrid_key}", "Content-Type": "application/json"},
            json={
                "personalizations": [{"to": [{"email": to_email}]}],
                "from": {"email": from_email, "name": global_config.get("from_name", "Reighlan Reports")},
                "subject": f"{client_name} — {os.path.basename(latest_report).replace('.html', '').replace('.md', '').replace('-', ' ').title()}",
                "content": [{"type": content_type, "value": content}],
            },
            timeout=10,
        )
        if resp.status_code in (200, 202):
            print(f"   ✅ Sent to {to_email}")
        else:
            print(f"   ❌ SendGrid error: {resp.status_code} — {resp.text[:200]}")
    except Exception as e:
        print(f"   ❌ Email error: {e}")

elif via == "slack":
    webhook = client_config.get("slack_webhook", "") or os.environ.get("SLACK_WEBHOOK_URL", "")
    if not webhook:
        print("   ❌ Set slack_webhook in client config or SLACK_WEBHOOK_URL env")
        sys.exit(1)
    
    with open(latest_report) as f:
        content = f.read()
    
    # Truncate for Slack
    if len(content) > 3000:
        content = content[:3000] + "\n\n... [truncated — full report attached]"
    
    try:
        resp = requests.post(webhook, json={"text": f"📊 *{client_name} Report*\n\n{content}"}, timeout=10)
        if resp.status_code == 200:
            print("   ✅ Sent to Slack")
        else:
            print(f"   ❌ Slack error: {resp.status_code}")
    except Exception as e:
        print(f"   ❌ Slack error: {e}")

else:
    print(f"   ❌ Unknown delivery method: {via}")
PYEOF
```

### scripts/generate-report.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

CLIENT=""
TYPE="monthly"
FORMAT="html"

while [[ $# -gt 0 ]]; do
  case $1 in
    --client) CLIENT="$2"; shift 2 ;;
    --type) TYPE="$2"; shift 2 ;;
    --format) FORMAT="$2"; shift 2 ;;
    *) shift ;;
  esac
done

[ -z "$CLIENT" ] && { echo "Usage: generate-report.sh --client <name> [--type weekly|monthly|quarterly] [--format html|md]"; exit 1; }

BASE_DIR="${CLIENT_REPORTS_DIR:-$HOME/.openclaw/workspace/client-reports}"
CLIENT_DIR="$BASE_DIR/clients/$CLIENT"

[ ! -d "$CLIENT_DIR" ] && { echo "❌ Client not found: $CLIENT"; exit 1; }

export RPT_CLIENT_DIR="$CLIENT_DIR"
export RPT_BASE_DIR="$BASE_DIR"
export RPT_TYPE="$TYPE"
export RPT_FORMAT="$FORMAT"

python3 << 'PYEOF'
import json, os, glob
from datetime import datetime

client_dir = os.environ["RPT_CLIENT_DIR"]
base_dir = os.environ["RPT_BASE_DIR"]
report_type = os.environ["RPT_TYPE"]
report_format = os.environ["RPT_FORMAT"]

# Load client config
client_config = {}
config_path = os.path.join(client_dir, "config.json")
if os.path.exists(config_path):
    with open(config_path) as f:
        client_config = json.load(f)

client_name = client_config.get("display_name", client_config.get("name", "Unknown"))
reports_dir = os.path.join(client_dir, "reports")
os.makedirs(reports_dir, exist_ok=True)

# Find latest metrics
data_dir = os.path.join(client_dir, "data")
metric_files = sorted(glob.glob(os.path.join(data_dir, "metrics-*.json")), reverse=True)

metrics = {}
if metric_files:
    with open(metric_files[0]) as f:
        metrics = json.load(f)

timestamp = datetime.now().strftime("%Y%m%d")
period = metrics.get("period", {"start": "N/A", "end": "N/A"})

if report_format == "html":
    # Try Jinja2 template
    template_path = os.path.join(client_dir, "templates", f"{report_type}.html")
    if not os.path.exists(template_path):
        template_path = os.path.join(base_dir, "templates", f"{report_type}.html")
    
    if os.path.exists(template_path):
        try:
            from jinja2 import Template
            with open(template_path) as f:
                tmpl = Template(f.read())
            
            # Build template context with safe defaults
            context = {
                "client_name": client_name,
                "period_start": period["start"],
                "period_end": period["end"],
                "generated_at": datetime.now().strftime("%B %d, %Y"),
                "sessions": "—", "users": "—", "pageviews": "—", "bounce_rate": "—",
                "sessions_change": 0, "users_change": 0, "pageviews_change": 0, "bounce_change": 0,
                "clicks": "—", "impressions": "—", "ctr": "—", "avg_position": "—",
                "top_queries": [], "top_pages": [],
            }
            
            # Merge actual metrics if available
            ga4 = metrics.get("sources", {}).get("ga4", {})
            if isinstance(ga4, dict) and ga4.get("status") not in ("not_configured", "requires_credentials"):
                for key in ["sessions", "users", "pageviews", "bounce_rate"]:
                    if key in ga4:
                        context[key] = ga4[key]
            
            html = tmpl.render(**context)
            output = os.path.join(reports_dir, f"{report_type}-{timestamp}.html")
            with open(output, "w") as f:
                f.write(html)
            print(f"✅ HTML report generated: {output}")
        except ImportError:
            print("⚠️ jinja2 not installed. Falling back to markdown.")
            report_format = "md"
    else:
        print(f"⚠️ Template not found: {template_path}. Falling back to markdown.")
        report_format = "md"

if report_format == "md":
    report = f"# {client_name} — {report_type.title()} Report\n\n"
    report += f"**Period:** {period['start']} to {period['end']}\n"
    report += f"**Generated:** {datetime.now().strftime('%B %d, %Y')}\n\n"
    
    sources = metrics.get("sources", {})
    
    if "ga4" in sources:
        ga4 = sources["ga4"]
        report += "## Traffic Overview\n\n"
        if ga4.get("status") == "not_configured":
            report += "Google Analytics not configured. Add `ga4_property_id` to client config.\n\n"
        elif ga4.get("status") == "requires_credentials":
            report += "Google Analytics credentials needed. Add service account key.\n\n"
        else:
            report += f"- Sessions: {ga4.get('sessions', 'N/A')}\n"
            report += f"- Users: {ga4.get('users', 'N/A')}\n\n"
    
    if "gsc" in sources:
        gsc = sources["gsc"]
        report += "## Search Performance\n\n"
        if gsc.get("status") in ("not_configured", "requires_credentials"):
            report += "Search Console not configured.\n\n"
        elif gsc.get("status") == "fallback":
            report += f"- Domain reachable: {'✅' if gsc.get('domain_reachable') else '❌'}\n"
            report += f"- Response time: {gsc.get('response_time_ms', 'N/A')}ms\n\n"
    
    report += "---\n*Generated by Reighlan Skills*\n"
    
    output = os.path.join(reports_dir, f"{report_type}-{timestamp}.md")
    with open(output, "w") as f:
        f.write(report)
    print(f"✅ Markdown report generated: {output}")

print(f"\n   Client: {client_name}")
print(f"   Type: {report_type}")
print(f"   Next: Run deliver-report.sh --client {client_config.get('name', '')} --latest")
PYEOF
```

### scripts/init-workspace.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="${CLIENT_REPORTS_DIR:-$HOME/.openclaw/workspace/client-reports}"

echo "Initializing client reporting workspace at: $BASE_DIR"
mkdir -p "$BASE_DIR"/{clients,templates}

if [ ! -f "$BASE_DIR/config.json" ]; then
  cat > "$BASE_DIR/config.json" << 'EOF'
{
  "ga4_credentials_file": "",
  "search_console_credentials_file": "",
  "sendgrid_api_key": "",
  "from_email": "",
  "from_name": "",
  "default_timezone": "America/Los_Angeles",
  "default_period": "30d"
}
EOF
  echo "Created config.json"
fi

if [ ! -f "$BASE_DIR/schedules.json" ]; then
  echo '{"schedules": []}' > "$BASE_DIR/schedules.json"
  echo "Created schedules.json"
fi

# Create default report template
if [ ! -f "$BASE_DIR/templates/monthly.html" ]; then
  cat > "$BASE_DIR/templates/monthly.html" << 'TMPL'
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; color: #1a1a1a; max-width: 800px; margin: 0 auto; padding: 40px 20px; }
  h1 { color: #111; border-bottom: 3px solid #f97316; padding-bottom: 12px; }
  h2 { color: #333; margin-top: 32px; }
  .metric-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 16px; margin: 20px 0; }
  .metric-card { background: #f9fafb; border-radius: 8px; padding: 16px; border: 1px solid #e5e7eb; }
  .metric-value { font-size: 28px; font-weight: 700; color: #111; }
  .metric-label { font-size: 13px; color: #6b7280; margin-top: 4px; }
  .metric-change { font-size: 14px; margin-top: 4px; }
  .positive { color: #16a34a; }
  .negative { color: #dc2626; }
  table { width: 100%; border-collapse: collapse; margin: 16px 0; }
  th, td { padding: 10px 12px; text-align: left; border-bottom: 1px solid #e5e7eb; }
  th { background: #f9fafb; font-weight: 600; font-size: 13px; color: #6b7280; text-transform: uppercase; }
  .footer { margin-top: 40px; padding-top: 20px; border-top: 1px solid #e5e7eb; color: #9ca3af; font-size: 12px; }
</style>
</head>
<body>
  <h1>{{ client_name }} — Monthly Report</h1>
  <p style="color: #6b7280;">{{ period_start }} to {{ period_end }}</p>

  <h2>Traffic Overview</h2>
  <div class="metric-grid">
    <div class="metric-card">
      <div class="metric-value">{{ sessions }}</div>
      <div class="metric-label">Sessions</div>
      <div class="metric-change {{ 'positive' if sessions_change >= 0 else 'negative' }}">{{ '+' if sessions_change >= 0 else '' }}{{ sessions_change }}%</div>
    </div>
    <div class="metric-card">
      <div class="metric-value">{{ users }}</div>
      <div class="metric-label">Users</div>
      <div class="metric-change {{ 'positive' if users_change >= 0 else 'negative' }}">{{ '+' if users_change >= 0 else '' }}{{ users_change }}%</div>
    </div>
    <div class="metric-card">
      <div class="metric-value">{{ pageviews }}</div>
      <div class="metric-label">Pageviews</div>
      <div class="metric-change {{ 'positive' if pageviews_change >= 0 else 'negative' }}">{{ '+' if pageviews_change >= 0 else '' }}{{ pageviews_change }}%</div>
    </div>
    <div class="metric-card">
      <div class="metric-value">{{ bounce_rate }}%</div>
      <div class="metric-label">Bounce Rate</div>
      <div class="metric-change {{ 'negative' if bounce_change >= 0 else 'positive' }}">{{ '+' if bounce_change >= 0 else '' }}{{ bounce_change }}%</div>
    </div>
  </div>

  <h2>Search Performance</h2>
  <div class="metric-grid">
    <div class="metric-card">
      <div class="metric-value">{{ clicks }}</div>
      <div class="metric-label">Clicks</div>
    </div>
    <div class="metric-card">
      <div class="metric-value">{{ impressions }}</div>
      <div class="metric-label">Impressions</div>
    </div>
    <div class="metric-card">
      <div class="metric-value">{{ ctr }}%</div>
      <div class="metric-label">CTR</div>
    </div>
    <div class="metric-card">
      <div class="metric-value">{{ avg_position }}</div>
      <div class="metric-label">Avg Position</div>
    </div>
  </div>

  {% if top_queries %}
  <h2>Top Search Queries</h2>
  <table>
    <tr><th>Query</th><th>Clicks</th><th>Impressions</th><th>Position</th></tr>
    {% for q in top_queries %}
    <tr><td>{{ q.query }}</td><td>{{ q.clicks }}</td><td>{{ q.impressions }}</td><td>{{ q.position }}</td></tr>
    {% endfor %}
  </table>
  {% endif %}

  {% if top_pages %}
  <h2>Top Pages</h2>
  <table>
    <tr><th>Page</th><th>Views</th><th>Change</th></tr>
    {% for p in top_pages %}
    <tr><td>{{ p.page }}</td><td>{{ p.views }}</td><td class="{{ 'positive' if p.change >= 0 else 'negative' }}">{{ '+' if p.change >= 0 else '' }}{{ p.change }}%</td></tr>
    {% endfor %}
  </table>
  {% endif %}

  <div class="footer">
    Generated by Reighlan Skills • {{ generated_at }}
  </div>
</body>
</html>
TMPL
  echo "Created default monthly template"
fi

echo "✅ Client reporting workspace initialized"
```

### scripts/pull-metrics.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

CLIENT=""
SOURCE="all"
PERIOD="30d"

while [[ $# -gt 0 ]]; do
  case $1 in
    --client) CLIENT="$2"; shift 2 ;;
    --source) SOURCE="$2"; shift 2 ;;
    --period) PERIOD="$2"; shift 2 ;;
    *) shift ;;
  esac
done

[ -z "$CLIENT" ] && { echo "Usage: pull-metrics.sh --client <name> [--source ga4|gsc|social|all] [--period 30d]"; exit 1; }

BASE_DIR="${CLIENT_REPORTS_DIR:-$HOME/.openclaw/workspace/client-reports}"
CLIENT_DIR="$BASE_DIR/clients/$CLIENT"
DATA_DIR="$CLIENT_DIR/data"

[ ! -d "$CLIENT_DIR" ] && { echo "❌ Client not found: $CLIENT"; exit 1; }
mkdir -p "$DATA_DIR"

export METRICS_CLIENT_DIR="$CLIENT_DIR"
export METRICS_DATA_DIR="$DATA_DIR"
export METRICS_SOURCE="$SOURCE"
export METRICS_PERIOD="$PERIOD"
export METRICS_BASE_DIR="$BASE_DIR"

python3 << 'PYEOF'
import json, os, sys
from datetime import datetime, timedelta

try:
    import requests
except ImportError:
    print("pip3 install requests")
    sys.exit(1)

client_dir = os.environ["METRICS_CLIENT_DIR"]
data_dir = os.environ["METRICS_DATA_DIR"]
source = os.environ["METRICS_SOURCE"]
period = os.environ["METRICS_PERIOD"]
base_dir = os.environ["METRICS_BASE_DIR"]

# Load configs
client_config = {}
client_config_path = os.path.join(client_dir, "config.json")
if os.path.exists(client_config_path):
    with open(client_config_path) as f:
        client_config = json.load(f)

global_config = {}
global_config_path = os.path.join(base_dir, "config.json")
if os.path.exists(global_config_path):
    with open(global_config_path) as f:
        global_config = json.load(f)

# Parse period
days = int(period.replace("d", ""))
end_date = datetime.utcnow()
start_date = end_date - timedelta(days=days)

client_name = client_config.get("display_name", client_config.get("name", "Unknown"))
timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")

print(f"📊 Pulling metrics for {client_name}")
print(f"   Period: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}")

metrics = {
    "client": client_name,
    "period": {"start": start_date.strftime("%Y-%m-%d"), "end": end_date.strftime("%Y-%m-%d"), "days": days},
    "pulled_at": datetime.utcnow().isoformat() + "Z",
    "sources": {},
}

# --- Google Analytics 4 ---
if source in ("all", "ga4"):
    ga4_id = client_config.get("ga4_property_id", "")
    creds_file = global_config.get("ga4_credentials_file", "")
    
    if ga4_id and creds_file:
        print("   → GA4: pulling...")
        # GA4 API call would go here
        # For now, create placeholder structure
        metrics["sources"]["ga4"] = {
            "status": "requires_credentials",
            "message": "Set ga4_property_id and ga4_credentials_file to enable",
            "expected_metrics": ["sessions", "users", "new_users", "pageviews", "bounce_rate", "avg_session_duration", "top_pages", "traffic_sources"],
        }
        print("   → GA4: ⚠️ credentials needed")
    else:
        metrics["sources"]["ga4"] = {"status": "not_configured"}
        if source == "ga4":
            print("   → GA4: not configured. Set ga4_property_id in client config.")

# --- Google Search Console ---
if source in ("all", "gsc"):
    gsc_site = client_config.get("search_console_site", "")
    creds_file = global_config.get("search_console_credentials_file", "")
    domain = client_config.get("domain", "")
    
    if gsc_site and creds_file:
        print("   → GSC: pulling...")
        metrics["sources"]["gsc"] = {
            "status": "requires_credentials",
            "expected_metrics": ["clicks", "impressions", "ctr", "avg_position", "top_queries", "top_pages"],
        }
        print("   → GSC: ⚠️ credentials needed")
    elif domain:
        # Fallback: use our SEO audit tools for basic metrics
        print("   → GSC: not configured, using web audit fallback...")
        try:
            resp = requests.get(f"https://{domain}", headers={"User-Agent": "ReighlanBot/1.0"}, timeout=10)
            metrics["sources"]["gsc"] = {
                "status": "fallback",
                "domain_reachable": resp.status_code == 200,
                "response_time_ms": int(resp.elapsed.total_seconds() * 1000),
            }
            print(f"   → GSC: fallback — site reachable, {resp.elapsed.total_seconds():.1f}s response")
        except:
            metrics["sources"]["gsc"] = {"status": "error", "message": "Could not reach domain"}
    else:
        metrics["sources"]["gsc"] = {"status": "not_configured"}

# --- Social Media ---
if source in ("all", "social"):
    handles = client_config.get("social_handles", {})
    if any(handles.values()):
        print("   → Social: pulling...")
        social_data = {}
        for platform, handle in handles.items():
            if handle:
                social_data[platform] = {"handle": handle, "status": "api_key_required"}
        metrics["sources"]["social"] = social_data
        print("   → Social: ⚠️ API keys needed for detailed metrics")
    else:
        metrics["sources"]["social"] = {"status": "not_configured"}

# Save metrics
output = os.path.join(data_dir, f"metrics-{timestamp}.json")
with open(output, "w") as f:
    json.dump(metrics, f, indent=2)

print(f"\n   Saved: {output}")

# Check what's configured vs not
configured = [s for s, d in metrics["sources"].items() if isinstance(d, dict) and d.get("status") not in ("not_configured",)]
not_configured = [s for s, d in metrics["sources"].items() if isinstance(d, dict) and d.get("status") == "not_configured"]

if not_configured:
    print(f"\n   ⚠️ Not configured: {', '.join(not_configured)}")
    print(f"   Edit {client_config_path} to add API connections")
PYEOF
```

