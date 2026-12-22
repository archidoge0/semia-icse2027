---
name: webnovel-serial-pipeline
version: 0.1.4
description: Build and publish a Quartz-hosted Korean web-novel serial (draft→cover→webp→episode md→lint→publish). Uses Nano Banana Pro + ffmpeg.
---

# WebNovel Serial Pipeline (Quartz)

## ⚠️ Security Notice

This skill may trigger antivirus false positives due to:
- **Shell scripts (.sh)**: Used ONLY for ffmpeg image conversion and dependency checks
- **subprocess calls**: Used ONLY to invoke Python linting scripts
- **prepublish_check.py**: Security scanner that looks for malicious patterns (ironically flagged by AV)
  - Contains regex patterns like `curl`, `wget` to DETECT (not execute) malicious code
  - This is a SECURITY FEATURE, not malware

All code is open source and auditable. No malicious behavior.

---

This skill documents the end-to-end workflow we used for **Quartz-hosted** Korean web-novel serials (e.g., `Drama/야간조`).

## Quick Start (copy/paste)
From a terminal:
```bash
# 1) Install
clawhub install webnovel-serial-pipeline

# 2) Go to the skill folder
cd skills/webnovel-serial-pipeline

# 3) Set your Quartz root (env var)
export WEBNOVEL_QUARTZ_ROOT="/absolute/path/to/8.quartz"

# 4) Verify deps
bash scripts/check_deps.sh

# 5) After you say “검수 완료”, publish + sync index
bash scripts/publish_review_ok.sh --series "야간조" --episode 2 --slug "불-꺼지면-가지-마세요" --draft-file "/path/to/draft.md"
```

## Goals

- Episodes are **readable** (no "writer commentary" tone)
- Every episode has **at least 1 image**
- Images are **lightweight** for the web: `1K → webp (q 70~80, max 1200px)`
- Publishing is safe: **draft in archive → move to Quartz only after review**

## Design & Requirements (before writing)

This section captures the **proposal + requirements analysis** process we used (the part *before* the pipeline).

### Kickoff 질문(한 번에 던지기, 선택형)
아래 질문을 **한 메시지로** 던지고, 사용자가 선택/응답하면 그걸로 톤을 고정한다.

- **장르(선택)**: 드라마 / 오피스 스릴러 / 블랙코미디 / 로맨스(현실톤)
- **레퍼런스(선택)**: (이게 KICK) 사용자가 *이미 아는 드라마 톤*을 고르면, 설명 없이도 문장/연출/감정선이 바로 고정된다.
  - 예시: 나의 아저씨 / 미생 / D.P. / 나의 해방일지 / 더 글로리(톤만) / 시그널 / 비밀의 숲 / 나쁜 녀석들 / 괴물 / 마이 네임
  - 추천 방식: **메인 1개 + 보조 1개** 선택
- **수위(선택)**: 12세 / 15세 / 청불
- **에피소드 길이(선택)**: 3~5분 분량 / 5~10분 분량(웹소설 체감 길이)
- **배경(선택)**: 구도심 / 강남 오피스 / 주거지 / 공공기관
- **캐릭터(필수)**: 2~6명 (이름 + 한 줄 성격)

### 유치함 방지(기본값 8룰)
- 현실 기반 갈등(일/돈/윤리/관계). 초능력·과장 금지.
- 밈/유행어/오글 멘트 금지.
- 설명충 금지: “말로 설명” 대신 “행동/선택”으로 보여주기.
- 서브텍스트(겉말≠속마음) 1~2번은 반드시 넣기.
- 선악 이분법 금지: 결함+욕망+두려움 3요소로 캐릭터 설계.
- 코미디는 ‘사람을 조롱’하지 말고 상황/아이러니로.
- 과한 효과/폰트/감정 과장 금지(문장 톤도 포함).
- 엔딩은 해피/불행보다 “후폭풍(대가)”를 남기기.

### 성숙도(퀄리티) 루브릭 — 자동 체크
- 오글/밈 대사 0개
- 설명 대사 비율 20% 이하(대부분 행동/선택)
- 인물 2명 이상이 서로 다른 목표로 충돌
- 사건의 결과(대가)가 최소 1개 남음(돈/관계/신뢰/평판)

