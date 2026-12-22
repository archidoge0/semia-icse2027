---
name: morpheus-fashion-design
description: |
  Generate professional advertising images with AI models holding/wearing products.
  
  ✅ USE WHEN:
  - Need a person/model in the image WITH a product
  - Creating fashion ads, product campaigns, commercial photography
  - Want consistent model face across multiple shots
  - Need professional lighting/camera simulation
  - Input: product image + model reference (or catalog)
  
  ❌ DON'T USE WHEN:
  - Just editing/modifying an existing image → use nano-banana-pro
  - Product-only shot without a person → use nano-banana-pro
  - Already have the hero image, need variations → use multishot-ugc
  - Need video, not image → use veed-ugc after generating image
  - URL-based product fetch with brand profile → use ad-ready instead
  
  OUTPUT: Single high-quality PNG image (2K-4K resolution)
---

# Morpheus Fashion Design

Generate professional fashion/product advertising images using ComfyDeploy's Morpheus Fashion Design workflow.

## ⚠️ CRITICAL RULE: NEVER USE AUTO VALUES

**Configuration packs MUST NEVER be left on `auto` or `AUTO`.**

`auto` = empty values = neutral, boring images with no creative direction.

The pack options listed below are **suggestions/ideas**, but you can send **custom values** that better fit the brief. The goal is to select the **best possible configuration** to represent the image needed for the brief.

### Pack Selection Guidelines

For EVERY generation, thoughtfully select values based on the creative brief:

| Pack | How to Choose |
|------|---------------|
| `style_pack` | Match brand personality: luxury→`premium_restraint`, sports→`cinematic_realism`, street→`street_authentic` |
| `camera_pack` | What camera would a real photographer use? Sports→`sony_a1`, editorial→`hasselblad_x2d`, street→`leica_m6` |
| `lens_pack` | Portrait compression? Anamorphic? Wide? Match the shot type and mood |
| `lighting_pack` | What's described in the brief? Golden hour? Studio? Natural window? Choose accordingly |
| `pose_discipline_pack` | What's the model doing? Sport action→`sport_in_motion`, commercial→`commercial_front_facing` |
| `film_texture_pack` | Warm editorial→`kodak_portra_400`, cinematic→`kodak_vision3_500t`, clean digital→`digital_clean_no_emulation` |
| `environment_pack` | Match brief location: beach→`beach_minimal`, urban→`urban_glass_steel`, nature→provide location_ref image |
| `color_science_pack` | Warm tones? Cool? Cinematic contrast? Select based on mood |
| `time_weather_pack` | When does the scene happen? Golden hour? Midday? Overcast? |

### Example: Oakley Snowboarding Campaign
```python
style_pack = "cinematic_realism"  # NOT auto - sports action needs energy
camera_pack = "sony_a1"            # Fast sports camera
lens_pack = "wide_distortion_controlled"  # Capture the action
lighting_pack = "golden_hour_backlit"     # Alpine dramatic lighting
pose_discipline_pack = "sport_in_motion"  # Rider in action
time_weather_pack = "golden_hour_clear"   # Mountain conditions
```

### Custom Values
If none of the preset options fit, you can write your own value as a descriptive string:
```python
lighting_pack = "harsh alpine midday sun reflecting off fresh powder"
environment_pack = "snowpark with metal rails and pristine packed snow"
```

## Overview

Morpheus Fashion Design is a comprehensive AI workflow for creating high-quality commercial photography with:
- Product integration
- Model face consistency
- Professional lighting and camera settings
- Brand-aligned creative direction

## API Details

**Endpoint:** `https://api.comfydeploy.com/api/run/deployment/queue`
**Deployment ID:** `1e16994d-da67-4f30-9ade-250f964b2abc` (production)

## Required Inputs

### Images (must be URLs)
1. **product** - Product image URL (the item being advertised)
2. **model** - Model face reference (frontal face photo)
3. **logo** - Brand logo (optional, use placeholder if not needed)

## 🎭 Model Catalog

A curated catalog of 114 AI-generated model references is available for use when no specific model is provided.

### Repository
**GitHub:** `https://github.com/PauldeLavallaz/model_management`

### ⚠️ PRIORITY: User-provided model ALWAYS wins
If the user attaches/provides a model image → use that image directly. The catalog is ONLY for when no model is specified.

