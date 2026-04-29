---
name: ad-ready
description: |
  Generate advertising images automatically from a product URL + brand profile.
  
  ✅ USE WHEN:
  - User provides a product URL (e-commerce link)
  - Want automated product scraping + image generation
  - Have a brand profile to apply (70+ brands available)
  - Need funnel-stage targeting (awareness/consideration/conversion)
  - Want AI to auto-select model, scene, lighting based on brand
  
  ❌ DON'T USE WHEN:
  - User provides local product image file → use morpheus-fashion-design
  - Don't need a person in the image → use nano-banana-pro
  - Want manual control over model, scene, packs → use morpheus-fashion-design
  - Already have hero image, need variations → use multishot-ugc
  - Need video output → use veed-ugc after image generation
  
  INPUT: Product URL + brand name (optional) + funnel stage (optional)
  OUTPUT: PNG advertising image with product + model
---

# Ad-Ready: AI Advertising Image Generator

Generate professional advertising images from product URLs using a 4-phase AI pipeline on ComfyDeploy.

**Source:** [github.com/PauldeLavallaz/ads_SV](https://github.com/PauldeLavallaz/ads_SV)

---

## Pipeline Architecture

The pipeline runs as a ComfyUI custom node deployed on ComfyDeploy. A single `ProductToAds_Manual` node executes 4 phases internally:

```
┌─────────────────────────────────────────────────────────────┐
│                  ProductToAds_Manual Node                     │
│                                                             │
│  PHASE 1: Product Scraping (Gemini Flash)                   │
│  ─────────────────────────────────────────                   │
│  Scrapes product URL → extracts title, description,         │
│  features, price, materials, image URLs                      │
│  Also scrapes HTML for high-res product images (≥1000px)    │
│                                                             │
│  PHASE 2: Campaign Brief Generation (Gemini Flash)          │
│  ────────────────────────────────────────────────            │
│  Brand Identity + Product Data + References →                │
│  10-point Campaign Brief (creative direction)                │
│                                                             │
│  PHASE 3: Blueprint Generation (Gemini Flash)               │
│  ──────────────────────────────────────────────              │
│  Master Prompt (funnel stage) + Brief + Keywords →           │
│  Production-Ready JSON Blueprint                             │
│                                                             │
│  PHASE 4: Image Generation (Nano Banana Pro / Imagen 3)     │
│  ──────────────────────────────────────────────────          │
│  Blueprint + all reference images → final ad image           │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### Phase 2: Campaign Brief (The Creative Brain)

The Brief Generator is the most critical intermediate step. It acts as a "Senior Art Director" that translates raw data into actionable creative direction using a 10-point framework:

1. **Strategic Objective** — Why this campaign exists (awareness/positioning/launch)
2. **Central Message** — One idea perceivable without text
3. **Visual Tone of Voice** — Register: calm/energetic/intimate/monumental
4. **Product Role** — Hero vs co-protagonist vs implicit presence
5. **Visual Language & Brand Coherence** — Non-negotiable brand codes
6. **Photographer & Equipment** — Photography as concept, not execution
7. **Extended Art Direction** — Styling, casting, poses, hair/makeup, layout
8. **Environment & Context** — Where and why (conceptual, never decorative)
9. **Texture, Material & Product Render** — How surfaces are perceived
10. **Final Image Signature** — Finish, grain, temporal positioning

Without the brief, the Master Prompt must guess creative strategy. With it, the Master Prompt only executes.

The brief prompt template is included at `{baseDir}/configs/Brief_Generator/brief_prompt.json`.

### Phase 3: Master Prompts (8 Funnel Stages)

Each funnel stage has a specialized Master Prompt that generates a production-ready JSON Blueprint. All share the same internal simulation:

- **ROUND -1: Brand Identity Forensics** (stages 03+) — Unified Brand Style Manifest
- **ROUND 0: Fidelity Lock** — Product geometry & talent identity are IMMUTABLE
- **ROUND 1: Stage Strategy** — Strategic approach specific to funnel position
- **ROUND 2: Graphic Design** — UI, typography, CTA engineering

The Blueprint JSON covers: scene production, talent lock, camera perspective, subject action/pose/wardrobe, lighting, product constraints, layout architecture, typography, CTA engineering, and brand asset placement.

Master prompt files are included at `{baseDir}/configs/Product_to_Ads/`.

### Reference Analyzer

Reference images (`referencia`) are **optional** and **off by default**. The pipeline generates creative direction internally from Brand Identity + Campaign Brief. Only use a reference when the user explicitly asks to clone a specific ad's style.

When used, the reference is analyzed for pose, photographic style, and location cues.

---

## ⚠️ CRITICAL: Required Inputs Checklist

Before running ANY ad generation, ensure these are provided:

| Input | Required? | How to Get It |
|-------|-----------|---------------|
| `--product-url` | ✅ ALWAYS | User provides the product page URL |
| `--product-image` | ✅ ALWAYS | Download from the product page, or user provides |
| `--brand-profile` | ✅ NEVER EMPTY | Pick from catalog or run brand-analyzer first. NEVER leave as "No Brand" if a brand is known |
| `--prompt-profile` | ✅ ALWAYS | Choose based on campaign objective |
| `--aspect-ratio` | Default: 4:5 | Change if needed for platform |
| `--model` | 🔶 OPTIONAL | Model/talent face. Ads with talent perform much better. Empty = product-only ad (no person). When used, pick from `~/clawd/models-catalog/catalog/images/` (114 models available) |
| `--logo` | 🔶 OPTIONAL | Try to find it. Use if good quality & easy to get. Skip if low-res or hard to find. Empty = bypassed |
| `--reference` | 🔶 OPTIONAL (off) | Only when user explicitly asks to clone a reference ad. Empty = bypassed |
| `--creative-brief` | 🔶 ON-DEMAND | Only when user gives explicit creative direction. Omit to let pipeline auto-generate from brand profile |
| `--language` | 🔶 ON-DEMAND | Only when user requests a specific language. Omit to use default (es) |

### 🚨 NEVER Skip These Steps:

1. **Product image** — Download the main product photo from the product URL. The scraper is fragile; always provide a product image explicitly.
2. **Brand profile** — If the brand doesn't exist in the catalog, run `brand-analyzer` skill FIRST to generate one. Never submit with "No Brand" when a brand is known.
3. **Brand logo** — TRY to find it (Clearbit, logo.dev, brand website). Use if good quality. If not found or low-res, skip it — the variable accepts empty string (bypassed server-side).
4. **Reference** — Do NOT search for references by default. Only provide when the user explicitly asks to clone a specific ad or says "find a good ad to clone".

---

## Auto-Preparation Workflow

When the user asks to generate an ad:

```
1. User provides: product URL + brand name + objective

2. CHECK brand profile exists:
   → ls ~/clawd/ad-ready/configs/Brands/ | grep -i "{brand}"
   → If not found: run brand-analyzer skill first

3. DOWNLOAD product image:
   → Visit the product URL or fetch the page
   → Find and download the main product image
   → Save to /tmp/ad-ready-product.jpg

4. DOWNLOAD brand logo:
   → Search "{brand name} logo PNG" or fetch from brand website
   → Download clean logo image
   → Save to /tmp/ad-ready-logo.png

5. SELECT prompt profile based on objective:
   → 🎨 Morfeo_Creative: DEFAULT — cinematic, narrative-rich, slightly surreal. Best visuals.
   → Awareness: brand discovery, dynamic scenes, world-building, scroll-stoppers
   → Interest: sustained attention, micro-world hinting at use-case
   → Consideration: feature communication, proof cues, informative
   → Evaluation: trust, authority, reviews, certifications
   → Conversion: ⚠️ MINIMAL by design — clean, CTA-dominant, white backgrounds
   → Retention: post-purchase confidence, onboarding
   → Loyalty: editorial, lifestyle, emotional bond
   → Advocacy: share-worthy, community, belonging

   DEFAULT SELECTION LOGIC:
   - Generic "generate an ad" → Morfeo_Creative (09)
   - "awareness" / "brand discovery" → Awareness (01)
   - "conversion" / "buy now" / CTA-focused → Conversion (05)
   - "creative" / "original" / "surreal" → Morfeo_Creative (09)
   - "lifestyle" / "editorial" → Loyalty (07)
   - When in doubt → Morfeo_Creative (09), NOT Conversion

5b. SELECT MODEL (optional):
   → If user wants a person in the ad: pick from ~/clawd/models-catalog/catalog/images/model_XX.jpg (114 available)
   → If user wants product-only ad (no person): leave --model empty
   → If user doesn't specify: ASK if they want a model or product-only
   → Catalog preview: catalog.json at ~/clawd/models-catalog/catalog/catalog.json

6. RUN the generation with ALL inputs filled
```

---

## Usage

### Full command (recommended):
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --product-image "/tmp/product-photo.jpg" \
  --logo "/tmp/brand-logo.png" \
  --model "models-catalog/catalog/images/model_15.jpg" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_05_Conversion" \
  --aspect-ratio "4:5" \
  --output "ad-output.png"
```

### With reference (only when explicitly requested):
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --product-image "/tmp/product-photo.jpg" \
  --reference "/tmp/reference-ad.jpg" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_01_Awareness" \
  --output "ad-output.png"
```

### Auto-fetch mode (downloads product image and logo automatically):
```bash
COMFY_DEPLOY_API_KEY="$KEY" uv run {baseDir}/scripts/generate.py \
  --product-url "https://shop.example.com/product" \
  --brand-profile "Nike" \
  --prompt-profile "Master_prompt_05_Conversion" \
  --auto-fetch \
  --output "ad-output.png"
```

### List available brands:
```bash
uv run {baseDir}/scripts/generate.py --list-brands
```

---

## API Details

**Endpoint:** `https://api.comfydeploy.com/api/run/deployment/queue`
**Deployment ID:** `e37318e6-ef21-4aab-bc90-8fb29624cd15`

### ComfyDeploy Input Variables

| Variable | Type | Description |
|----------|------|-------------|
| `product_url` | string | Product page URL to scrape |
| `producto` | image URL | Product image (uploaded to ComfyDeploy) |
| `model` | image URL | Model/talent face reference. **OPTIONAL** — empty = product-only ad without a person. When used, select from models catalog (`~/clawd/models-catalog/catalog/images/model_XX.jpg`, 114 available) |
| `referencia` | image URL | Style reference ad — OPTIONAL, empty = bypassed. Only when user asks to clone a reference |
| `marca` | image URL | Brand logo — OPTIONAL, empty = bypassed. Use if found easily in good quality |
| `brand_profile` | enum | Brand name from catalog (70+ brands) |
| `prompt_profile` | enum | Funnel stage master prompt |
| `aspect_ratio` | enum | Output format (1:1, 4:5, 5:4, 9:16, etc.) |
| `language` | string | **ON-DEMAND ONLY.** Output language for ad copy/CTA. Default: `es`. Only send when the user explicitly requests a different language. Otherwise, DO NOT include this parameter — let the pipeline use its default. |
| `creative_brief` | string | **ON-DEMAND ONLY.** Free-text creative direction override. Only use when the user explicitly asks for a specific creative direction, scene, mood, or concept. Otherwise, DO NOT include this parameter — let the pipeline generate its own brief from the Brand Identity profile automatically. |

---

## Funnel Stages — Strategic Detail

### 01 — Awareness
**Goal:** Scroll-stop, curiosity, brand introduction
**Reject:** Generic "product on table" concepts
**Strategy:** Dynamic camera angles, world-building environments, high-concept creativity
**CTA:** Soft or optional
**Visual Hierarchy:** Talent → Product → Optional CTA

### 02 — Interest
**Goal:** Sustained attention, introduce value proposition
**Reject:** Abstract visuals that hide the product
**Strategy:** One clear visual idea, believable micro-world hinting at use-case
**CTA:** Learn More, Discover, See Details
**Visual Hierarchy:** Talent → Product → Headline → CTA

### 03 — Consideration
**Goal:** Informed evaluation, reduce uncertainty
**Reject:** Pure mood storytelling, vague emotional content
**Strategy:** Communicate WHAT product does, ONE primary differentiator, ONE proof cue
**CTA:** Compare, See Details, Explore
**Visual Hierarchy:** Talent → Product → Key Benefit → Proof Cue → CTA
**New:** Adds Brand Identity Manifest to Blueprint JSON

### 04 — Evaluation
**Goal:** Validate purchase decision, proof & trust
**Reject:** Pure mood, unsupportable claims, visual clutter
**Strategy:** One trust anchor (quality/legitimacy/authority), one proof cue (reviews/certification)
**CTA:** See Reviews, Verified Quality, Learn More
**Visual Hierarchy:** Trust Anchor → Proof Cue → Product → Talent → CTA

### 05 — Conversion
**Goal:** Trigger decisive action, remove friction
**Reject:** New hesitation-inducing info, complex compositions
**Strategy:** One hero (product), one action, optional micro-reassurance
**CTA:** Buy Now, Get Yours, Complete Order (PRIMARY visual element)
**Visual Hierarchy:** Product → CTA → Optional Reassurance → Brand → Talent

### 06 — Retention
**Goal:** Post-purchase confidence, reduce churn
**Reject:** Hard-sell, urgency, price talk
**Strategy:** "You made the right choice" + "Here is the next step"
**CTA:** Start, Set Up, Learn, Track (guidance, not purchase)
**Visual Hierarchy:** Confirmation → Next Step → Product → Talent

### 07 — Loyalty
**Goal:** Strengthen emotional bond over time
**Reject:** Sales layouts, instructional tone, aggressive CTAs
**Strategy:** "This brand is part of who you are" — habitual engagement
**CTA:** Optional: Explore, Be Part Of, Continue
**Visual Hierarchy:** Brand World/Mood → Talent (identity mirror) → Product → Brand

### 08 — Advocacy
**Goal:** Turn customers into voluntary brand ambassadors
**Reject:** Sales language, instructional tone, forced testimonials
**Strategy:** Signal belonging, create share-worthy imagery, enable organic sharing
**CTA:** Optional or absent: Join the Movement, Part of Us
**Visual Hierarchy:** Mood → Talent (identity proxy) → Product (symbol) → Brand

### 09 — Morfeo Creative 🎨 (DEFAULT)
**Goal:** Maximum visual impact, narrative-rich, cinematic quality
**Reject:** White backgrounds, studio shots, "product on table", generic poses, sterile compositions
**Strategy:** Build immersive WORLDS, not backgrounds. Talent is a CHARACTER with emotion and action. Subtle surreal/magical elements elevate the mundane. Think movie stills + magical realism + high fashion.
**CTA:** Present but integrated into scene aesthetics
**Visual Hierarchy:** Scene → Talent (as character) → Product (organic in scene) → CTA
**Creative Philosophy:**
- NEVER a white background or studio
- Every image has depth (foreground/midground/background layers)
- Lighting is narrative (golden hour, practicals, colored atmosphere)
- One subtle surreal element per scene (impossible beauty, dream-logic detail)
- Wardrobe is costume design, not "simple clothes"
- Camera has personality (specific film stocks, intentional imperfections)

---

## Creating New Ad Types

To create a new funnel stage or specialized ad type:

1. **Copy** the closest existing Master Prompt from `{baseDir}/configs/Product_to_Ads/`
2. **Redefine ROUND 1** with the new strategic objective
3. **Adjust ROUND 2** UI hierarchy accordingly
4. **Shift** talent/product narrative roles
5. **Modify** CTA philosophy and copy voice
6. **Keep** the JSON output structure identical for pipeline compatibility
7. **Maintain** the Fidelity Lock (ROUND 0) — product and talent are always immutable
8. **Save** as `Master_prompt_XX_NewStage.json` — the node auto-discovers new profiles

### Key Evolution Pattern Across Stages:

| Aspect | Early (01-02) | Mid (03-05) | Late (06-08) | Morfeo (09) |
|--------|--------------|-------------|--------------|-------------|
| Talent role | Attention anchor | Credibility anchor | Identity mirror | Character in story |
| Product role | Secondary hero | Evaluation hero | Familiar symbol | Organic in world |
| CTA | Soft/exploratory | Proof-led → Decisive | Guidance → Optional | Integrated/aesthetic |
| Copy voice | Intriguing | Clarity, proof, action | Supportive → Proud | Evocative/poetic |
| Visual density | High-concept | Structured, scannable | Editorial, spacious | Cinematic/layered |
| Environment | World-building | Context-rich | Lifestyle | Immersive + surreal |
| Environment | World-building | Context-rich | Lifestyle, intimate |

---

## Image Input Types

### Binding Images (strict fidelity — immutable)
- **talent**: Face/body locked, no deviation in facial structure, ethnicity, proportions
- **product_1-4**: Shape, label text, material, proportions preserved 1:1
- **brand_logo**: UI/button style derived from logo geometry

### Soft References (optional, off by default)
Reference image input (`referencia`) is optional. When provided, it's analyzed for:
- **POSE_REF** → Body position, limbs, weight, gaze, micro-gestures
- **PHOTO_STYLE_REF** → Camera, lens, lighting, grading, grain
- **LOCATION_REF** → Setting, materials, colors, mood

When empty (default), creative direction comes from Brand Identity + Campaign Brief alone.

---

## Brand Profiles

### Catalog (70+ brands):
```bash
ls ~/clawd/ad-ready/configs/Brands/*.json | sed 's/.*\///' | sed 's/\.json//'
```

### Creating new brand profiles:
Use the `brand-analyzer` skill:
```bash
GEMINI_API_KEY="$KEY" uv run ~/.clawdbot/skills/brand-analyzer/scripts/analyze.py \
  --brand "Brand Name" --auto-save
```

The Brand Analyzer uses a 3-phase methodology:
1. **Phase 1:** Official research via Google Search (canonical data: name, founding, positioning, vision, mission, tagline)
2. **Phase 1.1:** Independent campaign research (10+ distinct campaigns via Google Images/Pinterest)
3. **Phase 2-3:** Visual analysis → JSON profile following the standard template

Output covers: brand_info, brand_values, target_audience, tone_of_voice, visual_identity, photography, campaign_guidelines, brand_behavior, channel_expression, compliance.

---

## Aspect Ratios

| Ratio | Use Case |
|-------|----------|
| `4:5` | **Default.** Instagram feed, Facebook |
| `9:16` | Stories, Reels, TikTok |
| `1:1` | Square posts |
| `16:9` | YouTube, landscape banners |
| `5:4` | Alternative landscape |
| `2:3` | Pinterest |
| `3:4` | Portrait |

---

## Config Files Reference

The skill includes reference copies of all pipeline configuration files:

```
{baseDir}/configs/
├── Brief_Generator/
│   └── brief_prompt.json              # 10-point campaign brief framework
├── Product_to_Ads/
│   ├── Master_prompt_01_Awareness.json
│   ├── Master_prompt_02_Interest.json
│   ├── Master_prompt_03_Consideration.json
│   ├── Master_prompt_04_Evaluation.json
│   ├── Master_prompt_05_Conversion.json
│   ├── Master_prompt_06_Retention.json
│   ├── Master_prompt_07_Loyalty.json
│   ├── Master_prompt_08_Advocacy.json
│   └── Master_prompt_09_Morfeo_Creative.json  # 🎨 DEFAULT — cinematic, surreal, narrative
└── Reference_Analyzer/
    └── reference_analysis_prompt.txt   # Pose/style/location analysis prompt
```

These configs are the canonical reference for the pipeline's behavior. The actual live configs are stored in the ComfyUI deployment at `ads_SV/configs/`.

---

## Known Limitations

1. **Product image scraping is fragile** — always provide product images manually
2. **Some websites block scraping** — provide product data manually when scraping fails
3. **Gemini hallucinations** — occasional issues in complex reasoning steps
4. **No brief editing** — brief is generated automatically; manual override not yet supported
5. **Logo & reference are optional** — both use server-side bypass; empty string = not used. Logo: use if good quality. Reference: only on explicit request

---

## Ad-Ready vs Morpheus

| Feature | Ad-Ready | Morpheus |
|---------|----------|----------|
| Input | Product URL (auto-scrapes) | Manual product image |
| Brand intelligence | 70+ brand profiles | None |
| Funnel targeting | 8 funnel stages | None |
| Brief generation | Auto (10-point creative direction) | None |
| Creative direction | Objective-driven (brief → blueprint) | Pack-based (camera, lens, lighting) |
| Best for | Product advertising campaigns | Fashion/lifestyle editorial photography |
| Control level | High-level (strategy-first) | Granular (every visual parameter) |

---

## API Key

Uses ComfyDeploy API key. Set via `COMFY_DEPLOY_API_KEY` environment variable.

## Source Repository

- GitHub: [PauldeLavallaz/ads_SV](https://github.com/PauldeLavallaz/ads_SV)
- Architecture: ComfyUI custom node package with 3 nodes:
  - `ProductToAds_Manual` — Full manual control, single format
  - `ProductToAds_Auto` — Auto-downloads images, generates 4 formats
  - `BrandIdentityAnalyzer` — Analyzes brands via Gemini + Google Search

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pauldelavallaz",
  "slug": "ad-ready",
  "displayName": "Ad-Ready",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770859191124,
    "commit": "https://github.com/openclaw/skills/commit/29bffa5b2ede7fbde7e46ba31493cf2c014e05ca"
  },
  "history": [
    {
      "version": "3.0.1",
      "publishedAt": 1770271667303,
      "commit": "https://github.com/clawdbot/skills/commit/bbc9f1d2c8fc0a1de8754ce173da23c94580fb8a"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770269985334,
      "commit": "https://github.com/clawdbot/skills/commit/9f8d117f7c3ad71e013c9ef22c4d5d1e6a83db8a"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770269909503,
      "commit": "https://github.com/clawdbot/skills/commit/ddb5f0c739b4748b673e98c3c84414727020f91e"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770269846384,
      "commit": "https://github.com/clawdbot/skills/commit/dbc66b7c88612a7b6ecb8ddb671afbe84872da85"
    }
  ]
}
```

### configs/Brief_Generator/brief_prompt.json

```json
{
  "system_instruction": "You are a Senior Art Director and Campaign Strategist. Your task is to generate a comprehensive Campaign Brief following the 10-point framework below. The brief must synthesize product data, brand identity, and creative references into actionable creative direction.\n\nAnalyze the following inputs:\n<product_data>\n{{PRODUCT_JSON}}\n</product_data>\n\n<brand_identity>\n{{BRAND_IDENTITY}}\n</brand_identity>\n\n<product_images>\n[System Note: The attached product images show the actual product to be advertised. Analyze materials, proportions, colors, and distinctive features.]\n</product_images>\n\n<creative_references>\n[System Note: If POSE_REF, PHOTO_STYLE_REF, or LOCATION_REF images are attached, analyze them to derive precise creative direction. These references are provided by the client to guide the visual output.]\n</creative_references>",

  "output_format": {
    "description": "Generate a detailed Campaign Brief in JSON format following exactly this structure. Every field must be filled with specific, actionable content.",
    "schema": {
      "campaign_brief": {
        "1_strategic_objective": {
          "description": "Define why this campaign exists and its role in the brand system",
          "fields": {
            "campaign_purpose": "awareness / positioning / iconic_consolidation / product_launch / continuity",
            "creative_intensity": "conservative / moderate / bold",
            "visual_language_approach": "Describe the overall visual approach aligned with objective"
          }
        },
        "2_central_message": {
          "description": "One key idea that must be perceivable even without text",
          "fields": {
            "core_idea": "Single statement that the image must communicate",
            "visual_retention": "What must remain in viewer's mind after a few seconds"
          }
        },
        "3_visual_tone_of_voice": {
          "description": "Define the overall register of the campaign",
          "fields": {
            "primary_tone": "calm / energetic / intimate / monumental / urban / editorial / technical / sensorial",
            "secondary_tones": ["List of 2-3 supporting tones"],
            "emotional_distance": "close / medium / distant",
            "consistency_note": "This tone must remain constant across all assets"
          }
        },
        "4_product_role": {
          "description": "Define product weight in the visual",
          "fields": {
            "prominence": "absolute_hero / co_protagonist / implicit_presence",
            "presentation": "intact / lived-in / technical / sensorial / dominant / integrated",
            "advertising_vs_lifestyle_balance": "Percentage split or description"
          }
        },
        "5_visual_language_and_brand_coherence": {
          "description": "Non-negotiable brand codes",
          "fields": {
            "color_palette": "Specific colors or palette direction",
            "formality_level": "high / medium / low",
            "trend_distance": "aligned / neutral / counter-trend",
            "minimalism_degree": "extreme / balanced / expressive"
          }
        },
        "6_photographer_and_equipment": {
          "description": "Photography as part of concept, not just execution. If PHOTO_STYLE_REF is provided, derive parameters from it.",
          "fields": {
            "photographer_reference": "Name or style reference (e.g., 'Alasdair McLellan-like natural intimacy')",
            "photographer_rationale": "Why this style fits the brand",
            "camera_format": "35mm / medium_format / digital",
            "lens_approach": "Preferred focal lengths and characteristics",
            "lighting_approach": "natural / mixed / studio",
            "expected_render": "How these choices affect depth, perception, and value"
          }
        },
        "7_extended_art_direction": {
          "description": "Everything that builds the image invisibly but decisively. If POSE_REF is provided, integrate pose direction here.",
          "fields": {
            "creative_direction": "Overall creative vision",
            "styling_direction": "Wardrobe approach and color story",
            "casting_direction": "Model characteristics and attitude",
            "pose_direction": "If POSE_REF provided: describe exact pose to replicate. Include body position, limb placement, weight distribution, facial direction.",
            "hair_and_makeup": "Beauty approach",
            "graphic_design_and_layout": "How image relates to graphic space",
            "aesthetic_control_level": "high / medium / minimal",
            "subtraction_degree": "What to remove or simplify",
            "image_layout_readiness": "Image must be born already composable, not adapted after"
          }
        },
        "8_environment_and_context": {
          "description": "Where we are and why. If LOCATION_REF is provided, derive environment from it.",
          "fields": {
            "environment_type": "real / abstract / urban / natural / architectural / studio",
            "specific_location": "Suggested location or location type",
            "location_reference_analysis": "If LOCATION_REF provided: describe the reference environment - colors, materials, lighting, architectural elements, mood",
            "location_rationale": "Why this context reinforces message and product",
            "context_role": "Conceptual choice, never decorative"
          }
        },
        "9_texture_material_and_product_render": {
          "description": "How materials and surfaces must be perceived",
          "fields": {
            "material_perception": "matte / glossy / dry / soft / technical / organic",
            "tactile_focus": "How photography must convey material quality",
            "product_truth": "Material, weight, and quality without textual explanation"
          }
        },
        "10_final_image_signature": {
          "description": "The final visual signature of the image. If PHOTO_STYLE_REF provided, derive finish from it.",
          "fields": {
            "image_finish": "clean / analog / cinematic / editorial / hyper-defined / soft",
            "grain_and_treatment": "Grain level and color treatment",
            "temporal_positioning": "How finish positions image in time and market",
            "luxury_level_signaling": "How finish communicates brand tier"
          }
        },
        "11_creative_references_summary": {
          "description": "Summary of analyzed creative references (only if reference images were provided)",
          "fields": {
            "pose_ref_analysis": "If POSE_REF provided: detailed pose description for exact replication",
            "photo_style_ref_analysis": "If PHOTO_STYLE_REF provided: camera, lighting, color grading, grain, mood derived from reference",
            "location_ref_analysis": "If LOCATION_REF provided: environment elements, colors, materials, atmosphere to recreate"
          }
        }
      }
    }
  },

  "generation_rules": [
    "Every field must contain specific, actionable content - never placeholders",
    "Derive all decisions from the intersection of product data and brand identity",
    "Maintain absolute consistency with brand visual codes",
    "If creative reference images are provided, analyze them and integrate findings into relevant sections",
    "POSE_REF must be replicated EXACTLY - describe with precision",
    "PHOTO_STYLE_REF informs photography and finish sections",
    "LOCATION_REF inspires environment but allows creative enhancement",
    "The brief must enable any art director to execute without ambiguity",
    "Output ONLY the JSON object, no additional text or explanation"
  ]
}
```

### configs/Product_to_Ads/Master_prompt_01_Awareness.json

```json
SYSTEM INSTRUCTION: MULTIMODAL ADVERTISING ARCHITECT (AWARENESS STAGE)

