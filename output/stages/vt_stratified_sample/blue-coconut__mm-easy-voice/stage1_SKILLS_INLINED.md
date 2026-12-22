---
name: mmEasyVoice
description: Simple text-to-speech skill using MiniMax Voice API. Converts text to audio with customizable voice selection. Use for generating speech audio from text.
---

# MiniMax Easy Voice

Simple text-to-speech skill powered by MiniMax Voice API. Converts any text into natural-sounding audio with customizable voice selection.


## Usage
### [Step 1] Preparation

**IMPORTANT:** Before using this skill, always verify the environment:

```bash
python check_environment.py
```

**If API key is not set:**
```bash
export MINIMAX_VOICE_API_KEY="your-api-key-here"
```

**Requirements:**
- Python 3.8+
- MINIMAX_VOICE_API_KEY environment variable (required)
- FFmpeg (optional, for audio merging/conversion)


### [Step 2] Generate speech audio from text

Convert any text to speech in one command:

```bash
# Default voice (male-qn-qingse)
python mmvoice.py tts "Hello, this is a test." -o test.mp3

# Chinese text
python mmvoice.py tts "你好，这是一个测试。" -o test_cn.mp3

# Specify a different voice by "-v voice_id"
python mmvoice.py tts "Hello world" -v female-shaonv -o hello.mp3

# Specify output path
python mmvoice.py tts "Your text" -o /path/to/output.mp3
```

**Required parameters:**
- `text`: The text you want to convert to speech
- `-o OUTPUT`: Output audio file path (required)

**Optional parameters:**
- `-v VOICE_ID`: Voice to use (default: male-qn-qingse)


### Usage Details

**Text length limits:**
- Up to 10,000 characters per request
- For longer text, split into multiple requests and merge later

**Pause insertion:** Use `<#x#>` where x = pause duration in seconds
- Example: `"Hello<#1.5#>world"` = 1.5 second pause between words
- Range: 0.01 to 99.99 seconds

**Emotion matching:** speech-2.8 models automatically match emotions to your text content



## Voice Selection

Choose the right voice for your content by consulting the voice catalog:

```bash
# List all available voices
python mmvoice.py list-voices
```

**Voice catalog:** `reference/voice_catalog.md`

Contains:
- All available system voices (male, female)
- Voice characteristics and recommended use cases
- How to select the right voice for your content


## Advanced Options

### Voice Management

**List available voices:**
```bash
python mmvoice.py list-voices
```

**Clone a voice from audio sample:**
```bash
python mmvoice.py clone audio_file.mp3 --voice-id my-custom-voice
```

**Design a voice from description:**
```bash
python mmvoice.py design "A warm, gentle female voice" --voice-id designed-voice
```


### Audio Processing

**Merge multiple audio files:**
```bash
python mmvoice.py merge file1.mp3 file2.mp3 file3.mp3 -o combined.mp3
```

**Convert audio format:**
```bash
python mmvoice.py convert input.wav -o output.mp3 --format mp3
```


## Reference Documents

Open these when needed for more details:

|| Document | When to Use |
||----------|-------------|
|| `reference/voice_catalog.md` | Choosing a voice_id |
|| `reference/getting-started.md` | Environment setup |
|| `reference/audio-guide.md` | Audio processing |
|| `reference/voice-guide.md` | Voice cloning and design |
|| `reference/troubleshooting.md` | Common issues and solutions |


## Troubleshooting

Common issues:

1. **API key not set:** Run `export MINIMAX_VOICE_API_KEY="your-key"`
2. **FFmpeg missing:** Install with `brew install ffmpeg` (macOS) or `sudo apt install ffmpeg` (Ubuntu)
3. **Voice not found:** Use `python mmvoice.py list-voices` to see available voices

Run environment check:
```bash
python check_environment.py
```

See `reference/troubleshooting.md` for more solutions.

## [Additional Markdown]

### reference/audio-guide.md

# Audio Processing Guide

Audio processing commands using FFmpeg.

## Merge Audio

Combine multiple audio files:

```bash
python mmvoice.py merge file1.mp3 file2.mp3 file3.mp3 -o combined.mp3

# With crossfade
python mmvoice.py merge a.mp3 b.mp3 -o merged.mp3 --crossfade 300
```

## Convert Format

Convert between audio formats:

```bash
# Basic conversion
python mmvoice.py convert input.wav -o output.mp3

# With specific parameters
python mmvoice.py convert input.wav -o output.mp3 --format mp3 --bitrate 192k --sample-rate 32000
```

## Notes

- FFmpeg must be installed for audio processing
- Supported formats: mp3, wav, flac, ogg, m4a, aac, wma, opus, pcm

### reference/getting-started.md

# Getting Started

Quick setup guide for MiniMax Voice Maker.

## Environment Setup

### 1. Install dependencies

```bash
# Navigate to project directory
cd mmVoice_Maker

# Install Python packages
pip install -r requirements.txt

# Install FFmpeg (required for audio processing)
# macOS:
brew install ffmpeg

# Ubuntu/Debian:
sudo apt install ffmpeg
```

### 2. Set API key

```bash
export MINIMAX_VOICE_API_KEY="your-api-key-here"
```

### 3. Verify setup

```bash
python check_environment.py
```

## Quick Test

```bash
# Basic TTS test
python mmvoice.py tts "Hello, this is a test." -o test.mp3
```

## Next Steps

- **Choose a voice**: See `reference/voice_catalog.md`
- **Audio processing**: See `reference/audio-guide.md`
- **Voice cloning/design**: See `reference/voice-guide.md`
- **Troubleshooting**: See `reference/troubleshooting.md`

### reference/troubleshooting.md

# Troubleshooting

Common issues and solutions.

## Environment Issues

### MINIMAX_VOICE_API_KEY not set

**Error**: `ValueError: MINIMAX_VOICE_API_KEY is required`

**Solution**:
```bash
export MINIMAX_VOICE_API_KEY="your-api-key"
```

### FFmpeg not found

**Error**: `RuntimeError: FFmpeg not installed`

**Solution**:
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Verify
ffmpeg -version
```

---

## API Errors

### Authentication failure

**Error**: `401 Unauthorized`

**Solution**:
- Verify API key is correct
- Check key hasn't expired
- Ensure no extra spaces in key

### Rate limiting

**Error**: `429 Too Many Requests`

**Solution**:
- Add delays between requests
- Check your plan limits

---

## Audio Issues

### Merge failed

**Error**: `RuntimeError: FFmpeg command failed`

**Solution**:
- Ensure all input files exist
- Check formats are compatible
- Verify FFmpeg is installed

### Volume inconsistent

**Solution**: Normalize after merging
```bash
python mmvoice.py merge a.mp3 b.mp3 -o merged.mp3 --no-normalize
```

---

## Voice Issues

### Voice not found

**Solution**: List available voices
```bash
python mmvoice.py list-voices
```

### Cloned voice expired

**Issue**: Voice deleted after 7 days

**Solution**: Use voice with TTS within 7 days to save permanently.

### Clone failed

**Check requirements**:
- Duration: 10s–5min
- File size: ≤20MB
- Format: mp3, wav, m4a

---

## Quick Reference

| Error | Solution |
|-------|----------|
| `MINIMAX_VOICE_API_KEY is required` | `export MINIMAX_VOICE_API_KEY="key"` |
| `FFmpeg not installed` | `brew install ffmpeg` |
| `Voice not found` | `python mmvoice.py list-voices` |
| `401 Unauthorized` | Check API key validity |
| `429 Too Many Requests` | Add delays between requests |

## Getting Help

1. Check `reference/voice_catalog.md` for voice selection
2. Verify environment with `python check_environment.py`

### reference/voice-guide.md

# Voice Management Guide

Create and manage custom voices.

## List Voices

View all available voices:

```bash
python mmvoice.py list-voices
```

Shows system voices and any custom (cloned/designed) voices.

## Voice Cloning

Create a custom voice from an audio sample:

```bash
# Quick clone
python mmvoice.py clone audio_file.mp3 --voice-id my-custom-voice

# With preview
python mmvoice.py clone audio.mp3 --voice-id my-voice --preview "Test text" --preview-output preview.mp3
```

**Requirements:**
- Audio duration: 10s–5min
- File size: ≤20MB
- Formats: mp3, wav, m4a

## Voice Design

Design a voice from a text description:

```bash
python mmvoice.py design "A warm, gentle female voice" --voice-id designed-voice
```

## Notes

- Custom voices expire after 7 days if not used
- Use a voice with TTS to keep it permanently

### reference/voice_catalog.md

# MiniMax Voice Catalog

Complete reference for all available voices in the MiniMax Voice API.

## How to Choose a Voice

Choosing the right voice for your project is easy! Follow this two ways:

**Way 1: Search in Voice Recommendation**  
Start with the **[Voice Recommendation](#voice-recommendation)** section, which gives recommended voices by content type and characteristics. If you don't find a suitable voice (language-matched, content-matched, characteristics-matched), browse the **[System Voices List (categorized by language)](#system-voices-list-categorized-by-language)** section.

**Way 2: Browse System Voices List**  
If you don't find a suitable voice in the recommendation, browse the **[System Voices List (categorized by language)](#system-voices-list-categorized-by-language)** section.

---

## Contents

- [Voice Recommendation](#voice-recommendation) - Find voices by content type and characteristics
- [System Voices List (categorized by language)](#system-voices-list-categorized-by-language) - Complete voice database by language
- [Voice Parameters](#voice-parameters) - Configure voice settings (speed, volume, pitch, emotion)
- [Custom Voices](#custom-voices) - Voice cloning and voice design options
- [Voice Comparison Table](#voice-comparison-table) - Quick reference comparison
- [Voice IDs for Quick Reference](#voice-ids-for-quick-reference) - Most popular voices at a glance

---


## Voice Recommendation

### By Content Type

**Story & Narration**
- Recommended: `audiobook_female_1`, `audiobook_male_1`
- Characteristics: Sustained performance, clear articulation, good pacing

**News & Announcements**
- Recommended: `Chinese (Mandarin)_News_Anchor`, `Chinese (Mandarin)_Male_Announcer`
- Characteristics: Authoritative, clear, professional pacing

**Documentary**
- Recommended: `doc_commentary`
- Characteristics: Professional, clear, consistent pacing


### By Characteristics

#### Children's Voices

| voice_id | Name | Description | Best For | Language |
|----------|------|-------------|----------|----------|
| `clever_boy` | 聪明男童 | Smart, witty boy voice | Children's content, educational | Chinese (Mandarin) |
| `cute_boy` | 可爱男童 | Adorable young boy voice | Kids' content, animations | Chinese (Mandarin) |
| `lovely_girl` | 萌萌女童 | Cute, sweet girl voice | Children's stories, games | Chinese (Mandarin) |
| `cartoon_pig` | 卡通猪小琪 | Cartoon character voice | Animations, comedy, entertainment | Chinese (Mandarin) |
| `Korean_SweetGirl` | Sweet Girl | Sweet, adorable young girl voice | Children's content, romance | Korean |
| `Indonesian_SweetGirl` | Sweet Girl | Sweet, adorable girl voice | Children's content, friendly | Indonesian |
| `English_Sweet_Girl` | Sweet Girl | Sweet, innocent young girl voice | Children's content, friendly | English |
| `Spanish_Kind-heartedGirl` | Kind-hearted Girl | Warm, compassionate girl voice | Children's content, warm | Spanish |
| `Portuguese_Kind-heartedGirl` | Kind-hearted Girl | Warm, compassionate girl voice | Children's content, warm | Portuguese |

#### Youthful Voices

| voice_id | Name | Description | Best For | Language |
|----------|------|-------------|----------|----------|
| `male-qn-qingse` | 青涩青年 | Youthful, inexperienced young man voice | Campus stories, coming-of-age content | Chinese (Mandarin) |
| `male-qn-daxuesheng` | 青年大学生 | Young university student voice | Campus content, educational | Chinese (Mandarin) |
| `female-shaonv` | 少女 | Young maiden voice | Romance, youth content | Chinese (Mandarin) |
| `bingjiao_didi` | 病娇弟弟 | Tsundere young brother voice | Romance, character-driven content | Chinese (Mandarin) |
| `junlang_nanyou` | 俊朗男友 | Handsome boyfriend voice | Romance, dating content | Chinese (Mandarin) |
| `chunzhen_xuedi` | 纯真学弟 | Innocent junior student voice | Campus stories, youth content | Chinese (Mandarin) |
| `lengdan_xiongzhang` | 冷淡学长 | Cool senior student voice | Campus stories, romance | Chinese (Mandarin) |
| `diadia_xuemei` | 嗲嗲学妹 | Flirty junior girl voice | Romance, dating content | Chinese (Mandarin) |
| `danya_xuejie` | 淡雅学姐 | Elegant senior girl voice | Campus stories, romance | Chinese (Mandarin) |
| `Chinese (Mandarin)_Straightforward_Boy` | 率真弟弟 | Frank, straightforward boy voice | Casual, direct content | Chinese (Mandarin) |
| `Chinese (Mandarin)_Sincere_Adult` | 真诚青年 | Sincere young adult voice | Honest, genuine content | Chinese (Mandarin) |
| `Chinese (Mandarin)_Pure-hearted_Boy` | 清澈邻家弟弟 | Pure-hearted neighbor boy voice | Innocent, wholesome content | Chinese (Mandarin) |
| `Korean_CheerfulBoyfriend` | Cheerful Boyfriend | Energetic, loving boyfriend voice | Romance, dating content | Korean |
| `Korean_ShyGirl` | Shy Girl | Timid, reserved girl voice | Comedy, romance | Korean |
| `Japanese_SportyStudent` | Sporty Student | Energetic athletic student voice | Sports, youth content | Japanese |
| `Japanese_InnocentBoy` | Innocent Boy | Pure, naive young boy voice | Children's content | Japanese |
| `Spanish_SincereTeen` | SincereTeen | Honest, genuine teenager voice | Youth, authentic | Spanish |
| `Spanish_Strong-WilledBoy` | Strong-willed Boy | Determined, persistent boy voice | Youth, motivation | Spanish |

#### Adult Voices

| voice_id | Name | Description | Best For | Language |
|----------|------|-------------|----------|----------|
| `female-chengshu` | 成熟女性 | Mature woman voice | Sophisticated, adult content | Chinese (Mandarin) |
| `female-yujie` | 御姐 | Mature, elegant woman voice | Romance, professional content | Chinese (Mandarin) |
| `female-tianmei` | 甜美女性 | Sweet, pleasant woman voice | Soft, gentle content | Chinese (Mandarin) |
| `badao_shaoye` | 霸道少爷 | Arrogant young master voice | Drama, character roles | Chinese (Mandarin) |
| `wumei_yujie` | 妩媚御姐 | Charming mature woman voice | Romance, mature content | Chinese (Mandarin) |
| `Chinese (Mandarin)_Gentleman` | 温润男声 | Gentle, refined male voice | Narration, storytelling | Chinese (Mandarin) |
| `Chinese (Mandarin)_Unrestrained_Young_Man` | 不羁青年 | Unrestrained young man voice | Casual, entertainment content | Chinese (Mandarin) |
| `Chinese (Mandarin)_Southern_Young_Man` | 南方小哥 | Southern young man voice | Regional character, casual content | Chinese (Mandarin) |
| `Chinese (Mandarin)_Gentle_Youth` | 温润青年 | Gentle young man voice | Narration, calm content | Chinese (Mandarin) |
| `Chinese (Mandarin)_Warm_Girl` | 温暖少女 | Warm young girl voice | Friendly, supportive content | Chinese (Mandarin) |
| `Chinese (Mandarin)_Soft_Girl` | 柔和少女 | Soft, gentle girl voice | Calm, soothing content | Chinese (Mandarin) |
| `Korean_PlayboyCharmer` | Playboy Charmer | Smooth, flirtatious male voice | Romance, entertainment | Korean |
| `Korean_CalmLady` | Calm Lady | Composed, serene female voice | Meditation, relaxation | Korean |
| `Spanish_ConfidentWoman` | Confident Woman | Self-assured, capable woman voice | Professional, empowerment | Spanish |
| `Portuguese_ConfidentWoman` | Confident Woman | Self-assured, capable woman voice | Professional, empowerment | Portuguese |

#### Elderly Voices

| voice_id | Name | Description | Best For | Language |
|----------|------|-------------|----------|----------|
| `Chinese (Mandarin)_Humorous_Elder` | 搞笑大爷 | Humorous old man voice | Comedy, entertainment | Chinese (Mandarin) |
| `Chinese (Mandarin)_Kind-hearted_Elder` | 花甲奶奶 | Kind elderly lady voice | Stories, warm content | Chinese (Mandarin) |
| `Chinese (Mandarin)_Kind-hearted_Antie` | 热心大婶 | Kind-hearted auntie voice | Warm, friendly content | Chinese (Mandarin) |
| `Japanese_IntellectualSenior` | Intellectual Senior | Wise, knowledgeable elder voice | Narration, educational | Japanese |
| `Korean_IntellectualSenior` | Intellectual Senior | Wise, knowledgeable elder voice | Educational, narration | Korean |
| `Spanish_Wiselady` | Wise Lady | Experienced, wise woman voice | Guidance, advice | Spanish |
| `Portuguese_Wiselady` | Wise Lady | Experienced, wise woman voice | Guidance, advice | Portuguese |
| `Spanish_SereneElder` | Serene Elder | Calm, peaceful elderly voice | Meditation, wisdom | Spanish |
| `Portuguese_SereneElder` | Serene Elder | Calm, peaceful elderly voice | Meditation, wisdom | Portuguese |
| `English_Gentle-voiced_man` | Gentle-voiced Man | Soft-spoken, kind male voice | Calm, supportive content | English |

#### Professional Voices

| voice_id | Name | Description | Best For | Language |
|----------|------|-------------|----------|----------|
| `male-qn-jingying` | 精英青年 | Elite, ambitious young man voice | Business, professional content | Chinese (Mandarin) |
| `Chinese (Mandarin)_News_Anchor` | 新闻女声 | News anchor female voice | News broadcasts, current affairs | Chinese (Mandarin) |
| `Chinese (Mandarin)_Male_Announcer` | 播报男声 | Male announcer voice | Announcements, broadcasts | Chinese (Mandarin) |
| `Chinese (Mandarin)_Reliable_Executive` | 沉稳高管 | Reliable executive voice | Corporate, business content | Chinese (Mandarin) |
| `Cantonese_ProfessionalHost（F)` | 专业女主持 | Professional female host voice | Cantonese broadcasts, hosting | Chinese (Cantonese) |
| `Cantonese_ProfessionalHost（M)` | 专业男主持 | Professional male host voice | Cantonese broadcasts, hosting | Chinese (Cantonese) |
| `English_Trustworthy_Man` | Trustworthy Man | Reliable, sincere male voice | Business, narration | English |
| `French_Male_Speech_New` | Level-Headed Man | Calm, reasonable male voice | Professional, narration | French |
| `Japanese_CalmLady` | Calm Lady | Composed, serene female voice | Meditation, relaxation | Japanese |
| `Korean_CalmGentleman` | Calm Gentleman | Composed, refined gentleman voice | Formal, professional | Korean |
| `Spanish_CaptivatingStoryteller` | Captivating Storyteller | Engaging, magnetic narrator voice | Audiobooks, storytelling | Spanish |
| `Portuguese_Narrator` | Narrator | Professional narrative voice | Documentaries, narration | Portuguese |
| `Italian_Narrator` | Narrator | Professional narrative voice | Documentaries, storytelling | Italian |
| `Polish_male_1_sample4` | Male Narrator | Professional narrative voice | Documentaries, narration | Polish |
| `Hindi_female_1_v2` | News Anchor | Professional news anchor voice | News, broadcasts | Hindi |

---

## System Voices List (categorized by language)

### Chinese Mandarin Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `male-qn-qingse` | 青涩青年 | Youthful, inexperienced young man voice | Campus stories, coming-of-age content |
| `male-qn-jingying` | 精英青年 | Elite, ambitious young man voice | Business, professional content |
| `male-qn-badao` | 霸道青年 | Arrogant, dominant young man voice | Drama, romance, character roles |
| `male-qn-daxuesheng` | 青年大学生 | Young university student voice | Campus content, educational |
| `female-shaonv` | 少女 | Young maiden voice | Romance, youth content |
| `female-yujie` | 御姐 | Mature, elegant woman voice | Romance, professional content |
| `female-chengshu` | 成熟女性 | Mature woman voice | Sophisticated, adult content |
| `female-tianmei` | 甜美女性 | Sweet, pleasant woman voice | Soft, gentle content |
| `male-qn-qingse-jingpin` | 青涩青年-beta | Youthful voice (enhanced version) | Campus stories, improved quality |
| `male-qn-jingying-jingpin` | 精英青年-beta | Elite voice (enhanced version) | Professional, enhanced quality |
| `male-qn-badao-jingpin` | 霸道青年-beta | Arrogant voice (enhanced version) | Drama, enhanced quality |
| `male-qn-daxuesheng-jingpin` | 青年大学生-beta | Student voice (enhanced version) | Campus, enhanced quality |
| `female-shaonv-jingpin` | 少女-beta | Maiden voice (enhanced version) | Youth content, enhanced quality |
| `female-yujie-jingpin` | 御姐-beta | Mature woman (enhanced version) | Romance, enhanced quality |
| `female-chengshu-jingpin` | 成熟女性-beta | Mature woman (enhanced version) | Adult content, enhanced quality |
| `female-tianmei-jingpin` | 甜美女性-beta | Sweet voice (enhanced version) | Soft content, enhanced quality |
| `clever_boy` | 聪明男童 | Smart, witty boy voice | Children's content, educational |
| `cute_boy` | 可爱男童 | Adorable young boy voice | Kids' content, animations |
| `lovely_girl` | 萌萌女童 | Cute, sweet girl voice | Children's stories, games |
| `cartoon_pig` | 卡通猪小琪 | Cartoon character voice | Animations, comedy, entertainment |
| `bingjiao_didi` | 病娇弟弟 | Tsundere young brother voice | Romance, character-driven content |
| `junlang_nanyou` | 俊朗男友 | Handsome boyfriend voice | Romance, dating content |
| `chunzhen_xuedi` | 纯真学弟 | Innocent junior student voice | Campus stories, youth content |
| `lengdan_xiongzhang` | 冷淡学长 | Cool senior student voice | Campus stories, romance |
| `badao_shaoye` | 霸道少爷 | Arrogant young master voice | Drama, character roles |
| `tianxin_xiaoling` | 甜心小玲 | Sweet Xiao Ling voice | Character roles, animations |
| `qiaopi_mengmei` | 俏皮萌妹 | Playful cute girl voice | Comedy, light-hearted content |
| `wumei_yujie` | 妩媚御姐 | Charming mature woman voice | Romance, mature content |
| `diadia_xuemei` | 嗲嗲学妹 | Flirty junior girl voice | Romance, dating content |
| `danya_xuejie` | 淡雅学姐 | Elegant senior girl voice | Campus stories, romance |
| `Arrogant_Miss` | 嚣张小姐 | Arrogant young lady voice | Drama, character roles |
| `Robot_Armor` | 机械战甲 | Robotic armor voice | Sci-fi, game characters |
| `Chinese (Mandarin)_Reliable_Executive` | 沉稳高管 | Reliable executive voice | Corporate, business content |
| `Chinese (Mandarin)_News_Anchor` | 新闻女声 | News anchor female voice | News broadcasts, current affairs |
| `Chinese (Mandarin)_Mature_Woman` | 傲娇御姐 | Tsundere mature woman voice | Romance, character-driven content |
| `Chinese (Mandarin)_Unrestrained_Young_Man` | 不羁青年 | Unrestrained young man voice | Casual, entertainment content |
| `Chinese (Mandarin)_Kind-hearted_Antie` | 热心大婶 | Kind-hearted auntie voice | Warm, friendly content |
| `Chinese (Mandarin)_HK_Flight_Attendant` | 港普空姐 | HK accent flight attendant voice | Regional character, entertainment |
| `Chinese (Mandarin)_Humorous_Elder` | 搞笑大爷 | Humorous old man voice | Comedy, entertainment |
| `Chinese (Mandarin)_Gentleman` | 温润男声 | Gentle, refined male voice | Narration, storytelling |
| `Chinese (Mandarin)_Warm_Bestie` | 温暖闺蜜 | Warm bestie female voice | Friendly, supportive content |
| `Chinese (Mandarin)_Male_Announcer` | 播报男声 | Male announcer voice | Announcements, broadcasts |
| `Chinese (Mandarin)_Sweet_Lady` | 甜美女声 | Sweet lady voice | Soft, gentle content |
| `Chinese (Mandarin)_Southern_Young_Man` | 南方小哥 | Southern young man voice | Regional character, casual content |
| `Chinese (Mandarin)_Wise_Women` | 阅历姐姐 | Experienced wise woman voice | Advice, guidance content |
| `Chinese (Mandarin)_Gentle_Youth` | 温润青年 | Gentle young man voice | Narration, calm content |
| `Chinese (Mandarin)_Warm_Girl` | 温暖少女 | Warm young girl voice | Friendly, supportive content |
| `Chinese (Mandarin)_Kind-hearted_Elder` | 花甲奶奶 | Kind elderly lady voice | Stories, warm content |
| `Chinese (Mandarin)_Cute_Spirit` | 憨憨萌兽 | Cute cartoon spirit voice | Animations, children's content |
| `Chinese (Mandarin)_Radio_Host` | 电台男主播 | Radio host male voice | Podcasts, radio shows |
| `Chinese (Mandarin)_Lyrical_Voice` | 抒情男声 | Lyrical male singing voice | Music, singing content |
| `Chinese (Mandarin)_Straightforward_Boy` | 率真弟弟 | Frank, straightforward boy voice | Casual, direct content |
| `Chinese (Mandarin)_Sincere_Adult` | 真诚青年 | Sincere young adult voice | Honest, genuine content |
| `Chinese (Mandarin)_Gentle_Senior` | 温柔学姐 | Gentle senior girl voice | Campus stories, supportive content |
| `Chinese (Mandarin)_Stubborn_Friend` | 嘴硬竹马 | Stubborn childhood friend voice | Drama, character-driven content |
| `Chinese (Mandarin)_Crisp_Girl` | 清脆少女 | Crisp, clear young girl voice | Clear, bright content |
| `Chinese (Mandarin)_Pure-hearted_Boy` | 清澈邻家弟弟 | Pure-hearted neighbor boy voice | Innocent, wholesome content |
| `Chinese (Mandarin)_Soft_Girl` | 柔和少女 | Soft, gentle girl voice | Calm, soothing content |

### Chinese Cantonese Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Cantonese_ProfessionalHost（F)` | 专业女主持 | Professional female host voice | Cantonese broadcasts, hosting |
| `Cantonese_GentleLady` | 温柔女声 | Gentle Cantonese female voice | Soft, warm Cantonese content |
| `Cantonese_ProfessionalHost（M)` | 专业男主持 | Professional male host voice | Cantonese broadcasts, hosting |
| `Cantonese_PlayfulMan` | 活泼男声 | Playful Cantonese male voice | Entertainment, casual content |
| `Cantonese_CuteGirl` | 可爱女孩 | Cute Cantonese girl voice | Children's content, animations |
| `Cantonese_KindWoman` | 善良女声 | Kind Cantonese female voice | Warm, friendly content |

