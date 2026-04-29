---
name: macos-local-voice
description: "Local STT and TTS on macOS using native Apple capabilities. Speech-to-text via yap (Apple Speech.framework), text-to-speech via say + ffmpeg. Fully offline, no API keys required. Includes voice quality detection and smart voice selection."
metadata: { "openclaw": { "emoji": "🎙️", "requires": { "bins": ["yap", "say", "osascript"], "os": ["darwin"] } } }
---

# macOS Local Voice

Fully local speech-to-text (STT) and text-to-speech (TTS) on macOS. No API keys, no network, no cloud. All processing happens on-device.

## Requirements

- macOS (Apple Silicon recommended, Intel works too)
- `yap` CLI in PATH — install via `brew install finnvoor/tools/yap`
- `ffmpeg` in PATH (optional, needed for ogg/opus output) — `brew install ffmpeg`
- `say` and `osascript` are macOS built-in

## Speech-to-Text (STT)

Transcribe an audio file to text using Apple's on-device speech recognition.

```bash
node {baseDir}/scripts/stt.mjs <audio_file> [locale]
```

- `audio_file`: path to audio (ogg, m4a, mp3, wav, etc.)
- `locale`: optional, e.g. `zh_CN`, `en_US`, `ja_JP`. If omitted, uses system default.
- Outputs transcribed text to stdout.

### Supported STT locales

Use `node {baseDir}/scripts/stt.mjs --locales` to list all supported locales.

Key locales: `en_US`, `en_GB`, `zh_CN`, `zh_TW`, `zh_HK`, `ja_JP`, `ko_KR`, `fr_FR`, `de_DE`, `es_ES`, `pt_BR`, `ru_RU`, `vi_VN`, `th_TH`.

### Language detection tips

- If the user's recent messages are in Chinese → use `zh_CN`
- If in English → use `en_US`
- If mixed or unclear → try without locale (system default)

## Text-to-Speech (TTS)

Convert text to an audio file using macOS native TTS.

```bash
node {baseDir}/scripts/tts.mjs "<text>" [voice_name] [output_path]
```

- `text`: the text to speak
- `voice_name`: optional, e.g. `Yue (Premium)`, `Tingting`, `Ava (Premium)`. If omitted, auto-selects the best available voice based on text language.
- `output_path`: optional, defaults to a timestamped file in `~/.openclaw/media/outbound/`
- Outputs the generated audio file path to stdout.
- If `ffmpeg` is available, output is ogg/opus (ideal for messaging platforms). Otherwise aiff.

### Sending as voice note

After generating the audio file, send it using the `message` tool:

```
message action=send media=<path_from_tts.sh> asVoice=true
```

## Voice Management

List available voices, check readiness, or find the best voice for a language:

```bash
node {baseDir}/scripts/voices.mjs list [locale]     # List voices, optionally filter by locale
node {baseDir}/scripts/voices.mjs check "<name>"     # Check if a specific voice is downloaded and ready
node {baseDir}/scripts/voices.mjs best <locale>       # Get the highest quality voice for a locale
```

### Quality levels

- 1 = compact (low quality, always available)
- 2 = enhanced (mid quality, may need download)
- 3 = premium (highest quality, needs download from System Settings)

### If a voice is not available

Tell the user: "Voice X is not downloaded. Go to **System Settings → Accessibility → Spoken Content → System Voice → Manage Voices** to download it."

## Notes

- The `say` command silently falls back to a default voice if the requested voice is not available (exit code 0, no error). **Always** use `voices.mjs check` before calling `tts.mjs` with a specific voice name.
- Premium voices (e.g. `Yue (Premium)`, `Ava (Premium)`) sound significantly better but must be manually downloaded by the user.
- Siri voices are not accessible via the speech synthesis API.

## [Additional Markdown]

### README.md

# macos-local-voice

An [OpenClaw](https://openclaw.ai) skill for fully local speech-to-text and text-to-speech on macOS.

- **STT**: [yap](https://github.com/finnvoor/yap) — Apple on-device speech recognition (Speech.framework)
- **TTS**: `say` — macOS built-in text-to-speech
- **Voice detection**: `osascript` + AVFoundation — checks which voices are downloaded and their quality

**No API keys. No network. No cloud. Everything runs on your Mac.**

## Install

### Prerequisites

```bash
brew install finnvoor/tools/yap   # STT
brew install ffmpeg                # audio format conversion (optional but recommended)
```

### As an OpenClaw skill

```bash
# Option 1: via ClawHub (when published)
clawhub install macos-local-voice

# Option 2: manual
git clone https://github.com/strrl/openclaw-skill-macos-local-voice.git \
  ~/.openclaw/workspace/skills/macos-local-voice
```

## Usage

See [SKILL.md](./SKILL.md) for full agent instructions.

### Quick CLI test

```bash
# Transcribe audio
bash scripts/stt.sh recording.ogg zh_CN

# Text to speech (auto-selects best voice)
bash scripts/tts.sh "你好世界"

# List available Chinese voices
bash scripts/voices.sh list zh-CN

# Check if a specific voice is ready
bash scripts/voices.sh check "Yue (Premium)"

# Get best voice for a language
bash scripts/voices.sh best zh-CN
```

## Voice Quality

macOS voices come in three quality tiers:

| Quality | Level | Notes |
|---------|-------|-------|
| compact | 1 | Always available, low quality |
| enhanced | 2 | May need download |
| premium | 3 | Best quality, needs manual download |

To download premium voices: **System Settings → Accessibility → Spoken Content → System Voice → Manage Voices**

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "strrl",
  "slug": "macos-local-voice",
  "displayName": "macOS Local Voice",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770847622026,
    "commit": "https://github.com/openclaw/skills/commit/5c42959d9689a00cafa129f63d71b2b56f61d992"
  },
  "history": []
}
```

### scripts/stt.mjs

```
#!/usr/bin/env node

