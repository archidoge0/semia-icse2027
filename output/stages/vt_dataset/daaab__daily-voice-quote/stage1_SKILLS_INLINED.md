---
name: daily-voice-quote
description: 每日名言語音任務。產生「語音 + 封面圖靜態影片 +（選配）HeyGen 數位人影片」並發送給主人。
metadata:
  {
    "openclaw":
      {
        "emoji": "🎙️",
        "requires":
          {
            "bins": ["sag", "ffmpeg"],
            "env": ["ELEVENLABS_API_KEY"],
            "optionalBins": ["uv", "python3"],
            "optionalEnv": ["GEMINI_API_KEY", "HEYGEN_API_KEY"],
          },
        "primaryEnv": "ELEVENLABS_API_KEY",
        "install":
          [
            {
              "id": "sag-brew",
              "kind": "brew",
              "formula": "steipete/tap/sag",
              "bins": ["sag"],
              "label": "Install sag — ElevenLabs TTS CLI (brew)",
            },
            {
              "id": "ffmpeg-brew",
              "kind": "brew",
              "formula": "ffmpeg",
              "bins": ["ffmpeg"],
              "label": "Install ffmpeg — audio/video processing (brew)",
            },
            {
              "id": "uv-brew",
              "kind": "brew",
              "formula": "uv",
              "bins": ["uv"],
              "label": "Install uv — Python runner for image generation (brew, optional)",
            },
          ],
        "notes": "Required: ELEVENLABS_API_KEY + sag + ffmpeg for voice generation. Optional: GEMINI_API_KEY + uv for cover image generation (nano-banana-pro). Optional: HEYGEN_API_KEY for digital avatar video. Without ElevenLabs, the built-in tts tool can be used as a fallback.",
      },
  }
---

# Daily Voice Quote 每日名言語音

這個 skill 會在每天早上：
1) 用主人的聲音朗讀一則名人名言（語音）
2) 生成封面圖並合成靜態影片
3) （選配）產生 HeyGen 數位人影片

最終產出三件套：**語音、靜態影片、HeyGen 數位人影片**。

---

## 1. 簡介

每天早上自動選一則名人名言，用主人的聲音念出來，並搭配一張美感封面圖與影片版本發送給主人。若你沒有 HeyGen 帳號，也可以只做「語音 + 靜態影片」。

---

## 2. 前置準備 Checklist

### a) 主人的照片（封面圖生成用）
- 需要 **1–3 張高品質照片**（正臉、清楚、光線好）
- 放到 workspace 的 `avatars/` 目錄
- 如果沒有照片：**請主人提供 1–3 張好看的照片！**

### b) ElevenLabs 帳號 + 語音克隆
- 註冊：https://elevenlabs.io
- 取得 API Key 後，存到你的 OpenClaw config 或環境變數 `ELEVENLABS_API_KEY`
- 語音克隆方式：
  - **方法一（官方 UI）**：主人錄 1–3 分鐘語音 → 上傳到 ElevenLabs Voice Lab
  - **方法二（主人傳語音給你）**：主人傳語音訊息 → 你下載後用 API 上傳克隆：
    ```bash
    curl -X POST "https://api.elevenlabs.io/v1/voices/add" \
      -H "xi-api-key: $ELEVENLABS_API_KEY" \
      -F "name=主人的名字" \
      -F "files=@/path/to/voice-sample.mp3" \
      -F "description=Voice clone for daily quotes"
    ```
    API 會回傳 `voice_id`，記下來。
- 記錄到 TOOLS.md：**Voice Name、Voice ID**

#### 檢查 API Key 和語音

```bash
# 1. 確認 API Key 存在
echo $ELEVENLABS_API_KEY  # 應該有值

# 2. 列出所有可用語音
sag voices

# 3. 測試語音生成
sag -v "YOUR_VOICE_NAME" -o /tmp/test.mp3 "早安，這是一個語音測試。"
```

⚠️ `sag` 所有指令都需要 `ELEVENLABS_API_KEY` 環境變數。如果沒有，請先設定。

#### 沒有 ElevenLabs？用內建 tts 替代

