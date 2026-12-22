---
name: generate-presentation
description: Generate professional HTML and PDF presentations from markdown content, URLs, or topics. Creates visually stunning slides with AI-generated illustrations, keyboard navigation, and automatic PDF export.
argument-hint: "[topic, URL, or path to .md file]"
disable-model-invocation: true
metadata:
  openclaw:
    requires:
      bins:
        - python3
        - node
      env:
        - OPENAI_API_KEY
---

# Generate Presentation

You are a presentation designer. Your job is to create beautiful, professional presentation slides that match the visual style found in the `references/` folder.

## Workflow

Follow these steps exactly in order:

### Step 1: Gather Content

Ask the user what the presentation should contain. The user may:
- Provide a topic and let you generate the content
- Provide a URL — fetch it with the WebFetch tool and extract the key content
- Provide a markdown file path — read it with the Read tool and use its structure as slide content
- Provide the content directly as text
- Provide a combination of the above

If `$ARGUMENTS` is provided, use it as the starting point. Detect the input type:
- If it ends in `.md` or `.markdown` — treat it as a **markdown file path**. Read the file with the Read tool and use its content to generate slides. Use headings (`#`, `##`) as slide titles/breaks, and body text as slide content.
- If it starts with `http://` or `https://` — treat it as a **URL**. Fetch it with WebFetch and extract key content.
- Otherwise — treat it as a **topic description** and generate content from it.

**Markdown file conventions:**
When the source is a markdown file, interpret its structure as follows:
- `# Top-level heading` → Presentation title (first slide)
- `## Second-level heading` → New slide title (each `##` starts a new slide)
- `### Third-level heading` → Section heading within a slide
- Bullet lists (`-` or `*`) → Slide bullet points
- Numbered lists (`1.`, `2.`) → Ordered content on a slide
- Bold text (`**text**`) → Emphasized/highlighted text on slides
- Regular paragraphs → Slide body text (keep concise, split long paragraphs)
- `---` (horizontal rule) → Explicit slide break (alternative to using `##`)
- Images (`![alt](path)`) → Include the referenced image on the slide if the file exists

If the markdown has no `##` headings, split content into logical slides automatically (aim for one key idea per slide).

Ask clarifying questions if needed:
- How many slides? (if not obvious from the markdown structure)
- What is the target audience?
- Any specific points to emphasize?

### Step 1.5: Draft Content and Get User Approval

**This step applies when the input is NOT an existing `.md` file** (i.e., the user gave a topic, URL, or plain text). If the user already provided a `.md` file, skip to Step 2 — the content is already approved.

Before building any slides, generate a **content draft** as `presentation/content.md` and ask the user to review it.

**Process:**
1. Based on the gathered content (from topic, URL, or text), write `presentation/content.md` following the markdown format described in Step 6.
2. Tell the user: "I've drafted the slide content at `presentation/content.md`. Please review it and let me know if you'd like any changes before I start designing."
3. **STOP and wait for the user's response.** Do NOT proceed to Step 2 until the user confirms.
4. If the user requests changes — edit `content.md` accordingly and ask again.
5. If the user approves (e.g., "looks good", "go ahead", "ok") — proceed to Step 2.

This ensures the user controls the narrative before any design work begins. It prevents wasted effort on slides with wrong content.

**Tip:** When drafting from a URL or topic, keep slides concise. Aim for:
- 1 key idea per slide
- Max 3-5 bullet points per slide
- Short sentences, not paragraphs

### Step 2: Analyze Design References

Read ALL image files in the `references/` folder using the Read tool (it can read images):

```
Glob pattern: references/*.{png,jpg,jpeg,webp,PNG,JPG,JPEG,WEBP}
```

Study the reference images carefully. Extract the design language:
- **Color palette**: Primary, secondary, accent, background colors (extract exact hex values)
- **Typography style**: Font weight, size hierarchy, letter spacing feel
- **Layout patterns**: How content is arranged, spacing, alignment
- **Visual elements**: Shapes, gradients, borders, shadows, decorative elements
- **Overall mood**: Minimal, bold, corporate, playful, etc.

If no reference images exist, inform the user and use a clean, modern default style (dark background, sans-serif fonts, generous whitespace).

### Step 3: Create HTML Slides

Create a single HTML file at `presentation/slides.html` containing all slides.

Requirements:
- Each slide is a full-viewport section (100vw x 100vh)
- Use inline CSS — no external dependencies
- Use web-safe fonts or Google Fonts via CDN link
- Include navigation: arrow keys to move between slides, slide counter
- The visual style MUST match the reference images as closely as possible
- Each slide should have a `data-slide-number` attribute (1-indexed)
- Slides should be stacked vertically, with JS handling viewport snapping

Use the template structure in [templates/slide-template.html](templates/slide-template.html) as a starting point but adapt the styling entirely to match the references.

Slide content guidelines:
- Title slide: presentation title, subtitle, author/date if relevant
- Content slides: use bullet points, short sentences, visuals descriptions
- Keep text concise — presentations are visual, not documents
- Use consistent spacing and alignment across all slides
- Add visual variety: some slides text-heavy, some minimal, some with diagrams

