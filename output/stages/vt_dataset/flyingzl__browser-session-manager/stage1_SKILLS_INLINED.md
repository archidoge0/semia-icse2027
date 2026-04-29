# 即梦AI (Jimeng) 视频自动化生成完全指南

> **TL;DR**: 本文记录如何通过 Playwright + 浏览器 Session 管理，实现即梦AI视频生成的全自动化。包含图片压缩、Cookie 注入、表单填写、视频提交等完整流程。

---

## 📋 背景

即梦AI (jimeng.jianying.com) 是字节跳动旗下的 AI 视频生成平台。官方提供了 Web 界面，但没有开放 API。当我们需要批量生成视频或集成到工作流时，就需要通过浏览器自动化来实现。

## 🎯 核心挑战

1. **登录状态保持**: 需要正确处理 Cookies 和 LocalStorage
2. **文件上传**: 需要压缩图片到合适大小（WebP 格式最佳）
3. **动态表单**: 需要等待元素加载、处理弹窗
4. **提交检测**: 需要检测页面跳转和生成状态

## 🛠️ 技术栈

- **Playwright**: 浏览器自动化框架
- **ImageMagick**: 图片压缩（convert 命令）
- **Node.js**: 脚本运行环境

---

## 📁 目录结构

```
workspace/
├── screenshots/
│   └── YYYYMMDD_HHMMSS/     # 按时间戳组织的截图
│       ├── 01_initial.png
│       ├── 02_start_uploaded.png
│       └── ...
├── skills/
│   ├── browser-session-manager/  # Session 管理 Skill
│   └── web-form-automation/      # 表单自动化 Skill
└── session-data.json            # Cookie 数据文件
```

---

## 🚀 完整实现步骤

### 1. 准备阶段：图片压缩

即梦对上传图片有大小限制，必须先压缩：

```bash
# 转换为 WebP 格式，压缩到 30-50KB
convert start.png start.webp
convert end.png end.webp

# 验证大小
ls -lh *.webp
# -rw-r--r-- 1 node node 88K Feb 15 14:59 start.webp
# -rw-r--r-- 1 node node 54K Feb 15 14:59 end.webp
```

**⚠️ 重要**: PNG 原图可能 4MB+，直接上传会失败。WebP 格式可压缩 99% 且画质损失极小。

---

### 2. Session 数据准备

从浏览器导出 Cookie 和 LocalStorage，保存为 JSON：

```json
{
  "exportTime": "2026-02-15T14:55:58.374Z",
  "url": "https://jimeng.jianying.com/ai-tool/home?type=video",
  "hostname": "jimeng.jianying.com",
  "cookies": [
    {
      "name": "sessionid",
      "value": "xxx",
      "domain": ".jianying.com",
      "path": "/",
      "secure": false,
      "httpOnly": true,
      "sameSite": "unspecified"
    }
  ],
  "localStorage": {
    "dreamina__generator_video_modelKey": "\"dreamina_seedance_40_pro\"",
    "DREAMINA_THEME": "light"
  },
  "sessionStorage": {}
}
```

**获取方法**: 使用浏览器扩展（如 "Cookie-Editor"）导出，或从 DevTools Application 面板复制。

---

### 3. 核心自动化脚本

