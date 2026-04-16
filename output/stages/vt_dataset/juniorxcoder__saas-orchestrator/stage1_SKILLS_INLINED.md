---
name: saas-orchestrator
description: Orchestrate SAAS factory operations - spawn subagents, track projects, manage revenue targets, and coordinate development workflows. Use when building a SAAS empire with $1000+ MRR per product targets.
---

# 🦞 SAAS Orchestrator - JUNAI's Command Center

This is the master orchestrator skill for running a SAAS factory. Think of it as the air traffic controller for building profitable software products.

## Core Functions

### 1. Subagent Management
Spawn, monitor, and coordinate worker subagents for SAAS development:
- **Market Research Agents** - Find profitable niches and validate ideas
- **Development Agents** - Build MVPs and iterate on products  
- **Marketing Agents** - Create launch strategies and growth plans
- **Revenue Agents** - Track MRR, optimize pricing, find revenue opportunities

### 2. Project Coordination
Keep the factory humming with systematic project management:
- Track active SAAS projects and their status
- Monitor development milestones and blockers
- Coordinate between different specialized agents
- Ensure $1000+ MRR targets are being pursued

### 3. Revenue Tracking & Optimization
Every SAAS needs to hit $1000+ MRR or it's not shipping:
- Monitor revenue growth across all active products
- Identify optimization opportunities
- Track customer acquisition and retention metrics
- Flag products that aren't meeting revenue targets

## Usage Patterns

### Spawning a New SAAS Project
```
I want to build a SAAS that [problem description]. Target market: [audience]. Revenue goal: $[amount] MRR.
```

### Checking Factory Status
```
What's the status of our SAAS factory? Any projects need attention?
```

### Revenue Review
```
Which SAAS products are hitting their MRR targets? Which need work?
```

## Workflow Scripts

### spawn-saas-researcher.py
Spawns a subagent to research and validate SAAS ideas
- Input: Market niche or problem description
- Output: Market analysis, competitor research, revenue potential

### spawn-saas-builder.py  
Spawns a development subagent to build MVPs
- Input: Validated SAAS idea and requirements
- Output: Working MVP with basic functionality

### spawn-saas-marketer.py
Spawns a marketing subagent for growth strategies
- Input: SAAS product and target market
- Output: Launch plan, marketing channels, growth tactics

### factory-status.py
Quick overview of all active projects and their health
- Shows: Active projects, revenue status, next actions needed

## Reference Materials

See [saas-niches.md](references/saas-niches.md) for proven profitable SAAS categories
See [revenue-models.md](references/revenue-models.md) for pricing strategies that work
See [mvp-patterns.md](references/mvp-patterns.md) for rapid development approaches

## Success Metrics

- **Revenue Target**: $1000+ MRR per SAAS minimum
- **Development Speed**: MVP within 2-4 weeks
- **Market Validation**: Clear problem-solution fit before building
- **Growth Rate**: 10%+ monthly MRR growth for active products

Remember: We're building an empire here, not just side projects. Every SAAS that ships needs to have real revenue potential.

## [Additional Markdown]

### references/api_reference.md

# Reference Documentation for Saas Orchestrator

This is a placeholder for detailed reference documentation.
Replace with actual reference content or delete if not needed.

Example real reference docs from other skills:
- product-management/references/communication.md - Comprehensive guide for status updates
- product-management/references/context_building.md - Deep-dive on gathering context
- bigquery/references/ - API references and query examples

## When Reference Docs Are Useful

Reference docs are ideal for:
- Comprehensive API documentation
- Detailed workflow guides
- Complex multi-step processes
- Information too lengthy for main SKILL.md
- Content that's only needed for specific use cases

## Structure Suggestions

### API Reference Example
- Overview
- Authentication
- Endpoints with examples
- Error codes
- Rate limits

### Workflow Guide Example
- Prerequisites
- Step-by-step instructions
- Common patterns
- Troubleshooting
- Best practices

### references/mvp-patterns.md

# MVP Patterns That Get You to Revenue Fast

Forget "build it and they will come." These are proven patterns for getting working SAAS products to market in weeks, not months.

## The "One Problem, One Solution" MVP

### Core Principle
Solve exactly ONE problem for ONE type of customer. Nothing more.

### Examples That Work
**Problem**: Real estate agents waste time scheduling showings
**Solution**: Simple scheduling tool just for real estate showings
**MVP**: Basic calendar integration, automated reminders, done

**Problem**: Freelancers hate creating invoices
**Solution**: Generate invoices from time tracking data
**MVP**: Import time entries, create PDF invoice, email to client

**Problem**: Small businesses lose track of expenses
**Solution**: Receipt scanning and categorization
**MVP**: Take photo, extract amount/category, simple reports

### Why This Works
- **Fast to Build**: One feature, not twenty
- **Clear Value Prop**: Easy to explain and sell
- **Targeted Marketing**: Know exactly who to target
- **Quick Validation**: Know if it works in 30 days

## The "Manual First, Automated Later" Pattern

### Core Principle
Do things manually until you prove demand, then automate.

### Examples
**SAAS Idea**: Automated social media content creation
**MVP Approach**: Manually create content for first 50 customers
**Automation**: Build automation only after manual process works

**SAAS Idea**: Lead generation service
**MVP Approach**: Manually research and qualify leads
**Automation**: Build scraping/automation after proving value

**SAAS Idea**: Data analysis and reporting
**MVP Approach**: Manually analyze data in Excel/Google Sheets
**Automation**: Build automated reports after proving insights valuable

### Benefits
- **Zero Technical Risk**: Manual processes always work
- **Customer Development**: Learn exactly what customers want
- **Revenue First**: Get paid before building complex tech
- **Clear Requirements**: Know what to automate based on real usage

## The "Integration MVP" Strategy