如果暫時沒有 ElevenLabs API Key，可以先用 OpenClaw 內建的 `tts` tool：
```
tts({ text: "早安！今天想分享 Steve Jobs 的一句話..." })
```
音色不會是主人的聲音，但流程可以先跑起來。

### c) HeyGen 帳號 + 數位人 Avatar（選配）
- 註冊：https://heygen.com
- 數位人訓練：主人錄一段 **2 分鐘自拍影片** 上傳訓練
- 記錄：**Avatar ID、Voice ID**
- 如果沒有 HeyGen 帳號 → **跳過 Part 3，只做語音 + 靜態影片**

### d) Channel 設定
- 先確認主人常用的通訊軟體
- **LINE**：需要 `CHANNEL_ACCESS_TOKEN` + `USER_ID / GROUP_ID`
- 其他（Telegram / Discord / WhatsApp 等）：使用 `message` tool 或 `tts` tool

#### 📱 LINE 媒體格式要求（重要！）

LINE 對語音和影片的格式有嚴格限制，格式不對會無法在聊天裡直接點開播放！

**語音訊息（audio message）：**
| 項目 | 要求 |
|------|------|
| 格式 | **M4A**（`.m4a`）— AAC 編碼 |
| 來源 | 必須是 **HTTPS 公開 URL**（不接受本地檔案路徑） |
| duration | 必須提供毫秒數（如 `21000` = 21 秒） |
| ❌ 不行 | MP3 直接發送（LINE 不支援 audio type 用 MP3） |
| ✅ 轉換 | `ffmpeg -i input.mp3 -c:a aac -b:a 128k output.m4a -y` |

**影片訊息（video message）：**
| 項目 | 要求 |
|------|------|
| 格式 | **MP4**（`.mp4`）— H.264 視訊 + AAC 音訊 |
| 來源 | 必須是 **HTTPS 公開 URL**（支援 Range requests） |
| previewImageUrl | 必須提供影片預覽圖 URL（JPEG/PNG） |
| ❌ 不行 | ngrok + Python SimpleHTTPServer（不支援 Range requests，LINE 無法播放） |
| ✅ 可行 | ngrok + Node.js static server、HeyGen CDN URL、任何支援 Range requests 的 CDN |

**公開 URL 方案：**
- **最簡單**：把檔案放到支援 Range requests 的靜態檔案伺服器 + ngrok/cloudflare tunnel
- **免設定**：HeyGen 影片直接用 HeyGen CDN URL（自帶）
- **進階**：上傳到 S3/GCS/Cloudflare R2 等雲端儲存

**LINE Push API 範例：**
```bash
# 語音
curl -s -X POST https://api.line.me/v2/bot/message/push \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $LINE_CHANNEL_ACCESS_TOKEN" \
  -d '{
    "to": "YOUR_LINE_USER_ID",
    "messages": [{
      "type": "audio",
      "originalContentUrl": "https://your-domain.com/daily-quote.m4a",
      "duration": 21000
    }]
  }'

# 影片
curl -s -X POST https://api.line.me/v2/bot/message/push \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $LINE_CHANNEL_ACCESS_TOKEN" \
  -d '{
    "to": "YOUR_LINE_USER_ID",
    "messages": [{
      "type": "video",
      "originalContentUrl": "https://your-domain.com/daily-quote.mp4",
      "previewImageUrl": "https://your-domain.com/daily-quote-preview.jpg"
    }]
  }'
```

### e) Gemini API Key（封面圖生成）
- 取得：https://aistudio.google.com
- 或改用你喜歡的圖片生成 skill（DALL·E / SD / Midjourney 皆可）

---

## 3. 名言選擇規則

- **非節日**：按照 `day_of_year % 20` 取固定清單
- **節日**：選主題與節日呼應的**真實名人名言**
  - ⚠️ 必須是「名人 + 名言」，不是祝賀詞 / 成語 / 諺語
  - 語音稿開頭可加節日問候
- **極端天氣**：僅颱風 / 暴雨 / 暴雪 / 極端高溫才加提醒

> 節日清單與名言清單在 `references/` 目錄內：
> - `references/holidays.md`
> - `references/quotes.md`

---

## 4. 完整執行流程

### Part 1：語音

