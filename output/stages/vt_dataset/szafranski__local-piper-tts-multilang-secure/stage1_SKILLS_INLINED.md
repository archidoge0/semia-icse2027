---
name: local-piper-tts-multilang-secure
description: Local offline text-to-speech via Piper TTS. Self-contained setup, automatic language detection, per-call voice selection. Extensible to any language. Writes output into the OpenClaw workspace.
metadata: {"openclaw":{"emoji":"🔊","requires":{"bins":["ffmpeg","python3"]}}}
---

# local-piper-tts-multilang-secure

## Description
Local (offline) text-to-speech via Piper.

**Purpose:** generate audio files (OGG/Opus by default) from text, fully offline.
**No sending** is performed by the skill — sending is handled by the agent after the file is ready.

## Features
- Fully offline (no API keys)
- Self-contained setup via `setup()` — installs Piper into an isolated venv, no system-wide changes
- Automatic language detection for 20+ languages with English as default
- Per-call voice selection via `voice` parameter
- On-demand voice download via `downloadVoices()` — no models bundled, choose what you need
- Voice removal via `removeVoice()` — clean up voices you no longer want
- Extensible: add any language by installing a Piper `.onnx` model
- Writes outputs into OpenClaw workspace

## First-run flow — full agent procedure

Follow this sequence exactly when the user asks to use TTS for the first time in a setup context.

### Step 1 — check status
```js
const s = await status();
```

### Step 2 — install Piper if needed
If `s.stage` is `not-setup` or `no-piper`:
- Tell the user: *"To use local TTS I need to install piper-tts into the skill's venv (~30 seconds, one-time). OK to proceed?"*
- Wait for confirmation, then call `setup()`.
- If setup returns a step containing "WARNING: espeak-ng not found", relay the warning and install instructions to the user.
- Call `status()` again after setup completes.

### Step 3 — offer voice download if no models present
If `s.stage` is `no-model` (Piper installed but no `.onnx` files):

**3a. Offer English defaults:**
Explain that two English voices are available as defaults (~65 MB each):
- `en_US-ryan-medium` — male, American
- `en_US-amy-medium` — female, American

Ask which they want, or both: *"Which English voice(s) should I download? Ryan (male), Amy (female), or both?"*

**3b. Ask about other languages:**
After the English choice, ask: *"Do you need any other languages? For example German, French, Spanish, Polish, Italian, Portuguese, Russian… Just tell me and I'll check what's available."*

If the user names a language, look up the available models at https://github.com/rhasspy/piper/blob/master/VOICES.md and list the options. Download whatever the user picks using the same `downloadVoices()` call.

**3c. Download everything at once:**
```js
const result = await downloadVoices(['en_US-ryan-medium', 'en_US-amy-medium', /* + any others */]);
// result.downloaded — succeeded
// result.failed     — [{stem, error}] if any failed
```
Each voice requires internet access. Download takes ~1–2 min per voice on a typical connection.

If any downloads fail:
- Check internet connectivity
- Verify the stem exists at https://github.com/rhasspy/piper/blob/master/VOICES.md
- Offer to retry

### Step 4 — play samples so the user can choose
After downloading, generate a short audio sample for each downloaded voice and send it to the user.

For each voice, use a greeting **in the voice's language**:
- English: `"Hello, I'm [name]. How can I help you today?"`
- German: `"Hallo, ich heiße [Name]. Wie kann ich Ihnen helfen?"`
- French: `"Bonjour, je m'appelle [prénom]. Comment puis-je vous aider?"`
- Spanish: `"Hola, me llamo [nombre]. ¿Cómo puedo ayudarte?"`
- Polish: `"Cześć, mam na imię [imię]. Jak mogę Ci pomóc?"`
- Italian: `"Ciao, mi chiamo [nome]. Come posso aiutarti?"`
- Portuguese: `"Olá, meu nome é [nome]. Como posso ajudar?"`
- Russian: `"Привет, меня зовут [имя]. Чем могу помочь?"`
- For other languages: use an equivalent native greeting.

Replace `[name]` with the voice name (e.g. *Ryan*, *Amy*, *Thorsten*).

```js
const sample = await tts({ text: 'Hello, I\'m Ryan. How can I help you today?', voice: 'en_US-ryan-medium' });
// send sample.path to the user as a voice message
```

Send all samples, then ask: *"Which voice do you prefer? Or shall I download a different one?"*

### Step 5 — choose speech speed
After the user picks a voice, ask:
*"How fast should I speak? Normal is 100%. Some options: 125% (faster), 115% (slightly faster), 100% (normal), 80% (slower) — or tell me a percentage."*

Always present speed as a percentage to the user. Never mention `lengthScale` directly.

`lengthScale` is the internal duration multiplier — lower = faster. To convert: `lengthScale = 1 / (speed% / 100)`.
Examples:
- 125% speed → lengthScale 0.8
- 115% speed → lengthScale 0.87
- 100% speed → lengthScale 1.0 (default)
- 80% speed  → lengthScale 1.25

Generate a short sample at the chosen speed so the user can hear the difference:
```js
const sample = await tts({ text: 'This is how I sound at this speed.', voice: 'chosen-voice', lengthScale: 0.8 });
// send sample.path to the user
```

Confirm with the user, then offer to save it permanently:
*"Should I save this as your default speed? It'll be used automatically every session."*

If the user agrees:
```js
await saveConfig({ lengthScale: 0.8 });
```

Once saved, `tts()` reads it from `config.json` in the skill directory automatically — no need to pass `lengthScale` on every call.

### Step 6 — note the preferred voice and speed
Once confirmed, remember both `voice` and `lengthScale` for the session. Pass them to every subsequent `tts()` call unless the user asks to change them.

---

## Before first use — always call status()

**Always call `status()` before the first `tts()` call in a session** to determine what is needed.