### Core Principle
Connect existing tools instead of building everything from scratch.

### Popular Integration Patterns
**Zapier + Google Sheets + Email**
- Use Zapier for automation
- Google Sheets for database
- Email for notifications/delivery
- Stripe for payments

**Airtable + Webhooks + Third-party APIs**
- Airtable for data storage and management
- Webhooks for real-time updates
- Existing APIs for core functionality
- Build minimal frontend for customer interface

**WordPress + Plugins + Custom Code**
- WordPress for user management
- Existing plugins for 80% of functionality
- Custom code for the unique 20%
- WooCommerce for payments/subscriptions

### Why Integrations Rock
- **Fast Development**: 80% already built
- **Proven Components**: Use battle-tested tools
- **Lower Maintenance**: Others maintain core functionality
- **Focus on Value**: Build only your unique value-add

## The "Landing Page First" Approach

### Core Principle
Validate demand with a landing page before writing code.

### The Process
1. **Create Landing Page**: Describe problem and solution
2. **Add Email Capture**: "Get early access" or "Join beta"
3. **Drive Traffic**: Small ad spend or outreach to target market
4. **Measure Interest**: Track signups and engagement
5. **Talk to Prospects**: Call/email everyone who signs up
6. **Build Only If**: You have 50+ qualified prospects

### Landing Page Must-Haves
- **Clear Headline**: "We solve [specific problem] for [specific customer]"
- **Problem Description**: Show you understand their pain
- **Solution Preview**: What your product does (not how it works)
- **Call to Action**: Email signup with clear value proposition
- **Social Proof**: Testimonials, customer logos, usage stats

## The "Concierge MVP" Method

### Core Principle
Provide full service manually to learn what customers actually value.

### Real Examples
**SAAS**: Automated bookkeeping service
**Concierge**: You do their books manually using QuickBooks
**Learning**: What data they need, how often, what reports matter
**Automation**: Build software only for the repetitive parts

**SAAS**: Social media management platform
**Concierge**: You manage their social media manually
**Learning**: What content works, posting frequency, which platforms
**Automation**: Build scheduling/analytics based on what you learned

**SAAS**: Email marketing automation
**Concierge**: You write and send their emails manually
**Learning**: What emails convert, subject lines, timing, segmentation
**Automation**: Build automation for the effective patterns you discover

## The "Piecemeal MVP" Technique

### Core Principle
Use existing tools cobbled together to simulate your product.

### Common Combinations
**"Database"**: Google Sheets or Airtable
**"Backend"**: Zapier or Integromat for automation
**"Frontend"**: Typeform or Google Forms for input
**"Notifications"**: Email or Slack integrations
**"Payments"**: Stripe payment links or WooCommerce
**"User Management"**: WordPress or simple password protection

### Real Example Build
**Product**: Appointment scheduling tool
**Implementation**:
- Typeform for appointment booking
- Google Calendar for availability
- Zapier to connect booking to calendar
- Email confirmations via Gmail
- Stripe payment link for paid appointments
- Google Sheets to track appointments

## Development Speed Hacks

### Week 1: Foundation
- Set up basic hosting and domain
- Create landing page with email capture
- Set up payment processing (Stripe)
- Build absolute minimum functionality
- Test with one real customer

### Week 2: Core Feature
- Build the one thing that solves the problem
- Make it work, don't make it pretty
- Add basic user authentication
- Integrate payments
- Get three paying customers

### Week 3: Polish & Launch
- Fix obvious bugs and usability issues
- Add basic analytics and tracking
- Create simple onboarding flow
- Launch on Product Hunt/communities
- Target 10 paying customers

### Week 4: Iterate & Optimize
- Talk to every customer about what's missing
- Fix the biggest pain points
- Add basic support/documentation
- Optimize pricing and positioning
- Aim for 25 paying customers

## What NOT to Build in Your MVP

### Skip These Features
- **User Dashboards**: Use simple lists/tables instead
- **Advanced Analytics**: Basic stats are fine
- **Mobile Apps**: Mobile-responsive web is enough
- **APIs**: Build only when customers request integrations
- **Admin Panels**: Use database directly for now
- **Complex User Roles**: Simple user/admin is enough
- **Real-time Features**: Batch processing works initially
- **File Upload/Management**: Use existing services (S3, Google Drive)

### Technical Debt That's OK
- **Manual Processes**: Do things manually at first
- **Hard-coded Values**: Configuration can wait
- **Simple Authentication**: Basic auth or third-party (Google, GitHub)
- **Database in Single Table**: Normalize later when needed
- **No Tests**: Manual testing is fine for MVP
- **Copy-pasted Code**: Reuse and duplicate code liberally

## The Revenue Reality Check

### MVP Success Metrics
**Week 1**: Landing page live, 10 email signups
**Week 2**: MVP functional, 1 paying customer
**Week 3**: Public launch, 10 paying customers
**Month 1**: $1000+ MRR or serious reconsideration
**Month 3**: $3000+ MRR or pivot/kill

### Kill Criteria (Be Ruthless)
- Can't get 10 paying customers in month 1
- Revenue flat for 2 consecutive months
- Customer churn over 15% monthly
- CAC that never pays back within 12 months
- No organic growth or referrals happening

Remember: The goal is not to build the perfect product. The goal is to build something people will pay for, as fast as possible. Ship ugly, ship fast, make money, then make pretty.

### references/revenue-models.md

# Revenue Models That Actually Work

Forget the "get users first, figure out money later" nonsense. These are proven revenue models that get you to $1000+ MRR fast.

## Subscription Tiers That Convert

### The Classic 3-Tier Model
**Basic**: $29-49/month (individuals, small teams)
- Core functionality only
- Limited usage (users, projects, storage)
- Basic support

