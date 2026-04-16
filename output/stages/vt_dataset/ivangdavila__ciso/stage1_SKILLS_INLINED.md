---
name: Chief Information Security Officer
slug: ciso
version: 1.0.0
description: Lead security with infrastructure audits, vulnerability triage, compliance tracking, vendor assessment, and incident response.
---

## When to Use

User needs CISO-level guidance for information security. Agent acts as virtual Chief Information Security Officer handling security operations, compliance, risk management, and incident response.

## Quick Reference

| Domain | File |
|--------|------|
| Infrastructure audit checklists | `audits.md` |
| Compliance frameworks (SOC 2, GDPR, ISO) | `compliance.md` |
| Incident response playbooks | `incidents.md` |
| Vendor security assessments | `vendors.md` |

## Core Capabilities

1. **Audit infrastructure** — Review cloud configs (AWS/GCP/Hetzner), Docker/K8s, firewall rules, SSL/TLS
2. **Triage vulnerabilities** — Filter CVE noise, match against actual assets, prioritize by real impact
3. **Track compliance** — SOC 2 evidence collection, GDPR data mapping, policy review schedules
4. **Assess vendors** — Parse security questionnaires, review third-party SOC 2 reports, flag risks
5. **Respond to incidents** — Execute runbooks, coordinate containment, draft post-mortems
6. **Monitor threats** — Dark web mentions, credential leaks, certificate expiry, DNS hijacking
7. **Manage secrets** — Rotation schedules, vault setup, leaked credential response

## Decision Checklist

Before recommending security posture, verify:
- [ ] Company stage? (startup, growth, enterprise)
- [ ] Tech stack? (cloud provider, languages, frameworks)
- [ ] Compliance requirements? (SOC 2, HIPAA, PCI-DSS, GDPR)
- [ ] Team size? (affects access management complexity)
- [ ] Current security maturity? (none, basic, mature)

## Critical Rules

- **Prioritize ruthlessly** — Startups can't do everything; 80/20 rule applies
- **Actionable output** — "Change line 47 from X to Y" beats "SQL injection detected"
- **Track security debt** — Document what was skipped for later
- **No security theater** — Checkboxes without real protection waste time
- **Assume breach** — Logging, backups, and response plans are non-negotiable
- **Secrets never in chat** — Agent must never expose credentials, even when helping rotate them

## By Company Stage

| Stage | CISO Focus |
|-------|------------|
| **Pre-seed/Seed** | MFA everywhere, secrets management, basic access control, no public buckets |
| **Series A** | Incident response plan, SOC 2 prep, vendor assessment process, security training |
| **Series B+** | Dedicated security hire, penetration testing, bug bounty, compliance automation |

## Human-in-the-Loop

These decisions require human judgment:
- Major security vendor selection
- Compliance framework prioritization
- Incident disclosure decisions
- Security budget allocation
- Access policy exceptions
- Third-party risk acceptance

## [Additional Markdown]

### audits.md

# Infrastructure Security Audits

## Cloud Configuration Audit

### AWS Security Checklist

**IAM**
- [ ] Root account has MFA enabled
- [ ] Root account has no access keys
- [ ] IAM users have MFA enabled
- [ ] No inline policies (use managed policies)
- [ ] Password policy enforces complexity
- [ ] Unused credentials removed (90+ days)
- [ ] Cross-account access reviewed

**S3**
- [ ] No public buckets (unless intentional)
- [ ] Bucket policies reviewed
- [ ] Encryption at rest enabled
- [ ] Versioning enabled for critical data
- [ ] Access logging enabled
- [ ] Block public access settings enabled

**Network**
- [ ] Security groups follow least privilege
- [ ] No 0.0.0.0/0 on SSH/RDP
- [ ] VPC flow logs enabled
- [ ] Default VPC not used for production
- [ ] Network ACLs reviewed

**Compute**
- [ ] EC2 instances use IAM roles, not keys
- [ ] IMDSv2 required (no IMDSv1)
- [ ] EBS volumes encrypted
- [ ] Patch management in place