### English Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Santa_Claus` | Santa Claus | Festive, jolly male voice | Holiday content, children's stories |
| `Grinch` | Grinch | Whiny, mischievous voice | Comedy, entertainment, holiday |
| `Rudolph` | Rudolph | Cute, nasal reindeer voice | Children's content, holiday |
| `Arnold` | Arnold | Deep, robotic terminator voice | Sci-fi, action, character roles |
| `Charming_Santa` | Charming Santa | Smooth, charismatic Santa voice | Holiday, entertainment |
| `Charming_Lady` | Charming Lady | Elegant, sophisticated female voice | Professional, romance |
| `Sweet_Girl` | Sweet Girl | Sweet, innocent young girl voice | Children's content, friendly |
| `Cute_Elf` | Cute Elf | Playful, tiny elf voice | Fantasy, children's content |
| `Attractive_Girl` | Attractive Girl | Attractive, engaging female voice | Entertainment, marketing |
| `Serene_Woman` | Serene Woman | Calm, peaceful female voice | Meditation, relaxation |
| `English_Trustworthy_Man` | Trustworthy Man | Reliable, sincere male voice | Business, narration |
| `English_Graceful_Lady` | Graceful Lady | Elegant, refined female voice | Formal, professional |
| `English_Aussie_Bloke` | Aussie Bloke | Casual, friendly Australian male voice | Casual, entertainment |
| `English_Whispering_girl` | Whispering Girl | Soft, whisper voice | Romance, intimate content |
| `English_Diligent_Man` | Diligent Man | Hardworking, earnest male voice | Motivational, educational |
| `English_Gentle-voiced_man` | Gentle-voiced Man | Soft-spoken, kind male voice | Calm, supportive content |

### Japanese Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Japanese_IntellectualSenior` | Intellectual Senior | Wise, knowledgeable elder voice | Narration, educational |
| `Japanese_DecisivePrincess` | Decisive Princess | Confident, royal princess voice | Animation, games, drama |
| `Japanese_LoyalKnight` | Loyal Knight | Brave, faithful knight voice | Fantasy, games, stories |
| `Japanese_DominantMan` | Dominant Man | Powerful, commanding male voice | Action, leadership |
| `Japanese_SeriousCommander` | Serious Commander | Stern, authoritative commander voice | Military, games |
| `Japanese_ColdQueen` | Cold Queen | Distant, majestic queen voice | Drama, fantasy |
| `Japanese_DependableWoman` | Dependable Woman | Reliable, supportive female voice | Supportive, guidance |
| `Japanese_GentleButler` | Gentle Butler | Polite, refined servant voice | Comedy, animation |
| `Japanese_KindLady` | Kind Lady | Warm, gentle noblewoman voice | Warm, comforting |
| `Japanese_CalmLady` | Calm Lady | Composed, serene female voice | Meditation, relaxation |
| `Japanese_OptimisticYouth` | Optimistic Youth | Cheerful, positive young person voice | Youth content, motivation |
| `Japanese_GenerousIzakayaOwner` | Generous Izakaya Owner | Friendly, welcoming tavern owner voice | Casual, comedy |
| `Japanese_SportyStudent` | Sporty Student | Energetic athletic student voice | Sports, youth content |
| `Japanese_InnocentBoy` | Innocent Boy | Pure, naive young boy voice | Children's content |
| `Japanese_GracefulMaiden` | Graceful Maiden | Elegant, gentle young woman voice | Romance, drama |

### Korean Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Korean_SweetGirl` | Sweet Girl | Sweet, adorable young girl voice | Children's content, romance |
| `Korean_CheerfulBoyfriend` | Cheerful Boyfriend | Energetic, loving boyfriend voice | Romance, dating content |
| `Korean_EnchantingSister` | Enchanting Sister | Charming, captivating sister voice | Family, drama |
| `Korean_ShyGirl` | Shy Girl | Timid, reserved girl voice | Comedy, romance |
| `Korean_ReliableSister` | Reliable Sister | Trustworthy, dependable sister voice | Supportive, guidance |
| `Korean_StrictBoss` | Strict Boss | Authoritative, demanding boss voice | Business, drama |
| `Korean_SassyGirl` | Sassy Girl | Bold, witty girl voice | Comedy, entertainment |
| `Korean_ChildhoodFriendGirl` | Childhood Friend Girl | Familiar, friendly childhood friend voice | Romance, nostalgia |
| `Korean_PlayboyCharmer` | Playboy Charmer | Smooth, flirtatious male voice | Romance, entertainment |
| `Korean_ElegantPrincess` | Elegant Princess | Graceful, royal princess voice | Animation, fantasy |
| `Korean_BraveFemaleWarrior` | Brave Female Warrior | Courageous female warrior voice | Action, fantasy |
| `Korean_BraveYouth` | Brave Youth | Heroic young person voice | Action, youth |
| `Korean_CalmLady` | Calm Lady | Composed, serene female voice | Meditation, relaxation |
| `Korean_EnthusiasticTeen` | EnthusiasticTeen | Excited, energetic teenager voice | Youth content |
| `Korean_SoothingLady` | Soothing Lady | Calming, comforting female voice | Relaxation, support |
| `Korean_IntellectualSenior` | Intellectual Senior | Wise, knowledgeable elder voice | Educational, narration |
| `Korean_LonelyWarrior` | Lonely Warrior | Solitary, melancholic warrior voice | Drama, fantasy |
| `Korean_MatureLady` | MatureLady | Sophisticated, adult female voice | Professional, drama |
| `Korean_InnocentBoy` | Innocent Boy | Pure, naive young boy voice | Children's content |
| `Korean_CharmingSister` | Charming Sister | Attractive, delightful sister voice | Family, romance |
| `Korean_AthleticStudent` | Athletic Student | Sporty, energetic student voice | Sports, youth |
| `Korean_BraveAdventurer` | Brave Adventurer | Courageous explorer voice | Adventure, fantasy |
| `Korean_CalmGentleman` | Calm Gentleman | Composed, refined gentleman voice | Formal, professional |
| `Korean_WiseElf` | Wise Elf | Ancient, mystical elf voice | Fantasy, narration |
| `Korean_CheerfulCoolJunior` | Cheerful Cool Junior | Popular, friendly junior voice | Youth, entertainment |
| `Korean_DecisiveQueen` | Decisive Queen | Authoritative, commanding queen voice | Drama, fantasy |
| `Korean_ColdYoungMan` | Cold Young Man | Distant, aloof young man voice | Drama, romance |
| `Korean_MysteriousGirl` | Mysterious Girl | Enigmatic, secretive girl voice | Mystery, drama |
| `Korean_QuirkyGirl` | Quirky Girl | Eccentric, unique girl voice | Comedy, entertainment |
| `Korean_ConsiderateSenior` | Considerate Senior | Thoughtful, caring elder voice | Warm, supportive |
| `Korean_CheerfulLittleSister` | Cheerful Little Sister | Playful, adorable younger sister voice | Family, comedy |
| `Korean_DominantMan` | Dominant Man | Powerful, commanding male voice | Leadership, action |
| `Korean_AirheadedGirl` | Airheaded Girl | Bubbly, spacey girl voice | Comedy, entertainment |
| `Korean_ReliableYouth` | Reliable Youth | Trustworthy, dependable young person voice | Supportive, youth |
| `Korean_FriendlyBigSister` | Friendly Big Sister | Warm, protective elder sister voice | Family, support |
| `Korean_GentleBoss` | Gentle Boss | Kind, understanding boss voice | Business, supportive |
| `Korean_ColdGirl` | Cold Girl | Aloof, distant girl voice | Drama, romance |
| `Korean_HaughtyLady` | Haughty Lady | Arrogant, proud woman voice | Drama, comedy |
| `Korean_CharmingElderSister` | Charming Elder Sister | Attractive, graceful elder sister voice | Romance, family |
| `Korean_IntellectualMan` | Intellectual Man | Smart, knowledgeable male voice | Educational, professional |
| `Korean_CaringWoman` | Caring Woman | Nurturing, supportive woman voice | Supportive, warm |
| `Korean_WiseTeacher` | Wise Teacher | Experienced, knowledgeable teacher voice | Educational |
| `Korean_ConfidentBoss` | Confident Boss | Self-assured, capable boss voice | Business, leadership |
| `Korean_AthleticGirl` | Athletic Girl | Sporty, energetic girl voice | Sports, fitness |
| `Korean_PossessiveMan` | PossessiveMan | Intense, protective male voice | Romance, drama |
| `Korean_GentleWoman` | Gentle Woman | Soft-spoken, kind woman voice | Calm, supportive |
| `Korean_CockyGuy` | Cocky Guy | Confident, slightly arrogant male voice | Comedy, entertainment |
| `Korean_ThoughtfulWoman` | ThoughtfulWoman | Reflective, caring woman voice | Drama, support |
| `Korean_OptimisticYouth` | Optimistic Youth | Positive, hopeful young person voice | Motivation, youth |

### Spanish Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Spanish_SereneWoman` | Serene Woman | Calm, peaceful female voice | Relaxation, meditation |
| `Spanish_MaturePartner` | Mature Partner | Sophisticated, adult partner voice | Romance, drama |
| `Spanish_CaptivatingStoryteller` | Captivating Storyteller | Engaging, magnetic narrator voice | Audiobooks, storytelling |
| `Spanish_Narrator` | Narrator | Professional narrative voice | Documentaries, narration |
| `Spanish_WiseScholar` | Wise Scholar | Knowledgeable, wise scholar voice | Educational, historical |
| `Spanish_Kind-heartedGirl` | Kind-hearted Girl | Warm, compassionate girl voice | Children's content, warm |
| `Spanish_DeterminedManager` | Determined Manager | Ambitious, driven manager voice | Business, motivation |
| `Spanish_BossyLeader` | Bossy Leader | Commanding, authoritative leader voice | Leadership, drama |
| `Spanish_ReservedYoungMan` | Reserved Young Man | Quiet, introverted young man voice | Drama, realistic characters |
| `Spanish_ConfidentWoman` | Confident Woman | Self-assured, capable woman voice | Professional, empowerment |
| `Spanish_ThoughtfulMan` | ThoughtfulMan | Reflective, intelligent man voice | Educational, drama |
| `Spanish_Strong-WilledBoy` | Strong-willed Boy | Determined, persistent boy voice | Youth, motivation |
| `Spanish_SophisticatedLady` | SophisticatedLady | Elegant, refined woman voice | Formal, romance |
| `Spanish_RationalMan` | Rational Man | Logical, analytical man voice | Educational, business |
| `Spanish_AnimeCharacter` | Anime Character | Exaggerated anime-style voice | Animation, entertainment |
| `Spanish_Deep-tonedMan` | Deep-toned Man | Deep, resonant male voice | Attractive, commanding |
| `Spanish_Fussyhostess` | Fussy Hostess | Particular, demanding hostess voice | Comedy, drama |
| `Spanish_SincereTeen` | SincereTeen | Honest, genuine teenager voice | Youth, authentic |
| `Spanish_FrankLady` | Frank Lady | Direct, honest woman voice | Comedy, drama |
| `Spanish_Comedian` | Comedian | Humorous, entertaining voice | Comedy, entertainment |
| `Spanish_Debator` | Debator | Argumentative, persuasive voice | Debate, discussion |
| `Spanish_ToughBoss` | Tough Boss | Harsh, demanding boss voice | Business, drama |
| `Spanish_Wiselady` | Wise Lady | Experienced, wise woman voice | Guidance, advice |
| `Spanish_Steadymentor` | Steady Mentor | Reliable, supportive mentor voice | Educational, guidance |
| `Spanish_Jovialman` | Jovial Man | Cheerful, friendly man voice | Entertainment, casual |
| `Spanish_SantaClaus` | Santa Claus | Festive Santa voice | Holiday, children |
| `Spanish_Rudolph` | Rudolph | Reindeer voice | Holiday, children |
| `Spanish_Intonategirl` | Intonate Girl | Musical, melodic girl voice | Music, singing |
| `Spanish_Arnold` | Arnold | Robotic, mechanical voice | Sci-fi, action |
| `Spanish_Ghost` | Ghost | Spooky, ethereal voice | Horror, mystery |
| `Spanish_HumorousElder` | Humorous Elder | Funny, elderly person voice | Comedy, entertainment |
| `Spanish_EnergeticBoy` | Energetic Boy | Active, lively boy voice | Youth, sports |
| `Spanish_WhimsicalGirl` | Whimsical Girl | Playful, imaginative girl voice | Children's, fantasy |
| `Spanish_StrictBoss` | Strict Boss | Strict, demanding boss voice | Business, education |
| `Spanish_ReliableMan` | Reliable Man | Trustworthy, dependable man voice | Professional, support |
| `Spanish_SereneElder` | Serene Elder | Calm, peaceful elderly voice | Meditation, wisdom |
| `Spanish_AngryMan` | Angry Man | Frustrated, irritated male voice | Drama, comedy |
| `Spanish_AssertiveQueen` | Assertive Queen | Confident, commanding queen voice | Drama, fantasy |
| `Spanish_CaringGirlfriend` | Caring Girlfriend | Nurturing, loving girlfriend voice | Romance, relationship |
| `Spanish_PowerfulSoldier` | Powerful Soldier | Strong, brave soldier voice | Action, military |
| `Spanish_PassionateWarrior` | Passionate Warrior | Fierce, dedicated warrior voice | Action, fantasy |
| `Spanish_ChattyGirl` | Chatty Girl | Talkative, sociable girl voice | Comedy, social |
| `Spanish_RomanticHusband` | Romantic Husband | Loving, romantic husband voice | Romance, family |
| `Spanish_CompellingGirl` | CompellingGirl | Persuasive, magnetic girl voice | Marketing, entertainment |
| `Spanish_PowerfulVeteran` | Powerful Veteran | Experienced, strong veteran voice | Military, drama |
| `Spanish_SensibleManager` | Sensible Manager | Practical, reasonable manager voice | Business, guidance |
| `Spanish_ThoughtfulLady` | Thoughtful Lady | Considerate, kind lady voice | Supportive, advice |

### Portuguese Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Portuguese_SentimentalLady` | Sentimental Lady | Emotional, sensitive lady voice | Drama, romance |
| `Portuguese_BossyLeader` | Bossy Leader | Commanding, authoritative leader voice | Leadership, drama |
| `Portuguese_Wiselady` | Wise Lady | Experienced, wise woman voice | Guidance, advice |
| `Portuguese_Strong-WilledBoy` | Strong-willed Boy | Determined, persistent boy voice | Youth, motivation |
| `Portuguese_Deep-VoicedGentleman` | Deep-voiced Gentleman | Deep, rich male voice | Attractive, commanding |
| `Portuguese_UpsetGirl` | Upset Girl | Distressed, emotional girl voice | Drama, realistic |
| `Portuguese_PassionateWarrior` | Passionate Warrior | Fierce, dedicated warrior voice | Action, fantasy |
| `Portuguese_AnimeCharacter` | Anime Character | Exaggerated anime-style voice | Animation, entertainment |
| `Portuguese_ConfidentWoman` | Confident Woman | Self-assured, capable woman voice | Professional, empowerment |
| `Portuguese_AngryMan` | Angry Man | Frustrated, irritated male voice | Drama, comedy |
| `Portuguese_CaptivatingStoryteller` | Captivating Storyteller | Engaging, magnetic narrator voice | Audiobooks, storytelling |
| `Portuguese_Godfather` | Godfather | Authoritative, powerful father figure voice | Drama, powerful |
| `Portuguese_ReservedYoungMan` | Reserved Young Man | Quiet, introverted young man voice | Drama, realistic |
| `Portuguese_SmartYoungGirl` | Smart Young Girl | Intelligent, clever girl voice | Educational, youth |
| `Portuguese_Kind-heartedGirl` | Kind-hearted Girl | Warm, compassionate girl voice | Children's content, warm |
| `Portuguese_Pompouslady` | Pompous Lady | Self-important, arrogant lady voice | Comedy, drama |
| `Portuguese_Grinch` | Grinch | Whiny, mischievous voice | Comedy, entertainment |
| `Portuguese_Debator` | Debator | Argumentative, persuasive voice | Debate, discussion |
| `Portuguese_SweetGirl` | Sweet Girl | Sweet, adorable girl voice | Children's content, romance |
| `Portuguese_AttractiveGirl` | Attractive Girl | Charming, appealing girl voice | Entertainment, romance |
| `Portuguese_ThoughtfulMan` | Thoughtful Man | Reflective, intelligent man voice | Educational, drama |
| `Portuguese_PlayfulGirl` | Playful Girl | Playful, fun-loving girl voice | Comedy, children's content |
| `Portuguese_GorgeousLady` | Gorgeous Lady | Beautiful, stunning lady voice | Romance, entertainment |
| `Portuguese_LovelyLady` | Lovely Lady | Sweet, endearing lady voice | Warm, friendly |
| `Portuguese_SereneWoman` | Serene Woman | Calm, peaceful female voice | Relaxation, meditation |
| `Portuguese_SadTeen` | Sad Teen | Melancholic, teenage voice | Drama, emotional |
| `Portuguese_MaturePartner` | Mature Partner | Sophisticated, adult partner voice | Romance, drama |
| `Portuguese_Comedian` | Comedian | Humorous, entertaining voice | Comedy, entertainment |
| `Portuguese_NaughtySchoolgirl` | Naughty Schoolgirl | Mischievous, playful student voice | Comedy, school |
| `Portuguese_Narrator` | Narrator | Professional narrative voice | Documentaries, narration |
| `Portuguese_ToughBoss` | Tough Boss | Harsh, demanding boss voice | Business, drama |
| `Portuguese_Fussyhostess` | Fussy Hostess | Particular, demanding hostess voice | Comedy, drama |
| `Portuguese_Dramatist` | Dramatist | Theatrical, expressive voice | Drama, storytelling |
| `Portuguese_Steadymentor` | Steady Mentor | Reliable, supportive mentor voice | Educational, guidance |
| `Portuguese_Jovialman` | Jovial Man | Cheerful, friendly man voice | Entertainment, casual |
| `Portuguese_CharmingQueen` | Charming Queen | Elegant, captivating queen voice | Drama, fantasy |
| `Portuguese_SantaClaus` | Santa Claus | Festive Santa voice | Holiday, children |
| `Portuguese_Rudolph` | Rudolph | Reindeer voice | Holiday, children |
| `Portuguese_Arnold` | Arnold | Robotic, mechanical voice | Sci-fi, action |
| `Portuguese_CharmingSanta` | Charming Santa | Smooth, charismatic Santa voice | Holiday, entertainment |
| `Portuguese_CharmingLady` | Charming Lady | Elegant, sophisticated lady voice | Professional, romance |
| `Portuguese_Ghost` | Ghost | Spooky, ethereal voice | Horror, mystery |
| `Portuguese_HumorousElder` | Humorous Elder | Funny, elderly person voice | Comedy, entertainment |
| `Portuguese_CalmLeader` | Calm Leader | Composed, steady leader voice | Leadership, guidance |
| `Portuguese_GentleTeacher` | Gentle Teacher | Kind, patient teacher voice | Educational, supportive |
| `Portuguese_EnergeticBoy` | Energetic Boy | Active, lively boy voice | Youth, sports |
| `Portuguese_ReliableMan` | Reliable Man | Trustworthy, dependable man voice | Professional, support |
| `Portuguese_SereneElder` | Serene Elder | Calm, peaceful elderly voice | Meditation, wisdom |
| `Portuguese_GrimReaper` | Grim Reaper | Dark, ominous voice | Horror, fantasy |
| `Portuguese_AssertiveQueen` | Assertive Queen | Confident, commanding queen voice | Drama, fantasy |
| `Portuguese_WhimsicalGirl` | Whimsical Girl | Playful, imaginative girl voice | Children's, fantasy |
| `Portuguese_StressedLady` | Stressed Lady | Anxious, overwhelmed lady voice | Comedy, realistic |
| `Portuguese_FriendlyNeighbor` | Friendly Neighbor | Warm, helpful neighbor voice | Community, family |
| `Portuguese_CaringGirlfriend` | Caring Girlfriend | Nurturing, loving girlfriend voice | Romance, relationship |
| `Portuguese_PowerfulSoldier` | Powerful Soldier | Strong, brave soldier voice | Action, military |
| `Portuguese_FascinatingBoy` | Fascinating Boy | Charming, intriguing boy voice | Romance, youth |
| `Portuguese_RomanticHusband` | Romantic Husband | Loving, romantic husband voice | Romance, family |
| `Portuguese_StrictBoss` | Strict Boss | Strict, demanding boss voice | Business, education |
| `Portuguese_InspiringLady` | Inspiring Lady | Motivating, encouraging lady voice | Motivation, leadership |
| `Portuguese_PlayfulSpirit` | Playful Spirit | Cheerful, mischievous spirit voice | Fantasy, children's |
| `Portuguese_ElegantGirl` | Elegant Girl | Graceful, refined girl voice | Formal, romance |
| `Portuguese_CompellingGirl` | Compelling Girl | Persuasive, magnetic girl voice | Marketing, entertainment |
| `Portuguese_PowerfulVeteran` | Powerful Veteran | Experienced, strong veteran voice | Military, drama |
| `Portuguese_SensibleManager` | Sensible Manager | Practical, reasonable manager voice | Business, guidance |
| `Portuguese_ThoughtfulLady` | Thoughtful Lady | Considerate, kind lady voice | Supportive, advice |
| `Portuguese_TheatricalActor` | Theatrical Actor | Dramatic, expressive actor voice | Drama, entertainment |
| `Portuguese_FragileBoy` | Fragile Boy | Sensitive, vulnerable boy voice | Drama, emotional |
| `Portuguese_ChattyGirl` | Chatty Girl | Talkative, sociable girl voice | Comedy, social |
| `Portuguese_Conscientiousinstructor` | Conscientious Instructor | Careful, diligent instructor voice | Educational, training |
| `Portuguese_RationalMan` | Rational Man | Logical, analytical man voice | Educational, business |
| `Portuguese_WiseScholar` | Wise Scholar | Knowledgeable, wise scholar voice | Educational, historical |
| `Portuguese_FrankLady` | Frank Lady | Direct, honest woman voice | Comedy, drama |
| `Portuguese_DeterminedManager` | Determined Manager | Ambitious, driven manager voice | Business, motivation |

