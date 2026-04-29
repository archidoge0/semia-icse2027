# Browser Automation v2

Enterprise-grade browser automation for OpenClaw with robust resource management.

## Features

- ✅ **Automatic tab cleanup** - No more tab accumulation
- ✅ **Timeout & retry** - Exponential backoff on network errors
- ✅ **Smart waiting** - `waitForLoadState`, `waitForSelector`
- ✅ **Concurrency lock** - Prevents profile conflicts
- ✅ **Structured logging** - DEBUG=1 for verbose output
- ✅ **Configurable** - Environment variables for timeout, retries, profile

## Files

- `browser-manager.v2.js` - Core manager class
- `search-google.js` - Google search with screenshot + PDF
- `fetch-summary.js` - Fetch page content (static or dynamic)
- `multi-pages.js` - Batch process multiple URLs
- `fill-form.js` - Auto-fill forms by field names

## Usage

```bash
# Set environment (optional)
export BROWSER_PROFILE=openclaw
export BROWSER_TIMEOUT=30000
export BROWSER_RETRIES=2
export DEBUG=1

cd ~/.openclaw/workspace/skills/browser-automation-v2

# Search Google
node search-google.js "OpenClaw automation"

# Batch process
node multi-pages.js "https://example.com" "https://github.com"

# Fill form
node fill-form.js "https://example.com/form" '{"email":"test@xx.com"}'
```

## Integration

Register as OpenClaw skill:
```bash
openclaw skills install ~/.openclaw/workspace/skills/browser-automation-v2
```

Or call directly from agent:
```
run search-google.js "query"
```

## Requirements

- OpenClaw v2026.2.15+
- Browser profile configured (default: `openclaw`)
- Gateway running

## Troubleshooting

- **Timeout errors**: Increase `BROWSER_TIMEOUT`
- **Profile locked**: Wait for other instance to finish
- **Element not found**: Use `snapshot --format ai` to debug refs

---

*Created: 2026-02-16*
*Version: 2.0.0*
*License: MIT*

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bodafu",
  "slug": "browser-automation-v2",
  "displayName": "Browser Automation V2",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771234356011,
    "commit": "https://github.com/openclaw/skills/commit/17192c8800563eb437a34e16a375d9b55cfa7600"
  },
  "history": []
}
```

### browser-manager.v2.js

```javascript
#!/usr/bin/env node

/**
 * BrowserManager v2 - 企业级浏览器会话管理器
 * 特性: 超时重试、智能等待、并发锁、结构化日志、资源清理
 */

const { exec } = require('child_process');
const fs = require('fs');
const path = require('path');

// 简单结构化日志（可根据需要升级为 pino/winston）
class Logger {
  constructor(prefix = 'BM') {
    this.prefix = prefix;
  }
  info(...args) { console.log(`[${this.prefix}] ℹ️`, ...args); }
  warn(...args) { console.warn(`[${this.prefix}] ⚠️`, ...args); }
  error(...args) { console.error(`[${this.prefix}] ❌`, ...args); }
  debug(...args) { if (process.env.DEBUG) console.debug(`[${this.prefix}] 🔍`, ...args); }
}

class LockManager {
  constructor(profile) {
    this.profile = profile;
    this.lockFile = path.join('/tmp', `openclaw-${profile}.lock`);
  }
  
  async acquire() {
    if (fs.existsSync(this.lockFile)) {
      const oldPid = parseInt(fs.readFileSync(this.lockFile, 'utf8'), 10);
      try {
        process.kill(oldPid, 0);
        throw new Error(`Profile ${this.profile} locked by PID ${oldPid}`);
      } catch (e) {
        // Stale lock
        fs.unlinkSync(this.lockFile);
      }
    }
    fs.writeFileSync(this.lockFile, process.pid.toString(), 'utf8');
  }
  
  async release() {
    try {
      if (fs.existsSync(this.lockFile)) fs.unlinkSync(this.lockFile);
    } catch (_) {}
  }
}

class BrowserManager {
  constructor(profile = 'openclaw', options = {}) {
    this.profile = profile;
    this.currentTabId = null;
    this.running = false;
    this.logger = new Logger(`BM:${profile}`);
    this.lockManager = new LockManager(profile);
    this.defaultTimeout = options.timeout || 30000;
    this.defaultRetries = options.retries || 2;
  }
  
