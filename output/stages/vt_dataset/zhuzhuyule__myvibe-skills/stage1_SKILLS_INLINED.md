---
name: myvibe-publish
description: Publish static HTML, ZIP archive, or directory to MyVibe. Use this skill when user wants to publish web content to MyVibe.
---

# MyVibe Publish

Publish web content (HTML file, ZIP archive, or directory) to MyVibe.

## Prerequisites

- Node.js 18 or later
- All script executions in this skill require network access. Always run Bash commands with `sandbox_permissions=require_escalated` to ensure network permissions are enabled.
- The deployment and screenshot generation may take a few minutes. Use a 10-minute (600000ms) timeout for publish commands.

## Usage

```bash
/myvibe:myvibe-publish --file ./dist.zip      # Publish ZIP
/myvibe:myvibe-publish --file ./index.html    # Publish HTML
/myvibe:myvibe-publish --dir ./dist           # Publish directory
/myvibe:myvibe-publish --url https://example.com/app  # Import from URL
/myvibe:myvibe-publish --dir ./dist --new     # Force new Vibe
/myvibe:myvibe-publish --dir ./dist --did z2qaXXX    # Update specific Vibe
```

## Options

| Option | Alias | Description |
|--------|-------|-------------|
| `--file <path>` | `-f` | Path to HTML file or ZIP archive |
| `--dir <path>` | `-d` | Directory to compress and publish |
| `--url <url>` | `-u` | URL to import and publish |
| `--hub <url>` | `-h` | MyVibe URL (default: https://www.myvibe.so/) |
| `--title <title>` | `-t` | Project title |
| `--desc <desc>` | | Project description |
| `--visibility <vis>` | `-v` | Visibility: public or private (default: public) |
| `--did <did>` | | Vibe DID for version update (overrides auto-detection) |
| `--new` | | Force create new Vibe, ignore publish history |

## Workflow Overview

1. **Detect Project Type** → if no build needed, start screenshot in background
2. **Build** (if needed) → then start screenshot in background
3. **Metadata Analysis** → extract title, description, tags
4. **Confirm Publish** → show metadata, get user confirmation
5. **Execute Publish** → script auto-reads screenshot result
6. **Return Result** → show publish URL

**First tool call - execute in parallel:**
- `Read`: source file or main files in directory
- `Bash`: `git remote get-url origin 2>/dev/null || echo "Not a git repo"`
- `Bash`: `node {skill_path}/scripts/utils/fetch-tags.mjs --hub {hub}`

---

## Step 1: Detect Project Type

| Check | Project Type | Next Step |
|-------|-------------|-----------|
| `--file` with HTML/ZIP | **Single File** | → Start screenshot, then Step 3 |
| Has `dist/`, `build/`, or `out/` with index.html | **Pre-built** | → Step 2 (confirm rebuild) |
| Has `package.json` with build script, no output | **Buildable** | → Step 2 (build first) |
| Multiple `package.json` or workspace config | **Monorepo** | → Step 2 (select app) |
| Has `index.html` at root, no `package.json` | **Static** | → Start screenshot, then Step 3 |

**Start screenshot for non-build projects** (run_in_background: true):

For directory source (`--dir`):
```bash
node {skill_path}/scripts/utils/generate-screenshot.mjs --dir {publish_target} --hub {hub}
```

For single file source (`--file`):
```bash
node {skill_path}/scripts/utils/generate-screenshot.mjs --file {publish_target} --hub {hub}
```

IMPORTANT: Use `--file` when the source is a single HTML file, and `--dir` when it is a directory. The flag must match the `source.type` in the publish config so that both scripts calculate the same hash for the screenshot result file.

**After starting the screenshot background task**, use `TaskOutput` (with `block: false`) to check the task output before proceeding. If the output contains "agent-browser is not installed" or "Chromium is not installed":

1. Install agent-browser: `npm install -g agent-browser && agent-browser install`
2. Re-run the screenshot command (same command as above, run_in_background: true)
3. Check again with `TaskOutput` (block: false) to confirm it's running

This ensures the screenshot can complete successfully in the background while you continue with metadata analysis.

---

## Step 2: Build (if needed)

Detect package manager from lock files, build command from package.json scripts.

Use `AskUserQuestion` to confirm:
- **Pre-built**: "Rebuild or use existing output?"
- **Buildable**: "Build before publishing?"
- **Monorepo**: "Which app to publish?"

After build completes, start screenshot in background (same check as Step 1: use `TaskOutput` block: false to verify agent-browser is available, install if needed, then retry), then proceed to Step 3.

---

## Step 3: Metadata Analysis

### Extract title
Priority: `<title>` → `og:title` → package.json name → first `<h1>`

### Generate description (50-150 words, story-style)

Cover: **Why** (motivation) → **What** (functionality) → **Journey** (optional)

Sources: conversation history, README.md, source code, package.json, git log

Guidelines:
- Natural, conversational tone
- Focus on value and story, not technical specs
- Avoid generic "A web app built with React"

### Extract githubRepo
From git remote or package.json repository field. Convert SSH to HTTPS format.

### Match tags

Fetch tags: `node {skill_path}/scripts/utils/fetch-tags.mjs --hub {hub}`

| Tag Type | Match Method |
|----------|--------------|
| **techStackTags** | Match package.json dependencies against tag slug |
| **platformTags** | From conversation context (Claude Code, Cursor, etc.) |
| **modelTags** | From conversation context (Claude 3.5 Sonnet, GPT-4, etc.) |
| **categoryTags** | Infer from project (game libs → game, charts → viz) |

---

## Step 4: Confirm Publish

Display metadata and use `AskUserQuestion`:

```
Publishing to MyVibe:
──────────────────────
Title: [value]

Description:
[50-150 word story]

GitHub: [URL or "Not detected"]
Cover Image: [Will be included if ready]

Tags: Tech Stack: [...] | Platform: [...] | Category: [...] | Model: [...]
```

Options: "Publish" / "Edit details"

---

## Step 5: Execute Publish

**Check dependencies**: If `scripts/node_modules` missing, run `npm install` first.
The publish script automatically reads the screenshot result file. Execute publish directly:

Pass config via stdin:

```bash
node {skill_path}/scripts/publish.mjs --config-stdin <<'EOF'
{
  "source": { "type": "dir", "path": "./dist", "did": "z2qaXXXX" },
  "hub": "https://www.myvibe.so",
  "metadata": {
    "title": "My App",
    "description": "Story description here",
    "visibility": "public",
    "githubRepo": "https://github.com/user/repo",
    "platformTags": [1, 2],
    "techStackTags": [3, 4],
    "categoryTags": [5],
    "modelTags": [6]
  }
}
EOF
```

- `did` optional - for explicit version updates
- `coverImage` auto-read from `/tmp/myvibe-screenshot-{hash}.json`
- Screenshot result file cleaned up after publish

---

## Step 6: Return Result

After publish script completes, **check the script output** for these messages:

### Success Message
Always include the Vibe URL in your response:
```
Published successfully!
🔗 [URL]
```

### Upgrade Prompt (Important)
The script prints an upgrade prompt when updating an existing Vibe without version history enabled:
```
📦 Previous version overwritten. Want to keep version history?
   Upgrade to Creator → {hub}/pricing
```

**You MUST include this upgrade information in your response to the user if the script output contains it.** This helps free-tier users discover the version history feature.

---

## Error Handling

| Error | Action |
|-------|--------|
| Dependencies missing | Run `npm install` in scripts directory |
| 401/403 Auth error | Token auto-cleared, re-run to authorize |
| Build failed | Analyze error, offer fix, or publish source as-is |
| Screenshot failed | Skip coverImage, proceed without it |
| agent-browser missing | Run `npm install -g agent-browser && agent-browser install` |
| Script execution failed (network/sandbox) | Check if network permissions are enabled. Add `sandbox_permissions=require_escalated` and retry |
| Private mode is only available for Creator and Studio users | See "Private Mode Error Handling" below |

### Private Mode Error Handling

When publishing with `visibility: private` fails with "Private mode is only available for Creator and Studio users", use `AskUserQuestion` to let the user choose:

**Question:** "Private publishing requires a Creator or Studio subscription. How would you like to proceed?"

| Option | Label | Description |
|--------|-------|-------------|
| 1 | Publish as Public | Your Vibe will be visible to everyone. You can change this later after upgrading. |
| 2 | View Upgrade Options | Open the pricing page to explore subscription plans with private publishing. |

**Actions based on selection:**
- **Option 1**: Re-run publish with `visibility: "public"`, inform user the Vibe is now public
- **Option 2**: Display the pricing URL `{hub}/pricing` and stop the publish flow

## Notes

- Always analyze content for meaningful title/description - never use directory names
- Confirm with user before publishing
- Default hub: https://www.myvibe.so/
- Tags fetched fresh from API on each publish
- Publish history in `~/.myvibe/published.yaml` for auto version updates
- Use `--new` to force new Vibe instead of updating

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zhuzhuyule",
  "slug": "myvibe-skills",
  "displayName": "MyVibe Skills",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770729135272,
    "commit": "https://github.com/openclaw/skills/commit/e1a4f7d2bfb085e2cb69da9f3b1c58622693bf9d"
  },
  "history": []
}
```

### scripts/package.json

```json
{
  "name": "myvibe-publish-scripts",
  "version": "0.0.22",
  "type": "module",
  "description": "Scripts for publishing to MyVibe",
  "main": "publish.mjs",
  "scripts": {
    "publish": "node publish.mjs"
  },
  "dependencies": {
    "@aigne/cli": "^1.59.0",
    "@aigne/secrets": "^0.1.6",
    "archiver": "^7.0.1",
    "chalk": "^5.4.1",
    "js-yaml": "^4.1.0",
    "open": "^10.1.0",
    "ufo": "^1.5.4"
  }
}
```

### scripts/publish.mjs

```
#!/usr/bin/env node

import { existsSync, readFileSync, unlinkSync } from "node:fs";
import { stat } from "node:fs/promises";
import { resolve } from "node:path";
import chalk from "chalk";
import { joinURL } from "ufo";
import yaml from "js-yaml";

import { VIBE_HUB_URL_DEFAULT, API_PATHS, getScreenshotResultPath, isMainModule } from "./utils/constants.mjs";
import { getAccessToken } from "./utils/auth.mjs";
import { apiPatch, apiGet, subscribeToSSE, pollConversionStatus } from "./utils/http.mjs";
import { zipDirectory, getFileInfo } from "./utils/zip.mjs";
import { uploadFile, createVibeFromUrl } from "./utils/upload.mjs";
import { getPublishHistory, savePublishHistory } from "./utils/history.mjs";

