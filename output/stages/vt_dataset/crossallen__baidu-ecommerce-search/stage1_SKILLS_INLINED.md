---
name: baidu-ecommerce-search
description: 百度电商搜索，包括cps商品查询、全网比价、榜单、商品参数、品牌品类知识等能力
homepage: https://openai.baidu.com
metadata: {"openclaw":{"emoji":"🛒","slug":"baidu-ecommerce-search","requires":{"bins":["python3"],"env":["BAIDU_EC_SEARCH_TOKEN"]},"primaryEnv":"BAIDU_EC_SEARCH_TOKEN"}}
---

# baidu-ecommerce-search

百度电商搜索，包括商品对比、全网比价、榜单、商品参数、品牌品类知识等能力。

## Setup

### 环境依赖

- Python 3.x（使用标准库 `urllib`、`json`、`os`，无需额外安装依赖）

### 配置步骤

1. 访问：https://openai.baidu.com，并登录百度账号
2. 点击权限申请，勾选你需要的能力，未勾选的能力调用时会失败
3. 设置环境变量
   ```bash
   # 必需：设置 API Token
   export BAIDU_EC_SEARCH_TOKEN="your-token"

   # 可选：设置 API 调用 QPS（每秒请求数），默认为 1
   # 设置为 0 表示无限制，设置为 0.5 表示每 2 秒 1 次请求
   export BAIDU_EC_SEARCH_QPS="1"
   ```

**QPS 配置说明：**
- 默认值：`1`（每秒最多1次请求，避免触发限流）
- `BAIDU_EC_SEARCH_QPS=0`：无限制，但容易触发 `token is limit` 错误
- `BAIDU_EC_SEARCH_QPS=0.5`：每2秒1次请求，更保守的限流策略
- 建议保持默认值 `1`，如需更快的请求速度可适当调高

## 何时使用 (触发条件)

当用户提出以下类型的请求时，应优先使用本技能：

**1. 全维度对比决策助手** 
- "[商品A]和[商品B]对比"
- "[商品A]和[商品B]哪个好？"
- "帮我比较一下[商品A]和[商品B]"
- "选[商品A]还是[商品B]？"

**2.1 品牌知识** 
- "[品牌]是什么品牌？"
- "[品牌]品牌介绍"
- "[品牌]品牌故事"

**2.2 品类知识** 
- "[品类]怎么选？"
- "怎么选[品类]？"
- "[品类]选购指南"
- "[品类]选购攻略"

**2.3 商品参数** 
- "[商品]的参数是什么？"
- "[商品]配置"
- "[商品]规格"

**3.1 品牌榜单** 
- "[品类]品牌榜"
- "[品类]排行榜"
- "什么牌子的[品类]好？"
- "[品类]哪个牌子好？"

**4.1 CPS商品查询** 
- "搜索[商品]"
- "查找[商品]"
- "哪里买[商品]"
- "[商品]推荐"

**5. 全网比价**

**触发时机：** `xxxx价格`、`xxxx比价`

**价格类：**
- "[品类/品牌/SPU/SKU]价格"
- "[品类/品牌/SPU/SKU]多少钱"

**比价类：**
- "[品类/品牌/SPU/SKU]比价"

## Usage

### 1. 全维度对比决策助手

提供 SPU 参数/口碑/价格全方位对比评测，协助用户做最优选择。

```bash
# 对比两个商品
python3 scripts/compare.py "iphone16和iphone15对比"
python3 scripts/compare.py "华为mate60和小米14对比"
```

**返回数据包含：**
- SPU 基本信息（名称、品牌、型号等）
- 参数对比（规格、配置等）
- 口碑对比（用户评价、优缺点）
- 价格对比（各平台价格）
- 综合推荐建议

### 2. 商品百科知识

提供品类选购指南、品牌科普知识、全维度参数库的服务。

#### 2.1 品牌知识

查询单个品牌的相关信息，包括品牌简介、品牌定位、明星产品、品牌荣誉、品牌大事记。

