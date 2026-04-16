---
name: Her Voice
description: "Give your agent a voice. Use when the user wants the agent to speak, read aloud, or have voice responses."
metadata:
  openclaw:
    emoji: "🎙️"
    requires:
      bins: ["python3", "espeak-ng"]
---

# Her Voice 🎙️

**Give your agent a voice.** Audio responses powered by Kokoro TTS — a compact, naturally expressive model running entirely on-device.

### ✨ Features  

Highly optimized response time thanks to on-the-fly audio streaming technology. 100% free, no API keys required. Inspired by Samantha and Sky.  

- **⚡ On-the-fly Streaming** — Audio plays as it generates, very low latency
- **👄 The Voice of an angel** — Cutting-edge local text-to-speech model Kokoro TTS
- **🧠 TTS Daemon** — Keep the model warm in RAM for instant responses (can be disabled to save RAM)
- **🖥️ Persist Mode** — Drag & drop audio, paste text, use as a voice station
- **🔧 Fully Configurable** — Voice, speed, visualizer, notification sounds
- **🍎 MLX + PyTorch** — Native Metal acceleration on Apple Silicon, PyTorch fallback everywhere else
- **🎨 Real-time Visualizer** — Floating 60fps LED bars that react to speech (macOS only)

## First-Run Setup

```bash
python3 SKILL_DIR/scripts/setup.py
```

> **Note:** `SKILL_DIR` is the root directory of this skill — the agent resolves it automatically when running commands.

The setup wizard will:
1. Detect platform and select TTS engine (MLX on Apple Silicon, PyTorch elsewhere)
2. Find or install the appropriate TTS backend (mlx-audio or kokoro)
3. Install `espeak-ng` (Homebrew on macOS, apt on Linux)
4. Patch espeak loader if needed (macOS compatibility)
5. Compile the native visualizer binary (macOS only)
6. Download the Kokoro model
7. Create config at `~/.her-voice/config.json`

Check status anytime:
```bash
python3 SKILL_DIR/scripts/setup.py status
```

### Post-Setup: Names & Pronunciation

After setup, configure the agent and user names:
```bash
python3 SKILL_DIR/scripts/config.py set agent_name "Jackie"
python3 SKILL_DIR/scripts/config.py set user_name "Matúš"
python3 SKILL_DIR/scripts/config.py set user_name_tts "Mah-toosh"
```

**TTS pronunciation tip:** If the user's name is non-English, figure out a phonetic English spelling that Kokoro will pronounce correctly. Store it in `user_name_tts` and use that spelling whenever speaking the name aloud. The real name stays in `user_name` for display purposes.

## Speaking Text

```bash
# Basic usage
python3 SKILL_DIR/scripts/speak.py "Hello, world!"

# Skip visualizer for this call
python3 SKILL_DIR/scripts/speak.py --no-viz "Quick note"

# Save to file instead of playing
python3 SKILL_DIR/scripts/speak.py --save /tmp/output.wav "Save this"

# Override voice or speed
python3 SKILL_DIR/scripts/speak.py --voice af_bella --speed 1.2 "Faster!"

# Pipe text from stdin
echo "Piped text" | python3 SKILL_DIR/scripts/speak.py
```

### Options

| Flag | Description |
|------|-------------|
| `--no-viz` | Skip the visualizer for this call |
| `--persist` | Keep visualizer open after playback ends |
| `--save PATH` | Save audio to WAV file instead of playing |
| `--voice NAME` | Override the configured voice |
| `--speed N` | Override the configured speed multiplier |
| `--mode MODE` | Override visualizer mode (`v2` or `classic`) |

## Agent Workflow

When the user wants voice responses:

1. **Check voice mode** — is voice enabled or did the user ask for it?
2. **Play notification sound** (instant feedback while TTS generates):
   ```bash
   afplay /System/Library/Sounds/Blow.aiff &
   ```
3. **Speak the response:**
   ```bash
   python3 SKILL_DIR/scripts/speak.py "Response text here"
   ```
4. **Always provide text alongside voice** — accessibility matters.

### Notification Sound

The notification sound plays instantly (~0.1s) while TTS generates (~0.3-3s). This gives the user immediate feedback that the agent is responding.

Configure in `~/.her-voice/config.json`:
```json
{
  "notification_sound": {
    "enabled": true,
    "sound": "Blow"
  }
}
```

Available macOS sounds: `Blow`, `Bottle`, `Frog`, `Funk`, `Glass`, `Hero`, `Morse`, `Ping`, `Pop`, `Purr`, `Sosumi`, `Submarine`, `Tink`. Located in `/System/Library/Sounds/`.

## TTS Daemon

The daemon keeps the Kokoro model warm in RAM, eliminating ~1.1s of startup overhead per call.

The daemon auto-resolves the mlx-audio venv — no need to find the venv Python manually.

```bash
# Start (persists in background)
nohup python3 SKILL_DIR/scripts/daemon.py start > /tmp/her-voice-daemon.log 2>&1 & disown

# Status
python3 SKILL_DIR/scripts/daemon.py status

# Stop
python3 SKILL_DIR/scripts/daemon.py stop

# Restart
python3 SKILL_DIR/scripts/daemon.py restart
```

`speak.py` auto-detects the daemon: uses it if available, falls back to direct model loading.

**The daemon is optional.** Without it, speech still works — just ~1s slower per call as the model loads each time. Skip the daemon to save ~2.3GB RAM.

**Note:** The daemon writes its PID file and socket after the model is fully loaded and ready to accept connections. They live in `~/.her-voice/` with restricted permissions (owner-only access). The daemon won't survive a reboot — start it again after restart if needed.

## Visualizer

A floating overlay with three animated LED bars that react to speech in real-time. 60fps, native macOS (Cocoa + AVFoundation). **macOS only** — on other platforms, audio plays without the visualizer.

### Modes
- **v2** (default) — Three-tier pure red, center raw amplitude, sides with lag
- **classic** — Original smooth gradient look

### Controls
| Key | Action |
|-----|--------|
| ESC | Quit |
| Space | Pause/Resume (file mode) |
| ← → | Seek ±5s (file mode) |
| ⌘V | Paste text to speak (persist mode) |

### Persist Mode
Keep the visualizer on screen between playbacks. Use as a standalone voice station:
```bash
# Launch in persist mode (stays open, idle breathing animation)
~/.her-voice/bin/her-voice-viz --persist

# Stream mode + persist (stays open after speech ends)
python3 SKILL_DIR/scripts/speak.py --persist "Hello!"
```

In persist mode:
- **Drag & drop** audio files (.wav, .mp3, .aiff, .m4a) onto the visualizer to play them
- **⌘V** pastes clipboard text → streams directly from TTS daemon with full visualizer animation
- **Idle breathing** — subtle center bar pulse when waiting for input

### Standalone Usage
```bash
# Play a file with visualizer
~/.her-voice/bin/her-voice-viz --audio /path/to/file.wav

# Demo mode (simulated audio)
~/.her-voice/bin/her-voice-viz --demo

# Stream raw PCM
cat audio.raw | ~/.her-voice/bin/her-voice-viz --stream --sample-rate 24000
```

### Disable Visualizer
```bash
python3 SKILL_DIR/scripts/config.py set visualizer.enabled false
```

## Configuration

Config file: `~/.her-voice/config.json`

```bash
# View all settings
python3 SKILL_DIR/scripts/config.py status

# Get a value
python3 SKILL_DIR/scripts/config.py get voice

# Set a value (dot notation for nested keys)
python3 SKILL_DIR/scripts/config.py set speed 1.1
python3 SKILL_DIR/scripts/config.py set visualizer.mode classic
```

### Key Settings

| Key | Default | Description |
|-----|---------|-------------|
| `agent_name` | `""` | Agent's name (e.g. "Jackie") |
| `user_name` | `""` | User's real name |
| `user_name_tts` | `""` | Phonetic spelling for TTS (e.g. "Mah-toosh" for Matúš) |
| `voice` | `af_heart` | Base voice name |
| `voice_blend` | `{af_heart: 0.6, af_sky: 0.4}` | Voice blend weights |
| `speed` | `1.05` | Speech speed multiplier |
| `language` | `en` | Language code |
| `tts_engine` | `auto` | TTS engine: `auto`, `mlx`, or `pytorch` |
| `model` | `mlx-community/Kokoro-82M-bf16` | Model identifier (MLX) |
| `visualizer.enabled` | `true` | Show visualizer overlay |
| `visualizer.mode` | `v2` | Animation mode (v2/classic) |
| `visualizer.remember_position` | `true` | Save window position between sessions |
| `notification_sound.enabled` | `true` | Play sound before speaking |
| `notification_sound.sound` | `Blow` | macOS system sound name |
| `daemon.auto_start` | `true` | Advisory flag only — the daemon never self-starts. When `true`, the agent should start it on first voice use (saves ~1s/call, costs ~2.3GB RAM) |
| `daemon.socket_path` | `~/.her-voice/tts.sock` | Unix socket path |

## Voice Selection  

### Voice Blending  

Mix multiple voices for a unique sound. Configure `voice_blend` in config:
```json
{
  "voice_blend": {"af_heart": 0.6, "af_sky": 0.4}
}
```

The blended voice is stored as a `.safetensors` file in the model's voices directory (e.g., `af_heart_60_af_sky_40.safetensors`). Create it by running TTS once — `speak.py` looks for the pre-blended file automatically.

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| "mlx-audio not found" | Venv missing or broken | Run `setup.py` |
| "espeak-ng not found" | Phonemizer missing | `brew install espeak-ng` |
| Compilation failed | Xcode tools missing | `xcode-select --install` |
| "Model not found" | First run, no download | Run `setup.py` or speak once |
| Daemon "not running" | Crashed or rebooted | Start daemon again |
| No sound output | macOS audio permissions | Check System Settings → Sound → Output |
| Visualizer not showing | Binary not compiled | Run `setup.py` |
| "kokoro not found" | PyTorch venv missing | Run `setup.py` |
| PyTorch CUDA error | GPU driver mismatch | `pip install torch --force-reinstall` in kokoro venv |
| "soundfile not found" | Missing dependency | `pip install soundfile` in kokoro venv |

## Requirements

- **macOS + Apple Silicon** recommended for best experience (MLX engine + visualizer + notification sounds)
- **Linux/Intel Mac** supported via PyTorch Kokoro engine (no visualizer)
- **Windows** is not supported
- Xcode Command Line Tools for visualizer on macOS (`xcode-select --install`)
- `espeak-ng` for phonemization (`brew install espeak-ng` on macOS, `apt install espeak-ng` on Linux)
- ~500MB disk (model + venv)
- ~2.3GB RAM when daemon is running

## Uninstall

Remove all Her Voice data (config, venvs, compiled binary, daemon state):
```bash
python3 SKILL_DIR/scripts/daemon.py stop
rm -rf ~/.her-voice
```

## How It Works