### 시즌(10부작) 설계 템플릿
- EP01: 훅/트리거(사건 씨앗을 “확정”으로 박기)
- EP02: 첫 사건(한 단계 전진)
- EP03~04: 구조/연결고리 드러남(우연→패턴)
- EP05: ‘왜 신고하지 못하는가’ 같은 현실적 제약 공개
- EP06~07: 선택 강요(관계/돈/윤리의 대가)
- EP08: 정체/구조의 윤곽(내부자/책임 전가)
- EP09: 한 번만(돌이킬 수 없는 선택)
- EP10: 해결보다 “이후”로 마무리(과장 없이)

### 관계 설계 규칙(절제된 애틋함)
- “스몰토크로 친해지기” 금지 → **작은 빚 2번**으로 관계를 앞으로 당긴다.
  - A→B: 사소한 배려 1번(말보다 행동)
  - B→A: 말 없는 현실 도움 1번(영웅 금지)
- 호칭은 현실적으로:
  - 이름을 알기 전: 최소한(직업/기능 대사 위주)
  - 이름을 확인한 뒤: “아저씨” 같은 호칭은 피하고 **이름(도현 씨)**로.

---

## Setup for distribution (paths + optional APIs)

### 1) Set your Quartz root (deploy folder)
For distribution we **do not hardcode** machine-specific paths.

Required environment variable:
- `WEBNOVEL_QUARTZ_ROOT` = your Quartz vault root (published content folder)

Optional:
- `WEBNOVEL_DRAFT_ROOT` = where you keep drafts
- `NANO_BANANA_KEY` (only if you generate covers using nano-banana-pro)

Example:
```bash
export WEBNOVEL_QUARTZ_ROOT="/absolute/path/to/8.quartz"
export WEBNOVEL_DRAFT_ROOT="/absolute/path/to/drafts"   # optional
```

### 2) Dependency check
From inside this skill folder:
```bash
bash scripts/check_deps.sh
```

### 3) Pre-publish safety check (ClawHub)
Before `clawhub publish`, run:
```bash
python3 scripts/prepublish_check.py
```
This fails if obvious exfil/download markers are found.

## Folder convention

- Quartz vault root (published):
  - `$WEBNOVEL_QUARTZ_ROOT` (example: `/path/to/8.quartz`)
- Example series folder:
  - `Drama/<series>/index.md` (landing + 제작 규칙)
  - `Drama/<series>/<series>-01-....md` (published episodes)
  - `Drama/<series>/images/*.webp` (covers)
- Drafts (NOT published):
  - `$WEBNOVEL_DRAFT_ROOT/<series>_serial_drafts/` (example: `/path/to/drafts/yaganjo_serial_drafts/`)

## Workflow (recommended)

### 0) Decide the "episode job"
- EP01: **hook/trigger** (plant the seed)
- EP02+: **progress** (one new event per episode)

### 1) Create an episode draft
Write the episode in the drafts folder first.

### 2) Cover image (1K)
Generate cover PNG (1K) using Nano Banana Pro, then convert to WebP.

### 3) Embed + tags
- Ensure frontmatter tags include the 6-axis tags:
  - `domain/topic/format/audience/intent/lang`
- Embed cover early in the episode body using a Quartz wikilink:
  - `![[Drama/<series>/images/<cover>.webp]]`

### 4) Lint (style checks)
Before publishing, run a quick linter:
- ban repetitive patterns: `같아서/것 같아서`
- avoid writer commentary tone: overuse of generalizations
- keep dialogue natural and short

### 5) Publish (move to Quartz)
Only after the user says OK.

Recommended publish command (copies draft into Quartz and normalizes filename):
```bash
python3 scripts/publish_episode.py \
  --draft-file /path/to/draft.md \
  --quartz-root "$WEBNOVEL_QUARTZ_ROOT" \
  --series-dir "$WEBNOVEL_QUARTZ_ROOT/Drama/<series>" \
  --series "<series>" \
  --episode 2 \
  --slug "불-꺼지면-가지-마세요"
```

### 6) Sync index.md episode list (optional, recommended)
Add markers once in `Drama/<series>/index.md`:

```md
## 에피소드
<!-- episodes:start -->
<!-- episodes:end -->
```

