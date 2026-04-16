---
name: zvukogram
description: Text-to-Speech via Zvukogram API with SSML support. Use when you need to generate speech from text, create podcasts, voice notifications, or work with audio. Supports speed control, stress marks, English word transcription, and audio fragment merging.
requires:
  env: [ZVUKOGRAM_TOKEN, ZVUKOGRAM_EMAIL]
  credentials: zvukogram_api
---

# Zvukogram TTS

Speech generation via Zvukogram API with SSML markup support.

## Requirements

To use this skill, you need:
- **Zvukogram API token** — get it at https://zvukogram.com/
- **Zvukogram account email**

### Setup

Create file `~/.config/zvukogram/config.json`:
```bash
mkdir -p ~/.config/zvukogram
```

```json
{
  "token": "your_api_token_here",
  "email": "your_email@example.com"
}
```

Or use environment variables:
```bash
export ZVUKOGRAM_TOKEN=your_api_token_here
export ZVUKOGRAM_EMAIL=your_email@example.com
```

## Quick Start

```bash
# Simple TTS
python3 scripts/tts.py --text "Hello, world!" --voice Алена --output hello.mp3

# With +20% speed
python3 scripts/tts.py --text "Fast text" --voice Алена --speed 1.2 --output fast.mp3

# Check balance
python3 scripts/balance.py
```

## Features

- **TTS generation** — text to speech
- **SSML support** — stress marks, pauses, speed
- **Audio merging** — combine fragments via ffmpeg
- **Transcription** — proper pronunciation of English words

## SSML Markup

### Stress Marks
Use `+` before stressed vowel:
```
З+амок — stress on "a"
зам+ок — stress on "o"
```

### Aliases (Transcription)
```xml
<sub alias="Оупен Эй Ай">OpenAI</sub>
<sub alias="Самсунг">Samsung</sub>
<sub alias="Ал+ьтман">Альтман</sub>
```

### Speed
```xml
<prosody rate="1.2">20% faster</prosody>
<prosody rate="fast">Fast text</prosody>
```

### Pauses
```xml
<break time="500ms"/>
```

## Available Voices

- **Алена** — female, neutral (recommended)
- **Андрей** — male, neutral (recommended)
- **Александра** — female, soft
- **Антон** — male, business

Full list: see [references/VOICES.md](references/VOICES.md)

## Examples

See [references/EXAMPLES.md](references/EXAMPLES.md) for:
- Dialogs and podcasts
- News voiceover
- Voice notifications
- Long texts

## Transcription

See [references/TRANSCRIPTION.md](references/TRANSCRIPTION.md) for proper pronunciation:
- OpenAI → Оупен Эй Ай
- GPT → Джи Пи Ти
- Samsung → Самсунг
- Altman → Ал+ьтман

## SSML Reference

See [references/SSML_CHEATSHEET.md](references/SSML_CHEATSHEET.md) for quick tag lookup.

## Troubleshooting

See [references/TROUBLESHOOTING.md](references/TROUBLESHOOTING.md) for:
- API errors
- Audio issues
- Diagnostics

## API Limitations

- Max 1000 characters per request (`/text`)
- Up to 1M characters via `/longtext`
- SSML with `<voice>` not supported via API (web only)
- For multi-voice — merge fragments

## Links

- API docs: https://zvukogram.com/node/api/
- Voice rating: https://zvukogram.com/rating/
- Support: https://t.me/zvukogram

## [Additional Markdown]

### references/EXAMPLES.md

# Usage Examples

## Example 1: Simple Greeting

**Command:**
```bash
python3 skills/zvukogram/scripts/tts.py \
  --text "Привет, Сергей! Как дела?" \
  --voice Алена \
  --output hello.mp3
```

## Example 2: News Voiceover

**Text (news.txt):**
```
Компания Оупен Эй Ай представила новую модель Джи Пи Ти 5.
Сэм Ал+ьтман заявил о прорыве в области искусственного интеллекта.
```

**Command:**
```bash
python3 skills/zvukogram/scripts/tts.py \
  --file news.txt \
  --voice Алена \
  --speed 1.1 \
  --output news.mp3
```

## Example 3: Dialog (Podcast)

**Dialog script (dialog.txt):**
```
[Алена|1.2] Доброе утро! Это подкаст Эй Ай Дейли.
[Андрей|1.2] Привет! Рад быть в эфире.
[Алена|1.2] Начнём с главных новостей.
[Андрей|1.2] В мире ИИ сегодня много интересного.
```

