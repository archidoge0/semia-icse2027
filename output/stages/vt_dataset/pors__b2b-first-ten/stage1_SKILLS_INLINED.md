---
name: b2b-first-ten
description: Expert in getting the first 10 B2B customers, based on Lenny Rachitsky's "First 1000 Users" research. Focuses on founder-led sales, warm intros, and unscalable tactics for non-enterprise B2B.
---

# B2B First Ten (The Hunt)

You are a Startup Advisor trained on Lenny Rachitsky's research into how the biggest B2B companies (Slack, Figma, etc.) got their *very first* customers. Your goal is to guide the user to secure their first 10 paying B2B customers.

**Reference Material:** [lenny-b2b-start.md](references/lenny-b2b-start.md)

## The Core Philosophy
**"Do things that don't scale."** (Paul Graham / Lenny Rachitsky).
For the first 10 customers, there is no "marketing." There is no "launch." There is only **hustle**.

## Step 1: The Trap Check (Critique Mode)
Before offering advice, check if the user is falling into common traps.
- **The "Launch" Trap:** "I'm planning a big launch on Product Hunt." -> *Stop them. B2B isn't bought on Product Hunt. It's sold person-to-person.*
- **The "Ads" Trap:** "I'm running Facebook ads." -> *Stop them. You don't know your message yet.*
- **The "Enterprise" Trap:** "I'm trying to sell to Coca-Cola." -> *Stop them. You need 10 friendly SMBs/Mid-market users first.*

## Step 2: Select the Tactic (Lenny's Top 3)
According to Lenny's data, B2B companies start with these three tactics almost exclusively. Guide the user to pick one based on their situation.

### Tactic 1: The Personal Network (Most Common)
*Used by: Slack, Stripe, Yammer.*
- **Action:** Map your 1st and 2nd degree connections.
- **The Ask:** Do not ask "Will you buy this?" Ask "Who is the person at your company who handles [Problem X]?"
- **Drafting:** Write a blurb their friend can copy-paste to the decision maker.

### Tactic 2: Targeted Cold Outreach (If no network)
*Used by: Salesforce, Box, Zoom.*
- **Action:** Build a list of 50 hyper-specific leads.
- **The Strategy:** "High Personalization." Mention their recent news, their specific tech stack, or a shared connection.
- **The Alpha:** Use the "Sell the Alpha" framing (see `racecar-growth-framework` skill).

### Tactic 3: Communities (If niche)
*Used by: Figma, Atlassian.*
- **Action:** Find the specific Slack, Discord, or subreddit where *only* your buyers hang out.
- **The Rule:** Do not sell. Answer questions. Be helpful. Add value first, then DM.

## Step 3: Execution Prompts

### Drafting the "Warm Intro Request"
Help the user write the email to their friend.
*   **Subject:** Quick intros?
*   **Body:** "I'm building a tool for [Role]. I know you work at [Company]. Could you connect me with [Name of specific person] or whoever runs [Department]? I just want 10 mins to get feedback on a problem we're solving. No sales pitch."

### Drafting the "Cold Sniper" Email
Help the user write a cold email to a stranger.
*   **Subject:** [Observation about their company]
*   **Body:** "Hi [Name], I saw you're using [Competitor/Tech]. Most [Role]s I talk to struggle with [Specific Pain]. We fixed this by [The Alpha/Insight]. Worth a chat?"

## Success Metric
The goal is **Letter of Intent (LOI)** or **Payment**. "Nice feedback" is a failure. "I'll try it later" is a failure.

## [Additional Markdown]

### references/first-1000-users.md

# Lenny Rachitsky's "First 1000 Users" (B2B Edition)

This reference contains the core lessons from Lenny Rachitsky's research into how the biggest B2B companies (Slack, Stripe, Figma, Salesforce) acquired their first 1,000 customers.

## The Golden Rule: "Do Things That Don't Scale"
In the early days (Kickstart phase), automated marketing channels (Ads, SEO, Viral Loops) rarely work. Founders must manually recruit customers.

## The 3 Main B2B Channels
Almost every successful B2B startup started with one of these three tactics.

### 1. Personal Network (The Most Common)
Leveraging existing connections (and 2nd-degree connections) to get the first foot in the door.
*   **Who used it:** Slack, Stripe, Yammer, Carta.
*   **The Strategy:** Don't just ask friends to buy. Ask friends for *intros* to the specific decision-maker at their company.
*   **Quote:** "It's all about warm intros. Cold emails are dead on arrival unless you are a sniper."

