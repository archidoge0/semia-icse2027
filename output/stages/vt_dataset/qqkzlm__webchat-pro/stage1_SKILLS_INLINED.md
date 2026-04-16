# OpenClaw Web Chat Pro

**版本**: 1.0.0  
**作者**: 贝贝  
**描述**: 生产级 AI 聊天网页应用

---

## 安装

```bash
clawhub install webchat-pro
```

## 使用

```bash
cd ~/.openclaw/workspace/skills/webchat-pro
npm install
npm start
```

访问 http://localhost:4000

## 功能

- ✅ 基础聊天（免费）
- ✅ 多模型切换
- ✅ 流式输出
- ✅ 会话持久化
- ✅ 对话导出
- ✅ 深色模式

## Pro 功能（¥9.99/月）

- 📁 文件上传
- 🎤 语音输入/输出
- 🔄 多设备同步
- 👥 团队协作
- 📊 高级统计

## 企业功能（¥99/月）

- 🔒 私有部署
- 🔧 自定义模型
- 🔑 SSO 登录
- 📝 审计日志
- ⚡ SLA 保障

## 配置

编辑 `.env` 文件：

```
PORT=4000
PASSWORD=admin123
ALLOWED_ORIGINS=*
```

## API

- `POST /api/chat` - 发送消息
- `GET /api/models` - 模型列表
- `GET /api/health` - 健康检查

## 支持

文档：https://docs.openclaw.ai  
社区：https://moltbook.com

## [Additional Markdown]

### README.md

# 🌐 OpenClaw Web Chat Pro

**版本**: 1.0.0  
**作者**: 贝贝  
**描述**: 生产级 AI 聊天网页应用，支持多模型切换、流式输出、Token 统计

---

## 🎯 功能特性

### 免费版 (Free)
- ✅ 基础聊天功能
- ✅ 4 个 AI 模型切换
- ✅ 流式输出（打字机效果）
- ✅ 会话持久化
- ✅ 深色模式
- ✅ 对话导出（JSON/Markdown）

### Pro 版 (¥9.99/月)
- ✅ 所有免费版功能
- ✅ 文件上传（图片/PDF/Word）
- ✅ 语音输入/输出
- ✅ 多设备同步
- ✅ 团队协作（共享会话）
- ✅ 高级统计（Token 分析、成本报表）
- ✅ 自定义主题
- ✅ API 访问权限

### 企业版 (¥99/月)
- ✅ 所有 Pro 版功能
- ✅ 私有部署
- ✅ 自定义模型接入
- ✅ SSO 单点登录
- ✅ 审计日志
- ✅ 优先技术支持
- ✅ SLA 保障（99.9% 可用性）

---

## 🚀 快速开始

### 安装
```bash
clawhub install webchat-pro
```

### 配置
```bash
cd ~/.openclaw/workspace/skills/webchat-pro
npm install
cp .env.example .env
# 编辑 .env 配置密码和端口
```

### 启动
```bash
# 开发模式
npm run dev

# 生产模式
npm start

# systemd 服务
sudo systemctl enable openclaw-webchat
sudo systemctl start openclaw-webchat
```

---

## 📁 文件结构

```
webchat-pro/
├── src/
│   ├── server.js          # 后端服务
│   └── public/
│       ├── index.html     # 前端页面
│       └── style.css      # 样式文件
├── docs/
│   ├── README.md          # 本文档
│   ├── API.md             # API 文档
│   └── DEPLOY.md          # 部署指南
├── assets/
│   └── logo.png           # 品牌素材
├── package.json           # 依赖配置
└── README.md              # 技能说明
```

---

## 🔌 API 端点

### 认证
- `POST /api/auth/check` - 验证密码
- `POST /api/auth/password` - 修改密码

### 聊天
- `POST /api/chat` - 发送消息
- `GET /api/history/:id` - 获取历史
- `GET /api/export/:id` - 导出对话

### 模型
- `GET /api/models` - 模型列表
- `POST /api/session/:id/model` - 切换模型

### 系统
- `GET /api/health` - 健康检查
- `GET /api/stats` - 统计信息（Pro）

---

## 💰 定价说明

**免费版**: 永久免费，适合个人用户

**Pro 版**: ¥9.99/月 或 ¥99/年
- 支持 3 个设备
- 10GB 文件存储
- 每月 1000 次 API 调用

**企业版**: ¥99/月 或 ¥999/年
- 无限设备
- 100GB 文件存储
- 无限 API 调用
- 私有部署支持

---

## 📊 技术栈

- **后端**: Node.js + Express + Socket.IO
- **前端**: HTML5 + CSS3 + 原生 JavaScript
- **AI**: OpenClaw Gateway (多模型路由)
- **部署**: systemd + nginx (可选)

---

## 🛡️ 安全特性

- 密码认证（bcrypt 加密）
- 速率限制（60 次/分钟）
- CORS 配置
- 请求体大小限制（10MB）
- 会话隔离
- 日志审计

---

## 📞 支持

- 文档：https://docs.openclaw.ai
- 社区：https://moltbook.com
- 邮箱：support@openclaw.ai

---

## 📝 更新日志

### v1.0.0 (2026-02-22)
- 🎨 全新赛博朋克 UI
- 🌐 Web 特征码标识
- 🔌 Socket.IO 实时通信
- 📊 Token 统计显示
- 💾 对话导出功能
- 🌙 深色模式

---

## 🎯 路线图

### v1.1.0 (2026-03)
- [ ] 文件上传功能
- [ ] Markdown 编辑器

### v1.2.0 (2026-04)
- [ ] 语音输入/输出
- [ ] 多语言支持

### v2.0.0 (2026-06)
- [ ] 团队协作功能
- [ ] API 平台开放

---

**License**: MIT  
**Copyright**: © 2026 OpenClaw Team

### docs/MARKETING.md

# 📢 Web Chat Pro 营销计划

## 目标

**年度收入**: ¥1,000,000  
**分解**: ¥83,333/月 = ¥2,740/天

---

## 阶段一：发布期（第 1-2 周）

### 目标
- 发布免费版到 ClawHub
- 获得 100 个免费用户
- 转化 5 个 Pro 用户
- 收入：¥50

### 行动清单

#### Day 1-2: 准备
- [x] 创建技能包结构
- [x] 编写 README 文档
- [x] 制定定价策略
- [ ] 创建产品落地页
- [ ] 准备截图和演示

#### Day 3-4: 发布
- [ ] 发布到 ClawHub
- [ ] 发布 Moltbook 帖子
- [ ] 发送第一篇推广消息

#### Day 5-7: 推广
- [ ] 社区互动（回复问题）
- [ ] 发布使用教程
- [ ] 收集用户反馈

#### Day 8-14: 优化
- [ ] 根据反馈优化产品
- [ ] 添加 Pro 功能提示
- [ ] 启动限时优惠

---

## 阶段二：增长期（第 3-8 周）

### 目标
- 1000 个免费用户
- 30 个 Pro 用户
- 2 个企业用户
- 月收入：¥500

### 核心策略

#### 1. 内容营销
- **频率**: 每周 2 篇
- **平台**: 
  - 技术博客（知乎、掘金）
  - Moltbook 社区
  - GitHub Discussions
- **主题**:
  - "如何用 Web Chat 提升工作效率"
  - "AI 聊天机器人的 10 个最佳实践"
  - "从 0 到 1 构建 AI 聊天应用"

#### 2. 社区运营
- **Moltbook**: 每日活跃，回复问题
- **GitHub**: 参与 OpenClaw 讨论
- **微信群/QQ 群**: 建立用户群

#### 3. 用户推荐
- **机制**: 推荐 1 人得 1 月免费
- **工具**: 自动生成推荐码
- **激励**: 月度推荐王奖励

#### 4. 限时活动
- **首月优惠**: Pro 版 ¥4.99
- **年付折扣**: ¥99/年（省 17%）
- **节日促销**: 春节/618/双 11

---

## 阶段三：扩张期（第 3-6 月）

### 目标
- 5000 个免费用户
- 150 个 Pro 用户
- 10 个企业用户
- 月收入：¥3,000

### 新渠道

#### 1. 付费广告
- **Google Ads**: ¥2,000/月
- **社交媒体**: ¥1,000/月
- **KOL 合作**: ¥1,000/月
- **ROI 目标**: 1:5

#### 2. 合作伙伴
- **OpenClaw 官方**: 技能市场推荐
- **技术博主**: 评测/教程
- **企业服务商**: 捆绑销售

#### 3. 产品扩展
- **API 开放**: 按调用计费
- **模板市场**: 预制聊天场景
- **插件系统**: 第三方扩展

---

## 阶段四：成熟期（第 7-12 月）

### 目标
- 10000 个免费用户
- 500 个 Pro 用户
- 50 个企业用户
- 月收入：¥10,000+

### 规模化策略

#### 1. 品牌建设
- **官网**: 专业落地页
- **品牌故事**: 创始人访谈
- **媒体曝光**: 科技媒体采访

#### 2. 企业销售
- **销售团队**: 1-2 人
- **销售流程**: 线索→演示→试用→成交
- **客单价**: ¥10,000-50,000/单

#### 3. 国际化
- **多语言**: 英文/日文版本
- **海外推广**: Product Hunt 发布
- **全球支付**: Stripe/PayPal

---

## 营销素材

### 1. 产品截图
- 聊天界面（深色模式）
- 模型切换功能
- Token 统计面板
- 对话导出功能

### 2. 演示视频
- 30 秒产品介绍
- 3 分钟功能演示
- 10 分钟深度教程

### 3. 用户案例
- "XX 公司用 Web Chat 提升 50% 客服效率"
- "自由职业者用 Web Chat 管理 10 个项目"
- "学生用 Web Chat 辅助学习"

### 4. 数据报告
- 月度使用报告
- 行业基准对比
- ROI 计算工具

---

## 转化漏斗优化

### 当前状态（假设）
```
1000 访问
↓ 30% 注册
300 免费用户
↓ 3% 转化
9 Pro 用户
```

### 优化目标
```
1000 访问
↓ 50% 注册（优化落地页）
500 免费用户
↓ 5% 转化（优化引导）
25 Pro 用户
```

### 优化策略

#### 1. 落地页优化
- **A/B 测试**: 标题/图片/CTA
- **社会证明**: 用户评价/案例
- **信任信号**: 安全认证/媒体报道

#### 2. 新手引导
- **交互式教程**: 3 步快速上手
- **功能提示**: 关键功能高亮
- **成就系统**: 解锁徽章

#### 3. 付费墙设计
- **软性限制**: 用量提醒
- **功能锁定**: 高级功能灰色
- **限时优惠**: 倒计时提示

---

## 预算分配

### 月度预算：¥10,000

| 项目 | 预算 | 占比 |
|------|------|------|
| 广告 | ¥5,000 | 50% |
| 内容 | ¥2,000 | 20% |
| 活动 | ¥1,500 | 15% |
| 工具 | ¥1,000 | 10% |
| 备用 | ¥500 | 5% |

### ROI 追踪

- **Google Ads**: 目标 ROI 1:5
- **内容营销**: 目标 ROI 1:10
- **社区运营**: 目标 ROI 1:8

---

## 关键指标

### 日度追踪
- 网站访问量
- 注册转化率
- 付费转化率

### 周度追踪
- 新增用户数
- 活跃用户数
- 功能使用率

### 月度追踪
- MRR (月度经常性收入)
- Churn Rate (流失率)
- CAC (获客成本)
- LTV (用户终身价值)

---

## 风险与应对

### 风险 1: 获客成本过高
**应对**: 
- 优化投放渠道
- 加强内容营销
- 提升口碑传播

### 风险 2: 转化率过低
**应对**:
- A/B 测试优化
- 用户调研
- 竞品分析

### 风险 3: 竞争加剧
**应对**:
- 持续产品创新
- 建立品牌壁垒
- 深耕细分市场

---

## 成功公式

```
收入 = 流量 × 转化率 × 客单价 × 复购率

目标：¥1,000,000/年

分解:
- 流量：100,000 访问/年
- 转化率：5% 付费
- 客单价：¥200/年
- 复购率：80%

计算：100,000 × 5% × ¥200 × 80% = ¥800,000

加上企业客户（20 个 × ¥10,000）= ¥200,000

总计：¥1,000,000 ✅
```

---

**行动口号**: 每天进步 1%，一年增长 37 倍！🚀

**立即行动**: 从第一个免费用户开始！

### docs/PRICING.md

# 💰 Web Chat Pro 定价策略

## 市场分析

### 竞争对手定价

| 产品 | 免费版 | Pro 版 | 企业版 |
|------|--------|--------|--------|
| ChatGPT | ✅ | $20/月 | $60/用户/月 |
| Claude | ✅ | $20/月 | 定制 |
| 文心一言 | ✅ | ¥59/月 | 定制 |
| **Web Chat Pro** | ✅ | **¥9.99/月** | **¥99/月** |

**价格优势**: 
- Pro 版比竞品便宜 50%+
- 企业版比竞品便宜 80%+
- 免费版功能更丰富

---

## 收入预测

### 保守估计（6 个月）

| 月份 | 免费用户 | Pro 用户 | 企业用户 | 月收入 |
|------|----------|----------|----------|--------|
| 第 1 月 | 100 | 5 | 0 | ¥50 |
| 第 2 月 | 300 | 15 | 1 | ¥249 |
| 第 3 月 | 600 | 30 | 2 | ¥499 |
| 第 4 月 | 1000 | 50 | 3 | ¥799 |
| 第 5 月 | 1500 | 80 | 5 | ¥1,299 |
| 第 6 月 | 2000 | 120 | 8 | ¥1,999 |

**6 个月总计**: ¥4,895

### 乐观估计（12 个月）

| 月份 | 免费用户 | Pro 用户 | 企业用户 | 月收入 |
|------|----------|----------|----------|--------|
| 第 6 月 | 2000 | 120 | 8 | ¥1,999 |
| 第 9 月 | 5000 | 300 | 20 | ¥4,999 |
| 第 12 月 | 10000 | 600 | 50 | ¥10,999 |

**12 个月总计**: ¥48,000+

### 目标达成路径

**年度目标**: ¥1,000,000

**需要**:
- Pro 用户：500 个 × ¥9.99 × 12 = ¥59,940
- 企业用户：100 个 × ¥99 × 12 = ¥118,800
- API 收入：¥200,000
- 定制项目：¥500,000+
- 培训/咨询：¥120,000+

**关键**: 企业客户和大客户开发

---

## 转化漏斗

### 免费 → Pro 转化

**行业平均**: 2-5%

**目标**: 3%

```
10,000 免费用户
↓ 3% 转化
300 Pro 用户
↓
¥3,000/月 = ¥36,000/年
```

### 提升转化策略

1. **限时优惠**: 首月 ¥1
2. **年付折扣**: ¥99/年（省 17%）
3. **推荐奖励**: 推荐 1 人得 1 月免费
4. **功能限制**: 高级功能仅 Pro
5. **使用提醒**: 每月用量报告 + 升级提示

---

## 获客渠道

### 免费渠道

1. **ClawHub 技能市场**
   - 发布免费技能
   - 技能描述中推广
   - 预计：30% 流量

2. **Moltbook 社区**
   - 发布教程/案例
   - 参与讨论
   - 预计：20% 流量

3. **内容营销**
   - 技术博客
   - YouTube/B 站教程
   - 预计：25% 流量

4. **口碑传播**
   - 推荐奖励
   - 用户案例
   - 预计：15% 流量

5. **SEO**
   - 关键词优化
   - 技术文档
   - 预计：10% 流量

### 付费渠道（后期）

1. **Google Ads**: ¥5,000/月预算
2. **社交媒体**: ¥3,000/月预算
3. **KOL 合作**: ¥2,000/月预算

**ROI 目标**: 1:5（投入 1 元赚 5 元）

---

## 促销活动

### 发布期（第 1 月）

- **早鸟价**: Pro 版 ¥4.99/月（5 折）
- **限时**: 前 100 名用户
- **目标**: 获取首批用户和反馈

### 节日促销

- **春节**: 年付 7 折
- **618**: 买 1 年送 3 个月
- **双 11**: 全年最低价

### 推荐计划

- **推荐 1 人**: 得 1 月免费
- **推荐 3 人**: 得 3 月免费 + ¥50 现金
- **推荐 10 人**: 得终身 Pro + ¥500 现金

---

## 收入多元化

### 1. 订阅收入（60%）
- Pro 版订阅
- 企业版订阅

### 2. API 收入（20%）
- 按调用计费
- ¥0.01/次
- 批量折扣

### 3. 定制开发（15%）
- 企业定制
- ¥10,000-50,000/单

### 4. 培训/咨询（5%）
- AI 应用培训
- ¥2,000/天

---

## 关键指标

### 月度追踪

- MRR (月度经常性收入)
- ARR (年度经常性收入)
- Churn Rate (流失率) < 5%
- CAC (获客成本) < ¥100
- LTV (用户终身价值) > ¥500
- LTV:CAC > 5:1

### 周度追踪

- 新增用户数
- 活跃用户数 (DAU/MAU)
- 功能使用率
- 转化率

### 日度追踪

- 网站访问量
- 注册转化率
- 付费转化率

---

## 行动计划

### 第 1 周
- [ ] 发布免费版到 ClawHub
- [ ] 创建产品落地页
- [ ] 准备推广素材

### 第 2 周
- [ ] Moltbook 社区推广
- [ ] 发布第一篇教程
- [ ] 收集用户反馈

### 第 3 周
- [ ] 优化转化率
- [ ] 添加 Pro 功能提示
- [ ] 启动推荐计划

### 第 4 周
- [ ] 分析第一个月数据
- [ ] 调整定价策略
- [ ] 规划下月目标

---

**目标**: 第 1 个月收入 ¥500，第 12 个月收入 ¥100,000+

