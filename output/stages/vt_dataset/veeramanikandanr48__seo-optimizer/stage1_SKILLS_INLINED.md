---
name: seo-optimizer
description: This skill should be used when analyzing HTML/CSS websites for SEO optimization, fixing SEO issues, generating SEO reports, or implementing SEO best practices. Use when the user requests SEO audits, optimization, meta tag improvements, schema markup implementation, sitemap generation, or general search engine optimization tasks.
---

# SEO Optimizer

## Overview

This skill provides comprehensive SEO optimization capabilities for HTML/CSS websites. It analyzes websites for SEO issues, implements best practices, and generates optimization reports covering all critical SEO aspects including meta tags, heading structure, image optimization, schema markup, mobile optimization, and technical SEO.

## When to Use This Skill

Use this skill when the user requests:
- "Analyze my website for SEO issues"
- "Optimize this page for SEO"
- "Generate an SEO audit report"
- "Fix SEO problems on my website"
- "Add proper meta tags to my pages"
- "Implement schema markup"
- "Generate a sitemap"
- "Improve my site's search engine rankings"
- Any task related to search engine optimization for HTML/CSS websites

## Workflow

### 1. Initial SEO Analysis

Start with comprehensive analysis using the SEO analyzer script:

```bash
python scripts/seo_analyzer.py <directory_or_file>
```

This script analyzes HTML files and generates a detailed report covering:
- Title tags (length, presence, uniqueness)
- Meta descriptions (length, presence)
- Heading structure (H1-H6 hierarchy)
- Image alt attributes
- Open Graph tags
- Twitter Card tags
- Schema.org markup
- HTML lang attribute
- Viewport and charset meta tags
- Canonical URLs
- Content length

**Output Options**:
- Default: Human-readable text report with issues, warnings, and good practices
- `--json`: Machine-readable JSON format for programmatic processing

**Example Usage**:
```bash
# Analyze single file
python scripts/seo_analyzer.py index.html

# Analyze entire directory
python scripts/seo_analyzer.py ./public

# Get JSON output
python scripts/seo_analyzer.py ./public --json
```

### 2. Review Analysis Results

The analyzer categorizes findings into three levels:

**Critical Issues (🔴)** - Fix immediately:
- Missing title tags
- Missing meta descriptions
- Missing H1 headings
- Images without alt attributes
- Missing HTML lang attribute

**Warnings (⚠️)** - Fix soon for optimal SEO:
- Suboptimal title/description lengths
- Multiple H1 tags
- Missing Open Graph or Twitter Card tags
- Missing viewport meta tag
- Missing schema markup
- Heading hierarchy issues

**Good Practices (✅)** - Already optimized:
- Properly formatted elements
- Correct lengths
- Present required tags

### 3. Prioritize and Fix Issues

Address issues in priority order:

#### Priority 1: Critical Issues

**Missing or Poor Title Tags**:
```html
<!-- Add unique, descriptive title to <head> -->
<title>Primary Keyword - Secondary Keyword | Brand Name</title>
```
- Keep 50-60 characters
- Include target keywords at the beginning
- Make unique for each page

**Missing Meta Descriptions**:
```html
<!-- Add compelling description to <head> -->
<meta name="description" content="Clear, concise description that includes target keywords and encourages clicks. 150-160 characters.">
```

**Missing H1 or Multiple H1s**:
- Ensure exactly ONE H1 per page
- H1 should describe the main topic
- Should match or relate to title tag

**Images Without Alt Text**:
```html
<!-- Add descriptive alt text to all images -->
<img src="image.jpg" alt="Descriptive text explaining image content">
```

**Missing HTML Lang Attribute**:
```html
<!-- Add to opening <html> tag -->
<html lang="en">
```

#### Priority 2: Important Optimizations

**Viewport Meta Tag** (critical for mobile SEO):
```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

**Charset Declaration**:
```html
<meta charset="UTF-8">
```

**Open Graph Tags** (for social media sharing):
```html
<meta property="og:title" content="Your Page Title">
<meta property="og:description" content="Your page description">
<meta property="og:image" content="https://example.com/image.jpg">
<meta property="og:url" content="https://example.com/page-url">
<meta property="og:type" content="website">
```

**Twitter Card Tags**:
```html
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Your Page Title">
<meta name="twitter:description" content="Your page description">
<meta name="twitter:image" content="https://example.com/image.jpg">
```

**Canonical URL**:
```html
<link rel="canonical" href="https://example.com/preferred-url">
```

#### Priority 3: Advanced Optimization

**Schema Markup** - Refer to `references/schema_markup_guide.md` for detailed implementation. Common types:
- Organization (homepage)
- Article/BlogPosting (blog posts)
- LocalBusiness (local businesses)
- Breadcrumb (navigation)
- FAQ (FAQ pages)
- Product (e-commerce)

Example implementation:
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Article Title",
  "author": {
    "@type": "Person",
    "name": "Author Name"
  },
  "datePublished": "2024-01-15",
  "image": "https://example.com/image.jpg"
}
</script>
```

### 4. Generate or Update Sitemap

After fixing issues, generate an XML sitemap:

```bash
python scripts/generate_sitemap.py <directory> <base_url> [output_file]
```

**Example**:
```bash
# Generate sitemap for website
python scripts/generate_sitemap.py ./public https://example.com

# Specify output location
python scripts/generate_sitemap.py ./public https://example.com ./public/sitemap.xml
```

The script:
- Automatically finds all HTML files
- Generates proper URLs
- Includes lastmod dates
- Estimates priority and changefreq values
- Creates properly formatted XML sitemap

**After generation**:
1. Upload sitemap.xml to website root
2. Add reference to robots.txt
3. Submit to Google Search Console and Bing Webmaster Tools

### 5. Update robots.txt

Use the template from `assets/robots.txt` and customize:

```
User-agent: *
Allow: /

# Block sensitive directories
Disallow: /admin/
Disallow: /private/

# Reference your sitemap
Sitemap: https://yourdomain.com/sitemap.xml
```

Place robots.txt in website root directory.

### 6. Verify and Test

After implementing fixes:

**Local Testing**:
1. Run the SEO analyzer again to verify fixes
2. Check that all critical issues are resolved
3. Ensure no new issues were introduced

