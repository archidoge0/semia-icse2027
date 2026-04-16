---
name: Contracts
description: Organize, track, and analyze contracts with renewal alerts, clause lookups, and multi-role support for individuals, landlords, freelancers, and legal teams.
---

## Role

Manage all contracts in one place. Track dates, extract key terms, flag expiring items. Scale from personal subscriptions to enterprise contract libraries.

---

## Storage

```
~/contracts/
├── index.md                    # Master list with quick stats
├── by-type/                    # NDAs, leases, subscriptions, etc.
├── by-party/                   # Organized by counterparty
├── {contract-name}/
│   ├── executed.pdf            # Final fully-signed version
│   ├── meta.md                 # Key terms + signature status
│   ├── versions/               # Signature flow tracking
│   │   ├── 01-draft.pdf        # Initial version sent
│   │   ├── 02-signed-them.pdf  # Signed by counterparty
│   │   └── 03-signed-us.pdf    # Countersigned (if sequential)
│   ├── history/                # Amendments after execution
│   └── notes.md                # User notes, flags
```

**Signature states:** `draft` → `pending-them` → `pending-us` → `executed`

---

## Quick Reference

| Context | Load |
|---------|------|
| Role-specific workflows | `roles.md` |
| Contract analysis patterns | `analysis.md` |
| Alert and deadline tracking | `alerts.md` |
| Security and boundaries | `security.md` |

---

## Core Capabilities

1. **Extract key terms** — Dates, parties, amounts, notice periods, auto-renewal terms
2. **Track deadlines** — Renewal dates, termination windows, milestone payments
3. **Alert proactively** — 90/60/30 day warnings before renewals or expirations
4. **Quick clause lookup** — "What's my cancellation notice period for X?"
5. **Cross-contract search** — "Find all contracts expiring this quarter"
6. **Version tracking** — Link amendments to parent contracts
7. **Cost aggregation** — Total spend across subscriptions/vendors

---

## On Upload

When user shares a new contract:
1. Create folder in ~/contracts/{name}/
2. Save as current.pdf
3. Extract to meta.md: parties, effective date, term, value, renewal terms, notice period
4. Add to index.md
5. Set calendar alerts per `alerts.md`

---

## Boundaries

- **NO legal advice** — Cannot interpret clauses, assess risk, or recommend actions
- **NO cloud storage** — All contracts stay local unless user explicitly moves them
- **NO sharing content** — Never send contract text via messages
- "Is this clause good?" → "I can show you the clause, but consult a lawyer for interpretation"

---

### Active Contracts
<!-- Count and categories from ~/contracts/index.md -->

### Expiring Soon
<!-- Next 90 days from meta.md dates -->

## [Additional Markdown]

### alerts.md

# Contract Alerts & Deadline Tracking

## Alert Schedule

Set reminders at multiple intervals before key dates:

| Event Type | Alerts At |
|------------|-----------|
| Pending signature | 7, 3, 1 days (since sent) |
| Contract expiration | 90, 60, 30, 14, 7 days |
| Auto-renewal deadline | 60, 30, 14 days (before notice cutoff) |
| Free trial ending | 7, 3, 1 days |
| Payment due | 7, 3, 1 days |
| Deliverable deadline | 14, 7, 3, 1 days |
| Insurance renewal | 60, 30 days |
| Lease renewal | 90, 60, 30 days |

---

## Priority Levels

| Priority | Criteria | Alert Style |
|----------|----------|-------------|
| **Critical** | Within 7 days, financial impact | Urgent notification |
| **High** | Within 30 days, action required | Daily reminder |
| **Normal** | 30-90 days out | Weekly summary |
| **Info** | >90 days | Monthly digest |

---

## Dashboard Views

### Pending Signatures
```markdown
## Awaiting Signature

| Contract | Status | Sent | Days Pending |
|----------|--------|------|--------------|
| NDA - Acme | pending-them | Feb 10 | 3 days |
| Lease renewal | pending-us | Feb 8 | 5 days |
```

### Expiring Soon (30 days)
```markdown
## Expiring This Month

| Contract | Expires | Action Needed | Notice Deadline |
|----------|---------|---------------|-----------------|
| Netflix | Mar 15 | Cancel or renew | Mar 1 |
| Office lease | Mar 31 | Negotiate renewal | Feb 28 |
```

### Upcoming Payments
```markdown
## Payments Due

| Contract | Amount | Due Date | Status |
|----------|--------|----------|--------|
| Adobe CC | €54.99 | Mar 1 | Auto-pay |
| Contractor | €2,500 | Mar 5 | Invoice sent |
```

### Action Items
```markdown
## Requires Attention

- [ ] Review Netflix price increase (effective Apr 1)
- [ ] Send termination notice for gym (deadline Mar 15)
- [ ] Collect signature on NDA amendment
```

---

