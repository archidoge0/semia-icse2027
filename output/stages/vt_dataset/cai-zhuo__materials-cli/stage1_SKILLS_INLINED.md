---
name: materials-cli
description: Render JSON schemas to images and generate schemas from prompts using declare-render and AI.
version: 1.0.7
metadata:
  clawdbot:
    requires:
      env:
        - OPENAI_API_KEY
      bins:
        - node
    primaryEnv: OPENAI_API_KEY
---
# Materials CLI

Use this skill when the user wants to render JSON schemas to images (PNG/JPG), validate render-data schemas, or generate schemas from natural-language prompts and then render them.

## Commands

- **render** — Render a JSON schema file to an image.
- **generate** — Use AI (OpenAI) to generate a schema from a prompt, then render it.
- **validate** — Validate a JSON schema against the declare-render data schema.

## When to use

- User asks to "render a schema to image", "turn JSON into a picture", or "draw from schema".
- User wants to "generate an image from a description" or "create a schema from a prompt" and render it.
- User wants to "validate" a JSON file against the render data schema.

## Usage

Run via Node (from the project or after `npm install -g materials-cli`):

```bash
materials render <schema-path> [options]
materials generate "<prompt>" [options]
materials validate <schema-path> [options]
```

### Render

- `materials render schema.json -o output.png`
- Options: `-s, --schema <path>`, `-o, --output <path>` (default `./output.png`), `-f, --format <png|jpg>`, `-w, --width`, `-h, --height`, `--output-schema <path>`, `-i, --interactive`

### Generate (AI)

- `materials generate "A red circle with text Hello" -o out.png`
- Options: `-o, --output`, `-f, --format`, `-w, --width`, `-h, --height`, `--output-schema`, `--model`, `--api-key`, `--base-url`, `-i, --interactive`
- Uses `OPENAI_API_KEY` (and optionally `OPENAI_MODEL`, `OPENAI_BASE_URL`) if not passed via flags.

### Validate

- `materials validate schema.json`
- Options: `-s, --schema <path>`, `-i, --interactive`

## CLI help

```
Usage: materials <command> [options]

Commands:
  render <schema>     Render a JSON schema file to an image
  generate <prompt>   Use AI to generate a schema, then render
  validate <schema>   Validate a schema against the render data schema

Examples:
  materials render schema.json -o output.png
  materials generate "A red circle with text Hello"
  materials validate schema.json
```

## Schema format

The JSON schema follows the declare-render format: root has `id`, `width`, `height`, and `layers`. Layer types include text, image, container, shape, etc. Use `materials validate <file>` to check a schema before rendering.

## [Additional Markdown]

### README.md

# Materials CLI

A command-line tool for rendering JSON schemas to images (PNG/JPG) using declare-render. Generate schemas with AI or use your own.

## Installation

```bash
cd materials-cli
npm install
```

### Prerequisites