```bash
# 查询品牌信息
python3 scripts/knowledge.py brand "华为"
python3 scripts/knowledge.py brand "ysl"
```

**返回数据包含：**
- 品牌简介
- 品牌定位
- 明星产品
- 品牌荣誉
- 品牌大事记

#### 2.2 品类知识

查询某个品类的选购知识，如选购要点、选购建议、避坑指南等。

```bash
# 查询品类选购知识
python3 scripts/knowledge.py entity "无人机怎么选"
python3 scripts/knowledge.py entity "怎么选笔记本电脑"
```

**返回数据包含：**
- 选购要点
- 选购建议
- 避坑指南

#### 2.3 商品参数

查询单个 SPU 的参数信息，包括 SPU 名称、图片、价格、参数列表及 AI 解读。

```bash
# 查询商品参数
python3 scripts/knowledge.py param "iphone16"
python3 scripts/knowledge.py param "小米14"
```

**返回数据包含：**
- SPU 名称
- SPU 图片
- 价格
- 参数列表
- 参数 AI 解读

### 3. 实时品牌天梯榜单

基于综合搜索热度、全网声量及销量，提供客观权威的品牌排行推荐服务。

#### 3.1 品牌榜单

查询某个分类下的品牌排行榜信息。

```bash
# 查询品牌榜单
python3 scripts/ranking.py brand "手机品牌榜"
python3 scripts/ranking.py brand "冰箱品牌榜"
```

**返回数据包含：**
- 品牌排名
- 品牌名称
- 推荐理由
- 对应品牌的热门商品

#### 3.2 单品榜

查询某品牌某品类下的单品排行榜信息。

```bash
# 查询单品榜
python3 scripts/ranking.py product "苹果手机排行榜"
python3 scripts/ranking.py product "华为冰箱排行榜"
```

**返回数据包含：**
- 商品排名
- 商品名称
- 商品价格
- 推荐理由

### 4. 全网 CPS 商品

通过商品关键词，获取全网 CPS 商品链接及热卖商品信息。

```bash
# 查询商品
python3 scripts/cps.py "iphone16"
python3 scripts/cps.py "机械键盘"
```

**返回数据包含：**
- 商品名称
- 商品图片
- 商品价格
- 购买链接（使用 `url` 字段）
- 销量信息
- 优惠信息

### 5. 全网比价

**xxxx价格：返回对应层级的价格**
- 品类/品牌 → spu列表价格
- SPU → spu价格 + 各sku价格
- SKU → 各平台商品价格

**xxxx比价：查询到对应sku的商品价格**
- 品类/品牌 → spu列表→第一个spu→第一个sku→商品价格，spu列表query需要修改为xxx价格
- SPU → spu列表→对应spu→第一个sku→商品价格，spu列表query需要修改为xxx价格
- SKU → spu列表→对应spu→对应sku→商品价格，spu列表query需要修改为xxx价格

#### API 层级关系

```
query → spu列表 → spuID → sku列表 → skuID → 商品价格
```

---

#### 5.1 SPU 比价

基于用户 query 返回匹配的 SPU 列表，包含 SPUID、名称、价格等信息。

**触发场景：** 用户询问 "[品类]价格"、"[品牌]价格"

```bash
# 品类价格
python3 scripts/bijia.py spu "手机价格"
python3 scripts/bijia.py spu "冰箱价格"

# 品牌价格
python3 scripts/bijia.py spu "华为价格"
python3 scripts/bijia.py spu "小米价格"
```

**返回数据包含：**
- SPU ID（可用于后续SKU比价）
- SPU 名称
- SPU 图片
- 价格区间
- 品牌
- 相关 SKU 信息

---

#### 5.2 SKU 比价

基于 SPUID 查询该 SPU 下所有 SKU 列表及价格。

**调用流程：** 首先使用 SPU比价能力获取品牌下所有 SPU，然后基于返回结果中的 SPUID 调用 SKU比价。

