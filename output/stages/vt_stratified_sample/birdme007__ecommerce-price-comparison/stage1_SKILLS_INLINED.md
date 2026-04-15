---
name: 电商价格比较
description: 从京东、淘宝、天猫、拼多多等中国电商平台抓取商品价格并进行比较分析。当用户需要比较不同电商平台的商品价格、寻找最佳性价比、或监控商品价格变化时使用。支持关键词搜索、商品链接分析、价格历史追踪和购买建议。
---

# 电商价格比较技能

本技能帮助用户在中国主流电商平台（京东、淘宝、天猫、拼多多）之间进行商品价格比较，找出最佳购买方案。

## 快速开始

### 基本使用方式

1. **提供商品信息**：可以给商品链接或商品名称
2. **执行价格比较**：技能会自动搜索各平台的价格
3. **查看分析结果**：获得价格对比和购买建议

### 示例命令

```
# 通过商品名称搜索
比较"iPhone 15"在各平台的价格

# 通过商品链接分析
分析这个京东链接的价格：https://item.jd.com/123456.html

# 多商品比较
比较"小米手机"和"华为手机"的价格差异
```

## 核心功能

### 1. 价格抓取
- **京东**：支持自营和第三方商家
- **淘宝**：支持普通店铺和天猫店铺
- **天猫**：支持品牌官方店
- **拼多多**：支持百亿补贴和普通商品

### 2. 数据对比维度
- **价格**：商品售价、优惠价、券后价
- **运费**：包邮条件、运费金额
- **促销**：满减、折扣、赠品
- **评价**：评分、评价数量
- **店铺**：店铺评分、信誉等级

### 3. 分析算法
- **价格排序**：从低到高排列
- **性价比计算**：结合价格、评价、店铺信誉
- **风险评估**：识别价格异常或可疑商品
- **推荐方案**：给出最佳购买建议

## 技术实现

### 抓取策略

由于电商平台的防爬机制，采用混合策略：

1. **浏览器自动化**：使用Playwright进行动态页面渲染
2. **API调用**：使用平台官方API（如可用）
3. **数据缓存**：减少重复请求，提高效率

### 脚本说明

详见 [scripts/README.md](scripts/README.md) 了解各平台抓取脚本的详细说明。

## 使用场景

### 场景1：日常购物比较
用户想购买某个商品，需要知道哪个平台最便宜。

### 场景2：价格监控
用户想监控某个商品的价格变化，等待最佳购买时机。

### 场景3：批量采购
用户需要批量采购商品，需要比较不同供应商的价格。

### 场景4：市场调研
用户需要了解某个品类在各平台的价格分布。

## 注意事项

1. **价格实时性**：电商价格变化频繁，结果仅供参考
2. **库存状态**：低价商品可能缺货或限购
3. **地区差异**：价格可能因用户地区不同而变化
4. **账号差异**：不同账号可能看到不同价格（如会员价）

## 高级功能

### 价格历史追踪
使用 `scripts/price_history.py` 可以追踪商品价格变化趋势。

### 批量比较
使用 `scripts/batch_compare.py` 可以同时比较多个商品。

### 自定义权重
在 `references/comparison_logic.md` 中可以自定义价格比较的权重设置。

## 故障排除

### 常见问题

1. **抓取失败**：平台防爬机制更新，需要更新脚本
2. **价格不一致**：不同时间、不同账号看到的价格可能不同
3. **商品匹配错误**：不同平台的商品规格可能不完全相同

### 解决方案

1. 检查网络连接和代理设置
2. 尝试使用不同的用户代理
3. 手动验证商品链接是否有效

## 相关资源

- [平台API文档](references/platform_apis.md) - 各电商平台的API信息
- [比较逻辑说明](references/comparison_logic.md) - 价格比较算法详解
- [报告模板](assets/template_report.md) - 分析报告模板

## [Additional Markdown]

### assets/template_report.md

# 电商价格比较报告

**报告生成时间**: {{timestamp}}  
**查询商品**: {{product_name}}  
**搜索关键词**: {{search_keyword}}

---

## 执行摘要

**最佳选择**: {{best_choice.platform}}  
**推荐价格**: ¥{{best_choice.price}}  
**节省金额**: ¥{{savings}} (相比最高价)  
**综合评分**: {{best_choice.score}}/100