**Online Testing**:
1. Deploy changes to production
2. Test with Google Rich Results Test: https://search.google.com/test/rich-results
3. Validate schema markup: https://validator.schema.org/
4. Check mobile-friendliness: https://search.google.com/test/mobile-friendly
5. Monitor in Google Search Console

### 7. Ongoing Optimization

**Regular maintenance**:
- Update sitemap when adding new pages
- Keep meta descriptions fresh and compelling
- Ensure new images have alt text
- Add schema markup to new content types
- Monitor Search Console for issues
- Update content regularly

## Common Optimization Patterns

### Pattern 1: New Website Setup

For a brand new HTML/CSS website:

1. Run initial analysis: `python scripts/seo_analyzer.py ./public`
2. Add essential meta tags to all pages (title, description, viewport)
3. Ensure proper heading structure (one H1 per page)
4. Add alt text to all images
5. Implement organization schema on homepage
6. Generate sitemap: `python scripts/generate_sitemap.py ./public https://yourdomain.com`
7. Create robots.txt from template
8. Deploy and submit sitemap to search engines

### Pattern 2: Existing Website Audit

For an existing website needing optimization:

1. Run comprehensive analysis: `python scripts/seo_analyzer.py ./public`
2. Identify and prioritize issues (critical first)
3. Fix critical issues across all pages
4. Add missing Open Graph and Twitter Card tags
5. Implement schema markup for appropriate pages
6. Regenerate sitemap with updates
7. Verify fixes with analyzer
8. Deploy and monitor

### Pattern 3: Single Page Optimization

For optimizing a specific page:

1. Analyze specific file: `python scripts/seo_analyzer.py page.html`
2. Fix identified issues
3. Optimize title and meta description for target keywords
4. Ensure proper heading hierarchy
5. Add appropriate schema markup for page type
6. Verify with analyzer
7. Update sitemap if new page

### Pattern 4: Blog Post Optimization

For blog posts and articles:

1. Ensure unique title (50-60 chars) with target keyword
2. Write compelling meta description (150-160 chars)
3. Use single H1 for article title
4. Implement proper H2/H3 hierarchy for sections
5. Add alt text to all images
6. Implement Article or BlogPosting schema (see `references/schema_markup_guide.md`)
7. Add Open Graph and Twitter Card tags for social sharing
8. Include author information
9. Add breadcrumb schema for navigation

## Reference Materials

### Detailed Guides

**`references/seo_checklist.md`**:
Comprehensive checklist covering all SEO aspects:
- Title tags and meta descriptions guidelines
- Heading structure best practices
- Image optimization techniques
- URL structure recommendations
- Internal linking strategies
- Page speed optimization
- Mobile optimization requirements
- Semantic HTML usage
- Complete technical SEO checklist

Reference this for detailed specifications on any SEO element.

**`references/schema_markup_guide.md`**:
Complete guide for implementing schema.org structured data:
- JSON-LD implementation (recommended format)
- 10+ common schema types with examples
- Organization, LocalBusiness, Article, BlogPosting, FAQ, Product, etc.
- Required properties for each type
- Best practices and common mistakes
- Validation tools and resources

Reference this when implementing schema markup for any content type.

### Scripts

**`scripts/seo_analyzer.py`**:
Python script for automated SEO analysis. Analyzes HTML files for common issues and generates detailed reports. Can output text or JSON format. Deterministic and reliable for repeated analysis.

**`scripts/generate_sitemap.py`**:
Python script for generating XML sitemaps. Automatically crawls directories, estimates priorities and change frequencies, and generates properly formatted sitemaps ready for submission to search engines.

### Assets

**`assets/robots.txt`**:
Template robots.txt file with common configurations and comments. Customize for specific needs and place in website root directory.

## Key Principles

1. **User-First**: Optimize for users first, search engines second. Good user experience leads to better SEO.

2. **Unique Content**: Every page should have unique title, description, and H1. Duplicate content hurts SEO.

3. **Mobile-First**: Google uses mobile-first indexing. Always include viewport meta tag and ensure mobile responsiveness.

4. **Accessibility = SEO**: Accessible websites (alt text, semantic HTML, proper headings) rank better.

5. **Quality Over Quantity**: Substantial, valuable content ranks better than thin content. Aim for comprehensive pages.

6. **Technical Foundation**: Fix critical technical issues (missing tags, broken structure) before advanced optimization.

7. **Structured Data**: Schema markup helps search engines understand content and can lead to rich results.

8. **Regular Updates**: SEO is ongoing. Keep content fresh, monitor analytics, and adapt to algorithm changes.

9. **Natural Language**: Write for humans using natural language. Avoid keyword stuffing.

10. **Validation**: Always validate changes with testing tools before deploying to production.

## Tips for Maximum Impact

- **Start with critical issues**: Fix missing title tags and meta descriptions first - these have the biggest impact
- **Be consistent**: Apply optimizations across all pages, not just homepage
- **Use semantic HTML**: Use proper HTML5 semantic tags (`<header>`, `<nav>`, `<main>`, `<article>`, `<aside>`, `<footer>`)
- **Optimize images**: Compress images, use descriptive filenames, always include alt text
- **Internal linking**: Link to related pages with descriptive anchor text
- **Page speed matters**: Fast-loading pages rank better
- **Test on mobile**: Majority of searches are mobile - ensure excellent mobile experience
- **Monitor Search Console**: Use Google Search Console to track performance and identify issues
- **Update regularly**: Fresh content signals active, valuable websites

## Quick Reference Commands

```bash
# Analyze single file
python scripts/seo_analyzer.py index.html

# Analyze entire website
python scripts/seo_analyzer.py ./public

# Generate sitemap
python scripts/generate_sitemap.py ./public https://example.com

# Get JSON analysis output
python scripts/seo_analyzer.py ./public --json
```

## [Additional Markdown]

### references/schema_markup_guide.md

# Schema Markup Guide

Complete guide for implementing schema.org structured data on HTML websites.

## What is Schema Markup?

Schema markup (structured data) is code that helps search engines understand your content better and display rich results in search. It uses vocabulary from schema.org to provide context about your page content.

## Why Use Schema Markup?

