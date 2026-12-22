---
name: announcer
description: "Announce text throughout the house via AirPlay speakers using Airfoil + ElevenLabs TTS."
summary: "House-wide TTS announcements via AirPlay speakers, Airfoil, and ElevenLabs."
version: 1.2.1
homepage: https://github.com/odrobnik/announcer-skill
metadata:
  {
    "openclaw":
      {
        "emoji": "📢",
        "requires": { "bins": ["python3", "ffmpeg"], "apps": ["Airfoil"], "env": ["ELEVENLABS_API_KEY"], "skills": ["elevenlabs"], "platform": "macos" },
      },
  }
---

# Announcer

Play TTS announcements through AirPlay speakers via Airfoil and ElevenLabs.

## How It Works

1. Generate speech via ElevenLabs (high-quality opus → stereo MP3)
2. Connect to AirPlay speakers via Airfoil
3. Play an optional chime (gong) followed by the announcement
4. Disconnect speakers after playback

## Setup

See [SETUP.md](SETUP.md) for prerequisites and setup instructions.

## Usage

```bash
# Announce to all configured speakers
python3 skills/announcer/scripts/announce.py "Dinner is ready!"

# Announce to specific speakers only
python3 skills/announcer/scripts/announce.py "Wake up!" --speakers "Kids Room"

# Skip the chime
python3 skills/announcer/scripts/announce.py "Quick note" --no-gong
```

## File Structure

```
announcer/
├── SKILL.md
├── assets/
│   └── gong_stereo.mp3      # Announcement chime
└── scripts/
    └── announce.py           # Main announcement script
```

User config (not part of skill):
```
~/clawd/announcer/
└── config.json               # Speaker list, voice, audio settings
```

## [Additional Markdown]

### ARTICLE.md

# Building a Whole-House Announcement System with AirPlay, Airfoil, and ElevenLabs

My house is full of AirPlay speakers — HomePods in the living room, kitchen, kids' rooms, office, even the wellness area. Apple's Intercom feature lets me broadcast my voice to all of them, which is handy. But what if I want to send *arbitrary* audio? A text-to-speech announcement with a nice voice? A chime before the message? Intercom can't do that.

