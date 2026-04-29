---
name: xiaoai-bridge
description: 小米小爱音箱语音指令桥接。截取小爱音箱的语音消息，转换为 AI 助手指令，并通过 TTS 回复。支持触发词过滤、自动去重、后台监听。适用于通过小爱音箱语音控制 OpenClaw 助手、智能家居联动、语音任务执行等场景。
version: 1.0.0
author: OpenClaw Community
tags: [xiaomi, xiaoai, voice, tts, iot, smart-home]
---

# 小爱音箱语音桥接 Skill

通过小米小爱音箱实现 OpenClaw 的语音交互能力。

## 功能特性

✅ **语音指令监听** - 实时轮询小爱音箱的语音消息（小米云端语音识别）  
✅ **智能触发过滤** - 支持触发词前缀（默认"请"），避免误触发  
✅ **TTS 语音回复** - 将 AI 处理结果通过小爱音箱播报  
✅ **消息去重机制** - 自动跟踪时间戳，避免重复处理  
✅ **后台持续运行** - 支持长期监听，稳定可靠  
✅ **多设备支持** - 支持所有小米 IoT 生态的小爱音箱设备

## 工作原理

1. **监听** - 轮询小爱音箱获取语音消息（小米云端语音转文字）
2. **处理** - 将语音消息转换为 AI 助手指令
3. **回复** - 通过小爱音箱 TTS 播报处理结果

## 快速开始

### 1. 安装依赖

```bash
cd skills/xiaoai-bridge/scripts
npm install
```

### 2. 配置环境变量

复制 `.env.example` 并填写配置：

```bash
cp .env.example .env
```

编辑 `.env` 文件：

```bash
MI_USER_ID=1234567890              # 小米账号 ID（纯数字）
MI_PASS_TOKEN=your_pass_token      # 推荐：使用 passToken
# MI_PASSWORD=your_password        # 备选：密码（可能触发安全验证）
MI_DEVICE_ID=小爱音箱Pro            # 设备名称、miotDID 或 MAC 地址
TRIGGER_PREFIX=请                   # 触发词前缀（默认"请"）
POLL_INTERVAL=1000                 # 轮询间隔（毫秒，默认 1000）
```

**获取 passToken**：参考 https://github.com/idootop/migpt-next/issues/4

**查找设备 ID**：运行 `DEBUG=true node scripts/xiaoai-listen.js test` 查看所有设备列表。

### 3. 测试连接

```bash
node scripts/xiaoai-listen.js test
```

预期输出：
```
🔌 正在连接小爱音箱...
✅ 连接成功
```

### 4. 启动监听

后台运行监听服务：

```bash
node scripts/xiaoai-listen.js > xiaoai.log 2>&1 &
```

或���用 OpenClaw 进程管理（推荐）。

## 使用示例

### 示例 1：后台监听 + 消息处理

启动监听进程并解析 JSON 输出：

```javascript
const { exec } = require('child_process');
const listener = exec('node skills/xiaoai-bridge/scripts/xiaoai-listen.js');

listener.stdout.on('data', (data) => {
  const lines = data.toString().split('\n');
  for (const line of lines) {
    if (!line.trim()) continue;
    
    try {
      const msg = JSON.parse(line);
      if (msg.type === 'message') {
        // 处理语音指令
        handleVoiceCommand(msg.text);
      }
    } catch (e) {
      // 非 JSON 的状态日志
      console.log(line);
    }
  }
});

async function handleVoiceCommand(text) {
  // 你的指令处理逻辑
  const response = await processCommand(text);
  
  // 通过 TTS 回复
  await exec(`node skills/xiaoai-bridge/scripts/xiaoai-listen.js speak "${response}"`);
}
```

### 示例 2：直接 TTS 播报

发送文本到小爱音箱：

```bash
node scripts/xiaoai-listen.js speak "任务已完成"
```

代码调用：

```javascript
const { exec } = require('child_process');

function speakViaXiaoAi(text) {
  return new Promise((resolve, reject) => {
    exec(`node skills/xiaoai-bridge/scripts/xiaoai-listen.js speak "${text}"`, 
      (error, stdout, stderr) => {
        if (error) reject(error);
        else resolve();
      }
    );
  });
}

// 使用
await speakViaXiaoAi("你好，任务已完成");
```

