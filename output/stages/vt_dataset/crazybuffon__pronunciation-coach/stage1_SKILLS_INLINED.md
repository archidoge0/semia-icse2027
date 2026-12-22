---
name: pronunciation-coach
description: Pronunciation coaching with real voice analysis using Azure Speech Services. Analyzes audio files for phoneme-level accuracy, fluency, prosody, and intonation scores.
env:
  AZURE_SPEECH_KEY: Azure Speech Service API Key
  AZURE_SPEECH_REGION: Azure Speech Service Region (e.g., southeastasia)
---

# Pronunciation Coach

Analyze spoken English pronunciation using Azure Speech Services and provide actionable coaching feedback.

**Privacy Note**: This skill reads local voice messages from `~/.openclaw/media/inbound/` and transmits them to Microsoft Azure Speech Services for processing.

## Prerequisites

- **Azure Speech API Key**: Set `AZURE_SPEECH_KEY` env var
- **Azure Speech Region**: Set `AZURE_SPEECH_REGION` env var (e.g., `southeastasia`)
- **ffmpeg**: Required for audio format conversion (must be on PATH)
- **Node.js**: Required for report generation

## Workflow

### 1. Receive Audio

Voice messages from Telegram are stored in `~/.openclaw/media/inbound/`. Find the latest `.ogg` file matching the message timestamp.

```bash
ls -lt ~/.openclaw/media/inbound/*.ogg | head -5
```

### 2. Run Assessment

```bash
scripts/pronunciation-assess.sh <audio_file> "<reference_text>"
```

- `audio_file`: Path to the voice message (ogg/wav/mp3/m4a)
- `reference_text`: What the speaker intended to say (from transcript)
- The script auto-converts any format to WAV 16kHz mono

### 3. Generate Report

Pipe the JSON output into the report generator:

```bash
scripts/pronunciation-assess.sh audio.ogg "reference text" | node scripts/pronunciation-report.js
```

The report includes:
- Overall scores (Pronunciation, Accuracy, Fluency, Prosody, Completeness)
- Word-by-word breakdown with per-phoneme scores
- Problem sounds highlighted
- Verdict with actionable next steps

### 4. Provide Coaching

After generating the report:

1. **Send the text report** to the user (scores + word breakdown)
2. **Identify top 3 problem sounds** from the phoneme scores
3. **Explain each problem** — what the correct sound is and how to produce it
   - See `references/phoneme-guide.md` for phoneme descriptions and fixes
4. **Send a voice message** (via TTS) demonstrating the correct pronunciation of problem words
5. **Assign practice** — give the user specific sentences to re-record focusing on weak sounds

### Coaching Tips

- Scores ≥ 90: Excellent, minor polish
- Scores 70-89: Good, targeted practice needed
- Scores < 70: Needs focused drill on that specific sound
- "Omission" errors mean the word wasn't detected — speaker may have been too quiet or mumbled
- Prosody score < 85 suggests monotone delivery — coach on intonation rises/falls
- Compare scores across multiple recordings to track improvement

## [Additional Markdown]

### references/phoneme-guide.md

# Common Phoneme Issues & Coaching Tips

## Vowels

| Phoneme | IPA | Example | Common Issue | Fix |
|---------|-----|---------|-------------|-----|
| /ax/ (schwa) | /ə/ | "about", "sofa" | Over-pronouncing unstressed vowels | Relax the mouth, say a lazy "uh" |
| /iy/ | /iː/ | "see", "me" | Too short | Stretch it: "seee" |
| /ih/ | /ɪ/ | "sit", "bit" | Confused with /iy/ | Shorter, more relaxed than "ee" |
| /ey/ | /eɪ/ | "say", "day" | Missing the glide | Start with "eh", glide to "ee" |
| /ae/ | /æ/ | "cat", "bat" | Not open enough | Drop jaw, spread lips slightly |
| /ah/ | /ʌ/ | "cup", "but" | Confused with /ax/ | Short, stressed "uh" |
| /uw/ | /uː/ | "too", "blue" | Too short | Round lips, stretch it |
| /aw/ | /aʊ/ | "now", "how" | Missing the glide | Start with "ah", glide to "oo" |