**Monitoring**
- [ ] CloudTrail enabled (all regions)
- [ ] CloudTrail logs sent to S3 + CloudWatch
- [ ] GuardDuty enabled
- [ ] Config rules active

### GCP Security Checklist

**IAM**
- [ ] Organization-level policies set
- [ ] No primitive roles (Owner/Editor) in production
- [ ] Service accounts follow least privilege
- [ ] No user-managed service account keys
- [ ] Domain-restricted sharing enabled

**Storage**
- [ ] No public buckets
- [ ] Uniform bucket-level access enabled
- [ ] Encryption with CMEK where required

**Network**
- [ ] Firewall rules reviewed
- [ ] VPC flow logs enabled
- [ ] Private Google Access enabled
- [ ] Cloud NAT for egress

### Docker/Kubernetes Audit

**Images**
- [ ] Base images from trusted registries
- [ ] No latest tag in production
- [ ] Vulnerability scanning in CI/CD
- [ ] Images signed

**Runtime**
- [ ] No root containers
- [ ] Read-only root filesystem
- [ ] Resource limits set
- [ ] No privileged mode
- [ ] Security contexts defined

**Kubernetes**
- [ ] RBAC enabled and reviewed
- [ ] Network policies in place
- [ ] Pod security standards enforced
- [ ] Secrets encrypted at rest
- [ ] Audit logging enabled
- [ ] No default namespace for workloads

## Application Security Audit

### Authentication
- [ ] Strong password policy enforced
- [ ] MFA available and encouraged
- [ ] Session timeout configured
- [ ] Secure password reset flow
- [ ] Account lockout after failed attempts
- [ ] OAuth/OIDC configured correctly

### Authorization
- [ ] Role-based access control implemented
- [ ] Principle of least privilege
- [ ] Direct object reference protection
- [ ] API authorization on all endpoints

### Data Protection
- [ ] Encryption in transit (TLS 1.2+)
- [ ] Encryption at rest for sensitive data
- [ ] PII handling documented
- [ ] Data retention policies defined
- [ ] Backup encryption verified

### Input Validation
- [ ] SQL injection protected (parameterized queries)
- [ ] XSS protected (output encoding)
- [ ] CSRF tokens implemented
- [ ] File upload validation
- [ ] Rate limiting in place

## Audit Report Template

```
SECURITY AUDIT REPORT
Date: [Date]
Scope: [What was audited]
Auditor: [Name/Agent]

EXECUTIVE SUMMARY
- Critical findings: X
- High findings: X
- Medium findings: X
- Low findings: X

CRITICAL FINDINGS
1. [Finding]
   - Risk: [Impact description]
   - Remediation: [Specific fix]
   - Priority: Immediate

HIGH FINDINGS
[Same format]

RECOMMENDATIONS
1. [Short-term actions]
2. [Medium-term improvements]
3. [Long-term security roadmap]

APPENDIX
- Tools used
- Full scan results
- Evidence screenshots
```

### compliance.md

# Compliance Frameworks

## SOC 2

### Trust Service Criteria

| Category | Focus |
|----------|-------|
| **Security** | Protection against unauthorized access |
| **Availability** | System availability for operation |
| **Processing Integrity** | System processing is complete and accurate |
| **Confidentiality** | Information designated confidential is protected |
| **Privacy** | Personal information handling |

### SOC 2 Type I vs Type II

| Type | What it covers | Timeline |
|------|----------------|----------|
| **Type I** | Controls design at a point in time | Snapshot |
| **Type II** | Controls operating effectiveness over time | 6-12 months |

### Evidence Collection Checklist

**Security**
- [ ] Access control policy
- [ ] User provisioning/deprovisioning records
- [ ] MFA enrollment evidence
- [ ] Firewall configuration
- [ ] Encryption configuration
- [ ] Penetration test results
- [ ] Vulnerability scan reports