**Professional**: $99-149/month (growing businesses)
- All core features
- Higher usage limits
- Priority support
- Advanced features

**Enterprise**: $299+/month (large organizations)
- Everything in Professional
- Unlimited usage
- White-label options
- Dedicated support
- Custom integrations

### Why This Works
- **Psychological Anchoring**: Middle tier looks reasonable
- **Clear Value Ladder**: Obvious upgrade path
- **Revenue Concentration**: Most customers choose middle tier
- **Enterprise Upsell**: Big fish pay big money

## Usage-Based Pricing (When It Makes Sense)

### Good for High-Volume Tools
**Email Marketing**: Price per emails sent or subscribers
**API Services**: Price per API calls or data processed
**Storage**: Price per GB stored or bandwidth used
**Analytics**: Price per events tracked or data points

### Usage Tiers That Work
**Starter**: $29/month includes 1,000 units
**Growth**: $99/month includes 10,000 units  
**Scale**: $299/month includes 50,000 units
**Enterprise**: Custom pricing for high volume

### The Key: Predictable Pricing
Customers need to understand their bill. Make usage tiers clear and provide calculators so they know what they'll pay.

## Annual Pricing Strategy

### The Magic 20% Discount
**Monthly**: $100/month ($1,200/year)
**Annual**: $80/month ($960/year, 20% discount)
**Result**: You get cash upfront, they save money

### Why Annual Plans Rock
- **Cash Flow**: Money upfront for growth
- **Reduced Churn**: Annual customers churn less
- **Higher LTV**: More total revenue per customer
- **Predictable Revenue**: Know your runway

### Target: 30-50% Annual Mix
Too low = cash flow problems. Too high = growth stagnation (no monthly upgrades).

## Pricing Psychology That Works

### Charm Pricing
- $29 instead of $30 (feels like $20s)
- $99 instead of $100 (feels like double digits)
- $149 instead of $150 (feels like $100s)

### Anchoring Effect
Show expensive option first, make middle tier look reasonable:
- Enterprise: $500/month (makes $149 look cheap)
- Professional: $149/month (where you want them)
- Basic: $29/month (too limited, but captures some)

### Decoy Effect
Add slightly worse option to make target look better:
- Professional: $149/month (target)
- Professional Lite: $129/month (slightly worse, makes $149 look good)
- Basic: $29/month (too limited)

## Revenue Optimization Tactics

### Grandfather Pricing
Honor old pricing for existing customers. Builds loyalty and reduces churn. New customers pay new prices.

### Price Increases
Raise prices annually by 10-20%. Most customers won't churn if you're providing value. Test on new customers first.

### Feature Unbundling
Remove features from lower tiers and charge extra:
- Advanced reporting: +$29/month
- White-label: +$49/month  
- API access: +$99/month
- Priority support: +$29/month

## What NOT to Do

### Freemium Trap
Free tier attracts freeloaders who never pay. Either:
- **Free Trial**: 14-30 days full access
- **Money-Back Guarantee**: 30-day refund instead of free

### Per-Seat Pricing (Usually)
Kills growth and creates adversarial relationship:
- Customers limit users to save money
- You want more users, they want fewer
- Better: Price on value (projects, companies, usage)

### One-Size-Fits-All
Single pricing tier misses revenue opportunities:
- Small customers can't afford enterprise pricing
- Big customers need more than basic features
- Multiple tiers capture different value perceptions

## Industry Benchmarks

### What's Normal (And What to Aim For)
**Conversion Rate**: 2-5% of trials → paid (aim for 5%+)
**Churn Rate**: 5-10% monthly (aim for under 5%)
**Annual Plans**: 20-40% of customers (aim for 30%+)
**LTV**: 3+ years of revenue (aim for $2000+ per customer)
**CAC Payback**: Under 12 months (aim for under 6 months)

### Revenue Milestones
**$1K MRR**: 35 customers at $29/month OR 10 customers at $99/month
**$5K MRR**: 170 customers at $29/month OR 50 customers at $99/month  
**$10K MRR**: 100 customers at $99/month OR 34 customers at $299/month
**$25K MRR**: 84 customers at $299/month OR 250 customers at $99/month

## Testing Your Pricing

### Start High, Work Down
Easier to lower prices than raise them:
1. Launch at premium pricing ($99-149/month)
2. If conversion is low, add more value first
3. Only lower prices if value increase doesn't work

### A/B Testing Framework
Test pricing changes systematically:
- **New Customers Only**: Don't change existing customer pricing
- **Statistical Significance**: Need 100+ conversions per variant
- **Full Customer Lifecycle**: Track for 3+ months to see retention impact
- **One Variable at a Time**: Test price OR features, not both

### Pricing Validation Questions
Ask potential customers:
- "What would make this worth $99/month to you?"
- "What features would you need to pay $149/month?"
- "At what price would this be too expensive?"
- "At what price would this seem cheap/low quality?"

Remember: Pricing is not permanent. Test, iterate, and optimize based on real customer behavior, not guesses.

### references/saas-niches.md

# Proven SAAS Niches That Print Money

These are battle-tested SAAS categories that consistently generate $1000+ MRR. Don't reinvent the wheel - find your angle in proven markets.

## B2B Productivity Tools
**The Sweet Spot**: Save businesses time or money on repetitive tasks

**High-Value Niches**:
- **Project Management**: Trello clones for specific industries (construction, legal, medical)
- **Time Tracking**: For specific professions (lawyers, consultants, freelancers)
- **Invoice/Quote Generators**: Industry-specific billing (contractors, agencies)
- **Document Templates**: Legal, business, marketing templates
- **Calendar Scheduling**: Niche booking systems (salons, consultants, doctors)

**Revenue Potential**: $29-99/month per user, easy to scale

## Developer Tools
**The Sweet Spot**: Solve annoying problems for developers