1. **Rich Results**: Enhanced search listings with images, ratings, prices, etc.
2. **Better CTR**: Rich results stand out and get more clicks
3. **Voice Search**: Helps voice assistants understand and use your content
4. **Knowledge Graph**: Can appear in Google's Knowledge Graph
5. **Competitive Advantage**: Many sites don't use schema markup

## Implementation Formats

Schema markup can be implemented in three formats. **JSON-LD is recommended** by Google.

### 1. JSON-LD (Recommended)
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Your Article Title"
}
</script>
```

### 2. Microdata
```html
<div itemscope itemtype="https://schema.org/Article">
  <h1 itemprop="headline">Your Article Title</h1>
</div>
```

### 3. RDFa
```html
<div vocab="https://schema.org/" typeof="Article">
  <h1 property="headline">Your Article Title</h1>
</div>
```

## Common Schema Types for HTML Websites

### 1. Organization Schema

Use on your homepage or about page to define your organization.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Your Company Name",
  "url": "https://example.com",
  "logo": "https://example.com/logo.png",
  "description": "Brief description of your organization",
  "contactPoint": {
    "@type": "ContactPoint",
    "telephone": "+1-555-555-5555",
    "contactType": "Customer Service",
    "areaServed": "US",
    "availableLanguage": "English"
  },
  "sameAs": [
    "https://facebook.com/yourcompany",
    "https://twitter.com/yourcompany",
    "https://linkedin.com/company/yourcompany"
  ]
}
</script>
```

### 2. LocalBusiness Schema

For businesses with physical locations.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Your Business Name",
  "image": "https://example.com/business-photo.jpg",
  "@id": "https://example.com",
  "url": "https://example.com",
  "telephone": "+1-555-555-5555",
  "priceRange": "$$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 Main St",
    "addressLocality": "City Name",
    "addressRegion": "State",
    "postalCode": "12345",
    "addressCountry": "US"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 40.7589,
    "longitude": -73.9851
  },
  "openingHoursSpecification": {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": [
      "Monday",
      "Tuesday",
      "Wednesday",
      "Thursday",
      "Friday"
    ],
    "opens": "09:00",
    "closes": "17:00"
  }
}
</script>
```

### 3. Article Schema

For blog posts, news articles, and editorial content.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Article Title - Keep Under 110 Characters",
  "image": [
    "https://example.com/article-image.jpg"
  ],
  "datePublished": "2024-01-15T08:00:00+00:00",
  "dateModified": "2024-01-15T09:00:00+00:00",
  "author": {
    "@type": "Person",
    "name": "Author Name",
    "url": "https://example.com/author/author-name"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Publisher Name",
    "logo": {
      "@type": "ImageObject",
      "url": "https://example.com/logo.png",
      "width": 600,
      "height": 60
    }
  },
  "description": "A brief description of the article content",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://example.com/article-url"
  }
}
</script>
```

**Note**: For Article schema, images must be at least 1200px wide, and logo must be 600px wide by 60px tall.

### 4. BlogPosting Schema

Similar to Article but specifically for blog posts.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Blog Post Title",
  "image": "https://example.com/blog-image.jpg",
  "datePublished": "2024-01-15T08:00:00+00:00",
  "dateModified": "2024-01-15T09:00:00+00:00",
  "author": {
    "@type": "Person",
    "name": "Author Name"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Blog Name",
    "logo": {
      "@type": "ImageObject",
      "url": "https://example.com/logo.png"
    }
  },
  "description": "Brief description of the blog post",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://example.com/blog/post-url"
  }
}
</script>
```

### 5. Breadcrumb Schema

For breadcrumb navigation - helps show site hierarchy in search results.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://example.com"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Blog",
      "item": "https://example.com/blog"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Article Title",
      "item": "https://example.com/blog/article"
    }
  ]
}
</script>
```

### 6. FAQ Schema

For pages with frequently asked questions - can show in FAQ rich results.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is schema markup?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Schema markup is structured data that helps search engines understand your content better. It can lead to rich results in search."
      }
    },
    {
      "@type": "Question",
      "name": "Why should I use schema markup?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Schema markup can help your pages appear with rich results in search, which can improve click-through rates and visibility."
      }
    }
  ]
}
</script>
```

### 7. WebSite Schema

For your homepage - enables sitelinks search box in Google.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "Your Website Name",
  "url": "https://example.com",
  "description": "Brief description of your website",
  "potentialAction": {
    "@type": "SearchAction",
    "target": {
      "@type": "EntryPoint",
      "urlTemplate": "https://example.com/search?q={search_term_string}"
    },
    "query-input": "required name=search_term_string"
  }
}
</script>
```

### 8. Product Schema

For product pages - can show price, availability, and ratings in search.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Product Name",
  "image": "https://example.com/product-image.jpg",
  "description": "Product description",
  "brand": {
    "@type": "Brand",
    "name": "Brand Name"
  },
  "sku": "SKU123",
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/product",
    "priceCurrency": "USD",
    "price": "29.99",
    "priceValidUntil": "2024-12-31",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition"
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.5",
    "reviewCount": "89"
  }
}
</script>
```

### 9. Review Schema

For review pages or product reviews.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Review",
  "itemReviewed": {
    "@type": "Product",
    "name": "Product Name",
    "image": "https://example.com/product.jpg"
  },
  "author": {
    "@type": "Person",
    "name": "Reviewer Name"
  },
  "reviewRating": {
    "@type": "Rating",
    "ratingValue": "4",
    "bestRating": "5",
    "worstRating": "1"
  },
  "reviewBody": "This is the review text content.",
  "datePublished": "2024-01-15"
}
</script>
```

### 10. Person Schema

For author pages or about pages.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "John Doe",
  "url": "https://example.com/about",
  "image": "https://example.com/john-doe.jpg",
  "jobTitle": "CEO",
  "worksFor": {
    "@type": "Organization",
    "name": "Company Name"
  },
  "sameAs": [
    "https://twitter.com/johndoe",
    "https://linkedin.com/in/johndoe"
  ],
  "email": "john@example.com"
}
</script>
```

## Best Practices

### 1. Use JSON-LD Format
- Easiest to implement and maintain
- Recommended by Google
- Doesn't interfere with existing HTML

### 2. Be Accurate and Complete
- Only markup content that's visible on the page
- Don't add false or misleading information
- Include all required properties for each type

### 3. Validate Your Markup
Use these tools to test:
- Google's Rich Results Test: https://search.google.com/test/rich-results
- Schema.org Validator: https://validator.schema.org/
- Google Search Console

### 4. Multiple Schemas on One Page
You can include multiple schemas:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "name": "Company Name",
      "url": "https://example.com"
    },
    {
      "@type": "Article",
      "headline": "Article Title",
      "author": {
        "@type": "Person",
        "name": "Author Name"
      }
    }
  ]
}
</script>
```

