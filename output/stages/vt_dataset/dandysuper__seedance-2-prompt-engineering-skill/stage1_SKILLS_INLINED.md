# Seedance 2.0 JiMeng Skill (OpenClaw / ClawHub)

## Purpose
Create high-control English prompts for **Seedance 2.0** and **Seedance 2.0 Fast** using multimodal references (image/video/audio/text).

This skill is for:
- Prompt design from rough idea to production-ready prompt
- Mode choice: **First/Last Frame** vs **All-Reference**
- `@asset` mapping (what each image/video/audio controls)
- 4-15s duration planning and timeline beats
- Video extension / continuation prompts
- Character replacement and directed editing prompts
- Camera-language replication from reference videos

---

## Core Rules

1. Always declare mode first.
2. Always include an explicit **Assets Mapping** section.
3. Use timecoded beats with one major action per segment.
4. Keep prompts concise and controllable (avoid vague poetic-only wording).
5. Add negative constraints when user needs clean output.

---

## Platform Limits (Seedance 2.0)

- Mixed inputs total (image+video+audio): **max 12 files**
- Images: jpeg/png/webp/bmp/tiff/gif, **max 9**, each < 30MB
- Videos: mp4/mov, **max 3**, total duration 2-15s, total < 50MB
- Audio: mp3/wav, **max 3**, total <= 15s, total < 15MB
- Generation duration: **4-15s**
- Realistic human face references may be blocked by platform compliance

---

## Output Format (use by default)

1. **Mode**
2. **Assets Mapping**
3. **Final Prompt**
4. **Negative Constraints**
5. **Generation Settings**

Example skeleton:

```text
Mode: All-Reference
Assets Mapping:
- @image1: first frame / identity anchor
- @video1: camera language + motion rhythm
- @audio1: optional soundtrack pacing

Final Prompt:
[ratio], [duration], [style].
0-3s: [action + camera].
3-7s: [action + transition].
7-10s: [reveal/climax + end frame].
Preserve identity and scene continuity. Use physically plausible motion and coherent lighting.

Negative Constraints:
no watermark, no logo, no subtitles, no on-screen text.

Generation Settings:
Duration: 10s
Aspect Ratio: 9:16
```

---

## Special Cases

### A) Extend Video
Explicitly write: `Extend @video1 by Xs`.
Use generation duration equal to the **newly added segment**, not the full final length.

### B) Replace Character
Bind base motion/camera to `@video1`, bind replacement identity to `@image1`, and request strict choreography/timing preservation.

### C) Beat Sync
Use `@video`/`@audio` rhythm references and lock beats by time range.

---

## Files in this skill

- `SKILL.md` — main skill behavior
- `SKILL.sh` — quick local test helper
- `scripts/setup_seedance_prompt_workspace.sh` — scaffold helper files
- `references/recipes.md` — ready-to-use prompt recipes
- `references/modes-and-recipes.md` — mode and control notes

## [Additional Markdown]

### references/modes-and-recipes.md

# Modes and Interaction Notes (JiMeng Seedance 2.0)

## Mode Selection

### 1) First/Last Frame Mode
Use when user provides only first-frame image (or first+last frame) plus text prompt.

Recommended phrasing:
- `Use @image1 as first frame.`
- `End near @image2 composition.`

### 2) All-Reference Mode
Use for multimodal control with images/videos/audio/text.

Recommended phrasing:
- `@image1 for character design consistency`
- `@video1 for camera language and transition rhythm`
- `@audio1 for pacing and atmosphere`

## @Asset Invocation Pattern

Always map assets before prompt body to reduce mistakes:

```text
Assets Mapping:
- @image1 = first frame
- @image2 = environment style
- @video1 = motion + camera reference
- @audio1 = music rhythm
```

## Control Strengths to Exploit

Seedance 2.0 is strong at:
- Motion/camera replication from reference video
- Character and style consistency via image references
- Smooth extension/continuation of existing clips
- Directed editing of existing videos (replace/add/remove elements)
- Music-beat synchronization and emotional timing

## Common Pitfalls

- Overloading too many files without explicit roles
- Missing continuity instruction for identity/wardrobe/props
- Confusing full target duration vs extension length
- Asking for realistic face references that policy may block

## Quick Validation Checklist

- [ ] File counts and size limits respected
- [ ] Total mixed files <= 12
- [ ] Duration between 4 and 15 seconds
- [ ] Every reference has explicit `@asset` role
- [ ] Prompt has clear timeline beats
- [ ] Negative constraints included when required

### references/recipes.md

# Seedance 2.0 Prompt Recipes

## A) Cinematic Adventure (10s)

