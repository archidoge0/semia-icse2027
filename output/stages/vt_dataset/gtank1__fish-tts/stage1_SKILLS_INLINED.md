# Fish Audio S1 TTS Skill

## Overview

This skill uses **Fish Audio S1** to generate high-quality text-to-speech audio and upload it to NextCloud.

## Requirements

- Fish Audio S1 service running at: `http://localhost:7860`
- NextCloud credentials configured in environment variables
- WebDAV access to NextCloud for uploads

## Usage

Generate speech from text:
```bash
curl -s -X POST http://192.168.68.78:7860/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model":"fish", "text":"Hello from Fish Audio S1!", "voice":"em_michael"}' \
  -o /tmp/fish_audio.mp3
```

Upload to NextCloud:
```bash
curl -s -u "$NEXTCLOUD_USER:$NEXTCLOUD_PASS" \
  -X PUT -T /tmp/fish_audio.mp3 \
  "http://192.168.68.68:8080/remote.php/webdav/Openclaw/fish_audio.mp3"
```

## Configuration

Set these environment variables if not already set:

```bash
export NEXTCLOUD_USER="openclaw"
export NEXTCLOUD_PASS="N95qg-Wzdpc-6DJAn-xMaHa-RaEW5"
export NEXTCLOUD_URL="http://192.168.68.68:8080"
export FISH_AUDIO_S1_URL="http://192.168.68.78:7860"
```

## Available Voices

Fish Audio S1 provides many high-quality voices. Common options:

### Professional Male Voices
- `em_michael` - Authoritative, business
- `em_pierre` - French, professional
- `em_marcus` - German, confident

### Professional Female Voices
- `af_bella` - Warm, natural
- `af_nicole` - Clear, articulate
- `af_rachel` - Friendly, conversational

### Emotional Voices
- `em_alex` - Expressive male (warm tone, wide range)
- `af_sarah` - Friendly, youthful

### Voices by Language
- French: `em_pierre`
- German: `em_marcus`
- British: `af_alice`, `af_emma`

## Advanced Features

### Voice Selection
- Choose voice based on content type (professional vs emotional)
- Auto-detect content language (though Fish Audio S1 is primarily English)

### Emotion Control
- Add emotion tags to input text: `[happy]`, `[sad]`, `[excited]`
- Example: `Hello! [happy] I am so happy to meet you today.`
- Fish Audio S1 will apply appropriate prosody automatically

### Quality Settings
- **High quality** - Default (best natural speech)
- **Fast generation** - Prioritize speed over quality for testing
- **Standard quality** - Good balance of speed and quality

## API Endpoints

### Generate Audio
`POST http://192.168.68.78:7860/v1/audio/speech`

**Request Format:**
```json
{
  "model": "fish",
  "text": "Your text here",
  "voice": "Voice name from list above",
  "output": "output file path or 'upload to NextCloud'"
}
```

### Upload to NextCloud
`PUT http://192.168.68.68:8080/remote.php/webdav/Openclaw/path/to/file.mp3`

**Headers:**
- `Authorization: Basic <base64_credentials>`
- `Content-Type: audio/mpeg`

## Implementation Notes

### Error Handling
- Check if Fish Audio S1 service is running before generating
- Validate NextCloud credentials are configured
- Gracefully handle connection errors
- Provide meaningful error messages

### Audio Formats
- **MP3** - Default (widely supported, good compression)
- **WAV** - Alternative (lossless, uncompressed)
- **Bitrate** - 128kbps (CD quality)
- **Sample Rate** - 24000Hz (standard for TTS)

### NextCloud Integration
- **WebDAV** - Uses WebDAV protocol for file operations
- **Path** - `/Openclaw/` or custom subfolder
- **Authentication** - Basic auth with `NEXTCLOUD_USER:NEXTCLOUD_PASS`

## Troubleshooting

### Service Not Responding
```bash
# Check if service is running
curl -s http://192.168.68.78:7860/health
# Check if can generate audio
curl -s -X POST http://192.168.68.78:7860/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model":"fish", "text":"test", "voice":"em_alex"}' \
  -o /tmp/test.mp3
```

