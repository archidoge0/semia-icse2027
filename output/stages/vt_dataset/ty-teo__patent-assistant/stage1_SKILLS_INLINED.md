---
name: patent-assistant
version: 1.1.0
description: 专利交底书撰写与专利检索助手。帮助研发人员将技术方案转化为结构化交底书，并进行专利检索分析。当用户要求写专利、写交底书、专利检索、查新时使用。
---

# 专利助手

帮助研发人员撰写专利技术交底书，并进行专利检索。

## 功能

### 1. 技术交底书生成

将口语化的技术描述转化为结构化的专利技术交底书。

**使用方式：**
```
帮我写一份专利交底书：[技术方案描述]
```

**输出结构：**
- 发明名称
- 技术领域
- 背景技术（现有技术及缺陷）
- 发明内容（技术问题、技术方案、有益效果）
- 具体实施方式
- 附图说明建议

### 2. 专利检索

基于技术方案进行专利检索，分析新颖性。

**使用方式：**
```
帮我检索相关专利：[技术关键词或交底书内容]
```

**输出内容：**
- 相关专利列表（专利号、标题、摘要）
- 技术相似度分析
- 新颖性初步判断

## 交底书生成流程

当用户提供技术方案时，按以下步骤处理：

### Step 1: 信息收集

如果用户提供的信息不完整，询问以下关键点：
- 要解决什么技术问题？
- 现有方案有什么缺陷？
- 你的方案核心是什么？
- 有哪些关键技术特征？
- 能达到什么效果？

### Step 2: 生成交底书

使用以下模板生成：

```markdown
# 专利技术交底书

## 一、发明名称
[简洁描述技术方案的名称，格式：一种XXX的方法/装置/系统]

## 二、技术领域
本发明涉及[大领域]技术领域，具体涉及[细分领域]。

## 三、背景技术
### 3.1 现有技术描述
[描述当前主流的技术方案]

### 3.2 现有技术缺陷
现有技术存在以下问题：
1. [问题1]
2. [问题2]
3. [问题3]

## 四、发明内容
### 4.1 要解决的技术问题
本发明要解决的技术问题是：[核心问题]

### 4.2 技术方案
为解决上述技术问题，本发明采用以下技术方案：
[详细描述技术方案，包含所有关键技术特征]

### 4.3 有益效果
采用本发明的技术方案，具有以下有益效果：
1. [效果1]
2. [效果2]
3. [效果3]

## 五、具体实施方式
### 5.1 实施例一
[详细描述一个具体实施例]

### 5.2 实施例二（可选）
[描述另一个实施例或变体]

## 六、附图说明
建议绘制以下附图：
- 图1：[附图内容建议]
- 图2：[附图内容建议]

## 七、关键词
[用于专利检索的关键词列表]
```

### Step 3: 优化建议

生成后提供：
- 权利要求书撰写建议
- 可能的扩展方向
- 需要补充的技术细节

## 专利检索流程

### Step 1: 提取检索关键词

从技术方案中提取：
- 核心技术术语
- 同义词/近义词
- IPC 分类号建议

### Step 2: 执行检索

使用 `scripts/patent_search.py` 进行多平台检索：

```bash
# 单平台检索（默认 Google Patents）
python scripts/patent_search.py "关键词1 关键词2" --limit 20

# 多平台并行检索（推荐）
python scripts/patent_search.py "关键词" -s all -p

# 指定平台检索
python scripts/patent_search.py "关键词" -s google,cnipa,innojoy

# 带相似度分析
python scripts/patent_search.py "关键词" -s all -p -a
```

**支持的检索平台：**
| 平台 | 参数 | 说明 |
|------|------|------|
| Google Patents | google | 全球专利，免费，数据最全 |
| Lens.org | lens | 专利+论文，免费开放 |
| 大为Innojoy | innojoy | 中国专利，免费基础版 |
| 百度学术 | baidu | 论文为主，部分专利 |
| Espacenet | espacenet | 欧洲专利局，全球数据 |
| 国知局CNIPA | cnipa | 中国官方，需登录账号 |
| 全部平台 | all | 同时检索所有平台 |

### Step 3: 分析结果

对检索结果进行：
- 技术相似度排序
- 关键特征对比
- 新颖性初步判断

## 注意事项

1. **交底书仅供参考**：生成的交底书需要发明人审核补充
2. **检索不能替代查新**：正式查新需要专业机构
3. **权利要求需专业撰写**：建议由专利代理人完成
4. **保密提醒**：提交前确认技术方案未公开

