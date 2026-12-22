# Business Continuity Planner

Build a complete Business Continuity Plan (BCP) and Disaster Recovery (DR) strategy for any organization.

## What It Does
- Maps critical business functions and their dependencies
- Assigns Recovery Time Objectives (RTO) and Recovery Point Objectives (RPO)
- Creates communication chains and escalation paths
- Generates a full BCP document ready for stakeholder sign-off
- Identifies single points of failure before they break

## How to Use

Tell the agent about your business and it will walk you through building a BCP:

```
"Create a business continuity plan for our 40-person SaaS company"
"We need a disaster recovery plan — our main systems are AWS-hosted"
"Map our critical functions and set RTOs for each"
```

## Process

### 1. Business Impact Analysis
Ask the user about:
- Core revenue-generating functions
- Customer-facing systems
- Internal operations (payroll, comms, data)
- Key vendors and third-party dependencies

For each function, determine:
- **Impact of downtime** (revenue loss per hour, contractual penalties, reputation damage)
- **RTO** — how fast must it recover? (minutes, hours, days)
- **RPO** — how much data loss is acceptable?

### 2. Risk Assessment
Identify threats across categories:
- **Technology**: server failure, cyberattack, data corruption, cloud outage
- **People**: key person risk, mass absence, skills gap
- **Facilities**: office access, power, connectivity
- **Supply chain**: vendor failure, payment disruption
- **External**: regulatory change, natural disaster, pandemic

Rate each: Likelihood (1-5) × Impact (1-5) = Risk Score

### 3. Recovery Strategies
For each critical function, define:
- Primary recovery method
- Backup/alternative approach
- Manual workaround (if systems are down)
- Responsible person + backup person
- Dependencies that must recover first

### 4. Communication Plan
Build a contact tree:
- Crisis management team (names, roles, phone numbers)
- Escalation triggers (what constitutes a crisis?)
- Internal notification sequence
- External stakeholder communication (clients, vendors, regulators)
- Media/PR response template

### 5. BCP Document Output

Generate a structured document with:

```markdown
# Business Continuity Plan — [Company Name]
## Version: 1.0 | Last Updated: [Date] | Next Review: [Date + 6 months]

### 1. Purpose & Scope
### 2. Business Impact Analysis (table)
### 3. Risk Register (table with scores)
### 4. Recovery Strategies (per function)
### 5. Communication Plan & Contact Tree
### 6. IT Disaster Recovery Procedures
### 7. Testing Schedule (tabletop exercises quarterly, full test annually)
### 8. Document Control & Review Cycle
```

### 6. Testing & Maintenance
Recommend:
- **Tabletop exercise** quarterly — walk through a scenario verbally
- **Simulation test** bi-annually — actually invoke recovery procedures
- **Full DR test** annually — failover to backup systems
- **Review trigger**: after any real incident, org change, or new system deployment

## Output Format
Deliver the BCP as a single markdown document the user can save, print, or convert to PDF. Include tables for the Business Impact Analysis and Risk Register.

## Tips
- Start with the functions that make money. Everything else is secondary.
- A plan that exists but hasn't been tested is just a document, not a plan.
- The #1 cause of extended outages isn't technical failure — it's nobody knowing who to call.
- Keep it practical. A 5-page plan people actually read beats a 50-page plan nobody opens.

## [Additional Markdown]

### README.md

# Business Continuity Planner

Build a complete Business Continuity Plan (BCP) for any organization — in minutes instead of weeks.

Your AI agent walks you through Business Impact Analysis, risk scoring, recovery strategies, and communication chains, then outputs a ready-to-sign BCP document.

## Why This Exists

Most companies don't have a business continuity plan until something breaks. The ones that do often have a 50-page document nobody's read since 2019.

This skill generates a practical, testable BCP tailored to your actual operations. Not a template — a real plan built from your specific functions, risks, and team structure.

## What You Get

- **Business Impact Analysis** with RTOs and RPOs for every critical function
- **Risk Register** scored by likelihood × impact
- **Recovery Strategies** per function (primary, backup, manual workaround)
- **Communication Plan** with escalation triggers and contact trees
- **IT Disaster Recovery** procedures
- **Testing Schedule** (tabletop, simulation, full DR)
- One clean markdown document ready for PDF export or stakeholder review

## Quick Start

Install in OpenClaw, then:

```
"Create a business continuity plan for our company"
"We're a 30-person agency running on AWS and Google Workspace"
"Map our critical functions and identify single points of failure"
```

## Who It's For

- Operations leads building their first BCP
- CTOs who need DR documentation for compliance (SOC 2, ISO 27001)
- Founders who know they should have a plan but haven't made one
- Anyone preparing for client audits that ask "what's your BCP?"

## Want More?

This is one skill from the [AfrexAI Context Pack collection](https://afrexai-cto.github.io/context-packs/) — pre-built AI agent configurations for specific business functions.

- 🧮 [AI Revenue Leak Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) — find where your business is bleeding money
- 🚀 [Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/) — get your AI agent configured in 5 minutes
- 📦 [Full Context Pack Store](https://afrexai-cto.github.io/context-packs/) — $47/pack or bundle deals starting at $97

Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) — turning operational knowledge into AI agent context.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-business-continuity",
  "displayName": "Business Continuity Planner",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770975825643,
    "commit": "https://github.com/openclaw/skills/commit/53be1b3540d88d417fbe0506f0ede691fa415710"
  },
  "history": []
}
```

