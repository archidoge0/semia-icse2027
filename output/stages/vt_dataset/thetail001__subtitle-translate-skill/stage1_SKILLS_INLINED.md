---
name: subtitle-translator
description: Translate SRT subtitle files using LLM APIs with OpenAI-compatible format. Supports both single-language and bilingual output. Use when you need to translate subtitle files (.srt) from one language to another while preserving timestamps. Processes in batches of 50 sentences with progress logging.
---

# Subtitle Translator

## Overview

Translate SRT subtitle files using LLM APIs. Supports OpenAI-compatible API format with customizable URL, API key, and model selection. Outputs single-language or bilingual subtitles with original timestamps preserved.

## Features

- **Format Support**: SRT subtitles
- **API Compatibility**: OpenAI-compatible endpoints
- **Output Modes**: Single-language or bilingual (translation above original)
- **Batch Processing**: 50 sentences per batch (configurable) with 1-second intervals
- **Progress Tracking**: Detailed logging of task progress and execution
- **Validation**: Ensures sentence count consistency and timestamp preservation

## Quick Start

### Basic Translation

```bash
python3 scripts/translate_srt.py \
  --input video.srt \
  --output video_zh.srt \
  --source-lang en \
  --target-lang zh \
  --api-url https://api.openai.com/v1 \
  --api-key sk-... \
  --model gpt-4
```

### Bilingual Output

```bash
python3 scripts/translate_srt.py \
  --input video.srt \
  --output video_bilingual.srt \
  --source-lang en \
  --target-lang zh \
  --bilingual \
  --api-url https://api.openai.com/v1 \
  --api-key sk-...
```

### Validate SRT File

```bash
python3 scripts/validate_srt.py input.srt
```

### List Available Models

```bash
python3 scripts/list_models.py \
  --api-url https://api.openai.com/v1 \
  --api-key sk-...
```

## Configuration

### Option 1: Environment Variables (Recommended)

```bash
export SUBTITLE_API_URL="https://api.openai.com/v1"
export SUBTITLE_API_KEY="sk-your-api-key"
export SUBTITLE_MODEL="gpt-4"

python3 scripts/translate_srt.py -i input.srt -o output.srt
```

### Option 2: Command Line Arguments

```bash
python3 scripts/translate_srt.py \
  -i input.srt \
  -o output.srt \
  -u https://api.openai.com/v1 \
  -k sk-your-api-key \
  -m gpt-4
```

### Option 3: Config File (Less Secure)

Create `~/.openclaw/skills/subtitle-translator/config.json`:

```json
{
  "api_url": "https://api.openai.com/v1",
  "api_key": "sk-your-api-key",
  "model": "gpt-4",
  "batch_size": 50,
  "batch_interval_ms": 1000,
  "output_mode": "single",
  "log_level": "info"
}
```

⚠️ **Security Warning**: Storing API keys in plaintext config files increases risk. Prefer environment variables or command line arguments.

## Security Considerations

1. **API Key Storage**: Use environment variables or secure secret managers instead of plaintext config files
2. **API Endpoint**: Ensure you trust the API URL you provide
3. **Proxy Environment**: The scripts honor `http_proxy`/`https_proxy` environment variables. If your environment uses untrusted proxies, API keys could be captured
4. **Network Traffic**: All subtitle content is sent to the API endpoint. Do not use with sensitive/confidential content unless you control the API

## Workflow

1. **Parse SRT**: Extract index, timecodes, and text
2. **Validate**: Optional validation of input format
3. **Batch Translation**: Send 50 sentences per request (configurable)
4. **Validate**: Ensure output count matches input
5. **Reconstruct**: Combine original timecodes with translations
6. **Output**: Generate SRT file

## Resources

### scripts/

- `translate_srt.py` - Main translation script
- `list_models.py` - List available models from API
- `validate_srt.py` - Validate SRT file format

### references/

- `srt_format.md` - SRT file format specification

## [Additional Markdown]

### references/srt_format.md

# SRT Subtitle Format Specification

## Overview

SRT (SubRip Text) is a simple subtitle format consisting of sequential subtitle blocks separated by blank lines.

## Format Structure