### Setup (First Time Installation)
```bash
# Clone the catalog to your workspace
git clone https://github.com/PauldeLavallaz/model_management.git models-catalog
```

### Update Catalog
```bash
cd models-catalog && git pull
```

### Local Path (if already cloned)
`~/clawd/models-catalog/catalog/images/`

### Catalog Structure
```
models-catalog/
└── catalog/
    ├── catalog.json      # Full metadata for all models
    └── images/           # Model reference photos (model_01.jpg - model_114.jpg)
```

### Using the Catalog

**Priority order for model selection:**
1. **User provides model image** → Use that image directly
2. **User describes desired model** → Search catalog and select best match
3. **No specification** → Select appropriate model based on campaign brief

### Searching the Catalog
```bash
# List all models with basic info
cat models-catalog/catalog/catalog.json | jq '[.talents[] | {id, name, gender, ethnicity, tags: .tags[0:2]}]'

# Find models by ethnicity
cat models-catalog/catalog/catalog.json | jq '[.talents[] | select(.ethnicity == "hispanic") | {id, name, description}]'

# Find models by tag
cat models-catalog/catalog/catalog.json | jq '[.talents[] | select(.tags[] == "commercial") | {id, name, ethnicity}]'

# Find models by gender
cat models-catalog/catalog/catalog.json | jq '[.talents[] | select(.gender == "male") | {id, name, ethnicity}]'
```

### Model Attributes
Each model entry includes:
- `id`: Unique identifier (model_01, model_02, etc.)
- `name`: Model name
- `gender`: female, male, non-binary
- `ethnicity`: african, asian, caucasian, hispanic, mixed, etc.
- `age_group`: young_adult, adult, mature
- `tags`: editorial, commercial, beauty, lifestyle, avant-garde, etc.
- `description`: Detailed description of look and best uses
- `image_path`: Path to reference image

### Example: Selecting a Model
```bash
# For an Argentine campo/gaucho campaign, find hispanic females with commercial tags:
cat models-catalog/catalog/catalog.json | jq '[.talents[] | select(.ethnicity == "hispanic" and .gender == "female" and (.tags[] == "commercial" or .tags[] == "lifestyle")) | {id, name, description}]'

# Then use the selected model:
--model "models-catalog/catalog/images/model_08.jpg"
```

### Creative Brief
1. **brief** - Detailed campaign description including:
   - Scene/location description
   - Model pose and action
   - Product placement and interaction
   - Lighting and mood
   - Camera technique
   - Visual style

2. **target** - Target audience description including:
   - Demographics
   - Psychographics
   - Interests and lifestyle

### Configuration Packs

| Pack | Options |
|------|---------|
| `style_pack` | auto, premium_restraint, editorial_precision, cinematic_realism, cinematic_memory, campaign_hero, product_truth, clean_commercial, street_authentic, archive_fashion, experimental_authorial |
| `shot_pack` | auto, full_body_wide, medium_shot, close_up, low_angle_hero, three_quarter, waist_up, etc. |
| `camera_pack` | auto, arri_alexa35, canon_r5, hasselblad_x2d, leica_m6, sony_a1, etc. |
| `lens_pack` | auto, cooke_anamorphic_i_50, leica_noctilux_50, zeiss_otus_55, etc. |
| `lighting_pack` | auto, golden_hour_backlit, natural_window, studio_three_point, etc. |
| `pose_discipline_pack` | auto, commercial_front_facing, street_style_candid_walk, sport_in_motion, etc. |
| `film_texture_pack` | auto, kodak_portra_400, fujifilm_velvia_50, digital_clean_no_emulation, etc. |
| `color_science_pack` | auto, neutral_premium_clean, warm_golden_editorial, cinematic_low_contrast, etc. |
| `environment_pack` | AUTO, beach_minimal, urban_glass_steel, street_crosswalk, etc. |
| `time_weather_pack` | auto, golden_hour_clear, bright_midday_sun, overcast_winter_daylight, etc. |
| `branding_pack` | logo_none, logo_discreet_lower, logo_top_corner, logo_center_watermark, logo_integrated |
| `intent` | auto, awareness, consideration, conversion, retention |
| `aspect_ratio` | 9:16, 16:9, 1:1, 4:5, 5:4, 3:4, 4:3 |

