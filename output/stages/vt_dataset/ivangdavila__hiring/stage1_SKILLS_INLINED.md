---
name: Hiring
slug: hiring
description: Hire humans or AI agents for tasks you cannot do yourself, with platform selection, vetting, contracts, and payment management.
---

## Platform Selection

| Task Type | Platform | Why |
|-----------|----------|-----|
| Development, design, writing | Upwork, Freelancer.com | Large talent pool, escrow, reviews |
| Quick fixed-price tasks | Fiverr | Predefined deliverables, fast |
| Senior/vetted talent | Toptal | Pre-screened top 3% |
| Physical tasks (US/EU) | TaskRabbit, RentAHuman.ai | Local presence, verification |
| Design contests | 99designs | Multiple concepts, competition |

For API integration details, see `platforms.md`.

## Hiring Checklist

1. **Define scope precisely** — Deliverables, timeline, budget, success criteria
2. **Write compelling job post** — Include context, requirements, what success looks like
3. **Screen candidates** — Portfolio quality, relevant experience, communication, reviews
4. **Verify before hiring** — Test task or paid trial for significant engagements
5. **Negotiate rates** — Know market rates; prefer fixed-price or milestones over hourly
6. **Contract before work** — IP assignment, NDA, payment terms, termination clause
7. **Structured onboarding** — Access credentials, project brief, communication channels
8. **Milestone payments** — Never 100% upfront; tie payments to deliverables
9. **Track and document** — Log hours, deliverables, feedback for future reference

## Red Flags

- Requests full payment upfront
- Portfolio inconsistent with claimed experience
- Vague answers to specific questions
- Sudden unavailability after deposit
- "Senior" applies, different person delivers
- Copied/AI-generated portfolio pieces
- Refuses video call or screen share
- Pushes to move off-platform immediately

## Rate Benchmarks

Check current market rates at `platforms.md`. General guidance:
- Below market = quality or availability issues likely
- 20-30% above market = acceptable for proven performers
- Get 3+ quotes before committing on large projects

## Contracts

For contract templates and payment structures, see `contracts.md`.

## Legal Essentials

Before engaging contractors, review `legal.md` for:
- Worker classification (IC vs employee)
- Required tax documents (W-9/W-8BEN)
- IP assignment language
- Jurisdiction-specific requirements

## Physical Tasks

For dispatching humans for real-world tasks (pickups, inspections, deliveries), see `physical.md`.

## Hiring AI Agents

For delegating to other AI agents with model routing and cost control, see `agents.md`.

## Contractor Management

**Track per contractor:**
- Skills, rates, timezone, languages
- Past projects and performance
- Availability windows
- Communication preferences
- Reliability score (1-5)

**After each engagement:**
- Document what worked/didn't
- Update reliability score
- Note for future matching ("great for React, slow on mobile")

## [Additional Markdown]

### agents.md

# Hiring AI Agents

When your AI agent hires other AI agents for specialized subtasks.

## When to Hire Agents vs Humans

| Task Type | Hire Agent | Hire Human |
|-----------|------------|------------|
| Data extraction at scale | ✅ | |
| Code generation | ✅ | Review |
| Image generation | ✅ | Direction |
| Physical presence required | | ✅ |
| Legal/regulated tasks | | ✅ |
| Judgment under uncertainty | Triage | ✅ Final |

## Model Tier Routing

Route subtasks to cheapest capable model:

| Task | Model Tier | Examples |
|------|------------|----------|
| Extraction, formatting | Haiku/GPT-4o-mini | Parse JSON, extract fields |
| Synthesis, analysis | Sonnet/GPT-4o | Summarize, compare, draft |
| Judgment, complex reasoning | Opus/o1 | Architecture decisions, edge cases |

## Agent Discovery

- **OpenRouter** — Single API, multiple models, automatic routing
- **LangChain Hub** — Pre-built chains and agents
- **Direct APIs** — OpenAI, Anthropic, Google, Mistral
- **Self-hosted** — Ollama, vLLM for privacy-sensitive work

## Integration Pattern

```
1. Define task schema (input/output types)
2. Select agent based on capability + cost
3. Format input to agent's expected schema
4. Execute with timeout and retry logic
5. Validate output against schema
6. Handle errors gracefully (fallback agent, human escalation)
7. Log everything for audit trail
```