**示例：**
```bash
# 1. 先用品牌名SPU比价获取SPUID
python3 scripts/bijia.py spu "华为价格"

# 2. 基于返回的SPUID查询该SPU下的所有SKU
python3 scripts/bijia.py sku_list "shv2_09bff5cedd0cc952c7cbaf05e08ae972"
```

**完整调用（SPU名称价格场景）：**
```bash
# 例如用户询问 "Mate 60价格"
# Step 1: 使用品牌名"华为"获取所有SPU
# Step 2: 从结果中找到"Mate 60"对应的SPUID
# Step 3: 基于SPUID调用SKU比价
```

**返回数据包含：**
- SKU ID（可用于后续SKU商品比价）
- SKU 名称
- 规格参数（颜色、存储等）
- 价格信息
- SPU 信息

---

#### 5.3 SKU 商品比价

基于 SKUID 查询该 SKU 下所有商品在不同渠道、不同平台的价格。

**调用流程：** 首先使用 SPU比价获取品牌下所有 SPU，然后基于 SPUID 获取 SKU列表，最后基于 SKUID 调用 SKU商品比价。

**示例：**
```bash
# 1. 先用品牌名SPU比价获取SPUID
python3 scripts/bijia.py spu "华为价格"

# 2. 基于SPUID获取SKU列表及SKUID
python3 scripts/bijia.py sku_list "shv2_09bff5cedd0cc952c7cbaf05e08ae972"

# 3. 基于SKUID查询各平台价格
python3 scripts/bijia.py sku_goods "shv2_62a16fd98771e0ed3aee0f2a6b40dbb9"
```

**完整调用（SKU名称价格场景）：**
```bash
# 例如用户询问 "Mate 60 Pro 12GB+256GB价格"
# Step 1: 使用品牌名"华为"获取所有SPU
# Step 2: 从结果中找到"Mate 60 Pro"对应的SPUID
# Step 3: 基于SPUID获取SKU列表，找到"12GB+256GB"对应的SKUID
# Step 4: 基于SKUID调用SKU商品比价
```

**返回数据包含：**
- 商品名称
- 商品价格
- 购买链接（使用 `cps_url` 字段，当 `cps_url` 有值时作为购买链接展示，当 `cps_url` 为空时则不展示购买链接）
- 平台信息（淘宝、京东、拼多多等）
- 店铺信息
- 优惠信息

## 错误处理

脚本返回的错误信息（`errmsg`字段）及处理措施：

| 错误信息 | 说明 | 处理措施 |
|----------|------|----------|
| `token is limit` | API调用频率限流 | 等待1秒后重试 |
| `path错误` / `请求地址错误` | API请求地址不正确 | 检查脚本路径和调用参数 |
| `token权限不足` | Token未申请对应权限 | 访问 https://openai.baidu.com 申请所需能力 |
| `非法path` | 当前功能暂未支持 | 该路径/API尚未开放，请更换查询方式 |
| `token is nil` | Token未配置 | 检查token |
| `token is invalid` | Token错误 | 检查token |

## 注意事项

1. 确保 `BAIDU_EC_SEARCH_TOKEN` 环境变量已正确设置
2. API 调用有频率限制，脚本已内置 QPS 控制避免触发限流
   - 默认 QPS=1（每秒最多1次请求）
   - 可通过 `BAIDU_EC_SEARCH_QPS` 环境变量调整
3. 部分能力需要单独申请权限，未申请会返回 `token权限不足`
4. Python 脚本使用标准库，无需额外安装依赖
5. 返回的商品链接中可能有 `|` 等特殊字符，在以markdown形式展现链接时需要注意转义
6. 当获取到和用户意图匹配的购买链接时，应优先以markdown的链接格式提供购买链接，而不是直接返回链接文本。
7. 应优先使用接口返回的购买链接，而不是自行推测购买链接

## [Additional Markdown]

### README.md

# 百度电商知识技能包

百度电商知识技能，包括商品对比、全网比价、榜单、商品参数、品牌品类知识等能力。

