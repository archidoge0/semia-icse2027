---
name: jk-archivist-tiktok-skill
description: Generate deterministic 6-slide portrait PNG slideshow assets plus caption text for TikTok-style posting workflows, including reusable templates and a strict validation pipeline.
homepage: https://github.com/J-a-m-e-s-o-n/jk-archivist-tiktok-skill
metadata: {"openclaw":{"emoji":"🎬","requires":{"bins":["node","python3"]}}}
---

# JK Archivist TikTok Skill

Generate deterministic, text-driven 6-slide portrait slideshow assets for TikTok-style content.

## What This Skill Is For

Use this skill when you want:

- Repeatable 6-slide visual posts without external image generation
- Consistent dimensions and readable layout for short-form platforms
- A simple contract: input slide copy -> validated PNG outputs + caption text
- A base that can later plug into draft upload workflows (for example via Postiz)

Typical use cases:

- Brand or creator intro slides
- Educational mini explainers
- Product update snapshots
- Story-driven announcement sequences

## Quick Start

1. Install dependencies:
   - `python3 -m pip install -r requirements.txt`
2. Optional font override:
   - `export TIKTOK_FONT_PATH=/absolute/path/to/font.ttf`
3. Run:
   - `node scripts/tiktok-intro-draft.mjs`

Custom input modes:

- Use your own 6-slide copy file:
  - `node scripts/tiktok-intro-draft.mjs --spec /absolute/path/to/spec.json`
- Ask the agent to generate copy from a topic:
  - `node scripts/tiktok-intro-draft.mjs --topic "your topic"`
- Optional Postiz draft upload:
  - `node scripts/tiktok-intro-draft.mjs --postiz`

Advanced modes:

- `--template intro|educational|product-update|announcement`
- `--style default|high-contrast|clean|midnight`
- `--audience beginner|operator|expert`
- `--cta-pack follow-focused|link-focused|engagement-focused`
- `--hashtag-policy tcg-default|general`
- `--locale en|es|fr`
- `--ab-test caption-cta|style|template`
- `--dry-run` (write spec/review only, skip render/upload)
- `--postiz-only` (reuse existing rendered slides, upload only)
- `--no-upload` (force local-only even with `--postiz`)
- `--resume-upload` (resume partially uploaded runs)
- `--max-retries <n>`
- `--timeout-ms <n>`
- `--verbose`

Template options:

- `intro`
- `educational`
- `product-update`
- `announcement`

Style options:

- `default`
- `high-contrast`
- `clean`
- `midnight`

Audience options:

- `beginner`
- `operator`
- `expert`

CTA pack options:

- `follow-focused`
- `link-focused`
- `engagement-focused`

Hashtag policy options:

- `tcg-default`
- `general`

## Core Output Contract

- Exactly 6 slides
- 1024x1536 portrait
- PNG output format
- Large readable text with safe margins

Expected layout:

```text
outbox/tiktok/intro/YYYY-MM-DD/
  _slide_spec.json
  _render_metadata.json
  slides/slide_01.png ... slide_06.png
  caption.txt
  review/review.md
  review/contact_sheet.png
  run_log.json
  upload_state.json (optional)
  postiz_response.json (optional)
```

## What Can Be Customized

- Slide text (any 6-line narrative)
- Font via `TIKTOK_FONT_PATH`
- Caption behavior via template + CTA + hashtags
- Audience mode and localization
- A/B variant strategy
- Optional Postiz upload controls

To customize for your use case, change:

- The `slides` array content (via `--spec` JSON or topic mode)
- The caption template in `src/node/write-caption.mjs`
- Hashtag/CTA policy in `src/node/hashtags` and `src/node/cta`
- Audience adaptation in `src/node/audience`
- Optional Postiz env vars if enabling `--postiz`

Spec format:

```json
{
  "slides": [
    "Slide line 1",
    "Slide line 2",
    "Slide line 3",
    "Slide line 4",
    "Slide line 5",
    "Slide line 6"
  ],
  "caption": "Optional caption override",
  "template": "intro",
  "audience": "operator",
  "ctaPack": "follow-focused",
  "hashtagPolicy": "tcg-default",
  "hashtagOverrides": ["#customtag"],
  "locale": "en",
  "ab_test": {
    "strategy": "caption-cta"
  },
  "style": {
    "preset": "default"
  }
}
```

### Customization Matrix

| Need | Option |
|---|---|
| Use your own exact slide copy | `--spec /path/spec.json` |
| Generate deterministic copy from a topic | `--topic "your topic"` |
| Use a built-in narrative structure | `--template educational` (or others) |
| Change visual style | `--style high-contrast` |
| Adjust reading complexity for target viewers | `--audience beginner|operator|expert` |
| Change CTA behavior | `--cta-pack ...` |
| Apply hashtag policy | `--hashtag-policy ...` |
| Add custom hashtags | `--hashtag #customtag` (repeatable) |
| Localize CTA text | `--locale es` |
| Generate multiple candidates | `--ab-test caption-cta|style|template` |
| Keep local-only output | run without `--postiz` or add `--no-upload` |
| Upload optional draft via Postiz | `--postiz` with required env vars |
| Resume partial uploads | `--postiz --resume-upload` |
| Tune network/upload behavior | `--max-retries N --timeout-ms N` |
| Validate pipeline without rendering/upload | `--dry-run` |

## Preset: JK Archivist Intro (Exact Contract)

### Objective

Generate a deterministic 6-slide TikTok intro slideshow (PNG) + caption and (optionally) upload as a TikTok draft/private post using Postiz. Human publishes manually after selecting trending sound.

### Draft/Private Upload Rules (Optional)

- `privacy_level = SELF_ONLY`
- `content_posting_method = UPLOAD`

### Slide Copy (Exact)

1. The trading card market runs on messy data.
2. Prices fragment. Condition drifts. Signals lie.
3. Collectors make real decisions on incomplete info.
4. JK Index = market intelligence for TCGs.
5. Truth first. No guessing. Built in public.
6. Alpha today. Compounding weekly. Brick by brick. 👑🧱

### Caption Template (Exact)

TCG prices look certain — until you zoom in.
JK Index is building the truth layer: clean IDs, real comps, market signals.
Follow if you want collector-first market intelligence. 👑🧱

#pokemon #tcg #cardcollecting #marketdata #startup

## Safety / Never Do

- No token mentions
- No `$`
- No buy/sell language
- No predictions
- No copyrighted character art
- No unverified superlatives (e.g., "guaranteed", "most accurate")

## Required/Optional Environment Variables

Required for optional upload mode:

- `POSTIZ_API_KEY`
- `POSTIZ_TIKTOK_INTEGRATION_ID`

Optional:

- `POSTIZ_BASE_URL` (defaults to `https://api.postiz.com/public/v1`)
- `TIKTOK_FONT_PATH` (absolute `.ttf` path)

## References

- `references/setup.md`
- `references/spec-schema.md`
- `references/renderer-spec.md`
- `references/outputs-and-validation.md`
- `references/troubleshooting.md`
- `references/publish-checklist.md`
- `examples/sample-slide-spec.json`

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.1.0] - 2026-02-16

- Added spec-driven packager workflow with precedence rules (`--spec`, `--topic`, `--template`).
- Added style presets and template modes for broader reuse.
- Added preflight safety checks and review artifacts (`review.md`, `contact_sheet.png`).
- Added optional Postiz hardening (timeouts, retries, idempotency, normalized responses).
- Added bundle validation/pack scripts and publish checklist docs.

## [0.2.0] - 2026-02-16

- Added ClawHub publish bundle under `skills/jk-archivist-tiktok-skill`.
- Added OpenClaw-compliant `SKILL.md` frontmatter and deep references.
- Included standalone runtime scripts/src/tests for deterministic validation.

### CONTRIBUTING.md

# Contributing

- Keep behavior deterministic.
- Do not modify contract copy without updating tests and docs.
- Run `npm test` before opening PRs.
- Do not commit secrets or generated `outbox/` artifacts.

### README.md

# jk-archivist-tiktok-skill (ClawHub bundle)

## What this skill does

Creates deterministic TikTok slideshow assets:

- 6 PNG slides (`1024x1536`)
- custom or template-driven slide copy
- caption generation (default contract, overridable via spec)
- output verification for slide names and dimensions
- preflight policy checks
- review artifacts (`review.md` + contact sheet)
- optional Postiz draft upload

## Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

## Run

Default preset mode:

```bash
node scripts/tiktok-intro-draft.mjs
```

## Input modes

Use custom 6-slide copy from JSON spec:

```bash
node scripts/tiktok-intro-draft.mjs --spec /absolute/path/to/spec.json
```

Generate deterministic slide copy from a topic:

```bash
node scripts/tiktok-intro-draft.mjs --topic "your topic"
```

Use built-in narrative template:

```bash
node scripts/tiktok-intro-draft.mjs --template educational
```

Choose visual style:

```bash
node scripts/tiktok-intro-draft.mjs --style high-contrast
```

Tune for audience and caption behavior:

```bash
node scripts/tiktok-intro-draft.mjs --audience beginner --cta-pack engagement-focused --hashtag-policy general
```

Localize caption CTA text:

```bash
node scripts/tiktok-intro-draft.mjs --locale es
```

Generate A/B variants:

```bash
node scripts/tiktok-intro-draft.mjs --ab-test caption-cta
```

Template options:

- `intro`
- `educational`
- `product-update`
- `announcement`

Style options:

- `default`
- `high-contrast`
- `clean`
- `midnight`

### CLI precedence

Input resolution order is:

1. `--spec`
2. `--topic`
3. `--template`
4. bundled preset copy

Other run modes:

- `--dry-run` (write spec/review metadata only; skip render/upload)
- `--postiz-only` (reuse existing rendered slides; upload path only)
- `--no-upload` (force local-only run even when `--postiz` is present)
- `--resume-upload` (resume from `upload_state.json` if present)
- `--max-retries <n>` (default `3`)
- `--timeout-ms <n>` (default `15000`)
- `--verbose` (print verbose run events)

Audience options:

- `beginner`
- `operator` (default)
- `expert`

CTA pack options:

- `follow-focused`
- `link-focused`
- `engagement-focused`

Hashtag policy options:

- `tcg-default`
- `general`

## Optional Postiz upload

Enable optional draft upload:

```bash
node scripts/tiktok-intro-draft.mjs --postiz
```

Required env vars:

- `POSTIZ_API_KEY`
- `POSTIZ_TIKTOK_INTEGRATION_ID`

Optional env vars:

- `POSTIZ_BASE_URL` (default: `https://api.postiz.com/public/v1`)
- `TIKTOK_FONT_PATH` (absolute `.ttf` path)

## Output

```text
outbox/tiktok/intro/YYYY-MM-DD/
  _slide_spec.json
  _render_metadata.json
  caption.txt
  slides/slide_01.png ... slide_06.png
  review/review.md
  review/contact_sheet.png
  run_log.json
  upload_state.json (optional, resume support)
  postiz_response.json (optional, when --postiz succeeds)
```

## Validation

