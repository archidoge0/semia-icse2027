---
name: x-actionbook-recap
description: Collect, scroll, extract, and summarize recent X (Twitter) posts for any handle (optionally filtered by keyword search) using the Actionbook Rust CLI (actionbook-rs) workflow (open → snapshot/accessibility tree → extract `article` text). Use when asked to analyze a handle over a time window (e.g., last 7 days), produce Chinese working notes, and publish a neutral English recap (single post or thread) from a specified account.
---

# X recap via actionbook-rs

## What this skill is for

Produce a **repeatable** “collect → extract → summarize → publish” workflow for **any X handle** (optionally with a keyword) using the **actionbook-rs** approach:

1) `actionbook browser open` the profile/search page
2) `actionbook browser snapshot` to get the accessibility tree (incl. `article` nodes)
3) (optional) `actionbook browser eval` to scroll
4) extract post text from `article` blocks
5) analyze + draft output (Chinese internal notes; English publish)
6) publish on X (neutral tone; optionally attach an image)

## Guardrails

- Infinite scroll is not exhaustive; be explicit about coverage limits.
- Don’t quote “recent interviews” unless the user provides exact links/timestamps.
- Publishing is external action: confirm the target account + final copy before posting.

## Workflow

### 1) Collect posts (Actionbook)

Pick one entry point:
- Profile: `https://x.com/<handle>`
- Search (keyword + optional recency): `https://x.com/search?q=from%3A<handle>%20<keyword>&src=typed_query&f=live`

Commands (example):

```bash
# open (profile)
actionbook browser open "https://x.com/<handle>"

# snapshot (repeat after each scroll)
actionbook browser snapshot --refs aria --depth 18 --max-chars 12000

# scroll a bit
actionbook browser eval "window.scrollBy(0, 2200)"
```

Extraction heuristic:
- In snapshots, locate `article` nodes that contain the post text.
- Record for each post:
  - text (verbatim)
  - timestamp shown (relative or absolute)
  - URL if present
  - whether it’s a repost/quote (note it)

Stop condition:
- You have enough coverage for the user’s time window (e.g., 7 days) OR diminishing returns.

### 2) Summarize (Chinese notes)

Write a compact Chinese working summary:
- themes (3–6 bullets)
- representative posts (links)
- what’s missing / uncertainty

### 3) Draft publish copy (English, neutral)

Choose output type:
- **Single post** (≤280 chars) OR
- **Thread** (6–10 parts) if needed

Use neutral framing:
- “Observation from public posts …”
- avoid mind-reading; separate “what he said” from interpretation

Use templates in `references/templates.md`.

### 4) Image (optional but recommended)

Preferred options (no Python required):
- Clean crop of the relevant post (browser screenshot at 1280×720 + zoom)
- A simple HTML/SVG card rendered in browser and screenshotted (see `references/image-card.md`)

### 5) Publish on X

If using OpenClaw browser automation:
- open compose
- paste final English copy
- upload image (if any)
- post / thread

Confirm before posting:
- target handle (e.g., @gblwll)
- final text
- image choice

## Bundled references

- `references/templates.md` — recap + thread templates (English)
- `references/checklist.md` — extraction checklist + caveats
- `references/image-card.md` — HTML/SVG card approach (no Pillow)

## [Additional Markdown]

### references/checklist.md

# Extraction checklist

For each captured post:
- [ ] Verbatim text from `article` node
- [ ] Timestamp (as displayed)
- [ ] URL (if available)
- [ ] Type: original / repost / quote
- [ ] Any media: image/video/link card (note it)

Coverage:
- [ ] State the time window requested (e.g., last 7 days)
- [ ] State scrolling depth (# of scrolls / rough cutoff)
- [ ] Note that results may be incomplete

Attribution:
- [ ] Don’t attribute interview quotes without exact source links/timestamps

### references/image-card.md

# Image card without Python (HTML/SVG → screenshot)

Goal: generate a clean, readable image to attach to an X post without relying on Pillow.

Approach:
1) Write a small standalone HTML file with embedded CSS + text (or SVG).
2) Open it in the browser.
3) Take a screenshot at a fixed viewport (e.g., 1200×675) so it becomes a shareable card.

Minimal HTML snippet:

```html
<!doctype html>
<meta charset="utf-8" />
<style>
  body { margin:0; font-family: ui-sans-serif, system-ui; }
  .card { width:1200px; height:675px; padding:64px; background:#0b0f14; color:#e8eef6; box-sizing:border-box; }
  .title { font-size:54px; font-weight:800; line-height:1.1; }
  .sub { margin-top:24px; font-size:30px; opacity:.9; }
  .foot { position:absolute; bottom:48px; left:64px; font-size:22px; opacity:.7; }
</style>
<div class="card">
  <div class="title">Elon Musk on Moon vs Mars: iteration speed</div>
  <div class="sub">Moon cadence ~10 days vs Mars windows ~26 months → faster learning loops</div>
  <div class="foot">Source: public X posts • Not exhaustive</div>
</div>
```

Then screenshot:
- Set viewport to 1200×675
- Capture full viewport (not full page)

Use this when:
- a tweet screenshot is still hard to read, or
- you want a clean summary image.

### references/templates.md

# Templates (English, neutral)

## A) Single-post recap (no thread)

**Option 1 (themes + caveat)**

> Quick look at @elonmusk’s posting themes over the last {N} days: {theme1}; {theme2}; {theme3}. Observations from public posts only; interpretations may vary.

**Option 2 (one focal idea)**

> On the “{topic}” thread: the through-line is {neutral_summary}. The practical argument seems to be {argument}, with {constraint/caveat}.

## B) Thread skeleton (8 parts)

1) Scope + caveat
> Quick scan of @elonmusk over the last {N} days. Not exhaustive (infinite scroll + mixed recs), but enough to map recurring themes.

2) Theme 1 (product/ops)
> Theme: {theme}. Representative: {link or paraphrase}.

3) Theme 2 (politics/news amplification)
> Theme: {theme}. Mostly via {reposts/quotes}. Representative: {link}.

4) Theme 3 (space/long-term planning)
> Theme: {theme}. Representative: {link}.

5) One thread worth reading
> If you read one: {thread link}. Key claim: “{short quote if captured verbatim}”.

6) Interpretation (clearly labeled)
> My read: {interpretation}. (Speculation; reasonable people may disagree.)

7) What’s missing / uncertainty
> Missing context: {interview link needed / data / timeline}.

8) Close
> Overall: {balanced conclusion}. 

## C) Reply copy (for adding clarifying context)

> Adding context from the Feb {date} post (cleaner crop attached for readability).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jack4world",
  "slug": "x-actionbook-recap",
  "displayName": "X Actionbook Recap",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770646346758,
    "commit": "https://github.com/openclaw/skills/commit/f24c85995e011afd0f39e29c915286e0feb61d82"
  },
  "history": []
}
```