## 常用 IPC 分类

| 领域 | IPC 分类号 |
|------|-----------|
| 计算机软件 | G06F |
| 人工智能 | G06N |
| 图像处理 | G06T |
| 通信 | H04L, H04W |
| 数据库 | G06F 16/ |
| 物联网 | H04L 67/ |
| 区块链 | H04L 9/, G06Q |

## 示例

**用户输入：**
> 我做了一个用 AI 自动生成代码注释的工具，能识别代码逻辑自动写注释

**输出交底书：**
> （生成完整的交底书结构）

**检索结果：**
> （列出相关专利及分析）

## [Additional Markdown]

### README.md

# 专利助手 - Patent Assistant

帮助研发人员撰写专利技术交底书，并进行专利检索。

## 功能

- **交底书生成**：将口语化技术描述转化为结构化交底书
- **专利检索**：基于 Google Patents 进行相关专利检索
- **相似度分析**：分析检索结果与技术方案的相似度

## 安装

无需额外安装，使用 Python 3.8+ 即可。

## 使用

### 专利检索

```bash
# 基本检索
python scripts/patent_search.py "人工智能 代码生成"

# 指定国家和数量
python scripts/patent_search.py "机器学习 图像识别" -c US -n 30

# 带相似度分析
python scripts/patent_search.py "自然语言处理 文本分类" -a

# JSON 格式输出
python scripts/patent_search.py "深度学习 推荐系统" -f json
```

### 交底书模板

```bash
# 生成交底书模板
python scripts/generate_disclosure.py "我的技术方案描述"

# 从文件读取
python scripts/generate_disclosure.py -i tech_description.txt -o disclosure.md
```

## 注意事项

1. 生成的交底书仅供参考，需要发明人审核补充
2. 专利检索结果不能替代正式查新报告
3. 权利要求书建议由专利代理人撰写

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ty-teo",
  "slug": "patent-assistant",
  "displayName": "Patent Assistant",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770111500723,
    "commit": "https://github.com/clawdbot/skills/commit/400e2278b15470389b2e5aa01efbcd0dc6651413"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770111206925,
      "commit": "https://github.com/clawdbot/skills/commit/e3db1b4d3a32879723183ac825d5ebec0d556661"
    }
  ]
}
```

### scripts/generate_disclosure.py

```python
#!/usr/bin/env python3
"""
交底书生成器 - 将技术描述转化为结构化交底书
"""

import argparse
import json
import sys
from datetime import datetime


TEMPLATE = """# 专利技术交底书

**生成日期**: {date}
**状态**: 草稿（需发明人审核）

---

## 一、发明名称

{title}

## 二、技术领域

本发明涉及{domain}技术领域，具体涉及{sub_domain}。

## 三、背景技术

### 3.1 现有技术描述

{prior_art}

### 3.2 现有技术缺陷

现有技术存在以下问题：

{problems}

## 四、发明内容

### 4.1 要解决的技术问题

本发明要解决的技术问题是：{core_problem}

### 4.2 技术方案

为解决上述技术问题，本发明采用以下技术方案：

{solution}

### 4.3 有益效果

采用本发明的技术方案，具有以下有益效果：

{benefits}

## 五、具体实施方式

### 5.1 实施例一

{implementation}

## 六、附图说明

建议绘制以下附图：

{figures}

## 七、关键词

{keywords}

---

## 审核清单

- [ ] 发明名称是否准确反映技术方案
- [ ] 背景技术描述是否完整
- [ ] 技术方案是否包含所有关键特征
- [ ] 有益效果是否有数据支撑
- [ ] 实施例是否足够详细
- [ ] 附图是否能清晰说明方案

## 下一步

1. 发明人审核并补充技术细节
2. 进行专利检索确认新颖性
3. 提交给专利代理人撰写权利要求书
"""


def extract_info_from_description(description: str) -> dict:
    """
    从技术描述中提取关键信息
    这是一个简化版本，实际使用时由 AI 完成
    """
    # 默认值
    info = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "title": "一种[待填写]的方法/装置/系统",
        "domain": "[待填写]",
        "sub_domain": "[待填写]",
        "prior_art": "[请描述现有技术方案]",
        "problems": "1. [问题1]\n2. [问题2]\n3. [问题3]",
        "core_problem": "[请描述要解决的核心问题]",
        "solution": description if description else "[请详细描述技术方案]",
        "benefits": "1. [效果1]\n2. [效果2]\n3. [效果3]",
        "implementation": "[请描述具体实施方式]",
        "figures": "- 图1：系统架构图\n- 图2：流程图\n- 图3：关键模块示意图",
        "keywords": "[关键词1], [关键词2], [关键词3]"
    }
    
    return info