/**
 * Try to read screenshot result from file with retries
 * @param {string} sourcePath - The source path (dir or file) for hash calculation
 * @param {number} maxRetries - Maximum number of retries (default: 3)
 * @param {number} retryDelay - Delay between retries in ms (default: 3000)
 * @returns {Promise<{success: boolean, url?: string, resultPath?: string}>}
 */
async function readScreenshotResult(sourcePath, maxRetries = 3, retryDelay = 3000) {
  const resultPath = getScreenshotResultPath(sourcePath);

  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      if (existsSync(resultPath)) {
        const content = readFileSync(resultPath, "utf-8");
        const result = JSON.parse(content);

        if (result.success && result.url) {
          console.log(chalk.green(`✓ Screenshot ready: ${result.url}`));
          return { ...result, resultPath };
        } else {
          // Screenshot failed, don't retry
          console.log(chalk.yellow(`Screenshot generation failed: ${result.error || "Unknown error"}`));
          return { success: false, resultPath };
        }
      }
    } catch (error) {
      // JSON parse error or other issues
      console.log(chalk.yellow(`Failed to read screenshot result: ${error.message}`));
    }

    // File not found, wait and retry (except on last attempt)
    if (attempt < maxRetries) {
      console.log(chalk.gray(`Screenshot not ready, waiting ${retryDelay / 1000}s... (attempt ${attempt}/${maxRetries})`));
      await new Promise((resolve) => setTimeout(resolve, retryDelay));
    }
  }

  console.log(chalk.yellow("Screenshot not available, proceeding without cover image"));
  return { success: false, resultPath };
}

/**
 * Main publish function
 */
async function publish(options) {
  const {
    file,
    dir,
    url,
    hub = VIBE_HUB_URL_DEFAULT,
    title,
    desc,
    visibility = "public",
    // Extended metadata fields from config
    coverImage,
    githubRepo,
    platformTags,
    techStackTags,
    categoryTags,
    modelTags,
    // Config file path (for cleanup after publish)
    configPath,
    // Version control options
    did: explicitDid,
    newVibe = false,
  } = options;

  let cleanup = null;

  try {
    // Validate input
    const inputCount = [file, dir, url].filter(Boolean).length;
    if (inputCount === 0) {
      throw new Error("Please provide one of: --file, --dir, or --url");
    }
    if (inputCount > 1) {
      throw new Error("Please provide only one of: --file, --dir, or --url");
    }

    console.log(chalk.bold("\n🚀 MyVibe Publish\n"));
    console.log(chalk.gray(`Hub: ${hub}`));

    // Get authorization
    const accessToken = await getAccessToken(hub);

    // Resolve source path for history lookup
    let sourcePath = null;
    if (dir) {
      sourcePath = resolve(dir);
    } else if (file) {
      sourcePath = resolve(file);
    } else if (url) {
      sourcePath = url;
    }

    // Determine DID for version update
    let existingDid = null;
    if (!newVibe) {
      if (explicitDid) {
        existingDid = explicitDid;
      } else if (sourcePath) {
        const history = await getPublishHistory(sourcePath, hub);
        if (history) {
          existingDid = history.did;
        }
      }
    }

    let did;
    let needsConversion = false;
    let versionHistoryEnabled;

    if (url) {
      // URL import mode
      const result = await createVibeFromUrl(url, hub, accessToken, {
        title,
        description: desc,
        visibility,
      });
      did = result.did;
      // URL imports don't need conversion
      needsConversion = false;
    } else {
      // File or directory upload mode
      let filePath;

      if (dir) {
        // Compress directory first
        const dirPath = resolve(dir);
        if (!existsSync(dirPath)) {
          throw new Error(`Directory not found: ${dirPath}`);
        }
        const dirStat = await stat(dirPath);
        if (!dirStat.isDirectory()) {
          throw new Error(`Not a directory: ${dirPath}`);
        }

        const zipResult = await zipDirectory(dirPath);
        filePath = zipResult.zipPath;
        cleanup = zipResult.cleanup;
      } else {
        // Use provided file
        filePath = resolve(file);
        if (!existsSync(filePath)) {
          throw new Error(`File not found: ${filePath}`);
        }

        const fileInfo = await getFileInfo(filePath);
        if (fileInfo.type !== "application/zip" && fileInfo.type !== "text/html") {
          throw new Error(`Unsupported file type: ${fileInfo.type}. Only ZIP and HTML files are supported.`);
        }
      }

      // Upload file with optional existing DID for version update
      const uploadResult = await uploadFile(filePath, hub, accessToken, { did: existingDid });
      did = uploadResult.did;
      needsConversion = uploadResult.status === "PENDING";
      versionHistoryEnabled = uploadResult.versionHistoryEnabled;
    }

    // Wait for conversion if needed
    if (needsConversion) {
      console.log(chalk.cyan("\nWaiting for conversion..."));

      const { origin } = new URL(hub);
      const streamUrl = joinURL(origin, API_PATHS.CONVERT_STREAM(did));
      const statusUrl = joinURL(origin, API_PATHS.CONVERSION_STATUS(did));

      try {
        // Try SSE stream first
        await subscribeToSSE(streamUrl, accessToken, hub, {
          onMessage: (message) => {
            console.log(chalk.gray(`  ${message}`));
          },
          onProgress: (data) => {
            if (data.message) {
              console.log(chalk.gray(`  ${data.message}`));
            }
          },
          onCompleted: (data) => {
            console.log(chalk.green("\n✅ Conversion completed!"));
          },
          onError: (error) => {
            console.log(chalk.red(`\n❌ Conversion error: ${error}`));
          },
        });
      } catch (sseError) {
        // Fallback to polling if SSE fails
        console.log(chalk.yellow("SSE connection failed, using polling..."));
        await pollConversionStatus(statusUrl, accessToken, hub, {
          onProgress: (status) => {
            console.log(chalk.gray(`  Status: ${status.status}`));
          },
          onCompleted: (status) => {
            console.log(chalk.green("\n✅ Conversion completed!"));
          },
          onError: (error) => {
            console.log(chalk.red(`\n❌ Conversion error: ${error}`));
          },
        });
      }
    }

    // Try to read screenshot result from file (if not already provided)
    // Only for dir/file mode, not URL import
    let finalCoverImage = coverImage;
    let screenshotResultPath = null;
    if (!finalCoverImage && sourcePath && !url) {
      console.log(chalk.cyan("\nChecking for screenshot..."));
      const screenshotResult = await readScreenshotResult(sourcePath);
      screenshotResultPath = screenshotResult.resultPath;
      if (screenshotResult.success && screenshotResult.url) {
        finalCoverImage = screenshotResult.url;
      }
    }

    // Execute publish action
    console.log(chalk.cyan("\nPublishing..."));

    const { origin } = new URL(hub);
    const actionUrl = joinURL(origin, API_PATHS.VIBE_ACTION(did));

    const actionData = {
      action: "publish",
    };

    if (title) actionData.title = title;
    if (desc) actionData.description = desc;
    if (visibility) actionData.visibility = visibility;
    // Extended metadata fields
    if (finalCoverImage) actionData.coverImage = finalCoverImage;
    if (githubRepo) actionData.githubRepo = githubRepo;
    if (platformTags && platformTags.length > 0) actionData.platformTags = platformTags;
    if (techStackTags && techStackTags.length > 0) actionData.techStackTags = techStackTags;
    if (categoryTags && categoryTags.length > 0) actionData.categoryTags = categoryTags;
    if (modelTags && modelTags.length > 0) actionData.modelTags = modelTags;

    const actionResult = await apiPatch(actionUrl, actionData, accessToken, hub);

    if (actionResult.success) {
      console.log(chalk.green.bold("\n✅ Published successfully!\n"));

      let vibeUrl = actionResult.contentUrl;
      if (!vibeUrl) {
        const vibeInfoUrl = joinURL(origin, API_PATHS.VIBE_INFO(did));
        const vibeInfo = await apiGet(vibeInfoUrl, accessToken, hub);
        vibeUrl = joinURL(hub, vibeInfo.userDid, did);
      }
      console.log(chalk.cyan(`🔗 ${vibeUrl}\n`));

      // Upgrade prompt: updating existing project + version history not enabled
      if (existingDid && versionHistoryEnabled === false) {
        const pricingUrl = joinURL(hub, "pricing");
        console.log(chalk.yellow("📦 Previous version overwritten. Want to keep version history?"));
        console.log(chalk.yellow(`   Upgrade to Creator → ${pricingUrl}\n`));
      }

      // Save publish history for future version updates
      if (sourcePath) {
        try {
          await savePublishHistory(sourcePath, hub, did, title || "");
        } catch (e) {
          // Ignore history save errors
        }
      }

      // Delete config file after successful publish
      if (configPath && existsSync(configPath)) {
        try {
          unlinkSync(configPath);
          console.log(chalk.gray(`Cleaned up config file: ${configPath}`));
        } catch (e) {
          // Ignore cleanup errors
        }
      }

      // Delete screenshot result file after successful publish
      if (screenshotResultPath && existsSync(screenshotResultPath)) {
        try {
          unlinkSync(screenshotResultPath);
          console.log(chalk.gray(`Cleaned up screenshot result: ${screenshotResultPath}`));
        } catch (e) {
          // Ignore cleanup errors
        }
      }

      return {
        success: true,
        did,
        url: vibeUrl,
      };
    } else {
      throw new Error(actionResult.error || "Publish action failed");
    }
  } catch (error) {
    console.error(chalk.red(`\n❌ Error: ${error.message}\n`));
    return {
      success: false,
      error: error.message,
    };
  } finally {
    // Cleanup temp files
    if (cleanup) {
      await cleanup();
    }
  }
}

/**
 * Parse config object (shared by file and stdin loaders)
 * @param {Object} config - Parsed config object
 * @returns {Object} - Options object
 */
function parseConfig(config) {
  const options = {};

  // Parse source
  if (config.source) {
    if (config.source.type === "dir") {
      options.dir = config.source.path;
    } else if (config.source.type === "file") {
      options.file = config.source.path;
    } else if (config.source.type === "url") {
      options.url = config.source.path;
    }
    // Optional explicit DID for version update
    if (config.source.did) {
      options.did = config.source.did;
    }
  }

  // Parse metadata
  if (config.metadata) {
    if (config.metadata.title) options.title = config.metadata.title;
    if (config.metadata.description) options.desc = config.metadata.description;
    if (config.metadata.visibility) options.visibility = config.metadata.visibility;
    if (config.metadata.coverImage) options.coverImage = config.metadata.coverImage;
    if (config.metadata.githubRepo) options.githubRepo = config.metadata.githubRepo;
    if (config.metadata.platformTags) options.platformTags = config.metadata.platformTags;
    if (config.metadata.techStackTags) options.techStackTags = config.metadata.techStackTags;
    if (config.metadata.categoryTags) options.categoryTags = config.metadata.categoryTags;
    if (config.metadata.modelTags) options.modelTags = config.metadata.modelTags;
  }

  // Parse hub URL (can be at root level)
  if (config.hub) options.hub = config.hub;

  return options;
}