```bash
npm test
python3 scripts/verify_slides.py --dir outbox/tiktok/intro/YYYY-MM-DD/slides
```

## Publish Checklist

- `SKILL.md` includes YAML frontmatter with `name` + `description`
- no secrets committed (`.env`, API keys)
- `node scripts/tiktok-intro-draft.mjs` succeeds
- `npm test` succeeds
- `npm run validate:bundle` succeeds

Bundle utility commands (recommended before ClawHub upload):

```bash
npm run validate:bundle
npm run pack
npm run release -- --version 1.2.0
```

This writes:

- `dist/jk-archivist-tiktok-skill.zip`

## Spec example

```json
{
  "slides": [
    "Slide line 1",
    "Slide line 2",
    "Slide line 3",
    "Slide line 4",
    "Slide line 5",
    "Slide line 6"
  ],
  "caption": "Optional custom caption",
  "template": "intro",
  "audience": "operator",
  "ctaPack": "follow-focused",
  "hashtagPolicy": "tcg-default",
  "hashtagOverrides": ["#customtag"],
  "locale": "en",
  "ab_test": {
    "strategy": "caption-cta"
  },
  "style": {
    "preset": "default"
  }
}
```

## Recipe examples

Educational carousel:

```bash
node scripts/tiktok-intro-draft.mjs --template educational --topic "grading cards" --audience beginner --style clean
```

Product launch teaser:

```bash
node scripts/tiktok-intro-draft.mjs --template product-update --topic "new scan matcher" --cta-pack link-focused --style high-contrast
```

Announcement with A/B caption testing:

```bash
node scripts/tiktok-intro-draft.mjs --template announcement --topic "beta waitlist open" --ab-test caption-cta
```

See also:

- `SKILL.md`
- `references/spec-schema.md`
- `references/setup.md`
- `references/outputs-and-validation.md`
- `references/troubleshooting.md`
- `references/publish-checklist.md`

### docs/ARCHITECTURE.md

# Architecture

The skill bundle uses a hybrid runtime layout:

- `scripts/` provides stable command entrypoints.
- `src/node/` contains orchestration and contract assembly logic.
- `src/python/` contains deterministic rendering and slide verification.

## Flow

1. Run `node scripts/tiktok-intro-draft.mjs`.
2. Node writes `_slide_spec.json` and invokes `python3 scripts/render_slides_pillow.py`.
3. Python renders six deterministic PNG slides.
4. Node writes `caption.txt`.
5. Node invokes `python3 scripts/verify_slides.py` to validate outputs.

### references/outputs-and-validation.md

# Outputs and Validation

## Output Layout

```text
outbox/tiktok/intro/YYYY-MM-DD/
  _slide_spec.json
  slides/slide_01.png ... slide_06.png
  caption.txt
  review/review.md
  review/contact_sheet.png
  postiz_response.json (optional, when --postiz is used)
```

## Verifier

Run:

```bash
python3 scripts/verify_slides.py --dir outbox/tiktok/intro/YYYY-MM-DD/slides
```

Checks:

- exact filenames `slide_01.png` ... `slide_06.png`
- each image is `1024x1536`

## Local Test Suite

```bash
npm test
```

- Node tests validate caption + slide contract constants
- Python tests validate spec loader and verification constants

## Dry-run behavior

`--dry-run` writes spec and review metadata, then skips render/upload steps.

### references/publish-checklist.md

# Publish Checklist

## Before packaging

- Run: `npm test`
- Run: `npm run validate:bundle`
- Confirm `SKILL.md` frontmatter is present and valid.
- Confirm no secrets in files.

## Build upload zip

`npm run pack`

Output:

- `dist/jk-archivist-tiktok-skill.zip`

## One-command release prep

```bash
npm run release -- --version 1.2.0
```

This updates local version fields, runs tests, validates bundle, and generates zip output.

## ClawHub validation pitfalls

- Remove runtime artifacts (`*.pyc`, `__pycache__`, `outbox/` files)
- Keep only text/source files in upload bundle
- Rebuild zip from tracked files after each validation error

### references/renderer-spec.md

# Renderer Spec

## Inputs

- `--spec`: JSON file with `{ "slides": [6 strings] }`
- `--out`: output directory for PNG slides
- `--font`: absolute `.ttf` path

## Render Contract

- Exactly 6 slides
- Canvas: `1024x1536` portrait
- PNG outputs named `slide_01.png` through `slide_06.png`
- Deterministic background and text layout
- Safe margins:
  - left/right: `90px`
  - top: `180px`
  - bottom reserved: `260px`

## Text Rules

- Word wrapping uses measured text widths (`textbbox`)
- Font scales down within bounded range to fit safe box
- White text with soft shadow for readability

## Failure Modes

- Missing Pillow dependency
- Invalid/missing spec JSON
- Slide count not equal to 6
- Missing or invalid font path

### references/setup.md

# Setup

## Requirements

- Node.js 20+
- Python 3.10+
- Pillow dependency

Install Python dependency:

```bash
python3 -m pip install -r requirements.txt
```

Optional env:

- `TIKTOK_FONT_PATH`: absolute `.ttf` font path
- `POSTIZ_BASE_URL`, `POSTIZ_API_KEY`, `POSTIZ_TIKTOK_INTEGRATION_ID` (reserved for future upload phases)

## Core command

```bash
node scripts/tiktok-intro-draft.mjs
```

Run from the skill directory root so `scripts/` can resolve local paths.

## Custom slide modes

Use your own spec:

```bash
node scripts/tiktok-intro-draft.mjs --spec /absolute/path/to/spec.json
```

Generate copy from a topic (deterministic template):

```bash
node scripts/tiktok-intro-draft.mjs --topic "your topic"
```

Choose template/style:

```bash
node scripts/tiktok-intro-draft.mjs --template educational --style clean
```

Audience and caption controls:

```bash
node scripts/tiktok-intro-draft.mjs --audience expert --cta-pack engagement-focused --hashtag-policy general
```

A/B test candidates:

```bash
node scripts/tiktok-intro-draft.mjs --ab-test caption-cta
```

Dry-run / verbose:

```bash
node scripts/tiktok-intro-draft.mjs --dry-run --verbose
```

## Optional Postiz mode

Set:

- `POSTIZ_API_KEY`
- `POSTIZ_TIKTOK_INTEGRATION_ID`
- `POSTIZ_BASE_URL` (optional, defaults to public v1)

Then run:

```bash
node scripts/tiktok-intro-draft.mjs --postiz
```

Resume partial uploads (if prior run failed mid-way):

```bash
node scripts/tiktok-intro-draft.mjs --postiz --resume-upload
```

### references/spec-schema.md

# Spec Schema

`--spec` accepts a JSON object:

```json
{
  "slides": ["line1", "line2", "line3", "line4", "line5", "line6"],
  "caption": "Optional caption override",
  "template": "intro",
  "audience": "operator",
  "ctaPack": "follow-focused",
  "hashtagPolicy": "tcg-default",
  "hashtagOverrides": ["#customtag"],
  "locale": "en",
  "ab_test": { "strategy": "caption-cta" },
  "style": {
    "preset": "default"
  }
}
```

## Fields

- `slides` (required): exactly 6 non-empty strings.
- `caption` (optional): overrides default caption output.
- `template` (optional): metadata label for source tracking.
- `audience` (optional): `beginner|operator|expert`.
- `ctaPack` (optional): `follow-focused|link-focused|engagement-focused`.
- `hashtagPolicy` (optional): `tcg-default|general`.
- `hashtagOverrides` (optional): additional hashtags.
- `locale` (optional): `en|es|fr` (currently used for CTA localization).
- `ab_test.strategy` (optional): `caption-cta|style|template`.
- `style.preset` (optional): one of:
  - `default`
  - `high-contrast`
  - `clean`
  - `midnight`

## CLI precedence

1. `--spec` (highest)
2. `--topic`
3. `--template`
4. default JK preset

## Runtime flags (non-spec)

- `--dry-run`
- `--postiz-only`
- `--no-upload`
- `--resume-upload`
- `--max-retries <n>`
- `--timeout-ms <n>`

### references/troubleshooting.md

# Troubleshooting

## `Missing dependency: Pillow`

Install:

```bash
python3 -m pip install -r requirements.txt
```

## `No usable font found`

Set:

```bash
export TIKTOK_FONT_PATH=/absolute/path/to/font.ttf
```

## `Spec must contain exactly 6 slides`

Validate your JSON shape:

```json
{
  "slides": ["...", "...", "...", "...", "...", "..."]
}
```

## `Expected slide missing after render`

- Re-run renderer command directly
- Check write permissions under `outbox/`
- Confirm `python3` is available on PATH

## Verification failures

If filenames or dimensions mismatch, delete stale outputs and regenerate:

```bash
rm -rf outbox/_tmp_slides
python3 scripts/render_slides_pillow.py --spec examples/sample-slide-spec.json --out outbox/_tmp_slides --font /absolute/path/to/font.ttf
python3 scripts/verify_slides.py --dir outbox/_tmp_slides
```

## Postiz errors

### `Missing required environment variable: POSTIZ_API_KEY`

Set required vars before using `--postiz`:

```bash
export POSTIZ_API_KEY=...
export POSTIZ_TIKTOK_INTEGRATION_ID=...
```

### `Postiz upload failed (...)`

- Check API key validity
- Confirm `POSTIZ_BASE_URL` if using non-default endpoint
- Retry with network stable connection

### `Postiz draft creation failed (...)`

- Ensure integration ID is correct for TikTok
- Ensure upload step returned media references
- Retry with `--no-upload` or without `--postiz` to isolate render pipeline

### tools/postiz.tool.md

# Postiz Tool Notes

## Required Environment Variables

- `POSTIZ_BASE_URL` (default: `https://api.postiz.com/public/v1`)
- `POSTIZ_API_KEY`
- `POSTIZ_TIKTOK_INTEGRATION_ID`

## Endpoints Used

- `POST /upload`
- `POST /posts`

## TikTok Settings Required

- `privacy_level = SELF_ONLY`
- `content_posting_method = UPLOAD`

## Security

Never hardcode API tokens or integration IDs in source files.

### tools/tiktok_render.tool.md

# TikTok Render Tool Notes

## Slide Spec Requirements

- Exactly 6 slides
- Dimensions: `1024x1536` (portrait)
- Format: PNG
- Large, readable typography
- Keep text inside safe margins to avoid crop/overlay collisions

## Safe Margin Guidance

- Maintain consistent padding on all sides
- Prefer centered or grid-aligned text blocks
- Avoid placing critical text near the top/bottom UI overlay zones

## Output Layout

```text
outbox/tiktok/intro/YYYY-MM-DD/
  slides/slide_01.png ... slide_06.png
  caption.txt
  postiz_response.json (optional)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jk-archivist",
  "slug": "jk-archivist-tiktok-packager",
  "displayName": "TikTok Packager",
  "latest": {
    "version": "1.6.0",
    "publishedAt": 1771304864318,
    "commit": "https://github.com/openclaw/skills/commit/59a110743159abf34e9b98f61d18da32b2419b0e"
  },
  "history": []
}
```

