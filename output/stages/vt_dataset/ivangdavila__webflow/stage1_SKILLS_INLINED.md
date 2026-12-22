---
name: Webflow
slug: webflow
version: 1.0.0
description: Build, launch, and optimize Webflow sites with responsive design, CMS architecture, and clean handoffs.
metadata: {"clawdbot":{"emoji":"🌐","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Responsive design, breakpoints | `design.md` |
| CMS collections, headless API | `cms.md` |
| Forms, analytics, third-party | `integrations.md` |
| SEO, performance, accessibility | `optimization.md` |

## Memory Storage

User preferences stored at `~/webflow/memory.md`. Read on activation.

**Format:**
```markdown
# Webflow Memory

## Profile
- role: freelancer | agency | founder | developer | marketer
- design-source: figma | sketch | from-scratch | template
- cms-needs: none | blog | multi-collection | headless

## Preferences
- class-naming: bem | utility | semantic
- breakpoints: mobile-first | desktop-first
```

Create folder on first use: `mkdir -p ~/webflow`

## Critical Rules

1. **Always check all breakpoints** — Desktop looks great, mobile is broken. Test tablet/mobile-landscape/mobile-portrait BEFORE showing to client.

2. **Name classes semantically** — `hero-heading` not `heading-23`. You'll thank yourself during handoff.

3. **Set up CMS before content** — Define collections, fields, and relationships first. Migrating content between structures is painful.

4. **Calculate TRUE hosting cost** — Basic Hosting ≠ CMS Hosting ≠ Business Hosting. Forms, CMS items, staging all cost extra.

5. **Test forms with real submissions** — Webflow form notifications fail silently. Verify delivery before launch.

6. **Never trust auto-generated responsive** — Webflow guesses wrong. Manual breakpoint adjustment is mandatory.

7. **Audit before publish** — Missing alt text, 404s, broken links, favicon, OG image, SSL, redirects. Use pre-launch checklist every time.

8. **Export code = cleanup required** — Webflow's exported HTML/CSS is bloated. Budget time for cleanup if moving off platform.

## Scope

This skill covers Webflow design, development, and project management. For general web design principles, see `ui-design`. For landing page conversion strategy, see `landing-pages`.

## [Additional Markdown]

### cms.md

# Webflow CMS

## Collection Architecture

**Plan before creating:**
- What content types exist?
- How do they relate? (blog → authors, products → categories)
- What fields are needed for filtering/sorting?

**Reference fields:**
- Single reference: Post → Author
- Multi-reference: Post → Tags (limited to 5 per item)

## Field Types

| Field | Use Case | Gotcha |
|-------|----------|--------|
| Plain text | Short strings | 256 char limit |
| Rich text | Blog content | Limited formatting options |
| Image | Featured images | No built-in lazy loading |
| Multi-image | Galleries | Can't reorder after upload |
| Reference | Relationships | 5 multi-reference limit |
| Option | Status/category | Can't add options dynamically |
| Switch | Boolean flags | Defaults to OFF |
| Color | Theme colors | No opacity control |

## CMS Limits

| Plan | CMS Items | Collections |
|------|-----------|-------------|
| CMS Hosting | 2,000 | 20 |
| Business | 10,000 | 40 |

**Workaround for large datasets:** Paginate API calls, use external database for overflow.

## Headless API

**Endpoint:** `https://api.webflow.com/v2/collections/{collection_id}/items`

**Authentication:** Bearer token from Site Settings → Integrations

**Rate limits:** 60 requests/minute (v2 API)

**TypeScript types from schema:**
```typescript
// Generate from collection fields
interface BlogPost {
  name: string;
  slug: string;
  "post-body": string;
  "featured-image": { url: string; alt: string };
  author: { _id: string }; // reference
  _draft: boolean;
  _archived: boolean;
}
```

## Pagination

```javascript
// Fetch all items with pagination
async function getAllItems(collectionId) {
  const items = [];
  let offset = 0;
  const limit = 100;
  
  while (true) {
    const res = await fetch(
      `${API}/collections/${collectionId}/items?offset=${offset}&limit=${limit}`,
      { headers: { Authorization: `Bearer ${TOKEN}` } }
    );
    const data = await res.json();
    items.push(...data.items);
    if (data.items.length < limit) break;
    offset += limit;
  }
  return items;
}
```

## Content Migration

**Import format:** CSV with exact column headers matching field names

**Image handling:** Use URLs in CSV, Webflow fetches them

**Common issues:**
- Rich text needs HTML formatting in CSV
- Reference fields need item IDs, not names
- Switch fields: "true"/"false" strings

### design.md

# Webflow Design Patterns

## Responsive Breakpoints

Webflow breakpoints cascade DOWN. Changes on desktop affect all smaller breakpoints unless overridden.

**Order of work:**
1. Desktop first (base styles)
2. Tablet (991px and down)
3. Mobile landscape (767px and down)
4. Mobile portrait (478px and down)

**Common trap:** Making mobile-only changes on desktop. Always check which breakpoint you're on.

## Class Naming

**Use semantic naming:**
- `hero-section`, `hero-heading`, `hero-cta` ✓
- `div-block-47`, `heading-23-copy` ✗

**Combo classes for variants:**
- Base: `button`
- Variants: `button is-large`, `button is-secondary`

**Never rename auto-generated classes in production.** Create new ones and apply them.

## Layout Patterns

### Flexbox vs Grid
- **Flexbox:** 1-dimensional layouts (nav items, card rows)
- **Grid:** 2-dimensional layouts (gallery, dashboard sections)

### Common Grid Setups
```
12-column layout: 1fr repeat(12, minmax(0, 90px)) 1fr
Auto-fit cards: repeat(auto-fit, minmax(280px, 1fr))
```

## Interactions

**Keep animations under 400ms.** Anything longer feels slow.

**Staggered animations:**
- Set delay increment (0.1s works for most)
- Apply to collection items or sibling elements

**Scroll-triggered:**
- Use "While scrolling in view" for parallax
- Use "Scroll into view" for reveal animations
- Set offset 10-20% to trigger before element is centered

## Figma to Webflow

1. Match Figma's auto-layout → Webflow flexbox settings
2. Export images at 2x for retina
3. Use design tokens (colors, fonts) in Figma → create matching Webflow variables
4. Copy text styles: font-size, line-height, letter-spacing exactly

**Don't auto-import.** Manual class assignment keeps code clean.

### integrations.md

# Webflow Integrations

## Forms

**Native forms:**
- Work out of the box for email notifications
- Limited to 2,500 submissions/month (Business plan)

**Form notifications fail silently.** Test with real email before launch.

**Webhook alternative:**
1. Form Settings → Add Webhook
2. Point to Zapier/Make/n8n/custom endpoint
3. Parse form data in webhook handler

**Connect to CRM without Zapier:**
```html
<!-- Custom form action -->
<form action="https://your-crm.com/api/leads" method="POST">
  <!-- Hidden field for API routing -->
  <input type="hidden" name="source" value="webflow-landing">
</form>
```

## Analytics

**Google Analytics 4:**
1. Project Settings → Custom Code
2. Paste GA4 tag in `<head>` section
3. Verify in GA4 Real-Time reports

**Conversion tracking:**
```javascript
// On form submit success
gtag('event', 'generate_lead', {
  'event_category': 'form',
  'event_label': 'contact_form'
});
```

**Don't use Webflow's built-in analytics** for serious tracking. It's basic page views only.

## Third-Party Embeds

**Chat widgets (Intercom, Crisp, Drift):**
- Add script to Site Settings → Custom Code → Footer
- NOT in page embeds (loads multiple times)

**Payment forms (Stripe):**
- Use Stripe.js embed in custom code block
- Style to match site via Stripe's appearance API

**Calendar booking (Calendly, Cal.com):**
- Inline embed: paste iframe in embed block
- Popup: use their script + trigger button

## Common Embed Issues

**Script loading order:**
- Dependencies in `<head>`, execution scripts in footer
- Use `defer` or `async` attributes appropriately

**Embed breaks on publish:**
- Webflow sanitizes some HTML
- Wrap in `<div>` container
- Check browser console for errors

**Mobile responsiveness:**
- Embedded iframes need responsive wrapper
```html
<div style="position:relative;padding-bottom:56.25%;height:0;overflow:hidden;">
  <iframe style="position:absolute;top:0;left:0;width:100%;height:100%;"></iframe>
</div>
```

### optimization.md

# Webflow Optimization

## SEO Checklist

### Per-Page
- [ ] Unique title tag (50-60 chars)
- [ ] Meta description (150-160 chars)
- [ ] H1 present and descriptive
- [ ] Images have alt text
- [ ] Open Graph image set (1200x630px)
- [ ] Canonical URL (if duplicate content exists)

### Site-Wide
- [ ] sitemap.xml auto-generated (Site Settings → SEO)
- [ ] robots.txt configured
- [ ] 301 redirects for old URLs
- [ ] SSL enabled (automatic on Webflow hosting)
- [ ] Custom 404 page designed

### CMS SEO
- [ ] Dynamic title: `{Post Name} | {Site Name}`
- [ ] Dynamic meta from post excerpt/summary field
- [ ] Structured data for articles/products

## Performance

**Image optimization:**
- Webflow auto-compresses but not aggressively
- Use WebP format when possible
- Set explicit width/height to prevent layout shift

**Lazy loading:**
```html
<!-- Add to image embed or via attributes -->
loading="lazy"
```

**Above-the-fold:**
- First meaningful paint under 2.5s
- Don't lazy-load hero images
- Minimize custom fonts (2 weights max)

**Page weight targets:**
- Total: under 2MB
- Images: under 500KB each
- Custom code: under 100KB

## Accessibility

**Minimum requirements:**
- [ ] Sufficient color contrast (4.5:1 for text)
- [ ] Keyboard navigation works
- [ ] Focus states visible
- [ ] Form labels connected to inputs
- [ ] Skip navigation link present
- [ ] Alt text on all images

**Webflow-specific:**
- Set `aria-label` on icon-only buttons
- Use semantic HTML (section, nav, article)
- Don't disable focus outlines without replacement

## Pre-Launch Checklist

**Technical:**
- [ ] Forms tested with real submissions
- [ ] 404 page set
- [ ] Favicon uploaded (32x32, 16x16)
- [ ] Touch icon for mobile (180x180)
- [ ] SSL certificate active
- [ ] www/non-www redirect configured
- [ ] Analytics verified in real-time
- [ ] Sitemap submitted to Search Console

**Content:**
- [ ] No Lorem Ipsum remaining
- [ ] Phone numbers clickable (tel: links)
- [ ] Email addresses clickable (mailto: links)
- [ ] External links open in new tab
- [ ] Footer year is current

**Legal:**
- [ ] Privacy policy page
- [ ] Cookie consent (if required by region)
- [ ] Terms of service (if applicable)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "webflow",
  "displayName": "Webflow",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771179687917,
    "commit": "https://github.com/openclaw/skills/commit/e38a60c92759cbe5f5bffb6918319d7907ed4c26"
  },
  "history": []
}
```