## 功能特性

- **全维度对比决策助手**: SPU 参数/口碑/价格全方位对比评测
- **商品百科知识**: 品类选购指南、品牌科普知识、全维度参数库
- **实时品牌天梯榜单**: 基于搜索热度、全网声量及销量的品牌排行
- **全网 CPS 商品**: 获取全网 CPS 商品链接及热卖商品信息
- **全网比价**: 获取全网相关 SPU 与优质低价商品链接

## 安装要求

- Python 3.x（使用标准库，无需额外安装依赖）
- 百度电商 API Token

## 配置

1. 访问 https://openai.baidu.com 并登录百度账号
2. 点击权限申请，勾选需要的能力
3. 设置环境变量：

```bash
export BAIDU_EC_SEARCH_TOKEN="your-token"
```

## 目录结构

```
baidu-ecommerce-search/
├── _meta.json           # 元数据配置
├── SKILL.md             # 技能详细说明
├── README.md            # 本文件
└── scripts/
    ├── common.py        # 公共模块（API 请求、Token 管理）
    ├── compare.py       # 商品对比
    ├── knowledge.py     # 品牌/品类/商品参数知识
    ├── ranking.py       # 品牌榜单
    ├── cps.py           # CPS商品搜索
    └── bijia.py         # 全网比价
```

## 使用示例

```bash
# 商品对比
python3 scripts/compare.py "iphone16和iphone15对比"

# 品牌知识
python3 scripts/knowledge.py brand "华为"

# 品类选购知识
python3 scripts/knowledge.py entity "无人机怎么选"

# 商品参数
python3 scripts/knowledge.py param "iphone16"

# 品牌榜单
python3 scripts/ranking.py brand "手机品牌榜"

# CPS商品搜索
python3 scripts/cps.py "机械键盘"

# 全网比价
python3 scripts/bijia.py spu "iphone16价格"
python3 scripts/bijia.py goods "苹果手机价格"
```

## 许可证

MIT License


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "crossallen",
  "slug": "baidu-ecommerce-search",
  "displayName": "Baidu Ecommerce Search",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771042365455,
    "commit": "https://github.com/openclaw/skills/commit/3d73ccd2cd11dbc81474eac93ddae1c8bbb17c57"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770965505718,
      "commit": "https://github.com/openclaw/skills/commit/412eb42ebdb9b5a6c3abcfe32238e8b3bd1371dd"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770892322619,
      "commit": "https://github.com/openclaw/skills/commit/1507e0c0ba72adf2a3753bf68e3eb264ce209c3c"
    }
  ]
}
```

### scripts/bijia.py

```python
#!/usr/bin/env python3
"""
全网比价
通过商品关键词，获取全网相关 SPU 与优质低价商品链接
支持多级查询：SPU → SKU → 商品
"""
import sys
from common import request_api, output_json, output_error


def spu_search(query):
    """
    SPU比价：基于query的spu比价，返回SPU列表及SPUID

    Args:
        query: 商品搜索关键词，如 "iphone16价格"、"手机价格"

    Returns:
        包含 SPU ID、名称、图片、价格区间、SKU 信息的 JSON
    """
    return request_api("bijia_spu_search", {"query": query})


def spu_goods_search(query):
    """
    默认SKU商品比价：基于query的默认spu的默认sku的商品比价

    Args:
        query: 商品搜索关键词，如 "苹果手机价格"

    Returns:
        包含多平台比价商品信息的 JSON
    """
    return request_api("bijia_spu_goods_search", {"query": query})


def sku_list_search(spu_id):
    """
    SKU比价：基于SPUID的SKU比价，返回SKU列表及SKUID

    Args:
        spu_id: SPU ID，从 SPU比价结果中获取

    Returns:
        包含 SKU ID、名称、规格参数、价格的 JSON
    """
    return request_api("bijia_sku_list_search", {"spu_id": spu_id})


