---
name: xiaohongshu
description: "XiaoHongShu (Little Red Book) data collection and interaction toolkit. Use when working with XiaoHongShu (小红书) platform for: (1) Searching and scraping notes/posts, (2) Getting user profiles and details, (3) Extracting comments and likes, (4) Following users and liking posts, (5) Fetching home feed and trending content. Automatically handles all encryption parameters (cookies, headers) including a1, webId, x-s, x-s-common, x-t, sec_poison_id, websectiga, gid, x-b3-traceid, x-xray-traceid. Supports guest mode and authenticated sessions via web_session cookie."
---

# Xiaohongshu Skill

小红书（XiaoHongShu / Little Red Book）数据采集和交互工具包。基于RedCrack纯Python逆向工程实现。

## Quick Start

### Installation

Dependencies are already installed:
```bash
pip install aiohttp loguru pycryptodome getuseragent
```

### Basic Usage

```python
import asyncio
import sys
sys.path.insert(0, r'C:\\Users\\Chocomint\\.openclaw\\workspace\\xiaohongshu\\scripts')

from request.web.xhs_session import create_xhs_session

async def main():
    # ✅ 推荐：不强制代理（有代理再填 proxy）
    # 说明：当前小红书接口经常对“未登录/游客”限制搜索能力。
    # 如果 search 报 code=-104（未登录无权限），请提供 web_session。
    xhs = await create_xhs_session(proxy=None, web_session="YOUR_WEB_SESSION_OR_NONE")

    # Search notes
    res = await xhs.apis.note.search_notes("美妆")
    data = await res.json()
    print(data)

    await xhs.close_session()

asyncio.run(main())
```

## Core Capabilities

### 1. Search & Discovery

**Search notes by keyword:**
```python
res = await xhs_session.apis.note.search_notes("口红")
```

**Get home feed (trending):**
```python
# 注意：get_homefeed 需要 category 参数
res = await xhs_session.apis.note.get_homefeed(
    xhs_session.apis.note.homefeed_category_enum.FOOD
)
```

**Get note detail:**
```python
# note_detail 需要 note_id + xsec_token（有时在搜索结果 item 里叫 xsec_token）
res = await xhs_session.apis.note.note_detail(note_id, xsec_token)
```

### 2. User Interactions

**Get user info:**
```python
res = await xhs_session.apis.auth.get_self_simple_info()
```

**Follow a user:**
```python
res = await xhs_session.apis.user.follow_user(user_id)
```

**Like a note:**
```python
res = await xhs_session.apis.note.like_note(note_id)
```

### 3. Comments

**Get comments for a note:**
```python
# comments 也需要 note_id + xsec_token
res = await xhs_session.apis.comments.get_comments(note_id, xsec_token)
```

## Configuration

### Proxy

代理不是硬性要求（本技能可以 `proxy=None` 运行）。但在以下情况建议使用代理：
- 网络环境不稳定/请求超时
- 频繁触发风控（例如 461）想换出口 IP 试试

**不使用代理：**
```python
xhs = await create_xhs_session(proxy=None, web_session=None)
```

**使用代理：**
```python
xhs = await create_xhs_session(
    proxy="http://127.0.0.1:7890",
    web_session="your_web_session_cookie"  # 需要登录能力时再提供
)
```

### Encryption Parameters

All encryption parameters are automatically generated:
- **Cookies**: a1, webId, acw_tc, web_session, sec_poison_id, websectiga, gid
- **Headers**: x-s, x-s-common, x-t, x-b3-traceid, x-xray-traceid

Configuration file: `scripts/request/web/encrypt/web_encrypt_config.ini`

## Session Management

### Guest Mode (No Login)
```python
xhs_session = await create_xhs_session(proxy="http://127.0.0.1:7890")
```

### Authenticated Mode (With Login)
```python
xhs_session = await create_xhs_session(
    proxy="http://127.0.0.1:7890",
    web_session="030037afxxxxxxxxxxxxxxxxxxxaeb59d5b4"  # Your cookie
)
```

### Close Session
```python
await xhs_session.close_session()
```

## Links & IDs (重要)

- 小红书笔记的公开标识通常是 **note_id（十六进制风格字符串）**，例如：`697cc945000000000a02cdad`。
- 这个 note_id **可以做数学意义的 16 进制→10 进制转换**，但那只是“另一种表示法”，**不会变成小红书的短数字 ID（类似 App Store 的 id741292507）**，也不会更适合拼接小红书链接。
- 我们通过接口得到的可直接打开的网页链接通常形如：
  - `https://www.xiaohongshu.com/explore/<note_id>?xsec_token=...&xsec_source=pc_search`
- **xhslink.com 短链**一般需要在 App/登录态里通过“分享→复制链接”获得；仅靠当前接口通常拿不到。

### 输出到聊天时的链接美化（推荐）
为了避免长链接难看，优先用**文本标签超链接**：
- Markdown：`[标题](https://www.xiaohongshu.com/explore/...)`

---

## Available APIs

All APIs are accessible via `xhs_session.apis.*`:

**Authentication (`apis.auth`):**
- `get_self_simple_info()` - Get current user info

**Notes (`apis.note`):**
- `search_notes(keyword)` - Search notes by keyword
- `get_homefeed(category)` - Get home feed
- `note_detail(note_id, share_token)` - Get note details
- `like_note(note_id)` - Like a note

**Comments (`apis.comments`):**
- `get_comments(note_id, share_token)` - Get note comments

**User (`apis.user`):**
- `follow_user(user_id)` - Follow a user
- `get_user_info(user_id)` - Get user details

## Example Workflows

### Workflow 1: Search and Extract Notes

```python
async def search_example():
    xhs_session = await create_xhs_session(proxy="http://127.0.0.1:7890")

    # Search for makeup tutorials
    res = await xhs_session.apis.note.search_notes("美妆教程")
    data = await res.json()

    for note in data['data']['items']:
        print(f"Title: {note['display_title']}")
        print(f"Author: {note['user']['nickname']}")
        print(f"Likes: {note['liked_count']}")
        print("---")

    await xhs_session.close_session()
```

### Workflow 2: Get Comments for Analysis

```python
async def comments_example():
    xhs_session = await create_xhs_session(proxy="http://127.0.0.1:7890")

    note_id = "64f1a2d30000000013003689"
    res = await xhs_session.apis.comments.get_comments(note_id, "")
    data = await res.json()

    for comment in data['data']['comments']:
        print(f"User: {comment['user']['nickname']}")
        print(f"Content: {comment['content']}")
        print(f"Likes: {comment['like_count']}")
        print("---")

    await xhs_session.close_session()
```

### Workflow 3: User Profile Analysis

```python
async def profile_example():
    xhs_session = await create_xhs_session(
        proxy="http://127.0.0.1:7890",
        web_session="your_cookie_here"
    )

    # Get self info
    res = await xhs_session.apis.auth.get_self_simple_info()
    data = await res.json()

    print(f"Username: {data['data']['user']['nickname']}")
    print(f"Followers: {data['data']['user']['follows']}")
    print(f"Fans: {data['data']['user']['fans']}")

    await xhs_session.close_session()
```

## Important Notes

1. **Proxy is required** for most operations due to XiaoHongShu's anti-scraping measures
2. **Rate limiting**: Be respectful with request frequency to avoid IP bans
3. **Authentication**: Some operations require login (web_session cookie)
4. **Legal compliance**: Use only for legitimate research and data analysis purposes

## Technical Details

Based on [RedCrack](https://github.com/Cialle/RedCrack) - Pure Python reverse engineering of XiaoHongShu's encryption algorithms.

**What's automatically handled:**
- Base64/Base58 custom encoding
- RC4/XOR encryption
- MD5/SHA256 hashing
- Custom signature generation (x-s, x-s-common)
- Dynamic cookie generation (a1, webId, sec_poison_id, etc.)

**No JavaScript runtime required** - All encryption is pure Python.

## Troubleshooting

### Connection errors
- Verify your proxy is running on the configured port
- Try different proxy servers if needed
- Check network connectivity

### 461 errors（风控/安全校验）
- 这通常不是代码语法问题，而是触发了小红书的风控/安全校验。
- 典型现象：`OtherStatusError: 461异常`，或者接口返回看似 success=true 但 HTTP=461。

应对建议：
- 降低频率/加随机 sleep、避免并发
- 换关键词/换 endpoint（例如先用搜索拿到 note_id + xsec_token，再查 detail）
- 使用稳定的登录态（web_session）
- 必要时更换代理出口

### 401/403 errors
- web_session 可能过期
- 小红书可能更新了风控参数/签名逻辑（需要更新逆向实现）

### Import errors
- Ensure all dependencies are installed: `pip install aiohttp loguru pycryptodome getuseragent`
- Check that the skill path is correct in `sys.path.insert()`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "chocomintx",
  "slug": "xiaohongshutools",
  "displayName": "小红书",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770095284943,
    "commit": "https://github.com/clawdbot/skills/commit/463702c9a8631c82823865eb141dafd8359c95d7"
  },
  "history": []
}
```

### scripts/request/web/apis/__init__.py

```python
from .auth import Authentication
from .comments import Comments
from .note import Note
from .user import User

class APIModule:
    def __init__(self, __session):
        self.auth = Authentication(__session)
        self.comments = Comments(__session)
        self.note = Note(__session)
        self.user = User(__session)
```

### scripts/request/web/apis/auth.py

```python
import asyncio
import random
import uuid

import aiohttp

from typing import Dict, TYPE_CHECKING
if TYPE_CHECKING:
    from request.web.xhs_session import XHS_Session

from loguru import logger

# from request.app.apis.app_scan_login import async_scan_login
#  request.app.apis.app_scan_pass_124 import async_scan_pass_124

