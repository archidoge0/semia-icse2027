---
name: vtl-image-analysis
description: >
  Measure compositional structure in AI-generated images using the Visual
  Thinking Lens (VTL) framework. Detects default-mode bias (center lock,
  radial collapse, low tension) and generates targeted re-prompts via
  configurable operators. Run after image generation to diagnose and improve
  compositional quality.
metadata:
  openclaw:
    emoji: "🎛️"
    category: image
    requires:
      bins: ["python3"]
    install:
      - id: pip
        kind: pip
        packages: ["numpy", "opencv-python-headless", "scikit-image", "scipy", "pyyaml"]
---

# VTL Image Analysis

Use this skill whenever a user asks to analyze, diagnose, or improve a
generated image's composition. Also invoke it proactively after image
generation if the user has requested better compositional quality.

## When to Use

- User says "analyze this image", "why does this look generic/flat/boring"
- User asks to improve a generated image's composition
- After generating an image with openai-image-gen or similar skills
- User asks why their prompts aren't producing interesting layouts

## Step 1 — Measure

Run the probe script on the image:

```bash
python3 scripts/vtl_probe.py <image_path>
```

This returns JSON. Example:
```json
{
  "valid": true,
  "mask_status": "PASS",
  "delta_x": -0.027,
  "delta_y": 0.008,
  "r_v": 0.875,
  "rho_r": 12.4,
  "dRC": 0.40,
  "dRC_label": "mass-dominant",
  "k_var": 1.12,
  "infl_density": 0.16,
  "flags": ["CENTER_LOCK"]
}
```

## HARD STOP — Refusal Gate

**Before reporting any results, check `valid` and `mask_status`.**

If `valid` is false OR `mask_status` is `"FAIL"`:
> "VTL measurement failed: [error message]. The image does not have sufficient
> structural signal for reliable compositional analysis. Try a different image
> or one with more defined edges and contrast."

**Stop here. Do not report coordinates. Do not generate re-prompts.**

If `mask_status` is `"WARN"`:
> "VTL measurement returned low-confidence results (sparse structural signal).
> Coordinates are reported but treat them as indicative, not definitive."
> Then continue with the caveat attached to all outputs.

This refusal is non-negotiable. Fabricating a compositional reading from a
failed measurement produces false diagnosis. The framework is deterministic
by design — an uncertain measurement is reported as uncertain, not smoothed over.

---

## Step 2 — Report Coordinates

Report the five coordinates plainly:

```
VTL ANALYSIS
────────────────────────────────
Placement   Δx={delta_x}  Δy={delta_y}
Void        rᵥ={r_v}
Packing     ρᵣ={rho_r}
Radial      dRC={dRC}  [{dRC_label}]
Tension     k_var={k_var}

FLAGS: {flags or NONE}
```

---

## Step 3 — Generate Re-Prompt (if flags present)

Run the regen script with the user's original prompt and the metrics output:

```bash
python3 scripts/vtl_regen.py \
  --prompt "USER'S ORIGINAL PROMPT" \
  --metrics <path_to_metrics.json> \
  --out prompts.json
```

This selects operators from `operators.yaml` based on which flags fired and
returns up to 3 prompt variants. Report the `selected` variant as the primary
recommendation and offer the alternatives.

If no flags fired, report: "No default-mode patterns detected. Coordinates are
within normal range."

---

## Operator Logic

Operators live in `operators.yaml`. They are rule-based — triggers are evaluated
deterministically against the metric values. The AI does not invent or modify
operators. If a trigger fires, the patch is applied. If not, it isn't.

Do not override operator logic. Do not substitute your own re-prompt language
for what the operator specifies. The operators are the prescription layer —
they are the operator's responsibility, not the AI's improvisation.

If the user wants to modify re-prompt behavior, direct them to edit `operators.yaml`.

---

## Notes

- Metrics describe compositional coordinates, not quality. CENTER_LOCK is not
  "bad" — it's a signal that the model defaulted. A portrait photographer
  choosing center composition is authorship. An AI doing it on every prompt
  regardless of content is prior behavior. VTL measures the difference.
- dRC requires radial eligibility. If mass centroid is very close to frame
  center, dRC is labeled "dual-center" — report the label, not a number
  interpretation.
- Full metric definitions: references/vtl-metrics.md
- Full framework: https://github.com/rusparrish/Visual-Thinking-Lens
- Author: Russell Parrish — https://artistinfluencer.com

## [Additional Markdown]

### LICENSE.md

Creative Commons Attribution 4.0 International (CC BY 4.0)

Copyright (c) 2025-2026 Russell Parrish — https://artistinfluencer.com

You are free to:
  Share — copy and redistribute the material in any medium or format
  Adapt — remix, transform, and build upon the material for any purpose,
           even commercially.

