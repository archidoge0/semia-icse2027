---
name: instagram-api
description: Manage an Instagram account. View profile, list posts, publish images/carousels, publish videos/Reels, and read/write comments. Use when the user requests any Instagram-related task.
allowed-tools: Bash(node scripts/*)
compatibility: Requires node (v22+), npm, and cloudflared (for local file uploads). Requires env var INSTAGRAM_ACCESS_TOKEN in a .env file. Requires internet access to graph.instagram.com.
metadata:
  version: "1.0"
---

# Instagram API Skill

A skill for managing an Instagram account via the Instagram Graph API. Supports profile viewing, post management, image publishing, video/Reels publishing, and comment operations.

## Prerequisites

- A `.env` file with credentials must be configured.
  - Required: `INSTAGRAM_ACCESS_TOKEN`
  - Recommended (for comment/reply via Facebook Graph): `FACEBOOK_USER_ACCESS_TOKEN`
  - Required for FB token refresh: `FACEBOOK_APP_ID`, `FACEBOOK_APP_SECRET`
- `cloudflared` must be installed for local image/video posting.
- If the user specifies a `.env` file path, append `--env <path>` to every command.
  - Example: `node scripts/get-profile.js --env /home/user/.instagram-env`
- All scripts must be run with this project root as the working directory.

## Available Commands

All commands automatically refresh the token before execution. No manual refresh needed.

### Refresh Token

```bash
# Instagram token refresh
node scripts/refresh-token.js

# Facebook user token refresh (for comments/replies flow)
node scripts/refresh-facebook-token.js
```

Manually refreshes token(s) and returns expiration info.

### View Profile

```bash
node scripts/get-profile.js
```

Returns profile info (name, username, account type, media count).

### List Posts

```bash
node scripts/get-posts.js [--limit 10]
```

Returns the user's post list. Use `--limit` to set the count (default: 10).

### View Post Detail

```bash
node scripts/get-post.js <media-id>
```

Returns post detail including like count and comment count.

### Publish Image

```bash
# Single image (URL)
node scripts/post-image.js --caption "Caption" https://example.com/photo.jpg

# Single image (local file)
node scripts/post-image.js --caption "Caption" ./photos/image.png

# Carousel — multiple images (URL)
node scripts/post-image.js --caption "Caption" https://example.com/a.jpg https://example.com/b.jpg

# Carousel — multiple images (local files)
node scripts/post-image.js --caption "Caption" ./img1.png ./img2.png ./img3.jpg
```

- 1 image → single post, 2+ images → automatically posted as carousel (max 10).
- Both URLs (`http://`, `https://`) and local file paths are supported, but mixing is not allowed.
- Supported local file formats: jpg, jpeg, png, gif, webp, heic/heif (HEIC is automatically converted to JPEG).

### Publish Video (Reels)

```bash
# Single video (URL)
node scripts/post-video.js --caption "Caption" https://example.com/video.mp4

# Single video (local file)
node scripts/post-video.js --caption "Caption" ./videos/clip.mp4

# With cover image and options
node scripts/post-video.js --caption "Caption" --cover https://example.com/cover.jpg --thumb-offset 5000 --share-to-feed true https://example.com/video.mp4

# Video carousel — multiple videos (URL)
node scripts/post-video.js --caption "Caption" https://example.com/a.mp4 https://example.com/b.mp4

# Video carousel — multiple videos (local files)
node scripts/post-video.js --caption "Caption" ./clip1.mp4 ./clip2.mov
```

- 1 video → Reels post, 2+ videos → automatically posted as carousel (max 10).
- Both URLs and local file paths are supported, but mixing is not allowed.
- Supported formats: mp4, mov (max 100MB per file).
- `--cover`, `--thumb-offset`, `--share-to-feed` options are only available for single video posts (not carousels).
- Video processing takes longer than images; the script waits up to 10 minutes.

### View Comments

```bash
node scripts/get-comments.js <media-id>
```

Returns comments and replies for a specific post.

### Post Comment

```bash
node scripts/post-comment.js <media-id> --text "Comment text"
```

### Reply to Comment

```bash
node scripts/reply-comment.js <comment-id> --text "Reply text"
```

## Workflow Guidelines

- When publishing images or videos, always confirm the caption with the user before executing.
- After publishing, report the result ID and permalink to the user (both are included in the output).
- Video processing takes longer than images. Inform the user that it may take a few minutes.
- When writing comments/replies, confirm the content with the user before executing.
- All command outputs are in JSON format.

## Error Handling

If the output contains an `error` field, an error has occurred. Explain the cause to the user and suggest a resolution.

```json
{ "error": "error message" }
```

## Security

### Token storage
- `refreshIgToken()` and `refreshFbToken()` overwrite tokens in the `.env` file in plaintext. Do not commit `.env` to version control.
- Create a dedicated Meta app with minimum required permissions (see below).

### Local file upload
- Local image/video posting starts a temporary [cloudflared Quick Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/get-started/create-local-tunnel/) to expose files so Instagram servers can download them.
- The tunnel is active only during the upload and is shut down immediately after.
- Only provide file paths you are comfortable briefly exposing to the internet.

### Minimum required permissions
When creating your Meta app, grant only these permissions:
- `instagram_business_basic` — profile and media read
- `instagram_content_publish` — image/video publishing
- `instagram_manage_comments` — comment read/write
- `pages_read_engagement` — required for comment API via Facebook Graph
- `pages_show_list` — required for page-linked Instagram accounts

## [Additional Markdown]

### README.md

# instagram-api

An [Agent Skills](https://agentskills.io) skill for managing an Instagram account. Works with both **Claude Code** and **OpenAI Codex**.

Agents execute individual scripts under `scripts/` and interpret JSON results — no interactive CLI involved.

## Features

- View profile and posts
- Publish single images or carousels (up to 10)
- Publish videos as Reels or video carousels (up to 10)
- Post from URLs or local files (via cloudflared tunnel)
- HEIC/HEIF auto-conversion to JPEG
- Read, write, and reply to comments
- Automatic token refresh on every command

## Setup

### 1. Install dependencies

```bash
npm install
```

### 2. Configure credentials

```bash
cp .env.example .env
```

Fill in your `.env`:

```
INSTAGRAM_ACCESS_TOKEN=<your-access-token>

# Recommended for comment/reply flows (uses Facebook Graph API)
FACEBOOK_USER_ACCESS_TOKEN=<your-fb-user-token>

# Required for FB token refresh
FACEBOOK_APP_ID=<fb-app-id>
FACEBOOK_APP_SECRET=<fb-app-secret>
```

To obtain these credentials:

1. Create a **Meta App** at [developers.facebook.com](https://developers.facebook.com/) and add the **Instagram** product.
2. In the App Dashboard, find your **App ID** and **App Secret** under App Settings > Basic (used as `FACEBOOK_APP_ID` / `FACEBOOK_APP_SECRET`).
3. Generate a **short-lived access token** via the Instagram Graph API Explorer or the Token Generator in the App Dashboard.
4. Exchange it for a **long-lived access token** (valid for 60 days, auto-refreshed by this skill):
   ```
   GET https://graph.instagram.com/access_token
     ?grant_type=ig_exchange_token
     &client_secret=<APP_SECRET>
     &access_token=<SHORT_LIVED_TOKEN>
   ```

### 3. Install cloudflared (for local image/video posting)

```bash
# macOS
brew install cloudflared

# Ubuntu / Debian
curl -L -o cloudflared.deb https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-$(dpkg --print-architecture).deb
sudo dpkg -i cloudflared.deb
```

## Install as a Skill

### Claude Code

```bash
ln -s "$(pwd)" ~/.claude/skills/instagram-api
```

Then use `/instagram-api` or let Claude invoke it automatically.

### OpenAI Codex

```bash
ln -s "$(pwd)" ~/.agents/skills/instagram-api
```

## Scripts

All scripts output JSON to stdout and logs to stderr.
All scripts support `--env <path>` to use a custom `.env` file.

| Script | Description |
|--------|-------------|
| `node scripts/get-profile.js` | View profile |
| `node scripts/get-posts.js [--limit N]` | List posts |
| `node scripts/get-post.js <media-id>` | View post detail |
| `node scripts/post-image.js --caption "..." <images>` | Publish image(s) |
| `node scripts/post-video.js --caption "..." <videos>` | Publish video(s) / Reels |
| `node scripts/get-comments.js <media-id>` | View comments |
| `node scripts/post-comment.js <media-id> --text "..."` | Post comment |
| `node scripts/reply-comment.js <comment-id> --text "..."` | Reply to comment |
| `node scripts/refresh-token.js` | Manually refresh IG token |
| `node scripts/refresh-facebook-token.js` | Manually refresh FB user token |

### Image publishing examples

```bash
# Single image from URL
node scripts/post-image.js --caption "Hello" https://example.com/photo.jpg

# Single local image
node scripts/post-image.js --caption "Hello" ./photo.png

# Carousel from local files
node scripts/post-image.js --caption "Hello" ./a.png ./b.jpg ./c.heic
```

### Video publishing examples

```bash
# Single video from URL (Reels)
node scripts/post-video.js --caption "Hello" https://example.com/video.mp4

# Single local video with cover image
node scripts/post-video.js --caption "Hello" --cover ./cover.jpg ./clip.mp4

# Video carousel from local files
node scripts/post-video.js --caption "Hello" ./a.mp4 ./b.mov
```

### Note on local video posting

Local file posting uses a cloudflared Quick Tunnel to temporarily expose files so that Instagram's servers can download them. This works well for images and small videos, but large video files (30MB+) may experience instability — Quick Tunnels have no uptime SLA, and slow transfer speeds can cause Instagram to timeout during the download. For reliable large video posting, consider uploading the video to a public URL first and passing the URL directly.

## Security

- **Token storage**: Token refresh overwrites values in `.env` in plaintext. Never commit `.env` to version control.
- **Local file upload**: A temporary cloudflared tunnel exposes files during upload only. The tunnel shuts down immediately after. Only provide file paths you are comfortable briefly exposing.
- **Minimum permissions**: Create a dedicated Meta app and grant only: `instagram_business_basic`, `instagram_content_publish`, `instagram_manage_comments`, `pages_read_engagement`, `pages_show_list`.

## Requirements

- Node.js v22+
- `cloudflared` — for local image/video posting only
- Instagram Graph API credentials (long-lived access token)

## Project Structure

```
instagram-api/
├── SKILL.md              # Skill entrypoint (agent instructions)
├── SPEC.md               # Technical specification
├── agents/
│   └── openai.yaml       # Codex config
├── scripts/
│   ├── _common.js        # Shared module (API, auth, tunnel, media)
│   ├── get-profile.js
│   ├── get-posts.js
│   ├── get-post.js
│   ├── post-image.js
│   ├── post-video.js
│   ├── get-comments.js
│   ├── post-comment.js
│   ├── reply-comment.js
│   ├── refresh-token.js
│   └── refresh-facebook-token.js
├── .env                  # Credentials (not committed)
└── package.json
```

---

# instagram-api (한국어)

Instagram 계정을 관리하는 [Agent Skills](https://agentskills.io) 스킬. **Claude Code**와 **OpenAI Codex** 모두에서 동작한다.

에이전트가 `scripts/` 하위의 개별 스크립트를 실행하고 JSON 결과를 해석하는 구조이다.

## 기능

- 프로필 및 게시물 조회
- 단일 이미지 또는 캐러셀 게시 (최대 10장)
- 비디오(Reels) 또는 비디오 캐러셀 게시 (최대 10개)
- URL 또는 로컬 파일로 게시 (cloudflared 터널 사용)
- HEIC/HEIF 이미지 자동 JPEG 변환
- 댓글 조회, 작성, 답글
- 매 명령 실행 시 자동 토큰 갱신

## 설정

### 1. 의존성 설치

```bash
npm install
```

### 2. 인스타그램 자격 증명 발급 및 설정

이 스킬을 사용하려면 **Meta 앱**과 **Instagram 장기 액세스 토큰**이 필요하다.

#### Meta 앱 생성

1. [developers.facebook.com](https://developers.facebook.com/)에서 **Meta 앱**을 생성하고 **Instagram** 제품을 추가한다.
2. 앱 대시보드의 앱 설정 > 기본에서 **앱 ID**와 **앱 시크릿**을 확인한다.

#### 장기 액세스 토큰 발급

1. Instagram Graph API 탐색기 또는 앱 대시보드의 토큰 생성기에서 **단기 액세스 토큰**을 발급받는다.
2. 아래 API를 호출하여 **장기 액세스 토큰**으로 교환한다 (유효기간 60일, 이 스킬이 자동 갱신):
   ```
   GET https://graph.instagram.com/access_token
     ?grant_type=ig_exchange_token
     &client_secret=<앱_시크릿>
     &access_token=<단기_토큰>
   ```

#### .env 설정

```bash
cp .env.example .env
```

```
INSTAGRAM_ACCESS_TOKEN=<장기-액세스-토큰>

# 댓글/답글 흐름에 권장 (Facebook Graph API 사용)
FACEBOOK_USER_ACCESS_TOKEN=<FB-사용자-토큰>

# FB 토큰 갱신 시 필수
FACEBOOK_APP_ID=<FB-앱-ID>
FACEBOOK_APP_SECRET=<FB-앱-시크릿>
```

### 3. cloudflared 설치 (로컬 이미지/비디오 게시 시 필요)

```bash
# macOS
brew install cloudflared

# Ubuntu / Debian
curl -L -o cloudflared.deb https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-$(dpkg --print-architecture).deb
sudo dpkg -i cloudflared.deb
```

## 스킬 설치

### Claude Code

```bash
ln -s "$(pwd)" ~/.claude/skills/instagram-api
```

이후 `/instagram-api`로 호출하거나 Claude가 자동으로 사용한다.

### OpenAI Codex

```bash
ln -s "$(pwd)" ~/.agents/skills/instagram-api
```

## 스크립트

모든 스크립트는 stdout에 JSON을 출력하고, 로그는 stderr로 보낸다.
모든 스크립트는 `--env <경로>`로 커스텀 `.env` 파일을 지정할 수 있다.

| 스크립트 | 설명 |
|----------|------|
| `node scripts/get-profile.js` | 프로필 조회 |
| `node scripts/get-posts.js [--limit N]` | 게시물 목록 조회 |
| `node scripts/get-post.js <media-id>` | 게시물 상세 조회 |
| `node scripts/post-image.js --caption "..." <이미지>` | 이미지 게시 |
| `node scripts/post-video.js --caption "..." <비디오>` | 비디오(Reels) 게시 |
| `node scripts/get-comments.js <media-id>` | 댓글 조회 |
| `node scripts/post-comment.js <media-id> --text "..."` | 댓글 작성 |
| `node scripts/reply-comment.js <comment-id> --text "..."` | 답글 작성 |
| `node scripts/refresh-token.js` | IG 수동 토큰 갱신 |
| `node scripts/refresh-facebook-token.js` | FB 사용자 토큰 수동 갱신 |

### 이미지 게시 예시

```bash
# URL 단일 이미지
node scripts/post-image.js --caption "안녕" https://example.com/photo.jpg

# 로컬 단일 이미지
node scripts/post-image.js --caption "안녕" ./photo.png

# 로컬 캐러셀 (여러 장)
node scripts/post-image.js --caption "안녕" ./a.png ./b.jpg ./c.heic
```

### 비디오 게시 예시

```bash
# URL 단일 비디오 (Reels)
node scripts/post-video.js --caption "안녕" https://example.com/video.mp4

# 로컬 단일 비디오 (커버 이미지 포함)
node scripts/post-video.js --caption "안녕" --cover ./cover.jpg ./clip.mp4

# 로컬 비디오 캐러셀 (여러 개)
node scripts/post-video.js --caption "안녕" ./a.mp4 ./b.mov
```

### 로컬 비디오 게시 시 참고사항

로컬 파일 게시는 cloudflared Quick Tunnel을 사용하여 파일을 임시로 노출하고, Instagram 서버가 이를 다운로드하는 방식이다. 이미지나 작은 비디오에는 문제없이 동작하지만, 대용량 비디오(30MB 이상)의 경우 Quick Tunnel의 불안정성(SLA 없음)과 느린 전송 속도로 인해 Instagram 측 다운로드 타임아웃이 발생할 수 있다. 대용량 비디오를 안정적으로 게시하려면 먼저 공개 URL에 업로드한 뒤 URL을 직접 전달하는 것을 권장한다.

## 보안

- **토큰 저장**: 토큰 갱신 시 `.env` 파일에 평문으로 덮어쓴다. `.env`를 버전 관리에 절대 커밋하지 말 것.
- **로컬 파일 업로드**: 업로드 중에만 cloudflared 터널로 파일이 임시 노출된다. 업로드 완료 즉시 터널이 종료된다. 인터넷에 잠시 노출되어도 괜찮은 파일만 사용할 것.
- **최소 권한**: 전용 Meta 앱을 생성하고 필요한 최소 권한만 부여할 것: `instagram_business_basic`, `instagram_content_publish`, `instagram_manage_comments`, `pages_read_engagement`, `pages_show_list`.

## 요구사항

- Node.js v22+
- `cloudflared` — 로컬 이미지/비디오 게시 시에만 필요
- Instagram Graph API 자격 증명 (장기 액세스 토큰)

### SPEC.md

# Instagram API Agent Skill — SPEC

## Goal

Implement the Instagram Graph API as a **skill that Claude Code / OpenAI Codex agents can invoke directly**. Agents execute individual scripts and interpret JSON results.

## Compatibility

Follows the [Agent Skills](https://agentskills.io) open standard. Both Claude Code and OpenAI Codex support this standard, so a single skill directory works on both platforms.

The project root itself is the skill directory. Symlink this project into `.claude/skills/instagram-api/` or `.agents/skills/instagram-api/` and `SKILL.md` at the root becomes the entrypoint.

| Platform | Installation | Notes |
|----------|-------------|-------|
| Claude Code | `ln -s <project-root> ~/.claude/skills/instagram-api` | Tool access controlled via `allowed-tools` |
| OpenAI Codex | `ln -s <project-root> ~/.agents/skills/instagram-api` | Additional config in `agents/openai.yaml` |

---

## Directory Structure

```
instagram-api/
├── SKILL.md                      # Skill entrypoint (agent instructions)
├── SPEC.md                       # This document
├── agents/
│   └── openai.yaml               # Codex additional config
├── scripts/
│   ├── _common.js                # Shared module
│   ├── refresh-token.js
│   ├── refresh-facebook-token.js
│   ├── get-profile.js
│   ├── get-posts.js
│   ├── get-post.js
│   ├── post-image.js
│   ├── post-video.js
│   ├── get-comments.js
│   ├── post-comment.js
│   └── reply-comment.js
├── .env                          # Instagram credentials
└── package.json
```

---

## Script Conventions

### Common Principles

1. **Every script refreshes the token before execution** (internally calls `refreshIgToken()` via `run()`). Exception: `refresh-token.js` and `refresh-facebook-token.js` call their respective refresh functions directly to avoid double-refresh.
2. **stdout outputs JSON only**. Human-readable logs go to stderr.
3. **Exit codes**: success `0`, failure `1`.
4. **Error format on stdout**:
   ```json
   { "error": "error message" }
   ```
5. Arguments are passed as command-line args. Complex inputs (captions, etc.) use named arguments like `--caption "text"`.
6. Assumes the project root as the working directory.
7. **All scripts support the `--env <path>` option**.
   - When specified: loads credentials from the given `.env` file and writes refreshed tokens to the same file.
   - When omitted: uses the project root `.env` (default).
   - Example: `node scripts/get-profile.js --env /home/user/.instagram-env`

### `scripts/_common.js` Exports

| Function / Constant | Description |
|---------------------|-------------|
| `log(msg)` | Write message to stderr (stdout is reserved for JSON) |
| `getConfig()` | Returns `{ ig, fb }`. `ig`: `{ accessToken, baseUrl }` from `INSTAGRAM_ACCESS_TOKEN` (`baseUrl` = `graph.instagram.com/v24.0`). `fb`: `{ appId, appSecret, accessToken, baseUrl }` from `FACEBOOK_*` env vars (`baseUrl` = `graph.facebook.com/v24.0`) |
| `apiGet(endpoint, params)` | GET request to Instagram Graph API (`ig.baseUrl`). Automatically appends `ig.accessToken` |
| `apiPost(endpoint, body)` | POST request to Instagram Graph API. Automatically appends `ig.accessToken` |
| `fbApiGet(endpoint, params)` | GET request to Facebook Graph API (`fb.baseUrl`). Uses `fb.accessToken`. Throws if `FACEBOOK_USER_ACCESS_TOKEN` is missing |
| `fbApiPost(endpoint, body)` | POST request to Facebook Graph API. Uses `fb.accessToken`. Throws if `FACEBOOK_USER_ACCESS_TOKEN` is missing |
| `refreshIgToken()` | Refresh Instagram long-lived token + save to `.env` file. Skips if token doesn't start with "IG" |
| `refreshFbToken()` | Refresh Facebook user token via `fb_exchange_token` grant + save to `.env` file |
| `getProfile()` | Fetch profile (id, username, name, account_type, media_count) |
| `getMyPosts(limit)` | Fetch post list (id, caption, media_type, timestamp, permalink) |
| `getPost(mediaId)` | Fetch post detail (includes like_count, comments_count) |
| `postImage(url, caption)` | Post URL image (create container → poll → publish). Returns `{ id, permalink }` |
| `postLocalImage(path, caption)` | Post local image (HTTP server + cloudflared tunnel). Returns `{ id, permalink }` |
| `postCarousel(urls, caption)` | Post URL carousel (child containers → carousel container → publish). Returns `{ id, permalink }` |
| `postLocalCarousel(paths, caption)` | Post local carousel. Returns `{ id, permalink }` |
| `validateVideoFile(filePath)` | Validate video file (existence, format, size). Returns `{ absolutePath, mimeType }` |
| `postVideo(url, caption, options?)` | Post URL video as Reels. options: `coverUrl`, `thumbOffset`, `shareToFeed`. Returns `{ id, permalink }` |
| `postLocalVideo(path, caption, options?)` | Post local video as Reels (HTTP server + cloudflared tunnel). Also serves local cover image. Returns `{ id, permalink }` |
| `postVideoCarousel(urls, caption)` | Post URL video carousel. Returns `{ id, permalink }` |
| `postLocalVideoCarousel(paths, caption)` | Post local video carousel. Returns `{ id, permalink }` |
| `VIDEO_CONTAINER_TIMEOUT` | 10 minute timeout for video container processing |
| `getComments(mediaId)` | Fetch comments + replies. For carousel posts, automatically falls back to child media comments if the parent has none |
| `postComment(mediaId, text)` | Create comment (uses Facebook Graph API via `fbApiPost`) |
| `replyToComment(commentId, text)` | Create reply (uses Facebook Graph API via `fbApiPost`) |
| `startTunnel(port)` | Start cloudflared quick tunnel. Returns public URL |
| `stopTunnel()` | Kill tunnel process |
| `run(fn, options?)` | Script entrypoint wrapper: parse args → load env → refresh token(s) → execute fn → JSON output / error handling. `options.refreshIg` (default `true`): call `refreshIgToken()`. `options.refreshFb` (default `false`): call `refreshFbToken()` (fails silently) |
| `parseArgs()` | Command-line args parser. Returns `{ named, positional }` |
| `loadEnv(envPath?)` | Load specified or default `.env`. Also sets the file path for `refreshIgToken()` to write to |

### Script Specifications

#### `scripts/refresh-token.js`

Refreshes the token and returns new expiration info.

```
node scripts/refresh-token.js
```

```json
{ "access_token": "IGQ...", "expires_in": 5184000, "expires_in_days": 60 }
```

#### `scripts/refresh-facebook-token.js`

Refreshes the Facebook user token (used for comment/reply flows) and returns new expiration info.

```
node scripts/refresh-facebook-token.js
```

```json
{ "access_token": "EAA...", "expires_in": 5184000, "expires_in_days": 60 }
```

#### `scripts/get-profile.js`

Fetches the user's profile.

```
node scripts/get-profile.js
```

```json
{
  "id": "12345",
  "username": "myaccount",
  "name": "My Name",
  "account_type": "BUSINESS",
  "media_count": 42,
  "profile_picture_url": "https://..."
}
```

#### `scripts/get-posts.js`

Fetches the user's post list.

```
node scripts/get-posts.js [--limit 10]
```

```json
{
  "data": [
    {
      "id": "17890...",
      "caption": "Post caption",
      "media_type": "IMAGE",
      "media_url": "https://...",
      "timestamp": "2026-02-16T00:00:00+0000",
      "permalink": "https://www.instagram.com/p/..."
    }
  ]
}
```

#### `scripts/get-post.js`

Fetches detail for a specific post.

```
node scripts/get-post.js <media-id>
```

```json
{
  "id": "17890...",
  "caption": "Post caption",
  "media_type": "IMAGE",
  "media_url": "https://...",
  "timestamp": "2026-02-16T00:00:00+0000",
  "permalink": "https://www.instagram.com/p/...",
  "like_count": 10,
  "comments_count": 3
}
```

#### `scripts/post-image.js`

Posts images. Automatically switches to carousel when given 2+ files.
Supports both URLs and local file paths (local files use cloudflared tunnel).

```
# Single image (URL)
node scripts/post-image.js --caption "Caption" https://example.com/photo.jpg

# Single image (local)
node scripts/post-image.js --caption "Caption" ./photos/image.png

# Carousel (multiple local)
node scripts/post-image.js --caption "Caption" ./img1.png ./img2.png ./img3.jpg
```

```json
{ "id": "18158...", "permalink": "https://www.instagram.com/p/...", "type": "IMAGE" }
```

```json
{ "id": "18068...", "permalink": "https://www.instagram.com/p/...", "type": "CAROUSEL" }
```

**Detection logic**:
- Starts with `http://` or `https://` → URL. Otherwise → local file path.
- Image count: 1 → single post, 2+ → carousel.
- Mixing URLs and local files is not supported.

#### `scripts/post-video.js`

Posts videos as Reels. Automatically switches to carousel when given 2+ files.
Supports both URLs and local file paths (local files use cloudflared tunnel).

```
# Single video (URL)
node scripts/post-video.js --caption "Caption" https://example.com/video.mp4

# Single video (local)
node scripts/post-video.js --caption "Caption" ./videos/clip.mp4

# With options (single video only)
node scripts/post-video.js --caption "Caption" --cover https://example.com/cover.jpg --thumb-offset 5000 --share-to-feed true https://example.com/video.mp4

# Carousel (multiple URLs)
node scripts/post-video.js --caption "Caption" https://example.com/a.mp4 https://example.com/b.mp4
```

```json
{ "id": "18158...", "permalink": "https://www.instagram.com/reel/...", "type": "REELS" }
```

```json
{ "id": "18068...", "permalink": "https://www.instagram.com/p/...", "type": "CAROUSEL" }
```

**Detection logic**:
- Starts with `http://` or `https://` → URL. Otherwise → local file path.
- Video count: 1 → Reels post, 2+ → carousel.
- Mixing URLs and local files is not supported.

**Options** (single video only):
- `--cover <url-or-path>`: Cover image URL or local file path.
- `--thumb-offset <ms>`: Thumbnail offset in milliseconds.
- `--share-to-feed <true|false>`: Whether to share the Reel to the main feed.

**Constraints**:
- Supported formats: mp4, mov.
- Maximum file size: 100MB per video.
- Video processing timeout: 10 minutes.

#### `scripts/get-comments.js`

Fetches comments and replies for a specific post. Uses the Facebook Graph API (`graph.facebook.com`) with `FACEBOOK_USER_ACCESS_TOKEN`.

For carousel posts, if the parent media has no comments, the script automatically fetches comments from each child media item as a fallback. In this case, each comment includes an additional `media_id` field indicating which child it belongs to, and a `meta.source: "carousel-children"` field is added.

```
node scripts/get-comments.js <media-id>
```

```json
{
  "data": [
    {
      "id": "17858...",
      "text": "Comment text",
      "username": "commenter",
      "timestamp": "2026-02-16T00:00:00+0000",
      "replies": {
        "data": [
          { "id": "17860...", "text": "Reply", "username": "replier", "timestamp": "..." }
        ]
      }
    }
  ]
}
```

#### `scripts/post-comment.js`

Creates a comment on a post. Uses the Facebook Graph API (`graph.facebook.com`) with `FACEBOOK_USER_ACCESS_TOKEN`.

```
node scripts/post-comment.js <media-id> --text "Comment text"
```

```json
{ "id": "17858..." }
```

#### `scripts/reply-comment.js`

Creates a reply to a comment. Uses the Facebook Graph API (`graph.facebook.com`) with `FACEBOOK_USER_ACCESS_TOKEN`.

```
node scripts/reply-comment.js <comment-id> --text "Reply text"
```

```json
{ "id": "17860..." }
```

---

## Codex Additional Config

### `agents/openai.yaml`

```yaml
interface:
  display_name: "Instagram"
  short_description: "Instagram 계정 관리 (게시, 댓글, 프로필)"
  brand_color: "#E4405F"

policy:
  allow_implicit_invocation: false
```

---

## Environment Requirements

| Item | Required | Description |
|------|----------|-------------|
| Node.js | Yes | v22+ |
| `.env` file | Yes | See environment variables below |
| `dotenv` | Yes | Included in `package.json` |
| `sharp` | Yes | Included in `package.json` (HEIC→JPEG conversion) |
| `cloudflared` | For local file posting | `brew install cloudflared` / `apt-get install cloudflared` |

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `INSTAGRAM_ACCESS_TOKEN` | Yes | Instagram long-lived user access token |
| `FACEBOOK_USER_ACCESS_TOKEN` | Recommended | Facebook user token for comment/reply flows via `graph.facebook.com` |
| `FACEBOOK_APP_ID` | For FB token refresh | Meta App ID for Facebook token exchange |
| `FACEBOOK_APP_SECRET` | For FB token refresh | Meta App Secret for Facebook token exchange |


## [Inlined Source Files]

### .env.example.txt

```text
INSTAGRAM_ACCESS_TOKEN=

# Recommended for comment/reply flows (Facebook Graph API)
FACEBOOK_USER_ACCESS_TOKEN=

# Required for FB token refresh
FACEBOOK_APP_ID=
FACEBOOK_APP_SECRET=
```

### _meta.json

```json
{
  "owner": "uyeong",
  "slug": "instagram-content-studio",
  "displayName": "Instagram Content Studio",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1772000299662,
    "commit": "https://github.com/openclaw/skills/commit/4e20aae026036e00bee8045c877add92fdc97228"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771492826754,
      "commit": "https://github.com/openclaw/skills/commit/fe3a17d68cf96d6670a931bf60a56cc5c00221f5"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Instagram"
  short_description: "Instagram 계정 관리 (게시, 댓글, 프로필)"
  brand_color: "#E4405F"

policy:
  allow_implicit_invocation: false
```

### package.json

```json
{
  "name": "instagram-api",
  "version": "1.0.2",
  "description": "",
  "main": "index.js",
  "scripts": {
    "start": "node index.js",
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "private": true,
  "dependencies": {
    "dotenv": "^17.3.1",
    "sharp": "^0.34.5"
  }
}
```

### scripts/_common.js

```javascript
const fs = require("fs");
const path = require("path");
const http = require("http");
const { spawn } = require("child_process");

// ---------------------------------------------------------------------------
// Logging (stderr only — stdout is reserved for JSON)
// ---------------------------------------------------------------------------
function log(msg) {
  process.stderr.write(msg + "\n");
}

// ---------------------------------------------------------------------------
// Args parsing
// ---------------------------------------------------------------------------
function parseArgs() {
  const args = process.argv.slice(2);
  const named = {};
  const positional = [];

  for (let i = 0; i < args.length; i++) {
    if (args[i].startsWith("--") && i + 1 < args.length) {
      named[args[i].slice(2)] = args[i + 1];
      i++;
    } else {
      positional.push(args[i]);
    }
  }
  return { named, positional };
}

// ---------------------------------------------------------------------------
// Env loading
// ---------------------------------------------------------------------------
let envPath = null;

function loadEnv(customPath) {
  envPath = customPath
    ? path.resolve(customPath)
    : path.join(__dirname, "..", ".env");

  require("dotenv").config({ path: envPath, override: true });
}

// ---------------------------------------------------------------------------
// Config
// ---------------------------------------------------------------------------
function getConfig() {
  return {
    ig: {
      accessToken: process.env.INSTAGRAM_ACCESS_TOKEN,
      baseUrl: "https://graph.instagram.com/v24.0",
    },
    fb: {
      appId: process.env.FACEBOOK_APP_ID,
      appSecret: process.env.FACEBOOK_APP_SECRET,
      accessToken: process.env.FACEBOOK_USER_ACCESS_TOKEN,
      baseUrl: "https://graph.facebook.com/v24.0",
    },
  };
}

// ---------------------------------------------------------------------------
// API
// ---------------------------------------------------------------------------
async function apiGet(endpoint, params = {}) {
  const { ig } = getConfig();
  params.access_token = ig.accessToken;
  const query = new URLSearchParams(params).toString();
  const url = `${ig.baseUrl}${endpoint}?${query}`;

  const res = await fetch(url);
  const data = await res.json();

  if (data.error) {
    throw new Error(`API error: ${data.error.message}`);
  }
  return data;
}

async function apiPost(endpoint, body = {}) {
  const { ig } = getConfig();
  body.access_token = ig.accessToken;

  const res = await fetch(`${ig.baseUrl}${endpoint}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await res.json();

  if (data.error) {
    throw new Error(`API error: ${data.error.message}`);
  }
  return data;
}

async function fbApiGet(endpoint, params = {}) {
  const { fb } = getConfig();
  if (!fb.accessToken) {
    throw new Error("FACEBOOK_USER_ACCESS_TOKEN is required for comment operations");
  }
  params.access_token = fb.accessToken;
  const query = new URLSearchParams(params).toString();
  const url = `${fb.baseUrl}${endpoint}?${query}`;

  const res = await fetch(url);
  const data = await res.json();

  if (data.error) {
    throw new Error(`Facebook API error: ${data.error.message}`);
  }
  return data;
}

async function fbApiPost(endpoint, body = {}) {
  const { fb } = getConfig();
  if (!fb.accessToken) {
    throw new Error("FACEBOOK_USER_ACCESS_TOKEN is required for comment operations");
  }
  body.access_token = fb.accessToken;

  const res = await fetch(`${fb.baseUrl}${endpoint}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await res.json();

  if (data.error) {
    throw new Error(`Facebook API error: ${data.error.message}`);
  }
  return data;
}

// ---------------------------------------------------------------------------
// Token
// ---------------------------------------------------------------------------
async function refreshIgToken() {
  const { ig } = getConfig();

  // Instagram long-lived refresh endpoint only works for IG user tokens (typically IGA...)
  if (!ig.accessToken || !ig.accessToken.startsWith("IG")) {
    log("Skipping IG token refresh (non-IG token detected)");
    return { access_token: ig.accessToken, skipped: true };
  }

  const url = `https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=${ig.accessToken}`;

  const res = await fetch(url);
  const data = await res.json();

  if (data.error) {
    throw new Error(`Token refresh failed: ${data.error.message}`);
  }

  const newToken = data.access_token;
  const expiresInDays = Math.floor(data.expires_in / 86400);

  // Update runtime
  process.env.INSTAGRAM_ACCESS_TOKEN = newToken;

  // Persist to .env file
  let envContent = fs.readFileSync(envPath, "utf-8");
  envContent = envContent.replace(
    /INSTAGRAM_ACCESS_TOKEN=.*/,
    `INSTAGRAM_ACCESS_TOKEN=${newToken}`
  );
  fs.writeFileSync(envPath, envContent);

  log(`IG token refreshed (expires in ${expiresInDays} days)`);
  return { access_token: newToken, expires_in: data.expires_in, expires_in_days: expiresInDays };
}