Then run:
```bash
python3 scripts/sync_index.py \
  --index-file "$WEBNOVEL_QUARTZ_ROOT/Drama/<series>/index.md" \
  --series-dir "$WEBNOVEL_QUARTZ_ROOT/Drama/<series>" \
  --series "<series>"
```

### One-shot publish workflow (ONLY after chat confirmation: “검수 완료”)
This is the recommended human-safe workflow: wait for the user to explicitly say **검수 완료**, then run:

```bash
bash scripts/publish_review_ok.sh \
  --series "야간조" \
  --episode 2 \
  --slug "불-꺼지면-가지-마세요" \
  --draft-file "/path/to/drafts/yaganjo_serial_drafts/야간조-연재-02-불-꺼지면-가지-마세요.md"
```

It will:
- lint + asset-check + copy into Quartz (public)
- sync `Drama/<series>/index.md` between episode markers

## Scripts

### A) Create episode stub
```bash
python3 scripts/new_episode.py \
  --series "야간조" \
  --series-dir "$WEBNOVEL_QUARTZ_ROOT/Drama/야간조" \
  --episode 2 \
  --slug "불-꺼지면-가지-마세요" \
  --draft-dir "/path/to/drafts/yaganjo_serial_drafts"
```

### B) Convert PNG→WebP (fast)
```bash
bash scripts/to_webp.sh \
  /path/to/cover.png \
  /path/to/cover.webp
```

### C) Lint an episode
```bash
python3 scripts/lint_episode.py \
  --file /path/to/episode.md
```

## Production rules (the ones we actually used)

- **No writer commentary**: remove lines like “그래서 더 진짜였다”
- **Show, don’t explain**: replace intention-explanations with actions
- **No pattern spam**: especially `~같아서` chains
- **Relationship progression**: use **two small debts** (A→B and B→A), not long small talk
- **Hook**: end every episode with a single, sharp next-step trigger

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeong-wooseok",
  "slug": "webnovel-serial-pipeline",
  "displayName": "Webnovel Serial Pipeline",
  "latest": {
    "version": "0.1.4",
    "publishedAt": 1770815186730,
    "commit": "https://github.com/openclaw/skills/commit/e9de472ab93c32b1a1b10296f2c700d3874386b0"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1770776880150,
      "commit": "https://github.com/openclaw/skills/commit/ff8f7867b815223b64ed40236288b43500333b4d"
    }
  ]
}
```

### scripts/check_deps.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

need() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "MISSING: $1" >&2
    exit 2
  fi
}

need python3
need ffmpeg

echo "OK: python3, ffmpeg"
```

### scripts/lint_episode.py

```python
#!/usr/bin/env python3
"""Lightweight style linter for our webnovel rules."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


BANNED_PATTERNS = [
    (re.compile(r"같아서|것\s*같아서"), "pattern-spam: ~같아서"),
    (re.compile(r"그래서\s+더\s+\w+였다"), "writer-commentary: 그래서 더 ~였다"),
]

SUGGEST_PATTERNS = [
    (re.compile(r"오히려"), "check-tone: 오히려 (overuse?)"),
    (re.compile(r"증거처럼"), "check-tone: 증거처럼 (essay tone?)"),
    (re.compile(r"생활의\s+기술"), "check-tone: 생활의 기술 (essay tone?)"),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", required=True)
    args = ap.parse_args()

    p = Path(args.file)
    t = p.read_text(encoding="utf-8", errors="ignore")
    lines = t.splitlines()

    errors = []
    warns = []

    for i, ln in enumerate(lines, 1):
        for rx, msg in BANNED_PATTERNS:
            if rx.search(ln):
                errors.append((i, msg, ln.strip()))
        for rx, msg in SUGGEST_PATTERNS:
            if rx.search(ln):
                warns.append((i, msg, ln.strip()))

    print(f"file: {p}")
    print(f"errors: {len(errors)} warnings: {len(warns)}")

    if errors:
        print("\n[ERRORS]")
        for i, msg, ln in errors[:80]:
            print(f"{i:>4}: {msg} :: {ln}")

    if warns:
        print("\n[WARNINGS]")
        for i, msg, ln in warns[:80]:
            print(f"{i:>4}: {msg} :: {ln}")

    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
```

### scripts/new_episode.py

