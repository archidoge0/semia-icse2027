---
name: email-capture-generator
description: Build high-converting lead magnets, squeeze pages, and email capture funnels using proven 5-section conversion frameworks. Includes opt-in forms, thank you pages, and delivery automation hooks.
metadata:
  openclaw:
    requires:
      bins: []
      env: []
  tags:
    - email
    - lead-magnet
    - squeeze-page
    - opt-in
    - capture
    - funnel
    - marketing
  keywords:
    - "email capture"
    - "lead magnet"
    - "squeeze page"
    - "opt-in form"
    - "email list"
    - "conversion funnel"
    - "landing page"
  examples:
    - "Create a lead magnet landing page for a free ebook"
    - "Build an email capture funnel for a webinar"
    - "Design a newsletter signup squeeze page"
    - "Generate a free tool opt-in page"
---

# Email Capture Generator Skill

Build high-converting lead magnets, squeeze pages, and email capture funnels using proven conversion frameworks.

## The Email Capture Framework

### 5-Section Flow

Build email capture pages EXCLUSIVELY using this 5-section flow from top to bottom:

```
┌─────────────────────────────────────────────────────────┐
│ 1. HOOK (Hero Section)                                 │
│  ┌─────────────────────────────────────────────────┐   │
│  │  [Headline - Benefit-driven, specific]          │   │
│  └─────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────┐   │
│  │  [Subheadline - Expand on the promise]         │   │
│  └─────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────┐   │
│  │     [OPT-IN FORM]                               │   │
│  │     Email: [____________]                       │   │
│  │     [GET IT FREE]                              │   │
│  └─────────────────────────────────────────────────┘   │
│              [Lead magnet image]                       │
└─────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│ 2. VALUE (What's Inside)                               │
│    "Here's what you'll get:"                          │
│    ✓ [Benefit 1]                                      │
│    ✓ [Benefit 2]                                      │
│    ✓ [Benefit 3]                                      │
│         [Image showing the lead magnet]                │
└─────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│ 3. PROOF (Social Validation)                          │
│    Headline: "Join X+ subscribers"                    │
│    [Testimonial 1]                                    │
│    [Testimonial 2]                                    │
└─────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│ 4. URGENCY (Why Now)                                  │
│    "This offer expires..."                            │
│    [Scarcity element]                                 │
│    [Countdown timer if applicable]                    │
└─────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│ 5. REASSURANCE (Trust Builders)                       │
│    ✓ No spam, ever                                    │
│    ✓ Unsubscribe anytime                              │
│    ✓ [Privacy link] [Terms link]                     │
└─────────────────────────────────────────────────────────┘
```

### Section Breakdown

**1. HOOK (Hero Section)**
- Benefit-driven headline (specific, result-oriented)
- Subheadline expanding on the promise
- Email input field + CTA button
- Lead magnet visual (ebook, checklist, template preview)