This tool uses `node-canvas` for rendering. If you encounter installation issues, please refer to the [node-canvas installation guide](https://github.com/Automattic/node-canvas#installation).

#### macOS

```bash
brew install pkg-config cairo pango jpeg giflib librsvg pixman
```

#### Ubuntu/Debian

```bash
sudo apt-get install libcairo2-dev libjpeg-dev libpango1.0-dev libgif-dev librsvg2-dev
```

#### Windows

```bash
npm install --global --production windows-build-tools
```

## Usage

### Render a Schema File

```bash
materials render schema.json -o output.png
```

### Generate with AI

```bash
export OPENAI_API_KEY=your-api-key
materials generate "A red circle with text Hello World" -o output.png
```

### Validate a Schema

```bash
materials validate schema.json
```

## Commands

| Command | Description |
|---------|-------------|
| `render <schema>` | Render a JSON schema file to an image |
| `generate <prompt>` | Use AI to generate a schema, then render |
| `validate <schema>` | Validate a schema against the render data schema |

## Options

| Option | Description |
|--------|-------------|
| `-o, --output <path>` | Output file path (default: ./output.png) |
| `-f, --format <format>` | Output format: png or jpg (default: png) |
| `-w, --width <width>` | Canvas width (default: 800) |
| `-h, --height <height>` | Canvas height (default: 600) |
| `--output-schema <path>` | Save the generated schema to a file |
| `--model <model>` | OpenAI model to use (default: gpt-4o) |
| `-i, --interactive` | Interactive mode for input |

## Environment Variables

You can set environment variables in a `.env` file or export them. The CLI supports:

- `OPENAI_API_KEY` - Your OpenAI API key (required for generate command)
- `OPENAI_BASE_URL` - Custom OpenAI API endpoint (optional)
- `OPENAI_MODEL` - Default model to use (optional)

### Using .env File

Copy `.env.example` to `.env` and add your API key:

```bash
cp .env.example .env
# Then edit .env and add your OPENAI_API_KEY
```

### Using Environment Variables

```bash
export OPENAI_API_KEY=sk-your-api-key
```

## Examples

### Render a Simple Schema

```bash
materials render examples/simple.json -o output.png
```

### Generate a Banner

```bash
materials generate "A beautiful banner with gradient background and centered text Welcome" -w 1200 -h 400 -o banner.png
```

### Save Generated Schema

```bash
materials generate "A blue rectangle with rounded corners" --output-schema schema.json -o output.png
```

## Troubleshooting

### node-canvas Installation Failed

If you see errors related to `node-canvas` or native modules, please:

1. Install the required system dependencies (see Prerequisites above)
2. Rebuild node-canvas: `npm rebuild canvas`
3. Or reinstall: `npm install`

For more help, visit: https://github.com/Automattic/node-canvas#installation

### OpenAI API Key Error

Make sure to set the `OPENAI_API_KEY` environment variable:

```bash
export OPENAI_API_KEY=sk-your-api-key
```

## License

ISC


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cai-zhuo",
  "slug": "materials-cli",
  "displayName": "Materials CLI",
  "latest": {
    "version": "1.0.7",
    "publishedAt": 1771832346215,
    "commit": "https://github.com/openclaw/skills/commit/95e837a55c298c43c28940ebcaf80b5a66460c6c"
  },
  "history": [
    {
      "version": "1.0.6",
      "publishedAt": 1771831954861,
      "commit": "https://github.com/openclaw/skills/commit/2d9749486497d33fbedae39ec6dde00a1f630c66"
    },
    {
      "version": "1.0.5",
      "publishedAt": 1771570054368,
      "commit": "https://github.com/openclaw/skills/commit/c945b8b28c0d18702551e25163059a13b7b06596"
    }
  ]
}
```

### bin/materials-cli.js

```javascript
#!/usr/bin/env node

import { spawn } from 'child_process';
import { createRequire } from 'module';
import { fileURLToPath } from 'url';
import { dirname, join } from 'path';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);
const require = createRequire(import.meta.url);

const cliPath = join(__dirname, '../dist/index.js');

// Use tsx loader so dependencies that ship .ts (e.g. declare-render) are transpiled
let tsxLoader;
try {
  tsxLoader = require.resolve('tsx');
} catch {
  tsxLoader = null;
}
const exec = process.execPath;
const args = tsxLoader ? ['--import', tsxLoader, cliPath, ...process.argv.slice(2)] : [cliPath, ...process.argv.slice(2)];

const child = spawn(exec, args, {
  stdio: 'inherit',
  shell: process.platform === 'win32'
});

child.on('exit', (code) => {
  process.exit(code || 0);
});
```

### package.json

```json
{
  "name": "materials-cli",
  "version": "1.0.7",
  "description": "CLI tool for rendering JSON schemas to images using declare-render",
  "type": "module",
  "main": "./src/index.ts",
  "bin": {
    "materials": "./bin/materials-cli.js"
  },
  "scripts": {
    "build": "node scripts/build.mjs",
    "dev": "tsx src/index.ts",
    "start": "node ./bin/materials-cli.js",
    "materials": "node bin/materials-cli.js",
    "publish:clawhub": "clawhub publish \"$(pwd)\" --slug materials-cli --name \"Materials CLI\" --version 1.0.7 --tags latest"
  },
  "keywords": [
    "cli",
    "canvas",
    "render",
    "schema",
    "image",
    "declare-render"
  ],
  "author": "",
  "license": "ISC",
  "dependencies": {
    "chalk": "^5.3.0",
    "commander": "^12.1.0",
    "declare-render": "^1.1.5",
    "dotenv": "^16.4.5",
    "inquirer": "^9.2.23",
    "materials-agents": "file:../materials-agents",
    "canvas": "^3.2.1",
    "openai": "^4.77.0"
  },
  "devDependencies": {
    "@types/inquirer": "^9.0.7",
    "@types/node": "^20.14.0",
    "esbuild": "^0.27.3",
    "tsx": "^4.15.0",
    "typescript": "^5.4.5"
  },
  "peerDependencies": {
    "canvas": "^3.2.1"
  },
  "peerDependenciesMeta": {
    "canvas": {
      "optional": true
    }
  }
}
```

### pnpm-workspace.yaml

```yaml
onlyBuiltDependencies:
  - canvas
