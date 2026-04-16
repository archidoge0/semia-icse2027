---
name: local-voice
description: Local text-to-speech (TTS) and speech-to-text (STT) using FluidAudio on Apple Silicon. Sub-second voice synthesis and transcription running entirely on-device via the Apple Neural Engine. Use when setting up local voice capabilities, voice assistant integration, or replacing cloud TTS/STT services.
---

# Local Voice (FluidAudio TTS/STT)

Sub-second local voice AI for Apple Silicon Macs using FluidAudio's CoreML models.

## Features

- **TTS**: Kokoro model with 54 voices, ~0.6-0.8s latency
- **STT**: Parakeet TDT v3, ~0.2-0.3s latency, 25 languages
- **100% local**: No cloud, no cost, works offline
- **Neural Engine**: Runs on Apple's ANE for efficiency

## Requirements

- macOS 14+ on Apple Silicon (M1/M2/M3/M4)
- Swift 5.9+
- espeak-ng (for TTS phoneme fallback)

## Quick Setup

### 1. Install Dependencies

```bash
brew install espeak-ng
```

### 2. Build the Daemon

```bash
cd /path/to/skill/sources
swift build -c release
```

### 3. Install Binary and Framework

```bash
mkdir -p ~/clawd/bin
cp .build/release/StellaVoice ~/clawd/bin/
cp -R .build/arm64-apple-macosx/release/ESpeakNG.framework ~/clawd/bin/
install_name_tool -add_rpath @executable_path ~/clawd/bin/StellaVoice
```

### 4. Create LaunchAgent

```bash
cat > ~/Library/LaunchAgents/com.stella.tts.plist << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.stella.tts</string>
    <key>ProgramArguments</key>
    <array>
        <string>$HOME/clawd/bin/StellaVoice</string>
    </array>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>StandardOutPath</key>
    <string>$HOME/.clawdbot/logs/stella-tts.log</string>
    <key>StandardErrorPath</key>
    <string>$HOME/.clawdbot/logs/stella-tts.err.log</string>
</dict>
</plist>
EOF

launchctl load ~/Library/LaunchAgents/com.stella.tts.plist
```

## API Endpoints

The daemon listens on `http://127.0.0.1:18790`:

### TTS - Text to Speech

```bash
# Simple text to WAV
curl -X POST http://127.0.0.1:18790/synthesize -d "Hello world" -o output.wav

# With speed control (0.5-2.0)
curl -X POST "http://127.0.0.1:18790/synthesize?speed=1.2" -d "Fast!" -o output.wav

# JSON endpoint
curl -X POST http://127.0.0.1:18790/synthesize/json \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello", "speed": 1.0, "deEss": true}'
```

### STT - Speech to Text

```bash
curl -X POST http://127.0.0.1:18790/transcribe \
  --data-binary @audio.wav \
  -H "Content-Type: audio/wav"
# Returns: {"text": "transcribed text"}
```

### Health Check

```bash
curl http://127.0.0.1:18790/health
# Returns: ok
```

## Voice Options

Default voice is `af_sky`. Change by modifying the source code.

**Top Kokoro voices (American female):**
- `af_heart` (A grade) - warm, natural
- `af_bella` (A-) - expressive
- `af_sky` (C-) - clear, light

**All 54 voices**: See references/VOICES.md

## Expressiveness

### Speed Control
- `speed=0.8` → Calm, relaxed
- `speed=1.0` → Natural pace
- `speed=1.2` → Energetic, upbeat

### Punctuation (automatic)
- `!` → Excited tone
- `?` → Rising intonation
- `.` → Neutral, falling
- `...` → Pauses

### SSML Tags
```
<phoneme ph="kəkˈɔɹO">Kokoro</phoneme>
<sub alias="Doctor">Dr.</sub>
<say-as interpret-as="date">2024-01-15</say-as>
```

## Helper Script