  async runCommand(cmd, options = {}) {
    const { timeout = this.defaultTimeout, retries = this.defaultRetries } = options;
    return new Promise((resolve, reject) => {
      const attempt = (n) => {
        this.logger.debug(`Exec: ${cmd} (attempt ${n + 1})`);
        exec(cmd, { timeout }, async (err, stdout, stderr) => {
          if (err) {
            this.logger.warn(`Command failed: ${stderr || err.message}`);
            if (n < retries && /ENETUNREACH|ECONNREFUSED|ETIMEDOUT/.test(stderr || '')) {
              const backoff = 1000 * Math.pow(2, n);
              this.logger.info(`Retrying in ${backoff}ms...`);
              await new Promise(r => setTimeout(r, backoff));
              return attempt(n + 1);
            }
            reject({ err, stdout, stderr, attempt: n + 1 });
          } else {
            resolve({ stdout, stderr });
          }
        });
      };
      attempt(0);
    });
  }
  
  async acquireLock() {
    await this.lockManager.acquire();
    this.logger.debug('Lock acquired');
  }
  
  async releaseLock() {
    await this.lockManager.release();
    this.logger.debug('Lock released');
  }
  
  async start() {
    if (this.running) {
      this.logger.info('Browser already running');
      return;
    }
    await this.acquireLock();
    try {
      await this.runCommand(`openclaw browser --browser-profile ${this.profile} start`);
      this.running = true;
      this.logger.info('Browser started');
    } catch (e) {
      await this.releaseLock();
      throw e;
    }
  }
  
  async stop() {
    if (!this.running) {
      this.logger.info('Browser not running');
      await this.releaseLock();
      return;
    }
    try {
      await this.runCommand(`openclaw browser --browser-profile ${this.profile} stop`);
      this.running = false;
      this.logger.info('Browser stopped');
    } finally {
      await this.releaseLock();
    }
  }
  
  async open(url) {
    if (!this.running) throw new Error('Browser not started');
    try {
      const res = await this.runCommand(`openclaw browser --browser-profile ${this.profile} open "${url}"`);
      const match = res.stdout.match(/id:\s*([A-F0-9]+)/i);
      if (match) {
        this.currentTabId = match[1];
        this.logger.info(`Opened ${url}`, { tabId: this.currentTabId });
      } else {
        this.logger.warn(`Opened ${url} but no tab ID found`);
      }
      return this.currentTabId;
    } catch (e) {
      this.logger.error(`Open failed: ${url}`, { error: e.message });
      throw e;
    }
  }
  
  async snapshot(format = 'ai', limit = 100) {
    if (!this.running) throw new Error('Browser not started');
    const res = await this.runCommand(
      `openclaw browser --browser-profile ${this.profile} snapshot --format ${format} --limit ${limit}`
    );
    return res.stdout;
  }
  
  async type(ref, text) {
    if (!this.running) throw new Error('Browser not started');
    await this.runCommand(`openclaw browser --browser-profile ${this.profile} type ${ref} "${text}"`);
    this.logger.debug(`Typed into ${ref}`);
  }
  
  async click(ref) {
    if (!this.running) throw new Error('Browser not started');
    await this.runCommand(`openclaw browser --browser-profile ${this.profile} click ${ref}`);
    this.logger.debug(`Clicked ${ref}`);
  }
  
  async press(key) {
    if (!this.running) throw new Error('Browser not started');
    await this.runCommand(`openclaw browser --browser-profile ${this.profile} press ${key}`);
    this.logger.debug(`Pressed ${key}`);
  }
  
  async screenshot() {
    if (!this.running) throw new Error('Browser not started');
    const res = await this.runCommand(`openclaw browser --browser-profile ${this.profile} screenshot`);
    return res.stdout.trim();
  }
  
  async pdf() {
    if (!this.running) throw new Error('Browser not started');
    await this.runCommand(`openclaw browser --browser-profile ${this.profile} pdf`);
    this.logger.info('PDF saved');
  }
  
  async closeTab(tabId = null) {
    const id = tabId || this.currentTabId;
    if (!id) return;
    try {
      await this.runCommand(`openclaw browser --browser-profile ${this.profile} close ${id}`);
      this.logger.info(`Closed tab ${id}`);
      if (id === this.currentTabId) this.currentTabId = null;
    } catch (e) {
      this.logger.warn(`Close tab ${id} failed`, { error: e.message });
    }
  }
  
