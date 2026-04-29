---
name: research-company
description: B2B company research producing professional PDF reports. Use when asked to research a company, analyze a business, create an account profile, or generate market intelligence from a company URL. Outputs a beautifully formatted, downloadable PDF report.
---

# Company Research

Generate comprehensive Account Research Reports as professionally styled PDFs from a company URL.

## Workflow

1. **Research** the company (web fetch + searches)
2. **Build** JSON data structure
3. **Generate** PDF via `scripts/generate_report.py`
4. **Deliver** PDF to user

## Phase 1: Research (Parallel)

Execute these searches concurrently to minimize context usage:

```
WebFetch: [company URL]
WebSearch: "[company name] funding news 2024"
WebSearch: "[company name] competitors market"
WebSearch: "[company name] CEO founder leadership"
```

Extract from website: company name, industry, HQ, founded, leadership, products/services, pricing model, target customers, case studies, testimonials, recent news.

## Phase 2: Build Data Structure

Create JSON matching this schema (see `references/data-schema.md` for full spec):

```json
{
  "company_name": "...",
  "source_url": "...",
  "report_date": "January 20, 2026",
  "executive_summary": "3-5 sentences...",
  "profile": { "name": "...", "industry": "...", ... },
  "products": { "offerings": [...], "differentiators": [...] },
  "target_market": { "segments": "...", "verticals": [...] },
  "use_cases": [{ "title": "...", "description": "..." }],
  "competitors": [{ "name": "...", "strengths": "...", "differentiation": "..." }],
  "industry": { "trends": [...], "opportunities": [...], "challenges": [...] },
  "developments": [{ "date": "...", "title": "...", "description": "..." }],
  "lead_gen": { "keywords": {...}, "outreach_angles": [...] },
  "info_gaps": ["..."]
}
```

## Phase 3: Generate PDF

```bash
# Install if needed
pip install reportlab

# Save JSON to temp file
cat > /tmp/research_data.json << 'EOF'
{...your JSON data...}
EOF

# Generate PDF
python3 scripts/generate_report.py /tmp/research_data.json /path/to/output/report.pdf
```

## Phase 4: Deliver

Save PDF to workspace folder and provide download link:
```
[Download Company Research Report](computer:///sessions/.../report.pdf)
```

## Quality Standards

- **Accuracy**: Base claims on observable evidence; cite sources
- **Specificity**: Include product names, metrics, customer examples
- **Completeness**: Note gaps as "Not publicly available"
- **No fabrication**: Never invent information

## Resources

- `scripts/generate_report.py` - PDF generator (uses reportlab)
- `references/data-schema.md` - Full JSON schema with examples

## [Additional Markdown]

### references/data-schema.md

# Report Data Schema

Complete JSON schema for the PDF generator. Only read this file if you need schema details.

## Full Schema