| `stage` | Meaning | What to do |
|---|---|---|
| `ready` | Fully installed, at least one voice model present | Proceed with `tts()` |
| `not-setup` | Piper not installed | Ask user for confirmation, then call `setup()` |
| `no-piper` | Venv exists but piper binary missing | Ask user for confirmation, then call `setup()` |
| `no-model` | Piper installed but no voice model downloaded | Follow Steps 3–5 of first-run flow above |

**IMPORTANT: Always ask the user for confirmation before calling `setup()`.**
It installs the `piper-tts` package from PyPI into a venv inside the skill directory.

## Usage
- Input: `text`, optional `format` (`"ogg"` or `"wav"`), optional `voice` (model stem), optional `lengthScale` (speech speed, default `1.0`)
- Output: path to generated file (usually `.ogg`)

## Controlling voice and language

**To list installed voices**, call `listVoices()` — returns stems of all installed `.onnx` models.
Never assume a fixed list; it varies per user and installation.

**Auto-detection (no `voice` param):**
The script detects language from the text using character and script analysis:
- Non-Latin scripts: Cyrillic (Russian, Ukrainian, Bulgarian), Greek, Arabic, Persian, Chinese, Japanese, Korean, Georgian
- Latin-script languages: Vietnamese, Polish, Romanian, Turkish, Czech, Slovak, Hungarian, Portuguese, Spanish, Catalan, German, Finnish, Scandinavian (Swedish, Norwegian, Danish), French, Italian
- Fallback: English keywords → first English model → any installed model

Auto-detection is best-effort. For reliable results with a specific language, always pass the `voice` parameter explicitly.

**Explicit override:** set `PIPER_VOICE_MODEL` env var to a full `.onnx` path (overrides everything).

**When the user requests a specific voice or language:**
1. Call `listVoices()` to see what is installed
2. Pass the matching stem as `voice` to `tts()`, e.g. `voice: "en_US-amy-medium"`
3. If the requested voice is not installed, offer to download it with `downloadVoices([stem])`

**To switch back to auto-detect**, omit the `voice` parameter.

## Downloading additional voices

The user may say things like *"I don't like this voice, use a female one"* or
*"Download a German voice"*. When this happens:
1. Find the model at https://github.com/rhasspy/piper/blob/master/VOICES.md
2. Confirm the stem (e.g. `de_DE-thorsten-medium`) and call `downloadVoices([stem])`
3. Generate a sample and send it to the user
4. Confirm with `listVoices()` — the new voice is immediately usable

## Removing voices

The user may say *"remove that voice"* or *"I don't need the German voice anymore"*. When this happens:
1. Call `listVoices()` to confirm which voices are installed
2. Confirm with the user which voice to remove
3. Call `removeVoice(stem)` — e.g. `removeVoice('de_DE-thorsten-medium')`
4. Returns `{ removed, filesDeleted }` on success
5. If the removed voice was the user's preferred voice, ask them to pick a new one

**Never remove the last remaining voice without warning the user that TTS will stop working.**

## Changing speech speed

The user may say things like *"speak faster"*, *"too slow"*, or *"speed it up"*. When this happens:
1. Ask what speed they want in %, or suggest: 125% (faster), 115%, 100% (normal), 80% (slower)
2. Convert their % to lengthScale: `lengthScale = 1 / (speed% / 100)`
3. Generate a short sample: `await tts({ text: '...', voice: 'current-voice', lengthScale: 0.8 })`
4. Send the sample and confirm
5. Offer to persist: *"Save this as default?"* — if yes, call `saveConfig({ lengthScale: 0.8 })`
6. Use the new `lengthScale` for all subsequent `tts()` calls in the session

## Where files are written
- `OPENCLAW_WORKSPACE/tts/` if `OPENCLAW_WORKSPACE` env var is set
- otherwise: `~/.openclaw/workspace/tts/`

## Dependencies
- `python3` (3.8+) — required for `setup()` to create the venv
- `ffmpeg` — for WAV → OGG/Opus conversion
- `espeak-ng` — system library used by Piper internally; `setup()` checks for it and warns if missing.
  Install: `sudo apt install espeak-ng` (Debian/Ubuntu), `sudo dnf install espeak-ng` (Fedora),
  `brew install espeak` (macOS)
- At least one Piper `.onnx` + `.onnx.json` voice model pair in the skill directory

## Platform support
- Linux x86_64: fully supported
- macOS x86_64 / arm64: fully supported
- Linux ARM: may require building piper-tts from source
- Windows: not supported

## Remove
```bash
rm -rf ~/.openclaw/skills/local-piper-tts-multilang-secure
```
This removes everything: skill code, venv, and all voice models.

## [Additional Markdown]

### README.md

# local-piper-tts-multilang-secure

Fully offline text-to-speech via Piper TTS. Self-contained setup, automatic language detection for 20+ languages, and per-call voice selection. Writes audio files into the OpenClaw workspace for easy attachment and sending.

## Features

- Fully offline — no API keys required
- Self-contained setup — `setup()` installs Piper into an isolated venv, no system packages modified
- Automatic language detection for 20+ languages with English as default
- Per-call voice and speed selection: pass `voice: "voice-stem"` and `lengthScale: 0.85` to `tts()`
- Dynamic voice discovery: `listVoices()` returns whatever is installed — no hardcoded assumptions
- On-demand voice download: `downloadVoices(["en_US-ryan-medium", ...])` fetches models from HuggingFace
- Voice removal: `removeVoice("en_US-ryan-medium")` deletes models you no longer need
- Extensible: add any language by dropping in a Piper `.onnx` model
- Writes outputs into the OpenClaw workspace for easy attachment
- Default output: OGG/Opus (compact, widely compatible)

## Requirements

- `python3` (3.8+) — for the one-time `setup()` step
- `ffmpeg` — for WAV → OGG/Opus conversion
- `espeak-ng` — system library used by Piper for phonemization (see note below)