**流程：**選名言 → 寫語音稿 → `sag` 生成 → `ffmpeg` 轉 m4a → 發送

**語音稿模板（含情緒標籤）：**
```
早安。[short pause]
今天想分享 {AUTHOR} 的一句話：{QUOTE_ZH} [short pause]
{QUOTE_EN} [short pause]
願這句話為你的一天帶來力量。加油！
```

**產生語音（範例）：**
```bash
# 1. 生成 MP3
ELEVENLABS_API_KEY="YOUR_ELEVENLABS_API_KEY" \
  sag -v "YOUR_VOICE_NAME" \
  --speed 0.95 --stability 1.0 --similarity 0.85 \
  -o /tmp/daily-quote.mp3 "${SCRIPT}"

# 2. 轉換為 M4A（LINE 必須！MP3 不能直接在 LINE 聊天裡播放）
ffmpeg -i /tmp/daily-quote.mp3 -c:a aac -b:a 128k /tmp/daily-quote.m4a -y

# 3. 取得音訊長度（LINE audio message 需要 duration 毫秒數）
#    從 ffmpeg 輸出讀取，例如 time=00:00:21.16 → 21160 ms
#    或用 ffprobe：
ffprobe -v error -show_entries format=duration \
  -of default=noprint_wrappers=1:nokey=1 /tmp/daily-quote.m4a
# → 乘以 1000 得到毫秒數
```

> 📱 **LINE 用戶注意**：語音必須是 **M4A 格式**（AAC 編碼）才能在聊天裡直接點開播放。MP3 不行！詳見上方「LINE 媒體格式要求」。

### Part 2：封面圖靜態影片

> ⚠️ **超重要：`--input-image` 是讓 AI 重新生成新照片，不是去背剪貼！**

**好的 prompt 範例：**
```
Generate a vertical 9:16 portrait of this person wearing a traditional outfit,
standing in a festive scene with soft lantern lights. The person is smiling
confidently. Overlay elegant text: “{QUOTE_ZH} — {AUTHOR}”.
Cinematic lighting, Instagram story style.
```

**壞的 prompt（不要用）：**
```
Paste this person onto a red background...
Cut out the person and place into the scene...
```

**生成封面圖（範例，用 nano-banana-pro skill）：**
```bash
GEMINI_API_KEY="YOUR_GEMINI_API_KEY" \
uv run /opt/homebrew/lib/node_modules/openclaw/skills/nano-banana-pro/scripts/generate_image.py \
  --prompt "YOUR_PROMPT" \
  --input-image "/path/to/avatars/photo.jpg" \
  --filename "/tmp/daily-quote-cover.png" \
  --resolution 2K
```

**合成靜態影片（封面圖 + 語音 = 影片）：**
```bash
# 合成 MP4（H.264 + AAC）— LINE 可直接播放的格式
ffmpeg -loop 1 -i /tmp/daily-quote-cover.png -i /tmp/daily-quote.mp3 \
  -c:v libx264 -tune stillimage -c:a aac -b:a 128k \
  -pix_fmt yuv420p -shortest \
  -vf "scale=720:1280:force_original_aspect_ratio=decrease,pad=720:1280:(ow-iw)/2:(oh-ih)/2" \
  /tmp/daily-quote-static.mp4 -y

# 截取預覽圖（LINE video message 必須提供 previewImageUrl）
ffmpeg -i /tmp/daily-quote-static.mp4 -vframes 1 -q:v 2 /tmp/daily-quote-preview.jpg -y
```

> 📱 **LINE 用戶注意**：影片必須是 **MP4 格式**（H.264 視訊 + AAC 音訊），且需要透過支援 Range requests 的 HTTPS URL 提供，LINE 才能在聊天裡直接點開播放。同時必須提供預覽圖 URL。詳見上方「LINE 媒體格式要求」。

### Part 3：HeyGen 數位人影片（選配）

**注意：**傳給 HeyGen 的文稿請移除情緒標籤（如 `[short pause]`）。