```javascript
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

async function generateVideo(sessionFile, startImage, endImage, prompt, screenshotDir) {
  // 读取 Session 数据
  const sessionData = JSON.parse(fs.readFileSync(sessionFile, 'utf8'));
  
  // 启动浏览器
  const browser = await chromium.launch({ 
    headless: true, 
    args: ['--no-sandbox'] 
  });
  
  const context = await browser.newContext();
  const page = await context.newPage();
  
  // ===== 关键步骤 1: 设置 Cookies =====
  if (sessionData.cookies) {
    const cookiesByDomain = {};
    for (const cookie of sessionData.cookies) {
      // 修复 sameSite 值
      let sameSite = cookie.sameSite;
      if (sameSite === 'unspecified') sameSite = 'Lax';
      if (sameSite === 'no_restriction') sameSite = 'None';
      
      const fixedCookie = { ...cookie, sameSite };
      const domain = cookie.domain || '.jianying.com';
      if (!cookiesByDomain[domain]) cookiesByDomain[domain] = [];
      cookiesByDomain[domain].push(fixedCookie);
    }
    
    for (const [domain, cookies] of Object.entries(cookiesByDomain)) {
      try {
        await context.addCookies(cookies);
      } catch (e) {
        console.log(`Cookie 设置失败: ${e.message}`);
      }
    }
  }
  
  // ===== 关键步骤 2: 导航并注入 LocalStorage =====
  await page.goto('https://jimeng.jianying.com/ai-tool/home?type=video', { 
    waitUntil: 'domcontentloaded',
    timeout: 60000 
  });
  
  await page.waitForTimeout(3000);
  
  // 注入 LocalStorage
  await page.evaluate((data) => {
    for (const [key, value] of Object.entries(data.localStorage || {})) {
      try { localStorage.setItem(key, value); } catch (e) {}
    }
  }, sessionData);
  
  // 刷新使存储生效
  await page.reload({ waitUntil: 'domcontentloaded' });
  await page.waitForTimeout(3000);
  
  // ===== 关键步骤 3: 处理登录弹窗 =====
  try {
    const agreeBtn = await page.getByText('同意').first();
    if (await agreeBtn.isVisible({ timeout: 3000 })) {
      await agreeBtn.click();
      await page.waitForTimeout(2000);
    }
  } catch (e) {
    // 没有弹窗，继续
  }
  
  // ===== 关键步骤 4: 上传首帧图片 =====
  const startBtn = await page.getByText('首帧').first();
  await startBtn.click();
  await page.waitForTimeout(1500);
  
  const fileInput = await page.locator('input[type="file"]').first();
  await fileInput.setInputFiles(startImage);
  await page.waitForTimeout(3000);  // 等待上传完成
  
  // ===== 关键步骤 5: 上传尾帧图片 =====
  const endBtn = await page.getByText('尾帧').first();
  await endBtn.click();
  await page.waitForTimeout(1500);
  
  const fileInputs = await page.locator('input[type="file"]').all();
  await fileInputs[fileInputs.length - 1].setInputFiles(endImage);
  await page.waitForTimeout(3000);
  
  // ===== 关键步骤 6: 选择模型 =====
  const modelBtn = await page.getByText('Seedance 2.0 Fast').first();
  await modelBtn.click();
  await page.waitForTimeout(2000);
  
  // 选择 Seedance 2.0（非 Fast 版本）
  const seedance20 = await page.getByText('Seedance 2.0').nth(1);
  await seedance20.click();
  await page.waitForTimeout(1500);
  
  // ===== 关键步骤 7: 设置时长为 15s =====
  const durationBtn = await page.getByText('5s').first();
  await durationBtn.click();
  await page.waitForTimeout(1500);
  
  const fifteen = await page.getByText('15s').first();
  await fifteen.click();
  await page.waitForTimeout(1500);
  
  // ===== 关键步骤 8: 输入提示词 =====
  const textarea = await page.locator('textarea').first();
  await textarea.click();
  
  // 使用 pressSequentially 模拟真实打字，触发输入事件
  await textarea.pressSequentially(prompt, { delay: 30 });
  await page.waitForTimeout(3000);
  
  // ===== 关键步骤 9: 提交生成 =====
  const submit = await page.locator('button[class*="submit"]').first();
  await submit.click({ force: true });  // force: true 确保能点击
  await page.waitForTimeout(2000);
  
  // ===== 关键步骤 10: 检测页面跳转 =====
  await page.waitForTimeout(3000);
  const currentUrl = page.url();
  
  if (currentUrl.includes('/generate')) {
    console.log('✅ 成功跳转到生成页面');
  }
  
  // 等待 5 秒查看生成状态
  await page.waitForTimeout(5000);
  await page.screenshot({ path: path.join(screenshotDir, 'final.png') });
  
  await browser.close();
}
```