### 示例 3：触发词过滤

Skill 自动过滤触发词前缀（默认"请"），只处理符合条件的消息：

```javascript
// 用户说："请帮我查天气" → 处理，text = "帮我查天气"
// 用户说："今天天气怎么样" → 忽略（无触发词）

listener.stdout.on('data', (data) => {
  const lines = data.toString().split('\n');
  for (const line of lines) {
    try {
      const msg = JSON.parse(line);
      if (msg.type === 'message') {
        // msg.text 已自动去除触发词前缀
        console.log(`处理指令: ${msg.text}`);
        handleVoiceCommand(msg.text);
      }
    } catch (e) {}
  }
});
```

自定义触发词（在 `.env` 中配置）：

```bash
TRIGGER_PREFIX=请      # 默认
# TRIGGER_PREFIX=小助手  # 自定义唤醒词
# TRIGGER_PREFIX=       # 空值 = 处理所有消息
```

## 消息格式

监听器输出 JSON 格式消息（仅处理符合触发词的消息）：

```json
{
  "type": "message",
  "text": "查一下天气",
  "originalText": "请查一下天气",
  "timestamp": 1708070400000
}
```

**注意**：`text` 字段已自动去除触发词前缀。如需完整消息，使用 `originalText`。

## API 参考

完整 MiGPT-Next API 文档见 [references/migpt-api.md](references/migpt-api.md)。

### 脚本命令

```bash
# 启动监听（默认）
node scripts/xiaoai-listen.js

# TTS 播报文本
node scripts/xiaoai-listen.js speak "要说的话"

# 测试连接
node scripts/xiaoai-listen.js test
```

### 环境变量

| 变量 | 必需 | 说明 |
|------|------|------|
| `MI_USER_ID` | 是 | 小米账号 ID（纯数字） |
| `MI_PASS_TOKEN` | 是* | passToken（推荐） |
| `MI_PASSWORD` | 是* | 密码（可能触发安全验证） |
| `MI_DEVICE_ID` | 是 | 设备名称、miotDID 或 MAC |
| `TRIGGER_PREFIX` | 否 | 触发词前缀（默认"请"） |
| `POLL_INTERVAL` | 否 | 轮询间隔（毫秒，默认 1000） |
| `DEBUG` | 否 | 调试模式（true/false） |

*`MI_PASS_TOKEN` 或 `MI_PASSWORD` 二选一。

## 故障排查

### 登录失败

**症状**：`❌ 连接失败: 登录失败`

**解决方案**：
1. 使用 `passToken` 替代密码（推荐）
2. 检查 `MI_USER_ID` 是否为纯数字（不是手机号或邮箱）
3. 开启 `DEBUG=true` 查看详细错误信息

### 找不到设备

**症状**：`❌ 找不到设备`

**解决方案**：运行以下命令查看所有设备：

```bash
DEBUG=true node scripts/xiaoai-listen.js test
```

使用设备的 `name`、`miotDID` 或 `mac` 作为 `MI_DEVICE_ID`。

### 收不到消息

**可能原因**：
1. 消息同步延迟（1-2 秒正常）
2. 设备离线或无响应
3. 自上次轮询后无新消息

### 需要验证码

**症状**：`❌ 本次登录需要验证码`

**解决方案**：必须使用 `passToken` 登录。参考 https://github.com/idootop/migpt-next/issues/4

## 最佳实践

1. **使用 passToken** - 比密码更稳定，避免安全验证
2. **轮询间隔** - 1-2 秒最佳（平衡响应速度和 API 负载）
3. **消息去重** - 跟踪已处理的时间戳，避免重复处理
4. **错误处理** - 实现重试逻辑应对网络故障
5. **长文本分段** - 将长回复分句播报，提升 TTS 体验

## 完整集成示例

与 OpenClaw 助手的完整集成：