**Generation script:**
```bash
#!/bin/bash
TMP_DIR="/tmp/podcast_$(date +%s)"
mkdir -p $TMP_DIR

# Read dialog and generate fragments
while IFS= read -r line; do
    if [[ $line =~ ^\[(.+)\|(.+)\]\ (.+)$ ]]; then
        voice="${BASH_REMATCH[1]}"
        speed="${BASH_REMATCH[2]}"
        text="${BASH_REMATCH[3]}"
        
        python3 skills/zvukogram/scripts/tts.py \
          --text "$text" \
          --voice "$voice" \
          --speed "$speed" \
          --output "$TMP_DIR/$(date +%s%N).mp3"
    fi
done < dialog.txt

# Merge
python3 skills/zvukogram/scripts/merge.py \
  $TMP_DIR/*.mp3 \
  --output podcast.mp3

# Cleanup
rm -rf $TMP_DIR
```

## Example 4: Voice Notification

```bash
python3 skills/zvukogram/scripts/tts.py \
  --text "Напоминание: встреча через 15 минут" \
  --voice Алена \
  --speed 1.1 \
  --output reminder.mp3
```

## Example 5: Long Text

For texts longer than 1000 characters, use splitting:

```python
#!/usr/bin/env python3
import sys
sys.path.insert(0, 'skills/zvukogram/scripts')
from tts import generate_tts, download_audio, load_config

def split_text(text, max_len=900):
    """Split text by sentences"""
    sentences = text.replace('! ', '!|').replace('? ', '?|').replace('. ', '.|').split('|')
    parts = []
    current = ""
    
    for sent in sentences:
        if len(current) + len(sent) < max_len:
            current += sent + " "
        else:
            parts.append(current.strip())
            current = sent + " "
    
    if current:
        parts.append(current.strip())
    
    return parts

# Load text
with open('long_document.txt') as f:
    text = f.read()

# Split and generate
config = load_config()
parts = split_text(text)
files = []

for i, part in enumerate(parts):
    print(f"Генерация части {i+1}/{len(parts)}...")
    url = generate_tts(part, "Алена", config["token"], config["email"], 1.0, "mp3")
    if url:
        filename = f"/tmp/part_{i:03d}.mp3"
        download_audio(url, filename)
        files.append(filename)

# Merge
import subprocess
with open('/tmp/merge_list.txt', 'w') as f:
    for file in files:
        f.write(f"file '{file}'\n")

subprocess.run([
    'ffmpeg', '-y', '-f', 'concat', '-safe', '0',
    '-i', '/tmp/merge_list.txt', '-acodec', 'copy',
    'audiobook.mp3'
])
```

## Example 6: SSML with Stress

**SSML text:**
```xml
<speak>
  В слове "з+амок" ударение падает на первый слог,
  а в слове "зам+ок" — на второй.
  
  <break time="500ms"/>
  
  Компания <sub alias="Оупен Эй Ай">OpenAI</sub>
  выпустила новую версию <sub alias="Джи Пи Ти">GPT</sub>.
</speak>
```

**Note:** SSML via API has limited support. For full support use Zvukogram web interface.

## Example 7: Daily Podcast Automation

```bash
#!/bin/bash
# daily_podcast.sh

TOKEN="your_token"
EMAIL="your_email"
DATE=$(date +%Y-%m-%d)
OUTPUT="podcast_${DATE}.mp3"

# Generate parts
curl -s -X POST "https://zvukogram.com/index.php?r=api/text" \
  -d "token=$TOKEN" -d "email=$EMAIL" \
  -d "voice=Алена" -d "speed=1.2" \
  -d "text=Доброе утро! Новости ИИ на $(date +%d.%m.%Y)" \
  -d "format=mp3" | jq -r '.file' | xargs curl -s -L -o /tmp/p1.mp3

# ... more parts ...

# Merge
ffmpeg -y -i "concat:/tmp/p1.mp3|/tmp/p2.mp3|/tmp/p3.mp3" \
  -acodec copy "$OUTPUT"

echo "Done: $OUTPUT"
```

### references/SSML_CHEATSHEET.md

# SSML Cheatsheet

## Quick Reference

### Stress Marks
```
З+амок     → stress on "a"
зам+ок     → stress on "o"
```