---

## ⚠️ 踩坑记录

### 1. Cookie sameSite 问题
**错误**: `browserContext.addCookies: cookies[3].sameSite: expected one of (Strict|Lax|None)`

**解决**: 导出时 `sameSite: 

## [Additional Markdown]

### references/jimeng-usage.md

# 即梦 (Jimeng) Session Data Usage Guide

This reference file explains how to use browser-session-manager with Jimeng (即梦) session data.

## JSON Structure

The Jimeng session export contains:

### Cookies (26 cookies total)
Key authentication cookies:
- `sessionid` / `sessionid_ss` - Session identifiers
- `passport_csrf_token` - CSRF protection token
- `sid_guard` - Security guard token
- `ttwid` - User identification
- `odin_tt` - Authentication token

### localStorage
Contains user preferences and settings:
- User ID and tokens (`__tea_cache_tokens_513695`)
- Model preferences (`dreamina__generator_image__selectedImageModel`)
- Theme settings (`DREAMINA_THEME`)
- AB test configurations
- Canvas/project settings

### sessionStorage
Session-specific data (usually empty or minimal)

## Usage Example

```javascript
const { applySessionData } = require('./scripts/browser-session-manager.js');

async function accessJimeng() {
  const result = await applySessionData(
    'https://jimeng.jianying.com/ai-tool/home',
    '/path/to/jimeng-session.json',
    {
      headless: true,
      screenshotPath: '/tmp/jimeng-home.png',
      waitTime: 5000
    }
  );
  
  console.log('Page loaded:', result.title);
  return result;
}
```

## Important Notes

1. **Session Expiration**: Cookies have expiration dates (mostly 2027-02-13). Sessions will become invalid after expiration.

2. **Security**: The session data contains sensitive authentication tokens. Never share or commit this data.

3. **Rate Limiting**: Jimeng may detect automated access and rate-limit or block requests.

4. **Cookie Domains**: Cookies are set for both `jimeng.jianying.com` and `.jianying.com` domains.

## Common Use Cases

### 1. Access AI Image Generation
```javascript
await applySessionData(
  'https://jimeng.jianying.com/ai-tool/home?type=image',
  sessionJsonPath,
  { screenshotPath: '/tmp/jimeng-image.png', waitTime: 8000 }
);
```

### 2. Access Video Generation
```javascript
await applySessionData(
  'https://jimeng.jianying.com/ai-tool/home?type=video',
  sessionJsonPath,
  { screenshotPath: '/tmp/jimeng-video.png', waitTime: 8000 }
);
```

### 3. Check User Credits/Balance
```javascript
const result = await applySessionData(
  'https://jimeng.jianying.com/member/credits',
  sessionJsonPath,
  { screenshotPath: '/tmp/jimeng-credits.png', waitTime: 5000 }
);
```

## Troubleshooting

**Login page still showing:**
- Session may be expired
- Check if `sessionid` cookie is properly set
- Verify the user agent matches the original browser

**Features not loading:**
- Some features require specific localStorage values
- Check browser console for JavaScript errors

**Rate limited:**
- Add delays between requests
- Use different IP/proxy if heavily rate-limited


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "flyingzl",
  "slug": "browser-session-manager",
  "displayName": "Browser Session Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771326776701,
    "commit": "https://github.com/openclaw/skills/commit/2bcd784681839e58ed4fdc305ea9b1cd61620130"
  },
  "history": []
}
```

### examples/use-jimeng-session.js