## Workflow Process

1. **Receive request** with brand/product info
2. **Design brief** aligned with brand identity and campaign goals
3. **Define target audience** with demographics and psychographics
4. **Prepare images**:
   - Download product image(s)
   - Download/find model reference (frontal face)
   - Upload to ComfyDeploy storage to get URLs
5. **Select packs** based on creative direction
6. **Submit job** and poll for completion
7. **Deliver results**

## Usage

```bash
uv run ~/.clawdbot/skills/morpheus-fashion-design/scripts/generate.py \
  --product "path/to/product.jpg" \
  --model "path/to/model-face.jpg" \
  --brief "Campaign brief text..." \
  --target "Target audience description..." \
  --aspect-ratio "4:5" \
  --style-pack "street_authentic" \
  --output "output-filename.png"
```

## Example Brief (Franuí Carnaval)

```
La campaña Franuí Carnaval captura el espíritu festivo y la alegría del carnaval brasileño 
en Copacabana. Una mujer afrobrasileña baila en medio de la multitud, sosteniendo el 
producto Franuí Milk hacia la cámara en un gesto espontáneo y celebratorio. La escena 
está llena de confeti, movimiento y energía. La fotografía adopta un estilo documental 
con motion blur intencional, ángulo bajo que empodera al sujeto, y el producto como 
elemento hero en primer plano. La luz es natural de día tropical, cálida y vibrante.
```

## Example Target (Franuí Carnaval)

```
Jóvenes adultos 18-35, principalmente mujeres pero inclusivo, que celebran la vida, 
la música y los momentos compartidos. Consumidores de experiencias premium que buscan 
productos que se integren naturalmente a sus momentos de disfrute. Activos en redes 
sociales, valoran la autenticidad y la conexión cultural. Mercado: Brasil y LATAM.
```

## Important Notes

### Studio Override
The workflow has an automatic `studio_override` that activates when no location reference is provided. This will use a white cyclorama background regardless of the brief description.

**To get environmental backgrounds:**
1. Provide a `location_ref` image, OR
2. Set `environment_pack` to a specific environment (e.g., `beach_minimal`, `street_crosswalk`)

### Priority Hierarchy
The system follows this priority:
1. Talent (identity preservation) > 
2. Garments (product fidelity) > 
3. Fit > Pose > Style > Location > Branding

## API Key

**DO NOT pass the API key via parameter.** Leave it empty.

The API key is already configured in ComfyDeploy. Passing `--api-key` will cause authentication errors.

## Troubleshooting

### Imagen negra o vacía
Si la imagen generada sale completamente negra o vacía, es el **filtro de moderación de Google/Gemini**. Causas comunes:
- Se pidió una persona famosa o celebridad
- Contenido considerado sensible por el modelo
- La combinación de prompt + imágenes fue rechazada por políticas de contenido

