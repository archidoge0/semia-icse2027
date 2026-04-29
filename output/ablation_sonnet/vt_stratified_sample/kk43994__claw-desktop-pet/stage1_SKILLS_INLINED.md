# Claw Desktop Pet

> 🦞 企业级7×24稳定运行的桌面龙虾智能助手

一个可爱又强大的桌面AI助手，具备企业级的稳定性和智能语音交互能力。

## 🌟 主要特性

### 🛡️ 系统级容错
- 5种错误全捕获：未捕获异常、Promise拒绝、渲染进程崩溃、子进程错误、主进程错误
- 智能自愈机制
- 完整错误日志记录

### 🔄 自动重启
- 崩溃后自动恢复
- 真正7×24运行
- 重启计数和统计

### 📊 性能监控
- 实时健康评分
- CPU和内存监控
- 异常告警
- 性能指标记录

### 🎙️ 智能语音
- 口语化自然播报
- 情境化表达
- 优先级管理
- Edge TTS支持

### 📝 日志管理
- 自动轮转
- 大小限制
- 完整可观测
- 结构化日志

### 🧹 资源优化
- 自动清理缓存
- 日志文件管理
- 内存优化

## 🚀 快速开始

### 安装

```bash
# 克隆项目
git clone https://github.com/kk43994/claw-desktop-pet.git
cd claw-desktop-pet

# 安装依赖
npm install
pip install edge-tts

# 启动
npm start
```

### 配置

编辑 `desktop-bridge.js` 配置OpenClaw集成:

```javascript
const OPENCLAW_PORT = 18788;
const VOICE_ENABLED = true;
```

## 💡 使用场景

- 需要24小时稳定运行的桌面助手
- OpenClaw用户寻找桌面客户端  
- 想要可视化AI交互界面
- 需要语音播报功能的开发者
- 喜欢桌面宠物的用户

## 📚 文档

- [README](https://github.com/kk43994/claw-desktop-pet#readme) - 项目说明
- [RELEASE-v1.3.0.md](https://github.com/kk43994/claw-desktop-pet/blob/master/RELEASE-v1.3.0.md) - 发布说明
- [技术文档](https://github.com/kk43994/claw-desktop-pet/tree/master/docs) - 6份详细文档

## 🔧 技术栈

- **前端:** Electron
- **后端:** OpenClaw + Node.js
- **语音:** Edge TTS + Python
- **平台:** Windows 10/11

## 📊 项目统计

- **版本:** v1.3.0
- **代码:** ~6000行
- **文档:** 6份技术文档
- **测试:** 5个测试脚本
- **许可证:** MIT

## 🤝 贡献

欢迎提Issue和PR!

## 📄 许可证

MIT © kk43994

---

Made with ❤️ and 🦞

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## v1.3.0 (2026-02-07)

### 🎉 首次发布到ClawHub

**企业级7×24稳定运行的桌面龙虾智能助手**

### ✨ 核心功能

- 🛡️ **系统级容错** - 5种错误全捕获，智能自愈
- 🔄 **自动重启** - 崩溃后自动恢复，真正7×24运行
- 📊 **性能监控** - 实时健康评分和异常告警
- 🎙️ **智能语音** - 口语化自然播报，情境化表达
- 📝 **日志管理** - 自动轮转，完整可观测
- 🧹 **资源优化** - 自动清理缓存和日志

### 📦 技术亮点

- Electron + OpenClaw + Edge TTS
- 完整的错误处理和自动恢复机制
- 智能语音播报系统
- 性能监控和健康评分
- 日志管理和资源优化

### 📚 文档

- 6份详细技术文档
- 5个完整测试脚本
- ~6000行代码

### 🎯 开发历程

- **开发时长:** 2小时52分钟
- **代码增量:** +5353行
- **文档:** 6份完整技术文档
- **测试:** 5个功能测试脚本

### 🔗 链接

- **GitHub:** https://github.com/kk43994/claw-desktop-pet
- **文档:** https://github.com/kk43994/claw-desktop-pet#readme
- **许可证:** MIT

### QUICKSTART.md

# Quick Start Guide

## 🚀 3步开始使用

### 1. 克隆项目

```bash
git clone https://github.com/kk43994/claw-desktop-pet.git
cd claw-desktop-pet
```

### 2. 安装依赖

```bash
npm install
pip install edge-tts
```

### 3. 启动应用

```bash
npm start
```

## 🔧 配置

### OpenClaw集成

编辑 `desktop-bridge.js`:

```javascript
const OPENCLAW_PORT = 18788;  // OpenClaw端口
const VOICE_ENABLED = true;    // 启用语音
```

### 语音设置

编辑 `voice-player.js`:

```javascript
const DEFAULT_VOICE = 'zh-CN-XiaoxiaoNeural';  // Edge TTS语音
const DEFAULT_RATE = '+0%';                     // 语速
const DEFAULT_VOLUME = '+0%';                   // 音量
```

## 📝 使用示例

### 发送通知

```javascript
// 从OpenClaw发送
await exec('node C:\\path\\to\\desktop-bridge.js agent-response "你好,我是桌面龙虾!"');
```

### 检查状态

```javascript
// 查看健康分数
const health = await fetch('http://localhost:18788/health');
console.log(await health.json());
```

### 查看日志

```bash
# 主日志
tail -f logs/desktop-pet.log

# 语音日志
tail -f logs/voice.log

# 性能日志
tail -f logs/performance.log
```

## 🛠️ 开发

### 调试模式

```bash
npm run dev
```

### 运行测试

```bash
node tests/test-error-handling.js
node tests/test-auto-restart.js
node tests/test-performance-monitor.js
node tests/test-voice-system.js
node tests/test-log-management.js
```

## ❓ 常见问题

### Q: 如何修改窗口大小?
A: 编辑 `main.js` 中的 `width` 和 `height` 参数

### Q: 如何更换语音?
A: 修改 `voice-player.js` 中的 `DEFAULT_VOICE` 配置

### Q: 如何查看性能指标?
A: 访问 http://localhost:18788/health 或查看 `logs/performance.log`

### Q: 如何禁用自动重启?
A: 编辑 `auto-restart.js` 中的 `RESTART_ENABLED = false`

## 📚 更多文档

- [完整README](https://github.com/kk43994/claw-desktop-pet#readme)
- [技术文档](https://github.com/kk43994/claw-desktop-pet/tree/master/docs)
- [发布说明](https://github.com/kk43994/claw-desktop-pet/blob/master/RELEASE-v1.3.0.md)

---

需要帮助? [提交Issue](https://github.com/kk43994/claw-desktop-pet/issues)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kk43994",
  "slug": "claw-desktop-pet",
  "displayName": "Claw Desktop Pet - Enterprise-grade 7x24 AI Assistant",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1770429225261,
    "commit": "https://github.com/openclaw/skills/commit/4feccace311ccbd48db4453a66a9145af7f46ef8"
  },
  "history": []
}
```