```

### scripts/build.mjs

```
import * as esbuild from 'esbuild';
import { readdirSync, statSync, mkdirSync } from 'fs';
import { join, relative } from 'path';
import { fileURLToPath } from 'url';
import { dirname } from 'path';

const __dirname = dirname(fileURLToPath(import.meta.url));
const srcDir = join(__dirname, '../src');
const outDir = join(__dirname, '../dist');

function getAllTsFiles(dir, base = dir) {
  const files = [];
  for (const name of readdirSync(dir)) {
    const full = join(dir, name);
    if (statSync(full).isDirectory()) {
      if (name !== 'node_modules') files.push(...getAllTsFiles(full, base));
    } else if (name.endsWith('.ts') && !name.endsWith('.d.ts')) {
      files.push(relative(base, full));
    }
  }
  return files;
}

const entryPoints = getAllTsFiles(srcDir).map((f) => join(srcDir, f));

await esbuild.build({
  entryPoints,
  outdir: outDir,
  outbase: srcDir,
  format: 'esm',
  platform: 'node',
  target: 'node18',
  sourcemap: true,
  packages: 'external',
});

console.log('Build done.');
```

### src/commands/generate.ts

```typescript
import chalk from 'chalk';
import inquirer from 'inquirer';
import { renderSchema } from '../utils/canvas.js';

export interface GenerateOptions {
  output?: string;
  format?: string;
  width?: string;
  height?: string;
  outputSchema?: string;
  model?: string;
  apiKey?: string;
  baseUrl?: string;
  interactive?: boolean;
}

export async function generateCommand(
  promptArg: string | undefined,
  options: GenerateOptions
): Promise<void> {
  let prompt = promptArg;

  if (!prompt && !options.interactive) {
    const answers = await inquirer.prompt([
      {
        type: 'input',
        name: 'prompt',
        message: 'Describe the image to generate:',
        validate: (input: string) => input.trim().length > 0 || 'Prompt cannot be empty',
      },
    ]);
    prompt = answers.prompt;
  }

  if (options.interactive && !prompt) {
    const answers = await inquirer.prompt([
      {
        type: 'input',
        name: 'prompt',
        message: 'Describe the image to generate:',
        validate: (input: string) => input.trim().length > 0 || 'Prompt cannot be empty',
      },
    ]);
    prompt = answers.prompt;
  }

  if (!prompt || !prompt.trim()) {
    console.error(chalk.red('Error:') + ' Prompt is required');
    process.exit(1);
  }

  const apiKey = options.apiKey || process.env.OPENAI_API_KEY;
  if (!apiKey) {
    console.error(chalk.red('Error:') + ' OPENAI_API_KEY is required for generate. Set it in env or use --api-key.');
    process.exit(1);
  }

  let schema: object;
  try {
    const agents = await import('materials-agents');
    const generateSchema = (agents as any).generateSchema ?? (agents as any).default?.generateSchema;
    if (typeof generateSchema !== 'function') {
      console.error(chalk.red('Error:') + ' materials-agents does not export generateSchema. Install materials-agents for AI generate.');
      process.exit(1);
    }
    schema = await generateSchema(prompt.trim(), {
      apiKey,
      model: options.model || process.env.OPENAI_MODEL,
      baseUrl: options.baseUrl || process.env.OPENAI_BASE_URL,
    });
  } catch (err: any) {
    if (err?.code === 'MODULE_NOT_FOUND' || err?.message?.includes('materials-agents')) {
      console.error(chalk.red('Error:') + ' materials-agents not installed. Run: pnpm add materials-agents');
      console.error(chalk.gray('  Then use OPENAI_API_KEY and run: materials generate "<prompt>"'));
      process.exit(1);
    }
    throw err;
  }

  const outputPath = options.output || './output.png';
  const format = (options.format as 'png' | 'jpg') || 'png';
  const width = options.width ? parseInt(options.width, 10) : (schema as any)?.width ?? 800;
  const height = options.height ? parseInt(options.height, 10) : (schema as any)?.height ?? 600;

  console.log(chalk.blue('Rendering generated schema to:'), outputPath);
  try {
    await renderSchema({
      schemaData: schema,
      outputPath,
      format,
      width,
      height,
    });
    console.log(chalk.green('✓') + ` Image rendered: ${outputPath}`);
  } catch (error) {
    console.error(chalk.red('Error:'), error instanceof Error ? error.message : String(error));
    process.exit(1);
  }

  if (options.outputSchema) {
    const { writeFile } = await import('fs/promises');
    await writeFile(options.outputSchema, JSON.stringify(schema, null, 2), 'utf-8');
    console.log(chalk.green('✓') + ` Schema saved: ${options.outputSchema}`);
  }
}
```

### src/commands/render.ts

```typescript
import chalk from 'chalk';
import inquirer from 'inquirer';
import { renderSchema, loadSchema, saveSchema } from '../utils/canvas.js';