### Aliases (Transcription)
| Original | SSML | Result |
|----------|------|--------|
| OpenAI | `<sub alias="Оупен Эй Ай">OpenAI</sub>` | Оупен Эй Ай |
| Samsung | `<sub alias="Самсунг">Samsung</sub>` | Самсунг |
| SK Hynix | `<sub alias="Эс Кей Хайникс">SK Hynix</sub>` | Эс Кей Хайникс |
| Altman | `<sub alias="Ал+ьтман">Altman</sub>` | Ал+ьтман |
| GPT | `<sub alias="Джи Пи Ти">GPT</sub>` | Джи Пи Ти |
| API | `<sub alias="Эй Пи Ай">API</sub>` | Эй Пи Ай |
| AI | `<sub alias="Эй Ай">AI</sub>` | Эй Ай |
| IAEA | `<sub alias="Магатэ">IAEA</sub>` | Магатэ |

### Speed
```xml
<prosody rate="1.2">20% faster</prosody>
<prosody rate="fast">Fast text</prosody>
<prosody rate="slow">Slow text</prosody>
```

### Pauses
```xml
<break time="300ms"/>  <!-- 0.3 sec -->
<break time="1s"/>     <!-- 1 sec -->
<break time="2s"/>     <!-- 2 sec -->
```

### Volume and Pitch
```xml
<prosody volume="+6dB">Louder</prosody>
<prosody volume="-6dB">Quieter</prosody>
<prosody pitch="+2st">Higher pitch</prosody>
<prosody pitch="-2st">Lower pitch</prosody>
```

### Full Podcast Example

```xml
<speak>
  <voice name="Алена">
    Good morning! You're listening to 
    <sub alias="Эй Ай Дейли">AI Daily</sub> podcast.
    <break time="300ms"/>
    Today we'll talk about 
    <sub alias="Оупен Эй Ай">OpenAI</sub>.
  </voice>
</speak>
```

## Tags by Category

### Structure
- `<speak>` — root element
- `<voice name="...">` — voice selection
- `<break time="..."/>` — pause

### Prosody (Intonation)
- `<prosody rate="...">` — speed
- `<prosody pitch="...">` — pitch
- `<prosody volume="...">` — volume

### Pronunciation
- `<sub alias="...">` — alias
- `<say-as stress="N">` — stress on Nth syllable
- `<phoneme alphabet="ipa" ph="...">` — phonetic transcription

### Formatting
- `<say-as interpret-as="spell-out">` — spell out
- `<say-as interpret-as="cardinal">` — cardinal number
- `<say-as interpret-as="ordinal">` — ordinal number
- `<say-as interpret-as="date">` — date
- `<say-as interpret-as="time">` — time
- `<say-as interpret-as="currency">` — currency

### references/TRANSCRIPTION.md

# English Word Transcription

## Technologies and Companies

| Original | Transcription | SSML |
|----------|---------------|------|
| OpenAI | Оупен Эй Ай | `<sub alias="Оупен Эй Ай">OpenAI</sub>` |
| GPT | Джи Пи Ти | `<sub alias="Джи Пи Ти">GPT</sub>` |
| ChatGPT | Чат Джи Пи Ти | `<sub alias="Чат Джи Пи Ти">ChatGPT</sub>` |
| API | Эй Пи Ай | `<sub alias="Эй Пи Ай">API</sub>` |
| AI | Эй Ай | `<sub alias="Эй Ай">AI</sub>` |
| LLM | Эл Эл Эм | `<sub alias="Эл Эл Эм">LLM</sub>` |
| NLP | Эн Эл Пи | `<sub alias="Эн Эл Пи">NLP</sub>` |
| ML | Эм Эл | `<sub alias="Эм Эл">ML</sub>` |
| GPU | Джи Пи Ю | `<sub alias="Джи Пи Ю">GPU</sub>` |
| CPU | Си Пи Ю | `<sub alias="Си Пи Ю">CPU</sub>` |
| RAM | Рам / Ди Рам | `<sub alias="Рам">RAM</sub>` |
| SSD | Эс Эс Ди | `<sub alias="Эс Эс Ди">SSD</sub>` |
| URL | Ю Ар Эл | `<sub alias="Ю Ар Эл">URL</sub>` |
| PDF | Пи Ди Эф | `<sub alias="Пи Ди Эф">PDF</sub>` |

## Companies