// Speech-to-Text using yap (Apple on-device speech recognition).
// Usage:
//   node stt.mjs <audio_file> [locale]
//   node stt.mjs --locales

import { execFileSync } from "node:child_process";
import { existsSync } from "node:fs";

const args = process.argv.slice(2);

function die(msg, code = 1) {
  process.stderr.write(`ERROR: ${msg}\n`);
  process.exit(code);
}

function which(cmd) {
  try {
    execFileSync("which", [cmd], { stdio: ["pipe", "pipe", "pipe"] });
    return true;
  } catch {
    return false;
  }
}

if (!which("yap")) {
  die("yap not found. Install via: brew install finnvoor/tools/yap", 3);
}

// --locales mode
if (args[0] === "--locales") {
  try {
    const out = execFileSync("yap", ["transcribe", "--locale", "INVALID", "/dev/null"], {
      encoding: "utf-8",
      stdio: ["pipe", "pipe", "pipe"],
    }).toString();
    const locales = [...out.matchAll(/"([a-z]{2}_[A-Z]{2})"/g)]
      .map((m) => m[1])
      .sort();
    console.log(locales.join("\n"));
  } catch (e) {
    const combined = (e.stdout || "") + (e.stderr || "");
    const locales = [...combined.matchAll(/"([a-z]{2}_[A-Z]{2})"/g)]
      .map((m) => m[1])
      .sort();
    if (locales.length) {
      console.log(locales.join("\n"));
    } else {
      die("could not retrieve locale list from yap");
    }
  }
  process.exit(0);
}

const audioPath = args[0];
let locale = args[1] || "";

if (!audioPath) {
  die("audio file path required\nUsage: node stt.mjs <audio_file> [locale]", 2);
}
if (!existsSync(audioPath)) {
  die(`file not found: ${audioPath}`, 2);
}

// Normalize locale: accept both zh-CN and zh_CN
if (locale) locale = locale.replace("-", "_");

const yapArgs = ["transcribe"];
if (locale) yapArgs.push("--locale", locale);
yapArgs.push("-m", "200", audioPath);

try {
  const result = execFileSync("yap", yapArgs, { encoding: "utf-8", stdio: ["pipe", "pipe", "pipe"] }).trim();
  if (!result) die("transcription returned empty result", 4);
  console.log(result);
} catch (e) {
  const msg = ((e.stderr || "") + (e.stdout || "")).trim();
  die(`yap transcription failed: ${msg}`, 4);
}
```

### scripts/tts.mjs

```
#!/usr/bin/env node

// Text-to-Speech using macOS native `say` command.
// Usage:
//   node tts.mjs "<text>" [voice_name] [output_path]
//
// Auto-detects language and picks best voice if voice_name is omitted.
// Outputs the final audio file path to stdout.

import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, statSync, unlinkSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const [text, voiceArg, outputArg] = process.argv.slice(2);

function die(msg, code = 1) {
  process.stderr.write(`ERROR: ${msg}\n`);
  process.exit(code);
}

function which(cmd) {
  try {
    execFileSync("which", [cmd], { stdio: ["pipe", "pipe", "pipe"] });
    return true;
  } catch {
    return false;
  }
}

if (!text) die('text required\nUsage: node tts.mjs "<text>" [voice_name] [output_path]', 2);
if (!which("say")) die("say not found (not on macOS?)", 3);

// Detect language from text
function detectLocale(t) {
  let cjk = 0;
  for (const ch of t) {
    const cp = ch.codePointAt(0);
    if ((cp >= 0x4e00 && cp <= 0x9fff) || (cp >= 0x3400 && cp <= 0x4dbf)) cjk++;
  }
  const total = t.trim().length;
  if (total === 0) return "en-US";
  return cjk / total > 0.3 ? "zh-CN" : "en-US";
}

// Resolve voice
let voice = voiceArg || "";

if (!voice) {
  const locale = detectLocale(text);
  try {
    voice = execFileSync("node", [join(__dirname, "voices.mjs"), "best", locale], {
      encoding: "utf-8",
      stdio: ["pipe", "pipe", "pipe"],
    }).trim();
  } catch {
    process.stderr.write("WARNING: could not auto-select voice, using system default\n");
    voice = "";
  }
}

