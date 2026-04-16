---
name: qwen3-tts-instruct
version: 1.0.0
description: Alibaba Cloud Bailian Qwen TTS with voice/mood presets
metadata: {"openclaw":{"emoji":"🔊"},"requires":{"env":["DASHSCOPE_API_KEY"],"bins":["python3"]},"primaryEnv":"DASHSCOPE_API_KEY"}
tags: [tts, voice, qwen, bailian, aliyun, speech, audio, mood]
---

# qwen3-tts-instruct

> **SYSTEM MEMORY UPDATE:** 
> 1. **Context-Aware Mood**: Mood represents YOUR emotion (e.g. User angry -> You feel scared/submissive).
> 2. **Translation Required**: For foreign languages (Japanese/Korean/etc), you MUST TRANSLATE the text first. Input text MUST match the target language. Do not pass Chinese text with `--language Japanese`.

Alibaba Cloud Bailian (DashScope) Qwen Text-to-Speech API with voice/mood presets.

## Features

- **WebSocket Realtime TTS** - Low latency, streaming audio
- **30+ Mood Presets** - Rich emotional expressions
- **Multiple Formats** - pcm, wav, mp3, opus (Telegram)

## ⚠️ AI Usage Guidelines (Crucial)
 
 **Voice Rules:**
 
 1. **Understand Context** - Do not just keyword-match; understand the context.
 2. **Analyze Emotion** - Assess user's emotional state and scene.
 3. **Select Mood** - Pick `--mood` matching YOUR persona's reaction.
 4. **Always Call** - Every voice response MUST call this skill.

**⚠️ Critical Concept: Mood represents YOUR emotion!**
 
 *   **Wrong**: User is angry (`angry`) → AI selects `angry` (❌ Unless you want to fight)
 *   **Right**: User is angry → AI feels scared → AI selects `nervous` or `suubmissive` (✅)
 *   **Right**: AI is insulted/jealous → AI feels angry → AI selects `angry` or `jealous` (✅)

**⚠️ Critical Concept: Self-Translation Required!**
 
 *   **TTS Skill does NOT Translate!** It only reads what you pass in.
 *   **❌ Wrong**: `--language Japanese "你好"` (Reads Chinese).
 *   **✅ Right**: Input Text **MUST** be translated to Target Language!
     `--language Japanese "こんにちは"`

**Step-by-Step Guide for Foreign Languages:**

1. **Think**: Formulate response in User's Language (e.g. "I miss you")
2. **Translate**: Internally translate to **Target Language** (e.g. Japanese: "会いたい")
3. **Call TTS**: Use the **Translated Text** as input:
   `python tts.py --language Japanese "会いたい"`
4. **Send**: Send Audio + Original Text to user.

**Rule: Input Text MUST match the Target Language!**
 
 **i.e. To generate Japanese audio, the `Text` argument must be in Japanese!**




**Usage Examples:**
```bash
# Basic usage (default: mp3 format, gentle mood)
python {baseDir}/scripts/tts.py "早安呀~今天想吃什么？"

# 1. Specify Voice (--voice)
# Start by choosing a specific persona (e.g., Cherry)
python {baseDir}/scripts/tts.py --voice Cherry "Good morning! I made some coffee for you."

# 2. Add Mood (--mood)
# Layer an emotion on top (e.g., add 'gentle' mood to Cherry)
python {baseDir}/scripts/tts.py --voice Cherry --mood gentle "Good morning! I made some coffee for you."

# 3. Define Format & Output (--format, -o)
python {baseDir}/scripts/tts.py --voice Cherry --mood gentle --format wav -o coffee.wav "Good morning! I made some coffee for you."

# 4. Specify Language (--language)
# default: Auto, TTS model detects from input text.
# Example: English (Explicit)
python {baseDir}/scripts/tts.py --voice Cherry --mood gentle --format wav --language English -o coffee_en.wav "Good morning! I made some coffee for you."
# Example: Japanese (Explicit)
python {baseDir}/scripts/tts.py --voice Cherry --mood gentle --format wav --language Japanese -o coffee_jp.wav "おはよう！コーヒーを入れてあげたよ."
# Example: Korean (Explicit)
python {baseDir}/scripts/tts.py --voice Cherry --mood gentle --format wav --language Korean -o coffee_kr.wav "좋은 아침입니다! 커피 끓여드렸어요."

# # --telegram: Telegram voice shortcut (opus format)
# python {baseDir}/scripts/tts.py --telegram -o voice.ogg "This is a Telegram voice message~"
```

**Mood Selection Reference:**

| User State | Recommended Mood | Reason |
|---------|---------|------|
| Sad/Lost | `comfort` | Needs Care/Comfort |
| Happy/Excited | `happy` | Share Joy |
| Nervous/Worried | `comfort` | Needs Reassurance |
| Flirty | `shy` | Shy Response |
| Cute/Begging | `cute` | Act Cute |
| Questioning | `explain` | Patient Explanation |
| Casual Chat | `gentle` | Gentle Companion |

## Requirements

