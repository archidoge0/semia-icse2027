---
name: youtube-shorts-automation
description: YouTube Shorts 자동 생성 및 업로드 파이프라인. Deevid AI Agent로 이미지→영상(BGM+음성 포함) 생성 후 YouTube에 업로드. 크론잡으로 매일 자동 실행 가능. Use when generating short-form vertical videos, creating AI-generated video content, uploading to YouTube Shorts, or automating daily video content pipelines.
---

# YouTube Shorts Automation

Deevid AI로 이미지/영상 생성 → YouTube Shorts 업로드 자동화 스킬.

## 전체 파이프라인

```
1. 이미지 생성 (Deevid AI)
2. Agent 영상 생성 (Deevid Agent — 오디오 포함)
3. 영상 다운로드
4. YouTube 업로드
5. (선택) Telegram으로 결과 전송
```

## 핵심 규칙

- **⚠️ "이미지를 동영상으로" 도구 사용 금지** → 무음 영상만 나옴
- **✅ Deevid Agent** (`https://deevid.ai/ko/agent`) 사용 → BGM+대사 포함
- 영상 비율: **9:16** (세로, Shorts 필수)
- 영상 길이: **60초 이하** (8~10초 권장)

## 설정 파일 구조

채널별 설정을 JSON으로 관리. 예시: [references/config_example.json](references/config_example.json)

필수 필드:
- `channel`: 채널명
- `deevid_prompt`: 이미지 생성 프롬프트 (영어, 9:16 명시)
- `youtube.title_template`: 업로드 제목 (`#shorts` 포함)
- `youtube.description_template`: 업로드 설명
- `youtube.tags`: 쉼표 구분 태그

## 단계별 실행

### 1. 이미지 생성
Deevid AI 웹에서 이미지 생성. 프롬프트에 `9:16 vertical format` 포함.
- 비용: 6 크레딧/장
- 상세: [references/deevid-agent-workflow.md](references/deevid-agent-workflow.md)

### 2. Agent 영상 생성
Deevid Agent에 이미지 업로드 + 프롬프트 → 영상 생성 (2-5분 소요).
- 비용: 20 크레딧/8초
- 모델: Start Image Master V2.0
- 상세: [references/deevid-agent-workflow.md](references/deevid-agent-workflow.md)

### 3. YouTube 업로드
```bash
python3 scripts/youtube_upload.py \
  --file video.mp4 \
  --title "제목 #shorts" \
  --description "설명" \
  --tags "tag1,tag2"
```
- 사전 설정: OAuth `client_secret.json` + `token.json` 필요
- 상세: [references/youtube-upload.md](references/youtube-upload.md)

### 4. 크론잡 등록 (OpenClaw)
매일 정해진 시간에 isolated session으로 파이프라인 실행.
크론잡 payload에 전체 워크플로 설명 + 환경 경로 포함.

## 트러블슈팅

| 문제 | 원인 | 해결 |
|------|------|------|
| 무음 영상 | "이미지를 동영상으로" 도구 사용 | Agent 사용으로 전환 |
| 업로드 실패 | token.json 만료 | 재인증 또는 refresh |
| Deevid 로그인 풀림 | 세션 만료 | 브라우저에서 재로그인 |
| 영상 URL 추출 실패 | SPA 렌더링 지연 | 대기 시간 늘리기 |

## [Additional Markdown]

### references/deevid-agent-workflow.md

# Deevid Agent 영상 생성 워크플로

