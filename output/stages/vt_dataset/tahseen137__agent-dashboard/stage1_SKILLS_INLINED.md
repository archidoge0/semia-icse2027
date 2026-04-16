---
name: agent-dashboard
description: >
  Real-time agent dashboard for OpenClaw. Monitor active tasks, cron job health, issues,
  and action items from anywhere. Three setup tiers: (1) Zero-config canvas rendering
  inside OpenClaw, (2) GitHub Pages with 30-second polling — free, 2-minute setup,
  (3) Supabase Realtime + Vercel for instant websocket updates. All data stays on your
  machine. PIN-protected. No external services required for Tier 1. Tier 3 requires
  SUPABASE_URL and SUPABASE_ANON_KEY (no service_role key needed). Only operational
  status data is pushed (task names, cron status, timestamps) — never credentials,
  API keys, or file contents.
---

# Mission Control 🚀

A real-time dashboard showing what your OpenClaw agent is doing, cron job health, issues requiring attention, and recent activity. Check it from anywhere — your phone, your laptop, wherever.

## Quick Start

### Tier 1 — Canvas (Zero Setup) ⚡

No external services. The agent renders the dashboard directly in your OpenClaw session.

**How to use:**
```
Show me the mission control dashboard
```

The agent will:
1. Gather current state (active tasks, crons, etc.)
2. Generate a dashboard using the canvas tool
3. Present it inline in your session

That's it. No deploy, no accounts, nothing to configure.

---

### Tier 2 — GitHub Pages + Polling (Recommended) 🌐

Free hosting with 30-second auto-refresh. Takes 2 minutes to set up.

**Setup:**

1. **Create a repo:**
   ```bash
   gh repo create mission-control --public --clone
   cd mission-control
   ```

2. **Copy the dashboard:**
   ```bash
   mkdir -p data
   # Copy tier2-github.html to index.html
   # Copy assets/templates/dashboard-data.json to data/
   ```

3. **Edit `index.html`:**
   - Change `YOUR_PIN_HERE` to your chosen PIN

4. **Enable GitHub Pages:**
   - Go to repo Settings → Pages
   - Source: Deploy from branch `main`
   - Folder: `/ (root)`

5. **Deploy:**
   ```bash
   git add -A && git commit -m "Initial deploy" && git push
   ```

Your dashboard is now live at `https://YOUR_USERNAME.github.io/mission-control/`

---

### Tier 3 — Supabase Realtime + Vercel (Premium) ⚡🔥

True websocket realtime — updates appear in under 1 second.

**Prerequisites:**
- Supabase account (free tier works)
- Vercel account (free tier works)

**Step 1: Create Supabase Table**

In your Supabase SQL Editor, run `assets/templates/setup-supabase.sql`.

**Step 2: Get Your Keys**

From Supabase Dashboard → Settings → API:
- Copy `SUPABASE_URL` (Project URL)
- Copy `SUPABASE_ANON_KEY` (anon public key)

That's it — no service_role key needed. The anon key handles both reads (dashboard) and writes (push script) via table-specific RLS.

**Step 3: Edit the Dashboard**

In `tier3-realtime.html`:
1. Replace `YOUR_SUPABASE_URL` with your project URL
2. Replace `YOUR_SUPABASE_ANON_KEY` with your anon key
3. Replace `YOUR_PIN_HERE` with your chosen PIN

**Step 4: Deploy to Vercel**

```bash
mkdir mission-control && cd mission-control
# Copy tier3-realtime.html as index.html
vercel deploy --prod
```

**Step 5: Configure Push Script**

```bash
export SUPABASE_URL="https://YOUR_PROJECT.supabase.co"
export SUPABASE_ANON_KEY="eyJ..."  # Same anon key used by the dashboard
```

---

## 🔄 Keeping It Fresh — Auto-Update Mechanism

**The dashboard updates itself automatically.** Here's how:

### 1. Cron Auto-Update (Every 30 Minutes)

Set up a cron job that collects data from OpenClaw APIs and pushes it:

```
Create a cron job called "Dashboard Update" that runs every 30 minutes.
It should:
1. Run `cron list` to get all cron job statuses, error counts, last run times
2. Run `sessions_list` to find any active sub-agents and their current tasks
3. Build the dashboard JSON from this API data
4. Push to Supabase (or git push for Tier 2)
```

**Data sources:** Only OpenClaw built-in APIs (`cron list`, `sessions_list`). No local files are read. Action items and recent activity are added manually via the "Manual Update" command below.

**Sample cron configuration:**
```yaml
name: Dashboard Update
schedule: "*/30 * * * *"  # Every 30 minutes
model: sonnet             # Fast model for quick updates
prompt: |
  Update the Mission Control dashboard:
  
  1. Run `cron list` to get job names, statuses, error counts, last run times
  2. Run `sessions_list` to find active sub-agents and their tasks
  3. Build JSON matching the dashboard schema from API data only
  4. Push to Supabase or GitHub
  
  Do not read local files. Only use cron list and sessions_list data.
```

### 2. Real-Time Event Pushes

Beyond the periodic cron, the agent pushes updates **immediately** when significant events happen:

- ✅ Task starts or finishes
- ❌ Errors or failures
- 🚀 Deploys complete
- 📧 Important notifications arrive

This means the dashboard reflects changes within seconds, not just every 30 minutes.

**How to enable:** When you start a major task, tell the agent:
```
After this deploy finishes, push an update to Mission Control.
```

### 3. Force Update Button

Every dashboard tier includes a **🔄 Update** button in the header:
- **Tier 2:** Re-fetches `dashboard-data.json` immediately
- **Tier 3:** Re-fetches from Supabase immediately
- Resets the "Updated X ago" timer
- Shows loading spinner while fetching

Use this when you want to confirm the latest state without waiting for auto-refresh.

### The Result

The combination of **periodic cron + real-time pushes + manual refresh** keeps your dashboard accurate at all times. You'll always see what your agent is actually doing.

---

## Dashboard Features

### 🚨 Action Required
Urgent items that need your attention. Highlighted at the top with priority badges (high/medium/low).

### ⚡ Active Now
What the agent is currently working on, with model name and duration.

### 📊 Products
Your product cards with live/testing/down status badges.

### ⏰ Cron Jobs
Table showing all scheduled jobs with status, last run time, and error counts. Click to expand error details.

### 📋 Recent Activity
Timeline of recent events and accomplishments.

### 🔴 Live Indicator (Tier 3 only)
Green pulsing dot shows websocket is connected. Flash animation when data updates.

---

## Requirements by Tier

| Tier | Tools Needed | External Accounts | Env Vars |
|------|-------------|-------------------|----------|
| **Tier 1** | None | None | None |
| **Tier 2** | `git`, `gh` CLI | GitHub (free) | `DASHBOARD_PIN` |
| **Tier 3** | `curl` | Supabase (free), Vercel (free) | See below |

### Environment Variables

| Variable | Required | Tier | Purpose |
|----------|----------|------|---------|
| `DASHBOARD_PIN` | No | All | PIN code for dashboard access (set directly in HTML config) |
| `SUPABASE_URL` | Yes | Tier 3 only | Your Supabase project URL |
| `SUPABASE_ANON_KEY` | Yes | Tier 3 only | Supabase anon key — used for both dashboard reads AND push script writes |

**Tier 1 needs zero env vars.** Tier 2 needs only a GitHub repo. Tier 3 needs only `SUPABASE_URL` and `SUPABASE_ANON_KEY` — no service_role key required.

### Permissions Used by OpenClaw

| Tier | Permissions | Why |
|------|-------------|-----|
| Tier 1 | None | Canvas is built into OpenClaw |
| Tier 2 | `exec` | To run `git push` to YOUR GitHub repo |
| Tier 3 | `exec` | To run `curl` to YOUR Supabase project |

No other permissions are used. No `read` permission needed — this skill does not access local files.

---

## Data Schema

The dashboard expects JSON in this format:

```json
{
  "lastUpdated": "2024-01-15T12:00:00Z",
  "actionRequired": [
    {
      "title": "Review PR #42",
      "url": "https://github.com/you/repo/pull/42",
      "priority": "high"
    }
  ],
  "activeNow": [
    {
      "task": "Deploying new feature",
      "model": "opus",
      "startedAt": "2024-01-15T11:45:00Z"
    }
  ],
  "products": [
    {
      "name": "My App",
      "url": "https://myapp.example.com",
      "status": "live",
      "lastChecked": "2024-01-15T12:00:00Z"
    }
  ],
  "crons": [
    {
      "name": "Daily Report",
      "schedule": "9:00 AM daily",
      "lastRun": "2024-01-15T09:00:00Z",
      "status": "ok",
      "errors": 0,
      "lastError": null
    }
  ],
  "recentActivity": [
    {
      "time": "2024-01-15T11:30:00Z",
      "event": "✅ Deployed v2.1.0 to production"
    }
  ]
}
```

### Field Reference

| Field | Type | Description |
|-------|------|-------------|
| `lastUpdated` | ISO-8601 | When data was last refreshed |
| `actionRequired[].priority` | `high\|medium\|low` | Urgency level |
| `products[].status` | `live\|testing\|down` | Product health |
| `crons[].status` | `ok\|error\|paused` | Job status |

---

## Security & Privacy

**This is an instruction-only skill — no executable code, no install scripts, no third-party dependencies.**

### What This Skill Does and Doesn't Do

| ✅ Does | ❌ Doesn't |
|---------|-----------|
| Render HTML dashboards | Read local files (no HEARTBEAT.md, no memory files, no source code) |
| Push operational status to YOUR services | Send data to third-party services |
| Read OpenClaw APIs only (cron list, sessions_list) | Store, log, or transmit credentials |
| Use YOUR Supabase/GitHub accounts | Require service_role or admin keys |

### Exactly What Data Gets Pushed (Tier 2 & 3)

The dashboard pushes ONLY these fields — nothing else:

| Field | Example | Contains secrets? |
|-------|---------|-------------------|
| `actionRequired[].title` | "Review PR #42" | ❌ No |
| `activeNow[].task` | "Deploying v2.0" | ❌ No |
| `products[].name` | "My App" | ❌ No |
| `products[].url` | "https://myapp.com" | ❌ No (public URLs only) |
| `products[].status` | "live" | ❌ No |
| `crons[].name` | "Daily Report" | ❌ No |
| `crons[].status` | "ok" / "error" | ❌ No |
| `crons[].lastError` | "timeout after 30s" | ❌ No (error messages only) |
| `recentActivity[].event` | "✅ Deployed v2.1" | ❌ No |

**Never pushed:** passwords, API keys, tokens, file contents, database credentials, user data, or PII. The agent builds the JSON from operational status only — task names, timestamps, and status codes.

### What Data the Agent Reads

The auto-update cron uses ONLY OpenClaw built-in APIs:

| Source | What it extracts | Sensitive? |
|--------|-----------------|------------|
| `cron list` (OpenClaw API) | Job names, status, error counts | ❌ No |
| `sessions_list` (OpenClaw API) | Active task labels, models | ❌ No |

**No local files are read.** The cron does not access HEARTBEAT.md, memory files, source code, or any other files on disk. Action items and recent activity are added manually by the user via the "Manual Update" command.

### No Service Role Key Required

**This skill does NOT require a Supabase `service_role` key.** The anon key handles both reads and writes via table-specific RLS:

- The `dashboard_state` table allows anon `SELECT` and `UPDATE` (via RLS policy)
- The anon key can ONLY read/write this single table — it cannot access any other tables
- Worst case if someone gets your anon key: they can overwrite dashboard status data (not sensitive)
- The anon key is the same one already embedded in your client-side Supabase app

### Row Level Security (Tier 3)

The provided SQL (`setup-supabase.sql`) configures table-specific RLS:
- **`SELECT`:** Allowed for anon — dashboard can read status
- **`UPDATE`:** Allowed for anon on `dashboard_state` table only — push script can update status
- **Other tables:** Unaffected — the anon key's existing RLS policies on all other tables remain unchanged
- **No `DELETE`:** Anon cannot delete the dashboard row

### PIN Protection — Limitations

The client-side PIN prevents casual access, NOT determined attackers.

**For stronger protection:**
- **Tier 2:** Make your GitHub Pages repo **private** (GitHub Pro)
- **Tier 3:** Use Vercel's **password protection** (Pro plan) or add Supabase Auth
- **All tiers:** The dashboard only contains operational status — no secrets to steal even if accessed

---

## Files Included

```
agent-dashboard/
├── SKILL.md                      # This file
├── assets/
│   ├── tier1-canvas.html         # Lightweight canvas version
│   ├── tier2-github.html         # GitHub Pages + polling
│   ├── tier3-realtime.html       # Supabase Realtime version
│   └── push-dashboard.sh         # Push script for Tier 3
├── assets/templates/
│   ├── dashboard-data.json       # Sample data structure
│   └── setup-supabase.sql        # Supabase table setup
└── references/
    └── customization.md          # Theme and layout customization
```

---

## Troubleshooting

### Dashboard shows "Disconnected" (Tier 3)
- Check Supabase project is running
- Verify anon key is correct
- Ensure realtime is enabled on the table

### Data not updating (Tier 2)
- Check GitHub Pages is enabled
- Verify `data/dashboard-data.json` was pushed
- Hard refresh the page (Ctrl+Shift+R)
- Click the Force Update button to confirm data is stale

### PIN not working
- PINs are case-sensitive
- Check you're using the same PIN in HTML config

### Cron status not accurate
- Ensure your Dashboard Update cron is running (`cron list`)
- Check for errors in the cron output
- Manually run the update: "Update my Mission Control dashboard now"

---

## Credits

Built for the OpenClaw community. MIT License.

## [Additional Markdown]

### references/customization.md

# Customization Guide

This guide covers how to customize Mission Control's appearance and functionality.

## Changing the Theme

### Color Variables

The dashboard uses CSS custom properties for colors. Edit the `:root` section:

```css
:root {
    /* Background colors */
    --bg-primary: #0a0a0b;     /* Main background */
    --bg-secondary: #111113;    /* Secondary background */
    --bg-tertiary: #18181b;     /* Card backgrounds */
    --bg-card: #1a1a1d;         /* Elevated cards */
    --bg-hover: #222225;        /* Hover states */

    /* Border colors */
    --border: #27272a;          /* Default borders */
    --border-light: #3f3f46;    /* Light borders */

    /* Text colors */
    --text-primary: #fafafa;    /* Primary text */
    --text-secondary: #a1a1aa;  /* Secondary text */
    --text-muted: #71717a;      /* Muted text */

    /* Accent colors */
    --accent-blue: #3b82f6;     /* Primary accent */
    --accent-green: #22c55e;    /* Success/live */
    --accent-yellow: #eab308;   /* Warning/testing */
    --accent-red: #ef4444;      /* Error/down */
    --accent-purple: #a855f7;   /* Branding */
    --accent-orange: #f97316;   /* Urgent/attention */
}
```

### Light Theme

For a light theme, swap the color scheme:

```css
:root {
    --bg-primary: #ffffff;
    --bg-secondary: #f9fafb;
    --bg-tertiary: #f3f4f6;
    --bg-card: #ffffff;
    --bg-hover: #e5e7eb;
    --border: #e5e7eb;
    --border-light: #d1d5db;
    --text-primary: #111827;
    --text-secondary: #4b5563;
    --text-muted: #9ca3af;
}
```

## Changing the Logo

Replace the logo icon emoji:

```html
<div class="logo-icon">🚀</div>
```

Options:
- Different emoji: `🎯`, `⚡`, `🔮`, `💫`, `🌟`
- SVG icon: Replace the emoji with an `<svg>` element
- Image: Use an `<img>` tag

For an image logo:

```html
<div class="logo-icon">
    <img src="your-logo.png" alt="Logo" style="width: 24px; height: 24px;">
</div>
```

## Adding Custom Sections

### New Card Section

Add a new card to the grid:

```html
<div class="card">
    <div class="card-header">
        <span class="icon">🎯</span>
        <h2>Custom Section</h2>
    </div>
    <div id="custom-section">
        <!-- Your content here -->
    </div>
</div>
```

### Render Function

Add rendering logic:

```javascript
function renderDashboard(data) {
    // ... existing code ...

    // Custom section
    const customSection = document.getElementById('custom-section');
    if (data.customData) {
        customSection.innerHTML = data.customData.map(item => `
            <div class="custom-item">${item.name}</div>
        `).join('');
    }
}
```

### Update Data Schema

Add to your `dashboard-data.json`:

```json
{
    "customData": [
        {"name": "Item 1", "value": 100},
        {"name": "Item 2", "value": 200}
    ]
}
```

## Hiding Sections

### Remove a Section

Delete or comment out the card HTML. For example, to remove Products:

```html
<!-- Remove this entire card -->
<div class="card">
    <div class="card-header">
        <span class="icon">📊</span>
        <h2>Products</h2>
    </div>
    <div class="product-grid" id="products-grid"></div>
</div>
```

### Conditional Display

Show sections based on data:

```javascript
// Only show products section if there are products
const productsCard = document.getElementById('products-card');
if (data.products && data.products.length > 0) {
    productsCard.style.display = 'block';
} else {
    productsCard.style.display = 'none';
}
```

## Modifying the Grid Layout

### Two-Column Fixed

```css
.grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
}
```

### Three-Column

```css
.grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
}
```

### Full-Width Card

```css
.full-width {
    grid-column: 1 / -1;
}
```

```html
<div class="card full-width">
    <!-- Spans all columns -->
</div>
```

## Changing Refresh Interval (Tier 2)

In `tier2-github.html`:

```javascript
const CONFIG = {
    // ...
    REFRESH_INTERVAL: 30000  // Change to desired ms (e.g., 60000 for 1 minute)
};
```

## Custom Fonts

Replace Inter with your preferred font:

```html
<link href="https://fonts.googleapis.com/css2?family=YOUR_FONT:wght@400;500;600;700&display=swap" rel="stylesheet">
```

```css
body {
    font-family: 'YOUR_FONT', -apple-system, BlinkMacSystemFont, sans-serif;
}
```

## Adding Charts

### Using Chart.js

Add to `<head>`:

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
```

Add a canvas:

```html
<div class="card">
    <div class="card-header">
        <span class="icon">📈</span>
        <h2>Traffic</h2>
    </div>
    <canvas id="traffic-chart"></canvas>
</div>
```

Initialize in JavaScript:

```javascript
function renderDashboard(data) {
    // ... existing code ...

    // Traffic chart
    if (data.traffic) {
        const ctx = document.getElementById('traffic-chart');
        new Chart(ctx, {
            type: 'line',
            data: {
                labels: data.traffic.map(d => d.date),
                datasets: [{
                    label: 'Visitors',
                    data: data.traffic.map(d => d.visitors),
                    borderColor: 'var(--accent-blue)',
                    tension: 0.3
                }]
            },
            options: {
                responsive: true,
                plugins: { legend: { display: false } }
            }
        });
    }
}
```

## Mobile Optimization

### Larger Touch Targets

```css
@media (max-width: 768px) {
    .cron-row, .activity-item, .product-card {
        padding: 16px;
        min-height: 48px;
    }
}
```

### Stack Everything

```css
@media (max-width: 480px) {
    .grid {
        grid-template-columns: 1fr;
    }
    
    .stats-row {
        flex-direction: column;
    }
    
    .stat-pill {
        width: 100%;
        justify-content: space-between;
    }
}
```

## Accessibility Improvements

### Skip Link

Add at the start of `<body>`:

```html
<a href="#main-content" class="skip-link">Skip to content</a>