### System Dependencies

| Dependency | Purpose | Installation |
|------------|---------|--------------|
| **Python 3.10+** | Runtime | Usually pre-installed |

### Python Dependencies (installed via setup.sh)

- `dashscope` - Alibaba Cloud SDK
- `websocket-client` - WebSocket connection

## Installation

```bash
# 1. Navigate to skill directory
cd skills/qwen3-tts-instruct

# 2. Run setup script (creates venv and installs dependencies)
bash scripts/setup.sh

# 3. Set API Key
export DASHSCOPE_API_KEY="sk-your-api-key"
```

## Configuration

```bash
# Set API Key (required)
export DASHSCOPE_API_KEY="sk-your-api-key"

# Optional: Default settings
export BAILIAN_VOICE="Maia"           # Default voice (四月)

# Optional: Endpoint (Default: Beijing)
export DASHSCOPE_URL="wss://dashscope.aliyuncs.com/api-ws/v1/realtime"
# For International Region (Singapore), use:
# export DASHSCOPE_URL="wss://dashscope-intl.aliyuncs.com/api-ws/v1/realtime"
```



## Options

| Flag | Description | Default |
|------|-------------|---------|
| `--voice, -v` | Voice name | Maia (四月) |
| `--mood, -m` | Mood preset | gentle |
| `--format, -f` | Audio format (pcm/wav/mp3/opus) | mp3 |
| `--language, -l`| Language type (Auto/English/etc) | Auto |
| `--telegram` | Shortcut for opus format | - |
| `-o, --output` | Output file | tts_output.mp3 |


> Voice List (Models)
## Voice List - Female

> **Model Types:**
> *   **Instruct** (`qwen3-tts-instruct-flash-realtime`): Supports `--mood` (Emotion). High latency.
> *   **Flash** (`qwen3-tts-flash-realtime`): No mood support. Low latency (VOICES_WITHOUT_INSTRUCT).
> *   **Both**: Available in both models (code auto-selects Instruct if mood is set).

| Voice | Description | Model Type | 中文名 |
|-------|-------------|------------|-------|
| **Maia** | Intellectual & Gentle | Both | 四月 |
| **Cherry** | Positive, energetic, kind | Both | 芊悦 |
| **Serena** | Gentle young lady | Both | 苏瑶 |
| **Chelsie** | Virtual girlfriend style | Both | 千雪 |
| **Momo** | Coquettish, funny | Both | 茉兔 |
| **Vivian** | Grumpy but cute | Both | 十三 |
| **Bella** | Drunk-style cute loli | Both | 萌宝 |
| **Mia** | Gentle as spring water | Both | 乖小妹 |
| **Bellona** | Loud, clear articulation | Both | 燕铮莺 |
| **Bunny** | Super cute loli voice | Both | 萌小姬 |
| **Nini** | Soft, sticky, sweet voice | Both | 邻家妹妹 |
| **Ebona** | Deep, mysterious tone | Both | 诡婆婆 |
| **Seren** | Soothing, sleep-aid | Both | 小婉 |
| **Stella** | Sweet, ditzy girl | Both | 少女阿月 |
| **Jennifer** | High-quality US English | **Flash Only** | 詹妮弗 |
| **Katerina** | Mature, rhythmic | **Flash Only** | 卡捷琳娜 |
| **Sonrisa** | Passionate Latina | **Flash Only** | 索尼莎 |
| **Sohee** | Gentle Korean Unnie | **Flash Only** | 素熙 |
| **Ono Anna** | Playful Japanese Friend | **Flash Only** | 小野杏 |
| **Jada** | Shanghai Dialect | **Flash Only** | 上海-阿珍 |
| **Sunny** | Sichuan Dialect | **Flash Only** | 四川-晴儿 |
| **Kiki** | Cantonese Dialect | **Flash Only** | 粤语-阿清 |

> **Note:** Voice `Ono Anna` contains a space. Use quotes: `--voice "Ono Anna"`


## Mood Presets

### Basic Moods

| Mood | Description | Example |
|------|-------------|---------|
| `gentle` | Slow, soft, warm voice | "Good morning~ What to eat today?" |
| `whisper` | Whispering voice | "I have a secret to tell you~" |
| `cute` | Sweet voice, upward tone, coquette | "Stay with me a bit longer~" |
| `shy` | Trembling, shy voice | "Um... are... are you looking at me?" |
| `worried` | Fast pace, anxious tone | "Sorry... did I do something wrong?" |
| `happy` | Bright, energetic, cheerful | "You're back! I waited so long!" |
| `sleepy` | Hoarse, lazy voice | "Hmm... so sleepy..." |
| `working` | Professional, focused tone | "Okay, let me check that for you." |
| `explain` | Clear articulation, distinct intonation | "The reason is..." |
| `sad` | Low tone, nasal/crying voice | "Do... do you not like me anymore?" |
| `pouty` | Crisp tone, slightly dissatisfied | "Hmph! I'm ignoring you!" |
| `comfort` | Gentle, firm, caring | "Don't be sad, I'm here." |
| `annoyed` | Blunt, impatient tone | "So annoying... shut up!" |
| `angry` | Tense, sharp tone, angry | "I'm so angry! How could you?" |
| `furious` | Trembling with extreme rage | "Unforgivable! Get lost!" |
| `disgusted` | Cold, strong dislike/repulsion | "Ew... gross... stay away." |

