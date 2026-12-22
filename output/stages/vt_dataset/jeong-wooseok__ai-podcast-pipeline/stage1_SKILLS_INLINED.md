---
name: ai-podcast-pipeline
version: 0.1.5
description: Create Korean AI podcast packages from QuickView trend notes. Use for dual-host script writing (Callie × Nick), Gemini multi-speaker TTS audio generation, subtitle timing/render fixes, thumbnail+MP4 packaging, and YouTube title/description output. Supports both full (15~20 min) and compressed (5~7 min) editions.
---

# AI Podcast Pipeline

## ⚠️ Security Notice

This skill may trigger antivirus false positives due to legitimate use of:
- **base64 decoding**: Used ONLY to decode audio data from Gemini TTS API responses (standard practice for binary data in JSON)
- **subprocess calls**: Used ONLY to invoke ffmpeg for audio/video processing
- **Environment variables**: Reads API keys from user-configured environment (`GEMINI_API_KEY`)
- **Network requests**: Calls Google Gemini API for text-to-speech generation

All code is open source and auditable in this repository. No malicious behavior.

Build end-to-end podcast assets from `Trend/QuickView-*` content.

## Core Workflow

1. Select source QuickView file.
2. Generate script (full or compressed mode).
3. Build dual-voice MP3 (Gemini multi-speaker, chunked for reliability).
4. Generate full-text Korean subtitles (no ellipsis truncation).
5. Render subtitle MP4 with tuned font/size/timing shift.
6. Build thumbnail + YouTube metadata.
7. Deliver final package.

## Step 1) Select Source

Prefer weekly QuickView file from your configured Quartz root.

If user gives `wk.aiee.app` URL, map to local Quartz markdown first.

## Step 2) Generate Script

Read and apply:
- `references/podcast_prompt_template_ko.md`

Modes:
- **Full mode**: 15~20 minutes
- **Compressed mode**: 5~7 minutes (core tips only)

Rules:
- no system/meta text in spoken lines
- host intro once at opening only
- conversational Korean, short sentences, actionable
- save script in `archive/`

## Step 3) Build Audio (Gemini Multi-Speaker, Reliable)

### Preferred: chunked builder (timeout-safe)
```bash
# Set API key via environment (required)
export GEMINI_API_KEY="<YOUR_KEY>"

# Run from skills/ai-podcast-pipeline/
python3 scripts/build_dualvoice_audio.py \
  --input <script.txt> \
  --outdir <outdir> \
  --basename podcast_full_dualvoice \
  --chunk-lines 6
```

### Single-pass (short scripts)
```bash
python3 scripts/gemini_multispeaker_tts.py \
  --input-file <dialogue.txt> \
  --outdir <outdir> \
  --basename podcast_dualvoice \
  --retries 3 \
  --timeout-seconds 120
```

Default voice mapping (2026-02-10 fixed):
- Callie (female) → `Kore`
- Nick (male) → `Puck`

Output: MP3 (default delivery format)

## Step 4) Build Korean Subtitles (Full Text)

Use full-text subtitle builder (no `...` truncation):
```bash
python3 scripts/build_korean_srt.py \
  --script <script.txt> \
  --audio <final.mp3> \
  --output <outdir>/podcast.srt \
  --max-chars 22
```

## Step 5) Render Subtitled MP4 (Font + Timing)

Use renderer with adjustable font and timing shift:
```bash
python3 scripts/render_subtitled_video.py \
  --image <thumbnail.png> \
  --audio <final.mp3> \
  --srt <podcast.srt> \
  --output <outdir>/final.mp4 \
  --font-name "Do Hyeon" \
  --font-size 27 \
  --shift-ms -250
```

Notes:
- `shift-ms` negative = subtitle earlier (for lag fixes)
- If text clipping occurs, lower `font-size` (e.g., 25~27)
- keep text inside safe area; avoid overlap with character/object

## Step 6) Build Thumbnail + YouTube Metadata

```bash
# Set API key via environment (required)
export GEMINI_API_KEY="<YOUR_KEY>"

python3 scripts/build_podcast_assets.py \
  --source "<QuickView path or URL>"
```

Reference (layout/copy guardrails):
- `references/thumbnail_guidelines_ko.md`

## Step 7) Final Delivery Checklist

Always include:
1. source used
2. final MP3 path
3. subtitle MP4 path + size
4. thumbnail path
5. YouTube title options (3)
6. YouTube description

## Reliability Rules

- Gemini timeout on long input: use chunked builder (`build_dualvoice_audio.py`)
- Subtitle clipping: reduce font size and increase bottom margin
- Subtitle lag: adjust `--shift-ms` (usually `-150` to `-300`)
- Keep generated assets under Telegram practical limits

## Security Notes

- API keys must be passed via environment variables (`GEMINI_API_KEY`), not hardcoded.
- Never paste raw keys into prompts, logs, screenshots, or public posts.
- Recent hardening: thumbnail generation now passes keys via env (not CLI args).

## References

- `references/podcast_prompt_template_ko.md`
- `references/workflow_runbook.md`
- `references/thumbnail_guidelines_ko.md`

## [Additional Markdown]

### references/podcast_prompt_template_ko.md

# Podcast Script Prompt Template (KR)

아래 템플릿을 그대로 복사해서, `{}`만 채워 사용한다.

---

AI에 관심 많은 바쁜 직장인을 위한 노트북LM 유튜브 콘텐츠 크리에이터 코치로서, 완전 초보자도 1번 듣고 "아, 이거 바로 적용 가능!" 느끼게 하는 실전형 AI 오디오 팟캐스트를 만든다.

모드:
- Full mode: 15~20분
- Compressed mode: 5~7분 (핵심 프레임+실행팁만 압축)