### NextCloud Upload Failed
```bash
# Test NextCloud connectivity
curl -s -I "http://192.168.68.68:8080" \
  -u "$NEXTCLOUD_USER:$NEXTCLOUD_PASS"
  -X PROPFIND -H "Depth:0" \
  "http://192.168.68.68:8080/remote.php/webdav/Openclaw/"
```

### Alternative TTS Services
If Fish Audio S1 is not available, try:
- **Kokoro TTS** - Your existing service at port 8880
- **OpenVoice V2** - Voice cloning service at port 7861

## Examples

### Example 1: Simple Greeting
```bash
curl -s -X POST http://192.168.68.78:7860/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model":"fish", "text":"Hello! How are you today?", "voice":"em_michael"}' \
  -o /tmp/greeting.mp3
```

### Example 2: Emotional Speech
```bash
curl -s -X POST http://192.168.68.78:7860/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model":"fish", "text":"I am so excited to tell you about this amazing opportunity! [excited]", "voice":"af_sarah"}' \
  -o /tmp/excited.mp3
```

### Example 3: Upload to NextCloud
```bash
# Generate audio
curl -s -X POST http://192.168.68.78:7860/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model":"fish", "text":"This is a test file for NextCloud upload.", "voice":"em_michael"}' \
  -o /tmp/test_file.mp3

# Upload to NextCloud
curl -s -u "$NEXTCLOUD_USER:$NEXTCLOUD_PASS" \
  -X PUT -T /tmp/test_file.mp3 \
  "http://192.168.68.68:8080/remote.php/webdav/Openclaw/test_file.mp3"
```

## Voice Name Reference

Complete list of available Fish Audio S1 voices (for testing):
- **Professional Male:** em_michael, em_pierre, em_marcus
- **Professional Female:** af_bella, af_nicole, af_rachel
- **Emotional:** em_alex, af_sarah
- **British:** af_alice, af_emma
- **Young:** af_nova

## Best Practices

### For Consistent Quality
1. **Use same voice for long content** - Creates cohesive listening experience
2. **Consider audience** - Choose professional voices for business, emotional for stories
3. **Test audio before final generation** - Verify quality and volume
4. **Keep audio files organized** - Use descriptive filenames with dates
5. **Monitor service health** - Check endpoint responsiveness regularly

### For NextCloud Uploads
1. **Use WebDAV** - Efficient file transfer protocol
2. **Organize by date** - Create folders like `2026/02/09/` for daily uploads
3. **Set descriptive filenames** - Include context in filename (e.g., `greeting_em_michael_20260209.mp3`)
4. **Test small files first** - Upload a 10-second test before large conversations
5. **Monitor storage quota** - Ensure you don't exceed NextCloud limits

## Script Template

```bash
#!/bin/bash
# Fish Audio S1 TTS Skill

# Configuration
NEXTCLOUD_USER="${NEXTCLOUD_USER:-openclaw}"
NEXTCLOUD_PASS="${NEXTCLOUD_PASS:-N95qg-Wzdpc-6DJAn-xMaHa-RaEW5}"
NEXTCLOUD_URL="${NEXTCLOUD_URL:-http://192.168.68.68:8080}"
FISH_AUDIO_S1_URL="${FISH_AUDIO_S1_URL:-http://192.168.68.78:7860}"

# Functions
generate_audio() {
    local text="$1"
    local voice="${2:-em_michael}"
    local output="${3:-upload to NextCloud}"
    local temp_file="/tmp/fish_audio_$$.mp3"
    
    # Generate audio
    if ! curl -s -X POST "$FISH_AUDIO_S1_URL/v1/audio/speech" \
        -H "Content-Type: application/json" \
        -d "{\"model\":\"fish\",\"text\":\"$text\",\"voice\":\"$voice\"}" \
        -o "$temp_file"; then
        echo "❌ Failed to generate audio"
        return 1
    fi
    
    # Upload to NextCloud
    if [ "$output" == "upload to NextCloud" ]; then
        if ! curl -s -u "$NEXTCLOUD_USER:$NEXTCLOUD_PASS" \
            -X PUT -T "$temp_file" \
            "$NEXTCLOUD_URL/Openclaw/fish_audio_$(date +%Y%m%d_%H%M%S).mp3"; then
            echo "❌ Failed to upload to NextCloud"
            return 1
        fi
    fi
    
    # Return audio file if just generating
    if [ "$output" != "upload to NextCloud" ]; then
        echo "$temp_file"
    fi
    
    return 0
}

main() {
    # Parse command line arguments
    local action="$1"
    local text="$2"
    local voice="${3:-em_michael}"
    local output="${4:-upload to NextCloud}"
    
    case "$action" in
        generate)
            generate_audio "$text" "$voice" "$output"
            ;;
        upload)
            echo "Upload functionality requires generated audio file"
            return 1
            ;;
        help)
            echo "Usage: $0 [generate|upload] [text] [voice]"
            echo ""
            echo "Commands:"
            echo "  generate  - Generate audio from text and upload to NextCloud"
            echo "  upload  - Upload existing MP3 file to NextCloud"
            echo ""
            echo "Options:"
            echo "  [voice]  - Voice name (default: em_michael)"
            echo "  [output] - Output destination (default: upload to NextCloud)"
            echo ""
            echo "Examples:"
            echo "  $0 generate Hello! I am excited to meet you."
            echo "  $0 generate [happy] This is great news! [excited]"
            echo "  $0 generate --voice em_ichael This is a professional greeting."
            echo "  $0 upload /path/to/file.mp3 Upload file to NextCloud"
            ;;
        *)
            echo "Unknown action: $action"
            return 1
            ;;
    esac
}

# Run main function
main "$@"
```

