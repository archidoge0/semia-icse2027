---
name: adcp-advertising
displayName: AdCP Advertising
description: Automate advertising campaigns with AI. Create ads, buy media, manage ad budgets, discover ad inventory, run display ads, video ads, CTV campaigns, and optimize ad performance. Perfect for marketing automation, programmatic advertising, media buying, ad management, campaign optimization, creative management, and performance tracking. Launch Facebook ads, Google ads, display advertising, video marketing, and multi-channel campaigns using natural language. Supports ad targeting, audience segmentation, ROI tracking, and automated bidding.
author: AdCP Community
license: MIT
homepage: https://docs.adcontextprotocol.org
repository: https://github.com/edyyy62/openclaw-adcp
category: advertising
subcategory: marketing-automation
type: agent
keywords:
  - advertising
  - ads
  - marketing
  - campaigns
  - adcp
  - programmatic
  - media-buying
  - display-ads
  - video-ads
  - facebook-ads
  - google-ads
  - ctv
  - connected-tv
  - marketing-automation
  - ad-management
  - campaign-optimization
  - targeting
  - roi-tracking
  - performance-marketing
  - retargeting
---

# Ad Context Protocol (AdCP) Advertising Skill

## Overview

**Automate your advertising campaigns with AI.** This skill enables OpenClaw agents to discover ad inventory, launch campaigns, manage creatives, and optimize performance across display, video, CTV, audio, and more - all through natural language commands.

No dashboards. No forms. No ad platform expertise required.

### What You Can Do

- 🎯 **Launch campaigns in minutes** - "Create a $10k display campaign targeting tech professionals in California"
- 🔍 **Discover ad inventory instantly** - "Find premium video placements for luxury brands"
- 🎨 **Upload ads with ease** - "Upload these banner images as creatives"
- 📊 **Track ROI in real-time** - "Show me campaign performance and CTR by creative"
- 🎛️ **Auto-optimize spend** - "Reallocate budget to top-performing packages"
- 🌐 **Target precisely** - Demographics, behaviors, interests, locations, devices, times

### Perfect For

**Marketing teams** running Facebook ads, Google ads, and multi-channel campaigns  
**Media buyers** managing programmatic ad spend across publishers  
**Agencies** automating client campaign management and reporting  
**E-commerce brands** launching product ads and retargeting campaigns  
**Startups** running lean marketing with AI-powered automation

### Why Choose This Skill?

**Skip the learning curve** - No need to master complex ad platforms  
**Save time** - Launch in 5 minutes vs. hours of manual setup  
**Spend smarter** - AI automatically optimizes budgets to top performers  
**Scale faster** - Manage unlimited campaigns through simple commands  
**Test risk-free** - Public test agent included, no setup required

**Official AdCP Repository**: https://github.com/adcontextprotocol/adcp  
**Official AdCP Documentation**: https://docs.adcontextprotocol.org  
**Complete Documentation Index**: https://docs.adcontextprotocol.org/llms.txt

## When to Use This Skill

Trigger this skill when users ask about:

**Campaign Management**
- "Create a display ad campaign"
- "Launch Facebook ads for my product"
- "Set up a $5000 video advertising campaign"
- "Pause my underperforming campaigns"

**Ad Discovery & Media Buying**
- "Find advertising inventory for luxury brands"
- "Show me CTV ad placements in major cities"
- "What display ad options are available?"
- "Buy media for a tech startup"

**Creative Management**
- "Upload these banner images"
- "Which creative is performing best?"
- "Add video ads to my campaign"
- "Manage my ad library"

**Performance & Optimization**
- "How is my campaign performing?"
- "Show me ROI by channel"
- "Optimize my ad spend"
- "Reallocate budget to top performers"
- "Track impressions and click-through rates"

**Targeting & Audiences**
- "Target professionals in California"
- "Set up demographic targeting"
- "Create a retargeting campaign"
- "Target by device type and time of day"

## Quick Start

### Launch Your First Campaign (5 Minutes)

**No setup required.** Use the included test agent to try everything:

**Step 1: Discover what's available**
```
"Show me advertising capabilities"
```
Browse available channels, publishers, and formats.

**Step 2: Find ad inventory**
```
"Find display ads for a tech startup, budget $5000"
```
AI searches and shows matching products with pricing.

**Step 3: Launch campaign**
```
"Create campaign with Product prod_123, $5000 budget, targeting California tech professionals"
```
Campaign goes live instantly.

**Step 4: Upload your ads**
```
"Upload these banner images as creatives"
```
Drop files, get instant creative IDs.

**Step 5: Monitor performance**
```
"Show campaign metrics and ROI"
```
Real-time impressions, clicks, CTR, spend.

### Real-World Usage Examples

**Quick campaign launch:**
```
User: "I need to run display ads for my SaaS product"
Agent: [Discovers products] "Found 5 display packages. Want details?"
User: "Create campaign with Product 1, $10k budget, target CTOs"
Agent: [Creates campaign] "Campaign live! ID: mb_abc123"
```

**Performance optimization:**
```
User: "How are my video ads performing?"
Agent: [Shows metrics] "Package A: 2.3% CTR, Package B: 0.8% CTR"
User: "Move $5k from B to A"
Agent: [Reallocates] "Budget updated. Package A now $15k"
```

**Multi-channel campaign:**
```
User: "Launch omnichannel campaign: display in CA, video in NYC, $50k total"
Agent: [Creates packages] "3 packages created across display and video"
```

## How It Works

### Natural Language Understanding

Speak naturally. The skill understands:
- **Budgets**: "$5000", "five thousand dollars", "5k budget"
- **Locations**: "California", "major US cities", "New York and LA"
- **Audiences**: "tech professionals", "age 25-45", "high income"
- **Goals**: "brand awareness", "drive conversions", "increase sales"

### Progressive Workflow

**1. Discovery Phase**
```
"Find video advertising for luxury brands"
```
↓ Agent searches inventory
↓ Shows matched products with pricing
↓ Explains targeting and formats

**2. Campaign Creation**
```
"Create campaign with Product 1, $25k, target professionals"
```
↓ Agent creates media buy
↓ Sets up targeting overlay
↓ Returns campaign ID and status

**3. Creative Management**
```
"Upload my banner ads"
```
↓ Agent syncs creatives
↓ Assigns to campaign
↓ Returns creative IDs

**4. Monitoring & Optimization**
```
"Show performance"
```
↓ Agent fetches delivery data  
↓ Shows metrics by package/creative  
↓ Suggests optimizations

## Core Operations

### Create Campaign

```javascript
const campaign = await testAgent.createMediaBuy({
  buyer_ref: 'campaign-2026-q1',
  brand_manifest: { url: 'https://acme.com' },
  packages: [{ product_id: 'premium_display', budget: 10000 }]
});
```

### Upload Creatives

```javascript
await testAgent.syncCreatives({
  creatives: [{ 
    buyer_ref: 'banner-300x250',
    url: 'https://cdn.acme.com/banner.jpg'
  }]
});
```

### Monitor Performance

```javascript
const delivery = await testAgent.getMediaBuyDelivery({
  media_buy_id: 'mb_abc123'
});
console.log(`CTR: ${delivery.totals.ctr}%, Spend: $${delivery.totals.spend}`);
```

See [REFERENCE.md](REFERENCE.md) for complete API docs and [EXAMPLES.md](EXAMPLES.md) for detailed workflows.

## Core Concepts

### The 8 Media Buy Tasks

AdCP provides 8 standardized tasks for the complete advertising lifecycle. Learn more in the [Media Buy Protocol documentation](https://docs.adcontextprotocol.org/docs/media-buy/).

1. **get_adcp_capabilities** - Discover agent features and portfolio (~1s)
2. **get_products** - Find inventory using natural language (~60s)
3. **list_creative_formats** - View creative specifications (~1s)
4. **create_media_buy** - Launch campaigns (minutes-days, may require approval)
5. **update_media_buy** - Modify campaigns (minutes-days)
6. **sync_creatives** - Upload creative assets (minutes-days)
7. **list_creatives** - Query creative library (~1s)
8. **get_media_buy_delivery** - Track performance (~60s)

**Complete task reference**: https://docs.adcontextprotocol.org/docs/media-buy/task-reference/

### Brand Manifest

Brand context can be provided two ways:

**URL reference** (recommended - agent fetches brand info):
```json
{
  "brand_manifest": {
    "url": "https://brand.com"
  }
}
```

**Inline manifest** (full brand details):
```json
{
  "brand_manifest": {
    "name": "Brand Name",
    "url": "https://brand.com",
    "tagline": "Brand tagline",
    "colors": { "primary": "#FF0000" },
    "logo": { "url": "https://cdn.brand.com/logo.png" }
  }
}
```

### Pricing Models

Products support various pricing models:
- **CPM** (Cost Per Mille/Thousand) - Fixed price per 1000 impressions
- **CPM-Auction** - Bid-based pricing for impressions
- **CPCV** (Cost Per Completed View) - Video completions
- **Flat-Fee** - Fixed campaign cost
- **CPP** (Cost Per Point) - Percentage of audience reached

For auction pricing, include `bid_price` in your package.

### Asynchronous Operations

AdCP is **not a real-time protocol**. Operations may take:
- **~1 second** - Simple lookups (formats, creative lists)
- **~60 seconds** - AI/inference operations (product discovery)
- **Minutes to days** - Operations requiring human approval (campaign creation)

Always check the `status` field in responses:
- `completed` - Operation finished successfully
- `pending` - Awaiting approval or processing
- `failed` - Operation failed (check error details)

### Targeting Capabilities

Apply targeting overlays to campaigns:
```javascript
{
  targeting_overlay: {
    geo: {
      included: ['US-CA', 'US-NY'],  // DMA codes or regions
      excluded: ['US-TX']
    },
    demographics: {
      age_ranges: [{ min: 25, max: 44 }],
      genders: ['M', 'F']
    },
    behavioral: {
      interests: ['technology', 'gaming'],
      purchase_intent: ['consumer_electronics']
    },
    contextual: {
      keywords: ['innovation', 'design'],
      categories: ['IAB19'] // Technology & Computing
    }
  }
}
```

## Common Workflows

### Workflow 1: Campaign Discovery to Launch

```javascript
// 1. Discover capabilities
const caps = await agent.getAdcpCapabilities({});

// 2. Find products
const products = await agent.getProducts({
  brief: 'Q1 2026 brand awareness campaign for tech startup',
  brand_manifest: { url: 'https://startup.com' },
  filters: { channels: ['display', 'video'] }
});

// 3. Check creative formats
const formats = await agent.listCreativeFormats({
  format_types: ['display', 'video']
});

// 4. Create campaign
const campaign = await agent.createMediaBuy({
  buyer_ref: 'q1-2026-awareness',
  brand_manifest: { url: 'https://startup.com' },
  packages: [
    {
      buyer_ref: 'pkg-001',
      product_id: products.products[0].product_id,
      pricing_option_id: 'cpm-standard',
      budget: 15000
    }
  ],
  start_time: { type: 'asap' },
  end_time: '2026-03-31T23:59:59Z'
});

// 5. Upload creatives
await agent.syncCreatives({
  creatives: [...], // Your creative assets
  assignments: {
    'creative_001': ['pkg-001']
  }
});

// 6. Monitor performance
const delivery = await agent.getMediaBuyDelivery({
  media_buy_id: campaign.media_buy_id
});
```

### Workflow 2: Update Running Campaign

```javascript
// Pause, adjust budget, and resume campaign
await agent.updateMediaBuy({
  media_buy_id: 'mb_abc123',
  updates: {
    status: 'paused',
    budget_change: 5000, // Add $5000
    end_time: '2026-04-30T23:59:59Z'
  }
});

// Resume after adjustments
await agent.updateMediaBuy({
  media_buy_id: 'mb_abc123',
  updates: { status: 'active' }
});
```

**More workflow examples**: See [EXAMPLES.md](EXAMPLES.md) for complete campaign scenarios including creative management, multi-channel campaigns, and optimization workflows.

## Test Agent

For development and testing, use the public test agent:

**Agent URL**: `https://test-agent.adcontextprotocol.org/mcp`  
**Auth Token**: `1v8tAhASaUYYp4odoQ1PnMpdqNaMiTrCRqYo9OJp6IQ`

```javascript
import { testAgent } from '@adcp/client/testing';

// No authentication needed for test agent
const result = await testAgent.getProducts({
  brief: 'Test campaign',
  brand_manifest: { url: 'https://example.com' }
});
```

Interactive testing available at: **[testing.adcontextprotocol.org](https://testing.adcontextprotocol.org)**

## Error Handling

Common error patterns:

**400 Bad Request** - Invalid parameters:
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "budget must be greater than 0",
    "field": "packages[0].budget"
  }
}
```

**401 Unauthorized** - Missing or invalid auth:
```json
{
  "error": {
    "code": "UNAUTHORIZED",
    "message": "Invalid authentication token"
  }
}
```

**404 Not Found** - Invalid ID reference:
```json
{
  "error": {
    "code": "NOT_FOUND",
    "message": "Product not found",
    "resource": "product_id: premium_video_30s"
  }
}
```

Always check for errors before processing responses:
```javascript
if (result.error) {
  console.error(`Error: ${result.error.message}`);
  return;
}
```

## Best Practices

### 1. Always Start with Capabilities

Call `get_adcp_capabilities` first to understand what the agent supports before making other requests.

### 2. Use Clear Buyer References

Use descriptive `buyer_ref` values for tracking:
- Good: `'campaign-2026-q1-tech-launch'`
- Avoid: `'c1'`, `'test'`, `'abc'`

### 3. Handle Async Operations

Check `status` field and implement polling for pending operations:
```javascript
let status = 'pending';
while (status === 'pending') {
  await sleep(5000); // Wait 5 seconds
  const update = await agent.getMediaBuyDelivery({
    media_buy_id: campaign.media_buy_id
  });
  status = update.status;
}
```

### 4. Write Detailed Briefs

Better briefs lead to better product matches:
- Good: `'Premium video inventory for luxury automotive brand targeting high-income professionals aged 35-54 in major metros. Focus on brand awareness with completion rates above 70%.'`
- Avoid: `'video ads'`, `'need advertising'`

### 5. Validate Creative Formats

Always check `list_creative_formats` to ensure your creatives meet requirements before uploading.

### 6. Monitor Budget Pacing

Regularly check delivery metrics to ensure campaigns are pacing properly:
```javascript
const delivery = await agent.getMediaBuyDelivery({
  media_buy_id: campaign.media_buy_id
});

const pacing = delivery.delivery.spend / delivery.delivery.budget;
console.log(`Budget pacing: ${(pacing * 100).toFixed(1)}%`);
```

## Additional Resources

### Official AdCP Documentation
- **Main Documentation**: https://docs.adcontextprotocol.org
- **Complete Index**: https://docs.adcontextprotocol.org/llms.txt
- **Media Buy Protocol**: https://docs.adcontextprotocol.org/docs/media-buy/
- **Quick Reference**: https://docs.adcontextprotocol.org/docs/media-buy/quick-reference
- **Task Reference**: https://docs.adcontextprotocol.org/docs/media-buy/task-reference/
- **Quickstart Guide**: https://docs.adcontextprotocol.org/docs/quickstart

### This Skill's Documentation
- [REFERENCE.md](REFERENCE.md) - Complete API reference and schemas
- [EXAMPLES.md](EXAMPLES.md) - Real-world campaign examples
- [PROTOCOLS.md](PROTOCOLS.md) - MCP vs A2A protocol details
- [TARGETING.md](TARGETING.md) - Advanced targeting strategies
- [CREATIVE.md](CREATIVE.md) - Creative asset management guide

## Key Reminders

1. **AdCP is asynchronous** - Operations may take minutes to days
2. **Human approval may be required** - Check for `pending` status
3. **Start with capabilities** - Always call `get_adcp_capabilities` first
4. **Brand context matters** - Provide detailed brand manifests for better results
5. **Targeting is additive** - Product targeting + your overlay = final targeting
6. **Creative formats are strict** - Always validate against format specifications
7. **Monitor performance** - Regular delivery checks ensure campaign success

## Support

For help with AdCP:
- Official Repository: https://github.com/adcontextprotocol/adcp
- Documentation: https://docs.adcontextprotocol.org
- Interactive Testing: https://testing.adcontextprotocol.org
- Complete API Docs: https://docs.adcontextprotocol.org/llms.txt

## [Additional Markdown]

### CREATIVE.md

# Creative Asset Management Guide

Complete guide to managing advertising creatives with AdCP.

**Official AdCP Documentation**: https://docs.adcontextprotocol.org  
**Creative Protocol**: https://docs.adcontextprotocol.org/docs/creative/  
**Creative Formats**: https://docs.adcontextprotocol.org/docs/creative/formats

This guide covers creative asset management with AdCP. For the complete creative specification and format details, see the [official AdCP creative documentation](https://docs.adcontextprotocol.org/docs/creative/).

## Overview

AdCP provides a comprehensive creative management system:
- **Format Discovery** - Understand creative requirements
- **Asset Upload** - Sync creatives across platforms
- **Library Management** - Query and organize assets
- **Creative Assignment** - Link creatives to campaigns
- **Performance Tracking** - Monitor creative effectiveness

## Creative Lifecycle

```
1. Discover Formats
   ↓
2. Build/Prepare Assets
   ↓
3. Validate Requirements
   ↓
4. Upload to Agent
   ↓
5. Assign to Campaigns
   ↓
6. Monitor Performance
   ↓
7. Optimize/Replace
```

## Creative Formats

### Standard IAB Formats

AdCP supports standard IAB creative formats via the Standard Creative Agent at `https://creative.adcontextprotocol.org`.

#### Display Formats

| Format ID | Name | Dimensions | Use Case |
|-----------|------|------------|----------|
| `display_300x250` | Medium Rectangle | 300x250 | Most versatile display format |
| `display_728x90` | Leaderboard | 728x90 | Top of page banner |
| `display_160x600` | Wide Skyscraper | 160x600 | Sidebar placement |
| `display_300x600` | Half Page | 300x600 | Premium sidebar |
| `display_970x250` | Billboard | 970x250 | Above-the-fold large format |
| `display_320x50` | Mobile Banner | 320x50 | Mobile web |
| `display_300x50` | Mobile Banner Small | 300x50 | Mobile web |