No API keys. No system-wide package installation. Everything stays inside the skill directory.

## Platform support

| Platform | Status |
|---|---|
| Linux x86_64 | Fully supported |
| macOS x86_64 / arm64 | Fully supported |
| Linux ARM (Raspberry Pi, etc.) | May require building piper-tts from source |
| Windows | Not supported (bash dependency) |

## espeak-ng

Piper uses `espeak-ng` internally for text-to-phoneme conversion. On many systems it is
already installed. `setup()` checks for it and warns if missing. If needed, install via
your package manager:

```bash
# Debian / Ubuntu
sudo apt install espeak-ng

# Fedora / RHEL
sudo dnf install espeak-ng

# macOS
brew install espeak
```

After installing, TTS should work without re-running `setup()`.

## Installation

```bash
cp -r local-piper-tts-multilang-secure ~/.openclaw/skills/local-piper-tts-multilang-secure
```

Then ask your agent to set it up — it will call `setup()` after asking for your confirmation.
`setup()` is a one-time operation that:
1. Creates a Python venv inside the skill directory
2. Installs `piper-tts` from PyPI into that venv
3. Checks for `espeak-ng` and warns if missing

## First run

After installation, tell your agent:
> "Set up the local TTS skill"

The agent will:
1. Call `status()` and explain what needs to be done
2. Ask for confirmation, then run `setup()`
3. Offer to download English voice models (ryan-medium and/or amy-medium)
4. Ask if you need any other languages (German, French, Spanish, Polish, Italian, Russian, …)
5. Download your chosen voices, generate a short sample for each, and send them to you
6. Ask which voice you prefer
7. Ask about preferred speech speed in % (default 100% = normal, e.g. 125% = faster), play a sample at your chosen speed

## Voice models

The skill ships with no voice models — you choose what to install.
English is recommended as a baseline. Browse available models at:
https://github.com/rhasspy/piper/blob/master/VOICES.md

### Recommended English defaults

| Stem | Gender | Size |
|---|---|---|
| `en_US-ryan-medium` | Male, American | ~65 MB |
| `en_US-amy-medium` | Female, American | ~65 MB |

Download programmatically:
```js
const { downloadVoices } = require('./index');
await downloadVoices(['en_US-ryan-medium', 'en_US-amy-medium']);
```

Or just ask your agent: *"Download the English voices"* — it will handle everything including
playing samples so you can choose.

To see what is installed:
```js
require('./index').listVoices()
// ["en_US-ryan-medium", "de_DE-thorsten-medium", ...]
```

Or ask your agent: *"What voices do you have available?"*

## Changing voices

Just tell your agent:
- *"I don't like this voice, use a different one"*
- *"Download a female English voice"*
- *"Switch to British accent"*
- *"Get a German voice"*

The agent will check what is installed, download what is needed, play a sample, and use the right model.

## Removing voices

Just tell your agent:
- *"Remove the German voice"*
- *"Delete the Ryan voice, I only use Amy"*
- *"Clean up unused voices"*

The agent will confirm which voice to remove and delete the model files. Each voice takes ~65 MB, so removing unused ones can free significant disk space.

Programmatically:
```js
require('./index').removeVoice('en_US-ryan-medium')
// { removed: 'en_US-ryan-medium', filesDeleted: ['en_US-ryan-medium.onnx', 'en_US-ryan-medium.onnx.json'] }
```

## Changing speech speed

Just tell your agent:
- *"Speak faster"*
- *"Too slow, speed it up"*
- *"Use 120% speed"*
- *"Back to normal"*

The agent will suggest options in %, play a sample, and apply the change. Speed is expressed as a percentage — 100% is normal. `lengthScale` is the inverse: `lengthScale = 1 / (speed% / 100)`.

| Speed | lengthScale |
|---|---|
| 125% (fast) | 0.8 |
| 115% | 0.87 |
| 100% (normal) | 1.0 |
| 80% (slow) | 1.25 |

Default is 100% (lengthScale 1.0).

To persist your preferred speed across sessions, ask your agent to save it — it will call `saveConfig({ lengthScale: 0.8 })` which writes to `config.json` inside the skill directory. The skill picks this up automatically on every subsequent call — no need to repeat your preference each session.

## Language detection

Detection logic lives in `piper-tts.sh` and works automatically based on character and script analysis:

**Non-Latin scripts (unambiguous):**
- Cyrillic → Russian (with Ukrainian detection via і/ї/є/ґ), Bulgarian, Serbian
- Greek → Greek
- Arabic script → Arabic (with Persian detection via پ/چ/ژ/گ)
- CJK ideographs → Chinese (with Japanese detection via Hiragana/Katakana)
- Hangul → Korean
- Georgian → Georgian

**Latin-script languages (by distinctive characters):**
- Vietnamese (ăơưđ)
- Polish (ąćęłńśźż)
- Romanian (șț)
- Turkish (ğışİ)
- Czech/Slovak (ěščřžďťň, ů for Czech)
- Hungarian (őű)
- Portuguese (ãõ)
- Spanish (ñ¿¡)
- Catalan (l·l)
- German (ß, äöü)
- Finnish (äö, when no Scandinavian markers)
- Scandinavian — Norwegian/Danish (æø), Swedish (åäö)
- French (œçèêëïî)
- Italian (àèìòù)

**Fallback:** English keywords → first English model → any installed model.

No detection needed when `voice` is specified explicitly.

## Security

- `execFile` throughout — no shell interpreter, user text cannot inject commands
- Voice path validated to stay within the skill directory — no path traversal
- Output filename sanitised with `path.basename()` — no directory traversal
- HTTPS-only downloads — non-HTTPS URLs and redirects are rejected
- URL path components validated against expected patterns
- Atomic downloads (write to .tmp, rename on success) — no corrupt models from interrupted downloads
- Piper installed in isolated venv — no system Python packages touched
- No credentials, no network calls during TTS (only during setup and voice downloads)

