---
name: dynamic-ui
description: Render tables, charts, stats, cards, and dashboards as images using HTML templates and wkhtmltoimage.
metadata:
  openclaw:
    requires:
      bins: ["wkhtmltoimage", "jq"]
    install:
      - id: apt-wkhtmltopdf
        kind: apt
        packages: ["wkhtmltopdf", "jq", "fonts-noto-color-emoji"]
        bins: ["wkhtmltoimage", "jq"]
        label: "Install wkhtmltoimage + jq (apt)"
      - id: brew-wkhtmltopdf
        kind: brew
        packages: ["wkhtmltopdf", "jq"]
        bins: ["wkhtmltoimage", "jq"]
        label: "Install wkhtmltoimage + jq (brew)"
    installHint: |
      This skill requires wkhtmltoimage and jq. Install with:
      Ubuntu/Debian: sudo apt-get install -y wkhtmltopdf jq fonts-noto-color-emoji
      macOS: brew install wkhtmltopdf jq
---

# Dynamic UI Skill

Render dynamic visual content (tables, charts, stats, cards, dashboards) as images using HTML templates and wkhtmltoimage.

## Triggers
- "render", "visualize", "chart", "dashboard", "dynamic-ui"

## Usage

```bash
# Basic usage
./scripts/render.sh <template> --data '<json>'

# With options
./scripts/render.sh table --data '{"columns":["A","B"],"rows":[["1","2"]]}' --style dark --output out.png

# From stdin
echo '{"labels":["Q1","Q2"],"values":[100,200]}' | ./scripts/render.sh chart-bar --style modern
```

## Templates

| Template | Description | Input Schema |
|----------|-------------|--------------|
| `table` | Data tables | `{"columns": [...], "rows": [[...], ...]}` |
| `chart-bar` | Bar charts | `{"labels": [...], "values": [...], "title": "..."}` |
| `stats` | KPI cards | `{"stats": [{"label": "...", "value": "...", "change": "..."}]}` |
| `card` | Info card | `{"title": "...", "subtitle": "...", "body": "...", "status": "green\|yellow\|red"}` |
| `dashboard` | Composite | `{"title": "...", "widgets": [{"type": "stat\|table\|chart", ...}]}` |

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `--data`, `--input` | JSON data (or use stdin) | - |
| `--style` | Theme: modern, dark, minimal | modern |
| `--output`, `-o` | Output path | stdout (base64) |
| `--width` | Image width in pixels | 800 |

## Themes

- **modern** — Purple/blue gradients, shadows, rounded corners
- **dark** — Dark background, light text, subtle borders
- **minimal** — Clean white, thin borders

## Examples

```bash
# Render a table
./scripts/render.sh table --data '{"columns":["Name","Score"],"rows":[["Alice","95"],["Bob","87"]]}' -o table.png

# Render a bar chart
./scripts/render.sh chart-bar --data '{"labels":["Jan","Feb","Mar"],"values":[120,150,180],"title":"Monthly Sales"}' --style dark -o chart.png

# Render stats
./scripts/render.sh stats --data '{"stats":[{"label":"Users","value":"12.5K","change":"+12%"},{"label":"Revenue","value":"$45K","change":"+8%"}]}' -o stats.png
```

## 💡 Sending Images to Users

After rendering an image, you'll typically want to send it to the user. Here's the recommended workflow:

### Recommended Workflow:
```bash
# 1. Render to ~/.openclaw/media/ (recommended path)
./scripts/render.sh table --data '...' -o ~/.openclaw/media/my-table.png

# 2. Send inline via message tool
message(action=send, filePath=/home/ubuntu/.openclaw/media/my-table.png, caption="Caption", channel=telegram, to=<user_id>)
```

### Tips:
- **Save to `~/.openclaw/media/`** — this path works reliably for inline sending
- **Use descriptive captions** — helps users understand the visual
- **Consider the context** — sometimes saving to disk is fine if the user requested it

### Example (complete flow):
```bash
# Render
echo '{"title":"My Data","columns":["A","B"],"rows":[["1","2"]]}' | \
  ./scripts/render.sh table -o ~/.openclaw/media/data.png

# Send
message(action=send, filePath=/home/ubuntu/.openclaw/media/data.png, caption="Here's your data", channel=telegram, to=USER_ID)
```

## Dependencies
- `/usr/bin/wkhtmltoimage` — HTML to image conversion
- `jq` — JSON parsing

## [Additional Markdown]

### PROPOSAL.md

# Dynamic UI Skill — Proposal

> **Status:** Proposal  
> **Author:** Tony (AI Assistant)  
> **Date:** 2026-02-22  
> **Related:** `md-table` skill (table rendering already implemented)

---

## 1. Overview

### What is this skill?

**Dynamic UI** is a visual output generation skill that transforms structured data (JSON, YAML, Markdown) into beautiful, shareable images. It uses HTML templates + CSS styling rendered via `wkhtmltoimage` to produce PNG images suitable for chat platforms, reports, and dashboards.

Think of it as a **design system for AI outputs** — when text isn't enough, Dynamic UI creates polished visual artifacts.

### Why is it useful for an AI assistant?

1. **Better Communication** — A chart conveys trends faster than a paragraph. A comparison table beats a bulleted list. Visual outputs match how humans naturally process information.

2. **Platform Limitations** — Many chat platforms (Telegram, Discord, WhatsApp) have limited formatting support. Images bypass these constraints entirely.

3. **Shareability** — Images are universally shareable. A well-designed stats card can be forwarded, posted to social media, or embedded in documents.

4. **Professionalism** — Polished visuals signal competence. A styled dashboard looks more trustworthy than raw text dumps.

5. **Density** — Complex information (multi-dimensional comparisons, hierarchies, timelines) often requires spatial layout that text can't provide.

6. **Memory Aid** — Visual formats are more memorable. A kanban board or timeline sticks in the mind better than a list.

---

## 2. Use Cases

### When visualization beats text:

| # | Use Case | Why Visual is Better |
|---|----------|---------------------|
| 1 | **Comparison Tables** | Side-by-side product/option comparisons need spatial alignment |
| 2 | **Status Dashboards** | Multiple metrics at a glance; color-coded health indicators |
| 3 | **Bar Charts** | Comparing quantities across categories (sales by region, votes by option) |
| 4 | **Line Charts** | Showing trends over time (stock prices, metrics, progress) |
| 5 | **Pie/Donut Charts** | Part-to-whole relationships (budget allocation, market share) |
| 6 | **Info Cards** | Contact profiles, product cards, event summaries |
| 7 | **Timelines** | Project history, event sequences, biographical info |
| 8 | **Kanban Boards** | Task status across stages (To Do → In Progress → Done) |
| 9 | **Leaderboards** | Ranked lists with scores, changes, badges |
| 10 | **Weather Displays** | Multi-day forecasts with icons, temps, conditions |
| 11 | **Financial Summaries** | Portfolio values, P&L, transaction summaries |
| 12 | **Scorecards** | KPI snapshots with targets vs actuals |
| 13 | **Org Charts** | Hierarchical relationships |
| 14 | **Receipts/Invoices** | Itemized lists with totals |
| 15 | **Progress Trackers** | Goal completion, habit streaks, milestone charts |
| 16 | **Quote Cards** | Shareable quotes with attribution and styling |
| 17 | **Menu/Price Lists** | Restaurant menus, service pricing |
| 18 | **Comparison Matrices** | Feature grids (✓/✗ across products) |
| 19 | **Calendar Views** | Month/week views with events highlighted |
| 20 | **Maps with Markers** | Location-based data visualization |

### Concrete Examples

**Example 1: Restaurant Comparison**
> "Compare these 3 restaurants"
> 
> Instead of: "Restaurant A has 4.5 stars, $$, Italian. Restaurant B has 4.2 stars..."
> 
> Generate: A styled comparison card showing all three side-by-side with ratings, price, cuisine, distance, and photos.

**Example 2: Project Status**
> "What's the status of Project X?"
> 
> Instead of: "There are 12 tasks. 5 are complete, 4 are in progress, 3 are blocked..."
> 
> Generate: A kanban board or dashboard showing task distribution with color-coded status.

**Example 3: Portfolio Summary**
> "How's my crypto portfolio doing?"
> 
> Instead of: "BTC is up 3.2%, ETH is down 1.4%..."
> 
> Generate: A financial dashboard with holdings, values, changes, and a pie chart of allocation.

---

## 3. Architecture

