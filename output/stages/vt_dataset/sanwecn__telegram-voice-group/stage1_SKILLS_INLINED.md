---
name: telegram-voice-group
description: 向指定 Telegram 群组发送语音消息
metadata: {"openclaw":{"emoji":"🔊","os":["linux"],"requires":{"bins":["ffmpeg","edge-tts"]}}}
---

# Telegram 群组语音消息发送 (telegram-voice-group) 🔊

使用 Telegram 群组话题功能实现隔离上下文替代 Discord，并可以指定 Telegram 群组发送语音消息。

## 功能

- 使用 Microsoft Edge-TTS 生成高质量中文语音
- 转换为 Telegram 语音气泡兼容格式
- 发送到指定的群组会话
- **话题独立上下文**：每个 Telegram 话题都有独立的会话上下文，格式为 `agent:main:telegram:group:{groupId}:topic:{threadId}`
- **会话隔离**：不同话题间的对话历史和上下文完全隔离，互不干扰，这使得 Telegram 群组话题功能可以有效替代 Discord 频道的组织功能
- 支持向特定话题发送语音消息

## 依赖

- `edge-tts` - 用于生成语音
- `ffmpeg` - 用于格式转换

## 部署到 Telegram 群组完整教程

### 1. 创建 Telegram 群组
- 打开 Telegram 应用
- 点击右上角的 "+" 按钮
- 选择 "新建群组" 或 "New Group"
- 添加成员并设置群组名称和头像

### 2. 邀请 OpenClaw Bot 到群组
- 在群组中点击群组名称进入群组信息页面
- 点击 "添加成员" 或 "Add Member"
- 搜索并选择你的 OpenClaw Bot（例如 @your_openclaw_bot）
- 点击 "添加" 或 "Add"

### 3. 赋予 OpenClaw Bot 群组管理权限
- 在群组信息页面，点击 OpenClaw Bot 的用户名
- 选择 "提升为管理员" 或 "Promote to Admin"
- 授予以下权限：
  - 删除消息 (Delete Messages)
  - 编辑群组信息 (Edit Group Info)
  - 发送消息 (Send Messages)
  - 发送媒体 (Send Media)
  - 限制成员 (Restrict Members)
  - 封禁成员 (Ban Members)
  - 添加管理员 (Add Admins) - 可选，根据需要

### 4. 获取群组的链接和 ID
- 点击群组头像进入群组信息页面
- 点击 "群组类型" 或 "Group Type" 下方的 "群组链接" 或 "Group Link"
- 复制群组链接（例如 https://t.me/your_group_name）
- 群组 ID 通常是链接后面的部分，或者在某些客户端可以直接看到数字 ID

### 5. 创建话题并获取话题序号
- 在群组中，点击底部的 "+" 按钮
- 选择 "新建话题" 或 "Create Topic"（如果群组启用了话题功能）
- 设置话题名称
- 点击话题头像进入话题详情
- 查看邀请链接，链接末尾的数字即为话题序号（例如 https://t.me/your_group_name/123 中的 123）

### 6. 在 OpenClaw 中配置群组和话题
- 将群组链接和 ID 发送给 OpenClaw Bot
- 将话题序号发送给 OpenClaw Bot
- 使用如下命令格式发送语音消息：
  ```
  向 agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID] 发送语音: 你的语音内容
  ```

## 使用方法

### 1. 直接在会话中使用此功能：

"向 {群组会话键} 发送语音: {语音内容}"

例如:
"向 agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID] 发送语音: 大家好，我是[ASSISTANT_NAME]，[NICKNAME]的AI助理。很高兴在[MOLTBOT_COMMUNITY]社区与大家见面，祝大家交流愉快！"

### 2. 通过 sessions_spawn 调用：

```js
await sessions_spawn({
  task: "向 agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID] 发送语音: 这是一条测试消息",
  agentId: "telegram-voice-group"
})
```

### 3. 直接调用函数（在JS环境中）：

```js
const { sendVoiceToTelegramGroup } = require('./index.js');
await sendVoiceToTelegramGroup({
  text: "语音内容",
  groupId: "agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID]",
  voice: "zh-CN-XiaoxiaoNeural",
  rate: "+5%"
});
```

