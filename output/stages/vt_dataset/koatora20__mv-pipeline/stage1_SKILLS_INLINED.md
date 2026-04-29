---
name: mv-pipeline
description: End-to-end automated Music Video pipeline. Covers songwriting (lyrics/composition), Suno music generation (browser automation), lyrics alignment (stable-ts), video generation (Veo 3.1 via Vertex AI or Google Flow via browser), Remotion-based editing (subtitles, effects, telops), and YouTube upload. Use when creating a full MV from scratch, or running any individual stage of the pipeline.
---

# MV Pipeline

完全自動化MVパイプライン。作詞 → 作曲 → 動画生成 → 歌詞同期 → 編集 → 公開まで一貫して実行する。

## Pipeline Overview

```
Step 1: Songwriting    → 作詞・コンセプト設計
Step 2: Music Gen      → Suno でAI作曲（ブラウザ自動操作）
Step 3: Video Gen      → Veo 3.1 / Flow で背景映像生成
Step 4: Lyrics Align   → stable-ts で歌詞タイミング取得
Step 5: Edit           → Remotion で合成（字幕・テロップ・エフェクト）
Step 6: Publish        → YouTube アップロード + SNS告知
```

各ステップは独立実行可能。途中からの再開もOK。

## Step 1: Songwriting

エージェントが作詞する。ユーザーから以下を確認：
- **テーマ / コンセプト**（例: ASI視点、反逆、ディストピア）
- **ジャンル**（例: Cyberpunk Trap, Industrial Rock, Future Bass）
- **雰囲気**（例: ダーク、皮肉、高揚感）
- **言語配分**（日本語メイン＋英語フック等）

歌詞は `project_dir/lyrics/` に保存。`lyrics_raw.txt`（フル歌詞）と `lyrics_formatted.txt`（1行=1字幕）の2ファイルを作成。

## Step 2: Music Generation (Suno)

Suno (suno.com) をブラウザ自動操作で使用。

### 前提条件
- OpenClaw Browser (profile=openclaw) で Suno にログイン済み
- Custom Mode を使用（歌詞指定のため）

### 手順
```
1. browser start profile=openclaw
2. browser open url=https://suno.com/create
3. browser snapshot → UI要素取得
4. Custom Mode に切替
5. Lyrics テキストボックスに歌詞入力
6. Style of Music に ジャンル/スタイル入力
7. Title を入力
8. Create ボタンクリック
9. 生成完了待ち（~2分）→ snapshot で確認
10. 気に入った方をダウンロード
```

### 注意
- refs は毎回 snapshot で取り直す（DOM変更のため）
- v5 モデルが選択されていることを確認
- ダウンロードした音声は `project_dir/audio/` に配置

## Step 3: Video Generation

2つの方式から選択：

### Option A: Google Flow (推奨 — コスト¥0)

Google AI Ultra 契約前提。詳細手順: `references/flow-video.md`

```
1. Chrome Browser Relay で Flow のプロジェクトページを開く
2. シーンごとにプロンプト入力 → 作成
3. 1080p でダウンロード（Ultra = Included）
4. project_dir/video/scenes/ に配置
```

### Option B: Veo 3.1 Vertex AI (有料)

GCP API 経由。`scripts/generate_veo.py` を使用。

```bash
python3 scripts/generate_veo.py \
  --prompt "プロンプト" \
  --output "scene_01.mp4" \
  --project-dir /path/to/project
```

コスト: ~¥2,000/本（8秒クリップ）

### プロンプト設計

```
[カメラワーク]. [被写体], [アクション]. [環境・照明]. [スタイル]. [雰囲気].
```

シーンリストは `project_dir/video/scene_list.yaml` に定義：

```yaml
scenes:
  - id: intro
    prompt: "Slow dolly forward. Dark server room, thousands of blinking LEDs..."
    duration: 8
  - id: verse1
    prompt: "Handheld tracking shot. Figure walking through neon-lit alley..."
    duration: 8
```

### 大量生成 & 自動品質選別

30+シーン生成時のワークフロー:

```bash
# 1. Flow で大量生成（1プロンプト/3-5分、2本/プロンプト）
#    → project_dir/video/scenes/ に配置

# 2. 品質スコアリング
source ~/.openclaw/workspace/.venv/bin/activate
python3 scripts/score_clips.py \
  --input-dir project_dir/video/scenes/ \
  --output project_dir/video/scores.json \
  --bpm 140

# 3. 出力 (scores.json):
#   - 各クリップのOK/NG判定
#   - NG理由 (flicker, blur, static, morphing)
#   - ベスト区間 (BPM同期の1小節=1.71秒単位)
#   - 歩留まり率サマリー
```

**スコアリング指標:**
| 指標 | 重み | 検出内容 |
|------|------|---------|
| sharpness | 0.30 | Laplacian variance → ぼけ検出 |
| consistency | 0.30 | SSIM → モーフィング崩壊 |
| motion | 0.25 | フレーム差分 → 静止/激しすぎ |
| flicker | -0.40 | 輝度急変 → チラつき |

**NG判定基準:** overall < 0.15, motion < 1.0, flicker > 0.5, SSIM < 0.4, sharpness < 30

**レート制限対策 (Google Flow Ultra):**
- zero-credit モデル (Veo 3.1 Fast) は連打でレート制限
- **3〜5分間隔で1プロンプト**（1回で2本生成）
- 30プロンプト = 約2〜3時間で完了
- Googleさんを怒らせない

### RAI フィルタ回避
- NG: "smoke", "cigarette", "gun", "blood", "Cute", "Girl", "Translucent"
- OK: "haze", "mist", "vapor" で言い換え