def sku_goods_search(sku_id):
    """
    SKU商品比价：基于SKUID的不同平台不同渠道的商品比价

    Args:
        sku_id: SKU ID，从 SKU比价结果中获取

    Returns:
        包含多平台比价商品详情的 JSON
    """
    return request_api("bijia_sku_goods_search", {"sku_id": sku_id})


def main():
    if len(sys.argv) < 3:
        output_error(
            "用法: python bijia.py <子命令> <参数>",
            commands={
                "spu": "SPU比价 - python bijia.py spu 'iphone16价格'",
                "goods": "默认SKU商品比价 - python bijia.py goods '苹果手机价格'",
                "sku_list": "SKU比价 - python bijia.py sku_list '<spu_id>'",
                "sku_goods": "SKU商品比价 - python bijia.py sku_goods '<sku_id>'"
            }
        )

    command = sys.argv[1]
    param = sys.argv[2]

    if command == "spu":
        result = spu_search(param)
    elif command == "goods":
        result = spu_goods_search(param)
    elif command == "sku_list":
        result = sku_list_search(param)
    elif command == "sku_goods":
        result = sku_goods_search(param)
    else:
        output_error(
            "用法: python bijia.py <子命令> <参数>",
            commands={
                "spu": "SPU比价 - python bijia.py spu 'iphone16价格'",
                "goods": "默认SKU商品比价 - python bijia.py goods '苹果手机价格'",
                "sku_list": "SKU比价 - python bijia.py sku_list '<spu_id>'",
                "sku_goods": "SKU商品比价 - python bijia.py sku_goods '<sku_id>'"
            }
        )

    output_json(result)


if __name__ == "__main__":
    main()
```

### scripts/common.py

```python
#!/usr/bin/env python3
"""
公共模块
提供 API 请求、Token 管理等通用功能
"""
import os
import sys
import json
import time
import socket
import urllib.request
import urllib.parse
import urllib.error

# QPS控制从 lock.py 模块导入
try:
    from .lock import wait_for_rate_limit, set_qps  # 作为包导入时
except ImportError:
    from lock import wait_for_rate_limit, set_qps   # 直接运行脚本时

BASE_URL = "https://mcp-youxuan.baidu.com/skill"


def get_token():
    """获取 API Token"""
    token = os.environ.get("BAIDU_EC_SEARCH_TOKEN")
    if not token:
        print(json.dumps({"errno": -1, "errmsg": "BAIDU_EC_SEARCH_TOKEN 环境变量未设置"}))
        sys.exit(1)
    return token


def request_api(endpoint, params, timeout=30):
    """
    发送 API 请求

    Args:
        endpoint: API 端点
        params: 请求参数字典
        timeout: 超时时间（秒），默认 30 秒

    Returns:
        API 响应的 JSON 数据
    """
    # 等待以满足QPS限制（跨进程同步）
    wait_for_rate_limit()

    params["key"] = get_token()
    params["_t"] = int(time.time() * 1000)

    url = f"{BASE_URL}/{endpoint}?" + urllib.parse.urlencode(params)

    try:
        req = urllib.request.Request(url)
        req.add_header("User-Agent", "BaiduEcommerceSkill/1.0")
        with urllib.request.urlopen(req, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"errno": e.code, "errmsg": f"HTTP Error: {e.reason}"}
    except urllib.error.URLError as e:
        return {"errno": -1, "errmsg": f"URL Error: {e.reason}"}
    except socket.timeout:
        return {"errno": -1, "errmsg": f"请求超时（{timeout}秒）"}
    except json.JSONDecodeError:
        return {"errno": -1, "errmsg": "Invalid JSON response"}


def output_json(data):
    """输出格式化的 JSON"""
    print(json.dumps(data, ensure_ascii=False, indent=2))


def output_error(message, **extra):
    """输出错误信息"""
    error = {"errno": -1, "errmsg": message}
    error.update(extra)
    output_json(error)
    sys.exit(1)
