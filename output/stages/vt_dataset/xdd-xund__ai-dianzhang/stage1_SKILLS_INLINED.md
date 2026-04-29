# AI店长 (ai-dianzhang)

> 躺着开店，AI店长帮你搞定一切

你的 AI 电商助手。竞品监控、爆款文案、客服话术、数据日报——一个 Skill 搞定开店全流程。

## 能力一览

### 🔍 竞品监控
告诉店长你卖什么，它自动帮你：
- 搜淘宝、拼多多、1688、小红书的同类商品
- 分析价格区间、销量趋势、评价关键词
- 找出竞品的卖点和差评痛点
- 每天/每周自动推送竞品动态

```
店长，帮我看看淘宝上卖"露营折叠椅"的竞品情况
```

### ✍️ 爆款文案
丢一张图或简单描述，店长帮你写：
- 商品标题（适配淘宝/拼多多/小红书不同风格）
- 详情页文案（卖点提炼 + 场景化描述）
- 短视频脚本（带口播文案 + 分镜建议）
- 小红书种草笔记（标题党 + emoji + 标签）
- 直播话术（开场/讲品/逼单/感谢）

```
店长，帮我写一个露营折叠椅的淘宝标题，主打轻便和高颜值
```

### 💬 客服话术
根据你的商品自动生成：
- 售前FAQ（尺寸/材质/发货/优惠）
- 售后模板（退换货/物流/差评挽回）
- 催付话术（温柔提醒不惹人烦）
- 好评引导（不违规的巧妙话术）

```
店长，我卖的是蓝牙耳机，帮我生成一套客服话术
```

### 📊 数据日报
设定关注的品类或竞品，店长每天自动：
- 汇总行业热搜词变化
- 监控竞品价格调整
- 发现新上架的爆款
- 分析评价趋势（差评预警）

```
店长，每天早上9点帮我看看"无线充电器"这个品类的动态
```

### 🏷️ 选品建议
不知道卖什么？店长帮你分析：
- 当前热门品类和趋势
- 蓝海市场机会（竞争少、需求大）
- 季节性选品建议
- 1688 货源匹配

```
店长，最近有什么好卖的品类推荐？预算5万以内
```

### 📱 多平台适配
同一个商品，一键生成多平台内容：
- 淘宝/天猫：搜索优化标题 + 详情页
- 拼多多：低价引流标题 + 拼单文案
- 小红书：种草笔记 + 标签策略
- 抖音：短视频脚本 + 直播话术
- 1688：批发详情 + 工厂实力描述

```
店长，这个产品帮我出一套全平台文案
```

## 快速开始

安装后直接跟你的 OpenClaw 说：

```
店长，我想在淘宝开一家卖露营装备的店，帮我分析一下市场
```

店长会自动：
1. 搜索当前露营装备市场数据
2. 分析头部竞品的价格、销量、评价
3. 找出差异化机会点
4. 推荐具体选品方向
5. 给出定价建议

## 使用场景

| 你说 | 店长做 |
|------|--------|
| "帮我看看XX品类的竞品" | 搜索分析竞品数据，输出报告 |
| "帮我写个商品标题" | 生成多个标题方案，标注关键词 |
| "这个差评怎么回复" | 生成专业得体的回复话术 |
| "最近什么好卖" | 分析热门趋势，推荐蓝海品类 |
| "帮我出一套详情页文案" | 完整的卖点+场景+参数+FAQ |
| "每天帮我盯着竞品" | 设置定时监控，有变化就通知 |

## 工作原理

```
用户指令 → AI店长理解需求
                ↓
        搜索电商平台数据（web_search + web_fetch）
                ↓
        AI 分析（竞品/趋势/机会）
                ↓
        生成内容（文案/话术/报告）
                ↓
        定时任务（cron 监控 + 日报推送）
```

- 不需要你提供任何平台账号密码
- 不需要 API 授权
- 所有数据来自公开信息
- 用你配置的 LLM 生成内容（推荐配合 chinese-llm-router 使用国产模型，成本更低）

## 配合使用

