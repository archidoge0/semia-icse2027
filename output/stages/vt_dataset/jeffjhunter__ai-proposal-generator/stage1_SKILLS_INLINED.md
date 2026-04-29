---
name: ai-proposal-generator
description: Generate professional HTML proposals from meeting notes. Features 5 proposal styles (Corporate, Entrepreneur, Creative, Consultant, Minimal), 6+ color themes, and a Design Wizard for custom templates. Triggers on "create proposal", "proposal for [client]", "proposal wizard", "proposal from [notes]", "show proposal styles", "finalize proposal". Integrates with ai-meeting-notes for context. Outputs beautiful, responsive HTML ready to send or export as PDF.
---

# AI Proposal Generator

Generate professional, beautifully-designed HTML proposals from meeting notes in minutes.

## System Overview

```
Meeting Notes + Your Template + Color Theme = Professional HTML Proposal
```

## File Locations

```
proposals/
├── templates/           ← Style templates (markdown structure)
│   ├── corporate.md
│   ├── entrepreneur.md
│   ├── creative.md
│   ├── consultant.md
│   ├── minimal.md
│   └── custom/          ← User-created templates
├── themes/              ← Color themes (CSS)
│   ├── ocean-blue.css
│   ├── ember-orange.css
│   ├── forest-green.css
│   ├── slate-dark.css
│   ├── royal-purple.css
│   ├── trust-navy.css
│   └── custom/          ← User-created themes
├── generated/           ← Output proposals
│   ├── YYYY-MM-DD_client-name.md    ← Draft
│   └── YYYY-MM-DD_client-name.html  ← Final
└── SERVICES.md          ← User's pricing/packages
```

## Trigger Phrases

| Phrase | Action |
|--------|--------|
| `"create proposal for [client]"` | Generate proposal, pull from recent meeting notes |
| `"proposal from [file]"` | Generate from specific meeting notes file |
| `"proposal wizard"` | Launch Design Wizard to create/customize template |
| `"show proposal styles"` | Display all 5 styles with descriptions |
| `"show color themes"` | Display all color themes with previews |
| `"change style to [x]"` | Switch proposal style |
| `"change theme to [x]"` | Switch color theme |
| `"preview proposal"` | Show current draft |
| `"edit [section]"` | Modify specific section |
| `"finalize proposal"` | Generate final HTML |
| `"export pdf"` | Convert HTML to PDF |

## Proposal Styles

### 1. Corporate
**Tone:** Formal, structured, trust-building
**Best for:** Enterprise clients, B2B, government, large organizations
**Sections:** Cover Page, Executive Summary, Company Overview, Understanding Your Needs, Proposed Solution, Methodology, Project Team, Timeline, Investment, Terms, Appendix

### 2. Entrepreneur
**Tone:** Bold, direct, action-oriented
**Best for:** Startups, SMBs, fast-moving founders
**Sections:** The Problem, The Solution, What You Get, How It Works, Investment, Why Us, Let's Go

### 3. Creative
**Tone:** Visual, modern, portfolio-focused
**Best for:** Agencies, designers, marketing, creative services
**Sections:** The Vision, Your Challenges, Our Approach, The Work, Case Studies, Timeline, Investment, The Team, Next Steps

### 4. Consultant
**Tone:** Professional, advisory, expertise-led
**Best for:** Coaches, consultants, advisors, professional services
**Sections:** Situation Analysis, Key Challenges, Recommendations, Engagement Options, Expected Outcomes, Credentials, Investment, Next Steps

### 5. Minimal
**Tone:** Clean, simple, no-fluff
**Best for:** Freelancers, small projects, retainers, quick quotes
**Sections:** Project Overview, Scope, Timeline, Investment, Terms, Accept

## Color Themes

| Theme | Primary | Accent | Background | Vibe |
|-------|---------|--------|------------|------|
| **Ocean Blue** | `#0ea5e9` | `#0284c7` | Light | Professional, trustworthy |
| **Ember Orange** | `#ff6b35` | `#ff8c42` | Light/Dark | Bold, energetic |
| **Forest Green** | `#22c55e` | `#16a34a` | Light | Growth, natural |
| **Slate Dark** | `#1e293b` | `#475569` | Dark | Modern, sophisticated |
| **Royal Purple** | `#8b5cf6` | `#7c3aed` | Light | Creative, premium |
| **Trust Navy** | `#1e3a5f` | `#2563eb` | Light | Corporate, established |

## Design Wizard

Triggered by `"proposal wizard"` — 6-step guided template creation:

**Step 1 — Business Type:** Agency, Consulting, Tech, Freelance, Professional, Other
**Step 2 — Typical Clients:** Enterprise, SMB, Startups, Individuals, Mix
**Step 3 — Tone:** Formal, Friendly, Bold, Minimal
**Step 4 — Sections:** Multi-select from 12 options
**Step 5 — Style:** Recommend based on answers or let user choose
**Step 6 — Color Theme:** Select from 6 themes or custom

Output: Saves custom template to `proposals/templates/custom/[name].md`

### Wizard Output Format
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ TEMPLATE CREATED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📄 Name: [template-name]
🎨 Style: [style] | Theme: [theme]
📝 Sections: [list]

📁 Saved: proposals/templates/custom/[name].md
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## Proposal Generation

### Step 1: Gather Context
1. Search `meeting-notes/` for client name
2. Check `MEMORY.md` for client history
3. Load `proposals/SERVICES.md` for pricing
4. Ask user to fill gaps

### Step 2: Generate Draft
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📄 PROPOSAL DRAFT — [Client Name]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ Context: meeting-notes/[file]
✅ Template: [style] | Theme: [color]
✅ Pricing: [package]

📁 Draft: proposals/generated/[date]_[client].md

Commands: "show", "edit [section]", "preview html", "finalize"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Step 3: Edit & Refine
- `"edit executive summary"` → Rewrite section
- `"make it more formal"` → Adjust tone
- `"add testimonials"` → Insert section
- `"change price to $5,000"` → Update pricing

### Step 4: Finalize
Generate HTML using base template + theme CSS:
```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ PROPOSAL FINALIZED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📄 [Client] Proposal
📁 HTML: proposals/generated/[date]_[client].html

Ready to send, export PDF, or download.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## HTML Generation

### Base Template
Use `assets/proposal-template.html` as foundation:
- Inject markdown content converted to HTML
- Apply theme CSS variables
- Apply style-specific layout classes

### Style Classes
- `.proposal-corporate` — Serif headers, formal spacing, bordered sections
- `.proposal-entrepreneur` — Bold headers, high contrast, CTA-focused
- `.proposal-creative` — Asymmetric layout, visual emphasis, portfolio grid
- `.proposal-consultant` — Clean lines, advisory tone, option cards
- `.proposal-minimal` — Maximum whitespace, essential typography only

### Requirements
- Mobile-responsive
- Print-ready (clean page breaks)
- PDF-exportable

## SERVICES.md Template

```markdown
# Services & Pricing

## Packages

### Starter — $X,XXX/month
- [Deliverable]

### Growth — $X,XXX/month
- Everything in Starter
- [Additional]

### Scale — $X,XXX/month
- Everything in Growth
- [Additional]