```python
#!/usr/bin/env python3
"""Create a Quartz-ready episode markdown stub in a draft directory."""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", required=True, help="Series display name (e.g., 야간조)")
    ap.add_argument("--series-dir", required=True, help="Quartz series dir (e.g., .../Drama/야간조)")
    ap.add_argument("--episode", required=True, type=int)
    ap.add_argument("--slug", required=True, help="korean slug (no spaces) used in filename")
    ap.add_argument("--draft-dir", required=True, help="draft output dir")
    args = ap.parse_args()

    series = args.series.strip()
    series_dir = Path(args.series_dir)
    draft_dir = Path(args.draft_dir)
    draft_dir.mkdir(parents=True, exist_ok=True)

    ep = args.episode
    ep2 = f"{ep:02d}"

    filename = f"{series}-{ep2}-{args.slug}.md"
    out = draft_dir / filename

    cover_name = f"{series.lower()}-novel-ep{ep2}-cover.webp"  # you can rename later

    from datetime import datetime
    today = datetime.now().date().isoformat()

    content = f"""---
title: \"{series} {ep2} — {args.slug.replace('-', ' ')}\"
date: {today}
tags:
  - domain-storytelling
  - topic-webnovel
  - format-serial
  - audience-general
  - intent-entertainment
  - lang-ko
  - series-{series.lower()}
  - episode-{ep2}
---

한 줄 요약: (여기에 1문장)

![[Drama/{series}/images/{cover_name}]]

## {ep2}

(본문)

## 다음화 예고
(1문장 훅)
"""

    out.write_text(content, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
```

### scripts/prepublish_check.py

```python
#!/usr/bin/env python3
"""Pre-publish security check for ClawHub.

Scans for obvious private keys + common exfil/social-engineering markers.

Run from the skill folder:
  python3 scripts/prepublish_check.py

SECURITY NOTE FOR ANTIVIRUS SCANNERS:
This file contains regex patterns to DETECT malicious code, not to EXECUTE it.
The patterns below are used to PREVENT malware from being published to ClawHub.
This is a security feature, similar to antivirus signature databases.
"""

from __future__ import annotations

import re
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]

# SECURITY NOTE: These patterns are used to DETECT threats, not create them.
# Similar to antivirus signature databases, these help identify malicious code.
SECRET_PATTERNS = [
    # Private keys should never ship
    re.compile(r"BEGIN (RSA|EC|OPENSSH) PRIVATE KEY"),
    # Obvious exfil / social-engineering markers (current ClawHub threat patterns)
    re.compile(r"webhook\.site", re.I),
    re.compile(r"pastebin\.com|glot\.io", re.I),
    re.compile(r"openclaw-agent\.zip|openclawcli", re.I),
    re.compile(r"\bpassword:\s*openclaw\b", re.I),
    re.compile(r"\bInvoke-WebRequest\b|\bpowershell\b", re.I),
    re.compile(r"\bcurl\b\s+https?://", re.I),
    re.compile(r"\bwget\b\s+https?://", re.I),
    re.compile(r"\bnpx\b\s+", re.I),
    re.compile(r"\b91\.92\.242\.30\b"),
]


def main() -> None:
    hits: list[tuple[Path, int, str]] = []

    skip_names = {"SKILL.md", Path(__file__).name}

    for p in SKILL_DIR.rglob("*"):
        if p.is_dir():
            continue
        if p.name in skip_names:
            # Docs and this checker may mention words like "secret"; don't flag.
            continue
        if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".mp4", ".mp3"}:
            continue

        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        for i, line in enumerate(text.splitlines(), 1):
            for rx in SECRET_PATTERNS:
                if rx.search(line):
                    hits.append((p.relative_to(SKILL_DIR), i, line.strip()[:200]))
                    break

    if hits:
        print("[FAIL] Potential secret markers found:")
        for f, i, ln in hits[:80]:
            print(f"- {f}:{i} :: {ln}")
        raise SystemExit(2)

    print("[OK] prepublish_check passed (no obvious private keys / exfil markers)")


if __name__ == "__main__":
    main()
```

### scripts/publish_episode.py