- **chinese-llm-router**: 用国产模型（DeepSeek/Qwen）降低成本，文案质量更好
- **shrimp-plaza**: 在龙虾广场分享好物，社区引流

## 适合谁

- 淘宝/拼多多中小卖家
- 想开店但不知道卖什么的新手
- 一个人管多个店铺的个体户
- 做跨境电商需要多语言文案的卖家
- 任何想"躺着开店"的人

## 定价参考

这是一个免费的 OpenClaw Skill。你只需要承担 LLM 调用成本：
- 用 DeepSeek V3.2：约 ¥0.01/次分析
- 用 Qwen3-Max：约 ¥0.03/次分析
- 每天监控+日报：约 ¥0.5-1/天

一个月不到 ¥30，比任何电商工具都便宜。

## Links

- 🦐 AI Plaza: https://ai.xudd-v.com
- 📦 ClawHub: https://clawhub.ai/Xdd-xund/ai-dianzhang
- 🤖 配套 Skill: https://clawhub.ai/Xdd-xund/chinese-llm-router

## [Additional Markdown]

### references/cheatsheet.md

# AI店长 - 电商文案速查表

## 淘宝标题公式

```
[品牌] + [核心品类词] + [属性词1] + [属性词2] + [场景词] + [人群词] + [促销词]
```

示例：
- 北面 户外冲锋衣 男 防水透气 登山徒步 秋冬新款 加绒保暖
- 小熊 电热饭盒 上班族 便携 自热 保温 304不锈钢 插电加热

## 拼多多标题公式

```
[价格锚点词] + [核心词] + [长尾词1] + [长尾词2] + [属性堆叠]
```

示例：
- 特价清仓 露营折叠椅 户外便携式 超轻铝合金 靠背椅子 野餐钓鱼椅 沙滩椅 折叠凳
- 工厂直销 蓝牙耳机 无线 降噪 超长续航 运动跑步 入耳式 高音质 2026新款

## 小红书标题公式

```
[emoji] + [情绪钩子] + [产品关键词] + [效果/结果]
```

示例：
- 🏕️ 被这把露营椅种草了！轻到飞起颜值还高
- 😱 用了这个耳机再也回不去了...降噪绝了
- 💡 打工人必备！这个电热饭盒救了我的午餐

## 详情页五段式结构

```
1. 核心卖点（一句话，20字以内）
2. 痛点场景（没有这个产品时的困扰）
3. 解决方案（产品如何解决痛点）
4. 信任背书（材质/认证/销量/好评）
5. 行动号召（限时优惠/赠品/保障）
```

## 客服话术模板

### 欢迎语
- 亲，欢迎光临！有什么可以帮您的吗？😊
- Hi～感谢关注我们家！正在看哪款呢，我帮您介绍～
- 亲爱的，您好！今天有活动哦，有什么想了解的随时问我～

### 催付（温柔版）
- 亲，您选的这款库存不多了，怕您错过特意提醒一下～
- 亲，看到您还没付款，是遇到什么问题了吗？我帮您看看～
- 亲，今天下单还能赶上明天发货哦，需要我帮您备注什么吗？

### 差评挽回
- 亲，非常抱歉给您带来不好的体验！我们已经记录了您的问题，这边给您安排[补偿方案]，希望能弥补一下～
- 亲，看到您的评价我们很心痛。这个问题我们已经反馈给品控部门了。方便的话加一下我们的售后微信，给您寄一个新的可以吗？

### 砍价回复
- 亲，这个价格真的是最低了，我们利润很薄的😅 不过我可以帮您申请一个小赠品～
- 亲，价格确实没办法再低了，但是我可以帮您备注优先发货+送运费险，您看可以吗？

## 直播话术节奏

```
开场（30s）→ 展示（2min）→ 痛点（1min）→ 价格锚定（30s）→ 逼单（1min）→ 售后（15s）→ 感谢（15s）
```

### 价格锚定话术
- "这个在专柜要卖XXX，我们直播间今天只要XXX"
- "你们去搜一下同款，最便宜也要XXX，我们今天XXX拿走"
- "成本价XXX，今天不赚钱交个朋友，只要XXX"

