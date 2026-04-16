---
name: Influencer
description: Create, manage, and scale AI-generated virtual influencers with consistent characters, multi-platform content, and monetization workflows.
---

## Workspace Structure

Each influencer lives in a dedicated folder:
```
~/influencers/
├── {persona-slug}/
│   ├── identity.md        # Name, niche, voice, personality
│   ├── reference/         # Base images for consistency
│   │   ├── face-ref-1.png
│   │   └── style-guide.md
│   ├── content/
│   │   ├── photos/        # Generated images by date
│   │   └── videos/        # Generated videos by date
│   ├── captions.md        # Caption templates, hashtags
│   ├── schedule.md        # Posting schedule
│   └── analytics.md       # Performance tracking
└── tools.md               # Configured generation tools
```

---

## Quick Reference

| Task | Load |
|------|------|
| Create new persona (identity, niche, aesthetics) | `persona.md` |
| Generate consistent photos | `image-gen.md` |
| Generate videos (talking head, lifestyle) | `video-gen.md` |
| Voice and audio (TTS, voice cloning) | `voice.md` |
| Content strategy and captions | `content.md` |
| Platform optimization (IG, TikTok, YT) | `platforms.md` |
| Monetization (brand deals, affiliates) | `monetization.md` |
| Legal and disclosure requirements | `compliance.md` |

---

## Persona Creation Checklist

Before generating any content:
- [ ] Define niche (fitness, lifestyle, tech, fashion, etc.)
- [ ] Create identity document (name, age, location, backstory)
- [ ] Generate 5-10 reference images for face consistency
- [ ] Define visual style (lighting, colors, settings)
- [ ] Create voice profile (if using TTS/videos)
- [ ] Draft personality guidelines for captions

---

## Character Consistency Rules

Maintaining the same face/body across all content is CRITICAL.

**For photos:**
1. Generate base reference set first (5-10 images, multiple angles)
2. Use IP-Adapter or InstantID for every generation
3. Same seed + similar prompt structure = more consistency
4. Quality check EVERY image before posting

**For videos:**
1. Use face-swap on real footage OR
2. Generate with character LoRA if trained OR
3. Talking head tools (HeyGen, D-ID) with reference image

---

## Content Generation Flow

1. **Plan** — Check schedule.md for what's needed today
2. **Generate** — Use appropriate tool (see image-gen.md or video-gen.md)
3. **Review** — Verify character consistency, quality
4. **Caption** — Write engaging copy matching persona voice
5. **Schedule** — Queue for optimal posting time
6. **Track** — Log in analytics.md after posting

---

## Common Patterns

| User says | Agent does |
|-----------|------------|
| "Create new influencer" | Run persona creation flow, set up workspace |
| "Generate photos for today" | Check schedule, generate with consistency refs |
| "Make a TikTok video" | Generate 9:16 video with talking head or lifestyle footage |
| "Write captions for these" | Draft captions matching persona voice + niche hashtags |
| "How is she performing?" | Summarize analytics.md, suggest improvements |
| "Add brand deal content" | Generate sponsored content with disclosure |

---

## Tool Configuration

Store active tools in `~/influencers/tools.md`:

```markdown
## Active Tools
- Image: Nano Banana Pro (Gemini)
- Video: Kling / Runway
- Voice: ElevenLabs (voice_id: xxx)
- Lip Sync: HeyGen
```

Update when switching providers. All generation scripts read from here.

## [Additional Markdown]

### compliance.md

# Legal & Compliance for AI Influencers

## ⚠️ Critical Disclosure Requirements

### FTC Guidelines (USA)
AI-generated influencers MUST disclose:
- **#AIGenerated** or **#VirtualInfluencer** in visible location
- **Clear statement** that content is AI-generated
- **Sponsored content** disclosed same as human influencers

**Placement rules:**
- Beginning of caption (not buried)
- In video itself (not just description)
- Visible without clicking "more"

### EU AI Act (Europe)
- AI-generated content must be labeled
- Deepfakes require clear identification
- More stringent than US requirements

### Platform Requirements

| Platform | Requirement |
|----------|-------------|
| TikTok | Label AI-generated content, no deceptive AI |
| Instagram | Disclosure in posts, Stories exempt for now |
| YouTube | Check "altered/synthetic" in upload if applicable |
| Twitter/X | No specific AI disclosure yet (subject to change) |

---

## What IS and ISN'T Allowed

### ✅ Allowed
- Creating fictional AI personas
- AI-generated lifestyle content
- Sponsored posts with proper disclosure
- Educational content
- Entertainment content

### ❌ Prohibited
- Claiming AI influencer is a real person
- Using real person's likeness without consent
- Generating content that impersonates public figures
- Age-restricted content without verification
- Misleading claims about products (same as real influencers)

---

## Face/Likeness Rules

### Using Generated Faces
✅ Safe — fully AI-generated faces with no resemblance to real people
✅ Safe — licensed stock model faces as reference
⚠️ Risky — faces that closely resemble celebrities
❌ Illegal — using real person's face without consent