1. **Kokoro 82M** — A compact neural TTS model with two backends: **MLX** (Apple's framework for native Metal GPU acceleration on Apple Silicon) and **PyTorch** (works everywhere). The engine is auto-detected based on platform, or can be forced via the `tts_engine` config option (`auto`, `mlx`, or `pytorch`)
2. **Streaming** — Audio generates and plays simultaneously. First sound in ~0.3s (with daemon) vs ~3s batch
3. **Visualizer** — Native macOS app (Swift/Cocoa) reads raw PCM from stdin, plays via AVAudioEngine with real-time amplitude metering
4. **Daemon** — Unix socket server holding the model in RAM. Eliminates Python import + model load overhead on every call

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 1.0.2 (2026-02-15)

### Security
- Move daemon socket and PID file from `/tmp/` to `~/.her-voice/` — prevents local symlink attacks and unauthorized access
- Set restrictive permissions on config directory (`0700`), config file (`0600`), socket (`0600`), and PID file (`0600`)
- Add max message size limit (1MB) to daemon protocol — prevents memory exhaustion via oversized requests
- Add chunk size validation (100MB) on both client and visualizer — prevents allocation bombs from malicious responses
- Validate `os.execv` target paths — ensure resolved Python is a real interpreter inside a valid venv (`pyvenv.cfg` check)
- Refuse to follow symlinks for socket and PID file paths in daemon startup
- Escape regex metacharacters in visualizer binary path before passing to `pgrep`
- Replace `strcpy` with bounded `strlcpy` in Swift socket code — prevents potential buffer overflow
- Bound stdin read to 10MB in `speak.py`
- Read daemon socket path from config in Swift visualizer instead of hardcoding `/tmp/`
- Add 30s client timeout on daemon connections — prevents connection starvation from hung clients
- Add 500MB total audio memory cap in Swift visualizer — prevents unbounded allocation from rogue responses
- Add `atexit` cleanup for temp files in `speak.py` — prevents temp file leaks on unexpected exit
- Handle corrupt PID files gracefully — prevents crashes on malformed data

### Code Quality
- Centralize language-to-Kokoro code mapping (`LANG_MAP`) in `config.py` — eliminates triple duplication across Python files
- Add type hints to all Python function signatures
- Replace fragile `enumerate` + tuple unpacking with direct iteration in PyTorch generator handling
- Use `copy.deepcopy` instead of `json.loads(json.dumps(...))` for config deep copy
- Narrow `except Exception` to specific exceptions in `resolve_pytorch_voice` — log warning instead of silent fallback
- Guard `pgrep` PID parsing against `ValueError` from unexpected output
- Extract PID file reading into `_read_pid` helper with consistent error handling
- Fix misleading "Trying apt install" message in `check_espeak` on Linux
- Sync Swift language map with canonical `LANG_MAP` (add `zh`, `ko` entries)

### Documentation
- Explain `SKILL_DIR` placeholder used in code examples
- Add uninstall instructions
- Explicitly state Windows is not supported
- Explain voice quality rating scale
- Add PyTorch-specific errors to troubleshooting table
- Clarify `daemon.auto_start` is advisory-only — the daemon never self-starts

## 1.0.1 (2026-02-15)
- Rewrote and condensed documentation in SKILL.md for improved clarity and focus.
- Simplified the description to highlight key use cases and features.
- Core functionality and configuration details remain unchanged.
- No new features or breaking changes introduced in this version.

## 1.0.0 (2026-02-15)
- Initial release
- Streaming TTS via Kokoro 82M — MLX (Apple Silicon) + PyTorch (everywhere else)
- Real-time audio visualizer (60fps, native macOS, Cocoa + AVFoundation)
- Persist mode: visualizer stays on screen, drag-and-drop audio playback
- ⌘V paste-to-speak: streams directly from TTS daemon with full visualizer animation
- TTS daemon for persistent model warmth (~1s faster per call, optional)
- Smart setup wizard with cross-platform detection
- Configurable: voice, speed, visualizer, notification sound, daemon
- Voice blending support (mix multiple Kokoro voices)
- Default blend: 60% af_heart + 40% af_sky @ 1.05x speed
- Window position remembered between sessions
- User name pronunciation config for non-English names


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "matusvojtek",
  "slug": "her-voice",
  "displayName": "Her Voice",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771193947351,
    "commit": "https://github.com/openclaw/skills/commit/bf3898cb5c57abd871c78dc92fb4bf6084a72c27"
  },
  "history": []
}
```

### assets/HerVoice.swift

```swift
import Cocoa
import AVFoundation

enum AnimMode: String {
    case classic
    case v2
}

var animMode: AnimMode = .v2

class HerVoiceView: NSView {
    static let segCount = 18
    static let barWidths: [CGFloat] = [42, 46, 42]
    static let segH: CGFloat = 6
    static let segGap: CGFloat = 3
    static let barGap: CGFloat = 8
    static let bgCornerRadius: CGFloat = 16
    static let bgPadding: CGFloat = 14

    static let segStride: CGFloat = segH + segGap
    static let barH: CGFloat = CGFloat(segCount) * segStride - segGap
    static let totalW: CGFloat = barWidths.reduce(0, +) + barGap * CGFloat(barWidths.count - 1)
    static let bgW: CGFloat = totalW + bgPadding * 2

    static let progressH: CGFloat = 2
    static let progressGap: CGFloat = 6
    static let fullBgH: CGFloat = barH + bgPadding * 2 + progressGap + progressH

    static let bgColor = CGColor(red: 0, green: 0, blue: 0, alpha: 1.0)
    static let unlitColor = CGColor(red: 0.06, green: 0.005, blue: 0.002, alpha: 1.0)
    static let progressBgColor = CGColor(red: 0.12, green: 0.01, blue: 0.005, alpha: 1.0)
    static let progressFgColor = CGColor(red: 0.65, green: 0.04, blue: 0.02, alpha: 1.0)

    var levels: [CGFloat] = [0, 0, 0]
    var progress: CGFloat = 0

    // Callback for drag-and-drop
    var onFileDrop: ((URL) -> Void)?

    override init(frame: NSRect) {
        super.init(frame: frame)
        self.wantsLayer = true
        self.layer?.backgroundColor = CGColor.clear
        registerForDraggedTypes([.fileURL])
    }
    required init?(coder: NSCoder) { fatalError() }

    // MARK: - Drag and Drop

    private static let audioExtensions: Set<String> = ["wav", "mp3", "aiff", "aif", "m4a", "caf", "aac"]

    override func draggingEntered(_ sender: NSDraggingInfo) -> NSDragOperation {
        guard let urls = fileURLs(from: sender),
              urls.contains(where: { Self.audioExtensions.contains($0.pathExtension.lowercased()) }) else {
            return []
        }
        return .copy
    }

    override func performDragOperation(_ sender: NSDraggingInfo) -> Bool {
        guard let urls = fileURLs(from: sender) else { return false }
        if let audioURL = urls.first(where: { Self.audioExtensions.contains($0.pathExtension.lowercased()) }) {
            onFileDrop?(audioURL)
            return true
        }
        return false
    }

    private func fileURLs(from info: NSDraggingInfo) -> [URL]? {
        return info.draggingPasteboard.readObjects(forClasses: [NSURL.self], options: [
            .urlReadingFileURLsOnly: true
        ]) as? [URL]
    }

    override func draw(_ dirtyRect: NSRect) {
        guard let ctx = NSGraphicsContext.current?.cgContext else { return }
        ctx.clear(dirtyRect)

        let segH = HerVoiceView.segH
        let segStride = HerVoiceView.segStride
        let center = HerVoiceView.segCount / 2

        let bgX = (bounds.width - HerVoiceView.bgW) / 2
        let bgY = (bounds.height - HerVoiceView.fullBgH) / 2
        let bgRect = CGRect(x: bgX, y: bgY, width: HerVoiceView.bgW, height: HerVoiceView.fullBgH)
        let bgPath = CGPath(roundedRect: bgRect, cornerWidth: HerVoiceView.bgCornerRadius, cornerHeight: HerVoiceView.bgCornerRadius, transform: nil)
        ctx.setFillColor(HerVoiceView.bgColor)
        ctx.addPath(bgPath)
        ctx.fillPath()

        var barX = (bounds.width - HerVoiceView.totalW) / 2
        let barY = bgY + HerVoiceView.bgPadding + HerVoiceView.progressGap + HerVoiceView.progressH

        for (i, width) in HerVoiceView.barWidths.enumerated() {
            let spread = Int(levels[i] * CGFloat(center))

            for s in 0..<HerVoiceView.segCount {
                let segY = barY + CGFloat(s) * segStride
                let segRect = CGRect(x: barX, y: segY, width: width, height: segH)
                let distFromCenter = abs(s - center)

                if spread > 0 && distFromCenter <= spread {
                    if animMode == .v2 {
                        let ratio: CGFloat = CGFloat(distFromCenter) / CGFloat(spread)
                        let r: CGFloat
                        let g: CGFloat
                        let b: CGFloat
                        if ratio <= 0.55 {
                            r = 0.90; g = 0.0; b = 0.0
                        } else if ratio <= 0.80 {
                            r = 0.45; g = 0.0; b = 0.0
                        } else {
                            r = 0.18; g = 0.0; b = 0.0
                        }
                        ctx.setFillColor(CGColor(red: r, green: g, blue: b, alpha: 1.0))
                    } else {
                        let normalizedDist = center > 0 ? CGFloat(distFromCenter) / CGFloat(center) : 0
                        let fade = pow(1.0 - normalizedDist, 3.5)
                        ctx.setFillColor(CGColor(red: 0.80 * fade + 0.18, green: 0.03 * fade, blue: 0.01 * fade, alpha: 1.0))
                    }
                } else {
                    ctx.setFillColor(HerVoiceView.unlitColor)
                }

                ctx.fill(segRect)
            }
            barX += width + HerVoiceView.barGap
        }

        // Progress bar
        let progX = bgX + HerVoiceView.bgPadding
        let progY = bgY + HerVoiceView.bgPadding
        let progW = HerVoiceView.totalW
        let progRect = CGRect(x: progX, y: progY, width: progW, height: HerVoiceView.progressH)
        ctx.setFillColor(HerVoiceView.progressBgColor)
        ctx.fill(progRect)

        if progress > 0 {
            let fillRect = CGRect(x: progX, y: progY, width: progW * progress, height: HerVoiceView.progressH)
            ctx.setFillColor(HerVoiceView.progressFgColor)
            ctx.fill(fillRect)
        }
    }
}

// ===== Streaming Audio Engine =====

class StreamingAudioEngine {
    let engine = AVAudioEngine()
    let playerNode = AVAudioPlayerNode()
    let format: AVAudioFormat
    let samplesPerChunk: Int

    var currentAmplitude: Float = 0
    var stdinEOF = false
    var scheduledBuffers: Int = 0
    var completedBuffers: Int = 0
    let lock = NSLock()

    var isFinished: Bool {
        lock.lock()
        let done = stdinEOF && completedBuffers >= scheduledBuffers
        lock.unlock()
        return done
    }