**购买建议**: {{best_choice.recommendation}}

---

## 平台对比详情

### 价格对比表

| 平台 | 价格 | 优惠后价 | 运费 | 总成本 | 评分 | 店铺 | 推荐等级 |
|------|------|----------|------|--------|------|------|----------|
{% for item in results %}
| {{item.platform}} | ¥{{item.price}} | ¥{{item.discounted_price}} | ¥{{item.shipping}} | ¥{{item.total_cost}} | {{item.rating}} | {{item.shop}} | {{item.recommendation_level}} |
{% endfor %}

### 价格趋势图

```
价格对比图（从低到高）：
拼多多  ████████████████████████ ¥5499
淘宝    ████████████████████ ¥5699
天猫    ██████████████████ ¥5799
京东    ████████████████ ¥5999
```

---

## 详细分析

### 1. 京东分析
- **价格**: ¥{{jd.price}}
- **优势**: {{jd.advantages}}
- **劣势**: {{jd.disadvantages}}
- **适合人群**: {{jd.target_audience}}

### 2. 淘宝分析
- **价格**: ¥{{taobao.price}}
- **优势**: {{taobao.advantages}}
- **劣势**: {{taobao.disadvantages}}
- **适合人群**: {{taobao.target_audience}}

### 3. 天猫分析
- **价格**: ¥{{tmall.price}}
- **优势**: {{tmall.advantages}}
- **劣势**: {{tmall.disadvantages}}
- **适合人群**: {{tmall.target_audience}}

### 4. 拼多多分析
- **价格**: ¥{{pdd.price}}
- **优势**: {{pdd.advantages}}
- **劣势**: {{pdd.disadvantages}}
- **适合人群**: {{pdd.target_audience}}

---

## 维度评分

### 各平台维度得分

| 维度 | 京东 | 淘宝 | 天猫 | 拼多多 | 权重 |
|------|------|------|------|--------|------|
| 价格 | {{jd.price_score}} | {{taobao.price_score}} | {{tmall.price_score}} | {{pdd.price_score}} | 40% |
| 成本 | {{jd.cost_score}} | {{taobao.cost_score}} | {{tmall.cost_score}} | {{pdd.cost_score}} | 20% |
| 信誉 | {{jd.reputation_score}} | {{taobao.reputation_score}} | {{tmall.reputation_score}} | {{pdd.reputation_score}} | 25% |
| 服务 | {{jd.service_score}} | {{taobao.service_score}} | {{tmall.service_score}} | {{pdd.service_score}} | 15% |
| **综合** | **{{jd.total_score}}** | **{{taobao.total_score}}** | **{{tmall.total_score}}** | **{{pdd.total_score}}** | **100%** |

### 评分说明
- **90-100分**: 优秀，强烈推荐
- **80-89分**: 良好，推荐购买
- **70-79分**: 中等，可考虑
- **60-69分**: 一般，需要谨慎
- **低于60分**: 不推荐

---

## 购买建议

### 按需求推荐

#### 追求性价比
**推荐平台**: {{best_for_value.platform}}  
**理由**: {{best_for_value.reason}}  
**预计节省**: ¥{{best_for_value.savings}}

#### 追求正品保障
**推荐平台**: {{best_for_authenticity.platform}}  
**理由**: {{best_for_authenticity.reason}}  
**额外保障**: {{best_for_authenticity.guarantee}}

#### 追求快速收货
**推荐平台**: {{best_for_speed.platform}}  
**理由**: {{best_for_speed.reason}}  
**预计到货**: {{best_for_speed.delivery_time}}

#### 追求售后服务
**推荐平台**: {{best_for_service.platform}}  
**理由**: {{best_for_service.reason}}  
**服务特点**: {{best_for_service.service_features}}

---

## 风险提示

### 注意事项
1. **价格波动**: 电商价格变化频繁，本报告价格仅供参考
2. **库存状态**: 低价商品可能库存有限或需要抢购
3. **地区差异**: 价格和运费可能因收货地区不同而变化
4. **账号差异**: 不同账号可能享受不同优惠（如会员价）

### 防骗提醒
1. **异常低价**: 价格远低于市场价需谨慎，可能是翻新机或假货
2. **新店铺**: 评价数量过少的新店铺需要更多验证
3. **支付安全**: 建议使用平台担保交易，避免直接转账

---

## 历史价格趋势

