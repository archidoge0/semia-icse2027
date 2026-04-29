---
name: antigravity-rotator
description: Google Antigravity 模型全自动运维方案。提供多账号自动轮换、优先级调度、会话热更新以及赛博朋克风仪表盘。使用场景包括：(1) 自动化管理多个 Antigravity 账号，(2) 监控配额并自动切换，(3) 在不重启会话的情况下更新模型。
---

# Antigravity Rotator (反重力轮换器) 🚀

本 Skill 旨在为 OpenClaw 提供一套确定性的 Google Antigravity 模型运维工作流。它将复杂的配额监控与自动化调度封装为简单的 Action。

## 🎯 触发场景 (When to use)
- 当用户拥有多个 Antigravity 账号且希望自动最大化利用配额时。
- 当主账号配额耗尽，需要**无感切换**（不重启会话）到备用账号时。
- 当需要实时可视化监控所有账号状态和轮换历史时。

## 🛠️ 快速部署流程 (Quick Start)

### 1. 环境初始化 (必须执行)
进入 Skill 目录并运行 setup 脚本：
```bash
cd skills/antigravity-rotator
node index.js --action=setup
```
> **作用**：自动探测 `openclaw` 和 `node` 路径，并生成适配你系统的 `config.json`。

### 2. 启动管理看板
```bash
node index.js --action=dashboard
```
- **地址**：`http://localhost:18090`
- **初始化账号**：进入页面点击右上角 **“同步凭证”**，脚本会自动扫描并加载你已通过 `openclaw models auth login` 登录的账号。

### 3. 配置定时任务 (Cron)
为了让轮换全自动运行，必须在系统 `crontab` 中配置驱动：
```cron
# 每 10 分钟自动检查一次
*/10 * * * * [NODE_PATH] [SKILL_PATH]/index.js --action=rotate >> [LOG_PATH]/cron-rotate.log 2>&1
```
*注：具体的路径请参考 `node index.js --action=setup` 运行后的输出结果。*

## 📝 核心配置项详解 (`config.json`)

| 参数 | 类型 | 说明 |
| :--- | :--- | :--- |
| `openclawBin` | String | **关键**。`openclaw` 的绝对路径。 |
| `modelPriority` | Array | 轮换优先级列表。排在前面的模型会被优先尝试。 |
| `quotas.low` | Number | 触发轮换的余量百分比阈值（建议 21）。 |
| `clientId` | String | (高级) Google OAuth 客户端 ID。默认为 Antigravity 通用 ID。 |
| `clientSecret` | String | (高级) Google OAuth 客户端密钥。 |
| `defaultProjectId` | String | (高级) Google 项目 ID，影响配额查询接口。 |

## 🌟 核心特性
- **会话热更新**：利用 OpenClaw Gateway API，在后台悄悄更换模型，用户正在进行的对话完全不受影响。
- **自动 Token 刷新**：内置 Token 刷新逻辑，确保长期运行无需手动重新登录。
- **模型激活 (Warmup)**：自动识别并激活“满血”但在计时外的模型，消除初次切换的延迟。
- **透明化日志**：看板实时展示轮换原因（如：调度更优模型、当前余量不足等）。

## 🤖 开发者资源
- **入口**: `index.js`
- **逻辑引擎**: `scripts/rotator.js` (配额查询与账号调度)
- **Web UI**: `scripts/dashboard.js` (基于 http 模块的极简服务器)
- **模板**: `assets/` 文件夹下包含详细的 JSON 模板和 Cron 示例。

---
*Antigravity Rotator - 你的 Antigravity 永不宕机* 🥵

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chocomintx",
  "slug": "antigravity-rotator",
  "displayName": "Publish Antigravity Rotator",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770417629152,
    "commit": "https://github.com/openclaw/skills/commit/b8ddbef940e7c2005bb8cddba0c6410f4decf91a"
  },
  "history": []
}
```

### assets/config.example.json

```json
{
  "//_comment_1": "【必填】你的 openclaw 可执行文件路径。运行 'node index.js --action=setup' 可尝试自动获取。",
  "openclawBin": "/usr/local/bin/openclaw",

  "//_comment_2": "【可选】仪表盘访问端口，默认 18090。",
  "dashboardPort": 18090,

  "//_comment_3": "【必填】模型优先级列表，从上往下优先级递减。",
  "modelPriority": [
    "google-antigravity/claude-sonnet-4-5",
    "google-antigravity/gemini-3-flash",
    "google-antigravity/gemini-3-pro-low",
    "google-antigravity/gemini-3-pro-high",
    "google-antigravity/claude-opus-4-5-thinking",
    "google-antigravity/claude-sonnet-4-5-thinking"
  ],

  "//_comment_4": "【监控账号】可以通过看板‘同步凭证’自动发现，也可以在此手动填入 Gmail 地址。",
  "accounts": [],

  "//_comment_5": "【高级配置】Google OAuth 凭证。通常无需修改，除非你有自己的项目。",
  "clientId": "1071006060591-tmhssin2h21lcre235vtolojh4g403ep.apps.googleusercontent.com",
  "clientSecret": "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",
  "defaultProjectId": "bamboo-precept-lgxtn",

  "//_comment_6": "【阈值设置】当模型配额低于此百分比时触发轮换。",
  "quotas": {
    "low": 21
  },

  "//_comment_7": "【路径配置】通常无需修改。系统会自动在你的 .openclaw 目录下寻找文件。",
  "paths": {
    "home": null,
    "authProfiles": ".openclaw/agents/main/agent/auth-profiles.json",
    "statusDb": ".openclaw/workspace/memory/model-status.json",
    "rotationLog": ".openclaw/workspace/memory/rotation.log",
    "rotationState": ".openclaw/workspace/memory/rotation-state.json"
  }
}
```

### assets/crontab.sample.txt

```text
*/10 * * * * /home/chocomint/.nvm/versions/node/v24.13.0/bin/node /home/chocomint/.openclaw/workspace/skills/antigravity-rotator/index.js --action=rotate >> /tmp/antigravity-rotate.log 2>&1
```

### index.js

```javascript
#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const Rotator = require('./scripts/rotator');
const Dashboard = require('./scripts/dashboard');