**Solución:** Modificar el prompt para evitar referencias a personas reales/famosas, o cambiar elementos que puedan activar el filtro.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pauldelavallaz",
  "slug": "morpheus-fashion-design",
  "displayName": "Morpheus Fashion Design",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770859133216,
    "commit": "https://github.com/openclaw/skills/commit/5f7c2a53f143914539dad6370204fc7f60b1dc8c"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1770788206218,
      "commit": "https://github.com/openclaw/skills/commit/92d3387a31cd9cea78e0143c74b5483f51c58ff5"
    },
    {
      "version": "1.1.0",
      "publishedAt": 1770276615241,
      "commit": "https://github.com/clawdbot/skills/commit/5da7465c916ddd7da239c111e4bbb4571d5b7c59"
    }
  ]
}
```

### scripts/generate.py

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "httpx>=0.25.0",
# ]
# ///
"""
Generate fashion/product advertising images using Morpheus Fashion Design workflow.

Usage:
    uv run generate.py --product product.jpg --model model.jpg --brief "..." --target "..." --output output.png
"""

import argparse
import httpx
import os
import sys
import time
import base64
from pathlib import Path

# Force unbuffered output
sys.stdout.reconfigure(line_buffering=True)
sys.stderr.reconfigure(line_buffering=True)


DEPLOYMENT_ID = "1e16994d-da67-4f30-9ade-250f964b2abc"
API_BASE = "https://api.comfydeploy.com/api"
# Gemini API key is now embedded in the ComfyDeploy workflow - no need to pass it


def get_api_key(provided_key: str | None) -> str | None:
    """Get API key from argument or environment."""
    if provided_key:
        return provided_key
    return os.environ.get("COMFY_DEPLOY_API_KEY")


def upload_file(client: httpx.Client, api_key: str, file_path: str) -> str:
    """Upload a file to ComfyDeploy and return the URL."""
    path = Path(file_path)
    print(f"[DEBUG] upload_file called for: {file_path}", flush=True)
    
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Determine content type
    content_type = "image/jpeg" if path.suffix.lower() in [".jpg", ".jpeg"] else "image/png"
    print(f"[DEBUG] Content type: {content_type}", flush=True)
    
    # Upload file using multipart form
    print(f"[DEBUG] Opening file and preparing upload...", flush=True)
    with open(path, "rb") as f:
        files = {"file": (path.name, f, content_type)}
        print(f"[DEBUG] Sending POST to {API_BASE}/file/upload", flush=True)
        response = client.post(
            f"{API_BASE}/file/upload",
            headers={"Authorization": f"Bearer {api_key}"},
            files=files
        )
    
    print(f"[DEBUG] Response status: {response.status_code}", flush=True)
    print(f"[DEBUG] Response body: {response.text[:500]}", flush=True)
    
    if response.status_code != 200:
        raise Exception(f"Failed to upload file: {response.text}")
    
    upload_info = response.json()
    file_url = upload_info.get("file_url") or upload_info.get("url") or upload_info.get("download_url")
    
    if not file_url:
        raise Exception(f"No URL in response: {upload_info}")
    
    print(f"Uploaded: {path.name} -> {file_url}", flush=True)
    return file_url


def queue_run(client: httpx.Client, api_key: str, inputs: dict) -> str:
    """Queue a run and return the run_id."""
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
        raise Exception(f"Failed to queue run: {response.text}")
    
    data = response.json()
    run_id = data.get("run_id")
    print(f"Queued run: {run_id}")
    return run_id


def poll_run(client: httpx.Client, api_key: str, run_id: str, timeout: int = 600) -> dict:
    """Poll for run completion."""
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        response = client.get(
            f"{API_BASE}/run/{run_id}",
            headers={"Authorization": f"Bearer {api_key}"}
        )
        
        if response.status_code != 200:
            raise Exception(f"Failed to get run status: {response.text}")
        
        data = response.json()
        status = data.get("status")
        
        if status == "success":
            print("Run completed successfully!")
            return data
        elif status in ["failed", "error"]:
            raise Exception(f"Run failed: {data}")
        
        print(f"Status: {status}... waiting")
        time.sleep(5)
    
    raise TimeoutError(f"Run timed out after {timeout}s")


def download_output(client: httpx.Client, output_url: str, output_path: str):
    """Download the output image."""
    response = client.get(output_url)
    if response.status_code != 200:
        raise Exception(f"Failed to download output: {response.text}")
    
    with open(output_path, "wb") as f:
        f.write(response.content)
    
    print(f"Saved: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Generate images with Morpheus Fashion Design")
    
    # Required inputs
    parser.add_argument("--product", "-p", required=True, help="Product image path")
    parser.add_argument("--model", "-m", required=True, help="Model face image path")
    parser.add_argument("--brief", "-b", required=True, help="Campaign brief")
    parser.add_argument("--target", "-t", required=True, help="Target audience")
    parser.add_argument("--output", "-o", required=True, help="Output filename")
    
    # Optional inputs
    parser.add_argument("--logo", help="Logo image path (optional)")
    parser.add_argument("--api-key", "-k", help="ComfyDeploy API key")
    
    # Packs
    parser.add_argument("--style-pack", default="auto", 
                       choices=["auto","premium_restraint","editorial_precision","cinematic_realism",
                               "cinematic_memory","campaign_hero","product_truth","clean_commercial",
                               "street_authentic","archive_fashion","experimental_authorial"])
    parser.add_argument("--shot-pack", default="auto")
    parser.add_argument("--camera-pack", default="auto")
    parser.add_argument("--lens-pack", default="auto")
    parser.add_argument("--lighting-pack", default="auto")
    parser.add_argument("--pose-pack", default="auto")
    parser.add_argument("--film-pack", default="auto")
    parser.add_argument("--color-pack", default="auto")
    parser.add_argument("--environment-pack", default="AUTO")
    parser.add_argument("--time-weather-pack", default="auto")
    parser.add_argument("--branding-pack", default="logo_none",
                       choices=["logo_none","logo_discreet_lower","logo_top_corner",
                               "logo_center_watermark","logo_integrated"])
    parser.add_argument("--intent", default="auto",
                       choices=["auto","awareness","consideration","conversion","retention"])
    parser.add_argument("--aspect-ratio", default="4:5",
                       choices=["9:16","16:9","1:1","4:5","5:4","3:4","4:3"])
    parser.add_argument("--seed", type=int, default=-1, help="Random seed (-1 for random)")
    
    args = parser.parse_args()
    
    # Warn about AUTO values - they produce boring results!
    auto_packs = []
    if args.style_pack == "auto":
        auto_packs.append("--style-pack")
    if args.camera_pack == "auto":
        auto_packs.append("--camera-pack")
    if args.lens_pack == "auto":
        auto_packs.append("--lens-pack")
    if args.lighting_pack == "auto":
        auto_packs.append("--lighting-pack")
    if args.pose_pack == "auto":
        auto_packs.append("--pose-pack")
    if args.film_pack == "auto":
        auto_packs.append("--film-pack")
    if args.color_pack == "auto":
        auto_packs.append("--color-pack")
    if args.environment_pack.upper() == "AUTO":
        auto_packs.append("--environment-pack")
    if args.time_weather_pack == "auto":
        auto_packs.append("--time-weather-pack")
    
    if auto_packs:
        print("\n" + "="*60, file=sys.stderr)
        print("⚠️  WARNING: AUTO VALUES DETECTED!", file=sys.stderr)
        print("="*60, file=sys.stderr)
        print(f"The following packs are set to 'auto': {', '.join(auto_packs)}", file=sys.stderr)
        print("AUTO = empty values = neutral, boring images!", file=sys.stderr)
        print("Always specify creative values aligned with the brief.", file=sys.stderr)
        print("="*60 + "\n", file=sys.stderr)
    
    # Get API key
    api_key = get_api_key(args.api_key)
    if not api_key:
        print("Error: No API key provided.", file=sys.stderr)
        print("Set COMFY_DEPLOY_API_KEY or use --api-key", file=sys.stderr)
        sys.exit(1)
    
    # Create HTTP client
    with httpx.Client(timeout=60.0) as client:
        # Upload images
        print("Uploading images...")
        product_url = upload_file(client, api_key, args.product)
        model_url = upload_file(client, api_key, args.model)
        
        logo_url = ""
        if args.logo:
            logo_url = upload_file(client, api_key, args.logo)
        
        # Build inputs
        inputs = {
            "product": product_url,
            "model": model_url,
            "logo": logo_url,
            "brief": args.brief,
            "target": args.target,
            "input_seed": args.seed,
            "branding_pack": args.branding_pack,
            "aspect_ratio": args.aspect_ratio,
            "style_pack": args.style_pack,
            "camera_pack": args.camera_pack,
            "lens_pack": args.lens_pack,
            "film_texture_pack": args.film_pack,
            "color_science_pack": args.color_pack,
            "shot_pack": args.shot_pack,
            "pose_discipline_pack": args.pose_pack,
            "lighting_pack": args.lighting_pack,
            "time_weather_pack": args.time_weather_pack,
            "environment_pack": args.environment_pack,
            "intent": args.intent
        }
        
        # Queue run
        print("Queuing generation...")
        run_id = queue_run(client, api_key, inputs)
        
        # Poll for completion
        print("Waiting for completion...")
        result = poll_run(client, api_key, run_id)
        
        # Download output
        outputs = result.get("outputs", [])
        if outputs:
            output_url = outputs[0].get("url") or outputs[0].get("data", {}).get("images", [{}])[0].get("url")
            if output_url:
                download_output(client, output_url, args.output)
            else:
                print(f"Output data: {outputs}")
        else:
            print("No outputs in result")
            print(f"Full result: {result}")


if __name__ == "__main__":
    main()
```