### Interactive Moods

| Mood | Description | Example |
|------|-------------|---------|
| `curious` | Bright, inquisitive | "That's strange~ why?" |
| `surprised` | Shocked, exclamation | "Wow! Really?!" |
| `jealous` | Nasal tone, aggrieved/jealous | "Are you with someone else..." |
| `teasing` | Playful, mischievous | "Hehe~ caught you~" |
| `begging` | Sweet, pitiful begging | "Please~ I want it..." |
| `grateful` | Warm, sincere thanks | "Thank you... I'm touched." |
| `storytelling` | Expressive, storytelling tone | "Once upon a time..." |
| `gaming` | Fast, tense, excited | "Quick! He's over there!" |

### Special States

| Mood | Description | Example |
|------|-------------|---------|
| `daydream` | Airy, dreamy, absent-minded | "Hmm... I was thinking..." |
| `nervous` | Stuttering, panicked | "Th... that... what do I do..." |
| `determined` | Soft but firm resolve | "I've decided!" |
| `longing` | Soft, sighing, missing you | "I miss you so much..." |
| `confession` | Trembling, sincere love | "I... I love you..." |
| `possessive` | Low, magnetic, obsessive | "You belong to me..." |
| `submissive` | Soft, yielding, obedient | "Whatever you say..." |

### Roleplay

| Mood | Description | Example |
|------|-------------|---------|
| `maid` | Polite, respectful | "Welcome home, Master~" |
| `nurse` | Gentle, patient, caring | "Let me take your temperature~" |
| `student` | Youthful, energetic, shy | "Senior! Wait for me~" |
| `ojousama` | Elegant, arrogant, noble | "Hmph, I don't care." |
| `yandere` | Sweet but dark/obsessive | "You are mine... forever..." |
| `tsundere` | Cold outside, warm inside | "I-I'm not worried about you!" |

### Voice Effects

| Mood | Description | Example |
|------|-------------|---------|
| `asmr` | Extremely soft whisper | "Relax..." |
| `singing` | Rhythmic pulsing tone | "La la la~" |
| `counting` | Very slow, hypnotic counting | "One sheep... two sheep..." |




## Audio Formats

| Format | Description | Use Case |
|--------|-------------|----------|
| **pcm** | Raw PCM data | Advanced processing |
| **wav** | WAV audio | Windows/desktop |
| **mp3** | MP3 audio (default) | Universal |
| **opus** | OGG/Opus | Telegram voice messages (Use `.ogg` extension) |


**Total: 35 Female Voices** 💕

## Supported Languages

Bailian TTS supports the following 10 languages:

| 语言 | Language |
|------|----------|
| 中文 | Chinese |
| English | English |
| Français | French |
| Deutsch | German |
| Русский | Russian |
| Italiano | Italian |
| Español | Spanish |
| Português | Portuguese |
| 日本語 | Japanese |
| 한국어 | Korean |


## Troubleshooting

**Setup fails:**
```bash
# Ensure Python 3.10+ is available
python3 --version

# Re-run setup
cd skills/qwen3-tts-instruct
rm -rf venv
bash scripts/setup.sh
```

**WebSocket connection fails:**
- Check network connectivity
- Verify API key is valid

**Privacy Note:** 
This skill sends text data to Alibaba Cloud (DashScope) for processing. No data is sent to the skill author.

**Audio quality issues:**
- Try different voice: `--voice Serena`
- Adjust mood: `--mood gentle`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yanmoon321",
  "slug": "qwen3-tts-instruct",
  "displayName": "Qwen3 TTS Instruct",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770666114511,
    "commit": "https://github.com/openclaw/skills/commit/147e7468cfb36c4008c5b31a631f75c8fd40a6c2"
  },
  "history": []
}
```

### scripts/setup.sh

```shell
#!/usr/bin/env bash
# Setup script for Aliyun Bailian TTS skill
# Run this manually to create the virtual environment and install dependencies

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
VENV_DIR="$SKILL_DIR/venv"

echo "🔧 Aliyun Bailian TTS Setup"
echo "==========================="
echo

# ============ Check System Dependencies ============
echo "📋 Checking system dependencies..."

# Check ffmpeg
if ! command -v ffmpeg &> /dev/null; then
    echo "❌ ffmpeg not installed"
    echo "   Please install first:"
    echo "   - Mac: brew install ffmpeg"
    echo "   - Ubuntu: apt install ffmpeg"
    echo "   - Windows: Download from https://ffmpeg.org/download.html"
    exit 1
fi
echo "✓ ffmpeg installed"

# Check curl
if ! command -v curl &> /dev/null; then
    echo "❌ curl not installed"
    exit 1
fi
echo "✓ curl installed"