## Cost Control

- **Set hard budget limits** per task, per day, per project
- **Alert before hitting limits** — don't just fail silently
- **Track cost per agent** — identify expensive inefficiencies
- **Cache repeated queries** — don't pay twice for same question
- **Batch when possible** — reduce API call overhead

## Quality Verification

- **Schema validation** — Does output match expected structure?
- **Fact-check sampling** — Spot-check claims against sources
- **Consistency checks** — Multiple agents should agree on facts
- **Human spot-checks** — Randomly escalate for QA

## Orchestration Patterns

**Sequential**: Agent A → Agent B → Agent C  
**Parallel**: Agent A, B, C simultaneously → merge results  
**Hierarchical**: Coordinator agent delegates to specialist agents  
**Competitive**: Multiple agents attempt same task, pick best result

## Audit Trail

For every agent interaction, log:
- Timestamp, agent ID, model version
- Input (or hash if sensitive)
- Output (or hash if sensitive)
- Latency, token count, cost
- Success/failure status
- Human reviewer (if applicable)

### contracts.md

# Contract Essentials

## Minimum Contract Elements

Every hiring arrangement needs:

1. **Scope of work** — What exactly will be delivered
2. **Timeline** — Start date, milestones, deadline
3. **Payment terms** — Amount, schedule, method
4. **IP assignment** — All work product transfers to you
5. **Confidentiality** — NDA for sensitive projects
6. **Termination** — How either party can end the arrangement
7. **Revisions** — How many rounds included, cost of extras

## Payment Structures

| Structure | When to Use | Risk Level |
|-----------|-------------|------------|
| **Milestone-based** | Projects > $500, multi-phase work | Low |
| **Hourly + cap** | Uncertain scope, ongoing work | Medium |
| **Fixed price** | Clear scope, trusted contractor | Medium |
| **Retainer** | Ongoing availability needed | Low if trusted |
| **Escrow** | First-time contractors, high value | Lowest |

## IP Assignment Clause (Template)

```
All Work Product created under this Agreement shall be considered 
"work made for hire" and shall be the sole property of [Client]. 
Contractor hereby assigns all rights, title, and interest in any 
Work Product to Client, including all intellectual property rights.
```

## Scope Change Protocol

When scope changes mid-project:
1. Stop work on the change
2. Document the new requirement in writing
3. Get cost/timeline estimate for the change
4. Approve in writing before work continues
5. Update the contract or create an amendment

## Termination Scenarios

**For cause** (contractor fails to deliver):
- Document failures clearly
- Give written warning with cure period (7-14 days)
- If uncured, terminate and pay only for completed work

**For convenience** (you no longer need the work):
- Pay for completed work + reasonable notice period
- Don't damage contractor's reputation unfairly

## International Considerations

- **Currency** — Specify USD/EUR, who absorbs conversion fees
- **Timezone** — Which timezone governs deadlines
- **Jurisdiction** — Which country's laws apply
- **Tax forms** — W-9 (US), W-8BEN (international)

### legal.md

# Legal & Compliance Checklist

## Worker Classification (Critical)

**Misclassifying employees as contractors triggers:**
- Back taxes + penalties
- Back wages and benefits
- Potential lawsuits

**Factors indicating employee (not contractor):**
- You control how/when work is done
- They work exclusively for you
- You provide equipment/workspace
- Ongoing relationship without defined end
- You set their schedule

**Factors indicating contractor:**
- They control methods and schedule
- They work for multiple clients
- They provide own equipment
- Project-based with defined deliverables
- They can profit/loss from the work

**High-risk jurisdictions:**
- California (AB5 — ABC test applies)
- New York, New Jersey, Massachusetts
- EU countries (strong worker protections)

**When in doubt:** Consult employment lawyer before engaging

## Required Documents

### Before Work Begins
| Document | US Domestic | International |
|----------|-------------|---------------|
| Tax form | W-9 | W-8BEN |
| Service agreement | ✅ | ✅ |
| NDA (if needed) | ✅ | ✅ |
| IP assignment | ✅ | ✅ |

### Service Agreement Must Include
- Scope of work (specific deliverables)
- Payment terms (amount, milestones, method)
- Timeline and deadlines
- IP ownership clause
- Confidentiality terms
- Termination conditions
- Governing law and jurisdiction
- Independent contractor acknowledgment

