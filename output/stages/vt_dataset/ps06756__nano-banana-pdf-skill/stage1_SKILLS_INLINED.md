---
name: nano-pdf-edit
description: Edit PDF files visually using natural language with the nano-pdf CLI tool, powered by Google's Gemini 3 Pro Image (Nano Banana). Use this skill whenever the user wants to edit, modify, or update PDF slides or pages using AI — including fixing typos, updating charts/graphs, changing colors or branding, adding new slides, modifying text, or making any visual change to a PDF deck or report. Also trigger when the user mentions "nano-pdf", "nano pdf", "edit my pdf", "update my slides", "fix my deck", or wants AI-powered changes to PDF content. Even if the user just says "change the title on page 3" or "fix the typo on slide 5" for a PDF file, this skill applies. Do NOT use for extracting text, merging/splitting PDFs, filling forms, or other non-visual PDF operations.
version: 1.0.1
metadata:
   openclaw:
      requires:
         env:
            - GEMINI_API_KEY
         bins:
            - python3
      primaryEnv: GEMINI_API_KEY
      emoji: "📄"
      homepage: https://github.com/ps06756/nano-banana-pdf-skill
---

# Nano PDF Editing Skill

Edit PDF files with natural language prompts using the **nano-pdf** CLI tool.

Nano-PDF converts PDF pages to images, sends them to Google's Gemini 3 Pro Image with your edit instructions, then stitches the AI-edited pages back into the PDF — preserving searchable text via OCR re-hydration.

**Source**: https://github.com/gavrielc/Nano-PDF

## Prerequisites

Before running any nano-pdf command, ensure the following dependencies are installed. If any are missing, install them before proceeding:

1. **nano-pdf** — `pip install nano-pdf` (or use `uvx nano-pdf` to run without installing)
2. **poppler** — PDF-to-image rendering (`brew install poppler` on macOS / `sudo apt-get install poppler-utils` on Linux)
3. **tesseract** — OCR for text layer restoration (`brew install tesseract` on macOS / `sudo apt-get install tesseract-ocr` on Linux)
4. **GEMINI_API_KEY** — A **paid** Google Gemini API key (free tier does not support image generation). Get one at https://aistudio.google.com/api-keys — then `export GEMINI_API_KEY="your_key"`

## Two Commands

### `nano-pdf edit` — Modify existing pages

```bash
nano-pdf edit <file.pdf> <page> "<prompt>" [<page> "<prompt>" ...] [options]
```

Pages are 1-indexed. Multiple page+prompt pairs can be provided and are processed in parallel.

### `nano-pdf add` — Insert new AI-generated slides

```bash
nano-pdf add <file.pdf> <position> "<prompt>" [options]
```

Position 0 inserts at the beginning. The new slide automatically matches the visual style of the existing deck. Document context is enabled by default for `add`.

## Options Reference

For full details on all available flags, read `references/options.md` in this skill directory.

Key flags:
- `--output "new.pdf"` — Output filename (default: `edited_<original>.pdf`)
- `--resolution "4K"` — `4K` (default), `2K`, or `1K`
- `--style-refs "1,5"` — Pages to use as style references
- `--use-context` / `--no-use-context` — Include full PDF text as model context
- `--disable-google-search` — Prevent model from using Google Search

## Workflow

When a user asks to edit a PDF:

1. **Check dependencies** — Ensure nano-pdf, poppler, tesseract, and GEMINI_API_KEY are available. If any are missing, tell the user what to install and stop.
2. **Identify the edit** — Determine which page(s) need changes and what the prompt should be
3. **Choose the right command** — `edit` for modifying existing pages, `add` for inserting new ones
4. **Pick appropriate options**:
   - Use `--style-refs` if the user wants a specific visual style from certain pages
   - Use `--use-context` when editing multiple pages that need to be consistent
   - Use `--resolution "2K"` if speed matters more than quality
5. **Run nano-pdf** and present the output PDF to the user

## Prompt Writing Tips

The quality of the edit depends heavily on the prompt. Follow these guidelines:

- **Be specific**: "Change the title from 'Overview' to 'Q3 Summary'" beats "update the title"
- **Reference visible elements**: "The bar chart on the left side" helps the model locate what to change
- **One focused change per prompt**: For complex edits, use multiple page+prompt pairs
- **Mention what to preserve**: "Keep the layout the same but change the header color to blue"
- **Use style refs for consistency**: When updating branding across pages, point at a reference page

## Examples

For a comprehensive set of examples covering common use cases (typos, charts, branding, adding slides, batch edits), read `references/examples.md` in this skill directory.

Quick reference:

```bash
# Fix a typo on page 3
nano-pdf edit report.pdf 3 "Fix 'recieve' to 'receive'"

# Update chart data
nano-pdf edit deck.pdf 12 "Update the revenue chart to show Q3 at $2.5M"

# Multi-page branding update
nano-pdf edit slides.pdf \
  1 "Change header background to dark blue, text to white" \
  2 "Update the logo to show 'NewCorp' instead of 'OldCorp'" \
  --style-refs "1" --output branded.pdf

# Add a new title slide at the beginning
nano-pdf add deck.pdf 0 "Title slide: 'Annual Review 2025' with subtitle 'Building the Future'"

# Add a summary slide after page 5 using document context
nano-pdf add deck.pdf 5 "Summary slide with key takeaways as bullet points"
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `Missing system dependencies` | Install missing deps (see Prerequisites above), restart terminal |
| `GEMINI_API_KEY not found` | `export GEMINI_API_KEY="your_key"` |
| `PAID API key required` | Enable billing at https://aistudio.google.com/api-keys |
| Style mismatch | Use `--style-refs "1,3"` pointing at pages with desired style |
| Slow processing | Use `--resolution "2K"` or `"1K"` |
| Bad OCR / text layer | Use `--resolution "4K"` for better OCR accuracy |
| Model ignores part of prompt | Break into smaller, focused edits across multiple runs |

## [Additional Markdown]

### README.md

# nano-pdf-edit

A Claude Code / Codex CLI skill for editing PDF files with natural language using [Nano-PDF](https://github.com/gavrielc/Nano-PDF), powered by Google's Gemini 3 Pro Image (Nano Banana).

## What This Skill Does

When you ask your AI coding agent to edit a PDF — fix a typo, update a chart, change branding, add a slide — this skill teaches it how to use the `nano-pdf` CLI tool to do it. The agent will:

1. Verify dependencies are installed
2. Construct the right `nano-pdf` command with appropriate flags
3. Run the edit and return the modified PDF

## Installation

### Claude Code (personal — available in all projects)

```bash
git clone https://github.com/ps06756/nano-banana-pdf-skill.git ~/.claude/skills/nano-pdf-edit
```

### Claude Code (project-scoped)

```bash
cd your-project
git clone https://github.com/ps06756/nano-banana-pdf-skill.git .claude/skills/nano-pdf-edit
```

### OpenAI Codex CLI

```bash
git clone https://github.com/ps06756/nano-banana-pdf-skill.git ~/.codex/skills/nano-pdf-edit
```

## Prerequisites

The skill will check these for you, but you'll need:

- **nano-pdf**: `pip install nano-pdf`
- **poppler**: `brew install poppler` (macOS) / `sudo apt-get install poppler-utils` (Linux)
- **tesseract**: `brew install tesseract` (macOS) / `sudo apt-get install tesseract-ocr` (Linux)
- **GEMINI_API_KEY**: A paid Google Gemini API key — `export GEMINI_API_KEY="your_key"`
  - Get one at https://aistudio.google.com/api-keys
  - Free tier does **not** support image generation

## Usage

Once installed, just ask your agent naturally:

> "Fix the typo on page 3 of pitch_deck.pdf — it says 'recieve' instead of 'receive'"

> "Update the chart on slide 8 to show Q3 revenue at $2.5M"

> "Add a new title slide at the beginning of my deck"

> "Change the header color to dark blue across slides 1, 3, and 5"

The skill triggers automatically when the agent detects you want to visually edit a PDF.

## Repo Structure

```
nano-pdf-edit/
├── SKILL.md              # Main skill file (loaded by the agent)
├── scripts/
│   └── check_deps.sh     # Dependency verification script
├── references/
│   ├── options.md         # Full CLI options reference
│   └── examples.md        # Comprehensive usage examples
├── evals/
│   └── evals.json         # Test cases for skill evaluation
├── LICENSE
└── README.md
```

## How Nano-PDF Works Under the Hood

1. **Page Rendering** — Converts target PDF pages to images via Poppler
2. **Style References** — Optionally sends reference pages so the model understands fonts, colors, layout
3. **AI Generation** — Sends images + natural language prompt to Gemini 3 Pro Image
4. **OCR Re-hydration** — Tesseract restores the searchable text layer
5. **PDF Stitching** — Replaces original pages with edited versions

Text remains selectable and searchable in the output PDF.

## Key Commands

```bash
# Edit existing pages
nano-pdf edit file.pdf 3 "Fix the typo" 5 "Update the chart" --resolution "4K"

# Add new slides
nano-pdf add file.pdf 0 "Title slide with 'Q3 Review'"

# With style references and context
nano-pdf edit file.pdf 1 "Update branding" --style-refs "2,3" --use-context
```

## Dependencies

- **Nano-PDF** by [gavrielc](https://github.com/gavrielc/Nano-PDF) — the CLI tool that does the heavy lifting
- **Gemini 3 Pro Image** (Nano Banana) by Google DeepMind — the AI model powering the edits

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ps06756",
  "slug": "nano-banana-pdf-skill",
  "displayName": "nano-banana-pdf-edit",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771711357420,
    "commit": "https://github.com/openclaw/skills/commit/84cc3ada94f4f474c84ce242c17c49e2789f4de9"
  },
  "history": []
}
```

