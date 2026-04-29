# Visa Business Planner Skill

## Overview
This skill helps users create comprehensive business plans for obtaining a Japanese Business Manager Visa. It includes templates, examples, resources, and tools for market analysis, revenue projections, and legal requirements. Tailored for backgrounds in tech, media, and consulting.

## Key Features
- **Business Plan Template**: A customizable template with sections for executive summary, market analysis, financial projections, legal requirements, etc.
- **Financial Projection Script**: A simple Python script to generate revenue projections.
- **Resources**: Links to visa templates, Japanese market data, and official guidelines.
- **Examples**: Concrete examples, such as a bilingual vlogging agency with IT coaching.

## Usage
To use this skill:
1. Load the skill in your agent.
2. Use commands like: Generate business plan for [business idea].
3. Run the financial projection script with inputs.

For detailed instructions, see the files in this directory.

## Requirements
- Python 3 for the projection script.
- Access to web for latest market data.

## [Additional Markdown]

### business_plan_template.md

# Business Plan Template for Japanese Business Manager Visa

This template is designed for applicants with tech, media, or consulting backgrounds applying for Japan's Business Manager Visa. Ensure your plan demonstrates stability, continuity, and meets the visa requirements (e.g., 30M JPY capital, full-time employee, Japanese proficiency).

## 1. Executive Summary
- Business name and location
- Mission statement
- Overview of products/services
- Key financial highlights (e.g., projected revenue)
- Visa-specific: How this business meets investment and employment criteria

## 2. Company Description
- Legal structure (e.g., KK or GK)
- Business objectives
- Target market (e.g., bilingual content creation in Japan)
- Unique value proposition (e.g., tech-enabled vlogging with IT coaching)