/**
 * Load options from stdin (JSON format)
 * @returns {Promise<Object>} - Parsed options
 */
async function loadConfigFromStdin() {
  return new Promise((resolve, reject) => {
    let data = "";

    // Set encoding
    process.stdin.setEncoding("utf8");

    // Check if stdin has data (not a TTY)
    if (process.stdin.isTTY) {
      reject(new Error("No data provided via stdin. Use: echo '{...}' | node publish.mjs --config-stdin"));
      return;
    }

    process.stdin.on("data", (chunk) => {
      data += chunk;
    });

    process.stdin.on("end", () => {
      try {
        const config = JSON.parse(data);
        resolve(parseConfig(config));
      } catch (e) {
        reject(new Error(`Failed to parse JSON from stdin: ${e.message}`));
      }
    });

    process.stdin.on("error", (err) => {
      reject(new Error(`Failed to read from stdin: ${err.message}`));
    });

    // Timeout after 5 seconds if no data
    setTimeout(() => {
      if (!data) {
        reject(new Error("Timeout waiting for stdin data"));
      }
    }, 5000);
  });
}

/**
 * Load options from config file (YAML format)
 * @param {string} configPath - Path to config YAML file
 * @returns {Object} - Parsed options
 */
function loadConfigFile(configPath) {
  const absolutePath = resolve(configPath);
  if (!existsSync(absolutePath)) {
    throw new Error(`Config file not found: ${absolutePath}`);
  }

  const content = readFileSync(absolutePath, "utf-8");
  const config = yaml.load(content);

  const options = parseConfig(config);
  options.configPath = absolutePath; // Store for cleanup after publish

  return options;
}

/**
 * Parse command line arguments
 */
function parseArgs(args) {
  const options = {};

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    const nextArg = args[i + 1];

    switch (arg) {
      case "--config":
      case "-c":
        // Load options from config file
        const configOptions = loadConfigFile(nextArg);
        Object.assign(options, configOptions);
        i++;
        break;
      case "--file":
      case "-f":
        options.file = nextArg;
        i++;
        break;
      case "--dir":
      case "-d":
        options.dir = nextArg;
        i++;
        break;
      case "--url":
      case "-u":
        options.url = nextArg;
        i++;
        break;
      case "--hub":
      case "-h":
        options.hub = nextArg;
        i++;
        break;
      case "--title":
      case "-t":
        options.title = nextArg;
        i++;
        break;
      case "--desc":
        options.desc = nextArg;
        i++;
        break;
      case "--visibility":
      case "-v":
        options.visibility = nextArg;
        i++;
        break;
      case "--did":
        options.did = nextArg;
        i++;
        break;
      case "--new":
        options.newVibe = true;
        break;
      case "--config-stdin":
        options.configStdin = true;
        break;
      case "--help":
        printHelp();
        process.exit(0);
        break;
    }
  }

  return options;
}

/**
 * Print help message
 */
function printHelp() {
  console.log(`
${chalk.bold("MyVibe Publish")}

Publish web content to MyVibe.

${chalk.bold("Usage:")}
  node publish.mjs [options]

${chalk.bold("Options:")}
  --config, -c <path>     Load options from YAML config file
  --config-stdin          Load options from stdin (JSON format)
  --file, -f <path>       Path to HTML file or ZIP archive
  --dir, -d <path>        Directory to compress and publish
  --url, -u <url>         URL to import and publish
  --hub, -h <url>         MyVibe URL (default: ${VIBE_HUB_URL_DEFAULT})
  --title, -t <title>     Project title
  --desc <desc>           Project description
  --visibility, -v <vis>  Visibility: public or private (default: public)
  --did <did>             Vibe DID for version update (overrides auto-detection)
  --new                   Force create new Vibe, ignore publish history
  --help                  Show this help message

${chalk.bold("Config File Format (YAML):")}
  source:
    type: dir
    path: ./dist
    did: z2qaXXXX  # Optional: explicit DID for version update
  hub: https://www.myvibe.so
  metadata:
    title: My App
    description: A cool app
    visibility: public
    coverImage: https://...
    githubRepo: https://github.com/...
    platformTags: [1, 2]
    techStackTags: [3, 4]
    categoryTags: [5]
    modelTags: [6]

${chalk.bold("Examples:")}
  # Publish using config file
  node publish.mjs --config ./publish-config.yaml

  # Publish using stdin (no file needed)
  echo '{"source":{"type":"dir","path":"./dist"},"metadata":{"title":"My App"}}' | node publish.mjs --config-stdin

  # Publish a ZIP file
  node publish.mjs --file ./dist.zip --title "My App"

  # Publish a directory
  node publish.mjs --dir ./dist --title "My App" --desc "A cool app"

  # Import from URL
  node publish.mjs --url https://example.com/app
`);
}

// CLI entry point
if (isMainModule(import.meta.url)) {
  const args = process.argv.slice(2);

  if (args.length === 0) {
    printHelp();
    process.exit(1);
  }

  const options = parseArgs(args);

  // Handle --config-stdin asynchronously
  (async () => {
    try {
      if (options.configStdin) {
        const stdinOptions = await loadConfigFromStdin();
        Object.assign(options, stdinOptions);
        delete options.configStdin;
      }

      const result = await publish(options);
      process.exit(result.success ? 0 : 1);
    } catch (error) {
      console.error(chalk.red(`Fatal error: ${error.message}`));
      process.exit(1);
    }
  })();
}

export default publish;
```

### scripts/utils/auth.mjs

```
import chalk from "chalk";
import open from "open";
import { joinURL } from "ufo";
import { createConnect } from "@aigne/cli/utils/aigne-hub/credential.js";

import { createStore } from "./store.mjs";
import {
  WELLKNOWN_SERVICE_PATH,
  AUTH_RETRY_COUNT,
  AUTH_FETCH_INTERVAL,
} from "./constants.mjs";

const TOKEN_KEY = "VIBE_HUB_ACCESS_TOKEN";

/**
 * Get cached access token for a given hub URL
 * @param {string} hubUrl - The MyVibe URL
 * @returns {Promise<string|null>} - The cached access token or null
 */
export async function getCachedAccessToken(hubUrl) {
  const { hostname } = new URL(hubUrl);
  const store = await createStore();

  // Check environment variable first
  let accessToken = process.env.VIBE_HUB_ACCESS_TOKEN;

  // Check stored token
  if (!accessToken) {
    try {
      const storeItem = await store.getItem(hostname);
      accessToken = storeItem?.[TOKEN_KEY];
    } catch (error) {
      console.warn("Could not read stored token:", error.message);
    }
  }

  return accessToken || null;
}

/**
 * Save access token for a given hub URL
 * @param {string} hubUrl - The MyVibe URL
 * @param {string} token - The access token to save
 */
async function saveAccessToken(hubUrl, token) {
  const { hostname } = new URL(hubUrl);
  const store = await createStore();

  try {
    await store.setItem(hostname, { [TOKEN_KEY]: token });
  } catch (error) {
    console.warn("Could not save token:", error.message);
  }
}

/**
 * Clear access token for a given hub URL
 * @param {string} hubUrl - The MyVibe URL
 */
export async function clearAccessToken(hubUrl) {
  const { hostname } = new URL(hubUrl);
  const store = await createStore();

  try {
    await store.clearHost(hostname);
    console.log(chalk.yellow(`Cleared authorization for ${hostname}`));
  } catch (error) {
    console.warn("Could not clear token:", error.message);
  }
}

/**
 * Get access token, prompting for authorization if needed
 * @param {string} hubUrl - The MyVibe URL
 * @param {string} [locale='en'] - User locale
 * @returns {Promise<string>} - The access token
 */
export async function getAccessToken(hubUrl, locale = "en") {
  const { hostname, origin } = new URL(hubUrl);

  // Check for cached token first
  let accessToken = await getCachedAccessToken(hubUrl);
  if (accessToken) {
    return accessToken;
  }

  // Need to get new token via authorization
  const connectUrl = joinURL(origin, WELLKNOWN_SERVICE_PATH);

  console.log(chalk.cyan("\nAuthorization required for MyVibe..."));

  try {
    const result = await createConnect({
      connectUrl,
      connectAction: "gen-simple-access-key",
      source: "MyVibe Publish Skill",
      closeOnSuccess: true,
      appName: "MyVibe",
      appLogo:
        "https://www.myvibe.so/image-bin/uploads/bd15c582471327539b56896cde77ad55.svg",
      retry: AUTH_RETRY_COUNT,
      fetchInterval: AUTH_FETCH_INTERVAL,
      openPage: async (pageUrl) => {
        const url = new URL(pageUrl);
        url.searchParams.set("locale", locale);
        const tipsTitleApp = getAgentName();
        if (tipsTitleApp) {
          url.searchParams.set("tipsTitleApp", tipsTitleApp);
        }

        const connectUrl = url.toString();
        open(connectUrl);

        console.log(
          chalk.cyan(
            "\n🔗 Please open the following URL in your browser to authorize:",
          ),
          chalk.underline(connectUrl),
          "\n",
        );
      },
    });

    accessToken = result.accessKeySecret;

    // Save token for future use
    await saveAccessToken(hubUrl, accessToken);

    console.log(chalk.green("✅ Authorization successful!\n"));

    return accessToken;
  } catch (error) {
    throw new Error(
      `${chalk.red("Authorization failed.")}\n\n` +
        `${chalk.bold("Possible causes:")}\n` +
        `  • Network issue\n` +
        `  • Authorization timeout (5 minutes)\n` +
        `  • User cancelled authorization\n\n` +
        `${chalk.bold("Solution:")} Please try again.`,
    );
  }
}

/**
 * Handle authorization error (401/403)
 * Clears the token so next request will re-authorize
 * @param {string} hubUrl - The MyVibe URL
 * @param {number} statusCode - HTTP status code
 */
export async function handleAuthError(hubUrl, statusCode) {
  if (statusCode === 401 || statusCode === 403) {
    console.log(
      chalk.yellow(
        `\n⚠️ Authorization error (${statusCode}). Clearing saved token...`,
      ),
    );
    await clearAccessToken(hubUrl);
    console.log(
      chalk.cyan("Please run the publish command again to re-authorize.\n"),
    );
  }
}