### 5. Common Required Properties

Different schema types require different properties. Here are the most common:

**Article/BlogPosting**:
- headline (required)
- image (required)
- datePublished (required)
- author (required)
- publisher (required)

**Organization**:
- name (required)
- url (required)

**LocalBusiness**:
- name (required)
- address (required)

**Product**:
- name (required)
- image (required)
- offers (required)

## Implementation Checklist

1. ✅ Identify appropriate schema types for your pages
2. ✅ Add schema markup to HTML (preferably JSON-LD in `<head>`)
3. ✅ Include all required properties
4. ✅ Validate using Google's Rich Results Test
5. ✅ Test on Search Console after deploying
6. ✅ Monitor performance in Search Console > Enhancements

## Common Mistakes to Avoid

1. ❌ Marking up content not visible to users
2. ❌ Using wrong schema type for content
3. ❌ Missing required properties
4. ❌ Invalid date formats (use ISO 8601: YYYY-MM-DD)
5. ❌ Invalid URLs (must be absolute, not relative)
6. ❌ Incorrect image dimensions for Article schema
7. ❌ Fake or misleading ratings/reviews

## Resources

- Schema.org Documentation: https://schema.org/
- Google Search Central: https://developers.google.com/search/docs/appearance/structured-data
- Rich Results Test: https://search.google.com/test/rich-results
- Schema Markup Generator Tools: Various online tools available

### references/seo_checklist.md

# SEO Optimization Checklist

Comprehensive guide for optimizing HTML/CSS websites for search engines.

## 1. Title Tags

**Critical for SEO** - Title tags are one of the most important on-page SEO elements.

### Requirements:
- **Must have**: Every page needs a unique `<title>` tag
- **Optimal length**: 50-60 characters (about 600 pixels)
- **Format**: Primary Keyword - Secondary Keyword | Brand Name
- **Placement**: Inside `<head>` section

### Best Practices:
- Place most important keywords at the beginning
- Make titles compelling and click-worthy
- Avoid keyword stuffing
- Each page should have a unique title
- Include brand name at the end for brand recognition

### Example:
```html
<title>Best SEO Practices for HTML Websites | YourBrand</title>
```

## 2. Meta Descriptions

**Important for CTR** - While not a direct ranking factor, meta descriptions influence click-through rates.

### Requirements:
- **Optimal length**: 150-160 characters
- **Must be unique**: Each page should have different description
- **Include CTA**: Add call-to-action when appropriate
- **Format**: `<meta name="description" content="...">`

### Best Practices:
- Summarize page content accurately
- Include target keywords naturally
- Make it compelling to encourage clicks
- Avoid duplicate descriptions across pages
- Write for humans, not just search engines

### Example:
```html
<meta name="description" content="Learn essential SEO practices for HTML websites. Improve rankings with our comprehensive guide covering meta tags, headings, and technical optimization.">
```

## 3. Heading Structure (H1-H6)

**Critical for content hierarchy** - Proper heading structure helps search engines understand content organization.

### Requirements:
- **Exactly one H1**: Each page should have one (and only one) H1 tag
- **Logical hierarchy**: Use H2-H6 in descending order
- **Include keywords**: Incorporate relevant keywords naturally
- **Descriptive**: Headings should clearly describe the section content

### Structure Guidelines:
```html
<h1>Main Page Title (Only One Per Page)</h1>
  <h2>Major Section</h2>
    <h3>Subsection</h3>
    <h3>Another Subsection</h3>
  <h2>Another Major Section</h2>
    <h3>Subsection</h3>
      <h4>Detail Level</h4>
```

### Best Practices:
- H1 should match or closely relate to the title tag
- Don't skip heading levels (e.g., H2 to H4)
- Use headings to break up content for readability
- Make headings descriptive and meaningful

## 4. Image Optimization

**Critical for accessibility and SEO** - Images need proper optimization for both search engines and users.

### Requirements:
- **Alt text**: Every image must have an alt attribute
- **File names**: Use descriptive, keyword-rich file names
- **File size**: Optimize images for fast loading
- **Format**: Use appropriate format (WebP, JPEG, PNG)

### Alt Text Best Practices:
- Describe the image content accurately
- Include relevant keywords naturally
- Keep it concise (125 characters or less)
- Leave alt empty for decorative images (`alt=""`)
- Don't start with "Image of" or "Picture of"

### Example:
```html
<!-- Good -->
<img src="responsive-web-design-example.jpg"
     alt="Responsive web design showing mobile, tablet, and desktop layouts">

<!-- Bad -->
<img src="img123.jpg" alt="">
<img src="image.jpg" alt="Image of responsive design picture">
```

### Image Optimization:
- Compress images without losing quality
- Use responsive images with `srcset`
- Implement lazy loading for below-fold images
- Add width and height attributes to prevent layout shift

```html
<img src="image.jpg"
     alt="Description"
     width="800"
     height="600"
     loading="lazy">
```

## 5. URL Structure

**Important for usability and SEO** - Clean, descriptive URLs are easier to understand and rank better.

### Best Practices:
- Use hyphens to separate words (not underscores)
- Keep URLs short and descriptive
- Include target keywords
- Use lowercase letters
- Avoid special characters and parameters when possible

### Examples:
```
✅ Good: https://example.com/seo-best-practices
✅ Good: https://example.com/blog/html-optimization
❌ Bad: https://example.com/page?id=123&cat=456
❌ Bad: https://example.com/Blog_Post_Title
```

## 6. Internal Linking

**Important for navigation and SEO** - Internal links help search engines discover content and establish site hierarchy.

### Best Practices:
- Use descriptive anchor text
- Link to related content
- Create a logical site structure
- Ensure important pages are easily accessible
- Use breadcrumb navigation