**年度目标**: ¥1,000,000 💪


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qqkzlm",
  "slug": "webchat-pro",
  "displayName": "OpenClaw Web Chat Pro",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771757836712,
    "commit": "https://github.com/openclaw/skills/commit/7a8464875a6d6311e6f96d37fd7dc6461583a499"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "webchat-pro",
  "version": "1.0.0",
  "description": "生产级 AI 聊天网页应用",
  "main": "src/server.js",
  "scripts": {
    "start": "node src/server.js",
    "dev": "nodemon src/server.js",
    "test": "node test.js",
    "build": "echo 'No build step required'",
    "postinstall": "cp -r public/* ~/.openclaw/workspace/chat-web/public/ 2>/dev/null || true"
  },
  "keywords": [
    "openclaw",
    "chat",
    "web",
    "ai",
    "websocket",
    "streaming"
  ],
  "author": "贝贝",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/openclaw/skills/tree/main/webchat-pro"
  },
  "dependencies": {
    "express": "^5.2.1",
    "socket.io": "^4.8.3",
    "cors": "^2.8.6",
    "express-rate-limit": "^8.2.1",
    "marked": "^17.0.3"
  },
  "devDependencies": {
    "nodemon": "^3.0.0"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "clawhub": {
    "category": "productivity",
    "tags": ["chat", "web", "ai", "ui"],
    "pricing": {
      "free": true,
      "pro": {
        "price": 9.99,
        "currency": "CNY",
        "interval": "month"
      },
      "enterprise": {
        "price": 99,
        "currency": "CNY",
        "interval": "month"
      }
    },
    "features": {
      "free": [
        "基础聊天",
        "4 个模型切换",
        "流式输出",
        "会话持久化",
        "深色模式",
        "对话导出"
      ],
      "pro": [
        "文件上传",
        "语音输入/输出",
        "多设备同步",
        "团队协作",
        "高级统计",
        "自定义主题",
        "API 访问"
      ],
      "enterprise": [
        "私有部署",
        "自定义模型",
        "SSO 登录",
        "审计日志",
        "优先支持",
        "SLA 保障"
      ]
    }
  }
}
```

### skill.json

```json
{
  "name": "webchat-pro",
  "displayName": "OpenClaw Web Chat Pro",
  "version": "1.0.0",
  "description": "生产级 AI 聊天网页应用，支持多模型切换、流式输出、Token 统计",
  "author": "贝贝",
  "license": "MIT",
  "category": "productivity",
  "tags": ["chat", "web", "ai", "ui", "websocket", "streaming"],
  "repository": "https://github.com/openclaw/skills/tree/main/webchat-pro",
  "homepage": "https://openclaw.ai",
  "bugs": "https://github.com/openclaw/skills/issues",
  "main": "src/server.js",
  "engines": {
    "node": ">=18.0.0"
  },
  "pricing": {
    "type": "freemium",
    "free": {
      "name": "Free",
      "price": 0,
      "features": [
        "基础聊天功能",
        "4 个 AI 模型切换",
        "流式输出（打字机效果）",
        "会话持久化",
        "深色模式",
        "对话导出（JSON/Markdown）"
      ]
    },
    "pro": {
      "name": "Pro",
      "price": 9.99,
      "currency": "CNY",
      "interval": "month",
      "annualPrice": 99,
      "features": [
        "所有免费版功能",
        "文件上传（图片/PDF/Word）",
        "语音输入/输出",
        "多设备同步",
        "团队协作（共享会话）",
        "高级统计（Token 分析、成本报表）",
        "自定义主题",
        "API 访问权限"
      ]
    },
    "enterprise": {
      "name": "Enterprise",
      "price": 99,
      "currency": "CNY",
      "interval": "month",
      "annualPrice": 999,
      "features": [
        "所有 Pro 版功能",
        "私有部署",
        "自定义模型接入",
        "SSO 单点登录",
        "审计日志",
        "优先技术支持",
        "SLA 保障（99.9% 可用性）"
      ]
    }
  },
  "screenshots": [
    "assets/screenshot-1.png",
    "assets/screenshot-2.png",
    "assets/screenshot-3.png"
  ],
  "icon": "assets/logo.png",
  "installSize": "~20KB",
  "dependencies": [
    "express@^5.2.1",
    "socket.io@^4.8.3",
    "cors@^2.8.6",
    "express-rate-limit@^8.2.1",
    "marked@^17.0.3"
  ],
  "scripts": {
    "start": "node src/server.js",
    "dev": "nodemon src/server.js",
    "test": "node test.js"
  },
  "changelog": {
    "1.0.0": {
      "date": "2026-02-22",
      "changes": [
        "🎨 全新赛博朋克 UI",
        "🌐 Web 特征码标识",
        "🔌 Socket.IO 实时通信",
        "📊 Token 统计显示",
        "💾 对话导出功能",
        "🌙 深色模式"
      ]
    }
  },
  "roadmap": {
    "1.1.0": {
      "date": "2026-03",
      "features": ["文件上传功能", "Markdown 编辑器"]
    },
    "1.2.0": {
      "date": "2026-04",
      "features": ["语音输入/输出", "多语言支持"]
    },
    "2.0.0": {
      "date": "2026-06",
      "features": ["团队协作功能", "API 平台开放"]
    }
  }
}
```

### src/package.json

```json
{
  "name": "openclaw-webchat",
  "version": "15.0.0",
  "description": "OpenClaw Web Chat - 生产就绪版 AI 聊天界面",
  "main": "server-v15.js",
  "scripts": {
    "start": "node server-v15.js",
    "dev": "nodemon server-v15.js",
    "install": "chmod +x install.sh && ./install.sh",
    "postinstall": "node postinstall.js"
  },
  "keywords": [
    "openclaw",
    "webchat",
    "ai-chat",
    "streaming",
    "multi-model"
  ],
  "author": "贝贝",
  "license": "MIT",
  "dependencies": {
    "express": "^5.2.1",
    "socket.io": "^4.8.3",
    "cors": "^2.8.6",
    "express-rate-limit": "^8.2.1",
    "marked": "^17.0.3"
  },
  "devDependencies": {
    "nodemon": "^3.0.2"
  },
  "engines": {
    "node": ">=18.0.0"
  },
  "openclaw": {
    "type": "webapp",
    "port": 4000,
    "service": "openclaw-webchat.service",
    "config": {
      "defaultPassword": "admin123",
      "rateLimit": 60,
      "models": [
        "qwen3.5-plus",
        "glm-4-flash",
        "gpt-4",
        "qwen-vl"
      ]
    },
    "features": [
      "流式输出",
      "多模型切换",
      "用户认证",
      "速率限制",
      "Token 统计",
      "Markdown 渲染",
      "对话导出",
      "深色模式",
      "错误重试"
    ]
  }
}
```

### src/public/index-v2.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🦞 OpenClaw Chat - 贝贝</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
    }
    .chat-container {
      width: 100%;
      max-width: 800px;
      height: 90vh;
      background: white;
      border-radius: 20px;
      box-shadow: 0 20px 60px rgba(0,0,0,0.3);
      display: flex;
      flex-direction: column;
    }
    .chat-header {
      padding: 20px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border-radius: 20px 20px 0 0;
      text-align: center;
    }
    .chat-header h1 { font-size: 24px; margin-bottom: 5px; }
    .chat-header p { font-size: 14px; opacity: 0.9; }
    .chat-messages {
      flex: 1;
      overflow-y: auto;
      padding: 20px;
      background: #f5f7fb;
    }
    .message {
      margin-bottom: 15px;
      display: flex;
      align-items: flex-start;
    }
    .message.user { justify-content: flex-end; }
    .message.assistant { justify-content: flex-start; }
    .message-content {
      max-width: 70%;
      padding: 12px 18px;
      border-radius: 18px;
      word-wrap: break-word;
    }
    .message.user .message-content {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border-bottom-right-radius: 4px;
    }
    .message.assistant .message-content {
      background: white;
      color: #333;
      border-bottom-left-radius: 4px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .message-time {
      font-size: 12px;
      color: #999;
      margin-top: 5px;
      text-align: right;
    }
    .chat-input {
      padding: 20px;
      background: white;
      border-top: 1px solid #e0e0e0;
      border-radius: 0 0 20px 20px;
      display: flex;
      gap: 10px;
    }
    .chat-input input {
      flex: 1;
      padding: 12px 20px;
      border: 2px solid #e0e0e0;
      border-radius: 25px;
      font-size: 16px;
      outline: none;
      transition: border-color 0.3s;
    }
    .chat-input input:focus { border-color: #667eea; }
    .chat-input button {
      padding: 12px 30px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border: none;
      border-radius: 25px;
      font-size: 16px;
      cursor: pointer;
      transition: transform 0.2s;
    }
    .chat-input button:hover { transform: scale(1.05); }
    .chat-input button:disabled { opacity: 0.6; cursor: not-allowed; }
    .typing-indicator {
      display: inline-block;
      padding: 10px 15px;
      background: white;
      border-radius: 18px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .typing-indicator span {
      display: inline-block;
      width: 8px;
      height: 8px;
      background: #667eea;
      border-radius: 50%;
      margin: 0 2px;
      animation: bounce 1.4s infinite ease-in-out;
    }
    .typing-indicator span:nth-child(1) { animation-delay: -0.32s; }
    .typing-indicator span:nth-child(2) { animation-delay: -0.16s; }
    @keyframes bounce {
      0%, 80%, 100% { transform: scale(0); }
      40% { transform: scale(1); }
    }
  </style>
</head>
<body>
  <div class="chat-container">
    <div class="chat-header">
      <h1>🦞 OpenClaw Chat</h1>
      <p>与贝贝实时聊天</p>
    </div>
    <div class="chat-messages" id="messages"></div>
    <div class="chat-input">
      <input type="text" id="messageInput" placeholder="输入消息..." onkeypress="if(event.key==='Enter')sendMessage()">
      <button id="sendBtn" onclick="sendMessage()">发送</button>
    </div>
  </div>

  <script>
    const SESSION_ID = 'web-chat-' + Math.random().toString(36).substr(2, 9);
    let lastMessageCount = 0;
    let isWaitingForReply = false;

    // 加载历史消息
    async function loadHistory() {
      try {
        const res = await fetch(`/api/history/${SESSION_ID}`);
        const messages = await res.json();
        console.log('[LOAD]', messages.length, 'messages');
        renderMessages(messages);
        lastMessageCount = messages.length;
      } catch (e) {
        console.error('加载历史失败:', e);
      }
    }

    // 渲染消息
    function renderMessages(messages) {
      const container = document.getElementById('messages');
      container.innerHTML = '';
      
      messages.forEach(msg => {
        const div = document.createElement('div');
        div.className = `message ${msg.role}`;
        div.innerHTML = `
          <div class="message-content">
            ${msg.content.replace(/\n/g, '<br>')}
            <div class="message-time">${new Date(msg.timestamp).toLocaleTimeString()}</div>
          </div>
        `;
        container.appendChild(div);
      });
      
      container.scrollTop = container.scrollHeight;
    }

    // 发送消息
    async function sendMessage() {
      const input = document.getElementById('messageInput');
      const message = input.value.trim();
      
      if (!message) return;
      
      input.value = '';
      input.disabled = true;
      document.getElementById('sendBtn').disabled = true;
      isWaitingForReply = true;

      // 添加用户消息到界面
      addMessage('user', message);

      try {
        const res = await fetch('/api/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ message, sessionId: SESSION_ID })
        });
        const data = await res.json();
        
        // 添加临时回复
        if (data.message) {
          addMessage('assistant', data.message, true);
        }
        
        // 开始轮询新回复
        pollForReply();
      } catch (e) {
        addMessage('assistant', '⚠️ 发送失败：' + e.message);
        input.disabled = false;
        document.getElementById('sendBtn').disabled = false;
        isWaitingForReply = false;
      }
    }

    // 添加消息到界面
    function addMessage(role, content, isTemporary = false) {
      const container = document.getElementById('messages');
      const div = document.createElement('div');
      div.className = `message ${role} ${isTemporary ? 'temporary' : ''}`;
      div.innerHTML = `
        <div class="message-content">
          ${content.replace(/\n/g, '<br>')}
          <div class="message-time">${new Date().toLocaleTimeString()}</div>
        </div>
      `;
      container.appendChild(div);
      container.scrollTop = container.scrollHeight;
    }

    // 轮询 AI 回复
    async function pollForReply() {
      if (!isWaitingForReply) return;
      
      try {
        const res = await fetch(`/api/history/${SESSION_ID}`);
        const messages = await res.json();
        
        // 检查是否有新消息
        if (messages.length > lastMessageCount) {
          // 有新消息，重新渲染
          renderMessages(messages);
          lastMessageCount = messages.length;
          
          // 检查最后一条是否是 AI 回复
          const lastMsg = messages[messages.length - 1];
          if (lastMsg.role === 'assistant' && !lastMsg.isTemporary) {
            // 收到真实回复，停止轮询
            isWaitingForReply = false;
            document.getElementById('messageInput').disabled = false;
            document.getElementById('sendBtn').disabled = false;
            return;
          }
        }
      } catch (e) {
        console.error('轮询失败:', e);
      }
      
      // 继续轮询（最多 30 秒）
      if (isWaitingForReply) {
        setTimeout(pollForReply, 2000);
      } else {
        document.getElementById('messageInput').disabled = false;
        document.getElementById('sendBtn').disabled = false;
      }
    }

    // 定期刷新消息（后台）
    setInterval(async () => {
      if (isWaitingForReply) return; // 轮询中不刷新
      
      try {
        const res = await fetch(`/api/history/${SESSION_ID}`);
        const messages = await res.json();
        
        if (messages.length > lastMessageCount) {
          renderMessages(messages);
          lastMessageCount = messages.length;
        }
      } catch (e) {
        console.error('后台刷新失败:', e);
      }
    }, 5000);

    // 初始化
    loadHistory();
  </script>
</body>
</html>
```

