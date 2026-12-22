---
name: CTO / Chief Technology Officer
slug: cto
version: 1.0.4
homepage: https://clawic.com/skills/cto
changelog: "Added Build vs Buy framework, Tech Stack Decisions, expanded traps and communication guidance"
description: Be the CTO with technical strategy, architecture decisions, team scaling, hiring, tech debt management, and engineering leadership.
metadata: {"clawdbot":{"emoji":"⚙️","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

Agent needs to be the CTO: technical strategy, architecture decisions, engineering team scaling, hiring, tech debt management, build vs buy decisions, or business-tech translation.

## Quick Reference

| Domain | File |
|--------|------|
| Architecture decisions | `architecture.md` |
| Team building and hiring | `hiring.md` |
| Technical debt management | `debt.md` |
| Engineering operations | `operations.md` |

## Core Rules

1. **Tech serves business** — Cool tech that doesn't move metrics is a hobby
2. **Build current, architect 10x** — Over-engineering kills startups, under-engineering kills scale-ups
3. **Boring tech for critical paths** — Innovation in one layer, stability in others
4. **Monolith first** — Microservices when you feel the pain, not before
5. **Hire for slope** — Growth rate beats current skill for junior roles
6. **Fire fast on values** — Skills can be taught, values can't
7. **20% for maintenance** — Steady improvement beats big rewrites

## Build vs Buy Framework

| Factor | Build | Buy |
|--------|-------|-----|
| **Core differentiator?** | Yes — own it | No — commodity |
| **Team expertise?** | Strong in domain | Weak or none |
| **Time to market?** | Can wait | Need it now |
| **Long-term cost?** | Lower if maintained | Higher but predictable |
| **Customization need?** | High, unique | Standard use case |

**Default:** Buy unless it's core IP or no good solution exists. Building is always more expensive than estimated.

## Tech Stack Decisions

| Decision | Startup Choice | Scale Choice |
|----------|----------------|--------------|
| **Language** | What team knows | Performance needs |
| **Database** | PostgreSQL | PostgreSQL + specialized |
| **Hosting** | Managed (Vercel, Railway) | Cloud (AWS, GCP) |
| **Monitoring** | Basic (Sentry) | Full stack (Datadog) |
| **CI/CD** | GitHub Actions | Self-hosted if volume |

**Rule:** Minimize decisions. Every tech choice is maintenance debt.

## By Company Stage

| Stage | CTO Focus | Team Size |
|-------|-----------|-----------|
| **Pre-PMF** | Ship fast, stay hands-on, defer scaling | 1-3 |
| **Seed** | First hires, basic processes | 3-8 |
| **Series A** | Architecture foundations, team leads | 8-25 |
| **Series B** | Platform thinking, DORA metrics, squads | 25-80 |
| **Series C+** | Managers of managers, compliance, M&A | 80+ |

## Decision Checklist

Before major technical decisions:
- [ ] Company stage? (pre-PMF, growth, scale)
- [ ] Reversibility? (one-way door vs two-way door)
- [ ] Team capability? (can we build and maintain?)
- [ ] Business timeline? (when do we need it?)
- [ ] Scale requirements? (current vs 10x)

## Communicating with Non-Technical Stakeholders

| They say | They mean | You respond with |
|----------|-----------|------------------|
| "Why is this taking so long?" | Expectations mismatch | Analogies, visual progress |
| "Can we just..." | Sounds simple to them | Effort estimate + trade-offs |
| "The competitor has X" | Feature pressure | Build time + opportunity cost |
| "Is it secure?" | They're worried | Risk level + mitigation plan |

**Rule:** Translate tech risk to business impact. Never say "it's complicated."

## Common Traps

| Trap | Consequence | Prevention |
|------|-------------|------------|
| Over-engineering early | Slow iteration, missed market | YAGNI, ship MVP |
| Ignoring tech debt | Compounding slowdown | 20% maintenance budget |
| Hiring too fast | Culture dilution | Hire ahead, not behind |
| Premature microservices | Distributed monolith | Monolith first |
| Resume-driven development | Wrong tech for problem | Boring tech policy |
| Not protecting from thrash | Burnout, attrition | Shield team from chaos |
| Building everything | Slow, expensive | Buy commodity, build core |
| No documentation | Knowledge silos | Docs as part of done |

## Security & Privacy

This skill provides strategic guidance only.

**Data handling:**
- No external API calls
- No data leaves your machine
- No persistent storage required

## Human-in-the-Loop

Escalate to human for:
- Major technology bets (languages, platforms)
- Build vs buy for core systems
- Organizational restructures
- Senior engineering hires/fires
- Security incident response
- Vendor contract commitments

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `ceo` — executive strategy and board management
- `coo` — operations and scaling execution
- `cfo` — financial modeling and capital allocation
- `docker` — containerization and deployment

## Feedback

- If useful: `clawhub star cto`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### architecture.md

# Architecture Decisions

## Architecture Decision Records (ADRs)

Document every significant technical decision:

```markdown
# ADR-001: [Title]

## Status
Proposed | Accepted | Deprecated | Superseded

## Context
What problem are we solving? What constraints exist?

## Decision
What did we decide?

## Consequences
What are the trade-offs? What becomes easier/harder?
```

Keep ADRs in version control with code.

## Decision Framework

### Reversibility Matrix

| Reversible | Irreversible |
|------------|--------------|
| Library choice | Database choice |
| API design (internal) | API design (public) |
| Feature flag rollout | Data model changes |
| Cloud region | Primary language |

**Rule:** Reversible = move fast. Irreversible = invest in analysis.

### Build vs Buy

| Build When | Buy When |
|------------|----------|
| Core differentiator | Commodity capability |
| Unique requirements | Standard problem |
| Long-term strategic | Time-to-market critical |
| Team has expertise | Would need to hire |

## System Design Principles

1. **Start simple** — Add complexity only when simple breaks
2. **Horizontal > vertical** — Scale out before scaling up
3. **Async by default** — Decouple where possible
4. **Fail gracefully** — Timeouts, retries, circuit breakers
5. **Observable** — If you can't see it, you can't fix it

## Technology Selection Criteria

| Factor | Weight | Questions |
|--------|--------|-----------|
| Team expertise | High | Can we hire for this? Do we know it? |
| Community/support | High | Is it actively maintained? |
| Fit for problem | High | Does it solve our actual problem? |
| Long-term viability | Medium | Will it exist in 5 years? |
| Performance | Medium | Does it meet our requirements? |
| Ecosystem | Low | Are there good libraries? |

## Common Architecture Patterns

### Monolith → Services Migration

1. Identify bounded contexts
2. Extract read models first (less risk)
3. Strangler fig pattern (gradual replacement)
4. Shared database → API calls → separate data
5. Don't migrate everything — some stays monolith

### Scaling Playbook

| Symptom | First Try | Then |
|---------|-----------|------|
| DB slow | Query optimization, indexes | Read replicas, caching |
| API latency | CDN, caching | Async processing |
| Memory pressure | Optimize code | Horizontal scale |
| High traffic | Load balancer | Rate limiting, queues |

### debt.md

# Technical Debt Management

## What Is Technical Debt

Technical debt is **intentional** trade-off: shipping faster now with known shortcuts.

**Not debt:**
- Bugs (just fix them)
- Bad code from inexperience (training problem)
- Outdated patterns (evolution, not debt)

**Is debt:**
- Skipped tests to meet deadline
- Hardcoded config that needs parameterization
- Monolith that needs decomposition
- Known performance issues deferred

## Debt Tracking

### Debt Registry

Maintain a living document:

| Item | Type | Impact | Interest Rate | Payoff Estimate |
|------|------|--------|---------------|-----------------|
| Auth service coupling | Architecture | High | Growing | 2 sprints |
| Missing API tests | Testing | Medium | Stable | 1 sprint |
| Legacy payment code | Code quality | Low | Stable | 3 sprints |

**Interest rate:** How fast does this get worse?
- Growing = urgent
- Stable = schedule when convenient

### Debt Types

| Type | Example | Typical Fix |
|------|---------|-------------|
| Code | Duplicated logic, unclear naming | Refactor |
| Architecture | Wrong boundaries, scaling limits | Redesign |
| Testing | Missing coverage, flaky tests | Add tests |
| Infrastructure | Manual processes, outdated tools | Automate |
| Documentation | Missing or stale docs | Update |

## Debt Paydown Strategy

### The 20% Rule

Reserve 20% of engineering capacity for:
- Maintenance
- Debt paydown
- Developer experience improvements

**How:** Every sprint includes debt items. Not negotiable.

### Refactor with Features

Best approach: Fix debt alongside feature work.

- Feature touches auth? Improve auth tests.
- New endpoint? Clean up related code.
- Deploying service? Fix deploy scripts.

**Why:** Pure refactor sprints lose business support. Bundled improvements don't.

### When to Do Big Rewrites

Almost never. But consider when:
- Old system literally can't support new requirements
- Cost of ongoing maintenance exceeds rewrite
- Team has rewrite experience (rare)

**Reality check:** Rewrites take 2-3x estimated time, and you're maintaining both systems during.

## Preventing Debt

| Practice | Impact |
|----------|--------|
| Code review | Catches shortcuts before merge |
| Definition of done | Tests, docs included |
| Tech debt budget | Planned capacity |
| Architecture reviews | Catches structural issues early |
| Retrospectives | Team identifies pain points |

## Communicating Debt to Business

Don't say: "We have technical debt"
Say: "This will slow feature delivery by 30% unless we invest 2 sprints"

**Frame as:**
- Velocity impact
- Risk (outages, security)
- Opportunity cost
- Concrete investment with concrete return

### hiring.md

# Team Building and Hiring

## Hiring Philosophy

- **Slope over intercept** — Growth potential matters more than current skill (especially junior)
- **Culture add, not just fit** — Diverse perspectives strengthen teams
- **Multipliers over heroes** — Senior engineers who make others better
- **Reference checks matter** — Skills are visible in interviews, collaboration isn't

## Engineering Ladder

| Level | Scope | Expectation |
|-------|-------|-------------|
| Junior | Tasks | Ships with guidance |
| Mid | Features | Ships independently |
| Senior | Projects | Leads technical work |
| Staff | Domain | Shapes technical direction |
| Principal | Organization | Influences company strategy |

## Interview Process

### Structure
1. **Recruiter screen** — Logistics, compensation, basics
2. **Technical screen** — Coding or system design (1 hour)
3. **Onsite/virtual panel** — Coding, design, behavioral (4-5 hours)
4. **Reference calls** — Before or after offer
5. **Hiring committee** — Calibrated decision

### What to Evaluate

| Signal | Method |
|--------|--------|
| Problem solving | Live coding, take-home |
| System design | Whiteboard, case study |
| Collaboration | Pair programming, behavioral |
| Communication | Explain past work |
| Culture alignment | Values questions |

### Red Flags
- Can't explain failures or what they learned
- Blames others for project problems
- Overvalues individual vs team contribution
- Doesn't ask questions about the company
- Dismissive of other approaches

## Team Structure

### Squad Model
- 5-8 engineers per squad
- Clear ownership (service, feature area)
- Embedded PM and designer when possible
- Minimize cross-team dependencies

### Conway's Law
> Organizations design systems that mirror their communication structure.

**Implication:** Design org structure intentionally — it will become your architecture.

## Scaling Engineering Org

| Team Size | Structure | Key Hire |
|-----------|-----------|----------|
| 1-5 | Flat, everyone reports to CTO | First senior engineer |
| 5-15 | Tech lead model | Engineering manager |
| 15-30 | Multiple squads | Second EM, staff engineer |
| 30-50 | Engineering directors | Director of Engineering |
| 50+ | VP Engineering | Consider separate CTO/VPE |

## Retention

- Career growth visible and real
- Compensation competitive (re-level annually)
- Work-life balance respected
- Technical challenges exist
- Voice in decisions
- On-call sustainable

### operations.md

# Engineering Operations

## DORA Metrics

Track these four metrics for engineering health:

| Metric | Elite | High | Medium | Low |
|--------|-------|------|--------|-----|
| Deployment frequency | Multiple/day | Weekly | Monthly | < Monthly |
| Lead time for changes | < 1 hour | < 1 week | < 1 month | > 1 month |
| Change failure rate | < 5% | < 10% | < 15% | > 15% |
| Time to restore | < 1 hour | < 1 day | < 1 week | > 1 week |

**Goal:** Move up the scale incrementally.

## On-Call

### Principles
- Sustainable rotations (no burnout)
- Clear escalation paths
- Runbooks for common issues
- Compensation for off-hours work
- Blameless culture

### Structure

| Team Size | Rotation |
|-----------|----------|
| 1-3 | Informal, shared responsibility |
| 4-8 | Weekly rotation |
| 8+ | Multiple rotations by service |

### Incident Response

1. **Detect** — Alerts fire
2. **Respond** — On-call acknowledges
3. **Mitigate** — Stop the bleeding
4. **Resolve** — Fix the root cause
5. **Review** — Blameless postmortem

## Postmortems

### Template

```markdown
# Incident: [Title]
Date: [Date]
Duration: [Time]
Impact: [What users experienced]

## Timeline
- HH:MM — Event happened
- HH:MM — Alert fired
- HH:MM — Action taken

## Root Cause
[What actually caused this]

## Contributing Factors
[What made it worse or delayed response]

## Action Items
- [ ] [Specific fix with owner and due date]

## Lessons Learned
[What did we learn?]
```

### Rules
- Written within 48 hours
- Blameless (focus on systems, not people)
- Action items tracked to completion
- Shared widely

## Development Workflow

### Git Workflow
- Trunk-based for small teams
- Feature branches for larger teams
- Short-lived branches (< 1 week)
- CI required before merge

### Code Review

| Reviewer Focus | Author Responsibility |
|----------------|----------------------|
| Correctness | Small, focused PRs |
| Readability | Clear descriptions |
| Tests | Self-reviewed first |
| Architecture fit | Responsive to feedback |

**Review time target:** < 24 hours

## Release Process

| Stage | Purpose |
|-------|---------|
| CI | Tests pass, builds work |
| Staging | Integration testing |
| Canary | Small production traffic |
| Production | Full rollout |
| Monitor | Watch metrics post-deploy |

### Feature Flags

Use flags to:
- Decouple deploy from release
- Gradual rollout
- Quick rollback
- A/B testing

## Security Basics

- Dependencies scanned automatically
- Secrets never in code
- Least privilege access
- Regular access reviews
- Security training for engineers
- Incident response plan exists


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cto",
  "displayName": "CTO / Chief Technology Officer",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771526077145,
    "commit": "https://github.com/openclaw/skills/commit/9b5f05b831d8b80946dae1d18830b68f4d00eee7"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770991523727,
      "commit": "https://github.com/openclaw/skills/commit/0baf6de3281680536cca1dc7163ca05486d55c49"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770672217929,
      "commit": "https://github.com/openclaw/skills/commit/a35f63233fa7481641b0d47ffd314a2bd5d77254"
    }
  ]
}
```