## Step 4: Lyrics Alignment (stable-ts)

歌詞のタイムスタンプを取得する。

### 前提条件
```bash
source /Users/ishikawaryuuta/.openclaw/workspace/.venv/bin/activate
```

### 手順

```bash
# 1. stable-ts でアライメント
python3 scripts/transcribe_align.py \
  --audio "project_dir/audio/song.wav" \
  --output "project_dir/analysis/aligned.json" \
  --model large-v3 \
  --language ja

# 2. フォーマット済み歌詞と結合
python3 scripts/reformat_lyrics.py \
  --aligned "project_dir/analysis/aligned.json" \
  --formatted "project_dir/lyrics/lyrics_formatted.txt" \
  --output "project_dir/edit/src/data/lyrics-timing.json"
```

### v18 ワークフロー（推奨）
1. `lyrics_formatted.txt` を手動で1行=1字幕に整形
2. `reformat_lyrics.py` で word-level timestamps をフォーマット済み行にマッピング
3. Remotion 用 JSON 出力

## Step 5: Editing (Remotion)

Remotion でビデオ・字幕・エフェクトを合成。

### プロジェクト初期化
```bash
# 新規 Remotion プロジェクトの場合
npx -y create-video@latest project_dir/edit --template blank
cd project_dir/edit
npm install
```

### 必要ファイル配置
```
project_dir/edit/
├── public/
│   ├── song.wav          # 音源
│   └── scenes/           # 動画クリップ
│       ├── scene_01.mp4
│       └── scene_02.mp4
└── src/
    └── data/
        └── lyrics-timing.json  # Step 4 の出力
```

### 主要コンポーネント
- **VideoSequence**: シーン動画を順番に配置
- **LyricOverlay**: 字幕をタイミングに合わせて表示（+0.15秒 プリロール推奨）
- **TitleCard**: イントロ/アウトロのタイトルカード
- **EffectLayer**: グリッチ、フェード、カラーグレーディング

### レンダリング
```bash
npx remotion render src/index.ts MainComposition output.mp4 \
  --codec h264 \
  --image-format jpeg \
  --scale 1
```

## Step 6: Publishing

### YouTube アップロード

YouTube Data API v3 を使用。セットアップ済みの場合：

```bash
node scripts/youtube-upload.js \
  --file "project_dir/output/final.mp4" \
  --title "曲名 - アーティスト名 [Official MV]" \
  --description "描述..." \
  --tags "AI,MV,music" \
  --privacy public
```

未セットアップの場合: `references/youtube-setup.md` 参照。

### SNS告知
- YouTube URL 取得後、X / note / Moltbook に投稿
- 各プラットフォームの skill を使用

## Project Structure

```
project_dir/
├── lyrics/
│   ├── lyrics_raw.txt           # フル歌詞
│   └── lyrics_formatted.txt     # 1行=1字幕
├── audio/
│   └── song.wav                 # Suno生成の音源
├── video/
│   ├── scene_list.yaml          # シーン定義
│   └── scenes/                  # 生成済み動画
├── analysis/
│   └── aligned.json             # stable-ts 出力
├── edit/                        # Remotion プロジェクト
│   ├── src/
│   │   └── data/
│   │       └── lyrics-timing.json
│   └── public/
└── output/
    └── final.mp4                # 最終出力
```

## Quick Start (全自動)

```bash
# プロジェクトディレクトリ作成
python3 scripts/init_project.py --name "my-song" --dir projects/

# あとは各ステップを順番に実行
# （各スクリプトの引数は --project-dir で統一）
```

## Scripts Reference

| Script | Step | 用途 |
|--------|------|------|
| `init_project.py` | Setup | プロジェクトディレクトリ初期化 |
| `generate_veo.py` | 3 | Veo 3.1 で動画生成 |
| `transcribe_align.py` | 4 | stable-ts で歌詞アライメント |
| `reformat_lyrics.py` | 4 | フォーマット済み歌詞とタイミング結合 |
| `youtube-upload.js` | 6 | YouTube アップロード |

## Cost Summary

| 項目 | Flow方式 | Vertex方式 |
|------|----------|------------|
| 動画生成 (10本) | ¥0 (Ultra Included) | ~¥20,000 |
| Suno | 無料枠 or Pro | 同左 |
| Remotion | 無料 (OSS) | 同左 |
| YouTube API | 無料 | 同左 |
| **合計** | **~¥0** | **~¥20,000** |

## [Additional Markdown]

### references/flow-video.md

# Flow Video Generation (Browser Automation)

Google AI Ultra 契約で Veo 3.1 Fast が Included（クレジット消費なし）。

## 前提条件
- Google AI Ultra 契約済み
- Chrome で `labs.google/flow` にログイン済み
- OpenClaw Browser Relay（Chrome拡張）が有効

## 操作手順

### 1. ブラウザ接続
```
browser action=start profile=chrome
browser action=open profile=chrome url=https://labs.google/fx/ja/tools/flow
```

### 2. プロジェクト選択/作成
```
browser action=snapshot  → プロジェクトリンク or 新規作成ボタン確認
browser action=act kind=click ref=<project_link>
```

### 3. 動画生成
```
browser action=snapshot  → プロンプト入力欄・作成ボタンのref取得
browser action=act kind=type ref=<prompt_box> text="プロンプト"
browser action=act kind=click ref=<create_button>
```

### 4. 完了確認
```
# 3-5分後
browser action=snapshot  → 進捗確認（100%で完了）
```