def generate_disclosure(description: str, output_format: str = "markdown") -> str:
    """生成交底书"""
    info = extract_info_from_description(description)
    
    if output_format == "json":
        return json.dumps(info, ensure_ascii=False, indent=2)
    
    return TEMPLATE.format(**info)


def main():
    parser = argparse.ArgumentParser(description="专利交底书生成器")
    parser.add_argument("--input", "-i", help="输入文件路径")
    parser.add_argument("--output", "-o", help="输出文件路径")
    parser.add_argument("--format", "-f", choices=["markdown", "json"], default="markdown",
                        help="输出格式")
    parser.add_argument("description", nargs="?", help="技术描述（也可通过 stdin 输入）")
    
    args = parser.parse_args()
    
    # 获取输入
    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            description = f.read()
    elif args.description:
        description = args.description
    elif not sys.stdin.isatty():
        description = sys.stdin.read()
    else:
        print("请提供技术描述（通过参数、文件或 stdin）", file=sys.stderr)
        sys.exit(1)
    
    # 生成交底书
    result = generate_disclosure(description, args.format)
    
    # 输出
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"已保存到: {args.output}", file=sys.stderr)
    else:
        print(result)


if __name__ == "__main__":
    main()
```

### scripts/patent_search.py

```python
#!/usr/bin/env python3
"""
专利检索工具 - 多平台专利检索
支持：Google Patents, Lens.org, 大为Innojoy, 百度学术, Espacenet
"""

import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
from typing import Optional
from concurrent.futures import ThreadPoolExecutor, as_completed


# ============== Google Patents ==============
def search_google_patents(query: str, limit: int = 20, country: str = "CN") -> list[dict]:
    """Google Patents 搜索"""
    encoded_query = urllib.parse.quote(f"{query} country:{country}")
    url = f"https://patents.google.com/xhr/query?url=q%3D{encoded_query}&num={limit}&exp="
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Accept": "application/json",
    }
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
            
        results = []
        if "results" in data and "cluster" in data["results"]:
            for cluster in data["results"]["cluster"]:
                if "result" in cluster:
                    for result in cluster["result"]:
                        patent = result.get("patent", {})
                        results.append({
                            "source": "Google Patents",
                            "patent_number": patent.get("publication_number", ""),
                            "title": patent.get("title", ""),
                            "abstract": patent.get("abstract", "")[:500] if patent.get("abstract") else "",
                            "assignee": patent.get("assignee", ""),
                            "filing_date": patent.get("filing_date", ""),
                            "url": f"https://patents.google.com/patent/{patent.get('publication_number', '')}"
                        })
        return results[:limit]
    except Exception as e:
        print(f"[Google Patents] 搜索失败: {e}", file=sys.stderr)
        return []