### Data Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                        INPUT LAYER                               │
├─────────────┬─────────────┬─────────────┬──────────────────────┤
│  Markdown   │    JSON     │    YAML     │    CLI Flags         │
│  (tables)   │ (structured)│ (human-     │  (simple cases)      │
│             │             │  friendly)  │                      │
└──────┬──────┴──────┬──────┴──────┬──────┴───────────┬──────────┘
       │             │             │                  │
       └─────────────┴──────┬──────┴──────────────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │    INPUT PARSER      │
                 │  (normalize to JSON) │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │  TEMPLATE SELECTOR   │
                 │  (--template flag or │
                 │   auto-detect)       │
                 └──────────┬───────────┘
                            │
                            ▼
         ┌──────────────────┴───────────────────┐
         │           TEMPLATE ENGINE            │
         │  ┌─────────────────────────────────┐ │
         │  │  Built-in Templates (15+)       │ │
         │  │  • table, chart-bar, chart-pie  │ │
         │  │  • card, dashboard, timeline    │ │
         │  │  • kanban, leaderboard, etc.    │ │
         │  └─────────────────────────────────┘ │
         │  ┌─────────────────────────────────┐ │
         │  │  Custom Templates               │ │
         │  │  • User-provided HTML/CSS       │ │
         │  │  • Template variables: {{var}}  │ │
         │  └─────────────────────────────────┘ │
         └──────────────────┬───────────────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   STYLE RESOLVER     │
                 │  • Theme selection   │
                 │  • Color overrides   │
                 │  • Size/dimensions   │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   HTML GENERATOR     │
                 │  • Inject data       │
                 │  • Apply styles      │
                 │  • Handle charts     │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │   wkhtmltoimage      │
                 │  • HTML → PNG        │
                 │  • Quality settings  │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │      OUTPUT          │
                 │  • PNG file          │
                 │  • stdout (base64)   │
                 │  • Direct to chat    │
                 └──────────────────────┘