## 개요
Deevid AI Agent (https://deevid.ai/ko/agent)를 사용하여 이미지 → 영상 변환.
**⚠️ "이미지를 동영상으로" 도구 절대 사용 금지** → 무음 영상만 생성됨.
Agent는 Start Image Master V2.0 모델 사용 → BGM + 대사 포함 영상 생성.

## 비용
- Agent 영상: 8초 = 20 크레딧 (오디오 포함)
- 이미지 생성: 1장 = 6 크레딧

## 이미지 생성 단계
1. https://deevid.ai/ko/ 접속 (로그인 필요)
2. "이미지 만들기" 선택
3. 프롬프트 입력 (9:16 세로 비율 지정)
4. 생성 후 이미지 URL 확보 (CDN: `sp.deevid.ai/storage/...`)
5. 이미지 다운로드: `curl -o image.jpg <URL>`

## Agent 영상 생성 단계
1. https://deevid.ai/ko/agent 접속
2. 파일 첨부 input (`input[type=file]`)으로 이미지 업로드
3. contenteditable div에 영상 프롬프트 입력
   - 예: "이 이미지를 기반으로 계단을 오르는 여성의 짧은 영상을 만들어줘. 경쾌한 배경음악과 함께."
4. "만들기" 버튼 클릭
5. 생성 완료까지 대기 (보통 2-5분)
6. 결과 영상 URL 추출: `<video>` 태그의 `src` 속성
   - CDN 패턴: `https://sp.deevid.ai/storage/v1/object/public/user-video/{uuid}.mp4`
7. 영상 다운로드: `curl -o video.mp4 <URL>`

## 브라우저 조작 주의사항
- Deevid는 SPA → 페이지 로딩 후 요소 렌더링 대기 필요
- Agent 채팅은 contenteditable div 사용 (일반 textarea 아님)
- 영상 생성 중 페이지 이탈 금지
- 영상 완료 시 카드 형태로 결과 표시 → video 태그에서 src 추출

### references/youtube-upload.md

# YouTube Shorts 업로드

## 사전 요구사항
- Google Cloud Console에서 OAuth 클라이언트 생성 (YouTube Data API v3 활성화)
- `client_secret.json` 다운로드
- 첫 실행 시 브라우저 OAuth 인증 → `token.json` 생성됨
- Python 패키지: `google-api-python-client`, `google-auth-oauthlib`

## 업로드 스크립트 사용법
```bash
python3 scripts/youtube_upload.py \
  --file video.mp4 \
  --title "제목 #shorts" \
  --description "설명" \
  --tags "tag1,tag2"
```

## Shorts 조건
- 60초 이하
- 9:16 세로 비율
- 제목 또는 태그에 `#shorts` 포함

## 주의사항
- `token.json` 만료 시 자동 갱신 (refresh_token 있으면)
- 업로드 후 반환값: video_id → `https://youtube.com/shorts/{video_id}`
- 기본 공개(public) 설정, `--privacy` 옵션으로 변경 가능


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kangjjang",
  "slug": "youtube-shorts-automation",
  "displayName": "YouTube Shorts Automation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770974988359,
    "commit": "https://github.com/openclaw/skills/commit/30136ba8f99115f02e93d1aaf7a995ea4a72c6a4"
  },
  "history": []
}
```

### references/config_example.json

```json
{
  "channel": "계단업",
  "deevid_prompt": "A fit Korean woman in her late 20s wearing black leggings and a crop top, slightly sweating, climbing stairs in a modern office building. Realistic photography style, natural lighting, 9:16 vertical format.",
  "youtube": {
    "title_template": "오늘도 계단으로 출근 🏢🔥 #shorts #계단업 #운동",
    "description_template": "매일 계단 오르기로 건강한 출근! 🏃‍♀️💪\n계단업과 함께 하루를 시작하세요.\n\n#계단업 #StairUp #계단운동 #출근운동 #건강습관 #다이어트 #shorts",
    "tags": "계단업,StairUp,계단운동,출근운동,건강,다이어트,shorts,운동브이로그"
  },
  "video_settings": {
    "quality": "V2.5",
    "resolution": "720P",
    "duration": "10s",
    "aspect_ratio": "9:16"
  }
}
```

### scripts/youtube_upload.py

```python
#!/usr/bin/env python3
"""YouTube Shorts 업로드 스크립트

사용법:
  python3 youtube_upload.py --file VIDEO.mp4 --title "제목" --description "설명" [--tags "tag1,tag2"]

첫 실행 시 OAuth 브라우저 인증이 필요합니다.
인증 토큰은 token.json에 저장되어 재사용됩니다.
"""

import argparse
import os
import sys
import json
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
SCRIPT_DIR = Path(__file__).parent
CLIENT_SECRET_FILE = SCRIPT_DIR / "client_secret.json"
TOKEN_FILE = SCRIPT_DIR / "token.json"


def get_authenticated_service():
    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CLIENT_SECRET_FILE.exists():
                print(f"ERROR: {CLIENT_SECRET_FILE} not found!")
                print("Google Cloud Console에서 OAuth 클라이언트 ID를 생성하고")
                print(f"JSON 파일을 {CLIENT_SECRET_FILE}에 저장하세요.")
                sys.exit(1)
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CLIENT_SECRET_FILE), SCOPES
            )
            creds = flow.run_local_server(port=8090, open_browser=True)

        TOKEN_FILE.write_text(creds.to_json())

    return build("youtube", "v3", credentials=creds)


def upload_video(youtube, file_path, title, description, tags=None, category="22"):
    body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags or [],
            "categoryId": category,
        },
        "status": {
            "privacyStatus": "public",
            "selfDeclaredMadeForKids": False,
        },
    }

    media = MediaFileUpload(file_path, chunksize=1024 * 1024, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    print(f"업로드 중: {file_path}")
    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"  진행: {int(status.progress() * 100)}%")

    video_id = response["id"]
    print(f"✅ 업로드 완료! https://youtube.com/shorts/{video_id}")
    return video_id


def main():
    parser = argparse.ArgumentParser(description="YouTube Shorts 업로드")
    parser.add_argument("--file", required=True, help="영상 파일 경로")
    parser.add_argument("--title", required=True, help="영상 제목")
    parser.add_argument("--description", default="", help="영상 설명")
    parser.add_argument("--tags", default="", help="태그 (쉼표 구분)")
    parser.add_argument("--privacy", default="public", choices=["public", "private", "unlisted"])
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"ERROR: 파일을 찾을 수 없습니다: {args.file}")
        sys.exit(1)

    youtube = get_authenticated_service()
    tags = [t.strip() for t in args.tags.split(",") if t.strip()] if args.tags else []

    video_id = upload_video(youtube, args.file, args.title, args.description, tags)
    return video_id


if __name__ == "__main__":
    main()
```

