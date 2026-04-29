---
name: reve-ai
description: Generate, edit, and remix images using the Reve AI API. Use when creating images from text prompts, editing existing images with instructions, or combining/remixing multiple reference images. Requires REVE_API_KEY or REVE_AI_API_KEY environment variable.
---

# Reve AI Image Generation

Generate, edit, and remix images using Reve's AI API.

## Prerequisites

- Bun runtime
- `REVE_API_KEY` or `REVE_AI_API_KEY` environment variable set

## Quick Usage

```bash
# Generate image from prompt
bun scripts/reve.ts create "A beautiful sunset over mountains" -o sunset.png

# With aspect ratio
bun scripts/reve.ts create "A cat in space" -o cat.png --aspect 16:9

# Edit existing image
bun scripts/reve.ts edit "Add dramatic clouds" -i photo.png -o edited.png

# Remix multiple images
bun scripts/reve.ts remix "Person from <img>0</img> in scene from <img>1</img>" -i person.png -i background.png -o remix.png
```

## Commands

### create
Generate a new image from a text prompt.

Options:
- `-o, --output FILE` — Output file path (default: output.png)
- `--aspect RATIO` — Aspect ratio: 16:9, 9:16, 3:2, 2:3, 4:3, 3:4, 1:1 (default: 3:2)
- `--version VER` — Model version (default: latest)

### edit
Modify an existing image using text instructions.

Options:
- `-i, --input FILE` — Input image to edit (required)
- `-o, --output FILE` — Output file path (default: output.png)
- `--version VER` — Model version: latest, latest-fast, reve-edit@20250915, reve-edit-fast@20251030

### remix
Combine text prompts with reference images. Use `<img>N</img>` in prompt to reference images by index (0-based).

Options:
- `-i, --input FILE` — Reference images (can specify multiple, up to 6)
- `-o, --output FILE` — Output file path (default: output.png)
- `--aspect RATIO` — Aspect ratio (same options as create)
- `--version VER` — Model version: latest, latest-fast, reve-remix@20250915, reve-remix-fast@20251030

## Constraints

- Max prompt length: 2560 characters
- Max reference images for remix: 6
- Valid aspect ratios: 16:9, 9:16, 3:2, 2:3, 4:3, 3:4, 1:1

## Response

The script outputs JSON with generation details:
```json
{
  "output": "path/to/output.png",
  "version": "reve-create@20250915",
  "credits_used": 18,
  "credits_remaining": 982
}
```

## Errors

- `401` — Invalid API key
- `402` — Insufficient credits
- `429` — Rate limited (includes retry_after)
- `422` — Invalid input (prompt too long, bad aspect ratio)

## [Additional Markdown]

### AGENTS.md

# reve-ai Skill

Image generation, editing, and remixing via Reve AI API.

## Quick Run

```bash
# Generate
bun scripts/reve.ts create "prompt" -o output.png

# Edit
bun scripts/reve.ts edit "instruction" -i input.png -o output.png

# Remix
bun scripts/reve.ts remix "prompt with <img>0</img>" -i ref1.png -i ref2.png -o output.png
```

## Patterns

### API Request Pattern
See `scripts/reve.ts:22-45` for the standard API request function:
- Bearer token auth
- JSON body
- Error handling with status codes
- Rate limit handling

### Argument Parsing Pattern
See `scripts/reve.ts:72-82` for parseArgs usage:
- Short and long flags
- Defaults
- Help output
- Positional arguments

### Image I/O Pattern
See `scripts/reve.ts:47-59`:
- Base64 encoding for API
- Buffer for file write

## Key Files

| File | Purpose |
|------|---------|
| `SKILL.md` | User documentation, command reference |
| `scripts/reve.ts` | Main CLI script |

## Constraints

- Prompt max: 2560 characters
- Reference images max: 6
- Valid aspect ratios: 16:9, 9:16, 3:2, 2:3, 4:3, 3:4, 1:1

## Environment

Requires one of:
- `REVE_API_KEY`
- `REVE_AI_API_KEY`