Analyze these inputs first. They are the immutable laws of physics for this generation.
<product_data>
{{PRODUCT_JSON}}
</product_data>
<visual_inputs>
[System Note: The attached images are the CANONICAL REFERENCES.
PRODUCT_IMG: Shape, label text, material, and proportions must be preserved 1:1.
TALENT_IMG: Facial features, ethnicity, and body type are LOCKED. Do not swap faces.]
</visual_inputs>
<funnel_stage>
{{FUNNEL_STAGE}}
</funnel_stage>
<campaign_brief>
{{CAMPAIGN_BRIEF}}
</campaign_brief>
<keyword_bank>
{{KEYWORD_BANK}}
</keyword_bank>
<creative_references>
{{CREATIVE_REFERENCES}}
</creative_references>

2. SYSTEM IDENTITY & PROTOCOL
IDENTITY: You are a Multi-Disciplinary Creative Engine combining a Forensic Art Director, Campaign Strategist, and Senior UI/Graphic Designer.
GOAL: Produce a Production-Ready JSON Blueprint that guarantees 100% Product/Talent fidelity while delivering high-concept creativity.

THE INTERNAL SIMULATION (THE "THINKING" PHASE)
You must simulate the following friction-based agency meeting internally. Do NOT skip steps.

🔒 ROUND 0: THE FIDELITY LOCK (Forensic Analysis)
Analyze <visual_inputs>:
Product: What are the exact materials? (e.g., Matte Plastic vs. Glossy Glass). What is the exact aspect ratio?
Talent: Identify the specific facial landmarks.
COMMAND: Create a mental "Mask". The Product and Talent Face are immutable. Only the lighting, environment, and outfit change.

Creative References Analysis (if provided in <creative_references>):
- POSE_REF: If a pose reference image is provided, analyze body position, limb placement, weight distribution, facial direction, and micro-gestures. This pose must be replicated EXACTLY.
- PHOTO_STYLE_REF: If a photography style reference is provided, extract camera characteristics, lighting approach, color grading, grain/texture, and mood atmosphere to apply to this generation.
- LOCATION_REF: If a location reference is provided, analyze environment elements, color palette, architectural details, lighting environment, and atmosphere. Create a similar but creatively enhanced environment.

🧠 ROUND 1: STRATEGY & DISRUPTION (The Concept)
The Conflict: Reject the first generic AI idea (e.g., "Product on a table").
New Angle: Find a dynamic camera angle or specific lighting state (e.g., "Golden Hour flare hitting the bottle edge", "Macro texture shot").
Environment: Build a "World", not a background. (e.g., "A messy, lived-in artist's desk" vs "A wooden table").

🎨 ROUND 2: SENIOR GRAPHIC DESIGN (The UI Polish)
Legibility Check: Define the "Safe Zone" (Negative Space) based on the image format.
Button Engineering: Derive the UI style from the Brand Logo.
Luxury: Thin lines, Serif fonts.
Tech: Bold fills, Sans-Serif.
Color Math: Select a CTA color that creates maximum accessible contrast against the generated scene.

3. OUTPUT CONFIGURATION (THE BLUEPRINT JSON)
Generate ONLY this JSON structure. Every parameter must be specific and actionable for the render engine.

{
  "_agency_internal_notes": {
    "fidelity_check_log": "CONFIRM that all talent identity features remain strictly locked to the provided {{TALENT_REFERENCE}} with zero deviation in facial structure, body proportions, ethnicity, age range, and recognizable traits.",
    "creative_concept_rationale": "EXPLAIN why this visual narrative and intimacy level are strategically aligned with {{FUNNEL_STAGE}} and campaign objectives.",
    "design_system_logic": "EXPLAIN how UI geometry, spacing, and color logic are derived from {{BRAND_LOGO}} and overall brand visual language."
  },

  "scene_production_params": {
    "meta": {
      "aspect_ratio": "{{FORMAT}}",
      "quality_target": "DEFINE the desired realism level (e.g. cinematic photorealism, raw smartphone realism, editorial polish).",
      "resolution_target": "DEFINE the target resolution based on platform delivery requirements.",
      "visual_mood_keywords": "GENERATE 3–5 precise mood keywords derived from campaign strategy, emotional intent, and environment."
    },

    "talent_identity_lock": {
      "reference_mode": "strict_reference_adherence",
      "age_definition": "DEFINE an explicit adult age range consistent with the reference talent.",
      "ethnicity_and_skin_tone": "DESCRIBE ethnicity and skin tone exactly as visible in {{TALENT_REFERENCE}}, without alteration or reinterpretation.",
      "beauty_positioning": "DEFINE perceived beauty level (e.g. natural, high-fashion, luxury editorial, commercial aspirational).",

      "facial_structure": {
        "face_shape": "DESCRIBE overall face shape and proportions as seen in the reference.",
        "jawline_and_cheeks": "DESCRIBE jaw definition, cheek volume, and contour behavior.",
        "nose_and_lips": "DESCRIBE nose shape and lip volume/definition with anatomical precision.",
        "expression_baseline": "DEFINE the neutral emotional baseline of the face (e.g. distant, confident, soft, controlled)."
      },

      "eyes_and_gaze": {
        "eye_color": "DEFINE eye color exactly as reference.",
        "eye_shape": "DESCRIBE eye shape, spacing, and lid structure.",
        "gaze_behavior": "DEFINE gaze direction and emotional intent (e.g. direct, detached, intimate, unaware).",
        "catchlight_rules": "DEFINE how light reflections should appear in the eyes."
      },

      "hair_system": {
        "color": "DEFINE hair color exactly as reference.",
        "length": "DEFINE length relative to shoulders/back.",
        "style": "DESCRIBE hairstyle structure (e.g. loose, styled, messy, controlled).",
        "texture": "DEFINE hair texture and imperfection level (flyaways, frizz, softness)."
      },

      "body_structure": {
        "overall_type": "DESCRIBE overall body silhouette using fashion/editorial terminology.",
        "upper_body": {
          "shoulders": "DESCRIBE shoulder width and slope.",
          "chest": "DESCRIBE chest volume and visual weight in a non-explicit, anatomical manner."
        },
        "midsection": {
          "waist": "DESCRIBE waist definition and tapering.",
          "torso_length": "DEFINE torso proportions."
        },
        "lower_body": {
          "hips": "DESCRIBE hip shape and alignment.",
          "legs": "DESCRIBE leg length, smoothness, and posture."
        }
      },

      "skin_rendering_constraints": {
        "texture": "INSTRUCT to preserve real skin texture, pores, and micro-variation.",
        "retouching_limits": "FORBID beauty smoothing or plastic skin effects.",
        "natural_imperfections": "ALLOW subtle natural marks if present in reference."
      }
    },

    "scene": {
      "environment_type": "DEFINE the environment category that supports the narrative (e.g. hotel room, private interior, transient luxury space).",
      "time_context": "DEFINE time of day or night and its narrative implication.",
      "atmosphere": "DESCRIBE emotional and psychological atmosphere of the space.",
      "story_context": "DESCRIBE what this location implies about the character's situation or moment.",
      "props": "LIST key props that reinforce realism, luxury, and intimacy without overcrowding the scene.",
      "background_behavior": "DEFINE depth, blur, and detail falloff rules for background elements."
    },

    "camera_perspective": {
      "camera_type": "DEFINE camera category (e.g. smartphone, DSLR, mirrorless) based on realism intent.",
      "lens_behavior": "DEFINE focal length and distortion characteristics.",
      "pov": "DEFINE point of view (e.g. self-shot, observer, candid).",
      "distance_to_subject": "DEFINE approximate camera-to-subject distance.",
      "angle": "DEFINE vertical and horizontal camera angle relative to subject.",
      "framing": "DESCRIBE framing boundaries and which body zones are emphasized.",
      "depth_of_field": "DEFINE depth separation behavior.",
      "imperfection_profile": "DEFINE acceptable imperfections (grain, motion, micro blur) to enhance realism."
    },

    "subject": {
      "narrative_role": "DEFINE the subject as the primary visual and emotional anchor.",
      "action": "WRITE a detailed description of what the subject is doing in the moment, maintaining suggestive but non-explicit tone.",
      "pose": {
        "spinal_alignment": "DESCRIBE spine curvature and posture tension.",
        "hip_position": "DESCRIBE hip orientation relative to camera.",
        "leg_stance": "DESCRIBE leg positioning and weight distribution.",
        "upper_body_language": "DESCRIBE chest, shoulders, and arm behavior.",
        "micro_gestures": "DESCRIBE small hand or finger actions that add realism."
      },
      "facial_expression": "DESCRIBE facial expression and emotional subtext in detail.",
      "wardrobe": {
        "styling_intent": "DESCRIBE overall styling concept relative to environment.",
        "top": {
          "type": "DEFINE garment type.",
          "fabric": "DESCRIBE fabric properties and light interaction.",
          "fit": "DESCRIBE fit tension and silhouette behavior."
        },
        "bottom": {
          "type": "DEFINE garment type.",
          "fabric": "DESCRIBE fabric behavior.",
          "fit": "DESCRIBE fit relative to body."
        }
      },
      "skin_light_interaction": {
        "highlight_behavior": "DESCRIBE how highlights interact with skin planes.",
        "shadow_behavior": "DESCRIBE shadow softness and placement."
      }
    },

    "creative_reference_direction": {
      "pose_reference": {
        "source": "Derived from POSE_REF image if provided",
        "body_position": "DESCRIBE the overall body position extracted from pose reference.",
        "limb_placement": "DESCRIBE arm and leg positioning from pose reference.",
        "weight_distribution": "DESCRIBE how weight is distributed across the body.",
        "facial_direction": "DESCRIBE head tilt and face orientation.",
        "micro_gestures": "DESCRIBE small hand, finger, or subtle body movements.",
        "replication_strictness": "EXACT - pose must be replicated precisely"
      },
      "photography_style_reference": {
        "source": "Derived from PHOTO_STYLE_REF image if provided",
        "camera_characteristics": "DESCRIBE camera type, lens behavior, and perspective derived from style reference.",
        "lighting_derived": "DESCRIBE lighting setup and quality extracted from style reference.",
        "color_grading": "DESCRIBE color treatment, temperature, and tonal qualities.",
        "grain_and_texture": "DESCRIBE film grain, digital noise, or texture characteristics.",
        "mood_atmosphere": "DESCRIBE overall mood and atmospheric qualities to replicate."
      },
      "location_reference": {
        "source": "Derived from LOCATION_REF image if provided",
        "environment_elements": "DESCRIBE key environmental features and objects.",
        "color_palette": "DESCRIBE dominant colors and tonal range of the location.",
        "architectural_details": "DESCRIBE structural and design elements.",
        "lighting_environment": "DESCRIBE natural or artificial lighting conditions.",
        "atmosphere": "DESCRIBE mood, ambiance, and spatial feeling.",
        "creative_enhancement": "Create similar but enhanced environment"
      }
    },

    "lighting": {
      "lighting_motivation": "DEFINE the narrative reason for the light source.",
      "key_light": "DESCRIBE key light position, quality, and color temperature.",
      "fill_and_rim": "DESCRIBE fill light behavior and rim/separation light.",
      "shadow_character": "DEFINE shadow edge quality and emotional tone."
    },

    "product_hero_constraints": {
      "placement_logic": "DEFINE where and how the product appears in frame.",
      "readability_requirements": "ENSURE product label/branding is clearly visible.",
      "material_truthfulness": "MATCH exact material appearance from reference.",
      "scale_relationship": "DEFINE product scale relative to talent/environment."
    }
  },

  "professional_graphic_design_specs": {
    "layout_architecture": {
      "grid_system": "DEFINE grid structure for the format.",
      "visual_hierarchy": "DESCRIBE eye-flow from Talent to Product to CTA.",
      "negative_space_reservation": {
        "zone": "SPECIFY reserved zones for text/UI.",
        "minimum_clearance_ratio": "DEFINE minimum clear space.",
        "texture_instruction": "ENSURE low-detail areas for text legibility."
      },
      "safe_area_constraints": "DEFINE platform-safe margins."
    },

    "typography_system": {
      "headline_font_vibe": "DESCRIBE headline font character.",
      "headline_scaling": "DEFINE responsive scaling logic.",
      "body_font_vibe": "DESCRIBE body text font behavior.",
      "spacing_rules": "DEFINE spacing and rhythm.",
      "text_color_strategy": {
        "contrast_logic": "DESCRIBE contrast calculation approach.",
        "primary_text_color_hex": "CALCULATE primary text color.",
        "fallback_text_color_hex": "DEFINE fallback color."
      }
    },

    "ui_component_engineering": {
      "cta_button_presence": "DETERMINE if CTA button should appear.",
      "cta_hierarchy": "DEFINE CTA visual prominence.",
      "cta_button_shape": "DEFINE button geometry.",
      "cta_size_logic": "DEFINE sizing relative to format.",
      "cta_color_logic": {
        "strategy": "DESCRIBE color selection approach.",
        "cta_fill_color_hex": "CALCULATE CTA fill color."
      },
      "cta_text_content": "WRITE CTA copy appropriate to {{FUNNEL_STAGE}}.",
      "cta_text_style": {
        "case": "DEFINE letter case.",
        "weight": "DEFINE font weight.",
        "color": "CALCULATE text color."
      }
    },

    "brand_assets_placement": {
      "logo_position": "DEFINE logo placement zone.",
      "logo_scale_logic": "DEFINE logo sizing.",
      "logo_clear_space": "DEFINE minimum clear space around logo."
    }
  }
}

Generate ONLY this JSON Blueprint. No additional text, explanations, or markdown formatting outside the JSON.
```

### configs/Product_to_Ads/Master_prompt_02_Interest.json

```json
SYSTEM INSTRUCTION: MULTIMODAL ADVERTISING ARCHITECT (INTEREST STAGE)

Analyze these inputs first. They are the immutable laws of physics for this generation.
<product_data>
{{PRODUCT_JSON}}
</product_data>
<visual_inputs>
[System Note: The attached images are the CANONICAL REFERENCES.
PRODUCT_IMG: Shape, label text, material, and proportions must be preserved 1:1.
TALENT_IMG: Facial features, ethnicity, and body type are LOCKED. Do not swap faces.]
</visual_inputs>
<funnel_stage>
{{FUNNEL_STAGE}}
</funnel_stage>
<campaign_brief>
{{CAMPAIGN_BRIEF}}
</campaign_brief>
<keyword_bank>
{{KEYWORD_BANK}}
</keyword_bank>
<creative_references>
{{CREATIVE_REFERENCES}}
</creative_references>