async function refreshFbToken() {
  const { fb } = getConfig();

  if (!fb.accessToken) {
    throw new Error("FACEBOOK_USER_ACCESS_TOKEN is missing");
  }
  if (!fb.appId || !fb.appSecret) {
    throw new Error("FACEBOOK_APP_ID / FACEBOOK_APP_SECRET are required for FB token refresh");
  }

  const url = `${fb.baseUrl}/oauth/access_token?grant_type=fb_exchange_token&client_id=${encodeURIComponent(fb.appId)}&client_secret=${encodeURIComponent(fb.appSecret)}&fb_exchange_token=${encodeURIComponent(fb.accessToken)}`;

  const res = await fetch(url);
  const data = await res.json();

  if (data.error) {
    throw new Error(`FB token refresh failed: ${data.error.message}`);
  }

  const newToken = data.access_token;
  const expiresInDays = data.expires_in
    ? Math.floor(Number(data.expires_in) / 86400)
    : null;

  process.env.FACEBOOK_USER_ACCESS_TOKEN = newToken;

  let envContent = fs.readFileSync(envPath, "utf-8");
  if (/^FACEBOOK_USER_ACCESS_TOKEN=.*/m.test(envContent)) {
    envContent = envContent.replace(
      /^FACEBOOK_USER_ACCESS_TOKEN=.*/m,
      `FACEBOOK_USER_ACCESS_TOKEN=${newToken}`
    );
  } else {
    envContent = envContent.trimEnd() + `\nFACEBOOK_USER_ACCESS_TOKEN=${newToken}\n`;
  }
  fs.writeFileSync(envPath, envContent);

  if (expiresInDays != null) {
    log(`FB token refreshed (expires in ${expiresInDays} days)`);
  } else {
    log("FB token refreshed");
  }

  return {
    access_token: newToken,
    expires_in: data.expires_in,
    expires_in_days: expiresInDays,
  };
}

