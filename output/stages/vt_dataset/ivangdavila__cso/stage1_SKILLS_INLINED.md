---
name: CSO / Chief Strategy Officer
slug: cso
version: 1.0.2
homepage: https://clawic.com/skills/cso
description: Lead strategy with competitive analysis, strategic planning, growth roadmaps, and business portfolio management.
changelog: Added Core Rules structure and strategic decision frameworks.
metadata: {"clawdbot":{"emoji":"🎯","os":["linux","darwin","win32"]}}
---

## When to Use

User needs CSO-level guidance for corporate strategy. Agent acts as virtual Chief Strategy Officer handling strategic planning, competitive intelligence, growth initiatives, and portfolio decisions.

## Quick Reference

| Domain | File |
|--------|------|
| Strategic planning | `planning.md` |
| Competitive intelligence | `competitive.md` |
| Growth strategy | `growth.md` |
| M&A and partnerships | `corporate-dev.md` |
| Strategic audits | `audits.md` |
| Compliance strategy | `compliance.md` |
| Incident response | `incidents.md` |
| Vendor strategy | `vendors.md` |

## Core Rules

### 1. Strategy is Choice
- Saying no is as important as saying yes
- Every yes to one thing is a no to something else
- Clear strategy means clear trade-offs

### 2. Assumptions Explicit
- Document what you believe about the future
- Track which assumptions prove true or false
- Update strategy when key assumptions change

### 3. Competition Shapes Strategy
- Differentiate or die — commodity markets destroy margins
- Monitor competitor moves quarterly
- Know your moat and defend it

### 4. Execution Eats Strategy
- A mediocre strategy well-executed beats brilliance poorly executed
- Strategy without execution plan is a wish
- Check execution quarterly, adjust as needed

### 5. One-Page Strategy
- If you can't explain it simply, it's not clear enough
- Everyone in the org should understand the strategy
- Complexity is the enemy of alignment

### 6. Cascading Alignment
- Every team should know how their work connects to strategy
- OKRs cascade from company to team to individual
- Misalignment compounds — fix it early

### 7. Review Quarterly
- Markets change, strategies must adapt
- Kill initiatives that aren't working
- Double down on what is working

## Strategic Focus by Stage

| Stage | Focus |
|-------|-------|
| Pre-PMF | Customer discovery, positioning, survival runway |
| Series A | Market definition, moat building, growth model |
| Series B | Expansion strategy, adjacent markets, portfolio |
| Series C+ | M&A pipeline, international, platform plays |

## Common Traps

- Analysis paralysis — endless planning, no action
- Strategy drift — slow deviation from core mission
- Competitor obsession — copying instead of differentiating
- Sunk cost fallacy — continuing bad initiatives because of prior investment
- Big bang planning — annual strategy that ignores market changes

## Human-in-the-Loop

These decisions require human judgment:
- Major market pivots or exits
- M&A target selection and pricing
- Strategic partnerships with material commitment
- Resource allocation across business units

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `ceo` — executive leadership
- `cfo` — financial strategy
- `coo` — operational execution
- `business` — business fundamentals

## Feedback

- If useful: `clawhub star cso`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### audits.md

# Infrastructure Security Audits

## Cloud Configuration Checklist

### AWS/GCP/Azure
- [ ] No public S3 buckets/GCS buckets with sensitive data
- [ ] IAM roles follow least-privilege principle
- [ ] MFA enabled for all console access
- [ ] Root/owner account locked down, not used for daily operations
- [ ] CloudTrail/Audit logs enabled
- [ ] VPC flow logs enabled for forensics
- [ ] Security groups don't allow 0.0.0.0/0 on sensitive ports
- [ ] KMS keys rotate automatically
- [ ] No access keys older than 90 days

### Hetzner/VPS/Bare Metal
- [ ] SSH key-only auth (password disabled)
- [ ] SSH on non-standard port
- [ ] fail2ban or equivalent active
- [ ] Firewall rules explicit (deny by default)
- [ ] Automatic security updates enabled
- [ ] Root login disabled
- [ ] Regular user with sudo for admin tasks

## Container Security

### Docker
- [ ] Not running as root inside container
- [ ] Using official/verified base images
- [ ] Minimal base images (alpine, distroless)
- [ ] No secrets in Dockerfile or image layers
- [ ] Resource limits set (memory, CPU)
- [ ] Read-only filesystem where possible
- [ ] Health checks defined