    init(sampleRate: Double = 24000, channels: UInt32 = 1) {
        self.format = AVAudioFormat(commonFormat: .pcmFormatFloat32, sampleRate: sampleRate, channels: channels, interleaved: false)!
        self.samplesPerChunk = Int(sampleRate * 0.2)

        engine.attach(playerNode)
        engine.connect(playerNode, to: engine.mainMixerNode, format: format)

        let tapBufferSize = AVAudioFrameCount(sampleRate / 60.0)
        playerNode.installTap(onBus: 0, bufferSize: tapBufferSize, format: format) { [weak self] buffer, _ in
            guard let self = self else { return }
            let ptr = buffer.floatChannelData![0]
            let count = Int(buffer.frameLength)
            var sum: Float = 0
            for i in 0..<count {
                sum += ptr[i] * ptr[i]
            }
            let rms = sqrt(sum / max(Float(count), 1))
            self.currentAmplitude = rms
        }
    }

    func start() {
        do {
            try engine.start()
            playerNode.play()
        } catch {
            fputs("Error starting audio engine: \(error)\n", stderr)
            exit(1)
        }
    }

    func startReadingStdin() {
        DispatchQueue.global(qos: .userInitiated).async { [self] in
            let handle = FileHandle.standardInput
            let bytesPerSample = 4
            let chunkBytes = samplesPerChunk * bytesPerSample

            while true {
                let data = handle.readData(ofLength: chunkBytes)
                if data.isEmpty {
                    lock.lock()
                    stdinEOF = true
                    lock.unlock()
                    break
                }

                let sampleCount = data.count / bytesPerSample
                guard sampleCount > 0 else { continue }

                guard let buffer = AVAudioPCMBuffer(pcmFormat: format, frameCapacity: AVAudioFrameCount(sampleCount)) else { continue }
                buffer.frameLength = AVAudioFrameCount(sampleCount)

                data.withUnsafeBytes { rawBuf in
                    let src = rawBuf.bindMemory(to: Float.self)
                    let dst = buffer.floatChannelData![0]
                    for i in 0..<sampleCount {
                        dst[i] = src[i]
                    }
                }

                lock.lock()
                scheduledBuffers += 1
                lock.unlock()

                playerNode.scheduleBuffer(buffer) { [self] in
                    lock.lock()
                    completedBuffers += 1
                    lock.unlock()
                }
            }
        }
    }

    func stop() {
        playerNode.removeTap(onBus: 0)
        playerNode.stop()
        engine.stop()
    }
}

// ===== MAIN =====

var audioFile: String?
var simulate = false
var streamMode = false
var persistMode = false
var streamSampleRate: Double = 24000
var streamChannels: UInt32 = 1
var i = 1
while i < CommandLine.arguments.count {
    switch CommandLine.arguments[i] {
    case "--help", "-h":
        fputs("Usage: her-voice-viz [OPTIONS] [audio_file]\n", stderr)
        fputs("  --audio <file>     Audio file to play\n", stderr)
        fputs("  --stream           Read raw PCM float32 from stdin\n", stderr)
        fputs("  --sample-rate <hz> Sample rate for stream mode (default: 24000)\n", stderr)
        fputs("  --channels <n>     Channel count for stream mode (default: 1)\n", stderr)
        fputs("  --mode <mode>      Animation mode: v2 (default), classic\n", stderr)
        fputs("  --demo             Run with simulated audio\n", stderr)
        fputs("  --persist          Stay open after playback ends (idle breathing)\n", stderr)
        fputs("  ESC=quit  SPACE=pause  LEFT/RIGHT=seek 5s  Cmd+V=paste-to-speak\n", stderr)
        exit(0)
    case "--audio" where i + 1 < CommandLine.arguments.count:
        i += 1
        audioFile = CommandLine.arguments[i]
    case "--stream":
        streamMode = true
    case "--persist":
        persistMode = true
    case "--sample-rate" where i + 1 < CommandLine.arguments.count:
        i += 1
        streamSampleRate = Double(CommandLine.arguments[i]) ?? 24000
    case "--channels" where i + 1 < CommandLine.arguments.count:
        i += 1
        streamChannels = UInt32(CommandLine.arguments[i]) ?? 1
    case "--demo", "--simulate":
        simulate = true
    case "--mode" where i + 1 < CommandLine.arguments.count:
        i += 1
        if let mode = AnimMode(rawValue: CommandLine.arguments[i]) {
            animMode = mode
        } else {
            fputs("Unknown mode: \(CommandLine.arguments[i]). Use 'v2' or 'classic'.\n", stderr)
            exit(1)
        }
    default:
        if audioFile == nil && !CommandLine.arguments[i].hasPrefix("-") {
            audioFile = CommandLine.arguments[i]
        }
    }
    i += 1
}

let levelMultiplier: CGFloat = animMode == .v2 ? 1.6 : 2.2

let app = NSApplication.shared
app.setActivationPolicy(.regular)

guard let screen = NSScreen.main else { exit(1) }
let winW: CGFloat = HerVoiceView.bgW + 4
let winH: CGFloat = HerVoiceView.fullBgH + 4

// Restore saved position or use default (top center)
let defaults = UserDefaults.standard
let savedX = defaults.double(forKey: "herVoiceWindowX")
let savedY = defaults.double(forKey: "herVoiceWindowY")
let hasSavedPosition = defaults.bool(forKey: "herVoiceHasPosition")

let initialRect: NSRect
if hasSavedPosition {
    initialRect = NSRect(x: savedX, y: savedY, width: winW, height: winH)
} else {
    initialRect = NSRect(x: (screen.frame.width - winW)/2, y: screen.frame.height - winH - 5, width: winW, height: winH)
}

class KeyableWindow: NSWindow {
    override var canBecomeKey: Bool { true }
    override var canBecomeMain: Bool { true }
}

let win = KeyableWindow(
    contentRect: initialRect,
    styleMask: [.borderless], backing: .buffered, defer: false
)
win.isOpaque = false
win.backgroundColor = .clear
win.level = .floating
win.hasShadow = false
win.isMovableByWindowBackground = true
win.collectionBehavior = [.canJoinAllSpaces, .fullScreenAuxiliary]

let voiceView = HerVoiceView(frame: NSRect(x: 0, y: 0, width: winW, height: winH))
win.contentView = voiceView
win.makeKeyAndOrderFront(nil)

var player: AVAudioPlayer?
var isPaused = false
var hasFinished = false
var isIdle = false  // persist mode: currently idle, showing breathing animation
var streamEngine: StreamingAudioEngine?
var breathPhase: Double = 0  // for idle breathing animation
var flashTimer: Double = 0   // for paste visual feedback

// Helper: load and play an audio file with visualization
func playAudioFile(_ url: URL) {
    // Stop any current playback
    player?.stop()
    streamEngine?.stop()
    streamEngine = nil

    do {
        let p = try AVAudioPlayer(contentsOf: url)
        p.isMeteringEnabled = true
        p.prepareToPlay()
        p.play()
        player = p
        isPaused = false
        hasFinished = false
        isIdle = false
    } catch {
        fputs("Error loading audio: \(error)\n", stderr)
    }
}

// Wire up drag-and-drop
voiceView.onFileDrop = { url in
    playAudioFile(url)
}

if streamMode {
    let engine = StreamingAudioEngine(sampleRate: streamSampleRate, channels: streamChannels)
    engine.start()
    engine.startReadingStdin()
    streamEngine = engine
} else if let file = audioFile {
    playAudioFile(URL(fileURLWithPath: file))
} else if !simulate && persistMode {
    // Launched with just --persist: start idle immediately
    isIdle = true
}

var smoothedLevel: Float = 0
var smoothedOuter: Float = 0
var pulsePhase: Double = 0

func enterIdleState() {
    hasFinished = true
    isIdle = true
    voiceView.levels = [0, 0, 0]
    voiceView.progress = 0
    breathPhase = 0
    voiceView.needsDisplay = true
}

func handlePlaybackFinished() {
    if persistMode {
        enterIdleState()
    } else {
        hasFinished = true
        voiceView.levels = [0, 0, 0]
        voiceView.needsDisplay = true
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.5) { NSApp.terminate(nil) }
    }
}

func updateAnimation(_ tmr: Timer) {
    // Flash feedback for paste (decays quickly)
    if flashTimer > 0 {
        flashTimer -= 1.0 / 60.0
        if flashTimer > 0 {
            let flash = CGFloat(min(1.0, flashTimer * 4.0))
            voiceView.levels = [flash * 0.6, flash, flash * 0.6]
            voiceView.progress = 0
            voiceView.needsDisplay = true
            return
        }
    }

    // Idle breathing animation (persist mode)
    if isIdle {
        voiceView.levels = [0, 0, 0]
        voiceView.progress = 0
        voiceView.needsDisplay = true
        return
    }

    var peak: Float = 0

    if let eng = streamEngine {
        let amp = eng.currentAmplitude
        let db: Float = amp > 0 ? 20.0 * log10(amp) : -60.0
        let linear: Float = max(0, (db + 55) / 55)
        peak = linear * linear

        pulsePhase += 1.0 / 30.0
        voiceView.progress = 1.0

        if eng.isFinished && !hasFinished {
            eng.stop()
            streamEngine = nil
            handlePlaybackFinished()
            return
        }
    } else if let p = player {
        if p.isPlaying {
            p.updateMeters()
            let db: Float = p.averagePower(forChannel: 0)
            let linear: Float = max(0, (db + 55) / 55)
            peak = linear * linear
        } else if !isPaused && !hasFinished {
            handlePlaybackFinished()
            return
        }
    } else if simulate {
        let t: Float = Float(CACurrentMediaTime())
        let e1: Float = sin(t * 2.8) * 0.35
        let e2: Float = sin(t * 1.3) * 0.3
        let e3: Float = sin(t * 4.7) * 0.15
        let envelope: Float = max(0, e1 + e2 + e3 + 0.3)
        let d1: Float = sin(t * 13) * 0.25
        let d2: Float = sin(t * 19) * 0.15
        let d3: Float = sin(t * 8) * 0.2
        let detail: Float = d1 + d2 + d3 + 0.5
        peak = envelope * detail / 3.0
        if t > 10 {
            simulate = false
            handlePlaybackFinished()
            return
        }
    }

    if animMode == .v2 {
        smoothedLevel = peak
    } else {
        smoothedLevel = smoothedLevel * 0.2 + peak * 0.8
    }
    let centerLevel: CGFloat = CGFloat(min(Float(1.0), smoothedLevel * Float(levelMultiplier)))

    voiceView.levels[1] = centerLevel
    if animMode == .v2 {
        smoothedOuter = smoothedOuter * 0.2 + peak * 0.8
        let outerBase: CGFloat = CGFloat(min(Float(1.0), smoothedOuter * Float(levelMultiplier)))
        let outerScale: CGFloat = 0.70 + 0.30 * outerBase * outerBase
        voiceView.levels[0] = outerBase * outerScale
        voiceView.levels[2] = outerBase * outerScale
    } else {
        let outerScale: CGFloat = 1.0 - centerLevel * 0.35
        voiceView.levels[0] = centerLevel * outerScale
        voiceView.levels[2] = centerLevel * outerScale
    }

    if let p = player {
        let dur: TimeInterval = p.duration
        if dur > 0 {
            voiceView.progress = CGFloat(p.currentTime / dur)
        }
    }

    voiceView.needsDisplay = true
}

