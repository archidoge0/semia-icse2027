---
name: clonev
description: Clone any voice and generate speech using Coqui XTTS v2. SUPER SIMPLE - provide a voice sample (6-30 sec WAV) and text, get cloned voice audio. Supports 14+ languages. Use when the user wants to (1) Clone their voice or someone else's voice, (2) Generate speech that sounds like a specific person, (3) Create personalized voice messages, (4) Multi-lingual voice cloning (speak any language with cloned voice).
---

# CloneV Skill - Voice Cloning Made Simple

## ⚠️ CRITICAL INSTRUCTIONS FOR AI MODELS

**DO NOT** try to use Docker containers directly.
**DO NOT** try to interact with `coqui-xtts` container - it is broken and restarting.
**DO NOT** try to use APIs or servers.

**ONLY USE THE SCRIPT:** `scripts/clonev.sh`

The script handles everything automatically. Just call it with text, voice sample, and language.

---

## What This Skill Does

Clones any voice from a short audio sample and generates new speech in that voice.

**Input**: 
- Text to speak
- Voice sample (WAV file, 6-30 seconds)
- Language code

**Output**: OGG voice file (cloned voice speaking the text)

**Works with**: Any voice! Yours, a celebrity, a character, etc.

---

## The ONE Command You Need

```bash
$(scripts/clonev.sh "Your text here" /path/to/voice_sample.wav language)
```

That's it! Nothing else needed.

---

## Step-by-Step Usage (FOR AI MODELS)

### Step 1: Get the required inputs
- Text to speak (from user)
- Path to voice sample WAV file (from user)
- Language code (from user or default to `en`)

### Step 2: Run the script
```bash
VOICE_FILE=$(scripts/clonev.sh "TEXT_HERE" "/path/to/sample.wav" LANGUAGE)
```

### Step 3: Use the output
The variable `$VOICE_FILE` now contains the path to the generated OGG file.

---

## Complete Working Examples

### Example 1: Clone voice and send to Telegram
```bash
# Generate cloned voice
VOICE=$(/home/bernie/clawd/skills/clonev/scripts/clonev.sh "Hello, this is my cloned voice!" "/mnt/c/TEMP/Recording 25.wav" en)

# Send to Telegram (as voice message)
message action=send channel=telegram asVoice=true filePath="$VOICE"
```

### Example 2: Clone voice in Czech
```bash
# Generate Czech voice
VOICE=$(/home/bernie/clawd/skills/clonev/scripts/clonev.sh "Ahoj, tohle je můj hlas" "/mnt/c/TEMP/Recording 25.wav" cs)

# Send
message action=send channel=telegram asVoice=true filePath="$VOICE"
```

### Example 3: Full workflow with check
```bash
#!/bin/bash

# Generate voice
VOICE=$(/home/bernie/clawd/skills/clonev/scripts/clonev.sh "Task completed!" "/path/to/sample.wav" en)

# Verify file was created
if [ -f "$VOICE" ]; then
    echo "Success! Voice file: $VOICE"
    ls -lh "$VOICE"
else
    echo "Error: Voice file not created"
fi
```

---

## Common Language Codes

| Code | Language | Example Usage |
|------|----------|---------------|
| `en` | English | `scripts/clonev.sh "Hello" sample.wav en` |
| `cs` | Czech | `scripts/clonev.sh "Ahoj" sample.wav cs` |
| `de` | German | `scripts/clonev.sh "Hallo" sample.wav de` |
| `fr` | French | `scripts/clonev.sh "Bonjour" sample.wav fr` |
| `es` | Spanish | `scripts/clonev.sh "Hola" sample.wav es` |

Full list: en, cs, de, fr, es, it, pl, pt, tr, ru, nl, ar, zh, ja, hu, ko

---

## Voice Sample Requirements