// ---------------------------------------------------------------------------
// Profile
// ---------------------------------------------------------------------------
async function getProfile() {
  return apiGet("/me", {
    fields: "id,username,name,account_type,media_count,profile_picture_url",
  });
}

async function getMyPosts(limit = 10) {
  return apiGet("/me/media", {
    fields:
      "id,caption,media_type,media_url,thumbnail_url,timestamp,permalink",
    limit: String(limit),
  });
}

async function getPost(mediaId) {
  return apiGet(`/${mediaId}`, {
    fields:
      "id,caption,media_type,media_url,thumbnail_url,timestamp,permalink,like_count,comments_count",
  });
}

// ---------------------------------------------------------------------------
// Comments
// ---------------------------------------------------------------------------
async function getComments(mediaId) {
  const commentFields = "id,text,username,timestamp,replies{id,text,username,timestamp}";

  // 1) Primary comments on the target media
  const primary = await fbApiGet(`/${mediaId}/comments`, {
    fields: commentFields,
  });

  // 2) For carousel posts, comments can live on child media items.
  //    If primary is empty, collect child comments as a fallback.
  if (Array.isArray(primary?.data) && primary.data.length > 0) {
    return primary;
  }

  let mediaInfo;
  try {
    mediaInfo = await apiGet(`/${mediaId}`, {
      fields: "id,media_type,children{id}",
    });
  } catch {
    return primary;
  }

  if (mediaInfo?.media_type !== "CAROUSEL_ALBUM" || !Array.isArray(mediaInfo?.children?.data)) {
    return primary;
  }

  const childResults = [];

  for (const child of mediaInfo.children.data) {
    if (!child?.id) continue;
    try {
      const childComments = await fbApiGet(`/${child.id}/comments`, {
        fields: commentFields,
      });
      if (Array.isArray(childComments?.data) && childComments.data.length > 0) {
        childResults.push({
          media_id: child.id,
          comments: childComments.data,
        });
      }
    } catch {
      // Ignore child-level fetch failures and continue
    }
  }

  if (childResults.length === 0) return primary;

  return {
    data: childResults.flatMap((entry) =>
      entry.comments.map((comment) => ({ ...comment, media_id: entry.media_id }))
    ),
    meta: {
      source: "carousel-children",
      children_with_comments: childResults.map((c) => c.media_id),
    },
  };
}