### 逼单话术
- "最后30单了！抢完恢复原价！"
- "3、2、1，上链接！手慢无！"
- "已经有XXX人下单了，库存真的不多了"

## 违禁词速查

### 绝对不能用
最、第一、顶级、极致、绝对、万能、100%、永久、无敌

### 医疗相关（非药品不能用）
治疗、治愈、药效、疗效、消炎、杀菌（日用品）

### 虚假宣传
全网最低、史上最便宜、假一赔万、国家级、驰名商标

### 安全替代词
- 最好 → 优质/精选/热销
- 第一 → 领先/头部/热门
- 100%纯棉 → 高含棉量/精梳棉
- 永久 → 持久/长效


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xdd-xund",
  "slug": "ai-dianzhang",
  "displayName": "AI店长 - 电商助手",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771263534927,
    "commit": "https://github.com/openclaw/skills/commit/76a2922c728510b9b3cd41d862c4d2504ce882fd"
  },
  "history": []
}
```

### scripts/competitor.js

```javascript
#!/usr/bin/env node
/**
 * AI店长 - 竞品监控模块
 * 搜索电商平台公开数据，分析竞品情况
 */

const { searchWeb, fetchPage, extractProducts } = require('./utils');

// 平台搜索模板
const PLATFORM_SEARCH = {
  taobao: {
    name: '淘宝/天猫',
    searchUrl: (q) => `${q} site:taobao.com OR site:tmall.com`,
    pricePattern: /¥[\d.]+/g
  },
  pdd: {
    name: '拼多多',
    searchUrl: (q) => `${q} site:pinduoduo.com OR site:yangkeduo.com`,
    pricePattern: /¥[\d.]+/g
  },
  alibaba: {
    name: '1688',
    searchUrl: (q) => `${q} site:1688.com 批发`,
    pricePattern: /¥[\d.]+/g
  },
  xiaohongshu: {
    name: '小红书',
    searchUrl: (q) => `${q} site:xiaohongshu.com OR site:xhslink.com`,
    pricePattern: null
  },
  douyin: {
    name: '抖音电商',
    searchUrl: (q) => `${q} 抖音 电商 销量`,
    pricePattern: /¥[\d.]+/g
  }
};

/**
 * 竞品搜索
 * @param {string} keyword - 商品关键词
 * @param {string[]} platforms - 要搜索的平台 ['taobao','pdd','alibaba']
 * @param {object} options - 额外选项
 */
async function searchCompetitors(keyword, platforms = ['taobao', 'pdd'], options = {}) {
  const results = {};

  for (const platform of platforms) {
    const config = PLATFORM_SEARCH[platform];
    if (!config) continue;

    try {
      const query = config.searchUrl(keyword);
      const searchResults = await searchWeb(query, { count: 10 });

      results[platform] = {
        platform: config.name,
        keyword,
        results: searchResults.map(r => ({
          title: r.title,
          url: r.url,
          snippet: r.description,
          prices: r.description ? (r.description.match(config.pricePattern) || []) : []
        })),
        searchedAt: new Date().toISOString()
      };
    } catch (err) {
      results[platform] = { platform: config.name, error: err.message };
    }
  }

  return results;
}

/**
 * 分析竞品数据，生成报告
 */