### French Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `French_Male_Speech_New` | Level-Headed Man | Calm, reasonable male voice | Professional, narration |
| `French_Female_News Anchor` | Patient Female Presenter | Clear, patient news presenter voice | News, broadcasts |
| `French_CasualMan` | Casual Man | Relaxed, informal male voice | Casual, entertainment |
| `French_MovieLeadFemale` | Movie Lead Female | Dramatic, expressive female voice | Drama, entertainment |
| `French_FemaleAnchor` | Female Anchor | Professional female anchor voice | News, broadcasts |

### Indonesian Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Indonesian_SweetGirl` | Sweet Girl | Sweet, adorable girl voice | Children's content, friendly |
| `Indonesian_ReservedYoungMan` | Reserved Young Man | Quiet, introverted young man voice | Drama, realistic |
| `Indonesian_CharmingGirl` | Charming Girl | Attractive, appealing girl voice | Entertainment, romance |
| `Indonesian_CalmWoman` | Calm Woman | Composed, peaceful female voice | Relaxation, meditation |
| `Indonesian_ConfidentWoman` | Confident Woman | Self-assured, capable woman voice | Professional, empowerment |
| `Indonesian_CaringMan` | Caring Man | Nurturing, supportive man voice | Supportive, family |
| `Indonesian_BossyLeader` | Bossy Leader | Commanding, authoritative leader voice | Leadership, drama |
| `Indonesian_DeterminedBoy` | Determined Boy | Ambitious, persistent boy voice | Youth, motivation |
| `Indonesian_GentleGirl` | Gentle Girl | Soft-spoken, kind girl voice | Calm, supportive |

### German Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `German_FriendlyMan` | Friendly Man | Warm, approachable male voice | Casual, friendly |
| `German_SweetLady` | Sweet Lady | Pleasant, kind lady voice | Warm, supportive |
| `German_PlayfulMan` | Playful Man | Fun-loving, humorous male voice | Comedy, entertainment |

### Russian Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Russian_HandsomeChildhoodFriend` | Handsome Childhood Friend | Charming childhood friend voice | Romance, nostalgia |
| `Russian_BrightHeroine` | Bright Queen | Lively, strong female lead voice | Drama, action |
| `Russian_AmbitiousWoman` | Ambitious Woman | Driven, determined woman voice | Professional, motivation |
| `Russian_ReliableMan` | Reliable Man | Trustworthy, dependable man voice | Professional, support |
| `Russian_CrazyQueen` | Crazy Girl | Wild, unpredictable female voice | Comedy, drama |
| `Russian_PessimisticGirl` | Pessimistic Girl | Gloomy, negative girl voice | Comedy, drama |
| `Russian_AttractiveGuy` | Attractive Guy | Charming, appealing male voice | Romance, entertainment |
| `Russian_Bad-temperedBoy` | Bad-tempered Boy | Irritable, grumpy boy voice | Comedy, drama |

### Italian Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Italian_BraveHeroine` | Brave Heroine | Courageous, heroic female voice | Action, fantasy |
| `Italian_Narrator` | Narrator | Professional narrative voice | Documentaries, storytelling |
| `Italian_WanderingSorcerer` | Wandering Sorcerer | Mysterious, traveling magician voice | Fantasy, adventure |
| `Italian_DiligentLeader` | Diligent Leader | Hardworking, dedicated leader voice | Leadership, business |

### Arabic Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Arabic_CalmWoman` | Calm Woman | Composed, peaceful female voice | Relaxation, meditation |
| `Arabic_FriendlyGuy` | Friendly Guy | Warm, approachable male voice | Casual, friendly |

### Turkish Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Turkish_CalmWoman` | Calm Woman | Composed, peaceful female voice | Relaxation, meditation |
| `Turkish_Trustworthyman` | Trustworthy Man | Reliable, sincere male voice | Professional, business |

### Ukrainian Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Ukrainian_CalmWoman` | Calm Woman | Composed, peaceful female voice | Relaxation, meditation |
| `Ukrainian_WiseScholar` | Wise Scholar | Knowledgeable, wise scholar voice | Educational, historical |

### Dutch Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Dutch_kindhearted_girl` | Kind-hearted girl | Warm, compassionate girl voice | Children's content, warm |
| `Dutch_bossy_leader` | Bossy leader | Commanding, authoritative leader voice | Leadership, drama |

### Vietnamese Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Vietnamese_kindhearted_girl` | Kind-hearted girl | Warm, compassionate girl voice | Children's content, warm |

### Thai Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Thai_male_1_sample8` | Serene Man | Calm, peaceful male voice | Relaxation, meditation |
| `Thai_male_2_sample2` | Friendly Man | Warm, approachable male voice | Casual, friendly |
| `Thai_female_1_sample1` | Confident Woman | Self-assured, capable woman voice | Professional, empowerment |
| `Thai_female_2_sample2` | Energetic Woman | Active, lively female voice | Motivation, energy |

### Polish Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Polish_male_1_sample4` | Male Narrator | Professional narrative voice | Documentaries, narration |
| `Polish_male_2_sample3` | Male Anchor | Professional male anchor voice | News, broadcasts |
| `Polish_female_1_sample1` | Calm Woman | Composed, peaceful female voice | Relaxation, meditation |
| `Polish_female_2_sample3` | Casual Woman | Relaxed, informal female voice | Casual, entertainment |

### Romanian Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `Romanian_male_1_sample2` | Reliable Man | Trustworthy, dependable man voice | Professional, support |
| `Romanian_male_2_sample1` | Energetic Youth | Active, lively young person voice | Youth, motivation |
| `Romanian_female_1_sample4` | Optimistic Youth | Positive, hopeful young person voice | Motivation, youth |
| `Romanian_female_2_sample1` | Gentle Woman | Soft-spoken, kind woman voice | Calm, supportive |

### Greek Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `greek_male_1a_v1` | Thoughtful Mentor | Reflective, wise mentor voice | Educational, guidance |
| `Greek_female_1_sample1` | Gentle Lady | Soft-spoken, kind lady voice | Calm, supportive |
| `Greek_female_2_sample3` | Girl Next Door | Friendly, approachable girl voice | Casual, friendly |

### Czech Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `czech_male_1_v1` | Assured Presenter | Confident, professional presenter voice | Presentations, broadcasts |
| `czech_female_5_v7` | Steadfast Narrator | Reliable, consistent narrator voice | Documentaries, storytelling |
| `czech_female_2_v2` | Elegant Lady | Graceful, refined lady voice | Formal, professional |

### Finnish Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `finnish_male_3_v1` | Upbeat Man | Cheerful, energetic male voice | Motivation, entertainment |
| `finnish_male_1_v2` | Friendly Boy | Warm, approachable boy voice | Children's content, friendly |
| `finnish_female_4_v1` | Assertive Woman | Confident, strong female voice | Professional, empowerment |

### Hindi Voices

| voice_id | Name | Description | Best For |
|----------|------|-------------|----------|
| `hindi_male_1_v2` | Trustworthy Advisor | Reliable, wise advisor voice | Guidance, advice |
| `hindi_female_2_v1` | Tranquil Woman | Calm, peaceful female voice | Relaxation, meditation |
| `hindi_female_1_v2` | News Anchor | Professional news anchor voice | News, broadcasts |

---

## Voice Parameters

### VoiceSetting Dataclass

```python
from scripts import VoiceSetting

voice = VoiceSetting(
    voice_id="male-qn-qingse",  # Required: Voice ID
    speed=1.0,                   # Optional: 0.5 (slower) to 2.0 (faster), default 1.0
    volume=1.0,                  # Optional: 0.1 (quieter) to 10.0 (louder), default 1.0
    pitch=0,                     # Optional: -12 (deeper) to 12 (higher), default 0
    emotion="calm",           # Optional: happy, sad, angry, fearful, disgusted, surprised, calm, fluent, whisper
)
```

### Parameter Guidelines

**Speed**
- 0.75: Slower, deliberate speech (news, tutorials)
- 1.0: Normal pace (most content)
- 1.25: Slightly faster (energetic content)
- 1.5+: Fast pace (time-sensitive content)

**Volume**
- 0.8-1.0: Normal listening levels
- 1.0-1.5: Louder for attention-grabbing content
- < 0.8: Softer, intimate feeling

**Pitch**
- -6 to -3: Deeper, more authoritative
- 0: Natural pitch
- +3 to +6: Higher, more energetic

**Emotion**
- `calm`: Calm, neutral tone
- `fluent`: Fluent, natural tone
- `whisper`: Whisper, soft, gentle tone
- `happy`: Cheerful, upbeat tone
- `sad`: Melancholic, somber tone
- `angry`: Frustrated, intense tone
- `fearful`: Anxious, nervous tone
- `disgusted`: Repulsed, revolted tone
- `surprised`: Astonished, amazed tone


## Custom Voices

### Voice Cloning

Create custom voices from audio samples for unique brand voices.

**Requirements:**
- Source audio: 10 seconds to 5 minutes
- Format: mp3, wav, m4a
- Size: Max 20MB
- Quality: Clear, no background noise, single speaker

**Best Practices:**
- Use 30-60 seconds of clean speech
- Include varied intonation and emotion
- Record in quiet environment
- Consistent volume throughout

### Voice Design

Generate new voices through text descriptions for creative projects.

**When to Use:**
- No existing voice matches your needs
- Need unique character voices
- Prototype before full voice cloning

**Prompt Guidelines:**
- Include: gender, age, vocal characteristics, emotional tone, use case
- Be specific about pacing, tone, and intended audience
- Example: "A warm, grandmotherly voice with gentle pacing, perfect for bedtime stories"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "blue-coconut",
  "slug": "mm-easy-voice",
  "displayName": "mmEasyVoice",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772026916660,
    "commit": "https://github.com/openclaw/skills/commit/bb56f450c0bb95f1f0bab1982512546f0a864d84"
  },
  "history": []
}
```

### check_environment.py

```python
#!/usr/bin/env python3
"""
Simple environment check for mmEasyVoice.

Usage:
    python check_environment.py
"""

import sys
import os
import subprocess


def check_python():
    """Check Python version (3.8+)"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"[OK] Python {version.major}.{version.minor}.{version.micro}")
        return True
    print(f"[FAIL] Python {version.major}.{version.minor} (need 3.8+)")
    return False


def check_package(name):
    """Check if Python package is installed"""
    try:
        __import__(name)
        print(f"[OK] {name}")
        return True
    except ImportError:
        print(f"[FAIL] {name} not installed (pip install {name})")
        return False


def check_ffmpeg():
    """Check if FFmpeg is installed"""
    try:
        result = subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print(f"[OK] FFmpeg installed")
            return True
    except:
        pass
    print("[FAIL] FFmpeg not installed")
    return False


def check_api_key():
    """Check if MINIMAX_VOICE_API_KEY is set and valid"""
    api_key = os.getenv("MINIMAX_VOICE_API_KEY")
    if not api_key:
        print("[FAIL] MINIMAX_VOICE_API_KEY not set")
        print("  export MINIMAX_VOICE_API_KEY='your-key'")
        return False

    if not api_key.startswith("sk-api"):
        print(f"[FAIL] Invalid API key format (must start with 'sk-api'). The key start with 'sk-cp'(coding plan key) has no access to the voice model.")
        return False

    print(f"[OK] MINIMAX_VOICE_API_KEY set ({len(api_key)} chars)")
    return True


def main():
    """Run all checks"""
    print("mmEasyVoice Environment Check\n" + "=" * 40)

    checks = [
        ("Python", check_python()),
        ("requests", check_package("requests")),
        ("FFmpeg", check_ffmpeg()),
        ("API Key", check_api_key()),
    ]

    print("\n" + "=" * 40)
    passed = sum(1 for _, result in checks if result)
    total = len(checks)

    if passed == total:
        print(f"✓ All {total} checks passed!")
        return 0
    else:
        print(f"✗ {total - passed} check(s) failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### mmvoice.py

```python
#!/usr/bin/env python3
"""
MiniMax Voice Maker - Command Line Interface

A unified CLI tool for all MiniMax Voice Maker operations.
Supports TTS, segment-based TTS, voice cloning, voice design, and audio processing.

Usage:
    # Basic TTS
    python mmvoice.py tts "Hello world" -o hello.mp3
    
    # Segment-based TTS workflow (multi-voice, multi-emotion)
    python mmvoice.py validate segments.json              # Validate segments file
    python mmvoice.py generate segments.json              # Generate audio from segments
    
    # Voice clone
    python mmvoice.py clone my_voice.mp3 --voice-id my-custom-voice
    
    # Voice design
    python mmvoice.py design "A gentle female voice" --voice-id designed-voice-1
    
    # List voices
    python mmvoice.py list-voices
    
    # Environment check
    python mmvoice.py check-env
"""

import sys
import os
import argparse
from pathlib import Path
from typing import Optional, List


# Add scripts to path
SCRIPT_DIR = Path(__file__).parent / "scripts"
sys.path.insert(0, str(SCRIPT_DIR))


def cmd_tts(args):
    """Basic TTS command"""
    from scripts import quick_tts
    
    print(f"Synthesizing: {args.text[:50]}...")
    
    try:
        audio = quick_tts(
            text=args.text,
            voice_id=args.voice_id,
            output_path=args.output,
        )
        
        if args.output:
            print(f"✓ Audio saved to: {args.output}")
        else:
            print(f"✓ Generated {len(audio)} bytes")
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return 1
    
    return 0


def cmd_validate(args):
    """Validate segments.json file"""
    from scripts import validate_segments_file, VALID_EMOTIONS
    
    if not os.path.exists(args.segments_file):
        print(f"✗ Error: File not found: {args.segments_file}")
        return 1
    
    print(f"Validating: {args.segments_file}")
    print(f"Model: {args.model}")
    print(f"Valid emotions: {', '.join(VALID_EMOTIONS)}")
    if args.validate_voices:
        print("Voice validation: enabled (checking against available voices)")
    else:
        print("Voice validation: disabled (use --validate-voices to enable)")
    print()
    
    try:
        result = validate_segments_file(
            args.segments_file, 
            strict=args.strict, 
            model=args.model,
            validate_voice=args.validate_voices
        )
        
        if result.errors:
            print("=== Errors ===")
            for err in result.errors:
                print(f"  ✗ {err}")
            print()
        
        if result.warnings:
            print("=== Warnings ===")
            for warn in result.warnings:
                print(f"  ⚠ {warn}")
            print()
        
        if result.valid:
            print(f"✓ Validation passed: {len(result.segments)} segments")
            
            # Show segment summary if verbose
            if args.verbose:
                print("\n=== Segment Summary ===")
                for i, seg in enumerate(result.segments):
                    text = seg["text"][:40] + "..." if len(seg["text"]) > 40 else seg["text"]
                    emotion = seg.get("emotion", "")
                    # Show "AUTO" for empty emotion (speech-2.8), otherwise show emotion
                    emotion_label = "AUTO" if not emotion else emotion.upper()
                    voice = seg.get("voice_id", "?")
                    print(f"  {i}: [{emotion_label:10}] voice={voice[:20]:20} \"{text}\"")
            return 0
        else:
            print(f"✗ Validation failed")
            return 1
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return 1


def cmd_generate(args):
    """Generate audio from segments.json"""
    from scripts import process_segments_to_audio, validate_segments_file
    
    if not os.path.exists(args.segments_file):
        print(f"✗ Error: Segments file not found: {args.segments_file}")
        return 1
    
    # Validate first
    print("Validating segments file...")
    result = validate_segments_file(args.segments_file, strict=False, model=args.model)
    if not result.valid:
        print("✗ Validation failed:")
        for err in result.errors:
            print(f"  - {err}")
        return 1
    print(f"✓ Found {len(result.segments)} valid segments\n")
    
    # Determine output path and temp directory
    # Default: ./audio/output.mp3 with temp files in ./audio/tmp/
    audio_dir = os.path.join(os.getcwd(), "audio")
    temp_dir = args.temp_dir
    output_path = args.output
    
    if not output_path:
        # Default output to ./audio/output.mp3
        os.makedirs(audio_dir, exist_ok=True)
        output_path = os.path.join(audio_dir, "output.mp3")
        print(f"Output path: {output_path}")
    
    if not temp_dir:
        # Default temp to ./audio/tmp/
        temp_dir = os.path.join(audio_dir, "tmp")
        os.makedirs(temp_dir, exist_ok=True)
        print(f"Temp directory: {temp_dir}")
    
    try:
        result = process_segments_to_audio(
            segments_file=args.segments_file,
            output_path=output_path,
            output_dir=temp_dir,
            model=args.model,
            crossfade_ms=args.crossfade,
            normalize=not args.no_normalize,
            keep_temp_files=True,  # Always keep temp initially
            stop_on_error=not args.continue_on_error,
        )
        
        if result["success"]:
            print(f"\n✓ Audio saved to: {result['output_path']}")
            gen_result = result["segments_result"]
            print(f"  Generated: {gen_result['succeeded']}/{gen_result['total']} segments")
            
            # Show temp files location
            if os.path.exists(temp_dir) and os.listdir(temp_dir):
                print(f"\n  Intermediate files in: {temp_dir}")
                print(f"  After confirming audio quality, delete with: rm -rf {temp_dir}")
            
            return 0
        else:
            print(f"\n✗ Error: {result['error']}")
            return 1
            
    except ValueError as e:
        print(f"✗ Validation error: {e}")
        return 1
    except Exception as e:
        print(f"✗ Error: {e}")
        return 1


def cmd_clone(args):
    """Voice cloning command"""
    from scripts import quick_clone_voice, quick_tts
    
    if not os.path.exists(args.audio_file):
        print(f"✗ Error: Audio file not found: {args.audio_file}")
        return 1
    
    print(f"Cloning voice from: {args.audio_file}")
    print(f"Voice ID: {args.voice_id}")
    
    try:
        quick_clone_voice(
            audio_path=args.audio_file,
            voice_id=args.voice_id,
        )
        
        print(f"✓ Voice cloned successfully: {args.voice_id}")
        
        # Generate preview if requested
        if args.preview_text:
            print(f"\nGenerating preview...")
            preview_path = args.preview_output or f"{args.voice_id}_preview.mp3"
            quick_tts(
                text=args.preview_text,
                voice_id=args.voice_id,
                output_path=preview_path,
            )
            print(f"✓ Preview saved to: {preview_path}")
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return 1
    
    return 0


def cmd_design(args):
    """Voice design command"""
    from scripts import design_voice, quick_tts, save_audio_from_hex
    
    print(f"Designing voice from description:")
    print(f"  \"{args.description}\"")
    print(f"Voice ID: {args.voice_id}")
    
    try:
        result = design_voice(
            prompt=args.description,
            preview_text=args.preview_text or "This is a preview of the designed voice.",
        )
        
        # Use custom voice_id if different from returned one
        actual_voice_id = args.voice_id or result.get('voice_id')
        print(f"✓ Voice designed: {actual_voice_id}")
        
        # Save preview
        if result.get('trial_audio'):
            preview_path = args.preview_output or f"{actual_voice_id}_preview.mp3"
            save_audio_from_hex(result['trial_audio'], preview_path)
            print(f"✓ Preview saved to: {preview_path}")
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return 1
    
    return 0


def cmd_list_voices(args):
    """List available voices"""
    from scripts import get_system_voices, get_all_custom_voices
    
    print("=== System Voices ===")
    system_voices = get_system_voices()
    if system_voices:
        for voice in system_voices[:10]:  # Show first 10
            voice_id = voice.get('voice_id', 'N/A')
            name = voice.get('name', 'N/A')
            print(f"  {voice_id}: {name}")
        if len(system_voices) > 10:
            print(f"  ... and {len(system_voices) - 10} more")
    else:
        print("  (None found)")
    
    print("\n=== Custom Voices ===")
    custom = get_all_custom_voices()
    
    cloned = custom.get('cloned', [])
    designed = custom.get('designed', [])
    
    if cloned:
        print(f"Cloned ({len(cloned)}):")
        for voice in cloned:
            print(f"  {voice.get('voice_id', 'N/A')}")
    
    if designed:
        print(f"Designed ({len(designed)}):")
        for voice in designed:
            print(f"  {voice.get('voice_id', 'N/A')}")
    
    if not cloned and not designed:
        print("  (None found)")
    
    return 0


def cmd_merge(args):
    """Merge audio files"""
    from scripts import merge_audio_files
    
    print(f"Merging {len(args.input_files)} files...")
    
    for f in args.input_files:
        if not os.path.exists(f):
            print(f"✗ Error: File not found: {f}")
            return 1
    
    try:
        merge_audio_files(
            input_files=args.input_files,
            output_path=args.output,
            format=args.format,
            crossfade_ms=args.crossfade,
            normalize=args.normalize,
        )
        
        print(f"✓ Merged audio saved to: {args.output}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return 1
    
    return 0


def cmd_convert(args):
    """Convert audio format"""
    from scripts import convert_audio
    
    if not os.path.exists(args.input_file):
        print(f"✗ Error: File not found: {args.input_file}")
        return 1
    
    print(f"Converting {args.input_file} to {args.format}...")
    
    try:
        convert_audio(
            input_path=args.input_file,
            output_path=args.output,
            target_format=args.format,
            sample_rate=args.sample_rate,
            bitrate=args.bitrate,
            channels=args.channels,
        )
        
        print(f"✓ Converted audio saved to: {args.output}")
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return 1
    
    return 0


def cmd_check_env(args):
    """Run environment check"""
    import subprocess
    
    check_script = Path(__file__).parent / "check_environment.py"
    
    if not check_script.exists():
        print("✗ check_environment.py not found")
        return 1
    
    # Run check script
    result = subprocess.run([sys.executable, str(check_script)] + sys.argv[2:])
    return result.returncode


def create_parser():
    """Create argument parser"""
    parser = argparse.ArgumentParser(
        description="MiniMax Voice Maker CLI - Unified command-line interface",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic TTS
  %(prog)s tts "Hello world" -o hello.mp3
  %(prog)s tts "你好世界" -v female-shaonv -o hello_cn.mp3
  
  # Segment-based TTS workflow (multi-voice, multi-emotion)
  %(prog)s validate segments.json                    # Validate segments file
  %(prog)s validate segments.json --verbose          # Show segment details
  %(prog)s generate segments.json -o output.mp3     # Generate and merge audio
  %(prog)s generate segments.json --crossfade 200   # With crossfade
  
  # Voice cloning
  %(prog)s clone my_voice.mp3 --voice-id my-custom-voice
  
  # Voice design
  %(prog)s design "A warm female voice for storytelling" --voice-id narrator-1
  
  # List voices
  %(prog)s list-voices
  
  # Audio processing
  %(prog)s merge part1.mp3 part2.mp3 part3.mp3 -o complete.mp3
  %(prog)s convert input.wav -o output.mp3 --format mp3 --bitrate 192k
  
  # Environment check
  %(prog)s check-env
  %(prog)s check-env --test-api
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # TTS command
    tts_parser = subparsers.add_parser('tts', help='Basic text-to-speech')
    tts_parser.add_argument('text', help='Text to synthesize')
    tts_parser.add_argument('-v', '--voice-id', default='male-qn-qingse', help='Voice ID (default: male-qn-qingse)')
    tts_parser.add_argument('-o', '--output', help='Output file path (e.g., output.mp3)')
    tts_parser.set_defaults(func=cmd_tts)
    
    # Validate segments file command
    validate_parser = subparsers.add_parser('validate', help='Validate segments.json file')
    validate_parser.add_argument('segments_file', help='Path to segments.json file')
    validate_parser.add_argument('--model', default='speech-2.8-hd', help='TTS model for context-specific validation (default: speech-2.8-hd)')
    validate_parser.add_argument('--strict', action='store_true', help='Treat warnings as errors')
    validate_parser.add_argument('-v', '--verbose', action='store_true', help='Show segment details')
    validate_parser.add_argument('--validate-voices', action='store_true', help='Validate voice_id against available voices (may be slow)')
    validate_parser.set_defaults(func=cmd_validate)
    
    # Generate from segments command
    generate_parser = subparsers.add_parser('generate', help='Generate audio from segments.json')
    generate_parser.add_argument('segments_file', help='Path to segments.json file')
    generate_parser.add_argument('-o', '--output', help='Output audio file path (default: ./audio/output.mp3)')
    generate_parser.add_argument('--model', default='speech-2.8-hd', help='TTS model (default: speech-2.8-hd, supports automatic emotion matching)')
    generate_parser.add_argument('--crossfade', type=int, default=0, help='Crossfade between segments in ms (default: 0)')
    generate_parser.add_argument('--no-normalize', action='store_true', help='Disable audio normalization')
    generate_parser.add_argument('--temp-dir', help='Directory for intermediate files (default: ./audio/tmp/)')
    generate_parser.add_argument('--keep-temp', action='store_true', help='Keep intermediate files (always kept by default; delete manually after confirming audio)')
    generate_parser.add_argument('--continue-on-error', action='store_true', help='Continue if a segment fails')
    generate_parser.set_defaults(func=cmd_generate)
    
    # Clone command
    clone_parser = subparsers.add_parser('clone', help='Clone voice from audio sample')
    clone_parser.add_argument('audio_file', help='Audio file to clone from (10s-5min, mp3/wav/m4a)')
    clone_parser.add_argument('--voice-id', required=True, help='Custom voice ID for cloned voice')
    clone_parser.add_argument('--preview', dest='preview_text', help='Generate preview with this text')
    clone_parser.add_argument('--preview-output', help='Preview output path')
    clone_parser.set_defaults(func=cmd_clone)
    
    # Design command
    design_parser = subparsers.add_parser('design', help='Design voice from description')
    design_parser.add_argument('description', help='Voice description prompt')
    design_parser.add_argument('--voice-id', help='Custom voice ID (optional)')
    design_parser.add_argument('--preview', dest='preview_text', help='Preview text')
    design_parser.add_argument('--preview-output', help='Preview output path')
    design_parser.set_defaults(func=cmd_design)
    
    # List voices command
    list_parser = subparsers.add_parser('list-voices', help='List available voices')
    list_parser.set_defaults(func=cmd_list_voices)
    
    # Merge command
    merge_parser = subparsers.add_parser('merge', help='Merge multiple audio files')
    merge_parser.add_argument('input_files', nargs='+', help='Input audio files')
    merge_parser.add_argument('-o', '--output', required=True, help='Output file path')
    merge_parser.add_argument('--format', default='mp3', help='Output format (default: mp3)')
    merge_parser.add_argument('--crossfade', type=int, default=300, help='Crossfade duration in ms (default: 300)')
    merge_parser.add_argument('--no-normalize', dest='normalize', action='store_false', help='Disable normalization')
    merge_parser.set_defaults(func=cmd_merge)
    
    # Convert command
    convert_parser = subparsers.add_parser('convert', help='Convert audio format')
    convert_parser.add_argument('input_file', help='Input audio file')
    convert_parser.add_argument('-o', '--output', required=True, help='Output file path')
    convert_parser.add_argument('--format', default='mp3', help='Target format (default: mp3)')
    convert_parser.add_argument('--sample-rate', type=int, help='Sample rate (e.g., 32000)')
    convert_parser.add_argument('--bitrate', help='Bitrate (e.g., 192k)')
    convert_parser.add_argument('--channels', type=int, help='Number of channels (1=mono, 2=stereo)')
    convert_parser.set_defaults(func=cmd_convert)
    
    # Check environment command
    check_parser = subparsers.add_parser('check-env', help='Check environment setup')
    check_parser.add_argument('--test-api', action='store_true', help='Test API connectivity')
    check_parser.set_defaults(func=cmd_check_env)
    
    return parser


def main():
    """Main entry point"""
    parser = create_parser()
    
    # Show help if no command provided
    if len(sys.argv) == 1:
        parser.print_help()
        return 0
    
    args = parser.parse_args()
    
    # Execute command
    if hasattr(args, 'func'):
        return args.func(args)
    else:
        parser.print_help()
        return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
```

### requirements.txt

```text
# MiniMax Voice Maker Skill Dependencies
requests>=2.28.0
websockets>=10.0
ffmpeg-python>=0.2.0
```

### scripts/__init__.py

```python
"""
MiniMax Voice API SDK
=====================