## Terms
- Payment: [Net 15, 50% upfront, etc.]
```

## Integration

### From ai-meeting-notes
Extract: Client name, pain points, scope discussed, budget hints, timeline, decision makers

### To ai-daily-briefing
Pending proposals appear in briefing as action items

## Default Pairings

| Client Type | Style | Theme |
|-------------|-------|-------|
| Enterprise | Corporate | Trust Navy |
| Startup | Entrepreneur | Ember Orange |
| Agency | Creative | Royal Purple |
| SMB | Consultant | Ocean Blue |
| Quick project | Minimal | Slate Dark |

## Error Handling

**No meeting notes:** Offer to create from scratch or paste notes
**No SERVICES.md:** Help create or allow manual pricing
**No template:** Prompt wizard or suggest built-in style

## [Additional Markdown]

### assets/SERVICES-template.md

# Services & Pricing

> Customize this file with your actual services and pricing.
> The AI Proposal Generator pulls from this file automatically.

---

## Packages

### Starter — $2,000/month
- Service item 1
- Service item 2
- Service item 3
- Monthly reporting
- Email support

### Growth — $4,500/month
- Everything in Starter
- Additional service 1
- Additional service 2
- Weekly check-ins
- Priority support

### Scale — $8,000/month
- Everything in Growth
- Premium service 1
- Premium service 2
- Dedicated account manager
- 24/7 support

---

## Project-Based

### Discovery & Strategy — $3,500
- Stakeholder interviews
- Competitive analysis
- Strategic recommendations
- Presentation of findings
- Timeline: 2-3 weeks

### Full Implementation — $15,000
- Complete project scope
- Design and development
- Testing and QA
- Launch support
- Timeline: 6-8 weeks

### Audit & Optimization — $2,500
- Current state assessment
- Gap analysis
- Prioritized recommendations
- Implementation roadmap
- Timeline: 1-2 weeks

---

## Hourly / Retainer

### Consulting Rate
- $250/hour
- Minimum engagement: 4 hours
- Billed monthly in arrears

### Advisory Retainer
- $1,500/month
- Up to 8 hours included
- Priority scheduling
- Additional hours at $200/hr

---

## Add-Ons

| Add-On | Price | Description |
|--------|-------|-------------|
| Rush delivery | +25% | Expedited timeline |
| Additional revisions | $500/round | Beyond included revisions |
| Training session | $750 | 2-hour hands-on training |
| Documentation | $1,000 | Comprehensive handoff docs |

---

## Payment Terms

- **Retainers:** Due on the 1st of each month
- **Projects:** 50% upfront, 50% on completion
- **Hourly:** Net 15 from invoice date

## Commitment

- **Monthly packages:** 3-month minimum, then month-to-month
- **Projects:** Per statement of work
- **Retainers:** Month-to-month with 30 days notice

---

## Notes

- All prices in USD
- Prices valid for 30 days from proposal date
- Travel expenses billed separately if required
- Scope changes may affect pricing

### templates/consultant.md

# Advisory Engagement Proposal

**Client:** {{client_name}}
**Consultant:** {{company_name}}
**Date:** {{date}}

---

## Situation Analysis

{{situation_analysis}}

### Current State
{{current_state}}

### Desired Outcome
{{desired_outcome}}

---

## Key Challenges

Based on our assessment, the primary challenges are:

{{challenges}}

---

## Recommendations

{{recommendations}}

### Strategic Priorities
{{priorities}}

### Implementation Considerations
{{considerations}}

---

## Engagement Options

### Option A: {{option_a_name}}
**Investment:** {{option_a_price}}
**Duration:** {{option_a_duration}}

{{option_a_details}}

---

### Option B: {{option_b_name}}
**Investment:** {{option_b_price}}
**Duration:** {{option_b_duration}}

{{option_b_details}}

---

### Option C: {{option_c_name}}
**Investment:** {{option_c_price}}
**Duration:** {{option_c_duration}}

{{option_c_details}}

---

## Expected Outcomes

{{outcomes}}

### Key Performance Indicators
{{kpis}}

---

## About {{consultant_name}}

{{credentials}}

### Relevant Experience
{{experience}}

---

## Investment Summary

| Option | Investment | Duration | Best For |
|--------|------------|----------|----------|
{{options_table}}

### Terms
{{terms}}

---

## Next Steps

1. Select preferred engagement option
2. Schedule scoping call to finalize details
3. Execute agreement
4. Begin engagement: {{start_date}}

**To proceed:** {{cta}}

---

*This proposal is confidential and prepared exclusively for {{client_name}}.*

### templates/corporate.md

# {{company_name}}

---

## Proposal
### {{title}}

**Prepared for:** {{client_name}}
**Prepared by:** {{company_name}}
**Date:** {{date}}
**Valid Until:** {{valid_until}}

---

## Executive Summary

{{executive_summary}}

---

## About {{company_name}}

{{company_overview}}

---

## Understanding Your Needs

Based on our discussion on {{meeting_date}}, we understand that {{client_name}} is facing the following challenges:

{{pain_points}}

---

## Proposed Solution

To address these challenges, we recommend:

{{solution}}

---

## Methodology & Approach

Our proven process ensures successful delivery:

{{methodology}}

---

## Project Team

{{team}}

---

## Timeline & Milestones

| Phase | Deliverable | Timeline |
|-------|-------------|----------|
{{timeline_rows}}

---

## Investment

{{pricing}}

### Payment Terms
{{payment_terms}}

---

## Terms & Conditions

{{terms}}

---

## Next Steps

1. Review this proposal
2. Schedule follow-up call to discuss questions
3. Sign agreement and submit initial payment
4. Kickoff: {{start_date}}

**To proceed:** {{cta}}

---

*This proposal is confidential and intended solely for {{client_name}}.*
*Valid for {{validity_period}} from the date above.*

### templates/creative.md

# The Vision

## {{title}}

A creative partnership proposal for **{{client_name}}**

---

## Your Challenges

{{pain_points}}

We see you. We get it. And we know how to fix it.

---

## Our Approach

{{approach}}

### Our Philosophy
{{philosophy}}

---

## The Work

### Scope of Work

{{scope}}

### Deliverables

{{deliverables}}

---

## Case Studies

### {{case_study_1_title}}
{{case_study_1_description}}
**Result:** {{case_study_1_result}}

### {{case_study_2_title}}
{{case_study_2_description}}
**Result:** {{case_study_2_result}}

---

## Timeline

| Phase | What Happens | When |
|-------|--------------|------|
{{timeline_rows}}

---

## Investment

### {{package_name}} — {{price}}

{{package_details}}

**What's Included:**
{{inclusions}}

**Optional Add-ons:**
{{addons}}

---

## The Team

### Your dedicated crew

{{team}}

---

## Next Steps

Let's make something amazing together.

1. **Align** — Quick call to finalize details
2. **Agree** — Sign off and kick things off
3. **Create** — Watch the magic happen

{{cta}}

---

**{{company_name}}**
{{tagline}}

### templates/entrepreneur.md

# Let's Build Something Great

**A proposal for {{client_name}}**
{{date}}

---

## The Problem

{{pain_points}}

You need a partner who gets it. Who moves fast. Who delivers.

---

## The Solution

{{solution}}

No fluff. No endless meetings. Just results.

---

## What You Get

{{deliverables}}

---

## How It Works

**Week 1:** {{phase_1}}
**Week 2-3:** {{phase_2}}
**Week 4+:** {{phase_3}}

Simple. Fast. Effective.

---

## Investment

### {{package_name}}

**{{price}}**

{{package_details}}

---

## Why Us?

{{differentiators}}

---

## Let's Go

Ready to move?

1. Reply "yes" to this proposal
2. We'll send the agreement
3. Kickoff call scheduled within 48 hours

**{{cta}}**

---

*Questions? Reply to this email or call {{phone}}*

### templates/minimal.md

# Proposal

**{{client_name}} × {{company_name}}**
{{date}}

---

## Project

{{project_overview}}

---

## Scope

{{scope}}

---

## Timeline

{{timeline}}

---

## Investment

**{{price}}**

{{pricing_details}}

---

## Terms

{{terms}}

---

## Accept

To proceed, reply "approved" or sign below.

**Signature:** ________________________

**Date:** ________________________

---

*Valid for 14 days.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeffjhunter",
  "slug": "ai-proposal-generator",
  "displayName": "AI Proposal Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770160673517,
    "commit": "https://github.com/clawdbot/skills/commit/f0155e77a35dec8f73cd434138720ce0d4192de6"
  },
  "history": []
}
```