**2. VALUE (What's Inside)**
- "Here's what you'll get" headline
- 3-5 bullet points with checkmarks
- Visual of the lead magnet (cover, preview, sample)

**3. PROOF (Social Validation)**
- Subscriber count
- 2-3 short testimonials
- Trust indicators (logos if applicable)

**4. URGENCY (Why Now)**
- Scarcity message (limited time, limited quantity)
- Countdown timer (optional)
- Reason to act now

**5. REASSURANCE (Trust Builders)**
- "No spam, ever" promise
- Unsubscribe guarantee
- Privacy/Terms links

## Template Variables

Replace these placeholders in your generated pages:

| Variable | Description |
|----------|-------------|
| `{{HEADLINE}}` | Main benefit-driven headline |
| `{{SUBHEADLINE}}` | Supporting description |
| `{{LEAD_MAGNET_NAME}}` | Name of the free offer |
| `{{BENEFIT_1}}` | First benefit bullet |
| `{{BENEFIT_2}}` | Second benefit bullet |
| `{{BENEFIT_3}}` | Third benefit bullet |
| `{{CTA_TEXT}}` | Button text (e.g., "Get It Free") |
| `{{EMAIL_PLACEHOLDER}}` | Input placeholder text |
| `{{SUBSCRIBER_COUNT}}` | Number of subscribers |
| `{{TESTIMONIAL_1}}` | First testimonial quote |
| `{{TESTIMONIAL_1_AUTHOR}}` | First testimonial author |
| `{{TESTIMONIAL_2}}` | Second testimonial quote |
| `{{TESTIMONIAL_2_AUTHOR}}` | Second testimonial author |
| `{{URGENCY_MESSAGE}}` | Scarcity/urgency text |
| `{{COUNTDOWN_DATE}}` | Expiration date (if applicable) |
| `{{LEAD_MAGNET_IMAGE}}` | Image of the free offer |
| `{{COMPANY_NAME}}` | Brand/company name |
| `{{PRIVACY_URL}}` | Privacy policy link |
| `{{TERMS_URL}}` | Terms of service link |

## Lead Magnet Types

This skill supports various lead magnet formats:

1. **Ebook** - Digital guide or report
2. **Checklist** - Printable or digital checklist
3. **Template** - Spreadsheet, Notion, or design template
4. **Quiz** - Interactive assessment with results delivered via email
5. **Free Tool** - Mini app or calculator
6. **Video Series** - Video course delivered via email
7. **Cheat Sheet** - Quick reference guide
8. **Swipe File** - Collection of examples

## Conversion Principles

### Headline Formulas
- "[Emotion] + [Specific Result] + [Timeframe]"
- Example: "Wake Up to 10x More Leads in 30 Days"
- "[Number] + [Specific Thing] + [in [Timeframe]]"
- Example: "7 Days to Your First 1,000 Email Subscribers"

### Form Best Practices
- Single field (email only) = highest conversion
- Place form above the fold
- Contrast button color from background
- Clear CTA: "Get My [Lead Magnet]" not "Submit"

### Above the Fold Must-Haves
1. Headline
2. Subheadline
3. Visual
4. Form

### Trust Elements Placement
- Before form (proof)
- After form (reassurance)

## File Structure

```
email-capture-generator/
├── SKILL.md                 # This file
├── templates/
│   ├── squeeze-page.html    # Basic squeeze page
│   ├── lead-magnet.html     # Detailed lead magnet page
│   └── thank-you.html       # Confirmation/thank you page
└── examples/
    ├── ebook-capture.md     # Example: ebook lead magnet
    ├── checklist-capture.md # Example: checklist lead magnet
```

## Example: Ebook Lead Magnet

**Lead Magnet:** "The Tiny Home Financing Guide"
**Target Audience:** Prospective tiny home buyers
**Primary Benefit:** Understanding financing options

```
HOOK:
- Headline: "Get Your Tiny Home Faster with the Financing Guide 90% of Buyers Miss"
- Subhead: "Discover the 7 financing strategies that helped 1,000+ families afford their dream tiny home"
- CTA: "Send Me The Guide"

VALUE:
- ✓ 7 proven financing strategies
- ✓ Comparison charts
- ✓ Lender contact list
- ✓ Mistakes to avoid

PROOF:
- "Join 5,000+ tiny home enthusiasts"
- Testimonial from satisfied reader

URGENCY:
- "This free guide is available for a limited time"

REASSURANCE:
- "We respect your privacy. No spam, ever."
```

## [Additional Markdown]

### examples/checklist-capture.md

# Example: Checklist Lead Magnet

**Lead Magnet:** "The 30-Day Skin Transformation Checklist"
**Target Audience:** People with dry/sensitive skin looking for a skincare routine
**Primary Benefit:** A step-by-step daily routine to transform skin

## Page Content

### 1. HOOK (Hero Section)

**Headline:**
> "Transform Your Skin in 30 Days — Without Expensive Products"

**Subheadline:**
> "Download our free checklist and follow the exact routine that helped 10,000+ people achieve radiant, healthy skin"

**CTA Button:**
> "Get My Free Checklist"

**Lead Magnet Image:**
> [Checklist preview showing 30 boxes]

### 2. VALUE (What's Inside)

- ✓ Day-by-day skincare routine (morning & night)
- ✓ Product recommendations for every budget
- ✓ Ingredient checklist — what to avoid
- ✓ Progress tracker template
- ✓ Bonus: Meal plan for glowing skin

### 3. PROOF (Social Validation)

**Subscriber Count:** "Join 10,000+ skin transformation journey"

**Testimonial 1:**
> "I was skeptical, but the checklist made it so simple. My skin has never looked better!"
> — Jessica L., Miami, FL

**Testimonial 2:**
> "Finally, a routine that actually works. No complicated steps, just results."
> — Amanda K., Seattle, WA

### 4. URGENCY (Why Now)

**Headline:** "Free Download — Limited Time"

**Message:** "This checklist is free during our brand launch. Get it now before we add it to our paid kit."

### 5. REASSURANCE (Trust Builders)

- ✓ No spam, ever. Unsubscribe anytime.
- ✓ Your privacy is protected.
- [Privacy Policy] [Terms of Service]

---

## Template Variables Filled

| Variable | Value |
|----------|-------|
| `{{HEADLINE}}` | Transform Your Skin in 30 Days — Without Expensive Products |
| `{{SUBHEADLINE}}` | Download our free checklist and follow the exact routine that helped 10,000+ people achieve radiant, healthy skin |
| `{{LEAD_MAGNET_NAME}}` | The 30-Day Skin Transformation Checklist |
| `{{BENEFIT_1}}` | Day-by-day skincare routine (morning & night) |
| `{{BENEFIT_2}}` | Product recommendations for every budget |
| `{{BENEFIT_3}}` | Ingredient checklist — what to avoid |
| `{{BENEFIT_4}}` | Progress tracker template |
| `{{BENEFIT_5}}` | Bonus: Meal plan for glowing skin |
| `{{CTA_TEXT}}` | Get My Free Checklist |
| `{{EMAIL_PLACEHOLDER}}` | Enter your email to download |
| `{{SUBSCRIBER_COUNT}}` | 10,000 |
| `{{TESTIMONIAL_1}}` | I was skeptical, but the checklist made it so simple. My skin has never looked better! |
| `{{TESTIMONIAL_1_AUTHOR}}` | Jessica L., Miami, FL |
| `{{TESTIMONIAL_2}}` | Finally, a routine that actually works. No complicated steps, just results. |
| `{{TESTIMONIAL_2_AUTHOR}}` | Amanda K., Seattle, WA |
| `{{URGENCY_HEADLINE}}` | Free Download — Limited Time |
| `{{URGENCY_MESSAGE}}` | This checklist is free during our brand launch. Get it now before we add it to our paid kit. |

### examples/ebook-capture.md

# Example: Ebook Lead Magnet

**Lead Magnet:** "The Tiny Home Financing Guide"
**Target Audience:** Prospective tiny home buyers
**Primary Benefit:** Understanding financing options

## Page Content

### 1. HOOK (Hero Section)

**Headline:**
> "Get Your Tiny Home Faster with the Financing Guide 90% of Buyers Miss"

**Subheadline:**
> "Discover the 7 financing strategies that helped 1,000+ families afford their dream tiny home"

**CTA Button:**
> "Send Me The Guide"

**Lead Magnet Image:**
> [Ebook cover showing "Tiny Home Financing Guide"]

### 2. VALUE (What's Inside)

- ✓ 7 proven financing strategies explained
- ✓ Side-by-side comparison charts
- ✓ Exclusive lender contact list
- ✓ Common mistakes to avoid
- ✓ Bonus: Loan application checklist

### 3. PROOF (Social Validation)

**Subscriber Count:** "Join 5,000+ tiny home enthusiasts"

**Testimonial 1:**
> "This guide saved me months of research. I found a lender in week 1!"
> — Sarah M., Austin, TX

**Testimonial 2:**
> "Finally understood my options. Went from confused to pre-approved in 30 days."
> — Mike R., Denver, CO

### 4. URGENCY (Why Now)

**Headline:** "Free for a Limited Time"

**Message:** "This comprehensive guide is free during our beta. Sign up now to lock in permanent free access."

### 5. REASSURANCE (Trust Builders)

- ✓ No spam, ever. Unsubscribe anytime.
- ✓ Your email is 100% secure.
- [Privacy Policy] [Terms of Service]

---

## Template Variables Filled

| Variable | Value |
|----------|-------|
| `{{HEADLINE}}` | Get Your Tiny Home Faster with the Financing Guide 90% of Buyers Miss |
| `{{SUBHEADLINE}}` | Discover the 7 financing strategies that helped 1,000+ families afford their dream tiny home |
| `{{LEAD_MAGNET_NAME}}` | The Tiny Home Financing Guide |
| `{{BENEFIT_1}}` | 7 proven financing strategies explained |
| `{{BENEFIT_2}}` | Side-by-side comparison charts |
| `{{BENEFIT_3}}` | Exclusive lender contact list |
| `{{BENEFIT_4}}` | Common mistakes to avoid |
| `{{BENEFIT_5}}` | Bonus: Loan application checklist |
| `{{CTA_TEXT}}` | Send Me The Guide |
| `{{EMAIL_PLACEHOLDER}}` | Enter your email address |
| `{{SUBSCRIBER_COUNT}}` | 5,000 |
| `{{TESTIMONIAL_1}}` | This guide saved me months of research. I found a lender in week 1! |
| `{{TESTIMONIAL_1_AUTHOR}}` | Sarah M., Austin, TX |
| `{{TESTIMONIAL_2}}` | Finally understood my options. Went from confused to pre-approved in 30 days. |
| `{{TESTIMONIAL_2_AUTHOR}}` | Mike R., Denver, CO |
| `{{URGENCY_HEADLINE}}` | Free for a Limited Time |
| `{{URGENCY_MESSAGE}}` | This comprehensive guide is free during our beta. Sign up now to lock in permanent free access. |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cameron-jovan",
  "slug": "email-capture-generator",
  "displayName": "Email Capture Generator",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1772015919710,
    "commit": "https://github.com/openclaw/skills/commit/69915e2648b6dfd9a36ce08d4f71483ce9989832"
  },
  "history": []
}
```

### templates/squeeze-page.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{HEADLINE}} | {{COMPANY_NAME}}</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; color: #333; }
        
        :root {
            --primary: #2D3436;
            --accent: #0984E3;
            --cta-bg: #E17055;
            --cta-text: #FFFFFF;
            --bg-light: #F8F9FA;
            --text-muted: #636E72;
        }
        
        .container { max-width: 900px; margin: 0 auto; padding: 0 20px; }
        
        /* ============================================
           1. HOOK (HERO SECTION)
        ============================================ */
        .hero {
            background: linear-gradient(135deg, #F8F9FA 0%, #E8ECEF 100%);
            padding: 80px 0;
            text-align: center;
        }
        .hero h1 {
            font-size: 42px;
            font-weight: 700;
            margin-bottom: 15px;
            line-height: 1.2;
            max-width: 700px;
            margin-left: auto;
            margin-right: auto;
        }
        .hero .subheadline {
            font-size: 20px;
            color: var(--text-muted);
            margin-bottom: 40px;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
        }
        
        /* OPT-IN FORM */
        .optin-form {
            max-width: 500px;
            margin: 0 auto 40px;
            background: #fff;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }
        .optin-form input[type="email"] {
            width: 100%;
            padding: 16px 20px;
            font-size: 16px;
            border: 2px solid #E0E0E0;
            border-radius: 8px;
            margin-bottom: 15px;
            transition: border-color 0.2s;
        }
        .optin-form input[type="email"]:focus {
            outline: none;
            border-color: var(--accent);
        }
        .optin-form .cta-button {
            width: 100%;
            display: block;
            background: var(--cta-bg);
            color: var(--cta-text);
            padding: 18px;
            font-size: 18px;
            font-weight: 600;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .optin-form .cta-button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(225, 112, 85, 0.3);
        }
        
        /* LEAD MAGNET VISUAL */
        .lead-magnet-visual {
            max-width: 300px;
            margin: 0 auto;
        }
        .lead-magnet-visual img {
            width: 100%;
            border-radius: 12px;
            box-shadow: 0 15px 50px rgba(0,0,0,0.15);
        }
        
        /* ============================================
           2. VALUE (WHAT'S INSIDE)
        ============================================ */
        .value {
            background: #fff;
            padding: 80px 0;
        }
        .value h2 {
            font-size: 32px;
            text-align: center;
            margin-bottom: 40px;
        }
        .value-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 50px;
            align-items: center;
        }
        .value-list {
            list-style: none;
        }
        .value-list li {
            padding: 15px 0;
            font-size: 18px;
            display: flex;
            align-items: center;
            gap: 15px;
        }
        .value-list li::before {
            content: "✓";
            color: #00B894;
            font-weight: 700;
            font-size: 20px;
        }
        .value-image img {
            width: 100%;
            border-radius: 12px;
        }
        
        /* ============================================
           3. PROOF (SOCIAL VALIDATION)
        ============================================ */
        .proof {
            background: var(--bg-light);
            padding: 60px 0;
            text-align: center;
        }
        .proof h2 {
            font-size: 24px;
            margin-bottom: 30px;
        }
        .subscriber-count {
            font-size: 48px;
            font-weight: 700;
            color: var(--accent);
            margin-bottom: 40px;
        }
        .testimonials {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 30px;
            max-width: 800px;
            margin: 0 auto;
        }
        .testimonial {
            background: #fff;
            padding: 25px;
            border-radius: 12px;
            text-align: left;
        }
        .testimonial p {
            font-style: italic;
            margin-bottom: 15px;
        }
        .testimonial-author {
            font-weight: 600;
            color: var(--text-muted);
        }
        
        /* ============================================
           4. URGENCY (WHY NOW)
        ============================================ */
        .urgency {
            background: #FEF3F2;
            padding: 50px 0;
            text-align: center;
        }
        .urgency h3 {
            font-size: 24px;
            margin-bottom: 15px;
            color: #C0392B;
        }
        .urgency p {
            font-size: 18px;
            color: var(--text-muted);
        }
        .countdown {
            font-size: 32px;
            font-weight: 700;
            margin-top: 20px;
            color: #C0392B;
        }
        
        /* ============================================
           5. REASSURANCE (TRUST BUILDERS)
        ============================================ */
        .reassurance {
            background: #fff;
            padding: 40px 0;
            text-align: center;
            border-top: 1px solid #E0E0E0;
        }
        .reassurance p {
            color: var(--text-muted);
            font-size: 14px;
        }
        .reassurance-links {
            margin-top: 15px;
        }
        .reassurance-links a {
            color: var(--accent);
            text-decoration: none;
            margin: 0 10px;
        }
        
        @media (max-width: 768px) {
            .hero h1 { font-size: 28px; }
            .value-grid { grid-template-columns: 1fr; }
            .testimonials { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>

    <!-- 1. HOOK (HERO SECTION) -->
    <section class="hero">
        <div class="container">
            <h1>{{HEADLINE}}</h1>
            <p class="subheadline">{{SUBHEADLINE}}</p>
            
            <div class="optin-form">
                <form action="{{FORM_ACTION}}" method="post">
                    <input type="email" name="email" placeholder="{{EMAIL_PLACEHOLDER}}" required>
                    <button type="submit" class="cta-button">{{CTA_TEXT}}</button>
                </form>
            </div>
            
            <div class="lead-magnet-visual">
                <img src="{{LEAD_MAGNET_IMAGE}}" alt="{{LEAD_MAGNET_NAME}}">
            </div>
        </div>
    </section>

    <!-- 2. VALUE (WHAT'S INSIDE) -->
    <section class="value">
        <div class="container">
            <h2>Here's what you'll get:</h2>
            <div class="value-grid">
                <ul class="value-list">
                    <li>{{BENEFIT_1}}</li>
                    <li>{{BENEFIT_2}}</li>
                    <li>{{BENEFIT_3}}</li>
                    <li>{{BENEFIT_4}}</li>
                    <li>{{BENEFIT_5}}</li>
                </ul>
                <div class="value-image">
                    <img src="{{VALUE_IMAGE}}" alt="{{LEAD_MAGNET_NAME}} preview">
                </div>
            </div>
        </div>
    </section>

    <!-- 3. PROOF (SOCIAL VALIDATION) -->
    <section class="proof">
        <div class="container">
            <h2>Join {{SUBSCRIBER_COUNT}}+ subscribers</h2>
            <div class="subscriber-count">{{SUBSCRIBER_COUNT}}+</div>
            <div class="testimonials">
                <div class="testimonial">
                    <p>"{{TESTIMONIAL_1}}"</p>
                    <p class="testimonial-author">- {{TESTIMONIAL_1_AUTHOR}}</p>
                </div>
                <div class="testimonial">
                    <p>"{{TESTIMONIAL_2}}"</p>
                    <p class="testimonial-author">- {{TESTIMONIAL_2_AUTHOR}}</p>
                </div>
            </div>
        </div>
    </section>

    <!-- 4. URGENCY (WHY NOW) -->
    <section class="urgency">
        <div class="container">
            <h3>{{URGENCY_HEADLINE}}</h3>
            <p>{{URGENCY_MESSAGE}}</p>
            {{#if COUNTDOWN_DATE}}
            <div class="countdown">{{COUNTDOWN_DATE}}</div>
            {{/if}}
        </div>
    </section>

    <!-- 5. REASSURANCE (TRUST BUILDERS) -->
    <section class="reassurance">
        <div class="container">
            <p>✓ No spam, ever. Unsubscribe anytime.</p>
            <div class="reassurance-links">
                <a href="{{PRIVACY_URL}}">Privacy Policy</a>
                <a href="{{TERMS_URL}}">Terms of Service</a>
            </div>
        </div>
    </section>

</body>
</html>
```