// 1. Load Config
const configPath = path.resolve(__dirname, 'config.json');
const exampleConfigPath = path.resolve(__dirname, 'assets/config.example.json');

if (!fs.existsSync(configPath)) {
    if (fs.existsSync(exampleConfigPath)) {
        console.log("ℹ️ Config file not found. Creating default config from example...");
        fs.copyFileSync(exampleConfigPath, configPath);
    } else {
        console.error("❌ config.json not found and no example available.");
        process.exit(1);
    }
}

const config = JSON.parse(fs.readFileSync(configPath, 'utf8'));

// 2. Parse Args
const args = process.argv.slice(2);
let action = 'rotate'; // default

args.forEach(arg => {
    if (arg.startsWith('--action=')) {
        action = arg.split('=')[1];
    }
});

// 3. Execute
(async () => {
    if (action === 'setup') {
        console.log("🛠️ Antigravity Rotator Setup Helper");
        const { execSync } = require('child_process');
        try {
            const openclawPath = execSync('which openclaw', { encoding: 'utf8' }).trim();
            const nodePath = process.execPath;
            console.log(`\nFound openclaw at: ${openclawPath}`);
            console.log(`Found node at: ${nodePath}`);
            
            config.openclawBin = openclawPath;
            fs.writeFileSync(configPath, JSON.stringify(config, null, 2));
            
            console.log("\n✅ config.json has been updated with your local paths.");
            console.log("\nNext steps:");
            console.log(`1. Run dashboard: node ${path.relative(process.cwd(), __filename)} --action=dashboard`);
            console.log(`2. Setup cron (recommended):`);
            console.log(`   */10 * * * * ${nodePath} ${path.resolve(__filename)} --action=rotate >> /tmp/antigravity-rotate.log 2>&1`);
        } catch (e) {
            console.error("\n❌ Could not automatically find openclaw. Please set 'openclawBin' in config.json manually.");
        }
        return;
    }
    
    if (action === 'rotate') {
        const rotator = new Rotator(config);
        await rotator.run();
    } else if (action === 'dashboard') {
        const dashboard = new Dashboard(config);
        dashboard.start();
    } else {
        console.error(`Unknown action: ${action}`);
        console.log("Available actions: --action=rotate, --action=dashboard");
    }
})();
```

### package.json

```json
{
  "name": "antigravity-rotator",
  "version": "1.1.0",
  "description": "Google Antigravity 模型自动轮换引擎与看板。支持多账号余额监控、优先级调度、VIP 自动热更以及赛博朋克风格仪表盘。",
  "main": "index.js",
  "author": "Antigravity",
  "license": "MIT"
}
```

### scripts/dashboard.js

```javascript
const fs = require('fs');
const http = require('http');
const path = require('path');
const { exec, execSync } = require('child_process');

class Dashboard {
    constructor(config) {
        this.config = config;
        this.configPath = path.resolve(__dirname, '../config.json');
        this.home = config.paths.home || process.env.HOME;
        
        this.paths = {
            authProfiles: path.resolve(this.home, config.paths.authProfiles),
            statusDb: path.resolve(this.home, config.paths.statusDb),
            rotationLog: path.resolve(this.home, config.paths.rotationLog),
            rotationState: path.resolve(this.home, config.paths.rotationState)
        };

        // Path handling
        this.openclawBin = config.openclawBin;
        if (!this.openclawBin) {
            try { this.openclawBin = execSync('which openclaw', { encoding: 'utf8' }).trim(); } catch(e) {}
        }

        // Inject PATH for node/openclaw compatibility
        const nodeBinPath = path.dirname(process.execPath);
        process.env.PATH = nodeBinPath + ':' + process.env.PATH;

        this.getCoreModels = () => {
            const priority = this.config.modelPriority || [];
            return priority.slice(0, 3);
        };
    }

    readJson(p) { try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch { return {}; } }
    writeJson(p, d) { fs.writeFileSync(p, JSON.stringify(d, null, 2)); }

    getActiveAccount() {
        try {
            const authData = this.readJson(this.paths.authProfiles);
            const vip = authData.profiles?.['google-antigravity:vip_rotation'];
            if (!vip?.access) return null;
            for (const acc of this.config.accounts) {
                const realKey = `google-antigravity:${acc}`;
                if (authData.profiles?.[realKey]?.access === vip.access) return acc;
            }
        } catch (e) { }
        return null;
    }

    getRotationLogs() {
        try {
            const content = fs.readFileSync(this.paths.rotationLog, 'utf8');
            const lines = content.trim().split('\n').slice(-100).reverse();
            return lines.map(line => {
                const match = line.match(/\[(.*?)\] (.*)/);
                if (match) {
                    let time = match[1];
                    let msg = match[2];
                    try { if (time.includes('T') || time.includes('-')) time = new Date(time).toLocaleTimeString('zh-CN'); } catch(e) {}
                    return { time, message: msg };
                }
                return { time: '', message: line };
            });
        } catch (e) { return []; }
    }