## Remove

```bash
rm -rf ~/.openclaw/skills/local-piper-tts-multilang-secure
```

This removes everything: skill code, venv, and all voice models.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "szafranski",
  "slug": "local-piper-tts-multilang-secure",
  "displayName": "Truly Local Piper Multilang TTS (secure)",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771882319782,
    "commit": "https://github.com/openclaw/skills/commit/036d540f52d908997abd594214cb36086cccb124"
  },
  "history": []
}
```

### index.js

```javascript
/**
 * Local Piper TTS Skill for OpenClaw
 *
 * Provides offline text-to-speech using Piper TTS with automatic language detection.
 * Includes self-contained setup: creates an isolated Python venv and installs piper-tts.
 * Language routing and voice selection are handled by the bundled piper-tts.sh script —
 * add more languages by installing .onnx models and the heuristics update automatically.
 */

const { execFile } = require('child_process');
const fs = require('fs');
const https = require('https');
const path = require('path');
const { promisify } = require('util');

const execFileAsync = promisify(execFile);

// Skill directory is the self-contained root: venv, voice models, and piper-tts.sh all live here
const PIPER_DIR    = __dirname;
const PIPER_SCRIPT = path.join(PIPER_DIR, 'piper-tts.sh');
const CONFIG_FILE  = path.join(PIPER_DIR, 'config.json');

/**
 * Load persisted skill config from config.json in the skill directory.
 * Returns {} if the file doesn't exist yet.
 * @returns {{ lengthScale?: number }}
 */
function loadConfig() {
  try {
    return JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'));
  } catch (err) {
    if (err.code === 'ENOENT') return {};
    // File exists but is not valid JSON — warn so corrupted config doesn't silently vanish
    console.error(`Warning: failed to parse ${CONFIG_FILE}: ${err.message}`);
    return {};
  }
}

/**
 * Save one or more config values to config.json in the skill directory.
 * Merges with existing config — does not overwrite unrelated keys.
 * @param {Object} updates - e.g. { lengthScale: 0.8 }
 */
function saveConfig(updates) {
  const current = loadConfig();
  const next = { ...current, ...updates };
  fs.writeFileSync(CONFIG_FILE, JSON.stringify(next, null, 2) + '\n', 'utf8');
}

// Output directory
const WORKSPACE_DIR = process.env.OPENCLAW_WORKSPACE || path.join(process.env.HOME, '.openclaw', 'workspace');
const OUTPUT_DIR    = path.join(WORKSPACE_DIR, 'tts');

/**
 * Resolve a voice stem to a safe, absolute .onnx path within PIPER_DIR.
 * Prevents path traversal: only models inside PIPER_DIR are accepted.
 * @param {string} voice - e.g. "en_US-ryan-high" or "en_US-ryan-high.onnx"
 * @returns {string} absolute path to the .onnx file
 */
function resolveVoice(voice) {
  // path.basename strips all directory components, preventing traversal
  const stem = path.basename(voice).replace(/\.onnx$/, '');
  const resolved = path.join(PIPER_DIR, stem + '.onnx');
  // Explicit bounds check as defence-in-depth
  if (!resolved.startsWith(PIPER_DIR + path.sep)) {
    throw new Error(`Invalid voice name: ${voice}`);
  }
  if (!fs.existsSync(resolved)) {
    throw new Error(`Voice model not found: ${stem} (expected at ${resolved})`);
  }
  return resolved;
}

/**
 * Download a single file from a URL, following redirects.
 * @param {string} url
 * @param {string} dest - absolute path to write to
 * @param {number} redirects - redirect budget
 * @returns {Promise<void>}
 */
function downloadFile(url, dest, redirects = 10) {
  return new Promise((resolve, reject) => {
    if (redirects === 0) { return reject(new Error('Too many redirects')); }
    if (!url.startsWith('https:')) { return reject(new Error(`Refusing non-HTTPS URL: ${url}`)); }
    const file = fs.createWriteStream(dest);
    let settled = false;
    const done = (err) => {
      if (settled) return;
      settled = true;
      file.close();
      if (err) { try { fs.unlinkSync(dest); } catch (_) {} reject(err); }
      else resolve();
    };
    const req = https.get(url, (res) => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        file.destroy();
        try { fs.unlinkSync(dest); } catch (_) {}
        settled = true;
        downloadFile(res.headers.location, dest, redirects - 1).then(resolve, reject);
        return;
      }
      if (res.statusCode !== 200) {
        return done(new Error(`HTTP ${res.statusCode} for ${url}`));
      }
      res.pipe(file);
      file.on('finish', () => done(null));
      file.on('error', done);
      res.on('error', done);
    });
    req.on('error', done);
    req.setTimeout(300000, () => { req.destroy(); done(new Error('Download timed out')); });
  });
}

/**
 * List voice model stems installed in PIPER_DIR.
 * Each stem can be passed directly as the `voice` parameter to tts().
 * @returns {string[]} sorted list of voice stems, e.g. ["en_US-ryan-high", "pl_PL-gosia-medium"]
 */
function listVoices() {
  if (!fs.existsSync(PIPER_DIR)) return [];
  return fs.readdirSync(PIPER_DIR)
    .filter(f => f.endsWith('.onnx') && !f.endsWith('.onnx.tmp'))
    .map(f => f.replace(/\.onnx$/, ''))
    .sort();
}

/**
 * Return detailed status of the Piper installation.
 * Use this before any tts() call to determine what action is needed.
 * @returns {Promise<{ ready: boolean, stage: string, message: string, voices?: string[] }>}
 */
