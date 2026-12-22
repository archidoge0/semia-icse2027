---
name: audio-mastering-cli
description: CLI audio mastering without a reference track using ffmpeg; accepts audio or video inputs and outputs mastered WAV/MP3 or remuxed MP4.
metadata: {"openclaw":{"emoji":"🎚️","homepage":"https://github.com/alesys/openclaw-skill-audio-mastering-cli","os":["win32"],"requires":{"bins":["ffmpeg","powershell"]}}}
---

# Audio Mastering CLI

Usa este skill cuando el usuario quiera masterizar audio sin referencia, por CLI, sobre archivo de audio o video.

## Entradas soportadas
- Audio: `wav`, `aiff`, `flac`, `mp3`, `m4a`
- Video: `mp4`, `mov`, `m4v`, `mkv`, `webm`

## Flujo
1. Verifica que existe el archivo de entrada.
2. Ejecuta:
   `powershell -ExecutionPolicy Bypass -File "{baseDir}/scripts/master_media.ps1" -InputFile "<ruta-archivo>" -MakeMp3`
3. Entrega salidas:
   - WAV master: `<base>_master.wav`
   - MP3 master: `<base>_master.mp3` (si `-MakeMp3`)
   - Si la entrada es video: `<base>_master.mp4` con video original + audio masterizado AAC 320k
4. Reporta loudness/true peak del log.

## Cadena aplicada
- `highpass` + `lowpass`
- EQ suave de correccion/mejora
- `acompressor`
- `alimiter`
- `loudnorm` dos pasadas (objetivo conservador multiplaforma)

## Verificacion opcional
`ffmpeg -hide_banner -i "<archivo_master.wav>" -af "loudnorm=I=-14:TP=-1:LRA=7:print_format=summary" -f null NUL`

## Notas
- Para video: se conserva el stream de video (`-c:v copy`) y solo se reemplaza audio.
- Si hay avisos de clipping interno en EQ, bajar input o ganancias de EQ y reexportar.

## [Additional Markdown]

### README.md

﻿# OpenClaw Skill: Audio Mastering CLI

A skill compatible with OpenClaw/AgentSkills for CLI audio mastering without a reference track.

## Features
- Masters audio files (`wav`, `aiff`, `flac`, `mp3`, `m4a`).
- Masters audio inside video files (`mp4`, `mov`, `m4v`, `mkv`, `webm`) and outputs `mp4`.
- Reproducible chain: EQ + compression + limiter + 2-pass loudnorm.

## Requirements
- `ffmpeg` available in `PATH`
- `powershell` (Windows)

## Installation
Clone this repo and place it inside your OpenClaw workspace `skills/` folder.

```powershell
git clone https://github.com/alesys/openclaw-skill-audio-mastering-cli.git
```

## Usage (examples)
Audio to WAV + MP3:

```powershell
powershell -ExecutionPolicy Bypass -File ".\scripts\master_media.ps1" -InputFile ".\water.wav" -MakeMp3
```

MOV/MP4 video to mastered MP4:

```powershell
powershell -ExecutionPolicy Bypass -File ".\scripts\master_media.ps1" -InputFile ".\coyo2.mov" -MakeMp3
```

Expected outputs:
- `<base>_master.wav`
- `<base>_master.mp3` (if `-MakeMp3`)
- `<base>_master.mp4` (if input contains video)

## Known limitations
- If source material is too hot, you may see internal clipping warnings in EQ stages.
- Loudness target is conservative and cross-platform (`~ -14 LUFS`), not tuned for aggressive loud masters.
- For video output, the video stream is preserved (`-c:v copy`) and only audio is re-encoded to AAC 320k.

## Version
- `v1.0.0`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "alesys",
  "slug": "audio-mastering-cli",
  "displayName": "Audio Mastering CLI",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771806012846,
    "commit": "https://github.com/openclaw/skills/commit/73bceda354ccff9216b8e8066a9b7a1cee6a091d"
  },
  "history": []
}
```