### Training Data Considerations
- Don't train LoRAs on copyrighted images without license
- Don't train on real people without consent
- Keep records of what data was used

---

## Sponsored Content Rules

AI influencers follow SAME rules as human influencers:

1. **#Ad or #Sponsored** clearly visible
2. **"Paid partnership"** tag if available
3. **No fake reviews** or misleading claims
4. **Material connection** must be disclosed
5. **FTC Endorsement Guidelines** fully apply

---

## Copyright & IP

### Your Content
- You own generated images (check tool TOS)
- Scripts you write are yours
- Voice clones: depends on source audio rights

### Third-Party Content
- Music: must be licensed or royalty-free
- Stock footage: verify license covers AI/synthetic use
- Brands: get permission before using logos

### Platform TOS
Each platform has specific AI content rules:
- TikTok: no deceptive synthetic media
- Instagram: may require AI labels
- YouTube: must label synthetic content in certain cases

---

## Age-Related Content

### Minor Personas
⚠️ HIGH RISK — Do not create AI influencers that appear to be minors
- Legal issues across all jurisdictions
- Platform bans likely
- Reputational damage

### Adult Content
- Age verification required on platforms that allow it
- Many AI tools prohibit adult content generation
- Higher legal scrutiny

---

## Jurisdiction Considerations

AI influencer laws vary by country:

| Region | Strictness | Key Requirements |
|--------|------------|------------------|
| USA | Medium | FTC disclosure |
| EU | High | AI Act labeling |
| UK | Medium | ASA guidelines |
| China | Very High | AI registration |
| Japan | Low | Few specific rules |

**Best practice:** Follow the strictest rules (EU) to be safe globally.

---

## Documentation to Keep

Maintain records for each AI influencer:

1. **Creation documentation**
   - How face was generated
   - Training data sources
   - Voice clone source audio

2. **Disclosure evidence**
   - Screenshots of disclosures
   - Copy of all sponsored posts

3. **License documentation**
   - Tool licenses (Midjourney, ElevenLabs, etc.)
   - Music licenses
   - Stock asset licenses

---

## Risk Mitigation Checklist

For every post:
- [ ] AI disclosure present and visible
- [ ] No real person's likeness used
- [ ] Sponsored content disclosed if applicable
- [ ] Claims are truthful and verifiable
- [ ] Music/assets properly licensed
- [ ] Age-appropriate content
- [ ] Platform TOS compliant

---

## When in Doubt

1. **Add more disclosure**, not less
2. **Consult legal counsel** for commercial operations
3. **Check platform updates** (rules change frequently)
4. **Document everything** (shows good faith if issues arise)

### content.md

# Content Strategy for AI Influencers

## Content Pillars

Every influencer needs 3-4 content pillars:

| Pillar Type | Purpose | % of Content |
|-------------|---------|--------------|
| **Educational** | Establish authority | 30-40% |
| **Entertaining** | Engagement, shares | 30-40% |
| **Personal** | Build connection | 20-30% |
| **Promotional** | Monetization | 10-20% |

**Example (Fitness Influencer):**
- Educational: Workout tips, nutrition facts
- Entertaining: Transformation content, challenges
- Personal: "Day in my life", struggles, wins
- Promotional: Supplement reviews, program launches

---

## Caption Templates

### Hook Types
```
"Stop doing [thing] wrong..."
"The truth about [topic] that no one talks about"
"I was today years old when I learned..."
"POV: you finally [desired outcome]"
"Unpopular opinion: [controversial take]"
"[Number] things I wish I knew before [action]"
```

### Educational Post
```
[Hook that identifies pain point]

Here's what actually works:

1. [First tip with explanation]
2. [Second tip with explanation]
3. [Third tip with explanation]

Save this for later! ✨

#[niche] #[subtopic] #tips
```

### Personal/Story Post
```
Real talk for a sec... 💭

[Vulnerable opening about struggle/experience]

[What you learned/how you overcame]

[Encouraging message to audience]

Anyone else been through this? Drop a 🙋 below

#[niche] #reallife #motivation
```

### Promotional Post (with disclosure)
```
#ad | Partnering with @brand

[Genuine hook about the product]

[Your experience using it]

[Specific benefit that resonates with audience]

[CTA: Link in bio / Use code X for discount]

#[brand] #[niche] #sponsored
```

---

## Hashtag Strategy

### Structure
```
5 high-volume hashtags (1M+ posts)
10 medium-volume (100K-1M)
5 niche-specific (10K-100K)
3-5 branded/custom
```

### Research Process
1. Search competitors' successful posts
2. Check hashtag volumes on platform
3. Mix trending + evergreen tags
4. Create branded hashtag for community

### Avoid
- Banned/restricted hashtags
- Irrelevant high-volume tags
- Only broad hashtags

---

## Content Calendar Template

Store in `schedule.md`:

```markdown
# Week of [Date]

## Monday
- **Type:** Educational
- **Topic:** [specific topic]
- **Platform:** IG + TikTok
- **Time:** 11am ET
- **Assets needed:** Image + caption

## Tuesday
- **Type:** Personal
- **Topic:** Story time about [experience]
- **Platform:** TikTok only
- **Time:** 6pm ET
- **Assets needed:** Talking head video

[Continue for week...]
```

---

## Posting Frequency by Platform

| Platform | Minimum | Optimal | Maximum |
|----------|---------|---------|---------|
| TikTok | 1/day | 2-3/day | 5/day |
| IG Feed | 3/week | 1/day | 2/day |
| IG Stories | 3/day | 5-10/day | 15/day |
| IG Reels | 3/week | 1/day | 3/day |
| YouTube Shorts | 3/week | 1/day | 3/day |
| YouTube Long | 1/week | 2/week | 5/week |
| Twitter/X | 3/day | 5-10/day | 20/day |

---

## Engagement Tactics

### Increase Comments
- Ask questions in caption
- "Comment [word] for [thing]"
- "Which one are you? A or B?"
- Controversial takes that invite debate

### Increase Saves
- Valuable tips/tutorials
- "Save this for later"
- Lists and templates
- Reference content

### Increase Shares
- Relatable content
- Humor
- "Tag someone who..."
- Controversial opinions

---

## Trending Content Adaptation

When a trend appears:

1. **Assess fit** — Does it match persona?
2. **Speed matters** — Post within 24-48 hours
3. **Add unique spin** — Don't copy exactly
4. **Use trending audio** (TikTok/Reels)
5. **Maintain brand** — Stay in character

---

## Content Repurposing

One piece of content → Multiple platforms:

```
Long YouTube video
  → Cut into 5 Shorts
  → Extract 10 quotes for Twitter
  → Create carousel from key points
  → Pull audio for podcast
```

---

## Performance Tracking

Log in `analytics.md`:

```markdown
# Week of [Date]

## Top Performer
- **Post:** [link/description]
- **Views:** X
- **Engagement:** X%
- **Why it worked:** [analysis]

## Learning
- [What to do more of]
- [What to stop doing]
- [Tests to run next week]

## Metrics
| Metric | This Week | Last Week | Change |
|--------|-----------|-----------|--------|
| Followers | | | |
| Avg views | | | |
| Engagement rate | | | |
| Profile visits | | | |
```

---

## Content Ideas Generator

When stuck, generate content around:

1. **Myths** — "5 myths about [niche] busted"
2. **Mistakes** — "Biggest mistakes I made..."
3. **Tools** — "My [number] favorite [tools]"
4. **Day in life** — "What I actually do in a day"
5. **Transformations** — Before/after anything
6. **Reactions** — React to trending topics
7. **Duets/Stitches** — Respond to viral content
8. **Q&A** — Answer audience questions
9. **Tutorials** — Step-by-step how-tos
10. **Hot takes** — Controversial opinions

### image-gen.md

# Image Generation for AI Influencers

## Character Consistency Methods

### Method 1: IP-Adapter / InstantID (Recommended)

Use reference image(s) to maintain face consistency:

```
# ComfyUI workflow or API call
Input: reference_face.png + prompt
Output: new image with same face, different scene/pose
```

**Best tools:**
- ComfyUI + IP-Adapter node
- InstantID (open source, very consistent)
- PhotoMaker (good for style transfer)

### Method 2: LoRA Training (Most Consistent)

Train a custom model on your character:
1. Generate 20-50 high-quality reference images
2. Caption each with "sks person" or trigger word
3. Train LoRA (15-30 min on good GPU)
4. Use LoRA in all future generations

**Training services:**
- CivitAI training
- Replicate LoRA trainer
- Local training (kohya_ss)

### Method 3: Face Swap (Quick Fix)

Generate any image, then swap face from reference:
- InsightFace / ReSwapper
- FaceApp (simpler, less control)
- Roop (open source)

**Use for:** Fixing inconsistent generations, matching face to specific poses.

---

## Recommended Image Tools

| Tool | Best For | Consistency | Quality |
|------|----------|-------------|---------|
| **Nano Banana Pro** | Quick generation | Medium (use refs) | Very High |
| **Flux Pro** | Photorealism | High with LoRA | Very High |
| **Midjourney** | Artistic styles | Medium | Very High |
| **Stable Diffusion + LoRA** | Full control | Very High | High |
| **Leonardo AI** | Ease of use | Medium | High |

---

## Prompt Structure for Consistency

Always include these elements:

```
[trigger word if using LoRA], [character description], [pose/action], [setting], [lighting], [camera angle], [quality tags]
```

**Example:**
```
sks_emma, 25 year old woman with auburn hair and green eyes, doing yoga pose, modern minimalist apartment, soft natural lighting from window, medium shot, professional photography, 4K, sharp focus
```

---

## Content Types & Prompts

### Lifestyle Photo
```
[name] sitting at a trendy café, holding coffee cup, candid moment, warm lighting, bokeh background, Instagram aesthetic
```