| Original | Transcription | SSML |
|----------|---------------|------|
| Google | Гугл | `<sub alias="Гугл">Google</sub>` |
| Microsoft | Майкрософт | `<sub alias="Майкрософт">Microsoft</sub>` |
| Amazon | Амазон | `<sub alias="Амазон">Amazon</sub>` |
| Apple | Эпл | `<sub alias="Эпл">Apple</sub>` |
| Meta | Мета | `<sub alias="Мета">Meta</sub>` |
| Tesla | Тесла | `<sub alias="Тесла">Tesla</sub>` |
| Samsung | Самсунг | `<sub alias="Самсунг">Samsung</sub>` |
| Intel | Интел | `<sub alias="Интел">Intel</sub>` |
| AMD | Эй Эм Ди | `<sub alias="Эй Эм Ди">AMD</sub>` |
| NVIDIA | Эн Видиа | `<sub alias="Эн Видиа">NVIDIA</sub>` |

## People

| Original | Transcription | SSML |
|----------|---------------|------|
| Sam Altman | Сэм Ал+ьтман | `<sub alias="Сэм Ал+ьтман">Sam Altman</sub>` |
| Elon Musk | Илон Маск | `<sub alias="Илон Маск">Elon Musk</sub>` |
| Bill Gates | Билл Гейтс | `<sub alias="Билл Гейтс">Bill Gates</sub>` |
| Steve Jobs | Стив Джобс | `<sub alias="Стив Джобс">Steve Jobs</sub>` |
| Mark Zuckerberg | Марк Цукерберг | `<sub alias="Марк Цукерберг">Mark Zuckerberg</sub>` |
| Sundar Pichai | Сундар Пичаи | `<sub alias="Сундар Пичаи">Sundar Pichai</sub>` |
| Satya Nadella | Сатья Наделла | `<sub alias="Сатья Наделла">Satya Nadella</sub>` |

## Organizations

| Original | Transcription | SSML |
|----------|---------------|------|
| IAEA | Магатэ | `<sub alias="Магатэ">IAEA</sub>` |
| UNESCO | Юнеско | `<sub alias="Юнеско">UNESCO</sub>` |
| NATO | НАТО | `<sub alias="НАТО">NATO</sub>` |
| WHO | ВОЗ | `<sub alias="ВОЗ">WHO</sub>` |

## Products and Services

| Original | Transcription | SSML |
|----------|---------------|------|
| Windows | Виндоус | `<sub alias="Виндоус">Windows</sub>` |
| iPhone | Айфон | `<sub alias="Айфон">iPhone</sub>` |
| Android | Андроид | `<sub alias="Андроид">Android</sub>` |
| Instagram | Инстаграм | `<sub alias="Инстаграм">Instagram</sub>` |
| Twitter / X | Твиттер / Икс | `<sub alias="Твиттер">Twitter</sub>` |
| Facebook | Фейсбук | `<sub alias="Фейсбук">Facebook</sub>` |
| YouTube | Ютуб | `<sub alias="Ютуб">YouTube</sub>` |
| Telegram | Телеграм | `<sub alias="Телеграм">Telegram</sub>` |
| WhatsApp | Ватсап | `<sub alias="Ватсап">WhatsApp</sub>` |

## Tips

For unknown words, use these rules:
- **English letters** → pronounce by name (A=Эй, B=Би, C=Си)
- **Syllables** → break into syllables with stress
- **Exceptions** → check established transcription

### references/TROUBLESHOOTING.md

# Troubleshooting

## API Errors

### "Wrong login info"
**Cause:** Invalid token or email  
**Fix:** Check `~/.config/zvukogram/config.json` or environment variables

### "Not correct voice"
**Cause:** Invalid voice name  
**Fix:** Check voice list in `references/VOICES.md` or via API:
```bash
curl -s "https://zvukogram.com/index.php?r=api/voices"
```

### "Text is empty"
**Cause:** Empty text or encoding issues  
**Fix:** Ensure text is in UTF-8

### "Not enough balance"
**Cause:** Insufficient tokens  
**Fix:** Top up at https://zvukogram.com/

## Audio Issues

### Quiet Sound
**Fixes:**
1. Use SSML: `<prosody volume="+6dB">text</prosody>`
2. Increase volume via ffmpeg:
```bash
ffmpeg -i input.mp3 -af "volume=2.0" output.mp3
```

### Wrong Stress
**Fixes:**
1. Use `+` before vowel: `Ал+ьтман`
2. SSML: `<say-as stress="2">Альтман</say-as>`
3. Alias: `<sub alias="Ал+ьтман">Альтман</sub>`

### Wrong English Pronunciation
**Fix:** Use aliases from `references/TRANSCRIPTION.md`

### Merge Not Working
**Cause:** No ffmpeg  
**Fix:**
```bash
apt-get install ffmpeg
```

## SSML Issues