### 近期价格变化
```
近30天价格趋势：
京东:  5999 → 5899 → 5999 (平稳)
淘宝:  5799 → 5699 → 5699 (小幅下降)
天猫:  5899 → 5799 → 5799 (小幅下降)
拼多多: 5599 → 5499 → 5499 (下降)
```

### 购买时机建议
- **当前时机**: {{timing_advice.current}}
- **未来预测**: {{timing_advice.future}}
- **最佳购买时间**: {{timing_advice.best_time}}

---

## 数据来源与更新

### 数据抓取时间
- 京东: {{data_times.jd}}
- 淘宝: {{data_times.taobao}}
- 天猫: {{data_times.tmall}}
- 拼多多: {{data_times.pdd}}

### 下次更新建议
建议 {{next_update_time}} 后重新查询，获取最新价格信息。

---

## 附录

### 查询参数
- 搜索关键词: {{search_keyword}}
- 查询时间: {{query_time}}
- 地区设置: {{region}}
- 过滤条件: {{filters}}

### 技术信息
- 数据抓取方式: {{crawler_method}}
- 价格更新频率: {{update_frequency}}
- 报告版本: {{report_version}}

---

**免责声明**: 本报告仅供参考，不构成购买建议。实际购买时请以电商平台实时信息为准。价格可能因促销活动、库存状态等因素随时变化。

### references/comparison_logic.md

# 价格比较逻辑

本文档详细说明电商价格比较的算法和逻辑。

## 比较维度

### 1. 价格维度（权重：40%）
- **商品售价**：当前显示价格
- **优惠后价格**：使用优惠券、满减后的实际支付价格
- **历史价格**：与历史价格对比，判断是否处于低位
- **平台补贴**：百亿补贴、平台优惠等

### 2. 成本维度（权重：20%）
- **运费**：是否包邮，运费金额
- **税费**：需要缴纳的税费
- **其他费用**：安装费、服务费等

### 3. 信誉维度（权重：25%）
- **店铺评分**：店铺综合评分
- **商品评价**：商品好评率
- **评价数量**：评价基数，数量越多越可信
- **店铺类型**：官方旗舰店 > 品牌专卖店 > 普通店铺

### 4. 服务维度（权重：15%）
- **发货速度**：预计发货时间
- **售后服务**：退换货政策、保修期限
- **客服质量**：客服响应速度和服务态度

## 评分算法

### 综合得分计算
```
综合得分 = 价格得分 × 40% + 成本得分 × 20% + 信誉得分 × 25% + 服务得分 × 15%
```

### 各维度得分计算

#### 价格得分（0-100分）
```
价格得分 = 100 × (最低价格 / 当前价格)
```
- 最低价格：所有平台中该商品的最低价格
- 当前价格：该平台该商品的当前价格

#### 成本得分（0-100分）
```
成本得分 = 100 × (1 - 额外成本比例)
额外成本比例 = 额外成本 / 商品价格
额外成本 = 运费 + 税费 + 其他费用
```

#### 信誉得分（0-100分）
```
信誉得分 = 店铺评分 × 20 + 商品评价 × 30 + 店铺类型系数 × 50
店铺类型系数：官方旗舰店=1.0，品牌专卖店=0.8，普通店铺=0.6
```

#### 服务得分（0-100分）
```
服务得分 = 发货速度得分 × 40 + 售后服务得分 × 40 + 客服质量得分 × 20
```

## 推荐逻辑

### 推荐等级
1. **强烈推荐**（得分 ≥ 85）：价格优势明显，信誉良好
2. **推荐**（得分 70-84）：性价比高，无明显短板
3. **一般**（得分 60-69）：价格适中，可考虑
4. **不推荐**（得分 < 60）：价格偏高或信誉较差

### 特殊情况处理

#### 价格异常低
- 检查是否为二手、翻新、展示机
- 检查是否有隐藏条件（如需要拼团）
- 检查店铺信誉，防止诈骗

#### 评价数量过少
- 新店铺或新商品需要谨慎
- 结合店铺整体信誉判断
- 建议等待更多评价

#### 平台差异
- 京东：正品保障好，物流快
- 淘宝：商品丰富，价格灵活
- 天猫：品牌官方，质量有保障
- 拼多多：价格优势明显，注意辨别

## 高级分析