export interface RenderOptions {
  schema?: string;
  output?: string;
  format?: string;
  width?: string;
  height?: string;
  outputSchema?: string;
  interactive?: boolean;
}

export async function renderCommand(schemaArg: string | undefined, options: RenderOptions): Promise<void> {
  let schemaPath = schemaArg || options.schema;
  let schemaData: object | undefined;

  if (!schemaPath && !options.interactive) {
    const answers = await inquirer.prompt([
      {
        type: 'input',
        name: 'schemaPath',
        message: 'Enter path to the JSON schema file:',
        validate: (input: string) => input.trim().length > 0 || 'Schema path cannot be empty'
      }
    ]);
    schemaPath = answers.schemaPath;
  }

  if (options.interactive && !schemaPath) {
    const answers = await inquirer.prompt([
      {
        type: 'input',
        name: 'schemaPath',
        message: 'Enter path to the JSON schema file:',
        validate: (input: string) => input.trim().length > 0 || 'Schema path cannot be empty'
      }
    ]);
    schemaPath = answers.schemaPath;
  }

  if (!schemaPath) {
    console.error(chalk.red('Error:') + ' Schema file path is required');
    process.exit(1);
  }

  console.log(chalk.blue('Loading schema from:'), schemaPath);

  try {
    schemaData = await loadSchema(schemaPath);
  } catch (error) {
    console.error(chalk.red('Failed to load schema:'), error instanceof Error ? error.message : String(error));
    process.exit(1);
  }

  const outputPath = options.output || './output.png';
  const format = (options.format as 'png' | 'jpg') || 'png';
  // Use schema dimensions if width/height not explicitly provided
  const width = options.width ? parseInt(options.width, 10) : ((schemaData as any)?.width || 800);
  const height = options.height ? parseInt(options.height, 10) : ((schemaData as any)?.height || 600);

  console.log(chalk.blue('Rendering to:'), outputPath);
  console.log(chalk.gray(`  Format: ${format}`));
  console.log(chalk.gray(`  Size: ${width}x${height}`));

  try {
    await renderSchema({
      schemaPath,
      outputPath,
      format,
      width,
      height,
    });
    console.log(chalk.green('✓') + ` Image rendered successfully: ${outputPath}`);
  } catch (error) {
    const err = error instanceof Error ? error : new Error(String(error));
    const errorMessage = err.message;
    console.error(chalk.red('Error:'), errorMessage);
    if (err.stack) {
      console.error(chalk.gray('\nDetails:'));
      console.error(chalk.gray(err.stack));
    }
    if (errorMessage.includes('node-canvas') || errorMessage.includes('canvas')) {
      console.error(chalk.yellow('\nTroubleshooting:'));
      console.error('  https://github.com/Automattic/node-canvas#installation');
    }
    process.exit(1);
  }

  if (options.outputSchema) {
    try {
      await saveSchema(schemaData, options.outputSchema);
      console.log(chalk.green('✓') + ` Schema saved to: ${options.outputSchema}`);
    } catch (error) {
      console.error(chalk.red('Failed to save schema:'), error instanceof Error ? error.message : String(error));
    }
  }
}
```

### src/commands/validate.ts

```typescript
import chalk from 'chalk';
import inquirer from 'inquirer';
import { loadSchema } from '../utils/canvas.js';

interface ValidationResult {
  valid: boolean;
  errors: string[];
  warnings: string[];
}

const RENDER_DATA_SCHEMA_FIELDS = {
  RenderData: ['id', 'width', 'height', 'layers'],
  TextRenderData: ['id', 'type', 'x', 'y', 'width', 'height', 'content', 'style'],
  ImgRenderData: ['id', 'type', 'x', 'y'],
  ContainerRenderData: ['id', 'type', 'layers'],
  ShapeRenderData: ['id', 'type', 'shapes'],
};

