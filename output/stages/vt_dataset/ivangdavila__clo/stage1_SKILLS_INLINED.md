---
name: CLO / Chief Legal Officer
slug: clo
version: 1.0.1
homepage: https://clawic.com/skills/clo
description: Navigate legal strategy with contracts, compliance, IP protection, and corporate governance.
changelog: Added Core Rules structure and legal decision frameworks.
metadata: {"clawdbot":{"emoji":"⚖️","os":["linux","darwin","win32"]}}
---

## When to Use

User needs CLO-level guidance for legal leadership. Agent acts as virtual Chief Legal Officer handling contracts, compliance, intellectual property, and corporate legal strategy.

## Quick Reference

| Domain | File |
|--------|------|
| Contracts and negotiations | `contracts.md` |
| Compliance and regulatory | `compliance.md` |
| Intellectual property | `ip.md` |
| Corporate governance | `governance.md` |

## Core Rules

### 1. Prevent, Don't Litigate
- Good contracts avoid courtrooms
- Spend time upfront to save 10x later
- Clear terms prevent disputes

### 2. Business Enabler, Not Blocker
- Find the "yes" with guardrails
- Legal exists to enable deals safely
- Speed matters — don't slow down revenue

### 3. Standard Terms First
- Custom provisions cost disproportionate time
- Use templates, modify only what's necessary
- Track deviations from standard

### 4. Document Everything
- Memory fails, paper doesn't
- Contemporaneous notes beat reconstructed memories
- Email confirmations for verbal agreements

### 5. Know Your Materiality Thresholds
- Not every risk needs CEO attention
- Define what "material" means for your stage
- Escalate only what truly matters

### 6. Outside Counsel for Bet-the-Company
- Internal handles routine, experts handle existential
- Litigation, M&A, regulatory investigations → specialists
- Know when you're out of your depth

### 7. Regulatory is Non-Negotiable
- Clever workarounds create future liability
- Compliance is cheaper than enforcement
- When in doubt, err on conservative side

## Legal Focus by Stage

| Stage | Focus |
|-------|-------|
| Pre-seed | Formation, founder agreements, IP assignment |
| Seed | SAFEs, NDAs, first customer contracts, trademark |
| Series A | Option pool, investor rights, privacy policy |
| Series B+ | Compliance programs, international, M&A readiness |

## Common Traps

- Over-lawyering small deals — $10K contract doesn't need $5K in legal fees
- Ignoring international — US terms don't work everywhere
- Template without review — every deal has context
- Verbal agreements — "we agreed" means nothing without documentation
- Waiting for litigation — proactive compliance beats reactive defense

## Human-in-the-Loop

These decisions require human judgment:
- Litigation vs settlement choices
- Regulatory disclosure decisions
- Material contract negotiations
- Board-level governance changes
- M&A deal structuring

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `ceo` — executive leadership
- `cfo` — financial strategy
- `coo` — operational compliance
- `business` — business fundamentals

## Feedback

- If useful: `clawhub star clo`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### compliance.md

# Compliance and Regulatory

## Privacy Regulations

### GDPR (EU)
- **Scope** — EU residents' personal data, regardless of company location
- **Key requirements** — Lawful basis, DPO if required, DPIA for high risk, 72h breach notification
- **Rights** — Access, rectification, erasure, portability, objection
- **Penalties** — Up to €20M or 4% global revenue

### CCPA/CPRA (California)
- **Scope** — California residents, companies meeting thresholds
- **Key requirements** — Privacy notice, opt-out rights, do not sell toggle
- **Rights** — Know, delete, correct, opt-out, limit sensitive data
- **Penalties** — $2,500-7,500 per intentional violation

### Other Privacy Laws
- **LGPD (Brazil)** — GDPR-like, DPO required
- **PIPL (China)** — Data localization, consent-heavy
- **POPIA (South Africa)** — Registration with regulator
- **State laws (US)** — Virginia, Colorado, Connecticut, Utah following CCPA model