```javascript
const { exec } = require('child_process');
const path = require('path');

class XiaoAiBridge {
  constructor() {
    this.listener = null;
    this.lastTimestamp = Date.now();
  }

  start(onMessage) {
    const scriptPath = path.join(__dirname, 'skills/xiaoai-bridge/scripts/xiaoai-listen.js');
    this.listener = exec(`node ${scriptPath}`);

    this.listener.stdout.on('data', (data) => {
      const lines = data.toString().split('\n');
      for (const line of lines) {
        if (!line.trim()) continue;
        
        try {
          const msg = JSON.parse(line);
          if (msg.type === 'message' && msg.timestamp > this.lastTimestamp) {
            this.lastTimestamp = msg.timestamp;
            onMessage(msg.text);
          }
        } catch (e) {
          console.log(line); // 状态日志
        }
      }
    });

    this.listener.stderr.on('data', (data) => {
      console.error('XiaoAi Error:', data.toString());
    });
  }

  async speak(text) {
    const scriptPath = path.join(__dirname, 'skills/xiaoai-bridge/scripts/xiaoai-listen.js');
    return new Promise((resolve, reject) => {
      exec(`node ${scriptPath} speak "${text}"`, (error) => {
        if (error) reject(error);
        else resolve();
      });
    });
  }

  stop() {
    if (this.listener) {
      this.listener.kill();
    }
  }
}

// 使用示例
const bridge = new XiaoAiBridge();

bridge.start(async (voiceCommand) => {
  console.log(`收到语音指令: ${voiceCommand}`);
  
  // 用你的 AI 助手处理指令
  const response = await yourAgentProcess(voiceCommand);
  
  // 通过小爱音箱回复
  await bridge.speak(response);
});
```

## 相关资源

- MiGPT-Next 项目：https://github.com/idootop/migpt-next
- passToken 获取教程：https://github.com/idootop/migpt-next/issues/4
- API 完整文档：[references/migpt-api.md](references/migpt-api.md)

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## [Additional Markdown]

### references/migpt-api.md

# MiGPT-Next API 参考

## 核心配置

### 使用 passToken 登录（推荐）

```typescript
const config = {
  speaker: {
    userId: "你的小米账号ID",
    passToken: "你的passToken",
    did: "小爱音箱设备ID",
  }
};
```

### 使用密码登录（可能触发风控）

```typescript
const config = {
  speaker: {
    userId: "你的小米账号ID", 
    password: "你的密码",
    did: "小爱音箱设备ID",
  }
};
```

## 底层 API

### 获取消息

```typescript
import { getMiNA } from "@mi-gpt/miot";

const mina = await getMiNA(config);

// 获取对话历史
const conversations = await mina.getConversations({
  limit: 10,
  timestamp: Date.now()
});

// 返回结构
interface MiConversations {
  records: Array<{
    time: number;        // 时间戳
    query: string;       // 用户说的话
    answers: Array<{
      tts?: { text: string }; // 小爱的回复
    }>;
  }>;
}
```

### TTS 播放

```typescript
// 播放文字
await mina.play({ text: "你好" });

// 播放音频链接
await mina.play({ url: "https://example.com/audio.mp3" });
```

### 音量控制

```typescript
// 获取音量
const volume = await mina.getVolume();

// 设置音量（0-100）
await mina.setVolume(50);
```

### 播放控制

```typescript
await mina.pause();   // 暂停
await mina.resume();  // 继续
await mina.stop();    // 停止
```

## 轮询模式

```typescript
let lastTimestamp = Date.now();

while (true) {
  const conversations = await mina.getConversations({
    limit: 10,
    timestamp: lastTimestamp,
  });

  if (conversations?.records) {
    for (const record of conversations.records) {
      if (record.time > lastTimestamp) {
        console.log(`新消息：${record.query}`);
        lastTimestamp = record.time;
      }
    }
  }

  await new Promise(resolve => setTimeout(resolve, 1000));
}
```

## 环境变量配置

```bash
MI_USER_ID=1234567890
MI_PASS_TOKEN=your_pass_token_here
MI_DEVICE_ID=小爱音箱Pro
```

## 常见问题

### 获取 passToken
访问：https://github.com/idootop/migpt-next/issues/4

### 获取设备 ID
```typescript
const miot = await getMIoT({
  userId: "...",
  passToken: "...",
  did: "任意设备名",
  debug: true  // 会打印所有设备列表
});
```