async function status() {
  // piper-tts.sh is always present (bundled); check venv to detect missing setup
  const venvPath = path.join(PIPER_DIR, 'venv');
  if (!fs.existsSync(venvPath)) {
    return {
      ready: false,
      stage: 'not-setup',
      message: 'Piper is not set up. Ask the user for confirmation, then call setup().'
    };
  }

  const venvPiper = path.join(PIPER_DIR, 'venv', 'bin', 'piper');
  if (!fs.existsSync(venvPiper)) {
    return {
      ready: false,
      stage: 'no-piper',
      message: 'piper binary missing from venv. Ask the user for confirmation, then call setup() to reinstall.'
    };
  }

  const voices = listVoices();
  if (voices.length === 0) {
    return {
      ready: false,
      stage: 'no-model',
      message: `No voice models installed in ${PIPER_DIR}. Ask the user which language/voice they want, then download the .onnx + .onnx.json from https://github.com/rhasspy/piper/blob/master/VOICES.md`
    };
  }

  return { ready: true, stage: 'ready', voices };
}

/**
 * Check if Piper TTS is fully ready to use.
 * @returns {Promise<boolean>}
 */
async function isAvailable() {
  const s = await status();
  return s.ready;
}

/**
 * Set up the Piper TTS environment.
 * Creates an isolated Python venv inside the skill directory and installs piper-tts.
 * Everything stays self-contained — nothing is written outside the skill directory.
 *
 * IMPORTANT: Always ask the user for confirmation before calling this.
 * It installs piper-tts from PyPI into a venv inside the skill directory.
 *
 * @returns {Promise<{ success: boolean, steps: string[] }>}
 */
async function setup() {
  const steps = [];

  // 1. Verify Python 3 is available
  try {
    await execFileAsync('python3', ['--version'], { timeout: 10000 });
    steps.push('Python 3 found');
  } catch {
    throw new Error('Python 3 is required but not found on PATH. Please install Python 3.8+ first.');
  }

  // 2. Create venv inside skill directory (skip if already exists)
  const venvPath = path.join(PIPER_DIR, 'venv');
  if (!fs.existsSync(venvPath)) {
    await execFileAsync('python3', ['-m', 'venv', venvPath], { timeout: 60000 });
    steps.push('Python virtual environment created');
  } else {
    steps.push('Python virtual environment already exists');
  }

  // 3. Verify pip is present in venv
  const pipPath = path.join(venvPath, 'bin', 'pip');
  if (!fs.existsSync(pipPath)) {
    throw new Error('pip not found in venv — venv creation may have failed. Check your Python installation.');
  }

  // 4. Install piper-tts and its dependencies into the isolated venv (not system Python)
  // pathvalidate is listed as a piper-tts dependency but is occasionally missed by pip
  await execFileAsync(pipPath, ['install', '--quiet', 'piper-tts', 'pathvalidate'], { timeout: 300000 });
  steps.push('piper-tts installed into venv');

  // 5. Ensure piper-tts.sh is executable (may be lost on cp-based installs)
  if (!fs.existsSync(PIPER_SCRIPT)) {
    throw new Error('piper-tts.sh not found in skill directory — skill installation may be incomplete.');
  }
  fs.chmodSync(PIPER_SCRIPT, 0o755);
  steps.push('piper-tts.sh marked executable');

  // 6. Check for espeak-ng (required by Piper for phonemization, but varies by platform)
  let hasEspeak = false;
  for (const bin of ['espeak-ng', 'espeak']) {
    try {
      await execFileAsync('which', [bin], { timeout: 5000 });
      hasEspeak = true;
      break;
    } catch (_) {}
  }
  if (!hasEspeak) {
    steps.push('WARNING: espeak-ng not found — Piper requires it for phonemization. Install it: sudo apt install espeak-ng (Debian/Ubuntu), sudo dnf install espeak-ng (Fedora), brew install espeak (macOS)');
  } else {
    steps.push('espeak-ng found');
  }

  return { success: true, steps };
}

/**
 * Generate speech using local Piper TTS.
 * @param {string} text - Text to synthesize
 * @param {string|null} outputFilename - Optional output filename
 * @param {string|null} voice - Optional voice stem, e.g. "en_US-amy-medium"
 * @returns {Promise<string>} - Path to generated WAV file
 */
async function synthesize(text, outputFilename = null, voice = null, lengthScale = null) {
  if (!fs.existsSync(OUTPUT_DIR)) {
    fs.mkdirSync(OUTPUT_DIR, { recursive: true });
  }

  // path.basename prevents directory traversal in user-supplied filenames
  const safeBase = outputFilename || `piper-${Date.now()}.wav`;
  const filename = path.basename(safeBase);
  const outputPath = path.join(OUTPUT_DIR, filename);

  if (!fs.existsSync(PIPER_SCRIPT)) {
    throw new Error('Piper TTS not set up. Call setup() first.');
  }

  // Inherit env; optionally pin a specific voice model and speed
  const env = { ...process.env };
  if (voice) {
    env.PIPER_VOICE_MODEL = resolveVoice(voice);
  }
  if (lengthScale !== null) {
    env.PIPER_LENGTH_SCALE = String(lengthScale);
  }

  try {
    await execFileAsync(PIPER_SCRIPT, [text, outputPath],
      { timeout: 30000, maxBuffer: 1024 * 1024, env }
    );

    if (!fs.existsSync(outputPath)) {
      throw new Error('Piper TTS failed to create output file');
    }

    return outputPath;
  } catch (error) {
    throw new Error(`Piper TTS synthesis failed: ${error.message}`);
  }
}

/**
 * Remove a voice model from the skill directory.
 * Deletes both the .onnx and .onnx.json files for the given stem.
 * @param {string} stem - Voice stem to remove, e.g. "en_US-ryan-medium"
 * @returns {{ removed: string, filesDeleted: string[] }}
 */