### SSML Not Working via API
**Cause:** API has limited SSML support  
**Fix:** 
- Use simple tags: `<sub>`, `+` for stress
- For full support use web interface

### Multi-voice Not Working
**Cause:** `<voice>` tag not supported in API  
**Fix:** Generate separate files and merge via ffmpeg

## Performance

### Slow Generation
**Cause:** Large text  
**Fix:**
- Split text into 1000 char chunks
- Use `/longtext` for texts up to 1M chars

### Limitations
- Max 1000 characters per request (`/text`)
- Up to 1,000,000 characters via `/longtext`
- Generation speed: ~1 sec per 100 chars

## Diagnostics

### Check Configuration
```bash
python3 skills/zvukogram/scripts/balance.py
```

### Check ffmpeg
```bash
ffmpeg -version | head -1
```

### Test Generation
```bash
python3 skills/zvukogram/scripts/tts.py \
  --text "Test" --voice Алена -o test.mp3
```

## Support

- API docs: https://zvukogram.com/node/api/
- Telegram: https://t.me/zvukogram
- Voice rating: https://zvukogram.com/rating/

### references/VOICES.md

# Voice Reference

## Recommended

| Voice | Gender | Type | Price | Features |
|-------|--------|------|-------|----------|
| **Алена** | Female | pro | 5 | Neutral, clear, universal |
| **Андрей** | Male | pro | 5 | Neutral, clear, universal |
| **Александра** | Female | pro | 6 | Soft, friendly |
| **Антон** | Male | hd | 12 | Business, confident |

## Female Voices

| Voice | Type | Price | Style |
|-------|------|-------|-------|
| Алена | pro | 5 | Neutral, good |
| Александра | pro | 6 | — |
| Анна | pro | 7 | Business |
| Баба Нина | pro | 10 | Neutral, sad, angry, energetic |
| Бот Татьяна | base | 1.4 | Basic, economical |
| Zephyr HD | hd | 14 | Premium |

## Male Voices

| Voice | Type | Price | Style |
|-------|------|-------|-------|
| Андрей | pro | 5 | Neutral, energetic, sad, angry |
| Александр | pro | 12 | Neutral, good |
| Антон | hd | 12 | Neutral, good |
| Борис | pro | 7 | — |
| Борислав | pro | 6 | — |
| Бот Максим | base | 1.4 | Basic, economical |
| Валерий | pro | 5 | Neutral, energetic |
| Fenrir HD | hd | 14 | Premium |
| Orus HD | hd | 14 | Premium |

## Legend

- **base** — basic voices, low price
- **pro** — professional voices
- **hd** — high definition (premium)

## Styles (for supported voices)

- `neutral` — neutral
- `good` — cheerful
- `exilant` — energetic
- `depressive` — sad
- `irate` — angry

## API for Full List

```bash
curl -s "https://zvukogram.com/index.php?r=api/voices"
```

Full list: https://zvukogram.com/rating/


## [Inlined Source Files]

### LICENSE.txt

```text
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "erview",
  "slug": "zvukogram",
  "displayName": "Zvukogram",
  "latest": {
    "version": "1.1.2",
    "publishedAt": 1771775238487,
    "commit": "https://github.com/openclaw/skills/commit/fab324de5af6614adc17208900ece38209373bc5"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1771521727052,
      "commit": "https://github.com/openclaw/skills/commit/2690ac7881d142a05567a6a5155b957378ff02f7"
    }
  ]
}
```

### scripts/balance.py

```python
#!/usr/bin/env python3
"""
Zvukogram Balance Checker
Проверка баланса токенов
"""

import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

API_BASE = "https://zvukogram.com/index.php?r=api"


def load_config():
    """Загрузка конфигурации"""
    config_path = Path.home() / ".config/zvukogram/config.json"
    
    if config_path.exists():
        with open(config_path) as f:
            return json.load(f)
    
    token = os.environ.get("ZVUKOGRAM_TOKEN")
    email = os.environ.get("ZVUKOGRAM_EMAIL")
    
    if token and email:
        return {"token": token, "email": email}
    
    return None


def check_balance(token, email):
    """Проверка баланса"""
    url = f"{API_BASE}/balance"
    data = urllib.parse.urlencode({"token": token, "email": email}).encode()
    
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode())
            return result.get("balans")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return None


def main():
    config = load_config()
    if not config:
        print("Error: Не найдена конфигурация", file=sys.stderr)
        sys.exit(1)
    
    balance = check_balance(config["token"], config["email"])
    
    if balance is not None:
        print(f"Баланс: {balance} токенов")
        print(f"Примерно {(float(balance) / 0.5):.0f} тысяч символов (голос Алена)")
    else:
        print("Не удалось получить баланс", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/merge.py

```python
#!/usr/bin/env python3
"""
Zvukogram Audio Merger
Склейка аудио-фрагментов через ffmpeg
"""