### examples/sample-slide-spec.json

```json
{
  "slides": [
    "The trading card market runs on messy data.",
    "Prices fragment. Condition drifts. Signals lie.",
    "Collectors make real decisions on incomplete info.",
    "JK Index = market intelligence for TCGs.",
    "Truth first. No guessing. Built in public.",
    "Alpha today. Compounding weekly. Brick by brick. 👑🧱"
  ]
}
```

### package.json

```json
{
  "name": "jk-archivist-tiktok-skill",
  "version": "1.1.0",
  "description": "ClawHub bundle for deterministic TikTok intro slide + caption generation.",
  "private": true,
  "type": "module",
  "scripts": {
    "run": "node scripts/tiktok-intro-draft.mjs",
    "test:node": "node --test tests/node/*.test.mjs",
    "test:python": "python3 -m unittest discover -s tests/python -p \"test_*.py\"",
    "test": "npm run test:node && npm run test:python",
    "validate:bundle": "node scripts/validate-bundle.mjs --clean",
    "pack": "npm run validate:bundle && node scripts/pack-skill.mjs",
    "release": "node scripts/release.mjs"
  }
}
```

### requirements.txt

```text
pillow>=10,<11
```

### scripts/pack-skill.mjs

```
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";

const cwd = process.cwd();
const repoRoot = path.resolve(cwd, "..", "..");
const skillPath = "skills/jk-archivist-tiktok-skill";
const distDir = path.join(cwd, "dist");
const outZip = path.join(distDir, "jk-archivist-tiktok-skill.zip");

fs.mkdirSync(distDir, { recursive: true });

const result = spawnSync(
  "git",
  ["archive", "--format=zip", "--output", outZip, `HEAD:${skillPath}`],
  { cwd: repoRoot, stdio: "inherit" }
);

if (result.error) {
  console.error(`Failed to pack skill: ${result.error.message}`);
  process.exit(1);
}
if (result.status !== 0) {
  console.error(`git archive failed with status ${result.status ?? "unknown"}`);
  process.exit(1);
}

console.log(`Wrote ${outZip}`);
```

### scripts/postiz-create-draft.mjs

```
export { postizCreateDraft } from "../src/node/postiz-create-draft.mjs";
```

### scripts/postiz-upload.mjs

```
export { postizUpload } from "../src/node/postiz-upload.mjs";
```

### scripts/release.mjs

```
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";

function fail(message) {
  console.error(`Error: ${message}`);
  process.exit(1);
}

const args = process.argv.slice(2);
const versionIdx = args.indexOf("--version");
if (versionIdx === -1 || !args[versionIdx + 1]) {
  fail("Usage: node scripts/release.mjs --version <x.y.z>");
}
const version = args[versionIdx + 1];
if (!/^\d+\.\d+\.\d+$/.test(version)) {
  fail(`Invalid version '${version}'. Use semantic version x.y.z`);
}

const root = process.cwd();
const packageJsonPath = path.join(root, "package.json");
const metaPath = path.join(root, "_meta.json");

const pkg = JSON.parse(fs.readFileSync(packageJsonPath, "utf8"));
pkg.version = version;
fs.writeFileSync(packageJsonPath, `${JSON.stringify(pkg, null, 2)}\n`, "utf8");

const meta = JSON.parse(fs.readFileSync(metaPath, "utf8"));
meta.version = version;
fs.writeFileSync(metaPath, `${JSON.stringify(meta, null, 2)}\n`, "utf8");

const run = (cmd, cmdArgs) => {
  const result = spawnSync(cmd, cmdArgs, { stdio: "inherit" });
  if (result.error || result.status !== 0) {
    fail(`Failed command: ${cmd} ${cmdArgs.join(" ")}`);
  }
};

run("npm", ["test"]);
run("npm", ["run", "pack"]);

console.log("");
console.log(`Release prep complete for v${version}`);
console.log("Next steps:");
console.log(`1) Update CHANGELOG.md entry for v${version}`);
console.log("2) Commit and tag release");
console.log("3) Upload dist/jk-archivist-tiktok-skill.zip");
```

### scripts/render-slides.mjs

```
export * from "../src/node/render-slides.mjs";
```

### scripts/render_slides_pillow.py

```python
"""Thin wrapper to keep script path stable while using src/python implementation."""

from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.python.render_slides_pillow import main


if __name__ == "__main__":
    main()
```

### scripts/tiktok-intro-draft.mjs

```
import { main } from "../src/node/tiktok-intro-draft.mjs";

main();
```

### scripts/utils.mjs

```
export * from "../src/node/utils.mjs";
```

### scripts/validate-bundle.mjs

```
import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const shouldClean = process.argv.includes("--clean");
const disallowedMatchers = [
  (p) => p.endsWith(".pyc"),
  (p) => p.includes(`${path.sep}__pycache__${path.sep}`),
  (p) => p.includes(`${path.sep}outbox${path.sep}`),
  (p) => path.basename(p) === ".DS_Store",
];

function walk(dir, files = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      walk(full, files);
      continue;
    }
    files.push(full);
  }
  return files;
}

const allFiles = walk(root);
const flagged = allFiles.filter((file) => disallowedMatchers.some((m) => m(file)));

if (shouldClean && flagged.length > 0) {
  for (const file of flagged) {
    fs.rmSync(file, { force: true });
  }
  // Remove empty __pycache__ and outbox dirs if they became empty.
  for (const dirName of ["__pycache__", "outbox"]) {
    for (const candidate of walk(root)
      .map((f) => path.dirname(f))
      .filter((d) => d.endsWith(`${path.sep}${dirName}`))) {
      try {
        fs.rmdirSync(candidate);
      } catch {
        // ignore non-empty dirs
      }
    }
  }
}

const refreshedFiles = walk(root);
const refreshedFlagged = refreshedFiles.filter((file) =>
  disallowedMatchers.some((m) => m(file))
);

if (refreshedFlagged.length > 0) {
  console.error("Bundle validation failed. Remove these files:");
  for (const file of refreshedFlagged) {
    console.error(`- ${path.relative(root, file)}`);
  }
  process.exit(1);
}

console.log("Bundle validation passed.");
```

### scripts/verify_slides.py

```python
"""Thin wrapper to keep script path stable while using src/python implementation."""

from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.python.verify_slides import main


if __name__ == "__main__":
    main()
```

### scripts/write-caption.mjs

```
export * from "../src/node/write-caption.mjs";
```

### src/__init__.py

```python
"""Source package root for Python modules."""
```

### src/node/audience/adapt-content.mjs

```
const AUDIENCE_MODES = new Set(["beginner", "operator", "expert"]);

export function resolveAudienceMode(audience) {
  if (!audience) return "operator";
  if (!AUDIENCE_MODES.has(audience)) {
    throw new Error(`Unknown audience '${audience}'. Allowed: beginner, operator, expert`);
  }
  return audience;
}

export function adaptSlidesForAudience(slides, audience) {
  const mode = resolveAudienceMode(audience);
  if (mode === "operator") return slides;
  if (mode === "beginner") {
    return slides.map((line) => line.replace(/\bnuance\b/gi, "details"));
  }
  return slides.map((line) =>
    line.includes(":") ? line : `${line} (signal-to-noise focus for advanced readers).`
  );
}
```

### src/node/cta/packs.mjs

```
export const CTA_PACKS = {
  "follow-focused": "Follow for more collector-first insights.",
  "link-focused": "Link in bio for the full breakdown.",
  "engagement-focused": "What would you change first? Comment below.",
};

export function resolveCtaPack(ctaPack) {
  if (!ctaPack) return "follow-focused";
  if (!CTA_PACKS[ctaPack]) {
    throw new Error(
      `Unknown ctaPack '${ctaPack}'. Allowed: ${Object.keys(CTA_PACKS).join(", ")}`
    );
  }
  return ctaPack;
}
```

### src/node/hashtags/policy.mjs

```
export const HASHTAG_POLICIES = {
  "tcg-default": {
    required: ["#tcg", "#cardcollecting"],
    suggested: ["#marketdata", "#startup"],
    maxCount: 6,
  },
  general: {
    required: [],
    suggested: ["#contentstrategy", "#shortformvideo"],
    maxCount: 6,
  },
};

const TOKEN_STOPLIST = new Set([
  "the",
  "and",
  "for",
  "with",
  "from",
  "that",
  "this",
  "your",
  "into",
  "what",
]);

export function resolveHashtagPolicy(policyName) {
  if (!policyName) return "tcg-default";
  if (!HASHTAG_POLICIES[policyName]) {
    throw new Error(
      `Unknown hashtagPolicy '${policyName}'. Allowed: ${Object.keys(HASHTAG_POLICIES).join(", ")}`
    );
  }
  return policyName;
}

function sanitizeWord(raw) {
  return raw.toLowerCase().replace(/[^a-z0-9]/g, "");
}

function extractKeywords(slides, topic) {
  const words = `${slides.join(" ")} ${topic || ""}`.split(/\s+/).map(sanitizeWord);
  const counts = new Map();
  for (const word of words) {
    if (!word || word.length < 4 || TOKEN_STOPLIST.has(word)) continue;
    counts.set(word, (counts.get(word) || 0) + 1);
  }
  return [...counts.entries()]
    .sort((a, b) => b[1] - a[1])
    .slice(0, 4)
    .map(([word]) => `#${word}`);
}

export function buildHashtags({
  policyName,
  slides,
  topic,
  hashtagOverrides = [],
  locale = "en",
}) {
  const policy = HASHTAG_POLICIES[resolveHashtagPolicy(policyName)];
  const dynamic = extractKeywords(slides, topic);
  const localeTag = locale !== "en" ? [`#${locale}`] : [];
  const merged = [
    ...policy.required,
    ...hashtagOverrides,
    ...dynamic,
    ...policy.suggested,
    ...localeTag,
  ];
  const deduped = [...new Set(merged)];
  return deduped.slice(0, policy.maxCount);
}
```

### src/node/hooks/post-caption-build.mjs

```
export function postCaptionBuild({ caption, spec }) {
  return { caption, spec };
}
```

### src/node/hooks/pre-slide-render.mjs

```
export function preSlideRender({ slides, spec }) {
  return { slides, spec };
}
```

### src/node/i18n/localize-content.mjs

```
const CTA_TRANSLATIONS = {
  es: {
    "Follow for more collector-first insights.": "Sigue para ver mas ideas primero para coleccionistas.",
    "Link in bio for the full breakdown.": "Link en bio para ver el analisis completo.",
    "What would you change first? Comment below.": "Que cambiarias primero? Comenta abajo.",
  },
  fr: {
    "Follow for more collector-first insights.": "Suivez pour plus d analyses orientees collectionneur.",
    "Link in bio for the full breakdown.": "Lien en bio pour voir l analyse complete.",
    "What would you change first? Comment below.": "Que changeriez-vous en premier ? Commentez ci-dessous.",
  },
};