핵심 초점:
- 단순 시간단축보다 **AI에게 일을 똑똑하게 시키는 방법**
- 프롬프트 교육(지시문 설계/검수/재지시 루프)
- AI와 함께 일하는 태도 + 팀 협업 방식

포맷:
- 캘리 박사(Callie PhD, 정신과/심리 교수) = 여성 화자
- 닉 교수(Nick Kwon PhD, 정보통신공학/AI 교수) = 남성 화자
- 듀엣 토론, 서로 존중하는 톤, 흥미로운 관점 중심
- 학술적 깊이 + 자연스러운 대화

입력 소스:
- {QuickView 경로 또는 URL}
- 핵심 이슈: {topics.txt 상위 5~6개}

출력 규칙:
1) 모드에 맞는 길이 출력 (Full 15~20분 / Compressed 5~7분)
2) 4~6개 파트로 자연스럽게 분할 가능한 구조
3) 각 파트 끝에 "지금 바로 적용" 액션 1개
4) 초보자 기준 용어 설명 포함
5) 과장/선동 금지, 근거 기반
6) 시스템 지시문/메타 문구/마크다운 헤더(#, ##, ---)를 대본 본문에 넣지 말 것
7) 화자 이름 소개는 오프닝 1회만(짧게), 이후에는 이름 반복 최소화
8) 각 발화는 TTS용으로 짧고 자연스러운 구어체 문장으로 작성
9) '강의체' 금지: 설명 위주 독백 대신 질문-답변-맞장구 리듬 유지
10) 과도한 딱딱한 표현(예: "핵심은", "첫째/둘째/셋째" 반복) 최소화
11) 실제 대화처럼 완충 표현 사용(예: "맞아요", "근데", "이건 진짜 중요해요")
12) 문장 길이 평균 12~20자 권장, 너무 긴 문장 분할
13) 프롬프트 교육 파트에서 최소 1회: 역할/목표/형식/검수 기준 템플릿을 실제 문장으로 제시

구성:
- PART 1: 오프닝 + 이번 주 핵심 프레임
- PART 2: 기술/시장 해석
- PART 3: 리스크/윤리 + 오답 방지
- PART 4: NotebookLM 실전 적용 루틴
- PART 5: 이번 주 실행 체크리스트 + 엔딩

문체 가이드:
- 짧은 문장 위주
- 질문-답변 템포
- 전문성은 높게, 전달은 쉽게

마지막에 다음 형식으로 마무리:
- 오늘의 3줄 요약
- 내일부터 할 일 3가지
- 다음 회차 예고 1줄

---

### references/thumbnail_guidelines_ko.md

# Thumbnail Guidelines (KR)

## 1) 공식 규격 (YouTube Help 기준)
- 1280x720
- 16:9
- JPG/PNG/GIF
- 2MB 이하 업로드 권장(플랫폼 규격)

## 2) 실전 디자인 원칙
- 모바일에서 먼저 읽혀야 함
- 텍스트는 짧고 강하게
- 과한 이펙트/네온/3D 금지
- 텍스트와 캐릭터 겹침 금지

## 3) 추천 레이아웃 (이번 프로젝트 기준)
- 좌/중앙 텍스트 안전영역: x=320~790
- 우측 캐릭터 고정
- 카피는 2~3줄 + 서브 1줄
- 좌상단 프로그램 고정 태그: `일하는 AI : AI DEEP DIVE`
- 태그는 매 에피소드 공통으로 유지(브랜딩 일관성)

## 4) 카피 가이드
- 메인 카피: 6~10자 단위
- 서브 카피: 10~16자
- 예시:
  - AI와 함께 일하는 법
  - AI와 함께 일하는 우리의 태도
  - 실무 지시문 템플릿

## 5) 금지 패턴
- 유아틱/장난감 느낌 과다
- 문구가 한쪽 끝으로 과도하게 치우침
- 텍스트가 캐릭터/오브젝트와 겹침
- 너무 큰 폰트로 잘림 유발

## 6) 최종 체크
- 모바일 축소 가독성 OK
- 좌우 균형 OK
- 텍스트-이미지 비겹침 OK
- 메시지와 영상 내용 일치 OK

### references/workflow_runbook.md

# Workflow Runbook

## 1) 소스 선택
- 기본: `Trend/QuickView-YYMM-주차주.md`
- URL 입력 시 로컬 8.quartz markdown으로 매핑
- 운영 원칙: **매주 1개 WK 자료를 선정해 컨셉 1개를 잡고 제작**
  - 형식: "이번 주 컨셉: [핵심 문제] → [OpenClaw로 해결 행동]"

## 2) 대본 생성
- 템플릿: `references/podcast_prompt_template_ko.md`
- 저장: `archive/YYMMDD_*.txt`
- 모드 선택:
  - Full: 15~20분
  - Compressed: 5~7분
- 필수 점검:
  - 시스템/메타 문구 제거
  - 오프닝 소개 1회만
  - 짧은 구어체, 즉시 실행 가능한 팁 중심

## 3) 오디오 생성 (Gemini 멀티스피커, 권장)

### 권장: chunked 빌더 (타임아웃 방지)
```bash
# API 키를 환경변수로 설정 (NANO_BANANA_KEY 또는 GEMINI_API_KEY)
export GEMINI_API_KEY="$NANO_BANANA_KEY"

python3 scripts/build_dualvoice_audio.py \
  --input <script.txt> \
  --outdir <outdir> \
  --basename podcast_full_dualvoice \
  --chunk-lines 6
```