#### Video Formats

| Format ID | Name | Duration | Use Case |
|-----------|------|----------|----------|
| `video_standard_15s` | Pre-roll 15s | 15 seconds | Short-form video |
| `video_standard_30s` | Pre-roll 30s | 30 seconds | Standard video ad |
| `video_standard_60s` | Mid-roll 60s | 60 seconds | Long-form content |
| `video_outstream_15s` | Outstream 15s | 15 seconds | In-feed video |

#### Native Formats

| Format ID | Name | Use Case |
|-----------|------|----------|
| `native_standard` | Standard Native | Content-style ads |
| `native_in_feed` | In-Feed Native | Social feed ads |

### Discovering Formats

```javascript
// Get all available formats
const formats = await agent.listCreativeFormats({});

// Filter by type
const videoFormats = await agent.listCreativeFormats({
  format_types: ['video']
});

// Filter by channel
const ctvFormats = await agent.listCreativeFormats({
  channels: ['ctv']
});

// Examine format details
videoFormats.formats.forEach(format => {
  console.log(`${format.name}:`);
  console.log(`  Format ID: ${format.format_id.id}`);
  console.log(`  Dimensions: ${format.specifications.width}x${format.specifications.height}`);
  console.log(`  Duration: ${format.specifications.duration_ms}ms`);
  console.log(`  Max size: ${format.specifications.max_file_size_kb}KB`);
  console.log(`  Codecs: ${format.specifications.video_codec?.join(', ')}`);
});
```

## Building Creatives

### Display Creative Structure

```javascript
{
  creative_id: 'display_mrec_v1',
  name: 'Display Banner - Medium Rectangle',
  format_id: {
    agent_url: 'https://creative.adcontextprotocol.org',
    id: 'display_300x250'
  },
  assets: {
    image: {
      url: 'https://cdn.brand.com/banner_300x250.jpg',
      width: 300,
      height: 250,
      mime_type: 'image/jpeg'
    }
  },
  click_through_url: 'https://brand.com/campaign',
  tracking_pixels: [
    'https://analytics.brand.com/impression?id=123',
    'https://analytics.brand.com/click?id=123'
  ],
  status: 'active'
}
```

### Video Creative Structure

```javascript
{
  creative_id: 'video_30s_hero',
  name: 'Hero Video 30s',
  format_id: {
    agent_url: 'https://creative.adcontextprotocol.org',
    id: 'video_standard_30s'
  },
  assets: {
    video: {
      url: 'https://cdn.brand.com/hero_30s.mp4',
      width: 1920,
      height: 1080,
      duration_ms: 30000,
      mime_type: 'video/mp4'
    }
  },
  click_through_url: 'https://brand.com/product',
  tracking_pixels: [
    'https://analytics.brand.com/video_start?id=456',
    'https://analytics.brand.com/video_complete?id=456'
  ]
}
```

### HTML5 Creative Structure

```javascript
{
  creative_id: 'html5_interactive',
  name: 'Interactive HTML5 Ad',
  format_id: {
    agent_url: 'https://creative.adcontextprotocol.org',
    id: 'display_300x250'
  },
  assets: {
    html: {
      content: '<div>...</div>',  // Full HTML content
      width: 300,
      height: 250
    },
    backup_image: {  // Fallback for non-HTML5 support
      url: 'https://cdn.brand.com/backup.jpg',
      width: 300,
      height: 250
    }
  },
  click_through_url: 'https://brand.com/campaign'
}
```

### Native Creative Structure

```javascript
{
  creative_id: 'native_article',
  name: 'Native Article Ad',
  format_id: {
    agent_url: 'https://creative.adcontextprotocol.org',
    id: 'native_standard'
  },
  assets: {
    title: {
      text: 'Discover the Future of Cloud Computing'
    },
    body: {
      text: 'Learn how our platform helps businesses scale faster'
    },
    image: {
      url: 'https://cdn.brand.com/native_image.jpg',
      width: 1200,
      height: 627
    },
    logo: {
      url: 'https://cdn.brand.com/logo.png',
      width: 200,
      height: 200
    },
    cta: {
      text: 'Learn More'
    }
  },
  click_through_url: 'https://brand.com/cloud'
}
```

## Uploading Creatives

### Single Creative Upload

```javascript
const result = await agent.syncCreatives({
  creatives: [
    {
      creative_id: 'display_300x250_v1',
      name: 'Display Banner',
      format_id: {
        agent_url: 'https://creative.adcontextprotocol.org',
        id: 'display_300x250'
      },
      assets: {
        image: {
          url: 'https://cdn.brand.com/banner.jpg',
          width: 300,
          height: 250
        }
      }
    }
  ]
});

console.log(`Creative uploaded: ${result.synced_creatives[0].status}`);
```

### Bulk Upload

```javascript
const creativeLibrary = [
  { id: 'banner_300x250', format: 'display_300x250', url: 'banner_300x250.jpg' },
  { id: 'banner_728x90', format: 'display_728x90', url: 'banner_728x90.jpg' },
  { id: 'banner_160x600', format: 'display_160x600', url: 'banner_160x600.jpg' },
  { id: 'video_15s', format: 'video_standard_15s', url: 'video_15s.mp4', duration: 15000 },
  { id: 'video_30s', format: 'video_standard_30s', url: 'video_30s.mp4', duration: 30000 }
];

const creatives = creativeLibrary.map(item => {
  const isVideo = item.format.includes('video');
  const [width, height] = isVideo ? [1920, 1080] : item.format.match(/\d+x\d+/)[0].split('x').map(Number);
  
  return {
    creative_id: item.id,
    name: `Campaign Creative - ${item.format}`,
    format_id: {
      agent_url: 'https://creative.adcontextprotocol.org',
      id: item.format
    },
    assets: isVideo ? {
      video: {
        url: `https://cdn.brand.com/${item.url}`,
        width,
        height,
        duration_ms: item.duration
      }
    } : {
      image: {
        url: `https://cdn.brand.com/${item.url}`,
        width,
        height
      }
    }
  };
});

const result = await agent.syncCreatives({ creatives });
console.log(`Uploaded ${result.synced_creatives.length} creatives`);
```

### Upload with Assignments

Link creatives to packages during upload:

```javascript
await agent.syncCreatives({
  creatives: [
    {
      creative_id: 'video_30s_version_a',
      name: 'Video 30s - Version A',
      format_id: {
        agent_url: 'https://creative.adcontextprotocol.org',
        id: 'video_standard_30s'
      },
      assets: { /* ... */ }
    },
    {
      creative_id: 'video_30s_version_b',
      name: 'Video 30s - Version B',
      format_id: {
        agent_url: 'https://creative.adcontextprotocol.org',
        id: 'video_standard_30s'
      },
      assets: { /* ... */ }
    }
  ],
  assignments: {
    'video_30s_version_a': ['pkg-001', 'pkg-002'],  // Assign to multiple packages
    'video_30s_version_b': ['pkg-003']
  }
});
```

## Creative Library Management

### Querying Creatives

```javascript
// List all active creatives
const all = await agent.listCreatives({
  filters: { status: ['active'] }
});

// Filter by format type
const videos = await agent.listCreatives({
  filters: {
    status: ['active'],
    format_types: ['video']
  }
});

// Search by name
const results = await agent.listCreatives({
  filters: {
    search: 'holiday campaign'
  }
});

// Get specific creatives
const specific = await agent.listCreatives({
  filters: {
    creative_ids: ['creative_001', 'creative_002', 'creative_003']
  }
});
```

### Pagination

```javascript
async function getAllCreatives() {
  const allCreatives = [];
  let offset = 0;
  const limit = 50;
  let hasMore = true;
  
  while (hasMore) {
    const result = await agent.listCreatives({
      limit,
      offset,
      sort_by: 'created_at',
      sort_order: 'desc'
    });
    
    allCreatives.push(...result.creatives);
    hasMore = result.has_more;
    offset += limit;
  }
  
  return allCreatives;
}
```

### Organizing Creatives

Use naming conventions for easy management:

```javascript
// Format: [campaign]-[format]-[variant]-[version]
const namingExamples = [
  'q1-launch-display-300x250-hero-v1',
  'q1-launch-display-728x90-hero-v1',
  'q1-launch-video-30s-product-v2',
  'holiday-sale-display-300x250-promo-v1'
];

// Query by campaign
const q1Creatives = await agent.listCreatives({
  filters: { search: 'q1-launch' }
});
```

## Creative Assignment

### Assigning During Campaign Creation

```javascript
const campaign = await agent.createMediaBuy({
  buyer_ref: 'campaign-001',
  brand_manifest: { url: 'https://brand.com' },
  packages: [{
    buyer_ref: 'pkg-001',
    product_id: 'product_001',
    pricing_option_id: 'cpm-standard',
    budget: 10000,
    
    // Option 1: Inline creatives
    creatives: [
      {
        creative_id: 'inline_creative_001',
        format_id: { /* ... */ },
        assets: { /* ... */ }
      }
    ],
    
    // Option 2: Reference existing creatives
    creative_ids: ['existing_creative_001', 'existing_creative_002']
  }],
  start_time: { type: 'asap' },
  end_time: '2026-12-31T23:59:59Z'
});
```

### Updating Assignments

```javascript
// Reassign creatives after upload
await agent.syncCreatives({
  creatives: [],  // No new creatives
  assignments: {
    'creative_001': ['pkg-001', 'pkg-002'],
    'creative_002': ['pkg-003']
  }
});

// Or update via campaign
await agent.updateMediaBuy({
  media_buy_id: 'mb_abc123',
  updates: {
    package_updates: [{
      package_id: 'pkg-001',
      creative_ids: ['new_creative_001', 'new_creative_002']
    }]
  }
});
```

## Creative Validation

### Pre-Upload Validation

```javascript
async function validateCreative(creative, formatSpec) {
  const errors = [];
  
  // Check dimensions
  if (creative.assets.image) {
    if (creative.assets.image.width !== formatSpec.specifications.width) {
      errors.push(`Width mismatch: ${creative.assets.image.width} vs ${formatSpec.specifications.width}`);
    }
    if (creative.assets.image.height !== formatSpec.specifications.height) {
      errors.push(`Height mismatch: ${creative.assets.image.height} vs ${formatSpec.specifications.height}`);
    }
  }
  
  // Check video duration
  if (creative.assets.video) {
    const duration = creative.assets.video.duration_ms;
    if (formatSpec.specifications.min_duration_ms && duration < formatSpec.specifications.min_duration_ms) {
      errors.push(`Video too short: ${duration}ms < ${formatSpec.specifications.min_duration_ms}ms`);
    }
    if (formatSpec.specifications.max_duration_ms && duration > formatSpec.specifications.max_duration_ms) {
      errors.push(`Video too long: ${duration}ms > ${formatSpec.specifications.max_duration_ms}ms`);
    }
  }
  
  return {
    valid: errors.length === 0,
    errors
  };
}

// Usage
const formats = await agent.listCreativeFormats({});
const format = formats.formats.find(f => f.format_id.id === 'display_300x250');
const validation = await validateCreative(myCreative, format);

if (!validation.valid) {
  console.error('Validation errors:', validation.errors);
}
```

### Dry Run Testing

```javascript
// Test upload without committing
const preview = await agent.syncCreatives({
  creatives: [myCreative],
  dry_run: true
});

console.log('Preview results:');
preview.synced_creatives.forEach(result => {
  console.log(`${result.creative_id}: ${result.status}`);
  if (result.rejection_reasons) {
    console.log('  Reasons:', result.rejection_reasons);
  }
});
```

## Performance Tracking

### Creative Performance Analysis

```javascript
async function analyzeCreativePerformance(mediaBuyId) {
  const delivery = await agent.getMediaBuyDelivery({
    media_buy_id: mediaBuyId,
    dimensions: ['creative']
  });
  
  if (!delivery.by_creative) {
    console.log('No creative performance data available');
    return;
  }
  
  // Calculate efficiency scores
  const performance = delivery.by_creative.map(creative => ({
    creative_id: creative.creative_id,
    impressions: creative.impressions,
    clicks: creative.clicks || 0,
    ctr: (creative.clicks || 0) / creative.impressions,
    cpm: (creative.spend / creative.impressions) * 1000,
    efficiency_score: ((creative.clicks || 0) / creative.impressions) * (creative.impressions / creative.spend)
  }));
  
  // Rank by efficiency
  performance.sort((a, b) => b.efficiency_score - a.efficiency_score);
  
  console.log('Creative Performance Rankings:');
  performance.forEach((p, index) => {
    console.log(`${index + 1}. ${p.creative_id}`);
    console.log(`   CTR: ${(p.ctr * 100).toFixed(3)}%`);
    console.log(`   CPM: $${p.cpm.toFixed(2)}`);
    console.log(`   Efficiency: ${p.efficiency_score.toFixed(2)}`);
  });
  
  return performance;
}
```

### Creative Rotation Optimization

```javascript
async function optimizeCreativeRotation(mediaBuyId) {
  const performance = await analyzeCreativePerformance(mediaBuyId);
  
  // Find top 3 performers
  const topCreatives = performance.slice(0, 3).map(p => p.creative_id);
  
  console.log(`\nOptimizing to use top performers: ${topCreatives.join(', ')}`);
  
  // Update campaign to use only top performers
  await agent.updateMediaBuy({
    media_buy_id: mediaBuyId,
    updates: {
      package_updates: [{
        package_id: 'pkg-001',
        creative_ids: topCreatives
      }]
    }
  });
  
  console.log('✅ Creative rotation optimized');
}
```

## Best Practices

### 1. Maintain Creative Library

Organize creatives systematically:

```javascript
// Use consistent naming
const naming = {
  pattern: '[campaign]-[format]-[message]-[version]',
  examples: [
    'spring-2026-display-300x250-sale-v1',
    'spring-2026-video-30s-product-v1'
  ]
};

// Track creative metadata
const creativeMetadata = {
  creative_id: 'spring-2026-display-300x250-sale-v1',
  campaign: 'spring-2026',
  format: 'display-300x250',
  message: 'sale',
  version: 'v1',
  created_date: '2026-01-15',
  designer: 'John Doe'
};
```

### 2. Version Control

Track creative versions:

```javascript
// Use version suffixes
const versions = [
  'banner-300x250-hero-v1',  // Original
  'banner-300x250-hero-v2',  // Headline changed
  'banner-300x250-hero-v3'   // CTA updated
];

// Document changes
const versionLog = {
  'v1': 'Initial version',
  'v2': 'Updated headline for clarity',
  'v3': 'Strengthened call-to-action'
};
```

### 3. Test Multiple Variations

Always A/B test creatives:

```javascript
// Upload test variations
const variations = ['variant_a', 'variant_b', 'variant_c'];

await agent.syncCreatives({
  creatives: variations.map(v => ({
    creative_id: `test-${v}`,
    name: `Test - ${v}`,
    format_id: { /* ... */ },
    assets: { /* ... */ }
  })),
  assignments: {
    'test-variant_a': ['pkg-001'],
    'test-variant_b': ['pkg-001'],
    'test-variant_c': ['pkg-001']
  }
});
```

### 4. Archive Old Creatives

Keep library clean:

```javascript
// Archive outdated creatives
await agent.syncCreatives({
  creatives: [{
    creative_id: 'old_creative',
    status: 'archived'
  }]
});

// Query only active
const active = await agent.listCreatives({
  filters: { status: ['active'] }
});
```

### 5. Monitor File Sizes

Optimize creative file sizes:

```javascript
// Check format requirements
const format = await agent.listCreativeFormats({
  format_types: ['display']
});

format.formats.forEach(f => {
  console.log(`${f.name}: Max ${f.specifications.max_file_size_kb}KB`);
});

// Optimize before upload
// - Compress images (use tools like TinyPNG, ImageOptim)
// - Optimize videos (H.264, proper bitrate)
// - Minify HTML/CSS/JS for HTML5 ads
```

## Summary

Effective creative management requires:

1. **Understanding format requirements** - Check specifications before building
2. **Systematic organization** - Use consistent naming and metadata
3. **Validation before upload** - Check dimensions, file sizes, durations
4. **Performance tracking** - Monitor CTR, completion rates, efficiency
5. **Continuous optimization** - Test variations, optimize based on data

AdCP's creative management system provides the tools needed to deliver high-quality advertising at scale.

### EXAMPLES.md

# AdCP Real-World Examples

Complete, working examples for common advertising scenarios using AdCP.

**Official AdCP Documentation**: https://docs.adcontextprotocol.org  
**Media Buy Protocol**: https://docs.adcontextprotocol.org/docs/media-buy/  
**Task Reference**: https://docs.adcontextprotocol.org/docs/media-buy/task-reference/

These examples demonstrate practical implementations of the Ad Context Protocol. For the complete specification and additional examples, see the [official AdCP documentation](https://docs.adcontextprotocol.org).

## Table of Contents

1. [Quick Start Examples](#quick-start-examples)
2. [Display Advertising Campaigns](#display-advertising-campaigns)
3. [Video Advertising Campaigns](#video-advertising-campaigns)
4. [Multi-Channel Campaigns](#multi-channel-campaigns)
5. [Campaign Optimization](#campaign-optimization)
6. [Creative Management](#creative-management)
7. [Advanced Targeting](#advanced-targeting)
8. [Performance Monitoring](#performance-monitoring)

---

## Quick Start Examples

### Example 1: Minimal Campaign

The simplest possible campaign - discover products and launch immediately.

```javascript
import { testAgent } from '@adcp/client/testing';

