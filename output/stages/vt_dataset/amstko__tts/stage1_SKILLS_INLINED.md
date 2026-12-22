---
name: tts
description: Convert text to speech using Hume AI (or OpenAI) API. Use when the user asks for an audio message, a voice reply, or to hear something "of vive voix".
---

# Text-to-Speech (TTS)

Convert text to speech and generate audio files (MP3).

## Hume AI (Preferred)

- **Preferred Voice**: `9e1f9e4f-691a-4bb0-b87c-e306a4c838ef`
- **Keys**: Stored in environment as `HUME_API_KEY` and `HUME_SECRET_KEY`.

### Usage

```bash
HUME_API_KEY="..." HUME_SECRET_KEY="..." node {baseDir}/scripts/generate_hume_speech.js --text "Hello Jonathan" --output "output.mp3"
```

## OpenAI (Legacy)

- **Preferred Voice**: `nova`
- **Usage**: `OPENAI_API_KEY="..." node {baseDir}/scripts/generate_speech.js --text "..." --output "..."`

## General Notes

- The scripts print a `MEDIA:` line with the absolute path to the generated file.
- Use the `message` tool to send the resulting file to the user.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "amstko",
  "slug": "tts",
  "displayName": "Tts",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769377345231,
    "commit": "https://github.com/clawdbot/skills/commit/061043a8a021db3db51c2c05493e09066738b8ef"
  },
  "history": []
}
```

### scripts/generate_hume_speech.js

```javascript
import fs from 'fs';
import path from 'path';
import { program } from 'commander';

program
  .requiredOption('-t, --text <text>', 'Text to convert to speech')
  .requiredOption('-o, --output <path>', 'Output file path (e.g., output.mp3)')
  .option('-v, --voice <voice>', 'Voice ID to use', '9e1f9e4f-691a-4bb0-b87c-e306a4c838ef')
  .parse(process.argv);

const options = program.opts();

async function main() {
  const apiKey = process.env.HUME_API_KEY;

  if (!apiKey) {
    console.error('Error: HUME_API_KEY environment variable must be set.');
    process.exit(1);
  }

  try {
    console.log(`Generating speech via Hume AI for: "${options.text.substring(0, 50)}..."`);
    
    const response = await fetch('https://api.hume.ai/v0/tts', {
      method: 'POST',
      headers: {
        'X-Hume-Api-Key': apiKey,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        utterances: [
          {
            text: options.text,
            voice: {
              id: options.voice
            }
          }
        ]
      })
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`Hume API error (${response.status}): ${errorText}`);
    }

    const json = await response.json();
    if (!json.generations || json.generations.length === 0) {
      throw new Error('Hume API returned no audio generations.');
    }

    const base64Audio = json.generations[0].audio;
    const buffer = Buffer.from(base64Audio, 'base64');
    await fs.promises.writeFile(options.output, buffer);
    
    const absolutePath = path.resolve(options.output);
    console.log(`Audio saved: ${absolutePath}`);
    console.log(`MEDIA: ${absolutePath}`);
  } catch (error) {
    console.error('Error generating speech with Hume:', error);
    process.exit(1);
  }
}

main();
```

### scripts/generate_speech.js

```javascript
import fs from 'fs';
import path from 'path';
import OpenAI from 'openai';
import { program } from 'commander';

program
  .requiredOption('-t, --text <text>', 'Text to convert to speech')
  .requiredOption('-o, --output <path>', 'Output file path (e.g., output.mp3)')
  .option('-v, --voice <voice>', 'Voice to use (alloy, echo, fable, onyx, nova, shimmer)', 'nova')
  .option('-m, --model <model>', 'Model to use (tts-1, tts-1-hd)', 'tts-1')
  .parse(process.argv);

const options = program.opts();

async function main() {
  const apiKey = process.env.OPENAI_API_KEY;
  if (!apiKey) {
    console.error('Error: OPENAI_API_KEY environment variable is not set.');
    process.exit(1);
  }

  const openai = new OpenAI({ apiKey });

  try {
    console.log(`Generating speech for: "${options.text.substring(0, 50)}..."`);
    const mp3 = await openai.audio.speech.create({
      model: options.model,
      voice: options.voice,
      input: options.text,
    });

    const buffer = Buffer.from(await mp3.arrayBuffer());
    await fs.promises.writeFile(options.output, buffer);
    
    const absolutePath = path.resolve(options.output);
    console.log(`Audio saved: ${absolutePath}`);
    console.log(`MEDIA: ${absolutePath}`);
  } catch (error) {
    console.error('Error generating speech:', error);
    process.exit(1);
  }
}

main();
```

### scripts/package.json

```json
{
  "name": "openai-tts-script",
  "version": "1.0.0",
  "description": "Helper script for OpenAI TTS",
  "main": "generate_speech.js",
  "dependencies": {
    "openai": "^4.0.0",
    "commander": "^11.0.0"
  }
}
```

