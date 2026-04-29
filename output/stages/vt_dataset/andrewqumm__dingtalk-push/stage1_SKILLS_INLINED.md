# skill: dingtalk-push

发送钉钉群聊机器人消息的技能。

## 触发条件

- 用户请求发送钉钉消息
- 定时任务需要推送通知到钉钉
- 需要集成钉钉群机器人到其他工作流

## 功能

- 发送 Markdown 格式消息到钉钉群
- 支持消息类型（success/warning/error/info）
- 支持 @指定人员和 @所有人
- 支持加签验证（安全）

## 使用方法

### 直接发送消息

在对话中直接使用：

```
发送钉钉消息 "定时任务完成"
发送钉钉 "服务器备份成功" --type success
通知钉钉群 "系统维护通知" --all
```

### 编程调用

```javascript
// 调用 skill 工具
const result = await tools.dingtalk_push({
  message: "定时任务完成",
  type: "success"
});
```

### 命令行调用

```bash
node skills/dingtalk-push/send.js -m "消息内容"
node skills/dingtalk-push/send.js -m "警告" --type warning
node skills/dingtalk-push/send.js -m "错误" --type error --all
```

## 配置

需要设置以下环境变量或配置文件：

- `DINGTALK_WEBHOOK` - 钉钉机器人Webhook地址
- `DINGTALK_SECRET` - 加签密钥（可选）

配置文件位置：`~/.config/dingtalk-push/config.json`

```json
{
  "webhook": "https://oapi.dingtalk.com/robot/send?access_token=xxx",
  "secret": "SEC_xxx"
}
```

## 消息类型

| 类型 | Emoji | 适用场景 |
|------|-------|----------|
| info | ℹ️ | 普通通知 |
| success | ✅ | 成功完成任务 |
| warning | ⚠️ | 警告、需要关注 |
| error | ❌ | 错误、异常 |

## 输出

返回发送结果：

```json
{
  "success": true,
  "messageId": "msg_xxx",
  "timestamp": "2026-02-14T12:00:00Z"
}
```

## 依赖

- Node.js 16+
- axios (已内置在OpenClaw中)

## [Additional Markdown]

### README.md

# DingTalk Push - 钉钉消息推送

发送钉钉群聊机器人消息的技能。

## 功能

- 发送 Markdown 格式消息到钉钉群
- 支持消息类型（success/warning/error/info）
- 支持 @指定人员和 @所有人
- 支持加签验证（安全）
- 可被其他 Skill 导入调用

## 使用方法

### 命令行

```bash
node skills/dingtalk-push/send.js -m "消息内容"
node skills/dingtalk-push/send.js -m "警告" --type warning
node skills/dingtalk-push/send.js -m "错误" --type error --all
```

### 编程调用

```javascript
import { dingtalkPush, dingtalkSuccess, dingtalkWarning } from './skills/dingtalk-push/tool.js';

// 发送消息
await dingtalkPush({ message: "任务完成", type: "success" });

// 快捷方法
await dingtalkSuccess("备份完成");
await dingtalkWarning("CPU使用率高");
await dingtalkError("服务异常");
```

## 配置

### 方式1: 环境变量

```bash
export DINGTALK_WEBHOOK="https://oapi.dingtalk.com/robot/send?access_token=xxx"
export DINGTALK_SECRET="SEC_xxx"
```

### 方式2: 配置文件

复制配置示例并填入你的Webhook：

```bash
cp skills/dingtalk-push/config.example.json ~/.config/dingtalk-push/config.json
```

## 消息类型

| 类型 | Emoji | 适用场景 |
|------|-------|----------|
| info | ℹ️ | 普通通知 |
| success | ✅ | 成功完成任务 |
| warning | ⚠️ | 警告、需要关注 |
| error | ❌ | 错误、异常 |

## 创建钉钉机器人

1. 打开钉钉群 → 群设置 → 智能群助手 → 添加机器人
2. 选择自定义机器人，填写名称
3. 开启"加签"安全设置（推荐）
4. 复制 Webhook 地址和加签密钥