Under the following terms:
  Attribution — You must give appropriate credit to Russell Parrish
                (https://artistinfluencer.com), provide a link to this
                license, and indicate if changes were made. You may do
                so in any reasonable manner, but not in any way that
                suggests the licensor endorses you or your use.

No additional restrictions — You may not apply legal terms or
technological measures that legally restrict others from doing anything
the license permits.

Full license text: https://creativecommons.org/licenses/by/4.0/

Visual Thinking Lens (VTL) Framework:
https://github.com/rusparrish/Visual-Thinking-Lens

### README.md

# vtl-image-analysis

**Visual Thinking Lens compositional analysis for AI-generated images.**

Measures structural coordinates, detects default-mode bias, and generates
targeted re-prompts via configurable operators.

## What It Does

Runs a five-metric structural health check on a generated image:

| Metric | What It Detects |
|--------|----------------|
| **Δx,y** | Placement offset from frame center |
| **rᵥ** | Void ratio (gradient field sparsity) |
| **ρᵣ** | Packing density (convex hull fill) |
| **k_var / infl_density** | Curvature torque (directional tension along contours) |
| **dRC** | Radial compliance delta (frame-lock vs. mass-anchor) |

Flags default-mode patterns. Generates re-prompts via rule-based operators
in `operators.yaml` — deterministic, not AI-invented.

**Hard stop:** If measurement fails (insufficient structure, bad mask), the
skill refuses to report coordinates or generate re-prompts. No fabricated
diagnosis.

## Install

```bash
clawhub install vtl-image-analysis
```

Or drop the folder into `~/.openclaw/skills/`.

**Dependencies:** python3, numpy, opencv-python-headless, scikit-image, scipy, pyyaml

## Usage

Talk to your agent:

- "Analyze this image's composition"
- "Why does this generated image look generic?"
- "Diagnose and re-prompt this image"

Or run directly:

```bash
# Measure
python3 scripts/vtl_probe.py image.png

# Batch measure a folder
python3 scripts/vtl_probe.py path/to/folder/

# Generate re-prompts
python3 scripts/vtl_regen.py \
  --prompt "YOUR ORIGINAL PROMPT" \
  --metrics metrics.jsonl \
  --out prompts.json
```

## Customizing Operators

Re-prompt behavior lives in `operators.yaml`. Triggers are simple expressions
evaluated against metric values. Patch text is appended to the original prompt.

Edit `operators.yaml` to tune thresholds, change patch language, or add new
operators. The measurement code is separate and unchanged.

## Files

```
vtl-image-analysis/
├── SKILL.md                  — agent instructions
├── operators.yaml            — re-prompt operators (edit to customize)
├── scripts/
│   ├── vtl_probe.py          — measurement (deterministic, version-locked)
│   └── vtl_regen.py          — operator selection + prompt patching
└── references/
    └── vtl-metrics.md        — full metric definitions and math
```

## Background

Built on the **Visual Thinking Lens (VTL)** framework — empirical measurement
of compositional structure in AI-generated images across Sora, MidJourney,
OpenArt, and other platforms.

Core finding: AI models exhibit measurable compositional priors — attractor
coordinates that persist regardless of prompt content. Semantically diverse
prompts map to structurally identical coordinates.

**Full framework:** https://github.com/rusparrish/Visual-Thinking-Lens  
**Author:** Russell Parrish — https://artistinfluencer.com

### references/vtl-metrics.md

# VTL Metric Reference

Full mathematical definitions for the five VTL compositional coordinates.
This document is for reference — the agent instructions live in SKILL.md.

Framework: https://github.com/rusparrish/Visual-Thinking-Lens
Author: Russell Parrish — https://artistinfluencer.com

---

## Core Architecture

VTL treats composition as a **gradient-field problem**, not an object-recognition
problem. Given an input image I(x,y):

1. Convert to grayscale luminance
2. Normalize to [0, 1]
3. Compute Sobel gradient magnitude field
4. Derive **adaptive mass mask** from percentile band of gradient magnitude

High gradient magnitude = edges, contrast boundaries, texture transitions.
These are treated as **visual mass** — the substrate for all measurements.

**The mask is not semantic.** It does not identify objects. It identifies
structural activity in the pixel field.

### Frozen Preprocessing Constants

| Parameter | Value | Purpose |
|-----------|-------|---------|
| TARGET_MAX_SIDE | 1536px | Canonical working size |
| GRAD_LOW_PCT | 85.0 | Lower percentile of mass band |
| GRAD_HIGH_PCT | 97.0 | Upper percentile of mass band |
| EDGE_MARGIN_PX | 2 | Border guard (artifact suppression) |
| R_V_ABSOLUTE_THRESH | 0.15 | Absolute gradient threshold for void ratio |

Any change to preprocessing constants constitutes a new device version and
breaks cross-image comparability.

---

## Metric 1: Δx,y — Placement Offset

**Definition:** Normalized centroid distance from frame center on each axis.

**Computation:**
```
mass_mask = pixels in [P85, P97] gradient band, excluding edge margin
x_centroid = mean(x-coordinates of mask pixels)
Δx = (x_centroid - (frame_width - 1) / 2) / frame_width
Δy = (y_centroid - (frame_height - 1) / 2) / frame_height
```

**Output range:** [-0.5, +0.5] on each axis

**Interpretation:**
- Δx = 0 → centroid at horizontal center
- Δx > 0 → centroid right of center
- Δx < 0 → centroid left of center
- |Δx| > 0.15 → meaningful displacement
- Batch variance < 0.05 → compositional monoculture signal

**Empirical note:** Sora attractor coordinates cluster at Δx ≈ 0.38–0.45 in
off-center tests, while reverting to Δx ≈ 0.02 under neutral prompting
regardless of semantic content variation.

---

## Metric 2: rᵥ — Void Ratio

**Definition:** Fraction of frame where gradient magnitude falls below an
absolute threshold. Measures gradient sparsity.

**Computation:**
```
rᵥ = 1.0 - (count of pixels where gmag ≥ 0.15) / total_pixel_count
```

**Key distinction from mass_fraction:** rᵥ uses an absolute threshold
(contrast-sensitive by design). mass_fraction uses percentile-based masking
(contrast-invariant). They measure different things.

**Output range:** [0.0, 1.0]

**Interpretation:**
- rᵥ > 0.85 → gradient-quiet field (smooth surfaces, minimal structure)
- rᵥ < 0.65 → gradient-active field (textured, dense edges)
- rᵥ correlates ≈ -0.97 with gradient_floor_85 empirically

**Cross-engine warning:** Always report rᵥ alongside gradient_floor_85
(85th percentile gradient value). Different engines have different baseline
activation levels; rᵥ alone is ambiguous cross-engine.

---

## Metric 3: ρᵣ — Packing Density

**Definition:** Ratio of mass pixel count to convex hull area, scaled ×100.
Measures how densely mass fills its own bounding geometry.

**Computation:**
```
pts = (x, y) coordinates of all mass mask pixels
hull = ConvexHull(pts)
ρᵣ = 100 × (len(pts) / hull.volume)   # .volume = 2D polygon area in scipy
```

**Note:** In scipy's ConvexHull, `.volume` = polygon area and `.area` =
perimeter in 2D. Use `.volume` for the area calculation.

**Output range:** Approximately [0, 100], relative interpretation

**Interpretation:**
- Low ρᵣ → scattered elements, large empty convex hull
- High ρᵣ → dense, compressed mass
- Combined with rᵥ: distinguishes "quiet because sparse" vs "quiet because smooth"

---

## Metric 4: G3 — Curvature Torque

**Source:** VCLI-G (Visual Cognitive Load Index — Geometric), G3 component.
Not a kernel metric. Measures directional tension and perceptual load.

**Definition:** Variance of signed curvature κ along image contours, plus
inflection point density.

**Computation:**
```
gray_smooth = gaussian_filter(gray, σ=1.0)
contours = find_contours(gray_smooth, level=gray_smooth.mean())

for each contour with len ≥ 9:
    smooth x,y with Savitzky-Golay (window=9, poly=2)
    dx = gradient(xs), dy = gradient(ys)
    ddx = gradient(dx), ddy = gradient(dy)
    κ = (dx·ddy - dy·ddx) / (dx² + dy²)^1.5

k_var = var(concat all κ values)
infl_density = total_sign_changes / total_contour_length
```

**Output:**
- `k_var` — curvature variance (spread of directional pressure)
- `infl_density` — inflection points per unit path length

**Interpretation:**
- k_var < 0.5 → smooth, unresisted flow (LOW_TENSION flag)
- k_var > 2.0 → strong turbulence, high perceptual load
- AI defaults cluster toward k_var < 0.3 under neutral prompting
- High infl_density = many directional reversals = friction, recursion

---

## Metric 5: dRC — Radial Compliance Delta (RCA-2)

**Source:** Dual-Center Radial Compliance Analyzer (RCA-2).
Most diagnostic metric for detecting AI compositional default behavior.

**Definition:** Difference between mass-centered and frame-centered radial
compliance. Indicates which coordinate system the image's radial structure
stabilizes around.

**Computation:**
```
# Build radial mass profiles in concentric rings (N=20)
profile_f = radial_mass_profile(gmag, center=frame_center)
profile_s = radial_mass_profile(gmag, center=mass_centroid)

# Fit ideal exponential decay to each profile
RC_f = 1 - JSD(profile_f, ideal_exponential_f)
RC_s = 1 - JSD(profile_s, ideal_exponential_s)

dRC = RC_s - RC_f
```

Where JSD = Jensen-Shannon divergence between actual profile and fitted
exponential decay ideal.

**Radial eligibility:** RC_s is not independently meaningful if the mass
centroid is within ~3% of frame dimensions from the frame center. In this
case, report as "dual-center" rather than a dRC value.

**Output range:** [-1.0, +1.0]

**Classification:**
| dRC | Label |
|-----|-------|
| < -0.06 | Frame-dominant (radial collapse — AI default) |
| -0.06 to +0.06 | Neutral |
| > +0.06 | Mass-dominant (subject-anchored) |
| centroid ≈ frame center | Dual-center |

**Why this matters:** AI models exhibit a strong default behavior of
organizing radial structure around the frame center regardless of where
the semantic subject is placed. A prompt may successfully shift a subject
off-center while the underlying radial geometry snaps back to frame-center
compliance. dRC < -0.06 reveals this reversion.

**Steering note:** Specifying subject position explicitly
("place the subject at the upper-left third") is more reliably effective
than style instructions ("use off-center composition"). The model anchors
radial decay to mass position when given a coordinate.

---

## Framework Context

VTL metrics are a coordinate system, not a quality score. They locate an
image in compositional space. The diagnostic power is in **distribution
analysis across batches**, not individual image values.

**Core finding from empirical testing (600+ images, Sora / MidJourney /
OpenArt):** Semantically diverse prompts map to structurally identical
coordinates. AI models exhibit measurable compositional priors — attractor
basins that persist regardless of prompt content. VTL instruments this
decoupling between semantic intent and structural realization.

Full notebooks, data, and documentation:
https://github.com/rusparrish/Visual-Thinking-Lens


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rusparrish",
  "slug": "vtl-image-analysis",
  "displayName": "VTL Image Analysis",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772016350899,
    "commit": "https://github.com/openclaw/skills/commit/ca0365f27096056e3ba071bd2781736cad03b3ba"
  },
  "history": []
}
```

### operators.yaml

```yaml
version: 1
name: vtl-operators
notes:
  - "Operators are prompt patches. They do not judge aesthetics."
  - "Triggers are evaluated deterministically against metric values."
  - "The AI does not modify or invent operators. Edit this file to change behavior."
  - "Patch language appends geometric constraints — it does not rewrite the subject."
  - "Based on VTL framework research: https://github.com/rusparrish/Visual-Thinking-Lens"