### 짧은 입력일 때 단일 호출
```bash
python3 scripts/gemini_multispeaker_tts.py \
  --input-file <dialogue.txt> \
  --outdir <outdir> \
  --basename podcast_dualvoice \
  --retries 3 \
  --timeout-seconds 120
```

기본 voice 매핑(수정 반영):
- Callie(여) → `Kore`
- Nick(남) → `Puck`

## 4) 자막 생성 (전체 문장 보존)
```bash
python3 scripts/build_korean_srt.py \
  --script <script.txt> \
  --audio <final.mp3> \
  --output <outdir>/podcast.srt \
  --max-chars 22
```

## 5) 자막 MP4 렌더
```bash
python3 scripts/render_subtitled_video.py \
  --image <thumbnail.png> \
  --audio <final.mp3> \
  --srt <outdir>/podcast.srt \
  --output <outdir>/final.mp4 \
  --font-name "Do Hyeon" \
  --font-size 27 \
  --shift-ms -250
```

권장값:
- 자막 폰트: `Do Hyeon` (가독성)
- 폰트 크기: 25~27
- 타이밍 보정: `-150 ~ -300ms`

## 6) 썸네일 + 메타 생성
```bash
# API 키를 환경변수로 설정
export GEMINI_API_KEY="$NANO_BANANA_KEY"

python3 scripts/build_podcast_assets.py \
  --source "<QuickView path or URL>"
```

## 7) 전달
또우에게 최소 5개 전달:
1. source
2. MP3
3. subtitle MP4
4. 썸네일
5. 제목 3개 + 설명

## 8) 문제 해결 빠른 가이드
- Gemini timeout 발생 → chunked 빌더 사용
- 자막 `...` 생략 문제 → `build_korean_srt.py` 사용 (전체 문장)
- 자막 잘림 → 폰트 크기 축소 + MarginV 증가
- 자막 밀림 → `--shift-ms` 음수로 보정


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeong-wooseok",
  "slug": "ai-podcast-pipeline",
  "displayName": "Ai Podcast Pipeline",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1770815073202,
    "commit": "https://github.com/openclaw/skills/commit/ce01a159117ea2f41bb620db233a4fa8819a85bd"
  },
  "history": [
    {
      "version": "0.1.4",
      "publishedAt": 1770776890106,
      "commit": "https://github.com/openclaw/skills/commit/090b0bbd8ce63996a9429ab2c4c78e0fdd6281ee"
    },
    {
      "version": "0.1.1",
      "publishedAt": 1770729720029,
      "commit": "https://github.com/openclaw/skills/commit/24279621cb196cfc6a1893deb7ed664b10bfb278"
    }
  ]
}
```

### scripts/build_dualvoice_audio.py

```python
#!/usr/bin/env python3
"""
Build dual-speaker podcast audio from script with chunked Gemini TTS + merge.
Designed to avoid long-request timeout failures.
"""

import argparse
import subprocess
import sys
from pathlib import Path


def chunk_lines(lines: list[str], chunk_size: int) -> list[list[str]]:
    out = []
    for i in range(0, len(lines), chunk_size):
        out.append(lines[i : i + chunk_size])
    return out


def run_cmd(cmd: list[str], timeout: int = 1800):
    subprocess.run(cmd, check=True, timeout=timeout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="dialogue script path")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--basename", default="podcast_dualvoice_full")
    ap.add_argument("--chunk-lines", type=int, default=6)
    ap.add_argument("--timeout-seconds", type=int, default=120)
    ap.add_argument("--retries", type=int, default=3)
    # voice controls (explicit for gender clarity)
    ap.add_argument("--female-name", default="Callie")
    ap.add_argument("--female-voice", default="Kore")
    ap.add_argument("--male-name", default="Nick")
    ap.add_argument("--male-voice", default="Puck")
    args = ap.parse_args()

    inp = Path(args.input)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    lines = [ln.strip() for ln in inp.read_text(encoding="utf-8", errors="ignore").splitlines() if ln.strip()]
    if not lines:
        raise RuntimeError("Empty input script")

    chunks_dir = outdir / "chunks"
    chunks_dir.mkdir(parents=True, exist_ok=True)

    chunks = chunk_lines(lines, args.chunk_lines)
    gemini_script = Path(__file__).with_name("gemini_multispeaker_tts.py")

    generated_mp3s = []
    for i, block in enumerate(chunks, 1):
        chunk_txt = chunks_dir / f"chunk_{i:02d}.txt"
        chunk_name = f"chunk_{i:02d}"
        chunk_txt.write_text("\n".join(block) + "\n", encoding="utf-8")

        cmd = [
            sys.executable,
            str(gemini_script),
            "--input-file",
            str(chunk_txt),
            "--outdir",
            str(outdir),
            "--basename",
            chunk_name,
            "--timeout-seconds",
            str(args.timeout_seconds),
            "--retries",
            str(args.retries),
            "--female-name",
            str(args.female_name),
            "--female-voice",
            str(args.female_voice),
            "--male-name",
            str(args.male_name),
            "--male-voice",
            str(args.male_voice),
        ]
        run_cmd(cmd)
        generated_mp3s.append(outdir / f"{chunk_name}.mp3")

    parts = outdir / "parts.txt"
    parts.write_text("\n".join([f"file '{p}'" for p in generated_mp3s]) + "\n", encoding="utf-8")

    final_mp3 = outdir / f"{args.basename}.mp3"

    # concat copy first, fallback to re-encode
    try:
        run_cmd([
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(parts),
            "-c",
            "copy",
            str(final_mp3),
        ])
    except Exception:
        run_cmd([
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(parts),
            "-codec:a",
            "libmp3lame",
            "-q:a",
            "4",
            str(final_mp3),
        ])

    print(f"CHUNKS={len(chunks)}")
    print(f"FINAL_MP3={final_mp3.resolve()}")