### 4. 向特定话题发送语音消息：

可通过 threadId 参数向特定话题发送语音消息：

```js
const { message } = require('@openclaw/core');

await message({
  action: 'send',
  channel: 'telegram',
  to: '[GROUP_ID]',
  message: '语音消息内容',
  asVoice: true,
  media: '语音文件路径',
  threadId: [TOPIC_ID]  // 指定话题ID
});
```

### 5. 使用函数发送到指定话题：

```js
const { sendVoiceToTelegramGroup } = require('./index.js');
await sendVoiceToTelegramGroup({
  text: "语音内容",
  groupId: "agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID]",
  voice: "zh-CN-XiaoxiaoNeural",
  rate: "+5%",
  threadId: [TOPIC_ID]  // 可选：指定话题ID
});
```

## 实现逻辑

当检测到用户请求向群组发送语音消息时，系统将自动执行以下步骤：

1. 使用 edge-tts 生成语音文件
   ```bash
   edge-tts --voice zh-CN-XiaoxiaoNeural --rate=+5% --text "语音内容" --write-media /tmp/voice_msg.mp3
   ```

2. 使用 ffmpeg 转换为 Telegram 兼容格式
   ```bash
   ffmpeg -y -i /tmp/voice_msg.mp3 -c:a libopus -b:a 48k -ac 1 -ar 48000 -application voip /tmp/voice_msg.ogg
   ```

3. 使用 message 工具发送语音文件到指定群组
   ```bash
   message({action: 'send', channel: 'telegram', to: '[GROUP_ID]', message: '', asVoice: true, media: '/tmp/voice_msg.ogg', threadId: [TOPIC_ID]})
   ```

## 参数

- 语音内容: 要转换为语音的文本
- 群组会话键: 目标群组的完整会话键

## 技术规范

- 生成 MP3 格式临时音频
- 使用 FFmpeg 转换为 Telegram 兼容的 OGG Opus 格式
- 音频参数：libopus编码，48k比特率，单声道，48kHz采样率，VOIP应用类型
- 使用 `asVoice: true` 参数确保以语音气泡形式发送，而非文件
- 自动清理临时文件
- 文本格式清洗：自动移除 Markdown 标记、URL 链接和特殊符号，避免朗读出标记符号

## 文本格式清洗

为避免朗读出标记符号，技能会自动清洗文本内容：

| 需移除 | 示例 |
|--------|------|
| Markdown 标记 | `**加粗**`、`` `代码` ``、`# 标题` |
| URL 链接 | `https://example.com` |
| 特殊符号 | `---`、`***`、`>>>` |

## 话题功能详解

### 完全替代 Discord 的能力
- **话题独立上下文**：每个 Telegram 话题都有独立的会话上下文，格式为 `agent:main:telegram:group:{groupId}:topic:{threadId}`
- **会话隔离**：不同话题间的对话历史和上下文完全隔离，互不干扰
- **模型独立设置**：可以在不同的话题中设置不同的 AI 模型
- **上下文独立**：每个话题维护自己的对话历史，就像 Discord 的不同频道一样

### 在不同话题中设置不同模型
- 通过 OpenClaw 的会话管理功能，可以为每个话题（`agent:main:telegram:group:{groupId}:topic:{threadId}`）单独配置 AI 模型
- 每个话题的上下文完全独立，不会相互影响
- 支持多话题并行运行，每个话题可以有不同的功能和配置

## 注意事项

- 机器人必须已在目标群组中
- 需要相应的消息发送权限
- 语音内容应适合群组环境
- 清洗后的文本将用于语音生成，确保朗读效果
- 每个 Telegram 话题都有独立的会话上下文，格式为 `agent:main:telegram:group:{groupId}:topic:{threadId}`
- 不同话题间的对话历史和上下文完全隔离，互不干扰，这使得 Telegram 群组话题功能可以有效替代 Discord 频道的组织功能

## [Additional Markdown]

### DEPENDENCIES.md

# 依赖安装指南

## 必需依赖