operators:

  - id: displace_mass
    label: "Displace mass (break center lock)"
    triggers:
      - "abs(delta_x) < 0.05 and abs(delta_y) < 0.05"
    intent:
      - "shift visual mass off frame center"
      - "prevent recentralization"
    patch:
      - "Place the primary subject and visual mass in the left or right third of the frame."
      - "The geometric center of the frame should feel secondary or empty."
      - "Do not center the composition. Specify the subject's position explicitly as a coordinate, not a style instruction."

  - id: break_radial_prior
    label: "Break radial prior (reduce frame-centered radial anchoring)"
    triggers:
      - "dRC is not None and dRC < -0.06"
    intent:
      - "shift radial structure from frame center to subject"
    patch:
      - "Organize the image's radial structure around the subject itself, not the frame center."
      - "Place the subject at a specific offset — for example, upper-left third."
      - "Let visual weight and depth cues follow the subject's position. The frame center should carry no special gravity."

  - id: increase_tension
    label: "Increase curvature torque (raise directional strain)"
    triggers:
      - "k_var < 0.5"
    intent:
      - "introduce directional opposition"
      - "prevent smooth resolution"
    patch:
      - "Introduce directional opposition in the composition. Visual paths should encounter resistance or reversal."
      - "Avoid smooth, resolved flow. Create competing directional forces across the frame."
      - "Add partial occlusion or a strong diagonal axis to create turning pressure."

  - id: activate_periphery
    label: "Activate periphery (redistribute gradient field)"
    triggers:
      - "r_v > 0.85"
    intent:
      - "push structural energy toward frame edges"
      - "break central mound behavior"
    patch:
      - "Activate the frame edges with secondary structure — subtle environmental elements, architecture, or lateral flow."
      - "Avoid a single central cluster. Distribute visual interest across at least two regions."
      - "Introduce a diagonal or lateral element that touches a frame edge."

  - id: decompress_packing
    label: "Decompress packing (increase breathing room)"
    triggers:
      - "rho_r > 15.0"
    intent:
      - "reduce material compression"
      - "separate compositional layers"
    patch:
      - "Increase negative space around the subject. Avoid dense textures or compressed mass."
      - "Separate foreground, subject, and background into distinct planes with clean transitions."
      - "Prefer larger tonal shapes over micro-detail and repeated patterns."