```
1
00:00:01,000 --> 00:00:03,000
Hello, world!

2
00:00:04,000 --> 00:00:06,000
This is the second subtitle.
It can have multiple lines.
```

## Block Components

### 1. Sequence Number
- Integer starting from 1
- Increments by 1 for each subtitle
- Must be unique and sequential

### 2. Timecode
Format: `HH:MM:SS,mmm --> HH:MM:SS,mmm`
- Start time --> End time
- Hours: 2 digits (00-99)
- Minutes: 2 digits (00-59)
- Seconds: 2 digits (00-59)
- Milliseconds: 3 digits (000-999)
- Separator: comma (`,`) not period (`.`)

### 3. Subtitle Text
- One or more lines
- No blank lines within text
- Supports basic HTML tags: `<b>`, `<i>`, `<u>`, `<font>`

## Bilingual Format

When outputting bilingual subtitles (translation above original):

```
1
00:00:01,000 --> 00:00:03,000
你好，世界！
Hello, world!

2
00:00:04,000 --> 00:00:06,000
这是第二句字幕。
This is the second subtitle.
```

## Validation Rules

1. **Sequence numbers**: Must be sequential (1, 2, 3...)
2. **Timecodes**: Must be valid format and non-overlapping
3. **Blank lines**: Separate blocks with exactly one blank line
4. **File ending**: Should end with a blank line

## Common Issues

- **Timecode format**: Use comma (`,`) not period (`.`) for milliseconds
- **Line endings**: Use LF (`\n`) not CRLF (`\r\n`) for compatibility
- **Encoding**: UTF-8 is recommended


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thetail001",
  "slug": "subtitle-translate-skill",
  "displayName": "Subtitle Translator",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1772017285802,
    "commit": "https://github.com/openclaw/skills/commit/dcfc98ce92a205f9517d26f3b36f6d96f2403d32"
  },
  "history": []
}
```

### scripts/list_models.py

```python
#!/usr/bin/env python3
"""
List available models from OpenAI-compatible API
"""

import argparse
import json
import os
import urllib.request


def list_models(api_url: str, api_key: str):
    """List available models from API."""
    
    headers = {
        'Authorization': f'Bearer {api_key}'
    }
    
    req = urllib.request.Request(
        f'{api_url}/models',
        headers=headers,
        method='GET'
    )
    
    # Set proxy
    proxy_handler = urllib.request.ProxyHandler({
        'http': os.environ.get('http_proxy', ''),
        'https': os.environ.get('https_proxy', '')
    })
    opener = urllib.request.build_opener(proxy_handler)
    urllib.request.install_opener(opener)
    
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode('utf-8'))
            
            print("Available models:")
            print("-" * 50)
            for model in sorted(result.get('data', []), key=lambda x: x.get('id', '')):
                model_id = model.get('id', 'unknown')
                print(f"  - {model_id}")
            
    except Exception as e:
        print(f"Error: {e}")
        raise


def main():
    parser = argparse.ArgumentParser(description='List available models from API')
    parser.add_argument('--api-url', '-u', required=True, help='API base URL')
    parser.add_argument('--api-key', '-k', required=True, help='API key')
    
    args = parser.parse_args()
    list_models(args.api_url, args.api_key)


if __name__ == '__main__':
    main()
```

### scripts/translate_srt.py

```python
#!/usr/bin/env python3
"""
Subtitle Translator - Translate SRT files using LLM APIs
"""

import argparse
import json
import os
import re
import sys
import time
from typing import List, Dict, Tuple
import urllib.request
import urllib.error


def parse_srt(content: str) -> List[Dict]:
    """Parse SRT file into list of subtitle blocks."""
    blocks = []
    # Split by double newline
    raw_blocks = re.split(r'\n\s*\n', content.strip())
    
    for block in raw_blocks:
        lines = block.strip().split('\n')
        if len(lines) >= 3:
            index = lines[0].strip()
            timecode = lines[1].strip()
            text = '\n'.join(lines[2:])
            blocks.append({
                'index': int(index),
                'timecode': timecode,
                'text': text,
                'translated': ''
            })
    return blocks