  async closeAllTabs() {
    if (!this.running) return;
    try {
      const tabsRes = await this.runCommand(`openclaw browser --browser-profile ${this.profile} tabs`);
      const lines = tabsRes.stdout.split('\n').filter(l => l.trim());
      const tabIds = [];
      
      for (const line of lines) {
        if (line.includes('no tabs')) break;
        const match = line.match(/id:\s*([A-F0-9]+)/i);
        if (match) tabIds.push(match[1]);
      }
      
      for (const id of tabIds) {
        try {
          await this.runCommand(`openclaw browser --browser-profile ${this.profile} close ${id}`);
          this.logger.debug(`Closed tab ${id}`);
        } catch (e) {
          this.logger.warn(`Failed to close ${id}`, { error: e.message });
        }
      }
      
      this.currentTabId = null;
      this.logger.info(`Cleaned up ${tabIds.length} tabs`);
    } catch (e) {
      this.logger.error('Close all tabs failed', { error: e.message });
    }
  }
  
  async waitForLoadState(state = 'networkidle', timeout = 15000) {
    if (!this.running) throw new Error('Browser not started');
    await this.runCommand(
      `openclaw browser --browser-profile ${this.profile} wait --load ${state} --timeout ${timeout}`
    );
    this.logger.debug(`Wait for load state: ${state}`);
  }
  
  async waitForSelector(ref, timeout = 10000) {
    if (!this.running) throw new Error('Browser not started');
    await this.runCommand(
      `openclaw browser --browser-profile ${this.profile} wait "[ref=${ref}]" --timeout ${timeout}`
    );
    this.logger.debug(`Wait for selector: ${ref}`);
  }
  
  async sleep(ms) {
    await new Promise(resolve => setTimeout(resolve, ms));
  }
  
  async cleanup() {
    try {
      await this.closeAllTabs();
    } finally {
      await this.stop();
    }
  }
}

module.exports = BrowserManager;

if (require.main === module) {
  const args = process.argv.slice(2);
  const command = args[0];
  const manager = new BrowserManager(process.env.BROWSER_PROFILE || 'openclaw', {
    timeout: parseInt(process.env.BROWSER_TIMEOUT) || 30000,
    retries: parseInt(process.env.BROWSER_RETRIES) || 2
  });
  
  async function run() {
    try {
      if (command === 'test') {
        await manager.start();
        await manager.open('https://www.google.com');
        await manager.waitForLoadState('domcontentloaded');
        const snapshot = await manager.snapshot();
        console.log('Snapshot length:', snapshot.length);
        await manager.cleanup();
        console.log('✅ Test completed');
      } else if (command === 'bench') {
        await manager.start();
        const urls = args.slice(1);
        for (const url of urls) {
          await manager.open(url);
          await manager.waitForLoadState('domcontentloaded');
          console.log(`✓ Loaded: ${url}`);
          await manager.closeTab();
        }
        await manager.stop();
        console.log('✅ Benchmark complete');
      } else {
        console.log('Usage: node browser-manager.v2.js [test|bench <url1> <url2>...]');
      }
    } catch (e) {
      manager.logger.error('Command failed', { error: e.message });
      await manager.cleanup();
      process.exit(1);
    }
  }
  
  run();
}
```

### fetch-summary.js

```javascript
#!/usr/bin/env node

/**
 * 网页内容获取与摘要自动化（自动清理）- v2
 * 用法: node fetch-summary.js "https://example.com"
 */

const BrowserManager = require('./browser-manager.v2');

const url = process.argv[2];

if (!url) {
  console.error('❌ 请提供URL: node fetch-summary.js "https://example.com"');
  process.exit(1);
}