A complete Python SDK for MiniMax Voice API, supporting text-to-speech synthesis,
voice cloning, voice design, and voice management.

Modules:
--------
- sync_tts: Synchronous TTS (HTTP/WebSocket)
- async_tts: Asynchronous TTS (long text)
- voice_clone: Voice cloning
- voice_design: Voice design
- voice_management: Voice management

Prerequisites:
--------------
Set environment variable MINIMAX_VOICE_API_KEY

Quick Start:
------------
>>> from scripts import quick_tts
>>> audio = quick_tts("Hello world", output_path="hello.mp3")

>>> from scripts import VoiceSetting, synthesize_speech_http
>>> voice = VoiceSetting(voice_id="male-qn-qingse", speed=1.0)
>>> result = synthesize_speech_http(text="Test text", voice_setting=voice)
"""

# Common utilities and configuration
from .utils import (
    MINIMAX_VOICE_API_KEY,
    MINIMAX_API_BASE,
    AVAILABLE_MODELS,
    AUDIO_FORMATS,
    SUPPORTED_LANGUAGES,
    SYSTEM_VOICES,
    VoiceSetting,
    AudioSetting,
    get_headers,
    make_request,
    parse_response,
    save_audio_from_hex,
    download_audio_from_url,
    validate_voice_id,
    format_pause_marker,
)

# Audio Processing (FFmpeg-based)
from .audio_processing import (
    SUPPORTED_FORMATS,
    AudioInfo,
    check_ffmpeg_installed,
    get_ffmpeg_path,
    probe_audio_file,
    convert_audio,
    convert_audio_simple,
    merge_audio_files,
    concatenate_audio_files,
    normalize_audio,
    adjust_volume,
    trim_audio,
    remove_silence,
    apply_effects,
    optimize_for_speech,
    create_audio_from_segments,
)

# Synchronous TTS
from .sync_tts import (
    synthesize_speech_http,
    synthesize_speech_http_stream,
    WebSocketTTSConfig,
    WebSocketTTSClient,
    synthesize_speech_websocket,
    quick_tts,
)

# Asynchronous TTS
from .async_tts import (
    AsyncTaskStatus,
    create_async_tts_task,
    upload_text_file,
    query_async_tts_task,
    get_task_status,
    wait_for_task,
    async_tts_full_flow,
    async_tts_from_file,
)

# Voice Cloning
from .voice_clone import (
    ClonePrompt,
    upload_clone_audio,
    upload_prompt_audio,
    clone_voice,
    quick_clone_voice,
    clone_voice_with_prompt,
)

# Voice Design
from .voice_design import (
    design_voice,
    quick_design_voice,
    VOICE_PROMPT_TEMPLATES,
    design_voice_from_template,
    list_voice_templates,
)

# Voice Management
from .voice_management import (
    VoiceType,
    get_voices,
    get_system_voices,
    get_cloned_voices,
    get_designed_voices,
    get_all_custom_voices,
    delete_voice,
    delete_cloned_voice,
    delete_designed_voice,
    list_all_voices,
    voice_exists,
    get_voice_info,
    cleanup_unused_voices,
)

# Segment-based TTS (multi-voice, multi-emotion workflow)
from .segment_tts import (
    VALID_EMOTIONS,
    SegmentInfo,
    ValidationResult,
    validate_segments_file,
    load_segments,
    generate_segment_audio,
    generate_from_segments,
    merge_segment_audio,
    process_segments_to_audio,
    clear_voice_cache,
)

__all__ = [
    # Configuration and utilities
    "MINIMAX_VOICE_API_KEY",
    "MINIMAX_API_BASE",
    "AVAILABLE_MODELS",
    "AUDIO_FORMATS",
    "SUPPORTED_LANGUAGES",
    "SYSTEM_VOICES",
    "VoiceSetting",
    "AudioSetting",
    "get_headers",
    "make_request",
    "parse_response",
    "save_audio_from_hex",
    "download_audio_from_url",
    "validate_voice_id",
    "format_pause_marker",

    # Audio Processing (FFmpeg-based)
    "SUPPORTED_FORMATS",
    "AudioInfo",
    "check_ffmpeg_installed",
    "get_ffmpeg_path",
    "probe_audio_file",
    "convert_audio",
    "convert_audio_simple",
    "merge_audio_files",
    "concatenate_audio_files",
    "normalize_audio",
    "adjust_volume",
    "trim_audio",
    "remove_silence",
    "apply_effects",
    "optimize_for_speech",
    "create_audio_from_segments",

    # Synchronous TTS
    "synthesize_speech_http",
    "synthesize_speech_http_stream",
    "WebSocketTTSConfig",
    "WebSocketTTSClient",
    "synthesize_speech_websocket",
    "quick_tts",

    # Asynchronous TTS
    "AsyncTaskStatus",
    "create_async_tts_task",
    "upload_text_file",
    "query_async_tts_task",
    "get_task_status",
    "wait_for_task",
    "async_tts_full_flow",
    "async_tts_from_file",

    # Voice Cloning
    "ClonePrompt",
    "upload_clone_audio",
    "upload_prompt_audio",
    "clone_voice",
    "quick_clone_voice",
    "clone_voice_with_prompt",

    # Voice Design
    "design_voice",
    "quick_design_voice",
    "VOICE_PROMPT_TEMPLATES",
    "design_voice_from_template",
    "list_voice_templates",

    # Voice Management
    "VoiceType",
    "get_voices",
    "get_system_voices",
    "get_cloned_voices",
    "get_designed_voices",
    "get_all_custom_voices",
    "delete_voice",
    "delete_cloned_voice",
    "delete_designed_voice",
    "list_all_voices",
    "voice_exists",
    "get_voice_info",
    "cleanup_unused_voices",
    
    # Segment-based TTS
    "VALID_EMOTIONS",
    "SegmentInfo",
    "ValidationResult",
    "validate_segments_file",
    "load_segments",
    "generate_segment_audio",
    "generate_from_segments",
    "merge_segment_audio",
    "process_segments_to_audio",
    "clear_voice_cache",
]

__version__ = "1.0.0"
```

### scripts/async_tts.py

```python
"""
MiniMax Voice API - Asynchronous Text-to-Speech Module
Supports long text synthesis, suitable for audiobooks, long articles, etc.

Documentation:
- Create Task: https://platform.minimaxi.com/docs/api-reference/speech-t2a-async-create
- Query Task: https://platform.minimaxi.com/docs/api-reference/speech-t2a-async-query
"""

import time
from typing import Optional, Dict, Any, List, Union
from enum import Enum

from utils import (
    VoiceSetting,
    AudioSetting,
    make_request,
    parse_response,
    download_audio_from_url,
)


class AsyncTaskStatus(Enum):
    """Async task status"""
    PROCESSING = "processing"  # Processing
    SUCCESS = "success"        # Success
    FAILED = "failed"          # Failed
    EXPIRED = "expired"        # Expired


# ============================================================================
# Async Task Creation
# ============================================================================

def create_async_tts_task(
    model: str = "speech-2.6-hd",
    text: Optional[str] = None,
    text_file_id: Optional[str] = None,
    voice_setting: Optional[VoiceSetting] = None,
    audio_setting: Optional[AudioSetting] = None,
    pronunciation_dict: Optional[Dict[str, List[str]]] = None,
    timber_weights: Optional[List[Dict[str, Any]]] = None,
    language_boost: Optional[str] = None,
    voice_modify: Optional[Dict[str, Any]] = None,
    subtitle_enable: bool = False,
    aigc_watermark: bool = False,
    timeout: int = 60,
) -> Dict[str, Any]:
    """
    Create async text-to-speech task
    
    Suitable for long text synthesis, supports up to 1 million characters.
    After creating the task, use query_async_tts_task to check status and get results.
    
    Args:
        model: Model version (speech-2.6-hd, speech-2.6-turbo, etc.)
        text: Text to synthesize, mutually exclusive with text_file_id, max 1M characters
        text_file_id: Uploaded text file ID, mutually exclusive with text
        voice_setting: Voice settings
        audio_setting: Audio settings
        pronunciation_dict: Pronunciation dictionary
        timber_weights: Mixed voice weights
        language_boost: Language boost
        voice_modify: Voice effect settings
        subtitle_enable: Whether to enable subtitles
        aigc_watermark: Whether to add audio rhythm identifier
        timeout: Request timeout in seconds
    
    Returns:
        API response containing:
        - task_id: Task ID for status query
        - file_id: Result file ID (available after task completion)
        - extra_info: Additional information
        - trace_id: Session ID
    
    Raises:
        ValueError: Neither text nor text_file_id provided, or both provided
    
    Example:
        >>> result = create_async_tts_task(
        ...     model="speech-2.6-hd",
        ...     text="This is a very long text..." * 1000,
        ...     voice_setting=VoiceSetting(voice_id="male-qn-qingse"),
        ... )
        >>> task_id = result.get("task_id")
        >>> print(f"Task created, ID: {task_id}")
    """
    # Parameter validation
    if not text and not text_file_id:
        raise ValueError("Must provide either text or text_file_id")
    
    if text and text_file_id:
        raise ValueError("Can only provide one of text or text_file_id")
    
    if not voice_setting:
        voice_setting = VoiceSetting(voice_id="male-qn-qingse")
    
    if not audio_setting:
        audio_setting = AudioSetting()
    
    payload = {
        "model": model,
        "voice_setting": voice_setting.to_dict(),
        "audio_setting": audio_setting.to_dict(),
        "subtitle_enable": subtitle_enable,
        "aigc_watermark": aigc_watermark,
    }
    
    if text:
        payload["text"] = text
    else:
        payload["text_file_id"] = text_file_id
    
    if pronunciation_dict:
        payload["pronunciation_dict"] = pronunciation_dict
    
    if timber_weights:
        payload["timber_weights"] = timber_weights
    
    if language_boost:
        payload["language_boost"] = language_boost
    
    if voice_modify:
        payload["voice_modify"] = voice_modify
    
    response = make_request(
        method="POST",
        endpoint="t2a_async_v2",
        data=payload,
        timeout=timeout,
    )
    
    return parse_response(response)


def upload_text_file(
    file_path: str,
    purpose: str = "t2a_async",
    timeout: int = 60,
) -> str:
    """
    Upload text file for async text-to-speech
    
    Args:
        file_path: Text file path, supports .txt or .zip format
        purpose: File purpose, fixed as "t2a_async"
        timeout: Upload timeout in seconds
    
    Returns:
        file_id: File ID, can be used to create async task
    
    Example:
        >>> file_id = upload_text_file("long_novel.txt")
        >>> result = create_async_tts_task(
        ...     text_file_id=file_id,
        ...     voice_setting=VoiceSetting(voice_id="audiobook_male_1"),
        ... )
    """
    with open(file_path, "rb") as f:
        files = {"file": f}
        data = {"purpose": purpose}
        
        response = make_request(
            method="POST",
            endpoint="files/upload",
            data=data,
            files=files,
            timeout=timeout,
        )
    
    result = parse_response(response)
    return result.get("file", {}).get("file_id")


# ============================================================================
# Async Task Query
# ============================================================================

def query_async_tts_task(task_id: str, timeout: int = 30) -> Dict[str, Any]:
    """
    Query async text-to-speech task status
    
    Args:
        task_id: Task ID
        timeout: Request timeout in seconds
    
    Returns:
        API response containing:
        - status: Task status (processing, success, failed, expired)
        - file_id: Audio file ID (when successful)
        - file: File information including download URL (when successful)
        - extra_info: Additional information
        - trace_id: Session ID
    
    Example:
        >>> result = query_async_tts_task(task_id)
        >>> if result.get("status") == "success":
        ...     audio_url = result.get("file", {}).get("download_url")
        ...     print(f"Download URL: {audio_url}")
    """
    response = make_request(
        method="GET",
        endpoint="query/t2a_async_query_v2",
        params={"task_id": task_id},
        timeout=timeout,
    )
    
    return parse_response(response)


def get_task_status(task_id: str) -> AsyncTaskStatus:
    """
    Get task status enum value
    
    Args:
        task_id: Task ID
    
    Returns:
        AsyncTaskStatus enum value
    """
    result = query_async_tts_task(task_id)
    status_str = result.get("status", "processing")
    return AsyncTaskStatus(status_str)


# ============================================================================
# Convenience Functions
# ============================================================================

def wait_for_task(
    task_id: str,
    polling_interval: float = 5.0,
    max_wait_time: float = 3600,
    on_status_change: Optional[callable] = None,
) -> Dict[str, Any]:
    """
    Wait for async task to complete
    
    Args:
        task_id: Task ID
        polling_interval: Polling interval in seconds
        max_wait_time: Maximum wait time in seconds, default 1 hour
        on_status_change: Status change callback function
    
    Returns:
        Final task query result
    
    Raises:
        TimeoutError: Exceeded maximum wait time
        RuntimeError: Task failed
    
    Example:
        >>> result = wait_for_task(task_id, polling_interval=10)
        >>> audio_url = result.get("file", {}).get("download_url")
    """
    start_time = time.time()
    last_status = None
    
    while True:
        elapsed = time.time() - start_time
        if elapsed > max_wait_time:
            raise TimeoutError(f"Task wait timeout, waited {elapsed:.1f} seconds")
        
        result = query_async_tts_task(task_id)
        current_status = result.get("status")
        
        if current_status != last_status:
            last_status = current_status
            if on_status_change:
                on_status_change(current_status, result)
        
        if current_status == AsyncTaskStatus.SUCCESS.value:
            return result
        
        if current_status == AsyncTaskStatus.FAILED.value:
            error_msg = result.get("base_resp", {}).get("status_msg", "Unknown error")
            raise RuntimeError(f"Task failed: {error_msg}")
        
        if current_status == AsyncTaskStatus.EXPIRED.value:
            raise RuntimeError("Task expired")
        
        time.sleep(polling_interval)


def async_tts_full_flow(
    text: str,
    model: str = "speech-2.6-hd",
    voice_setting: Optional[VoiceSetting] = None,
    audio_setting: Optional[AudioSetting] = None,
    output_path: Optional[str] = None,
    polling_interval: float = 5.0,
    max_wait_time: float = 3600,
    **kwargs
) -> Dict[str, Any]:
    """
    Complete async TTS flow (create task -> wait for completion -> download result)
    
    Args:
        text: Text to synthesize
        model: Model version
        voice_setting: Voice settings
        audio_setting: Audio settings
        output_path: Optional output file path, automatically downloads audio
        polling_interval: Polling interval in seconds
        max_wait_time: Maximum wait time in seconds
        **kwargs: Other parameters passed to create_async_tts_task
    
    Returns:
        Dictionary containing task result and download path:
        - task_id: Task ID
        - status: Final status
        - audio_url: Audio download URL (valid for ~9 hours)
        - output_path: Local save path (if output_path was specified)
    
    Example:
        >>> result = async_tts_full_flow(
        ...     text="This is a very long novel..." * 1000,
        ...     voice_setting=VoiceSetting(voice_id="audiobook_male_1"),
        ...     output_path="novel_audio.mp3",
        ... )
        >>> print(f"Audio saved to: {result['output_path']}")
    """
    # Create task
    create_result = create_async_tts_task(
        model=model,
        text=text,
        voice_setting=voice_setting,
        audio_setting=audio_setting,
        **kwargs
    )
    
    task_id = create_result.get("task_id")
    print(f"Async task created, ID: {task_id}")
    
    # Wait for completion
    def on_status(status, result):
        print(f"Task status: {status}")
    
    final_result = wait_for_task(
        task_id=task_id,
        polling_interval=polling_interval,
        max_wait_time=max_wait_time,
        on_status_change=on_status,
    )
    
    # Get download URL
    audio_url = final_result.get("file", {}).get("download_url")
    
    result = {
        "task_id": task_id,
        "status": final_result.get("status"),
        "audio_url": audio_url,
        "extra_info": final_result.get("extra_info"),
    }
    
    # Download audio
    if output_path and audio_url:
        download_audio_from_url(audio_url, output_path)
        result["output_path"] = output_path
        print(f"Audio downloaded to: {output_path}")
    
    return result


def async_tts_from_file(
    file_path: str,
    model: str = "speech-2.6-hd",
    voice_setting: Optional[VoiceSetting] = None,
    audio_setting: Optional[AudioSetting] = None,
    output_path: Optional[str] = None,
    **kwargs
) -> Dict[str, Any]:
    """
    Create async TTS task from file
    
    Args:
        file_path: Text file path
        model: Model version
        voice_setting: Voice settings
        audio_setting: Audio settings
        output_path: Optional output file path
        **kwargs: Other parameters
    
    Returns:
        Task result dictionary
    
    Example:
        >>> result = async_tts_from_file(
        ...     "novel.txt",
        ...     voice_setting=VoiceSetting(voice_id="audiobook_male_1"),
        ...     output_path="novel_audio.mp3",
        ... )
    """
    # Upload file
    file_id = upload_text_file(file_path)
    print(f"File uploaded, ID: {file_id}")
    
    # Create task
    create_result = create_async_tts_task(
        model=model,
        text_file_id=file_id,
        voice_setting=voice_setting,
        audio_setting=audio_setting,
        **kwargs
    )
    
    task_id = create_result.get("task_id")
    print(f"Async task created, ID: {task_id}")
    
    # Wait for completion
    final_result = wait_for_task(task_id)
    
    audio_url = final_result.get("file", {}).get("download_url")
    
    result = {
        "task_id": task_id,
        "file_id": file_id,
        "status": final_result.get("status"),
        "audio_url": audio_url,
    }
    
    if output_path and audio_url:
        download_audio_from_url(audio_url, output_path)
        result["output_path"] = output_path
    
    return result
```

### scripts/audio_processing.py

```python
"""
Audio Processing Module - FFmpeg-based Audio Manipulation
Provides comprehensive audio processing capabilities for voice synthesis workflows

Capabilities:
- Format conversion (mp3, wav, flac, ogg, m4a, etc.)
- Audio merging and concatenation
- Audio post-processing (normalization, trimming, silence removal)
- Audio analysis (duration, format, sample rate detection)