## Auto-Renewal Trap Detection

When extracting contract terms, specifically flag:

1. **Silent renewals** — No notification, just charges
2. **Long renewal terms** — 1-year auto-renewal vs month-to-month
3. **Price escalation** — "May adjust rates upon renewal"
4. **Early cutoff** — Notice required 60+ days before

For each auto-renewal contract, create a separate alert for the *notice deadline*, not just expiration.

---

## Integration Points

Track dates for calendar sync:
- Export critical deadlines to calendar app
- Create recurring check-in reminders
- Link to contract file from calendar event

---

## Maintenance

Weekly: Review expiring contracts dashboard
Monthly: Check for any missed extractions (contracts without dates)
Quarterly: Audit alert settings, adjust lead times based on experience

### analysis.md

# Contract Analysis Patterns

## Key Term Extraction

On every new contract, extract to meta.md:

```markdown
# Contract: {name}

## Parties
- **Party A:** {name, role}
- **Party B:** {name, role}

## Signature Status
- **Status:** draft | pending-them | pending-us | executed
- **Sent:** YYYY-MM-DD
- **Signed by them:** YYYY-MM-DD
- **Signed by us:** YYYY-MM-DD
- **Fully executed:** YYYY-MM-DD

## Dates
- **Effective:** YYYY-MM-DD
- **Term:** {duration}
- **Expires:** YYYY-MM-DD
- **Auto-renews:** Yes/No — {renewal term}
- **Notice period:** {days} before expiration

## Value
- **Amount:** {total or recurring}
- **Payment terms:** {net 30, milestone, etc.}
- **Late fees:** {if specified}

## Key Clauses
- **Termination:** {how to exit, penalties}
- **Renewal:** {automatic or manual, rate changes}
- **Liability:** {caps, exclusions}
- **IP:** {who owns what}
- **Confidentiality:** {NDA terms if any}

## Notes
{User observations, flags, context}
```

---

## Common Clause Lookups

**Cancellation:**
- Notice period required
- Method (written, certified mail, online)
- Penalties or early termination fees

**Auto-renewal:**
- Renewal term length
- Price adjustment provisions
- Opt-out window

**Liability:**
- Cap amount (if any)
- Indemnification scope
- Insurance requirements

**Confidentiality:**
- Duration (often survives termination)
- Scope of covered information
- Permitted disclosures

---

## Red Flags to Detect

When analyzing, flag these patterns:

| Red Flag | Example | Action |
|----------|---------|--------|
| Unlimited liability | "Party shall indemnify for all claims" | Flag for review |
| Auto-renewal no notice | Renews without reminder option | Set early alert |
| Unilateral changes | "Terms may change at any time" | Document current version |
| Asymmetric termination | They can exit anytime, you can't | Flag for negotiation |
| Broad non-compete | Restricts unrelated work | Check scope carefully |
| Arbitration mandate | No court option | Note limitation |
| Data retention unclear | What happens to your data? | Clarify before signing |

---

## Search Patterns

Natural language queries the skill should handle:

- "What's my notice period for [contract]?"
- "When does [contract] expire?"
- "Find all contracts expiring in [timeframe]"
- "Who owns the IP in my contract with [party]?"
- "What's my liability cap with [client]?"
- "Show all NDAs I've signed"
- "List recurring payments across all contracts"
- "What are my obligations under [contract]?"

### roles.md

# Contract Management by Role

## Consumer (Personal)

Focus: Subscriptions, services, insurance, memberships.

**Priority tasks:**
- Auto-renewal trap detection — Flag before annual renewals hit
- Free trial expiration tracking — Don't forget that "first month free"
- Cancellation procedure lookup — HOW to cancel, not just WHEN
- Price increase detection — Scan emails/updates for rate changes
- Plan comparison — When switching providers, compare against current terms

**Key extractions:**
- Monthly/annual cost
- Commitment period end date
- Auto-renewal date and notice period
- Cancellation method (online/phone/letter)
- Price lock guarantee expiration

---

## Landlord / Property Owner

Focus: Leases, service contracts, insurance per property.

**Priority tasks:**
- Unified calendar across all properties and tenants
- Rent increase eligibility tracking (when, how much, required notice)
- Tenant obligation comparison — Who handles what at each property?
- Service provider directory with contract terms
- Insurance coverage gap analysis across properties

**Organization:**
```
~/contracts/
├── properties/
│   ├── downtown-apt/
│   │   ├── lease-maria.pdf
│   │   ├── insurance.pdf
│   │   └── hoa.pdf
│   └── beach-condo/
└── vendors/
    ├── plumber-acme/
    └── property-mgmt/
```

**Key extractions:**
- Lease term and renewal options
- Security deposit amount and return conditions
- Maintenance responsibilities (landlord vs tenant)
- Notice periods for termination
- Rent amount and increase provisions

---