See `scripts/stella-tts.sh` for a convenient wrapper:

```bash
scripts/stella-tts.sh "Hello world" output.wav
scripts/stella-tts.sh "Hello world" output.mp3  # Auto-converts
```

## Integration Example

For voice assistants, update your voice proxy to use local endpoints:

```javascript
// STT
const response = await fetch('http://127.0.0.1:18790/transcribe', {
    method: 'POST',
    headers: { 'Content-Type': 'audio/wav' },
    body: audioData
});
const { text } = await response.json();

// TTS
const audio = await fetch('http://127.0.0.1:18790/synthesize', {
    method: 'POST',
    body: textToSpeak
});
```

## Troubleshooting

**Library not loaded (ESpeakNG)**
- Ensure ESpeakNG.framework is in the same directory as the binary
- Run `install_name_tool -add_rpath @executable_path /path/to/binary`

**Slow first request**
- First request loads models (~8-10s)
- Subsequent requests are sub-second

**x86 vs ARM**
- Must build and run on ARM64 native (not Rosetta)
- Check with `uname -m` (should show `arm64`)

## Source Code

The daemon source is in `sources/` directory. It's a Swift package using:
- FluidAudio (TTS + STT models)
- Hummingbird (HTTP server)

Rebuild after modifying:
```bash
cd sources && swift build -c release
```

## [Additional Markdown]

### references/VOICES.md

# Kokoro Voice Reference

## American English (11F, 9M)

| Voice | Grade | Traits | Notes |
|-------|-------|--------|-------|
| af_heart | A | ❤️ | Default, highest quality |
| af_bella | A- | 🔥 | Expressive, warm |
| af_nicole | B- | 🎧 | Clear, professional |
| af_aoede | C+ | | Melodic |
| af_kore | C+ | | Bright |
| af_sarah | C+ | | Friendly |
| af_alloy | C | | Neutral |
| af_nova | C | | Modern |
| af_sky | C- | | Light, airy |
| af_jessica | D | | Basic |
| af_river | D | | Soft |
| am_adam | F+ | | Male |
| am_echo | D | | Male |
| am_eric | D | | Male |
| am_fenrir | C+ | | Male, deep |
| am_liam | D | | Male |
| am_michael | C+ | | Male, professional |
| am_onyx | D | | Male |
| am_puck | C+ | | Male, playful |
| am_santa | D- | | Male, festive |

## British English (4F, 4M)

| Voice | Grade | Notes |
|-------|-------|-------|
| bf_emma | B- | Most natural |
| bf_alice | D | |
| bf_isabella | C | |
| bf_lily | D | |
| bm_daniel | D | Male |
| bm_fable | C | Male |
| bm_george | C | Male |
| bm_lewis | D+ | Male |

## Other Languages

- Japanese: jf_alpha, jf_gongitsune, jf_nezumi, jf_tebukuro, jm_kumo
- Mandarin: 4F, 4M voices
- Spanish: 1F, 2M
- French: 1F
- Hindi: 2F, 2M
- Italian: 1F, 1M
- Brazilian Portuguese: 1F, 2M

## Changing Voice

Edit `sources/Sources/StellaVoice/main.swift`:

```swift
let tts = TTSService(voice: "af_bella")  // Change voice here
```

Then rebuild: `swift build -c release`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "trondw",
  "slug": "local-voice",
  "displayName": "Local Voice (FluidAudio TTS/STT)",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770531059119,
    "commit": "https://github.com/openclaw/skills/commit/018167ab82ba306bc14ad91a534fe09534e8289a"
  },
  "history": []
}
```

### scripts/setup.sh

```shell
#!/bin/bash
# StellaVoice Setup Script
# Builds and installs the local TTS/STT daemon

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
INSTALL_DIR="${HOME}/clawd/bin"
PLIST_DIR="${HOME}/Library/LaunchAgents"
LOG_DIR="${HOME}/.clawdbot/logs"