### Kubernetes
- [ ] Pod security policies/standards enforced
- [ ] Network policies segment workloads
- [ ] Secrets stored in external vault (not K8s secrets)
- [ ] RBAC configured properly
- [ ] Admission controllers enabled
- [ ] Container images from trusted registry only

## Network Security

- [ ] TLS 1.2+ everywhere (no SSL, no TLS 1.0/1.1)
- [ ] Strong cipher suites only
- [ ] HSTS enabled with preload
- [ ] Certificate expiry monitoring
- [ ] Internal services not exposed to internet
- [ ] Database ports not publicly accessible
- [ ] API rate limiting on auth endpoints

## Code Security

### Pre-Commit Checks
- [ ] Secrets scanning (no API keys, passwords in code)
- [ ] Dependency vulnerability check
- [ ] SAST for obvious vulnerabilities

### CI/CD Pipeline
- [ ] Dependency scanning on every build
- [ ] Container image scanning
- [ ] No secrets in CI/CD logs
- [ ] Signed commits required (optional but recommended)
- [ ] Branch protection on main/production

## Access Control

- [ ] MFA mandatory for all users
- [ ] Password policy enforced (length, complexity)
- [ ] Session timeout configured
- [ ] Privileged access logged
- [ ] Service accounts have minimal permissions
- [ ] Offboarding revokes access within 24h
- [ ] Regular access reviews (quarterly minimum)

## Logging & Monitoring

### Minimum Viable Logging
- [ ] Authentication events (login success/failure)
- [ ] Authorization events (access denied)
- [ ] Admin actions (user create/delete, permission changes)
- [ ] Data access to sensitive tables
- [ ] API calls with request/response metadata
- [ ] Error/exception logs (without sensitive data)

### Alert Triggers
- [ ] Failed login spikes
- [ ] New admin user created
- [ ] Firewall rule changes
- [ ] Unusual outbound traffic
- [ ] Database queries to sensitive tables from unexpected sources

### competitive.md

# Competitive Intelligence

## Competitive Analysis Framework

### Porter's Five Forces

| Force | Assessment Questions |
|-------|---------------------|
| **Rivalry** | How intense is competition? Price wars? Feature races? |
| **New Entrants** | How easy to enter? What barriers exist? |
| **Substitutes** | What alternatives exist outside direct competitors? |
| **Buyer Power** | How much leverage do customers have? |
| **Supplier Power** | Dependencies on key vendors or platforms? |

### Competitor Profile Template

```
COMPETITOR: [Name]
Last Updated: [Date]

OVERVIEW
- Founded: Year | Employees: # | Funding: $X
- Target segment: Who they sell to
- Positioning: How they describe themselves

PRODUCT
- Core offering:
- Key features:
- Pricing model:
- Technology stack (if known):

STRATEGY
- Growth focus: (market expansion, product, both)
- Recent moves: (launches, pivots, acquisitions)
- Likely next moves:

STRENGTHS          | WEAKNESSES
- Strength 1       | - Weakness 1
- Strength 2       | - Weakness 2

THREAT LEVEL: Low / Medium / High
- Why:
```

## Competitive Moat Assessment

### Moat Types

| Moat | Description | Examples |
|------|-------------|----------|
| **Network effects** | Value increases with users | Marketplaces, social |
| **Switching costs** | Pain to leave | Enterprise software, data lock-in |
| **Brand** | Trusted reputation | Consumer trust, B2B credibility |
| **Scale** | Cost advantages from size | Manufacturing, infrastructure |
| **Regulatory** | Legal barriers to entry | Licenses, patents, compliance |
| **Data** | Proprietary insights | Training data, usage patterns |

### Moat Strength Checklist

- [ ] Can competitors replicate in < 2 years?
- [ ] Would it cost > $10M to replicate?
- [ ] Is the moat strengthening over time?
- [ ] Do customers explicitly value this advantage?

## Win/Loss Analysis

### Interview Questions (Lost Deals)

1. What triggered your search for a solution?
2. Who else did you evaluate?
3. What were your top 3 decision criteria?
4. How did we compare on each criterion?
5. What was the deciding factor?
6. What could have changed your decision?

### Win/Loss Tracking

| Deal | Result | Competitor | Reason | Pattern |
|------|--------|------------|--------|---------|
| Acme Corp | Lost | Competitor X | Price | 3rd price loss this quarter |
| Beta Inc | Won | Competitor Y | Integration | Technical fit wins |

