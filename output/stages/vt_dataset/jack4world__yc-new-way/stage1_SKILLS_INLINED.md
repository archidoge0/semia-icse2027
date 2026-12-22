---
name: yc-new-way
description: Apply Y Combinator’s “New Way to Build a Startup” playbook to ship fast, validate with real distribution, and iterate using data. Use when the user asks to follow “New Way”, design a 7-day startup sprint, pick a narrow wedge, build a lightweight MVP/SEO site/newsletter, set up experiments, or turn a vague idea into a testable plan with metrics, launch checklist, and weekly iteration loop.
---

# YC “New Way” (ship → distribute → learn)

## Goal
Turn an idea into **a running distribution loop** fast (days, not weeks), using the smallest product that can **measure real demand**.

## Workflow (default)
### 0) Clarify the bet (2 minutes)
Fill this sentence:
- **For [who]** with **[pain]**, we offer **[promise]** via **[channel]**, and we’ll know it works when **[metric]** hits **[threshold]**.

If missing, use `references/experiment-brief.md`.

### 1) Pick a narrow wedge
Prefer wedges that are:
- High intent (people already searching/buying)
- Clear objects (SKUs, listings, templates)
- Easy to prove with evidence (links, screenshots, timestamps)

Output:
- 1 primary wedge + 1 backup wedge
- 3 user stories

### 2) Choose one distribution channel first
Pick exactly one:
- **SEO** (content library + internal links)
- **Newsletter** (weekly digest)
- **Community** (Reddit/Discord/forums) where posting is allowed

Do **not** build more channels until one shows signal.

### 3) Ship the smallest MVP that measures
Default MVPs:
- SEO site: 10 pages (2 money pages + 8 support pages)
- Newsletter: 1 issue + signup + archive
- Tool page: 1 calculator/checklist with email capture

Include:
- Clear CTA
- Analytics
- Evidence links (avoid “AI says”)

Use `references/landing-page-checklist.md` and `references/seo-10-page-plan.md`.

### 4) Instrumentation & decision rules
Track only the fewest metrics:
- **Traffic → CTA CTR → Outbound clicks → (optional) purchases**
- Time to publish / pages per week (throughput)

Define stop/iterate rules:
- If CTR is low → fix promise/copy
- If CTR is high but no conversions → fix offer/price/trust
- If no traffic after 7 days → distribution problem (not product)

Use `references/weekly-loop.md`.

### 5) Weekly iteration loop
Every week:
1) Double down on 1 thing that worked
2) Kill 1 thing that didn’t
3) Add 1 new experiment

Keep a changelog; avoid rebuilding.

## Output templates (use these verbatim)
- Experiment brief: `references/experiment-brief.md`
- Landing page checklist: `references/landing-page-checklist.md`
- SEO 10-page plan: `references/seo-10-page-plan.md`
- Weekly loop: `references/weekly-loop.md`

## Guardrails
- **Distribution before system**: don’t over-automate until there’s signal.
- **Evidence-first**: recommendations must cite sources.
- **Narrow first**: one wedge, one channel, one metric.
- **Legal/ToS**: prefer public sources / allowed APIs; avoid bypassing logins or CAPTCHAs.

## [Additional Markdown]

### references/experiment-brief.md

# Experiment Brief (copy/paste)

## Hypothesis
If we offer **[promise]** to **[audience]** via **[channel]**, then **[metric]** will reach **[threshold]** within **[timebox]**.

## Audience
- Who:
- Where they already are (specific sites/feeds/search terms):

## Pain & proof
- Pain statement:
- Existing behaviors (what they do today):
- Proof we can cite (links, screenshots, timestamps):

## Offer
- What we ship in 24–72h:
- Why it’s better/different:
- CTA (one):

## Distribution (pick one)
- SEO | Newsletter | Community | Paid
- Concrete actions (5 bullets max):

## Instrumentation
- Events to track:
- Dashboard URL:

## Decision rule (no vibes)
- Green (double down):
- Yellow (iterate):
- Red (kill/pivot):

## Next 3 experiments
1)
2)
3)

### references/landing-page-checklist.md

# Landing Page Checklist (minimal, conversion-first)

## Above the fold
- [ ] One-sentence promise: **what + for who + outcome**
- [ ] One primary CTA (button)
- [ ] Social proof / credibility (even small: source links, logos, numbers)

## Trust
- [ ] Clear disclosure (affiliate/ads) if applicable
- [ ] Contact/about page or footer identity
- [ ] Evidence links (sources) for claims

## Offer clarity
- [ ] What’s included / what’s not
- [ ] Who it’s for / not for
- [ ] FAQ: 5 questions max

## Measurement
- [ ] Pageview + CTA click tracking
- [ ] Outbound click tracking
- [ ] Optional: email capture tracking

## Speed
- [ ] Loads fast on mobile
- [ ] No heavy JS unless needed

### references/seo-10-page-plan.md

# SEO 10-Page Plan (ship in 2–3 days)

## Page types
1) Money pages (2)
- Model/Category pages with intent (e.g., “Ultra 1 二手价格/避坑”)

2) Decision pages (3)
- Comparisons (“A vs B 怎么选”)
- Buy-new vs used threshold page

3) Utility pages (5)
- Checklists (“10分钟验机清单”)
- Scam/avoid pages
- Glossary (“官换/监管机/资源机”)

## Content rules
- Evidence-first: cite sources, link out.
- Fixed layout: TL;DR box → price/criteria → checklist → alternatives.
- Internal links: every page links to 2 money pages.

## Minimal tech
- Any static site/CMS is fine.
- Generate pages from a simple JSON/Markdown repo later.

### references/weekly-loop.md

# Weekly Loop (New Way)

## Metrics snapshot (copy/paste)
- Visitors:
- CTA CTR:
- Outbound clicks:
- Conversions (if available):
- Content throughput (pages/week):

## What worked (1 thing)
- 

## What didn’t (1 thing)
- 

## One change for next week
- 

## One new experiment
- Hypothesis:
- Ship by:
- Success threshold:

## Kill list
- Things we stop doing:


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jack4world",
  "slug": "yc-new-way",
  "displayName": "YC New Way",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771820386018,
    "commit": "https://github.com/openclaw/skills/commit/5ab0e23b16173fc4a9bff5ddc583ccc3d46c351d"
  },
  "history": []
}
```