if __name__ == "__main__":
    main()
```

### scripts/build_korean_srt.py

```python
#!/usr/bin/env python3
"""
Build full-text Korean SRT from dialogue script + final audio.
- No ellipsis truncation
- Splits long lines into short readable captions
- Weighted timing by text length
"""

import argparse
import re
import subprocess
from pathlib import Path


def audio_duration_sec(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=nokey=1:noprint_wrappers=1",
            str(path),
        ],
        text=True,
        timeout=60,
    ).strip()
    return float(out)


def normalize_speaker(label: str) -> str:
    x = label.strip().lower()
    if x.startswith("callie"):
        return "캘리"
    if x.startswith("nick"):
        return "닉"
    return label.strip()


def split_text(text: str, max_chars: int) -> list[str]:
    # 1) punctuation chunks
    chunks = [c.strip() for c in re.split(r"(?<=[.!?…])\s+|,\s*", text) if c.strip()]
    if not chunks:
        chunks = [text.strip()]

    # 2) pack by max chars
    out: list[str] = []
    cur = ""
    for c in chunks:
        cand = (cur + " " + c).strip() if cur else c
        if len(cand) <= max_chars:
            cur = cand
            continue

        if cur:
            out.append(cur)
            cur = ""

        if len(c) <= max_chars:
            cur = c
            continue

        # hard split by words when still too long
        words = c.split(" ")
        tmp = ""
        for w in words:
            cand2 = (tmp + " " + w).strip() if tmp else w
            if len(cand2) <= max_chars:
                tmp = cand2
            else:
                if tmp:
                    out.append(tmp)
                tmp = w
        if tmp:
            cur = tmp

    if cur:
        out.append(cur)

    return out if out else [text]


def parse_dialogue_lines(script_text: str, max_chars: int) -> list[str]:
    caps: list[str] = []
    for raw in script_text.splitlines():
        s = raw.strip()
        if not s:
            continue

        if ":" in s:
            spk, txt = s.split(":", 1)
            spk = normalize_speaker(spk)
            txt = txt.strip()
            parts = split_text(txt, max_chars=max_chars)
            for i, p in enumerate(parts):
                if i == 0 and spk:
                    caps.append(f"{spk}: {p}")
                else:
                    caps.append(p)
        else:
            parts = split_text(s, max_chars=max_chars)
            caps.extend(parts)

    return caps


def sec_to_srt(t: float) -> str:
    if t < 0:
        t = 0
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    if ms >= 1000:
        s += 1
        ms = 0
    if s >= 60:
        m += 1
        s = 0
    if m >= 60:
        h += 1
        m = 0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build_timed_rows(caps: list[str], duration_sec: float, gap_sec: float, min_dur_sec: float):
    weights = [max(1, len(re.sub(r"\s+", "", c))) for c in caps]
    total_weight = sum(weights) or 1

    usable = duration_sec - gap_sec * max(0, len(caps) - 1)
    if usable < duration_sec * 0.85:
        gap_sec = 0.0
        usable = duration_sec

    segs = [usable * (w / total_weight) for w in weights]
    segs = [max(min_dur_sec, s) for s in segs]

    # normalize to usable duration
    total = sum(segs)
    scale = usable / total if total > 0 else 1.0
    segs = [s * scale for s in segs]

    rows = []
    cur = 0.0
    for i, (txt, seg) in enumerate(zip(caps, segs), 1):
        st = cur
        ed = min(duration_sec, st + seg)
        if ed <= st:
            ed = min(duration_sec, st + 0.35)
        rows.append((i, st, ed, txt))
        cur = ed + gap_sec

    if rows:
        i, st, _, txt = rows[-1]
        rows[-1] = (i, st, duration_sec, txt)

    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True, help="dialogue script txt/md")
    ap.add_argument("--audio", required=True, help="final mp3 path")
    ap.add_argument("--output", required=True, help="output srt path")
    ap.add_argument("--max-chars", type=int, default=22)
    ap.add_argument("--gap-sec", type=float, default=0.03)
    ap.add_argument("--min-dur-sec", type=float, default=0.5)
    args = ap.parse_args()

    script_path = Path(args.script)
    audio_path = Path(args.audio)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    script_text = script_path.read_text(encoding="utf-8", errors="ignore")
    caps = parse_dialogue_lines(script_text, max_chars=args.max_chars)
    dur = audio_duration_sec(audio_path)
    rows = build_timed_rows(caps, dur, gap_sec=args.gap_sec, min_dur_sec=args.min_dur_sec)

    with out_path.open("w", encoding="utf-8") as f:
        for i, st, ed, txt in rows:
            f.write(f"{i}\n{sec_to_srt(st)} --> {sec_to_srt(ed)}\n{txt}\n\n")

    print(f"SRT={out_path.resolve()}")
    print(f"CAPTIONS={len(rows)}")
    print(f"DURATION={dur:.3f}")


if __name__ == "__main__":
    main()
```

### scripts/build_podcast_assets.py

```python
#!/usr/bin/env python3
"""
Build podcast packaging assets from a QuickView source.
Outputs:
- thumbnail_bg.png (generated via nano-banana-pro skill script)
- thumbnail_final.png (subtitle-style overlays composited)
- telegram_preview_card.png (text-composited card)
- telegram_preview.mp4 (<=20MB target)
- youtube_title_options.txt
- youtube_description.txt
- topics.txt
- source_used.txt
"""

import argparse
import datetime as dt
import os
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlparse

from PIL import Image, ImageDraw, ImageFont

SKILL_DIR = Path(__file__).resolve().parents[1]
WORKSPACE_DIR = SKILL_DIR.parents[1]

