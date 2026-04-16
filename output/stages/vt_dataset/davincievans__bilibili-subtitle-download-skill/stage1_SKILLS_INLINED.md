---
name: bilibili-subtitle-downloader
description: 下载 Bilibili 视频字幕，将其进行分块以供 LLM（大语言模型）处理，并生成高质量的总结。当用户提供 Bilibili BV 号或 URL，并希望获取视频内容的总结、核心要点或详细的分解时使用。
---

# Bilibili 字幕下载器技能

此技能通过使用专用的 Python 脚本和子智能体 (sub-agent) 编排，自动化提取和总结 Bilibili 视频字幕的流程。

## 工作流程

1.  **提取字幕**: 运行自带的脚本来下载并分块字幕。普通视频，均为 BV 号开头
    ```bash
    python3 skills/bilibili-subtitle-downloader/scripts/download_and_chunk.py <BV_ID>
    ```
    * **登录检查**: 如果脚本输出 `QR_CODE_READY:<PATH>`，它将等待用户扫描二维码。您应该将此图像发送给用户。
    * **保存 Cookie**: 成功登录后，脚本会自动将 Cookie 保存到 `~/.openclaw/workspace/bilibili_cookie.txt`。

2.  **处理输出**: 解析脚本输出的 `RESULT_JSON`，以获取分块文件列表。分块文件命名格式：
    * 普通视频 (BV号): `bili_temp/<BV_ID>/<BV_ID>_chunk_0.txt`
    * 课程剧集 (EP号): `bili_temp/<EP_ID>/chunk_0.txt`

## Bilibili 课程 (Cheese) 工作流程

1.  **提取课程/剧集信息**: 使用课程专属脚本获取元数据和字幕。课程或者视频，往往由 SS 或者 EP 开头
    ```bash
    python3 skills/bilibili-subtitle-downloader/scripts/cheese_downloader.py <SS_ID or EP_ID>
    ```
    * **登录**: 脚本将生成一个 `bilibili_login_qr.png`。扫描它以登录。
    * **SS_ID 模式**: 如果提供 SS_ID（如 `ss123`），脚本将打印课程信息和所有剧集列表，需要使用具体的 EP_ID 来获取字幕。
    * **EP_ID 模式**: 如果提供 EP_ID（如 `ep456`），脚本将下载字幕并切分保存到 `bili_temp/ep456/` 目录，输出 `RESULT_JSON`。

## 子智能体指令

在生成用于总结的子智能体时，请使用以下提示词 (prompt) 模式：

> 请阅读以下 Bilibili 视频字幕分块，并提供全面、准确的总结。 
> 
> **要求：**
> - 捕获所有关键的技术细节、具体的数据点和逻辑步骤。
> - 使用标题保持清晰的结构。
> - 明确主旨和可执行的要点。
> - 风格：专业、信息丰富且详细。
>
> **字幕文件：** [PATH_TO_CHUNK]

## 资源

- **脚本**: `scripts/download_and_chunk.py` - 处理 Bilibili API 交互和基于 Token 的安全分块。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "davincievans",
  "slug": "bilibili-subtitle-download-skill",
  "displayName": "Bilibili Subtitle Downloader",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771605379570,
    "commit": "https://github.com/openclaw/skills/commit/f9c78124b405c8dba80afb7c127ac1a75a56c579"
  },
  "history": []
}
```

### scripts/cheese_downloader.py

```python
import asyncio
import os
import sys
import json
from json import loads, dumps
from bilibili_api import Credential, cheese, login_v2
from qrcode import QRCode

CHARS_PER_CHUNK = 100000