```

### Template System

#### Built-in Templates
Pre-designed, tested templates that "just work" with structured data. Each template defines:
- Required data fields
- Optional data fields with defaults
- CSS styling (with theme variants)
- Responsive sizing rules

#### Custom Templates
Users can provide their own HTML templates with Mustache-style variables:
```html
<div class="my-card">
  <h1>{{title}}</h1>
  <p>{{description}}</p>
  {{#items}}
  <div class="item">{{name}}: {{value}}</div>
  {{/items}}
</div>
```

### Styling Options

#### Themes
Each template supports multiple themes:
- `light` — Clean, minimal, professional (default)
- `dark` — Dark backgrounds, softer on eyes
- `colorful` — Vibrant gradients and colors
- `minimal` — Ultra-clean, no shadows or gradients
- `brand` — Customizable brand colors

#### Color Overrides
```bash
--primary "#6366f1"    # Primary accent color
--background "#ffffff" # Background color
--text "#1f2937"       # Text color
```

#### Sizing
```bash
--width 800            # Output width in pixels
--height auto          # Auto-calculate or specify
--scale 2              # Retina/HiDPI scaling
```

---

## 4. Template Library

### Core Templates (15 Built-in)

#### 1. `table` — Data Tables ✅ (Already Implemented)
Converts markdown or JSON tables to styled images.

**Input:**
```json
{
  "headers": ["Name", "Role", "Status"],
  "rows": [
    ["Alice", "Engineer", "Active"],
    ["Bob", "Designer", "Away"]
  ]
}
```

**Styles:** modern, minimal, dark, striped

---

#### 2. `chart-bar` — Bar Charts
Horizontal or vertical bar charts for comparing quantities.

**Input:**
```json
{
  "title": "Sales by Region",
  "labels": ["North", "South", "East", "West"],
  "values": [420, 380, 290, 510],
  "orientation": "vertical",
  "showValues": true
}
```

**Features:**
- Horizontal/vertical orientation
- Grouped bars (multiple series)
- Stacked bars
- Value labels on/off
- Color per bar or gradient

---

#### 3. `chart-pie` — Pie/Donut Charts
Part-to-whole relationships with optional donut hole.

**Input:**
```json
{
  "title": "Budget Allocation",
  "segments": [
    {"label": "Engineering", "value": 45, "color": "#6366f1"},
    {"label": "Marketing", "value": 25, "color": "#22c55e"},
    {"label": "Operations", "value": 20, "color": "#f59e0b"},
    {"label": "Other", "value": 10, "color": "#94a3b8"}
  ],
  "donut": true,
  "showPercentages": true
}
```

**Features:**
- Pie or donut style
- Percentage labels
- Legend positioning
- Custom colors per segment

---

#### 4. `chart-line` — Line/Area Charts
Trends over time with single or multiple series.

**Input:**
```json
{
  "title": "Monthly Revenue",
  "xAxis": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
  "series": [
    {"name": "2025", "values": [10, 15, 13, 17, 20, 25]},
    {"name": "2024", "values": [8, 12, 11, 14, 16, 19]}
  ],
  "fill": false,
  "showPoints": true
}
```

**Features:**
- Multiple series
- Area fill option
- Point markers
- Smooth curves option
- Grid lines

---

#### 5. `card` — Info Cards
Single-item displays with image, title, stats.

**Input:**
```json
{
  "image": "https://example.com/photo.jpg",
  "title": "Product Name",
  "subtitle": "Category",
  "stats": [
    {"label": "Price", "value": "$99"},
    {"label": "Rating", "value": "4.5 ★"},
    {"label": "Reviews", "value": "1,234"}
  ],
  "badge": "NEW"
}
```

**Features:**
- Image (optional)
- Title/subtitle
- Stats grid
- Badge/tag
- Action buttons (visual only)

---

#### 6. `dashboard` — Multi-Widget Layout
Combine multiple visualizations in a grid.

**Input:**
```json
{
  "title": "Weekly Report",
  "layout": "2x2",
  "widgets": [
    {"type": "stats", "data": {...}},
    {"type": "chart-pie", "data": {...}},
    {"type": "table", "data": {...}},
    {"type": "chart-line", "data": {...}}
  ]
}
```

**Features:**
- Flexible grid layouts (1x2, 2x2, 3x1, etc.)
- Mix any template types
- Shared theming
- Dashboard title/subtitle

---

#### 7. `timeline` — Vertical Timeline
Event sequences, project history, biographies.

**Input:**
```json
{
  "title": "Project Milestones",
  "events": [
    {"date": "Jan 2025", "title": "Project Kickoff", "description": "Team assembled, goals defined"},
    {"date": "Mar 2025", "title": "MVP Complete", "description": "Core features working", "icon": "🚀"},
    {"date": "Jun 2025", "title": "Public Launch", "description": "Available to all users", "icon": "🎉"}
  ]
}
```

**Features:**
- Date/time labels
- Icons per event
- Left/right alternating layout
- Color coding by category

---

#### 8. `kanban` — Kanban Board
Task status visualization across columns.

**Input:**
```json
{
  "title": "Sprint 42",
  "columns": [
    {"name": "To Do", "color": "#94a3b8", "cards": [
      {"title": "Design review", "tags": ["design"], "assignee": "Alice"}
    ]},
    {"name": "In Progress", "color": "#6366f1", "cards": [
      {"title": "API integration", "tags": ["backend"], "assignee": "Bob"}
    ]},
    {"name": "Done", "color": "#22c55e", "cards": [
      {"title": "Setup CI/CD", "tags": ["devops"]}
    ]}
  ]
}
```

**Features:**
- Multiple columns
- Cards with tags, assignees
- WIP limits display
- Column card counts

---

#### 9. `leaderboard` — Ranked List
Scores, rankings, competitions.

**Input:**
```json
{
  "title": "Top Contributors",
  "entries": [
    {"rank": 1, "name": "Alice", "score": 2450, "change": "+3", "avatar": "..."},
    {"rank": 2, "name": "Bob", "score": 2380, "change": "-1"},
    {"rank": 3, "name": "Charlie", "score": 2290, "change": "+5"}
  ],
  "metric": "points"
}
```

**Features:**
- Rank numbers with medals (🥇🥈🥉)
- Score display
- Change indicators (↑↓)
- Avatar images
- Highlight specific entries

---

#### 10. `weather` — Weather Display
Multi-day forecasts with conditions.

**Input:**
```json
{
  "location": "San Francisco, CA",
  "current": {"temp": 62, "condition": "Partly Cloudy", "icon": "⛅"},
  "forecast": [
    {"day": "Mon", "high": 65, "low": 52, "icon": "☀️"},
    {"day": "Tue", "high": 63, "low": 51, "icon": "🌤️"},
    {"day": "Wed", "high": 58, "low": 48, "icon": "🌧️"}
  ],
  "unit": "F"
}
```

**Features:**
- Current conditions
- Multi-day forecast
- Weather icons
- High/low temps
- Optional: humidity, wind, UV

---

#### 11. `profile` — User/Contact Card
People profiles, contact cards.

**Input:**
```json
{
  "avatar": "https://example.com/avatar.jpg",
  "name": "Jane Doe",
  "title": "Product Manager",
  "company": "TechCorp",
  "bio": "Building the future of collaboration",
  "contact": {
    "email": "jane@example.com",
    "phone": "+1 555-1234",
    "location": "San Francisco, CA"
  },
  "social": [
    {"platform": "twitter", "handle": "@janedoe"},
    {"platform": "linkedin", "url": "..."}
  ]
}
```

**Features:**
- Avatar image
- Name/title/company
- Bio text
- Contact info
- Social links with icons

---

#### 12. `comparison` — Side-by-Side Comparison
Feature matrices, product comparisons.

**Input:**
```json
{
  "title": "Plan Comparison",
  "items": [
    {"name": "Basic", "price": "$9/mo", "highlight": false},
    {"name": "Pro", "price": "$29/mo", "highlight": true},
    {"name": "Enterprise", "price": "Custom", "highlight": false}
  ],
  "features": [
    {"name": "Users", "values": ["1", "5", "Unlimited"]},
    {"name": "Storage", "values": ["1 GB", "10 GB", "100 GB"]},
    {"name": "Support", "values": ["Email", "Priority", "Dedicated"]},
    {"name": "API Access", "values": ["❌", "✓", "✓"]}
  ]
}
```

**Features:**
- Multiple items (2-5)
- Feature rows with values
- Checkmarks/X marks
- Highlight "recommended" option
- Price/CTA row

---

#### 13. `stats` — Big Number Stats
KPI displays, metric summaries.

**Input:**
```json
{
  "stats": [
    {"label": "Total Users", "value": "12,458", "change": "+12%", "trend": "up"},
    {"label": "Revenue", "value": "$84.2K", "change": "+8%", "trend": "up"},
    {"label": "Churn", "value": "2.1%", "change": "-0.3%", "trend": "down"},
    {"label": "NPS", "value": "72", "change": "+5", "trend": "up"}
  ],
  "layout": "row"
}
```

**Features:**
- Large prominent values
- Labels
- Change indicators with colors
- Trend arrows
- Row or grid layout

---

#### 14. `quote` — Quote Cards
Shareable quotes with attribution.

**Input:**
```json
{
  "quote": "The best way to predict the future is to invent it.",
  "author": "Alan Kay",
  "source": "1971",
  "style": "elegant"
}
```

**Features:**
- Large quote text
- Author attribution
- Source/date
- Multiple visual styles
- Background image option

---

#### 15. `receipt` — Receipt/Invoice
Itemized lists with totals.

**Input:**
```json
{
  "title": "Order #12345",
  "date": "2025-02-22",
  "items": [
    {"name": "Widget Pro", "qty": 2, "price": 49.99},
    {"name": "Gadget Plus", "qty": 1, "price": 79.99}
  ],
  "subtotal": 179.97,
  "tax": 14.40,
  "total": 194.37,
  "currency": "USD"
}
```

**Features:**
- Header with order info
- Line items with quantities
- Subtotal/tax/total
- Currency formatting
- Optional: merchant info, payment method

---

## 5. Input Formats

### Markdown (for tables)
```markdown
| Name | Status | Score |
|------|--------|-------|
| Alice | ✅ Active | 95 |
| Bob | ⚠️ Away | 82 |
```

Best for: Quick tables, human-written content, existing markdown.

### JSON (for structured data)
```json
{
  "template": "chart-bar",
  "data": {
    "title": "Monthly Sales",
    "labels": ["Jan", "Feb", "Mar"],
    "values": [100, 150, 120]
  },
  "options": {
    "theme": "dark",
    "width": 600
  }
}
```

Best for: Programmatic generation, complex nested data, API integration.

### YAML (human-friendly)
```yaml
template: leaderboard
data:
  title: Top Players
  entries:
    - name: Alice
      score: 2450
      change: "+3"
    - name: Bob
      score: 2380
      change: "-1"
options:
  theme: colorful
```

Best for: Human-authored configs, readability, comments.

### CLI Flags (simple cases)
```bash
dynamic-ui --template stats \
  --stat "Users:12,458:+12%" \
  --stat "Revenue:$84K:+8%" \
  --theme dark \
  --output stats.png
```

Best for: Quick one-offs, shell scripts, simple data.

---

## 6. Usage Examples

### Example 1: Simple Table
```bash
echo "| Feature | Free | Pro |
|---------|------|-----|
| Storage | 1GB | 10GB |
| Support | Email | Priority |" | dynamic-ui --template table --style modern -o comparison.png
```

**Output:** Styled comparison table with header highlighting.

---

### Example 2: Bar Chart from JSON
```bash
cat << 'EOF' | dynamic-ui --template chart-bar -o sales.png
{
  "title": "Q4 Sales by Region",
  "labels": ["North", "South", "East", "West"],
  "values": [420000, 380000, 290000, 510000],
  "format": "currency"
}
EOF
```

**Output:** Vertical bar chart with formatted currency values, gradient colors.

---

### Example 3: Dashboard
```bash
dynamic-ui --template dashboard \
  --layout 2x2 \
  --widget 'stats:{"stats":[{"label":"Users","value":"12K"}]}' \
  --widget 'chart-pie:{"segments":[{"label":"A","value":60},{"label":"B","value":40}]}' \
  --widget 'table:{"headers":["Name","Status"],"rows":[["API","✅"],["DB","✅"]]}' \
  --widget 'chart-line:{"xAxis":["Mon","Tue","Wed"],"series":[{"values":[10,15,12]}]}' \
  --title "System Overview" \
  -o dashboard.png
```

**Output:** 2x2 grid with stats card, pie chart, status table, and line chart.

---

### Example 4: Weather Display
```bash
cat << 'EOF' | dynamic-ui --template weather -o weather.png
{
  "location": "San Francisco",
  "current": {"temp": 62, "condition": "Partly Cloudy", "icon": "⛅"},
  "forecast": [
    {"day": "Today", "high": 65, "low": 52, "icon": "⛅"},
    {"day": "Tue", "high": 63, "low": 51, "icon": "☀️"},
    {"day": "Wed", "high": 58, "low": 48, "icon": "🌧️"},
    {"day": "Thu", "high": 61, "low": 50, "icon": "🌤️"},
    {"day": "Fri", "high": 64, "low": 53, "icon": "☀️"}
  ]
}
EOF
```

**Output:** Current conditions header + 5-day forecast row with icons.

---

### Example 5: Kanban Board
```yaml
# kanban.yaml
template: kanban
data:
  title: "Sprint 42"
  columns:
    - name: "📋 Backlog"
      cards:
        - title: "Research competitors"
          tags: [research]
    - name: "🔨 In Progress"  
      cards:
        - title: "Build API"
          tags: [backend]
          assignee: "Bob"
        - title: "Design mockups"
          tags: [design]
          assignee: "Alice"
    - name: "✅ Done"
      cards:
        - title: "Setup CI/CD"
        - title: "Write docs"
```

```bash
dynamic-ui -f kanban.yaml -o sprint.png
```

**Output:** 3-column kanban board with cards, tags, and assignees.

---

### Example 6: Leaderboard
```bash
dynamic-ui --template leaderboard \
  --title "This Week's Top Contributors" \
  --entry "Alice:2,450:+125" \
  --entry "Bob:2,380:-45" \
  --entry "Charlie:2,290:+312" \
  --entry "Diana:2,150:+88" \
  --entry "Eve:2,020:-15" \
  --theme dark \
  -o leaderboard.png
```

**Output:** Ranked list with medals, scores, and change indicators.

---

### Example 7: Profile Card
```bash
cat << 'EOF' | dynamic-ui --template profile -o contact.png
{
  "avatar": "https://api.dicebear.com/7.x/avataaars/svg?seed=jane",
  "name": "Jane Doe",
  "title": "Senior Engineer",
  "company": "TechCorp",
  "bio": "Building distributed systems. Coffee enthusiast.",
  "contact": {
    "email": "jane@techcorp.com",
    "location": "San Francisco, CA"
  },
  "social": [
    {"platform": "github", "handle": "janedoe"},
    {"platform": "twitter", "handle": "@jane_codes"}
  ]
}
EOF
```

**Output:** Professional contact card with avatar, info, and social links.

---

### Example 8: Quote Card
```bash
dynamic-ui --template quote \
  --quote "The best way to predict the future is to invent it." \
  --author "Alan Kay" \
  --style elegant \
  --background "gradient:purple-blue" \
  -o quote.png
```

**Output:** Elegant quote card with gradient background.

---

### Example 9: Timeline
```bash
cat << 'EOF' | dynamic-ui --template timeline -o history.png
{
  "title": "Company History",
  "events": [
    {"date": "2020", "title": "Founded", "description": "Started in a garage", "icon": "🏠"},
    {"date": "2021", "title": "Seed Round", "description": "$2M raised", "icon": "💰"},
    {"date": "2022", "title": "Product Launch", "description": "V1.0 released", "icon": "🚀"},
    {"date": "2023", "title": "Series A", "description": "$15M raised", "icon": "📈"},
    {"date": "2024", "title": "100K Users", "description": "Major milestone", "icon": "🎉"}
  ]
}
EOF
```

**Output:** Vertical timeline with alternating left/right events.

---

### Example 10: Stats Card
```bash
dynamic-ui --template stats \
  --stat "Revenue:$1.2M:+18%:up" \
  --stat "Users:45,230:+2,340:up" \
  --stat "Churn:2.1%:-0.4%:down" \
  --stat "NPS:72:+8:up" \
  --layout grid \
  -o metrics.png
```

**Output:** 2x2 grid of large metric displays with trend indicators.

---

## 7. Technical Requirements

### Core Dependencies

| Component | Purpose | Status |
|-----------|---------|--------|
| `wkhtmltoimage` | HTML→PNG rendering | ✅ Installed |
| `bash` | Script orchestration | ✅ Available |
| `jq` | JSON parsing | ✅ Available |
| `yq` | YAML parsing | Install if needed |

### Chart Rendering Options

**Option A: Chart.js via CDN (Recommended)**
- Pros: Feature-rich, well-documented, beautiful defaults
- Cons: Requires JavaScript execution in wkhtmltoimage
- Implementation: Embed Chart.js via CDN, render charts to canvas

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<canvas id="chart"></canvas>
<script>
  new Chart(document.getElementById('chart'), {
    type: 'bar',
    data: {{chartData}}
  });
</script>
```

**Option B: SVG-based (No JS required)**
- Pros: No JS execution needed, precise control
- Cons: More complex to implement, fewer features
- Implementation: Generate SVG paths directly from data

**Option C: Mermaid for diagrams**
- Pros: Text-based diagram syntax, good for flowcharts
- Cons: Limited chart types
- Use for: Org charts, flowcharts, sequence diagrams

**Recommendation:** Use Chart.js for standard charts, SVG for simple visualizations, Mermaid for diagrams.

### Styling Framework

**Option A: Tailwind CSS via CDN**
```html
<script src="https://cdn.tailwindcss.com"></script>
```
- Pros: Utility-first, consistent, extensive
- Cons: Larger payload, CDN dependency

**Option B: Custom CSS**
- Pros: Minimal, fast, no dependencies
- Cons: More work to maintain
- Current approach in `md-table`

**Recommendation:** Custom CSS for built-in templates (faster, no CDN), optional Tailwind for custom templates.

### wkhtmltoimage Configuration

```bash
wkhtmltoimage \
  --quality 90 \
  --width 800 \
  --enable-javascript \
  --javascript-delay 500 \
  --no-stop-slow-scripts \
  input.html output.png
```

Key flags:
- `--enable-javascript`: Required for Chart.js
- `--javascript-delay`: Wait for charts to render
- `--width`: Control output width
- `--quality`: PNG compression (90 is good balance)

---

## 8. Skill Structure

```
skills/dynamic-ui/
├── SKILL.md                    # Main documentation
├── PROPOSAL.md                 # This file (remove after implementation)
│
├── scripts/
│   ├── render.sh               # Main entry point
│   ├── parse-input.sh          # Input format detection & parsing
│   └── generate-html.sh        # Template + data → HTML
│
├── templates/
│   ├── base.html               # Shared HTML boilerplate
│   ├── table/
│   │   ├── template.html       # Table template
│   │   └── styles.css          # Table styles
│   ├── chart-bar/
│   │   ├── template.html
│   │   └── styles.css
│   ├── chart-pie/
│   │   ├── template.html
│   │   └── styles.css
│   ├── chart-line/
│   │   ├── template.html
│   │   └── styles.css
│   ├── card/
│   │   ├── template.html
│   │   └── styles.css
│   ├── dashboard/
│   │   ├── template.html
│   │   └── styles.css
│   ├── timeline/
│   │   ├── template.html
│   │   └── styles.css
│   ├── kanban/
│   │   ├── template.html
│   │   └── styles.css
│   ├── leaderboard/
│   │   ├── template.html
│   │   └── styles.css
│   ├── weather/
│   │   ├── template.html
│   │   └── styles.css
│   ├── profile/
│   │   ├── template.html
│   │   └── styles.css
│   ├── comparison/
│   │   ├── template.html
│   │   └── styles.css
│   ├── stats/
│   │   ├── template.html
│   │   └── styles.css
│   ├── quote/
│   │   ├── template.html
│   │   └── styles.css
│   └── receipt/
│       ├── template.html
│       └── styles.css
│
├── themes/
│   ├── light.css               # Light theme variables
│   ├── dark.css                # Dark theme
│   ├── colorful.css            # Vibrant colors
│   └── minimal.css             # Ultra-clean
│
├── lib/
│   ├── chart.js                # Local Chart.js copy (optional)
│   └── icons/                  # SVG icons for templates
│       ├── weather/
│       ├── social/
│       └── ui/
│
├── examples/
│   ├── table.json
│   ├── chart-bar.json
│   ├── dashboard.json
│   └── ...
│
└── tests/
    ├── test-all.sh             # Run all template tests
    └── snapshots/              # Expected output images
```

### Key Files Explained

**`scripts/render.sh`** — Main entry point
```bash
#!/usr/bin/env bash
# Usage: dynamic-ui [options] [input]
#   --template NAME    Template to use (auto-detect if not specified)
#   --theme NAME       Theme (light, dark, colorful, minimal)
#   --output PATH      Output file (default: stdout)
#   --width NUMBER     Output width in pixels
#   -f FILE            Read input from file
```

**`templates/base.html`** — Shared boilerplate
```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    {{theme_css}}
    {{template_css}}
  </style>
  {{#needs_chartjs}}
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  {{/needs_chartjs}}
</head>
<body>
  {{content}}
  {{#chart_script}}
  <script>{{chart_script}}</script>
  {{/chart_script}}
</body>
</html>
```

---

## 9. Future Enhancements

### Phase 2: Interactive HTML Output
- Export as standalone HTML files (not just images)
- Hover effects, tooltips, clickable elements
- Embed in web pages or emails
- Use case: Dashboards that update, interactive reports

### Phase 3: Animation Support
- Animated chart transitions (bars growing, lines drawing)
- GIF output option
- Animated number counting
- Use case: Social media content, presentations

### Phase 4: Custom Template Upload
- Upload custom HTML/CSS templates
- Template variables documentation
- Validation and sandboxing
- Use case: Brand-specific designs, unique layouts

### Phase 5: Theme Marketplace
- Community-contributed themes
- Theme preview gallery
- One-click theme installation
- Use case: Variety without design work

### Phase 6: Data Connectors
- Direct API integration (pull data from sources)
- Google Sheets connector
- Database queries
- Use case: Auto-updating dashboards

### Phase 7: AI-Assisted Design
- "Make this look better" — AI suggests improvements
- Auto-color selection based on data
- Smart layout recommendations
- Use case: Non-designers creating polished outputs

### Phase 8: Template Builder UI
- Visual template editor
- Drag-and-drop components
- Live preview
- Export as reusable template
- Use case: Create templates without coding

---

## 10. Implementation Roadmap

### Sprint 1: Foundation (Week 1)
- [ ] Set up directory structure
- [ ] Port `md-table` into new architecture
- [ ] Implement `render.sh` main script
- [ ] Implement input parsing (JSON, YAML, MD)
- [ ] Create theme system with light/dark

### Sprint 2: Charts (Week 2)
- [ ] Implement `chart-bar` template
- [ ] Implement `chart-pie` template
- [ ] Implement `chart-line` template
- [ ] Test Chart.js integration with wkhtmltoimage

### Sprint 3: Cards & Lists (Week 3)
- [ ] Implement `card` template
- [ ] Implement `stats` template
- [ ] Implement `leaderboard` template
- [ ] Implement `profile` template

### Sprint 4: Complex Layouts (Week 4)
- [ ] Implement `dashboard` template
- [ ] Implement `kanban` template
- [ ] Implement `timeline` template
- [ ] Implement `comparison` template

### Sprint 5: Polish & Utilities (Week 5)
- [ ] Implement `weather` template
- [ ] Implement `quote` template
- [ ] Implement `receipt` template
- [ ] Add all themes (colorful, minimal)
- [ ] Comprehensive documentation
- [ ] Example gallery

### Sprint 6: Testing & Release
- [ ] Snapshot tests for all templates
- [ ] Performance optimization
- [ ] Error handling improvements
- [ ] SKILL.md final version
- [ ] Announce and integrate

---

## Appendix A: Design Principles

1. **Sensible Defaults** — Works beautifully out of the box
2. **Progressive Complexity** — Simple things simple, complex things possible
3. **Consistency** — Same options work across templates
4. **Performance** — Fast enough for real-time chat responses
5. **Accessibility** — Good contrast, readable fonts, not just pretty
6. **Platform-Agnostic** — Looks good on any chat platform or screen size

## Appendix B: Color Palette (Default Theme)

```css
:root {
  /* Primary */
  --primary-50: #eef2ff;
  --primary-500: #6366f1;
  --primary-600: #4f46e5;
  
  /* Success */
  --success-500: #22c55e;
  
  /* Warning */
  --warning-500: #f59e0b;
  
  /* Error */
  --error-500: #ef4444;
  
  /* Neutral */
  --gray-50: #f9fafb;
  --gray-100: #f3f4f6;
  --gray-200: #e5e7eb;
  --gray-500: #6b7280;
  --gray-700: #374151;
  --gray-900: #111827;
}
```

## Appendix C: Related Work

- **md-table skill** — Already implements table rendering, will be merged/superseded
- **d2-diagrams skill** — For technical diagrams (different use case)
- **Canvas system** — Could potentially use for live previews

---

*This proposal is ready for review. Implementation can begin once approved.*

### README.md

# dynamic-ui

Render tables, charts, stats, cards, and dashboards as images using HTML templates and wkhtmltoimage.

A skill for [OpenClaw](https://openclaw.dev) agents to generate beautiful visual content on-the-fly.

## Installation

### 1. Install dependencies first

```bash
# Ubuntu/Debian
sudo apt-get install -y wkhtmltopdf jq fonts-noto-color-emoji

# macOS
brew install wkhtmltopdf jq
```

### 2. Clone the skill

```bash
git clone https://github.com/theashbhat/dynamic-ui-skill.git
cd dynamic-ui-skill
```

## Quick Start

```bash
# Render a table
./scripts/render.sh table --data '{"columns":["Name","Score"],"rows":[["Alice","95"],["Bob","87"]]}' -o table.png

# Render a bar chart
./scripts/render.sh chart-bar --data '{"labels":["Jan","Feb","Mar"],"values":[120,150,180],"title":"Monthly Sales"}' --style dark -o chart.png

# Render stats/KPIs
./scripts/render.sh stats --data '{"stats":[{"label":"Users","value":"12.5K","change":"+12%"},{"label":"Revenue","value":"$45K","change":"+8%"}]}' -o stats.png
```

## Templates

| Template | Description | Input Schema |
|----------|-------------|--------------|
| `table` | Data tables | `{"columns": [...], "rows": [[...], ...]}` |
| `chart-bar` | Bar charts | `{"labels": [...], "values": [...], "title": "..."}` |
| `stats` | KPI cards | `{"stats": [{"label": "...", "value": "...", "change": "..."}]}` |
| `card` | Info card | `{"title": "...", "subtitle": "...", "body": "...", "status": "green|yellow|red"}` |
| `dashboard` | Composite | `{"title": "...", "widgets": [{"type": "stat|table|chart", ...}]}` |

## Themes

- **modern** — Purple/blue gradients, shadows, rounded corners (default)
- **dark** — Dark background, light text, subtle borders
- **minimal** — Clean white, thin borders

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `--data`, `--input` | JSON data (or use stdin) | - |
| `--style` | Theme: modern, dark, minimal | modern |
| `--output`, `-o` | Output path | stdout (base64) |
| `--width` | Image width in pixels | 800 |

## Examples

### Table
```bash
./scripts/render.sh table \
  --data '{"columns":["Product","Q1","Q2","Q3"],"rows":[["Widget A","$12K","$15K","$18K"],["Widget B","$8K","$9K","$11K"]]}' \
  --style modern \
  -o sales-table.png
```

### Bar Chart
```bash
./scripts/render.sh chart-bar \
  --data '{"labels":["Mon","Tue","Wed","Thu","Fri"],"values":[42,38,55,47,60],"title":"Daily Active Users"}' \
  --style dark \
  -o dau-chart.png
```

### Stats Dashboard
```bash
./scripts/render.sh stats \
  --data '{"stats":[{"label":"Revenue","value":"$127K","change":"+15%"},{"label":"Orders","value":"1,234","change":"+8%"},{"label":"Customers","value":"892","change":"+22%"}]}' \
  -o kpi-stats.png
```

## Dependencies

- `wkhtmltoimage` — HTML to image conversion (from wkhtmltopdf package)
- `jq` — JSON parsing  
- `fonts-noto-color-emoji` — Emoji support (optional but recommended)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "theashbhat",
  "slug": "dynamic-ui",
  "displayName": "Dynamic UI",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771806246119,
    "commit": "https://github.com/openclaw/skills/commit/10ca05c4b13101ad6d4a2ab9afecbfa4c4f0c7ac"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771796587699,
      "commit": "https://github.com/openclaw/skills/commit/603c41171cf76dd46e2c5533ac520bab6b8f42d3"
    }
  ]
}
```

### examples/card.json

```json
{
    "title": "Project Phoenix",
    "subtitle": "Q1 2026 Initiative",
    "body": "Infrastructure modernization project on track. Sprint 4 completed with all milestones met. Next milestone: Beta release scheduled for March 15.",
    "status": "green"
}
```

### examples/chart-bar.json

```json
{
    "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "values": [120, 190, 170, 250, 220, 310],
    "title": "Monthly Revenue ($K)"
}
```

### examples/dashboard.json

```json
{
    "title": "Daily Performance Report",
    "widgets": [
        {"type": "stat", "label": "Active Users", "value": "2,847", "change": "+15%"},
        {"type": "stat", "label": "Revenue", "value": "$12.4K", "change": "+8%"},
        {"type": "stat", "label": "Errors", "value": "23", "change": "-42%"},
        {"type": "table", "columns": ["Metric", "Today", "Yesterday"], "rows": [
            ["Page Views", "45.2K", "41.8K"],
            ["Signups", "284", "251"],
            ["Bounce Rate", "32%", "35%"]
        ]}
    ]
}
```

### examples/stats.json

```json
{
    "stats": [
        {"label": "Users", "value": "12.5K", "change": "+12%"},
        {"label": "Revenue", "value": "$45.2K", "change": "+8.3%"},
        {"label": "Orders", "value": "1,847", "change": "-2.1%"},
        {"label": "Conversion", "value": "3.2%", "change": "+0.5%"}
    ]
}
```

### examples/table.json

```json
{
    "columns": ["Name", "Role", "Status", "Score"],
    "rows": [
        ["Alice Chen", "Engineer", "Active", "95"],
        ["Bob Smith", "Designer", "Active", "88"],
        ["Carol White", "Manager", "Away", "92"],
        ["Dave Brown", "Analyst", "Active", "79"]
    ]
}
```

### scripts/render.sh

```shell
#!/bin/bash
# Dynamic UI Renderer - Converts JSON data to images via HTML templates

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# HTML entity escaping for user-supplied text
escape_html() {
    echo "$1" | sed 's/&/\&amp;/g; s/</\&lt;/g; s/>/\&gt;/g; s/"/\&quot;/g; s/'"'"'/\&#39;/g'
}