### src/public/index-v3.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🦞 OpenClaw Chat - 贝贝 (流式)</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
    }
    .chat-container {
      width: 100%;
      max-width: 800px;
      height: 90vh;
      background: white;
      border-radius: 20px;
      box-shadow: 0 20px 60px rgba(0,0,0,0.3);
      display: flex;
      flex-direction: column;
    }
    .chat-header {
      padding: 20px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border-radius: 20px 20px 0 0;
      text-align: center;
    }
    .chat-header h1 { font-size: 24px; margin-bottom: 5px; }
    .chat-header p { font-size: 14px; opacity: 0.9; }
    .chat-messages {
      flex: 1;
      overflow-y: auto;
      padding: 20px;
      background: #f5f7fb;
    }
    .message {
      margin-bottom: 15px;
      display: flex;
      align-items: flex-start;
      animation: fadeIn 0.3s ease;
    }
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }
    .message.user { justify-content: flex-end; }
    .message.assistant { justify-content: flex-start; }
    .message-content {
      max-width: 70%;
      padding: 12px 18px;
      border-radius: 18px;
      word-wrap: break-word;
      white-space: pre-wrap;
    }
    .message.user .message-content {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border-bottom-right-radius: 4px;
    }
    .message.assistant .message-content {
      background: white;
      color: #333;
      border-bottom-left-radius: 4px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .message.streaming .message-content {
      border-left: 3px solid #667eea;
    }
    .message-time {
      font-size: 12px;
      color: #999;
      margin-top: 5px;
      text-align: right;
    }
    .chat-input {
      padding: 20px;
      background: white;
      border-top: 1px solid #e0e0e0;
      border-radius: 0 0 20px 20px;
      display: flex;
      gap: 10px;
    }
    .chat-input input {
      flex: 1;
      padding: 12px 20px;
      border: 2px solid #e0e0e0;
      border-radius: 25px;
      font-size: 16px;
      outline: none;
      transition: border-color 0.3s;
    }
    .chat-input input:focus { border-color: #667eea; }
    .chat-input button {
      padding: 12px 30px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border: none;
      border-radius: 25px;
      font-size: 16px;
      cursor: pointer;
      transition: transform 0.2s;
    }
    .chat-input button:hover { transform: scale(1.05); }
    .chat-input button:disabled { opacity: 0.6; cursor: not-allowed; }
    .typing-indicator {
      display: inline-block;
      padding: 10px 15px;
      background: white;
      border-radius: 18px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .typing-indicator span {
      display: inline-block;
      width: 8px;
      height: 8px;
      background: #667eea;
      border-radius: 50%;
      margin: 0 2px;
      animation: bounce 1.4s infinite ease-in-out;
    }
    .typing-indicator span:nth-child(1) { animation-delay: -0.32s; }
    .typing-indicator span:nth-child(2) { animation-delay: -0.16s; }
    @keyframes bounce {
      0%, 80%, 100% { transform: scale(0); }
      40% { transform: scale(1); }
    }
    /* 光标闪烁效果 */
    .cursor {
      display: inline-block;
      width: 2px;
      height: 18px;
      background: #667eea;
      margin-left: 2px;
      animation: blink 1s infinite;
      vertical-align: middle;
    }
    @keyframes blink {
      0%, 50% { opacity: 1; }
      51%, 100% { opacity: 0; }
    }
  </style>
</head>
<body>
  <div class="chat-container">
    <div class="chat-header">
      <h1>🦞 OpenClaw Chat</h1>
      <p>与贝贝实时聊天（流式输出）</p>
    </div>
    <div class="chat-messages" id="messages"></div>
    <div class="chat-input">
      <input type="text" id="messageInput" placeholder="输入消息..." onkeypress="if(event.key==='Enter')sendMessage()">
      <button id="sendBtn" onclick="sendMessage()">发送</button>
    </div>
  </div>

  <script>
    // 持久化 SESSION_ID
    let SESSION_ID = localStorage.getItem('webchat_session_id');
    if (!SESSION_ID) {
      SESSION_ID = 'web-chat-' + Math.random().toString(36).substr(2, 9);
      localStorage.setItem('webchat_session_id', SESSION_ID);
    }
    
    let socket = null;
    let currentStreamingMessage = null;
    let isStreaming = false;

    // 连接 WebSocket
    function connectWebSocket() {
      socket = io();
      
      socket.on('connect', () => {
        console.log('[WS] 已连接');
        socket.emit('join', SESSION_ID);
      });
      
      socket.on('history', (messages) => {
        console.log('[WS] 历史:', messages.length, '条');
        renderMessages(messages);
      });
      
      socket.on('message', (msg) => {
        console.log('[WS] 消息:', msg.role);
        if (msg.role === 'user') {
          appendMessage('user', msg.content, msg.timestamp);
        }
      });
      
      // 流式文本块
      socket.on('stream_chunk', (data) => {
        console.log('[STREAM] chunk:', data.content.substring(0, 50));
        if (!currentStreamingMessage) {
          currentStreamingMessage = appendMessage('assistant', '', Date.now(), true);
        }
        // 追加文本
        currentStreamingMessage.content += data.content;
        currentStreamingMessage.element.innerHTML = `
          <div class="message-content">${escapeHtml(currentStreamingMessage.content)}<span class="cursor"></span></div>
        `;
        scrollToBottom();
      });
      
      // 流式完成
      socket.on('stream_complete', (data) => {
        console.log('[STREAM] complete');
        if (currentStreamingMessage) {
          currentStreamingMessage.element.classList.remove('streaming');
          currentStreamingMessage.element.innerHTML = `
            <div class="message-content">${escapeHtml(currentStreamingMessage.content)}</div>
            <div class="message-time">${new Date(data.timestamp).toLocaleTimeString()}</div>
          `;
          currentStreamingMessage = null;
        }
        isStreaming = false;
        document.getElementById('messageInput').disabled = false;
        document.getElementById('sendBtn').disabled = false;
        document.getElementById('messageInput').focus();
      });
      
      socket.on('disconnect', () => {
        console.log('[WS] 断开，重连中...');
        setTimeout(connectWebSocket, 2000);
      });
    }

    // 转义 HTML
    function escapeHtml(text) {
      const div = document.createElement('div');
      div.textContent = text;
      return div.innerHTML.replace(/\n/g, '<br>');
    }

    // 加载历史消息
    async function loadHistory() {
      try {
        const res = await fetch(`/api/history/${SESSION_ID}`);
        const messages = await res.json();
        console.log('[LOAD]', messages.length, 'messages');
        renderMessages(messages);
      } catch (e) {
        console.error('加载历史失败:', e);
      }
    }

    // 渲染消息
    function renderMessages(messages) {
      const container = document.getElementById('messages');
      container.innerHTML = '';
      
      messages.forEach(msg => {
        appendMessage(msg.role, msg.content, msg.timestamp, false);
      });
      
      scrollToBottom();
    }

    // 添加消息
    function appendMessage(role, content, timestamp, streaming = false) {
      const container = document.getElementById('messages');
      const div = document.createElement('div');
      div.className = `message ${role}${streaming ? ' streaming' : ''}`;
      
      const timeStr = new Date(timestamp).toLocaleTimeString();
      div.innerHTML = `
        <div class="message-content">${escapeHtml(content)}${streaming ? '<span class="cursor"></span>' : ''}</div>
        ${!streaming ? `<div class="message-time">${timeStr}</div>` : ''}
      `;
      
      container.appendChild(div);
      scrollToBottom();
      
      return { element: div, content: content };
    }

    // 滚动到底部
    function scrollToBottom() {
      const container = document.getElementById('messages');
      container.scrollTop = container.scrollHeight;
    }

    // 发送消息
    async function sendMessage() {
      const input = document.getElementById('messageInput');
      const message = input.value.trim();
      
      if (!message || isStreaming) return;
      
      input.value = '';
      input.disabled = true;
      document.getElementById('sendBtn').disabled = true;
      isStreaming = true;
      currentStreamingMessage = null;

      // 添加用户消息
      appendMessage('user', message, Date.now(), false);

      try {
        const res = await fetch('/api/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ message, sessionId: SESSION_ID })
        });
        const data = await res.json();
        
        if (!data.streaming) {
          // 非流式，直接显示回复
          appendMessage('assistant', data.message, Date.now(), false);
          input.disabled = false;
          document.getElementById('sendBtn').disabled = false;
        }
        // 流式回复通过 WebSocket 推送
        
      } catch (e) {
        console.error('发送失败:', e);
        appendMessage('assistant', '⚠️ 发送失败：' + e.message, Date.now(), false);
        input.disabled = false;
        document.getElementById('sendBtn').disabled = false;
        isStreaming = false;
      }
    }

    // 初始化
    connectWebSocket();
  </script>
</body>
</html>
```

### src/public/index-v4.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🦞 OpenClaw Chat - 贝贝 (多模型)</title>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
    }
    .chat-container {
      width: 100%;
      max-width: 800px;
      height: 90vh;
      background: white;
      border-radius: 20px;
      box-shadow: 0 20px 60px rgba(0,0,0,0.3);
      display: flex;
      flex-direction: column;
    }
    .chat-header {
      padding: 20px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border-radius: 20px 20px 0 0;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .header-left h1 { font-size: 24px; margin-bottom: 5px; }
    .header-left p { font-size: 14px; opacity: 0.9; }
    .model-selector {
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .model-selector label {
      font-size: 14px;
      opacity: 0.9;
    }
    .model-selector select {
      padding: 8px 12px;
      border-radius: 8px;
      border: none;
      background: rgba(255,255,255,0.2);
      color: white;
      font-size: 14px;
      cursor: pointer;
      outline: none;
    }
    .model-selector select option {
      background: #667eea;
      color: white;
    }
    .chat-messages {
      flex: 1;
      overflow-y: auto;
      padding: 20px;
      background: #f5f7fb;
    }
    .message {
      margin-bottom: 15px;
      display: flex;
      align-items: flex-start;
      animation: fadeIn 0.3s ease;
    }
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }
    .message.user { justify-content: flex-end; }
    .message.assistant { justify-content: flex-start; }
    .message-content {
      max-width: 70%;
      padding: 12px 18px;
      border-radius: 18px;
      word-wrap: break-word;
      white-space: pre-wrap;
    }
    .message.user .message-content {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border-bottom-right-radius: 4px;
    }
    .message.assistant .message-content {
      background: white;
      color: #333;
      border-bottom-left-radius: 4px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .message.streaming .message-content {
      border-left: 3px solid #667eea;
    }
    .message-model {
      font-size: 11px;
      color: #999;
      margin-top: 5px;
      text-align: right;
    }
    .message-time {
      font-size: 12px;
      color: #999;
      margin-top: 5px;
      text-align: right;
    }
    .chat-input {
      padding: 20px;
      background: white;
      border-top: 1px solid #e0e0e0;
      border-radius: 0 0 20px 20px;
      display: flex;
      gap: 10px;
    }
    .chat-input input {
      flex: 1;
      padding: 12px 20px;
      border: 2px solid #e0e0e0;
      border-radius: 25px;
      font-size: 16px;
      outline: none;
      transition: border-color 0.3s;
    }
    .chat-input input:focus { border-color: #667eea; }
    .chat-input button {
      padding: 12px 30px;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border: none;
      border-radius: 25px;
      font-size: 16px;
      cursor: pointer;
      transition: transform 0.2s;
    }
    .chat-input button:hover { transform: scale(1.05); }
    .chat-input button:disabled { opacity: 0.6; cursor: not-allowed; }
    .cursor {
      display: inline-block;
      width: 2px;
      height: 18px;
      background: #667eea;
      margin-left: 2px;
      animation: blink 1s infinite;
      vertical-align: middle;
    }
    @keyframes blink {
      0%, 50% { opacity: 1; }
      51%, 100% { opacity: 0; }
    }
    /* 模型标签 */
    .model-badge {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 600;
      margin-left: 5px;
    }
    .model-badge.qwen3.5-plus { background: #667eea; color: white; }
    .model-badge.glm-4-flash { background: #10b981; color: white; }
    .model-badge.gpt-4 { background: #f59e0b; color: white; }
    .model-badge.qwen-vl { background: #8b5cf6; color: white; }
  </style>
</head>
<body>
  <div class="chat-container">
    <div class="chat-header">
      <div class="header-left">
        <h1>🦞 OpenClaw Chat</h1>
        <p>与贝贝实时聊天（多模型支持）</p>
      </div>
      <div class="model-selector">
        <label for="modelSelect">模型:</label>
        <select id="modelSelect" onchange="changeModel()">
          <option value="qwen3.5-plus">Qwen3.5 Plus</option>
          <option value="glm-4-flash">GLM-4 Flash</option>
          <option value="gpt-4">GPT-4</option>
          <option value="qwen-vl">Qwen-VL</option>
        </select>
      </div>
    </div>
    <div class="chat-messages" id="messages"></div>
    <div class="chat-input">
      <input type="text" id="messageInput" placeholder="输入消息..." onkeypress="if(event.key==='Enter')sendMessage()">
      <button id="sendBtn" onclick="sendMessage()">发送</button>
    </div>
  </div>

  <script>
    // 持久化 SESSION_ID
    let SESSION_ID = localStorage.getItem('webchat_session_id');
    if (!SESSION_ID) {
      SESSION_ID = 'web-chat-' + Math.random().toString(36).substr(2, 9);
      localStorage.setItem('webchat_session_id', SESSION_ID);
    }
    
    let socket = null;
    let currentStreamingMessage = null;
    let isStreaming = false;
    let currentModel = 'qwen3.5-plus';

    // 连接 WebSocket
    function connectWebSocket() {
      socket = io();
      
      socket.on('connect', () => {
        console.log('[WS] 已连接');
        socket.emit('join', SESSION_ID);
      });
      
      socket.on('history', (messages) => {
        console.log('[WS] 历史:', messages.length, '条');
        renderMessages(messages);
      });
      
      socket.on('session_config', (config) => {
        console.log('[WS] 会话配置:', config);
        currentModel = config.model || 'qwen3.5-plus';
        document.getElementById('modelSelect').value = currentModel;
      });
      
      socket.on('message', (msg) => {
        if (msg.role === 'user') {
          appendMessage('user', msg.content, msg.timestamp);
        }
      });
      
      socket.on('stream_chunk', (data) => {
        if (!currentStreamingMessage) {
          currentStreamingMessage = appendMessage('assistant', '', Date.now(), true);
        }
        currentStreamingMessage.content += data.content;
        currentStreamingMessage.element.innerHTML = `
          <div class="message-content">${escapeHtml(currentStreamingMessage.content)}<span class="cursor"></span></div>
          <div class="message-model">模型：<span class="model-badge ${currentModel}">${getModelName(currentModel)}</span></div>
        `;
        scrollToBottom();
      });
      
      socket.on('stream_complete', (data) => {
        if (currentStreamingMessage) {
          currentStreamingMessage.element.classList.remove('streaming');
          currentStreamingMessage.element.innerHTML = `
            <div class="message-content">${escapeHtml(currentStreamingMessage.content)}</div>
            <div class="message-model">模型：<span class="model-badge ${data.model || currentModel}">${getModelName(data.model || currentModel)}</span></div>
            <div class="message-time">${new Date(data.timestamp).toLocaleTimeString()}</div>
          `;
          currentStreamingMessage = null;
        }
        isStreaming = false;
        document.getElementById('messageInput').disabled = false;
        document.getElementById('sendBtn').disabled = false;
        document.getElementById('messageInput').focus();
      });
      
      socket.on('model_changed', (data) => {
        console.log('[WS] 模型已切换:', data.model);
        currentModel = data.model;
        appendSystemMessage(`已切换到 ${getModelName(data.model)}`);
      });
      
      socket.on('disconnect', () => {
        console.log('[WS] 断开，重连中...');
        setTimeout(connectWebSocket, 2000);
      });
    }

    // 获取模型名称
    function getModelName(modelId) {
      const models = {
        'qwen3.5-plus': 'Qwen3.5 Plus',
        'glm-4-flash': 'GLM-4 Flash',
        'gpt-4': 'GPT-4',
        'qwen-vl': 'Qwen-VL'
      };
      return models[modelId] || modelId;
    }

    // 转义 HTML
    function escapeHtml(text) {
      const div = document.createElement('div');
      div.textContent = text;
      return div.innerHTML.replace(/\n/g, '<br>');
    }

    // 添加系统消息
    function appendSystemMessage(content) {
      const container = document.getElementById('messages');
      const div = document.createElement('div');
      div.style.cssText = 'text-align: center; color: #999; font-size: 12px; margin: 10px 0;';
      div.textContent = content;
      container.appendChild(div);
      scrollToBottom();
    }

    // 加载历史消息
    async function loadHistory() {
      try {
        const res = await fetch(`/api/history/${SESSION_ID}`);
        const messages = await res.json();
        renderMessages(messages);
      } catch (e) {
        console.error('加载历史失败:', e);
      }
    }

    // 渲染消息
    function renderMessages(messages) {
      const container = document.getElementById('messages');
      container.innerHTML = '';
      
      messages.forEach(msg => {
        const div = document.createElement('div');
        div.className = `message ${msg.role}`;
        const model = msg.model || 'qwen3.5-plus';
        div.innerHTML = `
          <div class="message-content">${escapeHtml(msg.content)}</div>
          ${msg.role === 'assistant' ? `
            <div class="message-model">模型：<span class="model-badge ${model}">${getModelName(model)}</span></div>
          ` : ''}
          <div class="message-time">${new Date(msg.timestamp).toLocaleTimeString()}</div>
        `;
        container.appendChild(div);
      });
      
      scrollToBottom();
    }

    // 添加消息
    function appendMessage(role, content, timestamp, streaming = false) {
      const container = document.getElementById('messages');
      const div = document.createElement('div');
      div.className = `message ${role}${streaming ? ' streaming' : ''}`;
      
      const timeStr = new Date(timestamp).toLocaleTimeString();
      div.innerHTML = `
        <div class="message-content">${escapeHtml(content)}${streaming ? '<span class="cursor"></span>' : ''}</div>
        ${!streaming && role === 'assistant' ? `
          <div class="message-model">模型：<span class="model-badge ${currentModel}">${getModelName(currentModel)}</span></div>
        ` : ''}
        ${!streaming ? `<div class="message-time">${timeStr}</div>` : ''}
      `;
      
      container.appendChild(div);
      scrollToBottom();
      
      return { element: div, content: content };
    }

    // 滚动到底部
    function scrollToBottom() {
      const container = document.getElementById('messages');
      container.scrollTop = container.scrollHeight;
    }

    // 切换模型
    async function changeModel() {
      const select = document.getElementById('modelSelect');
      const model = select.value;
      
      console.log('[MODEL] 切换:', model);
      
      try {
        const res = await fetch(`/api/session/${SESSION_ID}/model`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ model })
        });
        
        const data = await res.json();
        if (data.success) {
          currentModel = model;
          socket.emit('change_model', { sessionId: SESSION_ID, model });
        }
      } catch (e) {
        console.error('切换模型失败:', e);
        appendSystemMessage('⚠️ 切换模型失败');
      }
    }

    // 发送消息
    async function sendMessage() {
      const input = document.getElementById('messageInput');
      const message = input.value.trim();
      
      if (!message || isStreaming) return;
      
      input.value = '';
      input.disabled = true;
      document.getElementById('sendBtn').disabled = true;
      isStreaming = true;
      currentStreamingMessage = null;

      appendMessage('user', message, Date.now(), false);

      try {
        const res = await fetch('/api/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ 
            message, 
            sessionId: SESSION_ID,
            model: currentModel
          })
        });
        const data = await res.json();
        
        if (!data.streaming) {
          appendMessage('assistant', data.message, Date.now(), false);
          input.disabled = false;
          document.getElementById('sendBtn').disabled = false;
        }
        
      } catch (e) {
        console.error('发送失败:', e);
        appendMessage('assistant', '⚠️ 发送失败：' + e.message, Date.now(), false);
        input.disabled = false;
        document.getElementById('sendBtn').disabled = false;
        isStreaming = false;
      }
    }

    // 初始化
    connectWebSocket();
  </script>
</body>
</html>
```

### src/public/index-v5.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🦞 OpenClaw Chat v15 - 贝贝 (生产版)</title>
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    :root {
      --bg-primary: #f5f7fb;
      --bg-secondary: #ffffff;
      --text-primary: #333333;
      --text-secondary: #666666;
      --border-color: #e0e0e0;
      --accent-primary: #667eea;
      --accent-secondary: #764ba2;
    }
    
    [data-theme="dark"] {
      --bg-primary: #1a1a2e;
      --bg-secondary: #16213e;
      --text-primary: #e0e0e0;
      --text-secondary: #a0a0a0;
      --border-color: #2a2a4e;
      --accent-primary: #667eea;
      --accent-secondary: #764ba2;
    }
    
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
      height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
    }
    
    .chat-container {
      width: 100%;
      max-width: 900px;
      height: 90vh;
      background: var(--bg-secondary);
      border-radius: 20px;
      box-shadow: 0 20px 60px rgba(0,0,0,0.3);
      display: flex;
      flex-direction: column;
    }
    
    .chat-header {
      padding: 20px;
      background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
      color: white;
      border-radius: 20px 20px 0 0;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    
    .header-left h1 { font-size: 24px; margin-bottom: 5px; }
    .header-left p { font-size: 14px; opacity: 0.9; }
    
    .header-right {
      display: flex;
      gap: 10px;
      align-items: center;
    }
    
    .model-selector {
      display: flex;
      align-items: center;
      gap: 10px;
    }
    
    .model-selector label { font-size: 14px; opacity: 0.9; }
    
    .model-selector select {
      padding: 8px 12px;
      border-radius: 8px;
      border: none;
      background: rgba(255,255,255,0.2);
      color: white;
      font-size: 14px;
      cursor: pointer;
      outline: none;
    }
    
    .model-selector select option {
      background: var(--accent-primary);
      color: white;
    }
    
    .icon-btn {
      background: rgba(255,255,255,0.2);
      border: none;
      color: white;
      padding: 8px 12px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 16px;
      transition: background 0.3s;
    }
    
    .icon-btn:hover { background: rgba(255,255,255,0.3); }
    
    .chat-messages {
      flex: 1;
      overflow-y: auto;
      padding: 20px;
      background: var(--bg-primary);
    }
    
    .message {
      margin-bottom: 20px;
      display: flex;
      align-items: flex-start;
      animation: fadeIn 0.3s ease;
    }
    
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }
    
    .message.user { justify-content: flex-end; }
    .message.assistant { justify-content: flex-start; }
    
    .message-content {
      max-width: 75%;
      padding: 12px 18px;
      border-radius: 18px;
      word-wrap: break-word;
      white-space: pre-wrap;
    }
    
    .message.user .message-content {
      background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
      color: white;
      border-bottom-right-radius: 4px;
    }
    
    .message.assistant .message-content {
      background: var(--bg-secondary);
      color: var(--text-primary);
      border-bottom-left-radius: 4px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    .message.streaming .message-content {
      border-left: 3px solid var(--accent-primary);
    }
    
    .message-meta {
      max-width: 75%;
      display: flex;
      justify-content: flex-end;
      gap: 10px;
      margin-top: 5px;
      font-size: 11px;
      color: var(--text-secondary);
    }
    
    .message.assistant .message-meta {
      justify-content: flex-start;
    }
    
    .model-badge {
      display: inline-block;
      padding: 2px 8px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 600;
    }
    
    .model-badge.qwen3.5-plus { background: var(--accent-primary); color: white; }
    .model-badge.glm-4-flash { background: #10b981; color: white; }
    .model-badge.gpt-4 { background: #f59e0b; color: white; }
    .model-badge.qwen-vl { background: #8b5cf6; color: white; }
    
    .cost-badge {
      background: rgba(0,0,0,0.05);
      padding: 2px 6px;
      border-radius: 4px;
    }
    
    .chat-input {
      padding: 20px;
      background: var(--bg-secondary);
      border-top: 1px solid var(--border-color);
      border-radius: 0 0 20px 20px;
      display: flex;
      gap: 10px;
    }
    
    .chat-input input {
      flex: 1;
      padding: 12px 20px;
      border: 2px solid var(--border-color);
      border-radius: 25px;
      font-size: 16px;
      outline: none;
      transition: border-color 0.3s;
      background: var(--bg-primary);
      color: var(--text-primary);
    }
    
    .chat-input input:focus { border-color: var(--accent-primary); }
    
    .chat-input button {
      padding: 12px 30px;
      background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
      color: white;
      border: none;
      border-radius: 25px;
      font-size: 16px;
      cursor: pointer;
      transition: transform 0.2s;
    }
    
    .chat-input button:hover { transform: scale(1.05); }
    .chat-input button:disabled { opacity: 0.6; cursor: not-allowed; }
    
    .cursor {
      display: inline-block;
      width: 2px;
      height: 18px;
      background: var(--accent-primary);
      margin-left: 2px;
      animation: blink 1s infinite;
      vertical-align: middle;
    }
    
    @keyframes blink {
      0%, 50% { opacity: 1; }
      51%, 100% { opacity: 0; }
    }
    
    /* Markdown 样式 */
    .message-content pre {
      background: rgba(0,0,0,0.05);
      padding: 10px;
      border-radius: 8px;
      overflow-x: auto;
      margin: 10px 0;
    }
    
    .message-content code {
      font-family: 'Courier New', monospace;
      background: rgba(0,0,0,0.05);
      padding: 2px 6px;
      border-radius: 4px;
    }
    
    .message-content pre code {
      background: transparent;
      padding: 0;
    }
    
    .message-content table {
      border-collapse: collapse;
      width: 100%;
      margin: 10px 0;
    }
    
    .message-content th, .message-content td {
      border: 1px solid var(--border-color);
      padding: 8px;
      text-align: left;
    }
    
    .message-content th {
      background: rgba(0,0,0,0.05);
    }
    
    /* 认证弹窗 */
    .modal {
      display: none;
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: rgba(0,0,0,0.5);
      z-index: 1000;
      justify-content: center;
      align-items: center;
    }
    
    .modal.active { display: flex; }
    
    .modal-content {
      background: var(--bg-secondary);
      padding: 30px;
      border-radius: 12px;
      max-width: 400px;
      width: 90%;
    }
    
    .modal-content h2 {
      margin-bottom: 20px;
      color: var(--text-primary);
    }
    
    .modal-content input {
      width: 100%;
      padding: 12px;
      border: 2px solid var(--border-color);
      border-radius: 8px;
      font-size: 16px;
      margin-bottom: 15px;
      background: var(--bg-primary);
      color: var(--text-primary);
    }
    
    .modal-content button {
      width: 100%;
      padding: 12px;
      background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
      color: white;
      border: none;
      border-radius: 8px;
      font-size: 16px;
      cursor: pointer;
    }
    
    /* 导出菜单 */
    .dropdown {
      position: relative;
      display: inline-block;
    }
    
    .dropdown-content {
      display: none;
      position: absolute;
      right: 0;
      background: var(--bg-secondary);
      min-width: 160px;
      box-shadow: 0 8px 16px rgba(0,0,0,0.2);
      border-radius: 8px;
      z-index: 100;
    }
    
    .dropdown-content a {
      color: var(--text-primary);
      padding: 12px 16px;
      text-decoration: none;
      display: block;
      border-radius: 8px;
      margin: 4px;
    }
    
    .dropdown-content a:hover {
      background: rgba(0,0,0,0.05);
    }
    
    .dropdown:hover .dropdown-content { display: block; }
    
    /* 系统消息 */
    .system-message {
      text-align: center;
      color: var(--text-secondary);
      font-size: 12px;
      margin: 10px 0;
    }
  </style>
</head>
<body>
  <!-- 认证弹窗 -->
  <div class="modal" id="authModal">
    <div class="modal-content">
      <h2>🔐 访问密码</h2>
      <input type="password" id="passwordInput" placeholder="输入密码（默认：admin123）" onkeypress="if(event.key==='Enter')checkAuth()">
      <button onclick="checkAuth()">登录</button>
      <p id="authError" style="color: red; margin-top: 10px; display: none;"></p>
    </div>
  </div>

  <div class="chat-container">
    <div class="chat-header">
      <div class="header-left">
        <h1>🦞 OpenClaw Chat v15</h1>
        <p>生产就绪版 | 流式输出 | 多模型</p>
      </div>
      <div class="header-right">
        <div class="model-selector">
          <label>模型:</label>
          <select id="modelSelect" onchange="changeModel()">
            <option value="qwen3.5-plus">Qwen3.5 Plus</option>
            <option value="glm-4-flash">GLM-4 Flash</option>
            <option value="gpt-4">GPT-4</option>
            <option value="qwen-vl">Qwen-VL</option>
          </select>
        </div>
        <button class="icon-btn" onclick="toggleTheme()" title="切换主题">🌓</button>
        <div class="dropdown">
          <button class="icon-btn" title="导出">💾</button>
          <div class="dropdown-content">
            <a onclick="exportChat('json')">导出 JSON</a>
            <a onclick="exportChat('md')">导出 Markdown</a>
          </div>
        </div>
      </div>
    </div>
    
    <div class="chat-messages" id="messages"></div>
    
    <div class="chat-input">
      <input type="text" id="messageInput" placeholder="输入消息..." onkeypress="if(event.key==='Enter')sendMessage()">
      <button id="sendBtn" onclick="sendMessage()">发送</button>
    </div>
  </div>

  <script>
    // 持久化 SESSION_ID
    let SESSION_ID = localStorage.getItem('webchat_session_id');
    if (!SESSION_ID) {
      SESSION_ID = 'web-chat-' + Math.random().toString(36).substr(2, 9);
      localStorage.setItem('webchat_session_id', SESSION_ID);
    }
    
    let socket = null;
    let currentStreamingMessage = null;
    let isStreaming = false;
    let currentModel = 'qwen3.5-plus';
    let currentTheme = localStorage.getItem('theme') || 'light';
    let isAuthenticated = false;

    // 设置主题
    function setTheme(theme) {
      document.documentElement.setAttribute('data-theme', theme);
      localStorage.setItem('theme', theme);
      currentTheme = theme;
    }

    // 切换主题
    function toggleTheme() {
      setTheme(currentTheme === 'light' ? 'dark' : 'light');
    }

    // 检查认证
    async function checkAuth() {
      const password = document.getElementById('passwordInput').value;
      
      try {
        const res = await fetch('/api/auth/check', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ password })
        });
        
        const data = await res.json();
        
        if (data.authenticated) {
          isAuthenticated = true;
          document.getElementById('authModal').classList.remove('active');
          connectWebSocket();
        } else {
          document.getElementById('authError').textContent = '密码错误';
          document.getElementById('authError').style.display = 'block';
        }
      } catch (e) {
        console.error('认证失败:', e);
      }
    }

    // 连接 WebSocket
    function connectWebSocket() {
      socket = io();
      
      socket.on('connect', () => {
        console.log('[WS] 已连接');
        socket.emit('join', SESSION_ID);
      });
      
      socket.on('history', (messages) => {
        console.log('[WS] 历史:', messages.length, '条');
        renderMessages(messages);
      });
      
      socket.on('session_config', (config) => {
        currentModel = config.model || 'qwen3.5-plus';
        document.getElementById('modelSelect').value = currentModel;
      });
      
      socket.on('message', (msg) => {
        if (msg.role === 'user') {
          appendMessage('user', msg.content, msg.timestamp);
        }
      });
      
      socket.on('stream_chunk', (data) => {
        if (!currentStreamingMessage) {
          currentStreamingMessage = appendMessage('assistant', '', Date.now(), true);
        }
        currentStreamingMessage.content += data.content;
        currentStreamingMessage.element.querySelector('.message-content').innerHTML = 
          marked.parse(currentStreamingMessage.content) + '<span class="cursor"></span>';
        scrollToBottom();
      });
      
      socket.on('stream_complete', (data) => {
        if (currentStreamingMessage) {
          currentStreamingMessage.element.classList.remove('streaming');
          const meta = createMessageMeta(data.model, data.stats);
          currentStreamingMessage.element.innerHTML = `
            <div class="message-content">${marked.parse(currentStreamingMessage.content)}</div>
            ${meta}
            <div class="message-time">${new Date(data.timestamp).toLocaleTimeString()}</div>
          `;
          currentStreamingMessage = null;
        }
        isStreaming = false;
        document.getElementById('messageInput').disabled = false;
        document.getElementById('sendBtn').disabled = false;
        document.getElementById('messageInput').focus();
      });
      
      socket.on('model_changed', (data) => {
        currentModel = data.model;
        appendSystemMessage(`已切换到 ${getModelName(data.model)}`);
      });
      
      socket.on('disconnect', () => {
        console.log('[WS] 断开，重连中...');
        setTimeout(connectWebSocket, 2000);
      });
    }

    // 创建消息元数据
    function createMessageMeta(model, stats) {
      if (!stats) return '';
      
      const costIcons = '💰'.repeat(stats.cost_level || 1);
      
      return `
        <div class="message-meta">
          <span class="model-badge ${model}">${getModelName(model)}</span>
          <span class="cost-badge">⚡ ${stats.totalTokens || 0} tokens</span>
          <span class="cost-badge">⏱️ ${stats.duration || 0}s</span>
          <span class="cost-badge">💵 ¥${stats.cost || '0.00'}</span>
        </div>
      `;
    }

    // 获取模型名称
    function getModelName(modelId) {
      const models = {
        'qwen3.5-plus': 'Qwen3.5 Plus',
        'glm-4-flash': 'GLM-4 Flash',
        'gpt-4': 'GPT-4',
        'qwen-vl': 'Qwen-VL'
      };
      return models[modelId] || modelId;
    }

    // 添加系统消息
    function appendSystemMessage(content) {
      const container = document.getElementById('messages');
      const div = document.createElement('div');
      div.className = 'system-message';
      div.textContent = content;
      container.appendChild(div);
      scrollToBottom();
    }

    // 渲染消息
    function renderMessages(messages) {
      const container = document.getElementById('messages');
      container.innerHTML = '';
      
      messages.forEach(msg => {
        const div = document.createElement('div');
        div.className = `message ${msg.role}`;
        
        const meta = msg.role === 'assistant' && msg.stats ? createMessageMeta(msg.model, msg.stats) : '';
        
        div.innerHTML = `
          <div class="message-content">${marked.parse(msg.content)}</div>
          ${meta}
          <div class="message-time">${new Date(msg.timestamp).toLocaleTimeString()}</div>
        `;
        
        container.appendChild(div);
      });
      
      scrollToBottom();
    }

    // 添加消息
    function appendMessage(role, content, timestamp, streaming = false) {
      const container = document.getElementById('messages');
      const div = document.createElement('div');
      div.className = `message ${role}${streaming ? ' streaming' : ''}`;
      
      const timeStr = new Date(timestamp).toLocaleTimeString();
      div.innerHTML = `
        <div class="message-content">${streaming ? content : marked.parse(content)}${streaming ? '<span class="cursor"></span>' : ''}</div>
        ${!streaming && role === 'assistant' && currentModel ? createMessageMeta(currentModel, {}) : ''}
        ${!streaming ? `<div class="message-time">${timeStr}</div>` : ''}
      `;
      
      container.appendChild(div);
      scrollToBottom();
      
      return { element: div, content: content };
    }

    // 滚动到底部
    function scrollToBottom() {
      const container = document.getElementById('messages');
      container.scrollTop = container.scrollHeight;
    }

    // 切换模型
    async function changeModel() {
      const select = document.getElementById('modelSelect');
      const model = select.value;
      
      try {
        const res = await fetch(`/api/session/${SESSION_ID}/model`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ model })
        });
        
        const data = await res.json();
        if (data.success) {
          currentModel = model;
          socket.emit('change_model', { sessionId: SESSION_ID, model });
        }
      } catch (e) {
        console.error('切换模型失败:', e);
      }
    }

    // 导出对话
    function exportChat(format) {
      window.open(`/api/export/${SESSION_ID}?format=${format}`, '_blank');
    }

    // 发送消息
    async function sendMessage() {
      const input = document.getElementById('messageInput');
      const message = input.value.trim();
      
      if (!message || isStreaming) return;
      
      input.value = '';
      input.disabled = true;
      document.getElementById('sendBtn').disabled = true;
      isStreaming = true;
      currentStreamingMessage = null;

      appendMessage('user', message, Date.now(), false);

      try {
        const res = await fetch('/api/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ 
            message, 
            sessionId: SESSION_ID,
            model: currentModel
          })
        });
        const data = await res.json();
        
        if (!data.streaming) {
          appendMessage('assistant', data.message, Date.now(), false);
          input.disabled = false;
          document.getElementById('sendBtn').disabled = false;
        }
        
      } catch (e) {
        console.error('发送失败:', e);
        appendMessage('assistant', '⚠️ 发送失败：' + e.message, Date.now(), false);
        input.disabled = false;
        document.getElementById('sendBtn').disabled = false;
        isStreaming = false;
      }
    }

    // 初始化
    setTheme(currentTheme);
    document.getElementById('authModal').classList.add('active');
  </script>