echo "🚀 StellaVoice Setup"
echo "===================="

# Check architecture
if [[ "$(uname -m)" != "arm64" ]]; then
    echo "❌ Error: This must run on Apple Silicon (arm64)"
    echo "   Current: $(uname -m)"
    exit 1
fi

# Check for espeak-ng
if ! command -v espeak-ng &> /dev/null; then
    echo "📦 Installing espeak-ng..."
    brew install espeak-ng
fi

# Create directories
mkdir -p "$INSTALL_DIR"
mkdir -p "$LOG_DIR"

# Build
echo "🔨 Building StellaVoice..."
cd "$SKILL_DIR/sources"
swift build -c release

# Install binary
echo "📁 Installing binary..."
cp .build/release/StellaVoice "$INSTALL_DIR/"

# Install framework
if [[ -d ".build/arm64-apple-macosx/release/ESpeakNG.framework" ]]; then
    rm -rf "$INSTALL_DIR/ESpeakNG.framework"
    cp -R .build/arm64-apple-macosx/release/ESpeakNG.framework "$INSTALL_DIR/"
fi

# Fix rpath
install_name_tool -add_rpath @executable_path "$INSTALL_DIR/StellaVoice" 2>/dev/null || true

# Create LaunchAgent
echo "⚙️  Creating LaunchAgent..."
cat > "$PLIST_DIR/com.stella.voice.plist" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.stella.voice</string>
    <key>ProgramArguments</key>
    <array>
        <string>${INSTALL_DIR}/StellaVoice</string>
    </array>
    <key>EnvironmentVariables</key>
    <dict>
        <key>HOME</key>
        <string>${HOME}</string>
    </dict>
    <key>RunAtLoad</key>
    <true/>
    <key>KeepAlive</key>
    <true/>
    <key>StandardOutPath</key>
    <string>${LOG_DIR}/stella-voice.log</string>
    <key>StandardErrorPath</key>
    <string>${LOG_DIR}/stella-voice.err.log</string>
    <key>WorkingDirectory</key>
    <string>${HOME}</string>
</dict>
</plist>
EOF

# Load service
echo "🔄 Loading service..."
launchctl unload "$PLIST_DIR/com.stella.voice.plist" 2>/dev/null || true
launchctl load "$PLIST_DIR/com.stella.voice.plist"

# Wait for startup
echo "⏳ Waiting for models to load (~15s)..."
sleep 15

# Test
if curl -s http://127.0.0.1:18790/health | grep -q "ok"; then
    echo ""
    echo "✅ StellaVoice is running!"
    echo ""
    echo "API Endpoints:"
    echo "  POST http://127.0.0.1:18790/synthesize  - TTS"
    echo "  POST http://127.0.0.1:18790/transcribe  - STT"
    echo "  GET  http://127.0.0.1:18790/health      - Health"
    echo ""
    echo "Test TTS:"
    echo "  curl -X POST http://127.0.0.1:18790/synthesize -d 'Hello!' -o test.wav"
else
    echo "❌ Service failed to start. Check logs:"
    echo "  tail -f $LOG_DIR/stella-voice.err.log"
    exit 1
fi
```

### scripts/stella-tts.sh

```shell
#!/bin/bash
# Stella TTS - Local text-to-speech via FluidAudio Kokoro (af_sky voice)
# Usage: stella-tts.sh "Text to speak" [output.wav|output.mp3]
#
# The TTS daemon must be running (com.stella.tts launchd service)
# Returns WAV audio to stdout or specified file (auto-converts to MP3 if .mp3 extension)

set -e

TEXT="$1"
OUTPUT="${2:--}"  # Default to stdout

if [ -z "$TEXT" ]; then
    echo "Usage: stella-tts.sh \"Text to speak\" [output.wav|output.mp3]" >&2
    exit 1
fi