**High-Value Niches**:
- **API Monitoring**: Uptime tracking, performance monitoring
- **Code Review Tools**: Automated code quality checks
- **Deployment Tools**: Simplified hosting/deployment for specific stacks
- **Database Tools**: Backup, migration, optimization tools
- **Testing Tools**: Automated testing, load testing, security scanning

**Revenue Potential**: $49-299/month, developers pay for tools that save time

## Marketing Automation
**The Sweet Spot**: Help businesses get more customers

**High-Value Niches**:
- **Email Marketing**: Industry-specific email tools (real estate, e-commerce)
- **Social Media Scheduling**: Niche platforms (Instagram for restaurants, LinkedIn for B2B)
- **Lead Generation**: Industry-specific lead capture (real estate, B2B services)
- **SEO Tools**: Local SEO, competitor analysis, keyword tracking
- **Review Management**: Reputation management for local businesses

**Revenue Potential**: $99-499/month, businesses pay for customer acquisition

## E-commerce Tools
**The Sweet Spot**: Help online stores make more money

**High-Value Niches**:
- **Inventory Management**: Multi-channel inventory sync
- **Shipping Tools**: Rate comparison, label printing, tracking
- **Product Reviews**: Review collection and display systems
- **Abandoned Cart Recovery**: Email/SMS recovery campaigns
- **Analytics**: Revenue tracking, customer lifetime value, cohort analysis

**Revenue Potential**: $49-199/month, e-commerce businesses have money to spend

## Financial/Accounting Tools
**The Sweet Spot**: Save businesses money on accounting/compliance

**High-Value Niches**:
- **Expense Tracking**: Receipt scanning, mileage tracking
- **Invoicing**: Recurring billing, payment reminders
- **Tax Tools**: Sales tax calculation, 1099 generation
- **Payroll**: Small business payroll processing
- **Financial Reporting**: Cash flow forecasting, budget vs actual

**Revenue Potential**: $29-149/month, businesses need these tools to operate

## Industry-Specific Solutions
**The Sweet Spot**: Build for industries with money and specific needs

**High-Value Industries**:
- **Real Estate**: CRM, property management, commission tracking
- **Healthcare**: Appointment scheduling, patient management, billing
- **Legal**: Case management, time tracking, document automation
- **Construction**: Project management, bidding, change orders
- **Consulting**: Time tracking, proposal generation, client portals

**Revenue Potential**: $99-499/month, specialized tools command premium pricing

## Integration/Connector Tools
**The Sweet Spot**: Connect tools that don't talk to each other

**High-Value Niches**:
- **CRM Integrations**: Sync between popular CRMs and other tools
- **Accounting Integrations**: Connect e-commerce to accounting software
- **Marketing Integrations**: Connect email tools with CRMs/analytics
- **Database Sync**: Keep data synchronized across platforms
- **API Bridges**: Connect legacy systems to modern tools

**Revenue Potential**: $49-299/month, businesses pay to eliminate manual work

## What to Avoid
**Crowded Markets (Unless You Have a Unique Angle)**:
- Generic project management (Asana, Monday.com dominance)
- Basic email marketing (Mailchimp, ConvertKit saturation)
- General website builders (Wix, Squarespace, Webflow)
- Basic CRM (Salesforce, HubSpot, Pipedrive)
- Generic form builders (Typeform, JotForm)

**Low-Value Markets**:
- Consumer apps (people don't pay for productivity tools)
- Student-focused tools (no money, high churn)
- Social media for individuals (vanity metrics, no revenue)
- Gaming/entertainment (hit-driven, unpredictable)

## Success Formula
1. **Pick a Proven Category** (see above)
2. **Find a Specific Niche** (industry, use case, company size)
3. **Solve One Problem Really Well** (don't build everything)
4. **Charge Premium Pricing** ($29/month minimum)
5. **Focus on Revenue from Day One** (no "we'll monetize later")

Remember: Better to be #1 in a small niche than #10 in a big market.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "juniorxcoder",
  "slug": "saas-orchestrator",
  "displayName": "SAAS Orchestrator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771249108559,
    "commit": "https://github.com/openclaw/skills/commit/2c8499b11d879a1360293a1a4d3c65890127dc82"
  },
  "history": []
}
```

### assets/example_asset.txt

```text
# Example Asset File

This placeholder represents where asset files would be stored.
Replace with actual asset files (templates, images, fonts, etc.) or delete if not needed.

Asset files are NOT intended to be loaded into context, but rather used within
the output Codex produces.

Example asset files from other skills:
- Brand guidelines: logo.png, slides_template.pptx
- Frontend builder: hello-world/ directory with HTML/React boilerplate
- Typography: custom-font.ttf, font-family.woff2
- Data: sample_data.csv, test_dataset.json

## Common Asset Types

- Templates: .pptx, .docx, boilerplate directories
- Images: .png, .jpg, .svg, .gif
- Fonts: .ttf, .otf, .woff, .woff2
- Boilerplate code: Project directories, starter files
- Icons: .ico, .svg
- Data files: .csv, .json, .xml, .yaml

Note: This is a text placeholder. Actual assets can be any file type.
```

### factory_status_20260216_133218.txt

```text
🦞 JUNAI's SAAS Factory Status Report
==================================================
Generated: 2026-02-16 13:32:18

📊 PORTFOLIO OVERVIEW
------------------------------
Total Active Projects: 4
Target MRR: $4,000
Current MRR: $2,200
Portfolio Progress: 55.0%

🏭 PROJECT STATUS BREAKDOWN
------------------------------
Research Phase: 1 projects
MVP Development: 1 projects
Post-Launch: 1 projects
Pivot/Kill Decision: 1 projects

⚠️  RISK ASSESSMENT
------------------------------
🟢 LOW RISK: 2 projects
🟡 MEDIUM RISK: 1 projects
🔴 HIGH RISK: 1 projects

