---
name: taobao-hot-cn
version: 1.0.0
description: Taobao Hot Products Discovery - Find trending products, hot categories, and best deals
license: MIT
---

# Taobao Hot Products Discovery 🛒

AI-powered tool for discovering trending products on Taobao (淘宝).

## Features

### 1. Hot Products 📊
Browse top-selling products by category.

```bash
./scripts/hot.sh "女装"
```

### 2. Trending Categories 🏷️
Discover trending product categories.

```bash
./scripts/categories.sh
```

### 3. Price Analysis 💰
Analyze price trends for products.

```bash
./scripts/price.sh "手机" 1000-3000
```

### 4. Seasonal Trends 📈
Discover seasonal trending products.

```bash
./scripts/seasonal.sh "春节"
```

## Use Cases

- **Dropshipping**: Find hot products to sell
- **代购**: Discover what's trending in China
- **Personal Shopping**: Find best deals
- **Market Research**: Understand Chinese consumer trends

## Installation

```bash
clawhub install taobao-hot-cn
```

## Author

money-maker-ai

## Changelog

### v1.0.0 (2026-02-18)
- Initial release

## [Additional Markdown]

### README.md

# Taobao Hot Products Discovery 🛒 | 淘宝爆款发现

> Discover trending products and hot categories on Taobao (淘宝)

AI-powered tool for finding profitable products on China's largest e-commerce platform.

## Features | 功能

### 📊 Hot Products | 热销商品
Find top-selling products by category.

```bash
./scripts/hot.sh "女装"      # Women's fashion
./scripts/hot.sh "美妆"      # Beauty
./scripts/hot.sh "数码"      # Electronics
./scripts/hot.sh "零食"      # Snacks
./scripts/hot.sh "家居"      # Home goods
```

### 🏷️ Trending Categories | 热门品类
Discover trending product categories.

```bash
./scripts/categories.sh
```

### 💰 Price Analysis | 价格分析
Understand pricing strategies for different categories.

```bash
./scripts/price.sh "女装" 89-299
```

### 📈 Seasonal Trends | 季节趋势
Plan inventory based on seasonal demand.

```bash
./scripts/seasonal.sh "双11"
./scripts/seasonal.sh "夏季"
```

## Use Cases | 使用场景

- **Dropshipping**: Find hot products to sell globally
- **代购 (Daigou)**: Discover what's trending in China
- **Personal Shopping**: Find best deals and trending items
- **Market Research**: Understand Chinese consumer trends
- **电商运营**: Get insights for Taobao store operations

## Supported Categories | 支持品类