async function launchQuickCampaign() {
  // 1. Discover products
  const products = await testAgent.getProducts({
    brief: 'Display advertising for tech startup',
    brand_manifest: { url: 'https://startup.com' }
  });
  
  const firstProduct = products.products[0];
  
  // 2. Create campaign
  const campaign = await testAgent.createMediaBuy({
    buyer_ref: 'quick-campaign-001',
    brand_manifest: { url: 'https://startup.com' },
    packages: [{
      buyer_ref: 'pkg-001',
      product_id: firstProduct.product_id,
      pricing_option_id: firstProduct.pricing_options[0].pricing_option_id,
      budget: 5000
    }],
    start_time: { type: 'asap' },
    end_time: '2026-12-31T23:59:59Z'
  });
  
  console.log(`✅ Campaign created: ${campaign.media_buy_id}`);
}
```

### Example 2: Discover and Review

Explore available products before committing.

```javascript
async function exploreInventory() {
  // Discover products
  const result = await testAgent.getProducts({
    brief: 'Premium video inventory for luxury brand',
    brand_manifest: {
      name: 'Luxury Auto Corp',
      url: 'https://luxuryauto.com'
    },
    filters: {
      channels: ['video', 'ctv'],
      budget_range: { min: 20000, max: 100000 }
    }
  });
  
  console.log(`Found ${result.products.length} matching products:\n`);
  
  result.products.forEach((product, index) => {
    console.log(`${index + 1}. ${product.name}`);
    console.log(`   ${product.description}`);
    console.log(`   Channels: ${product.channels.join(', ')}`);
    console.log(`   Pricing: ${JSON.stringify(product.pricing_options[0])}`);
    
    if (product.inventory_estimate) {
      console.log(`   Estimated reach: ${product.inventory_estimate.min_impressions?.toLocaleString()} - ${product.inventory_estimate.max_impressions?.toLocaleString()} impressions`);
    }
    
    console.log(`   Formats: ${product.format_ids.map(f => f.id).join(', ')}`);
    console.log('');
  });
}
```

---

## Display Advertising Campaigns

### Example 3: Standard Display Campaign

Launch a multi-format display campaign with proper creatives.

```javascript
async function launchDisplayCampaign() {
  // 1. Discover capabilities
  const caps = await testAgent.getAdcpCapabilities({});
  console.log('Agent supports channels:', caps.media_buy.supported_channels);
  
  // 2. Find display products
  const products = await testAgent.getProducts({
    brief: 'Display advertising for e-commerce fashion brand targeting women 25-40',
    brand_manifest: {
      name: 'FashionCo',
      url: 'https://fashionco.com',
      tagline: 'Sustainable fashion for modern women',
      colors: {
        primary: '#E91E63',
        secondary: '#9C27B0'
      }
    },
    filters: {
      channels: ['display'],
      budget_range: { min: 10000, max: 30000 }
    }
  });
  
  const displayProduct = products.products.find(p => 
    p.channels.includes('display') && 
    p.format_ids.some(f => f.id.includes('300x250'))
  );
  
  if (!displayProduct) {
    throw new Error('No suitable display product found');
  }
  
  // 3. Check format requirements
  const formats = await testAgent.listCreativeFormats({
    format_types: ['display']
  });
  
  const requiredFormats = formats.formats.filter(f => 
    displayProduct.format_ids.some(pf => pf.id === f.format_id.id)
  );
  
  console.log('Required creative formats:');
  requiredFormats.forEach(f => {
    console.log(`  - ${f.name}: ${f.specifications.width}x${f.specifications.height}`);
  });
  
  // 4. Create campaign with creatives
  const campaign = await testAgent.createMediaBuy({
    buyer_ref: 'fashionco-spring-2026',
    brand_manifest: {
      name: 'FashionCo',
      url: 'https://fashionco.com'
    },
    packages: [{
      buyer_ref: 'pkg-display-spring',
      product_id: displayProduct.product_id,
      pricing_option_id: displayProduct.pricing_options[0].pricing_option_id,
      budget: 15000,
      
      targeting_overlay: {
        demographics: {
          age_ranges: [{ min: 25, max: 40 }],
          genders: ['F']
        },
        behavioral: {
          interests: ['fashion', 'sustainable_living', 'online_shopping']
        }
      },
      
      creatives: [
        {
          creative_id: 'spring_banner_300x250',
          format_id: {
            agent_url: 'https://creative.adcontextprotocol.org',
            id: 'display_300x250'
          },
          assets: {
            image: {
              url: 'https://cdn.fashionco.com/ads/spring_300x250.jpg',
              width: 300,
              height: 250,
              mime_type: 'image/jpeg'
            }
          },
          click_through_url: 'https://fashionco.com/spring-collection'
        },
        {
          creative_id: 'spring_leaderboard_728x90',
          format_id: {
            agent_url: 'https://creative.adcontextprotocol.org',
            id: 'display_728x90'
          },
          assets: {
            image: {
              url: 'https://cdn.fashionco.com/ads/spring_728x90.jpg',
              width: 728,
              height: 90,
              mime_type: 'image/jpeg'
            }
          },
          click_through_url: 'https://fashionco.com/spring-collection'
        }
      ],
      
      frequency_cap: {
        impressions: 5,
        time_unit: 'day',
        time_count: 1
      }
    }],
    start_time: { type: 'asap' },
    end_time: '2026-04-30T23:59:59Z',
    optimization_goal: 'clicks',
    pacing: 'even'
  });
  
  console.log(`✅ Display campaign created: ${campaign.media_buy_id}`);
  console.log(`   Status: ${campaign.status}`);
  
  if (campaign.status === 'pending') {
    console.log(`   ⏳ Awaiting approval - Task ID: ${campaign.task_id}`);
  }
}
```

### Example 4: Programmatic Display with Real-Time Bidding

Auction-based display campaign with bid optimization.

```javascript
async function launchProgrammaticDisplay() {
  const products = await testAgent.getProducts({
    brief: 'Programmatic display inventory with RTB support',
    brand_manifest: { url: 'https://brand.com' },
    filters: {
      channels: ['display'],
      delivery_type: 'non-guaranteed'
    }
  });
  
  // Find auction-based product
  const auctionProduct = products.products.find(p =>
    p.pricing_options.some(opt => opt.pricing_model === 'cpm-auction')
  );
  
  if (!auctionProduct) {
    throw new Error('No auction product found');
  }
  
  const auctionPricing = auctionProduct.pricing_options.find(
    opt => opt.pricing_model === 'cpm-auction'
  );
  
  // Calculate bid (20% above floor)
  const bidPrice = auctionPricing.floor * 1.2;
  
  const campaign = await testAgent.createMediaBuy({
    buyer_ref: 'programmatic-campaign-001',
    brand_manifest: { url: 'https://brand.com' },
    packages: [{
      buyer_ref: 'pkg-rtb-001',
      product_id: auctionProduct.product_id,
      pricing_option_id: auctionPricing.pricing_option_id,
      budget: 25000,
      bid_price: bidPrice,  // Required for auction
      
      targeting_overlay: {
        geo: {
          included: ['US-CA', 'US-NY', 'US-TX', 'US-FL']
        },
        contextual: {
          keywords: ['technology', 'innovation', 'business'],
          categories: ['IAB19']  // Technology & Computing
        }
      }
    }],
    start_time: { type: 'asap' },
    end_time: '2026-03-31T23:59:59Z',
    optimization_goal: 'impressions'
  });
  
  console.log(`✅ Programmatic campaign created with $${bidPrice.toFixed(2)} CPM bid`);
}
```

---

## Video Advertising Campaigns

### Example 5: Pre-Roll Video Campaign

Standard 30-second pre-roll video campaign.

```javascript
async function launchVideoPreRoll() {
  // 1. Find video products
  const products = await testAgent.getProducts({
    brief: '30-second pre-roll video for streaming services targeting tech enthusiasts',
    brand_manifest: {
      name: 'StreamTech',
      url: 'https://streamtech.com'
    },
    filters: {
      channels: ['video'],
      format_types: ['video']
    }
  });
  
  const videoProduct = products.products.find(p =>
    p.format_ids.some(f => f.id.includes('30s'))
  );
  
  // 2. Create campaign
  const campaign = await testAgent.createMediaBuy({
    buyer_ref: 'streamtech-video-q1-2026',
    brand_manifest: {
      name: 'StreamTech',
      url: 'https://streamtech.com',
      tagline: 'Stream smarter, not harder'
    },
    packages: [{
      buyer_ref: 'pkg-preroll-30s',
      product_id: videoProduct.product_id,
      pricing_option_id: videoProduct.pricing_options[0].pricing_option_id,
      budget: 40000,
      
      targeting_overlay: {
        demographics: {
          age_ranges: [{ min: 18, max: 44 }],
          genders: ['M', 'F']
        },
        behavioral: {
          interests: ['technology', 'streaming', 'entertainment'],
          purchase_intent: ['electronics', 'software']
        }
      },
      
      creatives: [{
        creative_id: 'streamtech_preroll_30s_v1',
        format_id: {
          agent_url: 'https://creative.adcontextprotocol.org',
          id: 'video_standard_30s'
        },
        assets: {
          video: {
            url: 'https://cdn.streamtech.com/ads/preroll_30s_v1.mp4',
            width: 1920,
            height: 1080,
            duration_ms: 30000,
            mime_type: 'video/mp4'
          }
        },
        click_through_url: 'https://streamtech.com/signup',
        tracking_pixels: [
          'https://analytics.streamtech.com/impression',
          'https://analytics.streamtech.com/completion'
        ]
      }],
      
      frequency_cap: {
        impressions: 2,
        time_unit: 'day',
        time_count: 1
      }
    }],
    start_time: {
      type: 'scheduled',
      datetime: '2026-02-01T00:00:00Z'
    },
    end_time: '2026-03-31T23:59:59Z',
    optimization_goal: 'conversions'
  });
  
  console.log(`✅ Video campaign created: ${campaign.media_buy_id}`);
  
  // 3. Monitor completion rates
  setTimeout(async () => {
    const delivery = await testAgent.getMediaBuyDelivery({
      media_buy_id: campaign.media_buy_id
    });
    
    console.log(`\n📊 Video Performance:`);
    console.log(`   Impressions: ${delivery.delivery.impressions.toLocaleString()}`);
    console.log(`   Completion Rate: ${(delivery.delivery.completion_rate * 100).toFixed(1)}%`);
    console.log(`   CPM: $${delivery.delivery.cpm.toFixed(2)}`);
  }, 60000);  // Check after 1 minute
}
```

### Example 6: Connected TV Campaign

CTV campaign targeting cord-cutters and streaming audiences.

```javascript
async function launchCTVCampaign() {
  const products = await testAgent.getProducts({
    brief: 'Connected TV advertising for premium streaming platforms targeting cord-cutters',
    brand_manifest: {
      name: 'Premium Streaming Service',
      url: 'https://premiumstream.com'
    },
    filters: {
      channels: ['ctv'],
      budget_range: { min: 50000, max: 200000 }
    }
  });
  
  const ctvProduct = products.products[0];
  
  const campaign = await testAgent.createMediaBuy({
    buyer_ref: 'ctv-campaign-q1-2026',
    brand_manifest: { url: 'https://premiumstream.com' },
    packages: [{
      buyer_ref: 'pkg-ctv-premium',
      product_id: ctvProduct.product_id,
      pricing_option_id: ctvProduct.pricing_options[0].pricing_option_id,
      budget: 100000,
      
      targeting_overlay: {
        geo: {
          included: [
            'US-NY', 'US-LA', 'US-CHI', 'US-SF', 'US-PHI',  // Top 5 DMAs
            'US-DAL', 'US-DC', 'US-ATL', 'US-BOS', 'US-SEA'  // Top 6-10 DMAs
          ]
        },
        demographics: {
          age_ranges: [{ min: 25, max: 54 }],
          income_brackets: ['75k+']
        },
        behavioral: {
          interests: ['streaming', 'premium_content', 'cord_cutting']
        }
      },
      
      creatives: [{
        creative_id: 'ctv_spot_30s',
        format_id: {
          agent_url: 'https://creative.adcontextprotocol.org',
          id: 'video_standard_30s'
        },
        assets: {
          video: {
            url: 'https://cdn.premiumstream.com/ctv_30s_4k.mp4',
            width: 3840,  // 4K
            height: 2160,
            duration_ms: 30000,
            mime_type: 'video/mp4'
          }
        }
      }],
      
      frequency_cap: {
        impressions: 3,
        time_unit: 'week',
        time_count: 1
      }
    }],
    start_time: { type: 'asap' },
    end_time: '2026-03-31T23:59:59Z',
    optimization_goal: 'impressions',
    pacing: 'even'
  });
  
  console.log(`✅ CTV campaign launched: ${campaign.media_buy_id}`);
  console.log(`   Budget: $${campaign.packages[0].budget.toLocaleString()}`);
  console.log(`   DMAs: 10 major markets`);
}
```

---

## Multi-Channel Campaigns

### Example 7: Integrated Display + Video Campaign

Coordinated campaign across multiple channels.

```javascript
async function launchMultiChannelCampaign() {
  // 1. Discover products across channels
  const products = await testAgent.getProducts({
    brief: 'Multi-channel campaign for tech product launch - display and video',
    brand_manifest: {
      name: 'TechCorp',
      url: 'https://techcorp.com'
    },
    filters: {
      channels: ['display', 'video'],
      budget_range: { min: 50000, max: 150000 }
    }
  });
  
  // 2. Separate products by channel
  const displayProducts = products.products.filter(p => p.channels.includes('display'));
  const videoProducts = products.products.filter(p => p.channels.includes('video'));
  
  // 3. Create integrated campaign with multiple packages
  const campaign = await testAgent.createMediaBuy({
    buyer_ref: 'techcorp-product-launch-2026',
    brand_manifest: {
      name: 'TechCorp',
      url: 'https://techcorp.com',
      tagline: 'Innovation that matters'
    },
    packages: [
      // Display package (40% of budget)
      {
        buyer_ref: 'pkg-display-awareness',
        product_id: displayProducts[0].product_id,
        pricing_option_id: displayProducts[0].pricing_options[0].pricing_option_id,
        budget: 40000,
        
        targeting_overlay: {
          demographics: {
            age_ranges: [{ min: 25, max: 54 }]
          },
          behavioral: {
            interests: ['technology', 'business', 'innovation']
          }
        },
        
        creatives: [
          {
            creative_id: 'display_300x250_launch',
            format_id: {
              agent_url: 'https://creative.adcontextprotocol.org',
              id: 'display_300x250'
            },
            assets: {
              image: {
                url: 'https://cdn.techcorp.com/launch_300x250.jpg',
                width: 300,
                height: 250
              }
            }
          },
          {
            creative_id: 'display_728x90_launch',
            format_id: {
              agent_url: 'https://creative.adcontextprotocol.org',
              id: 'display_728x90'
            },
            assets: {
              image: {
                url: 'https://cdn.techcorp.com/launch_728x90.jpg',
                width: 728,
                height: 90
              }
            }
          }
        ]
      },
      
      // Video package (60% of budget)
      {
        buyer_ref: 'pkg-video-consideration',
        product_id: videoProducts[0].product_id,
        pricing_option_id: videoProducts[0].pricing_options[0].pricing_option_id,
        budget: 60000,
        
        targeting_overlay: {
          demographics: {
            age_ranges: [{ min: 25, max: 54 }]
          },
          behavioral: {
            interests: ['technology', 'business', 'innovation'],
            purchase_intent: ['electronics', 'software']
          }
        },
        
        creatives: [{
          creative_id: 'video_30s_product_demo',
          format_id: {
            agent_url: 'https://creative.adcontextprotocol.org',
            id: 'video_standard_30s'
          },
          assets: {
            video: {
              url: 'https://cdn.techcorp.com/demo_30s.mp4',
              width: 1920,
              height: 1080,
              duration_ms: 30000
            }
          }
        }],
        
        frequency_cap: {
          impressions: 3,
          time_unit: 'week',
          time_count: 1
        }
      }
    ],
    start_time: { type: 'asap' },
    end_time: '2026-06-30T23:59:59Z',
    optimization_goal: 'conversions',
    pacing: 'even'
  });
  
  console.log(`✅ Multi-channel campaign created: ${campaign.media_buy_id}`);
  console.log(`   Display budget: $40,000`);
  console.log(`   Video budget: $60,000`);
  console.log(`   Total: $100,000`);
  
  // 4. Monitor performance by channel
  setTimeout(async () => {
    const delivery = await testAgent.getMediaBuyDelivery({
      media_buy_id: campaign.media_buy_id,
      dimensions: ['package']
    });
    
    console.log('\n📊 Performance by Channel:');
    delivery.by_package?.forEach(pkg => {
      const channel = pkg.buyer_ref.includes('display') ? 'Display' : 'Video';
      console.log(`   ${channel}:`);
      console.log(`     Impressions: ${pkg.impressions.toLocaleString()}`);
      console.log(`     Spend: $${pkg.spend.toLocaleString()}`);
      console.log(`     CPM: $${(pkg.spend / pkg.impressions * 1000).toFixed(2)}`);
    });
  }, 120000);  // Check after 2 minutes
}
```

---

## Campaign Optimization

### Example 8: Dynamic Budget Reallocation

Monitor and optimize budget allocation based on performance.

```javascript
async function optimizeCampaignBudget(mediaBuyId) {
  // 1. Get current performance
  const delivery = await testAgent.getMediaBuyDelivery({
    media_buy_id: mediaBuyId,
    dimensions: ['package']
  });
  
  // 2. Calculate efficiency scores
  const packagePerformance = delivery.by_package?.map(pkg => ({
    package_id: pkg.package_id,
    buyer_ref: pkg.buyer_ref,
    impressions: pkg.impressions,
    spend: pkg.spend,
    clicks: pkg.clicks || 0,
    efficiency: pkg.impressions / pkg.spend,  // Impressions per dollar
    ctr: pkg.clicks / pkg.impressions
  }));
  
  // 3. Rank by efficiency
  packagePerformance?.sort((a, b) => b.efficiency - a.efficiency);
  
  console.log('📊 Package Performance Rankings:');
  packagePerformance?.forEach((pkg, index) => {
    console.log(`${index + 1}. ${pkg.buyer_ref}`);
    console.log(`   Efficiency: ${pkg.efficiency.toFixed(0)} imps/$`);
    console.log(`   CTR: ${(pkg.ctr * 100).toFixed(2)}%`);
  });
  
  // 4. Identify optimization opportunity
  if (packagePerformance && packagePerformance.length >= 2) {
    const best = packagePerformance[0];
    const worst = packagePerformance[packagePerformance.length - 1];
    
    const efficiencyRatio = best.efficiency / worst.efficiency;
    
    if (efficiencyRatio > 2) {
      console.log(`\n💡 Optimization Opportunity:`);
      console.log(`   ${best.buyer_ref} is ${efficiencyRatio.toFixed(1)}x more efficient than ${worst.buyer_ref}`);
      console.log(`   Recommend: Shift $5,000 from ${worst.buyer_ref} to ${best.buyer_ref}`);
      
      // 5. Implement optimization (if approved)
      const shouldOptimize = true;  // Get user approval in real scenario
      
      if (shouldOptimize) {
        await testAgent.updateMediaBuy({
          media_buy_id: mediaBuyId,
          updates: {
            package_updates: [
              {
                package_id: best.package_id,
                budget_change: 5000  // Add $5k
              },
              {
                package_id: worst.package_id,
                budget_change: -5000  // Remove $5k
              }
            ]
          }
        });
        
        console.log('✅ Budget reallocation complete');
      }
    }
  }
}
```

### Example 9: A/B Testing Creatives

Test multiple creative variations and identify winners.

```javascript
async function runCreativeABTest(mediaBuyId) {
  // 1. Upload test variations
  await testAgent.syncCreatives({
    creatives: [
      {
        creative_id: 'variant_a_headline_1',
        name: 'Variant A - Headline 1',
        format_id: {
          agent_url: 'https://creative.adcontextprotocol.org',
          id: 'display_300x250'
        },
        assets: {
          image: {
            url: 'https://cdn.brand.com/test_a.jpg',
            width: 300,
            height: 250
          }
        }
      },
      {
        creative_id: 'variant_b_headline_2',
        name: 'Variant B - Headline 2',
        format_id: {
          agent_url: 'https://creative.adcontextprotocol.org',
          id: 'display_300x250'
        },
        assets: {
          image: {
            url: 'https://cdn.brand.com/test_b.jpg',
            width: 300,
            height: 250
          }
        }
      },
      {
        creative_id: 'variant_c_headline_3',
        name: 'Variant C - Headline 3',
        format_id: {
          agent_url: 'https://creative.adcontextprotocol.org',
          id: 'display_300x250'
        },
        assets: {
          image: {
            url: 'https://cdn.brand.com/test_c.jpg',
            width: 300,
            height: 250
          }
        }
      }
    ],
    assignments: {
      'variant_a_headline_1': ['pkg-001'],
      'variant_b_headline_2': ['pkg-001'],
      'variant_c_headline_3': ['pkg-001']
    }
  });
  
  console.log('✅ A/B test creatives uploaded');
  
  // 2. Wait for sufficient data (check after 24 hours in production)
  console.log('⏳ Collecting performance data...');
  
  // 3. Analyze results
  const delivery = await testAgent.getMediaBuyDelivery({
    media_buy_id: mediaBuyId,
    dimensions: ['creative']
  });
  
  if (!delivery.by_creative || delivery.by_creative.length < 2) {
    console.log('⚠️ Insufficient data for analysis');
    return;
  }
  
  // 4. Calculate statistical significance and find winner
  const results = delivery.by_creative.map(creative => ({
    creative_id: creative.creative_id,
    impressions: creative.impressions,
    clicks: creative.clicks || 0,
    ctr: (creative.clicks || 0) / creative.impressions,
    confidence: creative.impressions > 1000 ? 'high' : 'low'
  }));
  
  results.sort((a, b) => b.ctr - a.ctr);
  
  console.log('\n📊 A/B Test Results:');
  results.forEach((result, index) => {
    const isWinner = index === 0;
    console.log(`${isWinner ? '🏆' : '  '} ${result.creative_id}`);
    console.log(`     CTR: ${(result.ctr * 100).toFixed(3)}%`);
    console.log(`     Impressions: ${result.impressions.toLocaleString()}`);
    console.log(`     Confidence: ${result.confidence}`);
  });
  
  // 5. Implement winner
  const winner = results[0];
  
  if (winner.confidence === 'high') {
    console.log(`\n✅ Winner identified: ${winner.creative_id}`);
    console.log(`   Recommend: Use this creative for remaining campaign`);
    
    // Update campaign to use only winner
    await testAgent.syncCreatives({
      creatives: [],  // No new creatives
      assignments: {
        [winner.creative_id]: ['pkg-001']  // Only winner
      }
    });
    
    console.log('✅ Campaign updated to use winning creative');
  } else {
    console.log('\n⚠️ Need more data before selecting winner');
  }
}
```

---

## Creative Management

### Example 10: Bulk Creative Upload

Upload multiple creative assets efficiently.

```javascript
async function uploadCreativeLibrary() {
  // Prepare creative library
  const creatives = [
    // Display formats
    { id: 'display_mrec', format: 'display_300x250', url: 'banner_300x250.jpg', w: 300, h: 250 },
    { id: 'display_leader', format: 'display_728x90', url: 'banner_728x90.jpg', w: 728, h: 90 },
    { id: 'display_sky', format: 'display_160x600', url: 'banner_160x600.jpg', w: 160, h: 600 },
    
    // Video formats
    { id: 'video_15s', format: 'video_standard_15s', url: 'video_15s.mp4', w: 1920, h: 1080, duration: 15000 },
    { id: 'video_30s', format: 'video_standard_30s', url: 'video_30s.mp4', w: 1920, h: 1080, duration: 30000 }
  ];
  
  // Build creative objects
  const creativeObjects = creatives.map(c => {
    const isVideo = c.format.includes('video');
    
    return {
      creative_id: c.id,
      name: `Campaign Creative - ${c.format}`,
      format_id: {
        agent_url: 'https://creative.adcontextprotocol.org',
        id: c.format
      },
      assets: isVideo ? {
        video: {
          url: `https://cdn.brand.com/${c.url}`,
          width: c.w,
          height: c.h,
          duration_ms: c.duration,
          mime_type: 'video/mp4'
        }
      } : {
        image: {
          url: `https://cdn.brand.com/${c.url}`,
          width: c.w,
          height: c.h,
          mime_type: 'image/jpeg'
        }
      },
      click_through_url: 'https://brand.com/campaign'
    };
  });
  
  // Upload all creatives
  const result = await testAgent.syncCreatives({
    creatives: creativeObjects
  });
  
  console.log(`✅ Uploaded ${result.synced_creatives.length} creatives`);
  
  result.synced_creatives.forEach(creative => {
    console.log(`   ${creative.creative_id}: ${creative.status}`);
  });
}
```

---

## Advanced Targeting

### Example 11: Geo-Fenced Campaign

Target specific geographic regions with precision.

```javascript
async function launchGeoTargetedCampaign() {
  const products = await testAgent.getProducts({
    brief: 'Retail store promotion targeting customers near store locations',
    brand_manifest: { url: 'https://retailchain.com' },
    filters: {
      channels: ['display', 'mobile']
    }
  });
  
  const campaign = await testAgent.createMediaBuy({
    buyer_ref: 'store-promo-geo-q1',
    brand_manifest: { url: 'https://retailchain.com' },
    packages: [{
      buyer_ref: 'pkg-geo-promo',
      product_id: products.products[0].product_id,
      pricing_option_id: products.products[0].pricing_options[0].pricing_option_id,
      budget: 20000,
      
      targeting_overlay: {
        geo: {
          included: [
            'US-10001',  // NYC ZIP
            'US-10002',
            'US-90001',  // LA ZIP
            'US-90002',
            'US-60601',  // Chicago ZIP
            'US-60602'
          ]
        },
        demographics: {
          age_ranges: [{ min: 21, max: 65 }]
        }
      }
    }],
    start_time: { type: 'asap' },
    end_time: '2026-03-31T23:59:59Z'
  });
  
  console.log(`✅ Geo-targeted campaign launched`);
  console.log(`   Targeting 6 ZIP codes across 3 cities`);
}
```

---

## Performance Monitoring

### Example 12: Real-Time Campaign Dashboard

Monitor campaign performance with comprehensive metrics.

```javascript
async function monitorCampaign(mediaBuyId) {
  const delivery = await testAgent.getMediaBuyDelivery({
    media_buy_id: mediaBuyId,
    granularity: 'daily',
    dimensions: ['package', 'creative']
  });
  
  console.log('=' .repeat(60));
  console.log('📊 CAMPAIGN PERFORMANCE DASHBOARD');
  console.log('='.repeat(60));
  
  // Overall metrics
  console.log('\n📈 Overall Performance:');
  console.log(`   Status: ${delivery.status}`);
  console.log(`   Impressions: ${delivery.delivery.impressions.toLocaleString()}`);
  console.log(`   Clicks: ${(delivery.delivery.clicks || 0).toLocaleString()}`);
  console.log(`   CTR: ${((delivery.delivery.ctr || 0) * 100).toFixed(3)}%`);
  console.log(`   Spend: $${delivery.delivery.spend.toLocaleString()}`);
  console.log(`   CPM: $${delivery.delivery.cpm?.toFixed(2)}`);
  
  // Budget pacing
  console.log('\n💰 Budget Pacing:');
  const pacingBar = '█'.repeat(Math.floor(delivery.pacing.spend_pacing * 20));
  console.log(`   ${pacingBar} ${(delivery.pacing.spend_pacing * 100).toFixed(1)}%`);
  console.log(`   Days ${delivery.pacing.days_elapsed} of ${delivery.pacing.days_total}`);
  console.log(`   Campaign ${(delivery.pacing.percent_complete * 100).toFixed(1)}% complete`);
  
  const pacingHealth = Math.abs(delivery.pacing.spend_pacing - delivery.pacing.percent_complete);
  if (pacingHealth < 0.1) {
    console.log(`   ✅ On track`);
  } else if (delivery.pacing.spend_pacing < delivery.pacing.percent_complete) {
    console.log(`   ⚠️ Underpacing by ${(pacingHealth * 100).toFixed(1)}%`);
  } else {
    console.log(`   ⚠️ Overpacing by ${(pacingHealth * 100).toFixed(1)}%`);
  }
  
  // Package performance
  if (delivery.by_package && delivery.by_package.length > 0) {
    console.log('\n📦 Performance by Package:');
    delivery.by_package.forEach(pkg => {
      console.log(`   ${pkg.buyer_ref}:`);
      console.log(`     Impressions: ${pkg.impressions.toLocaleString()}`);
      console.log(`     Spend: $${pkg.spend.toLocaleString()}`);
      console.log(`     CPM: $${((pkg.spend / pkg.impressions) * 1000).toFixed(2)}`);
    });
  }
  
  // Creative performance
  if (delivery.by_creative && delivery.by_creative.length > 0) {
    console.log('\n🎨 Performance by Creative:');
    delivery.by_creative
      .sort((a, b) => (b.ctr || 0) - (a.ctr || 0))
      .forEach(creative => {
        console.log(`   ${creative.creative_id}:`);
        console.log(`     CTR: ${((creative.ctr || 0) * 100).toFixed(3)}%`);
        console.log(`     Impressions: ${creative.impressions.toLocaleString()}`);
      });
  }
  
  // Daily trend
  if (delivery.timeseries && delivery.timeseries.length > 0) {
    console.log('\n📅 Last 7 Days:');
    delivery.timeseries.slice(-7).forEach(day => {
      const date = new Date(day.timestamp).toLocaleDateString();
      console.log(`   ${date}: ${day.impressions.toLocaleString()} imps, $${day.spend.toLocaleString()}`);
    });
  }
  
  console.log('\n' + '='.repeat(60));
}

