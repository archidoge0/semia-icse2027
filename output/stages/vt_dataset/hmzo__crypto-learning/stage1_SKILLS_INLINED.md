---
name: crypto-learning
description: 加密货币自学系统。每天早上9点自动推送学习内容；每次调用都必须产出小白友好、可直接学习的详细报告（不是只给标题），并通过 web_search 检索并整合最新资料。包含完整学习大纲（小白向、投资向、进阶投资三个阶段），支持进度跟踪、跳过与重置。
---

# Crypto Learning - 加密货币自学系统

## 目标

给 hmzo 提供“每天可直接学习”的加密货币课程推送：
- 解释清楚（小白能看懂）
- 内容完整（不是只有题目）
- 有最新资料整合（web_search 检索）
- 有可执行学习动作（自测/作业）

## 学习大纲位置

学习大纲在 `content.json`：
- 小白向（30天）
- 投资向（60天）
- 进阶投资（90天）

进度在 `progress.json`。

## 必须遵守的输出质量规则（硬约束）

每次输出学习报告都必须满足以下要求：

1. **禁止只输出题目或一句话摘要**。
2. **最少包含 6 个模块**（见下方固定模板）。
3. **正文长度不少于 450 字**（不含标题与分隔符）。
4. **术语必须解释**：首次出现术语（如 PoW、PoS、Gas、TVL）时，给一句“白话解释”。
5. **至少给 2 个生活类比或场景例子**，帮助理解抽象概念。
6. **至少给 3 条要点总结**（可背诵版本）。
7. **必须含 3 道自测题 + 标准答案**。
8. **最后给出次日预告**，并更新学习进度。

若 web_search 检索结果不足，仍要基于 `content.json` 产出完整报告，不得降级为短消息。

## 固定输出模板（每次都用）

按以下结构输出（允许微调措辞，但模块不可缺失）：

1. `📚 第 X 天学习内容`（阶段 / 主题 / 今日重点）
2. `📖 先讲人话版`（先用 3-6 句白话解释核心概念）
3. `🧱 系统化知识`（定义、原理、关键组成、常见误区）
4. `🌐 最新资料整合`（基于 web_search 的信息融合，不要贴生硬链接堆砌）
5. `🧠 例子与类比`（至少 2 个）
6. `✅ 今日小结`（至少 3 条可记忆要点）
7. `📝 3题自测（含答案）`
8. `🚀 明日预告 + 进度更新`

## 工作流程

### 1) 读取进度

读取 `progress.json`：
- `current_stage`
- `current_topic_index`
- `current_subtopic_index`
- `completed_subtopics`

### 2) 获取今日主题

根据进度从 `content.json` 取出：
- 阶段
- 主题
- 子主题
- 基础知识点

### 3) web_search 检索并整合

必须检索当日主题相关的最新内容，再进行融合输出。

检索建议：
- 中文关键词：`子主题 + 加密货币 + 入门/教程/原理`
- 英文关键词：`subtopic + crypto + beginner guide/explained`
- 优先权威来源：Binance Academy、CoinMarketCap Alexandria、Investopedia、Ethereum/Bitcoin 官方文档等

要求：
- 不照搬原文；用自己的结构重写
- 把多来源信息合并成统一叙事
- 说明“共识点”和“容易误解点”

### 4) 生成详细学习报告

严格使用“固定输出模板”，并满足“硬约束”。

### 5) 更新进度

完成后更新 `progress.json`：
- 标记当前子主题完成
- 指向下一个子主题
- 更新 `last_push_date`
- `total_days_completed +1`

## 用户命令

### 开始学习计划
按当前进度继续推送。

### 查看进度
显示：已完成天数、当前阶段/主题、已完成知识点。

### 跳过今天
记录跳过日期，不推进学习内容。

### 重置计划
清空进度并从第一个主题开始。

### 手动学习某个主题
支持临时学习指定主题；默认不改自动进度（除非用户明确要求）。

## 失败降级策略

- web_search 失败：改用 `content.json` + 已有常识生成完整详细版，不得只发标题。
- 信息冲突：优先通用共识，标注“不同平台口径可能不同”。
- 内容过深：自动加“白话翻译”段，确保小白可读。

## 风格要求

- 默认中文，语气亲切但不废话。
- 先白话后术语，先结论后展开。
- 以“能学会”为目标，不写成新闻快讯。
- 每次都要让用户“看完就有收获”。

## [Additional Markdown]

### README.md

# Crypto Learning Skill - 加密货币自学系统

## 功能说明