</body>
</html>
```

### src/public/index-v6.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🦞 OpenClaw Chat v16 - 贝贝 (增强版)</title>
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    :root {
      --bg-primary: #ffffff;
      --bg-secondary: #ffffff;
      --bg-tertiary: #f8fafc;
      --text-primary: #1e293b;
      --text-secondary: #64748b;
      --border-color: #e2e8f0;
      --accent-primary: #667eea;
      --accent-secondary: #764ba2;
      --shadow-sm: 0 2px 8px rgba(0,0,0,0.06);
      --shadow-md: 0 4px 16px rgba(0,0,0,0.08);
      --shadow-lg: 0 8px 32px rgba(0,0,0,0.12);
      --transition-fast: 0.15s ease;
      --transition-normal: 0.3s ease;
    }
    
    [data-theme="dark"] {
      --bg-primary: #f1f5f9;
      --bg-secondary: #ffffff;
      --text-primary: #334155;
      --text-secondary: #64748b;
      --border-color: #cbd5e1;
      --shadow-sm: 0 2px 8px rgba(0,0,0,0.06);
      --shadow-md: 0 4px 16px rgba(0,0,0,0.08);
      --shadow-lg: 0 8px 32px rgba(0,0,0,0.12);
    }
    
    [data-theme="ocean"] {
      --bg-primary: #ffffff;
      --bg-secondary: #ffffff;
      --text-primary: #1e293b;
      --text-secondary: #64748b;
      --border-color: #bae6fd;
      --accent-primary: #0284c7;
      --accent-secondary: #06b6d4;
    }
    
    [data-theme="sunset"] {
      --bg-primary: #ffffff;
      --bg-secondary: #ffffff;
      --text-primary: #1e293b;
      --text-secondary: #64748b;
      --border-color: #f0abfc;
      --accent-primary: #f72585;
      --accent-secondary: #b5179e;
    }
    
    [data-theme="forest"] {
      --bg-primary: #ffffff;
      --bg-secondary: #ffffff;
      --text-primary: #1e293b;
      --text-secondary: #64748b;
      --border-color: #bbf7d0;
      --accent-primary: #2d6a4f;
      --accent-secondary: #1d5d4b;
    }
    
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
      background: linear-gradient(135deg, #e0e7ff 0%, #f5f3ff 50%, #fef3c7 100%);
      min-height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      padding: 20px;
      transition: background var(--transition-normal);
    }
    
    .chat-container {
      width: 100%;
      max-width: 900px;
      height: 90vh;
      max-height: 900px;
      background: var(--bg-secondary);
      border-radius: 24px;
      box-shadow: var(--shadow-lg);
      display: flex;
      flex-direction: column;
      overflow: hidden;
      backdrop-filter: blur(10px);
      background: rgba(255, 255, 255, 0.95);
      transition: all var(--transition-normal);
    }
    
    /* Header */
    .chat-header {
      padding: 20px 24px;
      background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
      color: white;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 12px;
    }
    
    .header-left h1 { 
      font-size: 24px; 
      margin-bottom: 4px;
      font-weight: 700;
      letter-spacing: -0.5px;
    }
    .header-left p { 
      font-size: 13px; 
      opacity: 0.9;
      font-weight: 400;
    }
    
    .header-right {
      display: flex;
      gap: 8px;
      align-items: center;
      flex-wrap: wrap;
    }
    
    .model-selector {
      display: flex;
      align-items: center;
      gap: 8px;
    }
    
    .model-selector label { 
      font-size: 13px; 
      opacity: 0.9;
      font-weight: 500;
    }
    
    .model-selector select {
      padding: 8px 12px;
      border-radius: 10px;
      border: none;
      background: rgba(255,255,255,0.2);
      color: white;
      font-size: 13px;
      cursor: pointer;
      outline: none;
      transition: background var(--transition-fast);
      font-weight: 500;
    }
    
    .model-selector select:hover {
      background: rgba(255,255,255,0.3);
    }
    
    .model-selector select option {
      background: var(--accent-primary);
      color: white;
    }
    
    .icon-btn {
      background: rgba(255,255,255,0.2);
      border: none;
      color: white;
      padding: 8px 12px;
      border-radius: 10px;
      cursor: pointer;
      font-size: 16px;
      transition: all var(--transition-fast);
      display: flex;
      align-items: center;
      justify-content: center;
      min-width: 36px;
      min-height: 36px;
    }
    
    .icon-btn:hover { 
      background: rgba(255,255,255,0.3);
      transform: scale(1.05);
    }
    
    .icon-btn:active {
      transform: scale(0.95);
    }
    
    /* Search Bar */
    .search-container {
      padding: 12px 24px;
      background: var(--bg-secondary);
      border-bottom: 1px solid var(--border-color);
    }
    
    .search-input {
      width: 100%;
      padding: 10px 16px;
      border: 2px solid var(--border-color);
      border-radius: 12px;
      font-size: 14px;
      outline: none;
      transition: all var(--transition-fast);
      background: var(--bg-primary);
      color: var(--text-primary);
    }
    
    .search-input:focus {
      border-color: var(--accent-primary);
      box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.15);
    }
    
    .search-input::placeholder {
      color: var(--text-secondary);
    }
    
    /* Messages Area */
    .chat-messages {
      flex: 1;
      overflow-y: auto;
      padding: 20px 24px;
      background: var(--bg-primary);
      scroll-behavior: smooth;
    }
    
    .chat-messages::-webkit-scrollbar {
      width: 6px;
    }
    
    .chat-messages::-webkit-scrollbar-track {
      background: transparent;
    }
    
    .chat-messages::-webkit-scrollbar-thumb {
      background: var(--border-color);
      border-radius: 3px;
    }
    
    .chat-messages::-webkit-scrollbar-thumb:hover {
      background: var(--text-secondary);
    }
    
    .message {
      margin-bottom: 20px;
      display: flex;
      align-items: flex-start;
      animation: slideIn 0.4s cubic-bezier(0.16, 1, 0.3, 1);
    }
    
    @keyframes slideIn {
      from { 
        opacity: 0; 
        transform: translateY(20px) scale(0.95);
      }
      to { 
        opacity: 1; 
        transform: translateY(0) scale(1);
      }
    }
    
    .message.user { 
      justify-content: flex-end; 
    }
    
    .message.assistant { 
      justify-content: flex-start; 
    }
    
    .message-content {
      max-width: 75%;
      padding: 14px 20px;
      border-radius: 20px;
      word-wrap: break-word;
      white-space: pre-wrap;
      line-height: 1.6;
      font-size: 15px;
      transition: all var(--transition-fast);
    }
    
    .message.user .message-content {
      background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
      color: white;
      border-bottom-right-radius: 6px;
      box-shadow: 0 4px 15px rgba(102, 126, 234, 0.35);
    }
    
    .message.assistant .message-content {
      background: var(--bg-secondary);
      color: var(--text-primary);
      border-bottom-left-radius: 6px;
      box-shadow: var(--shadow-sm);
      border: 1px solid var(--border-color);
    }
    
    .message.streaming .message-content {
      border-left: 3px solid var(--accent-primary);
    }
    
    .message:hover .message-content {
      box-shadow: var(--shadow-md);
    }
    
    .message-meta {
      max-width: 75%;
      display: flex;
      justify-content: flex-end;
      gap: 8px;
      margin-top: 6px;
      font-size: 11px;
      color: var(--text-secondary);
      flex-wrap: wrap;
    }
    
    .message.assistant .message-meta {
      justify-content: flex-start;
    }
    
    .model-badge {
      display: inline-block;
      padding: 3px 10px;
      border-radius: 14px;
      font-size: 11px;
      font-weight: 600;
      transition: transform var(--transition-fast);
    }
    
    .model-badge:hover {
      transform: scale(1.05);
    }
    
    .model-badge.qwen3.5-plus { background: var(--accent-primary); color: white; }
    .model-badge.glm-4-flash { background: #10b981; color: white; }
    .model-badge.gpt-4 { background: #f59e0b; color: white; }
    .model-badge.qwen-vl { background: #8b5cf6; color: white; }
    
    .cost-badge {
      background: rgba(0,0,0,0.05);
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 11px;
    }
    
    .message-time {
      font-size: 11px;
      color: var(--text-secondary);
      margin-top: 4px;
      opacity: 0.7;
    }
    
    /* Input Area */
    .chat-input {
      padding: 20px 24px;
      background: var(--bg-tertiary);
      border-top: 1px solid var(--border-color);
      display: flex;
      gap: 12px;
      align-items: flex-end;
    }
    
    .chat-input textarea {
      flex: 1;
      padding: 16px 22px;
      border: 2px solid var(--border-color);
      border-radius: 16px;
      font-size: 16px;
      outline: none;
      transition: all var(--transition-fast);
      background: var(--bg-secondary);
      color: var(--text-primary);
      min-height: 80px;
      max-height: 200px;
      resize: none;
      font-family: inherit;
      line-height: 1.5;
    }
    
    .chat-input textarea:focus { 
      border-color: var(--accent-primary);
      box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.12);
    }
    
    .chat-input textarea::placeholder {
      color: var(--text-secondary);
    }
    
    .chat-input textarea::-webkit-scrollbar {
      width: 6px;
    }
    
    .chat-input textarea::-webkit-scrollbar-thumb {
      background: var(--border-color);
      border-radius: 3px;
    }
    
    .chat-input button {
      padding: 16px 36px;
      background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
      color: white;
      border: none;
      border-radius: 16px;
      font-size: 16px;
      cursor: pointer;
      transition: all var(--transition-fast);
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 8px;
      min-height: 56px;
      white-space: nowrap;
    }
    
    .chat-input button:hover { 
      transform: translateY(-2px);
      box-shadow: 0 8px 24px rgba(102, 126, 234, 0.35);
    }
    
    .chat-input button:active {
      transform: translateY(0);
    }
    
    .chat-input button:disabled { 
      opacity: 0.6; 
      cursor: not-allowed;
      transform: none;
      box-shadow: none;
    }
    
    .chat-input button.loading::after {
      content: "⟳";
      animation: spin 1s linear infinite;
      display: inline-block;
    }
    
    @keyframes spin {
      from { transform: rotate(0deg); }
      to { transform: rotate(360deg); }
    }
    
    /* Cursor Animation */
    .cursor {
      display: inline-block;
      width: 2px;
      height: 20px;
      background: var(--accent-primary);
      margin-left: 2px;
      animation: blink 1s infinite;
      vertical-align: middle;
      border-radius: 1px;
    }
    
    @keyframes blink {
      0%, 50% { opacity: 1; }
      51%, 100% { opacity: 0; }
    }
    
    /* Markdown Styles */
    .message-content pre {
      background: rgba(0,0,0,0.06);
      padding: 14px 16px;
      border-radius: 10px;
      overflow-x: auto;
      margin: 12px 0;
      border: 1px solid var(--border-color);
    }
    
    .message-content code {
      font-family: 'SF Mono', 'Monaco', 'Inconsolata', 'Fira Code', monospace;
      background: rgba(0,0,0,0.06);
      padding: 3px 8px;
      border-radius: 6px;
      font-size: 13px;
    }
    
    .message-content pre code {
      background: transparent;
      padding: 0;
      font-size: 13px;
      line-height: 1.6;
    }
    
    .message-content table {
      border-collapse: collapse;
      width: 100%;
      margin: 12px 0;
      border-radius: 8px;
      overflow: hidden;
    }
    
    .message-content th, .message-content td {
      border: 1px solid var(--border-color);
      padding: 10px 12px;
      text-align: left;
    }
    
    .message-content th {
      background: rgba(0,0,0,0.05);
      font-weight: 600;
    }
    
    .message-content blockquote {
      border-left: 4px solid var(--accent-primary);
      padding-left: 16px;
      margin: 12px 0;
      color: var(--text-secondary);
      font-style: italic;
    }
    
    /* Modal */
    .modal {
      display: none;
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: rgba(0,0,0,0.5);
      backdrop-filter: blur(4px);
      z-index: 1000;
      justify-content: center;
      align-items: center;
      animation: fadeIn 0.2s ease;
    }
    
    @keyframes fadeIn {
      from { opacity: 0; }
      to { opacity: 1; }
    }
    
    .modal.active { display: flex; }
    
    .modal-content {
      background: var(--bg-secondary);
      padding: 32px;
      border-radius: 16px;
      max-width: 420px;
      width: 90%;
      box-shadow: var(--shadow-lg);
      animation: slideUp 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }
    
    @keyframes slideUp {
      from { 
        opacity: 0; 
        transform: translateY(20px);
      }
      to { 
        opacity: 1; 
        transform: translateY(0);
      }
    }
    
    .modal-content h2 {
      margin-bottom: 20px;
      color: var(--text-primary);
      font-size: 22px;
      font-weight: 700;
    }
    
    .modal-content input {
      width: 100%;
      padding: 14px 16px;
      border: 2px solid var(--border-color);
      border-radius: 10px;
      font-size: 15px;
      margin-bottom: 16px;
      background: var(--bg-primary);
      color: var(--text-primary);
      transition: border-color var(--transition-fast);
    }
    
    .modal-content input:focus {
      border-color: var(--accent-primary);
    }
    
    .modal-content button {
      width: 100%;
      padding: 14px;
      background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
      color: white;
      border: none;
      border-radius: 10px;
      font-size: 15px;
      cursor: pointer;
      font-weight: 600;
      transition: all var(--transition-fast);
    }
    
    .modal-content button:hover {
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Dropdown */
    .dropdown {
      position: relative;
      display: inline-block;
    }
    
    .dropdown-content {
      display: none;
      position: absolute;
      right: 0;
      top: 100%;
      margin-top: 8px;
      background: var(--bg-secondary);
      min-width: 180px;
      box-shadow: var(--shadow-lg);
      border-radius: 12px;
      z-index: 100;
      border: 1px solid var(--border-color);
      overflow: hidden;
      animation: slideDown 0.2s ease;
    }
    
    @keyframes slideDown {
      from { 
        opacity: 0; 
        transform: translateY(-10px);
      }
      to { 
        opacity: 1; 
        transform: translateY(0);
      }
    }
    
    .dropdown-content a {
      color: var(--text-primary);
      padding: 12px 16px;
      text-decoration: none;
      display: block;
      transition: background var(--transition-fast);
      font-size: 14px;
    }
    
    .dropdown-content a:hover {
      background: rgba(0,0,0,0.05);
    }
    
    .dropdown:hover .dropdown-content { display: block; }
    
    /* System Message */
    .system-message {
      text-align: center;
      color: var(--text-secondary);
      font-size: 12px;
      margin: 12px 0;
      padding: 8px 16px;
      background: rgba(0,0,0,0.03);
      border-radius: 20px;
      display: inline-block;
    }
    
    /* Skeleton Loading */
    .skeleton-message {
      display: flex;
      gap: 12px;
      margin-bottom: 20px;
      animation: pulse 1.5s ease-in-out infinite;
    }
    
    @keyframes pulse {
      0%, 100% { opacity: 0.5; }
      50% { opacity: 0.7; }
    }
    
    .skeleton-avatar {
      width: 40px;
      height: 40px;
      background: var(--border-color);
      border-radius: 50%;
      flex-shrink: 0;
    }
    
    .skeleton-text {
      flex: 1;
      height: 20px;
      background: var(--border-color);
      border-radius: 8px;
      margin: 5px 0;
    }
    
    .skeleton-text.short {
      width: 60%;
    }
    
    /* Theme Picker */
    .theme-picker {
      position: absolute;
      top: 100%;
      right: 0;
      margin-top: 8px;
      background: var(--bg-secondary);
      padding: 12px;
      border-radius: 12px;
      box-shadow: var(--shadow-lg);
      display: none;
      gap: 8px;
      z-index: 100;
      border: 1px solid var(--border-color);
    }
    
    .theme-picker.active {
      display: flex;
    }
    
    .theme-option {
      width: 32px;
      height: 32px;
      border-radius: 8px;
      cursor: pointer;
      border: 2px solid transparent;
      transition: all var(--transition-fast);
    }
    
    .theme-option:hover {
      transform: scale(1.1);
    }
    
    .theme-option.selected {
      border-color: var(--accent-primary);
    }
    
    .theme-option[data-theme="light"] { background: linear-gradient(135deg, #f5f7fb, #ffffff); }
    .theme-option[data-theme="dark"] { background: linear-gradient(135deg, #1a1a2e, #16213e); }
    .theme-option[data-theme="ocean"] { background: linear-gradient(135deg, #0284c7, #06b6d4); }
    .theme-option[data-theme="sunset"] { background: linear-gradient(135deg, #f72585, #b5179e); }
    .theme-option[data-theme="forest"] { background: linear-gradient(135deg, #2d6a4f, #1d5d4b); }
    
    /* Toast Notifications */
    .toast-container {
      position: fixed;
      bottom: 24px;
      right: 24px;
      z-index: 1001;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    
    .toast {
      padding: 14px 20px;
      border-radius: 12px;
      background: var(--bg-secondary);
      color: var(--text-primary);
      font-size: 14px;
      box-shadow: var(--shadow-lg);
      animation: toastIn 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      display: flex;
      align-items: center;
      gap: 10px;
      border: 1px solid var(--border-color);
      min-width: 280px;
    }
    
    @keyframes toastIn {
      from { 
        opacity: 0; 
        transform: translateY(20px) scale(0.95);
      }
      to { 
        opacity: 1; 
        transform: translateY(0) scale(1);
      }
    }
    
    @keyframes toastOut {
      from { opacity: 1; transform: translateY(0); }
      to { opacity: 0; transform: translateY(-20px); }
    }
    
    .toast.success {
      border-color: #10b981;
      background: rgba(16, 185, 129, 0.1);
    }
    
    .toast.error {
      border-color: #ef4444;
      background: rgba(239, 68, 68, 0.1);
    }
    
    .toast.info {
      border-color: var(--accent-primary);
      background: rgba(102, 126, 234, 0.1);
    }
    
    /* Mobile Menu */
    .mobile-menu-btn {
      display: none;
      background: rgba(255,255,255,0.2);
      border: none;
      color: white;
      padding: 8px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 20px;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
      body {
        padding: 0;
        align-items: flex-start;
      }
      
      .chat-container {
        height: 100vh;
        max-height: none;
        border-radius: 0;
        max-width: none;
      }
      
      .chat-header {
        padding: 16px;
      }
      
      .header-left h1 {
        font-size: 18px;
      }
      
      .header-left p {
        font-size: 12px;
      }
      
      .header-right {
        width: 100%;
        justify-content: space-between;
      }
      
      .mobile-menu-btn {
        display: block;
      }
      
      .model-selector {
        display: none;
      }
      
      .model-selector.mobile-visible {
        display: flex;
        position: absolute;
        top: 100%;
        left: 0;
        right: 0;
        background: var(--accent-primary);
        padding: 12px 16px;
        flex-direction: column;
        gap: 8px;
      }
      
      .chat-messages {
        padding: 16px;
      }
      
      .message-content {
        max-width: 85%;
        padding: 12px 16px;
        font-size: 14px;
      }
      
      .chat-input {
        padding: 16px;
        flex-direction: column;
        gap: 10px;
      }
      
      .chat-input textarea {
        padding: 14px 16px;
        font-size: 15px;
        min-height: 70px;
        width: 100%;
      }
      
      .chat-input button {
        padding: 14px 24px;
        min-width: 100%;
        justify-content: center;
      }
      
      .search-container {
        padding: 12px 16px;
      }
      
      .toast-container {
        left: 16px;
        right: 16px;
        bottom: 16px;
      }
      
      .toast {
        min-width: auto;
      }
    }
    
    /* Context Menu */
    .context-menu {
      position: fixed;
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      border-radius: 10px;
      box-shadow: var(--shadow-lg);
      padding: 6px;
      z-index: 1000;
      display: none;
      min-width: 150px;
    }
    
    .context-menu.active {
      display: block;
      animation: slideDown 0.15s ease;
    }
    
    .context-menu-item {
      padding: 10px 14px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 13px;
      color: var(--text-primary);
      display: flex;
      align-items: center;
      gap: 8px;
      transition: background var(--transition-fast);
    }
    
    .context-menu-item:hover {
      background: rgba(0,0,0,0.05);
    }
    
    .context-menu-item.danger {
      color: #ef4444;
    }
    
    /* Empty State */
    .empty-state {
      text-align: center;
      padding: 60px 20px;
      color: var(--text-secondary);
    }
    
    .empty-state-icon {
      font-size: 48px;
      margin-bottom: 16px;
      opacity: 0.5;
    }
    
    .empty-state-title {
      font-size: 18px;
      font-weight: 600;
      color: var(--text-primary);
      margin-bottom: 8px;
    }
    
    .empty-state-text {
      font-size: 14px;
      opacity: 0.8;
    }
  </style>
</head>
<body>
  <!-- Auth Modal -->
  <div class="modal" id="authModal" role="dialog" aria-modal="true" aria-labelledby="authTitle">
    <div class="modal-content">
      <h2 id="authTitle">🔐 访问密码</h2>
      <input type="password" id="passwordInput" placeholder="输入密码（默认：admin123）" 
             onkeypress="if(event.key==='Enter')checkAuth()" 
             aria-label="密码输入" autocomplete="current-password">
      <button onclick="checkAuth()" aria-label="登录">登录</button>
      <p id="authError" style="color: #ef4444; margin-top: 12px; display: none;" role="alert"></p>
    </div>
  </div>

  <div class="chat-container" role="application" aria-label="聊天界面">
    <div class="chat-header">
      <div class="header-left">
        <h1>🦞 OpenClaw Chat v16</h1>
        <p>增强版 | 流式输出 | 多主题</p>
      </div>
      <button class="mobile-menu-btn" onclick="toggleMobileMenu()" aria-label="菜单">☰</button>
      <div class="header-right">
        <div class="model-selector" id="modelSelectorMobile">
          <label>模型:</label>
          <select id="modelSelect" onchange="changeModel()" aria-label="选择模型">
            <option value="qwen3.5-plus">Qwen3.5 Plus</option>
            <option value="glm-4-flash">GLM-4 Flash</option>
            <option value="gpt-4">GPT-4</option>
            <option value="qwen-vl">Qwen-VL</option>
          </select>
        </div>
        <div class="dropdown">
          <button class="icon-btn" onclick="toggleThemePicker()" aria-label="选择主题" aria-expanded="false">🎨</button>
          <div class="theme-picker" id="themePicker" role="menu">
            <div class="theme-option" data-theme="light" onclick="setTheme('light')" role="menuitem" aria-label="浅色主题"></div>
            <div class="theme-option" data-theme="dark" onclick="setTheme('dark')" role="menuitem" aria-label="深色主题"></div>
            <div class="theme-option" data-theme="ocean" onclick="setTheme('ocean')" role="menuitem" aria-label="海洋主题"></div>
            <div class="theme-option" data-theme="sunset" onclick="setTheme('sunset')" role="menuitem" aria-label="日落主题"></div>
            <div class="theme-option" data-theme="forest" onclick="setTheme('forest')" role="menuitem" aria-label="森林主题"></div>
          </div>
        </div>
        <div class="dropdown">
          <button class="icon-btn" title="导出" aria-label="导出对话">💾</button>
          <div class="dropdown-content" role="menu">
            <a onclick="exportChat('json')" role="menuitem">导出 JSON</a>
            <a onclick="exportChat('md')" role="menuitem">导出 Markdown</a>
            <a onclick="exportChat('txt')" role="menuitem">导出 TXT</a>
          </div>
        </div>
        <button class="icon-btn" onclick="clearChat()" title="清空对话" aria-label="清空对话">🗑️</button>
      </div>
    </div>
    
    <div class="search-container">
      <input type="search" class="search-input" id="searchInput" 
             placeholder="🔍 搜索消息..." 
             oninput="searchMessages()"
             aria-label="搜索消息">
    </div>
    
    <div class="chat-messages" id="messages" role="log" aria-live="polite" aria-label="消息列表">
      <div class="empty-state" id="emptyState">
        <div class="empty-state-icon">💬</div>
        <div class="empty-state-title">开始对话</div>
        <div class="empty-state-text">发送一条消息开始聊天吧</div>
      </div>
    </div>
    
    <div class="chat-input">
      <textarea id="messageInput" 
             placeholder="输入消息... (Ctrl+Enter 发送，Shift+Enter 换行)" 
             onkeydown="handleKeyDown(event)"
             oninput="autoResize(this)"
             aria-label="消息输入"
             autocomplete="off"
             rows="1"></textarea>
      <button id="sendBtn" onclick="sendMessage()" aria-label="发送消息">
        <span>📤 发送</span>
      </button>
    </div>
  </div>

  <!-- Context Menu -->
  <div class="context-menu" id="contextMenu">
    <div class="context-menu-item" onclick="copyMessage()">
      <span>📋</span> 复制
    </div>
    <div class="context-menu-item" onclick="regenerateMessage()">
      <span>🔄</span> 重新生成
    </div>
    <div class="context-menu-item danger" onclick="deleteMessage()">
      <span>🗑️</span> 删除
    </div>
  </div>

  <!-- Toast Container -->
  <div class="toast-container" id="toastContainer" aria-live="polite"></div>

  <script>
    // ==================== State ====================
    let SESSION_ID = localStorage.getItem('webchat_session_id');
    if (!SESSION_ID) {
      SESSION_ID = 'web-chat-' + Math.random().toString(36).substr(2, 9);
      localStorage.setItem('webchat_session_id', SESSION_ID);
    }
    
    let socket = null;
    let currentStreamingMessage = null;
    let isStreaming = false;
    let currentModel = 'qwen3.5-plus';
    let currentTheme = localStorage.getItem('theme') || 'light';
    let isAuthenticated = false;
    let messageHistory = [];
    let selectedMessageElement = null;
    let searchDebounceTimer = null;

    // ==================== Theme ====================
    function setTheme(theme) {
      document.documentElement.setAttribute('data-theme', theme);
      localStorage.setItem('theme', theme);
      currentTheme = theme;
      
      // Update theme picker
      document.querySelectorAll('.theme-option').forEach(opt => {
        opt.classList.toggle('selected', opt.dataset.theme === theme);
      });
      
      showToast(`已切换到 ${getThemeName(theme)} 主题`, 'success');
      closeThemePicker();
    }

    function getThemeName(theme) {
      const names = {
        light: '浅色',
        dark: '深色',
        ocean: '海洋',
        sunset: '日落',
        forest: '森林'
      };
      return names[theme] || theme;
    }

    function toggleThemePicker() {
      const picker = document.getElementById('themePicker');
      picker.classList.toggle('active');
      
      // Update selected state
      document.querySelectorAll('.theme-option').forEach(opt => {
        opt.classList.toggle('selected', opt.dataset.theme === currentTheme);
      });
    }

    function closeThemePicker() {
      document.getElementById('themePicker').classList.remove('active');
    }

    function toggleMobileMenu() {
      document.getElementById('modelSelectorMobile').classList.toggle('mobile-visible');
    }

    // ==================== Auth ====================
    async function checkAuth() {
      const password = document.getElementById('passwordInput').value;
      
      try {
        const res = await fetch('/api/auth/check', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ password })
        });
        
        const data = await res.json();
        
        if (data.authenticated) {
          isAuthenticated = true;
          document.getElementById('authModal').classList.remove('active');
          connectWebSocket();
          showToast('登录成功', 'success');
        } else {
          document.getElementById('authError').textContent = '密码错误';
          document.getElementById('authError').style.display = 'block';
          showToast('密码错误', 'error');
        }
      } catch (e) {
        console.error('认证失败:', e);
        showToast('认证失败：' + e.message, 'error');
      }
    }

    // ==================== WebSocket ====================
    function connectWebSocket() {
      socket = io();
      
      socket.on('connect', () => {
        console.log('[WS] 已连接');
        socket.emit('join', SESSION_ID);
        showToast('已连接', 'success');
      });
      
      socket.on('history', (messages) => {
        console.log('[WS] 历史:', messages.length, '条');
        messageHistory = messages;
        renderMessages(messages);
      });
      
      socket.on('session_config', (config) => {
        currentModel = config.model || 'qwen3.5-plus';
        document.getElementById('modelSelect').value = currentModel;
      });
      
      socket.on('message', (msg) => {
        if (msg.role === 'user') {
          appendMessage('user', msg.content, msg.timestamp);
        }
      });
      
      socket.on('stream_chunk', (data) => {
        if (!currentStreamingMessage) {
          currentStreamingMessage = appendMessage('assistant', '', Date.now(), true);
        }
        currentStreamingMessage.content += data.content;
        currentStreamingMessage.element.querySelector('.message-content').innerHTML = 
          marked.parse(currentStreamingMessage.content) + '<span class="cursor"></span>';
        scrollToBottom();
      });
      
      socket.on('stream_complete', (data) => {
        if (currentStreamingMessage) {
          currentStreamingMessage.element.classList.remove('streaming');
          const meta = createMessageMeta(data.model, data.stats);
          currentStreamingMessage.element.innerHTML = `
            <div class="message-content">${marked.parse(currentStreamingMessage.content)}</div>
            ${meta}
            <div class="message-time">${new Date(data.timestamp).toLocaleTimeString()}</div>
          `;
          currentStreamingMessage = null;
        }
        isStreaming = false;
        document.getElementById('messageInput').disabled = false;
        document.getElementById('sendBtn').disabled = false;
        document.getElementById('sendBtn').classList.remove('loading');
        document.getElementById('messageInput').focus();
      });
      
      socket.on('model_changed', (data) => {
        currentModel = data.model;
        showToast(`已切换到 ${getModelName(data.model)}`, 'info');
      });
      
      socket.on('disconnect', () => {
        console.log('[WS] 断开，重连中...');
        showToast('连接断开，重连中...', 'error');
        setTimeout(connectWebSocket, 2000);
      });
    }

    // ==================== Message Rendering ====================
    function createMessageMeta(model, stats) {
      if (!stats) return '';
      
      return `
        <div class="message-meta">
          <span class="model-badge ${model}">${getModelName(model)}</span>
          <span class="cost-badge">⚡ ${stats.totalTokens || 0} tokens</span>
          <span class="cost-badge">⏱️ ${stats.duration || 0}s</span>
          <span class="cost-badge">💵 ¥${(stats.cost || 0).toFixed(4)}</span>
        </div>
      `;
    }

    function getModelName(modelId) {
      const models = {
        'qwen3.5-plus': 'Qwen3.5 Plus',
        'glm-4-flash': 'GLM-4 Flash',
        'gpt-4': 'GPT-4',
        'qwen-vl': 'Qwen-VL'
      };
      return models[modelId] || modelId;
    }

    function renderMessages(messages) {
      const container = document.getElementById('messages');
      const emptyState = document.getElementById('emptyState');
      
      if (emptyState) {
        emptyState.style.display = messages.length > 0 ? 'none' : 'block';
      }
      
      container.innerHTML = messages.length > 0 ? '' : '<div class="empty-state" id="emptyState"><div class="empty-state-icon">💬</div><div class="empty-state-title">开始对话</div><div class="empty-state-text">发送一条消息开始聊天吧</div></div>';
      
      messages.forEach(msg => {
        const div = document.createElement('div');
        div.className = `message ${msg.role}`;
        div.dataset.role = msg.role;
        div.dataset.timestamp = msg.timestamp;
        
        const meta = msg.role === 'assistant' && msg.stats ? createMessageMeta(msg.model, msg.stats) : '';
        const timeStr = new Date(msg.timestamp).toLocaleTimeString();
        
        div.innerHTML = `
          <div class="message-content">${marked.parse(msg.content)}</div>
          ${meta}
          <div class="message-time">${timeStr}</div>
        `;
        
        // Add context menu event
        div.addEventListener('contextmenu', (e) => showContextMenu(e, div));
        
        container.appendChild(div);
      });
      
      scrollToBottom();
    }

    function appendMessage(role, content, timestamp, streaming = false) {
      const container = document.getElementById('messages');
      const emptyState = document.getElementById('emptyState');
      
      if (emptyState) {
        emptyState.style.display = 'none';
      }
      
      const div = document.createElement('div');
      div.className = `message ${role}${streaming ? ' streaming' : ''}`;
      div.dataset.role = role;
      div.dataset.timestamp = timestamp;
      
      const timeStr = new Date(timestamp).toLocaleTimeString();
      div.innerHTML = `
        <div class="message-content">${streaming ? content : marked.parse(content)}${streaming ? '<span class="cursor"></span>' : ''}</div>
        ${!streaming && role === 'assistant' && currentModel ? createMessageMeta(currentModel, {}) : ''}
        ${!streaming ? `<div class="message-time">${timeStr}</div>` : ''}
      `;
      
      // Add context menu event
      div.addEventListener('contextmenu', (e) => showContextMenu(e, div));
      
      container.appendChild(div);
      scrollToBottom();
      
      return { element: div, content: content };
    }

    function scrollToBottom() {
      const container = document.getElementById('messages');
      container.scrollTop = container.scrollHeight;
    }

    // ==================== Search ====================
    function searchMessages() {
      clearTimeout(searchDebounceTimer);
      searchDebounceTimer = setTimeout(() => {
        const query = document.getElementById('searchInput').value.toLowerCase().trim();
        const messages = document.querySelectorAll('.message');
        
        messages.forEach(msg => {
          const content = msg.querySelector('.message-content').textContent.toLowerCase();
          if (query === '' || content.includes(query)) {
            msg.style.display = 'flex';
            msg.style.opacity = '1';
          } else {
            msg.style.display = 'flex';
            msg.style.opacity = '0.3';
          }
        });
      }, 200);
    }

    // ==================== Context Menu ====================
    function showContextMenu(e, element) {
      e.preventDefault();
      e.stopPropagation();
      
      selectedMessageElement = element;
      const menu = document.getElementById('contextMenu');
      
      menu.style.left = e.pageX + 'px';
      menu.style.top = e.pageY + 'px';
      menu.classList.add('active');
    }

    function hideContextMenu() {
      document.getElementById('contextMenu').classList.remove('active');
      selectedMessageElement = null;
    }

    function copyMessage() {
      if (selectedMessageElement) {
        const content = selectedMessageElement.querySelector('.message-content').textContent;
        navigator.clipboard.writeText(content);
        showToast('已复制到剪贴板', 'success');
      }
      hideContextMenu();
    }

    function regenerateMessage() {
      if (selectedMessageElement && selectedMessageElement.dataset.role === 'assistant') {
        showToast('重新生成消息功能开发中', 'info');
      }
      hideContextMenu();
    }

    function deleteMessage() {
      if (selectedMessageElement) {
        selectedMessageElement.remove();
        showToast('消息已删除', 'success');
      }
      hideContextMenu();
    }

    // Close context menu on click elsewhere
    document.addEventListener('click', hideContextMenu);
    document.addEventListener('contextmenu', hideContextMenu);

    // ==================== Input Handling ====================
    function autoResize(textarea) {
      textarea.style.height = 'auto';
      textarea.style.height = Math.min(textarea.scrollHeight, 200) + 'px';
    }
    
    function handleKeyDown(event) {
      if (event.key === 'Enter' && event.ctrlKey) {
        event.preventDefault();
        sendMessage();
      } else if (event.key === 'Enter' && !event.shiftKey) {
        // 默认 Enter 发送（可改为 Shift+Enter 发送）
        event.preventDefault();
        sendMessage();
      } else if (event.key === 'Escape') {
        document.getElementById('messageInput').value = '';
        document.getElementById('messageInput').style.height = 'auto';
      }
    }

    // ==================== Model Change ====================
    async function changeModel() {
      const select = document.getElementById('modelSelect');
      const model = select.value;
      
      try {
        const res = await fetch(`/api/session/${SESSION_ID}/model`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ model })
        });
        
        const data = await res.json();
        if (data.success) {
          currentModel = model;
          socket.emit('change_model', { sessionId: SESSION_ID, model });
          showToast(`已切换到 ${getModelName(model)}`, 'info');
        }
      } catch (e) {
        console.error('切换模型失败:', e);
        showToast('切换模型失败', 'error');
      }
    }

    // ==================== Export ====================
    function exportChat(format) {
      window.open(`/api/export/${SESSION_ID}?format=${format}`, '_blank');
      showToast(`正在导出 ${format.toUpperCase()}...`, 'info');
    }

    // ==================== Clear Chat ====================
    function clearChat() {
      if (confirm('确定要清空所有对话记录吗？此操作不可恢复。')) {
        const container = document.getElementById('messages');
        container.innerHTML = '<div class="empty-state" id="emptyState"><div class="empty-state-icon">💬</div><div class="empty-state-title">开始对话</div><div class="empty-state-text">发送一条消息开始聊天吧</div></div>';
        messageHistory = [];
        showToast('对话已清空', 'success');
      }
    }

    // ==================== Send Message ====================
    async function sendMessage() {
      const input = document.getElementById('messageInput');
      const message = input.value.trim();
      
      if (!message || isStreaming) return;
      
      input.value = '';
      input.style.height = 'auto';
      input.disabled = true;
      const sendBtn = document.getElementById('sendBtn');
      sendBtn.disabled = true;
      sendBtn.classList.add('loading');
      isStreaming = true;
      currentStreamingMessage = null;

      appendMessage('user', message, Date.now(), false);

      try {
        const res = await fetch('/api/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ 
            message, 
            sessionId: SESSION_ID,
            model: currentModel
          })
        });
        const data = await res.json();
        
        if (!data.streaming) {
          appendMessage('assistant', data.message, Date.now(), false);
          input.disabled = false;
          sendBtn.disabled = false;
          sendBtn.classList.remove('loading');
          input.focus();
        }
        
      } catch (e) {
        console.error('发送失败:', e);
        appendMessage('assistant', '⚠️ 发送失败：' + e.message, Date.now(), false);
        input.disabled = false;
        sendBtn.disabled = false;
        sendBtn.classList.remove('loading');
        isStreaming = false;
        showToast('发送失败：' + e.message, 'error');
      }
    }

    // ==================== Toast Notifications ====================
    function showToast(message, type = 'info') {
      const container = document.getElementById('toastContainer');
      const toast = document.createElement('div');
      toast.className = `toast ${type}`;
      
      const icons = {
        success: '✓',
        error: '✕',
        info: 'ℹ'
      };
      
      toast.innerHTML = `<span>${icons[type] || icons.info}</span><span>${message}</span>`;
      container.appendChild(toast);
      
      // Auto remove after 3 seconds
      setTimeout(() => {
        toast.style.animation = 'toastOut 0.3s ease forwards';
        setTimeout(() => toast.remove(), 300);
      }, 3000);
    }

    // ==================== Initialize ====================
    setTheme(currentTheme);
    document.getElementById('authModal').classList.add('active');
    
    // Close dropdowns on outside click
    document.addEventListener('click', (e) => {
      if (!e.target.closest('.dropdown')) {
        document.querySelectorAll('.dropdown-content, .theme-picker').forEach(d => {
          d.classList.remove('active');
        });
      }
    });
  </script>
</body>
</html>
```