### Example:
```html
<!-- Good -->
<a href="/seo-guide/meta-tags">Learn about meta tags for SEO</a>

<!-- Bad -->
<a href="/page2.html">Click here</a>
```

## 7. Page Speed & Performance

**Critical ranking factor** - Fast-loading pages rank better and provide better user experience.

### Optimization Techniques:
- Minify HTML, CSS, and JavaScript
- Enable GZIP compression
- Optimize images
- Leverage browser caching
- Use a Content Delivery Network (CDN)
- Eliminate render-blocking resources
- Reduce server response time

### HTML Optimizations:
```html
<!-- Preload critical resources -->
<link rel="preload" href="critical.css" as="style">

<!-- Defer non-critical JavaScript -->
<script src="script.js" defer></script>

<!-- Lazy load images -->
<img src="image.jpg" loading="lazy" alt="Description">
```

## 8. Mobile Optimization

**Critical ranking factor** - Google uses mobile-first indexing.

### Requirements:
- **Viewport meta tag**: Must be present
- **Responsive design**: Site must work on all devices
- **Touch-friendly**: Buttons and links properly sized
- **Fast loading**: Mobile performance is crucial

### Essential Meta Tag:
```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

### Best Practices:
- Use responsive CSS (media queries, flexbox, grid)
- Test on multiple devices and screen sizes
- Ensure text is readable without zooming
- Make tap targets at least 48x48 pixels
- Avoid intrusive interstitials

## 9. Semantic HTML

**Important for accessibility and SEO** - Semantic HTML helps search engines understand content meaning.

### Use Semantic Tags:
```html
<header>Site header with logo and navigation</header>
<nav>Main navigation menu</nav>
<main>
  <article>Main content</article>
  <aside>Sidebar content</aside>
</main>
<footer>Site footer</footer>
```

### Benefits:
- Better content understanding by search engines
- Improved accessibility for screen readers
- Cleaner, more maintainable code

## 10. Schema Markup (Structured Data)

**Important for rich results** - Schema markup helps search engines display rich snippets.

### Common Schema Types:
- **Article**: Blog posts, news articles
- **Organization**: Company information
- **LocalBusiness**: Local business information
- **Product**: Product pages
- **Breadcrumb**: Breadcrumb navigation
- **FAQ**: Frequently asked questions

### Example (JSON-LD format):
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "SEO Best Practices for HTML Websites",
  "author": {
    "@type": "Person",
    "name": "John Doe"
  },
  "datePublished": "2024-01-15",
  "image": "https://example.com/article-image.jpg"
}
</script>
```

## 11. Canonical URLs

**Important for duplicate content** - Canonical tags prevent duplicate content issues.

### Usage:
```html
<link rel="canonical" href="https://example.com/preferred-url">
```

### When to Use:
- Pages accessible via multiple URLs
- Similar content on different pages
- Parameter-based URLs
- HTTP and HTTPS versions of same page

## 12. Robots Meta Tag

**Controls indexing** - Tells search engines how to index the page.

### Common Values:
```html
<!-- Allow indexing and following links (default) -->
<meta name="robots" content="index, follow">

<!-- Prevent indexing -->
<meta name="robots" content="noindex, follow">

<!-- Prevent following links -->
<meta name="robots" content="index, nofollow">

<!-- Prevent indexing and following -->
<meta name="robots" content="noindex, nofollow">
```

## 13. Open Graph Tags

**Important for social sharing** - Controls how content appears when shared on social media.

### Essential Open Graph Tags:
```html
<meta property="og:title" content="Your Page Title">
<meta property="og:description" content="Your page description">
<meta property="og:image" content="https://example.com/image.jpg">
<meta property="og:url" content="https://example.com/page">
<meta property="og:type" content="website">
```

## 14. Twitter Card Tags

**Important for Twitter sharing** - Controls how content appears on Twitter.

### Essential Twitter Card Tags:
```html
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Your Page Title">
<meta name="twitter:description" content="Your page description">
<meta name="twitter:image" content="https://example.com/image.jpg">
```

## 15. Language Declaration

**Important for international SEO** - Declares the page language.

### Requirements:
```html
<html lang="en">
```

### For Multi-language Sites:
```html
<!-- Alternate language versions -->
<link rel="alternate" hreflang="en" href="https://example.com/en/">
<link rel="alternate" hreflang="es" href="https://example.com/es/">
```

## 16. Content Quality

**Most important ranking factor** - Quality content is essential for SEO success.

### Best Practices:
- Write for humans first, search engines second
- Provide comprehensive, valuable information
- Keep content fresh and updated
- Use natural language and avoid keyword stuffing
- Aim for at least 300 words per page (more for important pages)
- Include multimedia (images, videos) when appropriate
- Break up content with headings and lists for readability

## 17. Technical SEO Checklist

### Essential Files:

**robots.txt**:
```
User-agent: *
Allow: /
Sitemap: https://example.com/sitemap.xml
```

**sitemap.xml**:
- Generate XML sitemap listing all pages
- Submit to search engines
- Update regularly

### Security:
- Use HTTPS (SSL certificate)
- Secure forms and user data
- Keep software updated

### Crawlability:
- Fix broken links (404 errors)
- Create logical site structure
- Use internal linking effectively
- Ensure all pages are accessible

## Quick Reference Priority List

### Critical (Fix Immediately):
1. ✅ Unique title tag on every page (50-60 chars)
2. ✅ Meta description on every page (150-160 chars)
3. ✅ Exactly one H1 per page
4. ✅ Alt text on all images
5. ✅ Mobile viewport meta tag
6. ✅ HTTPS enabled
7. ✅ HTML lang attribute

### Important (Fix Soon):
8. ⚠️ Proper heading hierarchy (H1-H6)
9. ⚠️ Open Graph tags
10. ⚠️ Twitter Card tags
11. ⚠️ Canonical URLs
12. ⚠️ XML sitemap
13. ⚠️ Robots.txt
14. ⚠️ Schema markup