## 依赖

- Node.js 16+


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "andrewqumm",
  "slug": "dingtalk-push",
  "displayName": "DingTalk Push",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771047529248,
    "commit": "https://github.com/openclaw/skills/commit/1cafc5b211c51d2967e22d599ffc3d27178ab725"
  },
  "history": []
}
```

### config.example.json

```json
{
  "webhook": "https://oapi.dingtalk.com/robot/send?access_token=YOUR_TOKEN_HERE",
  "secret": "YOUR_SECRET_HERE"
}
```

### send.js

```javascript
#!/usr/bin/env node

/**
 * 钉钉群聊机器人消息推送 - Skill 核心模块
 * 
 * 可独立运行，也被 skill 系统调用
 */

import crypto from 'crypto';
import https from 'https';
import http from 'http';
import { URL } from 'url';
import fs from 'fs';
import path from 'path';
import os from 'os';

// ===== 配置管理 =====
function loadConfig() {
  // 默认配置
  const defaultConfig = {
    webhook: process.env.DINGTALK_WEBHOOK || '',
    secret: process.env.DINGTALK_SECRET || ''
  };

  // 尝试从配置文件加载
  const configPaths = [
    path.join(os.homedir(), '.config', 'dingtalk-push', 'config.json'),
    path.join(process.cwd(), '.dingtalk-push.json'),
    path.join(__dirname, 'config.json')
  ];

  for (const configPath of configPaths) {
    try {
      if (fs.existsSync(configPath)) {
        const fileConfig = JSON.parse(fs.readFileSync(configPath, 'utf-8'));
        return { ...defaultConfig, ...fileConfig };
      }
    } catch (e) {
      // 忽略配置文件错误
    }
  }

  return defaultConfig;
}

// 生成签名
function generateSign(secret, timestamp) {
  const signStr = `${timestamp}\n${secret}`;
  const hmac = crypto.createHmac('sha256', secret);
  hmac.update(signStr);
  return encodeURIComponent(hmac.digest('base64'));
}

// 发送消息
export async function sendDingTalkMessage(options = {}) {
  const config = loadConfig();
  
  if (!config.webhook) {
    throw new Error('请配置 DINGTALK_WEBHOOK 环境变量或配置文件');
  }

  const {
    message = 'Hello from DingTalk!',
    title = '通知',
    type = 'info',
    atMobiles = [],
    isAtAll = false
  } = options;

  // 根据类型获取emoji
  const emojis = { info: 'ℹ️', success: '✅', warning: '⚠️', error: '❌' };
  const emoji = emojis[type] || 'ℹ️';
  
  // 格式化时间
  const time = new Date().toLocaleString('zh-CN', { timeZone: 'Asia/Shanghai' });
  
  // 构建Markdown消息
  const markdownText = `### ${emoji} ${title}\n\n${message}\n\n> ⏰ ${time}`;

  // 构建请求URL
  let url = config.webhook;
  
  // 如果有加签密钥，生成签名
  if (config.secret) {
    const timestamp = Date.now();
    const sign = generateSign(config.secret, timestamp);
    const separator = url.includes('?') ? '&' : '?';
    url = `${url}${separator}timestamp=${timestamp}&sign=${sign}`;
  }

  // 解析URL
  const urlObj = new URL(url);
  const isHttps = urlObj.protocol === 'https:';
  const lib = isHttps ? https : http;

  // 构建消息体
  const msgData = {
    msgtype: 'markdown',
    markdown: {
      title: `${emoji} ${title}`,
      text: markdownText
    }
  };

  // 添加@设置
  if (atMobiles.length > 0) {
    msgData.at = { atMobiles, isAtAll: false };
  } else if (isAtAll) {
    msgData.at = { isAtAll: true };
  }

  // 发送请求
  return new Promise((resolve, reject) => {
    const postData = JSON.stringify(msgData);

    const req = lib.request({
      hostname: urlObj.hostname,
      port: urlObj.port || (isHttps ? 443 : 80),
      path: urlObj.pathname + urlObj.search,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(postData)
      }
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          const result = JSON.parse(data);
          if (result.errcode === 0) {
            resolve({
              success: true,
              messageId: result.msg_id,
              timestamp: new Date().toISOString()
            });
          } else {
            reject(new Error(`钉钉API错误: ${result.errmsg}`));
          }
        } catch (e) {
          reject(e);
        }
      });
    });

    req.on('error', reject);
    req.write(postData);
    req.end();
  });
}

