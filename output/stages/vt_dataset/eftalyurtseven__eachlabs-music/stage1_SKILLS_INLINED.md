---
name: eachlabs-music
description: Generate songs, instrumentals, lyrics, and podcasts using EachLabs Mureka AI models. Also supports song extension, stem separation, and song recognition. Use when the user wants to create music, lyrics, or audio content.
metadata:
  author: eachlabs
  version: "1.0"
---

# EachLabs Music

Generate songs, instrumentals, lyrics, podcasts, and more using Mureka AI models via the EachLabs Predictions API.

## Authentication

```
Header: X-API-Key: <your-api-key>
```

Set the `EACHLABS_API_KEY` environment variable. Get your key at [eachlabs.ai](https://eachlabs.ai).

## Available Capabilities

### Mureka Models

| Capability | Slug | Description |
|-----------|------|-------------|
| Generate Song | `mureka-generate-song` | Create a full song with vocals from a prompt |
| Generate Instrumental | `mureka-generate-instrumental` | Create instrumental tracks |
| Generate Lyrics | `mureka-generate-lyrics` | Generate lyrics from a prompt |
| Extend Lyrics | `mureka-extend-lyrics` | Continue/extend existing lyrics |
| Extend Song | `mureka-extend-song` | Continue an existing song |
| Create Speech | `mureka-create-speech` | Generate speech audio |
| Create Podcast | `mureka-create-podcast` | Generate multi-speaker podcast |
| Recognize Song | `mureka-recognize-song` | Identify a song from audio |
| Describe Song | `mureka-describe-song` | Analyze and describe a song |
| Stem Song | `mureka-stem-song` | Separate audio into stems |
| Upload File | `mureka-upload-file` | Upload audio for other operations |

### Minimax Music

| Capability | Slug | Description |
|-----------|------|-------------|
| Music v2 | `minimax-music-v2` | Latest Minimax music generation |
| Music v1.5 | `minimax-music-v1-5` | Stable Minimax music generation |

## Prediction Flow

1. **Check model** `GET https://api.eachlabs.ai/v1/model?slug=<slug>` — validates the model exists and returns the `request_schema` with exact input parameters. Always do this before creating a prediction to ensure correct inputs.
2. **POST** `https://api.eachlabs.ai/v1/prediction` with model slug, version `"0.0.1"`, and input matching the schema
3. **Poll** `GET https://api.eachlabs.ai/v1/prediction/{id}` until status is `"success"` or `"failed"`
4. **Extract** the output from the response

## Examples

### Generate a Song

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-generate-song",
    "version": "0.0.1",
    "input": {
      "prompt": "An upbeat indie pop song about summer road trips with catchy chorus",
      "duration": 120
    }
  }'
```

### Generate Instrumental

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-generate-instrumental",
    "version": "0.0.1",
    "input": {
      "prompt": "Lo-fi hip hop beat with jazzy piano chords and vinyl crackle, relaxing study music"
    }
  }'
```

### Generate Lyrics

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-generate-lyrics",
    "version": "0.0.1",
    "input": {
      "prompt": "Write lyrics for a heartfelt country ballad about coming home"
    }
  }'
```

### Create a Podcast

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-create-podcast",
    "version": "0.0.1",
    "input": {
      "prompt": "A 5-minute podcast discussion about the future of AI in music production",
      "speakers": ["Luna", "Jake"]
    }
  }'
```

### Extend an Existing Song

First upload the song, then extend it:

```bash
# Step 1: Upload the audio file
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-upload-file",
    "version": "0.0.1",
    "input": {
      "file": "https://example.com/my-song.mp3",
      "purpose": "audio"
    }
  }'

# Step 2: Use the upload ID to extend the song
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-extend-song",
    "version": "0.0.1",
    "input": {
      "upload_audio_id": "<upload-id-from-step-1>",
      "prompt": "Continue with an energetic guitar solo bridge"
    }
  }'
```

### Separate Audio Stems

```bash
curl -X POST https://api.eachlabs.ai/v1/prediction \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -d '{
    "model": "mureka-stem-song",
    "version": "0.0.1",
    "input": {
      "url": "https://example.com/song.mp3"
    }
  }'
```

## Prompt Tips

- Specify genre: "indie pop", "lo-fi hip hop", "classical orchestral", "EDM"
- Include mood: "upbeat", "melancholic", "energetic", "relaxing"
- Mention instruments: "acoustic guitar", "piano", "synthesizer", "drums"
- Describe tempo: "slow ballad", "fast-paced", "medium tempo groove"
- For lyrics, mention theme and structure: "verse-chorus-verse about..."

## Parameter Reference

See [references/MODELS.md](references/MODELS.md) for complete parameter details for each model.

## [Additional Markdown]

### references/MODELS.md

