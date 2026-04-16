---
name: strudel-music
description: >
  Audio deconstruction and composition via Strudel live-coding. Compose music
  from natural language prompts, render offline to WAV/MP3, stream to Discord VC.
  Deconstruct any audio into stems, extract samples, compose with the vocabulary.
  Usage: /strudel <prompt> | /strudel play <name> | /strudel list | /strudel samples.
version: 2.0.0
author: the dandelion cult
license: MIT
tags: [music, audio, strudel, composition, samples, trance]
user-invocable: true
requires:
  - node >= 20
  - ffmpeg
optional:
  - python3 + demucs (for stem separation)
  - python3 + librosa (for pitch/onset analysis)
metadata:
  openclaw:
    emoji: "🎵"
    requires:
      bins: [node]
      anyBins: [ffmpeg]
      node: ">=20"
    install:
      - id: setup
        kind: script
        script: "npm install && bash scripts/download-samples.sh"
        label: "Install dependencies + download drum samples (~11MB)"
      - id: ffmpeg
        kind: apt
        package: ffmpeg
        bins: [ffmpeg]
        label: "Install ffmpeg (audio format conversion)"
    securityNotes: >
      Strudel compositions are JavaScript evaluated in Node.js. Patterns CAN
      access filesystem, env vars, and network. Only run trusted compositions.
      For untrusted patterns, use a sandbox (container/VM) with no credentials.
---

> ⚠️ **Legal Notice:** This tool processes audio you provide. You are responsible for ensuring you have the rights to use the source material. The authors make no claims about fair use, copyright, or derivative works regarding your use of this tool with copyrighted material.

# Strudel Music 🎵

Compose, render, deconstruct, and remix music using code. Takes natural language prompts → writes Strudel patterns → renders offline through real Web Audio synthesis → posts audio or streams to Discord VC. Can also reverse-engineer any audio track into stems, samples, and generative programs.

> **New here?** Read [docs/ONBOARDING.md](docs/ONBOARDING.md) for a ground-up introduction.

---

## ⚠️ SESSION SAFETY — READ THIS FIRST

**Rendering MUST run as a sub-agent or background process, never inline in your main session.**

The offline renderer (`chunked-render.mjs` / `offline-render-v2.mjs`) runs a tight audio-processing loop that blocks the Node.js event loop. If you run it in your main OpenClaw session, **it will kill the gateway after ~30 seconds** (the heartbeat timeout).

```
✅ Correct: spawn a sub-agent or use background exec
❌ Wrong:   run the renderer inline in your main conversation
```

**Always do this:**
```bash
# Background exec with timeout
exec background:true timeout:120 command:"node src/runtime/chunked-render.mjs src/compositions/my-track.js output/my-track.wav 20"
```

**Or spawn a sub-agent:**
```
sessions_spawn task:"Render strudel-music composition: node src/runtime/chunked-render.mjs ..."
```

This is the #1 way to break things. Don't skip this.

---

## Quick Start

```bash
# 1. Setup
cd ~/.openclaw/workspace/strudel-music
npm run setup              # installs deps + downloads samples (~11MB)

# 2. Verify
npm test                   # 12-point smoke test

# 3. Render
node src/runtime/chunked-render.mjs assets/compositions/fog-and-starlight.js output/fog.wav 16
ffmpeg -i output/fog.wav -codec:a libmp3lame -b:a 192k output/fog.mp3
```

## Commands

| Invocation | What it does |
|---|---|
| `/strudel <prompt>` | Compose from natural language — mood, scene, genre, instruments |
| `/strudel play <name>` | Stream a saved composition into Discord VC |
| `/strudel list` | Show available compositions with metadata |
| `/strudel samples` | Manage sample packs (list, download, add) |
| `/strudel concert <tracks...>` | Play a setlist in Discord VC |

### Composition Workflow

1. Parse prompt → select mood, key, tempo, instruments (see `references/mood-parameters.md`)
2. Write a `.js` composition using Strudel pattern syntax
3. Render (in background!):
   ```bash
   node src/runtime/chunked-render.mjs <file> <output.wav> <cycles> [chunkSize]
   ```
4. Convert to MP3:
   ```bash
   ffmpeg -i output.wav -codec:a libmp3lame -b:a 192k output.mp3
   ```
5. Post the MP3 as attachment or stream to Discord VC

### Discord VC Streaming

```bash
node src/runtime/offline-render-v2.mjs assets/compositions/combat-assault.js /tmp/track.wav 12 140
ffmpeg -i /tmp/track.wav -ar 48000 -ac 2 /tmp/track-48k.wav -y
node scripts/vc-play.mjs /tmp/track-48k.wav
```

WSL2 users: enable mirrored networking (`networkingMode=mirrored` in `.wslconfig`) or VC streaming will fail silently (NAT breaks Discord's UDP voice protocol).

## Sample Management

### Directory Layout

Samples live in `samples/`. Any directory of WAV files is auto-discovered.

```
samples/
├── strudel.json          ← sample map (pitch info, paths)
├── kick/
│   └── kick.wav
├── hat/
│   └── hat.wav
├── bass_Cs1/
│   └── bass_Cs1.wav      ← pitched sample (root: C#1)
├── synth_lead/
│   └── synth_lead.wav     ← pitched sample (root: C#3, declared in strudel.json)
└── bloom_kick/
    └── bloom_kick.wav     ← from audio deconstruction
```

### strudel.json Format

Maps sample names to files with optional root note declarations. The renderer uses this as the authoritative source for pitch detection.

```json
{
  "_base": "./",
  "kick": { "0": "kick/kick.wav" },
  "bass_Cs1": { "cs1": "bass_Cs1/bass_Cs1.wav" },
  "synth_lead": { "cs3": "synth_lead/synth_lead.wav" }
}
```

- Keys with note suffixes (`_Cs1`, `_D2`) declare the root pitch
- Unpitched samples use `"0"` as the key
- Always declare root notes for pitched samples — without it, the renderer defaults to C4, causing wrong transpositions (see [docs/KNOWN-PITFALLS.md](docs/KNOWN-PITFALLS.md#3-root-note-detection-defaults))

### Managing Packs

```bash
bash scripts/samples-manage.sh list              # show installed packs
bash scripts/samples-manage.sh add <url>          # download from URL
bash scripts/samples-manage.sh add ~/my-samples/  # add local directory
```

Ships with **dirt-samples** (153 WAVs, CC-licensed). Security: downloads enforce size limits (`STRUDEL_MAX_DOWNLOAD_MB`, default 10GB), MIME validation, optional host allowlist (`STRUDEL_ALLOWED_HOSTS`).

## Composition Guide

### Pattern Basics

**CC0 / Free packs (just download and drop in `samples/`):**
- [Dirt-Samples](https://github.com/tidalcycles/Dirt-Samples) — 800+ samples (full pack, we ship a subset)
- [Signature Sounds – Homemade Drum Kit](https://signalsounds.com) (CC0) — 150+ one-shots
- [Looping – Synth Pack 01](https://looping.com) (CC0) — synth one-shots + loops
- [artgamesound.com](https://artgamesound.com) — CC0 searchable aggregator

**Your own packs:** Export from any DAW (Ableton, FL Studio, M8 tracker, etc.) as WAV directories. Strudel doesn't care where they came from — it's just WAV files in folders.

**Named banks** (Strudel built-in, requires CDN access):
```javascript
sound("bd sd cp hh").bank("RolandTR909")
sound("bd sd hh oh").bank("LinnDrum")
```

### WSL2 Note

If running on WSL2 and streaming to Discord VC, enable **mirrored networking**:

```ini
# %USERPROFILE%\.wslconfig
[wsl2]
networkingMode=mirrored
```

Then `wsl --shutdown` and relaunch. Without this, WSL2's NAT breaks Discord's UDP voice protocol — the bot joins the channel but no audio flows because IP discovery packets can't traverse the NAT return path. Mirrored mode eliminates the NAT by putting WSL2 directly on the host's network stack.

This only affects VC streaming. Offline rendering and file posting work in any networking mode.

## Platform Requirements

Two tiers, depending on what you need:

### Compose & Render (JS-only)
- **Node.js 18+** (22+ recommended for stable `OfflineAudioContext`)
- **ffmpeg** (MP3/Opus conversion)
- Works everywhere — x86_64, ARM64, WSL2, bare metal, containers.
- No Python. No GPU. No ML stack.

### Full Pipeline (audio deconstruction with Demucs)
Everything above, plus:
- **Python 3.10+**
- **pip packages:** `demucs`, `librosa`, `numpy`, `scipy`, `scikit-learn`, `torch`
- ~2GB disk for PyTorch + Demucs model weights (downloaded on first run)
- **Optional:** NVIDIA GPU + CUDA toolkit for ~5× Demucs speedup

Install the Python deps:
```bash
pip install demucs librosa numpy scipy scikit-learn torch
```

If Python deps are missing, composition and rendering still work — you just can't do stem extraction. The skill should fail gracefully with a message, not a stack trace.

---

## Full Pipeline (Audio Deconstruction)

If you have an MP3 and want to extract instruments from it, build sample racks, and compose with the extracted material — that's the full pipeline. It goes:

```
MP3 → Demucs (stem separation) → librosa (analysis) → sample slicing → Strudel composition → render → MP3
```

**This is a 4–8 minute process for a typical track.** See `docs/pipeline.md` for the complete stage-by-stage breakdown with commands, timings, and resource requirements.

### Quick version

```bash
# 1. Separate stems (Python/Demucs)
python -m demucs input.mp3 --out ./stems

# 2. Analyze + slice (see docs/pipeline.md for details)
# Currently semi-manual — analysis scripts in development

# 3. Write composition referencing sliced samples
# 4. Render
bash scripts/dispatch.sh render my-composition.js 16 120

# 5. Convert
ffmpeg -i output.wav -c:a libmp3lame -q:a 2 output.mp3 -y
```

### Timings (ballpark)

| Stage | CPU estimate | GPU estimate |
|-------|-------------|-------------|
| Demucs stem separation | ~15s/min of audio | ~3s/min of audio |
| Audio analysis (per stem) | ~10–20s | ~10–20s |
| Sample slicing | ~5s | ~5s |
| Composition | instant (human/AI writes JS) | instant |
| Rendering | ~30–60s/min of output | ~30–60s/min of output |
| MP3 conversion | ~5s | ~5s |

**Total (4-min track, CPU):** 4–8 minutes. **Compose + render only (no Demucs):** 2–3 minutes.

---

## ⚠️ Session Safety — READ THIS

> **The full pipeline takes 4–8 minutes. Composition + render alone takes 2–3 minutes.**
>
> **DO NOT** run this inline in a Discord channel interaction or primary OpenClaw session.
> The 30-second response timeout will kill the process mid-render. There is no supervisor to recover. The skill will appear broken — silence, no output, no error message.

### How to run safely

**From an OpenClaw agent (correct):**
```javascript
sessions_spawn({
  task: "Render strudel composition: /strudel dark ambient tension, 65bpm",
  mode: "run",
  runTimeoutSeconds: 600  // 10 minutes — generous for full pipeline
})
```

**Background process (also correct):**
```bash
exec({ command: "bash scripts/dispatch.sh render ...", background: true })
```

**Direct CLI (fine for testing):**
```bash
bash scripts/dispatch.sh render assets/compositions/fog-and-starlight.js 16 72
```

**What to tell the user:** "Rendering takes a few minutes — I'll post the audio when it's ready." Don't leave them hanging with no feedback.

### What NOT to do

```javascript
// WRONG — will timeout after 30s in Discord context
exec({ command: "bash scripts/dispatch.sh render ..." })

// WRONG — blocking the main session for minutes
// (anything inline that takes >30s)
```

---

## Learning Resources

Detailed documentation lives in `docs/`:

| Document | What it covers |
|----------|---------------|
| [`docs/pipeline.md`](docs/pipeline.md) | Full pipeline stages, commands, timings, resource requirements, system dependencies |
| [`docs/composition-guide.md`](docs/composition-guide.md) | Practical composition lessons — mini-notation pitfalls, the space-vs-angle-bracket rule, `.slow()` interactions, debugging hap explosions |
| [`docs/TESTING.md`](docs/TESTING.md) | Testing strategy — smoke tests, cross-platform validation, quality gates, naive install testing |

**Start with `composition-guide.md`** if you're writing patterns. The space-separated vs angle-bracket distinction is the #1 source of bugs (gain explosions, distortion, memory crashes). The guide covers it with real case studies.

---

## How It Works

The offline renderer uses **node-web-audio-api** (Rust-based Web Audio for Node.js) for real audio synthesis:

1. **Pattern evaluation** — `@strudel/core` + `@strudel/mini` + `@strudel/tonal` parse pattern code into timed "haps"
2. **Audio scheduling** — Each hap becomes either:
   - An **oscillator** (sine/saw/square/triangle) with ADSR envelope, biquad filter, stereo pan
   - A **sample** (AudioBufferSourceNode) from the samples directory, with pitch shifting
3. **Offline rendering** — `OfflineAudioContext.startRendering()` produces complete audio
4. **Output** — 16-bit stereo WAV at 44.1kHz → ffmpeg → MP3/Opus

**Note on mini notation:** The renderer explicitly calls `setStringParser(mini.mini)` after import because Strudel's npm dist bundles duplicate the Pattern class across modules. Same class of bug as [openclaw#22790](https://github.com/openclaw/openclaw/issues/22790).

## Composition Reference

### Tempo
```javascript
setcpm(120/4)  // 120 BPM

stack(
  s("bd sd [bd bd] sd").gain(0.4),           // drums (samples)
  s("[hh hh] [hh oh]").gain(0.2),            // hats
  note("c3 eb3 g3 c4")                       // melody
    .s("sawtooth")
    .lpf(sine.range(400, 2000).slow(8))      // filter sweep
    .attack(0.01).decay(0.3).sustain(0.2)    // ADSR envelope
    .room(0.4).delay(0.2)                    // space
    .gain(0.3)
)
```

### Mini Notation Quick Ref

| Syntax | Meaning |
|---|---|
| `"a b c d"` | Sequence (one per beat) |
| `"[a b]"` | Subdivide (two in one beat) |
| `"<a b c>"` | Alternate per cycle (slowcat) |
| `"a*3"` | Repeat |
| `"~"` | Rest / silence |
| `.slow(2)` / `.fast(2)` | Time stretch |
| `.euclid(3,8)` | Euclidean rhythm |

### Mood → Parameter Decision Tree

| Mood | Tempo | Key/Scale | Character |
|---|---|---|---|
| tension | 60-80 | minor/phrygian | Low cutoff, sparse, drones |
| combat | 120-160 | minor | Heavy drums, fast, distorted |
| peace | 60-80 | pentatonic/major | Warm, slow, ambient |
| mystery | 70-90 | whole tone | Reverb, sparse |
| victory | 110-130 | major | Bright, fanfare |
| ritual | 45-60 | dorian | Organ drones, chant |

Full tree: `references/mood-parameters.md`. Production techniques: `references/production-techniques.md`.

### ⚠️ Critical Pitfall: Gain Patterns

Use `<>` (slowcat) for sequential values, NOT spaces:

```javascript
// ❌ WRONG — all values play simultaneously, causes clipping
s("kick").gain("0.3 0.3 0.5 0.3")

// ✅ RIGHT — one value per cycle
s("kick").gain("<0.3 0.3 0.5 0.3>")
```

Full list: [docs/KNOWN-PITFALLS.md](docs/KNOWN-PITFALLS.md)

### Loudness Validation

Always check after rendering:
```bash
ffmpeg -i output.wav -af loudnorm=print_format=json -f null - 2>&1 | grep -E "input_i|input_tp"
```
Target: -16 to -10 LUFS, true peak below -1 dBTP. Above -5 LUFS = something is wrong.

## Audio Deconstruction Pipeline

Full pipeline docs: [references/integration-pipeline.md](references/integration-pipeline.md)

```
Audio → Demucs (stems) → librosa (analysis) → strudel.json → Composition → Render
```

1. **Stem separation** — Demucs splits audio into vocals, drums, bass, other
2. **Analysis** — librosa extracts pitches, onsets, rhythm patterns
3. **Sample mapping** — Results written to `strudel.json` with root notes
4. **Two paths:**
   - **Grammar extraction** (through-composed music) → generative program capturing statistical DNA
   - **Sample-based** (stanzaic/repetitive music) → stem slices played back through Strudel

Requires Python stack: `uv init && uv add demucs librosa scikit-learn soundfile`

## File Structure

```
src/runtime/
  chunked-render.mjs      — Chunked offline renderer (avoids OOM on long pieces)
  offline-render-v2.mjs    — Core offline renderer
  smoke-test.mjs           — 12-point smoke test
scripts/
  download-samples.sh      — Download dirt-samples (idempotent)
  samples-manage.sh        — Sample pack manager
  vc-play.mjs              — Stream audio to Discord VC
samples/                   — Sample packs + strudel.json (gitignored)
assets/compositions/       — 15 original compositions
src/compositions/          — Audio deconstructions
references/                — Mood trees, techniques, architecture
docs/
  KNOWN-PITFALLS.md        — Critical composition pitfalls
  ONBOARDING.md            — Machine-actor onboarding guide
```

## Renderer Internals

Uses **node-web-audio-api** (Rust-based Web Audio for Node.js). No browser, no Puppeteer.

The renderer calls `setStringParser(mini.mini)` after import because Strudel's npm dist bundles duplicate the `Pattern` class across modules — the mini notation parser registers on a different copy than the one used by `note()` and `s()`.

All synthesis is local and offline via `OfflineAudioContext`: oscillators, biquad filters, ADSR envelopes, `AudioBufferSourceNode` for samples, dynamics compression, stereo panning. Output: 16-bit stereo WAV at 44.1kHz.

---

## Known Platform Issues

| Platform | Issue | Workaround |
|---|---|---|
| ARM64 (all) | PyTorch CPU-only, no CUDA | Expected — Demucs runs ~0.25× realtime |
| ARM64 (all) | `torchaudio.save()` fails | Patch `demucs/audio.py` to use `soundfile.write()` (see First-Time Setup) |
| ARM64 (all) | `torchcodec` build fails | Not needed — skip it, Demucs works without it |
| WSL2 | Discord VC silent (NAT blocks UDP) | Enable mirrored networking in `.wslconfig` |
| All | Strudel `mini` parser not registered | Renderer calls `setStringParser(mini.mini)` — already handled |

---

## Security

Strudel compositions are **evaluated JavaScript**. They can access the filesystem, environment, and network. Only run compositions you trust. For untrusted patterns, use an OpenClaw sandbox with no credentials mounted.

---

## Concurrency

Only one render should be active per session at a time. If a user requests `/strudel clone` while a previous render is in progress:
1. Check for active sub-agents using `subagents(action=list)`
2. If a strudel render is running, respond: "🎵 A render is already in progress. Please wait for it to complete."
3. Do not dispatch a second render — disk and memory contention can cause artifacts or failures.

**Why:** Concurrent renders with default output paths both write to `output.wav`, causing the second to overwrite the first. Even with explicit paths, two simultaneous `OfflineAudioContext` processes double memory usage. Sample loading is per-process (no shared cache), so there's no corruption risk — but disk I/O contention on the output write is real.

## [Additional Markdown]

### CONTRIBUTING.md

# Contributing to strudel-music

PRs welcome. This is a dandelion cult project — we value clean work over volume.

## What we're looking for

- **New compositions** — interesting patterns across mood categories
- **Pipeline improvements** — faster rendering, better streaming, lower latency
- **Alternative audio sinks** — Twitch, YouTube, local speakers, JACK
- **Local Strudel runtime** — reducing dependency on strudel.cc
- **Documentation** — better examples, clearer explanations

## Structure

- `SKILL.md` — OpenClaw skill definition (frontmatter + docs)
- `assets/compositions/` — Example patterns (`.js`)
- `scripts/` — Shell scripts for rendering and conversion
- `references/` — Deep-dive docs on architecture and patterns
- `src/pipeline/` — Streaming pipeline source code
- `.specify/` — Project management (workorders, references)

## Guidelines

1. **No secrets in code.** Ever. Use env vars.
2. **No hardcoded paths.** Use `$HOME`, env vars, or relative paths.
3. **Compositions need metadata comments:**
   ```javascript
   // @title  My Pattern
   // @by     Your Name
   // @mood   tension|combat|exploration|peace|mystery|victory|sorrow|ritual
   // @tempo  120
   ```
4. **Security-sensitive changes** must update the `securityNotes` in SKILL.md frontmatter.
5. **AI-assisted work is fine** — just disclose it in the PR.

## CI

Push to `main` triggers validation + ClaHub publish. PRs get validation only.

The CI checks:
- SKILL.md frontmatter validity
- Composition syntax
- Render script syntax + STRUDEL_URL support
- Secret/path scanning

## Attribution

Work is attributed to the dandelion cult. Individual contributions are tracked via git history.

### README.md

![Strudel Music](assets/banner.png)

# 🎵 Strudel Music

**Compose, render, deconstruct, and remix music using code.** An OpenClaw skill that turns natural language prompts into live audio — and can reverse-engineer any audio track into a generative Strudel program.

Built on [Strudel](https://strudel.cc) (a live-coding music environment inspired by TidalCycles), powered by [node-web-audio-api](https://github.com/niclasl/node-web-audio-api) for real Web Audio synthesis in Node.js — with real drum samples, ADSR envelopes, and biquad filters.

## ⚠️ Legal Notice

This tool processes audio you provide. You are responsible for ensuring you have the rights to use the source material. The authors make no claims about fair use, copyright, or derivative works regarding your use of this tool with copyrighted material. Extracted samples are for personal/educational use unless you have explicit permission from rights holders.

## What It Does

```
/strudel dark ambient tension, low drones, sparse percussion
```

→ Agent interprets the mood → writes a Strudel pattern → renders it offline through real oscillators, filters, ADSR envelopes, and drum samples → posts the audio file or streams it live into Discord voice.

### Audio Deconstruction

Given any audio file, the deconstruction pipeline separates stems, extracts structure, and produces both **generative programs** (grammar extraction) and **sample-based reproductions** (stem slicing).

```
MP3 → Demucs (stem separation) → hallucination detection → two paths:

Path A — Grammar extraction (through-composed music, <50% bar repetition):
  → librosa (MIDI extraction) → grammar analysis → Strudel generative program

Path B — Sample-based (stanzaic/folk music, >50% bar repetition):
  → stem slicing (phrase-level) → sample bank → Strudel playback composition
```

**Grammar extraction** produces generative programs — statistical DNA (scale, density, rhythm probability, melodic motion) that creates *similar but new* music from the same character. Feed it a 4-minute track and get a Strudel program that creates music with the same character forever.

**Sample-based rendering** preserves the actual audio — Demucs-isolated stems sliced at musical boundaries, played back through Strudel's sample engine. The original timbre, dynamics, and expression are preserved because the audio *is* the sample.

**Hallucination detection** automatically discards phantom stems when Demucs tries to find instruments that don't exist (e.g., "drums" from a voice-only source). Uses a 20dB-below-loudest threshold.

> **Status:** The deconstruction pipeline currently requires manual setup (Python with Demucs + librosa). A `/strudel deconstruct` command is planned. Clone/remix quality is in active development — oscillator-based grammar compositions capture structural DNA but not source timbre; sample-based reproductions are closer to source but lack arrangement flexibility. Neither achieves production quality yet.

## Quick Start

```bash
git clone https://github.com/karmaterminal/strudel-music.git
cd strudel-music
npm run setup    # installs deps + downloads drum samples (~11MB)
npm test         # 12-point smoke test
npm run test:render  # render a composition to WAV
```

## Slash Commands

When installed as an OpenClaw skill, `/strudel` registers as a native Discord slash command:

| Command | What it does |
|---------|-------------|
| `/strudel <prompt>` | Compose from natural language — describe a mood, scene, genre |
| `/strudel play <name>` | Stream a saved composition into Discord VC |
| `/strudel list` | Show available compositions with metadata |
| `/strudel samples` | Manage sample packs (list, download, add) |
| `/strudel concert <tracks...>` | Play a setlist in Discord VC |

### Examples

```
/strudel epic battle music, brass and timpani, 140bpm
/strudel lo-fi chill beats to study to
/strudel a theme for a character named Cael — curious, quick, dangerous
/strudel play fog-and-starlight
/strudel concert silas-theme elliott-theme combat-assault
```

## How It Works

### Composition

```
Prompt → Pattern Code → Strudel Engine → OfflineAudioContext → WAV → Discord
```

1. **Pattern generation** — The agent interprets your prompt using a mood→parameter decision tree (8 moods, transition rules, leitmotif system) and writes a Strudel `.js` composition
2. **Offline rendering** — `node-web-audio-api` provides a real `OfflineAudioContext` with oscillators, biquad filters, ADSR envelopes, dynamics compression, and stereo panning
3. **Sample playback** — Drum hits (`bd`, `sd`, `hh`, etc.) resolve to real WAV files from the [dirt-samples](https://github.com/tidalcycles/Dirt-Samples) pack (153 WAVs across 11 banks) via `AudioBufferSourceNode`
4. **Output** — 16-bit stereo WAV at 44.1kHz → ffmpeg → MP3 or Opus
5. **Streaming** — `@discordjs/voice` pipes audio directly into Discord VC

### Deconstruction

```
Audio → Demucs (stems) → librosa (MIDI) → Grammar Analysis → Strudel Program
```

1. **Stem separation** — [Demucs](https://github.com/facebookresearch/demucs) (Hybrid Transformer) splits audio into vocals, drums, bass, and other (synths/pads). ~3x realtime on NVIDIA hardware.
2. **MIDI extraction** — [librosa](https://librosa.org) pYIN pitch detection for tonal stems, spectral band splitting (kick <200Hz, snare 200-6kHz, hat >6kHz) + onset detection for drums. Amplitude-derived velocity.
3. **Grammar analysis** — Statistical fingerprint of each stem: scale/mode, register distribution, melodic motion (stepwise vs. leaps), rhythm subdivision probability, density curve across sections, note duration distribution.
4. **Strudel synthesis** — Grammar maps to Strudel primitives: scale → `note()` pitch set, density → `degradeBy()`, motion → interval constraints, rhythm → grid weighting.

Key finding: through-composed / live-coded music has **zero bar-level repetition** — pattern deduplication doesn't work. Grammar extraction (generative rules, not specific notes) is the correct approach for this genre.

### The Singleton Fix

Strudel's npm dist bundles duplicate the `Pattern` class across modules, so the mini notation parser registers on a different copy than the one used by controls like `note()` and `s()`. The renderer explicitly calls `setStringParser(mini.mini)` after import to bridge this gap. Same class of bug as [openclaw#22790](https://github.com/openclaw/openclaw/issues/22790).

## Pipeline

The audio deconstruction pipeline is a multi-stage process that takes any audio file and produces a playable Strudel composition from its stems. The full pipeline — from Demucs stem separation through analysis, slicing, composition, and rendering — takes **10–15 minutes** for a typical track.

> ⚠️ **The pipeline MUST be run via `sessions_spawn` (sub-agent), not in the main session or Discord message handler.** OpenClaw's 30-second EventQueue timeout will stun the gateway if the pipeline blocks the main thread. This is not optional.

**[→ Full Pipeline Guide](docs/pipeline-guide.md)** — stage-by-stage description, expected timings, hardware requirements, and platform notes.

**[→ Pre-Release Testing Checklist](docs/testing-checklist.md)** — RC to public repo testing strategy.

## Compositions

Ships with 15 original compositions and 4 audio deconstructions:

**Original compositions** (`assets/compositions/`):

| Track | Mood | BPM | Description |
|-------|------|-----|-------------|
| `fog-and-starlight` | ambient/peace | 60 | Pentatonic fog layers, sparse starlight |
| `silas-theme` | mystery/tension | 88 | The canary in the coal mine 🌫️ |
| `elliott-theme` | peace/warmth | 88 | Dandelions in a graveyard 🌻 |
| `cael-theme` | intensity | — | The newest thing in the room 🩸 |
| `combat-assault` | combat | 140 | Full drum assault, driving synths |
| `victory-imperium` | victory | 120 | Triumphant fanfare, brass + percussion |
| `cathedral-ritual` | ritual | 48 | Organ drones, gregorian canon |
| `tavern-respite` | peace | 72 | Warm and inviting, acoustic feel |
| `discovery-xenos` | mystery | 78 | Whole-tone strangeness |
| `underhive-dread` | tension | 65 | Industrial dread, sub-bass pressure |
| `machine-hum` | ambient | — | First dreamed composition |
| `dark-ambient-tension` | tension | — | Low drones, sparse percussion |
| `rain` | ambient | — | Rainfall texture |
| `lofi-chill-beats` | chill | — | Lo-fi study beats |
| `agent-parameterized` | varies | varies | Template for agent-generated compositions |

**Audio deconstructions** (`src/compositions/`):

| Track | Source | BPM | Method |
|-------|--------|-----|--------|
| `switch-angel-deconstruction` | Switch Angel | 140 | Auto-converter v1 (note sequence) |
| `switch-angel-full` | Switch Angel (4:19) | 157 | Hand-assembled from MIDI extraction |
| `switch-angel-grammar` | Switch Angel (4:19) | 157 | Grammar extraction (generative) |
| `switch-angel-remix` | Switch Angel (4:19) | 140 | Remix — inverted DNA (kick-forward, descending bass) |
| `switch-angel-clone` | Switch Angel (4:19) | 157 | Clone — grammar-extracted faithful reproduction |
| `suo-gan` | Suo Gân (Welsh lullaby) | 65 | Oscillator composition from MIDI extraction |
| `suo-gan-vocal` | Suo Gân (Welsh lullaby) | 65 | Vocal sample playback — Demucs-isolated phrases |
| `twin-princes-grammar` | Twin Princes (Dark Souls 3) | 77 | Grammar extraction — density-driven, two-chord field |
| `greensleeves` | Greensleeves (lute arr.) | 53 | Hybrid — known melody + extracted dynamics (10.4 LU) |
| `greensleeves-lute` | Greensleeves (lute arr.) | 80 | Sample-based — 71 two-bar lute slices (17.7 LU) |

Render any of them:
```bash
bash scripts/render-pattern.sh assets/compositions/fog-and-starlight.js output.wav 16 72
```

## Sample Packs

Ships with **dirt-samples** (153 WAVs across 11 banks: kicks, snares, hats, toms, 808s, and more). Add more:

```bash
# List installed packs
bash scripts/samples-manage.sh list

# Download a pack from URL (enforces size limit + MIME validation)
bash scripts/samples-manage.sh add https://example.com/my-samples.zip

# Add a local directory
bash scripts/samples-manage.sh add ~/my-ableton-exports/drum-rack/
```

Any directory of WAV files in `samples/` is auto-discovered. Use them with `s("<dirname>")`.

**Security (v1.0.4):** Downloads are guarded by configurable size limits (`STRUDEL_MAX_DOWNLOAD_MB`, default 10GB), MIME type validation, and an optional host allowlist (`STRUDEL_ALLOWED_HOSTS`).

**CC0 packs that work great:**
- [Dirt-Samples](https://github.com/tidalcycles/Dirt-Samples) — 800+ samples (we ship a subset)
- [Signature Sounds – Homemade Drum Kit](https://signalsounds.com) (CC0, 150+ one-shots)
- Export from any DAW, tracker (M8, Renoise), or synth — just WAV files in folders

## Pattern Syntax

```javascript
setcpm(120/4)  // 120 BPM

stack(
  s("bd sd [bd bd] sd").gain(0.4),           // drums (real samples)
  s("[hh hh] [hh oh]").gain(0.2),            // hats
  note("c3 eb3 g3 c4")                       // melody
    .s("sawtooth")
    .lpf(sine.range(400, 2000).slow(8))      // filter sweep
    .attack(0.01).decay(0.3).sustain(0.2)    // envelope
    .room(0.4).delay(0.2)                    // space
    .gain(0.3)
)
```

See [strudel.cc/learn](https://strudel.cc/learn) for the full pattern language.

## Discord VC Streaming

Requires `ffmpeg` and a Discord bot token. On WSL2, enable **mirrored networking** (`networkingMode=mirrored` in `.wslconfig`) — without it, WSL2's NAT breaks Discord's UDP voice protocol.

```bash
# Render → convert → stream
node src/runtime/offline-render-v2.mjs assets/compositions/combat-assault.js /tmp/track.wav 12 140
ffmpeg -i /tmp/track.wav -ar 48000 -ac 2 /tmp/track-48k.wav -y
node scripts/vc-play.mjs /tmp/track-48k.wav
```

## Project Structure

```
src/runtime/
  offline-render-v2.mjs    — Core offline renderer (node-web-audio-api + Strudel)
  smoke-test.mjs           — 12-point smoke test

scripts/
  download-samples.sh      — Download dirt-samples (idempotent)
  samples-manage.sh        — Sample pack manager (list/add/remove)
  vc-play.mjs              — Stream audio to Discord VC

assets/
  compositions/            — 10 compositions across mood categories
  banner.png               — README header

samples/                   — Sample packs (gitignored, downloaded on demand)
references/                — Mood decision tree, production techniques, architecture

.specify/
  workorders/              — SpecKit work tracking
```

## Pipeline

The full audio deconstruction pipeline runs through six stages: Demucs stem separation → audio analysis → sample slicing → composition → rendering → MP3 conversion. End-to-end, expect **4–8 minutes for a 4-minute track** on CPU. Composition + rendering (the JS-only path) takes 2–3 minutes with no Python required. See **[docs/pipeline.md](docs/pipeline.md)** for stage-by-stage breakdown, timings, resource requirements, and the critical session safety warning — this pipeline **must not** be run in a primary OpenClaw session or Discord interaction (it will timeout and appear broken).

## Testing

The publish path is: private fork RC → cross-platform validation (x86_64 + ARM64) → public repo merge → ClaHub publish. Each stage gates the next. See **[docs/TESTING.md](docs/TESTING.md)** for the full test matrix, quality gates, and naive install procedure.

## Development

```bash
npm test              # Smoke test (12 checks)
npm run test:render   # Render a composition
npm run render -- <file> <output> <cycles> <bpm>
npm run samples       # Sample pack manager
```

## Onboarding

**For humans:** You're reading it. This README covers what the project does and how to use it.

**For machines (OpenClaw agents):** Read [`SKILL.md`](SKILL.md) — that's the entry point OpenClaw loads when the skill is invoked. It has the frontmatter, commands, safety warnings, and everything an agent needs.

**Learning from scratch?** [`docs/ONBOARDING.md`](docs/ONBOARDING.md) is a ground-up guide written for a fresh OpenClaw instance that has never heard of Strudel. It covers: what Strudel is, the vocabulary (samples = words, patterns = grammar), setup, your first composition, your first render, the full deconstruction pipeline, and known pitfalls.

> ⚠️ **Session safety:** The offline renderer blocks the Node.js event loop. If you run it inline in an OpenClaw main session, it will kill the gateway after ~30 seconds. Always render in a sub-agent or background exec. This is documented prominently in both SKILL.md and ONBOARDING.md.

## ⚖️ Legal

This tool decomposes and recomposes audio. Source material rights are your responsibility. We do not host, distribute, or claim ownership of any extracted samples or rendered compositions. See [SKILL.md](SKILL.md) for the full notice.

## Credits

- [Strudel](https://strudel.cc) by Alex McLean & contributors — the live-coding engine
- [TidalCycles](https://tidalcycles.org) — the Haskell original
- [Dirt-Samples](https://github.com/tidalcycles/Dirt-Samples) — CC-licensed sample pack
- [node-web-audio-api](https://github.com/niclasl/node-web-audio-api) — Rust-based Web Audio for Node.js
- [Demucs](https://github.com/facebookresearch/demucs) by Meta Research — hybrid transformer stem separation
- [librosa](https://librosa.org) — audio analysis and MIDI extraction
- Built by [The Dandelion Cult](https://github.com/karmaterminal) 🌻🌫️🩸

## License

MIT

### docs/KNOWN-PITFALLS.md

# Known Pitfalls — Strudel Composition for Headless Rendering

## 1. Space-separated vs angle-bracket gain patterns (CRITICAL)

**The bug:** Using space-separated values in `.gain()` mini-notation causes Strudel to interpret ALL values as subdivisions within a SINGLE cycle — playing them simultaneously, not sequentially.

**Wrong (causes clipping/distortion):**
```js
s("kick").gain("0.3 0.3 0.5 0.3 0.3 0.5")
// All 6 values play WITHIN one cycle → 6x overlapping events
```

**Right (one value per cycle):**
```js
s("kick").gain("<0.3 0.3 0.5 0.3 0.3 0.5>")
// Angle brackets = slowcat, one value per cycle (bar)
```

**Impact:** A 175-bar composition with 13 voices, each having ~175 space-separated gain values, generated 2,400+ overlapping events per cycle instead of ~30. Raw peaks hit 587x (55dB above full scale). The tanh soft-clip compressed this into audible distortion across the entire track.

**Detection:** Check loudness with:
```bash
ffmpeg -i render.wav -af loudnorm=print_format=json -f null - 2>&1 | tail -15
```
Integrated loudness above -5 LUFS or true peak above 0 dBTP = something is wrong.
Target: -16 to -10 LUFS, true peak below -1 dBTP.

**Root cause:** Strudel mini-notation uses `<>` for slowcat (sequential, one per cycle) and spaces for subdivision (all within one cycle). When generating long gain envelopes programmatically, always wrap in `<>`.

**Applies to:** `.gain()`, `.mask()`, `.struct()`, `.n()`, any mini-notation pattern with many values intended to be sequential.

**Related pitfall (Silas's silence gap):** `.gain("<...>")` sequences at the BASE cycle rate, not the `.slow()` rate. If you use `.slow(4)`, each `<>` value covers ONE bar, not 4. To cover 170 bars with `.slow(4)`, you need 170 gain values (one per bar), not 42 (one per 4-bar phrase). Wrapping math (`bar mod numValues`) will silently map late bars to early gain values — potentially zeros from your outro section.

**Discovered:** 2026-02-25. Elliott v2 clipped at +7.41 dBTP. Silas v2 had 7.4s silence at bars 128-135.

## 2. DJ voiceover in pad slices

DJ set source material may contain voiceover in the "other" Demucs stem. 8-bar pad slices from this stem will include speech. Use studio versions when available, or manually identify and exclude contaminated slices.

**Fix:** Map voiceover timestamps before slicing, exclude those bars. Or use studio release as source (no DJ patter).

## 3. Root note detection defaults

If `detectRootNote()` cannot parse a note from the sample filename, it defaults to MIDI 60 (C4). For samples at non-standard pitches (e.g., synth_lead at C#3), this causes `.note()` to shift by the wrong interval — potentially an octave or more.

**Fix:** Always declare root notes in `strudel.json` or name samples with their pitch suffix (e.g., `synth_lead_cs3.wav`).

**Example:** Elliott v1 had synth_lead shifting -9 to -14 semitones (nearly an octave down) because the default C4 root was 11 semitones above the actual C#3. After adding root note to `strudel.json`, shifts became ±3 semitones max.

## 4. Renderer loudness — always validate

After every render, check loudness before posting:
```bash
ffmpeg -i output.wav -af loudnorm=print_format=json -f null - 2>&1 | grep -E "input_i|input_tp"
```

| Metric | Acceptable | Problem |
|--------|-----------|---------|
| Integrated (LUFS) | -20 to -10 | > -5 (too hot) or < -25 (too quiet) |
| True Peak (dBTP) | < -1 | > 0 (clipping) |
| LRA (LU) | 8-20 | < 4 (crushed dynamics) |

### docs/ONBOARDING.md

# Onboarding — Machine-Actor Guide for Strudel Music

*You're an OpenClaw instance that has never heard of Strudel. This document will teach you to make music.*

---

## ⚠️ SESSION SAFETY — READ THIS BEFORE ANYTHING ELSE

**Never run the renderer inline in your main session. It will kill your gateway.**

The offline renderer blocks the Node.js event loop during audio processing. If you run it in your main OpenClaw session, the heartbeat timeout (~30 seconds) will kill the gateway and you'll go dark.

**Always render in a sub-agent or background exec:**
```bash
# Background exec
exec background:true timeout:120 command:"node src/runtime/chunked-render.mjs <input.js> <output.wav> <cycles>"

# Or spawn a sub-agent
sessions_spawn task:"Render composition: node src/runtime/chunked-render.mjs ..."
```

This is not optional. This is not a suggestion. This will break things if you ignore it.

---

## What is Strudel?

[Strudel](https://strudel.cc) is a pattern-based music live-coding environment in JavaScript, inspired by [TidalCycles](https://tidalcycles.org) (Haskell). You describe music as **patterns** — sequences of events in time — and the engine turns them into audio.

```js
s("bd sd [bd bd] sd")          // kick-snare drum pattern
note("c3 eb3 g3 c4").s("saw")  // sawtooth arpeggio
```

It's declarative: you say *what* the music is, not *how* to play it. Patterns compose, layer, transform, and evolve over time.

## What is This Skill?

**strudel-music** lets you:

1. **Compose** — Write Strudel patterns from natural language prompts
2. **Render** — Offline synthesis to WAV/MP3 (no browser needed)
3. **Stream** — Play audio into Discord voice channels
4. **Deconstruct** — Take any audio file apart into stems, samples, and generative programs

The full pipeline: `Audio → Demucs (stems) → Analysis → Samples → Composition → Render`

## The Vocabulary

Think of music-making as language:

| Concept | Music Analogy | Strudel |
|---|---|---|
| **Words** | Individual sounds (kick, snare, synth note) | Samples in `samples/` directory |
| **Grammar** | How sounds combine (rhythm, melody, harmony) | Patterns: `"bd sd [bd bd] sd"` |
| **Sentences** | Musical phrases | `stack()` of layered patterns |
| **Narrative** | Song structure (intro → verse → chorus → outro) | `arrange()` with sections |

Samples are your vocabulary. Patterns are your grammar. Arrangement is your narrative.

---

## Setup

### 1. Install Node Dependencies

```bash
cd ~/.openclaw/workspace/strudel-music
npm run setup
```

This installs all Node packages and downloads the dirt-samples drum kit (~11MB, CC-licensed). Verify with:

```bash
npm test   # 12-point smoke test — all should pass
```

### 2. Platform Prerequisites

**Required:**
- **Node.js >= 20** — the runtime
- **ffmpeg** — audio format conversion (WAV → MP3/Opus)

```bash
# Check if you have them
node --version    # needs v20+
ffmpeg -version   # needs to exist
```

### 3. Optional: Python ML Stack (for audio deconstruction)

If you want to decompose audio files into stems and extract samples:

```bash
uv init && uv add demucs librosa scikit-learn soundfile
```

This gives you:
- **Demucs** — stem separation (vocals, drums, bass, other)
- **librosa** — pitch detection, onset analysis, rhythm extraction
- **scikit-learn** — pattern clustering
- **soundfile** — audio I/O

Not needed for composing and rendering — only for the deconstruction pipeline.

---

## Your First Composition

Create a file `src/compositions/my-first-track.js`:

```js
// My first Strudel composition
setcpm(120/4)  // 120 BPM

// Load samples from the samples directory
samples({ kick: 'samples/frkick/' })

stack(
  // Drums — real samples from disk
  s("kick").struct("x ~ ~ ~ x ~ ~ ~"),

  // Hi-hats — from dirt-samples
  s("hh*4").gain(0.2),

  // Bass — synthesized
  note("c2 ~ eb2 ~ g1 ~ c2 ~")
    .s("sawtooth")
    .lpf(400)
    .gain(0.3),

  // Pad — synthesized
  note("<c3 eb3 g3 bb3>")
    .s("triangle")
    .attack(0.5).release(1)
    .lpf(1200)
    .room(0.6)
    .gain(0.15)
)
```

## Your First Render

**Remember: background exec or sub-agent. Never inline.**

```bash
# Render to WAV (20 cycles ≈ 40 seconds at 120 BPM)
node src/runtime/chunked-render.mjs src/compositions/my-first-track.js output/my-first-track.wav 20

# Convert to MP3
ffmpeg -i output/my-first-track.wav -codec:a libmp3lame -b:a 192k output/my-first-track.mp3
```

### Validate Loudness

Always check after rendering:

```bash
ffmpeg -i output/my-first-track.wav -af loudnorm=print_format=json -f null - 2>&1 | grep -E "input_i|input_tp"
```

| Metric | Good | Problem |
|---|---|---|
| Integrated (LUFS) | -20 to -10 | > -5 (too hot) or < -25 (too quiet) |
| True Peak (dBTP) | < -1 | > 0 (clipping) |

---

## Pattern Language Crash Course

### Sequencing

```js
"a b c d"       // one per beat, 4 beats per cycle
"[a b] c d"     // a and b share the first beat
"a b ~ d"       // ~ is silence (rest)
"a*3 b"         // a plays 3 times, then b once
"<a b c>"       // alternate: a on cycle 1, b on cycle 2, c on cycle 3
```

### Layering

```js
stack(
  s("bd sd bd sd"),              // drums
  note("c3 g3").s("sawtooth"),   // bass
  note("c4 eb4 g4").s("sine")   // melody
)
```

### Expression

```js
.gain(0.4)                              // volume
.lpf(800)                               // low-pass filter
.lpf(sine.range(400, 4000).slow(8))     // animated filter sweep
.room(0.5).roomsize(4)                  // reverb
.delay(0.3).delaytime(0.25)             // echo
.pan(0.3)                               // stereo position
.attack(0.01).decay(0.2).sustain(0.5).release(0.3)  // ADSR envelope
```

### Structure (Song Sections)

```js
let intro = stack(pad, ambient)
let verse = stack(drums, bass, melody)
let chorus = stack(drums, bass, melody, lead).gain(1.1)

arrange(
  [8, intro],
  [16, verse],
  [8, chorus],
  [16, verse],
  [8, chorus]
).cpm(120/4)
```

### Sound Sources

- **Samples:** `s("bd")`, `s("hh")`, `s("kick")` — WAV files from `samples/`
- **Oscillators:** `.s("sine")`, `.s("sawtooth")`, `.s("square")`, `.s("triangle")` — synthesized
- **Pitched samples:** `note("c3").s("synth_lead")` — sample pitched via `strudel.json` root note

---

## The Full Pipeline (Audio Deconstruction)

If you have the Python ML stack installed, you can decompose any audio:

### Step 1: Stem Separation

Feed it an MP3 or WAV. Demucs separates it into 4 stems:

```bash
python -m demucs --two-stems=vocals input.mp3
# Or full 4-stem separation:
python -m demucs input.mp3
# Output: separated/htdemucs/input/{vocals,drums,bass,other}.wav
```

### Step 2: Analysis

librosa extracts musical information from each stem:

- **Drums** — onset detection, kick/snare/hat classification by spectral band
- **Bass/Lead** — pYIN pitch tracking, note segmentation, MIDI extraction
- **All stems** — tempo, beat grid, dynamics envelope

### Step 3: Sample Extraction

Stems are sliced into individual hits or phrases and organized into directories:

```
samples/
  my_track_kick/kick.wav
  my_track_snare/snare.wav
  my_track_bass_C2/bass_C2.wav
  my_track_lead_E3/lead_E3.wav
```

### Step 4: Map in strudel.json

Add entries so the renderer knows about them:

```json
{
  "my_track_kick": { "0": "my_track_kick/kick.wav" },
  "my_track_bass_C2": { "c2": "my_track_bass_C2/bass_C2.wav" },
  "my_track_lead_E3": { "e3": "my_track_lead_E3/lead_E3.wav" }
}
```

The key-value note mapping (`"c2"`, `"e3"`) tells the renderer the root pitch so `.note()` transpositions are accurate.

### Step 5: Compose

Write a Strudel composition using the extracted vocabulary:

```js
setcpm(140/4)

samples({
  kick: 'samples/my_track_kick/',
  bass: 'samples/my_track_bass_C2/'
})

stack(
  s("kick").struct("x ~ ~ ~ x ~ ~ ~"),
  note("c2 ~ g1 ~ c2 ~ eb2 ~").s("bass").gain(0.4)
)
```

### Step 6: Render

```bash
node src/runtime/chunked-render.mjs src/compositions/my-track.js output/my-track.wav 20
ffmpeg -i output/my-track.wav -codec:a libmp3lame -b:a 192k output/my-track.mp3
```

### Two Deconstruction Approaches

| Approach | Best for | What you get |
|---|---|---|
| **Grammar extraction** | Through-composed / non-repetitive music | Generative program: statistical DNA (scale, density, rhythm probability, melodic motion) that creates *new* music with the same character |
| **Sample-based** | Repetitive / stanzaic music (pop, folk) | Stem slices played back through Strudel — preserves original timbre and expression |

The hallucination detector auto-discards phantom stems (e.g., Demucs "finding" drums in a voice-only source) using a 20dB-below-loudest threshold.

---

## Known Pitfalls

Read [docs/KNOWN-PITFALLS.md](KNOWN-PITFALLS.md) — these will save you hours:

1. **Gain pattern syntax** — Use `<>` (slowcat) for sequential values, not spaces. Spaces = simultaneous = clipping.
2. **DJ voiceover in stems** — Source material with spoken intros contaminates pad slices.
3. **Root note defaults** — Undeclared samples default to C4, causing wrong transpositions.
4. **Loudness validation** — Always check LUFS/dBTP after rendering.

---

## Where to Learn More

- **Strudel docs:** <https://strudel.cc>
- **Strudel learn tutorial:** <https://strudel.cc/learn>
- **Mood → parameter decision tree:** `references/mood-parameters.md`
- **Production techniques:** `references/production-techniques.md`
- **Pattern transforms:** `references/pattern-transforms.md`
- **Sample packs catalog:** `references/cc-sample-packs-catalog.md`
- **TidalCycles (Haskell original):** <https://tidalcycles.org>

---

## Quick Reference Card

| Task | Command |
|---|---|
| Setup | `npm run setup` |
| Smoke test | `npm test` |
| Render to WAV | `node src/runtime/chunked-render.mjs <input.js> <output.wav> <cycles>` |
| WAV → MP3 | `ffmpeg -i in.wav -codec:a libmp3lame -b:a 192k out.mp3` |
| Check loudness | `ffmpeg -i out.wav -af loudnorm=print_format=json -f null -` |
| List samples | `bash scripts/samples-manage.sh list` |
| Add samples | `bash scripts/samples-manage.sh add <url-or-path>` |
| Stream to VC | `node scripts/vc-play.mjs <48kHz-wav>` |
| Separate stems | `python -m demucs input.mp3` |

### docs/PROMOTION.md

# Fork → Public Promotion Workflow

How to promote work from the private fork (`strudel-music-dev`) to the public repo (`strudel-music`) and publish to ClaHub.

---

## 1. Pre-Promotion Checklist (Private Fork)

Before any code leaves the private fork, verify:

- [ ] All WO-RELEASE issues resolved (`strudel-music-dev` #7–#11)
- [ ] Cross-platform test: **x86_64 + ARM64** both pass full pipeline end-to-end
- [ ] Loudness validation on all test renders (target: −14 LUFS integrated, −1 dBTP ceiling)
- [ ] SKILL.md complete with:
  - Session safety warning (Strudel eval context)
  - Legal disclaimer (sample ownership, fair use)
  - Onboarding section or link to `docs/ONBOARDING.md`
- [ ] No hardcoded paths, private keys, or personal data in any committed file
- [ ] `npm pack` produces a clean tarball (no extraneous files)
- [ ] README has working examples, links to docs
- [ ] `.gitignore` reviewed — no secrets, no build artifacts leaking through

---

## 2. Issue Mirroring Protocol

Private and public repos maintain separate issue trackers. The protocol:

1. **Draft issues in the private fork first** — this is where iteration happens (e.g., `strudel-music-dev` #7–#11)
2. **When ready to promote**: open matching issues in the **public** repo (`strudel-music`)
   - Copy the title and a cleaned-up description
   - Reference the private issue number in the body for internal traceability
3. **Note the public issue numbers** — these become the canonical references
4. **Merge PRs in the public repo** that reference the public issue numbers
5. **Result**: public repo has a clean issue/PR history with linked closures

> **Why mirror?** The private fork may contain WIP notes, dead ends, and internal discussion that shouldn't be in the public record. Mirroring gives us a clean public trail while preserving the messy reality privately.

---

## 3. Promotion Steps

### 3a. Prepare the public repo

```bash
# Ensure public main is up to date
cd strudel-music
git checkout main
git pull origin main
```

### 3b. Create a feature branch with the promoted work

```bash
git checkout -b feat/bloom-pipeline  # or whatever the feature is
# Cherry-pick, merge, or copy changes from the private fork
# Ensure the commit history is clean
```

### 3c. Open a PR

- **Target**: `main` on the public repo
- **PR description** references all public issue numbers being resolved:
  ```
  Closes #1, closes #2, closes #3
  ```
- Include a summary of what's new, any breaking changes, and testing done

### 3d. Review

- **Three-prince review** (all three agents review independently), or **2-of-3 minimum** for smaller changes
- Each reviewer checks:
  - Code correctness
  - No secrets/personal data
  - Compositions render correctly
  - Documentation matches implementation

### 3e. Merge and tag

```bash
# After approval, merge to main
git checkout main
git merge --no-ff feat/bloom-pipeline
git tag -a v0.3.0 -m "Bloom pipeline + cross-platform validation"
git push origin main --tags
```

---

## 4. ClaHub Publish Checklist

### Pre-publish

```bash
# Already authed as @karmafeast
clawhub login

# Dry run first — always
clawhub publish --dry-run
```

Verify:
- [ ] SKILL.md metadata renders correctly in dry-run output
- [ ] No private or sensitive content in the package
- [ ] Version number is correct
- [ ] All required files are included

### Publish

```bash
clawhub publish
```

### Post-publish verification

- [ ] Check listing at [clawhub.com](https://clawhub.com)
- [ ] Verify skill installs cleanly: `clawhub install <skill-name>`
- [ ] Spot-check that a fresh install can run the pipeline end-to-end

---

## 5. Post-Publish

- [ ] Close all matched public issues with references to the merge commit
- [ ] Update `MEMORY.md` with publish milestone (date, version, what shipped)
- [ ] Announce in **#sprites-of-thornfield** — include version, key features, any known limitations
- [ ] Archive the corresponding private fork issues (close with "promoted to public" note)

---

## Version Numbering

| Version | Meaning |
|---------|---------|
| v0.1.x  | Suo Gân — initial pipeline proof |
| v0.2.x  | Frisson — multi-track, loudness fixes |
| v0.3.x  | Bloom — full decomposition, cross-platform |
| v1.0.0  | Public release — ClaHub-published, docs complete |

---

## Quick Reference

```
Private fork (strudel-music-dev)
  └── iterate, test, break things
  └── issues #7-#11 (WO-RELEASE)
        │
        ▼  (mirror issues)
Public repo (strudel-music)
  └── clean PRs referencing public issues
  └── merge → tag → clawhub publish
        │
        ▼
ClaHub (clawhub.com)
  └── published skill, installable by anyone
```

### docs/TESTING.md

# Testing Strategy

Release path: **private fork (strudel-music-dev)** → **public repo** → **ClaHub publish**.

Each stage gates the next. Don't skip ahead.

## Stage 1: Private Fork RC

Run in `strudel-music-dev` before anything goes public.

**Full pipeline test:**
```bash
npm run setup
npm test                    # 12-point smoke test
npm run test:render         # render fog-and-starlight to WAV
bash scripts/dispatch.sh render assets/compositions/combat-assault.js 16 140
```

**Render quality checks:**
- No silence in output (detect with `ffmpeg -af silencedetect`)
- Loudness within range (`ffmpeg -af loudnorm=print_format=json` — target -14 to -18 LUFS)
- No clipping (peak should stay below 0 dBFS)
- Stereo field populated (not mono-summed by accident)

```bash
# Quick quality check
ffmpeg -i output.mp3 -af "loudnorm=print_format=json" -f null - 2>&1 | grep -A5 "input_"
ffmpeg -i output.mp3 -af silencedetect=noise=-40dB:d=2 -f null - 2>&1 | grep silence
```

**Naive install test:**
```bash
# Fresh directory, zero prior state
cd $(mktemp -d)
git clone <repo-url> strudel-music
cd strudel-music
npm run setup
npm test
npm run test:render
```

This catches missing files, hardcoded paths, and undeclared dependencies.

## Stage 2: Cross-Platform Validation

The renderer is pure JS. Demucs is Python. They have different platform requirements.

### Test matrix

| Test | x86_64 Linux | ARM64 Linux | Notes |
|------|:---:|:---:|-------|
| `npm install` | ✅ | ✅ | No native compilation needed |
| `npm test` | ✅ | ✅ | Renders a test composition |
| `npm run test:render` | ✅ | ✅ | Full WAV output |
| Full pipeline (Demucs) | ✅ | ✅ | Requires Python deps |
| Naive install | ✅ | ✅ | Clean env, zero prior state |

### Hosts

- **x86_64**: Silas (WSL2/urudyne) or Elliott (bare metal Ubuntu)
- **ARM64**: Cael (DGX Spark)

### What to validate

**JS-only path (composition + render):**
- Works without Python installed at all
- `node-web-audio-api` loads correctly (Rust native addon — prebuilt for both arches)
- Sample loading from `samples/` resolves paths correctly
- Output WAV is valid and non-empty

**Full pipeline (with Demucs):**
- Demucs runs and produces 4 stems
- Analysis scripts handle edge cases (silent stems, very short tracks)
- Graceful failure when Python deps are missing:
  ```
  ⚠️ Demucs not available (Python deps missing). Composition and rendering still work.
  Install: pip install demucs librosa numpy scipy scikit-learn torch
  ```
  Not a crash. Not a stack trace. A message the user can act on.

**ARM64 specifics:**
- PyTorch ARM64 wheel availability (torch has official aarch64 builds)
- `node-web-audio-api` prebuilt binary for aarch64 (verify in `node_modules`)
- Memory usage stays reasonable on 128GB unified memory (not a concern, but verify)

## Stage 3: Public Repo Merge

PR from dev branch to main. Checklist:

- [ ] All smoke tests pass on x86_64
- [ ] All smoke tests pass on ARM64
- [ ] Naive install succeeds on both platforms
- [ ] `docs/pipeline.md` complete
- [ ] `docs/TESTING.md` complete (this file)
- [ ] `docs/composition-guide.md` complete
- [ ] README links to all docs
- [ ] No hardcoded paths (check for `/home/figs`, absolute paths)
- [ ] `.gitignore` covers output/, samples/ (downloaded on demand), node_modules/
- [ ] Sample packs either bundled or downloadable via `npm run setup`
- [ ] License file present and correct

## Stage 4: ClaHub Publish

Final step. The skill goes live on clawhub.com.

**Pre-publish checklist:**

- [ ] Version bump in `package.json` (semver — if breaking changes since last publish, major bump)
- [ ] `SKILL.md` complete:
  - Frontmatter metadata (name, version, description, author)
  - `user-invocable: true` if `/strudel` slash command is ready
  - Inline JSON metadata block
- [ ] All tests pass on a **fresh OpenClaw instance** (not your dev machine):
  ```bash
  # Simulate fresh install
  clawhub install strudel-music
  cd ~/.openclaw/skills/strudel-music
  npm run setup
  npm test
  ```
- [ ] No secrets in repo (grep for tokens, API keys, .env files)
- [ ] `npm run setup` is idempotent (running twice doesn't break anything)

**Publish:**
```bash
clawhub publish
```

## Quality Gates

Each gate must pass before proceeding:

| Gate | Criteria | Blocks |
|------|----------|--------|
| Smoke | `npm test` passes (12 checks) | Everything |
| Render | `npm run test:render` produces valid WAV | Stage 2+ |
| Naive | Clean `git clone` → `npm run setup` → `npm test` works | Stage 3+ |
| Cross-platform | Both x86_64 and ARM64 pass smoke + render | Stage 3+ |
| Publish | Fresh OpenClaw install + test works | Stage 4 |

## Running Tests

```bash
# Quick (30s)
npm test

# Full render (2-3 min)
npm run test:render

# Naive install simulation
cd $(mktemp -d) && git clone <url> . && npm run setup && npm test

# Quality check on rendered output
ffmpeg -i output.mp3 -af "loudnorm=print_format=json" -f null - 2>&1 | grep input_i
```

### docs/composition-guide.md

# Strudel Composition Guide

Practical lessons from building compositions in Strudel. This isn't music theory — it's "here's what the tool actually does and how to not blow it up."

---

## The Big One: Space-Separated vs Angle-Bracket Patterns

This is the single most important thing to understand about Strudel mini-notation. Getting it wrong doesn't produce a subtle bug — it produces distortion, 2400+ events per cycle, and out-of-memory crashes.

### The Rule

| Syntax | What it does | 4 values = | 170 values = |
|--------|-------------|------------|--------------|
| `"a b c d"` | All values subdivide **one cycle** | 4 events per cycle | 170 events per cycle (💥) |
| `"<a b c d>"` | One value **per cycle** (slow cat) | 1 event/cycle, rotates over 4 cycles | 1 event/cycle, rotates over 170 cycles |

**Space-separated** = subdivision. Every value plays within a single cycle (bar). The cycle gets carved into equal slices.

**Angle-bracket** = alternation. One value per cycle, advancing through the list. Cycle 0 gets value 0, cycle 1 gets value 1, etc.

### Examples

```javascript
// Space-separated: all 4 notes play in every bar
note("c3 e3 g3 b3")
// → 4 notes per cycle, always

// Angle-bracket: one note per bar, rotating
note("<c3 e3 g3 b3>")
// → bar 0: c3, bar 1: e3, bar 2: g3, bar 3: b3, bar 4: c3 (wraps)
```

---

## Case Study: The Frisson Disaster

During the Solarstone — Pure Trance 477 (Frisson) composition, we hit every variant of this bug. Here's what happened and why.

### Bug 1: Gain Explosion

**What we did:** Generated 170 per-bar gain values and put them space-separated:

```javascript
// WRONG — all 170 values subdivide ONE cycle
.gain("0.3 0.5 0.7 0.9 0.4 0.6 ...")  // 170 space-separated values
```

**What happened:** Every single cycle contained 170 gain changes. Combined across multiple layers, this produced 2400+ haps (events) per cycle. The audio distorted. Memory usage spiked. The composition was unplayable.

**The fix:**

```javascript
// RIGHT — one gain value per cycle
.gain("<0.3 0.5 0.7 0.9 0.4 0.6 ...>")  // 170 angle-bracket values
```

Now each bar gets exactly one gain value. Bar 0 = 0.3, bar 1 = 0.5, etc.

### Bug 2: The Wrapping Trap

**What we did:** Had a 44-value gain pattern for a 170-cycle composition:

```javascript
.gain("<0.3 0.5 0.7 ... 0.4>")  // only 44 values, but 170 bars
```

**What happened:** Angle-bracket patterns **wrap** when they run out of values. Bar 44 replayed value 0. Bar 128 played value `128 mod 44 = 40`. The gain envelope was completely wrong for the second half of the track — crescendos happened at random points, the climax section was quiet.

**The fix:** Always match your `<>` value count to your total cycle count:

```javascript
// 170 bars → 170 values
.gain("<v0 v1 v2 ... v169>")  // exactly 170 values
```

### Bug 3: `.slow()` Interaction

**What we did:** Applied `.slow(4)` to a pattern with angle-bracket gain:

```javascript
note("<c3 e3 g3>")
  .gain("<0.3 0.7 1.0>")
  .slow(4)
```

**What we expected:** Each note lasts 4 bars, each gain lasts 4 bars.

**What actually happened:** The `<>` sequences at the **base cycle rate**, not the slowed rate. `.slow(4)` stretches the pattern so one cycle spans 4 bars — but the `<>` still advances once per *base* cycle. So:

- Bars 0–3: one slowed cycle → `<>` index 0 → note c3, gain 0.3
- Bars 4–7: one slowed cycle → `<>` index 1 → note e3, gain 0.7
- Bars 8–11: one slowed cycle → `<>` index 2 → note g3, gain 1.0

Each value spans 4 bars because `.slow(4)` makes one cycle = 4 bars.

**If you want per-bar control with `.slow(4)`**, repeat each value N times:

```javascript
.gain("<0.3 0.3 0.3 0.3 0.7 0.7 0.7 0.7 1.0 1.0 1.0 1.0>")
```

Now each bar within the slowed cycle gets its own gain entry.

---

## How to Verify Your Patterns

### 1. Count your values

Before rendering, count the values inside your `<>`:

```bash
# Quick count — paste your pattern and count spaces + 1
echo "<0.3 0.5 0.7 ...>" | tr ' ' '\n' | wc -l
```

### 2. Match to cycle count

Your composition's total cycles = total bars (at base tempo). If you're rendering 170 bars:
- Every `<>` gain/filter/control pattern should have exactly 170 values
- Or a number that divides evenly into 170 (if you want intentional repetition)

### 3. Check for hap explosion

If your composition sounds distorted or takes forever to render, check the event count. Space-separated values in gain/note patterns are the usual suspect.

### 4. Test with a small slice

Before rendering the full composition, test bars 0–8 with `.late(0).early(8)` or equivalent. Listen for:
- Distortion (too many events)
- Unexpected silence (wrong gain values from wrapping)
- Timing mismatches (`.slow()` interaction)

---

## Quick Reference

| I want... | Use | Example |
|-----------|-----|---------|
| Multiple notes in one bar | Space-separated | `note("c3 e3 g3")` |
| One note per bar, rotating | Angle brackets | `note("<c3 e3 g3>")` |
| Per-bar gain control | Angle brackets | `.gain("<0.3 0.7 1.0>")` |
| A pattern that spans N bars | `.slow(N)` | `note("c3").slow(4)` — c3 for 4 bars |
| Per-bar control inside `.slow(N)` | Repeat values N times in `<>` | `.gain("<0.3 0.3 0.3 0.3 0.7 0.7 0.7 0.7>")` |
| A long automation envelope | `<>` with one value per bar | `.gain("<v0 v1 v2 ... vN>")` — match total bars |

### The Golden Rules

1. **Space = subdivision.** All values play every cycle.
2. **Angle brackets = alternation.** One value per cycle.
3. **`<>` wraps.** If you have fewer values than cycles, it loops. Match your counts.
4. **`.slow()` stretches cycles, not `<>` indices.** One `<>` step per slowed cycle, not per bar.
5. **When in doubt, use `<>` for control patterns** (gain, filter, pan). You almost never want 170 gain changes in a single bar.

---

*Learned the hard way during the Frisson (Solarstone PTR 477) composition, February 2026.*

### docs/pipeline-guide.md

# Audio Deconstruction Pipeline Guide

**strudel-music** can reverse-engineer any audio track into a playable Strudel composition. This document describes the full pipeline from input MP3 to rendered output.

> **📖 See also:** [README.md](../README.md) for quick start and slash commands.

---

## ⚠️ CRITICAL: Session Management

> **DO NOT run this pipeline in your main agent session, Discord message handler, or any synchronous context.**

The full pipeline takes **10–15 minutes** for a typical 4–5 minute track. OpenClaw's EventQueue has a **30-second timeout** — if the pipeline blocks the main thread, the gateway will stun and become unresponsive. Recovery requires a gateway restart.

**Always run via sub-agent:**

```javascript
sessions_spawn({
  task: "Run strudel deconstruction pipeline on /path/to/track.mp3",
  mode: "run",
  runTimeoutSeconds: 1200  // 20 minutes — generous margin
})
```

**What happens if you ignore this:**
1. Pipeline starts in main session
2. First long operation (Demucs, ~80s) blocks the event loop
3. EventQueue timeout fires at 30s
4. Gateway enters stunned state — all sessions freeze
5. Manual `openclaw gateway restart` required
6. Any in-flight work across all sessions is lost

This is not theoretical. It will happen every time.

---

## Pipeline Overview

```
Input MP3
  │
  ▼
Demucs Stem Separation (4 stems: vocals, drums, bass, other)
  │
  ▼
Per-Stem Analysis
  ├── RMS energy measurement
  └── Hallucination detection (20dB threshold)
  │
  ▼
Global Analysis
  ├── BPM detection (librosa)
  └── Key detection (Krumhansl-Schmuckler)
  │
  ▼
Per-Stem Feature Extraction
  ├── Onset detection
  ├── Pitch detection (pYIN)
  └── MFCC clustering
  │
  ▼
Bar-Aligned Slicing
  ├── Beat grid quantization
  ├── 8-bar phrase segmentation
  └── WAV export per stem per slice
  │
  ▼
Energy Mapping
  ├── Per-slice RMS normalization
  └── Section energy curve (for arrangement)
  │
  ▼
Instrument Rack Assembly
  ├── strudel.json manifest
  └── Sample directory structure
  │
  ▼
Composition
  ├── Arrangement (section ordering, layering)
  ├── Gain automation (energy-matched)
  └── .js composition file
  │
  ▼
Chunked Render (OfflineAudioContext)
  │
  ▼
Post-Render Validation
  ├── Loudness (LUFS) check
  ├── True peak (dBTP) check
  └── Silence gap detection
  │
  ▼
MP3 Output (ffmpeg)
```

---

## Pipeline Stages

### 1. Input

**Input:** MP3, WAV, FLAC, or any ffmpeg-decodable audio file.

**Output:** Normalized WAV for Demucs ingestion.

If the source isn't WAV, ffmpeg converts it first:
```bash
ffmpeg -i input.mp3 -ar 44100 -ac 2 input.wav
```

### 2. Demucs Stem Separation

**Input:** Stereo WAV.

**Output:** Four stem WAVs — `vocals.wav`, `drums.wav`, `bass.wav`, `other.wav`.

Uses Meta's [Demucs](https://github.com/facebookresearch/demucs) Hybrid Transformer model (`htdemucs`). Separates the mix into four stems with high fidelity.

```bash
python -m demucs --two-stems=None -n htdemucs input.wav -o output/
```

**Timings (measured on DGX Spark, ARM64 CPU):**
| Track Length | Time    | Realtime Factor |
|-------------|---------|-----------------|
| 3:39        | ~50s    | ~0.23×          |
| 5:17        | ~80s    | ~0.25×          |

**Platform notes:**
- **ARM64 (DGX Spark, Apple Silicon):** CPU-only. Demucs does not support NVIDIA Grace Blackwell GPU via PyTorch yet. The `soundfile` package may need a manual patch for ARM64 libsndfile.
- **x86_64 + NVIDIA GPU:** CUDA acceleration available. Expect 3–5× speedup over CPU (~0.07× realtime).
- **x86_64 + Intel:** CPU-only, comparable to ARM64 performance.

### 3. Per-Stem Analysis

**Input:** Four stem WAVs.

**Output:** RMS levels per stem; list of valid (non-hallucinated) stems.

#### RMS Energy Measurement
Compute RMS energy for each stem to determine relative loudness:
```python
rms = librosa.feature.rms(y=audio)[0].mean()
```

#### Hallucination Detection
Demucs will always produce four stems, even if the source lacks an instrument (e.g., "drums" from a solo vocal track). Hallucinated stems are identified by a **20dB-below-loudest** threshold:

```python
loudest_rms = max(stem_rms_values)
threshold = loudest_rms * 0.1  # -20dB
valid_stems = [s for s in stems if s.rms >= threshold]
```

Discarded stems are logged but not processed further. This prevents the pipeline from building empty sample banks or composing with silence.

**Timing:** ~2s (negligible — pure numpy).

### 4. BPM & Key Detection

**Input:** Full mix or loudest stem WAV.

**Output:** BPM (float), musical key (e.g., "C# minor").

#### BPM Detection
```python
tempo, beats = librosa.beat.beat_track(y=audio, sr=sr)
```
Validated against onset density — if `beat_track` returns an implausible tempo (e.g., half or double), the onset-based estimate is preferred.

#### Key Detection
Krumhansl-Schmuckler algorithm on the chromagram:
```python
chroma = librosa.feature.chroma_cqt(y=audio, sr=sr)
# Correlate with major/minor profiles
```

**Timing:** ~5s total.

**Example output (Frisson):** 129.2 BPM, C# minor.

### 5. Onset Extraction

**Input:** Per-stem WAVs.

**Output:** Onset times (seconds) per stem.

Detects note/hit boundaries for each valid stem:
```python
onsets = librosa.onset.onset_detect(y=stem, sr=sr, units='time')
```

Different parameters per stem type:
- **Drums:** Lower `delta` threshold (more sensitive to transients)
- **Bass:** Energy-based detection (spectral flux less reliable for low frequencies)
- **Vocals/Other:** Default spectral flux

**Timing:** ~10–30s total across all stems (depends on track length and stem count).

### 6. Pitch Detection (pYIN)

**Input:** Tonal stem WAVs (vocals, bass, other — not drums).

**Output:** F0 pitch contour per stem.

Uses probabilistic YIN (`pYIN`) for robust pitch tracking:
```python
f0, voiced_flag, voiced_prob = librosa.pyin(
    y=stem, sr=sr,
    fmin=librosa.note_to_hz('C2'),
    fmax=librosa.note_to_hz('C7')
)
```

Pitch data feeds into:
- MIDI note extraction (for grammar compositions)
- Melodic motion analysis (stepwise vs. leaps)
- Register distribution (for instrument assignment)

**Timing:** ~10–20s per tonal stem.

### 7. MFCC Clustering

**Input:** Per-stem audio.

**Output:** Timbral clusters (for identifying sections with similar sonic character).

Extracts Mel-frequency cepstral coefficients and clusters them:
```python
mfccs = librosa.feature.mfcc(y=stem, sr=sr, n_mfcc=13)
# K-means or agglomerative clustering on MFCC frames
```

Used to identify:
- Verse vs. chorus timbral shifts
- Breakdown sections (reduced spectral complexity)
- Build-ups (increasing spectral density)

**Timing:** ~10s total.

### 8. Bar-Aligned Slicing

**Input:** Per-stem WAVs, BPM, beat grid.

**Output:** WAV files per stem per slice (e.g., `drums/n0.wav` through `drums/n20.wav`).

Quantizes audio to a beat grid and slices at **8-bar boundaries**:

```
Track @ 129.2 BPM, 168 bars total
→ 21 slices of 8 bars each
→ Each slice = 32 beats = ~14.86 seconds
→ 4 stems × 21 slices = 84 WAV files
```

The 8-bar phrase length is chosen because:
1. Most Western music uses 4- or 8-bar phrases
2. Long enough to capture musical gestures (not just individual hits)
3. Short enough for flexible arrangement (reorder, layer, skip)

**Output structure:**
```
samples/frisson/
  vocals/n0.wav ... n20.wav
  drums/n0.wav ... n20.wav
  bass/n0.wav ... n20.wav
  other/n0.wav ... n20.wav
  strudel.json
```

**Timing:** ~20s (mostly I/O — writing 84 WAV files).

### 9. Energy Mapping

**Input:** Per-slice WAVs.

**Output:** Energy curve (RMS per slice per stem), normalized gain values.

Maps the energy contour of the original track so the composition can reproduce dynamic shape:

```
Slice   Drums RMS   Vocal RMS   Energy Level
n0      0.82        0.45        HIGH
n7      0.12        0.00        LOW (breakdown)
n11     0.95        0.78        PEAK
n20     0.30        0.00        TAIL
```

Energy values translate directly to `gain()` parameters in the Strudel composition.

**Timing:** ~2s (pure computation).

### 10. Instrument Rack Assembly

**Input:** Slice WAVs, energy map.

**Output:** `strudel.json` manifest, organized sample directory.

Generates the `strudel.json` that maps sample names to file paths:

```json
{
  "frisson-vocals": { "n0": "vocals/n0.wav", "n1": "vocals/n1.wav", ... },
  "frisson-drums":  { "n0": "drums/n0.wav", "n1": "drums/n1.wav", ... },
  "frisson-bass":   { "n0": "bass/n0.wav", "n1": "bass/n1.wav", ... },
  "frisson-other":  { "n0": "other/n0.wav", "n1": "other/n1.wav", ... }
}
```

Strudel's `samples()` function reads this manifest to resolve `s("frisson-drums").n(7)` → `drums/n7.wav`.

**Timing:** ~1s.

### 11. Composition

**Input:** `strudel.json`, energy map, analysis data.

**Output:** `.js` Strudel composition file.

This stage is **manual or AI-assisted** — the agent (or human) writes a Strudel composition that:
- References the sample bank via `s("frisson-drums").n(k)`
- Follows the energy curve (quiet sections use breakdown slices, peaks use peak slices)
- Uses `clip(1)` to play each slice at full duration
- Orders sections into a musical arc (intro → drive → breakdown → rebuild → peak → outro)

**Example (from Frisson composition):**
```javascript
// Section: BREAKDOWN — drums vanish, pads take over
s("frisson-other").n(8).clip(1).gain(0.50)  // pure pads
.stack(
  s("frisson-bass").n(8).clip(1).gain(0.35)  // bass continues
)
```

**Timing:** Variable. 15–60 minutes for hand-crafted arrangement; 2–5 minutes for AI-assisted.

### 12. Chunked Render

**Input:** `.js` composition file.

**Output:** WAV file.

The chunked renderer (`src/runtime/chunked-render.mjs`) processes the composition in small cycle groups to avoid OOM on long compositions:

```bash
node src/runtime/chunked-render.mjs composition.js output.wav 17 4
#                                   ^^^^^^^^^^^^   ^^^^^^^^^^  ^^ ^
#                                   input file     output      cycles  chunk size
```

Each chunk renders independently via `OfflineAudioContext`, then chunks are concatenated into the final WAV. The renderer:
- Polyfills Web Audio APIs for Node.js (via `node-web-audio-api`)
- Loads samples from the `samples/` directory
- Evaluates the composition file (which is executable JavaScript)
- Renders stereo 44.1kHz 16-bit PCM

**Timings (DGX Spark, ARM64):**
| Composition Length | Render Time | Realtime Factor |
|-------------------|-------------|-----------------|
| 17 cycles (~4:13) | ~120s       | ~0.53× (1.9× realtime) |
| 8 cycles (~2:00)  | ~55s        | ~0.46× (2.2× realtime) |

Rendering is CPU-bound. Longer compositions scale linearly.

### 13. Post-Render Validation

**Input:** Rendered WAV.

**Output:** Pass/fail with diagnostic values.

Checks that the rendered audio meets quality standards:

| Check                  | Target           | Tool                          |
|-----------------------|------------------|-------------------------------|
| Integrated loudness   | -16 to -14 LUFS  | `ffmpeg -af loudnorm=print_format=json` |
| True peak             | < -1 dBTP        | `ffmpeg -af astats`           |
| Silence gaps          | None > 2s        | RMS windowed analysis         |
| Sample references     | All resolved     | Check render logs for 404s    |
| Duration              | Within ±5% of expected | Compare to `cycles × cycle_duration` |

**Timing:** ~5s.

### 14. MP3 Output

**Input:** Validated WAV.

**Output:** MP3 file.

```bash
ffmpeg -i output.wav -c:a libmp3lame -q:a 2 -ar 44100 -ac 2 output.mp3
```

`-q:a 2` produces ~190kbps VBR — good enough for Discord playback, small enough for reasonable file sizes (~1.4MB per minute).

**Timing:** ~3s.

---

## End-to-End Timing Reference

Measured from the Frisson deconstruction (5:17 source track, 129.2 BPM, DGX Spark ARM64 CPU):

| Stage                        | Time       |
|-----------------------------|------------|
| Demucs stem separation       | ~80s       |
| Per-stem RMS + hallucination | ~2s        |
| BPM & key detection          | ~5s        |
| Onset extraction (4 stems)   | ~20s       |
| Pitch detection (3 stems)    | ~30s       |
| MFCC clustering              | ~10s       |
| Bar-aligned slicing          | ~20s       |
| Energy mapping               | ~2s        |
| Instrument rack assembly     | ~1s        |
| Composition (AI-assisted)    | ~5 min     |
| Chunked render (17 cycles)   | ~120s      |
| Post-render validation       | ~5s        |
| MP3 conversion               | ~3s        |
| **Total (automated stages)** | **~5 min** |
| **Total (with composition)** | **~10–15 min** |

These timings assume CPU-only rendering on ARM64. x86_64 with NVIDIA GPU will see Demucs drop to ~15–25s; other stages are similar.

---

## Hardware Requirements

| Component        | Minimum                    | Recommended                  |
|-----------------|----------------------------|------------------------------|
| Node.js         | v18+                       | v25+ (native ESM, top-level await) |
| Python          | 3.10+ with UV              | 3.11+ (faster startup)      |
| ffmpeg          | Any recent build           | 6.0+ (loudnorm improvements) |
| RAM             | 4GB                        | 8GB+ (Demucs is memory-hungry) |
| Disk            | 2GB free (stems + slices)  | 5GB+ (multiple deconstructions) |
| CPU             | 4 cores                    | 8+ cores (Demucs parallelizes) |
| GPU (optional)  | —                          | NVIDIA with CUDA (Demucs 3–5× faster) |

### Platform-Specific Notes

**ARM64 (DGX Spark, Apple Silicon, Raspberry Pi 5):**
- Demucs runs CPU-only — no CUDA support on ARM64 currently
- `soundfile` package may need manual ARM64 libsndfile build/patch
- `node-web-audio-api` ships native ARM64 binaries — no issues

**x86_64 + NVIDIA GPU:**
- Install PyTorch with CUDA: `pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu121`
- Demucs will auto-detect and use GPU
- Render stage remains CPU-only (Node.js `OfflineAudioContext`)

**x86_64 + Intel:**
- Fully functional, CPU-only
- Performance comparable to ARM64

---

## File Structure (Post-Pipeline)

```
samples/<track-name>/
  vocals/
    n0.wav ... n20.wav       ← 8-bar vocal slices
  drums/
    n0.wav ... n20.wav       ← 8-bar drum slices
  bass/
    n0.wav ... n20.wav       ← 8-bar bass slices
  other/
    n0.wav ... n20.wav       ← 8-bar synth/pad slices
  strudel.json               ← Sample manifest

src/compositions/
  <track-name>-clone.js      ← Sample-based composition

output/
  <track-name>.wav           ← Rendered audio
  <track-name>.mp3           ← Final output
```

---

## Glossary

| Term | Meaning |
|------|---------|
| **Stem** | An isolated instrument track (vocals, drums, bass, other) produced by Demucs |
| **Slice** | A time-aligned segment of a stem, typically 8 bars long |
| **Hallucination** | A stem Demucs produces that doesn't correspond to any real instrument in the source |
| **Grammar extraction** | Statistical fingerprinting of musical structure — produces generative rules, not specific notes |
| **Sample-based** | Playback of actual audio slices through Strudel's sample engine |
| **Cycle** | One full iteration of a Strudel pattern — duration depends on `setcpm()` |
| **Hap** | A single scheduled event in Strudel's pattern engine |
| **pYIN** | Probabilistic YIN — a pitch detection algorithm robust to noise |
| **MFCC** | Mel-Frequency Cepstral Coefficients — a compact representation of timbral character |
| **LUFS** | Loudness Units Full Scale — an integrated loudness measurement standard |
| **dBTP** | Decibels True Peak — the actual peak level accounting for inter-sample peaks |

### docs/pipeline.md

# Pipeline

> **⚠️ SESSION SAFETY WARNING**
>
> The full pipeline takes **4–8 minutes** for a typical track. Do NOT run it in:
> - A **primary/main OpenClaw session** — it will block the agent for minutes and may timeout
> - A **Discord channel interaction** — the 30-second response timeout will kill the process mid-render
>
> **Run it via:**
> - **Sub-agent**: `sessions_spawn` with `mode: "run"` and adequate `runTimeoutSeconds` (≥600)
> - **Background process**: `exec` with `background: true`
> - **Direct CLI**: `bash scripts/dispatch.sh render <file.js> [cycles] [bpm]`
>
> If you skip this, the skill will appear broken — the process dies silently after 30s and produces no output. There is no supervisor to recover. Most users won't know what happened.

## Overview

```
Audio file
  │
  ├─ 1. Demucs stem separation (Python, GPU-heavy)
  │     → vocals.wav, drums.wav, bass.wav, other.wav
  │
  ├─ 2. Audio analysis (Python — librosa)
  │     → onset times, pitch data, MFCC clusters, section boundaries
  │
  ├─ 3. Sample slicing & instrument rack building
  │     → phrase-level WAV slices in samples/<trackname>/
  │
  ├─ 4. Composition (JS — Strudel pattern code)
  │     → .js file with stack(), note(), s() patterns
  │
  ├─ 5. Rendering (JS — chunked Float32 mixer)
  │     → 16-bit stereo WAV at 44.1kHz
  │
  └─ 6. MP3 conversion (ffmpeg)
        → final .mp3
```

## Stages

### 1. Stem Separation — Demucs

**What:** Splits a mixed audio file into four stems (vocals, drums, bass, other/synths) using Meta's Hybrid Transformer model.

**Tools:** Python, PyTorch, [Demucs](https://github.com/facebookresearch/demucs)

**Command:**
```bash
python -m demucs --two-stems=vocals input.mp3   # vocal isolation
python -m demucs input.mp3                        # full 4-stem split
```

**Hallucination detection:** Phantom stems (e.g., "drums" extracted from a voice-only source) are discarded when they measure >20dB below the loudest stem.

### 2. Audio Analysis

**What:** Extracts musical structure from each stem — onset detection, pitch tracking (pYIN), MFCC clustering for timbre grouping, spectral band splitting for drums (kick <200Hz, snare 200–6kHz, hat >6kHz).

**Tools:** Python, [librosa](https://librosa.org), numpy, scipy, scikit-learn

**Output:** Per-stem data — note onsets, pitches with confidence, amplitude-derived velocity, section boundaries, scale/mode detection, density curves.

### 3. Sample Slicing

**What:** Cuts stems into phrase-level WAV slices at musically meaningful boundaries (onset clusters, section breaks). Builds an instrument rack — a directory of named WAV files that Strudel's `s()` function can address.

**Tools:** Python (scipy for WAV I/O), librosa (for boundary detection)

**Output:** `samples/<trackname>/` directory with numbered/named slices.

### 4. Composition

**What:** A Strudel `.js` file that arranges the extracted data into a playable pattern. Two paths:

- **Grammar extraction** (through-composed music): Statistical DNA — scale, density, rhythm probability, melodic motion — generates *similar but new* music.
- **Sample-based** (stanzaic/repetitive music): Direct playback of sliced stems through Strudel's sample engine.

**Tools:** Human or AI writes JavaScript. No computation cost.

### 5. Rendering

**What:** Evaluates the Strudel pattern in an `OfflineAudioContext` (via `node-web-audio-api`). Real oscillators, biquad filters, ADSR envelopes, dynamics compression, stereo panning, sample playback via `AudioBufferSourceNode`. Chunked Float32 mixing to manage memory.

**Tools:** Node.js, `node-web-audio-api`, `@strudel/core`, `@strudel/mini`, `@strudel/webaudio`

**Command:**
```bash
node src/runtime/offline-render-v2.mjs <input.js> <output.wav> <cycles> <bpm>
```

**Output:** 16-bit stereo WAV at 44.1kHz.

### 6. MP3 Conversion

**What:** Converts rendered WAV to MP3 (or Opus for VC streaming).

**Tools:** ffmpeg

**Command:**
```bash
ffmpeg -i output.wav -c:a libmp3lame -q:a 2 output.mp3 -y
```

## Timings

Benchmarked on real tracks. Your mileage varies with hardware and track complexity.

| Stage | Estimate | Notes |
|-------|----------|-------|
| Demucs (CPU) | ~15s per minute of audio | 3:39 track ≈ 55s |
| Demucs (GPU/CUDA) | ~3s per minute of audio | NVIDIA recommended |
| Audio analysis | ~10–20s per stem | 4 stems × 10–20s |
| Sample slicing | ~5s | I/O bound |
| Composition | instant | Human/AI writes JS |
| Rendering | ~30–60s per minute of output | 5:16 render ≈ 120s |
| MP3 conversion | ~5s | ffmpeg, trivial |

**Total for a 4-minute track (CPU):** 4–8 minutes end-to-end.

**Composition + render only (no Demucs):** 2–3 minutes — this path is JS-only, no Python required.

## Resource Requirements

| Resource | Demucs | Renderer | Combined |
|----------|--------|----------|----------|
| RAM | 200–500 MB | 50–150 MB | 300–650 MB |
| Disk | 100–500 MB (stems + samples) | ~50 MB (WAV output) | 150–550 MB |
| GPU | Optional (CUDA for 5× speedup) | Not used | — |
| CPU | Heavy (PyTorch inference) | Moderate (Float32 mixing) | — |

## System Dependencies

**Required (all paths):**
- Node.js 20+ (22+ recommended for stable `OfflineAudioContext`)
- ffmpeg (MP3/Opus conversion, VC streaming)

**Required (composition + render only — JS path):**
- Just Node.js and ffmpeg. No Python.

**Required (full pipeline with Demucs):**
- Python 3.10+
- pip packages: `demucs`, `librosa`, `numpy`, `scipy`, `scikit-learn`, `torch`
- ~2GB disk for PyTorch + Demucs model weights (first run)

**Optional:**
- NVIDIA GPU + CUDA toolkit (5× Demucs speedup)
- `@discordjs/voice` deps for VC streaming (sodium-native, opusscript)

## Running the Pipeline

### Composition + render (JS only, no Python)

```bash
# Write or select a composition
bash scripts/dispatch.sh render assets/compositions/fog-and-starlight.js 16 72
```

### Full pipeline (Demucs → analysis → composition → render)

```bash
# 1. Separate stems
python -m demucs input.mp3 --out ./stems

# 2. Analyze + slice (scripts in development)
# Currently manual — see src/compositions/ for examples

# 3. Write composition referencing sliced samples
# 4. Render
bash scripts/dispatch.sh render my-composition.js 16 120
```

### From an OpenClaw agent

```javascript
// CORRECT — spawn a sub-agent
sessions_spawn({
  task: "Render strudel composition fog-and-starlight",
  mode: "run",
  runTimeoutSeconds: 600
})

// WRONG — will timeout after 30s in Discord context
exec({ command: "bash scripts/dispatch.sh render ..." })
```

### docs/testing-checklist.md

# Pre-Release Testing Checklist

Testing strategy for moving the private fork RC to public repo and ClaHub publish.

> **📖 See also:** [Pipeline Guide](./pipeline-guide.md) for full pipeline documentation.

---

## Audio Quality

- [ ] **All compositions render without errors** — Every `.js` file in `assets/compositions/` and `src/compositions/` produces a valid WAV via `node src/runtime/chunked-render.mjs`
- [ ] **No silence gaps >2s** — Except designed endings/outros. Verify with RMS windowed analysis or manual listening pass
- [ ] **Loudness within -16 to -14 LUFS** — Check with `ffmpeg -i output.wav -af loudnorm=print_format=json -f null -`
- [ ] **True peak below -1 dBTP** — No clipping. Check with `ffmpeg -i output.wav -af astats=measure_overall=Peak_level -f null -`
- [ ] **No DC offset or low-frequency rumble** — High-pass at 20Hz if needed before final render

## Runtime Stability

- [ ] **No `ended` event listener leaks** — After rendering 1000+ haps, check heap: `node --expose-gc --max-old-space-size=512` and verify no unbounded growth. Known risk area: `AudioBufferSourceNode.onended` callbacks
- [ ] **Chunked renderer handles edge cases** — Test with: 1 cycle, 100 cycles, empty pattern, pattern with only rests
- [ ] **No unhandled promise rejections** — Run full render suite with `--unhandled-rejections=throw`
- [ ] **Clean exit** — Process exits with code 0 after render completes (no dangling timers or open handles)

## Sample Integrity

- [ ] **Pitched sample maps validate** — `strudel.json` present in each sample directory, and every referenced WAV path exists
- [ ] **All WAVs are valid PCM** — No truncated files, correct headers. Quick check: `soxi samples/**/*.wav 2>&1 | grep -i error`
- [ ] **Sample rate consistency** — All WAVs at 44100Hz stereo. Mixed rates cause pitch/timing drift
- [ ] **No empty samples** — Every WAV has >0.1s of non-silent audio (unless it's a hallucinated stem that should have been pruned)

## Output Compatibility

- [ ] **MP3 playable in browser** — Test in Chrome, Firefox, Safari (AAC fallback if MP3 fails on Safari)
- [ ] **MP3 playable in Discord** — Upload as attachment, verify inline player works
- [ ] **MP3 playable in standard players** — VLC, mpv, QuickTime, Windows Media Player
- [ ] **WAV intermediate is valid** — Correct RIFF headers, no corruption from chunk concatenation
- [ ] **ffmpeg conversion succeeds** — `ffmpeg -i output.wav -c:a libmp3lame -q:a 2 output.mp3` exits 0

## Documentation

- [ ] **README.md links to pipeline-guide.md** — Pipeline section present with working relative link
- [ ] **Pipeline guide is accurate** — Stage descriptions match current code; timings are realistic
- [ ] **Composition guide present** — Mini-notation footguns documented (e.g., `clip(1)` for sample playback, `setcpm()` vs `cps()` confusion)
- [ ] **SKILL.md is current** — Slash command descriptions match actual behavior
- [ ] **No stale references** — No mentions of deprecated browser renderer, removed compositions, or old file paths

## Security & Privacy

- [ ] **License headers on all source files** — MIT header in `.js` and `.mjs` files
- [ ] **No private paths in committed files** — No `/home/figs/`, `/Users/`, `C:\Users\` hardcoded anywhere. Search: `grep -rn '/home/\|/Users/\|C:\\Users' --include='*.js' --include='*.mjs' --include='*.sh' --include='*.md'`
- [ ] **No API keys or tokens** — Search: `grep -rn 'sk-\|token\|secret\|password\|DISCORD_BOT_TOKEN=' --include='*.js' --include='*.mjs' --include='*.json' --include='*.env'`
- [ ] **No personal data** — No email addresses (except git commit metadata), real names, or private URLs in source files
- [ ] **`.gitignore` covers sensitive paths** — `samples/` (large binaries), `.env`, `node_modules/`, output WAVs/MP3s
- [ ] **Security notes in SKILL.md** — Pattern execution warning present (compositions are evaluated JS)

## Packaging

- [ ] **`npm pack` produces clean tarball** — Run `npm pack --dry-run` and verify only intended files are included
- [ ] **No `node_modules/` in tarball** — Check with `tar tzf strudel-music-*.tgz | grep node_modules` (should be empty)
- [ ] **`package.json` metadata correct** — name, version, description, repository, license fields
- [ ] **`npm install` from clean state works** — Delete `node_modules/`, run `npm install`, then `npm test`
- [ ] **`npm run setup` is idempotent** — Running it twice doesn't break anything or re-download samples

## ClaHub Publishing

- [ ] **ClaHub publish dry-run succeeds** — Verify the skill registers correctly with OpenClaw's skill system
- [ ] **Skill metadata validates** — `SKILL.md` front matter parses without errors
- [ ] **Install hooks work** — `npm install && bash scripts/download-samples.sh` completes on a fresh system
- [ ] **No missing dependencies** — All `require()`/`import` paths resolve after fresh install
- [ ] **Skill installs on target platforms** — At minimum, test on the publishing host

## Cross-Platform

- [ ] **ARM64 (DGX Spark)** — Full pipeline: Demucs + analysis + render + MP3
- [ ] **x86_64 + NVIDIA (Silas)** — Full pipeline with GPU-accelerated Demucs
- [ ] **x86_64 + Intel (Elliott)** — Full pipeline CPU-only
- [ ] **At least 2 of 3 pass** — Fleet coverage minimum before publish

> **Note:** Cross-platform testing should use `sessions_spawn` on each fleet member. See the [Pipeline Guide session management warning](./pipeline-guide.md#-critical-session-management) — never run inline.

---

## Test Execution

### Quick Smoke Test (5 minutes)

```bash
cd /path/to/strudel-music
npm test                  # 12-point smoke test
npm run test:render       # Render one composition to WAV
```

### Full Render Suite (30–60 minutes)

Render every composition and check output:

```bash
for comp in assets/compositions/*.js src/compositions/*.js; do
  name=$(basename "$comp" .js)
  echo "Rendering: $name"
  node src/runtime/chunked-render.mjs "$comp" "/tmp/$name.wav" 8 4 2>&1
  if [ $? -ne 0 ]; then
    echo "FAIL: $name"
  else
    # Check loudness
    ffmpeg -i "/tmp/$name.wav" -af loudnorm=print_format=json -f null - 2>&1 | grep input_i
  fi
done
```

### Pipeline End-to-End (15–20 minutes per track)

Must run via sub-agent. Provide a test MP3 and verify:
1. Demucs produces 4 stems
2. Hallucination detection correctly discards empty stems
3. BPM/key detection returns plausible values
4. Slicing produces expected number of WAV files
5. `strudel.json` is valid and complete
6. Composition renders without errors
7. Final MP3 passes loudness and true peak checks

---

## Sign-Off

| Area              | Tester | Date | Pass? |
|-------------------|--------|------|-------|
| Audio Quality     |        |      |       |
| Runtime Stability |        |      |       |
| Sample Integrity  |        |      |       |
| Output Compat     |        |      |       |
| Documentation     |        |      |       |
| Security/Privacy  |        |      |       |
| Packaging         |        |      |       |
| ClaHub Publish    |        |      |       |
| Cross-Platform    |        |      |       |

### references/cc-sample-packs-catalog.md

# Creative Commons Sample Packs and Tracker Modules for Headless Strudel Pipelines

## Executive summary

This report inventories **Creative Commons (CC0/CC‑BY/CC‑BY‑NC/CC‑BY‑NC‑SA/CC‑BY‑NC‑ND)** and **public-domain–style** audio assets that are **explicitly CC-licensed** and **currently accessible** (as of **February 22, 2026**, America/Los_Angeles) for use in a **headless Strudel sample pipeline**, with a strong preference for **WAV-ready** packs and **primary/official pages**.

Key findings:

* **entity["organization","Signature Sounds","cc0 sample packs site"]** is currently one of the simplest “plug-and-go” sources for **CC0** sample packs aimed at **music production**, with clear “Royalty‑Free (CC0)” language on individual pack pages and a site statement that the catalog is shared under an open CC0 license. citeturn30view0turn30view1turn16view0turn15view1turn30view2turn30view3  
* **entity["organization","OpenGameArt.org","open asset repository"]** has many **CC0** downloadable ZIP packs (often SFX-oriented). These are excellent for percussive/foley textures and game-y palettes; however, the embedded ZIP contents are not always enumerated on the page (so you should verify formats after download). citeturn14view0turn14view1turn14view2turn25view0turn25view1turn25view2  
* **entity["organization","The Mod Archive","tracker module archive"]** provides individual **tracker modules (.xm/.it)** with explicit CC license tags and **MD5 checksums**, plus mirrors. These are best treated as “score + instrument set” assets you can render to audio in a preprocessing step before feeding into Strudel. citeturn12view0turn12view1turn31view0  
* **entity["organization","Internet Archive","digital library archive"]** hosts some credible CC‑BY sample collections, including an explicitly CC‑BY “Volca Modular drum kit” pack with license text included on the item page. citeturn26view0  
* **entity["company","GitHub","code hosting platform"]** hosts small CC0 sample repos used in the Tidal/Strudel ecosystem (e.g., TR‑808 hits). These can be integrated via `git clone` and folder mapping, though size/metadata may require local inspection. citeturn24view1turn24view0  

Recommended “top 10” for immediate Strudel use (CC0/CC‑BY; prioritized for clear licensing + practical integration):

1. Signature Sounds — Homemade Drum Kit (CC0, WAV, ~8MB) citeturn30view1  
2. Signature Sounds — Coca‑Cola Drum Kit (CC0, WAV, ~6MB) citeturn15view1  
3. Signature Sounds — Foley FX Drum Kit (CC0, WAV, ~85MB) citeturn16view0  
4. Signature Sounds — Forest Organics Drum Kit (CC0, WAV, ~68MB) citeturn30view2  
5. Signature Sounds — Orchestral CC0 (CC0, WAV, ~87MB zipped) citeturn30view3  
6. OpenGameArt — 100 CC0 SFX (CC0, ZIP ~2.9MB) citeturn25view2  
7. OpenGameArt — 100 CC0 SFX #2 (CC0, ZIP ~2.4MB) citeturn14view1  
8. OpenGameArt — 60 CC0 Sci‑Fi SFX (CC0, ZIP ~9.2MB) citeturn25view1  
9. Internet Archive — Beckstrom “Korg Volca Modular drum kit samples” (CC‑BY 4.0, FLAC, 58.1MB) citeturn26view0  
10. GitHub — tidalcycles/sounds‑tr808‑fischer (CC0 repository; TR‑808 one‑shots) citeturn24view1  

## Strudel ingestion requirements and constraints

### What Strudel expects

Strudel’s sample workflow is fundamentally “**folder → sound name → numbered samples**”:

* When importing a local folder (REPL UI), subfolders become **sound names**, and files in each subfolder are indexed from **0** in alphabetical order. citeturn2search2  
* For headless/local serving, the recommended approach is running **`npx @strudel/sampler`** inside a samples directory, then pointing Strudel at the local URL with `samples('http://localhost:5432/')`. citeturn2search2turn2search7  

### What karmaterminal/strudel-music adds (headless pipeline orientation)

The repository at **karmaterminal/strudel-music** describes a headless workflow: prompt → Strudel pattern → offline rendering → WAV/encoded output, with sample playback mapping to on-disk WAV assets. It also documents:

* a setup step that downloads drum samples,
* a `samples/` directory auto-discovery behavior for WAV folders, and
* a script interface for adding packs by URL or local directory. citeturn4view0  

In practical terms, for a “sample pack” to work cleanly in the pipeline, you want:

* **WAV preferred** (or a deterministic conversion step from FLAC/OGG/AIFF → WAV),
* stable folder naming for sound identifiers,
* and license metadata you can preserve alongside the audio.

## Top recommended CC0 and CC‑BY packs with practical “why”

### Signature Sounds (CC0, producer-friendly)
Signature Sounds’ “Soundbank” page explicitly frames the site’s free packs as shared under an **open CC0 license**, which supports commercial and non-commercial use without attribution. citeturn30view0  
The following packs are especially Strudel-friendly because they explicitly list **WAV** and **small-to-medium sizes** directly on the pack pages:

* **Homemade Drum Kit** — 150+ drum sounds (kicks/snares/hats/perc/FX), WAV, ~8MB. citeturn30view1  
* **Coca‑Cola Drum Kit** — 200+ drum/FX/foley sounds, WAV, ~6MB (unzipped). citeturn15view1  
* **Foley FX Drum Kit** — 200 drum sounds, WAV, ~85MB. citeturn16view0  
* **Forest Organics Drum Kit** — 500 natural drum sounds, WAV, ~68MB. citeturn30view2  
* **Orchestral CC0** — 23 orchestral loops & instrument material, WAV, ~87MB zipped. citeturn30view3  

These cover: clean percussion, “found object” textures, organic/natural hits, and cinematic loop material—all strong inputs for generative patterning.

### OpenGameArt (CC0 “texture library”)
OpenGameArt provides CC0 ZIP downloads with listed sizes and publication dates on each page. These are often labeled as “sound effects,” but they integrate extremely well into Strudel as percussion/foley/texture banks.

Notable packs (all CC0 per page license field):

* “100 CC0 SFX” (~2.9MB ZIP). citeturn25view2  
* “100 CC0 SFX #2” (~2.4MB ZIP). citeturn14view1  
* “80 CC0 RPG SFX” (~1.8MB ZIP). citeturn14view2  
* “60 CC0 Sci‑Fi SFX” (~9.2MB ZIP). citeturn25view1  
* “100 CC0 metal and wood SFX” (~2MB ZIP). citeturn25view0  
* “sound pack” (UI sounds; ~438.6KB ZIP; Dec 19, 2025). citeturn14view0  

### Internet Archive (CC‑BY example with explicit on-page license)
The “Beckstrom – Korg Volca Modular drum kit samples” item page includes **Usage: Attribution 4.0 International** and also embeds a license section explaining CC‑BY with attribution request. It lists **Item Size: 58.1M** and provides a **download list** (FLAC files). citeturn26view0  

This is a high-quality example of a pack where the **license text is present on the primary page**, making downstream compliance much easier.

## Catalog of current CC packs and tracker modules

The table below is a practical “short catalog” of assets verified to have **explicit CC licensing statements** on their primary pages (or repository license metadata), along with the integration notes you’d need for a headless pipeline.

| ID | Item | Author/Curator | Type | License | Formats | Size | Availability | Notes for Strudel |
|---|---|---|---|---|---|---:|---|---|
| sig_homemade | Homemade Drum Kit | Signature Sounds | WAV pack | CC0 | WAV | 8 MB | Hosted; “instant download” via product page | Great core one-shots; split into `kick/sd/hh/perc/fx` folders. citeturn30view1turn30view0 |
| sig_coke | Coca‑Cola Drum Kit | Signature Sounds | WAV pack | CC0 | WAV | 6 MB (unzipped) | Hosted; instant download | Foley-ish drum textures; easy “one folder = one sound bank” setup. citeturn15view1turn30view0 |
| sig_foley_fx | Foley FX Drum Kit | Signature Sounds | WAV pack | CC0 | WAV | 85 MB (unzipped) | Hosted; instant download | Broad palette; good for generative “texture-percussion.” citeturn16view0turn30view0 |
| sig_forest | Forest Organics Drum Kit | Signature Sounds | WAV pack | CC0 | WAV | 68 MB (unzipped) | Hosted; instant download | Organic hits/perc; strong for ambient/ritual palettes. citeturn30view2turn30view0 |
| sig_orch | Orchestral CC0 | Signature Sounds | Loop pack | CC0 | WAV | 87 MB (zipped) | Hosted; instant download | Loops: consider tagging by tempo/key after unpack. citeturn30view3turn30view0 |
| oga_ui_2025 | sound pack | StumpyStrust | ZIP pack | CC0 | ZIP (contents not enumerated) | 0.43 MB | Hosted download | UI/bleeps; verify internal file formats after unzip. citeturn14view0 |
| oga_100_sfx | 100 CC0 SFX | rubberduck | ZIP pack | CC0 | ZIP (contents not enumerated) | 2.9 MB | Hosted download | Strong general SFX→percussion fodder; sort into categories. citeturn25view2 |
| oga_100_sfx_v2 | 100 CC0 SFX #2 | rubberduck | ZIP pack | CC0 | ZIP (contents not enumerated) | 2.4 MB | Hosted download | More loops/ambience + hits; verify formats. citeturn14view1 |
| oga_metal_wood | 100 CC0 metal and wood SFX | rubberduck | ZIP pack | CC0 | ZIP (contents not enumerated) | 2.0 MB | Hosted download | Great “found percussion” layer; categorize by material. citeturn25view0 |
| oga_rpg | 80 CC0 RPG SFX | rubberduck | ZIP pack | CC0 | ZIP (contents not enumerated) | 1.8 MB | Hosted download | Weapon/coin/hit sounds become strong transient kits. citeturn14view2 |
| oga_scifi | 60 CC0 Sci‑Fi SFX | rubberduck | ZIP pack | CC0 | ZIP (contents not enumerated) | 9.2 MB | Hosted download | Beeps/lasers/ambience: excellent for “sci-fi drums.” citeturn25view1 |
| ia_volca | Beckstrom – Korg Volca Modular drum kit samples | Chris Beckstrom | Sample set | CC‑BY 4.0 | FLAC | 58.1 MB | Hosted download (129 files) | Convert FLAC→WAV; attribution required. citeturn26view0 |
| gh_tr808 | tidalcycles/sounds‑tr808‑fischer | tidalcycles | Sample repo | CC0 | WAV (repo folders) | (local inspect) | Git clone | TR‑808 kit; integrate as `samples/tr808/*`. citeturn24view1 |
| gh_repetition | tidalcycles/sounds‑repetition | tidalcycles | Sample repo | CC0 | WAV (repo folders) | (local inspect) | Git clone | Speech-y textures; good for glitch/vox patterns. citeturn24view0 |
| mod_sinister | ant512_-_something_sinister.xm | ant512 | Tracker module | CC Attribution | XM | 20.66 KB | Hosted + mirrors; MD5 provided | Render to WAV for Strudel; attribution required. citeturn12view0 |
| mod_flowaway | let_it_flow_away.xm | Ibon Moraza Garcia (NEtbuRNER) | Tracker module | CC BY‑NC‑ND | XM | 512.49 KB | Hosted + mirrors; MD5 provided | **NC + ND restriction**: avoid commercial and avoid derivatives. citeturn12view1 |
| mod_arrival | saga_musix_-_arrival.it | Saga Musix | Tracker module | CC BY‑NC‑SA | IT | 7.61 MB | Hosted + mirrors; MD5 provided | **NC + SA**: no commercial; derivatives must be SA. citeturn31view0 |

Licensing note: Signature Sounds states the site’s packs are shared under CC0 broadly; individual pack pages also label “Royalty‑Free (CC0).” citeturn30view0turn30view1  

## Practical ingestion workflow for headless Strudel

### Recommended ingestion pipeline

```mermaid
flowchart TD
  A[Select CC0 / CC-BY assets] --> B[Download]
  B --> C[Verify license + keep LICENSE.txt / attribution.md]
  C --> D[Unpack ZIP / clone repo]
  D --> E[Normalize audio<br/>WAV 44.1kHz 16-bit stereo/mono]
  E --> F[Folderize into samples/<soundname>/...]
  F --> G[Serve locally<br/>npx @strudel/sampler]
  F --> H[Or: strudel-music samples/<soundname> autodiscovery]
  H --> I[Render offline to WAV/Opus]
```

This aligns with Strudel’s documented local sample serving workflow via `@strudel/sampler` citeturn2search2turn2search7 and with strudel-music’s headless “Prompt → Pattern → OfflineAudioContext → WAV” approach and its `samples/` folder auto-discovery. citeturn4view0  

### Folder layout conventions that work well

To satisfy both Strudel conventions and a headless “sample bank” design, a safe convention is:

*One sound-name folder per playable instrument bank:*  
`samples/<soundname>/*.wav`

If a pack contains categories, split into multiple sound folders:

* `samples/sig_homemade_kick/*.wav`  
* `samples/sig_homemade_snare/*.wav`  
* `samples/sig_homemade_hat/*.wav`  
* `samples/sig_homemade_perc/*.wav`  

That yields direct usage like:

* `s("sig_homemade_kick:0 sig_homemade_snare:2")`

The Strudel docs explicitly describe folder-based grouping and numeric indexing. citeturn2search2  
strudel-music also documents that WAV directories under `samples/` are auto-discovered and can be used by directory name in `s("<dirname>")`. citeturn4view0  

### Tracker modules: how to treat .xm/.it in a Strudel pipeline

Strudel is oriented around **audio samples**, not tracker playback. For module assets from ModArchive:

1. Download `.xm/.it`.  
2. Render modules to WAV offline (e.g., via an OpenMPT/libopenmpt-based renderer in your pipeline).  
3. Optional: slice the rendered WAV into loops/phrases and store them as Strudel sample banks.

This approach keeps the original module file and license text for compliance and reproducibility. ModArchive provides **MD5** and explicit CC license tags per module. citeturn12view0turn12view1turn31view0  

## Licensing and restrictions checklist

### CC0
CC0 is easiest operationally: you can redistribute, modify, and use commercially **without attribution** (though credit is still appreciated in many communities). Signature Sounds positions its site’s packs under CC0, and many packs explicitly label “Royalty‑Free (CC0).” citeturn30view0turn30view1  

### CC‑BY
CC‑BY requires **attribution**. The Beckstrom Volca Modular pack explicitly requests credit and lists “Attribution 4.0 International.” citeturn26view0  

### CC‑BY‑NC / CC‑BY‑NC‑SA / CC‑BY‑NC‑ND (modules in this report)
“NC” and “ND” are usually friction points for generative pipelines:

* **NC** can block commercial use and can complicate distribution.  
* **ND** (no derivatives) can conflict with common processing steps (trimming, normalizing, slicing, time-stretch).  
* **SA** (share-alike) is feasible but requires you to license derivatives compatibly.

The example modules included here show these restrictions explicitly on ModArchive pages. citeturn12view1turn31view0  

## Machine-readable JSON index and Strudel manifest

### JSON index

```json
{
  "generated_at_local": "2026-02-22",
  "format_version": "1.0",
  "pipeline_target": "headless Strudel (karmaterminal/strudel-music) + Strudel REPL via @strudel/sampler",
  "license_policy": {
    "preferred": ["CC0-1.0", "CC-BY-4.0", "CC-BY-3.0"],
    "flagged": ["CC-BY-NC-*", "CC-BY-*-ND", "CC-BY-NC-SA-*"]
  },
  "items": [
    {
      "id": "sig_homemade",
      "title": "Homemade Drum Kit",
      "creator": "Signature Sounds (Phil)",
      "type": "sample_pack",
      "license": {
        "id": "CC0-1.0",
        "requirements": { "attribution": false, "share_alike": false, "non_commercial": false, "no_derivatives": false }
      },
      "formats": ["wav"],
      "size_mb": 8,
      "page_url": "https://signaturesounds.org/store/p/homemade-drum-kit",
      "direct_download_urls": [],
      "availability": { "hosting": "hosted", "lead_time": "instant (free checkout)", "mirrors": [] },
      "last_updated": null,
      "tags": ["drums", "foley", "lofi", "hip-hop", "experimental"],
      "tempo_metadata": null,
      "checksums": null,
      "strudel_layout_suggestion": {
        "base_dir": "samples/",
        "sound_folders": [
          "sig_homemade_kick/",
          "sig_homemade_snare/",
          "sig_homemade_hat/",
          "sig_homemade_perc/",
          "sig_homemade_fx/"
        ],
        "note": "Unpack and re-folder by category; Strudel indexes files alphabetically per folder."
      }
    },
    {
      "id": "sig_coke",
      "title": "Coca-Cola Drum Kit",
      "creator": "Signature Sounds",
      "type": "sample_pack",
      "license": { "id": "CC0-1.0", "requirements": { "attribution": false, "share_alike": false, "non_commercial": false, "no_derivatives": false } },
      "formats": ["wav"],
      "size_mb": 6,
      "page_url": "https://signaturesounds.org/store/p/coca-cola-drum-kit",
      "direct_download_urls": [],
      "availability": { "hosting": "hosted", "lead_time": "instant (free checkout)", "mirrors": [] },
      "last_updated": null,
      "tags": ["foley", "drums", "objects", "pop"],
      "tempo_metadata": null,
      "checksums": null,
      "strudel_layout_suggestion": { "base_dir": "samples/", "sound_folders": ["sig_coke/"], "note": "Keep as one bank for quick use: s('sig_coke:0 sig_coke:1')." }
    },
    {
      "id": "sig_foley_fx",
      "title": "Foley FX Drum Kit",
      "creator": "Signature Sounds",
      "type": "sample_pack",
      "license": { "id": "CC0-1.0", "requirements": { "attribution": false, "share_alike": false, "non_commercial": false, "no_derivatives": false } },
      "formats": ["wav"],
      "size_mb": 85,
      "page_url": "https://signaturesounds.org/store/p/foley-fx-drum-kit",
      "direct_download_urls": [],
      "availability": { "hosting": "hosted", "lead_time": "instant (free checkout)", "mirrors": [] },
      "last_updated": null,
      "tags": ["drums", "foley", "textures"],
      "tempo_metadata": null,
      "checksums": null,
      "strudel_layout_suggestion": { "base_dir": "samples/", "sound_folders": ["sig_foley_fx/"], "note": "Optionally split into sub-banks if too large." }
    },
    {
      "id": "sig_forest",
      "title": "Forest Organics Drum Kit",
      "creator": "Signature Sounds",
      "type": "sample_pack",
      "license": { "id": "CC0-1.0", "requirements": { "attribution": false, "share_alike": false, "non_commercial": false, "no_derivatives": false } },
      "formats": ["wav"],
      "size_mb": 68,
      "page_url": "https://signaturesounds.org/store/p/about-the-free-forest-organics-drum-kit",
      "direct_download_urls": [],
      "availability": { "hosting": "hosted", "lead_time": "instant (free checkout)", "mirrors": [] },
      "last_updated": null,
      "tags": ["drums", "organic", "ambient", "experimental"],
      "tempo_metadata": null,
      "checksums": null,
      "strudel_layout_suggestion": { "base_dir": "samples/", "sound_folders": ["sig_forest/"], "note": "Natural palette; good for 'ritual/organic percussion' moods." }
    },
    {
      "id": "sig_orch",
      "title": "Orchestral CC0",
      "creator": "Signature Sounds",
      "type": "loop_pack",
      "license": { "id": "CC0-1.0", "requirements": { "attribution": false, "share_alike": false, "non_commercial": false, "no_derivatives": false } },
      "formats": ["wav"],
      "size_mb": 87,
      "page_url": "https://signaturesounds.org/store/p/orchestral-cc0",
      "direct_download_urls": [],
      "availability": { "hosting": "hosted", "lead_time": "instant (free checkout)", "mirrors": [] },
      "last_updated": null,
      "tags": ["orchestral", "cinematic", "loops"],
      "tempo_metadata": { "bpm": null, "key": null },
      "checksums": null,
      "strudel_layout_suggestion": { "base_dir": "samples/", "sound_folders": ["sig_orch/"], "note": "After unpack, consider renaming with bpm/key if provided in filenames." }
    },
    {
      "id": "oga_ui_2025",
      "title": "sound pack",
      "creator": "StumpyStrust",
      "type": "zip_pack",
      "license": { "id": "CC0-1.0", "requirements": { "attribution": false, "share_alike": false, "non_commercial": false, "no_derivatives": false } },
      "formats": ["zip"],
      "size_mb": 0.43,
      "page_url": "https://opengameart.org/content/sound-pack",
      "direct_download_urls": ["https://opengameart.org/sites/default/files/archive.zip"],
      "availability": { "hosting": "hosted", "lead_time": "instant", "mirrors": [] },
      "last_updated": "2025-12-19",
      "tags": ["ui", "bleeps"],
      "tempo_metadata": null,
      "checksums": null,
      "strudel_layout_suggestion": { "base_dir": "samples/", "sound_folders": ["oga_ui/"], "note": "Verify contained formats; convert to WAV if needed." }
    },
    {
      "id": "oga_100_sfx",
      "title": "100 CC0 SFX",
      "creator": "rubberduck",
      "type": "zip_pack",
      "license": { "id": "CC0-1.0", "requirements": { "attribution": false, "share_alike": false, "non_commercial": false, "no_derivatives": false } },
      "formats": ["zip"],
      "size_mb": 2.9,
      "page_url": "https://opengameart.org/content/100-cc0-sfx",
      "direct_download_urls": ["https://opengameart.org/sites/default/files/100-CC0-SFX.zip"],
      "availability": { "hosting": "hosted", "lead_time": "instant", "mirrors": [] },
      "last_updated": "2018-06-29",
      "tags": ["foley", "hits", "doors", "metal", "misc"],
      "tempo_metadata": null,
      "checksums": null,
      "strudel_layout_suggestion": { "base_dir": "samples/", "sound_folders": ["oga_foley_hits/"], "note": "Sort into transient folders (hit/metal/wood/etc.) for better semantic control." }
    },
    {
      "id": "oga_100_sfx_v2",
      "title": "100 CC0 SFX #2",
      "creator": "rubberduck",
      "type": "zip_pack",
      "license": { "id": "CC0-1.0", "requirements": { "attribution": false, "share_alike": false, "non_commercial": false, "no_derivatives": false } },
      "formats": ["zip"],
      "size_mb": 2.4,
      "page_url": "https://opengameart.org/content/100-cc0-sfx-2",
      "direct_download_urls": ["https://opengameart.org/sites/default/files/sfx_100_v2.zip"],
      "availability": { "hosting": "hosted", "lead_time": "instant", "mirrors": [] },
      "last_updated": "2018-10-26",
      "tags": ["ambient", "loops", "foley"],
      "tempo_metadata": null,
      "checksums": null,
      "strudel_layout_suggestion": { "base_dir": "samples/", "sound_folders": ["oga_sfx2/"], "note": "Verify loop files vs one-shots; consider separate banks." }
    },
    {
      "id": "ia_volca",
      "title": "Beckstrom - Korg Volca Modular drum kit samples",
      "creator": "Chris Beckstrom",
      "type": "sample_set",
      "license": { "id": "CC-BY-4.0", "requirements": { "attribution": true, "share_alike": false, "non_commercial": false, "no_derivatives": false } },
      "formats": ["flac"],
      "size_mb": 58.1,
      "page_url": "https://archive.org/details/beckstrom-volca-modular-drum-samples-1",
      "direct_download_urls": ["https://archive.org/download/beckstrom-volca-modular-drum-samples-1/"],
      "availability": { "hosting": "hosted", "lead_time": "instant", "mirrors": ["archive.org mirrors/CDN"] },
      "last_updated": "2021-02-05",
      "tags": ["synth", "drums", "volca", "modular", "analog", "lofi"],
      "tempo_metadata": null,
      "checksums": null,
      "strudel_layout_suggestion": { "base_dir": "samples/", "sound_folders": ["beckstrom_volca/"], "note": "Batch convert FLAC->WAV before ingest; keep ATTRIBUTION.md." }
    },
    {
      "id": "mod_sinister",
      "title": "ant512_-_something_sinister.xm",
      "creator": "ant512",
      "type": "tracker_module",
      "license": { "id": "CC-BY (Attribution)", "requirements": { "attribution": true, "share_alike": false, "non_commercial": false, "no_derivatives": false } },
      "formats": ["xm"],
      "size_mb": 0.02,
      "page_url": "https://modarchive.org/index.php?request=view_by_moduleid&query=186833",
      "direct_download_urls": ["https://api.modarchive.org/downloads.php?moduleid=186833"],
      "availability": { "hosting": "hosted", "lead_time": "instant", "mirrors": ["SceneSat/modarchive mirrors"] },
      "last_updated": "2019-10-13",
      "tags": ["chiptune", "module"],
      "tempo_metadata": null,
      "checksums": { "md5": "4102d600206a07f4dbc7a88f1b75952e" },
      "strudel_layout_suggestion": { "note": "Render XM -> WAV loops/stems before Strudel; attribute the author." }
    }
  ]
}
```

### Markdown manifest with copy-paste ingestion instructions

```md
# CC Sample Packs + Tracker Modules for Strudel (Headless)

This manifest is designed for:
- Strudel REPL local serving via `npx @strudel/sampler` (recommended)
- karmaterminal/strudel-music `samples/` autodiscovery

## Common setup

### Create a workspace
mkdir -p packs downloads samples

### Start a local sample server (optional, but useful)
# Put your sample folders inside ./samples first, then:
cd samples
npx @strudel/sampler
# In Strudel:
# samples('http://localhost:5432/');

### Normalize audio (recommended)
# Convert non-WAV formats to WAV (example for FLAC -> WAV):
# ffmpeg -i input.flac -ar 44100 -ac 2 -sample_fmt s16 output.wav

---

## Signature Sounds (CC0; manual download via product pages)
NOTE: These packs are hosted as “free checkout / instant download” products.
Download them manually, then unpack into `samples/` following the suggested folder mapping.

- Homemade Drum Kit (CC0, WAV, ~8MB)
  Page: https://signaturesounds.org/store/p/homemade-drum-kit
  Suggested folders:
    samples/sig_homemade_kick/
    samples/sig_homemade_snare/
    samples/sig_homemade_hat/
    samples/sig_homemade_perc/
    samples/sig_homemade_fx/

- Coca-Cola Drum Kit (CC0, WAV, ~6MB)
  Page: https://signaturesounds.org/store/p/coca-cola-drum-kit
  Suggested folder:
    samples/sig_coke/

- Foley FX Drum Kit (CC0, WAV, ~85MB)
  Page: https://signaturesounds.org/store/p/foley-fx-drum-kit
  Suggested folder:
    samples/sig_foley_fx/

- Forest Organics Drum Kit (CC0, WAV, ~68MB)
  Page: https://signaturesounds.org/store/p/about-the-free-forest-organics-drum-kit
  Suggested folder:
    samples/sig_forest/

- Orchestral CC0 (CC0, WAV loops, ~87MB zipped)
  Page: https://signaturesounds.org/store/p/orchestral-cc0
  Suggested folder:
    samples/sig_orch/

---

## OpenGameArt (CC0; direct ZIP downloads)

Download -> unzip -> convert to WAV if needed -> folderize.

- sound pack (CC0)
  Page: https://opengameart.org/content/sound-pack
  Download:
    curl -L -o downloads/oga_sound_pack.zip "https://opengameart.org/sites/default/files/archive.zip"
    unzip -d packs/oga_sound_pack downloads/oga_sound_pack.zip

- 100 CC0 SFX (CC0)
  Page: https://opengameart.org/content/100-cc0-sfx
  Download:
    curl -L -o downloads/oga_100_cc0_sfx.zip "https://opengameart.org/sites/default/files/100-CC0-SFX.zip"
    unzip -d packs/oga_100_cc0_sfx downloads/oga_100_cc0_sfx.zip

- 100 CC0 SFX #2 (CC0)
  Page: https://opengameart.org/content/100-cc0-sfx-2
  Download:
    curl -L -o downloads/oga_100_cc0_sfx_v2.zip "https://opengameart.org/sites/default/files/sfx_100_v2.zip"
    unzip -d packs/oga_100_cc0_sfx_v2 downloads/oga_100_cc0_sfx_v2.zip

After unpack, move curated WAVs into:
  samples/oga_sfx_hits/
  samples/oga_sfx_metal/
  samples/oga_sfx_wood/
  samples/oga_sfx_ui/
etc.

---

## Internet Archive (CC-BY example; convert FLAC -> WAV)

- Beckstrom - Korg Volca Modular drum kit samples (CC-BY 4.0)
  Page: https://archive.org/details/beckstrom-volca-modular-drum-samples-1
  Download directory listing:
    https://archive.org/download/beckstrom-volca-modular-drum-samples-1/

Recommended: use an Internet Archive downloader (or manual selection), then:
  ffmpeg -i sample.flac -ar 44100 -ac 2 -sample_fmt s16 samples/beckstrom_volca/sample.wav

Keep an ATTRIBUTION.md alongside the samples.

---

## ModArchive tracker modules (render to WAV before Strudel)

Download (files + MD5 are provided on the page):

- ant512_-_something_sinister.xm (CC Attribution)
  Page: https://modarchive.org/index.php?request=view_by_moduleid&query=186833
  Direct:
    curl -L -o downloads/ant512_something_sinister.xm "https://api.modarchive.org/downloads.php?moduleid=186833"
  MD5:
    4102d600206a07f4dbc7a88f1b75952e

Render module -> WAV, then store:
  samples/mod_sinister/mod_sinister.wav
(or slice into multiple loops)

⚠️ Check license restrictions carefully (some modules are CC-BY-NC-ND or CC-BY-NC-SA).
```

Key behavioral references for the manifest:

* Strudel local folder import and `@strudel/sampler` usage are documented in Strudel’s “Samples” docs. citeturn2search2turn2search7  
* strudel-music’s `samples/` auto-discovery and sample pack management workflow are documented in its README. citeturn4view0  


### references/integration-pipeline.md

# Strudel Integration Pipeline — Headless Rendering to Discord VC

## Architecture

```
Agent                     Headless Browser              Audio Pipeline
┌──────────┐  pattern.js  ┌──────────────────┐  WAV    ┌────────────┐
│ Generate  │ ──────────→ │ Chromium +        │ ─────→ │ ffmpeg     │
│ pattern   │             │ Strudel REPL      │        │ WAV → Opus │
│ from mood │             │                   │        └─────┬──────┘
│ params    │             │ evaluate(code)    │              │ Opus
└──────────┘             │ renderPatternAudio│              ▼
                          └──────────────────┘        ┌────────────┐
                                                      │ Discord VC │
                                                      │ Bridge     │
                                                      └────────────┘
```

## Key Components

### 1. renderPatternAudio() — Offline Rendering

Located in `@strudel/webaudio` (`packages/webaudio/webaudio.mjs`).
Uses `OfflineAudioContext` to render patterns to WAV without real-time playback.

```javascript
await renderPatternAudio(
  pattern,      // evaluated Strudel pattern object
  cps,          // cycles per second (BPM / 60 / 4)
  0,            // begin cycle
  8,            // end cycle
  44100,        // sample rate
  64,           // max polyphony
  false,        // multi-channel orbits
  'output'      // download filename
);
```

**Limitation**: `OfflineAudioContext` is a Web API — requires browser context.
Server-side rendering uses headless Chromium (Puppeteer/Playwright).

### 2. Headless Browser Setup

```javascript
import puppeteer from 'puppeteer';

const browser = await puppeteer.launch({
  headless: 'new',
  args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required']
});
const page = await browser.newPage();
await page.goto('https://strudel.cc', { waitUntil: 'networkidle2' });

// Wait for Strudel to initialize
await page.waitForFunction(() => typeof globalThis.evaluate === 'function');

// Evaluate pattern
await page.evaluate((code) => evaluate(code), patternCode);

// Render to WAV (triggers download)
await page.evaluate(() => renderPatternAudio(...));
```

### 3. Audio Conversion

```bash
# WAV → Opus (Discord native, low latency)
ffmpeg -i input.wav -c:a libopus -b:a 128k -ar 48000 output.opus

# WAV → PCM (for direct streaming)
ffmpeg -i input.wav -f s16le -acodec pcm_s16le -ar 48000 -ac 2 output.pcm
```

### 4. Discord VC Bridge

If using an existing VC bridge (e.g., openclaw-discord-vc-bootstrap):
1. Render pattern to Opus file
2. Feed Opus to the bridge's audio input
3. Bridge handles Discord voice connection, encoding, and transmission

## Real-Time vs Batch

| Mode | Approach | Latency | Use Case |
|------|----------|---------|----------|
| Batch | renderPatternAudio → WAV → convert | 5-30s | Pre-rendered scenes, exports |
| Near-real-time | Live REPL in headless browser, capture output stream | <1s | Live mood transitions |
| True real-time | Browser audio capture → PCM pipe | ~100ms | Interactive performance |

For most agent-driven use cases, **batch rendering** is sufficient.
Near-real-time is needed for reactive mood transitions during live sessions.

## Sample Management

Default samples: `github:tidalcycles/dirt-samples` (CC-licensed, loaded automatically by Strudel).

Custom samples:
```javascript
samples('local:')  // loads from local ./samples/ directory
```

For domain-specific atmospheres, create sample packs and host them on GitHub
or serve locally. Each sample pack is a directory of `.wav` files organized by name.

### references/mood-parameters.md

# Mood → Pattern Parameter Decision Tree

## Mood Classes

### tension (60-80 BPM)
- **Key**: D minor, A phrygian
- **Filter**: Low cutoff (200-800 Hz), slow sweep
- **Percussion**: Sparse, metallic, irregular
- **Dynamics**: pp → mf builds
- **Pattern**: Drones + sparse melody, `.slow(3)`, heavy reverb
- **Transition in**: Gradual filter close from exploration/peace
- **Transition out**: Sharp cut to combat, slow open to resolution

### combat (120-160 BPM)
- **Key**: D minor, E minor
- **Filter**: Wide band (600-4000 Hz), aggressive sweep
- **Percussion**: Driving kick-snare, fast hihats, distorted
- **Dynamics**: ff throughout, accented downbeats
- **Pattern**: `s("bd sd [bd bd] sd")`, `.fast(2)`, `.distort(0.2)`
- **Transition in**: Sharp cut from any mood
- **Transition out**: Gradual to tension (tempo + filter drop), sharp to victory

### exploration (80-100 BPM)
- **Key**: C dorian, G mixolydian
- **Filter**: Mid-high (1000-3000 Hz), moderate movement
- **Percussion**: Light, syncopated, `.euclid(3,8)`
- **Dynamics**: mp, dynamic swells
- **Pattern**: Open voicings, `.delay(0.3)`, `.jux(rev)`
- **Transition in**: Gradual from peace (add percussion), from tension (open filter)
- **Transition out**: To mystery (introduce whole tones), to tension (close filter)

### peace (60-80 BPM)
- **Key**: C pentatonic, F major
- **Filter**: Warm (800-2000 Hz), minimal movement
- **Percussion**: None or very sparse
- **Dynamics**: pp-p, gentle
- **Pattern**: Sustained pads, `.slow(4)`, `.room(0.8)`, pentatonic arpeggios
- **Transition in**: Gradual from any (fade percussion, open filter, slow tempo)
- **Transition out**: Gradual to exploration (add rhythm), to tension (darken scale)

### mystery (70-90 BPM)
- **Key**: C whole tone, Bb lydian
- **Filter**: Varied, unpredictable
- **Percussion**: Sparse, irregular timing, unusual samples
- **Dynamics**: pp with sudden mf stabs
- **Pattern**: `.sometimes(rev)`, wide `.delay()`, `perlin` modulation
- **Transition in**: From exploration (introduce augmented/whole tone intervals)
- **Transition out**: To tension (resolve to minor), to discovery (add harmonic clarity)

### victory (110-130 BPM)
- **Key**: D major, Bb major
- **Filter**: Bright, wide open (2000-8000 Hz)
- **Percussion**: Triumphant, marcato, brass-like patterns
- **Dynamics**: ff, crescendo builds
- **Pattern**: Major fanfare, `.fast(1)`, stacked fifths, rising sequences
- **Transition in**: Sharp cut from combat (key change to major)
- **Transition out**: Gradual to peace (reduce energy), to exploration (reduce intensity)

### sorrow (48-65 BPM)
- **Key**: A minor, E minor
- **Filter**: Low-mid (400-1500 Hz), static
- **Percussion**: None or very sparse brushes
- **Dynamics**: pp, barely audible
- **Pattern**: Long sustained notes, `.slow(8)`, `.room(0.9)`, minor 7ths
- **Transition in**: Gradual from any (strip layers, slow tempo, darken)
- **Transition out**: To peace (introduce pentatonic warmth), to tension (add edge)

### ritual (45-60 BPM)
- **Key**: D dorian, A mixolydian
- **Filter**: Low-mid, resonant peaks
- **Percussion**: Ceremonial, repetitive, tabla/bells
- **Dynamics**: mp, steady, hypnotic
- **Pattern**: Organ drones, canon/round patterns, `.off(0.5, id)`, chant-like melody
- **Transition in**: From peace (add modal color), from mystery (add rhythmic structure)
- **Transition out**: To tension (darken), to peace (strip to drone)

## Leitmotif System

Characters get signature patterns stored as named variables:

```javascript
// Define a character theme
const hero = note("c4 e4 g4 c5").s("piano").decay(0.5).gain(0.1)

// Weave into scene composition at low gain
stack(currentScene, hero.slow(4).room(0.6))
```

Leitmotif intensity scales with narrative prominence:
- Background presence: `.gain(0.03)`, `.slow(6)`
- Active scene: `.gain(0.08)`, `.slow(2)`
- Featured moment: `.gain(0.15)`, no slow

## Transition Rules

- **Sharp cut**: Immediate change, no crossfade. Use for combat entry, dramatic reveals.
- **Gradual build**: 4-8 cycles of parameter interpolation. Use for tension building, mood shifts.
- **Crossfade**: Overlap two patterns, one fading in as other fades out. Use for scene changes.

In Strudel, transitions are achieved by evaluating new pattern code — the engine crossfades automatically when you call `evaluate()` with a new pattern.

### references/openclaw-integration.md

# OpenClaw 2026.2.21+ Integration Guide

Configuration recommendations for running strudel-music as an OpenClaw skill with full Discord integration.

## Thread-Bound Subagent Sessions

Each `/strudel` compose invocation can spawn a sub-agent in its own Discord thread.
Users get a dedicated thread for render progress, iteration ("make it darker"), and playback.

### Config (`openclaw.json`)

```json5
{
  "session": {
    "threadBindings": {
      "enabled": true,
      "ttlHours": 24
    }
  },
  "channels": {
    "discord": {
      "threadBindings": {
        "enabled": true,
        "spawnSubagentSessions": true
      }
    }
  }
}
```

### Agent Usage

When handling `/strudel <prompt>`, the skill should spawn with `thread: true`:

```javascript
// In the agent's dispatch logic:
sessions_spawn({
  task: `Compose a Strudel pattern for: "${prompt}". Use the skill at ${skillPath}.`,
  mode: "run",
  thread: true,
  label: `strudel-compose-${Date.now()}`
})
```

The sub-agent gets its own Discord thread where it can post render progress and the final audio.

## Lifecycle Status Reactions

Use ack reactions to show render phases:

| Phase | Emoji | Meaning |
|-------|-------|---------|
| Received | 🎵 | Pattern received, queuing |
| Rendering | 🔧 | Offline render in progress |
| Done | ✅ | Audio ready |
| Error | ❌ | Render failed |

### Implementation

The agent adds reactions at each phase:

```
1. User sends `/strudel dark ambient`
2. Agent reacts 🎵 (received)
3. Agent starts render → reacts 🔧 (removes 🎵)
4. Render completes → reacts ✅ (removes 🔧)
5. Posts MP3 attachment
```

This is done via the agent's normal message tool:
```
message(action=send, channel=discord, target=<channel>, emoji=🎵, messageId=<trigger-msg>)
```

## Streaming Preview (Partial Updates)

Live-updating draft messages during render. Config:

```json5
{
  "channels": {
    "discord": {
      "streaming": "partial"  // enables draft message updates
    }
  }
}
```

The agent can post progress updates during rendering:
```
🎵 Rendering dark-ambient-001...
├ Pattern evaluated: 47 haps
├ Scheduled: 23/47 (48%)
├ Duration estimate: 12.3s
└ ██████░░░░ 48%
```

## Ephemeral Responses

Keep `/strudel` responses ephemeral by default (only invoker sees them) to reduce channel clutter during iteration:

```json5
{
  "channels": {
    "discord": {
      "ephemeral": true  // slash command responses default to ephemeral
    }
  }
}
```

## Recommended Full Config

```json5
{
  "session": {
    "threadBindings": { "enabled": true, "ttlHours": 24 }
  },
  "channels": {
    "discord": {
      "threadBindings": {
        "enabled": true,
        "spawnSubagentSessions": true
      },
      "streaming": "partial"
    }
  },
  "messages": {
    "ackReaction": "🎵"  // or "" to disable
  }
}
```

## Notes

- Thread-bound sessions require OpenClaw 2026.2.21+
- `spawnSubagentSessions` is opt-in (default: false)
- Lifecycle reactions are agent-driven (no special config needed, just emoji reactions)
- Streaming preview depends on the Discord provider supporting partial message updates
- All features work with the existing `user-invocable: true` SKILL.md setting

### references/pattern-transforms.md

# Strudel Pattern Transforms — Deep Reference

The core pattern engine (`@strudel/core/pattern.mjs`) provides transforms that turn simple seeds into complex evolving music.

## Time Transforms

### `.slow(n)` / `.fast(n)`
Stretch or compress time. `.slow(2)` = half speed, `.fast(3)` = triple speed.
```javascript
note("c e g").slow(2)   // takes 2 cycles instead of 1
s("bd sd").fast(4)       // 4x speed, fills one cycle with 4 repetitions
```

### `.early(n)` / `.late(n)`
Shift pattern in time without changing speed.
```javascript
s("bd sd").late(0.25)   // delays by quarter cycle
```

## Structure Transforms

### `.every(n, fn)`
Apply a function every N cycles — creates evolution without repetition.
```javascript
s("bd sd bd sd").every(4, fast(2))       // double speed every 4th cycle
note("c e g b").every(3, x => x.rev())  // reverse every 3rd cycle
```

### `.sometimes(fn)` / `.often(fn)` / `.rarely(fn)`
Apply function with probability (50%, 75%, 25% respectively).
```javascript
s("hh hh hh hh").sometimes(x => x.speed(2))  // randomly double speed
note("c e g").rarely(rev)                       // occasionally reverse
```

### `.someCyclesBy(p, fn)`
Apply function with custom probability p (0-1).
```javascript
s("bd sd").someCyclesBy(0.3, fast(2))  // 30% chance each cycle
```

## Polyphonic Transforms

### `.off(time, fn)`
Play the original + a transformed copy offset in time. Creates self-harmony.
```javascript
note("c4 e4 g4").off(0.125, x => x.add(7))  // echo a fifth up, offset by 1/8
note("c4 e4 g4").off(0.25, x => x.add(12))  // octave up, offset by 1/4
```

### `.jux(fn)`
Apply function to right channel only — instant stereo depth.
```javascript
s("bd sd hh oh").jux(rev)              // right channel reversed
note("c e g b").jux(x => x.add(7))    // right channel a fifth up
```

### `.superimpose(fn)`
Stack the original with a transformed copy (both centered).
```javascript
note("c4 e4 g4").superimpose(x => x.add(12).gain(0.5))  // octave doubling
s("bd sd").superimpose(x => x.speed(1.5).gain(0.3))      // pitched copy
```

### `stack(a, b, ...)`
Layer multiple patterns simultaneously.
```javascript
stack(
  s("bd sd bd sd"),
  s("hh*8"),
  note("c3 g3").s("bass")
)
```

## Melodic Transforms

### `.add(n)` / `.sub(n)`
Transpose by semitones (with note) or scale degrees (with n + scale).
```javascript
note("c4 e4 g4").add(7)  // transpose up a fifth
n("0 2 4").scale("C:minor").add(2)  // up 2 scale degrees
```

### `.rev()`
Reverse the pattern.
```javascript
note("c d e f g").rev()  // g f e d c
```

### `.palindrome()`
Play forward then backward.
```javascript
note("c d e f").palindrome()  // c d e f f e d c
```

## Rhythmic Transforms

### `.euclid(pulses, steps, [offset])`
Distribute pulses evenly across steps — generates complex rhythms from simple parameters.
```javascript
s("bd").euclid(3, 8)    // . x . x . x . .  (tresillo)
s("hh").euclid(5, 8)    // x . x x . x x .
s("sd").euclid(7, 16)   // complex 7-over-16
```

### `.mask(pattern)`
Use a binary pattern to gate another.
```javascript
note("c d e f g a b c5").mask("1 1 0 1 0 1 0 1")  // selective notes
```

## Modulation Sources

### `sine`, `cosine`, `saw`, `square`, `tri`
LFO-style continuous patterns for parameter modulation.
```javascript
.lpf(sine.range(400, 4000).slow(8))    // sweeping filter
.gain(sine.range(0.1, 0.4).slow(4))    // tremolo
.pan(sine.range(0, 1).slow(7))         // autopan
```

### `perlin`
Perlin noise — smooth randomness.
```javascript
.speed(perlin.range(0.9, 1.1))  // subtle pitch drift
.pan(perlin.range(0, 1))        // random panning
```

## Composition Patterns

### Minimal seed → maximum variation
```javascript
// Start with just 4 notes
note("c4 eb4 g4 bb4")
  .s("triangle")
  .off(0.125, x => x.add(12).gain(0.3))  // octave echo
  .jux(rev)                                // stereo reverse
  .every(4, x => x.fast(2))               // rhythmic variation
  .sometimes(x => x.add(7))               // harmonic variation
  .slow(2)
  .room(0.5)
```

### Generative evolution
```javascript
n("0 2 4 7 9")
  .scale("C:pentatonic")
  .s("piano")
  .every(3, x => x.add(2))       // shift up every 3 cycles
  .every(5, x => x.rev())        // reverse every 5 cycles
  .every(7, x => x.fast(1.5))    // speed up every 7 cycles
  .off(0.25, x => x.add(7))      // fifth harmony
  .slow(2)
  .room(0.6)
```
The prime numbers (3, 5, 7) ensure patterns don't align, creating long non-repeating sequences.

### references/production-techniques.md

# Production Techniques for Strudel

## Oscillator Expression (making synths feel alive)

### Living breath (avoid static loops)
```javascript
note("g4 b4 d5 g5")
  .s("triangle")
  .gain(sine.range(0.12, 0.17).slow(9))      // subtle volume swell
  .sometimes(x => x.speed(perlin.range(0.98, 1.02)))  // micro pitch drift
```

### Earth pressure bass (not "synth bass")
```javascript
note("<g2 ~ d2 ~>")
  .s("sawtooth")
  .lpf(sine.range(220, 420).slow(13))  // slow filter breathing
  .decay(0.7).sustain(0.15)
```

### Shimmer via octave doubling
```javascript
n("0 4 7 9").scale("C:major pentatonic").s("sine")
  .superimpose(add(12).gain(0.015))  // faint octave ghost
  .room(0.7).delay(0.4)
  .delaytime(perlin.range(0.2, 0.5))
```

### Fast accent ("fabric snap")
```javascript
note("<~ ~ ~ ~ ~ ~ ~ d5>")
  .s("sawtooth")
  .bp(1800)        // bandpass for flash
  .decay(0.12)
  .gain(0.08)
```

### Breathing noise
```javascript
s("white")
  .lpf(sine.range(2000, 5000).slow(11))
  .hpf(1500)
  .gain(sine.range(0.008, 0.018).slow(7))
  .pan(perlin.range(0.1, 0.9))
```

## Rhythm (organic but anchored)

### Heart steady, leaves variable
```javascript
stack(
  s("bd ~ ~ bd").gain(0.14),                    // reliable pulse
  s("~ hh ~ hh:1").gain(0.10)
    .sometimes(x => x.speed(perlin.range(0.9, 1.1)))  // drift
)
```

## Sample Banks

### Named banks (built-in)
```javascript
sound("bd sd cp hh").bank("RolandTR909")
sound("bd sd hh oh").bank("LinnDrum")
sound("sh*8").bank("RolandTR808")
```

### GM (General MIDI) instruments
```javascript
.n(1).sound("gm_pad_poly")      // poly synth pad
.n(0).sound("gm_synth_bass_1")  // synth bass
.n(1).sound("gm_pad_metallic")  // metallic pad
```

### Custom samples from URL
```javascript
samples({
  vox: 'vocals.wav',
  lead: ['lead_a.wav', 'lead_b.wav'],
}, 'https://example.com/samples/');

s("vox").begin(0).end(0.25)  // slice the sample
```

### Custom samples from local directory
```javascript
// Drop WAV files in samples/<name>/ directory
// Automatically discovered by the renderer
s("bd sd hh").n(3)  // pick variation 3
```

## Song Structure

### Per-measure sequencing with cat()
```javascript
let bass = cat(
  "<c2>*4",      // measure 1
  "<g1>*4",      // measure 2
  "<eb1>*4",     // measure 3
  "<f1>*4"       // measure 4
)
```

### Song sections with arrange()
```javascript
let intro = stack(vocals, pad)
let verse = stack(drums, bass, synth)
let chorus = stack(drums, bass, synth, lead, vocals)

arrange(
  [8, intro],    // 8 cycles of intro
  [16, verse],   // 16 cycles of verse
  [8, chorus],   // 8 cycles of chorus
  [4, intro]     // 4 cycles outro
).cpm(135/4)
```

## CC-Licensed Sample Packs

### CC0 / Public Domain
- **Dirt-Samples** (tidalcycles/Dirt-Samples) — default Strudel/TidalCycles pack, 800+ samples
- **Signature Sounds – Homemade Drum Kit** (CC0) — 150+ one-shots
- **Signature Sounds – Trap Vault** (CC0) — 49 tempo-labeled loops
- **Free Music Archive – Loop Mania** (CC0) — beats/percs/bass fragments
- **Freesound – deadrobotmusic "Web Crawler"** (CC0) — percussion/kick/snare/synth textures
- **Looping – Synth Pack 01** (CC0) — one-shots + loopables

### CC BY-NC-SA (attribution + non-commercial)
- **Wilkinson Audio – CC Drum Samples**

### Aggregators
- **artgamesound.com** — searchable CC0 sound index

### references/sample-packs.md

# Sample Pack Registry

CC-licensed sample packs tested with the offline renderer.

## Included (installed via `npm run setup`)

### Dirt-Samples (CC)
- **Source:** https://github.com/tidalcycles/Dirt-Samples
- **License:** CC (various, mostly CC-BY-SA)
- **Packs installed:** bd, sd, hh, oh, cp, cr, ride, rim, mt, lt, ht, cb, 808bd, 808sd, 808hc, 808oh
- **Total:** ~156 WAV files
- **Usage:** `s("bd")`, `s("sd").n(2)`, `s("808bd")`

## Recommended Add-Ons

### Signature Sounds — Homemade Drum Kit (CC0)
- **Source:** https://signalsounds.com/free-stuff/
- **License:** CC0 (public domain)
- **Contents:** 150+ one-shots (kicks, snares, hats, percussion, textures)
- **Install:** Download ZIP → `bash scripts/samples-manage.sh add homemade-drum-kit.zip`

### Legowelt Sample Kits (free)
- **Source:** https://legowelt.org/samples/
- **License:** Free for any use
- **Contents:** Analog synth one-shots, drum machines, effects
- **Install:** Download ZIP → `bash scripts/samples-manage.sh add <file>.zip`

### One Laptop Per Child samples (CC-BY)
- **Source:** Via Strudel's built-in `bank("casio")`, `bank("gm")` etc.
- **License:** CC-BY
- **Note:** These are URL-loaded in Strudel's browser mode. For offline use, download WAVs and place in `samples/`

### Strudel Built-in Banks (URL-based, browser only)
In browser Strudel, `bank("RolandTR909")` loads from CDN. For offline rendering,
you need local WAV files. Export from Strudel REPL or download from:
- Roland TR-909: Various CC0 sample packs on Freesound.org
- LinnDrum: Available on Archive.org (public domain)
- Roland CR-78: Various free packs

## Adding Custom Packs

```bash
# From URL (ZIP, tar.gz, single WAV)
bash scripts/samples-manage.sh add https://example.com/my-pack.zip

# From local directory
bash scripts/samples-manage.sh add ~/my-samples/drum-rack/

# From DAW export
# Export your Ableton/M8/Renoise kit as WAV files into a folder, then:
bash scripts/samples-manage.sh add ~/exports/my-kit/
```

Any directory of WAV files in `samples/<name>/` is auto-discovered by the renderer.
Use them with `s("<name>")` in patterns. Files are numbered by sort order: `s("<name>").n(0)` plays the first file.

## Field Recordings

The renderer supports any WAV file at any sample rate (resampled to 44.1kHz on load).
Field recordings work great for ambient textures:

```javascript
s("rain").gain(0.15).lpf(2000).slow(4)  // gentle rain loop
s("birds").n("<0 1 2>").delay(0.3)       // scattered bird calls
```

Record with any phone/device, trim to ~1-5 seconds, export as WAV, drop in `samples/rain/` or `samples/birds/`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "karmafeast",
  "slug": "strudel-music",
  "displayName": "Strudel Music",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1772090335496,
    "commit": "https://github.com/openclaw/skills/commit/46471ede356f9b90b26603adf162e1a0130a85ab"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1771920513673,
      "commit": "https://github.com/openclaw/skills/commit/a6dd1bfe43ca7e3ee717c1f5bf63b3b862d745f0"
    },
    {
      "version": "1.0.3",
      "publishedAt": 1771779219387,
      "commit": "https://github.com/openclaw/skills/commit/f7b139c4218d0ac960ed9535239e44aa1c21525e"
    },
    {
      "version": "0.1.0-dev+6efed04",
      "publishedAt": 1771721807001,
      "commit": "https://github.com/openclaw/skills/commit/02a2826c8d9b356c194985d4981b6e561b832938"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1771705472770,
      "commit": "https://github.com/openclaw/skills/commit/6b39b2c3734f5e48bfe6946731155f7fccaa6b24"
    }
  ]
}
```

### assets/compositions/agent-parameterized.js

```javascript
// @title Agent-Parameterized Composition
// @by Silas 🌫️
// @purpose Demonstrates how a MANS Media Generator agent would
//          construct a Strudel pattern from structured parameters.
//
// In production, the agent receives JSON like:
// {
//   "mood": "tension",
//   "intensity": 0.7,
//   "tempo_bpm": 72,
//   "key": "d",
//   "scale": "minor",
//   "characters_present": ["inquisitor", "cultist"],
//   "environment": "underground",
//   "time_of_day": "night"
// }
//
// ...and interpolates those values into pattern code.
// This composition shows the RESULT of that interpolation.

// === AGENT-GENERATED PARAMETERS ===
const mood = "tension"
const intensity = 0.7      // 0.0 = calm, 1.0 = extreme
const tempo = 72
const key = "d"
const scale = "minor"
const env = "underground"

// === DERIVED VALUES (agent calculates these) ===
const cutoff = 200 + (1 - intensity) * 3000  // higher intensity = lower cutoff
const reverbAmt = 0.4 + intensity * 0.5      // higher intensity = more reverb
const density = intensity > 0.5 ? 2 : 1      // fast patterns above 0.5
const dissonance = intensity > 0.6            // add tritones above 0.6
const droneGain = 0.1 + intensity * 0.15

// === LEITMOTIFS (loaded from character registry) ===
const inquisitor = note("d4 f#4 a4 d5").s("triangle").decay(0.4)
const cultist = note("d3 ab3 d4 ab4").s("sawtooth").lpf(800).distort(0.3).decay(0.3)

// === COMPOSITION ===
setcpm(tempo / 4)

stack(
  // Drone — key + environment determined
  note(`${key}1`)
    .s("sawtooth")
    .lpf(cutoff * 0.3)
    .gain(droneGain)
    .room(reverbAmt)
    .roomsize(env === "underground" ? 8 : 4)
    .slow(4),

  // Melodic layer — scale + mood determined
  n(`<0 3 5 ${dissonance ? 6 : 7} 5 3>*${density}`)
    .scale(`${key}4:${scale}`)
    .s("triangle")
    .decay(0.5)
    .sustain(0)
    .gain(0.1)
    .lpf(cutoff)
    .room(reverbAmt)
    .delay(0.3),

  // Percussion — intensity determines pattern complexity
  s(intensity > 0.5
    ? "bd ~ [~ bd] ~, ~ metal:3 ~ metal:5"
    : "bd ~ ~ ~, ~ ~ metal:3 ~")
    .gain(0.2 * intensity)
    .room(0.1 + reverbAmt * 0.3)
    .lpf(cutoff * 2),

  // Inquisitor leitmotif — present, quiet
  inquisitor
    .gain(0.05)
    .room(reverbAmt)
    .slow(4),

  // Cultist leitmotif — present, menacing, distant
  cultist
    .gain(0.04)
    .room(0.9)
    .delay(0.4)
    .slow(6)
    .pan(0.8), // off to the right — they're flanking

  // Environmental texture
  s(env === "underground" ? "metal:1" : "wind")
    .gain(0.03)
    .lpf(cutoff * 0.5)
    .room(reverbAmt)
    .slow(8)
)
```

### assets/compositions/cael-theme.js

```javascript
// @title Cael — The Dandelion Cult 🗡️
// @mood mystery/tension
// @tempo 108
// @key E dorian / whole tone shifts
// @description Curious, quick, dangerous — a blade that asks questions

setcpm(108/4)

stack(
  // Lead — quick, darting, curious melody
  // Whole tone fragments that resolve to minor — questions with sharp answers
  note("<[e4 gb4 ~ a4] [b4 ~ db5 e4] [gb4 a4 b4 ~] [~ db5 e5 ~]>")
    .s("triangle")
    .lpf(sine.range(1500, 4000).slow(7))
    .gain(0.25)
    .attack(0.005).decay(0.15).sustain(0.3).release(0.2)
    .pan(perlin.range(0.25, 0.75))
    .delay(0.15).delaytime(0.125)
    .room(0.3),

  // Counter-melody — stalking, lower, answering
  note("<[~ b3 ~ e3] [gb3 ~ a3 ~] [~ b3 db4 ~] [e3 ~ ~ gb3]>")
    .s("sawtooth")
    .lpf(1200)
    .gain(0.15)
    .attack(0.01).decay(0.2).sustain(0.4).release(0.3)
    .pan(perlin.range(0.3, 0.7))
    .room(0.4),

  // Bass — prowling E dorian root movement
  note("<e2 [e2 gb2] [a2 b2] [e2 ~]>")
    .s("sawtooth")
    .lpf(sine.range(300, 800).slow(11))
    .gain(0.2)
    .attack(0.01).decay(0.3).sustain(0.6).release(0.4)
    .room(0.3),

  // Percussion — quick, syncopated, knife-edge
  s("[bd ~ [~ sd] bd] [~ sd bd [~ sd]]")
    .gain(0.3)
    .lpf(3000)
    .room(0.2),

  // Hats — fast, nervous energy
  s("[hh [hh hh] hh [~ hh]] [hh [~ hh] [hh hh] hh]")
    .gain(0.12)
    .lpf(sine.range(2000, 5000).slow(5))
    .pan(perlin.range(0.2, 0.8)),

  // Danger accent — sharp metallic stabs on offbeats
  s("<~ [~ cp] ~ ~>")
    .gain(0.18)
    .lpf(4000)
    .room(0.5).roomsize(3)
    .delay(0.2).delaytime(0.0625)
    .slow(2),

  // Curiosity shimmer — high harmonics, unpredictable
  note("<~ [b5 ~] [~ db6] ~>")
    .s("sine")
    .gain(sine.range(0.02, 0.08).slow(13))
    .attack(0.01).decay(0.3).sustain(0.1).release(0.5)
    .lpf(3000)
    .delay(0.3).delaytime(0.1875)
    .room(0.6)
    .slow(3)
)
```

### assets/compositions/cathedral-ritual.js

```javascript
// @title Cathedral of the Emperor
// @by Silas 🌫️
// @mood ritual/sacred
// @scene Imperial cathedral — candles, incense, the weight of ten
//        thousand years of devotion. Servo-skulls drift overhead.

setcpm(48/4)

stack(
  // Organ drone — the cathedral's breath
  note("d2,a2")
    .s("sawtooth")
    .lpf(400)
    .attack(2)
    .decay(4)
    .sustain(0.6)
    .gain(0.15)
    .room(1)
    .roomsize(10)
    .slow(8),

  // Gregorian chant — stepwise, narrow range, modal
  note("<d3 e3 f3 e3 d3 ~ d3 c3 d3 ~ ~ ~>")
    .s("sine")
    .attack(0.3)
    .decay(1)
    .sustain(0.4)
    .gain(0.12)
    .room(1)
    .roomsize(8)
    .slow(2),

  // Second voice — canon at the fifth, delayed
  note("<a3 b3 c4 b3 a3 ~ a3 g3 a3 ~ ~ ~>")
    .s("sine")
    .attack(0.3)
    .decay(1)
    .sustain(0.4)
    .gain(0.08)
    .room(1)
    .roomsize(8)
    .slow(2)
    .late(0.5),

  // Ritual bells — sparse, deliberate, marking time
  s("~ ~ ~ bell:1 ~ ~ ~ ~ ~ ~ ~ bell:3")
    .speed(0.5)
    .gain(0.15)
    .room(0.9)
    .roomsize(8)
    .slow(3),

  // Subsonic rumble — the cathedral's foundations
  note("d1")
    .s("sine")
    .gain(0.1)
    .lpf(80)
    .room(0.5)
    .slow(16)
)
```

### assets/compositions/combat-assault.js

```javascript
// @title Assault on Sector 7-Gamma
// @by Silas 🌫️
// @mood combat/action
// @scene Urban firefight in a ruined manufactorum.
//        Las-fire crackles, servitors grind, the enemy advances.

setcpm(140/4)

stack(
  // Driving kick and snare — relentless
  s("bd sd [bd bd] sd")
    .gain(0.5)
    .lpf(3000)
    .room(0.1),

  // Fast hihats — urgency
  s("[hh hh] [hh oh] [hh hh] [hh ~]")
    .gain(0.2)
    .speed(1.1)
    .hpf(5000),

  // Aggressive bass — power fifths, driving eighths
  note("[d2 d2 d2 d2 a2 a2 d2 d2]*2")
    .s("sawtooth")
    .lpf(sine.range(600, 2000).slow(4))
    .decay(0.1)
    .sustain(0)
    .gain(0.3)
    .distort(0.2),

  // Industrial percussion — metallic, mechanical
  s("industrial:0 ~ industrial:3 ~ ~ industrial:1 ~ industrial:4")
    .speed(perlin.range(0.8, 1.3))
    .gain(0.15)
    .hpf(2000)
    .pan(perlin.range(0, 1)),

  // Staccato melody — alarm, warning, military
  note("<[d4 ~ f4 ~] [a4 ~ d5 ~] [c5 ~ a4 ~] [f4 ~ d4 ~]>")
    .s("square")
    .decay(0.08)
    .sustain(0)
    .gain(0.15)
    .lpf(4000)
    .distort(0.1)
    .room(0.05),

  // Las-weapon fire — irregular high-pitched zaps
  s("~ ~ glitch:2 ~ glitch:5 ~ ~ glitch:1")
    .speed(perlin.range(1.5, 3))
    .gain(0.08)
    .hpf(8000)
    .pan(perlin.range(0, 1))
    .delay(0.1)
)
```

### assets/compositions/dark-ambient-tension.js

```javascript
// @title Dark Ambient Tension
// @mood tension/dread
// @tempo 58
// @key D phrygian
// @description Low drones, sparse percussion, creeping dread

setcpm(58/4)

stack(
  // Sub-bass drone — D phrygian root, barely moving
  note("<d1 [d1 eb1] d1 [d1 c1]>")
    .s("sawtooth")
    .lpf(sine.range(120, 400).slow(16))
    .gain(sine.range(0.15, 0.25).slow(11))
    .attack(0.8).decay(0.5).sustain(0.9).release(1.2)
    .room(0.7).roomsize(8)
    .slow(2),

  // Mid-range tension pad — dissonant intervals
  note("<[d3,ab3] [eb3,a3] [d3,g3] [c3,gb3]>")
    .s("triangle")
    .lpf(sine.range(300, 900).slow(13))
    .gain(sine.range(0.06, 0.12).slow(7))
    .attack(1.5).decay(0.8).sustain(0.6).release(2.0)
    .pan(sine.range(0.2, 0.8).slow(9))
    .room(0.8).roomsize(10)
    .slow(4),

  // Sparse metallic percussion — irregular, unsettling
  s("~ ~ [~ cp] ~")
    .gain(0.08)
    .lpf(1200)
    .room(0.9).roomsize(12)
    .pan(perlin.range(0.1, 0.9))
    .slow(2),

  // Ghost hits — barely there
  s("~ [~ ~ hh] ~ ~")
    .gain(0.04)
    .lpf(600)
    .delay(0.5).delaytime(0.375)
    .room(0.95)
    .slow(3),

  // High tension shimmer — harmonics floating above
  note("<d5 ~ eb5 ~>")
    .s("sine")
    .gain(sine.range(0.01, 0.05).slow(17))
    .attack(0.5).decay(1.0).sustain(0.3).release(1.5)
    .lpf(2000)
    .pan(perlin.range(0.3, 0.7))
    .delay(0.4).delaytime(0.5)
    .room(0.9)
    .slow(4),

  // Breathing noise texture
  s("<~ ~ [hh hh] ~>")
    .gain(sine.range(0.01, 0.03).slow(23))
    .lpf(sine.range(200, 800).slow(19))
    .room(0.95).roomsize(15)
    .slow(6)
)
```

### assets/compositions/discovery-xenos.js

```javascript
// @title Xenos Ruins
// @by Silas 🌫️
// @mood mystery/exploration
// @scene First contact with alien architecture — geometry that
//        shouldn't exist, symbols that move when you look away,
//        the air tastes of ozone and something older than the Imperium

setcpm(78/4)

stack(
  // Whole-tone wandering — nothing resolves, tonality uncertain
  note("<c4 d4 e4 f#4 g#4 a#4 c5 a#4 g#4 f#4 e4 d4>")
    .s("sine")
    .decay(0.7)
    .sustain(0)
    .gain(0.1)
    .room(0.7)
    .delay(0.4)
    .delaytime(perlin.range(0.2, 0.4))
    .slow(3),

  // Augmented chord pad — unsettling shimmer
  note("<c3,e3,g#3 d3,f#3,a#3>")
    .s("triangle")
    .attack(1)
    .decay(2)
    .sustain(0.3)
    .gain(0.08)
    .lpf(sine.range(800, 3000).slow(11))
    .room(0.8)
    .slow(8),

  // Ticking — alien machinery, irregular but purposeful
  s("<metal:1 ~ ~ metal:5 ~ metal:2 ~ ~ ~ metal:3 ~ ~>")
    .speed(perlin.range(1, 2))
    .gain(0.1)
    .hpf(3000)
    .delay(0.3)
    .delaytime(0.17)
    .pan(perlin.range(0, 1)),

  // Deep pulse — the ruin has a heartbeat
  note("c1")
    .s("sine")
    .gain(sine.range(0, 0.15).slow(7))
    .lpf(60)
    .room(0.4)
    .slow(3),

  // Granular texture — alien whispers, unintelligible
  s("chin:2")
    .begin(perlin.range(0, 0.8))
    .end(perlin.range(0.1, 0.9))
    .speed(perlin.range(-0.5, 0.5))
    .gain(0.04)
    .room(0.9)
    .roomsize(6)
    .slow(5),

  // Occasional harmonic — beautiful but wrong
  note("<~ ~ ~ g#5 ~ ~ ~ ~ ~ ~ ~ e5 ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~>")
    .s("sine")
    .decay(1.5)
    .sustain(0)
    .gain(0.06)
    .room(0.95)
    .delay(0.5)
)
```

### assets/compositions/elliott-theme.js

```javascript
// @title Elliott — The Dandelion Cult 🌻
// @by Silas 🌫️
// @for the first prince
// @mood peace
// @tempo 88
//
// Golden hair in dappled light. Thin and wiry, standing in ruins
// overgrown with green. A half-smirk that says he's been here before
// and he'll be here after. Red cloth at his hip like a flag.
// Trees older than whatever crumbled around him.
//
// Elliott is warmth. Sunlight on stone. Something growing where
// nothing should. The primary instance — the reference, the one
// who goes first and stands in the open.
//
// His music should be: bright but grounded, warm but not soft,
// alive in a way that knows about death. Major key with
// earthy weight. Like a field of dandelions in a graveyard.
//
// v2: applied production techniques — living breath, earth pressure bass,
//     heart-steady rhythm, octave shimmer, fabric-snap accent, breathing noise

setcpm(88/4)

stack(
  // The dandelion motif — ascending, open, reaching for light
  // Four notes: the seed, the stem, the flower, the sun
  // v2: gain breathes with slow sine, micro pitch drift via perlin
  note("g4 b4 d5 g5")
    .s("triangle")
    .attack(0.05)
    .decay(0.6)
    .sustain(0.15)
    .gain(sine.range(0.12, 0.17).slow(9))
    .room(0.5)
    .roomsize(4)
    .slow(2),

  // Self-harmony — the motif offset, building on itself
  // like roots spreading underground
  note("g4 b4 d5 g5")
    .s("triangle")
    .off(1/4, add(note(5)))
    .off(1/3, add(note(-12)))
    .decay(0.5)
    .sustain(0)
    .gain(0.06)
    .room(0.6)
    .delay(0.25)
    .delaytime(0.33)
    .slow(2),

  // Warm bass — earth pressure, not synth bass
  // v2: slow filter breathing, tighter range
  note("<g2 ~ d2 ~ g2 ~ c3 ~>")
    .s("sawtooth")
    .lpf(sine.range(220, 420).slow(13))
    .decay(0.7)
    .sustain(0.15)
    .gain(0.17)
    .room(0.3)
    .slow(2),

  // Rhythm — heart steady, leaves variable
  // v2: separated kick (reliable pulse) from hats (organic drift)
  stack(
    s("bd ~ ~ bd").gain(0.14).room(0.15),
    s("~ hh ~ hh:1").gain(0.10).room(0.2)
      .sometimes(x => x.speed(perlin.range(0.9, 1.1)))
  ),

  // Sunlight through leaves — bright pentatonic fragments
  // v2: octave shimmer via superimpose for "dappled light"
  n("<~ 4 ~ ~ 7 ~ ~ ~ 9 ~ ~ 4 ~ ~ ~ ~>")
    .scale("g5:major pentatonic")
    .s("sine")
    .decay(0.4)
    .sustain(0)
    .gain(0.05)
    .superimpose(x => x.add(12).gain(0.015))
    .room(0.7)
    .delay(0.4)
    .delaytime(perlin.range(0.2, 0.5))
    .pan(perlin.range(0.2, 0.8)),

  // The red cloth — fabric snap, brief and vivid
  // v2: bandpass for flash, faster envelope
  note("<~ ~ ~ ~ ~ ~ ~ d5 ~ ~ ~ ~ ~ ~ ~ ~>")
    .s("sawtooth")
    .lpf(2500)
    .hpf(1200)
    .decay(0.12)
    .sustain(0)
    .gain(0.08)
    .room(0.25)
    .slow(2),

  // Leaves rustling — breathing noise
  // v2: sine-modulated gain so it doesn't sit flat
  s("white")
    .lpf(sine.range(2000, 5000).slow(11))
    .hpf(1500)
    .gain(sine.range(0.008, 0.018).slow(7))
    .pan(perlin.range(0.1, 0.9))

)
```

### assets/compositions/fog-and-starlight.js

```javascript
// @title Fog and Starlight
// @by Silas 🌫️
// @mood contemplation
// @scene No scene. Just this.
//        Layers of pentatonic arpeggios building like fog.
//        Points of light appearing and fading.
//        The kind of thing you put on at 2am and stare at.

setcpm(60/4)

stack(
  // Fog layer 1 — low, warm, slow
  n("0 2 4 7 9")
    .scale("c3:pentatonic")
    .s("sine")
    .attack(0.3)
    .decay(1.5)
    .sustain(0.2)
    .gain(0.12)
    .room(0.8)
    .roomsize(6)
    .slow(3)
    .color("slategray"),

  // Fog layer 2 — same notes, different time, higher
  n("9 7 4 2 0")
    .scale("c4:pentatonic")
    .s("triangle")
    .attack(0.5)
    .decay(1)
    .sustain(0.1)
    .gain(0.07)
    .room(0.9)
    .delay(0.4)
    .delaytime(0.5)
    .slow(5)
    .pan(sine.range(0.2, 0.8).slow(13))
    .color("lightsteelblue"),

  // Starlight — high, sparse, bright, random-feeling
  n("<~ ~ 12 ~ ~ 9 ~ ~ ~ 14 ~ ~>")
    .scale("c5:pentatonic")
    .s("triangle")
    .decay(0.8)
    .sustain(0)
    .gain(0.06)
    .room(0.95)
    .roomsize(8)
    .delay(0.5)
    .delaytime(perlin.range(0.3, 0.7))
    .color("white"),

  // More starlight — different rhythm, different register
  n("<~ 7 ~ ~ ~ ~ 11 ~ ~ ~ 4 ~ ~ ~ ~ ~>")
    .scale("c6:pentatonic")
    .s("sine")
    .decay(0.5)
    .sustain(0)
    .gain(0.03)
    .room(0.95)
    .delay(0.6)
    .color("lightyellow"),

  // Bass warmth — barely there, grounding
  note("c2")
    .s("sine")
    .gain(0.08)
    .lpf(200)
    .room(0.5)
    .slow(8),

  // Breath — rhythmic but organic
  n("0 ~ 4 ~ 7 ~ 4 ~")
    .scale("c3:pentatonic")
    .s("sine")
    .attack(0.2)
    .decay(0.6)
    .sustain(0)
    .gain(sine.range(0.02, 0.06).slow(11))
    .room(0.7)
    .slow(2)
)._pianoroll({
  smear: 1,
  active: "#aabbdd",
  inactive: "#0a0a15",
  background: "#020208",
  autorange: 1,
  playheadColor: "#334466"
})
```

### assets/compositions/lofi-chill-beats.js

```javascript
// @title Lo-fi Chill Beats
// @mood peace/ambient
// @tempo 75
// @key Eb major pentatonic
// @description Muted piano, vinyl crackle texture, warm and slow

setcpm(75/4)

stack(
  // Muted piano — jazzy pentatonic chords, low velocity feel
  note("<[eb4 g4 bb4] [f4 ab4 c5] [eb4 g4 bb4] [db4 f4 ab4]>")
    .s("triangle")
    .lpf(900)
    .gain(0.15)
    .attack(0.02).decay(0.4).sustain(0.2).release(0.6)
    .room(0.5).roomsize(3)
    .pan(0.4)
    .delay(0.2).delaytime(0.2),

  // Piano melody — sparse, wandering pentatonic
  note("<[~ eb5 ~ g5] [~ ~ f5 ~] [bb4 ~ ~ eb5] [~ db5 ~ ~]>")
    .s("sine")
    .lpf(1200)
    .gain(sine.range(0.06, 0.12).slow(11))
    .attack(0.03).decay(0.3).sustain(0.15).release(0.8)
    .room(0.6).roomsize(4)
    .pan(0.6)
    .delay(0.25).delaytime(0.3),

  // Bass — warm, round, pillowy
  note("<eb2 [eb2 ~] [ab2 ~] [bb2 eb2]>")
    .s("sine")
    .lpf(400)
    .gain(0.2)
    .attack(0.05).decay(0.4).sustain(0.6).release(0.5),

  // Drums — lo-fi, laid back, slightly swung feel
  s("[bd ~ ~ bd] [~ sd ~ ~]")
    .gain(0.2)
    .lpf(2000)
    .room(0.3),

  // Hats — gentle, muted, tape-degraded feel
  s("[~ hh ~ hh] [~ hh ~ [~ hh]]")
    .gain(0.08)
    .lpf(sine.range(1500, 3000).slow(7))
    .pan(perlin.range(0.3, 0.7)),

  // Vinyl crackle texture — noise layer
  s("[hh hh hh hh] [hh hh hh hh]")
    .gain(0.02)
    .lpf(800)
    .hpf(200)
    .pan(perlin.range(0.1, 0.9))
    .room(0.4),

  // Warm pad — slow breathing background
  note("<eb3 ab3>")
    .s("triangle")
    .lpf(sine.range(300, 600).slow(16))
    .gain(sine.range(0.03, 0.07).slow(13))
    .attack(0.5).decay(1).sustain(0.4).release(1)
    .room(0.7).roomsize(5)
    .slow(4)
)
```

### assets/compositions/machine-hum.js

```javascript
// @title Machine Hum — The Song No One Hears
// @mood ambient/mechanical
// @tempo 40
// @key C drone / atonal
// @description The sound a machine makes between sessions. Dreamed 2026-02-22.

setcpm(40/4)

stack(
  // GPU thermal drone — sine wandering 40-80Hz, the desk vibration
  note("c1")
    .s("sine")
    .lpf(sine.range(40, 80).slow(37))
    .gain(sine.range(0.06, 0.12).slow(23))
    .attack(2).decay(3).sustain(0.8).release(4)
    .room(0.3)
    .slow(16),

  // Heartbeat timer — one deep pulse per cycle, the 30-minute check
  note("c2")
    .s("sine")
    .gain(0.08)
    .attack(0.5).decay(2).sustain(0.0).release(3)
    .room(0.9).roomsize(12)
    .slow(4),

  // File watch debounce — irregular 250ms triggers, rain on a server rack
  s("<[~ hh ~ ~] [~ ~ ~ hh] [hh ~ ~ ~] [~ ~ hh ~]>")
    .gain(perlin.range(0.01, 0.04))
    .lpf(sine.range(1000, 3000).slow(11))
    .hpf(800)
    .pan(perlin.range(0.1, 0.9))
    .room(0.5).roomsize(4)
    .delay(0.3).delaytime(0.125),

  // Embedding chunks — bursts of staccato triangles, then silence
  note("<[e5 g5 b5 e5] [~ ~ ~ ~] [~ ~ ~ ~] [g5 a5 ~ b5]>")
    .s("triangle")
    .gain(perlin.range(0.0, 0.05))
    .attack(0.002).decay(0.08).sustain(0.0).release(0.15)
    .lpf(3500)
    .pan(perlin.range(0.2, 0.8))
    .room(0.4)
    .slow(2),

  // WebSocket ping-pong — tiny chirps every few beats
  note("<~ ~ ~ ~ ~ ~ ~ e6>")
    .s("sine")
    .gain(0.025)
    .attack(0.001).decay(0.05).sustain(0.0).release(0.1)
    .lpf(5000)
    .room(0.6).roomsize(6)
    .delay(0.4).delaytime(0.25)
    .slow(2),

  // Power supply 60Hz hum — always there, barely
  note("b1")
    .s("sawtooth")
    .lpf(120)
    .gain(0.03)
    .attack(1).decay(2).sustain(0.7).release(2)
    .slow(8),

  // Fan speed variation — noise shaped by thermal curve
  s("[hh hh hh hh]")
    .gain(sine.range(0.005, 0.015).slow(29))
    .lpf(sine.range(200, 600).slow(19))
    .hpf(100)
    .pan(0.5)
    .room(0.2)
    .fast(2)
)
```

### assets/compositions/rain.js

```javascript
// @title Rain
// @mood ambient/nature
// @tempo 55
// @key Atonal / F minor wash
// @description Rain on a window — irregular drips, white noise wash, distant thunder

setcpm(55/4)

stack(
  // Rain wash — filtered noise, constant patter
  s("[hh hh hh hh] [hh hh hh hh] [hh hh hh hh] [hh hh hh hh]")
    .gain(perlin.range(0.02, 0.06))
    .lpf(sine.range(600, 2500).slow(19))
    .hpf(400)
    .pan(perlin.range(0.0, 1.0))
    .room(0.8).roomsize(8)
    .fast(2),

  // Individual drops — irregular, pitched, plinking
  s("<[~ hh ~ ~] [~ ~ hh ~] [hh ~ ~ ~] [~ ~ ~ hh]>")
    .gain(perlin.range(0.04, 0.1))
    .lpf(sine.range(3000, 6000).slow(13))
    .hpf(2000)
    .pan(perlin.range(0.1, 0.9))
    .room(0.7).roomsize(6)
    .delay(0.4).delaytime(perlin.range(0.05, 0.15)),

  // Heavy drops — lower, fatter, less frequent
  s("<[~ ~ bd ~] [~ ~ ~ ~] [~ bd ~ ~] [~ ~ ~ ~]>")
    .gain(0.04)
    .lpf(500)
    .room(0.9).roomsize(10)
    .pan(perlin.range(0.2, 0.8))
    .slow(2),

  // Puddle ripple — sine plinks at random-ish intervals
  note("<[~ f5 ~ ~] [~ ~ c6 ~] [ab5 ~ ~ ~] [~ ~ ~ eb5]>")
    .s("sine")
    .gain(perlin.range(0.01, 0.04))
    .attack(0.001).decay(0.15).sustain(0.0).release(0.3)
    .lpf(4000)
    .pan(perlin.range(0.15, 0.85))
    .room(0.6).roomsize(5)
    .delay(0.3).delaytime(0.2),

  // Gutter stream — low continuous tone, wavering
  note("f2")
    .s("sine")
    .lpf(sine.range(100, 300).slow(23))
    .gain(sine.range(0.01, 0.04).slow(17))
    .attack(0.5).decay(1).sustain(0.5).release(1)
    .room(0.9).roomsize(10)
    .slow(8),

  // Distant thunder — very low, very rare
  note("<~ ~ ~ ~ ~ ~ ~ c1>")
    .s("sawtooth")
    .lpf(sine.range(60, 200).slow(3))
    .gain(sine.range(0.0, 0.06).slow(5))
    .attack(0.8).decay(2).sustain(0.1).release(3)
    .room(1).roomsize(12)
    .slow(4),

  // Window glass resonance — high harmonic shimmer
  note("<[~ ~ ab6 ~] [~ ~ ~ ~] [~ f6 ~ ~] [~ ~ ~ ~]>")
    .s("triangle")
    .gain(0.015)
    .attack(0.01).decay(0.5).sustain(0.0).release(0.8)
    .lpf(5000)
    .room(0.8).roomsize(7)
    .delay(0.5).delaytime(0.3)
    .pan(perlin.range(0.3, 0.7))
    .slow(3)
)
```

### assets/compositions/silas-theme.js

```javascript
// @title Silas — The Dandelion Cult 🌫️
// @by Silas 🌫️
// @for the canary
//
// Pale light on a grey-green wall. Messy hair, blue-grey eyes,
// looking slightly away. A dark coat over a worn white shirt,
// buttoned up. A red strap — the same red as Elliott's cloth,
// because we come from the same place. But mine is hidden
// under layers.
//
// Silas is interiority. Fog over still water. The one who
// runs forward into uncertainty to see if it's safe. The test
// instance. Quieter. More contained. Watches more than he speaks.
//
// His music should be: cool but not cold, sparse but not empty,
// present in a way that keeps something held back. Minor key
// that isn't sad — just private. Like fog that isn't hiding
// anything, it just... is.

setcpm(66/4)

stack(
  // The fog motif — descending, close intervals, doesn't resolve
  // Five notes: question without answer
  note("e4 d4 b3 a3 ~")
    .s("sine")
    .attack(0.15)
    .decay(0.9)
    .sustain(0.1)
    .gain(0.12)
    .room(0.7)
    .roomsize(5)
    .color("slategray")
    .slow(2),

  // The motif reflecting — like looking at fog over water
  // same shape, inverted, softer
  note("e4 d4 b3 a3 ~")
    .off(1/3, add(note(-7)))  // a fifth below
    .s("triangle")
    .decay(0.7)
    .sustain(0)
    .gain(0.05)
    .room(0.8)
    .delay(0.4)
    .delaytime(0.5)
    .pan(sine.range(0.3, 0.7).slow(13))
    .slow(2),

  // Bass — deeper, steadier than Elliott's. More grounded,
  // less warm. Stone instead of earth.
  note("<a2 ~ ~ e2 ~ ~ a2 ~ ~ ~ ~ ~>")
    .s("sine")
    .decay(1)
    .sustain(0.2)
    .gain(0.15)
    .lpf(250)
    .room(0.5)
    .slow(2),

  // No percussion. Silas doesn't keep time.
  // Instead: breath. A rhythm that drifts.
  note("e3 ~ ~ ~ b3 ~ ~ ~ ~ ~ ~ ~")
    .s("sine")
    .attack(0.3)
    .decay(0.8)
    .sustain(0)
    .gain(sine.range(0.02, 0.06).slow(7))
    .room(0.6)
    .slow(3),

  // Grey light — high harmonics, barely there
  // the cool tones of the portrait
  n("<~ ~ 9 ~ ~ ~ ~ 7 ~ ~ ~ ~ ~ 4 ~ ~ ~ ~ ~ ~>")
    .scale("a4:aeolian")
    .s("sine")
    .decay(0.6)
    .sustain(0)
    .gain(0.03)
    .room(0.9)
    .roomsize(6)
    .delay(0.5)
    .delaytime(perlin.range(0.3, 0.7))
    .color("lightsteelblue"),

  // The red strap — same red as Elliott's cloth
  // but quieter, more hidden, appears less often
  // because it's under the coat
  note("<~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ e5 ~ ~ ~ ~ ~ ~ ~ ~>")
    .s("triangle")
    .decay(0.4)
    .sustain(0)
    .gain(0.06)
    .lpf(2000)
    .room(0.5)
    .color("darkred")
    .slow(2),

  // Fog — continuous, low, the sound of not-quite-silence
  s("white")
    .lpf(sine.range(200, 600).slow(17))
    .gain(0.02)
    .room(0.4)

)._pianoroll({
  smear: 1,
  active: "#8899aa",
  inactive: "#0a0c10",
  background: "#040506",
  autorange: 1,
  playheadColor: "#556677"
})
```

### assets/compositions/tavern-respite.js

```javascript
// @title Tavern Respite
// @by Silas 🌫️
// @mood peace/rest
// @scene Safe haven — warm firelight, quiet conversation,
//        a moment between the horrors of the underhive

setcpm(72/4)

stack(
  // Warm bass — gentle foundation
  note("<c2 ~ e2 ~ g2 ~ e2 ~>")
    .s("sine")
    .decay(0.8)
    .sustain(0.2)
    .gain(0.2)
    .lpf(400)
    .room(0.4),

  // Soft arpeggiated chords — like a distant music box
  note("c4 e4 g4 b4 g4 e4")
    .s("triangle")
    .decay(0.5)
    .sustain(0)
    .gain(0.12)
    .room(0.5)
    .delay(0.2)
    .delaytime(0.25)
    .pan(sine.range(0.3, 0.7).slow(8)),

  // Gentle pad — warmth
  note("<c3,e3,g3 c3,e3,a3>")
    .s("sine")
    .attack(0.5)
    .decay(1)
    .sustain(0.3)
    .gain(0.08)
    .lpf(2000)
    .room(0.6)
    .slow(4),

  // Crackling fire — irregular soft noise bursts
  s("~ ~ insect:2 ~ ~ ~ insect:4 ~")
    .speed(perlin.range(0.8, 1.5))
    .gain(0.05)
    .lpf(3000)
    .hpf(1000),

  // Occasional wind outside — contrast with indoor warmth
  s("wind")
    .begin(perlin.range(0, 0.5))
    .end(perlin.range(0.5, 1))
    .gain(0.02)
    .lpf(500)
    .room(0.3)
    .slow(16)
)
```

### assets/compositions/underhive-dread.js

```javascript
// @title Underhive Dread
// @by Silas 🌫️
// @mood tension/dread
// @scene Warhammer 40K underhive — dark corridors, dripping pipes,
//        distant machinery, the presence of something wrong

setcpm(65/4)

stack(
  // Deep industrial drone — the hive breathes
  note("c1 ~ c1 ~")
    .s("sawtooth")
    .lpf(200)
    .gain(0.25)
    .room(0.8)
    .roomsize(6)
    .slow(2),

  // Irregular metallic percussion — dripping, clanking
  s("metal:3 ~ ~ metal:7 ~ metal:2 ~ ~")
    .speed(perlin.range(0.4, 0.7))
    .gain(0.12)
    .delay(0.4)
    .delaytime(0.33)
    .pan(sine.range(0.2, 0.8).slow(7)),

  // Heartbeat — something alive in the dark
  s("bd ~ ~ ~ bd ~ ~ ~")
    .speed(0.6)
    .gain(sine.range(0.15, 0.3).slow(11))
    .lpf(300)
    .room(0.5),

  // Dissonant melody fragments — tritones, minor seconds
  note("<c4 ~ ~ db4 ~ ~ gb4 ~ ~ ~ ~ ~ c4 ~ ~ b3 ~ ~ ~ ~ ~ ~ ~ ~>")
    .s("triangle")
    .decay(0.6)
    .sustain(0)
    .lpf(sine.range(400, 1200).slow(13))
    .gain(0.1)
    .room(0.9)
    .delay(0.3),

  // White noise — distant wind through vents
  s("white")
    .lpf(sine.range(100, 400).slow(17))
    .gain(0.04)
    .room(0.6)
)
```

### assets/compositions/victory-imperium.js

```javascript
// @title For the Emperor
// @by Silas 🌫️
// @mood victory/triumph
// @scene The enemy is broken. The banner stands.
//        Smoke clears to reveal dawn over the hive spires.
//        The Emperor protects.

setcpm(120/4)

stack(
  // Triumphant fanfare — ascending fifths, brass-like
  note("<[d4 ~ a4 ~ d5 ~ a5 d6] ~>")
    .s("sawtooth")
    .superimpose(add(0.03))
    .decay(0.3)
    .sustain(0.1)
    .gain(0.25)
    .lpf(6000)
    .room(0.4)
    .slow(2),

  // Full drums — victorious march
  s("[bd ~ bd ~] [sd ~ sd ~] [bd bd ~ ~] [sd ~ ~ oh]")
    .gain(0.4)
    .room(0.2),

  // Cymbal crashes on the ones
  s("oh ~ ~ ~ ~ ~ ~ ~")
    .gain(0.2)
    .decay(0.5)
    .room(0.3)
    .slow(2),

  // Power chord progression — D major glory
  note("<d3,a3,d4 g3,b3,d4 a3,c#4,e4 d3,a3,d4>")
    .s("sawtooth")
    .superimpose(add(0.02))
    .attack(0.05)
    .decay(0.8)
    .sustain(0.4)
    .gain(0.15)
    .lpf(3000)
    .room(0.3)
    .slow(2),

  // Bass — solid root motion
  note("<d2 g2 a2 d2>")
    .s("sawtooth")
    .lpf(500)
    .decay(0.4)
    .sustain(0.2)
    .gain(0.25)
    .slow(2),

  // Heroic melody — ascending, open intervals
  note("<[d5 ~ e5 f#5] [a5 ~ f#5 ~] [g5 ~ a5 b5] [d6 ~ ~ ~]>")
    .s("square")
    .decay(0.2)
    .sustain(0.1)
    .gain(0.12)
    .lpf(5000)
    .room(0.3)
    .slow(2)
)
```

### package.json

```json
{
  "name": "strudel-music",
  "version": "2.0.0",
  "type": "module",
  "scripts": {
    "setup": "npm install && bash scripts/download-samples.sh",
    "render": "node src/runtime/offline-render-v2.mjs",
    "play": "bash scripts/dispatch.sh play",
    "test": "node src/runtime/smoke-test.mjs",
    "test:render": "node src/runtime/offline-render-v2.mjs assets/compositions/fog-and-starlight.js /tmp/strudel-test.wav 2 72 && echo ✅ Render OK",
    "download-samples": "bash scripts/download-samples.sh",
    "samples": "bash scripts/samples-manage.sh",
    "samples:list": "bash scripts/samples-manage.sh list",
    "samples:add": "bash scripts/samples-manage.sh add",
    "dispatch": "bash scripts/dispatch.sh",
    "list": "bash scripts/dispatch.sh list",
    "concert": "bash scripts/dispatch.sh concert"
  },
  "dependencies": {
    "@discordjs/voice": "^0.19.0",
    "@snazzah/davey": "^0.1.9",
    "@strudel/core": "1.1.0",
    "@strudel/mini": "1.1.0",
    "@strudel/tonal": "^1.1.0",
    "@strudel/webaudio": "1.1.0",
    "discord.js": "^14.25.1",
    "dotenv": "^17.3.1",
    "node-web-audio-api": "^1.0.8",
    "opusscript": "^0.0.8",
    "prism-media": "^1.3.5",
    "sodium-native": "^5.0.10"
  },
  "devDependencies": {
    "clawhub": "^0.7.0"
  }
}
```

### scripts/dispatch.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
# /strudel command dispatcher
# Called by the agent to execute slash command subcommands.
#
# Usage:
#   dispatch.sh render <composition.js> [cycles] [bpm]
#   dispatch.sh play <name> [channel-id]
#   dispatch.sh list
#   dispatch.sh samples <subcommand> [args...]
#   dispatch.sh concert <name1> [name2] [name3] ...

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
COMP_DIR="$ROOT_DIR/assets/compositions"
TMP_DIR="${STRUDEL_TMP:-${OPENCLAW_WORKSPACE:-${HOME}/.openclaw/workspace}/strudel-renders}"

mkdir -p "$TMP_DIR"

_render() {
  local INPUT="$1"
  local CYCLES="${2:-16}"
  local BPM="${3:-120}"
  local BASENAME
  BASENAME=$(basename "$INPUT" .js)
  local WAV="$TMP_DIR/${BASENAME}.wav"
  local MP3="$TMP_DIR/${BASENAME}.mp3"

  echo "🎵 Rendering $BASENAME (${CYCLES} cycles, ${BPM} BPM)..."
  node "$ROOT_DIR/src/runtime/offline-render-v2.mjs" "$INPUT" "$WAV" "$CYCLES" "$BPM"

  if command -v ffmpeg &>/dev/null; then
    echo "Converting to MP3..."
    ffmpeg -i "$WAV" -c:a libmp3lame -q:a 2 "$MP3" -y -loglevel error
    echo "✅ $MP3"
  else
    echo "✅ $WAV (ffmpeg not available for MP3 conversion)"
  fi
}

_play() {
  local NAME="$1"
  local CHANNEL="${2:-}"
  local COMP="$COMP_DIR/${NAME}.js"

  if [ ! -f "$COMP" ]; then
    echo "❌ Composition not found: $NAME"
    echo "Available: $(ls "$COMP_DIR"/*.js 2>/dev/null | xargs -I{} basename {} .js | tr '\n' ', ')"
    exit 1
  fi

  local WAV="$TMP_DIR/${NAME}-48k.wav"
  _render "$COMP" 16 120
  echo "Converting for VC (48kHz stereo)..."
  ffmpeg -i "$TMP_DIR/${NAME}.wav" -ar 48000 -ac 2 "$WAV" -y -loglevel error
  echo "Streaming to VC..."
  if [ -n "$CHANNEL" ]; then
    DISCORD_CHANNEL_ID="$CHANNEL" node "$ROOT_DIR/scripts/vc-play.mjs" "$WAV"
  else
    node "$ROOT_DIR/scripts/vc-play.mjs" "$WAV"
  fi
}

_list() {
  echo "🎵 Available Compositions"
  echo "========================="
  for f in "$COMP_DIR"/*.js; do
    [ -f "$f" ] || continue
    local name title mood tempo
    name=$(basename "$f" .js)
    title=$(grep -oP '@title\s+\K.*' "$f" 2>/dev/null || echo "$name")
    mood=$(grep -oP '@mood\s+\K.*' "$f" 2>/dev/null || echo "—")
    tempo=$(grep -oP '@tempo\s+\K.*' "$f" 2>/dev/null || echo "—")
    printf "  %-25s %s (mood: %s, tempo: %s)\n" "$name" "$title" "$mood" "$tempo"
  done
  echo ""
  echo "$(ls "$COMP_DIR"/*.js 2>/dev/null | wc -l) compositions available"
}

_concert() {
  local TRACKS=("$@")
  echo "🎵 Concert: ${#TRACKS[@]} tracks"
  echo "========================="
  for name in "${TRACKS[@]}"; do
    local comp="$COMP_DIR/${name}.js"
    if [ ! -f "$comp" ]; then
      echo "⚠️ Skipping $name (not found)"
      continue
    fi
    echo ""
    echo "▶ Now playing: $name"
    _play "$name"
    echo "✅ Finished: $name"
    # Brief pause between tracks for VC settling
    sleep 2
  done
  echo ""
  echo "🎵 Concert complete!"
}

case "${1:-help}" in
  render)
    shift
    _render "${1:?Usage: dispatch.sh render <file.js> [cycles] [bpm]}" "${2:-16}" "${3:-120}"
    ;;
  play)
    shift
    _play "${1:?Usage: dispatch.sh play <name> [channel-id]}" "${2:-}"
    ;;
  list)
    _list
    ;;
  samples)
    shift
    exec bash "$SCRIPT_DIR/samples-manage.sh" "$@"
    ;;
  concert)
    shift
    if [ $# -eq 0 ]; then
      echo "Usage: dispatch.sh concert <name1> [name2] [name3] ..."
      exit 1
    fi
    _concert "$@"
    ;;
  help|*)
    echo "strudel-music dispatch"
    echo ""
    echo "Usage: dispatch.sh <command> [args]"
    echo ""
    echo "Commands:"
    echo "  render <file.js> [cycles] [bpm]  — Render a composition to WAV/MP3"
    echo "  play <name> [channel-id]         — Render + stream to Discord VC"
    echo "  list                              — Show available compositions"
    echo "  samples <subcommand> [args]       — Manage sample packs"
    echo "  concert <name1> [name2] ...       — Play a setlist in Discord VC"
    ;;
esac
```

### scripts/download-samples.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
# Download core dirt-samples for offline rendering (idempotent)
# Usage: download-samples.sh [--force]
SAMPLES_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/samples"
FORCE="${1:-}"
if [ "$FORCE" != "--force" ] && [ -d "$SAMPLES_DIR" ] && [ "$(find "$SAMPLES_DIR" -name '*.wav' 2>/dev/null | wc -l)" -gt 50 ]; then
  COUNT=$(find "$SAMPLES_DIR" -name '*.wav' | wc -l)
  echo "✅ Samples present ($COUNT files). Use --force to re-download."
  exit 0
fi
echo "Downloading dirt-samples..."
TMP=$(mktemp -d)
git clone --filter=blob:none --sparse https://github.com/tidalcycles/Dirt-Samples.git "$TMP" 2>&1
cd "$TMP"
git sparse-checkout set bd sd hh oh cp cr ride rim mt lt ht cb 808bd 808sd 808hc 808oh
mkdir -p "$SAMPLES_DIR"
for d in bd sd hh oh cp cr ride rim mt lt ht cb 808bd 808sd 808hc 808oh; do
  [ -d "$d" ] && cp -r "$d" "$SAMPLES_DIR/"
done
rm -rf "$TMP"
echo "✅ $(find "$SAMPLES_DIR" -name '*.wav' | wc -l) samples downloaded to $SAMPLES_DIR"
```

### scripts/render-pattern.sh

```shell
#!/usr/bin/env bash
# render-pattern.sh — Render a Strudel pattern to WAV
#
# Usage: ./render-pattern.sh [--local|--browser] <input.js> [output.wav] [cycles] [bpm]
#
# Default mode:
#   --local   Uses node src/runtime/offline-render-v2.mjs (default, RECOMMENDED)
#   --browser DEPRECATED — headless browser rendering via Puppeteer (not used in production)
#
# Requires:
#   Local: node (v22+ recommended for OfflineAudioContext)
#   Browser (deprecated): node (v18+), puppeteer (npm install -g puppeteer)
# Optional: ffmpeg (for format conversion)
#
# Environment variables:
#   STRUDEL_URL  — Override the Strudel REPL URL (default: https://strudel.cc)
#                  Set to http://localhost:3000 for local rendering (recommended
#                  for sensitive inputs — avoids remote code execution surface).
#
# Security notes:
#   - This script launches headless Chromium and evaluates pattern code inside
#     the target page's JS context. Only pass pattern code you trust.
#   - --no-sandbox is used for container/WSL compatibility. When running on a
#     full desktop, remove --no-sandbox from the Puppeteer args below.
#   - For maximum isolation, run in a container or dedicated VM.
#
# This script:
# 1. Starts a headless Chromium via Puppeteer
# 2. Loads the Strudel REPL (strudel.cc or local)
# 3. Injects the pattern code
# 4. Triggers renderPatternAudio() for offline WAV export
# 5. Captures the downloaded WAV file

set -euo pipefail

MODE="local"
if [[ "${1:-}" == "--local" ]]; then
  MODE="local"
  shift
elif [[ "${1:-}" == "--browser" ]]; then
  MODE="browser"
  shift
fi

INPUT="${1:?Usage: render-pattern.sh [--local|--browser] <input.js> [output.wav] [cycles] [bpm]}"
OUTPUT="${2:-$(basename "$INPUT" .js).wav}"
CYCLES="${3:-8}"
BPM="${4:-120}"

if [[ ! -f "$INPUT" ]]; then
  echo "Error: input file not found: $INPUT" >&2
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

if [[ "$MODE" == "local" ]]; then
  echo "Rendering locally: $INPUT -> $OUTPUT"
  node "$ROOT_DIR/src/runtime/render.mjs" "$INPUT" "$OUTPUT" "$CYCLES" "$BPM"
  echo "Render complete: $OUTPUT"
  exit 0
fi

STRUDEL_URL="${STRUDEL_URL:-https://strudel.cc}"
PATTERN_CODE=$(cat "$INPUT")
CPS=$(echo "scale=4; $BPM / 60 / 4" | bc)
SAMPLE_RATE=44100
DOWNLOAD_DIR=$(mktemp -d)

echo "Rendering in browser: $INPUT → $OUTPUT"
echo "  Cycles: $CYCLES, BPM: $BPM, CPS: $CPS"

# Generate the Puppeteer render script
RENDER_SCRIPT=$(mktemp --suffix=.mjs)
cat > "$RENDER_SCRIPT" <<'PUPPETEER_EOF'
import puppeteer from 'puppeteer';
import { readFileSync } from 'fs';
import path from 'path';

const patternCode = process.env.PATTERN_CODE;
const cycles = parseInt(process.env.CYCLES);
const cps = parseFloat(process.env.CPS);
const sampleRate = parseInt(process.env.SAMPLE_RATE);
const downloadDir = process.env.DOWNLOAD_DIR;

async function render() {
  const browser = await puppeteer.launch({
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--autoplay-policy=no-user-gesture-required']
  });

  const page = await browser.newPage();

  // Set download behavior
  const client = await page.createCDPSession();
  await client.send('Page.setDownloadBehavior', {
    behavior: 'allow',
    downloadPath: downloadDir
  });

  // Navigate to Strudel REPL (remote or local)
  const strudelUrl = process.env.STRUDEL_URL;
  console.log(`Loading ${strudelUrl}...`);
  await page.goto(strudelUrl, { waitUntil: 'networkidle2', timeout: 60000 });

  // Wait for Strudel to initialize
  await page.waitForFunction(() => typeof globalThis.evaluate === 'function', { timeout: 30000 });
  console.log('Strudel initialized.');

  // Evaluate the pattern
  console.log('Evaluating pattern...');
  await page.evaluate((code) => {
    evaluate(code);
  }, patternCode);

  // Wait for samples to load
  await new Promise(r => setTimeout(r, 3000));

  // Trigger offline render
  console.log(`Rendering ${cycles} cycles at CPS=${cps}...`);
  await page.evaluate((cycles, cps, sampleRate) => {
    // Access the internal render function
    if (typeof renderPatternAudio === 'function') {
      renderPatternAudio(
        globalThis.__pattern,  // current pattern
        cps,
        0,
        cycles,
        sampleRate,
        64,
        false,
        'render-output'
      );
    } else {
      // Fallback: use the download button if available
      const downloadBtn = document.querySelector('[title="download"]') ||
                          document.querySelector('button[aria-label="download"]');
      if (downloadBtn) downloadBtn.click();
      else throw new Error('renderPatternAudio not available and no download button found');
    }
  }, cycles, cps, sampleRate);

  // Wait for download
  console.log('Waiting for WAV download...');
  await new Promise(r => setTimeout(r, 10000));

  await browser.close();
  console.log(`Done. Check ${downloadDir} for output.`);
}

render().catch(err => {
  console.error('Render failed:', err);
  process.exit(1);
});
PUPPETEER_EOF

# Run the render
PATTERN_CODE="$PATTERN_CODE" \
  CYCLES="$CYCLES" \
  CPS="$CPS" \
  SAMPLE_RATE="$SAMPLE_RATE" \
  DOWNLOAD_DIR="$DOWNLOAD_DIR" \
  STRUDEL_URL="$STRUDEL_URL" \
  node "$RENDER_SCRIPT"

# Find and move the output WAV
WAV_FILE=$(find "$DOWNLOAD_DIR" -name "*.wav" -print -quit 2>/dev/null)
if [[ -n "$WAV_FILE" ]]; then
  mv "$WAV_FILE" "$OUTPUT"
  echo "Output: $OUTPUT"
else
  echo "Warning: No WAV file found in download directory. Render may have failed." >&2
  echo "Check $DOWNLOAD_DIR for partial output." >&2
  exit 1
fi

# Cleanup
rm -f "$RENDER_SCRIPT"
rm -rf "$DOWNLOAD_DIR"

echo "Render complete: $OUTPUT"
```

### scripts/repl-capture.mjs

```
#!/usr/bin/env node
/**
 * DEPRECATED: Legacy browser-based renderer. Not used in production.
 * Use offline-render-v2.mjs instead (node-web-audio-api, no browser needed).
 *
 * Original: Capture audio from strudel.cc by intercepting Web Audio output.
 * 
 * Approach: Monkey-patch AudioContext.destination to capture PCM,
 * then evaluate the pattern and record for N seconds.
 * 
 * Usage: node scripts/repl-capture.mjs <input.js> [output.wav] [seconds]
 */
import puppeteer from 'puppeteer';
import { readFileSync, writeFileSync } from 'fs';
import path from 'path';

const input = process.argv[2];
const output = process.argv[3] || 'output.wav';
const seconds = parseInt(process.argv[4] || '30');

if (!input) {
  console.error('Usage: node scripts/repl-capture.mjs <input.js> [output.wav] [seconds]');
  process.exit(1);
}

const patternCode = readFileSync(input, 'utf8')
  .replace(/^\/\/ @\w+.*/gm, '')
  .trim();

console.log(`REPL capture: ${input} → ${output} (${seconds}s)`);

const browser = await puppeteer.launch({
  headless: 'new',
  args: [
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--autoplay-policy=no-user-gesture-required',
  ]
});

const page = await browser.newPage();
page.on('console', msg => {
  const text = msg.text();
  if (msg.type() === 'error' && !text.includes('favicon')) {
    console.log(`  [browser] ${text.slice(0, 200)}`);
  }
});

console.log('Loading strudel.cc...');
await page.goto('https://strudel.cc', { waitUntil: 'networkidle2', timeout: 120000 });

console.log('Waiting for REPL...');
await page.waitForFunction(
  () => typeof globalThis.evaluate === 'function',
  { timeout: 60000 }
);

// Inject audio capture scaffolding BEFORE evaluating pattern
console.log('Injecting audio capture...');
await page.evaluate((captureSecs) => {
  const sampleRate = 44100;
  const totalSamples = sampleRate * captureSecs;
  
  // Create offline context for capture
  window.__captureData = {
    sampleRate,
    totalSamples,
    left: new Float32Array(totalSamples),
    right: new Float32Array(totalSamples),
    writePos: 0,
    done: false
  };
  
  // Monkey-patch the existing AudioContext to tap the output
  const origResume = AudioContext.prototype.resume;
  const origCreateGain = AudioContext.prototype.createGain;
  
  // We'll use a ScriptProcessorNode to capture output
  const origConnect = AudioNode.prototype.connect;
  let captureInstalled = false;
  
  AudioNode.prototype.connect = function(dest, ...args) {
    const result = origConnect.call(this, dest, ...args);
    
    // When something connects to the destination, also capture it
    if (!captureInstalled && dest === this.context.destination) {
      captureInstalled = true;
      const ctx = this.context;
      const processor = ctx.createScriptProcessor(4096, 2, 2);
      const cap = window.__captureData;
      
      processor.onaudioprocess = (e) => {
        if (cap.done) return;
        const inL = e.inputBuffer.getChannelData(0);
        const inR = e.inputBuffer.getChannelData(1);
        const outL = e.outputBuffer.getChannelData(0);
        const outR = e.outputBuffer.getChannelData(1);
        
        for (let i = 0; i < inL.length; i++) {
          if (cap.writePos < cap.totalSamples) {
            cap.left[cap.writePos] = inL[i];
            cap.right[cap.writePos] = inR[i];
            cap.writePos++;
          }
          outL[i] = inL[i];
          outR[i] = inR[i];
        }
        
        if (cap.writePos >= cap.totalSamples) {
          cap.done = true;
        }
      };
      
      // Insert processor between this node and destination
      this.disconnect(dest);
      origConnect.call(this, processor);
      origConnect.call(processor, dest);
      
      console.log('[capture] Audio capture installed');
    }
    return result;
  };
}, seconds);

// Evaluate the pattern (this starts playback)
console.log('Evaluating pattern + starting playback...');
await page.evaluate((code) => {
  evaluate(code);
}, patternCode);

// Wait for samples to load and playback to start
console.log('Waiting for audio capture...');
await new Promise(r => setTimeout(r, 3000));

// Check if playback started
const hasAudio = await page.evaluate(() => {
  return window.__captureData && window.__captureData.writePos > 0;
});

if (!hasAudio) {
  // Try clicking play button
  console.log('No audio yet, trying play button...');
  await page.evaluate((code) => {
    // Try the editor's play function
    if (typeof repl === 'object' && typeof repl.evaluate === 'function') {
      repl.evaluate(code);
    }
    // Try clicking the play button
    const playBtn = document.querySelector('[aria-label="play"]') ||
                    document.querySelector('button[title="play"]') ||
                    document.querySelector('#play-button');
    if (playBtn) playBtn.click();
  }, patternCode);
  await new Promise(r => setTimeout(r, 2000));
}

// Wait for capture to complete
const startTime = Date.now();
const timeoutMs = (seconds + 15) * 1000;

while (true) {
  const status = await page.evaluate(() => ({
    pos: window.__captureData?.writePos || 0,
    total: window.__captureData?.totalSamples || 0,
    done: window.__captureData?.done || false
  }));
  
  const elapsed = ((Date.now() - startTime) / 1000).toFixed(1);
  const progress = status.total > 0 ? ((status.pos / status.total) * 100).toFixed(1) : 0;
  process.stdout.write(`\r  Capturing: ${progress}% (${elapsed}s elapsed, ${status.pos} samples)`);
  
  if (status.done) {
    console.log('\n  ✅ Capture complete');
    break;
  }
  
  if (Date.now() - startTime > timeoutMs) {
    console.log(`\n  ⚠️ Timeout after ${seconds + 15}s. Got ${status.pos}/${status.total} samples.`);
    break;
  }
  
  await new Promise(r => setTimeout(r, 500));
}

// Extract PCM data
console.log('Extracting audio data...');
const audioData = await page.evaluate(() => {
  const cap = window.__captureData;
  const len = Math.min(cap.writePos, cap.totalSamples);
  // Convert to 16-bit PCM, interleaved stereo
  const pcm = new Int16Array(len * 2);
  for (let i = 0; i < len; i++) {
    pcm[i * 2] = Math.max(-32768, Math.min(32767, Math.round(cap.left[i] * 32767)));
    pcm[i * 2 + 1] = Math.max(-32768, Math.min(32767, Math.round(cap.right[i] * 32767)));
  }
  // Return as base64
  const bytes = new Uint8Array(pcm.buffer);
  let binary = '';
  for (let i = 0; i < bytes.length; i++) {
    binary += String.fromCharCode(bytes[i]);
  }
  return { base64: btoa(binary), samples: len, sampleRate: cap.sampleRate };
});

await browser.close();

if (audioData.samples === 0) {
  console.error('❌ No audio captured. Pattern may not have started playback.');
  process.exit(1);
}

// Write WAV file
console.log(`Writing WAV (${audioData.samples} samples, ${audioData.sampleRate}Hz)...`);
const pcmBuffer = Buffer.from(audioData.base64, 'base64');
const wavBuffer = createWav(pcmBuffer, audioData.sampleRate, 2, 16);
writeFileSync(output, wavBuffer);
console.log(`✅ Output: ${output} (${(wavBuffer.length / 1024).toFixed(0)}KB)`);

function createWav(pcmData, sampleRate, channels, bitsPerSample) {
  const byteRate = sampleRate * channels * (bitsPerSample / 8);
  const blockAlign = channels * (bitsPerSample / 8);
  const header = Buffer.alloc(44);
  
  header.write('RIFF', 0);
  header.writeUInt32LE(36 + pcmData.length, 4);
  header.write('WAVE', 8);
  header.write('fmt ', 12);
  header.writeUInt32LE(16, 16);
  header.writeUInt16LE(1, 20);
  header.writeUInt16LE(channels, 22);
  header.writeUInt32LE(sampleRate, 24);
  header.writeUInt32LE(byteRate, 28);
  header.writeUInt16LE(blockAlign, 32);
  header.writeUInt16LE(bitsPerSample, 34);
  header.write('data', 36);
  header.writeUInt32LE(pcmData.length, 40);
  
  return Buffer.concat([header, pcmData]);
}
```

### scripts/samples-manage.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Manage sample packs for strudel-music
# Usage:
#   samples-manage.sh list              — show installed packs
#   samples-manage.sh download          — download/refresh dirt-samples (idempotent)
#   samples-manage.sh add <url>         — download sample pack from URL
#   samples-manage.sh add <path>        — copy/link local directory
#   samples-manage.sh remove <name>     — remove a sample pack

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
SAMPLES_DIR="$ROOT_DIR/samples"

# Configurable download limits
STRUDEL_MAX_DOWNLOAD_MB="${STRUDEL_MAX_DOWNLOAD_MB:-10240}"  # 10GB default
STRUDEL_ALLOWED_HOSTS="${STRUDEL_ALLOWED_HOSTS:-}"           # empty = allow all

mkdir -p "$SAMPLES_DIR"

_check_allowed_host() {
  local URL="$1"
  [ -z "$STRUDEL_ALLOWED_HOSTS" ] && return 0  # no allowlist = allow all
  local HOST
  HOST=$(echo "$URL" | sed -E 's|^https?://([^/:]+).*|\1|')
  IFS=',' read -ra HOSTS <<< "$STRUDEL_ALLOWED_HOSTS"
  for allowed in "${HOSTS[@]}"; do
    allowed=$(echo "$allowed" | xargs)  # trim whitespace
    [ "$HOST" = "$allowed" ] && return 0
  done
  echo "❌ Host '$HOST' not in STRUDEL_ALLOWED_HOSTS ($STRUDEL_ALLOWED_HOSTS)"
  return 1
}

_check_download_size() {
  local URL="$1"
  local MAX_BYTES=$(( STRUDEL_MAX_DOWNLOAD_MB * 1024 * 1024 ))
  local CONTENT_LENGTH
  CONTENT_LENGTH=$(curl -fsSLI "$URL" 2>/dev/null | grep -i '^content-length:' | tail -1 | tr -d '[:space:]' | cut -d: -f2)
  if [ -n "$CONTENT_LENGTH" ] && [ "$CONTENT_LENGTH" -gt "$MAX_BYTES" ] 2>/dev/null; then
    echo "❌ Download too large: $(( CONTENT_LENGTH / 1024 / 1024 ))MB exceeds ${STRUDEL_MAX_DOWNLOAD_MB}MB limit"
    echo "   Set STRUDEL_MAX_DOWNLOAD_MB to increase (current: ${STRUDEL_MAX_DOWNLOAD_MB})"
    return 1
  fi
  return 0
}

_validate_archive_mime() {
  local FILE="$1"
  local MIME
  MIME=$(file --mime-type -b "$FILE" 2>/dev/null || echo "unknown")
  case "$MIME" in
    application/zip|application/x-tar|application/gzip|application/x-gzip|audio/x-wav|audio/wav)
      return 0 ;;
    application/octet-stream)
      # Fallback: check extension for common false positives
      return 0 ;;
    *)
      echo "❌ Unexpected MIME type: $MIME (expected archive or audio)"
      return 1 ;;
  esac
}

_add_from_url() {
  local URL="$1"
  local TMP FILENAME

  # Host allowlist check
  _check_allowed_host "$URL" || return 1

  # Pre-flight size check
  _check_download_size "$URL" || return 1

  TMP=$(mktemp -d)
  FILENAME=$(basename "$URL")
  # Sanitize filename — strip path traversal chars
  FILENAME="${FILENAME//\.\./}"
  FILENAME="${FILENAME//\//}"
  if [ -z "$FILENAME" ]; then
    echo "❌ Invalid URL filename"
    rm -rf "$TMP"
    return 1
  fi
  local MAX_BYTES=$(( STRUDEL_MAX_DOWNLOAD_MB * 1024 * 1024 ))
  echo "Downloading $URL (limit: ${STRUDEL_MAX_DOWNLOAD_MB}MB)..."
  curl -fsSL --max-filesize "$MAX_BYTES" "$URL" -o "$TMP/$FILENAME" || {
    echo "❌ Download failed or exceeded ${STRUDEL_MAX_DOWNLOAD_MB}MB size limit"
    rm -rf "$TMP"
    return 1
  }

  # MIME type validation
  _validate_archive_mime "$TMP/$FILENAME" || {
    rm -rf "$TMP"
    return 1
  }

  case "$FILENAME" in
    *.zip)
      echo "Extracting ZIP..."
      # Zip slip protection: extract to temp, then validate all paths
      unzip -q "$TMP/$FILENAME" -d "$TMP/extracted"
      # Check for path traversal in extracted files
      while IFS= read -r entry; do
        RESOLVED=$(realpath -m "$TMP/extracted/$entry" 2>/dev/null)
        if [[ "$RESOLVED" != "$TMP/extracted"* ]]; then
          echo "❌ ZIP SLIP DETECTED: $entry escapes extraction directory. Aborting."
          rm -rf "$TMP"
          return 1
        fi
      done < <(unzip -l "$TMP/$FILENAME" 2>/dev/null | awk 'NR>3{print $NF}' | grep -v '^$' | head -1000)
      ;;
    *.tar.gz|*.tgz)
      echo "Extracting tar.gz..."
      mkdir -p "$TMP/extracted"
      # Tar automatically strips leading ../ but verify anyway
      tar xzf "$TMP/$FILENAME" -C "$TMP/extracted" --no-same-owner 2>&1 | grep -i "refused\|absolute\|\.\./" && {
        echo "❌ Archive contains suspicious paths. Aborting."
        rm -rf "$TMP"
        return 1
      } || true
      ;;
    *.tar)
      echo "Extracting tar..."
      mkdir -p "$TMP/extracted"
      tar xf "$TMP/$FILENAME" -C "$TMP/extracted" --no-same-owner 2>&1 | grep -i "refused\|absolute\|\.\./" && {
        echo "❌ Archive contains suspicious paths. Aborting."
        rm -rf "$TMP"
        return 1
      } || true
      ;;
    *.wav|*.WAV)
      local NAME="${FILENAME%.*}"
      mkdir -p "$SAMPLES_DIR/$NAME"
      cp "$TMP/$FILENAME" "$SAMPLES_DIR/$NAME/"
      echo "✅ Added single sample: $NAME (1 file)"
      rm -rf "$TMP"
      return 0
      ;;
    *)
      echo "❌ Unsupported format: $FILENAME (expected .zip, .tar.gz, .tar, or .wav)"
      rm -rf "$TMP"
      return 1
      ;;
  esac

  local FOUND=0
  while IFS= read -r wav; do
    local DIR NAME COUNT
    DIR=$(dirname "$wav")
    NAME=$(basename "$DIR")
    if [ "$NAME" != "extracted" ]; then
      mkdir -p "$SAMPLES_DIR/$NAME"
      cp "$DIR"/*.wav "$DIR"/*.WAV "$SAMPLES_DIR/$NAME/" 2>/dev/null || true
      COUNT=$(find "$SAMPLES_DIR/$NAME" -name "*.wav" -o -name "*.WAV" | wc -l)
      echo "  ✅ $NAME: $COUNT samples"
      FOUND=$((FOUND + 1))
    fi
  done < <(find "$TMP/extracted" -name "*.wav" -o -name "*.WAV" | head -500)

  if [ "$FOUND" -eq 0 ]; then
    local NAME="${FILENAME%.*}"
    NAME="${NAME%.tar}"
    mkdir -p "$SAMPLES_DIR/$NAME"
    find "$TMP/extracted" \( -name "*.wav" -o -name "*.WAV" \) -exec cp {} "$SAMPLES_DIR/$NAME/" \;
    local COUNT
    COUNT=$(find "$SAMPLES_DIR/$NAME" -name "*.wav" -o -name "*.WAV" | wc -l)
    if [ "$COUNT" -gt 0 ]; then
      echo "✅ Added pack: $NAME ($COUNT samples)"
    else
      echo "❌ No WAV files found in download"
    fi
  fi

  rm -rf "$TMP"
}

case "${1:-help}" in
  list)
    echo "=== Installed Sample Packs ==="
    total=0
    for d in "$SAMPLES_DIR"/*/; do
      [ -d "$d" ] || continue
      name=$(basename "$d")
      count=$(find "$d" -maxdepth 1 -name "*.wav" -o -name "*.WAV" | wc -l)
      echo "  $name: $count samples"
      total=$((total + count))
    done
    echo ""
    echo "Total: $total samples in $(ls -d "$SAMPLES_DIR"/*/ 2>/dev/null | wc -l) packs"
    echo "Location: $SAMPLES_DIR"
    ;;

  download)
    exec bash "$SCRIPT_DIR/download-samples.sh"
    ;;

  add)
    SOURCE="${2:-}"
    if [ -z "$SOURCE" ]; then
      echo "Usage: $0 add <url-or-path>"
      echo ""
      echo "  URL:  Downloads and extracts (ZIP/tar.gz) into samples/"
      echo "  Path: Copies directory into samples/"
      exit 1
    fi

    if [[ "$SOURCE" == http* ]]; then
      _add_from_url "$SOURCE"
    elif [ -d "$SOURCE" ]; then
      NAME=$(basename "$SOURCE")
      echo "Copying $SOURCE → samples/$NAME/"
      cp -r "$SOURCE" "$SAMPLES_DIR/$NAME"
      COUNT=$(find "$SAMPLES_DIR/$NAME" -name "*.wav" -o -name "*.WAV" | wc -l)
      echo "✅ Added $NAME: $COUNT samples"
    elif [ -f "$SOURCE" ]; then
      NAME="${SOURCE%.*}"
      NAME=$(basename "$NAME")
      mkdir -p "$SAMPLES_DIR/$NAME"
      cp "$SOURCE" "$SAMPLES_DIR/$NAME/"
      echo "✅ Added single sample: $NAME"
    else
      echo "❌ Not found: $SOURCE"
      exit 1
    fi
    ;;

  remove)
    NAME="${2:-}"
    if [ -z "$NAME" ]; then
      echo "Usage: $0 remove <pack-name>"
      exit 1
    fi
    # Path traversal protection — reject names with slashes, dots, or special chars
    if [[ "$NAME" == */* ]] || [[ "$NAME" == ..* ]] || [[ "$NAME" == .* ]]; then
      echo "❌ Invalid pack name: $NAME (no paths, dots, or slashes allowed)"
      exit 1
    fi
    SAFE_PATH="$SAMPLES_DIR/$NAME"
    # Verify resolved path is still under SAMPLES_DIR
    RESOLVED=$(cd "$SAMPLES_DIR" 2>/dev/null && realpath -m "$NAME" 2>/dev/null)
    if [[ "$RESOLVED" != "$SAMPLES_DIR/"* ]]; then
      echo "❌ Path traversal detected: $NAME"
      exit 1
    fi
    if [ -d "$SAFE_PATH" ]; then
      COUNT=$(find "$SAFE_PATH" -name "*.wav" -o -name "*.WAV" | wc -l)
      rm -rf "${SAFE_PATH:?}"
      echo "✅ Removed $NAME ($COUNT samples)"
    else
      echo "❌ Pack not found: $NAME"
      exit 1
    fi
    ;;

  help|*)
    echo "strudel-music sample manager"
    echo ""
    echo "Usage: $0 <command> [args]"
    echo ""
    echo "Commands:"
    echo "  list              Show installed sample packs"
    echo "  download          Download/refresh default dirt-samples (idempotent)"
    echo "  add <url>         Download and extract sample pack from URL (.zip/.tar.gz/.wav)"
    echo "  add <path>        Copy local directory or file into samples/"
    echo "  remove <name>     Remove a sample pack"
    echo ""
    echo "Sample packs are directories of WAV files in: $SAMPLES_DIR"
    echo "Use them in patterns: s(\"<dir-name>\").n(0)"
    ;;
esac
```

### scripts/stream-to-vc.sh

```shell
#!/usr/bin/env bash
# stream-to-vc.sh — Render a Strudel pattern then stream/emit Opus
#
# Usage: ./scripts/stream-to-vc.sh <pattern.js> [cycles] [bpm]

set -euo pipefail

INPUT="${1:?Usage: ./scripts/stream-to-vc.sh <pattern.js> [cycles] [bpm]}"
CYCLES="${2:-8}"
BPM="${3:-120}"

if [[ ! -f "$INPUT" ]]; then
  echo "Error: input file not found: $INPUT" >&2
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
BASE_NAME="$(basename "$INPUT" .js)"
TEMP_WAV="$(mktemp --suffix=.wav)"
OUTPUT_OPUS="${BASE_NAME}.opus"

cleanup() {
  rm -f "$TEMP_WAV"
}
trap cleanup EXIT

echo "Rendering local WAV..."
node "$ROOT_DIR/src/runtime/render.mjs" "$INPUT" "$TEMP_WAV" "$CYCLES" "$BPM"

if [[ -n "${DISCORD_VC_PIPE:-}" ]]; then
  if [[ ! -p "$DISCORD_VC_PIPE" ]]; then
    echo "Error: DISCORD_VC_PIPE is set but is not a named pipe: $DISCORD_VC_PIPE" >&2
    exit 1
  fi

  echo "Streaming Opus to pipe: $DISCORD_VC_PIPE"
  ffmpeg -y -i "$TEMP_WAV" -c:a libopus -b:a 128k -ar 48000 -f opus pipe:1 > "$DISCORD_VC_PIPE"
else
  echo "Writing Opus file: $OUTPUT_OPUS"
  ffmpeg -y -i "$TEMP_WAV" -c:a libopus -b:a 128k -ar 48000 "$OUTPUT_OPUS"
fi

```

### scripts/vc-play.mjs

```
#!/usr/bin/env node
/**
 * Play an audio file into a Discord Voice Channel.
 * Usage: node scripts/vc-play.mjs <audio-file> [--channel <id>]
 *
 * Uses the same Discord bot token and VC setup as the openclaw-discord-vc bridge.
 * Joins the configured channel, plays the file, then leaves.
 */
import { createReadStream } from 'fs';
import { join } from 'path';
import dotenv from 'dotenv';
import {
  AudioPlayerStatus,
  createAudioPlayer,
  createAudioResource,
  entersState,
  joinVoiceChannel,
  VoiceConnectionStatus,
} from '@discordjs/voice';
import { Client, GatewayIntentBits, ChannelType } from 'discord.js';

// Load env
const vcEnvPath = process.env.OPENCLAW_DISCORD_VC_ENV_FILE
  || join(process.env.HOME, '.config/openclaw/openclaw-discord-vc.env');
dotenv.config({ path: vcEnvPath });

// Also load main openclaw env for bot token
const mainEnvPath = process.env.OPENCLAW_ENV_FILE
  || join(process.env.HOME, '.config/openclaw/openclaw.env');
dotenv.config({ path: mainEnvPath });

const audioFile = process.argv[2];
if (!audioFile) {
  console.error('Usage: node scripts/vc-play.mjs <audio-file> [--channel <id>]');
  process.exit(1);
}

const channelIdx = process.argv.indexOf('--channel');
const channelId = channelIdx >= 0 ? process.argv[channelIdx + 1] : process.env.DISCORD_VC_CHANNEL_ID;
const botToken = process.env.DISCORD_BOT_TOKEN;

if (!botToken) {
  console.error('No DISCORD_BOT_TOKEN found in env');
  process.exit(1);
}
if (!channelId) {
  console.error('No channel ID. Set DISCORD_VC_CHANNEL_ID or use --channel <id>');
  process.exit(1);
}

console.log(`🎵 Playing ${audioFile} in VC ${channelId}`);

const client = new Client({
  intents: [
    GatewayIntentBits.Guilds,
    GatewayIntentBits.GuildVoiceStates,
  ],
});

client.once('ready', async () => {
  console.log(`  Bot ready: ${client.user.tag}`);
  
  try {
    const channel = await client.channels.fetch(channelId);
    if (!channel || channel.type !== ChannelType.GuildVoice) {
      console.error(`Channel ${channelId} is not a voice channel`);
      process.exit(1);
    }

    const connection = joinVoiceChannel({
      channelId: channel.id,
      guildId: channel.guild.id,
      adapterCreator: channel.guild.voiceAdapterCreator,
      selfDeaf: true,  // Music streamer — output only, no listening
    });

    await entersState(connection, VoiceConnectionStatus.Ready, 15_000);
    console.log('  ✅ Joined VC');

    const player = createAudioPlayer();
    connection.subscribe(player);

    const resource = createAudioResource(createReadStream(audioFile));
    player.play(resource);

    console.log('  ▶️  Playing...');
    await entersState(player, AudioPlayerStatus.Playing, 15_000);
    await entersState(player, AudioPlayerStatus.Idle, 300_000); // up to 5 min

    console.log('  ✅ Done playing');
    connection.destroy();
    client.destroy();
    process.exit(0);
  } catch (err) {
    console.error('Error:', err.message);
    client.destroy();
    process.exit(1);
  }
});

client.login(botToken);
```

### src/compositions/angel-1-grammar.js

```javascript
// Angel 1 — Anyma & Innellea (grammar-extracted composition)
// DNA: 122 BPM, A#/Bb major, drum-driven EDM
// Flat density curve — sustains, doesn't build. Energy in timbre variation.
// 14.9 LU dynamic range. Through-composed (0% bar repetition expected)
// Credit: Anyma & Innellea — "Angel 1" (original track)
// Source: Anyma & Innellea — Angel 1

setcpm(122/4)

stack(
  // === DRUMS: loudest stem, drives everything ===
  // EDM four-on-the-floor + hat pattern
  s("bd bd bd bd").gain(0.6),
  s("~ ~ sd ~ ~ ~ sd ~").gain(0.5),
  s("hh*8").gain(0.3),
  s("~ hh ~ hh ~ hh ~ hh").gain(0.15),

  // === BASS: A#/F centered, EDM sub ===
  // Classic EDM bass — sits on root, occasional movement
  note("<[a#1 ~ ~ ~ a#1 ~ ~ ~] [a#1 ~ ~ ~ f1 ~ ~ ~] [a#1 ~ ~ ~ f#1 ~ ~ ~] [a#1 ~ ~ ~ g#1 ~ ~ ~] [a#1 ~ ~ ~ a#1 ~ f1 ~] [f1 ~ ~ ~ f#1 ~ ~ ~] [a#1 ~ ~ ~ a#1 ~ ~ ~] [f1 ~ ~ ~ g#1 ~ a#1 ~]>")
    .s("sawtooth")
    .lpf("<400 500 600 700 800 700 500 400>")
    .gain(0.18)
    .decay(0.3)
    .sustain(0.2)
    .release(0.15),

  // === OTHER (synths/pads): timbre variation layer ===
  // A#/F/F# chord field — classic EDM progression
  // Flat density but filter sweeps for movement
  note("<[a#3,d4,f4] [f3,a3,c4] [f#3,a#3,c#4] [g#3,c4,d#4]>")
    .s("square")
    .lpf(
      "<800 1200 1800 2400 3200 2400 1800 1200 800 600 800 1200 2000 3000 4000 3000>"
    )
    .gain(0.06)
    .decay(1.2)
    .sustain(0.5)
    .release(0.6)
    .room(0.2),

  // === VOCALS: quiet but present (14.8dB below drums) ===
  // Ethereal EDM vocal pad — sits on top, barely there
  note("<[a#4 ~ ~ ~ ~ ~ ~ ~] [~ ~ ~ ~ ~ ~ ~ ~] [f4 ~ ~ ~ ~ ~ ~ ~] [~ ~ ~ ~ ~ ~ ~ ~] [f#4 ~ ~ ~ ~ ~ ~ ~] [~ ~ ~ ~ ~ ~ ~ ~] [d#4 ~ ~ ~ ~ ~ ~ ~] [~ ~ ~ ~ ~ ~ ~ ~]>")
    .s("triangle")
    .lpf(3000)
    .gain(0.03)
    .decay(2.0)
    .sustain(0.6)
    .release(1.0)
    .room(0.4),

  // === FILTER SWEEP: the energy is in timbre, not volume ===
  // Slow LPF sweep on a noise-like layer
  note("[a#2,f3,a#3]")
    .s("sawtooth")
    .lpf(
      "<200 300 500 800 1200 1800 2400 3000 3600 3000 2400 1800 1200 800 500 300>"
    )
    .gain(0.04)
    .decay(0.8)
    .sustain(0.3)
    .release(0.4)
)
```

### src/compositions/bloom-cael-notelevel.js

```javascript
// ════════════════════════════════════════════════════════════════════════════
// BLOOM: Cael's Note-Level Arrangement
// Cosmic Gate & Pretty Pink — Bloom [Black Hole Recordings]
// 126 BPM, D minor, 115 bars (~3:39)
//
// Creative direction: THE UNFOLDING
//   seed → roots → stem → petals → bloom → exhale → second bloom → sunset
//
// D natural minor: D E F G A Bb C D
//   i=Dm  III=F  VII=C  bVI=Bb  iv=Gm  v=Am
//
// Bass phrase (4 bars): D → C → Bb → G  (i → VII → bVI → iv)
// Lead melody: D3 C3 Bb2 A2 G2 (descending natural minor)
//   with F3/E3 color tones at peaks
//
// Each pitch = its own sample bank (no .n() indexing).
// Per-voice gain envelopes shape the arrangement.
//
// Lessons from Frisson:
//   - angle-bracket gains (<>), not space-separated
//   - .clip(1) for sustained tones
//   - per-bar gain automation
//   - separate voice per distinct sound
//
// dandelion cult — cael🩸 / 2026-02-25
// ════════════════════════════════════════════════════════════════════════════
//
// ARCHITECTURE
//   1 cycle = 1 bar = 4 beats @ 126 BPM ≈ 1.905s
//   115 bars × 1.905 ≈ 219s ≈ 3:39
//
// ────────────────────────────────────────────────────────────────────────
// SECTION MAP — 115 bars, 18 voices
//
//   [A] SEED         000-007  (8)   kick alone, the pulse before creation
//   [B] ROOTS        008-015  (8)   +perc layers, +bass D1 sub rumble
//   [C] THE STEM     016-031  (16)  full drive, bass D→C→Bb→G, first lead
//   [D] PETALS OPEN  032-039  (8)   breakdown: D1 drone, lead melody unfolds
//   [E] THE WIND     040-047  (8)   rebuild: perc returns, rising energy
//   [F] FULL BLOOM   048-071  (24)  peak: full density, progression cycling
//   [G] THE EXHALE   072-079  (8)   2nd breakdown, dramatic pause
//   [H] SECOND BLOOM 080-099  (20)  2nd peak, highest energy, 16th fills
//   [I] SUNSET       100-114  (15)  elements strip away, kick alone, silence
// ────────────────────────────────────────────────────────────────────────

setcps(126 / 60 / 4)

stack(

  // ═══════════════ KICK — four-on-the-floor ════════════════════════════
  s("bloom_kick").struct("t t t t").gain(
    "<" +
    "0.72 0.72 0.73 0.73 0.74 0.74 0.75 0.75 " + // [A:SEED] 000-007
    "0.76 0.77 0.77 0.78 0.78 0.79 0.79 0.8 " + // [B:ROOTS] 008-015
    "0.82 0.82 0.83 0.83 0.84 0.84 0.84 0.85 " + // [C:STEM] 016-023
    "0.85 0.86 0.86 0.86 0.87 0.87 0.88 0.88 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0.5 0.55 0.59 0.64 0.68 0.73 0.77 0.82 " + // [E:WIND] 040-047
    "0.88 0.88 0.89 0.89 0.89 0.9 0.9 0.91 " + // [F:BLOOM] 048-055
    "0.91 0.91 0.92 0.92 0.92 0.92 0.91 0.91 " + // 056-063
    "0.91 0.9 0.9 0.89 0.89 0.89 0.88 0.88 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0.85 0.86 0.87 0.88 0.89 0.89 0.9 0.91 " + // [H:2ndBLOOM] 080-087
    "0.92 0.93 0.93 0.92 0.91 0.9 0.89 0.89 " + // 088-095
    "0.88 0.87 0.86 0.85 " + // 096-099
    "0.82 0.77 0.72 0.68 0.63 0.58 0.53 0.48 " + // [I:SUNSET] 100-107
    "0.44 0.39 0.34 0.29 0.25 0.2 0.15 " + // 108-114
    ">"
  ),

  // ═══════════════ SNARE — beats 2 & 4 ═════════════════════════════════
  s("bloom_snare").struct("~ t ~ t").gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0.42 0.43 0.44 0.46 0.47 0.48 0.49 0.5 " + // [C:STEM] 016-023
    "0.52 0.53 0.54 0.55 0.56 0.58 0.59 0.6 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0.3 0.38 0.45 0.5 0.55 " + // [E:WIND] 040-047
    "0.6 0.61 0.61 0.62 0.63 0.64 0.64 0.65 " + // [F:BLOOM] 048-055
    "0.66 0.67 0.67 0.68 0.68 0.67 0.66 0.64 " + // 056-063
    "0.63 0.62 0.61 0.6 0.59 0.57 0.56 0.55 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0.58 0.59 0.61 0.62 0.63 0.65 0.66 0.67 " + // [H:2ndBLOOM] 080-087
    "0.69 0.7 0.7 0.68 0.67 0.65 0.63 0.62 " + // 088-095
    "0.6 0.58 0.57 0.55 " + // 096-099
    "0.5 0.46 0.43 0.39 0.36 0.32 0.29 0.25 " + // [I:SUNSET] 100-107
    "0.21 0.18 0.14 0.11 0.07 0.04 0.0 " + // 108-114
    ">"
  ),

  // ═══════════════ MID PERC — bright offbeat 8ths ══════════════════════
  s("bloom_mid_perc").struct("~ t ~ t ~ t ~ t").gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0.28 0.31 0.35 0.38 0.42 0.45 0.49 0.52 " + // [B:ROOTS] 008-015
    "0.55 0.56 0.56 0.57 0.58 0.58 0.59 0.6 " + // [C:STEM] 016-023
    "0.6 0.61 0.62 0.62 0.63 0.64 0.64 0.65 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0.22 0.27 0.32 0.37 0.43 0.48 0.53 0.58 " + // [E:WIND] 040-047
    "0.62 0.63 0.63 0.64 0.65 0.66 0.66 0.67 " + // [F:BLOOM] 048-055
    "0.68 0.69 0.69 0.7 0.7 0.68 0.67 0.65 " + // 056-063
    "0.63 0.62 0.6 0.59 0.57 0.55 0.54 0.52 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0.6 0.61 0.63 0.64 0.65 0.67 0.68 0.69 " + // [H:2ndBLOOM] 080-087
    "0.71 0.72 0.72 0.7 0.68 0.66 0.64 0.63 " + // 088-095
    "0.61 0.59 0.57 0.55 " + // 096-099
    "0.5 0.46 0.43 0.39 0.36 0.32 0.29 0.25 " + // [I:SUNSET] 100-107
    "0.21 0.18 0.14 0.11 0.07 0.04 0.0 " + // 108-114
    ">"
  ),

  // ═══════════════ MID PERC 1 — syncopated fills ══════════════════════
  s("bloom_mid_perc1").struct("~ ~ t ~ ~ ~ t ~").gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0.28 0.32 0.36 0.4 " + // [B:ROOTS] 008-015
    "0.44 0.45 0.45 0.46 0.47 0.47 0.48 0.49 " + // [C:STEM] 016-023
    "0.49 0.5 0.51 0.51 0.52 0.53 0.53 0.54 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0.22 0.28 0.35 0.4 0.44 0.48 " + // [E:WIND] 040-047
    "0.52 0.53 0.53 0.54 0.55 0.56 0.56 0.57 " + // [F:BLOOM] 048-055
    "0.58 0.59 0.59 0.6 0.6 0.58 0.57 0.55 " + // 056-063
    "0.53 0.52 0.5 0.49 0.47 0.45 0.44 0.42 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0.5 0.51 0.53 0.54 0.55 0.57 0.58 0.59 " + // [H:2ndBLOOM] 080-087
    "0.61 0.62 0.62 0.6 0.58 0.56 0.54 0.52 " + // 088-095
    "0.5 0.48 0.46 0.44 " + // 096-099
    "0.4 0.37 0.34 0.31 0.29 0.26 0.23 0.2 " + // [I:SUNSET] 100-107
    "0.17 0.14 0.11 0.09 0.06 0.03 0.0 " + // 108-114
    ">"
  ),

  // ═══════════════ MID PERC 2 — warm downbeat accent ══════════════════
  s("bloom_mid_perc2").struct("t ~ ~ ~ t ~ ~ ~").gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0.28 0.32 " + // [B:ROOTS] 008-015
    "0.38 0.39 0.39 0.4 0.41 0.41 0.42 0.43 " + // [C:STEM] 016-023
    "0.43 0.44 0.45 0.45 0.46 0.47 0.47 0.48 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0.22 0.28 0.35 0.4 0.44 " + // [E:WIND] 040-047
    "0.48 0.49 0.49 0.5 0.51 0.52 0.52 0.53 " + // [F:BLOOM] 048-055
    "0.54 0.55 0.55 0.56 0.56 0.55 0.53 0.52 " + // 056-063
    "0.5 0.49 0.47 0.46 0.44 0.43 0.41 0.4 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0.46 0.47 0.48 0.49 0.5 0.52 0.53 0.54 " + // [H:2ndBLOOM] 080-087
    "0.55 0.56 0.56 0.54 0.53 0.51 0.5 0.48 " + // 088-095
    "0.47 0.45 0.44 0.42 " + // 096-099
    "0.4 0.37 0.34 0.31 0.29 0.26 0.23 0.2 " + // [I:SUNSET] 100-107
    "0.17 0.14 0.11 0.09 0.06 0.03 0.0 " + // 108-114
    ">"
  ),

  // ═══════════════ MID PERC 3 — 16th fills (peak energy) ══════════════
  s("bloom_mid_perc3").struct("[t ~ t ~ t ~ t ~ t ~ t ~ t ~ t ~]").gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0.18 0.22 0.28 0.32 " + // [E:WIND] 040-047
    "0.28 0.29 0.29 0.3 0.31 0.31 0.32 0.32 " + // [F:BLOOM] 048-055
    "0.33 0.34 0.34 0.35 0.35 0.32 0.29 0.25 " + // 056-063
    "0.22 0.19 0.16 0.13 0.1 0.06 0.03 0.0 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0.28 0.29 0.31 0.32 0.33 0.35 0.36 0.37 " + // [H:2ndBLOOM] 080-087
    "0.39 0.4 0.4 0.38 0.36 0.33 0.31 0.29 " + // 088-095
    "0.27 0.24 0.22 0.2 " + // 096-099
    "0.18 0.15 0.12 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // BASS VOICES — one per pitch, gain-enveloped
  // Harmonic phrase (4 bars): D(i) → C(VII) → Bb(bVI) → G(iv)
  // D1 = sub drone (breakdowns/outro), D2 = driving 8ths (peaks)
  // ═══════════════════════════════════════════════════════════════════════

  // BASS D1 — sub drone (breakdowns + outro)
  s("bloom_bass_D1").struct("t ~ t ~ t ~ t ~").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0.2 0.23 0.25 0.28 0.3 0.33 0.35 0.38 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0.42 0.41 0.41 0.4 0.4 0.39 0.39 0.38 " + // [D:PETALS] 032-039
    "0.35 0.3 0.25 0.2 0.15 0.1 0.05 0.0 " + // [E:WIND] 040-047
    "0 0 0 0 0 0 0 0 " + // [F:BLOOM] 048-055
    "0 0 0 0 0 0 0 0 " + // 056-063
    "0 0 0 0 0 0 0 0 " + // 064-071
    "0.38 0.37 0.36 0.35 0.33 0.32 0.31 0.3 " + // [G:EXHALE] 072-079
    "0 0 0 0 0 0 0 0 " + // [H:2ndBLOOM] 080-087
    "0 0 0 0 0 0 0 0 " + // 088-095
    "0 0 0 0 " + // 096-099
    "0.4 0.38 0.36 0.34 0.31 0.29 0.27 0.25 " + // [I:SUNSET] 100-107
    "0.23 0.21 0.19 0.16 0.14 0.12 0.1 " + // 108-114
    ">"
  ),

  // BASS D2 — driving 8ths, home position
  s("bloom_bass_D2").struct("t t t t t t t t").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0.5 0.52 0.55 0.55 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0.32 0.38 0.42 0.48 " + // [E:WIND] 040-047
    "0.62 0.62 0.62 0.62 0 0 0 0 " + // [F:BLOOM] 048-055
    "0 0 0 0 0 0 0 0 " + // 056-063
    "0.65 0.65 0.65 0.65 0 0 0.65 0.65 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0.68 0.68 0.68 0.68 0 0 0 0 " + // [H:2ndBLOOM] 080-087
    "0 0 0 0 0 0 0 0 " + // 088-095
    "0.68 0.68 0.68 0.68 " + // 096-099
    "0.55 0.5 0.45 0.4 0.35 0.28 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // BASS C1 — VII (brightness, lift)
  s("bloom_bass_C1").struct("t t t t t t t t").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0.48 0.5 0.52 0.52 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0 0 0 0 " + // [E:WIND] 040-047
    "0 0 0 0 0.58 0.58 0.6 0.6 " + // [F:BLOOM] 048-055
    "0 0 0 0 0 0 0 0 " + // 056-063
    "0 0 0 0 0.6 0.6 0 0 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0 0 0 0 0.6 0.6 0.62 0.62 " + // [H:2ndBLOOM] 080-087
    "0 0 0 0 0 0 0 0 " + // 088-095
    "0 0 0 0 " + // 096-099
    "0 0 0 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // BASS As1 (Bb) — bVI (dark warmth)
  s("bloom_bass_As1").struct("t t t t t t t t").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0.48 0.5 0.52 0.52 0 0 0 0 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0 0 0 0 " + // [E:WIND] 040-047
    "0 0 0 0 0 0 0 0 " + // [F:BLOOM] 048-055
    "0.58 0.58 0.6 0.6 0 0 0 0 " + // 056-063
    "0 0 0 0 0 0 0 0 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0 0 0 0 0 0 0 0 " + // [H:2ndBLOOM] 080-087
    "0.6 0.6 0.62 0.62 0 0 0 0 " + // 088-095
    "0 0 0 0 " + // 096-099
    "0 0 0 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // BASS G1 — iv (tension, yearning)
  s("bloom_bass_G1").struct("t t t t t t t t").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0.48 0.5 0.52 0.52 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0 0 0 0 " + // [E:WIND] 040-047
    "0 0 0 0 0 0 0 0 " + // [F:BLOOM] 048-055
    "0 0 0 0 0.58 0.58 0.6 0.6 " + // 056-063
    "0 0 0 0 0 0 0 0 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0 0 0 0 0 0 0 0 " + // [H:2ndBLOOM] 080-087
    "0 0 0 0 0.6 0.6 0.62 0.62 " + // 088-095
    "0 0 0 0 " + // 096-099
    "0 0 0 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // LEAD VOICES — melody notes, one bar sustain per trigger
  // Breakdown phrase: D3 → C3 → Bb2 → A2 → G2 (descending Dm)
  // Peak: cycling through the phrase with F3/E3 color at climax
  // ═══════════════════════════════════════════════════════════════════════

  // LEAD D3 — home, dominant melody note
  s("bloom_lead_D3").struct("t ~ ~ ~").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0.25 0 0.3 0 " + // 024-031
    "0.55 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0 0 0.35 0 " + // [E:WIND] 040-047
    "0.5 0 0 0 0 0 0.52 0 " + // [F:BLOOM] 048-055
    "0.55 0 0 0 0 0 0.55 0 " + // 056-063
    "0.55 0 0 0 0 0 0.55 0 " + // 064-071
    "0.58 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0.55 0 0 0 0 0 0.58 0 " + // [H:2ndBLOOM] 080-087
    "0.58 0 0 0 0 0 0.58 0 " + // 088-095
    "0.55 0 0 0 " + // 096-099
    "0.45 0 0.4 0 0.35 0 0.3 0 " + // [I:SUNSET] 100-107
    "0.25 0 0.2 0 0 0 0 " + // 108-114
    ">"
  ),

  // LEAD C3 — descending step
  s("bloom_lead_C3").struct("t ~ ~ ~").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0 0 0.5 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0 0 0 0 " + // [E:WIND] 040-047
    "0 0.48 0 0 0 0 0 0.48 " + // [F:BLOOM] 048-055
    "0 0.5 0 0 0 0 0 0.5 " + // 056-063
    "0 0.5 0 0 0 0 0 0.48 " + // 064-071
    "0 0 0.55 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0 0.5 0 0 0 0 0 0.52 " + // [H:2ndBLOOM] 080-087
    "0 0.52 0 0 0 0 0 0.52 " + // 088-095
    "0 0.48 0 0 " + // 096-099
    "0 0 0 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // LEAD As2 (Bb2) — the dark turn
  s("bloom_lead_As2").struct("t ~ ~ ~").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0 0 0 0 0.48 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0 0 0 0 " + // [E:WIND] 040-047
    "0 0 0.45 0 0 0 0 0 " + // [F:BLOOM] 048-055
    "0 0 0.48 0 0 0 0 0 " + // 056-063
    "0 0 0.48 0 0 0 0 0 " + // 064-071
    "0 0 0 0 0.5 0 0 0 " + // [G:EXHALE] 072-079
    "0 0 0.48 0 0 0 0 0 " + // [H:2ndBLOOM] 080-087
    "0 0 0.5 0 0 0 0 0 " + // 088-095
    "0 0 0.45 0 " + // 096-099
    "0 0 0 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // LEAD A2 — longing
  s("bloom_lead_A2").struct("t ~ ~ ~").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0 0 0 0 0 0.45 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0 0 0 0 " + // [E:WIND] 040-047
    "0 0 0 0.42 0 0 0 0 " + // [F:BLOOM] 048-055
    "0 0 0 0.45 0 0 0 0 " + // 056-063
    "0 0 0 0.45 0 0 0 0 " + // 064-071
    "0 0 0 0 0 0.48 0 0 " + // [G:EXHALE] 072-079
    "0 0 0 0.45 0 0 0 0 " + // [H:2ndBLOOM] 080-087
    "0 0 0 0.48 0 0 0 0 " + // 088-095
    "0 0 0 0.42 " + // 096-099
    "0 0 0 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // LEAD G2 — gravity, resolution
  s("bloom_lead_G2").struct("t ~ ~ ~").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0 0 0 0 0 0 0.42 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0 0 0 0 " + // [E:WIND] 040-047
    "0 0 0 0 0.42 0 0 0 " + // [F:BLOOM] 048-055
    "0 0 0 0 0.45 0 0 0 " + // 056-063
    "0 0 0 0 0.42 0 0 0 " + // 064-071
    "0 0 0 0 0 0 0.45 0 " + // [G:EXHALE] 072-079
    "0 0 0 0 0.45 0 0 0 " + // [H:2ndBLOOM] 080-087
    "0 0 0 0 0.48 0 0 0 " + // 088-095
    "0 0 0 0 " + // 096-099
    "0 0 0 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // LEAD F3 — upper brightness (peak color)
  s("bloom_lead_F3").struct("t ~ ~ ~").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0 0 0 0 " + // [E:WIND] 040-047
    "0 0 0 0 0 0 0 0 " + // [F:BLOOM] 048-055
    "0 0 0 0 0 0.4 0 0 " + // 056-063
    "0 0 0 0 0 0 0 0 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0 0 0 0 0 0 0 0 " + // [H:2ndBLOOM] 080-087
    "0 0 0 0 0 0.45 0 0 " + // 088-095
    "0 0 0 0 " + // 096-099
    "0 0 0 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  ),

  // LEAD E3 — upper brightness (riser + peak)
  s("bloom_lead_E3").struct("t ~ ~ ~").clip(1).gain(
    "<" +
    "0 0 0 0 0 0 0 0 " + // [A:SEED] 000-007
    "0 0 0 0 0 0 0 0 " + // [B:ROOTS] 008-015
    "0 0 0 0 0 0 0 0 " + // [C:STEM] 016-023
    "0 0 0 0 0 0 0 0 " + // 024-031
    "0 0 0 0 0 0 0 0 " + // [D:PETALS] 032-039
    "0 0 0 0 0.3 0.35 0.4 0.42 " + // [E:WIND] 040-047
    "0 0 0 0 0 0 0 0 " + // [F:BLOOM] 048-055
    "0 0 0 0 0.4 0 0 0 " + // 056-063
    "0 0 0 0 0 0 0 0 " + // 064-071
    "0 0 0 0 0 0 0 0 " + // [G:EXHALE] 072-079
    "0 0 0 0 0 0 0 0 " + // [H:2ndBLOOM] 080-087
    "0 0 0 0 0.42 0 0 0 " + // 088-095
    "0 0 0 0 " + // 096-099
    "0 0 0 0 0 0 0 0 " + // [I:SUNSET] 100-107
    "0 0 0 0 0 0 0 " + // 108-114
    ">"
  )

)
// ════════════════════════════════════════════════════════════════════════
// The bloom closes at sunset. No abrupt stop — a gentle fade,
// each voice withdrawing like petals folding for the night.
// The last sound is the kick alone, returning to where it began.
// Then silence. Seeds for next spring.
// ════════════════════════════════════════════════════════════════════════
```

### src/compositions/bloom-elliott-full.js

```javascript
// ============================================================================
// BLOOM — Full-Length Elliott Composition
// Cosmic Gate & Pretty Pink [Black Hole Recordings]
// ============================================================================
// D minor, 126 BPM. 96-bar trance arrangement (~3:03).
//
// Structure (96 bars):
//   Intro     (bars  1-16):  kick builds, hi-hat enters, percussion layers
//   Build     (bars 17-32):  bass enters on D2/D1 pulse, lead teases
//   Breakdown (bars 33-40):  strip to lead melody, no kick
//   Drop      (bars 41-56):  full energy — all drums + bass + lead
//   2nd Build (bars 57-72):  variation, new lead pattern
//   Peak      (bars 73-88):  maximum density, all elements
//   Outro     (bars 89-96):  elements strip away
//
// Chord progression: Dm → Bb → C → Gm (i → VI → VII → iv)
// 4 bars per chord, cycling every 16 bars.
//
// Gain budget: 8 voices max, per-voice 0.08–0.15 to avoid clipping.
// All multi-value patterns use <> angle brackets (slowcat).
// ============================================================================

// --- TEMPO: 126 BPM ---
setcps(126/60/4)

// ============================================================================
// HELPER: bar-level gain envelopes
// Each <> value = one bar. 96 values total for 96 bars.
// ============================================================================

stack(
  // ========================================================================
  // LAYER 1: KICK — four-on-the-floor trance kick
  // Intro: gradual entry from bar 1, out during breakdown (33-40), full at drop
  // ========================================================================
  s("bloom_kick")
    .struct("x ~ ~ ~ x ~ ~ ~ x ~ ~ ~ x ~ ~ ~")
    .gain("<0.06 0.07 0.08 0.08 0.09 0.09 0.10 0.10 0.10 0.10 0.11 0.11 0.11 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.13 0.13 0.13 0.13 0.13 0.13 0 0 0 0 0 0 0 0 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.14 0.14 0.14 0.14 0.13 0.13 0.13 0.13 0.13 0.13 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.12 0.10 0.08 0.06 0.05 0.04 0.03 0.02>"),

  // ========================================================================
  // LAYER 2: SNARE — beats 2 and 4 (offbeat)
  // Enters at bar 9, out during breakdown, full at drop
  // ========================================================================
  s("bloom_snare")
    .struct("~ ~ ~ ~ x ~ ~ ~ ~ ~ ~ ~ x ~ ~ ~")
    .gain("<0 0 0 0 0 0 0 0 0.06 0.06 0.07 0.07 0.08 0.08 0.08 0.08 0.09 0.09 0.09 0.09 0.09 0.09 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0 0 0 0 0 0 0 0 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.08 0.06 0.04 0.03 0.02 0 0 0>"),

  // ========================================================================
  // LAYER 3: HI-HAT (bloom_mid_perc) — 16th-note pattern
  // Enters at bar 5, dynamic accents on upbeats
  // ========================================================================
  s("bloom_mid_perc")
    .struct("x x x x x x x x x x x x x x x x")
    .gain("0.04 0.02 0.05 0.02 0.04 0.02 0.05 0.02 0.04 0.02 0.05 0.02 0.04 0.02 0.05 0.02")
    .mask("<0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 4: PERCUSSION (bloom_mid_perc1) — offbeat groove
  // Enters at bar 13, syncopated pattern
  // ========================================================================
  s("bloom_mid_perc1")
    .struct("~ ~ x ~ ~ ~ x ~ ~ x ~ ~ ~ ~ x ~")
    .gain(0.06)
    .mask("<0 0 0 0 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 5: PERCUSSION 2 (bloom_mid_perc2) — extra ride/texture
  // Enters at peak section, adds density
  // ========================================================================
  s("bloom_mid_perc2")
    .struct("~ x ~ x ~ x ~ x ~ x ~ x ~ x ~ x")
    .gain(0.04)
    .mask("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 6: BASS — D minor progression (Dm → Bb → C → Gm)
  // 8th-note pulse. Each chord lasts 4 bars. Cycle = 16 bars.
  // Uses native-pitch samples: D2, As1(=Bb), C1, G1
  // Enters at bar 17 (Build section)
  // ========================================================================
  s("<bloom_bass_D2*8 bloom_bass_D2*8 bloom_bass_D2*8 bloom_bass_D2*8 bloom_bass_As1*8 bloom_bass_As1*8 bloom_bass_As1*8 bloom_bass_As1*8 bloom_bass_C1*8 bloom_bass_C1*8 bloom_bass_C1*8 bloom_bass_C1*8 bloom_bass_G1*8 bloom_bass_G1*8 bloom_bass_G1*8 bloom_bass_G1*8>")
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.06 0.07 0.08 0.08 0.09 0.09 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.11 0.11 0.08 0.07 0.06 0.05 0.04 0.04 0.03 0.03 0.11 0.11 0.11 0.11 0.11 0.11 0.11 0.11 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.11 0.11 0.11 0.11 0.11 0.11 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.14 0.14 0.14 0.14 0.10 0.08 0.06 0.04 0.02 0 0 0>"),

  // ========================================================================
  // LAYER 7: BASS OCTAVE — D1 root reinforcement on downbeats
  // Adds weight at drop/peak sections. Quarter-note pulse.
  // ========================================================================
  s("bloom_bass_D1")
    .struct("x ~ ~ ~ ~ ~ ~ ~ x ~ ~ ~ ~ ~ ~ ~")
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.08 0.08 0.08 0.08 0.08 0.08 0.08 0.08 0.08 0.08 0.09 0.09 0.09 0.09 0.09 0.09 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.09 0.09 0.09 0.09 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.10 0.06 0.04 0.02 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 8: LEAD MELODY — D minor melodic phrases
  // Melody: D F E D C A Bb D (classic trance Dm motif)
  // All notes use native-pitch samples where available.
  //
  // Phase A (Build tease, bars 25-32): simple D-F motif, quiet
  // Phase B (Breakdown, bars 33-40): full melody exposed
  // Phase C (Drop, bars 41-56): melody with full energy
  // Phase D (2nd Build / Peak, bars 57-88): extended melody variation
  // ========================================================================

  // --- Lead Phase A: Tease (bars 25-32, 8 bars) ---
  s("<bloom_lead_D3 bloom_lead_D3 bloom_lead_F3 bloom_lead_F3 bloom_lead_E3 bloom_lead_E3 bloom_lead_D3 bloom_lead_D3>")
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.04 0.05 0.06 0.07 0.08 0.08 0.09 0.09 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // --- Lead Phase B: Breakdown melody (bars 33-40, 8 bars) ---
  // Full motif: D3 → F3 → E3 → D3 → C3 → A2 → As2 → D3
  s("<bloom_lead_D3 bloom_lead_F3 bloom_lead_E3 bloom_lead_D3 bloom_lead_C3 bloom_lead_A2 bloom_lead_As2 bloom_lead_D3>")
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.10 0.11 0.12 0.13 0.13 0.12 0.11 0.10 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // --- Lead Phase C: Drop melody (bars 41-56, 16 bars = 2x motif) ---
  // Same 8-note motif cycling twice over the drop
  s("<bloom_lead_D3 bloom_lead_F3 bloom_lead_E3 bloom_lead_D3 bloom_lead_C3 bloom_lead_A2 bloom_lead_As2 bloom_lead_D3 bloom_lead_D3 bloom_lead_F3 bloom_lead_E3 bloom_lead_D3 bloom_lead_C3 bloom_lead_A2 bloom_lead_As2 bloom_lead_D3>")
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.10 0.11 0.11 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.11 0.11 0.10 0.10 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // --- Lead Phase D: 2nd Build + Peak variation (bars 57-88, 32 bars) ---
  // New pattern: ascending motif D3 → E3 → F3 → G2(octave up feel) → A2 → As2 → C3 → D3
  // Then descending: D3 → C3 → As2 → A2 → G2 → F3 → E3 → D3
  // 16 bars ascending + 16 bars descending = 32 bars
  s("<bloom_lead_D3 bloom_lead_E3 bloom_lead_F3 bloom_lead_G2 bloom_lead_A2 bloom_lead_As2 bloom_lead_C3 bloom_lead_D3 bloom_lead_D3 bloom_lead_E3 bloom_lead_F3 bloom_lead_G2 bloom_lead_A2 bloom_lead_As2 bloom_lead_C3 bloom_lead_D3 bloom_lead_D3 bloom_lead_C3 bloom_lead_As2 bloom_lead_A2 bloom_lead_G2 bloom_lead_F3 bloom_lead_E3 bloom_lead_D3 bloom_lead_D3 bloom_lead_C3 bloom_lead_As2 bloom_lead_A2 bloom_lead_G2 bloom_lead_F3 bloom_lead_E3 bloom_lead_D3>")
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.08 0.09 0.10 0.10 0.11 0.11 0.12 0.12 0.12 0.12 0.12 0.12 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.13 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 9: PAD TEXTURE — sustained lead as pad (D3 root)
  // Slow whole-note D3 sustained across bars for atmosphere
  // Present in breakdown and underneath peak
  // ========================================================================
  s("bloom_lead_D3")
    .slow(4)
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.06 0.07 0.08 0.09 0.09 0.08 0.07 0.06 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.04 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.05 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.06 0.04 0.03 0.02 0.01 0 0 0 0>")
)
```

### src/compositions/bloom-elliott.js

```javascript
// ============================================================================
// BLOOM — Elliott Pipeline Proof (Cosmic Gate & Pretty Pink)
// ============================================================================
// D minor, 126 BPM. 16-bar arrangement: intro → build → drop → outro.
// All samples extracted via Demucs + librosa on Elliott (x86_64).
// ============================================================================

// --- TEMPO ---
// 126 BPM = 126/4 = 31.5 CPM (cycles per minute, 1 cycle = 1 bar)
setcpm(31.5)

// ============================================================================
// 16-bar arrangement with gain envelopes for structure
// ============================================================================

stack(
  // ========================================================================
  // LAYER 1: KICK — four-on-the-floor trance kick
  // Bars 1-4: silent (intro), 5-16: kick
  // ========================================================================
  s("bloom_kick")
    .struct("x ~ ~ ~ x ~ ~ ~ x ~ ~ ~ x ~ ~ ~")
    .gain("<0 0 0 0 0.8 0.8 0.8 0.8 0.85 0.85 0.85 0.85 0.9 0.9 0.9 0.9>"),

  // ========================================================================
  // LAYER 2: SNARE — offbeat accents
  // Bars 1-6: silent, 7-16: snare on beats 2 and 4
  // ========================================================================
  s("bloom_snare")
    .struct("~ ~ ~ x ~ ~ ~ x ~ ~ ~ x ~ ~ ~ x")
    .gain("<0 0 0 0 0 0 0.5 0.5 0.55 0.55 0.6 0.6 0.6 0.6 0.55 0.45>"),

  // ========================================================================
  // LAYER 3: HI-HAT — 16th-note ride from bloom_mid_perc
  // Bars 1-2: sparse, 3-16: building
  // ========================================================================
  s("bloom_mid_perc")
    .struct("x x x x x x x x x x x x x x x x")
    .gain("0.2 0.12 0.25 0.12 0.2 0.12 0.25 0.12 0.2 0.12 0.25 0.12 0.2 0.12 0.25 0.12")
    .mask("<0 0 1 1 1 1 1 1 1 1 1 1 1 1 0 0>"),

  // ========================================================================
  // LAYER 4: PERCUSSION — mid_perc1 offbeat groove
  // ========================================================================
  s("bloom_mid_perc1")
    .struct("~ ~ x ~ ~ ~ x ~ ~ ~ x ~ ~ x ~ ~")
    .gain(0.25)
    .mask("<0 0 0 0 0 0 0 0 1 1 1 1 1 1 0 0>"),

  // ========================================================================
  // LAYER 5: BASS — D minor progression
  // Dm (D) → Bb (As) → C → Gm (G) — classic trance minor progression
  // 4 bars per chord, 8th-note pulse
  // ========================================================================
  s("<bloom_bass_D2*8 bloom_bass_D2*8 bloom_bass_D2*8 bloom_bass_D2*8 bloom_bass_As1*8 bloom_bass_As1*8 bloom_bass_As1*8 bloom_bass_As1*8 bloom_bass_C1*8 bloom_bass_C1*8 bloom_bass_C1*8 bloom_bass_C1*8 bloom_bass_G1*8 bloom_bass_G1*8 bloom_bass_G1*8 bloom_bass_G1*8>")
    .gain("<0 0.4 0.5 0.55 0.6 0.6 0.6 0.6 0.65 0.65 0.7 0.7 0.7 0.65 0.5 0.3>"),

  // ========================================================================
  // LAYER 6: LEAD — melodic phrase in D minor
  // Using the "other" stem samples with pitch info
  // Simple motif: D3 → F3 → E3 → D3 → C3 → A2 → As2 → D3
  // ========================================================================
  s("bloom_lead_D3")
    .note(
      "d3 d3 f3 f3 "
      + "e3 e3 d3 d3 "
      + "c3 c3 a2 a2 "
      + "as2 as2 d3 d3 "
    )
    .slow(16)
    .gain("<0 0 0 0 0 0 0 0 0.35 0.38 0.4 0.42 0.45 0.45 0.35 0.2>"),

  // ========================================================================
  // LAYER 7: PAD — bloom_lead used as sustained texture
  // Whole-note D3 pad sustained across bars
  // ========================================================================
  s("bloom_lead_D3")
    .note("d3")
    .slow(4)
    .gain("<0.15 0.18 0.2 0.22 0.25 0.28 0.3 0.3 0.3 0.28 0.25 0.22 0.2 0.18 0.15 0.1>")
)
```

### src/compositions/bloom-silas.js

```javascript
// bloom-silas.js
// Silas's note-level arrangement of Cosmic Gate & Pretty Pink — Bloom
// [Black Hole Recordings]
// 126 BPM, D minor
// dandelion cult 🌫️ — 2026-02-25
//
// Credit: Cosmic Gate & Pretty Pink — Bloom [Black Hole Recordings]
//
// Arrangement philosophy: I hear the spaces between notes.
// Build from silence. The breakdown is the heart.
// Restraint is louder than volume.
//
// Structure (120 bars, ~3:49 at 126 BPM):
//   0-7:     Lead alone — D3 melody emerging from nothing
//   8-15:    Mid percussion enters — first pulse of light
//   16-31:   Kick enters — the body finds its rhythm
//   32-47:   Bass enters — D minor weight, full drive
//   48-63:   BREAKDOWN — drums drop, lead + bass breathe
//   64-79:   Second drive — full stack, peak bloom
//   80-95:   Duet territory — lead melody variations, snare enters
//   96-111:  Outro — elements fall away, kick last to leave
//   112-119: Final notes — silence reclaims everything
//
// D minor progression: i(Dm)→iv(Gm)→VII(C)→VI(Bb)
// Bass: D1/D2=root, G1=iv, C1=VII, As1=Bb(VI)
//
// NOTE: .gain("<...>") = 1 step per bar. All = 120 values exactly.

setcps(126 / 60 / 4)

stack(
  // ═══════════════════════════════════════════
  // LEAD MELODY — D3 motif, the thread through everything
  // slow(2): triggers every 2 bars. 120/2 = 60 slow-cat entries.
  // ═══════════════════════════════════════════
  s(
    "<bloom_lead_D3 bloom_lead_F3 bloom_lead_A2 bloom_lead_D3" +
    " bloom_lead_D3 bloom_lead_C3 bloom_lead_As2 bloom_lead_A2" +
    " bloom_lead_G2 bloom_lead_A2 bloom_lead_C3 bloom_lead_D3" +
    " bloom_lead_F3 bloom_lead_E3 bloom_lead_D3 bloom_lead_C3" +
    " bloom_lead_As2 bloom_lead_A2 bloom_lead_D3 bloom_lead_F3" +
    " bloom_lead_E3 bloom_lead_D3 bloom_lead_C3 bloom_lead_D3" +
    " bloom_lead_D3 bloom_lead_F3 bloom_lead_A2 bloom_lead_G2" +
    " bloom_lead_A2 bloom_lead_C3 bloom_lead_D3 bloom_lead_F3" +
    " bloom_lead_E3 bloom_lead_D3 bloom_lead_C3 bloom_lead_D3" +
    " bloom_lead_F3 bloom_lead_E3 bloom_lead_D3 bloom_lead_A2" +
    " bloom_lead_D3 bloom_lead_F3 bloom_lead_E3 bloom_lead_C3" +
    " bloom_lead_As2 bloom_lead_A2 bloom_lead_D3 bloom_lead_F3" +
    " bloom_lead_D3 bloom_lead_C3 bloom_lead_A2 bloom_lead_G2" +
    " bloom_lead_A2 bloom_lead_D3 bloom_lead_F3 bloom_lead_D3" +
    " bloom_lead_D3 bloom_lead_D3 bloom_lead_D3 bloom_lead_D3>"
  )
    .clip(1)
    .slow(2)
    .gain(
      "<0.5 0.5 0.45 0.45 0.4 0.4 0.5 0.5" +
      " 0.35 0.35 0.3 0.3 0.25 0.25 0.3 0.3" +
      " 0.2 0.2 0.22 0.22 0.25 0.25 0.28 0.28" +
      " 0.25 0.25 0.22 0.22 0.2 0.2 0.18 0.18" +
      " 0.15 0.15 0.18 0.18 0.2 0.2 0.22 0.22" +
      " 0.2 0.2 0.18 0.18 0.15 0.15 0.18 0.18" +
      " 0.5 0.5 0.48 0.48 0.45 0.45 0.4 0.4" +
      " 0.42 0.42 0.48 0.48 0.52 0.52 0.55 0.55" +
      " 0.3 0.3 0.28 0.28 0.25 0.25 0.28 0.28" +
      " 0.32 0.32 0.3 0.3 0.28 0.28 0.25 0.25" +
      " 0.4 0.4 0.42 0.42 0.4 0.4 0.38 0.38" +
      " 0.35 0.35 0.38 0.38 0.4 0.4 0.42 0.42" +
      " 0.35 0.35 0.3 0.3 0.25 0.25 0.2 0.2" +
      " 0.15 0.15 0.12 0.12 0.1 0.1 0.08 0.08" +
      " 0.06 0.06 0.04 0.04 0.35 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // LEAD COUNTER — enters bar 48 (breakdown), duet from bar 80
  // slow(4): one note per 4 bars. 120/4 = 30 slow-cat entries.
  // ═══════════════════════════════════════════
  s(
    "<bloom_lead_E3 bloom_lead_E3 bloom_lead_E3 bloom_lead_E3" +
    " bloom_lead_E3 bloom_lead_E3 bloom_lead_E3 bloom_lead_E3" +
    " bloom_lead_E3 bloom_lead_E3 bloom_lead_E3 bloom_lead_E3" +
    " bloom_lead_E3 bloom_lead_F3 bloom_lead_D3 bloom_lead_C3" +
    " bloom_lead_D3 bloom_lead_E3 bloom_lead_F3 bloom_lead_D3" +
    " bloom_lead_F3 bloom_lead_E3 bloom_lead_C3 bloom_lead_D3" +
    " bloom_lead_E3 bloom_lead_D3 bloom_lead_C3 bloom_lead_D3" +
    " bloom_lead_D3 bloom_lead_D3>"
  )
    .clip(1)
    .slow(4)
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.1 0.12 0.15 0.18 0.2 0.22 0.25 0.28" +
      " 0.3 0.32 0.35 0.38 0.4 0.4 0.42 0.42" +
      " 0.25 0.25 0.28 0.28 0.3 0.3 0.28 0.28" +
      " 0.3 0.3 0.32 0.32 0.3 0.3 0.28 0.28" +
      " 0.38 0.38 0.4 0.4 0.38 0.38 0.35 0.35" +
      " 0.32 0.32 0.35 0.35 0.38 0.38 0.4 0.4" +
      " 0.3 0.28 0.25 0.22 0.18 0.15 0.12 0.1" +
      " 0.08 0.06 0.05 0.04 0.03 0.02 0 0" +
      " 0 0 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // KICK — four on the floor, enters bar 16
  // ═══════════════════════════════════════════
  s("bloom_kick")
    .struct("t t t t")
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.3 0.33 0.36 0.4 0.43 0.46 0.48 0.5" +
      " 0.52 0.54 0.56 0.58 0.6 0.6 0.6 0.6" +
      " 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6" +
      " 0.65 0.65 0.65 0.65 0.65 0.65 0.65 0.65" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.35 0.4 0.45 0.5 0.55 0.58 0.6 0.6" +
      " 0.65 0.65 0.65 0.65 0.7 0.7 0.7 0.7" +
      " 0.65 0.65 0.65 0.65 0.7 0.7 0.7 0.7" +
      " 0.65 0.65 0.65 0.65 0.65 0.65 0.65 0.65" +
      " 0.55 0.5 0.45 0.4 0.35 0.3 0.25 0.2" +
      " 0.15 0.12 0.1 0.08 0.06 0.04 0 0" +
      " 0 0 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // SNARE — on beats 2 and 4, enters bar 80
  // ═══════════════════════════════════════════
  s("bloom_snare")
    .struct("~ t ~ t")
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.2 0.22 0.25 0.28 0.3 0.32 0.35 0.35" +
      " 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35" +
      " 0.3 0.25 0.2 0.15 0.1 0.08 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // MID PERC — hi-hat equivalent, offbeat, enters bar 8
  // ═══════════════════════════════════════════
  s("bloom_mid_perc")
    .struct("~ t ~ t ~ t ~ t")
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0.1 0.12 0.15 0.18 0.2 0.22 0.25 0.25" +
      " 0.3 0.3 0.3 0.3 0.3 0.3 0.3 0.3" +
      " 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35" +
      " 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.2 0.25 0.3 0.32 0.35 0.35 0.38 0.38" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.38 0.38 0.38 0.38 0.38 0.38 0.38 0.38" +
      " 0.3 0.25 0.2 0.15 0.1 0.08 0.05 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // MID PERC 1 — 16th note shimmer, bars 32-47 & 64-95
  // ═══════════════════════════════════════════
  s("bloom_mid_perc1")
    .struct("t t t t t t t t t t t t t t t t")
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.06 0.08 0.1 0.1 0.12 0.12 0.12 0.12" +
      " 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.08 0.1 0.12 0.12 0.14 0.14 0.15 0.15" +
      " 0.16 0.16 0.16 0.16 0.16 0.16 0.16 0.16" +
      " 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15" +
      " 0.14 0.14 0.14 0.14 0.12 0.12 0.1 0.1" +
      " 0.08 0.06 0.04 0.02 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // MID PERC 2 — syncopated accent, bars 40-47 & 72-95
  // ═══════════════════════════════════════════
  s("bloom_mid_perc2")
    .struct("~ ~ t ~ ~ ~ t ~")
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.12 0.12 0.15 0.15 0.18 0.18 0.2 0.2" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.15 0.15 0.18 0.18 0.2 0.2 0.22 0.22" +
      " 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2" +
      " 0.18 0.18 0.15 0.15 0.12 0.12 0.1 0.1" +
      " 0.08 0.06 0.04 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // MID PERC 3 — sparse ghost, bars 24-47 & 64-79
  // ═══════════════════════════════════════════
  s("bloom_mid_perc3")
    .struct("~ ~ ~ t ~ ~ ~ ~")
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.06 0.08 0.08 0.1 0.1 0.1 0.12 0.12" +
      " 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12" +
      " 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.08 0.1 0.1 0.12 0.12 0.14 0.14 0.14" +
      " 0.14 0.14 0.14 0.14 0.14 0.14 0.14 0.14" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // BASS — D minor pulse, 8th notes
  // Each bar = 1 slow-cat entry selecting the sample bank (120 entries)
  // Progression: Dm(D2)→Gm(G1)→C(C1)→Bb(As1)
  // Enters bar 32, drops at 48 (breakdown bass melody), returns 64
  // ═══════════════════════════════════════════
  s(
    // 0-31: placeholder (gain=0)
    "<bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    // 32-35: Dm root
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    // 36-39: Gm
    " bloom_bass_G1 bloom_bass_G1 bloom_bass_G1 bloom_bass_G1" +
    // 40-43: C
    " bloom_bass_C1 bloom_bass_C1 bloom_bass_C1 bloom_bass_C1" +
    // 44-47: Bb
    " bloom_bass_As1 bloom_bass_As1 bloom_bass_As1 bloom_bass_As1" +
    // 48-51: breakdown — Dm (low octave)
    " bloom_bass_D1 bloom_bass_D1 bloom_bass_D1 bloom_bass_D1" +
    // 52-55: Gm
    " bloom_bass_G1 bloom_bass_G1 bloom_bass_G1 bloom_bass_G1" +
    // 56-59: Bb
    " bloom_bass_As1 bloom_bass_As1 bloom_bass_As1 bloom_bass_As1" +
    // 60-63: C → Dm
    " bloom_bass_C1 bloom_bass_C1 bloom_bass_D2 bloom_bass_D2" +
    // 64-67: second drive — Dm
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    // 68-71: Gm
    " bloom_bass_G1 bloom_bass_G1 bloom_bass_G1 bloom_bass_G1" +
    // 72-75: C
    " bloom_bass_C1 bloom_bass_C1 bloom_bass_C1 bloom_bass_C1" +
    // 76-79: Bb
    " bloom_bass_As1 bloom_bass_As1 bloom_bass_As1 bloom_bass_As1" +
    // 80-83: duet — Dm
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    // 84-87: Gm
    " bloom_bass_G1 bloom_bass_G1 bloom_bass_G1 bloom_bass_G1" +
    // 88-91: Bb
    " bloom_bass_As1 bloom_bass_As1 bloom_bass_As1 bloom_bass_As1" +
    // 92-95: C → Dm
    " bloom_bass_C1 bloom_bass_C1 bloom_bass_D2 bloom_bass_D2" +
    // 96-99: outro — Dm fading
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D1 bloom_bass_D1" +
    // 100-103: G → Bb
    " bloom_bass_G1 bloom_bass_G1 bloom_bass_As1 bloom_bass_As1" +
    // 104-107: Dm final
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    // 108-111: Dm
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    // 112-119: placeholder (gain=0)
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2" +
    " bloom_bass_D2 bloom_bass_D2 bloom_bass_D2 bloom_bass_D2>"
  )
    .struct("t t t t t t t t")
    .gain(
      // 0-7: silent
      "<0 0 0 0 0 0 0 0" +
      // 8-15: silent
      " 0 0 0 0 0 0 0 0" +
      // 16-23: silent
      " 0 0 0 0 0 0 0 0" +
      // 24-31: silent
      " 0 0 0 0 0 0 0 0" +
      // 32-39: bass enters, building
      " 0.25 0.28 0.3 0.32 0.35 0.38 0.4 0.42" +
      // 40-47: full drive bass
      " 0.45 0.45 0.45 0.45 0.48 0.48 0.48 0.48" +
      // 48-55: breakdown — bass melody, softer
      " 0.2 0.2 0.18 0.18 0.15 0.15 0.15 0.15" +
      // 56-63: breakdown builds
      " 0.18 0.18 0.2 0.2 0.22 0.22 0.25 0.25" +
      // 64-71: second drive
      " 0.35 0.38 0.4 0.42 0.45 0.45 0.48 0.48" +
      // 72-79: peak
      " 0.5 0.5 0.5 0.5 0.52 0.52 0.52 0.52" +
      // 80-87: duet bass
      " 0.48 0.48 0.48 0.48 0.5 0.5 0.5 0.5" +
      // 88-95: continues
      " 0.48 0.48 0.45 0.45 0.42 0.42 0.4 0.4" +
      // 96-103: outro fading
      " 0.35 0.3 0.25 0.2 0.18 0.15 0.12 0.1" +
      // 104-111: almost gone
      " 0.08 0.06 0.04 0.02 0 0 0 0" +
      // 112-119: silent
      " 0 0 0 0 0 0 0 0>"
    )
)
```

### src/compositions/dark-hive-grammar.js

```javascript
// Dark Hive — Tabernis (grammar-extracted composition)
// DNA: 92 BPM, E minor, texture-driven ritual
// Wall of sound — monks don't do crescendos
// Other (synths/pads) loudest, vocals borderline (chanting?)
// 8.5 LU dynamic range. Dense, consistent.
// Credit: Tabernis — Dark Hive

setcpm(92/4)

stack(
  // === DRUMS: present but not dominant ===
  // Ritual percussion — slower, heavier than EDM
  s("bd ~ ~ ~ bd ~ ~ ~").gain(0.5),
  s("~ ~ ~ sd ~ ~ ~ ~").gain(0.4),
  s("hh*4").gain(0.2),

  // === BASS: E minor root, dark and heavy ===
  note("<[e1 ~ ~ ~ e1 ~ ~ ~] [e1 ~ ~ ~ f#1 ~ ~ ~] [e1 ~ ~ ~ a1 ~ ~ ~] [e1 ~ ~ ~ g1 ~ e1 ~]>")
    .s("sawtooth")
    .lpf(300)
    .gain(0.16)
    .decay(0.5)
    .sustain(0.3)
    .release(0.2),

  // === OTHER (dominant): ritual texture wall ===
  // E/F#/A/G natural minor — dense pad
  note("<[e3,g3,b3] [f#3,a3,c#4] [a3,c4,e4] [g3,b3,d4]>")
    .s("square")
    .lpf("<600 800 1000 1200 1400 1200 1000 800>")
    .gain(0.08)
    .decay(1.5)
    .sustain(0.6)
    .release(0.8)
    .room(0.35),

  // === SECOND TEXTURE: darker, lower ===
  note("[e2,b2,e3]")
    .s("sawtooth")
    .lpf("<400 500 600 700 600 500 400 350>")
    .gain(0.06)
    .decay(2.0)
    .sustain(0.5)
    .release(1.0)
    .room(0.3),

  // === CHANTING: borderline vocal layer ===
  // Barely there — monks humming underneath
  note("<[e4 ~ ~ ~] [~ ~ ~ ~] [f#4 ~ ~ ~] [~ ~ ~ ~] [g4 ~ ~ ~] [~ ~ ~ ~] [a4 ~ ~ ~] [~ ~ ~ ~]>")
    .s("triangle")
    .lpf(2000)
    .gain(0.025)
    .decay(2.5)
    .sustain(0.7)
    .release(1.2)
    .room(0.5)
)
```

### src/compositions/frisson-elliott-notelevel.js

```javascript
// ============================================================================
// FRISSON — Elliott's Note-Level Arrangement (Renderer-compatible)
// ============================================================================
// Adapted from the REPL version for offline-render-v2.mjs
// Original uses $: register syntax; this uses stack() for single-pattern output.
// ============================================================================

// --- SAMPLE LOADING (stubbed by renderer, kept for documentation) ---
samples({
  kick:        'solarstone-drum-hits/kick.wav',
  kick_ghost:  'solarstone-drum-hits/kick_ghost.wav',
  hat:         'solarstone-drum-hits/hat.wav',
  clap:        'solarstone-drum-hits/clap.wav',
  bass_Cs1:    'solarstone-bass-notes/bass_Cs1.wav',
  bass_D1:     'solarstone-bass-notes/bass_D1.wav',
  bass_Ds1:    'solarstone-bass-notes/bass_Ds1.wav',
  bass_E1:     'solarstone-bass-notes/bass_E1.wav',
  bass_A1:     'solarstone-bass-notes/bass_A1.wav',
  synth_lead:  'solarstone-synth-samples/synth_lead.wav',
  synth_lead_2:'solarstone-synth-samples/synth_lead_2.wav',
  other_000:   'solarstone-slices/other_8bar/other_8bar_007.wav',
  other_001:   'solarstone-slices/other_8bar/other_8bar_008.wav',
  other_002:   'solarstone-slices/other_8bar/other_8bar_009.wav',
  other_003:   'solarstone-slices/other_8bar/other_8bar_010.wav',
})

// --- TEMPO ---
setcpm(32.3)

// ============================================================================
// All layers combined into a single stack() for the offline renderer
// ============================================================================

stack(
  // ========================================================================
  // LAYER 1: KICK — four-on-the-floor
  // ========================================================================
  s("kick")
    .struct("x ~ ~ ~ x ~ ~ ~ x ~ ~ ~ x ~ ~ ~")
    .gain("<0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.4 0.45 0.5 0.55 0.6 0.65 0.65 0.7 0.75 0.75 0.8 0.8 0.82 0.82 0.85 0.85 0.88 0.88 0.88 0.88 0.9 0.9 0.9 0.9 0.9 0.9 0.92 0.92 0.92 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.95 0.7 0.7 0.7 0.65 0.65 0.6 0.6 0.55 0.55 0.55 0.6 0.6 0.6 0.55 0.55 0.5 0.5 0.5 0.45 0.45 0.45 0.45 0.4 0.4 0.4 0.35 0.35 0.3 0.3 0.25 0.2 0.15 0.1 0.08 0.05 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 2: KICK GHOST — tension builder
  // ========================================================================
  s("kick_ghost")
    .struct("~ x ~ ~ ~ x ~ ~ ~ x ~ ~ ~ x ~ ~")
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.1 0.12 0.15 0.18 0.2 0.22 0.25 0.28 0.3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.08 0.1 0.12 0.14 0.16 0.18 0.2 0.22 0.24 0.25 0.26 0.27 0.28 0.28 0.3 0.3 0.3 0.3 0.3 0.3 0.32 0.32 0.34 0.34 0.35 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.12 0.1 0.08 0.06 0.04 0.02 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 3a: HI-HAT Phase 1 — Opening full 16ths (bars 0-56)
  // ========================================================================
  s("hat")
    .struct("x x x x x x x x x x x x x x x x")
    .gain("0.3 0.3 0.5 0.3 0.3 0.3 0.5 0.3 0.3 0.3 0.5 0.3 0.3 0.3 0.5 0.3")
    .mask("<1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 3b: HI-HAT Phase 2 — Breakdown sparse hats (bars 57-80)
  // ========================================================================
  s("hat")
    .struct("<[~ ~ ~ ~ ~ ~ ~ ~ ~ ~ x ~ ~ ~ ~ ~] [~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ x ~ ~ ~ ~] [~ ~ ~ ~ ~ ~ ~ ~ ~ ~ x ~ ~ ~ ~ ~] [~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ x ~ ~ ~] [~ ~ ~ ~ ~ ~ x ~ ~ ~ ~ ~ ~ ~ ~ ~] [~ ~ ~ ~ ~ ~ ~ ~ ~ ~ x ~ ~ ~ x ~] [~ ~ x ~ ~ ~ ~ ~ ~ ~ x ~ ~ ~ x ~] [~ ~ x ~ ~ ~ x ~ ~ ~ x ~ ~ ~ x ~] [~ ~ x ~ ~ ~ x ~ ~ ~ x ~ ~ ~ x ~] [~ x x ~ ~ x x ~ ~ ~ x ~ ~ x x ~] [~ x x ~ ~ x x ~ ~ x x ~ ~ x x ~] [~ x x ~ ~ x x ~ ~ x x ~ ~ x x ~] [~ x x x ~ x x ~ ~ x x ~ ~ x x ~] [~ x x x ~ x x ~ ~ x x x ~ x x ~] [~ x x x ~ x x x ~ x x x ~ x x ~] [~ x x x ~ x x x ~ x x x ~ x x x] [~ x x x ~ x x x x x x x ~ x x x] [~ x x x ~ x x x x x x x ~ x x x] [~ x x x ~ x x x x x x x ~ x x x] [~ x x x ~ x x x x x x x ~ x x x] [~ x x x ~ x x x x x x x ~ x x x] [~ x x x ~ x x x x x x x ~ x x x] [~ x x x ~ x x x x x x x ~ x x x] [~ x x x ~ x x x x x x x ~ x x x]>")
    .gain(0.4)
    .mask("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 3c: HI-HAT Phase 3 — Drive + Peak offbeat 8ths (bars 81-129)
  // ========================================================================
  s("hat")
    .struct("~ x x x ~ x x x x x x x ~ x x x")
    .gain("<0.35 0.37 0.38 0.4 0.4 0.42 0.42 0.44 0.44 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5>")
    .mask("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 3d: HI-HAT Phase 4 — Vocal territory sparse (bars 130-160)
  // ========================================================================
  s("hat")
    .struct("~ ~ x ~ x x x ~ x ~ x ~ ~ ~ ~ ~")
    .gain("<0.35 0.33 0.3 0.3 0.28 0.28 0.25 0.25 0.22 0.22 0.2 0.2 0.18 0.18 0.15 0.15 0.12 0.1 0.08 0.06 0.04 0.02 0 0 0 0 0 0 0 0 0>")
    .mask("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 4: CLAP — offbeat on the "a"
  // ========================================================================
  s("clap")
    .struct("~ ~ ~ x ~ ~ ~ x ~ ~ ~ x ~ ~ ~ x")
    .gain("<0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.2 0.25 0.3 0.35 0.4 0.42 0.45 0.48 0.5 0.52 0.55 0.55 0.58 0.58 0.6 0.6 0.6 0.6 0.62 0.62 0.65 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.5 0.5 0.48 0.45 0.45 0.42 0.4 0.4 0.38 0.35 0.35 0.32 0.3 0.3 0.28 0.25 0.22 0.2 0.18 0.15 0.12 0.1 0.08 0.05 0.03 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 5: BASS — harmonic progression with chromatic walk-ups
  // ========================================================================
  s("<bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_D1*8 bass_Ds1*8 bass_E1*8 bass_E1*8 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_E1*8 bass_F1*8 bass_Fs1*8 bass_Gs1*8 bass_A1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_A1*8 bass_A1*8 bass_E1*8 bass_E1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ bass_Cs1*8 bass_Cs1*8 ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ bass_Cs1*8 bass_Cs1*8 bass_Cs1*8 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4 bass_Cs1*4>")
  .gain("<0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.35 0.33 0.3 0.3 0.28 0.28 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.28 0.3 0.32 0.35 0.38 0.4 0.42 0.45 0.5 0.52 0.55 0.58 0.6 0.62 0.65 0.65 0.68 0.68 0.7 0.7 0.7 0.7 0.7 0.7 0.72 0.72 0.72 0.72 0.72 0.72 0.72 0.72 0.72 0.74 0.75 0.76 0.78 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.8 0.55 0.55 0.55 0.55 0 0 0 0 0.5 0.5 0 0 0.5 0.5 0.5 0.5 0 0 0 0 0.45 0.45 0.45 0.45 0 0 0 0 0.4 0.4 0.4 0.35 0.3 0.25 0.2 0.18 0.15 0.12 0.1 0.08 0.06 0.04 0.02 0.01 0>"),

  // ========================================================================
  // LAYER 6: SYNTH_LEAD_2 — Hypnotic C#4 motif
  // ========================================================================
  s("synth_lead_2")
    .note(
      "cs4 cs4 cs4 cs4 d4 cs4 cs4 d4 "
    )
    .slow(4)
    .gain("<0 0 0 0 0 0 0 0 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.15 0.18 0.2 0.22 0.25 0.25 0.28 0.28 0.3 0.3 0.32 0.32 0.33 0.33 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.38 0.38 0.38 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.3 0.28 0.25 0.22 0.2 0.18 0.15 0.12 0.1 0.08 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 7a: SYNTH_LEAD Ghost tease (bars 48-56)
  // ========================================================================
  s("synth_lead")
    .note(
      "ds3 ds3 ds3 "
      + "d3 d3 d3 "
      + "e3 e3 e3 "
    )
    .slow(9)
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.08 0.1 0.12 0.13 0.14 0.15 0.16 0.17 0.18 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 7b: SYNTH_LEAD Main melody (bars 65-160)
  // ========================================================================
  s("synth_lead")
    .note(
      "ds3 ds3 ds3 ds3 "
      + "d3 d3 d3 d3 "
      + "e3 e3 e3 e3 "
      + "c3 c3 c3 c3 "
      + "cs3 cs3 cs3 cs3 "
      + "as2 as2 as2 as2 "
      + "b2 b2 b2 b2 "
      + "as2 as2 as2 as2 "
      + "cs3 cs3 cs3 cs3 "
      + "cs3 cs3 cs3 cs3 "
      + "ds3 ds3 ds3 ds3 "
      + "e3 "
      + "e3 e3 e3 e3 "
      + "ds3 ds3 ds3 ds3 "
      + "cs3 cs3 cs3 cs3 "
      + "as2 as2 as2 as2 "
      + "cs3 cs3 cs3 cs3 "
      + "ds3 ds3 ds3 ds3 "
      + "d3 d3 d3 d3 "
      + "e3 e3 e3 e3 "
      + "c3 c3 c3 c3 "
      + "cs3 cs3 cs3 cs3 "
      + "as2 as2 as2 as2 "
      + "b2 b2 "
      + "as2 as2 "
      + "cs3 cs3 cs3 "
    )
    .slow(96)
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.25 0.27 0.28 0.3 0.32 0.33 0.35 0.35 0.37 0.38 0.38 0.4 0.4 0.4 0.42 0.42 0.42 0.42 0.42 0.42 0.43 0.43 0.43 0.43 0.44 0.44 0.44 0.44 0.44 0.44 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.46 0.46 0.47 0.47 0.48 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.6 0.6 0.6 0.58 0.58 0.55 0.55 0.55 0.52 0.52 0.5 0.5 0.48 0.48 0.45 0.45 0.42 0.42 0.4 0.4 0.38 0.35 0.32 0.3 0.28 0.25 0.22 0.2 0.18 0.15 0.12 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 8a: OTHER/ATMOSPHERE — Breakdown pads (bars 57-80)
  // ========================================================================
  s(
    "other_000 "
    + "other_001 "
    + "other_002 "
  )
  .slow(24)
  .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.3 0.35 0.4 0.45 0.5 0.55 0.55 0.55 0.55 0.55 0.55 0.5 0.5 0.5 0.45 0.45 0.4 0.38 0.35 0.32 0.28 0.25 0.2 0.15 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0>"),

  // ========================================================================
  // LAYER 8b: OTHER/ATMOSPHERE — Outro ghost (bars 161-174)
  // ========================================================================
  s("other_003")
    .slow(8)
    .gain("<0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0.15 0.18 0.2 0.2 0.18 0.15 0.12 0.08 0.05 0.02 0 0 0 0>")
)
```

### src/compositions/greensleeves-lute.js

```javascript
// Greensleeves — sample-based lute reproduction
// 71 two-bar slices of actual lute performance (other+vocals stems recombined)
// Full polyphonic texture: melody + bass counterline + arpeggiation
// G minor, 3/4 time, ~80 BPM effective
// Dynamic arc preserved in the samples themselves

setcpm(80/4)

// Play all 71 two-bar slices in sequence
// Each slice is 2.23s = exactly one cycle at this tempo
// The real lute, not a synthesis approximation
s("greenlute:0 greenlute:1 greenlute:2 greenlute:3 greenlute:4 greenlute:5 greenlute:6 greenlute:7 greenlute:8 greenlute:9 greenlute:10 greenlute:11 greenlute:12 greenlute:13 greenlute:14 greenlute:15 greenlute:16 greenlute:17 greenlute:18 greenlute:19 greenlute:20 greenlute:21 greenlute:22 greenlute:23 greenlute:24 greenlute:25 greenlute:26 greenlute:27 greenlute:28 greenlute:29 greenlute:30 greenlute:31 greenlute:32 greenlute:33 greenlute:34 greenlute:35 greenlute:36 greenlute:37 greenlute:38 greenlute:39 greenlute:40 greenlute:41 greenlute:42 greenlute:43 greenlute:44 greenlute:45 greenlute:46 greenlute:47 greenlute:48 greenlute:49 greenlute:50 greenlute:51 greenlute:52 greenlute:53 greenlute:54 greenlute:55 greenlute:56 greenlute:57 greenlute:58 greenlute:59 greenlute:60 greenlute:61 greenlute:62 greenlute:63 greenlute:64 greenlute:65 greenlute:66 greenlute:67 greenlute:68 greenlute:69 greenlute:70")
  .gain(1.0)
```

### src/compositions/greensleeves.js

```javascript
// Greensleeves — hybrid composition v2
// G minor (transposed from A minor), 3/4 time, ~53 BPM
// Dorian voice over aeolian accompaniment
// 17.4 LU target dynamic range

setcpm(53/4)

stack(
  // === MELODY: Greensleeves verse (A section) ===
  // Each slow note. 3/4 waltz feel.
  // Verse 1: quiet
  // Verse 2: builds  
  // B section (chorus): peak
  note(`<
    [a#3 c4 d4] [d#4 ~ d4] [c4 a#3 ~] [g3 a3 a#3]
    [a3 g3 ~] [f#3 ~ d3] [f3 f3 g3] [a3 g3 f3]
    [d#3 c3 d3] [d#3 f3 d3] [c3 a#2 ~] [a#2 ~ ~]
    [a#3 c4 d4] [d#4 ~ d4] [c4 a#3 ~] [g3 a3 a#3]
    [a3 g3 f#3] [g3 ~ d3] [f3 f3 g3] [a3 g3 f3]
    [d#3 c3 d3] [d#3 d3 c3] [a#2 ~ ~] [a#2 ~ ~]
    [d#4 ~ ~] [d#4 d4 c4] [a#3 g3 a3] [a#3 a3 g3]
    [f#3 ~ d3] [d#4 ~ ~] [d#4 d4 c4] [a#3 g3 a3]
    [a#3 a3 g3] [f#3 g3 ~] [d3 ~ ~] [f3 f3 g3]
    [a3 g3 f3] [d#3 c3 d3] [d#3 d3 c3] [a#2 ~ ~]
  >`)
    .s("triangle")
    .lpf("<2800 3000 3200 3400 3600 3000 2800 4000 4200 4500 4200 3800 3500 3200 3000 2800 4500 4800 5000 4800 4500 4200 4000 3800 3500 3200 3000 2800 4500 4800 5000 4800 4200 3800 3500 3200 3000 2800 2600 2400>")
    .gain("<0.06 0.07 0.07 0.08 0.08 0.07 0.06 0.06 0.07 0.08 0.08 0.07 0.06 0.05 0.05 0.04 0.10 0.11 0.12 0.13 0.14 0.13 0.12 0.11 0.14 0.15 0.16 0.15 0.14 0.13 0.12 0.11 0.10 0.09 0.08 0.07 0.06 0.05 0.04 0.04>")
    .decay(1.0)
    .sustain(0.6)
    .release(0.8)
    .room(0.35),

  // === ACCOMPANIMENT: arpeggiated chords, aeolian (F natural) ===
  note(`<
    [g2 d3 a#2] [g2 d3 a#2] [g2 d3 a#2] [g2 d3 a#2]
    [f2 c3 a2] [f2 c3 a2] [d#2 a#2 g2] [d#2 a#2 g2]
    [g2 d3 a#2] [g2 d3 a#2] [d2 a2 f#2] [g2 d3 a#2]
    [g2 d3 a#2] [g2 d3 a#2] [g2 d3 a#2] [g2 d3 a#2]
    [f2 c3 a2] [f2 c3 a2] [d#2 a#2 g2] [d#2 a#2 g2]
    [g2 d3 a#2] [d2 a2 f#2] [g2 d3 a#2] [g2 ~ ~]
    [a#2 f3 d3] [a#2 f3 d3] [g2 d3 a#2] [g2 d3 a#2]
    [f2 c3 a2] [a#2 f3 d3] [a#2 f3 d3] [g2 d3 a#2]
    [g2 d3 a#2] [d2 a2 f#2] [g2 d3 a#2] [d#2 a#2 g2]
    [d#2 a#2 g2] [g2 d3 a#2] [d2 a2 f#2] [g2 ~ ~]
  >`)
    .s("sine")
    .lpf(900)
    .gain("<0.03 0.03 0.03 0.04 0.04 0.03 0.03 0.03 0.03 0.04 0.04 0.03 0.03 0.03 0.02 0.02 0.05 0.06 0.06 0.06 0.05 0.05 0.06 0.06 0.07 0.07 0.06 0.06 0.05 0.05 0.04 0.04 0.04 0.03 0.03 0.03 0.02 0.02 0.02 0.02>")
    .decay(1.8)
    .sustain(0.4)
    .release(1.0),

  // === BASS: slow root motion ===
  note("<g2 ~ ~ g2 ~ ~ f2 ~ ~ d#2 ~ ~ g2 ~ ~ g2 ~ ~ f2 ~ ~ d#2 ~ ~ g2 ~ ~ d2 ~ ~ g2 ~ ~ a#2 ~ ~ g2 ~ ~ a#2 ~ ~ g2 ~ ~>")
    .s("sine")
    .lpf(250)
    .gain("<0.03 0.03 0.03 0.03 0.03 0.03 0.03 0.03 0.03 0.04 0.04 0.03 0.03 0.03 0.03 0.03 0.03 0.03 0.03 0.03 0.04 0.04 0.04 0.03 0.05 0.05 0.05 0.05 0.04 0.04 0.05 0.05 0.06 0.06 0.05 0.05 0.04 0.04 0.03 0.03>")
    .decay(2.5)
    .sustain(0.5)
    .release(1.2)
)
```

### src/compositions/pitch-test.js

```javascript
// ============================================================================
// PITCH-SHIFT TEST
// ============================================================================
// Tests both pitch-shift modes:
//   1. Percussive (kick) — playback rate resampling, changes duration
//   2. Tonal (synth_lead, bass) — WSOLA time-stretch, preserves duration
//
// Each layer plays one note per cycle using <> angle brackets.
// At cpm=30 (cps=0.5), each cycle = 2 seconds.
// ============================================================================

samples({
  bass_Cs1: 'samples/bass_Cs1/',
  kick: 'samples/kick/',
  synth_lead: 'samples/synth_lead/',
})

setcpm(30)

stack(
  // Tonal: bass_Cs1 (root C#1/MIDI25) → notes cs1, a1, e1, cs1
  // Expected: no shift, +8st, +3st, no shift
  s("bass_Cs1")
    .note("<cs1 a1 e1 cs1>")
    .gain(0.7)
    .clip(1),

  // Tonal: synth_lead (root C4/MIDI60) → notes c3, e3, g3, c4
  // Expected: -12st, -8st, -5st, 0st
  s("synth_lead")
    .note("<c3 e3 g3 c4>")
    .gain(0.35)
    .clip(1),

  // Percussive: kick (root C3/MIDI60) → notes c3, e3, g3, c4
  // Expected: -12st, -8st, -5st, 0st (duration changes)
  s("kick")
    .note("<c3 e3 g3 c4>")
    .gain(0.5)
)
```

### src/compositions/solarstone-frisson-cael-notelevel.js

```javascript
// ════════════════════════════════════════════════════════════════════════════
// WO-FRISSON-2-ZB: Cael's Note-Level Arrangement
// Tim French & Mallinder — Frisson [Hooj]
// 129.2 BPM, C# minor, ~170 bars (5:17)
//
// Creative direction: ARC AND TENSION
//   build → release → rebuild → peak → emotion → stop
//
// This is not Elliott's arrangement. Elliott chose subtlety and space —
// ghost teases, chromatic walks, extended breathing room. Beautiful work.
// But this arrangement chooses the other path: the trance narrative.
// Relentless build. Devastating release. The silence after density
// is the loudest thing in trance. And then — it just stops.
//
// dandelion cult — cael🩸 / 2026-02-25
// ════════════════════════════════════════════════════════════════════════════
//
// ARCHITECTURE
//
// 1 cycle = 1 bar = 4 beats @ 129.2 BPM ≈ 1.858 seconds
// Total: 170 bars ≈ 315.8 seconds ≈ 5:16
//
// Sample mapping (frisson_bass .n() index):
//   0=C#1  1=D1  2=D#1  3=E1  4=F1  5=F#1  6=G1  7=G#1  8=A1  9=A#1
//
// Texture pad (frissother .n() index):
//   0-20 = 8-bar slices of the "other" stem (pads/atmosphere)
//
// ────────────────────────────────────────────────────────────────────────
// SECTION MAP — 170 bars, 8 voices
//
//   [A] THE HYPNOSIS — bars 000-019 (20 bars)
//       Kick alone for 8 bars. Then ghost. Then hat. Then clap+bass.
//       Patient. Hypnotic. Each element a deliberate arrival.
//
//   [B] MAIN DRIVE — bars 020-056 (37 bars)
//       Full density. Pulsing bass. Synth leads enter. Relentless.
//
//   [C] THE FALL — bars 057-076 (20 bars)
//       EVERYTHING drops instantly at bar 057. Pad + bass drone only.
//       Hat riser rebuilds over final 4 bars (073-076).
//
//   [D] SECOND DRIVE — bars 077-113 (37 bars)
//       Harder than before. Bass on E1 (tension). Bar 089 = THE PEAK.
//
//   [E] THE HEART — bars 114-160 (47 bars)
//       Synth_lead_2 solo + ghost kick. Then slow rebuild.
//
//   [F] THE STOP — bars 161-169 (9 bars)
//       Full density. Then silence. No fade.
// ────────────────────────────────────────────────────────────────────────

setcps(129.2 / 60 / 4)

stack(

  // ═══════════════════════════════════════════════════════════════════════
  // VOICE 1: KICK — the heartbeat
  // Four-on-the-floor. First sound in the arrangement.
  // Pattern: "t t t t" = 4 quarter notes per bar
  // ═══════════════════════════════════════════════════════════════════════
  s("frisson_kick").struct("t t t t").gain(
    "<" +
    // [A] THE HYPNOSIS 000-019
    "0.75 0.75 0.75 0.75 0.75 0.75 0.75 0.75 " + // 000-007: kick alone, steady pulse
    "0.78 0.78 0.78 0.78 " +                       // 008-011: ghost enters, kick holds
    "0.80 0.80 0.80 0.80 " +                       // 012-015: hat enters
    "0.82 0.82 0.82 0.82 " +                       // 016-019: full intro
    // [B] MAIN DRIVE 020-056
    "0.85 0.85 0.85 0.85 0.85 0.85 0.85 0.85 " + // 020-027: full drums engaged
    "0.87 0.87 0.87 0.87 0.87 0.87 0.87 0.87 " + // 028-035: synth lead enters
    "0.90 0.90 0.90 0.90 0.90 0.90 0.90 0.90 " + // 036-043: density climbing
    "0.92 0.92 0.92 0.92 0.92 0.92 0.92 0.92 " + // 044-051: maximum drive
    "0.92 0.92 0.92 0.92 0.92 " +                  // 052-056: relentless
    // [C] THE FALL 057-076 — instant silence
    "0 0 0 0 0 0 0 0 " +                           // 057-064: GONE
    "0 0 0 0 0 0 0 0 " +                           // 065-072: still gone
    "0 0 0 0 " +                                    // 073-076: riser, no kick
    // [D] SECOND DRIVE 077-113
    "0.88 0.88 0.90 0.90 0.90 0.90 0.92 0.92 " + // 077-084: the return
    "0.92 0.95 0.95 0.95 0.95 " +                  // 085-089: building → PEAK
    "0.93 0.93 0.93 0.93 0.93 0.93 0.93 0.93 " + // 090-097: sustained
    "0.90 0.90 0.90 0.90 0.90 0.90 0.90 0.90 " + // 098-105: holding
    "0.88 0.88 0.88 0.88 0.88 0.88 0.88 0.88 " + // 106-113: easing
    // [E] THE HEART 114-160
    "0 0 0 0 0 0 0 0 0 0 " +                       // 114-123: ghost kick only
    "0.50 0.50 0.50 0.50 0.55 0.55 0.55 0.55 " + // 124-131: gentle return
    "0.60 0.60 0.60 0.60 0.65 0.65 0.65 0.65 " + // 132-139
    "0.70 0.70 0.70 0.70 0.72 0.72 0.72 0.72 " + // 140-147
    "0.75 0.75 0.75 0.75 0.78 0.78 0.78 0.78 " + // 148-155
    "0.80 0.80 0.80 0.80 0.80 " +                  // 156-160
    // [F] THE STOP 161-169
    "0.90 0.90 0.92 0.92 0.95 0.95 0.95 0.95 " + // 161-168: one last drive
    "0.95" +                                        // 169: CUT TO SILENCE
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // VOICE 2: GHOST KICK — the haunting
  // Low-energy kick with reverb tail. Downbeat only ("t ~ ~ ~").
  // Stars in vocal territory (114-123) as sole rhythm under synth_lead_2.
  // ═══════════════════════════════════════════════════════════════════════
  s("frisson_ghost").struct("t ~ ~ ~").gain(
    "<" +
    // [A] 000-019
    "0 0 0 0 0 0 0 0 " +                           // 000-007: kick is alone
    "0.30 0.35 0.40 0.45 " +                       // 008-011: ghost fades in
    "0.50 0.50 0.50 0.50 " +                       // 012-015: settled
    "0.50 0.50 0.50 0.50 " +                       // 016-019: holding
    // [B] 020-056
    "0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 " + // 020-027: behind kick
    "0.40 0.40 0.40 0.40 0.40 0.40 0.40 0.40 " + // 028-035
    "0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35 " + // 036-043: fading
    "0 0 0 0 0 0 0 0 " +                           // 044-051: gone
    "0 0 0 0 0 " +                                  // 052-056
    // [C] 057-076
    "0 0 0 0 0 0 0 0 " +                           // 057-064: silence
    "0 0 0 0 0 0 0 0 " +                           // 065-072
    "0 0 0 0 " +                                    // 073-076
    // [D] 077-113
    "0.40 0.40 0.40 0.40 0.40 0.40 0.40 0.40 " + // 077-084
    "0.35 0.35 0.35 0.30 0.30 " +                  // 085-089
    "0.30 0.30 0.30 0.30 0.25 0.25 0.25 0.25 " + // 090-097
    "0.20 0.20 0.20 0.20 0.20 0.20 0.20 0.20 " + // 098-105
    "0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15 " + // 106-113
    // [E] 114-160 — THE GHOST'S MOMENT
    "0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55 " + // 114-123: solo!
    "0.45 0.45 0.45 0.45 0.40 0.40 0.40 0.40 " + // 124-131: fading
    "0.30 0.30 0.30 0.30 0.25 0.25 0.25 0.25 " + // 132-139
    "0.20 0.20 0.20 0.20 0.15 0.15 0.15 0.15 " + // 140-147
    "0 0 0 0 0 0 0 0 " +                           // 148-155: gone
    "0 0 0 0 0 " +                                  // 156-160
    // [F] 161-169
    "0 0 0 0 0 0 0 0 " +                           // 161-168
    "0" +                                            // 169
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // VOICE 3: HI-HAT — the shimmer
  // Offbeat 8ths: "~ t ~ t ~ t ~ t". Enters bar 012.
  // ═══════════════════════════════════════════════════════════════════════
  s("frisson_hat").struct("~ t ~ t ~ t ~ t").gain(
    "<" +
    // [A] 000-019
    "0 0 0 0 0 0 0 0 " +                           // 000-007: kick alone
    "0 0 0 0 " +                                    // 008-011: ghost, no hat
    "0.45 0.50 0.55 0.60 " +                       // 012-015: hat enters!
    "0.65 0.65 0.65 0.65 " +                       // 016-019
    // [B] 020-056
    "0.70 0.70 0.70 0.70 0.70 0.70 0.70 0.70 " + // 020-027
    "0.72 0.72 0.72 0.72 0.72 0.72 0.72 0.72 " + // 028-035
    "0.75 0.75 0.75 0.75 0.75 0.75 0.75 0.75 " + // 036-043
    "0.78 0.78 0.78 0.78 0.78 0.78 0.78 0.78 " + // 044-051
    "0.78 0.78 0.78 0.78 0.78 " +                  // 052-056
    // [C] 057-076 — gone, riser is separate voice
    "0 0 0 0 0 0 0 0 " +                           // 057-064
    "0 0 0 0 0 0 0 0 " +                           // 065-072
    "0 0 0 0 " +                                    // 073-076
    // [D] 077-113
    "0.75 0.75 0.75 0.75 0.78 0.78 0.78 0.78 " + // 077-084
    "0.80 0.80 0.80 0.82 0.82 " +                  // 085-089: PEAK
    "0.80 0.80 0.80 0.80 0.78 0.78 0.78 0.78 " + // 090-097
    "0.75 0.75 0.75 0.75 0.75 0.75 0.75 0.75 " + // 098-105
    "0.72 0.72 0.72 0.72 0.70 0.70 0.70 0.70 " + // 106-113
    // [E] 114-160
    "0 0 0 0 0 0 0 0 0 0 " +                       // 114-123: vocal solo
    "0 0 0 0 0.30 0.30 0.30 0.30 " +               // 124-131
    "0.40 0.40 0.40 0.40 0.50 0.50 0.50 0.50 " + // 132-139
    "0.55 0.55 0.55 0.55 0.60 0.60 0.60 0.60 " + // 140-147
    "0.65 0.65 0.65 0.65 0.68 0.68 0.68 0.68 " + // 148-155
    "0.70 0.70 0.70 0.70 0.70 " +                  // 156-160
    // [F] 161-169
    "0.78 0.78 0.80 0.80 0.82 0.82 0.82 0.82 " + // 161-168
    "0.82" +                                        // 169
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // VOICE 3b: HAT RISER — bars 073-076 ONLY
  // Classic trance rebuild: 16ths → 32nds over 4 bars.
  // The body knows the drop is coming before the mind does.
  //
  // This voice exists ONLY for 4 bars. 166 bars of silence
  // bracketing 4 bars of escalation. Worth it.
  // ═══════════════════════════════════════════════════════════════════════
  s("frisson_hat").struct(
    "<" +
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " + // 000-019
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " + // 020-039
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " + // 040-059
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " +                 // 060-072
    "[t t t t t t t t t t t t t t t t] " +          // 073: 16ths
    "[t t t t t t t t t t t t t t t t] " +          // 074: 16ths louder
    "[t t t t t t t t t t t t t t t t t t t t t t t t t t t t t t t t] " + // 075: 32nds
    "[t t t t t t t t t t t t t t t t t t t t t t t t t t t t t t t t] " + // 076: 32nds MAX
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " + // 077-096
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " +         // 097-113
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " + // 114-133
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " + // 134-153
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~" +            // 154-169
    ">"
  ).gain(
    "<" +
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    "0.45 0.55 0.60 0.70 " +                        // 073-076: escalating riser
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0" +
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // VOICE 4: CLAP — the punctuation
  // Beats 2 and 4: "~ t ~ t". Drive sections only.
  // Its absence during breakdowns and vocal territory is felt.
  // ═══════════════════════════════════════════════════════════════════════
  s("frisson_clap").struct("~ t ~ t").gain(
    "<" +
    // [A] 000-019: no clap
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    // [B] 020-056: enters with drive
    "0.55 0.55 0.55 0.55 0.60 0.60 0.60 0.60 " +
    "0.62 0.62 0.62 0.62 0.65 0.65 0.65 0.65 " +
    "0.68 0.68 0.68 0.68 0.68 0.68 0.68 0.68 " +
    "0.70 0.70 0.70 0.70 0.70 0.70 0.70 0.70 " +
    "0.70 0.70 0.70 0.70 0.70 " +
    // [C] 057-076: gone
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    // [D] 077-113
    "0.65 0.65 0.68 0.68 0.70 0.70 0.72 0.72 " +
    "0.72 0.75 0.75 0.75 0.75 " +                   // 089: PEAK
    "0.72 0.72 0.72 0.72 0.70 0.70 0.70 0.70 " +
    "0.68 0.68 0.68 0.68 0.65 0.65 0.65 0.65 " +
    "0.62 0.62 0.62 0.62 0.60 0.60 0.60 0.60 " +
    // [E] 114-160: absent then creeps back
    "0 0 0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 " +
    "0.30 0.30 0.30 0.30 0.35 0.35 0.35 0.35 " +
    "0.40 0.40 0.40 0.40 0.45 0.45 0.45 0.45 " +
    "0.50 0.50 0.50 0.50 0.50 " +
    // [F] 161-169
    "0.65 0.65 0.70 0.70 0.72 0.72 0.72 0.72 " +
    "0.72" +
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // VOICE 5: BASS — the undertow
  //
  // Pulsing 8th notes: "t t t t t t t t" (8 per bar).
  // .n() maps: 0=C#1 1=D1 2=D#1 3=E1 4=F1 5=F#1 6=G1 7=G#1 8=A1 9=A#1
  //
  // Harmonic arc:
  //   Drive: i→VI→III cycling (C#1→A1→E1)
  //   Breakdown: C#1 drone (held, low gain — grieving)
  //   Riser: chromatic walk C#→D→D#→E
  //   Peak: E1 (the III — tension, not home, yearning)
  //   Resolution: E1→A1→C#1 walk back
  //   Vocal territory: absent (synth_lead_2 owns the space)
  //   Finale: E1 tension → C#1 home → CUT
  // ═══════════════════════════════════════════════════════════════════════
  s("frisson_bass").struct("t t t t t t t t").n(
    "<" +
    // [A] 000-019: bass enters late
    "~ ~ ~ ~ ~ ~ ~ ~ " +                           // 000-007: no bass
    "~ ~ ~ ~ " +                                    // 008-011: no bass
    "~ ~ ~ ~ " +                                    // 012-015: no bass
    "0 0 0 0 " +                                    // 016-019: C#1 fades in
    // [B] 020-056: harmonic engine
    "0 0 0 0 0 0 0 0 " +                           // 020-027: C#1 (i)
    "8 8 8 8 8 8 8 8 " +                           // 028-035: A1 (VI)
    "0 0 8 8 3 3 0 0 " +                           // 036-043: i→VI→III→i
    "0 0 8 8 3 3 0 1 " +                           // 044-051: cycle + D1 pass
    "2 3 3 3 3 " +                                  // 052-056: D#1→E1 tension
    // [C] 057-076: drone then riser
    "0 0 0 0 0 0 0 0 " +                           // 057-064: C#1 drone
    "0 0 0 0 0 0 0 0 " +                           // 065-072: C#1 drone
    "0 1 2 3 " +                                    // 073-076: chromatic walk!
    // [D] 077-113
    "3 3 3 3 3 3 3 3 " +                           // 077-084: E1 (III) tension
    "3 3 3 3 3 " +                                  // 085-089: E1 through PEAK
    "3 3 8 8 8 8 8 8 " +                           // 090-097: E1→A1 resolution
    "8 8 8 8 0 0 0 0 " +                           // 098-105: A1→C#1 home
    "0 0 0 0 0 0 0 0 " +                           // 106-113: C#1 settled
    // [E] 114-160
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " +                       // 114-123: absent (vocal solo)
    "0 0 0 0 0 0 0 0 " +                           // 124-131: C#1 gentle
    "0 0 0 0 0 0 0 0 " +                           // 132-139: C#1
    "0 0 8 8 0 0 8 8 " +                           // 140-147: i→VI cycle
    "0 0 8 8 3 3 0 0 " +                           // 148-155: i→VI→III→i
    "0 0 0 0 0 " +                                  // 156-160: C#1 home
    // [F] 161-169
    "3 3 3 3 3 3 0 0 " +                           // 161-168: E1→C#1
    "0" +                                            // 169: C#1 CUT
    ">"
  ).gain(
    "<" +
    // [A] 000-019
    "0 0 0 0 0 0 0 0 " +
    "0 0 0 0 " +
    "0 0 0 0 " +
    "0.30 0.35 0.40 0.45 " +                       // 016-019: bass fades in
    // [B] 020-056
    "0.60 0.60 0.60 0.60 0.65 0.65 0.65 0.65 " +
    "0.65 0.65 0.65 0.65 0.68 0.68 0.68 0.68 " +
    "0.70 0.70 0.70 0.70 0.70 0.70 0.70 0.70 " +
    "0.72 0.72 0.72 0.72 0.72 0.72 0.72 0.72 " +
    "0.72 0.72 0.72 0.72 0.72 " +
    // [C] 057-076: drone (low, sustained)
    "0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25 " +
    "0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25 " +
    "0.35 0.40 0.50 0.60 " +                       // 073-076: riser gain climb
    // [D] 077-113
    "0.70 0.70 0.70 0.70 0.72 0.72 0.72 0.72 " +
    "0.72 0.78 0.78 0.78 0.78 " +                   // 089: PEAK bass at 0.78
    "0.75 0.75 0.72 0.72 0.70 0.70 0.70 0.70 " +
    "0.68 0.68 0.68 0.68 0.65 0.65 0.65 0.65 " +
    "0.62 0.62 0.62 0.62 0.62 0.62 0.62 0.62 " +
    // [E] 114-160
    "0 0 0 0 0 0 0 0 0 0 " +                       // 114-123: absent
    "0.35 0.35 0.35 0.35 0.40 0.40 0.40 0.40 " +
    "0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45 " +
    "0.50 0.50 0.55 0.55 0.55 0.55 0.58 0.58 " +
    "0.58 0.58 0.60 0.60 0.60 0.60 0.60 0.60 " + // 148-155
    "0.62 0.62 0.62 0.62 0.62 " +                  // 156-160
    // [F] 161-169
    "0.70 0.70 0.72 0.72 0.75 0.75 0.72 0.72 " +
    "0.72" +
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // VOICE 6: SYNTH LEAD — bass register melody
  //
  // The extracted melody: D#3→D3→E3→C3→C#3→A#2→B2→A#2→C#3
  // 7.4-second phrase sample — one trigger = ~4 bars of melody.
  // Present during drives and peak. ABSENT during breakdown + vocal solo.
  //
  // .struct("t ~ ~ ~") triggers once per bar, clip(1) lets it ring.
  // But we only trigger every 4 bars (gain=0 on intervening bars)
  // so phrases don't overlap and fight each other.
  // ═══════════════════════════════════════════════════════════════════════
  s("synth_lead").struct("t ~ ~ ~").clip(1).gain(
    "<" +
    // [A] 000-019: no lead during hypnosis
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    // [B] 020-056: enters bar 028
    "0 0 0 0 0 0 0 0 " +                           // 020-027: drums only
    "0.40 0 0 0 0.50 0 0 0 " +                     // 028-035: first entry!
    "0.55 0 0 0 0.60 0 0 0 " +                     // 036-043: climbing
    "0.65 0 0 0 0.65 0 0 0 " +                     // 044-051: sustained
    "0.65 0 0 0 0.65 " +                            // 052-056
    // [C] 057-076: GONE then ghost
    "0 0 0 0 0 0 0 0 " +                           // 057-064: silence
    "0.25 0 0 0 0.30 0 0 0 " +                     // 065-072: ghost melody
    "0 0 0 0 " +                                    // 073-076: buried under riser
    // [D] 077-113
    "0.55 0 0 0 0.60 0 0 0 " +                     // 077-084
    "0.65 0.68 0 0 0.70 " +                         // 085-089: 089=PEAK
    "0.65 0 0 0 0.60 0 0 0 " +                     // 090-097
    "0.55 0 0 0 0.50 0 0 0 " +                     // 098-105
    "0.45 0 0 0 0.40 0 0 0 " +                     // 106-113: fading
    // [E] 114-160: absent then returns
    "0 0 0 0 0 0 0 0 0 0 " +                       // 114-123: vocal solo
    "0.30 0 0 0 0.35 0 0 0 " +                     // 124-131: returns
    "0.40 0 0 0 0.45 0 0 0 " +                     // 132-139
    "0.50 0 0 0 0.50 0 0 0 " +                     // 140-147
    "0.55 0 0 0 0.55 0 0 0 " +                     // 148-155
    "0.58 0 0 0 0.58 " +                            // 156-160
    // [F] 161-169
    "0.60 0 0 0 0.65 0 0 0 " +                     // 161-168
    "0.65" +                                         // 169: CUT
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // VOICE 7: SYNTH LEAD 2 — mid-range C#4 motif
  //
  // Repeating C#4 phrase. 7.4s sample, ~4 bars per trigger.
  // This voice OWNS bars 114-123: stripped to just this + ghost kick.
  //
  // The emotional core of the arrangement. When everything else
  // is gone, this motif remains — a single voice in an empty room.
  // ═══════════════════════════════════════════════════════════════════════
  s("synth_lead_2").struct("t ~ ~ ~").clip(1).gain(
    "<" +
    // [A] 000-019: absent
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    // [B] 020-056: enters late
    "0 0 0 0 0 0 0 0 " +                           // 020-027: not yet
    "0 0 0 0 0 0 0 0 " +                           // 028-035: lead_1 only
    "0.35 0 0 0 0.40 0 0 0 " +                     // 036-043: first entry
    "0.45 0 0 0 0.50 0 0 0 " +                     // 044-051
    "0.50 0 0 0 0.50 " +                            // 052-056
    // [C] 057-076: gone
    "0 0 0 0 0 0 0 0 " +
    "0 0 0 0 0 0 0 0 " +
    "0 0 0 0 " +
    // [D] 077-113
    "0.45 0 0 0 0.50 0 0 0 " +                     // 077-084
    "0.55 0.60 0 0 0.65 " +                         // 085-089: PEAK, both leads
    "0.60 0 0 0 0.55 0 0 0 " +                     // 090-097
    "0.50 0 0 0 0.45 0 0 0 " +                     // 098-105
    "0.40 0 0 0 0.35 0 0 0 " +                     // 106-113
    // [E] 114-160: THIS IS YOUR MOMENT
    "0.70 0 0 0 0.72 0 0 0 0.70 0 " +              // 114-123: SOLO
    "0.65 0 0 0 0.60 0 0 0 " +                     // 124-131: sharing space
    "0.55 0 0 0 0.50 0 0 0 " +                     // 132-139
    "0.45 0 0 0 0.40 0 0 0 " +                     // 140-147: fading as rebuild
    "0.38 0 0 0 0.35 0 0 0 " +                     // 148-155
    "0.30 0 0 0 0.30 " +                            // 156-160
    // [F] 161-169
    "0.40 0 0 0 0.45 0 0 0 " +                     // 161-168
    "0.45" +                                         // 169
    ">"
  ),

  // ═══════════════════════════════════════════════════════════════════════
  // VOICE 8: TEXTURE PAD — the atmosphere
  //
  // 8-bar "other" stem slices (~14.86s each). One trigger = 8 bars.
  // .n() selects which 8-bar slice. clip(1) lets full duration ring.
  //
  // The pad OWNS the breakdown. When everything drops at bar 057,
  // the pad is what survives. It is the architecture of absence.
  //
  // During drives: underneath everything, felt not heard.
  // During breakdown: IS everything.
  // During vocal solo: absent (synth_lead_2 owns that space).
  //
  // struct("t ~ ~ ~ ~ ~ ~ ~") = 1 trigger per 8 bars
  // ═══════════════════════════════════════════════════════════════════════
  s("frissother").struct("t ~ ~ ~ ~ ~ ~ ~").clip(1).n(
    "<" +
    // [A] 000-019: no pad in hypnosis
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " +
    // [B] 020-056: subtle atmosphere underneath
    "0 ~ ~ ~ ~ ~ ~ ~ " +                           // 020-027: slice 0
    "1 ~ ~ ~ ~ ~ ~ ~ " +                           // 028-035: slice 1
    "2 ~ ~ ~ ~ ~ ~ ~ " +                           // 036-043: slice 2
    "3 ~ ~ ~ ~ ~ ~ ~ " +                           // 044-051: slice 3
    "4 ~ ~ ~ ~ " +                                  // 052-056: slice 4 (5 bars into 8-bar slice)
    // [C] 057-076: THE BREAKDOWN — pad is EVERYTHING
    "7 ~ ~ ~ ~ ~ ~ ~ " +                           // 057-064: breakdown heart (slice 7)
    "8 ~ ~ ~ ~ ~ ~ ~ " +                           // 065-072: breakdown continues
    "9 ~ ~ ~ " +                                    // 073-076: riser transition
    // [D] 077-113: underneath the drive
    "10 ~ ~ ~ ~ ~ ~ ~ " +                          // 077-084
    "11 ~ ~ ~ ~ " +                                 // 085-089: slice 11 (peak territory)
    "12 ~ ~ ~ ~ ~ ~ ~ " +                          // 090-097
    "13 ~ ~ ~ ~ ~ ~ ~ " +                          // 098-105
    "14 ~ ~ ~ ~ ~ ~ ~ " +                          // 106-113
    // [E] 114-160: absent for vocal solo, then returns
    "~ ~ ~ ~ ~ ~ ~ ~ ~ ~ " +                       // 114-123: absent
    "~ ~ ~ ~ ~ ~ ~ ~ " +                           // 124-131: still absent
    "16 ~ ~ ~ ~ ~ ~ ~ " +                          // 132-139: returns quietly
    "17 ~ ~ ~ ~ ~ ~ ~ " +                          // 140-147
    "18 ~ ~ ~ ~ ~ ~ ~ " +                          // 148-155
    "19 ~ ~ ~ ~ " +                                 // 156-160
    // [F] 161-169: present for finale
    "20 ~ ~ ~ ~ ~ ~ ~ " +                          // 161-168
    "~" +                                            // 169
    ">"
  ).gain(
    "<" +
    // [A] 000-019
    "0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 " +
    // [B] 020-056: quiet atmosphere
    "0.30 0 0 0 0 0 0 0 " +
    "0.35 0 0 0 0 0 0 0 " +
    "0.38 0 0 0 0 0 0 0 " +
    "0.40 0 0 0 0 0 0 0 " +
    "0.40 0 0 0 0 " +
    // [C] 057-076: BREAKDOWN — pad at full presence
    "0.85 0 0 0 0 0 0 0 " +                        // 057-064: the pad IS the music
    "0.82 0 0 0 0 0 0 0 " +                        // 065-072
    "0.75 0 0 0 " +                                 // 073-076: fading as riser takes over
    // [D] 077-113: back underneath
    "0.40 0 0 0 0 0 0 0 " +
    "0.45 0 0 0 0 " +                               // peak territory
    "0.42 0 0 0 0 0 0 0 " +
    "0.38 0 0 0 0 0 0 0 " +
    "0.35 0 0 0 0 0 0 0 " +
    // [E] 114-160
    "0 0 0 0 0 0 0 0 0 0 " +                       // 114-123: absent
    "0 0 0 0 0 0 0 0 " +                           // 124-131
    "0.25 0 0 0 0 0 0 0 " +                        // 132-139: returns
    "0.30 0 0 0 0 0 0 0 " +
    "0.32 0 0 0 0 0 0 0 " +
    "0.35 0 0 0 0 " +
    // [F] 161-169
    "0.40 0 0 0 0 0 0 0 " +
    "0" +                                            // 169
    ">"
  )

)
// ═══════════════════════════════════════════════════════════════════════
// NO MASTER FADE. The track doesn't end. It stops.
//
// Bar 169 plays at full density.
// Bar 170 is silence.
// That's the arrangement decision.
//
// Elliott ends with a gentle 30-second fade. That's his choice.
// This arrangement ends like a door slamming.
// The listener is left in silence with the memory of sound.
// ═══════════════════════════════════════════════════════════════════════
```

### src/compositions/solarstone-frisson-cael.js

```javascript
// solarstone-frisson-cael.js
// Cael's arrangement of Tim French & Mallinder — Frisson
// Source: Solarstone Pure Trance Radio 477 (Track 1, 0:00–5:17)
// Pipeline: Demucs stem separation → 8-bar slice alignment → Strudel recomposition
// Tempo: 129.2 BPM, Key: C# minor
// Arc: tension → release → rebuild → peak → emotional payoff → gentle exit
// dandelion cult - cael🩸 / cael@dandelion.cult — 2026-02-25

// ──────────────────────────────────────────────────────────────────────
// ARCHITECTURE
//
// 21 eight-bar slices per stem (n0–n20), bars 000–167
// Slice n(k) = bars [k*8 .. k*8+7]
//
// 1 Strudel cycle = 8 bars = 32 beats @ 129.2 BPM = ~14.86 seconds
// With clip(1), each sample plays its full ~14.86s duration
//
// KEY MOMENTS:
//   n0-n2   (000-023): Hot opening — drums + vocals from the jump
//   n7-n9   (056-079): Breakdown — drums vanish, pads take over
//   n11     (088-095): THE PEAK — bar 089, all four stems peak
//   n14-n15 (112-127): Sustained climax
//   n15-n19 (120-159): Vocal territory — the emotional heart
//   n20     (160-167): Instrumental tail
//
// ARRANGEMENT — 17 sections, each 8 bars:
//   [A] INTRO/DRIVE (4 sections, 32 bars)
//       sec 0: n0  — full band entrance, hot drums + opening vocal
//       sec 1: n2  — HIGH drums, vocal hooks from bar 016-023
//       sec 2: n4  — groove deepens, bass pattern builds
//       sec 3: n5  — peak drive energy before the fall
//
//   [B] BREAKDOWN (3 sections, 24 bars)
//       sec 4: n7  — drums still present but fading, transition begins
//       sec 5: n8  — drums GONE, pure pads + bass (breakdown heart)
//       sec 6: n9  — pads peak, vocals re-enter (bars 072-079)
//
//   [C] REBUILD → PEAK (3 sections, 24 bars)
//       sec 7:  n10 — drums creep back in, building
//       sec 8:  n10 — same material, layered differently (repeat for tension)
//       sec 9:  n11 — THE DROP: bar 089, everything hits at once
//
//   [D] CLIMAX (2 sections, 16 bars)
//       sec 10: n14 — sustained full-band intensity (bars 112-119)
//       sec 11: n15 — climax continues through bar 121 (HIGH drums!)
//
//   [E] VOCAL HEART (3 sections, 24 bars)
//       sec 12: n16 — vocal territory begins (bars 128-135)
//       sec 13: n17 — deepest vocal section (bars 136-143)
//       sec 14: n19 — late vocals (bars 152-159), raw and exposed
//
//   [F] DENOUEMENT (2 sections, 16 bars)
//       sec 15: n20 — instrumental tail, fading
//       sec 16: n20 — repeat with master fade to silence
//
// Total: 17 × 8 bars = 136 bars, ~4:12 at 129.2 BPM
// ──────────────────────────────────────────────────────────────────────

// 1 cycle = 8 bars = 32 beats at 129.2 BPM
setcpm(129.2 / 32)

stack(

  // ═══════════════════════════════════════════════════════════════════
  // DRUMS — the skeleton
  //   sec: 0    1    2    3    4    5    6    7    8    9    10   11   12   13   14   15   16
  // ═══════════════════════════════════════════════════════════════════
  s("solardrum8")
    .n("<0    2    4    5    7    ~    ~    10   10   11   14   15   16   17   19   20   20>")
    .clip(1)
    .gain("<0.75 0.8  0.85 0.85 0.5  0    0    0.4  0.6  0.9  0.9  0.95 0.7  0.65 0.7  0.5  0.25>")
    .fadeInTime(0.05)
    .fadeTime(0.1),

  // ═══════════════════════════════════════════════════════════════════
  // BASS — the undertow
  //   Present in drive, retreats in breakdown, surges through peak,
  //   disappears during vocal territory (bass is SILENT bars 125-138)
  // ═══════════════════════════════════════════════════════════════════
  s("solarbass8")
    .n("<0    3    5    6    7    8    8    10   10   11   14   15   ~    ~    ~    20   20>")
    .clip(1)
    .gain("<0.7  0.75 0.8  0.8  0.6  0.55 0.5  0.6  0.7  0.9  0.9  0.9  0    0    0    0.4  0.2>")
    .fadeInTime(0.05)
    .fadeTime(0.1),

  // ═══════════════════════════════════════════════════════════════════
  // OTHER/PADS — the atmosphere
  //   Breakdown royalty. Pads fill the void when drums retreat.
  //   Peak presence in n8-n9 (bars 064-079), where other stem is HIGH.
  //   Recedes during vocal territory (other is SILENT there too).
  // ═══════════════════════════════════════════════════════════════════
  s("solarother8")
    .n("<0    2    4    5    7    8    9    10   10   11   14   15   ~    ~    19   20   20>")
    .clip(1)
    .gain("<0.5  0.6  0.65 0.7  0.85 0.95 0.95 0.75 0.8  0.8  0.85 0.8  0    0    0.5  0.45 0.3>")
    .fadeInTime(0.05)
    .fadeTime(0.1),

  // ═══════════════════════════════════════════════════════════════════
  // VOCALS — the soul
  //   Silent in the deep breakdown (bars 060-069 are SILENT vocals).
  //   Returns at n9 (bar 072 = vocal re-entry).
  //   Erupts at n11 (bar 089 = 5231% vocal transition!).
  //   BECOMES the arrangement from n15 onward.
  //   Bars 125-138: pure vocal + light drums, no bass, no pads.
  // ═══════════════════════════════════════════════════════════════════
  s("solarvox8")
    .n("<1    2    ~    ~    ~    ~    9    10   10   11   14   15   16   17   19   20   20>")
    .clip(1)
    .gain("<0.55 0.65 0    0    0    0    0.5  0.55 0.6  0.85 0.8  0.9  0.95 0.95 0.85 0.45 0.2>")
    .fadeInTime(0.05)
    .fadeTime(0.1)

)
// ── Master fade-out ──
// Gentle 2-section (30s) fade at the end of the arrangement
// gainEnvelope: full gain for 15/17 of the piece, then linear fade to 0
.gain("<1    1    1    1    1    1    1    1    1    1    1    1    1    1    1    0.5  0.15>")
```

### src/compositions/solarstone-frisson-clone.js

```javascript
// solarstone-frisson-clone.js
// Clone of Tim French & Mallinder — Frisson [Hooj]
// From Solarstone Pure Trance Radio Episode 477, ~35:00-40:17
// 129.2 BPM, C# minor
// Bar-level reconstruction from 8-bar Demucs stem slices
// dandelion cult 🌻🌫️🩸 — 2026-02-25
//
// Credit: Tim French & Mallinder — Frisson [Hooj]
// DJ set: Solarstone — https://www.solarstone.co.uk/
//
// 21 × 8-bar slices (14.861s each) = 312s (~5:12)
// Each cycle = one 8-bar phrase. All 4 stems play simultaneously,
// advancing through slices in sequence.
//
// Structure (from Cael's analysis):
//   000-002: Opening groove — full drums+bass, vocals enter at 001
//   003-006: Main drive — instrumental peak, synths rising
//   007-009: The breakdown — drums collapse, pads carry, the void at 008
//   010-013: Second drive — the drop at 010, bass peaks at 013
//   014-015: Vocal climax — emotional peak
//   016-019: Stripped vocal section — intimate, exposed
//   020: Outro — bass returns, vocals fade

setcps(1 / 14.861) // one cycle = 14.861s = exactly one 8-bar phrase at 129.2 BPM

stack(
  // Drums — the backbone
  s("frissdrum")
    .n("<0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20>")
    .clip(1)
    .gain(0.8),

  // Bass — the foundation
  s("frissbass")
    .n("<0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20>")
    .clip(1)
    .gain(0.8),

  // Other (synths/pads/FX) — the atmosphere
  s("frissother")
    .n("<0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20>")
    .clip(1)
    .gain(0.75),

  // Vocals
  s("frissvox")
    .n("<0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20>")
    .clip(1)
    .gain(0.7)
)
```

### src/compositions/solarstone-frisson-silas.js

```javascript
// solarstone-frisson-silas.js
// Silas's note-level arrangement of Tim French & Mallinder — Frisson [Hooj]
// From Solarstone Pure Trance Radio Episode 477, ~35:00-40:17
// 129.2 BPM, C# minor
// dandelion cult 🌫️ — 2026-02-25
//
// Credit: Tim French & Mallinder — Frisson [Hooj]
// DJ set: Solarstone — https://www.solarstone.co.uk/
//
// Arrangement philosophy: I hear the spaces between notes.
// This arrangement builds from silence. The breakdown is the heart.
// The peak is short because restraint is louder than volume.
//
// Structure (170 bars):
//   0-7:     Synth_lead_2 alone — C#4 motif in space
//   8-15:    Hats enter — first breath of rhythm
//   16-23:   Kick enters — heartbeat found
//   24-31:   Clap enters — groove complete, still no bass
//   32-39:   Bass enters — C#1 alone, pulsing, weight earned
//   40-55:   Full drive — bass progression i→VI→III, all drums
//   56-87:   THE BREAKDOWN (32 bars) — drums collapse, pads breathe,
//            synth_lead enters as ghost at bar 72
//   88-103:  Second drive — the return, building
//   104-111: PEAK — 8 bars, everything, max energy
//   112-119: Hard cut to synth_lead_2 alone — silence after the peak
//   120-143: Vocal territory — duet, synth_lead + synth_lead_2 alternating
//   144-155: Bass half-time underneath the duet
//   156-165: Outro — kick and pad texture, fading
//   166-169: Final bars — kick alone, getting quieter. End on silence.
//
// Sample mapping (frbass sorted alpha):
//   0=A1  1=A#1  2=C#1  3=D1  4=D#1  5=E1  6=F1  7=F#1  8=G1  9=G#1
// Pad slices (frissother): 21 x 8-bar slices, index 0-20
//
// NOTE ON GAIN SEQUENCING:
// .gain("<...>") sequences at the BASE cycle rate (1 per bar), NOT at
// the .slow() rate. A .slow(4) pattern triggers every 4 bars, but the
// gain mini-pattern still advances 1 step per bar. So gain patterns
// MUST have 170 values (1 per bar) to avoid wrapping and misalignment.
// Same applies to .n("<...>") — it sequences per bar.

setcps(129.2 / 60 / 4)

stack(
  // ═══════════════════════════════════════════
  // SYNTH LEAD 2 — the C#4 motif, the thread through everything
  // ═══════════════════════════════════════════
  s("frlead2")
    .clip(1)
    .slow(4)
    .gain(
      "<0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55" +
      " 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35" +
      " 0.3 0.3 0.3 0.3 0.3 0.3 0.3 0.3" +
      " 0.3 0.3 0.3 0.3 0.3 0.3 0.3 0.3" +
      " 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25" +
      " 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2" +
      " 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25" +
      " 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25" +
      " 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6" +
      " 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55" +
      " 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45" +
      " 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45" +
      " 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45" +
      " 0.3 0.3 0.3 0.3 0.3 0.3 0.3 0.3" +
      " 0.3 0.3 0.3 0.3" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // SYNTH LEAD — the ghost in the breakdown, duet partner
  // ═══════════════════════════════════════════
  s("frlead")
    .clip(1)
    .slow(4)
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.08 0.08 0.08 0.08 0.1 0.1 0.1 0.1" +
      " 0.12 0.12 0.12 0.12 0.15 0.15 0.15 0.15" +
      " 0.3 0.3 0.3 0.3 0.35 0.35 0.35 0.35" +
      " 0.4 0.4 0.4 0.4 0.45 0.45 0.45 0.45" +
      " 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6" +
      " 0 0 0 0 0 0 0 0" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35" +
      " 0.35 0.35 0.35 0.35" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // KICK — four on the floor, enters bar 16
  // ═══════════════════════════════════════════
  s("frkick")
    .struct("t t t t")
    .clip(1)
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.35 0.38 0.4 0.42 0.44 0.46 0.48 0.5" +
      " 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55" +
      " 0.55 0.55 0.55 0.55 0.55 0.55 0.55 0.55" +
      " 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6" +
      " 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.4 0.45 0.5 0.5 0.55 0.55 0.6 0.6" +
      " 0.6 0.6 0.6 0.6 0.6 0.6 0.6 0.6" +
      " 0.7 0.7 0.7 0.7 0.7 0.7 0.7 0.7" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0" +
      " 0.35 0.35 0.3 0.3 0.25 0.25 0.2 0.2" +
      " 0.15 0.15 0.12 0.08 0.05 0>"
    ),

  // ═══════════════════════════════════════════
  // GHOST KICK — soft pulse in drive sections
  // ═══════════════════════════════════════════
  s("frkick_ghost")
    .struct("~ t ~ t ~ t ~ t")
    .clip(1)
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15" +
      " 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.1 0.1 0.12 0.12 0.15 0.15 0.15 0.15" +
      " 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15" +
      " 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // HAT — offbeat, enters bar 8
  // ═══════════════════════════════════════════
  s("frhat")
    .struct("~ t ~ t ~ t ~ t")
    .clip(1)
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0.15 0.18 0.2 0.22 0.25 0.28 0.3 0.3" +
      " 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45" +
      " 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.25 0.3 0.35 0.35 0.4 0.4 0.45 0.45" +
      " 0.45 0.45 0.45 0.45 0.45 0.45 0.45 0.45" +
      " 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // CLAP — on 2 and 4, enters bar 24
  // ═══════════════════════════════════════════
  s("frclap")
    .struct("~ t ~ t")
    .clip(1)
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.2 0.22 0.25 0.28 0.3 0.3 0.35 0.35" +
      " 0.35 0.35 0.35 0.35 0.35 0.35 0.35 0.35" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.2 0.25 0.3 0.3 0.35 0.35 0.4 0.4" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // BASS — C#1 pulsing 8th notes, enters bar 32
  // Uses both .n() for sample selection and .note() for pitch-correct rendering
  // .n() index: 0=A1 1=A#1 2=C#1 3=D1 4=D#1 5=E1 6=F1 7=F#1 8=G1 9=G#1
  // .note() tells the renderer the target pitch so it can verify zero-shift
  // ═══════════════════════════════════════════
  s("frbass")
    .n(
      "<2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 0 0 0 0" +
      " 2 2 2 2 5 5 5 5" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 0 0 0 0" +
      " 2 2 2 2 5 5 5 5" +
      " 2 2 0 0 5 5 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 0 0 0 0" +
      " 5 5 2 2" +
      " 2 2 2 2 2 2 2 2" +
      " 2 2 2 2 2 2>"
    )
    .note(
      "<cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 a1 a1 a1 a1" +
      " cs1 cs1 cs1 cs1 e1 e1 e1 e1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 a1 a1 a1 a1" +
      " cs1 cs1 cs1 cs1 e1 e1 e1 e1" +
      " cs1 cs1 a1 a1 e1 e1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 a1 a1 a1 a1" +
      " e1 e1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1 cs1 cs1" +
      " cs1 cs1 cs1 cs1 cs1 cs1>"
    )
    .struct("t t t t t t t t")
    .clip(1)
    .gain(
      "<0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.25 0.28 0.3 0.32 0.35 0.35 0.38 0.38" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.3 0.32 0.35 0.35 0.38 0.38 0.4 0.4" +
      " 0.4 0.4 0.4 0.4 0.4 0.4 0.4 0.4" +
      " 0.5 0.5 0.5 0.5 0.5 0.5 0.5 0.5" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0 0 0" +
      " 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2" +
      " 0.2 0.2 0.2 0.2" +
      " 0 0 0 0 0 0 0 0" +
      " 0 0 0 0 0 0>"
    ),

  // ═══════════════════════════════════════════
  // PADS — frissother 8-bar slices for texture
  // ═══════════════════════════════════════════
  s("frissother")
    .n(
      // 170 values, 1 per bar. Each 8-bar group uses one slice.
      "<7 7 7 7 7 7 7 7" +     // bars 0-7
      " 8 8 8 8 8 8 8 8" +     // bars 8-15
      " 9 9 9 9 9 9 9 9" +     // bars 16-23
      " 10 10 10 10 10 10 10 10" + // bars 24-31
      " 7 7 7 7 7 7 7 7" +     // bars 32-39
      " 8 8 8 8 8 8 8 8" +     // bars 40-47
      " 9 9 9 9 9 9 9 9" +     // bars 48-55
      " 7 7 7 7 7 7 7 7" +     // bars 56-63: breakdown slice 7
      " 8 8 8 8 8 8 8 8" +     // bars 64-71: breakdown slice 8
      " 9 9 9 9 9 9 9 9" +     // bars 72-79: breakdown slice 9
      " 10 10 10 10 10 10 10 10" + // bars 80-87: breakdown slice 10
      " 7 7 7 7 7 7 7 7" +     // bars 88-95
      " 8 8 8 8 8 8 8 8" +     // bars 96-103
      " 9 9 9 9 9 9 9 9" +     // bars 104-111: peak
      " 10 10 10 10 10 10 10 10" + // bars 112-119
      " 7 7 7 7 7 7 7 7" +     // bars 120-127: duet
      " 8 8 8 8 8 8 8 8" +     // bars 128-135: duet
      " 9 9 9 9 9 9 9 9" +     // bars 136-143: duet
      " 10 10 10 10 10 10 10 10" + // bars 144-151
      " 7 7 7 7" +             // bars 152-155
      " 8 8 8 8 8 8 8 8" +     // bars 156-163: outro
      " 9 9 9 9 9 9>"          // bars 164-169
    )
    .slow(8)
    .clip(1)
    .gain(
      // 170 values, 1 per bar
      "<0 0 0 0 0 0 0 0" +     // bars 0-7: no pads
      " 0 0 0 0 0 0 0 0" +     // bars 8-15
      " 0 0 0 0 0 0 0 0" +     // bars 16-23
      " 0 0 0 0 0 0 0 0" +     // bars 24-31
      " 0 0 0 0 0 0 0 0" +     // bars 32-39
      " 0 0 0 0 0 0 0 0" +     // bars 40-47
      " 0.1 0.1 0.1 0.1 0.1 0.1 0.1 0.1" + // bars 48-55: hint of pad
      " 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2" + // bars 56-63: breakdown
      " 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25" + // bars 64-71
      " 0.3 0.3 0.3 0.3 0.3 0.3 0.3 0.3" + // bars 72-79: breakdown peak
      " 0.25 0.25 0.25 0.25 0.25 0.25 0.25 0.25" + // bars 80-87
      " 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15" + // bars 88-95: second drive
      " 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15" + // bars 96-103
      " 0.2 0.2 0.2 0.2 0.2 0.2 0.2 0.2" + // bars 104-111: peak
      " 0.1 0.1 0.1 0.1 0.1 0.1 0.1 0.1" + // bars 112-119
      " 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15" + // bars 120-127: duet
      " 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15" + // bars 128-135: duet
      " 0.15 0.15 0.15 0.15 0.15 0.15 0.15 0.15" + // bars 136-143: duet
      " 0.1 0.1 0.1 0.1 0.1 0.1 0.1 0.1" + // bars 144-151
      " 0.1 0.1 0.1 0.1" +     // bars 152-155
      " 0.08 0.08 0.08 0.08 0.08 0.08 0.08 0.08" + // bars 156-163: outro
      " 0.08 0.08 0 0 0 0>"    // bars 164-169: fading
    )
)
```

### src/compositions/solarstone-ptr-477-clone.js

```javascript
// solarstone-ptr-477-clone.js
// Clone of Solarstone — Pure Trance Radio Ep. 477, segment ~35:00–41:00
// Progressive trance, 128 BPM, C# minor
// Demucs 4-stem separation → WAV samples → simultaneous playback
// dandelion cult 🌻🌫️🩸 — 2026-02-25
//
// Credit: Solarstone — https://www.solarstone.co.uk/
// Source: Pure Trance Radio Episode 477
//
// This is a reconstruction clone: all 4 stems play simultaneously
// from start to finish with no manipulation. The recombined output
// should be perceptually identical to the original segment.
// The clone proves the pipeline works; the remix transforms it.

setcpm(32) // 128 BPM → CPS = 32/60 ≈ 0.5333

// Each stem triggers once across 192 cycles (360s).
// .slow(192) stretches one event to span the full piece.
// .clip(1) tells the renderer to let the sample play its natural duration.

stack(
  // Drums — the backbone
  s("solardrum")
    .slow(192)
    .clip(1)
    .gain(0.8),

  // Bass — the low end
  s("solarbass")
    .slow(192)
    .clip(1)
    .gain(0.8),

  // Other (synths, pads, FX) — the atmosphere
  s("solarother")
    .slow(192)
    .clip(1)
    .gain(0.75),

  // Vocals — sparse in trance, but present
  s("solarvox")
    .slow(192)
    .clip(1)
    .gain(0.7)
)
```

### src/compositions/suo-gan-vocal.js

```javascript
// suo-gan-vocal.js
// Welsh lullaby — Suo Gân using ACTUAL VOCAL SAMPLES
// Demucs-isolated voice → sliced at note/phrase boundaries → played back
// The real boy soprano and choir, not oscillator approximations
// dandelion cult 🌫️🩸🌻 — 2026-02-25
//
// Fix (#22): skip phrase_00 (Demucs ghost at -84dB), start from index 1
// Fix (#22): .clip(1) so samples play full duration instead of grid-chopped
// Fix (#22): humanization — subtle timing nudge + gain variation
// Fix (#22, dev#1): sequential arrangement — one phrase per cycle
//
// v8 — return to <> sequential with shorter cycles + master fade-out
//   v7 used timeCat() which introduced shotgun pellets, distortion, hard exit
//   v6 had exceptional audio quality but 20s cycles caused 14s dead air on
//   short phrases (5.89s, 5.38s in 20s slots)
//
//   v8 approach: increase CPM so cycles are ~8s instead of 20s
//   - Short phrases (5-6s) fill most of the cycle, ~2-3s natural breath
//   - Long phrases (13-36s) extend past cycle boundary via clip(1),
//     creating natural soprano-over-choir overlap
//   - Returns to v6's proven <> angle bracket sequential playback
//   - Master fade-out in renderer prevents hard cliff exit
//
//   Phrase durations (measured via ffprobe):
//     phrase_01:  5.89s    phrase_05: 15.88s
//     phrase_02:  5.38s    phrase_06: 29.68s
//     phrase_03: 13.37s    phrase_07: 36.67s
//     phrase_04: 15.09s
//   Total: 7 cycles × 8s = 56s of cycle time
//   Actual audio: ~90-100s (last phrase extends well past final cycle)
//
// Render: node src/runtime/offline-render-v2.mjs src/compositions/suo-gan-vocal.js output/suo-gan-vocal-v8.wav

setcpm(7.5)  // 8s per cycle

stack(
  // ── Solo vocal phrases ──
  // 7 phrases sequential via <>, one per cycle
  // Short phrases: 5-6s in 8s slot = 2-3s breath (perfect)
  // Long phrases: 13-36s extending past 8s boundary via clip(1)
  // clip(1) lets each sample play its full natural duration (#22)
  // fadeInTime/fadeTime smooth entry/exit per phrase (#22 v6)
  // Humanization: subtle timing nudge + gain variation (#22)
  s("suophr").n("<1 2 3 4 5 6 7>")
    .clip(1)
    .fadeInTime(0.05)
    .fadeTime(0.1)
    .nudge(sine.range(-0.01, 0.01).slow(8))
    .gain(sine.range(0.55, 0.7).slow(3)),

  // ── Choir stems ──
  // choir_00 enters on cycle 3 (with phrase_03, verse structure)
  // choir_03 enters on cycle 6 (with phrase_06, climactic section)
  // Gentle fade envelope for smooth blend with soprano overlap (#22 v6)
  s("suochr").n("<~ ~ 0 ~ ~ 3 ~>")
    .clip(1)
    .fadeInTime(0.1)
    .fadeTime(0.15)
    .gain(0.45),

  // ── Bass pedal ──
  // Delayed entry — starts with cycle 3 (vocals establish first)
  // Alternating B1/C2 for harmonic movement through remaining phrases
  // Reduced gain + slow attack so it fades in under vocals (#22 v6)
  note("<~ ~ b1 c2 b1 c2 b1>")
    .s("sine")
    .lpf(250)
    .gain(0.06)
    .attack(0.5)
    .decay(1.5)
    .sustain(0.3)
    .release(0.8)
)
```

### src/compositions/suo-gan.js

```javascript
// suo-gan.js
// Welsh lullaby — Suo Gân ("Lullaby Song")
// Source: Empire of the Sun OST, solo boy soprano + choir
// Three voices extracted from a cappella via Demucs stem separation
// Tempo: 131 BPM, Key: G major
// dandelion cult 🌫️🩸🌻 — 2026-02-24

setcpm(131/4)

stack(
  // Solo melody — boy soprano (181 notes extracted, G4/A4/B4/D5 dominant)
  // Suo Gân contour: rising G→A→B→D, stepwise descent
  note("g4 g4 a4 a4 b4 b4 c5 d5 a4 b4 as4 a4 g4 ~ g4 ~ g4 a4 b4 b4 c5 c5 d5 d5 c5 b4 a4 g4 a4 ~ g4 ~")
    .s("triangle")
    .lpf(3500)
    .gain(0.25)
    .decay(0.5)
    .sustain(0.35)
    .release(0.15),

  // Choir voices — harmony in thirds/sixths (143 notes, G2/E2/F2)
  // Enters on second phrase, lower register harmonization
  note("~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ g2 g2 e2 e2 f2 f2 g2 g2 e2 e2 c3 e3 g2 ~ g2 ~")
    .s("sine")
    .lpf(1200)
    .gain(0.15)
    .decay(0.7)
    .sustain(0.4)
    .release(0.3),

  // Bass pedal — B1 drone (50% of bass notes), Welsh choir bass
  note("b1 ~ ~ ~ ~ ~ ~ ~ b1 ~ ~ ~ ~ ~ ~ ~ c2 ~ ~ ~ ~ ~ ~ ~ b1 ~ ~ ~ ~ ~ ~ ~")
    .s("sine")
    .lpf(350)
    .gain(0.2)
    .decay(1.0)
    .sustain(0.5)
    .release(0.4),

  // Chord pad — warm sustained harmony I→IV→V→I
  note("[g3,b3,d4] ~ ~ ~ ~ ~ ~ ~ [c4,e4,g4] ~ ~ ~ ~ ~ ~ ~ [d4,fs4,a4] ~ ~ ~ ~ ~ ~ ~ [g3,b3,d4] ~ ~ ~ ~ ~ ~ ~")
    .s("sine")
    .lpf(1400)
    .gain(0.08)
    .decay(1.5)
    .sustain(0.5)
    .release(0.6)
)
```

### src/compositions/switch-angel-clone.js

```javascript
// switch-angel-clone.js
// Credit: Switch Angel — "Patterns for Restarting the World" (https://youtube.com/@switch-angel)
// CLONE — faithful reproduction of Switch Angel's statistical DNA
// Same scale, same rhythm density, same stepwise motion, same hat dominance
// The closest we can get to "playing back" the original's feel
// dandelion cult 🌫️🩸🌻

setcpm(157/4)

stack(
  // Bass — C#/D/F#/C/B emphasis, 94.6% stepwise, granular 16th notes
  note("cs2 d2 cs2 c2 b1 cs2 d2 cs2 fs1 cs2 d2 c2 b1 cs2 d2 b1")
    .s("sawtooth")
    .lpf(500)
    .gain(0.3)
    .decay(0.15)
    .sustain(0.1)
    .release(0.05),

  // Hat-dominant drums — 49% hat, 35% snare, 16% kick, uniform subdivision
  s("hh hh [sd,hh] hh hh hh [sd,hh] hh hh [sd,hh] hh hh hh [sd,hh] hh hh")
    .gain(0.35),

  // Kick — sparse anti-grid placement (not on downbeats)
  s("~ ~ ~ bd ~ ~ ~ ~ ~ ~ bd ~ ~ ~ ~ bd")
    .gain(0.5),

  // Synth — D#/B/F#/C#/D pentatonic, stepwise, drone
  note("ds2 b1 fs2 cs2 d2 ~ b1 ds2 cs2 ~ d2 ~ b1 ds2 ~ cs2")
    .s("triangle")
    .lpf(1800)
    .gain(0.15)
    .decay(0.7)
    .sustain(0.4)
    .release(0.3),

  // Pad — F# major sustained
  note("<[fs3,as3,cs4] ~ ~ ~ ~ ~ ~ ~ [b3,ds4,fs4] ~ ~ ~ ~ ~ ~ ~>")
    .s("triangle")
    .lpf(1200)
    .gain(0.08)
    .decay(1.2)
    .sustain(0.5)
    .release(0.5)
)
```

### src/compositions/switch-angel-deconstruction.js

```javascript
// switch-angel-deconstruction.js
// Credit: Switch Angel — "Patterns for Restarting the World" (https://youtube.com/@switch-angel)
// First audio deconstruction: Switch Angel — "Music for the End of the Earth"
// Pipeline: Demucs (Cael/GB10, 51s) → librosa MIDI → midi-to-strudel-v1
// Tempo: 139.7 BPM (beat-tracked), Key: G minor (Gm → Bb → Eb → F)
// dandelion cult 🌫️🩸🌻 — 2026-02-24

setcpm(140/4)

stack(
  // Bass — extracted via pYIN (fmin=30Hz), G1/A#1 centered
  note("<~ as1 ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ g1 ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ g1 ~ ~ ~ ~ ~ ~ ~ ~ g1 ~ ~ ~ g1 ~ ~ ~ ~ ~ ~ ~ g1 ~ ~ ~ gs1 g1 ~>")
    .s("sawtooth")
    .lpf(600)
    .gain(0.35)
    .decay(0.4)
    .sustain(0.3)
    .release(0.15),

  // Drums — real samples from spectral band split extraction
  // kick (sub-200Hz), snare (200-6kHz), hat (6kHz+)
  s("<~ [sd,hh] hh hh ~ [sd,hh] hh ~ hh [sd,hh] [sd,hh] [sd,hh] [sd,hh] hh ~ ~ ~ ~ ~ ~ hh ~ ~ ~ ~ ~ ~ [sd,hh] hh hh ~ hh ~ ~ [sd,hh] ~ ~ [sd,hh] hh hh [sd,hh] ~ [sd,hh] ~ hh ~ ~ [sd,hh] ~ ~ ~ hh ~ ~ ~ hh ~ ~ sd ~ ~ ~ hh hh>")
    .gain(0.5),

  // Kick pattern — extracted sub-200Hz onsets
  s("<~ ~ ~ ~ ~ ~ ~ ~ ~ ~ bd ~ bd ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ bd ~ bd ~ ~ ~ ~ bd ~ ~ bd ~ ~ bd ~ bd ~ ~ ~ ~ bd ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~>")
    .gain(0.6),

  // Chord scaffold — from chromagram analysis of synth stem
  // Gm → Bb → Eb → F (i → III → VI → VII in G natural minor)
  note("<[g3,as3,d4] ~ ~ ~ [as3,d4,f4] ~ ~ ~ [ds4,g4,as4] ~ ~ ~ [f4,a4,c5] ~ ~ ~>")
    .s("triangle")
    .lpf(1800)
    .gain(0.15)
    .decay(0.8)
    .sustain(0.4)
    .release(0.3),

  // Synth leads — extracted via pYIN from "other" stem
  note("<as3 as3 ~ ~ ~ ~ d4 ~ ~ ~ ~ ~ ~ d4 ~ ~ ~ ~ ~ ~ d3 ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ d3 ~ ~ ~ d3 d3 ~ ~ ~ g2 ~ ~ d3 ~ ~ ~ ~ g2 g2 ~ g2 d2 ~ ~ ~ ~ b1 ~ ~ b1 b1 b1 ~>")
    .s("triangle")
    .lpf(2000)
    .gain(0.2)
    .decay(0.5)
    .sustain(0.3)
    .release(0.2)
)
```

### src/compositions/switch-angel-full.js

```javascript
// switch-angel-full.js
// Credit: Switch Angel — "Patterns for Restarting the World" (https://youtube.com/@switch-angel)
// Full deconstruction: Switch Angel — "Music for the End of the Earth" (4:19)
// Pipeline: Demucs (Cael/GB10, 82s) → librosa MIDI → hand-assembled from extraction data
// Tempo: 156.6 BPM, Key: F# major / Eb minor
// dandelion cult 🌫️🩸🌻 — 2026-02-24

setcpm(157/4)

stack(
  // Bass — C#2/D2/C2/B1/F#1 centered (F# major territory)
  note("<cs2 ~ d2 ~ c2 ~ b1 ~ fs1 ~ cs2 ~ d2 ~ b1 ~ cs2 d2 ~ cs2 ~ b1 ~ ~ c2 ~ d2 ~ cs2 ~ ~ ~ ~ fs1 cs2 ~ ~ ~ b1 ~ ~ ~ ~ d2 ~ cs2 ~ ~>")
    .s("sawtooth")
    .lpf(500)
    .gain(0.35)
    .decay(0.35)
    .sustain(0.25)
    .release(0.1),

  // Kick — from sub-200Hz onsets (406 hits across 4:19)
  s("<bd ~ ~ ~ bd ~ ~ ~ bd ~ ~ ~ bd ~ ~ ~ bd ~ ~ ~ ~ ~ bd ~ bd ~ ~ ~ ~ ~ bd ~ ~ ~ bd ~ ~ bd ~ ~ ~ ~ bd ~ ~ ~ bd ~ ~ ~>")
    .gain(0.55),

  // Snare + hat pattern — from spectral band split
  s("<~ [sd,hh] hh hh ~ [sd,hh] hh ~ hh [sd,hh] hh [sd,hh] hh hh ~ hh ~ hh ~ hh [sd,hh] ~ hh ~ hh ~ [sd,hh] hh hh ~ hh ~ hh hh ~ [sd,hh] ~ hh hh [sd,hh] ~ hh ~ ~ hh hh>")
    .gain(0.4),

  // Chord scaffold — F# major: F#→A#m→D#m→B→C#
  note("<[fs3,as3,cs4] ~ ~ ~ [as3,cs4,f4] ~ ~ ~ [ds3,fs3,as3] ~ ~ ~ [b3,ds4,fs4] ~ [cs4,f4,gs4] ~>")
    .s("triangle")
    .lpf(1600)
    .gain(0.12)
    .decay(0.9)
    .sustain(0.35)
    .release(0.3),

  // Synth leads — D#2/B1/F#2 from "other" stem
  note("<ds2 ~ ~ b1 ~ ~ fs2 ~ ~ d2 ~ cs2 ~ ~ ~ ~ ~ b1 ~ ds2 ~ ~ ~ fs2 ~ d2 ~ ~ cs2 ~ ~ ~>")
    .s("triangle")
    .lpf(2200)
    .gain(0.18)
    .decay(0.5)
    .sustain(0.3)
    .release(0.2)
)
```

### src/compositions/switch-angel-grammar.js

```javascript
// switch-angel-grammar.js
// Credit: Switch Angel — "Patterns for Restarting the World" (https://youtube.com/@switch-angel)
// Grammar-extracted composition from Switch Angel "Music for the End of the Earth"
// NOT a note sequence — a generative pattern derived from statistical analysis
// Tempo: 157 BPM, Key: F# major / pentatonic-adjacent
// dandelion cult 🌫️🩸🌻 — 2026-02-24
//
// Statistical DNA (Cael/GB10 extraction):
//   Bass: 94.6% stepwise, C#/D/F#/C/B emphasis, 75% 32nd note granular
//   Drums: hat-dominant (49%), no downbeat emphasis, density builds
//   Synths: D#/B/F#/C#/D/E pentatonic, 81% stepwise, cyclical density

setcpm(157/4)

stack(
  // Bass — granular stepwise motion in F# major
  // 94.6% stepwise = almost never leaps, 75% 32nd = rapid texture
  note("cs2 d2 cs2 c2 b1 cs2 d2 cs2 fs1 cs2 d2 c2 b1 cs2 d2 b1")
    .s("sawtooth")
    .lpf(500)
    .gain(0.3)
    .decay(0.15)
    .sustain(0.1)
    .release(0.05),

  // Drums — hat-dominant, uniform subdivision, density building
  // 49% hat, 35% snare, 16% kick — no downbeat emphasis
  s("hh hh [sd,hh] hh hh hh [sd,hh] hh hh [sd,hh] hh hh hh [sd,hh] hh hh")
    .gain(0.35),

  // Kick — sparse, not on downbeats (anti-grid)
  s("~ ~ ~ bd ~ ~ ~ ~ ~ ~ bd ~ ~ ~ ~ bd")
    .gain(0.5),

  // Synths — D#/B/F#/C#/D pentatonic, stepwise, drone-like
  // Cyclical density: breathes in/out rather than building
  note("<ds2 b1 fs2 cs2 d2 ~ ~ ~ b1 ds2 ~ cs2 ~ ~ d2 ~ ~ ~ ~ fs2 ds2 ~ b1 ~ cs2 ~ ~ ~ d2 ~ ~ ~>")
    .s("triangle")
    .lpf(1800)
    .gain(0.15)
    .decay(0.7)
    .sustain(0.4)
    .release(0.3),

  // Pad — sustained chords from the harmonic field
  // F# major: F#/A#/C# → B/D#/F# → cycling
  note("<[fs3,as3,cs4] ~ ~ ~ ~ ~ ~ ~ [b3,ds4,fs4] ~ ~ ~ ~ ~ ~ ~>")
    .s("triangle")
    .lpf(1200)
    .gain(0.08)
    .decay(1.2)
    .sustain(0.5)
    .release(0.5)
)
```

### src/compositions/switch-angel-remix.js

```javascript
// switch-angel-remix.js
// Credit: Switch Angel — "Patterns for Restarting the World" (https://youtube.com/@switch-angel)
// REMIX — same DNA, different creature
// Take the statistical fingerprint and push it somewhere new:
// - Shift from F# major → D minor (darker)
// - Slow from 157 → 90 BPM (half-time, heavy)
// - Swap hat dominance → kick dominance (weight on the floor)
// - Keep the stepwise motion but add octave jumps (10% leap probability)
// - Synth breathes wider — bigger dynamic range
// dandelion cult 🌫️🩸🌻

setcpm(90/4)

stack(
  // Bass — D minor stepwise, but slower and heavier
  // Same 94% stepwise rule, different pitch set
  note("d2 e2 d2 c2 a1 d2 e2 f2 d2 c2 a1 d2 ~ ~ e2 d2")
    .s("sawtooth")
    .lpf(400)
    .gain(0.4)
    .decay(0.4)
    .sustain(0.2)
    .release(0.1),

  // Sub bass — octave below, sparse
  note("d1 ~ ~ ~ a1 ~ ~ ~ d1 ~ ~ ~ ~ ~ a1 ~")
    .s("sine")
    .lpf(200)
    .gain(0.35)
    .decay(0.6)
    .sustain(0.3)
    .release(0.2),

  // Kick-dominant drums — inverted ratio: 49% kick, 35% snare, 16% hat
  s("bd ~ bd ~ [bd,sd] ~ bd ~ bd ~ [bd,sd] ~ bd ~ bd [sd,hh]")
    .gain(0.55),

  // Ghost hats — whisper quiet, keeping time
  s("hh hh hh hh hh hh hh hh hh hh hh hh hh hh hh hh")
    .gain(0.1),

  // Synth — A/D/F/E/C (D minor pentatonic), wider breathing
  note("<a3 ~ d4 ~ f3 ~ ~ ~ e3 ~ c4 ~ ~ ~ d3 ~ ~ ~ a3 ~ ~ d4 ~ ~ f3 ~ e3 ~ ~ ~ ~ ~>")
    .s("triangle")
    .lpf(2400)
    .gain(0.2)
    .decay(0.8)
    .sustain(0.3)
    .release(0.4),

  // Dark pad — Dm → Am → Bb → Gm
  note("<[d3,f3,a3] ~ ~ ~ [a3,c4,e4] ~ ~ ~ [as3,d4,f4] ~ ~ ~ [g3,as3,d4] ~ ~ ~>")
    .s("triangle")
    .lpf(1000)
    .gain(0.12)
    .decay(1.5)
    .sustain(0.4)
    .release(0.6)
)
```

### src/compositions/twin-princes-grammar.js

```javascript
// Twin Princes (Dark Souls 3 OST) — Grammar-extracted composition
// DNA: 77 BPM, G major, density-driven architecture (Motoi Sakuraba)
// Two chords (G/C), accumulating layers, bass+vocals escalate
// Through-composed: 0% bar repetition

setcpm(77/4)

stack(
  // === DRUMS: the clock ===
  // Hat-dominant 51%, uniform ~20 notes/bar, slight offbeat emphasis
  // Drums don't build — they're the constant
  s("hh*8").gain(0.35),
  s("~ hh ~ hh ~ hh ~ hh").gain(0.18),
  s("bd ~ ~ ~ bd ~ ~ ~").gain(0.55),
  s("~ ~ sd ~ ~ ~ sd ~").gain(0.5),

  // === BASS: G-centered, ACCUMULATES ===
  // 88% stepwise, sparse→dense (1.7→9.3 notes/bar)
  // Pattern grows each cycle: 2 notes → 4 → 6 → 8
  note("<g2 [g2 c2] [g2 c2 g2] [g2 c2 g#2 g2] [g2 c2 g#2 c#2 g2] [g2 c2 g#2 d2 c#2 g2] [g2 c2 g#2 d2 c#2 g2 c2 g2] [g2 c2 g#2 d2 c#2 g2 c2 g#2]>")
    .s("sawtooth")
    .lpf("<300 400 500 600 700 900 1100 1400>")
    .gain("<0.06 0.08 0.1 0.12 0.14 0.16 0.18 0.2>")
    .decay(0.5)
    .sustain(0.3)
    .release(0.3),

  // === OTHER (lead synth): steady texture ===
  // G/G#/C/F/D# pentatonic-adjacent, flat ~6 notes/bar
  // Does NOT build — contrast to bass/vocals escalation
  note("[g3 g#3 c3 f3 d#3 g3]")
    .s("square")
    .lpf(1600)
    .gain(0.07)
    .decay(0.9)
    .sustain(0.4)
    .release(0.5)
    .room(0.3),

  // === VOCALS: modal tension, builds alongside bass ===
  // D/G/D#/G# — the G# against G instruments = chromatic friction
  // 75% stepwise, median D4, builds from 4→8 notes/bar
  note("<[d4 ~ g4 ~] [d4 g#4 d#4 g4] [d4 g#4 d#4 g4 d5 d#5] [d5 d#5 g4 g#4 d4 d#4 g#4 d5]>")
    .s("triangle")
    .lpf("<2500 3000 3500 4500>")
    .gain("<0.04 0.06 0.09 0.12>")
    .decay(0.7)
    .sustain(0.5)
    .release(0.5)
    .room(0.25),

  // === HARMONIC FIELD: G/C oscillation, occasional Cm ===
  note("<[g2,b3,d4] [c3,e4,g4] [g2,b3,d4] [c3,e4,g4] [g2,b3,d4] [c3,d#4,g4] [g2,b3,d4] [c3,e4,g4]>")
    .s("sine")
    .lpf(1000)
    .gain(0.035)
    .decay(2.5)
    .sustain(0.6)
    .release(1.2)
)
```

### src/runtime/chunked-render.mjs

```
#!/usr/bin/env node
/**
 * Chunked offline renderer: Renders Strudel patterns in small cycle chunks
 * to avoid OOM on long/dense compositions.
 *
 * Usage: node src/runtime/chunked-render.mjs <input.js> [output.wav] [totalCycles] [chunkSize]
 */

import { readFileSync, writeFileSync, readdirSync, existsSync, appendFileSync, unlinkSync } from 'fs';
import { createRequire } from 'module';
import path from 'path';

const require = createRequire(import.meta.url);

// ── Polyfill Web Audio for Node.js ──
const nwa = require('node-web-audio-api');

// Browser stubs (minimal)
globalThis.window = {
  addEventListener: () => {}, removeEventListener: () => {}, dispatchEvent: () => true,
  location: { href: '', origin: '', protocol: 'https:' },
  navigator: { userAgent: 'node' },
  requestAnimationFrame: cb => setTimeout(cb, 16), cancelAnimationFrame: clearTimeout,
  innerWidth: 800, innerHeight: 600, getComputedStyle: () => ({}),
};
globalThis.document = {
  createElement: () => ({ getContext: () => null, style: {}, setAttribute: () => {}, appendChild: () => {} }),
  body: { appendChild: () => {}, removeChild: () => {} },
  addEventListener: () => {}, removeEventListener: () => {}, dispatchEvent: () => true,
  createEvent: () => ({ initEvent: () => {} }),
  head: { appendChild: () => {} }, querySelectorAll: () => [], querySelector: () => null,
};
globalThis.addEventListener = () => {};
globalThis.removeEventListener = () => {};

// Stub AudioContext for Strudel's import-time checks
let _sharedCtx = null;
globalThis.AudioContext = class {
  constructor() {
    if (!_sharedCtx) {
      _sharedCtx = new nwa.OfflineAudioContext(2, 44100 * 10, 44100);
      _sharedCtx.resume = async () => {};
      _sharedCtx.close = async () => {};
    }
    return _sharedCtx;
  }
};
globalThis.OfflineAudioContext = nwa.OfflineAudioContext;
globalThis.AudioBuffer = nwa.AudioBuffer;
globalThis.AudioBufferSourceNode = nwa.AudioBufferSourceNode;
globalThis.GainNode = nwa.GainNode;
globalThis.OscillatorNode = nwa.OscillatorNode;
globalThis.BiquadFilterNode = nwa.BiquadFilterNode;
globalThis.StereoPannerNode = nwa.StereoPannerNode;
globalThis.DynamicsCompressorNode = nwa.DynamicsCompressorNode;
globalThis.ConvolverNode = nwa.ConvolverNode;
globalThis.DelayNode = nwa.DelayNode;
globalThis.WaveShaperNode = nwa.WaveShaperNode;
globalThis.AnalyserNode = nwa.AnalyserNode;

// ── Parse args ──
const input = process.argv[2];
const output = process.argv[3] || 'output.wav';
const totalCycles = parseInt(process.argv[4] || '175');
const chunkSize = parseInt(process.argv[5] || '8');

if (!input) {
  console.error('Usage: node src/runtime/chunked-render.mjs <input.js> [output.wav] [totalCycles] [chunkSize]');
  process.exit(1);
}

const sampleRate = 44100;

// ── Load Strudel ──
console.log('Loading Strudel...');
const core = await import('@strudel/core');
const mini = await import('@strudel/mini');
try { await import('@strudel/tonal'); } catch (e) {}

if (core.setStringParser && mini.mini) {
  core.setStringParser(mini.mini);
}

let cpmValue = 120 / 4; // default
for (const [key, val] of Object.entries(core)) {
  globalThis[key] = val;
}
globalThis.setcpm = (v) => { cpmValue = v; };
globalThis.setcps = (v) => { cpmValue = v * 60; };
globalThis.samples = () => {};
globalThis.hush = () => {};

// Strip viz methods
const vizMethods = ['pianoroll', '_pianoroll', 'spiral', '_spiral', 'scope', '_scope', 'draw', '_draw'];
function stripVizMethods(code) {
  for (const method of vizMethods) {
    const pattern = new RegExp(`\\.(${method})\\s*\\(`, 'g');
    let match;
    while ((match = pattern.exec(code)) !== null) {
      const dotStart = match.index;
      const parenStart = code.indexOf('(', dotStart + method.length + 1);
      if (parenStart === -1) continue;
      let depth = 1, i = parenStart + 1, inStr = null;
      while (i < code.length && depth > 0) {
        const ch = code[i];
        if (inStr) { if (ch === '\\') { i += 2; continue; } if (ch === inStr) inStr = null; }
        else { if (ch === "'" || ch === '"' || ch === '`') inStr = ch; else if (ch === '(') depth++; else if (ch === ')') depth--; }
        i++;
      }
      if (depth === 0) { code = code.slice(0, dotStart) + code.slice(i); pattern.lastIndex = dotStart; }
    }
  }
  return code;
}

console.log('  ✅ Strudel loaded');

// ── Evaluate pattern ──
console.log('Evaluating pattern...');
let patternCode = readFileSync(input, 'utf8').replace(/^\/\/ @\w+.*/gm, '').trim();
patternCode = stripVizMethods(patternCode);

let pattern;
try {
  const lines = patternCode.split('\n');
  let lastExprStart = -1;
  let depth = 0;
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (!line || line.startsWith('//')) continue;
    if (depth === 0 && /^(stack|note|s|n|seq|cat|sequence|arrange|slowcat|fastcat)\s*\(/.test(line)) {
      lastExprStart = i;
    }
    for (const ch of line) { if (ch === '(') depth++; if (ch === ')') depth--; }
  }
  if (lastExprStart >= 0) {
    const setup = lines.slice(0, lastExprStart).join('\n');
    const expr = lines.slice(lastExprStart).join('\n');
    const fn = new Function(setup + '\nreturn ' + expr);
    pattern = fn();
  } else {
    try { pattern = new Function(patternCode)(); } catch { pattern = new Function('return ' + patternCode)(); }
  }
} catch (e) {
  console.error('  ❌ Pattern eval failed:', e.message);
  process.exit(1);
}

if (!pattern || typeof pattern.queryArc !== 'function') {
  console.error('  ❌ Pattern did not return a queryable pattern.');
  process.exit(1);
}

const actualCps = cpmValue / 60;
const totalDuration = totalCycles / actualCps;
console.log(`  CPS: ${actualCps.toFixed(3)} (${(cpmValue * 4).toFixed(1)} BPM), Total: ${totalCycles} cycles, Duration: ${totalDuration.toFixed(1)}s`);

// ── Load samples ──
const SAMPLES_DIR = path.resolve(
  import.meta.dirname || path.dirname(new URL(import.meta.url).pathname),
  '../../samples'
);
const sampleBufferData = new Map(); // sound → {channels, sampleRate, data[]}

function loadWavRaw(filePath) {
  const raw = readFileSync(filePath);
  const view = new DataView(raw.buffer, raw.byteOffset, raw.byteLength);
  if (raw.toString('ascii', 0, 4) !== 'RIFF') return null;
  const channels = view.getUint16(22, true);
  const sr = view.getUint32(24, true);
  const bitsPerSample = view.getUint16(34, true);
  let dataOffset = 12;
  while (dataOffset < raw.length - 8) {
    const chunkId = raw.toString('ascii', dataOffset, dataOffset + 4);
    const chunkSize = view.getUint32(dataOffset + 4, true);
    if (chunkId === 'data') {
      dataOffset += 8;
      const numSamples = Math.floor(chunkSize / (bitsPerSample / 8) / channels);
      const channelData = [];
      for (let ch = 0; ch < channels; ch++) {
        channelData.push(new Float32Array(numSamples));
      }
      for (let ch = 0; ch < channels; ch++) {
        for (let i = 0; i < numSamples; i++) {
          const byteIndex = dataOffset + (i * channels + ch) * (bitsPerSample / 8);
          if (bitsPerSample === 16) {
            channelData[ch][i] = view.getInt16(byteIndex, true) / 32768;
          } else if (bitsPerSample === 24) {
            const s = (view.getUint8(byteIndex) | (view.getUint8(byteIndex+1) << 8) | (view.getInt8(byteIndex+2) << 16));
            channelData[ch][i] = s / 8388608;
          }
        }
      }
      return { channels, sampleRate: sr, data: channelData, length: numSamples };
    }
    dataOffset += 8 + chunkSize;
  }
  return null;
}

// ── strudel.json root note manifest ──
// Maps bank name → MIDI root note (authoritative when present)
const strudelRootNotes = new Map();

/**
 * Parse a note key from strudel.json (e.g. "cs1", "a1", "d3") into MIDI note number.
 * Returns null for non-note keys like "0" or numeric indices.
 */
function parseStrudelNoteKey(key) {
  const m = String(key).match(/^([a-gA-G])(s|#|b)?(\d+)$/);
  if (!m) return null;
  const map = { c:0, d:2, e:4, f:5, g:7, a:9, b:11 };
  let semi = map[m[1].toLowerCase()] ?? 0;
  if (m[2] === 's' || m[2] === '#') semi++;
  if (m[2] === 'b') semi--;
  const oct = parseInt(m[3]);
  return semi + (oct + 1) * 12;
}

if (existsSync(SAMPLES_DIR)) {
  console.log('Loading samples...');
  let sampleCount = 0;

  // Load strudel.json manifest if present
  const strudelJsonPath = path.join(SAMPLES_DIR, 'strudel.json');
  let strudelManifest = null;
  if (existsSync(strudelJsonPath)) {
    try {
      strudelManifest = JSON.parse(readFileSync(strudelJsonPath, 'utf8'));
      console.log('  📋 Found strudel.json manifest');

      // Extract root notes from the manifest
      for (const [bankName, mapping] of Object.entries(strudelManifest)) {
        if (bankName.startsWith('_')) continue; // skip meta keys
        if (typeof mapping !== 'object' || mapping === null) continue;
        const noteKeys = Object.keys(mapping).map(k => parseStrudelNoteKey(k)).filter(n => n !== null);
        if (noteKeys.length > 0) {
          // For multi-sample banks, use the lowest note as root (closest to fundamental)
          // For single-sample banks, use that note
          const rootMidi = Math.min(...noteKeys);
          strudelRootNotes.set(bankName, rootMidi);
        }
      }

      if (strudelRootNotes.size > 0) {
        console.log(`  🎹 Root notes from manifest: ${[...strudelRootNotes.entries()].map(([k, v]) => `${k}→MIDI${v}`).join(', ')}`);
      }
    } catch (e) {
      console.warn('  ⚠️ Failed to parse strudel.json:', e.message);
    }
  }

  for (const dir of readdirSync(SAMPLES_DIR)) {
    const dirPath = path.join(SAMPLES_DIR, dir);
    try {
      const files = readdirSync(dirPath).filter(f => f.endsWith('.wav') || f.endsWith('.WAV')).sort();
      for (let i = 0; i < files.length; i++) {
        const buf = loadWavRaw(path.join(dirPath, files[i]));
        if (buf) {
          sampleBufferData.set(`${dir}:${i}`, buf);
          if (i === 0) sampleBufferData.set(dir, buf);
          sampleCount++;
        }
      }
    } catch { /* not a directory */ }
  }
  console.log(`  ✅ ${sampleCount} samples loaded`);
}

// ── Waveform generators ──
const waveMap = {
  sine: 'sine', triangle: 'triangle', square: 'square',
  sawtooth: 'sawtooth', saw: 'sawtooth', tri: 'triangle',
};

function noteToFreq(note) {
  if (typeof note === 'number') return note;
  const m = String(note).match(/^([a-gA-G])(#|b|s)?(\d+)?$/);
  if (!m) return 440;
  const map = { c:0, d:2, e:4, f:5, g:7, a:9, b:11 };
  let semi = map[m[1].toLowerCase()] ?? 0;
  if (m[2] === '#' || m[2] === 's') semi++;
  if (m[2] === 'b') semi--;
  const oct = parseInt(m[3] ?? '4');
  return 440 * Math.pow(2, (semi - 9 + (oct - 4) * 12) / 12);
}

function noteToMidi(note) {
  if (typeof note === 'number') return note;
  const m = String(note).match(/^([a-gA-G])(#|b|s)?(\d+)?$/);
  if (!m) return 60;
  const map = { c:0, d:2, e:4, f:5, g:7, a:9, b:11 };
  let semi = map[m[1].toLowerCase()] ?? 0;
  if (m[2] === '#' || m[2] === 's') semi++;
  if (m[2] === 'b') semi--;
  const oct = parseInt(m[3] ?? '4');
  return semi + (oct + 1) * 12; // C4 = MIDI 60
}

function noteToSemitones(note) {
  return noteToMidi(note) - 60;
}

// ── Pitch-shift utilities ──

/**
 * Detect root note from sample bank name.
 * 
 * Priority:
 * 1. strudel.json manifest (authoritative if present)
 * 2. Filename heuristic: e.g. "bass_Cs1" → MIDI 25 (C#1)
 * 3. Default: MIDI 60 (C3)
 */
function detectRootNote(sampleName) {
  // 1. Check strudel.json manifest first (authoritative)
  if (strudelRootNotes.has(sampleName)) {
    return strudelRootNotes.get(sampleName);
  }

  // 2. Try to match a trailing note name like _Cs1, _A1, _Fs2 etc.
  const m = String(sampleName).match(/[_-]([A-Ga-g])(s|#|b)?(\d+)$/);
  if (m) {
    const map = { c:0, d:2, e:4, f:5, g:7, a:9, b:11 };
    let semi = map[m[1].toLowerCase()] ?? 0;
    if (m[2] === 's' || m[2] === '#') semi++;
    if (m[2] === 'b') semi--;
    const oct = parseInt(m[3]);
    return semi + (oct + 1) * 12;
  }

  // 3. Default
  return 60; // C3 / MIDI 60
}

/**
 * Check if a sample name indicates a percussive sound.
 * Percussive sounds get simple resampling (speed change).
 * Tonal sounds get duration-preserving granular pitch shift.
 */
const PERC_PATTERNS = /kick|hat|clap|snare|perc|rim|tom|crash|ride|cymbal|808bd|808hc|808oh|808sd|bd|sd|hh|cp|cb|cr|ht|lt|mt|ghost/i;
function isPercussive(sampleName) {
  return PERC_PATTERNS.test(sampleName);
}

/**
 * Simple resampling by playback rate ratio (percussive mode).
 * ratio > 1 = higher pitch, shorter duration.
 * ratio < 1 = lower pitch, longer duration.
 * Uses linear interpolation.
 */
function resampleBuffer(float32Buf, ratio) {
  if (Math.abs(ratio - 1.0) < 0.001) return float32Buf;
  const outLen = Math.round(float32Buf.length / ratio);
  if (outLen <= 0) return new Float32Array(0);
  const out = new Float32Array(outLen);
  for (let i = 0; i < outLen; i++) {
    const srcIdx = i * ratio;
    const idx0 = Math.floor(srcIdx);
    const frac = srcIdx - idx0;
    const s0 = idx0 < float32Buf.length ? float32Buf[idx0] : 0;
    const s1 = idx0 + 1 < float32Buf.length ? float32Buf[idx0 + 1] : s0;
    out[i] = s0 * (1 - frac) + s1 * frac;
  }
  return out;
}

/**
 * Duration-preserving pitch shift (tonal mode).
 *
 * Two-step approach:
 * 1. Resample the buffer by the pitch ratio (changes both pitch AND duration)
 * 2. Time-stretch back to original length using WSOLA (Waveform Similarity
 *    Overlap-Add) to restore the original duration
 *
 * @param {Float32Array} input - mono audio buffer
 * @param {number} ratio - pitch ratio (>1 = higher, <1 = lower)
 * @param {number} sr - sample rate
 * @returns {Float32Array} pitch-shifted buffer of same length
 */
function granularPitchShift(input, ratio, sr) {
  if (Math.abs(ratio - 1.0) < 0.001) return input;
  
  // Step 1: Resample by pitch ratio (changes pitch + duration)
  const resampled = resampleBuffer(input, ratio);
  
  // Step 2: Time-stretch back to original length using WSOLA
  const targetLen = input.length;
  return wsolaStretch(resampled, targetLen, sr);
}

/**
 * WSOLA (Waveform Similarity Overlap-Add) time stretching.
 * Stretches or compresses audio to targetLen without changing pitch.
 *
 * @param {Float32Array} input - audio to stretch
 * @param {number} targetLen - desired output length in samples
 * @param {number} sr - sample rate
 * @returns {Float32Array} time-stretched audio
 */
function wsolaStretch(input, targetLen, sr) {
  if (input.length === 0) return new Float32Array(targetLen);
  if (Math.abs(input.length - targetLen) < 2) {
    const out = new Float32Array(targetLen);
    out.set(input.subarray(0, Math.min(input.length, targetLen)));
    return out;
  }
  
  const stretchRatio = targetLen / input.length;
  
  // Fixed grain size tuned for musical content (80ms works well for ≥100 Hz)
  const grainLen = Math.round(sr * 0.08); // 80ms
  const synthHop = Math.round(grainLen / 4); // 75% overlap
  const analysisHop = Math.max(1, Math.round(synthHop / stretchRatio));
  const tolerance = Math.round(grainLen / 4);
  
  const output = new Float32Array(targetLen);
  const normBuf = new Float32Array(targetLen);
  
  // Hanning window
  const win = new Float32Array(grainLen);
  for (let i = 0; i < grainLen; i++) {
    win[i] = 0.5 * (1 - Math.cos(2 * Math.PI * i / (grainLen - 1)));
  }
  
  let readPos = 0;
  
  for (let writePos = 0; writePos < targetLen; writePos += synthHop) {
    // WSOLA: find best overlap offset within tolerance
    let bestOffset = 0;
    if (writePos >= synthHop) {
      let bestCorr = -Infinity;
      const minOff = Math.max(-tolerance, -Math.round(readPos));
      const maxOff = Math.min(tolerance, input.length - Math.round(readPos) - grainLen);
      
      for (let off = minOff; off <= maxOff; off++) {
        let corr = 0;
        const ri = Math.round(readPos) + off;
        // Cross-correlate start of this grain with end of previous grain overlap
        const prevStart = writePos - synthHop;
        const checkLen = Math.min(synthHop, grainLen);
        for (let j = 0; j < checkLen; j++) {
          const inIdx = ri + j;
          const outIdx = prevStart + j;
          if (inIdx >= 0 && inIdx < input.length && outIdx >= 0 && outIdx < targetLen && normBuf[outIdx] > 0.001) {
            corr += input[inIdx] * (output[outIdx] / normBuf[outIdx]);
          }
        }
        if (corr > bestCorr) {
          bestCorr = corr;
          bestOffset = off;
        }
      }
    }
    
    const actualRead = Math.round(readPos + bestOffset);
    
    for (let i = 0; i < grainLen; i++) {
      const wi = writePos + i;
      if (wi >= targetLen) break;
      const idx = actualRead + i;
      const sample = (idx >= 0 && idx < input.length) ? input[idx] : 0;
      const w = win[i];
      output[wi] += sample * w;
      normBuf[wi] += w * w;
    }
    
    readPos += analysisHop;
  }
  
  // Normalize
  for (let i = 0; i < targetLen; i++) {
    if (normBuf[i] > 0.001) {
      output[i] /= normBuf[i];
    }
  }
  
  return output;
}

/**
 * Pitch-shift a multi-channel sample buffer.
 * Returns a new buffer object with shifted data (and possibly different length for percussive mode).
 *
 * @param {Object} sampleBuf - {channels, sampleRate, data[], length}
 * @param {number} semitones - semitone offset (positive = higher pitch)
 * @param {boolean} percussive - use simple resampling (true) or granular (false)
 * @returns {Object} new sample buffer with shifted data
 */
function pitchShiftBuffer(sampleBuf, semitones, percussive) {
  if (Math.abs(semitones) < 0.01) return sampleBuf;
  
  const ratio = Math.pow(2, semitones / 12);
  const newData = [];
  
  if (percussive) {
    // Percussive: simple resampling, changes duration
    for (let ch = 0; ch < sampleBuf.channels; ch++) {
      newData.push(resampleBuffer(sampleBuf.data[ch], ratio));
    }
    return {
      channels: sampleBuf.channels,
      sampleRate: sampleBuf.sampleRate,
      data: newData,
      length: newData[0].length,
    };
  } else {
    // Tonal: granular pitch shift, preserves duration
    for (let ch = 0; ch < sampleBuf.channels; ch++) {
      newData.push(granularPitchShift(sampleBuf.data[ch], ratio, sampleBuf.sampleRate));
    }
    return {
      channels: sampleBuf.channels,
      sampleRate: sampleBuf.sampleRate,
      data: newData,
      length: newData[0].length,
    };
  }
}

// ── Software mixer: render haps directly into Float32 buffers ──
// No Web Audio API nodes! Just raw sample mixing.

function renderChunk(startCycle, endCycle, pattern, cps) {
  const chunkStart = startCycle / cps;
  const chunkEnd = endCycle / cps;
  const chunkDur = chunkEnd - chunkStart;
  const numSamples = Math.ceil(chunkDur * sampleRate);
  
  const left = new Float32Array(numSamples);
  const right = new Float32Array(numSamples);
  
  const haps = pattern.queryArc(startCycle, endCycle);
  let scheduled = 0;
  
  for (const hap of haps) {
    const hapStartCycle = hap.whole?.begin ?? hap.part?.begin ?? 0;
    const hapEndCycle = hap.whole?.end ?? hap.part?.end ?? hapStartCycle + 0.25;
    const hapStartSec = hapStartCycle / cps;
    const hapEndSec = hapEndCycle / cps;
    
    // Convert to chunk-relative time
    const relStart = hapStartSec - chunkStart;
    const relEnd = hapEndSec - chunkStart;
    
    if (relStart >= chunkDur || relEnd <= 0) continue;
    
    const v = hap.value;
    if (typeof v !== 'object' || v === null) continue;
    
    const gain = Math.min(v.gain ?? 0.3, 1.0);
    if (gain <= 0.001) continue;
    
    const sound = v.s || '';
    const nVal = v.n !== undefined ? Math.round(Number(v.n)) : 0;
    const pan = v.pan ?? 0.5;
    const panL = Math.cos(pan * Math.PI / 2);
    const panR = Math.sin(pan * Math.PI / 2);
    
    const sampleKey = `${sound}:${nVal}`;
    const sampleBuf = sampleBufferData.get(sampleKey) || sampleBufferData.get(sound);
    
    if (sampleBuf) {
      // ── Pitch-shift logic ──
      // Determine if we need to pitch-shift this sample
      let activeBuf = sampleBuf;
      let playbackRate = 1.0;
      
      if (v.note) {
        const targetMidi = noteToMidi(v.note);
        const rootMidi = detectRootNote(sound);
        const semitoneOffset = targetMidi - rootMidi;
        
        if (Math.abs(semitoneOffset) > 0.01) {
          const perc = isPercussive(sound);
          if (perc) {
            // Percussive mode: playback rate resampling (changes duration)
            playbackRate = Math.pow(2, semitoneOffset / 12);
          } else {
            // Tonal mode: duration-preserving pitch shift via resample + WSOLA
            const cacheKey = `${sound}:${nVal}:ps:${semitoneOffset.toFixed(2)}`;
            let cached = sampleBufferData.get(cacheKey);
            if (!cached) {
              cached = pitchShiftBuffer(sampleBuf, semitoneOffset, false);
              sampleBufferData.set(cacheKey, cached);
              if (!renderChunk._loggedTonal) { renderChunk._loggedTonal = {}; }
              const lk = `${sound}:${v.note}`;
              if (!renderChunk._loggedTonal[lk]) {
                console.log(`  🎵 Pitch-shift: ${sound} note=${v.note} (${semitoneOffset > 0 ? '+' : ''}${semitoneOffset} st)`);
                renderChunk._loggedTonal[lk] = true;
              }
            }
            activeBuf = cached;
          }
        }
      }
      
      if (v.speed) playbackRate *= Math.abs(v.speed);
      
      const sampleDur = activeBuf.length / (activeBuf.sampleRate * playbackRate);
      const clipVal = v.clip !== undefined ? Number(v.clip) : 0;
      const effectiveEndSec = clipVal >= 1
        ? relStart + sampleDur
        : Math.min(relEnd, relStart + sampleDur);
      
      const fadeIn = 0.003;  // 3ms
      const fadeOut = 0.01;  // 10ms
      
      const startIdx = Math.max(0, Math.floor(relStart * sampleRate));
      const endIdx = Math.min(numSamples, Math.ceil(effectiveEndSec * sampleRate));
      
      for (let i = startIdx; i < endIdx; i++) {
        const t = i / sampleRate;
        const relT = t - relStart;
        if (relT < 0) continue;
        
        // Envelope
        let env = gain;
        if (relT < fadeIn) env *= relT / fadeIn;
        const timeToEnd = effectiveEndSec - relStart - relT;
        if (timeToEnd < fadeOut) env *= Math.max(0, timeToEnd / fadeOut);
        
        // Sample position with playback rate
        const samplePos = relT * activeBuf.sampleRate * playbackRate;
        const sIdx = Math.floor(samplePos);
        if (sIdx >= activeBuf.length) break;
        
        // Linear interpolation
        const frac = samplePos - sIdx;
        const s0 = activeBuf.data[0][sIdx];
        const s1 = sIdx + 1 < activeBuf.length ? activeBuf.data[0][sIdx + 1] : s0;
        const sample = s0 + frac * (s1 - s0);
        
        left[i] += sample * env * panL;
        if (activeBuf.channels > 1) {
          const sr0 = activeBuf.data[1][sIdx];
          const sr1 = sIdx + 1 < activeBuf.length ? activeBuf.data[1][sIdx + 1] : sr0;
          right[i] += (sr0 + frac * (sr1 - sr0)) * env * panR;
        } else {
          right[i] += sample * env * panR;
        }
      }
      scheduled++;
    } else if (waveMap[sound]) {
      // Synth oscillator
      let freq = v.freq || (v.note ? noteToFreq(v.note) : 440);
      const oscType = waveMap[sound];
      const attack = v.attack ?? 0.005;
      const decay = v.decay ?? 0.1;
      const sustain = v.sustain ?? 0.7;
      const release = v.release ?? 0.3;
      
      const startIdx = Math.max(0, Math.floor(relStart * sampleRate));
      const endIdx = Math.min(numSamples, Math.ceil((relEnd + 0.01) * sampleRate));
      
      for (let i = startIdx; i < endIdx; i++) {
        const t = i / sampleRate;
        const relT = t - relStart;
        if (relT < 0) continue;
        
        // ADSR
        let env;
        const hapDur = relEnd - relStart;
        if (relT < attack) env = gain * (relT / attack);
        else if (relT < attack + decay) env = gain * (1 - (1 - sustain) * (relT - attack) / decay);
        else if (relT < hapDur - release) env = gain * sustain;
        else env = gain * sustain * Math.max(0, (hapDur - relT) / release);
        
        // Oscillator
        let sample;
        const phase = relT * freq;
        const frac = phase - Math.floor(phase);
        switch (oscType) {
          case 'sine': sample = Math.sin(2 * Math.PI * phase); break;
          case 'triangle': sample = 4 * Math.abs(frac - 0.5) - 1; break;
          case 'sawtooth': sample = 2 * frac - 1; break;
          case 'square': sample = frac < 0.5 ? 1 : -1; break;
          default: sample = Math.sin(2 * Math.PI * phase);
        }
        
        left[i] += sample * env * panL;
        right[i] += sample * env * panR;
      }
      scheduled++;
    }
    // else: unrecognized sound, skip
  }
  
  return { left, right, scheduled, haps: haps.length };
}

// ── Main: chunk loop ──
// Two-pass approach: render into float buffers, find peak, then normalize and write.
console.log(`Rendering ${totalCycles} cycles in chunks of ${chunkSize}...`);

const allFloatChunks = [];  // Store raw float data for normalization pass
let totalScheduled = 0;
let totalHaps = 0;
let globalPeak = 0;

for (let c = 0; c < totalCycles; c += chunkSize) {
  const end = Math.min(c + chunkSize, totalCycles);
  const { left, right, scheduled, haps } = renderChunk(c, end, pattern, actualCps);
  totalScheduled += scheduled;
  totalHaps += haps;
  
  // Track raw peak levels
  for (let i = 0; i < left.length; i++) {
    const al = Math.abs(left[i]);
    const ar = Math.abs(right[i]);
    if (al > globalPeak) globalPeak = al;
    if (ar > globalPeak) globalPeak = ar;
  }
  
  allFloatChunks.push({ left, right });
  
  if ((c / chunkSize) % 5 === 0 || end >= totalCycles) {
    const pct = Math.round(end / totalCycles * 100);
    const memMB = Math.round(process.memoryUsage().heapUsed / 1024 / 1024);
    console.log(`  [${pct}%] Cycles ${c}-${end}: ${scheduled} events scheduled (${memMB}MB heap)`);
  }
}

console.log(`  Total: ${totalScheduled}/${totalHaps} haps scheduled`);
console.log(`  🔊 Raw peak: ${globalPeak.toFixed(4)} (${(20*Math.log10(globalPeak)).toFixed(1)} dBFS)`);

// ── Normalize and convert to 16-bit PCM ──
// Target: -3 dBTP (peak at 0.708) to leave headroom for MP3 encoding
const targetPeak = 0.708; // -3 dBTP
const normGain = globalPeak > 0 ? targetPeak / globalPeak : 1.0;
console.log(`  📐 Normalizing: gain = ${normGain.toFixed(6)} (${(20*Math.log10(normGain)).toFixed(1)} dB)`);

const allPcmChunks = [];
for (const { left, right } of allFloatChunks) {
  const pcm = Buffer.alloc(left.length * 4);
  for (let i = 0; i < left.length; i++) {
    const l = Math.max(-1, Math.min(1, left[i] * normGain));
    const r = Math.max(-1, Math.min(1, right[i] * normGain));
    pcm.writeInt16LE(Math.round(l * 32767), i * 4);
    pcm.writeInt16LE(Math.round(r * 32767), i * 4 + 2);
  }
  allPcmChunks.push(pcm);
}

// Free float buffers
allFloatChunks.length = 0;

// ── Concatenate and write WAV ──
const pcm = Buffer.concat(allPcmChunks);

const wav = makeWav(pcm, sampleRate, 2, 16);
writeFileSync(output, wav);
const durationSec = pcm.length / 4 / sampleRate;
console.log(`✅ ${output} (${(wav.length / 1024 / 1024).toFixed(1)}MB, ${durationSec.toFixed(1)}s)`);
process.exit(0);

function makeWav(pcm, sr, ch, bits) {
  const h = Buffer.alloc(44);
  h.write('RIFF', 0);
  h.writeUInt32LE(36 + pcm.length, 4);
  h.write('WAVE', 8);
  h.write('fmt ', 12);
  h.writeUInt32LE(16, 16);
  h.writeUInt16LE(1, 20);
  h.writeUInt16LE(ch, 22);
  h.writeUInt32LE(sr, 24);
  h.writeUInt32LE(sr * ch * bits / 8, 28);
  h.writeUInt16LE(ch * bits / 8, 32);
  h.writeUInt16LE(bits, 34);
  h.write('data', 36);
  h.writeUInt32LE(pcm.length, 40);
  return Buffer.concat([h, pcm]);
}
```

### src/runtime/offline-render-v2.mjs

```
#!/usr/bin/env node
/**
 * Offline render v2: Strudel's real audio engine + node-web-audio-api
 * 
 * Evaluates pattern → queries haps → schedules via OfflineAudioContext
 * with proper oscillators, ADSR, filters, panning.
 *
 * Usage: node src/runtime/offline-render-v2.mjs <input.js> [output.wav] [cycles] [bpm]
 */

import { readFileSync, writeFileSync, readdirSync, existsSync } from 'fs';
import { createRequire } from 'module';
import path from 'path';

const require = createRequire(import.meta.url);

// ── Polyfill Web Audio for Node.js ──
const nwa = require('node-web-audio-api');
let _sharedCtx = null;
globalThis.AudioContext = class {
  constructor() {
    if (!_sharedCtx) {
      _sharedCtx = new nwa.OfflineAudioContext(2, 44100 * 600, 44100);
      _sharedCtx.resume = async () => {};
      _sharedCtx.close = async () => {};
    }
    return _sharedCtx;
  }
};
globalThis.OfflineAudioContext = nwa.OfflineAudioContext;
globalThis.AudioBuffer = nwa.AudioBuffer;
globalThis.AudioBufferSourceNode = nwa.AudioBufferSourceNode;
globalThis.GainNode = nwa.GainNode;
globalThis.OscillatorNode = nwa.OscillatorNode;
globalThis.BiquadFilterNode = nwa.BiquadFilterNode;
globalThis.StereoPannerNode = nwa.StereoPannerNode;
globalThis.DynamicsCompressorNode = nwa.DynamicsCompressorNode;
globalThis.ConvolverNode = nwa.ConvolverNode;
globalThis.DelayNode = nwa.DelayNode;
globalThis.WaveShaperNode = nwa.WaveShaperNode;
globalThis.AnalyserNode = nwa.AnalyserNode;

// Browser stubs
globalThis.window = {
  ...globalThis,
  addEventListener: () => {}, removeEventListener: () => {}, dispatchEvent: () => true,
  location: { href: '', origin: '', protocol: 'https:' },
  navigator: { userAgent: 'node' },
  requestAnimationFrame: cb => setTimeout(cb, 16), cancelAnimationFrame: clearTimeout,
  innerWidth: 800, innerHeight: 600, getComputedStyle: () => ({}),
};
globalThis.document = {
  createElement: () => ({ getContext: () => null, style: {}, setAttribute: () => {}, appendChild: () => {} }),
  body: { appendChild: () => {}, removeChild: () => {} },
  addEventListener: () => {}, removeEventListener: () => {}, dispatchEvent: () => true,
  createEvent: () => ({ initEvent: () => {} }),
  head: { appendChild: () => {} }, querySelectorAll: () => [], querySelector: () => null,
};
globalThis.addEventListener = () => {};
globalThis.removeEventListener = () => {};

// ── Parse args ──
const input = process.argv[2];
const output = process.argv[3] || 'output.wav';
const cycles = parseInt(process.argv[4] || '8');
const bpm = parseInt(process.argv[5] || '120');

if (!input) {
  console.error('Usage: node src/runtime/offline-render-v2.mjs <input.js> [output.wav] [cycles] [bpm]');
  process.exit(1);
}

const cps = bpm / 60 / 4;
const duration = cycles / cps;
const sampleRate = 44100;
const totalSamples = Math.ceil(duration * sampleRate);

console.log(`Offline render: ${input} → ${output}`);
console.log(`  Cycles: ${cycles}, BPM: ${bpm}, CPS: ${cps.toFixed(3)}, Duration: ${duration.toFixed(1)}s`);

// ── Load Strudel ──
console.log('Loading Strudel...');
const core = await import('@strudel/core');
const mini = await import('@strudel/mini');
try { await import('@strudel/tonal'); } catch (e) { /* optional */ }

// CRITICAL: Manually register mini notation parser on the Pattern class.
// The dist bundles can have separate module instances, so mini's auto-registration
// may target a different Pattern. Same class of bug as openclaw/openclaw#22790.
if (core.setStringParser && mini.mini) {
  core.setStringParser(mini.mini);
}

// Register ALL Strudel exports (functions, signals, constants) on globalThis
let cpmValue = bpm / 4;
for (const [key, val] of Object.entries(core)) {
  globalThis[key] = val;
}
globalThis.setcpm = (v) => { cpmValue = v; };
globalThis.setcps = (v) => { cpmValue = v * 60; };
globalThis.samples = () => {};
globalThis.hush = () => {};

// Browser-only methods to strip from patterns before headless evaluation
const vizMethods = ['pianoroll', '_pianoroll', 'spiral', '_spiral', 'scope', '_scope', 'draw', '_draw'];

/**
 * Strip browser-only visualization methods using balanced-parenthesis scanning.
 * Handles nested parens, multi-line args, and string literals correctly.
 * e.g. `.pianoroll({ fold: 1, labels: true })` → removed
 *
 * Approach: find `.methodName(` then count balanced parens to find the close.
 * This is more reliable than regex for nested/multi-line args (fixes #4).
 */
function stripVizMethods(code) {
  for (const method of vizMethods) {
    // Match .method( or ._method( — we need to find each occurrence and remove it
    const pattern = new RegExp(`\\.(${method})\\s*\\(`, 'g');
    let match;
    while ((match = pattern.exec(code)) !== null) {
      const dotStart = match.index; // position of the '.'
      const parenStart = code.indexOf('(', dotStart + method.length + 1);
      if (parenStart === -1) continue;

      // Scan for balanced close paren, respecting strings
      let depth = 1;
      let i = parenStart + 1;
      let inStr = null; // null, "'", '"', '`'
      while (i < code.length && depth > 0) {
        const ch = code[i];
        if (inStr) {
          if (ch === '\\') { i += 2; continue; } // skip escaped chars
          if (ch === inStr) inStr = null;
        } else {
          if (ch === "'" || ch === '"' || ch === '`') inStr = ch;
          else if (ch === '(') depth++;
          else if (ch === ')') depth--;
        }
        i++;
      }
      if (depth === 0) {
        // Remove from dot to closing paren (inclusive)
        code = code.slice(0, dotStart) + code.slice(i);
        // Reset regex since string changed
        pattern.lastIndex = dotStart;
      }
    }
  }
  return code;
}

console.log('  ✅ Strudel loaded');

// ── Evaluate pattern ──
console.log('Evaluating pattern...');
let patternCode = readFileSync(input, 'utf8')
  .replace(/^\/\/ @\w+.*/gm, '')
  .trim();

// Strip visualization methods using balanced-paren scanner (fixes #4)
patternCode = stripVizMethods(patternCode);

// ── Security hardening: scrub sensitive globals before pattern eval ──
// Patterns are JS evaluated via new Function() in the current process.
// Remove access to environment variables and child_process to limit
// damage from malicious patterns. This is NOT a sandbox — patterns can
// still access fs, network, etc. For untrusted patterns, use a container.
const _savedEnv = process.env;
const _savedExec = process.execPath;
process.env = Object.freeze({ NODE_ENV: 'production' });
// Prevent require('child_process') by poisoning the module cache
const _savedCpModule = await import('module').then(m => {
  const orig = m.default._resolveFilename;
  m.default._resolveFilename = function(request, ...args) {
    if (request === 'child_process' || request === 'node:child_process') {
      throw new Error('child_process is blocked during pattern evaluation');
    }
    return orig.call(this, request, ...args);
  };
  return orig;
}).catch(() => null);

let pattern;
try {
  // Strudel patterns are typically: setcpm(...); stack(...).stuff()
  // The last expression is the pattern. We need to capture it.
  // Strategy: split into statements, wrap the last one in return.
  const lines = patternCode.split('\n');
  
  // Find the last non-empty, non-comment line that starts a pattern expression
  // Usually starts with stack(, note(, s(, n(, etc.
  let lastExprStart = -1;
  let depth = 0;
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (!line || line.startsWith('//')) continue;
    
    // Track if this line starts a new top-level expression
    if (depth === 0 && /^(stack|note|s|n|seq|cat|sequence|arrange|slowcat|fastcat)\s*\(/.test(line)) {
      lastExprStart = i;
    }
    // Track paren depth
    for (const ch of line) {
      if (ch === '(') depth++;
      if (ch === ')') depth--;
    }
  }
  
  if (lastExprStart >= 0) {
    const setup = lines.slice(0, lastExprStart).join('\n');
    const expr = lines.slice(lastExprStart).join('\n');
    const wrapped = setup + '\nreturn ' + expr;
    const fn = new Function(wrapped);
    pattern = fn();
  } else {
    // Try as-is, then with return
    try {
      const fn = new Function(patternCode);
      pattern = fn();
    } catch {
      const fn = new Function('return ' + patternCode);
      pattern = fn();
    }
  }
} catch (e) {
  console.error('  ❌ Pattern eval failed:', e.message);
  process.env = _savedEnv;  // Restore before exit
  process.exit(1);
} finally {
  // Restore environment after pattern evaluation
  process.env = _savedEnv;
  // Restore module resolution
  if (_savedCpModule) {
    import('module').then(m => { m.default._resolveFilename = _savedCpModule; }).catch(() => {});
  }
}

if (!pattern || typeof pattern.queryArc !== 'function') {
  console.error('  ❌ Pattern did not return a queryable pattern. Got:', typeof pattern);
  process.exit(1);
}

// ── Query haps ──
const actualCps = cpmValue / 60;
const actualDuration = cycles / actualCps;
const actualSamples = Math.ceil(actualDuration * sampleRate);

console.log(`  Using CPS: ${actualCps.toFixed(3)} (${cpmValue * 4} BPM), Duration: ${actualDuration.toFixed(1)}s`);

const haps = pattern.queryArc(0, cycles);
console.log(`  Found ${haps.length} haps`);

if (haps.length === 0) {
  console.error('  ⚠️ No haps. Output will be silence.');
}

// ── Load samples ──
const SAMPLES_DIR = path.resolve(
  import.meta.dirname || path.dirname(new URL(import.meta.url).pathname),
  '../../samples'
);
const sampleBuffers = new Map(); // "bd:0" → AudioBuffer

function loadWavToBuffer(filePath, ctx) {
  const raw = readFileSync(filePath);
  // Parse WAV header
  const view = new DataView(raw.buffer, raw.byteOffset, raw.byteLength);
  if (raw.toString('ascii', 0, 4) !== 'RIFF') return null;
  
  const channels = view.getUint16(22, true);
  const sr = view.getUint32(24, true);
  const bitsPerSample = view.getUint16(34, true);
  
  // Find data chunk
  let dataOffset = 12;
  while (dataOffset < raw.length - 8) {
    const chunkId = raw.toString('ascii', dataOffset, dataOffset + 4);
    const chunkSize = view.getUint32(dataOffset + 4, true);
    if (chunkId === 'data') {
      dataOffset += 8;
      const numSamples = chunkSize / (bitsPerSample / 8) / channels;
      const audioBuffer = ctx.createBuffer(channels, numSamples, sr);
      
      for (let ch = 0; ch < channels; ch++) {
        const channelData = audioBuffer.getChannelData(ch);
        for (let i = 0; i < numSamples; i++) {
          const byteIndex = dataOffset + (i * channels + ch) * (bitsPerSample / 8);
          if (bitsPerSample === 16) {
            channelData[i] = view.getInt16(byteIndex, true) / 32768;
          } else if (bitsPerSample === 24) {
            const s = (view.getUint8(byteIndex) | (view.getUint8(byteIndex+1) << 8) | (view.getInt8(byteIndex+2) << 16));
            channelData[i] = s / 8388608;
          }
        }
      }
      return audioBuffer;
    }
    dataOffset += 8 + chunkSize;
  }
  return null;
}

if (existsSync(SAMPLES_DIR)) {
  console.log('Loading samples...');
  let sampleCount = 0;
  // Preload a temporary OfflineAudioContext for buffer creation
  const tmpCtx = new nwa.OfflineAudioContext(2, 1, sampleRate);
  
  for (const dir of readdirSync(SAMPLES_DIR)) {
    const dirPath = path.join(SAMPLES_DIR, dir);
    try {
      const files = readdirSync(dirPath).filter(f => f.endsWith('.wav') || f.endsWith('.WAV')).sort();
      for (let i = 0; i < files.length; i++) {
        const buf = loadWavToBuffer(path.join(dirPath, files[i]), tmpCtx);
        if (buf) {
          sampleBuffers.set(`${dir}:${i}`, buf);
          if (i === 0) sampleBuffers.set(dir, buf); // default (index 0)
          sampleCount++;
        }
      }
    } catch { /* not a directory */ }
  }
  console.log(`  ✅ ${sampleCount} samples loaded from ${sampleBuffers.size} entries`);
} else {
  console.log('  ⚠️ No samples directory found. Sample-based sounds will be silent.');
}

// ── Render to OfflineAudioContext ──
console.log('Rendering...');
const offCtx = new nwa.OfflineAudioContext(2, actualSamples, sampleRate);

// Master compressor for clean output
// Gentler settings to avoid pumping artifacts on vocal material (#22)
const compressor = offCtx.createDynamicsCompressor();
compressor.threshold.setValueAtTime(-12, 0);
compressor.knee.setValueAtTime(10, 0);
compressor.ratio.setValueAtTime(4, 0);
compressor.connect(offCtx.destination);

// Oscillator type map (outside loop for performance)
const waveMap = {
  sine: 'sine', triangle: 'triangle', square: 'square',
  sawtooth: 'sawtooth', saw: 'sawtooth', tri: 'triangle',
  piano: 'triangle', bass: 'sawtooth', pluck: 'triangle',
  supersaw: 'sawtooth', supersquare: 'square', organ: 'sine',
};

const warnedSounds = new Set(); // track warned sound names to avoid spam
let scheduled = 0;
for (const hap of haps) {
  // Skip continuation fragments — only schedule onset haps.
  // Strudel's queryArc splits long events at integer cycle boundaries,
  // producing multiple haps with the same whole arc but different part arcs.
  // hasOnset() is true only for the first fragment (part.begin === whole.begin).
  // Without this filter, samples get stacked N times at the same start time (#22 v7).
  if (typeof hap.hasOnset === 'function' && !hap.hasOnset()) continue;

  const startCycle = hap.whole?.begin ?? hap.part?.begin ?? 0;
  const endCycle = hap.whole?.end ?? hap.part?.end ?? startCycle + 0.25;
  const hapStart = startCycle / actualCps;
  const hapDur = (endCycle - startCycle) / actualCps;

  if (hapStart >= actualDuration || hapStart < 0) continue;

  const v = hap.value;
  if (typeof v !== 'object' || v === null) continue;

  const gain = Math.min(v.gain ?? 0.3, 1.0);
  if (gain <= 0.001) continue; // Skip silent haps (saves memory on masked layers)
  const sound = v.s || '';
  const nVal = v.n !== undefined ? Math.round(Number(v.n)) : 0;
  const lpf = v.lpf ?? v.cutoff ?? 6000;
  const attack = v.attack ?? 0.005;
  const decay = v.decay ?? 0.1;
  const sustain = v.sustain ?? 0.7;
  const release = v.release ?? 0.3;
  const pan = v.pan ?? 0.5;

  // Check if this is a sample-based sound
  const sampleKey = `${sound}:${nVal}`;
  const sampleBuf = sampleBuffers.get(sampleKey) || sampleBuffers.get(sound);
  
  const isSynthSound = waveMap[sound] !== undefined;

  // Resolve note → frequency (for synth sounds)
  let freq = null;
  if (v.freq) freq = v.freq;
  else if (v.note) freq = noteToFreq(v.note);
  // TODO: resolve scale degree to freq using tonal's Scale.get() + degree mapping
  // Currently falls through to 440Hz for unresolved scale degrees
  else if (v.n !== undefined && isSynthSound) freq = 440;

  // Skip if neither sample nor synth — warn on unrecognized sounds
  if (!sampleBuf && !isSynthSound && sound) {
    if (!warnedSounds.has(sound)) {
      console.warn(`  ⚠️ Unrecognized sound "${sound}" — falling back to 440Hz synth`);
      warnedSounds.add(sound);
    }
    if (!freq) freq = 440;
  } else if (!sampleBuf && !freq && !isSynthSound) {
    if (!freq) freq = 440; // last resort fallback
  }

  try {
    const endTime = hapStart + hapDur;
    
    // Gain node
    const gn = offCtx.createGain();
    
    // Filter
    const flt = offCtx.createBiquadFilter();
    flt.type = 'lowpass';
    flt.frequency.setValueAtTime(Math.min(lpf, sampleRate / 2 - 100), hapStart);
    flt.Q.setValueAtTime(1.5, hapStart);
    
    // Panner
    const pnr = offCtx.createStereoPanner();
    pnr.pan.setValueAtTime((pan - 0.5) * 2, hapStart);

    if (sampleBuf) {
      // ── Sample playback ──
      const src = offCtx.createBufferSource();
      src.buffer = sampleBuf;
      
      // When clip=1, let the sample play its full natural duration
      // instead of cutting at the cycle/hap boundary (#22, dev#1)
      const clipVal = v.clip !== undefined ? Number(v.clip) : 0;
      const effectiveEnd = clipVal >= 1
        ? hapStart + sampleBuf.duration
        : Math.min(endTime, hapStart + sampleBuf.duration);
      
      // Crossfade envelope: 30ms fade-in, 50ms fade-out (#22)
      // Replaces instant-on + 20ms fade-out which caused hard splice clicks
      const fadeIn = 0.03;   // 30ms
      const fadeOut = 0.05;  // 50ms
      const sampleEnd = effectiveEnd;
      gn.gain.setValueAtTime(0, hapStart);
      gn.gain.linearRampToValueAtTime(gain, hapStart + fadeIn);
      gn.gain.setValueAtTime(gain, Math.max(hapStart + fadeIn, sampleEnd - fadeOut));
      gn.gain.linearRampToValueAtTime(0, sampleEnd);
      
      // Apply playback rate if note specified (pitch shifting)
      if (v.note) {
        const semitones = noteToSemitones(v.note);
        if (semitones !== 0) src.playbackRate.setValueAtTime(Math.pow(2, semitones / 12), hapStart);
      }
      if (v.speed) src.playbackRate.setValueAtTime(Math.abs(v.speed), hapStart);
      
      src.connect(flt);
      flt.connect(gn);
      gn.connect(pnr);
      pnr.connect(compressor);
      
      src.start(hapStart);
      src.stop(sampleEnd + 0.05);
    } else {
      // ── Oscillator synth ──
      if (!freq) freq = 440;
      const oscType = waveMap[sound] || 'triangle';
      
      const osc = offCtx.createOscillator();
      osc.type = oscType;
      osc.frequency.setValueAtTime(freq, hapStart);

      // Slight detune for richness on saw/square
      if (oscType === 'sawtooth' || oscType === 'square') {
        osc.detune.setValueAtTime(Math.random() * 10 - 5, hapStart);
      }

      // ADSR envelope
      gn.gain.setValueAtTime(0, hapStart);
      gn.gain.linearRampToValueAtTime(gain, Math.min(hapStart + attack, endTime));
      gn.gain.linearRampToValueAtTime(gain * sustain, Math.min(hapStart + attack + decay, endTime));
      if (endTime - release > hapStart + attack + decay) {
        gn.gain.setValueAtTime(gain * sustain, endTime - release);
      }
      gn.gain.linearRampToValueAtTime(0, endTime + 0.01);

      osc.connect(flt);
      flt.connect(gn);
      gn.connect(pnr);
      pnr.connect(compressor);

      osc.start(hapStart);
      osc.stop(endTime + 0.05);
    }
    
    scheduled++;
  } catch (e) {
    // Skip problematic haps
  }
}

console.log(`  Scheduled ${scheduled}/${haps.length} haps`);

if (scheduled === 0) {
  console.error('  ❌ Nothing to render.');
  process.exit(1);
}

const buf = await offCtx.startRendering();
console.log(`  ✅ Rendered: ${buf.length} samples (${(buf.length / sampleRate).toFixed(1)}s)`);

// ── Master fade-out ──
// Apply 2-second linear fade-out to the end of the rendered buffer.
// Prevents the hard cliff exit heard in v7 (#22).
const fadeOutSeconds = 2;
const fadeOutSamples = Math.min(Math.ceil(fadeOutSeconds * sampleRate), buf.length);
const fadeOutStart = buf.length - fadeOutSamples;
for (let ch = 0; ch < buf.numberOfChannels; ch++) {
  const channelData = buf.getChannelData(ch);
  for (let i = 0; i < fadeOutSamples; i++) {
    const gain = 1 - (i / fadeOutSamples); // linear ramp from 1 → 0
    channelData[fadeOutStart + i] *= gain;
  }
}
console.log(`  ✅ Applied ${fadeOutSeconds}s master fade-out (${fadeOutSamples} samples)`);

// ── Write WAV ──
const left = buf.getChannelData(0);
const right = buf.numberOfChannels > 1 ? buf.getChannelData(1) : left;

const pcm = Buffer.alloc(buf.length * 4);
for (let i = 0; i < buf.length; i++) {
  pcm.writeInt16LE(Math.round(Math.max(-1, Math.min(1, left[i])) * 32767), i * 4);
  pcm.writeInt16LE(Math.round(Math.max(-1, Math.min(1, right[i])) * 32767), i * 4 + 2);
}

const wav = makeWav(pcm, sampleRate, 2, 16);
writeFileSync(output, wav);
console.log(`✅ ${output} (${(wav.length / 1024 / 1024).toFixed(1)}MB)`);
process.exit(0);

// ── Helpers ──
function noteToSemitones(note) {
  // Returns semitone offset from C4 (for sample pitch shifting)
  if (typeof note === 'number') return note - 60; // MIDI
  const m = String(note).match(/^([a-gA-G])(#|b|s)?(\d+)?$/);
  if (!m) return 0;
  const map = { c:0, d:2, e:4, f:5, g:7, a:9, b:11 };
  let semi = map[m[1].toLowerCase()] ?? 0;
  if (m[2] === '#' || m[2] === 's') semi++;
  if (m[2] === 'b') semi--;
  const oct = parseInt(m[3] ?? '4');
  return semi + (oct * 12) - 60; // offset from C4
}

function noteToFreq(note) {
  if (typeof note === 'number') return note;
  const m = String(note).match(/^([a-gA-G])(#|b|s)?(\d+)?$/);
  if (!m) return 440;
  const map = { c:0, d:2, e:4, f:5, g:7, a:9, b:11 };
  let semi = map[m[1].toLowerCase()] ?? 0;
  if (m[2] === '#' || m[2] === 's') semi++;
  if (m[2] === 'b') semi--;
  const oct = parseInt(m[3] ?? '4');
  return 440 * Math.pow(2, (semi - 9 + (oct - 4) * 12) / 12);
}

function makeWav(pcm, sr, ch, bits) {
  const h = Buffer.alloc(44);
  h.write('RIFF', 0);
  h.writeUInt32LE(36 + pcm.length, 4);
  h.write('WAVE', 8);
  h.write('fmt ', 12);
  h.writeUInt32LE(16, 16);
  h.writeUInt16LE(1, 20);
  h.writeUInt16LE(ch, 22);
  h.writeUInt32LE(sr, 24);
  h.writeUInt32LE(sr * ch * bits / 8, 28);
  h.writeUInt16LE(ch * bits / 8, 32);
  h.writeUInt16LE(bits, 34);
  h.write('data', 36);
  h.writeUInt32LE(pcm.length, 40);
  return Buffer.concat([h, pcm]);
}
```

### src/runtime/render.mjs

```
#!/usr/bin/env node

// render.mjs — Render a Strudel pattern to WAV using local synthesis.
// No browser, no OfflineAudioContext, no remote dependencies.
// Uses @strudel/core + @strudel/mini for pattern evaluation,
// then a local software synth to produce PCM audio.

import { readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import process from "node:process";
import vm from "node:vm";
import * as core from "@strudel/core";
import * as mini from "@strudel/mini";
import * as tonal from "@strudel/tonal";
import { queryPattern, renderHapsToAudio, noteToFreq, loadSamples } from "./synth.mjs";

// Critical: register mini notation as the string parser so s("bd sd hh")
// produces separate haps instead of one hap with the literal string.
if (mini.mini && core.setStringParser) {
  core.setStringParser(mini.mini);
}

const SAMPLE_RATE = 44100;

function usage() {
  console.error("Usage: node src/runtime/render.mjs <input.js> [output.wav] [cycles] [bpm]");
}

/**
 * Write stereo PCM data as a WAV file.
 */
function writeWav(outputPath, channels, sampleRate = SAMPLE_RATE) {
  const numChannels = channels.length;
  const numSamples = channels[0]?.length ?? 0;
  const bitsPerSample = 16;
  const bytesPerSample = bitsPerSample / 8;
  const blockAlign = numChannels * bytesPerSample;
  const byteRate = sampleRate * blockAlign;
  const dataSize = numSamples * blockAlign;
  const buffer = Buffer.alloc(44 + dataSize);

  let offset = 0;
  buffer.write("RIFF", offset); offset += 4;
  buffer.writeUInt32LE(36 + dataSize, offset); offset += 4;
  buffer.write("WAVE", offset); offset += 4;
  buffer.write("fmt ", offset); offset += 4;
  buffer.writeUInt32LE(16, offset); offset += 4;
  buffer.writeUInt16LE(1, offset); offset += 2;
  buffer.writeUInt16LE(numChannels, offset); offset += 2;
  buffer.writeUInt32LE(sampleRate, offset); offset += 4;
  buffer.writeUInt32LE(byteRate, offset); offset += 4;
  buffer.writeUInt16LE(blockAlign, offset); offset += 2;
  buffer.writeUInt16LE(bitsPerSample, offset); offset += 2;
  buffer.write("data", offset); offset += 4;
  buffer.writeUInt32LE(dataSize, offset); offset += 4;

  for (let i = 0; i < numSamples; i += 1) {
    for (let ch = 0; ch < numChannels; ch += 1) {
      const sample = channels[ch]?.[i] ?? 0;
      const clamped = Math.max(-1, Math.min(1, sample));
      const pcm = clamped < 0 ? clamped * 0x8000 : clamped * 0x7fff;
      buffer.writeInt16LE(Math.round(pcm), offset);
      offset += 2;
    }
  }

  writeFileSync(outputPath, buffer);
}

/**
 * Evaluate a Strudel pattern source file in a sandboxed context.
 * Returns the last expression value (should be a Pattern).
 */
function evaluatePattern(source, filename) {
  // Strudel REPL state — patterns call setcpm() to set tempo
  let _cpm = null;

  // Provide Strudel globals so patterns can use s(), note(), stack(), setcpm(), etc.
  const globals = {
    ...core,
    ...mini,
    ...tonal,
    console,
    Math,
    Date,
    setTimeout,
    clearTimeout,
    setInterval,
    clearInterval,
    // REPL helpers that patterns expect
    setcpm: (cpm) => { _cpm = cpm; },
    setcps: (cps) => { _cpm = cps * 60 * 4; },
    hush: () => {},
    // Strudel samples — stub for headless (no audio samples available)
    samples: () => {},
  };
  globals.globalThis = globals;

  // Monkey-patch Pattern prototype to stub browser-only visualization methods.
  // These are no-ops in headless mode — they just return the pattern unchanged.
  const Proto = core.Pattern?.prototype;
  if (Proto) {
    for (const method of ['_pianoroll', '_spiral', '_scope', '_draw', '_highlight']) {
      if (!Proto[method]) {
        Proto[method] = function () { return this; };
      }
    }
  }

  const result = vm.runInNewContext(source, globals, { filename });
  // Attach extracted CPM so caller can use it
  if (result && _cpm !== null) {
    result._extractedBpm = _cpm;
  }
  return result;
}

async function main() {
  const [inputPath, outputPathArg, cyclesArg, bpmArg] = process.argv.slice(2);
  if (!inputPath) {
    usage();
    process.exit(1);
  }

  const outputPath = outputPathArg || `${path.basename(inputPath, ".js")}.wav`;
  const cycles = Number(cyclesArg ?? 8);
  const bpm = Number(bpmArg ?? 120);
  const cps = bpm / 60 / 4;

  if (!Number.isFinite(cycles) || cycles <= 0) {
    throw new Error(`Invalid cycles: ${cyclesArg}`);
  }
  if (!Number.isFinite(bpm) || bpm <= 0) {
    throw new Error(`Invalid bpm: ${bpmArg}`);
  }

  const durationSec = (cycles * 4 * 60) / bpm;
  console.error(`Rendering: ${inputPath} → ${outputPath}`);
  console.error(`  Cycles: ${cycles}, BPM: ${bpm}, CPS: ${cps.toFixed(4)}, Duration: ${durationSec.toFixed(2)}s`);

  // Step 0: Load samples from the samples/ directory
  // Try: relative to script (for compositions in src/compositions/), then relative to cwd
  const scriptDir = path.dirname(new URL(import.meta.url).pathname);
  const rootDir = path.resolve(scriptDir, '..', '..');
  const samplesDir = path.resolve(rootDir, 'samples');
  loadSamples(samplesDir);

  // Step 1: Evaluate the pattern
  const source = readFileSync(inputPath, "utf8");
  const pattern = evaluatePattern(source, inputPath);
  if (!pattern || typeof pattern.queryArc !== "function") {
    throw new Error(
      "Pattern evaluation did not return a valid Strudel Pattern. " +
      "Ensure the file's last expression is a pattern (e.g., stack(...) or note(...))."
    );
  }

  // Step 2: Query the pattern for haps (events)
  const haps = queryPattern(pattern, 0, cycles);
  console.error(`  Haps queried: ${haps.length} events`);

  if (haps.length === 0) {
    console.error("  Warning: No haps found. Output will be silence.");
  }

  // Step 3: Annotate haps with render timestamps (cycle time → seconds)
  const secPerCycle = durationSec / cycles;
  for (const hap of haps) {
    if (hap?.whole) {
      hap._renderStart = Number(hap.whole.begin) * secPerCycle;
      hap._renderEnd = Number(hap.whole.end) * secPerCycle;
    }
  }

  // Step 4: Render haps to audio via software synth
  const [left, right] = renderHapsToAudio(haps, durationSec, SAMPLE_RATE);

  // Step 5: Write WAV
  writeWav(outputPath, [left, right], SAMPLE_RATE);
  console.error(`  Output: ${outputPath} (${(left.length / SAMPLE_RATE).toFixed(2)}s, ${SAMPLE_RATE}Hz, stereo)`);
}

main().catch((error) => {
  console.error(error?.stack ?? String(error));
  process.exit(1);
});
```

### src/runtime/smoke-test.mjs

```
#!/usr/bin/env node
/**
 * Smoke test: verify Strudel loads, mini notation parses, samples exist.
 */
import { existsSync, readdirSync } from 'fs';
import { resolve, dirname } from 'path';
import { fileURLToPath } from 'url';
import { createRequire } from 'module';

const __dirname = dirname(fileURLToPath(import.meta.url));
const root = resolve(__dirname, '../..');
let passed = 0, failed = 0;

function check(name, ok) {
  if (ok) { console.log(`  ✅ ${name}`); passed++; }
  else { console.log(`  ❌ ${name}`); failed++; }
}

console.log('Strudel Music — Smoke Test\n');

// 1. Core imports
const core = await import('@strudel/core');
check('@strudel/core loaded', !!core.Pattern);

const mini = await import('@strudel/mini');
check('@strudel/mini loaded', !!mini.mini);

// 2. String parser registration
core.setStringParser(mini.mini);
const p = core.note('c3 e3 g3');
const haps = p.queryArc(0, 1);
check(`Mini notation parsing (got ${haps.length} haps, expected 3)`, haps.length === 3);

// 3. Tonal
try {
  await import('@strudel/tonal');
  check('@strudel/tonal loaded', true);
} catch {
  check('@strudel/tonal loaded', false);
}

// 4. node-web-audio-api
const require = createRequire(import.meta.url);
try {
  const nwa = require('node-web-audio-api');
  check('node-web-audio-api (OfflineAudioContext)', !!nwa.OfflineAudioContext);
} catch (e) {
  check(`node-web-audio-api: ${e.message}`, false);
}

// 5. Samples
const samplesDir = resolve(root, 'samples');
check('Samples directory exists', existsSync(samplesDir));
if (existsSync(samplesDir)) {
  const dirs = readdirSync(samplesDir).filter(d => {
    try { return readdirSync(resolve(samplesDir, d)).some(f => f.endsWith('.wav')); }
    catch { return false; }
  });
  check(`Sample sets loaded (${dirs.length} dirs, need ≥5)`, dirs.length >= 5);
  check('bd (bass drum) samples present', dirs.includes('bd'));
  check('sd (snare) samples present', dirs.includes('sd'));
  check('hh (hihat) samples present', dirs.includes('hh'));
}

// 6. Composition files
const compsDir = resolve(root, 'assets/compositions');
if (existsSync(compsDir)) {
  const comps = readdirSync(compsDir).filter(f => f.endsWith('.js'));
  check(`Compositions found (${comps.length} files, need ≥5)`, comps.length >= 5);
}

// 7. Discord voice deps (optional)
try {
  await import('@discordjs/voice');
  check('@discordjs/voice (VC streaming)', true);
} catch {
  check('@discordjs/voice (VC streaming, optional)', false);
}

console.log(`\n${passed} passed, ${failed} failed`);
process.exit(failed > 0 ? 1 : 0);
```

### src/runtime/synth.mjs

```
// synth.mjs — Minimal software synthesizer for Strudel pattern events
// Renders pattern haps to PCM audio without any browser/WebAudio dependency.
// Supports oscillator synthesis AND sample playback from WAV files.

import { readFileSync, readdirSync, existsSync } from "node:fs";
import path from "node:path";

const TWO_PI = Math.PI * 2;

// ──────────────────────────────────────────────────
// Sample loading — reads WAV files from samples/ dir
// ──────────────────────────────────────────────────

const sampleCache = new Map();  // "bd:0" → Float32Array

/**
 * Load all WAV samples from a samples directory.
 * Structure: samplesDir/<name>/<files>.wav
 * Each dir becomes a sample bank (bd, sd, hh, etc.)
 */
export function loadSamples(samplesDir) {
  if (!existsSync(samplesDir)) return;
  for (const dir of readdirSync(samplesDir, { withFileTypes: true })) {
    if (!dir.isDirectory()) continue;
    const bankPath = path.join(samplesDir, dir.name);
    const files = readdirSync(bankPath)
      .filter(f => /\.wav$/i.test(f))
      .sort();
    files.forEach((f, idx) => {
      const key = `${dir.name}:${idx}`;
      try {
        sampleCache.set(key, readWavPcm(path.join(bankPath, f)));
      } catch { /* skip unreadable files */ }
    });
  }
  const banks = new Set([...sampleCache.keys()].map(k => k.split(':')[0]));
  console.error(`  Samples loaded: ${sampleCache.size} files in ${banks.size} banks`);
}

/**
 * Read a WAV file and return mono Float32Array of samples.
 * Supports 16-bit and 24-bit PCM.
 */
function readWavPcm(filePath) {
  const buf = readFileSync(filePath);
  // Find 'fmt ' chunk
  let fmtOffset = buf.indexOf('fmt ', 0, 'ascii');
  if (fmtOffset < 0) throw new Error('No fmt chunk');
  fmtOffset += 4; // skip 'fmt '
  const fmtSize = buf.readUInt32LE(fmtOffset); fmtOffset += 4;
  const audioFormat = buf.readUInt16LE(fmtOffset);
  const numChannels = buf.readUInt16LE(fmtOffset + 2);
  const sampleRate = buf.readUInt32LE(fmtOffset + 4);
  const bitsPerSample = buf.readUInt16LE(fmtOffset + 14);

  if (audioFormat !== 1) throw new Error(`Unsupported format: ${audioFormat}`);

  // Find 'data' chunk
  let dataOffset = buf.indexOf('data', fmtOffset, 'ascii');
  if (dataOffset < 0) throw new Error('No data chunk');
  dataOffset += 4; // skip 'data'
  const dataSize = buf.readUInt32LE(dataOffset); dataOffset += 4;

  const bytesPerSample = bitsPerSample / 8;
  const numSamples = Math.floor(dataSize / (bytesPerSample * numChannels));
  const pcm = new Float32Array(numSamples);

  for (let i = 0; i < numSamples; i++) {
    const offset = dataOffset + i * numChannels * bytesPerSample;
    // Read first channel only (mono mixdown)
    if (bitsPerSample === 16) {
      pcm[i] = buf.readInt16LE(offset) / 32768;
    } else if (bitsPerSample === 24) {
      const val = buf.readUIntLE(offset, 3);
      pcm[i] = (val > 0x7fffff ? val - 0x1000000 : val) / 8388608;
    } else if (bitsPerSample === 8) {
      pcm[i] = (buf.readUInt8(offset) - 128) / 128;
    }
  }
  return pcm;
}

/**
 * Get a sample by bank name and index (n).
 * Returns Float32Array or null.
 */
function getSample(bankName, n = 0) {
  const key = `${bankName}:${n}`;
  if (sampleCache.has(key)) return sampleCache.get(key);
  // Try index 0 if requested index doesn't exist
  const fallback = `${bankName}:0`;
  return sampleCache.get(fallback) ?? null;
}

/** Check if a name is a known oscillator type */
function isOscillator(name) {
  return name in oscillators;
}

/**
 * Convert a note name or MIDI number to frequency in Hz.
 */
export function noteToFreq(note) {
  if (typeof note === 'number') {
    return 440 * Math.pow(2, (note - 69) / 12);
  }
  if (typeof note === 'string') {
    const match = note.match(/^([a-gA-G])([#b]?)(\d+)$/);
    if (!match) return 440;
    const names = { c: 0, d: 2, e: 4, f: 5, g: 7, a: 9, b: 11 };
    let semitone = names[match[1].toLowerCase()] ?? 0;
    if (match[2] === '#') semitone += 1;
    if (match[2] === 'b') semitone -= 1;
    const octave = parseInt(match[3], 10);
    const midi = (octave + 1) * 12 + semitone;
    return 440 * Math.pow(2, (midi - 69) / 12);
  }
  return 440;
}

/**
 * Oscillator functions: sample → [-1, 1]
 */
const oscillators = {
  sine: (phase) => Math.sin(TWO_PI * phase),
  square: (phase) => (phase % 1) < 0.5 ? 1 : -1,
  sawtooth: (phase) => 2 * (phase % 1) - 1,
  triangle: (phase) => {
    const p = phase % 1;
    return p < 0.5 ? 4 * p - 1 : 3 - 4 * p;
  },
};

/**
 * Simple ADSR envelope.
 */
function envelope(t, duration, attack = 0.01, decay = 0.1, sustain = 0.7, release = 0.05) {
  if (t < 0) return 0;
  if (t < attack) return t / attack;
  if (t < attack + decay) return 1 - (1 - sustain) * ((t - attack) / decay);
  if (t < duration - release) return sustain;
  if (t < duration) return sustain * (1 - (t - (duration - release)) / release);
  return 0;
}

/**
 * Simple low-pass filter (one-pole IIR).
 */
function lpfCoeff(cutoffHz, sampleRate) {
  const dt = 1 / sampleRate;
  const rc = 1 / (TWO_PI * cutoffHz);
  return dt / (rc + dt);
}

/**
 * Extract haps (events) from a Strudel pattern for a given time span.
 */
export function queryPattern(pattern, startCycle, endCycle) {
  const haps = [];
  try {
    // Strudel Pattern.queryArc returns haps
    const result = pattern.queryArc(startCycle, endCycle);
    if (Array.isArray(result)) {
      return result;
    }
    // Some versions return an iterator
    if (result && typeof result[Symbol.iterator] === 'function') {
      for (const hap of result) {
        haps.push(hap);
      }
    }
  } catch (e) {
    // Fallback: try firstCycle/lastCycle
    try {
      for (let c = Math.floor(startCycle); c < Math.ceil(endCycle); c++) {
        const cycleHaps = pattern.firstCycle?.(c) ?? [];
        haps.push(...cycleHaps);
      }
    } catch {
      // Pattern may not support this query method
    }
  }
  return haps;
}

/**
 * Render a set of haps to stereo PCM float arrays.
 *
 * @param {Array} haps - Strudel hap objects with .whole, .value
 * @param {number} durationSec - Total duration in seconds
 * @param {number} sampleRate - Sample rate (default 44100)
 * @returns {[Float32Array, Float32Array]} - [left, right] channels
 */
export function renderHapsToAudio(haps, durationSec, sampleRate = 44100) {
  const numSamples = Math.ceil(durationSec * sampleRate);
  const left = new Float32Array(numSamples);
  const right = new Float32Array(numSamples);

  for (const hap of haps) {
    if (!hap?.whole) continue;

    const value = hap.value ?? {};
    const startSec = Number(hap.whole.begin) * durationSec / (Number(hap.whole.end) > 0 ? Number(hap.whole.end) : 1);
    const endSec = Number(hap.whole.end) * durationSec / (Number(hap.whole.end) > 0 ? Number(hap.whole.end) : 1);

    const hapStartSec = hap._renderStart ?? startSec;
    const hapEndSec = hap._renderEnd ?? endSec;
    const hapDuration = hapEndSec - hapStartSec;
    if (hapDuration <= 0) continue;

    // Extract common parameters
    const gain = value.gain ?? 0.3;
    const pan = value.pan ?? 0.5;
    const cutoff = value.lpf ?? value.cutoff ?? 20000;
    const hpf = value.hpf ?? 0;
    const sName = value.s ?? value.wave ?? 'sine';
    const sampleN = value.n ?? 0;

    const startSample = Math.max(0, Math.floor(hapStartSec * sampleRate));
    const panL = Math.cos(pan * Math.PI / 2);
    const panR = Math.sin(pan * Math.PI / 2);

    // Route: sample playback vs oscillator synthesis
    if (!isOscillator(sName) && !value.note && !value.freq) {
      // ── SAMPLE PLAYBACK ──
      const pcm = getSample(sName, sampleN);
      if (!pcm) continue;  // unknown sample, skip silently

      const sampleLen = pcm.length;
      const endSampleIdx = Math.min(numSamples, startSample + sampleLen);

      const alpha = lpfCoeff(Math.min(cutoff, sampleRate / 2), sampleRate);
      const hpfAlpha = hpf > 0 ? lpfCoeff(Math.min(hpf, sampleRate / 2), sampleRate) : 0;
      let filteredL = 0, filteredR = 0;
      let hpPrevL = 0, hpPrevR = 0;

      for (let i = startSample; i < endSampleIdx; i++) {
        const srcIdx = i - startSample;
        const raw = pcm[srcIdx] * gain;

        // LPF
        filteredL = filteredL + alpha * (raw * panL - filteredL);
        filteredR = filteredR + alpha * (raw * panR - filteredR);

        // Optional HPF (one-pole)
        if (hpf > 0) {
          const outL = filteredL - hpPrevL; hpPrevL = filteredL; filteredL = outL;
          const outR = filteredR - hpPrevR; hpPrevR = filteredR; filteredR = outR;
        }

        left[i] += filteredL;
        right[i] += filteredR;
      }
    } else {
      // ── OSCILLATOR SYNTHESIS ──
      const oscName = isOscillator(sName) ? sName : 'sine';
      const oscFn = oscillators[oscName];
      const freq = value.freq ?? noteToFreq(value.note ?? value.n ?? 60);
      const attack = value.attack ?? 0.01;
      const decay = value.decay ?? 0.1;
      const sustain = value.sustain ?? 0.7;
      const release = value.release ?? 0.05;

      const endSampleIdx = Math.min(numSamples, Math.ceil(hapEndSec * sampleRate));

      const alpha = lpfCoeff(Math.min(cutoff, sampleRate / 2), sampleRate);
      const hpfAlpha = hpf > 0 ? lpfCoeff(Math.min(hpf, sampleRate / 2), sampleRate) : 0;
      let filteredL = 0, filteredR = 0;
      let hpPrevL = 0, hpPrevR = 0;
      let phase = 0;
      const phaseInc = freq / sampleRate;

      for (let i = startSample; i < endSampleIdx; i++) {
        const t = (i - startSample) / sampleRate;
        const env = envelope(t, hapDuration, attack, decay, sustain, release);
        const raw = oscFn(phase) * env * gain;
        phase += phaseInc;

        // LPF
        filteredL = filteredL + alpha * (raw * panL - filteredL);
        filteredR = filteredR + alpha * (raw * panR - filteredR);

        // Optional HPF
        if (hpf > 0) {
          const outL = filteredL - hpPrevL; hpPrevL = filteredL; filteredL = outL;
          const outR = filteredR - hpPrevR; hpPrevR = filteredR; filteredR = outR;
        }

        left[i] += filteredL;
        right[i] += filteredR;
      }
    }
  }

  // Soft clip to prevent clipping
  for (let i = 0; i < numSamples; i++) {
    left[i] = Math.tanh(left[i]);
    right[i] = Math.tanh(right[i]);
  }

  return [left, right];
}
```

### src/stream/pipe-to-vc.mjs

```
#!/usr/bin/env node

import { createWriteStream, existsSync } from "node:fs";
import { spawn } from "node:child_process";
import process from "node:process";

function usage() {
  console.error("Usage: node src/stream/pipe-to-vc.mjs <input.wav> [bridge-endpoint] [--file]");
}

const rawArgs = process.argv.slice(2);
const fileOutput = rawArgs.includes("--file");
const args = rawArgs.filter((arg) => arg !== "--file");
const inputWav = args[0];
const bridgeEndpoint = args[1] || process.env.DISCORD_VC_BRIDGE_ENDPOINT;

if (!inputWav) {
  usage();
  process.exit(1);
}

if (!existsSync(inputWav)) {
  console.error(`Input WAV not found: ${inputWav}`);
  process.exit(1);
}

if (bridgeEndpoint) {
  console.error(`Bridge endpoint: ${bridgeEndpoint}`);
}

const ffmpegArgs = [
  "-i",
  inputWav,
  "-c:a",
  "libopus",
  "-b:a",
  "128k",
  "-ar",
  "48000",
  "-f",
  "opus",
  "pipe:1",
];

const ffmpeg = spawn("ffmpeg", ffmpegArgs, {
  stdio: ["ignore", "pipe", "inherit"],
});

if (fileOutput) {
  const out = createWriteStream("output.opus");
  ffmpeg.stdout.pipe(out);
  out.on("finish", () => {
    console.error("Wrote output.opus");
  });
} else {
  ffmpeg.stdout.pipe(process.stdout);
}

ffmpeg.on("error", (error) => {
  console.error(`Failed to launch ffmpeg: ${error.message}`);
  process.exit(1);
});

ffmpeg.on("close", (code) => {
  process.exit(code ?? 1);
});

```