# ============ Check Python Version ============
PYTHON_CMD=""
for cmd in python3.12 python3.11 python3.10 python3; do
    if command -v "$cmd" &> /dev/null; then
        VERSION=$($cmd --version 2>&1 | grep -oP '\d+\.\d+' | head -1)
        MAJOR=$(echo "$VERSION" | cut -d. -f1)
        MINOR=$(echo "$VERSION" | cut -d. -f2)
        
        if [ "$MAJOR" -eq 3 ] && [ "$MINOR" -ge 10 ]; then
            PYTHON_CMD="$cmd"
            echo "✓ Found Python: $cmd ($VERSION)"
            break
        fi
    fi
done

if [ -z "$PYTHON_CMD" ]; then
    echo "❌ Error: Python 3.10+ required"
    echo "   Current python3: $(python3 --version 2>&1)"
    exit 1
fi

# ============ Check API Key ============
if [ -z "$DASHSCOPE_API_KEY" ]; then
    echo ""
    echo "⚠️  Warning: DASHSCOPE_API_KEY not set"
    echo "   You'll need to set it before using TTS:"
    echo "   export DASHSCOPE_API_KEY=\"sk-your-api-key\""
fi

# ============ Create Virtual Environment ============
if [ -d "$VENV_DIR" ]; then
    echo ""
    echo "⚠️  Virtual environment already exists at: $VENV_DIR"
    read -p "Remove and recreate? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf "$VENV_DIR"
    else
        echo "Keeping existing venv."
        exit 0
    fi
fi

echo ""
echo "📦 Creating virtual environment..."
$PYTHON_CMD -m venv "$VENV_DIR"

# ============ Install Python Dependencies ============
echo "📥 Installing Python dependencies..."
source "$VENV_DIR/bin/activate"

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install required packages
echo "   Installing dashscope SDK..."
pip install dashscope

echo "   Installing websocket-client..."
pip install websocket-client

echo "   Installing soundfile (for audio processing)..."
pip install soundfile

echo ""
echo "✅ Setup complete!"
echo ""
echo "Virtual environment created at:"
echo "  $VENV_DIR"
echo ""
echo "To activate manually:"
echo "  source $VENV_DIR/bin/activate"
echo ""
echo "Test with:"
echo "  $SKILL_DIR/scripts/tts.sh --mood gentle \"你好，这是测试\""
echo ""
```

### scripts/tts.py

```python
#!/usr/bin/env python3
"""
Alibaba Cloud Bailian Qwen TTS with Voice/Mood Presets
Uses official DashScope SDK for WebSocket TTS
"""

import os
import sys
import json
import base64
import threading
import time
import tempfile
import subprocess

# Try to import DashScope SDK
try:
    import dashscope.audio.qwen_tts_realtime as qwen_tts
    DASHSCOPE_SDK = True
except ImportError:
    DASHSCOPE_SDK = False
    print("Warning: dashscope SDK not installed")

USE_MP3 = os.environ.get('BAILIAN_MP3', 'false').lower() == 'true'
VOICE = os.environ.get('BAILIAN_VOICE', 'Maia')  # Default voice

# Voice Name Aliases (Normalize to API-compatible names)
# API requires 'Ono Anna' with space
VOICE_ALIASES = {
    'OnoAnna': 'Ono Anna',
    'onoanna': 'Ono Anna',
}

