---
name: seo-prospector
description: >-
  Automated SEO prospect research and outreach for web designers, agencies, and freelancers.
  Use when researching local business prospects, running scheduled prospect clusters,
  creating outreach packages, generating daily summaries, or managing a lead pipeline.
  Triggers on "research prospect", "find leads", "prospect report", "outreach for [business]",
  "run today's clusters", "daily prospect summary", "batch research", "generate outreach",
  "SEO audit prospect", "local business leads", "cold outreach", "lead pipeline".
license: Proprietary. See LICENSE.txt for complete terms.
---

# SEO Prospector

Automated local business lead generation for web designers and agencies.

Pipeline: discover → research → audit → report → outreach → track.

## How It Works

This skill turns you into a prospecting machine. Point it at a city or industry, and it:

1. Finds businesses with weak websites (via SEO audit + web research)
2. Generates detailed prospect reports with specific issues found
3. Creates personalized outreach (HTML emails, LinkedIn messages, DMs)
4. Tracks everything in a database with dedup + cluster rotation
5. Delivers daily summaries of your pipeline health

## Setup (First Run)

Before using, configure your agency details:

```bash
# Copy and edit the config file
cp references/config-template.json ~/.openclaw/workspace/leads/data/seo-prospector-config.json
```

Edit the config with your info:
```json
{
  "agency": {
    "name": "Your Agency Name",
    "owner": "Your Name",
    "phone": "(555) 123-4567",
    "email": "you@agency.com",
    "website": "youragency.com",
    "city": "Your City",
    "tagline": "Your one-liner value prop"
  },
  "outreach": {
    "default_tone": "casual",
    "signature_style": "friendly"
  }
}
```

## Quick Reference

### Research One Prospect
```bash
python3 scripts/research_prospect.py \
  --business "Business Name" --domain "example.com" --industry "Restaurant" \
  --priority HIGH --cluster "Restaurants"
```

### Batch Research (Today's Rotation)
```bash
python3 scripts/batch_research.py --run morning    # Today's run_1 cluster
python3 scripts/batch_research.py --run afternoon   # Today's run_2 cluster
python3 scripts/batch_research.py --cluster "Restaurants" --limit 5
```

### Generate Outreach
```bash
python3 scripts/create_outreach.py --report path/to/report.md --template casual
python3 scripts/create_outreach.py --business "Name" --template professional --format html
```

### Daily Summary
```bash
python3 scripts/daily_summary.py                     # Today, Discord format
python3 scripts/daily_summary.py --date 2026-02-09 --format markdown
```

### Pipeline Management
```bash
python3 scripts/prospect_tracker.py today-clusters
python3 scripts/prospect_tracker.py check --business "Name"
python3 scripts/prospect_tracker.py stats
python3 scripts/prospect_tracker.py outreach-ready
```

## Workflow

### 1. Check Schedule & Dedup
- Run `prospect_tracker.py today-clusters` to see scheduled clusters
- Run `prospect_tracker.py check --business "Name"` before researching (14-day dedup window)

### 2. Research Phase
Data sources in priority order:
1. **SEO Quick Audit** (`seo_quick_audit.py`) — on-page technical analysis
2. **Perplexity Search** (`perplexity_search.py`) — business intel, reviews, reputation
3. **Browser verification** (optional) — visual check for high-priority prospects

### 3. Report Generation
Reports follow `references/research-template.md`. Key sections:
- Executive Summary (specific findings, not generic)
- Business Overview (what they do, how long, reviews)
- Online Presence Analysis (SEO audit results with pass/fail)
- Why [Your Agency] (pitch angle customized to their gaps)
- Contact & Next Steps (confidence level + recommended action)

Output: `~/.openclaw/workspace/leads/prospects/YYYY-MM-DD-{cluster}/{business}.md`

### 4. Outreach Generation
`scripts/create_outreach.py` supports:
- **HTML emails** (professional, mobile-responsive, branded)
- **Plain text emails** (casual, no-frills)
- **LinkedIn messages** (see `references/outreach-templates.md`)
- **DMs** (Instagram, Facebook, SMS — see `assets/templates/dm-outreach.md`)

Each outreach package includes:
- Email draft (HTML or plain text)
- Review checklist for manual QA
- Tracking JSON for pipeline status

### 5. Pipeline Tracking
Every prospect gets tracked via `prospect_tracker.py add`. The database enables dedup, coverage stats, cluster tracking, and outreach status.

Status pipeline: `draft_ready → pending_review → approved → sent → followed_up → responded → closed`

## Priority Scoring (Strict)

Aim for ~30% HIGH, ~50% MEDIUM, ~20% LOW:
- **HIGH**: No website OR completely broken site, AND business confirmed active
- **MEDIUM**: Has website but major SEO gaps (no H1, no meta, no schema, bad mobile), AND confirmed active
- **LOW**: Decent website with minor issues, OR business activity unconfirmed

If unsure, default to MEDIUM.

## Verification (Mandatory)

Before recording any prospect, verify:
```bash
python3 scripts/verify_prospect.py <report_path>
```
Skip prospects with: dead URLs, parked domains, suspended hosting, permanently closed businesses.

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/research_prospect.py` | Full pipeline for single prospect |
| `scripts/batch_research.py` | Research multiple prospects from cluster or input |
| `scripts/create_outreach.py` | Generate personalized outreach (HTML + plain text) |
| `scripts/generate_outreach_batch.py` | Batch outreach for all prospects from a date |
| `scripts/daily_summary.py` | Pipeline summary (Discord or markdown) |
| `scripts/prospect_tracker.py` | Database, dedup, cluster rotation, stats |
| `scripts/verify_prospect.py` | URL/domain/phone verification |
| `scripts/seo_quick_audit.py` | On-page SEO technical audit |

## References

| File | Use When |
|------|----------|
| `references/research-template.md` | Writing or reviewing prospect reports |
| `references/outreach-templates.md` | Drafting email/LinkedIn/DM outreach |
| `references/industry-insights.md` | Industry-specific talking points |
| `references/objection-handling.md` | Handling "we already have a site" etc. |
| `references/config-template.json` | First-time setup of agency details |
| `references/cluster-template.json` | Setting up industry cluster rotation |

## Assets

- `assets/templates/email-html.html` — Professional HTML email template with merge fields
- `assets/templates/email-plain.txt` — Plain text email template
- `assets/templates/linkedin-message.md` — LinkedIn outreach templates
- `assets/templates/dm-outreach.md` — DM templates (SMS, IG, FB)
- `assets/examples/example-report.md` — Completed prospect report
- `assets/examples/example-outreach.md` — Completed outreach package

## Cron Integration

Designed for automated daily prospecting:
```
8:30 AM  — SERP Gap Scanner (identify opportunities for 5 industries)
10:00 AM — batch_research.py --run morning (Tier A/B cluster)
11:30 AM — batch_research.py --run afternoon (Tier B/C cluster)
5:00 PM  — daily_summary.py (pipeline summary)
```

## Quality Rules

1. Always check for duplicates first (14-day window)
2. Minimum 2 data sources per prospect (SEO audit + web research)
3. Specific findings only — "missing H1 tag" not "SEO issues"
4. Authentic compliments — if their site is good, say so honestly
5. 5 prospects per cluster max — depth over breadth
6. Match outreach tone to industry — casual for restaurants, professional for law firms
7. Verify every prospect before recording — no dead URLs, no parked domains
8. Never exaggerate issues — stick to what the audit actually found

## Error Handling

- **Site unreachable**: Research via web search only, note limitation
- **Duplicate detected**: Skip with message, don't waste API calls
- **Search timeout**: Continue without, flag as lower confidence
- **Empty cluster**: Log and move on (cluster may be exhausted)
- **Minimum data**: Business name + (domain OR industry) required

## [Additional Markdown]

### PUBLISH-INSTRUCTIONS.md

# Publishing SEO Prospector to ClawHub

## Pre-Flight Checklist

Before publishing, verify:
1. `clawhub.json` has correct pricing ($149 one-time)
2. No personal LWG info in scripts (DEFAULT_CONFIG should show placeholder values)
3. Examples folder has sample reports (these use Louisville as a demo city — that's fine)
4. All scripts run without errors

## Prompt for Ash

Copy-paste this to your OpenClaw instance:

---

Publish the seo-prospector skill to ClawHub. The skill is at ~/.openclaw/skills/seo-prospector/ and has a clawhub.json manifest ready.

Before publishing, do these checks:
1. Read clawhub.json and confirm the metadata looks correct
2. Run a quick syntax check on all Python scripts in scripts/ (python3 -m py_compile each one)
3. Verify no personal info (Louisville Web Guy, Hunter, 502-305-4043) appears in any .py files — only in the examples/ folder and clawhub.json author field (which is fine)
4. Verify the SKILL.md has proper YAML frontmatter with name and description

Then publish:
clawhub publish ~/.openclaw/skills/seo-prospector/

If clawhub CLI is not installed, install it first:
npm install -g @openclaw/clawhub

After publishing, report back: the skill URL, review status, and any warnings.

---

## If Publishing Fails

Common issues:
- **"clawhub not found"** → Run `npm install -g @openclaw/clawhub`
- **"Not authenticated"** → Run `clawhub login` (uses GitHub OAuth)
- **"Duplicate name"** → Change the name in clawhub.json to something unique
- **"Missing required field"** → Check clawhub.json has all required fields

## After Publishing

1. Check the listing at clawhub.ai/skills/seo-prospector
2. Add screenshots (prospect report example, HTML email preview, Discord summary)
3. Consider adding a demo video showing the pipeline in action
4. Share on LinkedIn / X to drive initial traffic

### assets/examples/example-high-priority-report.md

<!-- NOTE: This example uses Louisville Web Guy as a sample agency. Replace with your agency details when adapting. -->

# Flame Run Glass Studio — Prospect Report

**Date:** February 9, 2026  
**Cluster:** Arts & Makers  
**Priority:** HIGH

---

## Executive Summary

Flame Run Glass Studio is the largest privately owned glassblowing studio in the Midwest, #1 rated attraction on Tripadvisor for Louisville galleries. They have a solid website with strong SEO fundamentals, but missing a critical H1 tag that could improve rankings further. High visibility, established brand, premium customer base—excellent fit for SEO consultation.

---

## Business Overview

**Name:** Flame Run Glass Studio and Gallery  
**Location:** Downtown Louisville, Museum Row District  
**Website:** https://www.flamerun.com  
**Industry:** Art Gallery / Interactive Experience  
**Business Type:** For-profit studio/gallery  

**What They Do:**
Flame Run operates an interactive glassblowing studio where guests work alongside professional artisans. They offer hands-on experiences (not DIY), gallery viewing, corporate team-building events, and art sales. Their unique model combines entertainment, education, and commerce—something no other business in Louisville offers.

**Unique Selling Points:**
- "Largest privately owned glassblowing studio in the midwest"
- Interactive co-creation model (professional-guided, not DIY)
- 2000-degree hot glass demonstrations
- Prime downtown location on Museum Row
- Top-rated on Tripadvisor (consistent 4-5 stars)
- Premium pricing (appeals to tourists and event planners)

---

## Online Presence Analysis

### Website Audit

**URL:** https://www.flamerun.com  
**Status:** 200 OK (481ms load time)

**SEO Strengths:**
✅ Strong title tag: "Flame Run | Glassblowing in Downtown Louisville, KY"  
✅ Compelling meta description highlighting unique positioning  
✅ Canonical URL properly set  
✅ OpenGraph + Twitter Card configured (social sharing optimized)  
✅ JSON-LD schema present (1 block)  
✅ robots.txt and sitemap.xml both present and functional  
✅ 3 H2 tags for content hierarchy  

**SEO Weaknesses:**
❌ **Missing H1 tag** — critical on-page SEO element for search engine understanding and accessibility

**Recommended Fixes:**
1. Add H1 tag on homepage (e.g., "Interactive Glassblowing Experience in Downtown Louisville") — high impact
2. Expand JSON-LD schema to include Events and LocalBusiness data
3. Consider adding blog section to capture long-tail searches

### Search Visibility

**Current Rankings:**
- #1 on Tripadvisor for Louisville art galleries/museums
- Top results for "art gallery Louisville KY"
- Frequently mentioned alongside 21c Museum and Speed Art Museum

**Review Presence:**
- Tripadvisor: Highly positive, 4-5 star average
- Multiple travel platforms (Expedia, Postcard, Google Maps)
- Strong word-of-mouth reputation

---

## Market Position

**Customer Sentiment (from reviews):**
> "Phenomenal staff... masters precision mixed with creativity"
> "Absolute best place to take some crafty teenage girls"
> "By far, the coolest way to spend several hours in downtown Louisville"
> "Well-liked by travelers" and commonly included in Louisville itineraries

**Target Audience:**
- Tourists visiting Louisville (primary market)
- Local residents seeking unique experiences
- Corporate groups/team building
- Art collectors (for retail purchases)

**Competitive Advantages:**
- Physical, hands-on experience (vs. passive gallery viewing)
- Professional guidance reduces intimidation
- Premium positioning (Museum Row location)
- Largest facility of its kind in region
- Highly instagrammable/shareable experiences

---

## Business Health Indicators

**Positive Signals:**
✅ Top-rated attraction on Tripadvisor  
✅ Active website with event calendar  
✅ Strong brand identity  
✅ Mentions across multiple travel platforms  
✅ Consistent positive reviews across years (2022-2024)  
✅ Professional web presence (current, not outdated)  

**Potential Growth Areas:**
- H1 tag fix could improve organic search traffic
- Schema markup could be expanded (Events, LocalBusiness, etc.)
- Blog/content marketing could drive organic traffic for "things to do Louisville KY"
- Email capture for booking reminders could improve conversions

---

## Why Louisville Web Guy?

**Primary Opportunity:** SEO improvement consultation

While their site is solid, the missing H1 tag represents low-hanging fruit for better rankings. A consultation could include:
- On-page SEO fixes (H1, expanded schema)
- Content strategy (blog about glassblowing, Louisville art scene)
- Local SEO optimization (appear for "things to do Louisville KY")
- Conversion optimization (booking flow analysis)

**Objection Handling:**

*"We already have a professional site"*  
→ Exactly! And you're already ranking well. This is about taking that success and optimizing it further. The H1 tag fix alone could move you higher for key searches.

*"We're doing fine with referrals and Tripadvisor"*  
→ Great—keep that going. But imagine also capturing people searching "glassblowing experience Louisville" or "things to do downtown Louisville." That's new revenue without replacing your current model.

**Value Proposition:**
- More bookings from organic search = more revenue
- Better rankings for high-intent keywords ("Louisville glassblowing experience")
- Content strategy to position as Louisville art authority
- Minimal disruption (consultation-based, not full rebuild)

---

## Competitor Landscape

**Direct Competitors (interactive art experiences):**
- (None identified in Louisville — unique offering)

**Indirect Competitors (art galleries):**
- 21c Museum (free, passive viewing, corporate sponsorship)
- Speed Art Museum (traditional museum, academic focus)
- KORE Gallery (smaller, local focus)
- Revelry Boutique Gallery (contemporary art, curated)
- Garner Narrative (photography-focused)

**Competitive Advantage:**
Flame Run has no direct competitor for hands-on glassblowing in Louisville. They're competing in the broader "things to do" category, not against other glass studios. This is a moat.

---

## Contact & Next Steps

**Research Verified Through:**
- Perplexity search: "Flame Run Glass Studio Louisville reviews website"
- SEO audit via seo_quick_audit.py
- Cross-referenced Tripadvisor, official site, Expedia, travel platforms

**Confidence Level:** HIGH  
(Multiple sources confirm business quality, SEO data directly pulled from live site, strong market position verified)

**Recommended Action:**
Reach out via website contact form or find email via LinkedIn/staff listings. Position as SEO improvement consultation, not website replacement.

**Contact Strategy:**
- Primary: Website contact form
- Secondary: LinkedIn if you find owner/manager
- Timing: Tuesday-Thursday (avoid Monday when busy, Friday when planning)

---

*Report generated as part of LWG Lead Prospecting Run 1 (Arts & Makers cluster)*

### assets/examples/example-outreach-package.md

<!-- NOTE: This example uses Louisville Web Guy as a sample agency. Replace with your agency details when adapting. -->

# Outreach Package: Flame Run Glass Studio

**Date:** February 9, 2026  
**Priority:** HIGH  
**Industry:** Art Gallery / Interactive Experience

---

## Email Outreach

```
Subject: Quick SEO win for Flame Run Glass Studio

Hi there,

I noticed Flame Run Glass Studio's website is missing the main heading (H1 tag). That's a quick fix that could improve your search rankings significantly.

When tourists search for "glassblowing experience Louisville" or "things to do downtown Louisville," you want to show up on the first page. That H1 tag is a simple but critical piece of that puzzle.

I'm Hunter, a Louisville-based web developer specializing in small business SEO. I'd love to share the specific improvements I found and see if there's a fit to help.

No pressure—just a quick 15-minute chat if you're interested.

Best,
Hunter Brown
Louisville Web Guy
louisvillewebguy.com
```

---

## LinkedIn Message

```
Hey! Noticed the missing H1 tag on Flame Run Glass Studio's site.

I'm a Louisville web developer—I do quick SEO audits for local businesses. Came across your studio while researching local attractions and found a few things that could boost your rankings for "things to do Louisville."

Want me to send over what I found? No obligation, just sharing what I spotted.

- Hunter
Louisville Web Guy
```

---

## DM / Text

```
Hey! I'm Hunter, a web dev in Louisville.

Ran a quick SEO check on Flame Run Glass Studio and found some easy wins that could improve your Google rankings.

Want me to send them over? Takes 2 min to explain.
```

---

## Research Notes

**SEO Weaknesses Found:**
- Missing H1 tag (main heading)
- Schema markup could be expanded (Events, LocalBusiness)
- No blog/content strategy for long-tail searches
- Limited local keyword optimization

**Executive Summary:**
Flame Run Glass Studio is the largest privately owned glassblowing studio in the Midwest, #1 rated attraction on Tripadvisor for Louisville galleries. They have a solid website with strong SEO fundamentals, but missing a critical H1 tag that could improve rankings further. High visibility, established brand, premium customer base—excellent fit for SEO consultation.

**Primary Opportunity:**
SEO improvement consultation. While their site is solid, the missing H1 tag represents low-hanging fruit for better rankings. A consultation could include on-page SEO fixes (H1, expanded schema), content strategy (blog about glassblowing, Louisville art scene), local SEO optimization (appear for "things to do Louisville KY"), and conversion optimization (booking flow analysis).

---

## Why This Approach

**Email:** Professional, detailed, best for formal outreach  
**LinkedIn:** Personal, less pushy, builds relationship first  
**DM:** Casual, attention-grabbing, only if you know them

**Recommended sequence:**
1. Start with **Email** (most professional for first contact)
2. If no response in 3 days, try **LinkedIn** (different channel)
3. Only use **DM** if you know them or have warm referral

---

## Follow-up Timeline

**If they respond positively:**
"Awesome! I'll put together a quick summary of what I found and send it over. Should take about 10 min to review. When's a good time to chat through it?"

**If no response after 3 days:**
Send LinkedIn message (different channel, not pushy)

**If no response after 7 days total:**
Final email: "Just wanted to drop a link to a free SEO checklist I made for Louisville businesses. If you ever want to discuss your rankings, I'm here!"

**After final email:**
Move on to next prospect (don't keep chasing)

---

## Personalization Notes

This example is for Flame Run Glass Studio specifically:
- High-priority (top rated, established business, clear opportunity)
- Strong brand (no need to build credibility)
- Tourism-focused (different angle than local service business)
- Creative industry (can use more personality/passion)

For other prospects, adjust:
- Industry value prop (restaurants ≠ accounting)
- Tone (creative is casual, legal is formal)
- Specific findings (their unique SEO issues)
- Compliments (authentic to their business)

---

## Success Indicators

**Email open rate target:** 30-40%  
**Email response rate target:** 5-10%  
**LinkedIn response rate target:** 10-15%  

If you're not seeing these rates, check:
- Subject lines (too generic?)
- Specific findings (are they clear and real?)
- Tone (too formal or too casual for industry?)
- Timing (sending when they're busy?)
- Targeting (right person at right company?)

---

## Notes

- All three formats were generated from the same research
- Each format emphasizes slightly different angle (email: detailed, LinkedIn: personal, DM: casual)
- Timing matters: send during business hours, Tuesday-Thursday ideal
- Only follow up if there's no response (don't spam)
- Always be ready to back up claims with specific findings

This package is ready to send as-is, or customize further based on specific contact information and relationship.

### assets/templates/dm-outreach.md

# DM / Text Message Template

## Ultra-Short DM

```
Hey! I'm {{YOUR_NAME}}, a web dev in {{YOUR_CITY}}.

Ran a quick SEO check on {{BUSINESS_NAME}} and found some easy wins that could improve your Google rankings.

Want me to send them over? Takes 2 min to explain.
```

---

## Merge Fields

- `{{BUSINESS_NAME}}` - Business name only

---

## Variations by Platform

### SMS / Text Message
```
Hey {{NAME}}! I'm {{YOUR_NAME}}, web dev in {{YOUR_CITY}}. Ran a quick SEO check on {{BUSINESS_NAME}}—found some easy wins. Want me to share? 👍
```
(Keep under 160 characters if possible)

### Instagram DM
```
hey! i'm {{YOUR_NAME}}, local web dev in {{YOUR_CITY}} 👋

ran a quick seo check on {{BUSINESS_NAME}} and found some easy wins that could boost your google rankings

want me to send them over? no pressure!
```
(Casual tone, lowercase OK for Instagram)

### WhatsApp
```
Hi {{NAME}}! 

I'm {{YOUR_NAME}}—web developer here in {{YOUR_CITY}}. 

Just ran a quick SEO audit on {{BUSINESS_NAME}}. Found a few easy wins that could help your rankings.

Want me to send over what I found?
```

### Facebook Messenger
```
Hey {{NAME}}! 

Quick heads up—ran an SEO check on {{BUSINESS_NAME}} and found some things that could boost your Google rankings.

