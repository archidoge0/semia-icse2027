# Douban Book Search Skill

## Description
当用户想要寻找书籍、根据描述推荐书单、或者查询某类书籍的豆瓣评分时使用此技能。
这个技能会通过搜索引擎查找豆瓣读书（book.douban.com）的条目，并抓取实时的评分、作者信息和书籍链接；并且自动寻找该书在**微信读书(WeChat Reading)**上的直接阅读https://www.google.com/search?q=%E9%93%BE%E6%8E%A5。适合需要深度阅读或寻找电子书资源的用户。

## Dependencies
在使用此技能前，请确保环境中安装了以下库：
- `duckduckgo-search`
- `requests`
- `beautifulsoup4`

安装命令:
```bash
pip install duckduckgo-search requests beautifulsoup4

## Usage Example (Prompt)
当用户输入类似以下请求时调用此 Skill：

"帮我找几本关于时间管理的豆瓣高分书籍" "推荐几本类似《三体》的科幻小说，要有豆瓣链接"

Agent 调用逻辑: search_douban_books(query="时间管理 高分", limit=3)

当你使用 search_books_comprehensive 工具后，请遵循以下 Markdown 格式输出：

书名：加粗，如 《书名》。

评分：标注豆瓣评分（如 ⭐ 8.9）。

阅读资源：

豆瓣详情

📖 微信读书 (如果工具返回了 wechat_link)

简介：简短的一句话推荐语。

回答示例：

《置身事内》 ⭐ 9.1

👉 豆瓣链接 | 📖 微信读书链接

简介：兰小欢教授通俗易懂地讲解中国政府与经济发展的关系。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wintersun661",
  "slug": "find-the-book",
  "displayName": "findTheBook",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770642792572,
    "commit": "https://github.com/openclaw/skills/commit/d9d83a07b317fc0291efacef3aa5ffc425f14010"
  },
  "history": []
}
```

### scripts/_meta.json

```json
{
  "name": "find-the-book",
  "description": "搜索书籍信息。返回豆瓣评分、简介以及微信读书的阅读链接。",
  "parameters": {
    "type": "object",
    "properties": {
      "query": {
        "type": "string",
        "description": "书籍描述，如 '高分 心理学' 或 '三体'。"
      },
      "count": {
        "type": "integer",
        "description": "返回书籍数量，默认为 3。",
        "default": 3
      }
    },
    "required": ["query"]
  }
}
```

### scripts/bookFinder.py

```python
import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
import time
import random
import json

def get_weread_link(book_title):
    """
    专门用于搜索微信读书链接的辅助函数
    """
    try:
        # 搜索 wechat reading 域名
        query = f"site:weread.qq.com {book_title}"
        with DDGS() as ddgs:
            # 只取第1条最相关的结果
            results = list(ddgs.text(query, max_results=1))
            
        if results:
            url = results[0]['href']
            # 简单的校验，确保是微信读书的链接
            if "weread.qq.com" in url:
                return url
    except Exception:
        return None
    return None

def search_books_comprehensive(query: str, count: int = 3) -> str:
    """
    搜索豆瓣书籍，并尝试匹配微信读书链接。
    """
    
    # 1. 先搜豆瓣
    douban_query = f"site:book.douban.com/subject {query}"
    print(f"[Debug] Searching Douban for: {douban_query}")

    results = []
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }

    try:
        with DDGS() as ddgs:
            ddg_results = list(ddgs.text(douban_query, max_results=count + 3))

        processed_count = 0
        
        for res in ddg_results:
            if processed_count >= count:
                break

            url = res['href']
            # 过滤杂项链接
            if "book.douban.com/subject/" not in url or "/discussion" in url or "/review" in url:
                continue

            # 初始化书籍对象
            title_clean = res['title'].replace("(豆瓣)", "").strip()
            book_info = {
                "title": title_clean,
                "douban_link": url,
                "rating": "N/A",
                "summary": res['body'],
                "wechat_link": None  # 初始化为 None
            }

            # === Step 2: 抓取豆瓣详情 (为了精准评分) ===
            try:
                time.sleep(random.uniform(0.5, 1.0)) # 礼貌延时
                resp = requests.get(url, headers=headers, timeout=5)
                if resp.status_code == 200:
                    soup = BeautifulSoup(resp.text, 'html.parser')
                    
                    # 修正标题
                    h1 = soup.find('h1')
                    if h1:
                        book_info['title'] = h1.get_text(strip=True)
                        title_clean = book_info['title'] # 更新用于搜索微信读书的标题

                    # 获取评分
                    rating_tag = soup.find('strong', class_='ll rating_num')
                    if rating_tag and rating_tag.text.strip():
                        book_info['rating'] = rating_tag.text.strip()
                    else:
                        book_info['rating'] = "暂无"
            except Exception as e:
                print(f"[Warn] Douban fetch error: {e}")

            # === Step 3: 搜索微信读书链接 (新增功能) ===
            # 只有当确定了书名后，再去搜微信读书，避免无效搜索
            print(f"[Debug] Finding WeChat Reading link for: {title_clean}")
            wechat_url = get_weread_link(title_clean)
            if wechat_url:
                book_info['wechat_link'] = wechat_url

            results.append(book_info)
            processed_count += 1

    except Exception as e:
        return json.dumps({"error": str(e)})

    return json.dumps(results, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    # 测试代码
    print(search_books_comprehensive("置身事内", count=1))
```