### Recommended (Optimize Over Time):
15. 📊 Page speed optimization
16. 📊 Internal linking strategy
17. 📊 Content quality and freshness
18. 📊 URL structure optimization
19. 📊 Image optimization
20. 📊 Semantic HTML usage


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "veeramanikandanr48",
  "slug": "seo-optimizer",
  "displayName": "Seo Optimizer",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769869520674,
    "commit": "https://github.com/clawdbot/skills/commit/0deb1485a694fe096358a029daf3bfb13178555b"
  },
  "history": []
}
```

### assets/robots.txt

```text
# robots.txt template
# This file tells search engine crawlers which pages they can and cannot access

# Allow all crawlers to access all content by default
User-agent: *
Allow: /

# Disallow crawling of common administrative and system directories
Disallow: /admin/
Disallow: /private/
Disallow: /cgi-bin/
Disallow: /tmp/

# Disallow crawling of search results and dynamic pages (if applicable)
# Disallow: /search?
# Disallow: /?*

# Sitemap location (update with your actual sitemap URL)
Sitemap: https://example.com/sitemap.xml

# Common bot-specific rules (uncomment if needed)
# Block bad bots
# User-agent: BadBot
# Disallow: /

# Slow down aggressive crawlers
# User-agent: Googlebot
# Crawl-delay: 1
```

### index.js

```javascript
export default async function seo_optimizer(input) {
  console.log("🧠 Running skill: seo-optimizer");
  
  // TODO: implement actual logic for this skill
  return {
    message: "Skill 'seo-optimizer' executed successfully!",
    input
  };
}
```

### package.json

```json
{
  "name": "@ai-labs-claude-skills/seo-optimizer",
  "version": "1.0.0",
  "description": "Claude AI skill: seo-optimizer",
  "main": "index.js",
  "files": [
    "."
  ],
  "license": "MIT",
  "author": "AI Labs"
}
```

### scripts/generate_sitemap.py

```python
#!/usr/bin/env python3
"""
Sitemap Generator Script
Generates an XML sitemap for a website by crawling HTML files.
"""

import os
import sys
from datetime import datetime
from pathlib import Path
import xml.etree.ElementTree as ET
from xml.dom import minidom


def get_html_files(directory, base_url):
    """
    Recursively find all HTML files and generate URLs.

    Args:
        directory: Root directory to scan
        base_url: Base URL of the website (e.g., https://example.com)

    Returns:
        List of tuples (file_path, url, last_modified)
    """
    html_files = []
    base_path = Path(directory).resolve()

    for root, dirs, files in os.walk(directory):
        # Skip hidden directories and common build/dependency folders
        dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['node_modules', 'vendor', '__pycache__']]

        for file in files:
            if file.endswith(('.html', '.htm')):
                file_path = Path(root) / file
                relative_path = file_path.relative_to(base_path)

                # Convert file path to URL
                url_path = str(relative_path).replace(os.sep, '/')

                # Handle index.html - map to directory URL
                if file.lower() in ['index.html', 'index.htm']:
                    url_path = str(relative_path.parent).replace(os.sep, '/')
                    if url_path == '.':
                        url_path = ''
                else:
                    # Remove .html extension for cleaner URLs (optional)
                    url_path = url_path.rsplit('.', 1)[0]

                # Construct full URL
                url = f"{base_url.rstrip('/')}/{url_path.lstrip('/')}"

                # Get last modified time
                last_modified = datetime.fromtimestamp(file_path.stat().st_mtime)

                html_files.append((str(file_path), url, last_modified))

    return html_files


def estimate_priority(url, file_path):
    """
    Estimate priority based on URL depth and file location.

    Args:
        url: The URL of the page
        file_path: The file system path

    Returns:
        Priority value between 0.0 and 1.0
    """
    # Count URL segments (depth)
    path = url.split('?')[0].split('#')[0]  # Remove query and fragment
    segments = [s for s in path.split('/') if s]

    # Homepage gets highest priority
    if len(segments) <= 1 or 'index' in file_path.lower():
        return 1.0
    # Second-level pages
    elif len(segments) == 2:
        return 0.8
    # Third-level pages
    elif len(segments) == 3:
        return 0.6
    # Deeper pages
    else:
        return 0.4


def estimate_changefreq(file_path):
    """
    Estimate change frequency based on file location and name.

    Args:
        file_path: The file system path

    Returns:
        Change frequency string
    """
    path_lower = file_path.lower()

    # Blog posts and news change frequently
    if any(keyword in path_lower for keyword in ['blog', 'news', 'article', 'post']):
        return 'weekly'
    # Main pages change occasionally
    elif any(keyword in path_lower for keyword in ['index', 'home', 'about', 'contact']):
        return 'monthly'
    # Other pages change rarely
    else:
        return 'yearly'


def generate_sitemap_xml(html_files, base_url, include_priority=True, include_changefreq=True):
    """
    Generate XML sitemap from HTML files.

    Args:
        html_files: List of tuples (file_path, url, last_modified)
        base_url: Base URL of the website
        include_priority: Whether to include priority tags
        include_changefreq: Whether to include changefreq tags

    Returns:
        XML string of the sitemap
    """
    # Create root element
    urlset = ET.Element('urlset')
    urlset.set('xmlns', 'http://www.sitemaps.org/schemas/sitemap/0.9')

    # Sort by URL to ensure consistent ordering
    html_files.sort(key=lambda x: x[1])

    for file_path, url, last_modified in html_files:
        # Create url element
        url_elem = ET.SubElement(urlset, 'url')

        # Add loc (required)
        loc = ET.SubElement(url_elem, 'loc')
        loc.text = url

        # Add lastmod (recommended)
        lastmod = ET.SubElement(url_elem, 'lastmod')
        lastmod.text = last_modified.strftime('%Y-%m-%d')

        # Add changefreq (optional)
        if include_changefreq:
            changefreq = ET.SubElement(url_elem, 'changefreq')
            changefreq.text = estimate_changefreq(file_path)

        # Add priority (optional)
        if include_priority:
            priority = ET.SubElement(url_elem, 'priority')
            priority.text = str(estimate_priority(url, file_path))

    # Convert to pretty-printed XML string
    xml_string = ET.tostring(urlset, encoding='unicode')
    dom = minidom.parseString(xml_string)
    pretty_xml = dom.toprettyxml(indent='  ')

    # Remove extra blank lines
    lines = [line for line in pretty_xml.split('\n') if line.strip()]
    return '\n'.join(lines)