## Consonants

| Phoneme | IPA | Example | Common Issue | Fix |
|---------|-----|---------|-------------|-----|
| /th/ | /θ/ | "think", "three" | Replaced with /t/ or /s/ | Tongue between teeth, blow air |
| /dh/ | /ð/ | "the", "this" | Replaced with /d/ or /z/ | Tongue between teeth, vibrate |
| /r/ | /ɹ/ | "red", "car" | Too trilled or too weak | Curl tongue tip back, don't touch anything |
| /l/ | /l/ | "light", "pull" | Dark L vs light L confusion | Light: tongue tip on ridge. Dark: tongue pulls back |
| /v/ | /v/ | "very" | Replaced with /w/ | Top teeth on bottom lip |
| /s/ | /s/ | "see", "bus" | Too soft or whistling | Tongue behind upper teeth, steady air |
| /z/ | /z/ | "zoo", "buzz" | Replaced with /s/ | Same as /s/ but vibrate vocal cords |
| /sh/ | /ʃ/ | "she", "push" | Confused with /s/ | Lips slightly rounded, broader airflow |
| /ch/ | /tʃ/ | "church", "match" | Too soft | Tongue on roof, build pressure, release burst |
| /ng/ | /ŋ/ | "sing", "ring" | Adding /g/ after | Back of tongue touches soft palate only |

## Prosody Issues

| Issue | Description | Fix |
|-------|-------------|-----|
| Monotone | Flat pitch throughout | Rise on stressed words, fall at sentence ends |
| Unexpected break | Pausing in wrong places | Group words into natural thought chunks |
| Missing break | Running words together | Pause between clauses and sentences |

## Word Stress Patterns

Common academic/presentation words:
- **aNALysis** (not a-na-LY-sis)
- **perFORMance** (not per-for-MANCE)
- **sigNIFicant** (not sig-ni-fi-CANT)
- **proDUCtivity** (not pro-duc-ti-VI-ty)
- **arTIFicial** (not ar-ti-FI-cial)
- **proNUNciation** (not pro-NOUNCE-iation)
- **CONference** (not con-FER-ence)
- **COMplement** (not com-ple-MENT)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "crazybuffon",
  "slug": "pronunciation-coach",
  "displayName": "Pronunciation Coach",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771495984545,
    "commit": "https://github.com/openclaw/skills/commit/a745bad528d459c1cf65fde03c2dddb878a34422"
  },
  "history": []
}
```

### scripts/pronunciation-assess.sh

```shell
#!/bin/bash
# Azure Speech Pronunciation Assessment
# Usage: pronunciation-assess.sh <audio_file> <reference_text> [azure_key] [azure_region]
#
# Accepts any audio format (auto-converts to WAV 16kHz mono via ffmpeg).
# Returns raw JSON from Azure Speech pronunciation assessment API.

AUDIO_FILE="$1"
REFERENCE_TEXT="$2"
AZURE_KEY="${3:-$AZURE_SPEECH_KEY}"
AZURE_REGION="${4:-$AZURE_SPEECH_REGION}"

# Basic usage check
if [ -z "$AUDIO_FILE" ] || [ -z "$REFERENCE_TEXT" ]; then
    echo "Usage: $0 <audio_file> <reference_text> [azure_key] [azure_region]"
    exit 1
fi

# Credential check
if [ -z "$AZURE_KEY" ] || [ -z "$AZURE_REGION" ]; then
    echo "Error: Azure Speech key/region required. Set AZURE_SPEECH_KEY and AZURE_SPEECH_REGION env vars, or pass as args 3 and 4."
    exit 1
fi

# Safety check for file existence and to prevent option injection
if [ ! -f "$AUDIO_FILE" ]; then
    echo "Error: Audio file not found: $AUDIO_FILE"
    exit 1
fi

case "$AUDIO_FILE" in
    -*)
        echo "Error: Malicious filename detected."
        exit 1
        ;;