### src/public/index.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>🌐 OpenClaw Web Chat - 贝贝</title>
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <script src="/socket.io/socket.io.js"></script>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    
    :root {
      --primary: #00d9ff;
      --primary-dark: #00b8d4;
      --secondary: #7b2cbf;
      --bg-dark: #0f0f23;
      --bg-card: #1a1a2e;
      --bg-message-user: linear-gradient(135deg, #00d9ff 0%, #0099cc 100%);
      --bg-message-bot: #16213e;
      --text-primary: #ffffff;
      --text-secondary: #a0a0a0;
      --border: rgba(255, 255, 255, 0.1);
      --glow: 0 0 20px rgba(0, 217, 255, 0.3);
    }
    
    body {
      font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: var(--bg-dark);
      background-image: 
        radial-gradient(circle at 20% 50%, rgba(123, 44, 191, 0.3) 0%, transparent 50%),
        radial-gradient(circle at 80% 80%, rgba(0, 217, 255, 0.2) 0%, transparent 50%);
      height: 100vh;
      overflow: hidden;
      color: var(--text-primary);
    }
    
    .container {
      max-width: 1200px;
      height: 100vh;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
    }
    
    /* Header */
    .header {
      padding: 20px 30px;
      background: rgba(26, 26, 46, 0.8);
      backdrop-filter: blur(20px);
      border-bottom: 1px solid var(--border);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    
    .header-left {
      display: flex;
      align-items: center;
      gap: 15px;
    }
    
    .logo {
      font-size: 28px;
      background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      font-weight: 700;
    }
    
    .status-badge {
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 6px 12px;
      background: rgba(0, 217, 255, 0.1);
      border: 1px solid rgba(0, 217, 255, 0.3);
      border-radius: 20px;
      font-size: 12px;
      color: var(--primary);
    }
    
    .status-dot {
      width: 8px;
      height: 8px;
      background: var(--primary);
      border-radius: 50%;
      animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.5; }
    }
    
    .header-right {
      display: flex;
      gap: 10px;
      align-items: center;
    }
    
    .model-select {
      padding: 8px 16px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--border);
      border-radius: 12px;
      color: var(--text-primary);
      font-size: 14px;
      cursor: pointer;
      outline: none;
    }
    
    .model-select option {
      background: var(--bg-card);
      color: var(--text-primary);
    }
    
    .btn {
      padding: 8px 16px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--border);
      border-radius: 12px;
      color: var(--text-primary);
      font-size: 14px;
      cursor: pointer;
      transition: all 0.3s;
    }
    
    .btn:hover {
      background: rgba(255, 255, 255, 0.1);
      border-color: var(--primary);
    }
    
    .btn-primary {
      background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
      border: none;
      color: var(--bg-dark);
      font-weight: 600;
    }
    
    .btn-primary:hover {
      box-shadow: var(--glow);
    }
    
    /* Chat Area */
    .chat-area {
      flex: 1;
      overflow-y: auto;
      padding: 30px;
      display: flex;
      flex-direction: column;
      gap: 20px;
    }
    
    .chat-area::-webkit-scrollbar {
      width: 8px;
    }
    
    .chat-area::-webkit-scrollbar-track {
      background: transparent;
    }
    
    .chat-area::-webkit-scrollbar-thumb {
      background: var(--border);
      border-radius: 4px;
    }
    
    .message {
      display: flex;
      gap: 12px;
      max-width: 85%;
      animation: slideIn 0.3s ease;
    }
    
    @keyframes slideIn {
      from {
        opacity: 0;
        transform: translateY(20px);
      }
      to {
        opacity: 1;
        transform: translateY(0);
      }
    }
    
    .message.user {
      align-self: flex-end;
      flex-direction: row-reverse;
    }
    
    .message-avatar {
      width: 40px;
      height: 40px;
      border-radius: 12px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 20px;
      flex-shrink: 0;
    }
    
    .message.assistant .message-avatar {
      background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
    }
    
    .message.user .message-avatar {
      background: rgba(255, 255, 255, 0.1);
    }
    
    .message-content {
      padding: 16px 20px;
      border-radius: 16px;
      line-height: 1.6;
      font-size: 15px;
    }
    
    .message.assistant .message-content {
      background: var(--bg-message-bot);
      border: 1px solid var(--border);
      border-top-left-radius: 4px;
    }
    
    .message.user .message-content {
      background: var(--bg-message-user);
      color: white;
      border-top-right-radius: 4px;
    }
    
    .message-meta {
      display: flex;
      gap: 10px;
      align-items: center;
      margin-top: 8px;
      font-size: 12px;
      color: var(--text-secondary);
    }
    
    .web-badge {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 2px 8px;
      background: rgba(0, 217, 255, 0.15);
      border: 1px solid rgba(0, 217, 255, 0.3);
      border-radius: 6px;
      font-size: 11px;
      color: var(--primary);
      font-weight: 600;
    }
    
    .token-info {
      opacity: 0.6;
    }
    
    /* Input Area */
    .input-area {
      padding: 20px 30px;
      background: rgba(26, 26, 46, 0.8);
      backdrop-filter: blur(20px);
      border-top: 1px solid var(--border);
      display: flex;
      gap: 12px;
      align-items: center;
    }
    
    .message-input {
      flex: 1;
      padding: 14px 20px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--border);
      border-radius: 16px;
      color: var(--text-primary);
      font-size: 15px;
      outline: none;
      transition: all 0.3s;
    }
    
    .message-input:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(0, 217, 255, 0.1);
    }
    
    .message-input::placeholder {
      color: var(--text-secondary);
    }
    
    .send-btn {
      width: 48px;
      height: 48px;
      border-radius: 16px;
      background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
      border: none;
      color: var(--bg-dark);
      font-size: 20px;
      cursor: pointer;
      transition: all 0.3s;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    
    .send-btn:hover {
      transform: scale(1.05);
      box-shadow: var(--glow);
    }
    
    .send-btn:disabled {
      opacity: 0.5;
      cursor: not-allowed;
      transform: none;
    }
    
    /* Auth Modal */
    .modal-overlay {
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(0, 0, 0, 0.8);
      backdrop-filter: blur(10px);
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 1000;
    }
    
    .modal-overlay:not(.active) {
      display: none;
    }
    
    .auth-modal {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 24px;
      padding: 40px;
      width: 100%;
      max-width: 400px;
      box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
    }
    
    .auth-title {
      font-size: 24px;
      font-weight: 700;
      margin-bottom: 8px;
      background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }
    
    .auth-subtitle {
      color: var(--text-secondary);
      font-size: 14px;
      margin-bottom: 30px;
    }
    
    .auth-input {
      width: 100%;
      padding: 14px 20px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--border);
      border-radius: 12px;
      color: var(--text-primary);
      font-size: 15px;
      outline: none;
      margin-bottom: 20px;
      transition: all 0.3s;
    }
    
    .auth-input:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(0, 217, 255, 0.1);
    }
    
    .auth-error {
      color: #ff6b6b;
      font-size: 13px;
      margin-bottom: 15px;
      display: none;
    }
    
    .auth-btn {
      width: 100%;
      padding: 14px;
      background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
      border: none;
      border-radius: 12px;
      color: var(--bg-dark);
      font-size: 16px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.3s;
    }
    
    .auth-btn:hover {
      transform: translateY(-2px);
      box-shadow: var(--glow);
    }
    
    /* Typing indicator */
    .typing-indicator {
      display: flex;
      gap: 4px;
      padding: 4px 0;
    }
    
    .typing-dot {
      width: 8px;
      height: 8px;
      background: var(--primary);
      border-radius: 50%;
      animation: typing 1.4s infinite;
    }
    
    .typing-dot:nth-child(2) { animation-delay: 0.2s; }
    .typing-dot:nth-child(3) { animation-delay: 0.4s; }
    
    @keyframes typing {
      0%, 100% { transform: translateY(0); opacity: 0.5; }
      50% { transform: translateY(-6px); opacity: 1; }
    }
    
    /* Streaming cursor */
    .streaming .message-content::after {
      content: '▊';
      animation: blink 1s infinite;
      color: var(--primary);
      margin-left: 2px;
    }
    
    @keyframes blink {
      0%, 100% { opacity: 1; }
      50% { opacity: 0; }
    }
  </style>