let timer = Timer(timeInterval: 1.0/60.0, repeats: true, block: updateAnimation)
RunLoop.main.add(timer, forMode: .common)

// Stream text from TTS daemon into visualizer
func streamFromDaemon(text: String) {
    // Read config for voice/speed/socket if available
    let home = FileManager.default.homeDirectoryForCurrentUser.path
    var socketPath = home + "/.her-voice/tts.sock"
    var voice = "af_heart"
    var speed: Double = 1.05
    var lang = "a"
    let configPath = home + "/.her-voice/config.json"
    if let data = FileManager.default.contents(atPath: configPath),
       let json = try? JSONSerialization.jsonObject(with: data) as? [String: Any] {
        if let v = json["voice"] as? String { voice = v }
        if let s = json["speed"] as? Double { speed = s }
        if let l = json["language"] as? String {
            // Mirrors LANG_MAP from scripts/config.py — keep in sync
            lang = ["en": "a", "en-us": "a", "en-gb": "b", "ja": "j", "zh": "z", "ko": "k"][l] ?? "a"
        }
        if let dp = json["daemon"] as? [String: Any], let sp = dp["socket_path"] as? String {
            socketPath = sp
        }
    }

    let fd = socket(AF_UNIX, SOCK_STREAM, 0)
    guard fd >= 0 else { return }

    var addr = sockaddr_un()
    addr.sun_family = sa_family_t(AF_UNIX)
    let maxSunPath = MemoryLayout.size(ofValue: addr.sun_path)
    guard socketPath.utf8.count < maxSunPath else {
        fputs("Socket path too long: \(socketPath)\n", stderr)
        close(fd)
        return
    }
    withUnsafeMutablePointer(to: &addr.sun_path) { ptr in
        socketPath.withCString { src in
            _ = strlcpy(UnsafeMutableRawPointer(ptr).assumingMemoryBound(to: CChar.self), src, maxSunPath)
        }
    }

    let connectResult = withUnsafePointer(to: &addr) { ptr in
        ptr.withMemoryRebound(to: sockaddr.self, capacity: 1) { sockPtr in
            Darwin.connect(fd, sockPtr, socklen_t(MemoryLayout<sockaddr_un>.size))
        }
    }
    guard connectResult == 0 else { close(fd); return }

    // Send request: 4-byte length + JSON
    let requestDict: [String: Any] = ["text": text, "voice": voice, "speed": speed, "lang": lang]
    guard let reqData = try? JSONSerialization.data(withJSONObject: requestDict) else { close(fd); return }
    var reqLen = UInt32(reqData.count).bigEndian
    _ = Darwin.send(fd, &reqLen, 4, 0)
    reqData.withUnsafeBytes { ptr in
        _ = Darwin.send(fd, ptr.baseAddress!, reqData.count, 0)
    }

    // Set up streaming engine on main thread
    DispatchQueue.main.sync {
        player?.stop()
        player = nil
        streamEngine?.stop()
        streamEngine = nil
        isIdle = false
        hasFinished = false

        let engine = StreamingAudioEngine(sampleRate: 24000, channels: 1)
        engine.start()
        streamEngine = engine
    }

    // Receive PCM chunks
    let maxTotalAudio = 500 * 1024 * 1024  // 500MB max total audio memory
    var totalReceived = 0
    while true {
        var headerBuf = [UInt8](repeating: 0, count: 4)
        var headerRead = 0
        while headerRead < 4 {
            let n = headerBuf.withUnsafeMutableBytes { ptr in
                Darwin.recv(fd, ptr.baseAddress! + headerRead, 4 - headerRead, 0)
            }
            if n <= 0 { close(fd); return }
            headerRead += n
        }

        let chunkLen = Int(UInt32(headerBuf[0]) << 24 | UInt32(headerBuf[1]) << 16 | UInt32(headerBuf[2]) << 8 | UInt32(headerBuf[3]))
        if chunkLen == 0 { break }  // End marker
        if chunkLen > 100 * 1024 * 1024 { close(fd); return }  // 100MB max chunk
        totalReceived += chunkLen
        if totalReceived > maxTotalAudio { close(fd); return }  // 500MB max total

        var chunkData = Data(count: chunkLen)
        var chunkRead = 0
        while chunkRead < chunkLen {
            let n = chunkData.withUnsafeMutableBytes { ptr in
                Darwin.recv(fd, ptr.baseAddress! + chunkRead, chunkLen - chunkRead, 0)
            }
            if n <= 0 { close(fd); return }
            chunkRead += n
        }

        // Feed PCM to streaming engine
        let sampleCount = chunkLen / 4
        guard sampleCount > 0, let eng = streamEngine else { continue }
        guard let buffer = AVAudioPCMBuffer(pcmFormat: eng.format, frameCapacity: AVAudioFrameCount(sampleCount)) else { continue }
        buffer.frameLength = AVAudioFrameCount(sampleCount)
        chunkData.withUnsafeBytes { rawBuf in
            let src = rawBuf.bindMemory(to: Float.self)
            let dst = buffer.floatChannelData![0]
            for i in 0..<sampleCount { dst[i] = src[i] }
        }
        eng.lock.lock()
        eng.scheduledBuffers += 1
        eng.lock.unlock()
        eng.playerNode.scheduleBuffer(buffer) {
            eng.lock.lock()
            eng.completedBuffers += 1
            eng.lock.unlock()
        }
    }

    close(fd)

    // Mark EOF
    streamEngine?.lock.lock()
    streamEngine?.stdinEOF = true
    streamEngine?.lock.unlock()
}

NSEvent.addLocalMonitorForEvents(matching: .keyDown) { event in
    switch event.keyCode {
    case 53: // ESC
        timer.invalidate()
        player?.stop()
        streamEngine?.stop()
        NSApp.terminate(nil)
        return nil
    case 49: // Spacebar
        if let p = player {
            if p.isPlaying {
                p.pause()
                isPaused = true
            } else {
                p.play()
                isPaused = false
            }
        }
        return nil
    case 123: // Left arrow
        if let p = player {
            p.currentTime = max(0, p.currentTime - 5)
        }
        return nil
    case 124: // Right arrow
        if let p = player {
            p.currentTime = min(p.duration, p.currentTime + 5)
        }
        return nil
    case 9: // V key
        // Cmd+V: paste text to speak
        if event.modifierFlags.contains(.command) {
            if let text = NSPasteboard.general.string(forType: .string), !text.isEmpty {
                flashTimer = 0.5
                let sanitized = text.replacingOccurrences(of: "\n", with: " ").trimmingCharacters(in: .whitespacesAndNewlines)
                // Stream from TTS daemon directly into visualizer
                DispatchQueue.global(qos: .userInitiated).async {
                    streamFromDaemon(text: sanitized)
                }
            }
            return nil
        }
        return event
    default:
        return event
    }
}

// Save window position periodically and on exit
func saveWindowPosition() {
    let frame = win.frame
    defaults.set(frame.origin.x, forKey: "herVoiceWindowX")
    defaults.set(frame.origin.y, forKey: "herVoiceWindowY")
    defaults.set(true, forKey: "herVoiceHasPosition")
}

// Save position every 2 seconds (catches drag moves)
let positionTimer = Timer(timeInterval: 2.0, repeats: true) { _ in
    saveWindowPosition()
}
RunLoop.main.add(positionTimer, forMode: .common)

// Save on exit
NotificationCenter.default.addObserver(
    forName: NSApplication.willTerminateNotification,
    object: nil, queue: .main
) { _ in
    let frame = win.frame
    defaults.set(frame.origin.x, forKey: "herVoiceWindowX")
    defaults.set(frame.origin.y, forKey: "herVoiceWindowY")
    defaults.set(true, forKey: "herVoiceHasPosition")
}

app.run()
```

### scripts/config.py

```python
#!/usr/bin/env python3
"""Her Voice — Configuration management and shared utilities."""

import copy
import json
import os
import sys
from typing import Any, Optional

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.expanduser("~/.her-voice")
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")

KNOWN_MLX_VENVS = [
    os.path.expanduser("~/.her-voice/mlx-audio-venv"),
    os.path.expanduser("~/.openclaw/tools/mlx-audio/.venv"),
]

KNOWN_PYTORCH_VENVS = [
    os.path.expanduser("~/.her-voice/kokoro-venv"),
    os.path.expanduser("~/.openclaw/tools/kokoro/.venv"),
]

# Canonical language -> Kokoro lang code mapping (also mirrored in HerVoice.swift)
LANG_MAP: dict[str, str] = {
    "en": "a", "en-us": "a", "en-gb": "b",
    "ja": "j", "zh": "z", "ko": "k",
}

DEFAULT_CONFIG: dict[str, Any] = {
    "agent_name": "",
    "user_name": "",
    "user_name_tts": "",
    "voice": "af_heart",
    "voice_blend": {"af_heart": 0.6, "af_sky": 0.4},
    "speed": 1.05,
    "language": "en",
    "tts_engine": "auto",  # "auto", "mlx", or "pytorch"
    "model": "mlx-community/Kokoro-82M-bf16",
    "visualizer": {
        "enabled": True,
        "mode": "v2",
        "fps": 60,
        "remember_position": True
    },
    "notification_sound": {
        "enabled": True,
        "sound": "Blow"
    },
    "daemon": {
        "auto_start": True,
        "socket_path": os.path.join(CONFIG_DIR, "tts.sock"),
        "pid_file": os.path.join(CONFIG_DIR, "tts.pid")
    },
    "paths": {
        "mlx_audio_venv": "",
        "visualizer_binary": "",
        "voices_dir": ""
    }
}


def find_venv(config: dict[str, Any], engine: str) -> Optional[str]:
    """Find the Python interpreter for the given engine."""
    if engine == "mlx":
        configured = config["paths"].get("mlx_audio_venv", "")
        if configured:
            python = os.path.join(configured, "bin", "python3")
            if os.path.exists(python):
                return python
        for venv in KNOWN_MLX_VENVS:
            python = os.path.join(venv, "bin", "python3")
            if os.path.exists(python):
                return python
    else:
        configured = config["paths"].get("kokoro_venv", "")
        if configured:
            python = os.path.join(configured, "bin", "python3")
            if os.path.exists(python):
                return python
        for venv in KNOWN_PYTORCH_VENVS:
            python = os.path.join(venv, "bin", "python3")
            if os.path.exists(python):
                return python
    return None


def _validate_venv_python(python: str) -> bool:
    """Validate that a venv Python path is safe to execute."""
    # Use abspath (not realpath) — venv pythons are symlinks to system Python
    abspath = os.path.abspath(python)
    if not os.path.basename(abspath).startswith("python"):
        return False
    bin_dir = os.path.dirname(abspath)
    if os.path.basename(bin_dir) not in ("bin", "Scripts"):
        return False
    venv_dir = os.path.dirname(bin_dir)
    if not os.path.exists(os.path.join(venv_dir, "pyvenv.cfg")):
        return False
    return True