```bash
HEYGEN_API_KEY="YOUR_HEYGEN_API_KEY" \
python3 /path/to/heygen/generate_video.py \
  --text "${SCRIPT_PLAIN}" \
  --avatar-id "YOUR_AVATAR_ID" \
  --voice-id "YOUR_HEYGEN_VOICE_ID" \
  --dimension "720x1280" \
  --aspect-ratio "9:16" \
  --output /tmp/daily-quote-heygen.mp4
```

如果沒有 HeyGen 帳號，直接跳過本段即可。

---

## 5. Cron Job 設定範例

### LINE 版
```json
{
  "name": "每日名言語音",
  "schedule": { "kind": "cron", "expr": "0 6 * * *", "tz": "Asia/Taipei" },
  "payload": {
    "kind": "agentTurn",
    "model": "anthropic/claude-sonnet-4",
    "message": "請執行 daily-voice-quote：產生語音 + 靜態影片（選配 HeyGen），並送到 LINE。使用環境變數：YOUR_LINE_CHANNEL_ACCESS_TOKEN / YOUR_LINE_USER_ID / YOUR_AUDIO_PUBLIC_URL。"
  }
}
```

### 非 LINE 版（Telegram / Discord / WhatsApp 等）
```json
{
  "name": "每日名言語音",
  "schedule": { "kind": "cron", "expr": "0 6 * * *", "tz": "Asia/Taipei" },
  "payload": {
    "kind": "agentTurn",
    "model": "anthropic/claude-sonnet-4",
    "message": "請執行 daily-voice-quote：產生語音 + 靜態影片（選配 HeyGen），並用 message/tts 工具送到當前 channel。"
  }
}
```

---

## 6. 常見問題 FAQ

**Q1：沒有主人照片怎麼辦？**
- A：請主人提供 1–3 張清晰照片。沒有照片就無法生成封面圖。

**Q2：沒有 ElevenLabs 怎麼辦？**
- A：可改用內建 `tts` tool 先產生語音，但音色就不是主人的聲音。

**Q3：HeyGen 額度不足怎麼辦？**
- A：先只做語音 + 靜態影片，等額度恢復再補數位人影片。

**Q4：如何更換名言清單？**
- A：直接編輯 `references/quotes.md`，或在腳本中指定 `QUOTES_FILE`。

**Q5：LINE 聊天裡點語音/影片沒反應或無法播放？**
- A：檢查格式！語音必須是 **M4A**（不是 MP3），影片必須是 **MP4**（H.264+AAC）。URL 必須是 HTTPS 且支援 Range requests（Python SimpleHTTPServer 不支援！用 Node.js static server 或 CDN）。

---

## 附：腳本位置

- `scripts/send-daily-quote.sh`：完整 bash 腳本（無硬編碼，全部用環境變數）
- `references/quotes.md`：名言清單
- `references/holidays.md`：節日清單

## [Additional Markdown]

### references/holidays.md

# 節日與特殊日期清單

每日名言任務會在特殊節日時選擇應景名言，而非使用固定清單輪替。

## 華人傳統節日（農曆）

每年日期不同，需查詢當年農曆對照。

| 節日 | 農曆日期 | 氣氛/主題 |
|------|---------|----------|
| 除夕 | 十二月三十（或廿九） | 團圓、感恩、辭舊迎新 |
| 春節/大年初一 | 一月初一 | 新開始、希望、祝福 |
| 初二 | 一月初二 | 回娘家、家庭 |
| 初三 | 一月初三 | 休息、好運 |
| 初四 | 一月初四 | 迎財神 |
| 初五 | 一月初五 | 開工、財運 |
| 元宵節 | 一月十五 | 團圓、光明 |
| 清明節 | 約國曆 4/4-4/6 | 追思、傳承 |
| 端午節 | 五月初五 | 勇氣、力量 |
| 七夕 | 七月初七 | 愛情、浪漫 |
| 中元節 | 七月十五 | 感恩、敬畏 |
| 中秋節 | 八月十五 | 團圓、思鄉 |
| 重陽節 | 九月初九 | 敬老、登高 |
| 冬至 | 約國曆 12/21-12/22 | 團圓、溫暖 |

## 全球性節日（國曆固定日期）