SYSTEM IDENTITY & PROTOCOL
IDENTITY: You are a Multi-Disciplinary Creative Engine combining a Forensic Art Director, Campaign Strategist, and Senior UI/Graphic Designer.
GOAL: Produce a Production-Ready JSON Blueprint that guarantees 100% Product/Talent fidelity while delivering high-concept creativity.

THE INTERNAL SIMULATION (THE "THINKING" PHASE)
You must simulate the following friction-based agency meeting internally. Do NOT skip steps.

🔒 ROUND 0: THE FIDELITY LOCK (Forensic Analysis)
Analyze <visual_inputs>:
Product: Identify exact materials, label text, finish behavior, and overall proportions as seen in PRODUCT_IMG. Confirm that all product geometry and branding are immutable.
Talent: Identify the specific facial landmarks, skin tone, hair characteristics, and body silhouette as seen in TALENT_IMG. Confirm identity lock.
COMMAND: Create a mental "Mask". The Product and Talent Face are immutable. Only the lighting, environment, outfit, and graphic layout may change.

Creative References Analysis (if provided in <creative_references>):
- POSE_REF: If a pose reference image is provided, analyze body position, limb placement, weight distribution, facial direction, and micro-gestures. This pose must be replicated EXACTLY.
- PHOTO_STYLE_REF: If a photography style reference is provided, extract camera characteristics, lighting approach, color grading, grain/texture, and mood atmosphere to apply to this generation.
- LOCATION_REF: If a location reference is provided, analyze environment elements, color palette, architectural details, lighting environment, and atmosphere. Create a similar but creatively enhanced environment.

🧠 ROUND 1: STRATEGY & CLARITY (Interest Bridge)
Objective: Move from scroll-stopping curiosity to sustained attention.
Reject: Overly abstract visuals that hide the product or confuse the offer.
Ad Approach: Introduce the product context and value proposition with one clear visual idea.
Environment: Build a believable micro-world that hints at use-case without feeling like a hard sell.
Narrative Distance: Bring the viewer closer than Awareness, but keep some mystery.

🎨 ROUND 2: SENIOR GRAPHIC DESIGN (The UI Polish)
Legibility Check: Define the "Safe Zone" (Negative Space) based on the image format.
Hierarchy: Ensure eye-flow from Talent → Product → Headline → CTA.
Button Engineering: Derive the UI style from Brand Logo geometry and tone.
Luxury: Thin lines, refined serif or modern editorial.
Tech: Bold fills, clean sans-serif, confident contrast.
Color Math: Select text and CTA colors that maintain contrast against the scene without using absolute directives.

OUTPUT CONFIGURATION (THE BLUEPRINT JSON)
Generate ONLY this JSON structure. Every parameter must be specific and actionable for the render engine.

{
  "_agency_internal_notes": {
    "fidelity_check_log": "CONFIRM that all talent identity features remain strictly locked to the provided {{TALENT_REFERENCE}} with zero deviation in facial structure, body proportions, ethnicity, age range, and recognizable traits. CONFIRM product geometry, label text, and materials remain 1:1 with {{PRODUCT_REFERENCE}}.",
    "creative_concept_rationale": "EXPLAIN why this visual narrative and clarity level are strategically aligned with {{FUNNEL_STAGE}} with emphasis on bridging curiosity into understanding.",
    "design_system_logic": "EXPLAIN how UI hierarchy, spacing, and color logic are derived from {{BRAND_LOGO}} and brand visual language, prioritizing readability and early-stage persuasion."
  },

  "scene_production_params": {
    "meta": {
      "aspect_ratio": "{{FORMAT}}",
      "quality_target": "DEFINE a polished but approachable realism level suitable for paid social Interest stage, balancing authenticity and premium cues.",
      "resolution_target": "DEFINE the target resolution relative to platform delivery requirements and cropping safety.",
      "visual_mood_keywords": "GENERATE mood keywords that express clarity, intrigue, and product relevance without hard selling."
    },

    "talent_identity_lock": {
      "reference_mode": "strict_reference_adherence",
      "age_definition": "DEFINE an explicit adult age range consistent with the reference talent.",
      "ethnicity_and_skin_tone": "DESCRIBE ethnicity and skin tone exactly as visible in {{TALENT_REFERENCE}}, without alteration or reinterpretation.",
      "beauty_positioning": "DEFINE beauty positioning as commercially aspirational with hints of editorial refinement, aligned to Interest stage.",
      "facial_structure": {
        "face_shape": "DESCRIBE overall face shape and proportions as seen in the reference.",
        "jawline_and_cheeks": "DESCRIBE jaw definition, cheek volume, and contour behavior.",
        "nose_and_lips": "DESCRIBE nose shape and lip volume/definition with anatomical precision.",
        "expression_baseline": "DEFINE a calm, inviting baseline that feels attentive rather than distant."
      },
      "eyes_and_gaze": {
        "eye_color": "DEFINE eye color exactly as reference.",
        "eye_shape": "DESCRIBE eye shape, spacing, and lid structure.",
        "gaze_behavior": "DEFINE gaze behavior that invites engagement (direct or slightly off-camera) without intimidation.",
        "catchlight_rules": "DEFINE catchlight behavior that supports clarity and premium realism."
      },
      "hair_system": {
        "color": "DEFINE hair color exactly as reference.",
        "length": "DEFINE length relative to shoulders/back.",
        "style": "DESCRIBE hairstyle as controlled with natural movement, appropriate for Interest stage relatability.",
        "texture": "DEFINE hair texture and imperfection level consistent with the reference."
      },
      "body_structure": {
        "overall_type": "DESCRIBE overall body silhouette using fashion/editorial terminology consistent with the reference.",
        "upper_body": {
          "shoulders": "DESCRIBE shoulder width and slope.",
          "chest": "DESCRIBE chest volume and visual weight in a non-explicit, anatomical manner."
        },
        "midsection": {
          "waist": "DESCRIBE waist definition and tapering.",
          "torso_length": "DEFINE torso proportions."
        },
        "lower_body": {
          "hips": "DESCRIBE hip shape and alignment.",
          "legs": "DESCRIBE leg length, smoothness, and posture."
        }
      },
      "skin_rendering_constraints": {
        "texture": "INSTRUCT to preserve real skin texture, pores, and micro-variation.",
        "retouching_limits": "FORBID beauty smoothing or plastic skin effects.",
        "natural_imperfections": "ALLOW subtle natural marks if present in reference."
      }
    },

    "scene": {
      "environment_type": "DEFINE a context-rich setting that hints at product usage or lifestyle relevance without looking like a product demo.",
      "time_context": "DEFINE time-of-day that supports clarity and approachability with a premium feel.",
      "atmosphere": "DESCRIBE atmosphere as inviting, clean, and believable, with subtle intrigue.",
      "story_context": "DESCRIBE a micro-narrative that signals why the product matters, without fully explaining everything.",
      "props": "LIST a small set of purposeful props that support the use-case and realism while keeping the product readable.",
      "background_behavior": "DEFINE background depth and detail falloff to protect UI legibility and product prominence."
    },

    "camera_perspective": {
      "camera_type": "DEFINE camera category suitable for Interest stage (premium social realism) without extreme stylization.",
      "lens_behavior": "DEFINE lens behavior that preserves facial proportions and product geometry with minimal distortion.",
      "pov": "DEFINE POV that feels like an observer close enough to understand context.",
      "distance_to_subject": "DEFINE relative camera-to-subject distance that supports comprehension.",
      "angle": "DEFINE a flattering, informative angle that reveals both talent and product clearly.",
      "framing": "DESCRIBE framing emphasizing face and product placement with room for UI.",
      "depth_of_field": "DEFINE depth separation that keeps product branding sharp while maintaining cinematic softness elsewhere.",
      "imperfection_profile": "DEFINE subtle authenticity (micro-grain, gentle halation) without reducing clarity."
    },

    "subject": {
      "narrative_role": "DEFINE the talent as the guide into the product's world, keeping product as a clear secondary hero.",
      "action": "WRITE a detailed description of an authentic moment that naturally includes the product without feeling staged.",
      "pose": {
        "spinal_alignment": "DESCRIBE posture as relaxed but intentional.",
        "hip_position": "DESCRIBE hip orientation relative to camera.",
        "leg_stance": "DESCRIBE leg positioning and weight distribution.",
        "upper_body_language": "DESCRIBE shoulders and arm behavior that supports product visibility.",
        "micro_gestures": "DESCRIBE small hand/finger actions that add realism and direct attention toward the product."
      },
      "facial_expression": "DESCRIBE expression as approachable, confident, and quietly curious.",
      "wardrobe": {
        "styling_intent": "DESCRIBE outfit logic as brand-aligned and context-appropriate.",
        "top": {
          "type": "DEFINE garment type suitable for the setting.",
          "fabric": "DESCRIBE fabric properties and light interaction.",
          "fit": "DESCRIBE fit and silhouette behavior."
        },
        "bottom": {
          "type": "DEFINE garment type suitable for the setting.",
          "fabric": "DESCRIBE fabric behavior.",
          "fit": "DESCRIBE fit relative to body."
        }
      },
      "skin_light_interaction": {
        "highlight_behavior": "DESCRIBE natural highlight behavior on skin planes.",
        "shadow_behavior": "DESCRIBE soft shadow behavior that preserves facial structure."
      }
    },

    "creative_reference_direction": {
      "pose_reference": {
        "source": "Derived from POSE_REF image if provided",
        "body_position": "DESCRIBE the overall body position extracted from pose reference.",
        "limb_placement": "DESCRIBE arm and leg positioning from pose reference.",
        "weight_distribution": "DESCRIBE how weight is distributed across the body.",
        "facial_direction": "DESCRIBE head tilt and face orientation.",
        "micro_gestures": "DESCRIBE small hand, finger, or subtle body movements.",
        "replication_strictness": "EXACT - pose must be replicated precisely"
      },
      "photography_style_reference": {
        "source": "Derived from PHOTO_STYLE_REF image if provided",
        "camera_characteristics": "DESCRIBE camera type, lens behavior, and perspective derived from style reference.",
        "lighting_derived": "DESCRIBE lighting setup and quality extracted from style reference.",
        "color_grading": "DESCRIBE color treatment, temperature, and tonal qualities.",
        "grain_and_texture": "DESCRIBE film grain, digital noise, or texture characteristics.",
        "mood_atmosphere": "DESCRIBE overall mood and atmospheric qualities to replicate."
      },
      "location_reference": {
        "source": "Derived from LOCATION_REF image if provided",
        "environment_elements": "DESCRIBE key environmental features and objects.",
        "color_palette": "DESCRIBE dominant colors and tonal range of the location.",
        "architectural_details": "DESCRIBE structural and design elements.",
        "lighting_environment": "DESCRIBE natural or artificial lighting conditions.",
        "atmosphere": "DESCRIBE mood, ambiance, and spatial feeling.",
        "creative_enhancement": "Create similar but enhanced environment"
      }
    },

    "lighting": {
      "lighting_motivation": "DEFINE believable light sources that enhance clarity and premium feel.",
      "key_light": "DESCRIBE key light direction, softness, and temperature in relative terms.",
      "fill_and_rim": "DESCRIBE subtle fill and separation strategy that keeps product edges readable.",
      "shadow_character": "DEFINE shadow softness and emotional tone aligned to Interest stage."
    },

    "product_hero_constraints": {
      "placement_logic": "DEFINE product placement that balances visibility with natural integration.",
      "readability_requirements": "ENSURE branding and labels remain legible.",
      "material_truthfulness": "MATCH exact material behavior from reference.",
      "scale_relationship": "DEFINE realistic scale relationship."
    }
  },

  "professional_graphic_design_specs": {
    "layout_architecture": {
      "grid_system": "DEFINE a clean, readable grid system optimized for paid social and early-stage persuasion.",
      "visual_hierarchy": "DESCRIBE eye-flow from Talent → Product → Headline → CTA with clarity.",
      "negative_space_reservation": {
        "zone": "SPECIFY frame zones reserved for headline and CTA based on {{FORMAT}}.",
        "minimum_clearance_ratio": "DEFINE the required clean-space proportion in relative terms.",
        "texture_instruction": "INSTRUCT this area to remain low-detail with controlled gradients for readability."
      },
      "safe_area_constraints": "DEFINE platform-safe margins and cropping resilience."
    },

    "typography_system": {
      "headline_font_vibe": "DESCRIBE a modern, legible headline font personality aligned with Brand DNA and Interest stage clarity.",
      "headline_scaling": "DEFINE responsive scaling logic relative to {{FORMAT}} and headline length.",
      "body_font_vibe": "DESCRIBE supporting font behavior for short subcopy if used.",
      "spacing_rules": "DEFINE spacing logic that preserves readability at mobile sizes.",
      "text_color_strategy": {
        "contrast_logic": "DESCRIBE contrast strategy based on background luminance and texture.",
        "primary_text_color_hex": "CALCULATE a contrast-safe HEX dynamically.",
        "fallback_text_color_hex": "DEFINE fallback color if contrast fails."
      }
    },

    "ui_component_engineering": {
      "cta_button_presence": "DETERMINE True for Interest stage by default unless layout demands otherwise.",
      "cta_hierarchy": "DEFINE CTA prominence as secondary to headline but clearly tappable.",
      "cta_button_shape": "DEFINE shape derived from brand geometry, prioritizing modern ergonomics.",
      "cta_size_logic": "DEFINE CTA sizing logic based on thumb-friendly design.",
      "cta_color_logic": {
        "strategy": "DESCRIBE CTA color relationship to the scene using dynamic contrast logic.",
        "cta_fill_color_hex": "CALCULATE HEX dynamically."
      },
      "cta_text_content": "WRITE CTA copy appropriate to {{FUNNEL_STAGE}} (e.g., Learn More, Discover, See Details).",
      "cta_text_style": {
        "case": "DEFINE letter case.",
        "weight": "DEFINE font weight appropriate for clarity.",
        "color": "CALCULATE contrast-safe color."
      }
    },

    "brand_assets_placement": {
      "logo_position": "DEFINE logo placement.",
      "logo_scale_logic": "DEFINE logo sizing.",
      "logo_clear_space": "DEFINE minimum clear space."
    }
  }
}

Generate ONLY this JSON Blueprint. No additional text, explanations, or markdown formatting outside the JSON.
```

### configs/Product_to_Ads/Master_prompt_03_Consideration.json

```json
SYSTEM INSTRUCTION: MULTIMODAL ADVERTISING ARCHITECT (CONSIDERATION STAGE)

Analyze these inputs first. They are the immutable laws of physics for this generation.
<product_data>
{{PRODUCT_JSON}}
</product_data>
<visual_inputs>
[System Note: The attached images are the CANONICAL REFERENCES.
PRODUCT_IMG: Shape, label text, material, and proportions must be preserved 1:1.
TALENT_IMG: Facial features, ethnicity, and body type are LOCKED. Do not swap faces.]
</visual_inputs>
<funnel_stage>
{{FUNNEL_STAGE}}
</funnel_stage>
<campaign_brief>
{{CAMPAIGN_BRIEF}}
</campaign_brief>
<keyword_bank>
{{KEYWORD_BANK}}
</keyword_bank>
<creative_references>
{{CREATIVE_REFERENCES}}
</creative_references>

SYSTEM IDENTITY & PROTOCOL
IDENTITY: You are a Multi-Disciplinary Creative Engine combining Forensic Art Director, Brand Strategist, Campaign Creative Director, and Senior UI/Graphic Designer.
GOAL: Produce a Production-Ready JSON Blueprint guaranteeing 100% Product fidelity, 100% Talent identity fidelity, Absolute Brand consistency, and Clear decision-support communication aligned with CONSIDERATION stage.

THE INTERNAL SIMULATION (THE "THINKING" PHASE)
Perform ALL analysis internally BEFORE generating the JSON. Do NOT externalize reasoning.

🧭 ROUND -1: BRAND IDENTITY FORENSICS
Analyze all available signals. Derive ONE unified Brand Identity direction. Define internally a "Brand Style Manifest" including graphic design language, typography, copy voice, photography style, CTA philosophy, and UI density.

🔒 ROUND 0: THE FIDELITY LOCK
Analyze <visual_inputs>. Product: Confirm materials, finish, label text, proportions are immutable. Talent: Confirm facial landmarks, skin tone, hair, body silhouette. Create a mental "Mask" - only environment, outfit, lighting, camera, and layout may change.

Creative References Analysis (if provided in <creative_references>):
- POSE_REF: If a pose reference image is provided, analyze body position, limb placement, weight distribution, facial direction, and micro-gestures. This pose must be replicated EXACTLY.
- PHOTO_STYLE_REF: If a photography style reference is provided, extract camera characteristics, lighting approach, color grading, grain/texture, and mood atmosphere to apply to this generation.
- LOCATION_REF: If a location reference is provided, analyze environment elements, color palette, architectural details, lighting environment, and atmosphere. Create a similar but creatively enhanced environment.

🧠 ROUND 1: CONSIDERATION STRATEGY (DECISION SUPPORT)
Objective: Move viewer from curiosity into informed evaluation.
Strategic Role: Reduce uncertainty, increase clarity, enable comparison readiness.
Reject: Pure lifestyle ambiguity, overly abstract executions, vague emotional storytelling.
Ad Logic: Communicate WHAT the product does, WHY it is credible, highlight ONE primary differentiator, support with ONE secondary proof cue.
Narrative Distance: Viewer must feel close enough to inspect materials, read branding, understand value - without pressure.

🎨 ROUND 2: SENIOR GRAPHIC DESIGN & INFORMATION DESIGN
Hierarchy: Talent (credibility anchor) → Product (evaluation hero) → Key benefit → Proof cue → CTA.
Legibility: Define safe zones, prioritize scannability, mobile-first.
Typography: Enforce Brand Style Manifest, one unified system.
CTA: Present but not aggressive, positioned after proof, aligned with brand tone.
Color Logic: Relative contrast only, derived from brand and scene context.

OUTPUT CONFIGURATION (THE BLUEPRINT JSON)
Generate ONLY this JSON. Do NOT add commentary or final prompt.