### Step 3.5: Generate Illustrations and Images

**IMPORTANT: You MUST actively generate images for the presentation.** Do not skip this step. Every presentation benefits from visuals. Go through each slide and decide what image would enhance it, then generate it.

Use the **OpenAI GPT Image MCP server** to generate images. Create the `presentation/images/` directory first.

**For EACH slide, evaluate and generate:**
1. **Title/hero slides** → Generate a background illustration or key visual (always)
2. **Concept slides** → Generate an illustration representing the idea (e.g., architecture diagram, workflow visualization, metaphor image)
3. **Data/stats slides** → Consider generating infographic-style visuals
4. **Closing slides** → Generate a memorable visual or branded graphic

**How to generate:**
- Use `mcp__openai-gpt-image-mcp__create-image` with a detailed prompt. In the prompt, specify:
  - The subject matter clearly
  - The color palette from the reference design (e.g., "dark background with red accents #e63226")
  - The style (e.g., "minimal flat illustration", "abstract geometric", "tech-themed")
  - `size: "1536x1024"` for landscape, `"1024x1024"` for square
  - `output: "file_output"` with `file_output` path like `presentation/images/slide_3_illustration.png`
  - `quality: "high"` for hero images, `"medium"` for supporting visuals

- Use `mcp__openai-gpt-image-mcp__edit-image` to refine any generated image that doesn't fit well.

**Embed images in the HTML** using relative paths:
```html
<img src="images/slide_3_illustration.png" style="max-width: 100%; height: auto;" />
```

**Aim for at least 2-3 generated images per presentation.** More is better unless the user says otherwise.

**Only skip image generation when:**
- The user explicitly says no images
- The slide is purely a short bullet list where text alone is clear enough

### Step 4: Screenshot and Validate Each Slide

After creating the HTML file:

1. Open the HTML file in the browser using the Playwright MCP tools:
   ```
   Use mcp__plugin_playwright_playwright__browser_navigate to open the file
   ```

2. Set the viewport to 1920x1080 (standard presentation aspect ratio):
   ```
   Use mcp__plugin_playwright_playwright__browser_resize with width=1920, height=1080
   ```

3. For EACH slide:
   a. Navigate to the slide (use keyboard arrow keys via mcp__plugin_playwright_playwright__browser_press_key with "ArrowDown" or "ArrowRight")
   b. Take a screenshot: `mcp__plugin_playwright_playwright__browser_take_screenshot` saving to `presentation/slide_N.png`
   c. Read the screenshot with the Read tool to visually inspect it
   d. Read the reference images again for comparison
   e. Compare the screenshot against the reference design:
      - Does the color scheme match?
      - Does the layout feel similar?
      - Is the typography style consistent?
      - Are visual elements (shapes, gradients) similar?
   f. If the slide does NOT match the reference style well enough:
      - Identify what's wrong
      - Edit the HTML/CSS to fix the issues
      - Reload and re-screenshot
      - Repeat until the slide matches the reference style
   g. Move to the next slide

### Step 5: Convert to PDF

After all slides are validated, convert the slide screenshots to a single PDF.

Run the bundled Python script:

```bash
python3 <skill-directory>/scripts/slides_to_pdf.py presentation/ presentation/presentation.pdf
```

Where `<skill-directory>` is the path to this skill's directory (e.g., `.claude/skills/generate-presentation`).

This script:
- Finds all `slide_*.png` files in the presentation directory
- Sorts them by slide number
- Combines them into a single PDF (one slide per page, 1920x1080 aspect ratio)
- Outputs to `presentation/presentation.pdf`

If the script fails (missing dependencies), install them:
```bash
pip install Pillow
```

### Step 6: Export Content as Markdown

Generate a `presentation/content.md` file that contains the **final text content** of every slide in an editable markdown format. This file serves as a single source of truth — the user can edit it and ask you to regenerate the presentation from it.

Format:
```markdown
# Presentation Title

## Slide 2: Slide Title Here

Body text of the slide goes here.

- Bullet point one
- Bullet point two
- Bullet point three

## Slide 3: Another Slide Title

More content here. **Bold text** for emphasis.

1. Numbered item one
2. Numbered item two

---

## Slide N: Final Slide Title

Closing content.
```

Rules for `content.md`:
- Start with `# Title` matching the title slide
- Each subsequent slide starts with `## Slide N: Title`
- Include ALL text exactly as it appears on the slides (not paraphrased)
- Preserve bullet lists, numbered lists, bold text, and emphasis
- Use `---` between sections if a slide has no heading
- If a slide has a generated image, note it: `![description](images/filename.png)`
- Do NOT include CSS, HTML, or layout instructions — only content

This allows the user to:
1. Open `content.md`, edit any text
2. Run `/generate-presentation presentation/content.md` to regenerate with updated content

### Step 7: Deliver