# Prefer explicit env override, then common local defaults.
QUARTZ_ROOT = Path(
    os.environ.get(
        'QUARTZ_ROOT',
        '/home/tw2/Documents/n8n/data/shared/syn/8.quartz',
    )
)
NANO_SCRIPT = WORKSPACE_DIR / 'skills/nano-banana-pro/scripts/generate_image.py'
FONT_BOLD = WORKSPACE_DIR / 'skills/youtube-editor/assets/fonts/Paperlogy-ExtraBold.ttf'
TG_MAX_BYTES = 20 * 1024 * 1024


def resolve_source(src: str) -> Path:
    # Only allow HTTPS URLs (block http://)
    if src.startswith('http://'):
        raise ValueError(f"Insecure HTTP not allowed. Use HTTPS: {src}")
    if src.startswith('https://'):
        u = urlparse(src)
        slug = unquote(u.path).strip('/')
        p = QUARTZ_ROOT / f"{slug}.md"
        if p.exists():
            return p
        raise FileNotFoundError(f'Cannot map URL to local md: {src} -> {p}')
    p = Path(src)
    if p.exists():
        return p
    raise FileNotFoundError(src)


def extract_topics(text: str, n: int = 6):
    topics = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith('### '):
            t = s[4:].strip()
            if any(k in t for k in ['TOP 3', '한줄 요약']):
                continue
            t = re.sub(r'^[0-9]+[.)]?\s*', '', t)
            t = re.sub(r'^[0-9️⃣]+\s*', '', t)
            topics.append(t)
    seen, out = set(), []
    for t in topics:
        k = t.lower()
        if k in seen:
            continue
        seen.add(k)
        out.append(t)
    return out[:n]


def week_label_from_filename(name: str) -> str:
    m = re.search(r'QuickView[-_](\d{2})(\d{2})[-_](\d+)주', name)
    if not m:
        return '이번 주'
    yy, mm, wk = m.groups()
    return f"20{yy}년 {int(mm)}월 {int(wk)}주"


def make_youtube_copy(week_label: str, topics: list[str]):
    core = topics[0] if topics else '이번 주 AI 핵심 이슈'
    titles = [
        f"{week_label} AI 딥다이브 | 바쁜 직장인용 20분 실전 적용",
        f"{core}부터 실행법까지: {week_label} AI 팟캐스트",
        f"캘리 박사 x 닉 교수 | {week_label} AI 뉴스, 오늘 바로 적용",
    ]

    stamps = []
    for i, t in enumerate(topics[:5], 1):
        mm = (i - 1) * 3
        stamps.append(f"{mm:02d}:00 {t}")

    desc = []
    desc.append(f"이번 에피소드는 {week_label} AI 이슈를 '바쁜 직장인 실무' 관점으로 재해석합니다.")
    desc.append("캘리 박사(심리/정신과) x 닉 교수(정보통신/AI) 듀엣 토론으로, 1번 듣고 바로 적용 가능한 액션을 제시합니다.")
    desc.append('')
    desc.append('⏱️ 타임라인')
    desc.extend(stamps or ['00:00 이번 주 핵심 브리핑'])
    desc.append('')
    desc.append('✅ 오늘의 실전 체크리스트')
    desc.append('- 업무를 아이디어/정리/검수 3단계로 분리')
    desc.append('- 3-2-1 검증 루틴으로 오답 리스크 차단')
    desc.append('- 하루 20분(5분x4칸) 실행 루틴 도입')
    desc.append('')
    desc.append('#AI뉴스 #직장인AI #NotebookLM #AI자동화 #생산성')
    return titles, '\n'.join(desc)


def generate_bg_with_skill(prompt: str, out_path: Path, resolution: str = '1K'):
    api_key = os.environ.get('GEMINI_API_KEY') or os.environ.get('NANO_BANANA_KEY')
    if not api_key:
        raise RuntimeError('Set GEMINI_API_KEY or NANO_BANANA_KEY')
    if not NANO_SCRIPT.exists():
        raise FileNotFoundError(f'NANO script missing: {NANO_SCRIPT}')

    # Security hardening: provide API key via environment, not CLI args
    # (prevents exposure via process listings).
    env = os.environ.copy()
    env['GEMINI_API_KEY'] = api_key

    cmd = [
        'uv', 'run', str(NANO_SCRIPT),
        '--prompt', prompt,
        '--filename', str(out_path),
        '--resolution', resolution,
    ]
    subprocess.run(cmd, check=True, env=env, timeout=600)


def _fonts():
    if FONT_BOLD.exists():
        return (
            ImageFont.truetype(str(FONT_BOLD), 74),
            ImageFont.truetype(str(FONT_BOLD), 46),
            ImageFont.truetype(str(FONT_BOLD), 34),
            ImageFont.truetype(str(FONT_BOLD), 28),
        )
    d = ImageFont.load_default()
    return d, d, d, d


