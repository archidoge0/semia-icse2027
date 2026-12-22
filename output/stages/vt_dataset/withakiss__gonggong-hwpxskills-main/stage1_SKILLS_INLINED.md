---
name: hwpx_my
description: "HWPX 문서(.hwpx 파일)를 생성, 읽기, 편집, 템플릿 치환하는 스킬. 한글 HWPX 포맷을 다루며 양식 기반 템플릿 치환 워크플로우를 제공합니다."
---

# hwpx_my

HWPX 문서 생성·편집 스킬 (hwpx_my)

이 스킬은 ZIP-level 치환을 통한 템플릿 기반 문서 생성을 지원합니다. 기본 제공 템플릿은 `assets/report-template.hwpx` 입니다. 사용자가 업로드한 템플릿은 `uploads/` 폴더에 놓아 사용합니다. 결과는 `outputs/`에 생성됩니다.

Commands:
- analyze-template <path> : 템플릿 내 텍스트 플레이스홀더를 추출
- apply-template <template> <mapping.json> <out.hwpx> : mapping에 따라 치환하고 outputs에 저장

Notes:
- For full ObjectFinder features install python-hwpx; a lightweight shim is provided under lib/hwpx_shim.py if python-hwpx is unavailable.

License: MIT

## [Additional Markdown]

### README.md

# hwpx_my
hwpx 템플릿을 활용한 생성형 AI 문서 작성

### README_BACKUP_44938.md

# hwpx_my
<<<<<<< HEAD
hwpx 템플릿을 활용한 생성형 AI 문서 작성
=======

HWPX 문서(.hwpx) 생성·편집·템플릿 치환 스킬 (hwpx_my)

이 스킬은 python-hwpx를 사용해 HWPX 양식을 기반으로 문서를 생성하거나 플레이스홀더를 치환합니다.

사용법 (로컬):

1. 필수: 의존성 설치
   ```bash
   python3 -m pip install --user -r requirements.txt
   ```

2. 사용자 업로드는 `uploads/`에 넣고, 결과는 `outputs/`에 생성됩니다.

3. 템플릿 분석
   ```bash
   ./run.py analyze-template assets/report-template.hwpx
   ```

4. 템플릿 적용
   ```bash
   ./run.py apply-template assets/report-template.hwpx mapping.json outputs/out.hwpx
   ```

참고: `scripts/fix_namespaces.py`가 후처리용으로 포함되어 있습니다. 모든 치환 후 이 스크립트를 실행해 네임스페이스를 정리합니다.
>>>>>>> 8164f45 (Finalize hwpx_my package and README/LICENSE/install script)

### README_BASE_44938.md


### README_LOCAL_44938.md

# hwpx_my
hwpx 템플릿을 활용한 생성형 AI 문서 작성

### README_REMOTE_44938.md

# hwpx_my

HWPX 문서(.hwpx) 생성·편집·템플릿 치환 스킬 (hwpx_my)

이 스킬은 python-hwpx를 사용해 HWPX 양식을 기반으로 문서를 생성하거나 플레이스홀더를 치환합니다.

사용법 (로컬):

1. 필수: 의존성 설치
   ```bash
   python3 -m pip install --user -r requirements.txt
   ```

2. 사용자 업로드는 `uploads/`에 넣고, 결과는 `outputs/`에 생성됩니다.

3. 템플릿 분석
   ```bash
   ./run.py analyze-template assets/report-template.hwpx
   ```

4. 템플릿 적용
   ```bash
   ./run.py apply-template assets/report-template.hwpx mapping.json outputs/out.hwpx
   ```

참고: `scripts/fix_namespaces.py`가 후처리용으로 포함되어 있습니다. 모든 치환 후 이 스크립트를 실행해 네임스페이스를 정리합니다.

### RELEASE.md

# Release v0.1.0

Initial hwpx_my package prepared for ClawHub.

## Changes
- Package skill as hwpx_my
- Added entrypoint run.py, shim fallback for hwpx, install script, README, LICENSE
- Workspace-relative paths and tests

## Installation
Follow install.sh or pip install -r requirements.txt (note: python-hwpx not on PyPI; shim provided).

## Notes
- For full functionality (ObjectFinder), install python-hwpx from source if available.



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "withakiss",
  "slug": "gonggong-hwpxskills-main",
  "displayName": "Gonggong Hwpxskills Main",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771266176975,
    "commit": "https://github.com/openclaw/skills/commit/91d407d4cbd4db38b75dc60633d55a10a6d0b68c"
  },
  "history": []
}
```

### clawhub.json

```json
{
  "name": "hwpx_my",
  "version": "0.1.0",
  "description": "HWPX 문서 생성·편집 스킬 (OpenClaw/ClawHub 패키지)",
  "repository": "git@github.com:withakiss/hwpx_my.git",
  "author": "용석",
  "license": "MIT",
  "keywords": [
    "hwpx",
    "hwp",
    "한글",
    "document",
    "template"
  ],
  "release_url": "https://github.com/withakiss/hwpx_my/releases/tag/v0.1.0",
  "screenshots": [
    "assets/screenshot_ui.png"
  ],
  "homepage": "https://github.com/withakiss/hwpx_my"
}
```