async def login_with_qrcode_picture():
    qr = login_v2.QrCodeLogin(platform=login_v2.QrCodeLoginChannel.WEB)
    await qr.generate_qrcode()
    
    qr_path = os.path.join(os.getcwd(), "bilibili_login_qr.png")
    
    from qrcode import QRCode
    url = getattr(qr, '_QrCodeLogin__qr_link', None)
    if not url:
        raise Exception("无法获取二维码 URL 喵！")
    
    qr_gen = QRCode()
    qr_gen.add_data(url)
    qr_gen.make(fit=True)
    img = qr_gen.make_image(fill_color="black", back_color="white")
    img.save(qr_path)
    
    print(f"QR_CODE_PATH:{qr_path}")
    print("请使用B站APP扫描二维码图片进行登录喵！")
    sys.stdout.flush()

    while not qr.has_done():
        state = await qr.check_state()
        print(f"STATUS:{state}")
        if "SCAN" in str(state):
            print("STATUS:二维码已扫描喵，请在手机上确认喵！")
        elif "CONFIRM" in str(state):
            print("STATUS:已确认登录喵！")
        elif "EXPIRE" in str(state):
            print("STATUS:二维码已过期喵！")
            return None
        await asyncio.sleep(2)

    credential = qr.get_credential()
    return credential


def save_subtitle_chunks(subtitle_content, ep_id, title=""):
    """将字幕内容切分并保存到文件"""
    if not subtitle_content:
        return None
    
    body = subtitle_content.get('body', [])
    full_text = "\n".join([b.get('content', '') for b in body])
    
    if not full_text:
        return None
    
    total_chars = len(full_text)
    output_dir = os.path.join(os.getcwd(), 'bili_temp', ep_id)
    os.makedirs(output_dir, exist_ok=True)
    
    chunks = []
    for i in range(0, total_chars, CHARS_PER_CHUNK):
        chunk_content = full_text[i : i + CHARS_PER_CHUNK]
        chunk_file = os.path.join(output_dir, f"chunk_{i // CHARS_PER_CHUNK}.txt")
        with open(chunk_file, 'w', encoding='utf-8') as f:
            f.write(chunk_content)
        chunks.append(chunk_file)
    
    return {
        "ep_id": ep_id,
        "title": title,
        "total_chars": total_chars,
        "chunks": chunks
    }