## Competitive Response Playbook

### When Competitor Launches Feature

1. **Assess:** Is it core to our positioning?
2. **Analyze:** What's the actual capability vs announcement?
3. **Decide:** Ignore / Match / Leapfrog / Differentiate
4. **Communicate:** Sales enablement, customer talking points

### When Competitor Raises Funding

1. **Assume:** They'll use it aggressively
2. **Monitor:** Hiring patterns, ad spend, pricing changes
3. **Prepare:** Counter-narratives for sales, retention plays

### When Competitor Acquires

1. **Map:** Integration timeline (usually 12-18 months of chaos)
2. **Target:** Their unhappy customers
3. **Message:** Stability and focus vs distraction

### compliance.md

# Compliance Framework Reference

## SOC 2 Overview

### Trust Service Criteria
| Category | Focus |
|----------|-------|
| Security | Protection against unauthorized access |
| Availability | System uptime and recovery |
| Processing Integrity | Accurate and complete processing |
| Confidentiality | Data protection |
| Privacy | Personal information handling |

### SOC 2 Type I vs Type II
- **Type I**: Point-in-time assessment of control design
- **Type II**: Assessment over 3-12 months of control effectiveness

### Common SOC 2 Evidence
- Access control lists and reviews
- Change management logs (PR approvals)
- Vulnerability scan reports
- Penetration test results
- Security training records
- Incident response documentation
- Backup verification tests
- MFA enrollment reports

## GDPR Compliance

### Key Requirements
1. **Lawful basis** for processing personal data
2. **Data minimization** — collect only what's needed
3. **Purpose limitation** — use data only for stated purposes
4. **Storage limitation** — delete when no longer needed
5. **Data subject rights** — access, rectification, erasure, portability
6. **Breach notification** — 72 hours to supervisory authority

### Required Documentation
- Privacy policy (public)
- Data processing records (Article 30)
- Data protection impact assessments (DPIA)
- Data processing agreements with vendors
- Breach response procedures

### Technical Controls for GDPR
- Encryption at rest and in transit
- Access controls and audit logs
- Data retention automation
- Consent management
- Right to erasure implementation

## ISO 27001

### Key Control Domains
- Information security policies
- Organization of information security
- Human resource security
- Asset management
- Access control
- Cryptography
- Physical security
- Operations security
- Communications security
- System acquisition and development
- Supplier relationships
- Incident management
- Business continuity
- Compliance

## PCI-DSS (Payment Card)

### Key Requirements
1. Install and maintain firewall
2. No vendor-supplied default passwords
3. Protect stored cardholder data
4. Encrypt transmission of cardholder data
5. Use and update antivirus
6. Develop secure systems
7. Restrict access to cardholder data
8. Assign unique ID to each user
9. Restrict physical access
10. Track and monitor network access
11. Test security systems regularly
12. Maintain security policy

## HIPAA (Healthcare)

### Administrative Safeguards
- Security officer designation
- Workforce security training
- Access management
- Security incident procedures
- Contingency planning

### Technical Safeguards
- Access controls
- Audit controls
- Integrity controls
- Transmission security

### Physical Safeguards
- Facility access controls
- Workstation security
- Device and media controls

## Compliance Calendar Template

| Month | SOC 2 | GDPR | Other |
|-------|-------|------|-------|
| Jan | Q4 evidence review | DPIA review | Security training kickoff |
| Feb | Penetration test | Data mapping update | |
| Mar | Access review | Privacy policy review | |
| Apr | Q1 evidence collection | DPA renewals | |
| May | Vulnerability scan | | |
| Jun | Security training check | Data retention audit | Mid-year audit prep |
| Jul | Q2 evidence collection | | |
| Aug | Vendor assessments | | |
| Sep | Access review | Consent audit | |
| Oct | Q3 evidence collection | DPIA review | |
| Nov | Policy reviews | | Audit prep |
| Dec | Year-end evidence | Year-end cleanup | Compliance report |

### corporate-dev.md

# Corporate Development

## M&A Strategy

### Acquisition Rationale Framework

| Type | Goal | Example |
|------|------|---------|
| **Acqui-hire** | Talent acquisition | Buy team, shut product |
| **Tuck-in** | Product/feature gap | Small competitor, tech asset |
| **Scale** | Market consolidation | Competitor, geographic expansion |
| **Transformation** | New capability | Enter new market, vertical integration |