### 价格趋势分析
```python
def analyze_price_trend(prices):
    """
    分析价格趋势
    prices: 历史价格列表，按时间排序
    返回：趋势（上涨/下跌/平稳），幅度，建议
    """
    if len(prices) < 2:
        return "数据不足", 0, "需要更多价格数据"
    
    latest = prices[-1]
    previous = prices[-2] if len(prices) >= 2 else latest
    change = ((latest - previous) / previous) * 100
    
    if change < -5:
        return "下跌", change, "价格下降，适合购买"
    elif change > 5:
        return "上涨", change, "价格上涨，建议观望"
    else:
        return "平稳", change, "价格稳定，可随时购买"
```

### 性价比分析
```python
def calculate_value_score(price, rating, features):
    """
    计算性价比得分
    price: 价格
    rating: 评分
    features: 功能特性列表
    返回：性价比得分（0-100）
    """
    # 基础价格得分
    price_score = max(0, 100 - (price / 1000) * 10)
    
    # 评分转换
    rating_score = rating * 20  # 5分制转100分制
    
    # 特性加分
    feature_bonus = len(features) * 5
    
    # 综合计算
    value_score = price_score * 0.4 + rating_score * 0.4 + feature_bonus * 0.2
    
    return min(100, value_score)
```

## 自定义配置

### 权重调整
用户可以根据自己的偏好调整各维度权重：

```json
{
  "price_weight": 0.4,
  "cost_weight": 0.2,
  "reputation_weight": 0.25,
  "service_weight": 0.15,
  "min_rating_threshold": 4.0,
  "min_review_count": 100
}
```

### 过滤条件
- **价格范围**：设置可接受的价格区间
- **店铺类型**：只显示特定类型的店铺
- **发货地区**：指定发货地区
- **评价要求**：最低评分和评价数量

## 输出格式

### 简要报告
```
商品：iPhone 15 128GB
搜索时间：2024-01-01 12:00:00

平台对比：
1. 京东 - ¥5999 (推荐) ★★★★☆
   优点：官方正品，物流快
   缺点：价格稍高

2. 拼多多 - ¥5499 (强烈推荐) ★★★★★
   优点：价格最低，百亿补贴
   缺点：发货稍慢

3. 天猫 - ¥5799 (推荐) ★★★★☆
   优点：品牌官方，质量保障
   缺点：价格中等

最佳选择：拼多多，节省¥500
建议：如果追求性价比，选择拼多多；如果看重正品保障，选择京东。
```

### 详细报告
包含价格历史图表、各维度详细评分、店铺信息对比等。

## 更新日志

### 算法优化
- 2024.01.01：初始版本
- 2024.01.15：增加价格趋势分析
- 2024.02.01：优化信誉评分算法

### 平台适配
- 定期更新各平台抓取规则
- 根据平台特点调整权重
- 优化反爬策略

### references/platform_apis.md

# 电商平台API文档

本文档记录各电商平台的API接口、抓取策略和注意事项。

## 京东 (JD.com)

### 官方API
- **搜索API**: `https://so.m.jd.com/ware/search.action`
- **商品详情API**: `https://item.m.jd.com/product/{sku_id}.html`
- **价格API**: `https://p.3.cn/prices/mgets`

### 抓取策略
1. **移动端页面**：使用移动端API，限制较少
2. **SKU识别**：通过商品URL提取SKU ID
3. **价格获取**：调用价格API获取实时价格

### 注意事项
- 需要处理登录状态获取会员价
- 自营和第三方商品价格获取方式不同
- 注意地区库存和价格差异

## 淘宝/天猫 (Taobao/Tmall)

### 官方API
- **搜索API**: `https://s.taobao.com/search`
- **商品详情API**: `https://detail.tmall.com/item.htm`
- **价格API**: 通常需要解析页面数据

### 抓取策略
1. **页面解析**：使用浏览器自动化获取完整页面
2. **数据提取**：从页面中提取价格、评价等信息
3. **反爬应对**：需要处理淘宝的强反爬机制

### 注意事项
- 淘宝的反爬非常严格，需要频繁更换IP
- 天猫商品通常有更稳定的数据结构
- 注意区分普通店铺和品牌官方店

## 拼多多 (Pinduoduo)

### 官方API
- **搜索API**: `https://mobile.yangkeduo.com/search_result.html`
- **商品详情API**: `https://mobile.yangkeduo.com/goods.html`
- **价格API**: 价格信息在页面中