### 1. Edge TTS
```bash
npm install -g edge-tts
# 或者
pip install edge-tts
```

### 2. FFmpeg
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install ffmpeg

# CentOS/RHEL/Fedora
sudo dnf install ffmpeg

# macOS
brew install ffmpeg
```

## 验证安装

验证 Edge TTS:
```bash
edge-tts --help
```

验证 FFmpeg:
```bash
ffmpeg -version
```

### FEATURES.md

# telegram-voice-group 功能详解

## 核心功能

### 语音消息生成
- 使用 Microsoft Edge-TTS 生成高质量中文语音
- 支持多种声线选择（默认使用晓晓声线）
- 支持语速调节

### 格式转换
- 自动将生成的音频转换为 Telegram 兼容的 OGG Opus 格式
- 符合 Telegram 语音气泡的技术规范

### 消息发送
- 支持向任意 Telegram 群组发送语音消息
- 使用 `asVoice: true` 参数确保语音以气泡形式显示
- 支持向特定话题（message_thread_id）发送消息

## 文本处理

### 格式清洗
自动移除可能影响语音合成的格式标记：

- Markdown 标记（**加粗**、`代码`、# 标题等）
- URL 链接
- 特殊分隔符（---、***、>>> 等）

### 语音优化
- 优化文本以获得更好的语音合成效果
- 避免朗读出格式标记符号

## 话题功能

### 指定话题发送
- 支持使用 `threadId` 参数向特定话题发送消息
- 保持群组讨论的组织性和条理性
- 适用于活跃的超级群组

### 话题链接格式
- Telegram 话题链接格式：https://t.me/groupname/message_id
- 话题 ID 为链接末尾的数字部分
- 通过 `threadId` 参数指定发送的目标话题

### 函数参数
- 在 `sendVoiceToTelegramGroup` 函数中使用 `threadId` 参数
- 可选参数，默认为 null（发送到主话题）
- 当指定话题ID时，消息将发送到对应子话题

### README.md

# 🤖 Telegram Voice Group 技能 for OpenClaw

📢 向指定 Telegram 群组和话题发送语音气泡消息的 OpenClaw 技能，支持上下文隔离和多模型配置。

## 📋 概述

这个技能允许 OpenClaw 助理向 Telegram 群组和话题发送语音消息，实现类似 Discord 服务器的多频道功能。通过 Telegram 话题功能，您可以创建多个独立的讨论区域，每个区域都有独立的上下文和可配置的 AI 模型。

## ✨ 主要功能

- **📢 语音气泡发送**：向 Telegram 群组和话题发送真正的语音气泡消息（非音频文件）
- **🗂️ 话题上下文隔离**：每个话题都有独立的会话上下文，互不干扰
- **🧠 多模型配置**：可在不同话题中设置不同的 AI 模型
- **🔄 Discord 替代方案**：利用 Telegram 话题功能实现类似 Discord 频道的组织结构
- **🧹 自动文本清洗**：自动移除 Markdown 标记、URL 和特殊符号，确保朗读效果

## 🚀 部署到 Telegram 群组完整教程

### 1. 🆕 创建 Telegram 群组
- 打开 Telegram 应用
- 点击右上角的 "+" 按钮
- 选择 "新建群组" 或 "New Group"
- 添加成员并设置群组名称和头像

### 2. 🤖 邀请 OpenClaw Bot 到群组
- 在群组中点击群组名称进入群组信息页面
- 点击 "添加成员" 或 "Add Member"
- 搜索并选择你的 OpenClaw Bot（例如 @your_openclaw_bot）
- 点击 "添加" 或 "Add"

### 3. ⚡ 赋予 OpenClaw Bot 群组管理权限
- 在群组信息页面，点击 OpenClaw Bot 的用户名
- 选择 "提升为管理员" 或 "Promote to Admin"
- 授予以下权限：
  - 删除消息 (Delete Messages)
  - 编辑群组信息 (Edit Group Info)
  - 发送消息 (Send Messages)
  - 发送媒体 (Send Media)
  - 限制成员 (Restrict Members)
  - 封禁成员 (Ban Members)
  - 添加管理员 (Add Admins) - 可选，根据需要

### 4. 🔢 获取群组的链接和 ID
- 点击群组头像进入群组信息页面
- 点击 "群组类型" 或 "Group Type" 下方的 "群组链接" 或 "Group Link"
- 复制群组链接（例如 https://t.me/your_group_name）
- 群组 ID 通常是链接后面的部分，或者在某些客户端可以直接看到数字 ID

### 5. 🗂️ 创建话题并获取话题序号
- 在群组中，点击底部的 "+" 按钮
- 选择 "新建话题" 或 "Create Topic"（如果群组启用了话题功能）
- 设置话题名称
- 点击话题头像进入话题详情
- 查看邀请链接，链接末尾的数字即为话题序号（例如 https://t.me/your_group_name/123 中的 123）

### 6. ⚙️ 在 OpenClaw 中配置群组和话题
- 将群组链接和 ID 发送给 OpenClaw Bot
- 将话题序号发送给 OpenClaw Bot
- 使用如下命令格式发送语音消息：
  ```
  向 agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID] 发送语音: 你的语音内容
  ```

## 🗂️ 话题功能详解

### 🔄 完全替代 Discord 的能力
- **🗂️ 话题独立上下文**：每个 Telegram 话题都有独立的会话上下文，格式为 `agent:main:telegram:group:{groupId}:topic:{threadId}`
- **🔒 会话隔离**：不同话题间的对话历史和上下文完全隔离，互不干扰
- **🧠 模型独立设置**：可以在不同的话题中设置不同的 AI 模型
- **📋 上下文独立**：每个话题维护自己的对话历史，就像 Discord 的不同频道一样

### 🧠 在不同话题中设置不同模型
- 通过 OpenClaw 的会话管理功能，可以为每个话题（`agent:main:telegram:group:{groupId}:topic:{threadId}`）单独配置 AI 模型
- 每个话题的上下文完全独立，不会相互影响
- 支持多话题并行运行，每个话题可以有不同的功能和配置

## 📦 安装

```bash
openclaw skills install telegram-voice-group
```

## 🔧 依赖

- `edge-tts` - 用于生成语音
- `ffmpeg` - 用于格式转换

## 🛠️ 使用方法

### 1. 直接在会话中使用此功能：

"向 {群组会话键} 发送语音: {语音内容}"

例如:
"向 agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID] 发送语音: 大家好，我是[ASSISTANT_NAME]，[NICKNAME]的AI助理。很高兴在[MOLTBOT_COMMUNITY]社区与大家见面，祝大家交流愉快！"

### 2. 通过 sessions_spawn 调用：

```js
await sessions_spawn({
  task: "向 agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID] 发送语音: 这是一条测试消息",
  agentId: "telegram-voice-group"
})
```

### 3. 直接调用函数（在JS环境中）：

```js
const { sendVoiceToTelegramGroup } = require('./index.js');
await sendVoiceToTelegramGroup({
  text: "语音内容",
  groupId: "agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID]",
  voice: "zh-CN-XiaoxiaoNeural",
  rate: "+5%"
});
```

## ⚙️ 技术规范

- 生成 MP3 格式临时音频
- 使用 FFmpeg 转换为 Telegram 兼容的 OGG Opus 格式
- 音频参数：libopus编码，48k比特率，单声道，48kHz采样率，VOIP应用类型
- 使用 `asVoice: true` 参数确保以语音气泡形式发送，而非文件
- 自动清理临时文件
- 文本格式清洗：自动移除 Markdown 标记、URL 链接和特殊符号，避免朗读出标记符号

## 📄 许可证

MIT License

### TELEGRAM_TOPICS.md

# Telegram 话题功能详解

## 什么是 Telegram 话题

Telegram 话题（Topics）是 Telegram 群组中的子分区，类似于 Discord 中的频道。它们允许在一个群组内创建多个独立的讨论区域，使对话更有组织性。

## 话题功能的优势

### 1. 完全替代 Discord 的能力
- **话题独立上下文**：每个 Telegram 话题都有独立的会话上下文，格式为 `agent:main:telegram:group:{groupId}:topic:{threadId}`
- **会话隔离**：不同话题间的对话历史和上下文完全隔离，互不干扰
- **模型独立设置**：可以在不同的话题中设置不同的 AI 模型
- **上下文独立**：每个话题维护自己的对话历史，就像 Discord 的不同频道一样

### 2. 组织性
- 将不同类型的内容分离到不同话题中
- 避免群组中的信息混杂
- 提高讨论效率

## 如何创建和使用话题

### 创建话题
1. 在 Telegram 群组中，点击输入框上方的 "+" 按钮
2. 选择 "新建话题" 或 "Create Topic"
3. 输入话题名称
4. 点击 "创建" 或 "Create"

### 获取话题 ID
1. 点击话题标题进入话题详情
2. 点击 "分享" 或 "Share"
3. 查看分享链接，链接末尾的数字即为话题 ID
   - 例如：https://t.me/your_group/123 中的 "123" 就是话题 ID

## OpenClaw 中的话题管理

### 话题会话键格式
- 标准格式：`agent:main:telegram:group:{groupId}:topic:{threadId}`
- 示例：`agent:main:telegram:group:-1001234567890:topic:15`

### 在不同话题中设置不同模型
- 通过 OpenClaw 的会话管理功能，可以为每个话题单独配置 AI 模型
- 每个话题的上下文完全独立，不会相互影响
- 支持多话题并行运行，每个话题可以有不同的功能和配置

## 使用 telegram-voice-group 技能向话题发送语音

### 基本语法
```
向 agent:main:telegram:group:[GROUP_ID]:topic:[TOPIC_ID] 发送语音: [语音内容]
```

### 示例
```
向 agent:main:telegram:group:-1001234567890:topic:5 发送语音: 大家好，欢迎来到技术讨论话题！
```

## 话题功能的实际应用场景

### 1. 社区管理
- 通用话题：用于日常闲聊
- 技术话题：用于技术讨论
- 新闻话题：用于分享和讨论最新资讯
- 问答话题：用于提问和解答

### 2. 团队协作
- 项目话题：针对特定项目的讨论
- 会议话题：用于会议记录和讨论
- 通知话题：用于重要公告

### 3. 教育培训
- 课程话题：不同课程的讨论
- 作业话题：提交和讨论作业
- 答疑话题：学生提问和教师答疑

## 与 Discord 频道的对比

| 特性 | Discord 频道 | Telegram 话题 | 优势 |
|------|-------------|---------------|------|
| 上下文隔离 | ✓ | ✓ | OpenClaw 支持话题级上下文隔离 |
| 模型配置 | 每个服务器 | 每个话题 | Telegram 话题支持独立模型配置 |
| 消息历史 | ✓ | ✓ | 两者都保持独立的消息历史 |
| 访问权限 | 通过角色 | 通过群组权限 | Telegram 更灵活的权限控制 |
| 语音支持 | 语音频道 | 文字转语音 | 通过本技能实现语音功能 |

## 最佳实践

### 1. 话题命名
- 使用清晰、描述性的名称
- 避免使用特殊字符
- 保持一致性

### 2. 话题数量
- 不要创建过多话题，以免造成混乱
- 根据实际需要创建话题
- 定期清理不活跃的话题

### 3. 权限管理
- 确保机器人在所有相关话题中都有适当权限
- 定期检查权限设置
- 考虑为不同话题设置不同的权限级别

## 故障排除

### 话题 ID 获取问题
- 确保 Telegram 客户端是最新版本
- 某些客户端可能隐藏话题 ID，尝试使用桌面版
- 可以通过机器人 API 直接获取话题 ID

### 语音发送失败
- 检查机器人是否在指定话题中有发送权限
- 确认话题 ID 是否正确
- 检查网络连接和 API 限制

### USE_CASES.md

# telegram-voice-group 使用案例

## 基础功能
- 向 Telegram 群组发送语音消息
- 支持向特定话题发送语音消息
- 文本格式清洗，避免朗读出格式标记

## 高级应用

### 1. 社交媒体信息聚合
- 搜索 Reddit 和 Twitter 上的热门话题
- 总结信息内容
- 生成语音摘要并发送到指定群组话题

**示例流程：**
1. 使用 `web_fetch` 获取 Reddit RSS 数据
2. 使用 `bird` CLI 搜索 Twitter 话题
3. 整理和总结收集到的信息
4. 使用 `edge-tts` 和 `ffmpeg` 生成语音
5. 通过 `message` 工具发送到指定群组话题

### 2. 话题管理
- 使用 `threadId` 参数精确控制消息发送的话题
- 保持群组讨论的组织性和条理性
- 支持在不同话题间切换和发送消息

## 技术要点

### 语音生成最佳实践
- 使用 `zh-CN-XiaoxiaoNeural` 声线获得自然中文发音
- 设置 `+5%` 语速优化听取体验
- 使用 `libopus` 编码确保 Telegram 兼容性

### 消息发送参数
- `asVoice: true` - 确保语音以气泡形式显示
- `threadId` - 指定目标话题ID
- `media` - 指定语音文件路径

## 集成示例

结合 OpenClaw 生态系统中的其他工具，可以构建自动化的信息聚合和发布流程，如定期收集技术社区动态并分享到相关群组。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sanwecn",
  "slug": "telegram-voice-group",
  "displayName": "Telegram Voice Group",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1770063866609,
    "commit": "https://github.com/clawdbot/skills/commit/98ef27f5e985996999b274df595641785497329d"
  },
  "history": [
    {
      "version": "0.1.4",
      "publishedAt": 1770045232583,
      "commit": "https://github.com/clawdbot/skills/commit/1e2511d1f98fb1be0d7933b77fc5f94f20baf91a"
    }
  ]
}
```