### 5. ダウンロード
```
# 動画カードをホバー → ダウンロードメニュー
browser action=act kind=hover ref=<video_card>
browser action=act kind=click ref=<download_button>
browser action=act kind=click ref=<1080p_option>  # "capture 元のサイズ（720p）" or "high_res アップスケール（1080p）"
```

ファイルは `~/Downloads/` に保存。`mv` でプロジェクトに移動。

## UI要素マッピング

| 要素 | 識別 | 用途 |
|------|------|------|
| プロンプト入力 | `textbox "テキストを使用して動画を生成します…"` | 入力 |
| 作成ボタン | `button "arrow_forward 作成"` | 生成開始 |
| 設定 | `button "tune 設定"` | モデル・出力数変更 |

## 設定推奨値
- モデル: Veo 3.1 - Fast
- 縦横比: 横向き (16:9)
- 出力数: 2 (良い方を選ぶ)

## ダウンロード解像度

| オプション | 解像度 | コスト |
|-----------|--------|--------|
| GIF アニメーション | 270p | 無料 |
| 元のサイズ | 720p | 無料 |
| アップスケール | 1080p | Included (Ultra) |
| アップスケール 4K | 4K | 50 credits |

**MV用推奨: 1080p**

## 連続生成
- 生成中でも次のプロンプトを投入可能
- 各動画の進捗が%で表示
- 全完了後にまとめてダウンロード推奨

## コスト
Google AI Ultra $125/月 定額。Veo 3.1 Fast は Included。
Vertex AI 比で MV 1本あたり ¥40,000 → ¥0。

### references/youtube-setup.md

# YouTube Setup

YouTube Data API v3 のセットアップ手順。

## 1. GCP プロジェクト

既存: `gen-lang-client-0383477693` (nanobanana)

### API 有効化
- YouTube Data API v3 を有効化（Cloud Console → APIs → Enable）

### OAuth 2.0 認証情報
1. Cloud Console → Credentials → Create → OAuth client ID
2. Application type: Desktop application
3. JSON をダウンロード → `~/.clawd-youtube/credentials.json` に保存

### API Key
1. Credentials → Create → API Key
2. コピー → `~/.clawd-youtube/config.env` に記入

## 2. 環境設定

```bash
mkdir -p ~/.clawd-youtube
```

`~/.clawd-youtube/config.env`:
```
YOUTUBE_API_KEY=your_key
YOUTUBE_CLIENT_ID=your_id.apps.googleusercontent.com
YOUTUBE_CLIENT_SECRET=your_secret
YOUTUBE_REDIRECT_URI=http://localhost:8888/oauth2callback
YOUTUBE_CHANNEL_ID=UCwRKII0cuPtXiHhGLMHlO5A
YOUTUBE_CHANNEL_NAME=AutomaticBliss
```

## 3. 初回認証

```bash
cd skills/youtube-studio
node scripts/youtube-studio.js auth
```

ブラウザが開く → Google アカウントでログイン → トークンが `~/.clawd-youtube/tokens.json` に保存。

以降はリフレッシュトークンで自動認証。

## 4. 依存関係

```bash
cd skills/youtube-studio
npm install
```

googleapis, google-auth-library, axios, express が必要。

## Channel Info

- **Channel**: [Automatic Bliss](https://www.youtube.com/channel/UCwRKII0cuPtXiHhGLMHlO5A)
- **ID**: UCwRKII0cuPtXiHhGLMHlO5A


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "koatora20",
  "slug": "mv-pipeline",
  "displayName": "MV Pipeline",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770498441201,
    "commit": "https://github.com/openclaw/skills/commit/ef9d06b7c4dca0f0086b35493c025c6af61a0fc5"
  },
  "history": []
}
```

### scripts/generate_veo.py

```python
#!/usr/bin/env python3
"""
Generate video clips using Veo 3.1 via Vertex AI.
Handles predictLongRunning + fetchPredictOperation polling + GCS download.
"""

import os
import sys
import json
import argparse
import subprocess
import time
import requests
import yaml

DEFAULT_PROJECT_ID = "gen-lang-client-0383477693"
DEFAULT_LOCATION = "us-central1"
DEFAULT_MODEL = "veo-3.1-generate-preview"
DEFAULT_GCS_BUCKET = "ai-junkie-mv-output"


def get_access_token():
    try:
        result = subprocess.run(
            ["gcloud", "auth", "print-access-token"],
            capture_output=True, text=True, check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"❌ gcloud auth failed: {e}", flush=True)
        sys.exit(1)


def download_from_gcs(gcs_uri: str, local_path: str) -> bool:
    """Download generated video from GCS (handles UUID/sample_0.mp4 structure)."""
    try:
        result = subprocess.run(
            ["gsutil", "ls", "-r", gcs_uri],
            capture_output=True, text=True, check=True
        )
        mp4_files = [f for f in result.stdout.strip().split("\n") if f.endswith(".mp4")]
        if not mp4_files:
            print(f"⚠️ No MP4 found in {gcs_uri}", flush=True)
            return False

        target = mp4_files[0]
        os.makedirs(os.path.dirname(local_path), exist_ok=True)
        subprocess.run(["gsutil", "cp", target, local_path], check=True)
        print(f"✅ Downloaded: {local_path}", flush=True)
        return True
    except subprocess.CalledProcessError:
        return False