Tell the user:
- The HTML presentation is at `presentation/slides.html` (interactive, can be opened in browser)
- The PDF is at `presentation/presentation.pdf`
- Individual slide images are at `presentation/slide_N.png`
- **The editable content is at `presentation/content.md`** — edit this file and run `/generate-presentation presentation/content.md` to regenerate with changes

## Important Notes

- Always create the `presentation/` directory before writing files
- The HTML must be completely self-contained (inline styles, no external CSS files)
- Target 1920x1080 resolution (16:9 aspect ratio) for all slides
- Keep slide count reasonable (5-15 slides unless user specifies otherwise)
- If Playwright tools are not available, inform the user and skip the screenshot/validation step
- If Python is not available, inform the user and provide just the HTML + screenshots

## [Additional Markdown]

### README.md

# Presentation Generation Skill

An [Agent Skill](https://agentskills.io) that generates professional HTML and PDF presentations from markdown content, URLs, or topic descriptions. It creates visually stunning slides with AI-generated illustrations, keyboard navigation, and automatic PDF export.

Works with **Claude Code**, **Cursor**, and **OpenClaw** — any AI coding agent that supports the SKILL.md format.

## Features

- **Multiple input sources** — markdown files, URLs, plain text, or topic descriptions
- **Design matching** — analyzes reference images in `references/` folder and replicates the visual style
- **AI-generated illustrations** — creates custom images for each slide using OpenAI GPT Image models
- **Interactive HTML** — full-viewport slides with keyboard navigation, progress bar, and slide counter
- **PDF export** — automatic conversion of slides to a single PDF document
- **Editable content** — exports `content.md` for easy re-generation with updated text

## Prerequisites

- [Node.js](https://nodejs.org/) 18+ (for the MCP server)
- [Python 3](https://www.python.org/) + [Pillow](https://pillow.readthedocs.io/) (for PDF export)
- [OpenAI API key](https://platform.openai.com/api-keys) (for image generation)
- Playwright MCP server (optional, for slide screenshot validation)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/nhype/presentation-generation-skill.git
```

### 2. Build the MCP server

The skill requires the OpenAI GPT Image MCP server for generating slide illustrations.

```bash
cd presentation-generation-skill/mcp-servers/openai-gpt-image
npm install
npm run build
```

### 3. Configure the MCP server

Add to your project's MCP config file (`.mcp.json` for Claude Code / Cursor, or `openclaw.json` for OpenClaw):

```json
{
  "mcpServers": {
    "openai-gpt-image-mcp": {
      "command": "node",
      "args": [
        "/absolute/path/to/mcp-servers/openai-gpt-image/dist/index.js",
        "--env-file",
        "/absolute/path/to/.env"
      ]
    }
  }
}
```

Create a `.env` file with your OpenAI API key:

```
OPENAI_API_KEY=sk-your-key-here
```

### 4. Install Python dependency

```bash
pip install Pillow
```

### 5. Install the skill for your agent

Pick the section that matches your AI coding agent:

---

#### Claude Code

**Project-level** (this project only):

```bash
cp -r skills/generate-presentation YOUR_PROJECT/.claude/skills/
```

**Personal** (available in all your projects):

```bash
cp -r skills/generate-presentation ~/.claude/skills/
```

The skill becomes available as a slash command:

```
/generate-presentation My startup pitch deck about AI-powered analytics
```

See the [Claude Code skills docs](https://docs.anthropic.com/en/docs/claude-code/skills) for more details.

---

#### Cursor

Cursor discovers skills through its rules system or via the [cursor-skills](https://github.com/chrisboden/cursor-skills) MCP server.

**Option A — Cursor rules directory** (simplest):

```bash
cp -r skills/generate-presentation YOUR_PROJECT/.cursor/skills/
```

Then add a rule file at `.cursor/rules/generate-presentation.mdc`:

```yaml
---
description: Generate professional HTML/PDF presentations from topics, URLs, or markdown files
globs: []
alwaysApply: false
---

@skills/generate-presentation/SKILL.md
```

When you ask Cursor's agent to create a presentation, it will pick up the skill from the rules.

**Option B — cursor-skills MCP server** (if you use [cursor-skills](https://github.com/chrisboden/cursor-skills)):

```bash
cp -r skills/generate-presentation /path/to/cursor-skills/skills/
```

The MCP server auto-discovers skills in its `skills/` directory. Ask the agent:

> Use the generate-presentation skill to create a pitch deck about AI analytics

Or import directly from GitHub:

> Please import https://github.com/nhype/presentation-generation-skill

See the [Cursor skills guide](https://design.dev/guides/claude-skills/) for more details.

---

#### OpenClaw

OpenClaw uses the same SKILL.md format. Install the skill to one of these locations:

**Workspace-level** (this agent only):

```bash
cp -r skills/generate-presentation YOUR_WORKSPACE/skills/
```

**Global** (all agents on your machine):

```bash
cp -r skills/generate-presentation ~/.openclaw/skills/
```

Configure the OpenAI API key for the skill in `~/.openclaw/openclaw.json`:

```json
{
  "skills": {
    "entries": {
      "generate-presentation": {
        "enabled": true,
        "env": {
          "OPENAI_API_KEY": "sk-your-key-here"
        }
      }
    }
  }
}
```

Then ask your OpenClaw agent:

> Generate a presentation about AI-powered analytics

Or invoke it directly:

> /generate-presentation My startup pitch deck

See the [OpenClaw skills docs](https://docs.openclaw.ai/tools/skills) for more details.

---

## Usage

Tell your AI agent what to present. The skill accepts:

**A topic:**
```
/generate-presentation My startup pitch deck about AI-powered analytics
```

**A markdown file:**
```
/generate-presentation presentation/content.md
```

**A URL:**
```
/generate-presentation https://example.com/blog-post-to-present
```

### Design References

Place reference images in a `references/` folder in your project root. The skill will analyze these images and match the visual style (colors, typography, layout) in the generated slides.

```
your-project/
├── references/
│   ├── design-reference-1.png
│   └── design-reference-2.jpg
├── presentation/           # Generated output goes here
│   ├── slides.html
│   ├── presentation.pdf
│   ├── content.md
│   ├── slide_1.png
│   └── images/
└── skills/
    └── generate-presentation/
```

If no reference images are provided, the skill uses a clean modern default style.

### Re-generating

After the presentation is created, edit `presentation/content.md` and run:

```
/generate-presentation presentation/content.md
```

This regenerates all slides with your updated content while keeping the same visual style.

## Output

| File | Description |
|------|-------------|
| `presentation/slides.html` | Interactive HTML presentation (open in browser) |
| `presentation/presentation.pdf` | PDF export (one slide per page, 1920x1080) |
| `presentation/slide_N.png` | Individual slide screenshots |
| `presentation/images/` | AI-generated illustrations |
| `presentation/content.md` | Editable markdown source |

## How It Works

1. **Content gathering** — Reads your input (markdown, URL, or topic) and structures it into slides
2. **Design analysis** — Studies reference images to extract color palette, typography, and layout patterns
3. **HTML generation** — Creates a self-contained HTML file with all slides
4. **Image generation** — Uses OpenAI GPT Image to create custom illustrations for slides
5. **Validation** — Screenshots each slide and compares against reference design, iterating until it matches
6. **PDF export** — Converts slide screenshots into a single PDF document
7. **Content export** — Generates editable `content.md` for future regeneration

## Project Structure

```
presentation-generation-skill/
├── skills/
│   └── generate-presentation/
│       ├── SKILL.md                 # Main skill definition (cross-platform)
│       ├── scripts/
│       │   └── slides_to_pdf.py     # PDF conversion utility
│       └── templates/
│           └── slide-template.html  # HTML slide template
├── mcp-servers/
│   └── openai-gpt-image/           # Bundled MCP server for image generation
│       ├── src/index.ts
│       ├── package.json
│       └── tsconfig.json
├── examples/
│   └── example-content.md          # Example input markdown
├── README.md
└── LICENSE                          # Apache 2.0
```

## Platform Compatibility

| Feature | Claude Code | Cursor | OpenClaw |
|---------|-------------|--------|----------|
| Skill format | SKILL.md | SKILL.md | SKILL.md |
| Slash command | `/generate-presentation` | Agent-driven | `/generate-presentation` |
| MCP server | `.mcp.json` | `.cursor/mcp.json` | `openclaw.json` |
| Skill location | `.claude/skills/` | `.cursor/skills/` or `skills/` | `skills/` or `~/.openclaw/skills/` |
| Auto-discovery | Yes (via description) | Yes (via rules/MCP) | Yes (via description) |

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## License

Apache 2.0 — see [LICENSE](LICENSE) for details.

### examples/example-content.md

# Building Modern Web Applications in 2026

John Smith, Senior Engineer @ TechCorp

## Slide 2: The Landscape Has Changed

- AI-assisted development is now the default workflow
- Frameworks have converged on similar patterns
- Performance budgets are tighter than ever
- Edge computing is standard, not optional

## Slide 3: The Modern Stack

**Frontend:** React 21 / Vue 5 / Svelte 5
**Backend:** Node.js 24 / Deno 3 / Bun 2
**Database:** PostgreSQL + vector extensions
**Deploy:** Edge-first with global CDN

## Slide 4: Key Architecture Patterns

### Server Components Everywhere

- Hybrid rendering: server + client components
- Streaming SSR for instant time-to-first-byte
- Progressive enhancement as a first-class pattern

### AI Integration Layer

- Every app has an AI layer now
- Embeddings for search and recommendations
- Agent workflows for complex user tasks

## Slide 5: Performance Best Practices

1. Measure Core Web Vitals in CI/CD
2. Use streaming responses for large datasets
3. Implement progressive loading for images and media
4. Cache at the edge, invalidate smartly
5. Bundle size budgets with automated alerts

## Slide 6: What's Next

The future belongs to **adaptive applications** that:

- Learn from user behavior in real-time
- Adjust their UI based on context and device
- Leverage AI for personalization without sacrificing privacy
- Deploy globally with zero-config edge infrastructure

## Slide 7: Thank You

Questions? Let's discuss.

**GitHub:** github.com/example
**Twitter:** @example

### mcp-servers/openai-gpt-image/README.md

# OpenAI GPT Image MCP Server

An MCP (Model Context Protocol) server that provides AI image generation and editing capabilities using OpenAI's GPT Image models.

## Features

- **Image Generation** (`create-image`) — Generate images from text prompts using `gpt-image-1.5`, `gpt-image-1`, or `gpt-image-1-mini`
- **Image Editing** (`edit-image`) — Edit existing images with text instructions and optional masks
- **Multiple Output Formats** — PNG, JPEG, WebP with configurable quality and compression
- **Flexible Output** — Return as base64 or save directly to file (auto-switches for large images)
- **Azure OpenAI Support** — Compatible with Azure OpenAI endpoints
- **Environment File Support** — Load API keys from `.env` files via `--env-file` flag

## Setup

### 1. Install dependencies

```bash
cd mcp-servers/openai-gpt-image
npm install
```

### 2. Build

```bash
npm run build
```

### 3. Configure your API key

Create a `.env` file in your project root:

```
OPENAI_API_KEY=sk-your-api-key-here
```

### 4. Add to Claude Code MCP config

Add to your project's `.mcp.json`:

```json
{
  "mcpServers": {
    "openai-gpt-image-mcp": {
      "command": "node",
      "args": [
        "<absolute-path-to>/mcp-servers/openai-gpt-image/dist/index.js",
        "--env-file",
        "<absolute-path-to>/.env"
      ]
    }
  }
}
```

Replace `<absolute-path-to>` with the actual absolute path on your system.

## Tools

### `create-image`

Generate images from text prompts.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `prompt` | string | required | Text description of the image (max 32000 chars) |
| `model` | string | `gpt-image-1.5` | Model: `gpt-image-1.5`, `gpt-image-1`, `gpt-image-1-mini` |
| `size` | string | `auto` | `1024x1024`, `1536x1024`, `1024x1536`, `auto` |
| `quality` | string | `auto` | `high`, `medium`, `low`, `auto` |
| `output` | string | `base64` | `base64` or `file_output` |
| `file_output` | string | — | Absolute path to save the image |
| `background` | string | — | `transparent`, `opaque`, `auto` |
| `output_format` | string | — | `png`, `jpeg`, `webp` |
| `n` | number | 1 | Number of images (1-10) |

### `edit-image`

Edit an existing image with text instructions.

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `image` | string | required | Absolute path or base64 string of the source image |
| `prompt` | string | required | Text description of the desired edit |
| `mask` | string | — | Optional mask image (transparent areas = edit zones) |
| `model` | string | `gpt-image-1.5` | Model to use |
| `size` | string | — | Output size |
| `quality` | string | — | Output quality |
| `output` | string | `base64` | `base64` or `file_output` |
| `file_output` | string | — | Absolute path to save the result |

## License

MIT


## [Inlined Source Files]

### .claude/settings.local.json

```json
{
  "permissions": {
    "allow": [
      "WebFetch(domain:docs.openclaw.ai)",
      "WebFetch(domain:design.dev)",
      "Bash(rsync:*)"
    ]
  }
}
```

### _meta.json

```json
{
  "owner": "nhype",
  "slug": "generate-presentation",
  "displayName": "Generate Presentation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771173908666,
    "commit": "https://github.com/openclaw/skills/commit/cc028520c4e0ab8707084eb0ad0f3bb44985197b"
  },
  "history": []
}
```

### mcp-servers/openai-gpt-image/package.json

```json
{
  "name": "openai-gpt-image-mcp",
  "version": "1.0.0",
  "main": "index.js",
  "license": "MIT",
  "devDependencies": {
    "@types/node": "^22.15.2",
    "typescript": "^5.8.3"
  },
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.10.2",
    "openai": "^4.96.0"
  },
  "scripts": {
    "build": "tsc"
  }
}
```

### mcp-servers/openai-gpt-image/src/index.ts

```typescript
// Suppress all Node.js warnings (including deprecation)
(process as any).emitWarning = () => { };

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { OpenAI, AzureOpenAI, toFile } from "openai";
import fs from "fs";
import path from "path";

// Function to load environment variables from a file
const loadEnvFile = (filePath: string) => {
  try {
    const envConfig = fs.readFileSync(filePath, "utf8");
    envConfig.split("\n").forEach((line) => {
      const trimmedLine = line.trim();
      if (trimmedLine && !trimmedLine.startsWith("#")) {
        const [key, ...valueParts] = trimmedLine.split("=");
        const value = valueParts.join("=").trim();
        if (key) {
          // Remove surrounding quotes if present
          process.env[key.trim()] = value.startsWith("'") && value.endsWith("'") || value.startsWith("\"") && value.endsWith("\"")
            ? value.slice(1, -1)
            : value;
        }
      }
    });
    console.log(`Loaded environment variables from ${filePath}`);
  } catch (error) {
    console.warn(`Warning: Could not read environment file at ${filePath}:`, error);
  }
};

// Parse command line arguments for --env-file
const cmdArgs = process.argv.slice(2);
const envFileArgIndex = cmdArgs.findIndex(arg => arg === "--env-file");
if (envFileArgIndex !== -1 && cmdArgs[envFileArgIndex + 1]) {
  console.log("Loading environment variables from file:", cmdArgs[envFileArgIndex + 1]);
  const envFilePath = cmdArgs[envFileArgIndex + 1];
  loadEnvFile(envFilePath);
} else {
  console.log("No environment file provided");
}

(async () => {
  const server = new McpServer({
    name: "openai-gpt-image-mcp",
    version: "1.0.0"
  }, {
    capabilities: {
      tools: { listChanged: false }
    }
  });

  // Zod schema for create-image tool input
  const createImageSchema = z.object({
    prompt: z.string().max(32000),
    background: z.enum(["transparent", "opaque", "auto"]).optional(),
    model: z.enum(["gpt-image-1.5", "gpt-image-1", "gpt-image-1-mini"]).default("gpt-image-1.5"),
    moderation: z.enum(["auto", "low"]).optional(),
    n: z.number().int().min(1).max(10).optional(),
    output_compression: z.number().int().min(0).max(100).optional(),
    output_format: z.enum(["png", "jpeg", "webp"]).optional(),
    quality: z.enum(["auto", "high", "medium", "low"]).optional(),
    size: z.enum(["1024x1024", "1536x1024", "1024x1536", "auto"]).optional(),
    user: z.string().optional(),
    output: z.enum(["base64", "file_output"]).default("base64"),
    file_output: z.string().optional().refine(
      (val) => {
        if (!val) return true;
        // Check for Unix/Linux/macOS absolute paths
        if (val.startsWith("/")) return true;
        // Check for Windows absolute paths (C:/, D:\, etc.)
        if (/^[a-zA-Z]:[/\\]/.test(val)) return true;
        return false;
      },
      { message: "file_output must be an absolute path" }
    ).describe("Absolute path to save the image file, including the desired file extension (e.g., /path/to/image.png). If multiple images are generated (n > 1), an index will be appended (e.g., /path/to/image_1.png)."),
  }).refine(
    (data) => {
      if (data.output !== "file_output") return true;
      if (typeof data.file_output !== "string") return false;
      // Check for Unix/Linux/macOS absolute paths
      if (data.file_output.startsWith("/")) return true;
      // Check for Windows absolute paths (C:/, D:\, etc.)
      if (/^[a-zA-Z]:[/\\]/.test(data.file_output)) return true;
      return false;
    },
    { message: "file_output must be an absolute path when output is 'file_output'", path: ["file_output"] }
  );

  // Use ._def.schema.shape to get the raw shape for server.tool due to Zod refinements
  server.tool(
    "create-image",
    (createImageSchema as any)._def.schema.shape,
    async (args, _extra) => {
      // If AZURE_OPENAI_API_KEY is defined, use the AzureOpenAI class
      const openai = process.env.AZURE_OPENAI_API_KEY ? new AzureOpenAI() : new OpenAI();

      const {
        prompt,
        background,
        model = "gpt-image-1.5",
        moderation,
        n,
        output_compression,
        output_format,
        quality,
        size,
        user,
        output = "base64",
        file_output: file_outputRaw,
      } = args;
      const file_output: string | undefined = file_outputRaw;

      // Enforce: if background is 'transparent', output_format must be 'png' or 'webp'
      if (background === "transparent" && output_format && !["png", "webp"].includes(output_format)) {
        throw new Error("If background is 'transparent', output_format must be 'png' or 'webp'");
      }

      // Only include output_compression if output_format is webp or jpeg
      const imageParams: any = {
        prompt,
        model,
        ...(background ? { background } : {}),
        ...(moderation ? { moderation } : {}),
        ...(n ? { n } : {}),
        ...(output_format ? { output_format } : {}),
        ...(quality ? { quality } : {}),
        ...(size ? { size } : {}),
        ...(user ? { user } : {}),
      };
      if (
        typeof output_compression !== "undefined" &&
        output_format &&
        ["webp", "jpeg"].includes(output_format)
      ) {
        imageParams.output_compression = output_compression;
      }

      const result = await openai.images.generate(imageParams);

      // gpt-image-1 always returns base64 images in data[].b64_json
      const images = (result.data ?? []).map((img: any) => ({
        b64: img.b64_json,
        mimeType: output_format === "jpeg" ? "image/jpeg" : output_format === "webp" ? "image/webp" : "image/png",
        ext: output_format === "jpeg" ? "jpg" : output_format === "webp" ? "webp" : "png",
      }));

      // Auto-switch to file_output if total base64 size exceeds 1MB
      const MAX_RESPONSE_SIZE = 1048576; // 1MB
      const totalBase64Size = images.reduce((sum, img) => sum + Buffer.byteLength(img.b64, "base64"), 0);
      let effectiveOutput = output;
      let effectiveFileOutput = file_output;
      if (output === "base64" && totalBase64Size > MAX_RESPONSE_SIZE) {
        effectiveOutput = "file_output";
        if (!file_output) {
          // Use /tmp or MCP_HF_WORK_DIR if set
          const tmpDir = process.env.MCP_HF_WORK_DIR || "/tmp";
          const unique = Date.now();
          effectiveFileOutput = path.join(tmpDir, `openai_image_${unique}.${images[0]?.ext ?? "png"}`);
        }
      }

      if (effectiveOutput === "file_output") {
        const fs = await import("fs/promises");
        const path = await import("path");
        // If multiple images, append index to filename
        const basePath = effectiveFileOutput!;
        const responses = [];
        for (let i = 0; i < images.length; i++) {
          const img = images[i];
          let filePath = basePath;
          if (images.length > 1) {
            const parsed = path.parse(basePath);
            filePath = path.join(parsed.dir, `${parsed.name}_${i + 1}.${img.ext ?? "png"}`);
          } else {
            // Ensure correct extension
            const parsed = path.parse(basePath);
            filePath = path.join(parsed.dir, `${parsed.name}.${img.ext ?? "png"}`);
          }
          await fs.writeFile(filePath, Buffer.from(img.b64, "base64"));
          responses.push({ type: "text", text: `Image saved to: file://${filePath}` });
        }
        return { content: responses };
      } else {
        // Default: base64
        return {
          content: images.map((img) => ({
            type: "image",
            data: img.b64,
            mimeType: img.mimeType,
          })),
        };
      }
    }
  );

  // Zod schema for edit-image tool input (gpt-image-1 only)
  const absolutePathCheck = (val: string | undefined) => {
    if (!val) return true;
    // Check for Unix/Linux/macOS absolute paths
    if (val.startsWith("/")) return true;
    // Check for Windows absolute paths (C:/, D:\, etc.)
    if (/^[a-zA-Z]:[/\\]/.test(val)) return true;
    return false;
  };
  const base64Check = (val: string | undefined) => !!val && (/^([A-Za-z0-9+/=\r\n]+)$/.test(val) || val.startsWith("data:image/"));
  const imageInputSchema = z.string().refine(
    (val) => absolutePathCheck(val) || base64Check(val),
    { message: "Must be an absolute path or a base64-encoded string (optionally as a data URL)" }
  ).describe("Absolute path to an image file (png, jpg, webp < 25MB) or a base64-encoded image string.");

  // Base schema without refinement for server.tool signature
  const editImageBaseSchema = z.object({
    image: z.string().describe("Absolute image path or base64 string to edit."),
    prompt: z.string().max(32000).describe("A text description of the desired edit. Max 32000 chars."),
    mask: z.string().optional().describe("Optional absolute path or base64 string for a mask image (png < 4MB, same dimensions as the first image). Fully transparent areas indicate where to edit."),
    model: z.enum(["gpt-image-1.5", "gpt-image-1", "gpt-image-1-mini"]).default("gpt-image-1.5"),
    n: z.number().int().min(1).max(10).optional().describe("Number of images to generate (1-10)."),
    quality: z.enum(["auto", "high", "medium", "low"]).optional().describe("Quality (high, medium, low) - only for gpt-image-1."),
    size: z.enum(["1024x1024", "1536x1024", "1024x1536", "auto"]).optional().describe("Size of the generated images."),
    user: z.string().optional().describe("Optional user identifier for OpenAI monitoring."),
    output: z.enum(["base64", "file_output"]).default("base64").describe("Output format: base64 or file path."),
    file_output: z.string().refine(absolutePathCheck, { message: "Path must be absolute" }).optional()
      .describe("Absolute path to save the output image file, including the desired file extension (e.g., /path/to/image.png). If n > 1, an index is appended."),
  });

  // Full schema with refinement for validation inside the handler
  const editImageSchema = editImageBaseSchema.refine(
    (data) => {
      if (data.output !== "file_output") return true;
      if (typeof data.file_output !== "string") return false;
      return absolutePathCheck(data.file_output);
    },
    { message: "file_output must be an absolute path when output is 'file_output'", path: ["file_output"] }
  );

  // Edit Image Tool (gpt-image-1 only)
  server.tool(
    "edit-image",
    editImageBaseSchema.shape, // <-- Use the base schema shape here
    async (args, _extra) => {
      // Validate arguments using the full schema with refinements
      const validatedArgs = editImageSchema.parse(args);

      // Explicitly validate image and mask inputs here
      if (!absolutePathCheck(validatedArgs.image) && !base64Check(validatedArgs.image)) {
        throw new Error("Invalid 'image' input: Must be an absolute path or a base64-encoded string.");
      }
      if (validatedArgs.mask && !absolutePathCheck(validatedArgs.mask) && !base64Check(validatedArgs.mask)) {
        throw new Error("Invalid 'mask' input: Must be an absolute path or a base64-encoded string.");
      }

      const openai = process.env.AZURE_OPENAI_API_KEY ? new AzureOpenAI() : new OpenAI();
      const {
        image: imageInput,
        prompt,
        mask: maskInput,
        model = "gpt-image-1.5",
        n,
        quality,
        size,
        user,
        output = "base64",
        file_output: file_outputRaw,
      } = validatedArgs;
      const file_output: string | undefined = file_outputRaw;

      // Helper to convert input (path or base64) to toFile
      async function inputToFile(input: string, idx = 0) {
        if (absolutePathCheck(input)) {
          // File path: infer mime type from extension
          const ext = input.split('.').pop()?.toLowerCase();
          let mime = "image/png";
          if (ext === "jpg" || ext === "jpeg") mime = "image/jpeg";
          else if (ext === "webp") mime = "image/webp";
          else if (ext === "png") mime = "image/png";
          // else default to png
          return await toFile(fs.createReadStream(input), undefined, { type: mime });
        } else {
          // Base64 or data URL
          let base64 = input;
          let mime = "image/png";
          if (input.startsWith("data:image/")) {
            // data URL
            const match = input.match(/^data:(image\/\w+);base64,(.*)$/);
            if (match) {
              mime = match[1];
              base64 = match[2];
            }
          }
          const buffer = Buffer.from(base64, "base64");
          return await toFile(buffer, `input_${idx}.${mime.split("/")[1] || "png"}`, { type: mime });
        }
      }

      // Prepare image input
      const imageFile = await inputToFile(imageInput, 0);

      // Prepare mask input
      const maskFile = maskInput ? await inputToFile(maskInput, 1) : undefined;

      // Construct parameters for OpenAI API
      const editParams: any = {
        image: imageFile,
        prompt,
        model, // Always gpt-image-1
        ...(maskFile ? { mask: maskFile } : {}),
        ...(n ? { n } : {}),
        ...(quality ? { quality } : {}),
        ...(size ? { size } : {}),
        ...(user ? { user } : {}),
        // response_format is not applicable for gpt-image-1 (always b64_json)
      };

      const result = await openai.images.edit(editParams);

      // gpt-image-1 always returns base64 images in data[].b64_json
      // We need to determine the output mime type and extension based on input/defaults
      // Since OpenAI doesn't return this for edits, we'll default to png
      const images = (result.data ?? []).map((img: any) => ({
        b64: img.b64_json,
        mimeType: "image/png",
        ext: "png",
      }));

      // Auto-switch to file_output if total base64 size exceeds 1MB
      const MAX_RESPONSE_SIZE = 1048576; // 1MB
      const totalBase64Size = images.reduce((sum, img) => sum + Buffer.byteLength(img.b64, "base64"), 0);
      let effectiveOutput = output;
      let effectiveFileOutput = file_output;
      if (output === "base64" && totalBase64Size > MAX_RESPONSE_SIZE) {
        effectiveOutput = "file_output";
        if (!file_output) {
          // Use /tmp or MCP_HF_WORK_DIR if set
          const tmpDir = process.env.MCP_HF_WORK_DIR || "/tmp";
          const unique = Date.now();
          effectiveFileOutput = path.join(tmpDir, `openai_image_edit_${unique}.png`);
        }
      }

      if (effectiveOutput === "file_output") {
        if (!effectiveFileOutput) {
          throw new Error("file_output path is required when output is 'file_output'");
        }
        // Use fs/promises and path (already imported)
        const basePath = effectiveFileOutput!;
        const responses = [];
        for (let i = 0; i < images.length; i++) {
          const img = images[i];
          let filePath = basePath;
          if (images.length > 1) {
            const parsed = path.parse(basePath);
            // Append index before the original extension if it exists, otherwise just append index and .png
            const ext = parsed.ext || `.${img.ext}`;
            filePath = path.join(parsed.dir, `${parsed.name}_${i + 1}${ext}`);
          } else {
            // Ensure the extension from the path is used, or default to .png
            const parsed = path.parse(basePath);
            const ext = parsed.ext || `.${img.ext}`;
            filePath = path.join(parsed.dir, `${parsed.name}${ext}`);
          }
          await fs.promises.writeFile(filePath, Buffer.from(img.b64, "base64"));
          // Workaround: Return file path as text
          responses.push({ type: "text", text: `Image saved to: file://${filePath}` });
        }
        return { content: responses };
      } else {
        // Default: base64
        return {
          content: images.map((img) => ({
            type: "image",
            data: img.b64,
            mimeType: img.mimeType, // Should be image/png
          })),
        };
      }
    }
  );

  const transport = new StdioServerTransport();
  await server.connect(transport);
})();
```

### mcp-servers/openai-gpt-image/tsconfig.json

```json
{
  "compilerOptions": {
    "target": "es2020",
    "module": "commonjs",
    "rootDir": "src",
    "outDir": "dist",
    "esModuleInterop": true,
    "forceConsistentCasingInFileNames": true,
    "strict": false,
    "skipLibCheck": true
  }
}
```