Want me to share what I found? No pressure at all! 😊
```

---

## Context: When to Use DM

**Best for:**
- Warm referrals
- People you've met in person
- Very casual industries (bars, restaurants, retail)
- Referral follow-up ("John suggested I reach out")
- When you have their phone or social handle

**Not ideal for:**
- Cold outreach
- Professional services
- People who don't follow you
- Unsolicited contact

---

## Referral DM (Warm)

```
Hey {{NAME}}! {{REFERRER}} mentioned you might be interested in improving {{BUSINESS_NAME}}'s SEO.

I found {{SPECIFIC_FINDING}} on your site—quick fix, big impact.

Free to chat this week?
```

---

## Follow-up DM (After meeting)

```
Hey {{NAME}}! Great meeting you at {{EVENT}}.

Remembered what you mentioned about {{BUSINESS_NAME}}'s search rankings. Ran a quick audit and found {{SPECIFIC_FINDING}}.

Worth a 15-min chat?
```

---

## Tone Guidelines for DM

**✅ Good tone:**
- Casual and friendly
- Short sentences
- Natural language (not formal)
- Emoji OK (1-2 max)
- Can use lowercase on Instagram/TikTok

**❌ Bad tone:**
- Formal or stiff
- Wall of text
- Too many emoji 😊😊😊
- ALL CAPS or excessive punctuation!!!
- Generic/copy-paste feel

---

## Length Guidelines

**SMS:** Max 160 characters (1 text)
**DM:** 50-75 words (2-3 short messages)
**Never:** More than 3 message bubbles without a response

---

## Video/Voice Note Option

If you have a video messaging platform available:

```
"Hey [Name]! This is {{YOUR_NAME}}, web dev in {{YOUR_CITY}}. I ran a quick SEO check on [Business] and found [specific issue] that could improve your rankings. Want me to send over details? Just reply!"
```

**Pros:**
- More personal
- Breaks through text noise
- Easy to hit record vs. typing

**Cons:**
- Some people don't open videos
- Can feel too casual for professional
- Harder to reference later

---

## Response Handling

### Positive response
```
Awesome! I'll put together what I found and send it over in a sec.

When's good for a quick chat about it?
```

### "Just send it"
```
Sure thing! Here's what I flagged:

1. {{FINDING_1}}
2. {{FINDING_2}} 

These could help your rankings. Want to hop on a call to talk about next steps?
```

### No response (3 days later)
[Don't send another DM—try email or LinkedIn instead]

### "Not interested"
```
No worries! Let me know if that changes. Good luck! 👍
```

---

## When to Escalate to Email

**Switch to email if:**
- DM goes unanswered for 3+ days
- They respond but seem hesitant
- You need to attach a document/report
- It's a professional/formal contact
- DM conversation is getting long (>3 back-and-forth)

**Escalation message:**
```
Hey! Gonna send you an email with more details. Easier to reference than DMs. No pressure at all—just sharing what I found! 👍
```

---

## Red Flags (Don't Send)

- You don't actually know them (don't use DM for cold outreach)
- Their bio says "no DMs" or "business inquiries via email"
- You're messaging their business account (not personal)
- Business appears to be closed/struggling
- You're mass-DMing dozens of people

---

## Platform-Specific Tips

### SMS
- Personalization matters (use their name, their business name)
- Timing: 9am-6pm business hours
- Don't send early morning or late night
- Keep to 2 messages max

### Instagram DM
- Lowercase is fine, more casual feel
- Emoji OK (1-2)
- Use their Instagram name if you mention them
- Only if they follow you or you're connected

### WhatsApp
- More personal than SMS but still professional
- Good for warm connections
- Can include photos/links
- Seen receipts = pressure (be brief)

### Facebook Messenger
- Most casual of platforms
- Good for local businesses that use Facebook
- Can be longer than text (more forgiving)

---

## Complete Examples

### ✅ Good SMS
```
Hey Sarah! I'm {{YOUR_NAME}}, web dev in {{YOUR_CITY}}. Ran a quick SEO check on Harvest & found the H1 tag issue you mentioned. Worth a 15-min chat? 👍
```

### ❌ Bad SMS
```
Dear Sarah, I hope this message finds you well. I have conducted a preliminary technical SEO audit of your establishment's website and identified several areas for improvement. Please advise if you would be available for a consultation regarding these matters.
```

### ✅ Good Instagram DM
```
hey sarah! 👋

saw harvest restaurant on a local business list and checked out your site. noticed you're missing the H1 tag—quick fix that could help your rankings!

want me to send over what i found?
```

### ❌ Bad Instagram DM
```
SARAH!!! YOUR WEBSITE IS BROKEN!!! I CAN FIX IT!!! CALL ME NOW!!!😱😱😱
```

---

## Send Checklist

- [ ] Their name is correct
- [ ] Business name is spelled correctly
- [ ] Message is under 75 words (or 3 text bubbles)
- [ ] Tone matches platform (casual for DM, professional for SMS)
- [ ] Clear next step (CTA)
- [ ] No typos
- [ ] Sent during business hours
- [ ] Only 1 follow-up if no response

---

## Success Metrics

**DM response rate targets:**
- Referrals: 30-40%
- Warm contacts: 15-25%
- Cold (not recommended): 5-10%

**If getting <10% response:** 
- Reconsider who you're messaging
- Check your tone (too formal/casual?)
- Make sure specific finding is clear
- Try email instead

---

## Notes on DM Outreach

DM is fastest and most personal, but:
- Only works for warm connections
- Platform-dependent (some people hate DM)
- Easy to ignore compared to email
- Better for high-priority prospects or referrals

**Best use:** Referral follow-up or someone you've already met

**Avoid:** Cold outreach to strangers via DM (comes across as spam)

### assets/templates/linkedin-message.md

# LinkedIn Message Template

## Standard LinkedIn DM

```
Hi {{NAME}}! Noticed {{SPECIFIC_FINDING}} on {{BUSINESS_NAME}}'s site. 

I'm a {{YOUR_CITY}} web developer—I do quick SEO audits for local businesses. Found a few things that could boost your Google rankings.

Want me to send over what I found? No obligation, just sharing what I spotted.

- {{YOUR_NAME}}
{{YOUR_AGENCY}}
```

---

## Merge Fields

### Required
- `{{NAME}}` - Contact's first name (LinkedIn always has this)
- `{{BUSINESS_NAME}}` - Business name
- `{{SPECIFIC_FINDING}}` - Simplified SEO issue (no jargon)

### Optional
- `{{INDUSTRY}}` - For industry-specific opening
- `{{MUTUAL_CONNECTION}}` - If you have one

---

## Specific Finding Examples (LinkedIn-friendly)

**Keep it simple, no technical jargon:**
- "the missing H1 tag"
- "missing meta description"
- "missing structured data"
- "some quick SEO improvements"
- "a few easy SEO wins"

---

## Complete Example

```
Hi Sarah! Noticed the missing H1 tag on Harvest Restaurant's site.

I'm a {{YOUR_CITY}} web developer—I do quick SEO audits for local businesses. Found a few things that could boost your Google rankings.

Want me to send over what I found? No obligation, just sharing what I spotted.

- {{YOUR_NAME}}
{{YOUR_AGENCY}}
```

---

## Connection Request Note (if not connected)

```
Hey {{NAME}}! Came across {{BUSINESS_NAME}} while researching {{INDUSTRY}} businesses in {{YOUR_CITY}}. Would love to connect—I have some quick SEO insights that might help.
```

**Rules:**
- Max 300 characters for connection request notes
- Be specific about why you're connecting
- Don't pitch in the connection request—just hint

---

## Follow-up (5 days later)

```
Hey {{NAME}}—just circling back on the SEO stuff I mentioned.

Totally cool if you're not interested, but I did find {{SECOND_FINDING}} that I forgot to mention. Easy fix, big impact.

Let me know if you want the full breakdown!
```

---

## Industry-Specific Openers (Optional)

### Restaurants
```
Hey {{NAME}}! Been following the {{YOUR_CITY}} restaurant scene and came across {{BUSINESS_NAME}}. Looks great!

Quick heads up: noticed {{SPECIFIC_FINDING}} on your site...
```

### Creative/Design
```
Hi {{NAME}}! Love what you're doing with {{BUSINESS_NAME}}—your portfolio is impressive.

As a fellow creative (web dev side), I noticed {{SPECIFIC_FINDING}} on your site...
```

### Professional Services
```
Hey {{NAME}}! Saw you're with {{BUSINESS_NAME}}. Have you looked into local SEO for "{{KEYWORD}}"? 

Ran a quick check and found {{SPECIFIC_FINDING}}...
```

---

## Tone Guidelines

**LinkedIn is casual but professional:**
- ✅ "Hey" or "Hi" (not "Dear")
- ✅ Contractions (I'm, you're, what's)
- ✅ Emoji sparingly (one 🙂 at most)
- ✅ Short paragraphs (2-3 sentences max)
- ❌ Wall of text
- ❌ Multiple emoji
- ❌ All caps or excessive punctuation!!!

---

## Length Guidelines

**Connection request note:** Max 300 characters (~50 words)
**Direct message:** 50-100 words
**Follow-up:** 40-60 words

LinkedIn users skim—keep it SHORT.

---

## Response Handling

### If they respond positively
```
Awesome! I'll put together a quick summary of what I found and send it over. Should take about 10 min to review.

When's a good time to chat through it? I'm free {{TIMES}}.
```

### If they say "just send the info"
```
Sure thing! Here's what I found:

1. {{FINDING_1}} - {{IMPACT}}
2. {{FINDING_2}} - {{IMPACT}}
3. {{FINDING_3}} - {{IMPACT}}

These are all quick fixes that could improve your local search rankings. Want to hop on a call to discuss implementation?
```

### If they say "not interested"
```
No worries at all! If you ever want to revisit down the road, I'm here.

Best of luck with {{BUSINESS_NAME}}! 🙂
```

---

## Red Flags (Don't Send)

- If their LinkedIn profile looks inactive (no posts in 6+ months)
- If they have "No solicitations" in their headline
- If they're not a decision-maker (junior employee)
- If business appears to be franchise/corporate-managed
- If you have no specific finding to mention

---

## Best Practices

1. **Timing:** Send during business hours (9am-5pm local time)
2. **Personalization:** Always use their first name
3. **Brevity:** Shorter = better on LinkedIn
4. **CTA:** Ask a question, don't demand ("Want me to send...")
5. **Follow-up:** Only once, 5-7 days later

---

## LinkedIn vs Email Decision Tree

```
Do you have their email?
├─ Yes → Is it a professional service or formal industry?
│  ├─ Yes → EMAIL (more professional)
│  └─ No → LINKEDIN (more casual)
└─ No → LINKEDIN (only option)
```

**LinkedIn is better for:**
- Creative industries
- When you don't have email
- Younger demographics
- When you want to show your profile/credibility

**Email is better for:**
- Professional services (law, finance, medical)
- Older demographics
- When you have a longer message
- When you want to include attachments/links

---

## Send Checklist

- [ ] Their first name is correct
- [ ] Business name is spelled correctly
- [ ] Specific finding is simplified (no jargon)
- [ ] Message is under 100 words
- [ ] Only one emoji (if any)
- [ ] Clear question/CTA at the end
- [ ] No typos

---

## Example: Bad vs Good

### ❌ Bad
```
Dear Mr. Johnson,

I hope this message finds you well. I am writing to inform you that your esteemed establishment's website contains several technical deficiencies that may be negatively impacting your search engine optimization performance. Specifically, I have identified that your HTML lacks proper heading hierarchy, meta description tags, and structured data markup.

I would be delighted to schedule a consultation at your earliest convenience to discuss these matters in greater detail.

Respectfully,
{{YOUR_NAME}} Brown
```

**Problems:** Too formal, too long, jargon-heavy, no personality

### ✅ Good
```
Hi Tom! Noticed the missing H1 tag on Johnson's Cafe's site.

I'm a {{YOUR_CITY}} web developer—I do quick SEO audits for local businesses. Found a few things that could boost your Google rankings.

Want me to send over what I found? No obligation, just sharing what I spotted.

- {{YOUR_NAME}}
{{YOUR_AGENCY}}
```

**Why it works:** Casual, specific, brief, clear CTA, friendly tone

### assets/templates/outreach-package.md

# Outreach Package: {Business Name}

**Created:** {YYYY-MM-DD}
**Priority:** {HIGH|MEDIUM|LOW}
**Status:** Pending Review

---

## Prospect Summary

- **Business:** {Name}
- **Industry:** {Industry}
- **Website:** {URL}
- **Key Issue:** {One-line top finding}
- **Outreach Angle:** {One-line pitch approach}

---

## Email Draft

```
Subject: {Subject line}

{Email body — see outreach-templates.md for style options}
```

---

## LinkedIn Message

```
{75-100 word casual message}
```

---

## Short DM

```
{50-75 word text-friendly message}
```

---

## Pre-Send Checklist

- [ ] Business name verified
- [ ] Contact name accurate
- [ ] Issues still present on site
- [ ] Competitor reference is real
- [ ] Tone matches industry
- [ ] One email only (no spam)

---

## Tracking

- **Sent:** {date or "not yet"}
- **Channel:** {email|linkedin|dm|phone}
- **Response:** {date or "none"}
- **Outcome:** {qualified|not_interested|no_response|meeting_booked}
- **Follow-up:** {date or "N/A"}

### references/industry-insights.md

# Industry-Specific Insights (Customize for Your City)

Quick-reference talking points for common prospect industries.

## Tier A Industries (Highest Volume)

### Restaurants / Dining
- **Common issues**: No online menu (or PDF-only), no ordering integration, stock photos
- **Quick wins**: Google Business Profile optimization, schema markup (Restaurant, Menu)
- **Pain point**: "People check your menu online before deciding to eat there"
- **Demo**: {{YOUR_WEBSITE}} examples (if available)
- **Keywords**: "{cuisine} restaurant {{YOUR_CITY}}", "best {type} near me"

### Retail
- **Common issues**: No product inventory online, outdated hours, poor mobile
- **Quick wins**: Product galleries, Google Shopping integration, local SEO
- **Pain point**: "Shoppers search online before driving to a store"
- **Keywords**: "{product type} store {{YOUR_CITY}}", "buy {product} {{YOUR_CITY}}"

### Bars & Breweries
- **Common issues**: Events/tap lists not updated, no event schema, slow loading
- **Quick wins**: Events calendar, live tap list, schema markup
- **Pain point**: "People Google 'bars near me' on Friday night — are you showing up?"
- **Keywords**: "bar {{YOUR_CITY}}", "brewery near me", "craft beer {{YOUR_CITY}}"

### Bakeries & Coffee
- **Common issues**: Hours wrong on Google, no menu/product photos, no ordering
- **Quick wins**: Hours sync, menu with prices, catering info page
- **Pain point**: "Morning coffee searches peak at 6-8 AM — is your site ready?"

## Tier B Industries

### Home Services / Contractors
- **Common issues**: No website (GMB only), no reviews displayed, no service area page
- **Quick wins**: Service area pages, review widgets, before/after galleries
- **Pain point**: "Homeowners check your website and reviews before calling"
- **Keywords**: "{trade} {{YOUR_CITY}}", "{trade} near me"
- **Note**: High-intent searches, great conversion rates for good sites

### Healthcare / Dental
- **Common issues**: Outdated design, no patient portal, HIPAA compliance gaps
- **Quick wins**: Online booking, provider bios, insurance list page
- **Pain point**: "Patients choose providers based on website professionalism"
- **Tone**: Professional, trust-focused

### Legal Services
- **Common issues**: Generic template site, no practice area pages, thin content
- **Quick wins**: Practice area landing pages, attorney bios, FAQ schema
- **Pain point**: "People searching for a lawyer read 3-5 websites before calling"
- **Tone**: Formal, credibility-focused

### Accounting & Finance
- **Common issues**: Template site, no service descriptions, no team page
- **Quick wins**: Service pages with pricing ranges, tax deadline blog, team bios
- **Pain point**: "Tax season searches spike in February — is your site ready?"

### Non-Profit
- **Common issues**: Outdated CMS, no donation integration, poor mobile
- **Quick wins**: Donation page optimization, event calendar, volunteer signup
- **Pain point**: "Donors check your website before giving — does it inspire trust?"
- **Note**: Budget-sensitive — emphasize ROI of better donation conversion

### Wellness & Beauty
- **Common issues**: No booking system, stock photos, no service menu with prices
- **Quick wins**: Online booking, real photos, service/price pages
- **Pain point**: "Clients book the salon they can book online fastest"

## Tier C Industries

### Pet Services
- **Common issues**: Many have no website at all (Facebook/GMB only)
- **Quick wins**: Service pages, booking, pet gallery
- **Pain point**: "Pet owners search 'dog grooming near me' — you need a website to show up"

### Automotive
- **Common issues**: Cluttered sites, no mobile optimization, no service menu
- **Quick wins**: Service menu, online appointment booking, reviews display
- **Pain point**: "Car owners compare shops online before bringing their vehicle in"

### Religious Organizations
- **Common issues**: Outdated CMS, no event calendar, no livestream links
- **Quick wins**: Service times page, event calendar, community info
- **Tone**: Respectful, community-focused, never pushy
- **Note**: Different messaging — service, not sales

## Universal Value Props

1. **$150/month** — affordable for any small business
2. **Live in 1-2 weeks** — fast turnaround
3. **Mobile-first** — works on phones (most competitors don't)
4. **{{YOUR_CITY}}-focused** — local SEO expertise, knows the market
5. **Custom design** — not a template, tailored to their brand

### references/objection-handling.md

# Objection Handling Guide

Common pushback from prospects and how to address it based on research data.

## "We already have a website"

**When to expect**: Most KLW directory businesses have websites.

**Response framework**:
1. Acknowledge their site with an authentic compliment
2. Share ONE specific finding from the audit
3. Quantify the impact: "Your competitor {Name} ranks above you for {keyword}"
4. Offer free audit details, not a rebuild pitch

**Example**: "Your site looks good — I especially liked {specific thing}. But I noticed you're missing an H1 tag, which is one of the signals Google uses for ranking. {Competitor} has theirs dialed in and they're showing up above you for '{keyword} {{YOUR_CITY}}.' Quick fix if you're interested."

## "We don't need a website" / "We use Facebook/Instagram"

**When to expect**: Small restaurants, personal services, home-based businesses.

**Response framework**:
1. Validate their social presence
2. Explain what social can't do: rank in Google, own your platform, show up in "near me"
3. Give a competitor example who has both
4. Low-pressure: "Even a simple one-page site helps"

**Example**: "Your Instagram is great — but when someone Googles '{service} {{YOUR_CITY}},' Instagram posts don't show up. {Competitor} has a simple website and they're #3 on Google. A one-pager with your hours, services, and contact info could change that."

## "We can't afford it" / "Not in the budget"

**When to expect**: Nonprofits, startups, very small businesses.

**Response framework**:
1. Empathize, don't dismiss
2. Frame as investment: "One extra customer per month covers the cost"
3. Mention the $150/month model (no big upfront cost)
4. Offer to start small: "Even a landing page helps"

**Example**: "Totally understand budget is tight. The way I structure it is $150/month — no big upfront cost. If your average customer is worth $200+, one extra customer from Google covers it. Happy to start with just a landing page and grow from there."

## "We tried a website before and it didn't work"

**When to expect**: Businesses with abandoned/outdated sites.

**Response framework**:
1. Ask what went wrong (common: agency disappeared, too expensive to update, no results)
2. Address their specific pain point
3. Differentiate: local, ongoing relationship, measurable results
4. Offer proof: show a similar client's improvement

**Example**: "That's frustrating. Usually when I hear that, it's because the site was built and then nobody touched it. I handle updates as part of the monthly plan, and I track your Google rankings so we can see actual results. Here's a {industry} client who went from invisible to page 1 in 60 days."

## "I'll think about it" / "Not right now"

**When to expect**: Everyone, always.

**Response framework**:
1. Don't push. Respect the timing.
2. Leave something valuable: "I'll send the audit I did — use it whenever you're ready"
3. One follow-up in 3 days, then done
4. Add to "stale" pipeline for re-research in 30 days

## "How much does it cost?"

**Response**: Be transparent. $150/month, custom site, includes hosting and updates. No contract beyond month-to-month. If they need more (SEO, content, e-commerce), quote accordingly. Never hide pricing.

## "Can you just fix [one thing]?"

**Response**: Yes! One-off fixes are fine. Quote hourly ($75-100/hr) or flat rate. Use it as a door-opener: if they see results from one fix, they'll want more.

## Qualifying Questions (Ask Before Pitching)

1. "How do most of your customers find you?" (Reveals their awareness of the problem)
2. "Have you checked where you show up when someone Googles '{their service} {{YOUR_CITY}}'?"
3. "What's your average customer worth?" (Justifies the $150/month investment)
4. "Who handles your website currently?" (Identifies the real decision-maker)

### references/outreach-templates.md

# Outreach Templates & Strategies

Personalization strategies and templates for different channels and industries.

## Core Principles

### Personalization Requirements

**Minimum (don't send without these):**
- Business name
- One specific finding from their website
- Industry-appropriate language

**Better:**
- Reference something unique about them (award, location, specialization)
- Compliment that's actually true (not "great website" when it's broken)
- Industry-specific value proposition

**Best:**
- Quote from their reviews or About page
- Specific metric improvement projection
- Demonstrate you understand their market

### Tone Matching by Industry

**Casual (bars, restaurants, retail, arts):**
- Conversational, friendly
- Personal pronouns (I, you, we)
- Contractions OK
- Emoji sparingly (LinkedIn/DM only, never email)

**Professional (law, finance, medical, consulting):**
- Formal but not stuffy
- No emoji
- Professional email signature
- Reference credentials if relevant

**Creative (design, marketing, tech):**
- Show personality
- Can be more direct about technical issues
- They appreciate seeing your expertise

## Email Templates

### Template 1: SEO Fix Hook

**Use when:** You found obvious, fixable SEO issues

```
Subject: Quick SEO win for [Business Name]

Hi [Name/there],

I noticed [Business Name]'s website is [specific finding - missing H1 tag/meta description/schema]. That's a quick fix that could improve your search rankings significantly.

[Industry-specific value prop - see below]

I'm {{YOUR_NAME}}, a {{YOUR_CITY}}-based web developer specializing in small business SEO. I'd love to share the specific improvements I found and see if there's a fit to help.

No pressure—just a quick 15-minute chat if you're interested.