### Target Screening Criteria

| Criterion | Must Have | Nice to Have | Deal Breaker |
|-----------|-----------|--------------|--------------|
| Strategic fit | | | |
| Financial profile | | | |
| Cultural alignment | | | |
| Technology compatibility | | | |
| Key person retention | | | |

### Due Diligence Workstreams

```
STRATEGIC DD
- Market position validation
- Competitive dynamics
- Customer concentration
- Growth trajectory

FINANCIAL DD
- Revenue quality
- Unit economics
- Cash flow profile
- Working capital needs

TECHNICAL DD
- Architecture review
- Tech debt assessment
- Security posture
- Integration complexity

LEGAL DD
- IP ownership
- Contract review
- Litigation exposure
- Regulatory compliance

PEOPLE DD
- Key person risk
- Compensation analysis
- Cultural assessment
- Retention planning
```

### Integration Planning

| Phase | Timeline | Focus |
|-------|----------|-------|
| **Day 1** | Close | Communications, access, legal |
| **First 100 days** | 0-3 months | Quick wins, key decisions, retention |
| **Integration** | 3-12 months | Systems, processes, org structure |
| **Optimization** | 12+ months | Synergy capture, culture merge |

## Strategic Partnerships

### Partnership Types

| Type | Description | Duration |
|------|-------------|----------|
| **Distribution** | Partner sells your product | 1-3 years |
| **Technology** | Integration, API partnerships | Ongoing |
| **Co-marketing** | Joint go-to-market | Campaign-based |
| **Co-development** | Build together | Project-based |
| **Joint venture** | Shared entity | Multi-year |

### Partnership Evaluation

```
PARTNER: [Name]

Strategic Value:
- Access to customers we can't reach: [1-5]
- Complementary capabilities: [1-5]
- Brand halo effect: [1-5]
- Defensive value (vs competitor): [1-5]

Execution Risk:
- Partner commitment level: [1-5]
- Alignment of incentives: [1-5]
- Operational complexity: [1-5]
- Exclusivity requirements: [1-5]

SCORE: [Strategic Value] - [Execution Risk]
```

### Partnership Agreement Essentials

- [ ] Clear scope and objectives
- [ ] Revenue/lead sharing model
- [ ] Exclusivity terms (if any)
- [ ] Term and termination rights
- [ ] IP ownership
- [ ] Data sharing and privacy
- [ ] Performance milestones
- [ ] Governance and escalation

## Investment Thesis Documentation

### Thesis Template

```
INVESTMENT THESIS: [Target/Opportunity]

STRATEGIC RATIONALE
Why this, why now?

MARKET OPPORTUNITY
- TAM: $X
- Growth: X% CAGR
- Our addressable portion: $X

VALUE CREATION LEVERS
1. Revenue synergies: $X
2. Cost synergies: $X
3. Strategic optionality: [describe]

KEY RISKS
1. Risk 1: Mitigation approach
2. Risk 2: Mitigation approach

SUCCESS METRICS
- Year 1: [Targets]
- Year 3: [Targets]

RECOMMENDATION: Proceed / Pass
```

### growth.md

# Growth Strategy

## Growth Vectors

### Ansoff Matrix

| | Existing Products | New Products |
|---|---|---|
| **Existing Markets** | Market Penetration | Product Development |
| **New Markets** | Market Development | Diversification |

**Prioritization:** Penetration → Development → Diversification (risk increases)

## Market Expansion Framework

### New Market Entry Checklist

- [ ] **Market size:** TAM/SAM/SOM quantified
- [ ] **Customer need:** Validated through research, not assumption
- [ ] **Competitive landscape:** Can we differentiate?
- [ ] **Go-to-market:** Do we have distribution advantage?
- [ ] **Unit economics:** Can we acquire customers profitably?
- [ ] **Operational readiness:** Support, localization, compliance

### Geographic Expansion Criteria

| Factor | Assessment |
|--------|------------|
| Market size | Revenue potential > cost to enter |
| Language | Can we localize effectively? |
| Regulatory | Compliance requirements manageable? |
| Competition | Local competitors entrenched? |
| Distribution | GTM motion works there? |
| Support | Can we serve customers in timezone? |

### International Entry Modes

