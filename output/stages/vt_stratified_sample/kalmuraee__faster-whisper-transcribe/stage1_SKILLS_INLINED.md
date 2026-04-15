# Voice Transcription Skill

Transcribes voice messages using Faster Whisper (local, privacy-first).

## Requirements

```bash
pip3 install --break-system-packages faster-whisper
```

## Usage

```bash
# Transcribe a voice file
voice-transcribe /path/to/audio.ogg

# Or use with media path
voice-transcribe ~/.openclaw/media/inbound/file_xxx.ogg
```

## Models

- `tiny` - Fastest, lowest accuracy (default)
- `base` - Balanced
- `small` - Better accuracy
- `medium` - High accuracy (requires more RAM)

## Output

Returns transcribed text from voice messages.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kalmuraee",
  "slug": "faster-whisper-transcribe",
  "displayName": "Faster Whisper Transcription",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771708412043,
    "commit": "https://github.com/openclaw/skills/commit/187bace70f888448d4dbdaf4d95e2b9db3eecbec"
  },
  "history": []
}
```