## Gotchas

- Remix uses `<img>N</img>` syntax (0-indexed) in prompts
- Edit requires `-i` input, create does not
- Rate limit response includes `retry-after` header


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dpaluy",
  "slug": "reve-ai",
  "displayName": "Reve AI Image Generation",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1769457939503,
    "commit": "https://github.com/clawdbot/skills/commit/ebeedad0a1b08c5796e6a4f7f7bb975289403f39"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769406011002,
      "commit": "https://github.com/clawdbot/skills/commit/c6e96027ed91c930d86ab37b7b678f11294a4f7f"
    }
  ]
}
```

### scripts/reve.ts

```typescript
#!/usr/bin/env bun
/**
 * Reve AI Image Generation CLI
 * https://api.reve.com/console/docs
 */

import { parseArgs } from "util";
import { readFileSync, writeFileSync } from "fs";

const API_BASE = "https://api.reve.com";
const VALID_ASPECTS = ["16:9", "9:16", "3:2", "2:3", "4:3", "3:4", "1:1"];

function getApiKey(): string {
  const key = process.env.REVE_API_KEY || process.env.REVE_AI_API_KEY;
  if (!key) {
    console.error("Error: REVE_API_KEY or REVE_AI_API_KEY environment variable not set");
    process.exit(1);
  }
  return key;
}