    async getDetailedLog() {
        try {
            const cronLog = path.join(this.home, '.openclaw/workspace/memory/cron-rotate.log');
            if (fs.existsSync(cronLog)) {
                const content = fs.readFileSync(cronLog, 'utf8');
                const lastPart = content.slice(-20000);
                const sections = lastPart.split(/=== (余量查询 & 自动轮换|Antigravity Rotator Engine)/);
                if (sections.length > 1) return '=== ' + sections.pop();
                return lastPart;
            }
        } catch (e) {}
        return '暂无详细日志数据。';
    }

    formatTimeLeft(resetAt) {
        const now = Date.now();
        const diff = resetAt - now;
        if (diff <= 0) return '已满';
        const hours = Math.floor(diff / (1000 * 60 * 60));
        const mins = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
        return hours > 0 ? `${hours}时 ${mins}分` : `${mins}分钟`;
    }

    generateHTML() {
        const statusDb = this.readJson(this.paths.statusDb);
        const logs = this.getRotationLogs();
        const now = new Date().toLocaleString('zh-CN', { timeZone: 'Asia/Shanghai' });

        let activeAccount = null;
        let activeModel = null;
        if (this.openclawBin) {
            try {
                const statusJson = execSync(`${this.openclawBin} gateway call status --params "{}" --json`, { encoding: 'utf8' });
                const realStatus = JSON.parse(statusJson);
                const mainSession = realStatus.sessions?.recent?.find(s => s.key === 'agent:main:main');
                activeModel = mainSession?.model;
            } catch (e) {}
        }

        activeAccount = this.getActiveAccount();
        const coreModelKeys = this.getCoreModels();
        const allModelKeys = this.config.modelPriority || [];

        let accountCards = '';
        for (const acc of this.config.accounts) {
            if (!acc || typeof acc !== 'string' || !acc.includes('@')) continue;
            const isActive = acc === activeAccount;
            const shortName = acc.split('@')[0];
            let modelsHtml = '';
            let lastUpdated = 0;

            for (const modelKey of coreModelKeys) {
                const key = `${acc}:${modelKey}`;
                const info = statusDb[key];
                if (!info) continue;
                const quota = info.quota || 0;
                const resetText = info.resetAt ? this.formatTimeLeft(info.resetAt) : '-';
                if (info.updatedAt > lastUpdated) lastUpdated = info.updatedAt;
                let barClass = quota < 20 ? 'bar-critical' : (quota < 50 ? 'bar-warning' : 'bar-high');
                const displayName = modelKey.replace('google-antigravity/', '');
                const isModelCurrentlyActive = isActive && (activeModel === modelKey || activeModel === modelKey.split('/').pop());

                modelsHtml += `
                <div class="model-row ${isModelCurrentlyActive ? 'active-model-row' : ''}">
                    <div class="model-info">
                        <span class="model-name">${displayName} ${isModelCurrentlyActive ? '🔥' : ''}</span>
                        <span class="model-quota">${quota}%</span>
                    </div>
                    <div class="progress-bg"><div class="progress-bar ${barClass}" style="width: ${quota}%"></div></div>
                    <div class="model-meta">重置: ${resetText}</div>
                </div>`;
            }

            const updateTimeStr = lastUpdated ? new Date(lastUpdated).toLocaleTimeString() : '无数据';
            accountCards += `
            <div class="card ${isActive ? 'active-card' : ''}">
                <div class="card-header">
                    <div class="account-name">${isActive ? '🟢' : '⚫'} ${shortName}</div>
                    ${isActive ? '<span class="badge">正在使用</span>' : ''}
                    <button class="delete-btn" onclick="confirmRemoveAccount('${acc}')" title="移除监控">×</button>
                </div>
                <div class="card-body">${modelsHtml || '<div style="color: #666; font-size: 0.8rem;">暂无配额数据</div>'}</div>
                <div class="card-footer">更新: ${updateTimeStr}</div>
            </div>`;
        }

        let priorityHtml = allModelKeys.map((m, i) => {
            const displayName = m.replace('google-antigravity/', '');
            return `
            <div class="priority-item" data-model="${m}" data-index="${i}">
                <span class="priority-label">${i + 1}. ${displayName}</span>
                <div class="priority-controls">
                    <button onclick="moveUp(this)" ${i === 0 ? 'disabled' : ''}>↑</button>
                    <button onclick="moveDown(this)" ${i === allModelKeys.length - 1 ? 'disabled' : ''}>↓</button>
                </div>
            </div>`;
        }).join('');

        let logsHtml = logs.map(l => `
            <div class="log-entry" onclick="viewLogDetail()">
                <span class="log-time">${l.time || ''}</span>
                <span class="log-msg">${l.message}</span>
                <span class="log-arrow">›</span>
            </div>
        `).join('');

        return `
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Antigravity 矩阵看板</title>
    <style>
        :root { --bg: #05050a; --card-bg: rgba(20, 20, 35, 0.6); --active-border: #00ff9d; --text: #e0e0e0; --text-dim: #808080; --bar-bg: #151525; --high: #00ff9d; --warn: #ffcc00; --crit: #ff0055; --accent: #00f260; --cyber-blue: #00d2ff; }
        * { box-sizing: border-box; }
        body { background-color: var(--bg); background-image: radial-gradient(circle at 50% 50%, #101025 0%, #05050a 100%); color: var(--text); font-family: 'JetBrains Mono', 'Inter', "Microsoft YaHei", monospace; margin: 0; padding: 20px; overflow-x: hidden; }
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: rgba(0,0,0,0.2); }
        ::-webkit-scrollbar-thumb { background: #333; border-radius: 3px; }
        ::-webkit-scrollbar-thumb:hover { background: var(--accent); box-shadow: 0 0 10px var(--accent); }
        .cyber-scroll { scrollbar-width: thin; scrollbar-color: #333 transparent; }
        .container { max-width: 1400px; margin: 0 auto; }
        .header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 30px; border-bottom: 1px solid rgba(255,255,255,0.05); padding-bottom: 15px; }
        .title-group { display: flex; align-items: baseline; gap: 20px; }
        .title { font-size: 1.6rem; font-weight: 800; letter-spacing: 1px; background: linear-gradient(90deg, #00f260, #00d2ff); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .status-pill { font-size: 0.7rem; padding: 2px 10px; border-radius: 20px; background: rgba(0, 255, 157, 0.05); color: var(--accent); border: 1px solid rgba(0, 255, 157, 0.2); font-weight: 700; }
        .top-actions { display: flex; gap: 10px; align-items: center; }
        .btn-add-small { background: rgba(255,255,255,0.05); color: #fff; border: 1px solid #444; padding: 6px 15px; border-radius: 6px; font-size: 0.75rem; font-weight: 700; cursor: pointer; transition: all 0.2s; }
        .btn-add-small:hover { background: var(--accent); color: #000; border-color: var(--accent); box-shadow: 0 0 15px rgba(0,242,96,0.3); }
        .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-bottom: 30px; }
        .card { background: var(--card-bg); backdrop-filter: blur(10px); border-radius: 12px; padding: 18px; border: 1px solid #222; transition: all 0.3s ease; position: relative; }
        .card:hover { transform: translateY(-3px); border-color: #444; box-shadow: 0 10px 30px rgba(0,0,0,0.6); }
        .active-card { border: 1px solid rgba(0, 255, 157, 0.4); background: rgba(0, 255, 157, 0.02); }
        .card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px; }
        .account-name { font-size: 1rem; font-weight: 700; color: #fff; }
        .badge { background: rgba(0, 255, 157, 0.1); color: var(--active-border); padding: 2px 8px; border-radius: 4px; font-size: 0.6rem; font-weight: 800; }
        .model-row { margin-bottom: 12px; padding: 4px; }
        .model-info { display: flex; justify-content: space-between; margin-bottom: 5px; font-size: 0.8rem; font-weight: 600; }
        .progress-bg { background: var(--bar-bg); height: 4px; border-radius: 2px; overflow: hidden; }
        .progress-bar { height: 100%; border-radius: 2px; transition: width 1s ease; }
        .bar-high { background: var(--high); }
        .bar-warning { background: var(--warn); }
        .bar-critical { background: var(--crit); }
        .model-meta { font-size: 0.65rem; color: var(--text-dim); text-align: right; margin-top: 3px; }
        .card-footer { margin-top: 10px; padding-top: 8px; border-top: 1px solid rgba(255,255,255,0.03); font-size: 0.65rem; color: var(--text-dim); }
        .dashboard-main { display: grid; grid-template-columns: 350px 1fr; gap: 20px; }
        .side-box { background: var(--card-bg); border-radius: 12px; border: 1px solid #222; padding: 20px; display: flex; flex-direction: column; }
        .section-title { font-size: 0.9rem; font-weight: 800; margin-bottom: 15px; color: #888; text-transform: uppercase; letter-spacing: 1px; display: flex; align-items: center; }
        .section-title::before { content: ''; width: 3px; height: 14px; background: var(--accent); margin-right: 8px; }
        .priority-item { display: flex; justify-content: space-between; align-items: center; padding: 10px 12px; background: rgba(0,0,0,0.2); margin-bottom: 8px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.02); }
        .priority-label { font-size: 0.8rem; }
        .priority-controls button { background: #1a1a25; color: #aaa; border: 1px solid #333; padding: 2px 8px; border-radius: 4px; cursor: pointer; margin-left: 3px; font-size: 0.7rem; }
        .priority-controls button:hover:not(:disabled) { color: var(--accent); border-color: var(--accent); }
        .log-container { flex-grow: 1; overflow-y: auto; max-height: 500px; padding-right: 10px; }
        .log-entry { font-size: 0.75rem; padding: 8px 10px; border-bottom: 1px solid rgba(255,255,255,0.03); display: flex; align-items: center; cursor: pointer; border-radius: 4px; margin-bottom: 2px; }
        .log-entry:hover { background: rgba(255,255,255,0.03); }
        .log-time { color: var(--text-dim); width: 80px; flex-shrink: 0; }
        .log-msg { color: #bbb; flex-grow: 1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
        .delete-btn { background: none; border: none; color: #555; font-size: 1.2rem; cursor: pointer; transition: color 0.2s; }
        .delete-btn:hover { color: var(--crit); }
        #modal-overlay { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.8); backdrop-filter: blur(5px); z-index: 1000; display: none; align-items: center; justify-content: center; opacity: 0; transition: opacity 0.2s; }
        #modal-box { background: #0f0f1a; border: 1px solid #333; border-radius: 12px; width: 90%; max-width: 600px; max-height: 85vh; display: flex; flex-direction: column; transform: translateY(10px); transition: transform 0.2s; }
        .modal-header { padding: 15px 20px; border-bottom: 1px solid #222; display: flex; justify-content: space-between; align-items: center; }
        .modal-title { font-size: 1rem; font-weight: 800; color: var(--accent); }
        .modal-body { padding: 20px; overflow-y: auto; color: #ccc; font-size: 0.9rem; line-height: 1.6; }
        .modal-footer { padding: 12px 20px; border-top: 1px solid #222; display: flex; justify-content: flex-end; gap: 10px; }
        .modal-btn { padding: 8px 16px; border-radius: 6px; border: none; font-weight: 700; cursor: pointer; font-size: 0.8rem; }
        .modal-btn-primary { background: var(--accent); color: #000; }
        .modal-btn-secondary { background: #222; color: #eee; }
        .visible { display: flex !important; opacity: 1 !important; }
        .visible #modal-box { transform: translateY(0) !important; }
        .code-block { background: #000; padding: 15px; border-radius: 8px; color: #0f0; position: relative; border: 1px solid #222; margin: 10px 0; font-size: 0.8rem; word-break: break-all; }
        .copy-tag { position: absolute; top: 8px; right: 8px; background: rgba(0,255,157,0.1); color: var(--accent); font-size: 0.6rem; padding: 2px 6px; border-radius: 4px; border: 1px solid var(--accent); cursor: pointer; }
        .btn-rotate-fixed { position: fixed; bottom: 25px; right: 25px; width: 50px; height: 50px; background: var(--accent); color: #000; border: none; border-radius: 50%; display: flex; align-items: center; justify-content: center; cursor: pointer; box-shadow: 0 0 20px rgba(0,255,157,0.3); transition: all 0.3s; z-index: 99; }
        .btn-rotate-fixed:hover { transform: rotate(180deg) scale(1.1); }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="title-group">
                <div class="title">Antigravity 矩阵看板</div>
                <div class="status-pill">● 在线</div>
            </div>
            <div class="top-actions">
                <span style="font-size: 0.7rem; color: #555; margin-right: 15px;" id="live-clock">${now}</span>
                <button class="btn-add-small" onclick="syncAccounts()">同步凭证</button>
                <button class="btn-add-small" onclick="startOAuth()" style="background: var(--accent); color: #000; border-color: var(--accent);">+ 添加账号</button>
            </div>
        </div>
        
        <div class="grid">${accountCards}</div>

        <div class="dashboard-main">
            <div class="side-box">
                <div class="section-title">优先级序列</div>
                <div id="priority-list" style="flex-grow: 1;">${priorityHtml}</div>
                <button onclick="savePriority()" style="width: 100%; margin-top: 15px; background: #222; color: var(--accent); border: 1px solid var(--accent); padding: 10px; border-radius: 8px; cursor: pointer; font-weight: 800; font-size: 0.75rem;">保存配置</button>
                <div id="priority-status" style="font-size: 0.6rem; margin-top: 8px; text-align: center;"></div>
            </div>
            
            <div class="side-box">
                <div class="section-title">轮换日志记录</div>
                <div class="log-container cyber-scroll" id="log-list">${logsHtml}</div>
            </div>
        </div>
    </div>

    <button class="btn-rotate-fixed" onclick="triggerRotate()" title="强制执行轮换">🚀</button>

    <div id="modal-overlay"><div id="modal-box"><div class="modal-header"><div class="modal-title" id="modal-title"></div><button onclick="closeModal()" style="background:none;border:none;color:#555;font-size:1.5rem;cursor:pointer;">×</button></div><div class="modal-body" id="modal-body"></div><div class="modal-footer" id="modal-footer"></div></div></div>

    <script>
        let priorityChanged = false;
        function showModal(title, content, options = {}) {
            document.getElementById('modal-title').textContent = title;
            document.getElementById('modal-body').innerHTML = content;
            const footer = document.getElementById('modal-footer'); footer.innerHTML = '';
            if (options.buttons) {
                options.buttons.forEach(btn => {
                    const b = document.createElement('button'); b.className = 'modal-btn ' + (btn.primary ? 'modal-btn-primary' : 'modal-btn-secondary'); b.textContent = btn.text;
                    b.onclick = () => { if (btn.onclick) btn.onclick(); if (!btn.keepOpen) closeModal(); }; footer.appendChild(b);
                });
            } else { footer.innerHTML = '<button class="modal-btn modal-btn-secondary" onclick="closeModal()">好的</button>'; }
            document.getElementById('modal-overlay').classList.add('visible');
        }
        function closeModal() { document.getElementById('modal-overlay').classList.remove('visible'); }
        function moveUp(btn) { const item = btn.closest('.priority-item'); const prev = item.previousElementSibling; if (prev) { item.parentNode.insertBefore(item, prev); updatePriorityLabels(); markChanged(); } }
        function moveDown(btn) { const item = btn.closest('.priority-item'); const next = item.nextElementSibling; if (next) { item.parentNode.insertBefore(next, item); updatePriorityLabels(); markChanged(); } }
        function updatePriorityLabels() {
            const items = document.querySelectorAll('#priority-list .priority-item');
            items.forEach((item, i) => {
                const label = item.querySelector('.priority-label');
                const text = label.textContent.replace(/^[0-9]+\\.\\s*/, '');
                label.textContent = (i + 1) + '. ' + text;
                const buttons = item.querySelectorAll('button'); buttons[0].disabled = (i === 0); buttons[1].disabled = (i === items.length - 1);
            });
        }
        function markChanged() { priorityChanged = true; document.getElementById('priority-status').textContent = '⚠️ 有未保存的更改'; document.getElementById('priority-status').style.color = 'var(--warn)'; }
        async function savePriority() {
            if (!priorityChanged) return;
            const items = document.querySelectorAll('#priority-list .priority-item');
            const newOrder = Array.from(items).map(item => item.dataset.model);
            try {
                await apiCall('setPriority', { order: newOrder });
                priorityChanged = false; document.getElementById('priority-status').textContent = '✅ 已保存'; document.getElementById('priority-status').style.color = 'var(--high)';
            } catch (e) { showModal('错误', e.message); }
        }
        async function apiCall(action, data) {
            const res = await fetch('/api', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ action, ...data }) });
            const result = await res.json(); if (result.success) return result; throw new Error(result.message || '操作失败');
        }
        function confirmRemoveAccount(email) {
            showModal('确认移除', '<p>确定要从监控列表中移除账号 <strong>' + email + '</strong> 吗？</p>', {
                buttons: [{ text: '取消' }, { text: '确定移除', primary: true, onclick: () => apiCall('removeAccount', { email }).then(() => location.reload()) }]
            });
        }
        function triggerRotate() { apiCall('triggerRotate', {}).then(() => showModal('成功', '轮换指令已发出。')); }
        function startOAuth() {
            const content = '<p>请在终端运行以下命令完成授权：</p><div class="code-block">openclaw models auth login --provider google-antigravity<span class="copy-tag" onclick="copyText(\\'openclaw models auth login --provider google-antigravity\\')">复制命令</span></div><p style="font-size:0.8rem;color:#888;">完成后点击下方按钮同步账号信息。</p>';
            showModal('添加账号', content, { buttons: [{ text: '取消' }, { text: '我已完成登录 - 立即同步', primary: true, onclick: () => syncAccounts() }] });
        }
        function copyText(text) { navigator.clipboard.writeText(text).then(() => alert('已复制到剪贴板！')); }
        function syncAccounts() {
            apiCall('syncAccounts', {}).then(result => {
                if (result.added > 0) { showModal('同步完成', '<p>成功发现并添加了 ' + result.added + ' 个新账号凭证。</p>', { buttons: [{ text: '刷新', primary: true, onclick: () => location.reload() }] }); }
                else { showModal('同步完成', '未发现新凭证。'); }
            }).catch(err => showModal('同步失败', err.message));
        }
        async function viewLogDetail() {
            try { const result = await apiCall('getDetailedLog', {}); showModal('轮换日志详情 - 完整输出', '<pre style="background:#000;padding:15px;border-radius:10px;font-size:0.7rem;overflow-x:auto;border:1px solid #222;color:#8f8;line-height:1.4;">' + result.log + '</pre>'); }
            catch (e) { showModal('错误', '无法获取日志。'); }
        }
        setInterval(() => { document.getElementById('live-clock').textContent = new Date().toLocaleString('zh-CN'); }, 1000);
        setTimeout(() => location.reload(), 60000);
    </script>
</body>
</html>`;
    }