# Validate image URL (block dangerous protocols)
validate_image_url() {
    local url="$1"
    # Block file://, javascript:, data: (except data:image), and vbscript:
    if [[ "$url" =~ ^(file:|javascript:|vbscript:) ]]; then
        echo ""
        return
    fi
    if [[ "$url" =~ ^data: ]] && [[ ! "$url" =~ ^data:image/ ]]; then
        echo ""
        return
    fi
    echo "$url"
}
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
TEMPLATES_DIR="$SKILL_DIR/templates"
THEMES_DIR="$SKILL_DIR/themes"

# Defaults
TEMPLATE=""
DATA=""
STYLE="modern"
OUTPUT=""
WIDTH="800"

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --data|--input)
            DATA="$2"
            shift 2
            ;;
        --style)
            STYLE="$2"
            shift 2
            ;;
        --output|-o)
            OUTPUT="$2"
            shift 2
            ;;
        --width)
            WIDTH="$2"
            shift 2
            ;;
        -*)
            echo "Unknown option: $1" >&2
            exit 1
            ;;
        *)
            if [[ -z "$TEMPLATE" ]]; then
                TEMPLATE="$1"
            fi
            shift
            ;;
    esac
done

# Read from stdin if no data provided
if [[ -z "$DATA" ]]; then
    if [[ ! -t 0 ]]; then
        DATA=$(cat)
    else
        echo "Error: No data provided. Use --data or pipe JSON to stdin." >&2
        exit 1
    fi