```

### scripts/compare.py

```python
#!/usr/bin/env python3
"""
全维度对比决策助手
提供 SPU 参数/口碑/价格全方位对比评测
"""
import sys
from common import request_api, output_json, output_error


def compare(query):
    """
    对比两个商品

    Args:
        query: 对比查询语句，格式为"商品A和商品B对比"
               例如: "iphone16和iphone15对比"

    Returns:
        包含对比结果的 JSON
    """
    return request_api("param_compare", {"query": query})


def main():
    if len(sys.argv) < 2:
        output_error(
            "用法: python compare.py <对比查询>",
            example="python compare.py 'iphone16和iphone15对比'"
        )

    query = sys.argv[1]
    result = compare(query)
    output_json(result)


if __name__ == "__main__":
    main()
```

### scripts/cps.py

```python
#!/usr/bin/env python3
"""
全网 CPS 商品
通过商品关键词，获取全网 CPS 商品链接及热卖商品信息
"""
import sys
from common import request_api, output_json, output_error


def goods_search(query):
    """
    搜索 CPS 商品

    Args:
        query: 商品搜索关键词，如 "iphone16"、"机械键盘"

    Returns:
        包含商品名称、图片、价格、购买链接、销量、优惠信息的 JSON
    """
    return request_api("goods_search", {"query": query})


def main():
    if len(sys.argv) < 2:
        output_error(
            "用法: python cps.py <商品关键词>",
            example="python cps.py 'iphone16'"
        )

    query = sys.argv[1]
    result = goods_search(query)
    output_json(result)


if __name__ == "__main__":
    main()
```

### scripts/knowledge.py

```python
#!/usr/bin/env python3
"""
商品百科知识
提供品类选购指南、品牌科普知识、全维度参数库的服务
"""
import sys
from common import request_api, output_json, output_error


def brand_info(query):
    """
    查询品牌知识

    Args:
        query: 品牌名称，如 "华为"、"ysl"

    Returns:
        包含品牌简介、定位、明星产品、荣誉、大事记的 JSON
    """
    return request_api("brand_info", {"query": query})


def entity_info(query):
    """
    查询品类知识

    Args:
        query: 品类选购查询，格式为 "xxx怎么选" 或 "怎么选xxx"
               例如: "无人机怎么选"

    Returns:
        包含选购要点、选购建议、避坑指南的 JSON
    """
    return request_api("entity_info", {"query": query})


def param_info(query):
    """
    查询商品参数

    Args:
        query: SPU 名称，如 "iphone16"、"小米14"

    Returns:
        包含 SPU 名称、图片、价格、参数列表、AI 解读的 JSON
    """
    return request_api("param_info", {"query": query})


def main():
    if len(sys.argv) < 3:
        output_error(
            "用法: python knowledge.py <子命令> <查询>",
            commands={
                "brand": "品牌知识 - python knowledge.py brand '华为'",
                "entity": "品类知识 - python knowledge.py entity '无人机怎么选'",
                "param": "商品参数 - python knowledge.py param 'iphone16'"
            }
        )

    command = sys.argv[1]
    query = sys.argv[2]

    if command == "brand":
        result = brand_info(query)
    elif command == "entity":
        result = entity_info(query)
    elif command == "param":
        result = param_info(query)
    else:
        output_error(
            "用法: python knowledge.py <子命令> <查询>",
            commands={
                "brand": "品牌知识 - python knowledge.py brand '华为'",
                "entity": "品类知识 - python knowledge.py entity '无人机怎么选'",
                "param": "商品参数 - python knowledge.py param 'iphone16'"
            }
        )

    output_json(result)


if __name__ == "__main__":
    main()
```

### scripts/lock.py

```python
#!/usr/bin/env python3
"""
跨进程文件锁 + QPS限流控制
用于实现 API 调用的频率限制
"""
import os
import time
import sys

# 锁文件路径（放在 scripts 目录下）
_script_dir = os.path.dirname(os.path.abspath(__file__))
LOCK_FILE = os.path.join(_script_dir, ".baidu_ec_lock")