def ensure_correct_python(config: dict[str, Any], engine: str) -> bool:
    """Re-exec with the correct venv Python if we're not already in it."""
    if engine == "mlx":
        try:
            import mlx_audio  # noqa: F401
            return True
        except ImportError:
            pass
    else:
        try:
            import kokoro  # noqa: F401
            return True
        except ImportError:
            pass

    python = find_venv(config, engine)
    if not python:
        print(f"Error: {'mlx-audio' if engine == 'mlx' else 'kokoro'} not found. Run setup first:", file=sys.stderr)
        print(f"  python3 {os.path.join(SKILL_DIR, 'scripts', 'setup.py')}", file=sys.stderr)
        sys.exit(1)

    if not _validate_venv_python(python):
        print(f"Error: resolved Python path failed validation: {python}", file=sys.stderr)
        print("Ensure the path points to a Python interpreter inside a valid venv.", file=sys.stderr)
        sys.exit(1)

    os.execv(python, [python] + sys.argv)


def detect_engine(config: dict[str, Any]) -> str:
    """Detect which TTS engine to use: 'mlx' or 'pytorch'."""
    engine = config.get("tts_engine", "auto")
    if engine in ("mlx", "pytorch"):
        return engine
    # Auto-detect
    try:
        import mlx_audio  # noqa: F401
        return "mlx"
    except ImportError:
        pass
    try:
        import kokoro  # noqa: F401
        return "pytorch"
    except ImportError:
        pass
    # Fallback: check platform
    import platform as _platform
    if _platform.system() == "Darwin" and _platform.machine() == "arm64":
        return "mlx"
    return "pytorch"


def resolve_voice(config: dict[str, Any], engine: Optional[str] = None) -> str:
    """Resolve voice path — check for blended voice file, fall back to base voice.
    For pytorch engine, returns voice name string (not a path)."""
    if engine is None:
        engine = config.get("tts_engine", "auto")
        if engine == "auto":
            engine = detect_engine(config)

    if engine == "pytorch":
        # PyTorch kokoro uses voice name strings, not .safetensors paths
        return config["voice"]

    voices_dir = config["paths"].get("voices_dir", "")
    blend = config.get("voice_blend", {})

    if blend and voices_dir:
        parts = []
        for name, weight in sorted(blend.items(), key=lambda x: -x[1]):
            parts.append(f"{name}_{int(weight * 100)}")
        blend_name = "_".join(parts) + ".safetensors"
        blend_path = os.path.join(voices_dir, blend_name)
        if os.path.exists(blend_path):
            return blend_path

    if voices_dir:
        base = os.path.join(voices_dir, f"{config['voice']}.safetensors")
        if os.path.exists(base):
            return base

    return config["voice"]


def load_config() -> dict[str, Any]:
    """Load config, returning defaults merged with saved values."""
    config = copy.deepcopy(DEFAULT_CONFIG)
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE) as f:
            saved = json.load(f)
        _deep_merge(config, saved)
    return config


