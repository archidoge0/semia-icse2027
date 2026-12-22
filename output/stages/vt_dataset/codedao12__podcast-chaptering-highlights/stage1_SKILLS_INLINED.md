---
name: podcast-chaptering-highlights
description: Create chapters, highlights, and show notes from podcast audio or transcripts. Use when a user wants chapter markers, highlight clips, or show-note drafts without publishing or distribution actions.
---

# Podcast Chaptering and Highlights

## Goal
Produce podcast chapter markers and highlight suggestions with concise show notes.

## Best fit
- Use when the user provides audio files or transcripts.
- Use when the user wants chapter timestamps and titles.
- Use when the user needs highlight clip ideas and show notes.

## Not fit
- Avoid when the user asks to publish or upload to hosting platforms.
- Avoid when rights or consent are unclear.
- Avoid when audio quality is too poor to segment.

## Quick orientation
- `references/overview.md` for workflow and quality bar.
- `references/auth.md` for access and token handling.
- `references/endpoints.md` for optional integrations and templates.
- `references/webhooks.md` for async event handling.
- `references/ux.md` for intake questions and output formats.
- `references/troubleshooting.md` for common issues.
- `references/safety.md` for safety and privacy guardrails.

## Required inputs
- Audio file path or transcript.
- Target chapter format (MM:SS or HH:MM:SS).
- Preferred chapter length range.
- Show description and guest details if available.

## Expected output
- Chapter markers with timestamps and titles.
- Highlight clip suggestions with timestamps.
- Show notes draft with key links or topics.
- Optional social post drafts.

## Operational notes
- Keep chapters aligned to topic shifts.
- Ensure titles are concise and descriptive.
- Provide drafts only; do not publish or upload.

## Security notes
- Treat audio content as private unless told otherwise.
- Avoid sharing raw audio beyond the workspace.

## Safe mode
- Analyze and draft chapters, highlights, and notes only.
- No publishing or distribution actions.

## Sensitive ops
- Uploading or publishing audio is out of scope.

## [Additional Markdown]

### references/auth.md

# Auth

- No auth needed for offline audio.
- If hosting access is requested, require explicit approval and do not upload.

### references/endpoints.md

# Endpoints

- Optional: transcription services or audio analysis tools.
- Do not call hosting APIs unless explicitly requested and approved.

### references/overview.md

# Overview

## Segmentation workflow

- Identify topic shifts and transitions.
- Mark chapter boundaries with timestamps.
- Draft concise chapter titles.

## Highlight selection

- Pick moments with strong narrative or insight.
- Keep highlight clips self-contained.

## Output bundle

- Chapter list with timestamps and titles.
- Highlight list with timestamps and rationale.
- Show notes draft.

### references/safety.md

# Safety

- Confirm rights to publish excerpts.
- Avoid sharing personal or sensitive information.
- No publishing actions.

### references/troubleshooting.md

# Troubleshooting

- If audio is noisy, request a transcript.
- If chapters are too many, merge adjacent segments.
- If topics repeat, consolidate into one chapter.

### references/ux.md

# UX

## Intake questions

- What timestamp format do you prefer?
- How long should chapters be?
- Are there sponsors or sections that need labels?

## Output format

```
Chapter 01
Start: 00:00
Title: ...
Summary: ...

Highlight
Start: 12:34
End: 13:45
Reason: ...
```

### references/webhooks.md

# Webhooks

- Optional: transcription completion events.
- Validate payloads and associate with the correct episode.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codedao12",
  "slug": "podcast-chaptering-highlights",
  "displayName": "Podcast Chaptering Highlights",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770630834139,
    "commit": "https://github.com/openclaw/skills/commit/36bba6ec9f56915f29e0622f0b863e585b800e72"
  },
  "history": []
}
```