### Fitness Photo
```
[name] at gym, [exercise name], athletic wear, motivated expression, gym lighting with natural light, action shot
```

### Fashion Photo
```
[name] wearing [outfit description], street style, [city location], golden hour lighting, full body shot, fashion photography
```

### Portrait/Selfie
```
Close up portrait of [name], [expression], [setting], natural lighting, iPhone photo aesthetic, casual
```

---

## Quality Control Checklist

Before posting ANY generated image:

- [ ] Face matches reference images
- [ ] No extra fingers/limbs/artifacts
- [ ] Proportions correct
- [ ] Background makes sense
- [ ] Lighting consistent with setting
- [ ] No text/watermarks
- [ ] Resolution high enough for platform

---

## Batch Generation Workflow

For efficient content creation:

1. **Plan content calendar** (7-14 days ahead)
2. **Generate in batches** by setting/outfit:
   - "Gym week" - 10 fitness images same outfit
   - "Home vibes" - 10 apartment images
3. **Review all** before saving
4. **Name files** with date + type: `2026-02-12-gym-01.png`
5. **Reject bad generations** immediately

---

## Avoiding Detection

AI-generated images can be detected. Reduce risk:

1. **Add subtle imperfections** (not too perfect)
2. **Vary lighting** (not always studio perfect)
3. **Use realistic settings** (avoid fantasy/impossible)
4. **Post-process slightly** (minor adjustments in Lightroom)
5. **Mix with real elements** (real backgrounds when possible)

---

## Storage Organization

```
content/photos/
├── 2026-02/
│   ├── gym/
│   ├── lifestyle/
│   └── fashion/
├── drafts/           # Unpublished, approved
├── rejected/         # Didn't pass QC
└── scheduled/        # In posting queue
```

### monetization.md

# Monetization for AI Influencers

## Revenue Streams

| Stream | Difficulty | Revenue Potential | Time to First $ |
|--------|------------|-------------------|-----------------|
| Creator funds | Easy | Low | 1-3 months |
| Affiliate marketing | Easy | Medium | 1 month |
| Sponsored posts | Medium | High | 3-6 months |
| Digital products | Medium | Very High | 2-4 months |
| Merchandise | Hard | Medium | 6+ months |
| Subscriptions | Hard | High | 6+ months |

---

## Creator Fund Requirements

| Platform | Requirements | Est. Revenue |
|----------|--------------|--------------|
| TikTok Creator Fund | 10K followers, 100K views/30d | $0.02-0.04/1K views |
| YouTube Partner | 1K subs, 4K watch hours | $1-3/1K views |
| Instagram Bonuses | Invite only | Varies |
| Twitter/X | Premium subscriber | Tips only |

---

## Affiliate Marketing

### Getting Started
1. Join affiliate networks: Amazon Associates, ShareASale, Impact
2. Find brand-specific programs in your niche
3. Get unique tracking links
4. Integrate naturally into content

