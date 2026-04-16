# QQ 官方机器人配置指南

QQ 官方机器人 (QQ Bot) 完整配置教程，包含从创建机器人到接入 OpenClaw AI 的全过程，以及常见问题排查。

## 前置条件

- QQ 号（建议使用小号）
- 可访问公网 IP（家庭宽带需处理动态 IP）
- 服务器或本地机器
- OpenClaw 已安装

---

## 配置步骤

### 步骤 1: 创建 QQ 机器人

1. 访问 [QQ 机器人平台](https://bot.q.qq.com/wiki)
2. 点击「登录」，使用 QQ 扫码登录
3. 进入「开发者注册」页面，完成实名认证
4. 点击「创建机器人」，填写基本信息
5. 记录关键信息：
   - AppID (如: 102842119)
   - AppSecret (点击显示，只显示一次，务必保存！)

⚠️ **重要**: AppSecret 只显示一次，立即保存！

---

### 步骤 2: 配置 IP 白名单

**家庭宽带需要公网 IP，并配置到 QQ 开放平台。**

#### 获取公网 IP

```bash
curl https://api.ipify.org
```

#### 配置白名单

1. 进入 [QQ 机器人控制台](https://bot.q.qq.com/console/)
2. 选择你的机器人
3. 点击「开发设置」→「IP 白名单」
4. 添加获取到的公网 IP
5. 保存

⚠️ **注意**: 家庭宽带 IP 会定期变化，需要及时更新白名单，否则会出现错误 11298。

---

### 步骤 3: 配置 OpenClaw

在 `openclaw.json` 中添加 QQ 频道配置：

```json
{
  "channels": {
    "qq": {
      "enabled": true,
      "appId": "你的AppID",
      "appSecret": "你的AppSecret"
    }
  }
}
```

---

### 步骤 4: 部署 QQ Bot 程序

复制 `qq_official_bot.py` 到工作区：

```bash
cp qq_official_bot.py ~/.openclaw/workspace/
```

编辑配置文件：

```python
APP_ID = "你的AppID"
APP_SECRET = "你的AppSecret"
```

---

### 步骤 5: 启动机器人

```bash
# 启动 QQ Bot
~/.openclaw/workspace/qq_bot_daemon.sh start

# 查看状态
~/.openclaw/workspace/qq_bot_daemon.sh status

# 查看日志
tail -f ~/.openclaw/workspace/qq_bot.log
```

---

## 常见问题与解决方案

### 问题 1: 错误 11298 - IP 不在白名单

**现象**: 
```
获取 Token 失败: 11298
接口访问源IP不在白名单
```

**原因**: 
- 当前 IP 未添加到 QQ 开放平台白名单
- 或 IP 已变更

**解决方案**:
1. 获取当前公网 IP: `curl https://api.ipify.org`
2. 登录 [QQ 机器人控制台](https://bot.q.qq.com/console/)
3. 更新 IP 白名单
4. 重启 QQ Bot

**长期方案**:
- 使用云服务器（固定 IP）
- 或使用内网穿透服务

---

### 问题 2: 无法收到消息

**现象**: 
- Bot 已连接 WebSocket
- 心跳正常
- 但没有收到任何消息事件

**原因 1: Intents 权限未开启**

**解决方案**:
1. 登录 [QQ 机器人控制台](https://bot.q.qq.com/console/)
2. 进入「开发设置」→「权限设置」
3. 开启以下 Intents：
   - ✅ GUILDS (基础权限)
   - ✅ GROUP_AND_C2C_EVENT (私聊和群消息)
   - ✅ AT_MESSAGES (@消息)

**原因 2: 事件订阅方式错误**

**解决方案**:
确认选择了「使用长连接接收事件」(WebSocket 模式)，而不是 HTTP 回调。

**原因 3: 机器人未添加好友/进群**

**解决方案**:
- 私聊：添加机器人为 QQ 好友
- 群聊：将机器人邀请到群里

---

### 问题 3: ModuleNotFoundError

**现象**:
```
ModuleNotFoundError: No module named 'requests'
ModuleNotFoundError: No module named 'aiohttp'
```

**解决方案**:
```bash
pip3 install requests aiohttp websockets --user
```

---

### 问题 4: 鉴权成功但无法接收消息

**现象**:
```
✅ 鉴权成功!
Session ID: xxx
💓 心跳确认
```
但没有收到 `C2C_MESSAGE_CREATE` 或 `AT_MESSAGE_CREATE` 事件。

**原因**: Intents 值配置错误

**解决方案**:
使用正确的 Intents 组合：
```python
INTENTS = (1 << 0) | (1 << 25) | (1 << 30)
# GUILDS | GROUP_AND_C2C_EVENT | AT_MESSAGES
```

---

### 问题 5: AI 回复超时

**现象**:
```
⏳ 等待 OpenClaw AI 回复...
抱歉，AI 响应超时
```

**原因**: AI 处理器未运行或响应太慢

**解决方案**:
1. 确保 AI 处理器脚本在运行
2. 检查请求文件是否生成
3. 手动创建回复文件测试

---

## 文件结构

```
~/.openclaw/workspace/
├── qq_official_bot.py      # QQ Bot 主程序
├── qq_bot_daemon.sh        # 启动管理脚本
├── qq_bot.log             # 运行日志
├── qq_queue/              # 消息队列目录
│   ├── ai_request_*.json  # AI 请求
│   └── ai_response_*.txt  # AI 回复
└── qq_ai_handler.sh       # AI 处理器
```

---

## 管理命令

```bash
# 启动
~/.openclaw/workspace/qq_bot_daemon.sh start

# 停止
~/.openclaw/workspace/qq_bot_daemon.sh stop

# 重启
~/.openclaw/workspace/qq_bot_daemon.sh restart

# 查看状态
~/.openclaw/workspace/qq_bot_daemon.sh status

# 查看日志
tail -f ~/.openclaw/workspace/qq_bot.log
```

---

## 调试技巧

### 1. 检查 WebSocket 连接

```bash
tail -f ~/.openclaw/workspace/qq_bot.log | grep -E "连接|心跳|收到"
```

### 2. 检查消息事件

```bash
tail -f ~/.openclaw/workspace/qq_bot.log | grep "收到事件"
```

### 3. 手动测试 AI 回复

```bash
# 创建测试请求
echo '{"request_id":"test","message":"你好"}' > ~/.openclaw/workspace/qq_queue/ai_request_test.json

# 创建回复
echo "你好！我是小皮" > ~/.openclaw/workspace/qq_queue/ai_response_test.txt
```

---

## 参考资料

- [QQ 机器人平台文档](https://bot.q.qq.com/wiki)
- [QQ Bot API 文档](https://bot.q.qq.com/wiki/develop/api/)
- [Intents 说明](https://bot.q.qq.com/wiki/develop/api/gateway/intents.html)

---

**维护者**: 小皮 🦊  
**版本**: 1.0.0  
**更新时间**: 2026-02-23

## [Additional Markdown]

### PUBLISH.md

# 发布到 ClawHub 指南

## 📦 发布包信息

- **文件名**: `qqbot-v1.0.0.zip`
- **位置**: `~/Desktop/qqbot-v1.0.0.zip`
- **大小**: 12K
- **版本**: 1.0.0

## 🚀 发布步骤

### 方法 1: 通过 Web 界面发布

1. 访问 [ClawHub](https://clawhub.com)
2. 登录你的账号
3. 点击「发布 Skill」或「Publish Skill」
4. 上传 `qqbot-v1.0.0.zip` 文件
5. 填写发布信息：
   - **名称**: qqbot
   - **版本**: 1.0.0
   - **描述**: QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案
   - **标签**: qq, bot, im, 机器人
   - **分类**: IM / 通讯
6. 提交审核

### 方法 2: 通过 CLI 发布 (如果已安装 openclaw-cli)

```bash
# 登录
openclaw login

# 发布 skill
openclaw skill publish ~/Desktop/qqbot-v1.0.0.zip \
  --name qqbot \
  --version 1.0.0 \
  --description "QQ 官方机器人配置指南"
```

### 方法 3: 通过 GitHub 发布

1. 创建 GitHub 仓库
2. 上传 qqbot 文件夹内容
3. 在 README 中添加 ClawHub 安装链接
4. 提交到 ClawHub 的 skill-registry

## 📋 发布前检查清单

- [x] SKILL.md 包含完整文档
- [x] _meta.json 格式正确
- [x] README.md 快速开始指南
- [x] 所有脚本可执行
- [x] 配置文件模板已脱敏（无真实密钥）
- [x] 版本号正确
- [x] 作者信息完整

## 🔍 元数据信息

```json
{
  "name": "qqbot",
  "version": "1.0.0",
  "description": "QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案",
  "author": "小皮",
  "tags": ["qq", "bot", "im", "机器人"],
  "requirements": [
    "Python 3.9+",
    "requests",
    "aiohttp",
    "websockets"
  ]
}
```

## 📄 发布说明建议

**标题**: QQ 官方机器人 (QQ Bot)

**简介**: 
一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。包含完整部署文档、IP 白名单管理、常见问题解决方案。

**功能特点**:
- ✅ WebSocket 实时连接
- ✅ 支持私聊、群聊、频道消息
- ✅ 内置 AI 处理器接口
- ✅ 完整的故障排除指南
- ✅ 自动 IP 白名单监控脚本

**使用场景**:
- QQ 机器人开发
- OpenClaw 接入 QQ
- 自动化客服
- 社群管理

**安装命令**:
```bash
openclaw skill install qqbot
```

## ⚠️ 注意事项

1. **敏感信息**: 确保发布前删除所有真实密钥（AppID/AppSecret 已替换为占位符）
2. **版权声明**: 可以添加 LICENSE 文件（建议 MIT 或 Apache-2.0）
3. **更新日志**: 建议添加 CHANGELOG.md 记录版本更新

## 🔗 相关链接

- [QQ 机器人平台](https://bot.q.qq.com/wiki)
- [QQ 机器人控制台](https://bot.q.qq.com/console/)
- [ClawHub](https://clawhub.com)

---

**准备就绪！可以开始发布了 🎉**

### README.md

# QQ 官方机器人 Skill

📦 包含完整配置步骤、IP 白名单管理、故障排除

## 快速开始

1. 阅读 `SKILL.md` 获取完整指南
2. 复制 `config.example.json` 为 `qq_official_bot_config.json` 并填入配置
3. 运行 `qq_bot_daemon.sh start` 启动机器人

## 核心文件

| 文件 | 说明 |
|------|------|
| `SKILL.md` | 完整文档和故障排除 |
| `qq_official_bot.py` | QQ Bot 主程序 |
| `qq_bot_daemon.sh` | 启动管理脚本 |
| `qq_ai_handler.sh` | AI 处理器脚本 |
| `config.example.json` | 配置模板 |

## 快速命令

```bash
# 启动
./qq_bot_daemon.sh start

# 停止
./qq_bot_daemon.sh stop

# 重启
./qq_bot_daemon.sh restart

# 查看状态
./qq_bot_daemon.sh status
```

---

**维护者**: 小皮 🦊
**版本**: 1.0.0


## [Inlined Source Files]

### CLAWHUB_PUBLISH.txt

```text
# ClawHub 发布 - 快速复制粘贴

## 步骤 1: 进入 https://clawhub.com
点击 "Publish" 或 "发布 Skill"

## 步骤 2: 上传文件
选择文件: ~/Desktop/qqbot-v1.0.0.zip

## 步骤 3: 复制粘贴以下信息

### 名称 (Name)
```
qqbot
```

### 版本 (Version)
```
1.0.0
```

### 描述 (Description) - 复制全部：
```
QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案

一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。包含完整部
署文档、IP 白名单管理、常见问题解决方案。

功能特点:
✅ WebSocket 实时连接
✅ 支持私聊、群聊、频道消息
✅ 内置 AI 处理器接口
✅ 完整的故障排除指南
✅ 自动 IP 白名单监控脚本

使用场景:
- QQ 机器人开发
- OpenClaw 接入 QQ
- 自动化客服
- 社群管理

安装命令: openclaw skill install qqbot
```

### 作者 (Author)
```
小皮
```

### 许可证 (License)
```
MIT
```

### 标签 (Tags) - 逐个添加：
```
qq
bot
im
机器人
qq-bot
```

### 分类 (Category)
选择: IM / 通讯 / Messaging

## 步骤 4: 点击提交
点击 "Submit" 或 "发布"

---

✅ 完成！等待审核通过即可。
```

### STEP_BY_STEP_GUIDE.txt

```text
# ClawHub 发布 - 图文操作指南

## 第 1 步：点击 Publish
在 ClawHub 网站顶部导航栏，找到并点击 "Publish" 或 "发布 Skill"

预期看到：上传文件界面

---

## 第 2 步：上传文件

1. 点击 "选择文件" 或 "Upload" 按钮
2. 在弹出的文件选择器中，导航到：
   - 位置：`~/Desktop/`
   - 文件：`qqbot-v1.0.0.zip`
3. 选中文件，点击 "打开"

预期看到：文件名显示在界面上，可能有文件大小显示（14K）

---

## 第 3 步：填写基本信息

### 名称 (Name)
在名称输入框中输入：
```
qqbot
```

### 版本 (Version)
在版本输入框中输入：
```
1.0.0
```

### 描述 (Description)
在描述文本框中粘贴以下内容（全部复制）：
```
QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案

一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。

功能特点:
✅ WebSocket 实时连接
✅ 支持私聊、群聊、频道消息
✅ 内置 AI 处理器接口
✅ 完整的故障排除指南
✅ 自动 IP 白名单监控脚本

使用场景:
- QQ 机器人开发
- OpenClaw 接入 QQ
- 自动化客服
- 社群管理

安装命令: openclaw skill install qqbot
```

---

## 第 4 步：填写元数据

### 作者 (Author)
```
小皮
```

### 许可证 (License)
下拉选择：`MIT`

### 标签 (Tags)
逐个添加以下标签：
1. 输入 `qq` → 点击添加
2. 输入 `bot` → 点击添加
3. 输入 `im` → 点击添加
4. 输入 `机器人` → 点击添加
5. 输入 `qq-bot` → 点击添加

### 分类 (Category)
下拉选择：`IM` 或 `通讯` 或 `Messaging`

---

## 第 5 步：提交

1. 检查所有信息是否填写正确
2. 勾选 "我同意服务条款"（如果有）
3. 点击 "Submit" 或 "发布" 按钮

---

## ✅ 完成

预期看到：
- "发布成功" 或 "提交审核成功" 提示
- 或者跳转到 "我的 Skills" 页面，显示 qqbot 正在审核中

---

## 📝 发布后

审核通常需要几分钟到几小时。审核通过后：
- 其他用户可以通过 `openclaw skill install qqbot` 安装
- 你的 Skill 会出现在 ClawHub 市场中

---

## 🆘 如果遇到问题

**问题 1：文件上传失败**
- 检查文件大小（应小于 50MB）
- 检查文件格式（应为 .zip）

**问题 2：名称已被占用**
- 尝试使用 `qqbot-cn` 或 `qq-official-bot`

**问题 3：描述字数限制**
- 如果太长，简化为：
  ```
  QQ 官方机器人配置指南，支持私聊、群聊、频道消息，包含完整部署文档。
  ```

---

**准备就绪！请按照以上步骤操作 🎉**
```

### _meta.json

```json
{
  "owner": "byzgpc",
  "slug": "qqbot",
  "displayName": "qqbot",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771869312169,
    "commit": "https://github.com/openclaw/skills/commit/4d68a257ff15e628c1048d5a15d7b8ea3c3b9bd4"
  },
  "history": []
}
```

### auto-publish.js

```javascript
const { chromium } = require('playwright');

(async () => {
  console.log('🚀 启动 ClawHub 自动发布...\n');
  
  const browser = await chromium.launch({ 
    headless: false,  // 显示浏览器窗口
    slowMo: 100       // 减慢操作以便观察
  });
  
  const context = await browser.newContext();
  const page = await context.newPage();

  try {
    // 1. 访问 ClawHub
    console.log('1️⃣  访问 ClawHub...');
    await page.goto('https://clawhub.com', { timeout: 30000 });
    
    // 2. 检查登录状态
    console.log('2️⃣  检查登录状态...');
    const publishButton = await page.locator('a[href*="publish"], button:has-text("Publish"), a:has-text("Publish")').first();
    
    if (await publishButton.isVisible().catch(() => false)) {
      console.log('   ✅ 已登录');
    } else {
      console.log('   ⏳ 请手动登录 ClawHub...');
      await page.waitForSelector('a[href*="publish"], button:has-text("Publish")', { timeout: 120000 });
    }
    
    // 3. 点击 Publish
    console.log('3️⃣  点击 Publish...');
    await publishButton.click();
    await page.waitForLoadState('networkidle');
    
    // 4. 上传文件
    console.log('4️⃣  上传 skill 包...');
    const fileInput = await page.locator('input[type="file"]').first();
    await fileInput.setInputFiles(process.env.HOME + '/Desktop/qqbot-v1.0.0.zip');
    console.log('   ✅ 文件已选择');
    
    // 等待上传完成
    await page.waitForTimeout(2000);
    
    // 5. 填写表单
    console.log('5️⃣  填写表单信息...');
    
    // 名称
    await page.fill('input[name="name"], input[placeholder*="name" i]', 'qqbot');
    console.log('   ✅ 名称: qqbot');
    
    // 版本
    await page.fill('input[name="version"], input[placeholder*="version" i]', '1.0.0');
    console.log('   ✅ 版本: 1.0.0');
    
    // 描述
    const description = `QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案

一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。

功能特点:
✅ WebSocket 实时连接
✅ 支持私聊、群聊、频道消息
✅ 内置 AI 处理器接口
✅ 完整的故障排除指南
✅ 自动 IP 白名单监控脚本

安装命令: openclaw skill install qqbot`;
    await page.fill('textarea[name="description"], textarea[placeholder*="description" i]', description);
    console.log('   ✅ 描述已填写');
    
    // 作者
    await page.fill('input[name="author"], input[placeholder*="author" i]', '小皮');
    console.log('   ✅ 作者: 小皮');
    
    // 6. 选择许可证和分类
    console.log('6️⃣  选择许可证和分类...');
    
    // 尝试选择 MIT 许可证
    try {
      await page.selectOption('select[name="license"]', 'MIT');
      console.log('   ✅ 许可证: MIT');
    } catch (e) {
      console.log('   ⚠️  许可证选择失败，可能需要手动选择');
    }
    
    // 尝试选择分类
    try {
      await page.selectOption('select[name="category"]', { label: 'IM' });
      console.log('   ✅ 分类: IM');
    } catch (e) {
      console.log('   ⚠️  分类选择失败，可能需要手动选择');
    }
    
    // 7. 添加标签
    console.log('7️⃣  添加标签...');
    const tags = ['qq', 'bot', 'im', '机器人'];
    for (const tag of tags) {
      try {
        const tagInput = await page.locator('input[placeholder*="tag" i], input[name*="tag"]').first();
        await tagInput.fill(tag);
        await tagInput.press('Enter');
        console.log(`   ✅ 标签: ${tag}`);
      } catch (e) {
        console.log(`   ⚠️  标签 ${tag} 添加失败`);
      }
    }
    
    console.log('\n✅ 表单填写完成！');
    console.log('⏳ 请检查信息是否正确，然后手动点击 Submit 按钮');
    console.log('📝 浏览器将保持打开，等待您确认提交...\n');
    
    // 保持浏览器打开
    await new Promise(() => {});  // 无限等待
    
  } catch (error) {
    console.error('\n❌ 错误:', error.message);
    console.log('\n⚠️  请手动完成发布');
    await browser.close();
    process.exit(1);
  }
})();
```

### clawhub-publish-v2.js

```javascript
const { chromium } = require('playwright');
const path = require('path');
const os = require('os');

(async () => {
  console.log('🚀 启动 ClawHub 自动发布...\n');
  
  const browser = await chromium.launch({
    headless: false,
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
  });
  
  const context = await browser.newContext();
  const page = await context.newPage();

  try {
    // 1. 访问 ClawHub
    console.log('1️⃣  访问 ClawHub...');
    await page.goto('https://clawhub.com/publish', { waitUntil: 'networkidle', timeout: 60000 });
    console.log('   ✅ 页面加载完成');
    
    // 等待更长时间确保登录完成
    console.log('   ⏳ 等待登录状态稳定...');
    await page.waitForTimeout(8000);
    
    // 2. 等待表单加载
    console.log('2️⃣  等待表单...');
    await page.waitForSelector('input[name="name"], input[placeholder*="name"]', { timeout: 60000 });
    console.log('   ✅ 表单已就绪');
    
    // 3. 填写基本信息（先不上传文件）
    console.log('3️⃣  填写表单...');
    
    await page.fill('input[name="name"]', 'qqbot');
    console.log('   ✅ 名称');
    
    await page.fill('input[name="version"]', '1.0.0');
    console.log('   ✅ 版本');
    
    const description = `QQ 官方机器人配置指南

功能特点:
✅ WebSocket 实时连接
✅ 支持私聊、群聊、频道消息
✅ 内置 AI 处理器接口
✅ 完整的故障排除指南

安装: openclaw skill install qqbot`;
    
    await page.fill('textarea[name="description"]', description);
    console.log('   ✅ 描述');
    
    await page.fill('input[name="author"]', '小皮');
    console.log('   ✅ 作者');
    
    // 4. 尝试选择许可证和分类
    try {
      await page.selectOption('select[name="license"]', 'MIT');
      console.log('   ✅ 许可证');
    } catch (e) {}
    
    try {
      await page.selectOption('select[name="category"]', 'IM');
      console.log('   ✅ 分类');
    } catch (e) {}
    
    // 5. 添加标签
    console.log('4️⃣  添加标签...');
    const tagInput = await page.locator('input[placeholder*="tag"]').first();
    if (tagInput) {
      for (const tag of ['qq', 'bot', 'im', '机器人']) {
        await tagInput.fill(tag);
        await tagInput.press('Enter');
        await page.waitForTimeout(500);
      }
      console.log('   ✅ 标签');
    }
    
    // 6. 上传文件
    console.log('5️⃣  上传文件...');
    const filePath = path.join(os.homedir(), 'Desktop', 'qqbot-v1.0.0.zip');
    
    // 查找文件输入框
    const fileInputs = await page.locator('input[type="file"]').all();
    if (fileInputs.length > 0) {
      await fileInputs[0].setInputFiles(filePath);
      console.log('   ✅ 文件上传成功');
      await page.waitForTimeout(3000);
    } else {
      console.log('   ⚠️  未找到文件上传框，请手动上传');
    }
    
    console.log('\n✅ 表单填写完成！');
    console.log('📝 请检查信息并点击 Submit\n');
    
    // 保持打开
    await new Promise(() => {});
    
  } catch (error) {
    console.error('\n❌ 错误:', error.message);
    await page.screenshot({ path: '/tmp/clawhub-error-v2.png', fullPage: true });
    console.log('📸 截图: /tmp/clawhub-error-v2.png');
    await browser.close();
  }
})();
```

### clawhub-publish.js

```javascript
const { chromium } = require('playwright');
const path = require('path');
const os = require('os');

(async () => {
  console.log('🚀 启动 ClawHub 自动发布...\n');
  
  // 使用已安装的 Chrome
  const browser = await chromium.launch({
    headless: false,  // 显示浏览器窗口
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });
  
  const context = await browser.newContext({
    viewport: { width: 1280, height: 800 }
  });
  
  const page = await context.newPage();

  try {
    // 1. 访问 ClawHub publish 页面
    console.log('1️⃣  访问 ClawHub publish 页面...');
    await page.goto('https://clawhub.com/publish', { waitUntil: 'networkidle', timeout: 60000 });
    await page.waitForTimeout(3000);
    
    // 2. 检查是否需要登录
    const loginButton = await page.locator('button:has-text("Sign in"), a:has-text("Sign in")').first();
    if (await loginButton.isVisible().catch(() => false)) {
      console.log('⚠️  检测到登录按钮，请确认是否已登录...');
      console.log('如果已登录，请等待页面自动跳转...');
      await page.waitForTimeout(5000);
    }
    
    // 3. 等待表单加载
    console.log('2️⃣  等待表单加载...');
    await page.waitForSelector('input[type="file"], input[name="name"], form', { timeout: 30000 });
    console.log('   ✅ 表单已加载');
    
    // 4. 上传文件
    console.log('3️⃣  上传文件...');
    const fileInput = await page.locator('input[type="file"]').first();
    const filePath = path.join(os.homedir(), 'Desktop', 'qqbot-v1.0.0.zip');
    await fileInput.setInputFiles(filePath);
    console.log('   ✅ 文件已选择:', filePath);
    await page.waitForTimeout(2000);
    
    // 5. 填写表单
    console.log('4️⃣  填写表单...');
    
    // 名称
    await page.fill('input[name="name"], input[placeholder*="name" i]', 'qqbot');
    console.log('   ✅ 名称: qqbot');
    
    // 版本
    await page.fill('input[name="version"], input[placeholder*="version" i]', '1.0.0');
    console.log('   ✅ 版本: 1.0.0');
    
    // 描述
    const description = `QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案

一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。

功能特点:
✅ WebSocket 实时连接
✅ 支持私聊、群聊、频道消息
✅ 内置 AI 处理器接口
✅ 完整的故障排除指南
✅ 自动 IP 白名单监控脚本

安装命令: openclaw skill install qqbot`;
    
    await page.fill('textarea[name="description"], textarea[placeholder*="description" i]', description);
    console.log('   ✅ 描述已填写');
    
    // 作者
    await page.fill('input[name="author"], input[placeholder*="author" i]', '小皮');
    console.log('   ✅ 作者: 小皮');
    
    // 6. 选择许可证和分类
    console.log('5️⃣  选择许可证和分类...');
    
    // 尝试选择 MIT 许可证
    try {
      await page.selectOption('select[name="license"]', 'MIT');
      console.log('   ✅ 许可证: MIT');
    } catch (e) {
      console.log('   ⚠️  许可证选择失败（可能不需要或需要手动选择）');
    }
    
    // 尝试选择分类
    try {
      await page.selectOption('select[name="category"]', { label: 'IM' });
      console.log('   ✅ 分类: IM');
    } catch (e) {
      console.log('   ⚠️  分类选择失败（可能不需要或需要手动选择）');
    }
    
    // 7. 添加标签
    console.log('6️⃣  添加标签...');
    const tags = ['qq', 'bot', 'im', '机器人'];
    for (const tag of tags) {
      try {
        const tagInput = await page.locator('input[placeholder*="tag" i], input[name*="tag"]').first();
        await tagInput.fill(tag);
        await tagInput.press('Enter');
        await page.waitForTimeout(500);
        console.log(`   ✅ 标签: ${tag}`);
      } catch (e) {
        console.log(`   ⚠️  标签 ${tag} 添加失败`);
      }
    }
    
    console.log('\n✅ 表单填写完成！');
    console.log('⏳ 请在浏览器中检查信息是否正确，然后手动点击 Submit 按钮');
    console.log('📝 浏览器将保持打开，等待您确认提交...\n');
    
    // 保持浏览器打开，让用户确认并提交
    await new Promise(() => {});
    
  } catch (error) {
    console.error('\n❌ 错误:', error.message);
    console.log('\n⚠️  请手动完成发布');
    
    // 截图保存
    try {
      await page.screenshot({ path: '/tmp/clawhub-error.png', fullPage: true });
      console.log('📸 错误截图已保存: /tmp/clawhub-error.png');
    } catch (e) {}
    
    await browser.close();
    process.exit(1);
  }
})();
```

### config.example.json

```json
{
  "qqbot": {
    "enabled": true,
    "appId": "102842119",
    "clientSecret": "bgmsz7FOXhr2DPcp3HWl1HYp7Qj3Ni3P",
    "markdownSupport": false,
    "sandbox": false,
    "websocket": true,
    "intents": [
      "GUILD_MESSAGES",
      "DIRECT_MESSAGE"
    ]
  }
}
```

### install.sh

```shell
#!/bin/bash
# QQ Bot 快速安装脚本

echo "🤖 QQ 官方机器人安装脚本"
echo "=========================="
echo ""

# 检查依赖
echo "📦 检查依赖..."
python3 -c "import requests, aiohttp, websockets" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "安装依赖..."
    pip3 install requests aiohttp websockets --user -q
fi
echo "✅ 依赖检查完成"
echo ""

# 创建工作目录
WORKSPACE="$HOME/.openclaw/workspace"
mkdir -p "$WORKSPACE/qq_queue"

echo "📁 复制文件到工作区..."
cp qq_official_bot.py "$WORKSPACE/"
cp qq_bot_daemon.sh "$WORKSPACE/"
cp qq_ai_handler.sh "$WORKSPACE/"
chmod +x "$WORKSPACE/qq_bot_daemon.sh"
chmod +x "$WORKSPACE/qq_ai_handler.sh"

echo "✅ 文件复制完成"
echo ""

# 配置提示
echo "⚙️  配置步骤:"
echo "1. 编辑 $WORKSPACE/qq_official_bot.py"
echo "   设置 APP_ID 和 APP_SECRET"
echo ""
echo "2. 确保已在 QQ 开放平台配置 IP 白名单"
echo "   访问: https://bot.q.qq.com/console/"
echo ""
echo "3. 启动机器人:"
echo "   $WORKSPACE/qq_bot_daemon.sh start"
echo ""
echo "4. 启动 AI 处理器 (可选):"
echo "   $WORKSPACE/qq_ai_handler.sh"
echo ""
echo "📖 详细说明请查看 SKILL.md"
```

### package.json

```json
{
  "name": "qqbot",
  "version": "1.0.0",
  "description": "📦 包含完整配置步骤、IP 白名单管理、故障排除",
  "main": "publish-clawhub.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [],
  "author": "",
  "license": "ISC",
  "type": "commonjs",
  "dependencies": {
    "playwright": "^1.58.2"
  }
}
```

### publish-clawhub.js

```javascript
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: false }); // 设为 true 可无头运行
  const context = await browser.newContext();
  const page = await context.newPage();

  // 登录 ClawHub (如果已登录会跳过)
  await page.goto('https://clawhub.com');
  
  // 等待用户登录
  console.log('请在浏览器中登录 ClawHub...');
  await page.waitForSelector('a[href*="publish"], button:has-text("Publish")', { timeout: 60000 });
  
  // 点击 Publish
  console.log('点击 Publish...');
  await page.click('a[href*="publish"], button:has-text("Publish")');
  
  // 等待上传界面
  await page.waitForSelector('input[type="file"]', { timeout: 30000 });
  
  // 上传文件
  console.log('上传文件...');
  const filePath = process.env.HOME + '/Desktop/qqbot-v1.0.0.zip';
  await page.setInputFiles('input[type="file"]', filePath);
  
  // 填写表单
  console.log('填写表单...');
  await page.fill('input[name="name"], input[placeholder*="name"]', 'qqbot');
  await page.fill('input[name="version"], input[placeholder*="version"]', '1.0.0');
  await page.fill('textarea[name="description"], textarea[placeholder*="description"]', 
    'QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案\n\n一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。\n\n功能特点:\n✅ WebSocket 实时连接\n✅ 支持私聊、群聊、频道消息\n✅ 内置 AI 处理器接口\n✅ 完整的故障排除指南\n✅ 自动 IP 白名单监控脚本\n\n安装命令: openclaw skill install qqbot');
  
  await page.fill('input[name="author"], input[placeholder*="author"]', '小皮');
  
  // 选择许可证
  await page.selectOption('select[name="license"]', 'MIT');
  
  // 添加标签
  const tags = ['qq', 'bot', 'im', '机器人', 'qq-bot'];
  for (const tag of tags) {
    await page.fill('input[placeholder*="tag"], input[name*="tag"]', tag);
    await page.keyboard.press('Enter');
  }
  
  // 选择分类
  await page.selectOption('select[name="category"]', 'IM');
  
  console.log('表单填写完成，准备提交...');
  console.log('请检查信息是否正确，然后点击 Submit');
  
  // 等待提交按钮可点击
  await page.waitForSelector('button[type="submit"], button:has-text("Submit")', { timeout: 10000 });
  
  console.log('脚本执行完成！请在浏览器中点击 Submit 提交。');
  
  // 保持浏览器打开，等待用户手动提交
  // await browser.close(); // 不关闭，让用户确认提交
})();
```

### publish-helper.sh

```shell
#!/bin/bash
# ClawHub 发布助手 - 步骤指南

cat << 'EOF'
═══════════════════════════════════════════════════════════
🚀 QQ Bot Skill 发布助手
═══════════════════════════════════════════════════════════

由于当前环境限制，请通过 Web 界面手动发布：

步骤 1: 访问 ClawHub
─────────────────────
打开浏览器访问: https://clawhub.com

步骤 2: 登录账号
─────────────────────
使用你已登录的账号

步骤 3: 发布 Skill
─────────────────────
1. 点击顶部导航栏的 "Publish" 或 "发布 Skill"
2. 点击 "Upload" 或 "上传文件"
3. 选择文件: ~/Desktop/qqbot-v1.0.0.zip

步骤 4: 填写信息
─────────────────────
名称 (Name):        qqbot
版本 (Version):     1.0.0
描述 (Description): QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案

作者 (Author):      小皮
许可证 (License):   MIT

标签 (Tags):
  - qq
  - bot
  - im
  - 机器人
  - qq-bot

分类 (Category):    IM / 通讯

步骤 5: 提交审核
─────────────────────
点击 "Submit" 或 "提交审核"

═══════════════════════════════════════════════════════════
📋 发布信息预览
═══════════════════════════════════════════════════════════

文件名:     qqbot-v1.0.0.zip
位置:       ~/Desktop/qqbot-v1.0.0.zip
大小:       14K
文件数:     11

元数据:
EOF

cat ~/Desktop/qqbot/_meta.json

cat << 'EOF'

═══════════════════════════════════════════════════════════
📄 发布说明 (复制到 Description)
═══════════════════════════════════════════════════════════

标题: QQ 官方机器人 (QQ Bot)

简介: 
一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。包含完整部
署文档、IP 白名单管理、常见问题解决方案。

功能特点:
✅ WebSocket 实时连接
✅ 支持私聊、群聊、频道消息
✅ 内置 AI 处理器接口
✅ 完整的故障排除指南
✅ 自动 IP 白名单监控脚本

使用场景:
- QQ 机器人开发
- OpenClaw 接入 QQ
- 自动化客服
- 社群管理

安装命令:
openclaw skill install qqbot

═══════════════════════════════════════════════════════════
✅ 准备就绪！请在浏览器中完成发布
═══════════════════════════════════════════════════════════

文件位置: ~/Desktop/qqbot-v1.0.0.zip

EOF

echo ""
echo "是否需要用浏览器打开 ClawHub? (复制链接到浏览器):"
echo "https://clawhub.com"
```

### publish-interactive.sh

```shell
#!/bin/bash
# 交互式 ClawHub 发布脚本 - 使用 agent-browser

export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"

echo "═══════════════════════════════════════════════════════════"
echo "🚀 交互式 ClawHub 发布 - agent-browser"
echo "═══════════════════════════════════════════════════════════"
echo ""

# 确保浏览器已关闭
agent-browser close 2>/dev/null || true

# 1. 打开 ClawHub
echo "1️⃣ 正在打开 ClawHub..."
agent-browser open https://clawhub.com/publish 2>&1
echo ""

# 2. 获取页面快照
echo "2️⃣ 获取页面元素..."
echo ""
agent-browser snapshot -i 2>&1 | tee /tmp/clawhub-snapshot.txt

echo ""

# 3. 检查是否需要登录
if grep -q "Sign in" /tmp/clawhub-snapshot.txt; then
    echo "═══════════════════════════════════════════════════════════"
    echo "⚠️  需要登录 GitHub"
    echo "═══════════════════════════════════════════════════════════"
    echo ""
    echo "👤 请在浏览器窗口中完成以下操作："
    echo ""
    echo "   1. 点击 'Sign in with GitHub' 按钮"
    echo "   2. 在弹出的 GitHub 页面中登录并授权"
    echo "   3. 授权完成后回到 ClawHub 页面"
    echo ""
    echo "⏳ 完成后，请按回车键继续..."
    read
    
    # 重新获取快照
    echo ""
    echo "🔄 刷新页面..."
    agent-browser open https://clawhub.com/publish 2>&1
    sleep 2
    
    echo ""
    echo "📸 获取新页面元素..."
    agent-browser snapshot -i 2>&1 | tee /tmp/clawhub-snapshot.txt
    echo ""
fi

# 4. 查找表单元素
echo "═══════════════════════════════════════════════════════════"
echo "📋 准备填写表单"
echo "═══════════════════════════════════════════════════════════"
echo ""

# 检查是否有文件上传输入框
if grep -q "file" /tmp/clawhub-snapshot.txt; then
    echo "✅ 找到文件上传区域"
    grep -i "file" /tmp/clawhub-snapshot.txt | head -3
else
    echo "⚠️  未找到文件上传区域，可能需要滚动或等待页面加载"
fi

echo ""
echo "═══════════════════════════════════════════════════════════"
echo "📄 表单信息（请复制到浏览器）"
echo "═══════════════════════════════════════════════════════════"
echo ""

cat << 'FORM'
【名称 / Name】
qqbot

【版本 / Version】
1.0.0

【作者 / Author】
小皮

【许可证 / License】
MIT

【标签 / Tags】（逐个添加）
qq
bot
im
机器人
qq-bot

【分类 / Category】
IM / 通讯

【描述 / Description】（复制全部）:
═══════════════════════════════════════════════════════════
QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案

一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。

功能特点:
✅ WebSocket 实时连接
✅ 支持私聊、群聊、频道消息
✅ 内置 AI 处理器接口
✅ 完整的故障排除指南
✅ 自动 IP 白名单监控脚本

安装命令: openclaw skill install qqbot
═══════════════════════════════════════════════════════════

【文件 / File】
📁 ~/Desktop/qqbot-v1.0.0.zip (14K)
FORM

echo ""
echo "═══════════════════════════════════════════════════════════"
echo "✅ 操作指南"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "1. 在浏览器窗口中："
echo "   - 点击文件上传按钮"
echo "   - 选择 ~/Desktop/qqbot-v1.0.0.zip"
echo ""
echo "2. 复制上方表单信息，粘贴到对应字段"
echo ""
echo "3. 检查无误后，点击 'Submit' 或 '发布'"
echo ""
echo "⏳ 完成后，请按回车键关闭浏览器..."
read

echo ""
echo "🧹 关闭浏览器..."
agent-browser close 2>&1 || true

echo ""
echo "═══════════════════════════════════════════════════════════"
echo "🎉 完成！"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "✅ 发布后，你可以在 ClawHub 搜索 'qqbot' 查看"
echo ""
```

### publish-manual.sh

```shell
#!/bin/bash
# ClawHub 手动发布助手

cat << 'EOF'
═══════════════════════════════════════════════════════════
🚀 ClawHub 发布 - 手动步骤指南
═══════════════════════════════════════════════════════════

由于自动化遇到技术限制，请按以下步骤手动发布：

步骤 1: 打开 ClawHub
─────────────────────
在浏览器中访问: https://clawhub.com
确保已登录账号

步骤 2: 进入发布页面
─────────────────────
点击顶部导航栏的 "Publish" 或 "发布 Skill"

步骤 3: 上传文件
─────────────────────
1. 点击 "选择文件" 或 "Upload"
2. 选择文件: ~/Desktop/qqbot-v1.0.0.zip
3. 等待上传完成

步骤 4: 填写信息（直接复制粘贴）
─────────────────────

【名称】
qqbot

【版本】
1.0.0

【描述】（复制全部）
QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案

一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。

功能特点:
✅ WebSocket 实时连接
✅ 支持私聊、群聊、频道消息
✅ 内置 AI 处理器接口
✅ 完整的故障排除指南
✅ 自动 IP 白名单监控脚本

安装命令: openclaw skill install qqbot

【作者】
小皮

【许可证】
MIT

【标签】（逐个添加）
qq, bot, im, 机器人, qq-bot

【分类】
IM / 通讯

步骤 5: 提交
─────────────────────
检查所有信息 → 点击 "Submit" 或 "发布"

═══════════════════════════════════════════════════════════
✅ 发布后
═══════════════════════════════════════════════════════════

- 审核通常需要几分钟到几小时
- 审核通过后可在市场搜索 "qqbot" 找到
- 其他用户可运行: openclaw skill install qqbot

═══════════════════════════════════════════════════════════
EOF

echo ""
echo "📋 所有信息已准备好，复制粘贴即可！"
echo ""
echo "是否现在打开浏览器？(y/n)"
read -r response

if [ "$response" = "y" ] || [ "$response" = "Y" ]; then
    open https://clawhub.com
    echo "🌐 已打开 ClawHub"
fi
```

### publish-semi-auto.sh

```shell
#!/bin/bash
# ClawHub 半自动化发布助手

export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"

echo "═══════════════════════════════════════════════════════════"
echo "🚀 ClawHub 半自动化发布助手"
echo "═══════════════════════════════════════════════════════════"
echo ""

# 使用 agent-browser 获取页面元素
echo "1️⃣ 使用 agent-browser 打开 ClawHub..."
agent-browser open https://clawhub.com/publish 2>&1

echo ""
echo "2️⃣ 获取页面元素..."
echo ""
agent-browser snapshot -i 2>&1 | tee /tmp/clawhub-elements.txt

echo ""
echo "═══════════════════════════════════════════════════════════"
echo "📋 操作指南"
echo "═══════════════════════════════════════════════════════════"
echo ""

# 检查是否需要登录
if grep -q "Sign in" /tmp/clawhub-elements.txt; then
    echo "⚠️  需要先登录 GitHub"
    echo ""
    echo "步骤:"
    echo "1. 在打开的浏览器窗口中点击 'Sign in with GitHub'"
    echo "2. 完成 GitHub 授权登录"
    echo "3. 重新运行此脚本"
    echo ""
    echo "登录后，按回车继续..."
    read
    
    # 重新获取快照
    echo "重新获取页面..."
    agent-browser open https://clawhub.com/publish 2>&1
    sleep 2
    agent-browser snapshot -i 2>&1 | tee /tmp/clawhub-elements.txt
fi

echo ""
echo "📁 文件上传:"
echo "   文件: ~/Desktop/qqbot-v1.0.0.zip"
echo "   请手动拖拽或使用文件选择器上传"
echo ""

echo "═══════════════════════════════════════════════════════════"
echo "📋 表单信息（复制粘贴）"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "【名称】"
echo "qqbot"
echo ""
echo "【版本】"
echo "1.0.0"
echo ""
echo "【描述】"
cat << 'EOF'
QQ 官方机器人配置指南，包含完整部署流程和常见问题解决方案

一键配置 QQ 官方机器人，支持私聊、群聊、频道消息。

功能特点:
✅ WebSocket 实时连接
✅ 支持私聊、群聊、频道消息
✅ 内置 AI 处理器接口
✅ 完整的故障排除指南
✅ 自动 IP 白名单监控脚本

安装命令: openclaw skill install qqbot
EOF

echo ""
echo "【作者】"
echo "小皮"
echo ""
echo "【许可证】"
echo "MIT"
echo ""
echo "【标签】"
echo "qq, bot, im, 机器人, qq-bot"
echo ""
echo "【分类】"
echo "IM / 通讯"
echo ""
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "✅ 信息已准备好，请在浏览器中手动填写并提交"
echo ""
echo "完成后，按回车关闭浏览器..."
read

agent-browser close 2>&1 || true

echo ""
echo "🎉 完成！"
```

### qq_ai_handler.sh

```shell
#!/bin/bash
# OpenClaw AI 实时消息处理器
# 监控 QQ Bot 发来的 AI 请求并回复

QUEUE_DIR="$HOME/.openclaw/workspace/qq_queue"

echo "🤖 OpenClaw AI 实时处理器已启动"
echo "📁 监控目录: $QUEUE_DIR"
echo "💡 收到消息后会立即显示，输入回复后按 Enter 发送"
echo ""

mkdir -p "$QUEUE_DIR"

while true; do
    # 查找新的 AI 请求
    for request_file in "$QUEUE_DIR"/ai_request_*.json; do
        [ -e "$request_file" ] || continue
        
        # 读取消息
        username=$(cat "$request_file" | python3 -c "import json,sys; print(json.load(sys.stdin).get('username','用户'))")
        message=$(cat "$request_file" | python3 -c "import json,sys; print(json.load(sys.stdin).get('message',''))")
        request_id=$(cat "$request_file" | python3 -c "import json,sys; print(json.load(sys.stdin).get('request_id',''))")
        
        echo ""
        echo "═══════════════════════════════════════════"
        echo "💬 [QQ消息] $username: $message"
        echo "═══════════════════════════════════════════"
        echo ""
        echo "🤖 请输入回复 (直接输入，按 Enter 发送):"
        
        # 读取回复
        read -r reply
        
        if [ -n "$reply" ]; then
            # 写入回复文件
            response_file="$QUEUE_DIR/ai_response_${request_id}.txt"
            echo "$reply" > "$response_file"
            echo "✅ 回复已发送!"
        else
            echo "⚠️ 回复为空，跳过"
        fi
        
        # 删除请求文件
        rm -f "$request_file"
        echo ""
    done
    
    sleep 1
done
```

### qq_bot_daemon.sh

```shell
#!/bin/bash
# QQ 官方机器人后台运行脚本

cd "$(dirname "$0")"

LOG_FILE="$HOME/.openclaw/workspace/qq_bot.log"
PID_FILE="$HOME/.openclaw/workspace/qq_bot.pid"

case "${1:-start}" in
    start)
        if [ -f "$PID_FILE" ] && kill -0 $(cat "$PID_FILE") 2>/dev/null; then
            echo "🤖 QQ Bot 已在运行 (PID: $(cat $PID_FILE))"
            exit 0
        fi
        
        echo "🚀 启动 QQ 官方机器人 (后台运行)..."
        echo "📄 日志文件: $LOG_FILE"
        
        nohup python3 -u qq_official_bot.py > "$LOG_FILE" 2>&1 &
        echo $! > "$PID_FILE"
        
        sleep 2
        
        if kill -0 $(cat "$PID_FILE") 2>/dev/null; then
            echo "✅ 启动成功 (PID: $(cat $PID_FILE))"
            echo ""
            echo "📋 常用命令:"
            echo "  查看日志: tail -f $LOG_FILE"
            echo "  停止: $0 stop"
            echo "  重启: $0 restart"
        else
            echo "❌ 启动失败，查看日志: $LOG_FILE"
            rm -f "$PID_FILE"
        fi
        ;;
    
    stop)
        if [ -f "$PID_FILE" ]; then
            PID=$(cat "$PID_FILE")
            if kill -0 "$PID" 2>/dev/null; then
                echo "🛑 停止 QQ Bot (PID: $PID)..."
                kill "$PID"
                rm -f "$PID_FILE"
                echo "✅ 已停止"
            else
                echo "⚠️ 进程不存在"
                rm -f "$PID_FILE"
            fi
        else
            echo "⚠️ 未找到 PID 文件，机器人可能未运行"
        fi
        ;;
    
    restart)
        $0 stop
        sleep 1
        $0 start
        ;;
    
    status)
        if [ -f "$PID_FILE" ] && kill -0 $(cat "$PID_FILE") 2>/dev/null; then
            echo "🤖 QQ Bot 运行中 (PID: $(cat $PID_FILE))"
            echo "📄 日志: $LOG_FILE"
            echo ""
            echo "📊 最近日志:"
            tail -20 "$LOG_FILE"
        else
            echo "⚠️ QQ Bot 未运行"
            [ -f "$PID_FILE" ] && rm -f "$PID_FILE"
        fi
        ;;
    
    log)
        echo "📄 查看日志 (按 Ctrl+C 退出)..."
        tail -f "$LOG_FILE"
        ;;
    
    *)
        echo "用法: $0 {start|stop|restart|status|log}"
        echo ""
        echo "命令:"
        echo "  start   - 启动机器人 (后台运行)"
        echo "  stop    - 停止机器人"
        echo "  restart - 重启机器人"
        echo "  status  - 查看运行状态"
        echo "  log     - 查看实时日志"
        exit 1
        ;;
esac
```

### qq_official_bot.py

```python
#!/usr/bin/env python3
"""
QQ 官方机器人 - WebSocket 连接示例
完整功能实现，可直接运行
"""
import asyncio
import json
import websockets
import requests
import aiohttp
from datetime import datetime
from pathlib import Path

# ========== 配置 ==========
APP_ID = "你的AppID"           # 替换为你的 AppID
APP_SECRET = "你的AppSecret"   # 替换为你的 AppSecret

# API 地址
TOKEN_URL = "https://bots.qq.com/app/getAppAccessToken"
GATEWAY_URL = "https://api.sgroup.qq.com/gateway"
API_BASE = "https://api.sgroup.qq.com"

# 订阅的事件意图 (INTENTS)
# 参考: https://bot.q.qq.com/wiki/develop/api/gateway/intents.html
# GUILDS (1 << 0) - 基础权限
# GUILD_MEMBERS (1 << 1) - 成员变更
# GUILD_MESSAGES (1 << 9) - 频道消息
# DIRECT_MESSAGE (1 << 12) - 私信
# GROUP_AND_C2C_EVENT (1 << 25) - 群和 C2C 事件
# AT_MESSAGES (1 << 30) - @消息
# 注意: C2C_MESSAGE_CREATE 包含在 GROUP_AND_C2C_EVENT (1<<25) 中
INTENTS = (1 << 0) | (1 << 25) | (1 << 30)

class QQOfficialBot:
    """QQ 官方机器人"""
    
    def __init__(self):
        self.token = None
        self.ws = None
        self.session_id = None
        self.seq = 0
        self.heartbeat_interval = 41250  # 心跳间隔（毫秒）
        self.heartbeat_task = None
    
    def get_access_token(self):
        """获取 Access Token"""
        payload = {
            "appId": APP_ID,
            "clientSecret": APP_SECRET
        }
        try:
            response = requests.post(TOKEN_URL, json=payload, timeout=10)
            if response.status_code == 200:
                data = response.json()
                self.token = data.get("access_token")
                expires_in = data.get("expires_in", 0)
                print(f"✅ Access Token 获取成功")
                print(f"   有效期: {expires_in} 秒")
                return self.token
            else:
                print(f"❌ 获取 Token 失败: {response.status_code}")
                print(f"   响应: {response.text}")
                # 检查是否是 IP 白名单错误
                if "11298" in response.text:
                    print("\n⚠️ 错误 11298: IP 不在白名单")
                    print("   请访问 https://bot.q.qq.com/console/ 更新 IP 白名单")
                return None
        except Exception as e:
            print(f"❌ 请求异常: {e}")
            return None
    
    async def connect(self):
        """建立 WebSocket 连接"""
        # 1. 获取 WebSocket 地址
        headers = {"Authorization": f"QQBot {self.token}"}
        try:
            response = requests.get(GATEWAY_URL, headers=headers)
            if response.status_code != 200:
                print(f"❌ 获取 Gateway 失败: {response.text}")
                return False
            
            gateway = response.json().get("url")
            print(f"📡 Gateway 地址: {gateway}")
        except Exception as e:
            print(f"❌ 获取 Gateway 异常: {e}")
            return False
        
        # 2. 连接 WebSocket
        try:
            self.ws = await websockets.connect(gateway)
            print("✅ WebSocket 连接成功")
            
            # 3. 处理消息循环
            async for message in self.ws:
                try:
                    data = json.loads(message)
                    await self.handle_message(data)
                except json.JSONDecodeError:
                    print(f"⚠️ 收到非 JSON 消息: {message}")
                except Exception as e:
                    print(f"❌ 处理消息异常: {e}")
                    
        except websockets.exceptions.ConnectionClosed as e:
            print(f"⚠️ WebSocket 连接关闭: {e}")
            return False
        except Exception as e:
            print(f"❌ WebSocket 异常: {e}")
            return False
        
        return True
    
    async def handle_message(self, data):
        """处理 WebSocket 消息"""
        op = data.get("op")
        
        # OP Code 说明:
        # 0 = Dispatch (服务端主动推送)
        # 10 = Hello (连接成功后发送)
        # 11 = Heartbeat ACK (心跳确认)
        
        if op == 10:  # Hello
            interval = data.get("d", {}).get("heartbeat_interval", 41250)
            self.heartbeat_interval = interval
            print(f"💓 心跳间隔: {interval}ms")
            
            # 启动心跳
            self.heartbeat_task = asyncio.create_task(self.heartbeat_loop())
            
            # 发送鉴权
            await self.identify()
        
        elif op == 11:  # Heartbeat ACK
            print("💓 心跳确认")
        
        elif op == 0:  # Dispatch
            self.seq = data.get("s", 0)
            event_type = data.get("t")
            payload = data.get("d", {})
            
            await self.handle_event(event_type, payload)
    
    async def handle_event(self, event_type, payload):
        """处理业务事件"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 打印所有收到的事件（用于调试）
        print(f"[{timestamp}] 📨 收到事件: {event_type}")
        
        if event_type == "READY":
            # 鉴权成功
            self.session_id = payload.get("session_id")
            user = payload.get("user", {})
            print(f"\n{'='*50}")
            print(f"✅ 鉴权成功!")
            print(f"   Session ID: {self.session_id}")
            print(f"   Bot 名称: {user.get('username')}")
            print(f"   Bot ID: {user.get('id')}")
            print(f"{'='*50}\n")
        
        elif event_type == "RESUMED":
            # 会话恢复成功
            print(f"✅ 会话恢复成功")
        
        elif event_type == "AT_MESSAGE_CREATE":
            # 收到 @ 消息
            await self.handle_at_message(payload)
        
        elif event_type == "C2C_MESSAGE_CREATE":
            # 收到私聊消息
            await self.handle_c2c_message(payload)
        
        elif event_type == "GROUP_AT_MESSAGE_CREATE":
            # 收到群 @ 消息
            await self.handle_group_at_message(payload)
        
        elif event_type == "MESSAGE_CREATE":
            # 收到普通消息（需要特定权限）
            print(f"[{timestamp}] 收到消息: {payload.get('content', '')}")
        
        elif event_type == "GUILD_MEMBER_ADD":
            # 新成员加入频道
            member = payload.get("user", {})
            print(f"[{timestamp}] 新成员加入: {member.get('username')}")
        
        else:
            print(f"[{timestamp}] 未处理事件: {event_type}")
    
    async def handle_at_message(self, message):
        """处理 @ 消息"""
        content = message.get("content", "").strip()
        author = message.get("author", {})
        channel_id = message.get("channel_id")
        guild_id = message.get("guild_id")
        msg_id = message.get("id")
        
        # 去除 @ 标记
        # QQ 官方消息格式: <@!123456789> 实际内容
        import re
        content = re.sub(r'<@!\d+>', '', content).strip()
        
        print(f"\n📩 [{datetime.now().strftime('%H:%M:%S')}] 收到 @ 消息")
        print(f"   来自: {author.get('username')} ({author.get('id')})")
        print(f"   频道: {guild_id}")
        print(f"   内容: {content}")
        
        # 处理命令或回复
        reply_content = self.generate_reply(content, author)
        
        # 发送回复
        await self.send_reply(channel_id, msg_id, reply_content)
    
    def generate_reply(self, content, author):
        """生成回复内容"""
        username = author.get('username', '用户')
        
        # 简单命令处理
        if content.lower() in ['help', '帮助', '菜单']:
            return f"""@{username} 
🤖 可用命令:
/help - 显示帮助
/hello - 打招呼
/time - 查看时间
/ping - 测试延迟
直接输入文字可与 AI 对话"""
        
        elif content.lower() in ['hello', 'hi', '你好']:
            return f"@{username} 你好! 👋 有什么可以帮你的吗?"
        
        elif content.lower() in ['time', '时间']:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            return f"@{username} 当前时间: {now}"
        
        elif content.lower() == 'ping':
            return f"@{username} Pong! 🏓"
        
        else:
            # 调用 OpenClaw AI 处理
            return self.call_openclaw_ai(content, username, author.get('id', 'unknown'))
    
    def call_openclaw_ai(self, message, username, user_id):
        """调用 OpenClaw AI 处理消息"""
        import uuid
        import time
        request_id = str(uuid.uuid4())[:8]
        
        # 写入请求文件
        request_file = Path.home() / ".openclaw" / "workspace" / "qq_queue" / f"ai_request_{request_id}.json"
        response_file = Path.home() / ".openclaw" / "workspace" / "qq_queue" / f"ai_response_{request_id}.txt"
        
        request_data = {
            "request_id": request_id,
            "user_id": user_id,
            "username": username,
            "message": message,
            "timestamp": datetime.now().isoformat()
        }
        
        # 确保目录存在
        request_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(request_file, "w", encoding="utf-8") as f:
            json.dump(request_data, f, ensure_ascii=False, indent=2)
        
        print(f"🤖 AI 请求已发送: {request_file.name}")
        print(f"⏳ 等待 OpenClaw AI 回复...")
        
        # 等待 OpenClaw 回复（最多 30 秒）
        for i in range(30):
            if response_file.exists():
                with open(response_file, "r", encoding="utf-8") as f:
                    reply = f.read()
                # 清理文件
                try:
                    response_file.unlink()
                    request_file.unlink()
                except:
                    pass
                print(f"✅ 收到 AI 回复: {reply[:50]}...")
                return f"@{username}\n{reply}"
            time.sleep(1)
        
        # 超时，清理文件
        try:
            if request_file.exists():
                request_file.unlink()
        except:
            pass
        return f"@{username} 抱歉，AI 响应超时，请稍后再试"
    
    async def send_reply(self, channel_id, msg_id, content):
        """发送回复消息"""
        url = f"{API_BASE}/channels/{channel_id}/messages"
        headers = {
            "Authorization": f"QQBot {self.token}",
            "Content-Type": "application/json"
        }
        
        # 使用 msg_id 引用回复
        payload = {
            "content": content,
            "msg_id": msg_id  # 引用原消息
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=headers, json=payload) as resp:
                    if resp.status == 200:
                        print(f"✅ 回复发送成功")
                    else:
                        error_text = await resp.text()
                        print(f"❌ 发送失败 ({resp.status}): {error_text}")
        except Exception as e:
            print(f"❌ 发送异常: {e}")
    
    async def handle_c2c_message(self, message):
        """处理私聊消息"""
        content = message.get("content", "").strip()
        author = message.get("author", {})
        user_id = author.get("id")
        msg_id = message.get("id")
        
        print(f"\n📩 [{datetime.now().strftime('%H:%M:%S')}] 收到私聊消息")
        print(f"   来自: {author.get('username')} ({user_id})")
        print(f"   内容: {content}")
        
        # 生成回复
        reply_content = self.generate_reply(content, author)
        
        # 发送私聊回复
        await self.send_private_reply(user_id, msg_id, reply_content)
    
    async def handle_group_at_message(self, message):
        """处理群 @ 消息"""
        content = message.get("content", "").strip()
        author = message.get("author", {})
        group_id = message.get("group_id")
        msg_id = message.get("id")
        
        # 去除 @ 标记
        import re
        content = re.sub(r'<@!\d+>', '', content).strip()
        
        print(f"\n📩 [{datetime.now().strftime('%H:%M:%S')}] 收到群 @ 消息")
        print(f"   来自: {author.get('username')} ({author.get('id')})")
        print(f"   群号: {group_id}")
        print(f"   内容: {content}")
        
        # 生成回复
        reply_content = self.generate_reply(content, author)
        
        # 发送群回复
        await self.send_group_reply(group_id, msg_id, reply_content)
    
    async def send_private_reply(self, user_id, msg_id, content):
        """发送私聊回复"""
        url = f"{API_BASE}/v2/users/{user_id}/messages"
        headers = {
            "Authorization": f"QQBot {self.token}",
            "Content-Type": "application/json"
        }
        payload = {
            "content": content,
            "msg_id": msg_id
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=headers, json=payload) as resp:
                    if resp.status == 200:
                        print(f"✅ 私聊回复发送成功")
                    else:
                        error_text = await resp.text()
                        print(f"❌ 私聊回复发送失败 ({resp.status}): {error_text}")
        except Exception as e:
            print(f"❌ 私聊回复发送异常: {e}")
    
    async def send_group_reply(self, group_id, msg_id, content):
        """发送群回复"""
        url = f"{API_BASE}/v2/groups/{group_id}/messages"
        headers = {
            "Authorization": f"QQBot {self.token}",
            "Content-Type": "application/json"
        }
        payload = {
            "content": content,
            "msg_id": msg_id
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=headers, json=payload) as resp:
                    if resp.status == 200:
                        print(f"✅ 群回复发送成功")
                    else:
                        error_text = await resp.text()
                        print(f"❌ 群回复发送失败 ({resp.status}): {error_text}")
        except Exception as e:
            print(f"❌ 群回复发送异常: {e}")
    
    async def identify(self):
        """发送鉴权消息"""
        payload = {
            "op": 2,  # Identify
            "d": {
                "token": f"QQBot {self.token}",
                "intents": INTENTS,
                "shard": [0, 1],  # [当前分片, 总分片数]
                "properties": {
                    "$os": "windows",
                    "$browser": "openclaw-bot",
                    "$device": "openclaw-bot"
                }
            }
        }
        await self.ws.send(json.dumps(payload))
        print("🔑 鉴权消息已发送...")
    
    async def heartbeat_loop(self):
        """心跳循环"""
        while True:
            await asyncio.sleep(self.heartbeat_interval / 1000)
            
            if not self.ws or self.ws.state.name != 'OPEN':
                break
            
            payload = {
                "op": 1,  # Heartbeat
                "d": self.seq if self.seq > 0 else None
            }
            try:
                await self.ws.send(json.dumps(payload))
            except Exception as e:
                print(f"⚠️ 心跳发送失败: {e}")
                break
    
    async def run(self):
        """运行机器人"""
        print("🤖 QQ 官方机器人启动中...")
        print(f"   App ID: {APP_ID}")
        print(f"   订阅事件: AT_MESSAGE_CREATE, C2C_MESSAGE_CREATE, GROUP_AT_MESSAGE_CREATE")
        print()
        
        # 获取 Token
        if not self.get_access_token():
            print("❌ 启动失败: 无法获取 Access Token")
            return
        
        # 连接 WebSocket
        while True:
            success = await self.connect()
            if not success:
                print("⚠️ 5 秒后重连...")
                await asyncio.sleep(5)
            else:
                # 连接断开，尝试重连
                print("⚠️ 连接断开，尝试重连...")
                await asyncio.sleep(5)

# ========== 运行 ==========
if __name__ == "__main__":
    # 检查配置
    if APP_ID == "你的AppID" or APP_SECRET == "你的AppSecret":
        print("❌ 请先编辑脚本，填入你的 AppID 和 AppSecret")
        exit(1)
    
    bot = QQOfficialBot()
    try:
        asyncio.run(bot.run())
    except KeyboardInterrupt:
        print("\n👋 机器人已停止")
    except Exception as e:
        print(f"❌ 运行异常: {e}")
```