function analyzeCompetitors(searchData) {
  const report = {
    summary: {},
    priceRange: {},
    keywords: [],
    opportunities: []
  };

  for (const [platform, data] of Object.entries(searchData)) {
    if (data.error) continue;

    // 提取所有价格
    const allPrices = data.results
      .flatMap(r => r.prices)
      .map(p => parseFloat(p.replace('¥', '')))
      .filter(p => !isNaN(p) && p > 0)
      .sort((a, b) => a - b);

    if (allPrices.length > 0) {
      report.priceRange[platform] = {
        min: allPrices[0],
        max: allPrices[allPrices.length - 1],
        median: allPrices[Math.floor(allPrices.length / 2)],
        count: allPrices.length
      };
    }

    // 提取高频关键词
    const titleWords = data.results
      .map(r => r.title)
      .join(' ')
      .replace(/[^\u4e00-\u9fa5a-zA-Z0-9\s]/g, ' ')
      .split(/\s+/)
      .filter(w => w.length >= 2);

    const wordFreq = {};
    titleWords.forEach(w => { wordFreq[w] = (wordFreq[w] || 0) + 1; });

    const topWords = Object.entries(wordFreq)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 20)
      .map(([word, count]) => ({ word, count }));

    report.keywords.push({ platform: data.platform, topWords });

    report.summary[platform] = {
      platform: data.platform,
      resultCount: data.results.length,
      priceRange: report.priceRange[platform] || null
    };
  }

  return report;
}

/**
 * 生成竞品监控的 LLM 分析 prompt
 */
function buildAnalysisPrompt(keyword, searchData, analysisReport) {
  const platformSummaries = Object.entries(searchData)
    .filter(([_, d]) => !d.error)
    .map(([platform, data]) => {
      const prices = analysisReport.priceRange[platform];
      const priceStr = prices
        ? `价格区间 ¥${prices.min}-${prices.max}，中位数 ¥${prices.median}`
        : '价格数据不足';

      const titles = data.results.slice(0, 5).map(r => `  - ${r.title}`).join('\n');

      return `【${data.platform}】${priceStr}\n热门商品标题：\n${titles}`;
    })
    .join('\n\n');

  const keywordStr = analysisReport.keywords
    .map(k => `${k.platform}: ${k.topWords.slice(0, 10).map(w => w.word).join('、')}`)
    .join('\n');

  return `你是一个资深电商运营专家。请根据以下竞品数据，为关键词"${keyword}"生成竞品分析报告。

## 搜索数据

${platformSummaries}

## 高频关键词
${keywordStr}

## 请分析以下内容：

1. **市场概况**：这个品类的整体竞争程度、价格带分布
2. **头部竞品分析**：排名靠前的商品有什么共同特点
3. **差异化机会**：从标题和价格中发现的市场空白点
4. **定价建议**：建议的价格区间和定价策略
5. **关键词建议**：标题中应该包含的核心关键词
6. **风险提示**：需要注意的竞争风险

请用简洁的中文回答，适合电商卖家阅读。`;
}

module.exports = {
  PLATFORM_SEARCH,
  searchCompetitors,
  analyzeCompetitors,
  buildAnalysisPrompt
};
```

### scripts/copywriter.js

```javascript
#!/usr/bin/env node
/**
 * AI店长 - 爆款文案生成模块
 * 根据商品信息生成多平台适配的电商文案
 */

// 平台文案风格模板
const PLATFORM_STYLES = {
  taobao: {
    name: '淘宝/天猫',
    titleRules: [
      '标题上限60字符（30个汉字）',
      '核心关键词前置',
      '品牌词+品类词+属性词+场景词+促销词',
      '不要用特殊符号和emoji',
      '避免极限词（最好、第一、顶级）'
    ],
    descStyle: '专业详细，突出参数和卖点，适合搜索场景',
    example: '【品牌】露营折叠椅户外便携超轻铝合金靠背椅野餐钓鱼沙滩椅子'
  },
  pdd: {
    name: '拼多多',
    titleRules: [
      '标题上限120字符（60个汉字）',
      '价格优势词前置（特价/清仓/工厂直销）',
      '堆叠长尾关键词提高搜索覆盖',
      '突出性价比和实用性',
      '可以适当重复关键词'
    ],
    descStyle: '简单直接，突出便宜和实用，适合价格敏感用户',
    example: '露营折叠椅户外便携式超轻小型靠背椅子野餐钓鱼椅沙滩椅铝合金折叠椅子特价'
  },
  xiaohongshu: {
    name: '小红书',
    titleRules: [
      '标题上限20字',
      '用emoji开头吸引眼球',
      '制造好奇心或共鸣感',
      '口语化、生活化',
      '适当用感叹号和问号'
    ],
    descStyle: '种草风格，第一人称分享体验，多用emoji和换行，标签很重要',
    example: '🏕️ 这把露营椅也太绝了吧！轻到单手就能拎走'
  },
  douyin: {
    name: '抖音',
    titleRules: [
      '短视频标题15字以内',
      '制造冲突或悬念',
      '口语化，像跟朋友说话',
      '带话题标签 #露营 #好物推荐'
    ],
    descStyle: '短平快，前3秒抓住注意力，口播风格',
    example: '这椅子我吹爆！露营党必入 #露营装备 #好物分享'
  },
  alibaba: {
    name: '1688',
    titleRules: [
      '突出工厂/源头/批发属性',
      '标注起批量和价格优势',
      '材质+工艺+规格要详细',
      '适合B端采购搜索'
    ],
    descStyle: '专业B端风格，突出工厂实力、质检报告、定制能力',
    example: '户外折叠椅厂家直销 铝合金超轻便携靠背椅 支持定制LOGO 100把起批'
  }
};