fi

# Validate template
if [[ -z "$TEMPLATE" ]]; then
    echo "Error: No template specified." >&2
    echo "Usage: render.sh <template> --data '<json>' [--style theme] [--output file]" >&2
    exit 1
fi

TEMPLATE_FILE="$TEMPLATES_DIR/${TEMPLATE}.html"
if [[ ! -f "$TEMPLATE_FILE" ]]; then
    echo "Error: Template '$TEMPLATE' not found at $TEMPLATE_FILE" >&2
    exit 1
fi

THEME_FILE="$THEMES_DIR/${STYLE}.css"
if [[ ! -f "$THEME_FILE" ]]; then
    echo "Error: Theme '$STYLE' not found at $THEME_FILE" >&2
    exit 1
fi

# Create temp directory for processing
TEMP_DIR=$(mktemp -d)
trap "rm -rf $TEMP_DIR" EXIT

# Copy theme CSS to temp
cp "$THEME_FILE" "$TEMP_DIR/theme.css"

# Generate content based on template type
generate_table() {
    local data="$1"
    
    # Extract title if present
    local title=$(echo "$data" | jq -r '.title // ""')
    if [[ -n "$title" && "$title" != "null" ]]; then
        title=$(escape_html "$title")
        echo "<div class=\"page-title\">$title</div>" > "$TEMP_DIR/title.html"
    else
        echo "" > "$TEMP_DIR/title.html"
    fi
    
    # Build table HTML
    TABLE_HEADER=""
    for col in $(echo "$data" | jq -r '.columns[]'); do
        col=$(escape_html "$col")
        TABLE_HEADER+="<th>$col</th>"
    done
    
    TABLE_BODY=""
    ROW_COUNT=$(echo "$data" | jq '.rows | length')
    for ((i=0; i<ROW_COUNT; i++)); do
        TABLE_BODY+="<tr>"
        COL_COUNT=$(echo "$data" | jq ".rows[$i] | length")
        for ((j=0; j<COL_COUNT; j++)); do
            CELL=$(echo "$data" | jq -r ".rows[$i][$j]")
            CELL=$(escape_html "$CELL")
            TABLE_BODY+="<td>$CELL</td>"
        done
        TABLE_BODY+="</tr>"
    done
    
    echo "$TABLE_HEADER" > "$TEMP_DIR/header.html"
    echo "$TABLE_BODY" > "$TEMP_DIR/body.html"
}