```text
Mode: All-Reference
Assets Mapping:
- @image1: first frame and hero appearance
- @video1: camera rhythm
- @audio1: atmosphere pacing

Final Prompt:
9:16 vertical, 10s fantasy adventure cinematic, cel-shading blended with watercolor, cool blue-green palette with warm highlights.
0-3s: hero wakes in a dim ancient chamber; faint glowing runes pulse on wet stone walls; slow dolly out.
3-7s: hero walks to giant rune door and touches circular mechanism; energy ripples activate runes in sequence; heavy door opens into bright light; follow shot.
7-10s: reveal vast world from cliff edge with floating islands and distant glowing ruins; crane up + pullback for scale.
Audio: water-drop echoes and low temple resonance at start; layered activation tones at rune trigger; deep rumble on door opening; orchestral swell on world reveal; wind ambience to end.
Visual control: coherent lighting, physically plausible movement, stable identity.

Negative Constraints:
no watermark, no logo, no subtitles, no on-screen text.
```

## B) Extend Existing Video

```text
Mode: All-Reference
Assets Mapping:
- @video1: source clip to continue
- @image1: style/detail anchor

Final Prompt:
Extend @video1 by 5s. Keep continuity of character identity, outfit, camera direction, and lighting.
0-2s (new segment): continue current motion seamlessly without jump cut.
2-5s (new segment): introduce one escalation action and resolve naturally.
Camera: same lens feel and movement language as @video1.
Audio: continue ambience; add subtle transition swell only at climax.

Negative Constraints:
no watermark, no logo.
```

## C) Replace Character in Existing Video

```text
Mode: All-Reference
Assets Mapping:
- @video1: base choreography and camera
- @image1: replacement character identity

Final Prompt:
Replace the main performer in @video1 with the character from @image1.
Preserve original choreography, timing, transitions, and camera path.
Keep scene composition and lighting style; maintain clean edge blending and stable identity in all frames.

Negative Constraints:
no watermark, no logo, no text.
```

## D) Music Beat-Sync Montage

```text
Mode: All-Reference
Assets Mapping:
- @image1 @image2 @image3 @image4: visual set
- @video1: beat structure and cut rhythm
- @audio1: soundtrack timing reference

Final Prompt:
Create a 12s montage synced to @audio1 beat accents, using @video1 rhythm style.
0-4s: introduce subjects with quick punch-in cuts on beat.
4-8s: alternate medium and close shots with kinetic transitions.
8-12s: crescendo sequence with strongest visual motif, then clean landing frame.
Maintain consistent color grade and dynamic but readable composition.

Negative Constraints:
no watermark, no logo.
```


## [Inlined Source Files]

### SKILL.sh

```shell
#!/usr/bin/env bash
# Seedance 2.0 JiMeng — prompt helper test runner
# Usage:
#   ./SKILL.sh "your request"
# Example:
#   ./SKILL.sh "10s 9:16 fantasy reveal with @image1 and @video1"

set -euo pipefail

REQ="${1:-10s 9:16 cinematic prompt using @image1 as first frame and @video1 as camera reference}"

echo "Seedance 2.0 Prompt Helper"
echo "Request: $REQ"
echo ""
echo "Template output:"
cat <<'EOF'
Mode: All-Reference
Assets Mapping:
- @image1: first frame / character identity anchor
- @video1: camera language + motion rhythm
- @audio1: optional rhythm reference

Final Prompt:
9:16, 10s, cinematic, physically plausible motion.
0-3s: setup shot + subject intro.
3-7s: core action + controlled camera movement.
7-10s: climax/reveal + clean landing frame.

Negative Constraints:
no watermark, no logo, no subtitles, no on-screen text.
EOF
```

### _meta.json

```json
{
  "owner": "dandysuper",
  "slug": "seedance-2-prompt-engineering-skill",
  "displayName": "Seedance 2.0 prompt-engineering skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771084180913,
    "commit": "https://github.com/openclaw/skills/commit/7f938409fd8942eefaec3d7b11d2f0a8445842f2"
  },
  "history": []
}
```

### scripts/setup_seedance_prompt_workspace.sh

```shell
#!/usr/bin/env bash
# Seedance 2.0 JiMeng — local workspace scaffold
# Usage:
#   bash scripts/setup_seedance_prompt_workspace.sh [dir]

set -euo pipefail

OUT_DIR="${1:-seedance2-workspace}"
mkdir -p "$OUT_DIR"/{prompts,assets,outputs}

cat > "$OUT_DIR/README.txt" <<'EOF'
Seedance prompt workspace

folders:
- prompts/ : saved prompt drafts
- assets/  : reference media names for @asset mapping
- outputs/ : generated results notes
EOF

echo "Created: $OUT_DIR"
```