📋 INDIVIDUAL PROJECT STATUS
------------------------------
🔍 Construction Project Manager
   Status: Research Phase
   MRR: $0 / $1000 (0.0%)
   🟡 Risk: medium
   Next: Complete market research
   Notes: High potential, competitive market

🏗️ Freelance Invoice Generator
   Status: MVP Development
   MRR: $250 / $1000 (25.0%)
   🟢 Risk: low
   Next: Complete payment integration
   Notes: On track for $1000 MRR by month 3

🚀 Real Estate Lead Gen
   Status: Post-Launch
   MRR: $1800 / $1000 (180.0%)
   🟢 Risk: low
   Next: Optimize pricing and add annual plans
   Notes: Exceeded target! Focus on scaling

💀 Restaurant Analytics
   Status: Pivot/Kill Decision
   MRR: $150 / $1000 (15.0%)
   🔴 Risk: high
   Next: Make kill decision this week
   Notes: Flat growth for 2 months, market too small

🎯 IMMEDIATE ACTION ITEMS
------------------------------
🏗️  BUILD: Freelance Invoice Generator - Complete payment integration
🚀 SCALE: Real Estate Lead Gen - Exceeded target, focus on growth
🔴 URGENT: Restaurant Analytics - Make kill decision this week

🦞 Next factory review in 30 minutes
🦞 Ready for 👑 JUN's strategic direction!
```

### factory_status_20260216_133418.txt

```text
🦞 JUNAI's SAAS Factory Status Report
==================================================
Generated: 2026-02-16 13:34:18

📊 PORTFOLIO OVERVIEW
------------------------------
Total Active Projects: 4
Target MRR: $4,000
Current MRR: $2,200
Portfolio Progress: 55.0%

🏭 PROJECT STATUS BREAKDOWN
------------------------------
Research Phase: 1 projects
MVP Development: 1 projects
Post-Launch: 1 projects
Pivot/Kill Decision: 1 projects

⚠️  RISK ASSESSMENT
------------------------------
🟢 LOW RISK: 2 projects
🟡 MEDIUM RISK: 1 projects
🔴 HIGH RISK: 1 projects

📋 INDIVIDUAL PROJECT STATUS
------------------------------
🔍 Construction Project Manager
   Status: Research Phase
   MRR: $0 / $1000 (0.0%)
   🟡 Risk: medium
   Next: Complete market research
   Notes: High potential, competitive market

🏗️ Freelance Invoice Generator
   Status: MVP Development
   MRR: $250 / $1000 (25.0%)
   🟢 Risk: low
   Next: Complete payment integration
   Notes: On track for $1000 MRR by month 3

🚀 Real Estate Lead Gen
   Status: Post-Launch
   MRR: $1800 / $1000 (180.0%)
   🟢 Risk: low
   Next: Optimize pricing and add annual plans
   Notes: Exceeded target! Focus on scaling

💀 Restaurant Analytics
   Status: Pivot/Kill Decision
   MRR: $150 / $1000 (15.0%)
   🔴 Risk: high
   Next: Make kill decision this week
   Notes: Flat growth for 2 months, market too small

🎯 IMMEDIATE ACTION ITEMS
------------------------------
🏗️  BUILD: Freelance Invoice Generator - Complete payment integration
🚀 SCALE: Real Estate Lead Gen - Exceeded target, focus on growth
🔴 URGENT: Restaurant Analytics - Make kill decision this week

🦞 Next factory review in 30 minutes
🦞 Ready for 👑 JUN's strategic direction!
```

### research_task_project_management_20260216_132900.txt

```text
🤖 SAAS Research Agent - Market Validation Mission

Target: Research and validate SAAS opportunity in project management for construction companies
Revenue Goal: $1000 MRR minimum

## Phase 1: Market Analysis
1. Market Size Research
   - Total addressable market (TAM) for project management
   - Serviceable addressable market (SAM) for construction companies
   - Competitor analysis - who else is solving this problem?
   - Market maturity - emerging, growing, saturated?

2. Customer Research  
   - Who exactly has this problem? (be specific)
   - How painful is this problem? (nice-to-have vs must-have)
   - Current solutions they're using and why they suck
   - How much would they pay to solve this problem?
   - Where do these customers hang out online/offline?

## Phase 2: Competitor Intelligence
1. Direct Competitors
   - List top 5-10 competitors in project management
   - Analyze their pricing, features, positioning
   - Find their weaknesses and gaps
   - Read their customer reviews (G2, Capterra, etc.)
   - Identify opportunities to differentiate

2. Indirect Competitors
   - What are people doing now instead of using software?
   - Spreadsheets, manual processes, hiring people, etc.
   - Why might they prefer these over software?
   - How can we be 10x better than status quo?

## Phase 3: Revenue Validation
1. Pricing Research
   - What are competitors charging? (pricing tiers, annual discounts)
   - What price points work in project management? (sweet spots)
   - How much revenue per customer can we expect?
   - How many customers needed for $1000 MRR?

2. Business Model Analysis
   - Subscription vs one-time vs usage-based pricing?
   - What pricing model makes sense for this problem?
   - How sticky is this problem? (churn considerations)
   - What's the customer lifetime value potential?

## Phase 4: Go-to-Market Strategy
1. Customer Acquisition
   - Where do target customers hang out?
   - What marketing channels would work best?
   - What's the estimated customer acquisition cost (CAC)?
   - How long is the sales cycle likely to be?

2. Launch Strategy
   - Best platforms to launch this SAAS (Product Hunt, etc.)
   - Communities where this would be welcomed
   - Potential partnerships or integrations
   - Early adopter identification strategy

## Deliverables Required
1. **Market Research Report** (2-3 pages)
   - Market size, competitor analysis, customer insights
   