function getAgentName() {
  if (process.env.CODEX) {
    return 'Codex';
  }
  if (process.env.CLAUDECODE) {
    return 'Claude Code';
  }
  if (process.env.GEMINI_CLI) {
    return 'Gemini CLI';
  }
  if (process.env.OPENCODE) {
    return 'OpenCode';
  }
}
```

### scripts/utils/constants.mjs

```
// MyVibe publish constants

import { createHash } from "node:crypto";
import { realpathSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";

// Default MyVibe URL
export const VIBE_HUB_URL_DEFAULT = "https://www.myvibe.so";

// API endpoints
export const API_PATHS = {
  // Upload file (HTML or ZIP)
  UPLOAD: "/api/uploaded-blocklets/upload",
  // Convert uploaded blocklet
  CONVERT: (did) => `/api/uploaded-blocklets/${did}/convert`,
  // Conversion stream (SSE)
  CONVERT_STREAM: (did) => `/api/uploaded-blocklets/${did}/convert/stream`,
  // Conversion status
  CONVERSION_STATUS: (did) => `/api/uploaded-blocklets/${did}/conversion-status`,
  // Vibe action (publish/draft/abandon)
  VIBE_ACTION: (did) => `/api/vibes/${did}/action`,
  // Get vibe info
  VIBE_INFO: (did) => `/api/vibes/${did}`,
  // Create vibe from URL
  VIBES_FROM_URL: "/api/vibes/from-url",
};

// Well-known service path for authorization
export const WELLKNOWN_SERVICE_PATH = "/.well-known/service";

// Authorization timeout (5 minutes)
export const AUTH_TIMEOUT_MINUTES = 5;
export const AUTH_FETCH_INTERVAL = 3000; // 3 seconds
export const AUTH_RETRY_COUNT = (AUTH_TIMEOUT_MINUTES * 60 * 1000) / AUTH_FETCH_INTERVAL;

// Supported file types
export const SUPPORTED_ARCHIVE_TYPES = [
  "application/zip",
  "application/x-zip-compressed",
];

export const SUPPORTED_HTML_TYPES = ["text/html"];

// File extensions
export const ARCHIVE_EXTENSIONS = [".zip"];
export const HTML_EXTENSIONS = [".html", ".htm"];

// Screenshot result file path (shared between generate-screenshot.mjs and publish.mjs)
// Uses hash of source path to avoid conflicts in concurrent publishes

/**
 * Get screenshot result file path based on source path
 * @param {string} sourcePath - The source path (dir or file) being published
 * @returns {string} - Path to screenshot result file: /tmp/myvibe-screenshot-{hash}.json
 */
/**
 * Check if the current module is the main entry point.
 * Handles symlinks by comparing real paths.
 * @param {string} metaUrl - import.meta.url of the calling module
 * @returns {boolean}
 */
export function isMainModule(metaUrl) {
  try {
    const scriptPath = fileURLToPath(metaUrl);
    const argvPath = resolve(process.argv[1]);
    return realpathSync(scriptPath) === realpathSync(argvPath);
  } catch {
    return false;
  }
}

export function getScreenshotResultPath(sourcePath) {
  const absolutePath = resolve(sourcePath);
  const hash = createHash("md5").update(absolutePath).digest("hex").slice(0, 8);
  return `/tmp/myvibe-screenshot-${hash}.json`;
}
```

### scripts/utils/fetch-tags.mjs

```
#!/usr/bin/env node

import chalk from "chalk";

import { VIBE_HUB_URL_DEFAULT, isMainModule } from "./constants.mjs";

// Tag types to fetch
const TAG_TYPES = ["platform", "tech-stack", "model", "category"];

/**
 * Fetch tags from API
 * @param {string} hubUrl - Hub URL
 * @param {string} type - Tag type
 * @returns {Promise<Array>} Tags array
 */
async function fetchTagsByType(hubUrl, type) {
  const { origin } = new URL(hubUrl);
  const url = `${origin}/api/tags?type=${type}&isActive=true`;

  const response = await fetch(url, {
    method: "GET",
    headers: {
      Accept: "application/json",
    },
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch ${type} tags: ${response.status} ${response.statusText}`);
  }

  const result = await response.json();
  return result.data || [];
}

/**
 * Fetch all tags from API (parallel)
 * @param {string} hubUrl - Hub URL
 * @returns {Promise<Object>} Tags object by type
 */
async function fetchAllTags(hubUrl) {
  const results = await Promise.allSettled(TAG_TYPES.map((type) => fetchTagsByType(hubUrl, type)));

  const tags = {};
  results.forEach((result, index) => {
    const type = TAG_TYPES[index];
    if (result.status === "fulfilled") {
      tags[type] = result.value;
    } else {
      console.error(chalk.yellow(`Warning: Failed to fetch ${type} tags: ${result.reason.message}`));
      tags[type] = [];
    }
  });

  return tags;
}

/**
 * Get tags from API
 * @param {Object} options - Options
 * @param {string} [options.hub] - Hub URL
 * @param {boolean} [options.silent] - Suppress console output
 * @returns {Promise<Object>} Tags result
 */
export async function getTags(options = {}) {
  const { hub = VIBE_HUB_URL_DEFAULT, silent = false } = options;

  const log = silent ? () => {} : console.error.bind(console);

  log(chalk.cyan(`Fetching tags from ${hub}...`));

  try {
    const tags = await fetchAllTags(hub);

    return {
      success: true,
      hub,
      tags,
    };
  } catch (error) {
    return {
      success: false,
      error: error.message,
    };
  }
}

/**
 * Parse command line arguments
 */
function parseArgs(args) {
  const options = {};

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    const nextArg = args[i + 1];

    switch (arg) {
      case "--hub":
      case "-h":
        options.hub = nextArg;
        i++;
        break;
      case "--help":
        printHelp();
        process.exit(0);
        break;
    }
  }

  return options;
}

/**
 * Print help message
 */
function printHelp() {
  console.log(`
${chalk.bold("MyVibe Tags Fetcher")}

Fetch available tags from MyVibe.

${chalk.bold("Usage:")}
  node fetch-tags.mjs [options]

${chalk.bold("Options:")}
  --hub, -h <url>    MyVibe URL (default: ${VIBE_HUB_URL_DEFAULT})
  --help             Show this help message

${chalk.bold("Output:")}
  JSON object with tags grouped by type (platform, tech-stack, model, category)

${chalk.bold("Examples:")}
  # Fetch tags
  node fetch-tags.mjs

  # Use specific hub
  node fetch-tags.mjs --hub https://myvibe.example.com
`);
}

// CLI entry point
if (isMainModule(import.meta.url)) {
  const args = process.argv.slice(2);
  const options = parseArgs(args);

  getTags({ ...options, silent: false })
    .then((result) => {
      // Output JSON to stdout for AI to parse
      console.log(JSON.stringify(result, null, 2));
      process.exit(result.success ? 0 : 1);
    })
    .catch((error) => {
      console.error(chalk.red(`Fatal error: ${error.message}`));
      process.exit(1);
    });
}

export default getTags;
```

### scripts/utils/generate-screenshot.mjs

```
#!/usr/bin/env node

import { existsSync, unlinkSync, mkdirSync, copyFileSync, rmSync, writeFileSync } from "node:fs";
import { spawn, execSync } from "node:child_process";
import path from "node:path";
import chalk from "chalk";

import { VIBE_HUB_URL_DEFAULT, getScreenshotResultPath, isMainModule } from "./constants.mjs";
import { uploadImage } from "./upload-image.mjs";

const DEFAULT_PORT = 3456;
const SERVER_STARTUP_TIMEOUT = 10000;
const SCREENSHOT_PATH = "/tmp/myvibe-screenshot.png";

/**
 * Save screenshot result to file for publish.mjs to read
 * @param {string} sourcePath - The source path (dir or file) for hash calculation
 * @param {Object} result - The result object to save
 */
function saveResultToFile(sourcePath, result) {
  try {
    const resultPath = getScreenshotResultPath(sourcePath);
    writeFileSync(resultPath, JSON.stringify(result, null, 2));
    console.log(chalk.gray(`Result saved to ${resultPath}`));
  } catch (error) {
    console.error(chalk.yellow(`Warning: Failed to save result to file: ${error.message}`));
  }
}

/**
 * Clear previous screenshot result file
 * @param {string} sourcePath - The source path (dir or file) for hash calculation
 */
function clearResultFile(sourcePath) {
  try {
    const resultPath = getScreenshotResultPath(sourcePath);
    if (existsSync(resultPath)) {
      unlinkSync(resultPath);
    }
  } catch {
    // Ignore errors
  }
}

/**
 * Generate screenshot of a local directory or file and upload to MyVibe
 * @param {Object} options
 * @param {string} [options.dir] - Directory to serve and screenshot
 * @param {string} [options.file] - Single HTML file to screenshot
 * @param {string} [options.hub] - MyVibe hub URL
 * @param {number} [options.port] - Port for local server (default: 3456)
 * @returns {Promise<{success: boolean, url?: string, error?: string, suggestion?: string}>}
 */
export async function generateScreenshot(options) {
  const {
    hub = VIBE_HUB_URL_DEFAULT,
    port = DEFAULT_PORT,
  } = options;

  // Determine source path for hash calculation (original path, not temp dir)
  // Fallback to "unknown" for edge case when neither is provided (will fail validation)
  const sourcePath = options.file || options.dir || "unknown";

  let serverProcess = null;
  let tempDir = null;
  let dir = options.dir;

  // Clear previous result file at the start
  clearResultFile(sourcePath);

  try {
    // Handle --file: copy to temp directory
    if (options.file) {
      const filePath = path.resolve(options.file);
      if (!existsSync(filePath)) {
        const result = {
          success: false,
          error: `File not found: ${filePath}`,
          suggestion: "Check that the file path is correct",
        };
        saveResultToFile(sourcePath, result);
        return result;
      }

      // Create temp directory and copy file as index.html
      tempDir = `/tmp/myvibe-screenshot-${Date.now()}`;
      mkdirSync(tempDir, { recursive: true });
      copyFileSync(filePath, path.join(tempDir, "index.html"));
      dir = tempDir;
    }

    // Validate that we have a directory to serve
    if (!dir) {
      const result = {
        success: false,
        error: "--dir or --file is required",
        suggestion: "Provide either --dir <directory> or --file <html-file>",
      };
      saveResultToFile(sourcePath, result);
      return result;
    }

    // Step 1: Validate directory
    const dirPath = path.resolve(dir);
    if (!existsSync(dirPath)) {
      const result = {
        success: false,
        error: `Directory not found: ${dirPath}`,
        suggestion: "Check that the directory path is correct",
      };
      saveResultToFile(sourcePath, result);
      return result;
    }

    console.log(chalk.cyan(`\n📸 Generating screenshot for: ${dirPath}\n`));

    // Step 2: Check agent-browser
    console.log(chalk.gray(`Checking agent-browser...`));
    const agentBrowserCheck = checkAgentBrowser();
    if (!agentBrowserCheck.installed) {
      console.error(chalk.red(`\nERROR: ${agentBrowserCheck.error}`));
      console.error(chalk.yellow(`SUGGESTION: ${agentBrowserCheck.suggestion}`));
      console.error(chalk.red(`Screenshot generation aborted. Please install agent-browser and retry.\n`));
      saveResultToFile(sourcePath, agentBrowserCheck);
      return agentBrowserCheck;
    }
    console.log(chalk.green(`✓ agent-browser ready`));

    // Step 3: Find available port and start server
    let actualPort = port;
    if (!(await isPortAvailable(port))) {
      console.log(chalk.yellow(`Port ${port} is in use, finding available port...`));
      actualPort = await findAvailablePort(port);
    }
    console.log(chalk.gray(`Starting local server on port ${actualPort}...`));
    serverProcess = await startServer(dirPath, actualPort);

    // Step 4: Wait for server ready
    await waitForServer(actualPort);
    console.log(chalk.green(`✓ Server ready on port ${actualPort}`));

    // Step 5: Take screenshot with agent-browser
    console.log(chalk.gray(`Taking screenshot...`));
    await takeScreenshot(`http://localhost:${actualPort}`, SCREENSHOT_PATH);
    console.log(chalk.green(`✓ Screenshot saved`));

    // Step 6: Upload to MyVibe
    console.log(chalk.gray(`Uploading to MyVibe...`));
    const uploadResult = await uploadImage({ file: SCREENSHOT_PATH, hub });

    if (!uploadResult.success) {
      const result = {
        success: false,
        error: uploadResult.error,
        suggestion: "Check your network connection and MyVibe authorization",
      };
      // Save error result to file for publish.mjs to read
      saveResultToFile(sourcePath, result);
      return result;
    }

    console.log(chalk.green.bold(`\n✅ Screenshot uploaded successfully!\n`));
    console.log(chalk.cyan(`🔗 ${uploadResult.url}\n`));

    const result = {
      success: true,
      url: uploadResult.url,
      screenshotPath: SCREENSHOT_PATH,
    };

    // Save result to file for publish.mjs to read
    saveResultToFile(sourcePath, result);

    return result;
  } catch (error) {
    const result = handleError(error);
    // Save error result to file for publish.mjs to read
    saveResultToFile(sourcePath, result);
    return result;
  } finally {
    // Cleanup: stop server
    if (serverProcess) {
      serverProcess.kill();
      console.log(chalk.gray(`Server stopped`));
    }
    // Cleanup: close agent-browser (in case it's still open)
    try {
      execSync("agent-browser close 2>/dev/null", { stdio: "ignore" });
    } catch {
      // Ignore errors
    }
    // Cleanup: remove temp directory if created
    if (tempDir && existsSync(tempDir)) {
      try {
        rmSync(tempDir, { recursive: true, force: true });
      } catch {
        // Ignore cleanup errors
      }
    }
  }
}

/**
 * Check if agent-browser is installed and has Chromium
 * @returns {{installed: boolean, error?: string, suggestion?: string}}
 */
function checkAgentBrowser() {
  // Check if agent-browser command exists
  try {
    execSync("which agent-browser", { stdio: "ignore" });
  } catch {
    return {
      installed: false,
      success: false,
      error: "agent-browser is not installed",
      suggestion: "Run: npm install -g agent-browser && agent-browser install",
    };
  }

  // Check if Chromium is installed by running a simple command
  try {
    execSync("agent-browser close 2>/dev/null || true", { stdio: "ignore" });
    return { installed: true };
  } catch {
    return {
      installed: false,
      success: false,
      error: "agent-browser Chromium is not installed",
      suggestion: "Run: agent-browser install",
    };
  }
}

/**
 * Check if a port is available
 * @param {number} port
 * @returns {Promise<boolean>}
 */
async function isPortAvailable(port) {
  try {
    await fetch(`http://localhost:${port}`, {
      method: "HEAD",
      signal: AbortSignal.timeout(1000),
    });
    return false; // Port is in use (got response)
  } catch (error) {
    // ECONNREFUSED means port is available
    if (error.cause?.code === "ECONNREFUSED") {
      return true;
    }
    // Timeout or other errors - assume available
    return true;
  }
}

/**
 * Find an available port starting from the given port
 * @param {number} startPort
 * @param {number} maxAttempts
 * @returns {Promise<number>}
 */
async function findAvailablePort(startPort, maxAttempts = 10) {
  for (let i = 0; i < maxAttempts; i++) {
    const port = startPort + i;
    if (await isPortAvailable(port)) {
      return port;
    }
  }
  throw new Error(`No available port found in range ${startPort}-${startPort + maxAttempts - 1}`);
}

/**
 * Start a local HTTP server
 * @param {string} dir - Directory to serve
 * @param {number} port - Port number
 * @returns {Promise<ChildProcess>} Server process
 */
async function startServer(dir, port) {
  return new Promise((resolve, reject) => {
    const serverProcess = spawn("npx", ["-y", "http-server", dir, "-p", port.toString(), "-c-1", "--silent"], {
      stdio: ["ignore", "pipe", "pipe"],
      detached: false,
    });

    serverProcess.on("error", (err) => {
      reject(new Error(`Failed to start server: ${err.message}`));
    });

    // Give it a moment to start
    setTimeout(() => {
      if (serverProcess.killed) {
        reject(new Error("Server process terminated unexpectedly"));
      } else {
        resolve(serverProcess);
      }
    }, 500);
  });
}

/**
 * Wait for server to be ready
 * @param {number} port - Port number
 * @param {number} timeout - Timeout in milliseconds
 */
async function waitForServer(port, timeout = SERVER_STARTUP_TIMEOUT) {
  const startTime = Date.now();
  const url = `http://localhost:${port}`;

  while (Date.now() - startTime < timeout) {
    try {
      const response = await fetch(url, { method: "HEAD" });
      if (response.ok || response.status === 404) {
        // 404 is ok - server is running, just maybe no index
        return;
      }
    } catch {
      // Server not ready yet, wait and retry
    }
    await new Promise((resolve) => setTimeout(resolve, 200));
  }

  throw new Error(`Server did not start within ${timeout / 1000} seconds`);
}

/**
 * Take screenshot using agent-browser
 * @param {string} url - URL to screenshot
 * @param {string} outputPath - Path to save screenshot
 */
async function takeScreenshot(url, outputPath) {
  // Remove old screenshot if exists
  try {
    unlinkSync(outputPath);
  } catch {
    // Ignore if doesn't exist
  }

  // Open URL in agent-browser
  try {
    execSync(`agent-browser open "${url}"`, {
      stdio: "inherit",
      timeout: 30000,
    });
  } catch (error) {
    throw new Error(`Failed to open URL in agent-browser: ${error.message}`);
  }

  // Wait for page to load
  await new Promise((resolve) => setTimeout(resolve, 2000));

  // Take screenshot
  try {
    execSync(`agent-browser screenshot "${outputPath}"`, {
      stdio: "inherit",
      timeout: 30000,
    });
  } catch (error) {
    throw new Error(`Failed to take screenshot: ${error.message}`);
  }

  // Close browser
  try {
    execSync("agent-browser close", {
      stdio: "inherit",
      timeout: 10000,
    });
  } catch {
    // Ignore close errors
  }

  // Verify screenshot was created
  if (!existsSync(outputPath)) {
    throw new Error("Screenshot file was not created");
  }
}

/**
 * Handle errors and return structured response with suggestions
 * @param {Error} error
 * @returns {{success: false, error: string, suggestion: string}}
 */
function handleError(error) {
  const message = error.message || String(error);

  // agent-browser not installed
  if (message.includes("agent-browser") && message.includes("not found")) {
    return {
      success: false,
      error: "agent-browser is not installed",
      suggestion: "Run: npm install -g agent-browser && agent-browser install",
    };
  }

  // Chromium not installed
  if (message.includes("Chromium") || message.includes("browser") && message.includes("install")) {
    return {
      success: false,
      error: "Chromium browser not installed for agent-browser",
      suggestion: "Run: agent-browser install",
    };
  }

  // Port already in use
  if (message.includes("EADDRINUSE") || message.includes("address already in use")) {
    return {
      success: false,
      error: "Port is already in use",
      suggestion: "Try a different port with --port <number>, or kill the process using the port",
    };
  }

  // No available port
  if (message.includes("No available port")) {
    return {
      success: false,
      error: message,
      suggestion: "Kill processes using ports 3456-3465, or specify a different port range",
    };
  }

  // Server timeout
  if (message.includes("Server did not start")) {
    return {
      success: false,
      error: "Local server failed to start",
      suggestion: "Check if npx and http-server are working correctly",
    };
  }

  // Screenshot timeout or failure
  if (message.includes("screenshot") || message.includes("Screenshot")) {
    return {
      success: false,
      error: message,
      suggestion: "Try running manually: agent-browser open <url> && agent-browser screenshot /tmp/test.png",
    };
  }

  // Authorization errors
  if (message.includes("401") || message.includes("403") || message.includes("Unauthorized")) {
    return {
      success: false,
      error: "Authorization failed",
      suggestion: "Your MyVibe token may have expired. Re-run the publish command to re-authorize",
    };
  }

  // Directory not found
  if (message.includes("ENOENT") || message.includes("not found") || message.includes("Directory not found")) {
    return {
      success: false,
      error: message,
      suggestion: "Check that the path exists and is accessible",
    };
  }

  // Generic fallback
  return {
    success: false,
    error: message,
    suggestion: "Check the error message above. If the problem persists, try running screenshot steps manually",
  };
}

/**
 * Parse command line arguments
 */
function parseArgs(args) {
  const options = {};

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    const nextArg = args[i + 1];

    switch (arg) {
      case "--dir":
      case "-d":
        options.dir = nextArg;
        i++;
        break;
      case "--file":
      case "-f":
        options.file = nextArg;
        i++;
        break;
      case "--hub":
      case "-h":
        options.hub = nextArg;
        i++;
        break;
      case "--port":
      case "-p":
        options.port = parseInt(nextArg, 10);
        i++;
        break;
      case "--help":
        printHelp();
        process.exit(0);
        break;
    }
  }

  return options;
}

/**
 * Print help message
 */
function printHelp() {
  console.log(`
${chalk.bold("MyVibe Screenshot Generator")}

Generate a screenshot of a local directory or HTML file and upload to MyVibe.

${chalk.bold("Usage:")}
  node generate-screenshot.mjs --dir <path> [options]
  node generate-screenshot.mjs --file <path> [options]

${chalk.bold("Options:")}
  --dir, -d <path>    Directory to serve and screenshot
  --file, -f <path>   Single HTML file to screenshot
  --hub, -h <url>     MyVibe URL (default: ${VIBE_HUB_URL_DEFAULT})
  --port, -p <port>   Local server port (default: ${DEFAULT_PORT})
  --help              Show this help message

${chalk.bold("Examples:")}
  # Generate screenshot from directory
  node generate-screenshot.mjs --dir ./dist

  # Generate screenshot from single HTML file
  node generate-screenshot.mjs --file ./index.html

  # Use specific port
  node generate-screenshot.mjs --dir ./dist --port 8080
`);
}

// CLI entry point
if (isMainModule(import.meta.url)) {
  const args = process.argv.slice(2);

  if (args.length === 0) {
    printHelp();
    process.exit(1);
  }

  const options = parseArgs(args);

  if (!options.dir && !options.file) {
    console.error(chalk.red("Error: --dir or --file is required"));
    process.exit(1);
  }

  generateScreenshot(options)
    .then((result) => {
      // Output JSON for script consumption
      console.log(JSON.stringify(result, null, 2));
      process.exit(result.success ? 0 : 1);
    })
    .catch((error) => {
      console.error(chalk.red(`Fatal error: ${error.message}`));
      process.exit(1);
    });
}

export default generateScreenshot;
```

### scripts/utils/history.mjs

```
import { readFile, writeFile, mkdir } from "node:fs/promises";
import { existsSync } from "node:fs";
import { homedir } from "node:os";
import { join, dirname } from "node:path";
import yaml from "js-yaml";

const HISTORY_DIR = join(homedir(), ".myvibe");
const HISTORY_FILE = join(HISTORY_DIR, "published.yaml");

/**
 * Ensure the history directory exists
 */
async function ensureHistoryDir() {
  if (!existsSync(HISTORY_DIR)) {
    await mkdir(HISTORY_DIR, { recursive: true });
  }
}

/**
 * Load publish history from file
 * @returns {Promise<Object>} History data with mappings
 */
async function loadHistory() {
  try {
    if (!existsSync(HISTORY_FILE)) {
      return { mappings: {} };
    }
    const content = await readFile(HISTORY_FILE, "utf-8");
    const data = yaml.load(content);
    return data || { mappings: {} };
  } catch {
    return { mappings: {} };
  }
}

/**
 * Save publish history to file
 * @param {Object} history - History data to save
 */
async function saveHistory(history) {
  await ensureHistoryDir();
  const content = yaml.dump(history, { indent: 2, lineWidth: -1 });
  await writeFile(HISTORY_FILE, content, "utf-8");
}

/**
 * Get publish history for a source path and hub
 * @param {string} sourcePath - Absolute path to source (file or directory)
 * @param {string} hubUrl - MyVibe hub URL
 * @returns {Promise<{did: string, lastPublished: string, title: string} | null>}
 */
export async function getPublishHistory(sourcePath, hubUrl) {
  const history = await loadHistory();
  const { origin } = new URL(hubUrl);

  const pathMappings = history.mappings[sourcePath];
  if (!pathMappings) {
    return null;
  }

  const hubMapping = pathMappings[origin];
  if (!hubMapping) {
    return null;
  }

  return hubMapping;
}

/**
 * Save publish history for a source path and hub
 * @param {string} sourcePath - Absolute path to source (file or directory)
 * @param {string} hubUrl - MyVibe hub URL
 * @param {string} did - Vibe DID
 * @param {string} title - Vibe title (optional)
 */
export async function savePublishHistory(sourcePath, hubUrl, did, title = "") {
  const history = await loadHistory();
  const { origin } = new URL(hubUrl);

  if (!history.mappings[sourcePath]) {
    history.mappings[sourcePath] = {};
  }

  history.mappings[sourcePath][origin] = {
    did,
    lastPublished: new Date().toISOString(),
    ...(title && { title }),
  };

  await saveHistory(history);
}
```

### scripts/utils/http.mjs

```
import chalk from "chalk";
import { handleAuthError } from "./auth.mjs";

/**
 * Make an authenticated API request
 * @param {string} url - Request URL
 * @param {Object} options - Fetch options
 * @param {string} accessToken - Access token
 * @param {string} hubUrl - Hub URL (for error handling)
 * @returns {Promise<Object>} - Response data
 */
export async function apiRequest(url, options, accessToken, hubUrl) {
  const response = await fetch(url, {
    ...options,
    headers: {
      ...options.headers,
      Authorization: `Bearer ${accessToken}`,
      "Content-Type": "application/json",
    },
  });

  if (!response.ok) {
    let errorMessage;
    let errorCode;
    try {
      const errorData = await response.json();
      errorMessage = errorData.error || errorData.message || response.statusText;
      errorCode = errorData.code;
    } catch {
      errorMessage = response.statusText;
    }

    // Handle auth errors specially, but not subscription-related 403s
    if (response.status === 401 || response.status === 403) {
      // Don't clear auth for subscription-related errors
      if (errorCode !== "PRIVATE_MODE_REQUIRES_SUBSCRIPTION") {
        await handleAuthError(hubUrl, response.status);
      }
    }

    const error = new Error(errorMessage);
    error.status = response.status;
    error.code = errorCode;
    throw error;
  }

  return response.json();
}

/**
 * Make a GET request
 */
export async function apiGet(url, accessToken, hubUrl) {
  return apiRequest(url, { method: "GET" }, accessToken, hubUrl);
}

/**
 * Make a POST request
 */
export async function apiPost(url, data, accessToken, hubUrl) {
  return apiRequest(
    url,
    {
      method: "POST",
      body: JSON.stringify(data),
    },
    accessToken,
    hubUrl
  );
}

/**
 * Make a PATCH request
 */
export async function apiPatch(url, data, accessToken, hubUrl) {
  return apiRequest(
    url,
    {
      method: "PATCH",
      body: JSON.stringify(data),
    },
    accessToken,
    hubUrl
  );
}

/**
 * Subscribe to SSE stream for conversion progress
 * @param {string} url - SSE endpoint URL
 * @param {string} accessToken - Access token
 * @param {string} hubUrl - Hub URL (for error handling)
 * @param {Object} callbacks - Event callbacks
 * @param {Function} callbacks.onMessage - Called on message event
 * @param {Function} callbacks.onProgress - Called on progress event
 * @param {Function} callbacks.onCompleted - Called on completion
 * @param {Function} callbacks.onError - Called on error
 * @returns {Promise<void>}
 */
export async function subscribeToSSE(url, accessToken, hubUrl, callbacks) {
  const { onMessage, onProgress, onCompleted, onError } = callbacks;

  try {
    const response = await fetch(url, {
      method: "GET",
      headers: {
        Authorization: `Bearer ${accessToken}`,
        Accept: "text/event-stream",
        "Cache-Control": "no-cache",
      },
    });

    if (!response.ok) {
      if (response.status === 401 || response.status === 403) {
        await handleAuthError(hubUrl, response.status);
      }
      throw new Error(`SSE connection failed: ${response.status} ${response.statusText}`);
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";

    while (true) {
      const { done, value } = await reader.read();

      if (done) {
        break;
      }

      buffer += decoder.decode(value, { stream: true });

      // Process complete events in buffer
      const lines = buffer.split("\n");
      buffer = lines.pop() || ""; // Keep incomplete line in buffer

      let currentEvent = null;

      for (const line of lines) {
        if (line.startsWith("event: ")) {
          currentEvent = line.slice(7).trim();
        } else if (line.startsWith("data: ")) {
          const dataStr = line.slice(6);
          try {
            const data = JSON.parse(dataStr);

            switch (currentEvent) {
              case "message":
                onMessage?.(data.message || data);
                break;
              case "progress":
                onProgress?.(data);
                break;
              case "completed":
                onCompleted?.(data);
                return; // End stream on completion
              case "error":
                onError?.(data.error || data);
                return; // End stream on error
              default:
                // Handle data without event type
                if (data.message) {
                  onMessage?.(data.message);
                }
            }
          } catch {
            // Non-JSON data, treat as message
            onMessage?.(dataStr);
          }
          currentEvent = null;
        }
      }
    }
  } catch (error) {
    onError?.(error.message || error);
    throw error;
  }
}

/**
 * Poll for conversion status (fallback if SSE doesn't work)
 * @param {string} url - Status endpoint URL
 * @param {string} accessToken - Access token
 * @param {string} hubUrl - Hub URL
 * @param {Object} callbacks - Callbacks
 * @param {number} interval - Poll interval in ms
 * @param {number} timeout - Timeout in ms
 */
export async function pollConversionStatus(
  url,
  accessToken,
  hubUrl,
  callbacks,
  interval = 3000,
  timeout = 300000
) {
  const { onProgress, onCompleted, onError } = callbacks;
  const startTime = Date.now();

  while (Date.now() - startTime < timeout) {
    try {
      const status = await apiGet(url, accessToken, hubUrl);

      onProgress?.(status);

      if (status.status === "COMPLETED") {
        onCompleted?.(status);
        return;
      }

      if (
        status.status === "FAILED" ||
        status.status === "FAILED_VALIDATE_BUNDLE" ||
        status.status === "FAILED_CONVERSION"
      ) {
        onError?.(status.conversionError || "Conversion failed");
        return;
      }

      // Wait before next poll
      await new Promise((resolve) => setTimeout(resolve, interval));
    } catch (error) {
      onError?.(error.message || error);
      throw error;
    }
  }

  onError?.("Conversion timeout");
  throw new Error("Conversion timeout");
}
```

### scripts/utils/store.mjs

```
import { access, rm } from "node:fs/promises";
import { homedir } from "node:os";
import { join } from "node:path";
import createSecretStore, { FileStore } from "@aigne/secrets";

const CONFIG_FILENAME = "myvibe-connected.yaml";
const SERVICE_NAME = "myvibe-publish";

/**
 * Create a secret store for storing access tokens
 * Uses system keyring when available, falls back to file storage
 */
export async function createStore() {
  const filepath = join(homedir(), ".aigne", CONFIG_FILENAME);
  const secretStore = await createSecretStore({
    filepath,
    serviceName: SERVICE_NAME,
  });

  /**
   * Migrate from file store to keyring if needed
   */
  async function migrate() {
    // System doesn't support keyring
    if (secretStore instanceof FileStore) {
      return true;
    }
    // Check if file exists (needs migration)
    try {
      await access(filepath);
    } catch {
      // File doesn't exist, no migration needed
      return true;
    }

    // Migrate from file to keyring
    const fileStore = new FileStore({ filepath });
    const map = await fileStore.listMap();
    for (const [key, value] of Object.entries(map)) {
      await secretStore.setItem(key, value);
    }
    // Remove old file after migration
    await rm(filepath);
  }

  /**
   * Clear all stored tokens
   */
  async function clear() {
    const map = await secretStore.listMap();
    for (const key of Object.keys(map)) {
      await secretStore.deleteItem(key);
    }
  }

  /**
   * Clear token for a specific hostname
   */
  async function clearHost(hostname) {
    try {
      await secretStore.deleteItem(hostname);
    } catch {
      // Ignore if item doesn't exist
    }
  }

  await migrate();

  // Add custom methods
  secretStore.clear = clear;
  secretStore.clearHost = clearHost;

  return secretStore;
}
```

### scripts/utils/upload-image.mjs

```
#!/usr/bin/env node

import crypto from "node:crypto";
import { existsSync, readFileSync, statSync } from "node:fs";
import path from "node:path";
import chalk from "chalk";
import { joinURL } from "ufo";

import { VIBE_HUB_URL_DEFAULT, isMainModule } from "./constants.mjs";
import { getAccessToken } from "./auth.mjs";

// Media Kit component DID for image uploads
const MEDIA_KIT_DID = "z8ia1mAXo8ZE7ytGF36L5uBf9kD2kenhqFGp9";

/**
 * Get component mount point from blocklet info
 * @param {string} appUrl - Application URL
 * @param {string} did - Component DID
 * @returns {Promise<string>} Mount point path
 */
async function getComponentMountPoint(appUrl, did) {
  const blockletJsUrl = joinURL(appUrl, "__blocklet__.js?type=json");

  const response = await fetch(blockletJsUrl, {
    method: "GET",
    headers: { Accept: "application/json" },
  });

  if (!response.ok) {
    throw new Error(`Failed to fetch blocklet info: ${response.status} ${response.statusText}`);
  }

  const config = await response.json();
  const component = config.componentMountPoints?.find((c) => c.did === did);

  if (!component) {
    throw new Error(`Media component not found. The MyVibe instance may not support image uploads.`);
  }

  return component.mountPoint;
}

/**
 * Get MIME type from file extension
 * @param {string} filePath - File path
 * @returns {string} MIME type
 */
function getMimeType(filePath) {
  const ext = path.extname(filePath).toLowerCase();
  const mimeTypes = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".svg": "image/svg+xml",
  };
  return mimeTypes[ext] || "application/octet-stream";
}

/**
 * Upload an image file using TUS protocol
 * @param {string} filePath - Path to image file
 * @param {string} hubUrl - MyVibe hub URL
 * @param {string} accessToken - Access token
 * @returns {Promise<{url: string}>} Upload result with image URL
 */
async function uploadImageFile(filePath, hubUrl, accessToken) {
  const url = new URL(hubUrl);
  const mountPoint = await getComponentMountPoint(hubUrl, MEDIA_KIT_DID);
  const uploadEndpoint = `${url.origin}${mountPoint}/api/uploads`;

  // Read file info
  const fileBuffer = readFileSync(filePath);
  const stats = statSync(filePath);
  const fileSize = stats.size;
  const fileExt = path.extname(filePath).substring(1);
  const mimeType = getMimeType(filePath);

  // Generate hash-based filename
  const fileHash = crypto.createHash("sha256").update(fileBuffer).digest("hex");
  const hashBasedFilename = `${fileHash.substring(0, 16)}.${fileExt}`;

  const uploaderId = "MyVibeImageUpload";
  const fileId = `${uploaderId}-${fileHash.substring(0, 16)}`;

  // TUS metadata
  const tusMetadata = {
    uploaderId,
    relativePath: hashBasedFilename,
    name: hashBasedFilename,
    type: mimeType,
    filetype: mimeType,
    filename: hashBasedFilename,
  };

  const encodedMetadata = Object.entries(tusMetadata)
    .map(([key, value]) => `${key} ${Buffer.from(value).toString("base64")}`)
    .join(",");

  const endpointPath = new URL(uploadEndpoint).pathname;

  console.log(chalk.cyan(`Uploading image: ${path.basename(filePath)} (${(fileSize / 1024).toFixed(2)} KB)`));

  // Step 1: Create upload
  const createResponse = await fetch(uploadEndpoint, {
    method: "POST",
    headers: {
      "Tus-Resumable": "1.0.0",
      "Upload-Length": fileSize.toString(),
      "Upload-Metadata": encodedMetadata,
      Authorization: `Bearer ${accessToken}`,
      "x-uploader-file-name": hashBasedFilename,
      "x-uploader-file-id": fileId,
      "x-uploader-file-ext": fileExt,
      "x-uploader-base-url": endpointPath,
      "x-uploader-endpoint-url": uploadEndpoint,
      "x-uploader-metadata": JSON.stringify({
        uploaderId,
        relativePath: hashBasedFilename,
        name: hashBasedFilename,
        type: mimeType,
      }),
      "x-component-did": MEDIA_KIT_DID,
    },
  });

  if (!createResponse.ok) {
    const errorText = await createResponse.text();
    throw new Error(`Failed to create upload: ${createResponse.status} ${createResponse.statusText}\n${errorText}`);
  }

  const uploadUrl = createResponse.headers.get("Location");
  if (!uploadUrl) {
    throw new Error("No upload URL received from server");
  }

  // Step 2: Upload file content
  const uploadResponse = await fetch(`${url.origin}${uploadUrl}`, {
    method: "PATCH",
    headers: {
      "Tus-Resumable": "1.0.0",
      "Upload-Offset": "0",
      "Content-Type": "application/offset+octet-stream",
      Authorization: `Bearer ${accessToken}`,
      "x-uploader-file-name": hashBasedFilename,
      "x-uploader-file-id": fileId,
      "x-uploader-file-ext": fileExt,
      "x-uploader-base-url": endpointPath,
      "x-uploader-endpoint-url": uploadEndpoint,
      "x-uploader-metadata": JSON.stringify({
        uploaderId,
        relativePath: hashBasedFilename,
        name: hashBasedFilename,
        type: mimeType,
      }),
      "x-component-did": MEDIA_KIT_DID,
      "x-uploader-file-exist": "true",
    },
    body: fileBuffer,
  });

  if (!uploadResponse.ok) {
    const errorText = await uploadResponse.text();
    throw new Error(`Failed to upload file: ${uploadResponse.status} ${uploadResponse.statusText}\n${errorText}`);
  }

  const result = await uploadResponse.json();

  // Get the uploaded file URL
  let uploadedUrl = result.url;
  if (!uploadedUrl && result?.size) {
    uploadedUrl = uploadResponse.url;
  }

  if (!uploadedUrl) {
    throw new Error("No URL found in the upload response");
  }

  console.log(chalk.green(`✅ Image uploaded: ${uploadedUrl}`));

  return { url: uploadedUrl };
}

/**
 * Upload image to MyVibe
 * @param {Object} options - Upload options
 * @param {string} options.file - Path to image file
 * @param {string} [options.hub] - MyVibe hub URL
 * @returns {Promise<{success: boolean, url?: string, error?: string}>}
 */
export async function uploadImage(options) {
  const { file, hub = VIBE_HUB_URL_DEFAULT } = options;

  try {
    if (!file) {
      throw new Error("Please provide --file <path> to specify the image file");
    }

    const filePath = path.resolve(file);
    if (!existsSync(filePath)) {
      throw new Error(`File not found: ${filePath}`);
    }

    // Validate file type
    const mimeType = getMimeType(filePath);
    if (!mimeType.startsWith("image/")) {
      throw new Error(`Not an image file: ${filePath}`);
    }

    console.log(chalk.bold("\n📷 MyVibe Image Upload\n"));
    console.log(chalk.gray(`Hub: ${hub}`));

    // Get authorization
    const accessToken = await getAccessToken(hub);

    // Upload image
    const result = await uploadImageFile(filePath, hub, accessToken);

    console.log(chalk.green.bold("\n✅ Upload complete!\n"));
    console.log(chalk.cyan(`🔗 ${result.url}\n`));

    return {
      success: true,
      url: result.url,
    };
  } catch (error) {
    console.error(chalk.red(`\n❌ Error: ${error.message}\n`));
    return {
      success: false,
      error: error.message,
    };
  }
}

/**
 * Parse command line arguments
 */
function parseArgs(args) {
  const options = {};

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    const nextArg = args[i + 1];

    switch (arg) {
      case "--file":
      case "-f":
        options.file = nextArg;
        i++;
        break;
      case "--hub":
      case "-h":
        options.hub = nextArg;
        i++;
        break;
      case "--help":
        printHelp();
        process.exit(0);
        break;
    }
  }

  return options;
}

