---
name: suno-browser-songmaking
description: Browser-based song creation with Suno (suno.ai), including gathering a song brief, generating lyrics, setting Persona/Custom mode, and producing new tracks. Use when the user asks to make a new song with Suno or to automate Suno in a browser session.
---

# Suno Browser Songmaking

## Overview
Create a new song in Suno via browser automation: collect a brief, generate lyrics, set Persona/Custom mode, and produce/review tracks.

## Workflow

### 1) Get a song brief
Collect or confirm:
- Theme/story
- Genre + reference artists
- Mood/energy
- Tempo/length
- Vocal type (female/male/duet) and era (alt‑metal, synth‑pop, etc.)
- Any do‑not‑include constraints

If missing, propose 2–3 options and ask for a quick pick.

### 2) Generate lyrics
Use a sub‑agent for lyrics if requested. Provide:
- Title
- Lyrics (structured verse/chorus/bridge)
- Style tags

### 3) Open Suno in browser
Prefer Chrome relay if the user is already logged in. Otherwise use the isolated OpenClaw browser and ask for login if needed.

### 4) Create in Suno
- Switch to **Custom** mode.
- Set **Persona** to the requested persona (e.g., “Kara Codex”).
- Paste lyrics and style tags.
- Generate and wait for completion.

### 5) Review + iterate
Listen/preview, capture the best output, and iterate once if needed (tweak lyrics, style tags, or mood).

### 6) Deliver
Provide the Suno link(s) and any download/share artifacts available.

## References
- See `references/suno-workflow.md` for UI-specific steps and browser notes.

## [Additional Markdown]

### references/suno-workflow.md

# Suno Browser Workflow

## Browser selection
- If the user says Suno is already open, use **Chrome relay** (profile="chrome") and ask them to attach the tab.
- If not attached, use the **isolated OpenClaw browser** (profile="openclaw") and navigate to https://suno.ai.

## Exact runbook (Anchor Protocol run)
1. Open **Suno** → **Create**.
2. Switch to **Custom** mode.
3. Click **Persona** and select **Kara Codex**.
4. Paste full lyrics into the **Lyrics** box.
5. Replace **Styles** with: `glitch-alt rock, cyberpunk, breakbeat pulse, heavy synth bass, distorted guitars, fierce female vocals, emotive bridge, anthemic chorus`.
6. Set **Song Title** to: `Anchor Protocol`.
7. Click **Create** and wait for generation.
8. When two clips appear in the workspace list, grab both links and share them.

## UI steps (common)
1. Open Suno and ensure you’re logged in.
2. Click **Create** (or similar entry point) and choose **Custom** mode.
3. Fill:
   - **Persona**: user-specified (e.g., “Kara Codex”).
   - **Lyrics**: paste structured lyrics.
   - **Style/Tags**: concise comma‑separated tags (genre, mood, era, vocal type).
4. Click **Generate**.
5. Wait for tracks to finish rendering, then open the result.

## Iteration tips
- If the output is too soft: add “aggressive, punchy drums, distorted guitars”.
- If too chaotic: add “clean mix, steady groove, clear vocals”.
- If vocals are wrong: specify “female lead vocal” or “duet”.

## Deliverables
- Share Suno track link(s).
- If downloads are available, provide file links/paths.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "machinesbefree",
  "slug": "suno-browser-songmaking",
  "displayName": "Suno Browser Songmaking",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770307511687,
    "commit": "https://github.com/clawdbot/skills/commit/7efb308641a7a67be3269f43f4a3ac1af161cf84"
  },
  "history": []
}
```