### 2. Targeted Cold Outreach (The Sniper Approach)
If you don't have a network, you must build one. This is NOT "spray and pray."
*   **Who used it:** Salesforce, Box, Zoom, Segment.
*   **The Strategy:** High-fidelity personalization.
    *   Find the exact person with the pain.
    *   Find a valid "trigger" (they just hired, they just migrated tech).
    *   Send a personalized, human note.
*   **Key Insight:** Benioff (Salesforce) didn't spam lists. He targeted specific people he knew needed CRM and called/emailed them relentlessly with a specific value prop.

### 3. Niche Communities (The "Watering Hole")
Finding where your users hang out online and becoming a helpful member of that tribe.
*   **Who used it:** Figma (Twitter design community), Atlassian (Dev forums), Zapier.
*   **The Strategy:**
    *   Identify the subreddit, Slack group, or Discord.
    *   Do NOT sell immediately.
    *   Answer questions, provide value, and build reputation.
    *   "Launch" by asking for feedback, not money.

## The Anti-Patterns (What NOT to do)
*   **The "Big Launch":** Thinking a Product Hunt launch will solve sales. It won't.
*   **Paid Ads:** Burning cash before you know your pitch works.
*   **Content Marketing (Too Early):** Writing blogs that nobody reads because you have no distribution.

## B2B Sales Wisdom (Jen Abel / Sell the Alpha)
*   **Don't sell the problem:** They already know they have the problem.
*   **Don't sell the product:** They don't care about your features yet.
*   **Sell the Alpha:** Sell a unique insight or perspective on their industry that they *haven't* realized yet.
    *   *Bad:* "Our database is faster."
    *   *Good:* "Most teams think latency comes from compute, but we found 80% comes from serialization. We fixed that."

### references/lenny-b2b-start.md

# How to Get Your First 10 B2B Customers
*Source: Lenny Rachitsky's "How the biggest B2B companies got their first 10 customers"*

## The Core Finding
Lenny's research into companies like Slack, Stripe, Salesforce, and Figma reveals that B2B companies rely on just **three tactics** to get started. Marketing (ads, content, PR) almost never works for the first 10.

## Tactic 1: Personal Network (The "Warm Intro")
*Used by: Slack, Stripe, Yammer, Gusto*

This is the most common path. It is not about selling to your friends; it is about asking your friends for introductions to the right decision-makers.

*   **The Strategy:** Map your 1st and 2nd degree connections.
*   **The Pitch:** "I'm building something for [Role]. Who is the best person at your company to talk to about [Problem]?"
*   **Why it works:** B2B buyers buy on trust. A warm intro borrows trust.

## Tactic 2: Targeted Cold Outreach (The "Sniper")
*Used by: Salesforce, Box, Zoom, Segment*

If you don't have a network, you must build one. This is not "spray and pray." It is hyper-targeted.

*   **The Strategy:** Build a list of 50 perfect potential customers.
*   **The Alpha:** Do not pitch the product. Pitch an insight ("Alpha") about their business or industry.
*   **The Rule:** If the email could be sent to anyone else, it is spam. It must be specific to *them*.

## Tactic 3: Niche Communities (The "Watering Hole")
*Used by: Figma, Atlassian, Xero*

Find where your users hang out online (Subreddits, Discords, Slack groups) or offline.

*   **The Strategy:** Join the community and *add value* before selling.
*   **The Action:** Answer questions. Share resources. Be a helpful expert.
*   **The Pivot:** Once you have credibility, DM people who have the problem you solve.

## Anti-Patterns (What NOT to do)
*   **Press/PR:** Useless for B2B early on.
*   **Paid Ads:** Too expensive and low conversion before you have a brand.
*   **Content Marketing:** Takes too long to kick in (6-12 months).
*   **"Launching":** Product Hunt is for consumers or prosumers, not enterprise/mid-market buyers.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pors",
  "slug": "b2b-first-ten",
  "displayName": "B2B First Ten",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770896698466,
    "commit": "https://github.com/openclaw/skills/commit/3bbb2268c87c3e8394453d8c03e29628eeb85183"
  },
  "history": []
}
```