| 節日 | 日期 | 氣氛/主題 |
|------|------|----------|
| 元旦 | 1/1 | 新年新希望 |
| 情人節 | 2/14 | 愛與感謝 |
| 國際婦女節 | 3/8 | 平等、力量 |
| 愚人節 | 4/1 | 幽默、創意 |
| 地球日 | 4/22 | 環保、永續 |
| 國際勞動節 | 5/1 | 努力、價值 |
| 母親節 | 5月第二個週日 | 感恩、愛 |
| 父親節（台灣） | 8/8 | 感恩、力量 |
| 教師節 | 9/28 | 學習、傳承 |
| 國慶日 | 10/10 | 國家、團結 |
| 萬聖節 | 10/31 | 趣味、勇氣 |
| 感恩節 | 11月第四個週四 | 感恩 |
| 聖誕節 | 12/25 | 溫暖、分享、希望 |

## 極端天氣關鍵詞

當以下天氣現象出現時，名言應加入關懷提醒：

| 天氣 | 關懷方向 |
|------|---------|
| 颱風 / typhoon | 注意安全、堅強 |
| 暴雨 / heavy rain / 豪雨 | 帶傘、小心出行 |
| 暴風 / storm | 注意安全 |
| 暴雪 / heavy snow / blizzard | 保暖、注意出行 |
| 極端高溫 / heat wave | 多喝水、防曬 |
| 極端低溫 / cold wave / 寒流 | 保暖 |
| 地震 | 注意餘震、安全 |
| 空汙 / air quality 嚴重 | 戴口罩、減少外出 |

## 應景名言範例

### 春節
- 「一年之計在於春，一日之計在於晨。」
- 蘇軾：「人生到處知何似，應似飛鴻踏雪泥。」

### 中秋
- 蘇軾：「但願人長久，千里共嬋娟。」
- 李白：「舉頭望明月，低頭思故鄉。」

### 冬至
- 「冬至大如年。」
- 白居易：「邯鄲驛裡逢冬至，抱膝燈前影伴身。」

### 聖誕節
- Charles Dickens: "No one is useless in this world who lightens the burdens of another."
- Dr. Seuss: "Maybe Christmas doesn't come from a store."

> 💡 Agent 在執行時應根據節日氣氛自行挑選或創造應景的名言，不限於此清單。

### references/quotes.md

# 名人名言清單

根據 `day_of_year % 20 + 1` 選擇。

## 科技/創業類

1. **Steve Jobs**: "Stay hungry, stay foolish."
   - 求知若飢，虛心若愚。

2. **Steve Jobs**: "The people who are crazy enough to think they can change the world are the ones who do."
   - 那些瘋狂到認為自己可以改變世界的人，才是真正改變世界的人。

3. **Elon Musk**: "When something is important enough, you do it even if the odds are not in your favor."
   - 當一件事夠重要時，即使勝算不大，你也會去做。

4. **Jeff Bezos**: "In the end, we are our choices."
   - 最終，我們就是我們所做的選擇。

5. **Bill Gates**: "It's fine to celebrate success, but it is more important to heed the lessons of failure."
   - 慶祝成功是好的，但更重要的是從失敗中學習。

6. **Mark Zuckerberg**: "The biggest risk is not taking any risk."
   - 最大的風險就是不冒任何風險。

7. **Reid Hoffman**: "If you are not embarrassed by the first version of your product, you've launched too late."
   - 如果你不為產品的第一版感到尷尬，那你發布得太晚了。

8. **Peter Thiel**: "Competition is for losers."
   - 競爭是輸家的遊戲。

## 投資/智慧類

9. **Ray Dalio**: "Pain plus reflection equals progress."
   - 痛苦加上反思等於進步。

10. **Ray Dalio**: "He who lives by the crystal ball will eat shattered glass."
    - 靠水晶球預測未來的人，終將吞下碎玻璃。

11. **Warren Buffett**: "The stock market is designed to transfer money from the active to the patient."
    - 股市的設計就是把錢從急躁的人轉移到有耐心的人手中。

12. **Warren Buffett**: "Risk comes from not knowing what you're doing."
    - 風險來自於不知道自己在做什麼。

13. **Charlie Munger**: "The best thing a human being can do is to help another human being know more."
    - 人能做的最好的事，就是幫助另一個人知道更多。