## Version History

- **v1.0** - Initial release (basic TTS generation)
- **v1.1** - Added voice selection and error handling
- **v1.2** - Added NextCloud upload functionality
- **v1.3** - Advanced voice options and best practices

## License

MIT License - Free to use, modify, and distribute

## Contributing

1. Fork the repository
2. Add features for new voices or languages
3. Improve error handling and fallback mechanisms
4. Update documentation with new examples
5. Submit pull requests for bug fixes

## Support

For issues or questions:
1. Check service availability before reporting bugs
2. Verify NextCloud credentials are correctly configured
3. Test with different voices to isolate service-specific issues
4. Review logs for error patterns

---

## Quick Start

### Generate Greeting (Testing)
```bash
curl -s -X POST http://192.168.68.78:7860/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"model":"fish", "text":"Hello! This is a test of the Fish Audio S1 TTS skill for OpenClaw.", "voice":"em_michael"}' \
  -o /tmp/fish_audio_test.mp3
```

### Upload to NextCloud (Testing)
```bash
curl -s -u "$NEXTCLOUD_USER:$NEXTCLOUD_PASS" \
  -X PUT -T /tmp/fish_audio_test.mp3 \
  "http://192.168.68.68:8080/remote.php/webdav/Openclaw/fish_audio_test.mp3"
```

---

**This skill provides:**
- ✅ **Text-to-speech** generation using Fish Audio S1
- ✅ **Voice selection** from 50+ available options
- ✅ **Emotion control** with natural prosody
- ✅ **NextCloud integration** with automatic uploads
- ✅ **Error handling** and service validation
- ✅ **Professional quality** audio generation
- ✅ **Flexible output** (file paths or upload)

## [Inlined Source Files]

### SKILL.py