### 登录失败
- 触发风控：改用 passToken
- 账号错误：userId 是数字，不是手机号
- 设备错误：开启 debug 查看设备列表


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "warm-winter",
  "slug": "xiaoai-bridge",
  "displayName": "xiaoai-bridge",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771217180575,
    "commit": "https://github.com/openclaw/skills/commit/db1379b052bb9f8883487d5cbc36efc0d38863bc"
  },
  "history": []
}
```

### scripts/.mi.json

```json
{"mina":{"deviceId":"android_841fa1ed-e704-41ba-9cec-46c73be38b63","userId":"2277466353","passToken":"V1:pwROAesIuzMBPe5slLSsQlxaobuyZH0R3IgkV3uUgKwmaQ813TVZQtlyHOUwVXYws7jW/RyrdYuZTvyhb8z6LUYP4lwQKIB8ZvqxJEhhLn77i1aKdqFmDW4uHvhBLEX7IXva5tZmXyJlrBjKeQnq6AcJCAagkW4nO6cHa2diDrIEOvvGrGeygboxREgJadGlEDHNuI+yCv++jKKkJHDElD89TZNuykdf/PxsxGxY8RH+t0R6gu2mGG4kC1SJClM1myYL3i2ZxCLtNm1lBm3f1qGLiGTjSX4TuaajKBdr2NtoVsd5Uu8ZJG/F+GhyK73rpodmqEsK+JvfBFuVflf9qQ==","did":"小米AI音箱","debug":false,"pass":{"notificationUrl":"","ssecurity":"6BA2OB0M/LyDEPVEPJWoQA==","code":0,"passToken":"V1:pwROAesIuzMBPe5slLSsQlxaobuyZH0R3IgkV3uUgKwmaQ813TVZQtlyHOUwVXYws7jW/RyrdYuZTvyhb8z6LUYP4lwQKIB8ZvqxJEhhLn77i1aKdqFmDW4uHvhBLEX7IXva5tZmXyJlrBjKeQnq6AcJCAagkW4nO6cHa2diDrIEOvvGrGeygboxREgJadGlEDHNuI+yCv++jKKkJHDElD89TZNuykdf/PxsxGxY8RH+t0R6gu2mGG4kC1SJClM1myYL3i2ZxCLtNm1lBm3f1qGLiGTjSX4TuaajKBdr2NtoVsd5Uu8ZJG/F+GhyK73rpodmqEsK+JvfBFuVflf9qQ==","description":"成功","securityStatus":0,"nonce":"1368501297117629440","userId":"2277466353","cUserId":"FCm4NvW5x0s39m9gT1iI2EhsMPM","result":"ok","psecurity":"E9Wp4Gr9wSqS74efr+l7kw==","miDemo":0,"captchaUrl":null,"location":"https://api2.mina.mi.com/sts?d=android_841fa1ed-e704-41ba-9cec-46c73be38b63&ticket=0&pwd=0&p_ts=1751167651011&fid=0&p_lm=1&p_ur=CN&auth=hJQtOEDuFp2OqeVQ9nAbPd4Nkuye9MkNbGnFTYCCup6%2F31flm%2Fzx1Vn5NLButaAOkCzuvEPZbsv2e07PbIx5mbn6VIEc%2FfyhttDuYjs9gFLeUOKndzYOTuTIEAgpywEvQJhGhxqitNh9IB2wAXqCk7d7zp5s2z%2Bh1qgb%2FHgG3Ws%3D&m=5&_group=DEFAULT&tsl=1&p_ca=0&p_idc=China&nonce=kr1RoTqFDycBwnGQ&_ssign=yft2dJgEcJnlM678icOlitjhJkg%3D","pwd":1,"child":0,"desc":"成功"},"sid":"micoapi","serviceToken":"6a/ouu75f0RMVszZAafclTxKJQk3TyUoD7EuX9ttMpxZIeC0F6mmkUuC36cUTE1ZmqtJ33LO5pHX60AoQ6vqYZTf9MD+j7kRI6jZ74S5+b/1Qb9WYA47pIsN5YPWbDR1fE6jRCVPCk2iXVv7S/qNWSxkaqwhqFUNA8KdJTS4/drqhma6yzOsmTdDCikjl+nNYuTVAwxnHw8TFx8Q/Drv6VF/kwrdYvOYvGSlpCwE2PxK093XDxmUSA1SUNdpxHPo","device":{"deviceID":"a70fa219-0f76-408d-9e68-47d2e0bed20e","serialNumber":"18090/880979176","name":"小米AI音箱","alias":"小米AI音箱","current":false,"presence":"online","address":"42.229.251.156","miotDID":"115373445","hardware":"S12A","romVersion":"1.76.54","romChannel":"release","capabilities":{"content_blacklist":1,"lan_tv_control":1,"night_mode_v2":1,"school_timetable":1,"night_mode":1,"user_nick_name":1,"player_pause_timer":1,"dialog_h5":1,"child_mode_2":1,"dlna":1,"report_times":1,"voice_print":1,"ai_instruction":1,"alarm_volume":1,"classified_alarm":1,"loadmore_v2":1,"mesh":1,"ai_protocol_3_0":1,"voice_print_multidevice":1,"night_mode_detail":1,"child_mode":1,"baby_schedule":1,"tone_setting":1,"earthquake":1,"alarm_repeat_option_v2":1,"xiaomi_voip":1,"nearby_wakeup_cloud":1,"family_voice":1,"bluetooth_option_v2":1,"skill_try":0,"yueyu":1,"yunduantts":1,"mico_current":1,"cp_level":1,"voip_used_time":1},"remoteCtrlType":"","deviceSNProfile":"eyJzaWduYXR1cmUiOiJHQkNlZlpENmJiTjc3Qmw0ZkI1VEsxb29HQkxoR0ZLWTNrUkxNcS9adElDZVZQaVBqQUVvRkNzYk9sN3puYmdCbCtWcTdBM0FpTDBWM3VrNEpRZ1NBQT09Iiwicm9tVmVyc2lvbiI6IjEuNzYuNTQiLCJzaWduIjoiMWY3NjIwZGNjNTA4YWMxNmI0ZGM3MWM2MzExNWM4OTQ5Y2I1MjRjOTFjYjVhZWQ4NGQ0ZTY5Y2UzMzEwYmEyZSIsInNuIjoiMTgwOTAvODgwOTc5MTc2In0=","deviceProfile":"eyJzaWduIjoiNjhmMTZlZjM2MDA5OWZiODM4Njg4MWU0MWQ0M2I4OTZkMGRmNTdiZGEzMTNkNWU3ZTAzZjU2MzhkNTcxMWUwYiIsInNldHRpbmdzX2NhcmQiOiJob21lU291bmQsYWxhcm0sbXVzaWNDb2xsZWN0aW9uLGJsdWV0b290aFNldHRpbmcsdGFsa1JlY29yZCx3aWZpU2V0dGluZyxhZGRNaWNvLGF1ZGlvQ29sbGVjdGlvbixibHVldG9vdGhNZXNoIiwiZGV2aWNlSWQiOiJhNzBmYTIxOS0wZjc2LTQwOGQtOWU2OC00N2QyZTBiZWQyMGUifQ==","brokerEndpoint":" ","brokerIndex":-1,"mac":"50:A0:09:E8:E6:F9","ssid":"","deviceId":"a70fa219-0f76-408d-9e68-47d2e0bed20e"}}}
```

### scripts/package.json

```json
{
  "name": "xiaoai-bridge",
  "version": "1.0.0",
  "description": "XiaoAi speaker voice command bridge for OpenClaw",
  "type": "module",
  "main": "xiaoai-listen.js",
  "dependencies": {
    "@mi-gpt/miot": "^1.2.2",
    "dotenv": "^17.3.1"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/test-fetch.js

```javascript
import { getMiNA } from "@mi-gpt/miot";
import dotenv from "dotenv";

dotenv.config();

const config = {
  userId: process.env.MI_USER_ID,
  passToken: process.env.MI_PASS_TOKEN,
  password: process.env.MI_PASSWORD,
  did: process.env.MI_DEVICE_ID,
  debug: true,
};

const mina = await getMiNA(config);
if (!mina) {
  console.error("登录失败");
  process.exit(1);
}

console.log("\n获取最近对话记录：");
const conversations = await mina.getConversations({ limit: 5 });

if (conversations?.records) {
  console.log(`\n共 ${conversations.records.length} 条记录：\n`);
  for (const record of conversations.records) {
    console.log(`时间: ${new Date(record.time).toLocaleString()}`);
    console.log(`用户: ${record.query}`);
    console.log(`---`);
  }
} else {
  console.log("没有对话记录");
}
```

### scripts/xiaoai-listen.js

```javascript
#!/usr/bin/env node

/**
 * 小爱音箱消息监听服务
 * 轮询获取小爱音箱的语音消息，转换为用户指令
 */

import { getMiNA } from "@mi-gpt/miot";
import dotenv from "dotenv";

// 加载 .env 文件
dotenv.config();

// 配置
const config = {
  userId: process.env.MI_USER_ID,
  passToken: process.env.MI_PASS_TOKEN,
  password: process.env.MI_PASSWORD,
  did: process.env.MI_DEVICE_ID,
  debug: process.env.DEBUG === "true",
};

// 触发条件
const TRIGGER_PREFIX = process.env.TRIGGER_PREFIX || "请";

// 验证配置
if (!config.userId || !config.did) {
  console.error("❌ 缺少必要配置：MI_USER_ID 和 MI_DEVICE_ID");
  process.exit(1);
}

if (!config.passToken && !config.password) {
  console.error("❌ 需要提供 MI_PASS_TOKEN 或 MI_PASSWORD");
  process.exit(1);
}

// 初始化
let mina;
let lastTimestamp = Date.now();
let isRunning = false;

async function init() {
  try {
    console.log("🔌 正在连接小爱音箱...");
    mina = await getMiNA(config);
    
    if (!mina) {
      throw new Error("登录失败");
    }
    
    console.log("✅ 连接成功");
    return true;
  } catch (error) {
    console.error("❌ 连接失败:", error.message);
    return false;
  }
}

async function fetchMessages() {
  try {
    const conversations = await mina.getConversations({
      limit: 10,
      timestamp: lastTimestamp,
    });

    if (!conversations?.records) {
      return [];
    }

    const newMessages = [];
    
    for (const record of conversations.records) {
      if (record.time > lastTimestamp) {
        // 检查是否以触发前缀开头
        if (record.query.startsWith(TRIGGER_PREFIX)) {
          // 移除触发前缀
          const text = record.query.substring(TRIGGER_PREFIX.length).trim();
          
          newMessages.push({
            text: text,
            originalText: record.query,
            timestamp: record.time,
          });
        }
        lastTimestamp = record.time;
      }
    }

    return newMessages;
  } catch (error) {
    console.error("❌ 获取消息失败:", error.message);
    return [];
  }
}

async function speak(text) {
  try {
    await mina.play({ text });
    return true;
  } catch (error) {
    console.error("❌ 播放失败:", error.message);
    return false;
  }
}

async function poll() {
  const messages = await fetchMessages();
  
  for (const msg of messages) {
    // 输出为 JSON 格式，便于 OpenClaw 解析
    console.log(JSON.stringify({
      type: "message",
      text: msg.text,
      originalText: msg.originalText,
      timestamp: msg.timestamp,
    }));
  }
}

async function start() {
  if (isRunning) {
    console.error("❌ 服务已在运行");
    return;
  }

  const connected = await init();
  if (!connected) {
    process.exit(1);
  }

  isRunning = true;
  console.log("🎤 开始监听消息...");

  // 轮询间隔（毫秒）
  const POLL_INTERVAL = parseInt(process.env.POLL_INTERVAL || "1000");

  while (isRunning) {
    await poll();
    await new Promise(resolve => setTimeout(resolve, POLL_INTERVAL));
  }
}

// 处理命令行参数
const command = process.argv[2];

if (command === "speak") {
  // 播放模式：node xiaoai-listen.js speak "要说的话"
  const text = process.argv[3];
  if (!text) {
    console.error("❌ 缺少文本参数");
    process.exit(1);
  }
  
  init().then(async (connected) => {
    if (connected) {
      const success = await speak(text);
      process.exit(success ? 0 : 1);
    } else {
      process.exit(1);
    }
  });
} else if (command === "test") {
  // 测试模式：检查连接
  init().then((connected) => {
    process.exit(connected ? 0 : 1);
  });
} else {
  // 默认：监听模式
  start().catch((error) => {
    console.error("❌ 服务异常:", error);
    process.exit(1);
  });
}

// 优雅退出
process.on("SIGINT", () => {
  console.log("\n👋 停止监听");
  isRunning = false;
  process.exit(0);
});

process.on("SIGTERM", () => {
  isRunning = false;
  process.exit(0);
});
```