def save_config(config: dict[str, Any]) -> None:
    """Save config to disk."""
    os.makedirs(CONFIG_DIR, mode=0o700, exist_ok=True)
    fd = os.open(CONFIG_FILE, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(config, f, indent=2)


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> None:
    """Merge override into base (in-place)."""
    for k, v in override.items():
        if k in base and isinstance(base[k], dict) and isinstance(v, dict):
            _deep_merge(base[k], v)
        else:
            base[k] = v


def get_value(config: dict[str, Any], key: str) -> Any:
    """Get a value using dot notation (e.g. 'visualizer.enabled')."""
    parts = key.split(".")
    obj = config
    for p in parts:
        if isinstance(obj, dict) and p in obj:
            obj = obj[p]
        else:
            return None
    return obj


def set_value(config: dict[str, Any], key: str, value: Any) -> None:
    """Set a value using dot notation."""
    parts = key.split(".")
    obj = config
    for p in parts[:-1]:
        if p not in obj or not isinstance(obj[p], dict):
            obj[p] = {}
        obj = obj[p]
    # Prevent overwriting nested dicts — use dot notation instead
    old = obj.get(parts[-1])
    if isinstance(old, dict):
        print(f"Error: '{key}' is a section, not a value. Use dot notation (e.g. '{key}.enabled').", file=sys.stderr)
        sys.exit(1)
    if isinstance(old, bool):
        value = value.lower() in ("true", "1", "yes")
    elif isinstance(old, int):
        try:
            value = int(value)
        except ValueError:
            pass
    elif isinstance(old, float):
        try:
            value = float(value)
        except ValueError:
            pass
    elif old is None:
        # No existing value — try to infer type from the string
        if value.lower() in ("true", "false"):
            value = value.lower() == "true"
        else:
            try:
                value = int(value)
            except ValueError:
                try:
                    value = float(value)
                except ValueError:
                    pass  # Keep as string
    obj[parts[-1]] = value


def cmd_init() -> None:
    """Create default config."""
    if os.path.exists(CONFIG_FILE):
        print(f"Config already exists: {CONFIG_FILE}")
        print("Use 'set' to modify values.")
        return
    save_config(DEFAULT_CONFIG)
    print(f"Created default config: {CONFIG_FILE}")


def cmd_get(key: str) -> None:
    """Get a config value."""
    config = load_config()
    val = get_value(config, key)
    if val is None:
        print(f"Key not found: {key}", file=sys.stderr)
        sys.exit(1)
    if isinstance(val, dict):
        print(json.dumps(val, indent=2))
    else:
        print(val)


def cmd_set(key: str, value: str) -> None:
    """Set a config value."""
    config = load_config()
    set_value(config, key, value)
    save_config(config)
    print(f"{key} = {get_value(config, key)}")


def cmd_status() -> None:
    """Show current config summary."""
    config = load_config()
    exists = os.path.exists(CONFIG_FILE)
    print(f"Config file: {CONFIG_FILE} ({'exists' if exists else 'NOT FOUND'})")
    print()
    print(f"  Voice:        {config['voice']}")
    print(f"  Voice blend:  {config['voice_blend']}")
    print(f"  Speed:        {config['speed']}")
    print(f"  Language:     {config['language']}")
    print(f"  Model:        {config['model']}")
    print()
    viz = config["visualizer"]
    print(f"  Visualizer:   {'ON' if viz['enabled'] else 'OFF'} (mode: {viz['mode']}, {viz['fps']}fps)")
    ns = config["notification_sound"]
    print(f"  Notify sound: {'ON' if ns['enabled'] else 'OFF'} ({ns['sound']})")
    d = config["daemon"]
    print(f"  Daemon:       auto_start={'ON' if d['auto_start'] else 'OFF'}")
    print(f"                socket: {d['socket_path']}")
    print()
    paths = config["paths"]
    for k, v in paths.items():
        status = v if v else "(auto-detect)"
        print(f"  paths.{k}: {status}")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: config.py <init|get|set|status> [args...]", file=sys.stderr)
        sys.exit(1)

    cmd = sys.argv[1]
    if cmd == "init":
        cmd_init()
    elif cmd == "get":
        if len(sys.argv) < 3:
            print("Usage: config.py get <key>", file=sys.stderr)
            sys.exit(1)
        cmd_get(sys.argv[2])
    elif cmd == "set":
        if len(sys.argv) < 4:
            print("Usage: config.py set <key> <value>", file=sys.stderr)
            sys.exit(1)
        cmd_set(sys.argv[2], sys.argv[3])
    elif cmd == "status":
        cmd_status()
    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/daemon.py

```python
#!/usr/bin/env python3
"""Her Voice — TTS Daemon. Keeps Kokoro model warm in RAM, serves streaming audio over Unix socket."""

import json
import os
import signal
import socket
import struct
import sys
import time
from typing import Any, Callable, Optional

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SKILL_DIR, "scripts"))
from config import load_config, resolve_voice, detect_engine, ensure_correct_python, LANG_MAP


def load_tts_model_mlx(model_name: str) -> Any:
    """Load the MLX TTS model."""
    t0 = time.time()
    from mlx_audio.tts.utils import load_model
    model = load_model(model_path=model_name)
    print(f"MLX model loaded in {(time.time()-t0)*1000:.0f}ms", file=sys.stderr)
    return model


def load_tts_model_pytorch(lang: str = "a") -> Any:
    """Load the PyTorch Kokoro pipeline."""
    t0 = time.time()
    from kokoro import KPipeline
    pipeline = KPipeline(lang_code=lang)
    print(f"PyTorch Kokoro pipeline loaded in {(time.time()-t0)*1000:.0f}ms", file=sys.stderr)
    return pipeline


MAX_MSG_SIZE = 1024 * 1024  # 1MB — longest reasonable TTS request
CLIENT_TIMEOUT = 30  # seconds — max time a single client can hold the connection


def _recv_request(conn: socket.socket) -> Optional[dict[str, Any]]:
    """Read a length-prefixed JSON request from the client. Returns parsed dict or None."""
    header = b""
    while len(header) < 4:
        chunk = conn.recv(4 - len(header))
        if not chunk:
            return None
        header += chunk

    msg_len = struct.unpack("!I", header)[0]
    if msg_len > MAX_MSG_SIZE:
        print(f"Rejecting oversized message: {msg_len} bytes (max {MAX_MSG_SIZE})", file=sys.stderr)
        return None

    data = b""
    while len(data) < msg_len:
        chunk = conn.recv(msg_len - len(data))
        if not chunk:
            return None
        data += chunk

    return json.loads(data.decode("utf-8"))


def handle_client_mlx(conn: socket.socket, model: Any, default_voice: str) -> None:
    """Handle a single TTS request (MLX engine)."""
    import numpy as np
    try:
        conn.settimeout(CLIENT_TIMEOUT)
        request = _recv_request(conn)
        if not request:
            return

        text = request.get("text", "")
        voice = request.get("voice", default_voice)
        speed = request.get("speed", 1.05)
        lang = request.get("lang", "a")

        if not text:
            return

        for result in model.generate(
            text=text,
            voice=voice,
            speed=speed,
            lang_code=lang,
        ):
            audio_np = np.array(result.audio, dtype=np.float32)
            pcm_bytes = audio_np.tobytes()
            conn.sendall(struct.pack("!I", len(pcm_bytes)) + pcm_bytes)

        conn.sendall(struct.pack("!I", 0))

    except (BrokenPipeError, ConnectionResetError, socket.timeout):
        pass
    except Exception as e:
        print(f"Error handling request: {e}", file=sys.stderr)
    finally:
        conn.close()


def handle_client_pytorch(conn: socket.socket, pipeline: Any, default_voice: str) -> None:
    """Handle a single TTS request (PyTorch engine)."""
    import numpy as np
    try:
        conn.settimeout(CLIENT_TIMEOUT)
        request = _recv_request(conn)
        if not request:
            return

        text = request.get("text", "")
        voice = request.get("voice", default_voice)
        speed = request.get("speed", 1.05)
        lang = request.get("lang", "a")

        if not text:
            return

        for result in pipeline(text, voice=voice, speed=speed):
            audio = result[2]
            if audio is not None:
                audio_np = audio.numpy().astype(np.float32)
                pcm_bytes = audio_np.tobytes()
                conn.sendall(struct.pack("!I", len(pcm_bytes)) + pcm_bytes)

        conn.sendall(struct.pack("!I", 0))

    except (BrokenPipeError, ConnectionResetError, socket.timeout):
        pass
    except Exception as e:
        print(f"Error handling request: {e}", file=sys.stderr)
    finally:
        conn.close()


def cleanup(socket_path: str, pid_file: str) -> None:
    """Remove socket and pid file."""
    for f in (socket_path, pid_file):
        try:
            os.unlink(f)
        except FileNotFoundError:
            pass


def _read_pid(pid_file: str) -> Optional[int]:
    """Read and parse PID from file. Returns None on any error."""
    try:
        with open(pid_file) as f:
            return int(f.read().strip())
    except (ValueError, OSError):
        return None


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] not in ("start", "stop", "status", "restart"):
        print("Usage: daemon.py <start|stop|status|restart>", file=sys.stderr)
        sys.exit(1)

    config = load_config()
    socket_path = config["daemon"]["socket_path"]
    pid_file = config["daemon"]["pid_file"]
    action = sys.argv[1]

    if action == "stop":
        if os.path.exists(pid_file):
            pid = _read_pid(pid_file)
            if pid is None:
                print("Daemon not running (corrupt PID file)")
            else:
                try:
                    os.kill(pid, signal.SIGTERM)
                    print(f"Stopped TTS daemon (PID {pid})")
                except ProcessLookupError:
                    print("Daemon not running (stale PID file)")
            cleanup(socket_path, pid_file)
        else:
            print("Daemon not running")
        return

    if action == "status":
        if os.path.exists(pid_file):
            pid = _read_pid(pid_file)
            if pid is None:
                print("Daemon not running (corrupt PID file)")
            else:
                try:
                    os.kill(pid, 0)
                    print(f"TTS daemon running (PID {pid})")
                except ProcessLookupError:
                    print("Daemon not running (stale PID file)")
        else:
            print("Daemon not running")
        return

    if action == "restart":
        if os.path.exists(pid_file):
            pid = _read_pid(pid_file)
            if pid is not None:
                try:
                    os.kill(pid, signal.SIGTERM)
                    time.sleep(1)
                except ProcessLookupError:
                    pass
            cleanup(socket_path, pid_file)

    # Start
    engine = detect_engine(config)
    ensure_correct_python(config, engine)

    # Ensure socket/PID directory exists with restricted permissions
    socket_dir = os.path.dirname(socket_path)
    if socket_dir:
        os.makedirs(socket_dir, mode=0o700, exist_ok=True)

    # Remove stale socket (refuse to follow symlinks)
    if os.path.islink(socket_path):
        print(f"Error: socket path is a symlink — refusing to use it: {socket_path}", file=sys.stderr)
        sys.exit(1)
    if os.path.exists(socket_path):
        os.unlink(socket_path)

    def sig_handler(*args: Any) -> None:
        cleanup(socket_path, pid_file)
        sys.exit(0)

    signal.signal(signal.SIGTERM, sig_handler)
    signal.signal(signal.SIGINT, sig_handler)

    lang = LANG_MAP.get(config.get("language", "en").lower(), "a")

    print(f"Loading TTS model ({engine} engine)...", file=sys.stderr)

    if engine == "mlx":
        model_name = config["model"]
        default_voice = resolve_voice(config, engine="mlx")
        model = load_tts_model_mlx(model_name)
        handle_fn: Callable[[socket.socket], None] = lambda conn: handle_client_mlx(conn, model, default_voice)
    else:
        default_voice = config["voice"]
        pipeline = load_tts_model_pytorch(lang)
        handle_fn = lambda conn: handle_client_pytorch(conn, pipeline, default_voice)

    server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    server.bind(socket_path)
    os.chmod(socket_path, 0o600)
    server.listen(1)

    # Safe PID file creation — refuse to follow symlinks
    if os.path.islink(pid_file):
        print(f"Error: PID file is a symlink — refusing to use it: {pid_file}", file=sys.stderr)
        cleanup(socket_path, pid_file)
        sys.exit(1)
    fd = os.open(pid_file, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        f.write(str(os.getpid()))

    print(f"Ready! Engine: {engine}. Listening on {socket_path}", file=sys.stderr)

    while True:
        try:
            conn, _ = server.accept()
            handle_fn(conn)
        except KeyboardInterrupt:
            break

    cleanup(socket_path, pid_file)


if __name__ == "__main__":
    main()
```

### scripts/setup.py

```python
#!/usr/bin/env python3
"""Her Voice — Setup wizard.

Detects platform, installs dependencies, compiles visualizer."""

import copy
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from typing import Optional

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HER_VOICE_DIR = os.path.expanduser("~/.her-voice")
BIN_DIR = os.path.join(HER_VOICE_DIR, "bin")
CONFIG_FILE = os.path.join(HER_VOICE_DIR, "config.json")
MLX_VENV_DIR = os.path.join(HER_VOICE_DIR, "mlx-audio-venv")
PYTORCH_VENV_DIR = os.path.join(HER_VOICE_DIR, "kokoro-venv")

# Known locations where mlx-audio venv might already exist
KNOWN_MLX_VENVS = [
    os.path.expanduser("~/.openclaw/tools/mlx-audio/.venv"),
    MLX_VENV_DIR,
]


def print_step(msg: str) -> None:
    print(f"\n\U0001f527 {msg}")


def print_ok(msg: str) -> None:
    print(f"   \u2705 {msg}")


def print_warn(msg: str) -> None:
    print(f"   \u26a0\ufe0f  {msg}")


def print_err(msg: str) -> None:
    print(f"   \u274c {msg}")


def detect_platform() -> str:
    """Detect platform and return preferred TTS engine: 'mlx' or 'pytorch'."""
    if platform.system() == "Darwin" and platform.machine() == "arm64":
        return "mlx"
    return "pytorch"


def check_platform() -> str:
    """Check platform and report."""
    print_step("Checking platform...")
    engine = detect_platform()
    if engine == "mlx":
        print_ok(f"macOS {platform.mac_ver()[0]} on Apple Silicon ({platform.machine()}) — using MLX engine")
    else:
        print_ok(f"{platform.system()} {platform.machine()} — using PyTorch Kokoro engine")
    return engine


def find_mlx_audio_venv() -> Optional[str]:
    """Find an existing mlx-audio venv with the package installed."""
    for venv_path in KNOWN_MLX_VENVS:
        python = os.path.join(venv_path, "bin", "python3")
        if os.path.exists(python):
            try:
                result = subprocess.run(
                    [python, "-c", "import mlx_audio; print(mlx_audio.__file__)"],
                    capture_output=True, text=True, timeout=10
                )
                if result.returncode == 0:
                    return venv_path
            except (subprocess.TimeoutExpired, FileNotFoundError):
                pass
    return None


def setup_mlx_audio() -> str:
    """Find or install mlx-audio."""
    print_step("Checking mlx-audio...")
    existing = find_mlx_audio_venv()
    if existing:
        print_ok(f"Found mlx-audio at: {existing}")
        return existing

    print_warn("mlx-audio not found. Installing...")
    os.makedirs(MLX_VENV_DIR, exist_ok=True)
    subprocess.run([sys.executable, "-m", "venv", MLX_VENV_DIR], check=True)
    pip = os.path.join(MLX_VENV_DIR, "bin", "pip")
    subprocess.run([pip, "install", "--upgrade", "pip"], check=True, capture_output=True)
    print("   Installing mlx-audio + numpy (this may take a few minutes)...")
    subprocess.run([pip, "install", "mlx-audio", "numpy"], check=True)
    print_ok(f"Installed mlx-audio at: {MLX_VENV_DIR}")
    return MLX_VENV_DIR


def setup_pytorch_kokoro() -> str:
    """Install PyTorch Kokoro in a venv."""
    print_step("Checking PyTorch Kokoro...")
    python = os.path.join(PYTORCH_VENV_DIR, "bin", "python3")
    if os.path.exists(python):
        result = subprocess.run(
            [python, "-c", "import kokoro; print('ok')"],
            capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0:
            print_ok(f"Found kokoro at: {PYTORCH_VENV_DIR}")
            return PYTORCH_VENV_DIR

    print_warn("PyTorch Kokoro not found. Installing...")
    os.makedirs(PYTORCH_VENV_DIR, exist_ok=True)
    subprocess.run([sys.executable, "-m", "venv", PYTORCH_VENV_DIR], check=True)
    pip = os.path.join(PYTORCH_VENV_DIR, "bin", "pip")
    subprocess.run([pip, "install", "--upgrade", "pip"], check=True, capture_output=True)
    print("   Installing kokoro + soundfile + numpy (this may take a few minutes)...")
    subprocess.run([pip, "install", "kokoro>=0.8", "soundfile", "numpy"], check=True)
    print_ok(f"Installed kokoro at: {PYTORCH_VENV_DIR}")
    return PYTORCH_VENV_DIR


def check_espeak() -> None:
    """Check and install espeak-ng if needed."""
    print_step("Checking espeak-ng...")
    if shutil.which("espeak-ng"):
        print_ok("espeak-ng found")
        return

    # Check homebrew paths (macOS)
    brew_espeak = "/opt/homebrew/bin/espeak-ng"
    if os.path.exists(brew_espeak):
        print_ok(f"espeak-ng found at {brew_espeak}")
        return

    if platform.system() == "Darwin":
        print_warn("espeak-ng not found. Installing via Homebrew...")
        if not shutil.which("brew"):
            print_err("Homebrew not installed. Please install espeak-ng manually:")
            print_err("  1. Install Homebrew: https://brew.sh")
            print_err("  2. brew install espeak-ng")
            sys.exit(1)
        subprocess.run(["brew", "install", "espeak-ng"], check=True)
        print_ok("espeak-ng installed")
    elif platform.system() == "Linux":
        if shutil.which("apt-get"):
            print_err("espeak-ng not found. Install it with:")
            print_err("  sudo apt-get install espeak-ng")
        else:
            print_err("espeak-ng not found. Please install it for your distribution.")
        sys.exit(1)
    else:
        print_err("Please install espeak-ng manually.")
        sys.exit(1)


def patch_misaki_espeak(venv_path: str) -> None:
    """Patch misaki's espeak.py if it has broken espeakng_loader paths on macOS."""
    if platform.system() != "Darwin":
        return  # Only needed on macOS

    print_step("Checking misaki espeak patch...")
    python = os.path.join(venv_path, "bin", "python3")

    # First check if espeak loading works without patching
    test_code = """
try:
    from misaki.espeak import EspeakG2P
    g2p = EspeakG2P(language='en-us')
    print("OK")
except Exception as e:
    print(f"FAIL:{e}")
"""
    result = subprocess.run([python, "-c", test_code], capture_output=True, text=True, timeout=30)
    if result.stdout.strip() == "OK":
        print_ok("espeak integration works — no patch needed")
        return

    # Find the espeak.py file in misaki
    find_code = """
import misaki.espeak as me
print(me.__file__)
"""
    result = subprocess.run([python, "-c", find_code], capture_output=True, text=True, timeout=10)
    if result.returncode != 0:
        print_warn("Could not locate misaki espeak module — skipping patch")
        return

    espeak_py = result.stdout.strip()
    if not os.path.exists(espeak_py):
        print_warn(f"File not found: {espeak_py}")
        return

    with open(espeak_py) as f:
        content = f.read()

    if "espeakng_loader" not in content and "ctypes" in content:
        print_warn("Unexpected espeak.py structure — skipping patch")
        return

    brew_lib_paths = [
        "/opt/homebrew/lib/libespeak-ng.dylib",
        "/opt/homebrew/lib/libespeak-ng.1.dylib",
        "/usr/local/lib/libespeak-ng.dylib",
    ]
    lib_path = None
    for p in brew_lib_paths:
        if os.path.exists(p):
            lib_path = p
            break

    if not lib_path:
        print_warn("Could not find libespeak-ng.dylib — espeak-ng may not work correctly")
        return

    if lib_path in content:
        print_ok("Already patched")
        return

    backup = espeak_py + ".bak"
    if not os.path.exists(backup):
        shutil.copy2(espeak_py, backup)

    patched = content.replace(
        "from espeakng_loader import get_library_path",
        f"def get_library_path(): return '{lib_path}'  # Patched by Her Voice setup"
    )

    if patched == content:
        patched = re.sub(
            r'get_library_path\(\)',
            f"'{lib_path}'",
            content,
            count=1
        )

    if patched != content:
        with open(espeak_py, "w") as f:
            f.write(patched)
        print_ok(f"Patched {espeak_py} \u2192 {lib_path}")
    else:
        print_warn("Could not auto-patch. You may need to patch manually.")


def compile_visualizer() -> str:
    """Compile the HerVoice.swift visualizer (macOS only)."""
    if platform.system() != "Darwin":
        print_step("Skipping visualizer compilation (not macOS)")
        print_ok("Visualizer requires macOS — audio will play without visualization")
        return ""

    if not shutil.which("swiftc"):
        print_step("Skipping visualizer compilation (swiftc not found)")
        print_warn("Install Xcode Command Line Tools for visualizer: xcode-select --install")
        return ""

    print_step("Compiling visualizer...")
    os.makedirs(BIN_DIR, exist_ok=True)
    swift_src = os.path.join(SKILL_DIR, "assets", "HerVoice.swift")
    binary = os.path.join(BIN_DIR, "her-voice-viz")

    if not os.path.exists(swift_src):
        print_err(f"Source not found: {swift_src}")
        sys.exit(1)

    result = subprocess.run([
        "swiftc", "-o", binary, swift_src,
        "-framework", "Cocoa", "-framework", "AVFoundation"
    ], capture_output=True, text=True)

    if result.returncode != 0:
        print_err(f"Compilation failed:\n{result.stderr}")
        sys.exit(1)

    print_ok(f"Compiled: {binary}")
    return binary


def create_config(engine: str, venv_path: str, viz_binary: str) -> dict:
    """Create or update config with discovered paths."""
    print_step("Setting up config...")

    sys.path.insert(0, os.path.join(SKILL_DIR, "scripts"))
    from config import load_config, save_config, DEFAULT_CONFIG

    if os.path.exists(CONFIG_FILE):
        config = load_config()
        print_ok("Config exists, updating paths")
    else:
        config = copy.deepcopy(DEFAULT_CONFIG)
        print_ok("Creating new config")

    config["tts_engine"] = engine

    if engine == "mlx":
        config["paths"]["mlx_audio_venv"] = venv_path
    else:
        config["paths"]["kokoro_venv"] = venv_path

    if viz_binary:
        config["paths"]["visualizer_binary"] = viz_binary

    # Find voices dir from model cache (MLX only)
    if engine == "mlx":
        python = os.path.join(venv_path, "bin", "python3")
        find_voices = """
import os, glob
pattern = os.path.expanduser("~/.cache/huggingface/hub/models--mlx-community--Kokoro-82M-bf16/snapshots/*/voices")
matches = glob.glob(pattern)
if matches:
    print(matches[0])
"""
        result = subprocess.run([python, "-c", find_voices], capture_output=True, text=True, timeout=10)
        if result.returncode == 0 and result.stdout.strip():
            config["paths"]["voices_dir"] = result.stdout.strip()
            print_ok(f"Voices dir: {result.stdout.strip()}")

    save_config(config)
    print_ok(f"Config saved: {CONFIG_FILE}")
    return config


def download_model_mlx(venv_path: str, model_name: str = "mlx-community/Kokoro-82M-bf16") -> None:
    """Download the Kokoro model by doing a test load (MLX)."""
    print_step(f"Downloading model: {model_name}...")
    python = os.path.join(venv_path, "bin", "python3")
    result = subprocess.run([
        python, "-c",
        f"from mlx_audio.tts.utils import load_model; m = load_model(model_path='{model_name}'); print('Model loaded, sample_rate:', getattr(m, 'sample_rate', 24000))"
    ], capture_output=True, text=True, timeout=300)

    if result.returncode == 0:
        print_ok(result.stdout.strip())
    else:
        print_warn(f"Model download issue: {result.stderr[:200]}")
        print_warn("Model will download on first use.")


def download_model_pytorch(venv_path: str) -> None:
    """Trigger PyTorch Kokoro model download by importing the pipeline."""
    print_step("Downloading PyTorch Kokoro model...")
    python = os.path.join(venv_path, "bin", "python3")
    result = subprocess.run([
        python, "-c",
        "from kokoro import KPipeline; p = KPipeline(lang_code='a'); print('Model ready')"
    ], capture_output=True, text=True, timeout=300)

    if result.returncode == 0:
        print_ok(result.stdout.strip())
    else:
        print_warn(f"Model download issue: {result.stderr[:200]}")
        print_warn("Model will download on first use.")


def print_summary(config: dict, engine: str) -> None:
    """Print setup summary."""
    print("\n" + "=" * 50)
    print("\U0001f399\ufe0f  Her Voice — Setup Complete!")
    print("=" * 50)
    print(f"  Engine:     {engine}")
    print(f"  Config:     {CONFIG_FILE}")
    if engine == "mlx":
        print(f"  Venv:       {config['paths'].get('mlx_audio_venv', '')}")
    else:
        print(f"  Venv:       {config['paths'].get('kokoro_venv', '')}")
    viz = config['paths'].get('visualizer_binary', '')
    print(f"  Visualizer: {viz if viz else '(not available on this platform)'}")
    print(f"  Voices:     {config['paths'].get('voices_dir', '(will detect on first use)')}")
    print(f"  Model:      {config.get('model', 'kokoro (auto-download)')}")
    print()
    print("  Quick test:")
    print(f"    python3 {os.path.join(SKILL_DIR, 'scripts', 'speak.py')} \"Hello, world!\"")
    print()


def cmd_status() -> None:
    """Check status of all components."""
    print("\U0001f399\ufe0f  Her Voice — Status Check\n")

    engine = detect_platform()
    print(f"  Platform:     {platform.system()} {platform.machine()}")
    print(f"  Engine:       {engine}")

    # Config
    print(f"  Config:       {'\u2705' if os.path.exists(CONFIG_FILE) else '\u274c'} {CONFIG_FILE}")

    # Venv
    if engine == "mlx":
        venv = find_mlx_audio_venv()
        print(f"  mlx-audio:    {'\u2705 ' + venv if venv else '\u274c not found'}")
    else:
        pytorch_python = os.path.join(PYTORCH_VENV_DIR, "bin", "python3")
        if os.path.exists(pytorch_python):
            result = subprocess.run(
                [pytorch_python, "-c", "import kokoro; print('ok')"],
                capture_output=True, text=True, timeout=10
            )
            has_kokoro = result.returncode == 0
        else:
            has_kokoro = False
        print(f"  kokoro:       {'\u2705 ' + PYTORCH_VENV_DIR if has_kokoro else '\u274c not found'}")

    # espeak-ng
    has_espeak = shutil.which("espeak-ng") or os.path.exists("/opt/homebrew/bin/espeak-ng")
    print(f"  espeak-ng:    {'\u2705' if has_espeak else '\u274c'}")

    # Visualizer
    viz = os.path.join(BIN_DIR, "her-voice-viz")
    if platform.system() == "Darwin":
        print(f"  Visualizer:   {'\u2705' if os.path.exists(viz) else '\u274c'} {viz}")
    else:
        print(f"  Visualizer:   \u26aa not available (macOS only)")

    # Model
    if engine == "mlx":
        venv = find_mlx_audio_venv()
        if venv:
            python = os.path.join(venv, "bin", "python3")
            result = subprocess.run(
                [python, "-c", "from mlx_audio.tts.utils import load_model; load_model(model_path='mlx-community/Kokoro-82M-bf16'); print('OK')"],
                capture_output=True, text=True, timeout=60
            )
            model_ok = result.stdout.strip() == "OK"
        else:
            model_ok = False
        print(f"  Model:        {'\u2705' if model_ok else '\u274c'} mlx-community/Kokoro-82M-bf16")
    else:
        pytorch_python = os.path.join(PYTORCH_VENV_DIR, "bin", "python3")
        if os.path.exists(pytorch_python):
            result = subprocess.run(
                [pytorch_python, "-c", "from kokoro import KPipeline; print('OK')"],
                capture_output=True, text=True, timeout=60
            )
            model_ok = result.stdout.strip() == "OK"
        else:
            model_ok = False
        print(f"  Model:        {'\u2705' if model_ok else '\u274c'} kokoro (PyTorch)")

    # Daemon
    pid_file = os.path.join(HER_VOICE_DIR, "tts.pid")
    daemon_running = False
    if os.path.exists(pid_file):
        try:
            with open(pid_file) as f:
                pid = int(f.read().strip())
            os.kill(pid, 0)
            daemon_running = True
        except (ProcessLookupError, ValueError, OSError):
            pass
    print(f"  Daemon:       {'\U0001f7e2 running' if daemon_running else '\u26aa stopped'}")
    print()


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "status":
        cmd_status()
        return

    print("\U0001f399\ufe0f  Her Voice — Setup Wizard\n")

    engine = check_platform()

    if engine == "mlx":
        venv_path = setup_mlx_audio()
    else:
        venv_path = setup_pytorch_kokoro()

    check_espeak()

    if engine == "mlx":
        patch_misaki_espeak(venv_path)

    viz_binary = compile_visualizer()
    config = create_config(engine, venv_path, viz_binary)

    if engine == "mlx":
        download_model_mlx(venv_path, config.get("model", "mlx-community/Kokoro-82M-bf16"))
    else:
        download_model_pytorch(venv_path)

    print_summary(config, engine)


if __name__ == "__main__":
    main()
```

### scripts/speak.py

```python
#!/usr/bin/env python3
"""Her Voice — Main TTS entry point. Streams speech to visualizer or speakers.

Author: Jackie & Matus
"""

import argparse
import atexit
import json
import os
import platform
import re as _re
import shutil
import socket
import struct
import subprocess
import sys
from typing import Any, BinaryIO, Union

MAX_STDIN_SIZE = 10 * 1024 * 1024  # 10MB
MAX_CHUNK_SIZE = 100 * 1024 * 1024  # 100MB — max reasonable audio chunk

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SKILL_DIR, "scripts"))
from config import load_config, resolve_voice, detect_engine, ensure_correct_python, LANG_MAP

# Track temp files for cleanup on unexpected exit
_temp_files: list[str] = []


def _cleanup_temp_files() -> None:
    for f in _temp_files:
        try:
            os.unlink(f)
        except FileNotFoundError:
            pass


atexit.register(_cleanup_temp_files)


def stream_via_daemon(text: str, voice: str, speed: float, lang: str,
                      socket_path: str, pipe_to: BinaryIO) -> None:
    """Send request to TTS daemon, pipe audio to output."""
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    sock.connect(socket_path)

    request = json.dumps({"text": text, "voice": voice, "speed": speed, "lang": lang}).encode("utf-8")
    sock.sendall(struct.pack("!I", len(request)) + request)

    while True:
        header = b""
        while len(header) < 4:
            chunk = sock.recv(4 - len(header))
            if not chunk:
                sock.close()
                return
            header += chunk

        chunk_len = struct.unpack("!I", header)[0]
        if chunk_len == 0:
            break
        if chunk_len > MAX_CHUNK_SIZE:
            sock.close()
            return

        data = b""
        while len(data) < chunk_len:
            piece = sock.recv(min(chunk_len - len(data), 65536))
            if not piece:
                sock.close()
                return
            data += piece

        pipe_to.write(data)
        pipe_to.flush()

    sock.close()


def stream_direct_mlx(text: str, voice: str, speed: float, lang: str,
                      model_name: str, pipe_to: BinaryIO) -> None:
    """Load MLX model and stream directly (fallback when daemon not running)."""
    import numpy as np
    from mlx_audio.tts.utils import load_model

    model = load_model(model_path=model_name)

    for result in model.generate(
        text=text,
        voice=voice,
        speed=speed,
        lang_code=lang,
    ):
        audio_np = np.array(result.audio, dtype=np.float32)
        pipe_to.write(audio_np.tobytes())
        pipe_to.flush()


def resolve_pytorch_voice(config: dict[str, Any]) -> Union[str, Any]:
    """Resolve voice for PyTorch Kokoro — handle blending if configured."""
    blend = config.get("voice_blend", {})
    if blend and len(blend) > 1:
        try:
            import torch
            # Find voices directory from kokoro package
            import kokoro
            kokoro_dir = os.path.dirname(kokoro.__file__)
            voices_dir = os.path.join(kokoro_dir, "assets", "voices")
            if not os.path.isdir(voices_dir):
                # Fallback: check common locations
                for candidate in [
                    os.path.expanduser("~/.local/share/kokoro/voices"),
                    os.path.join(kokoro_dir, "voices"),
                ]:
                    if os.path.isdir(candidate):
                        voices_dir = candidate
                        break

            tensors = []
            weights = []
            for name, weight in blend.items():
                pt_path = os.path.join(voices_dir, f"{name}.pt")
                if os.path.exists(pt_path):
                    tensors.append(torch.load(pt_path, weights_only=True))
                    weights.append(weight)

            if len(tensors) >= 2:
                voice = sum(w * t for w, t in zip(weights, tensors))
                return voice
        except (ImportError, OSError, RuntimeError) as e:
            print(f"Warning: voice blending failed, using base voice: {e}", file=sys.stderr)

    return config["voice"]


def stream_direct_pytorch(text: str, voice: Union[str, Any], speed: float,
                          lang: str, pipe_to: BinaryIO) -> None:
    """Load PyTorch Kokoro and stream directly."""
    import numpy as np
    from kokoro import KPipeline

    pipeline = KPipeline(lang_code=lang)

    for result in pipeline(text, voice=voice, speed=speed):
        audio = result[2]
        if audio is not None:
            audio_np = audio.numpy().astype(np.float32)
            pipe_to.write(audio_np.tobytes())
            pipe_to.flush()


def save_audio(text: str, voice: Union[str, Any], speed: float, lang: str,
               model_name: str, save_path: str, socket_path: str, engine: str,
               config: dict[str, Any]) -> None:
    """Generate audio and save to file."""
    import numpy as np
    import wave

    all_audio = bytearray()

    class Collector:
        def write(self, data: bytes) -> None:
            all_audio.extend(data)
        def flush(self) -> None:
            pass

    w = Collector()
    daemon_voice = voice if isinstance(voice, str) else config["voice"]

    if os.path.exists(socket_path):
        try:
            stream_via_daemon(text, daemon_voice, speed, lang, socket_path, w)
        except (ConnectionRefusedError, FileNotFoundError):
            if engine == "mlx":
                stream_direct_mlx(text, voice, speed, lang, model_name, w)
            else:
                stream_direct_pytorch(text, voice, speed, lang, w)
    else:
        if engine == "mlx":
            stream_direct_mlx(text, voice, speed, lang, model_name, w)
        else:
            stream_direct_pytorch(text, voice, speed, lang, w)

    audio_np = np.frombuffer(bytes(all_audio), dtype=np.float32)
    int16_audio = (audio_np * 32767).astype(np.int16)

    with wave.open(save_path, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(24000)
        wf.writeframes(int16_audio.tobytes())

    print(f"Saved: {save_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Her Voice — Speak text aloud")
    parser.add_argument("text", nargs="?", help="Text to speak (or pipe via stdin)")
    parser.add_argument("--no-viz", action="store_true", help="Skip visualizer")
    parser.add_argument("--persist", action="store_true", help="Keep visualizer open after playback")
    parser.add_argument("--save", metavar="PATH", help="Save audio to file instead of playing")
    parser.add_argument("--voice", help="Override voice")
    parser.add_argument("--speed", type=float, help="Override speed")
    parser.add_argument("--mode", choices=["v2", "classic"], help="Visualizer mode")
    args = parser.parse_args()

    text = args.text
    if not text:
        if not sys.stdin.isatty():
            text = sys.stdin.read(MAX_STDIN_SIZE).strip()
        if not text:
            print("Error: no text provided", file=sys.stderr)
            sys.exit(1)

    config = load_config()
    engine = detect_engine(config)

    # Ensure we're running with the correct venv Python
    ensure_correct_python(config, engine)

    if args.voice is not None:
        voice: Union[str, Any] = args.voice
    elif engine == "pytorch":
        voice = resolve_pytorch_voice(config)
    else:
        voice = resolve_voice(config, engine="mlx")

    speed = args.speed if args.speed is not None else config["speed"]
    lang = LANG_MAP.get(config["language"].lower(), "a")
    model_name = config["model"]
    socket_path = config["daemon"]["socket_path"]
    viz_enabled = config["visualizer"]["enabled"] and not args.no_viz
    viz_mode = args.mode or config["visualizer"]["mode"]
    viz_binary = config["paths"].get("visualizer_binary", "")

    # Save mode
    if args.save:
        save_audio(text, voice, speed, lang, model_name, args.save, socket_path, engine, config)
        return

    # Determine output target
    if viz_enabled and viz_binary and os.path.isfile(viz_binary):
        # Kill any existing streaming visualizer (avoid overlapping audio)
        import signal
        try:
            # Escape regex metacharacters in path for pgrep's POSIX ERE
            safe_pattern = _re.sub(r'([.+*?\[\](){}|^$\\])', r'\\\1', viz_binary)
            result = subprocess.run(["pgrep", "-f", safe_pattern + " --stream"], capture_output=True, text=True)
            for pid_str in result.stdout.strip().split('\n'):
                if pid_str:
                    try:
                        os.kill(int(pid_str), signal.SIGTERM)
                    except (ProcessLookupError, ValueError):
                        pass
        except (ProcessLookupError, ValueError):
            pass

        viz_cmd = [viz_binary, "--stream", "--sample-rate", "24000", "--mode", viz_mode]
        if args.persist:
            viz_cmd.append("--persist")
        viz_proc = subprocess.Popen(viz_cmd, stdin=subprocess.PIPE)
        pipe_to = viz_proc.stdin
    else:
        import tempfile
        tmp = tempfile.NamedTemporaryFile(suffix=".raw", delete=False)
        _temp_files.append(tmp.name)
        pipe_to = tmp
        viz_proc = None

    try:
        def do_stream(pipe_target: BinaryIO) -> None:
            if os.path.exists(socket_path):
                try:
                    daemon_voice = voice if isinstance(voice, str) else config["voice"]
                    stream_via_daemon(text, daemon_voice, speed, lang, socket_path, pipe_target)
                    return
                except (ConnectionRefusedError, FileNotFoundError):
                    pass

            if engine == "mlx":
                stream_direct_mlx(text, voice, speed, lang, model_name, pipe_target)
            else:
                stream_direct_pytorch(text, voice, speed, lang, pipe_target)

        do_stream(pipe_to)

        if viz_proc:
            pipe_to.close()
            viz_proc.wait()
        else:
            import numpy as np
            pipe_to.close()
            raw_path = pipe_to.name

            audio_np = np.fromfile(raw_path, dtype=np.float32)
            os.unlink(raw_path)
            if raw_path in _temp_files:
                _temp_files.remove(raw_path)

            if len(audio_np) == 0:
                print("Error: no audio generated", file=sys.stderr)
                sys.exit(1)

            import wave
            import tempfile
            wav_tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
            wav_path = wav_tmp.name
            _temp_files.append(wav_path)
            wav_tmp.close()
            int16_audio = (audio_np * 32767).astype(np.int16)
            with wave.open(wav_path, "w") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(24000)
                wf.writeframes(int16_audio.tobytes())

            if platform.system() == "Darwin":
                subprocess.run(["afplay", wav_path])
            elif shutil.which("aplay"):
                subprocess.run(["aplay", "-q", wav_path])
            elif shutil.which("paplay"):
                subprocess.run(["paplay", wav_path])
            elif shutil.which("ffplay"):
                subprocess.run(["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", wav_path])
            else:
                print(f"No audio player found. Audio saved to: {wav_path}", file=sys.stderr)
                if wav_path in _temp_files:
                    _temp_files.remove(wav_path)
                return
            os.unlink(wav_path)
            if wav_path in _temp_files:
                _temp_files.remove(wav_path)

    except BrokenPipeError:
        pass
    except KeyboardInterrupt:
        if viz_proc:
            viz_proc.terminate()


if __name__ == "__main__":
    main()
```

