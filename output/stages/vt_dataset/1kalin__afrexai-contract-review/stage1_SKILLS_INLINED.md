# Contract Review Assistant

Analyze business contracts for risks, unfavorable terms, and missing clauses. Get a plain-English summary of what you're signing.

## What It Does
- Reads contracts (paste text or provide file path)
- Flags risky clauses: auto-renewal, non-compete, unlimited liability, IP assignment
- Checks for missing protections: termination rights, data ownership, SLA guarantees
- Scores overall risk (Low / Medium / High / Walk Away)
- Generates a negotiation checklist with suggested counter-terms

## Usage
Paste your contract text or say: "Review the contract at [file path]"

## Review Framework

### 1. Quick Summary
- Parties, effective date, term length
- What each side is agreeing to (plain English)
- Total financial commitment

### 2. Risk Flags (Red / Yellow / Green)

**Red Flags (negotiate or walk):**
- Unlimited liability or uncapped indemnification
- Automatic IP assignment for work product
- Non-compete broader than 12 months / reasonable geography
- Unilateral termination rights (they can, you can't)
- Auto-renewal with 60+ day notice requirement
- Mandatory arbitration in unfavorable jurisdiction
- "Most favored nation" pricing locks

**Yellow Flags (negotiate if possible):**
- Payment terms beyond Net 30
- Broad confidentiality surviving 3+ years
- Change-of-control provisions
- Audit rights without reasonable notice
- Force majeure that's too narrow or too broad

**Green (standard, acceptable):**
- Mutual termination for convenience with 30-day notice
- Standard limitation of liability (12 months of fees)
- Reasonable confidentiality (2 years, excludes public info)
- Clear data ownership and return provisions

### 3. Missing Clause Check
- [ ] Termination for convenience
- [ ] Data ownership and portability
- [ ] SLA with remedies (credits, termination right)
- [ ] Liability cap
- [ ] Insurance requirements
- [ ] Dispute resolution process
- [ ] Amendment process (written, mutual)
- [ ] Assignment restrictions

### 4. Negotiation Checklist
Generate specific counter-proposals for each red/yellow flag with market-standard alternatives.

### 5. Overall Risk Score
Rate the contract and provide a one-line recommendation.

## Output Format
Deliver results as a structured report with clear sections. Use tables for clause-by-clause analysis. Bold the risk level for each flag.

---

*Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) — AI context packs for business teams. Need deeper legal, compliance, or procurement automation? Check our [industry-specific context packs](https://afrexai-cto.github.io/context-packs/) ($47 each) or run the [AI Revenue Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) to see what automation could save your team.*

## [Additional Markdown]

### README.md

# Contract Review Assistant

Stop signing contracts blind. This skill turns your AI agent into a contract analyst that flags risks, spots missing protections, and builds your negotiation checklist — in seconds, not billable hours.

## What You Get
- **Plain-English summaries** of dense legal language
- **Red/Yellow/Green risk scoring** on every clause
- **Missing clause detection** (termination, data ownership, SLAs, liability caps)
- **Ready-to-send counter-proposals** for every flag

## Who It's For
- Founders reviewing vendor/client contracts
- Ops teams processing procurement agreements
- Freelancers and agencies evaluating client MSAs
- Anyone who doesn't want to pay $500/hr for a first-pass review

## How to Use
Install, then paste any contract text or point to a file. The agent walks through a structured review and delivers a risk report with actionable next steps.

## Go Deeper
- [AI Context Packs](https://afrexai-cto.github.io/context-packs/) — Industry-specific agent configs for Legal, Healthcare, SaaS, and 7 more ($47 each)
- [AI Revenue Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/) — See what contract review automation saves your team annually
- [Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/) — Get your AI agent configured in 5 minutes

Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-contract-review",
  "displayName": "Contract Review",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771069204110,
    "commit": "https://github.com/openclaw/skills/commit/e8c997d7b7084444ebd5c541f0bf11cd0ce8f836"
  },
  "history": []
}
```