### assets/proposal-template.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{title}} — Proposal for {{client_name}}</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
    
    <style>
        /* ========================================
           BASE STYLES (All Themes)
           ======================================== */
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            line-height: 1.7;
            font-size: 16px;
        }
        
        .proposal-container {
            max-width: 800px;
            margin: 0 auto;
            padding: 0;
        }
        
        /* Header */
        .proposal-header {
            padding: 4rem 3rem;
            text-align: center;
        }
        
        .proposal-logo {
            max-height: 60px;
            margin-bottom: 2rem;
        }
        
        .proposal-title {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            line-height: 1.2;
        }
        
        .proposal-subtitle {
            font-size: 1.25rem;
            opacity: 0.9;
            margin-bottom: 2rem;
        }
        
        .proposal-meta {
            font-size: 0.9rem;
            opacity: 0.8;
        }
        
        .proposal-meta span {
            margin: 0 1rem;
        }
        
        /* Sections */
        .proposal-section {
            padding: 3rem;
            border-bottom: 1px solid var(--theme-border, #e5e5e5);
        }
        
        .proposal-section:last-child {
            border-bottom: none;
        }
        
        .proposal-section-title {
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 1.5rem;
            padding-bottom: 0.75rem;
        }
        
        .proposal-section p {
            margin-bottom: 1rem;
            color: var(--theme-text-secondary, #525252);
        }
        
        .proposal-section ul, .proposal-section ol {
            margin: 1rem 0 1rem 1.5rem;
            color: var(--theme-text-secondary, #525252);
        }
        
        .proposal-section li {
            margin-bottom: 0.5rem;
        }
        
        /* Highlight Blocks */
        .proposal-highlight {
            padding: 1.5rem;
            margin: 1.5rem 0;
            border-radius: 8px;
        }
        
        /* Tables */
        .proposal-table {
            width: 100%;
            border-collapse: collapse;
            margin: 1.5rem 0;
        }
        
        .proposal-table th,
        .proposal-table td {
            padding: 1rem;
            text-align: left;
        }
        
        .proposal-table th {
            font-weight: 600;
            font-size: 0.9rem;
        }
        
        .proposal-table td {
            border-bottom: 1px solid var(--theme-border, #e5e5e5);
        }
        
        /* Cards */
        .proposal-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
            margin: 1.5rem 0;
        }
        
        .proposal-card {
            padding: 2rem;
            border-radius: 12px;
            transition: all 0.3s ease;
        }
        
        .proposal-card h4 {
            font-size: 1.25rem;
            margin-bottom: 0.5rem;
        }
        
        .proposal-card .price {
            font-size: 2rem;
            font-weight: 700;
            margin: 1rem 0;
        }
        
        /* Pricing */
        .proposal-price {
            font-size: 2.5rem;
            font-weight: 800;
        }
        
        .proposal-price-period {
            font-size: 1rem;
            font-weight: 400;
            opacity: 0.7;
        }
        
        /* CTA */
        .proposal-cta {
            display: inline-block;
            padding: 1rem 2.5rem;
            border-radius: 8px;
            font-weight: 600;
            font-size: 1rem;
            text-decoration: none;
            transition: all 0.3s ease;
            border: none;
            cursor: pointer;
        }
        
        .proposal-cta-container {
            text-align: center;
            padding: 2rem 0;
        }
        
        /* Footer */
        .proposal-footer {
            padding: 2rem 3rem;
            text-align: center;
            font-size: 0.9rem;
        }
        
        /* ========================================
           STYLE: CORPORATE
           ======================================== */
        
        .proposal-corporate {
            font-family: 'Inter', serif;
        }
        
        .proposal-corporate .proposal-title {
            font-family: 'Playfair Display', serif;
        }
        
        .proposal-corporate .proposal-section-title {
            font-family: 'Playfair Display', serif;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            font-size: 1.25rem;
        }
        
        /* ========================================
           STYLE: ENTREPRENEUR
           ======================================== */
        
        .proposal-entrepreneur .proposal-title {
            font-size: 3rem;
            font-weight: 800;
            text-transform: uppercase;
        }
        
        .proposal-entrepreneur .proposal-section-title {
            font-weight: 800;
            font-size: 1.75rem;
        }
        
        .proposal-entrepreneur .proposal-cta {
            font-size: 1.25rem;
            padding: 1.25rem 3rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        
        /* ========================================
           STYLE: CREATIVE
           ======================================== */
        
        .proposal-creative .proposal-header {
            min-height: 60vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }
        
        .proposal-creative .proposal-title {
            font-size: 3.5rem;
            font-weight: 800;
            line-height: 1.1;
        }
        
        .proposal-creative .proposal-section {
            padding: 4rem 3rem;
        }
        
        .proposal-creative .proposal-section-title {
            font-size: 2rem;
        }
        
        /* ========================================
           STYLE: CONSULTANT
           ======================================== */
        
        .proposal-consultant .proposal-section-title {
            font-weight: 600;
            border-bottom-width: 1px;
        }
        
        .proposal-consultant .proposal-cards {
            grid-template-columns: 1fr;
        }
        
        .proposal-consultant .proposal-card {
            display: grid;
            grid-template-columns: 1fr auto;
            align-items: center;
            gap: 2rem;
        }
        
        /* ========================================
           STYLE: MINIMAL
           ======================================== */
        
        .proposal-minimal {
            font-family: 'JetBrains Mono', monospace;
        }
        
        .proposal-minimal .proposal-header {
            padding: 3rem;
            text-align: left;
        }
        
        .proposal-minimal .proposal-title {
            font-size: 1.5rem;
            font-weight: 500;
            text-transform: lowercase;
        }
        
        .proposal-minimal .proposal-section {
            padding: 2rem 3rem;
        }
        
        .proposal-minimal .proposal-section-title {
            font-size: 1rem;
            font-weight: 500;
            text-transform: lowercase;
            border-bottom: none;
            margin-bottom: 1rem;
        }
        
        .proposal-minimal .proposal-cta {
            font-family: 'JetBrains Mono', monospace;
            padding: 0.75rem 1.5rem;
        }
        
        /* ========================================
           PRINT STYLES
           ======================================== */
        
        @media print {
            .proposal-container {
                max-width: 100%;
            }
            
            .proposal-section {
                page-break-inside: avoid;
            }
            
            .proposal-header {
                page-break-after: avoid;
            }
            
            .proposal-cta {
                display: none;
            }
        }
        
        /* ========================================
           RESPONSIVE
           ======================================== */
        
        @media (max-width: 768px) {
            .proposal-header {
                padding: 2rem 1.5rem;
            }
            
            .proposal-title {
                font-size: 2rem;
            }
            
            .proposal-section {
                padding: 2rem 1.5rem;
            }
            
            .proposal-cards {
                grid-template-columns: 1fr;
            }
            
            .proposal-meta span {
                display: block;
                margin: 0.25rem 0;
            }
        }
        
        /* ========================================
           THEME CSS (Injected)
           ======================================== */
        
        {{theme_css}}
    </style>
</head>
<body class="{{dark_mode}}">
    <div class="proposal-container proposal-{{style}}">
        
        <!-- Header -->
        <header class="proposal-header">
            {{#if logo}}
            <img src="{{logo}}" alt="{{company_name}}" class="proposal-logo">
            {{/if}}
            <h1 class="proposal-title">{{title}}</h1>
            <p class="proposal-subtitle">Prepared for {{client_name}}</p>
            <p class="proposal-meta">
                <span>{{date}}</span>
                <span>•</span>
                <span>Valid until {{valid_until}}</span>
            </p>
        </header>
        
        <!-- Content Sections -->
        {{content}}
        
        <!-- CTA -->
        <div class="proposal-cta-container">
            <a href="{{cta_link}}" class="proposal-cta">{{cta_text}}</a>
        </div>
        
        <!-- Footer -->
        <footer class="proposal-footer">
            <p>{{company_name}} — {{tagline}}</p>
            <p>{{contact_info}}</p>
        </footer>
        
    </div>
</body>
</html>
```

### examples/corporate-trust-navy.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enterprise Consulting Services — Proposal for Meridian Corp</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --primary: #1e3a5f;
            --primary-dark: #172e4d;
            --primary-light: #e0f2fe;
            --accent: #2563eb;
            --bg: #ffffff;
            --bg-alt: #f8fafc;
            --text: #0f172a;
            --text-secondary: #334155;
            --border: #cbd5e1;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Inter', sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.7;
        }

        .container {
            max-width: 800px;
            margin: 0 auto;
        }

        /* Header */
        header {
            background: var(--primary);
            color: white;
            padding: 4rem 3rem;
        }

        .logo {
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 3rem;
            letter-spacing: 0.05em;
        }

        header h1 {
            font-family: 'Playfair Display', serif;
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            line-height: 1.2;
        }

        header .subtitle {
            font-size: 1.1rem;
            opacity: 0.9;
            margin-bottom: 2rem;
        }

        .meta-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1rem;
            font-size: 0.9rem;
            opacity: 0.85;
            border-top: 1px solid rgba(255,255,255,0.2);
            padding-top: 2rem;
            margin-top: 2rem;
        }

        .meta-item label {
            display: block;
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            opacity: 0.7;
            margin-bottom: 0.25rem;
        }

        /* Sections */
        section {
            padding: 3rem;
            border-bottom: 1px solid var(--border);
        }

        section h2 {
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            font-weight: 700;
            color: var(--primary);
            margin-bottom: 1.5rem;
            padding-bottom: 0.75rem;
            border-bottom: 3px solid var(--primary);
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        section p {
            color: var(--text-secondary);
            margin-bottom: 1rem;
        }

        section ul {
            margin: 1.5rem 0 1.5rem 1.5rem;
            color: var(--text-secondary);
        }

        section li {
            margin-bottom: 0.75rem;
        }

        /* Highlight */
        .highlight {
            background: var(--primary-light);
            border-left: 4px solid var(--primary);
            padding: 1.5rem 2rem;
            margin: 2rem 0;
        }

        /* Table */
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 2rem 0;
            border: 2px solid var(--border);
        }

        th {
            background: var(--primary);
            color: white;
            padding: 1rem;
            text-align: left;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        td {
            padding: 1rem;
            border-bottom: 1px solid var(--border);
        }

        tr:nth-child(even) {
            background: var(--bg-alt);
        }

        /* Team */
        .team-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 1.5rem;
            margin: 2rem 0;
        }

        .team-member {
            padding: 1.5rem;
            background: var(--bg-alt);
            border-radius: 8px;
        }

        .team-member h4 {
            font-weight: 600;
            margin-bottom: 0.25rem;
        }

        .team-member .role {
            color: var(--accent);
            font-size: 0.9rem;
            margin-bottom: 0.5rem;
        }

        .team-member p {
            font-size: 0.9rem;
            margin: 0;
        }

        /* Investment */
        .investment-box {
            background: var(--bg-alt);
            border: 2px solid var(--border);
            padding: 2rem;
            margin: 2rem 0;
        }

        .investment-box h3 {
            font-size: 1.25rem;
            margin-bottom: 1rem;
        }

        .investment-amount {
            font-size: 2.5rem;
            font-weight: 700;
            color: var(--primary);
            margin: 1rem 0;
        }

        /* Next Steps */
        .steps {
            counter-reset: step;
            list-style: none;
            margin: 2rem 0;
            padding: 0;
        }

        .steps li {
            counter-increment: step;
            padding: 1rem 0 1rem 3.5rem;
            position: relative;
            border-bottom: 1px solid var(--border);
        }

        .steps li::before {
            content: counter(step);
            position: absolute;
            left: 0;
            top: 1rem;
            width: 2rem;
            height: 2rem;
            background: var(--primary);
            color: white;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 600;
            font-size: 0.9rem;
        }

        /* CTA */
        .cta-section {
            background: var(--bg-alt);
            text-align: center;
            padding: 3rem;
        }

        .cta-button {
            display: inline-block;
            background: var(--primary);
            color: white;
            padding: 1rem 2.5rem;
            font-weight: 600;
            text-decoration: none;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            transition: all 0.3s;
        }

        .cta-button:hover {
            background: var(--primary-dark);
        }

        /* Footer */
        footer {
            background: var(--primary);
            color: white;
            padding: 2rem 3rem;
            text-align: center;
            font-size: 0.9rem;
        }

        footer a {
            color: var(--primary-light);
        }

        /* Signature */
        .signature-block {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 3rem;
            margin-top: 2rem;
            padding-top: 2rem;
            border-top: 1px solid var(--border);
        }

        .signature-line {
            border-bottom: 1px solid var(--text);
            padding-bottom: 0.5rem;
            margin-bottom: 0.5rem;
        }

        .signature-label {
            font-size: 0.85rem;
            color: var(--text-secondary);
        }

        @media (max-width: 768px) {
            header { padding: 2rem 1.5rem; }
            header h1 { font-size: 1.75rem; }
            section { padding: 2rem 1.5rem; }
            .meta-grid, .team-grid, .signature-block { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="container">
        
        <header>
            <div class="logo">STRATEGIC PARTNERS LLC</div>
            <h1>Enterprise Consulting Services</h1>
            <p class="subtitle">Digital Transformation & Process Optimization Engagement</p>
            
            <div class="meta-grid">
                <div class="meta-item">
                    <label>Prepared For</label>
                    <span>Meridian Corporation</span>
                </div>
                <div class="meta-item">
                    <label>Prepared By</label>
                    <span>Strategic Partners LLC</span>
                </div>
                <div class="meta-item">
                    <label>Date</label>
                    <span>February 3, 2026</span>
                </div>
                <div class="meta-item">
                    <label>Valid Until</label>
                    <span>March 3, 2026</span>
                </div>
            </div>
        </header>

        <section>
            <h2>Executive Summary</h2>
            <p>Meridian Corporation has identified the need to modernize its operational processes and technology infrastructure to maintain competitive advantage in an evolving marketplace. Following our discovery session on January 28, 2026, Strategic Partners LLC is pleased to present this proposal for a comprehensive digital transformation engagement.</p>
            <div class="highlight">
                <strong>Engagement Objective:</strong> Reduce operational costs by 25% while improving process efficiency and customer satisfaction within 12 months.
            </div>
        </section>

        <section>
            <h2>Understanding Your Needs</h2>
            <p>Based on our assessment, Meridian Corporation is currently facing the following challenges:</p>
            <ul>
                <li>Legacy systems creating operational bottlenecks and data silos</li>
                <li>Manual processes consuming significant staff resources</li>
                <li>Limited visibility into real-time business metrics</li>
                <li>Customer experience inconsistencies across channels</li>
                <li>Difficulty scaling operations to meet growth targets</li>
            </ul>
        </section>

        <section>
            <h2>Proposed Solution</h2>
            <p>We recommend a phased approach to digital transformation that minimizes disruption while delivering measurable value at each stage:</p>
            <ul>
                <li><strong>Phase 1:</strong> Process audit and technology assessment</li>
                <li><strong>Phase 2:</strong> Core system modernization and integration</li>
                <li><strong>Phase 3:</strong> Automation implementation and staff training</li>
                <li><strong>Phase 4:</strong> Optimization and continuous improvement framework</li>
            </ul>
        </section>

        <section>
            <h2>Timeline & Milestones</h2>
            <table>
                <thead>
                    <tr>
                        <th>Phase</th>
                        <th>Deliverables</th>
                        <th>Timeline</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Phase 1</td>
                        <td>Assessment report, roadmap, quick wins</td>
                        <td>Weeks 1-4</td>
                    </tr>
                    <tr>
                        <td>Phase 2</td>
                        <td>System architecture, integrations, data migration</td>
                        <td>Weeks 5-16</td>
                    </tr>
                    <tr>
                        <td>Phase 3</td>
                        <td>Automation workflows, training program, documentation</td>
                        <td>Weeks 17-24</td>
                    </tr>
                    <tr>
                        <td>Phase 4</td>
                        <td>Optimization report, KPI dashboard, handoff</td>
                        <td>Weeks 25-30</td>
                    </tr>
                </tbody>
            </table>
        </section>

        <section>
            <h2>Project Team</h2>
            <div class="team-grid">
                <div class="team-member">
                    <h4>Sarah Chen</h4>
                    <div class="role">Engagement Lead</div>
                    <p>20+ years enterprise consulting experience</p>
                </div>
                <div class="team-member">
                    <h4>Michael Torres</h4>
                    <div class="role">Technical Architect</div>
                    <p>Former CTO, Fortune 500 implementations</p>
                </div>
                <div class="team-member">
                    <h4>Jennifer Walsh</h4>
                    <div class="role">Process Analyst</div>
                    <p>Six Sigma Black Belt, change management</p>
                </div>
                <div class="team-member">
                    <h4>David Kim</h4>
                    <div class="role">Solutions Engineer</div>
                    <p>15+ years systems integration</p>
                </div>
            </div>
        </section>

        <section>
            <h2>Investment</h2>
            <div class="investment-box">
                <h3>Full Engagement (Phases 1-4)</h3>
                <div class="investment-amount">$185,000</div>
                <p>Includes all consulting services, deliverables, and training as outlined above.</p>
                <p><strong>Payment Terms:</strong> 30% upon signing, 40% at Phase 2 completion, 30% at engagement completion.</p>
            </div>
            <p>Optional: Phase 1 only (Assessment & Roadmap): $35,000</p>
            <p>Optional: Ongoing advisory retainer post-engagement: $8,500/month</p>
        </section>

        <section>
            <h2>Terms & Conditions</h2>
            <ul>
                <li>This proposal is valid for 30 days from the date above</li>
                <li>All work performed under mutual NDA signed January 15, 2026</li>
                <li>Travel expenses billed at cost with prior approval</li>
                <li>Change requests outside scope subject to separate SOW</li>
                <li>Engagement governed by Master Services Agreement</li>
            </ul>
        </section>

        <section>
            <h2>Next Steps</h2>
            <ol class="steps">
                <li>Review this proposal and schedule follow-up call to discuss questions</li>
                <li>Finalize scope and execute Statement of Work</li>
                <li>Complete procurement and compliance requirements</li>
                <li>Kickoff meeting scheduled within 5 business days of execution</li>
            </ol>
            
            <div class="signature-block">
                <div>
                    <div class="signature-line"></div>
                    <div class="signature-label">Meridian Corporation — Authorized Signature</div>
                    <div class="signature-label" style="margin-top: 1rem;">Date: _____________</div>
                </div>
                <div>
                    <div class="signature-line"></div>
                    <div class="signature-label">Strategic Partners LLC — Authorized Signature</div>
                    <div class="signature-label" style="margin-top: 1rem;">Date: _____________</div>
                </div>
            </div>
        </section>

        <div class="cta-section">
            <p style="margin-bottom: 1.5rem; color: var(--text-secondary);">Ready to proceed?</p>
            <a href="/cdn-cgi/l/email-protection#ee8b80898f898b838b809aae9d9a9c8f9a8b89878d9e8f9c9a808b9c9dc08d8183" class="cta-button">Contact Our Team</a>
        </div>

        <footer>
            <p><strong>Strategic Partners LLC</strong></p>
            <p>123 Business Center Drive, Suite 400 • Chicago, IL 60601</p>
            <p><a href="/cdn-cgi/l/email-protection#21444f464046444c444f5561525553405544464842514053554f4453520f424e4c"><span class="__cf_email__" data-cfemail="c3a6ada4a2a4a6aea6adb783b0b7b1a2b7a6a4aaa0b3a2b1b7ada6b1b0eda0acae">[email&#160;protected]</span></a> • (31
```

### examples/entrepreneur-ember-orange.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Marketing Partnership — Proposal for TechStart Inc</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --primary: #ff6b35;
            --primary-dark: #e55a2b;
            --primary-light: #fff1ed;
            --accent: #ff8c42;
            --bg: #ffffff;
            --bg-alt: #fffaf8;
            --text: #1a1a1a;
            --text-secondary: #525252;
            --border: #e5e5e5;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Inter', sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.7;
        }

        .container {
            max-width: 800px;
            margin: 0 auto;
        }

        /* Header */
        header {
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            color: white;
            padding: 5rem 3rem;
            text-align: center;
        }

        header h1 {
            font-size: 3rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: -0.02em;
            margin-bottom: 1rem;
        }

        header p {
            font-size: 1.25rem;
            opacity: 0.9;
        }

        header .meta {
            margin-top: 2rem;
            font-size: 0.9rem;
            opacity: 0.8;
        }

        /* Sections */
        section {
            padding: 4rem 3rem;
            border-bottom: 1px solid var(--border);
        }

        section h2 {
            font-size: 2rem;
            font-weight: 800;
            color: var(--primary);
            margin-bottom: 1.5rem;
        }

        section p {
            color: var(--text-secondary);
            margin-bottom: 1rem;
            font-size: 1.1rem;
        }

        section ul {
            list-style: none;
            margin: 1.5rem 0;
        }

        section li {
            padding: 0.75rem 0;
            padding-left: 2rem;
            position: relative;
            color: var(--text-secondary);
            font-size: 1.1rem;
        }

        section li::before {
            content: '→';
            position: absolute;
            left: 0;
            color: var(--primary);
            font-weight: 700;
        }

        /* Highlight */
        .highlight {
            background: var(--primary-light);
            border-left: 4px solid var(--primary);
            padding: 1.5rem 2rem;
            margin: 2rem 0;
            border-radius: 0 8px 8px 0;
        }

        /* Timeline */
        .timeline {
            display: grid;
            gap: 1rem;
            margin: 2rem 0;
        }

        .timeline-item {
            display: grid;
            grid-template-columns: 120px 1fr;
            gap: 1.5rem;
            align-items: start;
        }

        .timeline-label {
            background: var(--primary);
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 6px;
            font-weight: 600;
            font-size: 0.9rem;
            text-align: center;
        }

        /* Pricing */
        .price-box {
            background: var(--bg-alt);
            border: 2px solid var(--primary);
            border-radius: 16px;
            padding: 3rem;
            text-align: center;
            margin: 2rem 0;
        }

        .price-box .package {
            font-size: 1.25rem;
            font-weight: 600;
            color: var(--primary);
            margin-bottom: 1rem;
        }

        .price-box .amount {
            font-size: 4rem;
            font-weight: 800;
            color: var(--text);
        }

        .price-box .period {
            font-size: 1.25rem;
            color: var(--text-secondary);
        }

        .price-box .includes {
            margin-top: 2rem;
            text-align: left;
            color: var(--text-secondary);
        }

        /* CTA */
        .cta-section {
            background: var(--primary-light);
            text-align: center;
            padding: 4rem 3rem;
        }

        .cta-section h2 {
            color: var(--text);
        }

        .cta-button {
            display: inline-block;
            background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
            color: white;
            padding: 1.25rem 3rem;
            border-radius: 8px;
            font-size: 1.25rem;
            font-weight: 700;
            text-decoration: none;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-top: 1.5rem;
            transition: all 0.3s;
        }

        .cta-button:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 30px rgba(255, 107, 53, 0.3);
        }

        /* Footer */
        footer {
            background: var(--bg-alt);
            padding: 2rem 3rem;
            text-align: center;
            color: var(--text-secondary);
            font-size: 0.9rem;
            border-top: 2px solid var(--primary);
        }

        @media (max-width: 768px) {
            header { padding: 3rem 1.5rem; }
            header h1 { font-size: 2rem; }
            section { padding: 2.5rem 1.5rem; }
            section h2 { font-size: 1.5rem; }
            .timeline-item { grid-template-columns: 1fr; }
            .price-box .amount { font-size: 3rem; }
        }
    </style>
</head>
<body>
    <div class="container">
        
        <header>
            <h1>Let's Build Something Great</h1>
            <p>A marketing partnership proposal for TechStart Inc</p>
            <p class="meta">February 3, 2026 • Valid for 14 days</p>
        </header>

        <section>
            <h2>The Problem</h2>
            <p>You're launching a product in Q2. You have zero brand awareness. Your competitors are already everywhere. And your internal team is stretched thin building the actual product.</p>
            <p>You don't have time to figure out marketing. You need someone who already knows what works.</p>
        </section>

        <section>
            <h2>The Solution</h2>
            <p>We'll take marketing off your plate completely. Social media, content, email — all handled. You focus on the product. We'll make sure people know about it.</p>
            <div class="highlight">
                <strong>Our goal:</strong> Build enough brand awareness before your Q2 launch that you have a waitlist, not crickets.
            </div>
        </section>

        <section>
            <h2>What You Get</h2>
            <ul>
                <li>Social media management across LinkedIn, Twitter, and Instagram</li>
                <li>4 blog posts per month (SEO-optimized, on-brand)</li>
                <li>Email newsletter setup + weekly sends</li>
                <li>Monthly strategy call to align on priorities</li>
                <li>Dedicated Slack channel for quick questions</li>
                <li>Monthly analytics report — no vanity metrics, just what matters</li>
            </ul>
        </section>

        <section>
            <h2>How It Works</h2>
            <div class="timeline">
                <div class="timeline-item">
                    <span class="timeline-label">Week 1</span>
                    <div>
                        <strong>Kickoff & Brand Immersion</strong>
                        <p>We learn your product, voice, and goals. Set up all accounts and tools.</p>
                    </div>
                </div>
                <div class="timeline-item">
                    <span class="timeline-label">Week 2-3</span>
                    <div>
                        <strong>Content Engine Activated</strong>
                        <p>First content goes live. Social cadence starts. Email list building begins.</p>
                    </div>
                </div>
                <div class="timeline-item">
                    <span class="timeline-label">Week 4+</span>
                    <div>
                        <strong>Full Speed</strong>
                        <p>Consistent publishing, community engagement, and optimization based on data.</p>
                    </div>
                </div>
            </div>
        </section>

        <section>
            <h2>Investment</h2>
            <div class="price-box">
                <div class="package">Growth Package</div>
                <div class="amount">$4,500<span class="period">/month</span></div>
                <div class="includes">
                    <p><strong>Includes everything listed above.</strong></p>
                    <p>3-month initial commitment, then month-to-month.</p>
                    <p>Payment due on the 1st of each month.</p>
                </div>
            </div>
        </section>

        <section>
            <h2>Why Us?</h2>
            <ul>
                <li>We've launched 20+ startups from zero to first customers</li>
                <li>Average client sees 3x social engagement in 90 days</li>
                <li>We move fast — same-day responses, next-day content</li>
                <li>No long-term lock-in. We earn your business every month.</li>
            </ul>
        </section>

        <section class="cta-section">
            <h2>Let's Go</h2>
            <p>Ready to stop worrying about marketing and start building?</p>
            <a href="/cdn-cgi/l/email-protection#d3bbb6bfbfbc93b6abb2bea3bfb6fdb0bcbeeca0a6b1b9b6b0a7ee9fb6a7f4a0f6e1e394bc" class="cta-button">Reply "Yes" to Start →</a>
            <p style="margin-top: 1.5rem; font-size: 0.9rem; color: var(--text-secondary);">
                Or schedule a call: <a href="#" style="color: var(--primary);">calendly.com/example</a>
            </p>
        </section>

        <footer>
            <p><strong>Savage Marketing Co.</strong> — Making brands impossible to ignore</p>
            <p><a href="/cdn-cgi/l/email-pr
```

### examples/minimal-slate-dark.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Proposal — Acme × Studio</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --primary: #e2e8f0;
            --primary-light: #334155;
            --accent: #f8fafc;
            --bg: #0f172a;
            --bg-alt: #1e293b;
            --text: #f8fafc;
            --text-secondary: #cbd5e1;
            --text-muted: #64748b;
            --border: #334155;
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'JetBrains Mono', monospace;
            background: var(--bg);
            color: var(--text);
            line-height: 1.8;
            font-size: 14px;
        }

        .container {
            max-width: 700px;
            margin: 0 auto;
            padding: 3rem 2rem;
        }

        /* Header */
        header {
            padding-bottom: 3rem;
            border-bottom: 1px solid var(--border);
            margin-bottom: 3rem;
        }

        header h1 {
            font-size: 1rem;
            font-weight: 500;
            text-transform: lowercase;
            color: var(--text-muted);
            margin-bottom: 0.5rem;
        }

        header .title {
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 1rem;
        }

        header .meta {
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        /* Sections */
        section {
            padding: 2rem 0;
            border-bottom: 1px solid var(--border);
        }

        section:last-of-type {
            border-bottom: none;
        }

        section h2 {
            font-size: 0.85rem;
            font-weight: 500;
            text-transform: lowercase;
            color: var(--text-muted);
            margin-bottom: 1.5rem;
        }

        section p {
            color: var(--text-secondary);
            margin-bottom: 1rem;
        }

        section ul {
            list-style: none;
            margin: 1rem 0;
        }

        section li {
            padding: 0.5rem 0;
            color: var(--text-secondary);
            display: flex;
            align-items: baseline;
            gap: 1rem;
        }

        section li::before {
            content: '—';
            color: var(--text-muted);
        }

        /* Timeline */
        .timeline {
            display: grid;
            gap: 0.5rem;
        }

        .timeline-row {
            display: grid;
            grid-template-columns: 100px 1fr;
            gap: 2rem;
            padding: 0.5rem 0;
        }

        .timeline-row .date {
            color: var(--text-muted);
        }

        /* Investment */
        .price {
            font-size: 2rem;
            font-weight: 600;
            color: var(--accent);
            margin: 1rem 0;
        }

        .price-note {
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        /* Terms */
        .terms {
            color: var(--text-muted);
            font-size: 0.85rem;
        }

        .terms p {
            margin-bottom: 0.5rem;
            color: var(--text-muted);
        }

        /* Accept */
        .accept-section {
            background: var(--bg-alt);
            padding: 2rem;
            margin-top: 2rem;
            border: 1px solid var(--border);
        }

        .accept-section h2 {
            margin-bottom: 1rem;
        }

        .signature-area {
            margin-top: 2rem;
            padding-top: 2rem;
            border-top: 1px solid var(--border);
        }

        .signature-line {
            display: flex;
            justify-content: space-between;
            align-items: flex-end;
            margin-bottom: 1.5rem;
        }

        .signature-line .line {
            flex: 1;
            border-bottom: 1px solid var(--text-muted);
            margin: 0 1rem;
        }

        .signature-line label {
            color: var(--text-muted);
            font-size: 0.8rem;
        }

        /* Footer */
        footer {
            margin-top: 3rem;
            padding-top: 2rem;
            border-top: 1px solid var(--border);
            color: var(--text-muted);
            font-size: 0.8rem;
            text-align: center;
        }

        @media (max-width: 600px) {
            .container { padding: 2rem 1.5rem; }
            .timeline-row { grid-template-columns: 1fr; gap: 0.5rem; }
        }
    </style>
</head>
<body>
    <div class="container">
        
        <header>
            <h1>proposal</h1>
            <div class="title">Acme Corp × Design Studio</div>
            <div class="meta">feb 3, 2026 — valid 14 days</div>
        </header>

        <section>
            <h2>project</h2>
            <p>website redesign and development for acme corp product launch. responsive design, cms integration, 3-month support included.</p>
        </section>

        <section>
            <h2>scope</h2>
            <ul>
                <li>discovery and strategy (1 week)</li>
                <li>design: homepage + 5 interior pages</li>
                <li>development: next.js, headless cms</li>
                <li>mobile responsive</li>
                <li>seo foundation</li>
                <li>analytics setup</li>
                <li>3 rounds of revisions</li>
                <li>90-day support post-launch</li>
            </ul>
        </section>

        <section>
            <h2>timeline</h2>
            <div class="timeline">
                <div class="timeline-row">
                    <span class="date">week 1</span>
                    <span>discovery, wireframes</span>
                </div>
                <div class="timeline-row">
                    <span class="date">week 2-3</span>
                    <span>design</span>
                </div>
                <div class="timeline-row">
                    <span class="date">week 4-6</span>
                    <span>development</span>
                </div>
                <div class="timeline-row">
                    <span class="date">week 7</span>
                    <span>testing, launch</span>
                </div>
            </div>
        </section>

        <section>
            <h2>investment</h2>
            <div class="price">$12,500</div>
            <p class="price-note">50% due on signing. 50% on launch.</p>
        </section>

        <section>
            <h2>terms</h2>
            <div class="terms">
                <p>— payment via bank transfer or stripe</p>
                <p>— additional revisions: $150/hour</p>
                <p>— scope changes require new estimate</p>
                <p>— client provides copy and images</p>
                <p>— source files included on completion</p>
            </div>
        </section>

        <div class="accept-section">
            <h2>accept</h2>
            <p>to proceed, sign below or reply "approved" via email.</p>
            
            <div class="signature-area">
                <div class="signature-line">
                    <label>signature</label>
                    <span class="line"></span>
                </div>
                <div class="signature-line">
                    <label>date</label>
                    <span class="line"></span>
                </div>
            </div>
        </div>

        <footer>
            <p>design studio — <a href="/cdn-cgi/l/email-protection" class="__cf_email__" data-cfemail=
```

### themes/ember-orange.css

```css
/* Ember Orange Theme — Bold, energetic */
:root {
    --theme-primary: #ff6b35;
    --theme-primary-dark: #e55a2b;
    --theme-primary-light: #fff1ed;
    --theme-accent: #ff8c42;
    --theme-bg: #ffffff;
    --theme-bg-alt: #fffaf8;
    --theme-bg-dark: #0a0a0a;
    --theme-text: #1a1a1a;
    --theme-text-secondary: #525252;
    --theme-text-muted: #737373;
    --theme-border: #e5e5e5;
    --theme-shadow: rgba(255, 107, 53, 0.15);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

/* Dark mode variant */
body.dark {
    background: var(--theme-bg-dark);
    color: #ffffff;
    --theme-text: #ffffff;
    --theme-text-secondary: #a3a3a3;
    --theme-border: #2a2a2a;
    --theme-bg-alt: #141414;
}

.proposal-header {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-accent) 100%);
    color: white;
}

.proposal-section-title {
    color: var(--theme-primary);
    border-bottom: 3px solid var(--theme-primary);
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

body.dark .proposal-highlight {
    background: rgba(255, 107, 53, 0.15);
}

.proposal-cta {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-accent) 100%);
    color: white;
    font-weight: 700;
}

.proposal-cta:hover {
    box-shadow: 0 8px 25px var(--theme-shadow);
    transform: translateY(-2px);
}

.proposal-price {
    color: var(--theme-primary);
    font-weight: 800;
}

.proposal-table th {
    background: var(--theme-primary);
    color: white;
}

.proposal-card {
    border: 2px solid var(--theme-border);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
    box-shadow: 0 10px 30px var(--theme-shadow);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 2px solid var(--theme-primary);
}
```

### themes/forest-green.css

```css
/* Forest Green Theme — Growth, natural */
:root {
    --theme-primary: #22c55e;
    --theme-primary-dark: #16a34a;
    --theme-primary-light: #dcfce7;
    --theme-accent: #15803d;
    --theme-bg: #ffffff;
    --theme-bg-alt: #f0fdf4;
    --theme-text: #14532d;
    --theme-text-secondary: #166534;
    --theme-text-muted: #4ade80;
    --theme-border: #bbf7d0;
    --theme-shadow: rgba(34, 197, 94, 0.15);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-primary-dark) 100%);
    color: white;
}

.proposal-section-title {
    color: var(--theme-accent);
    border-bottom: 2px solid var(--theme-primary-light);
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

.proposal-cta {
    background: var(--theme-primary);
    color: white;
}

.proposal-cta:hover {
    background: var(--theme-primary-dark);
}

.proposal-price {
    color: var(--theme-primary-dark);
}

.proposal-table th {
    background: var(--theme-primary);
    color: white;
}

.proposal-card {
    border: 1px solid var(--theme-border);
    box-shadow: 0 4px 6px var(--theme-shadow);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 1px solid var(--theme-border);
}

/* Success/growth indicators */
.proposal-success {
    color: var(--theme-primary);
}

.proposal-growth {
    background: var(--theme-primary-light);
    color: var(--theme-accent);
}
```

### themes/ocean-blue.css

```css
/* Ocean Blue Theme — Professional, trustworthy */
:root {
    --theme-primary: #0ea5e9;
    --theme-primary-dark: #0284c7;
    --theme-primary-light: #e0f2fe;
    --theme-accent: #0369a1;
    --theme-bg: #ffffff;
    --theme-bg-alt: #f8fafc;
    --theme-text: #0f172a;
    --theme-text-secondary: #475569;
    --theme-text-muted: #94a3b8;
    --theme-border: #e2e8f0;
    --theme-shadow: rgba(14, 165, 233, 0.1);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-primary-dark) 100%);
    color: white;
}

.proposal-section-title {
    color: var(--theme-primary-dark);
    border-bottom: 2px solid var(--theme-primary-light);
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

.proposal-cta {
    background: var(--theme-primary);
    color: white;
}

.proposal-cta:hover {
    background: var(--theme-primary-dark);
}

.proposal-price {
    color: var(--theme-primary-dark);
}

.proposal-table th {
    background: var(--theme-primary-light);
    color: var(--theme-primary-dark);
}

.proposal-card {
    border: 1px solid var(--theme-border);
    box-shadow: 0 4px 6px var(--theme-shadow);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 1px solid var(--theme-border);
}
```

### themes/royal-purple.css

```css
/* Royal Purple Theme — Creative, premium */
:root {
    --theme-primary: #8b5cf6;
    --theme-primary-dark: #7c3aed;
    --theme-primary-light: #ede9fe;
    --theme-accent: #a78bfa;
    --theme-bg: #ffffff;
    --theme-bg-alt: #faf5ff;
    --theme-text: #1e1b4b;
    --theme-text-secondary: #4c1d95;
    --theme-text-muted: #7c3aed;
    --theme-border: #ddd6fe;
    --theme-shadow: rgba(139, 92, 246, 0.15);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-primary-dark) 100%);
    color: white;
}

.proposal-section-title {
    color: var(--theme-primary-dark);
    border-bottom: 2px solid var(--theme-primary-light);
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

.proposal-cta {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-primary-dark) 100%);
    color: white;
}

.proposal-cta:hover {
    box-shadow: 0 8px 25px var(--theme-shadow);
    transform: translateY(-2px);
}

.proposal-price {
    color: var(--theme-primary-dark);
}

.proposal-table th {
    background: var(--theme-primary);
    color: white;
}

.proposal-card {
    border: 1px solid var(--theme-border);
    box-shadow: 0 4px 6px var(--theme-shadow);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
    box-shadow: 0 10px 30px var(--theme-shadow);
}

.proposal-card.featured {
    border: 2px solid var(--theme-primary);
    background: var(--theme-primary-light);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 1px solid var(--theme-border);
}

/* Premium accents */
.proposal-premium {
    background: linear-gradient(135deg, var(--theme-primary) 0%, var(--theme-accent) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
```

### themes/slate-dark.css

```css
/* Slate Dark Theme — Modern, sophisticated */
:root {
    --theme-primary: #e2e8f0;
    --theme-primary-dark: #cbd5e1;
    --theme-primary-light: #334155;
    --theme-accent: #f8fafc;
    --theme-bg: #0f172a;
    --theme-bg-alt: #1e293b;
    --theme-bg-card: #1e293b;
    --theme-text: #f8fafc;
    --theme-text-secondary: #cbd5e1;
    --theme-text-muted: #64748b;
    --theme-border: #334155;
    --theme-shadow: rgba(0, 0, 0, 0.3);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: var(--theme-bg-alt);
    color: var(--theme-text);
    border-bottom: 1px solid var(--theme-border);
}

.proposal-section-title {
    color: var(--theme-primary);
    border-bottom: 1px solid var(--theme-border);
}

.proposal-highlight {
    background: var(--theme-bg-alt);
    border-left: 2px solid var(--theme-primary);
}

.proposal-cta {
    background: var(--theme-primary);
    color: var(--theme-bg);
    font-weight: 600;
}

.proposal-cta:hover {
    background: var(--theme-accent);
}

.proposal-price {
    color: var(--theme-accent);
    font-family: 'JetBrains Mono', monospace;
}

.proposal-table {
    border: 1px solid var(--theme-border);
}

.proposal-table th {
    background: var(--theme-bg-alt);
    color: var(--theme-text);
    border-bottom: 1px solid var(--theme-border);
}

.proposal-table td {
    border-bottom: 1px solid var(--theme-border);
}

.proposal-card {
    background: var(--theme-bg-card);
    border: 1px solid var(--theme-border);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
}

.proposal-footer {
    background: var(--theme-bg-alt);
    border-top: 1px solid var(--theme-border);
    color: var(--theme-text-muted);
}

/* Monospace elements */
.proposal-code, .proposal-price, .proposal-date {
    font-family: 'JetBrains Mono', monospace;
}
```

### themes/trust-navy.css

```css
/* Trust Navy Theme — Corporate, established */
:root {
    --theme-primary: #1e3a5f;
    --theme-primary-dark: #172e4d;
    --theme-primary-light: #e0f2fe;
    --theme-accent: #2563eb;
    --theme-bg: #ffffff;
    --theme-bg-alt: #f8fafc;
    --theme-text: #0f172a;
    --theme-text-secondary: #334155;
    --theme-text-muted: #64748b;
    --theme-border: #cbd5e1;
    --theme-shadow: rgba(30, 58, 95, 0.1);
}

body {
    background: var(--theme-bg);
    color: var(--theme-text);
}

.proposal-header {
    background: var(--theme-primary);
    color: white;
}

.proposal-header-accent {
    background: var(--theme-accent);
}

.proposal-section-title {
    color: var(--theme-primary);
    border-bottom: 3px solid var(--theme-primary);
    padding-bottom: 0.5rem;
}

.proposal-highlight {
    background: var(--theme-primary-light);
    border-left: 4px solid var(--theme-primary);
}

.proposal-cta {
    background: var(--theme-primary);
    color: white;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.proposal-cta:hover {
    background: var(--theme-primary-dark);
}

.proposal-cta-secondary {
    background: transparent;
    color: var(--theme-primary);
    border: 2px solid var(--theme-primary);
}

.proposal-price {
    color: var(--theme-primary);
    font-weight: 700;
}

.proposal-table {
    border: 2px solid var(--theme-border);
}

.proposal-table th {
    background: var(--theme-primary);
    color: white;
    text-transform: uppercase;
    font-size: 0.85em;
    letter-spacing: 0.05em;
}

.proposal-table tr:nth-child(even) {
    background: var(--theme-bg-alt);
}

.proposal-card {
    border: 1px solid var(--theme-border);
    box-shadow: 0 2px 4px var(--theme-shadow);
}

.proposal-card:hover {
    border-color: var(--theme-primary);
    box-shadow: 0 4px 12px var(--theme-shadow);
}

.proposal-footer {
    background: var(--theme-primary);
    color: white;
}

.proposal-footer a {
    color: var(--theme-primary-light);
}

/* Corporate seal/badge */
.proposal-seal {
    border: 3px solid var(--theme-primary);
    border-radius: 50%;
    padding: 1rem;
    color: var(--theme-primary);
}
```