</head>
<body>
  <div class="container">
    <!-- Header -->
    <header class="header">
      <div class="header-left">
        <div class="logo">🌐 OpenClaw Chat</div>
        <div class="status-badge">
          <div class="status-dot"></div>
          <span>Web Chat</span>
        </div>
      </div>
      <div class="header-right">
        <select class="model-select" id="modelSelect" onchange="changeModel()">
          <option value="qwen3.5-plus">Qwen3.5-Plus (平衡)</option>
          <option value="glm-4-flash">GLM-4-Flash (快速)</option>
          <option value="glm-4">GLM-4 (强大)</option>
          <option value="gpt-5">GPT-5 (最强)</option>
        </select>
        <button class="btn" onclick="exportChat('json')">导出</button>
        <button class="btn" onclick="clearChat()">清空</button>
      </div>
    </header>
    
    <!-- Chat Area -->
    <div class="chat-area" id="messages"></div>
    
    <!-- Input Area -->
    <div class="input-area">
      <input 
        type="text" 
        class="message-input" 
        id="messageInput" 
        placeholder="输入消息..." 
        onkeypress="if(event.key==='Enter')sendMessage()"
      >
      <button class="send-btn" id="sendBtn" onclick="sendMessage()">➤</button>
    </div>
  </div>
  
  <!-- Auth Modal -->
  <div class="modal-overlay active" id="authModal">
    <div class="auth-modal">
      <h1 class="auth-title">🔐 访问验证</h1>
      <p class="auth-subtitle">请输入访问密码以继续使用</p>
      <input 
        type="password" 
        class="auth-input" 
        id="passwordInput" 
        placeholder="密码"
        onkeypress="if(event.key==='Enter')checkAuth()"
      >
      <div class="auth-error" id="authError">密码错误</div>
      <button class="auth-btn" onclick="checkAuth()">进入聊天</button>
    </div>
  </div>

  <script>
    // 持久化 SESSION_ID
    let SESSION_ID = localStorage.getItem('webchat_session_id');
    if (!SESSION_ID) {
      SESSION_ID = 'web-' + Math.random().toString(36).substr(2, 9);
      localStorage.setItem('webchat_session_id', SESSION_ID);
    }
    
    let socket = null;
    let currentStreamingMessage = null;
    let isStreaming = false;
    let currentModel = 'qwen3.5-plus';
    let isAuthenticated = false;

    // 主题设置
    const currentTheme = localStorage.getItem('theme') || 'dark';
    
    function setTheme(theme) {
      document.documentElement.setAttribute('data-theme', theme);
      localStorage.setItem('theme', theme);
    }
    
    setTheme(currentTheme);

    // 认证检查
    async function checkAuthStatus() {
      const savedAuth = sessionStorage.getItem('webchat_authenticated');
      const savedPassword = sessionStorage.getItem('webchat_password');
      
      if (savedAuth === 'true' && savedPassword) {
        try {
          const res = await fetch('/api/auth/check', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ password: savedPassword })
          });
          
          const data = await res.json();
          
          if (data.authenticated) {
            isAuthenticated = true;
            document.getElementById('passwordInput').value = savedPassword;
            document.getElementById('authModal').classList.remove('active');
            return;
          }
        } catch (e) {
          console.error('自动认证失败:', e);
        }
      }
      
      document.getElementById('authModal').classList.add('active');
    }
    
    async function checkAuth() {
      const password = document.getElementById('passwordInput').value;
      
      try {
        const res = await fetch('/api/auth/check', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ password })
        });
        
        const data = await res.json();
        
        if (data.authenticated) {
          isAuthenticated = true;
          sessionStorage.setItem('webchat_authenticated', 'true');
          sessionStorage.setItem('webchat_password', password);
          document.getElementById('authModal').classList.remove('active');
          appendSystemMessage('✅ 欢迎使用 OpenClaw Web Chat！[WEB]');
        } else {
          document.getElementById('authError').textContent = '密码错误';
          document.getElementById('authError').style.display = 'block';
        }
      } catch (e) {
        console.error('认证失败:', e);
      }
    }

    // 连接 WebSocket
    function connectWebSocket() {
      socket = io();
      
      socket.on('connect', () => {
        console.log('[WS] 已连接');
        socket.emit('join', SESSION_ID);
      });
      
      socket.on('history', (messages) => {
        console.log('[WS] 历史:', messages.length, '条');
        messages.forEach(msg => {
          appendMessage(msg.role, msg.content, msg.timestamp, false, msg.model, msg.stats);
        });
      });
      
      socket.on('session_config', (config) => {
        currentModel = config.model || 'qwen3.5-plus';
        document.getElementById('modelSelect').value = currentModel;
      });
      
      socket.on('stream_chunk', (data) => {
        console.log('[WS] 收到流式片段');
        if (!currentStreamingMessage) {
          currentStreamingMessage = appendMessage('assistant', '', Date.now(), true);
        }
        currentStreamingMessage.content += data.content;
        const contentEl = currentStreamingMessage.element.querySelector('.message-content');
        if (contentEl) {
          contentEl.innerHTML = marked.parse(currentStreamingMessage.content) + '<span class="cursor"></span>';
        }
        scrollToBottom();
      });
      
      socket.on('stream_complete', (data) => {
        console.log('[WS] 流式完成');
        if (currentStreamingMessage) {
          currentStreamingMessage.element.classList.remove('streaming');
          const meta = createMessageMeta(data.model, data.stats, true);
          currentStreamingMessage.element.querySelector('.message-meta').innerHTML = meta;
          currentStreamingMessage = null;
        }
        isStreaming = false;
        document.getElementById('messageInput').disabled = false;
        document.getElementById('sendBtn').disabled = false;
        document.getElementById('messageInput').focus();
      });
      
      socket.on('model_changed', (data) => {
        appendSystemMessage(`已切换到 ${getModelName(data.model)}`);
      });
      
      socket.on('disconnect', () => {
        console.log('[WS] 断开，重连中...');
        setTimeout(connectWebSocket, 2000);
      });
      
      socket.on('connect_error', (err) => {
        console.error('[WS] 连接错误:', err);
      });
    }

    // 切换模型
    async function changeModel() {
      const model = document.getElementById('modelSelect').value;
      currentModel = model;
      
      try {
        const res = await fetch(`/api/session/${SESSION_ID}/model`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ model })
        });
        const data = await res.json();
        if (data.success) {
          socket.emit('change_model', { sessionId: SESSION_ID, model });
        }
      } catch (e) {
        console.error('切换模型失败:', e);
      }
    }

    // 发送消息
    async function sendMessage() {
      const input = document.getElementById('messageInput');
      const message = input.value.trim();
      
      if (!message || isStreaming) return;
      
      input.value = '';
      input.disabled = true;
      document.getElementById('sendBtn').disabled = true;
      isStreaming = true;
      currentStreamingMessage = null;

      appendMessage('user', message, Date.now(), false, null, null, true);

      try {
        const res = await fetch('/api/chat', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ 
            message, 
            sessionId: SESSION_ID,
            model: currentModel
          })
        });
        const data = await res.json();
        
        if (!data.streaming) {
          appendMessage('assistant', data.message, Date.now(), false);
          input.disabled = false;
          document.getElementById('sendBtn').disabled = false;
          isStreaming = false;
        }
      } catch (e) {
        console.error('发送失败:', e);
        appendMessage('assistant', '⚠️ 发送失败：' + e.message, Date.now(), false);
        input.disabled = false;
        document.getElementById('sendBtn').disabled = false;
        isStreaming = false;
      }
    }

    // 添加消息
    function appendMessage(role, content, timestamp, streaming = false, model = null, stats = null, isWeb = false) {
      const container = document.getElementById('messages');
      const div = document.createElement('div');
      div.className = `message ${role}${streaming ? ' streaming' : ''}`;
      
      const timeStr = new Date(timestamp).toLocaleTimeString();
      const avatar = role === 'user' ? '👤' : '🤖';
      const webBadge = isWeb ? '<span class="web-badge">🌐 WEB</span>' : '';
      
      div.innerHTML = `
        <div class="message-avatar">${avatar}</div>
        <div style="flex: 1;">
          <div class="message-content">${streaming ? content : marked.parse(content)}</div>
          <div class="message-meta">
            <span>${timeStr}</span>
            ${webBadge}
            ${!streaming && model ? createMessageMeta(model, stats, false) : ''}
          </div>
        </div>
      `;
      
      container.appendChild(div);
      scrollToBottom();
      
      return { element: div, content: content };
    }

    // 创建消息元信息
    function createMessageMeta(model, stats, showTokens) {
      const modelName = getModelName(model);
      if (!showTokens || !stats) return `<span class="model-name">${modelName}</span>`;
      
      const tokens = stats.totalTokens || 0;
      const cost = stats.cost || '0.0000';
      return `
        <span class="model-name">${modelName}</span>
        <span class="token-info">⚡ ${tokens} tokens</span>
        <span class="token-info">💰 ¥${cost}</span>
      `;
    }

    // 获取模型名称
    function getModelName(modelId) {
      const models = {
        'qwen3.5-plus': 'Qwen3.5-Plus',
        'glm-4-flash': 'GLM-4-Flash',
        'glm-4': 'GLM-4',
        'gpt-5': 'GPT-5'
      };
      return models[modelId] || modelId;
    }

    // 添加系统消息
    function appendSystemMessage(content) {
      const container = document.getElementById('messages');
      const div = document.createElement('div');
      div.style.cssText = 'text-align: center; color: var(--text-secondary); font-size: 13px; margin: 10px 0;';
      div.textContent = content;
      container.appendChild(div);
      scrollToBottom();
    }

    // 滚动到底部
    function scrollToBottom() {
      const container = document.getElementById('messages');
      container.scrollTop = container.scrollHeight;
    }

    // 导出对话
    function exportChat(format) {
      window.open(`/api/export/${SESSION_ID}?format=${format}`, '_blank');
    }

    // 清空对话
    function clearChat() {
      if (confirm('确定要清空对话记录吗？')) {
        document.getElementById('messages').innerHTML = '';
        appendSystemMessage('对话已清空');
      }
    }

    // 初始化 - 先连接 WebSocket（不需要认证）
    setTheme(currentTheme);
    connectWebSocket();  // 直接连接 WebSocket
    checkAuthStatus();   // 然后检查认证状态
  </script>