<style>
.skip-link {
    position: absolute;
    top: -40px;
    left: 0;
    background: var(--accent-blue);
    color: white;
    padding: 8px 16px;
    z-index: 100;
}
.skip-link:focus {
    top: 0;
}
</style>
```

### Better Focus States

```css
*:focus {
    outline: 2px solid var(--accent-blue);
    outline-offset: 2px;
}

*:focus:not(:focus-visible) {
    outline: none;
}
```

### ARIA Labels

```html
<button onclick="checkPassword()" aria-label="Submit PIN">
    Access Dashboard
</button>

<div role="status" aria-live="polite" id="connection-status">
    <!-- Connection status -->
</div>
```

## Sound Notifications

Add audio alerts for new action items:

```javascript
function renderDashboard(data) {
    // Check for new action items
    const prevCount = window.lastActionCount || 0;
    const newCount = data.actionRequired?.length || 0;
    
    if (newCount > prevCount) {
        playNotificationSound();
    }
    window.lastActionCount = newCount;

    // ... rest of render code
}

function playNotificationSound() {
    const audio = new Audio('data:audio/wav;base64,UklGRl9vT19...'); // Base64 sound
    audio.volume = 0.3;
    audio.play().catch(() => {}); // Ignore autoplay restrictions
}
```

## Internationalization

### Date/Time Formatting

```javascript
function formatTime(isoString) {
    if (!isoString) return 'never';
    const date = new Date(isoString);
    
    // Use user's locale
    return new Intl.RelativeTimeFormat('auto', {
        numeric: 'auto'
    }).format(
        Math.floor((date - new Date()) / 60000),
        'minute'
    );
}
```

### Translations

```javascript
const i18n = {
    en: {
        activeNow: 'Active Now',
        actionRequired: 'Action Required',
        cronJobs: 'Cron Jobs'
    },
    es: {
        activeNow: 'Activo Ahora',
        actionRequired: 'Acción Requerida',
        cronJobs: 'Trabajos Programados'
    }
};

const lang = navigator.language.split('-')[0];
const t = i18n[lang] || i18n.en;
```

---

For more help, check the main [SKILL.md](../SKILL.md) or open an issue on GitHub.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tahseen137",
  "slug": "agent-dashboard",
  "displayName": "Agent Dashboard",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771201679616,
    "commit": "https://github.com/openclaw/skills/commit/d30cfec7952035ce5bb45e1654d8de7034ce446d"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771201013009,
      "commit": "https://github.com/openclaw/skills/commit/1a52bc06d9ef30f63e974a8d368f00109140bf85"
    }
  ]
}
```

### assets/push-dashboard.sh

```shell
#!/bin/bash
# Push dashboard state to Supabase for realtime updates
# 
# Usage:
#   ./push-dashboard.sh '{"actionRequired": [...], "activeNow": [...], ...}'
#   cat dashboard-data.json | ./push-dashboard.sh
#
# Environment variables required:
#   SUPABASE_URL      - Your Supabase project URL
#   SUPABASE_ANON_KEY - Your Supabase anon (public) key
#
# Security: Uses the anon key only. No service_role key needed.
# The dashboard_state table's RLS allows anon reads and updates.
# This key is already public in your client-side app — no secret here.

set -e

# Check required env vars
if [ -z "$SUPABASE_URL" ]; then
    echo "Error: SUPABASE_URL environment variable is not set" >&2
    echo "Set it with: export SUPABASE_URL='https://your-project.supabase.co'" >&2
    exit 1
fi

if [ -z "$SUPABASE_ANON_KEY" ]; then
    echo "Error: SUPABASE_ANON_KEY environment variable is not set" >&2
    echo "Set it with: export SUPABASE_ANON_KEY='your-anon-key'" >&2
    exit 1
fi

# Read data from argument or stdin
DATA="${1:-$(cat -)}"

# Validate JSON
if ! echo "$DATA" | jq . > /dev/null 2>&1; then
    echo "Error: Invalid JSON input" >&2
    exit 1
fi

# Get current timestamp
TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)

# Update the dashboard_state table using anon key
RESPONSE=$(curl -s -w "\n%{http_code}" -X PATCH \
    "$SUPABASE_URL/rest/v1/dashboard_state?id=eq.main" \
    -H "apikey: $SUPABASE_ANON_KEY" \
    -H "Authorization: Bearer $SUPABASE_ANON_KEY" \
    -H "Content-Type: application/json" \
    -H "Prefer: return=minimal" \
    -d "{\"data\": $DATA, \"updated_at\": \"$TIMESTAMP\"}")

HTTP_CODE=$(echo "$RESPONSE" | tail -n1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [ "$HTTP_CODE" -ge 200 ] && [ "$HTTP_CODE" -lt 300 ]; then
    echo "✅ Dashboard updated successfully at $TIMESTAMP"
    exit 0
else
    echo "❌ Failed to update dashboard (HTTP $HTTP_CODE)" >&2
    [ -n "$BODY" ] && echo "$BODY" >&2
    exit 1
fi
```

### assets/templates/dashboard-data.json

```json
{
  "lastUpdated": "2024-01-15T12:00:00Z",
  "actionRequired": [
    {
      "title": "Review pending PR",
      "url": "https://github.com/your-org/your-repo/pull/42",
      "priority": "high"
    },
    {
      "title": "Update API documentation",
      "url": null,
      "priority": "medium"
    }
  ],
  "activeNow": [
    {
      "task": "Running automated tests",
      "model": "opus",
      "startedAt": "2024-01-15T11:45:00Z"
    }
  ],
  "products": [
    {
      "name": "Main App",
      "url": "https://your-app.example.com",
      "status": "live",
      "lastChecked": "2024-01-15T12:00:00Z"
    },
    {
      "name": "API Server",
      "url": "https://api.your-app.example.com",
      "status": "live",
      "lastChecked": "2024-01-15T12:00:00Z"
    },
    {
      "name": "Staging",
      "url": "https://staging.your-app.example.com",
      "status": "testing",
      "lastChecked": "2024-01-15T11:30:00Z"
    }
  ],
  "crons": [
    {
      "name": "Daily Report",
      "schedule": "9:00 AM daily",
      "lastRun": "2024-01-15T09:00:00Z",
      "status": "ok",
      "errors": 0,
      "lastError": null
    },
    {
      "name": "Hourly Sync",
      "schedule": "Every hour",
      "lastRun": "2024-01-15T12:00:00Z",
      "status": "ok",
      "errors": 0,
      "lastError": null
    },
    {
      "name": "Weekly Backup",
      "schedule": "Sundays 2:00 AM",
      "lastRun": "2024-01-14T02:00:00Z",
      "status": "ok",
      "errors": 0,
      "lastError": null
    },
    {
      "name": "Data Cleanup",
      "schedule": "Daily 3:00 AM",
      "lastRun": null,
      "status": "paused",
      "errors": 0,
      "lastError": null
    }
  ],
  "recentActivity": [
    {
      "time": "2024-01-15T11:30:00Z",
      "event": "✅ Deployed v2.1.0 to production"
    },
    {
      "time": "2024-01-15T10:45:00Z",
      "event": "🔄 Merged feature branch #feature-42"
    },
    {
      "time": "2024-01-15T10:00:00Z",
      "event": "📊 Generated weekly analytics report"
    },
    {
      "time": "2024-01-15T09:00:00Z",
      "event": "📧 Sent daily digest to team"
    },
    {
      "time": "2024-01-14T18:00:00Z",
      "event": "🛠️ Fixed auth bug in login flow"
    }
  ]
}
```

### assets/templates/setup-supabase.sql

```sql
-- Mission Control Dashboard — Supabase Setup
-- Run this in your Supabase SQL Editor (Dashboard → SQL Editor → New Query)
--
-- This creates a single table for storing dashboard state with:
-- - Realtime enabled for instant websocket updates
-- - RLS policies: anon can read AND update this table only
-- - No service_role key required — the anon key handles everything
--
-- Security model:
-- - The anon key can read and update ONLY this one table
-- - All other tables in your project are unaffected
-- - No DELETE allowed — the dashboard row cannot be removed via anon key
-- - Worst case: someone overwrites your dashboard status (not sensitive data)

-- 1. Create the dashboard_state table
CREATE TABLE IF NOT EXISTS dashboard_state (
    id TEXT PRIMARY KEY DEFAULT 'main',
    data JSONB NOT NULL DEFAULT '{}',
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- 2. Enable Row Level Security
ALTER TABLE dashboard_state ENABLE ROW LEVEL SECURITY;

-- 3. Allow anon to read dashboard data
CREATE POLICY "Allow public read"
    ON dashboard_state
    FOR SELECT
    USING (true);

-- 4. Allow anon to update dashboard data (for push script)
-- This is scoped to this single table only — other tables are unaffected
CREATE POLICY "Allow public update"
    ON dashboard_state
    FOR UPDATE
    USING (true)
    WITH CHECK (true);

-- 5. Allow anon to insert initial row if needed
CREATE POLICY "Allow public insert"
    ON dashboard_state
    FOR INSERT
    WITH CHECK (true);

-- NOTE: No DELETE policy — anon cannot delete rows from this table

-- 6. Enable Realtime for instant updates
ALTER PUBLICATION supabase_realtime ADD TABLE dashboard_state;

-- 7. Insert the initial row (required before first push)
INSERT INTO dashboard_state (id, data)
VALUES ('main', '{"actionRequired":[],"activeNow":[],"products":[],"crons":[],"recentActivity":[]}')
ON CONFLICT (id) DO NOTHING;

-- Done! Your dashboard_state table is ready.
--
-- Next steps:
-- 1. Copy your SUPABASE_URL from Settings → API → Project URL
-- 2. Copy your SUPABASE_ANON_KEY from Settings → API → anon public
-- 3. Update tier3-realtime.html with your URL and anon key
-- 4. Set SUPABASE_URL and SUPABASE_ANON_KEY as env vars for the push script
-- 5. No service_role key needed!
```