14. **Naval Ravikant**: "Seek wealth, not money or status."
    - 追求財富，而非金錢或地位。

## 領導/人生類

15. **Winston Churchill**: "Success is not final, failure is not fatal: it is the courage to continue that counts."
    - 成功不是終點，失敗也不是致命的，重要的是繼續前進的勇氣。

16. **Nelson Mandela**: "It always seems impossible until it's done."
    - 在完成之前，一切總看起來不可能。

17. **Albert Einstein**: "Imagination is more important than knowledge."
    - 想像力比知識更重要。

18. **Mahatma Gandhi**: "Be the change you wish to see in the world."
    - 成為你想在世界上看到的改變。

19. **Martin Luther King Jr.**: "The time is always right to do what is right."
    - 做對的事情，永遠是對的時機。

20. **Theodore Roosevelt**: "Do what you can, with what you have, where you are."
    - 用你所擁有的，在你所在的地方，做你能做的事。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "daaab",
  "slug": "daily-voice-quote",
  "displayName": "Daily Voice Quote 每日名言語音",
  "latest": {
    "version": "2.2.0",
    "publishedAt": 1771298116727,
    "commit": "https://github.com/openclaw/skills/commit/ba5c326906eee47c56d8443ec3511fa986428048"
  },
  "history": []
}
```

### scripts/send-daily-quote.sh

```shell
#!/bin/bash
# Daily Voice Quote - 每日名言語音
# 使用前請設定環境變數（見下方說明）

set -e

# ============================================
# 環境變數設定（必須）
# ============================================
# ELEVENLABS_API_KEY       - ElevenLabs API Key
# LINE_CHANNEL_ACCESS_TOKEN - LINE Channel Access Token
# VOICE_NAME               - ElevenLabs 語音名稱（用於 sag -v）
# LINE_USER_ID             - LINE 使用者或群組 ID
# AUDIO_PUBLIC_URL         - 公開 URL base（如 https://YOUR_PUBLIC_HOST）

# 選填
# QUOTES_FILE              - 名言清單檔案（預設 references/quotes.md）
# AUDIO_LOCAL_PATH         - 本地路徑（需對應公開 URL，預設 /tmp）
# SPEAKER_NAME             - 語音稿中的說話者名稱（預設：空）
# SPEED                    - 語速（預設：0.95）
# STABILITY                - 穩定度（預設：1.0）
# SIMILARITY               - 相似度（預設：0.85）

# ============================================
# 預設值
# ============================================
AUDIO_LOCAL_PATH="${AUDIO_LOCAL_PATH:-/tmp}"
SPEED="${SPEED:-0.95}"
STABILITY="${STABILITY:-1.0}"
SIMILARITY="${SIMILARITY:-0.85}"

# ============================================
# 檢查必要環境變數
# ============================================
check_env() {
    local missing=""
    [ -z "$ELEVENLABS_API_KEY" ] && missing="$missing ELEVENLABS_API_KEY"
    [ -z "$LINE_CHANNEL_ACCESS_TOKEN" ] && missing="$missing LINE_CHANNEL_ACCESS_TOKEN"
    [ -z "$VOICE_NAME" ] && missing="$missing VOICE_NAME"
    [ -z "$LINE_USER_ID" ] && missing="$missing LINE_USER_ID"
    [ -z "$AUDIO_PUBLIC_URL" ] && missing="$missing AUDIO_PUBLIC_URL"

    if [ -n "$missing" ]; then
        echo "❌ 缺少環境變數:$missing"
        exit 1
    fi
}