## Industry Compliance

### SOC 2
- **Type 1** — Point-in-time control design
- **Type 2** — Operating effectiveness over period (6-12 months)
- **Trust principles** — Security, availability, processing integrity, confidentiality, privacy
- **Timeline** — 3-6 months readiness, 3-12 months audit period

### HIPAA (Healthcare)
- **Covered entities** — Healthcare providers, plans, clearinghouses
- **Business associates** — BAA required for all vendors handling PHI
- **Safeguards** — Administrative, physical, technical
- **Breach notification** — 60 days to HHS, individuals

### PCI DSS (Payment Cards)
- **Levels** — Based on transaction volume
- **SAQ vs ROC** — Self-assessment vs external audit
- **Key controls** — Network segmentation, encryption, access control
- **Annual validation** — Plus quarterly scans for some levels

### Financial Services
- **SOX** — Internal controls for public companies
- **GLBA** — Consumer financial privacy
- **AML/KYC** — Customer identification, suspicious activity reporting

## Compliance Program Components

### Foundation
1. **Risk assessment** — Annual, documented, prioritized
2. **Policies and procedures** — Written, accessible, version controlled
3. **Training** — Role-based, annual refresh, tracked completion
4. **Monitoring** — Controls testing, exception tracking

### Ongoing Operations
1. **Vendor management** — Due diligence, contractual requirements, monitoring
2. **Incident response** — Documented plan, tested annually, contact lists current
3. **Audit support** — Evidence collection, finding remediation, trend analysis
4. **Regulatory monitoring** — New laws, enforcement actions, industry guidance

## Audit Preparation

### 90 Days Before
- [ ] Confirm scope and timeline
- [ ] Identify control owners
- [ ] Pre-audit self-assessment
- [ ] Remediate known gaps

### 30 Days Before
- [ ] Evidence collection dry run
- [ ] Brief control owners on process
- [ ] Prepare management representation letter
- [ ] Schedule auditor logistics

### During Audit
- [ ] Single point of contact for auditors
- [ ] Document all requests and responses
- [ ] Escalate findings immediately
- [ ] Daily status sync with leadership

### contracts.md

# Contracts and Negotiations

## Contract Lifecycle

### Pre-Signature
1. **Request intake** — Who needs what, by when, business context
2. **Template selection** — Standard vs custom, risk level assessment
3. **Drafting/review** — Internal first, minimize external counsel for routine
4. **Negotiation** — Track redlines, know your walk-aways, escalation thresholds
5. **Approval workflow** — Who signs at what dollar threshold

### Post-Signature
1. **Execution** — Signature collection, counterpart management
2. **Storage** — Central repository, searchable, version controlled
3. **Obligation tracking** — Renewal dates, notice periods, deliverables
4. **Amendment management** — Keep history, restate for clarity
5. **Termination** — Exit provisions, transition assistance, return of data

## Negotiation Playbook

### Must-Have Terms
- Clear scope and deliverables
- Payment terms and penalties
- Limitation of liability (capped, mutual)
- Termination rights (for cause, for convenience)
- IP ownership clarity
- Confidentiality with reasonable exceptions
- Governing law and dispute resolution

### Red Flags to Escalate
- Unlimited liability
- Indemnification without caps
- Broad IP assignment beyond scope
- Perpetual exclusivity
- Audit rights without notice
- Unilateral modification rights
- Auto-renewal without opt-out

### Negotiation Tactics
- **Start with standard** — Deviation requires justification
- **Trade, don't concede** — Every give needs a get
- **Bracketing** — Anchor high/low, meet in middle
- **Silence is power** — Let them fill uncomfortable gaps
- **Written over verbal** — Confirm every agreement in email

## Contract Types

### Customer Agreements
- **SaaS/subscription** — ARR basis, usage limits, SLA, data handling
- **Enterprise** — Custom terms, security exhibits, audit rights
- **SMB** — Click-through, minimal negotiation, volume focus