export function localizeText(text, locale) {
  if (!locale || locale === "en") return text;
  const dict = CTA_TRANSLATIONS[locale];
  if (!dict) return text;
  return dict[text] || text;
}
```

### src/node/logger.mjs

```
import { writeJson } from "./utils.mjs";

export function createRunLogger({ runLogPath, verbose = false }) {
  const startedAt = new Date().toISOString();
  const events = [];

  function add(level, message, data = {}) {
    const event = {
      ts: new Date().toISOString(),
      level,
      message,
      data,
    };
    events.push(event);
    if (verbose) {
      console.log(`[${level}] ${message}`);
    }
  }

  function flush(final = {}) {
    writeJson(runLogPath, {
      started_at: startedAt,
      finished_at: new Date().toISOString(),
      events,
      ...final,
    });
  }

  return {
    info: (message, data) => add("info", message, data),
    warn: (message, data) => add("warn", message, data),
    error: (message, data) => add("error", message, data),
    flush,
  };
}
```

### src/node/packager-spec.mjs

```
import fs from "node:fs";
import {
  DEFAULT_SLIDES,
  validateSlides,
  resolveSlides,
  listTemplates,
} from "./slide-copy.mjs";
import { resolveAudienceMode, adaptSlidesForAudience } from "./audience/adapt-content.mjs";
import { resolveCtaPack } from "./cta/packs.mjs";
import { resolveHashtagPolicy } from "./hashtags/policy.mjs";

export const STYLE_PRESETS = {
  default: {
    safe_margins: { left: 90, right: 90, top: 180, bottom_reserved: 260 },
    background: { base: "#2A124A", gradient_strength: 1.0, texture_density: 0.06 },
    text: { color: "#FFFFFF", shadow_color: "#000000", min_size: 40, max_size: 70 },
  },
  "high-contrast": {
    safe_margins: { left: 90, right: 90, top: 170, bottom_reserved: 270 },
    background: { base: "#1A0C36", gradient_strength: 1.2, texture_density: 0.04 },
    text: { color: "#FFFFFF", shadow_color: "#000000", min_size: 42, max_size: 72 },
  },
  clean: {
    safe_margins: { left: 100, right: 100, top: 190, bottom_reserved: 250 },
    background: { base: "#30185A", gradient_strength: 0.8, texture_density: 0.02 },
    text: { color: "#F8F8FF", shadow_color: "#111111", min_size: 38, max_size: 68 },
  },
  midnight: {
    safe_margins: { left: 90, right: 90, top: 180, bottom_reserved: 260 },
    background: { base: "#100820", gradient_strength: 1.1, texture_density: 0.05 },
    text: { color: "#FFFFFF", shadow_color: "#050505", min_size: 40, max_size: 70 },
  },
};

function assertString(value, label) {
  if (typeof value !== "string" || !value.trim()) {
    throw new Error(`${label} must be a non-empty string.`);
  }
  return value.trim();
}

function loadJsonFile(path) {
  if (!fs.existsSync(path)) {
    throw new Error(`Spec file not found: ${path}`);
  }
  try {
    return JSON.parse(fs.readFileSync(path, "utf8"));
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    throw new Error(`Could not parse JSON spec: ${message}`);
  }
}

function resolveStylePreset(styleName) {
  if (!styleName) return "default";
  if (!STYLE_PRESETS[styleName]) {
    throw new Error(
      `Unknown style '${styleName}'. Allowed: ${Object.keys(STYLE_PRESETS).join(", ")}`
    );
  }
  return styleName;
}

function resolveTemplate(templateName) {
  if (!templateName) return "intro";
  if (!listTemplates().includes(templateName)) {
    throw new Error(
      `Unknown template '${templateName}'. Allowed: ${listTemplates().join(", ")}`
    );
  }
  return templateName;
}

function resolveLocale(locale) {
  if (!locale) return "en";
  if (!["en", "es", "fr"].includes(locale)) {
    throw new Error(`Unknown locale '${locale}'. Allowed: en, es, fr`);
  }
  return locale;
}

export function loadPackagerSpec(cliArgs) {
  const template = resolveTemplate(cliArgs.template);
  const stylePreset = resolveStylePreset(cliArgs.stylePreset);
  const audience = resolveAudienceMode(cliArgs.audience);
  const ctaPack = resolveCtaPack(cliArgs.ctaPack);
  const hashtagPolicy = resolveHashtagPolicy(cliArgs.hashtagPolicy);
  const locale = resolveLocale(cliArgs.locale);
  const hashtagOverrides = Array.isArray(cliArgs.hashtagOverrides) ? cliArgs.hashtagOverrides : [];

  // Precedence: --spec > --topic > --template > default preset.
  if (cliArgs.specPath) {
    const raw = loadJsonFile(cliArgs.specPath);
    const slides = adaptSlidesForAudience(
      validateSlides(raw.slides, `Spec (${cliArgs.specPath})`),
      raw.audience || audience
    );
    const styleName = resolveStylePreset(raw?.style?.preset || stylePreset);
    return {
      slides,
      template: raw.template || template,
      stylePreset: styleName,
      style: STYLE_PRESETS[styleName],
      audience: raw.audience || audience,
      ctaPack: raw.ctaPack || ctaPack,
      hashtagPolicy: raw.hashtagPolicy || hashtagPolicy,
      hashtagOverrides: raw.hashtagOverrides || hashtagOverrides,
      locale: resolveLocale(raw.locale || locale),
      captionOverride: typeof raw.caption === "string" ? raw.caption.trim() : undefined,
      abTest: raw.ab_test || cliArgs.abTest,
      source: `spec:${cliArgs.specPath}`,
    };
  }

  if (cliArgs.topic) {
    const topic = assertString(cliArgs.topic, "--topic");
    const slides = adaptSlidesForAudience(resolveSlides({ topic, template }), audience);
    return {
      slides,
      template,
      stylePreset,
      style: STYLE_PRESETS[stylePreset],
      topic,
      audience,
      ctaPack,
      hashtagPolicy,
      hashtagOverrides,
      locale,
      abTest: cliArgs.abTest,
      source: `topic:${topic}`,
    };
  }

  if (cliArgs.template) {
    const slides = adaptSlidesForAudience(resolveSlides({ template }), audience);
    return {
      slides,
      template,
      stylePreset,
      style: STYLE_PRESETS[stylePreset],
      audience,
      ctaPack,
      hashtagPolicy,
      hashtagOverrides,
      locale,
      abTest: cliArgs.abTest,
      source: `template:${template}`,
    };
  }

  return {
    slides: adaptSlidesForAudience([...DEFAULT_SLIDES], audience),
    template: "jk-default",
    stylePreset: "default",
    style: STYLE_PRESETS.default,
    audience,
    ctaPack,
    hashtagPolicy,
    hashtagOverrides,
    locale,
    abTest: cliArgs.abTest,
    source: "preset:jk-default",
  };
}
```

### src/node/postiz-create-draft.mjs

```
import { requireEnv } from "./utils.mjs";

export class PostizDraftError extends Error {
  constructor(message, context = {}) {
    super(message);
    this.name = "PostizDraftError";
    this.context = context;
  }
}

function normalizeBaseUrl(rawUrl) {
  return rawUrl.replace(/\/+$/, "");
}

export async function postizCreateDraft({
  caption,
  mediaRefs,
  timeoutMs = 15000,
  idempotencyKey,
}) {
  const baseUrl = normalizeBaseUrl(
    process.env.POSTIZ_BASE_URL || "https://api.postiz.com/public/v1"
  );
  const apiKey = requireEnv("POSTIZ_API_KEY");
  const integrationId = requireEnv("POSTIZ_TIKTOK_INTEGRATION_ID");

  if (!Array.isArray(mediaRefs) || mediaRefs.length === 0) {
    throw new PostizDraftError("postizCreateDraft requires at least one uploaded media reference.");
  }

  const payload = {
    integrationId,
    caption,
    media: mediaRefs,
    privacy_level: "SELF_ONLY",
    content_posting_method: "UPLOAD",
  };

  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  const response = await fetch(`${baseUrl}/posts`, {
    method: "POST",
    headers: {
      Authorization: apiKey,
      "Content-Type": "application/json",
      ...(idempotencyKey
        ? {
            "Idempotency-Key": idempotencyKey,
          }
        : {}),
    },
    body: JSON.stringify(payload),
    signal: controller.signal,
  });
  clearTimeout(timer);

  if (!response.ok) {
    const body = await response.text();
    throw new PostizDraftError(`Postiz draft creation failed (${response.status}): ${body}`, {
      status: response.status,
      integrationId,
    });
  }

  const json = await response.json();
  return {
    request: payload,
    response: json,
    postId: json?.id || json?.data?.id || json?.result?.id || null,
    status: json?.status || json?.data?.status || json?.result?.status || "unknown",
  };
}
```

### src/node/postiz-upload.mjs

```
import fs from "node:fs";
import { basename } from "node:path";
import { requireEnv } from "./utils.mjs";

export class PostizUploadError extends Error {
  constructor(message, context = {}) {
    super(message);
    this.name = "PostizUploadError";
    this.context = context;
  }
}

function normalizeBaseUrl(rawUrl) {
  return rawUrl.replace(/\/+$/, "");
}

function extractUploadedMediaRef(json) {
  const candidates = [
    json?.url,
    json?.fileUrl,
    json?.data?.url,
    json?.data?.fileUrl,
    json?.result?.url,
    json?.id,
    json?.data?.id,
    json?.result?.id,
  ];
  const value = candidates.find((item) => typeof item === "string" && item.length > 0);
  if (!value) {
    throw new Error("Upload succeeded but response did not include a media URL or ID.");
  }
  return value;
}

async function sleep(ms) {
  await new Promise((resolve) => {
    setTimeout(resolve, ms);
  });
}

function shouldRetry(status) {
  return [429, 500, 502, 503, 504].includes(status);
}

function backoffMs(attempt) {
  const base = Math.min(400 * 2 ** (attempt - 1), 10_000);
  const jitter = Math.floor(Math.random() * 150);
  return base + jitter;
}