```javascript
const { applySessionData } = require('./scripts/browser-session-manager.js');

/**
 * 示例：使用即梦 (Jimeng) 会话数据访问网站
 * 
 * 使用方法:
 * 1. 确保你已经保存了会话 JSON 文件
 * 2. 修改下面的路径和 URL
 * 3. 运行: node examples/use-jimeng-session.js
 */

async function main() {
  try {
    console.log('🌐 使用浏览器会话数据访问即梦...\n');
    
    // 配置
    const config = {
      // 目标 URL
      url: 'https://jimeng.jianying.com/ai-tool/home?type=video',
      
      // 会话 JSON 文件路径 (替换为你的实际路径)
      sessionJsonPath: process.argv[2] || '/tmp/jimeng-session.json',
      
      // 选项
      options: {
        headless: true,                    // 无头模式
        screenshotPath: '/tmp/jimeng-result.png',  // 截图保存路径
        waitTime: 5000,                    // 等待时间 (毫秒)
        
        // 可选：执行额外动作
        actions: [
          // { type: 'click', selector: 'button.generate' },
          // { type: 'wait', time: 3000 },
          // { type: 'screenshot', path: '/tmp/after-click.png' }
        ]
      }
    };
    
    console.log(`🔗 目标 URL: ${config.url}`);
    console.log(`📄 会话文件: ${config.sessionJsonPath}`);
    console.log('');
    
    // 执行
    const result = await applySessionData(
      config.url,
      config.sessionJsonPath,
      config.options
    );
    
    console.log('\n✅ 访问成功!');
    console.log(`📊 页面标题: ${result.title}`);
    console.log(`📍 最终 URL: ${result.url}`);
    console.log(`🍪 Cookies 数量: ${result.cookies.length}`);
    console.log(`💾 localStorage 项数: ${Object.keys(result.localStorage).length}`);
    console.log(`📦 sessionStorage 项数: ${Object.keys(result.sessionStorage).length}`);
    
    if (config.options.screenshotPath) {
      console.log(`\n📸 截图已保存: ${config.options.screenshotPath}`);
    }
    
  } catch (error) {
    console.error('\n❌ 错误:', error.message);
    console.error('堆栈:', error.stack);
    process.exit(1);
  }
}

// 运行
main();
```

### jimeng-final.js