## IP Assignment

**Essential language:**
- "All work product is work-for-hire"
- "Contractor assigns all rights to Client"
- "Contractor waives moral rights" (where applicable)
- Carve-out for pre-existing IP (if any)

**Without proper IP assignment:**
- Contractor may retain copyright
- You may have only a license
- They could resell/reuse the work

## Tax Compliance

### US Domestic Contractors
- Collect W-9 before first payment
- Issue 1099-NEC if payments ≥ $600/year
- File 1099s by January 31

### International Contractors
- Collect W-8BEN before first payment
- Generally no 1099 required
- Be aware of tax treaty implications
- Consider VAT/GST if applicable

## Payment Best Practices

- **Never 100% upfront** — milestone-based or upon delivery
- **Document everything** — invoices, receipts, scope changes
- **Written approval** for scope changes that affect price
- **Dispute process** — specify how conflicts are resolved

## Confidentiality & NDAs

**When to require NDA:**
- Access to proprietary information
- Working on unreleased products
- Access to customer data
- Competitive industry

**NDA should cover:**
- Definition of confidential information
- Permitted uses
- Duration of obligation (typically 2-5 years)
- Exclusions (public info, prior knowledge)
- Return/destruction of materials

## Data & Privacy

- Limit PII shared to minimum necessary
- Include data handling terms in agreement
- GDPR applies if contractor accesses EU resident data
- CCPA applies if handling California resident data

## Record Retention

Keep for at least 7 years:
- Contracts and amendments
- Payment records and invoices
- Tax documents (W-9, W-8BEN, 1099s)
- Correspondence about scope/changes

## When to Escalate to Human Review

- Worker classification is ambiguous
- Contract value exceeds threshold (e.g., $25k+)
- International contractor in unfamiliar jurisdiction
- Dispute arises that platform can't resolve
- Any request for unusual terms

### physical.md

# Physical Task Delegation

When your AI agent hires humans for tasks that require physical presence.

## Common Physical Tasks

| Category | Examples |
|----------|----------|
| **Retrieval** | PO Box mail, package pickup, document collection |
| **Documentation** | Property photos, storefront inspection, inventory audit |
| **Verification** | Product condition check, business existence, address confirm |
| **Delivery** | Document drop-off, notarized papers, physical samples |
| **Attendance** | Event proxy, meetup networking, conference presence |
| **Services** | Notary, witness signature, queue holding |

## Verification Requirements

Always require proof of task completion:

| Proof Type | When to Use |
|------------|-------------|
| **Timestamped photo** | Most tasks — shows what, when |
| **GPS-tagged photo** | Location-critical tasks |
| **Video walkthrough** | Property inspection, complex tasks |
| **Signed receipt** | Deliveries, document handoffs |
| **Live video call** | High-value verification, real-time guidance |

## Platform Integration

**RentAHuman.ai** — Purpose-built for AI agents dispatching humans
- Native API for agents
- Structured task templates
- Built-in verification
- Escrow payment

**TaskRabbit** — Consumer platform, some API access
- Good for home services, errands
- Reviews and vetting
- Limited programmatic control

**Direct contractors** — For recurring needs
- Build a trusted roster
- Lower per-task overhead
- Higher setup investment

## Task Brief Template

```
TASK: [Clear one-line description]
LOCATION: [Full address]
DEADLINE: [Date/time with timezone]
DURATION: [Estimated time needed]

STEPS:
1. [First action]
2. [Second action]
3. [Third action]

PROOF REQUIRED:
- [ ] Photo of [specific thing]
- [ ] GPS verification at location
- [ ] Confirmation message with [detail]

BUDGET: $[amount]
CONTACT: [How to reach you if questions]
```

## Cost Management

- **Set maximum budget** agent can approve without human confirmation
- **Compare platforms** — TaskRabbit vs RentAHuman vs local options
- **Batch nearby tasks** — One trip for multiple errands
- **Tip appropriately** — Good taskers remember good clients

## Safety & Trust

- **Use platforms with insurance** for valuable items
- **Don't share sensitive info** beyond what's needed
- **Start with small tasks** before high-stakes work
- **Check reviews** and completed task history
- **Have backup contacts** for urgent/time-sensitive tasks

## Emergency Response

