---
name: shadow-ai-monitor
description: Shadow AI Monitor - Enterprise-grade dashboard for tracking employee AI tool usage, data exposure risks, and PIPEDA compliance. Generates professional HTML dashboards with interactive drill-downs, compliance analysis, and PDF export. Perfect for CTOs and security teams monitoring ChatGPT, Claude, Gemini, Copilot, and other AI tools. Includes demo data generator for presentations.
---

# Shadow AI Monitor

A professional web dashboard system for tracking employee AI tool usage, identifying data exposure risks, and measuring PIPEDA compliance.

## What This Skill Does

Generates enterprise-grade HTML dashboards showing:

- 📊 **AI Tool Usage Analytics** - Track which tools employees use (ChatGPT, Claude, Gemini, Copilot, Midjourney, Grok, Perplexity, Cursor, GitHub Copilot)
- ⚠️ **Risk Analysis** - Classify data exposure as Low/Medium/High risk
- 📋 **Compliance Scoring** - PIPEDA compliance score (0-100) with detailed requirement breakdown
- 👥 **Employee Insights** - Anonymized usage patterns and heatmaps
- 📈 **Trend Tracking** - Daily usage trends and event logs
- 📄 **Board-Ready Reports** - PDF export with professional styling

## Perfect For

- **Security Teams** monitoring shadow AI adoption
- **CTOs** assessing compliance gaps
- **Legal/Compliance** teams tracking data exposure
- **Sales Teams** demoing AI governance products
- **Consultants** delivering AI risk assessments

## Quick Start

Generate a demo dashboard:

```bash
node scripts/generate_demo_data.js
node scripts/generate_dashboard.js shadow-ai-data.json
```

Open `shadow-ai-dashboard.html` in your browser.

## Features

### 🎯 Interactive Dashboard

**Click to Explore:**
- **Employee Bars** → See top 3 riskiest events, tools used, data categories, dates
- **Compliance Score** → View 5 PIPEDA requirements, pass/fail status, specific fixes
- **Export Button** → Generate PDF with letterhead styling

**Key Metrics:**
- PIPEDA compliance score (color-coded: green ≥85, yellow ≥70, red <70)
- Risk event breakdown (High/Medium/Low)
- Top 3 AI tools by usage
- Top 10 employees (anonymized)

**Visualizations:**
- Bar charts: Tool usage, employee activity
- Doughnut chart: Risk distribution
- Line chart: Daily trends
- Heat map: Employee usage intensity
- Scrollable event log (last 20 events, high-risk highlighted)

### 📋 Personalized Recommendations

Auto-generated advice based on actual data patterns:
- References specific employees and percentages
- Tool-specific recommendations (e.g., "ChatGPT accounts for 48% of usage")
- Compliance-specific action items
- Example: "Employee 5 generated 8 high-risk events involving client matters — review recommended"

### 🔒 PIPEDA Compliance Analysis

Detailed breakdown of 5 core requirements:
1. Consent for Collection
2. Limiting Use, Disclosure & Retention
3. Safeguards
4. Openness
5. Individual Access

Each shows:
- Pass/Fail status
- Requirement description
- Specific action items using your actual data

### 📊 Demo Data Generator

Creates realistic data for a 50-person Canadian organization:

**Configurable:**
- Company name (default: Morrison & Associates)
- Employee count
- AI tools tracked
- Data categories (Client Legal, Financial, Health, Personal, etc.)
- Risk distribution
- Time period (last 7 days default)

**Realistic Patterns:**
- Mix of 9 different AI tools
- Varied risk levels (~25% high, ~35% medium, ~40% low)
- Employee anonymization (Employee 1, Employee 2, etc.)
- Concerning patterns for demo impact

## Files

```
shadow-ai-monitor/
├── SKILL.md                        # This file
├── scripts/
│   ├── generate_demo_data.js      # Demo data generator
│   └── generate_dashboard.js      # HTML dashboard generator
```

## Installation

Via ClawHub:
```bash
clawhub install shadow-ai-monitor
```

Manual:
```bash
mkdir -p ~/.openclaw/skills
cd ~/.openclaw/skills
# Download and extract skill files
```

## Usage

### Basic Demo Dashboard

```bash
cd ~/.openclaw/workspace  # or your working directory
node ~/.openclaw/skills/shadow-ai-monitor/scripts/generate_demo_data.js
node ~/.openclaw/skills/shadow-ai-monitor/scripts/generate_dashboard.js shadow-ai-data.json
open shadow-ai-dashboard.html  # or double-click in Finder/Explorer
```

This generates:
- `shadow-ai-data.json` - Raw usage data
- `shadow-ai-dashboard.html` - Interactive dashboard

### Customizing Demo Data

Edit `scripts/generate_demo_data.js` to customize:

**Company Name:**
```javascript
const output = {
  company: 'Your Company Name',
  // ...
};
```

**Employee Count:**
```javascript
const employees = Array.from({ length: 100 }, (_, i) => ({
  id: `Employee ${i + 1}`,
  // ...
}));
```

**AI Tools Tracked:**
```javascript
const AI_TOOLS = [
  'ChatGPT', 'Claude', 'Gemini', 'Your-Custom-Tool'
];
```

**Data Categories:**
```javascript
const DATA_CATEGORIES = [
  { name: 'Your Category', risk: 'High' },
  // ...
];
```

### Automated Weekly Reports

Set up with OpenClaw cron:

```javascript
{
  "name": "Shadow AI Weekly Report",
  "schedule": {"kind": "cron", "expr": "0 9 * * 1", "tz": "America/Toronto"},
  "payload": {
    "kind": "agentTurn",
    "message": "Generate Shadow AI dashboard: 1) Run demo data generator 2) Generate dashboard 3) Send WhatsApp notification with metrics"
  },
  "sessionTarget": "isolated",
  "delivery": {"mode": "announce", "channel": "whatsapp"}
}
```

## Technical Details

### Data Structure

```json
{
  "generated": "2026-02-22T15:00:00Z",
  "company": "Morrison & Associates",
  "employeeCount": 50,
  "period": "Last 7 days",
  "events": [
    {
      "timestamp": "2026-02-22T10:30:00Z",
      "employee": "Employee 1",
      "employeeRole": "Senior Associate",
      "tool": "ChatGPT",
      "dataCategory": "Client Legal Matters",
      "risk": "High"
    }
  ],
  "metrics": {
    "totalEvents": 268,
    "topTools": [["ChatGPT", 89], ["Claude", 56]],
    "riskCounts": {"Low": 95, "Medium": 83, "High": 90},
    "complianceScore": 68,
    "recommendations": ["..."]
  }
}
```

### Risk Scoring

**High Risk:**
- Client legal matters
- Financial records
- Health information

**Medium Risk:**
- Personal information
- Internal memos
- Proprietary data

**Low Risk:**
- General questions
- Code templates
- Public research

### Compliance Score Calculation

```
Base: 100 points
Deduct: -2 points per % of high-risk events
Deduct: -0.5 points per % of medium-risk events
Range: 0-100
```

Example:
- 268 total events
- 90 high-risk (34%) → -68 points
- 83 medium-risk (31%) → -15.5 points
- **Score: 16/100**

### Dashboard Technology

- **Pure JavaScript** - No npm install required
- **Chart.js via CDN** - Loaded from jsDelivr
- **Dark Theme** - Professional enterprise styling
- **Responsive Design** - Works on desktop and tablet
- **Print-Optimized** - Clean PDF export with letterhead

## Use Cases

### 1. CTO Demo

**Script:**
> "This is Morrison & Associates, a 50-person law firm. Over 7 days, we detected 268 AI tool events. Their PIPEDA compliance score is 16/100 because 34% of interactions involved client legal matters and health records shared with unapproved AI tools."

*Click compliance score* → Show specific PIPEDA failures  
*Click Employee 38* → Show their risky events  
*Click Export* → Board-ready PDF

### 2. Security Assessment

Generate dashboard with your organization's data:
1. Monitor Slack/Teams/Email for AI tool mentions
2. Log to JSON format matching data structure
3. Run dashboard generator
4. Present findings to security team

### 3. Sales Presentation

Demo realistic data showing:
- Concerning compliance gaps
- Specific risk patterns
- Clear ROI through risk reduction
- Professional, board-ready output

### 4. Compliance Audit

Track progress over time:
- Generate weekly snapshots
- Compare compliance scores
- Identify trends (improving/worsening)
- Document remediation efforts

## Security & Privacy

✅ **No External API Calls** - All processing local  
✅ **No Data Collection** - Demo data never leaves your machine  
✅ **No Credentials Required** - Pure JavaScript execution  
✅ **Anonymized Data** - Employee IDs, no PII in demo  
✅ **Open Source** - Review all code before running

## Requirements

- **Node.js** (any recent version)
- **Web Browser** (Chrome, Firefox, Safari, Edge)
- **No npm packages** - Uses only Node.js built-ins

## Roadmap

Future enhancements:
- [ ] Real-time monitoring integration
- [ ] Multi-company comparison
- [ ] Historical trend analysis
- [ ] Custom compliance frameworks (GDPR, HIPAA, SOC 2)
- [ ] Email delivery of reports
- [ ] Slack/Teams integration
- [ ] Live data ingestion from DLP tools

## Support & Contribution

- **Issues:** Report bugs or request features on ClawHub
- **Questions:** OpenClaw Discord community
- **Contributions:** Submit improved visualizations, compliance frameworks, or data sources

## License

MIT - Free for personal and commercial use

## Credits

Built with OpenClaw by the automation engineering community.

---

**Version:** 1.0.0  
**Author:** Automation Engineers  
**Category:** Security, Compliance, Analytics  
**Tags:** AI monitoring, PIPEDA, compliance, security, dashboard

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "techcodecrafter",
  "slug": "shadow-ai-monitor",
  "displayName": "Shadow AI Monitor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771794269973,
    "commit": "https://github.com/openclaw/skills/commit/813559efec622f740eb7d6ab03d8a4adbb204e66"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "shadow-ai-monitor",
  "version": "1.0.0",
  "description": "Enterprise AI tool usage monitoring and PIPEDA compliance dashboard",
  "keywords": [
    "AI monitoring",
    "compliance",
    "PIPEDA",
    "security",
    "dashboard",
    "ChatGPT",
    "analytics"
  ],
  "author": "Automation Engineers",
  "license": "MIT",
  "engines": {
    "node": ">=14.0.0"
  },
  "scripts": {
    "generate": "node scripts/generate_demo_data.js && node scripts/generate_dashboard.js shadow-ai-data.json"
  }
}
```

### scripts/generate_dashboard.js

```javascript
#!/usr/bin/env node

/**
 * Shadow AI Monitor - Dashboard Generator (Enterprise Edition)
 * Creates HTML dashboard from data JSON
 */

const fs = require('fs');
const path = require('path');

// Read data file
const dataPath = process.argv[2] || path.join(process.cwd(), 'shadow-ai-data.json');

if (!fs.existsSync(dataPath)) {
  console.error(`❌ Data file not found: ${dataPath}`);
  process.exit(1);
}