async function main() {
  const browser = new BrowserManager();
  
  try {
    console.log(`🌐 获取网页: ${url}`);
    
    // 优先使用 web_fetch（不启动浏览器）
    try {
      const { exec } = require('child_process');
      const result = await new Promise((resolve, reject) => {
        exec(`openclaw web_fetch "${url}" --max-chars 10000`, { timeout: 15000 }, (err, stdout, stderr) => {
          if (err) reject(err);
          else resolve(stdout);
        });
      });
      
      console.log('✅ 成功获取网页内容（静态）');
      const content = result.substring(0, 2000);
      console.log('\n📝 内容预览:\n', content.substring(0, 500) + '...\n');
      console.log('💡 提示: 可以使用 agent 对以上内容进行摘要分析');
      return;
    } catch (e) {
      console.log('⚠️ web_fetch 失败，切换到浏览器模式...');
    }
    
    // 备用方案：使用浏览器（带智能等待）
    await browser.start();
    await browser.open(url);
    await browser.waitForLoadState('domcontentloaded', 10000);
    
    // 截图
    const screenshotPath = await browser.screenshot();
    console.log('📸 截图:', screenshotPath);
    
    // 提取页面文本
    const textRes = await browser.runCommand(`openclaw browser --browser-profile ${browser.profile} evaluate --fn "document.body.innerText"`);
    if (textRes && textRes.stdout) {
      const preview = textRes.stdout.trim().substring(0, 2000);
      console.log('\n📄 页面文本预览:\n', preview.substring(0, 500) + '...');
    }
    
    await browser.cleanup();
    
  } catch (e) {
    browser.logger.error('获取网页失败', { error: e.message });
    await browser.cleanup();
    process.exit(1);
  }
}

main();

function fallbackToBrowser(url) {
  console.log('🔄 切换到浏览器模式...');
  
  // 导航到页面
  exec(`openclaw browser --browser-profile openclaw open "${url}"`, (err) => {
    if (err) return console.error('打开失败:', err);
    
    setTimeout(() => {
      // 截图
      exec('openclaw browser --browser-profile openclaw screenshot', (err, stdout) => {
        if (!err) console.log('📸 截图:', stdout.trim());
      });
      
      // 获取文本内容
      exec('openclaw browser --browser-profile openclaw evaluate --fn "document.body.innerText"', (err, stdout) => {
        if (!err) {
          const text = stdout.substring(0, 2000);
          console.log('📄 页面文本预览:\n', text.substring(0, 500) + '...');
        }
      });
    }, 2000);
  });
}
```

### fill-form.js

```javascript
#!/usr/bin/env node

/**
 * 表单填写自动化：支持通用表单（自动清理）- v2
 * 用法: node fill-form.js "https://example.com/form" '{"username":"test","email":"test@example.com"}'
 */

const BrowserManager = require('./browser-manager.v2');

const [url, fieldsJson] = process.argv.slice(2);

if (!url || !fieldsJson) {
  console.error('❌ 参数错误');
  console.log('用法: node fill-form.js "https://example.com/form" \'{"username":"test","email":"test@example.com"}\'');
  process.exit(1);
}

let fields;
try {
  fields = JSON.parse(fieldsJson);
} catch (e) {
  console.error('❌ JSON 格式错误:', e.message);
  process.exit(1);
}

async function main() {
  const browser = new BrowserManager();
  
  try {
    console.log(`📝 填写表单: ${url}`);
    console.log('字段:', fields);
    
    await browser.start();
    await browser.open(url);
    await browser.waitForLoadState('domcontentloaded', 10000);
    
    // 获取快照寻找输入框
    const snapshot = await browser.snapshot('ai', 200);
    const lines = snapshot.split('\n');
    const refs = {};
    
    // 解析所有 textbox 和对应 ref
    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      const textboxMatch = line.match(/textbox[^\n]*\[ref=(e\d+)\]/i);
      if (textboxMatch) {
        const ref = textboxMatch[1];
        const context = line + (lines[i+1] || '');
        for (const [fieldName, value] of Object.entries(fields)) {
          const keywords = [fieldName.toLowerCase(), fieldName.toUpperCase()];
          if (keywords.some(kw => context.toLowerCase().includes(kw))) {
            refs[fieldName] = ref;
            break;
          }
        }
      }
    }
    
    console.log('🔍 识别到字段映射:', refs);
    
    // 填充字段
    let completed = 0;
    const total = Object.keys(fields).length;
    
    for (const [fieldName, value] of Object.entries(fields)) {
      const ref = refs[fieldName];
      if (!ref) {
        console.warn(`⚠️ 未找到字段 "${fieldName}" 的输入框`);
        completed++;
        if (completed === total) finish();
        continue;
      }
      
      await browser.type(ref, value);
      // 使用智能等待确保输入完成
      await browser.waitForSelector(ref, 2000);
      completed++;
      if (completed === total) finish();
    }
    
    function finish() {
      console.log('\n🎉 表单填写完成！');
      console.log('💡 提示: 可能需要手动点击提交按钮，或使用 browser click <ref> 自动提交');
      browser.cleanup();
    }
    
  } catch (e) {
    browser.logger.error('表单填写失败', { error: e.message });
    await browser.cleanup();
    process.exit(1);
  }
}