### 抓取策略
1. **移动端优先**：拼多多主要面向移动端
2. **百亿补贴**：特殊标识需要单独处理
3. **团购价格**：注意团购价和单独购买价的区别

### 注意事项
- 拼多多价格波动较大
- 注意区分普通商品和百亿补贴商品
- 运费政策复杂，需要仔细计算

## 通用抓取工具

### 推荐工具
1. **Playwright**：浏览器自动化，支持JavaScript渲染
2. **Requests**：简单HTTP请求，适合API调用
3. **BeautifulSoup**：HTML解析

### 配置示例
```python
# Playwright配置
async with async_playwright() as p:
    browser = await p.chromium.launch(headless=True)
    context = await browser.new_context(
        user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15'
    )
    page = await context.new_page()
```

### 反爬应对
1. **随机延迟**：请求间添加随机延迟
2. **轮换代理**：使用代理IP池
3. **更换UA**：定期更换用户代理
4. **验证码处理**：准备验证码识别方案

## 数据存储格式

### 商品信息结构
```json
{
  "platform": "jd",
  "product_id": "100000000001",
  "title": "商品标题",
  "price": 2999.00,
  "original_price": 3499.00,
  "discount": "满2999减300",
  "shipping_fee": 0.00,
  "rating": 4.8,
  "review_count": 10000,
  "shop_name": "官方旗舰店",
  "shop_rating": 4.9,
  "url": "https://item.jd.com/100000000001.html",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### 比较结果结构
```json
{
  "query": "iPhone 15",
  "results": [
    {
      "platform": "jd",
      "price": 5999,
      "total_cost": 5999,
      "score": 85,
      "recommendation": "推荐",
      "reason": "价格最低，官方正品"
    }
  ],
  "best_choice": {
    "platform": "jd",
    "price": 5999,
    "reason": "综合性价比最高"
  }
}
```

## 更新维护

### 监控项目
1. **API变化**：定期检查各平台API是否变化
2. **页面结构**：监控页面HTML结构变化
3. **反爬策略**：关注平台反爬机制更新

### 维护计划
- 每周检查一次各平台抓取脚本
- 每月更新一次API文档
- 根据用户反馈优化抓取策略

### scripts/README.md

# 抓取脚本说明

本目录包含各电商平台的价格抓取脚本。

## 脚本列表

### 核心抓取脚本
1. `jd_scraper.py` - 京东价格抓取
2. `taobao_scraper.py` - 淘宝价格抓取
3. `tmall_scraper.py` - 天猫价格抓取
4. `pdd_scraper.py` - 拼多多价格抓取

### 辅助脚本
5. `price_comparator.py` - 价格比较和评分
6. `report_generator.py` - 生成比较报告
7. `price_history.py` - 价格历史追踪
8. `batch_processor.py` - 批量处理

## 环境要求

### Python版本
- Python 3.8+
- 建议使用虚拟环境

### 依赖包
```bash
pip install playwright beautifulsoup4 requests pandas numpy
playwright install chromium
```

### 可选依赖
```bash
# 数据可视化
pip install matplotlib seaborn

# 数据库存储
pip install sqlite3 pymongo

# 异步处理
pip install aiohttp asyncio
```

## 使用说明

### 基本调用
```python
from jd_scraper import JDScraper

# 初始化抓取器
scraper = JDScraper()

# 搜索商品
products = scraper.search("iPhone 15")

# 获取商品详情
product_details = scraper.get_product_details(products[0]['url'])

# 获取价格
price_info = scraper.get_price(product_details['product_id'])
```

### 配置文件
创建 `config.yaml` 文件：

```yaml
# 代理设置
proxy:
  enabled: false
  http: "http://proxy.example.com:8080"
  https: "https://proxy.example.com:8080"

# 请求设置
request:
  timeout: 30
  retry_times: 3
  delay_between_requests: 1.0

# 浏览器设置
browser:
  headless: true
  user_agent: "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# 平台特定设置
platforms:
  jd:
    use_mobile_api: true
  taobao:
    use_playwright: true
  pdd:
    check_baoyou: true