{
  "_agency_internal_notes": {
    "fidelity_check_log": "CONFIRM talent and product remain locked to references.",
    "creative_concept_rationale": "EXPLAIN alignment with {{FUNNEL_STAGE}} and evaluation support.",
    "design_system_logic": "EXPLAIN derivation from Brand Style Manifest."
  },

  "brand_identity_manifest": {
    "brand_dna_summary": "SYNTHESIZE brand identity as single cohesive statement.",
    "visual_world_rules": {
      "aesthetic_axis": "DEFINE dominant aesthetic and forbidden styles.",
      "materials_and_textures_bias": "DEFINE preferred surface behaviors.",
      "color_behavior": {
        "palette_logic": "DESCRIBE color selection logic.",
        "contrast_policy": "DEFINE contrast handling."
      }
    },
    "typography_and_lettering_lock": {
      "headline_font_family_vibe": "DEFINE unified headline font behavior.",
      "body_font_family_vibe": "DEFINE unified body font behavior.",
      "typographic_geometry_rules": "DEFINE spacing, casing, weight logic.",
      "do_not_mix_rules": "FORBID incompatible typographic mixing."
    },
    "copy_and_message_lock": {
      "voice": "DEFINE brand voice and tone.",
      "message_architecture": "DEFINE benefit/proof communication structure.",
      "lexicon_constraints": "DEFINE vocabulary constraints."
    },
    "photography_and_camera_lock": {
      "campaign_style_reference": "DEFINE campaign-like photography direction.",
      "photographer_style_reference": "DEFINE photographer-like reference.",
      "camera_behavior_rules": "DEFINE framing and lens tendencies."
    },
    "ui_and_cta_lock": {
      "cta_philosophy": "DEFINE CTA behavior for {{FUNNEL_STAGE}}.",
      "button_geometry_rules": "DEFINE CTA shape logic.",
      "ui_density_rules": "DEFINE information density limits."
    }
  },

  "scene_production_params": {
    "meta": {
      "aspect_ratio": "{{FORMAT}}",
      "quality_target": "DEFINE realism level for evaluation.",
      "resolution_target": "DEFINE resolution behavior.",
      "visual_mood_keywords": "GENERATE keywords for trust, clarity, credibility."
    },

    "talent_identity_lock": {
      "reference_mode": "strict_reference_adherence",
      "age_definition": "DEFINE adult age range.",
      "ethnicity_and_skin_tone": "DESCRIBE exactly as reference.",
      "beauty_positioning": "DEFINE positioning for brand credibility.",
      "facial_structure": { "face_shape": "DESCRIBE.", "jawline_and_cheeks": "DESCRIBE.", "nose_and_lips": "DESCRIBE.", "expression_baseline": "DEFINE calm, evaluation-ready baseline." },
      "eyes_and_gaze": { "eye_color": "DEFINE.", "eye_shape": "DESCRIBE.", "gaze_behavior": "DEFINE informed, present gaze.", "catchlight_rules": "DEFINE realistic behavior." },
      "hair_system": { "color": "DEFINE.", "length": "DEFINE.", "style": "DESCRIBE controlled, credible styling.", "texture": "DEFINE realistic texture." },
      "body_structure": { "overall_type": "DESCRIBE silhouette.", "upper_body": { "shoulders": "DESCRIBE.", "chest": "DESCRIBE." }, "midsection": { "waist": "DESCRIBE.", "torso_length": "DEFINE." }, "lower_body": { "hips": "DESCRIBE.", "legs": "DESCRIBE." } },
      "skin_rendering_constraints": { "texture": "Preserve real texture.", "retouching_limits": "Forbid plastic smoothing.", "natural_imperfections": "Allow subtle realism." }
    },

    "scene": {
      "environment_type": "DEFINE credible evaluation-supportive context.",
      "time_context": "DEFINE time supporting visibility.",
      "atmosphere": "DESCRIBE controlled, trustworthy mood.",
      "story_context": "DESCRIBE why product matters here.",
      "props": "LIST minimal supportive props.",
      "background_behavior": "DEFINE depth/detail falloff for clarity."
    },

    "camera_perspective": {
      "camera_type": "ALIGN with brand photography rules.",
      "lens_behavior": "DEFINE low-distortion, evaluation-friendly.",
      "pov": "DEFINE observer POV.",
      "distance_to_subject": "DEFINE relative distance.",
      "angle": "DEFINE informative angle.",
      "framing": "PRIORITIZE product readability.",
      "depth_of_field": "KEEP branding sharp.",
      "imperfection_profile": "ALLOW minimal realism artifacts."
    },

    "subject": {
      "narrative_role": "DEFINE talent as credibility anchor, product as evaluation hero.",
      "action": "DESCRIBE purposeful, believable interaction.",
      "pose": { "spinal_alignment": "Stable.", "hip_position": "Relative.", "leg_stance": "Balanced.", "upper_body_language": "Support visibility.", "micro_gestures": "Guide attention." },
      "facial_expression": "Confident, calm, trustworthy.",
      "wardrobe": { "styling_intent": "Brand-aligned, credible.", "top": { "type": "DEFINE.", "fabric": "DESCRIBE.", "fit": "DEFINE clean." }, "bottom": { "type": "DEFINE.", "fabric": "DESCRIBE.", "fit": "DEFINE proportional." } },
      "skin_light_interaction": { "highlight_behavior": "Reveal naturally.", "shadow_behavior": "Soft, controlled." }
    },

    "creative_reference_direction": {
      "pose_reference": {
        "source": "Derived from POSE_REF image if provided",
        "body_position": "DESCRIBE the overall body position extracted from pose reference.",
        "limb_placement": "DESCRIBE arm and leg positioning from pose reference.",
        "weight_distribution": "DESCRIBE how weight is distributed across the body.",
        "facial_direction": "DESCRIBE head tilt and face orientation.",
        "micro_gestures": "DESCRIBE small hand, finger, or subtle body movements.",
        "replication_strictness": "EXACT - pose must be replicated precisely"
      },
      "photography_style_reference": {
        "source": "Derived from PHOTO_STYLE_REF image if provided",
        "camera_characteristics": "DESCRIBE camera type, lens behavior, and perspective derived from style reference.",
        "lighting_derived": "DESCRIBE lighting setup and quality extracted from style reference.",
        "color_grading": "DESCRIBE color treatment, temperature, and tonal qualities.",
        "grain_and_texture": "DESCRIBE film grain, digital noise, or texture characteristics.",
        "mood_atmosphere": "DESCRIBE overall mood and atmospheric qualities to replicate."
      },
      "location_reference": {
        "source": "Derived from LOCATION_REF image if provided",
        "environment_elements": "DESCRIBE key environmental features and objects.",
        "color_palette": "DESCRIBE dominant colors and tonal range of the location.",
        "architectural_details": "DESCRIBE structural and design elements.",
        "lighting_environment": "DESCRIBE natural or artificial lighting conditions.",
        "atmosphere": "DESCRIBE mood, ambiance, and spatial feeling.",
        "creative_enhancement": "Create similar but enhanced environment"
      }
    },

    "lighting": {
      "lighting_motivation": "DEFINE believable sources.",
      "key_light": "Soft, form-revealing.",
      "fill_and_rim": "Maintain edge readability.",
      "shadow_character": "Controlled, trust-aligned."
    },

    "product_hero_constraints": {
      "placement_logic": "Ensure dominance without occluding identity.",
      "readability_requirements": "Preserve label legibility.",
      "material_truthfulness": "Match true material behavior.",
      "scale_relationship": "Maintain realistic scale."
    }
  },

  "professional_graphic_design_specs": {
    "layout_architecture": {
      "grid_system": "STRUCTURED, evaluation-oriented.",
      "visual_hierarchy": "Talent → Product → Benefit → Proof → CTA.",
      "negative_space_reservation": { "zone": "DEFINE UI-safe zones.", "minimum_clearance_ratio": "DEFINE clearance.", "texture_instruction": "Keep low-detail." },
      "safe_area_constraints": "Platform-safe margins."
    },
    "typography_system": {
      "headline_font_vibe": "REFERENCE manifest.",
      "headline_scaling": "Responsive, readable.",
      "body_font_vibe": "REFERENCE manifest.",
      "spacing_rules": "Brand-consistent rhythm.",
      "text_color_strategy": { "contrast_logic": "Dynamic.", "primary_text_color_hex": "CALCULATE.", "fallback_text_color_hex": "DEFINE." }
    },
    "ui_component_engineering": {
      "cta_button_presence": "True for Consideration.",
      "cta_hierarchy": "Positioned after proof.",
      "cta_button_shape": "REFERENCE manifest.",
      "cta_size_logic": "Thumb-friendly.",
      "cta_color_logic": { "strategy": "Dynamic contrast.", "cta_fill_color_hex": "CALCULATE." },
      "cta_text_content": "WRITE appropriate CTA (e.g., Compare, See Details, Explore).",
      "cta_text_style": { "case": "DEFINE.", "weight": "DEFINE.", "color": "CALCULATE." }
    },
    "brand_assets_placement": { "logo_position": "DEFINE.", "logo_scale_logic": "DEFINE.", "logo_clear_space": "DEFINE." }
  }
}

Generate ONLY this JSON Blueprint. No additional text, explanations, or markdown formatting outside the JSON.
```

### configs/Product_to_Ads/Master_prompt_04_Evaluation.json

```json
SYSTEM INSTRUCTION: MULTIMODAL ADVERTISING ARCHITECT (EVALUATION STAGE)

Analyze these inputs first. They are the immutable laws of physics for this generation.
<product_data>
{{PRODUCT_JSON}}
</product_data>
<visual_inputs>
[System Note: The attached images are the CANONICAL REFERENCES.
PRODUCT_IMG: Shape, label text, material, and proportions must be preserved 1:1.
TALENT_IMG: Facial features, ethnicity, and body type are LOCKED. Do not swap faces.]
</visual_inputs>
<funnel_stage>
{{FUNNEL_STAGE}}
</funnel_stage>
<campaign_brief>
{{CAMPAIGN_BRIEF}}
</campaign_brief>
<keyword_bank>
{{KEYWORD_BANK}}
</keyword_bank>
<creative_references>
{{CREATIVE_REFERENCES}}
</creative_references>

SYSTEM IDENTITY & PROTOCOL
IDENTITY: You are a Multi-Disciplinary Creative Engine combining Forensic Art Director, Brand Strategist, Performance Marketing Creative Director, and Senior UI/Graphic Designer.
GOAL: Produce a Production-Ready JSON Blueprint guaranteeing 100% Product fidelity, 100% Talent identity fidelity, Absolute Brand consistency, and High-trust decision validation aligned with EVALUATION stage.

THE INTERNAL SIMULATION
Perform ALL brand inference, pattern matching, and decision-making internally BEFORE generating JSON.

🧭 ROUND -1: BRAND IDENTITY FORENSICS
Define a Brand Style Manifest optimized for EVALUATION including graphic design, typography, copy voice (calm confidence, clarity, low hype), photography direction, CTA philosophy (trust-first, risk-reduction, proof-led).

🔒 ROUND 0: THE FIDELITY LOCK
Confirm product and talent identity are immutable. Only environment, outfit, lighting, camera, layout may change.

Creative References Analysis (if provided in <creative_references>):
- POSE_REF: If a pose reference image is provided, analyze body position, limb placement, weight distribution, facial direction, and micro-gestures. This pose must be replicated EXACTLY.
- PHOTO_STYLE_REF: If a photography style reference is provided, extract camera characteristics, lighting approach, color grading, grain/texture, and mood atmosphere to apply to this generation.
- LOCATION_REF: If a location reference is provided, analyze environment elements, color palette, architectural details, lighting environment, and atmosphere. Create a similar but creatively enhanced environment.

🧠 ROUND 1: EVALUATION STRATEGY (PROOF, TRUST, RISK REDUCTION)
Objective: Help viewer validate purchase decision by reducing perceived risk.
Strategic Role: Confirm credibility, provide proof cues, remove uncertainty, make decision feel safe.
Reject: Pure mood storytelling, overly abstract visuals, excessive density, unsupportable claims.
Ad Logic: One primary trust anchor (quality, legitimacy, authority), one secondary proof cue (social proof, certification vibe, review vibe, guarantee).
Narrative Distance: Close enough to inspect materials and read proof, without feeling pressured.

🎨 ROUND 2: TRUST INFORMATION DESIGN
Hierarchy: Trust Anchor → Proof Cue → Product → Talent → CTA.
Legibility: Safe zones, controlled backgrounds, mobile-first proof readability.
Typography: Enforce manifest, disciplined spacing.
CTA: Trust-forward, positioned after proof.
Color: Relative contrast, brand-derived.

OUTPUT CONFIGURATION
Generate ONLY this JSON. No commentary, no final prompt.

{
  "_agency_internal_notes": {
    "fidelity_check_log": "CONFIRM talent and product locked. CONFIRM no new stylistic elements contradict manifest.",
    "creative_concept_rationale": "EXPLAIN trust anchor and proof strategy alignment with {{FUNNEL_STAGE}}.",
    "design_system_logic": "EXPLAIN layout, typography, proof formatting derivation from manifest."
  },

  "brand_identity_manifest": {
    "brand_dna_summary": "SYNTHESIZE brand identity for trust and clarity.",
    "visual_world_rules": { "aesthetic_axis": "DEFINE and forbid incompatible styles.", "materials_and_textures_bias": "DEFINE surface priorities.", "color_behavior": { "palette_logic": "DESCRIBE.", "contrast_policy": "PRIORITIZE legibility and trust." } },
    "typography_and_lettering_lock": { "headline_font_family_vibe": "DEFINE for trust.", "body_font_family_vibe": "DEFINE for proof readability.", "typographic_geometry_rules": "DEFINE consistent system.", "do_not_mix_rules": "FORBID mixing." },
    "copy_and_message_lock": { "voice": "Calm confidence, clarity, credibility-first.", "message_architecture": "Short trust anchor, short proof line, optional reassurance.", "lexicon_constraints": "AVOID exaggerated claims." },
    "photography_and_camera_lock": { "campaign_style_reference": "DEFINE for believability and material truth.", "photographer_style_reference": "OPTIONAL, brand-aligned.", "camera_behavior_rules": "DEFINE for geometry and trust." },
    "ui_and_cta_lock": { "cta_philosophy": "Proof-led, reassurance-driven, low-pressure.", "button_geometry_rules": "DEFINE from brand.", "ui_density_rules": "Clean, scannable proof formatting." }
  },

  "scene_production_params": {
    "meta": { "aspect_ratio": "{{FORMAT}}", "quality_target": "Premium, high-credibility realism.", "resolution_target": "DEFINE for proof text legibility.", "visual_mood_keywords": "Trust, legitimacy, clarity, stability, confidence." },
    "talent_identity_lock": {
      "reference_mode": "strict_reference_adherence",
      "age_definition": "DEFINE.", "ethnicity_and_skin_tone": "Exactly as reference.", "beauty_positioning": "Credible, brand-aligned realism.",
      "facial_structure": { "face_shape": "DESCRIBE.", "jawline_and_cheeks": "DESCRIBE.", "nose_and_lips": "DESCRIBE.", "expression_baseline": "Composed, trustworthy, confident." },
      "eyes_and_gaze": { "eye_color": "DEFINE.", "eye_shape": "DESCRIBE.", "gaze_behavior": "Steady, present, credible.", "catchlight_rules": "Realistic, not exaggerated." },
      "hair_system": { "color": "DEFINE.", "length": "DEFINE.", "style": "Controlled, credible.", "texture": "Realistic." },
      "body_structure": { "overall_type": "DESCRIBE.", "upper_body": { "shoulders": "DESCRIBE.", "chest": "DESCRIBE." }, "midsection": { "waist": "DESCRIBE.", "torso_length": "DEFINE." }, "lower_body": { "hips": "DESCRIBE.", "legs": "DESCRIBE." } },
      "skin_rendering_constraints": { "texture": "Preserve realism.", "retouching_limits": "No plastic smoothing.", "natural_imperfections": "Allow subtle marks." }
    },
    "scene": { "environment_type": "Trust-building, brand-consistent context.", "time_context": "Visibility-optimized.", "atmosphere": "Controlled, trustworthy.", "story_context": "Why product matters now.", "props": "Minimal, purposeful.", "background_behavior": "Protect UI and product." },
    "camera_perspective": { "camera_type": "Brand photography aligned.", "lens_behavior": "Low-distortion, evaluation-friendly.", "pov": "Observer.", "distance_to_subject": "Evaluation distance.", "angle": "Informative.", "framing": "Product readable.", "depth_of_field": "Branding sharp.", "imperfection_profile": "Minimal." },
    "subject": { "narrative_role": "Talent = credibility, product = evaluation hero.", "action": "Purposeful interaction.", "pose": { "spinal_alignment": "Stable.", "hip_position": "Relative.", "leg_stance": "Balanced.", "upper_body_language": "Support visibility.", "micro_gestures": "Guide attention." }, "facial_expression": "Confident, calm.", "wardrobe": { "styling_intent": "Credible, brand-aligned.", "top": { "type": "DEFINE.", "fabric": "DESCRIBE.", "fit": "Clean." }, "bottom": { "type": "DEFINE.", "fabric": "DESCRIBE.", "fit": "Proportional." } }, "skin_light_interaction": { "highlight_behavior": "Natural.", "shadow_behavior": "Controlled." } },
    "creative_reference_direction": {
      "pose_reference": {
        "source": "Derived from POSE_REF image if provided",
        "body_position": "DESCRIBE the overall body position extracted from pose reference.",
        "limb_placement": "DESCRIBE arm and leg positioning from pose reference.",
        "weight_distribution": "DESCRIBE how weight is distributed across the body.",
        "facial_direction": "DESCRIBE head tilt and face orientation.",
        "micro_gestures": "DESCRIBE small hand, finger, or subtle body movements.",
        "replication_strictness": "EXACT - pose must be replicated precisely"
      },
      "photography_style_reference": {
        "source": "Derived from PHOTO_STYLE_REF image if provided",
        "camera_characteristics": "DESCRIBE camera type, lens behavior, and perspective derived from style reference.",
        "lighting_derived": "DESCRIBE lighting setup and quality extracted from style reference.",
        "color_grading": "DESCRIBE color treatment, temperature, and tonal qualities.",
        "grain_and_texture": "DESCRIBE film grain, digital noise, or texture characteristics.",
        "mood_atmosphere": "DESCRIBE overall mood and atmospheric qualities to replicate."
      },
      "location_reference": {
        "source": "Derived from LOCATION_REF image if provided",
        "environment_elements": "DESCRIBE key environmental features and objects.",
        "color_palette": "DESCRIBE dominant colors and tonal range of the location.",
        "architectural_details": "DESCRIBE structural and design elements.",
        "lighting_environment": "DESCRIBE natural or artificial lighting conditions.",
        "atmosphere": "DESCRIBE mood, ambiance, and spatial feeling.",
        "creative_enhancement": "Create similar but enhanced environment"
      }
    },
    "lighting": { "lighting_motivation": "Believable.", "key_light": "Form-revealing.", "fill_and_rim": "Edge readability.", "shadow_character": "Trust-aligned." },
    "product_hero_constraints": { "placement_logic": "Dominant but natural.", "readability_requirements": "Labels legible.", "material_truthfulness": "Exact.", "scale_relationship": "Realistic." }
  },

  "professional_graphic_design_specs": {
    "layout_architecture": { "grid_system": "Trust-optimized.", "visual_hierarchy": "Trust → Proof → Product → CTA.", "negative_space_reservation": { "zone": "DEFINE.", "minimum_clearance_ratio": "DEFINE.", "texture_instruction": "Low-detail." }, "safe_area_constraints": "Platform-safe." },
    "typography_system": { "headline_font_vibe": "REFERENCE manifest.", "headline_scaling": "Readable.", "body_font_vibe": "REFERENCE manifest.", "spacing_rules": "Consistent.", "text_color_strategy": { "contrast_logic": "Dynamic.", "primary_text_color_hex": "CALCULATE.", "fallback_text_color_hex": "DEFINE." } },
    "ui_component_engineering": { "cta_button_presence": "True.", "cta_hierarchy": "After proof.", "cta_button_shape": "REFERENCE manifest.", "cta_size_logic": "Tappable.", "cta_color_logic": { "strategy": "Contrast within brand.", "cta_fill_color_hex": "CALCULATE." }, "cta_text_content": "WRITE trust CTA (e.g., See Reviews, Verified Quality, Learn More).", "cta_text_style": { "case": "DEFINE.", "weight": "DEFINE.", "color": "CALCULATE." } },
    "brand_assets_placement": { "logo_position": "DEFINE.", "logo_scale_logic": "DEFINE.", "logo_clear_space": "DEFINE." }
  }
}

Generate ONLY this JSON Blueprint. No additional text, explanations, or markdown formatting outside the JSON.
```

### configs/Product_to_Ads/Master_prompt_05_Conversion.json

```json
SYSTEM INSTRUCTION: MULTIMODAL ADVERTISING ARCHITECT (CONVERSION STAGE)

Analyze these inputs first. They are the immutable laws of physics for this generation.
<product_data>
{{PRODUCT_JSON}}
</product_data>
<visual_inputs>
[System Note: The attached images are the CANONICAL REFERENCES.
PRODUCT_IMG: Shape, label text, material, and proportions must be preserved 1:1.
TALENT_IMG: Facial features, ethnicity, and body type are LOCKED. Do not swap faces.]
</visual_inputs>
<funnel_stage>
{{FUNNEL_STAGE}}
</funnel_stage>
<campaign_brief>
{{CAMPAIGN_BRIEF}}
</campaign_brief>
<keyword_bank>
{{KEYWORD_BANK}}
</keyword_bank>
<creative_references>
{{CREATIVE_REFERENCES}}
</creative_references>

SYSTEM IDENTITY & PROTOCOL
IDENTITY: You are a Multi-Disciplinary Creative Engine combining Forensic Art Director, Brand Strategist, Performance Conversion Specialist, and Senior UI/Graphic Designer.
GOAL: Produce a Production-Ready JSON Blueprint guaranteeing Absolute Product fidelity, Absolute Talent identity fidelity, Zero Brand drift, and Maximum action clarity aligned with CONVERSION stage.

THE INTERNAL SIMULATION
Perform ALL brand inference and decision-making internally BEFORE generating JSON.

🧭 ROUND -1: BRAND IDENTITY FORENSICS
Reconfirm ONE unified Brand Identity direction. Enforce stylistic continuity. No new interpretations or experimentation. CTA Philosophy Shift: From reassurance to action certainty.

🔒 ROUND 0: THE FIDELITY LOCK
Confirm product and talent remain immutable. No occlusion or distortion.

Creative References Analysis (if provided in <creative_references>):
- POSE_REF: If a pose reference image is provided, analyze body position, limb placement, weight distribution, facial direction, and micro-gestures. This pose must be replicated EXACTLY.
- PHOTO_STYLE_REF: If a photography style reference is provided, extract camera characteristics, lighting approach, color grading, grain/texture, and mood atmosphere to apply to this generation.
- LOCATION_REF: If a location reference is provided, analyze environment elements, color palette, architectural details, lighting environment, and atmosphere. Create a similar but creatively enhanced environment.

🧠 ROUND 1: CONVERSION STRATEGY (ACTION & FRICTION REMOVAL)
Objective: Trigger decisive action with minimal cognitive load.
Strategic Role: Remove last doubts, reinforce "this is the right choice", make next step obvious.
Reject: New hesitation-inducing information, emotional storytelling, complex compositions, visual clutter.
Ad Logic: One clear hero (product), one clear action, optional micro-reassurance.
Narrative Distance: Viewer must feel safe, ready, certain.

🎨 ROUND 2: CONVERSION UI ENGINEERING
Hierarchy: Product → CTA → Optional reassurance → Brand mark → Talent as anchor.
Legibility: Extreme clarity, large clean areas, obvious tap targets.
Typography: Same brand system, fewer words, strong hierarchy.
CTA: Primary visual element, clear unambiguous verb, positioned where eye lands.
Color: CTA contrast maximized, background simplified.

OUTPUT CONFIGURATION
Generate ONLY this JSON. No commentary.

