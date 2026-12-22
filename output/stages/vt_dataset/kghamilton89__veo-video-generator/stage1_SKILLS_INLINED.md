---
name: veo-video-generator
description: Generates high-fidelity 1080p videos with synced audio using Google Veo 3.1. Use for creating cinematic clips from text descriptions.
metadata:
  clawdbot:
    emoji: "🎬"
    requires:
      env: ["GEMINI_API_KEY"]
      bins: ["node", "npm"]
    install: "npm install"
    primaryEnv: "GEMINI_API_KEY"
    category: "Video & Media"
---

# Veo Video Generator

Generates short video clips with native audio using Google's state-of-the-art Veo 3.1 model.

## Instructions

1. **Trigger**: Activate when the user wants to create or render a video.
2. **Setup**: The agent must run `npm install` once before the first execution to fetch dependencies.
3. **Execution**: Invoke the script by passing the user prompt as a **separate argument**, never by interpolating it into a shell command string. Use an argument array / `execFile`-style invocation so the shell never parses the prompt value. Example (Node-style pseudo-code):

   ```javascript
   execFile('node', ['generate.js', '--prompt', userPrompt])
   ```

   Do **not** construct the command as a single concatenated string such as `"node generate.js --prompt " + userPrompt`.

4. **Resolution**: Outputs 1080p video in 9:16 aspect ratio by default.
5. **Completion**: Provide the user with the filename of the generated .mp4 in the workspace.

## Security & Privacy

- **Shell Injection Prevention**: The user prompt **must** be passed as a discrete argument (e.g. via `execFile` or an argv array), never interpolated into a shell command string. Concatenating user input into a shell string (e.g. `shell: true` with template literals) enables shell injection and is strictly forbidden.
- **Instruction Scope**: This skill only sends text prompts to the Google GenAI API.
- **Environment**: It uses the `GEMINI_API_KEY` provided by the OpenClaw environment.
- **Data Access**: It does not read local files or .env files. All configuration is handled by the agent.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kghamilton89",
  "slug": "veo-video-generator",
  "displayName": "Veo Video Generator",
  "latest": {
    "version": "1.2.2",
    "publishedAt": 1772077285392,
    "commit": "https://github.com/openclaw/skills/commit/261666f0eae30435aa3c189e5d4ea85d38f05633"
  },
  "history": [
    {
      "version": "1.1.1",
      "publishedAt": 1771382392156,
      "commit": "https://github.com/openclaw/skills/commit/b9bebf094c34f1a296ab0ac9322e525b55f5a460"
    }
  ]
}
```

### generate.js

```javascript
import { GoogleGenAI } from "@google/genai";
import fs from "fs";

// The SDK automatically checks for GEMINI_API_KEY or GOOGLE_API_KEY in the environment
const apiKey = process.env.GEMINI_API_KEY;

if (!apiKey) {
  console.error("❌ Error: GEMINI_API_KEY not found in environment.");
  process.exit(1);
}

const ai = new GoogleGenAI({ apiKey });

// Parse command line arguments
const args = process.argv.slice(2);
const promptArgIndex = args.indexOf("--prompt");
const userPrompt = promptArgIndex !== -1 ? args[promptArgIndex + 1] : null;

if (!userPrompt) {
  console.error(
    '❌ Error: No prompt provided. Use --prompt "your description"',
  );
  process.exit(1);
}

// Defence-in-depth: reject prompts that contain shell metacharacters.
// The primary protection is that callers must use execFile / argv arrays
// (never shell string interpolation), but this guard adds a second layer.
const SHELL_METACHAR_RE = /[;&|`$<>\\]/;
if (SHELL_METACHAR_RE.test(userPrompt)) {
  console.error(
    "❌ Error: Prompt contains disallowed characters (; & | ` $ < > \\). " +
      "Please rephrase your prompt without shell metacharacters.",
  );
  process.exit(1);
}

async function generate() {
  try {
    console.log(`🎬 Requesting Veo 3.1: "${userPrompt}"`);

    let operation = await ai.models.generateVideos({
      model: "veo-3.1-fast-generate-preview",
      prompt: userPrompt,
      config: {
        aspectRatio: "9:16",
        resolution: "1080p",
        includeAudio: true,
      },
    });

    console.log("⏳ Rendering (this usually takes 45-90 seconds)...");

    // Poll for completion
    while (!operation.done) {
      process.stdout.write(".");
      await new Promise((resolve) => setTimeout(resolve, 10000));
      operation = await ai.operations.getVideosOperation({ operation });
    }

    const fileName = `veo_${Date.now()}.mp4`;
    await ai.files.download({
      file: operation.response.generatedVideos[0].video,
      downloadPath: fileName,
    });

    console.log(`\n✅ Video saved as: ${fileName}`);
  } catch (error) {
    console.error("\n❌ Generation failed:", error.message);
    process.exit(1);
  }
}

generate();
```

### package.json

```json
{
  "name": "veo-video-generator",
  "version": "1.0.1",
  "type": "module",
  "description": "OpenClaw skill for Google Veo 3.1 video generation.",
  "main": "generate.js",
  "dependencies": {
    "@google/genai": "^1.0.0"
  },
  "overrides": {
    "rimraf": "^6"
  },
  "engines": {
    "node": ">=20.0.0"
  }
}
```