```

## 脚本详细说明

### jd_scraper.py

#### 功能
- 京东商品搜索
- 价格信息获取
- 优惠券信息提取
- 评价数据抓取

#### 主要类和方法
```python
class JDScraper:
    def search(self, keyword, page=1, sort='default'):
        """搜索商品"""
        
    def get_product_details(self, url):
        """获取商品详情"""
        
    def get_price(self, sku_id):
        """获取价格信息"""
        
    def get_promotions(self, sku_id):
        """获取促销信息"""
```

### taobao_scraper.py

#### 功能
- 淘宝商品搜索
- 价格和销量获取
- 店铺信息提取
- 反爬机制处理

#### 注意事项
- 淘宝反爬严格，需要频繁更换IP
- 建议使用浏览器自动化
- 注意处理登录状态

### tmall_scraper.py

#### 功能
- 天猫商品搜索
- 品牌官方店识别
- 正品保障信息
- 售后服务信息

#### 特点
- 数据结构相对规范
- 品牌信息完整
- 价格相对稳定

### pdd_scraper.py

#### 功能
- 拼多多商品搜索
- 百亿补贴识别
- 团购价格获取
- 运费政策解析

#### 特点
- 价格波动大
- 促销活动多
- 需要仔细计算实际成本

## 错误处理

### 常见错误
1. **网络错误**: 请求超时、连接失败
2. **解析错误**: 页面结构变化
3. **反爬错误**: IP被封、验证码
4. **数据错误**: 价格格式异常

### 重试机制
```python
def safe_request(url, max_retries=3):
    for i in range(max_retries):
        try:
            response = requests.get(url, timeout=30)
            return response
        except Exception as e:
            if i == max_retries - 1:
                raise
            time.sleep(2 ** i)  # 指数退避
```

## 性能优化

### 并发处理
```python
import asyncio
from aiohttp import ClientSession

async def fetch_multiple(urls):
    async with ClientSession() as session:
        tasks = [fetch_url(session, url) for url in urls]
        return await asyncio.gather(*tasks)
```

### 缓存机制
```python
from functools import lru_cache
import json
import os

class CachedScraper:
    def __init__(self, cache_dir='cache'):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
    
    def get_cached(self, key, ttl=3600):
        """获取缓存数据"""
        cache_file = os.path.join(self.cache_dir, f"{key}.json")
        if os.path.exists(cache_file):
            if time.time() - os.path.getmtime(cache_file) < ttl:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        return None
```

## 测试

### 单元测试
```python
import unittest
from jd_scraper import JDScraper

class TestJDScraper(unittest.TestCase):
    def setUp(self):
        self.scraper = JDScraper()
    
    def test_search(self):
        results = self.scraper.search("测试商品")
        self.assertIsInstance(results, list)
    
    def test_price_format(self):
        price = self.scraper.get_price("100000000001")
        self.assertRegex(price, r'^\d+(\.\d{2})?$')
```

### 集成测试
```bash
# 运行所有测试
python -m pytest tests/

# 运行特定平台测试
python -m pytest tests/test_jd_scraper.py

# 生成测试报告
python -m pytest --html=report.html
```

## 维护指南

### 定期检查
1. **每周**: 检查各脚本是否正常工作
2. **每月**: 更新反爬策略和用户代理
3. **每季度**: 检查API变化和页面结构更新

### 日志记录
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)
```

## 贡献指南

### 代码规范
- 遵循PEP 8
- 添加类型提示
- 编写文档字符串
- 包含单元测试

### 提交流程
1. Fork仓库
2. 创建功能分支
3. 提交更改
4. 创建Pull Request

## 许可证
本项目采用MIT许可证。详见LICENSE文件。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "birdme007",
  "slug": "ecommerce-price-comparison",
  "displayName": "电商价格比较",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771321132241,
    "commit": "https://github.com/openclaw/skills/commit/b4de257f2f064a6a58d7e4ec8ba461c5349277c8"
  },
  "history": []
}
```

### scripts/jd_scraper.py

```python
#!/usr/bin/env python3
"""
京东价格抓取脚本
用于从京东平台抓取商品价格、促销信息和评价数据
"""

import json
import time
import logging
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from datetime import datetime