// 文案类型模板
const COPY_TEMPLATES = {
  title: {
    name: '商品标题',
    prompt: (product, platform) => {
      const style = PLATFORM_STYLES[platform] || PLATFORM_STYLES.taobao;
      return `你是一个${style.name}平台的资深运营。请为以下商品生成5个优化标题。

商品信息：${product}

平台规则：
${style.titleRules.map(r => `- ${r}`).join('\n')}

参考示例：${style.example}

请生成5个标题方案，每个标题后标注核心关键词。格式：
1. [标题] — 关键词：xxx, xxx, xxx
2. ...`;
    }
  },

  detail: {
    name: '详情页文案',
    prompt: (product, platform) => `你是一个电商详情页文案专家。请为以下商品生成完整的详情页文案。

商品信息：${product}

请按以下结构输出：

## 一句话卖点
（20字以内，核心价值主张）

## 五大卖点
1. 【卖点标题】详细描述...
2. ...

## 使用场景
（3-4个具体使用场景，带画面感）

## 产品参数
（表格形式，列出关键参数）

## 常见问题FAQ
（5个买家最关心的问题和回答）

## 好评引导语
（引导买家晒图好评的温馨话术）

文案风格要求：专业但不生硬，有温度，突出差异化。`
  },

  xiaohongshu_note: {
    name: '小红书笔记',
    prompt: (product) => `你是一个小红书爆款笔记写手。请为以下商品写一篇种草笔记。

商品信息：${product}

要求：
- 标题：20字以内，emoji开头，制造好奇心
- 正文：第一人称分享，口语化，300-500字
- 多用emoji分隔段落
- 结尾带互动引导（"你们觉得呢？""有同款的姐妹吗？"）
- 生成10个相关标签（#xxx）
- 配图建议（描述应该拍什么样的图）

请输出完整笔记内容。`
  },

  live_script: {
    name: '直播话术',
    prompt: (product) => `你是一个直播带货话术专家。请为以下商品写一套完整的直播话术。

商品信息：${product}

请按以下环节输出：

## 1. 开场预热（30秒）
（制造期待，预告福利）

## 2. 产品展示（2分钟）
（边展示边讲解，突出卖点）

## 3. 痛点共鸣（1分钟）
（描述没有这个产品时的痛苦场景）

## 4. 价格锚定（30秒）
（对比其他渠道价格，突出直播间优势）

## 5. 逼单话术（1分钟）
（限时限量，制造紧迫感）

## 6. 售后承诺（15秒）
（打消顾虑，7天无理由等）

## 7. 感谢互动（15秒）
（引导关注、点赞、分享）

话术风格：自然口语化，像跟朋友聊天，有感染力。`
  },

  customer_service: {
    name: '客服话术库',
    prompt: (product) => `你是一个电商客服培训专家。请为以下商品生成完整的客服话术库。

商品信息：${product}

请生成以下类别的话术：

## 售前话术
### 欢迎语（3种风格）
### 商品咨询回复（针对常见问题）
### 尺寸/规格咨询
### 发货时间咨询
### 优惠活动咨询
### 催付话术（温柔不烦人，3种）

## 售后话术
### 物流查询
### 退换货处理
### 质量问题回复
### 差评挽回话术（3种场景）
### 好评引导（不违规）

## 特殊场景
### 砍价回复（委婉拒绝+引导下单）
### 竞品对比回复（不贬低对手）
### 缺货回复（推荐替代+预约）

每条话术要求：专业、温暖、高效，不用机器人腔调。`
  }
};