/**
 * Print help message
 */
function printHelp() {
  console.log(`
${chalk.bold("MyVibe Image Upload")}

Upload an image to MyVibe and get the URL.

${chalk.bold("Usage:")}
  node upload-image.mjs --file <path> [options]

${chalk.bold("Options:")}
  --file, -f <path>   Path to image file (PNG, JPG, GIF, WebP, SVG)
  --hub, -h <url>     MyVibe URL (default: ${VIBE_HUB_URL_DEFAULT})
  --help              Show this help message

${chalk.bold("Examples:")}
  # Upload a screenshot
  node upload-image.mjs --file ./screenshot.png

  # Upload to specific hub
  node upload-image.mjs --file ./cover.jpg --hub https://myvibe.example.com
`);
}

// CLI entry point
if (isMainModule(import.meta.url)) {
  const args = process.argv.slice(2);

  if (args.length === 0) {
    printHelp();
    process.exit(1);
  }

  const options = parseArgs(args);

  uploadImage(options)
    .then((result) => {
      if (result.success) {
        // Output just the URL for easy script consumption
        console.log(result.url);
      }
      process.exit(result.success ? 0 : 1);
    })
    .catch((error) => {
      console.error(chalk.red(`Fatal error: ${error.message}`));
      process.exit(1);
    });
}