class Authentication:
    def __init__(self, session: "XHS_Session"):
        self.session = session  # 保存会话引用

    async def scan_login(self, sid, did :str = None) -> bool:
        """扫码登录
        Args:
            did: 设备ID
            sid: 会话ID
        Returns:
            Dict: 登录结果
        """

        # 为session设置did和sid
        self.session._did = did if did else str(uuid.uuid4())
        self.session._sid = sid

        url = "https://edith.xiaohongshu.com/api/sns/web/v1/login/qrcode/create"
        data = {
            "qr_type": 1
        }
        response = await self.session.request(method="post", url=url, data=data)

        res_json = await response.json()
        qr_id = res_json["data"]["qr_id"]
        code = res_json["data"]["code"]

        
        post_api_at_times = random.randint(2, 5)

        for i in range(30):
            if i == post_api_at_times:
                raise ValueError("需自行接入APP扫码功能")
                # try:
                #     await async_scan_login(self.session._did, self.session._sid, qr_id, code, proxy=self.session._proxy_url)
                # except Exception as e:
                #     logger.error(f"扫码登录失败: {e}")
                #     raise Exception(f"扫码登录失败: {e}")


            url = "https://edith.xiaohongshu.com/api/sns/web/v1/login/qrcode/status"
            params = {
                "qr_id": qr_id,
                "code": code
            }
            response = await self.session.request(method="get", url=url, params=params)
            res_json = await response.json()
            if str(res_json["data"]["code_status"]) == "2":
                logger.success(f"扫码登录成功")
                return True
            else:
                await asyncio.sleep(1)
        raise ValueError("扫码登录失败")

    async def pass_scan_124(self, verifyType, verifyBiz, verifyUuid, sourceSite, did, sid) -> bool:
        """扫码登录
        Args:
            did: 设备ID 如果不填将自动使用扫码登录的did
            sid: 会话ID 如果不填将自动使用扫码登录的sid
            verifyType: 验证类型
            verifyBiz: 验证业务
            verifyUuid: 验证UUID
            sourceSite: 来源站点
        Returns:
            Dict: 登录结果
        """




        url = "https://edith.xiaohongshu.com/api/redcaptcha/v2/qr/init"
        data = {
            "verifyType": str(verifyType),
            "verifyUuid": str(verifyUuid),
            "verifyBiz": str(verifyBiz),
            "sourceSite": str(sourceSite)
        }
        response =  await self.session.request("post", url, data=data)
        res_json = await response.json()
        rid = res_json["data"]["rid"]
        
        post_api_at_times = random.randint(2, 5)
        for i in range(10):

            if i == post_api_at_times:
                raise ValueError("需自行接入APP扫码通过二维码功能")
                # try:
                #     await async_scan_pass_124(did, sid, verifyType, verifyBiz, verifyUuid, rid, proxy=self.session._proxy_url)
                # except Exception as e:
                #     # logger.error(f"通过安全二维码失败: {e}")
                #     raise Exception(f"通过安全二维码失败: {e}")


            url = "https://edith.xiaohongshu.com/api/redcaptcha/v2/qr/status/query"

            data = {
                "verifyType": verifyType,
                "verifyUuid": verifyUuid,
                "verifyBiz": verifyBiz,
                "sourceSite": sourceSite,
                "rid": rid
            }

            response =  await self.session.request("post", url, data=data)
            res_json = await response.json()
            if str(res_json["data"]["status"]) == "4": # 4: 已确认
                return True
            else:
                await asyncio.sleep(1)

    async def send_code(self, phone: str, zone: str = "86") -> aiohttp.ClientResponse:
        """发送验证码
        Args:
            phone: 手机号
            zone: 区号 目前不支持修改其他国家
        Returns:
            Dict: 发送结果
        """

        url = "https://edith.xiaohongshu.com/api/sns/web/v2/login/send_code"
        params = {
            "phone": phone,
            "zone": zone,
            "type": "login"
        }

        return await self.session.request(method="get", url=url, params=params)


    async def get_self_simple_info(self) -> aiohttp.ClientResponse:
        """获取当前登录用户简要信息
        Returns:
            Dict: 用户信息
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v2/user/me"
        return await self.session.request(method="get", url=url)
```

### scripts/request/web/apis/comments.py

```python
import asyncio
import aiohttp

from typing import Optional, TYPE_CHECKING
if TYPE_CHECKING:
    from request.web.xhs_session import XHS_Session  # 仅类型检查时导入



class Comments:
    """ 评论相关页面 """
    
    def __init__(self, session: "XHS_Session"):
        self.session = session

    # 获取笔记评论列表
    async def get_comments(self,  note_id: str, xsec_token: str, cursor: str = "", top_comment_id: str = "",  image_formats:str = "jpg,webp,avif") -> aiohttp.ClientResponse:
        """获取笔记评论列表

        Args:
            note_id: 笔记ID
            xsec_token: xsec_token
            cursor: 分页游标
            top_comment_id: ""
            image_formats: "jpg,webp,avif"

        Returns:
            评论列表数据
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v2/comment/page"
        params = {
            "note_id": note_id, 
            "cursor": cursor,         
            "top_comment_id": top_comment_id,
            "image_formats": image_formats,
            "xsec_token": xsec_token
            }
        
        return await self.session.request(method="get", url=url, params=params)

    # 获取子评论列表
    async def get_sub_comments(self, note_id: str, root_comment_id: str, num: int = 30, cursor: str = "") -> aiohttp.ClientResponse:
        """获取子评论列表

        Args:
            note_id: 笔记ID
            root_comment_id: 父评论ID
            num: 每页数量
            cursor: 分页游标

        Returns:
            子评论列表数据
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v2/comment/sub/page"
        params = {
            "note_id": note_id,
            "root_comment_id": root_comment_id,
            "num": num,
            "cursor": cursor
        }
        return await self.session.request("get", url, params)

    # 创建评论
    async def create_comment(self, note_id: str, content: str, at_users: Optional[list] = None) -> aiohttp.ClientResponse:
        """发表评论

        Args:
            note_id: 笔记ID
            content: 评论内容
            at_users: @用户列表

        Returns:
            评论创建结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/comment/post"
        data = {
            "note_id": note_id,
            "content": content,
            "at_users": at_users or []
        }
        return await self.session.request("post", url, data=data)

    # 回复评论
    async def reply_comment(self, note_id: str, comment_id: str, content: str, at_users: Optional[list] = None) -> aiohttp.ClientResponse:
        """回复评论

        Args:
            note_id: 笔记ID
            comment_id: 要回复的评论ID
            content: 回复内容
            at_users: @用户列表

        Returns:
            评论回复结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/comment/post"
        data = {
            "note_id": note_id,
            "content": content,
            "target_comment_id": comment_id,
            "at_users": at_users or []
        }
        return await self.session.request("post", url, data=data)

    # 删除评论
    async def delete_comment(self, note_id: str, comment_id: str) -> aiohttp.ClientResponse:
        """删除评论

        Args:
            note_id: 笔记ID
            comment_id: 要删除的评论ID

        Returns:
            删除结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/comment/delete"
        data = {
            "note_id": note_id,
            "comment_id": comment_id
        }
        return await self.session.request("post", url, data)

    # 点赞评论
    async def like_comment(self, note_id: str, comment_id: str) -> aiohttp.ClientResponse:
        """点赞评论 如果是二级评论，直接填写需要点赞的子评论ID即可

        Args:
            note_id: 笔记ID
            comment_id: 评论ID

        Returns:
            点赞结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/comment/like"
        data = {
            'note_id': note_id,
            'comment_id': comment_id
        }
        return await self.session.request(method="post", url=url, data=data)

    # 取消点赞评论
    async def cancel_like_comment(self, note_id: str, comment_id: str) -> aiohttp.ClientResponse:
        """取消点赞评论

        Args:
            note_id: 笔记ID
            comment_id: 评论ID

        Returns:
            取消点赞结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/comment/dislike"
        data = {
            "note_id": note_id,
            "comment_id": comment_id
        }
        return await self.session.request("post", url=url, data=data)

    # 获取笔记所有评论(包括子评论)
    async def get_all_comments(self, note_id: str, xsec_token: str, crawl_interval: int = 2, max_crawl_times: int = 3) -> str:
        """获取笔记所有评论(包括子评论)

        Args:
            note_id: 笔记ID
            xsec_token: xsec_token
            crawl_interval: 爬取间隔(秒)
            max_crawl_times: 最大爬取次数(防止死循环)

        Returns:
            所有评论列表
        """
        result = []
        comments_has_more = True
        comments_cursor = ""

        now_times = 0
        while comments_has_more and now_times < max_crawl_times:

            now_times += 1
            comments_res = await self.get_comments(note_id, xsec_token, comments_cursor)
            res_json = await comments_res.json()
            comments_json = res_json['data']
            comments_has_more = comments_json.get("has_more", False)
            comments_cursor = comments_json.get("cursor", "")
            comments = comments_json["comments"]

            print(f"获取到{len(comments)}条评论")

            for comment in comments:
                result.append(comment)
                # cur_sub_comment_count = int(comment["sub_comment_count"])
                # cur_sub_comments = comment["sub_comments"]
                # result.extend(cur_sub_comments)

                # sub_comments_has_more = comment["sub_comment_has_more"] and len(cur_sub_comments) < cur_sub_comment_count
                # sub_comment_cursor = comment["sub_comment_cursor"]

                # while sub_comments_has_more:
                #     page_num = 30
                #     sub_comments_res = await self.get_sub_comments(
                #         note_id,
                #         comment["id"],
                #         num=page_num,
                #         cursor=sub_comment_cursor
                #     )
                #     sub_comments = sub_comments_res["comments"]
                #     sub_comments_has_more = sub_comments_res["has_more"] and len(sub_comments) == page_num
                #     sub_comment_cursor = sub_comments_res["cursor"]
                #     result.extend(sub_comments)

                #     await asyncio.sleep(crawl_interval)

            await asyncio.sleep(crawl_interval)

        return f"笔记:{note_id}, 获取到{len(result)}"
    


```

### scripts/request/web/apis/note.py

```python
import asyncio
import aiohttp
import time
import random
import uuid
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from request.web.xhs_session import XHS_Session  # 仅类型检查时导入