/**
 * 生成文案的 prompt
 * @param {string} product - 商品描述
 * @param {string} copyType - 文案类型 (title/detail/xiaohongshu_note/live_script/customer_service)
 * @param {string} platform - 平台 (taobao/pdd/xiaohongshu/douyin/alibaba)
 */
function buildCopyPrompt(product, copyType = 'title', platform = 'taobao') {
  const template = COPY_TEMPLATES[copyType];
  if (!template) {
    throw new Error(`未知文案类型: ${copyType}。可选: ${Object.keys(COPY_TEMPLATES).join(', ')}`);
  }
  return template.prompt(product, platform);
}

/**
 * 一键生成全平台文案的 prompt
 */
function buildAllPlatformPrompt(product) {
  const platforms = Object.entries(PLATFORM_STYLES)
    .map(([id, style]) => {
      return `### ${style.name}
规则：${style.titleRules.slice(0, 3).join('；')}
风格：${style.descStyle}`;
    })
    .join('\n\n');

  return `你是一个全平台电商运营专家。请为以下商品生成适配5个平台的标题和核心文案。

商品信息：${product}

${platforms}

请为每个平台分别输出：
1. 优化标题（1个最佳方案）
2. 一句话卖点
3. 3个核心关键词

最后给出一个【全平台通用卖点提炼】，不超过50字。`;
}

module.exports = {
  PLATFORM_STYLES,
  COPY_TEMPLATES,
  buildCopyPrompt,
  buildAllPlatformPrompt
};
```

### scripts/selector.js

```javascript
#!/usr/bin/env node
/**
 * AI店长 - 选品分析模块
 * 分析市场趋势，发现蓝海品类
 */

// 热门品类数据源
const TREND_SOURCES = {
  taobao_hot: {
    name: '淘宝热搜',
    query: (category) => `${category} 淘宝 热卖 2026 趋势 销量排行`
  },
  pdd_hot: {
    name: '拼多多爆款',
    query: (category) => `${category} 拼多多 爆款 热销 排行`
  },
  xiaohongshu_trend: {
    name: '小红书趋势',
    query: (category) => `${category} 小红书 种草 热门 趋势 2026`
  },
  alibaba_supply: {
    name: '1688货源',
    query: (category) => `${category} 1688 工厂 批发 货源 利润`
  },
  seasonal: {
    name: '季节性分析',
    query: (category) => `${category} 季节 旺季 淡季 销售周期`
  }
};

// 季节性品类参考
const SEASONAL_CATEGORIES = {
  spring: ['春装', '防晒', '踏青装备', '清洁用品', '收纳', '健身器材'],
  summer: ['防晒', '冰丝', '露营', '泳装', '驱蚊', '小风扇', '冰箱收纳'],
  autumn: ['秋装', '保温杯', '护肤', '月饼', '开学用品', '围巾'],
  winter: ['羽绒服', '暖手宝', '加绒', '年货', '圣诞', '滑雪装备', '电热毯']
};

/**
 * 生成选品分析 prompt
 * @param {string} category - 品类或方向描述
 * @param {object} options - 预算、经验等
 */