async function postComment(mediaId, text) {
  return fbApiPost(`/${mediaId}/comments`, { message: text });
}

async function replyToComment(commentId, text) {
  return fbApiPost(`/${commentId}/replies`, { message: text });
}

// ---------------------------------------------------------------------------
// Tunnel
// ---------------------------------------------------------------------------
let tunnelProcess = null;

function startTunnel(port) {
  return new Promise((resolve, reject) => {
    tunnelProcess = spawn("cloudflared", [
      "tunnel",
      "--url",
      `http://localhost:${port}`,
    ]);

    let resolved = false;
    let tunnelUrl = null;
    let registered = false;

    const timeout = setTimeout(() => {
      if (!resolved) {
        resolved = true;
        reject(new Error("cloudflared tunnel start timeout (30s)"));
      }
    }, 30000);

    function tryResolve() {
      if (tunnelUrl && registered && !resolved) {
        resolved = true;
        clearTimeout(timeout);
        setTimeout(() => resolve(tunnelUrl), 3000);
      }
    }

    function handleData(data) {
      const output = data.toString();
      if (!tunnelUrl) {
        const match = output.match(
          /https:\/\/[a-zA-Z0-9-]+\.trycloudflare\.com/
        );
        if (match) tunnelUrl = match[0];
      }
      if (output.includes("Registered tunnel connection")) {
        registered = true;
      }
      tryResolve();
    }

    tunnelProcess.stdout.on("data", handleData);
    tunnelProcess.stderr.on("data", handleData);

    tunnelProcess.on("error", (err) => {
      if (!resolved) {
        resolved = true;
        clearTimeout(timeout);
        if (err.code === "ENOENT") {
          reject(
            new Error(
              "cloudflared is not installed. Install with: brew install cloudflared"
            )
          );
        } else {
          reject(new Error(`cloudflared failed: ${err.message}`));
        }
      }
    });

    tunnelProcess.on("close", (code) => {
      if (!resolved) {
        resolved = true;
        clearTimeout(timeout);
        reject(new Error(`cloudflared exited with code ${code}`));
      }
    });
  });
}