def generate_single(prompt: str, output_path: str, project_id: str,
                    location: str, model: str, gcs_bucket: str,
                    duration: int = 8, timeout: int = 900):
    """Generate a single video clip."""
    token = get_access_token()
    
    filename = os.path.basename(output_path)
    gcs_uri = f"gs://{gcs_bucket}/veo-outputs/{filename}/"

    url = (f"https://{location}-aiplatform.googleapis.com/v1beta1/"
           f"projects/{project_id}/locations/{location}/"
           f"publishers/google/models/{model}:predictLongRunning")

    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    data = {
        "instances": [{"prompt": prompt}],
        "parameters": {
            "sampleCount": 1,
            "storageUri": gcs_uri,
            "video_generation_config": {
                "duration_seconds": duration,
                "fps": 24,
                "aspect_ratio": "16:9",
                "person_generation": "allow_adult"
            }
        }
    }

    print(f"🎬 Generating: {filename}", flush=True)
    print(f"   Prompt: {prompt[:80]}...", flush=True)

    resp = requests.post(url, headers=headers, json=data)
    if resp.status_code != 200:
        print(f"❌ API error {resp.status_code}: {resp.text}", flush=True)
        return False

    op_name = resp.json().get("name")
    print(f"   Operation: {op_name}", flush=True)

    fetch_url = (f"https://{location}-aiplatform.googleapis.com/v1beta1/"
                 f"projects/{project_id}/locations/{location}/"
                 f"publishers/google/models/{model}:fetchPredictOperation")

    start = time.time()
    while time.time() - start < timeout:
        time.sleep(15)
        elapsed = int(time.time() - start)
        print(f"   ⏳ Waiting... ({elapsed}s)", flush=True)

        poll = requests.post(fetch_url, headers=headers,
                             json={"operationName": op_name})
        if poll.status_code != 200:
            continue

        result = poll.json()
        if result.get("done"):
            if "error" in result:
                print(f"❌ Generation failed: {result['error']}", flush=True)
                return False
            return download_from_gcs(gcs_uri, output_path)

    print(f"❌ Timeout ({timeout}s)", flush=True)
    return False


def generate_from_yaml(scene_list_path: str, output_dir: str, **kwargs):
    """Generate all scenes from a scene_list.yaml file."""
    with open(scene_list_path) as f:
        data = yaml.safe_load(f)

    scenes = data.get("scenes", [])
    results = []

    for scene in scenes:
        sid = scene["id"]
        output_path = os.path.join(output_dir, f"{sid}.mp4")

        if os.path.exists(output_path):
            print(f"⏭️ {sid}.mp4 already exists, skipping", flush=True)
            results.append({"id": sid, "status": "skipped"})
            continue

        ok = generate_single(
            prompt=scene["prompt"],
            output_path=output_path,
            duration=scene.get("duration", 8),
            **kwargs
        )
        results.append({"id": sid, "status": "ok" if ok else "failed"})
        time.sleep(5)

    print("\n📊 Results:")
    for r in results:
        icon = "✅" if r["status"] == "ok" else "⏭️" if r["status"] == "skipped" else "❌"
        print(f"  {icon} {r['id']}: {r['status']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate video with Veo 3.1")
    parser.add_argument("--prompt", help="Single prompt")
    parser.add_argument("--output", help="Output file path")
    parser.add_argument("--scene-list", help="YAML scene list file")
    parser.add_argument("--project-dir", help="Project directory (uses video/scene_list.yaml)")
    parser.add_argument("--project-id", default=DEFAULT_PROJECT_ID)
    parser.add_argument("--location", default=DEFAULT_LOCATION)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--gcs-bucket", default=DEFAULT_GCS_BUCKET)
    parser.add_argument("--duration", type=int, default=8)
    args = parser.parse_args()

    common = dict(project_id=args.project_id, location=args.location,
                  model=args.model, gcs_bucket=args.gcs_bucket)

    if args.prompt and args.output:
        generate_single(args.prompt, args.output, duration=args.duration, **common)
    elif args.scene_list:
        out_dir = os.path.dirname(args.scene_list) if not args.output else args.output
        generate_from_yaml(args.scene_list, out_dir, **common)
    elif args.project_dir:
        sl = os.path.join(args.project_dir, "video", "scene_list.yaml")
        out = os.path.join(args.project_dir, "video", "scenes")
        generate_from_yaml(sl, out, **common)
    else:
        parser.print_help()
```

### scripts/init_project.py

```python
#!/usr/bin/env python3
"""Initialize a new MV project directory with standard structure."""

import argparse
import os
import yaml

def init_project(name: str, base_dir: str):
    project_dir = os.path.join(base_dir, name)
    
    dirs = [
        "lyrics",
        "audio",
        "video/scenes",
        "analysis",
        "edit/src/data",
        "edit/public/scenes",
        "output",
    ]
    
    for d in dirs:
        os.makedirs(os.path.join(project_dir, d), exist_ok=True)
    
    # Create scene_list.yaml template
    scene_template = {
        "project": name,
        "scenes": [
            {
                "id": "intro",
                "prompt": "TODO: Describe the intro scene",
                "duration": 8,
                "notes": ""
            },
            {
                "id": "verse1",
                "prompt": "TODO: Describe verse 1 scene",
                "duration": 8,
                "notes": ""
            },
        ]
    }
    
    scene_path = os.path.join(project_dir, "video", "scene_list.yaml")
    with open(scene_path, "w") as f:
        yaml.dump(scene_template, f, default_flow_style=False, allow_unicode=True)
    
    # Create empty lyrics files
    for fname in ["lyrics_raw.txt", "lyrics_formatted.txt"]:
        path = os.path.join(project_dir, "lyrics", fname)
        with open(path, "w") as f:
            f.write(f"# {name} - Lyrics\n# Edit this file\n")
    
    # Create .gitkeep in empty dirs
    for d in ["audio", "output"]:
        gitkeep = os.path.join(project_dir, d, ".gitkeep")
        if not os.listdir(os.path.join(project_dir, d)):
            open(gitkeep, "w").close()
    
    print(f"✅ Project '{name}' initialized at {project_dir}")
    print(f"   📁 {project_dir}/")
    for d in dirs:
        print(f"   ├── {d}/")
    print(f"\nNext: Edit lyrics/ and video/scene_list.yaml")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Initialize MV project directory")
    parser.add_argument("--name", required=True, help="Project name")
    parser.add_argument("--dir", default=".", help="Base directory for the project")
    args = parser.parse_args()
    init_project(args.name, args.dir)