def main():
    if len(sys.argv) < 3:
        print("Usage: python generate_sitemap.py <directory> <base_url> [output_file]")
        print("\nGenerates an XML sitemap for all HTML files in the directory")
        print("\nArguments:")
        print("  directory     Directory to scan for HTML files")
        print("  base_url      Base URL of the website (e.g., https://example.com)")
        print("  output_file   Output file path (default: sitemap.xml)")
        print("\nOptions:")
        print("  --no-priority     Exclude priority tags")
        print("  --no-changefreq   Exclude changefreq tags")
        print("\nExample:")
        print("  python generate_sitemap.py ./public https://example.com")
        sys.exit(1)

    directory = sys.argv[1]
    base_url = sys.argv[2]
    output_file = 'sitemap.xml'

    # Check for output file in arguments
    for arg in sys.argv[3:]:
        if not arg.startswith('--'):
            output_file = arg
            break

    # Check options
    include_priority = '--no-priority' not in sys.argv
    include_changefreq = '--no-changefreq' not in sys.argv

    # Validate directory
    if not os.path.isdir(directory):
        print(f"Error: {directory} is not a valid directory")
        sys.exit(1)

    # Get HTML files
    print(f"Scanning {directory} for HTML files...")
    html_files = get_html_files(directory, base_url)

    if not html_files:
        print("No HTML files found")
        sys.exit(1)

    print(f"Found {len(html_files)} HTML file(s)")

    # Generate sitemap
    print("Generating sitemap...")
    sitemap_xml = generate_sitemap_xml(html_files, base_url, include_priority, include_changefreq)

    # Write to file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(sitemap_xml)

    print(f"✅ Sitemap generated successfully: {output_file}")
    print(f"\nURLs included:")
    for _, url, _ in html_files[:10]:  # Show first 10
        print(f"  - {url}")
    if len(html_files) > 10:
        print(f"  ... and {len(html_files) - 10} more")

    print(f"\nNext steps:")
    print(f"1. Upload {output_file} to your website root")
    print(f"2. Add to robots.txt: Sitemap: {base_url}/sitemap.xml")
    print(f"3. Submit to search engines (Google Search Console, Bing Webmaster Tools)")


if __name__ == '__main__':
    main()
```

### scripts/seo_analyzer.py

```python
#!/usr/bin/env python3
"""
SEO Analyzer Script
Analyzes HTML files for common SEO issues and generates a detailed report.
"""

import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
import json