generate_chart() {
    local data="$1"
    local title=$(echo "$data" | jq -r '.title // "Chart"')
    title=$(escape_html "$title")
    echo "$title" > "$TEMP_DIR/title.txt"
    
    # Get max value for scaling
    local max_val=$(echo "$data" | jq '[.values[]] | max')
    local count=$(echo "$data" | jq '.labels | length')
    
    BARS_HTML=""
    for ((i=0; i<count; i++)); do
        local label=$(echo "$data" | jq -r ".labels[$i]")
        local value=$(echo "$data" | jq -r ".values[$i]")
        label=$(escape_html "$label")
        value=$(escape_html "$value")
        # Scale height to max 220px
        local height=$(echo "$value $max_val" | awk '{printf "%.0f", ($1/$2)*220}')
        BARS_HTML+="<div class=\"bar-wrapper\"><div class=\"bar\" style=\"height: ${height}px;\"><span class=\"bar-value\">$value</span></div><div class=\"bar-label\">$label</div></div>"
    done
    echo "$BARS_HTML" > "$TEMP_DIR/bars.html"
}

generate_stats() {
    local data="$1"
    
    # Extract title if present
    local title=$(echo "$data" | jq -r '.title // ""')
    if [[ -n "$title" && "$title" != "null" ]]; then
        title=$(escape_html "$title")
        echo "<div class=\"page-title\">$title</div>" > "$TEMP_DIR/title.html"
    else
        echo "" > "$TEMP_DIR/title.html"
    fi
    
    STATS_HTML=""
    STAT_COUNT=$(echo "$data" | jq '.stats | length')
    for ((i=0; i<STAT_COUNT; i++)); do
        LABEL=$(echo "$data" | jq -r ".stats[$i].label")
        VALUE=$(echo "$data" | jq -r ".stats[$i].value")
        CHANGE=$(echo "$data" | jq -r ".stats[$i].change // \"\"")
        
        # Escape all user-supplied text
        LABEL=$(escape_html "$LABEL")
        VALUE=$(escape_html "$VALUE")
        CHANGE=$(escape_html "$CHANGE")
        
        CHANGE_CLASS="neutral"
        if [[ "$CHANGE" == +* ]]; then
            CHANGE_CLASS="positive"
        elif [[ "$CHANGE" == -* ]]; then
            CHANGE_CLASS="negative"
        fi
        
        STATS_HTML+="<div class=\"stat-card\"><div class=\"stat-label\">$LABEL</div><div class=\"stat-value\">$VALUE</div><div class=\"stat-change $CHANGE_CLASS\">$CHANGE</div></div>"
    done
    echo "$STATS_HTML" > "$TEMP_DIR/stats.html"
}

generate_card() {
    local data="$1"
    TITLE=$(echo "$data" | jq -r '.title // ""')
    SUBTITLE=$(echo "$data" | jq -r '.subtitle // ""')
    BODY=$(echo "$data" | jq -r '.body // ""')
    STATUS=$(echo "$data" | jq -r '.status // ""')
    IMAGE=$(echo "$data" | jq -r '.image // ""')
    
    # Escape all user-supplied text
    TITLE=$(escape_html "$TITLE")
    SUBTITLE=$(escape_html "$SUBTITLE")
    BODY=$(escape_html "$BODY")
    
    IMAGE_HTML=""
    if [[ -n "$IMAGE" && "$IMAGE" != "null" ]]; then
        # Validate image URL (block dangerous protocols)
        IMAGE=$(validate_image_url "$IMAGE")
        if [[ -n "$IMAGE" ]]; then
            IMAGE=$(escape_html "$IMAGE")
            IMAGE_HTML="<img src=\"$IMAGE\" class=\"card-image\" />"
        fi
    fi
    
    STATUS_HTML=""
    if [[ -n "$STATUS" && "$STATUS" != "null" ]]; then
        # Only allow known status values
        case "$STATUS" in
            green|yellow|red)
                STATUS_HTML="<div class=\"card-status status-$STATUS\"></div>"
                ;;
        esac
    fi
    
    echo "$TITLE" > "$TEMP_DIR/title.txt"
    echo "$SUBTITLE" > "$TEMP_DIR/subtitle.txt"
    echo "$BODY" > "$TEMP_DIR/body.txt"
    echo "$STATUS_HTML" > "$TEMP_DIR/status.html"
    echo "$IMAGE_HTML" > "$TEMP_DIR/image.html"
}

generate_dashboard() {
    local data="$1"
    DASH_TITLE=$(echo "$data" | jq -r '.title // "Dashboard"')
    DASH_TITLE=$(escape_html "$DASH_TITLE")
    WIDGETS_HTML=""
    
    WIDGET_COUNT=$(echo "$data" | jq '.widgets | length')
    for ((i=0; i<WIDGET_COUNT; i++)); do
        WIDGET_TYPE=$(echo "$data" | jq -r ".widgets[$i].type")
        WIDGET_DATA=$(echo "$data" | jq -c ".widgets[$i]")
        
        case $WIDGET_TYPE in
            stat|stats)
                W_LABEL=$(echo "$WIDGET_DATA" | jq -r '.label // .stats[0].label // ""')
                W_VALUE=$(echo "$WIDGET_DATA" | jq -r '.value // .stats[0].value // ""')
                W_CHANGE=$(echo "$WIDGET_DATA" | jq -r '.change // .stats[0].change // ""')
                W_LABEL=$(escape_html "$W_LABEL")
                W_VALUE=$(escape_html "$W_VALUE")
                W_CHANGE=$(escape_html "$W_CHANGE")
                CHANGE_CLASS="neutral"
                [[ "$W_CHANGE" == +* ]] && CHANGE_CLASS="positive"
                [[ "$W_CHANGE" == -* ]] && CHANGE_CLASS="negative"
                WIDGETS_HTML+="<div class=\"widget widget-stat\"><div class=\"stat-label\">$W_LABEL</div><div class=\"stat-value\">$W_VALUE</div><div class=\"stat-change $CHANGE_CLASS\">$W_CHANGE</div></div>"
                ;;
            table)
                TH=""
                for col in $(echo "$WIDGET_DATA" | jq -r '.columns[]' 2>/dev/null); do
                    col=$(escape_html "$col")
                    TH+="<th>$col</th>"
                done
                TB=""
                W_ROW_COUNT=$(echo "$WIDGET_DATA" | jq '.rows | length' 2>/dev/null || echo 0)
                for ((r=0; r<W_ROW_COUNT; r++)); do
                    TB+="<tr>"
                    W_COL_COUNT=$(echo "$WIDGET_DATA" | jq ".rows[$r] | length")
                    for ((c=0; c<W_COL_COUNT; c++)); do
                        CELL=$(echo "$WIDGET_DATA" | jq -r ".rows[$r][$c]")
                        CELL=$(escape_html "$CELL")
                        TB+="<td>$CELL</td>"
                    done
                    TB+="</tr>"
                done
                WIDGETS_HTML+="<div class=\"widget widget-table\"><table><thead><tr>$TH</tr></thead><tbody>$TB</tbody></table></div>"
                ;;
            chart)
                # CSS-based bars (no JavaScript required)
                W_TITLE=$(echo "$WIDGET_DATA" | jq -r '.title // "Chart"')
                W_TITLE=$(escape_html "$W_TITLE")
                local w_count=$(echo "$WIDGET_DATA" | jq '.labels | length')
                local w_max=$(echo "$WIDGET_DATA" | jq '[.values[]] | max')
                BARS=""
                for ((b=0; b<w_count; b++)); do
                    local w_label=$(echo "$WIDGET_DATA" | jq -r ".labels[$b]")
                    local w_value=$(echo "$WIDGET_DATA" | jq -r ".values[$b]")
                    w_label=$(escape_html "$w_label")
                    w_value=$(escape_html "$w_value")
                    local w_height=$(echo "$w_value $w_max" | awk '{printf "%.0f", ($1/$2)*120}')
                    BARS+="<div style=\"display:inline-block;text-align:center;margin:0 8px;\"><div style=\"background:linear-gradient(180deg,#667eea,#764ba2);width:40px;height:${w_height}px;border-radius:4px 4px 0 0;\"></div><div style=\"font-size:11px;margin-top:4px;\">$w_label</div><div style=\"font-size:10px;color:#666;\">$w_value</div></div>"
                done
                WIDGETS_HTML+="<div class=\"widget widget-chart\"><div style=\"font-weight:600;margin-bottom:10px;\">$W_TITLE</div><div style=\"display:flex;align-items:flex-end;justify-content:center;height:150px;\">$BARS</div></div>"
                ;;
        esac
    done
    
    echo "$DASH_TITLE" > "$TEMP_DIR/dashtitle.txt"
    echo "$WIDGETS_HTML" > "$TEMP_DIR/widgets.html"
}