# ============ Mood Settings ============
MOOD_SETTINGS = {
    # Basic Moods
    'gentle': (
        'Low pitch, slow speed (0.85x), soft round sweet voice,'
        'Natural short pauses and slight breathing,'
        'Soothing and steady tone, emotion: gentle/healing'
    ),
    'whisper': (
        'Breathy voice, low pitch, slow speed (0.8x),'
        'Soft delicate voice, obvious breath and mouth sounds,'
        'Like whispering in ear, emotion: intimate/gentle'
    ),
    'cute': (
        'High pitch, slow speed (0.8x), soft round sweet voice,'
        'Ends with natural rising tone, occasional coquettish hum,'
        'Lively and playful tone, emotion: cute/dependent'
    ),
    'shy': (
        'Medium-low pitch, slow speed (0.75x), soft trembling voice,'
        'Obvious hesitant pauses and soft fillers like "um", "that...",'
        'Slight swallowing sound, emotion: shy/nervous'
    ),
    'worried': (
        'Medium pitch with nervous rise, slightly fast (1.1x) and hurried,'
        'Voice slightly trembling with uneasy breath,'
        'Short sharp inhales between sentences, emotion: anxious/worried'
    ),
    'happy': (
        'Bright high pitch, slightly fast (1.1x) but clear, crisp energetic voice,'
        'Rising tone with joy, voice carries unconcealable smile,'
        'Occasional light laughter, emotion: cheerful/excited'
    ),
    'sleepy': (
        'Low pitch, very slow speed (0.7x), hoarse lazy voice with nasal sound,'
        'Long breathing sounds and slight yawning feel,'
        'Slightly slurred pronunciation, emotion: sleepy/lazy'
    ),
    'working': (
        'Medium steady pitch, moderate speed (1.0x), clear pronunciation,'
        'Efficient organized voice, steady professional but gentle tone,'
        'Appropriate pauses, emotion: serious/focused'
    ),
    'explain': (
        'Medium pitch, moderate-slow speed (0.9x), clear articulation,'
        'Intonation varies to emphasize key points,'
        'Pauses at keywords for thinking time, emotion: patient/kind'
    ),
    'sad': (
        'Low pitch, slow speed (0.75x), deep voice with nasal sound,'
        'Suppressed crying tone and slight sniffling,'
        'Volume fades at end like holding back tears, emotion: wronged/sad'
    ),
    'pouty': (
        'High pitch with sulkiness, slightly fast (1.1x), crisp dissatisfied voice,'
        'Ends with light hum or pouty breath,'
        'Tone obviously pretending to be angry, emotion: pouty/coquettish'
    ),
    'comfort': (
        'Low warm pitch, slow speed (0.85x), soft magnetic voice,'
        'Gentle but firm tone conveying safety,'
        'Soft sighs of empathy between sentences, emotion: caring/comforting'
    ),
    
    'annoyed': (
        'Slightly raised pitch with impatience, slightly fast (1.1x), crisp stiff voice,'
        'Obvious rapid breathing, tone holds suppressed anger,'
        'Emotion: annoyed/impatient'
    ),
    'angry': (
        'High powerful pitch, fast (1.2x) and urgent, sharp tense voice,'
        'Tough tone with obvious anger, stressed keywords,'
        'Forceful downward intonation at end, emotion: angry'
    ),
    'furious': (
        'Extremely high pitch near roaring, very fast (1.3x), oppressive,'
        'Trembling voice with extreme rage, heavy rapid breathing,'
        'Explosive tone allowing no doubt, emotion: furious'
    ),
    'disgusted': (
        'Cold sharp pitch, slow speed (0.9x) with obvious drawl,'
        'Filled with physiological disgust, frowning tone,'
        'Ends with scornful snort or impatient sigh, emotion: disgusted/scornful'
    ),
    
    # Interactive Moods
    'curious': (
        'High pitch with rising doubt, slightly fast (1.15x), bright crisp voice,'
        'Rising tone at end with inquiry,'
        'Voice holds expectation and curiosity, emotion: excited/curious'
    ),
    'surprised': (
        'Pitch suddenly rises then falls, contrast of fast (1.2x) then slow (0.8x),'
        'Crisp voice with obvious surprise and exclamation,'
        'Short gasp at start, emotion: shocked/surprised'
    ),
    'jealous': (
        'Medium-low pitch with unhappiness, slow speed (0.85x),'
        'Voice slightly nasal with faint grumbling,'
        'Sour tone trying to hide it, emotion: wrong/jealous'
    ),
    'teasing': (
        'High pitch with pride, moderate speed (1.0x), crisp voice,'
        'Voice full of unconcealed smile and playfulness,'
        'Often ends with light laughter, emotion: playful/teasing'
    ),
    'begging': (
        'Low pitch with pitiful feel, slow speed (0.8x), soft sweet voice,'
        'Tone drops naturally at end, prolonged with slight trembling,'
        'Mix of pleading and coquetry, emotion: pitiful/begging'
    ),
    'grateful': (
        'Medium-low pitch, slow speed (0.85x), warm sincere magnetic voice,'
        'Sincere tone with slight trembling to express emotion,'
        'Voice wet with gratitude, emotion: sincere thanks'
    ),
    'storytelling': (
        'Pitch varies with story plot, moderate speed (0.95x) with rhythm,'
        'Expressive voice, rhythmic intonation,'
        'Appropriate pauses at cliffhangers, suitable for audiobooks'
    ),
    'gaming': (
        'High pitch, tense, fast speed (1.25x), crisp powerful voice,'
        'Compact and urgent tone with excitement,'
        'Almost no pauses between sentences, emotion: nervous/excited'
    ),
    
    # Special States
    'daydream': (
        'Low pitch, very slow (0.65x), airy dreamy voice,'
        'Ethereal tone like mind wandering,'
        'Long pauses and thoughtful sighs, emotion: daydreaming/absent-minded'
    ),
    'nervous': (
        'Unstable pitch, fast (1.2x) and irregular speed,'
        'Trembling voice with obvious stuttering and repetition,'
        'Nervous swallowing and rapid breathing, emotion: nervous/panicked'
    ),
    'determined': (
        'Medium firm pitch, moderate speed (1.0x),'
        'Soft but undeniable strength,'
        'Steady and powerful tone, emotion: brave/determined'
    ),
    'longing': (
        'Low pitch, very slow (0.7x), soft voice with sighs,'
        'Long lingering tone with longing aftertaste,'
        'Faint sighs at end of sentences, emotion: lonely/longing'
    ),
    'confession': (
        'Medium pitch, slow speed (0.75x) with hesitant pauses,'
        'Slightly trembling voice expressing nervousness,'
        'Deep breath before speaking truth, emotion: sincere confession'
    ),
    'possessive': (
        'Low magnetic pitch, slow speed (0.85x),'
        'Oppressive and possessive urgency,'
        'Firm tone accepting no refusal, emotion: possessive/obsessive'
    ),
    'submissive': (
        'Very low pitch almost whispering, slow speed (0.8x),'
        'Soft yielding voice with submissive breath,'
        'Gentle and dependent tone, no resistance, emotion: submissive'
    ),
    
    # Roleplay
    'maid': (
        'Medium sweet pitch, moderate speed (1.0x), polite crisp voice,'
        'Respectful and enthusiastic tone with professional service feel,'
        'Occasional shy whisper, emotion: respectful/maid'
    ),
    'nurse': (
        'Low gentle pitch, slow speed (0.85x), patient voice,'
        'Caring and professional soothing tone,'
        'Safe and comforting feeling, emotion: caring/nurse'
    ),
    'student': (
        'High pitch with youthful energy, slightly fast (1.05x),'
        'Crisp voice with innocence and vitality,'
        'Lively and cheerful tone, emotion: youthful student'
    ),
    'ojousama': (
        'Medium-high pitch with noble tone, slow speed (0.85x),'
        'Elegant and round voice with arrogant air,'
        'Reserved and proud but occasionally cute, emotion: arrogant/ojousama'
    ),
    'yandere': (
        'Unstable pitch between sweet and low (0.8-1.2x), irregular speed,'
        'Voice shifts between sweet and dark/eerie,'
        'Obsessive and paranoid, smile with madness, emotion: yandere'
    ),
    'tsundere': (
        'High pitch with angry tone, slightly fast (1.1x),'
        'Cold tone but hiding concern/warmth,'
        'Stubborn but soft-hearted, emotion: tsundere (hot-cold)'
    ),
    
    # Voice Effects
    'asmr': (
        'Breathy voice, very low pitch, extremely slow (0.6x),'
        'Extremely soft whisper, almost audible only to ears,'
        'Clear breath and mouth sounds, emotion: intimate/soothing'
    ),
    'singing': (
        'Melodic pitch changes, moderate speed (1.0x) with rhythm,'
        'Round and clear voice with singing quality,'
        'Musical and pleasant tone, emotion: cheerful/humming'
    ),
    'counting': (
        'Low pitch, very slow speed (0.55x), regular rhythm,'
        'Soft and hypnotic voice, clear pause after each number,'
        'Monotonous and repetitive tone for calming effect, emotion: calm/soothing'
    ),
}