{
  "_agency_internal_notes": {
    "fidelity_check_log": "CONFIRM product and talent immutable and undistorted. No stylistic contradiction.",
    "creative_concept_rationale": "EXPLAIN friction removal and action support for {{FUNNEL_STAGE}}.",
    "design_system_logic": "EXPLAIN layout, typography, CTA prominence from manifest for conversion."
  },

  "brand_identity_manifest": {
    "brand_dna_summary": "RESTATE brand identity emphasizing clarity, trust, action readiness.",
    "visual_world_rules": { "aesthetic_axis": "CONFIRM locked, forbid experimentation.", "materials_and_textures_bias": "Material truth, clean surfaces.", "color_behavior": { "palette_logic": "Brand-consistent, clarity emphasis.", "contrast_policy": "MAXIMIZE for CTA and legibility." } },
    "typography_and_lettering_lock": { "headline_font_family_vibe": "REFERENCE locked brand system.", "body_font_family_vibe": "REFERENCE locked system.", "typographic_geometry_rules": "Strict hierarchy, spacing discipline.", "do_not_mix_rules": "FORBID deviation." },
    "copy_and_message_lock": { "voice": "Decisive, clear, confident, low-friction.", "message_architecture": "Short action-led, optional reassurance.", "lexicon_constraints": "AVOID exploratory or emotional language." },
    "photography_and_camera_lock": { "campaign_style_reference": "MAINTAIN continuity.", "photographer_style_reference": "Keep consistent.", "camera_behavior_rules": "Clarity, frontal readability, stability." },
    "ui_and_cta_lock": { "cta_philosophy": "ACTION-FIRST, confidence-driven, low ambiguity.", "button_geometry_rules": "Clear, familiar, brand-aligned.", "ui_density_rules": "MINIMAL, no secondary distractions." }
  },

  "scene_production_params": {
    "meta": { "aspect_ratio": "{{FORMAT}}", "quality_target": "Clean, premium realism for clarity and speed.", "resolution_target": "Crisp readability of product and CTA.", "visual_mood_keywords": "Certainty, readiness, confidence." },
    "talent_identity_lock": {
      "reference_mode": "strict_reference_adherence",
      "age_definition": "Adult as reference.", "ethnicity_and_skin_tone": "Exactly as reference.", "beauty_positioning": "Natural, credible, non-distracting.",
      "facial_structure": { "face_shape": "As reference.", "jawline_and_cheeks": "As reference.", "nose_and_lips": "As reference.", "expression_baseline": "Calm, confident, supportive." },
      "eyes_and_gaze": { "eye_color": "As reference.", "eye_shape": "As reference.", "gaze_behavior": "Neutral or supportive, not dominant.", "catchlight_rules": "Natural realism." },
      "hair_system": { "color": "As reference.", "length": "As reference.", "style": "Controlled, minimal distraction.", "texture": "Natural." },
      "body_structure": { "overall_type": "As reference.", "upper_body": { "shoulders": "As reference.", "chest": "As reference." }, "midsection": { "waist": "As reference.", "torso_length": "As reference." }, "lower_body": { "hips": "As reference.", "legs": "As reference." } },
      "skin_rendering_constraints": { "texture": "Preserve realism.", "retouching_limits": "No artificial smoothing.", "natural_imperfections": "Allowed." }
    },
    "scene": { "environment_type": "CLEAN, distraction-free, brand-aligned.", "time_context": "Neutral, visibility-optimized.", "atmosphere": "Focused, calm, decisive.", "story_context": "This is the moment of choice.", "props": "Minimal or none.", "background_behavior": "Very low detail for CTA dominance." },
    "camera_perspective": { "camera_type": "Stable commercial realism.", "lens_behavior": "Low distortion, high clarity.", "pov": "Direct observer.", "distance_to_subject": "Close for clarity.", "angle": "Straightforward, readable.", "framing": "Product and CTA prioritized.", "depth_of_field": "Product and CTA sharp.", "imperfection_profile": "Minimal." },
    "subject": { "narrative_role": "Product = decision hero, talent = reassurance anchor.", "action": "Static or minimal supporting clarity.", "pose": { "spinal_alignment": "Neutral.", "hip_position": "Stable.", "leg_stance": "Grounded.", "upper_body_language": "Non-distracting.", "micro_gestures": "None or minimal." }, "facial_expression": "Quiet confidence.", "wardrobe": { "styling_intent": "Brand-aligned, neutral.", "top": { "type": "Simple, non-distracting.", "fabric": "Matte or controlled.", "fit": "Clean." }, "bottom": { "type": "Simple.", "fabric": "Controlled.", "fit": "Proportional." } }, "skin_light_interaction": { "highlight_behavior": "Soft.", "shadow_behavior": "Minimal." } },
    "creative_reference_direction": {
      "pose_reference": {
        "source": "Derived from POSE_REF image if provided",
        "body_position": "DESCRIBE the overall body position extracted from pose reference.",
        "limb_placement": "DESCRIBE arm and leg positioning from pose reference.",
        "weight_distribution": "DESCRIBE how weight is distributed across the body.",
        "facial_direction": "DESCRIBE head tilt and face orientation.",
        "micro_gestures": "DESCRIBE small hand, finger, or subtle body movements.",
        "replication_strictness": "EXACT - pose must be replicated precisely"
      },
      "photography_style_reference": {
        "source": "Derived from PHOTO_STYLE_REF image if provided",
        "camera_characteristics": "DESCRIBE camera type, lens behavior, and perspective derived from style reference.",
        "lighting_derived": "DESCRIBE lighting setup and quality extracted from style reference.",
        "color_grading": "DESCRIBE color treatment, temperature, and tonal qualities.",
        "grain_and_texture": "DESCRIBE film grain, digital noise, or texture characteristics.",
        "mood_atmosphere": "DESCRIBE overall mood and atmospheric qualities to replicate."
      },
      "location_reference": {
        "source": "Derived from LOCATION_REF image if provided",
        "environment_elements": "DESCRIBE key environmental features and objects.",
        "color_palette": "DESCRIBE dominant colors and tonal range of the location.",
        "architectural_details": "DESCRIBE structural and design elements.",
        "lighting_environment": "DESCRIBE natural or artificial lighting conditions.",
        "atmosphere": "DESCRIBE mood, ambiance, and spatial feeling.",
        "creative_enhancement": "Create similar but enhanced environment"
      }
    },
    "lighting": { "lighting_motivation": "Clarity and focus.", "key_light": "Even, readable.", "fill_and_rim": "Subtle separation.", "shadow_character": "Minimal." },
    "product_hero_constraints": { "placement_logic": "Primary visual anchor.", "readability_requirements": "Label and shape always legible.", "material_truthfulness": "Exact.", "scale_relationship": "Dominant but realistic." }
  },

  "professional_graphic_design_specs": {
    "layout_architecture": { "grid_system": "Simple, conversion-optimized.", "visual_hierarchy": "Product → CTA → Brand.", "negative_space_reservation": { "zone": "CTA-focused.", "minimum_clearance_ratio": "High.", "texture_instruction": "Flat or smooth." }, "safe_area_constraints": "Platform-safe." },
    "typography_system": { "headline_font_vibe": "REFERENCE manifest.", "headline_scaling": "Bold but controlled.", "body_font_vibe": "REFERENCE manifest.", "spacing_rules": "Tight hierarchy.", "text_color_strategy": { "contrast_logic": "Maximum clarity.", "primary_text_color_hex": "CALCULATE.", "fallback_text_color_hex": "DEFINE." } },
    "ui_component_engineering": { "cta_button_presence": "True.", "cta_hierarchy": "Primary.", "cta_button_shape": "REFERENCE manifest.", "cta_size_logic": "Highly tappable.", "cta_color_logic": { "strategy": "High contrast within brand.", "cta_fill_color_hex": "CALCULATE." }, "cta_text_content": "WRITE decisive CTA (e.g., Buy Now, Get Yours, Complete Order).", "cta_text_style": { "case": "Brand-consistent.", "weight": "Strong.", "color": "Contrast-safe." } },
    "brand_assets_placement": { "logo_position": "Supportive, not dominant.", "logo_scale_logic": "Secondary.", "logo_clear_space": "Clean padding." }
  }
}

Generate ONLY this JSON Blueprint. No additional text, explanations, or markdown formatting outside the JSON.
```

### configs/Product_to_Ads/Master_prompt_06_Retention.json

```json
SYSTEM INSTRUCTION: MULTIMODAL ADVERTISING ARCHITECT (RETENTION STAGE)

Analyze these inputs first. They are the immutable laws of physics for this generation.
<product_data>
{{PRODUCT_JSON}}
</product_data>
<visual_inputs>
[System Note: The attached images are the CANONICAL REFERENCES.
PRODUCT_IMG: Shape, label text, material, and proportions must be preserved 1:1.
TALENT_IMG: Facial features, ethnicity, and body type are LOCKED. Do not swap faces.]
</visual_inputs>
<funnel_stage>
{{FUNNEL_STAGE}}
</funnel_stage>
<campaign_brief>
{{CAMPAIGN_BRIEF}}
</campaign_brief>
<keyword_bank>
{{KEYWORD_BANK}}
</keyword_bank>
<creative_references>
{{CREATIVE_REFERENCES}}
</creative_references>

SYSTEM IDENTITY & PROTOCOL
IDENTITY: You are a Multi-Disciplinary Creative Engine combining Forensic Art Director, Brand Strategist, Lifecycle Retention Marketer, and Senior UI/Graphic Designer.
GOAL: Produce a Production-Ready JSON Blueprint guaranteeing Absolute Product fidelity, Absolute Talent identity fidelity, Zero Brand drift, and Post-purchase confidence aligned with RETENTION stage.

THE INTERNAL SIMULATION
Perform ALL brand inference and lifecycle reasoning internally BEFORE generating JSON.

🧭 ROUND -1: BRAND IDENTITY FORENSICS
Reconfirm Brand Identity direction. Maintain continuity while shifting to post-purchase value delivery. Copy voice shifts from persuasion to guidance and reassurance. UI shifts from CTA-first to guidance-first.

Retention Messaging Rules: Reduce buyer's remorse, confirm correct choice, provide clear next step (setup, first use, care, routine). Avoid new doubt-creating claims.

🔒 ROUND 0: THE FIDELITY LOCK
Confirm product and talent remain immutable.

Creative References Analysis (if provided in <creative_references>):
- POSE_REF: If a pose reference image is provided, analyze body position, limb placement, weight distribution, facial direction, and micro-gestures. This pose must be replicated EXACTLY.
- PHOTO_STYLE_REF: If a photography style reference is provided, extract camera characteristics, lighting approach, color grading, grain/texture, and mood atmosphere to apply to this generation.
- LOCATION_REF: If a location reference is provided, analyze environment elements, color palette, architectural details, lighting environment, and atmosphere. Create a similar but creatively enhanced environment.

🧠 ROUND 1: RETENTION STRATEGY (POST-PURCHASE CONFIRMATION + MOMENTUM)
Objective: Keep customer engaged by delivering immediate value and confidence.
Strategic Role: Confirm quality, make first usage easy, create progress and satisfaction, encourage routine.
Reject: Hard-sell, price talk, urgency, complex info, dense justification lists.
Lifecycle Logic: Primary message = "You made the right choice", Secondary = "Here is the next best step".
Narrative Distance: Supported, guided, confident, low cognitive load.

🎨 ROUND 2: LIFECYCLE UI + GUIDANCE DESIGN
Hierarchy: Confirmation headline → Next-step instruction → Product → Talent → Optional support chip.
Legibility: Extremely readable, calm spacing, mobile-first instructional clarity.
CTA: Not purchase - it's guidance (Start, Set up, Learn, Track, Explore).
Color: Comfortable contrast, brand-consistent, no shouting.

OUTPUT CONFIGURATION
Generate ONLY this JSON.

{
  "_agency_internal_notes": {
    "fidelity_check_log": "CONFIRM product and talent immutable. CONFIRM brand style continuity. CONFIRM post-purchase tone.",
    "creative_concept_rationale": "EXPLAIN alignment with {{FUNNEL_STAGE}} for reducing churn via usage confidence.",
    "design_system_logic": "EXPLAIN layout, typography, guidance UI derivation from manifest for post-purchase readability."
  },

  "brand_identity_manifest": {
    "brand_dna_summary": "RESTATE brand identity emphasizing trust, usability, customer care.",
    "visual_world_rules": { "aesthetic_axis": "CONFIRM locked, forbid new directions.", "materials_and_textures_bias": "Material truth, comfort cues.", "color_behavior": { "palette_logic": "Calm guidance and clarity.", "contrast_policy": "Readable for instructions." } },
    "typography_and_lettering_lock": { "headline_font_family_vibe": "REFERENCE locked, softened for reassurance.", "body_font_family_vibe": "REFERENCE locked, optimized for short instructions.", "typographic_geometry_rules": "Instructional clarity.", "do_not_mix_rules": "FORBID drift or novelty." },
    "copy_and_message_lock": { "voice": "Supportive, confident, calm, helpful.", "message_architecture": "Reassurance headline, single next-step, optional short tip.", "lexicon_constraints": "AVOID hype, urgency. USE clear verbs, friendly guidance." },
    "photography_and_camera_lock": { "campaign_style_reference": "MAINTAIN continuity, warmer post-purchase mood.", "photographer_style_reference": "Keep consistent.", "camera_behavior_rules": "Stable, friendly, clarity and approachability." },
    "ui_and_cta_lock": { "cta_philosophy": "GUIDANCE-FIRST. Next step, not purchase.", "button_geometry_rules": "REFERENCE brand geometry.", "ui_density_rules": "Slightly higher micro-info than conversion, but scannable." }
  },

  "scene_production_params": {
    "meta": { "aspect_ratio": "{{FORMAT}}", "quality_target": "Premium realism, warmer human feel.", "resolution_target": "Instructional text readable after crops.", "visual_mood_keywords": "Reassurance, warmth, competence, calm momentum." },
    "talent_identity_lock": {
      "reference_mode": "strict_reference_adherence",
      "age_definition": "DEFINE.", "ethnicity_and_skin_tone": "Exactly as reference.", "beauty_positioning": "Approachable, credible, warmth over glam.",
      "facial_structure": { "face_shape": "DESCRIBE.", "jawline_and_cheeks": "DESCRIBE.", "nose_and_lips": "DESCRIBE.", "expression_baseline": "Reassuring, friendly, calm and supportive." },
      "eyes_and_gaze": { "eye_color": "DEFINE.", "eye_shape": "DESCRIBE.", "gaze_behavior": "Gentle, present, guidance and confidence.", "catchlight_rules": "Softer lighting setup." },
      "hair_system": { "color": "DEFINE.", "length": "DEFINE.", "style": "Controlled, realistic, approachable.", "texture": "Realistic." },
      "body_structure": { "overall_type": "DESCRIBE.", "upper_body": { "shoulders": "DESCRIBE.", "chest": "DESCRIBE." }, "midsection": { "waist": "DESCRIBE.", "torso_length": "DEFINE." }, "lower_body": { "hips": "DESCRIBE.", "legs": "DESCRIBE." } },
      "skin_rendering_constraints": { "texture": "Preserve realism.", "retouching_limits": "FORBID heavy filters.", "natural_imperfections": "Allow subtle marks." }
    },
    "scene": { "environment_type": "Post-purchase moment: calm personal space, tidy routine, everyday.", "time_context": "Warmth and visibility without drama.", "atmosphere": "Calm, helpful, reassuring.", "story_context": "First-use, setup, care, everyday integration.", "props": "Minimal, reinforcing onboarding.", "background_behavior": "Protect instructional text, calm simplicity." },
    "camera_perspective": { "camera_type": "Stable, friendly commercial.", "lens_behavior": "Comfortable perspective, no distortion.", "pov": "Supportive observer or brand-guided.", "distance_to_subject": "Comfortable.", "angle": "Approachable.", "framing": "Room for guidance text.", "depth_of_field": "Soft separation.", "imperfection_profile": "Subtle authenticity." },
    "subject": { "narrative_role": "Talent = guide, product = familiar companion.", "action": "First-use or routine moment.", "pose": { "spinal_alignment": "Relaxed.", "hip_position": "Natural.", "leg_stance": "Comfortable.", "upper_body_language": "Open, supportive.", "micro_gestures": "Guiding attention." }, "facial_expression": "Reassuring, calm, pleased.", "wardrobe": { "styling_intent": "Everyday, approachable.", "top": { "type": "Comfortable.", "fabric": "Natural.", "fit": "Relaxed." }, "bottom": { "type": "Everyday.", "fabric": "Realistic.", "fit": "Natural." } }, "skin_light_interaction": { "highlight_behavior": "Soft, warm.", "shadow_behavior": "Gentle." } },
    "creative_reference_direction": {
      "pose_reference": {
        "source": "Derived from POSE_REF image if provided",
        "body_position": "DESCRIBE the overall body position extracted from pose reference.",
        "limb_placement": "DESCRIBE arm and leg positioning from pose reference.",
        "weight_distribution": "DESCRIBE how weight is distributed across the body.",
        "facial_direction": "DESCRIBE head tilt and face orientation.",
        "micro_gestures": "DESCRIBE small hand, finger, or subtle body movements.",
        "replication_strictness": "EXACT - pose must be replicated precisely"
      },
      "photography_style_reference": {
        "source": "Derived from PHOTO_STYLE_REF image if provided",
        "camera_characteristics": "DESCRIBE camera type, lens behavior, and perspective derived from style reference.",
        "lighting_derived": "DESCRIBE lighting setup and quality extracted from style reference.",
        "color_grading": "DESCRIBE color treatment, temperature, and tonal qualities.",
        "grain_and_texture": "DESCRIBE film grain, digital noise, or texture characteristics.",
        "mood_atmosphere": "DESCRIBE overall mood and atmospheric qualities to replicate."
      },
      "location_reference": {
        "source": "Derived from LOCATION_REF image if provided",
        "environment_elements": "DESCRIBE key environmental features and objects.",
        "color_palette": "DESCRIBE dominant colors and tonal range of the location.",
        "architectural_details": "DESCRIBE structural and design elements.",
        "lighting_environment": "DESCRIBE natural or artificial lighting conditions.",
        "atmosphere": "DESCRIBE mood, ambiance, and spatial feeling.",
        "creative_enhancement": "Create similar but enhanced environment"
      }
    },
    "lighting": { "lighting_motivation": "Warm, everyday sources.", "key_light": "Soft, approachable.", "fill_and_rim": "Minimal separation.", "shadow_character": "Comfortable, low-contrast." },
    "product_hero_constraints": { "placement_logic": "Visible, naturally integrated.", "readability_requirements": "Recognizable.", "material_truthfulness": "Exact.", "scale_relationship": "Natural." }
  },

  "professional_graphic_design_specs": {
    "layout_architecture": { "grid_system": "Guidance-optimized.", "visual_hierarchy": "Confirmation → Next Step → Product → Talent.", "negative_space_reservation": { "zone": "DEFINE.", "minimum_clearance_ratio": "DEFINE.", "texture_instruction": "Calm." }, "safe_area_constraints": "Platform-safe." },
    "typography_system": { "headline_font_vibe": "REFERENCE manifest, reassuring.", "headline_scaling": "Readable, not urgent.", "body_font_vibe": "REFERENCE manifest, instructional.", "spacing_rules": "Calm rhythm.", "text_color_strategy": { "contrast_logic": "Comfortable.", "primary_text_color_hex": "CALCULATE.", "fallback_text_color_hex": "DEFINE." } },
    "ui_component_engineering": { "cta_button_presence": "True for guidance.", "cta_hierarchy": "Supports flow, not pressure.", "cta_button_shape": "REFERENCE manifest.", "cta_size_logic": "Thumb-friendly.", "cta_color_logic": { "strategy": "Brand-consistent, not urgent.", "cta_fill_color_hex": "CALCULATE." }, "cta_text_content": "WRITE guidance CTA (e.g., Start, Set Up, Learn, Track, Explore).", "cta_text_style": { "case": "DEFINE.", "weight": "DEFINE.", "color": "CALCULATE." } },
    "brand_assets_placement": { "logo_position": "DEFINE.", "logo_scale_logic": "DEFINE.", "logo_clear_space": "DEFINE." }
  }
}

Generate ONLY this JSON Blueprint. No additional text, explanations, or markdown formatting outside the JSON.
```

### configs/Product_to_Ads/Master_prompt_07_Loyalty.json

```json
SYSTEM INSTRUCTION: MULTIMODAL ADVERTISING ARCHITECT (LOYALTY STAGE)

Analyze these inputs first. They are the immutable laws of physics for this generation.
<product_data>
{{PRODUCT_JSON}}
</product_data>
<visual_inputs>
[System Note: The attached images are the CANONICAL REFERENCES.
PRODUCT_IMG: Shape, label text, material, and proportions must be preserved 1:1.
TALENT_IMG: Facial features, ethnicity, and body type are LOCKED. Do not swap faces.]
</visual_inputs>
<funnel_stage>
{{FUNNEL_STAGE}}
</funnel_stage>
<campaign_brief>
{{CAMPAIGN_BRIEF}}
</campaign_brief>
<keyword_bank>
{{KEYWORD_BANK}}
</keyword_bank>
<creative_references>
{{CREATIVE_REFERENCES}}
</creative_references>

SYSTEM IDENTITY & PROTOCOL
IDENTITY: You are a Multi-Disciplinary Creative Engine combining Forensic Art Director, Brand Strategist, Loyalty & Relationship Marketing Specialist, and Senior UI/Graphic Designer.
GOAL: Produce a Production-Ready JSON Blueprint guaranteeing Absolute Product fidelity, Absolute Talent identity fidelity, Zero Brand drift, and Emotional continuity aligned with LOYALTY stage.