### assets/tier1-canvas.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mission Control</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        :root {
            --bg: #0a0a0b; --card: #1a1a1d; --border: #27272a;
            --text: #fafafa; --muted: #71717a; --secondary: #a1a1aa;
            --blue: #3b82f6; --green: #22c55e; --yellow: #eab308;
            --red: #ef4444; --orange: #f97316; --purple: #a855f7;
        }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: var(--bg); color: var(--text);
            padding: 20px; line-height: 1.5;
        }
        .header { display: flex; align-items: center; gap: 12px; margin-bottom: 24px; flex-wrap: wrap; }
        .logo { width: 36px; height: 36px; background: linear-gradient(135deg, var(--blue), var(--purple));
            border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 18px; }
        h1 { font-size: 1.25rem; font-weight: 600; }
        .updated { color: var(--muted); font-size: 0.8rem; margin-left: auto; }
        
        .alert { background: linear-gradient(135deg, rgba(239,68,68,0.15), rgba(249,115,22,0.15));
            border: 1px solid rgba(239,68,68,0.3); border-radius: 10px; padding: 16px; margin-bottom: 20px; }
        .alert h2 { font-size: 0.9rem; color: var(--orange); margin-bottom: 12px; display: flex; align-items: center; gap: 8px; }
        .alert-item { display: flex; align-items: center; gap: 10px; padding: 10px 12px;
            background: rgba(0,0,0,0.3); border-radius: 6px; margin-bottom: 6px; font-size: 0.85rem; }
        .priority { padding: 2px 6px; border-radius: 3px; font-size: 0.7rem; font-weight: 600; text-transform: uppercase; }
        .priority.high { background: var(--red); } .priority.medium { background: var(--orange); }
        .priority.low { background: var(--yellow); color: #000; }
        
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px; }
        .card { background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 16px; }
        .card h3 { font-size: 0.85rem; color: var(--secondary); margin-bottom: 12px; display: flex; align-items: center; gap: 8px; }
        
        .active { display: flex; align-items: center; gap: 10px; padding: 10px 12px;
            background: rgba(34,197,94,0.1); border-radius: 6px; margin-bottom: 6px; }
        .pulse { width: 8px; height: 8px; background: var(--green); border-radius: 50%;
            animation: pulse 1.5s infinite; }
        @keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: 0.4; } }
        .task-name { font-weight: 500; font-size: 0.9rem; }
        .task-meta { font-size: 0.75rem; color: var(--muted); }
        
        .product { display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px;
            background: rgba(255,255,255,0.05); border-radius: 6px; margin: 4px; font-size: 0.85rem; }
        .dot { width: 6px; height: 6px; border-radius: 50%; }
        .dot.live { background: var(--green); } .dot.testing { background: var(--yellow); }
        .dot.down { background: var(--red); }
        
        .cron { display: flex; justify-content: space-between; align-items: center;
            padding: 8px 0; border-bottom: 1px solid var(--border); font-size: 0.85rem; }
        .cron:last-child { border: none; }
        .cron-name { font-weight: 500; }
        .cron-status { font-size: 0.9rem; }
        .cron-errors { font-size: 0.7rem; padding: 2px 6px; background: rgba(239,68,68,0.2);
            color: var(--red); border-radius: 8px; margin-left: 8px; }
        
        .activity { font-size: 0.8rem; padding: 6px 0; border-bottom: 1px solid var(--border); }
        .activity:last-child { border: none; }
        .activity-time { color: var(--muted); font-size: 0.7rem; }
        
        .empty { color: var(--muted); font-size: 0.85rem; padding: 16px; text-align: center;
            background: rgba(255,255,255,0.03); border-radius: 6px; }
    </style>