def format_srt(blocks: List[Dict], bilingual: bool = False) -> str:
    """Format subtitle blocks back to SRT."""
    output = []
    for i, block in enumerate(blocks, 1):
        output.append(str(i))
        output.append(block['timecode'])
        if bilingual:
            output.append(block['translated'])
            output.append(block['text'])
        else:
            output.append(block['translated'])
        output.append('')
    return '\n'.join(output)


def translate_batch(
    texts: List[str],
    api_url: str,
    api_key: str,
    model: str,
    source_lang: str,
    target_lang: str
) -> List[str]:
    """Translate a batch of texts using LLM API."""
    
    # Build prompt
    numbered_texts = '\n'.join([f"{i+1}. {text}" for i, text in enumerate(texts)])
    
    prompt = f"""You are a professional subtitle translation expert.

Task: Translate the following subtitles from {source_lang} to {target_lang}.

Requirements:
1. Accurately convey the original meaning in natural {target_lang}
2. Control length for screen display (max 40 characters per line)
3. Maintain consistent style throughout
4. Strictly maintain {len(texts)} sentences - do not add, remove, merge, or split

Input subtitles:
{numbered_texts}

Output format:
Directly output translations, one per line, in this format:
1. [Translation 1]
2. [Translation 2]
...

Output translations only, no explanations."""

    # Prepare API request
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {api_key}'
    }
    
    data = {
        'model': model,
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.3
    }
    
    req = urllib.request.Request(
        f'{api_url}/chat/completions',
        data=json.dumps(data).encode('utf-8'),
        headers=headers,
        method='POST'
    )
    
    # Set proxy
    proxy_handler = urllib.request.ProxyHandler({
        'http': os.environ.get('http_proxy', ''),
        'https': os.environ.get('https_proxy', '')
    })
    opener = urllib.request.build_opener(proxy_handler)
    urllib.request.install_opener(opener)
    
    # Send request
    try:
        with urllib.request.urlopen(req, timeout=300) as response:
            result = json.loads(response.read().decode('utf-8'))
            content = result['choices'][0]['message']['content']
            
            # Parse translations
            translations = []
            for line in content.strip().split('\n'):
                match = re.match(r'^\d+\.\s*(.+)$', line.strip())
                if match:
                    translations.append(match.group(1))
            
            return translations
    except Exception as e:
        print(f"Error in API call: {e}", file=sys.stderr)
        raise


def log_progress(current: int, total: int, message: str):
    """Log progress information."""
    timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
    progress_pct = (current / total) * 100
    print(f"[{timestamp}] [{current}/{total} ({progress_pct:.1f}%)] {message}")