这个 skill 帮助你系统学习加密货币知识，每天早上 9 点自动推送学习内容。

## 学习大纲

### 阶段 1：小白向（30天）
- 什么是加密货币
- 区块链基础
- 钱包和密钥
- 交易所基础
- 安全第一

### 阶段 2：投资向（60天）
- 技术分析基础
- 基本面分析
- DeFi基础
- 风险管理
- 市场周期

### 阶段 3：进阶投资（90天）
- 期权与合约
- 链上数据分析
- 宏观经济影响
- 税务与合规
- 投资心理学

## 使用方法

### 自动学习（推荐）

每天早上 9 点会自动推送学习内容，无需手动操作。

### 手动命令

```bash
# 查看学习进度
python3 /home/hmzo/.openclaw/workspace/skills/crypto-learning/learn.py progress

# 获取今日学习内容
python3 /home/hmzo/.openclaw/workspace/skills/crypto-learning/learn.py today

# 跳过今天
python3 /home/hmzo/.openclaw/workspace/skills/crypto-learning/learn.py skip

# 重置学习计划
python3 /home/hmzo/.openclaw/workspace/skills/crypto-learning/learn.py reset

# 预览下一个主题
python3 /home/hmzo/.openclaw/workspace/skills/crypto-learning/learn.py next
```

## 工作原理

1. **读取进度**：从 `progress.json` 读取当前学习进度
2. **获取内容**：从 `content.json` 获取对应的学习内容
3. **搜索最新资料**：使用 browser 搜索该知识点的最新详细内容
4. **整合呈现**：将基础内容和搜索结果整合后呈现
5. **更新进度**：自动更新学习进度到下一个主题

## 定时任务

已设置每天早上 9 点（新加坡时间）自动推送：
- Cron 表达式：`0 9 * * *`
- 时区：Asia/Singapore

## 文件结构

```
crypto-learning/
├── SKILL.md          # Skill 定义文件
├── README.md         # 本文件
├── content.json      # 学习大纲（所有知识点）
├── progress.json     # 学习进度跟踪
└── learn.py          # 学习脚本
```

## 注意事项

- 每次学习都会通过 browser 搜索最新内容，确保信息的时效性
- 学习进度会自动保存，即使重启也不会丢失
- 可以随时跳过某天的学习
- 可以随时重置学习计划重新开始

## 开始学习

系统已经配置好定时任务，明天早上 9 点会自动推送第一个学习内容！

如果想立即查看当前学习内容，运行：
```bash
python3 /home/hmzo/.openclaw/workspace/skills/crypto-learning/learn.py today
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hmzo",
  "slug": "crypto-learning",
  "displayName": "Crypto Learning",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770977617970,
    "commit": "https://github.com/openclaw/skills/commit/7d7b76ca8237f2dab32680a2a84e12feac2fc77a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770818954786,
      "commit": "https://github.com/openclaw/skills/commit/a4d05170c04f842080fd87424c1dd1a7de4b144d"
    }
  ]
}
```

### content.json