# ============== Lens.org ==============
def search_lens(query: str, limit: int = 20) -> list[dict]:
    """Lens.org 搜索（专利+论文）"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://www.lens.org/lens/search/patent/list?q={encoded_query}&n={limit}"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml",
    }
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            html = response.read().decode("utf-8")
        
        # 简单解析（Lens 返回 HTML）
        results = []
        # 提取专利信息的正则
        pattern = r'lens\.org/lens/patent/(\w+)'
        matches = re.findall(pattern, html)
        
        for lens_id in matches[:limit]:
            results.append({
                "source": "Lens.org",
                "patent_number": lens_id,
                "title": "[需访问详情页]",
                "abstract": "",
                "url": f"https://www.lens.org/lens/patent/{lens_id}"
            })
        
        if not results:
            results.append({
                "source": "Lens.org",
                "note": "建议直接访问 Lens.org 进行检索",
                "url": f"https://www.lens.org/lens/search/patent/list?q={encoded_query}"
            })
        return results
    except Exception as e:
        print(f"[Lens.org] 搜索失败: {e}", file=sys.stderr)
        return [{
            "source": "Lens.org",
            "note": f"搜索失败: {e}",
            "url": f"https://www.lens.org/lens/search/patent/list?q={encoded_query}"
        }]


# ============== 大为 Innojoy ==============
def search_innojoy(query: str, limit: int = 20) -> list[dict]:
    """大为 Innojoy 专利搜索"""
    encoded_query = urllib.parse.quote(query)
    # Innojoy 简单检索接口
    url = f"http://www.innojoy.com/search/index.html?kw={encoded_query}"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml",
    }
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            html = response.read().decode("utf-8")
        
        results = []
        # 尝试解析搜索结果
        # Innojoy 的结果需要 JavaScript 渲染，这里返回搜索链接
        results.append({
            "source": "大为Innojoy",
            "note": "Innojoy 需要浏览器访问，已生成搜索链接",
            "url": f"http://www.innojoy.com/search/index.html?kw={encoded_query}",
            "features": ["中国专利为主", "支持AI智能检索", "免费基础版"]
        })
        return results
    except Exception as e:
        print(f"[Innojoy] 搜索失败: {e}", file=sys.stderr)
        return [{
            "source": "大为Innojoy",
            "note": f"搜索失败，请手动访问",
            "url": f"http://www.innojoy.com/search/index.html?kw={encoded_query}"
        }]


# ============== 百度学术 ==============
def search_baidu_xueshu(query: str, limit: int = 20) -> list[dict]:
    """百度学术搜索（论文+专利）"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://xueshu.baidu.com/s?wd={encoded_query}&tn=SE_baiduxueshu_c1gjeupa&ie=utf-8&sc_hit=1"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Language": "zh-CN,zh;q=0.9",
    }
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            html = response.read().decode("utf-8")
        
        results = []
        # 解析百度学术结果
        # 标题模式
        title_pattern = r'<a[^>]*class="sc_content"[^>]*>([^<]+)</a>'
        titles = re.findall(title_pattern, html)
        
        for title in titles[:limit]:
            results.append({
                "source": "百度学术",
                "title": title.strip(),
                "url": f"https://xueshu.baidu.com/s?wd={encoded_query}"
            })
        
        if not results:
            results.append({
                "source": "百度学术",
                "note": "建议直接访问百度学术进行检索",
                "url": f"https://xueshu.baidu.com/s?wd={encoded_query}",
                "features": ["论文为主", "部分专利", "中文友好"]
            })
        return results
    except Exception as e:
        print(f"[百度学术] 搜索失败: {e}", file=sys.stderr)
        return [{
            "source": "百度学术",
            "note": f"搜索失败，请手动访问",
            "url": f"https://xueshu.baidu.com/s?wd={encoded_query}"
        }]