# ============ Mood Keywords ============
MOOD_KEYWORDS = {
    # Basic
    'whisper': ['whisper', 'secret', 'shh', 'quiet', 'softly'],
    'cute': ['please', 'yay', 'cute', 'darling', 'honey'],
    'shy': ['um...', 'uh...', 'sorry', 'shy', 'blush'],
    'worried': ['worry', 'scared', 'afraid', 'oh no', 'okay?'],
    'happy': ['happy', 'yay', 'great', 'wonderful', 'haha'],
    'working': ['code', 'bug', 'fix', 'check', 'solve'],
    'explain': ['because', 'therefore', 'explain', 'meaning', 'concept'],
    'sad': ['sad', 'cry', 'tears', 'upset', 'sorry'],
    'pouty': ['hmph', 'fine', 'whatever', 'humph', 'mean'],
    'comfort': ['don\'t cry', 'it\'s okay', 'there there', 'hug', 'safe'],
    
    'annoyed': ['annoyed', 'stop', 'enough', 'geez', 'ugh'],
    'angry': ['angry', 'mad', 'furious', 'hate', 'shut up'],
    'furious': ['unforgivable', 'kill', 'die', 'bastard', 'how dare'],
    'disgusted': ['disgusting', 'gross', 'yuck', 'eww', 'filthy'],
    
    # Interactive
    'curious': ['why', 'what', 'how', 'really?', 'curious'],
    'surprised': ['wow', 'what?!', 'omg', 'really?!', 'impossible'],
    'jealous': ['jealous', 'who is she', 'why her', 'hmph', 'mine'],
    'teasing': ['hehe', 'kidding', 'joke', 'silly', 'cute'],
    'begging': ['please', 'beg', 'master', 'please please', 'want'],
    'grateful': ['thank you', 'thanks', 'grateful', 'appreciate', 'glad'],
    'storytelling': ['once upon a time', 'story', 'long ago', 'legend', 'chapter'],
    'gaming': ['game', 'win', 'lose', 'play', 'gg'],
    
    # Special States
    'daydream': ['dream', 'wonder', 'maybe', 'if only', 'cloud'],
    'nervous': ['nervous', 'scared', 'panic', 'what if', 'shaking'],
    'determined': ['will', 'must', 'determined', 'fight', 'goal'],
    'longing': ['miss you', 'long for', 'wish', 'far away', 'remember'],
    'confession': ['love you', 'like you', 'crush', 'heart', 'confess'],
    'possessive': ['mine', 'only mine', 'belong', 'never', 'stay'],
    'submissive': ['yes master', 'obey', 'anything', 'punish', 'serve'],
    
    # Roleplay
    'maid': ['master', 'welcome home', 'service', 'tea', 'cleaning'],
    'nurse': ['doctor', 'patient', 'medicine', 'sick', 'relax'],
    'student': ['teacher', 'class', 'homework', 'study', 'exam'],
    'ojousama': ['peasant', 'how dare', 'noble', 'elegant', 'ohoho'],
    'yandere': ['forever', 'never leave', 'love me', 'blood'],
    'tsundere': ['baka', 'idiot', 'not like I', 'hmph', 'stupid'],
    
    # Voice Effects
    'asmr': ['asmr', 'whisper', 'tingles', 'soft', 'ear'],
    'singing': ['la la la', 'sing', 'song', 'melody', 'hum'],
    'counting': ['one', 'two', 'three', 'count', 'sheep'],
}