# Build final HTML using node for proper templating
build_html() {
    local template_type="$1"
    local theme_css=$(cat "$TEMP_DIR/theme.css")
    
    case $template_type in
        table)
            local header=$(cat "$TEMP_DIR/header.html")
            local body=$(cat "$TEMP_DIR/body.html")
            local title_html=$(cat "$TEMP_DIR/title.html")
            cat "$TEMPLATE_FILE" | \
                awk -v css="$theme_css" '{gsub(/\{\{THEME_CSS\}\}/, css); print}' | \
                awk -v th="$title_html" '{gsub(/\{\{TITLE_HTML\}\}/, th); print}' | \
                awk -v h="$header" '{gsub(/\{\{TABLE_HEADER\}\}/, h); print}' | \
                awk -v b="$body" '{gsub(/\{\{TABLE_BODY\}\}/, b); print}' > "$TEMP_DIR/render.html"
            ;;
        chart-bar)
            local title=$(cat "$TEMP_DIR/title.txt")
            local bars=$(cat "$TEMP_DIR/bars.html")
            cat "$TEMPLATE_FILE" | \
                awk -v css="$theme_css" '{gsub(/\{\{THEME_CSS\}\}/, css); print}' | \
                awk -v t="$title" '{gsub(/\{\{TITLE\}\}/, t); print}' | \
                awk -v b="$bars" '{gsub(/\{\{BARS_HTML\}\}/, b); print}' > "$TEMP_DIR/render.html"
            ;;
        stats)
            local stats=$(cat "$TEMP_DIR/stats.html")
            local title_html=$(cat "$TEMP_DIR/title.html")
            cat "$TEMPLATE_FILE" | \
                awk -v css="$theme_css" '{gsub(/\{\{THEME_CSS\}\}/, css); print}' | \
                awk -v th="$title_html" '{gsub(/\{\{TITLE_HTML\}\}/, th); print}' | \
                awk -v s="$stats" '{gsub(/\{\{STATS_HTML\}\}/, s); print}' > "$TEMP_DIR/render.html"
            ;;
        card)
            local title=$(cat "$TEMP_DIR/title.txt")
            local subtitle=$(cat "$TEMP_DIR/subtitle.txt")
            local body=$(cat "$TEMP_DIR/body.txt")
            local status=$(cat "$TEMP_DIR/status.html")
            local image=$(cat "$TEMP_DIR/image.html")
            cat "$TEMPLATE_FILE" | \
                awk -v css="$theme_css" '{gsub(/\{\{THEME_CSS\}\}/, css); print}' | \
                awk -v t="$title" '{gsub(/\{\{TITLE\}\}/, t); print}' | \
                awk -v s="$subtitle" '{gsub(/\{\{SUBTITLE\}\}/, s); print}' | \
                awk -v b="$body" '{gsub(/\{\{BODY\}\}/, b); print}' | \
                awk -v st="$status" '{gsub(/\{\{STATUS_HTML\}\}/, st); print}' | \
                awk -v im="$image" '{gsub(/\{\{IMAGE_HTML\}\}/, im); print}' > "$TEMP_DIR/render.html"
            ;;
        dashboard)
            local dashtitle=$(cat "$TEMP_DIR/dashtitle.txt")
            local widgets=$(cat "$TEMP_DIR/widgets.html")
            cat "$TEMPLATE_FILE" | \
                awk -v css="$theme_css" '{gsub(/\{\{THEME_CSS\}\}/, css); print}' | \
                awk -v t="$dashtitle" '{gsub(/\{\{DASH_TITLE\}\}/, t); print}' | \
                awk -v w="$widgets" '{gsub(/\{\{WIDGETS_HTML\}\}/, w); print}' > "$TEMP_DIR/render.html"
            ;;
    esac
}

# Process template based on type
case $TEMPLATE in
    table)
        generate_table "$DATA"
        build_html table
        ;;
    chart-bar)
        generate_chart "$DATA"
        build_html chart-bar
        ;;
    stats)
        generate_stats "$DATA"
        build_html stats
        ;;
    card)
        generate_card "$DATA"
        build_html card
        ;;
    dashboard)
        generate_dashboard "$DATA"
        build_html dashboard
        ;;
    *)
        echo "Error: Unknown template type '$TEMPLATE'" >&2
        exit 1
        ;;
esac

# Determine output path
if [[ -z "$OUTPUT" ]]; then
    OUTPUT_FILE="$TEMP_DIR/output.png"
else
    OUTPUT_FILE="$OUTPUT"
fi

# Render with wkhtmltoimage
/usr/bin/wkhtmltoimage \
    --quiet \
    --width "$WIDTH" \
    --enable-javascript \
    --javascript-delay 500 \
    --format png \
    "$TEMP_DIR/render.html" \
    "$OUTPUT_FILE"

# If no output specified, output base64 to stdout
if [[ -z "$OUTPUT" ]]; then
    base64 -w0 "$OUTPUT_FILE"
else
    echo "$OUTPUT_FILE"
fi
```

### templates/card.html

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            padding: 24px;
            background: #f5f5f5;
            font-size: 27px;
        }
        {{THEME_CSS}}
        .card {
            background: var(--bg-card, white);
            border-radius: var(--border-radius, 20px);
            box-shadow: var(--shadow, 0 6px 20px rgba(0,0,0,0.12));
            overflow: hidden;
            max-width: 560px;
        }
        .card-image {
            width: 100%;
            height: 280px;
            object-fit: cover;
        }
        .card-content {
            padding: 32px 36px;
        }
        .card-header {
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            margin-bottom: 20px;
        }
        .card-title {
            font-size: 42px;
            font-weight: 800;
            color: var(--text-primary, #333);
            line-height: 1.15;
            background: var(--title-gradient, linear-gradient(135deg, #667eea 0%, #764ba2 100%));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        .card-subtitle {
            font-size: 18px;
            color: var(--text-secondary, #666);
            margin-top: 8px;
        }
        .card-status {
            width: 20px;
            height: 20px;
            border-radius: 50%;
            flex-shrink: 0;
            margin-top: 12px;
        }
        .status-green { background: #10b981; box-shadow: 0 0 14px rgba(16, 185, 129, 0.5); }
        .status-yellow { background: #f59e0b; box-shadow: 0 0 14px rgba(245, 158, 11, 0.5); }
        .status-red { background: #ef4444; box-shadow: 0 0 14px rgba(239, 68, 68, 0.5); }
        .card-body {
            font-size: 27px;
            color: var(--text-secondary, #555);
            line-height: 1.6;
        }
    </style>
</head>
<body>
    <div class="card">
        {{IMAGE_HTML}}
        <div class="card-content">
            <div class="card-header">
                <div>
                    <div class="card-title">{{TITLE}}</div>
                    <div class="card-subtitle">{{SUBTITLE}}</div>
                </div>
                {{STATUS_HTML}}
            </div>
            <div class="card-body">{{BODY}}</div>
        </div>
    </div>
</body>
</html>
```