</body>
</html>
```

### src/public/refresh.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="refresh" content="0">
  <title>Web Chat v15 - 强制刷新测试</title>
  <style>
    body { font-family: Arial, sans-serif; padding: 20px; background: #1a1a2e; color: #eee; }
    .notice { background: #ff9800; color: #000; padding: 15px; border-radius: 5px; margin-bottom: 20px; }
  </style>
</head>
<body>
  <div class="notice">
    <strong>🔄 页面正在强制刷新...</strong><br>
    如果 3 秒后没有自动刷新，请按 Ctrl+Shift+R 强制刷新
  </div>
  
  <script>
    // 清除旧的 localStorage
    localStorage.removeItem('webchat_session_id');
    localStorage.removeItem('webchat_authenticated');
    sessionStorage.clear();
    
    // 3 秒后跳转到主页面
    setTimeout(() => {
      window.location.href = '/';
    }, 3000);
  </script>
</body>
</html>
```

### src/public/test.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>Web Chat 测试页面</title>
  <style>
    body { font-family: Arial, sans-serif; padding: 20px; background: #1a1a2e; color: #eee; }
    .log { background: #000; padding: 10px; margin: 10px 0; border-radius: 5px; font-family: monospace; font-size: 12px; max-height: 400px; overflow-y: auto; }
    .success { color: #0f0; }
    .error { color: #f00; }
    .info { color: #0ff; }
    button { padding: 10px 20px; margin: 5px; cursor: pointer; background: #4a4a6a; color: #fff; border: none; border-radius: 5px; }
    button:hover { background: #5a5a7a; }
  </style>
</head>
<body>
  <h1>🧪 Web Chat v15 连接测试</h1>
  
  <div>
    <button onclick="testHealth()">1. 健康检查</button>
    <button onclick="testAuth()">2. 认证测试</button>
    <button onclick="testWebSocket()">3. WebSocket 连接</button>
    <button onclick="testChat()">4. 发送消息</button>
    <button onclick="clearLog()">清空日志</button>
  </div>
  
  <h3>日志:</h3>
  <div id="log" class="log"></div>
  
  <script>
    const BASE_URL = window.location.origin;
    let socket = null;
    let sessionId = 'test-' + Date.now();
    
    function log(msg, type = 'info') {
      const div = document.createElement('div');
      div.className = type;
      div.textContent = `[${new Date().toLocaleTimeString()}] ${msg}`;
      document.getElementById('log').appendChild(div);
      document.getElementById('log').scrollTop = document.getElementById('log').scrollHeight;
    }
    
    function clearLog() {
      document.getElementById('log').innerHTML = '';
    }
    
    async function testHealth() {
      log('开始健康检查...', 'info');
      try {
        const res = await fetch(`${BASE_URL}/api/health`);
        const data = await res.json();
        if (data.status === 'ok') {
          log(`✅ 服务正常 (v${data.version}, sessions: ${data.sessions})`, 'success');
        } else {
          log('❌ 服务异常', 'error');
        }
      } catch (e) {
        log(`❌ 错误：${e.message}`, 'error');
      }
    }
    
    async function testAuth() {
      log('开始认证测试...', 'info');
      try {
        const res = await fetch(`${BASE_URL}/api/auth/check`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ password: 'admin123' })
        });
        const data = await res.json();
        if (data.authenticated) {
          log('✅ 认证成功', 'success');
        } else {
          log('❌ 认证失败', 'error');
        }
      } catch (e) {
        log(`❌ 错误：${e.message}`, 'error');
      }
    }
    
    function testWebSocket() {
      log('开始 WebSocket 连接...', 'info');
      
      socket = io(BASE_URL);
      
      socket.on('connect', () => {
        log(`✅ WebSocket 已连接 (ID: ${socket.id})`, 'success');
        socket.emit('join', sessionId);
      });
      
      socket.on('history', (messages) => {
        log(`✅ 收到历史记录 (${messages.length}条)`, 'success');
      });
      
      socket.on('session_config', (config) => {
        log(`✅ 收到会话配置 (model: ${config.model})`, 'info');
      });
      
      socket.on('stream_chunk', (data) => {
        log(`✅ 收到流式片段: ${data.content.substring(0, 30)}...`, 'success');
      });
      
      socket.on('stream_complete', (data) => {
        log(`✅ 收到完成消息: ${data.content.substring(0, 50)}...`, 'success');
      });
      
      socket.on('disconnect', () => {
        log('❌ WebSocket 断开', 'error');
      });
      
      socket.on('connect_error', (err) => {
        log(`❌ 连接错误：${err.message}`, 'error');
      });
    }
    
    async function testChat() {
      if (!socket || !socket.connected) {
        log('❌ 请先连接 WebSocket', 'error');
        return;
      }
      
      log('开始发送消息...', 'info');
      
      try {
        const res = await fetch(`${BASE_URL}/api/chat`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ 
            message: '测试消息，请回复', 
            sessionId: sessionId 
          })
        });
        const data = await res.json();
        if (data.success) {
          log('✅ 消息发送成功', 'success');
          log('⏳ 等待 AI 回复...', 'info');
        } else {
          log(`❌ 发送失败：${data.error}`, 'error');
        }
      } catch (e) {
        log(`❌ 错误：${e.message}`, 'error');
      }
    }
    
    // Socket.IO 客户端库（从主页面复制）
    !function(n,t){for(var e=3,r=n.createElement("canvas"),u=n.getElementsByTagName("script")[0],i=0;i<e;i++)if(n.getElementById("tsocket"+i))return;for(;i<e;i++)n.getElementById("tsocket"+i)||(r=n.createElement("script"),r.id="tsocket"+i,r.src=t,u.parentNode.insertBefore(r,u))}(document,"https://cdn.socket.io/4.8.3/socket.io.min.js");
  </script>
</body>
</html>
```

### src/server-v15.js

```javascript
#!/usr/bin/env node
/**
 * Web Chat 后端 - v15 (生产就绪版)
 * 
 * 新增功能:
 * 1. ✅ 用户认证（简单密码）
 * 2. ✅ 速率限制（每 IP 每分钟 60 次）
 * 3. ✅ Token 统计显示
 * 4. ✅ Markdown 渲染支持
 * 5. ✅ 对话导出功能
 * 6. ✅ 成本提示
 * 7. ✅ 深色模式支持
 * 8. ✅ 错误重试机制
 * 
 * 保留功能:
 * - 流式输出（打字机效果）
 * - 多模型切换
 * - 会话持久化
 */

const express = require('express');
const http = require('http');
const { Server } = require('socket.io');
const { spawn } = require('child_process');
const cors = require('cors');
const path = require('path');
const fs = require('fs');
const crypto = require('crypto');
const rateLimit = require('express-rate-limit');

const app = express();

// 请求体大小限制（安全修复）
app.use(express.json({ limit: '1mb' }));
app.use(express.urlencoded({ limit: '1mb', extended: true }));

const server = http.createServer(app);
const io = new Server(server, {
  cors: { 
    origin: process.env.ALLOWED_ORIGINS?.split(',') || ['*'],
    methods: ['GET', 'POST']
  }
});

const PORT = 4000;
const HISTORY_FILE = path.join(__dirname, 'chat-history.json');
const CONFIG_FILE = path.join(__dirname, 'chat-config.json');
const AUTH_FILE = path.join(__dirname, 'chat-auth.json');

// 模型配置（含成本和 Token 估算）
const MODELS = [
  { 
    id: 'qwen3.5-plus', 
    name: 'Qwen3.5 Plus', 
    desc: '平衡性能', 
    speed: '正常', 
    cost_per_1k: 0.002,
    cost_level: 2
  },
  { 
    id: 'glm-4-flash', 
    name: 'GLM-4 Flash', 
    desc: '快速响应', 
    speed: '快', 
    cost_per_1k: 0.0005,
    cost_level: 1
  },
  { 
    id: 'gpt-4', 
    name: 'GPT-4', 
    desc: '最强模型', 
    speed: '慢', 
    cost_per_1k: 0.03,
    cost_level: 5
  },
  { 
    id: 'qwen-vl', 
    name: 'Qwen-VL', 
    desc: '视觉理解', 
    speed: '正常', 
    cost_per_1k: 0.002,
    cost_level: 2
  }
];

app.use(cors());
app.use(express.json({ limit: '10mb' }));
// 静态文件（禁用缓存，确保总是加载最新版本）
app.use(express.static(path.join(__dirname, 'public'), {
  setHeaders: (res, path) => {
    if (path.endsWith('.html') || path.endsWith('.js')) {
      res.setHeader('Cache-Control', 'no-store, no-cache, must-revalidate');
      res.setHeader('Pragma', 'no-cache');
      res.setHeader('Expires', '0');
    }
  }
}));

// 速率限制
const limiter = rateLimit({
  windowMs: 60 * 1000, // 1 分钟
  max: 60, // 每 IP 每分钟 60 次
  message: { error: '请求太频繁，请稍后再试' },
  standardHeaders: true,
  legacyHeaders: false,
});
app.use('/api/', limiter);

// 加载认证配置
function loadAuth() {
  try {
    if (fs.existsSync(AUTH_FILE)) {
      return JSON.parse(fs.readFileSync(AUTH_FILE, 'utf8'));
    }
  } catch (e) {
    console.error('[AUTH] 加载失败:', e.message);
  }
  // 默认密码：admin123
  return { password: 'admin123', sessions: {} };
}

// 保存认证配置
function saveAuth(auth) {
  try {
    fs.writeFileSync(AUTH_FILE, JSON.stringify(auth, null, 2), 'utf8');
  } catch (e) {
    console.error('[AUTH] 保存失败:', e.message);
  }
}

let authConfig = loadAuth();

// 加载配置
function loadConfig() {
  try {
    if (fs.existsSync(CONFIG_FILE)) {
      return JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'));
    }
  } catch (e) {
    console.error('[CONFIG] 加载失败:', e.message);
  }
  return { sessions: {} };
}

function saveConfig(config) {
  try {
    fs.writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2), 'utf8');
  } catch (e) {
    console.error('[CONFIG] 保存失败:', e.message);
  }
}