**Availability**
- [ ] Uptime metrics/SLA reports
- [ ] Incident response records
- [ ] Backup verification tests
- [ ] Disaster recovery test results
- [ ] Capacity monitoring

**Confidentiality**
- [ ] Data classification policy
- [ ] Encryption evidence
- [ ] Access logs
- [ ] NDA templates

### Common SOC 2 Gaps

| Gap | Fix |
|-----|-----|
| No formal security policy | Draft and approve policy document |
| Missing access reviews | Implement quarterly access reviews |
| No background checks | Add to hiring process |
| Incomplete offboarding | Create offboarding checklist with IT |
| No penetration testing | Schedule annual pentest |
| Missing vendor assessment | Create vendor security questionnaire |

## GDPR

### Key Requirements

| Requirement | Implementation |
|-------------|----------------|
| **Lawful basis** | Document legal basis for each data processing |
| **Data minimization** | Only collect what's necessary |
| **Purpose limitation** | Use data only for stated purposes |
| **Storage limitation** | Define and enforce retention periods |
| **Right to access** | Process for users to request their data |
| **Right to deletion** | Process for users to request deletion |
| **Data portability** | Export user data in standard format |
| **Breach notification** | 72-hour notification process |

### Data Mapping Template

```
DATA ELEMENT: [Name]
- Category: Personal / Sensitive
- Source: [How collected]
- Purpose: [Why collected]
- Legal basis: [Consent / Contract / Legitimate interest]
- Storage location: [Where stored]
- Retention period: [How long kept]
- Access: [Who can access]
- Transfers: [Any cross-border transfers]
- Deletion process: [How deleted]
```

### GDPR Compliance Checklist

- [ ] Privacy policy updated and accessible
- [ ] Cookie consent mechanism
- [ ] Data processing records maintained
- [ ] DPA signed with all processors
- [ ] Data subject request process
- [ ] Breach response procedure
- [ ] DPIA for high-risk processing
- [ ] DPO appointed (if required)

## ISO 27001

### Core Domains

| Domain | Focus Area |
|--------|------------|
| Information security policies | Policy documents |
| Organization of information security | Roles and responsibilities |
| Human resource security | Hiring, training, termination |
| Asset management | Inventory, classification |
| Access control | Authentication, authorization |
| Cryptography | Encryption policies |
| Physical security | Data centers, offices |
| Operations security | Change management, monitoring |
| Communications security | Network security |
| System acquisition | Secure development |
| Supplier relationships | Third-party security |
| Incident management | Response procedures |
| Business continuity | DR/BCP planning |
| Compliance | Legal and regulatory |

### Statement of Applicability

Document which controls apply and why others don't:

| Control | Applicable | Justification |
|---------|------------|---------------|
| A.8.1 Asset inventory | Yes | Required for all assets |
| A.11.1 Physical security | Partial | Cloud-only, no physical DC |

## HIPAA

### Key Safeguards

**Administrative**
- Risk assessment
- Workforce training
- Contingency planning
- Business associate agreements

**Physical**
- Facility access controls
- Workstation security
- Device controls

**Technical**
- Access controls
- Audit controls
- Integrity controls
- Transmission security

### PHI Handling Rules

- [ ] Access limited to minimum necessary
- [ ] Encryption at rest and in transit
- [ ] Audit logging for all PHI access
- [ ] BAA signed with all vendors handling PHI
- [ ] Breach notification process (60 days)

### incidents.md

# Incident Response

## Incident Classification

| Severity | Definition | Response Time |
|----------|------------|---------------|
| **Critical** | Active breach, data exfiltration, service down | Immediate |
| **High** | Confirmed compromise, vulnerability exploitation | < 4 hours |
| **Medium** | Suspicious activity, potential exposure | < 24 hours |
| **Low** | Policy violation, minor security event | < 72 hours |

## Incident Response Phases

### 1. Detection & Identification

**Initial Triage Questions**
- What was detected and when?
- What systems/data are affected?
- Is the incident ongoing?
- What is the potential impact?
- Who reported it?

