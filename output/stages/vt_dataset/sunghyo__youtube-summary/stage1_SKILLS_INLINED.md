---
name: youtube-summary
description: Summarize YouTube videos into structured Markdown with youtube2md, including chaptered notes, timestamp links, and key takeaways. Use when the user provides one or more YouTube URLs and asks for summaries, study notes, language-specific summaries, transcript extraction, or machine-readable JSON output.
---

# YouTube Summary (youtube2md)

Use the official `youtube2md` CLI behavior from the repository.

## Runtime + security prerequisites

- Require **Node.js 18+**.
- Require `npx` when using runtime npm execution mode (default).
- Require **python3** for transcript text preparation (`prepare.py`) in extract mode.
- Default runner is **hard-pinned** to `youtube2md@1.0.1` (not overridable by env flags).
- For stricter environments, disable runtime npm downloads with `YOUTUBE2MD_NO_RUNTIME_INSTALL=1` and provide a preinstalled `youtube2md` binary (or set `YOUTUBE2MD_BIN`).
- `OPENAI_API_KEY` enables full summarization mode; transcript/content may be sent to OpenAI through youtube2md’s workflow.
  - For sensitive content, omit `OPENAI_API_KEY` and use extract mode.
- In sensitive environments, audit the upstream `youtube2md` package and dependencies before enabling runtime downloads.

See `references/security.md` before first-time install/enable.

## Workflow

1. Validate input
   - Accept `youtube.com` and `youtu.be` URLs.
   - If URLs are missing, ask for one URL per line.

2. Choose mode
   - **Full mode**: generates Markdown.
     - Use when `OPENAI_API_KEY` is available and external API use is acceptable.
   - **Extract mode** (`--extract-only`): outputs transcript JSON and prepares transcript text (`.txt`).
     - Use when API key is unavailable or when transcript-only output is requested.
   - Prefer a **no-error path**: check key first and run extract directly when key is missing.

3. Run converter
   - Preferred runner script:
     - `scripts/run_youtube2md.sh <url> full [output_md_path] [language] [model]`
       - If `OPENAI_API_KEY` is missing, runner auto-falls back to extract mode by default.
     - `scripts/run_youtube2md.sh <url> extract [output_json_path]`
   - Optional machine-readable CLI output:
     - `YOUTUBE2MD_JSON=1 scripts/run_youtube2md.sh <url> full`
     - `YOUTUBE2MD_JSON=1 scripts/run_youtube2md.sh <url> extract`
   - Runtime controls:
     - Package target is fixed to `youtube2md@1.0.1`
     - Disable runtime npm download: `YOUTUBE2MD_NO_RUNTIME_INSTALL=1`
     - Use explicit local command/path: `YOUTUBE2MD_BIN=<cmd-or-path>`
   - Direct CLI equivalent:
     - Runtime install path: `npx --yes youtube2md@1.0.1 --url <url> [--out <path>] [--lang <language>] [--model <model>]`
     - Preinstalled binary path: `youtube2md --url <url> [--out <path>] [--lang <language>] [--model <model>]`
     - Add `--extract-only` for transcript-only mode.

4. Verify output
   - Full mode: Markdown file exists and is non-empty.
   - Extract mode: JSON file exists and is non-empty.
   - Extract mode: prepared TXT file exists and is non-empty.
   - If using `--json`, parse `ok: true/false` and handle error `code`.

5. Respond to the user
   - Follow `references/output-format.md` as the default response shape.
   - Follow `references/summarization-behavior.md` for source policy and chapter/takeaway density.
   - Do **not** include generated local file path(s) in normal user-facing replies.
   - Share file paths only when explicitly requested by the user (e.g., debugging/export workflows).
   - **Summary source policy:**
     - Full mode succeeded → use youtube2md Markdown output as the summary source.
     - Non-full mode (extract) → use prepared `.txt` transcript text as the summary source.
   - Keep user-facing flow smooth: if key is missing, use extract output and summarize from `.txt` without surfacing avoidable tool-error noise.

## Multi-video requests

- Process URLs sequentially.
- Return per-video summary results (omit local file paths unless requested).
- If any fail, report successful items first, then failures with fixes.

## Built-in behavior to trust

- Default output paths:
  - Full mode: `./summaries/<video_id>.md`
  - Extract mode: `./summaries/<video_id>.json`
  - Local runner post-process (extract): `./summaries/<video_id>.txt` via `prepare.py`

## Resources

- CLI runner: `scripts/run_youtube2md.sh`
- Transcript text prep: `prepare.py`
- Output guidance: `references/output-format.md`
- Behavior reference: `references/summarization-behavior.md`
- Security/install notes: `references/security.md`
- Troubleshooting and error codes: `references/troubleshooting.md`

## [Additional Markdown]

### references/output-format.md

# Output format

Use this format when returning a video summary to the user.

## Preferred structure (Markdown)

```md
# <Video Title>

> [Watch on YouTube](<canonical_url>) | Duration: <MM:SS> | Published: <YYYY-MM-DD>

## Summary
<1 dense paragraph (5-9 sentences) covering: context, setup/use, measurements, comparison, conclusion>

## Chapters
### <Chapter 1 title>
- <fact-based bullet>
- <fact-based bullet>

### <Chapter 2 title>
- <fact-based bullet>
- <fact-based bullet>

## Key Takeaways
- <practical takeaway>
- <practical takeaway>
- <practical takeaway>
```

## Section rules

- **Summary**: write one compact narrative paragraph, not fragmented mini-bullets.
- **Chapters**: chronological sections with short headings; each section should have 2-4 bullets.
- **Key Takeaways**: 6-10 bullets, practical and decision-oriented.
- Keep numbers/units explicit when present (price, speed, ping, watts, distance, dates).

## Source-policy-aware usage

- **Full mode succeeded**: treat youtube2md Markdown output (`.md`) as canonical and use it directly.
- **Non-full mode (extract)**: summarize from prepared transcript text (`.txt`) generated by `prepare.py`.

## File path visibility

- By default, do **not** include local generated file paths (`.md/.json/.txt`) in user-facing summary messages.
- Include file paths only when the user explicitly asks for them.

### references/security.md

# Security and installation considerations

Review this before installing or enabling the skill.

## 1) Runtime dependencies are mandatory

The runner relies on:

- Node.js 18+
- `python3` (for transcript text preparation via `prepare.py`)
- `npx` **only when using runtime npm execution mode** (default)

If these are missing, conversion or transcript post-processing will fail.

## 2) Runtime package execution risk

By default, the skill executes `youtube2md` through `npx`, which downloads and runs code from npm at execution time.

Current hardening default:

- package target is hard-pinned to `youtube2md@1.0.1`

This reduces churn compared with unpinned or `@latest` targets, but still requires trust in npm supply chain and transitive dependencies.

For stricter environments, prefer one of:

- disable runtime installs (`YOUTUBE2MD_NO_RUNTIME_INSTALL=1`) and use a preinstalled local `youtube2md`
- set explicit trusted binary path (`YOUTUBE2MD_BIN`)
- vendor a reviewed CLI/binary
- use a vetted internal package mirror
- audit and pin approved package versions

## 3) OPENAI_API_KEY data exposure boundary

Providing `OPENAI_API_KEY` enables full summarization mode in youtube2md workflows.

Practical implication:

- transcript text and/or related content may be sent to OpenAI APIs.

If content is sensitive, do not set `OPENAI_API_KEY`; use extract-only mode and summarize locally from prepared transcript text.

## 4) Upstream trust and review

`prepare.py` and local shell script are simple and readable, but the highest trust boundary is still the upstream `youtube2md` npm package and its dependencies.

Before production use in sensitive environments:

- review upstream source and release history
- verify dependency tree and lock strategy
- define an update cadence and re-audit process

## Recommended maintainer actions

1. Keep runtime dependencies explicit in skill docs (`Node.js/python3`, plus `npx` when runtime mode is enabled).
2. Keep package target fixed at `youtube2md@1.0.1` unless there is an explicit reviewed version bump.
3. For sensitive systems, prefer `YOUTUBE2MD_NO_RUNTIME_INSTALL=1` (or `YOUTUBE2MD_BIN`) to avoid runtime npm execution.
4. Document `OPENAI_API_KEY` behavior as an explicit data-sharing choice.
5. Re-audit upstream package versions before bumping pins.

### references/summarization-behavior.md

# youtube-summary behavior

This file defines how summaries are produced across modes.

## Modes and summary source

- **Full mode** (`run_youtube2md.sh <url> full ...`)
  - `youtube2md` generates Markdown summary output.
  - Use generated `.md` as the canonical summary source.
  - Do not re-summarize from raw transcript unless the user asks for a rewritten style.

- **Extract mode** (`run_youtube2md.sh <url> extract ...`)
  - `youtube2md` generates transcript JSON.
  - Runner then executes `prepare.py` to generate transcript text (`.txt`) from `segments[].text`.
  - Summarize using the prepared `.txt` as the primary source.

## Extract-mode summarization workflow

1. Load metadata (title, duration, publish date, URL/video id) from JSON when available.
2. Load transcript text from `.txt`.
3. Build a structured summary in this order:
   - `## Summary` (single dense paragraph)
   - `## Chapters` (chronological thematic sections)
   - `## Key Takeaways` (practical bullets)
4. Preserve factual values exactly when mentioned (prices, throughput, ping, wattage, dates).

## Chaptering heuristics

- Prefer **3-7 chapters** for ~10-30 minute videos.
- Use concise section titles (topic/action based).
- Keep each chapter bullet list factual (2-4 bullets).
- Avoid duplicate bullets across chapters.

## Key takeaways heuristics

- Prefer **6-10 takeaways**.
- Prioritize user-facing decisions:
  - when to use / when not to use
  - performance expectations and variability
  - cost and operational tradeoffs
- Include caveats and constraints (installation conditions, environment assumptions).

## Quality guardrails

- Do not hallucinate specs, pricing, benchmarks, or policy claims.
- If transcript quality is noisy, still extract stable facts and explicitly mark uncertain details.
- Keep summary language aligned with transcript/user language (Korean transcript → Korean summary unless requested otherwise).

### references/troubleshooting.md

# Troubleshooting

Use `--json` when possible to get structured errors.

## Quick checks

- Node.js 18+ installed
- `python3` available (required for `prepare.py` transcript text output)
- Runtime mode check:
  - default runtime install mode → `npx` available
  - strict local mode (`YOUTUBE2MD_NO_RUNTIME_INSTALL=1`) → `youtube2md` available on PATH
  - explicit command mode (`YOUTUBE2MD_BIN=...`) → command/path is executable
- URL is a valid YouTube link
- `OPENAI_API_KEY` set for full mode
- Runner uses fixed package target: `youtube2md@1.0.1`

## Common failures and fixes

### 1) `npx` not found (runtime install mode)

Fix:
- Install Node.js 18+
- Verify with `npx --version`
- Or switch to strict local mode:
  - `YOUTUBE2MD_NO_RUNTIME_INSTALL=1` and ensure `youtube2md` exists on PATH

### 2) `python3` not found (extract mode text prep)

Symptom:
- Extract JSON is created but `.txt` transcript is missing

Fix:
- Install Python 3
- Verify with `python3 --version`
- Re-run extract mode so `prepare.py` can generate `.txt`

### 3) Full mode without API key

Symptom:
- OpenAI auth error / missing key

Fix:
- Default runner behavior auto-falls back to extract mode when key is missing.
- To force hard-fail behavior instead, set:
  - `YOUTUBE2MD_ALLOW_EXTRACT_FALLBACK=0`
- If you want full summary output, set `OPENAI_API_KEY` and rerun full mode.

### 4) Transcript unavailable

Symptom:
- Captions not available and fallback also fails

Fix:
- Retry later / try another video
- For Whisper fallback paths, ensure `OPENAI_API_KEY` is set

### 5) OpenAI rate limit

Fix:
- Retry after backoff
- Optionally use a different model (`--model`)

### 6) Output file missing / write failure

Fix:
- Provide explicit writable path:
  - Full: `scripts/run_youtube2md.sh <url> full ./summaries/custom.md`
  - Extract: `scripts/run_youtube2md.sh <url> extract ./summaries/custom.json`

### 7) Package trust / version policy

Symptom:
- Security policy blocks runtime installs or unreviewed npm execution

Fix:
- Keep fixed package target (`youtube2md@1.0.1`) unless a reviewed version bump is intentionally applied in the script.
- For stricter controls, disable runtime install (`YOUTUBE2MD_NO_RUNTIME_INSTALL=1`) or set trusted binary path (`YOUTUBE2MD_BIN`).
- See `references/security.md` for installation-time risk decisions.

## Structured error codes (`--json`)

- `E_TRANSCRIPT_UNAVAILABLE`
- `E_OPENAI_AUTH`
- `E_OPENAI_RATE_LIMIT`
- `E_WHISPER_FAILED`
- `E_NETWORK`
- `E_WRITE_FAILED`

## Recovery response pattern

1. State what failed in one line.
2. Give one concrete retry/fix command.
3. Ask whether to retry automatically.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sunghyo",
  "slug": "youtube-summary",
  "displayName": "YouTube Summary",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771435065016,
    "commit": "https://github.com/openclaw/skills/commit/91f1829f732a9adb50a804bf7e6b22ff98320c10"
  },
  "history": []
}
```

### prepare.py

```python
#!/usr/bin/env python3
"""
prepare.py

Extract only the `text` fields from youtube2md extract-mode JSON
and save them into a plain text file.

Usage:
  python3 prepare.py <input_json> [output_txt]

Examples:
  python3 prepare.py summaries/uJT_V5dS7zA.json
  python3 prepare.py summaries/uJT_V5dS7zA.json summaries/uJT_V5dS7zA.txt
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) not in (2, 3):
        print("Usage: python3 prepare.py <input_json> [output_txt]", file=sys.stderr)
        return 1

    input_path = Path(sys.argv[1]).expanduser().resolve()
    if len(sys.argv) == 3:
        output_path = Path(sys.argv[2]).expanduser().resolve()
    else:
        output_path = input_path.with_suffix(".txt")

    if not input_path.exists():
        print(f"ERROR: input not found: {input_path}", file=sys.stderr)
        return 2

    try:
        data = json.loads(input_path.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"ERROR: failed to read JSON: {e}", file=sys.stderr)
        return 3

    segments = data.get("segments")
    if not isinstance(segments, list):
        print("ERROR: invalid format (missing list: segments)", file=sys.stderr)
        return 4

    texts: list[str] = []
    for item in segments:
        if isinstance(item, dict):
            text = item.get("text")
            if isinstance(text, str):
                cleaned = " ".join(text.split())
                if cleaned:
                    texts.append(cleaned)

    if not texts:
        print("ERROR: no text found in segments", file=sys.stderr)
        return 5

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(texts) + "\n", encoding="utf-8")

    print(f"OK: wrote {len(texts)} lines")
    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/run_youtube2md.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   run_youtube2md.sh <youtube_url> [mode] [output_path] [language] [model]
#
# mode:
#   full    -> summarize to Markdown (requires OPENAI_API_KEY)
#   extract -> transcript JSON only (--extract-only) + run prepare.py to build .txt
#
# Examples:
#   run_youtube2md.sh "https://youtu.be/VIDEO_ID"
#   run_youtube2md.sh "https://youtu.be/VIDEO_ID" full ./summaries/video.md Korean gpt-5-mini
#   run_youtube2md.sh "https://youtu.be/VIDEO_ID" extract ./summaries/video.json
#
# Optional env flags:
#   YOUTUBE2MD_JSON=1               add --json for machine-readable success/error output
#   YOUTUBE2MD_STDOUT=1             add --stdout (do not write file)
#   YOUTUBE2MD_OUT_DIR              add --out-dir <dir>
#   YOUTUBE2MD_ALLOW_EXTRACT_FALLBACK=1 (default) auto-switch full -> extract when OPENAI_API_KEY is missing
#   YOUTUBE2MD_NO_RUNTIME_INSTALL=0 when set to 1, do not use npx install; require local youtube2md binary
#   YOUTUBE2MD_BIN=<cmd/path>       explicit youtube2md command to run (bypasses npx)

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
PREPARE_PY="$SKILL_DIR/prepare.py"
YOUTUBE2MD_PACKAGE="youtube2md@1.0.1"
YOUTUBE2MD_NO_RUNTIME_INSTALL="${YOUTUBE2MD_NO_RUNTIME_INSTALL:-0}"
YOUTUBE2MD_BIN="${YOUTUBE2MD_BIN:-}"

run_youtube2md_cli() {
  local -a cli_args=("$@")

  if [[ -n "$YOUTUBE2MD_BIN" ]]; then
    if ! command -v "$YOUTUBE2MD_BIN" >/dev/null 2>&1; then
      echo "ERROR: YOUTUBE2MD_BIN command not found: $YOUTUBE2MD_BIN"
      return 12
    fi
    "$YOUTUBE2MD_BIN" "${cli_args[@]}"
    return $?
  fi

  if [[ "$YOUTUBE2MD_NO_RUNTIME_INSTALL" == "1" ]]; then
    if ! command -v youtube2md >/dev/null 2>&1; then
      echo "ERROR: youtube2md is required on PATH when YOUTUBE2MD_NO_RUNTIME_INSTALL=1"
      return 13
    fi
    youtube2md "${cli_args[@]}"
    return $?
  fi

  npx --yes "$YOUTUBE2MD_PACKAGE" "${cli_args[@]}"
}

extract_video_id() {
  local url="$1"
  local id=""

  id="$(printf '%s' "$url" | sed -nE 's#.*[?&]v=([^&#]+).*#\1#p' | head -n1)"
  if [[ -z "$id" ]]; then
    id="$(printf '%s' "$url" | sed -nE 's#.*youtu\.be/([^?&#/]+).*#\1#p' | head -n1)"
  fi
  if [[ -z "$id" ]]; then
    id="$(printf '%s' "$url" | sed -nE 's#.*/shorts/([^?&#/]+).*#\1#p' | head -n1)"
  fi
  if [[ -z "$id" ]]; then
    id="$(printf '%s' "$url" | sed -nE 's#.*/embed/([^?&#/]+).*#\1#p' | head -n1)"
  fi

  printf '%s' "$id"
}

guess_extract_json_path() {
  local url="$1"
  local video_id
  local out_dir

  video_id="$(extract_video_id "$url")"
  out_dir="${YOUTUBE2MD_OUT_DIR:-./summaries}"

  if [[ -n "$video_id" ]]; then
    printf '%s/%s.json' "$out_dir" "$video_id"
  fi
}

URL="${1:-}"
MODE="${2:-full}"
OUTPUT_PATH="${3:-}"
LANGUAGE="${4:-}"
MODEL="${5:-}"

if [[ -z "$URL" ]]; then
  echo "ERROR: missing YouTube URL"
  echo "Usage: run_youtube2md.sh <youtube_url> [mode] [output_path] [language] [model]"
  exit 2
fi

if [[ -z "$YOUTUBE2MD_BIN" && "$YOUTUBE2MD_NO_RUNTIME_INSTALL" != "1" ]]; then
  if ! command -v npx >/dev/null 2>&1; then
    echo "ERROR: npx is required unless YOUTUBE2MD_NO_RUNTIME_INSTALL=1 or YOUTUBE2MD_BIN is set."
    exit 3
  fi
fi

if [[ "$MODE" != "full" && "$MODE" != "extract" ]]; then
  echo "ERROR: mode must be 'full' or 'extract'"
  exit 5
fi

FALLBACK_FROM_FULL=0

if [[ "$MODE" == "full" && -z "${OPENAI_API_KEY:-}" ]]; then
  if [[ "${YOUTUBE2MD_ALLOW_EXTRACT_FALLBACK:-1}" == "1" ]]; then
    echo "WARN: OPENAI_API_KEY is missing; switching to extract mode"
    MODE="extract"
    FALLBACK_FROM_FULL=1

    if [[ -n "$OUTPUT_PATH" ]]; then
      echo "WARN: ignoring full-mode output path during fallback: $OUTPUT_PATH"
      OUTPUT_PATH=""
    fi
  else
    echo "ERROR: OPENAI_API_KEY is required for full mode"
    exit 6
  fi
fi

ARGS=(--url "$URL")

if [[ "$MODE" == "extract" ]]; then
  ARGS+=(--extract-only)
fi

if [[ -n "$OUTPUT_PATH" ]]; then
  mkdir -p "$(dirname "$OUTPUT_PATH")"
  ARGS+=(--out "$OUTPUT_PATH")
fi

if [[ -n "${YOUTUBE2MD_OUT_DIR:-}" ]]; then
  mkdir -p "$YOUTUBE2MD_OUT_DIR"
  ARGS+=(--out-dir "$YOUTUBE2MD_OUT_DIR")
fi

if [[ -n "$LANGUAGE" && "$MODE" == "full" ]]; then
  ARGS+=(--lang "$LANGUAGE")
fi

if [[ -n "$MODEL" && "$MODE" == "full" ]]; then
  ARGS+=(--model "$MODEL")
fi

if [[ "${YOUTUBE2MD_JSON:-0}" == "1" ]]; then
  ARGS+=(--json)
fi

if [[ "${YOUTUBE2MD_STDOUT:-0}" == "1" ]]; then
  ARGS+=(--stdout)
fi

run_youtube2md_cli "${ARGS[@]}"

EXTRACT_JSON_PATH=""
OUTPUT_TXT_PATH=""

if [[ "$MODE" == "extract" && "${YOUTUBE2MD_STDOUT:-0}" != "1" ]]; then
  if [[ -n "$OUTPUT_PATH" ]]; then
    EXTRACT_JSON_PATH="$OUTPUT_PATH"
  else
    EXTRACT_JSON_PATH="$(guess_extract_json_path "$URL")"
  fi

  if [[ -z "$EXTRACT_JSON_PATH" || ! -f "$EXTRACT_JSON_PATH" ]]; then
    SEARCH_DIR="${YOUTUBE2MD_OUT_DIR:-./summaries}"
    if [[ -d "$SEARCH_DIR" ]]; then
      EXTRACT_JSON_PATH="$(ls -1t "$SEARCH_DIR"/*.json 2>/dev/null | head -n1 || true)"
    fi
  fi

  if [[ -n "$EXTRACT_JSON_PATH" && -f "$EXTRACT_JSON_PATH" ]]; then
    if [[ ! -f "$PREPARE_PY" ]]; then
      echo "WARN: prepare.py not found at $PREPARE_PY (skipping .txt preparation)"
    elif ! command -v python3 >/dev/null 2>&1; then
      echo "WARN: python3 not found (skipping .txt preparation)"
    else
      PREPARE_OUTPUT="$(python3 "$PREPARE_PY" "$EXTRACT_JSON_PATH")"
      echo "$PREPARE_OUTPUT"
      OUTPUT_TXT_PATH="$(printf '%s\n' "$PREPARE_OUTPUT" | tail -n1)"
    fi
  else
    echo "WARN: could not locate extract JSON output (skipping .txt preparation)"
  fi
fi

if [[ "${YOUTUBE2MD_STDOUT:-0}" == "1" ]]; then
  echo "OK: youtube2md completed (stdout mode)"
elif [[ "$MODE" == "extract" ]]; then
  if [[ "$FALLBACK_FROM_FULL" == "1" ]]; then
    echo "INFO: completed in extract mode (full-mode fallback)"
  fi
  echo "OK: transcript extracted"

  if [[ -n "$OUTPUT_PATH" ]]; then
    echo "OUTPUT_JSON: $OUTPUT_PATH"
  elif [[ -n "$EXTRACT_JSON_PATH" ]]; then
    echo "OUTPUT_JSON: $EXTRACT_JSON_PATH"
  else
    echo "OUTPUT_JSON: ./summaries/<video_id>.json"
  fi

  if [[ -n "$OUTPUT_TXT_PATH" ]]; then
    echo "OUTPUT_TXT: $OUTPUT_TXT_PATH"
  fi
else
  if [[ -n "$OUTPUT_PATH" ]]; then
    echo "OK: summary generated"
    echo "OUTPUT_MD: $OUTPUT_PATH"
  else
    echo "OK: summary generated (default output under ./summaries/<video_id>.md)"
  fi
fi
```

### summaries/65QSsEIW350.json

```json
{
  "ok": true,
  "videoId": "65QSsEIW350",
  "metadata": {
    "videoId": "65QSsEIW350",
    "title": "🍷 세계 와인계를 뒤흔든 가짜 와인 스캔들과, 이를 도운 인도네시아 최대 금융 사기 사건의 주범  | 루디 쿠르니아완",
    "duration": "8:18",
    "publishDate": "2026-02-13",
    "nativeChapters": []
  },
  "segments": [
    {
      "text": "2000년대 초반 로스앤스 와인",
      "startSeconds": 0.08,
      "durationSeconds": 3.639
    },
    {
      "text": "커뮤니티의 해성처럼 나타나 매월",
      "startSeconds": 1.839,
      "durationSeconds": 3.321
    },
    {
      "text": "100만 달러시 와인을 구입하고",
      "startSeconds": 3.719,
      "durationSeconds": 3.521
    },
    {
      "text": "화려한 바티를 즐기며 슈퍼스타가 된",
      "startSeconds": 5.16,
      "durationSeconds": 3.92
    },
    {
      "text": "아시아인이 있습니다. 중국의",
      "startSeconds": 7.24,
      "durationSeconds": 4.359
    },
    {
      "text": "인도네시아인 루디 크로니아완. 하지만",
      "startSeconds": 9.08,
      "durationSeconds": 3.76
    },
    {
      "text": "루디가 경매 시장에 내놓은",
      "startSeconds": 11.599,
      "durationSeconds": 3
    },
    {
      "text": "3,500만 달러치 희기 와인은",
      "startSeconds": 12.84,
      "durationSeconds": 3.56
    },
    {
      "text": "첨부적인 미각을 보유한 그가 갑싼",
      "startSeconds": 14.599,
      "durationSeconds": 3.201
    },
    {
      "text": "와인들을 조합해 만든 가짜",
      "startSeconds": 16.4,
      "durationSeconds": 3.48
    },
    {
      "text": "와인이었으며 그는 5억 5천만 달러",
      "startSeconds": 17.8,
      "durationSeconds": 3.399
    },
    {
      "text": "가량에 가짜 와인을 만들어",
      "startSeconds": 19.88,
      "durationSeconds": 3.6
    },
    {
      "text": "유통했습니다. 오늘의 수업 내용은",
      "startSeconds": 21.199,
      "durationSeconds": 4.08
    },
    {
      "text": "와인 업계를 뒤든 루드의 가짜 와인",
      "startSeconds": 23.48,
      "durationSeconds": 3.639
    },
    {
      "text": "스캔들과 그의 사기를 후원한 것으로",
      "startSeconds": 25.279,
      "durationSeconds": 3.881
    },
    {
      "text": "지목된 인도네시아 역사상 최대 금융",
      "startSeconds": 27.119,
      "durationSeconds": 4.24
    },
    {
      "text": "사기 사건의 주범인 두 외삼촌에 관한",
      "startSeconds": 29.16,
      "durationSeconds": 5.199
    },
    {
      "text": "이야기입니다.",
      "startSeconds": 31.359,
      "durationSeconds": 3
    },
    {
      "text": "2000년 캘리포니아 로스앤젤레스의",
      "startSeconds": 44.28,
      "durationSeconds": 4.24
    },
    {
      "text": "유명한 와인샵 24살에 젊은 아시아인",
      "startSeconds": 46.039,
      "durationSeconds": 4.441
    },
    {
      "text": "루디가 이곳에 나타납니다. 매일같이",
      "startSeconds": 48.52,
      "durationSeconds": 3.44
    },
    {
      "text": "곳에 방문한 루디는 와인 구매에",
      "startSeconds": 50.48,
      "durationSeconds": 3.68
    },
    {
      "text": "상당한 돈을 썼고 와인샵의 주인뿐만",
      "startSeconds": 51.96,
      "durationSeconds": 3.96
    },
    {
      "text": "아니라 캘리포니아의 유명한 와인",
      "startSeconds": 54.16,
      "durationSeconds": 3.719
    },
    {
      "text": "전문가들과도 친해집니다. 이들을",
      "startSeconds": 55.92,
      "durationSeconds": 3.52
    },
    {
      "text": "놀라게 한 루디의 첨부적인 재능이",
      "startSeconds": 57.879,
      "durationSeconds": 4.121
    },
    {
      "text": "있었으니 그의 엄청난 미각. 누디는",
      "startSeconds": 59.44,
      "durationSeconds": 4.759
    },
    {
      "text": "와인을 한만 마시면 캘리포니아 산인지",
      "startSeconds": 62,
      "durationSeconds": 4.88
    },
    {
      "text": "프랑스산인지 어떤 종류인지 심지어",
      "startSeconds": 64.199,
      "durationSeconds": 4.92
    },
    {
      "text": "빈티지인지 정확하게 맞추었고 시대별",
      "startSeconds": 66.88,
      "durationSeconds": 4.32
    },
    {
      "text": "라벨 디젠과 같은 세부 사항까지 모두",
      "startSeconds": 69.119,
      "durationSeconds": 4.121
    },
    {
      "text": "기억하고 있었습니다. 2001년",
      "startSeconds": 71.2,
      "durationSeconds": 3.72
    },
    {
      "text": "우리는 지역 최고의 와인 전문가들이",
      "startSeconds": 73.24,
      "durationSeconds": 3.559
    },
    {
      "text": "모인 테이스 그룹에 초대받습니다.",
      "startSeconds": 74.92,
      "durationSeconds": 3.559
    },
    {
      "text": "그는 블라인드 테이스에서 완벽히",
      "startSeconds": 76.799,
      "durationSeconds": 3.481
    },
    {
      "text": "가까운 실력을 보여 주었고 매월",
      "startSeconds": 78.479,
      "durationSeconds": 3.361
    },
    {
      "text": "100만 달러치 와인을 구매하며",
      "startSeconds": 80.28,
      "durationSeconds": 3.12
    },
    {
      "text": "캘리포니아 와인 커뮤니티에 이름이",
      "startSeconds": 81.84,
      "durationSeconds": 3.279
    },
    {
      "text": "알려지기 시작합니다. 갑작스럽게",
      "startSeconds": 83.4,
      "durationSeconds": 3.48
    },
    {
      "text": "나타나 엄청난 돈을 쓰며 순식간에",
      "startSeconds": 85.119,
      "durationSeconds": 3.561
    },
    {
      "text": "유명해진 그였지만 그의 배경에",
      "startSeconds": 86.88,
      "durationSeconds": 3.68
    },
    {
      "text": "대해서는 미스텔이 그 자체였습니다.",
      "startSeconds": 88.68,
      "durationSeconds": 3.479
    },
    {
      "text": "루디는 본인의 가족이 홍콩과",
      "startSeconds": 90.56,
      "durationSeconds": 3.599
    },
    {
      "text": "인도네시아에서 주류 유통업을 하고",
      "startSeconds": 92.159,
      "durationSeconds": 3.881
    },
    {
      "text": "가문의 신탁금을 매월 100만 달러씩",
      "startSeconds": 94.159,
      "durationSeconds": 3.721
    },
    {
      "text": "받는다고 했지만 어떤 데는 본인이",
      "startSeconds": 96.04,
      "durationSeconds": 3.719
    },
    {
      "text": "정치적 망명가라고 하는 등 계속해서",
      "startSeconds": 97.88,
      "durationSeconds": 4.239
    },
    {
      "text": "말이 바뀌었죠. 하지만 그 누구도이를",
      "startSeconds": 99.759,
      "durationSeconds": 4.36
    },
    {
      "text": "문제 삼지 않았습니다. 와인 경매장에",
      "startSeconds": 102.119,
      "durationSeconds": 4.04
    },
    {
      "text": "나타나 가격을 신경 쓰지 않고 본인이",
      "startSeconds": 104.119,
      "durationSeconds": 3.841
    },
    {
      "text": "원하는 와인은 무조건 낙찰를 받아내는",
      "startSeconds": 106.159,
      "durationSeconds": 3.92
    },
    {
      "text": "루디는 경매 업체들에게는 없어서는 안",
      "startSeconds": 107.96,
      "durationSeconds": 5.72
    },
    {
      "text": "될 존재가 되었으니까요.",
      "startSeconds": 110.079,
      "durationSeconds": 3.601
    },
    {
      "text": "2000년대 초반 다컴버블로 인해",
      "startSeconds": 115.84,
      "durationSeconds": 3.76
    },
    {
      "text": "뉴욕에는 돈이 넘쳐났고 수직가들은",
      "startSeconds": 117.52,
      "durationSeconds": 3.32
    },
    {
      "text": "터문이 없는 가격으로 와인을",
      "startSeconds": 119.6,
      "durationSeconds": 3.64
    },
    {
      "text": "사드렸습니다. 미국 저녁에 최고급인은",
      "startSeconds": 120.84,
      "durationSeconds": 4.4
    },
    {
      "text": "유역으로 몰려들었고 루디는 이곳으로",
      "startSeconds": 123.24,
      "durationSeconds": 4.36
    },
    {
      "text": "활동질을 옮깁니다. 2004년 그는",
      "startSeconds": 125.24,
      "durationSeconds": 3.92
    },
    {
      "text": "뉴욕의 가장 부유한 와인 테이스",
      "startSeconds": 127.6,
      "durationSeconds": 3.439
    },
    {
      "text": "그룹에 합류했고 세계에서 가장 비싼",
      "startSeconds": 129.16,
      "durationSeconds": 3.92
    },
    {
      "text": "와인 로만의 콩티를 주로 마시는 그는",
      "startSeconds": 131.039,
      "durationSeconds": 4.321
    },
    {
      "text": "닥터 콩티라고 불립니다. 1년 만에이",
      "startSeconds": 133.08,
      "durationSeconds": 3.92
    },
    {
      "text": "모임의 리더가 된 누리는 점점 더",
      "startSeconds": 135.36,
      "durationSeconds": 3.76
    },
    {
      "text": "희귀한 와인을 가져왔고 뉴욕 아니",
      "startSeconds": 137,
      "durationSeconds": 4.44
    },
    {
      "text": "미국 와인 업계 슈퍼스타가 됩니다.",
      "startSeconds": 139.12,
      "durationSeconds": 4.28
    },
    {
      "text": "그리고이 무렵 다소 이상한 집착을",
      "startSeconds": 141.44,
      "durationSeconds": 3.879
    },
    {
      "text": "드러내기 시작합니다. 시험 행사가",
      "startSeconds": 143.4,
      "durationSeconds": 3.88
    },
    {
      "text": "끝나며 모든 빈병을 본인에게 달라고",
      "startSeconds": 145.319,
      "durationSeconds": 4.241
    },
    {
      "text": "요구했고 병이 깨지기라도 하면 욕서를",
      "startSeconds": 147.28,
      "durationSeconds": 4.959
    },
    {
      "text": "하며 화를 낼 정도였죠. 2006년",
      "startSeconds": 149.56,
      "durationSeconds": 4.36
    },
    {
      "text": "루디는 그동안 모은 와인을 일부",
      "startSeconds": 152.239,
      "durationSeconds": 3.761
    },
    {
      "text": "팔기로 결정합니다. 그의 경매에는",
      "startSeconds": 153.92,
      "durationSeconds": 3.92
    },
    {
      "text": "와인 전문가들조차 보기 힘들었던",
      "startSeconds": 156,
      "durationSeconds": 3.519
    },
    {
      "text": "1940년대 로마의 콩티,",
      "startSeconds": 157.84,
      "durationSeconds": 3.8
    },
    {
      "text": "1920년대 샤토 와인 등이 등장했고",
      "startSeconds": 159.519,
      "durationSeconds": 3.881
    },
    {
      "text": "수많은 사람들이 루디가 모은 와인을",
      "startSeconds": 161.64,
      "durationSeconds": 3.64
    },
    {
      "text": "한 번이라도 보기 위해 몰려들었죠.",
      "startSeconds": 163.4,
      "durationSeconds": 3.28
    },
    {
      "text": "두 번의 경매에서 루디는 총",
      "startSeconds": 165.28,
      "durationSeconds": 2.679
    },
    {
      "text": "3,500만 달러치 와인을",
      "startSeconds": 166.68,
      "durationSeconds": 3.6
    },
    {
      "text": "판매했고이는 미국의 와인 경매 역사상",
      "startSeconds": 167.959,
      "durationSeconds": 4.321
    },
    {
      "text": "최고 금액이었습니다. 몇 달 뒤",
      "startSeconds": 170.28,
      "durationSeconds": 3.76
    },
    {
      "text": "와인을 구매한 사람들이 병을 개봉하고",
      "startSeconds": 172.28,
      "durationSeconds": 3.76
    },
    {
      "text": "마시기 시작하자 이상함을 느낍니다.",
      "startSeconds": 174.04,
      "durationSeconds": 3.839
    },
    {
      "text": "그들이 기대했던 와인의 막가는 전혀",
      "startSeconds": 176.04,
      "durationSeconds": 3.919
    },
    {
      "text": "달랐기 때문이죠. 하지만 엉만 장자",
      "startSeconds": 177.879,
      "durationSeconds": 3.881
    },
    {
      "text": "와인 콜렉터들도 루디가 판매한 희기",
      "startSeconds": 179.959,
      "durationSeconds": 3.721
    },
    {
      "text": "와인을 1승에서 단 한 번 혹은 몇",
      "startSeconds": 181.76,
      "durationSeconds": 3.96
    },
    {
      "text": "번밖에 마셔 본게 다였고 만들어진지",
      "startSeconds": 183.68,
      "durationSeconds": 3.88
    },
    {
      "text": "수십년이나 된 와인은 보관 상태에",
      "startSeconds": 185.72,
      "durationSeconds": 4.079
    },
    {
      "text": "따라 컨디션이 들쑥날쑥이기 때문에 그",
      "startSeconds": 187.56,
      "durationSeconds": 4.12
    },
    {
      "text": "누구도 닥터 콩티를 의심하지",
      "startSeconds": 189.799,
      "durationSeconds": 4.881
    },
    {
      "text": "않았습니다.",
      "startSeconds": 191.68,
      "durationSeconds": 3
    },
    {
      "text": "2008년 루디는 다시 한번 경매를",
      "startSeconds": 196.519,
      "durationSeconds": 3.961
    },
    {
      "text": "열 예정이었고 홍보 자료를 살펴보던",
      "startSeconds": 198.4,
      "durationSeconds": 4.199
    },
    {
      "text": "와인 전문가는 이상함을 느낍니다.",
      "startSeconds": 200.48,
      "durationSeconds": 4.6
    },
    {
      "text": "도맨 봉소에 1945, 1947,",
      "startSeconds": 202.599,
      "durationSeconds": 5
    },
    {
      "text": "1949, 1959년산 글로데몽",
      "startSeconds": 205.08,
      "durationSeconds": 4.64
    },
    {
      "text": "리상이 나올 예정이라고 적혀 있었죠.",
      "startSeconds": 207.599,
      "durationSeconds": 4.121
    },
    {
      "text": "그는 곧바로 도맨 퐁소에 소유 로란",
      "startSeconds": 209.72,
      "durationSeconds": 4.439
    },
    {
      "text": "퐁소를 찾아가이를 보여주었고 로랑은",
      "startSeconds": 211.72,
      "durationSeconds": 4.239
    },
    {
      "text": "충격을 받습니다.이 와인은",
      "startSeconds": 214.159,
      "durationSeconds": 3.761
    },
    {
      "text": "1982년부터 생산되었기 때문에",
      "startSeconds": 215.959,
      "durationSeconds": 3.521
    },
    {
      "text": "루디가 내놓은 와인은 명백히",
      "startSeconds": 217.92,
      "durationSeconds": 3.879
    },
    {
      "text": "가짜였으니까요. 가족의 이름과 명성을",
      "startSeconds": 219.48,
      "durationSeconds": 4.28
    },
    {
      "text": "지키기로 결심한 로랑은 다음날 곧장",
      "startSeconds": 221.799,
      "durationSeconds": 4.08
    },
    {
      "text": "뉴욕으로 날아갔고 막 시작된 경매에",
      "startSeconds": 223.76,
      "durationSeconds": 4.24
    },
    {
      "text": "간신히 도착합니다. 경매장에 있는",
      "startSeconds": 225.879,
      "durationSeconds": 3.761
    },
    {
      "text": "도맹소 와인 100병의 가격은",
      "startSeconds": 228,
      "durationSeconds": 3.36
    },
    {
      "text": "100만 달러가 넘었지만 로랑이",
      "startSeconds": 229.64,
      "durationSeconds": 3.319
    },
    {
      "text": "보기에 그중 진품은 단 한",
      "startSeconds": 231.36,
      "durationSeconds": 3.799
    },
    {
      "text": "병뿐이었습니다. 경매가 시작되고",
      "startSeconds": 232.959,
      "durationSeconds": 4.28
    },
    {
      "text": "와인이 경매에 보여지려는 순간 로랑은",
      "startSeconds": 235.159,
      "durationSeconds": 4.08
    },
    {
      "text": "행사를 중단시키며 외칩니다. 그",
      "startSeconds": 237.239,
      "durationSeconds": 4.36
    },
    {
      "text": "와인은 가짜입니다. 와이너리 주인의이",
      "startSeconds": 239.239,
      "durationSeconds": 4.961
    },
    {
      "text": "한 마디에 경매는 중단됩니다. 로랑은",
      "startSeconds": 241.599,
      "durationSeconds": 4.401
    },
    {
      "text": "다음날 루디를 만나 묻습니다.이",
      "startSeconds": 244.2,
      "durationSeconds": 4.16
    },
    {
      "text": "와인은 어디서 구입했습니까? 루디는",
      "startSeconds": 246,
      "durationSeconds": 4.28
    },
    {
      "text": "사과하거나 잘못을 인정하는 대신",
      "startSeconds": 248.36,
      "durationSeconds": 3.68
    },
    {
      "text": "아무렇지 않은 듯 말합니다. 잘",
      "startSeconds": 250.28,
      "durationSeconds": 3.64
    },
    {
      "text": "모르겠습니다. 저는 와인을 너무 많이",
      "startSeconds": 252.04,
      "durationSeconds": 5.839
    },
    {
      "text": "사서 기억이 안 납니다.",
      "startSeconds": 253.92,
      "durationSeconds": 3.959
    },
    {
      "text": "수상함을 느낀 로랑은 루디의 정체를",
      "startSeconds": 259.4,
      "durationSeconds": 4.04
    },
    {
      "text": "끝까지 파헤치기로 결심합니다. 그는",
      "startSeconds": 261.32,
      "durationSeconds": 3.96
    },
    {
      "text": "먼저 로스앤젤레스 1대를 조사했고",
      "startSeconds": 263.44,
      "durationSeconds": 3.84
    },
    {
      "text": "루디가 인쇄소에 대량으로 와인 라벨를",
      "startSeconds": 265.28,
      "durationSeconds": 3.96
    },
    {
      "text": "주문했다는 사실을 알아냅니다.뿐만",
      "startSeconds": 267.28,
      "durationSeconds": 3.6
    },
    {
      "text": "아니라 로랑은 2년 동안 전 세계를",
      "startSeconds": 269.24,
      "durationSeconds": 4.28
    },
    {
      "text": "누비며 루디의 진자 정체를 밝혀냈죠.",
      "startSeconds": 270.88,
      "durationSeconds": 4.52
    },
    {
      "text": "억만 장자이자 세계 최대 유모의 희기",
      "startSeconds": 273.52,
      "durationSeconds": 3.84
    },
    {
      "text": "와인을 수집한 빌코크 역시 루디를",
      "startSeconds": 275.4,
      "durationSeconds": 3.799
    },
    {
      "text": "의심합니다. 루디에게서 구매하는",
      "startSeconds": 277.36,
      "durationSeconds": 3.399
    },
    {
      "text": "와인을 조사한 결과 수많은 와인이",
      "startSeconds": 279.199,
      "durationSeconds": 3.641
    },
    {
      "text": "가짜로 드러났고 다른 구매자들에게도",
      "startSeconds": 280.759,
      "durationSeconds": 4.081
    },
    {
      "text": "연락한 결과 그들은 수백만 달러의",
      "startSeconds": 282.84,
      "durationSeconds": 4.199
    },
    {
      "text": "사기를 당했음이 확인되었으니까요.",
      "startSeconds": 284.84,
      "durationSeconds": 3.919
    },
    {
      "text": "필코크는 막대한 돈을 도입하고",
      "startSeconds": 287.039,
      "durationSeconds": 3.6
    },
    {
      "text": "조사원을 고용해 루디에 대한 증거를",
      "startSeconds": 288.759,
      "durationSeconds": 4.16
    },
    {
      "text": "쌓아 나갑니다. 2010년 FBI",
      "startSeconds": 290.639,
      "durationSeconds": 4.481
    },
    {
      "text": "역시 조사를 시작했고 로란과 비렉에서",
      "startSeconds": 292.919,
      "durationSeconds": 4.481
    },
    {
      "text": "여러 증거를 넘겨봤습니다. 2012년",
      "startSeconds": 295.12,
      "durationSeconds": 4.44
    },
    {
      "text": "3월 8일 새벽 6시 로스앤젤레스에",
      "startSeconds": 297.4,
      "durationSeconds": 3.84
    },
    {
      "text": "있는 루디의 집을 FBI가",
      "startSeconds": 299.56,
      "durationSeconds": 3.919
    },
    {
      "text": "급습합니다. 바닥에서 천장까지 와인",
      "startSeconds": 301.24,
      "durationSeconds": 4.2
    },
    {
      "text": "상자가 쌓여 있었고 부엌에는 와인",
      "startSeconds": 303.479,
      "durationSeconds": 3.361
    },
    {
      "text": "위조를 위한 각종 도구들이",
      "startSeconds": 305.44,
      "durationSeconds": 3.319
    },
    {
      "text": "있었습니다. 서랍에는 세계 최고의",
      "startSeconds": 306.84,
      "durationSeconds": 3.919
    },
    {
      "text": "와인 라벨 이만 여장이 있었고 희귀",
      "startSeconds": 308.759,
      "durationSeconds": 3.801
    },
    {
      "text": "와인의 맛을 흉내내기 위한 레시피도",
      "startSeconds": 310.759,
      "durationSeconds": 4
    },
    {
      "text": "곳곳에서 발견됩니다. 전문가들은 몇",
      "startSeconds": 312.56,
      "durationSeconds": 3.88
    },
    {
      "text": "주에 걸쳐 200병이 넘는 와인을",
      "startSeconds": 314.759,
      "durationSeconds": 3.56
    },
    {
      "text": "검사했고 그가 어떻게 와인을",
      "startSeconds": 316.44,
      "durationSeconds": 4.039
    },
    {
      "text": "위조했는지 밝혀냅니다. 첨부적인",
      "startSeconds": 318.319,
      "durationSeconds": 4.121
    },
    {
      "text": "미각을 갖고 있었던 루디는 저렴한",
      "startSeconds": 320.479,
      "durationSeconds": 3.881
    },
    {
      "text": "와인들을 조합하여 세계 최고급 와인의",
      "startSeconds": 322.44,
      "durationSeconds": 3.84
    },
    {
      "text": "맛을 제언할 수 있었죠. 시음",
      "startSeconds": 324.36,
      "durationSeconds": 3.48
    },
    {
      "text": "행사에서 가져온 유명한 와인병에",
      "startSeconds": 326.28,
      "durationSeconds": 3.359
    },
    {
      "text": "본인이 제조한 가짜 와인을 채워놓은",
      "startSeconds": 327.84,
      "durationSeconds": 3.919
    },
    {
      "text": "후 복사기와 편집 프로그램을 이용해",
      "startSeconds": 329.639,
      "durationSeconds": 4.081
    },
    {
      "text": "희기 윈티지의 와인 라벨을 제언했고",
      "startSeconds": 331.759,
      "durationSeconds": 3.481
    },
    {
      "text": "라벨이 오래된 것처럼 보이기 위해",
      "startSeconds": 333.72,
      "durationSeconds": 3.68
    },
    {
      "text": "오븐에 넣거나 약품을 뿌려 적절한",
      "startSeconds": 335.24,
      "durationSeconds": 3.64
    },
    {
      "text": "고풍스러움을 만들어 내기까지",
      "startSeconds": 337.4,
      "durationSeconds": 3.96
    },
    {
      "text": "했습니다. 여기에 더해 FBI는 모든",
      "startSeconds": 338.88,
      "durationSeconds": 4.68
    },
    {
      "text": "이들이 궁금해하던 누디의 진짜 정체도",
      "startSeconds": 341.36,
      "durationSeconds": 5.2
    },
    {
      "text": "밝혀냅니다.",
      "startSeconds": 343.56,
      "durationSeconds": 3
    },
    {
      "text": "중국에서 인도네시아로 이민을 온 부모",
      "startSeconds": 348.52,
      "durationSeconds": 5.04
    },
    {
      "text": "사이에서 태어난 젠왕. 인도네시아에서",
      "startSeconds": 350.56,
      "durationSeconds": 4.68
    },
    {
      "text": "확교는 엄청난 차별을 받았기에",
      "startSeconds": 353.56,
      "durationSeconds": 3.96
    },
    {
      "text": "부모님은 그의 이름을 인도네시아식인",
      "startSeconds": 355.24,
      "durationSeconds": 4.2
    },
    {
      "text": "루디 크로니아로 바꿉니다.",
      "startSeconds": 357.52,
      "durationSeconds": 3.56
    },
    {
      "text": "1990년대 후반 캘리포니아",
      "startSeconds": 359.44,
      "durationSeconds": 3.479
    },
    {
      "text": "주립대학교의 입학한 그는 2001년",
      "startSeconds": 361.08,
      "durationSeconds": 4.04
    },
    {
      "text": "정치적 망명을 신청합니다. 망명이",
      "startSeconds": 362.919,
      "durationSeconds": 3.921
    },
    {
      "text": "거부되면서 2003년 출국 명령을",
      "startSeconds": 365.12,
      "durationSeconds": 4.12
    },
    {
      "text": "받았지만 루디는이를 거부하고 불법으로",
      "startSeconds": 366.84,
      "durationSeconds": 4.56
    },
    {
      "text": "미국에 남는 것을 선택합니다. 그의",
      "startSeconds": 369.24,
      "durationSeconds": 4.28
    },
    {
      "text": "망명이 거부된 이유는 그의 외삼촌인",
      "startSeconds": 371.4,
      "durationSeconds": 4.12
    },
    {
      "text": "핸드라 라하르자 그리고 에디 탄실이",
      "startSeconds": 373.52,
      "durationSeconds": 4.079
    },
    {
      "text": "인도네시아 역사상 최악의 금융 검제를",
      "startSeconds": 375.52,
      "durationSeconds": 4.2
    },
    {
      "text": "저질렀기 때문이죠. 큰 외삼촌인",
      "startSeconds": 377.599,
      "durationSeconds": 4.481
    },
    {
      "text": "핸드라 라하르자는 하라판 센터 은행과",
      "startSeconds": 379.72,
      "durationSeconds": 3.8
    },
    {
      "text": "군나 인터내셔널 은행의 총재를",
      "startSeconds": 382.08,
      "durationSeconds": 3.64
    },
    {
      "text": "맡았으며 본인의 가족과 회사에 담보도",
      "startSeconds": 383.52,
      "durationSeconds": 4.16
    },
    {
      "text": "없이 돈을 빌려주는 것을 포함해 6억",
      "startSeconds": 385.72,
      "durationSeconds": 4.44
    },
    {
      "text": "7천만 달러를 빼돌립니다. 1997년",
      "startSeconds": 387.68,
      "durationSeconds": 4.799
    },
    {
      "text": "9월 인도네시아의 경제 위기가 터지자",
      "startSeconds": 390.16,
      "durationSeconds": 4.439
    },
    {
      "text": "그가 소유한 은행들은 파산했고 호주로",
      "startSeconds": 392.479,
      "durationSeconds": 3.72
    },
    {
      "text": "도피한 그는 2003년 사망하기",
      "startSeconds": 394.599,
      "durationSeconds": 3.761
    },
    {
      "text": "전까지 끝내 소송환되지 않았습니다.",
      "startSeconds": 396.199,
      "durationSeconds": 4.681
    },
    {
      "text": "홍콩 K맨제도 영국영 버진 아일랜드에",
      "startSeconds": 398.36,
      "durationSeconds": 4.32
    },
    {
      "text": "있는 그의 자산도 대부분 회수하지",
      "startSeconds": 400.88,
      "durationSeconds": 4.08
    },
    {
      "text": "못하고 있죠. 작은 외삼촌인 에디 한",
      "startSeconds": 402.68,
      "durationSeconds": 4.359
    },
    {
      "text": "단시는 인도네시아 개발 은행으로부터",
      "startSeconds": 404.96,
      "durationSeconds": 3.959
    },
    {
      "text": "사업 계획서나 담보도 없이 약 4억",
      "startSeconds": 407.039,
      "durationSeconds": 3.401
    },
    {
      "text": "5천만 달러를 대출받아이를",
      "startSeconds": 408.919,
      "durationSeconds": 3.68
    },
    {
      "text": "빼돌립니다. 17년 형을 성고받은 후",
      "startSeconds": 410.44,
      "durationSeconds": 4.199
    },
    {
      "text": "교도소에서 복격하던 그는 교도관에게",
      "startSeconds": 412.599,
      "durationSeconds": 3.801
    },
    {
      "text": "뇌물을 준 후 타혹했고 중국으로",
      "startSeconds": 414.639,
      "durationSeconds": 3.521
    },
    {
      "text": "도피해 현재까지도 잡히지 않고",
      "startSeconds": 416.4,
      "durationSeconds": 3.519
    },
    {
      "text": "있습니다. 루디가 어느 날 갑자기",
      "startSeconds": 418.16,
      "durationSeconds": 3.28
    },
    {
      "text": "나타나 와인을 구매하는데 썼던",
      "startSeconds": 419.919,
      "durationSeconds": 3.68
    },
    {
      "text": "마학대안도는 그의 천부적인 미각을",
      "startSeconds": 421.44,
      "durationSeconds": 4.199
    },
    {
      "text": "가짜 와인을 만드는데 사용하려고 했던",
      "startSeconds": 423.599,
      "durationSeconds": 3.801
    },
    {
      "text": "두 외삼촌의 투자금이었을 것으로",
      "startSeconds": 425.639,
      "durationSeconds": 4.761
    },
    {
      "text": "추정됩니다.",
      "startSeconds": 427.4,
      "durationSeconds": 3
    },
    {
      "text": "3년 12월 9일 루디의 재판이",
      "startSeconds": 432.72,
      "durationSeconds": 3.599
    },
    {
      "text": "시작됩니다. 그는 10년을",
      "startSeconds": 434.639,
      "durationSeconds": 3.801
    },
    {
      "text": "선고받았으며 2,840만 달러의",
      "startSeconds": 436.319,
      "durationSeconds": 4.361
    },
    {
      "text": "배상금 지급도 명령받았습니다.",
      "startSeconds": 438.44,
      "durationSeconds": 4.12
    },
    {
      "text": "2020년 11월 석방된 루디는",
      "startSeconds": 440.68,
      "durationSeconds": 3.4
    },
    {
      "text": "2021년 4월 인도네시아로",
      "startSeconds": 442.56,
      "durationSeconds": 3.72
    },
    {
      "text": "추방됩니다. 루디가 만든 가짜 와인은",
      "startSeconds": 444.08,
      "durationSeconds": 4.239
    },
    {
      "text": "5억 5천만 달러에 달하며 지금도",
      "startSeconds": 446.28,
      "durationSeconds": 3.96
    },
    {
      "text": "부자들의 와인 저장고 그리고 수많은",
      "startSeconds": 448.319,
      "durationSeconds": 4.481
    },
    {
      "text": "경매장에서는이 가짜 와인들이 요통되고",
      "startSeconds": 450.24,
      "durationSeconds": 4.399
    },
    {
      "text": "있습니다. 루디는 여전히 본인의",
      "startSeconds": 452.8,
      "durationSeconds": 3.56
    },
    {
      "text": "악마적인 재능을 이용해 가짜 와인을",
      "startSeconds": 454.639,
      "durationSeconds": 3.881
    },
    {
      "text": "만들고 있습니다. 과거하다는 점은",
      "startSeconds": 456.36,
      "durationSeconds": 4.519
    },
    {
      "text": "사람들이 먼저 그를 찾는다는 것이죠.",
      "startSeconds": 458.52,
      "durationSeconds": 4.48
    },
    {
      "text": "싱가폴 홍콩의 엉만 장자들은 그를",
      "startSeconds": 460.879,
      "durationSeconds": 4.521
    },
    {
      "text": "초대해 1990년산 로만의 꽁티,",
      "startSeconds": 463,
      "durationSeconds": 4.4
    },
    {
      "text": "패트리스 등의 초호와 와인 진품",
      "startSeconds": 465.4,
      "durationSeconds": 3.72
    },
    {
      "text": "그리고 루디가 흉내 가짜 와인의",
      "startSeconds": 467.4,
      "durationSeconds": 3.759
    },
    {
      "text": "블라인드 테이스합니다.",
      "startSeconds": 469.12,
      "durationSeconds": 3.96
    },
    {
      "text": "놀랍게도 대부분의 사람들이 누디가",
      "startSeconds": 471.159,
      "durationSeconds": 3.76
    },
    {
      "text": "만든 가짜 와인이 더 맛있다며 그의",
      "startSeconds": 473.08,
      "durationSeconds": 6.04
    },
    {
      "text": "재능을 지켜세웁니다. 자",
      "startSeconds": 474.919,
      "durationSeconds": 4.201
    }
  ]
}
```

### summaries/65QSsEIW350.txt

```text
2000년대 초반 로스앤스 와인
커뮤니티의 해성처럼 나타나 매월
100만 달러시 와인을 구입하고
화려한 바티를 즐기며 슈퍼스타가 된
아시아인이 있습니다. 중국의
인도네시아인 루디 크로니아완. 하지만
루디가 경매 시장에 내놓은
3,500만 달러치 희기 와인은
첨부적인 미각을 보유한 그가 갑싼
와인들을 조합해 만든 가짜
와인이었으며 그는 5억 5천만 달러
가량에 가짜 와인을 만들어
유통했습니다. 오늘의 수업 내용은
와인 업계를 뒤든 루드의 가짜 와인
스캔들과 그의 사기를 후원한 것으로
지목된 인도네시아 역사상 최대 금융
사기 사건의 주범인 두 외삼촌에 관한
이야기입니다.
2000년 캘리포니아 로스앤젤레스의
유명한 와인샵 24살에 젊은 아시아인
루디가 이곳에 나타납니다. 매일같이
곳에 방문한 루디는 와인 구매에
상당한 돈을 썼고 와인샵의 주인뿐만
아니라 캘리포니아의 유명한 와인
전문가들과도 친해집니다. 이들을
놀라게 한 루디의 첨부적인 재능이
있었으니 그의 엄청난 미각. 누디는
와인을 한만 마시면 캘리포니아 산인지
프랑스산인지 어떤 종류인지 심지어
빈티지인지 정확하게 맞추었고 시대별
라벨 디젠과 같은 세부 사항까지 모두
기억하고 있었습니다. 2001년
우리는 지역 최고의 와인 전문가들이
모인 테이스 그룹에 초대받습니다.
그는 블라인드 테이스에서 완벽히
가까운 실력을 보여 주었고 매월
100만 달러치 와인을 구매하며
캘리포니아 와인 커뮤니티에 이름이
알려지기 시작합니다. 갑작스럽게
나타나 엄청난 돈을 쓰며 순식간에
유명해진 그였지만 그의 배경에
대해서는 미스텔이 그 자체였습니다.
루디는 본인의 가족이 홍콩과
인도네시아에서 주류 유통업을 하고
가문의 신탁금을 매월 100만 달러씩
받는다고 했지만 어떤 데는 본인이
정치적 망명가라고 하는 등 계속해서
말이 바뀌었죠. 하지만 그 누구도이를
문제 삼지 않았습니다. 와인 경매장에
나타나 가격을 신경 쓰지 않고 본인이
원하는 와인은 무조건 낙찰를 받아내는
루디는 경매 업체들에게는 없어서는 안
될 존재가 되었으니까요.
2000년대 초반 다컴버블로 인해
뉴욕에는 돈이 넘쳐났고 수직가들은
터문이 없는 가격으로 와인을
사드렸습니다. 미국 저녁에 최고급인은
유역으로 몰려들었고 루디는 이곳으로
활동질을 옮깁니다. 2004년 그는
뉴욕의 가장 부유한 와인 테이스
그룹에 합류했고 세계에서 가장 비싼
와인 로만의 콩티를 주로 마시는 그는
닥터 콩티라고 불립니다. 1년 만에이
모임의 리더가 된 누리는 점점 더
희귀한 와인을 가져왔고 뉴욕 아니
미국 와인 업계 슈퍼스타가 됩니다.
그리고이 무렵 다소 이상한 집착을
드러내기 시작합니다. 시험 행사가
끝나며 모든 빈병을 본인에게 달라고
요구했고 병이 깨지기라도 하면 욕서를
하며 화를 낼 정도였죠. 2006년
루디는 그동안 모은 와인을 일부
팔기로 결정합니다. 그의 경매에는
와인 전문가들조차 보기 힘들었던
1940년대 로마의 콩티,
1920년대 샤토 와인 등이 등장했고
수많은 사람들이 루디가 모은 와인을
한 번이라도 보기 위해 몰려들었죠.
두 번의 경매에서 루디는 총
3,500만 달러치 와인을
판매했고이는 미국의 와인 경매 역사상
최고 금액이었습니다. 몇 달 뒤
와인을 구매한 사람들이 병을 개봉하고
마시기 시작하자 이상함을 느낍니다.
그들이 기대했던 와인의 막가는 전혀
달랐기 때문이죠. 하지만 엉만 장자
와인 콜렉터들도 루디가 판매한 희기
와인을 1승에서 단 한 번 혹은 몇
번밖에 마셔 본게 다였고 만들어진지
수십년이나 된 와인은 보관 상태에
따라 컨디션이 들쑥날쑥이기 때문에 그
누구도 닥터 콩티를 의심하지
않았습니다.
2008년 루디는 다시 한번 경매를
열 예정이었고 홍보 자료를 살펴보던
와인 전문가는 이상함을 느낍니다.
도맨 봉소에 1945, 1947,
1949, 1959년산 글로데몽
리상이 나올 예정이라고 적혀 있었죠.
그는 곧바로 도맨 퐁소에 소유 로란
퐁소를 찾아가이를 보여주었고 로랑은
충격을 받습니다.이 와인은
1982년부터 생산되었기 때문에
루디가 내놓은 와인은 명백히
가짜였으니까요. 가족의 이름과 명성을
지키기로 결심한 로랑은 다음날 곧장
뉴욕으로 날아갔고 막 시작된 경매에
간신히 도착합니다. 경매장에 있는
도맹소 와인 100병의 가격은
100만 달러가 넘었지만 로랑이
보기에 그중 진품은 단 한
병뿐이었습니다. 경매가 시작되고
와인이 경매에 보여지려는 순간 로랑은
행사를 중단시키며 외칩니다. 그
와인은 가짜입니다. 와이너리 주인의이
한 마디에 경매는 중단됩니다. 로랑은
다음날 루디를 만나 묻습니다.이
와인은 어디서 구입했습니까? 루디는
사과하거나 잘못을 인정하는 대신
아무렇지 않은 듯 말합니다. 잘
모르겠습니다. 저는 와인을 너무 많이
사서 기억이 안 납니다.
수상함을 느낀 로랑은 루디의 정체를
끝까지 파헤치기로 결심합니다. 그는
먼저 로스앤젤레스 1대를 조사했고
루디가 인쇄소에 대량으로 와인 라벨를
주문했다는 사실을 알아냅니다.뿐만
아니라 로랑은 2년 동안 전 세계를
누비며 루디의 진자 정체를 밝혀냈죠.
억만 장자이자 세계 최대 유모의 희기
와인을 수집한 빌코크 역시 루디를
의심합니다. 루디에게서 구매하는
와인을 조사한 결과 수많은 와인이
가짜로 드러났고 다른 구매자들에게도
연락한 결과 그들은 수백만 달러의
사기를 당했음이 확인되었으니까요.
필코크는 막대한 돈을 도입하고
조사원을 고용해 루디에 대한 증거를
쌓아 나갑니다. 2010년 FBI
역시 조사를 시작했고 로란과 비렉에서
여러 증거를 넘겨봤습니다. 2012년
3월 8일 새벽 6시 로스앤젤레스에
있는 루디의 집을 FBI가
급습합니다. 바닥에서 천장까지 와인
상자가 쌓여 있었고 부엌에는 와인
위조를 위한 각종 도구들이
있었습니다. 서랍에는 세계 최고의
와인 라벨 이만 여장이 있었고 희귀
와인의 맛을 흉내내기 위한 레시피도
곳곳에서 발견됩니다. 전문가들은 몇
주에 걸쳐 200병이 넘는 와인을
검사했고 그가 어떻게 와인을
위조했는지 밝혀냅니다. 첨부적인
미각을 갖고 있었던 루디는 저렴한
와인들을 조합하여 세계 최고급 와인의
맛을 제언할 수 있었죠. 시음
행사에서 가져온 유명한 와인병에
본인이 제조한 가짜 와인을 채워놓은
후 복사기와 편집 프로그램을 이용해
희기 윈티지의 와인 라벨을 제언했고
라벨이 오래된 것처럼 보이기 위해
오븐에 넣거나 약품을 뿌려 적절한
고풍스러움을 만들어 내기까지
했습니다. 여기에 더해 FBI는 모든
이들이 궁금해하던 누디의 진짜 정체도
밝혀냅니다.
중국에서 인도네시아로 이민을 온 부모
사이에서 태어난 젠왕. 인도네시아에서
확교는 엄청난 차별을 받았기에
부모님은 그의 이름을 인도네시아식인
루디 크로니아로 바꿉니다.
1990년대 후반 캘리포니아
주립대학교의 입학한 그는 2001년
정치적 망명을 신청합니다. 망명이
거부되면서 2003년 출국 명령을
받았지만 루디는이를 거부하고 불법으로
미국에 남는 것을 선택합니다. 그의
망명이 거부된 이유는 그의 외삼촌인
핸드라 라하르자 그리고 에디 탄실이
인도네시아 역사상 최악의 금융 검제를
저질렀기 때문이죠. 큰 외삼촌인
핸드라 라하르자는 하라판 센터 은행과
군나 인터내셔널 은행의 총재를
맡았으며 본인의 가족과 회사에 담보도
없이 돈을 빌려주는 것을 포함해 6억
7천만 달러를 빼돌립니다. 1997년
9월 인도네시아의 경제 위기가 터지자
그가 소유한 은행들은 파산했고 호주로
도피한 그는 2003년 사망하기
전까지 끝내 소송환되지 않았습니다.
홍콩 K맨제도 영국영 버진 아일랜드에
있는 그의 자산도 대부분 회수하지
못하고 있죠. 작은 외삼촌인 에디 한
단시는 인도네시아 개발 은행으로부터
사업 계획서나 담보도 없이 약 4억
5천만 달러를 대출받아이를
빼돌립니다. 17년 형을 성고받은 후
교도소에서 복격하던 그는 교도관에게
뇌물을 준 후 타혹했고 중국으로
도피해 현재까지도 잡히지 않고
있습니다. 루디가 어느 날 갑자기
나타나 와인을 구매하는데 썼던
마학대안도는 그의 천부적인 미각을
가짜 와인을 만드는데 사용하려고 했던
두 외삼촌의 투자금이었을 것으로
추정됩니다.
3년 12월 9일 루디의 재판이
시작됩니다. 그는 10년을
선고받았으며 2,840만 달러의
배상금 지급도 명령받았습니다.
2020년 11월 석방된 루디는
2021년 4월 인도네시아로
추방됩니다. 루디가 만든 가짜 와인은
5억 5천만 달러에 달하며 지금도
부자들의 와인 저장고 그리고 수많은
경매장에서는이 가짜 와인들이 요통되고
있습니다. 루디는 여전히 본인의
악마적인 재능을 이용해 가짜 와인을
만들고 있습니다. 과거하다는 점은
사람들이 먼저 그를 찾는다는 것이죠.
싱가폴 홍콩의 엉만 장자들은 그를
초대해 1990년산 로만의 꽁티,
패트리스 등의 초호와 와인 진품
그리고 루디가 흉내 가짜 와인의
블라인드 테이스합니다.
놀랍게도 대부분의 사람들이 누디가
만든 가짜 와인이 더 맛있다며 그의
재능을 지켜세웁니다. 자
```

### summaries/DYTCkzplKSQ.json

```json
{
  "ok": true,
  "videoId": "DYTCkzplKSQ",
  "metadata": {
    "videoId": "DYTCkzplKSQ",
    "title": "전 세계 1위선수가 있는 대한민국 하프파이프 상태 직접 확인하고 왔습니다",
    "duration": "9:13",
    "publishDate": "2026-01-31",
    "nativeChapters": []
  },
  "segments": [
    {
      "text": "안녕하세요. 보타남입니다. 오랜만에",
      "startSeconds": 0.12,
      "durationSeconds": 6.08
    },
    {
      "text": "한국에서 인사드립니다. 저는 지금",
      "startSeconds": 2.8,
      "durationSeconds": 5.28
    },
    {
      "text": "평창, 휘닉스 파크에 와 있습니다.",
      "startSeconds": 6.2,
      "durationSeconds": 4.04
    },
    {
      "text": "너무 오랜만에 한국 스키장에 왔는데",
      "startSeconds": 8.08,
      "durationSeconds": 4.599
    },
    {
      "text": "대한민국의 유일한 시설이 바로이",
      "startSeconds": 10.24,
      "durationSeconds": 4.68
    },
    {
      "text": "피닉스 파크에 있습니다. 그 시설은",
      "startSeconds": 12.679,
      "durationSeconds": 6.161
    },
    {
      "text": "바로 하프 파이프. 지금 최강 선수",
      "startSeconds": 14.92,
      "durationSeconds": 5.359
    },
    {
      "text": "전 세계에서 지금 탑을 달리고 있는",
      "startSeconds": 18.84,
      "durationSeconds": 3.56
    },
    {
      "text": "선수죠. 과연 대한민국 하프파이프는",
      "startSeconds": 20.279,
      "durationSeconds": 5.361
    },
    {
      "text": "어떨지 저와 함께 체크 체크 체크하러",
      "startSeconds": 22.4,
      "durationSeconds": 4.76
    },
    {
      "text": "가보시죠.",
      "startSeconds": 25.64,
      "durationSeconds": 3.12
    },
    {
      "text": "구독과",
      "startSeconds": 27.16,
      "durationSeconds": 3.199
    },
    {
      "text": "좋아요를",
      "startSeconds": 28.76,
      "durationSeconds": 3.88
    },
    {
      "text": "눌러주세요.",
      "startSeconds": 30.359,
      "durationSeconds": 3.04
    },
    {
      "text": ">> 누구세요?",
      "startSeconds": 32.64,
      "durationSeconds": 2.079
    },
    {
      "text": ">> 안녕하십니까.",
      "startSeconds": 33.399,
      "durationSeconds": 3.401
    },
    {
      "text": ">> 전 스노우모드 국가표 권진입니다.",
      "startSeconds": 34.719,
      "durationSeconds": 4.481
    },
    {
      "text": ">> 지금 내가 한국에 오랜만에 와서",
      "startSeconds": 36.8,
      "durationSeconds": 4.04
    },
    {
      "text": "파이프를 촬영하러 온 거야. 근데",
      "startSeconds": 39.2,
      "durationSeconds": 2.96
    },
    {
      "text": "한국 파이프를 내가 지금 어떤지 아예",
      "startSeconds": 40.84,
      "durationSeconds": 2.76
    },
    {
      "text": "모르잖아. 전 세계 제일 좋은데만",
      "startSeconds": 42.16,
      "durationSeconds": 3.12
    },
    {
      "text": "있다가 왔으니까. 근데 이제 너도",
      "startSeconds": 43.6,
      "durationSeconds": 3.599
    },
    {
      "text": "좋은 파이프를 경을 많이 해봤으니까.",
      "startSeconds": 45.28,
      "durationSeconds": 3.68
    },
    {
      "text": "지금 한국 파이프 상태는 어때?",
      "startSeconds": 47.199,
      "durationSeconds": 4.161
    },
    {
      "text": ">> 다 이게 노력해서 깎은 거니까 막 뭐",
      "startSeconds": 48.96,
      "durationSeconds": 4.2
    },
    {
      "text": "너무 비난할 순 없지만 조금 아쉬운",
      "startSeconds": 51.36,
      "durationSeconds": 3.8
    },
    {
      "text": "건 사실이긴 하죠. 내가 그 직접",
      "startSeconds": 53.16,
      "durationSeconds": 3.559
    },
    {
      "text": "가서 보면 이제 확실히 체감하게 될",
      "startSeconds": 55.16,
      "durationSeconds": 2
    },
    {
      "text": "거야.",
      "startSeconds": 56.719,
      "durationSeconds": 2.68
    },
    {
      "text": ">> 형은 이제 좋은데 있따 왔으니까 바로",
      "startSeconds": 57.16,
      "durationSeconds": 3.559
    },
    {
      "text": "체감할 수 있어. 저는 한국 파이프",
      "startSeconds": 59.399,
      "durationSeconds": 3.48
    },
    {
      "text": "많이 타서이 정도 출근이 좋아요.",
      "startSeconds": 60.719,
      "durationSeconds": 3.321
    },
    {
      "text": ">> 아 진짜 탈만해요.",
      "startSeconds": 62.879,
      "durationSeconds": 3.161
    },
    {
      "text": ">> 그럼 내가 오랜만에 가서 파이프를 탈",
      "startSeconds": 64.04,
      "durationSeconds": 2.92
    },
    {
      "text": "건데",
      "startSeconds": 66.04,
      "durationSeconds": 2.439
    },
    {
      "text": ">> 그니까 처음부터 조심히 타야 돼?",
      "startSeconds": 66.96,
      "durationSeconds": 2.6
    },
    {
      "text": "아니면 그",
      "startSeconds": 68.479,
      "durationSeconds": 2.361
    },
    {
      "text": ">> 완전 조심히 완전 조심",
      "startSeconds": 69.56,
      "durationSeconds": 3.44
    },
    {
      "text": ">> 완전 조심 아마 오늘 재밌는 상황에",
      "startSeconds": 70.84,
      "durationSeconds": 3.04
    },
    {
      "text": "연출될 수도 있어요.",
      "startSeconds": 73,
      "durationSeconds": 2.64
    },
    {
      "text": ">> 아 [웃음] 그래?",
      "startSeconds": 73.88,
      "durationSeconds": 3.2
    },
    {
      "text": "자, 알겠어요. 조심히 파이프 타러가",
      "startSeconds": 75.64,
      "durationSeconds": 3.88
    },
    {
      "text": "볼게요. 감사합니다.",
      "startSeconds": 77.08,
      "durationSeconds": 4.8
    },
    {
      "text": "피닉스 파크에서 호크리프트를 타면",
      "startSeconds": 79.52,
      "durationSeconds": 4.8
    },
    {
      "text": "파이프로 갈 수 있거든요. 근데 제가",
      "startSeconds": 81.88,
      "durationSeconds": 5
    },
    {
      "text": "국내 유일한 시설이라고 표현했잖아요.",
      "startSeconds": 84.32,
      "durationSeconds": 4.799
    },
    {
      "text": "근데 그게 좀 속상하기는 해요.",
      "startSeconds": 86.88,
      "durationSeconds": 5.519
    },
    {
      "text": "왜냐하면 2000년도 초반에는",
      "startSeconds": 89.119,
      "durationSeconds": 5.601
    },
    {
      "text": "스키장에 파이프가 없으면 그게",
      "startSeconds": 92.399,
      "durationSeconds": 4.961
    },
    {
      "text": "스키장이야 할 정도로 모든 스키장에",
      "startSeconds": 94.72,
      "durationSeconds": 4.52
    },
    {
      "text": "하프 파이프가 있어요. 아시는 분도",
      "startSeconds": 97.36,
      "durationSeconds": 4.439
    },
    {
      "text": "계시겠지만 [음악] 대명, 하이원,",
      "startSeconds": 99.24,
      "durationSeconds": 5.44
    },
    {
      "text": "휘팝, 웰팝, 용평도 있었지. 오크벨",
      "startSeconds": 101.799,
      "durationSeconds": 4.041
    },
    {
      "text": "심지어 오크밸리도 있었어.",
      "startSeconds": 104.68,
      "durationSeconds": 2.28
    },
    {
      "text": ">> 강촌",
      "startSeconds": 105.84,
      "durationSeconds": 3.879
    },
    {
      "text": ">> 강촌에도 있었어요. 진짜로. 그러니까",
      "startSeconds": 106.96,
      "durationSeconds": 4.64
    },
    {
      "text": "모든 스키장에 여기 [음악] 어떻게",
      "startSeconds": 109.719,
      "durationSeconds": 3.841
    },
    {
      "text": "핫파이프가 있어라고 생각하는 그",
      "startSeconds": 111.6,
      "durationSeconds": 4.839
    },
    {
      "text": "스키장에도 파파이프가 다 있었습니다.",
      "startSeconds": 113.56,
      "durationSeconds": 4.599
    },
    {
      "text": "현재는 우리가 올림픽도 했잖아요.",
      "startSeconds": 116.439,
      "durationSeconds": 3.801
    },
    {
      "text": "평창 올림픽 2018 평창 올림픽도",
      "startSeconds": 118.159,
      "durationSeconds": 4.681
    },
    {
      "text": "한 그런 나라인데 유일하게 파이프가",
      "startSeconds": 120.24,
      "durationSeconds": 4.68
    },
    {
      "text": "딱 한 군데 남아 있어요. 아 소망이",
      "startSeconds": 122.84,
      "durationSeconds": 4.879
    },
    {
      "text": "있다면 [음악] 많은 곳에 파이프가",
      "startSeconds": 124.92,
      "durationSeconds": 4.559
    },
    {
      "text": "많이 생겼으면 좋겠습니다. 미니",
      "startSeconds": 127.719,
      "durationSeconds": 4.761
    },
    {
      "text": "파이프라도 좋아요. 저기 봐봐. 눈이",
      "startSeconds": 129.479,
      "durationSeconds": 5.561
    },
    {
      "text": "왜 새까 맞지? 누가 저기다가 그거",
      "startSeconds": 132.48,
      "durationSeconds": 4.36
    },
    {
      "text": "핫팩 던졌나? 눈이 어떡하면",
      "startSeconds": 135.04,
      "durationSeconds": 3.76
    },
    {
      "text": "새감하죠? [음악] 지금 1월 중순",
      "startSeconds": 136.84,
      "durationSeconds": 4.16
    },
    {
      "text": "1월 중순인데 파이프 벽쪽이",
      "startSeconds": 138.8,
      "durationSeconds": 4.519
    },
    {
      "text": "새감해요. 좀 가까이 가서 보면은 왜",
      "startSeconds": 141,
      "durationSeconds": 4.4
    },
    {
      "text": "새감한지 알 수 있을 것 같습니다.",
      "startSeconds": 143.319,
      "durationSeconds": 4.441
    },
    {
      "text": "나 오늘 휠스파크 처음인데 근데 여기",
      "startSeconds": 145.4,
      "durationSeconds": 4.4
    },
    {
      "text": "왜 이렇게 허 벌판이 됐어? [웃음]",
      "startSeconds": 147.76,
      "durationSeconds": 3.04
    },
    {
      "text": "아 진짜",
      "startSeconds": 149.8,
      "durationSeconds": 3.64
    },
    {
      "text": ">> 여기 나무를 다 벌먹했어요. 제가",
      "startSeconds": 150.8,
      "durationSeconds": 6.04
    },
    {
      "text": "듣기로는 여기가 살림청이랑 스키장이랑",
      "startSeconds": 153.44,
      "durationSeconds": 4.4
    },
    {
      "text": "같이",
      "startSeconds": 156.84,
      "durationSeconds": 3.52
    },
    {
      "text": ">> 이렇게 땅이 지분이 달라가지가",
      "startSeconds": 157.84,
      "durationSeconds": 4.52
    },
    {
      "text": "산림청에서 필요로 해 가지고 벌목을",
      "startSeconds": 160.36,
      "durationSeconds": 3.72
    },
    {
      "text": "했다는 얘기도 알고 있습니다.",
      "startSeconds": 162.36,
      "durationSeconds": 4.28
    },
    {
      "text": ">> 아니 근데 상식적으로 나무를 베면",
      "startSeconds": 164.08,
      "durationSeconds": 4.911
    },
    {
      "text": "이게 자연 환경을 조금 훼손시키는게",
      "startSeconds": 166.64,
      "durationSeconds": 4.08
    },
    {
      "text": "[음악] 아닌가? 근데 뭐 다 이유가",
      "startSeconds": 168.991,
      "durationSeconds": 3.689
    },
    {
      "text": "있어서 이렇게 밀었겠지. 근데",
      "startSeconds": 170.72,
      "durationSeconds": 4.48
    },
    {
      "text": "개인적으로 나무를 밀었으니까 스루프를",
      "startSeconds": 172.68,
      "durationSeconds": 5.481
    },
    {
      "text": "확장해서 메가호크가 되면 좋겠다.",
      "startSeconds": 175.2,
      "durationSeconds": 4.16
    },
    {
      "text": "[웃음]",
      "startSeconds": 178.161,
      "durationSeconds": 2.879
    },
    {
      "text": ">> 가능할 수도 있겠다. 메가워크 만들어",
      "startSeconds": 179.36,
      "durationSeconds": 3.72
    },
    {
      "text": "주세요. 메가워크 여기 가능하네.",
      "startSeconds": 181.04,
      "durationSeconds": 5.04
    },
    {
      "text": "여기까지.",
      "startSeconds": 183.08,
      "durationSeconds": 3
    },
    {
      "text": "지금 이은 시간이에요. 9시",
      "startSeconds": 190.04,
      "durationSeconds": 3.72
    },
    {
      "text": "15분밖에 안 됐거든요. 그럼에도",
      "startSeconds": 191.879,
      "durationSeconds": 3.44
    },
    {
      "text": "불구하고 여기 파이프 보세요. 파이프",
      "startSeconds": 193.76,
      "durationSeconds": 5.28
    },
    {
      "text": "인기 지금 15명 정도가 대기하고",
      "startSeconds": 195.319,
      "durationSeconds": 6.081
    },
    {
      "text": "있어요. 파이프에 오시면 중요한 점이",
      "startSeconds": 199.04,
      "durationSeconds": 3.88
    },
    {
      "text": "줄을 잘 쓰셔야 돼요. 막 그냥",
      "startSeconds": 201.4,
      "durationSeconds": 2.96
    },
    {
      "text": "지나가면 안 되거든요. 이게 슬로프가",
      "startSeconds": 202.92,
      "durationSeconds": 3.52
    },
    {
      "text": "아니라 다 규칙이 있는 거기 때문에",
      "startSeconds": 204.36,
      "durationSeconds": 4.76
    },
    {
      "text": "줄을 하나, 둘, 체 줄로 서서 한",
      "startSeconds": 206.44,
      "durationSeconds": 5.12
    },
    {
      "text": "명씩 차례대로 내려가는 거예요.",
      "startSeconds": 209.12,
      "durationSeconds": 4.72
    },
    {
      "text": ">> 저의 오랜 친구 중입니다. [웃음]",
      "startSeconds": 211.56,
      "durationSeconds": 4.679
    },
    {
      "text": "지금 파이프 리뷰를 하러 왔어.",
      "startSeconds": 213.84,
      "durationSeconds": 3.88
    },
    {
      "text": ">> 예. 근데 지금 파이프 상태는 좀",
      "startSeconds": 216.239,
      "durationSeconds": 3
    },
    {
      "text": "어떤 거고 왜냐면 내가 이제",
      "startSeconds": 217.72,
      "durationSeconds": 3.64
    },
    {
      "text": "오픈하자마자 바로온게 아니니까. 근데",
      "startSeconds": 219.239,
      "durationSeconds": 4.321
    },
    {
      "text": "오픈했을 당는 엄청 막 사진으로",
      "startSeconds": 221.36,
      "durationSeconds": 4.28
    },
    {
      "text": "보기엔 안 좋아 보였는데 그 이유로",
      "startSeconds": 223.56,
      "durationSeconds": 3.56
    },
    {
      "text": "뭐 몇 번 깎았고 지금 어떤 거야?",
      "startSeconds": 225.64,
      "durationSeconds": 1.92
    },
    {
      "text": "상태가",
      "startSeconds": 227.12,
      "durationSeconds": 3.199
    },
    {
      "text": ">> 그때보다 그 꽤 많이 깎았고는데 근데",
      "startSeconds": 227.56,
      "durationSeconds": 4.679
    },
    {
      "text": "이제 높이가 조금 낮아서",
      "startSeconds": 230.319,
      "durationSeconds": 3.84
    },
    {
      "text": ">> 벽이 조금 열린 건 있는데",
      "startSeconds": 232.239,
      "durationSeconds": 3.961
    },
    {
      "text": ">> 그래도 전처럼 턱도 없고 뭐 크게",
      "startSeconds": 234.159,
      "durationSeconds": 4.041
    },
    {
      "text": "구멍이 막 나 있게 초보자 타기에는",
      "startSeconds": 236.2,
      "durationSeconds": 3.8
    },
    {
      "text": "나쁘진 않아. 나는 근데 이게",
      "startSeconds": 238.2,
      "durationSeconds": 4.64
    },
    {
      "text": "파이프가 외국처럼 좋을 순 없어. 왜",
      "startSeconds": 240,
      "durationSeconds": 5.72
    },
    {
      "text": "우리나라 사람들이 뭐 외국 가서 그",
      "startSeconds": 242.84,
      "durationSeconds": 4.599
    },
    {
      "text": "쉐이핑을 전문적으로 배운 것도 아니고",
      "startSeconds": 245.72,
      "durationSeconds": 3.719
    },
    {
      "text": "그다음에 뭐 사실 그거를 배운다고",
      "startSeconds": 247.439,
      "durationSeconds": 4
    },
    {
      "text": "리소트에서 대우가 막 좋아지는 것도",
      "startSeconds": 249.439,
      "durationSeconds": 4.401
    },
    {
      "text": "아니고 그렇기 때문에 근데 어쨌든 한",
      "startSeconds": 251.439,
      "durationSeconds": 3.88
    },
    {
      "text": "해 한해 나아지니까",
      "startSeconds": 253.84,
      "durationSeconds": 3.76
    },
    {
      "text": ">> 나는 좀 많이 응원해 주는게 좋지",
      "startSeconds": 255.319,
      "durationSeconds": 2.6
    },
    {
      "text": "않나?",
      "startSeconds": 257.6,
      "durationSeconds": 1.159
    },
    {
      "text": ">> 아 오케이 그럼 나는",
      "startSeconds": 257.919,
      "durationSeconds": 2.04
    },
    {
      "text": "프런사이드로피라는 교자",
      "startSeconds": 258.759,
      "durationSeconds": 2
    },
    {
      "text": "백사이드로피하는게 좋아.",
      "startSeconds": 259.959,
      "durationSeconds": 2.161
    },
    {
      "text": ">> 프론사이드로비 하는게 나을 거야.",
      "startSeconds": 260.759,
      "durationSeconds": 1.72
    },
    {
      "text": "오케이.",
      "startSeconds": 262.12,
      "durationSeconds": 1
    },
    {
      "text": ">> 어",
      "startSeconds": 262.479,
      "durationSeconds": 1.761
    },
    {
      "text": ">> 처음 벽",
      "startSeconds": 263.12,
      "durationSeconds": 3.6
    },
    {
      "text": ">> 세 개까지는 좀 덜 열렸어.네",
      "startSeconds": 264.24,
      "durationSeconds": 3.399
    },
    {
      "text": "번째부터 많이 열렸어.",
      "startSeconds": 266.72,
      "durationSeconds": 2.6
    },
    {
      "text": ">> 들렸어. 나 좀 많이 무서운데 어떻게",
      "startSeconds": 267.639,
      "durationSeconds": 2.441
    },
    {
      "text": "해야 돼?",
      "startSeconds": 269.32,
      "durationSeconds": 2.68
    },
    {
      "text": ">> 벽을 많이 밀어타야 돼야.",
      "startSeconds": 270.08,
      "durationSeconds": 3.92
    },
    {
      "text": ">> 어.",
      "startSeconds": 272,
      "durationSeconds": 4.039
    },
    {
      "text": "처음에는 저도 이제 파이프가 어떤지",
      "startSeconds": 274,
      "durationSeconds": 4.28
    },
    {
      "text": "모르니까 월으로 살짝 파이프 체크를",
      "startSeconds": 276.039,
      "durationSeconds": 4.081
    },
    {
      "text": "한번 해 보도록 할게요. 첫 번째도",
      "startSeconds": 278.28,
      "durationSeconds": 3.44
    },
    {
      "text": "안전, 두 번째도 안전, 세 번째는",
      "startSeconds": 280.12,
      "durationSeconds": 3.88
    },
    {
      "text": "재미니까 일단 안전하고 재밌게 한번",
      "startSeconds": 281.72,
      "durationSeconds": 4.919
    },
    {
      "text": "타보도록 할게요.",
      "startSeconds": 284,
      "durationSeconds": 2.639
    },
    {
      "text": ">> [음악]",
      "startSeconds": 291.478,
      "durationSeconds": 6.402
    },
    {
      "text": ">> We don't Bounce we",
      "startSeconds": 293.36,
      "durationSeconds": 6.08
    },
    {
      "text": "love",
      "startSeconds": 297.88,
      "durationSeconds": 4.133
    },
    {
      "text": "when its [음악]",
      "startSeconds": 299.44,
      "durationSeconds": 2.573
    },
    {
      "text": "[음악]",
      "startSeconds": 309.163,
      "durationSeconds": 2.02
    },
    {
      "text": "[음악]",
      "startSeconds": 317.023,
      "durationSeconds": 2.02
    },
    {
      "text": "제가 위에서 봤을 땐 여기가 국제",
      "startSeconds": 324.039,
      "durationSeconds": 5
    },
    {
      "text": "규격의 하프 파이프 슈퍼 파이프가",
      "startSeconds": 326.639,
      "durationSeconds": 5.521
    },
    {
      "text": "있었던 그 자리인데 올해 타기 전에",
      "startSeconds": 329.039,
      "durationSeconds": 5.28
    },
    {
      "text": "봤을 때는 파이프가 너무 작은 거",
      "startSeconds": 332.16,
      "durationSeconds": 3.319
    },
    {
      "text": "아니야? 이렇게 느꼈거든요. 근데",
      "startSeconds": 334.319,
      "durationSeconds": 3.281
    },
    {
      "text": "사실 많이 작아졌어요. 슈퍼 파이프는",
      "startSeconds": 335.479,
      "durationSeconds": 3.28
    },
    {
      "text": "아니에요. 그냥 하프 파이프예요.",
      "startSeconds": 337.6,
      "durationSeconds": 3.24
    },
    {
      "text": "근데 오히려 저는이 그냥 하프",
      "startSeconds": 338.759,
      "durationSeconds": 3.681
    },
    {
      "text": "파이프가 슈퍼 파이프가 아닌 하프",
      "startSeconds": 340.84,
      "durationSeconds": 2.919
    },
    {
      "text": "파이프가 훨씬 좋은 거 같아.",
      "startSeconds": 342.44,
      "durationSeconds": 3.92
    },
    {
      "text": "초보자나 입문자나 또 중급자가 타기에",
      "startSeconds": 343.759,
      "durationSeconds": 5.601
    },
    {
      "text": "아주 적합해. 나 생각보다 좋아서 좀",
      "startSeconds": 346.36,
      "durationSeconds": 4.6
    },
    {
      "text": "놀랬어. 어떻게 봤어?",
      "startSeconds": 349.36,
      "durationSeconds": 3
    },
    {
      "text": ">> 저 살기 바빠 가지고.",
      "startSeconds": 350.96,
      "durationSeconds": 2.88
    },
    {
      "text": ">> 아 [웃음] 살",
      "startSeconds": 352.36,
      "durationSeconds": 2.839
    },
    {
      "text": ">> 작년보다 좋아요.",
      "startSeconds": 353.84,
      "durationSeconds": 2.44
    },
    {
      "text": ">> 작년보다 좋죠.",
      "startSeconds": 355.199,
      "durationSeconds": 2.801
    },
    {
      "text": ">> 네.",
      "startSeconds": 356.28,
      "durationSeconds": 4.96
    },
    {
      "text": ">> 땡큐. 한번 더 타러 가자.",
      "startSeconds": 358,
      "durationSeconds": 4.6
    },
    {
      "text": ">> 검은 부분 보였어요?",
      "startSeconds": 361.24,
      "durationSeconds": 3.56
    },
    {
      "text": ">> 안 보였어. 그 왜 검했는지",
      "startSeconds": 362.6,
      "durationSeconds": 4.56
    },
    {
      "text": "모르겠어. 이런 색도 살짝 들어.",
      "startSeconds": 364.8,
      "durationSeconds": 3.959
    },
    {
      "text": "검은 그니까 멀리서 봤을 때 검은",
      "startSeconds": 367.16,
      "durationSeconds": 4.599
    },
    {
      "text": "부분이 좀 위험한 표시일 수도",
      "startSeconds": 368.759,
      "durationSeconds": 5.44
    },
    {
      "text": "있겠다. 모르겠어. 그 검 생각보다",
      "startSeconds": 371.759,
      "durationSeconds": 4.761
    },
    {
      "text": "들어갔을 때는 검은색 화면 검은색 그",
      "startSeconds": 374.199,
      "durationSeconds": 4.361
    },
    {
      "text": "눈들이 보이지 않았다. 그러니까 크게",
      "startSeconds": 376.52,
      "durationSeconds": 4
    },
    {
      "text": "거슬리지 않았다. 편안하게 타도",
      "startSeconds": 378.56,
      "durationSeconds": 3.359
    },
    {
      "text": "된다. 편하게 타도 된다.",
      "startSeconds": 380.52,
      "durationSeconds": 2.399
    },
    {
      "text": ">> 예.",
      "startSeconds": 381.919,
      "durationSeconds": 3.481
    },
    {
      "text": ">> 저는 한국 파이프에서 매번 느끼는",
      "startSeconds": 382.919,
      "durationSeconds": 5.68
    },
    {
      "text": "건데 오늘 월요일이에요.",
      "startSeconds": 385.4,
      "durationSeconds": 5.079
    },
    {
      "text": "아 진짜로 슬로페에 사람이 없고 다",
      "startSeconds": 388.599,
      "durationSeconds": 4.081
    },
    {
      "text": "어디 있냐면 파이프트.",
      "startSeconds": 390.479,
      "durationSeconds": 5
    },
    {
      "text": "그니까 인기가 진짜 많은 거예요. 그",
      "startSeconds": 392.68,
      "durationSeconds": 4.88
    },
    {
      "text": "한국에 파이프 많이 생기면 진짜 인기",
      "startSeconds": 395.479,
      "durationSeconds": 3.44
    },
    {
      "text": "머리 할 수 있습니다. [음악] 그",
      "startSeconds": 397.56,
      "durationSeconds": 2.759
    },
    {
      "text": "파이프 좋아하는 사람이 이렇게나",
      "startSeconds": 398.919,
      "durationSeconds": 2.961
    },
    {
      "text": "많아요. 지금 아침 9시 20분밖에",
      "startSeconds": 400.319,
      "durationSeconds": 3.841
    },
    {
      "text": "안 됐어요. 근데 7시에 나와서",
      "startSeconds": 401.88,
      "durationSeconds": 3.56
    },
    {
      "text": "철리프트하고 지금 다 와 있는",
      "startSeconds": 404.16,
      "durationSeconds": 5.159
    },
    {
      "text": "거예요. 아 감동이에요.",
      "startSeconds": 405.44,
      "durationSeconds": 5.879
    },
    {
      "text": ">> 광기야 내가 지금 파이프 리뷰하고",
      "startSeconds": 409.319,
      "durationSeconds": 2.801
    },
    {
      "text": "있어.",
      "startSeconds": 411.319,
      "durationSeconds": 2.641
    },
    {
      "text": ">> 파이프 어떤지 한마디 해 줘.",
      "startSeconds": 412.12,
      "durationSeconds": 2.88
    },
    {
      "text": ">> 파프 최악이에요.",
      "startSeconds": 413.96,
      "durationSeconds": 1.919
    },
    {
      "text": ">> 진짜",
      "startSeconds": 415,
      "durationSeconds": 2.36
    },
    {
      "text": ">> 나는 생각보다 좋거든.",
      "startSeconds": 415.879,
      "durationSeconds": 3.121
    },
    {
      "text": ">> 저는 좋은 파이프를 타다 왔잖아요.",
      "startSeconds": 417.36,
      "durationSeconds": 3.239
    },
    {
      "text": ">> 그렇지. 그러니까 내가 봤을 때이",
      "startSeconds": 419,
      "durationSeconds": 3.52
    },
    {
      "text": "파이프는 비기너들한테는 엄청 [음악]",
      "startSeconds": 420.599,
      "durationSeconds": 2.28
    },
    {
      "text": "좋은",
      "startSeconds": 422.52,
      "durationSeconds": 1.239
    },
    {
      "text": ">> 엄청 좋아요.",
      "startSeconds": 422.879,
      "durationSeconds": 2.681
    },
    {
      "text": ">> 그니까 트랜지션이랑",
      "startSeconds": 423.759,
      "durationSeconds": 3.641
    },
    {
      "text": "버티칼 전까지는",
      "startSeconds": 425.56,
      "durationSeconds": 3.88
    },
    {
      "text": ">> 정년보다 엄청 깔끔",
      "startSeconds": 427.4,
      "durationSeconds": 3.28
    },
    {
      "text": ">> 벽이 열려 있고맞.",
      "startSeconds": 429.44,
      "durationSeconds": 2.72
    },
    {
      "text": ">> 그러니까 높이 뜨기가 어려운 거지.",
      "startSeconds": 430.68,
      "durationSeconds": 3.359
    },
    {
      "text": "그니까 나는 어차피 높이 안 뜨니까",
      "startSeconds": 432.16,
      "durationSeconds": 4.879
    },
    {
      "text": "나한테 너무 좋다.",
      "startSeconds": 434.039,
      "durationSeconds": 4.84
    },
    {
      "text": ">> 출발할 때 우리가 신호가 있어.",
      "startSeconds": 437.039,
      "durationSeconds": 4.84
    },
    {
      "text": "드로인넥",
      "startSeconds": 438.879,
      "durationSeconds": 3
    },
    {
      "text": "파이프 총평하도록 하겠습니다.",
      "startSeconds": 476.8,
      "durationSeconds": 3.88
    },
    {
      "text": "아침부터 지금 전신 운동 엄청",
      "startSeconds": 478.96,
      "durationSeconds": 4.48
    },
    {
      "text": "있거든요. 이게 파이프가 전신 운동이",
      "startSeconds": 480.68,
      "durationSeconds": 5.4
    },
    {
      "text": "다 됩니다. 그리고 안전하게 타면",
      "startSeconds": 483.44,
      "durationSeconds": 4.92
    },
    {
      "text": "누구나 쉽고 재밌게 탈 수 있어요.",
      "startSeconds": 486.08,
      "durationSeconds": 6.239
    },
    {
      "text": "사실은 사진만 보고 아 진짜 이거",
      "startSeconds": 488.36,
      "durationSeconds": 6
    },
    {
      "text": "아예 못 탈 정도겠다. 탈 수 없겠다",
      "startSeconds": 492.319,
      "durationSeconds": 4.401
    },
    {
      "text": "정도씩 생각하고 왔는데 생각보다",
      "startSeconds": 494.36,
      "durationSeconds": 4.119
    },
    {
      "text": "좋습니다. 그니까 그 좋다는 게념이",
      "startSeconds": 496.72,
      "durationSeconds": 4.599
    },
    {
      "text": "뭐냐면 국가 대표나 프로 정도의",
      "startSeconds": 498.479,
      "durationSeconds": 5.56
    },
    {
      "text": "레벨로 한 반 키 이상 떠, 한 키",
      "startSeconds": 501.319,
      "durationSeconds": 4.801
    },
    {
      "text": "정도 떠, 그거는 불가능해요. 왜",
      "startSeconds": 504.039,
      "durationSeconds": 4.681
    },
    {
      "text": "불가능하냐면 파이프 각도 자체가 많이",
      "startSeconds": 506.12,
      "durationSeconds": 4.44
    },
    {
      "text": "열려 있어요. 그럼 밖으로 날아가게",
      "startSeconds": 508.72,
      "durationSeconds": 4.879
    },
    {
      "text": "되거든요. 무조건. 하지만 입문자,",
      "startSeconds": 510.56,
      "durationSeconds": 5.959
    },
    {
      "text": "초급자, 중급자들은 이거 뜨려면 5년",
      "startSeconds": 513.599,
      "durationSeconds": 5.521
    },
    {
      "text": "타야 돼요. 그런 분들에게는 버텀도",
      "startSeconds": 516.519,
      "durationSeconds": 4.64
    },
    {
      "text": "깨끗해, 트랜션도 깨끗해, 월도",
      "startSeconds": 519.12,
      "durationSeconds": 5.039
    },
    {
      "text": "깨끗해. 충분히 재미있게 잘 탈 수",
      "startSeconds": 521.159,
      "durationSeconds": 5.001
    },
    {
      "text": "있으니까 다른 스키장 있는 분들, 또",
      "startSeconds": 524.159,
      "durationSeconds": 3.961
    },
    {
      "text": "파이프를 타고 싶은 분들 와서 즐겨",
      "startSeconds": 526.16,
      "durationSeconds": 5.04
    },
    {
      "text": "주시면 좋겠고 혹시나 파이프를 깎아",
      "startSeconds": 528.12,
      "durationSeconds": 5.64
    },
    {
      "text": "주시는 분이이 영상을 보실지",
      "startSeconds": 531.2,
      "durationSeconds": 5.04
    },
    {
      "text": "모르겠어요. 근데 정말로 일단",
      "startSeconds": 533.76,
      "durationSeconds": 4.72
    },
    {
      "text": "감사하다는 말씀 전해 드리고 싶고",
      "startSeconds": 536.24,
      "durationSeconds": 4.32
    },
    {
      "text": "보셨잖아요. 100명 가까이 파이프를",
      "startSeconds": 538.48,
      "durationSeconds": 3.64
    },
    {
      "text": "이용하고 있습니다. 정말 잘",
      "startSeconds": 540.56,
      "durationSeconds": 4.2
    },
    {
      "text": "부탁드리고 더 최선을 다해서 깎아",
      "startSeconds": 542.12,
      "durationSeconds": 4.6
    },
    {
      "text": "주시면 우리 정말 감사한 마음으로",
      "startSeconds": 544.76,
      "durationSeconds": 3.4
    },
    {
      "text": "파이브 팔 수 있으니까 잘",
      "startSeconds": 546.72,
      "durationSeconds": 5.76
    },
    {
      "text": "부탁드리겠습니다. 감사합니다.",
      "startSeconds": 548.16,
      "durationSeconds": 4.32
    }
  ]
}
```

### summaries/DYTCkzplKSQ.txt

```text
안녕하세요. 보타남입니다. 오랜만에
한국에서 인사드립니다. 저는 지금
평창, 휘닉스 파크에 와 있습니다.
너무 오랜만에 한국 스키장에 왔는데
대한민국의 유일한 시설이 바로이
피닉스 파크에 있습니다. 그 시설은
바로 하프 파이프. 지금 최강 선수
전 세계에서 지금 탑을 달리고 있는
선수죠. 과연 대한민국 하프파이프는
어떨지 저와 함께 체크 체크 체크하러
가보시죠.
구독과
좋아요를
눌러주세요.
>> 누구세요?
>> 안녕하십니까.
>> 전 스노우모드 국가표 권진입니다.
>> 지금 내가 한국에 오랜만에 와서
파이프를 촬영하러 온 거야. 근데
한국 파이프를 내가 지금 어떤지 아예
모르잖아. 전 세계 제일 좋은데만
있다가 왔으니까. 근데 이제 너도
좋은 파이프를 경을 많이 해봤으니까.
지금 한국 파이프 상태는 어때?
>> 다 이게 노력해서 깎은 거니까 막 뭐
너무 비난할 순 없지만 조금 아쉬운
건 사실이긴 하죠. 내가 그 직접
가서 보면 이제 확실히 체감하게 될
거야.
>> 형은 이제 좋은데 있따 왔으니까 바로
체감할 수 있어. 저는 한국 파이프
많이 타서이 정도 출근이 좋아요.
>> 아 진짜 탈만해요.
>> 그럼 내가 오랜만에 가서 파이프를 탈
건데
>> 그니까 처음부터 조심히 타야 돼?
아니면 그
>> 완전 조심히 완전 조심
>> 완전 조심 아마 오늘 재밌는 상황에
연출될 수도 있어요.
>> 아 [웃음] 그래?
자, 알겠어요. 조심히 파이프 타러가
볼게요. 감사합니다.
피닉스 파크에서 호크리프트를 타면
파이프로 갈 수 있거든요. 근데 제가
국내 유일한 시설이라고 표현했잖아요.
근데 그게 좀 속상하기는 해요.
왜냐하면 2000년도 초반에는
스키장에 파이프가 없으면 그게
스키장이야 할 정도로 모든 스키장에
하프 파이프가 있어요. 아시는 분도
계시겠지만 [음악] 대명, 하이원,
휘팝, 웰팝, 용평도 있었지. 오크벨
심지어 오크밸리도 있었어.
>> 강촌
>> 강촌에도 있었어요. 진짜로. 그러니까
모든 스키장에 여기 [음악] 어떻게
핫파이프가 있어라고 생각하는 그
스키장에도 파파이프가 다 있었습니다.
현재는 우리가 올림픽도 했잖아요.
평창 올림픽 2018 평창 올림픽도
한 그런 나라인데 유일하게 파이프가
딱 한 군데 남아 있어요. 아 소망이
있다면 [음악] 많은 곳에 파이프가
많이 생겼으면 좋겠습니다. 미니
파이프라도 좋아요. 저기 봐봐. 눈이
왜 새까 맞지? 누가 저기다가 그거
핫팩 던졌나? 눈이 어떡하면
새감하죠? [음악] 지금 1월 중순
1월 중순인데 파이프 벽쪽이
새감해요. 좀 가까이 가서 보면은 왜
새감한지 알 수 있을 것 같습니다.
나 오늘 휠스파크 처음인데 근데 여기
왜 이렇게 허 벌판이 됐어? [웃음]
아 진짜
>> 여기 나무를 다 벌먹했어요. 제가
듣기로는 여기가 살림청이랑 스키장이랑
같이
>> 이렇게 땅이 지분이 달라가지가
산림청에서 필요로 해 가지고 벌목을
했다는 얘기도 알고 있습니다.
>> 아니 근데 상식적으로 나무를 베면
이게 자연 환경을 조금 훼손시키는게
[음악] 아닌가? 근데 뭐 다 이유가
있어서 이렇게 밀었겠지. 근데
개인적으로 나무를 밀었으니까 스루프를
확장해서 메가호크가 되면 좋겠다.
[웃음]
>> 가능할 수도 있겠다. 메가워크 만들어
주세요. 메가워크 여기 가능하네.
여기까지.
지금 이은 시간이에요. 9시
15분밖에 안 됐거든요. 그럼에도
불구하고 여기 파이프 보세요. 파이프
인기 지금 15명 정도가 대기하고
있어요. 파이프에 오시면 중요한 점이
줄을 잘 쓰셔야 돼요. 막 그냥
지나가면 안 되거든요. 이게 슬로프가
아니라 다 규칙이 있는 거기 때문에
줄을 하나, 둘, 체 줄로 서서 한
명씩 차례대로 내려가는 거예요.
>> 저의 오랜 친구 중입니다. [웃음]
지금 파이프 리뷰를 하러 왔어.
>> 예. 근데 지금 파이프 상태는 좀
어떤 거고 왜냐면 내가 이제
오픈하자마자 바로온게 아니니까. 근데
오픈했을 당는 엄청 막 사진으로
보기엔 안 좋아 보였는데 그 이유로
뭐 몇 번 깎았고 지금 어떤 거야?
상태가
>> 그때보다 그 꽤 많이 깎았고는데 근데
이제 높이가 조금 낮아서
>> 벽이 조금 열린 건 있는데
>> 그래도 전처럼 턱도 없고 뭐 크게
구멍이 막 나 있게 초보자 타기에는
나쁘진 않아. 나는 근데 이게
파이프가 외국처럼 좋을 순 없어. 왜
우리나라 사람들이 뭐 외국 가서 그
쉐이핑을 전문적으로 배운 것도 아니고
그다음에 뭐 사실 그거를 배운다고
리소트에서 대우가 막 좋아지는 것도
아니고 그렇기 때문에 근데 어쨌든 한
해 한해 나아지니까
>> 나는 좀 많이 응원해 주는게 좋지
않나?
>> 아 오케이 그럼 나는
프런사이드로피라는 교자
백사이드로피하는게 좋아.
>> 프론사이드로비 하는게 나을 거야.
오케이.
>> 어
>> 처음 벽
>> 세 개까지는 좀 덜 열렸어.네
번째부터 많이 열렸어.
>> 들렸어. 나 좀 많이 무서운데 어떻게
해야 돼?
>> 벽을 많이 밀어타야 돼야.
>> 어.
처음에는 저도 이제 파이프가 어떤지
모르니까 월으로 살짝 파이프 체크를
한번 해 보도록 할게요. 첫 번째도
안전, 두 번째도 안전, 세 번째는
재미니까 일단 안전하고 재밌게 한번
타보도록 할게요.
>> [음악]
>> We don't Bounce we
love
when its [음악]
[음악]
[음악]
제가 위에서 봤을 땐 여기가 국제
규격의 하프 파이프 슈퍼 파이프가
있었던 그 자리인데 올해 타기 전에
봤을 때는 파이프가 너무 작은 거
아니야? 이렇게 느꼈거든요. 근데
사실 많이 작아졌어요. 슈퍼 파이프는
아니에요. 그냥 하프 파이프예요.
근데 오히려 저는이 그냥 하프
파이프가 슈퍼 파이프가 아닌 하프
파이프가 훨씬 좋은 거 같아.
초보자나 입문자나 또 중급자가 타기에
아주 적합해. 나 생각보다 좋아서 좀
놀랬어. 어떻게 봤어?
>> 저 살기 바빠 가지고.
>> 아 [웃음] 살
>> 작년보다 좋아요.
>> 작년보다 좋죠.
>> 네.
>> 땡큐. 한번 더 타러 가자.
>> 검은 부분 보였어요?
>> 안 보였어. 그 왜 검했는지
모르겠어. 이런 색도 살짝 들어.
검은 그니까 멀리서 봤을 때 검은
부분이 좀 위험한 표시일 수도
있겠다. 모르겠어. 그 검 생각보다
들어갔을 때는 검은색 화면 검은색 그
눈들이 보이지 않았다. 그러니까 크게
거슬리지 않았다. 편안하게 타도
된다. 편하게 타도 된다.
>> 예.
>> 저는 한국 파이프에서 매번 느끼는
건데 오늘 월요일이에요.
아 진짜로 슬로페에 사람이 없고 다
어디 있냐면 파이프트.
그니까 인기가 진짜 많은 거예요. 그
한국에 파이프 많이 생기면 진짜 인기
머리 할 수 있습니다. [음악] 그
파이프 좋아하는 사람이 이렇게나
많아요. 지금 아침 9시 20분밖에
안 됐어요. 근데 7시에 나와서
철리프트하고 지금 다 와 있는
거예요. 아 감동이에요.
>> 광기야 내가 지금 파이프 리뷰하고
있어.
>> 파이프 어떤지 한마디 해 줘.
>> 파프 최악이에요.
>> 진짜
>> 나는 생각보다 좋거든.
>> 저는 좋은 파이프를 타다 왔잖아요.
>> 그렇지. 그러니까 내가 봤을 때이
파이프는 비기너들한테는 엄청 [음악]
좋은
>> 엄청 좋아요.
>> 그니까 트랜지션이랑
버티칼 전까지는
>> 정년보다 엄청 깔끔
>> 벽이 열려 있고맞.
>> 그러니까 높이 뜨기가 어려운 거지.
그니까 나는 어차피 높이 안 뜨니까
나한테 너무 좋다.
>> 출발할 때 우리가 신호가 있어.
드로인넥
파이프 총평하도록 하겠습니다.
아침부터 지금 전신 운동 엄청
있거든요. 이게 파이프가 전신 운동이
다 됩니다. 그리고 안전하게 타면
누구나 쉽고 재밌게 탈 수 있어요.
사실은 사진만 보고 아 진짜 이거
아예 못 탈 정도겠다. 탈 수 없겠다
정도씩 생각하고 왔는데 생각보다
좋습니다. 그니까 그 좋다는 게념이
뭐냐면 국가 대표나 프로 정도의
레벨로 한 반 키 이상 떠, 한 키
정도 떠, 그거는 불가능해요. 왜
불가능하냐면 파이프 각도 자체가 많이
열려 있어요. 그럼 밖으로 날아가게
되거든요. 무조건. 하지만 입문자,
초급자, 중급자들은 이거 뜨려면 5년
타야 돼요. 그런 분들에게는 버텀도
깨끗해, 트랜션도 깨끗해, 월도
깨끗해. 충분히 재미있게 잘 탈 수
있으니까 다른 스키장 있는 분들, 또
파이프를 타고 싶은 분들 와서 즐겨
주시면 좋겠고 혹시나 파이프를 깎아
주시는 분이이 영상을 보실지
모르겠어요. 근데 정말로 일단
감사하다는 말씀 전해 드리고 싶고
보셨잖아요. 100명 가까이 파이프를
이용하고 있습니다. 정말 잘
부탁드리고 더 최선을 다해서 깎아
주시면 우리 정말 감사한 마음으로
파이브 팔 수 있으니까 잘
부탁드리겠습니다. 감사합니다.
```

### summaries/FeN0XfU5P8I.json

```json
{
  "ok": true,
  "videoId": "FeN0XfU5P8I",
  "metadata": {
    "videoId": "FeN0XfU5P8I",
    "title": "전용기 빌렸습니다",
    "duration": "7:00",
    "publishDate": "2026-02-11",
    "nativeChapters": []
  },
  "segments": [
    {
      "text": "I rented a private jet.",
      "startSeconds": 0.8,
      "durationSeconds": 1.3
    },
    {
      "text": "It's been a dream of mine since I was little, to fly in a private jet, so,",
      "startSeconds": 4.577,
      "durationSeconds": 4.028
    },
    {
      "text": "ever since I started my channel, I've been going on and on, about travelling on one.",
      "startSeconds": 8.855,
      "durationSeconds": 4.541
    },
    {
      "text": "And I've been talking with a certain company about it, for about two years.",
      "startSeconds": 13.646,
      "durationSeconds": 2.828
    },
    {
      "text": "But the thing is, if I were to rent a jet from Korea to wherever my destination",
      "startSeconds": 16.735,
      "durationSeconds": 4.332
    },
    {
      "text": "would be, it'd cost me at least 80 to 200 million won. So when I was like, \"Is there",
      "startSeconds": 21.317,
      "durationSeconds": 5.137
    },
    {
      "text": "ANY other way we could do this for a little cheaper? \" I was told they had",
      "startSeconds": 26.704,
      "durationSeconds": 3.883
    },
    {
      "text": "last- minute discounds, just like regular airlines. If a client gets off a",
      "startSeconds": 30.837,
      "durationSeconds": 3.159
    },
    {
      "text": "jet at the destination, and the plane were to return without a passenger,",
      "startSeconds": 34.246,
      "durationSeconds": 3.25
    },
    {
      "text": "you could get on that return flight a bit cheaper.",
      "startSeconds": 37.746,
      "durationSeconds": 2.103
    },
    {
      "text": "And of course, it's only relatively cheaper, and I might not be",
      "startSeconds": 40.134,
      "durationSeconds": 3.461
    },
    {
      "text": "able to pick my date, or destination, but since my literal purpose is to fly on",
      "startSeconds": 43.845,
      "durationSeconds": 3.634
    },
    {
      "text": "a private jet, I asked them to let me know if something like that came up. And they",
      "startSeconds": 47.729,
      "durationSeconds": 3.188
    },
    {
      "text": "reached out to me a couple days ago, telling me that there was a flight",
      "startSeconds": 51.167,
      "durationSeconds": 3.088
    },
    {
      "text": "available from Cebu to Singapore for a cheaper price. It IS on a bit of a",
      "startSeconds": 54.505,
      "durationSeconds": 3.458
    },
    {
      "text": "tight schedule. I made zero won this month. Nada. Didn't get any sponsors",
      "startSeconds": 58.213,
      "durationSeconds": 3.114
    },
    {
      "text": "this month, so I made nothing. 't have any So I couldn't let an opportunity like",
      "startSeconds": 61.577,
      "durationSeconds": 3.014
    },
    {
      "text": "this slip away. So I pulled together literally all the money I could to book",
      "startSeconds": 64.841,
      "durationSeconds": 3.219
    },
    {
      "text": "a flight, and so now, I am off to Cebu.",
      "startSeconds": 68.31,
      "durationSeconds": 2.266
    },
    {
      "text": "[It's cold as heck] [Private jet company sent me a cab] [Maybach cab is wild]",
      "startSeconds": 70.826,
      "durationSeconds": 5.351
    },
    {
      "text": "I arrived in Cebu. The time's right around 1a. m. But the thing is, the flight",
      "startSeconds": 84.571,
      "durationSeconds": 5.046
    },
    {
      "text": "to Singapore doesn't depart till 1p. m. today, 12 hours from now, so I booked a",
      "startSeconds": 89.867,
      "durationSeconds": 3.937
    },
    {
      "text": "hotel in the airport. Trying to get some sleep. Gonna get some shut- eye,",
      "startSeconds": 94.054,
      "durationSeconds": 3.268
    },
    {
      "text": "get freshened up, and then get going. Alright, we're finally off to fly on our",
      "startSeconds": 97.572,
      "durationSeconds": 3.851
    },
    {
      "text": "private jet. And apparently, we're not flying out of Cebu Airport like I",
      "startSeconds": 101.673,
      "durationSeconds": 2.947
    },
    {
      "text": "usually would. They have like this private hangar where they fly in and out,",
      "startSeconds": 104.87,
      "durationSeconds": 3.085
    },
    {
      "text": "so yeah, that's where we're headed right now. This private hangar. And we're",
      "startSeconds": 108.205,
      "durationSeconds": 3.365
    },
    {
      "text": "here! Security was pretty tight here. I almost felt like I was in a restricted",
      "startSeconds": 111.82,
      "durationSeconds": 4.028
    },
    {
      "text": "area where I shoudn't be. So yeah. This part was a little bit scary. But once",
      "startSeconds": 116.098,
      "durationSeconds": 3.814
    },
    {
      "text": "I showed them my passport and made a call, the employees there came out to show",
      "startSeconds": 120.162,
      "durationSeconds": 3.501
    },
    {
      "text": "me in. I was curious to see if they checked luggage on private jets,",
      "startSeconds": 123.913,
      "durationSeconds": 3.137
    },
    {
      "text": "which they did! But since I was the only one being checked, it didn't take long",
      "startSeconds": 127.3,
      "durationSeconds": 4.819
    },
    {
      "text": "at all. And now we're off to catch our flight. It's probably been less than",
      "startSeconds": 132.369,
      "durationSeconds": 4.344
    },
    {
      "text": "five minutes since we arrived at the hangar. And this, is the private jet",
      "startSeconds": 136.963,
      "durationSeconds": 3.769
    },
    {
      "text": "I'll be taking today. It's not a big plane. It's quite small. I got too",
      "startSeconds": 140.982,
      "durationSeconds": 4.045
    },
    {
      "text": "excited and arrived early, so I waited for a bit. I didn't have to check in my",
      "startSeconds": 145.277,
      "durationSeconds": 3.509
    },
    {
      "text": "luggage like I would on normal flights. Because there's like this trunk",
      "startSeconds": 149.036,
      "durationSeconds": 2.498
    },
    {
      "text": "compartment right here. So they loaded up my suitcase here. I got to look around the",
      "startSeconds": 151.784,
      "durationSeconds": 3.331
    },
    {
      "text": "runway for a bit. And although this was a private hangar, it is connected to",
      "startSeconds": 155.365,
      "durationSeconds": 3.567
    },
    {
      "text": "the airport. So they actually share the same runway that they use at",
      "startSeconds": 159.182,
      "durationSeconds": 3.281
    },
    {
      "text": "Saybu airport. I got to see some planes taking off from super up- close, which was",
      "startSeconds": 162.713,
      "durationSeconds": 3.58
    },
    {
      "text": "pretty insane on its own. And now, it was finally time to fly on my private jet.",
      "startSeconds": 166.543,
      "durationSeconds": 4.059
    },
    {
      "text": "Once I took a seat, they brought me some snacks, which was nice. On this",
      "startSeconds": 170.852,
      "durationSeconds": 3.734
    },
    {
      "text": "flight were two pilots, two flight attendants, the CEO of the jet company,",
      "startSeconds": 174.836,
      "durationSeconds": 4.163
    },
    {
      "text": "and the Dokgodok crew. By the way, the CEO of the company sponsored a part of the",
      "startSeconds": 179.249,
      "durationSeconds": 4.315
    },
    {
      "text": "charges for this private jet. So a huge shoutout to him. You can rent a private",
      "startSeconds": 183.814,
      "durationSeconds": 4.355
    },
    {
      "text": "jet just like this one on UJT AllRide. If you go to their Instagram, you'll see",
      "startSeconds": 188.419,
      "durationSeconds": 4.602
    },
    {
      "text": "these real- time posts of discounts, So yeah, if you ever need private jets,",
      "startSeconds": 193.271,
      "durationSeconds": 2.941
    },
    {
      "text": "now you know where to look. Back to the video, it's time for takeoff.",
      "startSeconds": 196.462,
      "durationSeconds": 3.527
    },
    {
      "text": "The captain came out himself to give us all the announcements. I can see the",
      "startSeconds": 200.239,
      "durationSeconds": 4.038
    },
    {
      "text": "cockpit from my seat. Isn't that crazy? I wondered if the takeoff would feel any",
      "startSeconds": 204.527,
      "durationSeconds": 3.723
    },
    {
      "text": "different on a small plane, but you know, it felt exactly the same. But if I'm",
      "startSeconds": 208.5,
      "durationSeconds": 4.683
    },
    {
      "text": "being honest, the actual flight lowkey felt crazy. I fly all the time, so I",
      "startSeconds": 213.433,
      "durationSeconds": 3.983
    },
    {
      "text": "didn't expect much from it, but I feel like being on a private jet makes all",
      "startSeconds": 217.666,
      "durationSeconds": 3.76
    },
    {
      "text": "the difference. Even though I have dreamed of flying like this ever since I was a",
      "startSeconds": 221.676,
      "durationSeconds": 3.574
    },
    {
      "text": "little kid, I never thought that I'd actually be able to. But now I'm actually",
      "startSeconds": 225.5,
      "durationSeconds": 3.835
    },
    {
      "text": "doing it! So yeah, that was a bit trippy to think about. I feel like I've really",
      "startSeconds": 229.585,
      "durationSeconds": 3.882
    },
    {
      "text": "made it in life, you know? Weather looked a bit disappointing from the ground,",
      "startSeconds": 233.717,
      "durationSeconds": 3.638
    },
    {
      "text": "but the clouds looked amazing from above. I mean, even more so than they usually do.",
      "startSeconds": 237.605,
      "durationSeconds": 4.652
    },
    {
      "text": "And now, the highlight of any flight: the in- flight meal. I don't speak English",
      "startSeconds": 242.507,
      "durationSeconds": 4.48
    },
    {
      "text": "very well, so the CEO had to be my interpreter. Apparently, the choice was",
      "startSeconds": 247.237,
      "durationSeconds": 4.586
    },
    {
      "text": "between chicken, beef, and fish. And so I went with beef. There's no",
      "startSeconds": 252.073,
      "durationSeconds": 5.049
    },
    {
      "text": "kitchen, obviously, so they pulled these out of a bag and heated them up for us.",
      "startSeconds": 257.372,
      "durationSeconds": 3.389
    },
    {
      "text": "I don't know if it's because we were on a private jet, but personally, I thought it",
      "startSeconds": 261.011,
      "durationSeconds": 3.407
    },
    {
      "text": "was pretty delicious. And after that, dessert was served. A piece of cake that's",
      "startSeconds": 264.668,
      "durationSeconds": 4.205
    },
    {
      "text": "kinda like castella, along with some fruit. I'm not a big coffee or",
      "startSeconds": 269.123,
      "durationSeconds": 3.091
    },
    {
      "text": "tea person, so I skipped tea. And then I noticed this tiny little screen on",
      "startSeconds": 272.464,
      "durationSeconds": 4.17
    },
    {
      "text": "the side, which was showing the flight information and such. There was a phone on",
      "startSeconds": 276.884,
      "durationSeconds": 3.649
    },
    {
      "text": "board as well, which I personally didn't need. And obviously, I HAD to check",
      "startSeconds": 280.783,
      "durationSeconds": 3.561
    },
    {
      "text": "out the restroom. The toilet kinda looks like a chair. And here's the sink.",
      "startSeconds": 284.594,
      "durationSeconds": 4.148
    },
    {
      "text": "Pretty cool. This plane is a 6- seater, so when they get 6 passengers, they don't",
      "startSeconds": 288.992,
      "durationSeconds": 4.269
    },
    {
      "text": "have flight attendants. It's only when they have five passengers or fewer that",
      "startSeconds": 293.511,
      "durationSeconds": 3.464
    },
    {
      "text": "they do. It was about a four- hour flight from Cebu to Singapore, And some time into",
      "startSeconds": 297.225,
      "durationSeconds": 4.777
    },
    {
      "text": "the flight, my excitement started to die out a litle. I started getting a",
      "startSeconds": 302.252,
      "durationSeconds": 3.097
    },
    {
      "text": "little sleepy, so I took a nap. The seats didn't recline all the way back, but they",
      "startSeconds": 305.599,
      "durationSeconds": 3.815
    },
    {
      "text": "were comfortable. I couldn't ask for a better seat for a quick nap. There was",
      "startSeconds": 309.664,
      "durationSeconds": 3.665
    },
    {
      "text": "still some time left after I woke up, so I fiddled with my \"Today\" cards for a",
      "startSeconds": 313.579,
      "durationSeconds": 3.849
    },
    {
      "text": "little bit of practice. Playing with cards on a private flight? What is this?",
      "startSeconds": 317.678,
      "durationSeconds": 3.571
    },
    {
      "text": "\"Now You See Me\"? And then it was time for our last snack before landing. And then",
      "startSeconds": 321.499,
      "durationSeconds": 4.961
    },
    {
      "text": "of course, the landing. Normal flights make you prepare for landing about half an",
      "startSeconds": 326.71,
      "durationSeconds": 4.254
    },
    {
      "text": "hour in advance, but on a private jet, it was like right before the",
      "startSeconds": 331.214,
      "durationSeconds": 3.682
    },
    {
      "text": "actual landing. I was also curious about the landing experience, and yes, it was as",
      "startSeconds": 335.146,
      "durationSeconds": 4.163
    },
    {
      "text": "smooth as I expected. Yes! We're finally in Singapore, baby! The weather makes the",
      "startSeconds": 339.559,
      "durationSeconds": 4.531
    },
    {
      "text": "plane seem even cooler than I remember it to be. As soon as we got off, a bus came",
      "startSeconds": 344.34,
      "durationSeconds": 3.988
    },
    {
      "text": "to pick us up right in front of the plane. We landed at an airport dedicated to",
      "startSeconds": 348.578,
      "durationSeconds": 4.364
    },
    {
      "text": "private jets, not Changi airport. Apparently, they fix the aircrafts here",
      "startSeconds": 353.192,
      "durationSeconds": 3.858
    },
    {
      "text": "as well. And apparently, all of these are private jets. I think this every time I do",
      "startSeconds": 357.3,
      "durationSeconds": 4.335
    },
    {
      "text": "one of these videos, but man, are there a lot of rich people in this world.",
      "startSeconds": 361.885,
      "durationSeconds": 3.015
    },
    {
      "text": "This place has as many planes parked here as my apartment building does cars. We got",
      "startSeconds": 365.15,
      "durationSeconds": 4.459
    },
    {
      "text": "off the car right at the immigration office. Obviously, since no",
      "startSeconds": 369.859,
      "durationSeconds": 2.757
    },
    {
      "text": "one else was going through it, there was not a queue in sight. The immigration",
      "startSeconds": 372.866,
      "durationSeconds": 3.436
    },
    {
      "text": "process only took about a minute as well. This is a dedicated lounge for those",
      "startSeconds": 376.552,
      "durationSeconds": 4.252
    },
    {
      "text": "waiting for their private jets or transfer flights. This place is",
      "startSeconds": 381.054,
      "durationSeconds": 3.569
    },
    {
      "text": "proper boujie. I honestly thought this would turn out to be a 20- minute video",
      "startSeconds": 384.873,
      "durationSeconds": 3.721
    },
    {
      "text": "at least, but it's been a while since I last filmed a full- length video. I didn't",
      "startSeconds": 388.844,
      "durationSeconds": 3.039
    },
    {
      "text": "realize how short it'd be till I started editing. Anyway, they bring the",
      "startSeconds": 392.133,
      "durationSeconds": 2.762
    },
    {
      "text": "luggage out to the entrance once we leave the lobby. See all these expensive cars",
      "startSeconds": 395.145,
      "durationSeconds": 3.685
    },
    {
      "text": "parked out front? Crazy. The private jet company called us a van as well, so the",
      "startSeconds": 399.08,
      "durationSeconds": 4.246
    },
    {
      "text": "ride to the hotel was a breeze. And yeah, that's all for today's video! I've noticed",
      "startSeconds": 403.576,
      "durationSeconds": 4.093
    },
    {
      "text": "that a lot of you have been watching my videos without subscribing. So if you",
      "startSeconds": 407.919,
      "durationSeconds": 3.742
    },
    {
      "text": "haven't done so already, please go ahead and hit that subscribe. And I'll make sure",
      "startSeconds": 411.911,
      "durationSeconds": 3.734
    },
    {
      "text": "to be back with bigger, better, and more entertaining content.",
      "startSeconds": 415.895,
      "durationSeconds": 2.838
    },
    {
      "text": "Thank you for watching!",
      "startSeconds": 418.983,
      "durationSeconds": 1.512
    }
  ]
}
```

### summaries/FeN0XfU5P8I.txt

```text
I rented a private jet.
It's been a dream of mine since I was little, to fly in a private jet, so,
ever since I started my channel, I've been going on and on, about travelling on one.
And I've been talking with a certain company about it, for about two years.
But the thing is, if I were to rent a jet from Korea to wherever my destination
would be, it'd cost me at least 80 to 200 million won. So when I was like, "Is there
ANY other way we could do this for a little cheaper? " I was told they had
last- minute discounds, just like regular airlines. If a client gets off a
jet at the destination, and the plane were to return without a passenger,
you could get on that return flight a bit cheaper.
And of course, it's only relatively cheaper, and I might not be
able to pick my date, or destination, but since my literal purpose is to fly on
a private jet, I asked them to let me know if something like that came up. And they
reached out to me a couple days ago, telling me that there was a flight
available from Cebu to Singapore for a cheaper price. It IS on a bit of a
tight schedule. I made zero won this month. Nada. Didn't get any sponsors
this month, so I made nothing. 't have any So I couldn't let an opportunity like
this slip away. So I pulled together literally all the money I could to book
a flight, and so now, I am off to Cebu.
[It's cold as heck] [Private jet company sent me a cab] [Maybach cab is wild]
I arrived in Cebu. The time's right around 1a. m. But the thing is, the flight
to Singapore doesn't depart till 1p. m. today, 12 hours from now, so I booked a
hotel in the airport. Trying to get some sleep. Gonna get some shut- eye,
get freshened up, and then get going. Alright, we're finally off to fly on our
private jet. And apparently, we're not flying out of Cebu Airport like I
usually would. They have like this private hangar where they fly in and out,
so yeah, that's where we're headed right now. This private hangar. And we're
here! Security was pretty tight here. I almost felt like I was in a restricted
area where I shoudn't be. So yeah. This part was a little bit scary. But once
I showed them my passport and made a call, the employees there came out to show
me in. I was curious to see if they checked luggage on private jets,
which they did! But since I was the only one being checked, it didn't take long
at all. And now we're off to catch our flight. It's probably been less than
five minutes since we arrived at the hangar. And this, is the private jet
I'll be taking today. It's not a big plane. It's quite small. I got too
excited and arrived early, so I waited for a bit. I didn't have to check in my
luggage like I would on normal flights. Because there's like this trunk
compartment right here. So they loaded up my suitcase here. I got to look around the
runway for a bit. And although this was a private hangar, it is connected to
the airport. So they actually share the same runway that they use at
Saybu airport. I got to see some planes taking off from super up- close, which was
pretty insane on its own. And now, it was finally time to fly on my private jet.
Once I took a seat, they brought me some snacks, which was nice. On this
flight were two pilots, two flight attendants, the CEO of the jet company,
and the Dokgodok crew. By the way, the CEO of the company sponsored a part of the
charges for this private jet. So a huge shoutout to him. You can rent a private
jet just like this one on UJT AllRide. If you go to their Instagram, you'll see
these real- time posts of discounts, So yeah, if you ever need private jets,
now you know where to look. Back to the video, it's time for takeoff.
The captain came out himself to give us all the announcements. I can see the
cockpit from my seat. Isn't that crazy? I wondered if the takeoff would feel any
different on a small plane, but you know, it felt exactly the same. But if I'm
being honest, the actual flight lowkey felt crazy. I fly all the time, so I
didn't expect much from it, but I feel like being on a private jet makes all
the difference. Even though I have dreamed of flying like this ever since I was a
little kid, I never thought that I'd actually be able to. But now I'm actually
doing it! So yeah, that was a bit trippy to think about. I feel like I've really
made it in life, you know? Weather looked a bit disappointing from the ground,
but the clouds looked amazing from above. I mean, even more so than they usually do.
And now, the highlight of any flight: the in- flight meal. I don't speak English
very well, so the CEO had to be my interpreter. Apparently, the choice was
between chicken, beef, and fish. And so I went with beef. There's no
kitchen, obviously, so they pulled these out of a bag and heated them up for us.
I don't know if it's because we were on a private jet, but personally, I thought it
was pretty delicious. And after that, dessert was served. A piece of cake that's
kinda like castella, along with some fruit. I'm not a big coffee or
tea person, so I skipped tea. And then I noticed this tiny little screen on
the side, which was showing the flight information and such. There was a phone on
board as well, which I personally didn't need. And obviously, I HAD to check
out the restroom. The toilet kinda looks like a chair. And here's the sink.
Pretty cool. This plane is a 6- seater, so when they get 6 passengers, they don't
have flight attendants. It's only when they have five passengers or fewer that
they do. It was about a four- hour flight from Cebu to Singapore, And some time into
the flight, my excitement started to die out a litle. I started getting a
little sleepy, so I took a nap. The seats didn't recline all the way back, but they
were comfortable. I couldn't ask for a better seat for a quick nap. There was
still some time left after I woke up, so I fiddled with my "Today" cards for a
little bit of practice. Playing with cards on a private flight? What is this?
"Now You See Me"? And then it was time for our last snack before landing. And then
of course, the landing. Normal flights make you prepare for landing about half an
hour in advance, but on a private jet, it was like right before the
actual landing. I was also curious about the landing experience, and yes, it was as
smooth as I expected. Yes! We're finally in Singapore, baby! The weather makes the
plane seem even cooler than I remember it to be. As soon as we got off, a bus came
to pick us up right in front of the plane. We landed at an airport dedicated to
private jets, not Changi airport. Apparently, they fix the aircrafts here
as well. And apparently, all of these are private jets. I think this every time I do
one of these videos, but man, are there a lot of rich people in this world.
This place has as many planes parked here as my apartment building does cars. We got
off the car right at the immigration office. Obviously, since no
one else was going through it, there was not a queue in sight. The immigration
process only took about a minute as well. This is a dedicated lounge for those
waiting for their private jets or transfer flights. This place is
proper boujie. I honestly thought this would turn out to be a 20- minute video
at least, but it's been a while since I last filmed a full- length video. I didn't
realize how short it'd be till I started editing. Anyway, they bring the
luggage out to the entrance once we leave the lobby. See all these expensive cars
parked out front? Crazy. The private jet company called us a van as well, so the
ride to the hotel was a breeze. And yeah, that's all for today's video! I've noticed
that a lot of you have been watching my videos without subscribing. So if you
haven't done so already, please go ahead and hit that subscribe. And I'll make sure
to be back with bigger, better, and more entertaining content.
Thank you for watching!
```

### summaries/mqFEv2w8zxo.json

```json
{
  "ok": true,
  "videoId": "mqFEv2w8zxo",
  "metadata": {
    "videoId": "mqFEv2w8zxo",
    "title": "\"세계최고\", \"최신상\" 일등석 탔습니다!, 미슐랭 3스타 기내식 나오는 일등석, 250만원짜리 술도 줌 ㅋㅋ 근데 좌석도 넓음 ㄷㄷ",
    "duration": "50:17",
    "publishDate": "2026-01-02",
    "nativeChapters": []
  },
  "segments": [
    {
      "text": "안녕하세요",
      "startSeconds": 10.18,
      "durationSeconds": 1.388
    },
    {
      "text": "오늘은 최신!",
      "startSeconds": 11.568,
      "durationSeconds": 1.458
    },
    {
      "text": "그리고",
      "startSeconds": 13.026,
      "durationSeconds": 0.532
    },
    {
      "text": "최고의 일등석!",
      "startSeconds": 13.558,
      "durationSeconds": 1.352
    },
    {
      "text": "일본항공 일등석을 탔습니다",
      "startSeconds": 14.91,
      "durationSeconds": 2.298
    },
    {
      "text": "오랜만에 일등석 탑승기에요",
      "startSeconds": 17.208,
      "durationSeconds": 2.61
    },
    {
      "text": "그동안",
      "startSeconds": 19.94,
      "durationSeconds": 0.834
    },
    {
      "text": "되도 않는 손놈 주제에",
      "startSeconds": 20.774,
      "durationSeconds": 1.546
    },
    {
      "text": "일등석을 운 좋게 몇 가지 타보긴 했었는데요",
      "startSeconds": 22.32,
      "durationSeconds": 2.941
    },
    {
      "text": "여지껏 리뷰했었던 일등석들이 전부 다 코로나 이전에 도입됐었던,",
      "startSeconds": 25.261,
      "durationSeconds": 5.679
    },
    {
      "text": "이제는 살짝 구형이 되어버린 일등석이라면",
      "startSeconds": 30.94,
      "durationSeconds": 2.91
    },
    {
      "text": "오늘 타는 일본항공 일등석,",
      "startSeconds": 33.85,
      "durationSeconds": 1.727
    },
    {
      "text": "코로나 이후에 등장한",
      "startSeconds": 35.577,
      "durationSeconds": 1.37
    },
    {
      "text": "최신 일등석 중에 하나입니다",
      "startSeconds": 36.947,
      "durationSeconds": 2.348
    },
    {
      "text": "이 세상에 존재하는 수많은 일등석",
      "startSeconds": 39.78,
      "durationSeconds": 2.75
    },
    {
      "text": "이 일등석의 형태가 크게 두 가지가 있습니다",
      "startSeconds": 42.53,
      "durationSeconds": 3.26
    },
    {
      "text": "ANA나 대한항공 일등석처럼",
      "startSeconds": 45.79,
      "durationSeconds": 2.42
    },
    {
      "text": "내가 앉은 시트가",
      "startSeconds": 48.21,
      "durationSeconds": 1.05
    },
    {
      "text": "바로 침대가 되는 일등석",
      "startSeconds": 49.26,
      "durationSeconds": 2.16
    },
    {
      "text": "그리고 에티하드, 싱가포르",
      "startSeconds": 51.42,
      "durationSeconds": 2.24
    },
    {
      "text": "여기 A380에 탑재된 일등석들처럼",
      "startSeconds": 53.66,
      "durationSeconds": 2.9
    },
    {
      "text": "내가 앉은 자리 외에",
      "startSeconds": 56.56,
      "durationSeconds": 1.37
    },
    {
      "text": "별도의 침대가 만들어지는 일등석",
      "startSeconds": 57.93,
      "durationSeconds": 3.24
    },
    {
      "text": "일본항공 같은 경우는 전자입니다",
      "startSeconds": 61.17,
      "durationSeconds": 2.44
    },
    {
      "text": "내가 앉은 좌석이 침대로 눕혀지는 형태의 시트예요",
      "startSeconds": 63.61,
      "durationSeconds": 4.2
    },
    {
      "text": "근데 공간감은 직전 세대 일등석보다 쾌적하게 빠졌습니다",
      "startSeconds": 67.81,
      "durationSeconds": 4.59
    },
    {
      "text": "거기다가 A350에선 보기 힘든 정통 일등석이에요",
      "startSeconds": 72.4,
      "durationSeconds": 5.01
    },
    {
      "text": "아, 오늘 탑승 기대됩니다",
      "startSeconds": 77.41,
      "durationSeconds": 2.56
    },
    {
      "text": "일본항공의 최신 A350-1000 일등석",
      "startSeconds": 79.97,
      "durationSeconds": 3.29
    },
    {
      "text": "현재 하네다에서 출발하는 뉴욕, 런던, 델러스, 파리, LA 구간을 운영 중인데요",
      "startSeconds": 83.26,
      "durationSeconds": 5.88
    },
    {
      "text": "물론 가끔씩 발생하는 기재 변경의 가능성은 있지만",
      "startSeconds": 89.14,
      "durationSeconds": 3.5
    },
    {
      "text": "그래도 확률상 안전빵인 구간은",
      "startSeconds": 92.64,
      "durationSeconds": 2.47
    },
    {
      "text": "현재 뉴욕과 런던입니다",
      "startSeconds": 95.11,
      "durationSeconds": 2.85
    },
    {
      "text": "그래서 제가 또 기재변경의 신이잖아요",
      "startSeconds": 97.96,
      "durationSeconds": 2.89
    },
    {
      "text": "저는 오늘 하네다에서 뉴욕까지, 안전하게 발권을 했습니다",
      "startSeconds": 100.85,
      "durationSeconds": 4.69
    },
    {
      "text": "근데 이게 인기가 너무 많아서",
      "startSeconds": 105.54,
      "durationSeconds": 1.72
    },
    {
      "text": "되게 힘겹게 발권했어요",
      "startSeconds": 107.26,
      "durationSeconds": 2.65
    },
    {
      "text": "오늘 타는 일등석 티켓",
      "startSeconds": 109.91,
      "durationSeconds": 2.14
    },
    {
      "text": "김포에서부터 시작하고요",
      "startSeconds": 112.05,
      "durationSeconds": 1.76
    },
    {
      "text": "김포 출발 하네다는 비즈니스",
      "startSeconds": 113.81,
      "durationSeconds": 2.36
    },
    {
      "text": "그리고 하네다-뉴욕은 일등석",
      "startSeconds": 116.17,
      "durationSeconds": 2.13
    },
    {
      "text": "이렇게 다구간으로 다구간으로",
      "startSeconds": 118.3,
      "durationSeconds": 1.35
    },
    {
      "text": "캐세이 퍼시픽 마일리지",
      "startSeconds": 119.65,
      "durationSeconds": 1.32
    },
    {
      "text": "13만 500마일에 세금 19만원 정도를 내고 발권을 마쳤습니다",
      "startSeconds": 120.97,
      "durationSeconds": 5.39
    },
    {
      "text": "캐세이는 일본항공과 같은 원월드 소속이라서",
      "startSeconds": 126.36,
      "durationSeconds": 2.98
    },
    {
      "text": "파트너 발권이 가능하고요",
      "startSeconds": 129.34,
      "durationSeconds": 2.18
    },
    {
      "text": "그리고 일본항공 일등석을 출발 360일 전부터 풉니다",
      "startSeconds": 131.52,
      "durationSeconds": 4.51
    },
    {
      "text": "저도 거의 1년 전에 발권을 마쳤어요",
      "startSeconds": 136.03,
      "durationSeconds": 2.91
    },
    {
      "text": "아무튼 저는 김포-하네다, 하네다-뉴욕으로 검색해서 발권을 했지만",
      "startSeconds": 138.94,
      "durationSeconds": 4.58
    },
    {
      "text": "요즘 김포-하네다가 좀 늦게 뜬다는 제보가 있어서",
      "startSeconds": 143.52,
      "durationSeconds": 3.3
    },
    {
      "text": "김포까지 연결을 하려면",
      "startSeconds": 146.82,
      "durationSeconds": 1.71
    },
    {
      "text": "꽤 많은 운이 필요하다는 이야기가 있습니다",
      "startSeconds": 148.53,
      "durationSeconds": 2.7
    },
    {
      "text": "그래서 그냥 안정적으로",
      "startSeconds": 151.23,
      "durationSeconds": 1.45
    },
    {
      "text": "360일 전에 단독 구간",
      "startSeconds": 152.68,
      "durationSeconds": 2.325
    },
    {
      "text": "하네다-뉴욕이나, 하네다-런던을 발권하신다면",
      "startSeconds": 155.005,
      "durationSeconds": 3.055
    },
    {
      "text": "13만 5천마일 정도가 소요가 됩니다",
      "startSeconds": 158.06,
      "durationSeconds": 2.96
    },
    {
      "text": "그리고 손놈,",
      "startSeconds": 161.02,
      "durationSeconds": 1.32
    },
    {
      "text": "오늘은 또 캐세이 마일리지를 가져왔네~?! 하실 텐데요",
      "startSeconds": 162.34,
      "durationSeconds": 3.59
    },
    {
      "text": "현대 아멕스 카드,",
      "startSeconds": 165.93,
      "durationSeconds": 1.34
    },
    {
      "text": "이거 MR포인트랑 캐세이랑 1대1로 전환이 돼요",
      "startSeconds": 167.27,
      "durationSeconds": 3.66
    },
    {
      "text": "그래서 아멕스 카드가 있으시면",
      "startSeconds": 170.93,
      "durationSeconds": 1.64
    },
    {
      "text": "이거로 전환하는 게 최고긴 합니다",
      "startSeconds": 172.57,
      "durationSeconds": 2.41
    },
    {
      "text": "그리고 요즘 특이하게",
      "startSeconds": 174.98,
      "durationSeconds": 1.22
    },
    {
      "text": "트래블월렛에서도 전환이 되는데요",
      "startSeconds": 176.2,
      "durationSeconds": 2.49
    },
    {
      "text": "22대1",
      "startSeconds": 178.69,
      "durationSeconds": 1.297
    },
    {
      "text": "그래서 계산을 좀 해보면",
      "startSeconds": 179.987,
      "durationSeconds": 1.823
    },
    {
      "text": "김포-하네다-뉴욕 구간,, 13만 500마일을 전환하려면",
      "startSeconds": 181.81,
      "durationSeconds": 4.018
    },
    {
      "text": "현금 290만원 정도에 가능하긴 합니다",
      "startSeconds": 185.828,
      "durationSeconds": 3.278
    },
    {
      "text": "아무튼 이 구간 생돈을 내고 일등석을 발권하면",
      "startSeconds": 189.32,
      "durationSeconds": 3.41
    },
    {
      "text": "최저가 850만원 정도거든요",
      "startSeconds": 192.73,
      "durationSeconds": 2.357
    },
    {
      "text": "언뜻 550만원 정도 저렴하네 하시겠지만",
      "startSeconds": 195.087,
      "durationSeconds": 3.59
    },
    {
      "text": "사실 마일리지 22대1",
      "startSeconds": 198.677,
      "durationSeconds": 2.07
    },
    {
      "text": "이거 현금 박치기는...",
      "startSeconds": 200.9,
      "durationSeconds": 1.69
    },
    {
      "text": "조금 생각이 많아지는 부분입니다",
      "startSeconds": 202.59,
      "durationSeconds": 2.31
    },
    {
      "text": "아무튼 MR이 짱이에요",
      "startSeconds": 204.9,
      "durationSeconds": 1.76
    },
    {
      "text": "현대카드 아멕스 이거 빨리 계약 종료되고",
      "startSeconds": 206.66,
      "durationSeconds": 2.64
    },
    {
      "text": "아멕스에서 직접 뚫어줬으면 좋겠습니다",
      "startSeconds": 209.3,
      "durationSeconds": 3.04
    },
    {
      "text": "그럼 오늘 일등석",
      "startSeconds": 212.34,
      "durationSeconds": 1.5
    },
    {
      "text": "이게 얼마나 좋길래",
      "startSeconds": 213.84,
      "durationSeconds": 1.27
    },
    {
      "text": "시작부터 이렇게 호들갑인지",
      "startSeconds": 215.11,
      "durationSeconds": 1.89
    },
    {
      "text": "지금부터 후기 시작하겠습니다",
      "startSeconds": 217,
      "durationSeconds": 2.47
    },
    {
      "text": "여기는 김포공항입니다",
      "startSeconds": 219.47,
      "durationSeconds": 2.14
    },
    {
      "text": "오늘표! 김포에서 하네다 공항으로 가는 첫 비행기를 이용했고요",
      "startSeconds": 221.61,
      "durationSeconds": 4.54
    },
    {
      "text": "하네다에서 약 8시간 반 정도 대기를 하는 일정이었습니다",
      "startSeconds": 226.15,
      "durationSeconds": 3.87
    },
    {
      "text": "그래서 체크인 자체도",
      "startSeconds": 230.02,
      "durationSeconds": 1.31
    },
    {
      "text": "김포에서부터 시작했어요",
      "startSeconds": 231.33,
      "durationSeconds": 2.08
    },
    {
      "text": "이게 미국 가는 표기 때문에",
      "startSeconds": 233.41,
      "durationSeconds": 1.75
    },
    {
      "text": "esta 를 한 번 더 확인하고요",
      "startSeconds": 235.16,
      "durationSeconds": 1.86
    },
    {
      "text": "그 다음에 짐도 일등석 태그까지 싹 다 달아주셨습니다",
      "startSeconds": 237.02,
      "durationSeconds": 4.67
    },
    {
      "text": "이 김포-하네다 비즈니스 구간은",
      "startSeconds": 241.69,
      "durationSeconds": 2.05
    },
    {
      "text": "또 제가 후기를 따로 분리해서, 한 번 말아보도록 하겠습니다",
      "startSeconds": 243.74,
      "durationSeconds": 3.997
    },
    {
      "text": "오늘 메인 구간",
      "startSeconds": 247.737,
      "durationSeconds": 1.329
    },
    {
      "text": "하네다에서 뉴욕편은 오전, 오후 이렇게 하루 두 편",
      "startSeconds": 249.066,
      "durationSeconds": 3.641
    },
    {
      "text": "A350으로만 다니고 있어요",
      "startSeconds": 252.707,
      "durationSeconds": 2.439
    },
    {
      "text": "저는 오후편 자리가 나서",
      "startSeconds": 255.39,
      "durationSeconds": 1.3
    },
    {
      "text": "오후편으로 했는데",
      "startSeconds": 256.69,
      "durationSeconds": 1.35
    },
    {
      "text": "개인적으로 이 프리미엄 클래스는",
      "startSeconds": 258.04,
      "durationSeconds": 2.002
    },
    {
      "text": "오후편보다 오전편을 훨씬 더 선호하는 편이긴 합니다",
      "startSeconds": 260.042,
      "durationSeconds": 4.058
    },
    {
      "text": "정신이 조금 더 말짱할 때, 길게 이용하는 게 좋아요",
      "startSeconds": 264.1,
      "durationSeconds": 3.76
    },
    {
      "text": "빠르게 하네다에 도착했고요",
      "startSeconds": 267.86,
      "durationSeconds": 2.03
    },
    {
      "text": "이 하네다에 도착하면",
      "startSeconds": 269.89,
      "durationSeconds": 1.68
    },
    {
      "text": "두 가지 선택을 하실 수가 있어요",
      "startSeconds": 271.57,
      "durationSeconds": 2.21
    },
    {
      "text": "첫 번째는 입국 심사를 받으시고",
      "startSeconds": 273.78,
      "durationSeconds": 1.96
    },
    {
      "text": "밖으로 아예 나가서",
      "startSeconds": 275.74,
      "durationSeconds": 1.54
    },
    {
      "text": "일등석 전용 체크인 체험하기",
      "startSeconds": 277.28,
      "durationSeconds": 2.48
    },
    {
      "text": "두 번째는, 에라이~ 그런 거 모르겠고 좀 쉴래!",
      "startSeconds": 279.76,
      "durationSeconds": 3.27
    },
    {
      "text": "막바로 환승하기",
      "startSeconds": 283.03,
      "durationSeconds": 1.99
    },
    {
      "text": "평소에 손놈이었으면 밖으로 나갔겠지만",
      "startSeconds": 285.02,
      "durationSeconds": 3.03
    },
    {
      "text": "제가 새벽부터 나오느라 피곤한 손놈이라서 환승을 택했습니다",
      "startSeconds": 288.05,
      "durationSeconds": 4.81
    },
    {
      "text": "별도의 터미널 이동은 따로 없고요",
      "startSeconds": 292.86,
      "durationSeconds": 2.08
    },
    {
      "text": "여기 3터미널에서 환승 보안검사 한 번만 더 받으시면 끝나요",
      "startSeconds": 294.94,
      "durationSeconds": 5.09
    },
    {
      "text": "이게 오늘 일등석 보딩패스입니다",
      "startSeconds": 300.03,
      "durationSeconds": 2.32
    },
    {
      "text": "퍼스트 라운지를 갈 수가 있네요",
      "startSeconds": 302.35,
      "durationSeconds": 2.65
    },
    {
      "text": "자 그럼 빠르게 보안검사를 마치고",
      "startSeconds": 305,
      "durationSeconds": 2.41
    },
    {
      "text": "에어사이드, 면세구역으로 들어왔습니다",
      "startSeconds": 307.41,
      "durationSeconds": 3.54
    },
    {
      "text": "오늘은 일등석 티켓이 있으니까",
      "startSeconds": 310.95,
      "durationSeconds": 2.2
    },
    {
      "text": "라운지 투어",
      "startSeconds": 313.15,
      "durationSeconds": 1.12
    },
    {
      "text": "이거 완전히 무적입니다",
      "startSeconds": 314.27,
      "durationSeconds": 1.91
    },
    {
      "text": "원월드 라운지 아무데나 갈 수가 있어요",
      "startSeconds": 316.18,
      "durationSeconds": 3.56
    },
    {
      "text": "일본항공의 사쿠라 라운지는 일등석을 갈 거니까",
      "startSeconds": 319.74,
      "durationSeconds": 3.24
    },
    {
      "text": "캐세이 라운지",
      "startSeconds": 322.98,
      "durationSeconds": 1.21
    },
    {
      "text": "여기 6층에 있는 데로 한번 가볼게요",
      "startSeconds": 324.19,
      "durationSeconds": 2.48
    },
    {
      "text": "여기 운영시간이 오후 5시까지입니다",
      "startSeconds": 326.67,
      "durationSeconds": 2.95
    },
    {
      "text": "사실 이 라운지에 들어오는 이유는",
      "startSeconds": 329.62,
      "durationSeconds": 2.23
    },
    {
      "text": "바로 이 탄탄맨을 먹기 위해서 들어온 거예요",
      "startSeconds": 331.85,
      "durationSeconds": 3.18
    },
    {
      "text": "캐세이가 대단한 게",
      "startSeconds": 335.03,
      "durationSeconds": 1.4
    },
    {
      "text": "어느 나라를 가던",
      "startSeconds": 336.43,
      "durationSeconds": 1.09
    },
    {
      "text": "이 캐세이 라운지에서는",
      "startSeconds": 337.52,
      "durationSeconds": 1.59
    },
    {
      "text": "동일한 퀄리티의 누들을 먹을 수가 있습니다",
      "startSeconds": 339.11,
      "durationSeconds": 2.94
    },
    {
      "text": "이거 완전히 홍콩 캐세이 라운지의 탄탄면하고",
      "startSeconds": 342.05,
      "durationSeconds": 3.32
    },
    {
      "text": "거의 동일한 맛입니다",
      "startSeconds": 345.37,
      "durationSeconds": 2.4
    },
    {
      "text": "거기에 더해서 이 로컬 지역의 디저트까지",
      "startSeconds": 347.77,
      "durationSeconds": 2.898
    },
    {
      "text": "완벽하네요",
      "startSeconds": 350.668,
      "durationSeconds": 1.297
    },
    {
      "text": "하겐다즈가 있어서 훨씬 더 좋았습니다",
      "startSeconds": 352.087,
      "durationSeconds": 3.59
    },
    {
      "text": "다음으로 간 곳은",
      "startSeconds": 355.677,
      "durationSeconds": 1.293
    },
    {
      "text": "오늘 메인 라운지가 되는",
      "startSeconds": 356.97,
      "durationSeconds": 1.68
    },
    {
      "text": "일본항공 일등석 라운지입니다",
      "startSeconds": 358.65,
      "durationSeconds": 2.78
    },
    {
      "text": "일등석을 타셔도 이용 가능하고",
      "startSeconds": 361.43,
      "durationSeconds": 2.14
    },
    {
      "text": "그 다음에 원월드 에메랄드 홀더 분들도",
      "startSeconds": 363.57,
      "durationSeconds": 2.27
    },
    {
      "text": "원월드 항공사를 타시면 이용이 가능해요",
      "startSeconds": 365.84,
      "durationSeconds": 3.26
    },
    {
      "text": "개인적으로는 세계 3대 항공 동맹체 중에",
      "startSeconds": 369.1,
      "durationSeconds": 2.96
    },
    {
      "text": "원월드가 가장 고급스러움을 추구하는 곳인 것 같습니다",
      "startSeconds": 372.06,
      "durationSeconds": 3.65
    },
    {
      "text": "호텔 체인으로 치면",
      "startSeconds": 375.71,
      "durationSeconds": 1.46
    },
    {
      "text": "하얏트 정도 될 것 같아요",
      "startSeconds": 377.17,
      "durationSeconds": 2.25
    },
    {
      "text": "여기가 메인 입구고요",
      "startSeconds": 379.42,
      "durationSeconds": 1.69
    },
    {
      "text": "아마 제가 유튜브 개설 초반에",
      "startSeconds": 381.11,
      "durationSeconds": 2.05
    },
    {
      "text": "여기 라운지만",
      "startSeconds": 383.16,
      "durationSeconds": 0.8
    },
    {
      "text": "단독으로 리뷰한 적이 있었는데요",
      "startSeconds": 383.96,
      "durationSeconds": 2.25
    },
    {
      "text": "JAL's SALON이라는 칵테일 바가 유명하고요",
      "startSeconds": 386.21,
      "durationSeconds": 2.97
    },
    {
      "text": "그 다음에 쓰루테이라는 스시바도 따로 있습니다",
      "startSeconds": 389.18,
      "durationSeconds": 3.53
    },
    {
      "text": "오늘은 메인 다이닝 공간만 좀 살펴볼 거예요",
      "startSeconds": 392.71,
      "durationSeconds": 3
    },
    {
      "text": "제가 11시쯤에 들어왔는데",
      "startSeconds": 395.71,
      "durationSeconds": 1.95
    },
    {
      "text": "좌석은 널널한 편입니다",
      "startSeconds": 397.66,
      "durationSeconds": 2.44
    },
    {
      "text": "가장 먼저 살펴볼 부분",
      "startSeconds": 400.1,
      "durationSeconds": 1.86
    },
    {
      "text": "바로 스시를 말아주는 스시바예요",
      "startSeconds": 401.96,
      "durationSeconds": 2.7
    },
    {
      "text": "여기서 주문을 해서",
      "startSeconds": 404.66,
      "durationSeconds": 0.99
    },
    {
      "text": "바로 주는 형태는 아니고요",
      "startSeconds": 405.65,
      "durationSeconds": 1.77
    },
    {
      "text": "따로 핸드폰으로 주문을 넣으면",
      "startSeconds": 407.42,
      "durationSeconds": 2.02
    },
    {
      "text": "바로 만들어서 배달이 됩니다",
      "startSeconds": 409.44,
      "durationSeconds": 2.47
    },
    {
      "text": "아무 자리에나 앉으시면 QR코드가 있어요",
      "startSeconds": 411.91,
      "durationSeconds": 2.86
    },
    {
      "text": "이걸 스캔해서 별도의 잘라운지 앱을 통해서",
      "startSeconds": 414.77,
      "durationSeconds": 2.95
    },
    {
      "text": "이 스시의 종류와 개수를 정하면 됩니다",
      "startSeconds": 417.72,
      "durationSeconds": 2.86
    },
    {
      "text": "제가 여기 처음 왔을 때는 세트로만 여러 개 시켰는데",
      "startSeconds": 420.58,
      "durationSeconds": 3.45
    },
    {
      "text": "슬슬 옆에 돌아가는 상황을 보니까",
      "startSeconds": 424.03,
      "durationSeconds": 2.33
    },
    {
      "text": "단품으로 여러 개 찍어도 돼서",
      "startSeconds": 426.36,
      "durationSeconds": 1.86
    },
    {
      "text": "요렇게 참치로만 도배를 해서 주문했어요",
      "startSeconds": 428.22,
      "durationSeconds": 3.08
    },
    {
      "text": "제 생각은 사실 배부를 거면 먹고 싶은 거로만 맛있게 배부르자",
      "startSeconds": 431.3,
      "durationSeconds": 2.72
    },
    {
      "text": "이겁니다",
      "startSeconds": 434.02,
      "durationSeconds": 2.893
    },
    {
      "text": "그리고 카레랑 반합에 담긴 반찬들로",
      "startSeconds": 437.34,
      "durationSeconds": 2.8
    },
    {
      "text": "오늘도 증량을 시작했습니다",
      "startSeconds": 440.14,
      "durationSeconds": 2.52
    },
    {
      "text": "사실 이것들은 맛이 없는 건 아닌데",
      "startSeconds": 442.66,
      "durationSeconds": 2.82
    },
    {
      "text": "그냥 초밥을 먹는 게 좋을 것 같아요",
      "startSeconds": 445.48,
      "durationSeconds": 3.38
    },
    {
      "text": "제가 주문한 건 말고도",
      "startSeconds": 448.86,
      "durationSeconds": 1.36
    },
    {
      "text": "라멘이나 햄버거, 파스타도 있으니까 오셔가지고",
      "startSeconds": 450.22,
      "durationSeconds": 4.04
    },
    {
      "text": "푸드파이터 하셔도 만족하실 그런 공간입니다",
      "startSeconds": 454.26,
      "durationSeconds": 4.4
    },
    {
      "text": "이제 술 보러 갈게요",
      "startSeconds": 458.66,
      "durationSeconds": 1.72
    },
    {
      "text": "과연 일등석 라운지의 술은",
      "startSeconds": 460.38,
      "durationSeconds": 2.18
    },
    {
      "text": "또 어떤 퀄리티를 보여줄지",
      "startSeconds": 462.56,
      "durationSeconds": 2.37
    },
    {
      "text": "사실 제가 술을 잘 못 마셔서",
      "startSeconds": 464.93,
      "durationSeconds": 1.7
    },
    {
      "text": "그냥 리스트만 살짝 보여드리겠습니다",
      "startSeconds": 466.63,
      "durationSeconds": 2.93
    },
    {
      "text": "이렇게 기본적인 술차림이 있고요",
      "startSeconds": 469.56,
      "durationSeconds": 2.18
    },
    {
      "text": "종류가 꽤 됩니다",
      "startSeconds": 471.74,
      "durationSeconds": 1.76
    },
    {
      "text": "사실 일본도 술에 진심인 민족이라 다양하네요",
      "startSeconds": 473.5,
      "durationSeconds": 3.69
    },
    {
      "text": "그리고 샴페인",
      "startSeconds": 477.19,
      "durationSeconds": 1.18
    },
    {
      "text": "드디어 아는 게 나왔습니다",
      "startSeconds": 478.37,
      "durationSeconds": 2.1
    },
    {
      "text": "바롱드 로칠드 콩코르디아 브뤼",
      "startSeconds": 480.47,
      "durationSeconds": 2.57
    },
    {
      "text": "이거 이제 우리나라 소피텔에서",
      "startSeconds": 483.04,
      "durationSeconds": 1.91
    },
    {
      "text": "해피아워 때 주던 건데",
      "startSeconds": 484.95,
      "durationSeconds": 1.29
    },
    {
      "text": "여기도 있네요",
      "startSeconds": 486.24,
      "durationSeconds": 1.28
    },
    {
      "text": "옆에 이렇게 냉장고에 쌓여 있으니까",
      "startSeconds": 487.52,
      "durationSeconds": 2.17
    },
    {
      "text": "몇 병 까셔도 될 것 같아요",
      "startSeconds": 489.69,
      "durationSeconds": 2.47
    },
    {
      "text": "오늘 이 라운지엔 레드라운지라고",
      "startSeconds": 492.16,
      "durationSeconds": 2.24
    },
    {
      "text": "약간 비밀스러운 공간이 있어요",
      "startSeconds": 494.4,
      "durationSeconds": 2.17
    },
    {
      "text": "내부가 서재처럼 꾸며져 있는데요",
      "startSeconds": 496.57,
      "durationSeconds": 2.12
    },
    {
      "text": "조용해서 쉬기 좋은 공간입니다",
      "startSeconds": 498.69,
      "durationSeconds": 2.98
    },
    {
      "text": "그리고 여기 슈샤인 서비스도 제공을 하니까",
      "startSeconds": 501.67,
      "durationSeconds": 2.17
    },
    {
      "text": "구두 신고 오셨으면",
      "startSeconds": 503.84,
      "durationSeconds": 1.41
    },
    {
      "text": "이 구두닦이 서비스도 받아보셔도 될 것 같네요",
      "startSeconds": 505.25,
      "durationSeconds": 3.52
    },
    {
      "text": "이쪽에도 술이 있습니다",
      "startSeconds": 508.77,
      "durationSeconds": 2.41
    },
    {
      "text": "칠링되어 있는 사케,",
      "startSeconds": 511.18,
      "durationSeconds": 1.59
    },
    {
      "text": "그 다음에 저건 샴페인처럼 보이는데요",
      "startSeconds": 512.77,
      "durationSeconds": 2.62
    },
    {
      "text": "이건 '조셉페리에'라는 샴페인이고요",
      "startSeconds": 515.39,
      "durationSeconds": 2.66
    },
    {
      "text": "200년이 넘는 역사를 자랑하는",
      "startSeconds": 518.05,
      "durationSeconds": 1.68
    },
    {
      "text": "프랑스 샴페인이라고 설명이 적혀 있습니다",
      "startSeconds": 519.73,
      "durationSeconds": 3.21
    },
    {
      "text": "그리고 잔은 전부 리델 와인 잔이에요",
      "startSeconds": 522.94,
      "durationSeconds": 3.49
    },
    {
      "text": "라운지에 술이 이렇게 많은데",
      "startSeconds": 526.43,
      "durationSeconds": 1.95
    },
    {
      "text": "술을 또 못 먹잖아요",
      "startSeconds": 528.38,
      "durationSeconds": 1.65
    },
    {
      "text": "그래갖고 저는 일본항공 한정음료",
      "startSeconds": 530.03,
      "durationSeconds": 2.67
    },
    {
      "text": "'스카이 타임'을 마셨습니다",
      "startSeconds": 532.7,
      "durationSeconds": 3.25
    },
    {
      "text": "술 옆으로 이렇게 간단한 핑거푸드들도 있으니까",
      "startSeconds": 535.95,
      "durationSeconds": 2.95
    },
    {
      "text": "심심하지 않게 가져다 드셔도 될 것 같아요",
      "startSeconds": 538.9,
      "durationSeconds": 4.27
    },
    {
      "text": "저는 그럼 잠시 흡연실에서 시간을 가져보고요",
      "startSeconds": 543.17,
      "durationSeconds": 3.7
    },
    {
      "text": "일본항공 사쿠라 라운지는 전부 다 흡연실이 기본 장착입니다",
      "startSeconds": 546.87,
      "durationSeconds": 5.35
    },
    {
      "text": "이번엔 샤워하러 가볼게요",
      "startSeconds": 552.22,
      "durationSeconds": 2.11
    },
    {
      "text": "제가 일부러 샤워를 안 하고 나왔어요",
      "startSeconds": 554.33,
      "durationSeconds": 3.25
    },
    {
      "text": "보딩패스를 리셉션에 맡기고 키를 받아와야 돼요",
      "startSeconds": 557.58,
      "durationSeconds": 3.51
    },
    {
      "text": "후지산 그림에 샤워 리셉션이 있긴 한데",
      "startSeconds": 561.09,
      "durationSeconds": 2.56
    },
    {
      "text": "대문에서 출입을 총괄하고 있었습니다",
      "startSeconds": 563.65,
      "durationSeconds": 3.29
    },
    {
      "text": "샤워실 내부로 들어가면",
      "startSeconds": 566.94,
      "durationSeconds": 2.07
    },
    {
      "text": "이게 뭔가 일등석 샤워실 같지는 않은",
      "startSeconds": 569.01,
      "durationSeconds": 2.6
    },
    {
      "text": "좁은 공간이 나오고요",
      "startSeconds": 571.61,
      "durationSeconds": 1.79
    },
    {
      "text": "보통 샤워실에 화장실도 같이 딸려있는 경우가 일반적인데",
      "startSeconds": 573.4,
      "durationSeconds": 3.64
    },
    {
      "text": "여긴 없습니다",
      "startSeconds": 577.04,
      "durationSeconds": 1.38
    },
    {
      "text": "그리고 샴푸들은 전부 일본의 코세의 제품들로 세팅이 되어있네요",
      "startSeconds": 578.42,
      "durationSeconds": 4.63
    },
    {
      "text": "전반적으로 샤워실 같은 경우는",
      "startSeconds": 583.05,
      "durationSeconds": 2.33
    },
    {
      "text": "다소 일등석 라운지라고 하기엔",
      "startSeconds": 585.38,
      "durationSeconds": 2.44
    },
    {
      "text": "아쉬운 공간이었던 것 같습니다",
      "startSeconds": 587.82,
      "durationSeconds": 2.66
    },
    {
      "text": "저는 시간이 아주 많이 남아서",
      "startSeconds": 590.48,
      "durationSeconds": 1.77
    },
    {
      "text": "이 라운지 한 곳을 더 들렸어요",
      "startSeconds": 592.25,
      "durationSeconds": 2.41
    },
    {
      "text": "현대카드나 삼성카드에서 나오는",
      "startSeconds": 594.66,
      "durationSeconds": 1.86
    },
    {
      "text": "이 아멕스 플래티넘 카드를 갖고 있으면",
      "startSeconds": 596.52,
      "durationSeconds": 2.48
    },
    {
      "text": "하네다에 아멕스 센츄리온 라운지를 갈 수가 있습니다",
      "startSeconds": 599,
      "durationSeconds": 3.2
    },
    {
      "text": "이게 라운지 분량이 엄청 길어지기 때문에",
      "startSeconds": 602.2,
      "durationSeconds": 2.34
    },
    {
      "text": "여긴 짧게 훑고 가볼게요",
      "startSeconds": 604.54,
      "durationSeconds": 2.06
    },
    {
      "text": "내부는 이게 소문이 좀 났는지",
      "startSeconds": 606.6,
      "durationSeconds": 2.55
    },
    {
      "text": "많이 복잡하고요",
      "startSeconds": 609.15,
      "durationSeconds": 1.47
    },
    {
      "text": "바가 하나가 있는데",
      "startSeconds": 610.62,
      "durationSeconds": 1.29
    },
    {
      "text": "여긴 술이 엄청 많습니다",
      "startSeconds": 611.91,
      "durationSeconds": 1.99
    },
    {
      "text": "그리고 특별할 거 없어 보이는 핫푸드 두 개",
      "startSeconds": 613.9,
      "durationSeconds": 2.907
    },
    {
      "text": "옆으로는 샐러드들도 있고요",
      "startSeconds": 616.807,
      "durationSeconds": 2.7
    },
    {
      "text": "사실 이 라운지가 특별한 건 라이브 스테이션입니다",
      "startSeconds": 619.69,
      "durationSeconds": 3.93
    },
    {
      "text": "오자키 비프라는 걸로 만든 햄버거랑",
      "startSeconds": 623.62,
      "durationSeconds": 2.28
    },
    {
      "text": "라멘을 만들어줘요",
      "startSeconds": 625.9,
      "durationSeconds": 1.98
    },
    {
      "text": "단 이건 4시까지만 만들어줍니다",
      "startSeconds": 627.88,
      "durationSeconds": 3.81
    },
    {
      "text": "그래서 라멘 한 그릇하고",
      "startSeconds": 631.69,
      "durationSeconds": 1.9
    },
    {
      "text": "버거를 빠르게 받아 챙기고요",
      "startSeconds": 633.59,
      "durationSeconds": 2.65
    },
    {
      "text": "이 라운지의 백미는 4시부터입니다",
      "startSeconds": 636.24,
      "durationSeconds": 2.42
    },
    {
      "text": "이 4시부터 여기가 스시바로 바뀌어요",
      "startSeconds": 638.66,
      "durationSeconds": 3.46
    },
    {
      "text": "바로 있는 자리에서",
      "startSeconds": 642.12,
      "durationSeconds": 1.3
    },
    {
      "text": "스시 세 종류를 말아주십니다",
      "startSeconds": 643.42,
      "durationSeconds": 2.85
    },
    {
      "text": "스시 이거 맛있고요",
      "startSeconds": 646.27,
      "durationSeconds": 2.32
    },
    {
      "text": "그리고 라멘보단 햄버거가 더 꿀맛이었습니다",
      "startSeconds": 648.59,
      "durationSeconds": 2.58
    },
    {
      "text": "자 와 여기는 다시 한번 가고 싶네요",
      "startSeconds": 651.17,
      "durationSeconds": 3.68
    },
    {
      "text": "조만간 후기 만들러 한 번 더 가보겠습니다",
      "startSeconds": 654.85,
      "durationSeconds": 4.04
    },
    {
      "text": "자 이제 라운지를 나와서",
      "startSeconds": 658.89,
      "durationSeconds": 1.95
    },
    {
      "text": "탑승 게이트 앞으로 왔습니다",
      "startSeconds": 660.84,
      "durationSeconds": 2.31
    },
    {
      "text": "아직 화면에 목적지는 떠 있지 않네요",
      "startSeconds": 663.15,
      "durationSeconds": 2.71
    },
    {
      "text": "자 그러면 항공기나 구경해 보러 가볼게요",
      "startSeconds": 665.86,
      "durationSeconds": 3.63
    },
    {
      "text": "창밖으로 오늘 타고 갈",
      "startSeconds": 669.49,
      "durationSeconds": 1.74
    },
    {
      "text": "일본항공의 A350-1000 항공기가 보입니다",
      "startSeconds": 671.23,
      "durationSeconds": 3.65
    },
    {
      "text": "일단 제 유튜브에서",
      "startSeconds": 674.88,
      "durationSeconds": 1.5
    },
    {
      "text": "A350-1000은 처음이에요",
      "startSeconds": 676.38,
      "durationSeconds": 2.34
    },
    {
      "text": "제가 유튜브 하기 전에 두어 번 탄 거 같은데",
      "startSeconds": 678.72,
      "durationSeconds": 2.72
    },
    {
      "text": "유튜브를 하고 나서는",
      "startSeconds": 681.44,
      "durationSeconds": 1.24
    },
    {
      "text": "희한하게 잘 걸리지가 않았던 항공기입니다",
      "startSeconds": 682.68,
      "durationSeconds": 3.15
    },
    {
      "text": "이 녀석은 2025년 7월에 인도된",
      "startSeconds": 685.83,
      "durationSeconds": 2.22
    },
    {
      "text": "아주 따끈따끈한 항공기고요",
      "startSeconds": 688.05,
      "durationSeconds": 2.05
    },
    {
      "text": "거의 새 거예요",
      "startSeconds": 690.1,
      "durationSeconds": 1.52
    },
    {
      "text": "일본항공은 2025년 12월 기준",
      "startSeconds": 691.62,
      "durationSeconds": 3.024
    },
    {
      "text": "A350-1000을 총 10대 보유하고 있습니다",
      "startSeconds": 694.644,
      "durationSeconds": 3.253
    },
    {
      "text": "이 A350-1000 같은 경우는",
      "startSeconds": 698.08,
      "durationSeconds": 2.02
    },
    {
      "text": "2023년 겨울에 첫 인도가 돼서",
      "startSeconds": 700.1,
      "durationSeconds": 2.65
    },
    {
      "text": "기존의 보잉 777을 대체하고 싶어하는",
      "startSeconds": 702.75,
      "durationSeconds": 2.931
    },
    {
      "text": "아, 근데 쉽지 않을 것 같기도 해요",
      "startSeconds": 705.681,
      "durationSeconds": 2.066
    },
    {
      "text": "아무튼 새 항공기입니다",
      "startSeconds": 707.93,
      "durationSeconds": 1.86
    },
    {
      "text": "좌석이며 뭐며",
      "startSeconds": 709.79,
      "durationSeconds": 0.96
    },
    {
      "text": "다 새 거예요",
      "startSeconds": 710.75,
      "durationSeconds": 2.15
    },
    {
      "text": "그동안 많이 보셨던 A350-900과의 차이점은",
      "startSeconds": 712.9,
      "durationSeconds": 3.41
    },
    {
      "text": "이게 또 1000이니까",
      "startSeconds": 716.31,
      "durationSeconds": 1.41
    },
    {
      "text": "아무래도 동체가 조금 더 길고요",
      "startSeconds": 717.72,
      "durationSeconds": 2.38
    },
    {
      "text": "그래서 승객도 더 많이 태울 수가 있어요",
      "startSeconds": 720.1,
      "durationSeconds": 2.97
    },
    {
      "text": "항속거리도 조금 더 깁니다",
      "startSeconds": 723.07,
      "durationSeconds": 2.32
    },
    {
      "text": "우리나라 국적사에서는 아직 볼 수가 없어요",
      "startSeconds": 725.39,
      "durationSeconds": 3.27
    },
    {
      "text": "아 근데 물론 기종수집에 취미가 있는 대한항공도",
      "startSeconds": 728.66,
      "durationSeconds": 3.33
    },
    {
      "text": "이걸 도입하는데요",
      "startSeconds": 731.99,
      "durationSeconds": 1.48
    },
    {
      "text": "한 5년 안으로는 볼 수가 있겠죠?",
      "startSeconds": 733.47,
      "durationSeconds": 2.637
    },
    {
      "text": "저는 개인적으로 A350의 이 윙을 좋아하는데",
      "startSeconds": 736.107,
      "durationSeconds": 3.26
    },
    {
      "text": "정말 일본스럽게 그라데이션 된 윙렛",
      "startSeconds": 739.55,
      "durationSeconds": 2.84
    },
    {
      "text": "요거 이쁘긴 합니다",
      "startSeconds": 742.39,
      "durationSeconds": 2.65
    },
    {
      "text": "자 그러면 이제 줄을 서보겠습니다",
      "startSeconds": 745.04,
      "durationSeconds": 2.69
    },
    {
      "text": "오랜만에 보딩그룹 1번이네요",
      "startSeconds": 747.73,
      "durationSeconds": 2.35
    },
    {
      "text": "살짝 어물쩡거렸더니 1등은 놓쳤습니다",
      "startSeconds": 750.08,
      "durationSeconds": 3.5
    },
    {
      "text": "보딩그룹 1번은 일등석 이외에도",
      "startSeconds": 753.58,
      "durationSeconds": 2.89
    },
    {
      "text": "원월드 에메랄드 등급도",
      "startSeconds": 756.47,
      "durationSeconds": 1.32
    },
    {
      "text": "그룹 1 이라서",
      "startSeconds": 757.79,
      "durationSeconds": 1.34
    },
    {
      "text": "오늘 보딩그룹 1이 꽤 많았어요",
      "startSeconds": 759.13,
      "durationSeconds": 2.39
    },
    {
      "text": "원월드의 나라 일본입니다",
      "startSeconds": 761.52,
      "durationSeconds": 3.28
    },
    {
      "text": "이제 보딩패스 확인하고, 드디어 탑승하러 갑니다",
      "startSeconds": 764.8,
      "durationSeconds": 3.898
    },
    {
      "text": "오늘 저녁 18시 30분에 출발하는 JL04편",
      "startSeconds": 768.698,
      "durationSeconds": 4.68
    },
    {
      "text": "예정된 뉴욕 도착시간은 같은 날 오후 5시 25분이에요",
      "startSeconds": 773.5,
      "durationSeconds": 4.88
    },
    {
      "text": "저는 11시간 50분 정도 걸렸고요",
      "startSeconds": 778.38,
      "durationSeconds": 2.65
    },
    {
      "text": "이 구간은 11시간 반에서 12시간 정도 걸리는 구간입니다",
      "startSeconds": 781.03,
      "durationSeconds": 4.38
    },
    {
      "text": "사실 11시간 12시간이면",
      "startSeconds": 785.41,
      "durationSeconds": 2.37
    },
    {
      "text": "일등석을 풀로 즐기기엔",
      "startSeconds": 787.78,
      "durationSeconds": 2.37
    },
    {
      "text": "뭔가 조금 아쉬운 비행시간이라서",
      "startSeconds": 790.15,
      "durationSeconds": 2.84
    },
    {
      "text": "사실 뉴욕보다는 런던을 득템하시는 게",
      "startSeconds": 792.99,
      "durationSeconds": 3.04
    },
    {
      "text": "비행시간이 조금 더 길어서 좋긴 합니다",
      "startSeconds": 796.03,
      "durationSeconds": 2.68
    },
    {
      "text": "런던까지는 14시간 정도 걸려요",
      "startSeconds": 798.71,
      "durationSeconds": 2.72
    },
    {
      "text": "물론 러시아 전쟁이 끝나면, 조금 더 단축되긴 하겠네요",
      "startSeconds": 801.43,
      "durationSeconds": 4.526
    },
    {
      "text": "반대로 뉴욕 하네다, 복편은 14시간 정도 걸리긴 하는데",
      "startSeconds": 806.2,
      "durationSeconds": 4.48
    },
    {
      "text": "아무래도 라운지도 그렇고",
      "startSeconds": 810.68,
      "durationSeconds": 2.02
    },
    {
      "text": "기내식을 미국에서 준비하는 거라서 살짝 아쉽긴 합니다",
      "startSeconds": 812.7,
      "durationSeconds": 4.37
    },
    {
      "text": "자 그러면 탑승하기 전에",
      "startSeconds": 817.07,
      "durationSeconds": 1.71
    },
    {
      "text": "이 동체 측면 샷을 한 번 더 담아보고요",
      "startSeconds": 818.78,
      "durationSeconds": 2.6
    },
    {
      "text": "기내로 진입해 보겠습니다",
      "startSeconds": 821.38,
      "durationSeconds": 2.33
    },
    {
      "text": "일등석 티켓을 먼저 확인을 하고요",
      "startSeconds": 823.71,
      "durationSeconds": 2.64
    },
    {
      "text": "승무원이 제 보딩 패스를 가지고",
      "startSeconds": 826.35,
      "durationSeconds": 1.92
    },
    {
      "text": "자리까지 안내를 해줘요",
      "startSeconds": 828.27,
      "durationSeconds": 2.13
    },
    {
      "text": "지금 보이는 구역은 비즈니스석입니다",
      "startSeconds": 830.4,
      "durationSeconds": 2.68
    },
    {
      "text": "요것도 되게 좋은 좌석이라고 하는데",
      "startSeconds": 833.08,
      "durationSeconds": 2.07
    },
    {
      "text": "다음에 기회가 된다면 또 타보겠습니다",
      "startSeconds": 835.15,
      "durationSeconds": 3.26
    },
    {
      "text": "그리고 마침내 제 자리로 들어갑니다",
      "startSeconds": 838.41,
      "durationSeconds": 3.45
    },
    {
      "text": "솔직히 싱가포르 항공의 뉴 스위트나",
      "startSeconds": 841.86,
      "durationSeconds": 3.31
    },
    {
      "text": "에티하드의 아파트먼트 같은 이 넘사벽 등급을 제외를 하면",
      "startSeconds": 845.17,
      "durationSeconds": 4.08
    },
    {
      "text": "제가 그동안 타봤던 일등석 중에는",
      "startSeconds": 849.25,
      "durationSeconds": 2.33
    },
    {
      "text": "가장 공간감이 뛰어납니다",
      "startSeconds": 851.58,
      "durationSeconds": 2.78
    },
    {
      "text": "요즘 이걸 보고",
      "startSeconds": 854.36,
      "durationSeconds": 1.29
    },
    {
      "text": "진정한 하늘 위의 호텔이라고 부르긴 하던데",
      "startSeconds": 855.65,
      "durationSeconds": 3.06
    },
    {
      "text": "직접 타보니까",
      "startSeconds": 858.71,
      "durationSeconds": 0.88
    },
    {
      "text": "그 말이 얼추 이해가 됩니다",
      "startSeconds": 859.59,
      "durationSeconds": 2.53
    },
    {
      "text": "앞서 이야기했던 코로나 이전의 일등석들은",
      "startSeconds": 862.12,
      "durationSeconds": 3.05
    },
    {
      "text": "일등석임에도 불구하고",
      "startSeconds": 865.17,
      "durationSeconds": 1.85
    },
    {
      "text": "1-2-1",
      "startSeconds": 867.02,
      "durationSeconds": 1.26
    },
    {
      "text": "한 줄에 4자리가 들어가는데요",
      "startSeconds": 868.28,
      "durationSeconds": 2.18
    },
    {
      "text": "일본항공은 1-1-1 두 줄,",
      "startSeconds": 870.46,
      "durationSeconds": 2.7
    },
    {
      "text": "단 6자리만 깔아놔서",
      "startSeconds": 873.16,
      "durationSeconds": 1.83
    },
    {
      "text": "좌석당 점유공간이 좀 넓습니다",
      "startSeconds": 874.99,
      "durationSeconds": 3.09
    },
    {
      "text": "확실히 요즘은 또 1-2-1보다는",
      "startSeconds": 878.08,
      "durationSeconds": 2.318
    },
    {
      "text": "1-1-1 이 선호되는 추세예요",
      "startSeconds": 880.398,
      "durationSeconds": 2.59
    },
    {
      "text": "이 좌석의 전반적인 인테리어 테마는 모던 재패니즈 스타일이라고 합니다",
      "startSeconds": 883.72,
      "durationSeconds": 5.28
    },
    {
      "text": "보시는 것처럼 전반적으로 짙은 버건디랑 블랙,",
      "startSeconds": 889,
      "durationSeconds": 3.35
    },
    {
      "text": "그리고 화이트 톤을 적절히 섞어서",
      "startSeconds": 892.35,
      "durationSeconds": 2.21
    },
    {
      "text": "일본 특유의 정갈함이 묻어나는 분위기고요",
      "startSeconds": 894.56,
      "durationSeconds": 3.22
    },
    {
      "text": "사실 색감만 놓고 보면",
      "startSeconds": 897.78,
      "durationSeconds": 1.84
    },
    {
      "text": "언뜻 카타르 항공의 그 버건디가 떠오르기도 하네요",
      "startSeconds": 899.62,
      "durationSeconds": 3.58
    },
    {
      "text": "아무튼 뭔가 묵직한 고급스러움이 느껴집니다",
      "startSeconds": 903.2,
      "durationSeconds": 4.13
    },
    {
      "text": "그리고 문이 달려 있어요",
      "startSeconds": 907.33,
      "durationSeconds": 1.64
    },
    {
      "text": "이건 이따가 닫아보도록 하구요",
      "startSeconds": 908.97,
      "durationSeconds": 2.34
    },
    {
      "text": "모니터는 무려 43인치가 깔려 있습니다",
      "startSeconds": 911.31,
      "durationSeconds": 3.28
    },
    {
      "text": "ANA 스위트와 같은 동급 최대 크기 모니터",
      "startSeconds": 914.59,
      "durationSeconds": 3.8
    },
    {
      "text": "사실 이 ANA 일등석, 모니터 옆에 있는 여유 공간하고",
      "startSeconds": 918.39,
      "durationSeconds": 4.07
    },
    {
      "text": "요거를 또 같이 비교를 해보면",
      "startSeconds": 922.46,
      "durationSeconds": 2.04
    },
    {
      "text": "공간이 확 차이가 나요",
      "startSeconds": 924.5,
      "durationSeconds": 2.36
    },
    {
      "text": "그 다음에 일본항공 777-300ER에 달린 구형 일등석하고는",
      "startSeconds": 926.86,
      "durationSeconds": 3.94
    },
    {
      "text": "아예 쨉도 안됩니다",
      "startSeconds": 930.8,
      "durationSeconds": 1.59
    },
    {
      "text": "그건 문도 없어요",
      "startSeconds": 932.39,
      "durationSeconds": 2.11
    },
    {
      "text": "좌석을 둘러보는 사이에",
      "startSeconds": 934.5,
      "durationSeconds": 1.36
    },
    {
      "text": "웰컴 샴페인을 가져다 주셨고요",
      "startSeconds": 935.86,
      "durationSeconds": 2.22
    },
    {
      "text": "찰스 하이직 브뤼 리저브가 나왔네요",
      "startSeconds": 938.08,
      "durationSeconds": 2.69
    },
    {
      "text": "카타르 항공도 요거를 웰컴으로 준다고 합니다",
      "startSeconds": 940.77,
      "durationSeconds": 3.13
    },
    {
      "text": "술을 못 마시니까",
      "startSeconds": 943.9,
      "durationSeconds": 1.11
    },
    {
      "text": "조금만 따라 보고요",
      "startSeconds": 945.01,
      "durationSeconds": 1.37
    },
    {
      "text": "계속 좀 더 살펴보겠습니다",
      "startSeconds": 946.38,
      "durationSeconds": 2.6
    },
    {
      "text": "오늘 좌석,",
      "startSeconds": 948.98,
      "durationSeconds": 1.08
    },
    {
      "text": "뭔가 두 명이 앉아야 될 것 같은",
      "startSeconds": 950.06,
      "durationSeconds": 1.78
    },
    {
      "text": "123cm 길이의 시트가 있고요",
      "startSeconds": 951.84,
      "durationSeconds": 2.65
    },
    {
      "text": "사실 이거 보시다시피",
      "startSeconds": 954.49,
      "durationSeconds": 2
    },
    {
      "text": "이건 비행기 의자라기보다는 그냥 쇼파입니다",
      "startSeconds": 956.49,
      "durationSeconds": 3.54
    },
    {
      "text": "그리고 한쪽에 내려진 이 테이블은 올려가지고",
      "startSeconds": 960.03,
      "durationSeconds": 2.74
    },
    {
      "text": "의자로 만들 수가 있어요",
      "startSeconds": 962.77,
      "durationSeconds": 2.19
    },
    {
      "text": "안전벨트도 같이 있기 때문에",
      "startSeconds": 964.96,
      "durationSeconds": 1.92
    },
    {
      "text": "두 명도 너끈히 앉아서 갈 수가 있습니다",
      "startSeconds": 966.88,
      "durationSeconds": 3.26
    },
    {
      "text": "메인이 되는 좌석에는 헤드레스트가 잘 접히게 되어 있는데요",
      "startSeconds": 970.14,
      "durationSeconds": 3.597
    },
    {
      "text": "뭔가 구멍이 이렇게 뽕뽕 나 있습니다",
      "startSeconds": 973.737,
      "durationSeconds": 2.69
    },
    {
      "text": "이게 스피커예요",
      "startSeconds": 976.427,
      "durationSeconds": 1.353
    },
    {
      "text": "이 스피커는 이따가 한 번 더 보기로 하고요",
      "startSeconds": 977.78,
      "durationSeconds": 3.01
    },
    {
      "text": "이번엔 오늘의 백미!",
      "startSeconds": 980.79,
      "durationSeconds": 1.67
    },
    {
      "text": "좌석을 눕혀서 침대로 만들어 볼 거예요",
      "startSeconds": 982.46,
      "durationSeconds": 2.98
    },
    {
      "text": "이 버튼만 딸깍 누르면 돼서 촬영하기 편했습니다",
      "startSeconds": 985.44,
      "durationSeconds": 4.16
    },
    {
      "text": "일단 한쪽 의자만 이렇게 눕혀지고 있고요",
      "startSeconds": 989.6,
      "durationSeconds": 2.97
    },
    {
      "text": "이게 워낙 좌석 폭이 넓은 소파 형태다 보니까",
      "startSeconds": 992.57,
      "durationSeconds": 2.87
    },
    {
      "text": "전체가 통으로 움직이는 게 아니라",
      "startSeconds": 995.44,
      "durationSeconds": 2.29
    },
    {
      "text": "제가 앉아있던 메인 좌석 등받이만",
      "startSeconds": 997.73,
      "durationSeconds": 1.94
    },
    {
      "text": "이렇게 내려가면서",
      "startSeconds": 999.67,
      "durationSeconds": 1.4
    },
    {
      "text": "발받침대랑 합체하는 방식입니다",
      "startSeconds": 1001.07,
      "durationSeconds": 2.67
    },
    {
      "text": "그리고 뭔가 이 시트의 박음질은",
      "startSeconds": 1003.74,
      "durationSeconds": 2.02
    },
    {
      "text": "일본 전통 다다미처럼 보이기도 합니다",
      "startSeconds": 1005.76,
      "durationSeconds": 3.74
    },
    {
      "text": "이렇게 지금 펴진 면적 자체도 되게 넓어 보여요",
      "startSeconds": 1009.5,
      "durationSeconds": 3.046
    },
    {
      "text": "이 공간만 놓고 봐도",
      "startSeconds": 1012.546,
      "durationSeconds": 1.434
    },
    {
      "text": "ANA나 대한항공 일등석하고 비슷한 면적처럼 보이는데요",
      "startSeconds": 1013.98,
      "durationSeconds": 3.94
    },
    {
      "text": "추가로 남은 자리,",
      "startSeconds": 1017.92,
      "durationSeconds": 1.57
    },
    {
      "text": "이제 얘까지 눕혀야",
      "startSeconds": 1019.49,
      "durationSeconds": 1.21
    },
    {
      "text": "이 좌석의 진짜가 나옵니다",
      "startSeconds": 1020.7,
      "durationSeconds": 2.55
    },
    {
      "text": "이 부분까지 이렇게 다 펴지면",
      "startSeconds": 1023.25,
      "durationSeconds": 1.99
    },
    {
      "text": "앞서 두 항공사의 일등석이 상대가 안 되는 면적이 펼쳐집니다",
      "startSeconds": 1025.24,
      "durationSeconds": 5.38
    },
    {
      "text": "이 위를 그냥 다 헤집고 다닐 수가 있어요",
      "startSeconds": 1030.62,
      "durationSeconds": 2.91
    },
    {
      "text": "(다시 한 번) 최대 폭이 123cm,",
      "startSeconds": 1033.53,
      "durationSeconds": 2.21
    },
    {
      "text": "이 정도면 사실 시중에 나와있는",
      "startSeconds": 1035.74,
      "durationSeconds": 1.99
    },
    {
      "text": "더블 침대 면적이랑 12cm 정도밖에",
      "startSeconds": 1037.73,
      "durationSeconds": 2.5
    },
    {
      "text": "차이가 안 납니다",
      "startSeconds": 1040.23,
      "durationSeconds": 1.59
    },
    {
      "text": "오늘 저 여기 완전히 굴러 다닐 거예요",
      "startSeconds": 1041.82,
      "durationSeconds": 2.74
    },
    {
      "text": "그러면 좌석을 다시 바로 세우겠습니다",
      "startSeconds": 1044.56,
      "durationSeconds": 2.61
    },
    {
      "text": "폈던 거 역순으로 또 두 번을 세워줘야 돼요",
      "startSeconds": 1047.17,
      "durationSeconds": 3.29
    },
    {
      "text": "창 쪽으로 나 있는 좌석 조절 버튼을 누르면 됩니다",
      "startSeconds": 1050.46,
      "durationSeconds": 3.69
    },
    {
      "text": "사실 제가 오늘 좀 설렜어서",
      "startSeconds": 1054.15,
      "durationSeconds": 2.2
    },
    {
      "text": "이제 나름 좀 비행기를 타는 게 익숙할 때도 됐는데",
      "startSeconds": 1056.35,
      "durationSeconds": 4.57
    },
    {
      "text": "이렇게 처음 타는 시트는",
      "startSeconds": 1060.92,
      "durationSeconds": 1.96
    },
    {
      "text": "사실 타게 되면",
      "startSeconds": 1062.88,
      "durationSeconds": 0.78
    },
    {
      "text": "어디서부터 뭘 해야 될지",
      "startSeconds": 1063.66,
      "durationSeconds": 1.34
    },
    {
      "text": "좀 얼타는 게 있어요",
      "startSeconds": 1065,
      "durationSeconds": 2.58
    },
    {
      "text": "그럼 좌석에 앉아서 특별한 게 또 뭐가 있나 살펴보겠습니다",
      "startSeconds": 1067.58,
      "durationSeconds": 4.38
    },
    {
      "text": "제일 먼저 창 쪽으로 있는 USB A타입, C타입",
      "startSeconds": 1071.96,
      "durationSeconds": 3.88
    },
    {
      "text": "그 다음에 전원 포트가 있습니다",
      "startSeconds": 1075.84,
      "durationSeconds": 2.62
    },
    {
      "text": "여긴 프레임을 골드톤으로 또 마감을 했네요",
      "startSeconds": 1078.46,
      "durationSeconds": 3.72
    },
    {
      "text": "그 앞으로는 팔걸이 위에 무선 충전이 돼서",
      "startSeconds": 1082.18,
      "durationSeconds": 2.89
    },
    {
      "text": "핸드폰을 또 올려놨고요",
      "startSeconds": 1085.07,
      "durationSeconds": 2.16
    },
    {
      "text": "그리고 그 아래로는 좌석 조절 버튼들",
      "startSeconds": 1087.23,
      "durationSeconds": 2.9
    },
    {
      "text": "전부 물리 버튼으로 돼 있었어요",
      "startSeconds": 1090.13,
      "durationSeconds": 2.06
    },
    {
      "text": "개인적으로는 터치보단",
      "startSeconds": 1092.19,
      "durationSeconds": 1.64
    },
    {
      "text": "이 버튼식을 좋아합니다",
      "startSeconds": 1093.83,
      "durationSeconds": 1.79
    },
    {
      "text": "터치는 사실 살스치면서 제멋대로 막 눌려요",
      "startSeconds": 1095.62,
      "durationSeconds": 3.8
    },
    {
      "text": "저는 특히 이 다이얼 같은 버튼,",
      "startSeconds": 1099.42,
      "durationSeconds": 2.14
    },
    {
      "text": "이 버튼이 느낌이 좋았습니다",
      "startSeconds": 1101.56,
      "durationSeconds": 2.5
    },
    {
      "text": "오토만 공간은 발 받침대 역할도 하지만",
      "startSeconds": 1104.06,
      "durationSeconds": 2.66
    },
    {
      "text": "또 좌석 벨트가 달려있어서",
      "startSeconds": 1106.72,
      "durationSeconds": 1.84
    },
    {
      "text": "정식 보조 좌석 역할도 하는 것 같습니다",
      "startSeconds": 1108.56,
      "durationSeconds": 2.8
    },
    {
      "text": "일등석에 일행이 있다면 마주보고 식사도 가능해요",
      "startSeconds": 1111.36,
      "durationSeconds": 4.4
    },
    {
      "text": "그리고 A350 일등석 쪽엔",
      "startSeconds": 1115.76,
      "durationSeconds": 2.41
    },
    {
      "text": "기내 선반이 없습니다",
      "startSeconds": 1118.17,
      "durationSeconds": 1.94
    },
    {
      "text": "그래서 오토만 아래에 짐을 보관을 하셔야 돼요",
      "startSeconds": 1120.11,
      "durationSeconds": 3.17
    },
    {
      "text": "여기 서랍을 열면 공간이 나오고요",
      "startSeconds": 1123.28,
      "durationSeconds": 2.22
    },
    {
      "text": "기내 캐리어 2개 정도 들어가는 공간이라고 합니다",
      "startSeconds": 1125.5,
      "durationSeconds": 3.93
    },
    {
      "text": "도어 옆으로 있는 틈새 공간",
      "startSeconds": 1129.43,
      "durationSeconds": 2.06
    },
    {
      "text": "여기는 옷장이에요",
      "startSeconds": 1131.49,
      "durationSeconds": 1.41
    },
    {
      "text": "옷걸이가 안에 있고요",
      "startSeconds": 1132.9,
      "durationSeconds": 1.37
    },
    {
      "text": "여기 거울도 있습니다",
      "startSeconds": 1134.27,
      "durationSeconds": 1.62
    },
    {
      "text": "셀카 찍기 좋겠네요",
      "startSeconds": 1135.89,
      "durationSeconds": 2.6
    },
    {
      "text": "그 옆으로 있는 선반",
      "startSeconds": 1138.49,
      "durationSeconds": 1.85
    },
    {
      "text": "제일 윗칸을 열면",
      "startSeconds": 1140.34,
      "durationSeconds": 1.27
    },
    {
      "text": "물 한 병이 있고요",
      "startSeconds": 1141.61,
      "durationSeconds": 1.14
    },
    {
      "text": "이로하스 생수입니다! 100엔짜리",
      "startSeconds": 1142.75,
      "durationSeconds": 3.04
    },
    {
      "text": "그 옆으로 묵직하게 빠져나오는 건",
      "startSeconds": 1145.79,
      "durationSeconds": 2.29
    },
    {
      "text": "이건 밥상이에요",
      "startSeconds": 1148.08,
      "durationSeconds": 1.73
    },
    {
      "text": "힘을 좀 줘야지 들어가는 묵직함이 있습니다",
      "startSeconds": 1149.81,
      "durationSeconds": 3.69
    },
    {
      "text": "제일 아래 칸에는 수납장이 있고요",
      "startSeconds": 1153.5,
      "durationSeconds": 2.42
    },
    {
      "text": "여기다가는 신발 같은 거 보관하시면 될 것 같습니다",
      "startSeconds": 1155.92,
      "durationSeconds": 3.54
    },
    {
      "text": "아주 깔끔하게 정돈할 수 있을 것 같아요",
      "startSeconds": 1159.46,
      "durationSeconds": 3.74
    },
    {
      "text": "그리고 선반 위쪽 모니터 아래에 USB 충전 포트가 하나가 더 있구요",
      "startSeconds": 1163.2,
      "durationSeconds": 5.07
    },
    {
      "text": "그 앞으로 또 작게 수납함이 하나가 마련이 되어 있네요",
      "startSeconds": 1168.27,
      "durationSeconds": 3.36
    },
    {
      "text": "사실 여기다 뭐 놓으면",
      "startSeconds": 1171.63,
      "durationSeconds": 1.57
    },
    {
      "text": "위치가 까먹고 내리기 좋은 그런 위치입니다",
      "startSeconds": 1173.2,
      "durationSeconds": 4.6
    },
    {
      "text": "아무튼 가지고 있는 디바이스 충전을 못하면",
      "startSeconds": 1177.8,
      "durationSeconds": 3.51
    },
    {
      "text": "어딘가 불안해하는 현대인을 위해서",
      "startSeconds": 1181.31,
      "durationSeconds": 2.37
    },
    {
      "text": "이 좌석은 충전할 때가 도처에 깔려 있어요",
      "startSeconds": 1183.68,
      "durationSeconds": 3.21
    },
    {
      "text": "보조 좌석 쪽에 마지막 충전 포트가 하나 더 있습니다",
      "startSeconds": 1186.89,
      "durationSeconds": 3.53
    },
    {
      "text": "그래서 이 좌석,",
      "startSeconds": 1190.42,
      "durationSeconds": 1.29
    },
    {
      "text": "총 3군데의 충전포트가 있어요",
      "startSeconds": 1191.71,
      "durationSeconds": 2.514
    },
    {
      "text": "충전포트 준비를 엄청 많이 했네요",
      "startSeconds": 1194.224,
      "durationSeconds": 2.62
    },
    {
      "text": "한 2040년까지는 울궈 먹을 수 있을 것 같습니다",
      "startSeconds": 1197.18,
      "durationSeconds": 3.94
    },
    {
      "text": "그리고 아까 봤던 타블렛은",
      "startSeconds": 1201.12,
      "durationSeconds": 1.82
    },
    {
      "text": "이거 기내 엔터를 컨트롤할 수 있는",
      "startSeconds": 1202.94,
      "durationSeconds": 2.28
    },
    {
      "text": "대형 리모콘입니다",
      "startSeconds": 1205.22,
      "durationSeconds": 1.63
    },
    {
      "text": "이거 진짜 화끈하네요",
      "startSeconds": 1206.85,
      "durationSeconds": 2.37
    },
    {
      "text": "시작을 누르면",
      "startSeconds": 1209.22,
      "durationSeconds": 1.138
    },
    {
      "text": "일본항공 A350-1000에 대한 비디오부터 나옵니다",
      "startSeconds": 1210.358,
      "durationSeconds": 4.43
    },
    {
      "text": "저는 A350 자체가",
      "startSeconds": 1214.91,
      "durationSeconds": 1.71
    },
    {
      "text": "유로 화이트일 때 제일 예쁘다고 생각을 하는데요",
      "startSeconds": 1216.62,
      "durationSeconds": 3.09
    },
    {
      "text": "일본항공",
      "startSeconds": 1219.71,
      "durationSeconds": 1.031
    },
    {
      "text": "사실상 유로 화이트에 로고만 박혀있는 거라서 겁나 예쁘긴 합니다",
      "startSeconds": 1220.741,
      "durationSeconds": 5.319
    },
    {
      "text": "이 비행기의 취항지와 함께 소개 영상도 끝이 나네요",
      "startSeconds": 1226.06,
      "durationSeconds": 4.34
    },
    {
      "text": "그리고 타블렛 뒤로 창문",
      "startSeconds": 1230.4,
      "durationSeconds": 2.32
    },
    {
      "text": "이건 터치를 하면 어두워지는 전자식 창문이에요",
      "startSeconds": 1232.72,
      "durationSeconds": 3.49
    },
    {
      "text": "전통적인 덮개가 없습니다",
      "startSeconds": 1236.21,
      "durationSeconds": 2.25
    },
    {
      "text": "야 근데 이거 속도가 무지 빨라요",
      "startSeconds": 1238.46,
      "durationSeconds": 2.52
    },
    {
      "text": "예전에 스타룩스꺼 동일한 제품은 조금 느렸었는데",
      "startSeconds": 1240.98,
      "durationSeconds": 3.7
    },
    {
      "text": "얘는 반응속도가 아주 미쳤습니다",
      "startSeconds": 1244.68,
      "durationSeconds": 2.78
    },
    {
      "text": "확 어두워졌다가 확 밝아져요",
      "startSeconds": 1247.46,
      "durationSeconds": 3.13
    },
    {
      "text": "아 이제 이거저거 보다 보니까",
      "startSeconds": 1250.59,
      "durationSeconds": 1.93
    },
    {
      "text": "벌써 출발하는 것 같아서",
      "startSeconds": 1252.52,
      "durationSeconds": 1.64
    },
    {
      "text": "조금만 더 속도를 올려볼게요",
      "startSeconds": 1254.16,
      "durationSeconds": 2.86
    },
    {
      "text": "이번엔 편의용품",
      "startSeconds": 1257.02,
      "durationSeconds": 1.6
    },
    {
      "text": "슬리퍼가 하나가 있고요",
      "startSeconds": 1258.62,
      "durationSeconds": 1.38
    },
    {
      "text": "그 다음에 이거는 쿠션입니다",
      "startSeconds": 1260,
      "durationSeconds": 2.69
    },
    {
      "text": "그 다음에 이 헝겊떼기~",
      "startSeconds": 1262.69,
      "durationSeconds": 1.7
    },
    {
      "text": "이건 이불은 아니고",
      "startSeconds": 1264.39,
      "durationSeconds": 1.62
    },
    {
      "text": "담요 같은 거예요 담요",
      "startSeconds": 1266.01,
      "durationSeconds": 2.09
    },
    {
      "text": "아 이건 오늘 침구의 킥!",
      "startSeconds": 1268.1,
      "durationSeconds": 2.079
    },
    {
      "text": "베개입니다",
      "startSeconds": 1270.179,
      "durationSeconds": 1.221
    },
    {
      "text": "이게 미쳤어요",
      "startSeconds": 1271.522,
      "durationSeconds": 1.304
    },
    {
      "text": "쫀득한 그 찹쌀떡 같은 느낌입니다",
      "startSeconds": 1272.826,
      "durationSeconds": 3.65
    },
    {
      "text": "마지막으로 이거는 가지고 내려도 되는 잠옷이에요",
      "startSeconds": 1276.72,
      "durationSeconds": 3.8
    },
    {
      "text": "이륙하고 한번 풀러볼게요",
      "startSeconds": 1280.52,
      "durationSeconds": 2.56
    },
    {
      "text": "많은 시간이 흘렀습니다",
      "startSeconds": 1283.08,
      "durationSeconds": 1.96
    },
    {
      "text": "그럼 이제 세이프티 카드로",
      "startSeconds": 1285.04,
      "durationSeconds": 1.58
    },
    {
      "text": "기종 인증하겠습니다",
      "startSeconds": 1286.62,
      "durationSeconds": 1.667
    },
    {
      "text": "일본항공 A350-1000",
      "startSeconds": 1288.287,
      "durationSeconds": 2.87
    },
    {
      "text": "사실 일본항공은",
      "startSeconds": 1291.31,
      "durationSeconds": 1.516
    },
    {
      "text": "보잉의 대표적인 팬보이 항공사인데",
      "startSeconds": 1292.826,
      "durationSeconds": 2.749
    },
    {
      "text": "얘네가 에어버스라니~",
      "startSeconds": 1295.575,
      "durationSeconds": 2.925
    },
    {
      "text": "이 타이밍에 기내 안전 비디오가 나옵니다",
      "startSeconds": 1298.5,
      "durationSeconds": 2.87
    },
    {
      "text": "야 사실 다 보지도 못했는데",
      "startSeconds": 1301.37,
      "durationSeconds": 1.58
    },
    {
      "text": "벌써 나오네요",
      "startSeconds": 1302.95,
      "durationSeconds": 1.88
    },
    {
      "text": "근데 이게 모니터가 엄청 크니까",
      "startSeconds": 1304.83,
      "durationSeconds": 2.33
    },
    {
      "text": "거실에서 텔레비전으로",
      "startSeconds": 1307.16,
      "durationSeconds": 1.47
    },
    {
      "text": "기내 안전 비디오 유튜브 틀어놓은 것 같아요",
      "startSeconds": 1308.63,
      "durationSeconds": 2.45
    },
    {
      "text": "압도감이 장난이 아닙니다",
      "startSeconds": 1311.08,
      "durationSeconds": 2.45
    },
    {
      "text": "지금 이 상황에서는",
      "startSeconds": 1313.53,
      "durationSeconds": 1.39
    },
    {
      "text": "세이프티 비디오 퀄리티만 제일 구리고 다 좋아요",
      "startSeconds": 1314.92,
      "durationSeconds": 4.16
    },
    {
      "text": "항공기가 바로 푸시백을 하고요",
      "startSeconds": 1319.08,
      "durationSeconds": 2.02
    },
    {
      "text": "하네다 공항의 사인과 함께",
      "startSeconds": 1321.1,
      "durationSeconds": 2.03
    },
    {
      "text": "옆으로는 일본항공의 보잉 787-9가 보입니다",
      "startSeconds": 1323.13,
      "durationSeconds": 4.37
    },
    {
      "text": "일본항공이 787-8하고 9는 다 가지고 있는데",
      "startSeconds": 1327.5,
      "durationSeconds": 3.18
    },
    {
      "text": "아직 787-10을 주문을 안한게 좀 의외긴 해요",
      "startSeconds": 1330.68,
      "durationSeconds": 4.41
    },
    {
      "text": "야 하네다공항 자주 오고 싶은데 비쌉니다",
      "startSeconds": 1335.09,
      "durationSeconds": 2.98
    },
    {
      "text": "이 하네다 노선",
      "startSeconds": 1338.07,
      "durationSeconds": 1.81
    },
    {
      "text": "기내 면세책도 아직 못보고",
      "startSeconds": 1339.88,
      "durationSeconds": 1.56
    },
    {
      "text": "메뉴판도 못보고",
      "startSeconds": 1341.44,
      "durationSeconds": 1.57
    },
    {
      "text": "아직 못본거 투성이네요",
      "startSeconds": 1343.01,
      "durationSeconds": 2.38
    },
    {
      "text": "활주로로 이동하는 동안",
      "startSeconds": 1345.39,
      "durationSeconds": 1.55
    },
    {
      "text": "기내 엔터로 에어쇼나 틀어놔야 되겠어요",
      "startSeconds": 1346.94,
      "durationSeconds": 3.56
    },
    {
      "text": "영화, 오디오, 뉴스 섹션 많긴 하지만",
      "startSeconds": 1350.5,
      "durationSeconds": 2.89
    },
    {
      "text": "역시 최고는 에어쇼입니다",
      "startSeconds": 1353.39,
      "durationSeconds": 3.28
    },
    {
      "text": "그리고 일본항공은 별도의 시트 매뉴얼을 친절하게",
      "startSeconds": 1356.67,
      "durationSeconds": 3.04
    },
    {
      "text": "또 이렇게 마련을 해뒀어요",
      "startSeconds": 1359.71,
      "durationSeconds": 2.35
    },
    {
      "text": "그래서 타자마자",
      "startSeconds": 1362.06,
      "durationSeconds": 0.91
    },
    {
      "text": "이것부터 보시면서",
      "startSeconds": 1362.97,
      "durationSeconds": 1.03
    },
    {
      "text": "공부하시면 됩니다",
      "startSeconds": 1364,
      "durationSeconds": 2.02
    },
    {
      "text": "야 일등석 타려면",
      "startSeconds": 1366.02,
      "durationSeconds": 1.3
    },
    {
      "text": "진짜 요즘은 공부가 필요해요",
      "startSeconds": 1367.32,
      "durationSeconds": 3.57
    },
    {
      "text": "빨간색의 도쿄 인터내셔널 에어포트",
      "startSeconds": 1370.89,
      "durationSeconds": 3.35
    },
    {
      "text": "여긴 일본항공 국내선 터미널이에요",
      "startSeconds": 1374.24,
      "durationSeconds": 2.79
    },
    {
      "text": "저긴 지은 지가 좀 오래돼서",
      "startSeconds": 1377.03,
      "durationSeconds": 1.77
    },
    {
      "text": "내부가 살짝 썩었습니다",
      "startSeconds": 1378.8,
      "durationSeconds": 2.73
    },
    {
      "text": "저의 일본항공 티어런의 추억이 있는 터미널",
      "startSeconds": 1381.53,
      "durationSeconds": 3.24
    },
    {
      "text": "저기서 하루에 하루 오키나와 퀵턴 왕복을 엄청 했어요",
      "startSeconds": 1384.77,
      "durationSeconds": 4.01
    },
    {
      "text": "오늘 일등석 파티션 자체가 엄청 높아서",
      "startSeconds": 1388.78,
      "durationSeconds": 3.42
    },
    {
      "text": "누가 탔는지",
      "startSeconds": 1392.2,
      "durationSeconds": 0.75
    },
    {
      "text": "아예 파악이 안될 정도로 프라이빗합니다",
      "startSeconds": 1392.95,
      "durationSeconds": 3.12
    },
    {
      "text": "한 3,4자리 정도 찬 것 같았어요",
      "startSeconds": 1396.07,
      "durationSeconds": 3.107
    },
    {
      "text": "엄청 복잡한 하네다",
      "startSeconds": 1399.177,
      "durationSeconds": 1.96
    },
    {
      "text": "뭔가 있어 보이는 척 하려면",
      "startSeconds": 1401.29,
      "durationSeconds": 2.3
    },
    {
      "text": "트래픽이 복잡한 하네다 공항 !",
      "startSeconds": 1403.59,
      "durationSeconds": 2.555
    },
    {
      "text": "이륙 순서가 다 됐습니다",
      "startSeconds": 1406.145,
      "durationSeconds": 2.111
    },
    {
      "text": "오늘 일본항공 A350-1000 이륙 엔진음 하네다",
      "startSeconds": 1408.256,
      "durationSeconds": 3.97
    },
    {
      "text": "그리고 도쿄의 야경과 함께",
      "startSeconds": 1412.226,
      "durationSeconds": 2.06
    },
    {
      "text": "뉴욕으로 갑니다",
      "startSeconds": 1414.286,
      "durationSeconds": 1.993
    },
    {
      "text": "문득 생각을 하는 건",
      "startSeconds": 1485.18,
      "durationSeconds": 1.88
    },
    {
      "text": "도쿄는 왜 이렇게 해가 일찍 지지?",
      "startSeconds": 1487.06,
      "durationSeconds": 2.23
    },
    {
      "text": "이렇게 생각을 하다 보니까",
      "startSeconds": 1489.29,
      "durationSeconds": 1.84
    },
    {
      "text": "시차는 우리나라랑 똑같은데",
      "startSeconds": 1491.13,
      "durationSeconds": 1.66
    },
    {
      "text": "더 동쪽에 있어가지고",
      "startSeconds": 1492.79,
      "durationSeconds": 2.01
    },
    {
      "text": "야 그래가지고",
      "startSeconds": 1494.8,
      "durationSeconds": 1.13
    },
    {
      "text": "우리나라보다 해가 더 일찍 지고",
      "startSeconds": 1495.93,
      "durationSeconds": 2.18
    },
    {
      "text": "아침엔 또 오지게 일찍 뜨는구나",
      "startSeconds": 1498.11,
      "durationSeconds": 2.28
    },
    {
      "text": "이런 잡생각이 들더라고요",
      "startSeconds": 1500.39,
      "durationSeconds": 1.15
    },
    {
      "text": "도쿄 시내에서 20분 거리에 미친 접근성 하네다 공항",
      "startSeconds": 1501.54,
      "durationSeconds": 5.61
    },
    {
      "text": "그래서 도쿄 타워가 그냥 보여요",
      "startSeconds": 1507.15,
      "durationSeconds": 2.64
    },
    {
      "text": "사실 비행기를 타게 되면",
      "startSeconds": 1509.79,
      "durationSeconds": 2.01
    },
    {
      "text": "이륙하기 직전부터",
      "startSeconds": 1511.8,
      "durationSeconds": 1.32
    },
    {
      "text": "기내식 직전까지가 제일 졸린 시간이라서",
      "startSeconds": 1513.12,
      "durationSeconds": 3.15
    },
    {
      "text": "유튜브를 하기 전엔",
      "startSeconds": 1516.27,
      "durationSeconds": 1.04
    },
    {
      "text": "사실 졸기 바빴는데",
      "startSeconds": 1517.31,
      "durationSeconds": 1.89
    },
    {
      "text": "촬영을 시작하면서부터",
      "startSeconds": 1519.2,
      "durationSeconds": 1.59
    },
    {
      "text": "이렇게 시내 랜드마크 찾는 게 일이 됐습니다",
      "startSeconds": 1520.79,
      "durationSeconds": 4.15
    },
    {
      "text": "조금만 더 가면",
      "startSeconds": 1524.94,
      "durationSeconds": 0.96
    },
    {
      "text": "스카이 트리도 보이고요",
      "startSeconds": 1525.9,
      "durationSeconds": 1.65
    },
    {
      "text": "이게 도쿄 타워보다 훨씬 더 높아요 전파탑이라고 하면",
      "startSeconds": 1527.55,
      "durationSeconds": 2.95
    },
    {
      "text": "도쿄와 점점 멀어지면서",
      "startSeconds": 1530.5,
      "durationSeconds": 3.03
    },
    {
      "text": "스카이트리와 도쿄타워가 한 화면에 잡히네요",
      "startSeconds": 1533.53,
      "durationSeconds": 3.99
    },
    {
      "text": "항공기 순항고도로 빠르게 올라가고 있습니다",
      "startSeconds": 1537.52,
      "durationSeconds": 3.64
    },
    {
      "text": "이 틈을 타서",
      "startSeconds": 1541.16,
      "durationSeconds": 1.21
    },
    {
      "text": "계속 쪼개서 보고 있는 태블릿 한번 살펴보겠습니다",
      "startSeconds": 1542.37,
      "durationSeconds": 4.1
    },
    {
      "text": "가장 눈에 띄는 건",
      "startSeconds": 1546.47,
      "durationSeconds": 1.35
    },
    {
      "text": "비행기 레이아웃이에요",
      "startSeconds": 1547.82,
      "durationSeconds": 1.84
    },
    {
      "text": "제 자리가 표시가 되어 있고요",
      "startSeconds": 1549.66,
      "durationSeconds": 1.85
    },
    {
      "text": "전체적인 레이아웃을 한눈에 볼 수 있습니다",
      "startSeconds": 1551.51,
      "durationSeconds": 3.38
    },
    {
      "text": "일본항공의 A350-1000은 일등석 비즈니스, 프이코, 이코,",
      "startSeconds": 1554.89,
      "durationSeconds": 4.677
    },
    {
      "text": "무려 4개의 클래스가 다 달려있어요",
      "startSeconds": 1559.567,
      "durationSeconds": 3.79
    },
    {
      "text": "다음으로 이 편의시설, 번역이 잘못된 것 같습니다",
      "startSeconds": 1563.357,
      "durationSeconds": 3.923
    },
    {
      "text": "아무튼 가디건을 빌려줘요",
      "startSeconds": 1567.28,
      "durationSeconds": 2.37
    },
    {
      "text": "아까 봤던 잠옷은 가지고 내려도 되는 건데요",
      "startSeconds": 1569.65,
      "durationSeconds": 2.95
    },
    {
      "text": "이 가디건은 반납을 무조건 해야 된다고 합니다",
      "startSeconds": 1572.6,
      "durationSeconds": 3.91
    },
    {
      "text": "그리고 영화나 TV 프로그램도",
      "startSeconds": 1576.51,
      "durationSeconds": 1.8
    },
    {
      "text": "요것저것 탑재가 돼 있습니다",
      "startSeconds": 1578.31,
      "durationSeconds": 2.31
    },
    {
      "text": "디즈니 영화가 좀 많았어요",
      "startSeconds": 1580.62,
      "durationSeconds": 2.71
    },
    {
      "text": "마지막으로 메뉴판도 여기서 볼 수가 있는데요",
      "startSeconds": 1583.33,
      "durationSeconds": 2.9
    },
    {
      "text": "코스로 나오는 메뉴 말고",
      "startSeconds": 1586.23,
      "durationSeconds": 1.69
    },
    {
      "text": "단품 메뉴 말고",
      "startSeconds": 1587.92,
      "durationSeconds": 0.58
    },
    {
      "text": "여기 표시가 돼 있습니다",
      "startSeconds": 1588.5,
      "durationSeconds": 2.25
    },
    {
      "text": "종이 메뉴판에는 글로만 써있었는데",
      "startSeconds": 1590.75,
      "durationSeconds": 2.61
    },
    {
      "text": "여긴 이미지가 있어서",
      "startSeconds": 1593.36,
      "durationSeconds": 1.32
    },
    {
      "text": "고르시긴 편할 거예요",
      "startSeconds": 1594.68,
      "durationSeconds": 2.49
    },
    {
      "text": "말 나온 김에",
      "startSeconds": 1597.17,
      "durationSeconds": 0.79
    },
    {
      "text": "술 메뉴 좀 보겠습니다",
      "startSeconds": 1597.96,
      "durationSeconds": 2.03
    },
    {
      "text": "야 이거는 꼭 마셔보라고 하더라고요",
      "startSeconds": 1599.99,
      "durationSeconds": 2.82
    },
    {
      "text": "살롱 블랑드블랑",
      "startSeconds": 1602.81,
      "durationSeconds": 1.838
    },
    {
      "text": "와인21기준 한 병에 250만원짜리",
      "startSeconds": 1604.648,
      "durationSeconds": 3.267
    },
    {
      "text": "야 이게 한 병에 25만원이 아니라 250만원이에요",
      "startSeconds": 1608.19,
      "durationSeconds": 3.56
    },
    {
      "text": "엄청 비싼 술입니다",
      "startSeconds": 1611.75,
      "durationSeconds": 2.31
    },
    {
      "text": "이거 한 병 다 쪽쪽 들이키고 나면",
      "startSeconds": 1614.06,
      "durationSeconds": 2.17
    },
    {
      "text": "비행기 값을 뽑고도 남는",
      "startSeconds": 1616.23,
      "durationSeconds": 1.879
    },
    {
      "text": "저는 이거 꼭 마셔볼 겁니다",
      "startSeconds": 1618.109,
      "durationSeconds": 2.198
    },
    {
      "text": "사실 아는 분은 이것 때문에 일본항공을 계속 발권을 하시더라고요",
      "startSeconds": 1620.46,
      "durationSeconds": 4.558
    },
    {
      "text": "술꾼,",
      "startSeconds": 1625.018,
      "durationSeconds": 1.319
    },
    {
      "text": "닉네임이 기도하는 스님인데",
      "startSeconds": 1626.49,
      "durationSeconds": 1.67
    },
    {
      "text": "아무튼",
      "startSeconds": 1628.16,
      "durationSeconds": 0.736
    },
    {
      "text": "그 아래로는 볼랭저 샴페인",
      "startSeconds": 1629.942,
      "durationSeconds": 2.292
    },
    {
      "text": "이것도 40만원에 육박하는 건데",
      "startSeconds": 1632.234,
      "durationSeconds": 2.366
    },
    {
      "text": "위에 살롱이 너무 셉니다",
      "startSeconds": 1634.6,
      "durationSeconds": 1.72
    },
    {
      "text": "요즘은 이 볼랭저 말고 자크송뀌베 넘버 744가 탑재되어 있다고 합니다",
      "startSeconds": 1636.93,
      "durationSeconds": 5.49
    },
    {
      "text": "뒤로 넘기면",
      "startSeconds": 1642.42,
      "durationSeconds": 0.95
    },
    {
      "text": "샴페인보다 더 어려운 화이트와인들",
      "startSeconds": 1643.37,
      "durationSeconds": 2.52
    },
    {
      "text": "특이하게 일본산 와인이 있습니다",
      "startSeconds": 1645.89,
      "durationSeconds": 2.57
    },
    {
      "text": "그리고 레드 와인들",
      "startSeconds": 1648.46,
      "durationSeconds": 1.91
    },
    {
      "text": "오른쪽 와인 이름이 소노네요,, 소노",
      "startSeconds": 1650.37,
      "durationSeconds": 3.81
    },
    {
      "text": "일본 술 섹션에는 사케랑 소주",
      "startSeconds": 1654.18,
      "durationSeconds": 3.12
    },
    {
      "text": "다시 한번 이게 역시 일본~ 얘네도 술의 민족이에요",
      "startSeconds": 1657.3,
      "durationSeconds": 4.647
    },
    {
      "text": "일본항공 일등석 술 리스트들은",
      "startSeconds": 1661.947,
      "durationSeconds": 2.22
    },
    {
      "text": "구글에 jal first menu 라고 치시면 나오는 페이지에서",
      "startSeconds": 1664.32,
      "durationSeconds": 3.17
    },
    {
      "text": "자세히 볼 수가 있습니다",
      "startSeconds": 1667.49,
      "durationSeconds": 1.68
    },
    {
      "text": "소폭 변동이 되더라고요",
      "startSeconds": 1669.17,
      "durationSeconds": 2.27
    },
    {
      "text": "아 그리고 일본항공하고 ANA를 타시면",
      "startSeconds": 1671.44,
      "durationSeconds": 2.83
    },
    {
      "text": "히비키 100주년 한정판을 살 수가 있다는데요",
      "startSeconds": 1674.27,
      "durationSeconds": 3
    },
    {
      "text": "제가 탄 날은 탑재가 안 됐다고 합니다",
      "startSeconds": 1677.27,
      "durationSeconds": 2.81
    },
    {
      "text": "아무튼 다시 에어쇼를 띄워놓고요",
      "startSeconds": 1680.08,
      "durationSeconds": 2.82
    },
    {
      "text": "이번엔 기내 와이파이입니다",
      "startSeconds": 1682.9,
      "durationSeconds": 2.43
    },
    {
      "text": "일본항공 비즈니스와 일등석은 가는 내내 와이파이가 무료예요",
      "startSeconds": 1685.33,
      "durationSeconds": 5.4
    },
    {
      "text": "사전에 예약할 때",
      "startSeconds": 1690.73,
      "durationSeconds": 1
    },
    {
      "text": "등록해둔 메일로 와이파이 코드가 옵니다",
      "startSeconds": 1691.73,
      "durationSeconds": 2.82
    },
    {
      "text": "이걸 등록하시면 이렇게 비행 내내 무료예요",
      "startSeconds": 1694.55,
      "durationSeconds": 3.71
    },
    {
      "text": "못 받으셨으면",
      "startSeconds": 1698.26,
      "durationSeconds": 1.09
    },
    {
      "text": "승무원한테 요청하면",
      "startSeconds": 1699.35,
      "durationSeconds": 1.2
    },
    {
      "text": "가져다 준다고 하네요",
      "startSeconds": 1700.55,
      "durationSeconds": 2.65
    },
    {
      "text": "이야, 이제 한숨을 고르고",
      "startSeconds": 1703.2,
      "durationSeconds": 1.68
    },
    {
      "text": "화장실로 가보겠습니다",
      "startSeconds": 1704.88,
      "durationSeconds": 2.32
    },
    {
      "text": "요즘 이 항공기 내부에는",
      "startSeconds": 1707.2,
      "durationSeconds": 1.79
    },
    {
      "text": "이런 금색 로고 장식이 유행인가봐요",
      "startSeconds": 1708.99,
      "durationSeconds": 2.68
    },
    {
      "text": "금이 또 사실 고급의 상징이긴 합니다",
      "startSeconds": 1711.67,
      "durationSeconds": 3.31
    },
    {
      "text": "화장실 안으로 들어오면",
      "startSeconds": 1714.98,
      "durationSeconds": 1.56
    },
    {
      "text": "사실 출고된 지 1년도 안 된 새 비행기라서",
      "startSeconds": 1716.54,
      "durationSeconds": 2.88
    },
    {
      "text": "엄청나게 깔끔한 모습을 볼 수가 있고요",
      "startSeconds": 1719.42,
      "durationSeconds": 2.82
    },
    {
      "text": "전체적으로 다크 그레이 톤의 안정적인 느낌이 듭니다",
      "startSeconds": 1722.24,
      "durationSeconds": 4.06
    },
    {
      "text": "여긴 당연히 비데도 달려있어요",
      "startSeconds": 1726.3,
      "durationSeconds": 2.1
    },
    {
      "text": "제가 한번 이거 쏴아~ 한번 해보고 싶은데",
      "startSeconds": 1728.4,
      "durationSeconds": 2.18
    },
    {
      "text": "용기가 안 납니다",
      "startSeconds": 1730.58,
      "durationSeconds": 2.12
    },
    {
      "text": "화장품은 클레드뽀라고",
      "startSeconds": 1732.7,
      "durationSeconds": 1.78
    },
    {
      "text": "시셰이도의 최상위 라인이라고 합니다",
      "startSeconds": 1734.48,
      "durationSeconds": 2.52
    },
    {
      "text": "리페어 오일하고 에멀전 이 두 가지가 있네요",
      "startSeconds": 1737,
      "durationSeconds": 2.91
    },
    {
      "text": "듬뿍 바르고 자리로 가야겠어요",
      "startSeconds": 1739.91,
      "durationSeconds": 3.1
    },
    {
      "text": "일본항공은 최상위 라운지 샤워실도 그렇고",
      "startSeconds": 1743.01,
      "durationSeconds": 3.07
    },
    {
      "text": "일본 브랜드를 꽤 많이 쓰네요",
      "startSeconds": 1746.08,
      "durationSeconds": 2.98
    },
    {
      "text": "자리로 돌아와서",
      "startSeconds": 1749.06,
      "durationSeconds": 0.97
    },
    {
      "text": "객실 문을 한번 닫아보고요",
      "startSeconds": 1750.03,
      "durationSeconds": 2.35
    },
    {
      "text": "1-1-1의 여유로운 배열이라 그런지",
      "startSeconds": 1752.38,
      "durationSeconds": 2.57
    },
    {
      "text": "시트보다는 객실이라고 표현해야 될 것 같습니다",
      "startSeconds": 1754.95,
      "durationSeconds": 3.7
    },
    {
      "text": "그리고 파티션 높이도 무려 157cm입니다",
      "startSeconds": 1758.65,
      "durationSeconds": 3.49
    },
    {
      "text": "그래서 이 문을 닫아버리면",
      "startSeconds": 1762.14,
      "durationSeconds": 1.8
    },
    {
      "text": "프라이버시가 완벽하게 보장이 되는 좌석이에요",
      "startSeconds": 1763.94,
      "durationSeconds": 3.95
    },
    {
      "text": "순항고도에 올라왔으니까",
      "startSeconds": 1767.89,
      "durationSeconds": 1.36
    },
    {
      "text": "이제 시트를 바로 눕히겠습니다",
      "startSeconds": 1769.25,
      "durationSeconds": 2.6
    },
    {
      "text": "그냥 가는 내내",
      "startSeconds": 1771.85,
      "durationSeconds": 0.99
    },
    {
      "text": "그냥 아주 다다미방에 누워가는 것처럼 있고 싶었어요",
      "startSeconds": 1772.84,
      "durationSeconds": 3.73
    },
    {
      "text": "와 이거 아직도 볼 게 남았습니다",
      "startSeconds": 1776.57,
      "durationSeconds": 3.01
    },
    {
      "text": "바로 기념품 ! 어메니티!",
      "startSeconds": 1779.58,
      "durationSeconds": 2.59
    },
    {
      "text": "일단 성별에 맞게",
      "startSeconds": 1782.17,
      "durationSeconds": 1.56
    },
    {
      "text": "시셰이도 화장품 세트를 나눠줍니다",
      "startSeconds": 1783.73,
      "durationSeconds": 2.67
    },
    {
      "text": "클렌저하고 크림하고 스킨",
      "startSeconds": 1786.4,
      "durationSeconds": 2.62
    },
    {
      "text": "저 크림은 일정 내내 엄청 잘 썼어요",
      "startSeconds": 1789.02,
      "durationSeconds": 3.01
    },
    {
      "text": "화장품 바닥에 깔린 건 온열 안대고요",
      "startSeconds": 1792.03,
      "durationSeconds": 2.446
    },
    {
      "text": "메구리즘",
      "startSeconds": 1794.476,
      "durationSeconds": 1.663
    },
    {
      "text": "오늘의 메인 어메니티 파우치입니다",
      "startSeconds": 1796.139,
      "durationSeconds": 3.287
    },
    {
      "text": "뭔가 이게 화려하게 정신 사납게 생겼어요",
      "startSeconds": 1799.426,
      "durationSeconds": 3.64
    },
    {
      "text": "헤랄보니라는 메이커랑 협업한 파우치고요",
      "startSeconds": 1803.066,
      "durationSeconds": 3.064
    },
    {
      "text": "이것도 일본 로컬 브랜드라고 합니다",
      "startSeconds": 1806.13,
      "durationSeconds": 2.6
    },
    {
      "text": "제가 이게 뭔가 스토리가 있을 것 같아서 찾아봤는데",
      "startSeconds": 1808.73,
      "durationSeconds": 3.23
    },
    {
      "text": "장애가 있는 아티스트들의 작품을 라이센싱을 해서",
      "startSeconds": 1811.96,
      "durationSeconds": 3.36
    },
    {
      "text": "그걸 또 판매를 하고",
      "startSeconds": 1815.32,
      "durationSeconds": 1.67
    },
    {
      "text": "그 수익을 다시 돌려주는",
      "startSeconds": 1816.99,
      "durationSeconds": 1.73
    },
    {
      "text": "약간 사회적 기업 성격을 띤 브랜드라고 하네요",
      "startSeconds": 1818.72,
      "durationSeconds": 3.13
    },
    {
      "text": "야, 이 뜻깊은 파우치",
      "startSeconds": 1821.85,
      "durationSeconds": 2.41
    },
    {
      "text": "명품하면 뒤지지 않을 것 같은 일본 항공인데",
      "startSeconds": 1824.26,
      "durationSeconds": 3
    },
    {
      "text": "이런 사회적 기업의 제품을 주는 게, 좀 의외이긴 했습니다",
      "startSeconds": 1827.26,
      "durationSeconds": 4.8
    },
    {
      "text": "파우치를 펼쳐보면",
      "startSeconds": 1832.06,
      "durationSeconds": 1.26
    },
    {
      "text": "뒷면은 이렇게 검은색 가죽이 나오는데요",
      "startSeconds": 1833.32,
      "durationSeconds": 2.56
    },
    {
      "text": "이거 양면입니다",
      "startSeconds": 1835.88,
      "durationSeconds": 1.63
    },
    {
      "text": "기분에 맞게 패턴 아니면 검은색으로 접으시면 될 것 같아요",
      "startSeconds": 1837.51,
      "durationSeconds": 5.18
    },
    {
      "text": "내용물을 살펴보면",
      "startSeconds": 1842.69,
      "durationSeconds": 1.52
    },
    {
      "text": "일단 일본항공의 로고가 박혀있는 USB선",
      "startSeconds": 1844.21,
      "durationSeconds": 2.33
    },
    {
      "text": "이건 헤랄보니",
      "startSeconds": 1846.54,
      "durationSeconds": 2.08
    },
    {
      "text": "로고가 적힌 안대고요",
      "startSeconds": 1848.62,
      "durationSeconds": 2.14
    },
    {
      "text": "빠이요 핸드크림하고 립밤",
      "startSeconds": 1850.76,
      "durationSeconds": 2.08
    },
    {
      "text": "그리고 티슈, 빗 뭐 이런 게 들어 있네요",
      "startSeconds": 1852.84,
      "durationSeconds": 4
    },
    {
      "text": "그리고 이건 아까 시간이 없어 가지고",
      "startSeconds": 1856.84,
      "durationSeconds": 2.54
    },
    {
      "text": "못 살펴본 잠옷입니다",
      "startSeconds": 1859.38,
      "durationSeconds": 2.18
    },
    {
      "text": "이 잠옷은 가지고 내리셔도 되는 것들이에요",
      "startSeconds": 1861.56,
      "durationSeconds": 3.22
    },
    {
      "text": "재질은 요게 또 회색으로 조금 얇은 편이고요",
      "startSeconds": 1864.78,
      "durationSeconds": 3.39
    },
    {
      "text": "바지도 되게 얇아서",
      "startSeconds": 1868.17,
      "durationSeconds": 1.85
    },
    {
      "text": "뭔가 입고 싶었지만",
      "startSeconds": 1870.02,
      "durationSeconds": 2.01
    },
    {
      "text": "이게 회색인데다가 너무 얇아가지고",
      "startSeconds": 1872.03,
      "durationSeconds": 3.07
    },
    {
      "text": "민망한 상황이 펼쳐질 수도 있기 때문에",
      "startSeconds": 1875.1,
      "durationSeconds": 2.59
    },
    {
      "text": "그냥 제가 가지고 반바지 입었습니다",
      "startSeconds": 1877.69,
      "durationSeconds": 3.97
    },
    {
      "text": "이렇게 길게,",
      "startSeconds": 1881.66,
      "durationSeconds": 1.54
    },
    {
      "text": "진짜 길었죠?",
      "startSeconds": 1883.2,
      "durationSeconds": 1.32
    },
    {
      "text": "모든 걸 다 살펴봤습니다",
      "startSeconds": 1884.52,
      "durationSeconds": 2.78
    },
    {
      "text": "조금 여유를 가지고",
      "startSeconds": 1887.3,
      "durationSeconds": 1.93
    },
    {
      "text": "오랜만에 에어쇼가 아닌 영화를 틀어놨어요",
      "startSeconds": 1889.23,
      "durationSeconds": 3.01
    },
    {
      "text": "릴로 앤 스티치",
      "startSeconds": 1892.24,
      "durationSeconds": 1.992
    },
    {
      "text": "초반에 잠깐 간만 봤던",
      "startSeconds": 1894.232,
      "durationSeconds": 1.958
    },
    {
      "text": "좌석 스피커 한번 보여드릴게요",
      "startSeconds": 1896.19,
      "durationSeconds": 2.72
    },
    {
      "text": "헤드레스트에 구멍 나 있었던 거 기억하시죠?",
      "startSeconds": 1898.91,
      "durationSeconds": 2.58
    },
    {
      "text": "이게 좌석에 달린 스피커입니다",
      "startSeconds": 1901.49,
      "durationSeconds": 2.73
    },
    {
      "text": "여기 안에 스피커가 내장이 돼 있고요",
      "startSeconds": 1904.22,
      "durationSeconds": 2.37
    },
    {
      "text": "굳이 헤드폰을 쓰지 않아도",
      "startSeconds": 1906.59,
      "durationSeconds": 1.79
    },
    {
      "text": "머리 옆에서 직방으로 사운드를 때려주기 때문에",
      "startSeconds": 1908.38,
      "durationSeconds": 3.37
    },
    {
      "text": "그냥 앉아서 편하게 들을 수가 있습니다",
      "startSeconds": 1911.75,
      "durationSeconds": 2.81
    },
    {
      "text": "소리를 아무리 키워도",
      "startSeconds": 1914.56,
      "durationSeconds": 1.46
    },
    {
      "text": "객실 전체로 새어나가지도 않더라고요",
      "startSeconds": 1916.02,
      "durationSeconds": 3.16
    },
    {
      "text": "귀를 가까이 가져다 대면 이렇게 들리고요",
      "startSeconds": 1919.18,
      "durationSeconds": 2.5
    },
    {
      "text": "멀리 떨어지면 안 들립니다",
      "startSeconds": 1921.68,
      "durationSeconds": 2.194
    },
    {
      "text": "신박하네요 최첨단 시스템",
      "startSeconds": 1923.874,
      "durationSeconds": 2.844
    },
    {
      "text": "뭐 쓸데없는 것 같긴 하지만ㅋㅋ",
      "startSeconds": 1926.718,
      "durationSeconds": 2.609
    },
    {
      "text": "물론 또 이제 블루투스로 에어팟을 연결하거나",
      "startSeconds": 1929.48,
      "durationSeconds": 2.89
    },
    {
      "text": "따로 헤드폰을 요청을 하면",
      "startSeconds": 1932.37,
      "durationSeconds": 1.66
    },
    {
      "text": "뱅앤올롭슨 거를 또 가져다 줍니다",
      "startSeconds": 1934.03,
      "durationSeconds": 2.33
    },
    {
      "text": "이건 또 가지고",
      "startSeconds": 1936.36,
      "durationSeconds": 0.76
    },
    {
      "text": "내리시면 안 돼요 도둑질입니다. 도둑질!",
      "startSeconds": 1937.12,
      "durationSeconds": 3.089
    },
    {
      "text": "이제 기내식 바로 먹어 보겠습니다",
      "startSeconds": 1940.209,
      "durationSeconds": 3.111
    },
    {
      "text": "제일 먼저 이 비싼 샴페인",
      "startSeconds": 1943.32,
      "durationSeconds": 2.038
    },
    {
      "text": "살롱을 마셔 볼 거에요",
      "startSeconds": 1945.358,
      "durationSeconds": 2.099
    },
    {
      "text": "야 솔직히 제 인생에서 이렇게 비싼 술은 처음입니다",
      "startSeconds": 1947.61,
      "durationSeconds": 3.64
    },
    {
      "text": "250만원짜리",
      "startSeconds": 1951.25,
      "durationSeconds": 1.589
    },
    {
      "text": "한 편당 한 병만 탑재된다는 얘기도 있는데요",
      "startSeconds": 1952.839,
      "durationSeconds": 3.161
    },
    {
      "text": "그래서 만석이 아닌 날 타는 게 개꿀일 것 같습니다",
      "startSeconds": 1956,
      "durationSeconds": 4.335
    },
    {
      "text": "아무튼 이게 그냥 비싼 술이라서가 아니라",
      "startSeconds": 1960.335,
      "durationSeconds": 2.845
    },
    {
      "text": "일본항공이 일등석에 얼마나 진심인지를 보여주는 선택 같아서",
      "startSeconds": 1963.18,
      "durationSeconds": 3.838
    },
    {
      "text": "그 점이 인상 깊었습니다",
      "startSeconds": 1967.018,
      "durationSeconds": 2.38
    },
    {
      "text": "적당히 아주 적당량을 따라서 마셔볼게요",
      "startSeconds": 1969.398,
      "durationSeconds": 3.86
    },
    {
      "text": "그리고 이거는 알렉 밀리아라는, 뭔가 와인같이 생겼지만",
      "startSeconds": 1973.38,
      "durationSeconds": 3.55
    },
    {
      "text": "스파클링 포도주스예요, 무알콜이고요",
      "startSeconds": 1976.93,
      "durationSeconds": 3.33
    },
    {
      "text": "무알콜 맥주처럼 흉내 낸 게 아니고",
      "startSeconds": 1980.26,
      "durationSeconds": 2.39
    },
    {
      "text": "그냥 맛있는 주스 그 자체였습니다",
      "startSeconds": 1982.65,
      "durationSeconds": 3.05
    },
    {
      "text": "저처럼 술 못 마시는 분들도",
      "startSeconds": 1985.7,
      "durationSeconds": 2.08
    },
    {
      "text": "이걸로 퍼스트 클래스 감성은 다 느낄 수 있을 것 같아요",
      "startSeconds": 1987.78,
      "durationSeconds": 4.22
    },
    {
      "text": "그럼 일등석의 꽃,",
      "startSeconds": 1992,
      "durationSeconds": 1.487
    },
    {
      "text": "기내식 한번 살펴볼게요",
      "startSeconds": 1993.487,
      "durationSeconds": 2.2
    },
    {
      "text": "정규 기내식,",
      "startSeconds": 1995.687,
      "durationSeconds": 1.24
    },
    {
      "text": "그냥 앉아만 있어도 나눠주는 건 12시간 동안 한 번!",
      "startSeconds": 1996.927,
      "durationSeconds": 4.133
    },
    {
      "text": "첫 번째 기내식으로 이륙하고 나서 제공이 되고요",
      "startSeconds": 2001.06,
      "durationSeconds": 2.94
    },
    {
      "text": "나머지는 단품 메뉴들로",
      "startSeconds": 2004,
      "durationSeconds": 1.79
    },
    {
      "text": "아무 때나 여러 개 시킬 수 있습니다",
      "startSeconds": 2005.79,
      "durationSeconds": 2.75
    },
    {
      "text": "일단 첫 기내식,",
      "startSeconds": 2008.678,
      "durationSeconds": 1.55
    },
    {
      "text": "일본 출발하고 뉴욕 출발 셰프들이 각각 다릅니다",
      "startSeconds": 2010.228,
      "durationSeconds": 3.7
    },
    {
      "text": "일본 베이스 미슐랭 셰프들도 몇몇 있네요",
      "startSeconds": 2014.05,
      "durationSeconds": 3.396
    },
    {
      "text": "일식과 양식 중에 선택을 할 수가 있는데",
      "startSeconds": 2017.446,
      "durationSeconds": 2.7
    },
    {
      "text": "저는 오늘 도쿄 출발이기 때문에 일식을 시켰습니다",
      "startSeconds": 2020.146,
      "durationSeconds": 3.879
    },
    {
      "text": "와쇼쿠",
      "startSeconds": 2024.025,
      "durationSeconds": 1.353
    },
    {
      "text": "이 메뉴를 책임진 이시카와는 미슐랭 3스타,",
      "startSeconds": 2025.378,
      "durationSeconds": 3.507
    },
    {
      "text": "코하쿠는 현재 2스타입니다",
      "startSeconds": 2029.038,
      "durationSeconds": 2.49
    },
    {
      "text": "야 이시카와~ 안성재 아저씨랑 동급",
      "startSeconds": 2031.528,
      "durationSeconds": 3.488
    },
    {
      "text": "일식 코스로 나오고요",
      "startSeconds": 2035.016,
      "durationSeconds": 1.63
    },
    {
      "text": "전채 요리부터 5개가 세팅이 되고",
      "startSeconds": 2036.646,
      "durationSeconds": 2.461
    },
    {
      "text": "뒤이어서 메인 요리들이랑 디저트가 쭉쭉 서빙됩니다",
      "startSeconds": 2039.107,
      "durationSeconds": 4.583
    },
    {
      "text": "아 그 전에 아뮤즈 부쉬부터 시작합니다",
      "startSeconds": 2043.69,
      "durationSeconds": 2.836
    },
    {
      "text": "본격적인 코스에 앞서 입맛을 열어주는 역할이고요",
      "startSeconds": 2046.526,
      "durationSeconds": 3.79
    },
    {
      "text": "초반부터 게살의 감칠맛으로",
      "startSeconds": 2050.316,
      "durationSeconds": 2.43
    },
    {
      "text": "혀를 선점합니다",
      "startSeconds": 2052.746,
      "durationSeconds": 1.74
    },
    {
      "text": "가볍지만 방향은 분명하네요",
      "startSeconds": 2054.486,
      "durationSeconds": 2.729
    },
    {
      "text": "감칠맛",
      "startSeconds": 2057.215,
      "durationSeconds": 1.701
    },
    {
      "text": "이제 본격적으로 전채 요리가 나왔습니다",
      "startSeconds": 2058.916,
      "durationSeconds": 3.46
    },
    {
      "text": "총 다섯 가지 구성인데요",
      "startSeconds": 2062.59,
      "durationSeconds": 2
    },
    {
      "text": "계절에 따라서 구성이 바뀐다고 합니다",
      "startSeconds": 2064.59,
      "durationSeconds": 2.987
    },
    {
      "text": "이게 흥미로운 건",
      "startSeconds": 2067.577,
      "durationSeconds": 1.15
    },
    {
      "text": "이 배치가 임의대로 배치된 게 아니라",
      "startSeconds": 2068.727,
      "durationSeconds": 2.26
    },
    {
      "text": "메뉴에 있는 순서 그대로 정갈하게 놓여져 있네요",
      "startSeconds": 2070.987,
      "durationSeconds": 3.757
    },
    {
      "text": "와규부터 시작해서",
      "startSeconds": 2075.042,
      "durationSeconds": 1.61
    },
    {
      "text": "이쪽은 연어 알하고 은행, 그 옆은 송이버섯이고요",
      "startSeconds": 2076.652,
      "durationSeconds": 3.92
    },
    {
      "text": "야 이건 보자마자 그냥 우설입니다",
      "startSeconds": 2080.572,
      "durationSeconds": 2.754
    },
    {
      "text": "마지막은 우엉이 큼지막하게 들어간 구성",
      "startSeconds": 2083.326,
      "durationSeconds": 3.477
    },
    {
      "text": "이거 와이파이가 되기 때문에",
      "startSeconds": 2086.803,
      "durationSeconds": 2.012
    },
    {
      "text": "메뉴판을 바로 긁어서 챗GPT랑 대화하면서",
      "startSeconds": 2088.815,
      "durationSeconds": 3.1
    },
    {
      "text": "요리를 이해할 수가 있어요",
      "startSeconds": 2091.915,
      "durationSeconds": 1.94
    },
    {
      "text": "제가 안 그럴 것 같지만",
      "startSeconds": 2093.855,
      "durationSeconds": 1.52
    },
    {
      "text": "짱구를 엄청 굴립니다",
      "startSeconds": 2095.375,
      "durationSeconds": 2.73
    },
    {
      "text": "연어 알과 은행은 예상대로 좋았고요",
      "startSeconds": 2098.105,
      "durationSeconds": 2.51
    },
    {
      "text": "우설은 마블링이 돌았습니다",
      "startSeconds": 2100.615,
      "durationSeconds": 2.28
    },
    {
      "text": "부위는 혀의 뿌리 쪽인 것 같아요",
      "startSeconds": 2102.895,
      "durationSeconds": 2.761
    },
    {
      "text": "아 근데 오늘 베스트는",
      "startSeconds": 2105.656,
      "durationSeconds": 1.52
    },
    {
      "text": "이 트러플 소스에 담긴 우엉이었습니다",
      "startSeconds": 2107.176,
      "durationSeconds": 2.77
    },
    {
      "text": "제가 원래 우엉을 좀 좋아하긴 하는데",
      "startSeconds": 2109.946,
      "durationSeconds": 2.42
    },
    {
      "text": "이 소스가 미쳐가지고",
      "startSeconds": 2112.366,
      "durationSeconds": 1.62
    },
    {
      "text": "싹싹 긁어 먹었어요",
      "startSeconds": 2113.986,
      "durationSeconds": 2.15
    },
    {
      "text": "아, 다시 이 흑백요리사 심사평처럼 다시~",
      "startSeconds": 2116.136,
      "durationSeconds": 3.749
    },
    {
      "text": "이 우엉 요리는 한 입 먹자마자",
      "startSeconds": 2119.885,
      "durationSeconds": 2.625
    },
    {
      "text": "소스의 완성도가 너무 높아서",
      "startSeconds": 2122.51,
      "durationSeconds": 2.076
    },
    {
      "text": "크래미한 트러플 소스가",
      "startSeconds": 2124.586,
      "durationSeconds": 1.78
    },
    {
      "text": "우엉을 탁 감싸는 그런 느낌이었습니다",
      "startSeconds": 2126.366,
      "durationSeconds": 3.64
    },
    {
      "text": "그 다음으로 이세 새우로 만든 만두가 들어간 국물이 나왔고요",
      "startSeconds": 2130.006,
      "durationSeconds": 4.2
    },
    {
      "text": "만두는 맛있었지만",
      "startSeconds": 2134.206,
      "durationSeconds": 1.45
    },
    {
      "text": "국물 같은 경우는",
      "startSeconds": 2135.656,
      "durationSeconds": 1.71
    },
    {
      "text": "역시 일본 맑은 국물 특유의 밍밍한 게 있었어요",
      "startSeconds": 2137.366,
      "durationSeconds": 4.54
    },
    {
      "text": "이건 대망의 캐비어",
      "startSeconds": 2141.906,
      "durationSeconds": 2.04
    },
    {
      "text": "별도로 계란이나 크래커 없이, 쌩으로 캐비어만 제공이 되고요",
      "startSeconds": 2143.946,
      "durationSeconds": 3.94
    },
    {
      "text": "올해 본의 아니게 여기저기서 캐비어를 많이 먹고 있는데",
      "startSeconds": 2147.886,
      "durationSeconds": 3.39
    },
    {
      "text": "생으로는 처음 받아봐요",
      "startSeconds": 2151.49,
      "durationSeconds": 1.94
    },
    {
      "text": "괜히 뭐 이거저거 올려서 맛 가리지 말고",
      "startSeconds": 2153.43,
      "durationSeconds": 2.14
    },
    {
      "text": "그냥 캐비어를 즐기라는 뜻 같습니다",
      "startSeconds": 2155.57,
      "durationSeconds": 2.342
    },
    {
      "text": "아닌가? 이거 북방조개랑 같이 먹으라고 나온 건가?",
      "startSeconds": 2157.912,
      "durationSeconds": 3.341
    },
    {
      "text": "이 다시젤리에 담긴 조개도 맛있게 먹었습니다",
      "startSeconds": 2161.253,
      "durationSeconds": 3.49
    },
    {
      "text": "이제 메인이 나와요",
      "startSeconds": 2164.896,
      "durationSeconds": 1.104
    },
    {
      "text": "생선하고 밥,",
      "startSeconds": 2166,
      "durationSeconds": 1.38
    },
    {
      "text": "그리고 국과 절임이 나옵니다",
      "startSeconds": 2167.38,
      "durationSeconds": 2.55
    },
    {
      "text": "일등석 기내식 하면",
      "startSeconds": 2170.065,
      "durationSeconds": 1.6
    },
    {
      "text": "사실 뭔가 거한 한상차림을 기대하게 되는데",
      "startSeconds": 2171.665,
      "durationSeconds": 3.06
    },
    {
      "text": "이건 살짝 소박해 보이긴 하네요",
      "startSeconds": 2174.725,
      "durationSeconds": 2.53
    },
    {
      "text": "밥에는 밤이 들어가 있고요",
      "startSeconds": 2177.255,
      "durationSeconds": 2.07
    },
    {
      "text": "이거 역시 계절에 따라서",
      "startSeconds": 2179.325,
      "durationSeconds": 1.56
    },
    {
      "text": "밥에 들어가는 재료 구성이 다르다고 합니다",
      "startSeconds": 2180.885,
      "durationSeconds": 3.05
    },
    {
      "text": "오늘의 생선조림 같은 경우는 아다마이,",
      "startSeconds": 2183.935,
      "durationSeconds": 2.83
    },
    {
      "text": "이거 옥돔이에요",
      "startSeconds": 2186.765,
      "durationSeconds": 1.41
    },
    {
      "text": "튀겨서 소스를 끼얹었습니다",
      "startSeconds": 2188.175,
      "durationSeconds": 3.1
    },
    {
      "text": "아, 사실 개인적으로 오늘 음식,",
      "startSeconds": 2191.275,
      "durationSeconds": 2.6
    },
    {
      "text": "우엉이 제일 맛있었습니다",
      "startSeconds": 2194.18,
      "durationSeconds": 2.04
    },
    {
      "text": "아, 우엉하고 캐비어",
      "startSeconds": 2196.22,
      "durationSeconds": 1.99
    },
    {
      "text": "그리고 밤이 들어간 밥도 괜찮았어요",
      "startSeconds": 2198.21,
      "durationSeconds": 3.236
    },
    {
      "text": "사실 ANA 일등석처럼",
      "startSeconds": 2201.446,
      "durationSeconds": 2.04
    },
    {
      "text": "사시미 같은 게 탑재되어 있지 않을까?",
      "startSeconds": 2203.7,
      "durationSeconds": 1.96
    },
    {
      "text": "이런 생각을 했었는데",
      "startSeconds": 2205.66,
      "durationSeconds": 1.356
    },
    {
      "text": "사시미류는 없었던 게 좀 아쉽긴 했습니다",
      "startSeconds": 2207.016,
      "durationSeconds": 3.61
    },
    {
      "text": "오늘도 여지없이",
      "startSeconds": 2210.626,
      "durationSeconds": 1.519
    },
    {
      "text": "기내식 때만 되면 나타나는 난기류를 맞이하고요",
      "startSeconds": 2212.145,
      "durationSeconds": 3.411
    },
    {
      "text": "이 쌀롱이 쏟아질 것 같아서",
      "startSeconds": 2215.556,
      "durationSeconds": 1.651
    },
    {
      "text": "그냥 다 마셔버렸습니다",
      "startSeconds": 2217.207,
      "durationSeconds": 1.78
    },
    {
      "text": "주스는 남겨놨어요",
      "startSeconds": 2218.987,
      "durationSeconds": 1.86
    },
    {
      "text": "막간을 이용해서 잔 같은 경우도 리델 제품이네요",
      "startSeconds": 2220.847,
      "durationSeconds": 4.22
    },
    {
      "text": "이 붉은 건 일본항공 시그니처 음료 스카이 타임",
      "startSeconds": 2225.067,
      "durationSeconds": 3.29
    },
    {
      "text": "남아있던 주스에 들이부어서 마셨습니다",
      "startSeconds": 2228.357,
      "durationSeconds": 2.82
    },
    {
      "text": "둘 다 포도 베이스예요",
      "startSeconds": 2231.177,
      "durationSeconds": 2.11
    },
    {
      "text": "마지막으로 디저트",
      "startSeconds": 2233.287,
      "durationSeconds": 1.82
    },
    {
      "text": "뻥튀기를 뿌린 크림치즈와 냉동포도고요",
      "startSeconds": 2235.26,
      "durationSeconds": 2.95
    },
    {
      "text": "뻥튀기 식감이 재밌습니다",
      "startSeconds": 2238.21,
      "durationSeconds": 1.606
    },
    {
      "text": "맛이 없을 수가 없는 조합이에요",
      "startSeconds": 2239.816,
      "durationSeconds": 2.88
    },
    {
      "text": "녹차를 홀짝거리면서 정규기내식을 마무리했습니다",
      "startSeconds": 2242.696,
      "durationSeconds": 4.09
    },
    {
      "text": "일본항공 일등석 기내식",
      "startSeconds": 2246.786,
      "durationSeconds": 2.2
    },
    {
      "text": "이게 뭐랄까",
      "startSeconds": 2249.2,
      "durationSeconds": 0.87
    },
    {
      "text": "엄청 화려하진 않은 것 같아요",
      "startSeconds": 2250.07,
      "durationSeconds": 2.54
    },
    {
      "text": "접시수는 드럽게 많은데",
      "startSeconds": 2252.61,
      "durationSeconds": 1.997
    },
    {
      "text": "곰곰이 생각해보면 양도 많지 않았고요",
      "startSeconds": 2254.607,
      "durationSeconds": 3.05
    },
    {
      "text": "그냥 제철재료 가지고",
      "startSeconds": 2257.657,
      "durationSeconds": 1.613
    },
    {
      "text": "양질의 음식으로 대접받은 느낌이 있었습니다",
      "startSeconds": 2259.27,
      "durationSeconds": 3.016
    },
    {
      "text": "요거는 마무리에서 한 번 더 솔직하게 이야기해볼게요",
      "startSeconds": 2262.286,
      "durationSeconds": 4.12
    },
    {
      "text": "기내식을 다 먹고 나니까",
      "startSeconds": 2266.65,
      "durationSeconds": 1.4
    },
    {
      "text": "러시아 캄차카 반도를 지나고 있습니다",
      "startSeconds": 2268.05,
      "durationSeconds": 2.58
    },
    {
      "text": "이 캄차카는 러시아 땅이지만",
      "startSeconds": 2270.63,
      "durationSeconds": 1.97
    },
    {
      "text": "사실 그 옆에 있는 공역을 지나고 있었어요",
      "startSeconds": 2272.6,
      "durationSeconds": 3.43
    },
    {
      "text": "이제 자야겠습니다",
      "startSeconds": 2276.03,
      "durationSeconds": 2.27
    },
    {
      "text": "승무원이 이불을 깔아주는 동안",
      "startSeconds": 2278.3,
      "durationSeconds": 1.87
    },
    {
      "text": "화장실을 한 번 더 다녀오고요",
      "startSeconds": 2280.17,
      "durationSeconds": 2.11
    },
    {
      "text": "이렇게 완성된 오늘 침실",
      "startSeconds": 2282.28,
      "durationSeconds": 2.027
    },
    {
      "text": "사실 여기",
      "startSeconds": 2284.307,
      "durationSeconds": 1.107
    },
    {
      "text": "이제부터 시트라기보다는 공간으로 봐야 될 것 같아요",
      "startSeconds": 2285.414,
      "durationSeconds": 3.992
    },
    {
      "text": "의자가 침대로 완전히 펼쳐지니까",
      "startSeconds": 2289.406,
      "durationSeconds": 2.41
    },
    {
      "text": "사실 이게 의자에서 시작해서 변형된 공간이라기보다는",
      "startSeconds": 2292,
      "durationSeconds": 4.06
    },
    {
      "text": "애초부터 다다미 같은 공간에 눕는 걸 염두에 두고 만든",
      "startSeconds": 2296.06,
      "durationSeconds": 3.84
    },
    {
      "text": "그런 느낌이 듭니다",
      "startSeconds": 2299.9,
      "durationSeconds": 2.03
    },
    {
      "text": "여유 있는 길이와 더불어",
      "startSeconds": 2301.93,
      "durationSeconds": 1.37
    },
    {
      "text": "이 발쪽이 막히는 느낌",
      "startSeconds": 2303.3,
      "durationSeconds": 1.46
    },
    {
      "text": "당연히 없고요",
      "startSeconds": 2304.76,
      "durationSeconds": 1.35
    },
    {
      "text": "사실 기내선반이 없는 것도 체감이 큽니다",
      "startSeconds": 2306.11,
      "durationSeconds": 3.33
    },
    {
      "text": "시야 위를 막는 요소가 없다 보니까",
      "startSeconds": 2309.44,
      "durationSeconds": 2.31
    },
    {
      "text": "전체적으로는 공간이 확 트여있고 시원시원해요",
      "startSeconds": 2311.75,
      "durationSeconds": 3.77
    },
    {
      "text": "이건 실제로 누워보면",
      "startSeconds": 2315.52,
      "durationSeconds": 1.51
    },
    {
      "text": "생각보다 큰 차이가 납니다",
      "startSeconds": 2317.03,
      "durationSeconds": 2.04
    },
    {
      "text": "그리고 문까지 또 닫으니까",
      "startSeconds": 2319.07,
      "durationSeconds": 1.76
    },
    {
      "text": "분위기가 확 바뀝니다",
      "startSeconds": 2320.83,
      "durationSeconds": 2.08
    },
    {
      "text": "원래부터 조용했던 공간이",
      "startSeconds": 2322.91,
      "durationSeconds": 1.83
    },
    {
      "text": "갑자기 아늑한 개인실로 바뀝니다",
      "startSeconds": 2324.74,
      "durationSeconds": 2.78
    },
    {
      "text": "모니터까지 크다 보니까",
      "startSeconds": 2327.52,
      "durationSeconds": 1.66
    },
    {
      "text": "정말 방같아요!",
      "startSeconds": 2329.18,
      "durationSeconds": 1.655
    },
    {
      "text": "공간이 넓은 장점 때문에",
      "startSeconds": 2330.835,
      "durationSeconds": 1.74
    },
    {
      "text": "옆으로도 이렇게 누워볼 수도 있고요",
      "startSeconds": 2332.575,
      "durationSeconds": 2.48
    },
    {
      "text": "정자세로 누웠을 때 팔을 대자로 펼쳐도",
      "startSeconds": 2335.055,
      "durationSeconds": 2.57
    },
    {
      "text": "내 방에 있는 것처럼",
      "startSeconds": 2337.625,
      "durationSeconds": 1.543
    },
    {
      "text": "편안함이 좀 있습니다",
      "startSeconds": 2339.168,
      "durationSeconds": 1.817
    },
    {
      "text": "오토만 공간 당연히 넉넉하고요",
      "startSeconds": 2340.985,
      "durationSeconds": 2.54
    },
    {
      "text": "아 이 안락함이 너무 좋습니다",
      "startSeconds": 2343.525,
      "durationSeconds": 3.12
    },
    {
      "text": "사실 일등석의 가장 큰 복지는",
      "startSeconds": 2346.95,
      "durationSeconds": 2.42
    },
    {
      "text": "이렇게 다리 공간이 위로 뻥 뚫린 공간감이에요",
      "startSeconds": 2349.37,
      "durationSeconds": 3.076
    },
    {
      "text": "발에 걸리는 게 없으니까",
      "startSeconds": 2352.446,
      "durationSeconds": 1.53
    },
    {
      "text": "옆으로 눕든 대자로 눕든 간섭이 전혀 없습니다",
      "startSeconds": 2353.976,
      "durationSeconds": 4.344
    },
    {
      "text": "다시 한번 이 공간감 미쳤습니다 (일등석의 기본 패시브 공간)",
      "startSeconds": 2358.32,
      "durationSeconds": 2.983
    },
    {
      "text": "매트리스 같은 경우는",
      "startSeconds": 2361.303,
      "durationSeconds": 1.877
    },
    {
      "text": "에어위브라는 일본 프리미엄 침구 브랜드를 사용하고 있었어요",
      "startSeconds": 2363.18,
      "durationSeconds": 3.644
    },
    {
      "text": "사실 승무원이 이불 깔아줄 때",
      "startSeconds": 2366.824,
      "durationSeconds": 2
    },
    {
      "text": "이 매트리스 딱딱한 하드로 할지, 푹신한 소프트로 할지 물어보는데",
      "startSeconds": 2368.824,
      "durationSeconds": 4.341
    },
    {
      "text": "저는 소프트, 소프트로 택했습니다",
      "startSeconds": 2373.165,
      "durationSeconds": 2.75
    },
    {
      "text": "이게 뒤집으면 푹신함이 바뀌는 양면이래요",
      "startSeconds": 2375.915,
      "durationSeconds": 3.267
    },
    {
      "text": "베개도 같은 브랜드인데요",
      "startSeconds": 2379.182,
      "durationSeconds": 1.843
    },
    {
      "text": "이게 미쳤습니다",
      "startSeconds": 2381.025,
      "durationSeconds": 1.61
    },
    {
      "text": "메모리폼은 아닌데",
      "startSeconds": 2382.635,
      "durationSeconds": 1.36
    },
    {
      "text": "탄성이 이게 미쳤어요",
      "startSeconds": 2383.995,
      "durationSeconds": 2.01
    },
    {
      "text": "안에 그물 같은 게 엄청 들어가 있다고 합니다",
      "startSeconds": 2386.005,
      "durationSeconds": 2.841
    },
    {
      "text": "야 이거 말 나온 김에 하나 사야겠다 이거",
      "startSeconds": 2388.846,
      "durationSeconds": 2.284
    },
    {
      "text": "한 30만원 정도 하더라고요",
      "startSeconds": 2391.13,
      "durationSeconds": 2.386
    },
    {
      "text": "사실 호텔에서 자보고",
      "startSeconds": 2393.73,
      "durationSeconds": 1.71
    },
    {
      "text": "그 침구가 맘에 들어서 사는 경우는 많은데",
      "startSeconds": 2395.44,
      "durationSeconds": 2.837
    },
    {
      "text": "비행기 침구를 알아보는 건 또 처음이네요",
      "startSeconds": 2398.277,
      "durationSeconds": 3.219
    },
    {
      "text": "그만큼 이 일본항공이 비행 중 수면에 진심인 것 같기도 합니다",
      "startSeconds": 2401.496,
      "durationSeconds": 4.7
    },
    {
      "text": "사실 베개가 짱이고",
      "startSeconds": 2406.44,
      "durationSeconds": 1.45
    },
    {
      "text": "쿠션은 그냥 그랬어요",
      "startSeconds": 2407.89,
      "durationSeconds": 2.014
    },
    {
      "text": "이제 이 넓은 공간에서 숙면을 취해보겠습니다",
      "startSeconds": 2409.904,
      "durationSeconds": 3.98
    },
    {
      "text": "오늘 비행시간 12시간은 일등석을 즐기기엔",
      "startSeconds": 2413.884,
      "durationSeconds": 3.49
    },
    {
      "text": "살짝 아쉬운 시간이에요",
      "startSeconds": 2417.374,
      "durationSeconds": 2.18
    },
    {
      "text": "한 15시간은 타야 좋을 것 같은데",
      "startSeconds": 2419.554,
      "durationSeconds": 2.869
    },
    {
      "text": "뉴욕까지 4시간 남았습니다",
      "startSeconds": 2422.423,
      "durationSeconds": 2.62
    },
    {
      "text": "밖은 해가 중천이고요",
      "startSeconds": 2425.287,
      "durationSeconds": 1.76
    },
    {
      "text": "출발할 땐 밤이라 못 담았던 엔진과 날개를 찍어봤어요",
      "startSeconds": 2427.047,
      "durationSeconds": 4.357
    },
    {
      "text": "그리고 이 항공기에는 카메라가 달려있어서",
      "startSeconds": 2431.404,
      "durationSeconds": 2.99
    },
    {
      "text": "후방샷으로 이렇게 항공기 전체 모습을 담아보고요",
      "startSeconds": 2434.394,
      "durationSeconds": 3.45
    },
    {
      "text": "카메라가 쓰잘떼기 없는 기능 같긴 한데",
      "startSeconds": 2437.844,
      "durationSeconds": 2.46
    },
    {
      "text": "또 이게 없으면 아쉽고 그렇습니다",
      "startSeconds": 2440.304,
      "durationSeconds": 3.14
    },
    {
      "text": "자고 일어났으니까",
      "startSeconds": 2443.444,
      "durationSeconds": 1.496
    },
    {
      "text": "스카이 타임하고 커피로 정신을 차리고요",
      "startSeconds": 2444.94,
      "durationSeconds": 2.746
    },
    {
      "text": "두 번째 식사 한번 해볼게요",
      "startSeconds": 2447.686,
      "durationSeconds": 2.23
    },
    {
      "text": "이건 아까처럼 시간에 맞춰주는 게 아니고",
      "startSeconds": 2449.916,
      "durationSeconds": 2.28
    },
    {
      "text": "직접 주문을 해야 돼요",
      "startSeconds": 2452.196,
      "durationSeconds": 1.65
    },
    {
      "text": "주문을 못하시면 그냥 스킵하고 넘어갑니다 (=안줌)",
      "startSeconds": 2454,
      "durationSeconds": 3.626
    },
    {
      "text": "메뉴들은 단품으로 준비가 돼 있는데요",
      "startSeconds": 2457.626,
      "durationSeconds": 2.52
    },
    {
      "text": "오른쪽 후미코 아줌마의 플레이트는",
      "startSeconds": 2460.36,
      "durationSeconds": 2.107
    },
    {
      "text": "한상차림으로 준비가 된다고 합니다",
      "startSeconds": 2462.467,
      "durationSeconds": 2.7
    },
    {
      "text": "여기 있는 여러 메뉴 중에",
      "startSeconds": 2465.167,
      "durationSeconds": 1.783
    },
    {
      "text": "저는 꼬치구이 모듬",
      "startSeconds": 2466.95,
      "durationSeconds": 1.36
    },
    {
      "text": "이거 먼저 시켰어요",
      "startSeconds": 2468.31,
      "durationSeconds": 1.73
    },
    {
      "text": "정갈하게 3개가 나란히 담겨져 나왔습니다",
      "startSeconds": 2470.04,
      "durationSeconds": 3.4
    },
    {
      "text": "첫 번째 건 네기마 소금구이",
      "startSeconds": 2473.44,
      "durationSeconds": 2.136
    },
    {
      "text": "파 랑 닭고기가 꼽혀있는",
      "startSeconds": 2475.576,
      "durationSeconds": 2.212
    },
    {
      "text": "구운 파향",
      "startSeconds": 2477.788,
      "durationSeconds": 1.262
    },
    {
      "text": "이거 끝내주고요",
      "startSeconds": 2479.05,
      "durationSeconds": 1.06
    },
    {
      "text": "닭고기랑 같이 맛있었습니다",
      "startSeconds": 2480.11,
      "durationSeconds": 1.956
    },
    {
      "text": "사실 이거 전철역 앞에 파는 닭꼬치를",
      "startSeconds": 2482.066,
      "durationSeconds": 2.61
    },
    {
      "text": "하늘에서 먹는 그런 기분이에요",
      "startSeconds": 2484.676,
      "durationSeconds": 2.69
    },
    {
      "text": "가운데 건 소세지 같은데",
      "startSeconds": 2487.366,
      "durationSeconds": 1.694
    },
    {
      "text": "요건 닭고기 완자고요",
      "startSeconds": 2489.06,
      "durationSeconds": 1.7
    },
    {
      "text": "이것도 역시 적당히 불에 그을려진",
      "startSeconds": 2490.76,
      "durationSeconds": 2.42
    },
    {
      "text": "맛있는 닭고기 소세지 고런 느낌이었습니다",
      "startSeconds": 2493.18,
      "durationSeconds": 3.51
    },
    {
      "text": "계란말이는 뭐 그냥 계란말이네요",
      "startSeconds": 2496.69,
      "durationSeconds": 2.88
    },
    {
      "text": "그리고 일본항공 일등석의 시그니처",
      "startSeconds": 2499.57,
      "durationSeconds": 2.477
    },
    {
      "text": "산겐돈 등심, 가츠산도입니다",
      "startSeconds": 2502.047,
      "durationSeconds": 3.022
    },
    {
      "text": "산겐돈은 돼지 품종이고요",
      "startSeconds": 2505.069,
      "durationSeconds": 2.368
    },
    {
      "text": "이게 두툼한데",
      "startSeconds": 2507.62,
      "durationSeconds": 1.3
    },
    {
      "text": "부드러운 돈가스 샌드위치",
      "startSeconds": 2508.92,
      "durationSeconds": 2.39
    },
    {
      "text": "포만감이 좋습니다",
      "startSeconds": 2511.31,
      "durationSeconds": 1.92
    },
    {
      "text": "사실 저 더 먹을 수 있었는데",
      "startSeconds": 2513.23,
      "durationSeconds": 1.94
    },
    {
      "text": "가츠산도에서 배가 완전히 차오르더라고요",
      "startSeconds": 2515.17,
      "durationSeconds": 3.33
    },
    {
      "text": "그리고 에그 샌드위치는? 그냥 그랬다!",
      "startSeconds": 2518.5,
      "durationSeconds": 3.175
    },
    {
      "text": "이거는 밤하고 바닐라가 들어간 포타주입니다",
      "startSeconds": 2521.675,
      "durationSeconds": 3.175
    },
    {
      "text": "발사믹이 살짝 뿌려져 있어요",
      "startSeconds": 2524.85,
      "durationSeconds": 3.227
    },
    {
      "text": "그리고 식사류 중엔 라멘하고 카레,",
      "startSeconds": 2528.077,
      "durationSeconds": 2.716
    },
    {
      "text": "그 다음에 도미 연어알 덮밥이 있었는데요",
      "startSeconds": 2530.793,
      "durationSeconds": 2.391
    },
    {
      "text": "오스스메!",
      "startSeconds": 2533.184,
      "durationSeconds": 1.146
    },
    {
      "text": "추천 메뉴가 도미 연어알 덮밥이라서",
      "startSeconds": 2534.33,
      "durationSeconds": 2.174
    },
    {
      "text": "이걸 시켜봤습니다",
      "startSeconds": 2536.504,
      "durationSeconds": 2.01
    },
    {
      "text": "밥과 함께 이렇게 도미가 다 발려져 있고요",
      "startSeconds": 2538.85,
      "durationSeconds": 3.04
    },
    {
      "text": "그 위로 연어알과 김이 뿌려져 있는 비주얼",
      "startSeconds": 2541.89,
      "durationSeconds": 3.42
    },
    {
      "text": "일단 비비지 않고, 그냥 떠서 먹어봤는데",
      "startSeconds": 2545.31,
      "durationSeconds": 2.845
    },
    {
      "text": "도미살이 퍽퍽한 게 하나도 없습니다",
      "startSeconds": 2548.155,
      "durationSeconds": 2.93
    },
    {
      "text": "밥알 하나하나가 맛있고요",
      "startSeconds": 2551.085,
      "durationSeconds": 1.86
    },
    {
      "text": "톡톡 터지는 연어알이랑 궁합이 미쳤습니다",
      "startSeconds": 2552.945,
      "durationSeconds": 3.68
    },
    {
      "text": "참고로 이번 겨울 시즌엔",
      "startSeconds": 2556.625,
      "durationSeconds": 1.907
    },
    {
      "text": "도미 덮밥 대신에",
      "startSeconds": 2558.532,
      "durationSeconds": 1.673
    },
    {
      "text": "노토규 스키야키 덮밥이 탑재되어 있습니다",
      "startSeconds": 2560.205,
      "durationSeconds": 3.45
    },
    {
      "text": "마지막으로 디저트의 순서고요",
      "startSeconds": 2563.655,
      "durationSeconds": 2.37
    },
    {
      "text": "단호박 몽블랑, 모찌, 초콜릿",
      "startSeconds": 2566.025,
      "durationSeconds": 3.65
    },
    {
      "text": "일본이 또 몽블랑을 잘해요",
      "startSeconds": 2569.98,
      "durationSeconds": 2.11
    },
    {
      "text": "시부야 가면 몽블랑 잘하는 집 있는데",
      "startSeconds": 2572.09,
      "durationSeconds": 2.18
    },
    {
      "text": "거기 꽤 맛있습니다",
      "startSeconds": 2574.27,
      "durationSeconds": 1.867
    },
    {
      "text": "그리고 이 모찌 같은 경우는",
      "startSeconds": 2576.137,
      "durationSeconds": 1.509
    },
    {
      "text": "엄청 귀여운 재질인데",
      "startSeconds": 2577.646,
      "durationSeconds": 1.904
    },
    {
      "text": "사케가 들어간 사케 다이후쿠예요",
      "startSeconds": 2579.55,
      "durationSeconds": 2.64
    },
    {
      "text": "술맛 나는 찹쌀떡",
      "startSeconds": 2582.19,
      "durationSeconds": 1.655
    },
    {
      "text": "다행히 취하지는 않았습니다",
      "startSeconds": 2583.845,
      "durationSeconds": 2.7
    },
    {
      "text": "뒤이어 나온 과일들",
      "startSeconds": 2586.545,
      "durationSeconds": 2.065
    },
    {
      "text": "멜론이 유바리 멜론이 아니라서 아쉽긴 합니다",
      "startSeconds": 2588.61,
      "durationSeconds": 4.12
    },
    {
      "text": "유바리 멜론이 또 여름이 제철이라서",
      "startSeconds": 2592.73,
      "durationSeconds": 2.3
    },
    {
      "text": "가을부터는 씨가 마른대요",
      "startSeconds": 2595.03,
      "durationSeconds": 2.475
    },
    {
      "text": "이렇게 두 번째 식사도 모두 마쳤습니다",
      "startSeconds": 2597.505,
      "durationSeconds": 3.57
    },
    {
      "text": "개인적으로 드는 생각은",
      "startSeconds": 2601.075,
      "durationSeconds": 1.82
    },
    {
      "text": "아 라운지에서 좀 덜 먹고 기내식을 다 먹으면서 보여드릴걸",
      "startSeconds": 2602.895,
      "durationSeconds": 3.77
    },
    {
      "text": "이런 후회가 좀 많이 듭니다",
      "startSeconds": 2606.665,
      "durationSeconds": 2.21
    },
    {
      "text": "다음번 탑승 전략은 이렇게 짜야겠어요",
      "startSeconds": 2608.875,
      "durationSeconds": 2.95
    },
    {
      "text": "제가 런던행은 또 무조건 탈 겁니다",
      "startSeconds": 2611.825,
      "durationSeconds": 2.52
    },
    {
      "text": "뉴욕까지 도착 시간이 얼마 안 남았기 때문에",
      "startSeconds": 2614.925,
      "durationSeconds": 2.52
    },
    {
      "text": "계속 누워 있었어요",
      "startSeconds": 2617.445,
      "durationSeconds": 2.074
    },
    {
      "text": "아쉬운 마음에 잠이 잘 안 오더라고요",
      "startSeconds": 2619.519,
      "durationSeconds": 2.98
    },
    {
      "text": "몸을 좀 깨우기 위해서",
      "startSeconds": 2623.14,
      "durationSeconds": 1.45
    },
    {
      "text": "스트레칭도 좀 해보고요",
      "startSeconds": 2624.59,
      "durationSeconds": 2.06
    },
    {
      "text": "제가 군대 때 그 유격을 운 좋게 다 쨌어요ㅋㅋ",
      "startSeconds": 2626.65,
      "durationSeconds": 2.64
    },
    {
      "text": "그래서 PT 8번 좀 해보려고 했는데",
      "startSeconds": 2629.29,
      "durationSeconds": 2.762
    },
    {
      "text": "이게 아니었네요",
      "startSeconds": 2632.052,
      "durationSeconds": 1.47
    },
    {
      "text": "사실 전역한 지는 꽤 됐는데",
      "startSeconds": 2633.736,
      "durationSeconds": 2.404
    },
    {
      "text": "요즘도 군대 끌려가는 꿈을 꿉니다",
      "startSeconds": 2636.14,
      "durationSeconds": 3.54
    },
    {
      "text": "뻘소리는 그만하고",
      "startSeconds": 2639.68,
      "durationSeconds": 1.42
    },
    {
      "text": "뉴욕에 거의 다 와가기 때문에",
      "startSeconds": 2641.1,
      "durationSeconds": 1.75
    },
    {
      "text": "자리를 정리해야 됩니다",
      "startSeconds": 2642.85,
      "durationSeconds": 2.14
    },
    {
      "text": "제일 아쉬운 순간이에요",
      "startSeconds": 2644.99,
      "durationSeconds": 1.99
    },
    {
      "text": "누워있던 공간을 다시 한번 담아봤습니다",
      "startSeconds": 2646.98,
      "durationSeconds": 3.45
    },
    {
      "text": "개인적인 결론부터 한번 박고 가겠습니다!",
      "startSeconds": 2650.827,
      "durationSeconds": 2.898
    },
    {
      "text": "침대 자체,",
      "startSeconds": 2653.725,
      "durationSeconds": 1.135
    },
    {
      "text": "그냥 침대만 본다면",
      "startSeconds": 2654.86,
      "durationSeconds": 1.636
    },
    {
      "text": "일본항공의 일등석이",
      "startSeconds": 2656.496,
      "durationSeconds": 1.75
    },
    {
      "text": "에티하드나 싱가포르 항공보다 한 수 위인 것 같습니다",
      "startSeconds": 2658.246,
      "durationSeconds": 4.05
    },
    {
      "text": "일단 침대 면적에서 둘 다 압살하고요",
      "startSeconds": 2662.296,
      "durationSeconds": 3.12
    },
    {
      "text": "싱가포르 스위트? 그거",
      "startSeconds": 2665.416,
      "durationSeconds": 1.98
    },
    {
      "text": "방은 운동장만 한데",
      "startSeconds": 2667.396,
      "durationSeconds": 1.64
    },
    {
      "text": "침대는 벽에서 꺼내가지고 펴주는 방식이라서",
      "startSeconds": 2669.036,
      "durationSeconds": 3.39
    },
    {
      "text": "묘하게 좋은 방 놔두고",
      "startSeconds": 2672.426,
      "durationSeconds": 1.67
    },
    {
      "text": "야전 침대를 펴는 느낌이고요",
      "startSeconds": 2674.096,
      "durationSeconds": 2.807
    },
    {
      "text": "또 뒤척이다가 떨어질 것 같기도 하고",
      "startSeconds": 2676.903,
      "durationSeconds": 3.03
    },
    {
      "text": "에티하드도 좋긴 해요",
      "startSeconds": 2679.933,
      "durationSeconds": 1.757
    },
    {
      "text": "에티하드도 좋긴 한데",
      "startSeconds": 2681.69,
      "durationSeconds": 1.77
    },
    {
      "text": "이 무식한 일본항공의 침대 면적은 못 따라오는 것 같습니다",
      "startSeconds": 2683.46,
      "durationSeconds": 4.22
    },
    {
      "text": "이 침대 자체만 놓고 보면 그래요",
      "startSeconds": 2687.68,
      "durationSeconds": 2.286
    },
    {
      "text": "사실 뭐든 최신이 좋은 건 어쩔 수가 없는 것 같아요",
      "startSeconds": 2689.966,
      "durationSeconds": 4.13
    },
    {
      "text": "아 근데 큰일 났습니다!",
      "startSeconds": 2694.096,
      "durationSeconds": 1.88
    },
    {
      "text": "1시간 25분 남았어요!!",
      "startSeconds": 2696.19,
      "durationSeconds": 2.21
    },
    {
      "text": "뭐라도 더 먹어야 되는데...",
      "startSeconds": 2698.4,
      "durationSeconds": 1.856
    },
    {
      "text": "커피와 초콜릿을 가져다 주셨네요",
      "startSeconds": 2700.256,
      "durationSeconds": 2.38
    },
    {
      "text": "사실 일등석에서 초콜릿 같은 거 주면",
      "startSeconds": 2702.85,
      "durationSeconds": 2.81
    },
    {
      "text": "진짜 마지막입니다",
      "startSeconds": 2705.66,
      "durationSeconds": 1.88
    },
    {
      "text": "시트를 바로 정리하겠습니다",
      "startSeconds": 2707.54,
      "durationSeconds": 2.25
    },
    {
      "text": "사실 승무원이 다 알아서 해주셔서",
      "startSeconds": 2709.79,
      "durationSeconds": 1.84
    },
    {
      "text": "편하긴 해요",
      "startSeconds": 2711.63,
      "durationSeconds": 1.63
    },
    {
      "text": "착륙이 이제 42분 남았으니까",
      "startSeconds": 2713.26,
      "durationSeconds": 2.244
    },
    {
      "text": "내내 닫아놨던 도어도 열고요",
      "startSeconds": 2715.504,
      "durationSeconds": 2.42
    },
    {
      "text": "항공기 아래로 맨하튼이 한눈에 들어옵니다",
      "startSeconds": 2718,
      "durationSeconds": 3.21
    },
    {
      "text": "이렇게 맨하튼을 관통하는 것도 대박이네요",
      "startSeconds": 2721.21,
      "durationSeconds": 3.78
    },
    {
      "text": "그리고 뉴욕 호텔 리뷰도 빠르게 업로드해보겠습니다",
      "startSeconds": 2724.99,
      "durationSeconds": 3.97
    },
    {
      "text": "제가 2026년에는 항공은 항공대로 쭉 업로드를 할 거고요",
      "startSeconds": 2728.96,
      "durationSeconds": 4.6
    },
    {
      "text": "그리고 이제 호텔하고, 여행 정보도 접수하러",
      "startSeconds": 2733.56,
      "durationSeconds": 2.597
    },
    {
      "text": "손놈이 움직여 볼 겁니다",
      "startSeconds": 2736.157,
      "durationSeconds": 2.928
    },
    {
      "text": "JFK 공항으로 슬슬 접근하고 있고요",
      "startSeconds": 2739.085,
      "durationSeconds": 3.555
    },
    {
      "text": "개인적으로 역대 최고라고 생각하는",
      "startSeconds": 2742.64,
      "durationSeconds": 2.24
    },
    {
      "text": "이 윙렛의 도장",
      "startSeconds": 2744.88,
      "durationSeconds": 1.83
    },
    {
      "text": "2위가 이제 아시아나이긴 한데",
      "startSeconds": 2746.71,
      "durationSeconds": 2.1
    },
    {
      "text": "그 애는 이제 올해 끝이고",
      "startSeconds": 2748.81,
      "durationSeconds": 2.26
    },
    {
      "text": "아 근데 일본항공은",
      "startSeconds": 2751.07,
      "durationSeconds": 1.436
    },
    {
      "text": "그냥 이거를 꼬리도장으로 해도 예쁠 것 같습니다",
      "startSeconds": 2752.506,
      "durationSeconds": 3.98
    },
    {
      "text": "자 이제 항공기 약 12시간을 날아서",
      "startSeconds": 2756.486,
      "durationSeconds": 3.36
    },
    {
      "text": "JFK 공항에 착륙하고 있습니다",
      "startSeconds": 2760.06,
      "durationSeconds": 2.96
    },
    {
      "text": "그림자가 또 멋있게 잡혔네요",
      "startSeconds": 2763.02,
      "durationSeconds": 2.43
    },
    {
      "text": "영상을 찍는 입장에서",
      "startSeconds": 2765.45,
      "durationSeconds": 1.77
    },
    {
      "text": "이런 그림이 나오면 기분이 좋습니다",
      "startSeconds": 2767.22,
      "durationSeconds": 2.98
    },
    {
      "text": "뉴욕 JFK 공항",
      "startSeconds": 2770.2,
      "durationSeconds": 2.39
    },
    {
      "text": "제가 알게 모르게 하반기만 되면",
      "startSeconds": 2772.59,
      "durationSeconds": 2.63
    },
    {
      "text": "뉴욕에 오는 그런 징크스가 있네요",
      "startSeconds": 2775.22,
      "durationSeconds": 2.74
    },
    {
      "text": "징크스는 아니고",
      "startSeconds": 2777.96,
      "durationSeconds": 0.87
    },
    {
      "text": "그냥 그런 법칙이 있습니다",
      "startSeconds": 2778.83,
      "durationSeconds": 2.23
    },
    {
      "text": "그리고 항공기 무사히 착륙을 마쳤습니다",
      "startSeconds": 2781.06,
      "durationSeconds": 3.61
    },
    {
      "text": "10,876km를 날아왔네요",
      "startSeconds": 2784.67,
      "durationSeconds": 3.1
    },
    {
      "text": "한국과의 시차는 13시간이 나고요",
      "startSeconds": 2787.77,
      "durationSeconds": 3.38
    },
    {
      "text": "김포에서 새벽부터 출발해서",
      "startSeconds": 2791.15,
      "durationSeconds": 2.14
    },
    {
      "text": "하네다에서 긴 시간 환승을 하고 왔는데도",
      "startSeconds": 2793.29,
      "durationSeconds": 2.71
    },
    {
      "text": "시차 덕분에 놀랍게도 같은 날입니다",
      "startSeconds": 2796,
      "durationSeconds": 3.36
    },
    {
      "text": "근데 돌아갈 때는, 그만큼 까먹어요",
      "startSeconds": 2799.62,
      "durationSeconds": 3.217
    },
    {
      "text": "델타항공의 본진 JFK",
      "startSeconds": 2802.837,
      "durationSeconds": 2.43
    },
    {
      "text": "델타의 항공기들이 도열에 있고요",
      "startSeconds": 2805.267,
      "durationSeconds": 2.229
    },
    {
      "text": "젯블루 뒤로 뉴욕의 마천루가 보입니다",
      "startSeconds": 2807.496,
      "durationSeconds": 3.68
    },
    {
      "text": "일본항공이 원월드 항공사잖아요",
      "startSeconds": 2811.39,
      "durationSeconds": 2.56
    },
    {
      "text": "그래서 원월드가 쓰고 있는 8터미널로 주기하러 갑니다",
      "startSeconds": 2813.95,
      "durationSeconds": 4.315
    },
    {
      "text": "예전엔 1터미널을 썼었는데요",
      "startSeconds": 2818.265,
      "durationSeconds": 2.1
    },
    {
      "text": "23년부터 8터미널로 옮겨왔어요",
      "startSeconds": 2820.365,
      "durationSeconds": 3.13
    },
    {
      "text": "원월드~, 카타르항공, 영국항공, 아메리칸이 보입니다",
      "startSeconds": 2823.495,
      "durationSeconds": 4.89
    },
    {
      "text": "그리고 이제 로얄 요르단항공 옆에",
      "startSeconds": 2828.385,
      "durationSeconds": 2.84
    },
    {
      "text": "일본항공 A350-1000 주기를 마쳤습니다",
      "startSeconds": 2831.225,
      "durationSeconds": 4.204
    },
    {
      "text": "(띵~)",
      "startSeconds": 2835.887,
      "durationSeconds": 0.925
    },
    {
      "text": "벨트 해제음이 울리고, 이제 일어나 볼게요",
      "startSeconds": 2837.26,
      "durationSeconds": 3.174
    },
    {
      "text": "아쉽습니다 아쉽고 아쉬워요",
      "startSeconds": 2840.434,
      "durationSeconds": 3.859
    },
    {
      "text": "내리기 전에 오늘 뒹굴거렸던 제 좌석",
      "startSeconds": 2844.293,
      "durationSeconds": 2.883
    },
    {
      "text": "이거 한 번 더 살펴보고요",
      "startSeconds": 2847.176,
      "durationSeconds": 2.01
    },
    {
      "text": "이게 좌석 파티션이 엄청 높아서",
      "startSeconds": 2849.186,
      "durationSeconds": 2.36
    },
    {
      "text": "정말로 이거 누가 탔는지",
      "startSeconds": 2851.79,
      "durationSeconds": 1.93
    },
    {
      "text": "아예 파악조차 어려웠습니다",
      "startSeconds": 2853.72,
      "durationSeconds": 2.6
    },
    {
      "text": "앞으로의 일등석은 이렇게 프라이빗함이 강조되는 부분으로 가는 게 확실한 것 같습니다",
      "startSeconds": 2856.32,
      "durationSeconds": 5.815
    },
    {
      "text": "자, 그럼 하기하도록 하겠습니다",
      "startSeconds": 2862.135,
      "durationSeconds": 2.7
    },
    {
      "text": "황홀한 경험이었어요",
      "startSeconds": 2864.835,
      "durationSeconds": 1.87
    },
    {
      "text": "12시간 비행 정말 짧게 느껴졌습니다",
      "startSeconds": 2866.705,
      "durationSeconds": 2.976
    },
    {
      "text": "오늘 일본항공 최신 일등석 후기를 보셨는데요",
      "startSeconds": 2869.681,
      "durationSeconds": 4.06
    },
    {
      "text": "가성비로는 사실 아멕스 MR 마일리지 털어서 타면",
      "startSeconds": 2873.924,
      "durationSeconds": 3.58
    },
    {
      "text": "혜자 그 자체입니다",
      "startSeconds": 2877.504,
      "durationSeconds": 2.23
    },
    {
      "text": "제가 델타원을 타느라",
      "startSeconds": 2880.1,
      "durationSeconds": 1.39
    },
    {
      "text": "13만마일 정도 쏟아부었는데 ! (13만~~~~)",
      "startSeconds": 2881.49,
      "durationSeconds": 1.825
    },
    {
      "text": "그냥 캐세이로 일본항공 타세요 일본항공",
      "startSeconds": 2883.315,
      "durationSeconds": 3.13
    },
    {
      "text": "그리고 대망의 하드웨어",
      "startSeconds": 2886.445,
      "durationSeconds": 1.83
    },
    {
      "text": "솔직히 제가 그동안은",
      "startSeconds": 2888.275,
      "durationSeconds": 1.737
    },
    {
      "text": "일등석은 에티하드 아파트먼트가 짱이다!",
      "startSeconds": 2890.012,
      "durationSeconds": 2.803
    },
    {
      "text": "싱가포르 항공 스위트가 넘사벽이다",
      "startSeconds": 2893.12,
      "durationSeconds": 2.115
    },
    {
      "text": "이런 소리를 많이 했었는데요",
      "startSeconds": 2895.235,
      "durationSeconds": 1.97
    },
    {
      "text": "단독 좌석 기준으로 봤을 땐",
      "startSeconds": 2897.205,
      "durationSeconds": 2.292
    },
    {
      "text": "이게 1-1 배열이 아님에도 불구하고",
      "startSeconds": 2899.497,
      "durationSeconds": 2.537
    },
    {
      "text": "일본항공 일등석이 개인적으로는 제일 괜찮았던 것 같아요",
      "startSeconds": 2902.034,
      "durationSeconds": 4.93
    },
    {
      "text": "에티하드 아파트먼트 같은 경우는",
      "startSeconds": 2906.964,
      "durationSeconds": 2.75
    },
    {
      "text": "분위기 괜찮은 중동 부자 사무실 같은 느낌",
      "startSeconds": 2909.714,
      "durationSeconds": 3.13
    },
    {
      "text": "그 다음에 싱가포르 항공은",
      "startSeconds": 2913.18,
      "durationSeconds": 1.987
    },
    {
      "text": "회장님 집무실 같은 느낌",
      "startSeconds": 2915.167,
      "durationSeconds": 1.946
    },
    {
      "text": "근데 이 일본항공은 앞선 두 항공사랑은 결이 완전히 다른",
      "startSeconds": 2917.113,
      "durationSeconds": 4.7
    },
    {
      "text": "그냥 다다미방 같은 료칸 바이브입니다",
      "startSeconds": 2922.026,
      "durationSeconds": 3.71
    },
    {
      "text": "가장 중요한 잠자는 면적 기준으로 넘사기도 하고요",
      "startSeconds": 2925.736,
      "durationSeconds": 3.59
    },
    {
      "text": "다 필요 없고, 그냥 편한 게 짱이다",
      "startSeconds": 2929.326,
      "durationSeconds": 2.389
    },
    {
      "text": "넓은 침대에서 그냥 대자로 뻗고 싶다",
      "startSeconds": 2931.715,
      "durationSeconds": 2.285
    },
    {
      "text": "이러시면 무조건 일본항공인 것 같아요",
      "startSeconds": 2934,
      "durationSeconds": 3.05
    },
    {
      "text": "그리고 술을 좋아하신다면 살롱,",
      "startSeconds": 2937.287,
      "durationSeconds": 2.094
    },
    {
      "text": "라인업도 해자고요",
      "startSeconds": 2939.381,
      "durationSeconds": 1.422
    },
    {
      "text": "물론 단점도 있습니다",
      "startSeconds": 2940.803,
      "durationSeconds": 1.772
    },
    {
      "text": "아까 보셨다시피",
      "startSeconds": 2942.575,
      "durationSeconds": 1.587
    },
    {
      "text": "기내식의 양이 이게 무슨 소식좌들을 위한 코스요리인 줄 알았습니다",
      "startSeconds": 2944.162,
      "durationSeconds": 5.164
    },
    {
      "text": "아 이게 그 파인다이닝인가?",
      "startSeconds": 2949.326,
      "durationSeconds": 2.49
    },
    {
      "text": "그릇 수만 많지 배가 안 차요 배가",
      "startSeconds": 2951.816,
      "durationSeconds": 2.91
    },
    {
      "text": "저처럼 많이 드시는 분들은",
      "startSeconds": 2954.726,
      "durationSeconds": 1.868
    },
    {
      "text": "타자마자 단품 메뉴판 정독하셔가지고",
      "startSeconds": 2956.594,
      "durationSeconds": 3.01
    },
    {
      "text": "계속 시키셔야 됩니다",
      "startSeconds": 2959.604,
      "durationSeconds": 1.93
    },
    {
      "text": "안 그러면 배고픈 일등석이 될 수가 있어요",
      "startSeconds": 2961.686,
      "durationSeconds": 3.8
    },
    {
      "text": "아무튼 결론적으로 일본항공 일등석은",
      "startSeconds": 2965.7,
      "durationSeconds": 3.55
    },
    {
      "text": "겉보기엔 명품으로 치장하거나",
      "startSeconds": 2969.25,
      "durationSeconds": 1.94
    },
    {
      "text": "샤워실 같은 화려한 퍼포먼스의 일등석은 아니지만",
      "startSeconds": 2971.19,
      "durationSeconds": 2.95
    },
    {
      "text": "좌석이나 침구,",
      "startSeconds": 2974.14,
      "durationSeconds": 1.532
    },
    {
      "text": "거기다가 프라이빗함까지",
      "startSeconds": 2975.672,
      "durationSeconds": 1.857
    },
    {
      "text": "기본기를 극한으로 끌어올린 일등석이었던 것 같습니다",
      "startSeconds": 2977.529,
      "durationSeconds": 4.017
    },
    {
      "text": "마일리지 발권이면 무조건 잡고 타는 게 좋고요",
      "startSeconds": 2981.546,
      "durationSeconds": 3.212
    },
    {
      "text": "현금 850만원이면 좀 고민되겠지만",
      "startSeconds": 2984.758,
      "durationSeconds": 4.099
    },
    {
      "text": "마일리지로 탄다면 아무튼 이만한 게 없습니다",
      "startSeconds": 2988.857,
      "durationSeconds": 3.963
    },
    {
      "text": "저도 한 번 더 타야겠습니다",
      "startSeconds": 2992.82,
      "durationSeconds": 1.77
    },
    {
      "text": "아니 무조건 탑니다",
      "startSeconds": 2994.59,
      "durationSeconds": 2.095
    },
    {
      "text": "오늘 후기는 여기까지였습니다",
      "startSeconds": 2996.685,
      "durationSeconds": 2.04
    },
    {
      "text": "궁금하신 거 있으시면 댓글 남겨주시고요",
      "startSeconds": 2998.725,
      "durationSeconds": 3.035
    },
    {
      "text": "그럼 다음에 또 항공 호텔 후기로 찾아뵙겠습니다",
      "startSeconds": 3001.76,
      "durationSeconds": 3.763
    },
    {
      "text": "감사합니다",
      "startSeconds": 3005.523,
      "durationSeconds": 1.174
    },
    {
      "text": "안녕히 계세요",
      "startSeconds": 3006.697,
      "durationSeconds": 4.277
    }
  ]
}
```

### summaries/mqFEv2w8zxo.txt

```text
안녕하세요
오늘은 최신!
그리고
최고의 일등석!
일본항공 일등석을 탔습니다
오랜만에 일등석 탑승기에요
그동안
되도 않는 손놈 주제에
일등석을 운 좋게 몇 가지 타보긴 했었는데요
여지껏 리뷰했었던 일등석들이 전부 다 코로나 이전에 도입됐었던,
이제는 살짝 구형이 되어버린 일등석이라면
오늘 타는 일본항공 일등석,
코로나 이후에 등장한
최신 일등석 중에 하나입니다
이 세상에 존재하는 수많은 일등석
이 일등석의 형태가 크게 두 가지가 있습니다
ANA나 대한항공 일등석처럼
내가 앉은 시트가
바로 침대가 되는 일등석
그리고 에티하드, 싱가포르
여기 A380에 탑재된 일등석들처럼
내가 앉은 자리 외에
별도의 침대가 만들어지는 일등석
일본항공 같은 경우는 전자입니다
내가 앉은 좌석이 침대로 눕혀지는 형태의 시트예요
근데 공간감은 직전 세대 일등석보다 쾌적하게 빠졌습니다
거기다가 A350에선 보기 힘든 정통 일등석이에요
아, 오늘 탑승 기대됩니다
일본항공의 최신 A350-1000 일등석
현재 하네다에서 출발하는 뉴욕, 런던, 델러스, 파리, LA 구간을 운영 중인데요
물론 가끔씩 발생하는 기재 변경의 가능성은 있지만
그래도 확률상 안전빵인 구간은
현재 뉴욕과 런던입니다
그래서 제가 또 기재변경의 신이잖아요
저는 오늘 하네다에서 뉴욕까지, 안전하게 발권을 했습니다
근데 이게 인기가 너무 많아서
되게 힘겹게 발권했어요
오늘 타는 일등석 티켓
김포에서부터 시작하고요
김포 출발 하네다는 비즈니스
그리고 하네다-뉴욕은 일등석
이렇게 다구간으로 다구간으로
캐세이 퍼시픽 마일리지
13만 500마일에 세금 19만원 정도를 내고 발권을 마쳤습니다
캐세이는 일본항공과 같은 원월드 소속이라서
파트너 발권이 가능하고요
그리고 일본항공 일등석을 출발 360일 전부터 풉니다
저도 거의 1년 전에 발권을 마쳤어요
아무튼 저는 김포-하네다, 하네다-뉴욕으로 검색해서 발권을 했지만
요즘 김포-하네다가 좀 늦게 뜬다는 제보가 있어서
김포까지 연결을 하려면
꽤 많은 운이 필요하다는 이야기가 있습니다
그래서 그냥 안정적으로
360일 전에 단독 구간
하네다-뉴욕이나, 하네다-런던을 발권하신다면
13만 5천마일 정도가 소요가 됩니다
그리고 손놈,
오늘은 또 캐세이 마일리지를 가져왔네~?! 하실 텐데요
현대 아멕스 카드,
이거 MR포인트랑 캐세이랑 1대1로 전환이 돼요
그래서 아멕스 카드가 있으시면
이거로 전환하는 게 최고긴 합니다
그리고 요즘 특이하게
트래블월렛에서도 전환이 되는데요
22대1
그래서 계산을 좀 해보면
김포-하네다-뉴욕 구간,, 13만 500마일을 전환하려면
현금 290만원 정도에 가능하긴 합니다
아무튼 이 구간 생돈을 내고 일등석을 발권하면
최저가 850만원 정도거든요
언뜻 550만원 정도 저렴하네 하시겠지만
사실 마일리지 22대1
이거 현금 박치기는...
조금 생각이 많아지는 부분입니다
아무튼 MR이 짱이에요
현대카드 아멕스 이거 빨리 계약 종료되고
아멕스에서 직접 뚫어줬으면 좋겠습니다
그럼 오늘 일등석
이게 얼마나 좋길래
시작부터 이렇게 호들갑인지
지금부터 후기 시작하겠습니다
여기는 김포공항입니다
오늘표! 김포에서 하네다 공항으로 가는 첫 비행기를 이용했고요
하네다에서 약 8시간 반 정도 대기를 하는 일정이었습니다
그래서 체크인 자체도
김포에서부터 시작했어요
이게 미국 가는 표기 때문에
esta 를 한 번 더 확인하고요
그 다음에 짐도 일등석 태그까지 싹 다 달아주셨습니다
이 김포-하네다 비즈니스 구간은
또 제가 후기를 따로 분리해서, 한 번 말아보도록 하겠습니다
오늘 메인 구간
하네다에서 뉴욕편은 오전, 오후 이렇게 하루 두 편
A350으로만 다니고 있어요
저는 오후편 자리가 나서
오후편으로 했는데
개인적으로 이 프리미엄 클래스는
오후편보다 오전편을 훨씬 더 선호하는 편이긴 합니다
정신이 조금 더 말짱할 때, 길게 이용하는 게 좋아요
빠르게 하네다에 도착했고요
이 하네다에 도착하면
두 가지 선택을 하실 수가 있어요
첫 번째는 입국 심사를 받으시고
밖으로 아예 나가서
일등석 전용 체크인 체험하기
두 번째는, 에라이~ 그런 거 모르겠고 좀 쉴래!
막바로 환승하기
평소에 손놈이었으면 밖으로 나갔겠지만
제가 새벽부터 나오느라 피곤한 손놈이라서 환승을 택했습니다
별도의 터미널 이동은 따로 없고요
여기 3터미널에서 환승 보안검사 한 번만 더 받으시면 끝나요
이게 오늘 일등석 보딩패스입니다
퍼스트 라운지를 갈 수가 있네요
자 그럼 빠르게 보안검사를 마치고
에어사이드, 면세구역으로 들어왔습니다
오늘은 일등석 티켓이 있으니까
라운지 투어
이거 완전히 무적입니다
원월드 라운지 아무데나 갈 수가 있어요
일본항공의 사쿠라 라운지는 일등석을 갈 거니까
캐세이 라운지
여기 6층에 있는 데로 한번 가볼게요
여기 운영시간이 오후 5시까지입니다
사실 이 라운지에 들어오는 이유는
바로 이 탄탄맨을 먹기 위해서 들어온 거예요
캐세이가 대단한 게
어느 나라를 가던
이 캐세이 라운지에서는
동일한 퀄리티의 누들을 먹을 수가 있습니다
이거 완전히 홍콩 캐세이 라운지의 탄탄면하고
거의 동일한 맛입니다
거기에 더해서 이 로컬 지역의 디저트까지
완벽하네요
하겐다즈가 있어서 훨씬 더 좋았습니다
다음으로 간 곳은
오늘 메인 라운지가 되는
일본항공 일등석 라운지입니다
일등석을 타셔도 이용 가능하고
그 다음에 원월드 에메랄드 홀더 분들도
원월드 항공사를 타시면 이용이 가능해요
개인적으로는 세계 3대 항공 동맹체 중에
원월드가 가장 고급스러움을 추구하는 곳인 것 같습니다
호텔 체인으로 치면
하얏트 정도 될 것 같아요
여기가 메인 입구고요
아마 제가 유튜브 개설 초반에
여기 라운지만
단독으로 리뷰한 적이 있었는데요
JAL's SALON이라는 칵테일 바가 유명하고요
그 다음에 쓰루테이라는 스시바도 따로 있습니다
오늘은 메인 다이닝 공간만 좀 살펴볼 거예요
제가 11시쯤에 들어왔는데
좌석은 널널한 편입니다
가장 먼저 살펴볼 부분
바로 스시를 말아주는 스시바예요
여기서 주문을 해서
바로 주는 형태는 아니고요
따로 핸드폰으로 주문을 넣으면
바로 만들어서 배달이 됩니다
아무 자리에나 앉으시면 QR코드가 있어요
이걸 스캔해서 별도의 잘라운지 앱을 통해서
이 스시의 종류와 개수를 정하면 됩니다
제가 여기 처음 왔을 때는 세트로만 여러 개 시켰는데
슬슬 옆에 돌아가는 상황을 보니까
단품으로 여러 개 찍어도 돼서
요렇게 참치로만 도배를 해서 주문했어요
제 생각은 사실 배부를 거면 먹고 싶은 거로만 맛있게 배부르자
이겁니다
그리고 카레랑 반합에 담긴 반찬들로
오늘도 증량을 시작했습니다
사실 이것들은 맛이 없는 건 아닌데
그냥 초밥을 먹는 게 좋을 것 같아요
제가 주문한 건 말고도
라멘이나 햄버거, 파스타도 있으니까 오셔가지고
푸드파이터 하셔도 만족하실 그런 공간입니다
이제 술 보러 갈게요
과연 일등석 라운지의 술은
또 어떤 퀄리티를 보여줄지
사실 제가 술을 잘 못 마셔서
그냥 리스트만 살짝 보여드리겠습니다
이렇게 기본적인 술차림이 있고요
종류가 꽤 됩니다
사실 일본도 술에 진심인 민족이라 다양하네요
그리고 샴페인
드디어 아는 게 나왔습니다
바롱드 로칠드 콩코르디아 브뤼
이거 이제 우리나라 소피텔에서
해피아워 때 주던 건데
여기도 있네요
옆에 이렇게 냉장고에 쌓여 있으니까
몇 병 까셔도 될 것 같아요
오늘 이 라운지엔 레드라운지라고
약간 비밀스러운 공간이 있어요
내부가 서재처럼 꾸며져 있는데요
조용해서 쉬기 좋은 공간입니다
그리고 여기 슈샤인 서비스도 제공을 하니까
구두 신고 오셨으면
이 구두닦이 서비스도 받아보셔도 될 것 같네요
이쪽에도 술이 있습니다
칠링되어 있는 사케,
그 다음에 저건 샴페인처럼 보이는데요
이건 '조셉페리에'라는 샴페인이고요
200년이 넘는 역사를 자랑하는
프랑스 샴페인이라고 설명이 적혀 있습니다
그리고 잔은 전부 리델 와인 잔이에요
라운지에 술이 이렇게 많은데
술을 또 못 먹잖아요
그래갖고 저는 일본항공 한정음료
'스카이 타임'을 마셨습니다
술 옆으로 이렇게 간단한 핑거푸드들도 있으니까
심심하지 않게 가져다 드셔도 될 것 같아요
저는 그럼 잠시 흡연실에서 시간을 가져보고요
일본항공 사쿠라 라운지는 전부 다 흡연실이 기본 장착입니다
이번엔 샤워하러 가볼게요
제가 일부러 샤워를 안 하고 나왔어요
보딩패스를 리셉션에 맡기고 키를 받아와야 돼요
후지산 그림에 샤워 리셉션이 있긴 한데
대문에서 출입을 총괄하고 있었습니다
샤워실 내부로 들어가면
이게 뭔가 일등석 샤워실 같지는 않은
좁은 공간이 나오고요
보통 샤워실에 화장실도 같이 딸려있는 경우가 일반적인데
여긴 없습니다
그리고 샴푸들은 전부 일본의 코세의 제품들로 세팅이 되어있네요
전반적으로 샤워실 같은 경우는
다소 일등석 라운지라고 하기엔
아쉬운 공간이었던 것 같습니다
저는 시간이 아주 많이 남아서
이 라운지 한 곳을 더 들렸어요
현대카드나 삼성카드에서 나오는
이 아멕스 플래티넘 카드를 갖고 있으면
하네다에 아멕스 센츄리온 라운지를 갈 수가 있습니다
이게 라운지 분량이 엄청 길어지기 때문에
여긴 짧게 훑고 가볼게요
내부는 이게 소문이 좀 났는지
많이 복잡하고요
바가 하나가 있는데
여긴 술이 엄청 많습니다
그리고 특별할 거 없어 보이는 핫푸드 두 개
옆으로는 샐러드들도 있고요
사실 이 라운지가 특별한 건 라이브 스테이션입니다
오자키 비프라는 걸로 만든 햄버거랑
라멘을 만들어줘요
단 이건 4시까지만 만들어줍니다
그래서 라멘 한 그릇하고
버거를 빠르게 받아 챙기고요
이 라운지의 백미는 4시부터입니다
이 4시부터 여기가 스시바로 바뀌어요
바로 있는 자리에서
스시 세 종류를 말아주십니다
스시 이거 맛있고요
그리고 라멘보단 햄버거가 더 꿀맛이었습니다
자 와 여기는 다시 한번 가고 싶네요
조만간 후기 만들러 한 번 더 가보겠습니다
자 이제 라운지를 나와서
탑승 게이트 앞으로 왔습니다
아직 화면에 목적지는 떠 있지 않네요
자 그러면 항공기나 구경해 보러 가볼게요
창밖으로 오늘 타고 갈
일본항공의 A350-1000 항공기가 보입니다
일단 제 유튜브에서
A350-1000은 처음이에요
제가 유튜브 하기 전에 두어 번 탄 거 같은데
유튜브를 하고 나서는
희한하게 잘 걸리지가 않았던 항공기입니다
이 녀석은 2025년 7월에 인도된
아주 따끈따끈한 항공기고요
거의 새 거예요
일본항공은 2025년 12월 기준
A350-1000을 총 10대 보유하고 있습니다
이 A350-1000 같은 경우는
2023년 겨울에 첫 인도가 돼서
기존의 보잉 777을 대체하고 싶어하는
아, 근데 쉽지 않을 것 같기도 해요
아무튼 새 항공기입니다
좌석이며 뭐며
다 새 거예요
그동안 많이 보셨던 A350-900과의 차이점은
이게 또 1000이니까
아무래도 동체가 조금 더 길고요
그래서 승객도 더 많이 태울 수가 있어요
항속거리도 조금 더 깁니다
우리나라 국적사에서는 아직 볼 수가 없어요
아 근데 물론 기종수집에 취미가 있는 대한항공도
이걸 도입하는데요
한 5년 안으로는 볼 수가 있겠죠?
저는 개인적으로 A350의 이 윙을 좋아하는데
정말 일본스럽게 그라데이션 된 윙렛
요거 이쁘긴 합니다
자 그러면 이제 줄을 서보겠습니다
오랜만에 보딩그룹 1번이네요
살짝 어물쩡거렸더니 1등은 놓쳤습니다
보딩그룹 1번은 일등석 이외에도
원월드 에메랄드 등급도
그룹 1 이라서
오늘 보딩그룹 1이 꽤 많았어요
원월드의 나라 일본입니다
이제 보딩패스 확인하고, 드디어 탑승하러 갑니다
오늘 저녁 18시 30분에 출발하는 JL04편
예정된 뉴욕 도착시간은 같은 날 오후 5시 25분이에요
저는 11시간 50분 정도 걸렸고요
이 구간은 11시간 반에서 12시간 정도 걸리는 구간입니다
사실 11시간 12시간이면
일등석을 풀로 즐기기엔
뭔가 조금 아쉬운 비행시간이라서
사실 뉴욕보다는 런던을 득템하시는 게
비행시간이 조금 더 길어서 좋긴 합니다
런던까지는 14시간 정도 걸려요
물론 러시아 전쟁이 끝나면, 조금 더 단축되긴 하겠네요
반대로 뉴욕 하네다, 복편은 14시간 정도 걸리긴 하는데
아무래도 라운지도 그렇고
기내식을 미국에서 준비하는 거라서 살짝 아쉽긴 합니다
자 그러면 탑승하기 전에
이 동체 측면 샷을 한 번 더 담아보고요
기내로 진입해 보겠습니다
일등석 티켓을 먼저 확인을 하고요
승무원이 제 보딩 패스를 가지고
자리까지 안내를 해줘요
지금 보이는 구역은 비즈니스석입니다
요것도 되게 좋은 좌석이라고 하는데
다음에 기회가 된다면 또 타보겠습니다
그리고 마침내 제 자리로 들어갑니다
솔직히 싱가포르 항공의 뉴 스위트나
에티하드의 아파트먼트 같은 이 넘사벽 등급을 제외를 하면
제가 그동안 타봤던 일등석 중에는
가장 공간감이 뛰어납니다
요즘 이걸 보고
진정한 하늘 위의 호텔이라고 부르긴 하던데
직접 타보니까
그 말이 얼추 이해가 됩니다
앞서 이야기했던 코로나 이전의 일등석들은
일등석임에도 불구하고
1-2-1
한 줄에 4자리가 들어가는데요
일본항공은 1-1-1 두 줄,
단 6자리만 깔아놔서
좌석당 점유공간이 좀 넓습니다
확실히 요즘은 또 1-2-1보다는
1-1-1 이 선호되는 추세예요
이 좌석의 전반적인 인테리어 테마는 모던 재패니즈 스타일이라고 합니다
보시는 것처럼 전반적으로 짙은 버건디랑 블랙,
그리고 화이트 톤을 적절히 섞어서
일본 특유의 정갈함이 묻어나는 분위기고요
사실 색감만 놓고 보면
언뜻 카타르 항공의 그 버건디가 떠오르기도 하네요
아무튼 뭔가 묵직한 고급스러움이 느껴집니다
그리고 문이 달려 있어요
이건 이따가 닫아보도록 하구요
모니터는 무려 43인치가 깔려 있습니다
ANA 스위트와 같은 동급 최대 크기 모니터
사실 이 ANA 일등석, 모니터 옆에 있는 여유 공간하고
요거를 또 같이 비교를 해보면
공간이 확 차이가 나요
그 다음에 일본항공 777-300ER에 달린 구형 일등석하고는
아예 쨉도 안됩니다
그건 문도 없어요
좌석을 둘러보는 사이에
웰컴 샴페인을 가져다 주셨고요
찰스 하이직 브뤼 리저브가 나왔네요
카타르 항공도 요거를 웰컴으로 준다고 합니다
술을 못 마시니까
조금만 따라 보고요
계속 좀 더 살펴보겠습니다
오늘 좌석,
뭔가 두 명이 앉아야 될 것 같은
123cm 길이의 시트가 있고요
사실 이거 보시다시피
이건 비행기 의자라기보다는 그냥 쇼파입니다
그리고 한쪽에 내려진 이 테이블은 올려가지고
의자로 만들 수가 있어요
안전벨트도 같이 있기 때문에
두 명도 너끈히 앉아서 갈 수가 있습니다
메인이 되는 좌석에는 헤드레스트가 잘 접히게 되어 있는데요
뭔가 구멍이 이렇게 뽕뽕 나 있습니다
이게 스피커예요
이 스피커는 이따가 한 번 더 보기로 하고요
이번엔 오늘의 백미!
좌석을 눕혀서 침대로 만들어 볼 거예요
이 버튼만 딸깍 누르면 돼서 촬영하기 편했습니다
일단 한쪽 의자만 이렇게 눕혀지고 있고요
이게 워낙 좌석 폭이 넓은 소파 형태다 보니까
전체가 통으로 움직이는 게 아니라
제가 앉아있던 메인 좌석 등받이만
이렇게 내려가면서
발받침대랑 합체하는 방식입니다
그리고 뭔가 이 시트의 박음질은
일본 전통 다다미처럼 보이기도 합니다
이렇게 지금 펴진 면적 자체도 되게 넓어 보여요
이 공간만 놓고 봐도
ANA나 대한항공 일등석하고 비슷한 면적처럼 보이는데요
추가로 남은 자리,
이제 얘까지 눕혀야
이 좌석의 진짜가 나옵니다
이 부분까지 이렇게 다 펴지면
앞서 두 항공사의 일등석이 상대가 안 되는 면적이 펼쳐집니다
이 위를 그냥 다 헤집고 다닐 수가 있어요
(다시 한 번) 최대 폭이 123cm,
이 정도면 사실 시중에 나와있는
더블 침대 면적이랑 12cm 정도밖에
차이가 안 납니다
오늘 저 여기 완전히 굴러 다닐 거예요
그러면 좌석을 다시 바로 세우겠습니다
폈던 거 역순으로 또 두 번을 세워줘야 돼요
창 쪽으로 나 있는 좌석 조절 버튼을 누르면 됩니다
사실 제가 오늘 좀 설렜어서
이제 나름 좀 비행기를 타는 게 익숙할 때도 됐는데
이렇게 처음 타는 시트는
사실 타게 되면
어디서부터 뭘 해야 될지
좀 얼타는 게 있어요
그럼 좌석에 앉아서 특별한 게 또 뭐가 있나 살펴보겠습니다
제일 먼저 창 쪽으로 있는 USB A타입, C타입
그 다음에 전원 포트가 있습니다
여긴 프레임을 골드톤으로 또 마감을 했네요
그 앞으로는 팔걸이 위에 무선 충전이 돼서
핸드폰을 또 올려놨고요
그리고 그 아래로는 좌석 조절 버튼들
전부 물리 버튼으로 돼 있었어요
개인적으로는 터치보단
이 버튼식을 좋아합니다
터치는 사실 살스치면서 제멋대로 막 눌려요
저는 특히 이 다이얼 같은 버튼,
이 버튼이 느낌이 좋았습니다
오토만 공간은 발 받침대 역할도 하지만
또 좌석 벨트가 달려있어서
정식 보조 좌석 역할도 하는 것 같습니다
일등석에 일행이 있다면 마주보고 식사도 가능해요
그리고 A350 일등석 쪽엔
기내 선반이 없습니다
그래서 오토만 아래에 짐을 보관을 하셔야 돼요
여기 서랍을 열면 공간이 나오고요
기내 캐리어 2개 정도 들어가는 공간이라고 합니다
도어 옆으로 있는 틈새 공간
여기는 옷장이에요
옷걸이가 안에 있고요
여기 거울도 있습니다
셀카 찍기 좋겠네요
그 옆으로 있는 선반
제일 윗칸을 열면
물 한 병이 있고요
이로하스 생수입니다! 100엔짜리
그 옆으로 묵직하게 빠져나오는 건
이건 밥상이에요
힘을 좀 줘야지 들어가는 묵직함이 있습니다
제일 아래 칸에는 수납장이 있고요
여기다가는 신발 같은 거 보관하시면 될 것 같습니다
아주 깔끔하게 정돈할 수 있을 것 같아요
그리고 선반 위쪽 모니터 아래에 USB 충전 포트가 하나가 더 있구요
그 앞으로 또 작게 수납함이 하나가 마련이 되어 있네요
사실 여기다 뭐 놓으면
위치가 까먹고 내리기 좋은 그런 위치입니다
아무튼 가지고 있는 디바이스 충전을 못하면
어딘가 불안해하는 현대인을 위해서
이 좌석은 충전할 때가 도처에 깔려 있어요
보조 좌석 쪽에 마지막 충전 포트가 하나 더 있습니다
그래서 이 좌석,
총 3군데의 충전포트가 있어요
충전포트 준비를 엄청 많이 했네요
한 2040년까지는 울궈 먹을 수 있을 것 같습니다
그리고 아까 봤던 타블렛은
이거 기내 엔터를 컨트롤할 수 있는
대형 리모콘입니다
이거 진짜 화끈하네요
시작을 누르면
일본항공 A350-1000에 대한 비디오부터 나옵니다
저는 A350 자체가
유로 화이트일 때 제일 예쁘다고 생각을 하는데요
일본항공
사실상 유로 화이트에 로고만 박혀있는 거라서 겁나 예쁘긴 합니다
이 비행기의 취항지와 함께 소개 영상도 끝이 나네요
그리고 타블렛 뒤로 창문
이건 터치를 하면 어두워지는 전자식 창문이에요
전통적인 덮개가 없습니다
야 근데 이거 속도가 무지 빨라요
예전에 스타룩스꺼 동일한 제품은 조금 느렸었는데
얘는 반응속도가 아주 미쳤습니다
확 어두워졌다가 확 밝아져요
아 이제 이거저거 보다 보니까
벌써 출발하는 것 같아서
조금만 더 속도를 올려볼게요
이번엔 편의용품
슬리퍼가 하나가 있고요
그 다음에 이거는 쿠션입니다
그 다음에 이 헝겊떼기~
이건 이불은 아니고
담요 같은 거예요 담요
아 이건 오늘 침구의 킥!
베개입니다
이게 미쳤어요
쫀득한 그 찹쌀떡 같은 느낌입니다
마지막으로 이거는 가지고 내려도 되는 잠옷이에요
이륙하고 한번 풀러볼게요
많은 시간이 흘렀습니다
그럼 이제 세이프티 카드로
기종 인증하겠습니다
일본항공 A350-1000
사실 일본항공은
보잉의 대표적인 팬보이 항공사인데
얘네가 에어버스라니~
이 타이밍에 기내 안전 비디오가 나옵니다
야 사실 다 보지도 못했는데
벌써 나오네요
근데 이게 모니터가 엄청 크니까
거실에서 텔레비전으로
기내 안전 비디오 유튜브 틀어놓은 것 같아요
압도감이 장난이 아닙니다
지금 이 상황에서는
세이프티 비디오 퀄리티만 제일 구리고 다 좋아요
항공기가 바로 푸시백을 하고요
하네다 공항의 사인과 함께
옆으로는 일본항공의 보잉 787-9가 보입니다
일본항공이 787-8하고 9는 다 가지고 있는데
아직 787-10을 주문을 안한게 좀 의외긴 해요
야 하네다공항 자주 오고 싶은데 비쌉니다
이 하네다 노선
기내 면세책도 아직 못보고
메뉴판도 못보고
아직 못본거 투성이네요
활주로로 이동하는 동안
기내 엔터로 에어쇼나 틀어놔야 되겠어요
영화, 오디오, 뉴스 섹션 많긴 하지만
역시 최고는 에어쇼입니다
그리고 일본항공은 별도의 시트 매뉴얼을 친절하게
또 이렇게 마련을 해뒀어요
그래서 타자마자
이것부터 보시면서
공부하시면 됩니다
야 일등석 타려면
진짜 요즘은 공부가 필요해요
빨간색의 도쿄 인터내셔널 에어포트
여긴 일본항공 국내선 터미널이에요
저긴 지은 지가 좀 오래돼서
내부가 살짝 썩었습니다
저의 일본항공 티어런의 추억이 있는 터미널
저기서 하루에 하루 오키나와 퀵턴 왕복을 엄청 했어요
오늘 일등석 파티션 자체가 엄청 높아서
누가 탔는지
아예 파악이 안될 정도로 프라이빗합니다
한 3,4자리 정도 찬 것 같았어요
엄청 복잡한 하네다
뭔가 있어 보이는 척 하려면
트래픽이 복잡한 하네다 공항 !
이륙 순서가 다 됐습니다
오늘 일본항공 A350-1000 이륙 엔진음 하네다
그리고 도쿄의 야경과 함께
뉴욕으로 갑니다
문득 생각을 하는 건
도쿄는 왜 이렇게 해가 일찍 지지?
이렇게 생각을 하다 보니까
시차는 우리나라랑 똑같은데
더 동쪽에 있어가지고
야 그래가지고
우리나라보다 해가 더 일찍 지고
아침엔 또 오지게 일찍 뜨는구나
이런 잡생각이 들더라고요
도쿄 시내에서 20분 거리에 미친 접근성 하네다 공항
그래서 도쿄 타워가 그냥 보여요
사실 비행기를 타게 되면
이륙하기 직전부터
기내식 직전까지가 제일 졸린 시간이라서
유튜브를 하기 전엔
사실 졸기 바빴는데
촬영을 시작하면서부터
이렇게 시내 랜드마크 찾는 게 일이 됐습니다
조금만 더 가면
스카이 트리도 보이고요
이게 도쿄 타워보다 훨씬 더 높아요 전파탑이라고 하면
도쿄와 점점 멀어지면서
스카이트리와 도쿄타워가 한 화면에 잡히네요
항공기 순항고도로 빠르게 올라가고 있습니다
이 틈을 타서
계속 쪼개서 보고 있는 태블릿 한번 살펴보겠습니다
가장 눈에 띄는 건
비행기 레이아웃이에요
제 자리가 표시가 되어 있고요
전체적인 레이아웃을 한눈에 볼 수 있습니다
일본항공의 A350-1000은 일등석 비즈니스, 프이코, 이코,
무려 4개의 클래스가 다 달려있어요
다음으로 이 편의시설, 번역이 잘못된 것 같습니다
아무튼 가디건을 빌려줘요
아까 봤던 잠옷은 가지고 내려도 되는 건데요
이 가디건은 반납을 무조건 해야 된다고 합니다
그리고 영화나 TV 프로그램도
요것저것 탑재가 돼 있습니다
디즈니 영화가 좀 많았어요
마지막으로 메뉴판도 여기서 볼 수가 있는데요
코스로 나오는 메뉴 말고
단품 메뉴 말고
여기 표시가 돼 있습니다
종이 메뉴판에는 글로만 써있었는데
여긴 이미지가 있어서
고르시긴 편할 거예요
말 나온 김에
술 메뉴 좀 보겠습니다
야 이거는 꼭 마셔보라고 하더라고요
살롱 블랑드블랑
와인21기준 한 병에 250만원짜리
야 이게 한 병에 25만원이 아니라 250만원이에요
엄청 비싼 술입니다
이거 한 병 다 쪽쪽 들이키고 나면
비행기 값을 뽑고도 남는
저는 이거 꼭 마셔볼 겁니다
사실 아는 분은 이것 때문에 일본항공을 계속 발권을 하시더라고요
술꾼,
닉네임이 기도하는 스님인데
아무튼
그 아래로는 볼랭저 샴페인
이것도 40만원에 육박하는 건데
위에 살롱이 너무 셉니다
요즘은 이 볼랭저 말고 자크송뀌베 넘버 744가 탑재되어 있다고 합니다
뒤로 넘기면
샴페인보다 더 어려운 화이트와인들
특이하게 일본산 와인이 있습니다
그리고 레드 와인들
오른쪽 와인 이름이 소노네요,, 소노
일본 술 섹션에는 사케랑 소주
다시 한번 이게 역시 일본~ 얘네도 술의 민족이에요
일본항공 일등석 술 리스트들은
구글에 jal first menu 라고 치시면 나오는 페이지에서
자세히 볼 수가 있습니다
소폭 변동이 되더라고요
아 그리고 일본항공하고 ANA를 타시면
히비키 100주년 한정판을 살 수가 있다는데요
제가 탄 날은 탑재가 안 됐다고 합니다
아무튼 다시 에어쇼를 띄워놓고요
이번엔 기내 와이파이입니다
일본항공 비즈니스와 일등석은 가는 내내 와이파이가 무료예요
사전에 예약할 때
등록해둔 메일로 와이파이 코드가 옵니다
이걸 등록하시면 이렇게 비행 내내 무료예요
못 받으셨으면
승무원한테 요청하면
가져다 준다고 하네요
이야, 이제 한숨을 고르고
화장실로 가보겠습니다
요즘 이 항공기 내부에는
이런 금색 로고 장식이 유행인가봐요
금이 또 사실 고급의 상징이긴 합니다
화장실 안으로 들어오면
사실 출고된 지 1년도 안 된 새 비행기라서
엄청나게 깔끔한 모습을 볼 수가 있고요
전체적으로 다크 그레이 톤의 안정적인 느낌이 듭니다
여긴 당연히 비데도 달려있어요
제가 한번 이거 쏴아~ 한번 해보고 싶은데
용기가 안 납니다
화장품은 클레드뽀라고
시셰이도의 최상위 라인이라고 합니다
리페어 오일하고 에멀전 이 두 가지가 있네요
듬뿍 바르고 자리로 가야겠어요
일본항공은 최상위 라운지 샤워실도 그렇고
일본 브랜드를 꽤 많이 쓰네요
자리로 돌아와서
객실 문을 한번 닫아보고요
1-1-1의 여유로운 배열이라 그런지
시트보다는 객실이라고 표현해야 될 것 같습니다
그리고 파티션 높이도 무려 157cm입니다
그래서 이 문을 닫아버리면
프라이버시가 완벽하게 보장이 되는 좌석이에요
순항고도에 올라왔으니까
이제 시트를 바로 눕히겠습니다
그냥 가는 내내
그냥 아주 다다미방에 누워가는 것처럼 있고 싶었어요
와 이거 아직도 볼 게 남았습니다
바로 기념품 ! 어메니티!
일단 성별에 맞게
시셰이도 화장품 세트를 나눠줍니다
클렌저하고 크림하고 스킨
저 크림은 일정 내내 엄청 잘 썼어요
화장품 바닥에 깔린 건 온열 안대고요
메구리즘
오늘의 메인 어메니티 파우치입니다
뭔가 이게 화려하게 정신 사납게 생겼어요
헤랄보니라는 메이커랑 협업한 파우치고요
이것도 일본 로컬 브랜드라고 합니다
제가 이게 뭔가 스토리가 있을 것 같아서 찾아봤는데
장애가 있는 아티스트들의 작품을 라이센싱을 해서
그걸 또 판매를 하고
그 수익을 다시 돌려주는
약간 사회적 기업 성격을 띤 브랜드라고 하네요
야, 이 뜻깊은 파우치
명품하면 뒤지지 않을 것 같은 일본 항공인데
이런 사회적 기업의 제품을 주는 게, 좀 의외이긴 했습니다
파우치를 펼쳐보면
뒷면은 이렇게 검은색 가죽이 나오는데요
이거 양면입니다
기분에 맞게 패턴 아니면 검은색으로 접으시면 될 것 같아요
내용물을 살펴보면
일단 일본항공의 로고가 박혀있는 USB선
이건 헤랄보니
로고가 적힌 안대고요
빠이요 핸드크림하고 립밤
그리고 티슈, 빗 뭐 이런 게 들어 있네요
그리고 이건 아까 시간이 없어 가지고
못 살펴본 잠옷입니다
이 잠옷은 가지고 내리셔도 되는 것들이에요
재질은 요게 또 회색으로 조금 얇은 편이고요
바지도 되게 얇아서
뭔가 입고 싶었지만
이게 회색인데다가 너무 얇아가지고
민망한 상황이 펼쳐질 수도 있기 때문에
그냥 제가 가지고 반바지 입었습니다
이렇게 길게,
진짜 길었죠?
모든 걸 다 살펴봤습니다
조금 여유를 가지고
오랜만에 에어쇼가 아닌 영화를 틀어놨어요
릴로 앤 스티치
초반에 잠깐 간만 봤던
좌석 스피커 한번 보여드릴게요
헤드레스트에 구멍 나 있었던 거 기억하시죠?
이게 좌석에 달린 스피커입니다
여기 안에 스피커가 내장이 돼 있고요
굳이 헤드폰을 쓰지 않아도
머리 옆에서 직방으로 사운드를 때려주기 때문에
그냥 앉아서 편하게 들을 수가 있습니다
소리를 아무리 키워도
객실 전체로 새어나가지도 않더라고요
귀를 가까이 가져다 대면 이렇게 들리고요
멀리 떨어지면 안 들립니다
신박하네요 최첨단 시스템
뭐 쓸데없는 것 같긴 하지만ㅋㅋ
물론 또 이제 블루투스로 에어팟을 연결하거나
따로 헤드폰을 요청을 하면
뱅앤올롭슨 거를 또 가져다 줍니다
이건 또 가지고
내리시면 안 돼요 도둑질입니다. 도둑질!
이제 기내식 바로 먹어 보겠습니다
제일 먼저 이 비싼 샴페인
살롱을 마셔 볼 거에요
야 솔직히 제 인생에서 이렇게 비싼 술은 처음입니다
250만원짜리
한 편당 한 병만 탑재된다는 얘기도 있는데요
그래서 만석이 아닌 날 타는 게 개꿀일 것 같습니다
아무튼 이게 그냥 비싼 술이라서가 아니라
일본항공이 일등석에 얼마나 진심인지를 보여주는 선택 같아서
그 점이 인상 깊었습니다
적당히 아주 적당량을 따라서 마셔볼게요
그리고 이거는 알렉 밀리아라는, 뭔가 와인같이 생겼지만
스파클링 포도주스예요, 무알콜이고요
무알콜 맥주처럼 흉내 낸 게 아니고
그냥 맛있는 주스 그 자체였습니다
저처럼 술 못 마시는 분들도
이걸로 퍼스트 클래스 감성은 다 느낄 수 있을 것 같아요
그럼 일등석의 꽃,
기내식 한번 살펴볼게요
정규 기내식,
그냥 앉아만 있어도 나눠주는 건 12시간 동안 한 번!
첫 번째 기내식으로 이륙하고 나서 제공이 되고요
나머지는 단품 메뉴들로
아무 때나 여러 개 시킬 수 있습니다
일단 첫 기내식,
일본 출발하고 뉴욕 출발 셰프들이 각각 다릅니다
일본 베이스 미슐랭 셰프들도 몇몇 있네요
일식과 양식 중에 선택을 할 수가 있는데
저는 오늘 도쿄 출발이기 때문에 일식을 시켰습니다
와쇼쿠
이 메뉴를 책임진 이시카와는 미슐랭 3스타,
코하쿠는 현재 2스타입니다
야 이시카와~ 안성재 아저씨랑 동급
일식 코스로 나오고요
전채 요리부터 5개가 세팅이 되고
뒤이어서 메인 요리들이랑 디저트가 쭉쭉 서빙됩니다
아 그 전에 아뮤즈 부쉬부터 시작합니다
본격적인 코스에 앞서 입맛을 열어주는 역할이고요
초반부터 게살의 감칠맛으로
혀를 선점합니다
가볍지만 방향은 분명하네요
감칠맛
이제 본격적으로 전채 요리가 나왔습니다
총 다섯 가지 구성인데요
계절에 따라서 구성이 바뀐다고 합니다
이게 흥미로운 건
이 배치가 임의대로 배치된 게 아니라
메뉴에 있는 순서 그대로 정갈하게 놓여져 있네요
와규부터 시작해서
이쪽은 연어 알하고 은행, 그 옆은 송이버섯이고요
야 이건 보자마자 그냥 우설입니다
마지막은 우엉이 큼지막하게 들어간 구성
이거 와이파이가 되기 때문에
메뉴판을 바로 긁어서 챗GPT랑 대화하면서
요리를 이해할 수가 있어요
제가 안 그럴 것 같지만
짱구를 엄청 굴립니다
연어 알과 은행은 예상대로 좋았고요
우설은 마블링이 돌았습니다
부위는 혀의 뿌리 쪽인 것 같아요
아 근데 오늘 베스트는
이 트러플 소스에 담긴 우엉이었습니다
제가 원래 우엉을 좀 좋아하긴 하는데
이 소스가 미쳐가지고
싹싹 긁어 먹었어요
아, 다시 이 흑백요리사 심사평처럼 다시~
이 우엉 요리는 한 입 먹자마자
소스의 완성도가 너무 높아서
크래미한 트러플 소스가
우엉을 탁 감싸는 그런 느낌이었습니다
그 다음으로 이세 새우로 만든 만두가 들어간 국물이 나왔고요
만두는 맛있었지만
국물 같은 경우는
역시 일본 맑은 국물 특유의 밍밍한 게 있었어요
이건 대망의 캐비어
별도로 계란이나 크래커 없이, 쌩으로 캐비어만 제공이 되고요
올해 본의 아니게 여기저기서 캐비어를 많이 먹고 있는데
생으로는 처음 받아봐요
괜히 뭐 이거저거 올려서 맛 가리지 말고
그냥 캐비어를 즐기라는 뜻 같습니다
아닌가? 이거 북방조개랑 같이 먹으라고 나온 건가?
이 다시젤리에 담긴 조개도 맛있게 먹었습니다
이제 메인이 나와요
생선하고 밥,
그리고 국과 절임이 나옵니다
일등석 기내식 하면
사실 뭔가 거한 한상차림을 기대하게 되는데
이건 살짝 소박해 보이긴 하네요
밥에는 밤이 들어가 있고요
이거 역시 계절에 따라서
밥에 들어가는 재료 구성이 다르다고 합니다
오늘의 생선조림 같은 경우는 아다마이,
이거 옥돔이에요
튀겨서 소스를 끼얹었습니다
아, 사실 개인적으로 오늘 음식,
우엉이 제일 맛있었습니다
아, 우엉하고 캐비어
그리고 밤이 들어간 밥도 괜찮았어요
사실 ANA 일등석처럼
사시미 같은 게 탑재되어 있지 않을까?
이런 생각을 했었는데
사시미류는 없었던 게 좀 아쉽긴 했습니다
오늘도 여지없이
기내식 때만 되면 나타나는 난기류를 맞이하고요
이 쌀롱이 쏟아질 것 같아서
그냥 다 마셔버렸습니다
주스는 남겨놨어요
막간을 이용해서 잔 같은 경우도 리델 제품이네요
이 붉은 건 일본항공 시그니처 음료 스카이 타임
남아있던 주스에 들이부어서 마셨습니다
둘 다 포도 베이스예요
마지막으로 디저트
뻥튀기를 뿌린 크림치즈와 냉동포도고요
뻥튀기 식감이 재밌습니다
맛이 없을 수가 없는 조합이에요
녹차를 홀짝거리면서 정규기내식을 마무리했습니다
일본항공 일등석 기내식
이게 뭐랄까
엄청 화려하진 않은 것 같아요
접시수는 드럽게 많은데
곰곰이 생각해보면 양도 많지 않았고요
그냥 제철재료 가지고
양질의 음식으로 대접받은 느낌이 있었습니다
요거는 마무리에서 한 번 더 솔직하게 이야기해볼게요
기내식을 다 먹고 나니까
러시아 캄차카 반도를 지나고 있습니다
이 캄차카는 러시아 땅이지만
사실 그 옆에 있는 공역을 지나고 있었어요
이제 자야겠습니다
승무원이 이불을 깔아주는 동안
화장실을 한 번 더 다녀오고요
이렇게 완성된 오늘 침실
사실 여기
이제부터 시트라기보다는 공간으로 봐야 될 것 같아요
의자가 침대로 완전히 펼쳐지니까
사실 이게 의자에서 시작해서 변형된 공간이라기보다는
애초부터 다다미 같은 공간에 눕는 걸 염두에 두고 만든
그런 느낌이 듭니다
여유 있는 길이와 더불어
이 발쪽이 막히는 느낌
당연히 없고요
사실 기내선반이 없는 것도 체감이 큽니다
시야 위를 막는 요소가 없다 보니까
전체적으로는 공간이 확 트여있고 시원시원해요
이건 실제로 누워보면
생각보다 큰 차이가 납니다
그리고 문까지 또 닫으니까
분위기가 확 바뀝니다
원래부터 조용했던 공간이
갑자기 아늑한 개인실로 바뀝니다
모니터까지 크다 보니까
정말 방같아요!
공간이 넓은 장점 때문에
옆으로도 이렇게 누워볼 수도 있고요
정자세로 누웠을 때 팔을 대자로 펼쳐도
내 방에 있는 것처럼
편안함이 좀 있습니다
오토만 공간 당연히 넉넉하고요
아 이 안락함이 너무 좋습니다
사실 일등석의 가장 큰 복지는
이렇게 다리 공간이 위로 뻥 뚫린 공간감이에요
발에 걸리는 게 없으니까
옆으로 눕든 대자로 눕든 간섭이 전혀 없습니다
다시 한번 이 공간감 미쳤습니다 (일등석의 기본 패시브 공간)
매트리스 같은 경우는
에어위브라는 일본 프리미엄 침구 브랜드를 사용하고 있었어요
사실 승무원이 이불 깔아줄 때
이 매트리스 딱딱한 하드로 할지, 푹신한 소프트로 할지 물어보는데
저는 소프트, 소프트로 택했습니다
이게 뒤집으면 푹신함이 바뀌는 양면이래요
베개도 같은 브랜드인데요
이게 미쳤습니다
메모리폼은 아닌데
탄성이 이게 미쳤어요
안에 그물 같은 게 엄청 들어가 있다고 합니다
야 이거 말 나온 김에 하나 사야겠다 이거
한 30만원 정도 하더라고요
사실 호텔에서 자보고
그 침구가 맘에 들어서 사는 경우는 많은데
비행기 침구를 알아보는 건 또 처음이네요
그만큼 이 일본항공이 비행 중 수면에 진심인 것 같기도 합니다
사실 베개가 짱이고
쿠션은 그냥 그랬어요
이제 이 넓은 공간에서 숙면을 취해보겠습니다
오늘 비행시간 12시간은 일등석을 즐기기엔
살짝 아쉬운 시간이에요
한 15시간은 타야 좋을 것 같은데
뉴욕까지 4시간 남았습니다
밖은 해가 중천이고요
출발할 땐 밤이라 못 담았던 엔진과 날개를 찍어봤어요
그리고 이 항공기에는 카메라가 달려있어서
후방샷으로 이렇게 항공기 전체 모습을 담아보고요
카메라가 쓰잘떼기 없는 기능 같긴 한데
또 이게 없으면 아쉽고 그렇습니다
자고 일어났으니까
스카이 타임하고 커피로 정신을 차리고요
두 번째 식사 한번 해볼게요
이건 아까처럼 시간에 맞춰주는 게 아니고
직접 주문을 해야 돼요
주문을 못하시면 그냥 스킵하고 넘어갑니다 (=안줌)
메뉴들은 단품으로 준비가 돼 있는데요
오른쪽 후미코 아줌마의 플레이트는
한상차림으로 준비가 된다고 합니다
여기 있는 여러 메뉴 중에
저는 꼬치구이 모듬
이거 먼저 시켰어요
정갈하게 3개가 나란히 담겨져 나왔습니다
첫 번째 건 네기마 소금구이
파 랑 닭고기가 꼽혀있는
구운 파향
이거 끝내주고요
닭고기랑 같이 맛있었습니다
사실 이거 전철역 앞에 파는 닭꼬치를
하늘에서 먹는 그런 기분이에요
가운데 건 소세지 같은데
요건 닭고기 완자고요
이것도 역시 적당히 불에 그을려진
맛있는 닭고기 소세지 고런 느낌이었습니다
계란말이는 뭐 그냥 계란말이네요
그리고 일본항공 일등석의 시그니처
산겐돈 등심, 가츠산도입니다
산겐돈은 돼지 품종이고요
이게 두툼한데
부드러운 돈가스 샌드위치
포만감이 좋습니다
사실 저 더 먹을 수 있었는데
가츠산도에서 배가 완전히 차오르더라고요
그리고 에그 샌드위치는? 그냥 그랬다!
이거는 밤하고 바닐라가 들어간 포타주입니다
발사믹이 살짝 뿌려져 있어요
그리고 식사류 중엔 라멘하고 카레,
그 다음에 도미 연어알 덮밥이 있었는데요
오스스메!
추천 메뉴가 도미 연어알 덮밥이라서
이걸 시켜봤습니다
밥과 함께 이렇게 도미가 다 발려져 있고요
그 위로 연어알과 김이 뿌려져 있는 비주얼
일단 비비지 않고, 그냥 떠서 먹어봤는데
도미살이 퍽퍽한 게 하나도 없습니다
밥알 하나하나가 맛있고요
톡톡 터지는 연어알이랑 궁합이 미쳤습니다
참고로 이번 겨울 시즌엔
도미 덮밥 대신에
노토규 스키야키 덮밥이 탑재되어 있습니다
마지막으로 디저트의 순서고요
단호박 몽블랑, 모찌, 초콜릿
일본이 또 몽블랑을 잘해요
시부야 가면 몽블랑 잘하는 집 있는데
거기 꽤 맛있습니다
그리고 이 모찌 같은 경우는
엄청 귀여운 재질인데
사케가 들어간 사케 다이후쿠예요
술맛 나는 찹쌀떡
다행히 취하지는 않았습니다
뒤이어 나온 과일들
멜론이 유바리 멜론이 아니라서 아쉽긴 합니다
유바리 멜론이 또 여름이 제철이라서
가을부터는 씨가 마른대요
이렇게 두 번째 식사도 모두 마쳤습니다
개인적으로 드는 생각은
아 라운지에서 좀 덜 먹고 기내식을 다 먹으면서 보여드릴걸
이런 후회가 좀 많이 듭니다
다음번 탑승 전략은 이렇게 짜야겠어요
제가 런던행은 또 무조건 탈 겁니다
뉴욕까지 도착 시간이 얼마 안 남았기 때문에
계속 누워 있었어요
아쉬운 마음에 잠이 잘 안 오더라고요
몸을 좀 깨우기 위해서
스트레칭도 좀 해보고요
제가 군대 때 그 유격을 운 좋게 다 쨌어요ㅋㅋ
그래서 PT 8번 좀 해보려고 했는데
이게 아니었네요
사실 전역한 지는 꽤 됐는데
요즘도 군대 끌려가는 꿈을 꿉니다
뻘소리는 그만하고
뉴욕에 거의 다 와가기 때문에
자리를 정리해야 됩니다
제일 아쉬운 순간이에요
누워있던 공간을 다시 한번 담아봤습니다
개인적인 결론부터 한번 박고 가겠습니다!
침대 자체,
그냥 침대만 본다면
일본항공의 일등석이
에티하드나 싱가포르 항공보다 한 수 위인 것 같습니다
일단 침대 면적에서 둘 다 압살하고요
싱가포르 스위트? 그거
방은 운동장만 한데
침대는 벽에서 꺼내가지고 펴주는 방식이라서
묘하게 좋은 방 놔두고
야전 침대를 펴는 느낌이고요
또 뒤척이다가 떨어질 것 같기도 하고
에티하드도 좋긴 해요
에티하드도 좋긴 한데
이 무식한 일본항공의 침대 면적은 못 따라오는 것 같습니다
이 침대 자체만 놓고 보면 그래요
사실 뭐든 최신이 좋은 건 어쩔 수가 없는 것 같아요
아 근데 큰일 났습니다!
1시간 25분 남았어요!!
뭐라도 더 먹어야 되는데...
커피와 초콜릿을 가져다 주셨네요
사실 일등석에서 초콜릿 같은 거 주면
진짜 마지막입니다
시트를 바로 정리하겠습니다
사실 승무원이 다 알아서 해주셔서
편하긴 해요
착륙이 이제 42분 남았으니까
내내 닫아놨던 도어도 열고요
항공기 아래로 맨하튼이 한눈에 들어옵니다
이렇게 맨하튼을 관통하는 것도 대박이네요
그리고 뉴욕 호텔 리뷰도 빠르게 업로드해보겠습니다
제가 2026년에는 항공은 항공대로 쭉 업로드를 할 거고요
그리고 이제 호텔하고, 여행 정보도 접수하러
손놈이 움직여 볼 겁니다
JFK 공항으로 슬슬 접근하고 있고요
개인적으로 역대 최고라고 생각하는
이 윙렛의 도장
2위가 이제 아시아나이긴 한데
그 애는 이제 올해 끝이고
아 근데 일본항공은
그냥 이거를 꼬리도장으로 해도 예쁠 것 같습니다
자 이제 항공기 약 12시간을 날아서
JFK 공항에 착륙하고 있습니다
그림자가 또 멋있게 잡혔네요
영상을 찍는 입장에서
이런 그림이 나오면 기분이 좋습니다
뉴욕 JFK 공항
제가 알게 모르게 하반기만 되면
뉴욕에 오는 그런 징크스가 있네요
징크스는 아니고
그냥 그런 법칙이 있습니다
그리고 항공기 무사히 착륙을 마쳤습니다
10,876km를 날아왔네요
한국과의 시차는 13시간이 나고요
김포에서 새벽부터 출발해서
하네다에서 긴 시간 환승을 하고 왔는데도
시차 덕분에 놀랍게도 같은 날입니다
근데 돌아갈 때는, 그만큼 까먹어요
델타항공의 본진 JFK
델타의 항공기들이 도열에 있고요
젯블루 뒤로 뉴욕의 마천루가 보입니다
일본항공이 원월드 항공사잖아요
그래서 원월드가 쓰고 있는 8터미널로 주기하러 갑니다
예전엔 1터미널을 썼었는데요
23년부터 8터미널로 옮겨왔어요
원월드~, 카타르항공, 영국항공, 아메리칸이 보입니다
그리고 이제 로얄 요르단항공 옆에
일본항공 A350-1000 주기를 마쳤습니다
(띵~)
벨트 해제음이 울리고, 이제 일어나 볼게요
아쉽습니다 아쉽고 아쉬워요
내리기 전에 오늘 뒹굴거렸던 제 좌석
이거 한 번 더 살펴보고요
이게 좌석 파티션이 엄청 높아서
정말로 이거 누가 탔는지
아예 파악조차 어려웠습니다
앞으로의 일등석은 이렇게 프라이빗함이 강조되는 부분으로 가는 게 확실한 것 같습니다
자, 그럼 하기하도록 하겠습니다
황홀한 경험이었어요
12시간 비행 정말 짧게 느껴졌습니다
오늘 일본항공 최신 일등석 후기를 보셨는데요
가성비로는 사실 아멕스 MR 마일리지 털어서 타면
혜자 그 자체입니다
제가 델타원을 타느라
13만마일 정도 쏟아부었는데 ! (13만~~~~)
그냥 캐세이로 일본항공 타세요 일본항공
그리고 대망의 하드웨어
솔직히 제가 그동안은
일등석은 에티하드 아파트먼트가 짱이다!
싱가포르 항공 스위트가 넘사벽이다
이런 소리를 많이 했었는데요
단독 좌석 기준으로 봤을 땐
이게 1-1 배열이 아님에도 불구하고
일본항공 일등석이 개인적으로는 제일 괜찮았던 것 같아요
에티하드 아파트먼트 같은 경우는
분위기 괜찮은 중동 부자 사무실 같은 느낌
그 다음에 싱가포르 항공은
회장님 집무실 같은 느낌
근데 이 일본항공은 앞선 두 항공사랑은 결이 완전히 다른
그냥 다다미방 같은 료칸 바이브입니다
가장 중요한 잠자는 면적 기준으로 넘사기도 하고요
다 필요 없고, 그냥 편한 게 짱이다
넓은 침대에서 그냥 대자로 뻗고 싶다
이러시면 무조건 일본항공인 것 같아요
그리고 술을 좋아하신다면 살롱,
라인업도 해자고요
물론 단점도 있습니다
아까 보셨다시피
기내식의 양이 이게 무슨 소식좌들을 위한 코스요리인 줄 알았습니다
아 이게 그 파인다이닝인가?
그릇 수만 많지 배가 안 차요 배가
저처럼 많이 드시는 분들은
타자마자 단품 메뉴판 정독하셔가지고
계속 시키셔야 됩니다
안 그러면 배고픈 일등석이 될 수가 있어요
아무튼 결론적으로 일본항공 일등석은
겉보기엔 명품으로 치장하거나
샤워실 같은 화려한 퍼포먼스의 일등석은 아니지만
좌석이나 침구,
거기다가 프라이빗함까지
기본기를 극한으로 끌어올린 일등석이었던 것 같습니다
마일리지 발권이면 무조건 잡고 타는 게 좋고요
현금 850만원이면 좀 고민되겠지만
마일리지로 탄다면 아무튼 이만한 게 없습니다
저도 한 번 더 타야겠습니다
아니 무조건 탑니다
오늘 후기는 여기까지였습니다
궁금하신 거 있으시면 댓글 남겨주시고요
그럼 다음에 또 항공 호텔 후기로 찾아뵙겠습니다
감사합니다
안녕히 계세요
```

### summaries/uJT_V5dS7zA.json

```json
{
  "ok": true,
  "videoId": "uJT_V5dS7zA",
  "metadata": {
    "videoId": "uJT_V5dS7zA",
    "title": "일론 머스크는 K-통신사를 위협할 수 있을까? 스타링크 언빡싱&간단사용기!",
    "duration": "16:50",
    "publishDate": "2026-02-18",
    "nativeChapters": []
  },
  "segments": [
    {
      "text": "이놈은 보냈고 이놈은 골체 아프고",
      "startSeconds": 0.04,
      "durationSeconds": 4.68
    },
    {
      "text": "이놈은 일단 모르겠고 넌 날 배신하지",
      "startSeconds": 2.399,
      "durationSeconds": 2.96
    },
    {
      "text": "않을 거지?",
      "startSeconds": 4.72,
      "durationSeconds": 3.88
    },
    {
      "text": ">> 나도 몰라.",
      "startSeconds": 5.359,
      "durationSeconds": 3.241
    },
    {
      "text": "안녕하세요. 이서비입니다. 오늘은",
      "startSeconds": 9.88,
      "durationSeconds": 3.28
    },
    {
      "text": "진짜 저한테 매우 매우 매우 매우",
      "startSeconds": 11.48,
      "durationSeconds": 3.44
    },
    {
      "text": "매우 매우 매우 매우 매우 필요했던",
      "startSeconds": 13.16,
      "durationSeconds": 4.76
    },
    {
      "text": "스타링크를 언박싱하는 날이에요. 아",
      "startSeconds": 14.92,
      "durationSeconds": 5.56
    },
    {
      "text": "스타링크 저는 이게 진짜 필요했던",
      "startSeconds": 17.92,
      "durationSeconds": 4.4
    },
    {
      "text": "이유가 뭐냐면 제가 예전에 한번",
      "startSeconds": 20.48,
      "durationSeconds": 3.719
    },
    {
      "text": "유심을 꼽을 수 있는 공유기를 소개한",
      "startSeconds": 22.32,
      "durationSeconds": 3.64
    },
    {
      "text": "적이 있습니다. 그럴 산 이유도 제가",
      "startSeconds": 24.199,
      "durationSeconds": 3.561
    },
    {
      "text": "레이싱 경기할 때 서킷에서는 우리가",
      "startSeconds": 25.96,
      "durationSeconds": 3.479
    },
    {
      "text": "아스팔트 위에서 수많은 컴퓨터로",
      "startSeconds": 27.76,
      "durationSeconds": 3.2
    },
    {
      "text": "데이터를 실시간으로 봐야 되거든요.",
      "startSeconds": 29.439,
      "durationSeconds": 3.081
    },
    {
      "text": "그렇게 오픈된 공간에서는 와이파이가",
      "startSeconds": 30.96,
      "durationSeconds": 3.48
    },
    {
      "text": "없기 때문에 그런게 필요했었죠. 근데",
      "startSeconds": 32.52,
      "durationSeconds": 3.44
    },
    {
      "text": "막상도 써 보니까 걔가 포지",
      "startSeconds": 34.44,
      "durationSeconds": 3.6
    },
    {
      "text": "기반에다가 너무 느리기도 하고 핸드폰",
      "startSeconds": 35.96,
      "durationSeconds": 3.84
    },
    {
      "text": "테더링처럼 그걸 공유기로 만들어 준",
      "startSeconds": 38.04,
      "durationSeconds": 3.32
    },
    {
      "text": "제품이란 말이에요. 그래서 여러대로",
      "startSeconds": 39.8,
      "durationSeconds": 3.4
    },
    {
      "text": "쓰면 또 많이 버벅이기도 했습니다.",
      "startSeconds": 41.36,
      "durationSeconds": 3.12
    },
    {
      "text": "그래서 작년에 경기를 끝내고 나서",
      "startSeconds": 43.2,
      "durationSeconds": 3.96
    },
    {
      "text": "이제 어떻게 하면 좋을까 하다가 마침",
      "startSeconds": 44.48,
      "durationSeconds": 4.32
    },
    {
      "text": "스타링크 서비스가 시작되었고",
      "startSeconds": 47.16,
      "durationSeconds": 3.399
    },
    {
      "text": "와이파이가 없는 환경에서 다소의",
      "startSeconds": 48.8,
      "durationSeconds": 4.04
    },
    {
      "text": "컴퓨터를 써야 할 상황에서 매우매우",
      "startSeconds": 50.559,
      "durationSeconds": 4
    },
    {
      "text": "좋을 것 같아서 작년 12월 4일",
      "startSeconds": 52.84,
      "durationSeconds": 3.239
    },
    {
      "text": "한국 서비스 런칭을 하자마자",
      "startSeconds": 54.559,
      "durationSeconds": 3.441
    },
    {
      "text": "구입했습니다. 그래서 언박싱 하는",
      "startSeconds": 56.079,
      "durationSeconds": 3.841
    },
    {
      "text": "거는 지금 2월이긴 하지만 12월",
      "startSeconds": 58,
      "durationSeconds": 3.64
    },
    {
      "text": "4일에 구입하고 작년에 도착했던 거",
      "startSeconds": 59.92,
      "durationSeconds": 3.799
    },
    {
      "text": "같아요. 그리고 얘는 택배로 바로",
      "startSeconds": 61.64,
      "durationSeconds": 4.2
    },
    {
      "text": "미국에서 왔습니다. 심지어 스페이스",
      "startSeconds": 63.719,
      "durationSeconds": 3.801
    },
    {
      "text": "X에서 왔어요. 스페이스 X에서.",
      "startSeconds": 65.84,
      "durationSeconds": 3.04
    },
    {
      "text": "그리고이 스타링크라는 거는 우리가",
      "startSeconds": 67.52,
      "durationSeconds": 2.68
    },
    {
      "text": "이제 브랜드명으로 많이 알려져",
      "startSeconds": 68.88,
      "durationSeconds": 3.2
    },
    {
      "text": "있잖아요.이 스타링크 서비스는 실제로",
      "startSeconds": 70.2,
      "durationSeconds": 3.36
    },
    {
      "text": "스페이스 X에서 서비스를 하는",
      "startSeconds": 72.08,
      "durationSeconds": 2.96
    },
    {
      "text": "거예요. 아무튼 이제 스타링크를 쓰기",
      "startSeconds": 73.56,
      "durationSeconds": 3.36
    },
    {
      "text": "위해서는 요렇게 이제 기본적인 베이스",
      "startSeconds": 75.04,
      "durationSeconds": 3.24
    },
    {
      "text": "스테이션이라고 해야 되나? 요거를",
      "startSeconds": 76.92,
      "durationSeconds": 2.68
    },
    {
      "text": "구입해야 됩니다. 그러니까 이제",
      "startSeconds": 78.28,
      "durationSeconds": 2.92
    },
    {
      "text": "수많은 위성이 하늘에 있고 그",
      "startSeconds": 79.6,
      "durationSeconds": 3.68
    },
    {
      "text": "위성이랑 통신을 하기 위한 옛날에",
      "startSeconds": 81.2,
      "durationSeconds": 3.72
    },
    {
      "text": "우리 그 스카이라이프 이런 거 보면",
      "startSeconds": 83.28,
      "durationSeconds": 3.24
    },
    {
      "text": "접시 있잖아요. 그런 것처럼 수발신",
      "startSeconds": 84.92,
      "durationSeconds": 3
    },
    {
      "text": "할 수 있는 그 장비가 필요해요.",
      "startSeconds": 86.52,
      "durationSeconds": 3.239
    },
    {
      "text": "홈페이지에서도 보니까 뭐 미니, 미니",
      "startSeconds": 87.92,
      "durationSeconds": 3.4
    },
    {
      "text": "X 여러 가지 제품들이 엄청",
      "startSeconds": 89.759,
      "durationSeconds": 3.441
    },
    {
      "text": "많았었는데 얘는 이제 스탠더드",
      "startSeconds": 91.32,
      "durationSeconds": 3.6
    },
    {
      "text": "3세대라는 모델입니다. 한국에서",
      "startSeconds": 93.2,
      "durationSeconds": 3.559
    },
    {
      "text": "아직까지 얘만 팔고 있나 보더라고요.",
      "startSeconds": 94.92,
      "durationSeconds": 4.04
    },
    {
      "text": "그리고 얘가 초기 하드웨어 구가가",
      "startSeconds": 96.759,
      "durationSeconds": 4.64
    },
    {
      "text": "조금 비싸요. 거의 한 55만 원",
      "startSeconds": 98.96,
      "durationSeconds": 4.88
    },
    {
      "text": "줬나? 생각보다 꽤 비쌉니다. 우리가",
      "startSeconds": 101.399,
      "durationSeconds": 4.161
    },
    {
      "text": "한국에서 인터넷을 개통하면 50만",
      "startSeconds": 103.84,
      "durationSeconds": 3.8
    },
    {
      "text": "원을 받아도 모질한데 얘는 오히려",
      "startSeconds": 105.56,
      "durationSeconds": 3.8
    },
    {
      "text": "50만 원을 더 내야 돼요. 아,",
      "startSeconds": 107.64,
      "durationSeconds": 4.24
    },
    {
      "text": "뜯기 힘들다. 뭐야 이거? 제대로 안",
      "startSeconds": 109.36,
      "durationSeconds": 4.119
    },
    {
      "text": "뜯기는데.",
      "startSeconds": 111.88,
      "durationSeconds": 5
    },
    {
      "text": "어? 뭐야?이야",
      "startSeconds": 113.479,
      "durationSeconds": 3.401
    },
    {
      "text": "뭐야? 이거 양옆으로 다 뜯어야",
      "startSeconds": 118.399,
      "durationSeconds": 5.36
    },
    {
      "text": "되는데요.",
      "startSeconds": 120.759,
      "durationSeconds": 3
    },
    {
      "text": "양옆으로",
      "startSeconds": 125.28,
      "durationSeconds": 3
    },
    {
      "text": "뜯는게 쉽 쉽지 않네.이야",
      "startSeconds": 131.319,
      "durationSeconds": 4.081
    },
    {
      "text": "떴습니다. 었습니다. 뜯었습니다.",
      "startSeconds": 139,
      "durationSeconds": 4.16
    },
    {
      "text": "뜯어 볼게요. 엄박심 심불하네.",
      "startSeconds": 140.319,
      "durationSeconds": 5
    },
    {
      "text": "아니, 근데 이게 계속이 스타링크",
      "startSeconds": 143.16,
      "durationSeconds": 3.88
    },
    {
      "text": "스페이스엑스 테슬라 일런버스가",
      "startSeconds": 145.319,
      "durationSeconds": 3.481
    },
    {
      "text": "생각나잖아요. 그래서 이제 이것도",
      "startSeconds": 147.04,
      "durationSeconds": 3.279
    },
    {
      "text": "뭔가 전반적인 하드웨어도 약간",
      "startSeconds": 148.8,
      "durationSeconds": 3.12
    },
    {
      "text": "테슬라스러운 느낌이 있어요. 약간",
      "startSeconds": 150.319,
      "durationSeconds": 3.481
    },
    {
      "text": "사이버트럭의 그 각진 느낌이 있기도",
      "startSeconds": 151.92,
      "durationSeconds": 3.599
    },
    {
      "text": "하고 이런 재질 요런게 약간 좀",
      "startSeconds": 153.8,
      "durationSeconds": 4.24
    },
    {
      "text": "테슬라에서 볼 수 있을 것 같은 와,",
      "startSeconds": 155.519,
      "durationSeconds": 4.961
    },
    {
      "text": "크다 커. 그냥 한 27in 정도",
      "startSeconds": 158.04,
      "durationSeconds": 4.119
    },
    {
      "text": "되는 모니터가 하나 있는듯한",
      "startSeconds": 160.48,
      "durationSeconds": 4.2
    },
    {
      "text": "느낌입니다. 그다음에 셋업 관련된",
      "startSeconds": 162.159,
      "durationSeconds": 5.201
    },
    {
      "text": "거랑 설치하는 방식이 그림으로",
      "startSeconds": 164.68,
      "durationSeconds": 5.04
    },
    {
      "text": "있습니다.",
      "startSeconds": 167.36,
      "durationSeconds": 4.2
    },
    {
      "text": "스타링크 앱도 지금 받을게요. 이렇게",
      "startSeconds": 169.72,
      "durationSeconds": 4.239
    },
    {
      "text": "이제 앱 받으면서 볼게요. 스타링크를",
      "startSeconds": 171.56,
      "durationSeconds": 4.92
    },
    {
      "text": "이제 뒷면에 받침대 같은 걸 펴고 아",
      "startSeconds": 173.959,
      "durationSeconds": 4.28
    },
    {
      "text": "이게 06이다. 이게 06이네.",
      "startSeconds": 176.48,
      "durationSeconds": 3.839
    },
    {
      "text": "안테나를 공유기에 연결하고 파워를 또",
      "startSeconds": 178.239,
      "durationSeconds": 3.561
    },
    {
      "text": "공유기에 연결하고 이런 식으로 해서",
      "startSeconds": 180.319,
      "durationSeconds": 3.84
    },
    {
      "text": "케이블을 연결해 주고요. 또 설치가",
      "startSeconds": 181.8,
      "durationSeconds": 4.799
    },
    {
      "text": "좋은 환경이라면 하늘을 뻥 뚫려서",
      "startSeconds": 184.159,
      "durationSeconds": 3.8
    },
    {
      "text": "보고 있어도 됩니다. 장애물이 있으면",
      "startSeconds": 186.599,
      "durationSeconds": 3.2
    },
    {
      "text": "전파 수신이 좀 약할 수 있다 보니까",
      "startSeconds": 187.959,
      "durationSeconds": 4.161
    },
    {
      "text": "이렇게 뭐 어떻게 하면 된다.",
      "startSeconds": 189.799,
      "durationSeconds": 4.601
    },
    {
      "text": "오, 안에도 깔끔하게 잘 돼 있다.",
      "startSeconds": 192.12,
      "durationSeconds": 4.039
    },
    {
      "text": "이건 뭐야? 아, 이게 062이네.",
      "startSeconds": 194.4,
      "durationSeconds": 4.479
    },
    {
      "text": "이게 062. 어, 오, 062에",
      "startSeconds": 196.159,
      "durationSeconds": 4.241
    },
    {
      "text": "렌도 있네. 램포트도 062의",
      "startSeconds": 198.879,
      "durationSeconds": 3.321
    },
    {
      "text": "RJ45. 우리 흔히 볼 수 있는",
      "startSeconds": 200.4,
      "durationSeconds": 5.08
    },
    {
      "text": "램포트도 있습니다. 또 보자. 야,",
      "startSeconds": 202.2,
      "durationSeconds": 5.2
    },
    {
      "text": "케이블 두께하고 이거 장난 아닌데요.",
      "startSeconds": 205.48,
      "durationSeconds": 3.839
    },
    {
      "text": "일반 랜보다 조금 더 두꺼운 거",
      "startSeconds": 207.4,
      "durationSeconds": 3.839
    },
    {
      "text": "같습니다. 그리고 얘가 이제 눈이나",
      "startSeconds": 209.319,
      "durationSeconds": 3.64
    },
    {
      "text": "비 올 때 쓸 수는 있거든요. 물론",
      "startSeconds": 211.239,
      "durationSeconds": 3.321
    },
    {
      "text": "이제 통신 상태가 좋지 않겠지만",
      "startSeconds": 212.959,
      "durationSeconds": 3.241
    },
    {
      "text": "외부에서도 쓸 수 있게 이렇게 실링",
      "startSeconds": 214.56,
      "durationSeconds": 3.16
    },
    {
      "text": "처리가 되어 있어요. 방수를 위해서",
      "startSeconds": 216.2,
      "durationSeconds": 3
    },
    {
      "text": "실링 처리가 되어 있는 거겠죠.",
      "startSeconds": 217.72,
      "durationSeconds": 4
    },
    {
      "text": "그리고 이제요 RG45 랭커 부분 또",
      "startSeconds": 219.2,
      "durationSeconds": 4.2
    },
    {
      "text": "금속으로 되게 좋게 만들었습니다.",
      "startSeconds": 221.72,
      "durationSeconds": 4.48
    },
    {
      "text": "그리고 파워 케이블도 한국 플러그에",
      "startSeconds": 223.4,
      "durationSeconds": 4.68
    },
    {
      "text": "맞게 주고요. 이것 이게 파워",
      "startSeconds": 226.2,
      "durationSeconds": 3.92
    },
    {
      "text": "어댑트네. 게이밍 노트북 보면 전력을",
      "startSeconds": 228.08,
      "durationSeconds": 3.48
    },
    {
      "text": "많이 먹어서 파워 어댑터가 크잖아요.",
      "startSeconds": 230.12,
      "durationSeconds": 3.199
    },
    {
      "text": "그런 것처럼 얘도 있습니다. 얘 같은",
      "startSeconds": 231.56,
      "durationSeconds": 4.2
    },
    {
      "text": "경우에는 195W 출력되고 IP",
      "startSeconds": 233.319,
      "durationSeconds": 4.2
    },
    {
      "text": "66등급 타이퍼라고 되어 있어요.",
      "startSeconds": 235.76,
      "durationSeconds": 3.24
    },
    {
      "text": "그러니까 어느 정도 방수가 되긴 되는",
      "startSeconds": 237.519,
      "durationSeconds": 2.72
    },
    {
      "text": "거예요. 네. 아무튼 이렇게 있고",
      "startSeconds": 239,
      "durationSeconds": 3.36
    },
    {
      "text": "파워 케이블 연결하는 곳에도 방수가",
      "startSeconds": 240.239,
      "durationSeconds": 5.481
    },
    {
      "text": "되어 있습니다. 음. 오.",
      "startSeconds": 242.36,
      "durationSeconds": 5.4
    },
    {
      "text": "자, 화로를 여기 연결하는 거죠?",
      "startSeconds": 245.72,
      "durationSeconds": 4.04
    },
    {
      "text": "여기 여기도 방수 처리가 다 되어",
      "startSeconds": 247.76,
      "durationSeconds": 3.679
    },
    {
      "text": "있고요. 그다음에 케이블도 연결해",
      "startSeconds": 249.76,
      "durationSeconds": 6.8
    },
    {
      "text": "줄게요. 미리. 네.이 여기 연결하고",
      "startSeconds": 251.439,
      "durationSeconds": 5.121
    },
    {
      "text": "케이블을 연결했습니다. 그리고 나서",
      "startSeconds": 256.6,
      "durationSeconds": 5.319
    },
    {
      "text": "여기 뒤에 케이블을 꽂게요.",
      "startSeconds": 258.84,
      "durationSeconds": 5.919
    },
    {
      "text": "예, 케이블 꽂았습니다. 자, 앱해",
      "startSeconds": 261.919,
      "durationSeconds": 6
    },
    {
      "text": "봅시다. 앱 설정 시작 스탠더드 미니",
      "startSeconds": 264.759,
      "durationSeconds": 5.801
    },
    {
      "text": "퍼포먼스 있는데 스탠더드고요. 최적의",
      "startSeconds": 267.919,
      "durationSeconds": 4.56
    },
    {
      "text": "위치 찾기 전망이 탁 트여 있습니다.",
      "startSeconds": 270.56,
      "durationSeconds": 3.12
    },
    {
      "text": "아, 이게 실내선 안 될 것 같은데",
      "startSeconds": 272.479,
      "durationSeconds": 2.44
    },
    {
      "text": "제가 저기 저기 한번 설치해 볼게요.",
      "startSeconds": 273.68,
      "durationSeconds": 5.72
    },
    {
      "text": "저기 창문에 여기서 그래도 창 창밖",
      "startSeconds": 274.919,
      "durationSeconds": 6.641
    },
    {
      "text": ">> 자 세팅 한번 해 봅시다. 전망이 탁",
      "startSeconds": 279.4,
      "durationSeconds": 3.56
    },
    {
      "text": "튀어져 있지 않지만 일단 이제",
      "startSeconds": 281.56,
      "durationSeconds": 2.56
    },
    {
      "text": "실내에서 한번 테스트를 해 봐야",
      "startSeconds": 282.96,
      "durationSeconds": 3.32
    },
    {
      "text": "되니까 어디에 설치하시겠어요? 실내",
      "startSeconds": 284.12,
      "durationSeconds": 3.68
    },
    {
      "text": "원래 하면 안 되는데 발코니 그냥",
      "startSeconds": 286.28,
      "durationSeconds": 4.44
    },
    {
      "text": "할게. 발코니 아 오 카메라로 이걸",
      "startSeconds": 287.8,
      "durationSeconds": 5.08
    },
    {
      "text": "알려주나 보다. 오 방향을 찾는데도",
      "startSeconds": 290.72,
      "durationSeconds": 4.28
    },
    {
      "text": "사용된다. 개방된 공간 뭐 이렇게",
      "startSeconds": 292.88,
      "durationSeconds": 4.599
    },
    {
      "text": "해서 하고",
      "startSeconds": 295,
      "durationSeconds": 5.479
    },
    {
      "text": "우와",
      "startSeconds": 297.479,
      "durationSeconds": 3
    },
    {
      "text": "와 와 야 씨",
      "startSeconds": 300.84,
      "durationSeconds": 4.88
    },
    {
      "text": "오는",
      "startSeconds": 304.08,
      "durationSeconds": 3.119
    },
    {
      "text": "거 같지 않을까요? 아, 근데 이게",
      "startSeconds": 305.72,
      "durationSeconds": 5.479
    },
    {
      "text": "7선이 안 되나 보다.",
      "startSeconds": 307.199,
      "durationSeconds": 6.56
    },
    {
      "text": "아, 360도로 다 뭐 커버를 해야",
      "startSeconds": 311.199,
      "durationSeconds": 2.801
    },
    {
      "text": "되네.",
      "startSeconds": 313.759,
      "durationSeconds": 1.641
    },
    {
      "text": ">> 아, 그냥 일단은 넘어가 보겠습니다.",
      "startSeconds": 314,
      "durationSeconds": 3.52
    },
    {
      "text": "이제 설치 가이드는 제외하고 그냥",
      "startSeconds": 315.4,
      "durationSeconds": 3.76
    },
    {
      "text": "이제 잘했다 치고 한번 해 볼게요.",
      "startSeconds": 317.52,
      "durationSeconds": 3
    },
    {
      "text": "네, 스타링크가 전에 연결되어",
      "startSeconds": 319.16,
      "durationSeconds": 4.159
    },
    {
      "text": "있습니다. 스타링크 와이파이 연결.",
      "startSeconds": 320.52,
      "durationSeconds": 4.64
    },
    {
      "text": "오, 스타링크 뜬다. 오, 예,",
      "startSeconds": 323.319,
      "durationSeconds": 3.521
    },
    {
      "text": "켜졌어. 켜졌어. 스타링크 보완되지",
      "startSeconds": 325.16,
      "durationSeconds": 4.4
    },
    {
      "text": "않는 네트워크라고 하지만 켜졌고 오",
      "startSeconds": 326.84,
      "durationSeconds": 4.799
    },
    {
      "text": "페어링 성공. 위성 검색 중.",
      "startSeconds": 329.56,
      "durationSeconds": 3.8
    },
    {
      "text": "스링크가 위성을 찾고 있습니다. 하늘",
      "startSeconds": 331.639,
      "durationSeconds": 3.441
    },
    {
      "text": "전체가 잘 보이는지 확인하세요.",
      "startSeconds": 333.36,
      "durationSeconds": 3.36
    },
    {
      "text": "와이파이 설정도 여기서 따로 할 수",
      "startSeconds": 335.08,
      "durationSeconds": 3
    },
    {
      "text": "있나 봐요. 오, 네. 스타링크",
      "startSeconds": 336.72,
      "durationSeconds": 3.56
    },
    {
      "text": "와이파이 이름이랑 비보 설정할 수",
      "startSeconds": 338.08,
      "durationSeconds": 5.92
    },
    {
      "text": "있고 속도 테스트.",
      "startSeconds": 340.28,
      "durationSeconds": 5.24
    },
    {
      "text": "예, 지금 인터넷 연결이 지금 안 돼",
      "startSeconds": 344,
      "durationSeconds": 4.52
    },
    {
      "text": "갖고.",
      "startSeconds": 345.52,
      "durationSeconds": 3
    },
    {
      "text": "야, 오. 야, 진짜 야외에서 사용할",
      "startSeconds": 348.68,
      "durationSeconds": 3.44
    },
    {
      "text": "때 이제 눈 올 수도 있잖아요.",
      "startSeconds": 350.6,
      "durationSeconds": 3.24
    },
    {
      "text": "안테나 열선이 있어서 눈 녹임면 더",
      "startSeconds": 352.12,
      "durationSeconds": 3.359
    },
    {
      "text": "돼요. 수면 모드. 수면 모드 뭐야?",
      "startSeconds": 353.84,
      "durationSeconds": 3.479
    },
    {
      "text": "수면 모드일 때 인터넷 연결을",
      "startSeconds": 355.479,
      "durationSeconds": 3.521
    },
    {
      "text": "제공하지 않으면서 전력을 아끼는 거",
      "startSeconds": 357.319,
      "durationSeconds": 3.88
    },
    {
      "text": "같아요. 자, 일단 위성을 검색하고",
      "startSeconds": 359,
      "durationSeconds": 3.759
    },
    {
      "text": "있어요. 위성. 근데 이게 실내선는",
      "startSeconds": 361.199,
      "durationSeconds": 3
    },
    {
      "text": "딱 봐도 안 되겠네요.요 스타링크",
      "startSeconds": 362.759,
      "durationSeconds": 2.921
    },
    {
      "text": "같은 경우에는 이미 많은 분들이 알고",
      "startSeconds": 364.199,
      "durationSeconds": 2.801
    },
    {
      "text": "있긴 하지만 그래도 한번 다시 보고",
      "startSeconds": 365.68,
      "durationSeconds": 3.519
    },
    {
      "text": "가잖아요. 원래 통신을 하기 위해선",
      "startSeconds": 367,
      "durationSeconds": 4.199
    },
    {
      "text": "케이블을 바닥에 닦깝니다. 바다에선",
      "startSeconds": 369.199,
      "durationSeconds": 3.761
    },
    {
      "text": "해적 케이블을 깔기도 하고 육지에서는",
      "startSeconds": 371.199,
      "durationSeconds": 3.44
    },
    {
      "text": "이제 땅속이 묻으면서 케이블을 다",
      "startSeconds": 372.96,
      "durationSeconds": 3.44
    },
    {
      "text": "깔잖아요. 그렇게 케이블을 깔고 나서",
      "startSeconds": 374.639,
      "durationSeconds": 3.881
    },
    {
      "text": "기지국을 만들고 거기서 통신을 하기",
      "startSeconds": 376.4,
      "durationSeconds": 4.32
    },
    {
      "text": "위해 쏴줬다면 스타링크는 위성 통신",
      "startSeconds": 378.52,
      "durationSeconds": 4.119
    },
    {
      "text": "방식을 사용해요. 스타링크라는 이름",
      "startSeconds": 380.72,
      "durationSeconds": 4.199
    },
    {
      "text": "자체도 이제 별길이 링크 연결이 되어",
      "startSeconds": 382.639,
      "durationSeconds": 3.601
    },
    {
      "text": "있다는 뜻이잖아요. 그런 것과",
      "startSeconds": 384.919,
      "durationSeconds": 2.641
    },
    {
      "text": "비슷하게 얘가 작동을 하는 거죠.",
      "startSeconds": 386.24,
      "durationSeconds": 3.239
    },
    {
      "text": "그럼 기존에 위성 통신이 없었냐?",
      "startSeconds": 387.56,
      "durationSeconds": 3.52
    },
    {
      "text": "당연히 있습니다. 다만 이제 가격이",
      "startSeconds": 389.479,
      "durationSeconds": 3.241
    },
    {
      "text": "비싸기도 하고 속도도 느리다 보니까",
      "startSeconds": 391.08,
      "durationSeconds": 3.8
    },
    {
      "text": "일반 사용자는 사실상 거의 쓸 일이",
      "startSeconds": 392.72,
      "durationSeconds": 4.039
    },
    {
      "text": "없었죠. 딜레이도 있다 보니까 게임",
      "startSeconds": 394.88,
      "durationSeconds": 3.68
    },
    {
      "text": "이런 건 아예 꿈도 꿀 수 없었고요.",
      "startSeconds": 396.759,
      "durationSeconds": 3.681
    },
    {
      "text": "근데 스타링크는 그러한 위성통신의",
      "startSeconds": 398.56,
      "durationSeconds": 3.32
    },
    {
      "text": "단점을 해결하기 위해서 몇 가지",
      "startSeconds": 400.44,
      "durationSeconds": 3.199
    },
    {
      "text": "개선이 있었습니다. 기존 위성통신이",
      "startSeconds": 401.88,
      "durationSeconds": 3.159
    },
    {
      "text": "느린 이유가 뭐냐면 약 한",
      "startSeconds": 403.639,
      "durationSeconds": 3.68
    },
    {
      "text": "36,000km 정도 위에 있거든요.",
      "startSeconds": 405.039,
      "durationSeconds": 4.121
    },
    {
      "text": "물리적으로 지면이랑 거리가 멀기",
      "startSeconds": 407.319,
      "durationSeconds": 3.681
    },
    {
      "text": "때문에 속도가 느렸고요. 또 위성이",
      "startSeconds": 409.16,
      "durationSeconds": 3.52
    },
    {
      "text": "정지계도 있잖아요. 그래서 신호가",
      "startSeconds": 411,
      "durationSeconds": 3.08
    },
    {
      "text": "지면까지 왔다 갔다 하는데",
      "startSeconds": 412.68,
      "durationSeconds": 3
    },
    {
      "text": "7만2,000km 정도를 이동해야",
      "startSeconds": 414.08,
      "durationSeconds": 3.76
    },
    {
      "text": "되다 보니까 딜레이가 한 600m가",
      "startSeconds": 415.68,
      "durationSeconds": 3.639
    },
    {
      "text": "나온다고 해요. 그래서 스테링크는",
      "startSeconds": 417.84,
      "durationSeconds": 3.28
    },
    {
      "text": "속도를 계산하기 위해서 일단 위성의",
      "startSeconds": 419.319,
      "durationSeconds": 3.521
    },
    {
      "text": "개드를 적게도 계략 한 550km",
      "startSeconds": 421.12,
      "durationSeconds": 3.24
    },
    {
      "text": "정도라고 하거든요. 그 정도까지",
      "startSeconds": 422.84,
      "durationSeconds": 3.32
    },
    {
      "text": "낮춰서 속도를 많이 높혔고요. 또 전",
      "startSeconds": 424.36,
      "durationSeconds": 3.519
    },
    {
      "text": "세계 지구를 커버하기 위해 스페이스",
      "startSeconds": 426.16,
      "durationSeconds": 3.52
    },
    {
      "text": "X로 수많은 위상을 쏘면서 커버를 해",
      "startSeconds": 427.879,
      "durationSeconds": 3.481
    },
    {
      "text": "버린 거죠. 공력이 보면 이제 메시로",
      "startSeconds": 429.68,
      "durationSeconds": 3
    },
    {
      "text": "연결되는 거 있잖아요. 그런 것처럼",
      "startSeconds": 431.36,
      "durationSeconds": 3.239
    },
    {
      "text": "이제 레이저로 통신하고 또 안테나도",
      "startSeconds": 432.68,
      "durationSeconds": 3.72
    },
    {
      "text": "자동으로 추적하면서 지금처럼 연결",
      "startSeconds": 434.599,
      "durationSeconds": 3.521
    },
    {
      "text": "최적화라든지 여러 가지를 개선하면서",
      "startSeconds": 436.4,
      "durationSeconds": 3.359
    },
    {
      "text": "기존 위성 통신의 단점을 어느 정도",
      "startSeconds": 438.12,
      "durationSeconds": 3.24
    },
    {
      "text": "해결했습니다. 그러니까 기존에 땅을",
      "startSeconds": 439.759,
      "durationSeconds": 3.481
    },
    {
      "text": "파서 케이블로 묻어서 커버리지를",
      "startSeconds": 441.36,
      "durationSeconds": 3.679
    },
    {
      "text": "넓혔다면 스타링크는 그냥 하늘의",
      "startSeconds": 443.24,
      "durationSeconds": 3.56
    },
    {
      "text": "케이블을 깔아버렸다라고 이해하면 좀",
      "startSeconds": 445.039,
      "durationSeconds": 3.28
    },
    {
      "text": "더 쉬울까요? 대신 스타링크처럼",
      "startSeconds": 446.8,
      "durationSeconds": 3.16
    },
    {
      "text": "위성을 너무 많이 쏟다 보니까 별",
      "startSeconds": 448.319,
      "durationSeconds": 3.361
    },
    {
      "text": "사진 찍으시는 분들은이 위성이 계속",
      "startSeconds": 449.96,
      "durationSeconds": 3.519
    },
    {
      "text": "걸리다 보니까 이슈가 있기도 했었죠.",
      "startSeconds": 451.68,
      "durationSeconds": 3.88
    },
    {
      "text": "근데 또 스타링크가 한국에서 이렇게",
      "startSeconds": 453.479,
      "durationSeconds": 3.921
    },
    {
      "text": "런칭을 했다고 해도 크게 관심이 없는",
      "startSeconds": 455.56,
      "durationSeconds": 3.759
    },
    {
      "text": "이유가 뭐냐면 한국처럼 땅덩어리가",
      "startSeconds": 457.4,
      "durationSeconds": 4.12
    },
    {
      "text": "작은 곳에서는 유선이나 무선이나 거의",
      "startSeconds": 459.319,
      "durationSeconds": 3.56
    },
    {
      "text": "안 터지는 곳이 없을 정도로",
      "startSeconds": 461.52,
      "durationSeconds": 3.04
    },
    {
      "text": "커브리지가 넓고 잘 깔려 있어요.",
      "startSeconds": 462.879,
      "durationSeconds": 3.04
    },
    {
      "text": "대신 이러한 스타링크는 이제",
      "startSeconds": 464.56,
      "durationSeconds": 3.24
    },
    {
      "text": "케이블이나 기지국을 깔 수 없는 것들",
      "startSeconds": 465.919,
      "durationSeconds": 3.84
    },
    {
      "text": "바다 산 오지 같은 곳에서 얘가 매우",
      "startSeconds": 467.8,
      "durationSeconds": 3.6
    },
    {
      "text": "유용한 거예요. 특히 한국이 아니라",
      "startSeconds": 469.759,
      "durationSeconds": 3.361
    },
    {
      "text": "미국처럼 땅덩어리가 매우 넓은",
      "startSeconds": 471.4,
      "durationSeconds": 3.639
    },
    {
      "text": "곳에서는 케이블로 유선을 다 깔려면",
      "startSeconds": 473.12,
      "durationSeconds": 3.519
    },
    {
      "text": "비용이나 효율이 떨어지잖아요. 그런",
      "startSeconds": 475.039,
      "durationSeconds": 3
    },
    {
      "text": "곳에서는 또 스타링크를 많이",
      "startSeconds": 476.639,
      "durationSeconds": 3
    },
    {
      "text": "사용한다고 하더라고요. 가격 같은",
      "startSeconds": 478.039,
      "durationSeconds": 3.201
    },
    {
      "text": "경우에도 위성을 쓴다고 해서 미친",
      "startSeconds": 479.639,
      "durationSeconds": 3.601
    },
    {
      "text": "듯이 비싸진 않습니다. 가장 저렴한게",
      "startSeconds": 481.24,
      "durationSeconds": 3.48
    },
    {
      "text": "주고용 라이트라고 해서 월",
      "startSeconds": 483.24,
      "durationSeconds": 3.16
    },
    {
      "text": "64,000원에 쓸 수 있고 얘는",
      "startSeconds": 484.72,
      "durationSeconds": 3.599
    },
    {
      "text": "대신 이제 피크 시간대 속도 제한이",
      "startSeconds": 486.4,
      "durationSeconds": 3.239
    },
    {
      "text": "좀 걸린다고 해요. 만약에 그 속도",
      "startSeconds": 488.319,
      "durationSeconds": 3.081
    },
    {
      "text": "제한이 안 걸린다면 8만7,000원에",
      "startSeconds": 489.639,
      "durationSeconds": 3.201
    },
    {
      "text": "쓸 수 있고요. 그게 아니라 나는",
      "startSeconds": 491.4,
      "durationSeconds": 3.12
    },
    {
      "text": "고정된 위치가 아니라 뭐 전 세계에",
      "startSeconds": 492.84,
      "durationSeconds": 3.359
    },
    {
      "text": "돌아다니면서 막 인터넷을 쓰거나 한다",
      "startSeconds": 494.52,
      "durationSeconds": 3.359
    },
    {
      "text": "그러면 100기가 쓰는게 월",
      "startSeconds": 496.199,
      "durationSeconds": 3.321
    },
    {
      "text": "7만2,000원이고요. 무지하는",
      "startSeconds": 497.879,
      "durationSeconds": 3.241
    },
    {
      "text": "14만4,000원이라고 합니다. 그럼",
      "startSeconds": 499.52,
      "durationSeconds": 3.44
    },
    {
      "text": "30일 무료 체험도 가능하다고 해요.",
      "startSeconds": 501.12,
      "durationSeconds": 5.24
    },
    {
      "text": "자, 그래서 이제 연결은 하고 있는데",
      "startSeconds": 502.96,
      "durationSeconds": 4.679
    },
    {
      "text": "결과적으로 이걸 하려면 밖에",
      "startSeconds": 506.36,
      "durationSeconds": 3.08
    },
    {
      "text": "나가야겠네. 실내서도 테스트해 보려고",
      "startSeconds": 507.639,
      "durationSeconds": 4.561
    },
    {
      "text": "했었는데 완전 뻥 뚫린 야외에서만",
      "startSeconds": 509.44,
      "durationSeconds": 4.56
    },
    {
      "text": "안테나로 이제 위성이랑 통신을 할 수",
      "startSeconds": 512.2,
      "durationSeconds": 3.48
    },
    {
      "text": "있어 갖고 한강 공원에 놨거든요.",
      "startSeconds": 514,
      "durationSeconds": 3.039
    },
    {
      "text": "그래서 여기서 한번 해 보려고요.",
      "startSeconds": 515.68,
      "durationSeconds": 4.839
    },
    {
      "text": "스타링크 예 들고 왔고요 파워뱅크도",
      "startSeconds": 517.039,
      "durationSeconds": 5.601
    },
    {
      "text": "하나 준비했어요.요 파워뱅크로",
      "startSeconds": 520.519,
      "durationSeconds": 4.801
    },
    {
      "text": "연결해서 야외에서 한번 해보려고",
      "startSeconds": 522.64,
      "durationSeconds": 4.12
    },
    {
      "text": "합니다. 여러분데 가서 테스트해",
      "startSeconds": 525.32,
      "durationSeconds": 4.32
    },
    {
      "text": "보죠. 여기 그 한광원에 뻥 뚫린",
      "startSeconds": 526.76,
      "durationSeconds": 4.48
    },
    {
      "text": "데가 있어요. 여기가 이제 장애물도",
      "startSeconds": 529.64,
      "durationSeconds": 4.4
    },
    {
      "text": "없고 하니까 여기서 해 볼까요?",
      "startSeconds": 531.24,
      "durationSeconds": 4.32
    },
    {
      "text": "아 이거 스타링크 하려고 여기 나온",
      "startSeconds": 534.04,
      "durationSeconds": 3.56
    },
    {
      "text": "사람 처음 나 처음일 거야. 이렇게",
      "startSeconds": 535.56,
      "durationSeconds": 4
    },
    {
      "text": "이렇게 요렇게 하고 얘가",
      "startSeconds": 537.6,
      "durationSeconds": 3.88
    },
    {
      "text": "공6이거든요. 공6기2. 안테나는",
      "startSeconds": 539.56,
      "durationSeconds": 4.32
    },
    {
      "text": "밖에 설치해 두고요. 공기만 끌어와서",
      "startSeconds": 541.48,
      "durationSeconds": 3.64
    },
    {
      "text": "이제 집에 설치하는 거죠. 자,",
      "startSeconds": 543.88,
      "durationSeconds": 3.6
    },
    {
      "text": "공유기도 그냥 근처에 두자. 근처에",
      "startSeconds": 545.12,
      "durationSeconds": 4.48
    },
    {
      "text": "두고. 어, 불 들어왔어. 불",
      "startSeconds": 547.48,
      "durationSeconds": 4.28
    },
    {
      "text": "들어왔어. 불 들어왔어. 자,",
      "startSeconds": 549.6,
      "durationSeconds": 3.919
    },
    {
      "text": "스타링크 앱으로 한번 해 보자.",
      "startSeconds": 551.76,
      "durationSeconds": 3.56
    },
    {
      "text": "스타링크 와이파이 연결해야 돼요.",
      "startSeconds": 553.519,
      "durationSeconds": 5.32
    },
    {
      "text": "공기랑 연결했고",
      "startSeconds": 555.32,
      "durationSeconds": 3.519
    },
    {
      "text": "와이파이 연결했는데 아,",
      "startSeconds": 559.04,
      "durationSeconds": 2.76
    },
    {
      "text": "초기화중이래. 초기화중. 기대되지",
      "startSeconds": 560.279,
      "durationSeconds": 3.081
    },
    {
      "text": "않나요? 오, 위성 검색 중이래.",
      "startSeconds": 561.8,
      "durationSeconds": 3.039
    },
    {
      "text": "위성. 위성. 하늘 전체가 잘",
      "startSeconds": 563.36,
      "durationSeconds": 3.24
    },
    {
      "text": "보이는지 확인하세요. 방향 좀",
      "startSeconds": 564.839,
      "durationSeconds": 4.961
    },
    {
      "text": "계산하네요. 방향 계산 중.",
      "startSeconds": 566.6,
      "durationSeconds": 5.239
    },
    {
      "text": "어, 이거 됐다. 어, 잠깐만.",
      "startSeconds": 569.8,
      "durationSeconds": 4.24
    },
    {
      "text": "스타링크의 방향이 25도 어긋나",
      "startSeconds": 571.839,
      "durationSeconds": 4.68
    },
    {
      "text": "있대요. 정렬해 볼까? 돌려서",
      "startSeconds": 574.04,
      "durationSeconds": 6.16
    },
    {
      "text": "테두리에 맞출. 뭐야?",
      "startSeconds": 576.519,
      "durationSeconds": 6.88
    },
    {
      "text": "오, 질린다. 야씨. 오. 야. 오,",
      "startSeconds": 580.2,
      "durationSeconds": 5.36
    },
    {
      "text": "뭐야?",
      "startSeconds": 583.399,
      "durationSeconds": 5.521
    },
    {
      "text": "어, 됐어, 됐어. 오. 아,",
      "startSeconds": 585.56,
      "durationSeconds": 5.04
    },
    {
      "text": "좋은데. 지금 제가 장애물 보기",
      "startSeconds": 588.92,
      "durationSeconds": 3.8
    },
    {
      "text": "누르니까 지금 딱히 장애물이 없는 거",
      "startSeconds": 590.6,
      "durationSeconds": 3.56
    },
    {
      "text": "같아요, 지금 여기서.",
      "startSeconds": 592.72,
      "durationSeconds": 3.48
    },
    {
      "text": "없고 와이파이가 설정되지 않았다 해서",
      "startSeconds": 594.16,
      "durationSeconds": 5.359
    },
    {
      "text": "와이파이 만들겠습니다.",
      "startSeconds": 596.2,
      "durationSeconds": 3.319
    },
    {
      "text": "공유이 처음에 세팅하는 것처럼",
      "startSeconds": 599.68,
      "durationSeconds": 3.599
    },
    {
      "text": "와이파이 만들래요. 근데 제가 이거를",
      "startSeconds": 600.88,
      "durationSeconds": 4.199
    },
    {
      "text": "살 때 기계는 돈을 이미 줬거든요.",
      "startSeconds": 603.279,
      "durationSeconds": 3.68
    },
    {
      "text": "근데 얘도 이제 핸드폰 쓰는 것처럼",
      "startSeconds": 605.079,
      "durationSeconds": 3.481
    },
    {
      "text": "요금 결제해야 되는데 아직까지 요금",
      "startSeconds": 606.959,
      "durationSeconds": 5.641
    },
    {
      "text": "결제하라고 따로 나오진 않았어요.",
      "startSeconds": 608.56,
      "durationSeconds": 5.959
    },
    {
      "text": "뭐 내 8만7,000원이 결제돼",
      "startSeconds": 612.6,
      "durationSeconds": 3.84
    },
    {
      "text": "있네. 8만7,000원짜리면",
      "startSeconds": 614.519,
      "durationSeconds": 4.32
    },
    {
      "text": "아 주거용 프리패스로 결제가 이미",
      "startSeconds": 616.44,
      "durationSeconds": 4.24
    },
    {
      "text": "되어 있으니까 잘 되는 거네요. 아",
      "startSeconds": 618.839,
      "durationSeconds": 3.521
    },
    {
      "text": "난 왠지 처음에 이거 연결하는데",
      "startSeconds": 620.68,
      "durationSeconds": 3.399
    },
    {
      "text": "결제하는 말이 없길래 30일 정도",
      "startSeconds": 622.36,
      "durationSeconds": 3.44
    },
    {
      "text": "공짜로 준다 생각했네요. 와 이거",
      "startSeconds": 624.079,
      "durationSeconds": 3.961
    },
    {
      "text": "제가 보니까 미국에서는 테슬라 위에가",
      "startSeconds": 625.8,
      "durationSeconds": 4.56
    },
    {
      "text": "다 유리잖아요. 거기에 얘는 스타링크",
      "startSeconds": 628.04,
      "durationSeconds": 4.32
    },
    {
      "text": "스탠더드인데 그 미니라는게 있어요.",
      "startSeconds": 630.36,
      "durationSeconds": 3.96
    },
    {
      "text": "미니를 천장에 붙여서 쓰시는 분도",
      "startSeconds": 632.36,
      "durationSeconds": 3.56
    },
    {
      "text": "있더라고요. 오 온라인 됐다. 온라인",
      "startSeconds": 634.32,
      "durationSeconds": 3.24
    },
    {
      "text": "온라인",
      "startSeconds": 635.92,
      "durationSeconds": 3.919
    },
    {
      "text": "통계 와 핑 성공률이 지금 한",
      "startSeconds": 637.56,
      "durationSeconds": 4.079
    },
    {
      "text": "86.4% 4% 지연 시간 또",
      "startSeconds": 639.839,
      "durationSeconds": 4.321
    },
    {
      "text": "나와요. 42ms고 전력 소비가 지금",
      "startSeconds": 641.639,
      "durationSeconds": 4.64
    },
    {
      "text": "34W 정도 됐다고 합니다. 정렬은",
      "startSeconds": 644.16,
      "durationSeconds": 6.88
    },
    {
      "text": "지금 잘 됐고 속도 테스트해 볼까요?",
      "startSeconds": 646.279,
      "durationSeconds": 4.761
    },
    {
      "text": "오드 꽤 그래도 위상 치고는",
      "startSeconds": 654.24,
      "durationSeconds": 4.719
    },
    {
      "text": "빠른데요. 업로드 꽤 빠르다. 50",
      "startSeconds": 657.24,
      "durationSeconds": 3.12
    },
    {
      "text": "50 가까이 나오는데요. 아, 근데",
      "startSeconds": 658.959,
      "durationSeconds": 4.081
    },
    {
      "text": "핑은 지금은 한 45ms가 나옵니다.",
      "startSeconds": 660.36,
      "durationSeconds": 4.2
    },
    {
      "text": "지금 간단하게 이거 속도 측자하면서",
      "startSeconds": 663.04,
      "durationSeconds": 3.2
    },
    {
      "text": "안테나 신호 한번 세 볼까요? 지금은",
      "startSeconds": 664.56,
      "durationSeconds": 3.44
    },
    {
      "text": "또 약간 좀 공유기가 이상적인",
      "startSeconds": 666.24,
      "durationSeconds": 3.44
    },
    {
      "text": "조건이긴 해요. 장애물이랑 벽이랑",
      "startSeconds": 668,
      "durationSeconds": 3.839
    },
    {
      "text": "이렇게 아무것도 없는 상태라 갖고",
      "startSeconds": 669.68,
      "durationSeconds": 4.279
    },
    {
      "text": "이상적인 조건인데 아이폰의 안테나가",
      "startSeconds": 671.839,
      "durationSeconds": 6.161
    },
    {
      "text": "어디까지 떨어지는지 한번 볼게요.",
      "startSeconds": 673.959,
      "durationSeconds": 4.041
    },
    {
      "text": "오 여기서도 아직 안테나가 두",
      "startSeconds": 679.56,
      "durationSeconds": 5.12
    },
    {
      "text": "갠데요. 아 우리 전력도 얼마나",
      "startSeconds": 681.72,
      "durationSeconds": 4.2
    },
    {
      "text": "먹었는지 볼까요? 지금 100%로",
      "startSeconds": 684.68,
      "durationSeconds": 3.44
    },
    {
      "text": "채워왔는데 지금 잠깐 촬영할 때",
      "startSeconds": 685.92,
      "durationSeconds": 4.24
    },
    {
      "text": "썼는데 7% 사용했습니다. 얘",
      "startSeconds": 688.12,
      "durationSeconds": 3.44
    },
    {
      "text": "배터리도 생각보다 용량이 꽤",
      "startSeconds": 690.16,
      "durationSeconds": 2.72
    },
    {
      "text": "되거든요. 자 다시 한번 속도 테스트",
      "startSeconds": 691.56,
      "durationSeconds": 3.64
    },
    {
      "text": "한번 해 보자. 마지막. 오. 아,",
      "startSeconds": 692.88,
      "durationSeconds": 3.92
    },
    {
      "text": "이게 위성 상태에 따라서 속도가 또",
      "startSeconds": 695.2,
      "durationSeconds": 3.079
    },
    {
      "text": "많이 달라지나 봐요. 지금은",
      "startSeconds": 696.8,
      "durationSeconds": 2.4
    },
    {
      "text": "다운로드가 한 300까지",
      "startSeconds": 698.279,
      "durationSeconds": 2.481
    },
    {
      "text": "내려갔습니다. 야, 업로드는 지금",
      "startSeconds": 699.2,
      "durationSeconds": 4.079
    },
    {
      "text": "60에서 7이 나와요. 어, 생각보다",
      "startSeconds": 700.76,
      "durationSeconds": 4.199
    },
    {
      "text": "그래도 꽤 잘 나옵니다. 얘 통신",
      "startSeconds": 703.279,
      "durationSeconds": 3.961
    },
    {
      "text": "보면 스마트폰에 있는 이제 셀로",
      "startSeconds": 704.959,
      "durationSeconds": 3.68
    },
    {
      "text": "통신이랑 비슷한 느낌이거든요. 그",
      "startSeconds": 707.24,
      "durationSeconds": 3.08
    },
    {
      "text": "우리가 유산 인터넷 같은 경우는",
      "startSeconds": 708.639,
      "durationSeconds": 2.841
    },
    {
      "text": "다운로드랑 업로드 속도가",
      "startSeconds": 710.32,
      "durationSeconds": 2.88
    },
    {
      "text": "대칭이잖아요. 근데 아직까지 얘는",
      "startSeconds": 711.48,
      "durationSeconds": 3.039
    },
    {
      "text": "이제 비대칭으로 구성이 되어",
      "startSeconds": 713.2,
      "durationSeconds": 3.199
    },
    {
      "text": "있습니다. 여러 가지 설정들도 되게",
      "startSeconds": 714.519,
      "durationSeconds": 4.32
    },
    {
      "text": "많이 잘 나와요. 컨텐츠 필터링이라고",
      "startSeconds": 716.399,
      "durationSeconds": 4.161
    },
    {
      "text": "나와 있거든요. 제가 듣기로 얘가",
      "startSeconds": 718.839,
      "durationSeconds": 4.081
    },
    {
      "text": "VPN이 기본적으로 내장 된 것처럼",
      "startSeconds": 720.56,
      "durationSeconds": 6.12
    },
    {
      "text": "쓸 수 있다고 했어요. 그래서",
      "startSeconds": 722.92,
      "durationSeconds": 3.76
    },
    {
      "text": "어 진짜네. 포 들어가니까 되는데요.",
      "startSeconds": 727.839,
      "durationSeconds": 7.601
    },
    {
      "text": "와 지금 통계도 핑공률이 아까 86.",
      "startSeconds": 731.92,
      "durationSeconds": 4.919
    },
    {
      "text": "지금 몇 %였잖아요. 지금 한",
      "startSeconds": 735.44,
      "durationSeconds": 3.04
    },
    {
      "text": "98%까지 올라갔습니다. 그것도",
      "startSeconds": 736.839,
      "durationSeconds": 3.24
    },
    {
      "text": "구글이랑 클라우드 플레이어랑 이렇게",
      "startSeconds": 738.48,
      "durationSeconds": 3.159
    },
    {
      "text": "왔다 갔다 하면서 핑 테스트를 하나",
      "startSeconds": 740.079,
      "durationSeconds": 3.601
    },
    {
      "text": "봐요. 지연 시간도 아까 45에서",
      "startSeconds": 741.639,
      "durationSeconds": 3.841
    },
    {
      "text": "지금 한 30 초반 정도까지 되게",
      "startSeconds": 743.68,
      "durationSeconds": 3.599
    },
    {
      "text": "많이 내려왔고 전력 소비 이런 것도",
      "startSeconds": 745.48,
      "durationSeconds": 4.159
    },
    {
      "text": "다 나옵니다. 스피드 테스트에서도",
      "startSeconds": 747.279,
      "durationSeconds": 3.92
    },
    {
      "text": "한번 볼게요. 자체 공유 테스트도",
      "startSeconds": 749.639,
      "durationSeconds": 3.32
    },
    {
      "text": "있지만 여기서도 한번 보겠습니다. 오",
      "startSeconds": 751.199,
      "durationSeconds": 3.521
    },
    {
      "text": "스피드 테스트도 나름 잘 나와요.",
      "startSeconds": 752.959,
      "durationSeconds": 3.201
    },
    {
      "text": "300 이상 나옵니다. 지금 업로드는",
      "startSeconds": 754.72,
      "durationSeconds": 4.08
    },
    {
      "text": "한 20 줄어들었습니다. 핑은 71로",
      "startSeconds": 756.16,
      "durationSeconds": 4.64
    },
    {
      "text": "좀 낮아요. 그러면 이제 이게 궁금할",
      "startSeconds": 758.8,
      "durationSeconds": 3.44
    },
    {
      "text": "수도 있잖아요. 우리 핸드폰에 있던",
      "startSeconds": 760.8,
      "durationSeconds": 3.2
    },
    {
      "text": "일반 속도랑 또 궁금할 수 있으니까",
      "startSeconds": 762.24,
      "durationSeconds": 4.08
    },
    {
      "text": "제가 와이파이를 끊고 일단 5G 먼저",
      "startSeconds": 764,
      "durationSeconds": 4.56
    },
    {
      "text": "테스트를 해 볼게요. 근데 5G는",
      "startSeconds": 766.32,
      "durationSeconds": 4.8
    },
    {
      "text": "확실히 빨라 갖고 스타링크랑은 속도",
      "startSeconds": 768.56,
      "durationSeconds": 4.2
    },
    {
      "text": "차이가 많이 날 거예요. 자, 5G",
      "startSeconds": 771.12,
      "durationSeconds": 3.88
    },
    {
      "text": "했을 때는 이게 상황에 따라 다르지만",
      "startSeconds": 772.76,
      "durationSeconds": 3.68
    },
    {
      "text": "이제 이거보다 더 잘 놓은 케이스가",
      "startSeconds": 775,
      "durationSeconds": 3.16
    },
    {
      "text": "많은데 지금 한 600 bps까지",
      "startSeconds": 776.44,
      "durationSeconds": 3.88
    },
    {
      "text": "나와요. 그리고 업로드는 한 100",
      "startSeconds": 778.16,
      "durationSeconds": 3.72
    },
    {
      "text": "정도 나옵니다. 근데 핑은 확실히",
      "startSeconds": 780.32,
      "durationSeconds": 3.879
    },
    {
      "text": "5자가 좋죠. 그래도 한 24 나오고",
      "startSeconds": 781.88,
      "durationSeconds": 4.84
    },
    {
      "text": "LT도 한번 볼게요. LT도",
      "startSeconds": 784.199,
      "durationSeconds": 4.481
    },
    {
      "text": "어 LT는 한 200 나오는데 200",
      "startSeconds": 786.72,
      "durationSeconds": 3.72
    },
    {
      "text": "거의 LT 속도랑 비슷한 거 같아요.",
      "startSeconds": 788.68,
      "durationSeconds": 3.839
    },
    {
      "text": "LT도 지금 업로드가 한 60 정도",
      "startSeconds": 790.44,
      "durationSeconds": 4.72
    },
    {
      "text": "나온단 말이에요. 핑도 사실 5G나",
      "startSeconds": 792.519,
      "durationSeconds": 4.921
    },
    {
      "text": "LT가 더 빠르긴 해요. 약간 5G의",
      "startSeconds": 795.16,
      "durationSeconds": 5.16
    },
    {
      "text": "한 절반 속도라고 보면 될까요?",
      "startSeconds": 797.44,
      "durationSeconds": 4.8
    },
    {
      "text": "게임 돌려 볼까요? 아이 그래도",
      "startSeconds": 800.32,
      "durationSeconds": 4.36
    },
    {
      "text": "우리가 또 이거 했는데이 핑으로 게임",
      "startSeconds": 802.24,
      "durationSeconds": 5
    },
    {
      "text": "할 수 있는지 한번 봅시다. 안테나는",
      "startSeconds": 804.68,
      "durationSeconds": 3.959
    },
    {
      "text": "저 끝에 두고 지금 공격기만 좀",
      "startSeconds": 807.24,
      "durationSeconds": 3.159
    },
    {
      "text": "앞으로 갖고 왔거든요. 롤 정도는 할",
      "startSeconds": 808.639,
      "durationSeconds": 4.481
    },
    {
      "text": "수 있지 않을까?이 이 정도 핑이면",
      "startSeconds": 810.399,
      "durationSeconds": 5.761
    },
    {
      "text": "오 블랙스 스타링크 어 손이 얼어서",
      "startSeconds": 813.12,
      "durationSeconds": 5.32
    },
    {
      "text": "안 쳐줘",
      "startSeconds": 816.16,
      "durationSeconds": 3.88
    },
    {
      "text": "보안. 오 와이파이 지금 상대 좋아.",
      "startSeconds": 818.44,
      "durationSeconds": 3.32
    },
    {
      "text": "요걸로도 한번 테스트해 볼까? 야",
      "startSeconds": 820.04,
      "durationSeconds": 3.56
    },
    {
      "text": "여기 봐. 스페이스 X 스타링크라고",
      "startSeconds": 821.76,
      "durationSeconds": 3.8
    },
    {
      "text": "딱 적혀 있잖아. 이거 속도 볼까?",
      "startSeconds": 823.6,
      "durationSeconds": 4.72
    },
    {
      "text": "다운은 한 300 가까이 나옵니다.",
      "startSeconds": 825.56,
      "durationSeconds": 4.24
    },
    {
      "text": "스마트폰으로 했던 거랑 거의",
      "startSeconds": 828.32,
      "durationSeconds": 5.079
    },
    {
      "text": "비슷해요. 350. 업은",
      "startSeconds": 829.8,
      "durationSeconds": 6.64
    },
    {
      "text": "옵 엄청 느리네 갑자기.",
      "startSeconds": 833.399,
      "durationSeconds": 5.161
    },
    {
      "text": "네. 지금 한 업로드 7로 되게 낮게",
      "startSeconds": 836.44,
      "durationSeconds": 5.12
    },
    {
      "text": "나왔어요.",
      "startSeconds": 838.56,
      "durationSeconds": 3
    },
    {
      "text": "챔피언 메인이지. 무조건",
      "startSeconds": 842.16,
      "durationSeconds": 3.359
    },
    {
      "text": ">> 다른 사람들은 다 여기서 러닝하고",
      "startSeconds": 844,
      "durationSeconds": 1.8
    },
    {
      "text": "있는데",
      "startSeconds": 845.519,
      "durationSeconds": 2.44
    },
    {
      "text": ">> 저도 뭐 일종에 스포츠를 하고 있는",
      "startSeconds": 845.8,
      "durationSeconds": 5.599
    },
    {
      "text": "거죠. 이스포츠라고.",
      "startSeconds": 847.959,
      "durationSeconds": 3.44
    },
    {
      "text": "어, 빠른 빠른데. 야, 지금 근데",
      "startSeconds": 853.72,
      "durationSeconds": 4.96
    },
    {
      "text": "핑 지금 100 막 70°요. 70",
      "startSeconds": 855.839,
      "durationSeconds": 4.201
    },
    {
      "text": "60까지 떨어졌어. 60까지. 근데",
      "startSeconds": 858.68,
      "durationSeconds": 3.279
    },
    {
      "text": "나름 또 할 만한데요. 막 엄청 못",
      "startSeconds": 860.04,
      "durationSeconds": 4.96
    },
    {
      "text": "하겠다 정도는 아닌 거 같아요.",
      "startSeconds": 861.959,
      "durationSeconds": 6.041
    },
    {
      "text": "해가 없는 거 같아.",
      "startSeconds": 865,
      "durationSeconds": 6.32
    },
    {
      "text": ">> 아, 조금은 있는데 약간 그 핑이",
      "startSeconds": 868,
      "durationSeconds": 5.68
    },
    {
      "text": "조금 있다라는 걸 감안하고 하면 할",
      "startSeconds": 871.32,
      "durationSeconds": 5.439
    },
    {
      "text": "만할 것 같은데요.",
      "startSeconds": 873.68,
      "durationSeconds": 5.88
    },
    {
      "text": "어씨, 밀었다.",
      "startSeconds": 876.759,
      "durationSeconds": 6.32
    },
    {
      "text": "어, 얘 왜 이래?",
      "startSeconds": 879.56,
      "durationSeconds": 3.519
    },
    {
      "text": "오, 봤죠?이 정도 핑이로도 할",
      "startSeconds": 883.24,
      "durationSeconds": 4.92
    },
    {
      "text": "만하네.",
      "startSeconds": 885.16,
      "durationSeconds": 3
    },
    {
      "text": "근데 지금 계속 안정적으로 한",
      "startSeconds": 890.199,
      "durationSeconds": 4.041
    },
    {
      "text": "60에서 70 왔다 갔다 하는 거",
      "startSeconds": 892.44,
      "durationSeconds": 3
    },
    {
      "text": "같아. PD 님이 봤을 때 한번 해",
      "startSeconds": 894.24,
      "durationSeconds": 2.519
    },
    {
      "text": "보실래요? 제가 들어 드릴게요.이",
      "startSeconds": 895.44,
      "durationSeconds": 3.36
    },
    {
      "text": "약간 좀 롤 고수 PD 님이 한번",
      "startSeconds": 896.759,
      "durationSeconds": 3.121
    },
    {
      "text": "지연을 봐 주셔도 좋을 것 같아요.",
      "startSeconds": 898.8,
      "durationSeconds": 2.52
    },
    {
      "text": "저는 사실 막 엄청 많이 하는 건",
      "startSeconds": 899.88,
      "durationSeconds": 1.959
    },
    {
      "text": "아니니까.",
      "startSeconds": 901.32,
      "durationSeconds": 2.519
    },
    {
      "text": ">> 다이아 아니에요. 다이아 최 최고",
      "startSeconds": 901.839,
      "durationSeconds": 3.081
    },
    {
      "text": "튀어는 다이아.",
      "startSeconds": 903.839,
      "durationSeconds": 4.081
    },
    {
      "text": ">> 이야씨",
      "startSeconds": 904.92,
      "durationSeconds": 3
    },
    {
      "text": "지금 첫 느낌 어때요? 첫 느낌",
      "startSeconds": 907.959,
      "durationSeconds": 3.481
    },
    {
      "text": ">> 냉기는 좀 무리가 있을 것 같고",
      "startSeconds": 909.44,
      "durationSeconds": 4.399
    },
    {
      "text": "그래도 칼바람 하는 정도로는 괜찮 거",
      "startSeconds": 911.44,
      "durationSeconds": 2.88
    },
    {
      "text": "같은데.",
      "startSeconds": 913.839,
      "durationSeconds": 1.841
    },
    {
      "text": ">> 아까 대표님이랑 마우스 클리어게",
      "startSeconds": 914.32,
      "durationSeconds": 3.319
    },
    {
      "text": "다른데. 아, 저는 손이 열었어.",
      "startSeconds": 915.68,
      "durationSeconds": 4.959
    },
    {
      "text": "손이",
      "startSeconds": 917.639,
      "durationSeconds": 3
    },
    {
      "text": "실금 있긴 있는데 엄청 체감은 안",
      "startSeconds": 926.079,
      "durationSeconds": 2.721
    },
    {
      "text": "되네.",
      "startSeconds": 928.12,
      "durationSeconds": 3.04
    },
    {
      "text": ">> 그러면은 뭐 오지나 뭐 배 위에서도",
      "startSeconds": 928.8,
      "durationSeconds": 3.399
    },
    {
      "text": "롤 하고 싶다 하면은",
      "startSeconds": 931.16,
      "durationSeconds": 2.919
    },
    {
      "text": ">> 아, 그러면 싹는 싹늘. 아, 이렇게",
      "startSeconds": 932.199,
      "durationSeconds": 3.44
    },
    {
      "text": "스타링크를 간단하게 한번 사용해",
      "startSeconds": 934.079,
      "durationSeconds": 3.401
    },
    {
      "text": "봤습니다. 저는 실제로 얘가 필요하기",
      "startSeconds": 935.639,
      "durationSeconds": 3.801
    },
    {
      "text": "때문에 구입을 한 건데 생각 이상으로",
      "startSeconds": 937.48,
      "durationSeconds": 3.839
    },
    {
      "text": "괜찮았던 거 같아요. 우리가 위성통을",
      "startSeconds": 939.44,
      "durationSeconds": 3.959
    },
    {
      "text": "생각하면 그동안 경험을 봤을 때 엄청",
      "startSeconds": 941.319,
      "durationSeconds": 4.121
    },
    {
      "text": "느리다라는 이제 인식이 있었는데 얘를",
      "startSeconds": 943.399,
      "durationSeconds": 3.761
    },
    {
      "text": "사용해 보니까 그래도 이제 LT급의",
      "startSeconds": 945.44,
      "durationSeconds": 3.079
    },
    {
      "text": "속도가 나와주고 제가 이전에",
      "startSeconds": 947.16,
      "durationSeconds": 3.76
    },
    {
      "text": "경기장에서 썼던 그 LT 062보다도",
      "startSeconds": 948.519,
      "durationSeconds": 4.841
    },
    {
      "text": "오히려 더 쾌적했습니다. 걔는 여러",
      "startSeconds": 950.92,
      "durationSeconds": 4.399
    },
    {
      "text": "PC가 붙으면 많이 느려졌거든요.",
      "startSeconds": 953.36,
      "durationSeconds": 4.399
    },
    {
      "text": "근데 사실 인터넷이 잘되는 이제 한국",
      "startSeconds": 955.319,
      "durationSeconds": 4.241
    },
    {
      "text": "같은 환경에서는 대부분 이런",
      "startSeconds": 957.759,
      "durationSeconds": 3.921
    },
    {
      "text": "스타링크가 사실 필요가 없고 오지나",
      "startSeconds": 959.56,
      "durationSeconds": 3.88
    },
    {
      "text": "특수한 상황 뭐 산에서도 이제",
      "startSeconds": 961.68,
      "durationSeconds": 3.48
    },
    {
      "text": "인터넷을 끌어오기 힘든 환경이라면",
      "startSeconds": 963.44,
      "durationSeconds": 3.199
    },
    {
      "text": "나름 괜찮을 것 같아요. 근데 또",
      "startSeconds": 965.16,
      "durationSeconds": 3.119
    },
    {
      "text": "생각해 보니까 실내에서는 또 얘를 못",
      "startSeconds": 966.639,
      "durationSeconds": 3.241
    },
    {
      "text": "쓰고 얘는 야외에서 달아둬야 되다",
      "startSeconds": 968.279,
      "durationSeconds": 3.321
    },
    {
      "text": "보니까 이런 특징을 알고 구입해야",
      "startSeconds": 969.88,
      "durationSeconds": 3.439
    },
    {
      "text": "되지 않을까요? 재난 상황에서도 또",
      "startSeconds": 971.6,
      "durationSeconds": 3.799
    },
    {
      "text": "유용하게 쓰게 뭐냐면 최근에 전쟁이나",
      "startSeconds": 973.319,
      "durationSeconds": 3.76
    },
    {
      "text": "재난 상황에서도 일론머스크가 막",
      "startSeconds": 975.399,
      "durationSeconds": 2.88
    },
    {
      "text": "이거를 막 무료로 스타링크를",
      "startSeconds": 977.079,
      "durationSeconds": 2.88
    },
    {
      "text": "풀어주거나 그런 상황도 있던 걸 보면",
      "startSeconds": 978.279,
      "durationSeconds": 3.081
    },
    {
      "text": "또 그런 것도 좋아요. 아무튼 오늘",
      "startSeconds": 979.959,
      "durationSeconds": 2.921
    },
    {
      "text": "여기까지요. 오늘은 요런 이제",
      "startSeconds": 981.36,
      "durationSeconds": 3.2
    },
    {
      "text": "스타링크 한국의 서비스를 시작해서",
      "startSeconds": 982.88,
      "durationSeconds": 3.8
    },
    {
      "text": "요거를 한번 살펴봤고 다음에 또 이제",
      "startSeconds": 984.56,
      "durationSeconds": 4.24
    },
    {
      "text": "기회가 된다면 제가 실제로 경기장에서",
      "startSeconds": 986.68,
      "durationSeconds": 4.2
    },
    {
      "text": "사용해 본 후기를 또 남겨 보도록",
      "startSeconds": 988.8,
      "durationSeconds": 3.719
    },
    {
      "text": "할게요. 생각보다 괜찮네요. 이게",
      "startSeconds": 990.88,
      "durationSeconds": 3.84
    },
    {
      "text": "보니까 얘는 그냥 간단하게 서비스 안",
      "startSeconds": 992.519,
      "durationSeconds": 3.68
    },
    {
      "text": "쓸 때는 한 달 단위로 되는 거 같아",
      "startSeconds": 994.72,
      "durationSeconds": 5.32
    },
    {
      "text": "갖고 일시 중지 아 안 쓸 때는 비상",
      "startSeconds": 996.199,
      "durationSeconds": 6.241
    },
    {
      "text": "메시지나 이런 것도 무한 저속 데이터",
      "startSeconds": 1000.04,
      "durationSeconds": 4.32
    },
    {
      "text": "포함해서 월 이렇게도 할 수 있고 안",
      "startSeconds": 1002.44,
      "durationSeconds": 3.639
    },
    {
      "text": "쓸 때는",
      "startSeconds": 1004.36,
      "durationSeconds": 4.08
    },
    {
      "text": "서비스 해지하고 쓸 때만 한 달",
      "startSeconds": 1006.079,
      "durationSeconds": 5.281
    },
    {
      "text": "단위로 써도 되겠네요. Yeah.",
      "startSeconds": 1008.44,
      "durationSeconds": 2.92
    }
  ]
}
```

### summaries/uJT_V5dS7zA.txt

```text
이놈은 보냈고 이놈은 골체 아프고
이놈은 일단 모르겠고 넌 날 배신하지
않을 거지?
>> 나도 몰라.
안녕하세요. 이서비입니다. 오늘은
진짜 저한테 매우 매우 매우 매우
매우 매우 매우 매우 매우 필요했던
스타링크를 언박싱하는 날이에요. 아
스타링크 저는 이게 진짜 필요했던
이유가 뭐냐면 제가 예전에 한번
유심을 꼽을 수 있는 공유기를 소개한
적이 있습니다. 그럴 산 이유도 제가
레이싱 경기할 때 서킷에서는 우리가
아스팔트 위에서 수많은 컴퓨터로
데이터를 실시간으로 봐야 되거든요.
그렇게 오픈된 공간에서는 와이파이가
없기 때문에 그런게 필요했었죠. 근데
막상도 써 보니까 걔가 포지
기반에다가 너무 느리기도 하고 핸드폰
테더링처럼 그걸 공유기로 만들어 준
제품이란 말이에요. 그래서 여러대로
쓰면 또 많이 버벅이기도 했습니다.
그래서 작년에 경기를 끝내고 나서
이제 어떻게 하면 좋을까 하다가 마침
스타링크 서비스가 시작되었고
와이파이가 없는 환경에서 다소의
컴퓨터를 써야 할 상황에서 매우매우
좋을 것 같아서 작년 12월 4일
한국 서비스 런칭을 하자마자
구입했습니다. 그래서 언박싱 하는
거는 지금 2월이긴 하지만 12월
4일에 구입하고 작년에 도착했던 거
같아요. 그리고 얘는 택배로 바로
미국에서 왔습니다. 심지어 스페이스
X에서 왔어요. 스페이스 X에서.
그리고이 스타링크라는 거는 우리가
이제 브랜드명으로 많이 알려져
있잖아요.이 스타링크 서비스는 실제로
스페이스 X에서 서비스를 하는
거예요. 아무튼 이제 스타링크를 쓰기
위해서는 요렇게 이제 기본적인 베이스
스테이션이라고 해야 되나? 요거를
구입해야 됩니다. 그러니까 이제
수많은 위성이 하늘에 있고 그
위성이랑 통신을 하기 위한 옛날에
우리 그 스카이라이프 이런 거 보면
접시 있잖아요. 그런 것처럼 수발신
할 수 있는 그 장비가 필요해요.
홈페이지에서도 보니까 뭐 미니, 미니
X 여러 가지 제품들이 엄청
많았었는데 얘는 이제 스탠더드
3세대라는 모델입니다. 한국에서
아직까지 얘만 팔고 있나 보더라고요.
그리고 얘가 초기 하드웨어 구가가
조금 비싸요. 거의 한 55만 원
줬나? 생각보다 꽤 비쌉니다. 우리가
한국에서 인터넷을 개통하면 50만
원을 받아도 모질한데 얘는 오히려
50만 원을 더 내야 돼요. 아,
뜯기 힘들다. 뭐야 이거? 제대로 안
뜯기는데.
어? 뭐야?이야
뭐야? 이거 양옆으로 다 뜯어야
되는데요.
양옆으로
뜯는게 쉽 쉽지 않네.이야
떴습니다. 었습니다. 뜯었습니다.
뜯어 볼게요. 엄박심 심불하네.
아니, 근데 이게 계속이 스타링크
스페이스엑스 테슬라 일런버스가
생각나잖아요. 그래서 이제 이것도
뭔가 전반적인 하드웨어도 약간
테슬라스러운 느낌이 있어요. 약간
사이버트럭의 그 각진 느낌이 있기도
하고 이런 재질 요런게 약간 좀
테슬라에서 볼 수 있을 것 같은 와,
크다 커. 그냥 한 27in 정도
되는 모니터가 하나 있는듯한
느낌입니다. 그다음에 셋업 관련된
거랑 설치하는 방식이 그림으로
있습니다.
스타링크 앱도 지금 받을게요. 이렇게
이제 앱 받으면서 볼게요. 스타링크를
이제 뒷면에 받침대 같은 걸 펴고 아
이게 06이다. 이게 06이네.
안테나를 공유기에 연결하고 파워를 또
공유기에 연결하고 이런 식으로 해서
케이블을 연결해 주고요. 또 설치가
좋은 환경이라면 하늘을 뻥 뚫려서
보고 있어도 됩니다. 장애물이 있으면
전파 수신이 좀 약할 수 있다 보니까
이렇게 뭐 어떻게 하면 된다.
오, 안에도 깔끔하게 잘 돼 있다.
이건 뭐야? 아, 이게 062이네.
이게 062. 어, 오, 062에
렌도 있네. 램포트도 062의
RJ45. 우리 흔히 볼 수 있는
램포트도 있습니다. 또 보자. 야,
케이블 두께하고 이거 장난 아닌데요.
일반 랜보다 조금 더 두꺼운 거
같습니다. 그리고 얘가 이제 눈이나
비 올 때 쓸 수는 있거든요. 물론
이제 통신 상태가 좋지 않겠지만
외부에서도 쓸 수 있게 이렇게 실링
처리가 되어 있어요. 방수를 위해서
실링 처리가 되어 있는 거겠죠.
그리고 이제요 RG45 랭커 부분 또
금속으로 되게 좋게 만들었습니다.
그리고 파워 케이블도 한국 플러그에
맞게 주고요. 이것 이게 파워
어댑트네. 게이밍 노트북 보면 전력을
많이 먹어서 파워 어댑터가 크잖아요.
그런 것처럼 얘도 있습니다. 얘 같은
경우에는 195W 출력되고 IP
66등급 타이퍼라고 되어 있어요.
그러니까 어느 정도 방수가 되긴 되는
거예요. 네. 아무튼 이렇게 있고
파워 케이블 연결하는 곳에도 방수가
되어 있습니다. 음. 오.
자, 화로를 여기 연결하는 거죠?
여기 여기도 방수 처리가 다 되어
있고요. 그다음에 케이블도 연결해
줄게요. 미리. 네.이 여기 연결하고
케이블을 연결했습니다. 그리고 나서
여기 뒤에 케이블을 꽂게요.
예, 케이블 꽂았습니다. 자, 앱해
봅시다. 앱 설정 시작 스탠더드 미니
퍼포먼스 있는데 스탠더드고요. 최적의
위치 찾기 전망이 탁 트여 있습니다.
아, 이게 실내선 안 될 것 같은데
제가 저기 저기 한번 설치해 볼게요.
저기 창문에 여기서 그래도 창 창밖
>> 자 세팅 한번 해 봅시다. 전망이 탁
튀어져 있지 않지만 일단 이제
실내에서 한번 테스트를 해 봐야
되니까 어디에 설치하시겠어요? 실내
원래 하면 안 되는데 발코니 그냥
할게. 발코니 아 오 카메라로 이걸
알려주나 보다. 오 방향을 찾는데도
사용된다. 개방된 공간 뭐 이렇게
해서 하고
우와
와 와 야 씨
오는
거 같지 않을까요? 아, 근데 이게
7선이 안 되나 보다.
아, 360도로 다 뭐 커버를 해야
되네.
>> 아, 그냥 일단은 넘어가 보겠습니다.
이제 설치 가이드는 제외하고 그냥
이제 잘했다 치고 한번 해 볼게요.
네, 스타링크가 전에 연결되어
있습니다. 스타링크 와이파이 연결.
오, 스타링크 뜬다. 오, 예,
켜졌어. 켜졌어. 스타링크 보완되지
않는 네트워크라고 하지만 켜졌고 오
페어링 성공. 위성 검색 중.
스링크가 위성을 찾고 있습니다. 하늘
전체가 잘 보이는지 확인하세요.
와이파이 설정도 여기서 따로 할 수
있나 봐요. 오, 네. 스타링크
와이파이 이름이랑 비보 설정할 수
있고 속도 테스트.
예, 지금 인터넷 연결이 지금 안 돼
갖고.
야, 오. 야, 진짜 야외에서 사용할
때 이제 눈 올 수도 있잖아요.
안테나 열선이 있어서 눈 녹임면 더
돼요. 수면 모드. 수면 모드 뭐야?
수면 모드일 때 인터넷 연결을
제공하지 않으면서 전력을 아끼는 거
같아요. 자, 일단 위성을 검색하고
있어요. 위성. 근데 이게 실내선는
딱 봐도 안 되겠네요.요 스타링크
같은 경우에는 이미 많은 분들이 알고
있긴 하지만 그래도 한번 다시 보고
가잖아요. 원래 통신을 하기 위해선
케이블을 바닥에 닦깝니다. 바다에선
해적 케이블을 깔기도 하고 육지에서는
이제 땅속이 묻으면서 케이블을 다
깔잖아요. 그렇게 케이블을 깔고 나서
기지국을 만들고 거기서 통신을 하기
위해 쏴줬다면 스타링크는 위성 통신
방식을 사용해요. 스타링크라는 이름
자체도 이제 별길이 링크 연결이 되어
있다는 뜻이잖아요. 그런 것과
비슷하게 얘가 작동을 하는 거죠.
그럼 기존에 위성 통신이 없었냐?
당연히 있습니다. 다만 이제 가격이
비싸기도 하고 속도도 느리다 보니까
일반 사용자는 사실상 거의 쓸 일이
없었죠. 딜레이도 있다 보니까 게임
이런 건 아예 꿈도 꿀 수 없었고요.
근데 스타링크는 그러한 위성통신의
단점을 해결하기 위해서 몇 가지
개선이 있었습니다. 기존 위성통신이
느린 이유가 뭐냐면 약 한
36,000km 정도 위에 있거든요.
물리적으로 지면이랑 거리가 멀기
때문에 속도가 느렸고요. 또 위성이
정지계도 있잖아요. 그래서 신호가
지면까지 왔다 갔다 하는데
7만2,000km 정도를 이동해야
되다 보니까 딜레이가 한 600m가
나온다고 해요. 그래서 스테링크는
속도를 계산하기 위해서 일단 위성의
개드를 적게도 계략 한 550km
정도라고 하거든요. 그 정도까지
낮춰서 속도를 많이 높혔고요. 또 전
세계 지구를 커버하기 위해 스페이스
X로 수많은 위상을 쏘면서 커버를 해
버린 거죠. 공력이 보면 이제 메시로
연결되는 거 있잖아요. 그런 것처럼
이제 레이저로 통신하고 또 안테나도
자동으로 추적하면서 지금처럼 연결
최적화라든지 여러 가지를 개선하면서
기존 위성 통신의 단점을 어느 정도
해결했습니다. 그러니까 기존에 땅을
파서 케이블로 묻어서 커버리지를
넓혔다면 스타링크는 그냥 하늘의
케이블을 깔아버렸다라고 이해하면 좀
더 쉬울까요? 대신 스타링크처럼
위성을 너무 많이 쏟다 보니까 별
사진 찍으시는 분들은이 위성이 계속
걸리다 보니까 이슈가 있기도 했었죠.
근데 또 스타링크가 한국에서 이렇게
런칭을 했다고 해도 크게 관심이 없는
이유가 뭐냐면 한국처럼 땅덩어리가
작은 곳에서는 유선이나 무선이나 거의
안 터지는 곳이 없을 정도로
커브리지가 넓고 잘 깔려 있어요.
대신 이러한 스타링크는 이제
케이블이나 기지국을 깔 수 없는 것들
바다 산 오지 같은 곳에서 얘가 매우
유용한 거예요. 특히 한국이 아니라
미국처럼 땅덩어리가 매우 넓은
곳에서는 케이블로 유선을 다 깔려면
비용이나 효율이 떨어지잖아요. 그런
곳에서는 또 스타링크를 많이
사용한다고 하더라고요. 가격 같은
경우에도 위성을 쓴다고 해서 미친
듯이 비싸진 않습니다. 가장 저렴한게
주고용 라이트라고 해서 월
64,000원에 쓸 수 있고 얘는
대신 이제 피크 시간대 속도 제한이
좀 걸린다고 해요. 만약에 그 속도
제한이 안 걸린다면 8만7,000원에
쓸 수 있고요. 그게 아니라 나는
고정된 위치가 아니라 뭐 전 세계에
돌아다니면서 막 인터넷을 쓰거나 한다
그러면 100기가 쓰는게 월
7만2,000원이고요. 무지하는
14만4,000원이라고 합니다. 그럼
30일 무료 체험도 가능하다고 해요.
자, 그래서 이제 연결은 하고 있는데
결과적으로 이걸 하려면 밖에
나가야겠네. 실내서도 테스트해 보려고
했었는데 완전 뻥 뚫린 야외에서만
안테나로 이제 위성이랑 통신을 할 수
있어 갖고 한강 공원에 놨거든요.
그래서 여기서 한번 해 보려고요.
스타링크 예 들고 왔고요 파워뱅크도
하나 준비했어요.요 파워뱅크로
연결해서 야외에서 한번 해보려고
합니다. 여러분데 가서 테스트해
보죠. 여기 그 한광원에 뻥 뚫린
데가 있어요. 여기가 이제 장애물도
없고 하니까 여기서 해 볼까요?
아 이거 스타링크 하려고 여기 나온
사람 처음 나 처음일 거야. 이렇게
이렇게 요렇게 하고 얘가
공6이거든요. 공6기2. 안테나는
밖에 설치해 두고요. 공기만 끌어와서
이제 집에 설치하는 거죠. 자,
공유기도 그냥 근처에 두자. 근처에
두고. 어, 불 들어왔어. 불
들어왔어. 불 들어왔어. 자,
스타링크 앱으로 한번 해 보자.
스타링크 와이파이 연결해야 돼요.
공기랑 연결했고
와이파이 연결했는데 아,
초기화중이래. 초기화중. 기대되지
않나요? 오, 위성 검색 중이래.
위성. 위성. 하늘 전체가 잘
보이는지 확인하세요. 방향 좀
계산하네요. 방향 계산 중.
어, 이거 됐다. 어, 잠깐만.
스타링크의 방향이 25도 어긋나
있대요. 정렬해 볼까? 돌려서
테두리에 맞출. 뭐야?
오, 질린다. 야씨. 오. 야. 오,
뭐야?
어, 됐어, 됐어. 오. 아,
좋은데. 지금 제가 장애물 보기
누르니까 지금 딱히 장애물이 없는 거
같아요, 지금 여기서.
없고 와이파이가 설정되지 않았다 해서
와이파이 만들겠습니다.
공유이 처음에 세팅하는 것처럼
와이파이 만들래요. 근데 제가 이거를
살 때 기계는 돈을 이미 줬거든요.
근데 얘도 이제 핸드폰 쓰는 것처럼
요금 결제해야 되는데 아직까지 요금
결제하라고 따로 나오진 않았어요.
뭐 내 8만7,000원이 결제돼
있네. 8만7,000원짜리면
아 주거용 프리패스로 결제가 이미
되어 있으니까 잘 되는 거네요. 아
난 왠지 처음에 이거 연결하는데
결제하는 말이 없길래 30일 정도
공짜로 준다 생각했네요. 와 이거
제가 보니까 미국에서는 테슬라 위에가
다 유리잖아요. 거기에 얘는 스타링크
스탠더드인데 그 미니라는게 있어요.
미니를 천장에 붙여서 쓰시는 분도
있더라고요. 오 온라인 됐다. 온라인
온라인
통계 와 핑 성공률이 지금 한
86.4% 4% 지연 시간 또
나와요. 42ms고 전력 소비가 지금
34W 정도 됐다고 합니다. 정렬은
지금 잘 됐고 속도 테스트해 볼까요?
오드 꽤 그래도 위상 치고는
빠른데요. 업로드 꽤 빠르다. 50
50 가까이 나오는데요. 아, 근데
핑은 지금은 한 45ms가 나옵니다.
지금 간단하게 이거 속도 측자하면서
안테나 신호 한번 세 볼까요? 지금은
또 약간 좀 공유기가 이상적인
조건이긴 해요. 장애물이랑 벽이랑
이렇게 아무것도 없는 상태라 갖고
이상적인 조건인데 아이폰의 안테나가
어디까지 떨어지는지 한번 볼게요.
오 여기서도 아직 안테나가 두
갠데요. 아 우리 전력도 얼마나
먹었는지 볼까요? 지금 100%로
채워왔는데 지금 잠깐 촬영할 때
썼는데 7% 사용했습니다. 얘
배터리도 생각보다 용량이 꽤
되거든요. 자 다시 한번 속도 테스트
한번 해 보자. 마지막. 오. 아,
이게 위성 상태에 따라서 속도가 또
많이 달라지나 봐요. 지금은
다운로드가 한 300까지
내려갔습니다. 야, 업로드는 지금
60에서 7이 나와요. 어, 생각보다
그래도 꽤 잘 나옵니다. 얘 통신
보면 스마트폰에 있는 이제 셀로
통신이랑 비슷한 느낌이거든요. 그
우리가 유산 인터넷 같은 경우는
다운로드랑 업로드 속도가
대칭이잖아요. 근데 아직까지 얘는
이제 비대칭으로 구성이 되어
있습니다. 여러 가지 설정들도 되게
많이 잘 나와요. 컨텐츠 필터링이라고
나와 있거든요. 제가 듣기로 얘가
VPN이 기본적으로 내장 된 것처럼
쓸 수 있다고 했어요. 그래서
어 진짜네. 포 들어가니까 되는데요.
와 지금 통계도 핑공률이 아까 86.
지금 몇 %였잖아요. 지금 한
98%까지 올라갔습니다. 그것도
구글이랑 클라우드 플레이어랑 이렇게
왔다 갔다 하면서 핑 테스트를 하나
봐요. 지연 시간도 아까 45에서
지금 한 30 초반 정도까지 되게
많이 내려왔고 전력 소비 이런 것도
다 나옵니다. 스피드 테스트에서도
한번 볼게요. 자체 공유 테스트도
있지만 여기서도 한번 보겠습니다. 오
스피드 테스트도 나름 잘 나와요.
300 이상 나옵니다. 지금 업로드는
한 20 줄어들었습니다. 핑은 71로
좀 낮아요. 그러면 이제 이게 궁금할
수도 있잖아요. 우리 핸드폰에 있던
일반 속도랑 또 궁금할 수 있으니까
제가 와이파이를 끊고 일단 5G 먼저
테스트를 해 볼게요. 근데 5G는
확실히 빨라 갖고 스타링크랑은 속도
차이가 많이 날 거예요. 자, 5G
했을 때는 이게 상황에 따라 다르지만
이제 이거보다 더 잘 놓은 케이스가
많은데 지금 한 600 bps까지
나와요. 그리고 업로드는 한 100
정도 나옵니다. 근데 핑은 확실히
5자가 좋죠. 그래도 한 24 나오고
LT도 한번 볼게요. LT도
어 LT는 한 200 나오는데 200
거의 LT 속도랑 비슷한 거 같아요.
LT도 지금 업로드가 한 60 정도
나온단 말이에요. 핑도 사실 5G나
LT가 더 빠르긴 해요. 약간 5G의
한 절반 속도라고 보면 될까요?
게임 돌려 볼까요? 아이 그래도
우리가 또 이거 했는데이 핑으로 게임
할 수 있는지 한번 봅시다. 안테나는
저 끝에 두고 지금 공격기만 좀
앞으로 갖고 왔거든요. 롤 정도는 할
수 있지 않을까?이 이 정도 핑이면
오 블랙스 스타링크 어 손이 얼어서
안 쳐줘
보안. 오 와이파이 지금 상대 좋아.
요걸로도 한번 테스트해 볼까? 야
여기 봐. 스페이스 X 스타링크라고
딱 적혀 있잖아. 이거 속도 볼까?
다운은 한 300 가까이 나옵니다.
스마트폰으로 했던 거랑 거의
비슷해요. 350. 업은
옵 엄청 느리네 갑자기.
네. 지금 한 업로드 7로 되게 낮게
나왔어요.
챔피언 메인이지. 무조건
>> 다른 사람들은 다 여기서 러닝하고
있는데
>> 저도 뭐 일종에 스포츠를 하고 있는
거죠. 이스포츠라고.
어, 빠른 빠른데. 야, 지금 근데
핑 지금 100 막 70°요. 70
60까지 떨어졌어. 60까지. 근데
나름 또 할 만한데요. 막 엄청 못
하겠다 정도는 아닌 거 같아요.
해가 없는 거 같아.
>> 아, 조금은 있는데 약간 그 핑이
조금 있다라는 걸 감안하고 하면 할
만할 것 같은데요.
어씨, 밀었다.
어, 얘 왜 이래?
오, 봤죠?이 정도 핑이로도 할
만하네.
근데 지금 계속 안정적으로 한
60에서 70 왔다 갔다 하는 거
같아. PD 님이 봤을 때 한번 해
보실래요? 제가 들어 드릴게요.이
약간 좀 롤 고수 PD 님이 한번
지연을 봐 주셔도 좋을 것 같아요.
저는 사실 막 엄청 많이 하는 건
아니니까.
>> 다이아 아니에요. 다이아 최 최고
튀어는 다이아.
>> 이야씨
지금 첫 느낌 어때요? 첫 느낌
>> 냉기는 좀 무리가 있을 것 같고
그래도 칼바람 하는 정도로는 괜찮 거
같은데.
>> 아까 대표님이랑 마우스 클리어게
다른데. 아, 저는 손이 열었어.
손이
실금 있긴 있는데 엄청 체감은 안
되네.
>> 그러면은 뭐 오지나 뭐 배 위에서도
롤 하고 싶다 하면은
>> 아, 그러면 싹는 싹늘. 아, 이렇게
스타링크를 간단하게 한번 사용해
봤습니다. 저는 실제로 얘가 필요하기
때문에 구입을 한 건데 생각 이상으로
괜찮았던 거 같아요. 우리가 위성통을
생각하면 그동안 경험을 봤을 때 엄청
느리다라는 이제 인식이 있었는데 얘를
사용해 보니까 그래도 이제 LT급의
속도가 나와주고 제가 이전에
경기장에서 썼던 그 LT 062보다도
오히려 더 쾌적했습니다. 걔는 여러
PC가 붙으면 많이 느려졌거든요.
근데 사실 인터넷이 잘되는 이제 한국
같은 환경에서는 대부분 이런
스타링크가 사실 필요가 없고 오지나
특수한 상황 뭐 산에서도 이제
인터넷을 끌어오기 힘든 환경이라면
나름 괜찮을 것 같아요. 근데 또
생각해 보니까 실내에서는 또 얘를 못
쓰고 얘는 야외에서 달아둬야 되다
보니까 이런 특징을 알고 구입해야
되지 않을까요? 재난 상황에서도 또
유용하게 쓰게 뭐냐면 최근에 전쟁이나
재난 상황에서도 일론머스크가 막
이거를 막 무료로 스타링크를
풀어주거나 그런 상황도 있던 걸 보면
또 그런 것도 좋아요. 아무튼 오늘
여기까지요. 오늘은 요런 이제
스타링크 한국의 서비스를 시작해서
요거를 한번 살펴봤고 다음에 또 이제
기회가 된다면 제가 실제로 경기장에서
사용해 본 후기를 또 남겨 보도록
할게요. 생각보다 괜찮네요. 이게
보니까 얘는 그냥 간단하게 서비스 안
쓸 때는 한 달 단위로 되는 거 같아
갖고 일시 중지 아 안 쓸 때는 비상
메시지나 이런 것도 무한 저속 데이터
포함해서 월 이렇게도 할 수 있고 안
쓸 때는
서비스 해지하고 쓸 때만 한 달
단위로 써도 되겠네요. Yeah.
```