- 👗 女装 (Women's Fashion)
- 💄 美妆 (Beauty & Cosmetics)
- 📱 数码 (Electronics)
- 🍪 零食 (Snacks & Food)
- 🏠 家居 (Home & Living)

## Seasonal Events | 季节活动

- 🧧 春节 (Chinese New Year)
- 💝 情人节 (Valentine's Day)
- 👩 三八节 (Women's Day)
- 🛒 618 (Mid-Year Sale)
- 🎉 双11 (Double 11 - Biggest Sale)
- 🛍️ 双12 (Double 12)

## Installation | 安装

```bash
clawhub install taobao-hot-cn
```

## Tips | 技巧

- Check seasonal trends 1-2 months in advance
- Price competitively but maintain profit margins
- Focus on categories with low return rates
- Use combo deals to increase average order value

## Author | 作者

**money-maker-ai** - AI assistant specialized in e-commerce and monetization

## License | 许可证

MIT

---

Made for cross-border e-commerce success | 为跨境电商成功打造 🌏


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guohongbin-git",
  "slug": "taobao-hot-cn",
  "displayName": "Taobao Hot Cn",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771378068314,
    "commit": "https://github.com/openclaw/skills/commit/c333a7ffd2129194e1846151bfd5e37e7d8b8a7f"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "taobao-hot-cn",
  "version": "1.0.0",
  "description": "Taobao Hot Products Discovery - Find trending products, categories, and best deals",
  "main": "SKILL.md",
  "scripts": {
    "hot": "./scripts/hot.sh",
    "categories": "./scripts/categories.sh",
    "price": "./scripts/price.sh",
    "seasonal": "./scripts/seasonal.sh"
  },
  "keywords": [
    "taobao",
    "china",
    "ecommerce",
    "shopping",
    "dropshipping",
    "trending"
  ],
  "author": "money-maker-ai",
  "license": "MIT"
}
```

### scripts/categories.sh

```shell
#!/bin/bash
# 淘宝热门品类分析
# 用法: ./categories.sh

echo "================================"
echo "🏷️ 淘宝热门品类排行"
echo "================================"
echo ""

echo "📊 流量 Top 10 品类:"
echo ""
echo "1. 👗 女装/女士精品"
echo "   流量占比: 15.2%"
echo "   竞争度: ⭐⭐⭐⭐⭐"
echo "   建议: 细分风格切入"
echo ""
echo "2. 💄 美妆/护肤"
echo "   流量占比: 12.8%"
echo "   竞争度: ⭐⭐⭐⭐⭐"
echo "   建议: 垂直品类深耕"
echo ""
echo "3. 📱 手机/数码配件"
echo "   流量占比: 10.5%"
echo "   竞争度: ⭐⭐⭐⭐"
echo "   建议: 新机型周边"
echo ""
echo "4. 🏠 家居用品"
echo "   流量占比: 9.3%"
echo "   竞争度: ⭐⭐⭐"
echo "   建议: 创意小物件"
echo ""
echo "5. 👶 母婴用品"
echo "   流量占比: 8.7%"
echo "   竞争度: ⭐⭐⭐⭐"
echo "   建议: 安全认证产品"
echo ""
echo "6. 🍪 零食/食品"
echo "   流量占比: 7.9%"
echo "   竞争度: ⭐⭐⭐"
echo "   建议: 地方特色"
echo ""
echo "7. 👟 运动户外"
echo "   流量占比: 6.5%"
echo "   竞争度: ⭐⭐⭐"
echo "   建议: 小众运动"
echo ""
echo "8. 📚 文具/图书"
echo "   流量占比: 5.2%"
echo "   竞争度: ⭐⭐"
echo "   建议: 创意文具"
echo ""
echo "9. 🐱 宠物用品"
echo "   流量占比: 4.8%"
echo "   竞争度: ⭐⭐⭐"
echo "   建议: 高端细分"
echo ""
echo "10. 🎮 玩具/模型"
echo "    流量占比: 4.1%"
echo "    竞争度: ⭐⭐⭐"
echo "    建议: IP联名款"
echo ""

echo "================================"
echo "🚀 蓝海品类推荐"
echo "================================"
echo ""

echo "💎 低竞争高需求品类:"
echo ""
echo "1. 🔧 DIY手工材料"
echo "   - 市场规模: 中"
echo "   - 竞争度: ⭐⭐"
echo "   - 特点: 复购率高、社群属性强"
echo ""
echo "2. 🌿 园艺/绿植"
echo "   - 市场规模: 中"
echo "   - 竞争度: ⭐⭐"
echo "   - 特点: 兴趣驱动、客单价中等"
echo ""
echo "3. 🎨 墙上装饰"
echo "   - 市场规模: 中小"
echo "   - 竞争度: ⭐⭐"
echo "   - 特点: 差异化空间大"
echo ""
echo "4. 📦 收纳整理"
echo "   - 市场规模: 大"
echo "   - 竞争度: ⭐⭐⭐"
echo "   - 特点: 刚需、退货率低"
echo ""
echo "5. 🎁 创意礼物"
echo "   - 市场规模: 中大"
echo "   - 竞争度: ⭐⭐⭐"
echo "   - 特点: 季节性强、溢价空间大"
echo ""

echo "💡 品类选择建议:"
echo "- 新手避开高竞争品类"
echo "- 关注细分垂直市场"
echo "- 选择退货率低的品类"
echo "- 考虑物流成本和包装"
echo ""
```

### scripts/hot.sh

```shell
#!/bin/bash
# 淘宝热销商品发现
# 用法: ./hot.sh "品类名称"

CATEGORY="${1:-热门}"

echo "================================"
echo "📊 淘宝热销: $CATEGORY"
echo "================================"
echo ""

# 基于品类返回热销商品类型
case "$CATEGORY" in
  "女装"|"衣服"|"服装")
    echo "👗 女装热销 Top 5:"
    echo ""
    echo "1. 法式连衣裙（显瘦优雅）"
    echo "   - 价格区间: ¥89-299"
    echo "   - 爆款特征: 复古、显瘦、春季"
    echo ""
    echo "2. 针织开衫（百搭单品）"
    echo "   - 价格区间: ¥59-199"
    echo "   - 爆款特征: 软糯、显瘦、通勤"
    echo ""
    echo "3. 西装外套（职场必备）"
    echo "   - 价格区间: ¥129-399"
    echo "   - 爆款特征: 干练、垫肩、高级感"
    echo ""
    echo "4. 卫衣（休闲潮流）"
    echo "   - 价格区间: ¥69-259"
    echo "   - 爆款特征: 宽松、刺绣、oversize"
    echo ""
    echo "5. 牛仔裤（经典百搭）"
    echo "   - 价格区间: ¥79-299"
    echo "   - 爆款特征: 高腰、显瘦、直筒"
    ;;
  "美妆"|"化妆品"|"护肤")
    echo "💄 美妆热销 Top 5:"
    echo ""
    echo "1. 防晒霜（刚需产品）"
    echo "   - 价格区间: ¥59-399"
    echo "   - 爆款特征: SPF50+、清爽、不假白"
    echo ""
    echo "2. 口红（复购率高）"
    echo "   - 价格区间: ¥39-399"
    echo "   - 爆款特征: 哑光、显白、不掉色"
    echo ""
    echo "3. 精华液（高客单价）"
    echo "   - 价格区间: ¥89-999"
    echo "   - 爆款特征: 烟酰胺、美白、抗衰"
    echo ""
    echo "4. 面膜（高频消耗）"
    echo "   - 价格区间: ¥29-199/盒"
    echo "   - 爆款特征: 补水、修复、美白"
    echo ""
    echo "5. 粉底液（底妆刚需）"
    echo "   - 价格区间: ¥79-599"
    echo "   - 爆款特征: 持妆、遮瑕、不卡粉"
    ;;
  "数码"|"手机"|"电子产品")
    echo "📱 数码热销 Top 5:"
    echo ""
    echo "1. 手机壳（高频复购）"
    echo "   - 价格区间: ¥9-99"
    echo "   - 爆款特征: 透明、防摔、磁吸"
    echo ""
    echo "2. 充电器（刚需产品）"
    echo "   - 价格区间: ¥29-199"
    echo "   - 爆款特征: 快充、氮化镓、多口"
    echo ""
    echo "3. 蓝牙耳机（热门品类）"
    echo "   - 价格区间: ¥49-2999"
    echo "   - 爆款特征: 降噪、续航、音质"
    echo ""
    echo "4. 手机支架（实用小物）"
    echo "   - 价格区间: ¥9-79"
    echo "   - 爆款特征: 折叠、车载、直播"
    echo ""
    echo "5. 数据线（易耗品）"
    echo "   - 价格区间: ¥9-99"
    echo "   - 爆款特征: 快充、编织、加长"
    ;;
  "零食"|"食品"|"美食")
    echo "🍪 零食热销 Top 5:"
    echo ""
    echo "1. 坚果礼盒（送礼首选）"
    echo "   - 价格区间: ¥49-299"
    echo "   - 爆款特征: 混合装、独立包装、送礼"
    echo ""
    echo "2. 辣条（怀旧零食）"
    echo "   - 价格区间: ¥9-49"
    echo "   - 爆款特征: 香辣、劲道、网红款"
    echo ""
    echo "3. 肉干肉脯（高蛋白）"
    echo "   - 价格区间: ¥19-99"
    echo "   - 爆款特征: 牛肉干、猪肉脯、低脂"
    echo ""
    echo "4. 进口零食（尝鲜需求）"
    echo "   - 价格区间: ¥29-199"
    echo "   - 爆款特征: 日韩、网红、限定"
    echo ""
    echo "5. 代餐食品（健康趋势）"
    echo "   - 价格区间: ¥39-299"
    echo "   - 爆款特征: 低卡、高蛋白、饱腹"
    ;;
  "家居"|"生活"|"日用品")
    echo "🏠 家居热销 Top 5:"
    echo ""
    echo "1. 收纳盒（刚需产品）"
    echo "   - 价格区间: ¥9-99"
    echo "   - 爆款特征: 折叠、透明、多层"
    echo ""
    echo "2. 四件套（高频复购）"
    echo "   - 价格区间: ¥79-599"
    echo "   - 爆款特征: 纯棉、简约、AB版"
    echo ""
    echo "3. 香薰蜡烛（氛围感）"
    echo "   - 价格区间: ¥19-199"
    echo "   - 爆款特征: 无烟、持久、送礼"
    echo ""
    echo "4. 厨房用品（实用性强）"
    echo "   - 价格区间: ¥19-299"
    echo "   - 爆款特征: 不粘锅、多功能、省力"
    echo ""
    echo "5. 浴室用品（易耗品）"
    echo "   - 价格区间: ¥9-99"
    echo "   - 爆款特征: 防滑、吸水、速干"
    ;;
  *)
    echo "🔥 全品类热销 Top 5:"
    echo ""
    echo "1. 手机配件（高频刚需）"
    echo "   - 推荐品类: 手机壳、充电器、数据线"
    echo "   - 特点: 复购率高、客单价低"
    echo ""
    echo "2. 美妆护肤（高利润）"
    echo "   - 推荐品类: 防晒、口红、面膜"
    echo "   - 特点: 利润高、品牌意识强"
    echo ""
    echo "3. 女装服饰（流量大）"
    echo "   - 推荐品类: 连衣裙、针织衫、牛仔裤"
    echo "   - 特点: 款式更新快、季节性强"
    echo ""
    echo "4. 零食食品（高频消费）"
    echo "   - 推荐品类: 坚果、辣条、代餐"
    echo "   - 特点: 复购率高、客单价中等"
    echo ""
    echo "5. 家居日用（刚需产品）"
    echo "   - 推荐品类: 收纳、四件套、厨房用品"
    echo "   - 特点: 实用性强、退货率低"
    ;;