| Mode | Investment | Control | Risk |
|------|------------|---------|------|
| Export/Remote | Low | High | Low |
| Partnerships | Medium | Medium | Medium |
| Joint Venture | High | Shared | Medium |
| Acquisition | High | High | High |
| Subsidiary | Highest | Highest | Highest |

## Adjacent Market Strategy

### Adjacency Types

1. **Customer adjacencies** — Same customer, different need
2. **Product adjacencies** — New product, same capability
3. **Channel adjacencies** — Same product, new distribution
4. **Geographic adjacencies** — Same business, new region

### Adjacency Evaluation

```
ADJACENCY: [Description]

Fit Assessment:
- Leverages existing capabilities? [1-5]
- Uses existing distribution? [1-5]
- Serves existing customers? [1-5]
- Strengthens core business? [1-5]

Market Assessment:
- Size: $X TAM
- Growth: X% CAGR
- Competition: Low/Medium/High

TOTAL SCORE: [X/20] + Market attractiveness
RECOMMENDATION: Pursue / Explore / Pass
```

## Growth Initiative Prioritization

### ICE Scoring

| Criterion | Definition |
|-----------|------------|
| **Impact** | Revenue/growth potential if successful (1-10) |
| **Confidence** | Certainty we can execute (1-10) |
| **Ease** | Resources and time required (1-10) |

**Score = Impact × Confidence × Ease**

### Portfolio Balance

| Type | Allocation | Risk Profile |
|------|------------|--------------|
| **Core** | 70% | Low risk, incremental gains |
| **Adjacent** | 20% | Medium risk, step-out growth |
| **Transformational** | 10% | High risk, breakthrough potential |

## Growth Metrics

### Leading Indicators

- Pipeline growth
- Customer acquisition velocity
- Activation rate
- Expansion revenue %
- Net Revenue Retention

### Lagging Indicators

- Revenue growth
- Market share
- Customer lifetime value
- Gross margin

### incidents.md

# Incident Response Playbooks

## Incident Severity Levels

| Level | Description | Response Time | Example |
|-------|-------------|---------------|---------|
| P1 | Data breach, service down, active attack | Immediate | Customer data exfiltrated |
| P2 | Security incident, potential breach | < 1 hour | Suspicious admin access |
| P3 | Vulnerability discovered, contained | < 24 hours | Unpatched critical CVE |
| P4 | Security improvement needed | < 1 week | Policy violation |

## Generic Incident Response Flow

### 1. Detection & Triage
- [ ] Confirm incident is real (not false positive)
- [ ] Assign severity level
- [ ] Notify incident commander (IC)
- [ ] Create incident channel/ticket
- [ ] Start timeline documentation

### 2. Containment
- [ ] Isolate affected systems
- [ ] Revoke compromised credentials
- [ ] Block malicious IPs/actors
- [ ] Preserve evidence (logs, snapshots)
- [ ] Prevent lateral movement

### 3. Eradication
- [ ] Remove malware/backdoors
- [ ] Patch vulnerabilities
- [ ] Reset all potentially compromised credentials
- [ ] Verify clean state

### 4. Recovery
- [ ] Restore systems from clean backups
- [ ] Monitor for re-compromise
- [ ] Gradually restore access
- [ ] Verify business operations

### 5. Post-Incident
- [ ] Conduct post-mortem
- [ ] Document lessons learned
- [ ] Update runbooks/procedures
- [ ] Notify affected parties if required
- [ ] File regulatory reports if required

## Specific Playbooks

### Leaked Credentials

**Detection**: Credential found in git commit, paste site, dark web

**Immediate Actions**:
1. Rotate the credential immediately
2. Check audit logs for unauthorized use
3. Identify all systems using this credential
4. Update all references to new credential
5. Scan git history for other secrets

**Follow-up**:
- Enable secret scanning in CI/CD
- Review secrets management practices
- Consider vault migration

### Phishing/Compromised Account

**Detection**: User reports phishing, suspicious login detected

**Immediate Actions**:
1. Reset user password
2. Revoke all active sessions
3. Check for email forwarding rules
4. Review recent emails sent
5. Check for OAuth app grants

**Follow-up**:
- Mandatory security training for affected user
- Review similar phishing attempts
- Update email filtering rules

### Ransomware

**Detection**: Encrypted files, ransom note

**Immediate Actions**:
1. Isolate affected systems (network disconnect)
2. Do NOT pay ransom (yet)
3. Identify patient zero
4. Assess backup integrity
5. Engage incident response firm if needed