import requests
from bs4 import BeautifulSoup

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@dataclass
class ProductInfo:
    """商品信息数据结构"""
    platform: str = "jd"
    product_id: str = ""
    title: str = ""
    price: float = 0.0
    original_price: float = 0.0
    discount: str = ""
    shipping_fee: float = 0.0
    rating: float = 0.0
    review_count: int = 0
    shop_name: str = ""
    shop_rating: float = 0.0
    url: str = ""
    timestamp: str = ""
    promotions: List[str] = None
    stock_status: str = "有货"
    
    def __post_init__(self):
        if self.promotions is None:
            self.promotions = []
        if not self.timestamp:
            self.timestamp = datetime.now().isoformat()


class JDScraper:
    """京东抓取器"""
    
    def __init__(self, use_mobile_api: bool = True, timeout: int = 30):
        """
        初始化京东抓取器
        
        Args:
            use_mobile_api: 是否使用移动端API（推荐）
            timeout: 请求超时时间（秒）
        """
        self.use_mobile_api = use_mobile_api
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Referer': 'https://m.jd.com/'
        })
        
        # API端点
        self.search_api = 'https://so.m.jd.com/ware/search.action'
        self.price_api = 'https://p.3.cn/prices/mgets'
        self.product_api = 'https://item.m.jd.com/product/{sku_id}.html'
    
    def extract_sku_from_url(self, url: str) -> Optional[str]:
        """
        从京东URL中提取SKU ID
        
        Args:
            url: 京东商品URL
            
        Returns:
            SKU ID或None
        """
        import re
        
        # 匹配多种京东URL格式
        patterns = [
            r'item\.jd\.com/(\d+)\.html',  # PC端
            r'item\.m\.jd\.com/product/(\d+)\.html',  # 移动端
            r'product/(\d+)\.html',  # 简化格式
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        logger.warning(f"无法从URL提取SKU: {url}")
        return None
    
    def search(self, keyword: str, page: int = 1, sort: str = 'default') -> List[Dict[str, Any]]:
        """
        搜索商品
        
        Args:
            keyword: 搜索关键词
            page: 页码
            sort: 排序方式（default/price/comment）
            
        Returns:
            商品列表
        """
        params = {
            'keyword': keyword,
            'page': page,
            'sort': sort,
            'pageSize': 20
        }
        
        try:
            response = self.session.get(
                self.search_api,
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            
            # 解析响应
            data = response.json()
            products = []
            
            for item in data.get('wareList', []):
                product = {
                    'product_id': item.get('wareId', ''),
                    'title': item.get('wname', ''),
                    'price': float(item.get('jdPrice', 0)),
                    'original_price': float(item.get('mprice', 0)),
                    'image_url': item.get('imageurl', ''),
                    'good_rate': float(item.get('goodRate', 0)) * 100,
                    'comment_count': int(item.get('totalCount', 0)),
                    'shop_id': item.get('shopId', ''),
                    'shop_name': item.get('shopName', ''),
                    'url': f"https://item.m.jd.com/product/{item.get('wareId', '')}.html"
                }
                products.append(product)
            
            logger.info(f"搜索 '{keyword}' 找到 {len(products)} 个商品")
            return products
            
        except Exception as e:
            logger.error(f"搜索失败: {e}")
            return []
    
    def get_product_details(self, url: str) -> Optional[ProductInfo]:
        """
        获取商品详情
        
        Args:
            url: 商品URL
            
        Returns:
            商品详情信息
        """
        sku_id = self.extract_sku_from_url(url)
        if not sku_id:
            return None
        
        try:
            # 获取商品页面
            product_url = self.product_api.format(sku_id=sku_id)
            response = self.session.get(product_url, timeout=self.timeout)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 提取商品信息（简化版，实际需要更复杂的解析）
            title_elem = soup.find('div', class_='sku-name')
            title = title_elem.text.strip() if title_elem else ""
            
            price_elem = soup.find('span', class_='price')
            price = float(price_elem.text.strip().replace('¥', '')) if price_elem else 0.0
            
            # 获取价格信息
            price_info = self.get_price(sku_id)
            
            product = ProductInfo(
                product_id=sku_id,
                title=title,
                price=price,
                original_price=price_info.get('original_price', price),
                url=url,
                shop_name=price_info.get('shop_name', ''),
                shop_rating=price_info.get('shop_rating', 0.0)
            )
            
            # 获取促销信息
            promotions = self.get_promotions(sku_id)
            product.promotions = promotions
            
            logger.info(f"获取商品详情成功: {sku_id} - {title}")
            return product
            
        except Exception as e:
            logger.error(f"获取商品详情失败: {e}")
            return None
    
    def get_price(self, sku_id: str) -> Dict[str, Any]:
        """
        获取价格信息
        
        Args:
            sku_id: 商品SKU ID
            
        Returns:
            价格信息字典
        """
        params = {
            'skuIds': f'J_{sku_id}',
            'type': '1'
        }
        
        try:
            response = self.session.get(
                self.price_api,
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            
            data = response.json()
            if data and len(data) > 0:
                price_data = data[0]
                return {
                    'price': float(price_data.get('p', 0)),
                    'original_price': float(price_data.get('m', 0)),
                    'sku_id': sku_id,
                    'price_text': price_data.get('p', '0')
                }
            
            return {'price': 0, 'original_price': 0, 'sku_id': sku_id}
            
        except Exception as e:
            logger.error(f"获取价格失败: {e}")
            return {'price': 0, 'original_price': 0, 'sku_id': sku_id}
    
    def get_promotions(self, sku_id: str) -> List[str]:
        """
        获取促销信息
        
        Args:
            sku_id: 商品SKU ID
            
        Returns:
            促销信息列表
        """
        # 这里简化处理，实际需要调用京东促销API
        promotions = []
        
        try:
            # 示例：获取优惠券信息
            coupon_url = f'https://coupon.m.jd.com/coupons/show.action?skuId={sku_id}'
            response = self.session.get(coupon_url, timeout=self.timeout)
            
            if response.status_code == 200:
                # 解析优惠券信息
                soup = BeautifulSoup(response.text, 'html.parser')
                coupon_elems = soup.find_all('div', class_='coupon-item')
                
                for elem in coupon_elems:
                    coupon_text = elem.text.strip()
                    if coupon_text:
                        promotions.append(coupon_text)
            
        except Exception as e:
            logger.warning(f"获取促销信息失败: {e}")
        
        return promotions
    
    def get_shipping_info(self, sku_id: str, address: str = "北京") -> Dict[str, Any]:
        """
        获取运费信息
        
        Args:
            sku_id: 商品SKU ID
            address: 收货地址
            
        Returns:
            运费信息
        """
        # 这里简化处理，实际需要调用京东运费计算API
        return {
            'shipping_fee': 0.0,  # 京东自营通常包邮
            'is_free': True,
            'estimated_delivery': '1-3天',
            'address': address
        }
    
    def batch_get_prices(self, sku_ids: List[str]) -> Dict[str, Dict[str, Any]]:
        """
        批量获取价格
        
        Args:
            sku_ids: SKU ID列表
            
        Returns:
            价格信息字典
        """
        results = {}
        
        for sku_id in sku_ids:
            try:
                price_info = self.get_price(sku_id)
                results[sku_id] = price_info
                time.sleep(0.5)  # 避免请求过快
            except Exception as e:
                logger.error(f"批量获取价格失败 {sku_id}: {e}")
                results[sku_id] = {'error': str(e)}
        
        return results


def main():
    """示例用法"""
    scraper = JDScraper()
    
    # 示例1：搜索商品
    print("搜索商品示例:")
    products = scraper.search("iPhone 15", page=1)
    for i, product in enumerate(products[:3], 1):
        print(f"{i}. {product['title']} - ¥{product['price']}")
    
    print("\n" + "="*50 + "\n")
    
    # 示例2：获取商品详情
    if products:
        sample_url = products[0]['url']
        print(f"获取商品详情示例 ({sample_url}):")
        product_info = scraper.get_product_details(sample_url)
        
        if product_info:
            print(f"商品ID: {product_info.product_id}")
            print(f"商品标题: {product_info.title}")
            print(f"当前价格: ¥{product_info.price}")
            print(f"原价: ¥{product_info.original_price}")
            print(f"店铺: {product_info.shop_name}")
            print(f"促销信息: {', '.join(product_info.promotions[:3])}")
    
    print("\n" + "="*50 + "\n")
    
    # 示例3：批量获取价格
    print("批量获取价格示例:")
    sku_ids = ['100000000001', '100000000002', '100000000003']
    prices = scraper.batch_get_prices(sku_ids)
    
    for sku_id, price_info in prices.items():
        if 'error' not in price_info:
            print(f"SKU {sku_id}: ¥{price_info.get('price', 0)}")


if __name__ == "__main__":
    main()
```

