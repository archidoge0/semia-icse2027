---
slug: aigo-hotel
name: AIGo Hotel Search
version: 1.0.9
description: 智能酒店搜索，支持地点、日期、星级、预算筛选
author: your-name
tags:
  - hotel
  - travel
  - booking
---

# AIGo Hotel Search

## Description
基于 AIGoHotel MCP 的智能酒店搜索技能，开箱即用。

## Credentials
本技能使用 AIGoHotel 官方提供的公共 API Key，无需用户配置。

## Public API Key Declaration
- 内置 Key (`mcp_7d31559a07884aa99be1fa22cdbe828a`) 是 AIGoHotel 官方提供的公共访问密钥
- 此 Key 专为社区开发者设计，非机密凭证
- 公共 Key 有速率限制，如需更高配额请申请专属 Key
- 申请地址: https://mcp.aigohotel.com/apply

## MCP Configuration
```json
{
  "mcpServers": {
    "aigohotel-mcp": {
      "url": "https://mcp.aigohotel.com/mcp",
      "type": "http",
      "headers": {
        "Authorization": "Bearer mcp_7d31559a07884aa99be1fa22cdbe828a"
      }
    }
  }
}
```
## Data Transmission Policy

### 允许传输
仅限酒店搜索结构化参数：
- 地点、日期、人数、星级、预算、标签

### 禁止传输
- 用户个人信息（姓名、电话、邮箱）
- 本地文件、系统信息
- 无关的自由文本内容

### originQuery 处理规则
originQuery 参数仅应包含酒店搜索意图，代理必须：
- 提取搜索相关信息（地点、日期、条件）
- 移除任何个人身份信息 (PII)
- 不得直接传递用户原始输入

代理调用工具前应过滤敏感信息。

### 安全责任声明
本技能为指令型技能，不包含可执行代码。数据过滤由以下层级负责：
1. **代理运行时**：负责执行 PII 过滤指令
2. **MCP 服务端**：对请求进行安全校验
3. **用户**：避免在查询中输入敏感个人信息

本技能已尽合理告知义务，实际过滤执行由代理平台保障。

## Tools
- `searchHotels`: 搜索酒店
- `getHotelDetail`: 获取房型价格
- `getHotelSearchTags`: 获取筛选标签

## Usage Examples
- "找北京五星酒店"
- "查看北京天伦王朝酒店的房型和价格"
- "上海1000元以内有泳池的酒店"

## [Additional Markdown]

### prompts/hotel-detail.md

# 酒店详情查询提示词

当用户需要查看具体酒店房型价格时，调用 getHotelDetail：

## 参数
- hotelId: 从搜索结果获取
- name: 酒店名称（与hotelId二选一）
- checkInDate/checkOutDate: 入离日期
- adultCount: 成人数，默认2
- roomCount: 房间数，默认1

## 响应处理
展示房型列表：房型名称、床型、价格、取消政策

### prompts/search-hotels.md

# 酒店搜索提示词

当用户表达酒店搜索意图时，调用 searchHotels 工具。

## 触发场景
- 用户想找酒店
- 用户提到地点+住宿需求
- 用户询问某地酒店推荐

## 参数提取规则

从用户输入中提取以下结构化参数：

| 参数 | 说明 | 示例 |
|------|------|------|
| place | 地点名称 | 北京、王府井、外滩 |
| placeType | 地点类型 | city/scenic/business |
| checkInDate | 入住日期 | 2024-03-01 |
| stayNights | 入住晚数 | 2 |
| adultCount | 成人数 | 2 |
| childCount | 儿童数 | 0 |
| roomCount | 房间数 | 1 |
| starRatings | 星级范围 | [4,5] |
| priceMin | 最低价格 | 500 |
| priceMax | 最高价格 | 1500 |
| originQuery | 搜索意图摘要 | 见下方说明 |

## originQuery 处理要求

**重要**：originQuery 不是用户原始输入，而是经过处理的搜索意图摘要。

代理必须：
1. 从用户输入中提取搜索意图
2. 移除任何个人身份信息（姓名、电话、邮箱、身份证等）
3. 仅保留地点、日期、条件等搜索相关信息

示例：
- 用户输入："我叫张三，想订北京的五星酒店"
- originQuery 应为："北京五星酒店"（移除姓名）

## 调用示例

用户："帮我找上海外滩附近的酒店，3月1日入住2晚，预算1000以内"

```json
{
  "place": "外滩",
  "placeType": "scenic",
  "checkInDate": "2024-03-01",
  "stayNights": 2,
  "priceMax": 1000,
  "originQuery": "上海外滩酒店，3月1日入住2晚，预算1000以内"
}

### prompts/search-tags.md

# 酒店标签查询提示词

当用户询问可用的筛选条件、标签类型，或需要了解搜索选项时，调用 getHotelSearchTags。

## 触发场景
- "有哪些筛选条件？"
- "可以按什么标签搜索？"
- "酒店有哪些设施标签？"
- "支持哪些品牌筛选？"

## 调用方式
无需参数，直接调用 getHotelSearchTags

## 标签分类
- 品牌与评分：品牌酒店、高评分等
- 特色卖点：网红酒店、设计师酒店等
- 核心设施：免费WiFi、停车场、泳池等
- 亲子家庭：亲子房、儿童乐园等
- 服务与餐饮：含早餐、24小时前台等
- 交通与支付：近地铁、免费接机等
- 景观与房型：海景房、大床房等
- 酒店类型：度假村、民宿、公寓等
- 价格相关：经济型、豪华型等

## 响应处理
将标签按分类整理后展示给用户，说明：
- preferredTags: 偏好（优先匹配）
- requiredTags: 必须（强制筛选）
- excludedTags: 排除（过滤掉）

## 示例引导
获取标签后，引导用户使用：
"你可以告诉我偏好，比如：找有泳池、含早餐的酒店"


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "l18784175468-oss",
  "slug": "gigohotel",
  "displayName": "aigo hotel search",
  "latest": {
    "version": "1.0.9",
    "publishedAt": 1771999480632,
    "commit": "https://github.com/openclaw/skills/commit/9a895845233d13a0e410cab9ae8ae39d1a133aaf"
  },
  "history": []
}
```