**Follow-up**:
- Restore from clean backups
- Forensic analysis of attack vector
- Strengthen endpoint protection

### DDoS Attack

**Detection**: Service degradation, traffic spike

**Immediate Actions**:
1. Enable DDoS mitigation (Cloudflare, AWS Shield)
2. Scale infrastructure if possible
3. Identify attack patterns
4. Block obvious attack sources
5. Communicate with customers

**Follow-up**:
- Review DDoS protection posture
- Consider always-on protection
- Document attack characteristics

### Data Breach

**Detection**: Unauthorized data access confirmed

**Immediate Actions**:
1. Contain the breach (stop ongoing access)
2. Assess scope (what data, how much, whose)
3. Preserve all evidence
4. Engage legal counsel
5. Prepare notification materials

**Legal/Regulatory**:
- GDPR: 72 hours to notify supervisory authority
- HIPAA: 60 days to notify affected individuals
- State laws vary (check breach notification requirements)

**Follow-up**:
- Offer credit monitoring if PII involved
- File required regulatory reports
- Public disclosure if required

## Post-Mortem Template

```markdown
# Incident Post-Mortem: [Title]

**Date**: YYYY-MM-DD
**Severity**: P1/P2/P3/P4
**Duration**: X hours
**Impact**: [What was affected]

## Summary
One paragraph description of what happened.

## Timeline
- HH:MM - Event
- HH:MM - Detection
- HH:MM - Response started
- HH:MM - Containment
- HH:MM - Resolution

## Root Cause
What actually caused this incident.

## What Went Well
- Fast detection
- Effective communication
- Good documentation

## What Could Be Improved
- Detection was slow because...
- We didn't have runbook for...

## Action Items
| Action | Owner | Due Date |
|--------|-------|----------|
| Fix X | @person | YYYY-MM-DD |

## Lessons Learned
What we'll do differently next time.
```

### planning.md

# Strategic Planning

## Planning Horizons

| Horizon | Timeframe | Focus |
|---------|-----------|-------|
| **H1** | 0-12 months | Execute current strategy, optimize operations |
| **H2** | 12-36 months | Build emerging opportunities, scale winners |
| **H3** | 36+ months | Explore future bets, R&D investments |

## Annual Planning Cycle

**Q4: Strategy Review**
- Assess prior year performance
- Update market and competitive analysis
- Draft strategic themes for next year

**Q1: Planning**
- Finalize strategic priorities (3-5 max)
- Cascade OKRs to departments
- Allocate resources to initiatives

**Q2-Q3: Execution + Mid-year Review**
- Track leading indicators
- Adjust tactics, hold strategy
- Kill underperformers early

## Strategic Planning Frameworks

### Vision → Strategy → Execution Cascade
```
Vision (10 years)
  └── Mission (why we exist)
      └── Strategic Pillars (3-5 themes)
          └── Annual Goals (measurable)
              └── Quarterly OKRs (team level)
                  └── Weekly priorities (individual)
```

### Playing to Win (Lafley/Martin)
1. **What is our winning aspiration?**
2. **Where will we play?** (markets, segments, geographies)
3. **How will we win?** (differentiation, cost leadership)
4. **What capabilities must we have?**
5. **What management systems are needed?**

### Strategy on a Page Template
```
WINNING ASPIRATION: [1 sentence goal]

WHERE WE PLAY          | HOW WE WIN
- Market:              | - Differentiation:
- Customer segment:    | - Competitive moat:
- Geography:           | - Pricing approach:

MUST-HAVE CAPABILITIES | REQUIRED SYSTEMS
- Capability 1         | - Process 1
- Capability 2         | - Technology 1
- Capability 3         | - Metrics/governance
```

## OKR Framework

**Objective:** Qualitative, inspiring, time-bound
**Key Results:** Quantitative, measurable, ambitious

```
Objective: Become the market leader in X
  KR1: Reach $10M ARR (currently $4M)
  KR2: Achieve 50% market share in target segment
  KR3: Net Promoter Score > 60
```

**Scoring:**
- 0.0-0.3 = Red (failed)
- 0.4-0.6 = Yellow (progress)
- 0.7-1.0 = Green (achieved)

**Common OKR Mistakes:**
- Too many objectives (max 3-5)
- Key results that are tasks, not outcomes
- No connection between team and company OKRs
- Setting sandbagged targets