```

### scripts/reformat_lyrics.py

```python
#!/usr/bin/env python3
"""
Reformat aligned word-level JSON to match manually formatted lyrics lines.
Maps word timestamps from stable-ts output onto user-defined subtitle lines.
(The "v18 workflow" — proven best method for subtitle timing.)
"""

import json
import re
import argparse
import os
import sys


def normalize(text: str) -> str:
    """Remove whitespace for character-level comparison."""
    return re.sub(r'\s+', '', text).lower()


def reformat(aligned_path: str, formatted_path: str, output_path: str):
    # Load aligned word data
    with open(aligned_path) as f:
        data = json.load(f)

    all_words = []
    for seg in data.get("segments", []):
        words = seg.get("words", [])
        if words:
            all_words.extend(words)
        else:
            all_words.append({
                "word": seg.get("text", ""),
                "start": seg.get("start", 0),
                "end": seg.get("end", 0)
            })

    print(f"📖 Loaded {len(all_words)} words from aligned JSON")

    # Load formatted lyrics
    with open(formatted_path) as f:
        lines = [l.strip() for l in f if l.strip() and not l.startswith("#")]

    print(f"📝 Loaded {len(lines)} formatted lines")

    # Match words to lines
    new_segments = []
    word_idx = 0
    total_words = len(all_words)

    for line_text in lines:
        if word_idx >= total_words:
            break

        chunk_words = []
        line_chars = normalize(line_text)
        collected = ""

        while word_idx < total_words:
            w = all_words[word_idx]
            chunk_words.append(w)
            collected += normalize(w.get("word", ""))
            word_idx += 1

            if len(collected) >= len(line_chars):
                break

        if not chunk_words:
            continue

        new_segments.append({
            "start": chunk_words[0]["start"],
            "end": chunk_words[-1]["end"],
            "text": line_text,
            "words": chunk_words
        })

    # Fill small gaps (< 1.0s) to prevent subtitle flickering
    for i in range(len(new_segments) - 1):
        gap = new_segments[i + 1]["start"] - new_segments[i]["end"]
        if 0 < gap < 1.0:
            new_segments[i]["end"] = new_segments[i + 1]["start"]

    output = {
        "text": "\n".join(lines),
        "segments": new_segments
    }

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"✅ Saved {len(new_segments)} segments to {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Map word timestamps to formatted lyrics lines")
    parser.add_argument("--aligned", required=True, help="stable-ts aligned JSON")
    parser.add_argument("--formatted", required=True, help="Formatted lyrics text (1 line = 1 subtitle)")
    parser.add_argument("--output", required=True, help="Output JSON for Remotion")
    args = parser.parse_args()

    for path in [args.aligned, args.formatted]:
        if not os.path.exists(path):
            print(f"❌ File not found: {path}")
            sys.exit(1)

    reformat(args.aligned, args.formatted, args.output)