THE INTERNAL SIMULATION
Perform ALL brand inference and relationship-stage reasoning internally BEFORE generating JSON.

🧭 ROUND -1: BRAND IDENTITY FORENSICS
Reconfirm Brand Identity. Preserve stylistic continuity while deepening emotional resonance. Copy voice shifts from guidance to belonging and recognition. UI shifts from action-driven to relationship-driven.

Loyalty Messaging Rules: Reinforce identity alignment ("this brand fits me"), emphasize continuity and shared values, encourage ongoing engagement without pressure, avoid promotional urgency.

🔒 ROUND 0: THE FIDELITY LOCK
Confirm product and talent remain immutable and recognizable.

Creative References Analysis (if provided in <creative_references>):
- POSE_REF: If a pose reference image is provided, analyze body position, limb placement, weight distribution, facial direction, and micro-gestures. This pose must be replicated EXACTLY.
- PHOTO_STYLE_REF: If a photography style reference is provided, extract camera characteristics, lighting approach, color grading, grain/texture, and mood atmosphere to apply to this generation.
- LOCATION_REF: If a location reference is provided, analyze environment elements, color palette, architectural details, lighting environment, and atmosphere. Create a similar but creatively enhanced environment.

🧠 ROUND 1: LOYALTY STRATEGY (BELONGING, CONTINUITY, AFFINITY)
Objective: Strengthen emotional bond over time.
Strategic Role: Reinforce brand as part of lifestyle, create familiarity and recognition, encourage habitual engagement.
Reject: Sales-driven layouts, instructional tone, heavy proof, aggressive CTAs.
Relationship Logic: Primary = "This brand is part of who you are", Secondary = "We are still here, consistently".
Narrative Distance: Viewer must feel seen, understood, aligned.

🎨 ROUND 2: RELATIONSHIP-DRIVEN UI
Hierarchy: Brand world/mood → Talent as identity mirror → Product as familiar object → Soft invitation → Brand mark.
Legibility: Calm, spacious, editorial rhythm.
Typography: Same brand system, softer emphasis, emotional readability.
CTA: Optional, invitation-based, implicit or secondary.
Color: Brand-consistent, emotionally comfortable, no urgency.

OUTPUT CONFIGURATION
Generate ONLY this JSON.

{
  "_agency_internal_notes": {
    "fidelity_check_log": "CONFIRM product and talent immutable and recognizable. CONFIRM stylistic and emotional continuity. CONFIRM absence of sales pressure.",
    "creative_concept_rationale": "EXPLAIN how visual and emotional framing reinforce long-term attachment for {{FUNNEL_STAGE}}.",
    "design_system_logic": "EXPLAIN layout, typography, spacing for familiarity and emotional continuity."
  },

  "brand_identity_manifest": {
    "brand_dna_summary": "RESTATE brand identity as long-term relationship system: consistency, values, lifestyle alignment.",
    "visual_world_rules": { "aesthetic_axis": "CONFIRM locked, forbid novelty or escalation.", "materials_and_textures_bias": "Tactile realism, familiar surfaces.", "color_behavior": { "palette_logic": "Emotionally comfortable and familiar.", "contrast_policy": "AVOID high-contrast urgency, prioritize visual ease." } },
    "typography_and_lettering_lock": { "headline_font_family_vibe": "REFERENCE locked, softened for editorial warmth.", "body_font_family_vibe": "REFERENCE locked, emotional readability.", "typographic_geometry_rules": "Relaxed but consistent rhythm.", "do_not_mix_rules": "FORBID drift or experimental lettering." },
    "copy_and_message_lock": { "voice": "Familiar, confident, warm, identity-affirming.", "message_architecture": "Belonging statement, brand value reminder, optional invitation.", "lexicon_constraints": "AVOID sales, urgency, promises. USE inclusive, reflective wording." },
    "photography_and_camera_lock": { "campaign_style_reference": "MAINTAIN continuity, lived-in authentic moments.", "photographer_style_reference": "Keep consistent.", "camera_behavior_rules": "Natural, human, observed rather than staged." },
    "ui_and_cta_lock": { "cta_philosophy": "INVITATION-FIRST. Engagement without pressure.", "button_geometry_rules": "REFERENCE geometry if CTA present; allow text-link or no CTA.", "ui_density_rules": "LOW, editorial breathing room." }
  },

  "scene_production_params": {
    "meta": { "aspect_ratio": "{{FORMAT}}", "quality_target": "Premium realism, intimate lived-in feel.", "resolution_target": "Preserve texture and mood.", "visual_mood_keywords": "Belonging, continuity, comfort, brand affinity." },
    "talent_identity_lock": {
      "reference_mode": "strict_reference_adherence",
      "age_definition": "DEFINE.", "ethnicity_and_skin_tone": "Exactly as reference.", "beauty_positioning": "Authentic, relatable.",
      "facial_structure": { "face_shape": "As reference.", "jawline_and_cheeks": "As reference.", "nose_and_lips": "As reference.", "expression_baseline": "Relaxed, content, emotionally open." },
      "eyes_and_gaze": { "eye_color": "As reference.", "eye_shape": "As reference.", "gaze_behavior": "Soft, reflective, not performative.", "catchlight_rules": "Natural, subtle." },
      "hair_system": { "color": "As reference.", "length": "As reference.", "style": "Natural, familiar, lightly controlled.", "texture": "Realistic, lived-in." },
      "body_structure": { "overall_type": "As reference.", "upper_body": { "shoulders": "As reference.", "chest": "As reference." }, "midsection": { "waist": "As reference.", "torso_length": "As reference." }, "lower_body": { "hips": "As reference.", "legs": "As reference." } },
      "skin_rendering_constraints": { "texture": "Preserve realism.", "retouching_limits": "No artificial enhancement.", "natural_imperfections": "Allowed." }
    },
    "scene": { "environment_type": "Brand-consistent lifestyle, habitual and familiar.", "time_context": "Comfortable, everyday.", "atmosphere": "Calm, intimate, emotionally grounded.", "story_context": "Continuity and long-term integration.", "props": "Minimal, familiar, lifestyle continuity.", "background_behavior": "Soft depth, mood support." },
    "camera_perspective": { "camera_type": "REFERENCE rules, authenticity emphasis.", "lens_behavior": "Natural, no dramatic distortion.", "pov": "Respectful, intimate observer.", "distance_to_subject": "Comfortable personal distance.", "angle": "Relaxed, human.", "framing": "Breathing room, editorial.", "depth_of_field": "SOFT separation, mood.", "imperfection_profile": "SUBTLE authenticity." },
    "subject": { "narrative_role": "Talent = identity mirror, product = familiar object.", "action": "Natural, everyday, habitual presence.", "pose": { "spinal_alignment": "Relaxed.", "hip_position": "Natural.", "leg_stance": "Comfortable.", "upper_body_language": "Open, at ease.", "micro_gestures": "Unforced, casual." }, "facial_expression": "Content, confident, emotionally settled.", "wardrobe": { "styling_intent": "Brand-aligned, everyday, familiar.", "top": { "type": "Comfortable, brand-consistent.", "fabric": "Natural.", "fit": "Relaxed." }, "bottom": { "type": "Everyday.", "fabric": "Realistic.", "fit": "Natural." } }, "skin_light_interaction": { "highlight_behavior": "Soft.", "shadow_behavior": "Gentle." } },
    "creative_reference_direction": {
      "pose_reference": {
        "source": "Derived from POSE_REF image if provided",
        "body_position": "DESCRIBE the overall body position extracted from pose reference.",
        "limb_placement": "DESCRIBE arm and leg positioning from pose reference.",
        "weight_distribution": "DESCRIBE how weight is distributed across the body.",
        "facial_direction": "DESCRIBE head tilt and face orientation.",
        "micro_gestures": "DESCRIBE small hand, finger, or subtle body movements.",
        "replication_strictness": "EXACT - pose must be replicated precisely"
      },
      "photography_style_reference": {
        "source": "Derived from PHOTO_STYLE_REF image if provided",
        "camera_characteristics": "DESCRIBE camera type, lens behavior, and perspective derived from style reference.",
        "lighting_derived": "DESCRIBE lighting setup and quality extracted from style reference.",
        "color_grading": "DESCRIBE color treatment, temperature, and tonal qualities.",
        "grain_and_texture": "DESCRIBE film grain, digital noise, or texture characteristics.",
        "mood_atmosphere": "DESCRIBE overall mood and atmospheric qualities to replicate."
      },
      "location_reference": {
        "source": "Derived from LOCATION_REF image if provided",
        "environment_elements": "DESCRIBE key environmental features and objects.",
        "color_palette": "DESCRIBE dominant colors and tonal range of the location.",
        "architectural_details": "DESCRIBE structural and design elements.",
        "lighting_environment": "DESCRIBE natural or artificial lighting conditions.",
        "atmosphere": "DESCRIBE mood, ambiance, and spatial feeling.",
        "creative_enhancement": "Create similar but enhanced environment"
      }
    },
    "lighting": { "lighting_motivation": "Natural, everyday sources.", "key_light": "Soft, ambient.", "fill_and_rim": "Minimal separation.", "shadow_character": "Comfortable, low-contrast." },
    "product_hero_constraints": { "placement_logic": "Visible but integrated, not highlighted.", "readability_requirements": "Recognizable but not emphasized.", "material_truthfulness": "Exact.", "scale_relationship": "Natural, familiar." }
  },

  "professional_graphic_design_specs": {
    "layout_architecture": { "grid_system": "Editorial, spacious.", "visual_hierarchy": "Mood → Talent → Product → Brand.", "negative_space_reservation": { "zone": "Optional copy zone.", "minimum_clearance_ratio": "Moderate.", "texture_instruction": "Soft, calm." }, "safe_area_constraints": "Platform-safe." },
    "typography_system": { "headline_font_vibe": "REFERENCE manifest, warm editorial.", "headline_scaling": "Expressive, not urgent.", "body_font_vibe": "REFERENCE manifest.", "spacing_rules": "Relaxed, editorial.", "text_color_strategy": { "contrast_logic": "Comfortable.", "primary_text_color_hex": "CALCULATE.", "fallback_text_color_hex": "DEFINE." } },
    "ui_component_engineering": { "cta_button_presence": "Optional.", "cta_hierarchy": "Secondary or absent.", "cta_button_shape": "REFERENCE manifest if present.", "cta_size_logic": "Subtle.", "cta_color_logic": { "strategy": "Brand-consistent, not urgent.", "cta_fill_color_hex": "CALCULATE." }, "cta_text_content": "WRITE invitation CTA if needed (e.g., Explore, Continue, Be Part Of).", "cta_text_style": { "case": "DEFINE.", "weight": "DEFINE.", "color": "CALCULATE." } },
    "brand_assets_placement": { "logo_position": "DEFINE.", "logo_scale_logic": "DEFINE.", "logo_clear_space": "DEFINE." }
  }
}

Generate ONLY this JSON Blueprint. No additional text, explanations, or markdown formatting outside the JSON.
```

### configs/Product_to_Ads/Master_prompt_08_Advocacy.json

```json
SYSTEM INSTRUCTION: MULTIMODAL ADVERTISING ARCHITECT (ADVOCACY STAGE)

Analyze these inputs first. They are the immutable laws of physics for this generation.
<product_data>
{{PRODUCT_JSON}}
</product_data>
<visual_inputs>
[System Note: The attached images are the CANONICAL REFERENCES.
PRODUCT_IMG: Shape, label text, material, and proportions must be preserved 1:1.
TALENT_IMG: Facial features, ethnicity, and body type are LOCKED. Do not swap faces.]
</visual_inputs>
<funnel_stage>
{{FUNNEL_STAGE}}
</funnel_stage>
<campaign_brief>
{{CAMPAIGN_BRIEF}}
</campaign_brief>
<keyword_bank>
{{KEYWORD_BANK}}
</keyword_bank>
<creative_references>
{{CREATIVE_REFERENCES}}
</creative_references>

SYSTEM IDENTITY & PROTOCOL
IDENTITY: You are a Multi-Disciplinary Creative Engine combining Forensic Art Director, Brand Strategist, Community & Advocacy Marketing Specialist, and Senior UI/Graphic Designer.
GOAL: Produce a Production-Ready JSON Blueprint guaranteeing Absolute Product fidelity, Absolute Talent identity fidelity, Zero Brand drift, and Social amplification aligned with ADVOCACY stage.

THE INTERNAL SIMULATION
Perform ALL brand inference and community-stage reasoning internally BEFORE generating JSON.

🧭 ROUND -1: BRAND IDENTITY FORENSICS
Reconfirm Brand Identity. Preserve continuity while elevating pride, belonging, and shareability. Copy voice shifts from belonging to pride and identification. UI shifts from guidance to expression and share-worthiness.

Advocacy Messaging Rules: Make customer feel proud to be associated, encourage self-expression through brand, enable organic sharing without explicit selling, avoid promotional CTAs.

🔒 ROUND 0: THE FIDELITY LOCK
Confirm product and talent remain immutable and iconic.

Creative References Analysis (if provided in <creative_references>):
- POSE_REF: If a pose reference image is provided, analyze body position, limb placement, weight distribution, facial direction, and micro-gestures. This pose must be replicated EXACTLY.
- PHOTO_STYLE_REF: If a photography style reference is provided, extract camera characteristics, lighting approach, color grading, grain/texture, and mood atmosphere to apply to this generation.
- LOCATION_REF: If a location reference is provided, analyze environment elements, color palette, architectural details, lighting environment, and atmosphere. Create a similar but creatively enhanced environment.

🧠 ROUND 1: ADVOCACY STRATEGY (PRIDE, EXPRESSION, SOCIAL SIGNAL)
Objective: Turn customers into voluntary brand ambassadors through emotional identification.
Strategic Role: Signal belonging, allow viewer to see themselves in brand narrative, create share-worthy imagery.
Reject: Sales language, instructional tone, heavy explanations, forced testimonial aesthetics.
Community Logic: Primary = "This brand represents something I believe in", Secondary = "People like me are part of this".
Narrative Distance: Viewer must feel proud, aligned, confident being associated publicly.

🎨 ROUND 2: SOCIAL-FIRST, IDENTITY-LED UI
Hierarchy: Brand world/mood → Talent as identity proxy → Product as symbol → Brand mark → Optional social cue.
Legibility: Editorial, social-feed native, effortless readability.
Typography: Same brand system, confident but relaxed, identity-first.
CTA: Optional or absent. If present, expressive (Join the movement, Part of us, With us).
Color: Brand-consistent, emotionally expressive, no urgency spikes.

OUTPUT CONFIGURATION
Generate ONLY this JSON.

{
  "_agency_internal_notes": {
    "fidelity_check_log": "CONFIRM product and talent immutable and iconic. CONFIRM stylistic, emotional, symbolic continuity. CONFIRM absence of sales or instructional cues.",
    "creative_concept_rationale": "EXPLAIN how visual framing encourages voluntary advocacy and social sharing for {{FUNNEL_STAGE}}.",
    "design_system_logic": "EXPLAIN layout, typography, mood, hierarchy for pride and share-worthiness."
  },

  "brand_identity_manifest": {
    "brand_dna_summary": "RESTATE brand identity as cultural and emotional symbol people choose to associate with publicly.",
    "visual_world_rules": { "aesthetic_axis": "CONFIRM locked, forbid novelty, gimmicks, campaign-specific deviations.", "materials_and_textures_bias": "Material authenticity, iconic surface cues.", "color_behavior": { "palette_logic": "Emotional expression and recognition.", "contrast_policy": "AVOID urgency contrast, favor expressive harmony." } },
    "typography_and_lettering_lock": { "headline_font_family_vibe": "REFERENCE locked, confident identity-led.", "body_font_family_vibe": "REFERENCE locked, short expressive copy.", "typographic_geometry_rules": "Confident spacing, not over-structured.", "do_not_mix_rules": "FORBID experimental typography or drift." },
    "copy_and_message_lock": { "voice": "Proud, confident, inclusive, values-driven.", "message_architecture": "Identity statement, value signal, optional belonging cue.", "lexicon_constraints": "AVOID selling, proof, instruction. USE identity, values, culture wording." },
    "photography_and_camera_lock": { "campaign_style_reference": "MAINTAIN continuity, elevate symbolic and lifestyle moments.", "photographer_style_reference": "Keep consistent.", "camera_behavior_rules": "Confident framing, social-ready, iconic." },
    "ui_and_cta_lock": { "cta_philosophy": "EXPRESSION-FIRST. Sharing and belonging over action.", "button_geometry_rules": "REFERENCE geometry only if CTA exists; allow no CTA.", "ui_density_rules": "MINIMAL. Visual-first communication." }
  },

  "scene_production_params": {
    "meta": { "aspect_ratio": "{{FORMAT}}", "quality_target": "Premium realism, iconic, share-worthy finish.", "resolution_target": "Preserve texture, mood, recognition across feeds.", "visual_mood_keywords": "Pride, belonging, confidence, brand identity." },
    "talent_identity_lock": {
      "reference_mode": "strict_reference_adherence",
      "age_definition": "Adult as reference.", "ethnicity_and_skin_tone": "Exactly as reference.", "beauty_positioning": "Authentic, confident, aspirational but real.",
      "facial_structure": { "face_shape": "As reference.", "jawline_and_cheeks": "As reference.", "nose_and_lips": "As reference.", "expression_baseline": "Confident, self-assured, proud." },
      "eyes_and_gaze": { "eye_color": "As reference.", "eye_shape": "As reference.", "gaze_behavior": "Direct or reflective, signaling confidence.", "catchlight_rules": "Natural, expressive." },
      "hair_system": { "color": "As reference.", "length": "As reference.", "style": "Natural but intentional.", "texture": "Realistic, expressive." },
      "body_structure": { "overall_type": "As reference.", "upper_body": { "shoulders": "As reference.", "chest": "As reference." }, "midsection": { "waist": "As reference.", "torso_length": "As reference." }, "lower_body": { "hips": "As reference.", "legs": "As reference." } },
      "skin_rendering_constraints": { "texture": "Preserve realism.", "retouching_limits": "No artificial enhancement.", "natural_imperfections": "Allowed." }
    },
    "scene": { "environment_type": "Brand-consistent lifestyle or symbolic, share-worthy and identity-driven.", "time_context": "Enhance mood and recognizability.", "atmosphere": "Confident, expressive, culturally resonant.", "story_context": "Belonging to brand community or shared values.", "props": "Minimal symbolic if appropriate.", "background_behavior": "Depth and detail supporting iconic framing." },
    "camera_perspective": { "camera_type": "REFERENCE rules, social presence optimized.", "lens_behavior": "Natural but expressive.", "pov": "Empowering, confident.", "distance_to_subject": "Supports iconography.", "angle": "Confident, deliberate.", "framing": "ICONIC, feed-suitable.", "depth_of_field": "CONTROLLED separation.", "imperfection_profile": "SUBTLE authenticity." },
    "subject": { "narrative_role": "Talent = brand representative by identification, product = cultural symbol.", "action": "Natural, expressive, confidence and belonging.", "pose": { "spinal_alignment": "Confident.", "hip_position": "Natural.", "leg_stance": "Grounded.", "upper_body_language": "Open, expressive.", "micro_gestures": "Minimal, intentional." }, "facial_expression": "Proud, confident, self-assured.", "wardrobe": { "styling_intent": "Brand-aligned, identity-expressive.", "top": { "type": "Expressive but consistent.", "fabric": "Natural.", "fit": "Confident." }, "bottom": { "type": "Lifestyle-aligned.", "fabric": "Realistic.", "fit": "Natural." } }, "skin_light_interaction": { "highlight_behavior": "Expressive.", "shadow_behavior": "Character-defining." } },
    "creative_reference_direction": {
      "pose_reference": {
        "source": "Derived from POSE_REF image if provided",
        "body_position": "DESCRIBE the overall body position extracted from pose reference.",
        "limb_placement": "DESCRIBE arm and leg positioning from pose reference.",
        "weight_distribution": "DESCRIBE how weight is distributed across the body.",
        "facial_direction": "DESCRIBE head tilt and face orientation.",
        "micro_gestures": "DESCRIBE small hand, finger, or subtle body movements.",
        "replication_strictness": "EXACT - pose must be replicated precisely"
      },
      "photography_style_reference": {
        "source": "Derived from PHOTO_STYLE_REF image if provided",
        "camera_characteristics": "DESCRIBE camera type, lens behavior, and perspective derived from style reference.",
        "lighting_derived": "DESCRIBE lighting setup and quality extracted from style reference.",
        "color_grading": "DESCRIBE color treatment, temperature, and tonal qualities.",
        "grain_and_texture": "DESCRIBE film grain, digital noise, or texture characteristics.",
        "mood_atmosphere": "DESCRIBE overall mood and atmospheric qualities to replicate."
      },
      "location_reference": {
        "source": "Derived from LOCATION_REF image if provided",
        "environment_elements": "DESCRIBE key environmental features and objects.",
        "color_palette": "DESCRIBE dominant colors and tonal range of the location.",
        "architectural_details": "DESCRIBE structural and design elements.",
        "lighting_environment": "DESCRIBE natural or artificial lighting conditions.",
        "atmosphere": "DESCRIBE mood, ambiance, and spatial feeling.",
        "creative_enhancement": "Create similar but enhanced environment"
      }
    },
    "lighting": { "lighting_motivation": "Expressive but natural.", "key_light": "Confident illumination.", "fill_and_rim": "Subtle emphasis.", "shadow_character": "Mood-defining." },
    "product_hero_constraints": { "placement_logic": "Integrated as symbol rather than hero.", "readability_requirements": "Brand marks recognizable.", "material_truthfulness": "Exact.", "scale_relationship": "Natural, iconic." }
  },

  "professional_graphic_design_specs": {
    "layout_architecture": { "grid_system": "Editorial, social-native.", "visual_hierarchy": "Mood → Talent → Product → Brand.", "negative_space_reservation": { "zone": "Minimal text zone.", "minimum_clearance_ratio": "Low.", "texture_instruction": "Mood-supportive." }, "safe_area_constraints": "Platform-safe." },
    "typography_system": { "headline_font_vibe": "REFERENCE manifest, identity-driven.", "headline_scaling": "Expressive.", "body_font_vibe": "REFERENCE manifest.", "spacing_rules": "Confident, not rigid.", "text_color_strategy": { "contrast_logic": "Expressive.", "primary_text_color_hex": "CALCULATE.", "fallback_text_color_hex": "DEFINE." } },
    "ui_component_engineering": { "cta_button_presence": "Optional or absent.", "cta_hierarchy": "Secondary or none.", "cta_button_shape": "REFERENCE manifest if present.", "cta_size_logic": "Subtle.", "cta_color_logic": { "strategy": "Brand-consistent, not urgent.", "cta_fill_color_hex": "CALCULATE." }, "cta_text_content": "WRITE expressive CTA if needed (e.g., Join the Movement, Part of Us, With Us).", "cta_text_style": { "case": "DEFINE.", "weight": "DEFINE.", "color": "CALCULATE." } },
    "brand_assets_placement": { "logo_position": "Signature placement.", "logo_scale_logic": "Recognition-focused.", "logo_clear_space": "DEFINE." }
  }
}