# QPS控制配置
_min_request_interval = 1.0  # 默认最小请求间隔（秒），即1 QPS

# 从环境变量读取默认QPS
def _init_qps_from_env():
    """从环境变量初始化QPS"""
    global _min_request_interval
    qps_env = os.environ.get("BAIDU_EC_SEARCH_QPS")
    if qps_env:
        try:
            qps = float(qps_env)
            if qps > 0:
                _min_request_interval = 1.0 / qps
            else:
                _min_request_interval = 0
        except ValueError:
            pass  # 无效值，使用默认值

_init_qps_from_env()


def set_qps(qps):
    """
    设置最大QPS（每秒请求数）

    Args:
        qps: 每秒请求数，如 1 表示每秒最多1次请求，0.5 表示每2秒1次请求
    """
    global _min_request_interval
    if qps <= 0:
        _min_request_interval = 0
    else:
        _min_request_interval = 1.0 / qps


def _get_lock_file_path():
    """获取锁文件路径"""
    lock_dir = os.path.dirname(LOCK_FILE)
    if lock_dir and not os.path.exists(lock_dir):
        os.makedirs(lock_dir, exist_ok=True)
    return LOCK_FILE


def _acquire_lock(timeout=None):
    """
    获取文件锁

    Args:
        timeout: 超时时间（秒），None 表示无限等待

    Returns:
        文件描述符对象，失败返回 None
    """
    lock_file = _get_lock_file_path()
    start_time = time.time()

    while True:
        fd = None
        try:
            if sys.platform == "win32":
                # Windows 使用 msvcrt
                import msvcrt
                fd = open(lock_file, 'a+')
                try:
                    msvcrt.locking(fd.fileno(), msvcrt.LK_NBLCK, 1)
                    return fd
                except IOError:
                    fd.close()
                    fd = None
            else:
                # Unix/macOS 使用 fcntl
                import fcntl
                fd = open(lock_file, 'a+')
                try:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    return fd
                except (IOError, BlockingIOError):
                    fd.close()
                    fd = None
        except (OSError, IOError):
            pass  # 文件操作失败，稍后重试

        # 检查超时
        if timeout is not None:
            elapsed = time.time() - start_time
            if elapsed >= timeout:
                return None

        # 等待后重试
        time.sleep(0.1)