function removeVoice(stem) {
  const safeStem = path.basename(stem).replace(/\.onnx$/, '');
  const onnxPath = path.join(PIPER_DIR, safeStem + '.onnx');
  const jsonPath = path.join(PIPER_DIR, safeStem + '.onnx.json');

  if (!onnxPath.startsWith(PIPER_DIR + path.sep)) {
    throw new Error(`Invalid voice name: ${stem}`);
  }
  if (!fs.existsSync(onnxPath)) {
    throw new Error(`Voice not installed: ${safeStem}. Use listVoices() to see installed voices.`);
  }

  const deleted = [];
  fs.unlinkSync(onnxPath);
  deleted.push(safeStem + '.onnx');
  try { fs.unlinkSync(jsonPath); deleted.push(safeStem + '.onnx.json'); } catch (_) {}

  return { removed: safeStem, filesDeleted: deleted };
}

/**
 * Convert WAV to OGG/Opus format.
 * @param {string} inputPath - Path to WAV file
 * @param {string|null} outputPath - Path for OGG output
 * @returns {Promise<string>} - Path to OGG file
 */
async function convertToOgg(inputPath, outputPath = null) {
  if (!outputPath) {
    outputPath = inputPath.replace(/\.wav$/, '.ogg');
  }

  try {
    await execFileAsync('ffmpeg', ['-y', '-i', inputPath, '-c:a', 'libopus', '-b:a', '64k', outputPath],
      { timeout: 30000 }
    );

    if (!fs.existsSync(outputPath)) {
      throw new Error('FFmpeg conversion failed');
    }

    return outputPath;
  } catch (error) {
    throw new Error(`OGG conversion failed: ${error.message}`);
  }
}

/**
 * Download Piper voice models from HuggingFace (rhasspy/piper-voices).
 * Downloads both .onnx and .onnx.json for each requested stem.
 *
 * Stem format: {lang_region}-{name}-{quality}
 * Examples: "en_US-ryan-medium", "en_US-amy-medium", "pl_PL-gosia-medium"
 *
 * @param {string[]} voices - Voice stems to download
 * @returns {Promise<{ downloaded: string[], failed: Array<{stem: string, error: string}> }>}
 */
async function downloadVoices(voices) {
  if (!fs.existsSync(PIPER_DIR)) {
    fs.mkdirSync(PIPER_DIR, { recursive: true });
  }

  const downloaded = [];
  const failed = [];

  for (const stem of voices) {
    // Strip directory components — prevents path traversal via crafted stems
    const safeStem = path.basename(stem);

    // Parse stem: first segment is lang_region (e.g. en_US), last is quality, middle is name
    const parts = safeStem.split('-');
    if (parts.length < 3) {
      failed.push({ stem, error: `Invalid voice stem format: ${stem}` });
      continue;
    }
    const lang_region = parts[0];                    // e.g. "en_US"
    const lang = lang_region.split('_')[0];          // e.g. "en"
    const quality = parts[parts.length - 1];         // e.g. "medium"
    const name = parts.slice(1, -1).join('-');        // e.g. "ryan" (handles hyphenated names)

    // Validate URL path components to prevent traversal in the constructed URL
    if (!/^[a-z]{2}_[A-Z]{2}$/.test(lang_region) ||
        !/^[a-z]{2}$/.test(lang) ||
        !/^[a-zA-Z0-9_-]+$/.test(name) ||
        !/^[a-z]+$/.test(quality)) {
      failed.push({ stem, error: `Voice stem contains invalid characters: ${stem}` });
      continue;
    }

    const base = `https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/${lang}/${lang_region}/${name}/${quality}/${safeStem}`;
    const onnxDest = path.join(PIPER_DIR, `${safeStem}.onnx`);
    const jsonDest = path.join(PIPER_DIR, `${safeStem}.onnx.json`);
    const onnxTmp  = onnxDest + '.tmp';
    const jsonTmp  = jsonDest + '.tmp';

    try {
      // Download to .tmp files first — rename on success for crash safety
      await downloadFile(`${base}.onnx`,      onnxTmp);
      await downloadFile(`${base}.onnx.json`, jsonTmp);
      fs.renameSync(onnxTmp, onnxDest);
      fs.renameSync(jsonTmp, jsonDest);
      downloaded.push(safeStem);
    } catch (err) {
      // Clean up partial / temp downloads
      try { fs.unlinkSync(onnxTmp);  } catch (_) {}
      try { fs.unlinkSync(jsonTmp);  } catch (_) {}
      try { fs.unlinkSync(onnxDest); } catch (_) {}
      try { fs.unlinkSync(jsonDest); } catch (_) {}
      failed.push({ stem, error: err.message });
    }
  }

  return { downloaded, failed };
}

/**
 * Main TTS function for OpenClaw integration.
 * @param {Object} options
 * @param {string} options.text - Text to synthesize
 * @param {string} [options.format='ogg'] - Output format: 'ogg' or 'wav'
 * @param {string} [options.voice] - Voice stem, e.g. "en_US-amy-medium". Omit for auto-detect.
 * @param {number} [options.lengthScale] - Speech speed. 1.0 = normal, <1.0 = faster, >1.0 = slower. Default: 1.0.
 * @returns {Promise<{ path: string, format: string, size: number }>}
 */
async function tts(options) {
  const { text, format = 'ogg', voice = null } = options;
  const lengthScale = options.lengthScale ?? loadConfig().lengthScale ?? null;

  if (!text || text.trim().length === 0) {
    throw new Error('No text provided for TTS');
  }

  const wavPath = await synthesize(text, null, voice, lengthScale);

  if (format === 'ogg') {
    const oggPath = await convertToOgg(wavPath);
    // Remove intermediate WAV — only the OGG is needed
    try { fs.unlinkSync(wavPath); } catch (_) {}
    const stats = fs.statSync(oggPath);
    return { path: oggPath, format: 'ogg', size: stats.size };
  }

  const stats = fs.statSync(wavPath);
  return { path: wavPath, format: 'wav', size: stats.size };
}