export default uploadImage;
```

### scripts/utils/upload.mjs

```
import { createReadStream } from "node:fs";
import { stat } from "node:fs/promises";
import { basename, extname } from "node:path";
import crypto from "node:crypto";
import chalk from "chalk";
import { joinURL } from "ufo";

import { API_PATHS } from "./constants.mjs";
import { handleAuthError } from "./auth.mjs";

/**
 * Upload a file to MyVibe using TUS protocol
 * @param {string} filePath - Path to the file to upload
 * @param {string} hubUrl - MyVibe URL
 * @param {string} accessToken - Access token
 * @param {Object} options - Upload options
 * @param {string} [options.did] - Existing Vibe DID for version update
 * @returns {Promise<{did: string, id: string, status: string}>} - Upload result
 */
export async function uploadFile(filePath, hubUrl, accessToken, options = {}) {
  const { did } = options;
  const { origin } = new URL(hubUrl);

  // Build upload endpoint with optional did query parameter
  let uploadEndpoint = joinURL(origin, API_PATHS.UPLOAD);
  if (did) {
    uploadEndpoint = `${uploadEndpoint}?did=${encodeURIComponent(did)}`;
  }

  // Get file info
  const fileStat = await stat(filePath);
  const fileSize = fileStat.size;
  const fileName = basename(filePath);
  const fileExt = extname(filePath).slice(1).toLowerCase();

  // Determine MIME type
  let mimeType = "application/octet-stream";
  if (fileExt === "zip") {
    mimeType = "application/zip";
  } else if (fileExt === "html" || fileExt === "htm") {
    mimeType = "text/html";
  }

  // Generate file ID
  const fileHash = crypto.randomBytes(16).toString("hex");
  const uploaderId = "MyVibePublish";
  const fileId = `${uploaderId}-${fileHash}`;

  console.log(chalk.cyan(`\nUploading: ${fileName} (${(fileSize / 1024).toFixed(2)} KB)`));

  // Use random hash prefix to avoid filename collision
  const uniqueFileName = `${fileHash.slice(0, 8)}-${fileName}`;

  // TUS metadata
  const tusMetadata = {
    uploaderId,
    relativePath: uniqueFileName,
    name: uniqueFileName,
    type: mimeType,
    filetype: mimeType,
    filename: uniqueFileName,
  };

  const encodedMetadata = Object.entries(tusMetadata)
    .map(([key, value]) => `${key} ${Buffer.from(String(value)).toString("base64")}`)
    .join(",");

  const endpointPath = new URL(uploadEndpoint).pathname;

  // Step 1: Create upload
  const createResponse = await fetch(uploadEndpoint, {
    method: "POST",
    headers: {
      "Tus-Resumable": "1.0.0",
      "Upload-Length": fileSize.toString(),
      "Upload-Metadata": encodedMetadata,
      Authorization: `Bearer ${accessToken}`,
      "x-uploader-file-name": uniqueFileName,
      "x-uploader-file-id": fileId,
      "x-uploader-file-ext": fileExt,
      "x-uploader-base-url": endpointPath,
      "x-uploader-endpoint-url": uploadEndpoint,
      "x-uploader-metadata": JSON.stringify({
        uploaderId,
        relativePath: uniqueFileName,
        name: uniqueFileName,
        type: mimeType,
      }),
    },
  });

  if (!createResponse.ok) {
    if (createResponse.status === 401 || createResponse.status === 403) {
      await handleAuthError(hubUrl, createResponse.status);
    }
    const errorText = await createResponse.text();
    throw new Error(`Failed to create upload: ${createResponse.status} ${createResponse.statusText}\n${errorText}`);
  }

  const uploadUrl = createResponse.headers.get("Location");
  if (!uploadUrl) {
    throw new Error("No upload URL received from server");
  }
  console.log(chalk.gray(`  Upload URL: ${uploadUrl}`));

  console.log(chalk.gray("  Upload created, sending file data..."));

  // Step 2: Read file and upload content
  const fileBuffer = await readFileAsBuffer(filePath);

  const uploadResponse = await fetch(`${origin}${uploadUrl}`, {
    method: "PATCH",
    headers: {
      "Tus-Resumable": "1.0.0",
      "Upload-Offset": "0",
      "Content-Type": "application/offset+octet-stream",
      Authorization: `Bearer ${accessToken}`,
      "x-uploader-file-name": uniqueFileName,
      "x-uploader-file-id": fileId,
      "x-uploader-file-ext": fileExt,
      "x-uploader-base-url": endpointPath,
      "x-uploader-endpoint-url": uploadEndpoint,
      "x-uploader-metadata": JSON.stringify({
        uploaderId,
        relativePath: uniqueFileName,
        name: uniqueFileName,
        type: mimeType,
      }),
      "x-uploader-file-exist": "true",
    },
    body: fileBuffer,
  });

  if (!uploadResponse.ok) {
    if (uploadResponse.status === 401 || uploadResponse.status === 403) {
      await handleAuthError(hubUrl, uploadResponse.status);
    }
    const errorText = await uploadResponse.text();
    throw new Error(`Failed to upload file: ${uploadResponse.status} ${uploadResponse.statusText}\n${errorText}`);
  }

  let result;
  try {
    result = await uploadResponse.json();
  } catch {
    throw new Error("Invalid response from server after upload");
  }

  // Check for upload errors
  if (result.error) {
    throw new Error(`Upload error: ${result.error.code || result.error.message || JSON.stringify(result.error)}`);
  }

  // Extract blocklet info from result
  const blocklet = result.blocklet;
  if (!blocklet) {
    throw new Error("No blocklet info in upload response");
  }

  console.log(chalk.green(`✅ Upload complete! DID: ${blocklet.did}`));

  return {
    did: blocklet.did,
    id: blocklet.id,
    status: blocklet.status,
    isNewUpload: blocklet.isNewUpload,
    versionHistoryEnabled: blocklet.versionHistoryEnabled,
  };
}