    start() {
        const port = this.config.dashboardPort || 18090;
        const server = http.createServer(async (req, res) => {
            if (req.url === '/' && req.method === 'GET') {
                res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
                res.end(this.generateHTML());
            } else if (req.url === '/api' && req.method === 'POST') {
                let body = '';
                req.on('data', chunk => body += chunk);
                req.on('end', async () => {
                    try {
                        const data = JSON.parse(body);
                        const result = await this.handleApi(data);
                        res.writeHead(200, { 'Content-Type': 'application/json' });
                        res.end(JSON.stringify(result));
                    } catch (e) {
                        res.writeHead(400);
                        res.end(JSON.stringify({ success: false, message: e.message }));
                    }
                });
            } else {
                res.writeHead(404);
                res.end('Not Found');
            }
        });
        server.listen(port, '0.0.0.0', () => { console.log(`\n🔮 Antigravity Dashboard started on http://0.0.0.0:${port}`); });
    }

    async handleApi(data) {
        const { action } = data;
        let changed = false;
        const currentConfig = this.readJson(this.configPath);

        if (action === 'addAccount') {
            if (!currentConfig.accounts.includes(data.email)) { currentConfig.accounts.push(data.email); changed = true; }
        } else if (action === 'removeAccount') {
            currentConfig.accounts = currentConfig.accounts.filter(a => a !== data.email); changed = true;
        } else if (action === 'syncAccounts') {
            const authData = this.readJson(this.paths.authProfiles);
            const antigravityAccounts = Object.keys(authData.profiles || {}).filter(k => k.startsWith('google-antigravity:')).map(k => k.replace('google-antigravity:', ''));
            let added = 0;
            for (const email of antigravityAccounts) { if (!currentConfig.accounts.includes(email)) { currentConfig.accounts.push(email); added++; changed = true; } }
            if (added > 0) { this.writeJson(this.configPath, currentConfig); this.config = currentConfig; }
            return { success: true, added, accounts: antigravityAccounts };
        } else if (action === 'movePriority') {
            const { index, direction } = data;
            const newIndex = index + direction;
            if (newIndex >= 0 && newIndex < currentConfig.modelPriority.length) {
                const item = currentConfig.modelPriority.splice(index, 1)[0];
                currentConfig.modelPriority.splice(newIndex, 0, item); changed = true;
            }
        } else if (action === 'setPriority') {
            if (Array.isArray(data.order) && data.order.length > 0) { currentConfig.modelPriority = data.order; changed = true; }
        } else if (action === 'triggerRotate') {
            const indexPath = path.resolve(__dirname, '../index.js');
            exec(`node ${indexPath} --action=rotate`, (err, stdout) => { console.log('Manual rotation output:', stdout); });
            return { success: true, message: 'Rotation triggered' };
        } else if (action === 'getDetailedLog') {
            const log = await this.getDetailedLog();
            return { success: true, log };
        }

        if (changed) { this.writeJson(this.configPath, currentConfig); this.config = currentConfig; return { success: true }; }
        return { success: false, message: 'No action taken' };
    }
}