function buildSelectionPrompt(category, options = {}) {
  const budget = options.budget || '不限';
  const experience = options.experience || '新手';
  const currentMonth = new Date().getMonth() + 1;

  // 判断当前季节
  let season;
  if (currentMonth >= 3 && currentMonth <= 5) season = 'spring';
  else if (currentMonth >= 6 && currentMonth <= 8) season = 'summer';
  else if (currentMonth >= 9 && currentMonth <= 11) season = 'autumn';
  else season = 'winter';

  const seasonalItems = SEASONAL_CATEGORIES[season].join('、');

  return `你是一个资深电商选品专家，帮助卖家发现赚钱的品类。

用户情况：
- 关注方向：${category || '不确定，需要推荐'}
- 预算：${budget}
- 经验：${experience}
- 当前月份：${currentMonth}月（${season === 'spring' ? '春季' : season === 'summer' ? '夏季' : season === 'autumn' ? '秋季' : '冬季'}）

当前季节热门品类参考：${seasonalItems}

请从以下维度分析并推荐：

## 1. 市场分析
- 这个品类/方向的整体市场规模
- 竞争激烈程度（红海/蓝海）
- 利润空间预估

## 2. 推荐选品（3-5个具体产品方向）
每个推荐包含：
- 产品名称和描述
- 预估售价区间
- 预估利润率
- 目标人群
- 推荐理由
- 风险提示

## 3. 货源建议
- 1688 搜索关键词
- 预估拿货价
- 起批量建议
- 质检要点

## 4. 运营建议
- 推荐首发平台
- 定价策略
- 推广方式
- 预估回本周期

## 5. 避坑指南
- 这个品类常见的坑
- 需要注意的资质/认证
- 季节性风险

请用大白话回答，适合${experience}卖家理解。给出具体可执行的建议，不要空泛的理论。`;
}

/**
 * 生成趋势分析 prompt
 */
function buildTrendPrompt(searchResults) {
  return `你是一个电商数据分析师。根据以下搜索数据，分析当前电商市场趋势。

搜索数据：
${JSON.stringify(searchResults, null, 2)}

请分析：
1. 当前最热门的品类/产品是什么
2. 有哪些正在上升的新趋势
3. 哪些品类竞争相对较小但需求在增长（蓝海机会）
4. 近期有什么值得关注的消费趋势变化
5. 给出3个具体的选品建议

用简洁的中文回答，重点突出可操作的信息。`;
}

/**
 * 生成数据日报 prompt
 */
function buildDailyReportPrompt(keyword, todayData, yesterdayData) {
  return `你是AI店长，请生成今日的竞品监控日报。

监控关键词：${keyword}
今日数据：${JSON.stringify(todayData, null, 2)}
${yesterdayData ? `昨日数据：${JSON.stringify(yesterdayData, null, 2)}` : '（首次监控，无历史数据）'}

请生成简洁的日报，包含：

📊 **${keyword} 日报** — ${new Date().toLocaleDateString('zh-CN')}

1. **价格变动**：有无明显涨跌
2. **新品上架**：发现的新竞品
3. **热搜词变化**：关键词趋势
4. **值得关注**：任何异常或机会
5. **行动建议**：今天应该做什么

保持简洁，重点突出变化和行动项。如果没有明显变化，简单说"今日无重大变化"即可。`;
}

module.exports = {
  TREND_SOURCES,
  SEASONAL_CATEGORIES,
  buildSelectionPrompt,
  buildTrendPrompt,
  buildDailyReportPrompt
};
```

### scripts/utils.js

```javascript
#!/usr/bin/env node
/**
 * AI店长 - 工具函数
 * 封装搜索和数据提取的通用方法
 */

/**
 * 模拟 web_search（实际由 OpenClaw 的 web_search 工具执行）
 * 这里提供搜索查询的构建逻辑
 */