```json
{
  "stages": {
    "beginner": {
      "name": "小白向",
      "description": "加密货币基础知识",
      "duration_days": 30,
      "topics": [
        {
          "id": "b1",
          "name": "什么是加密货币",
          "subtopics": [
            {
              "id": "b1-1",
              "title": "加密货币的定义",
              "content": "加密货币是一种使用密码学技术保护的数字货币，基于区块链技术，去中心化，不由任何政府或机构控制。"
            },
            {
              "id": "b1-2",
              "title": "为什么加密货币有价值",
              "content": "加密货币的价值来源于：1) 稀缺性（如比特币总量2100万枚）2) 技术创新（区块链）3) 市场需求 4) 去中心化特性"
            },
            {
              "id": "b1-3",
              "title": "主要加密货币介绍",
              "content": "BTC（比特币）：数字黄金，市值第一\nETH（以太坊）：智能合约平台\nUSDT/USDC：稳定币，与美元1:1挂钩"
            }
          ]
        },
        {
          "id": "b2",
          "name": "区块链基础",
          "subtopics": [
            {
              "id": "b2-1",
              "title": "什么是区块链",
              "content": "区块链是一个分布式账本，数据以区块形式存储，每个区块包含前一个区块的哈希值，形成不可篡改的链条。"
            },
            {
              "id": "b2-2",
              "title": "去中心化的意义",
              "content": "去中心化意味着没有中心服务器控制，数据分布在全球多个节点上，提高了安全性和抗审查能力。"
            },
            {
              "id": "b2-3",
              "title": "共识机制",
              "content": "PoW（工作量证明）：比特币使用，耗能但安全\nPoS（权益证明）：以太坊2.0使用，节能高效"
            }
          ]
        },
        {
          "id": "b3",
          "name": "钱包和密钥",
          "subtopics": [
            {
              "id": "b3-1",
              "title": "公钥和私钥",
              "content": "私钥：你的密码，绝对不能泄露\n公钥：你的地址，可以公开分享\n记住：谁掌握私钥，谁就拥有资产"
            },
            {
              "id": "b3-2",
              "title": "热钱包 vs 冷钱包",
              "content": "热钱包：联网，方便但风险高（如交易所钱包、MetaMask）\n冷钱包：离线，安全但不便（如Ledger、Trezor硬件钱包）"
            },
            {
              "id": "b3-3",
              "title": "助记词的重要性",
              "content": "助记词是12-24个单词，用于恢复钱包。必须手写备份，不要截图、不要存云端、不要告诉任何人！"
            }
          ]
        },
        {
          "id": "b4",
          "name": "交易所基础",
          "subtopics": [
            {
              "id": "b4-1",
              "title": "中心化交易所（CEX）",
              "content": "如Binance、OKX、Bybit\n优点：交易快、功能多、流动性好\n缺点：需KYC、资产不掌握在自己手中"
            },
            {
              "id": "b4-2",
              "title": "去中心化交易所（DEX）",
              "content": "如Uniswap、PancakeSwap\n优点：无需注册、资产自己掌控\n缺点：操作复杂、滑点风险"
            },
            {
              "id": "b4-3",
              "title": "KYC是什么",
              "content": "KYC（Know Your Customer）是实名认证，大多数中心化交易所都需要提交身份证照片。这是为了合规和防止洗钱。"
            }
          ]
        },
        {
          "id": "b5",
          "name": "安全第一",
          "subtopics": [
            {
              "id": "b5-1",
              "title": "常见诈骗类型",
              "content": "1) 庞假网站：仔细检查URL\n2) 假客服：官方不会主动联系你\n3) 空投诈骗：不要轻易连接钱包\n4) 高收益承诺：年化超过30%要警惕"
            },
            {
              "id": "b5-2",
              "title": "如何保护自己",
              "content": "1) 使用硬件钱包存储大额资产\n2) 启用2FA双重认证\n3) 不要点击不明链接\n4) 定期备份助记词\n5) 分散存储，不要把鸡蛋放在一个篮子里"
            },
            {
              "id": "b5-3",
              "title": "遇到问题怎么办",
              "content": "1) 立即断网（如果怀疑中毒）\n2) 转移资产到安全地址\n3) 联系交易所冻结账户\n4) 报警（如果金额较大）"
            }
          ]
        }
      ]
    },
    "investment": {
      "name": "投资向",
      "description": "加密货币投资策略与风险管理",
      "duration_days": 60,
      "topics": [
        {
          "id": "i1",
          "name": "技术分析基础",
          "subtopics": [
            {
              "id": "i1-1",
              "title": "K线图基础",
              "content": "K线由实体和影线组成：\n- 红色（绿色）：收盘价>开盘价（涨）\n- 绿色（红色）：收盘价<开盘价（跌）\n- 上影线：最高价\n- 下影线：最低价"
            },
            {
              "id": "i1-2",
              "title": "常用技术指标",
              "content": "MA（移动平均线）：判断趋势\nRSI（相对强弱指标）：判断超买超卖\nMACD：判断买卖时机\n成交量：验证趋势强弱"
            },
            {
              "id": "i1-3",
              "title": "支撑位和阻力位",
              "content": "支撑位：价格下跌时容易反弹的位置\n阻力位：价格上涨时容易回落的位置\n这些位置是重要的买入卖出参考点"
            }
          ]
        },
        {
          "id": "i2",
          "name": "基本面分析",
          "subtopics": [
            {
              "id": "i2-1",
              "title": "如何阅读白皮书",
              "content": "1) 项目解决了什么问题\n2) 技术方案是否可行\n3) 团队背景如何\n4) 代币经济模型\n5) 竞争对手分析"
            },
            {
              "id": "i2-2",
              "title": "评估项目价值",
              "content": "关键指标：\n- 市值和流通量\n- 日活跃用户数\n- 交易量\n- 开发者活跃度\n- 社区热度"
            },
            {
              "id": "i2-3",
              "title": "警惕空气币",
              "content": "空气币特征：\n- 没有实际应用\n- 白皮书模糊\n- 团队匿名\n- 过度营销\n- 只靠炒作上涨"
            }
          ]
        },
        {
          "id": "i3",
          "name": "DeFi基础",
          "subtopics": [
            {
              "id": "i3-1",
              "title": "什么是DeFi",
              "content": "DeFi（去中心化金融）是基于区块链的金融服务，无需中介。包括借贷、交易、保险等。"
            },
            {
              "id": "i3-2",
              "title": "流动性挖矿",
              "content": "向DeFi协议提供代币对，获得交易手续费奖励和代币奖励。风险：无常损失、智能合约风险。"
            },
            {
              "id": "i3-3",
              "title": "质押（Staking）",
              "content": "锁定代币以获得奖励，类似于银行存款利息。PoS链都需要质押来维护网络安全。"
            }
          ]
        },
        {
          "id": "i4",
          "name": "风险管理",
          "subtopics": [
            {
              "id": "i4-1",
              "title": "仓位管理",
              "content": "基本原则：\n- 不要All-in，保留现金\n- 单个币种不超过总资金的20%\n- 分批建仓，不要一次性买入\n- 设置止损止盈"
            },
            {
              "id": "i4-2",
              "title": "止损止盈的重要性",
              "content": "止损：限制亏损，保护本金\n止盈：锁定利润，避免贪婪\n建议：止损-10%~-15%，止盈+20%~+50%"
            },
            {
              "id": "i4-3",
              "title": "心理控制",
              "content": "FOMO（错失恐惧）：不要追高\nFUD（恐惧不确定）：不要恐慌性抛售\n保持理性，制定计划并执行"
            }
          ]
        },
        {
          "id": "i5",
          "name": "市场周期",
          "subtopics": [
            {
              "id": "i5-1",
              "title": "牛熊市特征",
              "content": "牛市：持续上涨，市场乐观，新手入场\n熊市：持续下跌，市场悲观，老手布局\n周期通常持续4年左右"
            },
            {
              "id": "i5-2",
              "title": "如何应对不同周期",
              "content": "牛市：适当止盈，不要贪婪\n熊市：逢低定投，积累筹码\n震荡市：观望或短线操作"
            },
            {
              "id": "i5-3",
              "title": "定投策略",
              "content": "定期定额买入，平摊成本。适合长期投资，避免择时困难。建议选择BTC或ETH等主流币。"
            }
          ]
        }
      ]
    },
    "advanced": {
      "name": "进阶投资",
      "description": "高级投资策略与工具",
      "duration_days": 90,
      "topics": [
        {
          "id": "a1",
          "name": "期权与合约",
          "subtopics": [
            {
              "id": "a1-1",
              "title": "合约交易基础",
              "content": "合约是可以加杠杆的交易工具，可以做多（看涨）或做空（看跌）。风险极高，新手不建议尝试。"
            },
            {
              "id": "a1-2",
              "title": "杠杆的风险",
              "content": "杠杆放大收益也放大亏损。10倍杠杆，价格下跌10%就会爆仓（归零）。新手不要超过2倍杠杆。"
            },
            {
              "id": "a1-3",
              "title": "期权入门",
              "content": "期权是购买在未来某个时间以特定价格买卖的权利。看涨期权（Call）和看跌期权（Put）。适合对冲风险。"
            }
          ]
        },
        {
          "id": "a2",
          "name": "链上数据分析",
          "subtopics": [
            {
              "id": "a2-1",
              "title": "什么是链上数据",
              "content": "链上数据是区块链上记录的真实交易数据，包括转账、合约交互等。比市场数据更真实。"
            },
            {
              "id": "a2-2",
              "title": "常用链上指标",
              "content": "活跃地址数：用户活跃度\n大额转账：鲸鱼动向\n交易所流入流出：买卖压力\nMVRV：估值是否合理"
            },
            {
              "id": "a2-3",
              "title": "链上分析工具",
              "content": "Glassnode：专业链上数据\nEtherscan：以太坊浏览器\nNansen：链上数据分析\nDune Analytics：自定义查询"
            }
          ]
        },
        {
          "id": "a3",
          "name": "宏观经济影响",
          "subtopics": [
            {
              "id": "a3-1",
              "title": "美联储政策",
                           "content": "加息：流动性收紧，利空加密货币\n降息：流动性宽松，利好加密货币\n关注FOMC会议和利率决议"
            },
            {
              "id": "a3-2",
              "title": "比特币与股市相关性",
              "content": "近年来比特币与美股（特别是纳斯达克）相关性增强。股市大跌时，加密货币通常也会下跌。"
            },
            {
              "id": "a3-3",
              "title": "通胀与避险",
              "content": "高通胀时期，比特币被视为数字黄金，具有抗通胀属性。但短期波动仍然很大。"
            }
          ]
        },
        {
          "id": "a4",
          "name": "税务与合规",
          "subtopics": [
            {
              "id": "a4-1",
              "title": "加密货币税务",
              "content": "大多数国家将加密货币收益视为资本利得，需要缴税。保留好交易记录，计算盈亏。"
            },
            {
              "id": "a4-2",
              "title": "如何报税",
              "content": "1) 导出交易所交易记录\n2) 计算每笔交易的盈亏\n3) 填写税务申报表\n4) 保留记录至少5年"
            },
            {
              "id": "a4-3",
              "title": "合规建议",
              "content": "1) 使用合规交易所\n2) 完成KYC认证\n3) 了解当地法规\n4) 如实申报收入\n5) 不要参与非法活动"
            }
          ]
        },
        {
          "id": "a5",
          "name": "投资心理学",
          "subtopics": [
            {
              "id": "a5-1",
              "title": "常见心理陷阱",
              "content": "确认偏误：只看支持自己观点的信息\n锚定效应：过度依赖某个价格\n损失厌恶：不愿止损，希望回本"
            },
            {
              "id": "a5-2",
              "title": "如何保持理性",
              "content": "1) 制定投资计划并坚持\n2) 记录投资决策和理由\n3) 定期复盘，总结经验\n4) 控制情绪，不要冲动交易"
            },
            {
              "id": "a5-3",
              "title": "长期投资心态",
              "content": "加密货币波动大，短期涨跌不重要。关注项目长期价值，相信区块链技术的未来。耐心是投资最重要的品质。"
            }
          ]
        }
      ]
    }
  }
}
```