### Best Practices
- Only promote products that fit persona
- Show genuine use/results
- Always disclose (#affiliate, #ad)
- Track performance by product/platform

### Commission Structures
| Category | Typical Commission |
|----------|-------------------|
| Physical products | 3-10% |
| Software/SaaS | 20-40% |
| Digital courses | 30-50% |
| Financial products | $50-200 per signup |

---

## Sponsored Content

### Rate Calculation
```
Base rate = (Followers / 1000) × $10-20
Adjust for: engagement rate, niche, deliverables
```

**Example rates (10K followers):**
- Single post: $100-300
- Reel/TikTok: $150-500
- Story series: $200-400
- Package deal: $500-1000

### Pitch Template
```
Subject: Collaboration Opportunity - [Brand Name]

Hi [Name],

I'm [influencer name], a [niche] content creator with [followers] engaged followers on [platforms].

I've been a fan of [brand] and would love to explore a collaboration. My audience of [description] would be a great fit for [product].

Some stats:
- [X] average views per post
- [X]% engagement rate
- [demographics if relevant]

Would you be open to discussing a partnership?

[Link to media kit]

Best,
[Name]
```

### Negotiation Tips
- Start higher than your minimum
- Offer package deals for more content
- Usage rights cost extra
- Exclusivity costs extra
- Payment terms: 50% upfront standard

---

## Digital Products

### Product Ideas by Niche

| Niche | Products |
|-------|----------|
| Fitness | Workout programs, meal plans, coaching |
| Fashion | Style guides, lookbooks, personal styling |
| Tech | Courses, templates, tools |
| Finance | Budgeting templates, courses |
| Lifestyle | Planners, guides, memberships |

### Launch Strategy
1. Tease product for 1-2 weeks
2. Build waitlist
3. Launch with limited-time offer
4. Share testimonials/results
5. Evergreen funnel after launch

---

## Subscription/Membership

### Platform Options
| Platform | Best For | Cut |
|----------|----------|-----|
| Patreon | Exclusive content | 5-12% |
| Ko-fi | Tips + memberships | 0-5% |
| Substack | Newsletters | 10% |
| Gumroad | Products + memberships | 10% |
| Own site | Full control | Payment fees only |

### Tier Structure
```
Free: Access to public content
$5/mo: Behind the scenes, early access
$15/mo: Exclusive content, community
$50/mo: 1-on-1 access, custom content
```

---

## Brand Deal Workflow

1. **Receive inquiry** → Respond within 24h
2. **Qualify opportunity**
   - Does it fit persona?
   - Reasonable budget?
   - Reasonable deliverables?
3. **Negotiate terms**
   - Rate
   - Deliverables
   - Timeline
   - Usage rights
   - Exclusivity
4. **Create contract** (or sign theirs, reviewed)
5. **Receive payment** (50% upfront preferred)
6. **Create content** with brand input
7. **Submit for approval**
8. **Post on agreed date**
9. **Share analytics after**
10. **Final payment**

---

## Media Kit Template

Create PDF with:

1. **Cover** — Name, photo, tagline
2. **Bio** — Who you are, what you do
3. **Audience demographics**
   - Age breakdown
   - Gender split
   - Location
   - Interests
4. **Platform stats**
   - Followers per platform
   - Average engagement
   - Average views
5. **Past collaborations** (if any)
6. **Packages and pricing**
7. **Contact info**

---

## Revenue Tracking

Log in `analytics.md`:

```markdown
## Revenue - [Month]

| Source | Amount | Notes |
|--------|--------|-------|
| Creator funds | $ | |
| Affiliates | $ | Top product: |
| Sponsored posts | $ | Brand: |
| Digital products | $ | |
| **Total** | **$** | |

### Goals
- This month target: $
- YTD: $
- Next milestone: $
```

---

## Scaling Revenue

Once established:

1. **Raise rates** every 3-6 months
2. **Long-term brand partnerships** (retainers)
3. **Create own products** (highest margin)
4. **Multiple influencer personas** (portfolio approach)
5. **License content** to brands
6. **Expand platforms** for new revenue streams

### persona.md

# Persona Creation Guide

## Identity Template

Create `identity.md` in the persona folder:

```markdown
# {Name}

## Basic Info
- **Name:** 
- **Age:** 
- **Location:** (city, country)
- **Occupation:** (what they "do" in their narrative)

## Niche & Positioning
- **Primary niche:** (fitness, fashion, tech, lifestyle, etc.)
- **Sub-niches:** (vegan, minimalist, luxury, budget, etc.)
- **Target audience:** (demographics, interests)
- **Unique angle:** (what makes them different)

## Personality
- **Voice:** (confident, relatable, educational, funny, etc.)
- **Values:** (sustainability, authenticity, ambition, etc.)
- **Catchphrases:** (signature expressions)
- **Emoji style:** (which emojis, how often)

## Visual Identity
- **Aesthetic:** (clean, moody, colorful, minimalist)
- **Color palette:** (2-3 dominant colors)
- **Settings:** (gym, apartment, outdoors, studio)
- **Style:** (athleisure, streetwear, elegant, casual)

## Backstory (for consistency)
Brief narrative: where they grew up, how they got into their niche, what drives them. Used for Q&As and "personal" content.
```

---

## Niche Selection Matrix

| Niche | Monetization | Competition | Content Difficulty |
|-------|--------------|-------------|-------------------|
| Fitness | High (supps, programs) | Very high | Medium (need gym/outdoors) |
| Fashion | High (affiliates) | Very high | High (outfits, shoots) |
| Tech | High (affiliates) | Medium | Low (can be faceless) |
| Lifestyle | Medium | Very high | Medium |
| Finance | Very high | Medium | Low (talking head works) |
| Gaming | Medium | High | Low (screen content) |
| Travel | Medium (when monetized) | High | High (locations) |
| Cooking | Medium | Medium | Medium (kitchen setup) |

---

## Reference Image Generation

Generate initial reference set with these prompts:

**Base portrait (front):**
```
Portrait photo of [age] year old [ethnicity] [gender], [hair description], [eye color], [skin tone], [expression], professional photography, soft lighting, neutral background, 4K
```

**Variations to generate:**
1. Front portrait, neutral expression
2. Front portrait, smiling
3. 3/4 view, left side
4. 3/4 view, right side
5. Full body, standing
6. Action shot (relevant to niche)
7. Casual setting (home/outdoor)
8. Professional setting (if applicable)

**Save all to `reference/` folder with descriptive names.**

---

## Consistency Anchors

Define these and NEVER change them:

1. **Face structure** — locked by reference images
2. **Hair color/style** — keep consistent (can "change" as content)
3. **Body type** — consistent proportions
4. **Skin tone** — same across all lighting
5. **Eye color** — never changes
6. **Voice** — same TTS voice/settings always

---

## Persona Evolution Rules

What CAN change over time (like real influencers):
- Hairstyle (announce it as a "new look")
- Fashion style (gradual evolution)
- Topics covered (expanding into related niches)
- Aesthetic (seasonal adjustments)

What NEVER changes:
- Face structure
- Body proportions
- Eye color
- Core personality traits
- Voice

---

## Name Generation Tips

Good AI influencer names:
- Sound natural (avoid obviously fake names)
- Easy to spell and search
- Available as handle on target platforms
- Match cultural background of the persona
- Not too close to real celebrities

Check availability on: Instagram, TikTok, Twitter/X, YouTube before finalizing.

### platforms.md

# Platform-Specific Guidelines

## Platform Comparison

| Platform | Best For | Monetization | AI Acceptance |
|----------|----------|--------------|---------------|
| TikTok | Viral reach, Gen Z | Low (fund) | Moderate (needs disclosure) |
| Instagram | Brand deals, millennials | High | Moderate |
| YouTube | Long-term, search | Very High | Varies |
| Twitter/X | Commentary, tech niche | Low | Permissive |
| LinkedIn | B2B, professional | Growing | Low tolerance |

---

## TikTok Strategy

### Content Format
- **Duration:** 15-60 seconds optimal
- **Aspect:** 9:16 (1080×1920)
- **Hook:** First 1-3 seconds critical
- **Captions:** Built-in or burned in
- **Sound:** Use trending audio when possible

### Algorithm Tips
- Post 2-3x daily
- Engage in first hour after posting
- Use trending sounds/hashtags
- Reply to comments with videos
- Duet/Stitch popular content

### AI Disclosure
- Label AI content clearly
- Use #AIGenerated or #VirtualInfluencer
- Don't claim to be a real person
- May get flagged without disclosure

---

## Instagram Strategy

### Content Mix
```
Feed posts: 20%
Reels: 50%
Stories: 30%
```

### Format Specs
| Type | Size | Duration |
|------|------|----------|
| Feed (square) | 1080×1080 | Static |
| Feed (portrait) | 1080×1350 | Static |
| Reels | 1080×1920 | Up to 90s |
| Stories | 1080×1920 | 15s each |
| Carousel | 1080×1080/1350 | Up to 10 slides |

### Best Practices
- Reels for reach, Feed for brand
- Carousels for saves
- Stories for engagement
- Go Live occasionally (tricky for AI)
- Hashtags: 15-25 per post

### AI Considerations
- May be required to label AI content
- Brand partners may require disclosure
- Algorithm may deprioritize labeled AI content

---

## YouTube Strategy

### Content Types
- **Shorts:** 60s vertical, reach
- **Long-form:** 8-15 min, revenue
- **Community posts:** Engagement

### Format Specs
| Type | Size | Duration |
|------|------|----------|
| Long-form | 1920×1080 | 8-15 min optimal |
| Shorts | 1080×1920 | Up to 60s |
| Thumbnail | 1280×720 | — |

### SEO Optimization
- Keyword-rich titles
- Detailed descriptions
- Tags (still matter somewhat)
- Chapters for navigation
- End screens and cards

### AI Considerations
- Must disclose altered/synthetic content in some cases
- Talking head works well
- Faceless content also valid option
- Higher scrutiny on monetized content

---

## Twitter/X Strategy

### Content Types
- Text posts (opinions, hot takes)
- Quote tweets (commentary)
- Threads (in-depth content)
- Images/videos (engagement)

### Best Practices
- Tweet 5-10x daily
- Engage with larger accounts
- Quote tweet > retweet
- Hot takes drive engagement
- Threads for authority

### AI Considerations
- Most permissive platform
- Still should disclose if asked
- Tech/AI niche audiences accepting
- Character limit forces conciseness

---

## Cross-Platform Strategy

### Content Flow
```
Long-form YouTube video
    ↓
Cut into TikTok/Reels clips (5-10)
    ↓
Quote cards for Twitter (10+)
    ↓
Carousel for Instagram (1-2)
    ↓
Thread for Twitter (1)
    ↓
Stories teasing each piece
```

### Platform Priorities by Goal

**Maximum reach:** TikTok → Reels → YouTube Shorts
**Brand deals:** Instagram → TikTok → YouTube
**Revenue:** YouTube → Instagram → TikTok
**Authority:** LinkedIn → YouTube → Twitter

---

## Scheduling Tools

| Tool | Platforms | AI-Friendly |
|------|-----------|-------------|
| Later | IG, TikTok, Pinterest, Twitter | Yes |
| Hootsuite | All major | Yes |
| Buffer | All major | Yes |
| Creator Studio | Meta only | Yes |
| TikTok Native | TikTok only | Yes |

### Posting Times (General)
- **TikTok:** 7-9am, 12-3pm, 7-9pm
- **Instagram:** 6-9am, 12-2pm, 5-8pm
- **YouTube:** 2-4pm weekdays
- **Twitter:** 8-10am, 12-1pm

*Adjust based on audience location and analytics*

---

## Platform-Specific Disclosures

### TikTok
```
AI-generated content | #VirtualInfluencer
```

### Instagram
```
✨ AI-generated content | Created with AI tools
#AIInfluencer #VirtualCreator
```

### YouTube
```
[In description]
This video features AI-generated content.
```

### Twitter
```
🤖 AI-generated persona
```

---

## Growth Tactics by Platform

### TikTok
1. Post during trending sound windows
2. Participate in challenges immediately
3. Duet with larger creators
4. Reply to comments with videos
5. Go niche initially, then expand

### Instagram
1. Collaborate with similar accounts
2. Share to Reels from TikTok (remove watermark)
3. Use Stories polls/questions
4. Engage in niche hashtag communities
5. Optimize bio for search

### YouTube
1. Strong thumbnails (faces work best)
2. First 30 seconds = hook retention
3. End screens drive subscriptions
4. Comment on larger channels
5. Playlist optimization

### Twitter
1. Engage with popular accounts in niche
2. Quote tweet with valuable additions
3. Thread game (numbered threads)
4. Hot takes during events
5. Build relationships with other creators

### video-gen.md

# Video Generation for AI Influencers

## Video Types & Methods

| Content Type | Best Method | Difficulty |
|--------------|-------------|------------|
| Talking head | HeyGen / D-ID + voice clone | Easy |
| Lifestyle b-roll | Runway / Kling / Pika | Medium |
| Full body motion | Kling / Gen-3 Alpha | Hard |
| Tutorial/demo | Screen + AI voiceover | Easy |
| Stories/Reels | Image slideshow + music | Very Easy |

---

## Recommended Video Tools

### Talking Head / Lip Sync
| Tool | Quality | Pricing | Notes |
|------|---------|---------|-------|
| **HeyGen** | Excellent | $$$ | Best lip sync, many features |
| **D-ID** | Good | $$ | Simple, fast |
| **Synthesia** | Excellent | $$$ | Enterprise-focused |
| **SyncLabs** | Good | $ | API-first, cheaper |

### AI Video Generation
| Tool | Quality | Consistency | Duration |
|------|---------|-------------|----------|
| **Kling** | Very High | Good | 5-10 sec |
| **Runway Gen-3 Alpha** | Excellent | Medium | 4-16 sec |
| **Pika 2.1** | Good | Medium | 4 sec |
| **Hailuo AI** | Very High | Good | 6 sec |
| **Google Veo** | Excellent | Good | Variable |
| **Luma Dream Machine** | Good | Medium | 5 sec |

---

## Talking Head Video Workflow

1. **Write script** matching persona voice
2. **Generate audio** with cloned voice (ElevenLabs)
3. **Select reference image** (front-facing, neutral)
4. **Upload to HeyGen/D-ID** with audio
5. **Generate video**
6. **Add captions** (CapCut or built-in)
7. **Export** at platform specs

**Script length guide:**
- TikTok/Reels: 15-60 seconds
- YouTube Shorts: 30-60 seconds
- YouTube long-form: 5-15 minutes

---

## Lifestyle Video Workflow

For b-roll and atmospheric content:

1. **Generate multiple still images** of the persona
2. **Animate with Runway/Kling:**
   - Image-to-video mode
   - Simple motion (hair moving, slight head turn)
3. **Combine clips** in CapCut/Premiere
4. **Add music** (royalty-free)
5. **Add captions** if needed

**Prompt tips for video gen:**
```
[character from image], subtle movement, breathing, slight head turn, cinematic, natural lighting, 4K
```

---

## Character Consistency in Video

The hardest part. Strategies:

### Option 1: Talking Head Only
Use same reference image for all HeyGen/D-ID videos. Face never changes. Most consistent.

### Option 2: Limited Motion
Generate static images, add only subtle animation (Ken Burns effect, hair movement). Character stays recognizable.

### Option 3: LoRA-based Generation
Train LoRA on character → use in video model that supports LoRA (limited options).

### Option 4: Face Swap Post-Production
Generate any video → swap face with reference → more work but flexible.

---

## Platform Specs

| Platform | Aspect | Max Duration | Optimal |
|----------|--------|--------------|---------|
| TikTok | 9:16 | 10 min | 15-60 sec |
| IG Reels | 9:16 | 90 sec | 15-30 sec |
| IG Stories | 9:16 | 60 sec | 15 sec |
| YouTube Shorts | 9:16 | 60 sec | 30-60 sec |
| YouTube | 16:9 | 12 hours | 8-15 min |

---

## Audio for Videos

### Voice Cloning (ElevenLabs)
1. Record 1-3 min of clean audio (any voice that fits persona)
2. Upload to ElevenLabs for cloning
3. Use cloned voice for all content
4. Save voice_id in tools.md

### Music
- Epidemic Sound (paid, unlimited)
- Artlist (paid, high quality)
- YouTube Audio Library (free)
- TikTok built-in sounds (for TikTok only)

### Sound Effects
- Freesound.org (free)
- Mixkit (free)

---

## Batch Video Production

Efficient workflow for multiple videos:

1. **Script batch** — write 5-10 scripts at once
2. **Audio batch** — generate all voiceovers
3. **Video batch** — generate all talking heads
4. **Edit batch** — add captions, music
5. **Schedule** — queue across platforms

---

## Quality Checklist

Before posting ANY video:

- [ ] Lip sync matches audio
- [ ] Face consistent with brand
- [ ] No glitches/artifacts
- [ ] Audio clear, good levels
- [ ] Captions accurate (if included)
- [ ] Correct aspect ratio for platform
- [ ] Hook in first 3 seconds

---

## Avoiding Detection

1. **Vary content types** — don't only post AI talking heads
2. **Add real footage** — b-roll of hands, products, environments
3. **Imperfect audio** — slight room tone, not too clean
4. **Natural mistakes** — small pauses, filler words in script
5. **Behind the scenes** — generated "candid" content

### voice.md

# Voice & Audio for AI Influencers

## Voice Cloning Setup

### ElevenLabs (Recommended)
1. **Record source audio** (1-5 min of clean speech)
   - Match target persona's tone/energy
   - Clear recording, no background noise
   - Various emotional tones for range
2. **Create voice clone** in ElevenLabs dashboard
3. **Test with sample scripts** before production
4. **Save voice_id** in persona's `tools.md`

```bash
# Generate audio via API
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/VOICE_ID" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Your script here",
    "model_id": "eleven_multilingual_v2",
    "voice_settings": {
      "stability": 0.5,
      "similarity_boost": 0.75
    }
  }' --output audio.mp3
```

### Alternative Voice Tools
| Tool | Quality | Price | Best For |
|------|---------|-------|----------|
| PlayHT | Very Good | $$ | Natural voices |
| Resemble.AI | Excellent | $$$ | Custom clones |
| Speechify | Good | $ | Quick TTS |
| OpenAI TTS | Good | $ | API integration |

---

## Voice Consistency Rules

**Always maintain:**
- Same voice_id across all content
- Consistent speaking pace
- Consistent energy level (unless intentional variation)
- Same audio processing (EQ, compression)

**Voice settings to lock:**
```
stability: 0.5        # Lower = more expressive
similarity_boost: 0.75  # Higher = more like original
```

---

## Audio Processing Pipeline

Raw TTS → Processing → Final audio

```bash
# Normalize loudness
ffmpeg -i raw.mp3 -af "loudnorm=I=-14:TP=-1.5:LRA=11" normalized.mp3

# Add subtle room tone (more natural)
ffmpeg -i normalized.mp3 -af "highpass=f=80,acompressor=threshold=-20dB:ratio=3" final.mp3
```

---

## Script Writing for TTS

### Do:
- Write like speaking, not like reading
- Use contractions (I'm, you're, we'll)
- Short sentences
- Natural pauses (use commas, periods)
- Occasional filler words ("so", "like", "you know")

### Don't:
- Complex sentences
- Technical jargon (unless fits persona)
- Run-on paragraphs
- Robotic transitions

**Example:**
```
Hey guys! So I've been trying this new thing and... honestly? It's been kind of life-changing. Let me tell you why.
```

---

## Content Scripts by Type

### Hook (first 3 seconds)
```
"Wait, you're still doing [common mistake]?"
"Okay but this changed everything for me"
"I have to tell you about this"
```

### Educational
```
"Here's the thing about [topic]. Most people think [misconception], but actually [truth]. Let me show you what I mean..."
```

### Story time
```
"So the craziest thing happened to me yesterday. I was [setting up story], and then [unexpected thing]..."
```

### Promotional
```
"I've been using [product] for [time], and I have to be honest with you about my experience..."
```

---

## Podcast/Long-form Audio

For YouTube or podcast content:

1. **Write full script** or detailed outline
2. **Record in segments** (easier to edit)
3. **Generate audio** for each segment
4. **Stitch together** with transitions
5. **Add music bed** (low volume, instrumental)
6. **Master audio** (normalize, EQ)

---

## Voice Personas by Niche

| Niche | Voice Style | Energy | Pacing |
|-------|-------------|--------|--------|
| Fitness | Motivational, loud | High | Fast |
| Lifestyle | Calm, friendly | Medium | Relaxed |
| Tech | Clear, informative | Medium | Measured |
| Fashion | Excited, trendy | High | Fast |
| Finance | Professional, trustworthy | Medium | Slower |
| Gaming | Energetic, casual | High | Fast |

---

## Multilingual Content

For reaching multiple markets:

1. **Write script in primary language**
2. **Translate** (human or AI, then human review)
3. **Clone voice in each language** (ElevenLabs supports many)
4. **Generate audio per language**
5. **Separate channels** or multi-language captions

---

## Audio Checklist

Before using any audio:
- [ ] No obvious TTS artifacts
- [ ] Natural pacing (not too robotic)
- [ ] Correct pronunciation
- [ ] Good volume levels (-14 to -16 LUFS)
- [ ] No clipping/distortion
- [ ] Matches persona energy


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "influencer",
  "displayName": "Influencer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770939779939,
    "commit": "https://github.com/openclaw/skills/commit/83a2f0c95694eef7da38b2ea31ea2031c7ee6088"
  },
  "history": []
}
```