module.exports = {
  tts,
  synthesize,
  convertToOgg,
  isAvailable,
  listVoices,
  status,
  setup,
  downloadVoices,
  removeVoice,
  loadConfig,
  saveConfig,

  meta: {
    name: 'local-piper-tts-multilang-secure',
    version: '1.1.0',
    description: 'Local offline Piper TTS with self-contained setup, automatic language detection, and per-call voice selection. Add languages by installing .onnx models.',
    license: 'MIT',
    features: ['offline', 'multilingual', 'auto-detect', 'voice-select', 'self-setup', 'workspace-output']
  }
};
```

### package.json

```json
{
  "name": "local-piper-tts-multilang-secure",
  "version": "1.1.0",
  "description": "Local offline TTS using Piper with automatic language detection for OpenClaw",
  "main": "index.js",
  "scripts": {
    "test": "node -e \"require('./index').isAvailable().then(console.log)\""
  },
  "keywords": [
    "tts",
    "text-to-speech",
    "piper",
    "multilingual",
    "offline",
    "openclaw",
    "skill"
  ],
  "license": "MIT",
  "engines": {
    "node": ">=18.0.0"
  },
  "dependencies": {},
  "peerDependencies": {
    "openclaw": "*"
  }
}
```

### piper-tts.sh

```shell
#!/bin/bash
# Local Piper TTS wrapper — bundled with local-piper-tts-multilang-secure.
# Lives in ~/.openclaw/skills/local-piper-tts-multilang-secure/
# Usage: piper-tts.sh "Text to synthesize" [output.wav]
#
# Portable: uses only grep -Eq with literal UTF-8 characters (no -P / PCRE).
# Works on GNU grep (Linux) and BSD grep (macOS) alike.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_ACTIVATE="${SCRIPT_DIR}/venv/bin/activate"

TEXT="$1"
OUTPUT="${2:-${SCRIPT_DIR}/output.wav}"

if [ -z "$TEXT" ]; then
    echo "Usage: $0 \"Text to synthesize\" [output.wav]" >&2
    exit 1
fi

if [ ! -f "$VENV_ACTIVATE" ]; then
    echo "Error: Piper venv not found at ${SCRIPT_DIR}/venv. Run setup() from the skill." >&2
    exit 1
fi

# ---------------------------------------------------------------------------
# Helper: find the first installed .onnx model matching a language prefix.
# Usage: find_model "pl" → first pl_*.onnx, find_model "en" → first en_*.onnx
# ---------------------------------------------------------------------------
find_model() {
  local prefix="$1"
  local m
  m=$(ls "${SCRIPT_DIR}"/${prefix}_*.onnx 2>/dev/null | head -1)
  [ -n "$m" ] && echo "$m"
}

# ---------------------------------------------------------------------------
# Helper: test whether TEXT contains any character from a given set.
# Uses grep -Eq with literal UTF-8 — portable across GNU and BSD grep.
# ---------------------------------------------------------------------------
text_has() {
  printf '%s\n' "$TEXT" | grep -Eq "$1"
}

text_has_i() {
  printf '%s\n' "$TEXT" | grep -Eqi "$1"
}