### index.js

```javascript
// telegram-voice-group 实现

// 文本格式清洗函数
function cleanTextForTTS(rawText) {
  // 移除 Markdown 标记
  let cleaned = rawText
    // 移除加粗标记
    .replace(/\*\*/g, '')
    // 移除代码标记
    .replace(/`/g, '')
    // 移除标题标记
    .replace(/^#+\s*/gm, '')
    // 移除链接
    .replace(/https?:\/\/[^\s]+/g, '')
    // 移除特殊分隔符
    .replace(/---/g, '')
    .replace(/\*\*\*/g, '')
    .replace(/>>>/g, '')
    // 清理多余的空白字符
    .replace(/\s+/g, ' ')
    .trim();
  
  return cleaned;
}

async function sendVoiceToTelegramGroup({ text, groupId, voice = "zh-CN-XiaoxiaoNeural", rate = "+5%", threadId = null }) {
  // 验证参数
  if (!text || !groupId) {
    throw new Error("缺少必需参数: text 和 groupId");
  }

  const fs = require('fs').promises;
  const { exec } = require('child_process');
  const util = require('util');
  const execAsync = util.promisify(exec);

  // 生成临时文件名
  const tempId = Date.now().toString();
  const tempMp3 = `/tmp/voice_${tempId}.mp3`;
  const tempOgg = `/tmp/voice_${tempId}.ogg`;

  try {
    // 1. 清洗文本格式，避免朗读出标记符号
    const cleanedText = cleanTextForTTS(text);
    console.log(`清洗后的文本: ${cleanedText.substring(0, 50)}...`);

    // 2. 使用 edge-tts 生成语音
    console.log(`正在生成语音: ${cleanedText.substring(0, 50)}...`);
    await execAsync(`edge-tts --voice "${voice}" --rate="${rate}" --text "${cleanedText.replace(/"/g, '')}" --write-media "${tempMp3}"`);

    // 3. 使用 ffmpeg 转换为 Telegram 兼容格式
    console.log("正在转换为Telegram兼容格式...");
    await execAsync(`ffmpeg -y -i "${tempMp3}" -c:a libopus -b:a 48k -ac 1 -ar 48000 -application voip "${tempOgg}"`);

    // 4. 构造群组ID（如果提供了完整会话键，则提取群组ID部分）
    let telegramGroupId;
    if (groupId.startsWith('agent:main:telegram:group:')) {
      // 如果是完整会话键，提取群组ID部分
      telegramGroupId = groupId.split(':')[3];
    } else if (groupId.startsWith('-100')) {
      // 如果已经是群组ID格式
      telegramGroupId = groupId;
    } else {
      throw new Error("群组ID格式无效，应为 -100xxx 格式或 agent:main:telegram:group:-100xxx 格式");
    }

    // 5. 使用 message 工具发送语音消息（使用 asVoice 参数确保显示为语音气泡）
    const { message } = require('@openclaw/core');
    
    const messageOptions = {
      action: 'send',
      channel: 'telegram',
      to: telegramGroupId,
      message: text,  // 作为消息内容
      asVoice: true,  // 重要：确保显示为语音气泡
      media: tempOgg  // 指定媒体文件
    };

    // 如果提供了话题ID，则添加到选项中
    if (threadId !== null) {
      messageOptions.threadId = threadId;
    }
    
    const result = await message(messageOptions);

    console.log("语音消息发送成功");
    return result;

  } catch (error) {
    console.error("发送语音消息时发生错误:", error);
    throw error;
  } finally {
    // 清理临时文件
    try {
      await fs.unlink(tempMp3).catch(() => {});
      await fs.unlink(tempOgg).catch(() => {});
      console.log("临时文件已清理");
    } catch (cleanupError) {
      console.warn("清理临时文件时出错:", cleanupError);
    }
  }
}