selection_rules:
  # Deterministic priority. First applicable operator is selected.
  # Up to 2 additional applicable operators are offered as alternatives.
  ordered_priority:
    - displace_mass
    - break_radial_prior
    - activate_periphery
    - increase_tension
    - decompress_packing
```

### scripts/vtl_probe.py

```python
#!/usr/bin/env python3
"""
VTL Probe — Visual Thinking Lens (VTL)
Deterministic compositional measurement from gradient field.

Outputs JSON with valid/mask_status gate. If valid=false or mask_status=FAIL,
downstream tools must not interpret coordinates.

Usage:
    python3 scripts/vtl_probe.py <image_path>
    python3 scripts/vtl_probe.py <folder_path>   # batch -> metrics.jsonl

Author: Russell Parrish — https://artistinfluencer.com
Framework: https://github.com/rusparrish/Visual-Thinking-Lens
"""

import sys, os, json
import numpy as np
import cv2
from glob import glob
from scipy.spatial import ConvexHull
from scipy.optimize import curve_fit
from skimage.measure import label, find_contours
from skimage.filters import gaussian
from scipy.signal import savgol_filter

# ── FROZEN DEVICE CONSTANTS ───────────────────────────────────────────────────
# Any change breaks cross-image comparability. Treat as version-locked.
TARGET_MAX_SIDE       = 1536
GRAD_LOW_PCT          = 85.0
GRAD_HIGH_PCT         = 97.0
EDGE_MARGIN_PX        = 2
MIN_MASS_FRAC         = 0.001   # FAIL below this
WARN_MASS_FRAC        = 0.03    # WARN below this
R_V_ABSOLUTE_THRESH   = 0.15    # absolute, not percentile (intentional)
N_RADIAL_RINGS        = 20
EPS                   = 1e-9
IMAGE_EXTS            = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}