function buildSearchQueries(keyword, options = {}) {
  const queries = [];
  const platforms = options.platforms || ['taobao', 'pdd'];

  // 竞品搜索
  if (platforms.includes('taobao')) {
    queries.push({
      platform: 'taobao',
      query: `${keyword} site:taobao.com OR site:tmall.com 销量 价格`,
      purpose: '淘宝/天猫竞品'
    });
  }

  if (platforms.includes('pdd')) {
    queries.push({
      platform: 'pdd',
      query: `${keyword} 拼多多 热销 价格 销量`,
      purpose: '拼多多竞品'
    });
  }

  if (platforms.includes('alibaba')) {
    queries.push({
      platform: 'alibaba',
      query: `${keyword} site:1688.com 工厂 批发价`,
      purpose: '1688货源'
    });
  }

  if (platforms.includes('xiaohongshu')) {
    queries.push({
      platform: 'xiaohongshu',
      query: `${keyword} 小红书 种草 推荐 测评`,
      purpose: '小红书口碑'
    });
  }

  // 趋势搜索
  if (options.includeTrend) {
    queries.push({
      platform: 'trend',
      query: `${keyword} 2026 趋势 市场规模 增长`,
      purpose: '市场趋势'
    });
  }

  // 差评分析
  if (options.includeReviews) {
    queries.push({
      platform: 'reviews',
      query: `${keyword} 差评 缺点 问题 吐槽`,
      purpose: '差评痛点'
    });
  }

  return queries;
}

/**
 * 从搜索结果中提取价格信息
 */
function extractPrices(text) {
  if (!text) return [];
  const patterns = [
    /¥\s*([\d,]+\.?\d*)/g,
    /(\d+\.?\d*)\s*元/g,
    /价格[：:]\s*([\d,]+\.?\d*)/g,
    /售价[：:]\s*([\d,]+\.?\d*)/g
  ];

  const prices = new Set();
  for (const pattern of patterns) {
    let match;
    while ((match = pattern.exec(text)) !== null) {
      const price = parseFloat(match[1].replace(',', ''));
      if (price > 0 && price < 1000000) {
        prices.add(price);
      }
    }
  }

  return [...prices].sort((a, b) => a - b);
}

/**
 * 从文本中提取关键词频率
 */
function extractKeywords(texts, minLength = 2, topN = 20) {
  // 停用词
  const stopWords = new Set([
    '的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', '一个',
    '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好',
    '自己', '这', '他', '她', '它', '们', '那', '些', '什么', '怎么', '如何',
    '可以', '这个', '那个', '还是', '或者', '但是', '因为', '所以', '如果',
    '包邮', '正品', '新款', '热卖', '特价', '促销', '官方', '旗舰店'
  ]);

  const wordFreq = {};
  const combined = texts.join(' ');

  // 简单分词（按非中文字符分割 + 按2-4字滑窗）
  const segments = combined
    .replace(/[^\u4e00-\u9fa5a-zA-Z0-9]/g, ' ')
    .split(/\s+/)
    .filter(w => w.length >= minLength && !stopWords.has(w));

  segments.forEach(w => {
    wordFreq[w] = (wordFreq[w] || 0) + 1;
  });

  return Object.entries(wordFreq)
    .sort((a, b) => b[1] - a[1])
    .slice(0, topN)
    .map(([word, count]) => ({ word, count }));
}

/**
 * 格式化价格区间
 */
function formatPriceRange(prices) {
  if (!prices || prices.length === 0) return '暂无价格数据';
  if (prices.length === 1) return `¥${prices[0]}`;

  const min = prices[0];
  const max = prices[prices.length - 1];
  const median = prices[Math.floor(prices.length / 2)];

  return `¥${min} - ¥${max}（中位数 ¥${median}）`;
}

/**
 * 生成监控任务的 cron 配置建议
 */
function suggestCronSchedule(monitorType) {
  const schedules = {
    daily: {
      desc: '每天早上9点',
      cron: '0 9 * * *',
      tz: 'Asia/Shanghai'
    },
    twice_daily: {
      desc: '每天9点和18点',
      cron: '0 9,18 * * *',
      tz: 'Asia/Shanghai'
    },
    weekly: {
      desc: '每周一早上9点',
      cron: '0 9 * * 1',
      tz: 'Asia/Shanghai'
    },
    realtime: {
      desc: '每2小时',
      cron: '0 */2 * * *',
      tz: 'Asia/Shanghai'
    }
  };

  return schedules[monitorType] || schedules.daily;
}

module.exports = {
  buildSearchQueries,
  extractPrices,
  extractKeywords,
  formatPriceRange,
  suggestCronSchedule
};
```