# Check if daemon is running
if ! curl -s http://127.0.0.1:18790/health > /dev/null 2>&1; then
    echo "Error: StellaTTS daemon not running" >&2
    echo "Start it with: launchctl load ~/Library/LaunchAgents/com.stella.tts.plist" >&2
    exit 1
fi

if [ "$OUTPUT" = "-" ]; then
    curl -s -X POST http://127.0.0.1:18790/synthesize -d "$TEXT"
else
    # Check if output should be MP3
    if [[ "$OUTPUT" == *.mp3 ]]; then
        # Generate WAV first, then convert to MP3
        TMPWAV=$(mktemp /tmp/stella-tts-XXXXXX.wav)
        curl -s -X POST http://127.0.0.1:18790/synthesize -d "$TEXT" -o "$TMPWAV"
        ffmpeg -i "$TMPWAV" -b:a 128k "$OUTPUT" -y -loglevel error 2>/dev/null
        rm -f "$TMPWAV"
    else
        curl -s -X POST http://127.0.0.1:18790/synthesize -d "$TEXT" -o "$OUTPUT"
    fi
    echo "$OUTPUT"
fi
```

### sources/Package.swift

```swift
// swift-tools-version:5.9
import PackageDescription

let package = Package(
    name: "StellaVoice",
    platforms: [.macOS(.v14)],
    dependencies: [
        .package(url: "https://github.com/FluidInference/FluidAudio.git", from: "0.12.0"),
        .package(url: "https://github.com/hummingbird-project/hummingbird.git", from: "2.0.0"),
    ],
    targets: [
        .executableTarget(
            name: "StellaVoice",
            dependencies: [
                .product(name: "FluidAudio", package: "FluidAudio"),
                .product(name: "FluidAudioTTS", package: "FluidAudio"),
                .product(name: "Hummingbird", package: "hummingbird"),
            ]
        ),
    ]
)
```

### sources/Sources/StellaVoice/main.swift

```swift
import Foundation
import FluidAudio
import FluidAudioTTS
import Hummingbird
import NIOCore

// ============ TTS Service ============

actor TTSService {
    private var manager: KokoroTtsManager?
    private let voice: String
    
    init(voice: String) {
        self.voice = voice
    }
    
    func initialize() async throws {
        let mgr = KokoroTtsManager(defaultVoice: voice)
        try await mgr.initialize(preloadVoices: [voice])
        self.manager = mgr
    }
    
    func synthesize(text: String, speed: Float = 1.0, deEss: Bool = true) async throws -> Data {
        guard let mgr = manager else {
            throw VoiceError.notInitialized
        }
        return try await mgr.synthesize(text: text, voice: voice, voiceSpeed: speed, deEss: deEss)
    }
}

// ============ STT Service ============

actor STTService {
    private var asrManager: AsrManager?
    private var models: AsrModels?
    
    func initialize() async throws {
        models = try await AsrModels.downloadAndLoad(version: .v3)
        let manager = AsrManager(config: .default)
        try await manager.initialize(models: models!)
        self.asrManager = manager
    }
    
    func transcribe(audioData: Data) async throws -> String {
        guard let manager = asrManager else {
            throw VoiceError.notInitialized
        }
        
        // Write to temp file (AsrManager needs a file URL for non-streaming)
        let tempURL = FileManager.default.temporaryDirectory.appendingPathComponent("stt_\(UUID().uuidString).wav")
        try audioData.write(to: tempURL)
        defer { try? FileManager.default.removeItem(at: tempURL) }
        
        let result = try await manager.transcribe(tempURL)
        return result.text
    }
}

// ============ Errors ============

enum VoiceError: Error {
    case notInitialized
    case invalidAudio
}

// ============ Request Types ============

struct SynthesizeRequest: Codable {
    let text: String
    let speed: Float?
    let deEss: Bool?
}

// ============ Main ============