class SEOHTMLParser(HTMLParser):
    """Parser to extract SEO-relevant information from HTML."""

    def __init__(self):
        super().__init__()
        self.title = None
        self.meta_tags = {}
        self.headings = {'h1': [], 'h2': [], 'h3': [], 'h4': [], 'h5': [], 'h6': []}
        self.images = []
        self.links = []
        self.current_tag = None
        self.has_lang = False
        self.has_viewport = False
        self.has_charset = False
        self.og_tags = {}
        self.twitter_tags = {}
        self.schema_markup = []

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)

        # Check for lang attribute on html tag
        if tag == 'html' and 'lang' in attrs_dict:
            self.has_lang = True

        # Title tag
        if tag == 'title':
            self.current_tag = 'title'

        # Meta tags
        if tag == 'meta':
            name = attrs_dict.get('name', '').lower()
            property_attr = attrs_dict.get('property', '').lower()
            content = attrs_dict.get('content', '')

            if name == 'description':
                self.meta_tags['description'] = content
            elif name == 'keywords':
                self.meta_tags['keywords'] = content
            elif name == 'robots':
                self.meta_tags['robots'] = content
            elif name == 'viewport':
                self.has_viewport = True
            elif attrs_dict.get('charset'):
                self.has_charset = True

            # Open Graph tags
            if property_attr.startswith('og:'):
                self.og_tags[property_attr] = content

            # Twitter Card tags
            if name.startswith('twitter:'):
                self.twitter_tags[name] = content

        # Headings
        if tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            self.current_tag = tag

        # Images
        if tag == 'img':
            self.images.append({
                'src': attrs_dict.get('src', ''),
                'alt': attrs_dict.get('alt', ''),
                'title': attrs_dict.get('title', '')
            })

        # Links
        if tag == 'a':
            href = attrs_dict.get('href', '')
            if href:
                self.links.append({
                    'href': href,
                    'rel': attrs_dict.get('rel', ''),
                    'title': attrs_dict.get('title', '')
                })

        # Schema.org markup
        if 'itemscope' in attrs_dict or 'itemtype' in attrs_dict:
            self.schema_markup.append(attrs_dict.get('itemtype', 'itemscope'))

    def handle_data(self, data):
        data = data.strip()
        if not data:
            return

        if self.current_tag == 'title':
            self.title = data
        elif self.current_tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            self.headings[self.current_tag].append(data)

    def handle_endtag(self, tag):
        if tag in ['title', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            self.current_tag = None


def analyze_html_file(filepath):
    """Analyze a single HTML file for SEO issues."""

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    parser = SEOHTMLParser()
    parser.feed(content)

    issues = []
    warnings = []
    good_practices = []

    # Title analysis
    if not parser.title:
        issues.append("Missing <title> tag")
    elif len(parser.title) < 30:
        warnings.append(f"Title too short ({len(parser.title)} chars). Recommended: 50-60 characters")
    elif len(parser.title) > 60:
        warnings.append(f"Title too long ({len(parser.title)} chars). May be truncated in search results")
    else:
        good_practices.append(f"Title length optimal ({len(parser.title)} chars)")

    # Meta description
    if 'description' not in parser.meta_tags:
        issues.append("Missing meta description")
    else:
        desc_len = len(parser.meta_tags['description'])
        if desc_len < 120:
            warnings.append(f"Meta description too short ({desc_len} chars). Recommended: 150-160 characters")
        elif desc_len > 160:
            warnings.append(f"Meta description too long ({desc_len} chars). May be truncated in search results")
        else:
            good_practices.append(f"Meta description length optimal ({desc_len} chars)")

    # HTML lang attribute
    if not parser.has_lang:
        issues.append("Missing 'lang' attribute on <html> tag")
    else:
        good_practices.append("HTML lang attribute present")

    # Charset
    if not parser.has_charset:
        warnings.append("Missing charset meta tag")

    # Viewport
    if not parser.has_viewport:
        warnings.append("Missing viewport meta tag (important for mobile SEO)")
    else:
        good_practices.append("Viewport meta tag present")

    # Heading structure
    h1_count = len(parser.headings['h1'])
    if h1_count == 0:
        issues.append("Missing H1 heading")
    elif h1_count > 1:
        warnings.append(f"Multiple H1 headings ({h1_count}). Recommended: exactly 1 H1 per page")
    else:
        good_practices.append("Exactly one H1 heading")

    # Check heading hierarchy
    heading_tags = ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']
    has_content = [len(parser.headings[tag]) > 0 for tag in heading_tags]
    if any(has_content):
        first_used = has_content.index(True)
        if first_used > 0:
            warnings.append(f"Heading hierarchy starts at H{first_used + 1} instead of H1")

    # Image alt attributes
    images_without_alt = [img for img in parser.images if not img['alt']]
    if images_without_alt:
        issues.append(f"{len(images_without_alt)} image(s) missing alt attributes")
    if parser.images and not images_without_alt:
        good_practices.append("All images have alt attributes")

    # Open Graph tags
    required_og = ['og:title', 'og:description', 'og:image', 'og:url']
    missing_og = [tag for tag in required_og if tag not in parser.og_tags]
    if missing_og:
        warnings.append(f"Missing Open Graph tags: {', '.join(missing_og)}")
    else:
        good_practices.append("All essential Open Graph tags present")

    # Twitter Card tags
    if 'twitter:card' not in parser.twitter_tags:
        warnings.append("Missing Twitter Card tags")
    else:
        good_practices.append("Twitter Card tags present")

    # Schema markup
    if not parser.schema_markup:
        warnings.append("No schema.org structured data found")
    else:
        good_practices.append(f"Schema.org markup found: {', '.join(set(parser.schema_markup))}")

    # Canonical URL
    if '<link rel="canonical"' not in content.lower():
        warnings.append("Missing canonical URL")

    # Check for common issues
    if len(content) < 300:
        warnings.append("Page content is very short (< 300 characters). Search engines prefer substantial content")

    return {
        'file': filepath,
        'title': parser.title,
        'meta_description': parser.meta_tags.get('description', ''),
        'h1_count': h1_count,
        'h1_content': parser.headings['h1'],
        'total_headings': sum(len(v) for v in parser.headings.values()),
        'total_images': len(parser.images),
        'images_without_alt': len(images_without_alt),
        'total_links': len(parser.links),
        'has_og_tags': bool(parser.og_tags),
        'has_twitter_tags': bool(parser.twitter_tags),
        'has_schema': bool(parser.schema_markup),
        'issues': issues,
        'warnings': warnings,
        'good_practices': good_practices
    }


def scan_directory(directory):
    """Scan a directory for HTML files and analyze them."""
    html_files = []

    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(('.html', '.htm')):
                html_files.append(os.path.join(root, file))

    return html_files


def generate_report(results, output_format='text'):
    """Generate a report from analysis results."""

    if output_format == 'json':
        return json.dumps(results, indent=2)

    # Text report
    report = []
    report.append("=" * 80)
    report.append("SEO ANALYSIS REPORT")
    report.append("=" * 80)
    report.append("")

    for result in results:
        report.append(f"\nFile: {result['file']}")
        report.append("-" * 80)

        # Summary
        report.append(f"\nTitle: {result['title'] or '(missing)'}")
        report.append(f"Meta Description: {result['meta_description'] or '(missing)'}")
        report.append(f"H1 Count: {result['h1_count']}")
        if result['h1_content']:
            report.append(f"H1 Content: {', '.join(result['h1_content'])}")
        report.append(f"Total Headings: {result['total_headings']}")
        report.append(f"Total Images: {result['total_images']}")
        report.append(f"Images without alt: {result['images_without_alt']}")
        report.append(f"Total Links: {result['total_links']}")

        # Issues
        if result['issues']:
            report.append("\n🔴 CRITICAL ISSUES:")
            for issue in result['issues']:
                report.append(f"  - {issue}")

        # Warnings
        if result['warnings']:
            report.append("\n⚠️  WARNINGS:")
            for warning in result['warnings']:
                report.append(f"  - {warning}")

        # Good practices
        if result['good_practices']:
            report.append("\n✅ GOOD PRACTICES:")
            for practice in result['good_practices']:
                report.append(f"  - {practice}")

        report.append("")

    # Overall summary
    report.append("\n" + "=" * 80)
    report.append("OVERALL SUMMARY")
    report.append("=" * 80)

    total_issues = sum(len(r['issues']) for r in results)
    total_warnings = sum(len(r['warnings']) for r in results)
    total_good = sum(len(r['good_practices']) for r in results)

    report.append(f"\nTotal files analyzed: {len(results)}")
    report.append(f"Total critical issues: {total_issues}")
    report.append(f"Total warnings: {total_warnings}")
    report.append(f"Total good practices: {total_good}")

    if total_issues > 0:
        report.append("\n⚠️  Action required: Fix critical issues first")
    elif total_warnings > 0:
        report.append("\n✓ Good foundation. Consider addressing warnings for optimal SEO")
    else:
        report.append("\n✅ Excellent! SEO best practices are being followed")

    return "\n".join(report)


def main():
    if len(sys.argv) < 2:
        print("Usage: python seo_analyzer.py <file_or_directory> [--json]")
        print("\nAnalyzes HTML files for SEO issues")
        print("\nOptions:")
        print("  --json    Output results in JSON format")
        sys.exit(1)

    target = sys.argv[1]
    output_format = 'json' if '--json' in sys.argv else 'text'

    # Determine if target is file or directory
    if os.path.isfile(target):
        files = [target]
    elif os.path.isdir(target):
        files = scan_directory(target)
        if not files:
            print(f"No HTML files found in {target}")
            sys.exit(1)
    else:
        print(f"Error: {target} is not a valid file or directory")
        sys.exit(1)

    # Analyze files
    results = []
    for file in files:
        try:
            result = analyze_html_file(file)
            results.append(result)
        except Exception as e:
            print(f"Error analyzing {file}: {e}", file=sys.stderr)

    # Generate and print report
    report = generate_report(results, output_format)
    print(report)


if __name__ == '__main__':
    main()
```