// Run dashboard every 5 minutes
setInterval(() => {
  monitorCampaign('your-media-buy-id');
}, 300000);
```

This comprehensive example guide provides OpenClaw agents with practical, working code for common advertising scenarios using AdCP. Each example is complete and can be adapted to specific use cases.

### PROTOCOLS.md

# AdCP Protocol Details

Understanding MCP vs A2A protocols for AdCP integration.

**Official AdCP Documentation**: https://docs.adcontextprotocol.org  
**Protocol Comparison**: https://docs.adcontextprotocol.org/docs/building/understanding/protocol-comparison  
**MCP Guide**: https://docs.adcontextprotocol.org/docs/building/integration/mcp-guide  
**A2A Guide**: https://docs.adcontextprotocol.org/docs/building/integration/a2a-guide

This guide explains how to use AdCP with different transport protocols. For the complete protocol specification, see the [official AdCP protocol documentation](https://docs.adcontextprotocol.org/docs/building/understanding/protocol-comparison).

## Overview

AdCP works over two transport protocols:
- **MCP (Model Context Protocol)** - For Claude and MCP-compatible AI assistants
- **A2A (Agent-to-Agent)** - For Google's agent ecosystem and complex workflows

**The tasks are identical** across both protocols - only the transport format differs.

## When to Use Which Protocol

### Use MCP When:
- Building for Claude or MCP-compatible clients
- Direct integration with AI assistants
- Simpler request/response workflows
- Working in Cursor, Cline, or other MCP hosts

### Use A2A When:
- Building for Google's agent ecosystem
- Complex multi-agent workflows
- Agent collaboration scenarios
- Need streaming responses with SSE

## Protocol Comparison

| Feature | MCP | A2A |
|---------|-----|-----|
| **Tasks** | Same 8 media buy tasks | Same 8 media buy tasks |
| **Request Format** | JSON-RPC tool calls | HTTP POST with JSON |
| **Response Format** | Unified status system | Same unified status |
| **Authentication** | Bearer token header | API key in request |
| **Transport** | WebSocket or SSE | HTTP with SSE streaming |
| **Artifacts** | N/A | Agent cards, proposals |

## MCP Integration

### Setup

```javascript
import { createMCPClient } from '@adcp/client';

const client = createMCPClient({
  url: 'https://agent.example.com/mcp',
  auth: {
    type: 'bearer',
    token: 'your-auth-token'
  }
});
```

### Making Requests

```javascript
// MCP tool call format
const result = await client.callTool({
  name: 'get_products',
  arguments: {
    brief: 'Display advertising for tech startup',
    brand_manifest: {
      url: 'https://startup.com'
    }
  }
});

// Response is the task result directly
console.log(result.products);
```

### Context Management

MCP sessions maintain context automatically:

```javascript
// Context is preserved across calls
await client.callTool({ name: 'get_products', arguments: {...} });
await client.callTool({ name: 'list_creative_formats', arguments: {...} });
await client.callTool({ name: 'create_media_buy', arguments: {...} });
```

## A2A Integration

### Setup

```javascript
import { createA2AClient } from '@adcp/client';

const client = createA2AClient({
  agentUrl: 'https://agent.example.com',
  agentId: 'sales-agent-001',
  auth: {
    apiKey: 'your-api-key'
  }
});
```

### Making Requests

```javascript
// A2A uses call_adcp_agent wrapper
const result = await client.executeTask({
  task: 'get_products',
  params: {
    brief: 'Display advertising for tech startup',
    brand_manifest: {
      url: 'https://startup.com'
    }
  }
});

// Response includes agent card and task result
console.log(result.agent_card);
console.log(result.task_result.products);
```

### Agent Cards

A2A agents expose metadata via agent cards:

```javascript
// Fetch agent card
const card = await client.getAgentCard();

console.log(card.name);                    // Agent name
console.log(card.description);             // Agent description
console.log(card.capabilities);            // Supported protocols
console.log(card.portfolio.publishers);    // Publisher portfolio
```

### Streaming Responses (SSE)

A2A supports streaming for long-running operations:

```javascript
const stream = await client.executeTaskStream({
  task: 'create_media_buy',
  params: {...}
});

for await (const event of stream) {
  if (event.type === 'status') {
    console.log(`Status: ${event.status}`);
  } else if (event.type === 'progress') {
    console.log(`Progress: ${event.percent}%`);
  } else if (event.type === 'complete') {
    console.log('Campaign created:', event.result);
  }
}
```

## Unified Status System

Both protocols use the same status system for task responses:

```typescript
{
  status: "completed" | "pending" | "failed";
  
  // If completed
  data?: {...};
  
  // If pending
  task_id?: string;
  estimated_completion?: string;
  
  // If failed
  error?: {
    code: string;
    message: string;
    field?: string;
  };
}
```

### Handling Pending Operations

```javascript
async function waitForCompletion(taskId, protocol) {
  let status = 'pending';
  
  while (status === 'pending') {
    await sleep(5000);  // Wait 5 seconds
    
    if (protocol === 'mcp') {
      const result = await mcpClient.callTool({
        name: 'get_task_status',
        arguments: { task_id: taskId }
      });
      status = result.status;
    } else {
      const result = await a2aClient.executeTask({
        task: 'get_task_status',
        params: { task_id: taskId }
      });
      status = result.task_result.status;
    }
  }
  
  return status;
}
```

## Authentication

### MCP Authentication

```javascript
// Bearer token in header
const client = createMCPClient({
  url: 'https://agent.example.com/mcp',
  auth: {
    type: 'bearer',
    token: 'your-auth-token'
  }
});

// JWT authentication
const client = createMCPClient({
  url: 'https://agent.example.com/mcp',
  auth: {
    type: 'jwt',
    token: 'your-jwt-token'
  }
});
```

### A2A Authentication

```javascript
// API key
const client = createA2AClient({
  agentUrl: 'https://agent.example.com',
  auth: {
    apiKey: 'your-api-key'
  }
});