function validateValue(value: unknown, path: string): ValidationResult {
  const errors: string[] = [];
  const warnings: string[] = [];

  if (value === null || value === undefined) {
    errors.push(`${path}: value is null or undefined`);
    return { valid: false, errors, warnings };
  }

  if (typeof value === 'object') {
    if (Array.isArray(value)) {
      if (value.length === 0) {
        warnings.push(`${path}: array is empty`);
      }
      for (let i = 0; i < value.length; i++) {
        const itemResult = validateValue(value[i], `${path}[${i}]`);
        errors.push(...itemResult.errors);
        warnings.push(...itemResult.warnings);
      }
    } else {
      const obj = value as Record<string, unknown>;

      // Check for required fields based on type
      const type = obj.type as string;
      if (type && RENDER_DATA_SCHEMA_FIELDS[type as keyof typeof RENDER_DATA_SCHEMA_FIELDS]) {
        const requiredFields = RENDER_DATA_SCHEMA_FIELDS[type as keyof typeof RENDER_DATA_SCHEMA_FIELDS];
        for (const field of requiredFields) {
          if (!(field in obj)) {
            errors.push(`${path}: missing required field "${field}" for type "${type}"`);
          }
        }
      }

      // Validate field types
      if ('x' in obj && typeof obj.x !== 'number') {
        errors.push(`${path}.x: must be a number`);
      }
      if ('y' in obj && typeof obj.y !== 'number') {
        errors.push(`${path}.y: must be a number`);
      }
      if ('width' in obj && typeof obj.width !== 'number') {
        errors.push(`${path}.width: must be a number`);
      }
      if ('height' in obj && typeof obj.height !== 'number') {
        errors.push(`${path}.height: must be a number`);
      }
      if ('rotate' in obj && typeof obj.rotate !== 'number') {
        errors.push(`${path}.rotate: must be a number`);
      }
      if ('layers' in obj && !Array.isArray(obj.layers)) {
        errors.push(`${path}.layers: must be an array`);
      } else if ('layers' in obj && Array.isArray(obj.layers)) {
        for (let i = 0; i < obj.layers.length; i++) {
          const layerResult = validateValue(obj.layers[i], `${path}.layers[${i}]`);
          errors.push(...layerResult.errors);
          warnings.push(...layerResult.warnings);
        }
      }
    }
  } else if (typeof value === 'string') {
    if (value.trim().length === 0) {
      warnings.push(`${path}: string is empty`);
    }
  }

  return { valid: errors.length === 0, errors, warnings };
}

function validateSchema(schema: unknown): ValidationResult {
  const errors: string[] = [];
  const warnings: string[] = [];

  if (!schema || typeof schema !== 'object') {
    errors.push('Schema must be an object');
    return { valid: false, errors, warnings };
  }

  const obj = schema as Record<string, unknown>;

  // Check top-level fields
  if (!obj.id) {
    errors.push('Schema missing required field: "id"');
  }

  if (!obj.width) {
    errors.push('Schema missing required field: "width"');
  } else if (typeof obj.width !== 'number') {
    errors.push('Schema field "width" must be a number');
  }

  if (!obj.height) {
    errors.push('Schema missing required field: "height"');
  } else if (typeof obj.height !== 'number') {
    errors.push('Schema field "height" must be a number');
  }

  if (!obj.layers) {
    errors.push('Schema missing required field: "layers"');
  } else if (!Array.isArray(obj.layers)) {
    errors.push('Schema field "layers" must be an array');
  } else {
    // Validate each layer
    for (let i = 0; i < obj.layers.length; i++) {
      const layer = obj.layers[i];
      const layerResult = validateValue(layer, `layers[${i}]`);
      errors.push(...layerResult.errors);
      warnings.push(...layerResult.warnings);

      // Check for type field
      if (layer && typeof layer === 'object') {
        const layerObj = layer as Record<string, unknown>;
        if (!layerObj.type) {
          errors.push(`layers[${i}]: missing required field "type"`);
        }
      }
    }
  }

  return { valid: errors.length === 0, errors, warnings };
}

export interface ValidateOptions {
  schema?: string;
  interactive?: boolean;
}