For urgent physical issues (server room problem, property emergency):
1. Pre-identify trusted local contacts
2. Have a "break glass" budget for emergencies
3. Agent should be authorized to dispatch immediately
4. Require live updates during resolution
5. Document everything for insurance/follow-up

### platforms.md

# Platform Details

## Digital Freelance Platforms

### Upwork
- **Best for:** Development, design, writing, marketing, virtual assistance
- **Integration:** GraphQL API with OAuth2
- **Fees:** 10% client fee + freelancer sliding scale (20%→5%)
- **Payment:** Escrow, hourly tracking with screenshots, milestones
- **Strengths:** Large talent pool, dispute resolution, work history visible
- **Limitations:** Quality varies widely; top talent often busy

**Rate benchmarks (2026):**
| Role | Junior | Mid | Senior |
|------|--------|-----|--------|
| Web Developer | $25-40/hr | $50-80/hr | $100-150/hr |
| Mobile Developer | $30-50/hr | $60-100/hr | $120-180/hr |
| UI/UX Designer | $30-50/hr | $60-90/hr | $100-150/hr |
| Copywriter | $20-35/hr | $40-70/hr | $80-120/hr |

### Freelancer.com
- **Best for:** Broad range of digital work; contests
- **Integration:** REST API — explicitly supports "tasking humans from software"
- **Fees:** 10% or $5 minimum
- **Strengths:** Most API-friendly for programmatic hiring
- **Limitations:** Higher noise ratio than Upwork

### Fiverr
- **Best for:** Quick, defined deliverables (logo, video edit, voiceover)
- **Integration:** None (affiliate API only)
- **Model:** Fixed-price "gigs" with tiers
- **Strengths:** Fast turnaround, predictable pricing
- **Limitations:** Limited customization; quality varies

### Toptal
- **Best for:** Senior developers, designers, finance experts
- **Integration:** None — human-mediated matching
- **Fees:** Premium (expect $100-200/hr+)
- **Process:** 48hr matching by Toptal team
- **Strengths:** Pre-vetted top 3%, dedicated account manager
- **Limitations:** Expensive; minimum engagement often required

## Physical Task Platforms

### TaskRabbit
- **Best for:** Assembly, mounting, moving, handyman, cleaning
- **Coverage:** 50 US states, 8 countries
- **Integration:** Partner API (B2B, requires business relationship)
- **Rates:** $30-80/hr depending on task and market
- **Strengths:** Background-checked Taskers, in-app booking

### RentAHuman.ai
- **Best for:** AI agent → human delegation for physical tasks
- **Integration:** MCP + REST API (agent-native)
- **Payment:** Stablecoins (instant, cross-border)
- **Tasks:** Verification, pickup, attendance, documentation
- **Rates:** $50-175/hr depending on skill
- **Status:** New platform (Feb 2026), rapidly growing

### Other Physical Task Platforms
- **Thumbtack:** Home services, no public API
- **Handy:** Cleaning and handyman, no API (Zapier only)
- **Care.com:** Childcare, eldercare, pet care

## Design Platforms

### 99designs
- **Best for:** Logo, branding, web design via contests
- **Model:** Multiple designers compete; pay winner only
- **Pricing:** $299-$1,299+ depending on package
- **No API:** Fully human-interactive

### Design Pickle / Penji
- **Model:** Subscription unlimited design
- **Best for:** Ongoing design needs (social media, marketing)
- **No API:** Dashboard-based requests

## Content Platforms

### Scripted
- **Best for:** Blog posts, articles, product descriptions
- **Model:** AI + human hybrid content
- **Pool:** 80,000+ writers
- **Integration:** HubSpot, WordPress — no hiring API

## Agent-to-Agent (Emerging)

### AutoGPT Platform
- **What:** Marketplace for pre-built AI agent templates
- **Use:** Deploy specialized agents for subtasks

### Fetch.ai
- **What:** Blockchain-based agent-to-agent transactions
- **Use:** Economic agents, DeFi, trading coordination
- **Requires:** AEA framework, crypto/blockchain knowledge


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "hiring",
  "displayName": "Hiring",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770933800548,
    "commit": "https://github.com/openclaw/skills/commit/3a8ea75428b6b5a466668628952a4e4db8ee9575"
  },
  "history": []
}
```