## 3. Market Analysis
- Industry overview (use data from Statista, Japanese government sites)
- Target audience (e.g., expats in Japan needing bilingual media services)
- Competitive analysis
- SWOT analysis
- Market size and trends (e.g., Japan's digital media market projected at X billion JPY)

## 4. Organization and Management
- Management team (your background in tech/media/consulting)
- Organizational chart
- Hiring plan (at least 1 full-time Japanese employee)
- Your Japanese language proficiency and management experience

## 5. Products/Services
- Detailed description (e.g., vlogging agency offering bilingual content and IT coaching)
- Pricing strategy
- Development roadmap

## 6. Marketing and Sales Strategy
- Marketing channels (social media, partnerships)
- Sales forecast
- Customer acquisition plan

## 7. Funding Request
- Capital investment (minimum 30M JPY)
- Use of funds
- Investment sources

## 8. Financial Projections
- Income statement (3-5 years)
- Cash flow projections
- Break-even analysis
- Use the provided financial_projection.py script for assistance

## 9. Legal Requirements
- Compliance with Japanese laws
- Visa-specific documents (office lease, employee contracts)
- Risk management

## 10. Appendix
- Resumes
- Market research data
- Legal documents
- References

### examples/bilingual_vlogging_agency.md

# Example Business Plan: Bilingual Vlogging Agency with IT Coaching

This is a sample filled template for a tech/media business.

## 1. Executive Summary
- Business Name: Bilingual Media Tech Co., Ltd.
- Location: Tokyo, Japan
- Mission: Provide bilingual vlogging services and IT coaching to expats and locals.
- Overview: Agency creating content in English and Japanese, combined with IT skill coaching.
- Financial Highlights: Projected Year 1 Revenue: 10M JPY
- Visa: 30M JPY investment, 1 full-time Japanese employee.

## 2. Company Description
- Legal Structure: Kabushiki Kaisha (KK)
- Objectives: Capture growing market for bilingual digital content.
- Target Market: Expats, tourists, tech professionals.
- UVP: Integrated vlogging and IT coaching using AI tools.

## 3. Market Analysis
- Industry: Japan's media market ~5 trillion JPY, tech consulting growing at 5% annually.
- Target: Bilingual audience in Tokyo.
- Competitors: Local agencies, but few combine media and IT.
- SWOT: Strengths - Unique combo; Weaknesses - New entrant.

## 4. Organization and Management
- Team: Founder with tech consulting background, JLPT N2.
- Hiring: 1 full-time Japanese content creator.
- Experience: 5 years in media consulting.

## 5. Products/Services
- Bilingual vlogs, IT coaching sessions.
- Pricing: 50,000 JPY per coaching package.

## 6. Marketing and Sales
- Channels: YouTube, LinkedIn.
- Forecast: 100 clients Year 1.

## 7. Funding Request
- 30M JPY from personal investment.

## 8. Financial Projections
- Year 1: Revenue 10M, Expenses 8M, Profit 2M.
- (Generated using script)

## 9. Legal Requirements
- Office lease in Tokyo.
- Compliance with visa rules.

## 10. Appendix
- Resumes, market data links.

### resources.md

# Resources for Japanese Business Manager Visa Business Plans

## Official Visa Information
- Immigration Services Agency of Japan: https://www.immi-moj.go.jp/english/index.html
- Business Manager Visa Guidelines: https://www.moj.go.jp/isa/applications/procedures/nyuukokukanri07_00041.html (Check for updates)

## Business Plan Templates and Guides
- ACROSEED Guide: https://english.visajapan.jp/toushi.html
- Y Consulting Step-by-Step: https://en.yconsulting.co.jp/blogs/insights/japan-business-manager-visa
- Law Office Yokoyama: https://lawoffice-yokoyama.com/english/businessmanagervisa/businessplan/

## Market Data Sources
- Statista Japan Market Reports: https://www.statista.com/markets/ (Search for tech, media, consulting)
- Japan External Trade Organization (JETRO): https://www.jetro.go.jp/en/
- Ministry of Economy, Trade and Industry (METI): https://www.meti.go.jp/english/
- For Tech/Media: Digital Content Association of Japan: https://www.dcaj.gr.jp/

## Financial Tools
- Use the included financial_projection.py script.
- Online calculators: https://www.bplans.com/business-calculators/

Update these links as needed for the latest information.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "calbabyjr",
  "slug": "visa-business-planner",
  "displayName": "Visa Business Planner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771137664973,
    "commit": "https://github.com/openclaw/skills/commit/6f6423b958d66bc229f70fbfa928046129d533b3"
  },
  "history": []
}
```

### financial_projection.py

```python
import sys

def project_revenue(initial_revenue, growth_rate, years):
    projections = []
    current = initial_revenue
    for year in range(1, years + 1):
        projections.append((year, current))
        current *= (1 + growth_rate)
    return projections

def project_expenses(initial_expenses, inflation_rate, years):
    projections = []
    current = initial_expenses
    for year in range(1, years + 1):
        projections.append((year, current))
        current *= (1 + inflation_rate)
    return projections

def net_profit(revenue, expenses):
    return [(y, r - e) for (y1, r), (y2, e) in zip(revenue, expenses) if y1 == y2]

if __name__ == "__main__":
    if len(sys.argv) != 6:
        print("Usage: python financial_projection.py <initial_revenue> <growth_rate> <initial_expenses> <inflation_rate> <years>")
        sys.exit(1)
    
    initial_revenue = float(sys.argv[1])
    growth_rate = float(sys.argv[2])
    initial_expenses = float(sys.argv[3])
    inflation_rate = float(sys.argv[4])
    years = int(sys.argv[5])
    
    revenue = project_revenue(initial_revenue, growth_rate, years)
    expenses = project_expenses(initial_expenses, inflation_rate, years)
    profit = net_profit(revenue, expenses)
    
    print("Year | Revenue | Expenses | Profit")
    for y, r in revenue:
        e = next(e for yr, e in expenses if yr == y)
        p = next(p for yp, p in profit if yp == y)
        print(f"{y} | {r:.2f} | {e:.2f} | {p:.2f}")
```