module.exports = Dashboard;
```

### scripts/rotator.js

```javascript
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

class Rotator {
    constructor(config) {
        this.config = config;
        this.home = config.paths.home || process.env.HOME;
        
        this.paths = {
            authProfiles: path.resolve(this.home, config.paths.authProfiles),
            statusDb: path.resolve(this.home, config.paths.statusDb),
            rotationLog: path.resolve(this.home, config.paths.rotationLog),
            rotationState: path.resolve(this.home, config.paths.rotationState),
            dashboardConfig: path.resolve(__dirname, '../config.json')
        };

        // API Configuration (configurable via config.json)
        this.QUOTA_API_URL = 'https://daily-cloudcode-pa.sandbox.googleapis.com/v1internal:fetchAvailableModels';
        this.REFRESH_TOKEN_URL = 'https://oauth2.googleapis.com/token';
        
        // OAuth Credentials (from config or hardcoded Antigravity defaults)
        this.CLIENT_ID = config.clientId || '1071006060591-tmhssin2h21lcre235vtolojh4g403ep.apps.googleusercontent.com';
        this.CLIENT_SECRET = config.clientSecret || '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';
        this.DEFAULT_PROJECT_ID = config.defaultProjectId || 'bamboo-precept-lgxtn';
        
        this.VIP_KEY = 'google-antigravity:vip_rotation';
        this.threshold = (config.quotas && config.quotas.low) || 21;
        
        // Path handling
        this.openclawBin = config.openclawBin; 
        if (!this.openclawBin) {
            try { this.openclawBin = execSync('which openclaw', { encoding: 'utf8' }).trim(); } catch(e) {}
        }
        
        // Inject PATH for node/openclaw compatibility
        const nodeBinPath = path.dirname(process.execPath);
        process.env.PATH = nodeBinPath + ':' + process.env.PATH;
    }