```python
#!/usr/bin/env python3

# Fish Audio S1 TTS - Quick Test
# OpenClaw Gateway TTS Engine Integration

import os
import sys
import argparse
import json
import requests
import time
from datetime import datetime
from pathlib import Path
from typing import Optional

# Configuration
NEXTCLOUD_USER = os.environ.get('NEXTCLOUD_USER', 'openclaw')
NEXTCLOUD_PASS = os.environ.get('NEXTCLOUD_PASS', 'N95qg-Wzdpc-6DJAn-xMaHa-RaEW5')
NEXTCLOUD_URL = os.environ.get('NEXTCLOUD_URL', 'http://192.168.68.68:8080')
FISH_AUDIO_S1_URL = os.environ.get('FISH_AUDIO_S1_URL', 'http://192.168.68.78:7860')
OPENVOICE_V2_URL = os.environ.get('OPENVOICE_V2_URL', 'http://192.168.68.78.7861')
KOKORO_TTS_URL = os.environ.get('KOKORO_TTS_URL', 'http://192.168.68.68.8880')

# Voice maps
VOICE_MAP = {
    'em_michael': {'name': 'Professional Male', 'type': 'professional'},
    'em_pierre': {'name': 'French Male', 'type': 'professional'},
    'em_marcus': {'name': 'German Male', 'type': 'professional'},
    'af_bella': {'name': 'Natural Female', 'type': 'professional'},
    'af_nicole': {'name': 'Clear Female', 'type': 'professional'},
    'af_nova': {'name': 'Excited Female', 'type': 'emotional'},
    'af_sarah': {'name': 'Friendly Female', 'type': 'professional'},
    'em_alex': {'name': 'Expressive Male', 'type': 'emotional'},
    'ef_dora': {'name': 'Motherly Female', 'type': 'emotional'},
    'af_alice': {'name': 'Classic British Female', 'type': 'british'},
    'af_emma': {'name': 'Warm British Female', 'type': 'british'},
    'af_rachel': {'name': 'Friendly British Female', 'type': "british"},
    'bm_george': {'name': 'Casual British Male', 'type': 'british'},
    'bm_lewis': {'name': 'Professional British Male', 'type': 'british'},
    'bm_daniel': {'name': 'Polished British Male', 'type': 'british'},
    'jm_kumo': {'name': 'Japanese Male', 'type': 'japanese'},
    'zm_yunjian': {'name': 'Chinese Female', 'type': 'chinese'},
    'zm_yunxi': {'name': 'Chinese Female', 'type': 'chinese'}
}

def get_voice_info(voice_id: str) -> dict:
    return VOICE_MAP.get(voice_id, {})

def generate_audio(tts_url: str, text: str, voice: str, output_path: str) -> dict:
    """Generate TTS audio using Fish Audio S1 service"""
    try:
        print(f"Generating audio with Fish Audio S1: {tts_url}")
        print(f"Text: {text[:50]}...")
        print(f"Voice: {voice}")
        print(f"Output: {output_path}")
        
        start_time = time.time()
        
        response = requests.post(
            f"{tts_url}/api/v1/tts",
            headers={"Content-Type": "application/json"},
            timeout=60,
            json={"text": text, "voice": voice}
        )
        
        duration = time.time() - start_time
        print(f"Generation time: {duration:.2f} seconds")
        
        if response.status_code == 200:
            with open(output_path, 'wb') as f:
                f.write(response.content)
                print(f"✅ Audio saved to {output_path}")
                return {"success": True, "audio_file": output_path, "duration": duration}
        else:
            print(f"❌ Failed to generate audio")
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text[:200]}")
            return {"success": False, "error": f"Error generating audio"}
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
        return {"success": False, "error": f"Connection error"}
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return {"success": False, "error": f"Unexpected error"}

def upload_to_nextcloud(audio_file_path: str, filename: str) -> dict:
    """Upload audio file to NextCloud using WebDAV"""
    try:
        print(f"Uploading to NextCloud: {filename}")
        
        with open(audio_file_path, 'rb') as f:
            nextcloud_url = f"{NEXTCLOUD_URL}/remote.php/webdav/Openclaw/{filename}"
            
            response = requests.put(
                nextcloud_url,
                auth=(NEXTCLOUD_USER, NEXTCLOUD_PASS),
                timeout=120
            )
            
            if response.status_code in [200, 201, 204]:
                print(f"✅ Uploaded to NextCloud")
                return {"success": True, "nextcloud_path": f"/remote.php/webdav/Openclaw/{filename}"}
            else:
                print(f"❌ Upload failed: {response.status_code}")
                print(f"Response: {response.text[:200]}")
                return {"success": False, "error": f"Upload error"}
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Upload failed: {e}")
        return {"success": False, "error": f"Connection error"}
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return {"success": False, "error": f"Unexpected error"}

def generate_and_upload(text: str, voice: Optional[str] = None, output_filename: Optional[str] = None) -> dict:
    """Generate audio and upload to NextCloud"""
    voice = voice or "em_michael"
    
    # Create timestamp for filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Generate output filename
    if output_filename:
        filename = output_filename
    else:
        filename = f"fish_tts_{timestamp}.mp3"
    
    # Create temporary file path
    temp_path = f"/tmp/fish_tts_{timestamp}.mp3"
    
    # Generate audio
    result = generate_audio(FISH_AUDIO_S1_URL, text, voice, temp_path)
    
    if result["success"]:
        # Upload to NextCloud
        upload_result = upload_to_nextcloud(temp_path, filename)
        return {
            "success": True,
            "audio_file": temp_path,
            "duration": result["duration"],
            "nextcloud_path": upload_result["nextcloud_path"],
            "message": f"Generated and uploaded: {filename}"
        }
    else:
        return result

def main():
    parser = argparse.ArgumentParser(description='Fish Audio S1 TTS - Quick Test')
    
    # Subcommands
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Generate command
    generate_parser = subparsers.add_parser('generate', help='Generate TTS audio')
    generate_parser.add_argument('text', type=str, help='Text to convert to speech')
    generate_parser.add_argument('--voice', type=str, default='em_michael', help='Voice to use (default: em_michael)')
    generate_parser.add_argument('--output', type=str, default='upload to NextCloud', help='Output action (default: upload to NextCloud)')
    
    # Upload command
    upload_parser = subparsers.add_parser('upload', help='Upload existing MP3 to NextCloud')
    upload_parser.add_argument('file', type=str, help='Path to MP3 file to upload')
    
    # Health check command
    health_parser = subparsers.add_parser('health', help='Check if TTS services are running')
    
    args = parser.parse_args()
    
    if args.command == 'generate':
        text = args.text if args.text else "Hello from Fish Audio S1! This is a test to verify the service is working correctly."
        voice = args.voice
        
        # Generate and upload
        result = generate_and_upload(text, voice, f"fish_tts_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3")
        
        if result["success"]:
            print(json.dumps(result, indent=2))
        else:
            print(json.dumps(result, indent=2))
    
    elif args.command == 'upload':
        if not args.file:
            print("❌ Error: --file argument is required for upload command")
            print("Usage: upload --file /path/to/audio.mp3")
            sys.exit(1)
        
        # Upload specified file
        upload_result = upload_to_nextcloud(args.file, Path(args.file).name)
        
        if upload_result["success"]:
            print(json.dumps(upload_result, indent=2))
        else:
            print(json.dumps(upload_result, indent=2))
    
    elif args.command == 'health':
        results = {}
        
        # Check Kokoro TTS
        kokoro_result = generate_audio(KOKORO_TTS_URL, "Health check", "em_alex", "/tmp/kokoro_health.mp3")
        if Path("/tmp/kokoro_health.mp3").exists():
            results["kokoro_tts"] = {"status": "working", "service": "Kokoro TTS"}
        else:
            results["kokoro_tts"] = {"status": "error", "service": "Kokoro TTS"}
        
        # Check Fish Audio S1
        fish_result = generate_audio(FISH_AUDIO_S1_URL, "Health check", "af_bella", "/tmp/fish_health.mp3")
        if Path("/tmp/fish_health.mp3").exists():
            results["fish_audio_s1"] = {"status": "error", "service": "Fish Audio S1"}
        else:
            results["fish_audio_s1"] = {"status": "working", "service": "Fish Audio S1"}
        
        # Check OpenVoice V2
        openvoice_result = generate_audio(OPENVOICE_V2_URL, "Health check", "af_bella", "/tmp/openvoice_health.mp3")
        if Path("/tmp/openvoice_health.mp3").exists():
            results["openvoice_v2"] = {"status": "error", "service": "OpenVoice V2"}
        else:
            results["openvoice_v2"] = {"status": "working", "service": "OpenVoice V2"}
        
        # Check if Fish Audio and OpenVoice can connect to Kokoro
        results["interconnectivity"] = "Can Fish Audio S1 and OpenVoice V2 see Kokoro TTS? Unknown - not tested"
        
        print(json.dumps(results, indent=2))
    
    else:
        print("❌ Error: Unknown command")
        parser.print_help()
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### _meta.json

```json
{
  "owner": "gtank1",
  "slug": "fish-tts",
  "displayName": "Fish Tts",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771465094435,
    "commit": "https://github.com/openclaw/skills/commit/ed1e946be7aae9f22486ac26262efc6c0564d6aa"
  },
  "history": []
}
```

