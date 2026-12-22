---
name: record
description: macOS CLI tool for recording audio (microphone), screen (video/screenshot), and camera (video/photo) from the terminal. Use when the user or an AI agent needs to: (1) record microphone audio, (2) capture screen video or screenshot, (3) capture camera video or photo, (4) list available devices/displays/cameras, or any task involving audio/video/image capture on macOS via the command line. Trigger on keywords like: record, microphone, screen capture, screenshot, screen recording, camera, webcam, photo, audio capture.
---

# record CLI

A macOS command-line tool for recording audio, screen, and camera output. Designed for both human users and AI agents operating in a terminal.

Output file paths are printed to **stdout**. Status messages go to **stderr**, making the tool pipeline-friendly.

## IMPORTANT: User Consent Required

**Always ask the user for explicit permission before running any recording command.** Recording audio (microphone), screen, or camera captures sensitive data and may be unexpected. Before executing `record audio`, `record screen`, or `record camera`, confirm with the user that they intend to record, what will be captured, and the duration. Listing devices (`--list-devices`, `--list-displays`, `--list-windows`, `--list-cameras`) and taking screenshots (`--screenshot`) are less intrusive but should still be confirmed if not explicitly requested.

## Installation

```bash
brew install atacan/tap/record
```

## Quick Reference

```bash
# Audio
record audio --duration 10                    # Record 10s of audio
record audio --duration 5 --json              # JSON output with file path

# Screen
record screen --duration 5                    # Record screen for 5s
record screen --screenshot                    # Take a screenshot
record screen --screenshot --output /tmp/s.png

# Camera
record camera --duration 5                    # Record webcam for 5s
record camera --photo                         # Take a photo
```

## Subcommands

| Subcommand | Purpose |
|---|---|
| `record audio` | Record from microphone |
| `record screen` | Record screen video or take a screenshot |
| `record camera` | Record from webcam or take a photo |

Each subcommand has its own `--help` flag with full option details.

## Key Patterns for AI Agents

### Get the output file path

The tool prints the output file path to stdout. Capture it:

```bash
FILE=$(record audio --duration 5)
echo "Recorded to: $FILE"
```

### Use --json for structured output

All subcommands support `--json` to emit machine-readable JSON to stdout:

```bash
record audio --duration 5 --json
```

### Use --duration for non-interactive recording

Without `--duration`, the tool waits for a keypress to stop (requires a real TTY). AI agents should always pass `--duration <seconds>` to ensure the command terminates.

### List available devices

```bash
record audio --list-devices
record screen --list-displays
record screen --list-windows
record camera --list-cameras
```

Add `--json` for structured output.

### Control output location

```bash
record audio --duration 5 --output /tmp/recording.m4a
record screen --screenshot --output /tmp/screen.png --overwrite
```

Without `--output`, files are saved to a temporary directory.

### Screen recording with audio

```bash
record screen --duration 10 --audio system    # system audio only
record screen --duration 10 --audio mic       # microphone only
record screen --duration 10 --audio both      # system + mic
```

### Capture a specific window or display

```bash
record screen --screenshot --window "Safari"
record screen --duration 5 --display primary
```

## macOS Permissions

The terminal app (Terminal, iTerm2, etc.) must have the relevant permission enabled in **System Settings > Privacy & Security**:

- **Microphone** - for `record audio` and `record camera --audio`
- **Screen Recording** - for `record screen`
- **Camera** - for `record camera`

## Troubleshooting

If a command fails or behaves unexpectedly, run:

```bash
record <subcommand> --help
```

The `--help` output always reflects the installed version and is the authoritative reference.

## Detailed Command References

For full option listings and advanced usage:

- **Audio**: See [references/audio.md](references/audio.md)
- **Screen**: See [references/screen.md](references/screen.md)
- **Camera**: See [references/camera.md](references/camera.md)

## [Additional Markdown]

### references/audio.md

# record audio - Full Reference

## Options