```json
{
  "company_name": "string (required)",
  "source_url": "string (required)",
  "report_date": "string, e.g., 'January 20, 2026'",

  "executive_summary": "string, 3-5 sentences covering what the company does, who they serve, market position",

  "profile": {
    "name": "string",
    "industry": "string, e.g., 'AI/ML Platform', 'FinTech'",
    "headquarters": "string, e.g., 'San Francisco, CA'",
    "founded": "string, e.g., '2019'",
    "ceo": "string, name and title",
    "size": "string, e.g., '50-200 employees'",
    "website": "string, URL",
    "funding": "string, e.g., '$50M Series B (2024)'"
  },

  "products": {
    "offerings": [
      {
        "name": "string, product name",
        "description": "string, what it does and value"
      }
    ],
    "differentiators": ["string array of unique selling points"],
    "tech_stack": {
      "Core": "string",
      "Cloud": "string",
      "AI/ML": "string"
    }
  },

  "target_market": {
    "segments": "string, description of primary customer segments",
    "verticals": ["string array of industries served"],
    "personas": [
      {
        "title": "string, e.g., 'VP of Engineering'",
        "description": "string, their needs and why they buy"
      }
    ],
    "business_model": "string, how they make money"
  },

  "use_cases": [
    {
      "title": "string, use case name",
      "description": "string, problem solved and outcomes"
    }
  ],

  "competitors": [
    {
      "name": "string",
      "strengths": "string",
      "differentiation": "string, how target company is different"
    }
  ],

  "competitive_positioning": "string, summary of market position",

  "industry": {
    "trends": ["string array of market trends"],
    "opportunities": ["string array of growth opportunities"],
    "challenges": ["string array of industry challenges"]
  },

  "developments": [
    {
      "date": "string, e.g., 'Dec 2024'",
      "title": "string, headline",
      "description": "string, details and significance"
    }
  ],

  "lead_gen": {
    "keywords": {
      "primary": ["string array, service keywords"],
      "vertical": ["string array, industry keywords"],
      "technology": ["string array, tech keywords"],
      "pain_point": ["string array, problem keywords"]
    },
    "outreach_angles": [
      {
        "title": "string, angle name",
        "description": "string, talking points"
      }
    ],
    "partnership_targets": [
      {
        "name": "string, partner type or name",
        "rationale": "string, why this partnership"
      }
    ]
  },

  "info_gaps": ["string array of unavailable information"]
}
```

## Example

```json
{
  "company_name": "Acme AI",
  "source_url": "https://acme.ai",
  "report_date": "January 20, 2026",
  "executive_summary": "Acme AI provides enterprise MLOps solutions that simplify model deployment and monitoring. They serve mid-market and enterprise companies in financial services and healthcare, with a strong focus on compliance and security. Founded in 2020, they've raised $75M and compete primarily with DataRobot and MLflow.",
  "profile": {
    "name": "Acme AI",
    "industry": "AI/ML Platform",
    "headquarters": "San Francisco, CA",
    "founded": "2020",
    "ceo": "Jane Smith, CEO & Co-founder",
    "size": "100-250 employees",
    "website": "https://acme.ai",
    "funding": "$75M Series B (Oct 2024)"
  },
  "products": {
    "offerings": [
      {
        "name": "Acme Deploy",
        "description": "One-click model deployment with automatic scaling and A/B testing"
      },
      {
        "name": "Acme Monitor",
        "description": "Real-time model performance tracking with drift detection"
      }
    ],
    "differentiators": [
      "HIPAA and SOC2 compliant out of the box",
      "50% faster deployment than competitors",
      "No-code interface for business users"
    ],
    "tech_stack": {
      "Core": "Python, Kubernetes",
      "Cloud": "AWS, GCP, Azure",
      "AI/ML": "PyTorch, TensorFlow, scikit-learn"
    }
  },
  "target_market": {
    "segments": "Mid-market and enterprise companies with existing data science teams looking to operationalize ML models",
    "verticals": ["Financial Services", "Healthcare", "Insurance", "Retail"],
    "personas": [
      {
        "title": "VP of Data Science",
        "description": "Needs to scale ML operations and demonstrate ROI to leadership"
      },
      {
        "title": "ML Engineer",
        "description": "Wants to reduce deployment friction and focus on model development"
      }
    ],
    "business_model": "SaaS subscription based on model deployments and API calls. Enterprise contracts start at $100K/year."
  },
  "use_cases": [
    {
      "title": "Fraud Detection at Scale",
      "description": "Financial services companies use Acme to deploy real-time fraud models, reducing false positives by 40% while maintaining sub-100ms latency."
    },
    {
      "title": "Healthcare Risk Stratification",
      "description": "Health insurers deploy patient risk models with full HIPAA compliance, enabling proactive care management."
    }
  ],
  "competitors": [
    {
      "name": "DataRobot",
      "strengths": "End-to-end AutoML, large customer base",
      "differentiation": "Acme is 50% cheaper and more flexible for custom models"
    },
    {
      "name": "MLflow",
      "strengths": "Open source, developer-friendly",
      "differentiation": "Acme provides enterprise support and compliance features"
    }
  ],
  "competitive_positioning": "Positioned as the enterprise-ready alternative to open source MLOps, with a focus on regulated industries.",
  "industry": {
    "trends": [
      "Increasing ML model complexity requires better tooling",
      "Regulatory pressure driving demand for model explainability"
    ],
    "opportunities": [
      "Expansion into European market with GDPR compliance",
      "Generative AI deployment tools"
    ],
    "challenges": [
      "Competition from cloud provider native tools",
      "Economic uncertainty affecting enterprise budgets"
    ]
  },
  "developments": [
    {
      "date": "Oct 2024",
      "title": "$75M Series B Funding",
      "description": "Led by Sequoia Capital to accelerate product development and international expansion"
    },
    {
      "date": "Aug 2024",
      "title": "Partnership with AWS",
      "description": "Available on AWS Marketplace, enabling faster enterprise procurement"
    }
  ],
  "lead_gen": {
    "keywords": {
      "primary": ["MLOps platform", "model deployment", "ML monitoring"],
      "vertical": ["healthcare AI compliance", "financial services ML"],
      "technology": ["Kubernetes ML", "PyTorch deployment"],
      "pain_point": ["ML model deployment challenges", "AI governance"]
    },
    "outreach_angles": [
      {
        "title": "Compliance-First Approach",
        "description": "Lead with HIPAA/SOC2 compliance for regulated industries"
      },
      {
        "title": "Cost Reduction",
        "description": "Highlight 50% cost savings vs DataRobot with comparable features"
      }
    ],
    "partnership_targets": [
      {
        "name": "Consulting Firms",
        "rationale": "Deloitte, Accenture have large AI practices needing deployment tools"
      }
    ]
  },
  "info_gaps": [
    "Exact customer count",
    "Revenue figures",
    "Employee breakdown by department"
  ]
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tomstools11",
  "slug": "research-company",
  "displayName": "Research Company",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769361755518,
    "commit": "https://github.com/clawdbot/skills/commit/96360ab73785e7f893202475fa5d6facb79bf7c9"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1769360269379,
      "commit": "https://github.com/clawdbot/skills/commit/95a6a373447cedfb53b99c91947d8bc1441f82b3"
    }
  ]
}
```