esac

ENDPOINT="https://${AZURE_REGION}.stt.speech.microsoft.com/speech/recognition/conversation/cognitiveservices/v1"

# Create a temporary file for the conversion
TEMP_WAV=$(mktemp /tmp/pronXXXXXX.wav)
CLEANUP_WAV=1

# Convert to required format: WAV 16kHz 16-bit PCM mono
# Using -- to ensure the filename is treated as a path even if it looks like an option
if ! ffmpeg -y -i -- "$AUDIO_FILE" -ar 16000 -ac 1 -acodec pcm_s16le "$TEMP_WAV" > /dev/null 2>&1; then
    echo "Error: Audio conversion failed."
    rm -f "$TEMP_WAV"
    exit 1
fi

CONTENT_TYPE="audio/wav; codecs=audio/pcm; samplerate=16000"

# Safely escape quotes and backslashes for JSON in REFERENCE_TEXT
SAFE_TEXT=$(echo -n "$REFERENCE_TEXT" | sed 's/\\/\\\\/g' | sed 's/"/\\"/g' | tr -d '\n')

# Build pronunciation assessment config (Base64-encoded JSON)
PRON_CONFIG=$(echo -n "{
  \"ReferenceText\": \"${SAFE_TEXT}\",
  \"GradingSystem\": \"HundredMark\",
  \"Granularity\": \"Phoneme\",
  \"Dimension\": \"Comprehensive\",
  \"EnableMiscue\": true,
  \"EnableProsodyAssessment\": true
}" | base64 | tr -d '\n')

# API call using --data-binary to point to the temporary file
RESULT=$(curl -s -X POST \
    "${ENDPOINT}?language=en-US&format=detailed" \
    -H "Ocp-Apim-Subscription-Key: ${AZURE_KEY}" \
    -H "Content-Type: ${CONTENT_TYPE}" \
    -H "Pronunciation-Assessment: ${PRON_CONFIG}" \
    -H "Accept: application/json" \
    --data-binary "@${TEMP_WAV}")

# Cleanup
if [ "$CLEANUP_WAV" = "1" ] && [ -f "$TEMP_WAV" ]; then
    rm -f "$TEMP_WAV"
fi

echo "$RESULT"
```

### scripts/pronunciation-report.js

```javascript
#!/usr/bin/env node
// Pronunciation Assessment Report Generator
// Pipe Azure Speech JSON into this script for a human-readable report.
// Usage: echo '<json>' | node pronunciation-report.js