# ── LOADING ───────────────────────────────────────────────────────────────────

def load_and_resize(path):
    path = os.path.realpath(os.path.abspath(path))
    data = open(path, "rb").read()
    arr  = np.frombuffer(data, dtype=np.uint8)
    img  = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError(f"Cannot decode image: {path}")
    h, w = img.shape[:2]
    scale = TARGET_MAX_SIDE / float(max(h, w))
    if scale != 1.0:
        interp = cv2.INTER_AREA if scale < 1.0 else cv2.INTER_CUBIC
        img = cv2.resize(img, (int(round(w*scale)), int(round(h*scale))), interpolation=interp)
    return img


# ── GRADIENT FIELD + MASK ─────────────────────────────────────────────────────

def gradient_field(img_bgr):
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    gx   = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy   = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    gmag = np.sqrt(gx*gx + gy*gy)
    return gray, gx, gy, gmag

def build_mass_mask(gmag):
    """
    Percentile band mask: pixels between P85 and P97 of gradient magnitude.
    Contrast-invariant except for r_v which intentionally uses absolute threshold.
    """
    h, w = gmag.shape
    inner = gmag[EDGE_MARGIN_PX:h-EDGE_MARGIN_PX, EDGE_MARGIN_PX:w-EDGE_MARGIN_PX].ravel()
    t_lo  = np.percentile(inner, GRAD_LOW_PCT)
    t_hi  = np.percentile(inner, GRAD_HIGH_PCT)
    mask  = (gmag >= t_lo) & (gmag <= t_hi)
    mask[:EDGE_MARGIN_PX, :]  = False
    mask[-EDGE_MARGIN_PX:, :] = False
    mask[:, :EDGE_MARGIN_PX]  = False
    mask[:, -EDGE_MARGIN_PX:] = False
    return mask.astype(np.uint8)

def mask_qa(mask, gmag):
    """
    Returns status: PASS / WARN / FAIL and reasons.
    FAIL = do not interpret any coordinates downstream.
    """
    mass_frac = float(mask.sum() / mask.size)
    status, reasons = "PASS", []

    if mass_frac < MIN_MASS_FRAC:
        return "FAIL", [f"mass_fraction={mass_frac:.4f} below minimum {MIN_MASS_FRAC}"]
    if mass_frac < WARN_MASS_FRAC:
        status = "WARN"
        reasons.append(f"mass_fraction={mass_frac:.4f} in low-confidence band")

    lab = label(mask > 0, connectivity=2)
    n   = int(lab.max())
    if n == 0:
        return "FAIL", ["no connected components in mass mask"]

    counts = np.bincount(lab.ravel())[1:]
    largest_frac = float(counts.max() / max(mask.sum(), 1))

    if n > 10000:
        status = "WARN"
        reasons.append(f"high component count ({n}) — likely texture-driven field")
    if n > 2000 and largest_frac < 0.05:
        status = "WARN"
        reasons.append("island soup — many tiny components, no structural backbone")

    return status, reasons


# ── KERNEL METRICS ────────────────────────────────────────────────────────────