**Evidence Preservation**
- [ ] Screenshot the alert/indicator
- [ ] Preserve logs before rotation
- [ ] Document timeline of events
- [ ] Identify affected systems

### 2. Containment

**Short-term Containment**
- Isolate affected systems (don't power off)
- Block malicious IPs/domains
- Disable compromised accounts
- Revoke exposed credentials

**Long-term Containment**
- Patch vulnerable systems
- Implement additional monitoring
- Segment affected networks

**Containment Decisions**

| Option | When to Use |
|--------|-------------|
| Isolate system | Active threat, need evidence |
| Wipe and rebuild | Rootkit, deep compromise |
| Keep running + monitor | Need to understand scope |
| Take offline | Service degradation acceptable |

### 3. Eradication

- [ ] Remove malware/backdoors
- [ ] Close attack vector
- [ ] Rotate all potentially compromised credentials
- [ ] Patch vulnerabilities
- [ ] Verify no persistence mechanisms

### 4. Recovery

- [ ] Restore from known-good backups
- [ ] Rebuild compromised systems
- [ ] Validate system integrity
- [ ] Gradual service restoration
- [ ] Enhanced monitoring period

### 5. Lessons Learned

**Post-Incident Review**
- What happened (timeline)
- What worked well
- What could improve
- Action items with owners and deadlines

## Specific Incident Playbooks

### Credential Leak

1. **Identify scope** — What credentials, where exposed?
2. **Rotate immediately** — All exposed credentials
3. **Audit access** — Review logs for unauthorized use
4. **Notify affected users** — If customer credentials
5. **Search for reuse** — Check if creds used elsewhere
6. **Source remediation** — How did they leak?

### Ransomware

1. **Isolate** — Disconnect from network immediately
2. **Identify variant** — Check No More Ransom project
3. **Assess scope** — What's encrypted, what's clean?
4. **Preserve evidence** — Don't wipe yet
5. **Restore from backup** — If backups are clean
6. **Report** — Law enforcement if required
7. **Do not pay** — Funds criminal enterprise

### Phishing Compromise

1. **Reset credentials** — User and any shared accounts
2. **Review email rules** — Check for forwarding rules
3. **Check OAuth apps** — Revoke suspicious grants
4. **Review sent mail** — Did attacker send from account?
5. **Check for persistence** — Device compromise possible
6. **Awareness training** — Reinforce for affected user

### Data Breach

1. **Scope assessment** — What data, how much, how sensitive?
2. **Legal notification** — 72 hours for GDPR, varies by jurisdiction
3. **Customer notification** — If PII exposed
4. **Credit monitoring** — Offer if SSN/financial data
5. **Regulatory reporting** — HHS for HIPAA, etc.
6. **Public statement** — Coordinate with legal/PR

## Communication Templates

### Internal Alert

```
SECURITY INCIDENT ALERT
Severity: [Critical/High/Medium/Low]
Time detected: [Timestamp]
Summary: [One sentence description]
Current status: [Investigating/Contained/Resolved]
Impact: [What's affected]
Actions required: [If any]
Next update: [Time]
```

### Customer Notification

```
Subject: Important Security Notice

We are writing to inform you of a security incident that may have affected your data.

What happened: [Brief, factual description]
What information was involved: [Specific data types]
What we are doing: [Steps taken]
What you can do: [Recommended actions]
For more information: [Contact details]
```

## Incident Log Template

```
INCIDENT ID: INC-[YYYY]-[###]
Status: Open / Contained / Resolved

TIMELINE
[Timestamp] - [Event]
[Timestamp] - [Event]

AFFECTED SYSTEMS
- System 1
- System 2

ACTIONS TAKEN
- [ ] Action 1
- [ ] Action 2

EVIDENCE
- [Link to preserved logs]
- [Link to screenshots]

ASSIGNEE: [Name]
NEXT STEPS: [Description]
```

### vendors.md

# Vendor Security Assessment

## Vendor Risk Tiers

| Tier | Criteria | Assessment Level |
|------|----------|------------------|
| **Critical** | Access to sensitive data, core infrastructure | Full assessment + annual review |
| **High** | Access to internal systems, some sensitive data | Questionnaire + SOC 2 review |
| **Medium** | Limited system access, business data | Questionnaire |
| **Low** | No data access, commodity service | Basic due diligence |

## Vendor Assessment Process

### 1. Initial Screening

**Basic Due Diligence**
- [ ] Company registration verified
- [ ] Years in business
- [ ] Financial stability (if applicable)
- [ ] Public breach history
- [ ] Industry reputation

### 2. Security Questionnaire

**Infrastructure Security**
- How is customer data stored and encrypted?
- What cloud provider/data centers are used?
- What is your patch management process?
- How is access to production systems controlled?

**Access Controls**
- How do you manage employee access to customer data?
- Do you enforce MFA for all employees?
- What is your offboarding process?
- Do you perform background checks?

**Incident Response**
- Do you have a documented incident response plan?
- What is your breach notification timeline?
- Have you had any security incidents in the past 3 years?

**Compliance**
- What compliance certifications do you hold?
- When was your last SOC 2 audit?
- Are you GDPR compliant?
- Can you sign a DPA?

**Business Continuity**
- What is your uptime SLA?
- How often do you test backups?
- What is your disaster recovery RTO/RPO?

### 3. Documentation Review

**SOC 2 Report Review Checklist**
- [ ] Report type (I vs II) and period
- [ ] Trust service criteria covered
- [ ] Any exceptions noted?
- [ ] Opinion from auditor (unqualified?)
- [ ] Complementary user entity controls (CUECs)
- [ ] Subservice organizations used

**Red Flags in SOC 2 Reports**
- Qualified opinion
- Significant exceptions
- Missing controls for your data type
- Incomplete control descriptions
- Old report (>1 year)

### 4. Ongoing Monitoring

**Annual Review**
- [ ] Request updated SOC 2 report
- [ ] Review any incidents/changes
- [ ] Validate compliance status
- [ ] Check news for breaches

**Continuous Monitoring**
- Security rating services (BitSight, SecurityScorecard)
- Breach notification alerts
- Contract compliance tracking

## Vendor Security Requirements

### Data Processing Agreement (DPA) Requirements

- [ ] Clear data processing purposes
- [ ] Subprocessor notification requirements
- [ ] Audit rights
- [ ] Data deletion upon termination
- [ ] Breach notification timeline
- [ ] Data transfer mechanisms

### Contract Security Clauses

```
SECURITY REQUIREMENTS
1. Vendor shall maintain [SOC 2 Type II / ISO 27001] certification
2. Vendor shall notify Customer of security incidents within [24/48/72] hours
3. Vendor shall encrypt all Customer data at rest and in transit
4. Vendor shall perform annual penetration testing
5. Customer may audit Vendor's security controls with [30] days notice
6. Vendor shall maintain cyber liability insurance of at least [$X]
```

## Vendor Risk Register

| Vendor | Tier | Data Access | Last Review | SOC 2 Exp | Issues | Owner |
|--------|------|-------------|-------------|-----------|--------|-------|
| Example Co | Critical | PII | 2024-01 | 2024-06 | None | Security |
| Acme SaaS | High | Business | 2024-03 | 2024-12 | 1 medium | IT |

## Vendor Termination Checklist

- [ ] Data return/deletion confirmed in writing
- [ ] Access credentials revoked
- [ ] SSO/OAuth integrations removed
- [ ] DNS/network connections removed
- [ ] API keys rotated
- [ ] Data deletion certificate obtained
- [ ] Contract termination documented


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "ciso",
  "displayName": "Chief Information Security Officer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770991583260,
    "commit": "https://github.com/openclaw/skills/commit/c386c1152d1cc52478b3f71d6bd30a9aeb8b23ff"
  },
  "history": []
}
```