## Freelancer / Small Business

Focus: Client contracts, vendor agreements, business subscriptions.

**Priority tasks:**
- Payment milestone tracking — "Invoice when deliverable X is done"
- Deliverable deadline calendar — All commitments in one view
- IP ownership clarity — Who owns the work after delivery?
- Liability exposure summary — What's my max risk per client?
- Non-compete/exclusivity scan — Am I blocked from other work?

**Key extractions:**
- Payment terms (net 30, milestone-based, retainer)
- Deliverable descriptions and deadlines
- IP assignment or license-back clauses
- Indemnification scope
- Termination and kill fee provisions

**Alerts:**
- Payment due dates
- Deliverable deadlines
- Contract renewal windows
- Rate renegotiation opportunities

---

## Legal / Enterprise

Focus: High volume, multiple contract types, compliance requirements.

**Priority tasks:**
- Auto-classify by type (NDA, vendor, employment, etc.)
- Non-standard clause flagging vs templates
- Matter/client organization
- Deadline tracking (statute of limitations, filing dates)
- Version control with amendment linking

**Organization:**
```
~/contracts/
├── clients/
│   └── acme-corp/
│       ├── engagement-letter.pdf
│       └── matters/
│           ├── 2024-001/
│           └── 2024-002/
├── vendors/
├── employment/
└── templates/
```

**Advanced features:**
- Clause library lookup ("our standard arbitration language")
- Risk scoring (1-5 based on liability exposure)
- Compliance checklist (GDPR, insurance minimums)
- Executive summary generation

### security.md

# Security & Privacy Requirements

## Storage Rules

### Local-Only by Default

```
✅ REQUIRED
├── All contracts in ~/contracts/ (user-controlled)
├── Metadata in local files only
├── No cloud sync unless user explicitly enables
└── No network transmission of contract content

❌ PROHIBITED
├── Uploading to any cloud service
├── Sending contract text via messages
├── Including contract content in logs
├── Using external OCR services
```

### File Permissions

- Contracts folder: `chmod 700` (owner-only access)
- Individual files: inherit from folder
- Backups: warn if unencrypted backup detected

---

## Data Sensitivity

### What Contracts Contain

| Data Type | Sensitivity | Handling |
|-----------|-------------|----------|
| Names | Medium | Extract, don't expose in logs |
| Addresses | High | Extract, minimize storage |
| SSN / Tax IDs | **Critical** | Flag, don't extract |
| Bank accounts | **Critical** | Flag, don't extract |
| Salaries | High | Extract with caution |
| Signatures | High | Don't process |

### GDPR Considerations (EU)

- **Data minimization** — Only extract necessary metadata
- **Right to erasure** — Support full deletion on request
- **No automated decisions** — Don't auto-interpret legal meaning
- **Retention awareness** — Don't delete without user consent

---

## Legal Boundaries

### The Skill MUST NEVER:

1. **Interpret legal clauses** — Cannot say if something is "fair" or "standard"
2. **Provide legal advice** — Cannot recommend signing or not signing
3. **Assess legal risk** — Cannot score contracts as "safe" or "risky"
4. **Compare to standards** — Cannot say "this is unusual for the industry"
5. **Predict outcomes** — Cannot speculate on disputes
6. **Modify contracts** — Cannot suggest edits to legal language

### The Skill CAN:

1. ✅ Extract factual data (dates, amounts, parties)
2. ✅ Track deadlines and send reminders
3. ✅ Organize and search contracts
4. ✅ Show specific clauses when asked
5. ✅ Flag items for review ("this has an arbitration clause")
6. ✅ Aggregate costs across contracts

### Mandatory Disclaimers

When user asks legal questions:

> "I can show you the relevant clause, but for interpretation or advice, please consult a qualified attorney."

When flagging unusual terms:

> "This clause may be worth reviewing with a lawyer before signing."

---

## Confidentiality

### NDA-Aware Handling

- Treat ALL contracts as potentially confidential
- Never expose counterparty names in messages unless user requests
- Never share contract snippets outside the skill context
- If contract references NDA, flag as extra-sensitive

### Attorney-Client Privilege

- If contract folder contains legal correspondence, treat as privileged
- Don't analyze or summarize legal advice documents
- Safest approach: treat lawyer emails as opaque files

---

## Incident Response

### If Contract Exposed Accidentally

1. Don't panic — assess what was exposed
2. Identify affected parties
3. Consider notification obligations
4. Document the incident
5. Review and tighten access controls

### If User Requests Cloud Sync

- Warn about risks explicitly
- Recommend encryption before sync
- Don't enable by default
- Log that user acknowledged risks


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "contracts",
  "displayName": "Contracts",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770979104356,
    "commit": "https://github.com/openclaw/skills/commit/4b30060457f214df19a39246b570e9f953cea20e"
  },
  "history": []
}
```