### crypto_learning.py

```python
#!/usr/bin/env python3
"""
加密货币学习计划 - Crypto Learning Plan
为 hmzo 提供每日加密货币学习内容推送
"""

import json
import os
import sys
from datetime import datetime, date
from pathlib import Path

# 文件路径
SCRIPT_DIR = Path(__file__).parent
CONTENT_FILE = SCRIPT_DIR / "content.json"
PROGRESS_FILE = SCRIPT_DIR / "progress.json"


class CryptoLearning:
    def __init__(self):
        self.content = self._load_content()
        self.progress = self._load_progress()

    def _load_content(self):
        """加载学习内容"""
        with open(CONTENT_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _load_progress(self):
        """加载学习进度"""
        if not PROGRESS_FILE.exists():
            return self._init_progress()
        with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _save_progress(self):
        """保存学习进度"""
        with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.progress, f, ensure_ascii=False, indent=2)

    def _init_progress(self):
        """初始化进度"""
        return {
            "user_id": "hmzo",
            "started_at": None,
            "current_stage": "beginner",
            "current_topic_index": 0,
            "current_subtopic_index": 0,
            "completed_subtopics": [],
            "skipped_dates": [],
            "last_push_date": None,
            "total_days_completed": 0,
            "enabled": False
        }

    def start(self):
        """开始学习计划"""
        if self.progress["enabled"]:
            return "学习计划已经在进行中！使用 'status' 查看进度。"

        self.progress["enabled"] = True
        self.progress["started_at"] = datetime.now().isoformat()
        self.progress["last_push_date"] = date.today().isoformat()
        self._save_progress()

        return "🎉 加密货币学习计划已启动！明天早上9点将收到第一课。"

    def stop(self):
        """停止学习计划"""
        if not self.progress["enabled"]:
            return "学习计划未启动。"

        self.progress["enabled"] = False
        self._save_progress()
        return "⏸️ 学习计划已暂停。使用 'start' 重新开始。"

    def reset(self):
        """重置学习计划"""
        self.progress = self._init_progress()
        self._save_progress()
        return "🔄 学习计划已重置。使用 'start' 重新开始。"

    def skip_today(self):
        """跳过今天的学习"""
        if not self.progress["enabled"]:
            return "学习计划未启动。"

        today = date.today().isoformat()
        if today in self.progress["skipped_dates"]:
            return "今天已经跳过了。"

        self.progress["skipped_dates"].append(today)
        self._save_progress()
        return "⏭️ 已跳过今天的学习。"

    def get_status(self):
        """获取学习状态"""
        if not self.progress["started_at"]:
            return "📊 学习计划尚未开始。使用 'start' 开始学习。"

        stage = self.progress["current_stage"]
        stage_info = self.content["stages"][stage]
        topic_idx = self.progress["current_topic_index"]
        subtopic_idx = self.progress["current_subtopic_index"]

        if topic_idx < len(stage_info["topics"]):
            topic = stage_info["topics"][topic_idx]
            if subtopic_idx < len(topic["subtopics"]):
                subtopic = topic["subtopics"][subtopic_idx]
                current = f"{stage_info['name']} - {topic['name']} - {subtopic['title']}"
            else:
                current = f"{stage_info['name']} - {topic['name']}（已完成）"
        else:
            current = f"{stage_info['name']}（已完成）"

        status = f"""📊 学习进度

当前阶段：{stage_info['name']}
当前学习：{current}
已完成天数：{self.progress['total_days_completed']}
状态：{'进行中 🟢' if self.progress['enabled'] else '已暂停 🔴'}

使用 'next' 获取今日学习内容
使用 'start' 开始/继续
使用 'stop' 暂停
使用 'reset' 重置
"""
        return status

    def get_next_content(self):
        """获取下一个学习内容"""
        if not self.progress["enabled"]:
            return "学习计划未启动。使用 'start' 开始。"

        stage_key = self.progress["current_stage"]
        stage = self.content["stages"][stage_key]
        topic_idx = self.progress["current_topic_index"]
        subtopic_idx = self.progress["current_subtopic_index"]

        # 检查是否完成当前阶段
        if topic_idx >= len(stage["topics"]):
            # 进入下一阶段
            next_stage = self._get_next_stage(stage_key)
            if next_stage:
                self.progress["current_stage"] = next_stage
                self.progress["current_topic_index"] = 0
                self.progress["current_subtopic_index"] = 0
                return self.get_next_content()
            else:
                return "🎊 恭喜！你已经完成了所有学习内容！"

        topic = stage["topics"][topic_idx]

        # 检查是否完成当前主题
        if subtopic_idx >= len(topic["subtopics"]):
            # 进入下一个主题
            self.progress["current_topic_index"] += 1
            self.progress["current_subtopic_index"] = 0
            return self.get_next_content()

        subtopic = topic["subtopics"][subtopic_idx]

        # 更新进度
        self.progress["current_subtopic_index"] += 1
        self.progress["total_days_completed"] += 1
        self.progress["last_push_date"] = date.today().isoformat()
        self._save_progress()

        # 格式化消息
        message = f"""📚 加密货币学习计划 - 第 {self.progress['total_days_completed']} 天

【{stage['name']}】{topic['name']}
📖 {subtopic['title']}

{subtopic['content']}

---
💡 每天进步一点点，坚持就是胜利！
使用 'status' 查看进度
"""
        return message

    def _get_next_stage(self, current_stage):
        """获取下一个阶段"""
        stages_order = ["beginner", "investment", "advanced"]
        try:
            idx = stages_order.index(current_stage)
            if idx + 1 < len(stages_order):
                return stages_order[idx + 1]
        except ValueError:
            pass
        return None

    def get_all_content_summary(self):
        """获取所有内容概览"""
        summary = "📖 学习内容概览\n\n"

        for stage_key, stage in self.content["stages"].items():
            summary += f"【{stage['name']}】{stage['description']}（{stage['duration_days']}天）\n"
            for topic in stage["topics"]:
                summary += f"  • {topic['name']}\n"
                for subtopic in topic["subtopics"]:
                    summary += f"    - {subtopic['title']}\n"
            summary += "\n"

        total_days = sum(s["duration_days"] for s in self.content["stages"].values())
        summary += f"总计：{total_days} 天学习内容\n"

        return summary


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("使用方法:")
        print("  python crypto_learning.py start     - 开始学习计划")
        print("  python crypto_learning.py stop      - 停止学习计划")
        print("  python crypto_learning.py reset     - 重置学习计划")
        print("  python crypto_learning.py status    - 查看进度")
        print("  python crypto_learning.py next      - 获取今日学习内容")
        print("  python crypto_learning.py skip      - 跳过今天")
        print("  python crypto_learning.py summary   - 查看所有内容")
        return

    learning = CryptoLearning()
    command = sys.argv[1].lower()

    if command == "start":
        print(learning.start())
    elif command == "stop":
        print(learning.stop())
    elif command == "reset":
        print(learning.reset())
    elif command == "status":
        print(learning.get_status())
    elif command == "next":
        print(learning.get_next_content())
    elif command == "skip":
        print(learning.skip_today())
    elif command == "summary":
        print(learning.get_all_content_summary())
    else:
        print(f"未知命令: {command}")
        print("使用 'python crypto_learning.py' 查看帮助")


if __name__ == "__main__":
    main()
```