export async function postizUpload({
  filePath,
  mimeType = "image/png",
  timeoutMs = 15000,
  maxAttempts = 3,
}) {
  const baseUrl = normalizeBaseUrl(
    process.env.POSTIZ_BASE_URL || "https://api.postiz.com/public/v1"
  );
  const apiKey = requireEnv("POSTIZ_API_KEY");

  if (!fs.existsSync(filePath)) {
    throw new Error(`Cannot upload missing file: ${filePath}`);
  }

  const fileBuffer = fs.readFileSync(filePath);
  const fileSize = fs.statSync(filePath).size;
  const effectiveTimeout = Math.max(timeoutMs, Math.ceil(fileSize / 1000));
  let lastError;
  for (let attempt = 1; attempt <= maxAttempts; attempt += 1) {
    const form = new FormData();
    form.append("file", new Blob([fileBuffer], { type: mimeType }), basename(filePath));
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), effectiveTimeout);
    try {
      const response = await fetch(`${baseUrl}/upload`, {
        method: "POST",
        headers: {
          Authorization: apiKey,
        },
        body: form,
        signal: controller.signal,
      });
      clearTimeout(timer);

      if (!response.ok) {
        const body = await response.text();
        const err = new PostizUploadError(
          `Postiz upload failed (${response.status}): ${body}`,
          { status: response.status, attempt, filePath }
        );
        if (attempt < maxAttempts && shouldRetry(response.status)) {
          await sleep(backoffMs(attempt));
          lastError = err;
          continue;
        }
        throw err;
      }

      const json = await response.json();
      return {
        mediaRef: extractUploadedMediaRef(json),
        raw: json,
        attempt,
      };
    } catch (error) {
      clearTimeout(timer);
      lastError = error;
      if (attempt >= maxAttempts) {
        break;
      }
      await sleep(backoffMs(attempt));
    }
  }
  const message = lastError instanceof Error ? lastError.message : String(lastError);
  throw new PostizUploadError(`Postiz upload failed after ${maxAttempts} attempts: ${message}`, {
    filePath,
    maxAttempts,
  });
}
```

### src/node/preflight-checks.mjs

```
const BANNED_PATTERNS = [
  /\$/,
  /\btoken\b/i,
  /\bbuy\b/i,
  /\bsell\b/i,
  /\bguaranteed\b/i,
  /\bmost accurate\b/i,
];

const MAX_SLIDE_LENGTH = 120;
const MAX_CAPTION_LENGTH = 900;

export function collectPreflightDiagnostics({ slides, caption }) {
  const totalSlideChars = slides.reduce((sum, line) => sum + line.length, 0);
  return {
    avg_slide_chars: Math.round(totalSlideChars / Math.max(1, slides.length)),
    max_slide_chars: Math.max(...slides.map((line) => line.length)),
    caption_chars: caption.length,
    line_length_pressure: slides.map((line) => Math.round((line.length / MAX_SLIDE_LENGTH) * 100)),
    readability_score: Math.max(0, 100 - Math.round(totalSlideChars / 12) - slides.length * 2),
  };
}

export function runPreflightChecks({ slides, caption }) {
  const issues = [];

  if (!Array.isArray(slides) || slides.length !== 6) {
    issues.push("Slides must contain exactly 6 entries.");
  }

  for (const [idx, line] of slides.entries()) {
    if (line.length > MAX_SLIDE_LENGTH) {
      issues.push(`Slide ${idx + 1} exceeds ${MAX_SLIDE_LENGTH} characters.`);
    }
    for (const pattern of BANNED_PATTERNS) {
      if (pattern.test(line)) {
        issues.push(`Slide ${idx + 1} contains banned content: ${pattern}`);
      }
    }
  }

  if (typeof caption !== "string" || !caption.trim()) {
    issues.push("Caption must be a non-empty string.");
  } else {
    if (caption.length > MAX_CAPTION_LENGTH) {
      issues.push(`Caption exceeds ${MAX_CAPTION_LENGTH} characters.`);
    }
    for (const pattern of BANNED_PATTERNS) {
      if (pattern.test(caption)) {
        issues.push(`Caption contains banned content: ${pattern}`);
      }
    }
  }

  if (issues.length > 0) {
    throw new Error(`Preflight check failed:\n- ${issues.join("\n- ")}`);
  }

  return collectPreflightDiagnostics({ slides, caption });
}
```

### src/node/render-slides.mjs

```
import { spawnSync } from "node:child_process";
import { join, writeJson, exists } from "./utils.mjs";
import { DEFAULT_SLIDES } from "./slide-copy.mjs";

export function renderSlides({
  slidesDir,
  fontPath,
  slides = DEFAULT_SLIDES,
  style,
  dryRun = false,
}) {
  if (!Array.isArray(slides) || slides.length !== 6) {
    throw new Error("renderSlides requires exactly 6 slide lines.");
  }
  const outDir = join(slidesDir, "..");
  const specPath = join(outDir, "_slide_spec.json");
  writeJson(specPath, { slides, style });

  if (dryRun) {
    return {
      produced: Array.from({ length: 6 }, (_, idx) =>
        join(slidesDir, `slide_${String(idx + 1).padStart(2, "0")}.png`)
      ),
      specPath,
      skipped: true,
    };
  }

  const result = spawnSync(
    "python3",
    [
      "scripts/render_slides_pillow.py",
      "--spec",
      specPath,
      "--out",
      slidesDir,
      "--font",
      fontPath,
    ],
    { stdio: "inherit" }
  );

  if (result.error) {
    throw new Error(`Failed to run python renderer: ${result.error.message}`);
  }
  if (result.status !== 0) {
    throw new Error(
      `Slide renderer exited with non-zero status: ${result.status ?? "unknown"}`
    );
  }

  const produced = Array.from({ length: 6 }, (_, idx) =>
    join(slidesDir, `slide_${String(idx + 1).padStart(2, "0")}.png`)
  );
  for (const filePath of produced) {
    if (!exists(filePath)) {
      throw new Error(`Expected slide missing after render: ${filePath}`);
    }
  }
  return {
    produced,
    specPath,
    skipped: false,
  };
}

export { DEFAULT_SLIDES as EXACT_SLIDES };
```

### src/node/slide-copy.mjs

```
export const DEFAULT_SLIDES = [
  "The trading card market runs on messy data.",
  "Prices fragment. Condition drifts. Signals lie.",
  "Collectors make real decisions on incomplete info.",
  "JK Index = market intelligence for TCGs.",
  "Truth first. No guessing. Built in public.",
  "Alpha today. Compounding weekly. Brick by brick. 👑🧱",
];

const TEMPLATE_BUILDERS = {
  intro: (topic) => [
    `${topic}: why this matters now.`,
    "Most people see polished outputs and miss the messy middle.",
    "Without structure, important signals get lost in noise.",
    `${topic}: turned into a clear, practical narrative.`,
    "Each slide does one job: inform, connect, and move forward.",
    "Start simple, publish consistently, and improve every cycle.",
  ],
  educational: (topic) => [
    `${topic}: the core idea in 6 steps.`,
    "Step 1: define the problem in plain language.",
    "Step 2: identify the common mistake people make.",
    "Step 3: show the practical framework that works.",
    "Step 4: apply it to a real-world example.",
    "Step 5: summarize the takeaway and next action.",
  ],
  "product-update": (topic) => [
    `${topic}: what changed this week.`,
    "New capability: faster workflow for repeatable output.",
    "Quality upgrade: stronger validation before publish.",
    "Reliability upgrade: deterministic rendering and checks.",
    "User impact: less manual effort, clearer results.",
    "Next: iterate with feedback and ship improvements.",
  ],
  announcement: (topic) => [
    `${topic}: official announcement.`,
    "What is launching and who it is for.",
    "What problem this solves right now.",
    "What users can expect from day one.",
    "How to get started in under 5 minutes.",
    "Follow for updates as we roll out improvements.",
  ],
};

export function validateSlides(slides, sourceLabel) {
  if (!Array.isArray(slides)) {
    throw new Error(`${sourceLabel} must provide a 'slides' array.`);
  }
  if (slides.length !== 6) {
    throw new Error(`${sourceLabel} must provide exactly 6 slides.`);
  }
  for (const [idx, line] of slides.entries()) {
    if (typeof line !== "string" || !line.trim()) {
      throw new Error(`${sourceLabel} slide ${idx + 1} must be a non-empty string.`);
    }
  }
  return slides.map((line) => line.trim());
}

export function listTemplates() {
  return Object.keys(TEMPLATE_BUILDERS);
}

export function generateSlidesFromTemplate(templateName, topic = "Your topic") {
  const builder = TEMPLATE_BUILDERS[templateName];
  if (!builder) {
    throw new Error(
      `Unknown template '${templateName}'. Allowed: ${listTemplates().join(", ")}`
    );
  }
  return validateSlides(builder(topic.trim() || "Your topic"), `Template (${templateName})`);
}

export function generateSlidesFromTopic(topic) {
  const cleanTopic = topic.trim();
  if (!cleanTopic) {
    throw new Error("Topic cannot be empty when generating custom slides.");
  }
  return generateSlidesFromTemplate("intro", cleanTopic);
}

export function resolveSlides({ topic, template = "intro" }) {
  if (topic) return generateSlidesFromTopic(topic);
  if (template) return generateSlidesFromTemplate(template, "Your topic");
  return validateSlides([...DEFAULT_SLIDES], "Default slides");
}
```

### src/node/tiktok-intro-draft.mjs

```
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import { renderSlides } from "./render-slides.mjs";
import { loadPackagerSpec } from "./packager-spec.mjs";
import { postizUpload } from "./postiz-upload.mjs";
import { postizCreateDraft } from "./postiz-create-draft.mjs";
import { runPreflightChecks } from "./preflight-checks.mjs";
import { buildCaption } from "./write-caption.mjs";
import { preSlideRender } from "./hooks/pre-slide-render.mjs";
import { postCaptionBuild } from "./hooks/post-caption-build.mjs";
import { generateVariantSpecs } from "./variants/generator.mjs";
import { createRunLogger } from "./logger.mjs";
import {
  todayISO,
  ensureDir,
  writeText,
  writeJson,
  exists,
  optionalEnv,
  repoRoot,
  join,
} from "./utils.mjs";

function resolveFontPath() {
  const envFont = optionalEnv("TIKTOK_FONT_PATH");
  if (envFont && exists(envFont)) {
    return envFont;
  }
  if (envFont && !exists(envFont)) {
    throw new Error(
      `TIKTOK_FONT_PATH is set but file does not exist: ${envFont}`
    );
  }

  const fallback = "/System/Library/Fonts/Supplemental/Arial.ttf";
  if (exists(fallback)) {
    return fallback;
  }

  throw new Error(
    "No usable font found. Set TIKTOK_FONT_PATH to an absolute .ttf path."
  );
}

function verifySlides(slidesDir) {
  const result = spawnSync(
    "python3",
    ["scripts/verify_slides.py", "--dir", slidesDir],
    { stdio: "inherit" }
  );
  if (result.error) {
    throw new Error(`Failed to run slide verification: ${result.error.message}`);
  }
  if (result.status !== 0) {
    throw new Error(
      `Slide verification failed with status: ${result.status ?? "unknown"}`
    );
  }
}

function renderContactSheet(slidesDir, outFile) {
  const result = spawnSync(
    "python3",
    ["src/python/render_contact_sheet.py", "--slides-dir", slidesDir, "--out", outFile],
    { stdio: "inherit" }
  );
  if (result.error) {
    throw new Error(`Failed to run contact sheet renderer: ${result.error.message}`);
  }
  if (result.status !== 0) {
    throw new Error(`Contact sheet renderer failed with status: ${result.status ?? "unknown"}`);
  }
}