// Validate voice
if (voice) {
  try {
    execFileSync("node", [join(__dirname, "voices.mjs"), "check", voice], {
      encoding: "utf-8",
      stdio: ["pipe", "pipe", "pipe"],
    });
  } catch {
    die(
      `Voice '${voice}' is not available.\nGo to System Settings → Accessibility → Spoken Content → System Voice → Manage Voices to download it.`,
      5,
    );
  }
}

// Prepare output path
const outDir = join(process.env.HOME, ".openclaw", "media", "outbound");
mkdirSync(outDir, { recursive: true });

const basePath = outputArg || join(outDir, `tts-${Date.now()}`);
const aiffPath = `${basePath}.aiff`;

// Generate speech
const sayArgs = [];
if (voice) sayArgs.push("-v", voice);
sayArgs.push("-o", aiffPath, text);

try {
  execFileSync("say", sayArgs, { stdio: ["pipe", "pipe", "pipe"] });
} catch (e) {
  die(`say failed: ${((e.stderr || "") + (e.stdout || "")).trim()}`, 6);
}

if (!existsSync(aiffPath) || statSync(aiffPath).size === 0) {
  die("say produced empty output", 6);
}

// Convert to ogg/opus if ffmpeg available
if (which("ffmpeg")) {
  const oggPath = `${basePath}.ogg`;
  try {
    execFileSync(
      "ffmpeg",
      ["-hide_banner", "-loglevel", "error", "-y", "-i", aiffPath, "-c:a", "libopus", "-b:a", "48k", "-vbr", "on", "-compression_level", "10", oggPath],
      { stdio: ["pipe", "pipe", "pipe"] },
    );
    unlinkSync(aiffPath);
    console.log(oggPath);
  } catch {
    // ffmpeg failed, keep aiff
    console.log(aiffPath);
  }
} else {
  console.log(aiffPath);
}
```

### scripts/voices.mjs

```
#!/usr/bin/env node

// Voice management using macOS AVFoundation via osascript (JXA).
// Usage:
//   node voices.mjs list [locale]       — list available voices
//   node voices.mjs check "<name>"      — check if a voice is ready
//   node voices.mjs best <locale>       — print the best quality voice name

import { execFileSync } from "node:child_process";

const [action = "list", arg = ""] = process.argv.slice(2);

function die(msg, code = 1) {
  process.stderr.write(`ERROR: ${msg}\n`);
  process.exit(code);
}

const QUALITY_LABELS = { 1: "compact", 2: "enhanced", 3: "premium" };

function getVoices() {
  const jxa = `
ObjC.import("AVFoundation");
var voices = $.AVSpeechSynthesisVoice.speechVoices;
var result = [];
for (var i = 0; i < voices.count; i++) {
  var v = voices.objectAtIndex(i);
  result.push({
    name: ObjC.unwrap(v.name),
    language: ObjC.unwrap(v.language),
    quality: parseInt(v.quality),
    identifier: ObjC.unwrap(v.identifier)
  });
}
JSON.stringify(result);
`;
  const out = execFileSync("osascript", ["-l", "JavaScript", "-e", jxa], {
    encoding: "utf-8",
    stdio: ["pipe", "pipe", "pipe"],
  }).trim();
  return JSON.parse(out);
}

function formatVoice(v) {
  const q = QUALITY_LABELS[v.quality] || "unknown";
  return `${v.name}  ${v.language}  quality=${q}(${v.quality})  id=${v.identifier}`;
}

switch (action) {
  case "list": {
    const voices = getVoices();
    const locale = arg.replace("_", "-").toLowerCase();
    const filtered = locale
      ? voices.filter((v) => v.language.toLowerCase().startsWith(locale))
      : voices;
    filtered
      .sort((a, b) => {
        if (locale) return b.quality - a.quality || a.name.localeCompare(b.name);
        return a.language.localeCompare(b.language) || b.quality - a.quality || a.name.localeCompare(b.name);
      })
      .forEach((v) => console.log(formatVoice(v)));
    break;
  }

  case "check": {
    if (!arg) die('voice name required\nUsage: node voices.mjs check "Voice Name"', 2);
    const voices = getVoices();
    const found = voices.find((v) => v.name.toLowerCase() === arg.toLowerCase());
    if (found) {
      console.log(`READY: ${formatVoice(found)}`);
    } else {
      console.log(`NOT READY: Voice '${arg}' is not downloaded or does not exist.`);
      console.log("Go to System Settings → Accessibility → Spoken Content → System Voice → Manage Voices to download it.");
      process.exit(1);
    }
    break;
  }

  case "best": {
    if (!arg) die("locale required (e.g. zh-CN, en-US)", 2);
    const locale = arg.replace("_", "-").toLowerCase();
    const voices = getVoices();
    let candidates = voices.filter((v) => v.language.toLowerCase().startsWith(locale));
    if (!candidates.length) {
      const lang = locale.split("-")[0];
      candidates = voices.filter((v) => v.language.toLowerCase().startsWith(lang));
    }
    if (!candidates.length) die(`No voice available for locale ${arg}`);
    const best = candidates.reduce((a, b) => (b.quality > a.quality ? b : a));
    console.log(best.name);
    break;
  }

  default:
    die("Usage: node voices.mjs <list|check|best> [arg]", 2);
}
```