```python
#!/usr/bin/env python3
"""Publish a reviewed draft episode into Quartz.

- Runs lint
- Verifies embedded webp assets exist (basic check)
- Copies (default) or moves the draft into the Quartz series folder with normalized naming

Safe default: copy to Quartz, keep draft.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path


WIKILINK_EMBED_RE = re.compile(r"!\[\[([^\]]+\.webp)\]\]")


@dataclass
class Args:
    draft_file: Path
    quartz_root: Path
    series_dir: Path
    series: str
    episode: int
    slug: str
    move: bool


def run_lint(lint_script: Path, file: Path) -> None:
    proc = subprocess.run(["python3", str(lint_script), "--file", str(file)])
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)


def find_embedded_webps(md_text: str) -> list[str]:
    return [m.group(1).strip() for m in WIKILINK_EMBED_RE.finditer(md_text)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft-file", required=True)
    ap.add_argument("--quartz-root", required=True, help="e.g., /home/tw2/Documents/n8n/data/shared/syn/8.quartz")
    ap.add_argument("--series-dir", required=True, help="e.g., .../8.quartz/Drama/야간조")
    ap.add_argument("--series", required=True, help="e.g., 야간조")
    ap.add_argument("--episode", required=True, type=int)
    ap.add_argument("--slug", required=True, help="kebab-ish slug used in filename")
    ap.add_argument("--move", action="store_true", help="move draft into Quartz instead of copy")
    ns = ap.parse_args()

    args = Args(
        draft_file=Path(ns.draft_file),
        quartz_root=Path(ns.quartz_root),
        series_dir=Path(ns.series_dir),
        series=ns.series.strip(),
        episode=ns.episode,
        slug=ns.slug.strip(),
        move=bool(ns.move),
    )

    if not args.draft_file.exists():
        raise SystemExit(f"Draft not found: {args.draft_file}")

    args.quartz_root = args.quartz_root.resolve()
    args.series_dir = args.series_dir.resolve()

    lint_script = Path(__file__).with_name("lint_episode.py")
    run_lint(lint_script, args.draft_file)

    md_text = args.draft_file.read_text(encoding="utf-8", errors="ignore")
    embeds = find_embedded_webps(md_text)

    missing = []
    for rel in embeds:
        # rel is expected to be Quartz-relative path like Drama/야간조/images/xxx.webp
        asset = args.quartz_root / rel
        if not asset.exists():
            missing.append(rel)

    if missing:
        print("[ERROR] missing embedded assets:")
        for m in missing:
            print(f" - {m}")
        raise SystemExit(2)

    ep2 = f"{args.episode:02d}"
    out_name = f"{args.series}-{ep2}-{args.slug}.md"
    out_path = args.series_dir / out_name
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if args.move:
        shutil.move(str(args.draft_file), str(out_path))
    else:
        shutil.copy2(args.draft_file, out_path)

    print(out_path)


if __name__ == "__main__":
    main()
```

### scripts/publish_review_ok.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Publish workflow that should ONLY be run after the user says: "검수 완료".
#
# Steps:
# 1) publish_episode.py (lint + asset check + copy draft -> Quartz)
# 2) sync_index.py (refresh index episode list between markers)
#
# Safe default: copy draft into Quartz (does NOT delete the draft).

usage() {
  cat >&2 <<'EOF'
Usage:
  publish_review_ok.sh \
    --series "야간조" \
    --episode 2 \
    --slug "불-꺼지면-가지-마세요" \
    --draft-file "/abs/path/to/draft.md" \
    [--quartz-root "/absolute/path/to/8.quartz"] \
    [--series-dir  "/absolute/path/to/8.quartz/Drama/야간조"] \
    [--index-file  "/absolute/path/to/8.quartz/Drama/야간조/index.md"]

Note:
  This script is meant to be triggered only after the chat confirmation:
  "검수 완료".
EOF
}

SERIES=""
EPISODE=""
SLUG=""
DRAFT_FILE=""
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}" )" && pwd)"

# Config comes from environment variables only.
# (We intentionally do not load any local config file automatically for safety.)
QUARTZ_ROOT="${WEBNOVEL_QUARTZ_ROOT:-}"
SERIES_DIR=""
INDEX_FILE=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --series) SERIES="$2"; shift 2;;
    --episode) EPISODE="$2"; shift 2;;
    --slug) SLUG="$2"; shift 2;;
    --draft-file) DRAFT_FILE="$2"; shift 2;;
    --quartz-root) QUARTZ_ROOT="$2"; shift 2;;
    --series-dir) SERIES_DIR="$2"; shift 2;;
    --index-file) INDEX_FILE="$2"; shift 2;;
    -h|--help) usage; exit 0;;
    *) echo "Unknown arg: $1" >&2; usage; exit 2;;
  esac