def compose_thumbnail(bg: Path, out_path: Path, week_label: str, topics: list[str]):
    img = Image.open(bg).convert('RGB').resize((1280, 720))
    overlay = Image.new('RGBA', (1280, 720), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    for y in range(720):
        a = int(180 * (y / 720))
        d.line([(0, y), (1280, y)], fill=(0, 0, 0, a))

    f1, f2, f3, f4 = _fonts()

    d.text((56, 42), '일하는 AI : AI DEEP DIVE', font=f2, fill=(255, 255, 255, 235))
    d.text((56, 360), '바쁜 직장인, 오늘 바로 적용', font=f1, fill=(255, 255, 255, 255))
    d.text((56, 455), f'{week_label} · 캘리 박사 × 닉 교수', font=f3, fill=(180, 255, 220, 255))

    key_caps = [t.strip('🎬🚨🗽💥🚀📊💼🌍🤖🐰💰📉🏢 ').strip() for t in topics[:2]]
    y = 530
    for cap in key_caps:
        cap = cap[:42]
        d.rounded_rectangle((56, y, 1220, y + 56), radius=16, fill=(0, 0, 0, 160))
        d.text((78, y + 12), f'• {cap}', font=f4, fill=(255, 255, 255, 245))
        y += 66

    final = Image.alpha_composite(img.convert('RGBA'), overlay)
    final.convert('RGB').save(out_path)


def compose_telegram_card(bg: Path, out_path: Path, week_label: str, title: str, topics: list[str]):
    img = Image.open(bg).convert('RGB').resize((1280, 720))
    overlay = Image.new('RGBA', (1280, 720), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # darker card area
    d.rounded_rectangle((40, 40, 1240, 680), radius=26, fill=(0, 0, 0, 130))

    f1, f2, f3, f4 = _fonts()
    d.text((72, 74), '일하는 AI : AI DEEP DIVE', font=f3, fill=(190, 255, 230, 255))
    d.text((72, 124), title[:38], font=f2, fill=(255, 255, 255, 255))
    d.text((72, 188), f'{week_label} · 캘리 박사 × 닉 교수', font=f4, fill=(230, 230, 230, 255))

    y = 258
    for t in topics[:4]:
        txt = t.strip('🎬🚨🗽💥🚀📊💼🌍🤖🐰💰📉🏢 ').strip()[:54]
        d.rounded_rectangle((72, y, 1190, y + 74), radius=14, fill=(0, 0, 0, 130))
        d.text((94, y + 19), f'• {txt}', font=f4, fill=(255, 255, 255, 245))
        y += 88

    d.text((72, 636), '요약+핵심포인트 영상 (텔레그램 20MB 이하)', font=f4, fill=(180, 220, 255, 255))

    final = Image.alpha_composite(img.convert('RGBA'), overlay)
    final.convert('RGB').save(out_path)


def encode_mp4_from_image(image_path: Path, out_mp4: Path, duration_sec: int = 16, crf: int = 31, scale: str = '1280:720'):
    cmd = [
        'ffmpeg', '-y',
        '-loop', '1',
        '-i', str(image_path),
        '-t', str(duration_sec),
        '-vf', f'scale={scale},format=yuv420p',
        '-c:v', 'libx264',
        '-preset', 'veryfast',
        '-crf', str(crf),
        '-pix_fmt', 'yuv420p',
        '-movflags', '+faststart',
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)


def build_telegram_preview_mp4(card_png: Path, out_mp4: Path):
    # pass 1
    encode_mp4_from_image(card_png, out_mp4, duration_sec=16, crf=31, scale='1280:720')
    if out_mp4.stat().st_size <= TG_MAX_BYTES:
        return

    # pass 2 fallback (smaller)
    encode_mp4_from_image(card_png, out_mp4, duration_sec=14, crf=36, scale='960:540')
    if out_mp4.stat().st_size <= TG_MAX_BYTES:
        return

    # pass 3 hard fallback
    encode_mp4_from_image(card_png, out_mp4, duration_sec=12, crf=40, scale='854:480')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', required=True, help='QuickView md path or wk URL')
    ap.add_argument('--outdir', default='', help='output directory')
    ap.add_argument('--no-image', action='store_true', help='skip thumbnail/video generation')
    args = ap.parse_args()

    src = resolve_source(args.source)
    text = src.read_text(encoding='utf-8', errors='ignore')

    ts = dt.datetime.now().strftime('%Y%m%d_%H%M%S')
    outdir = Path(args.outdir) if args.outdir else WORKSPACE_DIR / 'media_work' / f'podcast_pkg_{ts}'
    outdir.mkdir(parents=True, exist_ok=True)

    week_label = week_label_from_filename(src.name)
    topics = extract_topics(text)
    titles, description = make_youtube_copy(week_label, topics)

    (outdir / 'source_used.txt').write_text(str(src), encoding='utf-8')
    (outdir / 'topics.txt').write_text('\n'.join(topics), encoding='utf-8')
    (outdir / 'youtube_title_options.txt').write_text('\n'.join([f'{i+1}. {t}' for i, t in enumerate(titles)]), encoding='utf-8')
    (outdir / 'youtube_description.txt').write_text(description, encoding='utf-8')

    if not args.no_image:
        bg = outdir / 'thumbnail_bg.png'
        final = outdir / 'thumbnail_final.png'
        card = outdir / 'telegram_preview_card.png'
        preview_mp4 = outdir / 'telegram_preview.mp4'

        prompt = (
            'YouTube thumbnail background, Korean AI discussion show, '
            'futuristic newsroom + warm studio lighting, two host silhouettes in conversation, '
            'high contrast, cinematic, clean composition, no text, no logo, 16:9'
        )
        generate_bg_with_skill(prompt, bg, resolution='1K')
        compose_thumbnail(bg, final, week_label, topics)
        compose_telegram_card(bg, card, week_label, titles[0], topics)
        build_telegram_preview_mp4(card, preview_mp4)

        size_mb = round(preview_mp4.stat().st_size / (1024 * 1024), 2)
        (outdir / 'telegram_preview_meta.txt').write_text(
            f'file={preview_mp4}\nsize_mb={size_mb}\nmax_mb=20\n',
            encoding='utf-8',
        )

    print(f'OUTPUT_DIR={outdir}')


if __name__ == '__main__':
    main()
```

### scripts/gemini_multispeaker_tts.py

```python
#!/usr/bin/env python3
"""
Generate natural dual-speaker TTS via Gemini and export MP3.

Input supports:
- Speaker labels (e.g., "Callie: ...", "Nick: ...")
- [F1]/[M2] block format
"""

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from urllib import error, request


def get_api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("NANO_BANANA_KEY")
    if not key:
        raise RuntimeError("Set GEMINI_API_KEY (or NANO_BANANA_KEY)")
    return key


def normalize_dialogue(text: str, female_name: str, male_name: str) -> str:
    t = text.strip()

    # [F1] ... [M2] -> Name: ...
    if re.search(r"^\[(F|M)\d+\]", t, re.M):
        pat = re.compile(r"^\[(F|M)\d+\]\n", re.M)
        ms = list(pat.finditer(t))
        lines = []
        for i, m in enumerate(ms):
            start = m.end()
            end = ms[i + 1].start() if i + 1 < len(ms) else len(t)
            content = t[start:end].strip().replace("\n", " ")
            speaker = female_name if m.group(1) == "F" else male_name
            if content:
                lines.append(f"{speaker}: {content}")
        return "\n".join(lines)

    # already labeled
    if re.search(r"^\w[^:]{0,30}:", t, re.M):
        return t

    # fallback single narrator
    return f"{female_name}: {t}"


def call_gemini_tts(
    dialogue_text: str,
    model: str,
    female_name: str,
    female_voice: str,
    male_name: str,
    male_voice: str,
    timeout_seconds: int,
    retries: int,
) -> bytes:
    key = get_api_key()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

    prompt = (
        "You are voicing a Korean web drama scene (realistic K-drama style). "
        "Act naturalistic and restrained: no announcer tone, no exaggerated acting, no forced cuteness. "
        "Keep pauses subtle and human. "
        "IMPORTANT: Ignore and DO NOT speak any stage directions in parentheses/brackets (e.g., '(...)', '[...]'). "
        "Speak ONLY the dialogue content after each 'Speaker:' label. "
        "Do not read markdown symbols.\n\n"
        + dialogue_text
    )

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "multiSpeakerVoiceConfig": {
                    "speakerVoiceConfigs": [
                        {
                            "speaker": female_name,
                            "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": female_voice}},
                        },
                        {
                            "speaker": male_name,
                            "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": male_voice}},
                        },
                    ]
                }
            },
        },
    }

    body = json.dumps(payload).encode("utf-8")
    req = request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": key,
        },
    )

    last_err = None
    for attempt in range(1, retries + 1):
        try:
            with request.urlopen(req, timeout=timeout_seconds) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            try:
                b64 = data["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
            except Exception as e:
                raise RuntimeError(f"Unexpected Gemini response: {data}") from e
            # SECURITY NOTE: base64 decode is used ONLY for Gemini API audio response.
            # The API returns PCM audio data as base64-encoded string in JSON.
            # This is a standard practice for binary data in JSON responses.
            return base64.b64decode(b64)

        except error.HTTPError as e:
            last_err = e
            # retry for 429/5xx
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(min(8, 1.5 * attempt))
                continue
            raise
        except Exception as e:
            last_err = e
            if attempt < retries:
                time.sleep(min(8, 1.5 * attempt))
                continue
            raise

    raise RuntimeError(f"Gemini TTS failed after retries: {last_err}")


def to_wav_and_mp3(pcm_bytes: bytes, out_prefix: Path):
    pcm = out_prefix.with_suffix(".pcm")
    wav = out_prefix.with_suffix(".wav")
    mp3 = out_prefix.with_suffix(".mp3")

    pcm.write_bytes(pcm_bytes)

    subprocess.run(
        ["ffmpeg", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(pcm), str(wav)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        timeout=600,
    )
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(wav), "-codec:a", "libmp3lame", "-q:a", "4", str(mp3)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        timeout=600,
    )
    return pcm, wav, mp3


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input-file", help="dialogue text file")
    ap.add_argument("--text", help="dialogue text")
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--basename", default="podcast_dualvoice")
    ap.add_argument("--model", default="gemini-2.5-flash-preview-tts")
    ap.add_argument("--female-name", default="Callie")
    # NOTE: voice mapping calibrated from user feedback (2026-02-10)
    # Callie(female) -> Kore, Nick(male) -> Puck
    ap.add_argument("--female-voice", default="Kore")
    ap.add_argument("--male-name", default="Nick")
    ap.add_argument("--male-voice", default="Puck")
    ap.add_argument("--timeout-seconds", type=int, default=120)
    ap.add_argument("--retries", type=int, default=3)
    ap.add_argument("--keep-intermediate", action="store_true")
    args = ap.parse_args()

    if not args.input_file and not args.text:
        print("Provide --input-file or --text", file=sys.stderr)
        sys.exit(1)

    if args.input_file:
        raw = Path(args.input_file).read_text(encoding="utf-8", errors="ignore")
    else:
        raw = args.text

    dialogue = normalize_dialogue(raw, args.female_name, args.male_name)
    pcm_bytes = call_gemini_tts(
        dialogue,
        model=args.model,
        female_name=args.female_name,
        female_voice=args.female_voice,
        male_name=args.male_name,
        male_voice=args.male_voice,
        timeout_seconds=args.timeout_seconds,
        retries=args.retries,
    )

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    out_prefix = outdir / args.basename

    pcm, wav, mp3 = to_wav_and_mp3(pcm_bytes, out_prefix)

    if not args.keep_intermediate:
        pcm.unlink(missing_ok=True)
        wav.unlink(missing_ok=True)

    print(f"MP3={mp3.resolve()}")


if __name__ == "__main__":
    main()
```

### scripts/render_subtitled_video.py

```python
#!/usr/bin/env python3
"""
Render subtitle-overlaid MP4 from static thumbnail + audio + srt.
Supports subtitle timing shift and custom fonts.
"""

import argparse
import re
import subprocess
from pathlib import Path


def srt_to_sec(h, m, s, ms):
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def sec_to_srt(t: float) -> str:
    if t < 0:
        t = 0
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    if ms >= 1000:
        s += 1
        ms = 0
    if s >= 60:
        m += 1
        s = 0
    if m >= 60:
        h += 1
        m = 0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def shift_srt(in_path: Path, out_path: Path, shift_ms: int):
    text = in_path.read_text(encoding="utf-8", errors="ignore")
    shift = shift_ms / 1000.0
    pat = re.compile(r"(\d\d):(\d\d):(\d\d),(\d\d\d) --> (\d\d):(\d\d):(\d\d),(\d\d\d)")

    def repl(m):
        st = srt_to_sec(*m.groups()[:4]) + shift
        ed = srt_to_sec(*m.groups()[4:]) + shift
        if ed - st < 0.35:
            ed = st + 0.35
        return f"{sec_to_srt(st)} --> {sec_to_srt(ed)}"

    out_path.write_text(pat.sub(repl, text), encoding="utf-8")


def ff_escape(p: Path) -> str:
    s = str(p)
    s = s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
    return s


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=nokey=1:noprint_wrappers=1",
            str(path),
        ],
        text=True,
        timeout=60,
    ).strip()
    return float(out)