### learn.py

```python
#!/usr/bin/env python3
"""
Crypto Learning Script
加密货币学习脚本
"""

import json
import os
import sys
from datetime import datetime, timedelta

# 路径配置
SKILL_DIR = os.path.dirname(os.path.abspath(__file__))
CONTENT_FILE = os.path.join(SKILL_DIR, "content.json")
PROGRESS_FILE = os.path.join(SKILL_DIR, "progress.json")


def load_json(filepath):
    """加载 JSON 文件"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ 文件不存在: {filepath}")
        return None
    except json.JSONDecodeError as e:
        print(f"❌ JSON 解析错误: {e}")
        return None


def save_json(filepath, data):
    """保存 JSON 文件"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"❌ 保存文件失败: {e}")
        return False


def get_current_learning_content():
    """获取当前学习内容"""
    content = load_json(CONTENT_FILE)
    progress = load_json(PROGRESS_FILE)

    if not content or not progress:
        return None

    stage = content['stages'][progress['current_stage']]
    topic = stage['topics'][progress['current_topic_index']]
    subtopic = topic['subtopics'][progress['current_subtopic_index']]

    return {
        'stage_name': stage['name'],
        'topic_name': topic['name'],
        'subtopic_title': subtopic['title'],
        'subtopic_content': subtopic['content'],
        'subtopic_id': subtopic['id']
    }


def update_progress():
    """更新学习进度"""
    progress = load_json(PROGRESS_FILE)
    content = load_json(CONTENT_FILE)

    if not progress or not content:
        return False

    # 记录当前完成的子主题
    stage = content['stages'][progress['current_stage']]
    topic = stage['topics'][progress['current_topic_index']]
    subtopic = topic['subtopics'][progress['current_subtopic_index']]

    if subtopic['id'] not in progress['completed_subtopics']:
        progress['completed_subtopics'].append(subtopic['id'])

    # 移动到下一个子主题
    progress['current_subtopic_index'] += 1

    # 如果当前主题的子主题都学完了，移动到下一个主题
    if progress['current_subtopic_index'] >= len(topic['subtopics']):
        progress['current_subtopic_index'] = 0
        progress['current_topic_index'] += 1

        # 如果当前阶段的主题都学完了，移动到下一个阶段
        if progress['current_topic_index'] >= len(stage['topics']):
            progress['current_topic_index'] = 0
            stages = list(content['stages'].keys())
            current_index = stages.index(progress['current_stage'])

            if current_index < len(stages) - 1:
                progress['current_stage'] = stages[current_index + 1]
            else:
                # 所有阶段都学完了
                progress['enabled'] = False
                print("🎉 恭喜！你已经完成了所有学习内容！")
                return True

    # 更新其他信息
    progress['last_push_date'] = datetime.now().strftime('%Y-%m-%d')
    progress['total_days_completed'] += 1

    return save_json(PROGRESS_FILE, progress)


def get_next_topic_preview():
    """获取下一个学习主题预览"""
    progress = load_json(PROGRESS_FILE)
    content = load_json(CONTENT_FILE)

    if not progress or not content:
        return None

    stage = content['stages'][progress['current_stage']]
    topic = stage['topics'][progress['current_topic_index']]
    next_subtopic_idx = progress['current_subtopic_index']

    # 如果当前主题的子主题都学完了，预览下一个主题
    if next_subtopic_idx >= len(topic['subtopics']):
        next_subtopictopic_idx = 0
        next_topic_idx = progress['current_topic_index'] + 1

        if next_topic_idx >= len(stage['topics']):
            next_topic_idx = 0
            stages = list(content['stages'].keys())
            current_index = stages.index(progress['current_stage'])

            if current_index < len(stages) - 1:
                next_stage = content['stages'][stages[current_index + 1]]
                next_topic = next_stage['topics'][0]
                next_subtopic = next_topic['subtopics'][0]
                return f"{next_stage['name']} - {next_topic['name']} - {next_subtopic['title']}"
            else:
                return "学习计划已完成！"
        else:
            next_topic = stage['topics'][next_topic_idx]
            next_subtopic = next_topic['subtopics'][0]
            return f"{stage['name']} - {next_topic['name']} - {next_subtopic['title']}"
    else:
        next_subtopic = topic['subtopics'][next_subtopic_idx]
        return f"{stage['name']} - {topic['name']} - {next_subtopic['title']}"


def show_progress():
    """显示学习进度"""
    progress = load_json(PROGRESS_FILE)
    content = load_json(CONTENT_FILE)

    if not progress or not content:
        return

    print("\n📊 学习进度")
    print("=" * 50)
    print(f"用户: {progress['user_id']}")
    print(f"开始时间: {progress['started_at'][:10]}")
    print(f"已完成天数: {progress['total_days_completed']}")
    print(f"最后学习: {progress['last_push_date']}")
    print(f"状态: {'✅ 进行中' if progress['enabled'] else '⏸️ 已暂停'}")

    stage = content['stages'][progress['current_stage']]
    topic = stage['topics'][progress['current_topic_index']]
    subtopic = topic['subtopics'][progress['current_subtopic_index']]

    print(f"\n当前位置:")
    print(f"  阶段: {stage['name']}")
    print(f"  主题: {topic['name']}")
    print(f"  今日: {subtopic['title']}")

    print(f"\n已完成知识点: {len(progress['completed_subtopics'])} 个")
    print("=" * 50)


def skip_today():
    """跳过今天的学习"""
    progress = load_json(PROGRESS_FILE)
    if not progress:
        return False

    today = datetime.now().strftime('%Y-%m-%d')
    if today not in progress['skipped_dates']:
        progress['skipped_dates'].append(today)

    return save_json(PROGRESS_FILE, progress)


def reset_progress():
    """重置学习进度"""
    content = load_json(CONTENT_FILE)
    if not content:
        return False

    progress = {
        "user_id": "hmzo",
        "started_at": datetime.now().isoformat(),
        "current_stage": "beginner",
        "current_topic_index": 0,
        "current_subtopic_index": 0,
        "completed_subtopics": [],
        "skipped_dates": [],
        "last_push_date": None,
        "total_days_completed": 0,
        "enabled": True
    }

    return save_json(PROGRESS_FILE, progress)


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("用法:")
        print("  python3 learn.py today      - 获取今日学习内容")
        print("  python3 learn.py progress   - 查看学习进度")
        print("  python3 learn.py skip       - 跳过今天")
        print("  python3 learn.py reset      - 重置计划")
        print("  python3 learn.py next       - 预览下一个主题")
        return

    command = sys.argv[1]

    if command == "today":
        learning_content = get_current_learning_content()
        if learning_content:
            print(json.dumps(learning_content, ensure_ascii=False, indent=2))
        else:
            print("❌ 无法获取学习内容")

    elif command == "progress":
        show_progress()

    elif command == "skip":
        if skip_today():
            print("✅ 已跳过今天的学习")
        else:
            print("❌ 跳过失败")

    elif command == "reset":
        if reset_progress():
            print("✅ 学习计划已重置")
        else:
            print("❌ 重置失败")

    elif command == "next":
        next_topic = get_next_topic_preview()
        print(f"下一个主题: {next_topic}")

    elif command == "update":
        if update_progress():
            print("✅ 进度已更新")
        else:
            print("❌ 更新失败")

    else:
        print(f"❌ 未知命令: {command}")


if __name__ == "__main__":
    main()
```