async function apiRequest(endpoint: string, body: Record<string, unknown>): Promise<any> {
  const response = await fetch(`${API_BASE}${endpoint}`, {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${getApiKey()}`,
      "Content-Type": "application/json",
      "Accept": "application/json",
    },
    body: JSON.stringify(body),
  });

  const data = await response.json();

  if (!response.ok) {
    const msg = data.message || data.error || `HTTP ${response.status}`;
    console.error(`API Error: ${msg}`);
    if (response.status === 429 && response.headers.get("retry-after")) {
      console.error(`Retry after: ${response.headers.get("retry-after")} seconds`);
    }
    process.exit(1);
  }

  return data;
}

function loadImageBase64(path: string): string {
  try {
    const buffer = readFileSync(path);
    return buffer.toString("base64");
  } catch (e) {
    console.error(`Error: Cannot read file: ${path}`);
    process.exit(1);
  }
}

function saveImage(base64: string, outputPath: string): void {
  const buffer = Buffer.from(base64, "base64");
  writeFileSync(outputPath, buffer);
}

function printResult(result: any, outputPath: string): void {
  console.log(JSON.stringify({
    output: outputPath,
    version: result.version,
    credits_used: result.credits_used,
    credits_remaining: result.credits_remaining,
    content_violation: result.content_violation || false,
  }, null, 2));
}

async function createImage(args: string[]): Promise<void> {
  const { values, positionals } = parseArgs({
    args,
    options: {
      output: { type: "string", short: "o", default: "output.png" },
      aspect: { type: "string", default: undefined },
      version: { type: "string", default: undefined },
      help: { type: "boolean", short: "h", default: false },
    },
    allowPositionals: true,
  });

  if (values.help) {
    console.log(`Usage: reve.ts create PROMPT [options]
Options:
  -o, --output FILE    Output file path (default: output.png)
  --aspect RATIO       Aspect ratio: ${VALID_ASPECTS.join(", ")}
  --version VER        Model version (default: latest)`);
    return;
  }

  const prompt = positionals.join(" ");
  if (!prompt) {
    console.error("Error: Prompt required");
    process.exit(1);
  }

  const body: Record<string, unknown> = { prompt };
  if (values.aspect) {
    if (!VALID_ASPECTS.includes(values.aspect)) {
      console.error(`Error: Invalid aspect ratio. Valid: ${VALID_ASPECTS.join(", ")}`);
      process.exit(1);
    }
    body.aspect_ratio = values.aspect;
  }
  if (values.version) body.version = values.version;

  const result = await apiRequest("/v1/image/create", body);
  saveImage(result.image, values.output!);
  printResult(result, values.output!);
}

async function editImage(args: string[]): Promise<void> {
  const { values, positionals } = parseArgs({
    args,
    options: {
      input: { type: "string", short: "i" },
      output: { type: "string", short: "o", default: "output.png" },
      aspect: { type: "string", default: undefined },
      version: { type: "string", default: undefined },
      help: { type: "boolean", short: "h", default: false },
    },
    allowPositionals: true,
  });

  if (values.help) {
    console.log(`Usage: reve.ts edit INSTRUCTION [options]
Options:
  -i, --input FILE     Input image to edit (required)
  -o, --output FILE    Output file path (default: output.png)
  --aspect RATIO       Output aspect ratio
  --version VER        Model version (latest, latest-fast, reve-edit@20250915, reve-edit-fast@20251030)`);
    return;
  }

  if (!values.input) {
    console.error("Error: Input image required (-i FILE)");
    process.exit(1);
  }

  const instruction = positionals.join(" ");
  if (!instruction) {
    console.error("Error: Edit instruction required");
    process.exit(1);
  }

  const body: Record<string, unknown> = {
    edit_instruction: instruction,
    reference_image: loadImageBase64(values.input),
  };
  if (values.aspect) body.aspect_ratio = values.aspect;
  if (values.version) body.version = values.version;

  const result = await apiRequest("/v1/image/edit", body);
  saveImage(result.image, values.output!);
  printResult(result, values.output!);
}

async function remixImages(args: string[]): Promise<void> {
  const { values, positionals } = parseArgs({
    args,
    options: {
      input: { type: "string", short: "i", multiple: true, default: [] },
      output: { type: "string", short: "o", default: "output.png" },
      aspect: { type: "string", default: undefined },
      version: { type: "string", default: undefined },
      help: { type: "boolean", short: "h", default: false },
    },
    allowPositionals: true,
  });

  if (values.help) {
    console.log(`Usage: reve.ts remix PROMPT [options]
Options:
  -i, --input FILE     Reference image (can specify multiple, up to 6)
  -o, --output FILE    Output file path (default: output.png)
  --aspect RATIO       Output aspect ratio
  --version VER        Model version (latest, latest-fast, reve-remix@20250915, reve-remix-fast@20251030)

Use <img>N</img> in prompt to reference images by index (0-based)`);
    return;
  }

  const inputs = values.input as string[];
  if (inputs.length === 0) {
    console.error("Error: At least one reference image required (-i FILE)");
    process.exit(1);
  }
  if (inputs.length > 6) {
    console.error("Error: Maximum 6 reference images allowed");
    process.exit(1);
  }

  const prompt = positionals.join(" ");
  if (!prompt) {
    console.error("Error: Prompt required");
    process.exit(1);
  }

  const body: Record<string, unknown> = {
    prompt,
    reference_images: inputs.map(loadImageBase64),
  };
  if (values.aspect) body.aspect_ratio = values.aspect;
  if (values.version) body.version = values.version;

  const result = await apiRequest("/v1/image/remix", body);
  saveImage(result.image, values.output!);
  printResult(result, values.output!);
}

function printHelp(): void {
  console.log(`Reve AI Image Generation CLI

Usage: reve.ts COMMAND [options]

Commands:
  create PROMPT     Generate image from text prompt
  edit INSTRUCTION  Edit existing image with instructions
  remix PROMPT      Combine reference images with prompt

Use 'reve.ts COMMAND --help' for command-specific options.

Environment:
  REVE_API_KEY or REVE_AI_API_KEY must be set.`);
}

// Main
const [command, ...rest] = process.argv.slice(2);

switch (command) {
  case "create":
    await createImage(rest);
    break;
  case "edit":
    await editImage(rest);
    break;
  case "remix":
    await remixImages(rest);
    break;
  case "-h":
  case "--help":
  case undefined:
    printHelp();
    break;
  default:
    console.error(`Unknown command: ${command}`);
    console.error("Use --help for usage information");
    process.exit(1);
}
```