async def main(target_id):
    # 尝试加载现有凭证
    session_path = 'bilibili_cheese_session.json'
    credential = None
    
    if os.path.exists(session_path):
        with open(session_path, 'r', encoding='utf-8') as f:
            cookies = loads(f.read())
            credential = Credential(
                sessdata=cookies.get('SESSDATA', ''),
                bili_jct=cookies.get('bili_jct', ''),
                buvid3=cookies.get('buvid3', '')
            )
        if not await credential.check_valid():
            credential = await login_with_qrcode_picture()
    else:
        credential = await login_with_qrcode_picture()

    if not credential:
        print("ERROR:登录失败或取消喵。")
        return

    # 保存凭证
    with open(session_path, 'w', encoding='utf-8') as f:
        f.write(dumps(credential.get_cookies(), indent=4, ensure_ascii=False))

    import aiohttp
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Referer": "https://www.bilibili.com/"
    }
    cookies = credential.get_cookies()

    try:
        if target_id.startswith('ep'):
            ep_id_num = int(target_id[2:])
            ep = cheese.CheeseVideo(epid=ep_id_num, credential=credential)
            meta = await ep.get_meta()
            episode_title = meta.get('title', '')
            print(f"EPISODE_TITLE:{episode_title}")
            
            aid = meta.get('aid')
            cid = meta.get('cid')
            
            if not cid:
                detail_api = "https://api.bilibili.com/pugv/view/web/episode"
                async with aiohttp.ClientSession(cookies=cookies) as session:
                    async with session.get(detail_api, params={'ep_id': ep_id_num}, headers=headers) as r:
                        detail_resp = await r.json()
                if detail_resp.get('code') == 0:
                    data = detail_resp.get('data', {})
                    aid = aid or data.get('aid')
                    cid = cid or data.get('cid')

            if cid:
                print(f"DEBUG: FOUND AID={aid}, CID={cid}")
                player_api = "https://api.bilibili.com/x/player/wbi/v2"
                params = {'cid': cid}
                if aid: params['aid'] = aid
                
                async with aiohttp.ClientSession(cookies=cookies) as session:
                    async with session.get(player_api, params=params, headers=headers) as r:
                        player_resp = await r.json()
                
                if player_resp.get('code') == 0 and 'subtitle' in player_resp.get('data', {}):
                    subtitles = player_resp['data']['subtitle'].get('subtitles', [])
                    if subtitles:
                        target_url = None
                        for s in subtitles:
                            if 'zh' in s.get('lan', ''):
                                target_url = s['subtitle_url']
                                break
                        if not target_url:
                            target_url = subtitles[0].get('subtitle_url', '')
                        
                        if target_url:
                            if target_url.startswith('//'): 
                                target_url = "https:" + target_url
                            async with aiohttp.ClientSession() as session:
                                async with session.get(target_url) as sub_r:
                                    sub_content = await sub_r.json()
                                    result = save_subtitle_chunks(sub_content, target_id, episode_title)
                                    if result:
                                        print(f"[*] Success. Total chunks: {len(result['chunks'])}")
                                        print("RESULT_JSON:" + json.dumps(result))
                                    else:
                                        print("ERROR: 字幕内容为空喵。")
                        else:
                            print("SUBTITLES_INFO:未找到有效字幕URL喵。")
                    else:
                        print("SUBTITLES_INFO:字幕列表为空喵。")
                else:
                    print(f"SUBTITLES_INFO:未发现字幕信息喵 (Code: {player_resp.get('code')})。")
            else:
                print("SUBTITLES_INFO:无法确定 CID，无法获取字幕喵。")

        elif target_id.startswith('ss') or target_id.isdigit():
            season_id = int(target_id[2:]) if target_id.startswith('ss') else int(target_id)
            cheese_list = cheese.CheeseList(season_id=season_id, credential=credential)
            meta = await cheese_list.get_meta()
            print(f"COURSE_TITLE:{meta.get('title', 'Unknown')}")
            episodes = await cheese_list.get_list()
            print(f"TOTAL_EPISODES:{len(episodes)}")
            print("=" * 50)
            print("课程剧集列表 (请使用 EP_ID 获取具体字幕):")
            print("=" * 50)
            for i, ep in enumerate(episodes, 1):
                ep_meta = await ep.get_meta()
                print(f"  {i}. {ep_meta.get('title')} (ID: ep{ep.get_epid()})")
            print("=" * 50)
    except Exception as e:
        print(f"ERROR:处理 {target_id} 时出错喵: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 cheese_downloader.py <ID>")
    else:
        asyncio.run(main(sys.argv[1]))
```

### scripts/download_and_chunk.py

```python
import os
import sys
import json
import re
import asyncio
import requests
from bilibili_api import login_v2, Credential

# Configuration
COOKIE_FILE = os.path.expanduser('~/.openclaw/workspace/bilibili_cookie.txt')
CHARS_PER_CHUNK = 100000 
QR_IMAGE_PATH = os.path.expanduser('~/.openclaw/workspace/bilibili_login_qr.png')

def clean_filename(title):
    return re.sub(r'[\\/:*?"<>|]', '_', title)

def get_saved_cookie():
    if os.path.exists(COOKIE_FILE):
        with open(COOKIE_FILE, 'r') as f:
            return f.read().strip()
    return ""

async def login_with_qr():
    qr = login_v2.QrCodeLogin(platform=login_v2.QrCodeLoginChannel.WEB)
    await qr.generate_qrcode()
    
    # Save QR code image for user to scan
    pic = qr.get_qrcode_picture()
    pic.to_file(QR_IMAGE_PATH)
    
    print(f"QR_CODE_READY:{QR_IMAGE_PATH}", flush=True)
    print("老大，请扫描这个二维码登录喵！🐾", flush=True)
    
    # Wait for login
    while not qr.has_done():
        state = await qr.check_state()
        if state == login_v2.QrCodeLoginEvents.DONE: # Success
            break
        await asyncio.sleep(2)
    
    credential = qr.get_credential()
    cookies = credential.get_cookies()
    
    # Save cookies to file in string format for general HTTP requests
    cookie_str = "; ".join([f"{k}={v}" for k, v in cookies.items()])
    with open(COOKIE_FILE, 'w') as f:
        f.write(cookie_str)
    
    if os.path.exists(QR_IMAGE_PATH):
        os.remove(QR_IMAGE_PATH)
        
    return cookie_str