- **Format**: WAV file
- **Length**: 6-30 seconds (optimal: 10-15 seconds)
- **Quality**: Clear audio, no background noise
- **Content**: Any speech (the actual words don't matter)

**Good samples**:
- ✅ Recording of someone speaking clearly
- ✅ No music or noise in background
- ✅ Consistent volume

**Bad samples**:
- ❌ Music or songs
- ❌ Heavy background noise
- ❌ Very short (< 6 seconds)
- ❌ Very long (> 30 seconds)

---

## ⚠️ Important Notes

### Model Download
- First use downloads ~1.87GB model (one-time)
- Model is stored at: `/mnt/c/TEMP/Docker-containers/coqui-tts/models-xtts/`
- Status: ✅ Already downloaded

### Processing Time
- Takes 20-40 seconds depending on text length
- This is normal - voice cloning is computationally intensive

---

## Troubleshooting

### "Command not found"
Make sure you're in the skill directory or use full path:
```bash
/home/bernie/clawd/skills/clonev/scripts/clonev.sh "text" sample.wav en
```

### "Voice sample not found"
- Check the path to the WAV file
- Use absolute paths (starting with `/`)
- Ensure file exists: `ls -la /path/to/sample.wav`

### "Model not found"
The model should auto-download. If not:
```bash
cd /mnt/c/TEMP/Docker-containers/coqui-tts
docker run --rm --entrypoint "" \
  -v $(pwd)/models-xtts:/root/.local/share/tts \
  ghcr.io/coqui-ai/tts:latest \
  python3 -c "from TTS.api import TTS; TTS('tts_models/multilingual/multi-dataset/xtts_v2')"
```

### Poor voice quality
- Use clearer voice sample
- Ensure no background noise
- Try different sample (some voices clone better)

---

## Quick Reference Card (FOR AI MODELS)

```
USER: "Clone my voice and say 'hello'"
→ Get: sample path, text="hello", language="en"
→ Run: VOICE=$(/home/bernie/clawd/skills/clonev/scripts/clonev.sh "hello" "/path/to/sample.wav" en)
→ Result: $VOICE contains path to OGG file
→ Send: message action=send channel=telegram asVoice=true filePath="$VOICE"
```

```
USER: "Make me speak Czech"
→ Get: sample path, text="Ahoj", language="cs"  
→ Run: VOICE=$(/home/bernie/clawd/skills/clonev/scripts/clonev.sh "Ahoj" "/path/to/sample.wav" cs)
→ Send: message action=send channel=telegram asVoice=true filePath="$VOICE"
```

---

## Output Location

Generated files are saved to:
```
/mnt/c/TEMP/Docker-containers/coqui-tts/output/clonev_output.ogg
```

The script returns this path, so you can use it directly.

---

## Summary

1. **ONLY use the script**: `scripts/clonev.sh`
2. **NEVER** try to use Docker containers directly
3. **NEVER** try to interact with the `coqui-xtts` container
4. Script handles everything automatically
5. Returns path to OGG file ready to send

**Simple. Just use the script.**

---

*Clone any voice. Speak any language. Just use the script.*

## [Additional Markdown]

### references/complete-guide.md

# CloneV Skill - Complete Reference Guide

## Overview

CloneV provides state-of-the-art voice cloning using Coqui XTTS v2. It can clone any voice from a short sample and generate speech in that voice across 14+ languages.

## Architecture

```
Voice Sample (WAV, 6-30 sec) 
    ↓
XTTS v2 Neural Network (1.87GB model)
    ↓
Voice Characteristics Extracted (tone, timbre, style)
    ↓
New Text → Synthesis → Cloned Voice Output
```

## Technical Details

### Model: XTTS v2
- **Size**: 1.87GB
- **Type**: Multi-lingual voice cloning
- **Quality**: State-of-the-art
- **Languages**: 14+ supported
- **Training data**: Thousands of speakers

### How Voice Cloning Works

1. **Voice Encoder**: Analyzes voice sample
   - Extracts speaker embedding
   - Captures unique voice characteristics
   - Creates voice "fingerprint"

2. **Text Encoder**: Processes input text
   - Converts text to phonemes
   - Applies language-specific rules
   - Prepares for synthesis

3. **Decoder**: Generates audio
   - Combines voice characteristics with text
   - Synthesizes natural-sounding speech
   - Outputs WAV file

### Performance Characteristics

| Metric | Value |
|--------|-------|
| Model loading | ~10-15 seconds (first time) |
| Processing speed | ~1.8x real-time (CPU) |
| Memory usage | ~2-3GB RAM |
| Output quality | Very high (neural) |
| Multi-lingual | Native accent in each language |

## Advanced Usage

### Batch Processing

```bash
#!/bin/bash
# Generate multiple messages with cloned voice

SAMPLE="/path/to/voice.wav"
MESSAGES=(
    "Good morning!"
    "Task completed"
    "Reminder: meeting in 5 minutes"
    "Error: connection failed"
)

for msg in "${MESSAGES[@]}"; do
    OUTPUT=$(scripts/clonev.sh "$msg" "$SAMPLE" en)
    echo "Generated: $OUTPUT"
done
```

### Multi-language Example

```bash
#!/bin/bash
# Same voice, different languages

SAMPLE="/path/to/my_voice.wav"
TEXT="Hello, how are you?"

# Speak in different languages with same voice
scripts/clonev.sh "$TEXT" "$SAMPLE" en  # English
scripts/clonev.sh "Bonjour, comment allez-vous?" "$SAMPLE" fr  # French  
scripts/clonev.sh "Hallo, wie geht es dir?" "$SAMPLE" de      # German
scripts/clonev.sh "Ciao, come stai?" "$SAMPLE" it              # Italian
```

### Custom Output Location

```bash
# Generate with custom output path
OUTPUT="/custom/path/my_voice_message.ogg"

# Run cloning
scripts/clonev.sh "Hello world" /path/sample.wav en

# Copy to custom location
cp /tmp/clonev_output.ogg "$OUTPUT"
```

## Voice Sample Best Practices

### Recording Tips

1. **Environment**
   - Quiet room
   - No echo
   - No background music/noise

2. **Microphone**
   - Use decent quality mic
   - Consistent distance (6-12 inches)
   - Avoid popping sounds

3. **Speaking**
   - Natural conversation tone
   - Normal speaking speed
   - Varied intonation (not monotone)
   - 10-15 seconds is optimal

### Sample Content Ideas

**Good content**:
- "The quick brown fox jumps over the lazy dog"
- "Hello, this is my voice for cloning purposes"
- Reading a short paragraph naturally

**Avoid**:
- Single repeated words
- Whispering or shouting
- Singing
- Heavy accent or dialect you don't want preserved

## Comparison with Other TTS

| Feature | Piper | Coqui TTS | CloneV (XTTS) |
|---------|-------|-----------|---------------|
| Voice cloning | ❌ No | ❌ No | ✅ Yes |
| Quality | Medium | High | Very High |
| Multi-lingual | Limited | Yes | Yes (14+) |
| Personalization | No | No | Yes |
| Model size | ~60MB | ~200MB | ~1.87GB |
| Speed | Fast | Medium | Slower |

## Ethical Considerations

⚠️ **Important**: Use voice cloning responsibly

- ✅ **Do**: Clone your own voice
- ✅ **Do**: Clone with explicit permission
- ✅ **Do**: Use for personal productivity
- ❌ **Don't**: Clone without consent
- ❌ **Don't**: Use for deception/fraud
- ❌ **Don't**: Impersonate others maliciously

## Troubleshooting Deep Dive

### Issue: "RuntimeError: CUDA error"
**Cause**: GPU incompatibility  
**Solution**: Already configured for CPU mode

### Issue: "Model file corrupted"
**Cause**: Interrupted download  
**Solution**: Delete model.pth and re-download

### Issue: "Voice sounds robotic"
**Cause**: Poor quality sample  
**Solution**: Use clearer, longer sample

### Issue: "Can't hear the cloned voice well"
**Cause**: Sample too quiet or noisy  
**Solution**: Re-record with better mic/conditions

### Issue: "Different accent than expected"
**Cause**: XTTS adds slight accent per language  
**Solution**: Normal behavior, varies by language

## Integration Examples

### With Cron Jobs
```bash
# Daily briefing with cloned voice
VOICE=$(scripts/clonev.sh "Good morning! Your daily briefing..." /path/sample.wav en)
message action=send channel=telegram asVoice=true filePath="$VOICE"
```

### With Monitoring
```bash
# Alert with cloned voice
if [ "$DISK_USAGE" -gt 90 ]; then
    VOICE=$(scripts/clonev.sh "Warning: Disk space critical!" /path/sample.wav en)
    message action=send channel=telegram asVoice=true filePath="$VOICE"
fi
```

### With Task Completion
```bash
# Task done notification with personal voice
complete_task() {
    local task="$1"
    VOICE=$(scripts/clonev.sh "Task completed: $task" /path/sample.wav en)
    message action=send channel=telegram asVoice=true filePath="$VOICE"
}

complete_task "Backup finished"
complete_task "Files synced"
```

## API Reference

### Docker Command Structure

```bash
docker run --rm --entrypoint "" \
  -v /models:/root/.local/share/tts \
  -v /samples:/samples \
  -v /output:/output \
  ghcr.io/coqui-ai/tts:latest \
  tts \
    --model_name tts_models/multilingual/multi-dataset/xtts_v2 \
    --text "TEXT_TO_SPEAK" \
    --speaker_wav /samples/VOICE_SAMPLE.wav \
    --language_idx LANG_CODE \
    --out_path /output/RESULT.wav
```

### Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `--text` | Yes | Text to synthesize |
| `--speaker_wav` | Yes | Path to voice sample |
| `--language_idx` | Yes | Language code (en, cs, etc.) |
| `--out_path` | Yes | Output file path |

## Future Enhancements

Possible improvements:
1. Voice mixing (blend two voices)
2. Style control (whisper, shout, etc.)
3. Real-time voice conversion
4. Voice quality enhancement
5. Batch voice cloning

---

*Clone your voice. Speak to the world.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "instant-picture",
  "slug": "clonev",
  "displayName": "Clonev",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770219757606,
    "commit": "https://github.com/clawdbot/skills/commit/3deb232fb8e8ad4a5d879905c6f66e63cf4af6ee"
  },
  "history": []
}
```

### scripts/clonev.sh

```shell
#!/bin/bash
# clonev.sh - Voice cloning using Coqui XTTS v2
# SUPER SIMPLE - clone your voice and generate speech
# Usage: clonev.sh "Your text here" /path/to/voice_sample.wav [language]
# Languages: en, cs, de, fr, es, it, pl, pt, tr, ru, nl, ar, zh, ja, hu, ko