let input = '';
process.stdin.on('data', chunk => input += chunk);
process.stdin.on('end', () => {
  try {
    const data = JSON.parse(input);

    if (data.RecognitionStatus !== 'Success') {
      console.log(`❌ Recognition failed: ${data.RecognitionStatus}`);
      return;
    }

    const best = data.NBest[0];

    console.log('🐰 PRONUNCIATION ASSESSMENT REPORT');
    console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
    console.log('');
    console.log('📊 OVERALL SCORES:');
    console.log(`  🎯 Pronunciation: ${best.PronScore}/100`);
    console.log(`  ✅ Accuracy:      ${best.AccuracyScore}/100`);
    console.log(`  💨 Fluency:       ${best.FluencyScore}/100`);
    console.log(`  🎵 Prosody:       ${best.ProsodyScore}/100`);
    console.log(`  📝 Completeness:  ${best.CompletenessScore}/100`);
    console.log('');
    console.log(`  Recognized: "${best.Display}"`);
    console.log('');

    console.log('📖 WORD-BY-WORD BREAKDOWN:');
    console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');

    const problemWords = [];
    const problemPhonemes = [];

    for (const word of best.Words) {
      const score = word.AccuracyScore;
      const emoji = score >= 90 ? '✅' : score >= 70 ? '⚠️' : '❌';
      console.log(`  ${emoji} "${word.Word}" — ${score}/100`);

      if (word.ErrorType && word.ErrorType !== 'None') {
        console.log(`     Error: ${word.ErrorType}`);
      }

      if (score < 95 && word.Phonemes) {
        for (const ph of word.Phonemes) {
          if (ph.AccuracyScore < 90) {
            const phEmoji = ph.AccuracyScore >= 70 ? '⚠️' : '❌';
            console.log(`     ${phEmoji} Phoneme /${ph.Phoneme}/ — ${ph.AccuracyScore}/100`);
            problemPhonemes.push({ word: word.Word, phoneme: ph.Phoneme, score: ph.AccuracyScore });
          }
        }
      }

      if (score < 85) {
        problemWords.push({ word: word.Word, score });
      }
    }

    console.log('');

    if (problemPhonemes.length > 0) {
      console.log('🔍 SOUNDS THAT NEED WORK:');
      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
      for (const p of problemPhonemes) {
        console.log(`  ⚠️ /${p.phoneme}/ in "${p.word}" — scored ${p.score}/100`);
      }
      console.log('');
    }

    if (problemWords.length > 0) {
      console.log('📌 WORDS TO PRACTICE:');
      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
      for (const w of problemWords) {
        console.log(`  🎯 "${w.word}" — ${w.score}/100`);
      }
      console.log('');
    }

    const prosodyIssues = [];
    for (const word of best.Words) {
      if (word.Feedback?.Prosody?.Break?.ErrorTypes) {
        for (const err of word.Feedback.Prosody.Break.ErrorTypes) {
          if (err !== 'None') {
            prosodyIssues.push({ word: word.Word, issue: err });
          }
        }
      }
      if (word.Feedback?.Prosody?.Intonation?.ErrorTypes) {
        for (const err of word.Feedback.Prosody.Intonation.ErrorTypes) {
          prosodyIssues.push({ word: word.Word, issue: `Intonation: ${err}` });
        }
      }
    }

    if (prosodyIssues.length > 0) {
      console.log('🎵 PROSODY/INTONATION ISSUES:');
      console.log('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━');
      for (const p of prosodyIssues) {
        console.log(`  ⚠️ "${p.word}" — ${p.issue}`);
      }
      console.log('');
    }

    const overall = best.PronScore;
    let verdict;
    if (overall >= 95) verdict = '🌟 Excellent! Near-native pronunciation.';
    else if (overall >= 85) verdict = '👍 Very good! Minor refinements needed.';
    else if (overall >= 70) verdict = '📈 Good effort! Some sounds need practice.';
    else if (overall >= 50) verdict = '💪 Keep going! Several areas to improve.';
    else verdict = '🏋️ Needs work. Focus on the problem sounds above.';

    console.log('🏆 VERDICT: ' + verdict);

  } catch (e) {
    console.error('Error parsing results:', e.message);
    console.log('Raw input:', input.substring(0, 500));
  }
});
```

### skill.json

```json
{
  "name": "pronunciation-coach",
  "version": "1.0.4",
  "description": "Pronunciation coaching with real voice analysis using Azure Speech Services. Analyzes audio files for phoneme-level accuracy, fluency, prosody, and intonation scores. Note: This skill accesses local voice messages and transmits them to Azure for processing.",
  "author": "Chenyang",
  "license": "MIT",
  "homepage": "https://clawhub.com/skills/pronunciation-coach",
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/openclaw"
  },
  "keywords": [
    "pronunciation",
    "coach",
    "azure",
    "speech",
    "language",
    "learning",
    "voice"
  ],
  "env": {
    "AZURE_SPEECH_KEY": {
      "description": "Azure Speech Service API Key",
      "required": true
    },
    "AZURE_SPEECH_REGION": {
      "description": "Azure Speech Service Region (e.g., southeastasia)",
      "required": true
    }
  },
  "permissions": {
    "filesystem": [
      {
        "path": "~/.openclaw/media/inbound/",
        "description": "Read incoming voice messages for analysis"
      }
    ],
    "network": [
      {
        "host": "*.stt.speech.microsoft.com",
        "description": "Upload audio data to Azure Speech Services for pronunciation assessment"
      }
    ]
  },
  "engines": {
    "openclaw": ">=1.0.0"
  }
}
```