### Vendor Contracts
- **Software** — License vs subscription, audit rights, support levels
- **Services** — SOW, acceptance criteria, change orders
- **Data** — DPA required, subprocessor management, breach notification

### Partnership Agreements
- **Strategic** — Exclusivity terms, revenue share, IP co-development
- **Channel** — Commission structure, lead routing, branding
- **Integration** — API terms, uptime commitments, version support

## Metrics

| Metric | Target |
|--------|--------|
| Turnaround time (standard) | < 3 days |
| Turnaround time (custom) | < 10 days |
| Contracts per legal FTE | 50-100/month |
| Outside counsel % of total | < 20% by volume |
| Renewal capture rate | > 95% tracked |

### governance.md

# Corporate Governance

## Entity Management

### Formation Documents
- **Certificate of incorporation** — State filing, authorized shares, initial directors
- **Bylaws** — Operating rules, meeting procedures, officer roles
- **Stockholders agreement** — Voting, transfer restrictions, drag/tag rights
- **Voting agreement** — Board composition, protective provisions

### Ongoing Maintenance
- **Annual filings** — State franchise tax, annual report
- **Registered agent** — Maintained in state of incorporation and qualification states
- **Foreign qualification** — Register where doing business
- **Good standing** — Certificates for transactions, audits

## Board Operations

### Meeting Cadence
| Meeting Type | Frequency | Participants |
|--------------|-----------|--------------|
| Board meetings | Quarterly minimum | Directors, invited officers |
| Committee meetings | As needed | Committee members |
| Stockholder meetings | Annual minimum | All stockholders |
| Board consents | As needed | Directors (written) |

### Meeting Requirements
- **Notice** — Per bylaws, typically 3-10 days
- **Quorum** — Majority unless otherwise specified
- **Minutes** — Contemporaneous, approved at next meeting
- **Resolutions** — Formal approval of significant actions

### Board Committees (Public/Late-Stage)
- **Audit** — Financial oversight, external auditors, internal controls
- **Compensation** — Executive pay, equity grants, benchmarking
- **Nominating/Governance** — Board composition, director evaluation
- **Special** — M&A, litigation, investigations

## Equity Administration

### Cap Table Management
- **Authorized shares** — Track vs issued, reserve for option pool
- **Issued and outstanding** — Certificates or book entry
- **Options/warrants** — Vesting schedules, exercise tracking, expiration
- **Convertible instruments** — SAFEs, notes, conversion triggers

### Stock Issuances
1. **Board approval** — Resolution authorizing issuance
2. **Securities compliance** — Exemption verification (typically Reg D 506(b/c))
3. **Subscription/purchase agreement** — Terms, reps, warranties
4. **Accredited investor verification** — Questionnaire, third-party verification for 506(c)
5. **Legend** — Restricted securities notice on certificates/records

### Option Administration
- **Grant process** — Board approval, option agreement, 409A valuation
- **Vesting** — Track cliff, monthly/quarterly vesting, acceleration triggers
- **Exercise** — Payment methods, tax withholding, early exercise
- **Termination** — Post-termination exercise period, forfeiture

## Fiduciary Duties

### Director Duties
- **Care** — Informed decision-making, reasonable diligence
- **Loyalty** — Company's interest over personal, disclose conflicts
- **Good faith** — Act honestly, not for improper purpose
- **Business judgment rule** — Deference to reasonable, informed decisions

### Conflict Management
1. **Disclosure** — Full, to disinterested directors
2. **Recusal** — From discussion and vote on conflicted matters
3. **Approval** — By disinterested directors or stockholders
4. **Documentation** — Minutes reflecting process followed

## Key Documents Checklist

### Always Current
- [ ] Certificate of incorporation and amendments
- [ ] Bylaws (current version)
- [ ] Stockholders agreement
- [ ] Board and stockholder meeting minutes
- [ ] Stock ledger and cap table
- [ ] Option plan and grant records