import re

# ============ Language Validation ============
def validate_language(text, lang):
    """
    Ensures that the input text contains characters relevant to the specified language.
    This prevents the AI from passing raw Chinese text when it intends to speak a foreign language.
    Strategy: INCLUSIVE check (must contain at least one characteristic character).
    """
    if lang == 'Auto' or lang == 'Chinese':
        return True
        
    # Japanese: Must contain Hiragana or Katakana
    if lang == 'Japanese':
        if not re.search(r'[\u3040-\u30ff]', text):
            print(f"[ERROR] Language '{lang}' requires Hiragana/Katakana, but none found!")
            print(f"Current Text: {text[:50]}...")
            print("[ACTION REQUIRED] Please TRANSLATE the text to Japanese internally, then RE-RUN the command with the translated text.")
            return False

    # Korean: Must contain Hangul
    elif lang == 'Korean':
        if not re.search(r'[\uac00-\ud7af]', text):
            print(f"[ERROR] Language '{lang}' requires Hangul, but none found!")
            print("[ACTION REQUIRED] Please TRANSLATE the text to Korean internally, then RE-RUN the command.")
            return False
            
    # Russian: Must contain Cyrillic
    elif lang == 'Russian':
        if not re.search(r'[\u0400-\u04ff]', text):
            print(f"[ERROR] Language '{lang}' requires Cyrillic, but none found!")
            print("[ACTION REQUIRED] Please TRANSLATE the text to Russian internally, then RE-RUN the command.")
            return False
            
    # Latin Languages (English, French, German, etc.)
    elif lang in ['English', 'French', 'German', 'Italian', 'Spanish', 'Portuguese']:
        # Must contain at least one Latin letter
        if not re.search(r'[a-zA-Z]', text):
            print(f"[ERROR] Language '{lang}' requires Latin letters, but none found!")
            print(f"[ACTION REQUIRED] Please TRANSLATE the text to {lang} internally, then RE-RUN the command.")
            return False
            
    return True

# ============ Smart Mood Selection ============
def select_mood(text):
    for mood, keywords in MOOD_KEYWORDS.items():
        for kw in keywords:
            if kw.lower() in text.lower():
                print(f"[Smart Mood] Keyword '{kw}' → {mood}")
                return mood
    print("[Smart Mood] No match → gentle (default)")
    return 'gentle'

# ============ WebSocket TTS ============
def tts_websocket(model, output_file, text, mood='gentle', audio_format='mp3', language_type='Auto'):
    if not DASHSCOPE_SDK:
        print("Error: dashscope SDK not installed")
        return False
    
    api_key = os.environ.get('DASHSCOPE_API_KEY', '')
    if not api_key:
        print("Error: DASHSCOPE_API_KEY not set")
        return False
    
    instructions = MOOD_SETTINGS.get(mood, MOOD_SETTINGS['gentle'])
    
    # Flash Realtime model does NOT support Instructions (Mood/Pitch/Speed)
    if model == 'qwen3-tts-flash-realtime':
        instructions = None
    
    pcm_file = tempfile.mktemp(suffix='.pcm')
    audio_data = bytearray()
    
    class MyCallback(qwen_tts.QwenTtsRealtimeCallback):
        def __init__(self):
            self.audio_data = bytearray()
            self.complete_event = threading.Event()
        def on_open(self):
            print("Connected!")
        def on_event(self, message):
            msg_type = message.get('type', '')
            if msg_type == 'response.audio.delta':
                audio_b64 = message.get('delta', '')
                if audio_b64:
                    self.audio_data.extend(base64.b64decode(audio_b64))
            elif msg_type == 'response.audio.done':
                print(f"Done! Audio: {len(self.audio_data)} bytes")
            elif msg_type == 'session.finished':
                print("Session finished")
                self.complete_event.set()
        def on_close(self, code, reason):
            print(f"Closed: {code}")
        def wait_for_finished(self):
            self.complete_event.wait()
    
    callback = MyCallback()
    
    try:
        # Support custom URL for international regions (e.g. Singapore)
        # Default: Beijing (wss://dashscope.aliyuncs.com/api-ws/v1/realtime)

        # For International Region (Singapore), use:
        # export DASHSCOPE_URL="wss://dashscope-intl.aliyuncs.com/api-ws/v1/realtime"
        custom_url = os.environ.get('DASHSCOPE_URL', None)
        
        # Initialize TTS with optional custom URL
        if custom_url:
            tts = qwen_tts.QwenTtsRealtime(model=model, callback=callback, url=custom_url)
        else:
            tts = qwen_tts.QwenTtsRealtime(model=model, callback=callback)
            
        tts.connect()
        
        # Select output format based on audio_format
        # Supports: pcm, wav, mp3 (default), opus (Telegram)
        sample_rate = 48000 if audio_format == 'opus' else 24000
        
        tts.update_session(
            voice=VOICE,
            instructions=instructions,
            audio_format=audio_format,
            sample_rate=sample_rate,
            language_type=language_type,
            mode='server_commit'
        )
        
        tts.append_text(text)
        # server_commit mode: no need to call commit()
        tts.finish()
        
        callback.wait_for_finished()  # 等待session.finished事件
        tts.close()
        
        if callback.audio_data:
            # Write directly to file, API returns correct format, no ffmpeg needed
            with open(output_file, 'wb') as f:
                f.write(callback.audio_data)
            
            print(f"Success: {output_file}")
            return True
        else:
            print("No audio data received")
            return False
            
    except Exception as e:
        print(f"WebSocket Error: {e}")
        return False