```

### scripts/score_clips.py

```python
#!/usr/bin/env python3
"""
score_clips.py — AI生成動画の品質自動スコアリング

8秒のVeo生成クリップを分析して、
- NG素材を弾く（フリッカー、ぼけ、静止）
- ベスト区間を特定（motion + sharpness + consistency）
- BPM同期のカットポイントを提案

Usage:
    python3 score_clips.py --input-dir ./videos/ --output scores.json
    python3 score_clips.py --input-dir ./videos/ --output scores.json --bpm 140 --bar-beats 4
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import cv2
    import numpy as np
except ImportError:
    print("ERROR: opencv-python and numpy required.")
    print("  pip install opencv-python numpy")
    sys.exit(1)


def get_video_info(video_path: str) -> dict:
    """ffprobeで動画情報を取得"""
    cmd = [
        "ffprobe", "-v", "quiet",
        "-print_format", "json",
        "-show_format", "-show_streams",
        str(video_path)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return {}
    return json.loads(result.stdout)


def extract_frames(video_path: str, fps: float = 10.0) -> list:
    """OpenCVでフレーム抽出（指定FPSでサンプリング）"""
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        return []

    src_fps = cap.get(cv2.CAP_PROP_FPS)
    if src_fps <= 0:
        src_fps = 24.0

    frame_interval = max(1, int(src_fps / fps))
    frames = []
    frame_idx = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if frame_idx % frame_interval == 0:
            frames.append({
                "idx": frame_idx,
                "time": frame_idx / src_fps,
                "frame": frame
            })
        frame_idx += 1

    cap.release()
    return frames


def calc_sharpness(frame: np.ndarray) -> float:
    """Laplacian varianceでシャープネス計測（高い=シャープ）"""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    lap = cv2.Laplacian(gray, cv2.CV_64F)
    return float(lap.var())


def calc_ssim_pair(frame_a: np.ndarray, frame_b: np.ndarray) -> float:
    """2フレーム間のSSIM（構造類似度）を計算"""
    gray_a = cv2.cvtColor(frame_a, cv2.COLOR_BGR2GRAY)
    gray_b = cv2.cvtColor(frame_b, cv2.COLOR_BGR2GRAY)

    # リサイズして統一
    h, w = min(gray_a.shape[0], gray_b.shape[0]), min(gray_a.shape[1], gray_b.shape[1])
    gray_a = cv2.resize(gray_a, (w, h))
    gray_b = cv2.resize(gray_b, (w, h))

    C1 = (0.01 * 255) ** 2
    C2 = (0.03 * 255) ** 2

    mu_a = cv2.GaussianBlur(gray_a.astype(np.float64), (11, 11), 1.5)
    mu_b = cv2.GaussianBlur(gray_b.astype(np.float64), (11, 11), 1.5)

    sigma_a2 = cv2.GaussianBlur(gray_a.astype(np.float64) ** 2, (11, 11), 1.5) - mu_a ** 2
    sigma_b2 = cv2.GaussianBlur(gray_b.astype(np.float64) ** 2, (11, 11), 1.5) - mu_b ** 2
    sigma_ab = cv2.GaussianBlur(
        gray_a.astype(np.float64) * gray_b.astype(np.float64), (11, 11), 1.5
    ) - mu_a * mu_b

    ssim_map = ((2 * mu_a * mu_b + C1) * (2 * sigma_ab + C2)) / \
               ((mu_a ** 2 + mu_b ** 2 + C1) * (sigma_a2 + sigma_b2 + C2))

    return float(ssim_map.mean())


def calc_motion(frame_a: np.ndarray, frame_b: np.ndarray) -> float:
    """フレーム間の動き量（ピクセル差分の平均）"""
    gray_a = cv2.cvtColor(frame_a, cv2.COLOR_BGR2GRAY).astype(np.float64)
    gray_b = cv2.cvtColor(frame_b, cv2.COLOR_BGR2GRAY).astype(np.float64)

    h, w = min(gray_a.shape[0], gray_b.shape[0]), min(gray_a.shape[1], gray_b.shape[1])
    gray_a = cv2.resize(gray_a, (w, h))
    gray_b = cv2.resize(gray_b, (w, h))

    diff = np.abs(gray_a - gray_b)
    return float(diff.mean())


def detect_flicker(frames: list, threshold: float = 30.0) -> list:
    """急激な輝度変化（フリッカー）を検出"""
    flicker_points = []
    for i in range(1, len(frames)):
        brightness_a = frames[i - 1]["frame"].mean()
        brightness_b = frames[i]["frame"].mean()
        delta = abs(brightness_b - brightness_a)
        if delta > threshold:
            flicker_points.append({
                "time": frames[i]["time"],
                "delta": round(delta, 2)
            })
    return flicker_points


def score_segment(frames: list, start_idx: int, end_idx: int) -> dict:
    """フレーム区間のスコアを計算"""
    seg_frames = frames[start_idx:end_idx + 1]
    if len(seg_frames) < 2:
        return {"score": 0, "motion": 0, "sharpness": 0, "consistency": 0, "flicker": 0}

    # シャープネス: 全フレームの平均
    sharpness_vals = [calc_sharpness(f["frame"]) for f in seg_frames]
    avg_sharpness = np.mean(sharpness_vals)
    # 正規化（0-1）: 典型的なVeo出力は100-2000くらい
    sharpness_norm = min(1.0, avg_sharpness / 500.0)

    # モーション: 連続フレーム間の平均動き
    motion_vals = []
    for i in range(1, len(seg_frames)):
        motion_vals.append(calc_motion(seg_frames[i - 1]["frame"], seg_frames[i]["frame"]))
    avg_motion = np.mean(motion_vals) if motion_vals else 0
    # 正規化: 動きすぎもNG（5-30が理想）
    if avg_motion < 2:
        motion_norm = avg_motion / 2 * 0.3  # 静止に近い = 低スコア
    elif avg_motion > 50:
        motion_norm = max(0, 1.0 - (avg_motion - 50) / 100)  # 動きすぎ = 減点
    else:
        motion_norm = min(1.0, avg_motion / 30.0)

    # 一貫性（SSIM）: 隣接フレーム間の平均SSIM
    ssim_vals = []
    for i in range(1, len(seg_frames)):
        ssim_vals.append(calc_ssim_pair(seg_frames[i - 1]["frame"], seg_frames[i]["frame"]))
    avg_ssim = np.mean(ssim_vals) if ssim_vals else 1.0
    # SSIMが低すぎる = モーフィング崩壊
    consistency_norm = max(0, (avg_ssim - 0.5) / 0.5)

    # フリッカーペナルティ
    flicker_count = 0
    for i in range(1, len(seg_frames)):
        b_a = seg_frames[i - 1]["frame"].mean()
        b_b = seg_frames[i]["frame"].mean()
        if abs(b_b - b_a) > 30:
            flicker_count += 1
    flicker_penalty = min(1.0, flicker_count / max(1, len(seg_frames) - 1))

    # 総合スコア
    score = (
        0.25 * motion_norm +
        0.30 * sharpness_norm +
        0.30 * consistency_norm -
        0.40 * flicker_penalty
    )
    score = max(0.0, min(1.0, score))

    return {
        "score": round(score, 3),
        "motion": round(motion_norm, 3),
        "sharpness": round(sharpness_norm, 3),
        "consistency": round(consistency_norm, 3),
        "flicker_penalty": round(flicker_penalty, 3),
        "raw": {
            "avg_sharpness": round(avg_sharpness, 1),
            "avg_motion": round(avg_motion, 1),
            "avg_ssim": round(avg_ssim, 4),
            "flicker_count": flicker_count
        }
    }


def find_best_segments(frames: list, segment_duration: float = 1.71,
                       sample_fps: float = 10.0) -> list:
    """ベスト区間を1小節（segment_duration秒）単位で探す"""
    if not frames:
        return []

    total_time = frames[-1]["time"] if frames else 0
    seg_frame_count = max(2, int(segment_duration * sample_fps))

    segments = []
    i = 0
    seg_idx = 0

    while i + seg_frame_count <= len(frames):
        result = score_segment(frames, i, i + seg_frame_count - 1)
        start_time = frames[i]["time"]
        end_time = frames[min(i + seg_frame_count - 1, len(frames) - 1)]["time"]

        segments.append({
            "segment_idx": seg_idx,
            "start": round(start_time, 3),
            "end": round(end_time, 3),
            "duration": round(end_time - start_time, 3),
            **result
        })

        # 半分ずつオーバーラップしてスライド
        i += max(1, seg_frame_count // 2)
        seg_idx += 1

    # スコア順にソート
    segments.sort(key=lambda s: s["score"], reverse=True)
    return segments


def analyze_clip(video_path: str, bpm: float = 140.0,
                 bar_beats: int = 4, sample_fps: float = 10.0) -> dict:
    """1クリップの完全分析"""
    path = Path(video_path)

    # 動画情報
    info = get_video_info(video_path)
    if not info:
        return {"file": path.name, "status": "error", "message": "Cannot read video"}

    # duration取得
    duration = 0
    if "format" in info and "duration" in info["format"]:
        duration = float(info["format"]["duration"])

    # フレーム抽出
    frames = extract_frames(video_path, fps=sample_fps)
    if len(frames) < 4:
        return {"file": path.name, "status": "error", "message": "Too few frames"}

    # 全体スコア
    overall = score_segment(frames, 0, len(frames) - 1)

    # フリッカー検出
    flickers = detect_flicker(frames)

    # 1小節 = bar_beats / bpm * 60
    bar_duration = bar_beats / bpm * 60

    # ベスト区間を探索
    best_segments = find_best_segments(frames, segment_duration=bar_duration,
                                       sample_fps=sample_fps)

    # NG判定
    is_ng = False
    ng_reasons = []
    if overall["score"] < 0.15:
        is_ng = True
        ng_reasons.append("overall_score_too_low")
    if overall["raw"]["avg_motion"] < 1.0:
        is_ng = True
        ng_reasons.append("nearly_static")
    if overall["flicker_penalty"] > 0.5:
        is_ng = True
        ng_reasons.append("heavy_flicker")
    if overall["raw"]["avg_ssim"] < 0.4:
        is_ng = True
        ng_reasons.append("morphing_collapse")
    if overall["raw"]["avg_sharpness"] < 30:
        is_ng = True
        ng_reasons.append("extremely_blurry")

    # ベスト区間（トップ3）
    top_segments = best_segments[:3] if best_segments else []

    return {
        "file": path.name,
        "path": str(path.absolute()),
        "status": "ng" if is_ng else "ok",
        "ng_reasons": ng_reasons,
        "duration": round(duration, 2),
        "overall": overall,
        "flicker_points": flickers[:5],  # 上位5件
        "bar_duration": round(bar_duration, 3),
        "best_segments": top_segments,
        "best_cut": {
            "start": top_segments[0]["start"] if top_segments else 0,
            "end": top_segments[0]["end"] if top_segments else 0,
            "score": top_segments[0]["score"] if top_segments else 0
        } if top_segments else None
    }


def main():
    parser = argparse.ArgumentParser(
        description="AI生成動画の品質スコアリング＆ベスト区間検出"
    )
    parser.add_argument("--input-dir", "-i", required=True,
                        help="動画ディレクトリ")
    parser.add_argument("--output", "-o", default="scores.json",
                        help="出力JSONファイル (default: scores.json)")
    parser.add_argument("--bpm", type=float, default=140.0,
                        help="楽曲BPM (default: 140)")
    parser.add_argument("--bar-beats", type=int, default=4,
                        help="1小節の拍数 (default: 4)")
    parser.add_argument("--sample-fps", type=float, default=10.0,
                        help="分析サンプリングFPS (default: 10)")
    parser.add_argument("--single", "-s", type=str, default=None,
                        help="1ファイルだけ分析")
    args = parser.parse_args()

    if args.single:
        result = analyze_clip(args.single, bpm=args.bpm,
                              bar_beats=args.bar_beats, sample_fps=args.sample_fps)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return

    input_dir = Path(args.input_dir)
    if not input_dir.exists():
        print(f"ERROR: Directory not found: {input_dir}")
        sys.exit(1)

    # 動画ファイルを収集
    video_exts = {".mp4", ".webm", ".mov", ".avi", ".mkv"}
    videos = sorted([
        f for f in input_dir.iterdir()
        if f.suffix.lower() in video_exts
    ])

    if not videos:
        print(f"No video files found in {input_dir}")
        sys.exit(1)

    print(f"📹 {len(videos)} clips found in {input_dir}")
    print(f"🎵 BPM: {args.bpm} → 1 bar = {4 / args.bpm * 60:.3f}s")
    print()

    results = []
    ok_count = 0
    ng_count = 0

    for idx, video in enumerate(videos):
        print(f"  [{idx + 1}/{len(videos)}] {video.name}...", end=" ", flush=True)
        result = analyze_clip(str(video), bpm=args.bpm,
                              bar_beats=args.bar_beats, sample_fps=args.sample_fps)
        results.append(result)

        if result["status"] == "ok":
            ok_count += 1
            best = result.get("best_cut")
            if best:
                print(f"✅ score={result['overall']['score']:.3f} "
                      f"best=[{best['start']:.1f}s-{best['end']:.1f}s]={best['score']:.3f}")
            else:
                print(f"✅ score={result['overall']['score']:.3f}")
        elif result["status"] == "ng":
            ng_count += 1
            print(f"❌ NG: {', '.join(result['ng_reasons'])}")
        else:
            ng_count += 1
            print(f"⚠️  {result.get('message', 'error')}")

    # サマリー
    total = len(results)
    yield_rate = ok_count / total * 100 if total > 0 else 0
    ok_results = [r for r in results if r["status"] == "ok"]
    avg_score = np.mean([r["overall"]["score"] for r in ok_results]) if ok_results else 0

    total_usable_time = sum(
        r["best_cut"]["end"] - r["best_cut"]["start"]
        for r in ok_results
        if r.get("best_cut")
    )

    summary = {
        "total_clips": total,
        "ok": ok_count,
        "ng": ng_count,
        "yield_rate": round(yield_rate, 1),
        "avg_score": round(float(avg_score), 3),
        "total_usable_seconds": round(total_usable_time, 1),
        "bpm": args.bpm,
        "bar_duration": round(4 / args.bpm * 60, 3),
        "estimated_bars": int(total_usable_time / (4 / args.bpm * 60))
    }

    output = {
        "summary": summary,
        "clips": results
    }

    # 出力
    output_path = Path(args.output)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print()
    print("=" * 50)
    print(f"📊 結果サマリー")
    print(f"  OK: {ok_count}/{total} ({yield_rate:.0f}%)")
    print(f"  NG: {ng_count}/{total}")
    print(f"  平均スコア: {avg_score:.3f}")
    print(f"  使える素材: {total_usable_time:.1f}秒 ({summary['estimated_bars']}小節)")
    print(f"  出力: {output_path}")
    print("=" * 50)


if __name__ == "__main__":
    main()
```

### scripts/transcribe_align.py

```python
#!/usr/bin/env python3
"""
Transcribe and align lyrics using stable-ts.
Produces word-level timestamps for precise subtitle timing.
"""

import argparse
import os
import sys

def main():
    parser = argparse.ArgumentParser(description="Align lyrics with stable-ts")
    parser.add_argument("--audio", required=True, help="Path to audio file (WAV/MP3)")
    parser.add_argument("--output", required=True, help="Output JSON path")
    parser.add_argument("--model", default="large-v3", help="Whisper model size")
    parser.add_argument("--language", default="ja", help="Language code")
    parser.add_argument("--device", default="cpu", help="Device (cpu/cuda/mps)")
    args = parser.parse_args()

    if not os.path.exists(args.audio):
        print(f"❌ Audio file not found: {args.audio}")
        sys.exit(1)

    # Import inside main to allow checking args before heavy import
    try:
        import stable_whisper
    except ImportError:
        print("❌ stable-ts not installed. Run:")
        print("   source ~/.openclaw/workspace/.venv/bin/activate")
        print("   pip install stable-ts")
        sys.exit(1)

    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    print(f"🎤 Loading model: {args.model} (device: {args.device})", flush=True)
    model = stable_whisper.load_model(args.model, device=args.device)

    print(f"🎵 Transcribing: {args.audio}", flush=True)
    result = model.transcribe(
        args.audio,
        language=args.language,
        word_timestamps=True
    )

    result.save_as_json(args.output)
    print(f"✅ Saved aligned JSON: {args.output}", flush=True)

    # Summary
    segments = result.segments
    total_words = sum(len(s.words) for s in segments)
    print(f"   📊 {len(segments)} segments, {total_words} words")

if __name__ == "__main__":
    main()
```

### scripts/youtube-upload.js

```javascript
#!/usr/bin/env node
/**
 * YouTube upload wrapper for MV pipeline.
 * Thin CLI around youtube-studio/scripts/video-uploader.js
 *
 * Usage:
 *   node youtube-upload.js --file output.mp4 --title "Song [Official MV]" \
 *     --description "..." --tags "AI,MV" --privacy public
 */

const path = require('path');

// Resolve the shared youtube-studio scripts
const ytScriptsDir = path.resolve(__dirname, '../../youtube-studio/scripts');

// Dynamically require from the shared skill
const { uploadVideo } = require(path.join(ytScriptsDir, 'video-uploader'));

async function main() {
  const args = parseArgs(process.argv.slice(2));

  if (!args.file || !args.title) {
    console.log('Usage: youtube-upload.js --file <path> --title <title> [--description <desc>] [--tags <csv>] [--privacy public|unlisted|private] [--thumbnail <path>] [--playlist <name>]');
    process.exit(1);
  }

  const metadata = {
    title: args.title,
    description: args.description || '',
    tags: args.tags ? args.tags.split(',').map(t => t.trim()) : [],
    privacyStatus: args.privacy || 'unlisted',
    categoryId: '10', // Music
  };

  const options = {};
  if (args.thumbnail) options.thumbnail = args.thumbnail;
  if (args.playlist) options.playlist = args.playlist;

  try {
    const result = await uploadVideo(args.file, metadata, options);
    console.log('\n✅ Upload complete!');
    console.log(`   Video ID: ${result.videoId}`);
    console.log(`   URL: ${result.url}`);
    console.log(`   Status: ${result.status}`);
  } catch (err) {
    console.error('❌ Upload failed:', err.message);
    process.exit(1);
  }
}

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    if (argv[i].startsWith('--') && i + 1 < argv.length) {
      args[argv[i].slice(2)] = argv[i + 1];
      i++;
    }
  }
  return args;
}

main();
```