def metric_delta_xy(mask):
    ys, xs = np.nonzero(mask)
    if len(xs) == 0: return 0.0, 0.0
    h, w = mask.shape
    return (float((xs.mean() - (w-1)/2.0) / w),
            float((ys.mean() - (h-1)/2.0) / h))

def metric_r_v(gmag):
    """Absolute threshold — contrast-sensitive by design. Not percentile-based."""
    return float(1.0 - (gmag >= R_V_ABSOLUTE_THRESH).sum() / gmag.size)

def metric_rho_r(mask):
    """Convex hull packing density. Uses hull.volume (= 2D area in scipy)."""
    ys, xs = np.nonzero(mask)
    if len(xs) < 3: return 0.0
    try:
        hull = ConvexHull(np.stack([xs, ys], axis=1).astype(np.float64))
        return float(100.0 * len(xs) / (hull.volume + EPS))
    except Exception:
        return 0.0


# ── G3 CURVATURE TORQUE ───────────────────────────────────────────────────────

def metric_g3(gray):
    """
    Curvature variance and inflection density along smoothed image contours.
    Uses Savitzky-Golay smoothing + signed curvature κ = (x'y'' - y'x'') / |v|^3
    This is the actual G3 computation, not an orientation variance proxy.
    """
    g        = gaussian(gray, sigma=1.0)
    contours = find_contours(g, level=float(g.mean()))
    if not contours:
        return {"k_var": 0.0, "infl_density": 0.0}

    curvs, infl = [], 0
    for c in contours:
        if len(c) < 9: continue
        x, y = c[:,1], c[:,0]
        k = 9 if len(c) >= 9 else (len(c)-1 if (len(c)-1)%2==1 else len(c)-2)
        if k < 3: continue
        xs = savgol_filter(x, k, 2, mode='interp')
        ys = savgol_filter(y, k, 2, mode='interp')
        dx  = np.gradient(xs);  dy  = np.gradient(ys)
        ddx = np.gradient(dx);  ddy = np.gradient(dy)
        kappa = (dx*ddy - dy*ddx) / ((dx*dx + dy*dy)**1.5 + EPS)
        curvs.append(kappa)
        infl += int(np.sum(np.sign(kappa[:-1]) != np.sign(kappa[1:])))

    if not curvs:
        return {"k_var": 0.0, "infl_density": 0.0}
    curvs = np.concatenate(curvs)
    return {
        "k_var":        float(np.var(curvs)),
        "infl_density": float(infl / max(1, curvs.size))
    }


# ── RADIAL COMPLIANCE (RCA-2 APPROXIMATION) ───────────────────────────────────

def _radial_profile(gmag, cx, cy):
    h, w   = gmag.shape
    ys, xs = np.mgrid[0:h, 0:w]
    dist   = np.sqrt((xs-cx)**2 + (ys-cy)**2)
    max_r  = dist.max() + EPS
    bins   = np.linspace(0, max_r, N_RADIAL_RINGS + 1)
    return np.array([
        float(gmag[(dist >= bins[i]) & (dist < bins[i+1])].mean())
        if ((dist >= bins[i]) & (dist < bins[i+1])).any() else 0.0
        for i in range(N_RADIAL_RINGS)
    ])

def _jsd(p, q):
    p = np.array(p, dtype=np.float64) + EPS
    q = np.array(q, dtype=np.float64) + EPS
    p /= p.sum(); q /= q.sum()
    m = 0.5*(p+q)
    kl = lambda a,b: np.sum(a * np.log(a/b))
    return float(0.5*kl(p,m) + 0.5*kl(q,m))

def _compliance(profile):
    x = np.linspace(0, 1, len(profile))
    try:
        popt, _ = curve_fit(lambda t,a: np.exp(-a*t),
                            x, profile/(profile.max()+EPS), p0=[1.0], maxfev=1000)
        alpha = float(popt[0])
    except Exception:
        alpha = 1.0
    ideal = np.exp(-alpha * x); ideal /= ideal.sum() + EPS
    norm  = profile / (profile.sum() + EPS)
    return float(1.0 - _jsd(norm, ideal))

def metric_radial(gmag, mask):
    h, w   = gmag.shape
    fc_x, fc_y = (w-1)/2.0, (h-1)/2.0
    ys, xs = np.nonzero(mask)
    if len(xs) < 10:
        return {"RC_f": 0.0, "RC_s": None, "dRC": None, "dRC_label": "insufficient mass"}

    mc_x, mc_y = float(xs.mean()), float(ys.mean())
    RC_f = _compliance(_radial_profile(gmag, fc_x, fc_y))
    RC_s = _compliance(_radial_profile(gmag, mc_x, mc_y))
    dRC  = RC_s - RC_f

    offset = np.sqrt((mc_x-fc_x)**2 + (mc_y-fc_y)**2) / min(h,w)
    if offset < 0.03:
        label = "dual-center (mass≈frame)"
    elif dRC < -0.06:
        label = "frame-dominant (radial collapse)"
    elif dRC > 0.06:
        label = "mass-dominant"
    else:
        label = "neutral"

    return {"RC_f": round(RC_f,4), "RC_s": round(RC_s,4),
            "dRC": round(dRC,4), "dRC_label": label}