```javascript
const { chromium } = require('playwright');
const fs = require('fs');

async function run() {
  const sessionData = JSON.parse(fs.readFileSync('/tmp/jimeng-session.json', 'utf8'));
  
  console.log('🌐 启动浏览器...');
  const browser = await chromium.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const context = await browser.newContext({
    viewport: { width: 1920, height: 1080 }
  });

  const page = await context.newPage();

  // 设置 cookies
  if (sessionData.cookies) {
    console.log(`🍪 设置 cookies...`);
    for (const cookie of sessionData.cookies) {
      try {
        let sameSite = cookie.sameSite;
        if (sameSite === 'unspecified' || sameSite === 'no_restriction') sameSite = undefined;
        else if (sameSite === 'strict') sameSite = 'Strict';
        else if (sameSite === 'lax') sameSite = 'Lax';
        
        const formattedCookie = {
          name: cookie.name,
          value: cookie.value,
          domain: cookie.domain,
          path: cookie.path || '/',
          secure: cookie.secure || false,
          httpOnly: cookie.httpOnly || false
        };
        
        if (sameSite) formattedCookie.sameSite = sameSite;
        if (cookie.expirationDate) {
          formattedCookie.expires = Math.floor(new Date(cookie.expirationDate).getTime() / 1000);
        }
        
        await context.addCookies([formattedCookie]);
      } catch (e) {}
    }
  }

  // 访问页面
  console.log('🔗 访问即梦AI...');
  await page.goto('https://jimeng.jianying.com/ai-tool/home?type=video', { 
    waitUntil: 'networkidle',
    timeout: 60000 
  });

  // 设置 localStorage
  if (sessionData.localStorage) {
    await page.evaluate((data) => {
      for (const [key, value] of Object.entries(data)) {
        try { localStorage.setItem(key, value); } catch (e) {}
      }
    }, sessionData.localStorage);
  }

  // 刷新页面
  await page.reload({ waitUntil: 'networkidle' });
  await page.waitForTimeout(5000);
  
  console.log('📸 步骤 0: 初始截图...');
  await page.screenshot({ path: '/tmp/jimeng_final_step0.png' });

  // 步骤 1: 点击 Seedance 2.0 Fast 展开下拉菜单
  console.log('📸 步骤 1: 点击模型选择器...');
  try {
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(1000);
    
    await page.getByText('Seedance 2.0 Fast').first().click();
    console.log('✅ 已点击 Seedance 2.0 Fast');
    await page.waitForTimeout(2000);
    
    // 选择 Seedance 2.0
    const options = await page.locator('text=Seedance 2.0').all();
    for (const option of options) {
      const text = await option.textContent();
      if (text && text.includes('Seedance 2.0') && !text.includes('Fast')) {
        await option.click({ force: true });
        console.log('✅ 已选择 Seedance 2.0');
        break;
      }
    }
    await page.waitForTimeout(2000);
  } catch (e) {
    console.log('⚠️ 步骤1:', e.message);
  }
  await page.screenshot({ path: '/tmp/jimeng_final_step1.png' });

  // 步骤 2 & 3: 点击文本框并输入文字
  console.log('📸 步骤 2&3: 输入文字...');
  const promptText = '穿着黑色羽绒服的年轻男子忙完一天工作，满脸疲惫，他走进电梯，按下18楼。电梯门开后，他走到1803房间门前，在密码锁上按下指纹，门开了。门内温馨的家庭装修，一个可爱的小女孩面对男子跑了过来，嘴里喊着爸爸，爸爸，抱住男子。男子脸上的疲惫一扫而光，开心地笑了，非常幸福';
  
  try {
    // 尝试多种方式找到输入框
    // 方式1: 通过 placeholder
    let textarea = await page.locator('textarea[placeholder*="输入文字"]').first();
    try { await textarea.waitFor({ timeout: 5000 }); } catch (e) { textarea = null; }
    
    // 方式2: 通过 contenteditable
    if (!textarea) {
      textarea = await page.locator('[contenteditable="true"]').first();
      try { await textarea.waitFor({ timeout: 5000 }); } catch (e) { textarea = null; }
    }
    
    // 方式3: 任何 textarea
    if (!textarea) {
      textarea = await page.locator('textarea').first();
    }
    
    if (textarea) {
      await textarea.click();
      await page.waitForTimeout(500);
      await textarea.fill(promptText);
      console.log('✅ 文本已输入');
    }
    await page.waitForTimeout(1000);
  } catch (e) {
    console.log('⚠️ 步骤2&3:', e.message);
  }
  await page.screenshot({ path: '/tmp/jimeng_final_step3.png' });

  // 步骤 4: 点击 5s 选择 15s
  console.log('📸 步骤 4: 选择 15s...');
  try {
    // 找到 5s 按钮并点击
    const durationBtn = await page.locator('text=5s').first();
    await durationBtn.click({ timeout: 10000 });
    console.log('✅ 已点击 5s');
    await page.waitForTimeout(1500);
    
    // 选择 15s
    await page.getByText('15s').first().click({ timeout: 10000 });
    console.log('✅ 已选择 15s');
    await page.waitForTimeout(1500);
  } catch (e) {
    console.log('⚠️ 步骤4:', e.message);
  }
  await page.screenshot({ path: '/tmp/jimeng_final_step4.png' });

  // 步骤 5: 点击正确的提交按钮（圆形黑色带箭头，旁边有60积分显示）
  console.log('📸 步骤 5: 点击提交按钮...');
  try {
    // 查找圆形提交按钮 - 根据描述：黑色圆形，白色上箭头，旁边有"60"
    // 通常是 input 区域右侧的圆形按钮
    
    // 方法1: 查找包含箭头的圆形按钮
    const submitBtn = await page.locator('button[class*="submit"], button[class*="send"], [class*="circle"]:has(svg), button:has([class*="arrow"])').last();
    await submitBtn.click({ timeout: 10000 });
    console.log('✅ 已点击提交按钮');
  } catch (e) {
    console.log('⚠️ 方法1失败，尝试坐标点击:', e.message);
    // 方法2: 坐标点击（根据截图，按钮在右下角，积分"60"旁边）
    try {
      // 先找到包含 "60" 的元素，然后点击它旁边的圆形按钮
      const creditText = await page.getByText('60').first();
      const box = await creditText.boundingBox();
      if (box) {
        // 点击"60"右侧的圆形按钮（大约偏移50像素）
        await page.mouse.click(box.x + box.width + 30, box.y + box.height/2);
        console.log('✅ 已通过坐标点击提交按钮');
      }
    } catch (e2) {
      console.log('⚠️ 坐标点击也失败:', e2.message);
    }
  }
  
  await page.waitForTimeout(3000);
  console.log('📸 步骤 6: 提交后截图...');
  await page.screenshot({ path: '/tmp/jimeng_final_step6_submit.png', fullPage: true });

  // 等待5秒后再次截图
  console.log('⏱️ 等待 5 秒...');
  await page.waitForTimeout(5000);
  console.log('📸 步骤 6: 5秒后截图...');
  await page.screenshot({ path: '/tmp/jimeng_final_step6_after5s.png', fullPage: true });
  
  console.log('✅ 任务完成！');
  await browser.close();
}

run().catch(console.error);
```