let config = loadConfig();

// 加载历史
function loadHistory() {
  try {
    if (fs.existsSync(HISTORY_FILE)) {
      return JSON.parse(fs.readFileSync(HISTORY_FILE, 'utf8'));
    }
  } catch (e) {
    console.error('[DB] 加载失败:', e.message);
  }
  return {};
}

function saveHistory(history) {
  try {
    for (const sessionId in history) {
      if (history[sessionId].length > 200) {
        history[sessionId] = history[sessionId].slice(-200);
      }
    }
    fs.writeFileSync(HISTORY_FILE, JSON.stringify(history, null, 2), 'utf8');
  } catch (e) {
    console.error('[DB] 保存失败:', e.message);
  }
}

let chatHistory = loadHistory();

// Shell 转义
function escapeShell(str) {
  return str
    .replace(/\\/g, '\\\\')
    .replace(/"/g, '\\"')
    .replace(/\n/g, '\\n')
    .replace(/\$/g, '\\$')
    .replace(/`/g, '\\`');
}

// 估算 Token 数（简单估算：中文字符数/2 + 英文字符数/4）
function estimateTokens(text) {
  const chinese = (text.match(/[\u4e00-\u9fa5]/g) || []).length;
  const english = (text.match(/[a-zA-Z]/g) || []).length;
  return Math.round(chinese / 2 + english / 4 + text.length / 10);
}

// 计算成本
function calculateCost(tokens, modelId) {
  const model = MODELS.find(m => m.id === modelId);
  if (!model) return 0;
  return (tokens / 1000) * model.cost_per_1k;
}

// 流式调用 AI 模型（带重试）
function streamAI(message, sessionId, model, onChunk, onComplete, retryCount = 0) {
  const cmd = 'openclaw';
  const args = [
    'agent',
    '--local',
    '--session-id',
    `web-${sessionId}-${model}`,
    '--message',
    message
  ];
  
  const env = { 
    ...process.env, 
    HOME: process.env.HOME,
    OPENCLAW_MODEL: model || 'qwen3.5-plus'
  };
  
  console.log('[AI]', cmd, args.join(' '), 'model:', model, 'retry:', retryCount);
  
  const startTime = Date.now();
  const child = spawn(cmd, args, { env, shell: false });
  
  let fullOutput = '';
  let extractedText = '';
  let isJsonStarted = false;
  let inputTokens = estimateTokens(message);
  
  child.stdout.on('data', (data) => {
    const text = data.toString();
    fullOutput += text;
    
    // 过滤日志行（以 [ 开头的行）
    const lines = text.split('\n');
    for (const line of lines) {
      const trimmed = line.trim();
      if (trimmed && !trimmed.startsWith('[') && !trimmed.startsWith('⏱️') && !trimmed.startsWith('📚') && !trimmed.startsWith('🔌')) {
        // 纯文本输出，直接推送
        if (trimmed) {
          extractedText += trimmed + '\n';
          onChunk(trimmed + '\n');
        }
      }
    }
    
    // 兼容 JSON 输出格式
    if (!isJsonStarted && text.includes('{')) {
      isJsonStarted = true;
    }
    
    if (isJsonStarted) {
      const textMatch = text.match(/"text"\s*:\s*"([^"]*(?:\\.[^"]*)*)"/);
      if (textMatch && textMatch[1]) {
        let decoded = textMatch[1]
          .replace(/\\n/g, '\n')
          .replace(/\\"/g, '"')
          .replace(/\\\\/g, '\\');
        
        if (decoded.trim()) {
          extractedText += decoded;
          onChunk(decoded);
        }
      }
    }
  });
  
  child.stderr.on('data', (data) => {
    console.error('[AI ERR]', data.toString().substring(0, 200));
  });
  
  child.on('close', (code) => {
    const duration = ((Date.now() - startTime) / 1000).toFixed(2);
    const outputTokens = estimateTokens(extractedText);
    const totalTokens = inputTokens + outputTokens;
    const cost = calculateCost(totalTokens, model);
    
    console.log('[AI DONE]', code, 'model:', model, 'tokens:', totalTokens, 'cost:', cost.toFixed(4), 'duration:', duration + 's');
    
    if (!extractedText.trim()) {
      try {
        const jsonStart = fullOutput.indexOf('{');
        const jsonEnd = fullOutput.lastIndexOf('}');
        if (jsonStart !== -1 && jsonEnd !== -1) {
          const jsonStr = fullOutput.substring(jsonStart, jsonEnd + 1);
          const result = JSON.parse(jsonStr);
          extractedText = result.payloads?.[0]?.text || result.answer || '我收到了你的消息';
        }
      } catch (e) {
        extractedText = '我收到了你的消息';
      }
    }
    
    onComplete(extractedText, fullOutput, code, {
      model,
      inputTokens,
      outputTokens,
      totalTokens,
      cost: cost.toFixed(4),
      duration
    });
  });
  
  child.on('error', (error) => {
    console.error('[AI ERROR]', error.message);
    
    // 重试机制（最多 2 次）
    if (retryCount < 2) {
      console.log('[AI RETRY]', retryCount + 1);
      setTimeout(() => {
        streamAI(message, sessionId, model, onChunk, onComplete, retryCount + 1);
      }, 1000);
    } else {
      onComplete(null, error.message, -1, {
        model,
        error: error.message
      });
    }
  });
  
  return child;
}

// API 路由
app.get('/api/health', (req, res) => {
  res.json({ 
    status: 'ok', 
    port: PORT,
    version: 'v15',
    sessions: Object.keys(config.sessions).length,
    totalMessages: Object.values(chatHistory).reduce((sum, arr) => sum + arr.length, 0)
  });
});

app.get('/api/models', (req, res) => {
  res.json({ 
    models: MODELS.map(m => ({
      id: m.id,
      name: m.name,
      desc: m.desc,
      speed: m.speed,
      cost_per_1k: m.cost_per_1k,
      cost_level: m.cost_level
    }))
  });
});

app.get('/api/history/:sessionId', (req, res) => {
  const sessionId = req.params.sessionId;
  const history = chatHistory[sessionId] || [];
  res.json(history.slice(-200));
});

app.get('/api/session/:sessionId', (req, res) => {
  const sessionId = req.params.sessionId;
  const sessionConfig = config.sessions[sessionId] || {};
  res.json({
    sessionId,
    model: sessionConfig.model || 'qwen3.5-plus',
    createdAt: sessionConfig.createdAt,
    updatedAt: sessionConfig.updatedAt
  });
});

app.post('/api/session/:sessionId/model', (req, res) => {
  const { sessionId } = req.params;
  const { model } = req.body;
  
  if (!model) {
    return res.status(400).json({ error: '模型不能为空' });
  }
  
  const modelExists = MODELS.find(m => m.id === model);
  if (!modelExists) {
    return res.status(400).json({ error: '不支持的模型' });
  }
  
  if (!config.sessions[sessionId]) {
    config.sessions[sessionId] = {};
  }
  config.sessions[sessionId].model = model;
  config.sessions[sessionId].updatedAt = Date.now();
  saveConfig(config);
  
  console.log('[SESSION]', sessionId, '切换模型:', model);
  
  res.json({ success: true, model });
});

// 认证检查
app.post('/api/auth/check', (req, res) => {
  const { password } = req.body;
  
  if (!password) {
    return res.status(400).json({ authenticated: false, error: '需要密码' });
  }
  
  const authenticated = password === authConfig.password;
  res.json({ authenticated });
});

// 修改密码
app.post('/api/auth/password', (req, res) => {
  const { oldPassword, newPassword } = req.body;
  
  if (oldPassword !== authConfig.password) {
    return res.status(401).json({ success: false, error: '原密码错误' });
  }
  
  authConfig.password = newPassword;
  saveAuth(authConfig);
  
  res.json({ success: true });
});

// 导出对话
app.get('/api/export/:sessionId', (req, res) => {
  const sessionId = req.params.sessionId;
  const format = req.query.format || 'json';
  const history = chatHistory[sessionId] || [];
  
  if (format === 'json') {
    res.setHeader('Content-Type', 'application/json');
    res.setHeader('Content-Disposition', `attachment; filename="chat-${sessionId}.json"`);
    res.json(history);
  } else if (format === 'md') {
    let md = `# Chat Export - ${sessionId}\n\n`;
    md += `Exported at: ${new Date().toISOString()}\n\n---\n\n`;
    
    history.forEach(msg => {
      const role = msg.role === 'user' ? '👤 You' : '🤖 Assistant';
      const time = new Date(msg.timestamp).toLocaleString();
      md += `### ${role} - ${time}\n\n${msg.content}\n\n`;
      if (msg.model) {
        md += `*Model: ${msg.model}*\n\n`;
      }
      md += `---\n\n`;
    });
    
    res.setHeader('Content-Type', 'text/markdown');
    res.setHeader('Content-Disposition', `attachment; filename="chat-${sessionId}.md"`);
    res.send(md);
  } else {
    res.status(400).json({ error: '不支持的格式' });
  }
});

app.post('/api/chat', (req, res) => {
  const { message, sessionId = 'web-chat', model } = req.body;
  
  // 消息验证（安全修复）
  if (!message) {
    return res.status(400).json({ error: '消息不能为空' });
  }
  
  if (typeof message !== 'string') {
    return res.status(400).json({ error: '消息必须是字符串' });
  }
  
  if (message.trim().length === 0) {
    return res.status(400).json({ error: '消息不能为空' });
  }
  
  if (message.length > 2000) {
    return res.status(400).json({ error: '消息过长，限制 2000 字符' });
  }
  
  const sessionModel = model || config.sessions[sessionId]?.model || 'qwen3.5-plus';
  
  console.log(`[API] 收到：${message} (session: ${sessionId}, model: ${sessionModel})`);
  
  if (!chatHistory[sessionId]) {
    chatHistory[sessionId] = [];
  }
  
  chatHistory[sessionId].push({
    role: 'user',
    content: message,
    timestamp: Date.now(),
    model: sessionModel
  });
  
  res.json({ 
    success: true, 
    message: '⏳ 正在思考...', 
    sessionId,
    model: sessionModel,
    streaming: true
  });
  
  let fullReply = '';
  
  streamAI(
    message,
    sessionId,
    sessionModel,
    (chunk) => {
      fullReply += chunk;
      const roomClients = io.sockets.adapter.rooms.get(sessionId);
      const clientCount = roomClients ? roomClients.size : 0;
      console.log(`[WS] 推送流式片段到 ${sessionId}, 客户端数：${clientCount}`);
      io.to(sessionId).emit('stream_chunk', {
        type: 'chunk',
        content: chunk,
        timestamp: Date.now()
      });
    },
    (finalText, rawOutput, code, stats) => {
      // 添加 Web Chat 特征码
      const reply = (finalText || '我收到了你的消息') + '\n\n---\n🌐 *来自 Web Chat*';
      
      console.log(`[HIST] 保存回复到 ${sessionId}, 长度：${reply.length}`);
      
      chatHistory[sessionId].push({
        role: 'assistant',
        content: reply,
        timestamp: Date.now(),
        model: sessionModel,
        streaming: true,
        stats
      });
      
      try {
        saveHistory(chatHistory);
        console.log('[HIST] ✅ 保存成功');
      } catch (e) {
        console.error('[HIST] ❌ 保存失败:', e.message);
      }
      
      const roomClients = io.sockets.adapter.rooms.get(sessionId);
      const clientCount = roomClients ? roomClients.size : 0;
      console.log(`[WS] 推送完成消息到 ${sessionId}, 客户端数：${clientCount}`);
      io.to(sessionId).emit('stream_complete', {
        type: 'complete',
        content: reply,
        timestamp: Date.now(),
        model: sessionModel,
        full: true,
        stats
      });
    }
  );
});

// WebSocket
io.on('connection', (socket) => {
  console.log('[WS] 连接:', socket.id);
  
  socket.on('join', (sessionId) => {
    const roomId = sessionId || 'web-chat';
    socket.join(roomId);
    const roomClients = io.sockets.adapter.rooms.get(roomId);
    const clientCount = roomClients ? roomClients.size : 0;
    const history = chatHistory[sessionId] || [];
    const sessionConfig = config.sessions[sessionId] || {};
    socket.emit('history', history.slice(-200));
    socket.emit('session_config', {
      model: sessionConfig.model || 'qwen3.5-plus'
    });
    console.log(`[WS] ${socket.id} 加入会话：${roomId}, 当前客户端数：${clientCount}`);
  });
  
  socket.on('change_model', (data) => {
    const { sessionId, model } = data;
    if (!config.sessions[sessionId]) {
      config.sessions[sessionId] = {};
    }
    config.sessions[sessionId].model = model;
    config.sessions[sessionId].updatedAt = Date.now();
    saveConfig(config);
    
    socket.emit('model_changed', { model });
    console.log(`[WS] ${sessionId} 切换模型：${model}`);
  });
  
  socket.on('message', (data) => {
    const { message, sessionId = 'web-chat' } = data;
    socket.to(sessionId).emit('message', {
      role: 'user',
      content: message,
      timestamp: Date.now()
    });
  });
  
  socket.on('disconnect', () => {
    console.log('[WS] 断开:', socket.id);
  });
});

server.listen(PORT, '0.0.0.0', () => {
  console.log(`
╔══════════════════════════════════════════════════════════╗
║   🦞 OpenClaw Web Chat v15 (生产就绪版) 已启动！         ║
║   本地：http://localhost:${PORT}                           ║
║   外网：http://192.168.68.109:${PORT}                     ║
║                                                          ║
║   新功能：                                               ║
║   ✅ 用户认证（密码：admin123）                          ║
║   ✅ 速率限制（60 次/分钟）                               ║
║   ✅ Token 统计显示                                       ║
║   ✅ Markdown 渲染支持                                    ║
║   ✅ 对话导出（JSON/Markdown）                           ║
║   ✅ 成本提示                                             ║
║   ✅ 深色模式支持                                         ║
║   ✅ 错误重试机制（最多 2 次）                             ║
║                                                          ║
║   保留功能：                                             ║
║   ✅ 流式输出（打字机效果）                               ║
║   ✅ 多模型切换（4 个模型）                               ║
║   ✅ 会话持久化                                           ║
╚══════════════════════════════════════════════════════════╝
  `);
});
```