Requirements:
- ffmpeg: https://ffmpeg.org/download.html
- python bindings: pip install ffmpeg-python
"""

import os
import shutil
import subprocess
import tempfile
from typing import Optional, List, Dict, Any, Tuple
from dataclasses import dataclass
from pathlib import Path


# ============================================================================
# Configuration and Constants
# ============================================================================

SUPPORTED_FORMATS = {
    "mp3": "MP3 (MPEG Audio Layer 3)",
    "wav": "WAV (Waveform Audio File Format)",
    "flac": "FLAC (Free Lossless Audio Codec)",
    "ogg": "OGG (Ogg Vorbis)",
    "m4a": "M4A (MPEG-4 Audio)",
    "aac": "AAC (Advanced Audio Coding)",
    "wma": "WMA (Windows Media Audio)",
    "opus": "OPUS (Opus Audio Codec)",
}

@dataclass
class AudioInfo:
    """Audio file metadata"""
    path: str
    format: str
    duration: float
    sample_rate: int
    channels: int
    bitrate: Optional[int]
    file_size: int

    def to_dict(self) -> Dict[str, Any]:
        return {
            "path": self.path,
            "format": self.format,
            "duration": self.duration,
            "sample_rate": self.sample_rate,
            "channels": self.channels,
            "bitrate": self.bitrate,
            "file_size": self.file_size,
        }


# ============================================================================
# Utility Functions
# ============================================================================

def check_ffmpeg_installed() -> bool:
    """Check if ffmpeg is installed and accessible"""
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            check=True
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def get_ffmpeg_path() -> Optional[str]:
    """Get ffmpeg executable path"""
    try:
        result = subprocess.run(
            ["which", "ffmpeg"],
            capture_output=True,
            text=True
        )
        return result.stdout.strip() if result.returncode == 0 else None
    except Exception:
        return None


def run_ffmpeg_command(args: List[str], timeout: int = 300) -> bool:
    """Execute ffmpeg command with given arguments"""
    try:
        result = subprocess.run(
            ["ffmpeg"] + args,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"FFmpeg command timed out after {timeout} seconds")
    except FileNotFoundError:
        raise RuntimeError("FFmpeg not found. Please install FFmpeg first.")


def probe_audio_file(file_path: str) -> AudioInfo:
    """
    Probe audio file and extract metadata using ffprobe

    Args:
        file_path: Path to audio file

    Returns:
        AudioInfo object with file metadata

    Raises:
        FileNotFoundError: If file doesn't exist
        RuntimeError: If ffprobe fails
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Audio file not found: {file_path}")

    try:
        # Use ffprobe to get format info
        result = subprocess.run(
            [
                "ffprobe", "-v", "quiet",
                "-print_format", "json",
                "-show_format",
                "-show_streams",
                file_path
            ],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            raise RuntimeError(f"ffprobe failed: {result.stderr}")

        import json
        data = json.loads(result.stdout)

        # Extract audio stream info
        audio_stream = None
        for stream in data.get("streams", []):
            if stream.get("codec_type") == "audio":
                audio_stream = stream
                break

        if not audio_stream:
            raise RuntimeError("No audio stream found in file")

        format_info = data.get("format", {})

        # Determine format from filename
        ext = Path(file_path).suffix[1:].lower() if Path(file_path).suffix else "unknown"

        return AudioInfo(
            path=file_path,
            format=ext,
            duration=float(format_info.get("duration", 0)),
            sample_rate=int(audio_stream.get("sample_rate", 44100)),
            channels=int(audio_stream.get("channels", 2)),
            bitrate=int(format_info.get("bit_rate", 0)) if format_info.get("bit_rate") else None,
            file_size=int(format_info.get("size", 0)),
        )

    except Exception as e:
        raise RuntimeError(f"Failed to probe audio file: {e}")


# ============================================================================
# Audio Format Conversion
# ============================================================================

def convert_audio(
    input_path: str,
    output_path: str,
    target_format: str = "mp3",
    sample_rate: Optional[int] = None,
    bitrate: Optional[str] = None,
    channels: Optional[int] = None,
    codec: Optional[str] = None,
    overwrite: bool = True,
) -> str:
    """
    Convert audio file to different format

    Args:
        input_path: Input audio file path
        output_path: Output file path
        target_format: Target format (mp3, wav, flac, etc.)
        sample_rate: Target sample rate (e.g., 16000, 44100, 48000)
        bitrate: Target bitrate (e.g., "128k", "192k", "320k")
        channels: Number of audio channels (1 for mono, 2 for stereo)
        codec: Audio codec (overrides format-specific default)
        overwrite: Whether to overwrite existing output file

    Returns:
        Path to converted audio file

    Example:
        >>> convert_audio("input.wav", "output.mp3", bitrate="192k", sample_rate=44100)
        'output.mp3'

        >>> # Convert to WAV with specific parameters
        >>> convert_audio("input.mp3", "output.wav", sample_rate=16000, channels=1)
        'output.wav'
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    args = []

    if overwrite:
        args.extend(["-y"])  # Overwrite output

    # Input file
    args.extend(["-i", input_path])

    # Audio codec
    if codec:
        args.extend(["-acodec", codec])
    else:
        # Use format-specific defaults
        codec_map = {
            "mp3": "libmp3lame",
            "wav": "pcm_s16le",
            "flac": "flac",
            "ogg": "libvorbis",
            "aac": "aac",
            "m4a": "aac",
        }
        args.extend(["-acodec", codec_map.get(target_format, "copy")])

    # Sample rate
    if sample_rate:
        args.extend(["-ar", str(sample_rate)])

    # Channels
    if channels:
        args.extend(["-ac", str(channels)])

    # Bitrate
    if bitrate:
        args.extend(["-b:a", bitrate])

    # Output file
    args.append(output_path)

    success = run_ffmpeg_command(args)

    if not success:
        raise RuntimeError(f"Audio conversion failed for: {input_path}")

    return output_path


def convert_audio_simple(
    input_path: str,
    target_format: str,
    output_dir: Optional[str] = None,
) -> str:
    """
    Simple audio format conversion with automatic output naming

    Args:
        input_path: Input audio file path
        target_format: Target format (mp3, wav, flac, etc.)
        output_dir: Output directory (defaults to input file directory)

    Returns:
        Path to converted audio file

    Example:
        >>> convert_audio_simple("input.wav", "mp3")
        '/path/to/input.mp3'
    """
    input_path = Path(input_path)

    if output_dir:
        output_path = Path(output_dir) / input_path.stem
    else:
        output_path = input_path.parent / input_path.stem

    output_path = output_path.with_suffix(f".{target_format}")

    return convert_audio(
        input_path=str(input_path),
        output_path=str(output_path),
        target_format=target_format,
    )


# ============================================================================
# Audio Merging and Concatenation
# ============================================================================

def _concat_demuxer(
    input_files: List[str],
    output_path: str,
    overwrite: bool = True,
) -> bool:
    """
    Concatenate audio files using FFmpeg concat demuxer (no re-encoding).
    Requires all inputs to have identical codec, sample rate, and channel layout.
    Returns True on success, False on failure (e.g. format mismatch).
    """
    if not input_files:
        return False
    args = []
    if overwrite:
        args.extend(["-y"])
    concat_content = ""
    for f in input_files:
        if not os.path.exists(f):
            return False
        abs_path = os.path.abspath(f)
        concat_content += f"file '{abs_path}'\n"
    try:
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(concat_content)
            concat_file = f.name
        try:
            args.extend(["-f", "concat", "-safe", "0", "-i", concat_file])
            args.extend(["-c", "copy"])
            args.append(output_path)
            return run_ffmpeg_command(args)
        finally:
            os.unlink(concat_file)
    except Exception:
        return False


def merge_audio_files(
    input_files: List[str],
    output_path: str,
    format: str = "mp3",
    sample_rate: Optional[int] = None,
    channels: Optional[int] = None,
    fade_in_ms: int = 0,
    fade_out_ms: int = 0,
    crossfade_ms: int = 0,
    normalize: bool = True,
    overwrite: bool = True,
    use_concat_fallback: bool = True,
) -> str:
    """
    Merge multiple audio files into a single file.

    **How it works:**
    Uses FFmpeg filter_complex to:
    1. Normalize each input stream (resample to target sample_rate if needed,
       convert to mono and a common sample format).
    2. Concatenate all streams:
       - With crossfade: use acrossfade for smooth transitions between segments
       - Without crossfade: use concat filter for simple concatenation
    3. Optionally apply loudness normalization (loudnorm) and/or global
       fade-in/fade-out.

    **Crossfade implementation:**
    - When crossfade_ms > 0: uses acrossfade filter for smooth transitions
    - Crossfade duration: configurable (recommended: 100-500ms)
    - Fallback disabled when crossfade enabled (acrossfade requires re-encoding)

    **Fallback (when primary fails):**
    If the filter_complex chain fails and use_concat_fallback is True
    and crossfade_ms is 0, the function falls back to the concat demuxer:
    - Writes a concat list and uses ``-f concat -c copy`` (no re-encoding).
    - Requires all inputs to have identical codec, sample rate, and channels;
      best when all segments are from the same TTS pipeline.
    - If normalize or fades were requested, a second FFmpeg pass is applied
      to the concatenated file.

    Args:
        input_files: List of input audio file paths.
        output_path: Output file path.
        format: Output audio format (mp3, wav, flac, ogg).
        sample_rate: Target sample rate (default: first file's rate).
        channels: Target channels (default: first file's channels).
        fade_in_ms: Fade-in duration in milliseconds at start.
        fade_out_ms: Fade-out duration in milliseconds at end.
        crossfade_ms: Crossfade duration between files in milliseconds (0 = none).
        normalize: Whether to apply loudness normalization.
        overwrite: Whether to overwrite existing output file.
        use_concat_fallback: If True, on filter_complex failure and when
            crossfade_ms==0, try concat demuxer (no re-encode).

    Returns:
        Path to the merged audio file.

    Raises:
        ValueError: If input_files is empty.
        FileNotFoundError: If any input file is missing.
        RuntimeError: If both primary and fallback merging fail.
    """
    if not input_files:
        raise ValueError("No input files provided")

    for f in input_files:
        if not os.path.exists(f):
            raise FileNotFoundError(f"Input file not found: {f}")

    # Get info from first file
    first_info = probe_audio_file(input_files[0])
    sample_rate = sample_rate or first_info.sample_rate
    channels = channels or first_info.channels

    args = []

    if overwrite:
        args.extend(["-y"])

    # Build filter complex
    filter_parts = []
    
    # Add all input files
    for i, input_file in enumerate(input_files):
        args.extend(["-i", input_file])
    
    # Process each input stream
    for i in range(len(input_files)):
        # Standardize each stream: resample and convert to mono
        filter_parts.append(
            f"[{i}:a]aresample={sample_rate},aformat=sample_fmts=fltp:channel_layouts=mono[stream{i}]"
        )

    # Build concatenation or crossfade chain
    if crossfade_ms > 0 and len(input_files) >= 2:
        # Use acrossfade for smooth transitions between segments
        # Format: [stream0][stream1]acrossfade=d={crossfade_ms}[merged0];[merged0][stream2]acrossfade=d={crossfade_ms}[merged1]...
        
        crossfade_seconds = crossfade_ms / 1000.0
        merged_streams = []
        
        for i in range(len(input_files)):
            if i == 0:
                # First stream: add fade in if needed
                if fade_in_ms > 0:
                    filter_parts.append(
                        f"[stream{i}]afade=t=in:ss=0:d={fade_in_ms/1000.0}[stream{i}]"
                    )
                else:
                    filter_parts.append(f"[stream{i}][stream{i}]")
            elif i == len(input_files) - 1:
                # Last stream: add fade out if needed
                if fade_out_ms > 0:
                    filter_parts.append(
                        f"[merged{i-1}]afade=t=out:st=0:d={fade_out_ms/1000.0}[stream{i}]"
                    )
                else:
                    filter_parts.append(f"[merged{i-1}][stream{i}]")
            else:
                # Middle streams: just acrossfade
                filter_parts.append(f"[merged{i-1}][stream{i}]")
            
            # Apply acrossfade between streams
            if i > 0:
                filter_parts.append(
                    f"acrossfade=d={crossfade_seconds}[merged{i}]"
                )
        
        # Final output chain
        filter_chain = "[merged{}]".format(len(input_files) - 1)
        
    else:
        # Simple concatenation without crossfade
        concat_inputs = ''.join([f'[stream{i}]' for i in range(len(input_files))])
        filter_parts.append(f"{concat_inputs}concat=n={len(input_files)}:v=0:a=1[merged]")
        
        # Build filter chain for merged output
        filter_chain = "[merged]"
        
        # Apply fades to merged output
        if fade_in_ms > 0:
            filter_chain += f"afade=t=in:ss=0:d={fade_in_ms/1000.0}"
        if fade_out_ms > 0:
            fade_out_start = ""
            if fade_in_ms > 0:
                filter_chain += ","
            filter_chain += f"afade=t=out:st=0:d={fade_out_ms/1000.0}"

    # Add normalization if requested
    if normalize:
        fade_sep = "," if (fade_in_ms > 0 or fade_out_ms > 0 or crossfade_ms > 0) else ""
        filter_chain += f"{fade_sep}loudnorm=I=-16:TP=-1.5:LRA=11"

    filter_chain += "[final]"

    # Combine all filter parts
    full_filter = ";".join(filter_parts) + ";" + filter_chain
    args.extend(["-filter_complex", full_filter])
    args.extend(["-map", "[final]"])
    args.extend(["-ar", str(sample_rate)])
    args.extend(["-ac", str(channels)])

    codec_map = {
        "mp3": "libmp3lame",
        "wav": "pcm_s16le",
        "flac": "flac",
        "ogg": "libvorbis",
    }
    args.extend(["-acodec", codec_map.get(format, "copy")])
    args.append(output_path)

    success = run_ffmpeg_command(args)

    if not success and use_concat_fallback and crossfade_ms == 0:
        # Fallback: concat demuxer (no re-encode); then optional normalize/fades
        ext = f".{format}" if format else ".mp3"
        try:
            fd = tempfile.NamedTemporaryFile(suffix=ext, delete=False)
            temp_path = fd.name
            fd.close()
        except Exception:
            raise RuntimeError(
                "Audio merging failed (filter_complex path). "
                "Fallback not attempted (could not create temp file)."
            )
        try:
            if not _concat_demuxer(input_files, temp_path, overwrite=True):
                raise RuntimeError(
                    "Audio merging failed (filter_complex path). "
                    "Fallback concat demuxer also failed (inputs may have different formats)."
                )
            if normalize or fade_in_ms > 0 or fade_out_ms > 0:
                # Second pass: normalize and/or fades
                pass_args = []
                if overwrite:
                    pass_args.extend(["-y"])
                pass_args.extend(["-i", temp_path])
                af_parts = []
                if normalize:
                    af_parts.append("loudnorm=I=-16:TP=-1.5:LRA=11")
                if fade_in_ms > 0:
                    af_parts.append(f"afade=t=in:ss=0:d={fade_in_ms/1000.0}")
                if fade_out_ms > 0:
                    # fade_out needs duration; get from probe
                    try:
                        info = probe_audio_file(temp_path)
                        st = max(0, info.duration - fade_out_ms / 1000.0)
                        af_parts.append(
                            f"afade=t=out:st={st}:d={fade_out_ms/1000.0}"
                        )
                    except Exception:
                        af_parts.append(
                            f"afade=t=out:st=0:d={fade_out_ms/1000.0}"
                        )
                pass_args.extend(["-af", ",".join(af_parts)])
                pass_args.append(output_path)
                if not run_ffmpeg_command(pass_args):
                    raise RuntimeError(
                        "Audio merging fallback (concat demuxer) succeeded, "
                        "but post-processing (normalize/fades) failed."
                    )
            else:
                shutil.move(temp_path, output_path)
        finally:
            if os.path.exists(temp_path):
                try:
                    os.unlink(temp_path)
                except Exception:
                    pass
        return output_path

    if not success:
        # Provide specific error message based on why fallback was not used
        if crossfade_ms != 0:
            raise RuntimeError(
                f"Audio merging failed with crossfade (crossfade_ms={crossfade_ms}). "
                "Possible causes: incompatible audio formats, insufficient audio length for crossfade. "
                "Try reducing crossfade duration, or set crossfade_ms=0 to use simple concatenation."
            )
        elif not use_concat_fallback:
            raise RuntimeError(
                "Audio merging failed (filter_complex path). "
                "use_concat_fallback is False, so fallback was disabled. "
                "Set use_concat_fallback=True to try concat demuxer when filter_complex fails."
            )
        else:
            raise RuntimeError(
                "Audio merging failed. If segments have different formats, "
                "ensure they share codec/sample_rate/channels or use merge_audio_files "
                "with use_concat_fallback=True and crossfade_ms=0 for same-format inputs."
            )

    return output_path


def concatenate_audio_files(
    input_files: List[str],
    output_path: str,
    format: str = "mp3",
    crossfade_ms: int = 0,
    overwrite: bool = True,
) -> str:
    """
    Concatenate audio files without re-encoding (faster)

    Note: This method requires all input files to have same format and parameters

    Args:
        input_files: List of input audio file paths
        output_path: Output file path
        format: Output format
        crossfade_ms: Crossfade duration in milliseconds (requires re-encoding)
        overwrite: Whether to overwrite existing output file

    Returns:
        Path to concatenated audio file
    """
    if not input_files:
        raise ValueError("No input files provided")

    # For simple concatenation without crossfade, use concat demuxer
    if crossfade_ms == 0:
        args = []

        if overwrite:
            args.extend(["-y"])

        # Create concat file
        concat_content = ""
        for f in input_files:
            abs_path = os.path.abspath(f)
            concat_content += f"file '{abs_path}'\n"

        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(concat_content)
            concat_file = f.name

        try:
            args.extend(["-f", "concat", "-safe", "0", "-i", concat_file])
            args.extend(["-c", "copy"])
            args.append(output_path)

            success = run_ffmpeg_command(args)

            if not success:
                raise RuntimeError("Audio concatenation failed")

        finally:
            os.unlink(concat_file)

    else:
        # With crossfade requires full re-encoding
        return merge_audio_files(
            input_files=input_files,
            output_path=output_path,
            format=format,
            crossfade_ms=crossfade_ms,
            overwrite=overwrite,
        )

    return output_path


# ============================================================================
# Audio Post-Processing
# ============================================================================

def normalize_audio(
    input_path: str,
    output_path: str,
    target_loudness: float = -16.0,
    true_peak: float = -1.5,
    loudness_range: float = 11.0,
    overwrite: bool = True,
) -> str:
    """
    Normalize audio to target loudness using EBU R128 standard

    Args:
        input_path: Input audio file path
        output_path: Output file path
        target_loudness: Target integrated loudness in LUFS (default: -16)
        true_peak: Maximum true peak level in dBTP (default: -1.5)
        loudness_range: Target loudness range in LU (default: 11)
        overwrite: Whether to overwrite existing output file

    Returns:
        Path to normalized audio file

    Example:
        >>> normalize_audio("quiet.mp3", "normalized.mp3")
        'normalized.mp3'
    """
    args = []

    if overwrite:
        args.extend(["-y"])

    args.extend(["-i", input_path])
    args.extend([
        "-af", f"loudnorm=I={target_loudness}:TP={true_peak}:LRA={loudness_range}"
    ])

    args.append(output_path)

    success = run_ffmpeg_command(args)

    if not success:
        raise RuntimeError("Audio normalization failed")

    return output_path


def adjust_volume(
    input_path: str,
    output_path: str,
    volume_db: float = 0.0,
    volume_factor: float = 1.0,
    overwrite: bool = True,
) -> str:
    """
    Adjust audio volume

    Args:
        input_path: Input audio file path
        output_path: Output file path
        volume_db: Volume adjustment in decibels (positive for louder, negative for quieter)
        volume_factor: Volume multiplier (e.g., 0.5 for half volume, 2.0 for double)
        overwrite: Whether to overwrite existing output file

    Returns:
        Path to adjusted audio file

    Example:
        >>> adjust_volume("quiet.mp3", "louder.mp3", volume_db=6.0)  # 6dB louder
        'louder.mp3'
    """
    args = []

    if overwrite:
        args.extend(["-y"])

    args.extend(["-i", input_path])

    # Use volume filter
    volume_filter = f"volume={volume_factor}"
    if volume_db != 0:
        import math
        factor = 10 ** (volume_db / 20)
        volume_filter = f"volume={factor}"

    args.extend(["-af", volume_filter])

    args.append(output_path)

    success = run_ffmpeg_command(args)

    if not success:
        raise RuntimeError("Volume adjustment failed")

    return output_path


def trim_audio(
    input_path: str,
    output_path: str,
    start_time: float = 0.0,
    end_time: Optional[float] = None,
    fade_in_ms: int = 0,
    fade_out_ms: int = 0,
    overwrite: bool = True,
) -> str:
    """
    Trim audio file to specified time range

    Args:
        input_path: Input audio file path
        output_path: Output file path
        start_time: Start time in seconds
        end_time: End time in seconds (None for till end)
        fade_in_ms: Fade in duration in milliseconds
        fade_out_ms: Fade out duration in milliseconds
        overwrite: Whether to overwrite existing output file

    Returns:
        Path to trimmed audio file

    Example:
        >>> trim_audio("long.mp3", "clip.mp3", start_time=30.0, end_time=90.0)
        'clip.mp3'
    """
    args = []

    if overwrite:
        args.extend(["-y"])

    args.extend(["-i", input_path])

    # Build trim filter
    if end_time is not None:
        trim_filter = f"atrim=start={start_time}:end={end_time},asetpts=PTS-STARTPTS"
    else:
        trim_filter = f"atrim=start={start_time},asetpts=PTS-STARTPTS"

    # Add fades if specified
    if fade_in_ms > 0 or fade_out_ms > 0:
        duration = end_time - start_time if end_time else None
        if fade_in_ms > 0:
            trim_filter += f",afade=t=in:ss=0:d={fade_in_ms/1000}"
        if fade_out_ms > 0 and duration:
            trim_filter += f",afade=t=out:st={duration - fade_out_ms/1000}:d={fade_out_ms/1000}"

    args.extend(["-af", trim_filter])
    args.append(output_path)

    success = run_ffmpeg_command(args)

    if not success:
        raise RuntimeError("Audio trimming failed")

    return output_path


def remove_silence(
    input_path: str,
    output_path: str,
    threshold_db: float = -50,
    min_duration: float = 0.5,
    keep_silence: float = 0.2,
    overwrite: bool = True,
) -> str:
    """
    Remove silence from audio

    Args:
        input_path: Input audio file path
        output_path: Output file path
        threshold_db: Silence threshold in dB (default: -50)
        min_duration: Minimum silence duration to remove in seconds (default: 0.5)
        keep_silence: Amount of silence to keep at boundaries in seconds (default: 0.2)
        overwrite: Whether to overwrite existing output file

    Returns:
        Path to processed audio file

    Example:
        >>> remove_silence("with_silence.mp3", "clean.mp3", threshold_db=-40)
        'clean.mp3'
    """
    args = []

    if overwrite:
        args.extend(["-y"])

    args.extend(["-i", input_path])

    silrem_filter = (
        f"silenceremove=threshold={threshold_db}:"
        f"stop_duration={min_duration}:"
        f"leave_silence={keep_silence}"
    )

    args.extend(["-af", silrem_filter])
    args.append(output_path)

    success = run_ffmpeg_command(args)

    if not success:
        raise RuntimeError("Silence removal failed")

    return output_path


def apply_effects(
    input_path: str,
    output_path: str,
    effects: Dict[str, Any],
    overwrite: bool = True,
) -> str:
    """
    Apply audio effects using FFmpeg filter graph

    Args:
        input_path: Input audio file path
        output_path: Output file path
        effects: Dictionary of effects to apply
            Supported effects:
            - reverb: Reverb effect (wet, room_size, damping)
            - echo: Echo effect (decay)
            - phaser: Phaser effect (rate, depth)
            - treble: Treble adjustment (gain)
            - bass: Bass adjustment (gain)
            - highpass: High-pass filter (frequency)
            - lowpass: Low-pass filter (frequency)
        overwrite: Whether to overwrite existing output file

    Returns:
        Path to processed audio file

    Example:
        >>> apply_effects("dry.mp3", "reverbed.mp3", {
        ...     "reverb": {"wet": 0.3, "room_size": 0.5}
        ... })
        'reverbed.mp3'
    """
    args = []

    if overwrite:
        args.extend(["-y"])

    args.extend(["-i", input_path])

    # Build filter chain
    filters = []

    if "reverb" in effects:
        params = effects["reverb"]
        wet = params.get("wet", 0.3)
        room = params.get("room_size", 0.5)
        damping = params.get("damping", 0.5)
        filters.append(f"reverb=wetness={wet}:roomsize={room}:damping={damping}")

    if "echo" in effects:
        params = effects["echo"]
        decay = params.get("decay", 0.5)
        filters.append(f"aecho=decay={decay}")

    if "phaser" in effects:
        params = effects["phaser"]
        rate = params.get("rate", 0.5)
        depth = params.get("depth", 0.5)
        filters.append(f"phaser=rate={rate}:depth={depth}")

    if "treble" in effects:
        filters.append(f"treble=gain={effects['treble']}")

    if "bass" in effects:
        filters.append(f"bass=gain={effects['bass']}")

    if "highpass" in effects:
        filters.append(f"highpass=f={effects['highpass']}")

    if "lowpass" in effects:
        filters.append(f"lowpass=f={effects['lowpass']}")

    if not filters:
        raise ValueError("No valid effects specified")

    args.extend(["-af", ",".join(filters)])
    args.append(output_path)

    success = run_ffmpeg_command(args)

    if not success:
        raise RuntimeError("Effect application failed")

    return output_path


# ============================================================================
# High-Level Convenience Functions
# ============================================================================

def optimize_for_speech(
    input_path: str,
    output_path: Optional[str] = None,
    sample_rate: int = 22050,
    channels: int = 1,
    normalize: bool = True,
    remove_silence_threshold: float = -50,
) -> str:
    """
    Optimize audio for speech/voice content

    This is a convenience function that applies common optimizations:
    - Resampling to specified sample rate
    - Mono conversion
    - Loudness normalization
    - Optional silence removal

    Args:
        input_path: Input audio file path
        output_path: Output file path (auto-generated if None)
        sample_rate: Target sample rate (default: 22050)
        channels: Target channels, 1 for mono (default: 1)
        normalize: Whether to normalize loudness (default: True)
        remove_silence_threshold: Silence threshold in dB, None to skip

    Returns:
        Path to optimized audio file
    """
    if not output_path:
        input_path_obj = Path(input_path)
        output_path = str(input_path_obj.parent / f"{input_path_obj.stem}_optimized.wav")

    args = []
    args.extend(["-y"])
    args.extend(["-i", input_path])

    filters = []

    # Resample
    filters.append(f"aresample={sample_rate}")

    # Convert to mono
    if channels == 1:
        filters.append("aformat=channel_layouts=mono")

    # Normalize
    if normalize:
        filters.append("loudnorm=I=-16:TP=-1.5:LRA=11")

    # Remove silence
    if remove_silence_threshold is not None:
        filters.append(
            f"silenceremove=threshold={remove_silence_threshold}:"
            f"stop_duration=0.5:leave_silence=0.2"
        )

    args.extend(["-af", ",".join(filters)])
    args.append(output_path)

    success = run_ffmpeg_command(args)

    if not success:
        raise RuntimeError("Audio optimization failed")

    return output_path


def create_audio_from_segments(
    segments: List[Dict[str, Any]],
    output_path: str,
    format: str = "mp3",
    crossfade_ms: int = 500,
    normalize: bool = True,
) -> str:
    """
    Create audio from text segments using TTS, then merge

    This is a high-level function that integrates with TTS synthesis:
    1. Generate audio for each text segment
    2. Optionally apply voice settings per segment
    3. Merge with crossfades
    4. Apply post-processing

    Args:
        segments: List of segment dictionaries:
            - text: Text to synthesize
            - voice_id: Voice ID for this segment
            - output_path: Temporary output path for segment
            - tts_function: Function to call for TTS synthesis
        output_path: Final output file path
        format: Output format
        crossfade_ms: Crossfade duration in milliseconds
        normalize: Whether to normalize final audio

    Returns:
        Path to final audio file
    """
    temp_files = []

    try:
        # Generate audio for each segment
        for i, segment in enumerate(segments):
            text = segment.get("text")
            voice_id = segment.get("voice_id")
            tts_func = segment.get("tts_function")
            temp_path = segment.get("output_path", f"/tmp/segment_{i}.mp3")

            if tts_func and text:
                tts_func(text=text, voice_id=voice_id, output_path=temp_path)
                temp_files.append(temp_path)

        # Merge all segments
        if len(temp_files) == 1:
            # No merging needed, just convert
            return convert_audio(temp_files[0], output_path, format=format)
        elif len(temp_files) > 1:
            return merge_audio_files(
                input_files=temp_files,
                output_path=output_path,
                format=format,
                crossfade_ms=crossfade_ms,
                normalize=normalize,
            )
        else:
            raise ValueError("No segments to process")

    finally:
        # Cleanup temp files
        for f in temp_files:
            if os.path.exists(f):
                os.unlink(f)
```

### scripts/segment_tts.py

```python
"""
MiniMax Voice API - Segment-based TTS Module

Generates audio from segmentation file (segments.json) with per-segment
voice and emotion settings. Designed for multi-voice and multi-emotion workflows.
"""

import json
import os
import tempfile
from pathlib import Path
from typing import List, Dict, Optional, Union, Any
from dataclasses import dataclass, asdict


# Valid emotion types for MiniMax API
# Available emotions: happy, sad, angry, fearful, disgusted, surprised, calm, fluent, whisper
# Chinese: 高兴, 悲伤, 愤怒, 害怕, 厌恶, 惊讶, 中性, 生动, 低语
VALID_EMOTIONS = ["happy", "sad", "angry", "fearful", "disgusted", "surprised", "calm", "fluent", "whisper"]

# Cache for available voices (to avoid repeated API calls)
_cached_voices: Optional[set] = None


def _get_available_voices() -> set:
    """
    Get set of available voice IDs from the API.
    
    Returns:
        Set of available voice IDs (cached after first call)
    """
    global _cached_voices
    if _cached_voices is None:
        try:
            from .voice_management import get_all_custom_voices, get_system_voices
            # Get all voice IDs
            system_voices = get_system_voices()
            custom_voices = get_all_custom_voices()
            
            # Extract voice_ids
            _cached_voices = set()
            for voice in system_voices:
                if voice_id := voice.get("voice_id"):
                    _cached_voices.add(voice_id)
            for voice in custom_voices:
                if voice_id := voice.get("voice_id"):
                    _cached_voices.add(voice_id)
                    
            print(f"✓ Loaded {len(_cached_voices)} available voices")
        except Exception as e:
            print(f"⚠ Warning: Could not fetch available voices: {e}")
            _cached_voices = set()
    
    return _cached_voices if _cached_voices else set()


def clear_voice_cache():
    """Clear the voice cache to force refetching from API"""
    global _cached_voices
    _cached_voices = None


@dataclass
class SegmentInfo:
    """Information about a processed segment"""
    index: int
    text: str
    voice_id: str
    emotion: str
    audio_path: str
    success: bool
    error: Optional[str] = None


@dataclass
class ValidationResult:
    """Result of segment file validation"""
    valid: bool
    errors: List[str]
    warnings: List[str]
    segments: List[Dict]
    
    def to_dict(self) -> Dict:
        return asdict(self)


def validate_segment(
    segment: Dict, 
    index: int,
    model: str = "speech-2.8-hd",
    validate_voice: bool = False,
    available_voices: Optional[set] = None
) -> tuple[List[str], List[str]]:
    """
    Validate a single segment entry.
    
    Args:
        segment: Segment dictionary
        index: Segment index for error reporting
        model: TTS model for context-specific validation
        validate_voice: Whether to validate voice_id against available voices (default: False)
        available_voices: Set of available voice IDs (used when validate_voice=True)
        
    Returns:
        Tuple of (errors, warnings)
    """
    errors = []
    warnings = []
    
    # Check required 'text' field
    if "text" not in segment:
        errors.append(f"Segment {index}: missing required 'text' field")
    elif not isinstance(segment["text"], str):
        errors.append(f"Segment {index}: 'text' must be a string")
    elif not segment["text"].strip():
        errors.append(f"Segment {index}: 'text' cannot be empty")
    
    # Check required 'voice_id' field
    if "voice_id" not in segment:
        errors.append(f"Segment {index}: missing required 'voice_id' field")
    elif not isinstance(segment["voice_id"], str):
        errors.append(f"Segment {index}: 'voice_id' must be a string")
    elif not segment["voice_id"].strip():
        errors.append(f"Segment {index}: 'voice_id' cannot be empty")
    else:
        # Validate voice_id against available voices if requested
        if validate_voice and available_voices is not None:
            voice_id = segment["voice_id"]
            if available_voices and voice_id not in available_voices:
                # Voice not found - this is an error (not a warning)
                errors.append(
                    f"Segment {index}: voice_id '{voice_id}' not found in available voices. "
                    f"Use 'python mmvoice.py list-voices' to check available voices."
                )
    
    # Check 'emotion' field with model-specific validation
    emotion = segment.get("emotion", "")
    
    # Models that support automatic emotion matching (no manual emotion needed)
    auto_emotion_models = ["speech-2.8-hd", "speech-2.8-turbo"]
    
    if model in auto_emotion_models:
        # For speech-2.8 models: emotion can be empty or a valid emotion
        # Empty is recommended (auto-matching)
        if emotion and emotion.strip():
            if emotion.lower() not in VALID_EMOTIONS:
                errors.append(
                    f"Segment {index}: invalid emotion '{emotion}'. "
                    f"For {model}, use empty string for auto-matching or one of: {', '.join(VALID_EMOTIONS)}"
                )
            else:
                warnings.append(
                    f"Segment {index}: {model} automatically matches emotions. "
                    f"Consider using empty emotion string."
                )
        # Empty emotion is fine for auto-matching models
    else:
        # For older models: emotion is required
        if not emotion or not emotion.strip():
            errors.append(
                f"Segment {index}: 'emotion' is required for {model}. "
                f"Valid options: {', '.join(VALID_EMOTIONS)}"
            )
        elif emotion.lower() not in VALID_EMOTIONS:
            errors.append(
                f"Segment {index}: invalid emotion '{emotion}'. "
                f"Valid options: {', '.join(VALID_EMOTIONS)}"
            )
    
    return errors, warnings


def validate_segments_file(
    file_path: str,
    strict: bool = True,
    model: str = "speech-2.8-hd",
    validate_voice: bool = False
) -> ValidationResult:
    """
    Validate a segments.json file format and content.
    
    Args:
        file_path: Path to segments.json file
        strict: If True, treat warnings as errors
        model: TTS model for context-specific validation (default: speech-2.8-hd)
        validate_voice: Whether to validate voice_id against available voices (default: False)
        
    Returns:
        ValidationResult with validation status and details
        
    Raises:
        FileNotFoundError: If file does not exist
    """
    errors = []
    warnings = []
    segments = []
    available_voices = None
    
    # Check file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Segments file not found: {file_path}")
    
    # Fetch available voices once (only if validate_voice is True)
    if validate_voice:
        print("Fetching available voices...")
        available_voices = _get_available_voices()
        if available_voices:
            print(f"✓ Loaded {len(available_voices)} available voices")
        else:
            print("⚠ Warning: Could not fetch available voices. Voice validation skipped.")
    
    # Read and parse JSON
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        errors.append(f"Failed to read file: {e}")
        return ValidationResult(valid=False, errors=errors, warnings=warnings, segments=[])
    
    try:
        data = json.loads(content)
    except json.JSONDecodeError as e:
        errors.append(f"Invalid JSON format: {e}")
        return ValidationResult(valid=False, errors=errors, warnings=warnings, segments=[])
    
    # Must be a list
    if not isinstance(data, list):
        errors.append("Root element must be a JSON array")
        return ValidationResult(valid=False, errors=errors, warnings=warnings, segments=[])
    
    # Check for empty list
    if len(data) == 0:
        errors.append("Segments array is empty")
        return ValidationResult(valid=False, errors=errors, warnings=warnings, segments=[])
    
    # Validate each segment with model-specific rules
    for i, segment in enumerate(data):
        if not isinstance(segment, dict):
            errors.append(f"Segment {i}: must be a JSON object")
            continue
        
        seg_errors, seg_warnings = validate_segment(
            segment, 
            i, 
            model=model, 
            validate_voice=validate_voice,
            available_voices=available_voices
        )
        errors.extend(seg_errors)
        warnings.extend(seg_warnings)
    
    # Determine validity
    is_valid = len(errors) == 0
    if strict and len(warnings) > 0:
        is_valid = False
    
    return ValidationResult(
        valid=is_valid,
        errors=errors,
        warnings=warnings,
        segments=data if len(errors) == 0 else []
    )


def load_segments(
    file_path: str,
    validate: bool = True,
    strict: bool = False,
    model: str = "speech-2.8-hd"
) -> List[Dict]:
    """
    Load and optionally validate segments from file.
    
    Args:
        file_path: Path to segments.json file
        validate: Whether to validate the file content
        strict: Whether to treat warnings as errors
        model: TTS model for context-specific validation (default: speech-2.8-hd)
        
    Returns:
        List of segment dictionaries
        
    Raises:
        FileNotFoundError: If file does not exist
        ValueError: If validation fails
    """
    if validate:
        result = validate_segments_file(file_path, strict=strict, model=model)
        if not result.valid:
            error_msg = "Segment file validation failed:\n"
            for err in result.errors:
                error_msg += f"  - {err}\n"
            if strict:
                for warn in result.warnings:
                    error_msg += f"  - [Warning] {warn}\n"
            raise ValueError(error_msg)
        return result.segments
    else:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)


def generate_segment_audio(
    segment: Dict,
    index: int,
    output_dir: str,
    model: str = "speech-01-hd",
    audio_format: str = "mp3",
    sample_rate: int = 32000,
) -> SegmentInfo:
    """
    Generate audio for a single segment.
    
    Args:
        segment: Segment dictionary with text, voice_id, emotion
        index: Segment index
        output_dir: Directory to save audio file
        model: TTS model to use
        audio_format: Output audio format
        sample_rate: Audio sample rate
        
    Returns:
        SegmentInfo with generation result
    """
    # Import here to avoid circular imports and allow standalone validation
    from .utils import VoiceSetting, AudioSetting, save_audio_from_hex
    from .sync_tts import synthesize_speech_http
    
    text = segment["text"]
    voice_id = segment["voice_id"]
    emotion = segment.get("emotion", "").strip()
    
    # Determine if we should set emotion parameter
    # speech-2.8 models: auto-match emotions, don't set emotion parameter if empty
    # Older models: emotion must be set
    auto_emotion_models = ["speech-2.8-hd", "speech-2.8-turbo"]
    
    # Create output path
    output_path = os.path.join(output_dir, f"segment_{index:04d}.{audio_format}")
    
    try:
        # Configure voice with emotion
        voice_kwargs = {"voice_id": voice_id}
        
        # Only set emotion if:
        # 1. Model is NOT speech-2.8 series, OR
        # 2. Emotion is explicitly provided and valid
        if model not in auto_emotion_models:
            # Older models require emotion
            if not emotion:
                emotion = "calm"  # Default for older models
            voice_kwargs["emotion"] = emotion.lower()
        elif emotion:
            # speech-2.8 with explicit emotion (not recommended but supported)
            if emotion.lower() in VALID_EMOTIONS:
                voice_kwargs["emotion"] = emotion.lower()
            else:
                # Invalid emotion for speech-2.8, ignore it (auto-match)
                pass
        
        voice_setting = VoiceSetting(**voice_kwargs)
        
        audio_setting = AudioSetting(
            format=audio_format,
            sample_rate=sample_rate,
        )
        
        # Generate audio
        result = synthesize_speech_http(
            text=text,
            model=model,
            voice_setting=voice_setting,
            audio_setting=audio_setting,
        )
        
        # Save audio
        if result.get("data", {}).get("audio"):
            save_audio_from_hex(result["data"]["audio"], output_path)
            
            return SegmentInfo(
                index=index,
                text=text,
                voice_id=voice_id,
                emotion=emotion,
                audio_path=output_path,
                success=True,
            )
        else:
            return SegmentInfo(
                index=index,
                text=text,
                voice_id=voice_id,
                emotion=emotion,
                audio_path="",
                success=False,
                error="No audio data in response",
            )
            
    except Exception as e:
        return SegmentInfo(
            index=index,
            text=text,
            voice_id=voice_id,
            emotion=emotion,
            audio_path="",
            success=False,
            error=str(e),
        )


def generate_from_segments(
    segments_file: str,
    output_dir: Optional[str] = None,
    model: str = "speech-2.8-hd",
    audio_format: str = "mp3",
    sample_rate: int = 32000,
    stop_on_error: bool = False,
    validate: bool = True,
) -> Dict[str, Any]:
    """
    Generate audio files from a segments.json file.
    
    Args:
        segments_file: Path to segments.json file
        output_dir: Directory to save audio files (defaults to temp directory)
        model: TTS model to use (default: speech-2.8-hd)
        audio_format: Output audio format (default: mp3)
        sample_rate: Audio sample rate (default: 32000)
        stop_on_error: If True, stop processing on first error
        validate: If True, validate segments file before processing
        
    Returns:
        Dictionary with:
            - success: bool - Overall success status
            - segments: List[SegmentInfo] - Results for each segment
            - audio_files: List[str] - Paths to successfully generated audio files
            - output_dir: str - Directory containing audio files
            - errors: List[str] - List of error messages
            
    Raises:
        FileNotFoundError: If segments file not found
        ValueError: If validation fails (when validate=True)
    """
    # Load and validate segments with model-specific rules
    segments = load_segments(segments_file, validate=validate, model=model)
    
    # Create output directory
    if output_dir is None:
        output_dir = tempfile.mkdtemp(prefix="mmvoice_segments_")
    else:
        os.makedirs(output_dir, exist_ok=True)
    
    # Process each segment
    results: List[SegmentInfo] = []
    audio_files: List[str] = []
    errors: List[str] = []
    
    for i, segment in enumerate(segments):
        print(f"Processing segment {i + 1}/{len(segments)}: {segment['text'][:40]}...")
        
        info = generate_segment_audio(
            segment=segment,
            index=i,
            output_dir=output_dir,
            model=model,
            audio_format=audio_format,
            sample_rate=sample_rate,
        )
        
        results.append(info)
        
        if info.success:
            audio_files.append(info.audio_path)
            # Show emotion label, or "AUTO" for auto-matched emotions
            emotion_label = info.emotion.upper() if info.emotion else "AUTO"
            print(f"  ✓ [{emotion_label}] -> {os.path.basename(info.audio_path)}")
        else:
            errors.append(f"Segment {i}: {info.error}")
            print(f"  ✗ Error: {info.error}")
            
            if stop_on_error:
                print("Stopping due to error (stop_on_error=True)")
                break
    
    # Determine overall success
    success = len(audio_files) == len(segments)
    
    return {
        "success": success,
        "segments": results,
        "audio_files": audio_files,
        "output_dir": output_dir,
        "errors": errors,
        "total": len(segments),
        "succeeded": len(audio_files),
        "failed": len(errors),
    }


def merge_segment_audio(
    audio_files: List[str],
    output_path: str,
    crossfade_ms: int = 0,
    normalize: bool = True,
    fade_in_ms: int = 0,
    fade_out_ms: int = 0,
) -> Dict[str, Any]:
    """
    Merge multiple audio files into a single output file.
    
    Args:
        audio_files: List of audio file paths (in order)
        output_path: Path for merged output file
        crossfade_ms: Crossfade duration between segments (default: 0)
        normalize: Whether to normalize audio levels (default: True)
        fade_in_ms: Fade in duration at start (default: 0)
        fade_out_ms: Fade out duration at end (default: 0)
        
    Returns:
        Dictionary with:
            - success: bool
            - output_path: str
            - error: Optional[str]
    """
    from .audio_processing import merge_audio_files
    
    if not audio_files:
        return {
            "success": False,
            "output_path": "",
            "error": "No audio files to merge",
        }
    
    # Verify all files exist
    missing = [f for f in audio_files if not os.path.exists(f)]
    if missing:
        return {
            "success": False,
            "output_path": "",
            "error": f"Missing audio files: {missing}",
        }
    
    try:
        merge_audio_files(
            input_files=audio_files,
            output_path=output_path,
            crossfade_ms=crossfade_ms,
            normalize=normalize,
            fade_in_ms=fade_in_ms,
            fade_out_ms=fade_out_ms,
            use_concat_fallback=True,  # Enable fallback for robustness
        )
        
        return {
            "success": True,
            "output_path": output_path,
            "error": None,
        }
        
    except Exception as e:
        return {
            "success": False,
            "output_path": "",
            "error": str(e),
        }


def process_segments_to_audio(
    segments_file: str,
    output_path: str,
    output_dir: Optional[str] = None,
    model: str = "speech-2.8-hd",
    crossfade_ms: int = 0,
    normalize: bool = True,
    keep_temp_files: bool = False,
    stop_on_error: bool = True,
) -> Dict[str, Any]:
    """
    Complete pipeline: generate audio from segments and merge into final output.
    
    This is the main entry point for the segment-based TTS workflow.
    
    Args:
        segments_file: Path to segments.json file
        output_path: Path for final merged audio file
        output_dir: Directory for intermediate files (temp dir if not specified)
        model: TTS model to use (default: speech-2.8-hd, auto emotion matching)
        crossfade_ms: Crossfade between segments (default: 0)
        normalize: Normalize audio levels (default: True)
        keep_temp_files: Keep intermediate segment files (default: False)
        stop_on_error: Stop on first generation error (default: True)
        
    Returns:
        Dictionary with:
            - success: bool
            - output_path: str - Final output path (if success)
            - segments_result: Dict - Result from generate_from_segments
            - merge_result: Dict - Result from merge_segment_audio (if generation succeeded)
            - error: Optional[str] - Error message if failed
            
    Example:
        result = process_segments_to_audio(
            segments_file="segments.json",
            output_path="final_output.mp3",
            crossfade_ms=200,
            normalize=True,
        )
        if result["success"]:
            print(f"Audio saved to: {result['output_path']}")
        else:
            print(f"Error: {result['error']}")
    """
    # Step 1: Generate audio for each segment
    print(f"=== Step 1: Generating audio from {segments_file} ===")
    gen_result = generate_from_segments(
        segments_file=segments_file,
        output_dir=output_dir,
        model=model,
        stop_on_error=stop_on_error,
    )
    
    if not gen_result["success"] and stop_on_error:
        return {
            "success": False,
            "output_path": "",
            "segments_result": gen_result,
            "merge_result": None,
            "error": f"Audio generation failed for {gen_result['failed']}/{gen_result['total']} segments",
        }
    
    if not gen_result["audio_files"]:
        return {
            "success": False,
            "output_path": "",
            "segments_result": gen_result,
            "merge_result": None,
            "error": "No audio files generated",
        }
    
    # Step 2: Merge audio files
    print(f"\n=== Step 2: Merging {len(gen_result['audio_files'])} audio files ===")
    merge_result = merge_segment_audio(
        audio_files=gen_result["audio_files"],
        output_path=output_path,
        crossfade_ms=crossfade_ms,
        normalize=normalize,
    )
    
    # Cleanup temp files if requested
    if not keep_temp_files and merge_result["success"]:
        import shutil
        temp_dir = gen_result["output_dir"]
        if temp_dir and temp_dir.startswith(tempfile.gettempdir()):
            try:
                shutil.rmtree(temp_dir)
                print(f"Cleaned up temp directory: {temp_dir}")
            except Exception as e:
                print(f"Warning: Failed to cleanup temp dir: {e}")
    
    if not merge_result["success"]:
        return {
            "success": False,
            "output_path": "",
            "segments_result": gen_result,
            "merge_result": merge_result,
            "error": f"Audio merge failed: {merge_result['error']}",
        }
    
    print(f"\n✓ Final audio saved to: {output_path}")
    
    return {
        "success": True,
        "output_path": output_path,
        "segments_result": gen_result,
        "merge_result": merge_result,
        "error": None,
    }
```

### scripts/sync_tts.py

```python
"""
MiniMax Voice API - Synchronous Text-to-Speech Module
Supports both HTTP and WebSocket methods

Documentation:
- HTTP: https://platform.minimaxi.com/docs/api-reference/speech-t2a-http
- WebSocket: https://platform.minimaxi.com/docs/api-reference/speech-t2a-websocket
"""

import json
import asyncio
import websockets
from typing import Optional, Dict, Any, List, Callable, Generator
from dataclasses import dataclass, field

from utils import (
    MINIMAX_VOICE_API_KEY,
    MINIMAX_API_BASE,
    VoiceSetting,
    AudioSetting,
    get_headers,
    make_request,
    parse_response,
    save_audio_from_hex,
)


# ============================================================================
# HTTP Synchronous Text-to-Speech
# ============================================================================

def synthesize_speech_http(
    text: str,
    model: str = "speech-2.6-hd",
    voice_setting: Optional[VoiceSetting] = None,
    audio_setting: Optional[AudioSetting] = None,
    stream: bool = False,
    pronunciation_dict: Optional[Dict[str, List[str]]] = None,
    timber_weights: Optional[List[Dict[str, Any]]] = None,
    language_boost: Optional[str] = None,
    voice_modify: Optional[Dict[str, Any]] = None,
    subtitle_enable: bool = False,
    output_format: str = "hex",
    aigc_watermark: bool = False,
    timeout: int = 120,
) -> Dict[str, Any]:
    """
    HTTP Synchronous Text-to-Speech
    
    Args:
        text: Text to synthesize, max 10000 characters. Supports pause marker <#x#>
        model: Model version (speech-2.6-hd, speech-2.6-turbo, speech-02-hd, speech-02-turbo, speech-01-hd, speech-01-turbo)
        voice_setting: Voice settings (voice_id, speed, vol, pitch, emotion)
        audio_setting: Audio settings (sample_rate, bitrate, format, channel)
        stream: Whether to enable streaming output, default False
        pronunciation_dict: Pronunciation dictionary for custom pronunciation. Format: {"tone": ["word/(pronunciation)"]}
        timber_weights: Mixed voice weight settings
        language_boost: Language boost, can be set to specific language or "auto"
        voice_modify: Voice effect settings
        subtitle_enable: Whether to enable subtitles, only valid for non-streaming
        output_format: Output format "hex" or "url", streaming only supports hex
        aigc_watermark: Whether to add audio rhythm identifier
        timeout: Request timeout in seconds
    
    Returns:
        API response containing:
        - data.audio: Audio data (hex-encoded) or URL
        - data.status: Status code
        - extra_info: Audio metadata (duration, sample rate, size, etc.)
        - trace_id: Session ID
    
    Example:
        >>> voice = VoiceSetting(voice_id="male-qn-qingse", speed=1.0, emotion="happy")
        >>> audio = AudioSetting(format="mp3", sample_rate=32000)
        >>> result = synthesize_speech_http(
        ...     text="Hello, nice to meet you!",
        ...     model="speech-2.6-hd",
        ...     voice_setting=voice,
        ...     audio_setting=audio
        ... )
        >>> save_audio_from_hex(result["data"]["audio"], "output.mp3")
    """
    if not voice_setting:
        voice_setting = VoiceSetting(voice_id="male-qn-qingse")
    
    if not audio_setting:
        audio_setting = AudioSetting()
    
    payload = {
        "model": model,
        "text": text,
        "stream": stream,
        "voice_setting": voice_setting.to_dict(),
        "audio_setting": audio_setting.to_dict(),
        "subtitle_enable": subtitle_enable,
        "output_format": output_format,
        "aigc_watermark": aigc_watermark,
    }
    
    if pronunciation_dict:
        payload["pronunciation_dict"] = pronunciation_dict
    
    if timber_weights:
        payload["timber_weights"] = timber_weights
    
    if language_boost:
        payload["language_boost"] = language_boost
    
    if voice_modify:
        payload["voice_modify"] = voice_modify
    
    response = make_request(
        method="POST",
        endpoint="t2a_v2",
        data=payload,
        timeout=timeout,
    )
    
    return parse_response(response)


def synthesize_speech_http_stream(
    text: str,
    model: str = "speech-2.6-hd",
    voice_setting: Optional[VoiceSetting] = None,
    audio_setting: Optional[AudioSetting] = None,
    **kwargs
) -> Generator[bytes, None, None]:
    """
    HTTP Streaming Text-to-Speech
    
    Args:
        text: Text to synthesize
        model: Model version
        voice_setting: Voice settings
        audio_setting: Audio settings
        **kwargs: Other parameters same as synthesize_speech_http
    
    Yields:
        Audio data chunks (bytes)
    
    Example:
        >>> voice = VoiceSetting(voice_id="female-shaonv")
        >>> chunks = []
        >>> for chunk in synthesize_speech_http_stream("This is a long text...", voice_setting=voice):
        ...     chunks.append(chunk)
        >>> audio_data = b"".join(chunks)
    """
    import requests
    
    if not voice_setting:
        voice_setting = VoiceSetting(voice_id="male-qn-qingse")
    
    if not audio_setting:
        audio_setting = AudioSetting()
    
    payload = {
        "model": model,
        "text": text,
        "stream": True,
        "voice_setting": voice_setting.to_dict(),
        "audio_setting": audio_setting.to_dict(),
    }
    
    # Merge other parameters
    for key in ["pronunciation_dict", "timber_weights", "language_boost", "voice_modify"]:
        if key in kwargs and kwargs[key]:
            payload[key] = kwargs[key]
    
    headers = get_headers()
    url = f"{MINIMAX_API_BASE}/t2a_v2"
    
    with requests.post(url, headers=headers, json=payload, stream=True, timeout=300) as response:
        response.raise_for_status()
        
        for line in response.iter_lines():
            if line:
                line_str = line.decode("utf-8")
                if line_str.startswith("data:"):
                    data = json.loads(line_str[5:].strip())
                    if "data" in data and "audio" in data["data"]:
                        audio_hex = data["data"]["audio"]
                        if audio_hex:
                            yield bytes.fromhex(audio_hex)


# ============================================================================
# WebSocket Synchronous Text-to-Speech
# ============================================================================

@dataclass
class WebSocketTTSConfig:
    """WebSocket TTS Configuration"""
    model: str = "speech-2.6-hd"
    voice_setting: VoiceSetting = field(default_factory=lambda: VoiceSetting(voice_id="male-qn-qingse"))
    audio_setting: AudioSetting = field(default_factory=AudioSetting)
    pronunciation_dict: Optional[Dict[str, List[str]]] = None
    language_boost: Optional[str] = None


class WebSocketTTSClient:
    """
    WebSocket TTS Client
    Supports streaming text segments and real-time audio reception
    
    Documentation: https://platform.minimaxi.com/docs/api-reference/speech-t2a-websocket
    
    Workflow:
    1. Connect to WebSocket
    2. Send task_start event
    3. After receiving task_started, send task_continue events (can be multiple)
    4. Send task_finish event to end the task
    5. Receive audio data until task_finished
    
    Example:
        >>> async def main():
        ...     config = WebSocketTTSConfig(
        ...         model="speech-2.6-hd",
        ...         voice_setting=VoiceSetting(voice_id="male-qn-qingse")
        ...     )
        ...     client = WebSocketTTSClient(config)
        ...     
        ...     audio_chunks = []
        ...     async for chunk in client.synthesize_stream(["Hello", "World"]):
        ...         audio_chunks.append(chunk)
        ...     
        ...     # Save audio
        ...     with open("output.mp3", "wb") as f:
        ...         f.write(b"".join(audio_chunks))
        >>> 
        >>> asyncio.run(main())
    """
    
    WS_URL = "wss://api.minimaxi.com/ws/v1/t2a_v2"
    
    def __init__(self, config: Optional[WebSocketTTSConfig] = None):
        self.config = config or WebSocketTTSConfig()
        self._ws = None
    
    async def connect(self) -> None:
        """Establish WebSocket connection"""
        headers = {"Authorization": f"Bearer {MINIMAX_VOICE_API_KEY}"}
        self._ws = await websockets.connect(
            self.WS_URL,
            extra_headers=headers,
        )
        
        # Wait for connection success event
        response = await self._ws.recv()
        data = json.loads(response)
        if data.get("event") != "connected_success":
            raise ConnectionError(f"WebSocket connection failed: {data}")
    
    async def close(self) -> None:
        """Close WebSocket connection"""
        if self._ws:
            await self._ws.close()
            self._ws = None
    
    async def _send_task_start(self) -> None:
        """Send task start event"""
        message = {
            "event": "task_start",
            "model": self.config.model,
            "voice_setting": self.config.voice_setting.to_dict(),
            "audio_setting": self.config.audio_setting.to_dict(),
        }
        
        if self.config.pronunciation_dict:
            message["pronunciation_dict"] = self.config.pronunciation_dict
        
        if self.config.language_boost:
            message["language_boost"] = self.config.language_boost
        
        await self._ws.send(json.dumps(message))
        
        # Wait for task_started event
        response = await self._ws.recv()
        data = json.loads(response)
        if data.get("event") != "task_started":
            raise RuntimeError(f"Task start failed: {data}")
    
    async def _send_task_continue(self, text: str) -> None:
        """Send text continue event"""
        message = {
            "event": "task_continue",
            "text": text,
        }
        await self._ws.send(json.dumps(message))
    
    async def _send_task_finish(self) -> None:
        """Send task finish event"""
        message = {"event": "task_finish"}
        await self._ws.send(json.dumps(message))
    
    async def synthesize_stream(
        self,
        text_segments: List[str],
        on_audio_chunk: Optional[Callable[[bytes], None]] = None,
    ) -> List[bytes]:
        """
        Streaming text-to-speech synthesis
        
        Args:
            text_segments: List of text segments
            on_audio_chunk: Optional callback function, called when audio chunk is received
        
        Returns:
            List of audio data chunks
        """
        try:
            await self.connect()
            await self._send_task_start()
            
            # Send all text segments
            for segment in text_segments:
                await self._send_task_continue(segment)
            
            # Send finish signal
            await self._send_task_finish()
            
            # Collect audio data
            audio_chunks = []
            while True:
                response = await self._ws.recv()
                data = json.loads(response)
                event = data.get("event")
                
                if event == "task_continued":
                    # Received audio data
                    audio_hex = data.get("data", {}).get("audio")
                    if audio_hex:
                        chunk = bytes.fromhex(audio_hex)
                        audio_chunks.append(chunk)
                        if on_audio_chunk:
                            on_audio_chunk(chunk)
                
                elif event == "task_finished":
                    break
                
                elif event == "task_failed":
                    error = data.get("data", {}).get("error_message", "Unknown error")
                    raise RuntimeError(f"Task failed: {error}")
            
            return audio_chunks
        
        finally:
            await self.close()
    
    async def __aenter__(self):
        await self.connect()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()


async def synthesize_speech_websocket(
    text_segments: List[str],
    model: str = "speech-2.6-hd",
    voice_setting: Optional[VoiceSetting] = None,
    audio_setting: Optional[AudioSetting] = None,
    **kwargs
) -> bytes:
    """
    WebSocket text-to-speech convenience function
    
    Args:
        text_segments: List of text segments
        model: Model version
        voice_setting: Voice settings
        audio_setting: Audio settings
        **kwargs: Other configuration parameters
    
    Returns:
        Complete audio data (bytes)
    
    Example:
        >>> import asyncio
        >>> audio = asyncio.run(synthesize_speech_websocket(
        ...     ["First segment", "Second segment"],
        ...     voice_setting=VoiceSetting(voice_id="female-shaonv")
        ... ))
        >>> with open("output.mp3", "wb") as f:
        ...     f.write(audio)
    """
    config = WebSocketTTSConfig(
        model=model,
        voice_setting=voice_setting or VoiceSetting(voice_id="male-qn-qingse"),
        audio_setting=audio_setting or AudioSetting(),
        pronunciation_dict=kwargs.get("pronunciation_dict"),
        language_boost=kwargs.get("language_boost"),
    )
    
    client = WebSocketTTSClient(config)
    chunks = await client.synthesize_stream(text_segments)
    return b"".join(chunks)


# ============================================================================
# Convenience Functions
# ============================================================================

def quick_tts(
    text: str,
    voice_id: str = "male-qn-qingse",
    output_path: Optional[str] = None,
    **kwargs
) -> bytes:
    """
    Quick text-to-speech convenience function
    
    Args:
        text: Text to synthesize
        voice_id: Voice ID
        output_path: Optional output file path. If provided, audio will be saved to this path.
        **kwargs: Other parameters passed to synthesize_speech_http
    
    Returns:
        bytes: Audio data as bytes. Also saves to output_path if specified.
    
    Example:
        >>> # Get audio bytes
        >>> audio = quick_tts("Hello world", voice_id="female-shaonv")
        >>> 
        >>> # Get audio bytes AND save to file
        >>> audio = quick_tts("Hello world", output_path="hello.mp3")
    """
    voice_setting = VoiceSetting(voice_id=voice_id)
    result = synthesize_speech_http(
        text=text,
        voice_setting=voice_setting,
        **kwargs
    )
    
    audio_hex = result.get("data", {}).get("audio", "")
    audio_bytes = bytes.fromhex(audio_hex)
    
    if output_path:
        with open(output_path, "wb") as f:
            f.write(audio_bytes)
    
    return audio_bytes
```

### scripts/utils.py

```python
"""
MiniMax Voice API - Common Utilities Module
Provides API configuration, authentication, and common helper functions
"""

import os
import requests
from typing import Optional, Dict, Any, Union
from dataclasses import dataclass


# API Configuration
MINIMAX_VOICE_API_KEY = os.getenv("MINIMAX_VOICE_API_KEY")
MINIMAX_API_BASE = os.getenv("MINIMAX_API_BASE", "https://api.minimaxi.com/v1")
MINIMAX_API_BASE_BACKUP = "https://api-bj.minimaxi.com/v1"

# Available Models
AVAILABLE_MODELS = [
    "speech-2.8-hd",  # Latest HD model, best voice similarity and tone detail (recommended for highest quality)
    "speech-2.8-turbo",  # Latest Turbo model, fast with excellent quality
    "speech-2.6-hd",  # HD model, excellent prosody and natural generation
    "speech-2.6-turbo",  # Turbo model, fast processing with good quality
    "speech-02-hd",  # HD model
    "speech-02-turbo",  # Fast model
    "speech-01-hd",  # Legacy HD model
    "speech-01-turbo",  # Legacy fast model
]

# Supported Audio Formats
AUDIO_FORMATS = ["mp3", "wav", "flac", "pcm"]

# Supported Languages
SUPPORTED_LANGUAGES = [
    "Chinese", "Chinese,Yue", "English", "Arabic", "Russian", "Spanish",
    "French", "Portuguese", "German", "Turkish", "Dutch", "Ukrainian",
    "Vietnamese", "Indonesian", "Japanese", "Italian", "Korean", "Thai",
    "Polish", "Romanian", "Greek", "Czech", "Finnish", "Hindi", "Bulgarian",
    "Danish", "Hebrew", "Malay", "Persian", "Slovak", "Swedish", "Croatian",
    "Filipino", "Hungarian", "Norwegian", "Slovenian", "Catalan", "Nynorsk",
    "Tamil", "Afrikaans", "auto"
]

# System Preset Voices
SYSTEM_VOICES = [
    "male-qn-qingse",      # Young male voice
    "male-qn-jingying",    # Elite male voice
    "male-qn-badao",       # Dominant male voice
    "male-qn-daxuesheng",  # College student male voice
    "female-shaonv",       # Young female voice
    "female-yujie",        # Mature female voice
    "female-chengshu",     # Mature/sophisticated female voice
    "female-tianmei",      # Sweet female voice
    "presenter_male",      # Male presenter
    "presenter_female",    # Female presenter
    "audiobook_male_1",    # Audiobook male voice 1
    "audiobook_male_2",    # Audiobook male voice 2
    "audiobook_female_1",  # Audiobook female voice 1
    "audiobook_female_2",  # Audiobook female voice 2
]


@dataclass
class VoiceSetting:
    """
    Voice setting parameters.

    Args:
        voice_id: Voice ID (e.g., "male-qn-qingse", "female-shaonv")
        speed: Speech speed 0.5-2.0 (default: 1.0)
        volume: Volume 0.1-10.0 (default: 1.0)
        pitch: Pitch adjustment -12 to 12 (default: 0)
        emotion: Emotion tag (happy, sad, angry, fearful, disgusted, surprised, calm, fluent, whisper)
                  - For speech-2.8-hd/turbo: automatic emotion matching (recommended)
                  - For speech-2.6-hd/turbo: supports all 9 emotions
                  - For older models: supports happy, sad, angry, fearful, disgusted, surprised, calm
    """
    voice_id: str
    speed: float = 1.0       # Speed 0.5-2.0
    volume: float = 1.0      # Volume 0.1-10
    pitch: int = 0           # Pitch -12 to 12
    emotion: Optional[str] = None  # Emotion tag

    def __post_init__(self):
        # Validate emotion if provided
        # Note: fluent and whisper only work with speech-2.6-hd/turbo
        valid_emotions = {"happy", "sad", "angry", "fearful", "disgusted", "surprised", "calm", "fluent", "whisper"}
        if self.emotion and self.emotion not in valid_emotions:
            raise ValueError(
                f"Invalid emotion '{self.emotion}'. Must be one of: {', '.join(sorted(valid_emotions))}"
            )

    def to_dict(self) -> Dict[str, Any]:
        result = {
            "voice_id": self.voice_id,
            "speed": self.speed,
            "vol": self.volume,  # API expects 'vol'
            "pitch": self.pitch,
        }
        if self.emotion:
            result["emotion"] = self.emotion
        return result


@dataclass
class AudioSetting:
    """Audio setting parameters"""
    sample_rate: int = 32000   # Sample rate: 16000, 24000, 32000
    bitrate: int = 128000      # Bitrate: 64000, 128000, 192000
    format: str = "mp3"        # Format: mp3, wav, flac, pcm
    channel: int = 1           # Channel: 1(mono), 2(stereo)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "sample_rate": self.sample_rate,
            "bitrate": self.bitrate,
            "format": self.format,
            "channel": self.channel,
        }


def get_headers(content_type: str = "application/json") -> Dict[str, str]:
    """Get request headers"""
    if not MINIMAX_VOICE_API_KEY:
        raise ValueError("MINIMAX_VOICE_API_KEY environment variable is not set")
    
    return {
        "Authorization": f"Bearer {MINIMAX_VOICE_API_KEY}",
        "Content-Type": content_type,
        "Accept-Encoding": "gzip, deflate",  # Avoid brotli which can cause decode errors
    }


def make_request(
    method: str,
    endpoint: str,
    data: Optional[Dict] = None,
    files: Optional[Dict] = None,
    params: Optional[Dict] = None,
    timeout: int = 120,
    use_backup: bool = False
) -> Dict[str, Any]:
    """
    Generic API request method
    
    Args:
        method: HTTP method (GET, POST, etc.)
        endpoint: API endpoint path
        data: Request body data (JSON)
        files: File upload data
        params: URL query parameters
        timeout: Request timeout in seconds
        use_backup: Whether to use backup API address
    
    Returns:
        JSON response from API
    
    Raises:
        requests.exceptions.RequestException: Request failed
    """
    base_url = MINIMAX_API_BASE_BACKUP if use_backup else MINIMAX_API_BASE
    url = f"{base_url}/{endpoint.lstrip('/')}"
    
    if files:
        headers = {
            "Authorization": f"Bearer {MINIMAX_VOICE_API_KEY}",
            "Accept-Encoding": "gzip, deflate",  # Avoid brotli decode errors
        }
    else:
        headers = get_headers()
    
    response = requests.request(
        method=method,
        url=url,
        headers=headers,
        json=data if not files else None,
        data=data if files else None,
        files=files,
        params=params,
        timeout=timeout,
    )
    
    response.raise_for_status()
    return response.json()


def parse_response(response: Dict[str, Any]) -> Dict[str, Any]:
    """
    Parse API response and check status code
    
    Args:
        response: API response data
    
    Returns:
        Processed response data
    
    Raises:
        ValueError: API returned error status
    """
    base_resp = response.get("base_resp", {})
    status_code = base_resp.get("status_code", 0)
    
    if status_code != 0:
        status_msg = base_resp.get("status_msg", "Unknown error")
        raise ValueError(f"API Error [{status_code}]: {status_msg}")
    
    return response


def save_audio_from_hex(hex_data: str, output_path: str) -> str:
    """
    Save hex-encoded audio data to file
    
    Args:
        hex_data: Hex-encoded audio data
        output_path: Output file path
    
    Returns:
        Saved file path
    """
    audio_bytes = bytes.fromhex(hex_data)
    with open(output_path, "wb") as f:
        f.write(audio_bytes)
    return output_path


def download_audio_from_url(url: str, output_path: str, timeout: int = 60) -> str:
    """
    Download audio file from URL
    
    Args:
        url: Audio file URL
        output_path: Output file path
        timeout: Download timeout in seconds
    
    Returns:
        Saved file path
    """
    response = requests.get(url, timeout=timeout)
    response.raise_for_status()
    
    with open(output_path, "wb") as f:
        f.write(response.content)
    
    return output_path


def validate_voice_id(voice_id: str) -> bool:
    """
    Validate voice_id format
    Rules: 8-256 characters, starts with letter, can contain letters, numbers, -, _, 
           cannot end with - or _
    
    Args:
        voice_id: The voice_id to validate
    
    Returns:
        Whether valid
    """
    import re
    if not voice_id or len(voice_id) < 8 or len(voice_id) > 256:
        return False
    
    pattern = r'^[a-zA-Z][a-zA-Z0-9_-]*[a-zA-Z0-9]$'
    return bool(re.match(pattern, voice_id))


def format_pause_marker(seconds: float) -> str:
    """
    Generate pause marker
    
    Args:
        seconds: Pause duration in seconds, range 0.01-99.99
    
    Returns:
        Pause marker string <#x#>
    """
    if seconds < 0.01 or seconds > 99.99:
        raise ValueError("Pause duration must be between 0.01 and 99.99 seconds")
    
    return f"<#{seconds:.2f}#>"
```

### scripts/voice_clone.py

```python
"""
MiniMax Voice API - Voice Cloning Module
Supports cloning voices from audio samples

Documentation:
- Upload Clone Audio: https://platform.minimaxi.com/docs/api-reference/voice-cloning-uploadcloneaudio
- Upload Prompt Audio: https://platform.minimaxi.com/docs/api-reference/voice-cloning-uploadprompt
- Clone API: https://platform.minimaxi.com/docs/api-reference/voice-cloning-clone
"""

import os
from typing import Optional, Dict, Any, List
from dataclasses import dataclass

from utils import (
    VoiceSetting,
    AudioSetting,
    make_request,
    parse_response,
    save_audio_from_hex,
    validate_voice_id,
    MINIMAX_VOICE_API_KEY,
    MINIMAX_API_BASE,
)


@dataclass
class ClonePrompt:
    """
    Clone prompt configuration
    Used to improve voice cloning similarity
    """
    prompt_audio_file_id: str  # Prompt audio file_id, duration must be <8 seconds
    prompt_text: str           # Transcript of the prompt audio

    def to_dict(self) -> Dict[str, str]:
        return {
            "prompt_audio": self.prompt_audio_file_id,
            "prompt_text": self.prompt_text,
        }


# ============================================================================
# File Upload
# ============================================================================

def upload_clone_audio(
    file_path: str,
    timeout: int = 120,
) -> str:
    """
    Upload source audio file for cloning
    
    File requirements:
    - Format: mp3, wav, m4a
    - Duration: 10 seconds ~ 5 minutes
    - Size: Max 20MB
    - Quality: Recommended no background noise, single speaker clear voice
    
    Args:
        file_path: Audio file path
        timeout: Upload timeout in seconds
    
    Returns:
        file_id: File ID for subsequent cloning operations
    
    Example:
        >>> file_id = upload_clone_audio("my_voice_sample.mp3")
        >>> print(f"File ID: {file_id}")
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    file_size = os.path.getsize(file_path)
    if file_size > 20 * 1024 * 1024:  # 20MB
        raise ValueError("File size exceeds 20MB limit")
    
    import requests
    
    url = f"{MINIMAX_API_BASE}/files/upload"
    headers = {"Authorization": f"Bearer {MINIMAX_VOICE_API_KEY}"}
    
    with open(file_path, "rb") as f:
        files = {"file": (os.path.basename(file_path), f)}
        data = {"purpose": "voice_clone"}
        
        response = requests.post(
            url,
            headers=headers,
            files=files,
            data=data,
            timeout=timeout,
        )
    
    response.raise_for_status()
    result = parse_response(response.json())
    
    return result.get("file", {}).get("file_id")


def upload_prompt_audio(
    file_path: str,
    timeout: int = 60,
) -> str:
    """
    Upload prompt audio sample
    
    Prompt audio provides more precise voice reference to improve cloning similarity.
    
    File requirements:
    - Format: mp3, wav, m4a
    - Duration: Max 8 seconds
    - Quality: Clear, no noise
    
    Args:
        file_path: Prompt audio file path
        timeout: Upload timeout in seconds
    
    Returns:
        file_id: File ID for ClonePrompt configuration
    
    Example:
        >>> prompt_file_id = upload_prompt_audio("short_sample.mp3")
        >>> clone_prompt = ClonePrompt(
        ...     prompt_audio_file_id=prompt_file_id,
        ...     prompt_text="This is the transcript of the sample audio"
        ... )
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    import requests
    
    url = f"{MINIMAX_API_BASE}/files/upload"
    headers = {"Authorization": f"Bearer {MINIMAX_VOICE_API_KEY}"}
    
    with open(file_path, "rb") as f:
        files = {"file": (os.path.basename(file_path), f)}
        data = {"purpose": "prompt_audio"}
        
        response = requests.post(
            url,
            headers=headers,
            files=files,
            data=data,
            timeout=timeout,
        )
    
    response.raise_for_status()
    result = parse_response(response.json())
    
    return result.get("file", {}).get("file_id")


# ============================================================================
# Voice Cloning
# ============================================================================

def clone_voice(
    file_id: str,
    voice_id: str,
    clone_prompt: Optional[ClonePrompt] = None,
    preview_text: Optional[str] = None,
    preview_model: str = "speech-2.6-hd",
    need_noise_reduction: bool = False,
    need_volume_normalization: bool = False,
    language_boost: Optional[str] = None,
    aigc_watermark: bool = False,
    timeout: int = 120,
) -> Dict[str, Any]:
    """
    Execute voice cloning
    
    Clone uploaded audio file into a new voice. The generated voice_id can be used 
    with text-to-speech APIs.
    
    Note:
    - Cloned voices are temporary and must be used with TTS API within 7 days to be permanently saved
    - voice_id must be unique and cannot duplicate existing voice IDs
    
    Args:
        file_id: Clone source audio file_id (from upload_clone_audio)
        voice_id: Custom ID for the new voice (8-256 chars, starts with letter, can contain letters/numbers/-/_)
        clone_prompt: Optional clone prompt config to improve similarity
        preview_text: Preview text to generate demo audio (max 1000 chars)
        preview_model: Model for preview audio generation
        need_noise_reduction: Whether to apply noise reduction to source audio
        need_volume_normalization: Whether to apply volume normalization to source audio
        language_boost: Language boost setting
        aigc_watermark: Whether to add audio rhythm identifier
        timeout: Request timeout in seconds
    
    Returns:
        API response containing:
        - voice_id: Cloned voice ID
        - demo_audio: Preview audio (hex-encoded), only returned when preview_text is provided
        - extra_info: Additional information
        - base_resp: Status information
    
    Example:
        >>> # Upload audio
        >>> file_id = upload_clone_audio("my_voice.mp3")
        >>> 
        >>> # Optional: Upload prompt audio
        >>> prompt_file_id = upload_prompt_audio("short_sample.mp3")
        >>> clone_prompt = ClonePrompt(
        ...     prompt_audio_file_id=prompt_file_id,
        ...     prompt_text="This is the sample audio content"
        ... )
        >>> 
        >>> # Execute cloning
        >>> result = clone_voice(
        ...     file_id=file_id,
        ...     voice_id="my-custom-voice-001",
        ...     clone_prompt=clone_prompt,
        ...     preview_text="Hello, this is the cloned voice",
        ... )
        >>> 
        >>> # Save preview audio
        >>> if result.get("demo_audio"):
        ...     save_audio_from_hex(result["demo_audio"], "preview.mp3")
    """
    # Validate voice_id format
    if not validate_voice_id(voice_id):
        raise ValueError(
            "Invalid voice_id format. Requirements: 8-256 characters, "
            "starts with letter, can contain letters, numbers, -, _, "
            "cannot end with - or _"
        )
    
    payload = {
        "file_id": file_id,
        "voice_id": voice_id,
        "need_noise_reduction": need_noise_reduction,
        "need_volume_normalization": need_volume_normalization,
        "aigc_watermark": aigc_watermark,
    }
    
    if clone_prompt:
        payload["clone_prompt"] = clone_prompt.to_dict()
    
    if preview_text:
        if len(preview_text) > 1000:
            raise ValueError("Preview text max 1000 characters")
        payload["text"] = preview_text
        payload["model"] = preview_model
    
    if language_boost:
        payload["language_boost"] = language_boost
    
    response = make_request(
        method="POST",
        endpoint="voice_clone",
        data=payload,
        timeout=timeout,
    )
    
    return parse_response(response)


# ============================================================================
# Convenience Functions
# ============================================================================

def quick_clone_voice(
    audio_path: str,
    voice_id: str,
    preview_text: Optional[str] = None,
    output_preview_path: Optional[str] = None,
    noise_reduction: bool = True,
    volume_normalize: bool = True,
) -> Dict[str, Any]:
    """
    Quick voice cloning convenience function
    
    One-stop completion of audio upload and cloning operations.
    
    Args:
        audio_path: Source audio file path
        voice_id: Custom ID for new voice
        preview_text: Optional preview text
        output_preview_path: Optional preview audio save path
        noise_reduction: Whether to apply noise reduction
        volume_normalize: Whether to apply volume normalization
    
    Returns:
        Clone result dictionary containing voice_id and other info
    
    Example:
        >>> result = quick_clone_voice(
        ...     audio_path="speaker_sample.mp3",
        ...     voice_id="my-voice-clone",
        ...     preview_text="Test clone effect",
        ...     output_preview_path="clone_preview.mp3",
        ... )
        >>> print(f"Clone complete! Voice ID: {result['voice_id']}")
    """
    print(f"Uploading audio file: {audio_path}")
    file_id = upload_clone_audio(audio_path)
    print(f"Upload successful, File ID: {file_id}")
    
    print(f"Cloning voice...")
    result = clone_voice(
        file_id=file_id,
        voice_id=voice_id,
        preview_text=preview_text,
        need_noise_reduction=noise_reduction,
        need_volume_normalization=volume_normalize,
    )
    
    print(f"Clone successful! Voice ID: {voice_id}")
    
    # Save preview audio
    if output_preview_path and result.get("demo_audio"):
        save_audio_from_hex(result["demo_audio"], output_preview_path)
        result["preview_path"] = output_preview_path
        print(f"Preview audio saved to: {output_preview_path}")
    
    return result


def clone_voice_with_prompt(
    source_audio_path: str,
    prompt_audio_path: str,
    prompt_text: str,
    voice_id: str,
    preview_text: Optional[str] = None,
    output_preview_path: Optional[str] = None,
    **kwargs
) -> Dict[str, Any]:
    """
    High-quality voice cloning with prompt audio
    
    Providing additional prompt audio and corresponding text can significantly 
    improve cloning similarity.
    
    Args:
        source_audio_path: Clone source audio file path (10s~5min)
        prompt_audio_path: Prompt audio file path (<8s)
        prompt_text: Transcript of prompt audio
        voice_id: Custom ID for new voice
        preview_text: Optional preview text
        output_preview_path: Optional preview audio save path
        **kwargs: Other parameters passed to clone_voice
    
    Returns:
        Clone result dictionary
    
    Example:
        >>> result = clone_voice_with_prompt(
        ...     source_audio_path="full_sample.mp3",
        ...     prompt_audio_path="short_clip.mp3",
        ...     prompt_text="This is the short clip transcript",
        ...     voice_id="high-quality-clone",
        ...     preview_text="Test high-quality clone effect",
        ... )
    """
    # Upload source audio
    print("Uploading source audio...")
    source_file_id = upload_clone_audio(source_audio_path)
    
    # Upload prompt audio
    print("Uploading prompt audio...")
    prompt_file_id = upload_prompt_audio(prompt_audio_path)
    
    # Build ClonePrompt
    clone_prompt = ClonePrompt(
        prompt_audio_file_id=prompt_file_id,
        prompt_text=prompt_text,
    )
    
    # Execute cloning
    print("Executing voice cloning...")
    result = clone_voice(
        file_id=source_file_id,
        voice_id=voice_id,
        clone_prompt=clone_prompt,
        preview_text=preview_text,
        **kwargs
    )
    
    print(f"Clone successful! Voice ID: {voice_id}")
    
    # Save preview audio
    if output_preview_path and result.get("demo_audio"):
        save_audio_from_hex(result["demo_audio"], output_preview_path)
        result["preview_path"] = output_preview_path
        print(f"Preview audio saved to: {output_preview_path}")
    
    return result
```

### scripts/voice_design.py

```python
"""
MiniMax Voice API - Voice Design Module
Create custom voices through text descriptions

Documentation:
- https://platform.minimaxi.com/docs/api-reference/voice-design-design
"""

from typing import Optional, Dict, Any

from utils import (
    make_request,
    parse_response,
    save_audio_from_hex,
    validate_voice_id,
)


def design_voice(
    prompt: str,
    preview_text: str,
    voice_id: Optional[str] = None,
    model: str = "speech-02-hd",
    aigc_watermark: bool = False,
    timeout: int = 120,
) -> Dict[str, Any]:
    """
    Design new voice through text description
    
    Use natural language to describe desired voice characteristics. AI will generate 
    a matching voice based on the description. The generated voice can be used for 
    subsequent text-to-speech synthesis.
    
    Args:
        prompt: Voice description text, describe voice characteristics in detail
            Example: "A gentle young female voice with soft, sweet tones, suitable for bedtime stories"
            Recommended to include: gender, age group, voice characteristics, emotional tone, use case, etc.
        preview_text: Text for generating trial audio
        voice_id: Optional custom voice ID, auto-generated if not provided
            Rules: 8-256 chars, starts with letter, can contain letters/numbers/-/_
        model: Model version, recommended speech-02-hd
        aigc_watermark: Whether to add rhythm identifier to trial audio
        timeout: Request timeout in seconds
    
    Returns:
        API response containing:
        - voice_id: Generated voice ID
        - trial_audio: Trial audio (hex-encoded)
        - extra_info: Additional information
        - trace_id: Session ID
    
    Note:
    - Designed voices are temporary and must be used with TTS API within 7 days to be permanently saved
    - Trial audio incurs charges
    
    Example:
        >>> result = design_voice(
        ...     prompt="A deep, resonant middle-aged male voice, suitable for news broadcasting",
        ...     preview_text="Welcome to today's news program",
        ... )
        >>> 
        >>> voice_id = result["voice_id"]
        >>> print(f"Generated voice ID: {voice_id}")
        >>> 
        >>> # Save trial audio
        >>> save_audio_from_hex(result["trial_audio"], "trial.mp3")
    """
    # Validate custom voice_id
    if voice_id and not validate_voice_id(voice_id):
        raise ValueError(
            "Invalid voice_id format. Requirements: 8-256 characters, "
            "starts with letter, can contain letters, numbers, -, _, "
            "cannot end with - or _"
        )
    
    payload = {
        "prompt": prompt,
        "preview_text": preview_text,
        "model": model,
        "aigc_watermark": aigc_watermark,
    }
    
    if voice_id:
        payload["voice_id"] = voice_id
    
    response = make_request(
        method="POST",
        endpoint="voice_design",
        data=payload,
        timeout=timeout,
    )
    
    return parse_response(response)


# ============================================================================
# Convenience Functions
# ============================================================================

def quick_design_voice(
    prompt: str,
    preview_text: str,
    output_path: Optional[str] = None,
    voice_id: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Quick voice design convenience function
    
    Args:
        prompt: Voice description
        preview_text: Trial text
        output_path: Optional trial audio save path
        voice_id: Optional custom voice ID
    
    Returns:
        Design result containing voice_id and other info
    
    Example:
        >>> result = quick_design_voice(
        ...     prompt="Energetic young female voice, full of vitality",
        ...     preview_text="Hello everyone, nice to meet you!",
        ...     output_path="trial.mp3",
        ... )
        >>> print(f"Voice ID: {result['voice_id']}")
    """
    result = design_voice(
        prompt=prompt,
        preview_text=preview_text,
        voice_id=voice_id,
    )
    
    # Save trial audio
    if output_path and result.get("trial_audio"):
        save_audio_from_hex(result["trial_audio"], output_path)
        result["output_path"] = output_path
        print(f"Trial audio saved to: {output_path}")
    
    print(f"Voice design successful! Voice ID: {result.get('voice_id')}")
    return result


# ============================================================================
# Common Voice Description Templates
# ============================================================================

VOICE_PROMPT_TEMPLATES = {
    # Male voice templates
    "male_news_anchor": "A deep, authoritative middle-aged male voice with clear articulation, moderate pace, professional and trustworthy, suitable for news broadcasting and documentary narration",
    "male_audiobook": "A warm, refined middle-aged male voice, deep and emotionally compelling, unhurried narration style, suitable for audiobook reading",
    "male_youth": "A bright, cheerful young male voice, full of energy and enthusiasm, natural and lively tone, suitable for variety show dubbing and youth content",
    "male_business": "A mature, composed business male voice, professional and reliable, confident and poised tone, suitable for corporate promotion and business scenarios",
    
    # Female voice templates
    "female_gentle": "A gentle, sweet young female voice, soft and friendly tone, natural like a girl next door, suitable for assistants and customer service",
    "female_narrator": "An elegant, sophisticated mature female voice, clear and pleasant, fluent and natural expression, suitable for audiobooks and course explanations",
    "female_lively": "A vivacious, playful young female voice, full of youthful energy, lively and interesting tone, suitable for animation dubbing and children's content",
    "female_professional": "A capable, professional working woman's voice, confident and poised, standard pronunciation, suitable for news broadcasting and business scenarios",
    
    # Special styles
    "storyteller": "A kind, warm storytelling voice, slow and gentle pace, like an elder sharing stories, suitable for bedtime stories and children's content",
    "emotional": "An emotionally expressive performance voice, capable of expressing joy, anger, sadness and other emotions, dramatic tension, suitable for audiobooks and radio dramas",
    "asmr_style": "A soft, soothing ASMR-style voice, lower volume with noticeable breathing, creates relaxing and pleasant feelings",
}


def design_voice_from_template(
    template_key: str,
    preview_text: str,
    voice_id: Optional[str] = None,
    output_path: Optional[str] = None,
    custom_modifier: str = "",
) -> Dict[str, Any]:
    """
    Design voice using preset templates
    
    Args:
        template_key: Template key, see VOICE_PROMPT_TEMPLATES for options
        preview_text: Trial text
        voice_id: Optional custom voice ID
        output_path: Optional trial audio save path
        custom_modifier: Optional additional description, appended to template
    
    Returns:
        Design result
    
    Available templates:
        - male_news_anchor: News anchor male voice
        - male_audiobook: Audiobook male voice
        - male_youth: Youth male voice
        - male_business: Business male voice
        - female_gentle: Gentle female voice
        - female_narrator: Narrator female voice
        - female_lively: Lively female voice
        - female_professional: Professional female voice
        - storyteller: Storytelling voice
        - emotional: Emotional performance voice
        - asmr_style: ASMR style voice
    
    Example:
        >>> result = design_voice_from_template(
        ...     template_key="female_gentle",
        ...     preview_text="Hello, how can I help you?",
        ...     custom_modifier="with a slight southern accent",
        ...     output_path="gentle_voice.mp3",
        ... )
    """
    if template_key not in VOICE_PROMPT_TEMPLATES:
        available = ", ".join(VOICE_PROMPT_TEMPLATES.keys())
        raise ValueError(f"Unknown template: {template_key}. Available templates: {available}")
    
    prompt = VOICE_PROMPT_TEMPLATES[template_key]
    if custom_modifier:
        prompt = f"{prompt}. {custom_modifier}"
    
    return quick_design_voice(
        prompt=prompt,
        preview_text=preview_text,
        voice_id=voice_id,
        output_path=output_path,
    )


def list_voice_templates() -> Dict[str, str]:
    """
    List all available voice description templates
    
    Returns:
        Template dictionary {template_name: description}
    """
    return VOICE_PROMPT_TEMPLATES.copy()
```

### scripts/voice_management.py

```python
"""
MiniMax Voice API - Voice Management Module
Manage system voices and custom voices (cloned/designed)

Documentation:
- Get Voices: https://platform.minimaxi.com/docs/api-reference/voice-management-get
- Delete Voice: https://platform.minimaxi.com/docs/api-reference/voice-management-delete
"""

from typing import Optional, Dict, Any, List
from enum import Enum

from utils import (
    make_request,
    parse_response,
    SYSTEM_VOICES,
)


class VoiceType(Enum):
    """Voice type"""
    SYSTEM = "system"                    # System preset voices
    VOICE_CLONING = "voice_cloning"      # Cloned voices
    VOICE_GENERATION = "voice_generation"  # Designed/generated voices
    ALL = "all"                          # All types


# ============================================================================
# Get Voice Information
# ============================================================================

def get_voices(
    voice_type: VoiceType = VoiceType.ALL,
    timeout: int = 30,
) -> Dict[str, Any]:
    """
    Get available voice list
    
    Args:
        voice_type: Voice type filter
            - VoiceType.SYSTEM: System preset voices only
            - VoiceType.VOICE_CLONING: Cloned voices only
            - VoiceType.VOICE_GENERATION: Designed voices only
            - VoiceType.ALL: All types
        timeout: Request timeout in seconds
    
    Returns:
        API response containing:
        - system_voice: System voice list (if requested)
        - voice_cloning: Cloned voice list (if requested)
        - voice_generation: Designed voice list (if requested)
    
    Example:
        >>> # Get all voices
        >>> result = get_voices(VoiceType.ALL)
        >>> 
        >>> # View system voices
        >>> for voice in result.get("system_voice", []):
        ...     print(f"ID: {voice['voice_id']}, Name: {voice['name']}")
        >>> 
        >>> # Get only cloned voices
        >>> my_clones = get_voices(VoiceType.VOICE_CLONING)
    """
    payload = {
        "voice_type": voice_type.value,
    }
    
    response = make_request(
        method="POST",
        endpoint="get_voice",
        data=payload,
        timeout=timeout,
    )
    
    return parse_response(response)


def get_system_voices() -> List[Dict[str, Any]]:
    """
    Get system preset voice list
    
    Returns:
        System voice list, each voice contains:
        - voice_id: Voice ID
        - name: Voice name
        - description: Voice description
    
    Example:
        >>> voices = get_system_voices()
        >>> for v in voices:
        ...     print(f"{v['voice_id']}: {v.get('name', 'N/A')}")
    """
    result = get_voices(VoiceType.SYSTEM)
    return result.get("system_voice", [])


def get_cloned_voices() -> List[Dict[str, Any]]:
    """
    Get user's cloned voice list
    
    Returns:
        Cloned voice list, each voice contains:
        - voice_id: Voice ID
        - created_time: Creation time
        - status: Status
    
    Example:
        >>> voices = get_cloned_voices()
        >>> for v in voices:
        ...     print(f"{v['voice_id']} (created at {v.get('created_time', 'N/A')})")
    """
    result = get_voices(VoiceType.VOICE_CLONING)
    return result.get("voice_cloning", [])


def get_designed_voices() -> List[Dict[str, Any]]:
    """
    Get user's designed voice list
    
    Returns:
        Designed voice list, each voice contains:
        - voice_id: Voice ID
        - created_time: Creation time
        - status: Status
    
    Example:
        >>> voices = get_designed_voices()
        >>> for v in voices:
        ...     print(f"{v['voice_id']} (created at {v.get('created_time', 'N/A')})")
    """
    result = get_voices(VoiceType.VOICE_GENERATION)
    return result.get("voice_generation", [])


def get_all_custom_voices() -> Dict[str, List[Dict[str, Any]]]:
    """
    Get all custom voices (cloned + designed)
    
    Returns:
        Dictionary containing cloned and designed lists
    
    Example:
        >>> custom = get_all_custom_voices()
        >>> print(f"Cloned voices count: {len(custom['cloned'])}")
        >>> print(f"Designed voices count: {len(custom['designed'])}")
    """
    result = get_voices(VoiceType.ALL)
    return {
        "cloned": result.get("voice_cloning", []),
        "designed": result.get("voice_generation", []),
    }


# ============================================================================
# Delete Voice
# ============================================================================

def delete_voice(
    voice_id: str,
    voice_type: VoiceType,
    timeout: int = 30,
) -> Dict[str, Any]:
    """
    Delete custom voice
    
    Note: Can only delete user's own cloned or designed voices, cannot delete system voices
    
    Args:
        voice_id: Voice ID to delete
        voice_type: Voice type
            - VoiceType.VOICE_CLONING: Delete cloned voice
            - VoiceType.VOICE_GENERATION: Delete designed voice
        timeout: Request timeout in seconds
    
    Returns:
        API response containing:
        - voice_id: Deleted voice ID
        - created_time: Voice creation time
        - base_resp: Status information
    
    Raises:
        ValueError: Attempting to delete system voice
    
    Example:
        >>> # Delete cloned voice
        >>> result = delete_voice("my-cloned-voice", VoiceType.VOICE_CLONING)
        >>> print(f"Deleted voice: {result['voice_id']}")
        >>> 
        >>> # Delete designed voice
        >>> result = delete_voice("my-designed-voice", VoiceType.VOICE_GENERATION)
    """
    if voice_type == VoiceType.SYSTEM:
        raise ValueError("Cannot delete system voices")
    
    if voice_type == VoiceType.ALL:
        raise ValueError("Must specify concrete voice type for deletion: VOICE_CLONING or VOICE_GENERATION")
    
    payload = {
        "voice_id": voice_id,
        "voice_type": voice_type.value,
    }
    
    response = make_request(
        method="POST",
        endpoint="delete_voice",
        data=payload,
        timeout=timeout,
    )
    
    return parse_response(response)


def delete_cloned_voice(voice_id: str) -> Dict[str, Any]:
    """
    Delete cloned voice convenience function
    
    Args:
        voice_id: Cloned voice ID
    
    Returns:
        Delete result
    
    Example:
        >>> delete_cloned_voice("my-cloned-voice-001")
    """
    return delete_voice(voice_id, VoiceType.VOICE_CLONING)


def delete_designed_voice(voice_id: str) -> Dict[str, Any]:
    """
    Delete designed voice convenience function
    
    Args:
        voice_id: Designed voice ID
    
    Returns:
        Delete result
    
    Example:
        >>> delete_designed_voice("my-designed-voice-001")
    """
    return delete_voice(voice_id, VoiceType.VOICE_GENERATION)


# ============================================================================
# Utility Functions
# ============================================================================

def list_all_voices(show_details: bool = True) -> None:
    """
    Print all available voice information
    
    Args:
        show_details: Whether to show detailed information
    
    Example:
        >>> list_all_voices()
    """
    result = get_voices(VoiceType.ALL)
    
    # System voices
    system_voices = result.get("system_voice", [])
    print(f"\nSystem Preset Voices ({len(system_voices)} total):")
    print("-" * 50)
    for voice in system_voices:
        voice_id = voice.get("voice_id", "N/A")
        name = voice.get("name", "")
        desc = voice.get("description", "")
        if show_details:
            print(f"  {voice_id}")
            if name:
                print(f"    Name: {name}")
            if desc:
                print(f"    Description: {desc[:50]}...")
        else:
            print(f"  {voice_id} - {name}")
    
    # Cloned voices
    cloned_voices = result.get("voice_cloning", [])
    print(f"\nCloned Voices ({len(cloned_voices)} total):")
    print("-" * 50)
    if cloned_voices:
        for voice in cloned_voices:
            voice_id = voice.get("voice_id", "N/A")
            created = voice.get("created_time", "N/A")
            print(f"  {voice_id} (created at {created})")
    else:
        print("  (none)")
    
    # Designed voices
    designed_voices = result.get("voice_generation", [])
    print(f"\nDesigned Voices ({len(designed_voices)} total):")
    print("-" * 50)
    if designed_voices:
        for voice in designed_voices:
            voice_id = voice.get("voice_id", "N/A")
            created = voice.get("created_time", "N/A")
            print(f"  {voice_id} (created at {created})")
    else:
        print("  (none)")


def voice_exists(voice_id: str) -> bool:
    """
    Check if voice exists
    
    Args:
        voice_id: Voice ID to check
    
    Returns:
        Whether exists
    
    Example:
        >>> if voice_exists("my-voice"):
        ...     print("Voice exists")
    """
    result = get_voices(VoiceType.ALL)
    
    # Check system voices
    for voice in result.get("system_voice", []):
        if voice.get("voice_id") == voice_id:
            return True
    
    # Check cloned voices
    for voice in result.get("voice_cloning", []):
        if voice.get("voice_id") == voice_id:
            return True
    
    # Check designed voices
    for voice in result.get("voice_generation", []):
        if voice.get("voice_id") == voice_id:
            return True
    
    return False


def get_voice_info(voice_id: str) -> Optional[Dict[str, Any]]:
    """
    Get detailed information for specified voice
    
    Args:
        voice_id: Voice ID
    
    Returns:
        Voice info dictionary, None if not found
    
    Example:
        >>> info = get_voice_info("male-qn-qingse")
        >>> if info:
        ...     print(f"Type: {info['type']}")
        ...     print(f"Name: {info.get('name', 'N/A')}")
    """
    result = get_voices(VoiceType.ALL)
    
    # Search system voices
    for voice in result.get("system_voice", []):
        if voice.get("voice_id") == voice_id:
            return {**voice, "type": "system"}
    
    # Search cloned voices
    for voice in result.get("voice_cloning", []):
        if voice.get("voice_id") == voice_id:
            return {**voice, "type": "cloned"}
    
    # Search designed voices
    for voice in result.get("voice_generation", []):
        if voice.get("voice_id") == voice_id:
            return {**voice, "type": "designed"}
    
    return None


def cleanup_unused_voices(dry_run: bool = True) -> List[str]:
    """
    Clean up unused custom voices
    
    Warning: This will delete all cloned and designed voices, use with caution
    
    Args:
        dry_run: If True, only shows voices to be deleted without actually deleting
    
    Returns:
        List of deleted (or to be deleted) voice IDs
    
    Example:
        >>> # Preview first
        >>> to_delete = cleanup_unused_voices(dry_run=True)
        >>> print(f"Will delete {len(to_delete)} voices")
        >>> 
        >>> # Confirm and actually delete
        >>> cleanup_unused_voices(dry_run=False)
    """
    deleted_ids = []
    
    # Get all custom voices
    result = get_voices(VoiceType.ALL)
    
    cloned = result.get("voice_cloning", [])
    designed = result.get("voice_generation", [])
    
    if dry_run:
        print("=== Preview Mode (no actual deletion) ===")
    else:
        print("=== Deleting Voices ===")
    
    # Delete cloned voices
    for voice in cloned:
        voice_id = voice.get("voice_id")
        if voice_id:
            if dry_run:
                print(f"  [Preview] Will delete cloned voice: {voice_id}")
            else:
                try:
                    delete_cloned_voice(voice_id)
                    print(f"  [Deleted] Cloned voice: {voice_id}")
                except Exception as e:
                    print(f"  [Failed] Cloned voice {voice_id}: {e}")
                    continue
            deleted_ids.append(voice_id)
    
    # Delete designed voices
    for voice in designed:
        voice_id = voice.get("voice_id")
        if voice_id:
            if dry_run:
                print(f"  [Preview] Will delete designed voice: {voice_id}")
            else:
                try:
                    delete_designed_voice(voice_id)
                    print(f"  [Deleted] Designed voice: {voice_id}")
                except Exception as e:
                    print(f"  [Failed] Designed voice {voice_id}: {e}")
                    continue
            deleted_ids.append(voice_id)
    
    print(f"\nTotal {len(deleted_ids)} voices " + ("will be deleted" if dry_run else "deleted"))
    return deleted_ids
```