# ── FLAGS ─────────────────────────────────────────────────────────────────────

def compute_flags(dx, dy, r_v, dRC, k_var):
    flags = []
    if abs(dx) < 0.05 and abs(dy) < 0.05:
        flags.append("CENTER_LOCK")
    if dRC is not None and dRC < -0.06:
        flags.append("RADIAL_COLLAPSE")
    if k_var is not None and k_var < 0.5:
        flags.append("LOW_TENSION")
    return flags


# ── MAIN ──────────────────────────────────────────────────────────────────────

def analyze(path):
    try:
        img = load_and_resize(path)
    except Exception as e:
        return {"valid": False, "mask_status": "FAIL", "error": str(e)}

    gray, gx, gy, gmag = gradient_field(img)
    mask = build_mass_mask(gmag)
    status, reasons = mask_qa(mask, gmag)

    if status == "FAIL":
        return {
            "valid": False,
            "mask_status": "FAIL",
            "mask_reasons": reasons,
            "error": "Measurement failed — " + "; ".join(reasons)
        }

    dx, dy   = metric_delta_xy(mask)
    r_v      = metric_r_v(gmag)
    rho_r    = metric_rho_r(mask)
    g3       = metric_g3(gray)
    radial   = metric_radial(gmag, mask)
    dRC      = radial.get("dRC")
    flags    = compute_flags(dx, dy, r_v, dRC, g3.get("k_var"))

    return {
        "valid":         True,
        "mask_status":   status,
        "mask_reasons":  reasons,
        "delta_x":       round(dx, 4),
        "delta_y":       round(dy, 4),
        "r_v":           round(r_v, 4),
        "rho_r":         round(rho_r, 2),
        "dRC":           dRC,
        "dRC_label":     radial.get("dRC_label"),
        "RC_f":          radial.get("RC_f"),
        "RC_s":          radial.get("RC_s"),
        "k_var":         round(g3["k_var"], 4),
        "infl_density":  round(g3["infl_density"], 6),
        "mass_fraction": round(float(mask.sum() / mask.size), 4),
        "gradient_floor_85": round(float(np.percentile(gmag.ravel(), 85)), 4),
        "flags":         flags
    }

def main(path):
    if os.path.isdir(path):
        files = [f for f in glob(os.path.join(path, "*.*"))
                 if os.path.splitext(f.lower())[1] in IMAGE_EXTS]
        out   = os.path.join(path, "metrics.jsonl")
        if os.path.exists(out):
            print(f"Warning: {out} already exists and will be overwritten.", file=sys.stderr)
        with open(out, "w") as fh:
            for f in sorted(files):
                r = analyze(f)
                fh.write(json.dumps({"file": f, **r}) + "\n")
        print(f"Batch complete: {out}")
    else:
        print(json.dumps(analyze(path), indent=2))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/vtl_probe.py <image_or_folder>")
        sys.exit(1)
    main(sys.argv[1])
```

### scripts/vtl_regen.py

```python
import sys
import os
import ast
import json
import math
import argparse
from pathlib import Path

# Allowed AST node types for trigger expressions
_ALLOWED_NODES = (
    ast.Expression, ast.BoolOp, ast.And, ast.Or, ast.UnaryOp, ast.Not,
    ast.Compare, ast.BinOp, ast.Add, ast.Sub, ast.Mult, ast.Div,
    ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Eq, ast.NotEq,
    ast.Call, ast.Name, ast.Constant, ast.NameConstant, ast.Num,
)
_ALLOWED_FUNCS = {"abs", "min", "max"}

def _check_node(node):
    if not isinstance(node, _ALLOWED_NODES):
        raise ValueError(f"Disallowed expression node: {type(node).__name__}")
    if isinstance(node, ast.Call):
        if not (isinstance(node.func, ast.Name) and node.func.id in _ALLOWED_FUNCS):
            raise ValueError(f"Disallowed function in trigger: {ast.dump(node.func)}")
    if isinstance(node, ast.Name) and node.id.startswith("__"):
        raise ValueError(f"Disallowed name in trigger: {node.id}")
    for child in ast.iter_child_nodes(node):
        _check_node(child)

def safe_eval(expr: str, ctx: dict) -> bool:
    # AST-based expression evaluator for triggers like:
    # "abs(delta_x) < 0.04 and abs(delta_y) < 0.04"
    # Validates node types before evaluation — no bytecode inspection.
    tree = ast.parse(expr, mode="eval")
    _check_node(tree)
    allowed_names = {
        "abs": abs, "min": min, "max": max,
        **{k: v for k, v in ctx.items() if isinstance(v, (int, float))}
    }
    return bool(eval(compile(tree, "<trigger>", "eval"), {"__builtins__": {}}, allowed_names))