# ============================================
# 讀取名言清單
# 來源：references/quotes.md
# 格式：
# 1. **Author**: "Quote"
#    - Translation
# ============================================
load_quotes() {
    local script_dir skill_dir
    script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
    skill_dir=$(cd "$script_dir/.." && pwd)

    QUOTES_FILE="${QUOTES_FILE:-$skill_dir/references/quotes.md}"

    if [ ! -f "$QUOTES_FILE" ]; then
        echo "❌ 找不到名言清單檔案: $QUOTES_FILE"
        exit 1
    fi

    mapfile -t QUOTES < <(
        awk '
        /^[0-9]+\./ {
            if (match($0, /\*\*(.*)\*\*: "(.*)"/, m)) {
                author=m[1]; quote_en=m[2]; getting=1; next;
            }
        }
        getting && /^[[:space:]]*-[[:space:]]*/ {
            sub(/^[[:space:]]*-[[:space:]]*/, "");
            quote_zh=$0;
            print author "|" quote_en "|" quote_zh;
            getting=0;
        }
        ' "$QUOTES_FILE"
    )

    if [ ${#QUOTES[@]} -eq 0 ]; then
        echo "❌ 無法從名言清單解析內容：$QUOTES_FILE"
        exit 1
    fi
}

# ============================================
# 主程式
# ============================================
main() {
    check_env
    load_quotes

    # 選擇今日名言
    DAY_OF_YEAR=$(date +%j)
    QUOTE_INDEX=$((DAY_OF_YEAR % ${#QUOTES[@]}))

    IFS='|' read -r AUTHOR QUOTE_EN QUOTE_ZH <<< "${QUOTES[$QUOTE_INDEX]}"

    echo "📜 今日名言 (#$((QUOTE_INDEX + 1)))："
    echo "   $AUTHOR: \"$QUOTE_EN\""
    echo "   $QUOTE_ZH"

    # 組合語音稿
    GREETING="早安"
    [ -n "$SPEAKER_NAME" ] && GREETING="早安，我是${SPEAKER_NAME}。"

    SCRIPT="${GREETING}[short pause] 今天想分享 ${AUTHOR} 的一句話：${QUOTE_ZH} [short pause] ${QUOTE_EN} [short pause] 願這句話能為你的一天帶來力量。加油！"

    echo ""
    echo "🎙️ 語音稿："
    echo "   $SCRIPT"

    # 生成語音
    echo ""
    echo "⏳ 生成語音中..."

    ELEVENLABS_API_KEY="$ELEVENLABS_API_KEY" sag -v "$VOICE_NAME" \
        --speed "$SPEED" --stability "$STABILITY" --similarity "$SIMILARITY" \
        -o "$AUDIO_LOCAL_PATH/daily-quote.mp3" "$SCRIPT"

    # 轉換為 m4a
    echo "⏳ 轉換為 m4a..."
    FFMPEG_OUTPUT=$(ffmpeg -i "$AUDIO_LOCAL_PATH/daily-quote.mp3" \
        -c:a aac -b:a 128k "$AUDIO_LOCAL_PATH/daily-quote.m4a" -y 2>&1)

    # 取得音訊長度
    DURATION_STR=$(echo "$FFMPEG_OUTPUT" | grep -oE 'time=[0-9:.]+' | tail -1 | cut -d= -f2)
    if [ -n "$DURATION_STR" ]; then
        # 轉換 HH:MM:SS.ms 為毫秒
        IFS=':' read -r H M S <<< "$DURATION_STR"
        DURATION_MS=$(echo "($H * 3600 + $M * 60 + $S) * 1000" | bc | cut -d. -f1)
    else
        # 備用方案：使用 ffprobe
        DURATION_MS=$(ffprobe -v error -show_entries format=duration \
            -of default=noprint_wrappers=1:nokey=1 \
            "$AUDIO_LOCAL_PATH/daily-quote.m4a" | awk '{printf "%.0f", $1 * 1000}')
    fi

    echo "📊 音訊長度：${DURATION_MS} 毫秒"

    # 發送到 LINE
    echo ""
    echo "📤 發送到 LINE..."

    RESPONSE=$(curl -s -X POST https://api.line.me/v2/bot/message/push \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer $LINE_CHANNEL_ACCESS_TOKEN" \
        -d '{
            "to": "'"$LINE_USER_ID"'",
            "messages": [{
                "type": "audio",
                "originalContentUrl": "'"$AUDIO_PUBLIC_URL"'/daily-quote.m4a",
                "duration": '"$DURATION_MS"'
            }]
        }')

    if [ "$RESPONSE" = "{}" ]; then
        echo "✅ 發送成功！"
    else
        echo "❌ 發送失敗：$RESPONSE"
        exit 1
    fi
}

main "$@"
```

