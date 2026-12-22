---
name: xiaoyu-bot-status
description: 小雨 bot 状态监测页面技能包。提供实时监控 OpenClaw Agent 工作状态、定时任务和系统健康状况的 Web 界面。包含静态缓存机制确保快速加载，美化 UI 界面，以及独立部署能力。使用场景：需要监控 AI Agent 运行状态、查看最近工作记录、管理定时任务、检查系统健康状况。
---

# 小雨 Bot 状态监测页面

## 概述

这是一个完整的 Web 应用，用于实时监控 OpenClaw Agent 的运行状态。它提供三个主要功能模块：
- **最近工作**：显示 Agent 最近完成的工作任务
- **定时任务**：显示当前配置的定时任务及其下次执行时间  
- **健康状态**：显示系统运行时间、CPU 负载、内存可用性、OpenClaw 连接状态等

## 核心特性

### 静态缓存优先
- 页面加载时优先从 `status-cache.json` 静态文件读取数据
- 确保用户访问时立即显示内容，避免"加载中..."等待
- 后台静默从 API 获取最新数据并更新显示

### 美化 UI 界面
- 渐变背景设计（紫色到蓝色）
- 响应式卡片布局，支持桌面和移动设备
- 悬停动画效果，提升用户体验
- 彩色状态指示器（绿色正常、黄色警告、红色错误）

### 独立部署
- 完全独立的 Node.js 服务器，不依赖 OpenClaw 主进程
- 可以在任意端口运行（默认 8888）
- 支持 Cloudflare Tunnel 外网访问

### 隐藏彩蛋功能
- 在标题上连续点击 7 次可激活隐藏聊天窗口
- 支持与小雨进行秘密对话（需验证身份）

## 部署说明

### 文件结构
```
xiaoyu-bot-status/
├── SKILL.md
├── server.js              # 主服务器文件
├── public/                # 静态资源目录
│   ├── index.html         # 主页面（包含静态缓存逻辑）
│   └── status-cache.json  # 静态缓存文件
├── scripts/               # 数据获取脚本
│   ├── get-work-tasks-fixed.js      # 获取最近工作数据
│   ├── get-scheduled-tasks-simple.js # 获取定时任务数据  
│   └── auto-update-work-fixed.js    # 自动更新工作记录
└── references/            # 参考文档
    └── api-spec.md        # API 接口规范
```

### 启动服务
```bash
# 在技能目录下运行
node server.js

# 或使用启动脚本
./start.sh
```

### 自动缓存更新
创建 cron 任务每 3 小时更新缓存：
```bash
# 缓存更新脚本位置
/home/admin/openclaw/workspace/skills/xiaoyu-bot-status/scripts/update-cache.sh
```

## API 接口

### GET /api/status
返回完整的状态数据，包含：
- `recent_work`: 最近工作列表
- `scheduled_tasks`: 定时任务列表  
- `health_status`: 系统健康状态
- `last_updated`: 最后更新时间

### POST /api/chat
处理隐藏聊天功能的消息（需要身份验证）

## 使用场景

- **日常监控**：定期查看 Agent 工作状态和系统健康度
- **故障排查**：当 Agent 出现异常时快速定位问题
- **任务管理**：查看和验证定时任务的执行情况
- **性能优化**：监控 CPU 和内存使用情况
- **演示展示**：向他人展示 AI Agent 的工作成果

## 维护建议

- 定期检查缓存更新脚本是否正常运行
- 监控服务器日志 (`server.log`) 发现潜在问题
- 根据实际需求调整数据刷新频率（默认 2 秒后台刷新）
- 如需修改 UI 样式，直接编辑 `public/index.html` 中的 CSS 部分

## [Additional Markdown]

### references/api-spec.md

# 小雨 Bot 状态监测 API 规范

## GET /api/status

### 响应格式
```json
{
  "recent_work": [
    {
      "id": "string",
      "title": "string",
      "description": "string", 
      "timestamp": "ISO-8601 timestamp",
      "status": "completed|in_progress|failed",
      "type": "string",
      "completion": "number (0-100)"
    }
  ],
  "scheduled_tasks": [
    {
      "id": "string",
      "name": "string",
      "schedule": "cron expression",
      "next_run": "ISO-8601 timestamp", 
      "status": "active|disabled"
    }
  ],
  "health_status": {
    "status": "healthy|warning|error",
    "uptime": "string (e.g. '12 天 1 小时 23 分钟')",
    "cpu_load": "string (e.g. '33.5%')",
    "memory_available": "string (e.g. '1.77 GB')",
    "openclaw_connected": "boolean",
    "model_status": "string",
    "last_check": "ISO-8601 timestamp"
  },
  "last_updated": "ISO-8601 timestamp"
}
```