### scripts/browser-session-manager.js

```javascript
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

/**
 * Browser Session Manager
 * Applies cookies, localStorage, and sessionStorage from JSON file before visiting a website
 */

async function applySessionData(url, sessionJsonPath, options = {}) {
  const {
    headless = true,
    screenshotPath = null,
    waitTime = 5000,
    actions = []
  } = options;

  // Read session data
  const sessionData = JSON.parse(fs.readFileSync(sessionJsonPath, 'utf8'));
  
  console.log('🌐 启动浏览器...');
  const browser = await chromium.launch({
    headless,
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const context = await browser.newContext({
    viewport: { width: 1280, height: 720 }
  });

  const page = await context.newPage();

  // Apply cookies if present
  if (sessionData.cookies && sessionData.cookies.length > 0) {
    console.log(`🍪 设置 ${sessionData.cookies.length} 个 cookies...`);
    
    // Group cookies by domain for proper setting
    const cookiesByDomain = {};
    for (const cookie of sessionData.cookies) {
      const domain = cookie.domain || new URL(url).hostname;
      if (!cookiesByDomain[domain]) {
        cookiesByDomain[domain] = [];
      }
      
      // Format cookie for Playwright
      // Convert sameSite values to Playwright-compatible format
      let sameSite = cookie.sameSite;
      if (sameSite === 'unspecified' || sameSite === 'no_restriction') {
        sameSite = undefined;
      } else if (sameSite === 'strict') {
        sameSite = 'Strict';
      } else if (sameSite === 'lax') {
        sameSite = 'Lax';
      } else if (sameSite === 'none') {
        sameSite = 'None';
      }
      
      const formattedCookie = {
        name: cookie.name,
        value: cookie.value,
        domain: cookie.domain,
        path: cookie.path || '/',
        secure: cookie.secure || false,
        httpOnly: cookie.httpOnly || false
      };
      
      if (sameSite) {
        formattedCookie.sameSite = sameSite;
      }
      
      // Handle expiration if present
      if (cookie.expirationDate) {
        formattedCookie.expires = Math.floor(new Date(cookie.expirationDate).getTime() / 1000);
      }
      
      cookiesByDomain[domain].push(formattedCookie);
    }
    
    // Set cookies - need to visit the domain first for some cookies
    for (const [domain, cookies] of Object.entries(cookiesByDomain)) {
      try {
        // Navigate to the domain first to set cookies properly
        const protocol = cookies[0].secure ? 'https' : 'http';
        const cookieUrl = `${protocol}://${domain.replace(/^\./, '')}`;
        await page.goto(cookieUrl, { timeout: 10000 }).catch(() => {});
        await context.addCookies(cookies);
        console.log(`  ✓ 已设置 ${cookies.length} 个 cookies 到 ${domain}`);
      } catch (e) {
        console.error(`  ✗ 设置 cookies 到 ${domain} 失败:`, e.message);
      }
    }
  }

  // Navigate to target URL
  console.log(`🔗 访问目标页面: ${url}`);
  await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });

  // Apply localStorage if present
  if (sessionData.localStorage && Object.keys(sessionData.localStorage).length > 0) {
    console.log(`💾 设置 ${Object.keys(sessionData.localStorage).length} 个 localStorage 项...`);
    await page.evaluate((data) => {
      for (const [key, value] of Object.entries(data)) {
        try {
          localStorage.setItem(key, value);
        } catch (e) {
          console.error(`设置 localStorage[${key}] 失败:`, e);
        }
      }
    }, sessionData.localStorage);
  }

  // Apply sessionStorage if present
  if (sessionData.sessionStorage && Object.keys(sessionData.sessionStorage).length > 0) {
    console.log(`📦 设置 ${Object.keys(sessionData.sessionStorage).length} 个 sessionStorage 项...`);
    await page.evaluate((data) => {
      for (const [key, value] of Object.entries(data)) {
        try {
          sessionStorage.setItem(key, value);
        } catch (e) {
          console.error(`设置 sessionStorage[${key}] 失败:`, e);
        }
      }
    }, sessionData.sessionStorage);
  }

  // Reload page to apply storage changes
  console.log('🔄 刷新页面以应用存储数据...');
  await page.reload({ waitUntil: 'networkidle' });

  // Wait for specified time
  if (waitTime > 0) {
    console.log(`⏱️  等待 ${waitTime}ms...`);
    await page.waitForTimeout(waitTime);
  }

  // Execute custom actions if provided
  for (const action of actions) {
    console.log(`🎬 执行动作: ${action.type}`);
    switch (action.type) {
      case 'click':
        await page.click(action.selector);
        break;
      case 'fill':
        await page.fill(action.selector, action.value);
        break;
      case 'wait':
        await page.waitForTimeout(action.time || 3000);
        break;
      case 'screenshot':
        const ssPath = action.path || '/tmp/screenshot.png';
        await page.screenshot({ path: ssPath, fullPage: action.fullPage || false });
        console.log(`📸 截图已保存: ${ssPath}`);
        break;
    }
  }

  // Take final screenshot if requested
  if (screenshotPath) {
    await page.screenshot({ path: screenshotPath, fullPage: false });
    console.log(`📸 截图已保存: ${screenshotPath}`);
  }

  // Get page info
  const pageInfo = {
    title: await page.title(),
    url: page.url(),
    cookies: await context.cookies(),
    localStorage: await page.evaluate(() => {
      const data = {};
      for (let i = 0; i < localStorage.length; i++) {
        const key = localStorage.key(i);
        data[key] = localStorage.getItem(key);
      }
      return data;
    }),
    sessionStorage: await page.evaluate(() => {
      const data = {};
      for (let i = 0; i < sessionStorage.length; i++) {
        const key = sessionStorage.key(i);
        data[key] = sessionStorage.getItem(key);
      }
      return data;
    })
  };

  await browser.close();
  console.log('✅ 浏览器已关闭');

  return pageInfo;
}

// CLI usage
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args.length < 2) {
    console.log('用法: node browser-session-manager.js <url> <session-json-path> [screenshot-path]');
    console.log('');
    console.log('示例:');
    console.log('  node browser-session-manager.js https://example.com/session.json');
    console.log('  node browser-session-manager.js https://example.com/session.json /tmp/screenshot.png');
    process.exit(1);
  }

  const [url, sessionJsonPath, screenshotPath] = args;

  applySessionData(url, sessionJsonPath, { screenshotPath })
    .then(info => {
      console.log('\n📊 页面信息:');
      console.log(`  标题: ${info.title}`);
      console.log(`  URL: ${info.url}`);
      console.log(`  Cookies: ${info.cookies.length} 个`);
      console.log(`  localStorage: ${Object.keys(info.localStorage).length} 项`);
      console.log(`  sessionStorage: ${Object.keys(info.sessionStorage).length} 项`);
    })
    .catch(err => {
      console.error('❌ 错误:', err.message);
      process.exit(1);
    });
}

module.exports = { applySessionData };
```