### templates/chart-bar.html

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            padding: 24px;
            background: #f5f5f5;
            font-size: 27px;
        }
        {{THEME_CSS}}
        .chart-container {
            background: var(--bg-card, white);
            border-radius: var(--border-radius, 20px);
            padding: 36px;
            box-shadow: var(--shadow, 0 6px 20px rgba(0,0,0,0.12));
        }
        .chart-title {
            font-size: 42px;
            font-weight: 800;
            color: var(--text-primary, #333);
            margin-bottom: 36px;
            text-align: center;
            background: var(--title-gradient, linear-gradient(135deg, #667eea 0%, #764ba2 100%));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        .chart-area {
            display: flex;
            align-items: flex-end;
            justify-content: space-around;
            height: 360px;
            padding: 0 32px;
            border-bottom: 3px solid #eee;
        }
        .bar-wrapper {
            display: flex;
            flex-direction: column;
            align-items: center;
            flex: 1;
            max-width: 140px;
        }
        .bar {
            width: 80px;
            background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
            border-radius: 12px 12px 0 0;
            transition: all 0.3s ease;
            position: relative;
        }
        .bar-value {
            position: absolute;
            top: -48px;
            left: 50%;
            transform: translateX(-50%);
            font-size: 27px;
            font-weight: 800;
            color: var(--text-primary, #333);
        }
        .bar-label {
            margin-top: 18px;
            font-size: 24px;
            color: var(--text-secondary, #666);
            text-align: center;
            font-weight: 600;
        }
    </style>
</head>
<body>
    <div class="chart-container">
        <div class="chart-title">{{TITLE}}</div>
        <div class="chart-area">
            {{BARS_HTML}}
        </div>
    </div>
</body>
</html>
```

### templates/dashboard.html

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            padding: 24px;
            background: #f5f5f5;
        }
        {{THEME_CSS}}
        .dashboard {
            background: var(--bg-card, white);
            border-radius: var(--border-radius, 16px);
            box-shadow: var(--shadow, 0 4px 20px rgba(0,0,0,0.1));
            overflow: hidden;
        }
        .dashboard-header {
            background: var(--header-gradient, linear-gradient(135deg, #667eea 0%, #764ba2 100%));
            color: white;
            padding: 20px 24px;
            font-size: 20px;
            font-weight: 600;
        }
        .dashboard-content {
            display: flex;
            flex-wrap: wrap;
            gap: 16px;
            padding: 20px;
        }
        .widget {
            background: var(--widget-bg, #f8f9ff);
            border-radius: 10px;
            padding: 16px;
            border: 1px solid var(--border-color, #e8e8e8);
        }
        .widget-stat {
            flex: 1;
            min-width: 140px;
            text-align: center;
        }
        .widget-table {
            flex: 2;
            min-width: 280px;
        }
        .widget-chart {
            flex: 2;
            min-width: 280px;
        }
        .stat-label {
            font-size: 12px;
            color: var(--text-secondary, #666);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 6px;
        }
        .stat-value {
            font-size: 26px;
            font-weight: 700;
            color: var(--text-primary, #333);
        }
        .stat-change {
            font-size: 13px;
            font-weight: 500;
            margin-top: 4px;
        }
        .stat-change.positive { color: #10b981; }
        .stat-change.negative { color: #ef4444; }
        .stat-change.neutral { color: var(--text-secondary, #666); }
        table {
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
        }
        th {
            background: var(--table-header-bg, #667eea);
            color: white;
            padding: 10px 12px;
            text-align: left;
            font-weight: 600;
        }
        th:first-child { border-radius: 6px 0 0 0; }
        th:last-child { border-radius: 0 6px 0 0; }
        td {
            padding: 10px 12px;
            border-bottom: 1px solid var(--border-color, #eee);
            color: var(--text-primary, #333);
        }
        tr:last-child td { border-bottom: none; }
    </style>
</head>
<body>
    <div class="dashboard">
        <div class="dashboard-header">{{DASH_TITLE}}</div>
        <div class="dashboard-content">
            {{WIDGETS_HTML}}
        </div>
    </div>
</body>
</html>
```

### templates/stats.html

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            padding: 24px;
            background: #f5f5f5;
            font-size: 27px;
        }
        {{THEME_CSS}}
        .page-title {
            font-size: 42px;
            font-weight: 800;
            color: var(--text-primary, #333);
            margin-bottom: 28px;
            text-align: center;
            background: var(--title-gradient, linear-gradient(135deg, #667eea 0%, #764ba2 100%));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            letter-spacing: -0.5px;
        }
        .stats-container {
            display: flex;
            gap: 24px;
            flex-wrap: wrap;
        }
        .stat-card {
            flex: 1;
            min-width: 280px;
            background: var(--bg-card, white);
            border-radius: var(--border-radius, 20px);
            padding: 36px 40px;
            box-shadow: var(--shadow, 0 6px 20px rgba(0,0,0,0.12));
            text-align: center;
        }
        .stat-label {
            font-size: 24px;
            color: var(--text-secondary, #666);
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 16px;
            font-weight: 600;
        }
        .stat-value {
            font-size: 72px;
            font-weight: 900;
            color: var(--text-primary, #333);
            margin-bottom: 14px;
            background: var(--value-gradient, linear-gradient(135deg, #667eea 0%, #764ba2 100%));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            line-height: 1.1;
        }
        .stat-change {
            font-size: 27px;
            font-weight: 700;
        }
        .stat-change.positive { color: #10b981; }
        .stat-change.negative { color: #ef4444; }
        .stat-change.neutral { color: var(--text-secondary, #666); }
    </style>
</head>
<body>
    {{TITLE_HTML}}
    <div class="stats-container">
        {{STATS_HTML}}
    </div>
</body>
</html>
```

### templates/table.html

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            padding: 24px;
            background: #f5f5f5;
            font-size: 27px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }
        {{THEME_CSS}}
        .container {
            width: 100%;
            max-width: 100%;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .page-title {
            font-size: 42px;
            font-weight: 800;
            color: var(--text-primary, #333);
            margin-bottom: 24px;
            text-align: center;
            background: var(--title-gradient, linear-gradient(135deg, #667eea 0%, #764ba2 100%));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            letter-spacing: -0.5px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            background: var(--bg-card, white);
            border-radius: var(--border-radius, 16px);
            overflow: hidden;
            box-shadow: var(--shadow, 0 4px 16px rgba(0,0,0,0.12));
            margin: 0 auto;
        }
        th {
            background: var(--bg-header, #667eea);
            color: var(--text-header, white);
            padding: 24px 28px;
            text-align: left;
            font-weight: 700;
            font-size: 30px;
            letter-spacing: 0.3px;
        }
        td {
            padding: 22px 28px;
            border-bottom: 2px solid var(--border-color, #eee);
            color: var(--text-primary, #333);
            font-size: 27px;
            line-height: 1.4;
        }
        tr:last-child td {
            border-bottom: none;
        }
        tr:hover td {
            background: var(--bg-hover, #f8f9ff);
        }
    </style>
</head>
<body>
    <div class="container">
        {{TITLE_HTML}}
        <table>
            <thead>
                <tr>{{TABLE_HEADER}}</tr>
            </thead>
            <tbody>
                {{TABLE_BODY}}
            </tbody>
        </table>
    </div>
</body>
</html>
```

### themes/dark.css

```css
/* Dark Theme - Dark background, light text, subtle borders */
:root {
    --bg-card: #1e1e2f;
    --bg-header: #2d2d44;
    --bg-hover: #252538;
    --text-primary: #e8e8e8;
    --text-secondary: #a0a0b0;
    --text-header: #e8e8e8;
    --border-color: #3a3a50;
    --border-radius: 16px;
    --shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
    --value-gradient: linear-gradient(135deg, #818cf8 0%, #a78bfa 100%);
    --header-gradient: linear-gradient(135deg, #374151 0%, #1f2937 100%);
    --widget-bg: #252538;
    --table-header-bg: #374151;
    
    /* Typography scale - mobile optimized (match modern) */
    --font-size-base: 18px;
    --font-size-sm: 16px;
    --font-size-lg: 20px;
    --font-size-xl: 28px;
    --font-size-2xl: 36px;
    --font-size-stat: 56px;
    
    /* Spacing - touch-friendly */
    --spacing-xs: 8px;
    --spacing-sm: 12px;
    --spacing-md: 20px;
    --spacing-lg: 28px;
    --spacing-xl: 36px;
    
    /* Touch targets */
    --min-tap-size: 44px;
}

body {
    background: #12121c;
    font-size: var(--font-size-base);
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}

th {
    background: #374151 !important;
}

.stat-value {
    background: linear-gradient(135deg, #818cf8 0%, #a78bfa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
```

### themes/minimal.css

```css
/* Minimal Theme - Clean, mostly white, thin borders */
:root {
    --bg-card: white;
    --bg-header: #fafafa;
    --bg-hover: #f9f9f9;
    --text-primary: #222;
    --text-secondary: #888;
    --text-header: #333;
    --border-color: #e5e5e5;
    --border-radius: 6px;
    --shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
    --value-gradient: linear-gradient(135deg, #333 0%, #555 100%);
    --header-gradient: linear-gradient(135deg, #f8f8f8 0%, #f0f0f0 100%);
    --widget-bg: #fafafa;
    --table-header-bg: #f5f5f5;
}

body {
    background: #fefefe;
}

th {
    background: #f5f5f5 !important;
    color: #333 !important;
    border-bottom: 2px solid #e0e0e0;
}

.stat-value {
    background: none;
    -webkit-text-fill-color: #222;
    color: #222;
}

.dashboard-header {
    background: #f8f8f8 !important;
    color: #222 !important;
    border-bottom: 1px solid #e5e5e5;
}
```

### themes/modern.css

```css
/* Modern Theme - Purple/blue gradients, shadows, rounded corners */
/* Updated for mobile-first typography */
:root {
    --bg-card: white;
    --bg-header: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --bg-hover: #f8f9ff;
    --text-primary: #1a1a2e;
    --text-secondary: #555;
    --text-header: white;
    --border-color: #e8e8f0;
    --border-radius: 16px;
    --shadow: 0 4px 24px rgba(102, 126, 234, 0.18);
    --value-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --header-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --widget-bg: #fafbff;
    --table-header-bg: #667eea;
    
    /* Typography scale - mobile optimized */
    --font-size-base: 18px;
    --font-size-sm: 16px;
    --font-size-lg: 20px;
    --font-size-xl: 28px;
    --font-size-2xl: 36px;
    --font-size-stat: 56px;
    
    /* Spacing - touch-friendly */
    --spacing-xs: 8px;
    --spacing-sm: 12px;
    --spacing-md: 20px;
    --spacing-lg: 28px;
    --spacing-xl: 36px;
    
    /* Touch targets */
    --min-tap-size: 44px;
}

body {
    background: linear-gradient(135deg, #f5f7fa 0%, #e8ecf3 100%);
    font-size: var(--font-size-base);
    line-height: 1.5;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}

th {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    font-size: var(--font-size-base) !important;
}
```