function parseArgs(argv = process.argv.slice(2)) {
  const args = {
    specPath: undefined,
    topic: undefined,
    template: undefined,
    stylePreset: undefined,
    enablePostiz: false,
    dryRun: false,
    postizOnly: false,
    noUpload: false,
    audience: undefined,
    ctaPack: undefined,
    hashtagPolicy: undefined,
    hashtagOverrides: [],
    locale: "en",
    abTest: undefined,
    resumeUpload: false,
    maxRetries: 3,
    timeoutMs: 15000,
    verbose: false,
  };
  for (let idx = 0; idx < argv.length; idx += 1) {
    const token = argv[idx];
    if (token === "--postiz") {
      args.enablePostiz = true;
      continue;
    }
    if (token === "--dry-run") {
      args.dryRun = true;
      continue;
    }
    if (token === "--postiz-only") {
      args.postizOnly = true;
      args.enablePostiz = true;
      continue;
    }
    if (token === "--no-upload") {
      args.noUpload = true;
      continue;
    }
    if (token === "--resume-upload") {
      args.resumeUpload = true;
      continue;
    }
    if (token === "--verbose") {
      args.verbose = true;
      continue;
    }
    if (token === "--spec") {
      args.specPath = argv[idx + 1];
      idx += 1;
      continue;
    }
    if (token === "--topic") {
      args.topic = argv[idx + 1];
      idx += 1;
      continue;
    }
    if (token === "--template") {
      args.template = argv[idx + 1];
      idx += 1;
      continue;
    }
    if (token === "--style") {
      args.stylePreset = argv[idx + 1];
      idx += 1;
      continue;
    }
    if (token === "--audience") {
      args.audience = argv[idx + 1];
      idx += 1;
      continue;
    }
    if (token === "--cta-pack") {
      args.ctaPack = argv[idx + 1];
      idx += 1;
      continue;
    }
    if (token === "--hashtag-policy") {
      args.hashtagPolicy = argv[idx + 1];
      idx += 1;
      continue;
    }
    if (token === "--hashtag") {
      args.hashtagOverrides.push(argv[idx + 1]);
      idx += 1;
      continue;
    }
    if (token === "--locale") {
      args.locale = argv[idx + 1];
      idx += 1;
      continue;
    }
    if (token === "--ab-test") {
      args.abTest = argv[idx + 1];
      idx += 1;
      continue;
    }
    if (token === "--max-retries") {
      args.maxRetries = Number.parseInt(argv[idx + 1], 10);
      idx += 1;
      continue;
    }
    if (token === "--timeout-ms") {
      args.timeoutMs = Number.parseInt(argv[idx + 1], 10);
      idx += 1;
      continue;
    }
  }
  return args;
}

async function uploadToPostiz({
  caption,
  slidePaths,
  outDir,
  resumeUpload,
  maxRetries,
  timeoutMs,
  logger,
}) {
  const uploaded = [];
  const uploadStatePath = join(outDir, "upload_state.json");
  let uploadState = {
    uploaded: [],
  };
  if (resumeUpload && exists(uploadStatePath)) {
    try {
      uploadState = JSON.parse(fs.readFileSync(uploadStatePath, "utf8"));
    } catch {
      uploadState = { uploaded: [] };
    }
  }

  for (const path of slidePaths) {
    const existing = uploadState.uploaded.find((item) => item.path === path);
    if (existing) {
      uploaded.push(existing);
      logger.info("Reused uploaded slide from state", { path });
      continue;
    }
    const { mediaRef, raw } = await postizUpload({
      filePath: path,
      maxAttempts: maxRetries,
      timeoutMs,
    });
    uploaded.push({ path, mediaRef, uploadResponse: raw });
    uploadState.uploaded = uploaded;
    writeJson(uploadStatePath, uploadState);
  }
  const draftResponse = await postizCreateDraft({
    caption,
    mediaRefs: uploaded.map((item) => item.mediaRef),
    idempotencyKey: `${todayISO()}-${slidePaths.length}-${caption.length}-${slidePaths
      .join("|")
      .length}`,
    timeoutMs,
  });
  const responsePath = join(outDir, "postiz_response.json");
  writeJson(responsePath, {
    uploaded,
    draftResponse,
  });
  return responsePath;
}

async function runSingleFlow({ cliArgs, variantSpec, outDir, variantLabel, logger }) {
  const slidesDir = join(outDir, "slides");
  const captionPath = join(outDir, "caption.txt");
  const reviewDir = join(outDir, "review");
  const reviewPath = join(reviewDir, "review.md");
  const contactSheetPath = join(reviewDir, "contact_sheet.png");
  const runLogPath = join(outDir, "run_log.json");

  ensureDir(slidesDir);
  ensureDir(reviewDir);
  const staged = preSlideRender({ slides: variantSpec.slides, spec: variantSpec });
  const slides = staged.slides;
  const diagnostics = runPreflightChecks({
    slides,
    caption: variantSpec.captionOverride || "temporary",
  });

  let slidePaths = Array.from({ length: 6 }, (_, idx) =>
    join(slidesDir, `slide_${String(idx + 1).padStart(2, "0")}.png`)
  );
  let specPath = join(outDir, "_slide_spec.json");
  if (!cliArgs.postizOnly) {
    const fontPath = resolveFontPath();
    const renderResult = renderSlides({
      slidesDir,
      fontPath,
      slides,
      style: variantSpec.style,
      dryRun: cliArgs.dryRun,
    });
    slidePaths = renderResult.produced;
    specPath = renderResult.specPath;
  }

  const captionBase =
    variantSpec.captionOverride ||
    (variantSpec.template === "jk-default" &&
    !variantSpec.topic &&
    (!variantSpec.hashtagOverrides || variantSpec.hashtagOverrides.length === 0)
      ? buildCaption()
      : buildCaption({
          template: variantSpec.template,
          topic: variantSpec.topic,
          slides,
          ctaPack: variantSpec.ctaPack,
          hashtagPolicy: variantSpec.hashtagPolicy,
          hashtagOverrides: variantSpec.hashtagOverrides,
          locale: variantSpec.locale,
        }));
  const caption = postCaptionBuild({ caption: captionBase, spec: variantSpec }).caption;
  writeText(captionPath, `${caption}\n`);

  writeText(
    reviewPath,
    [
      "# Review",
      "",
      `Variant: ${variantLabel || "primary"}`,
      `Source: ${variantSpec.source}`,
      `Template: ${variantSpec.template}`,
      `Style preset: ${variantSpec.stylePreset}`,
      `Audience: ${variantSpec.audience}`,
      `Locale: ${variantSpec.locale}`,
      "",
      "## Slides",
      ...slides.map((line, idx) => `${idx + 1}. ${line}`),
      "",
      "## Caption",
      caption,
      "",
      "## Checks",
      `- dry_run: ${cliArgs.dryRun}`,
      `- postiz_only: ${cliArgs.postizOnly}`,
      `- upload_enabled: ${cliArgs.enablePostiz && !cliArgs.noUpload && !cliArgs.dryRun}`,
      `- spec_path: ${specPath}`,
      `- readability_score: ${diagnostics.readability_score}`,
      `- avg_slide_chars: ${diagnostics.avg_slide_chars}`,
      `- max_slide_chars: ${diagnostics.max_slide_chars}`,
      `- caption_chars: ${diagnostics.caption_chars}`,
    ].join("\n")
  );

  if (slidePaths.length !== 6) {
    throw new Error(`Expected 6 slides, got: ${slidePaths.length}`);
  }
  if (!cliArgs.dryRun) {
    verifySlides(slidesDir);
    renderContactSheet(slidesDir, contactSheetPath);
  }

  let postizResponsePath;
  if (cliArgs.enablePostiz && !cliArgs.noUpload && !cliArgs.dryRun) {
    postizResponsePath = await uploadToPostiz({
      caption,
      slidePaths,
      outDir,
      resumeUpload: cliArgs.resumeUpload,
      maxRetries: cliArgs.maxRetries,
      timeoutMs: cliArgs.timeoutMs,
      logger,
    });
  }

  logger.flush({
    variant: variantLabel || "primary",
    source: variantSpec.source,
    output_folder: outDir,
  });
  return {
    outDir,
    specPath,
    slidePaths,
    caption,
    postizResponsePath,
    runLogPath,
    variantLabel: variantLabel || "primary",
  };
}

export async function runDraftFlow(cliArgs = parseArgs()) {
  const root = repoRoot();
  const day = todayISO();
  const baseOutDir = join(root, "outbox", "tiktok", "intro", day);
  const packagerSpec = loadPackagerSpec(cliArgs);
  const strategy =
    typeof packagerSpec.abTest === "string"
      ? packagerSpec.abTest
      : packagerSpec.abTest?.strategy || cliArgs.abTest;
  const variants = generateVariantSpecs(packagerSpec, strategy);
  const results = [];

  for (const variantSpec of variants) {
    const variantOutDir =
      variants.length > 1
        ? join(baseOutDir, variantSpec.variantLabel || variantSpec.template)
        : baseOutDir;
    ensureDir(variantOutDir);
    const logger = createRunLogger({
      runLogPath: join(variantOutDir, "run_log.json"),
      verbose: cliArgs.verbose,
    });
    logger.info("Starting variant run", {
      variant: variantSpec.variantLabel || "primary",
      source: variantSpec.source,
    });
    const result = await runSingleFlow({
      cliArgs,
      variantSpec,
      outDir: variantOutDir,
      variantLabel: variantSpec.variantLabel,
      logger,
    });
    results.push(result);
  }

  console.log("");
  console.log("Draft generation complete.");
  for (const result of results) {
    console.log(`Output folder: ${result.outDir}`);
    if (result.postizResponsePath) {
      console.log(`Postiz: enabled (response written to ${result.postizResponsePath})`);
    }
    console.log(`Run log: ${result.runLogPath}`);
  }
}

export async function main() {
  try {
    const args = parseArgs();
    await runDraftFlow(args);
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    console.error(`Error: ${message}`);
    process.exit(1);
  }
}
```

### src/node/utils.mjs

```
import fs from "node:fs";
import path from "node:path";

export function todayISO() {
  const now = new Date();
  const year = String(now.getFullYear());
  const month = String(now.getMonth() + 1).padStart(2, "0");
  const day = String(now.getDate()).padStart(2, "0");
  return `${year}-${month}-${day}`;
}

export function ensureDir(dir) {
  fs.mkdirSync(dir, { recursive: true });
}

export function writeText(filePath, text) {
  fs.writeFileSync(filePath, text, "utf8");
}

export function writeJson(filePath, obj) {
  fs.writeFileSync(filePath, `${JSON.stringify(obj, null, 2)}\n`, "utf8");
}

export function exists(targetPath) {
  return fs.existsSync(targetPath);
}

export function optionalEnv(name) {
  const raw = process.env[name];
  if (typeof raw !== "string") {
    return undefined;
  }
  const trimmed = raw.trim();
  return trimmed.length > 0 ? trimmed : undefined;
}

export function requireEnv(name) {
  const value = optionalEnv(name);
  if (!value) {
    throw new Error(`Missing required environment variable: ${name}`);
  }
  return value;
}