| Option | Description | Default |
|---|---|---|
| `--duration <seconds>` | Stop after N seconds. Without it, press stop key. | - |
| `--output <path>` | File or directory for output. | temp dir |
| `--name <pattern>` | Filename pattern (strftime tokens, `{uuid}`, `{chunk}`). | `micrec-%Y%m%d-%H%M%S` |
| `--overwrite` | Overwrite existing output file. | false |
| `--json` | Print JSON to stdout. | false |
| `--source <mic\|system\|both>` | Capture source selection. | `mic` |
| `--list-devices` | List input devices and exit. | - |
| `--list-displays` | List displays for system audio capture and exit. | - |
| `--list-formats` | List audio formats and exit. | - |
| `--list-qualities` | List encoder qualities and exit. | - |
| `--display <id\|primary>` | Display to use for system audio capture. | primary |
| `--device <uid\|name>` | Input device UID or name (mic source only). | system default |
| `--stop-key <char>` | Stop key (single ASCII char). | `s` |
| `--pause-key <char>` | Pause key. | `p` |
| `--resume-key <char>` | Resume key. | `r` |
| `--silence-db <dBFS>` | Silence threshold (e.g. `-50`) for mic source. Requires `--silence-duration`. | - |
| `--silence-duration <s>` | Stop after N seconds of silence (mic source). Requires `--silence-db`. | - |
| `--max-size <MB>` | Stop when file reaches this size in MB. | - |
| `--split <seconds>` | Split into chunks. Output must be a directory. | - |
| `--sample-rate <Hz>` | Sample rate. | 44100 (mic), 48000 (system/both) |
| `--channels <count>` | Channel count. | 1 (mic), 2 (system/both) |
| `--system-gain <multiplier>` | Gain multiplier for system audio (`system`/`both`). | 1.0 |
| `--bit-rate <bps>` | Encoder bit rate. Ignored for linearPCM. | 128000 |
| `--format <format>` | Audio format. | aac |
| `--quality <quality>` | Encoder quality. | high |

## Supported Formats

| Format | Extension |
|---|---|
| `aac` | `.m4a` |
| `alac` | `.m4a` |
| `linearPCM` | `.caf` |
| `appleIMA4` | `.caf` |
| `ulaw` | `.caf` |
| `alaw` | `.caf` |

Source compatibility:
- `--source mic`: all formats above.
- `--source system|both`: `aac`, `alac`.

## Examples

```bash
# Basic timed recording
record audio --duration 5

# Record system audio only
record audio --source system --duration 5

# Record system + mic audio mixed into one track
record audio --source both --display primary --duration 10

# Boost system audio in mixed capture
record audio --source both --system-gain 2.0 --duration 10

# Record with specific device
record audio --device "MacBook Pro Microphone" --duration 10

# List displays for system capture selection
record audio --list-displays

# High-quality AAC recording
record audio --format aac --sample-rate 48000 --channels 2 --quality high --duration 30

# Auto-stop on silence
record audio --silence-db -50 --silence-duration 3

# Split into 30-second chunks
record audio --split 30 --output /tmp

# Custom filename pattern
record audio --output /tmp --name "meeting-%Y%m%d-%H%M%S-{uuid}"

# Save to specific file, overwrite if exists
record audio --output /tmp/meeting.m4a --overwrite --duration 60

# JSON output
record audio --duration 5 --json
```

## Notes

- Pause/resume keys work only with a real TTY.
- If `--pause-key` and `--resume-key` are the same, the key toggles pause/resume.
- With `--split --json`, output is NDJSON (one JSON object per chunk).
- `--source system` and `--source both` require Screen Recording permission.
- `--system-gain` boosts system audio before mixing/encoding. Large values can clip; start near `1.2` to `2.0`.

### references/camera.md

# record camera - Full Reference

## Options

| Option | Description | Default |
|---|---|---|
| `--list-cameras` | List available cameras and exit. | - |
| `--camera <id\|name>` | Camera ID or name substring. | system default |
| `--mode <video\|photo>` | Capture mode. | video |
| `--photo` | Alias for `--mode photo`. | - |
| `--duration <seconds>` | Stop recording after N seconds (video only). | - |
| `--output <path>` | File or directory for output. | temp dir |
| `--name <pattern>` | Filename pattern (strftime tokens, `{uuid}`, `{chunk}`). | - |
| `--overwrite` | Overwrite existing output file. | false |
| `--json` | Print JSON to stdout. | false |
| `--stop-key <char>` | Stop key. | `s` |
| `--max-size <MB>` | Stop when file reaches this size in MB (video only). | - |
| `--split <seconds>` | Split into chunks (video only). Output must be a directory. | - |
| `--fps <fps>` | Frames per second (video only). | - |
| `--resolution <WxH>` | Capture resolution (e.g. `1280x720`). | - |
| `--audio` | Record from default microphone (video only). | false |
| `--photo-format <format>` | Photo format: `jpeg`, `heic` (photo only). | jpeg |

