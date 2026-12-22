---
name: youtube-transcript
description: Download YouTube video transcripts with Tor proxy. Automatically detects manual subtitles first, falls back to auto-generated if unavailable.
---

# YouTube Transcript Downloader (with Tor Proxy)

This skill downloads YouTube video transcripts using Tor proxy to bypass IP blocking. It automatically prioritizes manual subtitles over auto-generated ones.

## Prerequisites

1. **Tor** - Install on Ubuntu/Debian:
   ```bash
   sudo apt-get update && sudo apt-get install -y tor
   sudo systemctl start tor
   sudo systemctl enable tor
   ```

2. **yt-dlp** - Install:
   ```bash
   sudo wget -q https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp -O /usr/local/bin/yt-dlp
   sudo chmod a+rx /usr/local/bin/yt-dlp
   ```

3. **Python** - For transcript cleanup (usually pre-installed)

## Quick Start

```bash
# Run the script
./scripts/youtube-transcript.sh <video_url_or_id> [language]
```

**Examples:**
```bash
./scripts/youtube-transcript.sh dQw4w9WgXcQ
./scripts/youtube-transcript.sh "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
./scripts/youtube-transcript.sh cMx139eTxoc en
```

## How It Works

### 1. Tor Proxy
- YouTube blocks cloud VPS IPs (AWS, GCP, Hetzner, etc.)
- Tor provides rotating IPs to bypass this blocking
- Connects via SOCKS5 proxy at `127.0.0.1:9050`

### 2. yt-dlp Usage
- `yt-dlp --proxy "socks5://127.0.0.1:9050"` - Routes through Tor
- `--write-subs` - Downloads manually uploaded subtitles
- `--write-auto-subs` - Downloads auto-generated subtitles
- `--sub-format vtt` - Downloads in VTT format

### 3. Automatic Detection Logic
```
1. Check if manual subtitles exist (--write-subs)
2. If found, download manual subtitles (preferred)
3. If not found, fallback to auto-generated (--write-auto-subs)
4. Clean up VTT file (remove timestamps, HTML tags)
5. Save as {video_title}_clean.txt
```

### 4. Transcript Cleanup
The cleanup script:
- Removes VTT timestamps (`00:00:00.000 --> 00:00:03.030`)
- Removes HTML-like tags (`<c>`, `<00:00:00.160>`, etc.)
- Removes duplicate lines
- Saves clean text file

## Output Files

Two files are created in `/home/ubuntu/.openclaw/workspace/tmp/`:

1. `{title}.vtt` - Original VTT file with timestamps
2. `{title}_clean.txt` - Clean transcript (recommended)

## Troubleshooting

| Error | Solution |
|-------|----------|
| "Sign in to confirm you're not a bot" | Tor is running but IP might be flagged. Wait and retry. |
| "No supported JavaScript runtime" | Install yt-dlp properly - this is just a warning |
| "Connection refused" | Start Tor: `sudo systemctl start tor` |
| "No subtitles available" | Video might not have any subtitles |

## API Reference

### Main Script: `youtube-transcript.sh`

**Parameters:**
- `$1` - Video URL or Video ID (required)
- `$2` - Language code (optional, default: `en`)

**Environment:**
- `OUTPUT_DIR` - Default: `/home/ubuntu/.openclaw/agents/<agent-id>/yt-transcripts`
- `AGENT_ID` - Agent ID (default: main)
- `PROXY` - Default: `socks5://127.0.0.1:9050`

### Cleanup Script: `clean_transcript.py`

**Usage:**
```bash
python3 scripts/clean_transcript.py <input.vtt> [output.txt]
```

## Alternative Methods

If Tor doesn't work:
1. **Residential Proxy** - Paid services like Bright Data (~$10/month)
2. **VPN with residential exit** - Connect to home network via WireGuard
3. **Browser with cookies** - Export YouTube cookies and pass to yt-dlp:
   ```bash
   yt-dlp --cookies /path/to/cookies.txt ...
   ```

## Notes

- Tor might be slow - be patient
- Each request gets a different IP (rotating)
- Some videos have no subtitles at all
- Auto-generated subtitles may contain errors
- Manual subtitles are always preferred when available

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tevfikgulep",
  "slug": "youtube-transcript-tor",
  "displayName": "Youtube Transcript",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771855523705,
    "commit": "https://github.com/openclaw/skills/commit/533820305e82d8d49bcae81b8e433985ec9e3327"
  },
  "history": []
}
```

### scripts/clean_transcript.py

```python
#!/usr/bin/env python3
"""
YouTube VTT Altyazı Temizleme Scripti
Kullanım: python3 clean_transcript.py <input.vtt> [output.txt]
"""

import re
import sys
import os

def clean_vtt(input_file, output_file=None):
    """VTT dosyasını temizler ve düz metin olarak kaydeder."""
    
    if not os.path.exists(input_file):
        print(f"Hata: Dosya bulunamadı: {input_file}")
        sys.exit(1)
    
    with open(input_file, "r", encoding="utf-8") as f:
        content = f.read()
    
    lines = content.split('\n')
    clean_lines = []
    
    for line in lines:
        line = line.strip()
        
        # Header satırlarını atla
        if line.startswith('WEBVTT'):
            continue
        if line.startswith('Kind:'):
            continue
        if line.startswith('Language:'):
            continue
        
        # Zaman damgalı satırları atla
        if '-->' in line:
            continue
        
        # Boş satırları atla
        if not line:
            continue
        
        # HTML benzeri tag'leri temizle
        cleaned = re.sub(r'<[^>]+>', '', line).strip()
        
        if cleaned:
            clean_lines.append(cleaned)
    
    # Ardışık tekrarları kaldır
    unique = []
    prev = ""
    for line in clean_lines:
        if line != prev:
            unique.append(line)
            prev = line
    
    clean_text = '\n'.join(unique)
    
    # Output dosyası belirtilmemişse, input'tan çıkar
    if output_file is None:
        output_file = os.path.splitext(input_file)[0] + "_clean.txt"
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(clean_text)
    
    return len(clean_text), len(unique)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanım: python3 clean_transcript.py <input.vtt> [output.txt]")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    chars, lines = clean_vtt(input_file, output_file)
    print(f"Temizlendi!")
    print(f"  Karakter: {chars}")
    print(f"  Satır: {lines}")
    if output_file:
        print(f"  Çıktı: {output_file}")