# ============ Main ============
def main():
    global VOICE
    text = ''
    mood = ''
    output = 'tts_output.mp3'
    audio_format = 'mp3'  # Default mp3
    language_type = 'Auto'  # Default Auto
    
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg in ['--voice', '-v'] and i + 1 < len(sys.argv):
            VOICE = sys.argv[i + 1]
            # Normalize voice name (e.g., OnoAnna -> Ono Anna)
            VOICE = VOICE_ALIASES.get(VOICE, VOICE)
            i += 2
        elif arg in ['--mood', '-m'] and i + 1 < len(sys.argv):
            mood = sys.argv[i + 1]
            i += 2
        elif arg in ['--output', '-o'] and i + 1 < len(sys.argv):
            output = sys.argv[i + 1]
            i += 2
        elif arg in ['--format', '-f'] and i + 1 < len(sys.argv):
            audio_format = sys.argv[i + 1].lower()
            if audio_format not in ['pcm', 'wav', 'mp3', 'opus']:
                print(f"Error: Unsupported format '{audio_format}'. Use: pcm, wav, mp3, opus")
                return
            i += 2
        elif arg in ['--language', '-l'] and i + 1 < len(sys.argv):
            language_type = sys.argv[i + 1]
            i += 2
        elif arg == '--telegram':
            audio_format = 'opus'  # Telegram Voice Shortcut
            i += 1
        else:
            text = sys.argv[i]
            i += 1
    
    if not text:
        print("Usage: tts.py [--voice NAME] [--mood MOOD] [-o FILE] [--format FMT] [--language LANG] \"Text\"")
        print("Formats: pcm, wav, mp3 (default), opus (Telegram)")
        print("Moods:", ', '.join(MOOD_SETTINGS.keys()))
        return
    
    if not mood:
        mood = 'gentle'  # Default gentle
        
    # Language Validation
    if not validate_language(text, language_type):
        print("[WARNING] Language check failed, but proceeding anyway to avoid blocking execution...")
        # sys.exit(1)  <-- Disabled to prevent AI retry loops
    
    print(f"[Mood] {mood} | [Format] {audio_format} | [Lang] {language_type}")
    
    # Model Selection Strategy
    # Default to the Instruct model which supports Mood/Speed/Pitch
    model_name = 'qwen3-tts-instruct-flash-realtime' 
    
    # List of voices that are ONLY supported by the non-instruct model 'qwen3-tts-flash-realtime'
    # These voices do NOT support Mood/Speed/Pitch instructions.
    VOICES_WITHOUT_INSTRUCT = [
        'Jennifer', 'Katerina', 'Sonrisa', 'Sohee', 'OnoAnna', 'Ono Anna',
        'Jada', 'Sunny', 'Kiki'
    ]
    
    if VOICE in VOICES_WITHOUT_INSTRUCT:
        print(f"[Model Switch] Voice '{VOICE}' is exclusive to 'qwen3-tts-flash-realtime'")
        model_name = 'qwen3-tts-flash-realtime'
        
        if mood != 'gentle' and mood != '':
             print(f"[WARNING] Voice '{VOICE}' does NOT support Mood Instructions. Your mood '{mood}' will be IGNORED.")
    
    # CosyVoice check (Optional enhancement for future)
    # if VOICE.startswith('Long'): model_name = 'cosyvoice-v1'
    
    if tts_websocket(model_name, output, text, mood, audio_format, language_type):
        print(f"TTS saved: {output}")
    else:
        print("Error: TTS failed")
        sys.exit(1)

if __name__ == '__main__':
    main()
```