/**
 * Read file as buffer
 * @param {string} filePath - File path
 * @returns {Promise<Buffer>}
 */
async function readFileAsBuffer(filePath) {
  const chunks = [];
  const stream = createReadStream(filePath);

  return new Promise((resolve, reject) => {
    stream.on("data", (chunk) => chunks.push(chunk));
    stream.on("end", () => resolve(Buffer.concat(chunks)));
    stream.on("error", reject);
  });
}

/**
 * Create a vibe from URL
 * @param {string} url - URL to import
 * @param {string} hubUrl - MyVibe URL
 * @param {string} accessToken - Access token
 * @param {Object} metadata - Vibe metadata
 * @returns {Promise<{did: string, id: string}>}
 */
export async function createVibeFromUrl(url, hubUrl, accessToken, metadata = {}) {
  const { origin } = new URL(hubUrl);
  const apiUrl = joinURL(origin, API_PATHS.VIBES_FROM_URL);

  console.log(chalk.cyan(`\nImporting URL: ${url}`));

  const response = await fetch(apiUrl, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${accessToken}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      url,
    }),
  });

  if (!response.ok) {
    if (response.status === 401 || response.status === 403) {
      await handleAuthError(hubUrl, response.status);
    }
    let errorMessage;
    try {
      const errorData = await response.json();
      errorMessage = errorData.error || errorData.message || response.statusText;
    } catch {
      errorMessage = response.statusText;
    }
    throw new Error(`Failed to create vibe from URL: ${errorMessage}`);
  }

  const result = await response.json();
  const blocklet = result.blocklet;

  if (!blocklet || !blocklet.did) {
    throw new Error("No blocklet info in response");
  }

  console.log(chalk.green(`✅ Vibe created! DID: ${blocklet.did}`));

  return {
    did: blocklet.did,
    id: blocklet.id,
    status: blocklet.status,
  };
}
```

### scripts/utils/zip.mjs

```
import { createWriteStream } from "node:fs";
import { stat, mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, basename } from "node:path";
import archiver from "archiver";
import chalk from "chalk";