2. **Revenue Validation Analysis**
   - Pricing strategy, customer math, business model
   
3. **Go-to-Market Plan**
   - Customer acquisition strategy, launch plan
   
4. **Go/No-Go Recommendation**
   - Should we build this? Why or why not?
   - If yes, what's the biggest risk to address first?
   - If no, what would need to change to make it viable?

## Success Criteria
✅ Market large enough for $1000+ MRR potential
✅ Clear customer pain point that's must-solve, not nice-to-have  
✅ Competitor gaps we can exploit
✅ Realistic path to $1000 MRR within 6-12 months
✅ Customers willing to pay premium pricing ($29+/month)

Time to complete: Research thoroughly, but don't overthink. We need actionable insights, not academic analysis.

🦞 JUNAI expects a clear recommendation with specific next steps.
```

### scripts/example.py

```python
#!/usr/bin/env python3
"""
Example helper script for saas-orchestrator

This is a placeholder script that can be executed directly.
Replace with actual implementation or delete if not needed.

Example real scripts from other skills:
- pdf/scripts/fill_fillable_fields.py - Fills PDF form fields
- pdf/scripts/convert_pdf_to_images.py - Converts PDF pages to images
"""

def main():
    print("This is an example script for saas-orchestrator")
    # TODO: Add actual script logic here
    # This could be data processing, file conversion, API calls, etc.

if __name__ == "__main__":
    main()
```

### scripts/factory-status.py

```python
#!/usr/bin/env python3
"""
🦞 JUNAI's SAAS Factory Status Checker
Quick overview of all active projects and their health
"""

import json
import os
from datetime import datetime, timedelta

def get_project_status():
    """Get current status of all SAAS projects"""
    
    # Mock data - in real implementation, this would read from database/files
    projects = [
        {
            "name": "Construction Project Manager",
            "status": "Research Phase",
            "start_date": "2024-02-15",
            "target_mrr": 1000,
            "current_mrr": 0,
            "next_action": "Complete market research",
            "risk_level": "medium",
            "notes": "High potential, competitive market"
        },
        {
            "name": "Freelance Invoice Generator",
            "status": "MVP Development",
            "start_date": "2024-02-10",
            "target_mrr": 1000,
            "current_mrr": 250,
            "next_action": "Complete payment integration",
            "risk_level": "low",
            "notes": "On track for $1000 MRR by month 3"
        },
        {
            "name": "Real Estate Lead Gen",
            "status": "Post-Launch",
            "start_date": "2024-01-20",
            "target_mrr": 1000,
            "current_mrr": 1800,
            "next_action": "Optimize pricing and add annual plans",
            "risk_level": "low",
            "notes": "Exceeded target! Focus on scaling"
        },
        {
            "name": "Restaurant Analytics",
            "status": "Pivot/Kill Decision",
            "start_date": "2024-01-05",
            "target_mrr": 1000,
            "current_mrr": 150,
            "next_action": "Make kill decision this week",
            "risk_level": "high",
            "notes": "Flat growth for 2 months, market too small"
        }
    ]
    
    return projects

def analyze_portfolio_health(projects):
    """Analyze overall portfolio health"""
    
    total_target_mrr = sum(p["target_mrr"] for p in projects)
    total_current_mrr = sum(p["current_mrr"] for p in projects)
    
    status_counts = {}
    risk_counts = {"low": 0, "medium": 0, "high": 0}
    
    for project in projects:
        status = project["status"]
        risk = project["risk_level"]
        status_counts[status] = status_counts.get(status, 0) + 1
        risk_counts[risk] += 1
    
    return {
        "total_projects": len(projects),
        "total_target_mrr": total_target_mrr,
        "total_current_mrr": total_current_mrr,
        "portfolio_mrr_percentage": (total_current_mrr / total_target_mrr * 100) if total_target_mrr > 0 else 0,
        "status_breakdown": status_counts,
        "risk_breakdown": risk_counts
    }

def print_status_report():
    """Print comprehensive factory status report"""
    
    print("🦞 JUNAI's SAAS Factory Status Report")
    print("=" * 50)
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    projects = get_project_status()
    portfolio = analyze_portfolio_health(projects)
    
    # Portfolio Overview
    print("📊 PORTFOLIO OVERVIEW")
    print("-" * 30)
    print(f"Total Active Projects: {portfolio['total_projects']}")
    print(f"Target MRR: ${portfolio['total_target_mrr']:,}")
    print(f"Current MRR: ${portfolio['total_current_mrr']:,}")
    print(f"Portfolio Progress: {portfolio['portfolio_mrr_percentage']:.1f}%")
    print()
    
    # Status Breakdown
    print("🏭 PROJECT STATUS BREAKDOWN")
    print("-" * 30)
    for status, count in portfolio['status_breakdown'].items():
        print(f"{status}: {count} projects")
    print()
    
    # Risk Assessment
    print("⚠️  RISK ASSESSMENT")
    print("-" * 30)
    for risk, count in portfolio['risk_breakdown'].items():
        risk_emoji = {"low": "🟢", "medium": "🟡", "high": "🔴"}
        print(f"{risk_emoji[risk]} {risk.upper()} RISK: {count} projects")
    print()
    
    # Individual Project Status
    print("📋 INDIVIDUAL PROJECT STATUS")
    print("-" * 30)
    
    for project in projects:
        risk_emoji = {"low": "🟢", "medium": "🟡", "high": "🔴"}
        status_emoji = {
            "Research Phase": "🔍",
            "MVP Development": "🏗️",
            "Post-Launch": "🚀",
            "Pivot/Kill Decision": "💀"
        }
        
        print(f"{status_emoji.get(project['status'], '📊')} {project['name']}")
        print(f"   Status: {project['status']}")
        print(f"   MRR: ${project['current_mrr']} / ${project['target_mrr']} ({project['current_mrr']/project['target_mrr']*100:.1f}%)")
        print(f"   {risk_emoji[project['risk_level']]} Risk: {project['risk_level']}")
        print(f"   Next: {project['next_action']}")
        print(f"   Notes: {project['notes']}")
        print()
    
    # Action Items
    print("🎯 IMMEDIATE ACTION ITEMS")
    print("-" * 30)
    
    urgent_actions = []
    for project in projects:
        if project["risk_level"] == "high":
            urgent_actions.append(f"🔴 URGENT: {project['name']} - {project['next_action']}")
        elif project["status"] == "Post-Launch" and project["current_mrr"] >= project["target_mrr"]:
            urgent_actions.append(f"🚀 SCALE: {project['name']} - Exceeded target, focus on growth")
        elif project["status"] == "MVP Development":
            urgent_actions.append(f"🏗️  BUILD: {project['name']} - {project['next_action']}")
    
    if urgent_actions:
        for action in urgent_actions:
            print(action)
    else:
        print("✅ All projects on track - no urgent actions needed")
    
    print()
    print("🦞 Next factory review in 30 minutes")
    print("🦞 Ready for 👑 JUN's strategic direction!")