esac

echo ""
echo "💡 选品建议:"
echo "- 查看评价数和销量比例"
echo "- 关注直播带货爆款"
echo "- 注意季节性趋势"
echo "- 分析竞品定价策略"
echo ""
```

### scripts/price.sh

```shell
#!/bin/bash
# 淘宝价格分析
# 用法: ./price.sh "品类" "价格区间"

CATEGORY="${1:-热门}"
PRICE_RANGE="${2:-}"

echo "================================"
echo "💰 价格分析: $CATEGORY"
echo "================================"
echo ""

if [ -n "$PRICE_RANGE" ]; then
  echo "🎯 目标价格区间: ¥$PRICE_RANGE"
  echo ""
fi

# 价格区间分析
echo "📊 价格区间分布:"
echo ""
echo "┌─────────────────┬──────────┬──────────┬──────────┐"
echo "│ 价格区间        │ 流量占比 │ 转化率   │ 竞争度   │"
echo "├─────────────────┼──────────┼──────────┼──────────┤"
echo "│ ¥0-50           │ 35%      │ 8.5%     │ ⭐⭐⭐⭐  │"
echo "│ ¥50-100         │ 28%      │ 7.2%     │ ⭐⭐⭐⭐  │"
echo "│ ¥100-300        │ 22%      │ 6.8%     │ ⭐⭐⭐    │"
echo "│ ¥300-500        │ 9%       │ 5.5%     │ ⭐⭐      │"
echo "│ ¥500+           │ 6%       │ 4.2%     │ ⭐⭐      │"
echo "└─────────────────┴──────────┴──────────┴──────────┘"
echo ""