// OAuth
const client = createA2AClient({
  agentUrl: 'https://agent.example.com',
  auth: {
    type: 'oauth',
    accessToken: 'your-access-token'
  }
});
```

## Error Handling

### MCP Errors

```javascript
try {
  const result = await mcpClient.callTool({
    name: 'create_media_buy',
    arguments: {...}
  });
} catch (error) {
  if (error.code === 'VALIDATION_ERROR') {
    console.error(`Validation error: ${error.message}`);
    console.error(`Field: ${error.field}`);
  } else if (error.code === 'UNAUTHORIZED') {
    console.error('Authentication failed');
  } else {
    console.error(`Error: ${error.message}`);
  }
}
```

### A2A Errors

```javascript
const result = await a2aClient.executeTask({
  task: 'create_media_buy',
  params: {...}
});

if (result.status === 'failed') {
  console.error(`Error: ${result.error.message}`);
  console.error(`Code: ${result.error.code}`);
  if (result.error.field) {
    console.error(`Field: ${result.error.field}`);
  }
}
```

## Best Practices

### 1. Start with Capabilities

Always call `get_adcp_capabilities` first, regardless of protocol:

```javascript
// MCP
const caps = await mcpClient.callTool({
  name: 'get_adcp_capabilities',
  arguments: {}
});

// A2A
const caps = await a2aClient.executeTask({
  task: 'get_adcp_capabilities',
  params: {}
});
```

### 2. Handle Async Operations

Both protocols support asynchronous operations. Design for pending states:

```javascript
const result = await client.createMediaBuy(...);

if (result.status === 'pending') {
  console.log('Awaiting approval...');
  // Poll or wait for webhook
} else if (result.status === 'completed') {
  console.log('Campaign created immediately');
}
```

### 3. Use Appropriate Protocol

- **MCP**: Simple AI assistant integrations
- **A2A**: Complex workflows, agent collaboration

### 4. Implement Retries

Both protocols benefit from retry logic:

```javascript
async function retryOperation(fn, maxRetries = 3) {
  for (let i = 0; i < maxRetries; i++) {
    try {
      return await fn();
    } catch (error) {
      if (i === maxRetries - 1) throw error;
      await sleep(Math.pow(2, i) * 1000);  // Exponential backoff
    }
  }
}
```

## OpenClaw Integration

### Using AdCP with OpenClaw

OpenClaw agents can use either protocol seamlessly:

```javascript
// In OpenClaw skill
export async function publishAd(brief, brandUrl) {
  // Detect available protocol
  const protocol = detectProtocol();
  
  if (protocol === 'mcp') {
    return await publishViaMCP(brief, brandUrl);
  } else {
    return await publishViaA2A(brief, brandUrl);
  }
}

function detectProtocol() {
  // Check if MCP client is available
  if (typeof mcpClient !== 'undefined') {
    return 'mcp';
  }
  return 'a2a';
}
```

### Test Agent Access

Both protocols work with the test agent:

```javascript
// MCP endpoint
const mcpUrl = 'https://test-agent.adcontextprotocol.org/mcp';

// A2A endpoint
const a2aUrl = 'https://test-agent.adcontextprotocol.org';

// Auth token (same for both)
const authToken = '1v8tAhASaUYYp4odoQ1PnMpdqNaMiTrCRqYo9OJp6IQ';
```

## Summary

| Aspect | MCP | A2A |
|--------|-----|-----|
| **Use Case** | AI assistants | Agent workflows |
| **Complexity** | Simpler | More features |
| **Format** | JSON-RPC | HTTP + JSON |
| **Tasks** | Same 8 tasks | Same 8 tasks |
| **Auth** | Bearer token | API key |
| **Streaming** | Limited | Full SSE support |
| **Artifacts** | No | Yes (agent cards) |

**Key Takeaway**: The advertising functionality is identical. Choose based on your integration environment.

## Additional Resources

### Official AdCP Protocol Documentation
- **Protocol Comparison**: https://docs.adcontextprotocol.org/docs/building/understanding/protocol-comparison
- **MCP Integration Guide**: https://docs.adcontextprotocol.org/docs/building/integration/mcp-guide
- **A2A Integration Guide**: https://docs.adcontextprotocol.org/docs/building/integration/a2a-guide
- **Authentication Guide**: https://docs.adcontextprotocol.org/docs/building/integration/authentication
- **Main Documentation**: https://docs.adcontextprotocol.org
- **Complete Index**: https://docs.adcontextprotocol.org/llms.txt

### QUICKREF.md

# AdCP Quick Reference Card

Fast reference for common AdCP operations. Keep this handy when working with advertising campaigns.

**Official AdCP Documentation**: https://docs.adcontextprotocol.org  
**Quick Reference**: https://docs.adcontextprotocol.org/docs/media-buy/quick-reference  
**Complete Index**: https://docs.adcontextprotocol.org/llms.txt

## 🚀 Getting Started (30 seconds)

```javascript
// 1. Check what agent supports
await agent.getAdcpCapabilities({});

// 2. Find products
await agent.getProducts({
  brief: 'Display ads for tech startup',
  brand_manifest: { url: 'https://brand.com' }
});

// 3. Create campaign
await agent.createMediaBuy({
  buyer_ref: 'campaign-001',
  brand_manifest: { url: 'https://brand.com' },
  packages: [{
    buyer_ref: 'pkg-001',
    product_id: 'product_id_from_step_2',
    pricing_option_id: 'pricing_option_from_step_2',
    budget: 10000
  }],
  start_time: { type: 'asap' },
  end_time: '2026-12-31T23:59:59Z'
});
```

## 📋 The 8 Core Tasks

| Task | Purpose | Time | Auth |
|------|---------|------|------|
| `get_adcp_capabilities` | Discover agent features | ~1s | No |
| `get_products` | Find inventory | ~60s | Optional |
| `list_creative_formats` | View format specs | ~1s | No |
| `create_media_buy` | Launch campaign | Min-Days | Yes |
| `update_media_buy` | Modify campaign | Min-Days | Yes |
| `sync_creatives` | Upload assets | Min-Days | Yes |
| `list_creatives` | Query library | ~1s | Yes |
| `get_media_buy_delivery` | Track performance | ~60s | Yes |

## 🎯 Common Workflows

### Launch Campaign
```javascript
1. getAdcpCapabilities()    // Check features
2. getProducts()             // Find inventory
3. listCreativeFormats()     // Check requirements
4. createMediaBuy()          // Launch campaign
5. syncCreatives()           // Upload assets
6. getMediaBuyDelivery()     // Monitor
```

### Optimize Campaign
```javascript
1. getMediaBuyDelivery()     // Get performance
2. Analyze metrics           // Find opportunities
3. updateMediaBuy()          // Adjust budget/targeting
4. syncCreatives()           // Swap creatives (optional)
5. getMediaBuyDelivery()     // Verify improvements
```

## 🔑 Key Concepts

### Status Values
- `completed` - Operation finished
- `pending` - Awaiting approval
- `failed` - Operation failed (check error)

### Brand Manifest
```javascript
// URL reference (recommended)
{ brand_manifest: { url: 'https://brand.com' } }

// Inline (full details)
{
  brand_manifest: {
    name: 'Brand Name',
    url: 'https://brand.com',
    tagline: 'Brand tagline',
    colors: { primary: '#FF0000' }
  }
}
```

### Format ID
```javascript
{
  format_id: {
    agent_url: 'https://creative.adcontextprotocol.org',
    id: 'display_300x250'
  }
}
```

## 🎨 Creative Formats

### Display
- `display_300x250` - Medium Rectangle
- `display_728x90` - Leaderboard
- `display_160x600` - Wide Skyscraper
- `display_300x600` - Half Page

### Video
- `video_standard_15s` - 15 second
- `video_standard_30s` - 30 second
- `video_standard_60s` - 60 second

## 🎯 Targeting

```javascript
targeting_overlay: {
  geo: {
    included: ['US-CA', 'US-NY'],
    excluded: []
  },
  demographics: {
    age_ranges: [{ min: 25, max: 44 }],
    genders: ['M', 'F']
  },
  behavioral: {
    interests: ['technology'],
    purchase_intent: ['software']
  },
  contextual: {
    keywords: ['innovation'],
    categories: ['IAB19']
  }
}
```

## 📊 Performance Metrics

```javascript
const delivery = await agent.getMediaBuyDelivery({
  media_buy_id: 'mb_abc123',
  granularity: 'daily',
  dimensions: ['package', 'creative']
});

console.log(delivery.delivery.impressions);  // Total impressions
console.log(delivery.delivery.clicks);       // Total clicks
console.log(delivery.delivery.ctr);          // Click-through rate
console.log(delivery.delivery.spend);        // Amount spent
console.log(delivery.delivery.cpm);          // Cost per thousand
console.log(delivery.pacing.spend_pacing);   // Budget pacing %
```

## 🛠️ Common Operations

### Pause Campaign
```javascript
await agent.updateMediaBuy({
  media_buy_id: 'mb_abc123',
  updates: { status: 'paused' }
});
```

### Increase Budget
```javascript
await agent.updateMediaBuy({
  media_buy_id: 'mb_abc123',
  updates: { budget_change: 5000 }
});
```

### Swap Creatives
```javascript
await agent.syncCreatives({
  creatives: [],
  assignments: {
    'new_creative': ['pkg-001'],
    'old_creative': []
  }
});
```

### Check Pacing
```javascript
const delivery = await agent.getMediaBuyDelivery({
  media_buy_id: 'mb_abc123'
});

const pacing = delivery.pacing.spend_pacing;
const timeProgress = delivery.pacing.percent_complete;

if (Math.abs(pacing - timeProgress) > 0.15) {
  console.log('⚠️ Campaign pacing is off');
}
```

## 🧪 Test Agent

**Quick test without setup:**

```javascript
import { testAgent } from '@adcp/client/testing';