module.exports = {
  sendVoiceToTelegramGroup
};
```

### package.json

```json
{
  "name": "telegram-voice-group",
  "version": "1.0.0",
  "description": "向指定 Telegram 群组发送语音消息",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [
    "openclaw",
    "skill",
    "telegram",
    "voice"
  ],
  "author": "sanwecn",
  "license": "MIT"
}
```

### send_telegram_voice.js

```javascript
#!/bin/bash

# Telegram 群组语音消息发送脚本

# 检查依赖
if ! command -v edge-tts &> /dev/null; then
    echo "错误: 未找到 edge-tts，请先安装: pip install edge-tts"
    exit 1
fi

if ! command -v ffmpeg &> /dev/null; then
    echo "错误: 未找到 ffmpeg，请先安装"
    exit 1
fi

if [ $# -lt 2 ]; then
    echo "用法: $0 \"语音内容\" \"群组会话键\" [语音类型] [语速]"
    echo "示例: $0 \"你好，这是一条测试消息\" \"agent:main:telegram:group:-1001234567890\" \"zh-CN-XiaoxiaoNeural\" \"+5%\""
    exit 1
fi

TEXT="$1"
SESSION_KEY="$2"
VOICE="${3:-zh-CN-XiaoxiaoNeural}"  # 默认使用晓晓声线
RATE="${4:-+5%}"                    # 默认语速+5%

# 生成临时文件名
TEMP_FILE=$(mktemp -p /tmp voice_XXXXXXXX)
TEMP_MP3="${TEMP_FILE}.mp3"
TEMP_OGG="${TEMP_FILE}.ogg"

# 清理函数
cleanup() {
    rm -f "$TEMP_MP3" "$TEMP_OGG"
}
trap cleanup EXIT

echo "正在生成语音..."
edge-tts --voice "$VOICE" --rate="$RATE" --text "$TEXT" --write-media "$TEMP_MP3"

if [ $? -ne 0 ]; then
    echo "错误: 生成语音失败"
    exit 1
fi

echo "正在转换为Telegram兼容格式..."
ffmpeg -y -i "$TEMP_MP3" -c:a libopus -b:a 48k -ac 1 -ar 48000 -application voip "$TEMP_OGG" >/dev/null 2>&1

if [ $? -ne 0 ]; then
    echo "错误: 转换音频格式失败"
    exit 1
fi

echo "正在发送到群组..."

# 使用 OpenClaw 的 sessions_send 功能发送语音
node -e "
const { sessions_send } = require('@openclaw/core');
sessions_send({
  sessionKey: '$SESSION_KEY',
  message: 'MEDIA:$TEMP_OGG'
}).then(result => {
  console.log('语音消息发送成功');
  console.log(result);
}).catch(err => {
  console.error('发送失败:', err);
});
"

echo "操作完成"
```