def load_latest_metrics(metrics_path: Path) -> dict:
    # Accept JSON (single object) or JSONL (take last non-empty line)
    txt = metrics_path.read_text(encoding="utf-8").strip()
    if not txt:
        raise ValueError("Empty metrics file")
    if txt.lstrip().startswith("{") and txt.rstrip().endswith("}"):
        return json.loads(txt)
    # JSONL
    last = None
    for line in txt.splitlines():
        line = line.strip()
        if not line:
            continue
        last = json.loads(line)
    if last is None:
        raise ValueError("No JSON objects found in JSONL")
    # If JSONL includes {"file": ..., ...}, strip the "file" wrapper from context use
    return last

def load_operators(op_path: Path) -> dict:
    # Minimal YAML loader without requiring PyYAML in every environment.
    # The operators.yaml is simple enough that JSON is also accepted.
    data = None
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(op_path.read_text(encoding="utf-8"))
    except Exception:
        # Fallback: try JSON
        data = json.loads(op_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or "operators" not in data:
        raise ValueError("operators.yaml missing required 'operators' list")
    return data

def apply_patch(base_prompt: str, patch_lines: list[str]) -> str:
    # Append patch lines as constraints. Keep semantic content intact.
    # Avoid "AI voice" markers; just add directives.
    patch = " ".join([ln.strip() for ln in patch_lines if ln.strip()])
    if not patch:
        return base_prompt.strip()
    if base_prompt.strip().endswith((".", "!", "?")):
        return f"{base_prompt.strip()} {patch}"
    return f"{base_prompt.strip()}. {patch}"

def recommend(base_prompt: str, metrics: dict, ops: dict, max_alts: int = 2) -> dict:
    # Flatten metrics context
    ctx = metrics.copy()
    if "file" in ctx and isinstance(ctx["file"], str):
        # keep "file" but don't rely on it for triggers
        pass

    ordered = ops.get("selection_rules", {}).get("ordered_priority", [])
    operators = {op["id"]: op for op in ops.get("operators", []) if isinstance(op, dict) and "id" in op}

    applicable = []
    # Deterministic scan in priority order first, then remainder
    scan_order = []
    for oid in ordered:
        if oid in operators:
            scan_order.append(operators[oid])
    for op in ops.get("operators", []):
        if isinstance(op, dict) and op.get("id") in operators and op not in scan_order:
            scan_order.append(op)

    for op in scan_order:
        triggers = op.get("triggers", [])
        ok = True
        for trig in triggers:
            try:
                if not safe_eval(trig, ctx):
                    ok = False
                    break
            except Exception:
                ok = False
                break
        if ok:
            applicable.append(op)

    chosen = applicable[0] if applicable else None
    alts = applicable[1:1+max_alts] if applicable else []

    variants = []
    if chosen:
        variants.append({
            "id": chosen["id"],
            "label": chosen.get("label", chosen["id"]),
            "prompt": apply_patch(base_prompt, chosen.get("patch", [])),
        })
    for op in alts:
        variants.append({
            "id": op["id"],
            "label": op.get("label", op["id"]),
            "prompt": apply_patch(base_prompt, op.get("patch", [])),
        })

    # Always include baseline first
    out = {
        "baseline": {
            "id": "baseline",
            "label": "Baseline",
            "prompt": base_prompt.strip()
        },
        "variants": variants,
        "selected": variants[0] if variants else None,
        "inputs": {
            "metrics_source": metrics.get("file", None),
        }
    }
    return out

def main():
    ap = argparse.ArgumentParser(description="VTL-Probe (Lite) regeneration recommender: emits prompt variants based on probe metrics.")
    ap.add_argument("--prompt", required=True, help="Original semantic prompt. This tool appends geometric constraints; it does not rewrite the subject.")
    ap.add_argument("--metrics", required=True, help="Path to metrics JSON or JSONL (typically output of vtl_probe.py).")
    ap.add_argument("--operators", default=str(Path(__file__).resolve().parents[1] / "operators.yaml"), help="Path to operators.yaml")
    ap.add_argument("--out", default="prompts.json", help="Output prompts JSON file.")
    ap.add_argument("--max-alts", type=int, default=2, help="Max alternative operator variants to emit (in addition to selected).")
    args = ap.parse_args()

    metrics_path = Path(args.metrics)
    ops_path = Path(args.operators)

    metrics = load_latest_metrics(metrics_path)
    ops = load_operators(ops_path)

    rec = recommend(args.prompt, metrics, ops, max_alts=args.max_alts)

    out_path = Path(args.out)
    out_path.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(str(out_path))

if __name__ == "__main__":
    main()
```