# Music Models Reference

Complete parameter reference for all music models. All models use version `0.0.1`.

## Mureka | Create Speech

**Slug:** `mureka-create-speech`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `voice_id` | string | No | — | — | Control audio generation by referencing voice, generated through the files/upload API (for voice purpose). When this ... |
| `voice` | string | No | — | Ethan,Victoria,Jake,Luna,Emma,Null | The voice to use when generating the audio. When this option is selected, other control options (voice_id) cannot be ... |
| `text` | string | Yes | — | — | — |

---

## Mureka | Recognize Song

**Slug:** `mureka-recognize-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `upload_audio_id` | string | Yes | — | — | Upload ID of the song to be recognized, generated by the files/upload API (purpose: audio). |

---

## Mureka | Generate Instrumental

**Slug:** `mureka-generate-instrumental`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `model` | string | Yes | — | auto,mureka-7.5 | — |
| `n` | integer | No | `"2"` | — | Defaults to 2, maximum 3. How many instrumentals to generate for each request. |
| `prompt` | string | Yes | — | — | — |
| `instrumental_id` | boolean | No | — | — | — |
| `stream` | boolean | No | — | — | — |

---

## Mureka | Generate Song

**Slug:** `mureka-generate-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `lyrics` | string | Yes | — | — | — |
| `model` | string | No | `"auto"` | auto,mureka-7.5,mureka-7.6,mureka-o2,mureka-8 | — |
| `n` | integer | No | `"2"` | — | n integer Defaults to 2, maximum 3. How many songs to generate for each request. Note that you will be charged based ... |
| `prompt` | string | No | — | — | — |
| `reference_id` | string | No | — | — | Control music generation by referencing music, generated through the files/upload API (for reference purpose). Beside... |
| `vocal_id` | string | No | — | — | Control music generation by any voice you like, generated through the files/upload API (for vocal purpose). Besides i... |
| `melody_id` | string | No | — | — | Control music generation by melody idea, generated through the files/upload API (for melody purpose). Besides individ... |

---

## Mureka | Describe Song

**Slug:** `mureka-describe-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `url` | string | Yes | — | — | — |

---

## Mureka | Extend Lyrics

**Slug:** `mureka-extend-lyrics`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `lyrics` | string | Yes | — | — | Lyrics to be continued. |

---

## Mureka | Generate Lyrics

**Slug:** `mureka-generate-lyrics`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | The prompt to generate lyrics for. |

---

## Mureka | Create Podcast

**Slug:** `mureka-create-podcast`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `conversations` | array | No | — | — | Speaker limit: This model supports exactly 2 speakers (two Voice IDs). Requests with more than two speakers are not s... |

---

## Mureka | Stem Song

**Slug:** `mureka-stem-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `url` | string | Yes | — | — | — |

---

## Mureka | Upload File

**Slug:** `mureka-upload-file`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `purpose` | string | Yes | — | reference,vocal,melody,instrumental,voice,audio | The intended purpose of the uploaded file. |
| `file` | string | Yes | — | — | — |

---

## Mureka | Extend Song

**Slug:** `mureka-extend-song`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `lyrics` | string | Yes | — | — | The lyrics to be extended. |
| `extend_at` | integer | Yes | — | — | Extending start time (milliseconds). If greater than song duration, defaults to song duration. Valid range: [8000,420... |
| `upload_audio_id` | string | No | — | — | Upload ID of the song to be extended, generated by the files/upload API (purpose: audio). Only supports songs generat... |
| `song_id` | string | No | — | — | Song ID for extending, generated by the song/generate API. Mutually exclusive with the upload_audio_id parameter. |

---

## Minimax Music v2

**Slug:** `minimax-music-v2`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `audio_setting` | object | No | — | — | — |
| `prompt` | string | Yes | — | — | A description of the music, specifying style, mood, and scenario. 10-300 characters. |
| `lyrics_prompt` | string | Yes | — | — | Lyrics of the song. Use n to separate lines. You may add structure tags like [Intro], [Verse], [Chorus], [Bridge], [O... |

---

## Minimax Music | V1.5

**Slug:** `minimax-music-v1-5`

| Parameter | Type | Required | Default | Options / Constraints | Description |
|-----------|------|----------|---------|----------------------|-------------|
| `prompt` | string | Yes | — | — | Lyrics, supports [intro][verse][chorus][bridge][outro] sections. 10-600 characters. |
| `lyrics_prompt` | string | Yes | — | — | Control music generation. 10-3000 characters. |

---


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "eftalyurtseven",
  "slug": "eachlabs-music",
  "displayName": "Eachlabs Music",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770607581910,
    "commit": "https://github.com/openclaw/skills/commit/8ef78d05baf75178c74833be86384e9cbd79ee5d"
  },
  "history": []
}
```