    readJson(p) { try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch { return {}; } }
    writeJson(p, d) { fs.writeFileSync(p, JSON.stringify(d, null, 2)); }
    appendLog(msg) {
        try { fs.appendFileSync(this.paths.rotationLog, `[${new Date().toISOString()}] ${msg}\n`, 'utf8'); } catch { }
    }
    shortEmail(email) { return email.split('@')[0]; }

    async refreshAccessToken(refreshToken) {
        const postData = new URLSearchParams({
            client_id: this.CLIENT_ID,
            client_secret: this.CLIENT_SECRET,
            refresh_token: refreshToken,
            grant_type: 'refresh_token'
        }).toString();
        const cmd = `curl -s --connect-timeout 10 --retry 1 -X POST "${this.REFRESH_TOKEN_URL}" -d "${postData}"`;
        try {
            const output = execSync(cmd, { encoding: 'utf8', timeout: 35000 });
            const json = JSON.parse(output);
            if (json.access_token) return json.access_token;
            throw new Error(json.error_description || 'Token refresh failed');
        } catch (e) { throw new Error(`Refresh Failed: ${e.message}`); }
    }

    async fetchAccountQuota(accessToken, projectId) {
        const headers = { 'Authorization': `Bearer ${accessToken}`, 'Content-Type': 'application/json', 'User-Agent': 'antigravity/1.15.8 linux/x64' };
        const body = { project: projectId || this.DEFAULT_PROJECT_ID };
        const headerArgs = Object.entries(headers).map(([k, v]) => `-H "${k}: ${v}"`).join(' ');
        const bodyStr = JSON.stringify(body).replace(/"/g, '\\"');
        const cmd = `curl -s --connect-timeout 10 --retry 1 -X POST "${this.QUOTA_API_URL}" ${headerArgs} -d "${bodyStr}"`;
        try {
            const output = execSync(cmd, { encoding: 'utf8', timeout: 35000 });
            if (!output.trim()) throw new Error('Empty response');
            const data = JSON.parse(output);
            if (data.error) {
                if (data.error.code === 403) return { forbidden: true };
                throw new Error(data.error.message || data.error.status);
            }
            const quotas = {};
            for (const [mId, info] of Object.entries(data.models || {})) {
                const fullKey = `google-antigravity/${mId}`;
                const qI = info.quotaInfo;
                const rT = qI && qI.resetTime ? new Date(qI.resetTime).getTime() : 0;
                let pct = 100;
                if (qI) {
                    if (qI.remainingFraction !== undefined) pct = Math.round(qI.remainingFraction * 100);
                    else if (rT > Date.now()) pct = 0;
                }
                quotas[fullKey] = { quota: pct, resetAt: rT, updatedAt: Date.now() };
            }
            return quotas;
        } catch (e) { throw new Error(`Quota Fetch Failed: ${e.message}`); }
    }

    async run() {
        if (!this.openclawBin) { console.error('❌ openclaw binary not found. Please run "node index.js --action=setup".'); return; }
        console.log(`=== Antigravity Rotator Engine [${new Date().toLocaleTimeString()}] ===\n`);
        const authData = this.readJson(this.paths.authProfiles);
        const modelPriority = this.config.modelPriority || [];
        const accounts = this.config.accounts || [];
        if (accounts.length === 0) { console.log('⚠️ No accounts.'); return; }

        console.log(`📋 Accounts: ${accounts.map(a => this.shortEmail(a)).join(', ')}`);
        console.log(`📋 Priority: ${modelPriority.map(m => m.split('/').pop()).join(' > ')}\n`);

        let currentModel = null;
        try {
            const statusOutput = execSync(`${this.openclawBin} gateway call status --params "{}" --json`, { encoding: 'utf8' });
            const status = JSON.parse(statusOutput);
            currentModel = status.sessions?.recent?.find(s => s.key === 'agent:main:main')?.model || status.sessions?.defaults?.model;
            if (currentModel) console.log(`📡 Current Session Model: ${currentModel}`);
        } catch (e) { }

        if (!currentModel) currentModel = modelPriority[0];
        if (!currentModel.includes('/')) {
            const full = `google-antigravity/${currentModel}`;
            if (modelPriority.includes(full)) currentModel = full;
        }

        const currentVip = authData.profiles?.[this.VIP_KEY];
        let currentEmail = accounts[0];
        for (const acc of accounts) {
            if (authData.profiles[`google-antigravity:${acc}`]?.access === currentVip?.access) {
                currentEmail = acc; break;
            }
        }

        if (!currentModel.startsWith('google-antigravity/')) {
            console.log(`ℹ️ Non-Antigravity model (${currentModel}). Skipping.`); return;
        }

        console.log(`Current: ${this.shortEmail(currentEmail)} | ${currentModel}\n`);

        const statusDb = this.readJson(this.paths.statusDb) || {};
        let success = 0;
        let authUpdated = false;

        for (const email of accounts) {
            const profile = authData.profiles?.[`google-antigravity:${email}`];
            if (!profile) continue;
            try {
                let token = profile.access;
                const now = Date.now();
                if (!profile.expires || profile.expires < now + 300000) {
                    console.log(`🔄 ${this.shortEmail(email)}: Refreshing token...`);
                    token = await this.refreshAccessToken(profile.refresh);
                    authData.profiles[`google-antigravity:${email}`].access = token;
                    authData.profiles[`google-antigravity:${email}`].expires = now + 3600000;
                    if (currentVip && currentVip.refresh === profile.refresh) {
                        authData.profiles[this.VIP_KEY].access = token;
                        authData.profiles[this.VIP_KEY].expires = now + 3600000;
                    }
                    authUpdated = true;
                }
                console.log(`📡 ${this.shortEmail(email)}: Fetching quotas...`);
                const quotas = await this.fetchAccountQuota(token, profile.projectId);
                if (quotas.forbidden) continue;
                for (const [m, d] of Object.entries(quotas)) {
                    statusDb[`${email}:${m}`] = d;
                    console.log(`   ${m.split('/').pop()}: ${d.quota}%`);
                }
                success++;
            } catch (e) { console.log(`❌ ${this.shortEmail(email)}: ${e.message}`); }
        }

        if (authUpdated) this.writeJson(this.paths.authProfiles, authData);
        this.writeJson(this.paths.statusDb, statusDb);
        if (success === 0) return;

        let choice = null;
        const now = Date.now();
        for (const model of modelPriority) {
            const startIdx = accounts.indexOf(currentEmail);
            for (let i = 0; i < accounts.length; i++) {
                const acc = accounts[(Math.max(0, startIdx) + i) % accounts.length];
                const info = statusDb[`${acc}:${model}`];
                if (!info) continue;
                if (info.quota >= this.threshold || (info.resetAt && now > info.resetAt)) {
                    if (acc === currentEmail && model === currentModel) choice = { email: acc, model, reason: 'Maintain' };
                    else if (modelPriority.indexOf(model) < modelPriority.indexOf(currentModel)) choice = { email: acc, model, reason: 'Upgrade Model' };
                    else if ((statusDb[`${currentEmail}:${currentModel}`]?.quota || 0) < this.threshold) choice = { email: acc, model, reason: 'Quota Low' };
                    if (choice) break;
                }
            }
            if (choice) break;
        }

        if (!choice) return;
        if (choice.reason === 'Maintain') {
            console.log("\n✅ Status Quo: Maintaining current setup.");
        } else {
            this.performRotation(authData, choice, currentEmail, currentModel);
        }
        await this.warmup(statusDb, authData, modelPriority, accounts);
    }

    performRotation(authData, choice, currentEmail, currentModel) {
        const nextKey = `google-antigravity:${choice.email}`;
        authData.profiles[this.VIP_KEY] = { ...authData.profiles[nextKey], email: 'vip_rotation_active' };
        this.writeJson(this.paths.authProfiles, authData);

        try { execSync(`${this.openclawBin} models set ${choice.model}`); } catch (e) { }
        try {
            const patch = JSON.stringify({ key: 'agent:main:main', model: choice.model });
            execSync(`${this.openclawBin} gateway call sessions.patch --params '${patch}'`);
        } catch (e) { }

        this.writeJson(this.paths.rotationState, {
            lastRotation: Date.now(), previousAccount: currentEmail, newAccount: choice.email,
            previousModel: currentModel, newModel: choice.model, pendingNotification: true, reason: choice.reason
        });

        const zhReason = { 'Maintain': '维持', 'Upgrade Model': '调度更高优先级', 'Quota Low': '余量过低' }[choice.reason] || choice.reason;
        this.appendLog(`✅ 已轮换账号：${this.shortEmail(choice.email)} | 模型：${choice.model.split('/').pop()} | 原因：${zhReason}`);
        console.log(`\n✅ Rotation: ${this.shortEmail(currentEmail)} → ${this.shortEmail(choice.email)} (${zhReason})`);
    }

    async warmup(statusDb, authData, modelPriority, accounts) {
        const TOP = modelPriority.slice(0, 3);
        const toW = [];
        for (const acc of accounts) {
            for (const m of TOP) {
                const info = statusDb[`${acc}:${m}`];
                if (info && info.quota >= 100 && !info.resetAt) toW.push({ acc, m });
            }
        }
        if (toW.length === 0) return;
        console.log(`\n🔥 Warming up ${toW.length} models...`);
        for (const { acc, m } of toW) {
            try {
                const originalVip = authData.profiles[this.VIP_KEY];
                authData.profiles[this.VIP_KEY] = { ...authData.profiles[`google-antigravity:${acc}`], email: 'warmup_temp' };
                this.writeJson(this.paths.authProfiles, authData);
                const sId = `warmup-${Date.now()}`;
                execSync(`${this.openclawBin} gateway call sessions.patch --params '{"key":"agent:main:${sId}","model":"${m}"}'`);
                execSync(`timeout 10 ${this.openclawBin} agent --session-id ${sId} --message "1" --json 2>/dev/null || true`);
                if (originalVip) { authData.profiles[this.VIP_KEY] = originalVip; this.writeJson(this.paths.authProfiles, authData); }
                console.log(`   ✅ ${this.shortEmail(acc)} / ${m.split('/').pop()}`);
            } catch (e) { }
        }
    }
}

module.exports = Rotator;
```