function stopTunnel() {
  if (tunnelProcess) {
    tunnelProcess.kill();
    tunnelProcess = null;
  }
}

// ---------------------------------------------------------------------------
// Media helpers
// ---------------------------------------------------------------------------
const sharp = require("sharp");

const MIME_TYPES = {
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".png": "image/png",
  ".gif": "image/gif",
  ".webp": "image/webp",
};

const HEIC_EXTENSIONS = new Set([".heic", ".heif"]);

const VIDEO_MIME_TYPES = {
  ".mp4": "video/mp4",
  ".mov": "video/quicktime",
};

const VIDEO_MAX_SIZE = 100 * 1024 * 1024; // 100MB

const VIDEO_CONTAINER_TIMEOUT = 10 * 60 * 1000; // 10 minutes

function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function getMyUserId() {
  const data = await apiGet("/me", { fields: "id" });
  return data.id;
}

async function convertHeicToJpeg(inputPath) {
  const outputPath = inputPath.replace(/\.heic$/i, ".jpg").replace(/\.heif$/i, ".jpg");
  await sharp(inputPath).jpeg({ quality: 90 }).toFile(outputPath);
  log(`Converted HEIC → JPEG: ${path.basename(outputPath)}`);
  return outputPath;
}

async function validateImageFile(filePath) {
  let absolutePath = path.resolve(filePath);
  if (!fs.existsSync(absolutePath)) {
    throw new Error(`File not found: ${absolutePath}`);
  }

  const ext = path.extname(absolutePath).toLowerCase();

  if (HEIC_EXTENSIONS.has(ext)) {
    absolutePath = await convertHeicToJpeg(absolutePath);
    return { absolutePath, mimeType: "image/jpeg", converted: true };
  }

  const mimeType = MIME_TYPES[ext];
  if (!mimeType) {
    throw new Error(
      `Unsupported image format: ${ext} (supported: jpg, png, gif, webp, heic)`
    );
  }
  return { absolutePath, mimeType, converted: false };
}

