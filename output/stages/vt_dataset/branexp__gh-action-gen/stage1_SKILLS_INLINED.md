---
name: gh-action-gen
description: Generate GitHub Actions workflows from plain English. Use when setting up CI.
---

# GitHub Action Generator

Stop copy-pasting workflow YAML from StackOverflow. Describe what you want and get a working GitHub Actions workflow.

**One command. Zero config. Just works.**

## Quick Start

```bash
npx ai-github-action "test and deploy on push to main"
```

## What It Does

- Generates complete GitHub Actions workflow files
- Handles common patterns like test, build, deploy
- Includes caching for faster runs
- Supports multiple deploy targets

## Usage Examples

```bash
# Test and deploy
npx ai-github-action "test and deploy on push to main"

# PR checks
npx ai-github-action "run eslint and prettier on PRs" --install

# Docker workflow
npx ai-github-action "build docker image and push to ECR" -o deploy.yml

# Scheduled job
npx ai-github-action "run database backup every night at 2am"
```

## Best Practices

- **Use secrets** - never hardcode credentials
- **Cache dependencies** - saves minutes per run
- **Fail fast** - run quick checks first
- **Use matrix builds** - test multiple node versions

## When to Use This

- Setting up CI for a new repo
- Adding deployment automation
- Creating custom workflows
- Learning GitHub Actions syntax

## Part of the LXGIC Dev Toolkit

This is one of 110+ free developer tools built by LXGIC Studios. No paywalls, no sign-ups, no API keys on free tiers. Just tools that work.

**Find more:**
- GitHub: https://github.com/LXGIC-Studios
- Twitter: https://x.com/lxgicstudios
- Substack: https://lxgicstudios.substack.com
- Website: https://lxgicstudios.com

## Requirements

No install needed. Just run with npx. Node.js 18+ recommended. Needs OPENAI_API_KEY environment variable.

```bash
npx ai-github-action --help
```

## How It Works

Takes your plain English description and generates GitHub Actions YAML with the right triggers, jobs, and steps. The AI knows common patterns and best practices for different workflows.

## License

MIT. Free forever. Use it however you want.

## [Additional Markdown]

### README.md

# ai-github-action

Generate GitHub Actions workflows from plain English. Stop copy-pasting from StackOverflow.

## Install

```bash
npm install -g ai-github-action
```

## Usage

```bash
npx ai-github-action "test and deploy on push to main"
npx ai-github-action "run eslint and prettier on PRs" --install
npx ai-github-action "build docker image and push to ECR" -o deploy.yml
```

## Options

- `--install` - Write directly to `.github/workflows/`
- `-o, --output <file>` - Write to specific file

## Setup

```bash
export OPENAI_API_KEY=sk-...
```

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "branexp",
  "slug": "gh-action-gen",
  "displayName": "GitHub Action Generator",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770916616701,
    "commit": "https://github.com/openclaw/skills/commit/d4d2f78f4431ccf92373ea6a46747085c6a277ac"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "ai-github-action",
  "version": "1.0.0",
  "description": "Generate GitHub Actions workflows from plain English descriptions",
  "main": "dist/index.js",
  "bin": { "ai-github-action": "dist/cli.js" },
  "scripts": { "build": "tsc" },
  "keywords": ["github", "actions", "ci", "cd", "workflow", "ai"],
  "license": "MIT",
  "dependencies": { "commander": "^12.1.0", "openai": "^4.73.0", "ora": "^5.4.1" },
  "devDependencies": { "typescript": "^5.6.0", "@types/node": "^22.0.0" },
  "author": "LXGIC Studios",
  "repository": { "type": "git", "url": "https://github.com/lxgicstudios/ai-github-action" }
}
```

### src/cli.ts

```typescript
#!/usr/bin/env node

import { Command } from "commander";
import ora from "ora";
import * as fs from "fs";
import * as path from "path";
import { generateWorkflow } from "./index";

const program = new Command();

program
  .name("ai-github-action")
  .description("Generate GitHub Actions workflows from plain English")
  .version("1.0.0")
  .argument("<description>", "Describe the workflow you need")
  .option("-o, --output <file>", "Output file path")
  .option("--install", "Write to .github/workflows/ directory", false)
  .action(async (description, opts) => {
    const spinner = ora("Generating workflow...").start();
    try {
      const yaml = await generateWorkflow(description);
      spinner.stop();
      if (opts.install) {
        const dir = ".github/workflows";
        fs.mkdirSync(dir, { recursive: true });
        const file = path.join(dir, "ai-generated.yml");
        fs.writeFileSync(file, yaml);
        console.log(`Workflow written to ${file}`);
      } else if (opts.output) {
        fs.writeFileSync(opts.output, yaml);
        console.log(`Workflow written to ${opts.output}`);
      } else {
        console.log("\n" + yaml + "\n");
      }
    } catch (err: any) {
      spinner.fail(err.message);
      process.exit(1);
    }
  });

program.parse();
```

### src/index.ts

```typescript
import OpenAI from "openai";

const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

export async function generateWorkflow(description: string): Promise<string> {
  const res = await openai.chat.completions.create({
    model: "gpt-4o-mini",
    messages: [
      {
        role: "system",
        content: "You are a DevOps expert. Generate a complete GitHub Actions workflow YAML file based on the description. Use best practices: proper triggers, caching, environment variables, and job dependencies. Return ONLY the YAML content, no explanation.",
      },
      {
        role: "user",
        content: `Create a GitHub Actions workflow: ${description}`,
      },
    ],
    temperature: 0.3,
  });
  return res.choices[0].message.content || "";
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "outDir": "dist",
    "rootDir": "src",
    "esModuleInterop": true,
    "strict": true,
    "resolveJsonModule": true,
    "declaration": true
  },
  "include": ["src"]
}
```