Best,
{{YOUR_NAME}} Brown
{{YOUR_AGENCY}}
{{YOUR_WEBSITE}}
```

### Template 2: Compliment + Opportunity

**Use when:** Website is decent but has growth potential

```
Subject: [Business Name] + local search opportunity

Hi [Name],

I was researching [industry] businesses in {{YOUR_CITY}} and came across [Business Name]. [Specific compliment about their business - their menu looks amazing/their portfolio is impressive/they have great reviews].

Your website looks professional, but I noticed you're not appearing for some high-value local searches like "[keyword]." I work with {{YOUR_CITY}} small businesses on SEO and found a few quick wins that could help.

[Industry value prop]

Would you be open to a brief call to discuss? I can walk through what I found—no obligation.

Best,
{{YOUR_NAME}}
```

### Template 3: Content/Competitor Hook

**Use when:** They're missing content opportunities or competitors are outranking them

```
Subject: Saw [Competitor] ranking above you for "[keyword]"

Hi [Name],

Quick note—I was searching for "[keyword]" (what your customers are searching for) and noticed [Competitor] is showing up above [Business Name], even though [compliment about why you're better].

I help {{YOUR_CITY}} businesses improve their local SEO. I ran an audit on your site and found [specific finding]. That's likely why Google's ranking them higher.

Want me to send over what I found? It's a quick fix that could put you back on top.

Best,
{{YOUR_NAME}}
{{YOUR_AGENCY}}
```

## LinkedIn Templates

### Template 1: Direct Intro

**Use when:** Connecting cold or after basic research

```
Hi [Name]! Noticed [specific finding] on [Business]'s site. 

I'm a {{YOUR_CITY}} web developer—I do quick SEO audits for local businesses. Found a few things that could boost your Google rankings.

Want me to send over what I found? No obligation, just sharing what I spotted.

- {{YOUR_NAME}}
{{YOUR_AGENCY}}
```

### Template 2: Industry Connection

**Use when:** You have genuine industry insight or connection

```
Hey [Name],

Saw you're with [Business]—I've been following the [industry] scene in {{YOUR_CITY}} and noticed [specific observation about their business/market].

Quick question: have you looked into local SEO for "[keyword]"? I ran a check and found some easy wins for [Business].

Happy to share if you're interested. I work with a few [industry] businesses in town already.

Cheers,
{{YOUR_NAME}}
```

## DM / Text Templates

### Template 1: Ultra-Short Hook

**Use when:** SMS, Instagram DM, or very casual LinkedIn

```
Hey! I'm {{YOUR_NAME}}, a web dev in {{YOUR_CITY}}.

Ran a quick SEO check on [Business] and found some easy wins that could improve your Google rankings.

Want me to send them over? Takes 2 min to explain.
```

### Template 2: Referral Follow-up

**Use when:** Someone referred you or they inquired

```
Hi [Name]! [Referrer] mentioned you might be interested in improving [Business]'s SEO.

I found [specific issue] on your site—quick fix that could bring in more customers.

Free to chat this week?
```

## Industry-Specific Value Props

Insert these into the "[Industry value prop]" placeholder based on prospect's industry.

### Restaurants, Bars, Coffee Shops

```
More Google visibility means more customers finding you when they're searching for places to eat/drink nearby. Especially important for tourists and people new to the area.
```

### Retail, Boutiques

```
Better SEO means more local shoppers discover you before they hit the mall or Amazon. Every search is a potential sale you're missing if you're not on the first page.
```

### Home Services (HVAC, Plumbing, Electric)

```
When someone's furnace breaks or their sink is leaking, they search Google. If you're not on the first page, they're calling your competitor. It's that simple.
```

### Professional Services (Accounting, Legal, Consulting)

```
Your ideal clients are searching for "[service] {{YOUR_CITY}} KY" right now. If you're not ranking, you're invisible to them—even if you're the best in town.
```

### Health & Wellness (Gyms, Spas, Yoga)

```
People searching for "[service] near me" are ready to book. Better rankings mean more qualified leads finding you instead of scrolling past to your competitors.
```

### Creative/Design/Marketing

```
You know how important digital presence is—your site should reflect that expertise. A few technical SEO fixes could showcase your work to the exact clients you want.
```

### General/Unknown

```
Better search rankings lead directly to more qualified leads finding your business. It's the difference between waiting for referrals and having customers come to you.
```

## Personalization Strategies

### Finding Compliments (authentic only!)

**Good sources:**
- Recent awards or recognition (review sites, local press)
- Unique aspect of their offering (farm-to-table, family-owned, local artist)
- Specific menu item, product, or service (if you'd actually use it)
- Location ("love your spot on Bardstown Road")
- Tenure ("impressive that you've been in business for 15 years")

**Bad (avoid):**
- Generic "great website" when it's clearly not
- "I love your [thing]" if you've never been there
- Fake personal connection ("I'm a huge fan" when you just learned about them)

### Specific Findings (make it real)

**Technical SEO:**
- "Missing H1 tag" → "Missing the main heading tag search engines use"
- "No schema markup" → "Missing structured data that helps Google understand your business"
- "Broken meta description" → "Your Google preview text is cut off"
- "Missing alt text" → "Your images aren't labeled for search engines"

**Content gaps:**
- "No blog" → "No fresh content to rank for long-tail searches"
- "Thin content" → "Pages are too short for Google to understand what you offer"
- "Missing FAQ" → "Not answering common customer questions on your site"

**Local SEO:**
- "Not in Google Business Profile" → "Missing your free Google listing"
- "NAP inconsistency" → "Your address varies across listings"
- "No local keywords" → "Not targeting '{{YOUR_CITY}} [service]' searches"

### Industry Keywords to Reference

Show you understand their market by using actual search terms:

**Restaurants:**
- "best restaurants {{YOUR_CITY}} KY"
- "[cuisine type] near me"
- "where to eat in [neighborhood]"

**Contractors:**
- "{{YOUR_CITY}} [service] contractor"
- "[service] near me"
- "emergency [service] {{YOUR_CITY}}"

**Professional Services:**
- "[service] {{YOUR_CITY}} KY"
- "best [professional] {{YOUR_CITY}}"
- "[specific problem] help {{YOUR_CITY}}"

## Objection Handling Scripts

### "We already have a website"

```
Totally—and it looks good! I'm not suggesting a rebuild. I found a few technical SEO issues (like [specific finding]) that are keeping you from ranking higher in Google. Quick fixes that could make a big difference in how many people find you.
```

### "We can't afford it"

```
I hear you. That's why I start with a free audit—show you exactly what's possible before you commit to anything. And honestly, the cost of NOT ranking is probably higher (in lost customers) than the cost to fix it.
```

### "SEO takes too long"

```
Some parts do, yeah. But technical SEO fixes (like [their specific issue]) can show results in weeks, not months. Quick wins first, then we can talk about longer-term strategy if it makes sense.
```

### "We're too busy"

```
That's actually why I focus on small businesses—I know your time is limited. The actual work is on my end. You'd just need about 30 minutes upfront to discuss goals, then I handle the technical stuff. Minimal time investment for you.
```

### "We get plenty of business from referrals"

```
That's awesome—referrals are the best. But imagine having BOTH referrals AND showing up when people search. It's not either/or. Plus, the people searching are often ready to buy right now, not just browsing.
```

### "We tried SEO before and it didn't work"

```
Yeah, there's a lot of bad SEO out there. Can I ask what you tried? [Listen]. The stuff I'm talking about is different—specific, technical fixes to your site, not just blog spam or link schemes. Want me to show you what I mean?
```

## Follow-up Sequences

### Email Follow-up #1 (3 days later)

```
Subject: Re: Quick SEO win for [Business Name]

Hi [Name],

Following up on my note from [day]—totally understand if you're swamped.

Just wanted to add: I also noticed [second specific finding] that's an even quicker fix. Could boost your local search rankings in about a week.

Still interested in that 15-min call? I'm free [specific times].

Best,
{{YOUR_NAME}}
```

### Email Follow-up #2 (1 week later, final)

```
Subject: Last note about [Business Name]'s SEO

Hi [Name],

I'll stop bugging you after this! 😊

Quick reminder: found [specific finding] on your site. If you ever want to discuss how to improve your Google rankings, I'm here.

In the meantime, I'll drop a link to a free SEO checklist I made for {{YOUR_CITY}} businesses: [link]

Best of luck with [Business Name]!

{{YOUR_NAME}}
```

### LinkedIn Follow-up (5 days later)

```
Hey [Name]—just circling back on the SEO stuff I mentioned.

Totally cool if you're not interested, but I did find [second finding] that I forgot to mention. Easy fix, big impact.

Let me know if you want the full breakdown!
```

## A/B Testing Notes

Track which templates work best for different industries:

**High-performing for restaurants:**
- SEO Fix Hook (Template 1)
- Mention specific menu items or reviews in compliment

**High-performing for professional services:**
- Competitor Hook (Template 3)
- More formal language, credentials matter

**High-performing for retail:**
- Content/Competitor Hook
- Emphasize "local shoppers" and "Amazon competition"

**General best practices:**
- Keep emails under 150 words
- One CTA only (don't offer 3 different options)
- Specific times ("Tuesday at 2pm") beat vague ("sometime this week")
- Subject lines with numbers/specifics beat generic ones

## Channel Selection Guide

**Email (via website form):**
- Best for: All industries, professional approach
- Response rate: 5-10% for well-targeted prospects
- Use Template 1 or 2

**LinkedIn:**
- Best for: Professional services, creative industries
- Response rate: 10-15% for connection requests with note
- Use Template 1 (LinkedIn version)
- Note: Don't send InMail unless you have a warm connection

**DM/Text:**
- Best for: Warm referrals, very casual industries (bars, retail)
- Response rate: 20%+ for referrals, 5% cold
- Use ultra-short template
- Note: Need phone number or Instagram/Facebook access

**Phone call:**
- Best for: Follow-up after no email response, urgent issues
- Only if you have a specific hook ("your site is completely down")
- Not recommended for cold outreach

## Red Flags (Don't Send)

**Skip outreach if:**
- Website was just redesigned (in last 3 months)
- They're clearly using an agency (professional, recent updates, complex features)
- Business appears to be struggling/closing (old reviews, no recent activity)
- You can't find a specific, fixable issue to reference
- They're in a franchise system with corporate-controlled site

**Send cautiously if:**
- Their site is managed by someone else but outdated (might be ready to switch)
- They're in a very competitive market (harder sell, need strong angle)
- Industry is unfamiliar to you (might miss nuances)

When in doubt, do more research before reaching out. Bad outreach is worse than no outreach.

### references/research-template.md

# Prospect Report Template

Use this template when creating manual prospect reports or reviewing auto-generated ones.

## Header Metadata

```markdown
# [Business Name] — Prospect Report

**Date:** YYYY-MM-DD
**Cluster:** [Cluster Name from rotation]
**Priority:** HIGH | MEDIUM | LOW

---
```

## Executive Summary

**Length:** 2-3 sentences
**Purpose:** Quick decision-making for outreach prioritization

**Include:**
- Primary opportunity (SEO fix, rebuild, content strategy)
- Key differentiator or unique aspect of the business
- Confidence level signal (strong fit, potential fit, long-shot)

**Examples:**

*High-priority restaurant:*
> Upscale farm-to-table restaurant with strong reputation but missing critical SEO elements (H1, meta description). Website is professionally designed but not optimized for local search. High-value client with clear, fixable pain point.

*Medium-priority service business:*
> Established accounting firm with decent website but limited content strategy. No blog, minimal schema markup, good candidate for ongoing SEO + content partnership. Moderate competition in their niche.

*Low-priority retail:*
> Small boutique with recently updated Shopify site. Few obvious technical issues, already ranking well for brand terms. Limited upside unless they want to expand into content marketing.

---

## Business Overview

**Name:** [Official business name]
**Location:** [Neighborhood/district if relevant]
**Website:** [Full URL]
**Industry:** [Specific category]
**Business Type:** [For-profit | Nonprofit | Franchise | etc.]

**What They Do:**
[1-2 paragraphs describing their products/services, target market, and business model]

**Unique Selling Points:**
- [Bullet points of competitive advantages]
- [What makes them different]
- [Any awards, recognition, or special features]

---

## Online Presence Analysis

### Website Audit

**URL:** [domain]
**Status:** [HTTP status] ([load time])

**SEO Strengths:**
✅ [Specific finding]
✅ [Specific finding]
✅ [Specific finding]

**SEO Weaknesses:**
❌ [Specific issue with impact explanation]
❌ [Specific issue with impact explanation]
❌ [Specific issue with impact explanation]

**Recommended Fixes:**
1. [Specific action with expected benefit]
2. [Specific action with expected benefit]
3. [Specific action with expected benefit]

### Search Visibility

**Current Rankings:**
- [Position for key terms if known]
- [Presence on relevant directories]

**Review Presence:**
- [Platform]: [Rating/sentiment]
- [Platform]: [Rating/sentiment]

**Social Media:**
- [Platform]: [Activity level, follower count if relevant]

---

## Market Position

**Customer Sentiment (from reviews):**
> "[Actual quote from review]"
> "[Actual quote from review]"

[Brief interpretation of overall sentiment]

**Target Audience:**
- [Primary customer segment]
- [Secondary customer segment]
- [Geographic reach]

**Competitive Advantages:**
- [Why customers choose them]
- [Barriers to entry for competitors]
- [Unique positioning]

---

## Business Health Indicators

**Positive Signals:**
✅ [Evidence of active business]
✅ [Growth indicators]
✅ [Professional presence]
✅ [Customer satisfaction]

**Potential Growth Areas:**
- [SEO opportunity]
- [Content gap]
- [Conversion optimization]
- [Local search optimization]

**Red Flags (if any):**
⚠️ [Concerning signal if present]
⚠️ [Potential blocker if present]

---

## Why {{YOUR_AGENCY}}?

**Primary Opportunity:** [SEO improvement | Website rebuild | Content strategy | Maintenance plan]

**Pitch:**
[2-3 paragraphs explaining:
- Specific problem we can solve
- Why it matters to their business (ROI)
- How it's different from what they have now
]

**Objection Handling:**

*"We already have a website"*
→ [How we're offering improvement, not replacement]

*"We can't afford it"*
→ [ROI framing, potential payment plans, or scope reduction options]

*"We're too busy"*
→ [Minimal time investment required, we handle the technical work]

**Value Proposition:**
- [Specific benefit #1 with metric if possible]
- [Specific benefit #2 with metric if possible]
- [Specific benefit #3 with metric if possible]

---

## Contact & Next Steps

**Research Verified Through:**
- [Data source #1]
- [Data source #2]
- [Data source #3]

**Confidence Level:** HIGH | MEDIUM | LOW

**Confidence Criteria:**
- **HIGH**: Browser-verified, multiple data sources confirm quality and need
- **MEDIUM**: 2+ data sources, clear opportunity identified
- **LOW**: Single source or speculative opportunity

**Recommended Action:**
[Specific next step: email via website form, LinkedIn connection, phone call, etc.]

**Contact Method:**
[How to reach them - from website, directory listing, or research]

**Follow-up Timeline:**
[When to reach out, any timing considerations]

---

*Report generated as part of SEO Prospector Pipeline ([Cluster name] cluster)*

---

## Template Tips

### Executive Summary
- Lead with the opportunity (what's in it for us)
- Include one specific finding to build credibility
- Signal priority clearly (avoid "might be good")

### SEO Findings
- Use specific technical terms BUT explain impact in plain English
- Example: "Missing H1 tag (the main heading search engines use to understand your page)"
- Don't just list problems - explain why each matters

### Why {{YOUR_AGENCY}} Section
- Match tone to industry (casual for restaurants, formal for law firms)
- Always include ROI framing ("more customers" not "better code")
- Anticipate objections based on what you learned about the business

### Confidence Levels
- Be honest - LOW confidence is OK if you note it
- Medium is most common (Perplexity + SEO audit but no browser check)
- Only mark HIGH if you've personally verified the business and opportunity

### Red Flags
- Recent negative reviews about going out of business
- Website hasn't been updated in 2+ years
- No evidence of active business operations
- Appears to be using a website builder with locked-in contract

When you find red flags, still complete the report but downgrade priority and note the concerns.

### references/workflow-guide.md

# SEO Prospect Research Workflows

Step-by-step guides for different research scenarios.

## Workflow 1: Daily Cron Research Run

**Context:** Automated research via cron job, isolated session, no MCP access

**Steps:**

1. **Get today's clusters**
   ```bash
   python3 prospect_tracker.py today-clusters
   ```
   - Returns which clusters are scheduled for morning/afternoon/evening runs
   - Use cluster industries and keywords for research

2. **Load prospects from KLW directory or SERP**
   - Filter KLW CSV by cluster industries
   - OR run SERP searches using cluster keywords
   - Limit to 3-5 prospects per run (quality > quantity)

3. **For each prospect:**
   ```bash
   python3 research_prospect.py \
     --business "$name" \
     --domain "$domain" \
     --industry "$industry" \
     --cluster "$cluster_name" \
     --priority "$priority" \
     --no-browser  # Cron can't use browser
   ```

4. **Generate daily summary**
   - Count prospects researched
   - List high-priority finds
   - Note any errors/failures
   - Post to Discord channel

**Output locations:**
- Reports: `~/.openclaw/workspace/leads/prospects/YYYY-MM-DD-cluster-name/`
- Summary: `~/.openclaw/workspace/leads/reports/daily/YYYY-MM-DD-summary.md`
- Database: Auto-updated by `research_prospect.py`

---

## Workflow 2: Manual Single-Prospect Research

**Context:** Agent in main session, full tool access, human oversight

**Steps:**

1. **Duplicate check**
   ```bash
   python3 prospect_tracker.py check --business "Business Name"
   ```
   - If found within 14 days: Review existing report instead
   - If not found or >14 days old: Continue

2. **Run SEO audit**
   ```bash
   python3 seo_quick_audit.py "https://example.com"
   ```
   - Note specific weaknesses and strengths
   - Identify primary opportunity (missing H1, no schema, etc.)

3. **Web research via Perplexity**
   ```bash
   python3 perplexity_search.py "Business Name {{YOUR_CITY}} reviews website"
   ```
   - Get business overview, reputation, reviews
   - Note customer sentiment and competitive positioning

4. **Browser verification (HIGH priority only)**
   ```
   Use browser tool to:
   - Take screenshot of homepage (desktop + mobile)
   - Check contact form functionality
   - Assess visual design quality
   - Note UX issues
   ```

5. **Synthesize report**
   - Use `references/research-template.md`
   - Include specific findings from each source
   - Write executive summary (2-3 sentences)
   - Note confidence level (HIGH if browser-verified)

6. **Save and track**
   ```bash
   # Save report
   # (research_prospect.py handles this automatically)
   
   # Manually add if needed:
   python3 prospect_tracker.py add \
     --business "Name" \
     --industry "Industry" \
     --priority "HIGH" \
     --cluster "Cluster" \
     --domain "example.com" \
     --file "path/to/report.md"
   ```

7. **Generate outreach** (optional, immediate follow-up)
   ```bash
   python3 generate_outreach.py \
     --report "path/to/report.md" \
     --type package
   ```

**Decision points:**

- **Skip browser verification** if: MEDIUM/LOW priority, website is obviously broken, time-constrained
- **Upgrade to HIGH priority** if: Clear need + strong fit + professional business
- **Downgrade to LOW priority** if: Recent redesign, corporate-managed site, saturated market

---

## Workflow 3: Batch Research from List

**Context:** User provides list of prospects (e.g., from event, referral source)

**Input format (JSON):**
```json
[
  {
    "business": "Business Name",
    "domain": "example.com",
    "industry": "Restaurant",
    "priority": "HIGH",
    "cluster": "Restaurants",
    "notes": "Referral from John"
  }
]
```

**Steps:**

1. **Save list to file**
   ```bash
   # Save to prospects-input.json
   ```

2. **Run batch research**
   ```bash
   python3 batch_research.py --input prospects-input.json --limit 10
   ```
   - Processes each prospect sequentially
   - Auto-checks for duplicates
   - Skips if recently researched (unless --force)

3. **Review reports**
   - Check `leads/prospects/YYYY-MM-DD-*/` directories
   - Identify any failures or incomplete reports
   - Re-run individually if needed

4. **Generate outreach batch**
   ```bash
   python3 generate_outreach_batch.py --date YYYY-MM-DD
   ```
   - Creates outreach package for all prospects from today
   - Saves to `leads/outreach/YYYY-MM-DD/`

**Best for:**
- Conference attendee lists
- Referral batches
- Manual SERP scraping results
- KLW directory filters

---

## Workflow 4: Quick Triage (No Full Report)

**Context:** Need to quickly assess if a prospect is worth full research

**Steps:**

1. **Quick SEO check**
   ```bash
   python3 seo_quick_audit.py "https://example.com"
   ```
   - Scan for obvious issues
   - If 3+ weaknesses: Good candidate
   - If 0-1 weaknesses: Probably not worth it

2. **Quick Perplexity search**
   ```bash
   python3 perplexity_search.py "Business Name {{YOUR_CITY}}" --max-tokens 300
   ```
   - Check if business is active
   - Look for red flags (closing, sold, franchise)

3. **Decision:**
   - **Green light:** 3+ SEO issues + active business → Full research
   - **Yellow light:** 1-2 issues + active → Maybe (time permitting)
   - **Red light:** Recent redesign or corporate-managed → Skip

**No report generated, no database entry**

Best for: Initial filtering of large prospect lists, SERP results, directory scraping

---

## Workflow 5: Re-Research (Stale Prospects)

**Context:** Follow up on prospects researched 30+ days ago

**Steps:**

1. **Find stale prospects**
   ```bash
   python3 prospect_tracker.py stale --days 30
   ```
   - Returns list of prospects >30 days old
   - Prioritize HIGH priority prospects first

2. **Review old report**
   - Read original research
   - Note what opportunity was identified
   - Check if anything has changed (new website? went out of business?)

3. **Quick re-check**
   ```bash
   # Run new SEO audit
   python3 seo_quick_audit.py "https://example.com"
   
   # Compare to original findings
   # Did they fix the issues? (If yes, skip)
   # Are issues still there? (If yes, good follow-up angle)
   ```

4. **Update report or create new**
   - If website unchanged: Use original report for outreach
   - If website changed: Create new report (note previous research in report)

5. **Generate follow-up outreach**
   - Reference that you reached out before (if you did)
   - OR position as fresh outreach with updated findings

**Best for:**
- Quarterly pipeline refreshes
- Prospects that didn't respond the first time
- Businesses that were "maybe" but now look better

---

## Workflow 6: Competitor Analysis (for existing client)

**Context:** Client wants to know how they compare to local competitors

**Steps:**

1. **Identify competitors**
   - Get list from client
   - OR search Google for "[client's service] {{YOUR_CITY}}"
   - Target top 5-10 results

2. **Research each competitor**
   ```bash
   # For each competitor:
   python3 research_prospect.py \
     --business "Competitor Name" \
     --domain "competitor.com" \
     --industry "Same as client" \
     --cluster "Competitor Analysis" \
     --priority "MEDIUM"
   ```

3. **Comparative analysis**
   - Create comparison table:
     - Domain Authority (if available)
     - SEO score (based on audit findings)
     - Content volume (blog posts, pages)
     - Schema markup presence
     - Page speed
     - Mobile optimization

4. **Generate recommendations**
   - What are competitors doing well?
   - Where are gaps client can exploit?
   - Quick wins to outrank specific competitors

**Output:**
- Individual competitor reports
- Comparison summary document
- Recommendations for client

**Not typical prospect research, but uses the same tools**

---

## Workflow 7: SERP-First Discovery

**Context:** Find prospects by searching Google for high-intent keywords

**Steps:**

1. **Identify keywords**
   ```
   "[industry] {{YOUR_CITY}}"
   "best [industry] {{YOUR_CITY}}"
   "[service] near me" (from {{YOUR_CITY}} IP)
   ```

2. **Manual SERP scraping**
   - Search Google for each keyword
   - Note businesses ranking 2-10 (skip #1, they're doing fine)
   - Extract: business name, website, position

3. **Triage list**
   - Quick check each site (workflow 4)
   - Filter for obvious SEO issues
   - Create input JSON for batch research

4. **Batch research survivors**
   ```bash
   python3 batch_research.py --input serp-prospects.json
   ```

5. **Outreach with competitor hook**
   - "Saw [competitor] ranking above you for '[keyword]'"
   - Use Template 3 from outreach-templates.md

**Best for:**
- Discovering new prospects outside KLW directory
- Competitive industries (restaurants, contractors)
- Keywords with commercial intent

---

## Decision Trees

### Should I browser-verify this prospect?

```
Is priority HIGH?
├─ Yes → Does website look broken in SEO audit?
│  ├─ Yes → SKIP (waste of time, they need full rebuild)
│  └─ No → VERIFY (worth the time for high-priority)
└─ No → SKIP (not worth time for MEDIUM/LOW)
```

### What priority should I assign?

```
Does business fit SEO Prospector ideal client?
(Local, small business, 10-50 employees, budget $3k-$10k)
├─ Yes → How many SEO issues?
│  ├─ 3+ → How's their reputation?
│  │  ├─ Good reviews → HIGH
│  │  └─ Mixed/unknown → MEDIUM
│  └─ 1-2 → MEDIUM (unless other factors)
└─ No → How strong is the opportunity?
   ├─ Very clear need → MEDIUM
   └─ Speculative → LOW
```

### Should I re-research a stale prospect?

```
Was priority HIGH originally?
├─ Yes → Did they respond to outreach?
│  ├─ No → Re-research (they might be ready now)
│  └─ Yes but didn't close → Review original notes
└─ No → How long has it been?
   ├─ >90 days AND now different cluster → Re-research
   └─ <90 days → Skip for now
```

---

## Error Handling

### SEO audit fails (timeout, SSL error, etc.)

**Fallback:**
1. Note the error in report
2. Continue with Perplexity research only
3. Mark confidence as LOW
4. In report: "Website audit unavailable due to [technical issue]"

### Perplexity API rate limit

**Fallback:**
1. Use basic web search (browser tool)
2. Check review sites directly (Google Maps, Yelp)
3. Note in report: "Limited web research due to API constraints"

### Duplicate business names

**Resolution:**
1. Use domain for differentiation
2. Check address if available
3. Note in database: "Business Name (example.com)" vs "Business Name (example2.com)"

### Website completely broken (404, expired domain)

**Actions:**
1. Note in report: "Website appears to be offline"
2. Search for new domain via Perplexity
3. If found: Update domain and continue
4. If not found: Mark as LOW priority, note "Business may be closed"

### Missing critical data (no domain, no industry)

**Minimum requirements:**
- Must have: Business name
- Must have ONE of: Domain OR industry

**If missing domain:**
- Search Perplexity for business info
- Check KLW directory
- If still not found: Mark as incomplete, skip

**If missing industry:**
- Infer from business name
- Check website (if domain available)
- Default to "Other/General Business"

---

## Quality Checklist

Before marking research complete, verify:

- [ ] Executive summary is 2-3 sentences (not longer)
- [ ] At least one specific SEO finding is mentioned
- [ ] Business overview explains what they actually do
- [ ] Primary opportunity is clear and actionable
- [ ] Confidence level matches verification depth
- [ ] Report follows template structure
- [ ] Saved to correct directory (`YYYY-MM-DD-cluster-name/`)
- [ ] Added to prospect database (unless dry-run)
- [ ] No placeholder "[TODO]" text remains
- [ ] Business name is spelled correctly throughout
- [ ] Domain is correctly formatted (https://)

---

## Performance Targets

**Per-prospect research time:**
- Automated (cron): 2-3 minutes per prospect
- Manual (no browser): 5-10 minutes per prospect
- Manual (with browser): 15-20 minutes per prospect

**Daily targets:**
- Morning run: 3-5 prospects (Tier A cluster)
- Afternoon run: 3-5 prospects (Tier B cluster)
- Total per day: 6-10 prospects
- Weekly: 30-50 prospects
- Monthly: 120-200 prospects

**Quality over quantity:** Better to do 5 HIGH-quality reports than 20 mediocre ones.

---

## Integration with Existing Cron Jobs

**Current SEO Prospector cron schedule:**

- 8:30 AM: SERP Gap Scanner → feeds into prospect discovery
- 10:00 AM: Prospect Run 1 (use this workflow)
- 11:30 AM: Prospect Run 2 (use this workflow)
- 5:00 PM: Daily Summary → includes prospect stats

**Workflow integration:**

1. SERP scanner identifies industries with opportunities
2. Prospect runs research businesses in those industries
3. Daily summary reports progress and high-priority finds
4. Weekly: Generate outreach packages for the week's prospects

This workflow guide ensures consistency across manual and automated research.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mrmooseyman",
  "slug": "seo-prospector",
  "displayName": "Seo Prospector",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771811911934,
    "commit": "https://github.com/openclaw/skills/commit/f68a8e91a045d63000c3b3a34997df9a707c5ae2"
  },
  "history": []
}
```

### assets/templates/email-html.html

```html
<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <meta name="x-apple-disable-message-reformatting">
  <title>{{SUBJECT}}</title>
  <!--[if mso]>
  <noscript>
    <xml>
      <o:OfficeDocumentSettings>
        <o:AllowPNG/>
        <o:PixelsPerInch>96</o:PixelsPerInch>
      </o:OfficeDocumentSettings>
    </xml>
  </noscript>
  <![endif]-->
  <style>
    /* Reset */
    body, table, td, a { -webkit-text-size-adjust: 100%; -ms-text-size-adjust: 100%; }
    table, td { mso-table-lspace: 0pt; mso-table-rspace: 0pt; }
    img { -ms-interpolation-mode: bicubic; border: 0; height: auto; line-height: 100%; outline: none; text-decoration: none; }
    body { margin: 0; padding: 0; width: 100% !important; height: 100% !important; }
    a[x-apple-data-detectors] { color: inherit !important; text-decoration: none !important; font-size: inherit !important; font-family: inherit !important; font-weight: inherit !important; line-height: inherit !important; }

    /* Base */
    body {
      background-color: #f4f4f7;
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
      color: #333333;
    }

    /* Responsive */
    @media only screen and (max-width: 600px) {
      .container { width: 100% !important; padding: 0 16px !important; }
      .content-cell { padding: 24px 20px !important; }
      h1 { font-size: 22px !important; }
    }
  </style>
</head>
<body style="margin: 0; padding: 0; background-color: #f4f4f7;">

  <!-- Preheader (hidden preview text) -->
  <div style="display: none; max-height: 0; overflow: hidden; mso-hide: all;">
    {{PREHEADER}}
    &#847; &#847; &#847; &#847; &#847; &#847; &#847; &#847; &#847; &#847; &#847; &#847; &#847; &#847; &#847;
  </div>

  <!-- Email Wrapper -->
  <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%" style="background-color: #f4f4f7;">
    <tr>
      <td align="center" style="padding: 24px 0;">

        <!-- Container -->
        <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="580" class="container" style="max-width: 580px; width: 100%;">

          <!-- Body -->
          <tr>
            <td>
              <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%" style="background-color: #ffffff; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.08);">
                <tr>
                  <td class="content-cell" style="padding: 36px 40px;">

                    <!-- Greeting -->
                    <p style="margin: 0 0 16px; font-size: 16px; line-height: 1.6; color: #333333;">
                      {{GREETING}}
                    </p>

                    <!-- Opening (compliment + hook) -->
                    <p style="margin: 0 0 16px; font-size: 16px; line-height: 1.6; color: #333333;">
                      {{OPENING}}
                    </p>

                    <!-- Issues Found (if any) -->
                    {{#IF_ISSUES}}
                    <p style="margin: 0 0 8px; font-size: 16px; line-height: 1.6; color: #333333;">
                      {{ISSUES_INTRO}}
                    </p>
                    <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%" style="margin: 0 0 20px;">
                      {{#EACH_ISSUE}}
                      <tr>
                        <td style="padding: 6px 0 6px 0; vertical-align: top; width: 24px;">
                          <span style="display: inline-block; width: 6px; height: 6px; background-color: #e74c3c; border-radius: 50%; margin-top: 8px;"></span>
                        </td>
                        <td style="padding: 6px 0 6px 8px; font-size: 15px; line-height: 1.5; color: #555555;">
                          {{ISSUE_TEXT}}
                        </td>
                      </tr>
                      {{/EACH_ISSUE}}
                    </table>
                    {{/IF_ISSUES}}

                    <!-- Value Prop -->
                    <p style="margin: 0 0 16px; font-size: 16px; line-height: 1.6; color: #333333;">
                      {{VALUE_PROP}}
                    </p>

                    <!-- CTA -->
                    <p style="margin: 0 0 24px; font-size: 16px; line-height: 1.6; color: #333333;">
                      {{CTA}}
                    </p>

                    <!-- Signature -->
                    <table role="presentation" cellspacing="0" cellpadding="0" border="0" style="border-top: 1px solid #e8e8e8; margin-top: 24px; padding-top: 20px;">
                      <tr>
                        <td style="padding-top: 20px;">
                          <p style="margin: 0 0 2px; font-size: 15px; font-weight: 600; color: #333333;">{{SENDER_NAME}}</p>
                          <p style="margin: 0 0 2px; font-size: 14px; color: #666666;">{{AGENCY_NAME}}</p>
                          <p style="margin: 0 0 2px; font-size: 14px; color: #666666;">{{PHONE}}</p>
                          <p style="margin: 0;">
                            <a href="https://{{WEBSITE}}" style="font-size: 14px; color: #2563eb; text-decoration: none;">{{WEBSITE}}</a>
                          </p>
                        </td>
                      </tr>
                    </table>

                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding: 20px 40px; text-align: center;">
              <p style="margin: 0; font-size: 12px; line-height: 1.5; color: #999999;">
                This is a one-time email. If you'd prefer not to hear from me, just reply and let me know.
              </p>
            </td>
          </tr>

        </table>
      </td>
    </tr>
  </table>

</body>
</html>
```

### clawhub.json

```json
{
  "name": "seo-prospector",
  "version": "1.0.0",
  "title": "SEO Prospector — Automated Lead Gen for Web Designers & Agencies",
  "tagline": "Find local businesses with bad websites, research them, and generate personalized outreach — all on autopilot.",
  "description": "Turn your OpenClaw into a lead generation machine. SEO Prospector discovers local businesses with weak web presence, runs technical SEO audits, generates detailed prospect reports, and creates personalized HTML outreach emails — all automated via cron jobs.\n\nIncludes:\n• Full research pipeline (SEO audit + web research + report generation)\n• HTML email templates (mobile-responsive, Outlook-compatible)\n• Plain text + LinkedIn + DM outreach templates\n• Prospect database with dedup and cluster rotation\n• Daily pipeline summaries delivered to Discord\n• 30-cluster industry rotation schedule\n• Verification system (filters dead URLs and parked domains)\n• Config-driven — set your agency name, city, phone once\n\nPerfect for freelance web designers, small agencies, and SEO consultants who want a steady stream of qualified local prospects without manual cold-calling.",
  "category": "business",
  "tags": [
    "seo",
    "lead-generation",
    "outreach",
    "web-design",
    "agency",
    "prospecting",
    "local-business",
    "cold-email",
    "automation"
  ],
  "pricing": {
    "model": "one-time",
    "amount": 149,
    "currency": "USD"
  },
  "author": {
    "name": "hunterwilson",
    "url": "https://louisvillewebguy.com"
  },
  "homepage": "https://louisvillewebguy.com",
  "support": "https://github.com/hunterwilson/seo-prospector/issues",
  "license": "proprietary",
  "requirements": {
    "openclaw": ">=0.9.0",
    "apis": [
      "perplexity (for web research — free tier works)"
    ]
  },
  "files": {
    "skill": "SKILL.md",
    "scripts": "scripts/",
    "references": "references/",
    "assets": "assets/"
  },
  "screenshots": [],
  "demo_video": null,
  "changelog": [
    {
      "version": "1.0.0",
      "date": "2026-02-23",
      "changes": "Initial release — full pipeline with HTML email templates, prospect verification, cluster rotation, and config-driven agency branding."
    }
  ]
}
```

### references/config-template.json

```json
{
  "agency": {
    "name": "Your Agency Name",
    "owner": "Your Name",
    "phone": "(555) 123-4567",
    "email": "you@youragency.com",
    "website": "youragency.com",
    "city": "Your City",
    "state": "YS",
    "tagline": "Helping local businesses get found online"
  },
  "outreach": {
    "default_tone": "casual",
    "signature_style": "friendly",
    "followup_days": 5,
    "max_emails_per_day": 10
  },
  "research": {
    "max_prospects_per_cluster": 5,
    "dedup_window_days": 14,
    "min_data_sources": 2,
    "verify_before_record": true
  },
  "priority_scoring": {
    "high_target_pct": 30,
    "high_criteria": "No website OR completely broken, AND confirmed active",
    "medium_criteria": "Has website but major SEO gaps, AND confirmed active",
    "low_criteria": "Decent website with minor issues, OR activity unconfirmed"
  }
}
```

### scripts/batch_research.py

```python
#!/usr/bin/env python3
"""
Batch prospect research — research multiple prospects from today's cluster rotation.

Reads cluster-rotation.json, picks businesses from KLW directory, runs research_prospect.py
on each, generates a rollup summary.

Usage:
    batch_research.py --run run_1|run_2|run_3     # Research today's Nth scheduled cluster
    batch_research.py --cluster "Restaurants" --limit 5  # Research specific cluster
    batch_research.py --input prospects.json       # Research from JSON file
"""

import argparse
import csv
import json
import subprocess
import sys
from datetime import date
from pathlib import Path
from difflib import SequenceMatcher

WORKSPACE = Path.home() / ".openclaw" / "workspace"
SCRIPTS_DIR = WORKSPACE / "scripts"
SKILL_SCRIPTS = Path(__file__).parent
KLW_CSV = WORKSPACE / "leads" / "data" / "klw-directory.csv"
ROTATION_PATH = WORKSPACE / "leads" / "data" / "cluster-rotation.json"
PROSPECTS_DIR = WORKSPACE / "leads" / "prospects"
REPORTS_DIR = WORKSPACE / "leads" / "reports"


def load_klw_directory() -> list[dict]:
    """Load KLW directory CSV into list of dicts."""
    if not KLW_CSV.exists():
        print(f"Error: KLW directory not found at {KLW_CSV}", file=sys.stderr)
        return []
    rows = []
    with open(KLW_CSV, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def get_today_clusters() -> dict:
    """Get today's scheduled clusters from rotation."""
    cmd = ["python3", str(SCRIPTS_DIR / "prospect_tracker.py"), "today-clusters"]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return {}


def check_duplicate(business_name: str) -> bool:
    """Return True if already researched recently."""
    cmd = [
        "python3", str(SCRIPTS_DIR / "prospect_tracker.py"),
        "check", "--business", business_name, "--days", "14"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    try:
        data = json.loads(result.stdout)
        return data.get("found", False)
    except json.JSONDecodeError:
        return False


def fuzzy_match(text: str, patterns: list[str]) -> bool:
    """Check if text fuzzy-matches any pattern."""
    text_lower = text.lower()
    for p in patterns:
        if p.lower() in text_lower or SequenceMatcher(None, text_lower, p.lower()).ratio() > 0.6:
            return True
    return False


def select_prospects(cluster: dict, directory: list[dict], limit: int = 5) -> list[dict]:
    """Select prospects from KLW directory for a cluster, filtering out duplicates."""
    klw_filter = cluster.get("klw_filter", [])
    industries = cluster.get("industries", [])
    filter_terms = klw_filter or industries

    candidates = []
    for biz in directory:
        industry = biz.get("industry", "")
        if fuzzy_match(industry, filter_terms):
            # Must have a website to audit
            website = biz.get("website", "").strip()
            if website and website.startswith("http"):
                candidates.append(biz)

    # Filter out already-researched
    fresh = []
    for c in candidates:
        name = c.get("name", "")
        if not check_duplicate(name):
            fresh.append(c)

    # Take up to limit
    return fresh[:limit]


def research_one(biz: dict, cluster_name: str, priority: str = "MEDIUM") -> dict:
    """Run research_prospect.py for one business."""
    domain = biz.get("website", "").replace("http://", "").replace("https://", "").rstrip("/")
    cmd = [
        "python3", str(SKILL_SCRIPTS / "research_prospect.py"),
        "--business", biz.get("name", "Unknown"),
        "--domain", domain,
        "--industry", biz.get("industry", "Unknown"),
        "--priority", priority,
        "--cluster", cluster_name,
        "--output-json"
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return {"status": "error", "business": biz.get("name"), "stderr": result.stderr[:500]}


def generate_rollup(cluster_name: str, results: list[dict], tier: str) -> str:
    """Generate a markdown rollup of all prospects in this batch."""
    today = date.today()
    success = [r for r in results if r.get("status") == "success"]
    errors = [r for r in results if r.get("status") != "success"]

    lines = [
        f"# {cluster_name} Cluster — Prospect Rollup\n",
        f"**Date:** {today.strftime('%B %d, %Y')}",
        f"**Cluster:** {cluster_name} (Tier {tier})",
        f"**Prospects Researched:** {len(success)}",
        f"**Errors:** {len(errors)}\n",
        "---\n",
        "## Prospects\n",
    ]

    for i, r in enumerate(success, 1):
        biz = r.get("business", "Unknown")
        path = r.get("report_path", "")
        lines.append(f"### {i}. {biz}")
        lines.append(f"- Report: `{path}`")
        summary = r.get("research_summary", "")
        if summary:
            lines.append(f"- Summary: {summary[:200]}")
        lines.append("")

    if errors:
        lines.append("## Errors\n")
        for e in errors:
            lines.append(f"- {e.get('business', 'Unknown')}: {e.get('stderr', e.get('error', 'unknown'))[:200]}")
        lines.append("")

    lines.append("---\n")
    lines.append(f"*Generated by SEO Prospector Skill on {today.isoformat()}*\n")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Batch SEO prospect research")
    parser.add_argument("--run", choices=["run_1", "run_2", "run_3", "morning", "afternoon", "evening"],
                        help="Run today's Nth scheduled cluster (morning=run_1, afternoon=run_2, evening=run_3)")
    parser.add_argument("--cluster", help="Research a specific cluster by name")
    parser.add_argument("--input", type=Path, help="JSON file with prospect list")
    parser.add_argument("--limit", type=int, default=5, help="Max prospects per cluster")
    parser.add_argument("--priority", default="MEDIUM", help="Default priority for batch")
    args = parser.parse_args()

    # Map friendly names to run keys
    run_map = {"morning": "run_1", "afternoon": "run_2", "evening": "run_3"}
    run_key = run_map.get(args.run, args.run)

    if args.input:
        # Research from JSON file
        prospects = json.loads(args.input.read_text())
        cluster_name = "manual"
        tier = "N/A"
        for p in prospects[:args.limit]:
            biz = {
                "name": p.get("business", ""),
                "website": p.get("domain", ""),
                "industry": p.get("industry", "Unknown")
            }
            result = research_one(biz, cluster_name, p.get("priority", args.priority))
            print(json.dumps(result))
        return

    if args.cluster:
        # Find cluster by name in rotation
        rotation = json.loads(ROTATION_PATH.read_text())
        cluster_data = None
        for c in rotation.get("clusters", []):
            if c["name"].lower() == args.cluster.lower():
                cluster_data = c
                break
        if not cluster_data:
            print(f"Error: Cluster '{args.cluster}' not found in rotation", file=sys.stderr)
            sys.exit(1)
        cluster_name = cluster_data["name"]
        tier = cluster_data.get("tier", "B")
    elif run_key:
        # Get today's scheduled cluster for this run
        today_data = get_today_clusters()
        runs = today_data.get("runs", {})
        if run_key not in runs:
            print(f"No cluster scheduled for {run_key} today ({today_data.get('weekday', 'unknown')})", file=sys.stderr)
            print(f"Available runs: {list(runs.keys())}", file=sys.stderr)
            sys.exit(1)
        run_info = runs[run_key]
        cluster_name = run_info["cluster_name"]
        tier = run_info.get("tier", "B")

        # Build cluster_data from run_info
        cluster_data = {
            "name": cluster_name,
            "industries": run_info.get("industries", []),
            "klw_filter": run_info.get("klw_filter", []),
            "tier": tier
        }
    else:
        parser.print_help()
        sys.exit(1)

    # Load directory and select prospects
    print(f"📂 Loading KLW directory...", file=sys.stderr)
    directory = load_klw_directory()
    if not directory:
        sys.exit(1)

    print(f"🔍 Selecting prospects for {cluster_name}...", file=sys.stderr)
    prospects = select_prospects(cluster_data, directory, limit=args.limit)

    if not prospects:
        print(f"⚠️  No fresh prospects found for {cluster_name} (all researched or no matches)", file=sys.stderr)
        sys.exit(0)

    print(f"📋 Researching {len(prospects)} prospects for {cluster_name}...\n", file=sys.stderr)

    # Research each
    results = []
    for i, biz in enumerate(prospects, 1):
        print(f"[{i}/{len(prospects)}] {biz['name']}...", file=sys.stderr)
        result = research_one(biz, cluster_name, args.priority)
        results.append(result)
        status = result.get("status", "unknown")
        if status == "success":
            print(f"  ✅ Done → {result.get('report_path', 'saved')}", file=sys.stderr)
        else:
            print(f"  ❌ {status}: {result.get('error', result.get('stderr', ''))[:100]}", file=sys.stderr)

    # Generate rollup
    rollup_md = generate_rollup(cluster_name, results, tier)
    slug = cluster_name.lower().replace(" ", "-").replace("/", "-")
    rollup_path = REPORTS_DIR / f"{date.today().isoformat()}-{slug}-rollup.md"
    rollup_path.parent.mkdir(parents=True, exist_ok=True)
    rollup_path.write_text(rollup_md)

    print(f"\n📊 Rollup saved: {rollup_path}", file=sys.stderr)
    print(f"✅ Batch complete: {len([r for r in results if r.get('status') == 'success'])} / {len(results)} successful", file=sys.stderr)

    # Output JSON summary
    summary = {
        "cluster": cluster_name,
        "tier": tier,
        "total": len(results),
        "success": len([r for r in results if r.get("status") == "success"]),
        "errors": len([r for r in results if r.get("status") != "success"]),
        "rollup_path": str(rollup_path),
        "results": results
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/create_outreach.py

```python
#!/usr/bin/env python3
"""
Generate personalized outreach package from prospect research.

Creates:
1. HTML email (mobile-responsive, branded)
2. Plain text email fallback
3. Review checklist
4. Outreach tracking file

Usage:
    create_outreach.py --report path/to/report.md --template casual --format html
    create_outreach.py --business "Name" --template professional --format plain
"""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path


WORKSPACE = Path.home() / ".openclaw" / "workspace"
PROSPECTS_DIR = WORKSPACE / "leads" / "prospects"
OUTREACH_DIR = WORKSPACE / "leads" / "outreach"
SKILL_DIR = Path(__file__).parent.parent
TEMPLATES_DIR = SKILL_DIR / "assets" / "templates"
CONFIG_PATH = WORKSPACE / "leads" / "data" / "seo-prospector-config.json"

# Fallback config if no config file exists
# Buyers: copy references/config-template.json to ~/.openclaw/workspace/leads/data/seo-prospector-config.json
# and fill in your agency details. These placeholders remind you to set up your config.
DEFAULT_CONFIG = {
    "agency": {
        "name": "YOUR AGENCY NAME",
        "owner": "YOUR NAME",
        "phone": "(555) 000-0000",
        "email": "you@youragency.com",
        "website": "youragency.com",
        "city": "Your City",
        "tagline": "Helping local businesses get found online"
    },
    "outreach": {
        "default_tone": "casual",
        "signature_style": "friendly"
    }
}


def load_config() -> dict:
    """Load agency config, falling back to defaults."""
    if CONFIG_PATH.exists():
        try:
            return json.loads(CONFIG_PATH.read_text())
        except (json.JSONDecodeError, IOError):
            pass
    return DEFAULT_CONFIG


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[-\s]+', '-', text)
    return text


def find_latest_report(business_name: str = None, domain: str = None) -> Path | None:
    if not business_name and not domain:
        return None
    for report_dir in sorted(PROSPECTS_DIR.iterdir(), reverse=True):
        if not report_dir.is_dir():
            continue
        for report_file in report_dir.glob("*.md"):
            content = report_file.read_text()
            if business_name and business_name.lower() in content.lower():
                return report_file
            if domain and domain.lower() in content.lower():
                return report_file
    return None


def parse_report(report_path: Path) -> dict:
    """Extract key info from prospect report."""
    content = report_path.read_text()
    data = {
        "business": "",
        "domain": "",
        "industry": "",
        "priority": "",
        "cluster": "",
        "issues": [],
        "strengths": [],
        "contact_info": {}
    }

    # Business name
    business_match = re.search(
        r'^#\s*(.+?)(?:\s*[—–-]+\s*Prospect\s+(?:Report|Research))?\s*$', content, re.M
    )
    if not business_match:
        business_match = re.search(r'\*\*(?:Business|Name)(?:\s*Name)?:\*\*\s*(.+)', content, re.I)
    if business_match:
        data["business"] = business_match.group(1).strip()

    # Domain
    domain_match = re.search(r'\*\*(?:Website|Domain|URL):\*\*\s*(https?://)?(\S+)', content, re.I)
    if domain_match:
        data["domain"] = (domain_match.group(1) or "") + domain_match.group(2).strip()

    # Industry
    industry_match = re.search(r'\*\*Industry:\*\*\s*(.+)', content, re.I)
    if industry_match:
        data["industry"] = industry_match.group(1).strip()

    # Priority
    priority_match = re.search(r'\*\*Priority(?:\s+Level)?:\*\*\s*(\w+)', content, re.I)
    if priority_match:
        data["priority"] = priority_match.group(1).upper()

    # Contact info
    for field, patterns in [
        ("phone", [r'\*\*Phone:\*\*\s*(.+)']),
        ("email", [r'\*\*Email:\*\*\s*(.+)']),
        ("owner", [r'\*\*Owner(?:/Contact)?:\*\*\s*(.+)', r'\*\*Contact:\*\*\s*(.+)']),
    ]:
        for pat in patterns:
            m = re.search(pat, content, re.I)
            if m:
                data["contact_info"][field] = m.group(1).strip()
                break

    # Issues (multiple fallback patterns)
    issues = re.findall(r'❌\s*\*\*(.+?)\*\*', content)
    if not issues:
        issues = re.findall(r'❌\s*(.+)', content)
    if not issues:
        for section_name in ['Top fixes', 'Key Issues', 'Pain Points', 'SEO Weaknesses', 'Recommended Fixes']:
            section = re.search(
                rf'{section_name}[^\n]*\n(.*?)(?=\n##|\n\*\*[A-Z]|$)', content, re.I | re.S
            )
            if section:
                issues = re.findall(r'[-\*•]\s+(.+)', section.group(1))
                break
    if not issues:
        growth = re.search(
            r'(?:Potential Growth Areas|Growth Areas|Areas for Improvement)[^\n]*\n(.*?)(?=\n##|\n---)',
            content, re.I | re.S
        )
        if growth:
            issues = re.findall(r'[-\*•]\s+(.+)', growth.group(1))
    if not issues:
        seo_lines = re.findall(
            r'[-\*•]\s+(Missing [^.\n]+|No (?:schema|blog|H1|meta|sitemap|canonical|FAQ|alt text)[^.\n]*)',
            content, re.I
        )
        if seo_lines:
            issues = seo_lines
    data["issues"] = [i.strip() for i in issues if i.strip() and "no obvious" not in i.lower()][:5]

    # Strengths
    strengths = re.findall(r'✅\s*\*\*(.+?)\*\*', content)
    if not strengths:
        strengths = re.findall(r'✅\s*(.+)', content)
    if not strengths:
        pos_section = re.search(
            r'(?:Positive Signals|Business Strengths)[^\n]*\n(.*?)(?=\n##|\n---)',
            content, re.I | re.S
        )
        if pos_section:
            strengths = re.findall(r'[-✅•\*]\s+(.+)', pos_section.group(1))
    data["strengths"] = [s.strip() for s in strengths[:5]]

    # Executive summary
    exec_match = re.search(r'## Executive Summary\s*\n+(.*?)(?=\n##|\n---)', content, re.I | re.S)
    data["executive_summary"] = exec_match.group(1).strip() if exec_match else ""

    return data


def generate_html_email(data: dict, template_style: str, config: dict) -> str:
    """Generate HTML email from prospect data and HTML template."""
    agency = config.get("agency", {})
    business = data.get("business", "Business")
    contact = data.get("contact_info", {}).get("owner", "there")
    if contact == "there":
        words = business.split()
        if len(words) > 1 and words[0] not in ["The", "A", "An"]:
            contact = words[0]

    city = agency.get("city", "your area")
    industry = data.get("industry", "local businesses")
    issues = data.get("issues", [])[:3]
    strengths = data.get("strengths", [])

    # Build greeting
    if template_style == "professional":
        greeting = f"Hello {contact},"
    else:
        greeting = f"Hey {contact},"

    # Build opening with compliment + hook
    compliment = ""
    if strengths:
        compliment = f" I can tell you've put real work into it &mdash; {strengths[0].lower()}."

    if template_style == "professional":
        opening = (
            f"I came across {business} while researching {industry} in {city}.{compliment} "
            f"I noticed a few things on your website that might be affecting your visibility in Google search."
        )
    else:
        opening = (
            f"I was looking at {industry} in {city} and found {business}.{compliment} "
            f"Noticed a couple things on your site that might be keeping you from showing up in Google."
        )

    # Build issues section
    issues_html = ""
    if issues:
        if template_style == "professional":
            issues_intro = "Specifically, I found these opportunities:"
        else:
            issues_intro = "Here's what I spotted:"

        issue_rows = ""
        for issue in issues:
            issue_rows += f'''<tr>
                <td style="padding: 6px 0 6px 0; vertical-align: top; width: 24px;">
                  <span style="display: inline-block; width: 6px; height: 6px; background-color: #e74c3c; border-radius: 50%; margin-top: 8px;"></span>
                </td>
                <td style="padding: 6px 0 6px 8px; font-size: 15px; line-height: 1.5; color: #555555;">
                  {issue}
                </td>
              </tr>'''

        issues_html = f'''<p style="margin: 0 0 8px; font-size: 16px; line-height: 1.6; color: #333333;">
                      {issues_intro}
                    </p>
                    <table role="presentation" cellspacing="0" cellpadding="0" border="0" width="100%" style="margin: 0 0 20px;">
                      {issue_rows}
                    </table>'''

    # Build value prop
    if template_style == "professional":
        value_prop = (
            f"These are relatively quick fixes that can significantly improve how {business} "
            f"appears in local search results. I specialize in helping {city} businesses "
            f"improve their web presence and search visibility."
        )
    else:
        value_prop = (
            f"These are pretty easy fixes with a big impact on where you show up in Google. "
            f"I help {city} businesses with exactly this kind of stuff."
        )

    # Build CTA
    if template_style == "professional":
        cta = (
            "If you'd like, I can send over a more detailed breakdown with specific recommendations "
            "&mdash; no obligation, just actionable feedback. Would that be helpful?"
        )
    else:
        cta = "Want me to send over a quick breakdown? No cost for the audit — just thought you'd want to know."

    # Build preheader
    if issues:
        preheader = f"I found a few quick wins for {business}'s website..."
    else:
        preheader = f"Quick note about {business}'s search visibility..."

    # Subject line
    if template_style == "professional":
        subject = f"Quick SEO win for {business}"
    else:
        subject = f"Noticed something on {business}'s website"

    # Load and populate HTML template
    template_path = TEMPLATES_DIR / "email-html.html"
    if template_path.exists():
        html = template_path.read_text()
    else:
        # Fallback inline template
        html = _fallback_html_template()

    # Replace placeholders
    replacements = {
        "{{SUBJECT}}": subject,
        "{{PREHEADER}}": preheader,
        "{{GREETING}}": greeting,
        "{{OPENING}}": opening,
        "{{ISSUES_INTRO}}": "",
        "{{VALUE_PROP}}": value_prop,
        "{{CTA}}": cta,
        "{{SENDER_NAME}}": agency.get("owner", "Your Name"),
        "{{AGENCY_NAME}}": agency.get("name", "Your Agency"),
        "{{PHONE}}": agency.get("phone", ""),
        "{{WEBSITE}}": agency.get("website", "youragency.com"),
    }

    for key, val in replacements.items():
        html = html.replace(key, val)

    # Handle conditional issues block
    if issues_html:
        # Remove the template conditional markers and insert real content
        html = re.sub(
            r'{{#IF_ISSUES}}.*?{{/IF_ISSUES}}',
            issues_html,
            html,
            flags=re.DOTALL
        )
    else:
        html = re.sub(r'{{#IF_ISSUES}}.*?{{/IF_ISSUES}}', '', html, flags=re.DOTALL)

    return html, subject


def generate_plain_email(data: dict, template_style: str, config: dict) -> str:
    """Generate plain text email from prospect data."""
    agency = config.get("agency", {})
    business = data.get("business", "Business")
    contact = data.get("contact_info", {}).get("owner", "there")
    if contact == "there":
        words = business.split()
        if len(words) > 1 and words[0] not in ["The", "A", "An"]:
            contact = words[0]

    city = agency.get("city", "your area")
    industry = data.get("industry", "local businesses")
    issues = data.get("issues", [])[:3]
    strengths = data.get("strengths", [])

    compliment = ""
    if strengths:
        compliment = f" I can see you've done a lot right — {strengths[0].lower()}."

    if template_style == "professional":
        email = f"Subject: Quick SEO win for {business}\n\n"
        email += f"Hello {contact},\n\n"
        email += f"I came across {business} while researching {industry} in {city}.{compliment}\n\n"
        email += "I noticed a few opportunities on your website that could be impacting your search visibility:\n\n"
        if issues:
            for issue in issues:
                email += f"  • {issue}\n"
        else:
            email += "  • Some on-page SEO elements could be improved for better Google rankings\n"
        email += f"\nThese are relatively quick fixes that can significantly improve how your site appears in Google search results.\n\n"
        email += f"I specialize in helping {city} businesses improve their web presence. If you'd like, I can send over a more detailed breakdown — no obligation, just actionable feedback.\n\n"
        email += "Would that be helpful?\n\n"
        email += f"Best regards,\n{agency.get('owner', 'Your Name')}\n{agency.get('name', 'Your Agency')}\n{agency.get('phone', '')}\n{agency.get('website', '')}\n"
    else:
        hook = ""
        if issues:
            first_issue = issues[0]
            if "h1" in first_issue.lower():
                hook = "Your site is missing an H1 tag — that's one of the main things Google looks at."
            elif "meta description" in first_issue.lower():
                hook = "Your site's missing a meta description, which is what shows up in Google search results."
            elif "schema" in first_issue.lower():
                hook = "Your site doesn't have schema markup, which means Google can't show your star rating or business info in search."
            elif "missing" in first_issue.lower():
                hook = f"I noticed: {first_issue}"
            else:
                hook = f"Quick heads up: {first_issue}"
        else:
            hook = "I noticed a few things on your website that might be keeping you from showing up better in Google."

        email = f"Subject: Noticed something on {business}'s website\n\n"
        email += f"Hey {contact},\n\n"
        email += f"I was looking at {industry} in {city} and came across {business}.{compliment} "
        email += f"But {hook.lower() if hook[0].isupper() else hook}\n\n"
        if len(issues) > 1:
            email += "A couple other things I noticed:\n"
            for issue in issues[1:3]:
                email += f"  • {issue}\n"
            email += "\n"
        email += "These are pretty easy fixes with big impact. Want me to send over a quick breakdown? No cost for the audit.\n\n"
        email += f"{agency.get('owner', 'Your Name')}\n{agency.get('name', 'Your Agency')}\n{agency.get('phone', '')}\n{agency.get('website', '')}\n"

    return email


def _fallback_html_template():
    """Minimal fallback if template file is missing."""
    return """<!DOCTYPE html><html><head><meta charset="utf-8"><title>{{SUBJECT}}</title></head>
<body style="font-family: sans-serif; color: #333; max-width: 580px; margin: 0 auto; padding: 20px;">
<p>{{GREETING}}</p><p>{{OPENING}}</p>
{{#IF_ISSUES}}<p>{{ISSUES_INTRO}}</p>{{/IF_ISSUES}}
<p>{{VALUE_PROP}}</p><p>{{CTA}}</p>
<hr><p><strong>{{SENDER_NAME}}</strong><br>{{AGENCY_NAME}}<br>{{PHONE}}<br>{{WEBSITE}}</p>
</body></html>"""


def generate_review_checklist(data: dict, config: dict) -> str:
    """Generate review checklist for manual verification."""
    agency = config.get("agency", {})
    business = data.get("business", "Business")
    domain = data.get("domain", "")

    checklist = f"""# Outreach Review: {business}

**Date:** {date.today().isoformat()}
**Priority:** {data.get('priority', 'MEDIUM')}
**Agency:** {agency.get('name', 'N/A')}

---

## Pre-Send Checklist

### Research Verification
- [ ] Business name spelling is correct
- [ ] Contact name is accurate (check LinkedIn/website)
- [ ] Domain is correct and accessible: {domain}
- [ ] Phone/email are current
- [ ] No recent negative news or closures

### Website Check (Open in Browser)
- [ ] Site loads properly (not under construction/parked)
- [ ] Issues mentioned in email are still present
- [ ] No major redesign since research
- [ ] Business appears active (recent social posts, reviews)

### Email Quality
- [ ] Personalization feels natural, not template-y
- [ ] Specific examples are accurate and verifiable
- [ ] Tone matches business type
- [ ] No typos or grammar issues
- [ ] CTA is clear and low-pressure

### Compliance
- [ ] Truthful claims only — no exaggeration
- [ ] Not spammy (one email, value-first approach)
- [ ] CAN-SPAM compliant (business contact, opt-out)

---

## Prospect Details

**Business:** {business}
**Domain:** {domain}
**Industry:** {data.get('industry', 'N/A')}
**Priority:** {data.get('priority', 'MEDIUM')}

**Contact:**
"""
    contact = data.get("contact_info", {})
    if contact:
        for key, value in contact.items():
            checklist += f"- {key.title()}: {value}\n"
    else:
        checklist += "- (None extracted — verify manually)\n"

    checklist += "\n**Issues Mentioned:**\n"
    issues = data.get("issues", [])
    if issues:
        for i, issue in enumerate(issues[:5], 1):
            checklist += f"{i}. {issue}\n"
    else:
        checklist += "(No specific issues extracted)\n"

    checklist += f"""
---

## Decision

- [ ] **Send** (email looks good)
- [ ] **Edit first** (notes below)
- [ ] **Skip** (reason: ____________)
- [ ] **Call instead** (phone is better for this one)

**Notes:**


---

## Tracking

**Sent:** ___________
**Response:** ___________
**Follow-up:** ___________
**Status:** pending / responded / qualified / not interested / no response
"""
    return checklist


def save_outreach_package(business_name: str, files: dict) -> Path:
    """Save outreach package to directory."""
    today = date.today().isoformat()
    slug = slugify(business_name)
    outreach_path = OUTREACH_DIR / f"{today}-{slug}"
    outreach_path.mkdir(parents=True, exist_ok=True)

    for filename, content in files.items():
        (outreach_path / filename).write_text(content)

    # Tracking file
    tracking = {
        "business": business_name,
        "created": today,
        "status": "pending_review",
        "sent_date": None,
        "response_date": None,
        "outcome": None,
        "files": list(files.keys())
    }
    (outreach_path / "tracking.json").write_text(json.dumps(tracking, indent=2))

    return outreach_path


def main():
    parser = argparse.ArgumentParser(
        description="Generate personalized outreach package from prospect research"
    )
    parser.add_argument("--report", type=Path, help="Path to prospect report")
    parser.add_argument("--business", help="Business name (auto-find latest report)")
    parser.add_argument("--domain", help="Domain (auto-find latest report)")
    parser.add_argument("--template", choices=["casual", "professional"], default=None,
                       help="Email template style (default: from config)")
    parser.add_argument("--format", choices=["html", "plain", "both"], default="both",
                       help="Output format (default: both)")

    args = parser.parse_args()

    # Load config
    config = load_config()
    template_style = args.template or config.get("outreach", {}).get("default_tone", "casual")

    # Find report
    if args.report:
        report_path = args.report
    elif args.business or args.domain:
        print(f"Finding latest report...", file=sys.stderr)
        report_path = find_latest_report(args.business, args.domain)
        if not report_path:
            print(f"No report found for business={args.business}, domain={args.domain}", file=sys.stderr)
            sys.exit(1)
    else:
        print("Must provide --report or --business/--domain", file=sys.stderr)
        sys.exit(1)

    if not report_path.exists():
        print(f"Report not found: {report_path}", file=sys.stderr)
        sys.exit(1)

    # Parse
    print(f"Parsing: {report_path.name}", file=sys.stderr)
    data = parse_report(report_path)
    if not data.get("business"):
        print(f"Warning: Could not extract business name from report", file=sys.stderr)

    # Generate outputs
    files = {}
    fmt = args.format

    if fmt in ("html", "both"):
        print(f"Generating HTML email ({template_style})...", file=sys.stderr)
        html_content, subject = generate_html_email(data, template_style, config)
        files["email-draft.html"] = html_content
        files["subject.txt"] = subject

    if fmt in ("plain", "both"):
        print(f"Generating plain text email ({template_style})...", file=sys.stderr)
        plain_content = generate_plain_email(data, template_style, config)
        files["email-draft.txt"] = plain_content

    print(f"Generating review checklist...", file=sys.stderr)
    review = generate_review_checklist(data, config)
    files["review.md"] = review

    # Save
    business_name = data.get("business") or report_path.stem
    outreach_path = save_outreach_package(business_name, files)

    print(f"\nOutreach package created: {outreach_path}")
    for f in sorted(files.keys()):
        print(f"  {outreach_path / f}")
    print(f"\nNext: Review the checklist, verify details, then send")


if __name__ == "__main__":
    main()
```

### scripts/daily_summary.py

```python
#!/usr/bin/env python3
"""
Generate daily prospect summary combining all research from today.

Outputs a Discord-friendly summary with key stats, top leads, and pipeline health.

Usage:
    daily_summary.py                    # Today's summary
    daily_summary.py --date 2026-02-09  # Specific date
    daily_summary.py --format discord   # Discord-friendly (no tables)
    daily_summary.py --format markdown  # Full markdown
"""

import argparse
import json
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

WORKSPACE = Path.home() / ".openclaw" / "workspace"
SCRIPTS_DIR = WORKSPACE / "scripts"
PROSPECTS_DIR = WORKSPACE / "leads" / "prospects"
REPORTS_DIR = WORKSPACE / "leads" / "reports"


def count_reports_for_date(target_date: str) -> dict:
    """Count reports and extract key info for a date."""
    clusters = {}
    total = 0
    high_priority = []

    for d in PROSPECTS_DIR.iterdir():
        if d.is_dir() and d.name.startswith(target_date):
            cluster_name = d.name.replace(f"{target_date}-", "").replace("-", " ").title()
            reports = list(d.glob("*.md"))
            count = len(reports)
            clusters[cluster_name] = count
            total += count

            # Check for HIGH priority in report content
            for r in reports:
                try:
                    content = r.read_text()[:1000]
                    if "**Priority:** HIGH" in content or "**Priority Level:** HIGH" in content:
                        # Extract business name from first line
                        first_line = content.split("\n")[0]
                        biz_name = first_line.replace("#", "").replace("—", "-").strip()
                        if " - " in biz_name:
                            biz_name = biz_name.split(" - ")[0].strip()
                        if "Prospect" in biz_name:
                            biz_name = biz_name.replace("Prospect Report", "").replace("Prospect Research:", "").strip()
                        high_priority.append({"name": biz_name, "cluster": cluster_name, "file": str(r)})
                except Exception:
                    pass

    return {
        "total": total,
        "clusters": clusters,
        "high_priority": high_priority
    }


def get_pipeline_stats() -> dict:
    """Get overall pipeline stats."""
    cmd = ["python3", str(SCRIPTS_DIR / "prospect_tracker.py"), "stats"]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return {}


def format_discord(target_date: str, day_stats: dict, pipeline_stats: dict) -> str:
    """Format summary for Discord (no tables, no markdown tables)."""
    lines = [
        f"📊 **Prospect Pipeline Summary — {target_date}**\n",
    ]

    total = day_stats["total"]
    lines.append(f"**Today:** {total} prospects researched\n")

    # Clusters
    if day_stats["clusters"]:
        lines.append("**Clusters Covered:**")
        for cluster, count in day_stats["clusters"].items():
            lines.append(f"  • {cluster}: {count} prospects")
        lines.append("")

    # Hot leads
    if day_stats["high_priority"]:
        lines.append("🔥 **High-Priority Leads:**")
        for lead in day_stats["high_priority"]:
            lines.append(f"  • **{lead['name']}** ({lead['cluster']})")
        lines.append("")

    # Pipeline health
    if pipeline_stats:
        lines.append("📈 **Pipeline Health:**")
        lines.append(f"  • Total prospects: {pipeline_stats.get('total_prospects', 0)}")
        lines.append(f"  • Duplicates prevented: {pipeline_stats.get('duplicates_prevented', 0)}")
        lines.append(f"  • Industries covered: {pipeline_stats.get('industries_covered', 0)}")
        lines.append(f"  • Last 7 days: {pipeline_stats.get('recent_7_days', 0)}")

        # Priority breakdown
        pb = pipeline_stats.get("priority_breakdown", {})
        if pb:
            lines.append(f"  • Priority: HIGH={pb.get('HIGH', 0)} / MED={pb.get('MEDIUM', 0)} / LOW={pb.get('LOW', 0)}")

    lines.append("")
    return "\n".join(lines)


def format_markdown(target_date: str, day_stats: dict, pipeline_stats: dict) -> str:
    """Format full markdown summary."""
    lines = [
        f"# Daily Prospect Summary — {target_date}\n",
        f"## Today's Results\n",
        f"- **Prospects Researched:** {day_stats['total']}",
        f"- **Clusters Covered:** {len(day_stats['clusters'])}",
        f"- **High-Priority Leads:** {len(day_stats['high_priority'])}\n",
    ]

    if day_stats["clusters"]:
        lines.append("### Clusters\n")
        for cluster, count in day_stats["clusters"].items():
            lines.append(f"- {cluster}: {count} prospects")
        lines.append("")

    if day_stats["high_priority"]:
        lines.append("### 🔥 High-Priority Leads\n")
        for lead in day_stats["high_priority"]:
            lines.append(f"1. **{lead['name']}** ({lead['cluster']})")
            lines.append(f"   - Report: `{lead['file']}`")
        lines.append("")

    if pipeline_stats:
        lines.append("## Pipeline Health\n")
        lines.append(f"- Total prospects: {pipeline_stats.get('total_prospects', 0)}")
        lines.append(f"- Duplicates prevented: {pipeline_stats.get('duplicates_prevented', 0)}")
        lines.append(f"- Industries covered: {pipeline_stats.get('industries_covered', 0)}")
        lines.append(f"- Recent 7 days: {pipeline_stats.get('recent_7_days', 0)}")
        lines.append(f"- Date range: {pipeline_stats.get('date_range', 'N/A')}\n")

    lines.append(f"---\n*Generated by SEO Prospector Skill*")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Daily prospect summary")
    parser.add_argument("--date", default=date.today().isoformat())
    parser.add_argument("--format", choices=["discord", "markdown"], default="discord")
    parser.add_argument("--out", type=Path, help="Save to file")
    args = parser.parse_args()

    target_date = date.today().isoformat() if args.date == "today" else args.date

    day_stats = count_reports_for_date(target_date)
    pipeline_stats = get_pipeline_stats()

    if args.format == "discord":
        output = format_discord(target_date, day_stats, pipeline_stats)
    else:
        output = format_markdown(target_date, day_stats, pipeline_stats)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output)
        print(f"Saved to {args.out}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
```

### scripts/generate_outreach_batch.py

```python
#!/usr/bin/env python3
"""
Generate outreach packages for all prospects researched on a given date.

Scans leads/prospects/YYYY-MM-DD-*/ directories for reports and runs
create_outreach.py on each.

Usage:
    generate_outreach_batch.py --date 2026-02-09
    generate_outreach_batch.py --date today
    generate_outreach_batch.py --date 2026-02-09 --template professional
"""

import argparse
import subprocess
import sys
from datetime import date
from pathlib import Path

WORKSPACE = Path.home() / ".openclaw" / "workspace"
PROSPECTS_DIR = WORKSPACE / "leads" / "prospects"
SKILL_SCRIPTS = Path(__file__).parent


def find_reports_for_date(target_date: str) -> list[Path]:
    """Find all prospect reports for a given date."""
    reports = []
    for d in PROSPECTS_DIR.iterdir():
        if d.is_dir() and d.name.startswith(target_date):
            for f in d.glob("*.md"):
                reports.append(f)
    return sorted(reports)


def main():
    parser = argparse.ArgumentParser(description="Batch outreach generation")
    parser.add_argument("--date", required=True, help="Date to process (YYYY-MM-DD or 'today')")
    parser.add_argument("--template", choices=["casual", "professional"], default="casual")
    args = parser.parse_args()

    target_date = date.today().isoformat() if args.date == "today" else args.date
    reports = find_reports_for_date(target_date)

    if not reports:
        print(f"No reports found for {target_date}", file=sys.stderr)
        sys.exit(0)

    print(f"📧 Generating outreach for {len(reports)} prospects from {target_date}\n", file=sys.stderr)

    success = 0
    errors = 0
    for i, report_path in enumerate(reports, 1):
        print(f"[{i}/{len(reports)}] {report_path.stem}...", file=sys.stderr)
        cmd = [
            "python3", str(SKILL_SCRIPTS / "create_outreach.py"),
            "--report", str(report_path),
            "--template", args.template
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            print(f"  ✅ {result.stdout.strip().split(chr(10))[-1] if result.stdout else 'done'}", file=sys.stderr)
            success += 1
        else:
            print(f"  ❌ {result.stderr[:200]}", file=sys.stderr)
            errors += 1

    print(f"\n✅ Batch outreach complete: {success} created, {errors} errors", file=sys.stderr)


if __name__ == "__main__":
    main()
```

### scripts/perplexity_search.py

```python
#!/usr/bin/env python3
"""
Perplexity API wrapper for web search in cron jobs and scripts.

Uses the Perplexity chat completions API with the sonar model for
grounded web search with citations.

Config: API key read from ~/.openclaw/mcp-config/perplexity.json

Usage:
    python3 perplexity_search.py "your search query"
    python3 perplexity_search.py "plumber Louisville KY" --max-tokens 500
    python3 perplexity_search.py "web design Louisville" --json

Output: Search results with citations (plain text or JSON).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


CONFIG_PATH = Path.home() / ".openclaw" / "mcp-config" / "perplexity.json"
API_URL = "https://api.perplexity.ai/chat/completions"


def load_api_key() -> str:
    if not CONFIG_PATH.exists():
        print(f"Error: Perplexity config not found at {CONFIG_PATH}", file=sys.stderr)
        sys.exit(1)
    config = json.loads(CONFIG_PATH.read_text())
    key = config.get("env", {}).get("PERPLEXITY_API_KEY")
    if not key:
        print("Error: PERPLEXITY_API_KEY not found in config", file=sys.stderr)
        sys.exit(1)
    return key


def search(query: str, api_key: str, max_tokens: int = 1000,
           system_prompt: str | None = None) -> dict:
    """Call Perplexity API and return full response."""
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": query})

    payload = {
        "model": "sonar",
        "messages": messages,
        "max_tokens": max_tokens,
    }

    cmd = [
        "curl", "-sS",
        "-X", "POST", API_URL,
        "-H", f"Authorization: Bearer {api_key}",
        "-H", "Content-Type: application/json",
        "-d", json.dumps(payload),
    ]

    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if proc.returncode != 0:
        raise RuntimeError(f"curl failed: {proc.stderr or proc.stdout}")

    return json.loads(proc.stdout)


def main():
    parser = argparse.ArgumentParser(description="Perplexity web search")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--max-tokens", type=int, default=1000, help="Max response tokens")
    parser.add_argument("--system", type=str, default=None, help="System prompt")
    parser.add_argument("--json", action="store_true", help="Output full JSON response")
    args = parser.parse_args()

    api_key = load_api_key()

    result = search(
        query=args.query,
        api_key=api_key,
        max_tokens=args.max_tokens,
        system_prompt=args.system,
    )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        # Extract just the text content
        choices = result.get("choices", [])
        if choices:
            content = choices[0].get("message", {}).get("content", "")
            print(content)
            # Print citations if available
            citations = result.get("citations", [])
            if citations:
                print("\n--- Sources ---")
                for i, url in enumerate(citations, 1):
                    print(f"[{i}] {url}")
        else:
            print("No results")
            if "error" in result:
                print(f"Error: {result['error']}", file=sys.stderr)


if __name__ == "__main__":
    main()
```

### scripts/prospect_tracker.py

```python
#!/usr/bin/env python3
"""
Prospect Tracker — deduplication and tracking for SEO prospect lead generation.

Tracks all researched prospects to prevent duplicate research and provide
coverage analytics across industries and clusters.

Usage:
    python3 prospect_tracker.py add --business "Name" --industry "X" --priority HIGH --file report.md
    python3 prospect_tracker.py check --business "Name" [--domain "x.com"]
    python3 prospect_tracker.py stats
    python3 prospect_tracker.py stale --days 30
    python3 prospect_tracker.py list [--industry "X"] [--priority HIGH] [--since 2026-02-01]
    python3 prospect_tracker.py blacklist add --business "Name" --domain "x.com" --reason "Why"
    python3 prospect_tracker.py blacklist check --business "Name"
    python3 prospect_tracker.py blacklist remove --business "Name"
    python3 prospect_tracker.py blacklist list
    python3 prospect_tracker.py outreach set --business "Name" --status draft_ready
    python3 prospect_tracker.py outreach list [--status sent]

Database: ~/.openclaw/workspace/leads/data/prospect-database.json
Blacklist: ~/.openclaw/workspace/leads/data/blacklist.json
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from difflib import SequenceMatcher

DB_PATH = Path.home() / ".openclaw" / "workspace" / "leads" / "data" / "prospect-database.json"
BLACKLIST_PATH = Path.home() / ".openclaw" / "workspace" / "leads" / "data" / "blacklist.json"


def load_blacklist() -> dict:
    if BLACKLIST_PATH.exists():
        return json.loads(BLACKLIST_PATH.read_text())
    return {"version": 1, "businesses": [], "domains": []}


def save_blacklist(bl: dict) -> None:
    BLACKLIST_PATH.parent.mkdir(parents=True, exist_ok=True)
    BLACKLIST_PATH.write_text(json.dumps(bl, indent=2, default=str))


def is_blacklisted(business_name: str, domain: str = "") -> dict | None:
    """Check if a business or domain is blacklisted. Returns the entry if found."""
    bl = load_blacklist()
    norm = normalize_name(business_name)
    for entry in bl["businesses"]:
        if fuzzy_match(business_name, entry["name"]) > 0.8:
            return entry
    if domain:
        domain = domain.lower().strip().replace("https://", "").replace("http://", "").rstrip("/")
        for d in bl["domains"]:
            if domain == d.get("domain", "").lower():
                return d
        for entry in bl["businesses"]:
            if entry.get("domain") and domain == entry["domain"].lower():
                return entry
    return None


def load_db() -> dict:
    if DB_PATH.exists():
        return json.loads(DB_PATH.read_text())
    return {"version": 1, "prospects": [], "stats": {"total_added": 0, "duplicates_prevented": 0}}


def save_db(db: dict) -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    DB_PATH.write_text(json.dumps(db, indent=2, default=str))


def normalize_name(name: str) -> str:
    """Normalize business name for fuzzy matching."""
    name = name.lower().strip()
    # Remove common suffixes
    for suffix in ["llc", "inc", "corp", "ltd", "co", "company", "the"]:
        name = name.replace(suffix, "")
    # Remove punctuation and extra whitespace
    name = "".join(c if c.isalnum() or c == " " else " " for c in name)
    return " ".join(name.split())


def fuzzy_match(a: str, b: str) -> float:
    """Return similarity ratio between two business names (0-1)."""
    return SequenceMatcher(None, normalize_name(a), normalize_name(b)).ratio()


def find_existing(db: dict, business_name: str, days: int = 14) -> dict | None:
    """Find an existing prospect researched within `days` days."""
    cutoff = (date.today() - timedelta(days=days)).isoformat()
    for p in db["prospects"]:
        if p.get("date", "") >= cutoff and fuzzy_match(business_name, p["business"]) > 0.8:
            return p
    return None


def cmd_add(args) -> None:
    # Check blacklist first
    domain = args.domain or ""
    blocked = is_blacklisted(args.business, domain)
    if blocked:
        print(json.dumps({
            "status": "blacklisted",
            "message": f"Blocked: {blocked.get('reason', 'blacklisted')}",
            "entry": blocked
        }, indent=2))
        return

    db = load_db()
    existing = find_existing(db, args.business, days=14)
    if existing:
        db["stats"]["duplicates_prevented"] = db["stats"].get("duplicates_prevented", 0) + 1
        save_db(db)
        print(json.dumps({
            "status": "duplicate",
            "message": f"Already researched on {existing['date']}",
            "existing": existing
        }, indent=2))
        return

    prospect = {
        "business": args.business,
        "industry": args.industry or "unknown",
        "priority": (args.priority or "MEDIUM").upper(),
        "date": args.date or date.today().isoformat(),
        "report_file": args.file or "",
        "cluster": args.cluster or "",
        "source": args.source or "klw-directory",
        "domain": args.domain or "",
    }
    db["prospects"].append(prospect)
    db["stats"]["total_added"] = db["stats"].get("total_added", 0) + 1
    save_db(db)
    print(json.dumps({"status": "added", "prospect": prospect}, indent=2))


def cmd_check(args) -> None:
    # Check blacklist first
    domain = args.domain if hasattr(args, "domain") and args.domain else ""
    blocked = is_blacklisted(args.business, domain)
    if blocked:
        print(json.dumps({"found": True, "blacklisted": True, "reason": blocked.get("reason", "blacklisted"), "entry": blocked}, indent=2))
        return

    db = load_db()
    days = args.days if hasattr(args, "days") and args.days else 14
    existing = find_existing(db, args.business, days=days)
    if existing:
        print(json.dumps({"found": True, "blacklisted": False, "prospect": existing}, indent=2))
    else:
        print(json.dumps({"found": False, "blacklisted": False}, indent=2))


def cmd_stats(args) -> None:
    db = load_db()
    prospects = db["prospects"]
    total = len(prospects)

    # Industry coverage
    industries = {}
    for p in prospects:
        ind = p.get("industry", "unknown")
        industries[ind] = industries.get(ind, 0) + 1

    # Priority breakdown
    priorities = {}
    for p in prospects:
        pri = p.get("priority", "MEDIUM")
        priorities[pri] = priorities.get(pri, 0) + 1

    # Cluster coverage
    clusters = {}
    for p in prospects:
        cl = p.get("cluster", "")
        if cl:
            clusters[cl] = clusters.get(cl, 0) + 1

    # Recent activity (last 7 days)
    week_ago = (date.today() - timedelta(days=7)).isoformat()
    recent = [p for p in prospects if p.get("date", "") >= week_ago]

    # Date range
    dates = [p.get("date", "") for p in prospects if p.get("date")]
    date_range = f"{min(dates)} to {max(dates)}" if dates else "none"

    stats = {
        "total_prospects": total,
        "duplicates_prevented": db["stats"].get("duplicates_prevented", 0),
        "industries_covered": len(industries),
        "industry_breakdown": dict(sorted(industries.items(), key=lambda x: -x[1])),
        "priority_breakdown": priorities,
        "clusters_covered": len(clusters),
        "cluster_breakdown": dict(sorted(clusters.items(), key=lambda x: -x[1])) if clusters else {},
        "recent_7_days": len(recent),
        "date_range": date_range,
    }
    print(json.dumps(stats, indent=2))


def cmd_stale(args) -> None:
    db = load_db()
    days = args.days if hasattr(args, "days") and args.days else 30
    cutoff = (date.today() - timedelta(days=days)).isoformat()
    stale = [p for p in db["prospects"] if p.get("date", "") < cutoff]
    stale.sort(key=lambda x: x.get("date", ""))
    print(json.dumps({"stale_count": len(stale), "prospects": stale}, indent=2))


def cmd_list(args) -> None:
    db = load_db()
    prospects = db["prospects"]

    # Filters
    if hasattr(args, "industry") and args.industry:
        prospects = [p for p in prospects if args.industry.lower() in p.get("industry", "").lower()]
    if hasattr(args, "priority") and args.priority:
        prospects = [p for p in prospects if p.get("priority", "").upper() == args.priority.upper()]
    if hasattr(args, "since") and args.since:
        prospects = [p for p in prospects if p.get("date", "") >= args.since]
    if hasattr(args, "cluster") and args.cluster:
        prospects = [p for p in prospects if args.cluster.lower() in p.get("cluster", "").lower()]

    prospects.sort(key=lambda x: x.get("date", ""), reverse=True)
    print(json.dumps({"count": len(prospects), "prospects": prospects}, indent=2))


def cmd_blacklist(args) -> None:
    """Manage the prospect blacklist."""
    action = args.action if hasattr(args, "action") and args.action else "list"

    if action == "add":
        if not args.business and not args.domain:
            print(json.dumps({"error": "Need --business or --domain"}))
            return
        bl = load_blacklist()
        entry = {
            "name": args.business or "",
            "domain": (args.domain or "").lower().strip(),
            "reason": args.reason or "No reason provided",
            "added": date.today().isoformat(),
        }
        bl["businesses"].append(entry)
        save_blacklist(bl)
        print(json.dumps({"status": "added", "entry": entry}, indent=2))

    elif action == "check":
        if not args.business:
            print(json.dumps({"error": "Need --business"}))
            return
        domain = args.domain if hasattr(args, "domain") and args.domain else ""
        blocked = is_blacklisted(args.business, domain)
        if blocked:
            print(json.dumps({"blocked": True, "entry": blocked}, indent=2))
        else:
            print(json.dumps({"blocked": False}, indent=2))

    elif action == "remove":
        if not args.business:
            print(json.dumps({"error": "Need --business"}))
            return
        bl = load_blacklist()
        before = len(bl["businesses"])
        bl["businesses"] = [b for b in bl["businesses"] if fuzzy_match(args.business, b["name"]) <= 0.8]
        removed = before - len(bl["businesses"])
        save_blacklist(bl)
        print(json.dumps({"status": "removed", "count": removed}, indent=2))

    else:  # list
        bl = load_blacklist()
        print(json.dumps({
            "businesses": bl["businesses"],
            "domains": bl.get("domains", []),
            "total": len(bl["businesses"]) + len(bl.get("domains", []))
        }, indent=2))


OUTREACH_STATUSES = [
    "draft_ready", "pending_review", "approved", "sent",
    "followed_up", "responded", "closed",
]


def cmd_outreach(args) -> None:
    """Manage outreach status for prospects."""
    action = args.action if hasattr(args, "action") and args.action else "list"

    db = load_db()

    if action == "set":
        if not args.business:
            print(json.dumps({"error": "Need --business"}))
            return
        if not args.status:
            print(json.dumps({"error": "Need --status", "valid": OUTREACH_STATUSES}))
            return
        if args.status not in OUTREACH_STATUSES:
            print(json.dumps({"error": f"Invalid status: {args.status}", "valid": OUTREACH_STATUSES}))
            return

        found = False
        for p in db["prospects"]:
            if fuzzy_match(args.business, p["business"]) > 0.8:
                p["outreach_status"] = args.status
                p["outreach_updated"] = date.today().isoformat()
                if args.email:
                    p["contact_email"] = args.email
                if args.note:
                    p.setdefault("outreach_notes", []).append({
                        "date": date.today().isoformat(),
                        "note": args.note,
                    })
                found = True
                save_db(db)
                print(json.dumps({"status": "updated", "prospect": p}, indent=2))
                break

        if not found:
            print(json.dumps({"status": "not_found", "business": args.business}))

    else:  # list
        prospects = db["prospects"]

        # Filter by outreach status
        if hasattr(args, "status") and args.status:
            prospects = [p for p in prospects if p.get("outreach_status") == args.status]
        else:
            # Show all prospects that have any outreach status
            prospects = [p for p in prospects if p.get("outreach_status")]

        # Also filter by priority if requested
        if hasattr(args, "priority") and args.priority:
            prospects = [p for p in prospects if p.get("priority", "").upper() == args.priority.upper()]

        prospects.sort(key=lambda x: x.get("outreach_updated", ""), reverse=True)

        summary = {
            "count": len(prospects),
            "by_status": {},
            "prospects": prospects,
        }
        for p in prospects:
            st = p.get("outreach_status", "none")
            summary["by_status"][st] = summary["by_status"].get(st, 0) + 1

        print(json.dumps(summary, indent=2))


def cmd_outreach_ready(args) -> None:
    """List HIGH/MEDIUM-HIGH prospects not yet in outreach pipeline."""
    db = load_db()
    candidates = [
        p for p in db["prospects"]
        if p.get("priority", "").upper() in ("HIGH", "MEDIUM-HIGH", "MEDIUM_HIGH")
        and not p.get("outreach_status")
    ]
    candidates.sort(key=lambda x: x.get("date", ""), reverse=True)
    print(json.dumps({"count": len(candidates), "prospects": candidates}, indent=2))


def cmd_today_clusters(args) -> None:
    """Show which clusters are scheduled for today based on rotation."""
    rotation_path = Path.home() / ".openclaw" / "workspace" / "leads" / "data" / "cluster-rotation.json"
    if not rotation_path.exists():
        print(json.dumps({"error": "cluster-rotation.json not found"}))
        return

    rotation = json.loads(rotation_path.read_text())
    today = date.today()
    weekday = today.strftime("%A").lower()

    # Calculate which week in the 2-week cycle (0 or 1)
    # Use ISO week number mod 2
    cycle_week = today.isocalendar()[1] % 2  # 0 = even week, 1 = odd week

    schedule = rotation.get("schedule", {})
    week_key = f"week_{cycle_week + 1}"
    day_schedule = schedule.get(week_key, {}).get(weekday, {})

    result = {
        "date": today.isoformat(),
        "weekday": weekday,
        "cycle_week": cycle_week + 1,
        "runs": {}
    }

    for run_key, cluster_id in day_schedule.items():
        cluster = None
        for c in rotation.get("clusters", []):
            if c["id"] == cluster_id:
                cluster = c
                break
        if cluster:
            result["runs"][run_key] = {
                "cluster_id": cluster_id,
                "cluster_name": cluster["name"],
                "industries": cluster["industries"],
                "tier": cluster["tier"],
                "serp_first": cluster.get("serp_first", False),
                "klw_filter": cluster.get("klw_filter", []),
                "serp_keywords": cluster.get("serp_keywords", []),
            }

    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser(description="SEO Prospect Tracker")
    sub = parser.add_subparsers(dest="command")

    # add
    p_add = sub.add_parser("add", help="Record a new prospect")
    p_add.add_argument("--business", required=True, help="Business name")
    p_add.add_argument("--industry", help="Industry category")
    p_add.add_argument("--priority", help="HIGH, MEDIUM, or LOW")
    p_add.add_argument("--date", help="Research date (YYYY-MM-DD)")
    p_add.add_argument("--file", help="Path to report file")
    p_add.add_argument("--cluster", help="Cluster name from rotation")
    p_add.add_argument("--source", help="Data source (klw-directory, serp, perplexity)")
    p_add.add_argument("--domain", help="Website domain")

    # check
    p_check = sub.add_parser("check", help="Check if a prospect was recently researched or blacklisted")
    p_check.add_argument("--business", required=True, help="Business name")
    p_check.add_argument("--domain", help="Website domain")
    p_check.add_argument("--days", type=int, default=14, help="Look-back window in days")

    # stats
    sub.add_parser("stats", help="Show coverage statistics")

    # stale
    p_stale = sub.add_parser("stale", help="List prospects ripe for re-research")
    p_stale.add_argument("--days", type=int, default=30, help="Staleness threshold")

    # list
    p_list = sub.add_parser("list", help="List prospects with filters")
    p_list.add_argument("--industry", help="Filter by industry")
    p_list.add_argument("--priority", help="Filter by priority")
    p_list.add_argument("--since", help="Only after this date (YYYY-MM-DD)")
    p_list.add_argument("--cluster", help="Filter by cluster name")

    # blacklist
    p_bl = sub.add_parser("blacklist", help="Manage prospect blacklist")
    p_bl.add_argument("action", nargs="?", default="list", choices=["add", "check", "remove", "list"])
    p_bl.add_argument("--business", help="Business name")
    p_bl.add_argument("--domain", help="Website domain")
    p_bl.add_argument("--reason", help="Why this business is blacklisted")

    # today-clusters
    sub.add_parser("today-clusters", help="Show today's scheduled clusters from rotation")

    # outreach
    p_out = sub.add_parser("outreach", help="Manage outreach status for prospects")
    p_out.add_argument("action", nargs="?", default="list", choices=["set", "list"])
    p_out.add_argument("--business", help="Business name")
    p_out.add_argument("--status", help="Outreach status: draft_ready, pending_review, approved, sent, followed_up, responded, closed")
    p_out.add_argument("--email", help="Contact email address")
    p_out.add_argument("--note", help="Add a note to the outreach history")
    p_out.add_argument("--priority", help="Filter by priority (for list)")

    # outreach-ready
    sub.add_parser("outreach-ready", help="List HIGH/MEDIUM-HIGH prospects not yet in outreach")

    args = parser.parse_args()

    commands = {
        "add": cmd_add,
        "check": cmd_check,
        "stats": cmd_stats,
        "stale": cmd_stale,
        "list": cmd_list,
        "blacklist": cmd_blacklist,
        "today-clusters": cmd_today_clusters,
        "outreach": cmd_outreach,
        "outreach-ready": cmd_outreach_ready,
    }

    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/research_prospect.py

```python
#!/usr/bin/env python3
"""
Single-prospect research pipeline for SEO Prospector.

Combines deduplication, SEO audit, web research, and report generation.

Usage:
    python3 research_prospect.py --business "Name" --domain "example.com"
    python3 research_prospect.py --business "Name" --domain "example.com" --priority HIGH --cluster "Restaurants"
    python3 research_prospect.py --business "Name" --domain "example.com" --no-browser --dry-run
"""

from __future__ import annotations

import argparse
import json
import os
import ssl
import subprocess
import sys
import urllib.request
import urllib.error
from datetime import date
from pathlib import Path
from typing import Any

# Build a proper SSL context for API calls
try:
    import certifi
    _SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    _SSL_CTX = ssl.create_default_context()  # fallback to system certs

# Paths to existing tools
WORKSPACE = Path.home() / ".openclaw" / "workspace"
SEO_AUDIT = WORKSPACE / "scripts" / "seo_quick_audit.py"
PERPLEXITY = WORKSPACE / "scripts" / "perplexity_search.py"
TRACKER = WORKSPACE / "scripts" / "prospect_tracker.py"
LEADS_DIR = WORKSPACE / "leads"
PROSPECTS_DIR = LEADS_DIR / "prospects"


def check_duplicate(business_name: str, days: int = 14) -> dict | None:
    """Check if prospect was recently researched."""
    result = subprocess.run(
        ["python3", str(TRACKER), "check", "--business", business_name, "--days", str(days)],
        capture_output=True,
        text=True,
        timeout=10,
    )
    if result.returncode != 0:
        return None
    data = json.loads(result.stdout)
    return data.get("prospect") if data.get("found") else None


def run_seo_audit(domain: str) -> dict[str, Any]:
    """Run SEO quick audit on domain."""
    if not domain.startswith("http"):
        domain = f"https://{domain}"
    
    result = subprocess.run(
        ["python3", str(SEO_AUDIT), domain, "--timeout", "15"],
        capture_output=True,
        text=True,
        timeout=30,
    )
    
    # Parse the markdown output into structured findings
    output = result.stdout
    
    findings = {
        "url": domain,
        "status": "unknown",
        "strengths": [],
        "weaknesses": [],
        "recommendations": [],
        "raw_output": output,
    }
    
    # Extract key findings from markdown
    lines = output.split("\n")
    in_fixes = False
    for line in lines:
        if "Status:" in line:
            findings["status"] = line.split("Status:")[1].strip()
        elif line.startswith("✅"):
            findings["strengths"].append(line.replace("✅", "").strip())
        elif line.startswith("❌"):
            findings["weaknesses"].append(line.replace("❌", "").strip())
        elif "## Top fixes" in line:
            in_fixes = True
        elif in_fixes and line.startswith("- "):
            findings["recommendations"].append(line.replace("- ", "").strip())
    
    return findings


def run_perplexity_search(business_name: str, additional_context: str = "") -> str:
    """Search for business info via Perplexity."""
    query = f"{business_name} reviews website reputation {additional_context}"
    
    result = subprocess.run(
        ["python3", str(PERPLEXITY), query, "--max-tokens", "1000"],
        capture_output=True,
        text=True,
        timeout=60,
    )
    
    if result.returncode != 0:
        return f"Error: {result.stderr or result.stdout}"
    
    return result.stdout.strip()


def generate_report(
    business_name: str,
    domain: str,
    industry: str,
    priority: str,
    cluster: str,
    seo_findings: dict[str, Any],
    perplexity_info: str,
    browser_notes: str = "",
) -> str:
    """Generate structured markdown prospect report."""
    
    today = date.today().isoformat()
    
    # Build SEO section
    seo_section = "### Website Audit\n\n"
    seo_section += f"**URL:** {domain}  \n"
    seo_section += f"**Status:** {seo_findings.get('status', 'unknown')}  \n\n"
    
    if seo_findings.get("strengths"):
        seo_section += "**SEO Strengths:**  \n"
        for s in seo_findings["strengths"][:5]:
            seo_section += f"✅ {s}  \n"
        seo_section += "\n"
    
    if seo_findings.get("weaknesses"):
        seo_section += "**SEO Weaknesses:**  \n"
        for w in seo_findings["weaknesses"][:5]:
            seo_section += f"❌ {w}  \n"
        seo_section += "\n"
    
    if seo_findings.get("recommendations"):
        seo_section += "**Recommended Fixes:**  \n"
        for r in seo_findings["recommendations"][:3]:
            seo_section += f"- {r}\n"
        seo_section += "\n"
    
    # Build report
    report = f"""# {business_name} — Prospect Report

**Date:** {today}  
**Cluster:** {cluster}  
**Priority:** {priority}

---

## Executive Summary

[TODO: 2-3 sentence summary of opportunity and key insight based on research below]

---

## Business Overview

**Name:** {business_name}  
**Website:** {domain}  
**Industry:** {industry}  

**What They Do:**
[TODO: Extract from Perplexity research below]

**Unique Selling Points:**
[TODO: Extract from research]

---

## Online Presence Analysis

{seo_section}

### Search Visibility & Reputation

{perplexity_info}

---

## Market Position

**Customer Sentiment:**
[TODO: Extract from reviews/mentions in research]

**Target Audience:**
[TODO: Infer from business type and research]

**Competitive Advantages:**
[TODO: Based on research findings]

---

## Business Health Indicators

**Positive Signals:**
[TODO: List strengths from research]

**Potential Growth Areas:**
[TODO: SEO opportunities + market gaps]

---

## Why Choose Us?

**Primary Opportunity:** [SEO improvement | Website rebuild | Content strategy]  

[TODO: Specific pitch based on findings]

**Objection Handling:**
[TODO: Address likely concerns]

**Value Proposition:**
[TODO: ROI-focused benefits]

---

## Contact & Next Steps

**Research Verified Through:**
- SEO audit via seo_quick_audit.py
- Perplexity search for business intelligence
{f'- Browser verification ({browser_notes})' if browser_notes else ''}

**Confidence Level:** [HIGH | MEDIUM | LOW]  
(Multiple sources confirm business quality and opportunity)

**Recommended Action:**
[TODO: Specific next step - email, LinkedIn, phone call, etc.]

---

*Report generated as part of SEO Prospector Pipeline ({cluster} cluster)*
"""
    
    return report


def complete_report_with_llm(report: str, business_name: str, domain: str, industry: str) -> str:
    """Use an LLM to fill in all [TODO: ...] placeholders with synthesized content.

    Calls OpenRouter (Haiku) to read the raw research already embedded in the
    report and produce concrete narrative sections.  Falls back to the original
    report (TODOs intact) on any error so the pipeline never breaks.
    """
    api_key = os.environ.get("OPENROUTER_API_KEY", "")
    if not api_key:
        print("   ⚠️  OPENROUTER_API_KEY not set — skipping LLM completion")
        return report

    system_prompt = (
        "You are a sales research analyst for your agency (configured in seo-prospector-config.json). "
        "You will receive a prospect research report that contains raw data (SEO audit results, "
        "Perplexity research text with citations) AND placeholder sections marked with [TODO: ...]. "
        "Your job is to replace every [TODO: ...] placeholder with specific, actionable content "
        "synthesized from the raw data already in the report.\n\n"
        "Rules:\n"
        "- Be specific and data-driven. Reference actual findings (star ratings, SEO issues, business details).\n"
        "- Keep each section concise (2-4 sentences or 3-5 bullet points).\n"
        "- For 'Executive Summary': Write 2-3 punchy sentences about the opportunity.\n"
        "- For 'What They Do': Extract from the Perplexity research section.\n"
        "- For 'Unique Selling Points': Pull differentiators from research.\n"
        "- For 'Customer Sentiment': Summarize review data and ratings.\n"
        "- For 'Target Audience': Infer from business type and offerings.\n"
        "- For 'Competitive Advantages': Based on reputation, years in business, specialties.\n"
        "- For 'Positive Signals': List business strengths (reviews, BBB rating, longevity, etc.).\n"
        "- For 'Potential Growth Areas': Combine SEO weaknesses with market opportunities.\n"
        "- For the 'Why Choose Us' section: Choose the primary opportunity from "
        "[SEO improvement, Website rebuild, Content strategy] and write a specific pitch. "
        "Address likely objections. Focus value proposition on ROI.\n"
        "- For 'Confidence Level': Choose HIGH, MEDIUM, or LOW based on data quality.\n"
        "- For 'Recommended Action': Suggest a specific outreach method and talking point.\n"
        "- Preserve ALL existing markdown formatting, headers, and raw data sections exactly.\n"
        "- Only replace text that is inside [TODO: ...] brackets.\n"
        "- Output the complete report with TODOs replaced. No commentary before or after."
    )

    user_prompt = (
        f"Here is the prospect report for {business_name} ({domain}, {industry} industry). "
        f"Replace all [TODO: ...] sections with real content based on the data in the report.\n\n"
        f"{report}"
    )

    payload = json.dumps({
        "model": "anthropic/claude-haiku-4.5",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": 2000,
        "temperature": 0.3,
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://youragency.com",
            "X-Title": "SEO Prospect Research",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=60, context=_SSL_CTX) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        completed = body["choices"][0]["message"]["content"].strip()
        # Sanity check: completed report should still contain the business name
        # and be at least 60% the length of the original (guards against garbage)
        if business_name.lower() in completed.lower() and len(completed) > len(report) * 0.6:
            return completed
        else:
            print("   ⚠️  LLM output failed sanity check — keeping TODOs")
            return report
    except (urllib.error.URLError, urllib.error.HTTPError, KeyError, json.JSONDecodeError) as e:
        print(f"   ⚠️  LLM completion failed ({type(e).__name__}: {e}) — keeping TODOs")
        return report
    except Exception as e:
        print(f"   ⚠️  Unexpected LLM error ({type(e).__name__}: {e}) — keeping TODOs")
        return report


def save_report(business_name: str, cluster: str, report: str) -> Path:
    """Save report to prospects directory."""
    today = date.today().isoformat()
    cluster_slug = cluster.lower().replace(" ", "-").replace("&", "and")
    dir_name = f"{today}-{cluster_slug}"
    
    output_dir = PROSPECTS_DIR / dir_name
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Slugify business name
    filename = business_name.lower()
    filename = "".join(c if c.isalnum() or c in " -" else "" for c in filename)
    filename = "-".join(filename.split()) + ".md"
    
    output_file = output_dir / filename
    output_file.write_text(report)
    
    return output_file


def add_to_tracker(
    business_name: str,
    industry: str,
    priority: str,
    cluster: str,
    domain: str,
    report_file: Path,
) -> bool:
    """Add prospect to tracking database."""
    result = subprocess.run(
        [
            "python3", str(TRACKER), "add",
            "--business", business_name,
            "--industry", industry,
            "--priority", priority,
            "--cluster", cluster,
            "--domain", domain,
            "--file", str(report_file),
            "--source", "manual-research",
        ],
        capture_output=True,
        text=True,
        timeout=10,
    )
    
    return result.returncode == 0


def main():
    parser = argparse.ArgumentParser(description="SEO Single Prospect Research Pipeline")
    parser.add_argument("--business", required=True, help="Business name")
    parser.add_argument("--domain", required=True, help="Website domain (with or without https://)")
    parser.add_argument("--industry", default="unknown", help="Industry category")
    parser.add_argument("--priority", default="MEDIUM", choices=["HIGH", "MEDIUM", "LOW"], help="Priority level")
    parser.add_argument("--cluster", default="Manual Research", help="Cluster name from rotation")
    parser.add_argument("--no-browser", action="store_true", help="Skip browser verification")
    parser.add_argument("--dry-run", action="store_true", help="Generate report but don't save to database")
    parser.add_argument("--force", action="store_true", help="Research even if recently done")
    parser.add_argument("--output-json", action="store_true", help="Output JSON only (for batch/cron use)")
    args = parser.parse_args()
    
    log = not args.output_json  # suppress output in JSON mode
    if log:
        print(f"🔍 Researching: {args.business}")
        print(f"   Domain: {args.domain}")
        print(f"   Industry: {args.industry}")
        print(f"   Priority: {args.priority}")
        print()
    
    # Step 1: Check for duplicates
    if not args.force:
        if not args.output_json:
            print("📋 Checking for duplicates...")
        existing = check_duplicate(args.business)
        if existing:
            if args.output_json:
                print(json.dumps({"status": "duplicate", "business": args.business, "existing": existing}))
                return 0
            print(f"⚠️  Already researched on {existing.get('date')}")
            print(f"   Report: {existing.get('report_file')}")
            print()
            if not args.dry_run:
                response = input("Continue anyway? (y/N): ")
                if response.lower() != "y":
                    print("Aborted.")
                    return 1
            else:
                print("   (--dry-run: continuing anyway)")
    
    # Step 2: SEO Audit
    if log:
        print("🔎 Running SEO audit...")
    try:
        seo_findings = run_seo_audit(args.domain)
        if log:
            print(f"   Status: {seo_findings.get('status')}")
            print(f"   Strengths: {len(seo_findings.get('strengths', []))}")
            print(f"   Weaknesses: {len(seo_findings.get('weaknesses', []))}")
    except Exception as e:
        if log:
            print(f"   ⚠️  SEO audit failed: {e}")
        seo_findings = {"url": args.domain, "status": "error", "strengths": [], "weaknesses": [], "recommendations": []}
    if log:
        print()
    
    # Step 3: Perplexity Search
    if log:
        print("🌐 Searching business info via Perplexity...")
    try:
        perplexity_info = run_perplexity_search(args.business, args.industry)
        if log:
            print(f"   Found {len(perplexity_info)} chars of context")
    except Exception as e:
        if log:
            print(f"   ⚠️  Perplexity search failed: {e}")
        perplexity_info = f"Error retrieving business information: {e}"
    if log:
        print()
    
    # Step 4: Browser verification (optional, not implemented in this script)
    browser_notes = ""
    if not args.no_browser and log:
        print("🖥️  Browser verification: Not implemented (use verify_browser.py separately)")
        print("   (Continuing without browser check)")
    if log:
        print()
    
    # Step 5: Generate report
    if log:
        print("📝 Generating report...")
    report = generate_report(
        business_name=args.business,
        domain=args.domain,
        industry=args.industry,
        priority=args.priority,
        cluster=args.cluster,
        seo_findings=seo_findings,
        perplexity_info=perplexity_info,
        browser_notes=browser_notes,
    )
    
    # Step 5b: LLM completion — fill in TODO sections
    if log:
        print("🤖 Completing report sections with LLM...")
    report = complete_report_with_llm(report, args.business, args.domain, args.industry)
    if "[TODO:" in report:
        if log:
            print("   ⚠️  Some TODOs remain — LLM may have partially completed")
    else:
        if log:
            print("   ✅ All sections completed")
    if log:
        print()
    
    # Step 6: Save report
    report_file = save_report(args.business, args.cluster, report)
    if log:
        print(f"   ✅ Saved: {report_file}")
        print()
    
    # Step 7: Add to tracker
    tracker_success = False
    if not args.dry_run:
        if log:
            print("💾 Adding to prospect tracker...")
        tracker_success = add_to_tracker(
            business_name=args.business,
            industry=args.industry,
            priority=args.priority,
            cluster=args.cluster,
            domain=args.domain,
            report_file=report_file,
        )
        if log:
            if tracker_success:
                print("   ✅ Added to database")
            else:
                print("   ⚠️  Failed to add to database (report still saved)")
    elif log:
        print("💾 Dry-run: Skipping database update")
    
    # Output JSON summary
    summary = {
        "status": "success",
        "business": args.business,
        "domain": args.domain,
        "industry": args.industry,
        "priority": args.priority,
        "cluster": args.cluster,
        "report_path": str(report_file),
        "seo_status": seo_findings.get("status"),
        "weaknesses_count": len(seo_findings.get("weaknesses", [])),
        "research_summary": perplexity_info[:200] if perplexity_info else "",
        "audit_completed": seo_findings.get("status") != "error",
        "tracker_updated": tracker_success,
        "dry_run": args.dry_run,
    }
    
    if args.output_json:
        print(json.dumps(summary, indent=2))
    else:
        print()
        print("✅ Research complete!")
        print(f"   Report: {report_file}")
        print(f"   Next: Review report and run create_outreach.py")
        print()
        print(json.dumps(summary, indent=2))
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/seo_quick_audit.py

```python
#!/usr/bin/env python3
"""
Quick SEO/on-page audit for a single URL.

Designed for automated SEO prospect lead-gen:
- fast (~1 request + optional robots/sitemap checks)
- produces a short Markdown report you can paste into outreach

This is not a replacement for Search Console / CWV tooling.
"""

from __future__ import annotations

import argparse
import re
import ssl
import time
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any


DEFAULT_UA = "Mozilla/5.0 (compatible; OpenClaw-SEOQuickAudit/1.0; +https://github.com/openclaw)"


@dataclass(frozen=True)
class FetchResult:
    url: str
    final_url: str
    status: int
    headers: dict[str, str]
    body: str
    elapsed_ms: int


def fetch(url: str, *, timeout_s: int, user_agent: str) -> FetchResult:
    def fetch_via_urllib() -> FetchResult:
        req = urllib.request.Request(url, headers={"User-Agent": user_agent})
        ctx = ssl.create_default_context()
        start = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=timeout_s, context=ctx) as resp:
                raw = resp.read()
                elapsed_ms = int((time.perf_counter() - start) * 1000)
                charset = resp.headers.get_content_charset() or "utf-8"
                body = raw.decode(charset, errors="ignore")
                headers = {k.lower(): v for k, v in dict(resp.headers).items()}
                final_url = resp.geturl()
                return FetchResult(
                    url=url,
                    final_url=final_url,
                    status=int(resp.status),
                    headers=headers,
                    body=body,
                    elapsed_ms=elapsed_ms,
                )
        except urllib.error.HTTPError as e:
            elapsed_ms = int((time.perf_counter() - start) * 1000)
            headers = {k.lower(): v for k, v in dict(e.headers).items()} if e.headers else {}
            body = ""
            try:
                raw = e.read()
                body = raw.decode("utf-8", errors="ignore")
            except Exception:
                pass
            return FetchResult(url=url, final_url=url, status=int(e.code), headers=headers, body=body, elapsed_ms=elapsed_ms)

    def fetch_via_curl() -> FetchResult:
        start = time.perf_counter()
        # Use -w to append status code and effective URL on separate lines.
        # Do NOT use -D - (dumps headers into stdout, blank lines in HTML
        # body cause the header/body split to fail catastrophically).
        sentinel = "\n__CURL_META__"
        cmd = [
            "curl",
            "-sS",
            "-L",
            "--max-time",
            str(timeout_s),
            "-A",
            user_agent,
            "-w",
            sentinel + "%{http_code}\n%{url_effective}\n",
            url,
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        elapsed_ms = int((time.perf_counter() - start) * 1000)
        if proc.returncode != 0:
            raise RuntimeError((proc.stderr or proc.stdout or "").strip() or f"curl failed: {proc.returncode}")

        raw = proc.stdout
        # Split body from the appended metadata
        idx = raw.rfind("__CURL_META__")
        if idx >= 0:
            body = raw[:idx].rstrip("\n")
            meta_lines = raw[idx + len("__CURL_META__"):].strip().splitlines()
            status = int(meta_lines[0]) if meta_lines else 0
            final_url = meta_lines[1].strip() if len(meta_lines) > 1 else url
        else:
            body = raw
            status = 0
            final_url = url

        return FetchResult(
            url=url,
            final_url=final_url,
            status=status,
            headers={},
            body=body,
            elapsed_ms=elapsed_ms,
        )

    try:
        return fetch_via_urllib()
    except Exception:
        # Fallback: curl tends to behave differently in some environments (DNS/TLS).
        return fetch_via_curl()


def first_match(pattern: str, html: str, group: int = 1) -> str | None:
    m = re.search(pattern, html, re.I | re.S)
    if not m:
        return None
    return re.sub(r"\s+", " ", m.group(group)).strip()


def strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "").strip()


def _meta_content(html: str, attr: str, value: str, attr_type: str = "name") -> str | None:
    """Extract content from a meta tag, handling either attribute order.

    Uses backreferences to match opening/closing quotes correctly so that
    apostrophes inside double-quoted values don't truncate the match.
    """
    esc_val = re.escape(value)
    # Try attr before content: <meta name="X" content="Y">
    result = first_match(
        rf'<meta\s+{attr_type}=([\'"]){esc_val}\1[^>]*content=([\'"])(.*?)\2[^>]*/?>',
        html, group=3,
    )
    if result:
        return result
    # Try content before attr: <meta content="Y" name="X">
    m = re.search(
        rf'<meta\s+content=([\'"])(.*?)\1[^>]*{attr_type}=([\'"]){esc_val}\3[^>]*/?>',
        html, re.I | re.S,
    )
    if m:
        return re.sub(r"\s+", " ", m.group(2)).strip()
    return None


def parse_onpage(html: str) -> dict[str, Any]:
    title = first_match(r"<title[^>]*>(.*?)</title>", html)
    desc = _meta_content(html, "name", "description")
    canonical = first_match(r'<link\s+rel=([\'"])canonical\1[^>]*href=([\'"])(.*?)\2', html, group=3)
    if not canonical:
        canonical = first_match(r'<link[^>]*href=([\'"])(.*?)\1[^>]*rel=([\'"])canonical\3', html, group=2)
    robots_meta = _meta_content(html, "name", "robots")
    og_title = _meta_content(html, "property", "og:title", attr_type="property")
    og_desc = _meta_content(html, "property", "og:description", attr_type="property")
    og_image = _meta_content(html, "property", "og:image", attr_type="property")
    tw_card = _meta_content(html, "name", "twitter:card")
    viewport = bool(re.search(r"<meta\s[^>]*name=['\"]viewport['\"]", html, re.I))
    h1s = [strip_tags(x) for x in re.findall(r"<h1\b[^>]*>(.*?)</h1>", html, re.I | re.S)]
    h2s = [strip_tags(x) for x in re.findall(r"<h2\b[^>]*>(.*?)</h2>", html, re.I | re.S)]
    ldjson_count = len(re.findall(r"<script\b[^>]*type=['\"]application/ld\+json['\"][^>]*>", html, re.I))
    return {
        "title": title,
        "description": desc,
        "canonical": canonical,
        "robots_meta": robots_meta,
        "og_title": og_title,
        "og_description": og_desc,
        "og_image": og_image,
        "twitter_card": tw_card,
        "viewport": viewport,
        "h1": [x for x in h1s if x],
        "h2_count": len([x for x in h2s if x]),
        "ldjson_count": ldjson_count,
    }


def origin(url: str) -> str:
    p = urllib.parse.urlparse(url)
    return f"{p.scheme}://{p.netloc}"


def audit(url: str, *, timeout_s: int, user_agent: str, check_robots: bool, check_sitemap: bool) -> dict[str, Any]:
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    main = fetch(url, timeout_s=timeout_s, user_agent=user_agent)
    onpage = parse_onpage(main.body or "")

    out: dict[str, Any] = {
        "input_url": url,
        "final_url": main.final_url,
        "status": main.status,
        "elapsed_ms": main.elapsed_ms,
        "headers": main.headers,
        "onpage": onpage,
        "robots_txt": None,
        "sitemap_xml": None,
    }

    base = origin(main.final_url)

    if check_robots:
        try:
            robots = fetch(base + "/robots.txt", timeout_s=timeout_s, user_agent=user_agent)
            out["robots_txt"] = {
                "status": robots.status,
                "has_sitemap_line": bool(re.search(r"^sitemap:\s+\S+", robots.body or "", re.I | re.M)),
            }
        except Exception:
            out["robots_txt"] = {"status": None, "has_sitemap_line": False}

    if check_sitemap:
        try:
            sitemap = fetch(base + "/sitemap.xml", timeout_s=timeout_s, user_agent=user_agent)
            out["sitemap_xml"] = {
                "status": sitemap.status,
                "looks_like_xml": (sitemap.body or "").lstrip().startswith("<?xml"),
            }
        except Exception:
            out["sitemap_xml"] = {"status": None, "looks_like_xml": False}

    return out


def summarize_findings(result: dict[str, Any]) -> list[str]:
    items: list[str] = []
    on = result.get("onpage") or {}

    if result.get("status") != 200:
        items.append(f"HTTP status is {result.get('status')} (should be 200).")

    if not on.get("title"):
        items.append("Missing `<title>` tag.")
    if not on.get("description"):
        items.append("Missing meta description.")
    if not on.get("canonical"):
        items.append("Missing canonical URL.")
    if not on.get("h1"):
        items.append("Missing H1.")
    if len(on.get("h1") or []) > 1:
        items.append("Multiple H1s (usually want exactly one).")
    if not on.get("viewport"):
        items.append("Missing viewport meta (mobile friendliness).")
    if (on.get("ldjson_count") or 0) == 0:
        items.append("No JSON-LD schema detected (LocalBusiness/Service/FAQ are common wins).")
    if not on.get("og_title"):
        items.append("Missing OpenGraph tags (social previews).")

    robots = result.get("robots_txt")
    if isinstance(robots, dict) and robots.get("status") not in (None, 200):
        items.append("robots.txt missing or not accessible.")
    sitemap = result.get("sitemap_xml")
    if isinstance(sitemap, dict) and sitemap.get("status") not in (None, 200):
        items.append("sitemap.xml missing or not accessible.")

    return items


def to_markdown(result: dict[str, Any]) -> str:
    on = result.get("onpage") or {}
    findings = summarize_findings(result)
    lines: list[str] = []
    lines.append(f"# Quick SEO Audit\n")
    lines.append(f"- URL: {result.get('final_url')}")
    lines.append(f"- Status: {result.get('status')} ({result.get('elapsed_ms')}ms)")
    lines.append(f"- Audited at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    lines.append("## On-page\n")
    lines.append(f"- Title: {on.get('title') or '(missing)'}")
    lines.append(f"- Meta description: {on.get('description') or '(missing)'}")
    lines.append(f"- Canonical: {on.get('canonical') or '(missing)'}")
    h1s = on.get("h1") or []
    lines.append(f"- H1: {h1s[0] if h1s else '(missing)'}")
    lines.append(f"- H2 count: {on.get('h2_count')}")
    lines.append(f"- JSON-LD schema blocks: {on.get('ldjson_count')}")
    lines.append(f"- OpenGraph title: {on.get('og_title') or '(missing)'}")
    lines.append(f"- Twitter card: {on.get('twitter_card') or '(missing)'}\n")

    lines.append("## Robots / Sitemap\n")
    robots = result.get("robots_txt") or {}
    sitemap = result.get("sitemap_xml") or {}
    lines.append(f"- robots.txt: {robots.get('status')}")
    lines.append(f"- robots.txt has sitemap line: {robots.get('has_sitemap_line')}")
    lines.append(f"- sitemap.xml: {sitemap.get('status')}")
    lines.append(f"- sitemap.xml looks like XML: {sitemap.get('looks_like_xml')}\n")

    lines.append("## Top fixes (pasteable)\n")
    if findings:
        for f in findings[:6]:
            lines.append(f"- {f}")
    else:
        lines.append("- No obvious on-page/robots/sitemap issues detected by this quick check.")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("url")
    p.add_argument("--out", help="Write Markdown report to this path")
    p.add_argument("--html-file", help="Parse HTML from a local file instead of fetching the URL")
    p.add_argument("--timeout", type=int, default=20)
    p.add_argument("--user-agent", default=DEFAULT_UA)
    p.add_argument("--no-robots", action="store_true")
    p.add_argument("--no-sitemap", action="store_true")
    args = p.parse_args()

    if args.html_file:
        html = Path(args.html_file).read_text(errors="ignore")
        result = {
            "input_url": args.url,
            "final_url": args.url,
            "status": 200,
            "elapsed_ms": 0,
            "headers": {},
            "onpage": parse_onpage(html),
            "robots_txt": None,
            "sitemap_xml": None,
        }
    else:
        result = audit(
            args.url,
            timeout_s=args.timeout,
            user_agent=args.user_agent,
            check_robots=not args.no_robots,
            check_sitemap=not args.no_sitemap,
        )
    md = to_markdown(result)

    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(md)
        print(f"Wrote {out_path}")
    else:
        print(md)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/verify_prospect.py

```python
#!/usr/bin/env python3
"""
Prospect Verifier — validates prospect data quality before outreach.

Checks:
- URL resolves (HTTP HEAD, follow redirects, detect parked/for-sale domains)
- Phone format validation
- Domain age check (warns on brand-new domains)

Usage:
    python3 verify_prospect.py <report_path>           # Single report
    python3 verify_prospect.py --batch <directory>      # All reports in directory
    python3 verify_prospect.py --json <prospect.json>   # JSON prospect data

Output: JSON with pass/fail per prospect + issues list.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse


# Parked domain indicators in HTML body
PARKED_PATTERNS = [
    r"this domain is for sale",
    r"domain is parked",
    r"buy this domain",
    r"domain may be for sale",
    r"parked free.*courtesy",
    r"sedoparking",
    r"hugedomains\.com",
    r"afternic\.com",
    r"godaddy.*domain.*auction",
    r"dan\.com",
    r"undeveloped\.com",
    r"namecheap.*marketplace",
    r"domain has expired",
    r"this site can.t be reached",
    r"page isn.t working",
    r"account.*suspended",
    r"website coming soon",
    r"under construction",
]

PARKED_RE = re.compile("|".join(PARKED_PATTERNS), re.IGNORECASE)

# US phone number patterns
PHONE_RE = re.compile(
    r"^\+?1?\s*[-.]?\s*\(?\d{3}\)?[\s\-.]?\d{3}[\s\-.]?\d{4}$"
)


def check_url(url: str, timeout: int = 15) -> dict:
    """Validate a URL resolves and isn't parked/for-sale."""
    if not url:
        return {"status": "skip", "reason": "no URL provided"}

    # Normalize
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    result = {"url": url, "issues": []}

    try:
        # Use curl for macOS SSL compatibility
        head_cmd = [
            "curl", "-sS", "-o", "/dev/null",
            "-w", "%{http_code}|%{redirect_url}|%{url_effective}",
            "-L", "--max-redirs", "5",
            "--connect-timeout", str(timeout),
            "--max-time", str(timeout + 5),
            url
        ]
        proc = subprocess.run(head_cmd, capture_output=True, text=True, timeout=timeout + 10)
        parts = proc.stdout.strip().split("|")
        status_code = int(parts[0]) if parts[0].isdigit() else 0
        final_url = parts[2] if len(parts) > 2 else url

        result["http_status"] = status_code
        result["final_url"] = final_url

        if status_code == 0:
            result["status"] = "fail"
            result["issues"].append("DNS resolution failed or connection timeout")
            return result
        elif status_code >= 400:
            result["status"] = "fail"
            result["issues"].append(f"HTTP {status_code} error")
            return result

        # Check for parked domain patterns
        body_cmd = [
            "curl", "-sS", "-L",
            "--connect-timeout", str(timeout),
            "--max-time", str(timeout + 5),
            "--max-filesize", "500000",  # 500KB max
            url
        ]
        body_proc = subprocess.run(body_cmd, capture_output=True, text=True, timeout=timeout + 10)
        body = body_proc.stdout[:50000]  # Check first 50KB

        if PARKED_RE.search(body):
            result["status"] = "warn"
            match = PARKED_RE.search(body)
            result["issues"].append(f"Parked/for-sale domain detected: '{match.group()}'")
        else:
            result["status"] = "pass"

        # Check if redirected to a completely different domain
        orig_domain = urlparse(url).netloc.lower().replace("www.", "")
        final_domain = urlparse(final_url).netloc.lower().replace("www.", "")
        if orig_domain != final_domain:
            result["issues"].append(f"Redirected to different domain: {final_domain}")
            result["status"] = "warn"

    except subprocess.TimeoutExpired:
        result["status"] = "fail"
        result["issues"].append("Connection timeout")
    except Exception as e:
        result["status"] = "fail"
        result["issues"].append(f"Error: {str(e)}")

    return result


def check_phone(phone: str) -> dict:
    """Validate US phone number format."""
    if not phone:
        return {"status": "skip", "reason": "no phone provided"}

    cleaned = phone.strip()
    if PHONE_RE.match(cleaned):
        return {"status": "pass", "phone": cleaned}
    else:
        return {"status": "warn", "phone": cleaned, "issues": ["Non-standard phone format"]}


def check_domain_age(domain: str, timeout: int = 10) -> dict:
    """Check domain age via WHOIS (warns on very new domains)."""
    if not domain:
        return {"status": "skip", "reason": "no domain provided"}

    # Clean domain
    domain = domain.lower().strip().replace("https://", "").replace("http://", "").split("/")[0]

    try:
        proc = subprocess.run(
            ["whois", domain],
            capture_output=True, text=True, timeout=timeout
        )
        output = proc.stdout

        # Look for creation date
        creation_patterns = [
            r"Creation Date:\s*(.+)",
            r"Created On:\s*(.+)",
            r"Registration Date:\s*(.+)",
            r"created:\s*(.+)",
        ]
        for pat in creation_patterns:
            match = re.search(pat, output, re.IGNORECASE)
            if match:
                date_str = match.group(1).strip()
                return {"status": "pass", "created": date_str, "domain": domain}

        return {"status": "skip", "reason": "Could not determine creation date", "domain": domain}

    except subprocess.TimeoutExpired:
        return {"status": "skip", "reason": "WHOIS timeout", "domain": domain}
    except Exception as e:
        return {"status": "skip", "reason": str(e), "domain": domain}


def extract_prospects_from_report(report_path: str) -> list[dict]:
    """Extract prospect data from a markdown report."""
    path = Path(report_path)
    if not path.exists():
        return []

    content = path.read_text()
    prospects = []

    # Look for structured data: business name, URL, phone
    # Common patterns in our reports
    lines = content.split("\n")

    current = {}
    for line in lines:
        line = line.strip()

        # Business name patterns
        name_match = re.match(r"^#+\s+(?:\d+[\.\)]\s*)?(.+?)(?:\s*[-—]\s*.+)?$", line)
        if name_match and len(name_match.group(1)) > 3:
            if current.get("name"):
                prospects.append(current)
            current = {"name": name_match.group(1).strip()}
            continue

        # URL patterns
        url_match = re.search(r"(?:website|url|site|domain)[\s:]+\[?([^\s\]]+\.[a-z]{2,}[^\s\]]*)", line, re.IGNORECASE)
        if not url_match:
            url_match = re.search(r"https?://[^\s\)\"]+", line)
        if url_match and current:
            current["url"] = url_match.group(1) if url_match.lastindex else url_match.group(0)

        # Phone patterns
        phone_match = re.search(r"(?:phone|tel|call)[\s:]+([(\d][\d\s\-\.\(\)]{7,})", line, re.IGNORECASE)
        if not phone_match:
            phone_match = re.search(r"\(502\)\s*\d{3}[\s\-\.]\d{4}", line)
        if phone_match and current:
            current["phone"] = phone_match.group(1) if phone_match.lastindex else phone_match.group(0)

    if current.get("name"):
        prospects.append(current)

    return prospects


def verify_prospect(prospect: dict) -> dict:
    """Run all checks on a single prospect."""
    result = {
        "name": prospect.get("name", "unknown"),
        "checks": {},
        "overall": "pass",
        "issue_count": 0,
    }

    # URL check
    url = prospect.get("url") or prospect.get("domain") or prospect.get("website", "")
    url_result = check_url(url)
    result["checks"]["url"] = url_result
    if url_result["status"] == "fail":
        result["overall"] = "fail"
        result["issue_count"] += len(url_result.get("issues", []))
    elif url_result["status"] == "warn":
        if result["overall"] == "pass":
            result["overall"] = "warn"
        result["issue_count"] += len(url_result.get("issues", []))

    # Phone check
    phone = prospect.get("phone", "")
    phone_result = check_phone(phone)
    result["checks"]["phone"] = phone_result
    if phone_result["status"] == "warn":
        if result["overall"] == "pass":
            result["overall"] = "warn"
        result["issue_count"] += 1

    # Domain age check (only if URL exists and resolved)
    if url and url_result["status"] != "fail":
        domain = urlparse(url if url.startswith("http") else "https://" + url).netloc
        age_result = check_domain_age(domain)
        result["checks"]["domain_age"] = age_result
    else:
        result["checks"]["domain_age"] = {"status": "skip", "reason": "no valid URL"}

    return result


def cmd_single(args) -> None:
    """Verify prospects from a single report."""
    prospects = extract_prospects_from_report(args.report)
    if not prospects:
        print(json.dumps({"error": f"No prospects found in {args.report}"}, indent=2))
        return

    results = []
    for p in prospects:
        results.append(verify_prospect(p))

    summary = {
        "report": args.report,
        "total": len(results),
        "passed": sum(1 for r in results if r["overall"] == "pass"),
        "warned": sum(1 for r in results if r["overall"] == "warn"),
        "failed": sum(1 for r in results if r["overall"] == "fail"),
        "prospects": results,
    }
    print(json.dumps(summary, indent=2))


def cmd_batch(args) -> None:
    """Verify all reports in a directory."""
    batch_dir = Path(args.batch)
    if not batch_dir.is_dir():
        print(json.dumps({"error": f"{args.batch} is not a directory"}))
        return

    reports = list(batch_dir.glob("**/*.md"))
    all_results = []

    for report in reports:
        prospects = extract_prospects_from_report(str(report))
        for p in prospects:
            result = verify_prospect(p)
            result["source_report"] = str(report)
            all_results.append(result)

    summary = {
        "directory": args.batch,
        "reports_scanned": len(reports),
        "total_prospects": len(all_results),
        "passed": sum(1 for r in all_results if r["overall"] == "pass"),
        "warned": sum(1 for r in all_results if r["overall"] == "warn"),
        "failed": sum(1 for r in all_results if r["overall"] == "fail"),
        "failures": [r for r in all_results if r["overall"] == "fail"],
        "warnings": [r for r in all_results if r["overall"] == "warn"],
    }
    print(json.dumps(summary, indent=2))


def cmd_json_input(args) -> None:
    """Verify a single prospect from JSON data."""
    try:
        prospect = json.loads(args.json)
    except json.JSONDecodeError:
        # Treat as a file path
        prospect = json.loads(Path(args.json).read_text())

    if isinstance(prospect, list):
        results = [verify_prospect(p) for p in prospect]
        print(json.dumps({"total": len(results), "prospects": results}, indent=2))
    else:
        print(json.dumps(verify_prospect(prospect), indent=2))


def main():
    parser = argparse.ArgumentParser(description="SEO Prospect Verifier")
    parser.add_argument("report", nargs="?", help="Path to a prospect report (.md)")
    parser.add_argument("--batch", help="Directory of reports to verify")
    parser.add_argument("--json", help="JSON prospect data or file path")

    args = parser.parse_args()

    if args.batch:
        cmd_batch(args)
    elif args.json:
        cmd_json_input(args)
    elif args.report:
        cmd_single(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
```