def base36encode(number, alphabet='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    if not isinstance(number, int):
        raise TypeError('number must be an integer')

    base36 = ''
    sign = ''

    if number < 0:
        sign = '-'
        number = -number

    if 0 <= number < len(alphabet):
        return sign + alphabet[number]

    while number != 0:
        number, i = divmod(number, len(alphabet))
        base36 = alphabet[i] + base36

    return sign + base36

def get_search_id():
    e = int(time.time() * 1000) << 64
    t = int(random.uniform(0, 2147483646))
    return base36encode((e + t))

class HomeFeedCategory(Enum):
    """主页信息流分类的枚举"""
    # 推荐
    RECOMMEND = "homefeed_recommend"
    # 穿搭
    FASHION = "homefeed.fashion_v3"
    # 美食
    FOOD = "homefeed.food_v3"
    # 彩妆
    COSMETICS = "homefeed.cosmetics_v3"
    # 影视
    MOVIE_TV = "homefeed.movie_and_tv_v3"
    # 职场
    CAREER = "homefeed.career_v3"
    # 情感
    LOVE = "homefeed.love_v3"
    # 家居
    HOUSEHOLD = "homefeed.household_product_v3"
    # 游戏
    GAMING = "homefeed.gaming_v3"
    # 旅行
    TRAVEL = "homefeed.travel_v3"
    # 健身
    FITNESS = "homefeed.fitness_v3"


class Note:

    def __init__(self, session: "XHS_Session"):
        self.session = session  # 保存会话引用
        self.homefeed_category_enum = HomeFeedCategory # 给到外部使用


        # 点赞笔记
    async def like_note(self, note_id: str) -> aiohttp.ClientResponse:
        """点赞笔记

        Args:
            note_id: 笔记ID

        Returns:
            点赞结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/note/like"
        data = {
            "note_oid": note_id
        }
        return await self.session.request(method="post", url=url, data=data)

    # 获取笔记详情
    async def note_detail(self, note_id: str, xsec_token: str) -> aiohttp.ClientResponse:
        """获取笔记详情

        Args:
            note_id: 笔记ID
            xsec_token: xsec_token

        Returns:
            笔记详情结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/feed"
        data = {
            'source_note_id': note_id,
            'image_formats': ["jpg","webp","avif"],
            'extra':{"need_body_topic":"1"},
            'xsec_source':'pc_feed',
            'xsec_token':xsec_token
        }

        return await self.session.request(method="post", url=url, data=data)

    # 搜索笔记
    async def search_notes(self,keyword: str, page: int = 2, page_size: int = 20, sort: str = "general", note_type: int = 0) -> aiohttp.ClientResponse:
        """搜索笔记

        Args:
            keyword: 搜索关键词
            page: 页码  默认 1
            page_size: 每页大小 默认 20
            sort: 排序方式  默认 "general"
            note_type: 笔记类型 默认 0
        """
        uri = "https://edith.xiaohongshu.com/api/sns/web/v1/search/notes"
        data = {
            "keyword": keyword,
            "page": page,
            "page_size": page_size,
            "search_id": get_search_id(),
            "sort": sort,
            "note_type": note_type,
            "ext_flags": [],
            "geo": "",
            "image_formats": [
                "jpg",
                "webp",
                "avif"
            ]
        }
        return await self.session.request("post", url=uri, json=data)

    # 搜索用户笔记
    async def search_user_notes(self, user_id: str, num: int = 30, cursor: str = "") -> aiohttp.ClientResponse:
        """搜索用户笔记

        Args:
            user_id: 用户ID
            num: 数量  默认 30
            cursor: 游标 默认空
            sort: 排序方式  默认 "new"
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/user_posted"
        params = {
            "num": num,
            "cursor": cursor,
            "user_id": user_id,
            "image_formats": "jpg,webp,avif",
            # "xsec_token": "ABYdlTOd3-PPBne2xHkKi1fRfNr-8noY9mu5DEZ3X0rZs=",
            "xsec_source": "pc_feed"
        }
        return await self.session.request("get", url=url, params=params)

    # 进入笔记 - 上报系统
    async def enter_metrics_report(self, note_id: str, note_type: int, request_id : str, viewer_id: str, author_id: str) -> aiohttp.ClientResponse:
        """进入笔记

        Args:
            note_id: 笔记ID
            note_type: 笔记类型 1 普通笔记 2 视频笔记
            request_id: 请求ID (UUID4)
            viewer_id: 观看者ID
            author_id: 作者ID

        Returns:
            进入笔记结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/note/metrics_report"
        data = {
            "note_id": note_id,
            "note_type": note_type,
            "report_type": 3,
            "stress_test": False,
            "trace": {
                "request_id": request_id
            },
            "viewer": {
                "user_id": viewer_id,
                "followed_author": 0
            },
            "author": {
                "user_id": author_id
            },
            "interaction": {
                "like": 0,
                "collect": 0,
                "comment": 0,
                "comment_read": 0
            },
            "note": {
                "stay_seconds": 0
            },
            "other": {
                "platform": "web"
            }
        }
        return await self.session.request("post", url=url, data=data)

    # 退出笔记 - 上报系统
    async def exit_metrics_report(self, note_id: str, note_type: int, request_id : str, viewer_id: str, author_id: str, stay_seconds: int) -> aiohttp.ClientResponse:
        """退出笔记

        Args:
            note_id: 笔记ID
            note_type: 笔记类型 1 普通笔记 2 视频笔记
            request_id: 请求ID (UUID4)
            viewer_id: 观看者ID
            author_id: 作者ID
            stay_seconds: 停留时间 秒

        Returns:
            退出笔记结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/note/metrics_report"
        data = {
            "note_id": note_id,
            "note_type": note_type,
            "report_type": 2,
            "stress_test": False,
            "trace": {
                "request_id": request_id
            },
            "viewer": {
                "user_id": viewer_id,
                "followed_author": 0
            },
            "author": {
                "user_id": author_id
            },
            "interaction": {
                "like": 0,
                "collect": 0,
                "comment": 0,
                "comment_read": 1
            },
            "note": {
                "stay_seconds": stay_seconds
            },
            "other": {
                "platform": "web"
            }
        }
        return await self.session.request("post", url=url, data=data)

    # 增加笔记阅读数
    async def add_note_readnum(self, note_id: str, xsec_token: str) -> aiohttp.ClientResponse:
        """增加笔记阅读数

        Args:
            note_id: 笔记ID
            xsec_token: xsec_token

        Returns:
            增加阅读数结果
        """

        user_info_res = await self.session.apis.auth.get_self_simple_info()
        viewer_id = user_info_res.json()["data"]["user_id"]

        note_detail_res = await self.note_detail(note_id, xsec_token)
        note_card = note_detail_res.json()["data"]["items"][0]["note_card"]
        author_id = note_card['user']['user_id']
        note_type = 1 if note_card['type'] == "normal" else 2

        request_id = str(uuid.uuid4())

        enter_note_res = await self.enter_metrics_report(note_id=note_id, note_type=note_type, request_id=request_id, viewer_id=viewer_id, author_id=author_id)

        if random.choice([True, False]):
            return enter_note_res

        stay_seconds = random.randint(3, 15)
        await asyncio.sleep(stay_seconds)

        exit_note_res = await self.exit_metrics_report(note_id=note_id, note_type=note_type, request_id=request_id, viewer_id=viewer_id, author_id=author_id, stay_seconds=stay_seconds)
        return exit_note_res

    # 推荐页
    async def get_homefeed(self, category: HomeFeedCategory, cursor_score: str = "", note_index: int = 0) -> aiohttp.ClientResponse:
        """刷推荐页

        Args:
            category(HomeFeedCategory): 分类
            cursor_score(str): 类似游标， 在上一页返回结果中
            note_index(int): 笔记索引， 不知道怎么算的 一直往上加就好
        """

        url = "https://edith.xiaohongshu.com/api/sns/web/v1/homefeed"
        data = {
            "cursor_score": cursor_score,
            "num": 25,
            "refresh_type": 1,
            "note_index": note_index,
            "unread_begin_note_id": "",
            "unread_end_note_id": "",
            "unread_note_count": 0,
            "category": category.value,
            "search_key": "",
            "need_num": 10,
            "image_formats": [
                "jpg",
                "webp",
                "avif"
            ],
            "need_filter_image": False
        }
        return await self.session.request("post", url=url, data=data)

```

### scripts/request/web/apis/user.py

```python
import aiohttp

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from request.web.xhs_session import XHS_Session  # 仅类型检查时导入




class User:
    def __init__(self, session: "XHS_Session"):
        self.session = session  # 保存会话引用

    # 关注用户
    async def follow_user(self, target_user_id: str) -> aiohttp.ClientResponse:
        """关注用户

        Args:
            target_user_id: 目标用户ID

        Returns:
            点赞结果
        """
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/user/follow"
        data = {
            "target_user_id": target_user_id
        }
        return await self.session.request(method="post", url=url, data=data)

```

### scripts/request/web/encrypt/config.py

```python
import configparser
import os

class Config:
    def __init__(self):
        self.config = configparser.ConfigParser()
        # 获取当前文件的目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        config_path = os.path.join(current_dir, 'web_encrypt_config.ini')
        self.config.read(config_path, encoding='utf-8')

    def get(self, section: str, key: str, fallback=None):
        """
        获取配置项的通用方法
        """
        return eval(self.config.get(section, key, fallback=fallback))

# 单例模式
xhs_config = Config()
```

### scripts/request/web/encrypt/cookie/a1_and_webId.py

```python
import time
import random

from request.web.encrypt.config import xhs_config
from units.fuck_reverse_crypto.hash_functions import crc32_encode, md5_encode

class XHS_A1_And_WebId_Encrypt:
    """小红书 cookie -> a1 & webId 加密实现类
    
    a1: 时间戳 + 随机数 + 对它们的 crc32 验证
    webId: md5(a1)
    """
    
    def __init__(self):
        self.__VALID_CHARS = xhs_config.get("A1_ENCRYPT", "VALID_CHARS")
        self.__TRACE_ID_LENGTH = xhs_config.get("A1_ENCRYPT", "TRACE_ID_LENGTH")
        self.__GET_PLAT_FROM_CODE = xhs_config.get("XHS_VERSION", "GET_PLAT_FROM_CODE")

    def encrypt_cookie_a1_and_webId(self) -> tuple[str, str]:
        """生成 a1 & webId 加密字符串
        
        整个加密过程包括以下步骤：
        1. 取当前时间戳，转换为 16 进制字符串
        2. 从指定字符串随机取 30 个字符
        3. 将时间戳和随机字符串拼接
        4. 计算拼接字符串的 CRC32 值
        5. 将拼接字符串和 CRC32 值拼接，并截取前 52 位
        
        Returns:
            str: 加密后的 cookie -> a1 字符串
            str: 加密后的 cookie -> webId 字符串
        """
        
        hex_data = hex(int(time.time() * 1000))[2:]

        random_string = ''.join(random.choices(self.__VALID_CHARS,  k=self.__TRACE_ID_LENGTH))

        text = (hex_data + random_string + str(self.__GET_PLAT_FROM_CODE) + "0" + "000")

        # CRC32 校验
        crc32 = crc32_encode(text)
        
        a1 = (text + str(crc32))[:52]
        webId = md5_encode(a1)
        return a1, webId
```

### scripts/request/web/encrypt/cookie/gid_webprofile_data.py

```python
import json
import base64
from Crypto.Cipher import DES
from request.web.encrypt.config import xhs_config

class XHS_Gid_Webprofile_Data_Encrypt:
    """小红书 获取gid所需要的data 加密实现类
    https://as.xiaohongshu.com/api/sec/v1/shield/webprofile -> data 加密
    """

    def __init__(self):
        # 加载加密相关配置
        self.__DES_KEY = xhs_config.get('GID_ENCRYPT', 'DES_KEY').encode()
        self.__URL = xhs_config.get('GID_ENCRYPT', 'URL')
        self.__PLATFORM = xhs_config.get('GID_ENCRYPT', 'DATA_PALTFORM')
        self.__SDK_VERSION = xhs_config.get('GID_ENCRYPT', 'DATA_SDK_VERSION')
        self.__SVN = xhs_config.get('GID_ENCRYPT', 'DATA_SVN')

    @staticmethod
    def zero_pad(data: bytes, block_size: int = 8) -> bytes:
        """使用零填充到块大小的倍数"""
        pad_len = block_size - len(data) % block_size
        return data + b'\x00' * pad_len

    def __encrypt_profileData(self, fp: dict) -> str:
        """加密 profileData 字段"""
        fp_jsonify = json.dumps(fp, separators=(',', ':'), ensure_ascii=False)
        fp_base64 = base64.b64encode(fp_jsonify.encode())
        cipher = DES.new(self.__DES_KEY, DES.MODE_ECB)
        ciphertext = cipher.encrypt(self.zero_pad(fp_base64))
        return ciphertext.hex()

    def gen_gid_webprofile_data(self, fp: dict) -> tuple[str, dict]:
        """生成获取gid所需要的data参数

        Args:
            fp (dict): 指纹数据

        Returns:
            tuple[str, dict]: (请求地址, 请求参数)
        """
        data = {
            "platform": self.__PLATFORM,
            "profileData": self.__encrypt_profileData(fp),
            "sdkVersion": self.__SDK_VERSION,
            "svn": self.__SVN
        }
        return self.__URL, data

```

### scripts/request/web/encrypt/cookie/websectiga.py

```python
import base64
import json
import re

class XHS_Websectiga_Encrypt:
    """小红书 websectiga 解密实现类
    https://as.xiaohongshu.com/api/sec/v1/shield/webprofile -> data 加密
    """

    def __init__(self):
        # 预留配置加载入口（如有配置项可在此处加载并大写+双下划线隐藏）
        pass

    @staticmethod
    def __get_jsvmpdata(js_text: str) -> tuple[str, dict]:
        """提取 b 和 d 字段"""
        b = re.search(r'"b":"(.*?)",', js_text).group(1)
        d = re.search(r'"d":(.*?)\}\)', js_text).group(1)
        return b, json.loads(d)

    @staticmethod
    def __decode_jsvmp_to_logic_list(encoded_str: str) -> list[list[int]]:
        """Base64 解码并转为逻辑列表"""
        padding = len(encoded_str) % 4
        if padding:
            encoded_str += '=' * (4 - padding)
        decoded_str = base64.b64decode(encoded_str).decode('utf-8')
        result = []
        current_chunk = []
        for char in decoded_str:
            if len(current_chunk) == 5:
                result.append(current_chunk)
                current_chunk = []
            char_code = ord(char)
            current_chunk.append(char_code - 1)
        if current_chunk:
            result.append(current_chunk)
        return result

    def gen_websectiga(self, js_text: str) -> str:
        """
        Args:
            js_text (str): 请求 Post https://as.xiaohongshu.com/api/sec/v1/scripting -> json[data][data] 中提取

        Returns:
            str: 解密jsvmp后的websectiga

        """
        b, d = self.__get_jsvmpdata(js_text)
        decode_logic_list = self.__decode_jsvmp_to_logic_list(b)
        tatget_decode_list = decode_logic_list[d[92]:d[93]+1]
        key = [d[tatget_decode_list[675+i][2]] for i in range(0, 128, 2)]
        decode_key = [chr(key[i+j]) for i in range(56, -1, -8) for j in range(8)]
        return "".join(decode_key)
```

### scripts/request/web/encrypt/decrypt_xs_xsc.py

```python
import urllib.parse
import json

CUSTOM_BASE64_ALPHABET = 'ZmserbBoHQtNP+wOcza/LpngG8yJq42KWYj0DSfdikx3VT16IlUAFM97hECvuRX5'


def base64_to_triplet(encoded, alphabet):
	"""将4个Base64字符解码为3字节的数值"""
	if len(encoded) < 4:
		return 0

	val = 0
	for char in encoded:
		if char == '=':
			break
		index = alphabet.index(char)
		val = (val << 6) + index

	# 填充到24位
	val <<= (6 * (4 - len(encoded)))
	return val


def b64_decode(encoded):
	"""解码自定义Base64字符串"""
	alphabet = CUSTOM_BASE64_ALPHABET
	result = []

	# 移除所有填充字符，但需要记录原始长度
	clean_encoded = encoded.replace('=', '')
	padding_count = len(encoded) - len(clean_encoded)

	# 处理每个4字符块
	for i in range(0, len(clean_encoded), 4):
		chunk = clean_encoded[i:i + 4]
		triplet_value = base64_to_triplet(chunk, alphabet)

		# 提取3个字节
		byte1 = (triplet_value >> 16) & 0xFF
		byte2 = (triplet_value >> 8) & 0xFF
		byte3 = triplet_value & 0xFF

		result.extend([byte1, byte2, byte3])

	# 根据填充调整结果长度
	if padding_count == 1:
		result.pop()  # 移除最后一个字节
	elif padding_count == 2:
		result = result[:-2]  # 移除最后两个字节

	return result


def decode_utf8(byte_array):
	"""将字节数组解码为URL编码的字符串"""
	result = []
	for byte in byte_array:
		if 32 <= byte <= 126 and byte not in [37]:  # 可打印ASCII字符，除了%
			result.append(chr(byte))
		else:
			# URL编码格式
			result.append(f'%{byte:02X}')

	return ''.join(result)


def decode_p(encoded_data):
	"""完整的解密函数"""
	# 1. 自定义Base64解码
	byte_array = b64_decode(encoded_data)

	# 2. 解码为URL编码字符串
	url_encoded_str = decode_utf8(byte_array)

	# 3. URL解码
	json_str = urllib.parse.unquote(url_encoded_str)

	# 4. 解析JSON
	try:
		return json.loads(json_str)
	except json.JSONDecodeError:
		return json_str


# 使用示例
if __name__ == "__main__":
	# 假设这是编码后的p值
	encoded_p = "2UQAPsHC+aIjqArjwjHjNsQhPsHCH0rjNsQhPaHCH0c1Pjh9HjIj2eHjwjQgynEDJ74AHjIj2ePjwjQhyoPTqBPT49pjHjIj2ecjwjHFN0qEN0ZjNsQh+aHCH0rEw/HAwn+Y+Aqly9T64oGhyopdP0+hJnRU2oSl8BlD2gm92nQkqAbx+/ZIPeZl+eWEweqjNsQh+jHCHjHVHdW7H0ijHjIj2eWjwjQQPAYUaBzdq9k6qB4Q4fpA8b878FSet9RQzLlTcSiM8/+n4MYP8F8LagY/P9Ql4FpUzfpS2BcI8nT1GFbC/L88JdbFyrSiafp/cDMra7pFLDDAa7+8J7QgabmFz7Qjp0mcwp4fanD68p40+fp8qgzELLbILrDA+9p3JpH9LLI3+LSk+d+DJfpSL98lnLYl49IUqgcMc0mrcDShtMmozBD6qM8FyFSh8o+h4g4U+obFyLSi4nbQz/+SPFlnPrDApSzQcA4SPopFJeQmzBMA/o8Szb+NqM+c4ApQzg8Ayp8FaDRl4AYs4g4fLomD8pzBpFRQ2ezLanSM+Skc47Qc4gcMag8VGLlj87PAqgzhagYSqAbn4FYQy7pTanTQ2npx87+8NM4L89L78p+l4BL6ze4AzB+IygmS8Bp8qDzFaLP98Lzn4AQQzLEAL7bFJBEVL7pwyS8Fag868nTl4e+0n04ApfuF8FSbL7SQyrLUtASrpLS92dDFa/YOanS0+Mkc4FbQ4fSM+Bu6qFzP8oP9Lo4naLP78p+D+9pxcpPFaLp9qA++qDMFpd4panSDqA+AN7+hnDESyp8FGf+p8np8pd49ag88Gn+S8np/4g49/BEmqM+M4MmQ2BlFagYyL9RM4FRdpd4Iq7HFyBppN9L9/o8Szbm7zDS987PlqfRAPLzyyLSk+7+xGfRAP94UzDSbPBLALoz9anSjLDRl4FROqgziagYSq7Yc4A4QyrbSpSmFyrSiN7+8qgz/z7b72nMc4FzQ4DS3a/+Q4ezYzMPFnaRSygpFyDSkJgQQzLRALM8F2DQ6zDF6wg8Sy0Sy4DSkzLEo4gzCqdpFJrS94fLALozp/7mN8p88+g+nqBMTanYdqM8DPo+3Lozcqob7JFSePBLI4g4manTd8gYxLd4Q4fpSLAq68n8n4b+QPA4Ay7b74LEDLSmQyrYIaL+dq7Y+89p3GaRSnLc9qMSc4bbQyLF6a/+g/pkl4BbQPAzpanV98p4/qBlFy0pAPb8FqDS3pfSILoqMLBMw8n8gO/FjNsQhwaHCN/HM+AZM+eGUPaIj2erIH0iINsQhP/rjwjQ1J7QTGnIjKc=="

	# 解码
	decoded_p = decode_p(encoded_p)
	print(decoded_p)
```

### scripts/request/web/encrypt/header/X_B3.py

```python
import random
from request.web.encrypt.config import xhs_config


class XHS_XB3_Encrypt:
    """小红书 x-b3-traceid 加密实现类
    
    用于生成小红书API请求所需的 x-b3-traceid 加密头。
    生成规则: 从 abcdef0123456789 中随机选择16个字符组成字符串。
    """

    def __init__(self):
        """初始化加密器，从配置文件读取必要的加密参数"""
        self.__VALID_CHARS = xhs_config.get("XB1_ENCRYPT", "VALID_CHARS")
        self.__TRACE_ID_LENGTH = xhs_config.get("XB1_ENCRYPT", "TRACE_ID_LENGTH")


    def encrypt_header_xb3(self) -> str:
        """生成 x-b3-traceid 加密字符串"""
        return ''.join(random.choices(self.__VALID_CHARS,  k=self.__TRACE_ID_LENGTH))
    
```

### scripts/request/web/encrypt/header/X_S.py

```python
import hashlib
import json
import random
import time
import urllib.parse
from request.web.encrypt.config import xhs_config
from request.web.encrypt.xhs_diy_encode import encode_utf8, b64_encode


class XHS_XS_Encrypt:
    """
    小红书XS加密实现类
    
    用于生成小红书API请求所需的X-S加密头。
    加密过程包括：MD5哈希、Base64编码和AES加密等多个步骤。  
    """
    
    def __init__(self):
        """初始化加密器，从配置文件读取必要的加密参数
        """
        # 加载其他加密参数
        self.__appID = xhs_config.get('XHS_VERSION', 'APP_ID')
        self.__base58_table = xhs_config.get('XS_ENCRYPT', 'BASE58_TABLE')
        self.__os_system = xhs_config.get('XHS_VERSION', 'OS_SYSTEM')
        self.__language_version = xhs_config.get('XHS_VERSION', 'LANGUAGE_VERSION')
        self.__base64_table = xhs_config.get('XHS_VERSION', 'BASE64_TABLE')
        self.__xorkey = xhs_config.get('XS_ENCRYPT', 'XOR_KEY')

    def __base58_encode(self, data):
        num = int.from_bytes(data, byteorder='big')
        
        encoded = []
        while num > 0:
            num, remainder = divmod(num, 58)
            encoded.append(self.__base58_table[remainder])
        
        # 处理前导零字节
        leading_zeros = len(data) - len(data.lstrip(b'\x00'))
        encoded.extend([self.__base58_table[0]] * leading_zeros)
        
        return ''.join(reversed(encoded))

    def __encrypt_headers_x3(self, cookie_a1: str, cookie_loadts: int, uri: str="", params: dict = None, data: dict = None) -> str:

        if params:
            query_string = urllib.parse.urlencode(params).replace('%2C', ',')
            uri = f"{uri}?{query_string}"
        
        if data is not None:
            data_str = json.dumps(data, separators=(",", ":"))
            uri = uri + data_str


        # 计算md5
        md5_url = hashlib.md5(uri.encode()).hexdigest()

        encrypt_part1_4 = [119, 104, 96, 41]

        random_num = int(random.random() * 4294967295)
        encrypt_part2_4 = list(random_num.to_bytes(4, byteorder='little'))

        timestamp = int(time.time() * 1000)
        byte_list = list(timestamp.to_bytes(8, byteorder='little'))
        byte_list[0] = (sum(byte_list[1:5]) & 255) + sum(byte_list[5:8]) & 0xFF
        encrypt_part3_8 = [i^41 for i in byte_list]

        encrypt_part4_8 = list(cookie_loadts.to_bytes(8, byteorder='little'))
        # print(encrypt_part4_8)
        # 随机值1-99
        num = int(random.random() * 99) + 1
        encrypt_part5_4 = list(num.to_bytes(4, byteorder='little'))

        # Object.getOwnPropertyNames(window) # window对象属性数量
        num = 1293 
        encrypt_part6_4 = list(num.to_bytes(4, byteorder='little'))

        # 拼接后uri的长度
        num = len(uri.encode("utf-8"))
        encrypt_part7_4 = list(num.to_bytes(4, byteorder='little'))

        encrypt_part8_8 = [b ^ (random_num & 255) for b in bytes.fromhex(md5_url)][0:8]

        byte_array = list(cookie_a1.encode('utf-8'))
        encrypt_part9_53 = [len(byte_array)] + byte_array

        byte_array = list(self.__appID.encode('utf-8'))
        encrypt_part10_11 = [len(byte_array)] + byte_array

        encrypt_part11_16 = [1, (random_num & 255) ^ 115, 249, 83, 103, 103, 201, 181, 131, 99, 94, 7, 68, 250, 132, 21]

        encrypt_124_old = encrypt_part1_4 + encrypt_part2_4 + encrypt_part3_8 + encrypt_part4_8 + encrypt_part5_4 + encrypt_part6_4 + encrypt_part7_4 + encrypt_part8_8 + encrypt_part9_53 + encrypt_part10_11 + encrypt_part11_16

        # 加密
        encrypt_124_new = [i^j for i, j in zip(encrypt_124_old, self.__xorkey)]
        encoded_str = "mns0101_" + self.__base58_encode(bytes(encrypt_124_new))
        return encoded_str


    def encrypt_headers_xs(self, cookie_a1: str, cookie_loadts: int, uri: str="", params: dict = None, data: dict = None) -> str:
        """
        Args:
            cookie_a1: Cookie中的a1值
            cookie_loadts: Cookie中的loadts(请求网页的时间戳)
            uri: 请求的url路径，例如 "/api/sns/web/v1/homefeed"
            params: get请求参数字典
            data: post请求数据字典
        Returns:
            str: 加密后的X-S字符串，格式为 "XYS_XXXXXXXXXXXXXXXXX"
        """
        
        p = {
            'x0' : self.__language_version,
            'x1' : self.__appID,
            'x2' : self.__os_system,
            'x3' : self.__encrypt_headers_x3(cookie_a1, cookie_loadts, uri, params, data),
            'x4' : "" if data is None else "object"
        }
        p_base64_encoded = b64_encode(
            encode_utf8(
                    urllib.parse.quote(
                        json.dumps(p, separators=(",", ":")), safe="-_.!~*'()")
                )
            , self.__base64_table)
        return "XYS_" + p_base64_encoded 

```

### scripts/request/web/encrypt/header/X_S_Common.py

```python
import json
import urllib.parse

from Crypto.Cipher import ARC4

from request.web.encrypt.config import xhs_config
from units.fuck_reverse_crypto.bitwise_operations import unsigned_right_shift
from request.web.encrypt.xhs_diy_encode import encode_utf8, b64_encode

class XHS_XSC_Encrypt:
    """小红书 x-s-common 加密实现类
    
    一个大字典拼来拼去 最后+魔改base64编码
    """
    def __init__(self):
        self.__plat_from_code = xhs_config.get('XHS_VERSION', 'GET_PLAT_FROM_CODE')
        self.__language_version = xhs_config.get('XHS_VERSION', 'LANGUAGE_VERSION')
        self.__os_system = xhs_config.get('XHS_VERSION', 'OS_SYSTEM')
        self.__app_id = xhs_config.get('XHS_VERSION', 'APP_ID')
        self.__artifact_version = xhs_config.get('XHS_VERSION', 'ARTIFACT_VERSION')
        self.__base64_table = xhs_config.get('XHS_VERSION', 'BASE64_TABLE')
        # b1相关
        self.__b1_key = xhs_config.get('XSC_ENCRYPT', 'B1_RC4_KEY').encode()

    @staticmethod
    def __diy_mrc(e):
        """私有方法：计算自定义 mrc"""
        
        def jsint(num):
            """js int 转换 不转换的话 异或结果会不正确"""
            return num % (2**32) if num >= 2**31 else num - 2**32
            
            
        """生成mrc表"""
        mrc_list = []
        for i in range(255, -1, -1):
            j = i
            for _ in range(8, 0, -1):
                j = unsigned_right_shift(j, 1) ^ 0xedb88320 if j & 1 else unsigned_right_shift(j, 1)
            mrc_list.insert(0, unsigned_right_shift(j, 0))
        
        """计算最终结果"""
        i = -1
        for r in e:
            i = mrc_list[255 & i ^ ord(r)] ^ unsigned_right_shift(i, 8)
        return -1 ^ jsint(i) ^ 0xedb88320

    def __encrypt_b1(self, fp):
        """私有方法：加密b1
            args:
                fp: fp字典
            returns:
                str: 生成的b1
        """

        b1_fp = {
            "x33": fp['x33'],
            "x34": fp['x34'],
            "x35": fp['x35'],
            "x36": fp['x36'],
            "x37": fp['x37'],
            "x38": fp['x38'],
            "x39": fp['x39'],
            "x42": fp['x42'],
            "x43": fp['x43'],
            "x44": fp['x44'],
            "x45": fp['x45'],
            "x46": fp['x46'],
            "x48": fp['x48'],
            "x49": fp['x49'],
            "x50": fp['x50'],
            "x51": fp['x51'],
            "x52": fp['x52'],
            "x82": fp['x82'],
        }

        b1_fp_jsonify = json.dumps(b1_fp, separators=(',', ':'), ensure_ascii=False)
        cipher = ARC4.new(self.__b1_key)
        ciphertext = cipher.encrypt(b1_fp_jsonify.encode('utf-8')).decode('latin1')
        encoded_url = urllib.parse.quote(ciphertext,safe="!*'()~_-")
        b = []
        for c in encoded_url.split('%')[1:]:
            chars = list(c)
            b.append(int(''.join(chars[:2]), 16))
            [b.append(ord(j)) for j in chars[2:]]
        b1 = b64_encode(bytearray(b), "ZmserbBoHQtNP+wOcza/LpngG8yJq42KWYj0DSfdikx3VT16IlUAFM97hECvuRX5")
        return b1 

    def encrypt_headers_xsc(self, cookie_a1: str, fp: dict) -> str:
        """生成x-s-common加密字符串
        
        整个加密过程包括以下步骤：
        1. 组合字典
        2. 将字典转换为json字符串
        3. 将json字符串进行魔改base64编码

        Args:
            cookie_a1: 用户cookie中的a1值
            fp: fp字典

        Returns:
            str: 加密后的 x-s-common 字符串
        """
        localStorage_b1 = self.__encrypt_b1(fp)

        source_text = {
            's0' : self.__plat_from_code,
            's1' : "", # JS写死的空值
            'x0' : "1", # localStorage.getItem("b1b1")
            'x1' : self.__language_version,
            'x2' : self.__os_system,
            'x3' : self.__app_id,
            'x4' : self.__artifact_version,
            'x5' : cookie_a1,
            'x6' : "", # JS写死的空值 之前版本是XS
            'x7' : "", # JS写死的空值 之前版本是XT
            'x8' : localStorage_b1, # localStorage.getItem("b1")
            'x9' : int(self.__diy_mrc("" + "" + localStorage_b1)),
            'x10': fp["x39"], # 计次 调用一次api 就加1。                            (经过测试可以写死)
            'x11': "normal" # JS写死的空值
        }
        
        p_base64_encoded = b64_encode(
            encode_utf8(
                urllib.parse.quote(
                        json.dumps(source_text, separators=(",", ":"), ensure_ascii=False), safe="-_.!~*'()"
                    )
                )
            , self.__base64_table)
        return p_base64_encoded

   


```

### scripts/request/web/encrypt/header/X_Xray.py

```python
import random
import math
import time

class XHS_Xray_Encrypt:
    """小红书 x-xray 加密实现类
    
    时间戳+随机数 乱七八糟一顿算出的32位的16进制字符串
    需要注意的是，每次调用 get_seq 方法，加密中有一个数值会加1。怀疑跟X-S-Common中的X10类似。
    """
    
    def __init__(self):
        self.__seq = self.__xb3_random(23)

    @staticmethod
    def __xb3_random(e: int) -> int:
        """生成随机数 e为指数"""
        return math.floor(random.random() * math.pow(2, e))

    def __get_seq(self) -> int:
        """获取 seq"""
        self.__seq = self.__seq + 1
        return self.__seq
    
    def encrypt_headers_xray(self) -> str:
        """生成x-xray加密字符串
        注意这个方法要在x-t之前调用
        整个加密过程包括以下步骤：
        1. 时间戳左移23位
        2. 与一个随机数异或，这个随机数第一次调用即确定，每次调用get_seq()会加1
        3. 将结果转换为16进制字符串并填充到16位长度
        4. 用随机数生成16进制字符串并填充到16位长度
        5. 将两个16进制字符串拼接
        Returns:
            str: 加密后的 x-xray-traceid 字符串
        """
        
        seq = self.__get_seq()
        part1 = hex(int(time.time() * 1000) << 23 | seq)[2:].zfill(16)

        high32 = math.floor(random.random() * math.pow(2, 32))
        low32 = math.floor(random.random() * math.pow(2, 32)) 
        long_value = (high32 << 32) | low32 
        part2 = hex(long_value)[2:].zfill(16)

        return part1 + part2
        
```

### scripts/request/web/encrypt/other/XhsFpGenerator.py

```python
import time
import random
import secrets, hashlib

class XhsFpGenerator:
    """小红书 指纹生成器"""

    def __init__(self):
        pass

    @staticmethod
    def __weighted_random_choice(options, weights):
        """
        根据权重随机选择一个候选项

        Args:
            options (list): 候选项列表
            weights (list): 对应的权重列表（无需归一化）

        Returns:
            any: 随机选中的候选项 注意返回字符串类型
        """
        return f"{random.choices(options, weights=weights, k=1)[0]}"

    @staticmethod
    def __get_renderer_info():
        renderer_info_list = [
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) HD Graphics 400 (0x00000166) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) HD Graphics 4400 (0x00001112) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) HD Graphics 4600 (0x00000412) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) HD Graphics 520 (0x1912) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) HD Graphics 530 (0x00001912) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) HD Graphics 550 (0x00001512) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) HD Graphics 6000 (0x1606) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) Iris(TM) Graphics 540 (0x1912) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) Iris(TM) Graphics 550 (0x1913) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) Iris(TM) Plus Graphics 640 (0x161C) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) UHD Graphics 600 (0x3E80) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) UHD Graphics 620 (0x00003EA0) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) UHD Graphics 630 (0x00003E9B) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) UHD Graphics 655 (0x00009BC8) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) Iris(R) Xe Graphics (0x000046A8) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) Iris(R) Xe Graphics (0x00009A49) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) Iris(R) Xe MAX Graphics (0x00009BC0) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel Arc A370M (0x0000AF51) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel Arc A380 (0x0000AF41) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel Arc A380M (0x0000AF5E) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel Arc A550 (0x0000AF42) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel Arc A770 (0x0000AF43) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel Arc A770M (0x0000AF50) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Mesa Intel(R) Graphics (RPL‑P GT1) (0x0000A702) OpenGL 4.6)",
            "Google Inc. (Intel)|ANGLE (Intel, Mesa Intel(R) UHD Graphics 770 (0x00004680) OpenGL 4.6)",
            "Google Inc. (Intel)|ANGLE (Intel, Mesa Intel(R) HD Graphics 4400 (0x00001122) OpenGL 4.6)",
            "Google Inc. (Intel)|ANGLE (Intel, Mesa Intel(R) Graphics (ADL‑S GT1) (0x0000A0A1) OpenGL 4.6)",
            "Google Inc. (Intel)|ANGLE (Intel, Mesa Intel(R) Graphics (RKL GT1) (0x0000A9A1) OpenGL 4.6)",
            "Google Inc. (Intel)|ANGLE (Intel, Mesa Intel(R) UHD Graphics (CML GT2) (0x00009A14) OpenGL 4.6)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) HD Graphics 3000 (0x00001022) Direct3D9Ex vs_3_0 ps_3_0, igdumd64.dll)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) HD Graphics Family (0x00000A16) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) Iris Pro OpenGL Engine, OpenGL 4.1)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) Iris(TM) Plus Graphics 645 (0x1616) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) Iris(TM) Plus Graphics 655 (0x161E) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) UHD Graphics 730 (0x0000A100) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (Intel)|ANGLE (Intel, Intel(R) UHD Graphics 805 (0x0000B0A0) Direct3D11 vs_5_0 ps_5_0, D3D11)",

            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon Vega 3 Graphics (0x000015E0) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon Vega 8 Graphics (0x000015D8) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon Vega 11 Graphics (0x000015DD) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon Graphics (0x00001636) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 5500 XT Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 560 (0x000067EF) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 570 (0x000067DF) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 580 2048SP (0x00006FDF) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 590 (0x000067FF) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 6600 (0x000073FF) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 6600 XT (0x000073FF) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 6650 XT Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 6700 XT (0x000073DF) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 6800 (0x000073BF) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 6900 XT (0x000073C2) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon RX 7700 XT Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon Pro 5300M OpenGL Engine, OpenGL 4.1)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon Pro 5500 XT OpenGL Engine, OpenGL 4.1)",
            "Google Inc. (AMD)|ANGLE (AMD, AMD Radeon R7 370 Series (0x00006811) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (AMD)|ANGLE (AMD, ATI Technologies Inc. AMD Radeon RX Vega 64 OpenGL Engine, OpenGL 4.1)",

            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce GTX 1050 (0x00001C81) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce GTX 1050 Ti (0x00001C8C) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce GTX 1060 6GB (0x000010DE) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce GTX 1070 (0x00001B81) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce GTX 1080 (0x00001B80) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 2060 (0x00001F06) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 2060 SUPER (0x00001F06) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 2070 (0x00001F10) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 2070 SUPER (0x00001F10) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 3060 (0x0000250F) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 3060 Ti (0x00002489) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 3070 (0x00002488) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 3070 Ti (0x000028A5) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 3080 (0x00002206) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 3080 Ti (0x00002208) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 3090 (0x00002204) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 4060 (0x00002882) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 4060 Ti (0x00002803) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 4070 (0x00002786) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 4070 Ti (0x00002857) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 4080 (0x00002819) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 4090 (0x00002684) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA Quadro RTX 5000 Ada Generation (0x000026B2) Direct3D11 vs_5_0 ps_5_0, D3D11)",
            "Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA Quadro P400 (0x00001CB3) Direct3D11 vs_5_0 ps_5_0, D3D11)",

            "Google Inc. (Google)|ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)",
            "Google Inc. (Google)|ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero)), SwiftShader driver)",
            "Google Inc. (Google)|ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device), SwiftShader driver)",
        ]

        return random.choice(renderer_info_list).split("|")

    @staticmethod
    def __get_width_and_height():
        width, height = XhsFpGenerator.__weighted_random_choice(["1366;768", "1600;900", "1920;1080", "2560;1440", "3840;2160", "7680;4320"], [0.25, 0.15, 0.35, 0.15, 0.08, 0.02]).split(';')
        if random.choice([True, False]):
            availWidth = int(width) - int(XhsFpGenerator.__weighted_random_choice([0, 30, 60, 80], [0.1, 0.4, 0.3, 0.2]))
            availHeight = height
        else:
            availWidth = width
            availHeight = int(height) - int(XhsFpGenerator.__weighted_random_choice([30, 60, 80, 100], [0.2, 0.5, 0.2, 0.1]))

        return width, height, availWidth, availHeight

    @staticmethod
    def get_fingerprint(cookies: dict, user_agent: str) -> dict:
        cookie_string = "; ".join(f"{k}={v}" for k, v in cookies.items())

        # 窗口大小预设
        width, height, availWidth, availHeight = XhsFpGenerator.__get_width_and_height()

        # 隐身模式预设
        is_incognito_mode = XhsFpGenerator.__weighted_random_choice(['true', 'false'], [0.95, 0.05])

        vendor, renderer = XhsFpGenerator.__get_renderer_info()

        x78_y = random.randint(2350, 2450)
        fp = {
            "x1": user_agent, # ua
            "x2": "false", # navigator.webdriver # 自动化
            "x3": "zh-CN", # navigator.language # 语言 固定值
            "x4": XhsFpGenerator.__weighted_random_choice([16, 24, 30, 32], [0.05, 0.6, 0.05, 0.3]), # screen.colorDepth # 屏幕色深 24bit
            "x5": XhsFpGenerator.__weighted_random_choice([1, 2, 4, 8, 12, 16], [0.10, 0.25, 0.4, 0.2, 0.03, 0.01]), # navigator.deviceMemory # 设备内存
            "x6": "24", # screen.pixelDepth # 屏幕的像素深度（通常与 colorDepth 相同，如 24）
            "x7": f"{vendor},{renderer}", # canvas获取显卡信息
            "x8": XhsFpGenerator.__weighted_random_choice([2, 4, 6, 8, 12, 16, 24, 32], [0.1, 0.4, 0.2, 0.15, 0.08, 0.04, 0.02, 0.01]), # navigator.hardwareConcurrency 返回设备的 逻辑CPU核心数（如 12）。
            "x9": f"{width};{height}", # screen.width 和 screen.height 返回屏幕分辨率（如 2560x1440）。
            "x10": f"{availWidth};{availHeight}", # screen.availWidth 和 screen.availHeight 返回浏览器窗口的 可用显示区域大小（去掉任务栏）。
            "x11": "-480", # new Date().getTimezoneOffset() 返回本地时间与UTC的 分钟差（如 -480）。
            "x12": "Asia/Hong_Kong", # Intl.DateTimeFormat().resolvedOptions().timeZone 返回浏览器设定的 系统时区ID（如 'Asia/Hong_Kong'）
            "x13": is_incognito_mode, # window.sessionStorage 检测浏览器是否支持 会话存储（Session Storage）。 # 隐私模式是 false
            "x14": is_incognito_mode, # window.localStorage 检测浏览器是否支持 本地存储（Local Storage）。 # 隐私模式是 false
            "x15": is_incognito_mode, # window.indexedDB 检测浏览器是否支持 IndexedDB（浏览器内置的NoSQL数据库）。
            "x16": "false", # document.body.addBehavior 是 旧版IE特有方法（IE6~IE10）。 现代浏览器 不存在此方法，返回 undefined 或报错。 固定值
            "x17": "false", # window.openDatabase 检测浏览器是否支持 WebSQL（已废弃的浏览器数据库API）。现代浏览器 已移除支持，返回 undefined。 固定值
            "x18": "un", # navigator.cpuClass 是 旧版IE浏览器（IE4~IE11） 特有的属性，用于检测CPU类型（如 "x86"、"68k"、"Alpha"）。 现代浏览器 不存在此属性，返回 undefined 或 被模拟的值（如 "NOT_AVAILABLE"）。 固定值
            "x19": "Win32", # navigator.platform 返回 操作系统平台标识（如 "Win32"、"MacIntel"）。 固定值 不必多些其他系统，UA固定WINDOWS平台即可
            "x20": "", # document.querySelectorAll('[src^="chrome://"]') 检测是否存在 Chrome内部资源链接 固定值
            "x21": "PDF Viewer,Chrome PDF Viewer,Chromium PDF Viewer,Microsoft Edge PDF Viewer,WebKit built-in PDF", # navigator.plugins 返回浏览器安装的 插件列表（如PDF查看器、Flash等）。 固定值
            "x22": hashlib.md5(secrets.token_bytes(32)).hexdigest(), #
            "x23": "false", # DOM操作环境检测 固定值
            "x24": "false", # navigator.languages 是否==undefined 固定值
            "x25": "false", # screen.height / screen.availHeight 差异是否过大 固定值
            "x26": "false", # 什么都没做 固定值
            "x27": "false", # 什么都没做 固定值
            "x28": "0,false,false", # 触屏检测 maxTouchPoints ， document.createEvent("TouchEvent"); ， 'ontouchstart' in window; 固定值 
            "x29": "4,7,8", # 太长了懒得翻了 固定值
            "x30": "swf object not loaded", #  检测 Flash（SWF）对象是否成功加载 Boolean(navigator.plugins['Shockwave Flash']); 固定值
            # "x32": "0", # 暂无
            "x33": "0", # 判断是否是微信内置浏览器 固定值
            "x34": "0", # 判断渲染器是否是Brian Paul（虚拟） 固定值
            "x35": "0", # 判断是否加载 Modernizr 固定值
            "x36": f"{random.randint(1, 20)}", # 判断window.history.length 历史堆栈长度
            "x37": "0|0|0|0|0|0|0|0|0|1|0|0|0|0|0|0|0|0|1|0|0|0|0|0", # 环境监测 太长了懒得看 固定值
            "x38": "0|0|1|0|1|0|0|0|0|0|1|0|1|0|1|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0", # 环境监测 太长了懒得看 固定值
            "x39": 0, #小红书抽风这里写死成0了 f"{random.randint(1, 5)}", # localStorage.getItem('sc');  刷新一次页面 +1    1-5 随机即可 # 2025-9-7 18:17:39 注: 之前是p1 现在变成 sc
            "x40": "0", # localStorage.getItem('ptt');  但正常使用并无该值 固定0
            "x41": "0", # localStorage.getItem('pst');  但正常使用并无该值 固定0
            "x42": "3.4.3", # 所使用的Finggerprint.js版本 固定值
            "x43": "742cc32c", # 通过一张图片的hash值来检测浏览器是否被篡改 固定值
            "x44": f"{int(time.time() * 1000)}", # 当前时间戳(毫秒)
            "x45": "__SEC_CAV__1-1-1-1-1|__SEC_WSA__|", # 前端风控 SDK 的打点信息 如果有风控会是__SEC_WSA__|之类的  固定值
            "x46": "false", # navigator.__proto__.hasOwnProperty('webdriver'); 和 Object.getOwnPropertyDescriptor(Navigator.prototype, 'webdriver'); // true → 风控触发
            "x47": "1|0|0|0|0|0", # 识别不同浏览器的「独占特征」  固定值
            "x48": "", # 什么都没做 固定值
            "x49": '{list:[],type:}', # 什么都没做 固定值
            "x50": "", # 固定值
            "x51": "", # 固定值
            "x52": "", # 固定值
            "x55": "380,380,360,400,380,400,420,380,400,400,360,360,440,420", # 很长 懒得看 固定即可
            "x56": f"{vendor}|{renderer}|{hashlib.md5(secrets.token_bytes(32)).hexdigest()}|35", # x7 | Fingerprint2.x64hash128(WebGLRenderingContext.getSupportedExtensions()) | WebGLRenderingContext.getSupportedExtensions().length
            "x57": cookie_string, # Cookie(略)
            "x58": "180", # document.getElementsByTagName('div') // div标签数量 固定值
            "x59": "2", # performance.getEntriesByType("resource").length   // 资源加载数量 固定值
            "x60": "63", # 风控分 固定值
            "x61": "1291", # Object.getOwnPropertyNames(window) .length  // window对象属性数量 固定值
            "x62": "2047", # HOOK检测 1,1,1,1,1,1,1,1,1,1,1  11个1(通过) 组成二进制2047 固定值
            "x63": "0", # JS VMP文件换行检测 固定值
            "x64": "0", # HOOK ToString检测 CPU核心数量检测 固定值
            "x65": "0", # 异常点分值 0 固定值
            "x66": { # navigator.userAgent
                "referer": "",
                "location": "https://www.xiaohongshu.com/explore",
                "frame": 0
            }, 
            "x67": "1|0", # 环境检测  固定值
            "x68": "0", # 固定值 
            "x69": "326|1292|30", # 暂无  第一个会变化 是 Object.keys(window)  固定值
            "x70": [ 
                "location" # Object.keys(document); 固定值
            ], 
            "x71": "true", # 环境检测  固定值
            "x72": "complete", # document.readyState 固定值
            "x73": "1191", # document.getElementsByTagName ('*') 固定值
            "x74": "0|0|0", # 环境检测  固定值
            "x75": "Google Inc.", # Navigator.vendor 固定值
            "x76": "true", # navigator.cookieEnabled
            "x77": "1|1|1|1|1|1|1|1|1|1", # 环境检测  固定值
            "x78": {
                "x": 0,
                "y": x78_y,
                "left": 0,
                "right": 290.828125,
                "bottom": x78_y+18,
                "height": 18,
                "top": x78_y,
                "width": 290.828125,
                "font": "system-ui, \"Apple Color Emoji\", \"Segoe UI Emoji\", \"Segoe UI Symbol\", \"Noto Color Emoji\", -apple-system, \"Segoe UI\", Roboto, Ubuntu, Cantarell, \"Noto Sans\", sans-serif, BlinkMacSystemFont, \"Helvetica Neue\", Arial, \"PingFang SC\", \"PingFang TC\", \"PingFang HK\", \"Microsoft Yahei\", \"Microsoft JhengHei\""
            }, # 不好模拟 可以固定
            "x82": "_0x17a2|_0x1954", # 新建一个iframe，然后获取iframe的contentWindow对象，再获取contentWindow对象的window对象，对比差异 固定值
            "x31": "124.04347527516074", # 固定值
            "x79": "144|599565058866", # navigator.webkitTemporaryStorage.queryUsageAndQuota(used, granted)  // 随机数|599565058866 固定值
            "x53": hashlib.md5(secrets.token_bytes(32)).hexdigest(), #"235c6559af50acefe4755120d05570a0"  if "edg/" in user_agent else "993da9a681fd3994c9f53de11f2903b3", # speechSynthesis.getVoices()  Fingerprint2.x64hash128 edge是235c6559af50acefe4755120d05570a0 chrome是993da9a681fd3994c9f53de11f2903b3
            "x54": "10311144241322244122", # 固定值 
            "x80": "1|[object FileSystemDirectoryHandle]", # 固定值
        }

        fp = {'x1': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36', 'x2': 'false', 'x3': 'zh-CN', 'x4': '24', 'x5': '8', 'x6': '24', 'x7': 'Google Inc. (NVIDIA),ANGLE (NVIDIA, NVIDIA GeForce RTX 4060 (0x00002882) Direct3D11 vs_5_0 ps_5_0, D3D11)', 'x8': '12', 'x9': '2560;1440', 'x10': '2560;1392', 'x11': '-480', 'x12': 'Asia/Shanghai', 'x13': 'true', 'x14': 'true', 'x15': 'true', 'x16': 'false', 'x17': 'false', 'x18': 'un', 'x19': 'Win32', 'x20': '', 'x21': 'PDF Viewer,Chrome PDF Viewer,Chromium PDF Viewer,Microsoft Edge PDF Viewer,WebKit built-in PDF', 'x22': 'c8e2f6ff2a07957f70a18cde6b905ebb', 'x23': 'false', 'x24': 'false', 'x25': 'false', 'x26': 'false', 'x27': 'false', 'x28': '0,false,false', 'x29': '4,7,8', 'x30': 'swf object not loaded', 'x33': '0', 'x34': '0', 'x35': '0', 'x36': '10', 'x37': '0|0|0|0|0|0|0|0|0|1|0|0|0|0|0|0|0|0|1|0|0|0|0|0', 'x38': '0|0|1|0|1|0|0|0|0|0|1|0|1|0|1|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0|0', 'x39': '6', 'x40': '0', 'x41': '0', 'x42': '3.4.3', 'x43': '742cc32c', 'x44': '1758515175443', 'x45': '__SEC_CAV__1-1-1-1-1|__SEC_WSA__|', 'x46': 'false', 'x47': '1|0|0|0|0|0', 'x48': '', 'x49': '{list:[],type:}', 'x50': '', 'x51': '', 'x52': '', 'x55': '340,340,340,380,360,420,360,360,340,360,340,340,360,440', 'x56': 'Google Inc. (NVIDIA)|ANGLE (NVIDIA, NVIDIA GeForce RTX 4060 (0x00002882) Direct3D11 vs_5_0 ps_5_0, D3D11)|0ebc53d03ea89d69525d81de558e2544|35', 'x57': 'abRequestId=9de2891c-0a67-51dd-b749-b85bb6435b9c; webBuild=4.81.0; xsecappid=xhs-pc-web; a1=1996fac1652qhpep2lhhtq8ay9yy5iep6gd22ffi050000299679; webId=e1b691a826bb747ade49823114291378; loadts=1758515174315', 'x58': '59', 'x59': '2', 'x60': '63', 'x61': '1290', 'x62': '2047', 'x63': '0', 'x64': '0', 'x65': '0', 'x66': {'referer': 'https://www.xiaohongshu.com/explore/68bff99c000000001d02e2cd?xsec_token=ABo18yU0Y74__BpvENJX-t9Jv3vtnvfG7RfVlE8s7JjCk=&xsec_sour', 'location': 'https://www.xiaohongshu.com/login?redirectPath=https%253A%252F%252Fwww.xiaohongshu.com%252Fexplore%252F68bff99c000000001d02e2cd%', 'frame': 0}, 'x67': '1|0', 'x68': '0', 'x69': '325|1291|30', 'x70': ['location'], 'x71': 'true', 'x72': 'complete', 'x73': '726', 'x74': '0|0|0', 'x75': 'Google Inc.', 'x76': 'true', 'x77': '1|1|1|1|1|1|1|1|1|1', 'x78': {'x': 0, 'y': -1, 'left': 0, 'right': 290.828125, 'bottom': 17, 'height': 18, 'top': -1, 'width': 290.828125, 'font': 'system-ui, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji", -apple-system, "Segoe UI", Roboto, Ubuntu, Cantarell, "Noto Sans", sans-serif, BlinkMacSystemFont, "Helvetica Neue", Arial, "PingFang SC", "PingFang TC", "PingFang HK", "Microsoft Yahei", "Microsoft JhengHei"'}, 'x82': '__SSR__|_0x5763|_0x133c', 'x31': '124.04347527516074', 'x79': '144|599565058866', 'x53': '993da9a681fd3994c9f53de11f2903b3', 'x54': '10311144241322244122', 'x80': '1|[object FileSystemDirectoryHandle]'}
        return fp
    
    @staticmethod
    def update_fingerprint(fp: dict, cookies: dict, url: str) -> None:
        cookie_string = "; ".join(f"{k}={v}" for k, v in cookies.items())

        fp.update({
            "x39": 0, #小红书抽风这里写死成0了 str(int(fp["x39"]) + 1), # localStorage.getItem('p1');  刷新一次页面 +1
            "x44": f"{time.time() * 1000}", # 当前时间戳(毫秒)
            "x57": cookie_string, # Cookie(略),
            "x66": { # navigator.userAgent
                "referer": "https://www.xiaohongshu.com/explore",
                "location": url,
                "frame": 0
            }
        })
```

### scripts/request/web/encrypt/web_encrypt_config.ini

```ini
######################################################################################################
#       加密相关
######################################################################################################

# 小红书版本号
[XHS_VERSION]
# 应用id
APP_ID = "xhs-pc-web"
# 语言版本号    vendor-dynamic.xxx.js -> 浏览器异常，请尝试更换浏览器后重试
LANGUAGE_VERSION = "4.2.6"
# 打包版本号    vendor-dynamic.xxx.js -> artifactVersion
ARTIFACT_VERSION = "5.8.0"
# 系统          vendor-dynamic.xxx.js -> /(Firefox)\/?\s*(\.?\d+(\.\d+)*)/i       (从UA里面获取的)
OS_SYSTEM = "Windows"
# vendor-dynamic.xxx.js -> .Windows / .other / "Windows" / "other"  (2025-2-4注：结合getPlatformCode(x2)观察， getPlatformCode方法中并没有判断直接等于Windows。而是走到了other分支，则返回5)
GET_PLAT_FROM_CODE = 5
# 小红书自定义的Base64编码表
BASE64_TABLE = "ZmserbBoHQtNP+wOcza/LpngG8yJq42KWYj0DSfdikx3VT16IlUAFM97hECvuRX5"

# x-s 加密配置
[XS_ENCRYPT]
# 小红书自定义的Base58编码表
BASE58_TABLE = "NOPQRStuvwxWXYZabcyz012DEFTKLMdefghijkl4563GHIJBC7mnop89+/AUVqrsOPQefghijkABCDEFGuvwz0123456789xy"
# 异或KEY
XOR_KEY = [175, 87, 43, 149, 202, 101, 178, 217, 236, 118, 187, 93, 46, 151, 203, 101, 50, 153, 204, 102, 51, 153, 204, 102, 51, 153, 204, 230, 115, 57, 156, 206, 103, 51, 25, 12, 6, 3, 1, 0, 0, 0, 0, 0, 128, 64, 32, 144, 72, 36, 18, 137, 196, 226, 113, 56, 28, 14, 7, 3, 1, 128, 64, 160, 80, 40, 20, 138, 197, 98, 49, 24, 12, 6, 131, 193, 96, 48, 152, 76, 38, 147, 201, 100, 178, 89, 172, 86, 171, 213, 234, 245, 250, 253, 126, 63, 159, 79, 39, 147, 73, 164, 210, 233, 116, 58, 157, 78, 39, 147, 73, 164, 210, 233, 244, 122, 61, 30, 143, 71, 35, 145, 72, 164]

# x-s-common 加密配置
[XSC_ENCRYPT]
#### b1相关
B1_RC4_KEY = "xhswebmplfbt"


[XB1_ENCRYPT]
# 取随机字符串次数
TRACE_ID_LENGTH = 16
# 随机字符串模板
VALID_CHARS = "abcdef0123456789"

[A1_ENCRYPT]
# 取随机字符串次数
TRACE_ID_LENGTH = 30
# 随机字符串模板
VALID_CHARS = "abcdefghijklmnopqrstuvwxyz1234567890"

[GID_ENCRYPT]
DES_KEY = "zbp30y86"
URL = "https://as.xiaohongshu.com/api/sec/v1/shield/webprofile"
DATA_PALTFORM =  "Windows"
DATA_SDK_VERSION = "4.2.6"
DATA_SVN = "2"


######################################################################################################
#       请求相关
######################################################################################################
[HEADER]
# 默认请求头 (python dict格式)
DEFAULT_HEADER = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
        "content-type": "application/json;charset=UTF-8",
        "origin": "https://www.xiaohongshu.com",
        "priority": "u=1, i",
        "referer": "https://www.xiaohongshu.com/",
        "sec-ch-ua": "\"Google Chrome\";v=\"131\", \"Chromium\";v=\"131\", \"Not_A Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    }


```

### scripts/request/web/encrypt/xhs_diy_encode.py

```python
def triplet_to_base64(a, c):
    return c[(a >> 18) & 63] + c[(a >> 12) & 63] + c[(a >> 6) & 63] + c[a & 63]

def encode_chunk(a, e, r, c):
    d = []
    for f in range(e, r, 3):
        c_val = ((a[f] << 16) & 0xff0000) + ((a[f + 1] << 8) & 0xff00) + (a[f + 2] & 0xff)
        d.append(triplet_to_base64(c_val, c))
    return ''.join(d)

def b64_encode(a, CUSTOM_BASE64_ALPHABET):
    c = CUSTOM_BASE64_ALPHABET
    r = len(a)
    d = r % 3
    f = []
    s = 16383
    u = 0
    l = r - d
    
    while u < l:
        end = min(u + s, l)
        f.append(encode_chunk(a, u, end, c))
        u += s
    
    if d == 1:
        e = a[r - 1]
        f.append(c[e >> 2] + c[(e << 4) & 63] + "==")
    elif d == 2:
        e = (a[r - 2] << 8) + a[r - 1]
        f.append(c[e >> 10] + c[(e >> 4) & 63] + c[(e << 2) & 63] + "=")
    
    return ''.join(f)

def encode_utf8(a):
    # 首先进行URL编码
    url_encoded = a
    
    result = []
    i = 0
    while i < len(url_encoded):
        c = url_encoded[i]
        if c == '%':
            # 处理%编码的字符
            hex_str = url_encoded[i+1:i+3]
            char_code = int(hex_str, 16)
            result.append(char_code)
            i += 3
        else:
            # 处理普通ASCII字符
            result.append(ord(c))
            i += 1
    return result
```

### scripts/request/web/encrypt/xhs_encrypt.py

```python
from request.web.encrypt.cookie.a1_and_webId import XHS_A1_And_WebId_Encrypt
from request.web.encrypt.cookie.gid_webprofile_data import XHS_Gid_Webprofile_Data_Encrypt
from request.web.encrypt.cookie.websectiga import XHS_Websectiga_Encrypt

from request.web.encrypt.header.X_B3 import XHS_XB3_Encrypt
from request.web.encrypt.header.X_S import XHS_XS_Encrypt
from request.web.encrypt.header.X_S_Common import XHS_XSC_Encrypt
from request.web.encrypt.header.X_Xray import XHS_Xray_Encrypt

from request.web.encrypt.other.XhsFpGenerator import XhsFpGenerator


class XiaoHongShu_Encrypt(XHS_A1_And_WebId_Encrypt,
                          XHS_Gid_Webprofile_Data_Encrypt,
                          XHS_Websectiga_Encrypt,

                          XHS_XB3_Encrypt,
                          XHS_XS_Encrypt,
                          XHS_XSC_Encrypt,
                          XHS_Xray_Encrypt,

                          XhsFpGenerator
                          ):
    """
    小红书加密
    """
    def __init__(self):
        XHS_A1_And_WebId_Encrypt.__init__(self)
        XHS_Gid_Webprofile_Data_Encrypt.__init__(self)
        XHS_Websectiga_Encrypt.__init__(self)

        XHS_XB3_Encrypt.__init__(self)
        XHS_XS_Encrypt.__init__(self)
        XHS_XSC_Encrypt.__init__(self)
        XHS_Xray_Encrypt.__init__(self)

        XhsFpGenerator.__init__(self)


#单例模式
xhs_encrypt = XiaoHongShu_Encrypt()
```

### scripts/request/web/exceptions/session_exceptions.py

```python

"""
    自定义小红书 session类型 异常类，用于表示 小红书网络请求方面或返回信息的异常处理。
"""

# class RequestError(Exception): ...

# web相关
class RequestMaxRetryError(Exception): ...
class OtherRequestError(Exception): ...





# respones status code相关

# 461 访问频次异常，请勿频繁操作或重启试试
class FrequencyError(Exception): ...

# 461、471 - 124 需要扫码认证
class NeedScanLogin(Exception): 
    def __init__(self, details):
        self.details = details
        super().__init__(str(self.details))
        
    def __getitem__(self, key):
        return self.details[key]

# 需要滑块
class NeedSlideVerify(Exception):
    def __init__(self, details):
        self.details = details
        super().__init__(str(self.details))

    def __getitem__(self, key):
        return self.details[key]


# 461 网络连接异常，请检查网络设置或重启试试
class NetworkError(Exception): ...
# 其他异常
class OtherStatusError(Exception): ...






# msg相关

class LoginTimeOut(Exception): ...

class MutedError(Exception): ...

class PermissionError(Exception): ...

class BannedError(Exception): ...

class UserCloseCommentAtError(Exception): ...

class TaskDeleteError(Exception): ...

class OtherMessagesError(Exception): ...

class CantCommentError(Exception): ...
```

### scripts/request/web/xhs_session.py

```python
import aiohttp
import urllib.parse
import json
import time
import asyncio
import uuid
from loguru import logger

from request.web.encrypt.config import xhs_config
from request.web.encrypt.xhs_encrypt import xhs_encrypt
from request.web.exceptions import session_exceptions
from request.web.apis import APIModule
from urllib.parse import urlparse
from getuseragent import UserAgent


class XHS_Session:
    def __init__(self, web_session: str = None, proxy_url: str = "", did: str = None, sid: str = None, *args, **kwargs):
        self.apis = APIModule(self)
        self.__xhs_encrypt = xhs_encrypt
        self.__web_session = web_session
        self.__fp = {}

        self._proxy_url = proxy_url

        self._did = did if did else str(uuid.uuid4())
        self._sid = sid
        
        self._session = None
        self._connector = None
        
    @property  
    def headers(self):
        return getattr(self._session, 'headers', {}) if self._session else {}
        
    @property
    def cookies(self):
        if not self._session:
            return {}
        return {cookie.key: cookie.value for cookie in self._session.cookie_jar}

    def get_fp(self) -> dict:
        return self.__fp


    def __init_headers(self) -> None:
        initial_headers = xhs_config.get('HEADER', 'DEFAULT_HEADER').copy()
        ua = UserAgent("chrome+edge+firefox")
        initial_headers['User-Agent'] = ua.Random()
        if self._session:
            self._session.headers.update(initial_headers)

    async def __init_cookies(self) -> None:
        a1, webId = self.__xhs_encrypt.encrypt_cookie_a1_and_webId()
        
        initial_cookies = {
            'a1': a1,
            'webId': webId,
            'webBuild': xhs_config.get('XHS_VERSION', 'ARTIFACT_VERSION'),
            'xsecappid': xhs_config.get('XHS_VERSION', 'APP_ID'),
            'loadts': str(int(time.time())),
            'abRequestId': uuid.uuid4()
        }

        for key, value in initial_cookies.items():
            self._session.cookie_jar.update_cookies({key: str(value)})

        await self.__set_websectiga_and_secPoisonId()

        cookies_dict = {cookie.key: cookie.value for cookie in self._session.cookie_jar}
        self.__fp = self.__xhs_encrypt.get_fingerprint(
            cookies_dict, 
            self._session.headers.get('User-Agent')
        )


        await self.__set_gid_and_acw_tc()
        
        if self.__web_session is None:
            await self.__set_web_session()
        else:
            self._session.cookie_jar.update_cookies({"web_session": self.__web_session})

    async def _initialize(self) -> None:
        """初始化会话"""
        self._connector = await self._create_proxy_connector()


        timeout = aiohttp.ClientTimeout(total=30)
        
        self._session = aiohttp.ClientSession(
            connector=self._connector,
            timeout=timeout,
            headers=xhs_config.get('HEADER', 'DEFAULT_HEADER').copy(),
            trust_env=True
        )
        
        self.__init_headers()
        await self.__init_cookies()

        # 如果填写了sid, did, 则尝试自动登录
        if self._sid and self._did:
            await self.apis.auth.scan_login()


    async def _create_proxy_connector(self):
        """代理连接器创建"""
        if not self._proxy_url:
            return None
            
        if self._proxy_url.startswith('socks'):
            try:
                from aiohttp_socks import SocksConnector
                return SocksConnector.from_url(self._proxy_url)
            except ImportError:
                logger.warning("aiohttp-socks库未安装，SOCKS5代理将不生效")
                return aiohttp.TCPConnector()
        else:
            return aiohttp.TCPConnector()

    async def __set_websectiga_and_secPoisonId(self) -> None:
        url = "https://as.xiaohongshu.com/api/sec/v1/scripting"
        data = {"callFrom": "web", "callback": "seccallback"}

        res = await self.request(method="post",
                                 url=url,
                                 data=data,
                                 need_encrypt=False)

        res_json = await res.json()

        self._session.cookie_jar.update_cookies({
            "websectiga": self.__xhs_encrypt.gen_websectiga(res_json.get('data').get('data')),
            "sec_poison_id": res_json.get('data').get('secPoisonId'),
        })

    async def __set_gid_and_acw_tc(self) -> None:
        """  注意:xhs两个acw_tc, 他们的域不一样，一个是www.xiaohongshu.com 一个是 edith.xiaohongshu.com
            但由于同名会引发异常，所以不要轻易的访问www.xiaohongshu.com
            API协议请求通常只需要edith.xiaohongshu.com的acw_tc即可 """

        url, data = self.__xhs_encrypt.gen_gid_webprofile_data(self.__fp)

        res = await self.request(method="post",
                             url=url,
                             data=data)


    async def __set_web_session(self) -> None:
        url = "https://edith.xiaohongshu.com/api/sns/web/v1/login/activate"
        data = {}

        await self.request(method="post",
                           url=url,
                           data=data)


    def __request_encrypt(self, url, params, data) -> None:
        """加密请求"""
        cookies_dict = {cookie.key: cookie.value for cookie in self._session.cookie_jar}
        a1 = cookies_dict.get('a1', '')
        if not a1:
            return
            
        loadts = str(int(time.time() * 1000))
        self._session.cookie_jar.update_cookies({"loadts": str(loadts)})
        
        xray = self.__xhs_encrypt.encrypt_headers_xray()
        self._session.headers['x-xray-traceid'] = str(xray)
        
        xb3 = self.__xhs_encrypt.encrypt_header_xb3()
        self._session.headers['x-b3-traceid'] = str(xb3)
        
        url_path = urlparse(url).path
        xs = self.__xhs_encrypt.encrypt_headers_xs(
            a1, int(loadts), url_path, params, data
        )
        self._session.headers['x-s'] = str(xs)

        self.__xhs_encrypt.update_fingerprint(self.__fp, cookies_dict, url)
        xsc = self.__xhs_encrypt.encrypt_headers_xsc(a1, self.__fp)
        self._session.headers['x-s-common'] = str(xsc)
        
        xt = int(time.time() * 1000)
        self._session.headers['x-t'] = str(xt)

    async def __handle_xhs_response_exceptions(self, response: aiohttp.ClientResponse, request_info: str):
        """异常处理"""
        try:
            res_json = await response.json()
            res_text = await response.text()
        except Exception:
            res_json = {}
            res_text = ""

        status_code = response.status
        res_msg = res_json.get('msg', '')
        
        cookies_dict = {cookie.key: cookie.value for cookie in self._session.cookie_jar}
        web_session = cookies_dict.get('web_session')
                
        logger_info = f"{status_code} | {response.request_info.method} | {request_info}"

        if status_code != 200:
            if status_code in [461, 471]:
                verifyUuid = response.headers.get("Verifyuuid", "")
                verifyType = response.headers.get("Verifytype", "")
                VerifyCode = int(status_code)

                if str(verifyType) == "124":
                    logger.error(f"需要扫描二维码 | {logger_info}")
                    raise session_exceptions.NeedScanLogin({
                        "verifyUuid": verifyUuid, "verifyType": verifyType,
                        "VerifyCode": VerifyCode, "msg": res_msg,
                    })
                if str(verifyType) == "102":
                    logger.error(f"需要通过滑块旋转验证码 | {logger_info}")
                    raise session_exceptions.NeedSlideVerify({
                        "verifyUuid": verifyUuid, "verifyType": verifyType,
                        "VerifyCode": VerifyCode, "msg": res_msg,
                    })
                logger.error(f"其他安全相关异常 | {res_text} | {logger_info}")
                raise session_exceptions.OtherStatusError("461异常")

            elif status_code == 406:
                logger.error(f"406异常 | {logger_info}")
                raise session_exceptions.OtherStatusError("406异常")

            else:
                logger.error(f"其他异常状态码 | {logger_info}")
                raise session_exceptions.OtherStatusError(f"状态码: {status_code}")

        if res_msg in ["成功", 'ok']:
            logger.info(f"成功 | {logger_info}")
            return response

        # 其他异常匹配
        msg_lower = str(res_msg).lower()
        res_text_lower = str(res_text).lower()

        if "禁言" in msg_lower or "被禁言" in msg_lower:
            logger.warning(f"禁言 | {web_session} | {res_msg} | {logger_info}")
            raise session_exceptions.MutedError(res_msg)

        elif "登录已过期" in res_text_lower or "登录超时" in msg_lower:
            logger.warning(f"掉线 | {web_session} | web_session 登录超时 | {logger_info}")
            raise session_exceptions.LoginTimeOut(res_msg)

        elif "删除" in res_text_lower:
            logger.warning(f"笔记/评论被删除 | {logger_info}")
            raise session_exceptions.TaskDeleteError(res_msg)

        elif "无权限访问" in msg_lower:
            logger.warning(f"过期 | {web_session} | web_session 没有权限访问 | {logger_info}")
            raise session_exceptions.PermissionError(res_msg)

        elif "违规情形" in msg_lower or "被封号" in msg_lower or "封号" in msg_lower:
            logger.warning(f"封号 | {web_session} | {res_msg} | {logger_info}")
            raise session_exceptions.BannedError(res_msg)

        elif "用户已关闭评论艾特" in msg_lower:
            logger.warning(f"用户已关闭评论艾特 | {logger_info}")
            raise session_exceptions.UserCloseCommentAtError(res_msg)

        elif "对方设置" in msg_lower or "无法发布评论" in msg_lower:
            logger.warning(f"对方设置你无法评论 | {logger_info}")
            raise session_exceptions.CantCommentError(res_msg)

        elif "blockedps" in res_text_lower:
            logger.warning(f"封号 | {web_session} | blockedPs | {logger_info}")
            raise session_exceptions.BannedError(res_msg)

        else:
            logger.error(f"未捕获异常 | {logger_info} | {res_json}")
            raise session_exceptions.OtherMessagesError(res_text)

    async def request(self,
                      method: str,
                      url: str,
                      max_retries=5,
                      retry_delay=0.1,
                      is_catch_response_exception=True,
                      need_encrypt=True,
                      update_headers=None,
                      **kwargs) -> aiohttp.ClientResponse:
        """统一请求方法 - 确保资源正确管理"""
        # 保存原始参数用于重试
        original_params = dict(
            method=method, url=url, max_retries=max_retries, retry_delay=retry_delay,
            is_catch_response_exception=is_catch_response_exception,
            need_encrypt=need_encrypt,
            update_headers=update_headers,
            kwargs=kwargs
        )

        params = kwargs.get('params')
        data = kwargs.get('data')
        
        # 处理数据
        request_data = None
        if data is not None and data != 'null':
            request_data = json.dumps(data, separators=(',', ':'))

        # 构建URL
        full_url = url
        if params:
            full_url += '?' + urllib.parse.urlencode(params).replace('%2C', ',')

        # 日志信息预处理（还原原始格式）
        data_string = f" | data:{json.dumps(request_data)[:200]}" if request_data else ""
        params_string = f" | params:{json.dumps(params)[:200]}" if params else ""
        request_info = f"{full_url}{data_string}{params_string}"

        # 处理加密相关
        if need_encrypt:
            self.__request_encrypt(url, params, data if data != 'null' else None)

        # 头信息
        headers = dict(self._session.headers)
        if update_headers:
            headers.update(update_headers)

        # 代理设置
        proxy = None
        if self._proxy_url:
            if not self._proxy_url.startswith('socks'):
                proxy = self._proxy_url

        # 重试逻辑
        for attempt in range(max_retries):
            try:
                response = await self._session.request(
                    method=method.upper(),
                    url=full_url,
                    data=request_data,
                    headers=headers,
                    proxy=proxy,
                    **{k: v for k, v in kwargs.items() if k not in ['params', 'data']}
                )

                if is_catch_response_exception:
                    return await self.__handle_xhs_response_exceptions(response, request_info)
                return response
                    
            except aiohttp.ClientError as e:
                logger.warning(f"尝试第 {attempt + 1}/{max_retries} 次时出错: {request_info} - {e}")
                if attempt < max_retries - 1:
                    await asyncio.sleep(retry_delay)
                else:
                    logger.error(f"重试 {max_retries} 次后仍然失败: {request_info}")
                    logger.exception(e)
                    raise session_exceptions.RequestMaxRetryError(str(e))

            except session_exceptions.NeedScanLogin as e:
                if self._sid is None:
                    logger.error(f"需要扫描二维码, 但由于没有设置app的sid, 无法自动通过: {request_info}")
                    raise

                await self.apis.auth.pass_scan_124(
                    verifyType=e['verifyType'],
                    verifyBiz=e['VerifyCode'],
                    verifyUuid=e['verifyUuid'],
                    sourceSite=f"https://www.xiaohongshu.com/explore",
                    did=self._did,
                    sid=self._sid
                )
                logger.success(f"扫码过验证码成功, 重新提交该次请求 | {request_info}")



                return await self.request(
                        original_params['method'],
                        original_params['url'],
                        original_params['max_retries'],
                        original_params['retry_delay'],
                        original_params['is_catch_response_exception'],
                        original_params['need_encrypt'],
                        original_params['update_headers'],
                        **original_params['kwargs']
                    )

            except Exception as e:
                logger.error(f"请求异常: {request_info}")
                logger.exception(e)
                raise

    async def close_session(self):
        """安全关闭会话和连接器"""
        if self._session:
            # 确保关闭前完成所有未完成的response
            if hasattr(self._session, '_connector'):
                # 关闭连接器并清理待处理连接
                connector = self._session._connector
                if connector:
                    connector.close()  # 强制关闭
                    connector._cleanup() if hasattr(connector, '_cleanup') else None

            await self._session.close()
            self._session = None

        # 强制cleanup
        if self._connector:
            if hasattr(self._connector, '_cleanup'):
                self._connector._cleanup()
            self._connector = None

        # 确保完成
        await asyncio.sleep(0.01)  # 给时间完成关闭




async def create_xhs_session(
    web_session: str = None,
    proxy: str = None,
    did: str = None,
    sid: str = None,
) -> XHS_Session:
    """创建XHS_Session实例"""
    session = XHS_Session(web_session, proxy_url=proxy, did=did, sid=sid)
    await session._initialize()
    return session
```

### scripts/units/base_response.py

```python
from typing import Generic, TypeVar, Optional
from pydantic import BaseModel, Field

T = TypeVar('T')

class BaseResponse(BaseModel, Generic[T]):
    code: int = Field(..., description="状态码")
    message: str = Field(..., description="提示信息")
    info: Optional[str] = Field(None, description="附加信息")
    data: Optional[T] = Field(None, description="业务数据")

    class Config:
        json_schema_extra = {
            "example": {
                "code": 200,
                "message": "成功",
                "info": "操作成功完成",
                "data": {"key": "value"}
            }
        }
```

### scripts/units/fuck_reverse_crypto/asymmetric.py

```python
```

### scripts/units/fuck_reverse_crypto/bitwise_operations.py

```python

def unsigned_left_shift(value, shift):
    """无符号左移"""
    return (value << shift) & 0xFFFFFFFF


def unsigned_right_shift(value, shift):
    """无符号右移"""
    return (value & 0xFFFFFFFF) >> shift
```

### scripts/units/fuck_reverse_crypto/encoding.py

```python
def base64_encode(data: bytes, custom_alphabet: str = None) -> bytes:
    """Base64 编码
    
    将输入的字节序列编码为Base64字符串。可选使用自定义字母表进行编码。
    
    Args:
        str: 要编码的字节序列
        custom_alphabet: 可选的自定义Base64字母表，长度必须为64个字符。
                        默认使用标准Base64字母表 (A-Z, a-z, 0-9, +/)
    
    Returns:
        编码后的Base64字符串
    """
    # 标准 Base64 编码表 (64个字符)
    STANDARD_ALPHABET = b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'
    
    # 如果传入了自定义编码表，使用它
    ALPHABET = custom_alphabet.encode() if custom_alphabet else STANDARD_ALPHABET
    ENCODE_TRANS = bytes.maketrans(STANDARD_ALPHABET, ALPHABET)
    
    # 标准 Base64 编码
    from base64 import b64encode
    return b64encode(data).translate(ENCODE_TRANS)






def base64_decode(encoded_str: str | bytes, custom_alphabet: str = None) -> bytes:
    """Base64 解码
    
    将Base64编码的字符串解码为原始字节序列。如果编码时使用了自定义字母表，
    解码时需要提供相同的字母表。
    
    Args:
        encoded_str: Base64编码的字符串
        custom_alphabet: 解码使用的自定义Base64字母表，必须与编码时使用的相同。
                        默认使用标准Base64字母表 (A-Z, a-z, 0-9, +/)
    
    Returns:
        解码后的字节序列
        
    Raises:
        binascii.Error: 如果输入的Base64字符串格式不正确
    """
    # 标准 Base64 编码表 (64个字符)
    standard_alphabet = b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'
    
    # 如果传入了自定义编码表，使用它
    alphabet = custom_alphabet.encode() if custom_alphabet else standard_alphabet
    
    # 将自定义编码转换为标准 Base64 编码表
    decode_trans = bytes.maketrans(alphabet, standard_alphabet)
    
    # 先将自定义编码转换为标准编码，然后再解码
    if type(encoded_str) == str:
        encoded = encoded_str.encode()
    else:
        encoded = encoded_str
    
    from base64 import b64decode
    decoded_str = b64decode(encoded.translate(decode_trans))
    
    return decoded_str

def hex_encode(data: bytes) -> str:
    """Hex 编码"""
    return data.hex()

def hex_decode(encoded_data: str) -> bytes:
    """Hex 解码"""
    return bytes.fromhex(encoded_data)

def url_encode(data: str) -> str:
    """URL 编码"""
    from urllib.parse import quote
    return quote(data)

def url_decode(encoded_data: str) -> str:
    """URL 解码"""
    from urllib.parse import unquote
    return unquote(encoded_data)
```

### scripts/units/fuck_reverse_crypto/hash_functions.py

```python
import hashlib
import zlib


def md5_encode(data: str) -> str:
    return hashlib.md5(data.encode()).hexdigest()

def sha256_encode(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()

def sha1_encode(data: str) -> str:
    return hashlib.sha1(data.encode()).hexdigest()

def sha256_encode(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()

def crc32_encode(data: str) -> str:
    return zlib.crc32(data.encode())
```

### scripts/units/fuck_reverse_crypto/symmetric.py

```python
```

### scripts/units/singleton.py

```python
def singleton(cls):
    instances = {}
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance
```