# ---------------------------------------------------------------------------
# Voice model selection — no hardcoded filenames.
# Priority: PIPER_VOICE_MODEL env override > language heuristics > first EN > any model.
#
# To add a language: install the .onnx + .onnx.json pair and add a heuristic below.
# The detection is best-effort based on character/script analysis.
# For reliable language selection, pass the `voice` parameter explicitly.
# ---------------------------------------------------------------------------
detect_voice_model() {
  # 0) Explicit override always wins.
  if [ -n "${PIPER_VOICE_MODEL}" ] && [ -f "${PIPER_VOICE_MODEL}" ]; then
    echo "${PIPER_VOICE_MODEL}"
    return
  fi

  # --- Non-Latin scripts (unambiguous) ---
  # Using representative literal characters instead of \p{} property classes for portability.

  # Cyrillic — sample characters from the block: а-я, А-Я, and common extras
  # Ukrainian-specific: іїєґ
  if text_has '[абвгдежзийклмнопрстуфхцчшщъыьэюяАБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯіїєґІЇЄҐёЁ]'; then
    if text_has '[іїєґІЇЄҐ]'; then
      local m; m=$(find_model "uk"); [ -n "$m" ] && echo "$m" && return
    fi
    local m; m=$(find_model "ru"); [ -n "$m" ] && echo "$m" && return
    m=$(find_model "bg"); [ -n "$m" ] && echo "$m" && return
    m=$(find_model "sr"); [ -n "$m" ] && echo "$m" && return
  fi

  # Greek — sample: α-ω, Α-Ω, accented vowels
  if text_has '[αβγδεζηθικλμνξοπρστυφχψωΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩάέήίόύώ]'; then
    local m; m=$(find_model "el"); [ -n "$m" ] && echo "$m" && return
  fi

  # Arabic script — sample Arabic + Persian-specific letters
  if text_has '[ابتثجحخدذرزسشصضطظعغفقكلمنهويءآأؤإئ]'; then
    # Persian-specific: پچژگ
    if text_has '[پچژگ]'; then
      local m; m=$(find_model "fa"); [ -n "$m" ] && echo "$m" && return
    fi
    local m; m=$(find_model "ar"); [ -n "$m" ] && echo "$m" && return
  fi

  # Japanese — Hiragana (ぁ-ん) or Katakana (ァ-ヶ)
  if text_has '[ぁあいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんァアイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン]'; then
    local m; m=$(find_model "ja"); [ -n "$m" ] && echo "$m" && return
  fi

  # Chinese — common CJK ideographs (sample set)
  if text_has '[的一是不了人我在有他这为之大来以个中上们到说时地也子就道会那要下看天出小么起你都把好过没多少我们它]'; then
    local m; m=$(find_model "zh"); [ -n "$m" ] && echo "$m" && return
  fi

  # Korean — Hangul syllables (sample set from common syllables)
  if text_has '[가나다라마바사아자차카타파하고노도로모보소오조초코토포호그는를이의에서한]'; then
    local m; m=$(find_model "ko"); [ -n "$m" ] && echo "$m" && return
  fi

  # Georgian — sample characters
  if text_has '[აბგდევზთიკლმნოპჟრსტუფქღყშჩცძწჭხჯჰ]'; then
    local m; m=$(find_model "ka"); [ -n "$m" ] && echo "$m" && return
  fi

  # --- Latin-script languages (ordered from most to least distinctive characters) ---

  # Vietnamese — highly distinctive: ăơưđ
  if text_has_i '[ăơưđ]'; then
    local m; m=$(find_model "vi"); [ -n "$m" ] && echo "$m" && return
  fi

  # Polish — unique: ąćęłńśźż
  if text_has_i '[ąćęłńśźż]'; then
    local m; m=$(find_model "pl"); [ -n "$m" ] && echo "$m" && return
  fi

  # Romanian — unique: șț (with comma below, not cedilla)
  if text_has_i '[șț]'; then
    local m; m=$(find_model "ro"); [ -n "$m" ] && echo "$m" && return
  fi

  # Turkish — unique: ğışİ (dotless ı and dotted İ)
  if text_has '[ğışİ]'; then
    local m; m=$(find_model "tr"); [ -n "$m" ] && echo "$m" && return
  fi

  # Czech/Slovak — unique: ěščřžďťň (ů is Czech-only)
  if text_has_i '[ěščřžďťň]'; then
    if text_has_i '[ů]'; then
      local m; m=$(find_model "cs"); [ -n "$m" ] && echo "$m" && return
    fi
    local m; m=$(find_model "sk"); [ -n "$m" ] && echo "$m" && return
    m=$(find_model "cs"); [ -n "$m" ] && echo "$m" && return
  fi

  # Hungarian — unique: őű (double-acute accents)
  if text_has_i '[őű]'; then
    local m; m=$(find_model "hu"); [ -n "$m" ] && echo "$m" && return
  fi

  # Portuguese — ãõ combo is distinctive
  if text_has_i '[ãõ]'; then
    local m; m=$(find_model "pt"); [ -n "$m" ] && echo "$m" && return
  fi

  # Spanish — ñ and inverted punctuation
  if text_has_i '[ñ¿¡]'; then
    local m; m=$(find_model "es"); [ -n "$m" ] && echo "$m" && return
  fi

  # Catalan — unique: l·l (geminated L)
  if text_has 'l·l'; then
    local m; m=$(find_model "ca"); [ -n "$m" ] && echo "$m" && return
  fi

  # German — ß is unique to German; äöü overlap with others
  if text_has 'ß'; then
    local m; m=$(find_model "de"); [ -n "$m" ] && echo "$m" && return
  fi
  # äöü without ß — could be German, Finnish, Swedish, etc. Try German first.
  if text_has_i '[äöü]' && ! text_has_i '[åæø]'; then
    local m; m=$(find_model "de"); [ -n "$m" ] && echo "$m" && return
    m=$(find_model "fi"); [ -n "$m" ] && echo "$m" && return
  fi

  # Scandinavian — å, æ, ø
  if text_has_i '[åæø]'; then
    # Norwegian and Danish use æø, Swedish uses åäö
    if text_has_i '[æø]'; then
      local m; m=$(find_model "no"); [ -n "$m" ] && echo "$m" && return
      m=$(find_model "nb"); [ -n "$m" ] && echo "$m" && return
      m=$(find_model "da"); [ -n "$m" ] && echo "$m" && return
    fi
    local m; m=$(find_model "sv"); [ -n "$m" ] && echo "$m" && return
  fi

  # French — distinctive: œçèêëïî
  if text_has_i '[œçèêëïî]'; then
    local m; m=$(find_model "fr"); [ -n "$m" ] && echo "$m" && return
  fi

  # Italian — common accented endings: àèìòù (overlaps, so low priority)
  if text_has_i '[àèìòù]'; then
    local m; m=$(find_model "it"); [ -n "$m" ] && echo "$m" && return
  fi

  # Dutch — ij digraph is common but not unique; hard to detect reliably.
  # Will fall through to English or "any model" below.

  # --- Fallback: English keywords ---
  if text_has_i '\b(the|this|that|these|those|is|are|was|were|and|or|but|with|from|hello|alright|sure|you|we|they)\b'; then
    local m; m=$(find_model "en"); [ -n "$m" ] && echo "$m" && return
  fi

  # --- Default: first English model ---
  local m; m=$(find_model "en"); [ -n "$m" ] && echo "$m" && return

  # --- Last resort: any installed model ---
  ls "${SCRIPT_DIR}"/*.onnx 2>/dev/null | head -1
}

VOICE_MODEL_SELECTED="$(detect_voice_model)"

if [ -z "$VOICE_MODEL_SELECTED" ] || [ ! -f "$VOICE_MODEL_SELECTED" ]; then
    echo "Error: No voice model found in ${SCRIPT_DIR}. Download a .onnx model from https://github.com/rhasspy/piper/blob/master/VOICES.md" >&2
    exit 1
fi

# Activate venv and synthesize via stdin (text never touches a shell command string)
source "$VENV_ACTIVATE"
printf '%s\n' "$TEXT" | piper -m "$VOICE_MODEL_SELECTED" --output_file "$OUTPUT" --length-scale "${PIPER_LENGTH_SCALE:-1.0}"

if [ $? -eq 0 ]; then
    echo "$OUTPUT"
else
    echo "Error: Piper synthesis failed" >&2
    exit 1
fi
```