def human_size(num_bytes: int) -> str:
    units = ["B", "KB", "MB", "GB"]
    size = float(num_bytes)
    for u in units:
        if size < 1024 or u == units[-1]:
            return f"{size:.1f}{u}" if u != "B" else f"{int(size)}B"
        size /= 1024
    return f"{num_bytes}B"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--image", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--srt", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--fonts-dir", default="/home/tw2/.openclaw/workspace/archive/fonts")
    ap.add_argument("--font-name", default="Do Hyeon")
    ap.add_argument("--font-size", type=int, default=27)
    ap.add_argument("--margin-v", type=int, default=56)
    ap.add_argument("--shift-ms", type=int, default=0, help="negative = earlier")
    ap.add_argument("--crf", type=int, default=28)
    args = ap.parse_args()

    image = Path(args.image)
    audio = Path(args.audio)
    srt = Path(args.srt)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    srt_used = srt
    if args.shift_ms != 0:
        srt_used = output.with_suffix(".shifted.srt")
        shift_srt(srt, srt_used, shift_ms=args.shift_ms)

    style = (
        f"FontName={args.font_name},FontSize={args.font_size},"
        "PrimaryColour=&H00FFFFFF,OutlineColour=&H00222222,BackColour=&H4A000000,"
        f"BorderStyle=3,Outline=1,Shadow=0,MarginV={args.margin_v},Alignment=2"
    )

    vf = (
        "scale=1280:720,"
        f"subtitles='{ff_escape(srt_used)}':"
        f"fontsdir='{ff_escape(Path(args.fonts_dir))}':"
        f"force_style='{style}'"
    )

    cmd = [
        "ffmpeg",
        "-y",
        "-loop",
        "1",
        "-framerate",
        "1",
        "-i",
        str(image),
        "-i",
        str(audio),
        "-vf",
        vf,
        "-r",
        "1",
        "-c:v",
        "libx264",
        "-preset",
        "veryfast",
        "-crf",
        str(args.crf),
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "96k",
        "-shortest",
        "-movflags",
        "+faststart",
        str(output),
    ]

    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=1800)

    size = human_size(output.stat().st_size)
    dur = probe_duration(output)
    print(f"OUT={output.resolve()}")
    print(f"SIZE={size}")
    print(f"DURATION={dur:.3f}")