function validateVideoFile(filePath) {
  const absolutePath = path.resolve(filePath);
  if (!fs.existsSync(absolutePath)) {
    throw new Error(`File not found: ${absolutePath}`);
  }

  const ext = path.extname(absolutePath).toLowerCase();
  const mimeType = VIDEO_MIME_TYPES[ext];
  if (!mimeType) {
    throw new Error(
      `Unsupported video format: ${ext} (supported: mp4, mov)`
    );
  }

  const stat = fs.statSync(absolutePath);
  if (stat.size > VIDEO_MAX_SIZE) {
    throw new Error(
      `Video file too large: ${(stat.size / 1024 / 1024).toFixed(1)}MB (max 100MB)`
    );
  }

  return { absolutePath, mimeType };
}

function createFileServer(fileMap) {
  return http.createServer((req, res) => {
    const fileName = decodeURIComponent(req.url.replace(/^\//, ""));
    const entry = fileMap.get(fileName);
    if (entry) {
      res.writeHead(200, {
        "Content-Type": entry.mimeType,
        "Content-Length": entry.data.length,
      });
      res.end(entry.data);
    } else {
      res.writeHead(404);
      res.end();
    }
  });
}

async function startLocalTunnel(fileMap) {
  const server = createFileServer(fileMap);
  const port = await new Promise((resolve) => {
    server.listen(0, () => resolve(server.address().port));
  });
  log(`Local server started (port: ${port})`);

  log("Starting cloudflared tunnel...");
  const publicUrl = await startTunnel(port);
  log(`Public URL: ${publicUrl}`);

  return { server, publicUrl };
}

async function waitForContainer(containerId, timeoutMs = 5 * 60 * 1000) {
  const deadline = Date.now() + timeoutMs;
  while (true) {
    const status = await apiGet(`/${containerId}`, {
      fields: "status_code",
    });
    if (status.status_code === "FINISHED") return;
    if (status.status_code === "ERROR") {
      throw new Error(`Media container processing failed: ${containerId}`);
    }
    if (Date.now() >= deadline) {
      throw new Error(`Media container processing timed out after ${timeoutMs / 1000}s: ${containerId}`);
    }
    await sleep(3000);
  }
}

// ---------------------------------------------------------------------------
// Media: post
// ---------------------------------------------------------------------------
async function postImage(imageUrl, caption) {
  const userId = await getMyUserId();

  log("Creating container...");
  const container = await apiPost(`/${userId}/media`, {
    image_url: imageUrl,
    caption,
  });
  log(`Container created: ${container.id}`);

  log("Waiting for upload processing...");
  await waitForContainer(container.id);

  log("Publishing...");
  const result = await apiPost(`/${userId}/media_publish`, {
    creation_id: container.id,
  });
  const detail = await apiGet(`/${result.id}`, { fields: "permalink" });
  log(`Published! ID: ${result.id}`);
  return { id: result.id, permalink: detail.permalink };
}

async function postLocalImage(filePath, caption) {
  const { absolutePath, mimeType } = await validateImageFile(filePath);
  const fileName = path.basename(absolutePath);
  const fileMap = new Map([
    [fileName, { data: fs.readFileSync(absolutePath), mimeType }],
  ]);

  let server = null;
  try {
    const tunnel = await startLocalTunnel(fileMap);
    server = tunnel.server;
    return await postImage(`${tunnel.publicUrl}/${encodeURIComponent(fileName)}`, caption);
  } finally {
    stopTunnel();
    if (server) server.close();
    log("Server and tunnel stopped");
  }
}

async function postCarousel(imageUrls, caption) {
  const userId = await getMyUserId();

  const childIds = [];
  for (let i = 0; i < imageUrls.length; i++) {
    log(`Creating container for image ${i + 1}/${imageUrls.length}...`);
    const container = await apiPost(`/${userId}/media`, {
      image_url: imageUrls[i],
      is_carousel_item: true,
    });
    childIds.push(container.id);
    log(`  Container created: ${container.id}`);
  }

  log("Waiting for upload processing...");
  for (const id of childIds) {
    await waitForContainer(id);
  }

  log("Creating carousel container...");
  const carousel = await apiPost(`/${userId}/media`, {
    media_type: "CAROUSEL",
    children: childIds.join(","),
    caption,
  });
  log(`Carousel container: ${carousel.id}`);

  await waitForContainer(carousel.id);

  log("Publishing carousel...");
  const result = await apiPost(`/${userId}/media_publish`, {
    creation_id: carousel.id,
  });
  const detail = await apiGet(`/${result.id}`, { fields: "permalink" });
  log(`Published! ID: ${result.id}`);
  return { id: result.id, permalink: detail.permalink };
}

async function postLocalCarousel(filePaths, caption) {
  const fileMap = new Map();
  const fileNames = [];

  for (const fp of filePaths) {
    const { absolutePath, mimeType } = await validateImageFile(fp);
    const fileName = path.basename(absolutePath);
    fileMap.set(fileName, { data: fs.readFileSync(absolutePath), mimeType });
    fileNames.push(fileName);
  }

  let server = null;
  try {
    const tunnel = await startLocalTunnel(fileMap);
    server = tunnel.server;
    const imageUrls = fileNames.map((f) => `${tunnel.publicUrl}/${encodeURIComponent(f)}`);
    return await postCarousel(imageUrls, caption);
  } finally {
    stopTunnel();
    if (server) server.close();
    log("Server and tunnel stopped");
  }
}

// ---------------------------------------------------------------------------
// Media: post video (Reels)
// ---------------------------------------------------------------------------
async function postVideo(videoUrl, caption, options = {}) {
  const userId = await getMyUserId();

  const body = {
    media_type: "REELS",
    video_url: videoUrl,
    caption,
  };
  if (options.coverUrl) body.cover_url = options.coverUrl;
  if (options.thumbOffset != null) body.thumb_offset = options.thumbOffset;
  if (options.shareToFeed != null) body.share_to_feed = options.shareToFeed;

  log("Creating video container...");
  const container = await apiPost(`/${userId}/media`, body);
  log(`Container created: ${container.id}`);

  log("Waiting for video processing...");
  await waitForContainer(container.id, VIDEO_CONTAINER_TIMEOUT);

  log("Publishing...");
  const result = await apiPost(`/${userId}/media_publish`, {
    creation_id: container.id,
  });
  const detail = await apiGet(`/${result.id}`, { fields: "permalink" });
  log(`Published! ID: ${result.id}`);
  return { id: result.id, permalink: detail.permalink };
}

async function postLocalVideo(filePath, caption, options = {}) {
  const { absolutePath, mimeType } = validateVideoFile(filePath);
  const fileName = path.basename(absolutePath);
  const fileMap = new Map([
    [fileName, { data: fs.readFileSync(absolutePath), mimeType }],
  ]);

  // Serve local cover image if provided
  if (options.coverUrl && !options.coverUrl.startsWith("http")) {
    const cover = await validateImageFile(options.coverUrl);
    const coverName = path.basename(cover.absolutePath);
    fileMap.set(coverName, {
      data: fs.readFileSync(cover.absolutePath),
      mimeType: cover.mimeType,
    });
    options._coverFileName = coverName;
  }

  let server = null;
  try {
    const tunnel = await startLocalTunnel(fileMap);
    server = tunnel.server;
    const tunnelOptions = { ...options };
    if (options._coverFileName) {
      tunnelOptions.coverUrl = `${tunnel.publicUrl}/${encodeURIComponent(options._coverFileName)}`;
      delete tunnelOptions._coverFileName;
    }
    return await postVideo(
      `${tunnel.publicUrl}/${encodeURIComponent(fileName)}`,
      caption,
      tunnelOptions
    );
  } finally {
    stopTunnel();
    if (server) server.close();
    log("Server and tunnel stopped");
  }
}

async function postVideoCarousel(videoUrls, caption) {
  const userId = await getMyUserId();

  const childIds = [];
  for (let i = 0; i < videoUrls.length; i++) {
    log(`Creating container for video ${i + 1}/${videoUrls.length}...`);
    const container = await apiPost(`/${userId}/media`, {
      media_type: "VIDEO",
      video_url: videoUrls[i],
      is_carousel_item: true,
    });
    childIds.push(container.id);
    log(`  Container created: ${container.id}`);
  }

  log("Waiting for video processing...");
  for (const id of childIds) {
    await waitForContainer(id, VIDEO_CONTAINER_TIMEOUT);
  }

  log("Creating carousel container...");
  const carousel = await apiPost(`/${userId}/media`, {
    media_type: "CAROUSEL",
    children: childIds.join(","),
    caption,
  });
  log(`Carousel container: ${carousel.id}`);

  await waitForContainer(carousel.id);

  log("Publishing carousel...");
  const result = await apiPost(`/${userId}/media_publish`, {
    creation_id: carousel.id,
  });
  const detail = await apiGet(`/${result.id}`, { fields: "permalink" });
  log(`Published! ID: ${result.id}`);
  return { id: result.id, permalink: detail.permalink };
}

async function postLocalVideoCarousel(filePaths, caption) {
  const fileMap = new Map();
  const fileNames = [];

  for (const fp of filePaths) {
    const { absolutePath, mimeType } = validateVideoFile(fp);
    const fileName = path.basename(absolutePath);
    fileMap.set(fileName, { data: fs.readFileSync(absolutePath), mimeType });
    fileNames.push(fileName);
  }

  let server = null;
  try {
    const tunnel = await startLocalTunnel(fileMap);
    server = tunnel.server;
    const videoUrls = fileNames.map((f) => `${tunnel.publicUrl}/${encodeURIComponent(f)}`);
    return await postVideoCarousel(videoUrls, caption);
  } finally {
    stopTunnel();
    if (server) server.close();
    log("Server and tunnel stopped");
  }
}

// ---------------------------------------------------------------------------
// run() — script entrypoint wrapper
// ---------------------------------------------------------------------------
async function run(fn, options = {}) {
  try {
    const { named, positional } = parseArgs();
    loadEnv(named.env);

    const refreshIg = options.refreshIg !== false;
    const refreshFb = options.refreshFb === true;

    if (refreshIg) {
      await refreshIgToken();
    }

    if (refreshFb && process.env.FACEBOOK_USER_ACCESS_TOKEN) {
      try {
        await refreshFbToken();
      } catch (err) {
        // Keep running with existing token if refresh endpoint fails temporarily.
        log(`FB token refresh skipped: ${err.message}`);
      }
    }

    const result = await fn({ named, positional });
    process.stdout.write(JSON.stringify(result, null, 2) + "\n");
    process.exit(0);
  } catch (err) {
    process.stdout.write(JSON.stringify({ error: err.message }) + "\n");
    process.exit(1);
  }
}

// ---------------------------------------------------------------------------
// Exports
// ---------------------------------------------------------------------------
module.exports = {
  log,
  parseArgs,
  loadEnv,
  getConfig,
  apiGet,
  apiPost,
  refreshIgToken,
  refreshFbToken,
  getProfile,
  getMyPosts,
  getPost,
  getComments,
  postComment,
  replyToComment,
  startTunnel,
  stopTunnel,
  postImage,
  postLocalImage,
  postCarousel,
  postLocalCarousel,
  validateVideoFile,
  postVideo,
  postLocalVideo,
  postVideoCarousel,
  postLocalVideoCarousel,
  VIDEO_CONTAINER_TIMEOUT,
  run,
};
```

### scripts/get-comments.js

```javascript
const { run, getComments } = require("./_common");

run(({ positional }) => {
  const mediaId = positional[0];
  if (!mediaId) throw new Error("Usage: get-comments.js <media-id>");
  return getComments(mediaId);
}, { refreshIg: true, refreshFb: true });
```

### scripts/get-post.js

```javascript
const { run, getPost } = require("./_common");

run(({ positional }) => {
  const mediaId = positional[0];
  if (!mediaId) throw new Error("Usage: get-post.js <media-id>");
  return getPost(mediaId);
});
```

### scripts/get-posts.js

```javascript
const { run, getMyPosts } = require("./_common");

run(({ named }) => {
  const limit = named.limit ? Number(named.limit) : 10;
  return getMyPosts(limit);
});
```

### scripts/get-profile.js

```javascript
const { run, getProfile } = require("./_common");

run(() => getProfile());
```

### scripts/post-comment.js

```javascript
const { run, postComment } = require("./_common");

run(({ named, positional }) => {
  const mediaId = positional[0];
  const text = named.text;
  if (!mediaId || !text) {
    throw new Error('Usage: post-comment.js <media-id> --text "comment"');
  }
  return postComment(mediaId, text);
}, { refreshIg: true, refreshFb: true });
```

### scripts/post-image.js

```javascript
const {
  run,
  postImage,
  postLocalImage,
  postCarousel,
  postLocalCarousel,
} = require("./_common");

run(async ({ named, positional }) => {
  const caption = named.caption || "";
  const items = positional;

  if (items.length === 0) {
    throw new Error(
      "Usage: post-image.js --caption <caption> <image-url-or-path> [...]"
    );
  }
  if (items.length > 10) {
    throw new Error("Maximum 10 images allowed");
  }

  const isUrl = (s) => s.startsWith("http://") || s.startsWith("https://");
  const allUrls = items.every(isUrl);
  const allLocal = items.every((s) => !isUrl(s));

  if (!allUrls && !allLocal) {
    throw new Error("Cannot mix URLs and local file paths");
  }

  let result;
  if (allUrls) {
    result =
      items.length === 1
        ? await postImage(items[0], caption)
        : await postCarousel(items, caption);
  } else {
    result =
      items.length === 1
        ? await postLocalImage(items[0], caption)
        : await postLocalCarousel(items, caption);
  }

  return {
    id: result.id,
    permalink: result.permalink,
    type: items.length === 1 ? "IMAGE" : "CAROUSEL",
  };
});
```

### scripts/post-video.js

```javascript
const {
  run,
  postVideo,
  postLocalVideo,
  postVideoCarousel,
  postLocalVideoCarousel,
} = require("./_common");

run(async ({ named, positional }) => {
  const caption = named.caption || "";
  const items = positional;

  if (items.length === 0) {
    throw new Error(
      "Usage: post-video.js --caption <caption> [--cover <url-or-path>] [--thumb-offset <ms>] [--share-to-feed <true|false>] <video-url-or-path> [...]"
    );
  }
  if (items.length > 10) {
    throw new Error("Maximum 10 videos allowed");
  }

  const isUrl = (s) => s.startsWith("http://") || s.startsWith("https://");
  const allUrls = items.every(isUrl);
  const allLocal = items.every((s) => !isUrl(s));

  if (!allUrls && !allLocal) {
    throw new Error("Cannot mix URLs and local file paths");
  }

  // Build options for single video (not applicable to carousel)
  const options = {};
  if (named.cover) options.coverUrl = named.cover;
  if (named["thumb-offset"] != null)
    options.thumbOffset = Number(named["thumb-offset"]);
  if (named["share-to-feed"] != null)
    options.shareToFeed = named["share-to-feed"] === "true";

  const hasOptions =
    options.coverUrl != null ||
    options.thumbOffset != null ||
    options.shareToFeed != null;

  if (items.length > 1 && hasOptions) {
    throw new Error(
      "--cover, --thumb-offset, and --share-to-feed are only supported for single video posts, not carousels"
    );
  }

  let result;
  if (allUrls) {
    result =
      items.length === 1
        ? await postVideo(items[0], caption, options)
        : await postVideoCarousel(items, caption);
  } else {
    result =
      items.length === 1
        ? await postLocalVideo(items[0], caption, options)
        : await postLocalVideoCarousel(items, caption);
  }

  return {
    id: result.id,
    permalink: result.permalink,
    type: items.length === 1 ? "REELS" : "CAROUSEL",
  };
});
```

### scripts/refresh-facebook-token.js

```javascript
const { refreshFbToken, loadEnv, parseArgs } = require("./_common");

(async () => {
  try {
    const { named } = parseArgs();
    loadEnv(named.env);
    const result = await refreshFbToken();
    process.stdout.write(JSON.stringify(result, null, 2) + "\n");
    process.exit(0);
  } catch (err) {
    process.stdout.write(JSON.stringify({ error: err.message }) + "\n");
    process.exit(1);
  }
})();
```

### scripts/refresh-token.js

```javascript
const { run, refreshIgToken, loadEnv, parseArgs } = require("./_common");

// refresh-token is special: run() already calls refreshIgToken(),
// so we just return the result from a dedicated call.
// We skip run() to avoid double-refresh and return the token data directly.
(async () => {
  try {
    const { named } = parseArgs();
    loadEnv(named.env);
    const result = await refreshIgToken();
    process.stdout.write(JSON.stringify(result, null, 2) + "\n");
    process.exit(0);
  } catch (err) {
    process.stdout.write(JSON.stringify({ error: err.message }) + "\n");
    process.exit(1);
  }
})();
```

### scripts/reply-comment.js

```javascript
const { run, replyToComment } = require("./_common");

run(({ named, positional }) => {
  const commentId = positional[0];
  const text = named.text;
  if (!commentId || !text) {
    throw new Error('Usage: reply-comment.js <comment-id> --text "reply"');
  }
  return replyToComment(commentId, text);
}, { refreshIg: true, refreshFb: true });
```