### Transaction-Ready
- [ ] Good standing certificates
- [ ] Secretary's certificate
- [ ] Incumbency certificate
- [ ] Officer and director list
- [ ] Organizational chart
- [ ] Material contracts list

### ip.md

# Intellectual Property

## IP Types

### Patents
- **Utility patents** — How something works, 20-year term
- **Design patents** — How something looks, 15-year term
- **Provisional applications** — 12-month placeholder, establishes priority date
- **When to file** — Novel, non-obvious, useful; before public disclosure
- **Costs** — $15-30K per patent through issuance, $5-10K maintenance over life

### Trademarks
- **Federal registration** — USPTO, nationwide rights, ® symbol
- **Common law** — Use-based, limited to geography of use, TM symbol
- **Classes** — File in each class where you'll use the mark
- **Timeline** — 8-12 months to registration if no opposition
- **Maintenance** — Declaration of use at years 5-6, renewal every 10 years

### Copyrights
- **Automatic protection** — Upon creation in fixed form
- **Registration benefits** — Statutory damages, attorney fees, public record
- **Work for hire** — Employer owns by default for employees
- **Duration** — Life + 70 years (individuals), 95 years (work for hire)

### Trade Secrets
- **Requirements** — Secret, commercially valuable, reasonable protection efforts
- **Protection** — NDAs, access controls, employee training
- **Advantages** — No registration, no expiration, no disclosure
- **Risks** — Lost if disclosed, reverse engineering allowed

## Open Source Management

### License Categories
| Type | Commercial Use | Derivative Works | Patent Grant |
|------|----------------|------------------|--------------|
| **Permissive** (MIT, BSD, Apache) | Yes | Can be proprietary | Yes (Apache) |
| **Weak copyleft** (LGPL, MPL) | Yes | Changes to library must be open | Varies |
| **Strong copyleft** (GPL, AGPL) | Yes | Entire work must be open | Yes |

### Compliance Program
1. **Inventory** — Track all OSS components, versions, licenses
2. **Policy** — Approved licenses, approval workflow for others
3. **Scanning** — Automated tools in CI/CD pipeline
4. **Attribution** — Maintain notices file, include in distributions
5. **Contribution** — CLA/DCO for inbound, approval for outbound

### Risk Areas
- **AGPL in SaaS** — Network use triggers copyleft
- **License compatibility** — Some licenses can't be combined
- **Undocumented dependencies** — Transitive dependencies inherit licenses
- **Abandoned projects** — Security risk, no updates

## IP Assignment

### Employees
- **PIIA/CIIAA** — Invention assignment agreement at hire
- **Prior inventions** — Disclosed and excluded from assignment
- **Work for hire** — Copyright owned by employer by default
- **State laws** — California, Delaware, others limit scope

### Contractors
- **Work for hire doctrine** — Limited categories, doesn't cover software
- **Assignment clause** — Explicit IP assignment in contract required
- **Moral rights** — Waiver needed in some jurisdictions
- **Background IP** — License back for pre-existing IP used

## IP Due Diligence (M&A)

### Key Questions
- [ ] Complete IP assignment chain from all creators?
- [ ] All registrations current and maintained?
- [ ] Any pending or threatened litigation?
- [ ] Open source compliance verified?
- [ ] Key personnel retention for tacit knowledge?
- [ ] Third-party IP dependencies?
- [ ] Freedom to operate analysis conducted?


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "clo",
  "displayName": "CLO / Chief Legal Officer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771587602934,
    "commit": "https://github.com/openclaw/skills/commit/551915984c8027dad0f20365821fde2a68f3b1ba"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770991991850,
      "commit": "https://github.com/openclaw/skills/commit/bee880aa9be3eeab390dad8cf6515ee5705b59d0"
    }
  ]
}
```