</head>
<body>
    <div class="header">
        <div class="logo">🚀</div>
        <h1>Mission Control</h1>
        <span class="updated">Updated: {{LAST_UPDATED}}</span>
    </div>

    {{#if ACTION_REQUIRED}}
    <div class="alert">
        <h2>🚨 Action Required</h2>
        {{#each ACTION_REQUIRED}}
        <div class="alert-item">
            <span class="priority {{priority}}">{{priority}}</span>
            <span>{{title}}</span>
        </div>
        {{/each}}
    </div>
    {{/if}}

    <div class="grid">
        <div class="card">
            <h3>⚡ Active Now</h3>
            {{#if ACTIVE_NOW}}
            {{#each ACTIVE_NOW}}
            <div class="active">
                <div class="pulse"></div>
                <div>
                    <div class="task-name">{{task}}</div>
                    <div class="task-meta">{{model}} · {{duration}}</div>
                </div>
            </div>
            {{/each}}
            {{else}}
            <div class="empty">✨ All quiet — no active tasks</div>
            {{/if}}
        </div>

        <div class="card">
            <h3>📋 Recent Activity</h3>
            {{#if ACTIVITY}}
            {{#each ACTIVITY}}
            <div class="activity">
                <div class="activity-time">{{time}}</div>
                <div>{{event}}</div>
            </div>
            {{/each}}
            {{else}}
            <div class="empty">No recent activity</div>
            {{/if}}
        </div>
    </div>

    <div class="card" style="margin-top: 16px;">
        <h3>📊 Products</h3>
        {{#if PRODUCTS}}
        {{#each PRODUCTS}}
        <span class="product">
            <span class="dot {{status}}"></span>
            {{name}}
        </span>
        {{/each}}
        {{else}}
        <div class="empty">No products configured</div>
        {{/if}}
    </div>

    <div class="card" style="margin-top: 16px;">
        <h3>⏰ Cron Jobs</h3>
        {{#if CRONS}}
        {{#each CRONS}}
        <div class="cron">
            <span class="cron-name">{{name}}</span>
            <div>
                <span class="cron-status">{{statusIcon}}</span>
                {{#if errors}}<span class="cron-errors">{{errors}} errors</span>{{/if}}
            </div>
        </div>
        {{/each}}
        {{else}}
        <div class="empty">No cron jobs configured</div>
        {{/if}}
    </div>
</body>
</html>
```

### assets/tier2-github.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mission Control</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        :root {
            --bg-primary: #0a0a0b;
            --bg-secondary: #111113;
            --bg-tertiary: #18181b;
            --bg-card: #1a1a1d;
            --bg-hover: #222225;
            --border: #27272a;
            --border-light: #3f3f46;
            --text-primary: #fafafa;
            --text-secondary: #a1a1aa;
            --text-muted: #71717a;
            --accent-blue: #3b82f6;
            --accent-green: #22c55e;
            --accent-yellow: #eab308;
            --accent-red: #ef4444;
            --accent-purple: #a855f7;
            --accent-orange: #f97316;
        }
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            min-height: 100vh;
            line-height: 1.5;
        }
        #password-overlay {
            position: fixed; inset: 0;
            background: var(--bg-primary);
            display: flex; align-items: center; justify-content: center;
            z-index: 1000;
        }
        .password-box {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 40px;
            text-align: center;
            max-width: 380px;
            width: 90%;
        }
        .password-box h2 { font-size: 1.5rem; margin-bottom: 8px; }
        .password-box p { color: var(--text-secondary); font-size: 0.875rem; margin-bottom: 24px; }
        .password-box input {
            width: 100%; padding: 12px 16px;
            background: var(--bg-tertiary);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text-primary);
            font-size: 1rem;
            margin-bottom: 16px;
            text-align: center;
            letter-spacing: 4px;
        }
        .password-box input:focus { outline: none; border-color: var(--accent-blue); }
        .password-box button {
            width: 100%; padding: 12px 24px;
            background: var(--accent-blue);
            color: white; border: none;
            border-radius: 8px;
            font-size: 0.875rem;
            font-weight: 500;
            cursor: pointer;
            transition: opacity 0.2s;
        }
        .password-box button:hover { opacity: 0.9; }
        .password-error { color: var(--accent-red); font-size: 0.875rem; margin-top: 12px; display: none; }
        
        .container { max-width: 1200px; margin: 0 auto; padding: 24px; }
        header {
            display: flex; justify-content: space-between; align-items: center;
            margin-bottom: 32px; flex-wrap: wrap; gap: 16px;
        }
        .logo { display: flex; align-items: center; gap: 12px; }
        .logo-icon {
            width: 40px; height: 40px;
            background: linear-gradient(135deg, var(--accent-blue), var(--accent-purple));
            border-radius: 10px;
            display: flex; align-items: center; justify-content: center;
            font-size: 1.25rem;
        }
        .logo h1 { font-size: 1.5rem; font-weight: 600; }
        .header-status { display: flex; align-items: center; gap: 12px; }
        .connection-status {
            display: flex; align-items: center; gap: 6px;
            padding: 6px 12px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 20px;
            font-size: 0.8rem; font-weight: 500;
            color: var(--accent-yellow);
            border-color: var(--accent-yellow);
        }
        .status-dot { width: 8px; height: 8px; border-radius: 50%; background: currentColor; }
        .last-updated { color: var(--text-muted); font-size: 0.875rem; }
        .refresh-btn {
            display: inline-flex; align-items: center; gap: 6px;
            padding: 8px 14px;
            background: var(--bg-tertiary);
            border: 1px solid var(--border);
            border-radius: 20px;
            color: var(--text-secondary);
            font-size: 0.8rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.2s;
        }
        .refresh-btn:hover { background: var(--bg-hover); border-color: var(--border-light); color: var(--text-primary); }
        .refresh-btn:active { transform: scale(0.97); }
        .refresh-btn.loading { pointer-events: none; opacity: 0.6; }
        .refresh-btn .spinner { display: none; animation: spin 1s linear infinite; }
        .refresh-btn.loading .spinner { display: inline; }
        .refresh-btn.loading .icon { display: none; }
        @keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
        
        .alert-banner {
            background: linear-gradient(135deg, rgba(239,68,68,0.15), rgba(249,115,22,0.15));
            border: 1px solid rgba(239,68,68,0.3);
            border-radius: 12px;
            padding: 20px 24px;
            margin-bottom: 24px;
        }
        .alert-banner.empty { display: none; }
        .alert-header { display: flex; align-items: center; gap: 10px; margin-bottom: 16px; }
        .alert-header h2 { font-size: 1rem; font-weight: 600; color: var(--accent-orange); }
        .alert-items { display: flex; flex-direction: column; gap: 12px; }
        .alert-item {
            display: flex; align-items: center; justify-content: space-between; gap: 16px;
            padding: 12px 16px;
            background: rgba(0,0,0,0.3);
            border-radius: 8px;
        }
        .alert-item-content { display: flex; align-items: center; gap: 12px; }
        .priority {
            padding: 4px 8px; border-radius: 4px;
            font-size: 0.75rem; font-weight: 500; text-transform: uppercase;
        }
        .priority.high { background: var(--accent-red); color: white; }
        .priority.medium { background: var(--accent-orange); color: white; }
        .priority.low { background: var(--accent-yellow); color: black; }
        .alert-item a { color: var(--accent-blue); font-size: 0.875rem; text-decoration: none; }
        .alert-item a:hover { text-decoration: underline; }
        
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 24px; margin-bottom: 24px; }
        @media (max-width: 768px) { .grid { grid-template-columns: 1fr; } }
        
        .card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 24px;
        }
        .card-header { display: flex; align-items: center; gap: 10px; margin-bottom: 20px; }
        .card-header h2 { font-size: 1rem; font-weight: 600; color: var(--text-secondary); }
        .card-header .icon { font-size: 1.125rem; }
        
        .active-task {
            display: flex; align-items: center; gap: 12px;
            padding: 14px 16px;
            background: var(--bg-tertiary);
            border-radius: 8px;
            margin-bottom: 8px;
        }
        .active-task:last-child { margin-bottom: 0; }
        .active-indicator {
            width: 10px; height: 10px;
            background: var(--accent-green);
            border-radius: 50%;
            animation: pulse 1.5s infinite;
        }
        @keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: 0.5; } }
        .active-task-info { flex: 1; }
        .active-task-name { font-weight: 500; margin-bottom: 2px; }
        .active-task-meta { font-size: 0.75rem; color: var(--text-muted); }
        .empty-state {
            color: var(--text-muted); font-size: 0.875rem;
            padding: 20px; text-align: center;
            background: var(--bg-tertiary);
            border-radius: 8px;
        }
        
        .product-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 12px; }
        .product-card {
            background: var(--bg-tertiary);
            border-radius: 10px;
            padding: 16px;
            text-decoration: none;
            color: inherit;
            transition: all 0.2s;
            border: 1px solid transparent;
        }
        .product-card:hover { background: var(--bg-hover); border-color: var(--border-light); }
        .product-name { font-weight: 600; margin-bottom: 8px; font-size: 0.95rem; }
        .product-status {
            display: inline-flex; align-items: center; gap: 6px;
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.75rem; font-weight: 500;
            margin-bottom: 8px;
        }
        .product-status.live { background: rgba(34,197,94,0.15); color: var(--accent-green); }
        .product-status.testing { background: rgba(234,179,8,0.15); color: var(--accent-yellow); }
        .product-status.down { background: rgba(239,68,68,0.15); color: var(--accent-red); }
        .product-status .dot { width: 6px; height: 6px; border-radius: 50%; background: currentColor; }
        .product-checked { font-size: 0.75rem; color: var(--text-muted); }
        
        .cron-table { width: 100%; }
        .cron-row {
            display: grid;
            grid-template-columns: 1fr auto auto auto;
            gap: 12px;
            padding: 12px;
            border-radius: 8px;
            align-items: center;
            cursor: pointer;
            transition: background 0.2s;
        }
        .cron-row:hover { background: var(--bg-tertiary); }
        .cron-row.has-error { background: rgba(239,68,68,0.08); }
        .cron-name { font-weight: 500; font-size: 0.875rem; }
        .cron-schedule { font-size: 0.75rem; color: var(--text-muted); }
        .cron-status { font-size: 1rem; }
        .cron-errors {
            font-size: 0.75rem;
            padding: 2px 8px;
            border-radius: 10px;
            background: rgba(239,68,68,0.2);
            color: var(--accent-red);
        }
        .cron-error-detail {
            display: none;
            grid-column: 1 / -1;
            padding: 12px;
            background: rgba(239,68,68,0.1);
            border-radius: 6px;
            font-size: 0.8rem;
            color: var(--accent-red);
            margin-top: 8px;
        }
        .cron-row.expanded .cron-error-detail { display: block; }
        
        .activity-list { display: flex; flex-direction: column; gap: 2px; }
        .activity-item {
            display: flex; gap: 12px;
            padding: 10px 12px;
            border-radius: 6px;
            transition: background 0.2s;
        }
        .activity-item:hover { background: var(--bg-tertiary); }
        .activity-time { font-size: 0.75rem; color: var(--text-muted); min-width: 60px; }
        .activity-event { font-size: 0.875rem; color: var(--text-secondary); }
        
        .stats-row { display: flex; gap: 16px; margin-bottom: 24px; flex-wrap: wrap; }
        .stat-pill {
            display: flex; align-items: center; gap: 8px;
            padding: 8px 16px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 20px;
            font-size: 0.875rem;
        }
        .stat-pill .num { font-weight: 600; }
        .stat-pill .label { color: var(--text-muted); }
        
        @media (max-width: 600px) {
            .container { padding: 16px; }
            .card { padding: 20px; }
            .cron-row { grid-template-columns: 1fr auto; }
            .cron-schedule { display: none; }
            .header-status { flex-direction: column; align-items: flex-end; gap: 8px; }
        }
        
        @keyframes flash-update { 0% { background-color: rgba(34,197,94,0.2); } 100% { background-color: transparent; } }
        .flash-update { animation: flash-update 1s ease-out; }
    </style>
</head>
<body>
    <!-- Password Protection -->
    <div id="password-overlay">
        <div class="password-box">
            <h2>🔐 Mission Control</h2>
            <p>Enter your PIN to access the dashboard</p>
            <input type="password" id="pin-input" placeholder="••••••" maxlength="20" autofocus aria-label="PIN input">
            <button onclick="checkPassword()">Access Dashboard</button>
            <p class="password-error" id="password-error">Incorrect PIN. Try again.</p>
        </div>
    </div>

    <!-- Main Content -->
    <div class="container" id="main-content" style="display: none;">
        <header>
            <div class="logo">
                <div class="logo-icon">🚀</div>
                <h1>Mission Control</h1>
            </div>
            <div class="header-status">
                <button class="refresh-btn" onclick="forceUpdate()" id="refresh-btn" aria-label="Force update">
                    <span class="icon">🔄</span>
                    <span class="spinner">⟳</span>
                    Update
                </button>
                <div class="connection-status">
                    <span class="status-dot"></span>
                    <span>Polling</span>
                </div>
                <div class="last-updated" id="last-updated-text">Loading...</div>
            </div>
        </header>

        <div class="alert-banner" id="action-required">
            <div class="alert-header">
                <span>🚨</span>
                <h2>Action Required</h2>
            </div>
            <div class="alert-items" id="action-items"></div>
        </div>

        <div class="stats-row" id="stats-row"></div>

        <div class="grid">
            <div class="card">
                <div class="card-header">
                    <span class="icon">⚡</span>
                    <h2>Active Now</h2>
                </div>
                <div id="active-tasks"></div>
            </div>
            <div class="card">
                <div class="card-header">
                    <span class="icon">📋</span>
                    <h2>Recent Activity</h2>
                </div>
                <div class="activity-list" id="activity-list"></div>
            </div>
        </div>

        <div class="card" style="margin-bottom: 24px;">
            <div class="card-header">
                <span class="icon">📊</span>
                <h2>Products</h2>
            </div>
            <div class="product-grid" id="products-grid"></div>
        </div>

        <div class="card">
            <div class="card-header">
                <span class="icon">⏰</span>
                <h2>Cron Jobs</h2>
            </div>
            <div class="cron-table" id="cron-table"></div>
        </div>
    </div>

    <script>
        // ============================================
        // CONFIGURATION — Edit these values
        // ============================================
        const CONFIG = {
            PIN: 'YOUR_PIN_HERE',  // Change this!
            DATA_URL: './data/dashboard-data.json',  // Path to your JSON file
            REFRESH_INTERVAL: 30000  // 30 seconds
        };
        // ============================================

        let lastUpdateTime = null;
        let updateTickerInterval;

        function checkPassword() {
            const input = document.getElementById('pin-input').value;
            if (input === CONFIG.PIN) {
                document.getElementById('password-overlay').style.display = 'none';
                document.getElementById('main-content').style.display = 'block';
                sessionStorage.setItem('mc_authenticated', 'true');
                initDashboard();
            } else {
                document.getElementById('password-error').style.display = 'block';
                document.getElementById('pin-input').value = '';
                document.getElementById('pin-input').focus();
            }
        }

        document.getElementById('pin-input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') checkPassword();
        });

        if (sessionStorage.getItem('mc_authenticated') === 'true') {
            document.getElementById('password-overlay').style.display = 'none';
            document.getElementById('main-content').style.display = 'block';
            initDashboard();
        }

        function updateLastUpdatedTicker() {
            if (!lastUpdateTime) return;
            const now = new Date();
            const diffSecs = Math.floor((now - lastUpdateTime) / 1000);
            let text;
            if (diffSecs < 5) text = 'Just now';
            else if (diffSecs < 60) text = `${diffSecs}s ago`;
            else if (diffSecs < 3600) text = `${Math.floor(diffSecs / 60)}m ago`;
            else text = `${Math.floor(diffSecs / 3600)}h ago`;
            document.getElementById('last-updated-text').textContent = `Updated ${text}`;
        }

        async function fetchData() {
            try {
                const cacheBuster = `?_=${Date.now()}`;
                const response = await fetch(CONFIG.DATA_URL + cacheBuster);
                if (!response.ok) throw new Error('Failed to fetch');
                const data = await response.json();
                lastUpdateTime = new Date(data.lastUpdated || Date.now());
                renderDashboard(data);
                document.getElementById('main-content').classList.add('flash-update');
                setTimeout(() => document.getElementById('main-content').classList.remove('flash-update'), 1000);
                return true;
            } catch (err) {
                console.error('Failed to fetch dashboard data:', err);
                return false;
            }
        }

        async function forceUpdate() {
            const btn = document.getElementById('refresh-btn');
            btn.classList.add('loading');
            await fetchData();
            setTimeout(() => btn.classList.remove('loading'), 500);
        }

        function initDashboard() {
            fetchData();
            updateLastUpdatedTicker();
            updateTickerInterval = setInterval(updateLastUpdatedTicker, 1000);
            setInterval(fetchData, CONFIG.REFRESH_INTERVAL);
        }

        function renderDashboard(data) {
            const now = new Date();

            // Action Required
            const actionBanner = document.getElementById('action-required');
            const actionItems = document.getElementById('action-items');
            if (data.actionRequired && data.actionRequired.length > 0) {
                actionBanner.classList.remove('empty');
                actionItems.innerHTML = data.actionRequired.map(item => `
                    <div class="alert-item">
                        <div class="alert-item-content">
                            <span class="priority ${item.priority}">${item.priority}</span>
                            <span>${escapeHtml(item.title)}</span>
                        </div>
                        ${item.url ? `<a href="${escapeHtml(item.url)}" target="_blank" rel="noopener">Open →</a>` : ''}
                    </div>
                `).join('');
            } else {
                actionBanner.classList.add('empty');
            }

            // Stats Row
            const statsRow = document.getElementById('stats-row');
            const enabledCrons = data.crons?.filter(c => c.status !== 'paused').length || 0;
            const pausedCrons = data.crons?.filter(c => c.status === 'paused').length || 0;
            const errorCrons = data.crons?.filter(c => c.errors > 0).length || 0;
            statsRow.innerHTML = `
                <div class="stat-pill"><span class="num">${data.products?.length || 0}</span><span class="label">Products</span></div>
                <div class="stat-pill"><span class="num">${enabledCrons}</span><span class="label">Active Crons</span></div>
                <div class="stat-pill"><span class="num">${pausedCrons}</span><span class="label">Paused</span></div>
                ${errorCrons > 0 ? `<div class="stat-pill" style="border-color:var(--accent-red);"><span class="num" style="color:var(--accent-red);">${errorCrons}</span><span class="label">Errors</span></div>` : ''}
            `;

            // Active Now
            const activeTasks = document.getElementById('active-tasks');
            if (data.activeNow && data.activeNow.length > 0) {
                activeTasks.innerHTML = data.activeNow.map(task => {
                    const started = new Date(task.startedAt);
                    const mins = Math.floor((now - started) / 60000);
                    return `
                        <div class="active-task">
                            <div class="active-indicator"></div>
                            <div class="active-task-info">
                                <div class="active-task-name">${escapeHtml(task.task)}</div>
                                <div class="active-task-meta">${escapeHtml(task.model || '')} · ${mins}m</div>
                            </div>
                        </div>
                    `;
                }).join('');
            } else {
                activeTasks.innerHTML = '<div class="empty-state">✨ All quiet — no active tasks</div>';
            }

            // Products
            const productsGrid = document.getElementById('products-grid');
            if (data.products && data.products.length > 0) {
                productsGrid.innerHTML = data.products.map(product => `
                    <a href="${escapeHtml(product.url)}" target="_blank" rel="noopener" class="product-card">
                        <div class="product-name">${escapeHtml(product.name)}</div>
                        <div class="product-status ${product.status}">
                            <span class="dot"></span>
                            ${product.status.charAt(0).toUpperCase() + product.status.slice(1)}
                        </div>
                        <div class="product-checked">Checked ${formatTime(product.lastChecked)}</div>
                    </a>
                `).join('');
            } else {
                productsGrid.innerHTML = '<div class="empty-state">No products configured</div>';
            }

            // Cron Jobs
            const cronTable = document.getElementById('cron-table');
            if (data.crons && data.crons.length > 0) {
                const sortedCrons = [...data.crons].sort((a, b) => {
                    if (a.errors > 0 && b.errors === 0) return -1;
                    if (b.errors > 0 && a.errors === 0) return 1;
                    if (a.status === 'paused' && b.status !== 'paused') return 1;
                    if (b.status === 'paused' && a.status !== 'paused') return -1;
                    return 0;
                });
                cronTable.innerHTML = sortedCrons.map(cron => {
                    const statusIcon = cron.status === 'ok' ? '✅' : cron.status === 'error' ? '❌' : cron.status === 'paused' ? '⏸️' : '⚪';
                    return `
                        <div class="cron-row ${cron.errors > 0 ? 'has-error' : ''}" onclick="this.classList.toggle('expanded')">
                            <div>
                                <div class="cron-name">${escapeHtml(cron.name)}</div>
                                <div class="cron-schedule">${escapeHtml(cron.schedule)}</div>
                            </div>
                            <div class="cron-status">${statusIcon}</div>
                            ${cron.errors > 0 ? `<div class="cron-errors">${cron.errors} errors</div>` : ''}
                            ${cron.lastError ? `<div class="cron-error-detail">${escapeHtml(cron.lastError)}</div>` : ''}
                        </div>
                    `;
                }).join('');
            } else {
                cronTable.innerHTML = '<div class="empty-state">No cron jobs configured</div>';
            }

            // Recent Activity
            const activityList = document.getElementById('activity-list');
            if (data.recentActivity && data.recentActivity.length > 0) {
                activityList.innerHTML = data.recentActivity.slice(0, 10).map(activity => {
                    const time = new Date(activity.time);
                    const hours = time.getHours().toString().padStart(2, '0');
                    const mins = time.getMinutes().toString().padStart(2, '0');
                    return `
                        <div class="activity-item">
                            <div class="activity-time">${hours}:${mins}</div>
                            <div class="activity-event">${escapeHtml(activity.event)}</div>
                        </div>
                    `;
                }).join('');
            } else {
                activityList.innerHTML = '<div class="empty-state">No recent activity</div>';
            }
        }

        function formatTime(isoString) {
            if (!isoString) return 'never';
            const date = new Date(isoString);
            const now = new Date();
            const diffMins = Math.floor((now - date) / 60000);
            if (diffMins < 1) return 'just now';
            if (diffMins < 60) return `${diffMins}m ago`;
            if (diffMins < 1440) return `${Math.floor(diffMins / 60)}h ago`;
            return date.toLocaleDateString();
        }

        function escapeHtml(str) {
            if (!str) return '';
            const div = document.createElement('div');
            div.textContent = str;
            return div.innerHTML;
        }
    </script>
</body>
</html>
```

### assets/tier3-realtime.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mission Control</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js"></script>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        :root {
            --bg-primary: #0a0a0b;
            --bg-secondary: #111113;
            --bg-tertiary: #18181b;
            --bg-card: #1a1a1d;
            --bg-hover: #222225;
            --border: #27272a;
            --border-light: #3f3f46;
            --text-primary: #fafafa;
            --text-secondary: #a1a1aa;
            --text-muted: #71717a;
            --accent-blue: #3b82f6;
            --accent-green: #22c55e;
            --accent-yellow: #eab308;
            --accent-red: #ef4444;
            --accent-purple: #a855f7;
            --accent-orange: #f97316;
        }
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            min-height: 100vh;
            line-height: 1.5;
        }
        #password-overlay {
            position: fixed; inset: 0;
            background: var(--bg-primary);
            display: flex; align-items: center; justify-content: center;
            z-index: 1000;
        }
        .password-box {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 40px;
            text-align: center;
            max-width: 380px;
            width: 90%;
        }
        .password-box h2 { font-size: 1.5rem; margin-bottom: 8px; }
        .password-box p { color: var(--text-secondary); font-size: 0.875rem; margin-bottom: 24px; }
        .password-box input {
            width: 100%; padding: 12px 16px;
            background: var(--bg-tertiary);
            border: 1px solid var(--border);
            border-radius: 8px;
            color: var(--text-primary);
            font-size: 1rem;
            margin-bottom: 16px;
            text-align: center;
            letter-spacing: 4px;
        }
        .password-box input:focus { outline: none; border-color: var(--accent-blue); }
        .password-box button {
            width: 100%; padding: 12px 24px;
            background: var(--accent-blue);
            color: white; border: none;
            border-radius: 8px;
            font-size: 0.875rem;
            font-weight: 500;
            cursor: pointer;
            transition: opacity 0.2s;
        }
        .password-box button:hover { opacity: 0.9; }
        .password-error { color: var(--accent-red); font-size: 0.875rem; margin-top: 12px; display: none; }
        
        .container { max-width: 1200px; margin: 0 auto; padding: 24px; }
        header {
            display: flex; justify-content: space-between; align-items: center;
            margin-bottom: 32px; flex-wrap: wrap; gap: 16px;
        }
        .logo { display: flex; align-items: center; gap: 12px; }
        .logo-icon {
            width: 40px; height: 40px;
            background: linear-gradient(135deg, var(--accent-blue), var(--accent-purple));
            border-radius: 10px;
            display: flex; align-items: center; justify-content: center;
            font-size: 1.25rem;
        }
        .logo h1 { font-size: 1.5rem; font-weight: 600; }
        .header-status { display: flex; align-items: center; gap: 12px; }
        .connection-status {
            display: flex; align-items: center; gap: 6px;
            padding: 6px 12px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 20px;
            font-size: 0.8rem; font-weight: 500;
        }
        .connection-status.live { border-color: var(--accent-green); color: var(--accent-green); }
        .connection-status.disconnected { border-color: var(--accent-red); color: var(--accent-red); }
        .connection-status.connecting { border-color: var(--accent-yellow); color: var(--accent-yellow); }
        .status-dot { width: 8px; height: 8px; border-radius: 50%; background: currentColor; }
        .connection-status.live .status-dot { animation: pulse 2s infinite; }
        .last-updated { color: var(--text-muted); font-size: 0.875rem; }
        .refresh-btn {
            display: inline-flex; align-items: center; gap: 6px;
            padding: 8px 14px;
            background: var(--bg-tertiary);
            border: 1px solid var(--border);
            border-radius: 20px;
            color: var(--text-secondary);
            font-size: 0.8rem;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.2s;
        }
        .refresh-btn:hover { background: var(--bg-hover); border-color: var(--border-light); color: var(--text-primary); }
        .refresh-btn:active { transform: scale(0.97); }
        .refresh-btn.loading { pointer-events: none; opacity: 0.6; }
        .refresh-btn .spinner { display: none; animation: spin 1s linear infinite; }
        .refresh-btn.loading .spinner { display: inline; }
        .refresh-btn.loading .icon { display: none; }
        @keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
        @keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: 0.5; } }
        
        .alert-banner {
            background: linear-gradient(135deg, rgba(239,68,68,0.15), rgba(249,115,22,0.15));
            border: 1px solid rgba(239,68,68,0.3);
            border-radius: 12px;
            padding: 20px 24px;
            margin-bottom: 24px;
        }
        .alert-banner.empty { display: none; }
        .alert-header { display: flex; align-items: center; gap: 10px; margin-bottom: 16px; }
        .alert-header h2 { font-size: 1rem; font-weight: 600; color: var(--accent-orange); }
        .alert-items { display: flex; flex-direction: column; gap: 12px; }
        .alert-item {
            display: flex; align-items: center; justify-content: space-between; gap: 16px;
            padding: 12px 16px;
            background: rgba(0,0,0,0.3);
            border-radius: 8px;
        }
        .alert-item-content { display: flex; align-items: center; gap: 12px; }
        .priority {
            padding: 4px 8px; border-radius: 4px;
            font-size: 0.75rem; font-weight: 500; text-transform: uppercase;
        }
        .priority.high { background: var(--accent-red); color: white; }
        .priority.medium { background: var(--accent-orange); color: white; }
        .priority.low { background: var(--accent-yellow); color: black; }
        .alert-item a { color: var(--accent-blue); font-size: 0.875rem; text-decoration: none; }
        .alert-item a:hover { text-decoration: underline; }
        
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 24px; margin-bottom: 24px; }
        @media (max-width: 768px) { .grid { grid-template-columns: 1fr; } }
        
        .card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 24px;
        }
        .card-header { display: flex; align-items: center; gap: 10px; margin-bottom: 20px; }
        .card-header h2 { font-size: 1rem; font-weight: 600; color: var(--text-secondary); }
        .card-header .icon { font-size: 1.125rem; }
        
        .active-task {
            display: flex; align-items: center; gap: 12px;
            padding: 14px 16px;
            background: var(--bg-tertiary);
            border-radius: 8px;
            margin-bottom: 8px;
        }
        .active-task:last-child { margin-bottom: 0; }
        .active-indicator {
            width: 10px; height: 10px;
            background: var(--accent-green);
            border-radius: 50%;
            animation: pulse 1.5s infinite;
        }
        .active-task-info { flex: 1; }
        .active-task-name { font-weight: 500; margin-bottom: 2px; }
        .active-task-meta { font-size: 0.75rem; color: var(--text-muted); }
        .empty-state {
            color: var(--text-muted); font-size: 0.875rem;
            padding: 20px; text-align: center;
            background: var(--bg-tertiary);
            border-radius: 8px;
        }
        
        .product-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 12px; }
        .product-card {
            background: var(--bg-tertiary);
            border-radius: 10px;
            padding: 16px;
            text-decoration: none;
            color: inherit;
            transition: all 0.2s;
            border: 1px solid transparent;
        }
        .product-card:hover { background: var(--bg-hover); border-color: var(--border-light); }
        .product-name { font-weight: 600; margin-bottom: 8px; font-size: 0.95rem; }
        .product-status {
            display: inline-flex; align-items: center; gap: 6px;
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 0.75rem; font-weight: 500;
            margin-bottom: 8px;
        }
        .product-status.live { background: rgba(34,197,94,0.15); color: var(--accent-green); }
        .product-status.testing { background: rgba(234,179,8,0.15); color: var(--accent-yellow); }
        .product-status.down { background: rgba(239,68,68,0.15); color: var(--accent-red); }
        .product-status .dot { width: 6px; height: 6px; border-radius: 50%; background: currentColor; }
        .product-checked { font-size: 0.75rem; color: var(--text-muted); }
        
        .cron-table { width: 100%; }
        .cron-row {
            display: grid;
            grid-template-columns: 1fr auto auto auto;
            gap: 12px;
            padding: 12px;
            border-radius: 8px;
            align-items: center;
            cursor: pointer;
            transition: background 0.2s;
        }
        .cron-row:hover { background: var(--bg-tertiary); }
        .cron-row.has-error { background: rgba(239,68,68,0.08); }
        .cron-name { font-weight: 500; font-size: 0.875rem; }
        .cron-schedule { font-size: 0.75rem; color: var(--text-muted); }
        .cron-status { font-size: 1rem; }
        .cron-errors {
            font-size: 0.75rem;
            padding: 2px 8px;
            border-radius: 10px;
            background: rgba(239,68,68,0.2);
            color: var(--accent-red);
        }
        .cron-error-detail {
            display: none;
            grid-column: 1 / -1;
            padding: 12px;
            background: rgba(239,68,68,0.1);
            border-radius: 6px;
            font-size: 0.8rem;
            color: var(--accent-red);
            margin-top: 8px;
        }
        .cron-row.expanded .cron-error-detail { display: block; }
        
        .activity-list { display: flex; flex-direction: column; gap: 2px; }
        .activity-item {
            display: flex; gap: 12px;
            padding: 10px 12px;
            border-radius: 6px;
            transition: background 0.2s;
        }
        .activity-item:hover { background: var(--bg-tertiary); }
        .activity-time { font-size: 0.75rem; color: var(--text-muted); min-width: 60px; }
        .activity-event { font-size: 0.875rem; color: var(--text-secondary); }
        
        .stats-row { display: flex; gap: 16px; margin-bottom: 24px; flex-wrap: wrap; }
        .stat-pill {
            display: flex; align-items: center; gap: 8px;
            padding: 8px 16px;
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 20px;
            font-size: 0.875rem;
        }
        .stat-pill .num { font-weight: 600; }
        .stat-pill .label { color: var(--text-muted); }
        
        @media (max-width: 600px) {
            .container { padding: 16px; }
            .card { padding: 20px; }
            .cron-row { grid-template-columns: 1fr auto; }
            .cron-schedule { display: none; }
            .header-status { flex-direction: column; align-items: flex-end; gap: 8px; }
        }
        
        @keyframes flash-update { 0% { background-color: rgba(34,197,94,0.2); } 100% { background-color: transparent; } }
        .flash-update { animation: flash-update 1s ease-out; }
    </style>
</head>
<body>
    <!-- Password Protection -->
    <div id="password-overlay">
        <div class="password-box">
            <h2>🔐 Mission Control</h2>
            <p>Enter your PIN to access the dashboard</p>
            <input type="password" id="pin-input" placeholder="••••••" maxlength="20" autofocus aria-label="PIN input">
            <button onclick="checkPassword()">Access Dashboard</button>
            <p class="password-error" id="password-error">Incorrect PIN. Try again.</p>
        </div>
    </div>

    <!-- Main Content -->
    <div class="container" id="main-content" style="display: none;">
        <header>
            <div class="logo">
                <div class="logo-icon">🚀</div>
                <h1>Mission Control</h1>
            </div>
            <div class="header-status">
                <button class="refresh-btn" onclick="forceUpdate()" id="refresh-btn" aria-label="Force update">
                    <span class="icon">🔄</span>
                    <span class="spinner">⟳</span>
                    Update
                </button>
                <div class="connection-status connecting" id="connection-status">
                    <span class="status-dot"></span>
                    <span id="connection-text">Connecting...</span>
                </div>
                <div class="last-updated" id="last-updated-text">Loading...</div>
            </div>
        </header>

        <div class="alert-banner" id="action-required">
            <div class="alert-header">
                <span>🚨</span>
                <h2>Action Required</h2>
            </div>
            <div class="alert-items" id="action-items"></div>
        </div>

        <div class="stats-row" id="stats-row"></div>

        <div class="grid">
            <div class="card">
                <div class="card-header">
                    <span class="icon">⚡</span>
                    <h2>Active Now</h2>
                </div>
                <div id="active-tasks"></div>
            </div>
            <div class="card">
                <div class="card-header">
                    <span class="icon">📋</span>
                    <h2>Recent Activity</h2>
                </div>
                <div class="activity-list" id="activity-list"></div>
            </div>
        </div>

        <div class="card" style="margin-bottom: 24px;">
            <div class="card-header">
                <span class="icon">📊</span>
                <h2>Products</h2>
            </div>
            <div class="product-grid" id="products-grid"></div>
        </div>

        <div class="card">
            <div class="card-header">
                <span class="icon">⏰</span>
                <h2>Cron Jobs</h2>
            </div>
            <div class="cron-table" id="cron-table"></div>
        </div>
    </div>

    <script>
        // ============================================
        // CONFIGURATION — Edit these values
        // ============================================
        const CONFIG = {
            PIN: 'YOUR_PIN_HERE',  // Change this!
            SUPABASE_URL: 'YOUR_SUPABASE_URL',  // e.g., https://abc123.supabase.co
            SUPABASE_ANON_KEY: 'YOUR_SUPABASE_ANON_KEY'  // anon key (safe for client)
        };
        // ============================================

        let sbClient;
        let channel;
        let lastUpdateTime = null;
        let updateTickerInterval;

        function checkPassword() {
            const input = document.getElementById('pin-input').value;
            if (input === CONFIG.PIN) {
                document.getElementById('password-overlay').style.display = 'none';
                document.getElementById('main-content').style.display = 'block';
                sessionStorage.setItem('mc_authenticated', 'true');
                initSupabase();
            } else {
                document.getElementById('password-error').style.display = 'block';
                document.getElementById('pin-input').value = '';
                document.getElementById('pin-input').focus();
            }
        }

        document.getElementById('pin-input').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') checkPassword();
        });

        if (sessionStorage.getItem('mc_authenticated') === 'true') {
            document.getElementById('password-overlay').style.display = 'none';
            document.getElementById('main-content').style.display = 'block';
            initSupabase();
        }

        function setConnectionStatus(status) {
            const el = document.getElementById('connection-status');
            const textEl = document.getElementById('connection-text');
            el.classList.remove('live', 'disconnected', 'connecting');
            if (status === 'live') { el.classList.add('live'); textEl.textContent = 'Live'; }
            else if (status === 'disconnected') { el.classList.add('disconnected'); textEl.textContent = 'Disconnected'; }
            else { el.classList.add('connecting'); textEl.textContent = 'Connecting...'; }
        }

        function updateLastUpdatedTicker() {
            if (!lastUpdateTime) return;
            const now = new Date();
            const diffSecs = Math.floor((now - lastUpdateTime) / 1000);
            let text;
            if (diffSecs < 5) text = 'Just now';
            else if (diffSecs < 60) text = `${diffSecs}s ago`;
            else if (diffSecs < 3600) text = `${Math.floor(diffSecs / 60)}m ago`;
            else text = `${Math.floor(diffSecs / 3600)}h ago`;
            document.getElementById('last-updated-text').textContent = `Updated ${text}`;
        }

        async function fetchFromSupabase() {
            const { data, error } = await sbClient
                .from('dashboard_state')
                .select('data, updated_at')
                .eq('id', 'main')
                .single();

            if (error) {
                console.error('Failed to fetch data:', error);
                return null;
            }

            if (data) {
                lastUpdateTime = new Date(data.updated_at);
                renderDashboard(data.data);
                document.getElementById('main-content').classList.add('flash-update');
                setTimeout(() => document.getElementById('main-content').classList.remove('flash-update'), 1000);
            }
            return data;
        }

        async function forceUpdate() {
            const btn = document.getElementById('refresh-btn');
            btn.classList.add('loading');
            await fetchFromSupabase();
            setTimeout(() => btn.classList.remove('loading'), 500);
        }

        async function initSupabase() {
            setConnectionStatus('connecting');
            sbClient = window.supabase.createClient(CONFIG.SUPABASE_URL, CONFIG.SUPABASE_ANON_KEY);

            await fetchFromSupabase();

            updateLastUpdatedTicker();
            updateTickerInterval = setInterval(updateLastUpdatedTicker, 1000);

            channel = sbClient
                .channel('dashboard-realtime')
                .on('postgres_changes',
                    { event: 'UPDATE', schema: 'public', table: 'dashboard_state', filter: 'id=eq.main' },
                    (payload) => {
                        console.log('Realtime update received:', payload);
                        lastUpdateTime = new Date(payload.new.updated_at);
                        renderDashboard(payload.new.data);
                        document.getElementById('main-content').classList.add('flash-update');
                        setTimeout(() => document.getElementById('main-content').classList.remove('flash-update'), 1000);
                    }
                )
                .subscribe((status) => {
                    console.log('Realtime subscription status:', status);
                    if (status === 'SUBSCRIBED') setConnectionStatus('live');
                    else if (status === 'CLOSED' || status === 'CHANNEL_ERROR') {
                        setConnectionStatus('disconnected');
                        setTimeout(() => { console.log('Attempting to reconnect...'); channel.subscribe(); }, 5000);
                    }
                });
        }

        function renderDashboard(data) {
            const now = new Date();

            // Action Required
            const actionBanner = document.getElementById('action-required');
            const actionItems = document.getElementById('action-items');
            if (data.actionRequired && data.actionRequired.length > 0) {
                actionBanner.classList.remove('empty');
                actionItems.innerHTML = data.actionRequired.map(item => `
                    <div class="alert-item">
                        <div class="alert-item-content">
                            <span class="priority ${item.priority}">${item.priority}</span>
                            <span>${escapeHtml(item.title)}</span>
                        </div>
                        ${item.url ? `<a href="${escapeHtml(item.url)}" target="_blank" rel="noopener">Open →</a>` : ''}
                    </div>
                `).join('');
            } else {
                actionBanner.classList.add('empty');
            }

            // Stats Row
            const statsRow = document.getElementById('stats-row');
            const enabledCrons = data.crons?.filter(c => c.status !== 'paused').length || 0;
            const pausedCrons = data.crons?.filter(c => c.status === 'paused').length || 0;
            const errorCrons = data.crons?.filter(c => c.errors > 0).length || 0;
            statsRow.innerHTML = `
                <div class="stat-pill"><span class="num">${data.products?.length || 0}</span><span class="label">Products</span></div>
                <div class="stat-pill"><span class="num">${enabledCrons}</span><span class="label">Active Crons</span></div>
                <div class="stat-pill"><span class="num">${pausedCrons}</span><span class="label">Paused</span></div>
                ${errorCrons > 0 ? `<div class="stat-pill" style="border-color:var(--accent-red);"><span class="num" style="color:var(--accent-red);">${errorCrons}</span><span class="label">Errors</span></div>` : ''}
            `;

            // Active Now
            const activeTasks = document.getElementById('active-tasks');
            if (data.activeNow && data.activeNow.length > 0) {
                activeTasks.innerHTML = data.activeNow.map(task => {
                    const started = new Date(task.startedAt);
                    const mins = Math.floor((now - started) / 60000);
                    return `
                        <div class="active-task">
                            <div class="active-indicator"></div>
                            <div class="active-task-info">
                                <div class="active-task-name">${escapeHtml(task.task)}</div>
                                <div class="active-task-meta">${escapeHtml(task.model || '')} · ${mins}m</div>
                            </div>
                        </div>
                    `;
                }).join('');
            } else {
                activeTasks.innerHTML = '<div class="empty-state">✨ All quiet — no active tasks</div>';
            }

            // Products
            const productsGrid = document.getElementById('products-grid');
            if (data.products && data.products.length > 0) {
                productsGrid.innerHTML = data.products.map(product => `
                    <a href="${escapeHtml(product.url)}" target="_blank" rel="noopener" class="product-card">
                        <div class="product-name">${escapeHtml(product.name)}</div>
                        <div class="product-status ${product.status}">
                            <span class="dot"></span>
                            ${product.status.charAt(0).toUpperCase() + product.status.slice(1)}
                        </div>
                        <div class="product-checked">Checked ${formatTime(product.lastChecked)}</div>
                    </a>
                `).join('');
            } else {
                productsGrid.innerHTML = '<div class="empty-state">No products configured</div>';
            }

            // Cron Jobs
            const cronTable = document.getElementById('cron-table');
            if (data.crons && data.crons.length > 0) {
                const sortedCrons = [...data.crons].sort((a, b) => {
                    if (a.errors > 0 && b.errors === 0) return -1;
                    if (b.errors > 0 && a.errors === 0) return 1;
                    if (a.status === 'paused' && b.status !== 'paused') return 1;
                    if (b.status === 'paused' && a.status !== 'paused') return -1;
                    return 0;
                });
                cronTable.innerHTML = sortedCrons.map(cron => {
                    const statusIcon = cron.status === 'ok' ? '✅' : cron.status === 'error' ? '❌' : cron.status === 'paused' ? '⏸️' : '⚪';
                    return `
                        <div class="cron-row ${cron.errors > 0 ? 'has-error' : ''}" onclick="this.classList.toggle('expanded')">
                            <div>
                                <div class="cron-name">${escapeHtml(cron.name)}</div>
                                <div class="cron-schedule">${escapeHtml(cron.schedule)}</div>
                            </div>
                            <div class="cron-status">${statusIcon}</div>
                            ${cron.errors > 0 ? `<div class="cron-errors">${cron.errors} errors</div>` : ''}
                            ${cron.lastError ? `<div class="cron-error-detail">${escapeHtml(cron.lastError)}</div>` : ''}
                        </div>
                    `;
                }).join('');
            } else {
                cronTable.innerHTML = '<div class="empty-state">No cron jobs configured</div>';
            }

            // Recent Activity
            const activityList = document.getElementById('activity-list');
            if (data.recentActivity && data.recentActivity.length > 0) {
                activityList.innerHTML = data.recentActivity.slice(0, 10).map(activity => {
                    const time = new Date(activity.time);
                    const hours = time.getHours().toString().padStart(2, '0');
                    const mins = time.getMinutes().toString().padStart(2, '0');
                    return `
                        <div class="activity-item">
                            <div class="activity-time">${hours}:${mins}</div>
                            <div class="activity-event">${escapeHtml(activity.event)}</div>
                        </div>
                    `;
                }).join('');
            } else {
                activityList.innerHTML = '<div class="empty-state">No recent activity</div>';
            }
        }

        function formatTime(isoString) {
            if (!isoString) return 'never';
            const date = new Date(isoString);
            const now = new Date();
            const diffMins = Math.floor((now - date) / 60000);
            if (diffMins < 1) return 'just now';
            if (diffMins < 60) return `${diffMins}m ago`;
            if (diffMins < 1440) return `${Math.floor(diffMins / 60)}h ago`;
            return date.toLocaleDateString();
        }

        function escapeHtml(str) {
            if (!str) return '';
            const div = document.createElement('div');
            div.textContent = str;
            return div.innerHTML;
        }
    </script>
</body>
</html>
```