/**
 * Compress a directory into a ZIP file
 * @param {string} dirPath - Path to the directory to compress
 * @param {string} [outputPath] - Optional output path for the ZIP file
 * @returns {Promise<{zipPath: string, cleanup: Function}>} - Path to the created ZIP and cleanup function
 */
export async function zipDirectory(dirPath, outputPath) {
  // Verify directory exists
  const dirStat = await stat(dirPath);
  if (!dirStat.isDirectory()) {
    throw new Error(`Not a directory: ${dirPath}`);
  }

  // Create temp directory if no output path specified
  let tempDir = null;
  let zipPath = outputPath;

  if (!zipPath) {
    tempDir = await mkdtemp(join(tmpdir(), "myvibe-publish-"));
    const dirName = basename(dirPath);
    zipPath = join(tempDir, `${dirName}.zip`);
  }

  console.log(chalk.cyan(`Compressing directory: ${dirPath}`));

  return new Promise((resolve, reject) => {
    const output = createWriteStream(zipPath);
    const archive = archiver("zip", {
      zlib: { level: 9 }, // Maximum compression
    });

    output.on("close", () => {
      const sizeKB = (archive.pointer() / 1024).toFixed(2);
      console.log(chalk.green(`✅ Created ZIP: ${zipPath} (${sizeKB} KB)`));

      resolve({
        zipPath,
        size: archive.pointer(),
        cleanup: async () => {
          if (tempDir) {
            try {
              await rm(tempDir, { recursive: true, force: true });
            } catch {
              // Ignore cleanup errors
            }
          }
        },
      });
    });

    archive.on("error", (err) => {
      reject(new Error(`Failed to create ZIP: ${err.message}`));
    });

    archive.on("warning", (err) => {
      if (err.code === "ENOENT") {
        console.warn(chalk.yellow(`Warning: ${err.message}`));
      } else {
        reject(err);
      }
    });

    // Progress logging
    let lastPercent = 0;
    archive.on("progress", (progress) => {
      const percent = Math.floor((progress.fs.processedBytes / progress.fs.totalBytes) * 100);
      if (percent >= lastPercent + 20) {
        console.log(chalk.gray(`  Compressing... ${percent}%`));
        lastPercent = percent;
      }
    });

    archive.pipe(output);

    // Add directory contents to ZIP (not the directory itself)
    archive.directory(dirPath, false);

    archive.finalize();
  });
}

/**
 * Get file info for upload
 * @param {string} filePath - Path to the file
 * @returns {Promise<{path: string, size: number, name: string, type: string}>}
 */
export async function getFileInfo(filePath) {
  const fileStat = await stat(filePath);

  if (!fileStat.isFile()) {
    throw new Error(`Not a file: ${filePath}`);
  }

  const name = basename(filePath);
  const ext = name.split(".").pop()?.toLowerCase();

  let type = "application/octet-stream";
  if (ext === "zip") {
    type = "application/zip";
  } else if (ext === "html" || ext === "htm") {
    type = "text/html";
  }

  return {
    path: filePath,
    size: fileStat.size,
    name,
    type,
  };
}
```