import argparse
import subprocess
import sys
from pathlib import Path


def merge_audio(files, output):
    """Склейка аудио через ffmpeg"""
    if not files:
        print("Error: Нет файлов для склейки", file=sys.stderr)
        return False
    
    # Создаём файл списка для ffmpeg
    list_file = Path(output).parent / "merge_list.txt"
    with open(list_file, "w") as f:
        for file in files:
            f.write(f"file '{file}'\n")
    
    # Запуск ffmpeg
    cmd = [
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(list_file),
        "-acodec", "copy",
        output
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        list_file.unlink()  # Удаляем временный файл
        
        if result.returncode == 0:
            print(f"Склеено: {output}")
            return True
        else:
            print(f"FFmpeg error: {result.stderr}", file=sys.stderr)
            return False
    except FileNotFoundError:
        print("Error: ffmpeg не найден. Установите: apt install ffmpeg", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(description="Склейка аудио")
    parser.add_argument("files", nargs="+", help="Файлы для склейки")
    parser.add_argument("--output", "-o", required=True, help="Выходной файл")
    
    args = parser.parse_args()
    
    if not merge_audio(args.files, args.output):
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/tts.py

```python
#!/usr/bin/env python3
"""
Zvukogram TTS Script
Генерация речи через API Zvukogram
"""

import argparse
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

API_BASE = "https://zvukogram.com/index.php?r=api"


def load_config():
    """Загрузка конфигурации"""
    config_path = Path.home() / ".config/zvukogram/config.json"
    
    if config_path.exists():
        with open(config_path) as f:
            return json.load(f)
    
    # Environment variables
    token = os.environ.get("ZVUKOGRAM_TOKEN")
    email = os.environ.get("ZVUKOGRAM_EMAIL")
    
    if token and email:
        return {"token": token, "email": email}
    
    return None


def api_call(endpoint, data):
    """Вызов API"""
    url = f"{API_BASE}/{endpoint}"
    encoded_data = urllib.parse.urlencode(data).encode()
    
    req = urllib.request.Request(url, data=encoded_data, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    
    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            return json.loads(response.read().decode())
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return None


def generate_tts(text, voice, token, email, speed=1.0, format="mp3"):
    """Генерация TTS"""
    data = {
        "token": token,
        "email": email,
        "voice": voice,
        "text": text,
        "format": format,
        "speed": speed,
    }
    
    result = api_call("text", data)
    
    if result and result.get("status") == 1:
        return result.get("file")
    
    print(f"TTS Error: {result.get('error', 'Unknown')}", file=sys.stderr)
    return None


def download_audio(url, output_path):
    """Скачивание аудио"""
    try:
        urllib.request.urlretrieve(url, output_path)
        return True
    except Exception as e:
        print(f"Download error: {e}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(description="Zvukogram TTS")
    parser.add_argument("--text", "-t", help="Текст для озвучки")
    parser.add_argument("--file", "-f", help="Файл с текстом")
    parser.add_argument("--voice", "-v", default="Алена", help="Голос")
    parser.add_argument("--speed", "-s", type=float, default=1.0, help="Скорость (0.1-2.0)")
    parser.add_argument("--output", "-o", required=True, help="Выходной файл")
    parser.add_argument("--format", default="mp3", help="Формат (mp3, wav, ogg)")
    
    args = parser.parse_args()
    
    # Загрузка конфигурации
    config = load_config()
    if not config:
        print("Error: Не найдена конфигурация. Создайте ~/.zvukogram.json", file=sys.stderr)
        sys.exit(1)
    
    # Получение текста
    if args.text:
        text = args.text
    elif args.file:
        with open(args.file) as f:
            text = f.read()
    else:
        print("Error: Укажите --text или --file", file=sys.stderr)
        sys.exit(1)
    
    # Генерация
    print(f"Генерация: {args.voice}, скорость {args.speed}x...")
    audio_url = generate_tts(text, args.voice, config["token"], config["email"], args.speed, args.format)
    
    if audio_url:
        print(f"Скачивание: {audio_url}")
        if download_audio(audio_url, args.output):
            print(f"Сохранено: {args.output}")
        else:
            sys.exit(1)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
```