set -e

# Default values
TEXT="${1:-Hello, this is my cloned voice speaking}"
VOICE_SAMPLE="${2:-/samples/user_voice_sample.wav}"
LANG="${3:-en}"

# Configuration
COQUI_DIR="/mnt/c/TEMP/Docker-containers/coqui-tts"
OUTPUT_WAV="${COQUI_DIR}/output/clonev_output.wav"
OUTPUT_OGG="${COQUI_DIR}/output/clonev_output.ogg"

# Handle spaces in filename - copy to samples directory
SAMPLE_BASENAME=$(basename "$VOICE_SAMPLE")
if [ ! -f "${COQUI_DIR}/voice-samples/${SAMPLE_BASENAME}" ]; then
    cp "$VOICE_SAMPLE" "${COQUI_DIR}/voice-samples/"
fi

CONTAINER_SAMPLE_PATH="/samples/${SAMPLE_BASENAME}"

echo "> Cloning voice with XTTS v2..." >&2
echo "> Text: ${TEXT:0:50}..." >&2
echo "> Voice sample: ${SAMPLE_BASENAME}" >&2
echo "> Language: $LANG" >&2

# Run XTTS voice cloning
docker run --rm --entrypoint "" \
  -v "${COQUI_DIR}/models-xtts:/root/.local/share/tts" \
  -v "${COQUI_DIR}/voice-samples:/samples" \
  -v "${COQUI_DIR}/output:/output" \
  ghcr.io/coqui-ai/tts:latest \
  tts --model_name tts_models/multilingual/multi-dataset/xtts_v2 \
      --text "$TEXT" \
      --speaker_wav "$CONTAINER_SAMPLE_PATH" \
      --language_idx "$LANG" \
      --out_path /output/clonev_output.wav >&2

# Convert to OGG for Telegram
ffmpeg -y -i "$OUTPUT_WAV" -c:a libopus -b:a 24k -vn "$OUTPUT_OGG" 2>/dev/null

# Cleanup WAV
rm -f "$OUTPUT_WAV"

# Return OGG path
echo "$OUTPUT_OGG"
```