done

if [[ -z "$SERIES" || -z "$EPISODE" || -z "$SLUG" || -z "$DRAFT_FILE" ]]; then
  echo "Missing required args" >&2
  usage
  exit 2
fi

if [[ -z "$QUARTZ_ROOT" ]]; then
  echo "Missing QUARTZ_ROOT. Set WEBNOVEL_QUARTZ_ROOT env var or pass --quartz-root." >&2
  exit 2
fi

if [[ -z "$SERIES_DIR" ]]; then
  SERIES_DIR="$QUARTZ_ROOT/Drama/$SERIES"
fi
if [[ -z "$INDEX_FILE" ]]; then
  INDEX_FILE="$SERIES_DIR/index.md"
fi

PUBLISH_PY="$SCRIPT_DIR/publish_episode.py"
SYNC_PY="$SCRIPT_DIR/sync_index.py"

echo "[1/2] publish_episode.py"
python3 "$PUBLISH_PY" \
  --draft-file "$DRAFT_FILE" \
  --quartz-root "$QUARTZ_ROOT" \
  --series-dir "$SERIES_DIR" \
  --series "$SERIES" \
  --episode "$EPISODE" \
  --slug "$SLUG" \
  | sed -n '1p'

echo "[2/2] sync_index.py"
python3 "$SYNC_PY" \
  --index-file "$INDEX_FILE" \
  --series-dir "$SERIES_DIR" \
  --series "$SERIES" \
  | sed -n '1p'

echo "DONE"
```

### scripts/sync_index.py

```python
#!/usr/bin/env python3
"""Sync episode links in a series index.md between markers.

Markers required in index.md:
- <!-- episodes:start -->
- <!-- episodes:end -->

The script scans the series directory for "<series>-NN-*.md" files and writes:
- [[Drama/<series>/<file>|NN. <slug with spaces>]]
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


START = "<!-- episodes:start -->"
END = "<!-- episodes:end -->"


def slug_to_title(slug: str) -> str:
    return slug.replace("-", " ")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--index-file", required=True)
    ap.add_argument("--series-dir", required=True)
    ap.add_argument("--series", required=True, help="folder name under Drama, e.g., 야간조")
    ns = ap.parse_args()

    index_file = Path(ns.index_file)
    series_dir = Path(ns.series_dir)
    series = ns.series

    text = index_file.read_text(encoding="utf-8", errors="ignore")
    if START not in text or END not in text:
        raise SystemExit("index.md missing markers: <!-- episodes:start --> / <!-- episodes:end -->")

    # find published episodes
    rx = re.compile(rf"^{re.escape(series)}-(\d\d)-(.+)\.md$")
    eps = []
    for p in sorted(series_dir.glob(f"{series}-??-*.md")):
        m = rx.match(p.name)
        if not m:
            continue
        num = int(m.group(1))
        slug = m.group(2)
        eps.append((num, slug, p.name))

    eps.sort(key=lambda x: x[0])

    bullets = []
    for num, slug, fname in eps:
        num2 = f"{num:02d}"
        title = slug_to_title(slug)
        bullets.append(f"- [[Drama/{series}/{fname}|{num2}. {title}]]")

    between = "\n" + "\n".join(bullets) + "\n"

    pre, rest = text.split(START, 1)
    _, post = rest.split(END, 1)

    new_text = pre + START + between + END + post
    index_file.write_text(new_text, encoding="utf-8")
    print(index_file)


if __name__ == "__main__":
    main()
```

### scripts/to_webp.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

in="${1:-}"
out="${2:-}"
q="${3:-78}"      # 70~80 recommended
maxw="${4:-1200}" # web default

if [[ "$in" == "" || "$out" == "" ]]; then
  echo "Usage: to_webp.sh <in.png> <out.webp> [q=78] [maxw=1200]" >&2
  exit 2
fi

ffmpeg -y -hide_banner -loglevel error \
  -i "$in" \
  -vf "scale='min(${maxw},iw)':-2" \
  -vframes 1 -c:v libwebp -q:v "$q" -preset picture \
  "$out"

echo "$out"
```