### scripts/generate_report.py

```python
#!/usr/bin/env python3
"""
Company Research Report PDF Generator

Generates professionally styled PDF reports from research data.
Uses reportlab for high-quality PDF output with proper typography and layout.

Usage:
    python generate_report.py input.json output.pdf

Input JSON structure: See references/data-schema.md
"""

import json
import sys
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    KeepTogether, HRFlowable, CondPageBreak
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Color palette (professional slate-based)
COLORS = {
    'primary': colors.HexColor('#1e293b'),      # Dark slate
    'secondary': colors.HexColor('#334155'),    # Medium slate
    'muted': colors.HexColor('#64748b'),        # Light slate
    'accent_blue': colors.HexColor('#3b82f6'),
    'accent_emerald': colors.HexColor('#10b981'),
    'accent_violet': colors.HexColor('#8b5cf6'),
    'accent_amber': colors.HexColor('#f59e0b'),
    'accent_teal': colors.HexColor('#14b8a6'),
    'accent_indigo': colors.HexColor('#6366f1'),
    'accent_rose': colors.HexColor('#f43f5e'),
    'bg_light': colors.HexColor('#f8fafc'),
    'border': colors.HexColor('#e2e8f0'),
    'white': colors.white,
}


def create_styles():
    """Create custom paragraph styles for the report."""
    styles = getSampleStyleSheet()

    # Title style (for header)
    styles.add(ParagraphStyle(
        'ReportTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=COLORS['white'],
        spaceAfter=6,
        fontName='Helvetica-Bold'
    ))

    # Section heading
    styles.add(ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=COLORS['primary'],
        spaceBefore=16,
        spaceAfter=8,
        borderPadding=(0, 0, 4, 0),
        fontName='Helvetica-Bold'
    ))

    # Subsection heading
    styles.add(ParagraphStyle(
        'SubHeading',
        parent=styles['Heading3'],
        fontSize=11,
        textColor=COLORS['secondary'],
        spaceBefore=12,
        spaceAfter=6,
        fontName='Helvetica-Bold'
    ))

    # Body text (custom)
    styles.add(ParagraphStyle(
        'ReportBody',
        parent=styles['Normal'],
        fontSize=10,
        textColor=COLORS['secondary'],
        spaceAfter=8,
        leading=14,
        alignment=TA_JUSTIFY
    ))

    # Muted text (for metadata, footer)
    styles.add(ParagraphStyle(
        'MutedText',
        parent=styles['Normal'],
        fontSize=9,
        textColor=COLORS['muted'],
        spaceAfter=4
    ))

    # Tag/pill style text
    styles.add(ParagraphStyle(
        'TagText',
        parent=styles['Normal'],
        fontSize=9,
        textColor=COLORS['secondary'],
    ))

    # Item title (for bordered items)
    styles.add(ParagraphStyle(
        'ItemTitle',
        parent=styles['Normal'],
        fontSize=10,
        textColor=COLORS['primary'],
        fontName='Helvetica-Bold',
        spaceAfter=2
    ))

    # Item description
    styles.add(ParagraphStyle(
        'ItemDesc',
        parent=styles['Normal'],
        fontSize=9,
        textColor=COLORS['secondary'],
        leading=12
    ))

    return styles


def create_header_table(data, styles):
    """Create the dark header section."""
    company = data.get('company_name', 'Unknown Company')
    date = data.get('report_date', datetime.now().strftime('%B %d, %Y'))
    url = data.get('source_url', '')

    header_content = [
        [Paragraph('<font color="white" size="9">ACCOUNT RESEARCH REPORT</font>', styles['Normal'])],
        [Paragraph(f'<font color="white" size="20"><b>{company}</b></font>', styles['Normal'])],
        [Spacer(1, 8)],
        [Paragraph(f'<font color="#94a3b8" size="9"><b>Date:</b> {date}  |  <b>Source:</b> {url}  |  <b>Analyst:</b> Claude AI</font>', styles['Normal'])]
    ]

    header_table = Table(header_content, colWidths=[7*inch])
    header_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), COLORS['primary']),
        ('LEFTPADDING', (0, 0), (-1, -1), 24),
        ('RIGHTPADDING', (0, 0), (-1, -1), 24),
        ('TOPPADDING', (0, 0), (0, 0), 20),
        ('BOTTOMPADDING', (0, -1), (-1, -1), 20),
    ]))

    return header_table


def create_section_heading(title, styles):
    """Create a section heading with bottom border."""
    elements = []
    elements.append(Paragraph(title, styles['SectionHeading']))
    elements.append(HRFlowable(width="100%", thickness=2, color=COLORS['border'], spaceAfter=8))
    return elements


def create_profile_table(profile_data):
    """Create the company profile table."""
    rows = []
    fields = [
        ('Company Name', 'name'),
        ('Industry', 'industry'),
        ('Headquarters', 'headquarters'),
        ('Founded', 'founded'),
        ('CEO/Founder', 'ceo'),
        ('Company Size', 'size'),
        ('Website', 'website'),
        ('Recent Funding', 'funding'),
    ]

    for label, key in fields:
        value = profile_data.get(key, '')
        if value:
            rows.append([label, value])

    if not rows:
        return None

    table = Table(rows, colWidths=[1.8*inch, 5.2*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), COLORS['bg_light']),
        ('TEXTCOLOR', (0, 0), (0, -1), COLORS['secondary']),
        ('TEXTCOLOR', (1, 0), (1, -1), COLORS['secondary']),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('PADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, COLORS['border']),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 0), (-1, -1), [COLORS['bg_light'], COLORS['white']]),
    ]))

    return table


def create_bordered_item(title, description, accent_color, styles):
    """Create a left-bordered item block."""
    content = []
    if title:
        content.append([Paragraph(f'<b>{title}</b>', styles['ItemTitle'])])
    if description:
        content.append([Paragraph(description, styles['ItemDesc'])])

    if not content:
        return None

    inner_table = Table(content, colWidths=[6.6*inch])
    inner_table.setStyle(TableStyle([
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))

    outer_table = Table([[inner_table]], colWidths=[7*inch])
    outer_table.setStyle(TableStyle([
        ('LINEAFTER', (0, 0), (0, -1), 0, COLORS['white']),
        ('LINEBEFORE', (0, 0), (0, -1), 4, accent_color),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#fafafa')),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
    ]))

    return outer_table


def create_competitor_table(competitors, styles):
    """Create the competitor comparison table with proper text wrapping."""
    if not competitors:
        return None

    # Create cell style for wrapping text
    cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontSize=9,
        textColor=COLORS['secondary'],
        leading=12
    )
    cell_style_bold = ParagraphStyle(
        'TableCellBold',
        parent=cell_style,
        fontName='Helvetica-Bold'
    )
    header_style = ParagraphStyle(
        'TableHeader',
        parent=cell_style,
        fontName='Helvetica-Bold',
        textColor=COLORS['secondary']
    )

    # Create header row with Paragraphs
    header = [
        Paragraph('Competitor', header_style),
        Paragraph('Key Strengths', header_style),
        Paragraph('Differentiation', header_style)
    ]
    rows = [header]

    # Create data rows with Paragraphs for text wrapping
    for comp in competitors:
        rows.append([
            Paragraph(comp.get('name', ''), cell_style_bold),
            Paragraph(comp.get('strengths', ''), cell_style),
            Paragraph(comp.get('differentiation', ''), cell_style)
        ])

    table = Table(rows, colWidths=[1.6*inch, 2.7*inch, 2.7*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), COLORS['bg_light']),
        ('PADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, COLORS['border']),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))

    return table


def create_tags(keywords, color_map, styles):
    """Create keyword tags as a wrapped paragraph."""
    if not keywords:
        return None

    tags_text = '  '.join([f'<font color="{color_map.get(kw, "#334155")}" size="9">[{kw}]</font>' for kw in keywords])
    return Paragraph(tags_text, styles['TagText'])


def create_bullet_list(items, bullet_color, styles):
    """Create a simple bullet list."""
    if not items:
        return None

    elements = []
    for item in items:
        bullet_html = f'<font color="{bullet_color}">•</font>  {item}'
        elements.append(Paragraph(bullet_html, styles['ReportBody']))

    return elements


def generate_pdf(data, output_path):
    """Generate the complete PDF report."""
    styles = create_styles()

    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=0.5*inch,
        leftMargin=0.5*inch,
        topMargin=0.5*inch,
        bottomMargin=0.5*inch
    )

    story = []

    # Header
    story.append(create_header_table(data, styles))
    story.append(Spacer(1, 16))

    # Executive Summary
    if data.get('executive_summary'):
        story.extend(create_section_heading('Executive Summary', styles))
        story.append(Paragraph(data['executive_summary'], styles['ReportBody']))
        story.append(Spacer(1, 8))

    # Company Profile
    if data.get('profile'):
        story.extend(create_section_heading('Company Profile', styles))
        profile_table = create_profile_table(data['profile'])
        if profile_table:
            story.append(KeepTogether([profile_table]))
        story.append(Spacer(1, 8))

    # Products & Services
    if data.get('products'):
        story.extend(create_section_heading('Products & Services', styles))

        if data['products'].get('offerings'):
            story.append(Paragraph('<b>Core Offerings</b>', styles['SubHeading']))
            for item in data['products']['offerings']:
                block = create_bordered_item(item.get('name'), item.get('description'), COLORS['accent_blue'], styles)
                if block:
                    story.append(KeepTogether([block, Spacer(1, 6)]))

        if data['products'].get('differentiators'):
            story.append(Paragraph('<b>Key Differentiators</b>', styles['SubHeading']))
            for diff in data['products']['differentiators']:
                block = create_bordered_item(diff, None, COLORS['accent_emerald'], styles)
                if block:
                    story.append(block)
                    story.append(Spacer(1, 4))

        if data['products'].get('tech_stack'):
            story.append(Paragraph('<b>Technology Stack</b>', styles['SubHeading']))
            tech_text = '  |  '.join([f'<b>{k}:</b> {v}' for k, v in data['products']['tech_stack'].items()])
            story.append(Paragraph(tech_text, styles['MutedText']))

        story.append(Spacer(1, 8))

    # Target Market
    if data.get('target_market'):
        story.extend(create_section_heading('Target Market', styles))

        if data['target_market'].get('segments'):
            story.append(Paragraph(data['target_market']['segments'], styles['ReportBody']))

        if data['target_market'].get('verticals'):
            story.append(Paragraph('<b>Industry Verticals</b>', styles['SubHeading']))
            verticals_text = '  '.join([f'[{v}]' for v in data['target_market']['verticals']])
            story.append(Paragraph(verticals_text, styles['MutedText']))

        if data['target_market'].get('personas'):
            story.append(Paragraph('<b>Buyer Personas</b>', styles['SubHeading']))
            for persona in data['target_market']['personas']:
                block = create_bordered_item(persona.get('title'), persona.get('description'), COLORS['accent_violet'], styles)
                if block:
                    story.append(block)
                    story.append(Spacer(1, 4))

        if data['target_market'].get('business_model'):
            story.append(Paragraph('<b>Business Model</b>', styles['SubHeading']))
            story.append(Paragraph(data['target_market']['business_model'], styles['ReportBody']))

        story.append(Spacer(1, 8))

    # Use Cases & Pain Points (conditional page break only if needed)
    if data.get('use_cases'):
        # Use CondPageBreak to only break if less than 2 inches remain
        story.append(CondPageBreak(2*inch))
        story.extend(create_section_heading('Use Cases & Pain Points', styles))
        for uc in data['use_cases']:
            block = create_bordered_item(uc.get('title'), uc.get('description'), COLORS['accent_amber'], styles)
            if block:
                story.append(KeepTogether([block, Spacer(1, 6)]))
        story.append(Spacer(1, 8))

    # Competitive Landscape
    if data.get('competitors'):
        story.extend(create_section_heading('Competitive Landscape', styles))
        comp_table = create_competitor_table(data['competitors'], styles)
        if comp_table:
            story.append(KeepTogether([comp_table]))

        if data.get('competitive_positioning'):
            story.append(Spacer(1, 8))
            story.append(Paragraph('<b>Competitive Positioning</b>', styles['SubHeading']))
            story.append(Paragraph(data['competitive_positioning'], styles['ReportBody']))

        story.append(Spacer(1, 8))

    # Industry Dynamics
    if data.get('industry'):
        story.extend(create_section_heading('Industry Dynamics', styles))

        if data['industry'].get('trends'):
            story.append(Paragraph('<b>Market Trends</b>', styles['SubHeading']))
            for trend in data['industry']['trends']:
                story.append(Paragraph(f'<font color="#3b82f6">•</font>  {trend}', styles['ReportBody']))

        if data['industry'].get('opportunities'):
            story.append(Paragraph('<b>Growth Opportunities</b>', styles['SubHeading']))
            for opp in data['industry']['opportunities']:
                story.append(Paragraph(f'<font color="#10b981">•</font>  {opp}', styles['ReportBody']))

        if data['industry'].get('challenges'):
            story.append(Paragraph('<b>Challenges</b>', styles['SubHeading']))
            for ch in data['industry']['challenges']:
                story.append(Paragraph(f'<font color="#f59e0b">•</font>  {ch}', styles['ReportBody']))

        story.append(Spacer(1, 8))

    # Recent Developments
    if data.get('developments'):
        story.extend(create_section_heading('Recent Developments', styles))
        for dev in data['developments']:
            date_str = dev.get('date', '')
            title = dev.get('title', '')
            desc = dev.get('description', '')
            block = create_bordered_item(f'<font color="#14b8a6">{date_str}</font> — {title}', desc, COLORS['accent_teal'], styles)
            if block:
                story.append(KeepTogether([block, Spacer(1, 6)]))
        story.append(Spacer(1, 8))

    # Lead Generation Intelligence (conditional page break only if needed)
    if data.get('lead_gen'):
        # Use CondPageBreak to only break if less than 2 inches remain
        story.append(CondPageBreak(2*inch))
        story.extend(create_section_heading('Lead Generation Intelligence', styles))

        kw = data['lead_gen'].get('keywords', {})
        if kw.get('primary'):
            story.append(Paragraph('<b>Primary Service Keywords</b>', styles['SubHeading']))
            story.append(Paragraph('  '.join([f'<font color="#3b82f6">[{k}]</font>' for k in kw['primary']]), styles['TagText']))

        if kw.get('vertical'):
            story.append(Paragraph('<b>Vertical Keywords</b>', styles['SubHeading']))
            story.append(Paragraph('  '.join([f'<font color="#10b981">[{k}]</font>' for k in kw['vertical']]), styles['TagText']))

        if kw.get('technology'):
            story.append(Paragraph('<b>Technology Keywords</b>', styles['SubHeading']))
            story.append(Paragraph('  '.join([f'<font color="#8b5cf6">[{k}]</font>' for k in kw['technology']]), styles['TagText']))

        if kw.get('pain_point'):
            story.append(Paragraph('<b>Pain Point Keywords</b>', styles['SubHeading']))
            story.append(Paragraph('  '.join([f'<font color="#f59e0b">[{k}]</font>' for k in kw['pain_point']]), styles['TagText']))

        if data['lead_gen'].get('outreach_angles'):
            story.append(Spacer(1, 8))
            story.append(Paragraph('<b>Outreach Angles</b>', styles['SubHeading']))
            for angle in data['lead_gen']['outreach_angles']:
                block = create_bordered_item(angle.get('title'), angle.get('description'), COLORS['accent_indigo'], styles)
                if block:
                    story.append(block)
                    story.append(Spacer(1, 4))

        if data['lead_gen'].get('partnership_targets'):
            story.append(Spacer(1, 8))
            story.append(Paragraph('<b>Partnership Targets</b>', styles['SubHeading']))
            for partner in data['lead_gen']['partnership_targets']:
                block = create_bordered_item(partner.get('name'), partner.get('rationale'), COLORS['accent_rose'], styles)
                if block:
                    story.append(block)
                    story.append(Spacer(1, 4))

        story.append(Spacer(1, 8))

    # Information Gaps
    if data.get('info_gaps'):
        story.extend(create_section_heading('Information Gaps', styles))
        story.append(Paragraph('The following information was not publicly available:', styles['MutedText']))
        for gap in data['info_gaps']:
            story.append(Paragraph(f'<font color="#94a3b8">•</font>  {gap}', styles['MutedText']))
        story.append(Spacer(1, 8))

    # Footer
    story.append(Spacer(1, 16))
    story.append(HRFlowable(width="100%", thickness=1, color=COLORS['border']))
    report_date = data.get('report_date', datetime.now().strftime('%B %d, %Y'))
    footer_text = f'This report was prepared for business development and sales intelligence purposes. All information is based on publicly available sources and is current as of {report_date}. Verify critical details before making business decisions.'
    story.append(Paragraph(footer_text, styles['MutedText']))

    # Build PDF
    doc.build(story)
    return output_path


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python generate_report.py input.json output.pdf")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    with open(input_file, 'r') as f:
        data = json.load(f)

    generate_pdf(data, output_file)
    print(f"Report generated: {output_file}")
```