### progress.json

```json
{
  "user_id": "hmzo",
  "started_at": "2026-02-11T20:56:03.828478",
  "current_stage": "beginner",
  "current_topic_index": 1,
  "current_subtopic_index": 2,
  "completed_subtopics": [
    "b1-1",
    "b1-2",
    "b1-3",
    "b2-1",
    "b2-2"
  ],
  "skipped_dates": [],
  "last_push_date": "2026-02-13",
  "total_days_completed": 5,
  "enabled": true
}
```

### schedule.sh

```shell
#!/bin/bash
# 加密货币学习计划 - 每日推送脚本
# 通过 OpenClaw cron 每天早上9点执行

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# 获取今日学习内容
CONTENT=$(python3 crypto_learning.py next)

# 发送到 Telegram（使用 OpenClaw message 工具）
# 注意：这里需要根据实际配置调整 channel 和 target
# 假设通过 OpenClaw 的 message 工具发送

# 方式1：如果通过 cron 的 agentTurn 发送系统事件
echo "$CONTENT" > /tmp/crypto-learning-today.txt

# 方式2：直接调用 openclaw 命令发送（如果支持）
# openclaw message send --channel telegram --to 8550833012 --message "$CONTENT"

# 输出内容（用于调试）
echo "$CONTENT"
```