```

### scripts/youtube-transcript.sh

```shell
#!/bin/bash
# YouTube Video Transkript İndirici (Tor Proxy ile)
# Kullanım: ./youtube-transcript.sh <video_url veya_video_id> [dil_kodu]

set -e

# Varsayılan değerler
VIDEO="${1:-}"
LANG="${2:-en}"
# Ajan ID'yi al (environment variable veya parametre)
AGENT_ID="${AGENT_ID:-${3:-main}}"
OUTPUT_DIR="${OUTPUT_DIR:-/home/ubuntu/.openclaw/agents/$AGENT_ID/yt-transcripts}"
PROXY="${PROXY:-socks5://127.0.0.1:9050}"

# Renk kodları
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

usage() {
    echo "Kullanım: $0 <video_url veya_video_id> [dil_kodu]"
    echo "Örnek: $0 dQw4w9WgXcQ"
    exit 1
}

[ -z "$VIDEO" ] && usage

# Çıktı dizini
mkdir -p "$OUTPUT_DIR"

# Tor kontrolü
echo -e "${GREEN}Tor kontrol ediliyor...${NC}"
if ! curl -s --socks5 127.0.0.1:9050 -o /dev/null 2>/dev/null; then
    echo -e "${YELLOW}Tor başlatılıyor...${NC}"
    sudo systemctl start tor 2>/dev/null || true
    sleep 2
fi
echo -e "${GREEN}Hazır!${NC}"

# Altyazı kontrolü
echo -e "${GREEN}Altyazı türleri kontrol ediliyor...${NC}"
SUBS_INFO=$(yt-dlp --proxy "$PROXY" --list-subs "$VIDEO" 2>&1) || true

HAS_MANUAL=false
HAS_AUTO=false

if echo "$SUBS_INFO" | grep -q "Available subtitles"; then
    HAS_MANUAL=true
    echo -e "${GREEN}Manuel altyazı bulundu!${NC}"
fi

if echo "$SUBS_INFO" | grep -q "Available automatic captions"; then
    HAS_AUTO=true
    echo -e "${GREEN}Otomatik altyazı bulundu!${NC}"
fi

# İndir
echo -e "${GREEN}Altyazı indiriliyor...${NC}"

if [ "$HAS_MANUAL" = true ]; then
    echo -e "${GREEN}Manuel altyazı indiriliyor...${NC}"
    yt-dlp --proxy "$PROXY" \
        --write-subs \
        --sub-lang "$LANG" \
        --skip-download \
        --sub-format vtt \
        -o "$OUTPUT_DIR/%(title)s.%(ext)s" \
        "$VIDEO" 2>&1 | grep -v "^WARNING" || true
    
elif [ "$HAS_AUTO" = true ]; then
    echo -e "${YELLOW}Otomatik altyazı indiriliyor...${NC}"
    yt-dlp --proxy "$PROXY" \
        --write-auto-subs \
        --sub-lang "$LANG" \
        --skip-download \
        --sub-format vtt \
        -o "$OUTPUT_DIR/%(title)s.%(ext)s" \
        "$VIDEO" 2>&1 | grep -v "^WARNING" || true
else
    echo -e "${RED}Altyazı bulunamadı!${NC}"
    exit 1
fi

# En son VTT dosyasını bul
VTT_FILE=$(ls -t "$OUTPUT_DIR"/*.vtt 2>/dev/null | head -1)

if [ -z "$VTT_FILE" ]; then
    echo -e "${RED}İndirme başarısız!${NC}"
    exit 1
fi

echo -e "${GREEN}VTT dosyası: $VTT_FILE${NC}"

# Temizle
echo -e "${GREEN}Temizleniyor...${NC}"

BASENAME=$(basename "$VTT_FILE" .vtt)
OUTPUT_CLEAN="$OUTPUT_DIR/${BASENAME}_clean.txt"

python3 << PYEOF
import re

with open("$VTT_FILE", "r", encoding="utf-8") as f:
    content = f.read()

lines = content.split('\n')
clean_lines = []

for line in lines:
    line = line.strip()
    if line.startswith('WEBVTT') or line.startswith('Kind:') or line.startswith('Language:'):
        continue
    if '-->' in line:
        continue
    if not line:
        continue
    cleaned = re.sub(r'<[^>]+>', '', line).strip()
    if cleaned:
        clean_lines.append(cleaned)

unique = []
prev = ""
for line in clean_lines:
    if line != prev:
        unique.append(line)
        prev = line

clean_text = '\n'.join(unique)

with open("$OUTPUT_CLEAN", "w", encoding="utf-8") as f:
    f.write(clean_text)

print(f"Temizlendi: $OUTPUT_CLEAN")
print(f"Karakter: {len(clean_text)}, Satır: {len(unique)}")
PYEOF

echo ""
echo -e "${GREEN}=====================================${NC}"
echo -e "${GREEN}Tamamlandı!${NC}"
echo -e "${GREEN}=====================================${NC}"
echo ""
echo "VTT: $VTT_FILE"
echo "Temiz: $OUTPUT_CLEAN"
```

