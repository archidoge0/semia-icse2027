---
name: alicloud-media-video-translation
description: Create and manage Alibaba Cloud IMS video translation jobs via OpenAPI (subtitle/voice/face). Use when you need API-based video translation, status polling, and job management.
---

Category: service

# IMS 视频翻译（OpenAPI）

通过 OpenAPI 提交视频翻译任务并轮询结果，覆盖字幕级/语音级/面容级。

## Prerequisites

- 准备 OSS 输入/输出地址（建议与 API 调用 region 一致）。
- 配置 AK：`ALICLOUD_ACCESS_KEY_ID` / `ALICLOUD_ACCESS_KEY_SECRET` / `ALICLOUD_REGION_ID`（`ALICLOUD_REGION_ID` 可作为默认 Region；未设置时可选择最合理 Region，无法判断则询问用户）。

## Workflow

1) 准备源文件与输出 OSS 位置。  
2) 调用 `SubmitVideoTranslationJob` 提交任务。  
3) 使用 `GetSmartHandleJob` 轮询状态与结果。  
4) 需要时使用 `ListSmartJobs` / `DeleteSmartJob` 管理任务。  

## Level 选择与参数

- 字幕级 / 语音级 / 面容级的选择规则与字段见 `references/fields.md`。
- 字段示例（Input/Output/EditingConfig）也在 `references/fields.md`。

## Notes

- 如需二次修正，请在首个任务设置 `SupportEditing=true`，后续用 `OriginalJobId` 关联。
- 输入与输出的 OSS region 必须与 OpenAPI 调用 region 一致。
- 大任务需更长轮询间隔，避免频繁请求。
## References

- Source list: `references/sources.md`

## [Additional Markdown]

### references/fields.md

# IMS 视频翻译参数速查

## 翻译级别选择

- 字幕级：`NeedSpeechTranslate=false` 且 `NeedFaceTranslate=false`，使用 `SubtitleTranslate`。
- 语音级：`NeedSpeechTranslate=true` 且 `NeedFaceTranslate=false`，使用 `SpeechTranslate`。
- 面容级：`NeedFaceTranslate=true` 且 `NeedSpeechTranslate=false`，使用 `FaceTranslate`。

## InputConfig

- `Type`：`Video` / `Audio` / `Subtitle`
- `Video`：视频媒资 ID 或地址（OSS 或公网）
- `Audio`：音频媒资 ID 或地址（OSS 或公网），支持 `mp3`/`wav`
- `Subtitle`：字幕媒资 ID 或地址（OSS 或公网），支持 `srt`

约束：
- 字幕级：`Type` 可为 `Video` 或 `Subtitle`
- 语音级：`Type` 可为 `Video` 或 `Audio`
- 面容级：`Type` 只能为 `Video`

## OutputConfig

- `OutputTarget`：`OSS`（默认）或 `VOD`
- `MediaURL`：输出 OSS 地址（必须带扩展名）
  - `InputConfig.Type=Video` → `mp4`
  - `InputConfig.Type=Audio` → `wav`
  - `InputConfig.Type=Subtitle` → `srt`
- `StorageLocation` / `FileName`：仅 `OutputTarget=VOD` 时填写

## EditingConfig

- `SourceLanguage`：源语言代码（如 `zh`）
- `TargetLanguage`：目标语言代码（如 `en`），多语言用逗号分隔（`en,ja,id`）
- `DetextArea`：字幕擦除区域，`Auto` 或 `[[x,y,w,h]]`
- `SupportEditing`：是否允许二次编辑（默认 `false`）
- `BilingualSubtitle`：是否输出双语字幕（默认 `false`）
- `SubtitleTranslate`：字幕级配置
- `NeedSpeechTranslate` / `SpeechTranslate`：语音级配置
- `NeedFaceTranslate` / `FaceTranslate`：面容级配置

## SubtitleTranslate

- `OcrArea`：`Auto` 或 `[x,y,w,h]`
- `SubtitleConfig`：字幕样式配置（与剪辑合成 SubtitleTrackClip 一致）

## SpeechTranslate

- `OcrArea`：`Auto` 或 `[x,y,w,h]`
- `CustomSrtType`：当输入为 `Subtitle` 时必填
  - `SourceSrt` / `TargetSrt` / `BilingualSrtSrcFirst` / `BilingualSrtTgtFirst`
- `SubtitleTimeForce`：仅翻译字幕时间范围内语音（默认 `false`）
- `SubtitleConfig`：字幕样式配置
- `OriginalJobId`：二次修正时填原任务 ID
- `SkipSong`：是否跳过清唱（0/1，默认 0）

## FaceTranslate

- `OcrArea`：`Auto` 或 `[x,y,w,h]`
- `CustomSrtType`：同 SpeechTranslate

### references/sources.md

官方文档来源（用于后续更新）
============================

- （暂无外部文档链接）


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-media-video-translation",
  "displayName": "Alicloud Media Video Translation",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770768556255,
    "commit": "https://github.com/openclaw/skills/commit/dd03ff7e4325ebce225883f8842d91a0f6dd2a14"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud Media Video Translation"
  short_description: "Media processing and video translation"
  default_prompt: "Use $alicloud-media-video-translation to complete this media/video task on Alibaba Cloud."
```