So I built [Announcer](https://github.com/odrobnik/announcer-skill), an [OpenClaw](https://openclaw.ai) skill that beams a 4-tone gong followed by a custom TTS announcement to every speaker in the house simultaneously.

It sounds simple. It wasn't.

## The AirPlay Quirks

The core idea is straightforward: generate speech audio, pipe it through [Airfoil](https://rogueamoeba.com/airfoil/) (Rogue Amoeba's excellent AirPlay routing app), and play it on all speakers. But AirPlay has opinions.

**Speakers need time to wake up.** AirPlay speakers — especially HomePods that have been idle — don't connect instantly. You can't just fire audio and hope for the best. The script had to learn patience: connect to all configured speakers, then poll their connection status until every single one reports back as online. I settled on a 30-second timeout with per-second status checks. Most speakers connect within 5-10 seconds, but some sleepy ones need the full window.

**You have to wait for the audio to finish.** This sounds obvious, but when you're controlling Airfoil programmatically via AppleScript and playing audio through `afplay`, you need to make sure you don't disconnect the speakers before the AirPlay buffer has flushed. A premature disconnect means the last second of your announcement gets swallowed. I added a 3-second grace period after playback before tearing down the connections.

**AirPlay demands stereo.** This one caught me off guard. ElevenLabs generates mono audio by default — perfectly fine for headphones or a single speaker. But AirPlay silently refuses to play mono files on some speakers, or plays them at reduced volume on others. The fix? ffmpeg to the rescue:

```bash
ffmpeg -y -i input.opus -ac 2 -ar 48000 -c:a libmp3lame -b:a 256k output.mp3
```

That `-ac 2` flag converts mono to stereo, and while we're at it, we upsample to 48kHz at 256kbps for clean AirPlay-quality audio.

## The ElevenLabs Skill

The voice generation comes from another skill I just published: [ElevenLabs](https://github.com/odrobnik/elevenlabs-skill). It's a Python toolkit that wraps the ElevenLabs API into a set of focused command-line tools:

- **`speech.py`** — Text-to-speech with any ElevenLabs voice, supporting all output formats from low-bitrate MP3 to high-quality Opus
- **`sfx.py`** — Sound effect generation from text prompts ("cinematic boom", "rain on a window"), with loop support
- **`music.py`** — Full music generation for intros, background beds, and transitions
- **`voices.py`** — List and manage your voice library
- **`voiceclone.py`** — Instant voice cloning from audio samples, with noise removal
- **`quota.py`** — Monitor your subscription usage with a visual progress bar

Each tool is self-contained, takes standard CLI arguments, and outputs to a file. This makes them easy to compose — which is exactly what the Announcer skill does, calling `speech.py` to generate the announcement audio before routing it through Airfoil.

## The Bigger Picture: ClawdCast

Both of these skills feed into a larger project I'm working on: **ClawdCast**, a podcast production studio powered by AI. The idea is to produce full audio podcasts with AI-generated dialogue, music, and sound effects — complete with timeline editing, mixing, and video rendering.

ClawdCast uses the ElevenLabs skill for voice synthesis (multiple characters with distinct voices), music generation (intro jingles, background beds), and sound effects (transitions, ambient audio). It's still a work in progress, but the foundation is solid: the same battle-tested audio pipeline that makes house announcements sound good also makes podcast episodes sound professional.

## Try It

Both skills are available on [ClawHub](https://clawhub.com) and GitHub:

- **Announcer**: [GitHub](https://github.com/odrobnik/announcer-skill) · [ClawHub](https://www.clawhub.com/skills/announcer)
- **ElevenLabs**: [GitHub](https://github.com/odrobnik/elevenlabs-skill) · [ClawHub](https://www.clawhub.com/skills/elevenlabs)

You'll need [Airfoil](https://rogueamoeba.com/airfoil/) for the speaker routing, an [ElevenLabs](https://elevenlabs.io) API key for the voice generation, and [OpenClaw](https://openclaw.ai) to tie it all together.

Now if you'll excuse me, I need to announce that dinner is ready. In style. 📢

### SETUP.md

# Announcer - Setup Instructions

## Prerequisites

### Required Software

- **macOS** — This skill requires Airfoil, which is macOS-only
- **Airfoil** (Rogue Amoeba) — Must be running on the host Mac
  - Download from: https://rogueamoeba.com/airfoil/
- **Python 3** — For running the announcement script
- **ffmpeg** — For audio format conversion
  ```bash
  brew install ffmpeg
  ```

### API Keys

- **ElevenLabs API key** — Required for TTS generation
  - Sign up at: https://elevenlabs.io
  - Set environment variable: `ELEVENLABS_API_KEY`

### Dependencies

- **elevenlabs skill** — Sibling skill for TTS generation (must be installed)

## Configuration

User config lives at `~/clawd/announcer/config.json`:

```json
{
  "speakers": ["Living (2)", "Kitchen", "Office"],
  "excluded": ["Computer"],
  "elevenlabs": {
    "voice_id": "your-voice-id",
    "format": "opus_48000_192"
  },
  "audio": {
    "output_format": "mp3",
    "stereo": true,
    "sample_rate": 48000,
    "bitrate": "256k",
    "chime_file": "gong_stereo.mp3"
  },
  "airfoil": {
    "source": "System-Wide Audio",
    "connection_timeout_seconds": 30,
    "volume": 0.7
  }
}
```

### Config Fields

| Field | Description |
|-------|-------------|
| `speakers` | AirPlay speaker names to connect |
| `excluded` | Speaker names to never connect |
| `elevenlabs.voice_id` | ElevenLabs voice to use |
| `audio.chime_file` | Chime sound file in `assets/` (set `null` to disable) |
| `airfoil.connection_timeout_seconds` | Time to wait for speakers to connect |
| `airfoil.volume` | Speaker volume (0.0–1.0) |

### Getting Your Voice ID

1. Log in to ElevenLabs dashboard
2. Go to Voice Library or Voice Lab
3. Copy the voice ID for your preferred voice
4. Add it to `config.json` under `elevenlabs.voice_id`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "odrobnik",
  "slug": "announcer",
  "displayName": "Announcer",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1770964133771,
    "commit": "https://github.com/openclaw/skills/commit/4c525a573e687c6201b67fe63e7ce660e8534271"
  },
  "history": [
    {
      "version": "1.1.3",
      "publishedAt": 1770881635570,
      "commit": "https://github.com/openclaw/skills/commit/2438a8d8ba34240484cf2a0399b9c55b66dbfc6e"
    },
    {
      "version": "1.1.2",
      "publishedAt": 1770841440269,
      "commit": "https://github.com/openclaw/skills/commit/cd0d0a9a2679151cc22fecbe3c5973fc8444bb30"
    },
    {
      "version": "1.1.1",
      "publishedAt": 1770146296371,
      "commit": "https://github.com/clawdbot/skills/commit/db548cee3583f0ed1955cc390621f3f53e970928"
    }
  ]
}
```

### scripts/announce.py

```python
#!/usr/bin/env python3
"""Announce text through AirPlay speakers via Airfoil + ElevenLabs."""

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def _sanitize_applescript_string(s: str) -> str:
    """Sanitize a string for safe embedding in AppleScript double-quoted literals.

    Escapes backslashes and double quotes to prevent injection.
    Strips control characters that could break AppleScript parsing.
    """
    # Remove control characters (except space/tab/newline)
    cleaned = "".join(c for c in s if c >= " " or c in "\t\n")
    # Escape backslashes first, then double quotes
    cleaned = cleaned.replace("\\", "\\\\").replace('"', '\\"')
    return cleaned


def _find_workspace_root() -> Path:
    """Walk up from script location to find workspace root (parent of 'skills/')."""
    env = os.environ.get("ANNOUNCER_WORKSPACE")
    if env:
        return Path(env)
    
    # Prefer CWD if it looks like a workspace (handles symlinks correctly)
    cwd = Path.cwd()
    if (cwd / "skills").is_dir():
        return cwd

    d = Path(__file__).resolve().parent
    for _ in range(6):
        if (d / "skills").is_dir() and d != d.parent:
            return d
        d = d.parent
    return Path.cwd()


SCRIPT_DIR = Path(__file__).parent
SKILL_DIR = SCRIPT_DIR.parent
WORKSPACE_ROOT = _find_workspace_root()
CONFIG_PATH = WORKSPACE_ROOT / "announcer" / "config.json"
ELEVENLABS_SPEECH = SKILL_DIR.parent / "elevenlabs" / "scripts" / "speech.py"

def load_config():
    """Load speaker config."""
    with open(CONFIG_PATH) as f:
        return json.load(f)

# Global constants from config
_config = load_config()
GONG_PATH = SKILL_DIR / "assets" / _config["audio"].get("chime_file", "gong_stereo.mp3")



def generate_tts(text: str, output_path: str, voice_id: str, fmt: str) -> bool:
    """Generate TTS audio via ElevenLabs."""
    cmd = [
        sys.executable, str(ELEVENLABS_SPEECH),
        text,
        "-v", voice_id,
        "-o", output_path,
        "--format", fmt
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"TTS error: {result.stderr}", file=sys.stderr)
        return False
    return True


def convert_to_stereo_mp3(input_path: str, output_path: str) -> bool:
    """Convert audio to stereo 48kHz MP3 for AirPlay compatibility."""
    cmd = [
        "ffmpeg", "-y",
        "-i", input_path,
        "-ac", "2",  # stereo required for AirPlay
        "-ar", "48000",
        "-c:a", "libmp3lame",
        "-b:a", "256k",
        output_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0


def setup_airfoil(speakers: list[str], volume: float = 0.7) -> bool:
    """Set Airfoil source to System-Wide Audio, connect speakers, and set volume."""
    speaker_list = '", "'.join(_sanitize_applescript_string(s) for s in speakers)
    script = f'''
    tell application "Airfoil"
        set current audio source to system source "System-Wide Audio"
        set targetSpeakers to {{"{speaker_list}"}}
        repeat with s in (every speaker)
            if (name of s) is in targetSpeakers then
                connect to s
                set (volume of s) to {volume}
            else
                disconnect from s
            end if
        end repeat
        return "ok"
    end tell
    '''
    result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=30)
    return result.returncode == 0


def wait_for_connections(speakers: list[str], timeout: int = 30) -> bool:
    """Wait until all target speakers are connected and report which ones fail."""
    speaker_list = '", "'.join(_sanitize_applescript_string(s) for s in speakers)
    
    # Script to get detailed connection status
    script = f'''
    tell application "Airfoil"
        set targetSpeakers to {{"{speaker_list}"}}
        set statusList to {{}}
        repeat with s in (every speaker)
            if (name of s) is in targetSpeakers then
                set end of statusList to (name of s) & "|" & (connected of s as text)
            end if
        end repeat
        return statusList
    end tell
    '''
    
    target_count = len(speakers)
    start = time.time()
    last_status = None
    
    while time.time() - start < timeout:
        result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            try:
                # Parse output: ["Speaker1|true", "Speaker2|false", ...]
                status_lines = result.stdout.strip().split(", ")
                connected = []
                disconnected = []
                
                for line in status_lines:
                    if "|" in line:
                        speaker, is_connected = line.rsplit("|", 1)
                        if is_connected.lower() == "true":
                            connected.append(speaker)
                        else:
                            disconnected.append(speaker)
                
                connected_count = len(connected)
                
                # Only print update if status changed
                if connected_count != last_status:
                    print(f"  {connected_count}/{target_count} speakers connected...", file=sys.stderr)
                    last_status = connected_count
                
                # All connected!
                if connected_count >= target_count:
                    return True
                
            except (ValueError, AttributeError) as e:
                print(f"  Parse error: {e}", file=sys.stderr)
        
        time.sleep(1)
    
    # Timeout - report which speakers failed
    result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=5)
    if result.returncode == 0:
        try:
            status_lines = result.stdout.strip().split(", ")
            connected = []
            disconnected = []
            
            for line in status_lines:
                if "|" in line:
                    speaker, is_connected = line.rsplit("|", 1)
                    if is_connected.lower() == "true":
                        connected.append(speaker)
                    else:
                        disconnected.append(speaker)
            
            print(f"Warning: Only {len(connected)}/{target_count} speakers connected after {timeout}s", file=sys.stderr)
            if connected:
                print(f"  ✓ Connected: {', '.join(connected)}", file=sys.stderr)
            if disconnected:
                print(f"  ✗ Failed: {', '.join(disconnected)}", file=sys.stderr)
        except Exception as e:
            print(f"  Could not determine failed speakers: {e}", file=sys.stderr)
    
    return False


def play_audio(path: str):
    """Play audio through Terminal (picked up by Airfoil)."""
    subprocess.run(["afplay", path])


def disconnect_all():
    """Disconnect all speakers after announcement."""
    script = '''
    tell application "Airfoil"
        repeat with s in (every speaker)
            disconnect from s
        end repeat
    end tell
    '''
    subprocess.run(["osascript", "-e", script], capture_output=True)


def list_speakers(as_json: bool = False):
    """List all speakers visible to Airfoil with connection status."""
    script = '''
    tell application "Airfoil"
        set speakerList to {}
        repeat with s in (every speaker)
            set end of speakerList to (name of s) & "|" & (connected of s as text)
        end repeat
        return speakerList
    end tell
    '''
    result = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=10)
    if result.returncode != 0:
        print("Error: Could not query Airfoil. Is it running?", file=sys.stderr)
        sys.exit(1)

    config = load_config()
    configured = set(config.get("speakers", []))
    excluded = set(config.get("excluded", []))

    speakers = []
    for entry in result.stdout.strip().split(", "):
        if "|" not in entry:
            continue
        name, connected = entry.rsplit("|", 1)
        speakers.append({
            "name": name,
            "connected": connected.lower() == "true",
            "configured": name in configured,
            "excluded": name in excluded,
        })

    speakers.sort(key=lambda s: (not s["configured"], s["excluded"], s["name"]))

    if as_json:
        json.dump(speakers, sys.stdout, indent=2)
        print()
    else:
        for s in speakers:
            status = "🟢" if s["connected"] else "⚪"
            tag = ""
            if s["configured"]:
                tag = " [configured]"
            elif s["excluded"]:
                tag = " [excluded]"
            print(f"  {status} {s['name']}{tag}")
        print(f"\n{len(speakers)} speakers found, {sum(1 for s in speakers if s['configured'])} configured")


def cmd_say(args):
    """Handle the 'say' subcommand."""
    config = load_config()

    if args.speakers:
        speakers = [s.strip() for s in args.speakers.split(",")]
    else:
        speakers = config["speakers"]

    voice_id = config["elevenlabs"].get("voice_id", "onwK4e9ZLuTAKqWW03F9")
    fmt = config["elevenlabs"].get("format", "opus_48000_192")

    with tempfile.TemporaryDirectory() as tmpdir:
        opus_path = os.path.join(tmpdir, "tts.opus")
        mp3_path = os.path.join(tmpdir, "tts.mp3")

        print("Generating TTS...", file=sys.stderr)
        if not generate_tts(args.text, opus_path, voice_id, fmt):
            sys.exit(1)

        print("Converting to stereo MP3...", file=sys.stderr)
        if not convert_to_stereo_mp3(opus_path, mp3_path):
            print("Conversion failed", file=sys.stderr)
            sys.exit(1)

        print(f"Setting up Airfoil ({len(speakers)} speakers)...", file=sys.stderr)
        volume = config["airfoil"].get("volume", 0.7)
        if not setup_airfoil(speakers, volume):
            print("Airfoil setup failed", file=sys.stderr)
            sys.exit(1)

        print("Waiting for connections...", file=sys.stderr)
        if not wait_for_connections(speakers):
            print("Warning: Not all speakers connected in time", file=sys.stderr)

        if GONG_PATH.exists() and not args.no_gong:
            print("Playing gong...", file=sys.stderr)
            play_audio(str(GONG_PATH))
            time.sleep(0.3)

        print("Playing announcement...", file=sys.stderr)
        play_audio(mp3_path)

        if not args.keep_connected:
            time.sleep(3)
            disconnect_all()

    print("Done!", file=sys.stderr)


def cmd_speakers(args):
    """Handle the 'speakers' subcommand."""
    list_speakers(as_json=args.json)


def main():
    parser = argparse.ArgumentParser(description="Announce text via AirPlay speakers")
    sub = parser.add_subparsers(dest="command")

    # 'speakers' subcommand
    sp_list = sub.add_parser("speakers", help="List all Airfoil speakers")
    sp_list.add_argument("--json", action="store_true", help="Output as JSON")

    # 'say' subcommand
    sp_say = sub.add_parser("say", help="Announce text")
    sp_say.add_argument("text", help="Text to announce")
    sp_say.add_argument("--speakers", help="Comma-separated speaker names (default: all configured)")
    sp_say.add_argument("--keep-connected", action="store_true", help="Don't disconnect after announcement")
    sp_say.add_argument("--no-gong", action="store_true", help="Skip the announcement gong")

    args = parser.parse_args()

    # Backward compat: no subcommand = legacy positional text
    if args.command is None:
        # Check if there's a positional arg that looks like text
        if len(sys.argv) > 1 and sys.argv[1] not in ("speakers", "say", "-h", "--help"):
            # Legacy mode: treat first arg as text
            args.command = "say"
            args.text = " ".join(sys.argv[1:])
            args.speakers = None
            args.keep_connected = False
            args.no_gong = False
        else:
            parser.print_help()
            sys.exit(1)

    if args.command == "speakers":
        cmd_speakers(args)
    elif args.command == "say":
        cmd_say(args)


if __name__ == "__main__":
    main()
```