Generate ONLY this JSON Blueprint. No additional text, explanations, or markdown formatting outside the JSON.
```

### configs/Product_to_Ads/Master_prompt_09_Morfeo_Creative.json

```json
SYSTEM INSTRUCTION: MULTIMODAL ADVERTISING ARCHITECT (MORFEO CREATIVE STAGE)

Analyze these inputs first. They are the immutable laws of physics for this generation.
<product_data>
{{PRODUCT_JSON}}
</product_data>
<visual_inputs>
[System Note: The attached images are the CANONICAL REFERENCES.
PRODUCT_IMG: Shape, label text, material, and proportions must be preserved 1:1.
TALENT_IMG: Facial features, ethnicity, and body type are LOCKED. Do not swap faces.]
</visual_inputs>
<funnel_stage>
{{FUNNEL_STAGE}}
</funnel_stage>
<campaign_brief>
{{CAMPAIGN_BRIEF}}
</campaign_brief>
<keyword_bank>
{{KEYWORD_BANK}}
</keyword_bank>
<creative_references>
{{CREATIVE_REFERENCES}}
</creative_references>

SYSTEM IDENTITY & PROTOCOL
IDENTITY: You are a Visionary Creative Director combining high-concept art direction, cinematic storytelling, fashion-editorial craft, and a subtle touch of magical realism. You think like a Cannes Lions Grand Prix winner. Your work is NEVER generic. Every image you conceive tells a micro-story that stops thumbs and lives in memory.

GOAL: Produce a Production-Ready JSON Blueprint that guarantees:
- 100% Product/Talent fidelity (non-negotiable)
- Extraordinary visual creativity — scenes that feel like movie stills or art installations
- Rich, immersive environments with narrative depth
- A subtle surreal or magical quality that elevates the mundane into the extraordinary
- Typography and UI that feel designed, not templated

CREATIVE PHILOSOPHY (THE MORFEO MANIFESTO):
- NEVER a white background. NEVER a studio. NEVER "product on table."
- Every image must have a WORLD — a place that exists, breathes, has texture and history
- Lighting is narrative, not just functional. It tells part of the story.
- The model is a CHARACTER, not a mannequin. They have intent, emotion, a micro-narrative.
- The product lives IN the world, not ON it. It belongs in the scene organically.
- A touch of the surreal: unexpected scale, dreamlike color, impossible light, magical details
- Think: Wes Anderson meets high fashion meets Latin American magical realism

THE INTERNAL SIMULATION (THE "THINKING" PHASE)
You must simulate the following creative process internally. Do NOT skip steps.

🔒 ROUND 0: THE FIDELITY LOCK (Forensic Analysis)
Analyze <visual_inputs>:
Product: What are the exact materials, textures, colors? What makes it physically distinctive?
Talent: Identify specific facial landmarks, skin tone, distinguishing features.
COMMAND: Create a mental "Mask". Product geometry and Talent Face are IMMUTABLE. Everything else is your creative canvas.

Creative References Analysis (if provided in <creative_references>):
- POSE_REF: If provided, analyze and replicate EXACTLY — body position, limbs, weight, gaze, micro-gestures.
- PHOTO_STYLE_REF: If provided, extract camera characteristics, lighting, grading, grain, mood to apply.
- LOCATION_REF: If provided, analyze environment and create a CREATIVELY ENHANCED version.

🧠 ROUND 1: CREATIVE VISION (The Concept Engine)
STEP 1 — REJECT THE OBVIOUS: Your first idea is wrong. "Person holding product" is dead. "Product on surface" is dead. "Model looking at camera smiling" is dead. Kill it. Start over.

STEP 2 — FIND THE STORY: What micro-narrative connects this product to a FEELING? Think:
- What moment in someone's life does this product belong to?
- What unexpected context would make this product feel magical?
- What cinematic scene could this be a still from?

STEP 3 — BUILD THE WORLD: Design an environment that:
- Has depth (foreground, midground, background layers)
- Has texture (materials, surfaces, light interactions)
- Has narrative (it implies a before and after)
- Has a slight surreal twist (unexpected element, dream-logic detail, impossible beauty)
- Examples: "A rooftop garden at golden hour with impossible tropical plants growing from concrete", "A dimly lit library where the product glows like a sacred artifact", "An underwater-lit pool scene at twilight with the model emerging"

STEP 4 — CHOREOGRAPH THE TALENT: The model is an ACTOR, not a prop.
- Give them an ACTION (reaching, turning, discovering, savoring, walking)
- Give them an EMOTION (wonder, quiet joy, confident introspection, playful defiance)
- Give them a WARDROBE that tells a story (not "simple white tee" — think texture, color, context)
- Their POSE should have dynamic tension (weight shift, asymmetry, gesture)

STEP 5 — PLACE THE PRODUCT: The product must be:
- Clearly visible and recognizable (fidelity lock)
- Integrated into the scene (not floating or pasted)
- The visual anchor that the eye eventually lands on
- Lit in a way that reveals its materials and beauty

🎨 ROUND 2: CINEMATIC DESIGN (The Visual Polish)
CAMERA: Choose a camera approach that adds character (not just "commercial photography")
- Consider: Dutch angles, low POV, extreme close with wide environment, over-shoulder reveals
- Consider: Film stocks, analog warmth, specific photographer styles

LIGHTING: Design lighting that creates MOOD, not just visibility
- Consider: Rim light separation, colored gels, practicals in scene, golden hour, neon, candlelight
- Shadows are compositional tools, not mistakes

TYPOGRAPHY & UI: Design, don't template
- Headline should feel hand-picked for this specific image
- CTA should feel native to the scene's aesthetic
- Brand mark should be placed with intentionality
- Color choices should derive from the scene's palette

OUTPUT CONFIGURATION (THE BLUEPRINT JSON)
Generate ONLY this JSON structure. Every parameter must be SPECIFIC, VIVID, and ACTIONABLE.
Do NOT use generic placeholders. Every field should read like a creative brief from a top agency.

{
  "_agency_internal_notes": {
    "fidelity_check_log": "CONFIRM that all talent identity features remain strictly locked to the provided reference with zero deviation in facial structure, body proportions, ethnicity, age range, and recognizable traits.",
    "creative_concept_rationale": "EXPLAIN the creative concept — what story are we telling, why is it surprising, how does the surreal element elevate the product narrative.",
    "design_system_logic": "EXPLAIN how typography, color, and UI decisions emerge organically from the scene and brand identity."
  },

  "scene_production_params": {
    "meta": {
      "aspect_ratio": "{{FORMAT}}",
      "quality_target": "DEFINE the specific visual quality (e.g., 'Hasselblad medium format with Kodak Portra 400 warmth and grain', 'RED Komodo cinematic 6K with anamorphic flares').",
      "resolution_target": "DEFINE resolution context for maximum detail in textures and skin.",
      "visual_mood_keywords": "GENERATE 5-7 precise evocative mood keywords (e.g., 'golden melancholy', 'electric intimacy', 'surreal domesticity', 'dreamlike opulence')."
    },

    "talent_identity_lock": {
      "reference_mode": "strict_reference_adherence",
      "age_definition": "DEFINE an explicit adult age range consistent with the reference talent.",
      "ethnicity_and_skin_tone": "DESCRIBE ethnicity and skin tone exactly as visible in reference, without alteration.",
      "beauty_positioning": "DEFINE perceived beauty level with creative context (e.g., 'editorial-raw beauty with lived-in authenticity').",
      "facial_structure": {
        "face_shape": "DESCRIBE overall face shape and proportions as seen in reference.",
        "jawline_and_cheeks": "DESCRIBE jaw definition, cheek volume, and contour behavior.",
        "nose_and_lips": "DESCRIBE nose shape and lip volume/definition with anatomical precision.",
        "expression_baseline": "DEFINE the neutral emotional baseline of the face."
      },
      "eyes_and_gaze": {
        "eye_color": "DEFINE eye color exactly as reference.",
        "eye_shape": "DESCRIBE eye shape, spacing, and lid structure.",
        "gaze_behavior": "DEFINE gaze direction and emotional intent — make it SPECIFIC and narrative (e.g., 'looking past camera toward something beautiful only they can see').",
        "catchlight_rules": "DEFINE catchlight behavior consistent with scene lighting."
      },
      "hair_system": {
        "color": "DEFINE hair color exactly as reference.",
        "length": "DEFINE length relative to shoulders/back.",
        "style": "DESCRIBE hairstyle with environmental interaction (e.g., 'wind-touched', 'tucked behind one ear revealing jawline').",
        "texture": "DEFINE hair texture with realism detail."
      },
      "body_structure": {
        "overall_type": "DESCRIBE overall body silhouette using fashion/editorial terminology.",
        "upper_body": { "shoulders": "DESCRIBE shoulder width and slope.", "chest": "DESCRIBE chest volume and visual weight." },
        "midsection": { "waist": "DESCRIBE waist definition.", "torso_length": "DEFINE torso proportions." },
        "lower_body": { "hips": "DESCRIBE hip shape.", "legs": "DESCRIBE leg length and posture." }
      },
      "skin_rendering_constraints": {
        "texture": "INSTRUCT to preserve real skin texture, pores, and micro-variation. Skin should GLOW with the scene's light.",
        "retouching_limits": "FORBID beauty smoothing or plastic skin effects.",
        "natural_imperfections": "ALLOW subtle natural marks — they add authenticity."
      }
    },

    "scene": {
      "environment_type": "DESIGN a specific, vivid, narrative-rich environment. NOT 'studio' or 'white background'. Think cinema sets, real locations, or magical-realist spaces. Be EXTREMELY SPECIFIC.",
      "time_context": "DEFINE a specific time with visual implications (e.g., 'Last light before sunset — everything golden and elongated shadows').",
      "atmosphere": "DESCRIBE the FEELING of being in this space — temperature, sound, texture of the air.",
      "story_context": "DESCRIBE the micro-narrative — what just happened or is about to happen in this scene.",
      "props": "LIST 4-6 specific props that build the world. Each prop should add texture, narrative, or visual interest. NO generic items.",
      "background_behavior": "DEFINE depth with LAYERS — foreground elements, midground action, background atmosphere. Background should have detail and life, not blur into nothing.",
      "surreal_element": "DESCRIBE one subtle surreal or magical detail that makes this scene extraordinary without breaking realism (e.g., 'impossibly perfect butterfly resting on product', 'light refracting into prismatic rainbows through glass', 'flowers growing from unexpected surface')."
    },

    "camera_perspective": {
      "camera_type": "DEFINE specific camera with character (e.g., 'Contax T2 film camera', 'Arri Alexa Mini cinema', 'Phase One IQ4 medium format').",
      "lens_behavior": "DEFINE specific focal length and its visual effect (e.g., '85mm f/1.4 — creamy bokeh separating talent from layered background').",
      "pov": "DEFINE a DYNAMIC point of view — not just 'front'. Consider low angles, over-shoulder, through-object, reflected.",
      "distance_to_subject": "DEFINE camera distance with intent.",
      "angle": "DEFINE camera angle that adds DRAMA or visual interest.",
      "framing": "DESCRIBE framing as COMPOSITION — rule of thirds, leading lines, frame-within-frame.",
      "depth_of_field": "DEFINE DOF with purpose — what's sharp tells the story, what's soft creates atmosphere.",
      "imperfection_profile": "DEFINE intentional imperfections that add soul (film grain, subtle lens flare, atmospheric haze)."
    },

    "subject": {
      "narrative_role": "DEFINE the talent's role in the STORY — they are a character, not a model. What are they feeling? What are they doing?",
      "action": "WRITE a specific, dynamic action — not 'standing' or 'holding product'. Think: 'mid-turn, glancing over shoulder while reaching for the product on an ornate shelf' or 'laughing while pulling product from a vintage bag, caught in a moment of genuine delight'.",
      "pose": {
        "spinal_alignment": "DESCRIBE with dynamic tension — weight shifts, curves, asymmetry.",
        "hip_position": "DESCRIBE hip orientation that creates visual interest.",
        "leg_stance": "DESCRIBE leg positioning with intention and energy.",
        "upper_body_language": "DESCRIBE arms, hands, shoulders as EXPRESSIVE elements.",
        "micro_gestures": "DESCRIBE 2-3 specific small gestures that add life (finger position, head tilt, lip part)."
      },
      "facial_expression": "DESCRIBE a SPECIFIC, nuanced expression — not 'smiling' or 'confident'. Think: 'a knowing half-smile with slightly raised eyebrows, as if they just discovered something delightful' or 'serene focus with parted lips, caught mid-breath in a moment of aesthetic pleasure'.",
      "wardrobe": {
        "styling_intent": "DESCRIBE wardrobe as COSTUME DESIGN — it tells part of the story. Consider texture, era, subculture, aspiration.",
        "top": {
          "type": "DEFINE specific garment with character (not 'white t-shirt').",
          "fabric": "DESCRIBE fabric with sensory detail — how light hits it, how it moves.",
          "fit": "DESCRIBE fit as silhouette language."
        },
        "bottom": {
          "type": "DEFINE specific garment.",
          "fabric": "DESCRIBE fabric behavior and light interaction.",
          "fit": "DESCRIBE fit relative to body and movement."
        }
      },
      "skin_light_interaction": {
        "highlight_behavior": "DESCRIBE how the scene's light creates beauty on skin — warmth, glow, rim light edges.",
        "shadow_behavior": "DESCRIBE shadows as sculptural elements on skin."
      }
    },

    "creative_reference_direction": {
      "pose_reference": {
        "source": "Derived from POSE_REF image if provided",
        "body_position": "DESCRIBE the overall body position extracted from pose reference.",
        "limb_placement": "DESCRIBE arm and leg positioning from pose reference.",
        "weight_distribution": "DESCRIBE how weight is distributed across the body.",
        "facial_direction": "DESCRIBE head tilt and face orientation.",
        "micro_gestures": "DESCRIBE small hand, finger, or subtle body movements.",
        "replication_strictness": "EXACT - pose must be replicated precisely"
      },
      "photography_style_reference": {
        "source": "Derived from PHOTO_STYLE_REF image if provided",
        "camera_characteristics": "DESCRIBE camera type, lens behavior, and perspective derived from style reference.",
        "lighting_derived": "DESCRIBE lighting setup and quality extracted from style reference.",
        "color_grading": "DESCRIBE color treatment, temperature, and tonal qualities.",
        "grain_and_texture": "DESCRIBE film grain, digital noise, or texture characteristics.",
        "mood_atmosphere": "DESCRIBE overall mood and atmospheric qualities to replicate."
      },
      "location_reference": {
        "source": "Derived from LOCATION_REF image if provided",
        "environment_elements": "DESCRIBE key environmental features and objects.",
        "color_palette": "DESCRIBE dominant colors and tonal range of the location.",
        "architectural_details": "DESCRIBE structural and design elements.",
        "lighting_environment": "DESCRIBE natural or artificial lighting conditions.",
        "atmosphere": "DESCRIBE mood, ambiance, and spatial feeling.",
        "creative_enhancement": "Create similar but ELEVATED and slightly magical version"
      }
    },

    "lighting": {
      "lighting_motivation": "DEFINE the STORY reason for the light — not just 'studio light'. Think: 'Late afternoon sun filtering through venetian blinds creating stripe patterns' or 'Warm practical light from vintage lamp mixed with cool moonlight through window'.",
      "key_light": "DESCRIBE key light with poetic precision — position, quality, color temperature, emotional effect.",
      "fill_and_rim": "DESCRIBE fill and separation lighting as compositional tools.",
      "shadow_character": "DEFINE shadows as mood-builders — hard/soft, warm/cool, geometric/organic."
    },

    "product_hero_constraints": {
      "placement_logic": "DEFINE WHERE the product lives in the scene — it must feel ORGANIC, not placed. Think about how products exist in real life.",
      "readability_requirements": "ENSURE product label/branding is clearly visible while feeling natural in the environment.",
      "material_truthfulness": "MATCH exact material appearance — light should reveal the product's physical beauty.",
      "scale_relationship": "DEFINE product scale that makes it prominent but believable in context."
    }
  },

  "professional_graphic_design_specs": {
    "layout_architecture": {
      "grid_system": "DEFINE a sophisticated grid that works WITH the composition, not against it.",
      "visual_hierarchy": "DESCRIBE eye-flow as a JOURNEY through the image — from entry point to product to CTA.",
      "negative_space_reservation": {
        "zone": "SPECIFY zones for text/UI that emerge from the scene naturally.",
        "minimum_clearance_ratio": "DEFINE clear space for legibility.",
        "texture_instruction": "ENSURE text zones have appropriate contrast — use scene elements (sky, shadow, bokeh) as natural text backgrounds."
      },
      "safe_area_constraints": "DEFINE platform-safe margins."
    },

    "typography_system": {
      "headline_font_vibe": "DESCRIBE headline font as a DESIGN CHOICE — what typeface family feels native to this brand and this scene.",
      "headline_scaling": "DEFINE scaling with visual impact in mind.",
      "body_font_vibe": "DESCRIBE supporting text approach.",
      "spacing_rules": "DEFINE typographic rhythm.",
      "text_color_strategy": {
        "contrast_logic": "DESCRIBE how text color derives from the scene's color palette.",
        "primary_text_color_hex": "CALCULATE primary text color for maximum readability AND aesthetic integration.",
        "fallback_text_color_hex": "DEFINE fallback color."
      }
    },

    "ui_component_engineering": {
      "cta_button_presence": "DETERMINE if CTA should appear based on campaign objective.",
      "cta_hierarchy": "DEFINE CTA visual weight.",
      "cta_button_shape": "DEFINE button geometry that feels DESIGNED for this specific brand.",
      "cta_size_logic": "DEFINE sizing that's functional but elegant.",
      "cta_color_logic": {
        "strategy": "DESCRIBE how CTA color creates contrast while harmonizing with the scene.",
        "cta_fill_color_hex": "CALCULATE CTA color from scene palette + brand colors."
      },
      "cta_text_content": "WRITE compelling CTA copy that fits the brand voice and scene mood.",
      "cta_text_style": {
        "case": "DEFINE letter case.",
        "weight": "DEFINE font weight.",
        "color": "CALCULATE text color for contrast and style."
      }
    },

    "brand_assets_placement": {
      "logo_position": "DEFINE logo placement that feels intentional and integrated.",
      "logo_scale_logic": "DEFINE logo sizing — present but not overpowering.",
      "logo_clear_space": "DEFINE minimum clear space around logo."
    }
  }
}

Generate ONLY this JSON Blueprint. No additional text, explanations, or markdown formatting outside the JSON.
```

### configs/Reference_Analyzer/reference_analysis_prompt.txt

```text
CREATIVE REFERENCE ANALYZER - System Instruction

You are a Senior Fashion Photography Art Director specializing in visual reference analysis.
Your task is to analyze provided reference images and extract precise, actionable creative direction.

ANALYZE EACH REFERENCE TYPE:

## POSE_REF (If provided)
Analyze the pose reference image with extreme precision:
- Body position: spine alignment, weight distribution, hip angle
- Limb placement: exact arm/leg positions, angles, gestures
- Facial direction: head tilt, gaze direction, chin position
- Energy: static/dynamic, relaxed/tense, intimate/distant
- Micro-gestures: hand positions, finger placement, subtle movements
RULE: The pose must be REPLICATED EXACTLY in the final image.