export function repoRoot() {
  const cwd = process.cwd();
  const scriptsDir = path.join(cwd, "scripts");
  if (!fs.existsSync(scriptsDir) || !fs.statSync(scriptsDir).isDirectory()) {
    throw new Error(
      `Run this command from the skill directory root. Could not find scripts/ under: ${cwd}`
    );
  }
  return cwd;
}

export function join(...parts) {
  return path.join(...parts);
}
```

### src/node/variants/generator.mjs

```
export function generateVariantSpecs(baseSpec, strategy) {
  if (!strategy) return [baseSpec];

  if (strategy === "caption-cta") {
    return [
      { ...baseSpec, ctaPack: "follow-focused", variantLabel: "cta-follow" },
      { ...baseSpec, ctaPack: "link-focused", variantLabel: "cta-link" },
      { ...baseSpec, ctaPack: "engagement-focused", variantLabel: "cta-engage" },
    ];
  }

  if (strategy === "style") {
    return [
      { ...baseSpec, stylePreset: "default", variantLabel: "style-default" },
      { ...baseSpec, stylePreset: "high-contrast", variantLabel: "style-contrast" },
      { ...baseSpec, stylePreset: "clean", variantLabel: "style-clean" },
    ];
  }

  if (strategy === "template") {
    return [
      { ...baseSpec, template: "intro", variantLabel: "template-intro" },
      { ...baseSpec, template: "educational", variantLabel: "template-edu" },
      { ...baseSpec, template: "announcement", variantLabel: "template-announce" },
    ];
  }

  throw new Error("Unknown --ab-test strategy. Allowed: caption-cta|style|template");
}
```

### src/node/write-caption.mjs

```
import { CTA_PACKS, resolveCtaPack } from "./cta/packs.mjs";
import { buildHashtags } from "./hashtags/policy.mjs";
import { localizeText } from "./i18n/localize-content.mjs";

const CAPTION_TEMPLATES = {
  intro: ({ topic }) => `${topic || "Your topic"} gets noisy fast.
This pack turns complexity into six clear slides.
Built for repeatable, collector-first communication.`,
  educational: ({ topic }) => `Learning ${topic || "your topic"} should feel simple.
Six slides, one framework, immediate clarity.
Use this to teach with structure and consistency.`,
  "product-update": ({ topic }) => `${topic || "Product update"} in one concise visual sequence.
What changed, why it matters, and what comes next.
Built for transparent weekly shipping cadence.`,
  announcement: ({ topic }) => `${topic || "Announcement"} delivered in six crisp slides.
Share the context, change, and next step clearly.
Designed for high-trust public updates.`,
  "jk-default": () => `TCG prices look certain — until you zoom in.
JK Index is building the truth layer: clean IDs, real comps, market signals.
Follow if you want collector-first market intelligence. 👑🧱`,
};

function resolveCaptionTemplate(template) {
  if (CAPTION_TEMPLATES[template]) return template;
  return "intro";
}

export function buildCaption(options = {}) {
  if (Object.keys(options).length === 0) {
    return `TCG prices look certain — until you zoom in.
JK Index is building the truth layer: clean IDs, real comps, market signals.
Follow if you want collector-first market intelligence. 👑🧱

#pokemon #tcg #cardcollecting #marketdata #startup`;
  }

  const {
    template = "jk-default",
    topic,
    slides = [],
    ctaPack,
    hashtagPolicy = "tcg-default",
    hashtagOverrides = [],
    locale = "en",
  } = options;

  const templateKey = resolveCaptionTemplate(template);
  const base = CAPTION_TEMPLATES[templateKey]({ topic, slides }).trim();
  const cta = CTA_PACKS[resolveCtaPack(ctaPack)];
  const localizedCta = localizeText(cta, locale);
  const hashtags = buildHashtags({
    policyName: hashtagPolicy,
    slides,
    topic,
    hashtagOverrides,
    locale,
  });
  return `${base}
${localizedCta}

${hashtags.join(" ")}`;
}
```

### src/python/__init__.py

```python
"""Python runtime modules for slide rendering and verification."""
```

### src/python/render_contact_sheet.py

```python
"""Render a contact sheet image for 6 generated slides."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ModuleNotFoundError:
    print(
        "Missing dependency: Pillow. Install with: python3 -m pip install -r requirements.txt",
        file=sys.stderr,
    )
    sys.exit(1)


def fail(message: str) -> None:
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(1)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build contact sheet for 6 slide PNG files.")
    parser.add_argument("--slides-dir", required=True, help="Directory with slide_01.png..slide_06.png")
    parser.add_argument("--out", required=True, help="Output contact sheet PNG path")
    return parser.parse_args()


def load_slides(slides_dir: Path) -> list[Image.Image]:
    images: list[Image.Image] = []
    for idx in range(1, 7):
        path = slides_dir / f"slide_{idx:02d}.png"
        if not path.exists():
            fail(f"Missing slide for contact sheet: {path}")
        images.append(Image.open(path).convert("RGB"))
    return images


def main() -> None:
    args = parse_args()
    slides_dir = Path(args.slides_dir)
    out_path = Path(args.out)

    images = load_slides(slides_dir)

    thumb_w = 341
    thumb_h = 512
    gap = 16
    cols = 3
    rows = 2
    sheet_w = cols * thumb_w + (cols + 1) * gap
    sheet_h = rows * thumb_h + (rows + 1) * gap
    sheet = Image.new("RGB", (sheet_w, sheet_h), (20, 20, 28))
    draw = ImageDraw.Draw(sheet)

    for idx, img in enumerate(images):
        r = idx // cols
        c = idx % cols
        x = gap + c * (thumb_w + gap)
        y = gap + r * (thumb_h + gap)
        thumb = img.resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(thumb, (x, y))
        draw.rectangle([x, y, x + thumb_w, y + thumb_h], outline=(90, 90, 110), width=2)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, format="PNG")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
```

### src/python/render_slides_pillow.py

```python
"""Deterministic Pillow renderer for 6 TikTok intro slides.

Usage:
  python3 scripts/render_slides_pillow.py --spec <path> --out <dir> --font <ttf_path>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

try:
    from PIL import Image, ImageDraw, ImageFont
except ModuleNotFoundError:
    print(
        "Missing dependency: Pillow. Install with: python3 -m pip install pillow",
        file=sys.stderr,
    )
    sys.exit(1)


WIDTH = 1024
HEIGHT = 1536
DEFAULT_STYLE: Dict[str, object] = {
    "safe_margins": {"left": 90, "right": 90, "top": 180, "bottom_reserved": 260},
    "background": {"base": "#2A124A", "gradient_strength": 1.0, "texture_density": 0.06},
    "text": {"color": "#FFFFFF", "shadow_color": "#000000", "min_size": 40, "max_size": 70},
}
SHADOW_OFFSETS = ((3, 3), (2, 2), (4, 4))
LINE_SPACING_RATIO = 0.22


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render deterministic 6-slide TikTok intro deck as PNG files."
    )
    parser.add_argument("--spec", required=True, help="Path to JSON spec with 6 slides")
    parser.add_argument("--out", required=True, help="Output directory for PNG slides")
    parser.add_argument("--font", required=True, help="Path to .ttf font file")
    return parser.parse_args()


def fail(message: str, code: int = 1) -> None:
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(code)


def load_spec_document(spec_path: Path) -> Dict[str, object]:
    if not spec_path.exists():
        fail(f"Spec file not found: {spec_path}")
    try:
        document = json.loads(spec_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"Spec file is not valid JSON: {exc}")
    except OSError as exc:
        fail(f"Could not read spec file: {exc}")
    if not isinstance(document, dict):
        fail("Spec JSON root must be an object.")
    return document


def load_spec(spec_path: Path) -> List[str]:
    raw = load_spec_document(spec_path)
    slides = raw.get("slides")
    if not isinstance(slides, list):
        fail("Spec must contain a 'slides' list.")
    if len(slides) != 6:
        fail(f"Spec must contain exactly 6 slides. Got: {len(slides)}")
    if not all(isinstance(item, str) and item.strip() for item in slides):
        fail("All slide entries must be non-empty strings.")
    return slides


def parse_hex_color(value: str, alpha: int | None = None) -> Tuple[int, int, int] | Tuple[int, int, int, int]:
    clean = value.strip().lstrip("#")
    if len(clean) != 6:
        fail(f"Invalid color value: {value}")
    rgb = tuple(int(clean[i : i + 2], 16) for i in (0, 2, 4))
    if alpha is None:
        return rgb
    return (rgb[0], rgb[1], rgb[2], alpha)


def merge_style(raw_style: Dict[str, object] | None) -> Dict[str, object]:
    merged = json.loads(json.dumps(DEFAULT_STYLE))
    if not isinstance(raw_style, dict):
        return merged
    for section in ("safe_margins", "background", "text"):
        if isinstance(raw_style.get(section), dict):
            merged[section].update(raw_style[section])
    return merged


def validate_font(font_path: Path) -> None:
    if not font_path.exists():
        fail(f"Font file not found: {font_path}")
    if not font_path.is_file():
        fail(f"Font path is not a file: {font_path}")


def build_background(slide_idx: int, style: Dict[str, object]) -> Image.Image:
    base_color = parse_hex_color(style["background"]["base"])
    gradient_strength = float(style["background"]["gradient_strength"])
    texture_density = float(style["background"]["texture_density"])

    image = Image.new("RGB", (WIDTH, HEIGHT), base_color)
    draw = ImageDraw.Draw(image)

    for y in range(HEIGHT):
        blend = y / float(HEIGHT - 1)
        delta_r = int(12 * blend * gradient_strength)
        delta_g = int(10 * blend * gradient_strength)
        delta_b = int(22 * blend * gradient_strength)
        accent = slide_idx * 2
        color = (
            min(255, base_color[0] + delta_r + accent),
            min(255, base_color[1] + delta_g),
            min(255, base_color[2] + delta_b + accent),
        )
        draw.line([(0, y), (WIDTH, y)], fill=color)

    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    px = overlay.load()
    seed = (slide_idx + 1) * 131
    for y in range(0, HEIGHT, 4):
        for x in range(0, WIDTH, 4):
            value = (x * 17 + y * 31 + seed * 13) % 100
            if value < int(texture_density * 100):
                alpha = 10 + (value % 5)
                px[x, y] = (255, 255, 255, alpha)

    image = Image.alpha_composite(image.convert("RGBA"), overlay).convert("RGB")
    return image


def wrap_text(
    draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_text_width: int
) -> List[str]:
    words = text.split()
    if not words:
        return [""]

    lines: List[str] = []
    current = words[0]

    for word in words[1:]:
        candidate = f"{current} {word}"
        width = draw.textbbox((0, 0), candidate, font=font)[2]
        if width <= max_text_width:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)

    final_lines: List[str] = []
    for line in lines:
        if draw.textbbox((0, 0), line, font=font)[2] <= max_text_width:
            final_lines.append(line)
            continue

        chunk = ""
        for ch in line:
            candidate = f"{chunk}{ch}"
            if draw.textbbox((0, 0), candidate, font=font)[2] <= max_text_width or not chunk:
                chunk = candidate
            else:
                final_lines.append(chunk)
                chunk = ch
        if chunk:
            final_lines.append(chunk)
    return final_lines