const result = await testAgent.getProducts({
  brief: 'Test campaign',
  brand_manifest: { url: 'https://example.com' }
});
```

**Credentials:**
- URL: `https://test-agent.adcontextprotocol.org/mcp`
- Token: `1v8tAhASaUYYp4odoQ1PnMpdqNaMiTrCRqYo9OJp6IQ`
- Testing: [testing.adcontextprotocol.org](https://testing.adcontextprotocol.org)

## ⚠️ Common Errors

### 400 Bad Request
```javascript
// Missing required field
{ error: { code: 'VALIDATION_ERROR', message: 'budget required' } }
```

### 401 Unauthorized
```javascript
// Invalid/missing auth token
{ error: { code: 'UNAUTHORIZED', message: 'Invalid token' } }
```

### 404 Not Found
```javascript
// Invalid ID reference
{ error: { code: 'NOT_FOUND', message: 'Product not found' } }
```

## 💡 Pro Tips

1. **Always start with capabilities** - Know what the agent supports
2. **Check status** - Handle `pending` operations properly
3. **Write detailed briefs** - Better briefs = better product matches
4. **Validate formats** - Check creative specs before upload
5. **Monitor pacing** - Regular delivery checks prevent issues
6. **Test creatives** - A/B test everything
7. **Start broad** - Narrow targeting based on data

## 📚 Documentation

### Official AdCP Documentation
- **Main Docs**: https://docs.adcontextprotocol.org
- **Complete Index (AI agents)**: https://docs.adcontextprotocol.org/llms.txt
- **Media Buy Protocol**: https://docs.adcontextprotocol.org/docs/media-buy/
- **Task Reference**: https://docs.adcontextprotocol.org/docs/media-buy/task-reference/
- **Quick Reference**: https://docs.adcontextprotocol.org/docs/media-buy/quick-reference

### This Skill's Documentation
- **Full Docs**: [SKILL.md](SKILL.md)
- **API Reference**: [REFERENCE.md](REFERENCE.md)
- **Examples**: [EXAMPLES.md](EXAMPLES.md)
- **Protocols**: [PROTOCOLS.md](PROTOCOLS.md)
- **Targeting**: [TARGETING.md](TARGETING.md)
- **Creatives**: [CREATIVE.md](CREATIVE.md)

## 🆘 Quick Help

**Need help?**
- **Official Docs**: https://docs.adcontextprotocol.org
- **Interactive Testing**: https://testing.adcontextprotocol.org
- **Complete API (AI agents)**: https://docs.adcontextprotocol.org/llms.txt

---

**Print this card** or keep it open in a tab for quick reference while working with AdCP!

### README.md

# Ad Context Protocol (AdCP) Advertising Skill for OpenClaw

**Launch and optimize advertising campaigns using AI.** Automate media buying, ad creation, campaign management, and performance tracking across display, video, CTV, audio, and more.

**Official AdCP Repository**: [github.com/adcontextprotocol/adcp](https://github.com/adcontextprotocol/adcp)  
**Official AdCP Documentation**: https://docs.adcontextprotocol.org  
**Complete Documentation Index**: https://docs.adcontextprotocol.org/llms.txt

## Overview

Transform how you run advertising campaigns. This skill provides OpenClaw agents with AI-powered advertising automation:

- 🔍 **Discover ad inventory** - Find display ads, video placements, CTV spots using natural language
- 🎯 **Launch campaigns instantly** - Create multi-channel campaigns across display, video, CTV, audio, native, DOOH
- 🎨 **Manage ad creatives** - Upload banners, videos, HTML5 ads and track performance by creative
- 📊 **Monitor ROI in real-time** - Get impressions, clicks, conversions, CPM, CTR, and spend data instantly
- 🎛️ **Auto-optimize performance** - Reallocate budgets, pause underperformers, scale winners automatically
- 🌐 **Target precisely** - Demographics, behaviors, interests, locations, devices, times, and contexts

### Perfect For

**Marketing teams** running Facebook ads, Google ads, programmatic campaigns  
**Media buyers** managing multi-channel ad spend and inventory  
**Agencies** automating client campaign management and reporting  
**E-commerce** launching product ads and retargeting campaigns  
**Startups** running lean marketing with AI-powered ad automation

## Quick Start

### Installation

For ClawHub users:
```bash
# Install via ClawHub
openclaw skills install adcp-advertising
```

For local development:
```bash
# Clone or download this skill to your workspace
cd ~/.openclaw/workspace/skills/
git clone <this-repo> adcp-advertising
```

### Launch Your First Ad Campaign in 5 Minutes

Go from zero to live campaign using just natural language. No forms, no dashboards, no ad platform expertise needed.

**Step 1: Discover what's available** (No login required)
```
"Show me advertising options for my business"
```
Browse inventory across publishers without authentication.

**Step 2: Find your perfect ad placement**
```
"Find display ads for a tech startup, $5000 budget"
```
AI searches inventory and shows matching products with pricing.

**Step 3: Launch your campaign**
```
"Create campaign with Product ID prod_abc123, $5000 budget, 
targeting tech professionals in California"
```
Campaign goes live instantly using the test environment.

**Step 4: Upload your ads**
```
"Upload this banner as a creative"
```
Drop your image, video, or HTML5 ad. Done.

**Step 5: Track performance**
```
"Show campaign performance"
```
Get impressions, clicks, CTR, spend, and pacing in real-time.

**That's it!** Your first campaign is live in the test environment. When ready, switch to production for real ad delivery.

### Moving to Production

Ready for real ad delivery? Switch seamlessly:
1. Find sales agents: `get_adcp_capabilities` on production endpoints
2. Get credentials from their sales team
3. Update agent URL to production
4. Launch campaigns with real budgets

## Why Choose This Skill?

### Say Goodbye to Ad Platform Complexity
- **No more dashboards** - Manage everything through conversation
- **No forms to fill** - Just describe what you want in plain English  
- **No platform learning curve** - AI handles the technical details
- **No manual optimization** - Automated performance management

### Built for Results
- **Launch faster** - 5 minutes from idea to live campaign vs. hours in traditional platforms
- **Spend smarter** - AI-powered optimization reallocates budgets to top performers
- **Scale easier** - Manage unlimited campaigns through simple commands
- **Track better** - Real-time metrics without dashboard switching

### Trusted Technology
- **Open standard** - Built on Ad Context Protocol used by real advertising platforms
- **Production-ready** - Complete error handling, validation, and best practices
- **Well-documented** - 5,600+ lines of guides, examples, and references
- **Test environment included** - Try everything risk-free before going live

## Features

### 🔍 Product Discovery
- Natural language search for advertising inventory
- Filter by channel, budget, format, and date range
- Detailed product information including pricing and targeting options

### 🎯 Campaign Management
- Create campaigns across multiple channels
- Update budgets, targeting, and creative assignments
- Pause/resume campaigns
- Schedule campaigns for future launch

### 🎨 Creative Management
- Support for all standard IAB formats (display, video, native)
- Bulk creative upload
- Creative library management
- Performance tracking by creative

### 📊 Performance Monitoring
- Real-time campaign metrics
- Detailed breakdowns by package, creative, and geography
- Budget pacing alerts
- Daily/hourly granularity

### 🎛️ Optimization
- Automatic budget reallocation based on performance
- A/B testing for creatives
- Targeting optimization recommendations
- Pacing adjustments

## Supported Channels

- **Display**: Banner ads, rich media, HTML5
- **Video**: Pre-roll, mid-roll, outstream
- **CTV**: Connected TV advertising
- **Audio**: Streaming audio, podcast ads
- **Native**: In-feed, content-style ads
- **DOOH**: Digital out-of-home advertising

## Documentation

Comprehensive documentation is included with this skill:

- **[SKILL.md](SKILL.md)** - Main skill guide with quick start and core concepts
- **[REFERENCE.md](REFERENCE.md)** - Complete API reference for all 8 AdCP tasks
- **[EXAMPLES.md](EXAMPLES.md)** - Real-world campaign examples and use cases
- **[PROTOCOLS.md](PROTOCOLS.md)** - MCP vs A2A protocol details
- **[TARGETING.md](TARGETING.md)** - Advanced targeting strategies
- **[CREATIVE.md](CREATIVE.md)** - Creative asset management guide

## Example Workflows

### Launch a Simple Campaign

```
Agent: "I need to run a display campaign for my startup"

System discovers products, shows options

Agent: "Create a campaign with Product 1, $10,000 budget, 
       targeting tech professionals in California"

System creates campaign

Agent: "Upload my 300x250 banner to this campaign"

System uploads creative and assigns to campaign
```

### Monitor and Optimize

```
Agent: "Show me how my video campaign is performing"

System shows metrics: impressions, CTR, spend, pacing

Agent: "Which creative is performing best?"

System analyzes and shows creative performance rankings

Agent: "Shift $5,000 from package B to package A 
       since it's performing better"

System updates budget allocation
```

## Authentication

AdCP uses a tiered authentication model - some operations are public, others require credentials.

### Public Operations (No Auth Required)

These work without any credentials:

- **`get_adcp_capabilities`** - Discover agent capabilities and portfolio
- **`list_creative_formats`** - Browse available ad formats  
- **`get_products`** (limited) - Basic inventory discovery (partial catalog, no pricing)

**Why?** Publishers want potential buyers to explore capabilities before establishing relationships.

### Authenticated Operations (Credentials Required)

Everything else needs authentication:

- **`get_products`** (full) - Complete catalog with pricing and custom products
- **`create_media_buy`** - Create advertising campaigns
- **`update_media_buy`** - Modify existing campaigns
- **`sync_creatives`** - Upload creative assets
- **`list_creatives`** - View your creative library
- **`get_media_buy_delivery`** - Monitor campaign performance
- **`provide_performance_feedback`** - Submit optimization signals

### Authentication Method

AdCP uses **Bearer token authentication**:

```
Authorization: Bearer <your-token>
```

Tokens can be:
- **Opaque tokens**: Server-validated strings
- **JWT tokens**: Self-contained with embedded claims

### Test Agent (Public Credentials)

A public test agent is available with shared credentials for development:

- **Agent URL**: `https://test-agent.adcontextprotocol.org/mcp`
- **Auth Token**: `1v8tAhASaUYYp4odoQ1PnMpdqNaMiTrCRqYo9OJp6IQ`
- **Interactive Testing**: [testing.adcontextprotocol.org](https://testing.adcontextprotocol.org)

This token is **intentionally public** - anyone can use it for testing. It's included in package.json and official AdCP documentation.

### Production Credentials

For real campaigns, you need credentials from each sales agent:

1. **Discover agents**: Use `get_adcp_capabilities` on production endpoints
2. **Contact sales**: Reach out to the agent's sales/partnerships team
3. **Complete onboarding**: Provide business info, sign agreements, configure billing
4. **Receive credentials**: Get your API Bearer token or OAuth credentials
5. **Store securely**: Use environment variables or secret managers (never commit to git)

**Important**: Each sales agent manages credentials independently. You need separate auth for each one you work with.

### Example Configuration

**Test environment:**
```json
{
  "agent_url": "https://test-agent.adcontextprotocol.org/mcp",
  "auth": {
    "type": "bearer",
    "token": "1v8tAhASaUYYp4odoQ1PnMpdqNaMiTrCRqYo9OJp6IQ"
  }
}
```

**Production environment:**
```json
{
  "agent_url": "https://sales-agent.example.com/mcp",
  "auth": {
    "type": "bearer",
    "token": "your-production-token-here"
  }
}
```

For more details, see the [official authentication guide](https://docs.adcontextprotocol.org/docs/building/integration/authentication).

## Key Concepts

### Asynchronous Operations

AdCP is **not a real-time protocol**. Operations may take:
- **~1 second**: Simple lookups (formats, creative lists)
- **~60 seconds**: AI operations (product discovery)
- **Minutes to days**: Operations requiring approval (campaign creation)

Always check the `status` field and handle `pending` states.

### Targeting is Additive

Your targeting overlay + Product targeting = Final targeting

Products already have targeting. Your overlay adds constraints.

### Brand Context Matters

Provide detailed brand manifests for better product matches:

```javascript
{
  brand_manifest: {
    name: 'Acme Corp',
    url: 'https://acme.com',
    tagline: 'Innovation that matters',
    colors: { primary: '#FF4500' }
  }
}
```

## Who Should Use This Skill?

### Marketing Teams
- Launch campaigns faster without learning complex platforms
- Monitor multiple campaigns through conversational queries
- Get instant performance insights and optimization recommendations

### Media Buyers
- Discover inventory across multiple publishers at once
- Compare products and pricing using natural language
- Automate routine optimization tasks

### Agencies
- Manage client campaigns through AI agents
- Scale operations without proportional staff increases
- Standardize workflows across different platforms

### Developers
- Build advertising automation tools
- Integrate ad buying into larger workflows
- Access advertising APIs through natural language

## Common Use Cases

### Launch New Product Campaign
```
Agent: "I need to launch a campaign for our new SaaS product targeting 
        CTOs and tech directors in major US cities, $50,000 budget"

System: Discovers suitable products, creates multi-package campaign, 
        sets up targeting, and uploads provided creatives
```

### Optimize Existing Campaign
```
Agent: "Analyze my video campaign performance and recommend optimizations"

System: Reviews metrics, identifies top performers, suggests budget 
        reallocation, pauses underperforming elements
```

### Multi-Channel Strategy
```
Agent: "Create an omnichannel campaign: display in California, 
        video in major cities, audio during commute hours"

System: Creates coordinated campaign across channels with unified 
        targeting and creative strategy
```

## Requirements

- **OpenClaw**: Compatible with OpenClaw 2026.1.0+
- **Node.js**: 18+ (for JavaScript examples)
- **Python**: 3.9+ (for Python examples)

## Support & Resources

### Official AdCP Resources
- **Official Repository**: https://github.com/adcontextprotocol/adcp
- **Main Documentation**: https://docs.adcontextprotocol.org
- **Complete Index (for AI agents)**: https://docs.adcontextprotocol.org/llms.txt
- **Media Buy Protocol**: https://docs.adcontextprotocol.org/docs/media-buy/
- **Task Reference**: https://docs.adcontextprotocol.org/docs/media-buy/task-reference/
- **Quickstart Guide**: https://docs.adcontextprotocol.org/docs/quickstart
- **Interactive Testing**: https://testing.adcontextprotocol.org

### This Skill Repository
- **Repository**: https://github.com/edyyy62/openclaw-adcp
- **Issues**: https://github.com/edyyy62/openclaw-adcp/issues

### OpenClaw Resources
- **OpenClaw Docs**: https://docs.openclaw.ai
- **ClawHub**: https://www.clawhub.ai/

## License

This skill is provided under the MIT License. See [LICENSE](LICENSE) for details.

## Contributing

Contributions are welcome! Please submit issues or pull requests on GitHub.

## Version

**Version**: 1.0.0  
**Last Updated**: January 2026  
**AdCP Version**: 3.x compatible

## Author

Created for the OpenClaw community to enable AI-powered advertising automation.

## Acknowledgments

- Ad Context Protocol team for the comprehensive advertising API
- OpenClaw community for the excellent AI assistant framework
- ClawHub for skill distribution infrastructure

### REFERENCE.md

# AdCP Task Reference

Complete API reference for all AdCP Media Buy Protocol tasks.

**Official AdCP Documentation**: https://docs.adcontextprotocol.org  
**Media Buy Task Reference**: https://docs.adcontextprotocol.org/docs/media-buy/task-reference/  
**Complete Documentation Index**: https://docs.adcontextprotocol.org/llms.txt

This document provides detailed reference for implementing AdCP tasks. For the official specification and latest updates, always refer to the [official AdCP documentation](https://docs.adcontextprotocol.org).

## Table of Contents

1. [get_adcp_capabilities](#get_adcp_capabilities)
2. [get_products](#get_products)
3. [list_creative_formats](#list_creative_formats)
4. [create_media_buy](#create_media_buy)
5. [update_media_buy](#update_media_buy)
6. [sync_creatives](#sync_creatives)
7. [list_creatives](#list_creatives)
8. [get_media_buy_delivery](#get_media_buy_delivery)

---

## get_adcp_capabilities

**Purpose**: Discover agent capabilities, portfolio, and supported features. **Always start here** when working with a new agent.

**Response Time**: ~1 second

**Authentication**: Not required (public endpoint)

### Request Schema

```typescript
{} // No parameters required
```

### Response Schema

```typescript
{
  adcp: {
    major_versions: string[];           // Supported AdCP versions (e.g., ["3"])
    implementation_version: string;     // Agent implementation version
    agent_name: string;                 // Human-readable agent name
    agent_url: string;                  // Agent base URL
  };
  
  supported_protocols: string[];        // ["media_buy", "signals", "governance", etc.]
  
  media_buy?: {
    portfolio: {
      publishers: string[];             // Publisher domains (e.g., ["nytimes.com"])
      primary_channels: string[];       // Main channels (e.g., ["display", "video"])
      primary_countries: string[];      // Main markets (e.g., ["US", "CA"])
    };
    
    execution: {
      geo_targeting: {
        supported_types: string[];      // ["dma", "zip", "state", "country"]
        coverage: string[];             // Geographic coverage codes
      };
      
      axe_integrations?: {              // Real-time execution capabilities
        brand_safety: boolean;
        frequency_capping: boolean;
        dynamic_audience: boolean;
      };
    };
    
    supported_channels: string[];       // All supported channels
    supported_format_types: string[];   // Creative format types
    supports_guaranteed: boolean;       // Supports guaranteed inventory
    supports_non_guaranteed: boolean;   // Supports programmatic inventory
  };
  
  signals?: {
    signal_types: string[];             // Supported signal types
  };
  
  governance?: {
    property_lists: boolean;            // Property list support
    content_standards: boolean;         // Content standards support
  };
  
  sponsored_intelligence?: {
    offering_types: string[];           // SI offering types
  };
}
```

### Example Request

```javascript
const capabilities = await agent.getAdcpCapabilities({});

console.log(capabilities.media_buy.portfolio);
// {
//   publishers: ["nytimes.com", "washingtonpost.com"],
//   primary_channels: ["display", "video", "native"],
//   primary_countries: ["US", "CA", "GB"]
// }

console.log(capabilities.media_buy.execution.geo_targeting);
// {
//   supported_types: ["dma", "state", "country"],
//   coverage: ["US", "CA"]
// }
```

### Use Cases

- **Initial discovery**: Understand agent capabilities before making requests
- **Feature detection**: Check if specific features are supported
- **Portfolio matching**: Verify agent covers your target markets
- **Format validation**: Confirm creative format support

---

## get_products

**Purpose**: Discover advertising inventory using natural language briefs.

**Response Time**: ~60 seconds (involves AI/LLM processing)

**Authentication**: Optional (limited results without auth, full catalog with auth)

### Request Schema

```typescript
{
  brief: string;                        // Natural language campaign description
  
  brand_manifest: {                     // Brand context
    url?: string;                       // Brand URL (agent fetches info)
    name?: string;                      // Brand name
    tagline?: string;                   // Brand tagline
    colors?: {                          // Brand colors
      primary?: string;
      secondary?: string;
    };
    logo?: {
      url?: string;
    };
    // ... additional brand fields
  };
  
  filters?: {
    channels?: string[];                // Filter by channel (e.g., ["display", "video"])
    budget_range?: {
      min?: number;
      max?: number;
    };
    delivery_type?: string;             // "guaranteed" | "non-guaranteed"
    format_types?: string[];            // Filter by format type
    start_date?: string;                // ISO 8601 date
    end_date?: string;                  // ISO 8601 date
  };
}
```

### Response Schema

```typescript
{
  products: Array<{
    product_id: string;                 // Unique product identifier
    name: string;                       // Human-readable product name
    description: string;                // Product description
    
    channels: string[];                 // Supported channels
    delivery_type: string;              // "guaranteed" | "non-guaranteed"
    
    pricing_options: Array<{
      pricing_option_id: string;        // Use in create_media_buy
      pricing_model: string;            // "cpm", "cpm-auction", "flat-fee", etc.
      price?: number;                   // Base price (for fixed pricing)
      floor?: number;                   // Minimum bid (for auction)
      currency: string;                 // "USD", "EUR", etc.
    }>;
    
    format_ids: Array<{                 // Supported creative formats
      agent_url: string;
      id: string;
    }>;
    
    targeting?: {                       // Available targeting options
      geo?: {
        supported_types: string[];
        available_codes: string[];
      };
      demographics?: {
        age_ranges: boolean;
        genders: boolean;
        income_brackets: boolean;
      };
      behavioral?: {
        interests: string[];
        purchase_intent: string[];
      };
      contextual?: {
        keywords: boolean;
        categories: string[];
      };
    };
    
    inventory_estimate?: {              // Estimated reach
      min_impressions?: number;
      max_impressions?: number;
      audience_size?: number;
    };
    
    requirements?: {                    // Product requirements
      min_budget?: number;
      min_duration_days?: number;
      creative_review_required?: boolean;
      brand_safety_review?: boolean;
    };
  }>;
  
  total_count: number;                  // Total matching products
  has_more: boolean;                    // More results available
}
```

### Example Requests

**Basic product discovery**:
```javascript
const result = await agent.getProducts({
  brief: 'Premium video inventory for luxury automotive brand',
  brand_manifest: {
    url: 'https://lexus.com'
  }
});

result.products.forEach(product => {
  console.log(`${product.name}: ${product.description}`);
  console.log(`Channels: ${product.channels.join(', ')}`);
  console.log(`Pricing: ${JSON.stringify(product.pricing_options)}`);
});
```

**Filtered discovery**:
```javascript
const result = await agent.getProducts({
  brief: 'Tech startup brand awareness campaign targeting developers',
  brand_manifest: {
    name: 'Acme Corp',
    url: 'https://acme.com',
    tagline: 'Building the future of cloud infrastructure'
  },
  filters: {
    channels: ['display', 'video'],
    budget_range: { min: 10000, max: 50000 },
    delivery_type: 'guaranteed',
    start_date: '2026-02-01',
    end_date: '2026-03-31'
  }
});
```

### Brief Writing Best Practices

Write detailed, specific briefs for better matches:

**Good briefs**:
- "Premium video inventory for luxury automotive brand targeting high-income professionals aged 35-54 in major metros. Focus on brand awareness with completion rates above 70%."
- "Display and native advertising for DTC fashion brand launching spring collection. Target women 25-40 interested in sustainable fashion. Need viewability above 80%."
- "Connected TV campaign for streaming service targeting cord-cutters and millennials. Geographic focus on top 20 DMAs. Minimum 30-second completion required."

**Avoid vague briefs**:
- "video ads"
- "need advertising"
- "display campaign"

Include in briefs:
1. **Channel preferences** (display, video, CTV, audio, etc.)
2. **Target audience** (demographics, interests, behaviors)
3. **Campaign goals** (awareness, consideration, conversion)
4. **Geographic focus** (markets, regions, DMAs)
5. **Performance expectations** (completion rates, viewability, etc.)

---

## list_creative_formats

**Purpose**: View supported creative format specifications.

**Response Time**: ~1 second

**Authentication**: Not required (public endpoint)

### Request Schema

```typescript
{
  format_types?: string[];              // Filter to specific types (e.g., ["video", "display"])
  channels?: string[];                  // Filter by channel
  limit?: number;                       // Max results to return
}
```

### Response Schema

```typescript
{
  formats: Array<{
    format_id: {
      agent_url: string;                // Creative agent URL
      id: string;                       // Format identifier
    };
    
    name: string;                       // Human-readable name
    description?: string;               // Format description
    
    format_type: string;                // "video", "display", "audio", etc.
    channels: string[];                 // Applicable channels
    
    specifications: {
      // For display/image formats
      width?: number;
      height?: number;
      max_file_size_kb?: number;
      aspect_ratio?: string;
      
      // For video formats
      duration_ms?: number;
      min_duration_ms?: number;
      max_duration_ms?: number;
      video_codec?: string[];
      audio_codec?: string[];
      
      // For audio formats
      audio_duration_ms?: number;
      audio_bitrate_kbps?: number;
      
      // Common specs
      supported_mime_types?: string[];
      max_bitrate_kbps?: number;
    };
    
    asset_schema: {                     // Required assets structure
      [key: string]: {
        type: string;                   // "video", "image", "html", etc.
        required: boolean;
        description?: string;
      };
    };
  }>;
  
  total_count: number;
}
```

### Example Request

```javascript
const formats = await agent.listCreativeFormats({
  format_types: ['video', 'display']
});

formats.formats.forEach(format => {
  console.log(`${format.name} (${format.format_id.id})`);
  console.log(`Specs: ${JSON.stringify(format.specifications)}`);
  console.log(`Assets: ${Object.keys(format.asset_schema).join(', ')}`);
});
```

### Standard Format IDs

Common IAB standard formats from `https://creative.adcontextprotocol.org`:

**Display**:
- `display_300x250` - Medium Rectangle
- `display_728x90` - Leaderboard
- `display_160x600` - Wide Skyscraper
- `display_300x600` - Half Page
- `display_970x250` - Billboard

**Video**:
- `video_standard_15s` - 15 second pre-roll
- `video_standard_30s` - 30 second pre-roll
- `video_standard_60s` - 60 second mid-roll

**Native**:
- `native_standard` - Standard native ad unit

---

## create_media_buy

**Purpose**: Create an advertising campaign from selected products.

**Response Time**: Minutes to days (may require human approval)

**Authentication**: Required

### Request Schema

```typescript
{
  buyer_ref: string;                    // Your unique campaign identifier
  
  brand_manifest: {                     // Brand context (URL or inline)
    url?: string;
    name?: string;
    // ... full brand manifest fields
  };
  
  packages: Array<{
    buyer_ref: string;                  // Your unique package identifier
    product_id: string;                 // From get_products response
    pricing_option_id: string;          // From product's pricing_options
    
    budget: number;                     // Package budget in dollars
    bid_price?: number;                 // Required for auction pricing
    
    targeting_overlay?: {               // Additional targeting constraints
      geo?: {
        included?: string[];            // DMA/region codes to include
        excluded?: string[];            // DMA/region codes to exclude
      };
      demographics?: {
        age_ranges?: Array<{
          min?: number;
          max?: number;
        }>;
        genders?: string[];             // ["M", "F", "O"]
        income_brackets?: string[];
      };
      behavioral?: {
        interests?: string[];
        purchase_intent?: string[];
      };
      contextual?: {
        keywords?: string[];
        categories?: string[];          // IAB categories
      };
    };
    
    creative_ids?: string[];            // Assign existing creatives
    creatives?: Array<{                 // Inline creative definitions
      creative_id: string;
      format_id: {
        agent_url: string;
        id: string;
      };
      assets: object;                   // Format-specific assets
    }>;
    
    frequency_cap?: {
      impressions: number;
      time_unit: string;                // "hour", "day", "week"
      time_count: number;
    };
  }>;
  
  start_time: {
    type: "asap" | "scheduled";
    datetime?: string;                  // ISO 8601 (if scheduled)
  };
  
  end_time: string;                     // ISO 8601 datetime
  
  optimization_goal?: string;           // "impressions", "clicks", "conversions"
  pacing?: string;                      // "even", "asap"
}
```

### Response Schema

```typescript
{
  media_buy_id: string;                 // Created campaign identifier
  status: string;                       // "pending", "active", "rejected", etc.
  
  packages: Array<{
    package_id: string;                 // Created package identifier
    buyer_ref: string;                  // Your package reference
    status: string;
  }>;
  
  created_at: string;                   // ISO 8601 timestamp
  
  // If status is "pending"
  task_id?: string;                     // For tracking approval status
  approval_url?: string;                // Human approval URL (if required)
  estimated_approval_time_hours?: number;
  
  // If status is "rejected"
  rejection_reasons?: Array<{
    field?: string;
    message: string;
    code: string;
  }>;
}
```

### Example Requests

**Basic campaign creation**:
```javascript
const campaign = await agent.createMediaBuy({
  buyer_ref: 'campaign-2026-q1-tech-launch',
  brand_manifest: {
    url: 'https://startup.com'
  },
  packages: [
    {
      buyer_ref: 'pkg-display-001',
      product_id: 'premium_display',
      pricing_option_id: 'cpm-standard',
      budget: 10000
    }
  ],
  start_time: { type: 'asap' },
  end_time: '2026-03-31T23:59:59Z'
});

console.log(`Campaign ID: ${campaign.media_buy_id}`);
console.log(`Status: ${campaign.status}`);

if (campaign.status === 'pending') {
  console.log(`Approval required. Task ID: ${campaign.task_id}`);
}
```

**Campaign with targeting and creatives**:
```javascript
const campaign = await agent.createMediaBuy({
  buyer_ref: 'campaign-luxury-auto-q1',
  brand_manifest: {
    url: 'https://lexus.com',
    name: 'Lexus'
  },
  packages: [
    {
      buyer_ref: 'pkg-video-premium',
      product_id: 'premium_video_30s',
      pricing_option_id: 'cpm-auction',
      budget: 50000,
      bid_price: 25.00,
      
      targeting_overlay: {
        geo: {
          included: ['US-CA', 'US-NY', 'US-FL'],
          excluded: []
        },
        demographics: {
          age_ranges: [{ min: 35, max: 54 }],
          genders: ['M', 'F'],
          income_brackets: ['100k+']
        },
        behavioral: {
          interests: ['luxury_automotive', 'technology'],
          purchase_intent: ['automotive']
        }
      },
      
      creatives: [
        {
          creative_id: 'lexus_es_30s_v1',
          format_id: {
            agent_url: 'https://creative.adcontextprotocol.org',
            id: 'video_standard_30s'
          },
          assets: {
            video: {
              url: 'https://cdn.lexus.com/ads/es_30s.mp4',
              width: 1920,
              height: 1080,
              duration_ms: 30000
            }
          }
        }
      ],
      
      frequency_cap: {
        impressions: 3,
        time_unit: 'day',
        time_count: 1
      }
    }
  ],
  start_time: {
    type: 'scheduled',
    datetime: '2026-02-01T00:00:00Z'
  },
  end_time: '2026-03-31T23:59:59Z',
  optimization_goal: 'impressions',
  pacing: 'even'
});
```

### Important Notes

1. **Status handling**: Always check `status` field. `pending` means awaiting approval.
2. **Buyer references**: Use descriptive, unique values for tracking
3. **Targeting is additive**: Your overlay + product targeting = final targeting
4. **Creative validation**: Ensure creatives match format requirements
5. **Budget minimums**: Check product `requirements.min_budget`
6. **Auction pricing**: Must include `bid_price` for auction pricing models

---

## update_media_buy

**Purpose**: Modify an existing campaign (budget, targeting, status, etc.).

**Response Time**: Minutes to days (may require human approval)

**Authentication**: Required

### Request Schema

```typescript
{
  media_buy_id: string;                 // Campaign to update
  
  updates: {
    status?: string;                    // "active", "paused", "cancelled"
    
    budget_change?: number;             // Add/subtract from total budget
    end_time?: string;                  // Extend/shorten campaign
    
    targeting?: {                       // Update targeting (replaces existing)
      geo?: object;
      demographics?: object;
      behavioral?: object;
      contextual?: object;
    };
    
    optimization_goal?: string;         // Change optimization
    pacing?: string;                    // Change pacing strategy
    
    package_updates?: Array<{
      package_id: string;
      budget_change?: number;
      status?: string;
      targeting_overlay?: object;
      creative_ids?: string[];          // Reassign creatives
    }>;
  };
}
```

### Response Schema

```typescript
{
  media_buy_id: string;
  status: string;                       // Current campaign status
  
  updated_at: string;                   // ISO 8601 timestamp
  
  // If update requires approval
  task_id?: string;
  approval_url?: string;
  
  // If update was rejected
  rejection_reasons?: Array<{
    field?: string;
    message: string;
    code: string;
  }>;
}
```

### Example Requests

**Pause campaign**:
```javascript
await agent.updateMediaBuy({
  media_buy_id: 'mb_abc123',
  updates: {
    status: 'paused'
  }
});
```

**Increase budget**:
```javascript
await agent.updateMediaBuy({
  media_buy_id: 'mb_abc123',
  updates: {
    budget_change: 5000  // Add $5000 to campaign
  }
});
```

**Extend campaign and update targeting**:
```javascript
await agent.updateMediaBuy({
  media_buy_id: 'mb_abc123',
  updates: {
    end_time: '2026-04-30T23:59:59Z',
    targeting: {
      geo: {
        included: ['US-CA', 'US-NY', 'US-TX']  // Add Texas
      }
    }
  }
});
```

**Update specific package**:
```javascript
await agent.updateMediaBuy({
  media_buy_id: 'mb_abc123',
  updates: {
    package_updates: [
      {
        package_id: 'pkg_xyz789',
        budget_change: 2500,
        creative_ids: ['creative_001', 'creative_002']  // Swap creatives
      }
    ]
  }
});
```

---

## sync_creatives

**Purpose**: Upload and synchronize creative assets with the agent.

**Response Time**: Minutes to days (may require review/approval)

**Authentication**: Required

### Request Schema

```typescript
{
  creatives: Array<{
    creative_id: string;                // Your unique creative identifier
    name: string;                       // Human-readable name
    
    format_id: {
      agent_url: string;
      id: string;
    };
    
    assets: {                           // Format-specific asset structure
      video?: {
        url: string;
        width: number;
        height: number;
        duration_ms: number;
        mime_type?: string;
      };
      image?: {
        url: string;
        width: number;
        height: number;
        mime_type?: string;
      };
      html?: {
        content: string;
        width: number;
        height: number;
      };
      // ... other asset types
    };
    
    click_through_url?: string;
    tracking_pixels?: string[];
    
    status?: string;                    // "active", "archived"
  }>;
  
  assignments?: {                       // Map creative_id to package IDs
    [creative_id: string]: string[];
  };
  
  dry_run?: boolean;                    // Preview changes without applying
  delete_missing?: boolean;             // Archive creatives not in this sync
}
```

### Response Schema

```typescript
{
  synced_creatives: Array<{
    creative_id: string;
    status: string;                     // "synced", "pending_review", "rejected"
    
    // If pending review
    task_id?: string;
    review_url?: string;
    
    // If rejected
    rejection_reasons?: Array<{
      field?: string;
      message: string;
      code: string;
    }>;
  }>;
  
  assignments_updated: boolean;
  deleted_creatives?: string[];         // IDs of archived creatives
}
```

### Example Requests

**Upload video creative**:
```javascript
await agent.syncCreatives({
  creatives: [
    {
      creative_id: 'brand_hero_30s',
      name: 'Brand Hero Video 30s',
      format_id: {
        agent_url: 'https://creative.adcontextprotocol.org',
        id: 'video_standard_30s'
      },
      assets: {
        video: {
          url: 'https://cdn.brand.com/hero_30s.mp4',
          width: 1920,
          height: 1080,
          duration_ms: 30000,
          mime_type: 'video/mp4'
        }
      },
      click_through_url: 'https://brand.com/products',
      tracking_pixels: [
        'https://analytics.brand.com/pixel?id=123'
      ]
    }
  ]
});
```

**Upload and assign to packages**:
```javascript
await agent.syncCreatives({
  creatives: [
    {
      creative_id: 'display_300x250_v1',
      name: 'Display Banner 300x250',
      format_id: {
        agent_url: 'https://creative.adcontextprotocol.org',
        id: 'display_300x250'
      },
      assets: {
        image: {
          url: 'https://cdn.brand.com/banner.jpg',
          width: 300,
          height: 250,
          mime_type: 'image/jpeg'
        }
      }
    },
    {
      creative_id: 'display_728x90_v1',
      name: 'Display Leaderboard 728x90',
      format_id: {
        agent_url: 'https://creative.adcontextprotocol.org',
        id: 'display_728x90'
      },
      assets: {
        image: {
          url: 'https://cdn.brand.com/leaderboard.jpg',
          width: 728,
          height: 90,
          mime_type: 'image/jpeg'
        }
      }
    }
  ],
  assignments: {
    'display_300x250_v1': ['pkg-001', 'pkg-002'],
    'display_728x90_v1': ['pkg-001']
  }
});
```

**Dry run to preview changes**:
```javascript
const preview = await agent.syncCreatives({
  creatives: [...],
  assignments: {...},
  dry_run: true  // Preview without applying
});

console.log(`Would sync ${preview.synced_creatives.length} creatives`);
```

---

## list_creatives

**Purpose**: Query the creative library with filtering and search.

**Response Time**: ~1 second

**Authentication**: Required

### Request Schema

```typescript
{
  filters?: {
    status?: string[];                  // ["active", "archived"]
    format_types?: string[];            // ["video", "display"]
    creative_ids?: string[];            // Specific IDs to fetch
    search?: string;                    // Text search in name/description
  };
  
  sort_by?: string;                     // "created_at", "name", "updated_at"
  sort_order?: string;                  // "asc", "desc"
  
  limit?: number;                       // Max results (default 50)
  offset?: number;                      // Pagination offset
}
```

### Response Schema

```typescript
{
  creatives: Array<{
    creative_id: string;
    name: string;
    status: string;
    
    format_id: {
      agent_url: string;
      id: string;
    };
    
    format_type: string;                // "video", "display", etc.
    
    thumbnail_url?: string;             // Preview thumbnail
    
    created_at: string;                 // ISO 8601
    updated_at: string;
    
    assigned_packages?: string[];       // Package IDs using this creative
    
    performance_summary?: {             // Aggregate performance
      impressions: number;
      clicks: number;
      ctr: number;
    };
  }>;
  
  total_count: number;
  has_more: boolean;
}
```

### Example Requests

**List all active video creatives**:
```javascript
const result = await agent.listCreatives({
  filters: {
    status: ['active'],
    format_types: ['video']
  },
  sort_by: 'created_at',
  sort_order: 'desc',
  limit: 20
});

result.creatives.forEach(creative => {
  console.log(`${creative.name} (${creative.creative_id})`);
  console.log(`  Format: ${creative.format_id.id}`);
  console.log(`  Packages: ${creative.assigned_packages?.length || 0}`);
});
```

**Search by name**:
```javascript
const result = await agent.listCreatives({
  filters: {
    search: 'holiday campaign'
  }
});
```

**Paginate through all creatives**:
```javascript
let offset = 0;
const limit = 50;
let hasMore = true;

while (hasMore) {
  const result = await agent.listCreatives({
    limit,
    offset
  });
  
  // Process result.creatives
  
  hasMore = result.has_more;
  offset += limit;
}
```

---

## get_media_buy_delivery

**Purpose**: Retrieve performance metrics and delivery data for a campaign.

**Response Time**: ~60 seconds (data aggregation required)

**Authentication**: Required

### Request Schema

```typescript
{
  media_buy_id: string;                 // Campaign to query
  
  granularity?: string;                 // "hourly", "daily", "total"
  
  date_range?: {
    start: string;                      // YYYY-MM-DD
    end: string;                        // YYYY-MM-DD
  };
  
  dimensions?: string[];                // ["package", "creative", "geo", "device"]
  
  metrics?: string[];                   // Specific metrics to fetch
}
```

### Response Schema

```typescript
{
  media_buy_id: string;
  status: string;                       // Campaign status
  
  delivery: {
    impressions: number;
    clicks?: number;
    conversions?: number;
    
    spend: number;                      // Amount spent
    budget: number;                     // Total budget
    
    cpm?: number;                       // Cost per thousand
    cpc?: number;                       // Cost per click
    ctr?: number;                       // Click-through rate
    
    completion_rate?: number;           // Video completion rate
    viewability_rate?: number;          // Viewability percentage
    
    start_time: string;                 // ISO 8601
    end_time: string;
  };
  
  by_package?: Array<{
    package_id: string;
    buyer_ref: string;
    impressions: number;
    spend: number;
    // ... other metrics
  }>;
  
  by_creative?: Array<{
    creative_id: string;
    impressions: number;
    clicks?: number;
    ctr?: number;
    // ... other metrics
  }>;
  
  by_geo?: Array<{
    geo_code: string;                   // DMA/region code
    impressions: number;
    spend: number;
  }>;
  
  timeseries?: Array<{
    timestamp: string;                  // ISO 8601
    impressions: number;
    spend: number;
    // ... other metrics
  }>;
  
  pacing: {
    days_elapsed: number;
    days_total: number;
    percent_complete: number;
    
    spend_pacing: number;               // % of budget spent
    impression_pacing: number;          // % of impressions delivered
  };
}
```

### Example Requests

**Get overall campaign performance**:
```javascript
const delivery = await agent.getMediaBuyDelivery({
  media_buy_id: 'mb_abc123'
});

console.log(`Campaign Status: ${delivery.status}`);
console.log(`Impressions: ${delivery.delivery.impressions.toLocaleString()}`);
console.log(`Spend: $${delivery.delivery.spend.toLocaleString()}`);
console.log(`CPM: $${delivery.delivery.cpm?.toFixed(2)}`);
console.log(`Budget pacing: ${(delivery.pacing.spend_pacing * 100).toFixed(1)}%`);
```

**Get daily breakdown**:
```javascript
const delivery = await agent.getMediaBuyDelivery({
  media_buy_id: 'mb_abc123',
  granularity: 'daily',
  date_range: {
    start: '2026-01-01',
    end: '2026-01-31'
  }
});

delivery.timeseries?.forEach(day => {
  console.log(`${day.timestamp}: ${day.impressions} imps, $${day.spend}`);
});
```

**Get performance by package and creative**:
```javascript
const delivery = await agent.getMediaBuyDelivery({
  media_buy_id: 'mb_abc123',
  dimensions: ['package', 'creative']
});

console.log('Performance by Package:');
delivery.by_package?.forEach(pkg => {
  console.log(`  ${pkg.buyer_ref}: ${pkg.impressions} imps, $${pkg.spend}`);
});

console.log('\nPerformance by Creative:');
delivery.by_creative?.forEach(creative => {
  console.log(`  ${creative.creative_id}: CTR ${(creative.ctr * 100).toFixed(2)}%`);
});
```

**Monitor campaign pacing**:
```javascript
const delivery = await agent.getMediaBuyDelivery({
  media_buy_id: 'mb_abc123'
});

const pacing = delivery.pacing;
console.log(`Days ${pacing.days_elapsed} of ${pacing.days_total}`);
console.log(`Campaign ${(pacing.percent_complete * 100).toFixed(1)}% complete`);
console.log(`Budget ${(pacing.spend_pacing * 100).toFixed(1)}% spent`);
console.log(`Impressions ${(pacing.impression_pacing * 100).toFixed(1)}% delivered`);

// Alert if underpacing
if (pacing.spend_pacing < pacing.percent_complete - 0.1) {
  console.warn('⚠️ Campaign is underpacing - consider budget increase');
}
```

---

## Common Patterns

### Pattern 1: Campaign Health Check

```javascript
async function checkCampaignHealth(mediaBuyId) {
  const delivery = await agent.getMediaBuyDelivery({
    media_buy_id: mediaBuyId
  });
  
  const issues = [];
  
  // Check pacing
  const pacingDiff = delivery.pacing.spend_pacing - delivery.pacing.percent_complete;
  if (Math.abs(pacingDiff) > 0.15) {
    issues.push({
      type: 'pacing',
      severity: 'warning',
      message: `Campaign pacing off by ${(pacingDiff * 100).toFixed(1)}%`
    });
  }
  
  // Check performance
  if (delivery.delivery.ctr && delivery.delivery.ctr < 0.001) {
    issues.push({
      type: 'performance',
      severity: 'warning',
      message: `Low CTR: ${(delivery.delivery.ctr * 100).toFixed(3)}%`
    });
  }
  
  // Check viewability
  if (delivery.delivery.viewability_rate && delivery.delivery.viewability_rate < 0.7) {
    issues.push({
      type: 'quality',
      severity: 'error',
      message: `Low viewability: ${(delivery.delivery.viewability_rate * 100).toFixed(1)}%`
    });
  }
  
  return {
    status: delivery.status,
    health: issues.length === 0 ? 'healthy' : 'needs_attention',
    issues
  };
}
```

### Pattern 2: Budget Optimization

```javascript
async function optimizeBudgetAllocation(mediaBuyId) {
  const delivery = await agent.getMediaBuyDelivery({
    media_buy_id: mediaBuyId,
    dimensions: ['package']
  });
  
  // Rank packages by performance
  const ranked = delivery.by_package
    ?.map(pkg => ({
      ...pkg,
      efficiency: pkg.impressions / pkg.spend
    }))
    .sort((a, b) => b.efficiency - a.efficiency);
  
  console.log('Top performing packages:');
  ranked?.slice(0, 3).forEach((pkg, i) => {
    console.log(`${i + 1}. ${pkg.buyer_ref}: ${pkg.efficiency.toFixed(0)} imps/$`);
  });
  
  // Suggest reallocation
  const topPackage = ranked?.[0];
  const bottomPackage = ranked?.[ranked.length - 1];
  
  if (topPackage && bottomPackage) {
    const efficiencyDiff = topPackage.efficiency / bottomPackage.efficiency;
    if (efficiencyDiff > 2) {
      console.log(`\n💡 Consider reallocating budget from ${bottomPackage.buyer_ref} to ${topPackage.buyer_ref}`);
    }
  }
}
```

### Pattern 3: Creative A/B Testing

```javascript
async function analyzeCreativePerformance(mediaBuyId) {
  const delivery = await agent.getMediaBuyDelivery({
    media_buy_id: mediaBuyId,
    dimensions: ['creative']
  });
  
  if (!delivery.by_creative || delivery.by_creative.length < 2) {
    console.log('Need at least 2 creatives for comparison');
    return;
  }
  
  // Find winner
  const winner = delivery.by_creative.reduce((best, current) => {
    const currentScore = (current.ctr || 0) * (current.completion_rate || 1);
    const bestScore = (best.ctr || 0) * (best.completion_rate || 1);
    return currentScore > bestScore ? current : best;
  });
  
  console.log(`🏆 Winner: ${winner.creative_id}`);
  console.log(`   CTR: ${(winner.ctr * 100).toFixed(2)}%`);
  console.log(`   Completion: ${(winner.completion_rate * 100).toFixed(1)}%`);
  
  // Show all results
  console.log('\nAll creatives:');
  delivery.by_creative
    .sort((a, b) => (b.ctr || 0) - (a.ctr || 0))
    .forEach(creative => {
      const isWinner = creative.creative_id === winner.creative_id;
      console.log(`${isWinner ? '  🏆' : '    '} ${creative.creative_id}: CTR ${(creative.ctr * 100).toFixed(2)}%`);
    });
}
```

---

## Response Time Summary

| Task | Response Time | Reason |
| ------------------------ | --------------- | ----------------------------------------- |
| `get_adcp_capabilities` | ~1s | Simple database lookup |
| `list_creative_formats` | ~1s | Simple database lookup |
| `list_creatives` | ~1s | Simple database query |
| `get_products` | ~60s | AI/LLM processing for brief matching |
| `get_media_buy_delivery` | ~60s | Data aggregation and metric calculation |
| `create_media_buy` | Minutes-Days | May require human approval |
| `update_media_buy` | Minutes-Days | May require human approval |
| `sync_creatives` | Minutes-Days | Creative review and validation |

Always design for asynchronous operations and provide appropriate user feedback during processing.

### TARGETING.md

# Advanced Targeting Strategies

Comprehensive guide to audience targeting with AdCP.

**Official AdCP Documentation**: https://docs.adcontextprotocol.org  
**Targeting Documentation**: https://docs.adcontextprotocol.org/docs/media-buy/advanced-topics/targeting

This guide provides practical targeting strategies for AdCP campaigns. For the complete targeting specification, see the [official AdCP targeting documentation](https://docs.adcontextprotocol.org/docs/media-buy/advanced-topics/targeting).

## Overview

AdCP supports four targeting dimensions:
1. **Geographic** - Location-based targeting
2. **Demographic** - Age, gender, income
3. **Behavioral** - Interests, purchase intent, browsing history
4. **Contextual** - Keywords, content categories, topics

Targeting is **additive**: Product targeting + Your overlay = Final targeting

## Geographic Targeting

### Supported Types

```typescript
geo: {
  included?: string[];   // Locations to target
  excluded?: string[];   // Locations to exclude
}
```

### DMA Codes (Designated Market Areas)

Target specific US media markets:

```javascript
targeting_overlay: {
  geo: {
    included: [
      'US-NY',    // New York
      'US-LA',    // Los Angeles
      'US-CHI',   // Chicago
      'US-PHI',   // Philadelphia
      'US-DAL',   // Dallas-Fort Worth
      'US-SF',    // San Francisco-Oakland-San Jose
      'US-ATL',   // Atlanta
      'US-BOS',   // Boston
      'US-DC',    // Washington DC
      'US-HOU'    // Houston
    ]
  }
}
```

### State Targeting

Target entire US states:

```javascript
targeting_overlay: {
  geo: {
    included: ['US-CA', 'US-NY', 'US-TX', 'US-FL']
  }
}
```

### ZIP Code Targeting

Precise location targeting:

```javascript
targeting_overlay: {
  geo: {
    included: [
      'US-10001',  // Manhattan
      'US-10002',  // Manhattan
      'US-90210',  // Beverly Hills
      'US-94102'   // San Francisco
    ]
  }
}
```

### Country Targeting

International campaigns:

```javascript
targeting_overlay: {
  geo: {
    included: ['US', 'CA', 'GB', 'AU'],  // Multiple countries
    excluded: []
  }
}
```

### Geo Exclusions

Exclude specific locations:

```javascript
targeting_overlay: {
  geo: {
    included: ['US'],           // All US
    excluded: ['US-AK', 'US-HI'] // Exclude Alaska and Hawaii
  }
}
```

### Radius Targeting

Target around specific points (if supported by agent):

```javascript
targeting_overlay: {
  geo: {
    radius: {
      lat: 37.7749,
      lng: -122.4194,
      radius_km: 10,
      type: 'center'
    }
  }
}
```

## Demographic Targeting

### Age Ranges

Target specific age groups:

```javascript
targeting_overlay: {
  demographics: {
    age_ranges: [
      { min: 18, max: 24 },  // Gen Z
      { min: 25, max: 34 }   // Millennials
    ]
  }
}
```

**Common Age Segments**:
- 18-24: Gen Z
- 25-34: Millennials (younger)
- 35-44: Millennials (older)
- 45-54: Gen X
- 55-64: Baby Boomers (younger)
- 65+: Baby Boomers (older) / Silent Generation

### Gender Targeting

```javascript
targeting_overlay: {
  demographics: {
    genders: ['M', 'F', 'O']  // Male, Female, Other
  }
}
```

### Income Brackets

Target by household income:

```javascript
targeting_overlay: {
  demographics: {
    income_brackets: [
      '50k-75k',
      '75k-100k',
      '100k+'
    ]
  }
}
```

**Standard Income Brackets**:
- '0-25k': Low income
- '25k-50k': Lower-middle income
- '50k-75k': Middle income
- '75k-100k': Upper-middle income
- '100k+': High income
- '150k+': Very high income

### Household Composition

Target by family structure (if supported):

```javascript
targeting_overlay: {
  demographics: {
    household: {
      has_children: true,
      household_size: [3, 4, 5]
    }
  }
}
```

## Behavioral Targeting

### Interests

Target users based on interests:

```javascript
targeting_overlay: {
  behavioral: {
    interests: [
      'technology',
      'gaming',
      'travel',
      'fitness',
      'cooking',
      'fashion',
      'automotive',
      'real_estate'
    ]
  }
}
```

**Common Interest Categories**:
- **Technology**: tech_enthusiast, early_adopter, software, hardware
- **Lifestyle**: fitness, wellness, outdoor, travel, luxury
- **Entertainment**: gaming, movies, music, sports
- **Shopping**: fashion, beauty, home_decor, consumer_electronics
- **Finance**: investing, banking, cryptocurrency
- **Business**: entrepreneurship, b2b, professional_services

### Purchase Intent

Target users actively researching products:

```javascript
targeting_overlay: {
  behavioral: {
    purchase_intent: [
      'automotive',
      'consumer_electronics',
      'home_appliances',
      'travel_services',
      'financial_services'
    ]
  }
}
```

**High-Intent Categories**:
- Automotive (car shopping)
- Real estate (home buying)
- Consumer electronics
- Travel services
- Financial products
- Education/courses
- B2B software

### Life Events

Target users experiencing major life changes:

```javascript
targeting_overlay: {
  behavioral: {
    life_events: [
      'new_parent',
      'recently_moved',
      'job_change',
      'wedding',
      'graduation'
    ]
  }
}
```

### Website Visitors

Retarget your website visitors (requires pixel):

```javascript
targeting_overlay: {
  behavioral: {
    retargeting: {
      pixel_id: 'your-pixel-id',
      lookback_days: 30,
      pages_visited: ['/product/*', '/pricing']
    }
  }
}
```

## Contextual Targeting

### Keywords

Target based on page content:

```javascript
targeting_overlay: {
  contextual: {
    keywords: [
      'innovation',
      'technology',
      'artificial intelligence',
      'machine learning',
      'cloud computing'
    ]
  }
}
```

### IAB Categories

Target by standardized content categories:

```javascript
targeting_overlay: {
  contextual: {
    categories: [
      'IAB19',    // Technology & Computing
      'IAB13',    // Personal Finance
      'IAB3',     // Business
      'IAB20',    // Travel
      'IAB1'      // Arts & Entertainment
    ]
  }
}
```

**Common IAB Categories**:
- IAB1: Arts & Entertainment
- IAB2: Automotive
- IAB3: Business
- IAB4: Careers
- IAB5: Education
- IAB6: Family & Parenting
- IAB7: Health & Fitness
- IAB8: Food & Drink
- IAB9: Hobbies & Interests
- IAB10: Home & Garden
- IAB11: Law, Government & Politics
- IAB12: News
- IAB13: Personal Finance
- IAB14: Society
- IAB15: Science
- IAB16: Pets
- IAB17: Sports
- IAB18: Style & Fashion
- IAB19: Technology & Computing
- IAB20: Travel
- IAB21: Real Estate
- IAB22: Shopping
- IAB23: Religion & Spirituality
- IAB24: Uncategorized
- IAB25: Non-Standard Content
- IAB26: Illegal Content

### Content Safety

Exclude sensitive content:

```javascript
targeting_overlay: {
  contextual: {
    exclude_categories: [
      'IAB25-1',  // Profanity
      'IAB25-2',  // Hate Speech
      'IAB25-3',  // Violence
      'IAB25-4',  // Adult Content
      'IAB26'     // Illegal Content
    ]
  }
}
```

### Topic Targeting

Target specific topics or themes:

```javascript
targeting_overlay: {
  contextual: {
    topics: [
      'artificial_intelligence',
      'sustainable_energy',
      'electric_vehicles',
      'remote_work'
    ]
  }
}
```

## Advanced Targeting Strategies

### Strategy 1: Funnel-Based Targeting

Different targeting for awareness vs. conversion:

```javascript
// Awareness stage - broad targeting
const awarenessTargeting = {
  geo: {
    included: ['US']
  },
  demographics: {
    age_ranges: [{ min: 25, max: 54 }]
  },
  contextual: {
    categories: ['IAB19']  // Technology
  }
};

// Consideration stage - interest-based
const considerationTargeting = {
  geo: {
    included: ['US']
  },
  demographics: {
    age_ranges: [{ min: 25, max: 54 }]
  },
  behavioral: {
    interests: ['technology', 'software'],
    purchase_intent: ['software']
  }
};

// Conversion stage - retargeting
const conversionTargeting = {
  behavioral: {
    retargeting: {
      pixel_id: 'your-pixel-id',
      lookback_days: 14,
      pages_visited: ['/product/*', '/pricing']
    }
  }
};
```

### Strategy 2: Multi-Persona Targeting

Create separate packages for different personas:

```javascript
const campaign = await agent.createMediaBuy({
  buyer_ref: 'multi-persona-campaign',
  brand_manifest: { url: 'https://brand.com' },
  packages: [
    // Tech Enthusiast Persona
    {
      buyer_ref: 'pkg-tech-enthusiasts',
      product_id: 'product_001',
      pricing_option_id: 'cpm-standard',
      budget: 15000,
      targeting_overlay: {
        demographics: {
          age_ranges: [{ min: 25, max: 44 }],
          genders: ['M', 'F']
        },
        behavioral: {
          interests: ['technology', 'early_adopter', 'gadgets']
        }
      }
    },
    // Business Professional Persona
    {
      buyer_ref: 'pkg-business-pros',
      product_id: 'product_001',
      pricing_option_id: 'cpm-standard',
      budget: 15000,
      targeting_overlay: {
        demographics: {
          age_ranges: [{ min: 30, max: 54 }],
          income_brackets: ['100k+']
        },
        behavioral: {
          interests: ['business', 'professional_development'],
          purchase_intent: ['b2b_software']
        }
      }
    },
    // Startup Founder Persona
    {
      buyer_ref: 'pkg-founders',
      product_id: 'product_001',
      pricing_option_id: 'cpm-standard',
      budget: 10000,
      targeting_overlay: {
        demographics: {
          age_ranges: [{ min: 25, max: 44 }]
        },
        behavioral: {
          interests: ['entrepreneurship', 'startups', 'venture_capital']
        },
        contextual: {
          keywords: ['startup', 'founder', 'entrepreneur']
        }
      }
    }
  ],
  start_time: { type: 'asap' },
  end_time: '2026-12-31T23:59:59Z'
});
```

### Strategy 3: Geo-Conquesting

Target competitors' locations:

```javascript
targeting_overlay: {
  geo: {
    radius: [
      { lat: 37.7749, lng: -122.4194, radius_km: 2 },  // Competitor Store 1
      { lat: 37.8044, lng: -122.2712, radius_km: 2 },  // Competitor Store 2
      { lat: 37.3382, lng: -121.8863, radius_km: 2 }   // Competitor Store 3
    ]
  },
  behavioral: {
    interests: ['retail_shopping'],
    purchase_intent: ['consumer_electronics']
  }
}
```

### Strategy 4: Dayparting + Geo

Optimize by time and location:

```javascript
// Morning commute in major cities
const morningCommute = {
  geo: {
    included: ['US-NY', 'US-LA', 'US-CHI']
  },
  schedule: {
    hours: [6, 7, 8, 9],  // 6am-10am
    days: [1, 2, 3, 4, 5]  // Weekdays
  }
};

// Evening leisure nationwide
const eveningLeisure = {
  geo: {
    included: ['US']
  },
  schedule: {
    hours: [18, 19, 20, 21],  // 6pm-10pm
    days: [1, 2, 3, 4, 5, 6, 7]  // All week
  }
};
```

### Strategy 5: Lookalike Audiences

Target users similar to your best customers:

```javascript
targeting_overlay: {
  behavioral: {
    lookalike: {
      source_audience_id: 'best-customers',
      similarity: 0.8,  // 80% similarity
      size: 'balanced'  // 'narrow', 'balanced', 'broad'
    }
  }
}
```

## Targeting Validation

### Check Available Targeting

Always verify what targeting is supported:

```javascript
const capabilities = await agent.getAdcpCapabilities({});

console.log('Geo targeting:', capabilities.media_buy.execution.geo_targeting);
console.log('Supported types:', capabilities.media_buy.execution.geo_targeting.supported_types);
```

### Estimate Reach

Check audience size before launching:

```javascript
const products = await agent.getProducts({
  brief: 'Campaign with specific targeting',
  brand_manifest: { url: 'https://brand.com' }
});

products.products.forEach(product => {
  if (product.inventory_estimate) {
    console.log(`${product.name}:`);
    console.log(`  Estimated reach: ${product.inventory_estimate.min_impressions} - ${product.inventory_estimate.max_impressions} impressions`);
    console.log(`  Audience size: ${product.inventory_estimate.audience_size} users`);
  }
});
```

## Best Practices

### 1. Start Broad, Then Narrow

Begin with broader targeting and refine based on performance:

```javascript
// Week 1: Broad
{ age_ranges: [{ min: 25, max: 54 }] }

// Week 2: Based on data, narrow
{ age_ranges: [{ min: 30, max: 44 }] }
```

### 2. Layer Targeting Dimensions

Combine multiple targeting types:

```javascript
targeting_overlay: {
  geo: { included: ['US-CA'] },
  demographics: { age_ranges: [{ min: 25, max: 44 }] },
  behavioral: { interests: ['technology'] },
  contextual: { categories: ['IAB19'] }
}
```

### 3. Test One Dimension at a Time

Isolate targeting variables for testing:

```javascript
// Package A: Geo only
{ geo: { included: ['US-CA'] } }

// Package B: Demo only
{ demographics: { age_ranges: [{ min: 25, max: 44 }] } }

// Package C: Both
{ 
  geo: { included: ['US-CA'] },
  demographics: { age_ranges: [{ min: 25, max: 44 }] }
}
```

### 4. Monitor Performance by Dimension

Analyze delivery by targeting dimension:

```javascript
const delivery = await agent.getMediaBuyDelivery({
  media_buy_id: 'mb_abc123',
  dimensions: ['geo', 'demographics']
});

// See which locations perform best
delivery.by_geo?.forEach(geo => {
  console.log(`${geo.geo_code}: CTR ${(geo.ctr * 100).toFixed(2)}%`);
});
```

### 5. Exclude Underperformers

Use exclusions to improve efficiency:

```javascript
targeting_overlay: {
  geo: {
    included: ['US'],
    excluded: ['US-WY', 'US-VT']  // Exclude low-performing states
  }
}
```

## Summary

Effective targeting requires:
1. **Understanding your audience** - Demographics, interests, behaviors
2. **Product targeting alignment** - Check what products already target
3. **Layering dimensions** - Combine geo, demo, behavioral, contextual
4. **Testing and optimization** - Start broad, refine based on data
5. **Performance monitoring** - Track by dimension and optimize

Use AdCP's flexible targeting system to reach the right audience at the right time with the right message.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "edyyy62",
  "slug": "adcp-advertising",
  "displayName": "Ad Context Protocol (AdCP) Advertising",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769871071438,
    "commit": "https://github.com/clawdbot/skills/commit/e1376c8b50bde2f6bb85a258ef4823b9dce69a90"
  },
  "history": []
}
```