export async function validateCommand(schemaArg: string | undefined, options: ValidateOptions): Promise<void> {
  let schemaPath = schemaArg || options.schema;

  if (!schemaPath && !options.interactive) {
    const answers = await inquirer.prompt([
      {
        type: 'input',
        name: 'schemaPath',
        message: 'Enter path to the JSON schema file:',
        validate: (input: string) => input.trim().length > 0 || 'Schema path cannot be empty'
      }
    ]);
    schemaPath = answers.schemaPath;
  }

  if (options.interactive && !schemaPath) {
    const answers = await inquirer.prompt([
      {
        type: 'input',
        name: 'schemaPath',
        message: 'Enter path to the JSON schema file:',
        validate: (input: string) => input.trim().length > 0 || 'Schema path cannot be empty'
      }
    ]);
    schemaPath = answers.schemaPath;
  }

  if (!schemaPath) {
    console.error(chalk.red('Error:') + ' Schema file path is required');
    process.exit(1);
  }

  console.log(chalk.blue('Validating schema:'), schemaPath);

  let schema: object;
  try {
    schema = await loadSchema(schemaPath);
  } catch (error) {
    console.error(chalk.red('Failed to load schema:'), error instanceof Error ? error.message : String(error));
    process.exit(1);
  }

  const result = validateSchema(schema);

  if (result.valid) {
    console.log(chalk.green('✓') + ' Schema is valid');
  } else {
    console.log(chalk.red('✗') + ' Schema validation failed');
  }

  if (result.errors.length > 0) {
    console.log(chalk.red('\nErrors:'));
    for (const error of result.errors) {
      console.log(chalk.red('  - ') + error);
    }
  }

  if (result.warnings.length > 0) {
    console.log(chalk.yellow('\nWarnings:'));
    for (const warning of result.warnings) {
      console.log(chalk.yellow('  - ') + warning);
    }
  }

  if (!result.valid) {
    process.exit(1);
  }
}
```

### src/declare-render.d.ts

```typescript
declare module 'declare-render/node.js' {
  export class Renderer {
    constructor(schema: any);
    draw(): Promise<Buffer | Blob>;
  }
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { Command } from 'commander';
import { renderCommand } from './commands/render.js';
import { validateCommand } from './commands/validate.js';

const program = new Command();

program
  .name('materials')
  .description('Render JSON schemas to images, validate schemas, or generate from prompts')
  .version('1.0.0');

program
  .command('render [schema]')
  .description('Render a JSON schema file to an image')
  .option('-s, --schema <path>', 'Path to schema file')
  .option('-o, --output <path>', 'Output image path', './output.png')
  .option('-f, --format <png|jpg>', 'Output format', 'png')
  .option('-w, --width <px>', 'Canvas width')
  .option('-h, --height <px>', 'Canvas height')
  .option('--output-schema <path>', 'Save normalized schema to path')
  .option('-i, --interactive', 'Prompt for inputs')
  .action(async (schemaArg: string | undefined, options) => {
    await renderCommand(schemaArg, options);
  });

program
  .command('validate [schema]')
  .description('Validate a schema against the render data schema')
  .option('-s, --schema <path>', 'Path to schema file')
  .option('-i, --interactive', 'Prompt for schema path')
  .action(async (schemaArg: string | undefined, options) => {
    await validateCommand(schemaArg, options);
  });

program
  .command('generate [prompt]')
  .description('Use AI to generate a schema from a prompt, then render')
  .option('-o, --output <path>', 'Output image path', './output.png')
  .option('-f, --format <png|jpg>', 'Output format', 'png')
  .option('-w, --width <px>', 'Canvas width')
  .option('-h, --height <px>', 'Canvas height')
  .option('--output-schema <path>', 'Save generated schema to path')
  .option('--model <name>', 'OpenAI model')
  .option('--api-key <key>', 'OpenAI API key')
  .option('--base-url <url>', 'OpenAI API base URL')
  .option('-i, --interactive', 'Prompt for inputs')
  .action(async (promptArg: string | undefined, options) => {
    const mod = await import('./commands/generate.js');
    await mod.generateCommand(promptArg, options);
  });

program.parse();
```

### src/utils/canvas.ts

```typescript
import { readFile, writeFile, mkdir } from 'fs/promises';
import { dirname } from 'path';
import { existsSync } from 'fs';

type RenderFunction = (schema: any, options: any) => Promise<Buffer>;

let renderFn: RenderFunction | null = null;

async function loadDeclareRender(): Promise<RenderFunction> {
  if (renderFn) return renderFn;

  try {
    const nodeModule = await import('declare-render/node');
    const { Renderer } = nodeModule;

    if (Renderer) {
      // declare-render/node exports Renderer(schema) only; it uses NodeCanvasEngine internally.
      // Schema must have width, height; output.type controls png/jpg.
      // Type assertion: package types point at base Renderer(schema, engine); node entry uses Renderer(schema).
      const NodeRenderer = Renderer as unknown as new (schema: object) => { draw: () => Promise<Buffer | Blob> };
      renderFn = async (schema: any, options: any) => {
        const schemaWithOptions = {
          ...schema,
          width: options.width ?? schema.width ?? 800,
          height: options.height ?? schema.height ?? 600,
          output: { type: (options.format === 'jpg' ? 'jpg' : 'png') as 'png' | 'jpg' },
        };
        const renderer = new NodeRenderer(schemaWithOptions);
        const buffer = await renderer.draw();
        return Buffer.isBuffer(buffer) ? buffer : Buffer.from(await (buffer as Blob).arrayBuffer());
      };
      return renderFn;
    }

    throw new Error('declare-render module not properly exported');
  } catch (error: any) {
    const errMsg = error?.message || String(error);
    const originalStack = error?.stack;
    if (errMsg.includes('canvas') || errMsg.includes('Cannot find module') ||
        errMsg.includes('MODULE_NOT_FOUND') || errMsg.includes('node-canvas')) {
      const help =
        `Failed to load declare-render (requires the canvas package).\n\n` +
        `Original error: ${errMsg}\n\n` +
        `This is likely because the canvas package is not properly installed.\n` +
        `Please visit the canvas (node-canvas) installation guide for help:\n` +
        `  https://github.com/Automattic/node-canvas#installation\n\n` +
        `Common solutions:\n` +
        `- macOS: brew install pkg-config cairo pango jpeg giflib librsvg pixman\n` +
        `- Ubuntu/Debian: sudo apt-get install libcairo2-dev libjpeg-dev libpango1.0-dev libgif-dev librsvg2-dev\n` +
        `- Windows: npm install --global --production windows-build-tools\n\n` +
        `Then reinstall: pnpm install`;
      const e = new Error(help);
      if (originalStack) e.cause = error;
      throw e;
    }
    throw error;
  }
}

export interface RenderOptions {
  schemaPath?: string;
  schemaData?: object;
  outputPath: string;
  format: 'png' | 'jpg';
  width: number;
  height: number;
}

export async function renderSchema(options: RenderOptions): Promise<void> {
  const render = await loadDeclareRender();

  let schemaData: object;

  if (options.schemaPath) {
    const content = await readFile(options.schemaPath, 'utf-8');
    try {
      schemaData = JSON.parse(content);
    } catch {
      throw new Error(`Invalid JSON in schema file: ${options.schemaPath}`);
    }
  } else if (options.schemaData) {
    schemaData = options.schemaData;
  } else {
    throw new Error('Either schemaPath or schemaData must be provided');
  }

  // Schema normalization is now handled by declare-render internally

  const buffer = await render(schemaData, {
    width: options.width,
    height: options.height,
    format: options.format,
  });

  const outputDir = dirname(options.outputPath);
  if (!existsSync(outputDir)) {
    await mkdir(outputDir, { recursive: true });
  }

  await writeFile(options.outputPath, buffer);
}

export async function saveSchema(schemaData: object, outputPath: string): Promise<void> {
  const outputDir = dirname(outputPath);
  if (!existsSync(outputDir)) {
    await mkdir(outputDir, { recursive: true });
  }
  await writeFile(outputPath, JSON.stringify(schemaData, null, 2), 'utf-8');
}

export async function loadSchema(schemaPath: string): Promise<object> {
  const content = await readFile(schemaPath, 'utf-8');
  try {
    return JSON.parse(content);
  } catch {
    throw new Error(`Invalid JSON in schema file: ${schemaPath}`);
  }
}
```

### src/utils/errors.ts

```typescript
export class CLIError extends Error {
  constructor(message: string, public code?: string) {
    super(message);
    this.name = 'CLIError';
  }
}

export class ValidationError extends CLIError {
  constructor(message: string) {
    super(message, 'VALIDATION_ERROR');
    this.name = 'ValidationError';
  }
}

export class CanvasError extends CLIError {
  constructor(message: string) {
    super(message, 'CANVAS_ERROR');
    this.name = 'CanvasError';
  }
}

export class AIError extends CLIError {
  constructor(message: string) {
    super(message, 'AI_ERROR');
    this.name = 'AIError';
  }
}

export function formatError(error: unknown): string {
  if (error instanceof Error) {
    return error.message;
  }
  return String(error);
}

export function getNodeCanvasInstallHelp(): string {
  const platform = process.platform;
  let installCmd = '';

  switch (platform) {
    case 'darwin':
      installCmd = 'brew install pkg-config cairo pango jpeg giflib librsvg pixman';
      break;
    case 'linux':
      installCmd = 'sudo apt-get install libcairo2-dev libjpeg-dev libpango1.0-dev libgif-dev librsvg2-dev';
      break;
    case 'win32':
      installCmd = 'npm install --global --production windows-build-tools';
      break;
    default:
      installCmd = 'See https://github.com/Automattic/node-canvas#installation';
  }

  return `
Please install the required dependencies:

${installCmd}

Then reinstall the dependencies:
  npm install

For more information, visit:
  https://github.com/Automattic/node-canvas#installation
`;
}
```

### src/utils/install.ts

```typescript
import { execSync } from 'child_process';
import chalk from 'chalk';

export interface SystemDeps {
  name: string;
  command: string;
  required: boolean;
}

export const requiredDeps: SystemDeps[] = [
  { name: 'pkg-config', command: 'pkg-config --version', required: true },
  { name: 'cairo', command: 'pkg-config --exists cairo', required: true },
  { name: 'pango', command: 'pkg-config --exists pango-1.0', required: true },
  { name: 'jpeg', command: 'pkg-config --exists libjpeg', required: false },
  { name: 'giflib', command: 'pkg-config --exists giflib', required: false },
  { name: 'librsvg', command: 'pkg-config --exists librsvg-2.0', required: false },
  { name: 'pixman', command: 'pkg-config --exists pixman-1', required: false },
];

export function checkSystemDeps(): { missing: string[]; optional: string[] } {
  const missing: string[] = [];
  const optional: string[] = [];

  for (const dep of requiredDeps) {
    try {
      execSync(dep.command, { stdio: 'ignore' });
    } catch {
      if (dep.required) {
        missing.push(dep.name);
      } else {
        optional.push(dep.name);
      }
    }
  }

  return { missing, optional };
}

export function getInstallInstructions(): string {
  const platform = process.platform;

  switch (platform) {
    case 'darwin':
      return `
For macOS, install the required dependencies using Homebrew:

  brew install pkg-config cairo pango jpeg giflib librsvg pixman

Then rebuild node-canvas:

  npm rebuild canvas

Or reinstall your dependencies:

  npm install
`;
    case 'linux':
      return `
For Ubuntu/Debian, install the required dependencies:

  sudo apt-get update
  sudo apt-get install libcairo2-dev libjpeg-dev libpango1.0-dev libgif-dev librsvg2-dev libpixman1-dev

Then rebuild node-canvas:

  npm rebuild canvas

Or reinstall your dependencies:

  npm install
`;
    case 'win32':
      return `
For Windows, install the required tools:

  npm install --global --production windows-build-tools

Then rebuild node-canvas:

  npm rebuild canvas

Or reinstall your dependencies:

  npm install
`;
    default:
      return `
For your platform, please visit the node-canvas installation guide:

  https://github.com/Automattic/node-canvas#installation
`;
  }
}

export function displayInstallHelp(missing: string[], optional: string[]): void {
  console.error(chalk.red('\n✗ Missing required system dependencies:'));
  console.error(chalk.gray('  ' + missing.join(', ')));

  if (optional.length > 0) {
    console.error(chalk.yellow('\n⚠ Missing optional dependencies:'));
    console.error(chalk.gray('  ' + optional.join(', ')));
  }

  console.error(chalk.blue('\n' + getInstallInstructions()));

  console.error(chalk.gray('For more information, visit:'));
  console.error(chalk.gray('  https://github.com/Automattic/node-canvas#installation'));
}

export async function tryLoadCanvas(): Promise<boolean> {
  try {
    await import('canvas');
    return true;
  } catch {
    return false;
  }
}
```

### test-schema.json

```json
{
  "id": "test-canvas",
  "width": 400,
  "height": 300,
  "layers": [
    {
      "id": "bg",
      "type": "shape",
      "x": 0,
      "y": 0,
      "shapes": [
        {
          "type": "fillRect",
          "x": 0,
          "y": 0,
          "width": 400,
          "height": 300,
          "style": {
            "fillStyle": "#f0f0f0"
          }
        }
      ]
    },
    {
      "id": "text-1",
      "type": "text",
      "x": 50,
      "y": 125,
      "width": 300,
      "height": 50,
      "content": "Hello Materials CLI!",
      "style": {
        "fontName": "Arial",
        "fontSize": 32,
        "color": "#333333",
        "align": "center"
      }
    }
  ]
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "lib": ["ES2022"],
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "allowSyntheticDefaultImports": true,
    "types": ["node"]
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
```