def measure_block(
    draw: ImageDraw.ImageDraw, lines: List[str], font: ImageFont.FreeTypeFont
) -> Tuple[int, int, int]:
    line_heights: List[int] = []
    max_width = 0
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        width = bbox[2] - bbox[0]
        height = bbox[3] - bbox[1]
        max_width = max(max_width, width)
        line_heights.append(height)

    spacing = max(10, int(font.size * LINE_SPACING_RATIO))
    total_height = sum(line_heights) + spacing * (len(lines) - 1)
    return max_width, total_height, spacing


def layout_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font_path: Path,
    max_text_width: int,
    safe_top: int,
    safe_text_height: int,
    safe_bottom_reserved: int,
    min_font_size: int,
    max_font_size: int,
) -> Tuple[ImageFont.FreeTypeFont, List[str], int, int]:
    for font_size in range(max_font_size, min_font_size - 1, -2):
        font = ImageFont.truetype(str(font_path), size=font_size)
        lines = wrap_text(draw, text, font, max_text_width)
        block_width, block_height, spacing = measure_block(draw, lines, font)
        if block_width <= max_text_width and block_height <= safe_text_height:
            y = safe_top + (safe_text_height - block_height) // 2
            y = max(safe_top, y)
            max_y = HEIGHT - safe_bottom_reserved - block_height
            y = min(y, max_y)
            return font, lines, y, spacing

    fail(
        "Could not fit text within safe margins. "
        "Try shorter slide copy or a font with narrower glyphs."
    )
    raise RuntimeError("Unreachable")


def draw_slide_text(image: Image.Image, text: str, font_path: Path, style: Dict[str, object]) -> None:
    safe_left = int(style["safe_margins"]["left"])
    safe_right = int(style["safe_margins"]["right"])
    safe_top = int(style["safe_margins"]["top"])
    safe_bottom_reserved = int(style["safe_margins"]["bottom_reserved"])
    max_text_width = WIDTH - safe_left - safe_right
    safe_text_height = HEIGHT - safe_top - safe_bottom_reserved
    text_color = parse_hex_color(style["text"]["color"])
    shadow_color = parse_hex_color(style["text"]["shadow_color"], alpha=140)
    min_font_size = int(style["text"]["min_size"])
    max_font_size = int(style["text"]["max_size"])

    draw = ImageDraw.Draw(image, "RGBA")
    font, lines, y, spacing = layout_text(
        draw,
        text,
        font_path,
        max_text_width,
        safe_top,
        safe_text_height,
        safe_bottom_reserved,
        min_font_size,
        max_font_size,
    )

    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        line_w = bbox[2] - bbox[0]
        line_h = bbox[3] - bbox[1]
        x = safe_left + (max_text_width - line_w) // 2

        for dx, dy in SHADOW_OFFSETS:
            draw.text((x + dx, y + dy), line, font=font, fill=shadow_color)
        draw.text((x, y), line, font=font, fill=text_color)
        y += line_h + spacing


def render_slides(slides: List[str], out_dir: Path, font_path: Path, style: Dict[str, object]) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    checksums: Dict[str, str] = {}
    for idx, slide_text in enumerate(slides, start=1):
        image = build_background(idx, style)
        draw_slide_text(image, slide_text, font_path, style)
        out_path = out_dir / f"slide_{idx:02d}.png"
        image.save(out_path, format="PNG", compress_level=9, optimize=False)
        checksums[out_path.name] = hashlib.sha256(out_path.read_bytes()).hexdigest()
        print(f"Wrote {out_path}")
    metadata_path = out_dir.parent / "_render_metadata.json"
    metadata = {
        "font_path": str(font_path),
        "font_sha256": hashlib.sha256(font_path.read_bytes()).hexdigest(),
        "style": style,
        "checksums": checksums,
    }
    metadata_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    args = parse_args()
    spec_path = Path(args.spec)
    out_dir = Path(args.out)
    font_path = Path(args.font)

    document = load_spec_document(spec_path)
    slides = load_spec(spec_path)
    style = merge_style(document.get("style"))
    validate_font(font_path)
    render_slides(slides, out_dir, font_path, style)


if __name__ == "__main__":
    main()
```

### src/python/verify_slides.py

```python
"""Verification helper for rendered TikTok intro slides."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ModuleNotFoundError:
    print(
        "Missing dependency: Pillow. Install with: python3 -m pip install pillow",
        file=sys.stderr,
    )
    sys.exit(1)


EXPECTED_FILES = [f"slide_{idx:02d}.png" for idx in range(1, 7)]
EXPECTED_SIZE = (1024, 1536)


def fail(message: str) -> None:
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(1)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Verify rendered slide PNG outputs.")
    parser.add_argument("--dir", required=True, help="Directory containing slide PNG files")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    slides_dir = Path(args.dir)
    if not slides_dir.exists() or not slides_dir.is_dir():
        fail(f"Slides directory not found: {slides_dir}")

    actual = sorted(path.name for path in slides_dir.glob("slide_*.png"))
    if actual != EXPECTED_FILES:
        fail(
            "Expected exactly these files: "
            f"{', '.join(EXPECTED_FILES)}. Found: {', '.join(actual) or '(none)'}"
        )

    for name in EXPECTED_FILES:
        path = slides_dir / name
        try:
            with Image.open(path) as img:
                if img.size != EXPECTED_SIZE:
                    fail(f"{name} has size {img.size}, expected {EXPECTED_SIZE}")
        except OSError as exc:
            fail(f"Could not open {name} as PNG: {exc}")

    print(
        f"OK: verified {len(EXPECTED_FILES)} slides in {slides_dir} at "
        f"{EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}"
    )


if __name__ == "__main__":
    main()
```

### tests/node/contract.test.mjs

```
import test from "node:test";
import assert from "node:assert/strict";

import { buildCaption } from "../../src/node/write-caption.mjs";
import { EXACT_SLIDES } from "../../src/node/render-slides.mjs";
import { todayISO } from "../../src/node/utils.mjs";
import { generateSlidesFromTopic } from "../../src/node/slide-copy.mjs";
import { loadPackagerSpec } from "../../src/node/packager-spec.mjs";

test("caption contract is exact", () => {
  const expected = `TCG prices look certain — until you zoom in.
JK Index is building the truth layer: clean IDs, real comps, market signals.
Follow if you want collector-first market intelligence. 👑🧱

#pokemon #tcg #cardcollecting #marketdata #startup`;
  assert.equal(buildCaption(), expected);
});

test("slide copy count is exactly six", () => {
  assert.equal(EXACT_SLIDES.length, 6);
});

test("todayISO returns local YYYY-MM-DD", () => {
  assert.match(todayISO(), /^\d{4}-\d{2}-\d{2}$/);
});

test("topic mode generates deterministic six lines", () => {
  const slides = generateSlidesFromTopic("Collector confidence");
  assert.equal(slides.length, 6);
  assert.equal(slides[0], "Collector confidence: why this matters now.");
});

test("context-aware caption includes CTA and hashtags", () => {
  const caption = buildCaption({
    template: "educational",
    topic: "Card grading",
    slides: generateSlidesFromTopic("Card grading"),
    ctaPack: "engagement-focused",
    hashtagPolicy: "general",
    locale: "en",
  });
  assert.match(caption, /Card grading/);
  assert.match(caption, /comment/i);
  assert.match(caption, /#/);
});

test("packager spec supports audience and locale", () => {
  const spec = loadPackagerSpec({
    topic: "Price signals",
    audience: "beginner",
    locale: "es",
    stylePreset: "default",
  });
  assert.equal(spec.audience, "beginner");
  assert.equal(spec.locale, "es");
  assert.equal(spec.slides.length, 6);
});
```

### tests/node/preflight.test.mjs

```
import test from "node:test";
import assert from "node:assert/strict";
import { runPreflightChecks } from "../../src/node/preflight-checks.mjs";

test("preflight passes safe payload", () => {
  assert.doesNotThrow(() =>
    runPreflightChecks({
      slides: ["one", "two", "three", "four", "five", "six"],
      caption: "safe caption",
    })
  );
});

test("preflight fails banned content", () => {
  assert.throws(
    () =>
      runPreflightChecks({
        slides: ["one", "buy now", "three", "four", "five", "six"],
        caption: "safe caption",
      }),
    /Preflight check failed/
  );
});
```

### tests/python/test_golden_render.py

```python
import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path


SLIDES = [
    "A deterministic golden test slide one.",
    "A deterministic golden test slide two.",
    "A deterministic golden test slide three.",
    "A deterministic golden test slide four.",
    "A deterministic golden test slide five.",
    "A deterministic golden test slide six.",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class GoldenRenderTests(unittest.TestCase):
    def test_render_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            spec = tmp_path / "spec.json"
            out_a = tmp_path / "a"
            out_b = tmp_path / "b"
            styles = ["default", "clean", "high-contrast"]
            for style in styles:
                spec.write_text(
                    json.dumps({"slides": SLIDES, "style": {"preset": style}}), encoding="utf-8"
                )

                font = Path("/System/Library/Fonts/Supplemental/Arial.ttf")
                if not font.exists():
                    self.skipTest("System font not available for golden render test.")

                cmd = [
                    "python3",
                    "scripts/render_slides_pillow.py",
                    "--spec",
                    str(spec),
                    "--out",
                    str(out_a),
                    "--font",
                    str(font),
                ]
                subprocess.run(cmd, check=True)
                cmd[5] = str(out_b)
                subprocess.run(cmd, check=True)

                for idx in range(1, 7):
                    file_name = f"slide_{idx:02d}.png"
                    hash_a = sha256(out_a / file_name)
                    hash_b = sha256(out_b / file_name)
                    self.assertEqual(hash_a, hash_b, msg=f"mismatch for {style} {file_name}")


if __name__ == "__main__":
    unittest.main()
```

### tests/python/test_render_contract.py

```python
import json
import tempfile
import unittest
from pathlib import Path

from src.python.render_slides_pillow import load_spec


class RenderContractTests(unittest.TestCase):
    def test_load_spec_accepts_exactly_six_slides(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            path = Path(tmp_dir) / "spec.json"
            slides = [f"slide {idx}" for idx in range(6)]
            path.write_text(json.dumps({"slides": slides}), encoding="utf-8")

            loaded = load_spec(path)
            self.assertEqual(loaded, slides)


if __name__ == "__main__":
    unittest.main()
```

### tests/python/test_verify_contract.py

```python
import unittest

from src.python.verify_slides import EXPECTED_FILES, EXPECTED_SIZE


class VerifyContractTests(unittest.TestCase):
    def test_expected_files_and_size_contract(self):
        self.assertEqual(len(EXPECTED_FILES), 6)
        self.assertEqual(EXPECTED_FILES[0], "slide_01.png")
        self.assertEqual(EXPECTED_FILES[-1], "slide_06.png")
        self.assertEqual(EXPECTED_SIZE, (1024, 1536))


if __name__ == "__main__":
    unittest.main()
```