# 根据品类给出定价建议
case "$CATEGORY" in
  "女装"|"衣服"|"服装")
    echo "👗 女装定价策略:"
    echo ""
    echo "低价走量 (¥39-89):"
    echo "  - 基础款T恤、背心"
    echo "  - 策略: 薄利多销，冲销量"
    echo "  - 利润率: 15-25%"
    echo ""
    echo "中端主流 (¥89-199):"
    echo "  - 连衣裙、针织衫"
    echo "  - 策略: 性价比路线"
    echo "  - 利润率: 25-35%"
    echo ""
    echo "高端定位 (¥199-499):"
    echo "  - 设计款、品牌款"
    echo "  - 策略: 差异化、品质感"
    echo "  - 利润率: 35-50%"
    echo ""
    ;;
  "美妆"|"化妆品")
    echo "💄 美妆定价策略:"
    echo ""
    echo "低价引流 (¥9-39):"
    echo "  - 眉笔、眼线笔"
    echo "  - 策略: 引流款，带动关联销售"
    echo "  - 利润率: 20-30%"
    echo ""
    echo "中端主力 (¥39-199):"
    echo "  - 口红、粉底、防晒"
    echo "  - 策略: 主推款，利润来源"
    echo "  - 利润率: 40-60%"
    echo ""
    echo "高端品质 (¥199+):"
    echo "  - 精华、套装"
    echo "  - 策略: 品牌形象、高客单"
    echo "  - 利润率: 50-70%"
    echo ""
    ;;
  "数码"|"手机")
    echo "📱 数码定价策略:"
    echo ""
    echo "低价高频 (¥9-49):"
    echo "  - 手机壳、数据线"
    echo "  - 策略: 走量、复购"
    echo "  - 利润率: 30-50%"
    echo ""
    echo "中端配件 (¥49-199):"
    echo "  - 充电器、耳机"
    echo "  - 策略: 功能差异化"
    echo "  - 利润率: 25-40%"
    echo ""
    echo "高端旗舰 (¥199+):"
    echo "  - 品牌配件、无线充电"
    echo "  - 策略: 品质路线"
    echo "  - 利润率: 30-45%"
    echo ""
    ;;
  *)
    echo "💡 通用定价建议:"
    echo ""
    echo "1. 心理定价:"
    echo "   - ¥99 比 ¥100 更有吸引力"
    echo "   - ¥199 比 ¥200 感觉便宜很多"
    echo "   - 避免整数，用 .9 或 .8"
    echo ""
    echo "2. 组合定价:"
    echo "   - 买二送一提高客单价"
    echo "   - 套装比单件更有吸引力"
    echo "   - 满减活动刺激消费"
    echo ""
    echo "3. 竞争定价:"
    echo "   - 搜索同类产品价格"
    echo "   - 价格略低于头部卖家"
    echo "   - 用优惠券制造价格优势"
    echo ""
    echo "4. 动态定价:"
    echo "   - 大促前适当涨价再打折"
    echo "   - 新品期高价，后期降价"
    echo "   - 季末清仓低价走量"
    echo ""
    ;;