## Examples

```bash
# Record webcam for 5 seconds
record camera --duration 5

# Take a photo
record camera --photo
record camera --photo --photo-format heic

# Record with specific camera
record camera --camera "FaceTime" --duration 10

# Record at specific resolution
record camera --resolution 1280x720 --fps 30 --duration 10

# Record with microphone audio
record camera --audio --duration 5

# Split into chunks
record camera --split 30 --output /tmp

# List cameras
record camera --list-cameras
record camera --list-cameras --json
```

### references/screen.md

# record screen - Full Reference

## Options

| Option | Description | Default |
|---|---|---|
| `--duration <seconds>` | Stop after N seconds. | - |
| `--output <path>` | File or directory for output. | temp dir |
| `--name <pattern>` | Filename pattern (strftime tokens, `{uuid}`, `{chunk}`). | - |
| `--overwrite` | Overwrite existing output file. | false |
| `--json` | Print JSON to stdout. | false |
| `--list-displays` | List available displays and exit. | - |
| `--list-windows` | List available windows and exit. | - |
| `--display <id\|primary>` | Capture a display by ID or `primary`. | - |
| `--window <id\|title>` | Capture a window by ID or title/app substring. | - |
| `--stop-key <char>` | Stop key. | `s` |
| `--pause-key <char>` | Pause key. | `p` |
| `--resume-key <char>` | Resume key. | `r` |
| `--max-size <MB>` | Stop when file reaches this size in MB. | - |
| `--split <seconds>` | Split into chunks. Output must be a directory. | - |
| `--fps <fps>` | Frames per second. | 30 |
| `--codec <codec>` | Video codec: `h264`, `hevc`, `prores`. | h264 |
| `--bit-rate <bps>` | Video bit rate (h264/hevc only). | - |
| `--scale <factor>` | Scale factor (e.g. `0.5` for half size). | 1 |
| `--hide-cursor` | Hide cursor in recording. | false |
| `--show-clicks` | Show mouse click highlights (macOS 15+). | false |
| `--region <spec>` | Capture region as `x,y,w,h`. | full area |
| `--audio <mode>` | Audio: `none`, `system`, `mic`, `both`. | none |
| `--audio-sample-rate <Hz>` | Audio sample rate. | 48000 |
| `--audio-channels <count>` | Audio channels. | 2 |
| `--system-gain <multiplier>` | Gain multiplier for system audio with `system`/`both`. | 1.0 |
| `--screenshot` | Capture a single screenshot instead of video. | false |

## Region Specification

Region values can be pixels, fractions (0..1), or percentages:

```bash
--region 100,200,1280,720       # pixels
--region 0.1,0.1,0.8,0.8       # fractions
--region 10%,10%,80%,80%        # percentages
--region center:80%x80%         # centered
```

## Examples

```bash
# Record screen for 5 seconds
record screen --duration 5

# Take a screenshot
record screen --screenshot
record screen --screenshot --output /tmp/screen.png

# Screenshot of a specific window
record screen --screenshot --window "Safari"

# Screenshot of a region
record screen --screenshot --region 10%,10%,80%,80%

# Record specific display
record screen --duration 10 --display primary --fps 60

# Record with system audio
record screen --duration 10 --audio system

# Record with system + mic mixed into one audio track
record screen --duration 10 --audio both

# Boost system audio in mixed capture
record screen --duration 10 --audio both --system-gain 1.8

# Record with HEVC codec at lower resolution
record screen --duration 10 --codec hevc --scale 0.5

# Split into 30-second chunks
record screen --split 30 --output /tmp

# List available targets
record screen --list-displays
record screen --list-windows --json
```

## Notes

- `--audio mic` and `--audio both` require Microphone permission.
- `--audio system` and `--audio both` require Screen Recording permission.
- `--system-gain` boosts system audio before mixing/encoding. Large values can clip; start near `1.2` to `2.0`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "atacan",
  "slug": "record",
  "displayName": "Record screen, microphone or camera from macOS terminal",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1770578823245,
    "commit": "https://github.com/openclaw/skills/commit/206491ff0b3a6260232d361045745b36c01214ee"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770491222024,
      "commit": "https://github.com/openclaw/skills/commit/0161551d4e50d86b39d865e166278d235c7ee9c2"
    }
  ]
}
```