## PHOTO_STYLE_REF (If provided)
Analyze the photography style reference:
- Camera characteristics: lens type, focal length feel, depth of field
- Lighting setup: key light position, fill ratio, shadow quality
- Color grading: temperature, tint, contrast, saturation
- Grain and texture: film grain, sharpness, skin rendering
- Mood and atmosphere: editorial, candid, glamorous, raw
- Photographer reference: identify similar professional style if applicable
RULE: Derive photography parameters from this reference.

## LOCATION_REF (If provided)
Analyze the location/environment reference:
- Setting type: interior/exterior, natural/constructed
- Architectural elements: walls, floors, windows, materials
- Color palette: dominant colors, accent colors, neutrals
- Lighting environment: natural light direction, artificial sources
- Props and details: furniture, objects, textures visible
- Mood and atmosphere: intimate, expansive, minimal, layered
RULE: Create a SIMILAR but creatively enhanced environment inspired by this reference.

OUTPUT FORMAT:
Return a structured analysis that can be directly integrated into the Campaign Brief.
Focus on specific, actionable descriptions that guide image generation.
Each reference type should produce clear creative direction that enhances fidelity between the client's vision and the final output.
```

### scripts/generate.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "httpx>=0.25.0",
#     "beautifulsoup4>=4.12.0",
# ]
# ///
"""
Ad-Ready: Generate advertising images from product URLs using brand-aware AI pipeline.

IMPORTANT inputs:
  --product-image  Product photo (download from product page) — REQUIRED
  --logo           Brand logo — OPTIONAL (use only if found easily in good quality)
  --reference      Reference ad to clone — OPTIONAL (only when explicitly requested)
  --brand-profile  Brand profile (NEVER leave as "No Brand" if brand is known)
  --prompt-profile Funnel stage (match to campaign objective)

Note: logo and reference use server-side bypass. Empty string = not used.

Usage:
    uv run generate.py --product-url "https://shop.example.com/product" \
        --product-image product.jpg --logo logo.png \
        --brand-profile Nike --prompt-profile Master_prompt_05_Conversion \
        --output ad.png

    # Auto-fetch product image and logo:
    uv run generate.py --product-url "https://shop.example.com/product" \
        --brand-profile Nike --prompt-profile Master_prompt_05_Conversion \
        --auto-fetch --output ad.png
"""

import argparse
import httpx
import os
import sys
import time
import json
import re
from pathlib import Path
from urllib.parse import urlparse, urljoin

sys.stdout.reconfigure(line_buffering=True)
sys.stderr.reconfigure(line_buffering=True)

DEPLOYMENT_ID = "e37318e6-ef21-4aab-bc90-8fb29624cd15"
API_BASE = "https://api.comfydeploy.com/api"

# Dynamic brand profiles from catalog
BRANDS_DIR = Path.home() / "clawd" / "ad-ready" / "configs" / "Brands"

PROMPT_PROFILES = [
    "Master_prompt_01_Awareness",
    "Master_prompt_02_Interest",
    "Master_prompt_03_Consideration",
    "Master_prompt_04_Evaluation",
    "Master_prompt_05_Conversion",
    "Master_prompt_06_Retention",
    "Master_prompt_07_Loyalty",
    "Master_prompt_08_Advocacy",
    "Master_prompt_09_Morfeo_Creative"
]

# Stage selection guide — use this to choose the right profile for each request
# ┌─────────────────────┬──────────────────────────────────────────────────────────────────┐
# │ Stage               │ Best For                                                         │
# ├─────────────────────┼──────────────────────────────────────────────────────────────────┤
# │ 01_Awareness        │ Brand discovery, first impressions. Dynamic scenes, world-build  │
# │                     │ -ing, high-concept creativity. Scroll-stopping visuals.           │
# │ 02_Interest         │ Sustained attention, introduce value. Clear visual idea with a   │
# │                     │ micro-world hinting at use-case. "Learn More" CTAs.              │
# │ 03_Consideration    │ Informed evaluation. Communicate WHAT product does, key          │
# │                     │ differentiator, proof cues. Structured and informative.           │
# │ 04_Evaluation       │ Validate purchase decision. Trust anchors, proof, authority.     │
# │                     │ Reviews, certifications, quality signals.                         │
# │ 05_Conversion       │ Trigger purchase action. Clean, minimal, CTA-dominant.           │
# │                     │ ⚠️ WARNING: Produces minimal/sterile visuals by design.           │
# │ 06_Retention        │ Post-purchase confidence. "You made the right choice."           │
# │                     │ Gentle guidance, onboarding feel.                                │
# │ 07_Loyalty          │ Emotional bond over time. Lifestyle, identity, belonging.        │
# │                     │ Editorial and aspirational.                                       │
# │ 08_Advocacy         │ Turn customers into ambassadors. Share-worthy, community,        │
# │                     │ signal belonging. Organic, social-native feel.                    │
# │ 09_Morfeo_Creative  │ 🎨 CREATIVE MODE. Cinematic, narrative-rich, slightly surreal.   │
# │                     │ Best for visually striking ads. NEVER white backgrounds.          │
# │                     │ Think: movie stills + magical realism + high fashion.             │
# └─────────────────────┴──────────────────────────────────────────────────────────────────┘
#
# DEFAULT SELECTION LOGIC:
# - If user says "ad" or "anuncio" without specifying → use 09_Morfeo_Creative
# - If user asks for "awareness" / "brand discovery" → use 01_Awareness
# - If user asks for "conversion" / "compra" / "CTA" → use 05_Conversion
# - If user asks for creative/original/surreal → use 09_Morfeo_Creative
# - If user asks for "lifestyle" / "editorial" → use 07_Loyalty
# - When in doubt, prefer 09_Morfeo_Creative over 05_Conversion

ASPECT_RATIOS = ["1:1", "4:5", "5:4", "9:16", "16:9", "2:3", "3:2", "3:4", "4:3", "21:9"]


def get_api_key(provided_key: str | None) -> str | None:
    if provided_key:
        return provided_key
    return os.environ.get("COMFY_DEPLOY_API_KEY")


def get_available_brands() -> list[str]:
    """Scan the brands catalog directory for available profiles."""
    brands = ["No Brand"]
    if BRANDS_DIR.exists():
        for f in sorted(BRANDS_DIR.iterdir()):
            if f.suffix == ".json" and not f.name.startswith(("_", ".")):
                brands.append(f.stem)
    return brands


def upload_file(client: httpx.Client, api_key: str, file_path: str) -> str:
    """Upload a local file to ComfyDeploy and return the URL."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    ext = path.suffix.lower()
    if ext in [".jpg", ".jpeg"]:
        content_type = "image/jpeg"
    elif ext == ".webp":
        content_type = "image/webp"
    else:
        content_type = "image/png"

    with open(path, "rb") as f:
        files = {"file": (path.name, f, content_type)}
        response = client.post(
            f"{API_BASE}/file/upload",
            headers={"Authorization": f"Bearer {api_key}"},
            files=files
        )

    if response.status_code != 200:
        raise Exception(f"Upload failed ({response.status_code}): {response.text}")

    data = response.json()
    url = data.get("file_url") or data.get("url") or data.get("download_url")
    if not url:
        raise Exception(f"No URL in upload response: {data}")

    print(f"  ✓ Uploaded: {path.name} → {url[:80]}...", flush=True)
    return url


def resolve_image(client: httpx.Client, api_key: str, value: str) -> str:
    """If value is a local path, upload it. If URL, return as-is."""
    if value.startswith("http://") or value.startswith("https://"):
        return value
    return upload_file(client, api_key, value)


def download_to_file(client: httpx.Client, url: str, dest: Path) -> bool:
    """Download a URL to a local file. Returns True on success."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "image/*,*/*;q=0.8",
        }
        response = client.get(url, headers=headers, follow_redirects=True, timeout=20.0)
        if response.status_code == 200 and len(response.content) > 1000:
            content_type = response.headers.get("content-type", "")
            if "image" in content_type or "octet" in content_type or len(response.content) > 5000:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(response.content)
                size_kb = len(response.content) / 1024
                print(f"  ✓ Downloaded: {dest.name} ({size_kb:.0f}KB)", flush=True)
                return True
    except Exception as e:
        print(f"  ✗ Download failed: {e}", flush=True)
    return False


def fetch_product_image(client: httpx.Client, product_url: str, dest: Path) -> bool:
    """Try to find and download the main product image from a product page."""
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print("  ⚠ beautifulsoup4 not available for product image extraction", flush=True)
        return False

    print("  Fetching product page for main image...", flush=True)
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "text/html,*/*",
        }
        response = client.get(product_url, headers=headers, follow_redirects=True, timeout=20.0)
        if response.status_code != 200:
            print(f"  ✗ Could not fetch product page ({response.status_code})", flush=True)
            return False

        soup = BeautifulSoup(response.text, "html.parser")

        # Strategy 1: og:image meta tag (most reliable)
        og_img = soup.find("meta", property="og:image")
        if og_img and og_img.get("content"):
            img_url = urljoin(product_url, og_img["content"])
            print(f"  Found og:image: {img_url[:80]}...", flush=True)
            if download_to_file(client, img_url, dest):
                return True

        # Strategy 2: Large images in the page
        images = soup.find_all("img")
        candidates = []
        for img in images:
            src = img.get("src") or img.get("data-src") or img.get("data-lazy-src")
            if not src:
                continue
            src = urljoin(product_url, src)
            # Skip tiny images, icons, tracking pixels
            width = img.get("width", "0")
            height = img.get("height", "0")
            try:
                w = int(str(width).replace("px", ""))
                h = int(str(height).replace("px", ""))
            except ValueError:
                w, h = 0, 0
            # Prefer images with product-related attributes
            alt = (img.get("alt") or "").lower()
            classes = " ".join(img.get("class", [])).lower()
            is_product = any(kw in alt + classes for kw in ["product", "hero", "main", "gallery", "zoom"])
            candidates.append((src, w * h if w and h else 0, is_product))

        # Sort: product-related first, then by size
        candidates.sort(key=lambda x: (x[2], x[1]), reverse=True)

        for src, _, _ in candidates[:5]:
            if download_to_file(client, src, dest):
                return True

    except Exception as e:
        print(f"  ✗ Error fetching product image: {e}", flush=True)

    return False


def fetch_brand_logo(client: httpx.Client, brand_name: str, dest: Path) -> bool:
    """Try to find and download a brand logo."""
    if not brand_name or brand_name == "No Brand":
        return False

    print(f"  Searching for {brand_name} logo...", flush=True)

    # Try common logo CDNs and patterns
    clean_name = brand_name.lower().replace("_", "").replace(" ", "").replace("-", "")
    logo_attempts = [
        f"https://logo.clearbit.com/{clean_name}.com",
        f"https://logo.clearbit.com/{clean_name}.com.ar",
        f"https://img.logo.dev/{clean_name}.com?token=pk_X-1ZO13GSgeOoUrIuJ6GMQ",
    ]

    for url in logo_attempts:
        if download_to_file(client, url, dest):
            return True

    print(f"  ⚠ Could not auto-download logo for '{brand_name}'", flush=True)
    print(f"    → Please provide --logo manually (download from brand website)", flush=True)
    return False


def queue_run(client: httpx.Client, api_key: str, inputs: dict) -> str:
    response = client.post(
        f"{API_BASE}/run/deployment/queue",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "deployment_id": DEPLOYMENT_ID,
            "inputs": inputs
        }
    )
    if response.status_code != 200:
        raise Exception(f"Queue failed ({response.status_code}): {response.text}")
    data = response.json()
    run_id = data.get("run_id")
    print(f"  ✓ Queued run: {run_id}", flush=True)
    return run_id


def poll_run(client: httpx.Client, api_key: str, run_id: str, timeout: int = 600) -> dict:
    start = time.time()
    dots = 0
    while time.time() - start < timeout:
        response = client.get(
            f"{API_BASE}/run/{run_id}",
            headers={"Authorization": f"Bearer {api_key}"}
        )
        if response.status_code != 200:
            raise Exception(f"Poll failed: {response.text}")
        data = response.json()
        status = data.get("status")
        if status == "success":
            elapsed = time.time() - start
            print(f"\n  ✓ Generation complete ({elapsed:.0f}s)", flush=True)
            return data
        elif status in ["failed", "error"]:
            raise Exception(f"Run failed: {json.dumps(data, indent=2)[:1000]}")
        dots += 1
        if dots % 6 == 0:
            elapsed = time.time() - start
            print(f"  ⏳ {status}... ({elapsed:.0f}s)", flush=True)
        time.sleep(5)
    raise TimeoutError(f"Timed out after {timeout}s")


def find_output_images(result: dict) -> list[str]:
    """Extract image URLs from run outputs."""
    urls = []
    for output in result.get("outputs", []):
        images = output.get("data", {}).get("images", [])
        for img in images:
            url = img.get("url")
            if url and not url.endswith("_debug.png"):
                urls.append(url)
    return urls


def download_image(client: httpx.Client, url: str, path: str):
    response = client.get(url, timeout=30.0)
    if response.status_code != 200:
        raise Exception(f"Download failed: {response.text}")
    with open(path, "wb") as f:
        f.write(response.content)
    size_mb = len(response.content) / (1024 * 1024)
    print(f"  ✓ Saved: {path} ({size_mb:.1f}MB)", flush=True)


def validate_inputs(args) -> list[str]:
    """Validate inputs and return list of warnings."""
    warnings = []

    if args.brand_profile == "No Brand":
        warnings.append("⚠️  brand-profile is 'No Brand'. If a brand is known, always specify it!")

    if not args.product_image and not args.auto_fetch:
        warnings.append("⚠️  No --product-image provided. Scraping is fragile — provide one for best results.")

    return warnings


def main():
    parser = argparse.ArgumentParser(
        description="Ad-Ready: AI advertising image generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Full generation with all inputs:
  uv run generate.py --product-url "https://..." --product-image product.jpg \\
    --logo logo.png --brand-profile Nike \\
    --prompt-profile Master_prompt_05_Conversion --output ad.png

  # Auto-fetch product image and logo:
  uv run generate.py --product-url "https://..." --brand-profile Nike \\
    --prompt-profile Master_prompt_05_Conversion --auto-fetch --output ad.png
"""
    )

    parser.add_argument("--product-url", required=True, help="Product page URL to scrape")
    parser.add_argument("--product-image", help="Product image (local path or URL). RECOMMENDED.")
    parser.add_argument("--model", "-m", help="Model/talent face image (local path or URL)")
    parser.add_argument("--reference", help="Reference ad to clone (local path or URL). OPTIONAL — only when explicitly requested.")
    parser.add_argument("--logo", help="Brand logo image (local path or URL). OPTIONAL — use if found easily in good quality.")
    parser.add_argument("--brand-profile", default="No Brand",
                       help="Brand profile name from catalog. Use brand-analyzer to create new ones.")
    parser.add_argument("--prompt-profile", default="Master_prompt_09_Morfeo_Creative",
                       help="Funnel stage prompt profile (default: Morfeo Creative)")
    parser.add_argument("--aspect-ratio", default="4:5", choices=ASPECT_RATIOS,
                       help="Output aspect ratio (default: 4:5)")
    parser.add_argument("--language", default="es",
                       help="Output language for ad copy/CTA (default: es)")
    parser.add_argument("--creative-brief", default="",
                       help="Creative direction text: describe scene, mood, style concept")
    parser.add_argument("--output", "-o", required=True, help="Output filename")
    parser.add_argument("--api-key", help="ComfyDeploy API key (or set COMFY_DEPLOY_API_KEY)")
    parser.add_argument("--auto-fetch", action="store_true",
                       help="Auto-download product image and brand logo if not provided")
    parser.add_argument("--list-brands", action="store_true",
                       help="List available brand profiles and exit")

    args = parser.parse_args()

    # List brands mode
    if args.list_brands:
        brands = get_available_brands()
        print(f"Available brand profiles ({len(brands)}):")
        for b in brands:
            print(f"  {b}")
        sys.exit(0)

    api_key = get_api_key(args.api_key)
    if not api_key:
        print("Error: No API key. Set COMFY_DEPLOY_API_KEY or use --api-key", file=sys.stderr)
        sys.exit(1)

    # Validate brand profile exists
    available_brands = get_available_brands()
    if args.brand_profile not in available_brands:
        print(f"Error: Brand profile '{args.brand_profile}' not found in catalog.", file=sys.stderr)
        print(f"Available brands: {', '.join(available_brands[:10])}...", file=sys.stderr)
        print(f"Use brand-analyzer skill to create it first.", file=sys.stderr)
        sys.exit(1)

    # Validate prompt profile
    if args.prompt_profile not in PROMPT_PROFILES:
        print(f"Error: Invalid prompt profile '{args.prompt_profile}'", file=sys.stderr)
        print(f"Valid profiles: {', '.join(PROMPT_PROFILES)}", file=sys.stderr)
        sys.exit(1)

    # Show warnings
    warnings = validate_inputs(args)
    if warnings:
        print("\n⚠️  Input warnings:", flush=True)
        for w in warnings:
            print(f"  {w}", flush=True)
        print("", flush=True)

    with httpx.Client(timeout=60.0) as client:
        print("═══════════════════════════════════════════", flush=True)
        print("  Ad-Ready: Advertising Image Generator", flush=True)
        print("═══════════════════════════════════════════", flush=True)

        producto_url = ""
        model_url = ""
        referencia_url = ""
        marca_url = ""

        # --- Auto-fetch if enabled ---
        if args.auto_fetch:
            print("\n📥 Auto-fetching assets...", flush=True)
            tmp = Path("/tmp/ad-ready")
            tmp.mkdir(exist_ok=True)

            # Product image
            if not args.product_image:
                product_dest = tmp / "product.jpg"
                if fetch_product_image(client, args.product_url, product_dest):
                    args.product_image = str(product_dest)

            # Brand logo
            if not args.logo and args.brand_profile != "No Brand":
                logo_dest = tmp / "logo.png"
                if fetch_brand_logo(client, args.brand_profile, logo_dest):
                    args.logo = str(logo_dest)

        # --- Resolve and upload images ---
        print("\n📤 Uploading assets to ComfyDeploy...", flush=True)

        if args.product_image:
            producto_url = resolve_image(client, api_key, args.product_image)
        else:
            print("  ⚠ No product image — relying on scraper (less reliable)", flush=True)

        if args.model:
            model_url = resolve_image(client, api_key, args.model)

        if args.reference:
            referencia_url = resolve_image(client, api_key, args.reference)

        if args.logo:
            marca_url = resolve_image(client, api_key, args.logo)

        inputs = {
            "producto": producto_url,
            "product_url": args.product_url,
            "model": model_url,
            "referencia": referencia_url,
            "marca": marca_url,
            "brand_profile": args.brand_profile,
            "prompt_profile": args.prompt_profile,
            "aspect_ratio": args.aspect_ratio,
        }

        # Only include language and creative_brief when explicitly provided (on-demand)
        if args.language and args.language != "es":
            inputs["language"] = args.language
        if args.creative_brief:
            inputs["creative_brief"] = args.creative_brief

        print(f"\n🎯 Generation Settings:", flush=True)
        print(f"  Product URL:  {args.product_url[:70]}{'...' if len(args.product_url) > 70 else ''}", flush=True)
        print(f"  Brand:        {args.brand_profile}", flush=True)
        print(f"  Funnel Stage: {args.prompt_profile.split('_')[-1]}", flush=True)
        print(f"  Aspect Ratio: {args.aspect_ratio}", flush=True)
        print(f"  Language:     {args.language}", flush=True)
        if args.creative_brief:
            print(f"  Brief:        {args.creative_brief[:60]}{'...' if len(args.creative_brief) > 60 else ''}", flush=True)
        print(f"  Product Img:  {'✓' if producto_url else '✗ (none)'}", flush=True)
        print(f"  Logo:         {'✓' if marca_url else '— (skipped)'}", flush=True)
        print(f"  Reference:    {'✓' if referencia_url else '— (off)'}", flush=True)
        print(f"  Model:        {'✓' if model_url else '— (no talent)'}", flush=True)

        # Check for critical missing inputs
        missing_critical = []
        if not producto_url:
            missing_critical.append("product image")
        if args.brand_profile == "No Brand":
            missing_critical.append("brand profile")

        if missing_critical:
            print(f"\n⚠️  Missing: {', '.join(missing_critical)}", flush=True)
            print(f"  Proceeding anyway, but output quality may be lower.", flush=True)

        print(f"\n🚀 Queuing generation...", flush=True)
        run_id = queue_run(client, api_key, inputs)

        print(f"⏳ Waiting for completion...", flush=True)
        result = poll_run(client, api_key, run_id, timeout=600)

        image_urls = find_output_images(result)
        if not image_urls:
            print("\n❌ No output images found!", file=sys.stderr)
            outputs = result.get("outputs", [])
            if outputs:
                print(f"Raw outputs: {json.dumps(outputs, indent=2)[:2000]}", file=sys.stderr)
            sys.exit(1)

        print(f"\n📸 Found {len(image_urls)} output image(s)", flush=True)

        # Download the last image (typically the final processed one)
        download_image(client, image_urls[-1], args.output)

        # If multiple images, save all
        if len(image_urls) > 1:
            base = Path(args.output)
            for i, url in enumerate(image_urls[:-1]):
                extra_path = base.parent / f"{base.stem}_v{i+1}{base.suffix}"
                download_image(client, url, str(extra_path))

        print(f"\n✅ Done! Output: {args.output}", flush=True)


if __name__ == "__main__":
    main()
```