const data = JSON.parse(fs.readFileSync(dataPath, 'utf8'));

// Generate HTML
function generateHTML(data) {
  const { company, employeeCount, period, events, metrics } = data;
  const { totalEvents, topTools, riskCounts, topEmployees, dailyUsage, complianceScore, recommendations } = metrics;
  
  // Prepare chart data
  const toolLabels = topTools.map(t => t[0]);
  const toolData = topTools.map(t => t[1]);
  
  const riskLabels = ['Low', 'Medium', 'High'];
  const riskData = [riskCounts.Low, riskCounts.Medium, riskCounts.High];
  const riskColors = ['#4ade80', '#fbbf24', '#ef4444'];
  
  const employeeLabels = topEmployees.map(e => e[0]);
  const employeeData = topEmployees.map(e => e[1]);
  
  const dailyLabels = Object.keys(dailyUsage).sort();
  const dailyData = dailyLabels.map(d => dailyUsage[d]);
  
  // Compliance color
  let complianceColor = '#ef4444'; // red
  if (complianceScore >= 70) complianceColor = '#fbbf24'; // yellow
  if (complianceScore >= 85) complianceColor = '#4ade80'; // green
  
  // Generate personalized recommendations
  const personalizedRecs = [];
  
  // Find top offender
  const topEmployee = topEmployees[0];
  const topEmployeeEvents = events.filter(e => e.employee === topEmployee[0]);
  const topEmployeeHighRisk = topEmployeeEvents.filter(e => e.risk === 'High').length;
  
  if (topEmployeeHighRisk >= 5) {
    personalizedRecs.push(`${topEmployee[0]} generated ${topEmployeeHighRisk} high-risk events this week involving sensitive data — immediate review and retraining recommended.`);
  }
  
  // Tool-specific recommendation
  const topToolName = topTools[0][0];
  const topToolCount = topTools[0][1];
  const topToolPct = Math.round((topToolCount / totalEvents) * 100);
  
  if (topToolPct > 30) {
    personalizedRecs.push(`${topToolName} accounts for ${topToolPct}% of all AI tool usage at ${company}. Deploy enterprise agreement or implement approved alternatives to ensure data residency compliance.`);
  }
  
  // High risk percentage
  const highRiskPct = Math.round((riskCounts.High / totalEvents) * 100);
  if (highRiskPct > 20) {
    personalizedRecs.push(`${highRiskPct}% of AI interactions at ${company} involve high-risk data categories (client matters, health records, financial info). Implement data classification policy and DLP monitoring immediately.`);
  }
  
  // Compliance-specific
  if (complianceScore < 50) {
    personalizedRecs.push(`${company}'s PIPEDA compliance score of ${complianceScore}/100 indicates critical gaps in AI governance. Review the compliance breakdown to address specific requirement failures.`);
  }
  
  // General if not enough specific ones
  while (personalizedRecs.length < 3) {
    if (personalizedRecs.length === 0) {
      personalizedRecs.push('Deploy browser extension to monitor and log AI tool usage in real-time across all endpoints.');
    } else if (personalizedRecs.length === 1) {
      personalizedRecs.push('Establish AI Acceptable Use Policy and require all employees to complete mandatory training within 30 days.');
    } else {
      personalizedRecs.push('Schedule quarterly audits of AI tool usage patterns to identify emerging risks and compliance gaps.');
    }
  }
  
  // Last 20 events for table
  const recentEvents = events.slice(0, 20);
  
  // PIPEDA requirements
  const pipedaRequirements = [
    {
      id: 'P1',
      name: 'Consent for Collection',
      status: complianceScore > 70 ? 'pass' : 'fail',
      description: 'Organizations must obtain meaningful consent before collecting personal information.',
      fix: `Implement AI tool usage consent form. Require ${company} employees to acknowledge that AI tool interactions may be monitored and that they must not share client personal information without explicit consent.`
    },
    {
      id: 'P2',
      name: 'Limiting Use, Disclosure & Retention',
      status: complianceScore > 60 ? 'pass' : 'fail',
      description: 'Personal information must only be used for specified purposes.',
      fix: `Your data shows ${riskCounts.High} high-risk events where sensitive data was shared with AI tools. Create AI Acceptable Use Policy defining approved tools and prohibited data categories.`
    },
    {
      id: 'P3',
      name: 'Safeguards',
      status: complianceScore > 50 ? 'pass' : 'fail',
      description: 'Organizations must protect personal information with security safeguards.',
      fix: `Deploy DLP (Data Loss Prevention) monitoring on AI tool domains. ${topToolName} alone has ${topToolCount} interactions — none are currently monitored for data leakage.`
    },
    {
      id: 'P4',
      name: 'Openness',
      status: complianceScore > 40 ? 'pass' : 'fail',
      description: 'Organizations must be transparent about their personal information management practices.',
      fix: `Create public-facing AI usage disclosure statement. Document which AI tools ${company} uses, what data flows to them, and how client information is protected.`
    },
    {
      id: 'P5',
      name: 'Individual Access',
      status: complianceScore > 30 ? 'pass' : 'fail',
      description: 'Individuals have the right to access and correct their personal information.',
      fix: `Establish process for clients to request disclosure of any AI tool interactions involving their data. Currently no audit trail exists for ${riskCounts.High} high-risk events.`
    }
  ];
  
  // Prepare employee drill-down data
  const employeeDrilldown = {};
  topEmployees.forEach(([emp, count]) => {
    const empEvents = events.filter(e => e.employee === emp);
    const highRiskEvents = empEvents
      .filter(e => e.risk === 'High')
      .slice(0, 3)
      .map(e => ({
        tool: e.tool,
        category: e.dataCategory,
        date: new Date(e.timestamp).toLocaleDateString(),
        risk: e.risk
      }));
    
    const riskBreakdown = {
      High: empEvents.filter(e => e.risk === 'High').length,
      Medium: empEvents.filter(e => e.risk === 'Medium').length,
      Low: empEvents.filter(e => e.risk === 'Low').length
    };
    
    employeeDrilldown[emp] = {
      total: count,
      riskBreakdown,
      topRiskyEvents: highRiskEvents.length > 0 ? highRiskEvents : empEvents.slice(0, 3).map(e => ({
        tool: e.tool,
        category: e.dataCategory,
        date: new Date(e.timestamp).toLocaleDateString(),
        risk: e.risk
      }))
    };
  });
  
  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Shadow AI Monitor - ${company}</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }
    
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans-serif;
      background: #0a0a0a;
      color: #e5e5e5;
      padding: 2rem;
      line-height: 1.6;
    }
    
    .container {
      max-width: 1400px;
      margin: 0 auto;
    }
    
    header {
      margin-bottom: 3rem;
      border-bottom: 2px solid #27272a;
      padding-bottom: 1.5rem;
      position: relative;
    }
    
    .export-btn {
      position: absolute;
      top: 0;
      right: 0;
      background: #3b82f6;
      color: white;
      border: none;
      padding: 0.75rem 1.5rem;
      border-radius: 8px;
      font-size: 1rem;
      font-weight: 600;
      cursor: pointer;
      transition: background 0.2s;
      display: flex;
      align-items: center;
      gap: 0.5rem;
    }
    
    .export-btn:hover {
      background: #2563eb;
    }
    
    h1 {
      font-size: 2.5rem;
      font-weight: 700;
      margin-bottom: 0.5rem;
      color: #fafafa;
    }
    
    .subtitle {
      color: #a1a1aa;
      font-size: 1.1rem;
    }
    
    .meta {
      display: flex;
      gap: 2rem;
      margin-top: 1rem;
      color: #71717a;
      font-size: 0.95rem;
    }
    
    .stats-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
      gap: 1.5rem;
      margin-bottom: 3rem;
    }
    
    .stat-card {
      background: #18181b;
      border: 1px solid #27272a;
      border-radius: 12px;
      padding: 1.5rem;
      transition: border-color 0.2s;
    }
    
    .stat-card:hover {
      border-color: #3f3f46;
    }
    
    .stat-card.clickable {
      cursor: pointer;
    }
    
    .stat-card.clickable:hover {
      border-color: #3b82f6;
      transform: translateY(-2px);
      transition: all 0.2s;
    }
    
    .stat-label {
      color: #a1a1aa;
      font-size: 0.9rem;
      margin-bottom: 0.5rem;
    }
    
    .stat-value {
      font-size: 2.5rem;
      font-weight: 700;
      color: #fafafa;
    }
    
    .stat-value.large {
      font-size: 3.5rem;
    }
    
    .compliance-score {
      color: ${complianceColor};
    }
    
    .charts-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
      gap: 2rem;
      margin-bottom: 3rem;
    }
    
    .chart-card {
      background: #18181b;
      border: 1px solid #27272a;
      border-radius: 12px;
      padding: 1.5rem;
    }
    
    .chart-title {
      font-size: 1.25rem;
      font-weight: 600;
      margin-bottom: 1.5rem;
      color: #fafafa;
    }
    
    .chart-container {
      position: relative;
      height: 300px;
    }
    
    .recommendations {
      background: #18181b;
      border: 1px solid #27272a;
      border-radius: 12px;
      padding: 2rem;
      margin-bottom: 3rem;
    }
    
    .recommendations h2 {
      font-size: 1.5rem;
      margin-bottom: 1.5rem;
      color: #fafafa;
    }
    
    .recommendation {
      background: #0a0a0a;
      border-left: 3px solid #ef4444;
      padding: 1rem 1.5rem;
      margin-bottom: 1rem;
      border-radius: 4px;
      color: #d4d4d8;
    }
    
    .recommendation:last-child {
      margin-bottom: 0;
    }
    
    .heatmap {
      background: #18181b;
      border: 1px solid #27272a;
      border-radius: 12px;
      padding: 2rem;
      margin-bottom: 3rem;
    }
    
    .heatmap h2 {
      font-size: 1.5rem;
      margin-bottom: 1.5rem;
      color: #fafafa;
    }
    
    .heatmap-grid {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 0.5rem;
      max-width: 600px;
    }
    
    .heatmap-cell {
      background: #27272a;
      padding: 1rem;
      border-radius: 6px;
      text-align: center;
      font-size: 0.85rem;
      transition: background 0.2s;
    }
    
    .heatmap-cell:hover {
      background: #3f3f46;
    }
    
    .heatmap-cell-label {
      color: #a1a1aa;
      margin-bottom: 0.25rem;
    }
    
    .heatmap-cell-value {
      color: #fafafa;
      font-weight: 600;
      font-size: 1.1rem;
    }
    
    .heatmap-cell.high {
      background: #7f1d1d;
    }
    
    .heatmap-cell.medium {
      background: #78350f;
    }
    
    .heatmap-cell.low {
      background: #14532d;
    }
    
    /* Event Log Table */
    .event-log {
      background: #18181b;
      border: 1px solid #27272a;
      border-radius: 12px;
      padding: 2rem;
      margin-bottom: 3rem;
    }
    
    .event-log h2 {
      font-size: 1.5rem;
      margin-bottom: 1.5rem;
      color: #fafafa;
    }
    
    .table-container {
      overflow-x: auto;
      max-height: 500px;
      overflow-y: auto;
    }
    
    table {
      width: 100%;
      border-collapse: collapse;
    }
    
    thead {
      position: sticky;
      top: 0;
      background: #0a0a0a;
      z-index: 10;
    }
    
    th {
      text-align: left;
      padding: 1rem;
      color: #a1a1aa;
      font-weight: 600;
      font-size: 0.9rem;
      border-bottom: 2px solid #27272a;
    }
    
    td {
      padding: 1rem;
      border-bottom: 1px solid #27272a;
      font-size: 0.95rem;
    }
    
    tr:hover {
      background: #27272a;
    }
    
    tr.high-risk {
      background: rgba(127, 29, 29, 0.3);
    }
    
    tr.high-risk:hover {
      background: rgba(127, 29, 29, 0.5);
    }
    
    .risk-badge {
      display: inline-block;
      padding: 0.25rem 0.75rem;
      border-radius: 12px;
      font-size: 0.85rem;
      font-weight: 600;
    }
    
    .risk-badge.low {
      background: #14532d;
      color: #4ade80;
    }
    
    .risk-badge.medium {
      background: #78350f;
      color: #fbbf24;
    }
    
    .risk-badge.high {
      background: #7f1d1d;
      color: #ef4444;
    }
    
    /* Modal Styles */
    .modal {
      display: none;
      position: fixed;
      z-index: 1000;
      left: 0;
      top: 0;
      width: 100%;
      height: 100%;
      background: rgba(0, 0, 0, 0.8);
      backdrop-filter: blur(4px);
    }
    
    .modal.active {
      display: flex;
      align-items: center;
      justify-content: center;
    }
    
    .modal-content {
      background: #18181b;
      border: 1px solid #27272a;
      border-radius: 16px;
      padding: 2rem;
      max-width: 600px;
      width: 90%;
      max-height: 80vh;
      overflow-y: auto;
      position: relative;
    }
    
    .modal-close {
      position: absolute;
      top: 1rem;
      right: 1rem;
      background: none;
      border: none;
      color: #a1a1aa;
      font-size: 1.5rem;
      cursor: pointer;
      padding: 0.5rem;
      line-height: 1;
    }
    
    .modal-close:hover {
      color: #fafafa;
    }
    
    .modal h2 {
      font-size: 1.75rem;
      margin-bottom: 1rem;
      color: #fafafa;
    }
    
    .modal h3 {
      font-size: 1.25rem;
      margin-top: 1.5rem;
      margin-bottom: 0.75rem;
      color: #fafafa;
    }
    
    .modal-section {
      margin-bottom: 1.5rem;
    }
    
    .modal-stat {
      display: flex;
      justify-content: space-between;
      padding: 0.75rem;
      background: #0a0a0a;
      border-radius: 6px;
      margin-bottom: 0.5rem;
    }
    
    .event-item {
      background: #0a0a0a;
      padding: 1rem;
      border-radius: 6px;
      margin-bottom: 0.75rem;
      border-left: 3px solid #ef4444;
    }
    
    .event-item.medium {
      border-left-color: #fbbf24;
    }
    
    .event-item.low {
      border-left-color: #4ade80;
    }
    
    .event-meta {
      display: flex;
      gap: 1rem;
      font-size: 0.85rem;
      color: #a1a1aa;
      margin-top: 0.5rem;
    }
    
    .pipeda-req {
      background: #0a0a0a;
      padding: 1.25rem;
      border-radius: 8px;
      margin-bottom: 1rem;
      border-left: 4px solid #ef4444;
    }
    
    .pipeda-req.pass {
      border-left-color: #4ade80;
    }
    
    .pipeda-req-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.75rem;
    }
    
    .pipeda-req-title {
      font-size: 1.1rem;
      font-weight: 600;
      color: #fafafa;
    }
    
    .pipeda-status {
      padding: 0.25rem 0.75rem;
      border-radius: 12px;
      font-size: 0.85rem;
      font-weight: 600;
    }
    
    .pipeda-status.pass {
      background: #14532d;
      color: #4ade80;
    }
    
    .pipeda-status.fail {
      background: #7f1d1d;
      color: #ef4444;
    }
    
    .pipeda-desc {
      color: #a1a1aa;
      font-size: 0.9rem;
      margin-bottom: 0.75rem;
    }
    
    .pipeda-fix {
      color: #d4d4d8;
      font-size: 0.95rem;
      background: rgba(59, 130, 246, 0.1);
      padding: 0.75rem;
      border-radius: 6px;
      margin-top: 0.75rem;
    }
    
    .pipeda-fix strong {
      color: #3b82f6;
    }
    
    footer {
      text-align: center;
      color: #71717a;
      padding-top: 2rem;
      border-top: 1px solid #27272a;
      margin-top: 3rem;
    }
    
    @media print {
      body {
        background: white;
        color: black;
      }
      
      .export-btn {
        display: none;
      }
      
      header {
        border-bottom: 2px solid #e5e5e5;
      }
      
      header::before {
        content: "${company}";
        display: block;
        font-size: 1.5rem;
        font-weight: 700;
        color: #3b82f6;
        margin-bottom: 1rem;
        padding-bottom: 1rem;
        border-bottom: 3px solid #3b82f6;
      }
      
      .stat-card, .chart-card, .recommendations, .heatmap, .event-log {
        background: white;
        border: 1px solid #e5e5e5;
        page-break-inside: avoid;
      }
      
      .modal {
        display: none !important;
      }
    }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <button class="export-btn" onclick="window.print()">
        <span>📄</span>
        <span>Export to PDF</span>
      </button>
      <h1>🔍 Shadow AI Monitor</h1>
      <p class="subtitle">${company} - Employee AI Tool Usage Report</p>
      <div class="meta">
        <span>📅 Period: ${period}</span>
        <span>👥 Employees: ${employeeCount}</span>
        <span>📊 Total Events: ${totalEvents}</span>
        <span>⏰ Generated: ${new Date(data.generated).toLocaleString()}</span>
      </div>
    </header>
    
    <div class="stats-grid">
      <div class="stat-card clickable" onclick="showComplianceModal()">
        <div class="stat-label">PIPEDA Compliance Score 🔍</div>
        <div class="stat-value large compliance-score">${complianceScore}/100</div>
      </div>
      
      <div class="stat-card">
        <div class="stat-label">High Risk Events</div>
        <div class="stat-value" style="color: #ef4444">${riskCounts.High}</div>
      </div>
      
      <div class="stat-card">
        <div class="stat-label">Medium Risk Events</div>
        <div class="stat-value" style="color: #fbbf24">${riskCounts.Medium}</div>
      </div>
      
      <div class="stat-card">
        <div class="stat-label">Low Risk Events</div>
        <div class="stat-value" style="color: #4ade80">${riskCounts.Low}</div>
      </div>
    </div>
    
    <div class="recommendations">
      <h2>⚠️ Top 3 Recommendations for ${company}</h2>
      ${personalizedRecs.map((rec, i) => `
        <div class="recommendation">
          <strong>${i + 1}.</strong> ${rec}
        </div>
      `).join('')}
    </div>
    
    <div class="charts-grid">
      <div class="chart-card">
        <div class="chart-title">Top 3 AI Tools</div>
        <div class="chart-container">
          <canvas id="toolsChart"></canvas>
        </div>
      </div>
      
      <div class="chart-card">
        <div class="chart-title">Risk Distribution</div>
        <div class="chart-container">
          <canvas id="riskChart"></canvas>
        </div>
      </div>
      
      <div class="chart-card">
        <div class="chart-title">Daily Usage Trend</div>
        <div class="chart-container">
          <canvas id="dailyChart"></canvas>
        </div>
      </div>
      
      <div class="chart-card">
        <div class="chart-title">Top 10 Employees (Click for Details)</div>
        <div class="chart-container">
          <canvas id="employeeChart"></canvas>
        </div>
      </div>
    </div>
    
    <div class="event-log">
      <h2>📋 Recent Activity Log (Last 20 Events)</h2>
      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>Date</th>
              <th>Employee</th>
              <th>AI Tool</th>
              <th>Data Category</th>
              <th>Risk Level</th>
            </tr>
          </thead>
          <tbody>
            ${recentEvents.map(event => `
              <tr class="${event.risk.toLowerCase()}-risk">
                <td>${new Date(event.timestamp).toLocaleString()}</td>
                <td>${event.employee}</td>
                <td>${event.tool}</td>
                <td>${event.dataCategory}</td>
                <td><span class="risk-badge ${event.risk.toLowerCase()}">${event.risk}</span></td>
              </tr>
            `).join('')}
          </tbody>
        </table>
      </div>
    </div>
    
    <div class="heatmap">
      <h2>📊 Employee Usage Heatmap (Top 10)</h2>
      <div class="heatmap-grid">
        ${topEmployees.map(([emp, count]) => {
          let riskClass = 'low';
          if (count > totalEvents * 0.1) riskClass = 'high';
          else if (count > totalEvents * 0.05) riskClass = 'medium';
          
          return `
            <div class="heatmap-cell ${riskClass}">
              <div class="heatmap-cell-label">${emp}</div>
              <div class="heatmap-cell-value">${count}</div>
            </div>
          `;
        }).join('')}
      </div>
    </div>
    
    <footer>
      <p>Shadow AI Monitor - Enterprise Edition</p>
      <p>Built with OpenClaw | For ${company}</p>
    </footer>
  </div>
  
  <!-- Employee Drill-down Modal -->
  <div id="employeeModal" class="modal">
    <div class="modal-content">
      <button class="modal-close" onclick="closeEmployeeModal()">×</button>
      <h2 id="modalEmployeeName"></h2>
      
      <div class="modal-section">
        <h3>Risk Breakdown</h3>
        <div class="modal-stat">
          <span style="color: #ef4444">High Risk</span>
          <span id="modalHighRisk"></span>
        </div>
        <div class="modal-stat">
          <span style="color: #fbbf24">Medium Risk</span>
          <span id="modalMediumRisk"></span>
        </div>
        <div class="modal-stat">
          <span style="color: #4ade80">Low Risk</span>
          <span id="modalLowRisk"></span>
        </div>
      </div>
      
      <div class="modal-section">
        <h3>Top 3 Riskiest Events This Week</h3>
        <div id="modalEvents"></div>
      </div>
    </div>
  </div>
  
  <!-- Compliance Modal -->
  <div id="complianceModal" class="modal">
    <div class="modal-content">
      <button class="modal-close" onclick="closeComplianceModal()">×</button>
      <h2>PIPEDA Compliance Analysis</h2>
      <p style="color: #a1a1aa; margin-bottom: 2rem;">
        Current Score: <strong style="color: ${complianceColor}">${complianceScore}/100</strong>
      </p>
      
      ${pipedaRequirements.map(req => `
        <div class="pipeda-req ${req.status}">
          <div class="pipeda-req-header">
            <span class="pipeda-req-title">${req.id}: ${req.name}</span>
            <span class="pipeda-status ${req.status}">${req.status === 'pass' ? '✓ Pass' : '✗ Fail'}</span>
          </div>
          <div class="pipeda-desc">${req.description}</div>
          ${req.status === 'fail' ? `
            <div class="pipeda-fix">
              <strong>Action Required:</strong> ${req.fix}
            </div>
          ` : ''}
        </div>
      `).join('')}
    </div>
  </div>
  
  <script>
    const employeeDrilldown = ${JSON.stringify(employeeDrilldown)};
    
    Chart.defaults.color = '#a1a1aa';
    Chart.defaults.borderColor = '#27272a';
    
    // Tools Chart
    new Chart(document.getElementById('toolsChart'), {
      type: 'bar',
      data: {
        labels: ${JSON.stringify(toolLabels)},
        datasets: [{
          label: 'Usage Count',
          data: ${JSON.stringify(toolData)},
          backgroundColor: '#3b82f6',
          borderRadius: 6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false }
        },
        scales: {
          y: { beginAtZero: true }
        }
      }
    });
    
    // Risk Chart
    new Chart(document.getElementById('riskChart'), {
      type: 'doughnut',
      data: {
        labels: ${JSON.stringify(riskLabels)},
        datasets: [{
          data: ${JSON.stringify(riskData)},
          backgroundColor: ${JSON.stringify(riskColors)},
          borderWidth: 0
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            position: 'bottom'
          }
        }
      }
    });
    
    // Daily Chart
    new Chart(document.getElementById('dailyChart'), {
      type: 'line',
      data: {
        labels: ${JSON.stringify(dailyLabels)},
        datasets: [{
          label: 'Events',
          data: ${JSON.stringify(dailyData)},
          borderColor: '#8b5cf6',
          backgroundColor: 'rgba(139, 92, 246, 0.1)',
          fill: true,
          tension: 0.4
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false }
        },
        scales: {
          y: { beginAtZero: true }
        }
      }
    });
    
    // Employee Chart with click handling
    const employeeChart = new Chart(document.getElementById('employeeChart'), {
      type: 'bar',
      data: {
        labels: ${JSON.stringify(employeeLabels)},
        datasets: [{
          label: 'Usage Count',
          data: ${JSON.stringify(employeeData)},
          backgroundColor: '#10b981',
          borderRadius: 6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        indexAxis: 'y',
        plugins: {
          legend: { display: false }
        },
        scales: {
          x: { beginAtZero: true }
        },
        onClick: (event, elements) => {
          if (elements.length > 0) {
            const index = elements[0].index;
            const employeeName = ${JSON.stringify(employeeLabels)}[index];
            showEmployeeModal(employeeName);
          }
        }
      }
    });
    
    // Modal functions
    function showEmployeeModal(employeeName) {
      const data = employeeDrilldown[employeeName];
      if (!data) return;
      
      document.getElementById('modalEmployeeName').textContent = employeeName + ' - Activity Details';
      document.getElementById('modalHighRisk').textContent = data.riskBreakdown.High;
      document.getElementById('modalMediumRisk').textContent = data.riskBreakdown.Medium;
      document.getElementById('modalLowRisk').textContent = data.riskBreakdown.Low;
      
      const eventsHTML = data.topRiskyEvents.map(event => \`
        <div class="event-item \${event.risk.toLowerCase()}">
          <div><strong>\${event.tool}</strong> - \${event.category}</div>
          <div class="event-meta">
            <span>📅 \${event.date}</span>
            <span class="risk-badge \${event.risk.toLowerCase()}">\${event.risk} Risk</span>
          </div>
        </div>
      \`).join('');
      
      document.getElementById('modalEvents').innerHTML = eventsHTML;
      document.getElementById('employeeModal').classList.add('active');
    }
    
    function closeEmployeeModal() {
      document.getElementById('employeeModal').classList.remove('active');
    }
    
    function showComplianceModal() {
      document.getElementById('complianceModal').classList.add('active');
    }
    
    function closeComplianceModal() {
      document.getElementById('complianceModal').classList.remove('active');
    }
    
    // Close modals on outside click
    window.onclick = function(event) {
      if (event.target.classList.contains('modal')) {
        event.target.classList.remove('active');
      }
    }
  </script>
</body>
</html>`;
}

// Generate and save HTML
const html = generateHTML(data);
const outputPath = path.join(process.cwd(), 'shadow-ai-dashboard.html');
fs.writeFileSync(outputPath, html);

console.log(`✅ Dashboard generated: ${outputPath}`);
console.log(`🌐 Open it in your browser: file://${outputPath}`);
```

### scripts/generate_demo_data.js

```javascript
#!/usr/bin/env node

/**
 * Shadow AI Monitor - Demo Data Generator
 * Generates realistic fake data for Morrison & Associates law firm
 */

const fs = require('fs');
const path = require('path');

const AI_TOOLS = [
  'ChatGPT', 'Claude', 'Gemini', 'Copilot', 'Midjourney', 
  'Grok', 'Perplexity', 'Cursor', 'GitHub Copilot'
];

const DATA_CATEGORIES = [
  { name: 'Client Legal Matters', risk: 'High' },
  { name: 'Financial Records', risk: 'High' },
  { name: 'Health Information', risk: 'High' },
  { name: 'Personal Information', risk: 'Medium' },
  { name: 'Internal Memos', risk: 'Medium' },
  { name: 'Case Research', risk: 'Low' },
  { name: 'General Questions', risk: 'Low' },
  { name: 'Code/Templates', risk: 'Low' }
];

const EMPLOYEE_ROLES = [
  'Partner', 'Senior Associate', 'Associate', 'Junior Associate',
  'Paralegal', 'Legal Assistant', 'IT Staff', 'Admin'
];

// Generate 50 employees
const employees = Array.from({ length: 50 }, (_, i) => ({
  id: `Employee ${i + 1}`,
  role: EMPLOYEE_ROLES[Math.floor(Math.random() * EMPLOYEE_ROLES.length)]
}));

// Generate events for the past 7 days
function generateEvents() {
  const events = [];
  const now = new Date();
  
  // Generate 150-300 events over 7 days
  const eventCount = 150 + Math.floor(Math.random() * 150);
  
  for (let i = 0; i < eventCount; i++) {
    const daysAgo = Math.floor(Math.random() * 7);
    const date = new Date(now);
    date.setDate(date.getDate() - daysAgo);
    
    const employee = employees[Math.floor(Math.random() * employees.length)];
    const tool = AI_TOOLS[Math.floor(Math.random() * AI_TOOLS.length)];
    const dataCategory = DATA_CATEGORIES[Math.floor(Math.random() * DATA_CATEGORIES.length)];
    
    // Weight toward concerning patterns
    const isHighRisk = Math.random() < 0.25; // 25% high risk
    const selectedCategory = isHighRisk 
      ? DATA_CATEGORIES.filter(c => c.risk === 'High')[Math.floor(Math.random() * 3)]
      : dataCategory;
    
    events.push({
      timestamp: date.toISOString(),
      employee: employee.id,
      employeeRole: employee.role,
      tool,
      dataCategory: selectedCategory.name,
      risk: selectedCategory.risk
    });
  }
  
  return events.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
}

// Calculate metrics
function calculateMetrics(events) {
  const toolCounts = {};
  const riskCounts = { Low: 0, Medium: 0, High: 0 };
  const employeeUsage = {};
  const dailyUsage = {};
  
  events.forEach(event => {
    // Tool counts
    toolCounts[event.tool] = (toolCounts[event.tool] || 0) + 1;
    
    // Risk counts
    riskCounts[event.risk]++;
    
    // Employee usage
    employeeUsage[event.employee] = (employeeUsage[event.employee] || 0) + 1;
    
    // Daily usage
    const date = event.timestamp.split('T')[0];
    dailyUsage[date] = (dailyUsage[date] || 0) + 1;
  });
  
  // Top 3 tools
  const topTools = Object.entries(toolCounts)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 3);
  
  // Top 10 employees
  const topEmployees = Object.entries(employeeUsage)
    .sort((a, b) => b[1] - a[1])
    .slice(0, 10);
  
  // Calculate PIPEDA compliance score (0-100)
  // Lower score for higher risk activity
  const totalEvents = events.length;
  const highRiskPct = (riskCounts.High / totalEvents) * 100;
  const mediumRiskPct = (riskCounts.Medium / totalEvents) * 100;
  
  // Base score of 100, deduct points for risk
  let complianceScore = 100;
  complianceScore -= highRiskPct * 2; // -2 points per % of high risk
  complianceScore -= mediumRiskPct * 0.5; // -0.5 points per % of medium risk
  complianceScore = Math.max(0, Math.min(100, Math.round(complianceScore)));
  
  // Generate recommendations based on patterns
  const recommendations = [];
  
  if (highRiskPct > 20) {
    recommendations.push('URGENT: 25% of AI tool usage involves high-risk data (client legal matters, health info). Implement data classification policy immediately.');
  }
  
  if (topTools[0][1] > totalEvents * 0.4) {
    recommendations.push(`${topTools[0][0]} accounts for ${Math.round(topTools[0][1]/totalEvents*100)}% of usage. Consider negotiating enterprise agreement or implementing approved alternatives.`);
  }
  
  const topEmployeeUsage = topEmployees[0][1];
  if (topEmployeeUsage > totalEvents * 0.15) {
    recommendations.push(`${topEmployees[0][0]} is responsible for ${Math.round(topEmployeeUsage/totalEvents*100)}% of all AI tool usage. Schedule training session on appropriate use policies.`);
  }
  
  if (riskCounts.High > 0) {
    recommendations.push('Enable DLP (Data Loss Prevention) monitoring for AI tool domains to prevent sensitive data leakage.');
  }
  
  if (recommendations.length < 3) {
    recommendations.push('Establish AI Acceptable Use Policy and require all employees to complete training.');
  }
  
  if (recommendations.length < 3) {
    recommendations.push('Deploy browser extension to monitor and log AI tool usage in real-time.');
  }
  
  return {
    totalEvents,
    topTools,
    riskCounts,
    topEmployees,
    dailyUsage,
    complianceScore,
    recommendations: recommendations.slice(0, 3)
  };
}

// Main execution
const events = generateEvents();
const metrics = calculateMetrics(events);

const output = {
  generated: new Date().toISOString(),
  company: 'Morrison & Associates',
  employeeCount: 50,
  period: 'Last 7 days',
  events,
  metrics
};

// Output path
const outputPath = path.join(process.cwd(), 'shadow-ai-data.json');
fs.writeFileSync(outputPath, JSON.stringify(output, null, 2));

console.log(`✅ Generated ${events.length} events for ${employees.length} employees`);
console.log(`📊 Compliance Score: ${metrics.complianceScore}/100`);
console.log(`⚠️  High Risk Events: ${metrics.riskCounts.High}`);
console.log(`📝 Output: ${outputPath}`);
```