main();
```

### multi-pages.js

```javascript
#!/usr/bin/env node

/**
 * 多页面自动化：批量打开、截图、抓取标题（自动清理）- v2
 * 用法: node multi-pages.js "https://example1.com" "https://example2.com" ...
 */

const BrowserManager = require('./browser-manager.v2');

const urls = process.argv.slice(2);

if (urls.length === 0) {
  console.error('❌ 请提供至少一个URL');
  console.log('用法: node multi-pages.js "https://a.com" "https://b.com"');
  process.exit(1);
}

async function main() {
  const browser = new BrowserManager();
  
  try {
    console.log(`🌐 批量处理 ${urls.length} 个页面`);
    await browser.start();
    
    for (let i = 0; i < urls.length; i++) {
      const url = urls[i];
      console.log(`\n[${i + 1}/${urls.length}] 处理: ${url}`);
      
      await browser.open(url);
      await browser.waitForLoadState('domcontentloaded', 8000); // 智能等待
      
      // 截图
      const screenshotPath = await browser.screenshot();
      console.log('   📸 截图:', screenshotPath);
      
      // 提取标题
      try {
        const titleRes = await browser.runCommand(
          `openclaw browser --browser-profile ${browser.profile} evaluate --fn "document.title"`
        );
        if (titleRes && titleRes.stdout) {
          console.log('   📄 标题:', titleRes.stdout.trim());
        }
      } catch (e) {
        browser.logger.warn('无法获取标题', { url, error: e.message });
      }
      
      // 关闭当前标签页
      await browser.closeTab();
    }
    
    await browser.cleanup();
    console.log('\n✅ 全部完成！');
    
  } catch (e) {
    browser.logger.error('批量处理失败', { error: e.message });
    await browser.cleanup();
    process.exit(1);
  }
}

main();
```

### search-google.js

```javascript
#!/usr/bin/env node

/**
 * 搜索 Google（自动清理标签页）- v2
 * 用法: node search-google.js "搜索关键词"
 */

const BrowserManager = require('./browser-manager.v2');

const keyword = process.argv[2] || 'OpenClaw 浏览器自动化';

async function main() {
  const browser = new BrowserManager(process.env.BROWSER_PROFILE || 'openclaw', {
    timeout: 30000,
    retries: 2
  });
  
  try {
    console.log(`🔍 执行 Google 搜索: ${keyword}`);
    
    await browser.start();
    
    // 打开 Google
    await browser.open('https://www.google.com');
    await browser.waitForLoadState('domcontentloaded'); // 智能等待
    
    // 获取快照定位搜索框和按钮
    const snapshot = await browser.snapshot('ai', 150);
    
    // 解析搜索框（combobox "搜索" 或 "Search"）
    const inputMatch = snapshot.match(/combobox[^\n]*\[ref=(e\d+)\]/i) ||
                       snapshot.match(/input[^\\n]*\[ref=(e\d+)\][^\\n]*search/i);
    
    if (!inputMatch) {
      throw new Error('未找到搜索框');
    }
    
    const inputRef = inputMatch[1];
    
    // 输入关键词
    await browser.type(inputRef, keyword);
    
    // 按回车（Google 搜索框支持回车提交）
    await browser.press('Enter');
    console.log('✅ 搜索完成');
    
    // 等待结果加载
    await browser.waitForLoadState('networkidle', 10000);
    
    // 截图
    const screenshotPath = await browser.screenshot();
    console.log('📸 截图:', screenshotPath);
    
    // 导出 PDF
    await browser.pdf();
    
    console.log('🎉 搜索完成！正在清理...');
    
    // 关闭所有标签页并停止浏览器（v2 会自动清理）
    await browser.cleanup();
    
  } catch (e) {
    browser.logger.error('搜索失败', { error: e.message });
    await browser.cleanup();
    process.exit(1);
  }
}

main();
```