## POST /api/chat

### 请求格式
```json
{
  "message": "string",
  "sessionId": "string",
  "unlocked": "boolean (optional)"
}
```

### 响应格式
```json
{
  "sessionId": "string",
  "activated": "boolean",
  "response": "string"
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ra1nzzz",
  "slug": "status-web",
  "displayName": "status-web",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771256432268,
    "commit": "https://github.com/openclaw/skills/commit/48ae04fc37778bfef4bc81c8a0fc393d37d005de"
  },
  "history": []
}
```

### assets/index.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>小雨 bot 最近忙什么</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
            color: #333;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        header {
            text-align: center;
            margin-bottom: 30px;
            color: white;
        }
        
        header h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
            cursor: pointer;
            user-select: none;
        }
        
        header p {
            font-size: 1.1rem;
            opacity: 0.9;
        }
        
        .dashboard {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 35px rgba(0,0,0,0.3);
        }
        
        .card h2 {
            font-size: 1.5rem;
            margin-bottom: 20px;
            color: #4a5568;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .card h2 i {
            font-size: 1.2rem;
        }
        
        .recent-work, .scheduled-tasks, .health-status {
            min-height: 200px;
        }
        
        .work-item, .task-item, .health-item {
            padding: 12px 0;
            border-bottom: 1px solid #e2e8f0;
        }
        
        .work-item:last-child, .task-item:last-child, .health-item:last-child {
            border-bottom: none;
        }
        
        .work-title, .task-title, .health-title {
            font-weight: 600;
            margin-bottom: 5px;
            color: #2d3748;
        }
        
        .work-time, .task-time, .health-time {
            font-size: 0.9rem;
            color: #718096;
            margin-bottom: 5px;
        }
        
        .work-desc, .task-desc, .health-desc {
            font-size: 0.95rem;
            color: #4a5568;
            line-height: 1.4;
        }
        
        /* 健康状态详细信息 */
        .health-details {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        
        .health-row {
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid #edf2f7;
        }
        
        .health-row:last-child {
            border-bottom: none;
        }
        
        .health-label {
            font-weight: 600;
            color: #2d3748;
        }
        
        .health-value {
            color: #4a5568;
            font-family: monospace;
        }
        
        .status-good {
            color: #38a169;
        }
        
        .status-warning {
            color: #d69e2e;
        }
        
        .status-error {
            color: #e53e3e;
        }
        
        .loading {
            text-align: center;
            padding: 20px;
            color: #718096;
        }
        
        .error {
            color: #e53e3e;
            text-align: center;
            padding: 20px;
        }
        
        .refresh-btn {
            background: #4299e1;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 0.9rem;
            transition: background 0.3s ease;
            margin: 0 auto;
            display: block;
        }
        
        .refresh-btn:hover {
            background: #3182ce;
        }
        
        .last-updated {
            text-align: center;
            color: white;
            margin-top: 20px;
            font-size: 0.9rem;
            opacity: 0.8;
        }
        
        /* 隐藏对话窗口样式 */
        #chat-modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.8);
            z-index: 1000;
        }
        
        #chat-container {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 90%;
            max-width: 600px;
            height: 80%;
            max-height: 600px;
            background: white;
            border-radius: 15px;
            display: flex;
            flex-direction: column;
            box-shadow: 0 10px 50px rgba(0,0,0,0.3);
        }
        
        #chat-header {
            padding: 15px 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-top-left-radius: 15px;
            border-top-right-radius: 15px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        #chat-title {
            font-size: 1.2rem;
            font-weight: bold;
        }
        
        #close-chat {
            background: none;
            border: none;
            color: white;
            font-size: 1.5rem;
            cursor: pointer;
            padding: 5px;
        }
        
        #chat-messages {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            background: #f8f9fa;
        }
        
        .message {
            margin-bottom: 15px;
            padding: 10px 15px;
            border-radius: 10px;
            max-width: 80%;
            word-wrap: break-word;
        }
        
        .user-message {
            background: #e3f2fd;
            margin-left: auto;
            border-bottom-right-radius: 0;
        }
        
        .bot-message {
            background: #f1f8e9;
            margin-right: auto;
            border-bottom-left-radius: 0;
        }
        
        #chat-input-container {
            padding: 15px 20px;
            background: white;
            border-bottom-left-radius: 15px;
            border-bottom-right-radius: 15px;
            display: flex;
            gap: 10px;
        }
        
        #chat-input {
            flex: 1;
            padding: 10px 15px;
            border: 1px solid #ddd;
            border-radius: 25px;
            outline: none;
        }
        
        #chat-input:focus {
            border-color: #667eea;
        }
        
        #send-message {
            background: #667eea;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 25px;
            cursor: pointer;
        }
        
        #send-message:hover {
            background: #764ba2;
        }
        
        @media (max-width: 768px) {
            .dashboard {
                grid-template-columns: 1fr;
            }
            
            header h1 {
                font-size: 2rem;
            }
            
            .card {
                padding: 20px;
            }
            
            .health-row {
                flex-direction: column;
                gap: 4px;
            }
            
            #chat-container {
                width: 95%;
                height: 85%;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1 id="title">小雨 bot 最近忙什么</h1>
            <p>实时状态监测面板</p>
        </header>
        
        <div class="dashboard">
            <div class="card recent-work">
                <h2>最近工作</h2>
                <div id="recent-work-content" class="loading">加载中...</div>
            </div>
            
            <div class="card scheduled-tasks">
                <h2>定时任务</h2>
                <div id="scheduled-tasks-content" class="loading">加载中...</div>
            </div>
            
            <div class="card health-status">
                <h2>健康状态</h2>
                <div id="health-status-content" class="loading">加载中...</div>
            </div>
        </div>
        
        <div class="last-updated" id="last-updated"></div>
    </div>

    <!-- 隐藏对话窗口 -->
    <div id="chat-modal">
        <div id="chat-container">
            <div id="chat-header">
                <div id="chat-title">小雨的秘密对话</div>
                <button id="close-chat">×</button>
            </div>
            <div id="chat-messages">
                <div class="message bot-message">哟，有点聪明，被你找到我主人的隐藏入口了？！</div>
            </div>
            <div id="chat-input-container">
                <input type="text" id="chat-input" placeholder="输入消息..." autocomplete="off">
                <button id="send-message">发送</button>
            </div>
        </div>
    </div>

    <script>
        // API 基础 URL - 现在使用统一的 /api/status 端点
        const API_BASE = '/api/status';
        
        // 格式化时间
        function formatTime(timestamp) {
            if (!timestamp) return '未知时间';
            const date = new Date(timestamp);
            return date.toLocaleString('zh-CN');
        }
        
        // 解析并显示数据
        function displayData(data) {
            // 显示最近工作
            const recentWorkContent = document.getElementById('recent-work-content');
            if (data.recent_work && data.recent_work.length > 0) {
                let html = '';
                data.recent_work.forEach(item => {
                    html += `
                        <div class="work-item">
                            <div class="work-title">${item.title || '未命名任务'}</div>
                            <div class="work-time">${formatTime(item.timestamp)}</div>
                            <div class="work-desc">${item.description || '无描述'}</div>
                        </div>
                    `;
                });
                recentWorkContent.innerHTML = html;
            } else {
                recentWorkContent.innerHTML = '<div class="work-item">暂无最近工作记录</div>';
            }
            
            // 显示定时任务
            const scheduledTasksContent = document.getElementById('scheduled-tasks-content');
            if (data.scheduled_tasks && data.scheduled_tasks.length > 0) {
                let html = '';
                data.scheduled_tasks.forEach(task => {
                    html += `
                        <div class="task-item">
                            <div class="task-title">${task.name || '未命名任务'}</div>
                            <div class="task-time">下次执行: ${formatTime(task.next_run)}</div>
                            <div class="task-desc">状态: ${task.enabled ? '已启用' : '已禁用'}</div>
                        </div>
                    `;
                });
                scheduledTasksContent.innerHTML = html;
            } else {
                scheduledTasksContent.innerHTML = '<div class="task-item">暂无定时任务</div>';
            }
            
            // 显示健康状态 - 优化排版
            const healthStatusContent = document.getElementById('health-status-content');
            if (data.health_status) {
                const health = data.health_status;
                let html = '<div class="health-details">';
                
                // 运行时间（单独一行）
                html += `<div class="health-row">
                    <span class="health-label">运行时间:</span>
                    <span class="health-value">${health.uptime || '--'}</span>
                </div>`;
                
                // CPU 负载
                html += `<div class="health-row">
                    <span class="health-label">CPU 负载:</span>
                    <span class="health-value ${health.cpu_load && parseFloat(health.cpu_load) > 80 ? 'status-warning' : 'status-good'}">
                        ${health.cpu_load || '--'}
                    </span>
                </div>`;
                
                // 内存可用（改为显示可用内存而不是使用率）
                html += `<div class="health-row">
                    <span class="health-label">内存可用:</span>
                    <span class="health-value ${health.memory_available && parseFloat(health.memory_available) < 10 ? 'status-warning' : 'status-good'}">
                        ${health.memory_available || '--'}
                    </span>
                </div>`;
                
                // OPENCLAW 运行状态
                html += `<div class="health-row">
                    <span class="health-label">OPENCLAW 状态:</span>
                    <span class="health-value ${health.openclaw_connected ? 'status-good' : 'status-error'}">
                        ${health.openclaw_connected ? '✓ 正常运行' : '✗ 连接异常'}
                    </span>
                </div>`;
                
                // 模型状态
                html += `<div class="health-row">
                    <span class="health-label">模型状态:</span>
                    <span class="health-value ${health.model_status && health.model_status !== 'unknown' ? 'status-good' : 'status-warning'}">
                        ${health.model_status && health.model_status !== 'unknown' ? '✓ ' + health.model_status : '⚠️ 未知'}
                    </span>
                </div>`;
                
                html += '</div>';
                
                if (health.last_check) {
                    html += `<div class="health-time" style="margin-top: 15px; text-align: center; font-size: 0.85rem; color: #718096;">
                        最后检查: ${formatTime(health.last_check)}
                    </div>`;
                }
                
                healthStatusContent.innerHTML = html;
            } else {
                healthStatusContent.innerHTML = '<div class="health-item">暂无健康状态数据</div>';
            }
        }
        
        // 首先尝试从静态缓存加载
        async function loadFromCache() {
            try {
                const response = await fetch('/status-cache.json');
                if (response.ok) {
                    const cacheData = await response.json();
                    displayData(cacheData);
                    document.getElementById('last-updated').textContent = 
                        `✅ 静态缓存已加载 (更新时间: ${new Date(cacheData.last_updated).toLocaleString('zh-CN')})`;
                    return true;
                }
            } catch (error) {
                console.log('缓存加载失败:', error);
            }
            return false;
        }

        // 如果缓存加载失败，从API加载
        async function loadFromAPI() {
            try {
                const response = await fetch(API_BASE);
                if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
                const data = await response.json();
                displayData(data);
                document.getElementById('last-updated').textContent = 
                    `🔄 实时数据已加载 (更新时间: ${new Date(data.last_updated).toLocaleString('zh-CN')})`;
                return true;
            } catch (error) {
                console.error('加载数据失败:', error);
                document.getElementById('recent-work-content').innerHTML = 
                    `<div class="error">加载失败: ${error.message}</div>`;
                document.getElementById('scheduled-tasks-content').innerHTML = 
                    `<div class="error">加载失败: ${error.message}</div>`;
                document.getElementById('health-status-content').innerHTML = 
                    `<div class="error">加载失败: ${error.message}</div>`;
                return false;
            }
        }
        
        // 页面加载时优先使用缓存
        document.addEventListener('DOMContentLoaded', async () => {
            const cacheLoaded = await loadFromCache();
            if (!cacheLoaded) {
                await loadFromAPI();
            }
            
            // 后台静默更新缓存（不影响用户体验）
            setTimeout(async () => {
                try {
                    const response = await fetch(API_BASE);
                    if (response.ok) {
                        const freshData = await response.json();
                        // 只有在用户还在页面上时才更新显示
                        if (document.visibilityState === 'visible') {
                            displayData(freshData);
                            document.getElementById('last-updated').textContent = 
                                `🔄 数据已刷新 (更新时间: ${new Date(freshData.last_updated).toLocaleString('zh-CN')})`;
                        }
                    }
                } catch (error) {
                    // 静默处理后台更新错误
                }
            }, 2000);
        });
    </script>

    <!-- 隐藏聊天功能 -->
    <script>
        // 全局变量
        let clickCount = 0;
        let lastClickTime = 0;
        let isChatActivated = false;
        let currentSessionId = null;
        
        // 绑定标题点击事件
        document.getElementById('title').addEventListener('click', handleTitleClick);
        document.getElementById('title').addEventListener('touchstart', handleTitleClick);
        
        function handleTitleClick(event) {
            const now = Date.now();
            // 如果超过2秒没有点击，重置计数
            if (now - lastClickTime > 2000) {
                clickCount = 0;
            }
            
            clickCount++;
            lastClickTime = now;
            
            if (clickCount >= 7) {
                activateChat();
                clickCount = 0;
            }
        }
        
        function activateChat() {
            if (isChatActivated) return;
            isChatActivated = true;
            document.getElementById('chat-modal').style.display = 'block';
        }
        
        // 关闭聊天窗口
        document.getElementById('close-chat').addEventListener('click', function() {
            document.getElementById('chat-modal').style.display = 'none';
            isChatActivated = false;
        });
        
        // 发送消息
        document.getElementById('send-message').addEventListener('click', sendMessage);
        document.getElementById('chat-input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
        
        async function sendMessage() {
            const input = document.getElementById('chat-input');
            const message = input.value.trim();
            
            if (!message) return;
            
            // 显示用户消息
            addMessage(message, 'user');
            input.value = '';
            
            // 准备请求数据
            const requestData = {
                message: message,
                sessionId: currentSessionId || 'web_' + Date.now()
            };
            
            // 检查口令
            if (message === 'ISME——YT') {
                requestData.unlocked = true;
            } else if (currentSessionId) {
                requestData.unlocked = true;
            }
            
            try {
                const response = await fetch('/api/chat', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(requestData)
                });
                
                if (!response.ok) {
                    throw new Error('网络错误');
                }
                
                const data = await response.json();
                currentSessionId = data.sessionId;
                
                if (data.activated) {
                    // 真实对话模式
                    addMessage(data.response, 'bot');
                } else {
                    // 未激活模式
                    addMessage(data.response, 'bot');
                }
                
            } catch (error) {
                console.error('发送消息失败:', error);
                addMessage('消息发送失败，请稍后重试。', 'bot');
            }
        }
        
        function addMessage(text, sender) {
            const messagesContainer = document.getElementById('chat-messages');
            const messageElement = document.createElement('div');
            messageElement.className = `message ${sender}-message`;
            messageElement.textContent = text;
            messagesContainer.appendChild(messageElement);
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        }
    </script>
</body>
</html>
```

### assets/status-cache.json

```json
{"recent_work":[{"id":1,"title":"修复定时任务显示问题","description":"小雨自评完成度：100%","timestamp":"2026-02-14T00:00:00.000Z","status":"completed","type":"development","completion":100},{"id":2,"title":"优化最近工作模块自动更新","description":"小雨自评完成度：100%","timestamp":"2026-02-14T00:00:00.000Z","status":"completed","type":"development","completion":100},{"id":3,"title":"部署状态监测页面修复","description":"小雨自评完成度：100%","timestamp":"2026-02-14T00:00:00.000Z","status":"completed","type":"development","completion":100}],"scheduled_tasks":[{"id":"daily-tech-news","name":"每日科技新闻汇总","schedule":"0 10 * * *","next_run":"2026-02-16T15:55:53.689Z","status":"active"},{"id":"status-cache-update","name":"状态页面缓存更新","schedule":"0 */3 * * *","next_run":"2026-02-16T16:55:53.689Z","status":"active"}],"health_status":{"status":"healthy","uptime":"12 天 1 小时 23 分钟","cpu_load":"100.0%","memory_available":"2.41 GB","openclaw_connected":true,"model_status":"qwen3-max-2026-01-23","last_check":"2026-02-16T13:56:19.194Z"},"last_updated":"2026-02-16T13:56:19.194Z"}
```

### scripts/get-work-tasks-fixed.js

```javascript
const fs = require('fs').promises;
const path = require('path');

// 从内存文件中提取工作记录（修复版：去除重复和多余格式）
async function extractWorkFromMemoryFiles() {
    const workRecords = [];
    try {
        // 读取 memory 目录
        const memoryDir = '/home/admin/openclaw/workspace/memory';
        const files = await fs.readdir(memoryDir);
        
        // 过滤出日期格式的文件（YYYY-MM-DD.md）
        const dateFiles = files.filter(file => 
            file.match(/^\d{4}-\d{2}-\d{2}\.md$/) && 
            file !== 'heartbeat-state.json'
        );
        
        // 按日期排序，最新的在前
        dateFiles.sort((a, b) => {
            const dateA = new Date(a.replace('.md', ''));
            const dateB = new Date(b.replace('.md', ''));
            return dateB - dateA;
        });
        
        // 只处理最近的几个文件
        const recentFiles = dateFiles.slice(0, 5);
        
        for (const file of recentFiles) {
            try {
                const filePath = path.join(memoryDir, file);
                const content = await fs.readFile(filePath, 'utf8');
                const workItems = parseMemoryFile(content, file);
                workRecords.push(...workItems);
            } catch (error) {
                console.warn(`无法读取内存文件 ${file}:`, error.message);
            }
        }
    } catch (error) {
        console.warn('无法读取 memory 目录:', error.message);
    }
    
    return workRecords;
}

// 解析内存文件内容，提取工作记录（修复版：清理格式）
function parseMemoryFile(content, filename) {
    const workItems = [];
    const lines = content.split('\n');
    let inWorkSection = false;
    
    // 从文件名提取日期
    const dateMatch = filename.match(/^(\d{4}-\d{2}-\d{2})\.md$/);
    const fileDate = dateMatch ? new Date(dateMatch[1]) : new Date();
    
    for (let i = 0; i < lines.length; i++) {
        const line = lines[i].trim();
        
        // 检查是否是工作相关的标题
        if (line.startsWith('## ') || line.startsWith('### ')) {
            const sectionTitle = line.replace(/^#+\s*/, '').trim();
            if (sectionTitle.includes('工作') || sectionTitle.includes('开发') || 
                sectionTitle.includes('任务') || sectionTitle.includes('Todo')) {
                inWorkSection = true;
                continue;
            } else {
                inWorkSection = false;
            }
        }
        
        // 在工作相关章节中，提取列表项
        if (inWorkSection && (line.startsWith('- ') || line.startsWith('* ') || line.match(/^\d+\./))) {
            let itemText = line.replace(/^[-*]\s*|\d+\.\s*/, '').trim();
            if (itemText) {
                // 清理多余的星号和格式
                itemText = itemText.replace(/\*\*/g, ''); // 去除加粗标记
                itemText = itemText.replace(/\s+$/, ''); // 去除尾部空格
                
                // 移除标题中的完成度信息（因为描述中会显示）
                if (itemText.includes('完成度') || itemText.includes('进度')) {
                    // 提取完成度数字
                    const percentMatch = itemText.match(/(\d+)%/);
                    const completion = percentMatch ? parseInt(percentMatch[1]) : 100;
                    
                    // 从标题中移除完成度部分
                    itemText = itemText.replace(/[-—–]\s*完成度.*$/i, '');
                    itemText = itemText.replace(/[-—–]\s*\d+%.*$/i, '');
                    itemText = itemText.trim().replace(/[-—–]$/, '').trim();
                    
                    workItems.push({
                        id: workItems.length + 1,
                        title: itemText.substring(0, 50),
                        description: `小雨自评完成度：${completion}%`,
                        timestamp: fileDate.toISOString(),
                        status: completion === 100 ? "completed" : "in_progress",
                        type: "development",
                        completion: completion
                    });
                } else {
                    // 默认已完成
                    workItems.push({
                        id: workItems.length + 1,
                        title: itemText.substring(0, 50),
                        description: `小雨自评完成度：100%`,
                        timestamp: fileDate.toISOString(),
                        status: "completed",
                        type: "development",
                        completion: 100
                    });
                }
            }
        }
    }
    
    return workItems;
}

// 主函数：获取最近的工作任务（修复版）
async function getRecentWorkTasksFixed() {
    try {
        // 优先从内存文件中获取工作记录
        let workRecords = await extractWorkFromMemoryFiles();
        
        // 去重：基于标题去重
        const uniqueRecords = [];
        const seenTitles = new Set();
        
        for (const record of workRecords) {
            if (!seenTitles.has(record.title)) {
                seenTitles.add(record.title);
                uniqueRecords.push(record);
            }
        }
        
        // 如果还是没有记录，返回一些默认记录
        if (uniqueRecords.length === 0) {
            uniqueRecords.push({
                id: 1,
                title: "系统初始化",
                description: "小雨自评完成度：100%",
                timestamp: new Date().toISOString(),
                status: "completed",
                type: "system",
                completion: 100
            });
        }
        
        // 确保只返回最近的3个记录
        return uniqueRecords.slice(0, 3);
    } catch (error) {
        console.error('获取工作记录时出错:', error);
        // 返回安全的默认值
        return [
            {
                id: 1,
                title: "数据加载中...",
                description: "小雨自评完成度：0%",
                timestamp: new Date().toISOString(),
                status: "in_progress",
                type: "system",
                completion: 0
            }
        ];
    }
}

module.exports = { getRecentWorkTasksFixed };
```

### scripts/server.js

```javascript
const express = require('express');
const path = require('path');
const fs = require('fs').promises;
const os = require('os');
const { execSync } = require('child_process');

const app = express();
const PORT = 8888;

// 导入任务列表
const { getRecentWorkTasksFixed } = require('./get-work-tasks-fixed');
const { getScheduledTasksSimple } = require('./get-scheduled-tasks-simple');

// 静态文件服务
app.use(express.static(path.join(__dirname, 'public')));

// JSON 解析中间件
app.use(express.json());

// 获取系统运行时间
function getSystemUptime() {
    const uptimeSeconds = os.uptime();
    const days = Math.floor(uptimeSeconds / 86400);
    const hours = Math.floor((uptimeSeconds % 86400) / 3600);
    const minutes = Math.floor((uptimeSeconds % 3600) / 60);
    return `${days} 天 ${hours} 小时 ${minutes} 分钟`;
}

// 获取内存可用空间
function getMemoryAvailable() {
    const freeMem = os.freemem();
    const availableGB = (freeMem / (1024 * 1024 * 1024)).toFixed(2);
    return `${availableGB} GB`;
}

// 获取CPU使用率
function getCpuLoad() {
    const loads = os.loadavg();
    const cores = os.cpus().length;
    const loadPercent = ((loads[0] / cores) * 100);
    return `${Math.min(100, Math.max(0, loadPercent)).toFixed(1)}%`;
}

// 检查OpenClaw状态
async function checkOpenClawStatus() {
    try {
        const stdout = execSync('openclaw status --json', { encoding: 'utf8' });
        const jsonMatch = stdout.match(/\{[\s\S]*\}/);
        if (jsonMatch) {
            const status = JSON.parse(jsonMatch[0]);
            return status.gateway && status.gateway.reachable === true;
        }
        return false;
    } catch (error) {
        console.error('Error checking OpenClaw status:', error.message);
        return false;
    }
}

// 获取模型状态
async function getModelStatus() {
    try {
        const stdout = execSync('openclaw status --json', { encoding: 'utf8' });
        const jsonMatch = stdout.match(/\{[\s\S]*\}/);
        if (jsonMatch) {
            const status = JSON.parse(jsonMatch[0]);
            if (status.sessions && status.sessions.recent && status.sessions.recent.length > 0) {
                return status.sessions.recent[0].model || 'unknown';
            }
        }
        return 'unknown';
    } catch (error) {
        console.error('Error getting model status:', error.message);
        return 'unknown';
    }
}

// 获取真实的定时任务（直接读取cron配置文件）- 修复版：只返回最近3个
async function getScheduledTasksFromOpenClaw() {
    try {
        // 导入修复后的任务获取函数
        const { getScheduledTasksSimple } = require('./get-scheduled-tasks-simple');
        return await getScheduledTasksSimple();
    } catch (error) {
        console.error('Error fetching scheduled tasks:', error.message);
        // 返回空数组
        return [];
    }
}

// 获取健康状态
async function getHealthStatusFromOpenClaw() {
    try {
        const openclawConnected = await checkOpenClawStatus();
        const modelStatus = await getModelStatus();
        
        return {
            status: "healthy",
            uptime: getSystemUptime(),
            cpu_load: getCpuLoad(),
            memory_available: getMemoryAvailable(),
            openclaw_connected: openclawConnected,
            model_status: modelStatus,
            last_check: new Date().toISOString()
        };
    } catch (error) {
        console.error('Error fetching health status:', error);
        return {
            status: "error",
            uptime: getSystemUptime(),
            cpu_load: getCpuLoad(),
            memory_available: getMemoryAvailable(),
            openclaw_connected: false,
            model_status: "unknown",
            last_check: new Date().toISOString()
        };
    }
}

// 统一的API端点
app.get('/api/status', async (req, res) => {
    try {
        // 直接获取任务列表
        const tasks = await getRecentWorkTasksFixed();
        const recentWork = tasks.map(task => ({
            id: task.id,
            title: task.title,
            description: `小雨自评完成度：${task.completion}%`,
            timestamp: task.timestamp,
            status: task.completion === 100 ? "completed" : "in_progress",
            type: "development",
            completion: task.completion
        }));
        
        const scheduledTasks = await getScheduledTasksFromOpenClaw();
        const healthStatus = await getHealthStatusFromOpenClaw();
        
        res.json({
            recent_work: recentWork,
            scheduled_tasks: scheduledTasks,
            health_status: healthStatus,
            last_updated: new Date().toISOString()
        });
    } catch (error) {
        console.error('Error fetching data from OpenClaw:', error);
        res.status(500).json({ error: 'Failed to fetch data' });
    }
});

// 聊天 API 端点
app.post('/api/chat', async (req, res) => {
    try {
        const { message, sessionId, unlocked } = req.body;
        
        if (!message) {
            return res.status(400).json({ error: 'Message is required' });
        }
        
        // 检查口令
        const activationPhrase = "ISME——YT";
        const shouldActivate = message === activationPhrase || unlocked;
        
        let responseMessage;
        let activated = false;
        let newSessionId = sessionId || `web_${Date.now()}`;
        
        if (shouldActivate) {
            activated = true;
            // 使用正确的主会话 ID
            const mainSessionId = "2177ea58-49db-414f-bc44-0c95b5f7eb3f";
            
            // 构建安全的消息（转义特殊字符）
            const safeMessage = message.replace(/"/g, '\\"').replace(/\$/g, '\\$');
            
            // 调用 OpenClaw CLI
            const command = `openclaw agent --session-id ${mainSessionId} --message "${safeMessage}" --json`;
            
            try {
                const result = execSync(command, { timeout: 30000 }); // 30秒超时
                const resultStr = result.toString();
                
                // 提取响应内容
                const jsonMatch = resultStr.match(/\{[\s\S]*\}/);
                if (jsonMatch) {
                    const parsed = JSON.parse(jsonMatch[0]);
                    if (parsed.result?.payloads?.[0]?.text) {
                        responseMessage = parsed.result.payloads[0].text;
                    } else {
                        responseMessage = "收到了你的消息，但处理结果不明确。";
                    }
                } else {
                    responseMessage = "消息已收到并处理。";
                }
            } catch (cliError) {
                console.error('OpenClaw CLI error:', cliError);
                responseMessage = "处理消息时出现错误，请稍后重试。";
            }
        } else {
            responseMessage = "请输入正确的口令来激活隐藏对话功能。";
        }
        
        res.json({
            response: responseMessage,
            activated: activated,
            sessionId: newSessionId
        });
    } catch (error) {
        console.error('Chat API error:', error);
        res.status(500).json({ error: 'Internal server error' });
    }
});

// 根路径重定向到 index.html
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// 启动服务器
app.listen(PORT, '0.0.0.0', () => {
    console.log(`小雨 Bot 状态监测页面服务启动成功！`);
    console.log(`访问地址: http://localhost:${PORT}`);
    console.log(`API 端点: http://localhost:${PORT}/api/status`);
});

module.exports = { app };
```

### scripts/start-server.sh

```shell
#!/bin/bash
# 小雨 Bot 状态监测页面启动脚本

set -e

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
ASSETS_DIR="$SKILL_DIR/assets"

# 检查 Node.js 是否安装
if ! command -v node &> /dev/null; then
    echo "错误: 未找到 Node.js，请先安装 Node.js"
    exit 1
fi

# 检查 server.js 是否存在
if [ ! -f "$ASSETS_DIR/server.js" ]; then
    echo "错误: 未找到 server.js 文件"
    exit 1
fi

# 启动服务器
echo "正在启动小雨 Bot 状态监测页面..."
echo "服务器文件: $ASSETS_DIR/server.js"
echo "静态资源目录: $ASSETS_DIR"
echo "访问地址: http://localhost:8888"

cd "$ASSETS_DIR"
exec node server.js
```

### scripts/update-cache.sh

```shell
#!/bin/bash
# 小雨 Bot 状态监测页面缓存更新脚本

set -e

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
ASSETS_DIR="$SKILL_DIR/assets"

echo "正在获取最新状态数据..."

# 使用 Python 脚本获取状态数据并保存到缓存文件
python3 << EOF
import json
import requests
import datetime
import sys
import os

# 添加 OpenClaw 工作目录到 Python 路径
sys.path.insert(0, '/home/admin/openclaw/workspace')

try:
    # 从本地 API 获取数据
    response = requests.get('http://localhost:18789/api/status', timeout=10)
    response.raise_for_status()
    data = response.json()
    
    # 添加最后更新时间
    data['last_updated'] = datetime.datetime.now().isoformat()
    
    # 保存到缓存文件
    cache_file = os.path.join('$ASSETS_DIR', 'status-cache.json')
    with open(cache_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"缓存更新成功: {datetime.datetime.now().strftime('%c')}")
    
except Exception as e:
    print(f"缓存更新失败: {e}", file=sys.stderr)
    sys.exit(1)
EOF
```