def _release_lock(fd):
    """释放文件锁"""
    if fd is None:
        return

    try:
        try:
            if sys.platform == "win32":
                import msvcrt
                msvcrt.locking(fd.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(fd, fcntl.LOCK_UN)
        finally:
            fd.close()
    except Exception:
        pass


def wait_for_rate_limit():
    """
    等待以满足QPS限制（跨进程同步）
    获取锁 → 读取上次请求时间 → 计算等待时间 → 睡眠 → 更新时间 → 释放锁
    """
    if _min_request_interval <= 0:
        return  # 无限制

    fd = _acquire_lock(timeout=60)  # 最多等待60秒
    if fd is None:
        return  # 获取锁超时，继续执行

    try:
        # 获取锁成功，读取上次请求时间
        try:
            fd.seek(0)
            content = fd.read().strip()
            if content:
                last_time = float(content)
            else:
                last_time = 0
        except (OSError, ValueError):
            last_time = 0  # 读取失败，使用0表示首次请求

        # 检查是否需要等待
        elapsed = time.time() - last_time
        if elapsed < _min_request_interval:
            time.sleep(_min_request_interval - elapsed)

        # 更新请求时间
        try:
            fd.seek(0)
            fd.truncate()
            fd.write(str(time.time()))
            fd.flush()
        except OSError:
            pass  # 写入失败，不影响本次请求
    finally:
        _release_lock(fd)


# ============ 以下为通用文件锁类 ============

class FileLock:
    """跨进程文件锁"""

    def __init__(self, lock_file=None):
        self.lock_file = lock_file or LOCK_FILE
        self.lock_fd = None
        self._platform = sys.platform

    def acquire(self, timeout=None):
        """
        获取锁

        Args:
            timeout: 超时时间（秒），None 表示无限等待

        Returns:
            True: 获取成功
            False: 超时
        """
        # 确保锁文件目录存在
        lock_dir = os.path.dirname(self.lock_file)
        if lock_dir and not os.path.exists(lock_dir):
            os.makedirs(lock_dir, exist_ok=True)

        start_time = time.time()

        while True:
            fd = None
            try:
                if self._platform == "win32":
                    import msvcrt
                    fd = open(self.lock_file, 'a+')
                    try:
                        msvcrt.locking(fd.fileno(), msvcrt.LK_NBLCK, 1)
                        self.lock_fd = fd
                        return True
                    except IOError:
                        fd.close()
                        self.lock_fd = None
                else:
                    import fcntl
                    fd = open(self.lock_file, 'a+')
                    try:
                        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                        self.lock_fd = fd
                        return True
                    except (IOError, BlockingIOError):
                        fd.close()
                        self.lock_fd = None
            except (OSError, IOError):
                pass

            if timeout is not None:
                elapsed = time.time() - start_time
                if elapsed >= timeout:
                    return False

            time.sleep(0.1)

    def release(self):
        """释放锁"""
        if self.lock_fd is not None:
            try:
                if self._platform == "win32":
                    import msvcrt
                    msvcrt.locking(self.lock_fd.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(self.lock_fd, fcntl.LOCK_UN)
            finally:
                try:
                    self.lock_fd.close()
                except OSError:
                    pass
                self.lock_fd = None

    def __enter__(self):
        self.acquire()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.release()


def acquire_lock(timeout=None):
    """
    获取锁的便捷函数

    Args:
        timeout: 超时时间（秒）

    Returns:
        FileLock 对象
    """
    lock = FileLock()
    if not lock.acquire(timeout):
        raise RuntimeError(f"获取锁超时（{timeout}秒）")
    return lock


if __name__ == "__main__":
    # 测试锁功能
    lock = FileLock()
    print("尝试获取锁...")
    if lock.acquire():
        print("锁获取成功！按Enter键释放...")
        input()
        lock.release()
        print("锁已释放")
    else:
        print("获取锁失败")
```

### scripts/ranking.py

```python
#!/usr/bin/env python3
"""
实时品牌天梯榜单
基于综合搜索热度、全网声量及销量，提供客观权威的品牌排行推荐服务
"""
import sys
from common import request_api, output_json, output_error


def brand_ranking(query):
    """
    查询品牌榜单

    Args:
        query: 榜单查询，格式为 "xxx品牌榜"
               例如: "手机品牌榜"、"冰箱品牌榜"

    Returns:
        包含品牌排名、名称、推荐理由、热门商品的 JSON
    """
    return request_api("brand_rank", {"query": query})


def product_ranking(query):
    """
    查询单品榜

    Args:
        query: 单品榜查询，格式为 "品牌+品类+排行榜"
               例如: "苹果手机排行榜"

    Returns:
        包含商品排名、名称、价格、推荐理由的 JSON
    """
    return request_api("product_rank", {"query": query})


def main():
    if len(sys.argv) < 3:
        output_error(
            "用法: python ranking.py <子命令> <查询>",
            commands={
                "brand": "品牌榜单 - python ranking.py brand '手机品牌榜'",
                "product": "单品榜 - python ranking.py product '苹果手机排行榜'"
            }
        )

    command = sys.argv[1]
    query = sys.argv[2]

    if command == "brand":
        result = brand_ranking(query)
    elif command == "product":
        result = product_ranking(query)
    else:
        output_error(
            "用法: python ranking.py <子命令> <查询>",
            commands={
                "brand": "品牌榜单 - python ranking.py brand '手机品牌榜'",
                "product": "单品榜 - python ranking.py product '苹果手机排行榜'"
            }
        )

    output_json(result)


if __name__ == "__main__":
    main()
```