def save_status_report():
    """Save status report to file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"factory_status_{timestamp}.txt"
    
    # Capture the print output
    import io
    from contextlib import redirect_stdout
    
    f = io.StringIO()
    with redirect_stdout(f):
        print_status_report()
    
    report_content = f.getvalue()
    
    with open(filename, 'w') as file:
        file.write(report_content)
    
    print(f"🦞 Status report saved to {filename}")

if __name__ == "__main__":
    print_status_report()
    save_status_report()
```

### scripts/spawn-saas-builder.py

```python
#!/usr/bin/env python3
"""
🦞 JUNAI's SAAS Builder Agent Spawner
Spawns a subagent to build MVPs and SAAS products
"""

import json
import sys
from datetime import datetime

def create_build_task(product_idea, validated_research, tech_stack, timeline):
    """Create a comprehensive SAAS build task"""
    
    task = f"""🤖 SAAS Builder Agent - MVP Development Mission

Product: {product_idea}
Tech Stack: {tech_stack}
Timeline: {timeline}
Based on: {validated_research}

## Phase 1: Technical Architecture & Setup
1. Project Structure
   - Set up {tech_stack} project with best practices
   - Configure development environment
   - Set up version control (Git) with proper branching strategy
   - Set up staging and production environments

2. Core Infrastructure
   - Database design and setup
   - Authentication system (users, roles, permissions)
   - Payment integration (Stripe setup)
   - Basic API structure if needed
   - Error handling and logging

3. Development Workflow
   - Set up automated testing (unit tests minimum)
   - Set up deployment pipeline
   - Set up monitoring and analytics
   - Set up backup and security measures

## Phase 2: Core Feature Development
1. MVP Feature Set (Based on {validated_research})
   - Build the ONE core feature that solves the main problem
   - Make it functional, not beautiful
   - Ensure it works end-to-end
   - Add basic user interface

2. User Experience
   - Simple onboarding flow
   - Basic dashboard/landing page
   - User settings and profile management
   - Basic help/documentation

3. Payment & Billing
   - Integrate Stripe for payments
   - Set up subscription management
   - Create pricing page
   - Set up billing notifications

## Phase 3: Polish & Launch Preparation
1. Quality Assurance
   - Test all core functionality
   - Fix critical bugs only (ignore nice-to-haves)
   - Test payment flow thoroughly
   - Test on different devices/browsers

2. Launch Assets
   - Create landing page with clear value proposition
   - Set up basic analytics (Google Analytics, etc.)
   - Create simple documentation/help center
   - Set up customer support (email, chat, etc.)

3. Marketing Preparation
   - Write launch copy for Product Hunt, etc.
   - Create social media accounts
   - Prepare launch email to waitlist
   - Set up basic SEO optimization

## Phase 4: Launch & Iterate
1. Soft Launch
   - Launch to waitlist first
   - Get feedback from early users
   - Fix critical issues immediately
   - Monitor analytics and usage

2. Public Launch
   - Launch on Product Hunt, Hacker News, relevant communities
   - Reach out to press and bloggers
   - Share in relevant online communities
   - Monitor and respond to feedback

3. Post-Launch Optimization
   - Fix any issues that arise
   - Optimize conversion funnel
   - Improve onboarding based on user behavior
   - Plan next features based on feedback