// ===== CLI 入口 =====
function parseArgs() {
  const args = process.argv.slice(2);
  const config = {
    message: '',
    title: '',
    type: 'info',
    atMobiles: [],
    isAtAll: false
  };

  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    switch (arg) {
      case '-m':
      case '--message':
        config.message = args[++i];
        break;
      case '-t':
      case '--title':
        config.title = args[++i];
        break;
      case '--type':
        config.type = args[++i];
        break;
      case '--at':
        config.atMobiles = args[++i].split(',');
        break;
      case '--all':
        config.isAtAll = true;
        break;
      case '-h':
      case '--help':
        console.log(`
钉钉群聊机器人消息推送

用法: node send.js [选项]

选项:
  -m, --message <text>  消息内容
  -t, --title <text>   消息标题
  --type <type>        消息类型 (info/success/warning/error)
  --at <phones>        @指定人员手机号
  --all                @所有人
  -h, --help           帮助
`);
        process.exit(0);
    }
  }

  return config;
}

// 主函数
async function main() {
  const args = parseArgs();
  
  if (!args.message) {
    // 测试模式
    console.log('📤 发送测试消息...');
  }

  try {
    const result = await sendDingTalkMessage({
      message: args.message || '🧪 钉钉推送技能测试成功！',
      title: args.title || '测试通知',
      type: args.type,
      atMobiles: args.atMobiles,
      isAtAll: args.isAtAll
    });
    
    console.log('✅ 发送成功!');
    console.log(JSON.stringify(result, null, 2));
  } catch (error) {
    console.error('❌ 发送失败:', error.message);
    process.exit(1);
  }
}

// 如果直接运行
if (import.meta.url === `file://${process.argv[1]}`) {
  main();
}

export default { sendDingTalkMessage };
```

### tool.js

```javascript
/**
 * 钉钉推送工具 - 可被其他 Skill 导入使用
 * 
 * 用法:
 *   import { dingtalkPush } from './skills/dingtalk-push/tool.js';
 *   
 *   await dingtalkPush({ message: "任务完成", type: "success" });
 */

import { sendDingTalkMessage } from './send.js';

/**
 * 发送钉钉消息的便捷函数
 * @param {Object} options - 消息选项
 * @param {string} options.message - 消息内容
 * @param {string} [options.title] - 标题
 * @param {string} [options.type='info'] - 类型: info/success/warning/error
 * @param {string[]} [options.atMobiles] - @手机号列表
 * @param {boolean} [options.isAtAll=false] - @所有人
 * @returns {Promise<Object>}
 */
export async function dingtalkPush(options) {
  return sendDingTalkMessage(options);
}

/**
 * 发送成功消息
 */
export async function dingtalkSuccess(message, title = '成功') {
  return sendDingTalkMessage({ message, title, type: 'success' });
}

/**
 * 发送警告消息
 */
export async function dingtalkWarning(message, title = '警告') {
  return sendDingTalkMessage({ message, title, type: 'warning' });
}

/**
 * 发送错误消息
 */
export async function dingtalkError(message, title = '错误') {
  return sendDingTalkMessage({ message, title, type: 'error' });
}

/**
 * 发送普通通知
 */
export async function dingtalkNotify(message, title = '通知') {
  return sendDingTalkMessage({ message, title, type: 'info' });
}

export default {
  dingtalkPush,
  dingtalkSuccess,
  dingtalkWarning,
  dingtalkError,
  dingtalkNotify
};
```