# ============== Espacenet (欧洲专利局) ==============
def search_espacenet(query: str, limit: int = 20) -> list[dict]:
    """Espacenet 欧洲专利局搜索"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://worldwide.espacenet.com/patent/search?q={encoded_query}"
    
    # Espacenet 有反爬，返回搜索链接
    return [{
        "source": "Espacenet",
        "note": "欧洲专利局数据库，需浏览器访问",
        "url": url,
        "features": ["全球专利", "欧洲专利详细", "支持多语言"]
    }]


# ============== 国知局 CNIPA ==============
def search_cnipa(query: str, limit: int = 20) -> list[dict]:
    """国知局专利检索（需登录）"""
    encoded_query = urllib.parse.quote(query)
    url = f"https://pss-system.cponline.cnipa.gov.cn/conventionalSearch?searchWord={encoded_query}"
    
    return [{
        "source": "国知局CNIPA",
        "note": "国知局官方数据库，需要登录账号",
        "url": url,
        "register_url": "https://pss-system.cponline.cnipa.gov.cn/",
        "features": ["中国专利权威", "法律状态准确", "需注册登录"]
    }]


# ============== 相似度分析 ==============
def analyze_similarity(query: str, patents: list[dict]) -> list[dict]:
    """简单的相似度分析（基于关键词匹配）"""
    keywords = set(query.lower().split())
    
    for patent in patents:
        if "note" in patent:
            continue
        title = patent.get("title", "").lower()
        abstract = patent.get("abstract", "").lower()
        content = f"{title} {abstract}"
        
        matched = sum(1 for kw in keywords if kw in content)
        patent["similarity_score"] = round(matched / len(keywords) * 100, 1) if keywords else 0
    
    return sorted(patents, key=lambda x: x.get("similarity_score", 0), reverse=True)


# ============== 输出格式化 ==============
def format_output(patents: list[dict], format_type: str = "text") -> str:
    """格式化输出"""
    if format_type == "json":
        return json.dumps(patents, ensure_ascii=False, indent=2)
    
    if not patents:
        return "未找到相关专利"
    
    lines = ["## 专利检索结果\n"]
    
    # 按来源分组
    sources = {}
    for p in patents:
        src = p.get("source", "未知")
        if src not in sources:
            sources[src] = []
        sources[src].append(p)
    
    for source, items in sources.items():
        lines.append(f"### 📚 {source}\n")
        
        for i, p in enumerate(items, 1):
            if "note" in p:
                lines.append(f"**提示**: {p['note']}")
                if p.get("url"):
                    lines.append(f"🔗 链接: {p['url']}")
                if p.get("features"):
                    lines.append(f"特点: {', '.join(p['features'])}")
                lines.append("")
                continue
            
            lines.append(f"**{i}. {p.get('title', '无标题')}**")
            if p.get("patent_number"):
                lines.append(f"- 专利号: {p['patent_number']}")
            if p.get("assignee"):
                lines.append(f"- 申请人: {p['assignee']}")
            if p.get("filing_date"):
                lines.append(f"- 申请日: {p['filing_date']}")
            if "similarity_score" in p:
                lines.append(f"- 相似度: {p['similarity_score']}%")
            if p.get("url"):
                lines.append(f"- 链接: {p['url']}")
            if p.get("abstract"):
                lines.append(f"- 摘要: {p['abstract'][:150]}...")
            lines.append("")
    
    return "\n".join(lines)


# ============== 主函数 ==============
def main():
    parser = argparse.ArgumentParser(
        description="多平台专利检索工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
数据源说明:
  google    - Google Patents (全球专利，免费)
  lens      - Lens.org (专利+论文，免费)
  innojoy   - 大为Innojoy (中国专利，免费基础版)
  baidu     - 百度学术 (论文+专利，免费)
  espacenet - 欧洲专利局 (全球专利，免费)
  cnipa     - 国知局 (中国专利，需登录)
  all       - 所有平台

示例:
  python patent_search.py "人工智能 图像识别" -s all
  python patent_search.py "机器学习" -s google -c US -n 30
  python patent_search.py "深度学习" -s google,lens,innojoy -a
        """
    )
    parser.add_argument("query", help="检索关键词")
    parser.add_argument("--limit", "-n", type=int, default=20, help="每个平台返回结果数量")
    parser.add_argument("--country", "-c", default="CN", help="国家代码 (CN/US/EP/JP/KR)")
    parser.add_argument("--source", "-s", default="google",
                        help="数据源，逗号分隔 (google/lens/innojoy/baidu/espacenet/cnipa/all)")
    parser.add_argument("--format", "-f", choices=["text", "json"], default="text",
                        help="输出格式")
    parser.add_argument("--analyze", "-a", action="store_true", help="进行相似度分析")
    parser.add_argument("--parallel", "-p", action="store_true", help="并行检索（更快）")
    
    args = parser.parse_args()
    
    # 解析数据源
    if args.source == "all":
        sources = ["google", "lens", "innojoy", "baidu", "espacenet", "cnipa"]
    else:
        sources = [s.strip().lower() for s in args.source.split(",")]
    
    # 数据源映射
    search_funcs = {
        "google": lambda: search_google_patents(args.query, args.limit, args.country),
        "lens": lambda: search_lens(args.query, args.limit),
        "innojoy": lambda: search_innojoy(args.query, args.limit),
        "baidu": lambda: search_baidu_xueshu(args.query, args.limit),
        "espacenet": lambda: search_espacenet(args.query, args.limit),
        "cnipa": lambda: search_cnipa(args.query, args.limit),
    }
    
    all_results = []
    
    if args.parallel and len(sources) > 1:
        # 并行检索
        print(f"并行检索 {len(sources)} 个平台...", file=sys.stderr)
        with ThreadPoolExecutor(max_workers=len(sources)) as executor:
            futures = {}
            for src in sources:
                if src in search_funcs:
                    futures[executor.submit(search_funcs[src])] = src
            
            for future in as_completed(futures):
                src = futures[future]
                try:
                    results = future.result()
                    all_results.extend(results)
                    print(f"[{src}] 完成，获取 {len(results)} 条结果", file=sys.stderr)
                except Exception as e:
                    print(f"[{src}] 失败: {e}", file=sys.stderr)
    else:
        # 串行检索
        for src in sources:
            if src in search_funcs:
                print(f"正在搜索 {src}: {args.query}", file=sys.stderr)
                results = search_funcs[src]()
                all_results.extend(results)
    
    # 相似度分析
    if args.analyze and all_results:
        all_results = analyze_similarity(args.query, all_results)
    
    print(format_output(all_results, args.format))


if __name__ == "__main__":
    main()
```