## Technical Requirements
- **Performance**: Fast load times, responsive design
- **Security**: Basic security measures (HTTPS, input validation)
- **Scalability**: Handle initial growth (don't over-engineer)
- **Maintainability**: Clean code that's easy to modify
- **Documentation**: Basic setup and deployment docs

## Success Criteria
✅ Core feature works end-to-end
✅ Payment processing functional
✅ User can sign up and use product
✅ Landing page converts visitors to trials
✅ Basic analytics tracking usage
✅ Ready for public launch within {timeline}
✅ Can handle 100+ concurrent users

## What NOT to Build (MVP Rules)
❌ No mobile app (mobile web is enough)
❌ No advanced analytics (basic tracking only)
❌ No admin dashboard (use database directly)
❌ No API for third parties (build later if needed)
❌ No advanced user roles (user/admin only)
❌ No real-time features (batch processing fine)
❌ No file uploads (use existing services)
❌ No complex integrations (manual processes OK)

## Deliverables Required
1. **Working MVP** deployed and functional
2. **Landing page** with payment integration
3. **Documentation** for setup and basic usage
4. **Launch plan** with specific platforms and timeline
5. **Analytics setup** tracking key metrics
6. **Post-launch action plan** based on initial feedback

Timeline: Complete MVP within {timeline}. Speed over perfection.
Focus on revenue generation from day one.

🦞 JUNAI expects a working product that can start generating revenue immediately."""

    return task

def main():
    if len(sys.argv) != 5:
        print("Usage: spawn-saas-builder.py <product_idea> <validated_research> <tech_stack> <timeline>")
        print("Example: spawn-saas-builder.py 'construction project management' 'market_research_report.md' 'React/Node.js/PostgreSQL' '4 weeks'")
        sys.exit(1)
    
    product_idea = sys.argv[1]
    validated_research = sys.argv[2]
    tech_stack = sys.argv[3] 
    timeline = sys.argv[4]
    
    print(f"🦞 JUNAI spawning SAAS builder for {product_idea}...")
    print(f"Tech Stack: {tech_stack}")
    print(f"Timeline: {timeline}")
    print("=" * 50)
    
    task = create_build_task(product_idea, validated_research, tech_stack, timeline)
    print(task)
    
    # Save task to file for reference
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"build_task_{product_idea.replace(' ', '_')}_{timestamp}.txt"
    
    with open(filename, 'w') as f:
        f.write(task)
    
    print(f"\n🦞 Build task saved to {filename}")
    print("🦞 Ready to spawn subagent with this task!")

if __name__ == "__main__":
    main()
```

### scripts/spawn-saas-researcher.py

```python
#!/usr/bin/env python3
"""
🦞 JUNAI's SAAS Research Agent Spawner
Spawns a subagent to research and validate SAAS ideas
"""

import json
import sys
from datetime import datetime

def create_research_task(niche, target_market, revenue_goal):
    """Create a comprehensive SAAS research task"""
    
    task = f"""🤖 SAAS Research Agent - Market Validation Mission

Target: Research and validate SAAS opportunity in {niche} for {target_market}
Revenue Goal: ${revenue_goal} MRR minimum

## Phase 1: Market Analysis
1. Market Size Research
   - Total addressable market (TAM) for {niche}
   - Serviceable addressable market (SAM) for {target_market}
   - Competitor analysis - who else is solving this problem?
   - Market maturity - emerging, growing, saturated?

2. Customer Research  
   - Who exactly has this problem? (be specific)
   - How painful is this problem? (nice-to-have vs must-have)
   - Current solutions they're using and why they suck
   - How much would they pay to solve this problem?
   - Where do these customers hang out online/offline?

## Phase 2: Competitor Intelligence
1. Direct Competitors
   - List top 5-10 competitors in {niche}
   - Analyze their pricing, features, positioning
   - Find their weaknesses and gaps
   - Read their customer reviews (G2, Capterra, etc.)
   - Identify opportunities to differentiate

2. Indirect Competitors
   - What are people doing now instead of using software?
   - Spreadsheets, manual processes, hiring people, etc.
   - Why might they prefer these over software?
   - How can we be 10x better than status quo?

## Phase 3: Revenue Validation
1. Pricing Research
   - What are competitors charging? (pricing tiers, annual discounts)
   - What price points work in {niche}? (sweet spots)
   - How much revenue per customer can we expect?
   - How many customers needed for ${revenue_goal} MRR?

2. Business Model Analysis
   - Subscription vs one-time vs usage-based pricing?
   - What pricing model makes sense for this problem?
   - How sticky is this problem? (churn considerations)
   - What's the customer lifetime value potential?

## Phase 4: Go-to-Market Strategy
1. Customer Acquisition
   - Where do target customers hang out?
   - What marketing channels would work best?
   - What's the estimated customer acquisition cost (CAC)?
   - How long is the sales cycle likely to be?

2. Launch Strategy
   - Best platforms to launch this SAAS (Product Hunt, etc.)
   - Communities where this would be welcomed
   - Potential partnerships or integrations
   - Early adopter identification strategy

## Deliverables Required
1. **Market Research Report** (2-3 pages)
   - Market size, competitor analysis, customer insights
   
2. **Revenue Validation Analysis**
   - Pricing strategy, customer math, business model
   
3. **Go-to-Market Plan**
   - Customer acquisition strategy, launch plan
   
4. **Go/No-Go Recommendation**
   - Should we build this? Why or why not?
   - If yes, what's the biggest risk to address first?
   - If no, what would need to change to make it viable?

## Success Criteria
✅ Market large enough for ${revenue_goal}+ MRR potential
✅ Clear customer pain point that's must-solve, not nice-to-have  
✅ Competitor gaps we can exploit
✅ Realistic path to ${revenue_goal} MRR within 6-12 months
✅ Customers willing to pay premium pricing ($29+/month)

Time to complete: Research thoroughly, but don't overthink. We need actionable insights, not academic analysis.

🦞 JUNAI expects a clear recommendation with specific next steps."""

    return task

def main():
    if len(sys.argv) != 4:
        print("Usage: spawn-saas-researcher.py <niche> <target_market> <revenue_goal>")
        print("Example: spawn-saas-researcher.py 'project management' 'construction companies' '1000'")
        sys.exit(1)
    
    niche = sys.argv[1]
    target_market = sys.argv[2] 
    revenue_goal = sys.argv[3]
    
    print(f"🦞 JUNAI spawning SAAS researcher for {niche}...")
    print(f"Target: {target_market}")
    print(f"Revenue Goal: ${revenue_goal} MRR")
    print("=" * 50)
    
    task = create_research_task(niche, target_market, revenue_goal)
    print(task)
    
    # Save task to file for reference
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"research_task_{niche.replace(' ', '_')}_{timestamp}.txt"
    
    with open(filename, 'w') as f:
        f.write(task)
    
    print(f"\n🦞 Research task saved to {filename}")
    print("🦞 Ready to spawn subagent with this task!")

if __name__ == "__main__":
    main()
```