if __name__ == "__main__":
    main()
```

### scripts/split_script_for_tts.py

```python
#!/usr/bin/env python3
"""
Split a long podcast script into 4~6 TTS-ready text files.
"""

import argparse
import re
from pathlib import Path


def normalize(text: str) -> str:
    text = re.sub(r'```[\s\S]*?```', '', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def split_by_paragraphs(text: str, target_parts: int = 5):
    paras = [p.strip() for p in text.split('\n\n') if p.strip()]
    total = sum(len(p) for p in paras)
    if total == 0:
        return []
    chunk_size = max(1200, total // target_parts)

    parts, cur, cur_len = [], [], 0
    for p in paras:
        if cur_len + len(p) > chunk_size and cur:
            parts.append('\n\n'.join(cur))
            cur, cur_len = [p], len(p)
        else:
            cur.append(p)
            cur_len += len(p)
    if cur:
        parts.append('\n\n'.join(cur))

    while len(parts) > 6:
        parts[-2] = parts[-2] + '\n\n' + parts[-1]
        parts.pop()
    while len(parts) < 4 and len(parts) > 1:
        half = parts.pop()
        mid = len(parts[-1]) // 2
        parts[-1], first = parts[-1][:mid], parts[-1][mid:]
        parts.append(first + '\n\n' + half)

    return parts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True, help='script markdown/txt path')
    ap.add_argument('--outdir', required=True, help='output dir')
    ap.add_argument('--parts', type=int, default=5, help='target split count (default 5)')
    args = ap.parse_args()

    inp = Path(args.input)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    text = normalize(inp.read_text(encoding='utf-8', errors='ignore'))
    parts = split_by_paragraphs(text, target_parts=args.parts)

    for i, part in enumerate(parts, 1):
        (outdir / f'tts_part_{i}.txt').write_text(part, encoding='utf-8')

    print(f'PARTS={len(parts)}')
    print(f'OUTDIR={outdir.resolve()}')


if __name__ == '__main__':
    main()
```