@main
struct StellaVoice {
    static func main() async throws {
        print("🚀 StellaVoice starting (TTS + STT)...")
        
        // Initialize TTS
        print("📦 Loading TTS model (Kokoro af_sky)...")
        let ttsStart = Date()
        let tts = TTSService(voice: "af_sky")
        try await tts.initialize()
        print("✅ TTS loaded in \(String(format: "%.2f", Date().timeIntervalSince(ttsStart)))s")
        
        // Initialize STT
        print("📦 Loading STT model (Parakeet v3)...")
        let sttStart = Date()
        let stt = STTService()
        try await stt.initialize()
        print("✅ STT loaded in \(String(format: "%.2f", Date().timeIntervalSince(sttStart)))s")
        
        // Create HTTP server
        let router = Router()
        
        router.get("/health") { _, _ in
            return "ok"
        }
        
        // ========== TTS Endpoints ==========
        
        router.post("/synthesize") { request, context in
            let body = try await request.body.collect(upTo: 1024 * 1024)
            let text = String(buffer: body)
            guard !text.isEmpty else {
                return Response(status: .badRequest)
            }
            
            let speed = request.uri.queryParameters.get("speed").flatMap { Float($0) } ?? 1.0
            let deEss = request.uri.queryParameters.get("deess").map { $0 != "false" } ?? true
            
            let start = Date()
            let audio = try await tts.synthesize(text: text, speed: speed, deEss: deEss)
            let elapsed = Date().timeIntervalSince(start)
            
            print("🎤 TTS: \(text.count) chars in \(String(format: "%.3f", elapsed))s")
            
            return Response(
                status: .ok,
                headers: [.contentType: "audio/wav"],
                body: .init(byteBuffer: ByteBuffer(data: audio))
            )
        }
        
        router.post("/synthesize/json") { request, context in
            let body = try await request.body.collect(upTo: 1024 * 1024)
            let decoder = JSONDecoder()
            guard let req = try? decoder.decode(SynthesizeRequest.self, from: body) else {
                return Response(status: .badRequest)
            }
            
            let start = Date()
            let audio = try await tts.synthesize(text: req.text, speed: req.speed ?? 1.0, deEss: req.deEss ?? true)
            let elapsed = Date().timeIntervalSince(start)
            
            print("🎤 TTS: \(req.text.count) chars in \(String(format: "%.3f", elapsed))s")
            
            return Response(
                status: .ok,
                headers: [.contentType: "audio/wav"],
                body: .init(byteBuffer: ByteBuffer(data: audio))
            )
        }
        
        // ========== STT Endpoints ==========
        
        router.post("/transcribe") { request, context in
            let body = try await request.body.collect(upTo: 10 * 1024 * 1024)  // 10MB max
            let audioData = Data(buffer: body)
            
            guard !audioData.isEmpty else {
                return Response(status: .badRequest)
            }
            
            let start = Date()
            let text = try await stt.transcribe(audioData: audioData)
            let elapsed = Date().timeIntervalSince(start)
            
            print("👂 STT: \(String(format: "%.3f", elapsed))s -> \"\(text.prefix(50))...\"")
            
            // Return JSON with transcript
            let response = ["text": text]
            let jsonData = try JSONEncoder().encode(response)
            
            return Response(
                status: .ok,
                headers: [.contentType: "application/json"],
                body: .init(byteBuffer: ByteBuffer(data: jsonData))
            )
        }
        
        let app = Application(
            router: router,
            configuration: .init(address: .hostname("127.0.0.1", port: 18790))
        )
        
        print("🎧 StellaVoice listening on http://127.0.0.1:18790")
        print("   TTS:")
        print("     POST /synthesize         - text body -> WAV")
        print("     POST /synthesize/json    - {text, speed?, deEss?} -> WAV")
        print("   STT:")
        print("     POST /transcribe         - WAV body -> {text}")
        print("   GET  /health               - health check")
        
        try await app.run()
    }
}
```