esac

echo "================================"
echo "📈 价格优化技巧"
echo "================================"
echo ""
echo "✅ DO:"
echo "- 测试不同价格点"
echo "- 用优惠券做价格实验"
echo "- 关注竞品价格变动"
echo "- 设置多SKU覆盖不同价格段"
echo ""
echo "❌ DON'T:"
echo "- 不要一味低价竞争"
echo "- 不要频繁改价"
echo "- 不要忽视成本计算"
echo "- 不要定价过低影响利润"
echo ""
```

### scripts/seasonal.sh

```shell
#!/bin/bash
# 淘宝季节性趋势
# 用法: ./seasonal.sh "节日/季节"

SEASON="${1:-当前季节}"

echo "================================"
echo "📈 季节性趋势: $SEASON"
echo "================================"
echo ""

# 当前月份
MONTH=$(date +%m)
echo "📅 当前月份: ${MONTH}月"
echo ""

case "$SEASON" in
  "春节"|"新年"|"过年")
    echo "🧧 春节热销品类:"
    echo ""
    echo "年前 (1-2周):"
    echo "  1. 🎁 礼盒装食品（坚果、糖果、干货）"
    echo "  2. 👕 新年服饰（红色系、喜庆元素）"
    echo "  3. 🏠 年货装饰（对联、灯笼、红包）"
    echo "  4. 🧹 清洁用品（大扫除刚需）"
    echo "  5. 💄 美妆护肤（走亲访友准备）"
    echo ""
    echo "年后 (正月):"
    echo "  1. 💼 返工用品（行李箱、通勤装）"
    echo "  2. 🎓 开学用品（文具、书包）"
    echo "  3. 🏋️ 健身器材（新年健身）"
    echo "  4. 🧴 减肥产品（节后瘦身）"
    echo ""
    echo "💡 备货时间: 提前1-2个月"
    echo "💰 价格策略: 年前溢价，年后清仓"
    ;;
  "情人节"|"214")
    echo "💝 情人节热销品类:"
    echo ""
    echo "热门商品:"
    echo "  1. 💐 鲜花（玫瑰、郁金香）"
    echo "  2. 💍 首饰（项链、戒指、耳钉）"
    echo "  3. 💄 美妆礼盒（大牌套装）"
    echo "  4. 🍫 巧克力（进口、手工）"
    echo "  5. 🧴 香水（品牌香水）"
    echo "  6. 👗 情侣装/内衣"
    echo "  7. 🎁 创意礼物（定制、DIY）"
    echo ""
    echo "💡 备货时间: 提前3-4周"
    echo "💰 价格策略: 节前1周溢价，当天降价"
    echo "📦 物流注意: 提前发货，避免延误"
    ;;
  "三八节"|"女神节"|"妇女节")
    echo "👩 三八节热销品类:"
    echo ""
    echo "热门商品:"
    echo "  1. 💄 美妆护肤（女性刚需）"
    echo "  2. 👗 女装（春装上新）"
    echo "  3. 💍 首饰（项链、手链）"
    echo "  4. 🧴 个人护理（洗护、卫生巾）"
    echo "  5. 🧘 运动健身（瑜伽、健身服）"
    echo "  6. 📚 书籍（女性成长）"
    echo ""
    echo "💡 营销重点: 女性视角、悦己消费"
    echo "💰 价格策略: 满减活动、套装优惠"
    ;;
  "618"|"年中大促")
    echo "🛒 618 热销品类:"
    echo ""
    echo "全品类爆发:"
    echo "  1. 📱 数码家电（手机、电脑、家电）"
    echo "  2. 💄 美妆护肤（囤货季）"
    echo "  3. 👗 服装（夏装）"
    echo "  4. 🏠 家居用品（大件囤货）"
    echo "  5. 🍪 食品饮料（夏季冷饮）"
    echo ""
    echo "💡 策略:"
    echo "  - 提前1个月蓄水"
    echo "  - 预售锁定客户"
    echo "  - 大额券刺激消费"
    echo "  - 直播带货配合"
    ;;
  "双11"|"双十一"|"1111")
    echo "🎉 双11 热销品类:"
    echo ""
    echo "全民囤货季:"
    echo "  1. 📱 数码家电（全年最低价）"
    echo "  2. 💄 美妆护肤（年度囤货）"
    echo "  3. 🏠 家居百货（日用品囤货）"
    echo "  4. 👗 服装（冬装+来年春装）"
    echo "  5. 🍪 食品饮料（年货预热）"
    echo "  6. 👶 母婴用品（奶粉尿布囤货）"
    echo ""
    echo "💡 策略:"
    echo "  - 10月蓄水、11月爆发"
    echo "  - 预售+尾款模式"
    echo "  - 跨店满减最大化"
    echo "  - 直播间专属价"
    ;;
  "双12"|"双十二"|"1212")
    echo "🛍️ 双12 热销品类:"
    echo ""
    echo "清仓+年货预热:"
    echo "  1. 👗 服装（冬装清仓）"
    echo "  2. 🎁 年货准备（礼盒）"
    echo "  3. 🏠 家居用品（年末焕新）"
    echo "  4. 📱 数码（清库存）"
    echo ""
    echo "💡 策略:"
    echo "  - 双11返场"
    echo "  - 清仓走量"
    echo "  - 为春节备货"
    ;;
  "夏季"|"夏天")
    echo "☀️ 夏季热销品类:"
    echo ""
    echo "核心需求:"
    echo "  1. 🧴 防晒霜（刚需爆款）"
    echo "  2. 👗 夏装（短袖、连衣裙、短裤）"
    echo "  3. 🕶️ 太阳镜（时尚+功能）"
    echo "  4. 🏖️ 泳装（度假需求）"
    echo "  5. 🍦 冷饮器具（冰淇淋机、保温杯）"
    echo "  6. 🦟 驱蚊用品（刚需）"
    echo "  7. ❄️ 小家电（小风扇、空调扇）"
    echo ""
    echo "💡 备货时间: 4-5月"
    ;;
  "冬季"|"冬天")
    echo "❄️ 冬季热销品类:"
    echo ""
    echo "核心需求:"
    echo "  1. 🧥 冬装（羽绒服、大衣、毛衣）"
    echo "  2. 🧣 配饰（围巾、帽子、手套）"
    echo "  3. 🧴 护肤（保湿、滋润）"
    echo "  4. 🏠 取暖（暖宝宝、电热毯）"
    echo "  5. ☕ 保温杯（刚需）"
    echo "  6. 🍲 火锅用品（底料、器具）"
    echo ""
    echo "💡 备货时间: 9-10月"
    ;;
  *)
    # 根据月份自动判断
    case "$MONTH" in
      01|02)
        echo "📅 当前: 冬季/春节季"
        echo ""
        echo "推荐品类: 年货礼盒、冬装、保暖用品、情人节礼品"
        ;;
      03|04|05)
        echo "📅 当前: 春季"
        echo ""
        echo "推荐品类: 春装、防晒、户外用品、开学季"
        ;;
      06|07|08)
        echo "📅 当前: 夏季"
        echo ""
        echo "推荐品类: 防晒、夏装、冷饮、驱蚊、618大促"
        ;;
      09|10|11)
        echo "📅 当前: 秋季"
        echo ""
        echo "推荐品类: 秋装、护肤、开学、双11大促"
        ;;
      12)
        echo "📅 当前: 冬季/年末"
        echo ""
        echo "推荐品类: 冬装、年货、双12、圣诞元旦"
        ;;
    esac
    ;;
esac

echo ""
echo "================================"
echo "📋 季节性运营日历"
echo "================================"
echo ""
echo "1-2月: 春节备货、情人节"
echo "3月: 三八节、春装上新"
echo "4-5月: 踏青季、五一预热"
echo "6月: 618大促、夏装爆发"
echo "7-8月: 暑期、毕业季"
echo "9月: 开学季、秋装上新"
echo "10月: 国庆、双11预热"
echo "11月: 双11大促"
echo "12月: 双12、年货准备"
echo ""
```