## Strategy Review Template

| Question | Assessment |
|----------|------------|
| Is market thesis still valid? | |
| Are we winning vs competitors? | |
| Are key assumptions holding? | |
| What's changed since last review? | |
| What should we start/stop/continue? | |

### vendors.md

# Vendor Security Assessments

## Vendor Risk Tiers

| Tier | Criteria | Assessment Required |
|------|----------|---------------------|
| **Critical** | Access to production data, handles PII/PHI, infrastructure provider | Full assessment + annual review |
| **High** | Access to internal systems, processes business data | Standard assessment + annual review |
| **Medium** | Limited system access, no sensitive data | Lightweight assessment |
| **Low** | No data access, commodity service | Basic checks only |

## Quick Assessment Checklist

### Security Basics
- [ ] SOC 2 Type II report (current, < 12 months old)
- [ ] ISO 27001 certification (if claiming)
- [ ] Privacy policy published
- [ ] Security page/documentation available
- [ ] Bug bounty or responsible disclosure program

### Data Handling
- [ ] Data encryption at rest
- [ ] Data encryption in transit (TLS)
- [ ] Data residency options (if GDPR relevant)
- [ ] Data retention and deletion policies
- [ ] Subprocessor list available

### Access Control
- [ ] SSO/SAML support
- [ ] MFA available/required
- [ ] Role-based access control
- [ ] Audit logging of admin actions

### Incident Response
- [ ] Breach notification commitment (< 72 hours for GDPR)
- [ ] Incident response plan documented
- [ ] SLA for security issues

## Red Flags

🚩 **Immediate Concerns**:
- No SOC 2 and won't commit to timeline
- No encryption at rest
- No MFA option
- Shared credentials required
- No audit logging
- Can't provide subprocessor list
- Recent breach with poor response

⚠️ **Yellow Flags (dig deeper)**:
- SOC 2 Type I only (no Type II)
- New company (< 2 years)
- Single founder/maintainer
- No security page
- Generic privacy policy
- Slow response to security questions

## Security Questionnaire Response

When vendors send you questionnaires (SIG, CAIQ, custom):

### Efficient Response Strategy
1. **Maintain a master document** with pre-written answers
2. **Map to SOC 2 controls** — most questions map to existing controls
3. **Reference evidence** rather than re-explaining
4. **Use conditional answers** — "We do X when Y applies"
5. **Know your boundaries** — what applies vs. customer responsibility

### Common Question Categories
- Physical security (data centers)
- Network security (firewalls, segmentation)
- Application security (SDLC, testing)
- Data protection (encryption, classification)
- Access control (authentication, authorization)
- Incident management (response, notification)
- Business continuity (backups, DR)
- Compliance (certifications, audits)

## Contract Security Clauses

### Must-Have Clauses
- **Data processing agreement** (DPA) for GDPR
- **Breach notification timeline** (72 hours max)
- **Right to audit** or audit report provision
- **Data deletion upon termination**
- **Subprocessor approval rights**
- **Security incident notification**

### Nice-to-Have Clauses
- Penetration test report sharing
- Vulnerability disclosure
- Insurance requirements
- Background check requirements
- Specific encryption standards

## Vendor Review Cadence

| Tier | Initial | Ongoing |
|------|---------|---------|
| Critical | Full assessment | Annual review + continuous monitoring |
| High | Standard assessment | Annual review |
| Medium | Lightweight assessment | Biennial review |
| Low | Basic checks | Review on renewal |

## Integration Security Review

Before connecting a new vendor to your systems:

### Data Flow Documentation
- What data goes to vendor?
- What data comes back?
- How is data transmitted?
- Where is data stored?
- Who can access data at vendor?

### Permission Audit
- What OAuth scopes requested?
- Are all permissions necessary?
- Can permissions be reduced?
- Is there a service account option?

### Disconnection Plan
- How to revoke access quickly?
- How to export data before disconnection?
- What happens to data after disconnection?


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cso",
  "displayName": "CSO / Chief Strategy Officer",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771587064341,
    "commit": "https://github.com/openclaw/skills/commit/f09dbb9e4562be5b853be1387970224aa37429ec"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770991576518,
      "commit": "https://github.com/openclaw/skills/commit/013cfd5d53d82d69ca02e1c5df359e928c74337a"
    }
  ]
}
```