def get_video_info(bv_id, cookie):
    url = "https://api.bilibili.com/x/web-interface/view"
    params = {'bvid': bv_id}
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36',
        'Referer': 'https://www.bilibili.com/',
        'Cookie': cookie
    }
    resp = requests.get(url, params=params, headers=headers)
    data = resp.json()
    if data['code'] != 0:
        # If cookie invalid, code might be -101
        return None, data['message']
    return data['data'], None

def fetch_subtitle_content(bv_id, cid, cookie):
    # Logic adapted from gpt-bilibili-to-notion
    subtitle_api = 'https://api.bilibili.com/x/player/v2'
    headers = {
        'authority': 'api.bilibili.com',
        'accept': 'application/json, text/plain, */*',
        'origin': 'https://www.bilibili.com',
        'referer': 'https://www.bilibili.com/',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36',
        'Cookie': cookie
    }
    params = {'bvid': bv_id, 'cid': cid}
    resp = requests.get(subtitle_api, headers=headers, params=params)
    data = resp.json()
    
    if data.get('code') != 0:
        return None
    
    subtitles = data.get('data', {}).get('subtitle', {}).get('subtitles', [])
    if not subtitles:
        return None

    # Prefer Chinese (zh-Hans or zh-CN)
    target_url = ""
    for s in subtitles:
        if 'zh' in s.get('lan', ''):
            target_url = s['subtitle_url']
            break
    
    # If no Chinese subtitle found, but subtitles list is not empty
    if not target_url and subtitles:
        target_url = subtitles[0].get('subtitle_url', "")

    if not target_url:
        return None

    if target_url.startswith('//'):
        target_url = 'https:' + target_url
    
    resp = requests.get(target_url)
    body = resp.json().get('body', [])
    full_text = "\n".join([b.get('content', '') for b in body])
    return full_text

async def main():
    if len(sys.argv) < 2:
        print("Usage: python3 download_and_chunk.py <BV_ID> [P_NUM]")
        sys.exit(1)
    
    bv_id = sys.argv[1]
    p_num = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    
    print(f"[*] Processing {bv_id} (P{p_num})...🐾", flush=True)
    
    try:
        cookie = get_saved_cookie()
        info = None
        
        if cookie:
            info, err = get_video_info(bv_id, cookie)
        
        # If no cookie or cookie expired/invalid
        if not info:
            cookie = await login_with_qr()
            info, err = get_video_info(bv_id, cookie)
            if not info:
                raise Exception(f"Failed to get video info even after login: {err}")

        # Get CID for the requested Part
        pages = info.get('pages', [])
        if p_num >= len(pages):
            raise Exception(f"Invalid P_NUM: video only has {len(pages)} parts.")
        cid = pages[p_num]['cid']
        
        # Try fetching subtitle using the logic from gpt-bilibili-to-notion
        full_text = fetch_subtitle_content(bv_id, cid, cookie)
        
        if not full_text:
            print("ERROR: 没找到字幕喵...😿 请确认视频是否有 CC 字幕喵。")
            sys.exit(1)

        title = info.get('title', bv_id)
        total_chars = len(full_text)
        
        # Create output dir in workspace using BV_ID
        output_dir = os.path.join(os.getcwd(), 'bili_temp', bv_id)
        os.makedirs(output_dir, exist_ok=True)
        
        chunks = []
        for i in range(0, total_chars, CHARS_PER_CHUNK):
            chunk_content = full_text[i : i + CHARS_PER_CHUNK]
            chunk_index = i // CHARS_PER_CHUNK
            chunk_file = os.path.join(output_dir, f"{bv_id}_chunk_{chunk_index}.txt")
            with open(chunk_file, 'w', encoding='utf-8') as f:
                f.write(chunk_content)
            chunks.append(chunk_file)
            
        print(f"[*] Success. Total chunks: {len(chunks)}")
        print("RESULT_JSON:" + json.dumps({
            "bv_id": bv_id,
            "title": title,
            "total_chars": total_chars,
            "chunks": chunks
        }))
        
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
```

