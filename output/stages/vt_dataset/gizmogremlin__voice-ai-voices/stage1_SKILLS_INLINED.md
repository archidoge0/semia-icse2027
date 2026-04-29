---
name: voice-ai-tts
description: >
  High-quality voice synthesis with 9 personas, 11 languages, and streaming using Voice.ai API.
version: 1.1.5
tags: [tts, voice, speech, voice-ai, audio, streaming, multilingual]
metadata: {"clawdbot":{"emoji":"🎙️","requires":{"bins":["node"],"env":["VOICE_AI_API_KEY"]},"primaryEnv":"VOICE_AI_API_KEY"},"openclaw":{"requires":{"bins":["node"],"env":{"VOICE_AI_API_KEY":"required"},"note":"Set VOICE_AI_API_KEY via an environment variable."}}}
---

# Voice.ai Voices

## ✨ Features

- **9 Voice Personas** - Carefully curated voices for different use cases
- **11 Languages** - Multi-language synthesis with multilingual model
- **Streaming Mode** - Real-time audio output as it generates
- **Voice Design** - Customize with temperature and top_p parameters
- **OpenClaw Integration** - Works with OpenClaw's built-in TTS

---

## ⚙️ Configuration

Set your API key as an environment variable:

```bash
export VOICE_AI_API_KEY="your-api-key"
```