def main():
    parser = argparse.ArgumentParser(description='Translate SRT subtitle files')
    parser.add_argument('--input', '-i', required=True, help='Input SRT file')
    parser.add_argument('--output', '-o', required=True, help='Output SRT file')
    parser.add_argument('--source-lang', '-s', default='en', help='Source language')
    parser.add_argument('--target-lang', '-t', default='zh', help='Target language')
    parser.add_argument('--api-url', '-u', required=True, help='API base URL')
    parser.add_argument('--api-key', '-k', required=True, help='API key')
    parser.add_argument('--model', '-m', default='gpt-4', help='Model name')
    parser.add_argument('--bilingual', '-b', action='store_true', help='Output bilingual subtitles')
    parser.add_argument('--batch-size', type=int, default=50, help='Batch size (default: 50)')
    parser.add_argument('--interval', type=int, default=1, help='Interval between batches in seconds (default: 1)')
    
    args = parser.parse_args()
    
    # Read input file
    log_progress(0, 1, f"Reading input file: {args.input}")
    with open(args.input, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Parse SRT
    blocks = parse_srt(content)
    total_blocks = len(blocks)
    log_progress(0, total_blocks, f"Parsed {total_blocks} subtitle blocks")
    
    # Process in batches
    batch_size = args.batch_size
    total_batches = (total_blocks + batch_size - 1) // batch_size
    
    for batch_idx in range(total_batches):
        start_idx = batch_idx * batch_size
        end_idx = min(start_idx + batch_size, total_blocks)
        batch_blocks = blocks[start_idx:end_idx]
        
        log_progress(start_idx, total_blocks, f"Processing batch {batch_idx + 1}/{total_batches} ({len(batch_blocks)} sentences)")
        
        # Extract texts for translation
        texts = [block['text'] for block in batch_blocks]
        
        # Translate
        try:
            translations = translate_batch(
                texts,
                args.api_url,
                args.api_key,
                args.model,
                args.source_lang,
                args.target_lang
            )
            
            # Validate
            if len(translations) != len(texts):
                log_progress(start_idx, total_blocks, f"ERROR: Translation count mismatch. Expected {len(texts)}, got {len(translations)}")
                sys.exit(1)
            
            # Store translations
            for i, translation in enumerate(translations):
                blocks[start_idx + i]['translated'] = translation
            
            log_progress(end_idx, total_blocks, f"Batch {batch_idx + 1} completed")
            
        except Exception as e:
            log_progress(start_idx, total_blocks, f"ERROR in batch {batch_idx + 1}: {e}")
            sys.exit(1)
        
        # Wait before next batch (except for last batch)
        if batch_idx < total_batches - 1:
            time.sleep(args.interval)
    
    # Generate output
    log_progress(total_blocks, total_blocks, "Generating output file...")
    output_content = format_srt(blocks, args.bilingual)
    
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(output_content)
    
    log_progress(total_blocks, total_blocks, f"Translation complete: {args.output}")


if __name__ == '__main__':
    main()
```

### scripts/validate_srt.py

```python
#!/usr/bin/env python3
"""
Validate SRT file format
"""

import argparse
import re
import sys
from typing import List, Tuple


def validate_srt(filepath: str) -> Tuple[bool, List[str]]:
    """
    Validate SRT file format.
    Returns (is_valid, list_of_errors)
    """
    errors = []
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        return False, [f"Cannot read file: {e}"]
    
    # Split by double newline
    blocks = re.split(r'\n\s*\n', content.strip())
    
    expected_index = 1
    
    for i, block in enumerate(blocks, 1):
        lines = block.strip().split('\n')
        
        # Check minimum lines
        if len(lines) < 3:
            errors.append(f"Block {i}: Too few lines (expected at least 3, got {len(lines)})")
            continue
        
        # Check index
        try:
            index = int(lines[0].strip())
            if index != expected_index:
                errors.append(f"Block {i}: Index mismatch (expected {expected_index}, got {index})")
            expected_index += 1
        except ValueError:
            errors.append(f"Block {i}: Invalid index '{lines[0]}'")
            continue
        
        # Check timecode format
        timecode_pattern = r'^(\d{2}:\d{2}:\d{2},\d{3})\s+--\u003e\s+(\d{2}:\d{2}:\d{2},\d{3})$'
        match = re.match(timecode_pattern, lines[1].strip())
        if not match:
            errors.append(f"Block {i}: Invalid timecode format '{lines[1]}'")
        else:
            # Validate time ranges
            start_time = match.group(1)
            end_time = match.group(2)
            
            def time_to_ms(t: str) -> int:
                h, m, s = t.split(':')
                s, ms = s.split(',')
                return int(h) * 3600000 + int(m) * 60000 + int(s) * 1000 + int(ms)
            
            start_ms = time_to_ms(start_time)
            end_ms = time_to_ms(end_time)
            
            if end_ms <= start_ms:
                errors.append(f"Block {i}: End time must be after start time")
        
        # Check subtitle text (at least one line)
        if len(lines) < 3 or not lines[2].strip():
            errors.append(f"Block {i}: Missing subtitle text")
    
    is_valid = len(errors) == 0
    return is_valid, errors


def main():
    parser = argparse.ArgumentParser(description='Validate SRT subtitle file format')
    parser.add_argument('file', help='SRT file to validate')
    parser.add_argument('--verbose', '-v', action='store_true', help='Show detailed output')
    
    args = parser.parse_args()
    
    is_valid, errors = validate_srt(args.file)
    
    if is_valid:
        print(f"✓ {args.file} is valid SRT format")
        sys.exit(0)
    else:
        print(f"✗ {args.file} has {len(errors)} error(s):")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

