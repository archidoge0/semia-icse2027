---
name: Freelance
slug: freelance
description: Navigate freelance platforms as worker or client with proposals, pricing, vetting, and legal compliance.
---

## Platform Selection

| Goal | Best Platform | Why |
|------|---------------|-----|
| Long-term contracts | Upwork | Escrow, hourly tracking |
| Quick productized gigs | Fiverr | SEO-driven discovery |
| Budget projects | Freelancer.com | Lower fees, contests |
| Premium talent | Toptal | Vetted top 3% |

## Winning Proposals (Upwork/Freelancer)

Structure: Hook → Plan → Proof → CTA (150-250 words)

```
Two things stood out: [specific_1] and [specific_2].

My approach:
• [Step 1 with acceptance criteria]
• [Step 2 with deliverable]  
• [Step 3 with timeline]

Recently, I [achievement] for [client type], resulting in [metric]. Sample: [link]

Phase 1: [deliverables] by [date] — [price]. Quick call to align?
```

Never: generic intros, vague timelines, no samples, underbidding drastically.

## Client Red Flags

Reject immediately:
- Unverified payment + no hire history
- "Work for exposure/equity only"
- Requests to move off-platform before contract
- Asks for free test work upfront
- Unrealistic pay claims

## Pricing Strategy

- New (0-3 months): 15-20% below market, focus on reviews
- Established (3-12 months): Market rate, raise 10% every 3-5 projects
- Expert (12+ months): Premium pricing, selective projects

Formula: `(Target Annual ÷ 1500 billable hours) × 1.25 = minimum hourly`

## AI Disclosure Requirements

**EU (AI Act):** Mandatory disclosure of AI-generated content to clients.
**US:** No federal mandate, but FTC prohibits deceptive AI claims.
**All platforms:** ToS prohibit full automation — human must review/approve all proposals and deliverables.

For platform-specific details, see `platforms.md`.
For legal deep-dive, see `legal.md`.

## [Additional Markdown]

### legal.md

# Legal Considerations for AI-Assisted Freelancing

## Terms of Service Risk

| Platform | Risk Level | Key Prohibition |
|----------|------------|-----------------|
| Upwork | HIGH | Full automation, must have human-in-loop |
| Fiverr | HIGH | AI-generated profiles, deepfakes, fake engagement |
| Toptal | HIGH | No impersonation, no automated scraping |
| Freelancer | HIGH | Accounts must represent real individuals |

**Consequences:** Warning → Restriction → Suspension → Permanent Ban → Legal action

---

## Disclosure Requirements

### EU (AI Act - Article 50)
**Mandatory** disclosure when:
- Users interact with AI system
- AI-generated content published publicly
- Deepfakes or manipulated content involved

Penalties: Up to €35M or 7% global turnover.

### US
- No federal disclosure law
- FTC: Deceptive AI claims = consumer protection violation
- State laws vary (CA, IL have specific requirements)

### UK
- No specific AI disclosure law
- Consumer protection and advertising standards apply

---

## Liability Chain

```
AI Provider → Deployer (You) → Client → Third Parties
```

**You are responsible for AI output.** No "I didn't review it" defense.

### Key Cases
- **Air Canada (2024):** Company liable for chatbot misrepresentation
- **DoNotPay (2024):** FTC enforced for overpromising AI capabilities
- **Workday (2024):** AI tools can create liability even when working as intended

---

## Copyright Status

### US
- Pure AI-generated work: NOT copyrightable (public domain)
- AI-assisted with substantial human editing: Potentially copyrightable
- The more human creative input, the stronger the claim

### EU
- Similar human authorship requirement
- AI as "tool" — human author still required

### UK
- Most favorable: "Computer-generated works" can be copyrighted
- Author = person who made arrangements for creation

**Work-for-hire problem:** If AI work isn't copyrightable, there's nothing to transfer to client.

---

## Fraud Boundary

**Legitimate:** AI as acknowledged tool, disclosed, human reviewed
**Problematic:** AI does most work, undisclosed
**Fraud:** AI impersonates human identity, fake credentials

Red flags:
- Fake portfolio pieces with AI
- AI-generated reviews/testimonials
- Promising human services, delivering pure AI
- Using client data for AI training without consent

---

## Contract Law

AI can form contracts on your behalf under UETA/ESIGN:
- You're bound by AI actions within authorized scope
- Deploy AI = authorize it to act for you

Platform ToS = contract. Violating ToS with AI = breach.

---

## Recommendations

1. **Human-in-loop:** Always review AI output before delivery
2. **Disclose:** Default to transparency about AI assistance
3. **Document:** Keep records of workflow and human contributions
4. **Insurance:** Ensure coverage includes AI-assisted work
5. **EU clients:** Always disclose AI-generated components

### platforms.md

# Freelance Platforms Reference

## Upwork

### Connects
- 2-16 per proposal depending on job tier
- Free: 10/month, Plus ($14.99): 80/month
- Boosted proposals: auction for top 3-4 positions

### Job Scoring (60-Second Triage)
Score 0-5 on: Fit, Scope, Value, Client
- P1 (17-20): Bid now, consider boost
- P2 (14-16): Bid today
- P3 (≤13): Skip, conserve Connects

### Key Metrics
| Metric | Target |
|--------|--------|
| Reply rate | >20% |
| Win rate | >10% |
| JSS (Job Success Score) | >90% |

### Profile Must-Haves
- Professional headshot (30% higher response)
- Keyword-rich title with niche
- 300-500 word summary: what you do, who you help, results with numbers
- 4-6 portfolio pieces with context

---

## Fiverr

### Gig SEO Factors
1. Keyword in title, description, tags, URL slug
2. Click-through rate (thumbnail quality)
3. Conversion rate
4. Response time (<1 hour ideal)

### Level System
| Level | Requirements |
|-------|--------------|
| Level 1 | 60 days + 10 orders + $400 + 4.7 rating |
| Level 2 | 120 days + 50 orders + $2000 + 4.7 rating |
| Top Rated | 180 days + $20K + invitation |

### 3-Tier Pricing
- Basic: Entry point (minimal deliverable)
- Standard: Your real price (full service)
- Premium: White-glove (1.5-2.5× Standard)

**Critical:** URL slug cannot change after first save.

---

## Freelancer.com

### Bid Allowances
- Free: 8/month
- Plus ($4.95): 50/month
- Professional ($24.95): 100/month

### Contests vs Projects
- Projects: Traditional bidding, milestones
- Contests: Spec work, only enter guaranteed/sealed

---

## Toptal

### Screening (3% acceptance)
5 stages: Language → Skills Test → Live Screening → Test Project → Ongoing

### Economics
- No bidding — clients matched to you
- Set your own rate ($100-250+/hr typical)
- Premium clients only

---

## Platform-Specific Automation Rules

**All platforms prohibit:**
- Auto-submitting proposals at scale
- Mass messaging / auto-responses
- Account sharing or impersonation
- Scraping data
- Bypassing rate limits or captchas

**Allowed:** AI-assisted drafting with human review and manual send.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "freelance",
  "displayName": "Freelance",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770921025431,
    "commit": "https://github.com/openclaw/skills/commit/e19630ecdf970a465cf4318367b42b00b809f94e"
  },
  "history": []
}
```