**Get your API key:** [Voice.ai Dashboard](https://voice.ai/dashboard)

---

## 📦 Installation

No install step is required. This skill bundles a Node.js CLI and SDK (no external npm dependencies).

## 🧩 Key Files

- [`scripts/tts.js`](scripts/tts.js) - CLI entrypoint
- [`voice-ai-tts-sdk.js`](voice-ai-tts-sdk.js) - Node.js SDK used by the CLI
- [`voices.json`](voices.json) - Voice definitions used by the CLI
- [`voice-ai-tts.yaml`](voice-ai-tts.yaml) - API specification
- [`package.json`](package.json) - Skill metadata for tooling

## Security Notes

See [`SECURITY.md`](SECURITY.md) for the full security and privacy overview.

This skill:
- Makes outbound HTTPS requests only to `https://dev.voice.ai`
- Reads local files: `voices.json`
- Writes audio output to the `--output` path (default `output.mp3`)
- Does not execute shell commands and does not modify system configuration files

## 🌐 API Endpoint

The SDK and spec use `https://dev.voice.ai`, which is the official Voice.ai production API domain.

---

## 🤖 OpenClaw Integration

OpenClaw can invoke the CLI script directly if your environment exposes `VOICE_AI_API_KEY`. Use the `/tts` commands as configured by your OpenClaw installation.

---

## 📝 Triggers

These chat commands work with OpenClaw:

| Command | Description |
|---------|-------------|
| `/tts <text>` | Generate speech with default voice |
| `/tts --voice ellie <text>` | Generate speech with specific voice |
| `/tts --stream <text>` | Generate with streaming mode |
| `/voices` | List available voices |

**Examples:**

```
/tts Hello, welcome to Voice.ai!
/tts --voice oliver Good morning, everyone.
/tts --voice lilith --stream This is a long story that will stream as it generates...
```

---

## 🎙️ Available Voices

| Voice   | ID | Gender | Persona     | Best For                   |
|---------|-----|--------|-------------|----------------------------|
| ellie   | `d1bf0f33-8e0e-4fbf-acf8-45c3c6262513` | female | youthful    | Vlogs, social content      |
| oliver  | `f9e6a5eb-a7fd-4525-9e92-75125249c933` | male   | british     | Narration, tutorials       |
| lilith  | `4388040c-8812-42f4-a264-f457a6b2b5b9` | female | soft        | ASMR, calm content         |
| smooth  | `dbb271df-db25-4225-abb0-5200ba1426bc` | male   | deep        | Documentaries, audiobooks  |
| shadow  | `72d2a864-b236-402e-a166-a838ccc2c273` | male   | distinctive | Gaming, entertainment      |
| sakura  | `559d3b72-3e79-4f11-9b62-9ec702a6c057` | female | anime       | Character voices           |
| zenith  | `ed751d4d-e633-4bb0-8f5e-b5c8ddb04402` | male   | deep        | Gaming, dramatic content   |
| flora   | `a931a6af-fb01-42f0-a8c0-bd14bc302bb1` | female | cheerful    | Kids content, upbeat       |
| commander | `bd35e4e6-6283-46b9-86b6-7cfa3dd409b9` | male   | heroic      | Gaming, action content     |

---

## 🌍 Supported Languages

| Code | Language   |
|------|------------|
| `en` | English    |
| `es` | Spanish    |
| `fr` | French     |
| `de` | German     |
| `it` | Italian    |
| `pt` | Portuguese |
| `pl` | Polish     |
| `ru` | Russian    |
| `nl` | Dutch      |
| `sv` | Swedish    |
| `ca` | Catalan    |

Use the multilingual model for non-English languages:

```javascript
const audio = await client.generateSpeech({
  text: 'Bonjour le monde!',
  voice_id: 'ellie-voice-id',
  model: 'voiceai-tts-multilingual-v1-latest',
  language: 'fr'
});
```

---

## 🎨 Voice Design

Customize voice output with these parameters:

| Parameter | Range | Default | Description |
|-----------|-------|---------|-------------|
| `temperature` | 0-2 | 1.0 | Higher = more expressive, lower = more consistent |
| `top_p` | 0-1 | 0.8 | Controls randomness in speech generation |

**Example:**

```javascript
const audio = await client.generateSpeech({
  text: 'This will sound very expressive!',
  voice_id: 'ellie-voice-id',
  temperature: 1.8,
  top_p: 0.9
});
```

---

## 📡 Streaming Mode

Generate audio with real-time streaming (recommended for long texts):

```bash
# Stream audio as it generates
node scripts/tts.js --text "This is a long story..." --voice ellie --stream

# Streaming with custom output
node scripts/tts.js --text "Chapter one..." --voice oliver --stream --output chapter1.mp3
```

**SDK streaming:**

```javascript
const stream = await client.streamSpeech({
  text: 'Long text here...',
  voice_id: 'ellie-voice-id'
});

// Pipe to file
stream.pipe(fs.createWriteStream('output.mp3'));

// Or handle chunks
stream.on('data', chunk => {
  // Process audio chunk
});
```

---

## 🔊 Audio Formats

| Format | Description | Use Case |
|--------|-------------|----------|
| `mp3` | Standard MP3 (32kHz) | General use |
| `wav` | Uncompressed WAV | High quality |
| `pcm` | Raw PCM audio | Processing |
| `opus_48000_128` | Opus 128kbps | Streaming |
| `mp3_44100_192` | High-quality MP3 | Professional |

See `voice-ai-tts-sdk.js` for all format options.

---

## 💻 CLI Usage

```bash
# Set API key
export VOICE_AI_API_KEY="your-key-here"

# Generate speech
node scripts/tts.js --text "Hello world!" --voice ellie

# Choose different voice
node scripts/tts.js --text "Good morning!" --voice oliver --output morning.mp3

# Use streaming for long texts
node scripts/tts.js --text "Once upon a time..." --voice lilith --stream

# Show help
node scripts/tts.js --help
```

---

## 📁 Files

```
voice-ai-tts/
├── SKILL.md              # This documentation
├── README.md             # Quick start
├── CHANGELOG.md          # Version history
├── LICENSE.md            # MIT license
├── SECURITY.md           # Security & privacy notes
├── voices.json           # Voice definitions
├── voice-ai-tts.yaml     # OpenAPI specification
├── voice-ai-tts-sdk.js   # JavaScript/Node.js SDK
├── package.json          # OpenClaw metadata
├── scripts/
│   └── tts.js            # CLI tool
```

---

## 💰 Cost & Usage

Voice.ai uses a credit-based system. Check your usage:

```javascript
// The SDK tracks usage via API responses
const voices = await client.listVoices();
// Check response headers for rate limit info
```

**Tips to reduce costs:**
- Use streaming for long texts (more efficient)
- Cache generated audio when possible
- Use appropriate audio quality for your use case

---

## 🔗 Links

- **[Get API Key](https://voice.ai/dashboard)** - Sign up and get your key
- **[API Documentation](https://voice.ai/docs)** - Full API reference
- **[Voice Library](https://voice.ai/voices)** - Browse all voices
- **[API Reference](https://voice.ai/docs/api-reference/text-to-speech/generate-speech)** - Endpoint details
- **[Pricing](https://voice.ai/pricing)** - Plans and credits

---

## 📋 Changelog

### v1.1.5 (2026-02-16)
- Declare runtime requirements via `metadata.clawdbot` so ClawHub shows required env vars

### v1.1.4 (2026-02-16)
- Declare `VOICE_AI_API_KEY` as primary env var in metadata

### v1.1.3 (2026-02-16)
- Remove voice-sample upload features from the published bundle to reduce privacy risk
- Require `VOICE_AI_API_KEY` via environment variable only

### v1.1.2 (2026-02-16)
- Added `SECURITY.md` and `LICENSE.md` for provenance and transparency
- Restricted SDK transport to HTTPS only

### v1.1.1 (2026-02-16)
- Packaging metadata improvements for ClawHub import (bin/files metadata)

### v1.1.0 (2026-02-16)
- Declared required credentials in metadata
- Documented the production API endpoint domain
- Renamed voice personas for IP-safe labeling
- Added `voices.json` for voice data

### v1.0.0 (2025-01-31)
- Initial release
- 9 curated voice personas
- 11 language support
- Streaming mode
- Voice design parameters
- Full SDK with error handling
- CLI tool

---

## 🛠️ SDK Quick Reference

```javascript
const VoiceAI = require('./voice-ai-tts-sdk');
const client = new VoiceAI(process.env.VOICE_AI_API_KEY);

// List voices
const voices = await client.listVoices({ limit: 10 });

// Get voice details
const voice = await client.getVoice('voice-id');

// Generate speech
const audio = await client.generateSpeech({
  text: 'Hello, world!',
  voice_id: 'voice-id',
  audio_format: 'mp3'
});

// Generate to file
await client.generateSpeechToFile(
  { text: 'Hello!', voice_id: 'voice-id' },
  'output.mp3'
);

// Stream speech
const stream = await client.streamSpeech({
  text: 'Long text...',
  voice_id: 'voice-id'
});

// Delete voice
await client.deleteVoice('voice-id');
```

---

## ❓ Troubleshooting

| Error | Cause | Solution |
|-------|-------|----------|
| `AuthenticationError` | Invalid API key | Check your `VOICE_AI_API_KEY` |
| `PaymentRequiredError` | Out of credits | Add credits at voice.ai/dashboard |
| `RateLimitError` | Too many requests | Wait and retry, or upgrade plan |
| `ValidationError` | Invalid parameters | Check text length and voice_id |

---

Made with ❤️ by [Nick Gill](https://github.com/gizmoGremlin)

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## [1.1.5] - 2026-02-16
### Changed
- Declare runtime requirements via `metadata.clawdbot` so ClawHub shows required env vars

## [1.1.4] - 2026-02-16
### Changed
- Declare `VOICE_AI_API_KEY` as primary env var in metadata

## [1.1.3] - 2026-02-16
### Changed
- Remove voice-sample upload features from the published bundle to reduce privacy risk
- Require `VOICE_AI_API_KEY` via environment variable only

## [1.1.2] - 2026-02-16
### Changed
- Added `SECURITY.md` and `LICENSE.md` for provenance and transparency
- Restricted SDK transport to HTTPS only

## [1.1.1] - 2026-02-16
### Changed
- Packaging metadata improvements for ClawHub import (bin/files metadata)

## [1.1.0] - 2026-02-16
### Changed
- Declared required credentials in metadata
- Documented the production API endpoint domain
- Renamed voice personas for IP-safe labeling
- Added `voices.json` for voice data

## [1.0.0] - 2026-01-31
- Initial release

### LICENSE.md

MIT License

Copyright (c) 2026 Nick Gill

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

### README.md

# Voice.ai Voices

High-quality voice synthesis with 9 personas, 11 languages, and streaming using the Voice.ai API.

Requires Node.js 18+.

## Quick Start

```bash
# Set API key
export VOICE_AI_API_KEY="your-key-here"

# Generate speech
node scripts/tts.js --text "Hello world!" --voice ellie

# Streaming for long text
node scripts/tts.js --text "Once upon a time..." --voice lilith --stream
```

## Configuration

The CLI requires `VOICE_AI_API_KEY` to be set as an environment variable.

## API Endpoint

The SDK uses `https://dev.voice.ai`, which is the official Voice.ai production API domain.

## Voices

Voice definitions live in `voices.json`. Use the CLI with `--voice <name>`:

```
ellie, oliver, lilith, smooth, shadow, sakura, zenith, flora, commander
```

## Documentation

- `SKILL.md` for full usage and examples
- `voice-ai-tts.yaml` for the API spec
- `voice-ai-tts-sdk.js` for SDK usage

## Security

See `SECURITY.md` for a clear list of what the skill reads/writes locally and what endpoints it contacts.

## Links

- Voice.ai Dashboard: https://voice.ai/dashboard
- Voice.ai Docs: https://voice.ai/docs

### SECURITY.md

# Security

This skill is a small Node.js CLI + SDK for Voice.ai text-to-speech.

## Credentials

- The only credential used is `VOICE_AI_API_KEY`.
- The CLI reads it from the `VOICE_AI_API_KEY` environment variable.

## Network Access

- Outbound HTTPS requests are made only to `https://dev.voice.ai` (Voice.ai's production API domain).
- The SDK rejects non-HTTPS base URLs.

## Local File Access

The skill reads/writes local files only for its documented behavior:

- Reads `voices.json` to map friendly voice names to voice IDs.
- Writes the generated audio to `--output` (default `output.mp3`).

## What This Skill Does Not Do

- Does not execute shell commands (`child_process` is not used).
- Does not download or install other software.
- Does not modify system configuration files.
- Does not run persistently in the background.

## Reporting

If you find a security issue, please open an issue in the GitHub repository with a minimal reproduction and impact summary.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gizmogremlin",
  "slug": "voice-ai-voices",
  "displayName": "Voice.ai Voices",
  "latest": {
    "version": "1.1.5",
    "publishedAt": 1771285443904,
    "commit": "https://github.com/openclaw/skills/commit/d62ad33318e331434cb9368e13776097d59e8a4e"
  },
  "history": [
    {
      "version": "0.1.2",
      "publishedAt": 1769868734366,
      "commit": "https://github.com/clawdbot/skills/commit/72e9e945d99393deedfd536191f2be9c95762bdf"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1769863073402,
      "commit": "https://github.com/clawdbot/skills/commit/08417d5291a4c3af427856c083203509d4fd3ad9"
    }
  ]
}
```

### package.json

```json
{
  "name": "voice-ai-tts",
  "version": "1.1.5",
  "description": "High-quality voice synthesis with 9 personas, 11 languages, and streaming using Voice.ai API.",
  "main": "SKILL.md",
  "bin": {
    "voice-ai-tts": "scripts/tts.js"
  },
  "engines": {
    "node": ">=18"
  },
  "files": [
    "SKILL.md",
    "README.md",
    "CHANGELOG.md",
    "LICENSE.md",
    "SECURITY.md",
    "voices.json",
    "voice-ai-tts.yaml",
    "voice-ai-tts-sdk.js",
    "scripts/tts.js"
  ],
  "keywords": ["tts", "voice", "speech", "voice-ai", "audio"],
  "author": "gizmoGremlin",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/gizmoGremlin/openclaw-skill-voice-ai-voices.git"
  },
  "openclaw": {
    "skill": true,
    "requirements": {
      "bins": ["node"],
      "env": {
        "VOICE_AI_API_KEY": "required"
      }
    }
  }
}
```

### scripts/tts.js

```javascript
#!/usr/bin/env node
/**
 * Voice.ai TTS CLI
 * Usage: node scripts/tts.js --text "Hello!" --voice ellie --output hello.mp3
 */

const VoiceAI = require('../voice-ai-tts-sdk');
const fs = require('fs');
const path = require('path');

const VOICES_PATH = path.join(__dirname, '..', 'voices.json');
let cachedVoiceData = null;

function loadVoiceData() {
  if (!cachedVoiceData) {
    const raw = fs.readFileSync(VOICES_PATH, 'utf8');
    cachedVoiceData = JSON.parse(raw);
  }
  return cachedVoiceData;
}

function getVoiceMap() {
  const data = loadVoiceData();
  return data.voices || {};
}

function listVoiceNames() {
  return Object.keys(getVoiceMap()).sort().join(', ');
}

function parseArgs() {
  const args = process.argv.slice(2);
  const opts = { output: 'output.mp3', stream: false };
  
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--text' && args[i + 1]) opts.text = args[++i];
    else if (args[i] === '--voice' && args[i + 1]) opts.voice = args[++i];
    else if (args[i] === '--output' && args[i + 1]) opts.output = args[++i];
    else if (args[i] === '--stream') opts.stream = true;
    else if (args[i] === '--help') {
      console.log(`
Voice.ai TTS CLI

Usage:
  node scripts/tts.js --text "Hello!" --voice ellie
  node scripts/tts.js --text "Long text..." --voice oliver --stream
  node scripts/tts.js --text "Custom output" --output custom.mp3

Options:
  --text     Text to convert to speech (required)
  --voice    Voice name: ${listVoiceNames()}
  --output   Output file (default: output.mp3)
  --stream   Use streaming mode (good for long texts)

Environment:
  VOICE_AI_API_KEY  Your Voice.ai API key
`);
      process.exit(0);
    }
  }
  return opts;
}

async function main() {
  const opts = parseArgs();
  
  if (!opts.text) {
    console.error('Error: --text is required');
    process.exit(1);
  }
  
  const apiKey = process.env.VOICE_AI_API_KEY;
  if (!apiKey) {
    console.error('Error: VOICE_AI_API_KEY is required (set it as an environment variable)');
    process.exit(1);
  }
  
  const client = new VoiceAI(apiKey);
  const voiceMap = getVoiceMap();
  const voiceName = opts.voice ? opts.voice.toLowerCase() : undefined;
  const voiceEntry = voiceName ? voiceMap[voiceName] : undefined;
  if (voiceName && !voiceEntry) {
    console.error(`Error: Unknown voice "${opts.voice}". Available voices: ${listVoiceNames()}`);
    process.exit(1);
  }
  const voiceId = voiceEntry ? voiceEntry.voice_id : undefined;
  
  console.log(`Generating speech${opts.stream ? ' (streaming)' : ''}...`);
  
  if (opts.stream) {
    await client.streamSpeechToFile({ text: opts.text, voice_id: voiceId }, opts.output);
  } else {
    await client.generateSpeechToFile({ text: opts.text, voice_id: voiceId }, opts.output);
  }
  
  console.log(`✅ Saved to ${opts.output}`);
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
```

### voice-ai-tts-sdk.js

```javascript
/**
 * Voice.ai Text-to-Speech SDK
 * 
 * A comprehensive JavaScript/Node.js SDK for Voice.ai's TTS API.
 * Supports speech generation, streaming, and voice management.
 * 
 * @version 1.1.5
 * @author Nick Gill (https://github.com/gizmoGremlin)
 * @license MIT
 * @see https://voice.ai/docs
 * 
 * @example
 * const VoiceAI = require('./voice-ai-tts-sdk');
 * const client = new VoiceAI('your-api-key');
 * 
 * // List voices
 * const voices = await client.listVoices({ limit: 10 });
 * 
 * // Generate speech
 * const audio = await client.generateSpeech({
 *   text: 'Hello, world!',
 *   voice_id: 'abc123'
 * });
 */

const https = require('https');
const fs = require('fs');
const { URL } = require('url');

// ============================================================================
// Constants
// ============================================================================

// Official Voice.ai production API endpoint (dev.voice.ai is the production domain).
const BASE_URL = 'https://dev.voice.ai';
const API_VERSION = 'v1';

const AUDIO_FORMATS = {
  // Basic formats (32kHz)
  MP3: 'mp3',
  WAV: 'wav',
  PCM: 'pcm',
  
  // Telephony
  ALAW_8000: 'alaw_8000',
  ULAW_8000: 'ulaw_8000',
  
  // MP3 variants
  MP3_22050_32: 'mp3_22050_32',
  MP3_24000_48: 'mp3_24000_48',
  MP3_44100_32: 'mp3_44100_32',
  MP3_44100_64: 'mp3_44100_64',
  MP3_44100_96: 'mp3_44100_96',
  MP3_44100_128: 'mp3_44100_128',
  MP3_44100_192: 'mp3_44100_192',
  
  // Opus variants
  OPUS_48000_32: 'opus_48000_32',
  OPUS_48000_64: 'opus_48000_64',
  OPUS_48000_96: 'opus_48000_96',
  OPUS_48000_128: 'opus_48000_128',
  OPUS_48000_192: 'opus_48000_192',
  
  // PCM variants
  PCM_8000: 'pcm_8000',
  PCM_16000: 'pcm_16000',
  PCM_22050: 'pcm_22050',
  PCM_24000: 'pcm_24000',
  PCM_32000: 'pcm_32000',
  PCM_44100: 'pcm_44100',
  PCM_48000: 'pcm_48000',
  
  // WAV variants
  WAV_16000: 'wav_16000',
  WAV_22050: 'wav_22050',
  WAV_24000: 'wav_24000'
};

const MODELS = {
  TTS_V1_LATEST: 'voiceai-tts-v1-latest',
  TTS_V1_2025_12_19: 'voiceai-tts-v1-2025-12-19',
  MULTILINGUAL_V1_LATEST: 'voiceai-tts-multilingual-v1-latest',
  MULTILINGUAL_V1_2025_01_14: 'voiceai-tts-multilingual-v1-2025-01-14'
};

const LANGUAGES = {
  ENGLISH: 'en',
  SPANISH: 'es',
  FRENCH: 'fr',
  GERMAN: 'de',
  ITALIAN: 'it',
  PORTUGUESE: 'pt',
  POLISH: 'pl',
  RUSSIAN: 'ru',
  DUTCH: 'nl',
  SWEDISH: 'sv',
  CATALAN: 'ca'
};

const VOICE_VISIBILITY = {
  PUBLIC: 'PUBLIC',
  PRIVATE: 'PRIVATE'
};

const VOICE_STATUS = {
  PENDING: 'PENDING',
  PROCESSING: 'PROCESSING',
  AVAILABLE: 'AVAILABLE',
  FAILED: 'FAILED'
};

// ============================================================================
// Error Classes
// ============================================================================

class VoiceAIError extends Error {
  constructor(message, code, details = null) {
    super(message);
    this.name = 'VoiceAIError';
    this.code = code;
    this.details = details;
  }
}

class AuthenticationError extends VoiceAIError {
  constructor(message = 'Invalid or missing API key') {
    super(message, 401);
    this.name = 'AuthenticationError';
  }
}

class PaymentRequiredError extends VoiceAIError {
  constructor(message = 'Insufficient credits or voice slot limit reached') {
    super(message, 402);
    this.name = 'PaymentRequiredError';
  }
}

class NotFoundError extends VoiceAIError {
  constructor(message = 'Resource not found') {
    super(message, 404);
    this.name = 'NotFoundError';
  }
}

class ValidationError extends VoiceAIError {
  constructor(message, details) {
    super(message, 422, details);
    this.name = 'ValidationError';
  }
}

class RateLimitError extends VoiceAIError {
  constructor(message = 'Rate limit exceeded') {
    super(message, 429);
    this.name = 'RateLimitError';
  }
}

// ============================================================================
// Main Client Class
// ============================================================================

class VoiceAI {
  /**
   * Create a Voice.ai API client
   * @param {string} apiKey - Your Voice.ai API key
   * @param {Object} options - Configuration options
   * @param {string} options.baseUrl - API base URL (default: https://dev.voice.ai)
   *   Note: dev.voice.ai is the official production API domain. Only https base URLs are supported.
   * @param {number} options.timeout - Request timeout in ms (default: 60000)
   */
  constructor(apiKey, options = {}) {
    if (!apiKey) {
      throw new AuthenticationError('API key is required');
    }
    
    this.apiKey = apiKey;
    this.baseUrl = options.baseUrl || BASE_URL;
    this.timeout = options.timeout || 60000;
    
    // Expose constants
    this.AUDIO_FORMATS = AUDIO_FORMATS;
    this.MODELS = MODELS;
    this.LANGUAGES = LANGUAGES;
    this.VOICE_VISIBILITY = VOICE_VISIBILITY;
    this.VOICE_STATUS = VOICE_STATUS;
  }

  // --------------------------------------------------------------------------
  // Private Methods
  // --------------------------------------------------------------------------

  /**
   * Make an HTTP request to the API
   * @private
   */
  async _request(method, endpoint, options = {}) {
    const url = new URL(`/api/${API_VERSION}${endpoint}`, this.baseUrl);

    if (url.protocol !== 'https:') {
      throw new ValidationError('Only https baseUrl is supported');
    }
    
    // Add query parameters
    if (options.params) {
      Object.entries(options.params).forEach(([key, value]) => {
        if (value !== undefined && value !== null) {
          url.searchParams.append(key, value);
        }
      });
    }

    const requestOptions = {
      method,
      hostname: url.hostname,
      path: url.pathname + url.search,
      port: url.port || 443,
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'User-Agent': 'VoiceAI-SDK/1.1.5',
        ...options.headers
      },
      timeout: this.timeout
    };

    if (options.body && typeof options.body === 'object' && !options.isFormData) {
      requestOptions.headers['Content-Type'] = 'application/json';
    }

    return new Promise((resolve, reject) => {
      const req = https.request(requestOptions, (res) => {
        const chunks = [];
        
        res.on('data', chunk => chunks.push(chunk));
        
        res.on('end', () => {
          const buffer = Buffer.concat(chunks);
          
          // Handle errors
          if (res.statusCode >= 400) {
            let errorData;
            try {
              errorData = JSON.parse(buffer.toString());
            } catch {
              errorData = { error: buffer.toString() || 'Unknown error' };
            }
            
            switch (res.statusCode) {
              case 401:
                reject(new AuthenticationError(errorData.error));
                break;
              case 402:
                reject(new PaymentRequiredError(errorData.error));
                break;
              case 404:
                reject(new NotFoundError(errorData.error));
                break;
              case 422:
                reject(new ValidationError(errorData.error, errorData.detail));
                break;
              case 429:
                reject(new RateLimitError(errorData.error));
                break;
              default:
                reject(new VoiceAIError(errorData.error, res.statusCode, errorData.detail));
            }
            return;
          }
          
          // Return binary for audio responses
          const contentType = res.headers['content-type'] || '';
          if (contentType.startsWith('audio/') || options.binary) {
            resolve(buffer);
          } else {
            try {
              resolve(JSON.parse(buffer.toString()));
            } catch {
              resolve(buffer.toString());
            }
          }
        });
      });

      req.on('error', reject);
      req.on('timeout', () => {
        req.destroy();
        reject(new VoiceAIError('Request timeout', 'TIMEOUT'));
      });

      // Send body
      if (options.body) {
        if (options.isFormData) {
          req.write(options.body);
        } else if (typeof options.body === 'object') {
          req.write(JSON.stringify(options.body));
        } else {
          req.write(options.body);
        }
      }
      
      req.end();
    });
  }

  /**
   * Make a streaming request
   * @private
   */
  _streamRequest(method, endpoint, options = {}) {
    const url = new URL(`/api/${API_VERSION}${endpoint}`, this.baseUrl);

    if (url.protocol !== 'https:') {
      throw new ValidationError('Only https baseUrl is supported');
    }
    
    const requestOptions = {
      method,
      hostname: url.hostname,
      path: url.pathname,
      port: url.port || 443,
      headers: {
        'Authorization': `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json',
        'User-Agent': 'VoiceAI-SDK/1.1.5',
        ...options.headers
      }
    };
    
    return new Promise((resolve, reject) => {
      const req = https.request(requestOptions, (res) => {
        if (res.statusCode >= 400) {
          const chunks = [];
          res.on('data', chunk => chunks.push(chunk));
          res.on('end', () => {
            const buffer = Buffer.concat(chunks);
            try {
              const errorData = JSON.parse(buffer.toString());
              reject(new VoiceAIError(errorData.error, res.statusCode));
            } catch {
              reject(new VoiceAIError('Request failed', res.statusCode));
            }
          });
          return;
        }
        resolve(res);
      });

      req.on('error', reject);

      if (options.body) {
        req.write(JSON.stringify(options.body));
      }
      
      req.end();
    });
  }

  // --------------------------------------------------------------------------
  // Voice Management
  // --------------------------------------------------------------------------

  /**
   * List available voices
   * @param {Object} options - Query options
   * @param {number} options.limit - Max voices to return (default: 10)
   * @param {number} options.offset - Pagination offset
   * @param {string} options.visibility - Filter by PUBLIC or PRIVATE
   * @returns {Promise<Object>} Voice list response
   */
  async listVoices(options = {}) {
    const { limit = 10, offset = 0, visibility } = options;
    
    return this._request('GET', '/tts/voices', {
      params: { limit, offset, visibility }
    });
  }

  /**
   * Get voice details
   * @param {string} voiceId - The voice ID
   * @returns {Promise<Object>} Voice details
   */
  async getVoice(voiceId) {
    if (!voiceId) {
      throw new ValidationError('Voice ID is required');
    }
    
    return this._request('GET', `/tts/voice/${voiceId}`);
  }

  /**
   * Update voice metadata
   * @param {string} voiceId - The voice ID
   * @param {Object} updates - Fields to update
   * @param {string} updates.name - New voice name
   * @param {string} updates.voice_visibility - New visibility (PUBLIC/PRIVATE)
   * @returns {Promise<Object>} Updated voice
   */
  async updateVoice(voiceId, updates) {
    if (!voiceId) {
      throw new ValidationError('Voice ID is required');
    }
    
    return this._request('PATCH', `/tts/voice/${voiceId}`, {
      body: updates
    });
  }

  /**
   * Delete a voice
   * @param {string} voiceId - The voice ID to delete
   * @returns {Promise<Object>} Deletion confirmation
   */
  async deleteVoice(voiceId) {
    if (!voiceId) {
      throw new ValidationError('Voice ID is required');
    }
    
    return this._request('DELETE', `/tts/voice/${voiceId}`);
  }

  // --------------------------------------------------------------------------
  // Speech Generation
  // --------------------------------------------------------------------------

  /**
   * Generate speech from text
   * @param {Object} options - Generation options
   * @param {string} options.text - Text to convert to speech (required)
   * @param {string} options.voice_id - Voice ID to use
   * @param {string} options.audio_format - Output format (default: 'mp3')
   * @param {number} options.temperature - Sampling temperature 0-2 (default: 1)
   * @param {number} options.top_p - Nucleus sampling 0-1 (default: 0.8)
   * @param {string} options.model - TTS model to use
   * @param {string} options.language - Language code (default: 'en')
   * @returns {Promise<Buffer>} Audio data buffer
   */
  async generateSpeech(options) {
    const {
      text,
      voice_id,
      audio_format = 'mp3',
      temperature = 1.0,
      top_p = 0.8,
      model,
      language = 'en'
    } = options;

    if (!text) {
      throw new ValidationError('Text is required');
    }

    return this._request('POST', '/tts/speech', {
      body: {
        text,
        voice_id,
        audio_format,
        temperature,
        top_p,
        model,
        language
      },
      binary: true
    });
  }

  /**
   * Generate speech and save to file
   * @param {Object} options - Generation options (same as generateSpeech)
   * @param {string} outputPath - Path to save the audio file
   * @returns {Promise<string>} Path to saved file
   */
  async generateSpeechToFile(options, outputPath) {
    const audio = await this.generateSpeech(options);
    fs.writeFileSync(outputPath, audio);
    return outputPath;
  }

  /**
   * Generate speech with streaming
   * @param {Object} options - Generation options
   * @returns {Promise<ReadableStream>} Streaming audio response
   */
  async streamSpeech(options) {
    const {
      text,
      voice_id,
      audio_format = 'mp3',
      temperature = 1.0,
      top_p = 0.8,
      model,
      language = 'en'
    } = options;

    if (!text) {
      throw new ValidationError('Text is required');
    }

    return this._streamRequest('POST', '/tts/speech/stream', {
      body: {
        text,
        voice_id,
        audio_format,
        temperature,
        top_p,
        model,
        language
      }
    });
  }

  /**
   * Stream speech to file
   * @param {Object} options - Generation options
   * @param {string} outputPath - Path to save the audio file
   * @returns {Promise<string>} Path to saved file
   */
  async streamSpeechToFile(options, outputPath) {
    const stream = await this.streamSpeech(options);
    
    return new Promise((resolve, reject) => {
      const writeStream = fs.createWriteStream(outputPath);
      
      stream.pipe(writeStream);
      
      writeStream.on('finish', () => resolve(outputPath));
      writeStream.on('error', reject);
      stream.on('error', reject);
    });
  }

  // --------------------------------------------------------------------------
  // Utility Methods
  // --------------------------------------------------------------------------

  /**
   * Check if API key is valid
   * @returns {Promise<boolean>} True if valid
   */
  async validateApiKey() {
    try {
      await this.listVoices({ limit: 1 });
      return true;
    } catch (error) {
      if (error instanceof AuthenticationError) {
        return false;
      }
      throw error;
    }
  }

  /**
   * Get first N voices (convenience method)
   * @param {number} count - Number of voices to retrieve
   * @returns {Promise<Array>} Array of voice objects
   */
  async getFirstVoices(count = 10) {
    const response = await this.listVoices({ limit: count });
    return response.voices || [];
  }
}

// ============================================================================
// Exports
// ============================================================================

module.exports = VoiceAI;
module.exports.VoiceAI = VoiceAI;
module.exports.VoiceAIError = VoiceAIError;
module.exports.AuthenticationError = AuthenticationError;
module.exports.PaymentRequiredError = PaymentRequiredError;
module.exports.NotFoundError = NotFoundError;
module.exports.ValidationError = ValidationError;
module.exports.RateLimitError = RateLimitError;
module.exports.AUDIO_FORMATS = AUDIO_FORMATS;
module.exports.MODELS = MODELS;
module.exports.LANGUAGES = LANGUAGES;
module.exports.VOICE_VISIBILITY = VOICE_VISIBILITY;
module.exports.VOICE_STATUS = VOICE_STATUS;
```

### voice-ai-tts.yaml

```yaml
# ============================================================================
# Voice.ai Text-to-Speech Skill
# ============================================================================
# A comprehensive skill for Voice.ai's TTS API with speech generation,
# streaming, and voice management capabilities.
#
# Version: 1.1.5
# Author: Nick Gill (https://github.com/gizmoGremlin)
# License: MIT
# Documentation: https://voice.ai/docs
# ============================================================================

skill:
  name: voice-ai-tts
  display_name: "Voice.ai Text-to-Speech"
  description: |
    High-quality voice synthesis with streaming audio generation,
    multilingual support (11 languages), and flexible audio formats using the
    Voice.ai Developer API. Features include real-time streaming, WebSocket
    support for low-latency applications, and comprehensive voice management.
  version: "1.1.5"
  author: "Nick Gill (https://github.com/gizmoGremlin)"
  icon: "🎙️"
  category: "audio"
  tags:
    - text-to-speech
    - tts
    - audio-generation
    - speech-synthesis
    - ai-voice
    - streaming
    - websocket

# ============================================================================
# Authentication Configuration
# ============================================================================

authentication:
  type: bearer
  header: Authorization
  prefix: "Bearer "
  description: |
    Voice.ai uses Bearer token authentication. Get your API key from
    https://voice.ai/dashboard and pass it as: Authorization: Bearer <your-api-key>
  environment_variable: VOICE_AI_API_KEY
  required: true

# ============================================================================
# API Configuration
# ============================================================================

api:
  base_url: "https://dev.voice.ai" # Official Voice.ai production API endpoint
  version: "v1"
  content_type: "application/json"
  timeout: 60000
  rate_limit:
    requests_per_minute: 60
    description: "Rate limits vary by plan. Check your dashboard for details."

# ============================================================================
# Available Models
# ============================================================================

models:
  - id: "voiceai-tts-v1-latest"
    name: "Voice.ai TTS v1 (Latest)"
    description: "Latest English TTS model with highest quality"
    languages: ["en"]
    
  - id: "voiceai-tts-v1-2025-12-19"
    name: "Voice.ai TTS v1 (2025-12-19)"
    description: "Stable English TTS model snapshot"
    languages: ["en"]
    
  - id: "voiceai-tts-multilingual-v1-latest"
    name: "Voice.ai Multilingual v1 (Latest)"
    description: "Latest multilingual TTS model"
    languages: ["en", "es", "fr", "de", "it", "pt", "pl", "ru", "nl", "sv", "ca"]
    
  - id: "voiceai-tts-multilingual-v1-2025-01-14"
    name: "Voice.ai Multilingual v1 (2025-01-14)"
    description: "Stable multilingual TTS model snapshot"
    languages: ["en", "es", "fr", "de", "it", "pt", "pl", "ru", "nl", "sv", "ca"]

# ============================================================================
# Popular Voices
# ============================================================================

voices:
  - id: "d1bf0f33-8e0e-4fbf-acf8-45c3c6262513"
    name: "Ellie"
    gender: female
    style: "Youthful, vibrant fashion vlogger"
    
  - id: "f9e6a5eb-a7fd-4525-9e92-75125249c933"
    name: "Oliver"
    gender: male
    style: "Friendly British, conversational"
    
  - id: "4388040c-8812-42f4-a264-f457a6b2b5b9"
    name: "Lilith"
    gender: female
    style: "Soft, feminine"
    
  - id: "dbb271df-db25-4225-abb0-5200ba1426bc"
    name: "Smooth Calm Voice"
    gender: male
    style: "Deep, smooth narrator"
    
  - id: "72d2a864-b236-402e-a166-a838ccc2c273"
    name: "Shadow"
    gender: male
    style: "Deep, distinctive narrator"
    
  - id: "559d3b72-3e79-4f11-9b62-9ec702a6c057"
    name: "Sakura"
    gender: female
    style: "Anime-inspired character"
    
  - id: "ed751d4d-e633-4bb0-8f5e-b5c8ddb04402"
    name: "Zenith"
    gender: male
    style: "Deep, dramatic baritone"
    
  - id: "a931a6af-fb01-42f0-a8c0-bd14bc302bb1"
    name: "Flora"
    gender: female
    style: "High pitch, cheerful"
    
  - id: "bd35e4e6-6283-46b9-86b6-7cfa3dd409b9"
    name: "Commander"
    gender: male
    style: "Deep heroic, commanding"

# ============================================================================
# Audio Formats
# ============================================================================

audio_formats:
  basic:
    - mp3: "MP3 at 32kHz (default)"
    - wav: "WAV at 32kHz"
    - pcm: "Raw PCM 16-bit signed little-endian at 32kHz"
  
  mp3_variants:
    - mp3_22050_32: "MP3 22.05kHz, 32kbps"
    - mp3_24000_48: "MP3 24kHz, 48kbps"
    - mp3_44100_32: "MP3 44.1kHz, 32kbps"
    - mp3_44100_64: "MP3 44.1kHz, 64kbps"
    - mp3_44100_96: "MP3 44.1kHz, 96kbps"
    - mp3_44100_128: "MP3 44.1kHz, 128kbps"
    - mp3_44100_192: "MP3 44.1kHz, 192kbps"
  
  opus_variants:
    - opus_48000_32: "Opus 48kHz, 32kbps"
    - opus_48000_64: "Opus 48kHz, 64kbps"
    - opus_48000_96: "Opus 48kHz, 96kbps"
    - opus_48000_128: "Opus 48kHz, 128kbps"
    - opus_48000_192: "Opus 48kHz, 192kbps"
  
  pcm_variants:
    - pcm_8000: "PCM 8kHz"
    - pcm_16000: "PCM 16kHz"
    - pcm_22050: "PCM 22.05kHz"
    - pcm_24000: "PCM 24kHz"
    - pcm_32000: "PCM 32kHz"
    - pcm_44100: "PCM 44.1kHz"
    - pcm_48000: "PCM 48kHz"
  
  wav_variants:
    - wav_16000: "WAV 16kHz"
    - wav_22050: "WAV 22.05kHz"
    - wav_24000: "WAV 24kHz"
  
  telephony:
    - alaw_8000: "A-law 8kHz (telephony)"
    - ulaw_8000: "μ-law 8kHz (telephony)"

# ============================================================================
# Tools / Actions
# ============================================================================

tools:

  # --------------------------------------------------------------------------
  # List Voices
  # --------------------------------------------------------------------------
  - name: list_voices
    display_name: "List Voices"
    description: |
      Retrieve a list of available voices including public voices and your
      private voices. Returns voice metadata including ID, name, language,
      and visibility status.
    method: GET
    endpoint: "/api/v1/tts/voices"
    parameters:
      - name: limit
        type: integer
        required: false
        default: 10
        description: "Maximum number of voices to return (default: 10)"
      - name: offset
        type: integer
        required: false
        default: 0
        description: "Offset for pagination"
      - name: visibility
        type: string
        required: false
        enum: ["PUBLIC", "PRIVATE"]
        description: "Filter by voice visibility"
    response:
      type: object
      properties:
        voices:
          type: array
          items:
            type: object
            properties:
              voice_id:
                type: string
                description: "Unique voice identifier"
              name:
                type: string
                description: "Voice name"
              language:
                type: string
                description: "Voice language (ISO 639-1)"
              visibility:
                type: string
                enum: ["PUBLIC", "PRIVATE"]
              status:
                type: string
                enum: ["PENDING", "PROCESSING", "AVAILABLE", "FAILED"]
    example:
      request:
        method: GET
        url: "https://dev.voice.ai/api/v1/tts/voices?limit=10"
        headers:
          Authorization: "Bearer YOUR_API_KEY"
      response:
        voices:
          - voice_id: "abc123"
            name: "Sarah"
            language: "en"
            visibility: "PUBLIC"
            status: "AVAILABLE"

  # --------------------------------------------------------------------------
  # Get Voice
  # --------------------------------------------------------------------------
  - name: get_voice
    display_name: "Get Voice Details"
    description: |
      Retrieve detailed information about a specific voice by its ID.
    method: GET
    endpoint: "/api/v1/tts/voice/{voice_id}"
    parameters:
      - name: voice_id
        type: string
        required: true
        in: path
        description: "The unique voice identifier"
    response:
      type: object
      properties:
        voice_id:
          type: string
        name:
          type: string
        language:
          type: string
        visibility:
          type: string
        status:
          type: string
        created_at:
          type: string
          format: datetime
    example:
      request:
        method: GET
        url: "https://dev.voice.ai/api/v1/tts/voice/abc123"
      response:
        voice_id: "abc123"
        name: "Sarah"
        language: "en"
        visibility: "PUBLIC"
        status: "AVAILABLE"

  # --------------------------------------------------------------------------
  # Generate Speech
  # --------------------------------------------------------------------------
  - name: generate_speech
    display_name: "Generate Speech"
    description: |
      Generate speech from text. Returns complete audio file after generation
      is complete. For real-time streaming, use the speech_stream endpoint instead.
    method: POST
    endpoint: "/api/v1/tts/speech"
    parameters:
      - name: text
        type: string
        required: true
        description: "The text to convert to speech"
        max_length: 5000
      - name: voice_id
        type: string
        required: false
        description: "Voice ID to use. Omit to use the default built-in voice."
      - name: audio_format
        type: string
        required: false
        default: "mp3"
        enum: ["mp3", "wav", "pcm", "alaw_8000", "ulaw_8000", "mp3_44100_128", "opus_48000_64"]
        description: "Output audio format (32kHz sample rate for basic formats)"
      - name: temperature
        type: number
        required: false
        default: 1.0
        minimum: 0.0
        maximum: 2.0
        description: "Sampling temperature for variation (0.0-2.0)"
      - name: top_p
        type: number
        required: false
        default: 0.8
        minimum: 0.0
        maximum: 1.0
        description: "Nucleus sampling parameter (0.0-1.0)"
      - name: model
        type: string
        required: false
        enum: ["voiceai-tts-v1-latest", "voiceai-tts-multilingual-v1-latest"]
        description: "TTS model. Auto-selected based on language if not specified."
      - name: language
        type: string
        required: false
        default: "en"
        enum: ["en", "es", "fr", "de", "it", "pt", "pl", "ru", "nl", "sv", "ca"]
        description: "Language code (ISO 639-1)"
    response:
      type: binary
      content_type: "audio/mpeg"
      description: "Audio file in the requested format"
    example:
      request:
        method: POST
        url: "https://dev.voice.ai/api/v1/tts/speech"
        headers:
          Authorization: "Bearer YOUR_API_KEY"
          Content-Type: "application/json"
        body:
          text: "Hello, this is a test of Voice.ai text to speech."
          voice_id: "abc123"
          audio_format: "mp3"
          language: "en"

  # --------------------------------------------------------------------------
  # Speech Stream
  # --------------------------------------------------------------------------
  - name: speech_stream
    display_name: "Speech Stream"
    description: |
      Generate speech from text with HTTP chunked streaming. Returns audio
      chunks as they are generated for low-latency playback. Ideal for
      real-time applications.
    method: POST
    endpoint: "/api/v1/tts/speech/stream"
    streaming: true
    parameters:
      - name: text
        type: string
        required: true
        description: "The text to convert to speech"
      - name: voice_id
        type: string
        required: false
        description: "Voice ID to use. Omit for default voice."
      - name: audio_format
        type: string
        required: false
        default: "mp3"
        description: "Output audio format"
      - name: temperature
        type: number
        required: false
        default: 1.0
        minimum: 0.0
        maximum: 2.0
      - name: top_p
        type: number
        required: false
        default: 0.8
      - name: model
        type: string
        required: false
      - name: language
        type: string
        required: false
        default: "en"
    response:
      type: stream
      content_type: ["audio/mpeg", "audio/wav", "audio/pcm"]
      description: "Chunked audio stream via HTTP chunked transfer encoding"
    example:
      request:
        method: POST
        url: "https://dev.voice.ai/api/v1/tts/speech/stream"
        headers:
          Authorization: "Bearer YOUR_API_KEY"
          Content-Type: "application/json"
        body:
          text: "Streaming audio is great for real-time applications."
          audio_format: "mp3"

  # --------------------------------------------------------------------------
  # Update Voice
  # --------------------------------------------------------------------------
  - name: update_voice
    display_name: "Update Voice"
    description: |
      Update voice metadata such as name and visibility. Owner-only operation.
    method: PATCH
    endpoint: "/api/v1/tts/voice/{voice_id}"
    parameters:
      - name: voice_id
        type: string
        required: true
        in: path
        description: "The voice ID to update"
      - name: name
        type: string
        required: false
        description: "New name for the voice"
      - name: voice_visibility
        type: string
        required: false
        enum: ["PUBLIC", "PRIVATE"]
        description: "New visibility setting"
    response:
      type: object
      properties:
        voice_id:
          type: string
        name:
          type: string
        visibility:
          type: string
        updated_at:
          type: string
    example:
      request:
        method: PATCH
        url: "https://dev.voice.ai/api/v1/tts/voice/abc123"
        body:
          name: "Updated Voice Name"
          voice_visibility: "PRIVATE"

  # --------------------------------------------------------------------------
  # Delete Voice
  # --------------------------------------------------------------------------
  - name: delete_voice
    display_name: "Delete Voice"
    description: |
      Delete a voice. This is a permanent action and cannot be undone.
      Owner-only operation.
    method: DELETE
    endpoint: "/api/v1/tts/voice/{voice_id}"
    parameters:
      - name: voice_id
        type: string
        required: true
        in: path
        description: "The voice ID to delete"
    response:
      type: object
      properties:
        success:
          type: boolean
        message:
          type: string
    example:
      request:
        method: DELETE
        url: "https://dev.voice.ai/api/v1/tts/voice/abc123"
      response:
        success: true
        message: "Voice deleted successfully"

  # --------------------------------------------------------------------------
  # Single Context WebSocket
  # --------------------------------------------------------------------------
  - name: websocket_single_context
    display_name: "WebSocket (Single Context)"
    description: |
      Real-time bidirectional streaming via WebSocket for single conversation
      context. Ideal for interactive applications requiring ultra-low latency.
      Send text chunks and receive audio chunks in real-time.
    method: WEBSOCKET
    endpoint: "/api/v1/tts/ws"
    parameters:
      - name: voice_id
        type: string
        required: false
        description: "Voice ID to use"
      - name: audio_format
        type: string
        required: false
        default: "pcm_16000"
        description: "Audio format for streaming"
      - name: model
        type: string
        required: false
    messages:
      send:
        type: object
        properties:
          text:
            type: string
            description: "Text chunk to synthesize"
          flush:
            type: boolean
            description: "Force flush buffered audio"
          end:
            type: boolean
            description: "Signal end of stream"
      receive:
        type: binary
        description: "Audio data chunks"
    example:
      url: "wss://dev.voice.ai/api/v1/tts/ws?voice_id=abc123&audio_format=pcm_16000"
      send: '{"text": "Hello, how are you today?"}'
      receive: "<binary audio data>"

  # --------------------------------------------------------------------------
  # Multi Context WebSocket
  # --------------------------------------------------------------------------
  - name: websocket_multi_context
    display_name: "WebSocket (Multi Context)"
    description: |
      Real-time bidirectional streaming via WebSocket with support for multiple
      conversation contexts. Allows switching between different voice contexts
      within a single connection for complex applications.
    method: WEBSOCKET
    endpoint: "/api/v1/tts/ws/multi"
    parameters:
      - name: audio_format
        type: string
        required: false
        default: "pcm_16000"
    messages:
      send:
        type: object
        properties:
          context_id:
            type: string
            description: "Context identifier for multiplexing"
          voice_id:
            type: string
            description: "Voice ID for this context"
          text:
            type: string
            description: "Text chunk to synthesize"
          flush:
            type: boolean
          end:
            type: boolean
      receive:
        type: object
        properties:
          context_id:
            type: string
          audio:
            type: binary
            description: "Audio data for the context"
    example:
      url: "wss://dev.voice.ai/api/v1/tts/ws/multi?audio_format=pcm_16000"
      send: '{"context_id": "conv1", "voice_id": "abc123", "text": "Hello!"}'

# ============================================================================
# Error Codes
# ============================================================================

errors:
  - code: 401
    name: "Unauthorized"
    description: "Invalid or missing API key"
    
  - code: 402
    name: "Payment Required"
    description: "Insufficient credits or voice slot limit reached"
    
  - code: 403
    name: "Forbidden"
    description: "Insufficient permissions for the requested operation"
    
  - code: 404
    name: "Not Found"
    description: "Voice ID does not exist or is not accessible"
    
  - code: 422
    name: "Validation Error"
    description: "Invalid request parameters"
    
  - code: 429
    name: "Rate Limited"
    description: "Too many requests. Please slow down."
    
  - code: 500
    name: "Internal Server Error"
    description: "Server error. Please try again later."

# ============================================================================
# Code Examples
# ============================================================================

examples:
  python:
    list_voices: |
      import requests

      API_KEY = "your_api_key_here"
      
      response = requests.get(
          "https://dev.voice.ai/api/v1/tts/voices",
          headers={"Authorization": f"Bearer {API_KEY}"},
          params={"limit": 10}
      )
      
      voices = response.json()["voices"]
      for voice in voices:
          print(f"{voice['name']} ({voice['voice_id']})")

    generate_speech: |
      import requests

      API_KEY = "your_api_key_here"
      
      response = requests.post(
          "https://dev.voice.ai/api/v1/tts/speech",
          headers={
              "Authorization": f"Bearer {API_KEY}",
              "Content-Type": "application/json"
          },
          json={
              "text": "Hello, this is Voice.ai text to speech!",
              "voice_id": "your_voice_id",  # optional
              "audio_format": "mp3"
          }
      )
      
      with open("output.mp3", "wb") as f:
          f.write(response.content)

    stream_speech: |
      import requests

      API_KEY = "your_api_key_here"
      
      response = requests.post(
          "https://dev.voice.ai/api/v1/tts/speech/stream",
          headers={
              "Authorization": f"Bearer {API_KEY}",
              "Content-Type": "application/json"
          },
          json={
              "text": "Streaming audio for real-time playback.",
              "audio_format": "mp3"
          },
          stream=True
      )
      
      with open("stream_output.mp3", "wb") as f:
          for chunk in response.iter_content(chunk_size=1024):
              f.write(chunk)

  curl:
    list_voices: |
      curl -X GET "https://dev.voice.ai/api/v1/tts/voices?limit=10" \
        -H "Authorization: Bearer YOUR_API_KEY"

    generate_speech: |
      curl -X POST "https://dev.voice.ai/api/v1/tts/speech" \
        -H "Authorization: Bearer YOUR_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{"text": "Hello world!", "audio_format": "mp3"}' \
        --output speech.mp3

  typescript:
    generate_speech: |
      const response = await fetch("https://dev.voice.ai/api/v1/tts/speech", {
        method: "POST",
        headers: {
          "Authorization": `Bearer ${API_KEY}`,
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          text: "Hello from TypeScript!",
          audio_format: "mp3"
        })
      });
      
      const audioBlob = await response.blob();
      const audioUrl = URL.createObjectURL(audioBlob);
      
      // Play the audio
      const audio = new Audio(audioUrl);
      audio.play();

# ============================================================================
# Changelog
# ============================================================================

changelog:
  - version: "1.1.5"
    date: "2026-02-16"
    changes:
      - "Declare runtime requirements via clawdbot metadata (Env/Primary env)"
  - version: "1.1.4"
    date: "2026-02-16"
    changes:
      - "Declare primary env var in metadata for scanners"
  - version: "1.1.3"
    date: "2026-02-16"
    changes:
      - "Remove voice-sample upload tool entry to reduce privacy risk"
  - version: "1.1.2"
    date: "2026-02-16"
    changes:
      - "Add SECURITY.md and LICENSE.md for provenance"
      - "Restrict SDK to https only (remove http transport)"
  - version: "1.1.1"
    date: "2026-02-16"
    changes:
      - "Packaging metadata improvements for ClawHub import"
  - version: "1.1.0"
    date: "2026-02-16"
    changes:
      - "Documented production API endpoint"
      - "Renamed voice personas for IP-safe labeling"
      - "Metadata alignment for required credentials"
  - version: "1.0.0"
    date: "2026-01-30"
    changes:
      - "Initial release"
      - "Support for all TTS endpoints"
      - "HTTP and WebSocket streaming"
      - "Multilingual support (11 languages)"
      - "Comprehensive audio format options"
```

### voices.json

```json
{
  "version": "1.1.5",
  "default_voice": "ellie",
  "model": "voiceai-tts-v1-latest",
  "multilingual_model": "voiceai-tts-multilingual-v1-latest",
  "supported_languages": [
    "en",
    "es",
    "fr",
    "de",
    "it",
    "pt",
    "pl",
    "ru",
    "nl",
    "sv",
    "ca"
  ],
  "voices": {
    "ellie": {
      "voice_id": "d1bf0f33-8e0e-4fbf-acf8-45c3c6262513",
      "name": "Ellie",
      "gender": "female",
      "persona": "youthful",
      "best_for": "Vlogs, social content"
    },
    "oliver": {
      "voice_id": "f9e6a5eb-a7fd-4525-9e92-75125249c933",
      "name": "Oliver",
      "gender": "male",
      "persona": "british",
      "best_for": "Narration, tutorials"
    },
    "lilith": {
      "voice_id": "4388040c-8812-42f4-a264-f457a6b2b5b9",
      "name": "Lilith",
      "gender": "female",
      "persona": "soft",
      "best_for": "ASMR, calm content"
    },
    "smooth": {
      "voice_id": "dbb271df-db25-4225-abb0-5200ba1426bc",
      "name": "Smooth",
      "gender": "male",
      "persona": "deep",
      "best_for": "Documentaries, audiobooks"
    },
    "shadow": {
      "voice_id": "72d2a864-b236-402e-a166-a838ccc2c273",
      "name": "Shadow",
      "gender": "male",
      "persona": "distinctive",
      "best_for": "Gaming, entertainment"
    },
    "sakura": {
      "voice_id": "559d3b72-3e79-4f11-9b62-9ec702a6c057",
      "name": "Sakura",
      "gender": "female",
      "persona": "anime",
      "best_for": "Character voices"
    },
    "zenith": {
      "voice_id": "ed751d4d-e633-4bb0-8f5e-b5c8ddb04402",
      "name": "Zenith",
      "gender": "male",
      "persona": "deep",
      "best_for": "Gaming, dramatic content"
    },
    "flora": {
      "voice_id": "a931a6af-fb01-42f0-a8c0-bd14bc302bb1",
      "name": "Flora",
      "gender": "female",
      "persona": "cheerful",
      "best_for": "Kids content, upbeat"
    },
    "commander": {
      "voice_id": "bd35e4e6-6283-46b9-86b6-7cfa3dd409b9",
      "name": "Commander",
      "gender": "male",
      "persona": "heroic",
      "best_for": "Gaming, action content"
    }
  }
}
```

