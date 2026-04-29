---
name: twitter-agent-skill
description: "Cookie-based Twitter/X automation toolkit (timeline, notifications, posting, follow ops) for OpenClaw agents."
metadata:
  openclaw:
    emoji: "🐦"
    requires:
      bins: ["python", "git"]
---

# twitter-agent-skill

## Summary
Async Twitter/X client and scripts that rely on auth_token + ct0 cookies (no official API keys). Supports:
- Home timeline fetch + summary (`scripts/timeline_summary.py`).
- Notifications fetch + signal analysis (`scripts/fetch_notifications.py`, `scripts/analyze_signal.py`).
- Posting and follow automation via env-driven account labels (`scripts/post_custom_tweet.py`, `scripts/follow_account.py`).
- Full async client (`twitter_api/`) with modules for tweets, users, relationships, DMs, etc.

## Setup
1. `pip install -r requirements.txt` (Python 3.10+).
2. Copy `.env.example` → `.env` and fill cookies per account (auth_token + ct0 from logged-in sessions).
3. Run scripts from repo root, e.g.:
   ```
   python scripts/timeline_summary.py
   python scripts/post_custom_tweet.py account_a "hello"
   python scripts/follow_account.py thenfter07
   ```

## Notes
- Env variable names are generic (`ACCOUNT_A_AUTH_TOKEN`, etc.); rename as needed and adjust `ACCOUNT_ENV` dicts in the scripts.
- Respect Twitter/X ToS and do not spam.
- Designed for GanClaw social ops, but neutral enough for other agents to reuse.

## [Additional Markdown]

### README.md

# Twitter Agent Skill

Async tooling for Twitter/X automations that rely on cookie-based auth (`auth_token` + `ct0`). This packages the client wrappers and helper scripts we use in GanClaw’s social stack so other agents don’t have to rebuild the plumbing.

## Features
- `twitter_api/` package (aiohttp) with modules for tweets, users, relationships, timeline service, etc.
- Helper scripts under `scripts/`:
  - `timeline_summary.py` – fetch the home timeline and summarize top authors/topics.
  - `fetch_notifications.py` – pull notifications and store them as JSON.
  - `analyze_signal.py` – combine timeline + notifications into a markdown signal report.
  - `post_custom_tweet.py` – publish a tweet from any configured account.
  - `follow_account.py` – make every configured account follow a given handle.
- Auth is session-based (same cookies your browser uses) so there’s no dependency on official API keys.

## Requirements
- Python 3.10+
- `pip install -r requirements.txt`
- `.env` file with session cookies for each account you want to automate.

### Environment variables
Copy `.env.example` to `.env` and fill the cookies for each account you care about. Example:
```
ACCOUNT_A_AUTH_TOKEN=auth_token_here
ACCOUNT_A_CT0=ct0_here
ACCOUNT_B_AUTH_TOKEN=
ACCOUNT_B_CT0=
...
```
You can rename the env keys—just update `ACCOUNT_ENV` in the helper scripts so the labels match the keys you choose.

## Usage
```
git clone https://github.com/GAN12003/twitter-agent-skill.git
cd twitter-agent-skill
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env  # fill in your auth_token + ct0 values

# timeline + notification summaries
python scripts/timeline_summary.py
python scripts/fetch_notifications.py
python scripts/analyze_signal.py

# posting / following (pass one of the logical account labels)
python scripts/post_custom_tweet.py account_a "hello from the telemetry deck"
python scripts/follow_account.py thenfter07
```
All scripts load the `.env` in the repo root. Remove accounts you don’t need.

## Notes
- `auth_token`/`ct0` come from a logged-in X session; export them carefully and keep the `.env` private.
- Respect Twitter/X ToS—don’t spam, and avoid aggressive automation.
- This toolkit was born out of the PixelAgents/Sentinel work, but nothing inside is project-specific; rename labels or extend the scripts as you see fit.

## License
MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gan12003",
  "slug": "twitter-api",
  "displayName": "Twitter API Integration (Web Reversed )",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771704354892,
    "commit": "https://github.com/openclaw/skills/commit/867324c3b7c9b9c6bf2c9cb192b52872a7041d31"
  },
  "history": []
}
```

### requirements.txt

```text
aiohttp>=3.9
```

### scripts/analyze_signal.py

```python
import json
import pathlib
import datetime
import re
import collections

BASE = pathlib.Path(r"C:\Users\IFLW016\Desktop\GanClaw_Workspace\_shared\social_ops")
TIMELINE_PATH = BASE / "timeline_raw.json"
NOTIF_PATH = BASE / "notifications_raw.json"
RESEARCH_DIR = BASE / "research"
RESEARCH_DIR.mkdir(exist_ok=True)

timeline = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
notifications = json.loads(NOTIF_PATH.read_text(encoding="utf-8"))

words = collections.Counter()
handles_counter = collections.Counter()
entry_points = []
relevant_keywords = {"openclaw", "ai", "agent", "agents", "crypto", "bot", "automation", "workflow", "trading", "defi", "polygon", "felix", "pixel"}

for tweet in timeline:
    text = tweet.get("text", "")
    user = tweet.get("user", {})
    handle = user.get("username", "")
    if handle:
        handles_counter[handle] += 1
    tokens = re.findall(r"[A-Za-z0-9']+", text.lower())
    for token in tokens:
        if len(token) > 3:
            words[token] += 1
    if any(key in text.lower() for key in ["openclaw", "ai", "agent", "crypto", "automation", "trading", "bot"]):
        entry_points.append({
            "handle": handle,
            "display": user.get("display_name", ""),
            "id": tweet.get("id"),
            "text": text[:240]
        })

top_words = [word for word, _ in words.most_common(50) if word in relevant_keywords][:10]
top_handles = handles_counter.most_common(10)

users = notifications.get("globalObjects", {}).get("users", {})
notif_snapshot = [
    {"handle": info.get("screen_name"), "name": info.get("name")}
    for _, info in list(users.items())[:8]
]

now = datetime.datetime.utcnow()
stamp = now.strftime("%Y%m%dT%H%M%SZ")
md_lines = [f"# Social Intelligence Signal — {now.isoformat()}Z", ""]

md_lines.append("## Topics gaining traction")
if top_words:
    for word in top_words:
        md_lines.append(f"- **{word}**")
else:
    md_lines.append("- (No obvious AI/crypto/OpenClaw keywords in sample)")
md_lines.append("")

md_lines.append("## Notable accounts to watch")
if top_handles:
    for handle, count in top_handles:
        md_lines.append(f"- @{handle} (approx {count} mentions)")
else:
    md_lines.append("- (None surfaced)")
md_lines.append("")

md_lines.append("## Potential conversation entry points")
if entry_points:
    for item in entry_points[:8]:
        md_lines.append(f"- @{item['handle']} — {item['text']} (tweet {item['id']})")
else:
    md_lines.append("- None flagged this cycle")
md_lines.append("")

md_lines.append("## Notifications snapshot")
if notif_snapshot:
    for item in notif_snapshot:
        md_lines.append(f"- @{item['handle']} ({item['name']})")
else:
    md_lines.append("- No new notifications")
md_lines.append("")

md_path = RESEARCH_DIR / f"{stamp}-signal.md"
raw_path = RESEARCH_DIR / f"{stamp}-raw.json"
md_path.write_text('\n'.join(md_lines), encoding='utf-8')
raw_path.write_text(json.dumps({"timeline": timeline[:40], "notifications": notifications}, indent=2), encoding='utf-8')

print(md_path)
print(raw_path)
```

### scripts/fetch_notifications.py

```python
import asyncio
import json
import os
from pathlib import Path

from twitter_api.twitter import Twitter

BASE = Path(__file__).parent
ENV_PATH = BASE / '.env'
OUT_PATH = BASE / 'notifications_raw.json'

def load_env(path: Path) -> None:
    if not path.is_file():
        return
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        key, val = line.split('=', 1)
        os.environ.setdefault(key.strip(), val.strip())


async def main():
    load_env(ENV_PATH)
    auth = os.environ.get('GANCLAW_X_PRIMARY_AUTH_TOKEN')
    ct0 = os.environ.get('GANCLAW_X_PRIMARY_CT0')
    if not auth or not ct0:
        raise SystemExit('Missing auth env vars')
    twitter = Twitter(auth, ct0)
    data = await twitter.user.get_notifications()
    if data is None:
        raise SystemExit('No data (auth failure?)')
    OUT_PATH.write_text(json.dumps(data, indent=2), encoding='utf-8')
    print(json.dumps({'saved': str(OUT_PATH), 'notifications': len(data.get('globalObjects', {}).get('tweets', {}))}))


if __name__ == '__main__':
    asyncio.run(main())
```

### scripts/follow_account.py

```python
import os
import sys
import asyncio

from twitter_api.core.client import TwitterAPIClient
from twitter_api.api.user import UserAPI
from twitter_api.api.relationship import RelationshipAPI

# Map logical account labels to env variable names.
# Adjust or extend the mapping for your workspace.
ACCOUNT_ENV = {
    "account_a": ("ACCOUNT_A_AUTH_TOKEN", "ACCOUNT_A_CT0"),
    "account_b": ("ACCOUNT_B_AUTH_TOKEN", "ACCOUNT_B_CT0"),
    "account_c": ("ACCOUNT_C_AUTH_TOKEN", "ACCOUNT_C_CT0"),
    "account_d": ("ACCOUNT_D_AUTH_TOKEN", "ACCOUNT_D_CT0"),
}


def load_env() -> None:
    cwd = os.path.abspath(os.getcwd())
    for path in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
            break


def get_client(account: str) -> TwitterAPIClient:
    if account not in ACCOUNT_ENV:
        raise SystemExit(f"Unknown account: {account}")
    auth_env, ct0_env = ACCOUNT_ENV[account]
    auth = os.environ.get(auth_env, "").strip()
    ct0 = os.environ.get(ct0_env, "").strip()
    if not auth or not ct0:
        raise SystemExit(f"Missing auth or ct0 env for {account}")
    return TwitterAPIClient(auth, ct0=ct0)


async def follow(account: str, target: str) -> str:
    client = get_client(account)
    user_api = UserAPI(client)
    rel_api = RelationshipAPI(client)
    user_id = await user_api.get_user_id_by_screen_name(target)
    if not user_id:
        return f"{account}: failed to resolve @{target}"
    resp = await rel_api.follow_user(user_id)
    if isinstance(resp, dict):
        if resp.get("following") or resp.get("result") == "following":
            return f"{account}: now following @{target}"
        if resp.get("errors"):
            return f"{account}: {resp.get('errors')}"
    return f"{account}: follow request sent"


def main():
    if len(sys.argv) < 2:
        print("Usage: py follow_account.py <screen_name>")
        raise SystemExit(1)
    target = sys.argv[1].lstrip("@")
    load_env()
    async def runner():
        for account in ACCOUNT_ENV.keys():
            try:
                msg = await follow(account, target)
                print(msg)
            except Exception as exc:
                print(f"{account}: error {exc}")
    asyncio.run(runner())


if __name__ == "__main__":
    main()
```

### scripts/post_custom_tweet.py

```python
import os
import sys
import asyncio

from twitter_api.core.client import TwitterAPIClient
from twitter_api.api.tweet import TweetAPI

# Map logical account labels to env variable names.
# Rename or extend as needed for your workspace.
ACCOUNT_ENV = {
    "account_a": ("ACCOUNT_A_AUTH_TOKEN", "ACCOUNT_A_CT0"),
    "account_b": ("ACCOUNT_B_AUTH_TOKEN", "ACCOUNT_B_CT0"),
    "account_c": ("ACCOUNT_C_AUTH_TOKEN", "ACCOUNT_C_CT0"),
    "account_d": ("ACCOUNT_D_AUTH_TOKEN", "ACCOUNT_D_CT0"),
}


def load_env():
    cwd = os.path.abspath(os.getcwd())
    for path in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
            break


async def post(account: str, text: str):
    if account not in ACCOUNT_ENV:
        raise SystemExit(f"Unknown account: {account}")
    auth_env, ct0_env = ACCOUNT_ENV[account]
    auth = os.environ.get(auth_env, "").strip()
    ct0 = os.environ.get(ct0_env, "").strip()
    if not auth or not ct0:
        raise SystemExit(f"Missing auth or ct0 env for account {account}")
    client = TwitterAPIClient(auth, ct0=ct0)
    api = TweetAPI(client)
    resp = await api.create_tweet(text)
    if not resp:
        raise SystemExit("Empty response from API")
    data = resp.get("data", {})
    ct = data.get("create_tweet") or {}
    tweet_results = ct.get("tweet_results") or {}
    result = tweet_results.get("result") if isinstance(tweet_results, dict) else {}
    tweet_id = result.get("rest_id") if isinstance(result, dict) else None
    print(f"Posted tweet for {account}, id={tweet_id}")


def main():
    if len(sys.argv) < 3:
        print("Usage: py post_custom_tweet.py <account> <tweet text>")
        raise SystemExit(1)
    account = sys.argv[1]
    text = " ".join(sys.argv[2:])
    load_env()
    asyncio.run(post(account, text))


if __name__ == "__main__":
    main()
```

### scripts/timeline_summary.py

```python
import os
import json
import asyncio
from datetime import datetime
from pathlib import Path

# Ensure we can import local twitter_api package
import sys
BASE_DIR = Path(__file__).parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from twitter_api.twitter import Twitter

ENV_PATH = BASE_DIR / '.env'
RAW_PATH = BASE_DIR / 'timeline_raw.json'
SUMMARY_PATH = BASE_DIR / 'timeline_summary.txt'


def load_env_file(path: Path) -> None:
    if not path.is_file():
        return
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        key, value = line.split('=', 1)
        key = key.strip()
        value = value.strip()
        os.environ.setdefault(key, value)


def format_tweet(t: dict, idx: int) -> str:
    user = t.get('user', {})
    metrics = t.get('metrics', {})
    text = (t.get('text', '') or '').replace('\n', ' ')
    lines = [
        f"{idx}. @{user.get('username','?')} — {user.get('display_name','')}",
        f"   Text: {text[:160]}{'…' if len(text) > 160 else ''}",
        f"   Likes {metrics.get('likes',0)}, RTs {metrics.get('retweets',0)}, Replies {metrics.get('replies',0)}, Quotes {metrics.get('quotes',0)}",
    ]
    if t.get('hashtags'):
        lines.append(f"   Hashtags: {' '.join(t['hashtags'][:5])}")
    if t.get('urls'):
        lines.append(f"   URLs: {t['urls'][0]}")
    lines.append(f"   Created: {t.get('created_at','')}")
    if t.get('is_promoted'):
        lines.append("   [PROMOTED]")
    return '\n'.join(lines)


def summarize(tweets: list) -> str:
    if not tweets:
        return "No tweets returned."
    top = tweets[:10]
    summary_blocks = [format_tweet(t, i+1) for i, t in enumerate(top)]
    return '\n\n'.join(summary_blocks)


def main():
    load_env_file(ENV_PATH)
    auth = os.environ.get('GANCLAW_X_PRIMARY_AUTH_TOKEN')
    ct0 = os.environ.get('GANCLAW_X_PRIMARY_CT0')
    if not auth or not ct0:
        raise SystemExit("Missing GANCLAW_X_PRIMARY_AUTH_TOKEN or GANCLAW_X_PRIMARY_CT0 in .env or environment")

    twitter = Twitter(auth, ct0)

    async def fetch():
        return await twitter.timeline.get_home_timeline_data(count=20)

    tweets = asyncio.run(fetch())

    RAW_PATH.write_text(json.dumps(tweets, indent=2, ensure_ascii=False), encoding='utf-8')
    SUMMARY_PATH.write_text(summarize(tweets), encoding='utf-8')

    print(json.dumps({
        'fetched': len(tweets),
        'raw_path': str(RAW_PATH),
        'summary_path': str(SUMMARY_PATH),
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    }))


if __name__ == '__main__':
    main()
```

### twitter_api/__init__.py

```python
"""
Twitter API Client Library

A well-structured library for interacting with Twitter's API.
This library provides a clean interface for common Twitter operations.
"""

__version__ = '1.0.0'

from .twitter import Twitter
from .core.client import TwitterAPIClient
from .api.user import UserAPI
from .config.settings import load_config, save_config, get_config_value, update_config_value

__all__ = ['Twitter', 'TwitterAPIClient', 'UserAPI'] 
```

### twitter_api/api/__init__.py

```python
"""
Twitter API endpoints implementation.
"""

from .tweet import TweetAPI
from .user import UserAPI
from .profile import ProfileAPI
from .relationship import RelationshipAPI
from .subscription import SubscriptionAPI
from .direct_message import DirectMessageAPI
from .timeline_service import TimelineService 
```

### twitter_api/api/direct_message.py

```python
from typing import Dict, Any, Optional, List

from ..core.client import TwitterAPIClient
from ..utils.constants import Endpoints, GraphQLQueries, COMMON_FEATURES
from ..utils.helpers import create_graphql_payload

class DirectMessageAPI:
    """
    API for direct message operations.
    """
    
    def __init__(self, client: TwitterAPIClient):
        """
        Initialize the Direct Message API.
        
        Args:
            client (TwitterAPIClient): Twitter API client
        """
        self.client = client
    
    async def send_dm(self, recipient_id: str, text: str) -> Optional[Dict[str, Any]]:
        """
        Send a direct message to a user.
        
        Args:
            recipient_id (str): ID of the recipient
            text (str): Message text
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            # Get the user's own ID
            user_info = await self.client.get(Endpoints.VERIFY_CREDENTIALS)
            if not user_info:
                return None
                
            user_id = user_info.get("id")
            
            # Prepare the payload
            json_payload = {
                "conversation_id": f"{user_id}-{recipient_id}",
                "recipient_ids": False,
                "request_id": f"{user_id}-{recipient_id}",  # This should be a unique ID
                "text": text,
                "cards_platform": "Web-12",
                "include_cards": 1,
                "include_quote_count": True,
                "dm_users": False
            }
            
            # Prepare query parameters
            query_params = {
                'ext': 'mediaColor,altText,mediaStats,highlightedLabel,voiceInfo,birdwatchPivot,superFollowMetadata,unmentionInfo,editControl,article',
                'include_ext_alt_text': 'true',
                'include_ext_limited_action_results': 'true',
                'include_reply_count': '1',
                'tweet_mode': 'extended',
                'include_ext_views': 'true',
                'include_groups': 'true',
                'include_inbox_timelines': 'true',
                'include_ext_media_color': 'true',
                'supports_reactions': 'true',
            }
            
            # Make the request
            return await self.client.post(Endpoints.CREATE_DM, json_data=json_payload, params=query_params)
        except Exception as e:
            import logging
            logging.error(f"Error in send_dm: {str(e)}")
            return None
    
    async def send_dm_to_multiple(self, recipient_ids: List[str], text: str) -> List[Optional[Dict[str, Any]]]:
        """
        Send a direct message to multiple users.
        
        Args:
            recipient_ids (List[str]): List of recipient IDs
            text (str): Message text
            
        Returns:
            List[Optional[Dict[str, Any]]]: List of responses from the API
        """
        results = []
        for recipient_id in recipient_ids:
            result = await self.send_dm(recipient_id, text)
            results.append(result)
        return results
    
    async def send_dm_by_screen_name(self, screen_name: str, text: str, user_api) -> Optional[Dict[str, Any]]:
        """
        Send a direct message to a user by screen name.
        
        Args:
            screen_name (str): Screen name of the recipient
            text (str): Message text
            user_api: User API instance for fetching user ID
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        user_id = await user_api.get_user_id_by_screen_name(screen_name)
        if user_id:
            return await self.send_dm(user_id, text)
        return None

    async def send_dm_with_memory(self, recipient_id: str, text: str, memory_manager=None) -> Optional[Dict[str, Any]]:
        """
        Send a direct message to a user and record the interaction in memory.
        
        Args:
            recipient_id (str): ID of the recipient
            text (str): Message text
            memory_manager: Optional memory manager to record the interaction
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        # Send the DM
        result = await self.send_dm(recipient_id, text)
        
        # Record in memory if memory manager is provided
        if memory_manager and result:
            try:
                # Get user info if available
                user_info = await self.client.get(f"users/show.json?user_id={recipient_id}")
                screen_name = user_info.get("screen_name", "unknown") if user_info else "unknown"
                
                # Create a memory record
                memory_record = {
                    "type": "direct_message",
                    "recipient_id": recipient_id,
                    "recipient_screen_name": screen_name,
                    "message": text,
                    "timestamp": result.get("created_at", None),
                    "message_id": result.get("id", None),
                    "success": True if result else False
                }
                
                # Store in memory
                await memory_manager.store_interaction(memory_record)
            except Exception as e:
                import logging
                logging.error(f"Error recording DM in memory: {str(e)}")
        
        return result
```

### twitter_api/api/profile.py

```python
import os
import logging
from typing import Dict, Any, Optional
from aiohttp import ClientSession, ClientTimeout, TCPConnector
from aiohttp.formdata import FormData
import aiohttp

from ..core.client import TwitterAPIClient
from ..utils.constants import Endpoints, UPLOAD_URL, PROFILE_HEADERS
from ..utils.helpers import create_form_data, read_image_as_base64

class ProfileAPI:
    """
    API for profile-related operations.
    """
    
    def __init__(self, auth_token: str, ct0: str = None):
        """
        Initialize the Profile API.
        
        Args:
            auth_token (str): Twitter API authentication token
            ct0 (str, optional): Twitter API ct0 value. Defaults to None.
        """
        self.client = TwitterAPIClient(auth_token, ct0)
        self.auth_token = auth_token
        self.ct0 = ct0
    
    async def update_profile_details(self, name: Optional[str] = None, description: Optional[str] = None, location: Optional[str] = None,
                                birthdate_day: str = "26", birthdate_month: str = "4", birthdate_year: str = "1996",
                                birthdate_visibility: str = "mutualfollow", birthdate_year_visibility: str = "self") -> dict:
        """Update profile details including name, bio, location and birthday."""
        try:
            # Set up headers
            headers = PROFILE_HEADERS.copy()
            headers.update({
                'content-type': 'application/x-www-form-urlencoded',
                'x-csrf-token': self.ct0
            })
            
            # Set up cookies
            cookies = {
                'auth_token': self.auth_token,
                'ct0': self.ct0
            }
            
            # Prepare the payload
            payload = {
                'birthdate_day': birthdate_day,
                'birthdate_month': birthdate_month,
                'birthdate_year': birthdate_year,
                'birthdate_visibility': birthdate_visibility,
                'birthdate_year_visibility': birthdate_year_visibility,
                'displayNameMaxLength': '50'
            }
            
            # Add optional fields if provided
            if name is not None:
                payload['name'] = name
            if description is not None:
                payload['description'] = description
            if location is not None:
                payload['location'] = location
            
            # Make the request
            async with aiohttp.ClientSession() as session:
                async with session.post(Endpoints.UPDATE_PROFILE, headers=headers, cookies=cookies, data=payload) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data
                    else:
                        response_text = await response.text()
                        logging.error(f"Failed to update profile. Status: {response.status}, Response: {response_text}")
                        return None
        except Exception as e:
            logging.error(f"Error in update_profile_details: {str(e)}")
            raise
    
    async def update_profile_settings(self, screen_name: str, allow_dms_from: str = 'all') -> dict:
        """Update profile settings including screen name and DM preferences."""
        payload = {
            'include_mention_filter': True,
            'include_nsfw_user_flag': True,
            'include_nsfw_admin_flag': True,
            'include_ranked_timeline': True,
            'include_alt_text_compose': True,
            'allow_dms_from': allow_dms_from,  # all, verified, following
            'dm_receipt_setting': 'all_disabled',
            'dm_quality_filter': 'disabled',
            'screen_name': screen_name
        }
        return await self.client.post(Endpoints.UPDATE_PROFILE_SETTINGS, data=payload)
    
    async def update_profile_photo(self, image_path: str) -> dict:
        """Update profile photo."""
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image file not found: {image_path}")

        total_bytes = os.path.getsize(image_path)
        media_type = "image/jpeg"  # You might want to detect this from the file

        # Initialize upload
        init_data = await self._initialize_upload(total_bytes, media_type, "profile_image")
        if not init_data:
            raise Exception("Failed to initialize media upload")
        
        media_id = init_data.get('media_id')

        # Upload chunks
        chunk_size = 4 * 1024 * 1024  # 4MB chunks
        with open(image_path, 'rb') as f:
            segment_index = 0
            while True:
                chunk = f.read(chunk_size)
                if not chunk:
                    break
                status = await self._upload_chunk(media_id, chunk, segment_index)
                if status != 204:
                    raise Exception(f"Failed to upload chunk {segment_index}")
                segment_index += 1

        # Finalize upload
        finalize_data = await self._finalize_upload(media_id, image_path)
        if not finalize_data:
            raise Exception("Failed to finalize media upload")

        # Update profile image
        return await self._update_profile_image(media_id)
    
    async def update_profile_banner(self, image_path: str) -> dict:
        """Update profile banner."""
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image file not found: {image_path}")

        total_bytes = os.path.getsize(image_path)
        media_type = "image/jpeg"  # You might want to detect this from the file

        # Initialize upload
        init_data = await self._initialize_upload(total_bytes, media_type, "banner_image")
        if not init_data:
            raise Exception("Failed to initialize media upload")
        
        media_id = init_data.get('media_id')

        # Upload chunks
        chunk_size = 4 * 1024 * 1024  # 4MB chunks
        with open(image_path, 'rb') as f:
            segment_index = 0
            while True:
                chunk = f.read(chunk_size)
                if not chunk:
                    break
                status = await self._upload_chunk(media_id, chunk, segment_index)
                if status != 204:
                    raise Exception(f"Failed to upload chunk {segment_index}")
                segment_index += 1

        # Finalize upload
        finalize_data = await self._finalize_upload(media_id, image_path)
        if not finalize_data:
            raise Exception("Failed to finalize media upload")

        # Update banner
        return await self._update_profile_banner(media_id)
    
    async def _initialize_upload(self, total_bytes: int, media_type: str, media_category: str) -> Optional[Dict[str, Any]]:
        """Initialize media upload."""
        url = f"{UPLOAD_URL}?command=INIT&total_bytes={total_bytes}&media_type={media_type}&media_category={media_category}"
        return await self.client.post(url)
    
    async def _upload_chunk(self, media_id: str, chunk: bytes, segment_index: int) -> int:
        """Upload a chunk of media."""
        url = f"{UPLOAD_URL}?command=APPEND&media_id={media_id}&segment_index={segment_index}"
        
        form = FormData()
        form.add_field('media', chunk, filename=f'chunk{segment_index}')
        
        # Save original headers
        original_headers = self.client.headers.copy()
        try:
            self.client.headers['content-type'] = 'multipart/form-data'
            response = await self.client.post(url, data=form)
            return response.get('status', 500)
        finally:
            self.client.headers = original_headers
    
    async def _finalize_upload(self, media_id: str, image_path: str) -> Optional[Dict[str, Any]]:
        """Finalize media upload."""
        import hashlib
        with open(image_path, 'rb') as f:
            image_data = f.read()
        md5_hash = hashlib.md5(image_data).hexdigest()
        
        url = f"{UPLOAD_URL}?command=FINALIZE&media_id={media_id}&original_md5={md5_hash}"
        return await self.client.post(url)
    
    async def _update_profile_image(self, media_id: str) -> Optional[Dict[str, Any]]:
        """Update profile image with uploaded media."""
        payload = {
            'include_profile_interstitial_type': '1',
            'include_blocking': '1',
            'include_blocked_by': '1',
            'include_followed_by': '1',
            'include_want_retweets': '1',
            'include_mute_edge': '1',
            'include_can_dm': '1',
            'include_can_media_tag': '1',
            'include_ext_is_blue_verified': '1',
            'include_ext_verified_type': '1',
            'include_ext_profile_image_shape': '1',
            'skip_status': '1',
            'return_user': 'true',
            'media_id': media_id
        }
        return await self.client.post(Endpoints.UPDATE_PROFILE_IMAGE, data=payload)
    
    async def _update_profile_banner(self, media_id: str) -> Optional[Dict[str, Any]]:
        """Update profile banner with uploaded media."""
        payload = {
            'include_profile_interstitial_type': '1',
            'include_blocking': '1',
            'include_blocked_by': '1',
            'include_followed_by': '1',
            'include_want_retweets': '1',
            'include_mute_edge': '1',
            'include_can_dm': '1',
            'include_can_media_tag': '1',
            'include_ext_is_blue_verified': '1',
            'include_ext_verified_type': '1',
            'include_ext_profile_image_shape': '1',
            'skip_status': '1',
            'return_user': 'true',
            'media_id': media_id
        }
        return await self.client.post(Endpoints.UPDATE_PROFILE_BANNER, data=payload)
    
    async def change_username(self, new_username: str) -> Optional[Dict[str, Any]]:
        """
        Change username.
        
        Args:
            new_username (str): New username
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        payload = {
            'screen_name': new_username
        }
        return await self.client.post(Endpoints.UPDATE_PROFILE_SETTINGS, data=payload)
    
    async def change_password(self, current_password: str, new_password: str) -> Optional[Dict[str, Any]]:
        """
        Change password.
        
        Args:
            current_password (str): Current password
            new_password (str): New password
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        payload = {
            'current_password': current_password,
            'password': new_password,
            'password_confirmation': new_password
        }
        return await self.client.post(Endpoints.CHANGE_PASSWORD, data=payload)
    
    async def delete_phone(self) -> Optional[Dict[str, Any]]:
        """
        Delete phone number from account.
        
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        return await self.client.post(Endpoints.DELETE_PHONE) 
```

### twitter_api/api/relationship.py

```python
from typing import Dict, Any, Optional

from ..core.client import TwitterAPIClient
from ..utils.constants import Endpoints
from ..utils.helpers import create_form_data

class RelationshipAPI:
    """
    API for relationship operations (follow, unfollow, block).
    """
    
    def __init__(self, client: TwitterAPIClient):
        """
        Initialize the Relationship API.
        
        Args:
            client (TwitterAPIClient): Twitter API client
        """
        self.client = client
    
    async def follow_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        """
        Follow a user.
        
        Args:
            user_id (str): ID of the user to follow
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        import aiohttp
        import json
        
        try:
            # Create form data with all required parameters from the working request
            data = {
                "user_id": user_id,
                "include_profile_interstitial_type": "1",
                "include_blocking": "1",
                "include_blocked_by": "1",
                "include_followed_by": "1",
                "include_want_retweets": "1",
                "include_mute_edge": "1",
                "include_can_dm": "1", 
                "include_can_media_tag": "1",
                "include_ext_is_blue_verified": "1",
                "include_ext_verified_type": "1",
                "include_ext_profile_image_shape": "1",
                "skip_status": "1"
            }
            
            # Use the exact endpoint from the working request
            endpoint = f"{Endpoints.API_V1_1}/friendships/create.json"
            print(f"\033[1;36m[DEBUG] Attempting to follow user_id: {user_id}\033[0m")
            print(f"\033[1;36m[DEBUG] Using endpoint: {endpoint}\033[0m")
            
            # Instead of using the client, create a direct request with the correct content type
            # Create a dedicated session to ensure headers are properly applied
            async with aiohttp.ClientSession() as session:
                # Get headers from the client but ensure content-type is set correctly
                headers = self.client.headers.copy()
                headers['Content-Type'] = 'application/x-www-form-urlencoded'
                
                # Use the client's proxy if available
                proxy = getattr(self.client, 'proxy', None)
                
                # Make the direct request with form data
                async with session.post(
                    endpoint, 
                    data=data,
                    headers=headers,
                    proxy=proxy
                ) as response:
                    status = response.status
                    
                    # Process the response
                    if status == 200:
                        try:
                            result = await response.json()
                            print(f"\033[1;32m[SUCCESS] Successfully followed user_id: {user_id}\033[0m")
                            return result
                        except json.JSONDecodeError:
                            text = await response.text()
                            print(f"\033[1;33m[WARNING] Could not parse JSON response: {text[:100]}...\033[0m")
                            return {"text": text}
                    else:
                        try:
                            error_text = await response.text()
                            try:
                                error_json = json.loads(error_text)
                                if 'errors' in error_json:
                                    error_msg = error_json['errors'][0].get('message', 'Unknown error')
                                    error_code = error_json['errors'][0].get('code', 'Unknown code')
                                    print(f"\033[1;33m[WARNING] Error from follow endpoint: Code {error_code}, Message: {error_msg}\033[0m")
                                return error_json
                            except json.JSONDecodeError:
                                print(f"\033[1;33m[WARNING] Non-JSON error response: {error_text[:100]}...\033[0m")
                                return {"error": error_text}
                        except Exception as resp_err:
                            print(f"\033[1;31m[ERROR] Error processing response: {str(resp_err)}\033[0m")
                            return {"error": str(resp_err)}
        except Exception as e:
            print(f"\033[1;31m[ERROR] Error in follow_user: {str(e)}\033[0m")
            import traceback
            print(f"\033[1;31m[TRACEBACK]\n{traceback.format_exc()}\033[0m")
            return None
    
    async def unfollow_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        """
        Unfollow a user.
        
        Args:
            user_id (str): ID of the user to unfollow
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        import aiohttp
        import json
        
        try:
            # Create form data with all required parameters from the working request
            data = {
                "user_id": user_id,
                "include_profile_interstitial_type": "1",
                "include_blocking": "1",
                "include_blocked_by": "1",
                "include_followed_by": "1",
                "include_want_retweets": "1",
                "include_mute_edge": "1",
                "include_can_dm": "1", 
                "include_can_media_tag": "1",
                "include_ext_is_blue_verified": "1",
                "include_ext_verified_type": "1",
                "include_ext_profile_image_shape": "1",
                "skip_status": "1"
            }
            
            # Use the exact endpoint from the working request
            endpoint = f"{Endpoints.API_V1_1}/friendships/destroy.json"
            print(f"\033[1;36m[DEBUG] Attempting to unfollow user_id: {user_id}\033[0m")
            print(f"\033[1;36m[DEBUG] Using endpoint: {endpoint}\033[0m")
            
            # Instead of using the client, create a direct request with the correct content type
            # Create a dedicated session to ensure headers are properly applied
            async with aiohttp.ClientSession() as session:
                # Get headers from the client but ensure content-type is set correctly
                headers = self.client.headers.copy()
                headers['Content-Type'] = 'application/x-www-form-urlencoded'
                
                # Use the client's proxy if available
                proxy = getattr(self.client, 'proxy', None)
                
                # Make the direct request with form data
                async with session.post(
                    endpoint, 
                    data=data,
                    headers=headers,
                    proxy=proxy
                ) as response:
                    status = response.status
                    
                    # Process the response
                    if status == 200:
                        try:
                            result = await response.json()
                            print(f"\033[1;32m[SUCCESS] Successfully unfollowed user_id: {user_id}\033[0m")
                            return result
                        except json.JSONDecodeError:
                            text = await response.text()
                            print(f"\033[1;33m[WARNING] Could not parse JSON response: {text[:100]}...\033[0m")
                            return {"text": text}
                    else:
                        try:
                            error_text = await response.text()
                            try:
                                error_json = json.loads(error_text)
                                if 'errors' in error_json:
                                    error_msg = error_json['errors'][0].get('message', 'Unknown error')
                                    error_code = error_json['errors'][0].get('code', 'Unknown code')
                                    print(f"\033[1;33m[WARNING] Error from unfollow endpoint: Code {error_code}, Message: {error_msg}\033[0m")
                                return error_json
                            except json.JSONDecodeError:
                                print(f"\033[1;33m[WARNING] Non-JSON error response: {error_text[:100]}...\033[0m")
                                return {"error": error_text}
                        except Exception as resp_err:
                            print(f"\033[1;31m[ERROR] Error processing response: {str(resp_err)}\033[0m")
                            return {"error": str(resp_err)}
        except Exception as e:
            print(f"\033[1;31m[ERROR] Error in unfollow_user: {str(e)}\033[0m")
            import traceback
            print(f"\033[1;31m[TRACEBACK]\n{traceback.format_exc()}\033[0m")
            return None
    
    async def block_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        """
        Block a user.
        
        Args:
            user_id (str): ID of the user to block
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        # Save original headers
        original_headers = self.client.headers.copy()
        
        try:
            # Set content type for form data
            self.client.headers.update({
                'content-type': 'application/x-www-form-urlencoded'
            })
            
            # Create form data
            data = {"user_id": user_id}
            
            # Make the request
            return await self.client.post(Endpoints.BLOCK, data=data)
        finally:
            # Restore original headers
            self.client.headers = original_headers
    
    async def unblock_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        """
        Unblock a user.
        
        Args:
            user_id (str): ID of the user to unblock
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        # Save original headers
        original_headers = self.client.headers.copy()
        
        try:
            # Set content type for form data
            self.client.headers.update({
                'content-type': 'application/x-www-form-urlencoded'
            })
            
            # Create form data
            data = {"user_id": user_id}
            
            # Make the request
            return await self.client.post(Endpoints.UNBLOCK, data=data)
        finally:
            # Restore original headers
            self.client.headers = original_headers
    
    async def follow_by_screen_name(self, screen_name: str, user_api) -> Optional[Dict[str, Any]]:
        """
        Follow a user by screen name.
        
        Args:
            screen_name (str): Screen name of the user to follow
            user_api: User API instance for fetching user ID
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            print(f"\033[1;34m[INFO] Attempting to follow user @{screen_name}\033[0m")
            
            # First, get the user ID from the screen name
            user_data = await user_api.get_user_by_screen_name(screen_name)
            print(f"\033[1;36m[DEBUG] User data type: {type(user_data)}\033[0m")
            if not user_data:
                print(f"\033[1;31m[ERROR] Failed to get user data for @{screen_name}\033[0m")
                return None
                
            # Extract the user ID from the response
            user_id = None
            
            # Try different response formats
            try:
                # First try the GraphQL format
                if "data" in user_data and "user" in user_data["data"]:
                    user_id = user_data.get("data", {}).get("user", {}).get("result", {}).get("rest_id")
                
                # Try other common GraphQL format
                elif "data" in user_data and "user_result_by_screen_name" in user_data["data"]:
                    user_id = user_data.get("data", {}).get("user_result_by_screen_name", {}).get("result", {}).get("rest_id")
                
                # If that fails, try the REST API format
                if not user_id and "id_str" in user_data:
                    user_id = user_data.get("id_str")
                
                # If that fails, try the numeric ID
                if not user_id and "id" in user_data:
                    user_id = str(user_data.get("id"))
                    
                # Try to find user ID anywhere in the response
                if not user_id:
                    def find_id(obj, key_names=["id_str", "rest_id", "id"]):
                        """Recursively search for user ID in the response"""
                        if isinstance(obj, dict):
                            for key, value in obj.items():
                                if key in key_names and isinstance(value, (str, int)):
                                    return str(value)
                                
                                found_id = find_id(value, key_names)
                                if found_id:
                                    return found_id
                        elif isinstance(obj, list):
                            for item in obj:
                                found_id = find_id(item, key_names)
                                if found_id:
                                    return found_id
                        return None
                    
                    user_id = find_id(user_data)
                    
            except Exception as e:
                print(f"\033[1;31m[ERROR] Failed to extract user ID from response: {str(e)}\033[0m")
                
            if not user_id:
                print(f"\033[1;31m[ERROR] Could not find user ID for @{screen_name}\033[0m")
                if isinstance(user_data, dict):
                    print(f"\033[1;36m[DEBUG] Response keys: {list(user_data.keys())}\033[0m")
                return None
                
            print(f"\033[1;32m[SUCCESS] Found user ID for @{screen_name}: {user_id}\033[0m")
            
            # Now follow the user using the user ID
            return await self.follow_user(user_id)
        except Exception as e:
            print(f"\033[1;31m[ERROR] Error in follow_by_screen_name for @{screen_name}: {str(e)}\033[0m")
            import traceback
            print(f"\033[1;31m[TRACEBACK]\n{traceback.format_exc()}\033[0m")
            return None
    
    async def unfollow_by_screen_name(self, screen_name: str, user_api) -> Optional[Dict[str, Any]]:
        """
        Unfollow a user by screen name.
        
        Args:
            screen_name (str): Screen name of the user to unfollow
            user_api: User API instance for fetching user ID
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            print(f"\033[1;34m[INFO] Attempting to unfollow user @{screen_name}\033[0m")
            
            # First, get the user ID from the screen name
            user_data = await user_api.get_user_by_screen_name(screen_name)
            print(f"\033[1;36m[DEBUG] User data: {user_data}\033[0m")
            if not user_data:
                print(f"\033[1;31m[ERROR] Failed to get user data for @{screen_name}\033[0m")
                return None
                
            # Extract the user ID from the response
            user_id = None
            
            # Try different response formats
            try:
                # First try the GraphQL format
                if "data" in user_data and "user" in user_data["data"]:
                    user_id = user_data.get("data", {}).get("user", {}).get("result", {}).get("rest_id")
                
                # If that fails, try the REST API format
                if not user_id and "id_str" in user_data:
                    user_id = user_data.get("id_str")
                
                # If that fails, try the numeric ID
                if not user_id and "id" in user_data:
                    user_id = str(user_data.get("id"))
                    
            except Exception as e:
                print(f"\033[1;31m[ERROR] Failed to extract user ID from response: {str(e)}\033[0m")
                
            if not user_id:
                print(f"\033[1;31m[ERROR] Could not find user ID for @{screen_name}\033[0m")
                print(f"\033[1;36m[DEBUG] Response structure: {list(user_data.keys())}\033[0m")
                return None
                
            print(f"\033[1;32m[SUCCESS] Found user ID for @{screen_name}: {user_id}\033[0m")
            
            # Now unfollow the user using the user ID
            return await self.unfollow_user(user_id)
        except Exception as e:
            print(f"\033[1;31m[ERROR] Error in unfollow_by_screen_name for @{screen_name}: {str(e)}\033[0m")
            import traceback
            print(f"\033[1;31m[TRACEBACK]\n{traceback.format_exc()}\033[0m")
            return None
    
    async def block_by_screen_name(self, screen_name: str, user_api) -> Optional[Dict[str, Any]]:
        """
        Block a user by screen name.
        
        Args:
            screen_name (str): Screen name of the user to block
            user_api: User API instance for fetching user ID
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        user_id = await user_api.get_user_id_by_screen_name(screen_name)
        if user_id:
            return await self.block_user(user_id)
        return None
    
    async def unblock_by_screen_name(self, screen_name: str, user_api) -> Optional[Dict[str, Any]]:
        """
        Unblock a user by screen name.
        
        Args:
            screen_name (str): Screen name of the user to unblock
            user_api: User API instance for fetching user ID
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        user_id = await user_api.get_user_id_by_screen_name(screen_name)
        if user_id:
            return await self.unblock_user(user_id)
        return None
```

### twitter_api/api/subscription.py

```python
from typing import Dict, Any, Optional

from ..core.client import TwitterAPIClient
from ..utils.constants import Endpoints
from ..utils.helpers import create_form_data

class SubscriptionAPI:
    """
    API for subscription-related operations.
    """
    
    def __init__(self, client: TwitterAPIClient):
        """
        Initialize the Subscription API.
        
        Args:
            client (TwitterAPIClient): Twitter API client
        """
        self.client = client
    
    async def verify_subscription(self) -> Optional[Dict[str, Any]]:
        """
        Verify subscription status.
        
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        params = {
            'variables': '{}'
        }
        return await self.client.get(Endpoints.VERIFY_SUBSCRIPTION, params=params)
    
    async def create_subscription(self, 
                                    payment_method_id: str, 
                                    subscription_type: str = "premium") -> Optional[Dict[str, Any]]:
        """
        Create a new subscription.
        
        Args:
            payment_method_id (str): Payment method ID
            subscription_type (str, optional): Subscription type. Defaults to "premium".
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        data = {
            "payment_method_id": payment_method_id,
            "subscription_type": subscription_type
        }
        
        form_data = create_form_data(data)
        return await self.client.post(Endpoints.CREATE_SUBSCRIPTION, data=form_data)


async def _demo_verify_subscription(auth_token: str, ct0: str) -> None:
    """Load primary creds and call verify_subscription."""
    client = TwitterAPIClient(auth_token, ct0=ct0)
    sub_api = SubscriptionAPI(client)
    data = await sub_api.verify_subscription()
    if data is None:
        print("No data (auth failed or API error)")
        return
    import json
    print(json.dumps(data, indent=2, default=str))


if __name__ == "__main__":
    import asyncio
    import os
    cwd = os.path.abspath(os.getcwd())
    for path in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
            break
    auth = os.environ.get("GANCLAW_X_PRIMARY_AUTH_TOKEN") or os.environ.get("PICLAW_TWITTER_AUTH_TOKEN") or ""
    ct0 = os.environ.get("GANCLAW_X_PRIMARY_CT0") or os.environ.get("PICLAW_TWITTER_CT0") or ""
    if not auth or not ct0:
        print("Set GANCLAW_X_PRIMARY_AUTH_TOKEN and GANCLAW_X_PRIMARY_CT0 (e.g. in .env)")
        raise SystemExit(1)
    asyncio.run(_demo_verify_subscription(auth, ct0))
```

### twitter_api/api/timeline_service.py

```python
from typing import Dict, Any, List, Optional, TypedDict
from datetime import datetime
import asyncio
import os

from ..api.tweet import TweetAPI

class TweetUser(TypedDict):
    id: str
    username: str
    display_name: str
    is_verified: bool
    profile_image_url: str
    followers_count: int
    following_count: int

class TweetMedia(TypedDict):
    type: str
    url: str
    width: Optional[int]
    height: Optional[int]

class TweetMetrics(TypedDict):
    likes: int
    retweets: int
    replies: int
    quotes: int
    views: Optional[int]
    bookmarks: int

class TweetData(TypedDict):
    id: str
    text: str
    created_at: str
    created_at_timestamp: float
    is_promoted: bool
    user: TweetUser
    metrics: TweetMetrics
    media: List[TweetMedia]
    urls: List[str]
    hashtags: List[str]
    mentioned_users: List[str]

class TimelineService:
    """
    Service for processing Twitter timeline responses and extracting structured data.
    """
    
    def __init__(self, tweet_api: TweetAPI):
        """
        Initialize the Timeline Service.
        
        Args:
            tweet_api (TweetAPI): Twitter API instance for tweets
        """
        self.tweet_api = tweet_api
    
    async def get_home_timeline_data(
        self, 
        count: int = 20, 
        include_promoted_content: bool = True,
        seen_tweet_ids: Optional[List[str]] = None
    ) -> List[TweetData]:
        """
        Fetch home timeline and process it into structured data.
        
        Args:
            count (int, optional): Number of tweets to fetch. Defaults to 20.
            include_promoted_content (bool, optional): Whether to include promoted content. Defaults to True.
            seen_tweet_ids (Optional[List[str]], optional): List of tweet IDs that have been seen. Defaults to None.
            
        Returns:
            List[TweetData]: List of processed tweet data
        """
        # Fetch raw timeline data
        response = await self.tweet_api.get_home_timeline(
            count=count,
            include_promoted_content=include_promoted_content,
            seen_tweet_ids=seen_tweet_ids
        )
        
        # Process the response
        if not response or 'data' not in response or 'home' not in response['data']:
            return []
        
        return self._extract_tweets_from_timeline(response)
    
    def _extract_tweets_from_timeline(self, response: Dict[str, Any]) -> List[TweetData]:
        """
        Extract tweet data from timeline response.
        
        Args:
            response (Dict[str, Any]): Raw API response
            
        Returns:
            List[TweetData]: Structured tweet data
        """
        tweets = []
        
        try:
            timeline = response['data']['home']['home_timeline_urt']
            
            if 'instructions' not in timeline:
                return []
            
            # Find the TimelineAddEntries instruction which contains the tweets
            for instruction in timeline['instructions']:
                if instruction['type'] != 'TimelineAddEntries' or 'entries' not in instruction:
                    continue
                
                # Process each entry in the timeline
                for entry in instruction['entries']:
                    # Skip non-tweet entries (e.g., "who to follow", ads without tweet structure, etc.)
                    if ('content' not in entry or 
                        'itemContent' not in entry['content'] or 
                        entry['content']['itemContent'].get('itemType') != 'TimelineTweet'):
                        continue
                    
                    # Extract tweet data
                    tweet_content = entry['content']['itemContent']
                    if 'tweet_results' not in tweet_content or 'result' not in tweet_content['tweet_results']:
                        continue
                    
                    # Check if this is a promoted tweet
                    is_promoted = 'promoted-tweet' in entry.get('entryId', '')
                    
                    # Extract the tweet
                    tweet_result = tweet_content['tweet_results']['result']
                    
                    # Skip entries without proper tweet structure
                    if 'legacy' not in tweet_result or 'core' not in tweet_result:
                        continue
                    
                    # Process this tweet
                    tweet_data = self._process_tweet(tweet_result, is_promoted)
                    if tweet_data:
                        tweets.append(tweet_data)
            
        except Exception as e:
            print(f"Error processing timeline: {e}")
        
        return tweets
    
    def _process_tweet(self, tweet_result: Dict[str, Any], is_promoted: bool) -> Optional[TweetData]:
        """
        Process a single tweet from the timeline.
        
        Args:
            tweet_result (Dict[str, Any]): Raw tweet data
            is_promoted (bool): Whether this tweet is promoted
            
        Returns:
            Optional[TweetData]: Structured tweet data or None if processing fails
        """
        try:
            legacy = tweet_result['legacy']
            
            # Extract user data
            user_data = tweet_result['core']['user_results']['result']
            user_legacy = user_data['legacy']
            
            user = TweetUser(
                id=user_data.get('rest_id', ''),
                username=user_legacy.get('screen_name', ''),
                display_name=user_legacy.get('name', ''),
                is_verified=user_data.get('is_blue_verified', False),
                profile_image_url=user_legacy.get('profile_image_url_https', ''),
                followers_count=user_legacy.get('followers_count', 0),
                following_count=user_legacy.get('friends_count', 0)
            )
            
            # Extract metrics
            metrics = TweetMetrics(
                likes=legacy.get('favorite_count', 0),
                retweets=legacy.get('retweet_count', 0),
                replies=legacy.get('reply_count', 0),
                quotes=legacy.get('quote_count', 0),
                views=int(tweet_result.get('views', {}).get('count', 0)) if tweet_result.get('views') else None,
                bookmarks=legacy.get('bookmark_count', 0)
            )
            
            # Extract media
            media_list = []
            if 'extended_entities' in legacy and 'media' in legacy['extended_entities']:
                for media_item in legacy['extended_entities']['media']:
                    media_type = media_item.get('type', 'photo')
                    media_url = media_item.get('media_url_https', '')
                    
                    # Get dimensions if available
                    width = None
                    height = None
                    if 'original_info' in media_item:
                        width = media_item['original_info'].get('width')
                        height = media_item['original_info'].get('height')
                    
                    # For videos, use the highest quality URL
                    if media_type == 'video' and 'video_info' in media_item and 'variants' in media_item['video_info']:
                        variants = media_item['video_info']['variants']
                        # Find the highest bitrate mp4
                        mp4_variants = [v for v in variants if v.get('content_type') == 'video/mp4' and 'bitrate' in v]
                        if mp4_variants:
                            highest_bitrate = max(mp4_variants, key=lambda x: x.get('bitrate', 0))
                            media_url = highest_bitrate.get('url', media_url)
                    
                    media_list.append(TweetMedia(
                        type=media_type,
                        url=media_url,
                        width=width,
                        height=height
                    ))
            
            # Extract URLs, hashtags, and mentions
            urls = []
            hashtags = []
            mentioned_users = []
            
            if 'entities' in legacy:
                entities = legacy['entities']
                
                # Extract URLs
                if 'urls' in entities:
                    for url_entity in entities['urls']:
                        if 'expanded_url' in url_entity:
                            urls.append(url_entity['expanded_url'])
                
                # Extract hashtags
                if 'hashtags' in entities:
                    for hashtag in entities['hashtags']:
                        if 'text' in hashtag:
                            hashtags.append(f"#{hashtag['text']}")
                
                # Extract mentions
                if 'user_mentions' in entities:
                    for mention in entities['user_mentions']:
                        if 'screen_name' in mention:
                            mentioned_users.append(f"@{mention['screen_name']}")
            
            # Convert created_at to timestamp
            created_at = legacy.get('created_at', '')
            created_at_timestamp = 0
            try:
                # Parse Twitter's created_at format: "Mon Mar 17 16:00:01 +0000 2025"
                dt = datetime.strptime(created_at, "%a %b %d %H:%M:%S %z %Y")
                created_at_timestamp = dt.timestamp()
            except Exception:
                pass
            
            # Create the tweet data structure
            tweet_data = TweetData(
                id=legacy.get('id_str', ''),
                text=legacy.get('full_text', ''),
                created_at=created_at,
                created_at_timestamp=created_at_timestamp,
                is_promoted=is_promoted,
                user=user,
                metrics=metrics,
                media=media_list,
                urls=urls,
                hashtags=hashtags,
                mentioned_users=mentioned_users
            )
            
            return tweet_data
            
        except Exception as e:
            print(f"Error processing tweet: {e}")
            return None

async def demo_timeline_service(auth_token: str, ct0_token: str) -> None:
    """
    Demo function to show how to use the TimelineService.
    
    Args:
        auth_token (str): Authentication token
        ct0_token (str): CSRF token
    """
    from ..core.client import TwitterAPIClient
    
    # Initialize client and API (client builds cookie/x-csrf-token from auth_token + ct0)
    client = TwitterAPIClient(auth_token, ct0=ct0_token)
    tweet_api = TweetAPI(client)
    timeline_service = TimelineService(tweet_api)
    
    # Get processed timeline data
    tweets = await timeline_service.get_home_timeline_data(count=10)
    
    # Print results
    print(f"Found {len(tweets)} tweets")
    
    for i, tweet in enumerate(tweets, 1):
        print(f"\n--- TWEET {i} ---")
        print(f"ID: {tweet['id']}")
        print(f"Author: {tweet['user']['display_name']} (@{tweet['user']['username']})")
        print(f"Verified: {'Yes' if tweet['user']['is_verified'] else 'No'}")
        print(f"Text: {tweet['text'][:100]}{'...' if len(tweet['text']) > 100 else ''}")
        print(f"Created: {tweet['created_at']}")
        print(f"Metrics: {tweet['metrics']['likes']} likes, {tweet['metrics']['retweets']} retweets, " +
              f"{tweet['metrics']['replies']} replies, {tweet['metrics']['quotes']} quotes")
        if tweet['metrics']['views'] is not None:
            print(f"Views: {tweet['metrics']['views']}")
        
        if tweet['media']:
            print(f"Media: {len(tweet['media'])} items")
            for media in tweet['media']:
                print(f"  - {media['type']}: {media['url']}")
        
        if tweet['hashtags']:
            print(f"Hashtags: {', '.join(tweet['hashtags'])}")
        
        if tweet['is_promoted']:
            print("PROMOTED TWEET")
        
        print("-" * 40)

def _load_dotenv(env_path: Optional[os.PathLike] = None) -> None:
    """Load .env from path or search from cwd for .env (e.g. social_ops/.env)."""
    if env_path and os.path.isfile(env_path):
        path = env_path
    else:
        cwd = os.path.abspath(os.getcwd())
        for candidate in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
            if os.path.isfile(candidate):
                path = candidate
                break
        else:
            return
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


if __name__ == "__main__":
    _load_dotenv()
    auth_token = os.environ.get("GANCLAW_X_PRIMARY_AUTH_TOKEN") or os.environ.get("PICLAW_TWITTER_AUTH_TOKEN") or "YOUR_AUTH_TOKEN"
    ct0_token = os.environ.get("GANCLAW_X_PRIMARY_CT0") or os.environ.get("PICLAW_TWITTER_CT0") or "YOUR_CT0_TOKEN"
    if auth_token == "YOUR_AUTH_TOKEN" or ct0_token == "YOUR_CT0_TOKEN":
        print("Set GANCLAW_X_PRIMARY_AUTH_TOKEN and GANCLAW_X_PRIMARY_CT0 (e.g. in .env) or pass tokens.")
        raise SystemExit(1)
    asyncio.run(demo_timeline_service(auth_token, ct0_token)) 
```

### twitter_api/api/tweet.py

```python
from typing import Dict, Any, List, Optional

from ..core.client import TwitterAPIClient
from ..utils.constants import Endpoints, GraphQLQueries, CREATE_TWEET_FEATURES, TWEET_FEATURES, TWEET_URL_WITH_USERNAME, TWEET_URL_WITHOUT_USERNAME
from ..utils.helpers import create_graphql_payload

class TweetAPI:
    """
    API for tweet-related operations.
    """
    
    def __init__(self, client: TwitterAPIClient):
        """
        Initialize the Tweet API.
        
        Args:
            client (TwitterAPIClient): Twitter API client
        """
        self.client = client
    
    async def create_tweet(self, tweet_text: str) -> Optional[Dict[str, Any]]:
        """
        Create a tweet.
        
        Args:
            tweet_text (str): Text of the tweet
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            variables = {
                "tweet_text": tweet_text,
                "dark_request": False,
                "media": {
                    "media_entities": [],
                    "possibly_sensitive": False
                },
                "semantic_annotation_ids": [],
                "disallowed_reply_options": None,
            }
            payload = {
                "variables": variables,
                "features": CREATE_TWEET_FEATURES,
                "queryId": GraphQLQueries.CREATE_TWEET
            }
            return await self.client.post(Endpoints.CREATE_TWEET, json_data=payload)
        except Exception as e:
            import logging
            logging.error(f"Error in create_tweet: {str(e)}")
            raise
    
    async def delete_tweet(self, tweet_id: str) -> Optional[Dict[str, Any]]:
        """
        Delete a tweet.
        
        Args:
            tweet_id (str): ID of the tweet to delete
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            variables = {
                "tweet_id": tweet_id,
                "dark_request": False
            }
            
            payload = {
                "variables": variables,
                "queryId": GraphQLQueries.DELETE_TWEET
            }
            
            return await self.client.post(Endpoints.DELETE_TWEET, json_data=payload)
        except Exception as e:
            import logging
            logging.error(f"Error in delete_tweet: {str(e)}")
            raise
    
    async def like_tweet(self, tweet_id: str) -> Optional[Dict[str, Any]]:
        """
        Like a tweet.
        
        Args:
            tweet_id (str): ID of the tweet to like
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            variables = {
                "tweet_id": tweet_id
            }
            
            payload = {
                "variables": variables,
                "queryId": GraphQLQueries.LIKE_TWEET
            }
            
            return await self.client.post(Endpoints.LIKE_TWEET, json_data=payload)
        except Exception as e:
            import logging
            logging.error(f"Error in like_tweet: {str(e)}")
            raise
    
    async def unlike_tweet(self, tweet_id: str) -> Optional[Dict[str, Any]]:
        """
        Unlike a tweet.
        
        Args:
            tweet_id (str): ID of the tweet to unlike
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            variables = {
                "tweet_id": tweet_id
            }
            
            payload = {
                "variables": variables,
                "queryId": GraphQLQueries.UNLIKE_TWEET
            }
            
            return await self.client.post(Endpoints.UNLIKE_TWEET, json_data=payload)
        except Exception as e:
            import logging
            logging.error(f"Error in unlike_tweet: {str(e)}")
            raise
    
    async def retweet(self, tweet_id: str) -> Optional[Dict[str, Any]]:
        """
        Retweet a tweet.
        
        Args:
            tweet_id (str): ID of the tweet to retweet
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            variables = {
                "tweet_id": tweet_id,
                "dark_request": False
            }
            
            payload = {
                "variables": variables,
                "queryId": GraphQLQueries.RETWEET
            }
            
            return await self.client.post(Endpoints.RETWEET, json_data=payload)
        except Exception as e:
            import logging
            logging.error(f"Error in retweet: {str(e)}")
            raise
    
    async def unretweet(self, tweet_id: str) -> Optional[Dict[str, Any]]:
        """
        Unretweet a tweet.
        
        Args:
            tweet_id (str): ID of the tweet to unretweet
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            variables = {
                "tweet_id": tweet_id,
                "dark_request": False
            }
            
            payload = {
                "variables": variables,
                "queryId": GraphQLQueries.UNRETWEET
            }
            
            return await self.client.post(Endpoints.UNRETWEET, json_data=payload)
        except Exception as e:
            import logging
            logging.error(f"Error in unretweet: {str(e)}")
            raise
    
    async def reply(self, tweet_id: str, reply_text: str) -> Optional[Dict[str, Any]]:
        """
        Reply to a tweet.
        
        Args:
            tweet_id (str): ID of the tweet to reply to
            reply_text (str): Text of the reply
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            variables = {
                "tweet_text": reply_text,
                "reply": {
                    "in_reply_to_tweet_id": tweet_id,
                    "exclude_reply_user_ids": []
                },
                "dark_request": False,
                "media": {
                    "media_entities": [],
                    "possibly_sensitive": False
                },
                "semantic_annotation_ids": []
            }
            
            payload = {
                "variables": variables,
                "features": TWEET_FEATURES,
                "queryId": GraphQLQueries.REPLY
            }
            
            return await self.client.post(Endpoints.REPLY_TWEET, json_data=payload)
        except Exception as e:
            import logging
            logging.error(f"Error in reply: {str(e)}")
            raise
    
    async def quote_tweet(self, tweet_id: str, quote_text: str, username: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        Quote a tweet.
        
        Args:
            tweet_id (str): ID of the tweet to quote
            quote_text (str): Text of the quote
            username (str, optional): Username of the tweet author. If not provided, will use i/status format
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            # Construct attachment URL based on whether username is provided
            attachment_url = TWEET_URL_WITH_USERNAME.format(username=username, tweet_id=tweet_id) if username else TWEET_URL_WITHOUT_USERNAME.format(tweet_id=tweet_id)
            
            variables = {
                "tweet_text": quote_text,
                "attachment_url": attachment_url,
                "dark_request": False,
                "media": {
                    "media_entities": [],
                    "possibly_sensitive": False
                },
                "semantic_annotation_ids": []
            }
            
            payload = {
                "variables": variables,
                "features": TWEET_FEATURES,
                "queryId": GraphQLQueries.QUOTE
            }
            
            return await self.client.post(Endpoints.QUOTE_TWEET, json_data=payload)
        except Exception as e:
            import logging
            logging.error(f"Error in quote: {str(e)}")
            raise
    
    async def mass_tweet(self, messages: List[str]) -> List[Optional[Dict[str, Any]]]:
        """
        Create multiple tweets.
        
        Args:
            messages (List[str]): List of tweet texts
            
        Returns:
            List[Optional[Dict[str, Any]]]: List of responses from the API
        """
        results = []
        for message in messages:
            result = await self.create_tweet(message)
            results.append(result)
        return results
    
    async def get_home_timeline(self, count: int = 20, include_promoted_content: bool = True, seen_tweet_ids: Optional[List[str]] = None) -> Optional[Dict[str, Any]]:
        """
        Get the home timeline for the authenticated user.
        
        Args:
            count (int, optional): Number of tweets to fetch. Defaults to 20.
            include_promoted_content (bool, optional): Whether to include promoted content. Defaults to True.
            seen_tweet_ids (Optional[List[str]], optional): List of tweet IDs that have been seen. Defaults to None.
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API containing the home timeline
        """
        try:
            variables = {
                "count": count,
                "includePromotedContent": include_promoted_content,
                "latestControlAvailable": True,
                "requestContext": "launch",
                "withCommunity": True
            }
            
            # Add seen tweet IDs if provided
            if seen_tweet_ids:
                variables["seenTweetIds"] = seen_tweet_ids
            
            features = {
                "rweb_video_screen_enabled": False,
                "profile_label_improvements_pcf_label_in_post_enabled": True,
                "rweb_tipjar_consumption_enabled": True,
                "responsive_web_graphql_exclude_directive_enabled": True,
                "verified_phone_label_enabled": False,
                "creator_subscriptions_tweet_preview_api_enabled": True,
                "responsive_web_graphql_timeline_navigation_enabled": True,
                "responsive_web_graphql_skip_user_profile_image_extensions_enabled": False,
                "premium_content_api_read_enabled": False,
                "communities_web_enable_tweet_community_results_fetch": True,
                "c9s_tweet_anatomy_moderator_badge_enabled": True,
                "responsive_web_grok_analyze_button_fetch_trends_enabled": False,
                "responsive_web_grok_analyze_post_followups_enabled": True,
                "responsive_web_jetfuel_frame": False,
                "responsive_web_grok_share_attachment_enabled": True,
                "articles_preview_enabled": True,
                "responsive_web_edit_tweet_api_enabled": True,
                "graphql_is_translatable_rweb_tweet_is_translatable_enabled": True,
                "view_counts_everywhere_api_enabled": True,
                "longform_notetweets_consumption_enabled": True,
                "responsive_web_twitter_article_tweet_consumption_enabled": True,
                "tweet_awards_web_tipping_enabled": False,
                "responsive_web_grok_analysis_button_from_backend": True,
                "creator_subscriptions_quote_tweet_preview_enabled": False,
                "freedom_of_speech_not_reach_fetch_enabled": True,
                "standardized_nudges_misinfo": True,
                "tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled": True,
                "rweb_video_timestamps_enabled": True,
                "longform_notetweets_rich_text_read_enabled": True,
                "longform_notetweets_inline_media_enabled": True,
                "responsive_web_grok_image_annotation_enabled": False,
                "responsive_web_enhance_cards_enabled": False
            }
            
            # Create payload
            payload = {
                "variables": variables,
                "features": features,
                "queryId": GraphQLQueries.HOME_TIMELINE
            }
            
            # Make the request
            return await self.client.post(Endpoints.HOME_TIMELINE, json_data=payload)
            
        except Exception as e:
            print(f"Error getting home timeline: {e}")
            return None

    async def get_tweet_by_id(self, tweet_id: str) -> Optional[Dict[str, Any]]:
        """
        Get full tweet details (text, author, metrics, media) by tweet ID.
        Uses authenticated request so you can fetch any public tweet.
        Tries internal 1.1-style statuses/show first; falls back to GraphQL TweetDetail if needed.

        Args:
            tweet_id (str): Tweet ID (e.g. from https://x.com/user/status/1234567890)

        Returns:
            Optional[Dict[str, Any]]: Tweet data (1.1: text, user.screen_name, etc.; GraphQL: nested)
        """
        try:
            # Try internal 1.1-style endpoint (cookie auth often works)
            out = await self.client.get(Endpoints.STATUSES_SHOW, params={"id": tweet_id})
            if out and isinstance(out, dict) and (out.get("text") is not None or out.get("id_str")):
                return out
            # GraphQL TweetDetail (GET with query params — matches browser)
            variables = {
                "focalTweetId": tweet_id,
                "referrer": "home",
                "with_rux_injections": False,
                "rankingMode": "Relevance",
                "includePromotedContent": True,
                "withCommunity": True,
                "withQuickPromoteEligibilityTweetFields": True,
                "withBirdwatchNotes": True,
                "withVoice": True,
            }
            field_toggles = {
                "withArticleRichContentState": True,
                "withArticlePlainText": False,
                "withGrokAnalyze": False,
                "withDisallowedReplyControls": False,
            }
            payload = {
                "variables": variables,
                "features": TWEET_FEATURES,
                "queryId": GraphQLQueries.TWEET_DETAIL,
                "fieldToggles": field_toggles,
            }
            # TweetDetail is GET with variables/features as query params
            return await self.client.get(Endpoints.TWEET_DETAIL, json_data=payload)
        except Exception as e:
            import logging
            logging.error(f"Error in get_tweet_by_id: {str(e)}")
            return None


def _extract_tweet_text_and_author(data: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Extract tweet text and author from API response (1.1 or GraphQL). Returns list of {text, author, id}."""
    out: List[Dict[str, Any]] = []
    if not data:
        return out
    # 1.1-style: top-level text, user.screen_name
    if data.get("id_str") or data.get("id"):
        uid = str(data.get("id_str") or data.get("id", ""))
        text = data.get("full_text") or data.get("text") or ""
        user = data.get("user") or {}
        author = user.get("screen_name") or user.get("screen_name") or "?"
        out.append({"id": uid, "text": text, "author": author})
        return out

    def walk(obj: Any) -> None:
        if isinstance(obj, dict):
            if "legacy" in obj and isinstance(obj.get("legacy"), dict):
                leg = obj["legacy"]
                if "full_text" in leg or "text" in leg:
                    # Prefer full text from note_tweet for long/thread tweets
                    text = leg.get("full_text") or leg.get("text") or ""
                    note = obj.get("note_tweet") or {}
                    note_result = (note.get("note_tweet_results") or {}).get("result") if isinstance(note, dict) else {}
                    if isinstance(note_result, dict) and note_result.get("text"):
                        text = note_result.get("text", "")
                    user = (obj.get("core", {}) or {}).get("user_results", {}) or {}
                    user_result = user.get("result", {}) if isinstance(user, dict) else {}
                    user_core = (user_result.get("core", {}) or {}) if isinstance(user_result, dict) else {}
                    user_leg = (user_result.get("legacy", {}) or {}) if isinstance(user_result, dict) else {}
                    screen_name = user_core.get("screen_name") or user_leg.get("screen_name") or user_result.get("rest_id") or "?"
                    out.append({
                        "id": leg.get("id_str") or "",
                        "text": text,
                        "author": screen_name,
                    })
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for v in obj:
                walk(v)

    walk(data)
    return out


async def _demo_get_tweet(tweet_id: str, auth: str, ct0: str) -> None:
    from ..core.client import TwitterAPIClient
    client = TwitterAPIClient(auth, ct0=ct0)
    api = TweetAPI(client)
    raw = await api.get_tweet_by_id(tweet_id)
    if not raw:
        print("No response (auth or tweet not found / unavailable)")
        return
    tweets = _extract_tweet_text_and_author(raw)
    if tweets:
        for t in tweets:
            print("---")
            print("Author: @" + str(t.get("author", "?")))
            print("ID:", t.get("id", "?"))
            print("Text:", t.get("text", ""))
    else:
        import json
        print("Could not parse tweet from response. Raw keys:", list(raw.keys()))
        print(json.dumps(raw, indent=2, default=str)[:2000])


if __name__ == "__main__":
    import asyncio
    import os
    import sys
    cwd = os.path.abspath(os.getcwd())
    for path in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
            break
    auth = os.environ.get("GANCLAW_X_PRIMARY_AUTH_TOKEN") or os.environ.get("PICLAW_TWITTER_AUTH_TOKEN") or ""
    ct0 = os.environ.get("GANCLAW_X_PRIMARY_CT0") or os.environ.get("PICLAW_TWITTER_CT0") or ""
    if not auth or not ct0:
        print("Set GANCLAW_X_PRIMARY_AUTH_TOKEN and GANCLAW_X_PRIMARY_CT0 (e.g. in .env)")
        raise SystemExit(1)
    ids = [a.strip() for a in sys.argv[1:] if a.strip()]
    if not ids:
        print("Usage: py -m twitter_api.api.tweet <tweet_id> [tweet_id ...]")
        print("Example: py -m twitter_api.api.tweet 2024596902109442426")
        raise SystemExit(1)
    async def run():
        for i, tid in enumerate(ids):
            if i > 0:
                print()
            await _demo_get_tweet(tid, auth, ct0)
    asyncio.run(run())
```

### twitter_api/api/user.py

```python
from typing import Dict, Any, Optional, List

from ..core.client import TwitterAPIClient
from ..utils.constants import (
    Endpoints, 
    GraphQLQueries, 
    COMMON_FEATURES, 
    USER_TWEETS_FEATURES,
    USER_TWEETS_FIELD_TOGGLES
)
from ..utils.helpers import create_graphql_payload, parse_user_id_from_response

class UserAPI:
    """
    API for user-related operations.
    """
    
    def __init__(self, client: TwitterAPIClient):
        """
        Initialize the User API.
        
        Args:
            client (TwitterAPIClient): Twitter API client
        """
        self.client = client
    
    async def get_user_by_screen_name(self, screen_name: str) -> Optional[Dict[str, Any]]:
        """
        Get user information by screen name.
        
        Args:
            screen_name (str): Twitter screen name (username)
            
        Returns:
            Optional[Dict[str, Any]]: User information
        """
        variables = {
            "screen_name": screen_name,
            "withSafetyModeUserFields": True
        }
        
        payload = create_graphql_payload(
            variables=variables,
            features=COMMON_FEATURES,
            query_id=GraphQLQueries.USER_BY_SCREEN_NAME
        )
        
        # Use POST instead of GET for GraphQL endpoints
        return await self.client.post(Endpoints.USER_BY_SCREEN_NAME, json_data=payload)
    
    async def get_user_id_by_screen_name(self, screen_name: str) -> Optional[str]:
        """
        Get user ID by screen name.
        
        Args:
            screen_name (str): Twitter screen name (username)
            
        Returns:
            Optional[str]: User ID
        """
        response = await self.get_user_by_screen_name(screen_name)
        if response:
            return parse_user_id_from_response(response)
        return None
    
    async def get_user_by_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        """
        Get user information by user ID.
        
        Args:
            user_id (str): Twitter user ID
            
        Returns:
            Optional[Dict[str, Any]]: User information
        """
        variables = {
            "userId": user_id,
            "withSafetyModeUserFields": True
        }
        
        payload = create_graphql_payload(
            variables=variables,
            features=COMMON_FEATURES,
            query_id=GraphQLQueries.USER_BY_REST_ID
        )
        
        return await self.client.get(Endpoints.USER_BY_REST_ID, json_data=payload)
    
    async def check_username_availability(self, username: str) -> Optional[Dict[str, Any]]:
        """
        Check if a username is available.
        
        Args:
            username (str): Username to check
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API containing availability status and suggestions
        """
        # Save original headers
        original_headers = self.client.headers.copy()
        
        try:
            # Add required headers
            self.client.headers.update({
                'content-type': 'application/x-www-form-urlencoded',
                'authority': 'twitter.com',
                'x-client-transaction-id': '0a96a85c03ea09f40b3126d6471da7207b5fe6c213f33171920be59487e42674'
            })
            
            # Set up form data
            data = {
                'username': username,
                'full_name': username,
                'suggest': 'true'
            }
            
            return await self.client.get(Endpoints.CHECK_USERNAME, data=data)
        finally:
            # Restore original headers
            self.client.headers = original_headers
    
    async def fetch_user_info(self, user_id: Optional[str] = None, screen_name: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        Fetch user information by user ID or screen name.
        
        Args:
            user_id (Optional[str], optional): Twitter user ID. Defaults to None.
            screen_name (Optional[str], optional): Twitter screen name. Defaults to None.
            
        Returns:
            Optional[Dict[str, Any]]: User information
        """
        if user_id:
            return await self.get_user_by_id(user_id)
        elif screen_name:
            return await self.get_user_by_screen_name(screen_name)
        else:
            raise ValueError("Either user_id or screen_name must be provided")
    
    async def fetch_user_id(self, screen_name: str) -> Optional[str]:
        """
        Fetch user ID by screen name.
        
        Args:
            screen_name (str): Twitter screen name
            
        Returns:
            Optional[str]: User ID
        """
        return await self.get_user_id_by_screen_name(screen_name)
    
    async def get_notifications(self) -> Optional[Dict[str, Any]]:
        """
        Get user notifications with all required parameters.
        
        Returns:
            Optional[Dict[str, Any]]: Notifications data
        """
        params = {
            'include_profile_interstitial_type': 1,
            'include_blocking': 1,
            'include_blocked_by': 1,
            'include_followed_by': 1,
            'include_want_retweets': 1,
            'include_mute_edge': 1,
            'include_can_dm': 1,
            'include_can_media_tag': 1,
            'include_ext_is_blue_verified': 1,
            'include_ext_verified_type': 1,
            'include_ext_profile_image_shape': 1,
            'skip_status': 1,
            'cards_platform': 'Web-12',
            'include_cards': 1,
            'include_ext_alt_text': 1,
            'include_ext_limited_action_results': 1,
            'include_quote_count': 1,
            'include_reply_count': 1,
            'tweet_mode': 'extended',
            'include_ext_views': 1,
            'include_entities': 1,
            'include_user_entities': 1,
            'include_ext_media_color': 1,
            'include_ext_media_availability': 1,
            'include_ext_sensitive_media_warning': 1,
            'include_ext_trusted_friends_metadata': 1,
            'send_error_codes': 1,
            'simple_quoted_tweet': 1,
            'count': 40,
            'ext': 'mediaStats,highlightedLabel,parodyCommentaryFanLabel,voiceInfo,birdwatchPivot,superFollowMetadata,unmentionInfo,editControl,article'
        }
        
        return await self.client.get(Endpoints.NOTIFICATIONS, params=params)
    
    async def get_user_tweets(
        self, 
        user_id: str, 
        count: int = 20, 
        cursor: Optional[str] = None,
        include_promoted_content: bool = True,
        with_quick_promote_eligibility_fields: bool = True,
        with_voice: bool = True,
        with_v2_timeline: bool = True,
        include_replies: bool = False
    ) -> Optional[Dict[str, Any]]:
        """
        Get tweets from a user's timeline.
        
        Args:
            user_id (str): ID of the user whose tweets to fetch
            count (int, optional): Number of tweets to fetch. Defaults to 20.
            cursor (Optional[str], optional): Pagination cursor. Defaults to None.
            include_promoted_content (bool, optional): Whether to include promoted content. Defaults to True.
            with_quick_promote_eligibility_fields (bool, optional): Whether to include quick promote eligibility fields. Defaults to True.
            with_voice (bool, optional): Whether to include voice tweets. Defaults to True.
            with_v2_timeline (bool, optional): Whether to use v2 timeline. Defaults to True.
            include_replies (bool, optional): Whether to include replies in the timeline. Defaults to False.
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API containing tweets and pagination info
        """
        try:
            import json
            from urllib.parse import urlencode

            # Prepare variables
            variables = {
                "userId": user_id,
                "count": count,
                "includePromotedContent": include_promoted_content,
                "withQuickPromoteEligibilityTweetFields": with_quick_promote_eligibility_fields,
                "withVoice": with_voice,
                "withV2Timeline": with_v2_timeline
            }
            
            # Add includeReplies parameter if needed
            if include_replies:
                variables["includeReplies"] = True
            
            # Add cursor for pagination if provided
            if cursor:
                variables["cursor"] = cursor
            
            # Use the exact features from the working request
            features = USER_TWEETS_FEATURES

            # Prepare field toggles
            field_toggles = USER_TWEETS_FIELD_TOGGLES
            
            # Build the URL with parameters
            params = {
                "variables": json.dumps(variables),
                "features": json.dumps(features),
                "fieldToggles": json.dumps(field_toggles)
            }
            
            # Use the exact URL format from the working request
            query_id = GraphQLQueries.USER_TWEETS
            url = f"https://x.com/i/api/graphql/{query_id}/UserTweets?{urlencode(params)}"
            
            print(f"\033[1;35m[DEBUG] Using URL: {url}\033[0m")
            
            # Use GET method as shown in the working request
            return await self.client.get(url)
            
        except Exception as e:
            print(f"\033[1;31m[ERROR] Error in get_user_tweets: {str(e)}\033[0m")
            import traceback
            print(f"\033[1;31m[TRACEBACK]\n{traceback.format_exc()}\033[0m")
            return None
            
    async def get_user_tweets_and_replies(
        self, 
        user_id: str, 
        count: int = 20, 
        cursor: Optional[str] = None,
        include_promoted_content: bool = True,
        with_community: bool = True,
        with_voice: bool = True,
        with_v2_timeline: bool = True
    ) -> Optional[Dict[str, Any]]:
        """
        Get tweets and replies from a user's timeline.
        
        Args:
            user_id (str): ID of the user whose tweets and replies to fetch
            count (int, optional): Number of tweets to fetch. Defaults to 20.
            cursor (Optional[str], optional): Pagination cursor. Defaults to None.
            include_promoted_content (bool, optional): Whether to include promoted content. Defaults to True.
            with_community (bool, optional): Whether to include community tweets. Defaults to True.
            with_voice (bool, optional): Whether to include voice tweets. Defaults to True.
            with_v2_timeline (bool, optional): Whether to use v2 timeline. Defaults to True.
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API containing tweets, replies and pagination info
        """
        try:
            import json
            from urllib.parse import urlencode

            # Prepare variables
            variables = {
                "userId": user_id,
                "count": count,
                "includePromotedContent": include_promoted_content,
                "withCommunity": with_community,
                "withVoice": with_voice,
                "withV2Timeline": with_v2_timeline
            }
            
            # Add cursor for pagination if provided
            if cursor:
                variables["cursor"] = cursor
            
            # Use the exact features from the working request
            features = {
                "rweb_video_screen_enabled": False,
                "profile_label_improvements_pcf_label_in_post_enabled": True,
                "rweb_tipjar_consumption_enabled": True,
                "responsive_web_graphql_exclude_directive_enabled": True,
                "verified_phone_label_enabled": False,
                "creator_subscriptions_tweet_preview_api_enabled": True,
                "responsive_web_graphql_timeline_navigation_enabled": True,
                "responsive_web_graphql_skip_user_profile_image_extensions_enabled": False,
                "premium_content_api_read_enabled": False,
                "communities_web_enable_tweet_community_results_fetch": True,
                "c9s_tweet_anatomy_moderator_badge_enabled": True,
                "responsive_web_grok_analyze_button_fetch_trends_enabled": False,
                "responsive_web_grok_analyze_post_followups_enabled": True,
                "responsive_web_jetfuel_frame": False,
                "responsive_web_grok_share_attachment_enabled": True,
                "articles_preview_enabled": True,
                "responsive_web_edit_tweet_api_enabled": True,
                "graphql_is_translatable_rweb_tweet_is_translatable_enabled": True,
                "view_counts_everywhere_api_enabled": True,
                "longform_notetweets_consumption_enabled": True,
                "responsive_web_twitter_article_tweet_consumption_enabled": True,
                "tweet_awards_web_tipping_enabled": False,
                "responsive_web_grok_analysis_button_from_backend": True,
                "creator_subscriptions_quote_tweet_preview_enabled": False,
                "freedom_of_speech_not_reach_fetch_enabled": True,
                "standardized_nudges_misinfo": True,
                "tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled": True,
                "rweb_video_timestamps_enabled": True,
                "longform_notetweets_rich_text_read_enabled": True,
                "longform_notetweets_inline_media_enabled": True,
                "responsive_web_grok_image_annotation_enabled": False,
                "responsive_web_enhance_cards_enabled": False
            }

            # Prepare field toggles
            field_toggles = {
                "withArticlePlainText": False
            }
            
            # Build the URL with parameters
            params = {
                "variables": json.dumps(variables),
                "features": json.dumps(features),
                "fieldToggles": json.dumps(field_toggles)
            }
            
            # Use the updated query ID from the working request
            query_id = GraphQLQueries.USER_TWEETS_AND_REPLIES
            
            # Try using the standard endpoint first
            url = f"https://x.com/i/api/graphql/{query_id}/UserTweetsAndReplies?{urlencode(params)}"
            
            print(f"\033[1;35m[DEBUG] Using URL: {url}\033[0m")
            
            # Use GET method as shown in the working request
            response = await self.client.get(url)
            
            # If the response is None or has a 404 status, try the alternative endpoint
            if response is None or (isinstance(response, dict) and response.get('status') == 404):
                print("\033[1;33m[INFO] Primary endpoint failed, trying alternative endpoint...\033[0m")
                
                # Use the user tweets endpoint with includeReplies=true parameter
                variables["includeReplies"] = True
                params["variables"] = json.dumps(variables)
                
                alt_query_id = GraphQLQueries.USER_TWEETS
                alt_url = f"https://x.com/i/api/graphql/{alt_query_id}/UserTweets?{urlencode(params)}"
                print(f"\033[1;35m[DEBUG] Using alternative URL: {alt_url}\033[0m")
                
                return await self.client.get(alt_url)
            
            return response
            
        except Exception as e:
            print(f"\033[1;31m[ERROR] Error in get_user_tweets_and_replies: {str(e)}\033[0m")
            import traceback
            print(f"\033[1;31m[TRACEBACK]\n{traceback.format_exc()}\033[0m")
            return None
            
    async def get_user_media_tweets(
        self,
        user_id: str,
        count: int = 20,
        cursor: Optional[str] = None,
        include_promoted_content: bool = False,
        with_client_event_token: bool = False,
        with_birdwatch_notes: bool = False,
        with_voice: bool = True,
        with_v2_timeline: bool = True
    ) -> Optional[Dict[str, Any]]:
        """
        Get media tweets for a user.
        
        Args:
            user_id (str): The user ID to get media tweets for
            count (int, optional): Number of tweets to return. Defaults to 20.
            cursor (Optional[str], optional): Pagination cursor. Defaults to None.
            include_promoted_content (bool, optional): Whether to include promoted content. Defaults to False.
            with_client_event_token (bool, optional): Whether to include client event token. Defaults to False.
            with_birdwatch_notes (bool, optional): Whether to include birdwatch notes. Defaults to False.
            with_voice (bool, optional): Whether to include voice tweets. Defaults to True.
            with_v2_timeline (bool, optional): Whether to use v2 timeline. Defaults to True.
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API
        """
        try:
            import json
            from urllib.parse import urlencode

            # Prepare variables
            variables = {
                "userId": user_id,
                "count": count,
                "includePromotedContent": include_promoted_content,
                "withClientEventToken": with_client_event_token,
                "withBirdwatchNotes": with_birdwatch_notes,
                "withVoice": with_voice,
                "withV2Timeline": with_v2_timeline
            }
            
            # Add cursor if provided
            if cursor:
                variables["cursor"] = cursor
            
            # Prepare features
            features = {
                "rweb_video_screen_enabled": False,
                "profile_label_improvements_pcf_label_in_post_enabled": True,
                "rweb_tipjar_consumption_enabled": True,
                "responsive_web_graphql_exclude_directive_enabled": True,
                "verified_phone_label_enabled": False,
                "creator_subscriptions_tweet_preview_api_enabled": True,
                "responsive_web_graphql_timeline_navigation_enabled": True,
                "responsive_web_graphql_skip_user_profile_image_extensions_enabled": False,
                "premium_content_api_read_enabled": False,
                "communities_web_enable_tweet_community_results_fetch": True,
                "c9s_tweet_anatomy_moderator_badge_enabled": True,
                "responsive_web_grok_analyze_button_fetch_trends_enabled": False,
                "responsive_web_grok_analyze_post_followups_enabled": True,
                "responsive_web_jetfuel_frame": False,
                "responsive_web_grok_share_attachment_enabled": True,
                "articles_preview_enabled": True,
                "responsive_web_edit_tweet_api_enabled": True,
                "graphql_is_translatable_rweb_tweet_is_translatable_enabled": True,
                "view_counts_everywhere_api_enabled": True,
                "longform_notetweets_consumption_enabled": True,
                "responsive_web_twitter_article_tweet_consumption_enabled": True,
                "tweet_awards_web_tipping_enabled": False,
                "responsive_web_grok_analysis_button_from_backend": True,
                "creator_subscriptions_quote_tweet_preview_enabled": False,
                "freedom_of_speech_not_reach_fetch_enabled": True,
                "standardized_nudges_misinfo": True,
                "tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled": True,
                "rweb_video_timestamps_enabled": True,
                "longform_notetweets_rich_text_read_enabled": True,
                "longform_notetweets_inline_media_enabled": True,
                "responsive_web_grok_image_annotation_enabled": False,
                "responsive_web_enhance_cards_enabled": False
            }
            
            # Prepare field toggles
            field_toggles = {
                "withArticlePlainText": False
            }
            
            # Build the URL with parameters
            params = {
                "variables": json.dumps(variables),
                "features": json.dumps(features),
                "fieldToggles": json.dumps(field_toggles)
            }
            
            # Use the correct query ID and URL format
            query_id = GraphQLQueries.USER_MEDIA
            url = f"https://x.com/i/api/graphql/{query_id}/UserMedia?{urlencode(params)}"
            
            print(f"\033[1;36m[DEBUG] Using URL: {url}\033[0m")
            
            # Use GET method
            return await self.client.get(url)
            
        except Exception as e:
            print(f"\033[1;31m[ERROR] Error fetching user media tweets: {str(e)}\033[0m")
            import traceback
            print(f"\033[1;31m[TRACEBACK]\n{traceback.format_exc()}\033[0m")
            return None
            
    async def get_user_followings(
        self,
        user_id: str,
        count: int = 20,
        cursor: Optional[str] = None,
        include_promoted_content: bool = False
    ) -> Optional[Dict[str, Any]]:
        """
        Get users that a specific user is following with pagination support.
        
        Args:
            user_id (str): The user ID to get followings for
            count (int, optional): Number of followings to return per page. Defaults to 20.
            cursor (Optional[str], optional): Pagination cursor. Defaults to None.
            include_promoted_content (bool, optional): Whether to include promoted content. Defaults to False.
            
        Returns:
            Optional[Dict[str, Any]]: Response from the API containing followings data and pagination info
        """
        try:
            import json
            from urllib.parse import urlencode

            # Prepare variables based on the request header
            variables = {
                "userId": user_id,
                "count": count,
                "includePromotedContent": include_promoted_content
            }
            
            # Add cursor for pagination if provided
            if cursor:
                variables["cursor"] = cursor
            
            # Use the exact features from the request header
            features = {
                "rweb_video_screen_enabled": False,
                "profile_label_improvements_pcf_label_in_post_enabled": True,
                "rweb_tipjar_consumption_enabled": True,
                "responsive_web_graphql_exclude_directive_enabled": True,
                "verified_phone_label_enabled": False,
                "creator_subscriptions_tweet_preview_api_enabled": True,
                "responsive_web_graphql_timeline_navigation_enabled": True,
                "responsive_web_graphql_skip_user_profile_image_extensions_enabled": False,
                "premium_content_api_read_enabled": False,
                "communities_web_enable_tweet_community_results_fetch": True,
                "c9s_tweet_anatomy_moderator_badge_enabled": True,
                "responsive_web_grok_analyze_button_fetch_trends_enabled": False,
                "responsive_web_grok_analyze_post_followups_enabled": True,
                "responsive_web_jetfuel_frame": False,
                "responsive_web_grok_share_attachment_enabled": True,
                "articles_preview_enabled": True,
                "responsive_web_edit_tweet_api_enabled": True,
                "graphql_is_translatable_rweb_tweet_is_translatable_enabled": True,
                "view_counts_everywhere_api_enabled": True,
                "longform_notetweets_consumption_enabled": True,
                "responsive_web_twitter_article_tweet_consumption_enabled": True,
                "tweet_awards_web_tipping_enabled": False,
                "responsive_web_grok_analysis_button_from_backend": True,
                "creator_subscriptions_quote_tweet_preview_enabled": False,
                "freedom_of_speech_not_reach_fetch_enabled": True,
                "standardized_nudges_misinfo": True,
                "tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled": True,
                "rweb_video_timestamps_enabled": True,
                "longform_notetweets_rich_text_read_enabled": True,
                "longform_notetweets_inline_media_enabled": True,
                "responsive_web_grok_image_annotation_enabled": False,
                "responsive_web_enhance_cards_enabled": False
            }
            
            # Build the URL with parameters
            params = {
                "variables": json.dumps(variables),
                "features": json.dumps(features)
            }
            
            # Use the correct query ID from constants
            query_id = GraphQLQueries.FOLLOWING
            url = f"https://x.com/i/api/graphql/{query_id}/Following?{urlencode(params)}"
            
            print(f"\033[1;35m[DEBUG] Using URL for followings: {url}\033[0m")
            
            # Use GET method
            response = await self.client.get(url)
            
            if response:
                print(f"\033[1;32m[SUCCESS] Successfully fetched followings for user ID: {user_id}\033[0m")
                
                # Save the response to a file for debugging
                try:
                    import os
                    response_dir = "response_logs"
                    os.makedirs(response_dir, exist_ok=True)
                    
                    from datetime import datetime
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"{response_dir}/followings_{user_id}_{timestamp}.json"
                    
                    with open(filename, "w", encoding="utf-8") as f:
                        json.dump(response, f, indent=2)
                    print(f"\033[1;32m[SUCCESS] Saved followings response to {filename}\033[0m")
                except Exception as e:
                    print(f"\033[1;31m[ERROR] Failed to save followings response: {str(e)}\033[0m")
            
            return response
            
        except Exception as e:
            print(f"\033[1;31m[ERROR] Error fetching user followings: {str(e)}\033[0m")
            import traceback
            print(f"\033[1;31m[TRACEBACK]\n{traceback.format_exc()}\033[0m")
            return None


async def _demo_get_user(screen_name: str, auth_token: str, ct0: str) -> None:
    """Load primary creds and call get_user_by_screen_name."""
    client = TwitterAPIClient(auth_token, ct0=ct0)
    user_api = UserAPI(client)
    data = await user_api.get_user_by_screen_name(screen_name)
    if data is None:
        print("No data (auth or user not found)")
        return
    import json
    print(json.dumps(data, indent=2, default=str))


def _format_notifications_response(data: Dict[str, Any]) -> str:
    """Turn raw get_notifications() response into a readable summary."""
    lines = []
    users = (data.get("globalObjects") or {}).get("users") or {}
    id_to_handle = {str(uid): u.get("screen_name") or str(uid) for uid, u in users.items()}

    def find_notification_entries(obj: Any, out: List[Dict[str, Any]]) -> None:
        if isinstance(obj, dict):
            if "notification" in obj:
                n = obj["notification"]
                if isinstance(n, dict):
                    url = (n.get("url") or {}) if isinstance(n.get("url"), dict) else {}
                    link = url.get("url") or ""
                    ctx = (n.get("socialContext") or {}).get("generalContext") or {}
                    ctx_text = ctx.get("text") or ""
                    from_users = n.get("fromUsers") or []
                    targets = n.get("targetTweets") or []
                    from_handles = [id_to_handle.get(uid, uid) for uid in from_users]
                    out.append({
                        "type": (ctx_text or "notification").strip() or "notification",
                        "from": from_handles,
                        "tweets": targets,
                        "url": link,
                    })
            for v in obj.values():
                find_notification_entries(v, out)
        elif isinstance(obj, list):
            for v in obj:
                find_notification_entries(v, out)

    entries: List[Dict[str, Any]] = []
    find_notification_entries(data, entries)

    lines.append(f"Notifications ({len(entries)})\n")
    for i, e in enumerate(entries, 1):
        typ = e.get("type") or "—"
        from_ = e.get("from") or []
        tweets = e.get("tweets") or []
        url = e.get("url") or ""
        from_str = ", @".join(from_) if from_ else "n/a"
        if from_str != "n/a":
            from_str = "@" + from_str
        tweet_str = ", ".join(tweets[:3]) + ("..." if len(tweets) > 3 else "") if tweets else ""
        lines.append(f"  {i}. [{typ}]")
        lines.append(f"     From: {from_str}")
        if tweet_str:
            lines.append(f"     Tweets: {tweet_str}")
        if url:
            lines.append(f"     URL: {url}")
        lines.append("")
    return "\n".join(lines).rstrip()


async def _demo_get_notifications(auth_token: str, ct0: str) -> None:
    """Load primary creds and call get_notifications."""
    client = TwitterAPIClient(auth_token, ct0=ct0)
    user_api = UserAPI(client)
    data = await user_api.get_notifications()
    if data is None:
        print("No data (auth failed or no notifications)")
        return
    print(_format_notifications_response(data))


if __name__ == "__main__":
    import asyncio
    import os
    import sys
    cwd = os.path.abspath(os.getcwd())
    for path in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
            break
    auth = os.environ.get("GANCLAW_X_PRIMARY_AUTH_TOKEN") or os.environ.get("PICLAW_TWITTER_AUTH_TOKEN") or ""
    ct0 = os.environ.get("GANCLAW_X_PRIMARY_CT0") or os.environ.get("PICLAW_TWITTER_CT0") or ""
    if not auth or not ct0:
        print("Set GANCLAW_X_PRIMARY_AUTH_TOKEN and GANCLAW_X_PRIMARY_CT0 (e.g. in .env)")
        raise SystemExit(1)
    if len(sys.argv) > 1 and sys.argv[1].strip().lower() in ("notifications", "--notifications"):
        asyncio.run(_demo_get_notifications(auth, ct0))
    else:
        screen_name = (sys.argv[1] if len(sys.argv) > 1 else "pixelagents_app").strip()
        asyncio.run(_demo_get_user(screen_name, auth, ct0))

```

### twitter_api/config/__init__.py

```python
"""
Configuration management for the Twitter API client.
"""

from .settings import load_config, save_config, get_config_value, update_config_value 
```

### twitter_api/config/settings.py

```python
import json
import os
from typing import Dict, Any, Optional

# Default configuration values
DEFAULT_CONFIG = {
    "proxy": "beeaVXlWtDSdzRin:beeVvI6kd02MB@hive.beeproxies.com:1337",
    "ct0_fix": False,
    "threads": 10,
    "update_console": True,
    "save_followers_count": False
}

# Path to the configuration file
CONFIG_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "config.json")

def load_config() -> Dict[str, Any]:
    """
    Load configuration from the config.json file.
    If the file doesn't exist, return default configuration.
    
    Returns:
        Dict[str, Any]: Configuration dictionary
    """
    try:
        with open(CONFIG_FILE_PATH, "r") as f:
            config = json.load(f)
        
        # Merge with default config to ensure all required keys exist
        merged_config = DEFAULT_CONFIG.copy()
        merged_config.update(config)
        return merged_config
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Warning: Could not load config file: {e}")
        return DEFAULT_CONFIG

def save_config(config: Dict[str, Any]) -> bool:
    """
    Save configuration to the config.json file.
    
    Args:
        config (Dict[str, Any]): Configuration dictionary to save
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        with open(CONFIG_FILE_PATH, "w") as f:
            json.dump(config, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving config: {e}")
        return False

def get_config_value(key: str, default: Any = None) -> Any:
    """
    Get a specific configuration value.
    
    Args:
        key (str): Configuration key
        default (Any, optional): Default value if key doesn't exist
        
    Returns:
        Any: Configuration value
    """
    config = load_config()
    return config.get(key, default)

def update_config_value(key: str, value: Any) -> bool:
    """
    Update a specific configuration value.
    
    Args:
        key (str): Configuration key
        value (Any): New value
        
    Returns:
        bool: True if successful, False otherwise
    """
    config = load_config()
    config[key] = value
    return save_config(config) 
```

### twitter_api/core/__init__.py

```python
"""Core HTTP client for Twitter API (cookie-based auth)."""

from .client import TwitterAPIClient

__all__ = ["TwitterAPIClient"]
```

### twitter_api/core/client.py

```python
"""
Twitter API HTTP client (cookie-based auth: auth_token + ct0).
Used by twitter_api.api and twitter_api.twitter.
"""

import json
from typing import Any, Dict, Optional

import aiohttp

from ..utils.constants import PROFILE_HEADERS


def _build_params_from_json(json_data: Dict[str, Any]) -> Dict[str, str]:
    """Turn GraphQL-style payload (variables, features, queryId) into query params."""
    params = {}
    for key, value in json_data.items():
        if value is not None:
            params[key] = json.dumps(value) if not isinstance(value, str) else value
    return params


class TwitterAPIClient:
    """
    Async HTTP client for Twitter/X API with cookie-based auth.
    Supports get/post with json_data (GraphQL) or form data.
    Optional proxy_url (e.g. http://host:port) for requests.
    """

    def __init__(
        self,
        auth_token: str,
        ct0: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        proxy_url: Optional[str] = None,
    ):
        self.auth_token = auth_token
        self.ct0 = ct0 or ""
        self.proxy_url = (proxy_url or "").strip() or None
        self.headers = dict(headers or PROFILE_HEADERS)
        self.headers["cookie"] = f"auth_token={auth_token}; ct0={self.ct0}"
        if self.ct0:
            self.headers["x-csrf-token"] = self.ct0

    async def fetch_csrf_token(self) -> Optional[str]:
        """Return current ct0 (caller may refresh by loading x.com in browser)."""
        return self.ct0 or None

    async def get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
    ) -> Optional[Dict[str, Any]]:
        """GET request. json_data is serialized to query params (Twitter GraphQL style)."""
        qparams = dict(params) if params else {}
        if json_data:
            qparams.update(_build_params_from_json(json_data))
        if data:
            qparams.update(data)
        async with aiohttp.ClientSession() as session:
            async with session.get(
                url, headers=self.headers, params=qparams or None, proxy=self.proxy_url
            ) as resp:
                if resp.status != 200:
                    return None
                try:
                    return await resp.json()
                except Exception:
                    return None

    async def post(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
    ) -> Optional[Dict[str, Any]]:
        """POST request. json_data sent as JSON body; data as form."""
        qparams = dict(params) if params else None
        async with aiohttp.ClientSession() as session:
            if json_data is not None:
                async with session.post(
                    url, headers=self.headers, params=qparams, json=json_data, proxy=self.proxy_url
                ) as resp:
                    if resp.status != 200:
                        return None
                    try:
                        return await resp.json()
                    except Exception:
                        return None
            elif data is not None:
                async with session.post(
                    url, headers=self.headers, params=qparams, data=data, proxy=self.proxy_url
                ) as resp:
                    if resp.status != 200:
                        return None
                    try:
                        return await resp.json()
                    except Exception:
                        return None
            else:
                async with session.post(
                    url, headers=self.headers, params=qparams, proxy=self.proxy_url
                ) as resp:
                    if resp.status != 200:
                        return None
                    try:
                        return await resp.json()
                    except Exception:
                        return None


async def _demo_fetch_csrf(auth_token: str, ct0: Optional[str]) -> None:
    """Test fetch_csrf_token with primary creds."""
    client = TwitterAPIClient(auth_token, ct0=ct0 or "")
    token = await client.fetch_csrf_token()
    print("fetch_csrf_token() =>", repr(token))
    if token:
        print("(ct0 length:", len(token), ")")


if __name__ == "__main__":
    import asyncio
    import os
    # Load .env from cwd
    cwd = os.path.abspath(os.getcwd())
    for path in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
            break
    auth = os.environ.get("GANCLAW_X_PRIMARY_AUTH_TOKEN") or os.environ.get("PICLAW_TWITTER_AUTH_TOKEN") or ""
    ct0 = os.environ.get("GANCLAW_X_PRIMARY_CT0") or os.environ.get("PICLAW_TWITTER_CT0") or ""
    if not auth or not ct0:
        print("Set GANCLAW_X_PRIMARY_AUTH_TOKEN and GANCLAW_X_PRIMARY_CT0 (e.g. in .env)")
        raise SystemExit(1)
    asyncio.run(_demo_fetch_csrf(auth, ct0))
```

### twitter_api/demo_langchain_tools.py

```python
"""
Test script for Twitter LangChain tools.

This script demonstrates how to use the Twitter LangChain tools
to interact with Twitter using the provided credentials.
"""

import asyncio
import logging
import sys
from typing import List

from twitter_api.langchain_tools import (
    get_twitter_tools,
    ToolConfig,
    PostTweetTool,
    ReplyToTweetTool,
    FetchMentionsTool,
    LikeTweetTool,
    RetweetTool
)

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger("twitter_tools_demo")

# Twitter credentials
AUTH_TOKEN = "f06ec149475390a01262510a1cc1b59c9760a318"
CT0 = "37318663228df008399ba56501e3512d4b1b1d30eb852fc958561da0888027014e91199162dbc93f745a296fe0189018d1025f12b5dd065bb1d14798103016f3a0662487bebcf132aaff91db01812e0d"
USERNAME = "Jordyn_Luv"

async def demo_post_tweet(tool: PostTweetTool):
    """Demo posting a tweet."""
    logger.info("Testing PostTweetTool...")
    
    # Post a tweet
    current_time = asyncio.get_event_loop().time()
    tweet_text = f"Testing Twitter API with LangChain tools! This is an automated test post at time index: {current_time:.0f}"
    
    logger.info(f"Posting tweet: {tweet_text}")
    result = await tool._arun(tweet_text=tweet_text)
    
    logger.info(f"Result: {result}")
    
    # Extract tweet ID from response
    tweet_id = None
    if "Tweet ID" in result:
        tweet_id = result.split("Tweet ID: ")[1].strip()
        logger.info(f"Successfully posted tweet with ID: {tweet_id}")
    
    return tweet_id

async def demo_fetch_mentions(tool: FetchMentionsTool):
    """Demo fetching mentions."""
    logger.info("Testing FetchMentionsTool...")
    
    # Fetch mentions
    result = await tool._arun(count=10)
    
    logger.info("Mentions result:")
    logger.info(result)
    
    # Extract tweet IDs from result
    tweet_ids = []
    for line in result.split('\n'):
        if "[ID:" in line:
            try:
                tweet_id = line.split("[ID:")[1].split("]")[0].strip()
                tweet_ids.append(tweet_id)
            except:
                pass
    
    return tweet_ids

async def demo_like_tweet(tool: LikeTweetTool, tweet_id: str):
    """Demo liking a tweet."""
    if not tweet_id:
        logger.warning("No tweet ID provided for liking.")
        return
        
    logger.info(f"Testing LikeTweetTool with tweet ID: {tweet_id}")
    
    # Like the tweet
    result = await tool._arun(tweet_id=tweet_id)
    
    logger.info(f"Like result: {result}")
    
    return result

async def demo_reply_to_tweet(tool: ReplyToTweetTool, tweet_id: str):
    """Demo replying to a tweet."""
    if not tweet_id:
        logger.warning("No tweet ID provided for replying.")
        return
        
    logger.info(f"Testing ReplyToTweetTool with tweet ID: {tweet_id}")
    
    # Reply to the tweet
    reply_text = "This is a test reply from LangChain Twitter tools!"
    result = await tool._arun(tweet_id=tweet_id, reply_text=reply_text)
    
    logger.info(f"Reply result: {result}")
    
    # Extract reply tweet ID
    reply_id = None
    if "Tweet ID" in result:
        reply_id = result.split("Tweet ID: ")[1].strip()
        logger.info(f"Successfully posted reply with ID: {reply_id}")
    
    return reply_id

async def demo_retweet(tool: RetweetTool, tweet_id: str):
    """Demo retweeting a tweet."""
    if not tweet_id:
        logger.warning("No tweet ID provided for retweeting.")
        return
        
    logger.info(f"Testing RetweetTool with tweet ID: {tweet_id}")
    
    # Retweet the tweet
    result = await tool._arun(tweet_id=tweet_id)
    
    logger.info(f"Retweet result: {result}")
    
    return result

async def cleanup_sessions(tools):
    """Clean up all aiohttp sessions to prevent resource warnings."""
    for tool in tools:
        if hasattr(tool, '_client') and tool._client:
            if hasattr(tool._client, 'client') and tool._client.client:
                if hasattr(tool._client.client, '_session') and tool._client.client._session:
                    await tool._client.client._session.close()
                    logger.info(f"Closed session for {tool.name}")

async def run_demo():
    """Run the full Twitter tools demo."""
    logger.info(f"Starting Twitter tools demo for user @{USERNAME}")
    
    # Create tool configuration with debug mode
    tool_config = ToolConfig(
        debug_mode=True,
        max_retries=3,
        retry_min_wait=2,
        retry_max_wait=15
    )
    
    # Get all Twitter tools
    tools = get_twitter_tools(
        auth_token=AUTH_TOKEN,
        ct0=CT0,
        config=tool_config
    )
    
    # Get individual tools
    post_tweet_tool = next((t for t in tools if t.name == "post_tweet"), None)
    fetch_mentions_tool = next((t for t in tools if t.name == "fetch_mentions"), None)
    like_tweet_tool = next((t for t in tools if t.name == "like_tweet"), None)
    reply_to_tweet_tool = next((t for t in tools if t.name == "reply_to_tweet"), None)
    retweet_tool = next((t for t in tools if t.name == "retweet"), None)
    
    if not all([post_tweet_tool, fetch_mentions_tool, like_tweet_tool, reply_to_tweet_tool, retweet_tool]):
        logger.error("Failed to get all required tools")
        return
    
    try:
        # Post a new tweet
        tweet_id = await demo_post_tweet(post_tweet_tool)
        
        if tweet_id:
            # Like our own tweet
            await demo_like_tweet(like_tweet_tool, tweet_id)
            
            # Reply to our own tweet
            reply_id = await demo_reply_to_tweet(reply_to_tweet_tool, tweet_id)
            
            # Like the reply
            if reply_id:
                await demo_like_tweet(like_tweet_tool, reply_id)
        
        # Fetch mentions
        mention_ids = await demo_fetch_mentions(fetch_mentions_tool)
        
        # Like a mention if any exists
        if mention_ids:
            random_mention_id = mention_ids[0]
            await demo_like_tweet(like_tweet_tool, random_mention_id)
        
        logger.info("Twitter tools demo completed successfully!")
    finally:
        # Clean up sessions to prevent resource warnings
        await cleanup_sessions(tools)

if __name__ == "__main__":
    asyncio.run(run_demo())
```

### twitter_api/langchain_tools.py

```python
"""
LangChain-compatible tool wrappers for Twitter API.

This module provides LangChain tool implementations for common Twitter API operations
such as posting tweets, replying to tweets, and fetching mentions.
"""

import asyncio
import json
import logging
from typing import Dict, List, Optional, Any, Type, Callable, Union, cast, Annotated, ClassVar
from pydantic import BaseModel, Field, field_validator, ConfigDict

# LangChain imports
from langchain.tools import BaseTool
from langchain.callbacks.manager import (
    AsyncCallbackManagerForToolRun,
    CallbackManagerForToolRun,
)

# Import tenacity for rate limit handling
from tenacity import retry, wait_random_exponential, stop_after_attempt

# Twitter API imports
from .twitter import Twitter

# Set up logging
logger = logging.getLogger("twitter_langchain_tools")


class PostTweetInput(BaseModel):
    """Input schema for posting a tweet."""
    
    tweet_text: str = Field(
        ..., 
        description="The text content of the tweet to post",
        min_length=1,
        max_length=280
    )
    
    @field_validator("tweet_text")
    @classmethod
    def validate_tweet_length(cls, v):
        """Validate tweet length."""
        if len(v) > 280:
            raise ValueError("Tweet text must be 280 characters or less")
        if len(v) == 0:
            raise ValueError("Tweet text cannot be empty")
        return v


class ReplyToTweetInput(BaseModel):
    """Input schema for replying to a tweet."""
    
    tweet_id: str = Field(
        ..., 
        description="The ID of the tweet to reply to"
    )
    
    reply_text: str = Field(
        ..., 
        description="The text content of the reply",
        min_length=1,
        max_length=280
    )
    
    @field_validator("reply_text")
    @classmethod
    def validate_reply_length(cls, v):
        """Validate reply length."""
        if len(v) > 280:
            raise ValueError("Reply text must be 280 characters or less")
        if len(v) == 0:
            raise ValueError("Reply text cannot be empty")
        return v


class FetchMentionsInput(BaseModel):
    """Input schema for fetching mentions."""
    
    count: int = Field(
        default=20, 
        description="Number of mentions to retrieve",
        ge=1,
        le=100
    )
    
    since_id: Optional[str] = Field(
        default=None, 
        description="Only fetch mentions newer than this tweet ID"
    )


class LikeTweetInput(BaseModel):
    """Input schema for liking a tweet."""
    
    tweet_id: str = Field(
        ..., 
        description="The ID of the tweet to like"
    )


class RetweetInput(BaseModel):
    """Input schema for retweeting a tweet."""
    
    tweet_id: str = Field(
        ..., 
        description="The ID of the tweet to retweet"
    )


class ToolConfig(BaseModel):
    """Configuration for Twitter tools."""
    
    debug_mode: bool = Field(
        default=False,
        description="Enable debug logging for all API calls"
    )
    
    max_retries: int = Field(
        default=3,
        description="Maximum number of retries for rate-limited API calls",
        ge=1,
        le=10
    )
    
    retry_min_wait: int = Field(
        default=1,
        description="Minimum wait time in seconds between retries",
        ge=1
    )
    
    retry_max_wait: int = Field(
        default=60,
        description="Maximum wait time in seconds between retries",
        ge=1
    )


class TwitterToolMixin:
    """Mixin for Twitter API tools that handles authentication."""
    
    auth_token: str
    ct0: Optional[str]
    config: ToolConfig
    proxy: Optional[str]
    _client: Optional[Twitter] = None
    
    def __init__(self, auth_token: str, ct0: Optional[str] = None, config: Optional[ToolConfig] = None, proxy: Optional[str] = None):
        """Initialize with Twitter API authentication."""
        # We'll call parent init in the actual classes
        self.auth_token = auth_token
        self.ct0 = ct0
        self.config = config or ToolConfig()
        self.proxy = proxy
        self._client = None
        
        # Set up logging level based on config
        if self.config.debug_mode:
            logger.setLevel(logging.DEBUG)
        else:
            logger.setLevel(logging.INFO)
    
    @property
    def client(self) -> Twitter:
        """Get or create Twitter API client with proper authentication."""
        if self._client is None:
            # Initialize Twitter client and configure proxy
            twitter_client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
            
            # Configure proxy for the underlying API client if provided
            if self.proxy and hasattr(twitter_client, 'client'):
                twitter_client.client.proxy = self.proxy
                logger.info(f"Configured proxy for Twitter API client: {self.proxy}")
            
            self._client = twitter_client
            
        return self._client
    
    def _format_response(self, response: Any) -> str:
        """Format API response for human-readable output."""
        if response is None:
            return "No response received from Twitter API."
        
        try:
            # For basic success responses
            if isinstance(response, dict):
                if 'errors' in response:
                    errors = response['errors']
                    return f"Error: {json.dumps(errors, indent=2)}"
                
                # Check for tweet ID in response
                if 'id_str' in response:
                    tweet_id = response['id_str']
                    return f"Success! Tweet ID: {tweet_id}"
                
                # For data-oriented responses like mentions
                if 'data' in response:
                    data_count = len(response['data'])
                    return f"Retrieved {data_count} items from Twitter API."
            
            # For list responses like mentions
            if isinstance(response, list):
                count = len(response)
                return f"Retrieved {count} items from Twitter API."
            
            # Default formatting
            return f"Twitter API response: {str(response)[:1000]}..."
            
        except Exception as e:
            logger.error(f"Error formatting response: {str(e)}")
            return f"Error formatting response: {str(e)}"
    
    @retry(
        wait=wait_random_exponential(multiplier=1, min=1, max=60),
        stop=stop_after_attempt(3)
    )
    async def _safe_api_call(self, api_func, *args, **kwargs):
        """
        Make an API call with retry logic for rate limits and transient errors.
        
        Args:
            api_func: The API function to call
            *args: Arguments to pass to the API function
            **kwargs: Keyword arguments to pass to the API function
            
        Returns:
            The response from the API function
        """
        try:
            logger.debug(f"Calling API function {api_func.__name__} with args: {args} and kwargs: {kwargs}")
            response = await api_func(*args, **kwargs)
            
            # Check for rate limit errors in response
            if isinstance(response, dict) and 'errors' in response:
                for error in response['errors']:
                    if error.get('code') == 88:  # Twitter API rate limit code
                        logger.warning(f"Rate limit hit. Retrying {api_func.__name__}...")
                        raise Exception("Rate limit exceeded")
            
            logger.debug(f"API call {api_func.__name__} successful")
            return response
            
        except Exception as e:
            logger.error(f"API call {api_func.__name__} failed: {str(e)}")
            raise


class PostTweetTool(BaseTool):
    """Tool for posting a new tweet."""
    
    name: ClassVar[str] = "post_tweet"
    description: ClassVar[str] = """
    Use this tool to post a new tweet to Twitter. 
    Input should be the full tweet text (max 280 chars).
    This is useful when you want to share information, updates, or announcements on Twitter.
    """
    args_schema: ClassVar[Type[BaseModel]] = PostTweetInput
    
    # Add configuration for pydantic v2 compatibility
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")
    
    # Fields for TwitterToolMixin
    auth_token: str = Field(..., description="Twitter API authentication token")
    ct0: Optional[str] = Field(None, description="Twitter API CSRF token")
    config: ToolConfig = Field(default_factory=ToolConfig, description="Tool configuration")
    _client: Optional[Twitter] = None
    
    def _run(self, tweet_text: str, run_manager: Optional[CallbackManagerForToolRun] = None) -> str:
        """Synchronous run method - uses asyncio to call async method."""
        logger.info(f"Running post_tweet tool with text: {tweet_text[:50]}...")
        return asyncio.run(self._arun(tweet_text=tweet_text, run_manager=None))

    async def _arun(
        self, tweet_text: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> str:
        """Post a new tweet."""
        try:
            logger.info(f"Posting tweet: {tweet_text[:50]}...")
            # Initialize client if needed
            if self._client is None:
                self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
                # Configure proxy for the underlying API client if provided
                if hasattr(self, 'proxy') and self.proxy and hasattr(self._client, 'client'):
                    self._client.client.proxy = self.proxy
                    logger.info(f"Configured proxy for Twitter API client: {self.proxy}")
                
            # Use safe API call with retry logic
            response = await self._safe_api_call(
                self._client.tweet.create_tweet, 
                tweet_text=tweet_text
            )
            
            # Log the full response in debug mode
            logger.debug(f"Tweet posted response: {json.dumps(response) if response else None}")
            
            # Update the callback manager if provided
            if run_manager:
                await run_manager.on_text("Tweet posted successfully!")
                
            return self._format_response(response)
        except Exception as e:
            logger.error(f"Error posting tweet: {str(e)}")
            return f"Error posting tweet: {str(e)}"
    
    # Implement methods from TwitterToolMixin
    @property
    def client(self) -> Twitter:
        """Get or create Twitter API client with proper authentication."""
        if self._client is None:
            self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
        return self._client
    
    def _format_response(self, response: Any) -> str:
        """Format API response for human-readable output."""
        if response is None:
            return "No response received from Twitter API."
        
        try:
            # For basic success responses
            if isinstance(response, dict):
                if 'errors' in response:
                    errors = response['errors']
                    return f"Error: {json.dumps(errors, indent=2)}"
                
                # Check for tweet ID in response
                if 'id_str' in response:
                    tweet_id = response['id_str']
                    return f"Success! Tweet ID: {tweet_id}"
                
                # For data-oriented responses like mentions
                if 'data' in response:
                    data_count = len(response['data'])
                    return f"Retrieved {data_count} items from Twitter API."
            
            # For list responses like mentions
            if isinstance(response, list):
                count = len(response)
                return f"Retrieved {count} items from Twitter API."
            
            # Default formatting
            return f"Twitter API response: {str(response)[:1000]}..."
            
        except Exception as e:
            logger.error(f"Error formatting response: {str(e)}")
            return f"Error formatting response: {str(e)}"
    
    @retry(
        wait=wait_random_exponential(multiplier=1, min=1, max=60),
        stop=stop_after_attempt(3)
    )
    async def _safe_api_call(self, api_func, *args, **kwargs):
        """
        Make an API call with retry logic for rate limits and transient errors.
        
        Args:
            api_func: The API function to call
            *args: Arguments to pass to the API function
            **kwargs: Keyword arguments to pass to the API function
            
        Returns:
            The response from the API function
        """
        try:
            logger.debug(f"Calling API function {api_func.__name__} with args: {args} and kwargs: {kwargs}")
            response = await api_func(*args, **kwargs)
            
            # Check for rate limit errors in response
            if isinstance(response, dict) and 'errors' in response:
                for error in response['errors']:
                    if error.get('code') == 88:  # Twitter API rate limit code
                        logger.warning(f"Rate limit hit. Retrying {api_func.__name__}...")
                        raise Exception("Rate limit exceeded")
            
            logger.debug(f"API call {api_func.__name__} successful")
            return response
            
        except Exception as e:
            logger.error(f"API call {api_func.__name__} failed: {str(e)}")
            raise


class ReplyToTweetTool(BaseTool):
    """Tool for replying to a tweet."""
    
    name: ClassVar[str] = "reply_to_tweet"
    description: ClassVar[str] = """
    Use this tool to reply to an existing tweet on Twitter.
    Requires a tweet ID to reply to and the text of your reply (max 280 chars).
    Useful for engaging with other tweets, answering questions, or participating in conversations.
    """
    args_schema: ClassVar[Type[BaseModel]] = ReplyToTweetInput
    
    # Add configuration for pydantic v2 compatibility
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")
    
    # Fields for TwitterToolMixin
    auth_token: str = Field(..., description="Twitter API authentication token")
    ct0: Optional[str] = Field(None, description="Twitter API CSRF token")
    config: ToolConfig = Field(default_factory=ToolConfig, description="Tool configuration")
    _client: Optional[Twitter] = None
    
    def _run(
        self, tweet_id: str, reply_text: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> str:
        """Synchronous run method - uses asyncio to call async method."""
        logger.info(f"Running reply_to_tweet tool for tweet_id: {tweet_id}")
        return asyncio.run(self._arun(tweet_id=tweet_id, reply_text=reply_text, run_manager=None))

    async def _arun(
        self, tweet_id: str, reply_text: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> str:
        """Reply to a tweet."""
        try:
            logger.info(f"Replying to tweet {tweet_id} with: {reply_text[:50]}...")
            # Initialize client if needed
            if self._client is None:
                self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
                
            response = await self._safe_api_call(
                self._client.tweet.reply,
                tweet_id=tweet_id, 
                reply_text=reply_text
            )
            
            # Log the full response in debug mode
            logger.debug(f"Reply tweet response: {json.dumps(response) if response else None}")
            
            # Update the callback manager if provided
            if run_manager:
                await run_manager.on_text("Reply posted successfully!")
                
            return self._format_response(response)
        except Exception as e:
            logger.error(f"Error replying to tweet: {str(e)}")
            return f"Error replying to tweet: {str(e)}"
    
    # Implement methods from TwitterToolMixin
    @property
    def client(self) -> Twitter:
        """Get or create Twitter API client with proper authentication."""
        if self._client is None:
            self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
        return self._client
    
    def _format_response(self, response: Any) -> str:
        """Format API response for human-readable output."""
        if response is None:
            return "No response received from Twitter API."
        
        try:
            # For basic success responses
            if isinstance(response, dict):
                if 'errors' in response:
                    errors = response['errors']
                    return f"Error: {json.dumps(errors, indent=2)}"
                
                # Check for tweet ID in response
                if 'id_str' in response:
                    tweet_id = response['id_str']
                    return f"Success! Tweet ID: {tweet_id}"
                
                # For data-oriented responses like mentions
                if 'data' in response:
                    data_count = len(response['data'])
                    return f"Retrieved {data_count} items from Twitter API."
            
            # For list responses like mentions
            if isinstance(response, list):
                count = len(response)
                return f"Retrieved {count} items from Twitter API."
            
            # Default formatting
            return f"Twitter API response: {str(response)[:1000]}..."
            
        except Exception as e:
            logger.error(f"Error formatting response: {str(e)}")
            return f"Error formatting response: {str(e)}"
    
    @retry(
        wait=wait_random_exponential(multiplier=1, min=1, max=60),
        stop=stop_after_attempt(3)
    )
    async def _safe_api_call(self, api_func, *args, **kwargs):
        """
        Make an API call with retry logic for rate limits and transient errors.
        
        Args:
            api_func: The API function to call
            *args: Arguments to pass to the API function
            **kwargs: Keyword arguments to pass to the API function
            
        Returns:
            The response from the API function
        """
        try:
            logger.debug(f"Calling API function {api_func.__name__} with args: {args} and kwargs: {kwargs}")
            response = await api_func(*args, **kwargs)
            
            # Check for rate limit errors in response
            if isinstance(response, dict) and 'errors' in response:
                for error in response['errors']:
                    if error.get('code') == 88:  # Twitter API rate limit code
                        logger.warning(f"Rate limit hit. Retrying {api_func.__name__}...")
                        raise Exception("Rate limit exceeded")
            
            logger.debug(f"API call {api_func.__name__} successful")
            return response
            
        except Exception as e:
            logger.error(f"API call {api_func.__name__} failed: {str(e)}")
            raise


class FetchMentionsTool(BaseTool):
    """Tool for fetching mentions from Twitter."""
    
    name: ClassVar[str] = "fetch_mentions"
    description: ClassVar[str] = """
    Use this tool to get recent mentions of the authenticated Twitter account.
    Can retrieve a specified number of mentions and filter by recency.
    Useful for monitoring engagement, finding questions to answer, or tracking brand mentions.
    Returns detailed information about tweets mentioning the user, including authors and content.
    """
    args_schema: ClassVar[Type[BaseModel]] = FetchMentionsInput
    
    # Add configuration for pydantic v2 compatibility
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")
    
    # Fields for TwitterToolMixin
    auth_token: str = Field(..., description="Twitter API authentication token")
    ct0: Optional[str] = Field(None, description="Twitter API CSRF token")
    config: ToolConfig = Field(default_factory=ToolConfig, description="Tool configuration")
    _client: Optional[Twitter] = None
    
    def _run(
        self, count: int = 20, since_id: Optional[str] = None, 
        run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> str:
        """Synchronous run method - properly handles running in an event loop."""
        logger.info(f"Running fetch_mentions tool requesting {count} mentions")
        try:
            # Get the current event loop
            loop = asyncio.get_event_loop()
            
            if loop.is_running():
                # If the loop is already running, we're likely inside an async context
                # Create a new thread-specific event loop for our async work
                logger.debug("Event loop is already running, using direct async fetch")
                
                # Since we can't run a new loop or use run_until_complete, we'll perform
                # the fetch operation directly and synchronously using the Twitter API
                if self._client is None:
                    self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
                
                # Perform a synchronous fetch
                try:
                    # This is a bit of a hack, but we'll use a direct synchronous API call
                    # instead of trying to use an async one in a running event loop
                    logger.info(f"Performing synchronous fetch of {count} mentions")
                    return self._fetch_mentions_sync(count, since_id)
                except Exception as e:
                    logger.error(f"Error in synchronous fetch: {str(e)}")
                    return f"Error fetching mentions: {str(e)}"
            else:
                # If no loop is running, we can safely use run_until_complete
                logger.debug("No event loop running, using run_until_complete")
                return loop.run_until_complete(
                    self._arun(count=count, since_id=since_id, run_manager=run_manager)
                )
        except Exception as e:
            logger.error(f"Error running fetch_mentions: {str(e)}")
            return f"Error fetching mentions: {str(e)}"
    
    def _fetch_mentions_sync(self, count: int = 20, since_id: Optional[str] = None) -> str:
        """Synchronous implementation of fetch mentions."""
        logger.info(f"Fetching {count} mentions synchronously")
        
        # Initialize the Twitter client
        if self._client is None:
            self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
            
        # For now, just return an empty result since we can't easily use async methods
        # in a synchronous context without dedicated sync API methods
        # In a production environment, you'd need a proper sync API implementation
        return f"Retrieved 0 mentions. Note: Synchronous mentions fetching is limited when running in an event loop."

    async def _arun(
        self, count: int = 20, since_id: Optional[str] = None,
        run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> str:
        try:
            logger.info(f"Fetching {count} mentions since ID: {since_id or 'None'}")
            # Initialize client if needed
            if self._client is None:
                self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
                
            # First check if we can get structured mentions via timeline service
            if hasattr(self._client, 'timeline') and hasattr(self._client.timeline, 'get_home_timeline_data'):
                timeline_data = await self._safe_api_call(
                    self._client.timeline.get_home_timeline_data,
                    count=count
                )
                
                # Format the structured data
                result = self._format_mentions_data(timeline_data)
                
                # Stream results if using callback manager
                if run_manager and timeline_data:
                    await run_manager.on_text(f"Found {len(timeline_data)} mentions.")
                    for i, mention in enumerate(timeline_data[:3]):
                        if i > 0:
                            await asyncio.sleep(0.5)  # Add slight delay between streamed results
                        user = mention.get('user', {})
                        username = user.get('username', 'unknown')
                        await run_manager.on_text(f"@{username}: {mention.get('text', '')[:100]}")
                
                return result
            
            # If timeline service isn't available, try using the tweet API directly
            response = await self._safe_api_call(
                self._client.tweet.get_home_timeline,
                count=count
            )
            
            # Log the raw API response in debug mode
            logger.debug(f"Raw API response: {json.dumps(response) if response else None}")
            
            # Process raw API response
            if response and 'data' in response and 'home' in response['data']:
                # Also stream some preview results if using callback manager
                if run_manager:
                    await run_manager.on_text("Retrieved timeline data with mentions and other tweets.")
                
                return f"Retrieved timeline data - contains mentions and other tweets."
            else:
                return "No mentions found or error retrieving mentions."
                
        except Exception as e:
            logger.error(f"Error fetching mentions: {str(e)}")
            return f"Error fetching mentions: {str(e)}"
    
    def _format_mentions_data(self, mentions_data: List[Dict[str, Any]]) -> str:
        """Format mentions data into a readable string with categorization by user influence."""
        if not mentions_data:
            return "No mentions found."
        
        result = f"Retrieved {len(mentions_data)} mentions:\n\n"
        
        # Group mentions by user influence
        verified_mentions = []
        high_follower_mentions = []
        regular_mentions = []
        
        for mention in mentions_data:
            user = mention.get('user', {})
            
            # Categorize by user type
            is_verified = user.get('is_verified', False)
            followers_count = user.get('followers_count', 0)
            
            # Add to appropriate category
            if is_verified:
                verified_mentions.append(mention)
            elif followers_count > 10000:
                high_follower_mentions.append(mention)
            else:
                regular_mentions.append(mention)
        
        # Display verified mentions first
        if verified_mentions:
            result += "🔵 VERIFIED ACCOUNTS:\n"
            for mention in verified_mentions[:3]:
                user = mention.get('user', {})
                username = user.get('username', 'unknown')
                result += f"  @{username}: {mention.get('text', '')[:100]}"
                if len(mention.get('text', '')) > 100:
                    result += "..."
                result += f" [ID: {mention.get('id', 'unknown')}]\n"
            if len(verified_mentions) > 3:
                result += f"  ... and {len(verified_mentions) - 3} more verified mentions\n"
        
        # Then high-follower mentions
        if high_follower_mentions:
            result += "\n🔝 HIGH FOLLOWER ACCOUNTS:\n"
            for mention in high_follower_mentions[:3]:
                user = mention.get('user', {})
                username = user.get('username', 'unknown')
                followers = user.get('followers_count', 0)
                result += f"  @{username} ({followers:,} followers): {mention.get('text', '')[:100]}"
                if len(mention.get('text', '')) > 100:
                    result += "..."
                result += f" [ID: {mention.get('id', 'unknown')}]\n"
            if len(high_follower_mentions) > 3:
                result += f"  ... and {len(high_follower_mentions) - 3} more high-follower mentions\n"
        
        # Finally regular mentions
        if regular_mentions:
            result += "\n👥 OTHER MENTIONS:\n"
            for mention in regular_mentions[:5]:
                user = mention.get('user', {})
                username = user.get('username', 'unknown')
                result += f"  @{username}: {mention.get('text', '')[:100]}"
                if len(mention.get('text', '')) > 100:
                    result += "..."
                result += f" [ID: {mention.get('id', 'unknown')}]\n"
            if len(regular_mentions) > 5:
                result += f"  ... and {len(regular_mentions) - 5} more mentions\n"
        
        return result
    
    # Implement methods from TwitterToolMixin
    @property
    def client(self) -> Twitter:
        """Get or create Twitter API client with proper authentication."""
        if self._client is None:
            self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
        return self._client
    
    def _format_response(self, response: Any) -> str:
        """Format API response for human-readable output."""
        if response is None:
            return "No response received from Twitter API."
        
        try:
            # For basic success responses
            if isinstance(response, dict):
                if 'errors' in response:
                    errors = response['errors']
                    return f"Error: {json.dumps(errors, indent=2)}"
                
                # Check for tweet ID in response
                if 'id_str' in response:
                    tweet_id = response['id_str']
                    return f"Success! Tweet ID: {tweet_id}"
                
                # For data-oriented responses like mentions
                if 'data' in response:
                    data_count = len(response['data'])
                    return f"Retrieved {data_count} items from Twitter API."
            
            # For list responses like mentions
            if isinstance(response, list):
                count = len(response)
                return f"Retrieved {count} items from Twitter API."
            
            # Default formatting
            return f"Twitter API response: {str(response)[:1000]}..."
            
        except Exception as e:
            logger.error(f"Error formatting response: {str(e)}")
            return f"Error formatting response: {str(e)}"
    
    @retry(
        wait=wait_random_exponential(multiplier=1, min=1, max=60),
        stop=stop_after_attempt(3)
    )
    async def _safe_api_call(self, api_func, *args, **kwargs):
        """
        Make an API call with retry logic for rate limits and transient errors.
        
        Args:
            api_func: The API function to call
            *args: Arguments to pass to the API function
            **kwargs: Keyword arguments to pass to the API function
            
        Returns:
            The response from the API function
        """
        try:
            logger.debug(f"Calling API function {api_func.__name__} with args: {args} and kwargs: {kwargs}")
            response = await api_func(*args, **kwargs)
            
            # Check for rate limit errors in response
            if isinstance(response, dict) and 'errors' in response:
                for error in response['errors']:
                    if error.get('code') == 88:  # Twitter API rate limit code
                        logger.warning(f"Rate limit hit. Retrying {api_func.__name__}...")
                        raise Exception("Rate limit exceeded")
            
            logger.debug(f"API call {api_func.__name__} successful")
            return response
            
        except Exception as e:
            logger.error(f"API call {api_func.__name__} failed: {str(e)}")
            raise


class LikeTweetTool(BaseTool):
    """Tool for liking a tweet."""
    
    name: ClassVar[str] = "like_tweet"
    description: ClassVar[str] = """
    Use this tool to like a tweet on Twitter.
    Requires the tweet ID of the tweet you want to like.
    Useful for showing appreciation for content, engaging with users, or bookmarking tweets.
    """
    args_schema: ClassVar[Type[BaseModel]] = LikeTweetInput
    
    # Add configuration for pydantic v2 compatibility
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")
    
    # Fields for TwitterToolMixin
    auth_token: str = Field(..., description="Twitter API authentication token")
    ct0: Optional[str] = Field(None, description="Twitter API CSRF token")
    config: ToolConfig = Field(default_factory=ToolConfig, description="Tool configuration")
    _client: Optional[Twitter] = None
    
    def _run(
        self, tweet_id: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> str:
        """Synchronous run method - uses asyncio to call async method."""
        logger.info(f"Running like_tweet tool for tweet_id: {tweet_id}")
        return asyncio.run(self._arun(tweet_id=tweet_id, run_manager=None))

    async def _arun(
        self, tweet_id: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> str:
        """Like a tweet."""
        try:
            logger.info(f"Liking tweet with ID: {tweet_id}")
            # Initialize client if needed
            if self._client is None:
                self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
                
            response = await self._safe_api_call(
                self._client.tweet.like_tweet,
                tweet_id=tweet_id
            )
            
            # Log the full response in debug mode
            logger.debug(f"Like tweet response: {json.dumps(response) if response else None}")
            
            # Update the callback manager if provided
            if run_manager:
                await run_manager.on_text("Tweet liked successfully!")
                
            return self._format_response(response)
        except Exception as e:
            logger.error(f"Error liking tweet: {str(e)}")
            return f"Error liking tweet: {str(e)}"
    
    # Implement methods from TwitterToolMixin
    @property
    def client(self) -> Twitter:
        """Get or create Twitter API client with proper authentication."""
        if self._client is None:
            self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
        return self._client
    
    def _format_response(self, response: Any) -> str:
        """Format API response for human-readable output."""
        if response is None:
            return "No response received from Twitter API."
        
        try:
            # For basic success responses
            if isinstance(response, dict):
                if 'errors' in response:
                    errors = response['errors']
                    return f"Error: {json.dumps(errors, indent=2)}"
                
                # Check for tweet ID in response
                if 'id_str' in response:
                    tweet_id = response['id_str']
                    return f"Success! Tweet ID: {tweet_id}"
                
                # For data-oriented responses like mentions
                if 'data' in response:
                    data_count = len(response['data'])
                    return f"Retrieved {data_count} items from Twitter API."
            
            # For list responses like mentions
            if isinstance(response, list):
                count = len(response)
                return f"Retrieved {count} items from Twitter API."
            
            # Default formatting
            return f"Twitter API response: {str(response)[:1000]}..."
            
        except Exception as e:
            logger.error(f"Error formatting response: {str(e)}")
            return f"Error formatting response: {str(e)}"
    
    @retry(
        wait=wait_random_exponential(multiplier=1, min=1, max=60),
        stop=stop_after_attempt(3)
    )
    async def _safe_api_call(self, api_func, *args, **kwargs):
        """
        Make an API call with retry logic for rate limits and transient errors.
        
        Args:
            api_func: The API function to call
            *args: Arguments to pass to the API function
            **kwargs: Keyword arguments to pass to the API function
            
        Returns:
            The response from the API function
        """
        try:
            logger.debug(f"Calling API function {api_func.__name__} with args: {args} and kwargs: {kwargs}")
            response = await api_func(*args, **kwargs)
            
            # Check for rate limit errors in response
            if isinstance(response, dict) and 'errors' in response:
                for error in response['errors']:
                    if error.get('code') == 88:  # Twitter API rate limit code
                        logger.warning(f"Rate limit hit. Retrying {api_func.__name__}...")
                        raise Exception("Rate limit exceeded")
            
            logger.debug(f"API call {api_func.__name__} successful")
            return response
            
        except Exception as e:
            logger.error(f"API call {api_func.__name__} failed: {str(e)}")
            raise


class RetweetTool(BaseTool):
    """Tool for retweeting a tweet."""
    
    name: ClassVar[str] = "retweet"
    description: ClassVar[str] = """
    Use this tool to retweet an existing tweet to your followers.
    Requires the tweet ID of the tweet you want to retweet.
    Useful for amplifying content, sharing valuable information, or participating in campaigns.
    """
    args_schema: ClassVar[Type[BaseModel]] = RetweetInput
    
    # Add configuration for pydantic v2 compatibility
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")
    
    # Fields for TwitterToolMixin
    auth_token: str = Field(..., description="Twitter API authentication token")
    ct0: Optional[str] = Field(None, description="Twitter API CSRF token")
    config: ToolConfig = Field(default_factory=ToolConfig, description="Tool configuration")
    _client: Optional[Twitter] = None
    
    def _run(
        self, tweet_id: str, run_manager: Optional[CallbackManagerForToolRun] = None
    ) -> str:
        """Synchronous run method - uses asyncio to call async method."""
        logger.info(f"Running retweet tool for tweet_id: {tweet_id}")
        return asyncio.run(self._arun(tweet_id=tweet_id, run_manager=None))

    async def _arun(
        self, tweet_id: str, run_manager: Optional[AsyncCallbackManagerForToolRun] = None
    ) -> str:
        """Retweet a tweet."""
        try:
            logger.info(f"Retweeting tweet with ID: {tweet_id}")
            # Initialize client if needed
            if self._client is None:
                self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
                
            response = await self._safe_api_call(
                self._client.tweet.retweet,
                tweet_id=tweet_id
            )
            
            # Log the full response in debug mode
            logger.debug(f"Retweet response: {json.dumps(response) if response else None}")
            
            # Update the callback manager if provided
            if run_manager:
                await run_manager.on_text("Tweet retweeted successfully!")
                
            return self._format_response(response)
        except Exception as e:
            logger.error(f"Error retweeting: {str(e)}")
            return f"Error retweeting: {str(e)}"
    
    # Implement methods from TwitterToolMixin
    @property
    def client(self) -> Twitter:
        """Get or create Twitter API client with proper authentication."""
        if self._client is None:
            self._client = Twitter(auth_token=self.auth_token, ct0=self.ct0)
        return self._client
    
    def _format_response(self, response: Any) -> str:
        """Format API response for human-readable output."""
        if response is None:
            return "No response received from Twitter API."
        
        try:
            # For basic success responses
            if isinstance(response, dict):
                if 'errors' in response:
                    errors = response['errors']
                    return f"Error: {json.dumps(errors, indent=2)}"
                
                # Check for tweet ID in response
                if 'id_str' in response:
                    tweet_id = response['id_str']
                    return f"Success! Tweet ID: {tweet_id}"
                
                # For data-oriented responses like mentions
                if 'data' in response:
                    data_count = len(response['data'])
                    return f"Retrieved {data_count} items from Twitter API."
            
            # For list responses like mentions
            if isinstance(response, list):
                count = len(response)
                return f"Retrieved {count} items from Twitter API."
            
            # Default formatting
            return f"Twitter API response: {str(response)[:1000]}..."
            
        except Exception as e:
            logger.error(f"Error formatting response: {str(e)}")
            return f"Error formatting response: {str(e)}"
    
    @retry(
        wait=wait_random_exponential(multiplier=1, min=1, max=60),
        stop=stop_after_attempt(3)
    )
    async def _safe_api_call(self, api_func, *args, **kwargs):
        """
        Make an API call with retry logic for rate limits and transient errors.
        
        Args:
            api_func: The API function to call
            *args: Arguments to pass to the API function
            **kwargs: Keyword arguments to pass to the API function
            
        Returns:
            The response from the API function
        """
        try:
            logger.debug(f"Calling API function {api_func.__name__} with args: {args} and kwargs: {kwargs}")
            response = await api_func(*args, **kwargs)
            
            # Check for rate limit errors in response
            if isinstance(response, dict) and 'errors' in response:
                for error in response['errors']:
                    if error.get('code') == 88:  # Twitter API rate limit code
                        logger.warning(f"Rate limit hit. Retrying {api_func.__name__}...")
                        raise Exception("Rate limit exceeded")
            
            logger.debug(f"API call {api_func.__name__} successful")
            return response
            
        except Exception as e:
            logger.error(f"API call {api_func.__name__} failed: {str(e)}")
            raise


def get_twitter_tools(
    auth_token: str, 
    ct0: Optional[str] = None, 
    config: Optional[ToolConfig] = None,
    include: Optional[List[str]] = None
) -> List[BaseTool]:
    """
    Get all Twitter tools with authentication.
    
    Args:
        auth_token (str): Twitter authentication token
        ct0 (Optional[str]): Twitter CSRF token. Defaults to None.
        config (Optional[ToolConfig]): Configuration for all tools. Defaults to None.
        include (Optional[List[str]]): List of tool names to include. If None, all tools are included.
            Valid names are: "post_tweet", "reply_to_tweet", "fetch_mentions", "like_tweet", "retweet"
        
    Returns:
        List[BaseTool]: List of Twitter tools
    """
    # Create the configuration object if not provided
    tool_config = config or ToolConfig()
    
    # Define all available tools
    all_tools = {
        "post_tweet": PostTweetTool(auth_token=auth_token, ct0=ct0, config=tool_config),
        "reply_to_tweet": ReplyToTweetTool(auth_token=auth_token, ct0=ct0, config=tool_config),
        "fetch_mentions": FetchMentionsTool(auth_token=auth_token, ct0=ct0, config=tool_config),
        "like_tweet": LikeTweetTool(auth_token=auth_token, ct0=ct0, config=tool_config),
        "retweet": RetweetTool(auth_token=auth_token, ct0=ct0, config=tool_config)
    }
    
    # Filter tools based on include parameter
    if include is not None:
        tools = [all_tools[name] for name in include if name in all_tools]
        logger.info(f"Returning filtered set of {len(tools)} Twitter tools: {include}")
    else:
        tools = list(all_tools.values())
        logger.info(f"Returning all {len(tools)} Twitter tools")
        
    return tools


# For testing purposes
if __name__ == "__main__":
    import sys
    logging.basicConfig(level=logging.DEBUG, 
                        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                        stream=sys.stdout)
    logger.info("Twitter LangChain tools module loaded")
```

### twitter_api/post_all_accounts.py

```python
"""
Post one test tweet from each configured account with rate limiting.
Run from social_ops: py -m twitter_api.post_all_accounts
"""
import asyncio
import os
import sys
from datetime import datetime

# Seconds to wait between each account's post to avoid rate limits
RATE_LIMIT_SECONDS = 45


def _load_dotenv() -> None:
    cwd = os.path.abspath(os.getcwd())
    for path in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
            return


# One proxy for all: set GANCLAW_X_PROXY_URL in .env (optional)
PROXY_URL_ENV = "GANCLAW_X_PROXY_URL"

# (label, auth_env, ct0_env) for each account
ACCOUNTS = [
    ("primary", "GANCLAW_X_PRIMARY_AUTH_TOKEN", "GANCLAW_X_PRIMARY_CT0"),
    ("pixelagents_app", "GANCLAW_X_PIXELAGENTS_APP_AUTH_TOKEN", "GANCLAW_X_PIXELAGENTS_APP_CT0"),
    ("alien_pxlagents", "GANCLAW_X_ALIEN_PXLAGENTS_AUTH_TOKEN", "GANCLAW_X_ALIEN_PXLAGENTS_CT0"),
    ("piclaw_pxlagent", "GANCLAW_X_PICLAW_PXLAGENT_AUTH_TOKEN", "GANCLAW_X_PICLAW_PXLAGENT_CT0"),
]


async def _post_one(label: str, auth: str, ct0: str, proxy_url: str = ""):
    from .core.client import TwitterAPIClient
    from .api.tweet import TweetAPI

    if not auth or not ct0:
        return (label, False, "missing auth or ct0 in env")
    try:
        client = TwitterAPIClient(auth, ct0=ct0, proxy_url=proxy_url or None)
        tweet_api = TweetAPI(client)
        text = f"Test post from @{label} — {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}"
        result = await tweet_api.create_tweet(text)
        if not result:
            return (label, False, "empty response")
        data = result.get("data", {}) or {}
        ct = data.get("create_tweet") or {}
        tweet_results = ct.get("tweet_results") or ct.get("CreateTweet", {}).get("tweet_results")
        if tweet_results:
            return (label, True, "posted")
        errs = result.get("errors", []) or ct.get("errors", [])
        if errs:
            e = errs[0]
            msg = e.get("message") or e.get("extensions", {}).get("message") or str(e)
            return (label, False, msg)
        import json
        raw = json.dumps(result, default=str)[:400]
        return (label, False, "no tweet in response: " + raw)
    except Exception as e:
        return (label, False, str(e))


async def main() -> None:
    _load_dotenv()
    print("Posting one test tweet per account with", RATE_LIMIT_SECONDS, "s delay between posts.\n")
    proxy_url = (os.environ.get(PROXY_URL_ENV, "").strip() or None)
    for i, (label, auth_env, ct0_env) in enumerate(ACCOUNTS):
        auth = os.environ.get(auth_env, "").strip()
        ct0 = os.environ.get(ct0_env, "").strip()
        status, ok, detail = await _post_one(label, auth, ct0, proxy_url or "")
        sym = "OK" if ok else "FAIL"
        print(f"  [{sym}] {status}: {detail}")
        if i < len(ACCOUNTS) - 1:
            print(f"  Waiting {RATE_LIMIT_SECONDS}s before next account...")
            await asyncio.sleep(RATE_LIMIT_SECONDS)
    print("\nDone.")


if __name__ == "__main__":
    asyncio.run(main())
```

### twitter_api/post_tweet.py

```python
"""
Post a single tweet from a chosen account.
Usage (from social_ops): py -m twitter_api.post_tweet <account> <tweet_text>
Example: py -m twitter_api.post_tweet alien_pxlagents "Hello from Sentinel"
Twitter limit: 280 characters.
"""
import asyncio
import os
import sys

# One proxy for all accounts (optional): set GANCLAW_X_PROXY_URL in .env
PROXY_URL_ENV = "GANCLAW_X_PROXY_URL"

# (auth_env, ct0_env)
ACCOUNTS = {
    "primary": ("GANCLAW_X_PRIMARY_AUTH_TOKEN", "GANCLAW_X_PRIMARY_CT0"),
    "pixelagents_app": ("GANCLAW_X_PIXELAGENTS_APP_AUTH_TOKEN", "GANCLAW_X_PIXELAGENTS_APP_CT0"),
    "alien_pxlagents": ("GANCLAW_X_ALIEN_PXLAGENTS_AUTH_TOKEN", "GANCLAW_X_ALIEN_PXLAGENTS_CT0"),
    "piclaw_pxlagent": ("GANCLAW_X_PICLAW_PXLAGENT_AUTH_TOKEN", "GANCLAW_X_PICLAW_PXLAGENT_CT0"),
}


def _load_dotenv() -> None:
    cwd = os.path.abspath(os.getcwd())
    for path in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
            return


async def post_tweet(account: str, text: str) -> tuple[bool, str]:
    row = ACCOUNTS.get(account)
    if not row:
        return False, f"Unknown account: {account}. Use one of: {list(ACCOUNTS)}"
    auth_env, ct0_env = row[0], row[1]
    auth = os.environ.get(auth_env, "").strip()
    ct0 = os.environ.get(ct0_env, "").strip()
    if not auth or not ct0:
        return False, f"Missing {auth_env} or {ct0_env} in .env"
    proxy_url = (os.environ.get(PROXY_URL_ENV, "").strip() or None)
    if proxy_url:
        print(f"(Using proxy: {PROXY_URL_ENV})")
    else:
        print("(No proxy set — if you get (226), set GANCLAW_X_PROXY_URL in .env)")
    from .core.client import TwitterAPIClient
    from .api.tweet import TweetAPI
    try:
        client = TwitterAPIClient(auth, ct0=ct0, proxy_url=proxy_url or None)
        api = TweetAPI(client)
        result = await api.create_tweet(text)
        if not result:
            return False, "Empty response"
        data = result.get("data", {}) or {}
        ct = data.get("create_tweet") or {}
        tweet_results = ct.get("tweet_results") or ct.get("CreateTweet", {}).get("tweet_results")
        if tweet_results:
            return True, "Posted"
        errs = result.get("errors", []) or ct.get("errors", [])
        if errs:
            e = errs[0]
            msg = e.get("message") or (e.get("extensions") or {}).get("message") or str(e)
            if "226" in msg or "automated" in msg.lower():
                msg += " — Try setting GANCLAW_X_PROXY_URL in .env (same network as account)."
            return False, msg
        import json
        return False, "No tweet in response: " + json.dumps(result, default=str)[:300]
    except Exception as e:
        return False, str(e)


def main() -> None:
    _load_dotenv()
    if len(sys.argv) < 3:
        print("Usage: py -m twitter_api.post_tweet <account> <tweet_text>")
        print("Accounts:", list(ACCOUNTS))
        sys.exit(1)
    account = sys.argv[1].strip().lower()
    text = " ".join(sys.argv[2:]).strip()
    if not text:
        print("Tweet text is empty.")
        sys.exit(1)
    ok, msg = asyncio.run(post_tweet(account, text))
    if ok:
        print("OK:", msg)
    else:
        print("FAIL:", msg)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### twitter_api/requirements.txt

```text
aiohttp>=3.7.4
tenacity>=8.0.1
python-dateutil>=2.8.2
aiofiles>=0.8.0
twitter-text-python>=1.1.1
```

### twitter_api/run_all_readonly_tests.py

```python
"""
Run all read-only Twitter API actions with rate limiting.
Write/destructive actions are skipped (listed at end).
Run from social_ops: py -m twitter_api.run_all_readonly_tests
"""
import asyncio
import os
import sys
from typing import Any, Callable, Coroutine, Dict, List, Optional, Tuple

# Rate limit: seconds between requests to avoid hitting Twitter limits
RATE_LIMIT_SECONDS = 2.5

# Test fixtures (read-only targets)
TEST_SCREEN_NAME = "pixelagents_app"
TEST_USER_ID = "2017188256090112000"  # pixelagents_app rest_id
TEST_USERNAME_CHECK = "this_username_probably_not_taken_xyz_123"


def _load_dotenv() -> None:
    cwd = os.path.abspath(os.getcwd())
    for path in [os.path.join(cwd, ".env"), os.path.join(cwd, "social_ops", ".env")]:
        if os.path.isfile(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        os.environ.setdefault(k.strip(), v.strip())
            return


def _summarize(data: Any, max_len: int = 80) -> str:
    if data is None:
        return "null"
    if isinstance(data, dict):
        keys = list(data.keys())[:5]
        return "{" + ", ".join(str(k) for k in keys) + ("..." if len(data) > 5 else "") + "}"
    if isinstance(data, list):
        return f"[{len(data)} items]"
    s = str(data)
    return s[:max_len] + "..." if len(s) > max_len else s


async def _run_one(
    name: str,
    coro: Callable[[], Coroutine[Any, Any, Any]],
    delay_after: float,
) -> Tuple[str, str, Optional[str]]:
    """Run one action; return (name, status, detail)."""
    try:
        result = await coro()
        await asyncio.sleep(delay_after)
        if result is None:
            return (name, "OK", "no data")
        return (name, "OK", _summarize(result))
    except Exception as e:
        await asyncio.sleep(delay_after)
        return (name, "FAIL", str(e))


async def _run_all(tw: Any) -> None:
    # Build list: (section, action_name, coroutine)
    tasks: List[Tuple[str, str, Callable[[], Coroutine[Any, Any, Any]]]] = []

    # Client-level
    tasks.append(("Client", "fetch_csrf_token", lambda: tw.fetch_csrf_token()))

    # Tweet API (read-only)
    tasks.append((
        "Tweet",
        "get_home_timeline",
        lambda: tw.tweet.get_home_timeline(count=5, include_promoted_content=False),
    ))

    # User API
    tasks.append((
        "User",
        "get_user_by_screen_name",
        lambda: tw.user.get_user_by_screen_name(TEST_SCREEN_NAME),
    ))
    tasks.append((
        "User",
        "get_user_id_by_screen_name",
        lambda: tw.user.get_user_id_by_screen_name(TEST_SCREEN_NAME),
    ))
    tasks.append((
        "User",
        "get_user_by_id",
        lambda: tw.user.get_user_by_id(TEST_USER_ID),
    ))
    tasks.append((
        "User",
        "check_username_availability",
        lambda: tw.user.check_username_availability(TEST_USERNAME_CHECK),
    ))
    tasks.append((
        "User",
        "fetch_user_info(screen_name)",
        lambda: tw.user.fetch_user_info(screen_name=TEST_SCREEN_NAME),
    ))
    tasks.append((
        "User",
        "fetch_user_id",
        lambda: tw.user.fetch_user_id(TEST_SCREEN_NAME),
    ))
    tasks.append((
        "User",
        "get_notifications",
        lambda: tw.user.get_notifications(),
    ))
    tasks.append((
        "User",
        "get_user_tweets",
        lambda: tw.user.get_user_tweets(TEST_USER_ID, count=5),
    ))
    tasks.append((
        "User",
        "get_user_tweets_and_replies",
        lambda: tw.user.get_user_tweets_and_replies(TEST_USER_ID, count=5),
    ))
    tasks.append((
        "User",
        "get_user_media_tweets",
        lambda: tw.user.get_user_media_tweets(TEST_USER_ID, count=5),
    ))
    tasks.append((
        "User",
        "get_user_followings",
        lambda: tw.user.get_user_followings(TEST_USER_ID, count=5),
    ))

    # Subscription API
    tasks.append((
        "Subscription",
        "verify_subscription",
        lambda: tw.subscription.verify_subscription(),
    ))

    # Timeline Service (read-only)
    tasks.append((
        "Timeline",
        "get_home_timeline_data",
        lambda: tw.timeline.get_home_timeline_data(count=5),
    ))

    # Run with rate limiting
    results: List[Tuple[str, str, str, Optional[str]]] = []
    for section, action_name, coro_fn in tasks:
        name = f"{section}.{action_name}"
        _, status, detail = await _run_one(name, coro_fn, RATE_LIMIT_SECONDS)
        results.append((section, action_name, status, detail))

    # Print report
    print("\n" + "=" * 60)
    print("READ-ONLY ACTIONS TEST REPORT")
    print("=" * 60)
    for section, action_name, status, detail in results:
        sym = "OK" if status == "OK" else "FAIL"
        line = f"  [{sym}] {section}.{action_name}"
        if detail and detail != "no data":
            line += f"  -> {detail}"
        print(line)
    ok_count = sum(1 for r in results if r[2] == "OK")
    fail_count = sum(1 for r in results if r[2] == "FAIL")
    print("=" * 60)
    print(f"  Passed: {ok_count}  Failed: {fail_count}  Total: {len(results)}")
    print("=" * 60)

    # Skipped (write) actions
    skipped = [
        "Tweet: create_tweet, delete_tweet, like_tweet, unlike_tweet, retweet, unretweet, reply, quote_tweet, mass_tweet",
        "User: (all read-only exercised)",
        "Direct Message: send_dm, send_dm_to_multiple, send_dm_by_screen_name, send_dm_with_memory",
        "Relationship: follow_user, unfollow_user, block_user, unblock_user, follow_by_screen_name, unfollow_by_screen_name, block_by_screen_name, unblock_by_screen_name",
        "Profile: update_profile_*, update_profile_photo, update_profile_banner, change_username, change_password, delete_phone",
        "Subscription: create_subscription",
    ]
    print("\nSkipped (write/destructive):")
    for s in skipped:
        print(f"  {s}")
    print()


async def main() -> None:
    _load_dotenv()
    auth = os.environ.get("GANCLAW_X_PRIMARY_AUTH_TOKEN") or os.environ.get("PICLAW_TWITTER_AUTH_TOKEN") or ""
    ct0 = os.environ.get("GANCLAW_X_PRIMARY_CT0") or os.environ.get("PICLAW_TWITTER_CT0") or ""
    if not auth or not ct0:
        print("Set GANCLAW_X_PRIMARY_AUTH_TOKEN and GANCLAW_X_PRIMARY_CT0 (e.g. in .env)")
        sys.exit(1)

    from .twitter import Twitter
    tw = Twitter(auth, ct0=ct0)
    await _run_all(tw)


if __name__ == "__main__":
    asyncio.run(main())
```

### twitter_api/tests/test_langchain_tools.py

```python
"""
Unit tests for the Twitter API LangChain tool wrappers.
"""

import pytest
import asyncio
import json
import sys
import os
from unittest.mock import patch, MagicMock, AsyncMock

# Add the parent directory to the path so we can import the twitter_api module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Import the tools being tested
from twitter_api.langchain_tools import (
    PostTweetTool, 
    ReplyToTweetTool,
    FetchMentionsTool,
    LikeTweetTool,
    RetweetTool,
    get_twitter_tools,
    ToolConfig
)

# Mock response data for tests
MOCK_TWEET_RESPONSE = {
    "id_str": "1234567890",
    "text": "This is a test tweet",
    "created_at": "Fri May 09 12:00:00 +0000 2025"
}

MOCK_MENTIONS_RESPONSE = [
    {
        "id": "1234567891",
        "text": "Hey @testuser, can you help me with something?",
        "user": {
            "username": "user1",
            "display_name": "User One",
            "is_verified": True,
            "followers_count": 5000
        }
    },
    {
        "id": "1234567892",
        "text": "Great article @testuser!",
        "user": {
            "username": "user2",
            "display_name": "User Two", 
            "is_verified": False,
            "followers_count": 20000
        }
    }
]

@pytest.fixture
def mock_twitter_client():
    """Fixture to create a mock Twitter client."""
    with patch('twitter_api.langchain_tools.Twitter') as mock_client:
        # Set up the mock tweet API methods
        mock_client.return_value.tweet = MagicMock()
        mock_client.return_value.tweet.create_tweet = AsyncMock(return_value=MOCK_TWEET_RESPONSE)
        mock_client.return_value.tweet.reply = AsyncMock(return_value=MOCK_TWEET_RESPONSE)
        mock_client.return_value.tweet.like_tweet = AsyncMock(return_value={"status": "ok"})
        mock_client.return_value.tweet.retweet = AsyncMock(return_value={"status": "ok"})
        
        # Set up the mock timeline service
        mock_client.return_value.timeline = MagicMock()
        mock_client.return_value.timeline.get_home_timeline_data = AsyncMock(return_value=MOCK_MENTIONS_RESPONSE)
        
        yield mock_client


class TestPostTweetTool:
    """Tests for the PostTweetTool."""
    
    def test_initialization(self):
        """Test that the tool initializes correctly."""
        tool = PostTweetTool(auth_token="test_token", ct0="test_ct0")
        assert tool.name == "post_tweet"
        assert "post a new tweet" in tool.description.lower()
    
    @pytest.mark.asyncio
    async def test_post_tweet_success(self, mock_twitter_client):
        """Test successful tweet posting."""
        tool = PostTweetTool(auth_token="test_token", ct0="test_ct0")
        result = await tool._arun(tweet_text="Hello, Twitter!")
        
        # Verify the API was called correctly
        mock_twitter_client.return_value.tweet.create_tweet.assert_called_once_with(
            tweet_text="Hello, Twitter!"
        )
        
        # Verify the result contains the tweet ID
        assert "1234567890" in result
    
    @pytest.mark.asyncio
    async def test_post_tweet_error(self, mock_twitter_client):
        """Test error handling in tweet posting."""
        # Set up the mock to raise an exception
        mock_twitter_client.return_value.tweet.create_tweet.side_effect = Exception("API error")
        
        tool = PostTweetTool(auth_token="test_token", ct0="test_ct0")
        result = await tool._arun(tweet_text="Hello, Twitter!")
        
        # Verify the error is returned in the result
        assert "Error posting tweet" in result


class TestReplyToTweetTool:
    """Tests for the ReplyToTweetTool."""
    
    def test_initialization(self):
        """Test that the tool initializes correctly."""
        tool = ReplyToTweetTool(auth_token="test_token", ct0="test_ct0")
        assert tool.name == "reply_to_tweet"
        assert "reply to an existing tweet" in tool.description.lower()
    
    @pytest.mark.asyncio
    async def test_reply_tweet_success(self, mock_twitter_client):
        """Test successful tweet reply."""
        tool = ReplyToTweetTool(auth_token="test_token", ct0="test_ct0")
        result = await tool._arun(tweet_id="1234567890", reply_text="This is a reply")
        
        # Verify the API was called correctly
        mock_twitter_client.return_value.tweet.reply.assert_called_once_with(
            tweet_id="1234567890", 
            reply_text="This is a reply"
        )
        
        # Verify the result contains the tweet ID
        assert "1234567890" in result


class TestFetchMentionsTool:
    """Tests for the FetchMentionsTool."""
    
    def test_initialization(self):
        """Test that the tool initializes correctly."""
        tool = FetchMentionsTool(auth_token="test_token", ct0="test_ct0")
        assert tool.name == "fetch_mentions"
        assert "mentions" in tool.description.lower()
    
    @pytest.mark.asyncio
    async def test_fetch_mentions_success(self, mock_twitter_client):
        """Test successful mentions fetching."""
        tool = FetchMentionsTool(auth_token="test_token", ct0="test_ct0")
        result = await tool._arun(count=10)
        
        # Verify the API was called correctly
        mock_twitter_client.return_value.timeline.get_home_timeline_data.assert_called_once_with(
            count=10
        )
        
        # Verify the result contains expected user info
        assert "user1" in result
        assert "user2" in result
        assert "VERIFIED ACCOUNTS" in result
        assert "HIGH FOLLOWER ACCOUNTS" in result
    
    @pytest.mark.asyncio
    async def test_format_mentions_data(self):
        """Test the formatting of mentions data."""
        tool = FetchMentionsTool(auth_token="test_token", ct0="test_ct0")
        result = tool._format_mentions_data(MOCK_MENTIONS_RESPONSE)
        
        # Check for expected formatting markers
        assert "Retrieved 2 mentions" in result
        assert "VERIFIED ACCOUNTS" in result
        assert "HIGH FOLLOWER ACCOUNTS" in result


class TestLikeTweetTool:
    """Tests for the LikeTweetTool."""
    
    def test_initialization(self):
        """Test that the tool initializes correctly."""
        tool = LikeTweetTool(auth_token="test_token", ct0="test_ct0")
        assert tool.name == "like_tweet"
        assert "like a tweet" in tool.description.lower()
    
    @pytest.mark.asyncio
    async def test_like_tweet_success(self, mock_twitter_client):
        """Test successful tweet liking."""
        tool = LikeTweetTool(auth_token="test_token", ct0="test_ct0")
        result = await tool._arun(tweet_id="1234567890")
        
        # Verify the API was called correctly
        mock_twitter_client.return_value.tweet.like_tweet.assert_called_once_with(
            tweet_id="1234567890"
        )
        
        # Verify the result indicates success
        assert "API response" in result


class TestRetweetTool:
    """Tests for the RetweetTool."""
    
    def test_initialization(self):
        """Test that the tool initializes correctly."""
        tool = RetweetTool(auth_token="test_token", ct0="test_ct0")
        assert tool.name == "retweet"
        assert "retweet" in tool.description.lower()
    
    @pytest.mark.asyncio
    async def test_retweet_success(self, mock_twitter_client):
        """Test successful retweeting."""
        tool = RetweetTool(auth_token="test_token", ct0="test_ct0")
        result = await tool._arun(tweet_id="1234567890")
        
        # Verify the API was called correctly
        mock_twitter_client.return_value.tweet.retweet.assert_called_once_with(
            tweet_id="1234567890"
        )
        
        # Verify the result indicates success
        assert "API response" in result


class TestToolGeneration:
    """Tests for the get_twitter_tools function."""
    
    def test_get_all_tools(self):
        """Test getting all tools."""
        tools = get_twitter_tools(auth_token="test_token", ct0="test_ct0")
        assert len(tools) == 5
        assert any(tool.name == "post_tweet" for tool in tools)
        assert any(tool.name == "reply_to_tweet" for tool in tools)
        assert any(tool.name == "fetch_mentions" for tool in tools)
        assert any(tool.name == "like_tweet" for tool in tools)
        assert any(tool.name == "retweet" for tool in tools)
    
    def test_get_filtered_tools(self):
        """Test getting a filtered set of tools."""
        tools = get_twitter_tools(
            auth_token="test_token", 
            ct0="test_ct0",
            include=["post_tweet", "reply_to_tweet"]
        )
        
        assert len(tools) == 2
        assert any(tool.name == "post_tweet" for tool in tools)
        assert any(tool.name == "reply_to_tweet" for tool in tools)
        assert not any(tool.name == "fetch_mentions" for tool in tools)
    
    def test_tool_config_applied(self):
        """Test that tool configuration is applied."""
        config = ToolConfig(debug_mode=True, max_retries=5)
        tools = get_twitter_tools(
            auth_token="test_token", 
            ct0="test_ct0",
            config=config
        )
        
        # Check that the config was applied to all tools
        for tool in tools:
            assert tool.config.debug_mode is True
            assert tool.config.max_retries == 5
```

### twitter_api/twitter.py

```python
from typing import Optional

from .core.client import TwitterAPIClient
from .api.tweet import TweetAPI
from .api.user import UserAPI
from .api.profile import ProfileAPI
from .api.relationship import RelationshipAPI
from .api.subscription import SubscriptionAPI
from .api.direct_message import DirectMessageAPI
from .api.timeline_service import TimelineService

class Twitter:
    """
    Main Twitter API client that combines all API modules.
    """
    
    def __init__(self, auth_token: str, ct0: Optional[str] = None):
        """
        Initialize the Twitter API client.
        
        Args:
            auth_token (str): Authentication token
            ct0 (Optional[str], optional): CSRF token. Defaults to None.
        """
        self.auth_token = auth_token
        self.ct0 = ct0
        self.client = TwitterAPIClient(auth_token, ct0)
        
        # Initialize API modules
        self.tweet = TweetAPI(self.client)
        self.user = UserAPI(self.client)
        self.profile = ProfileAPI(auth_token, ct0)
        self.relationship = RelationshipAPI(self.client)
        self.subscription = SubscriptionAPI(self.client)
        self.direct_message = DirectMessageAPI(self.client)
        
        # Initialize service modules
        self.timeline = TimelineService(self.tweet)
    
    async def fetch_csrf_token(self) -> Optional[str]:
        """
        Fetch a new CSRF token.
        
        Returns:
            Optional[str]: New CSRF token
        """
        return await self.client.fetch_csrf_token() 
```

### twitter_api/twitter_check.py

```python
#!/usr/bin/env python3
"""
Read-only Twitter session verification for Piclaw.
Uses twitter_api in the same extension folder (piclaw_runtime/extensions/twitter_api).
Outputs JSON to stdout only. No credentials printed.
"""
import asyncio
import json
import os
import sys

# This script lives in extensions/twitter_api/; add parent so "from twitter_api.X" works
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
EXTENSIONS_ROOT = os.path.dirname(SCRIPT_DIR)
if EXTENSIONS_ROOT not in sys.path:
    sys.path.insert(0, EXTENSIONS_ROOT)


def extract_user_from_response(data):
    """Extract screen_name and followers_count from GraphQL user response."""
    if not data or not isinstance(data, dict):
        return None, None
    result = None
    if "data" in data:
        d = data["data"]
        if "user" in d and "result" in d["user"]:
            result = d["user"]["result"]
        elif "user_result_by_screen_name" in d and "result" in d["user_result_by_screen_name"]:
            result = d["user_result_by_screen_name"]["result"]
    if not result or not isinstance(result, dict):
        return None, None
    legacy = result.get("legacy")
    if not legacy:
        return None, 0
    return legacy.get("screen_name"), legacy.get("followers_count", 0)


async def main():
    auth_token = (os.environ.get("PICLAW_TWITTER_AUTH_TOKEN") or "").strip()
    ct0 = (os.environ.get("PICLAW_TWITTER_CT0") or "").strip()
    screen_name = (os.environ.get("PICLAW_TWITTER_SCREEN_NAME") or "").strip()

    if not auth_token or not ct0:
        print(json.dumps({"ok": False, "reason": "missing_config"}))
        return
    if not screen_name:
        print(json.dumps({"ok": False, "reason": "missing_screen_name"}))
        return

    try:
        from twitter_api.twitter import Twitter
    except ImportError as e:
        print(json.dumps({"ok": False, "reason": f"import_error:{e!s}"}))
        return

    try:
        client = Twitter(auth_token, ct0)
        raw = await client.user.fetch_user_info(screen_name=screen_name)
        if not raw:
            print(json.dumps({"ok": False, "reason": "no_response"}))
            return
        sn, followers = extract_user_from_response(raw)
        if sn is None and followers is None:
            print(json.dumps({"ok": False, "reason": "parse_error"}))
            return
        out = {
            "ok": True,
            "screen_name": sn or screen_name,
            "followers": followers if isinstance(followers, int) else 0,
        }
        print(json.dumps(out))
    except Exception as e:
        print(json.dumps({"ok": False, "reason": str(e).replace('"', "'")[:200]}))


if __name__ == "__main__":
    asyncio.run(main())
```

### twitter_api/utils/__init__.py

```python
"""
Utility functions and constants for the Twitter API client.
"""

from .constants import PROFILE_HEADERS, Endpoints, GraphQLQueries, COMMON_FEATURES, TWEET_FEATURES
from .helpers import (
    load_tokens, save_results, read_image_as_base64, create_form_data,
    create_graphql_payload, parse_user_id_from_response, format_error_message,
    run_concurrent_tasks
) 
```

### twitter_api/utils/constants.py

```python
# Twitter API constants and default headers

# Default headers for Twitter API requests (match browser to reduce automation detection)
PROFILE_HEADERS = {
    'authority': 'x.com',
    'accept': '*/*',
    'accept-encoding': 'gzip, deflate, br, zstd',
    'accept-language': 'en-DE,en;q=0.9,de-DE;q=0.8,de;q=0.7,en-GB;q=0.6,en-US;q=0.5',
    'authorization': 'Bearer AAAAAAAAAAAAAAAAAAAAANRILgAAAAAAnNwIzUejRCOuH5E6I8xnZz4puTs%3D1Zv7ttfk8LF81IUq16cHjhLTvJu4FA33AGWWjCpTnA',
    'content-type': 'application/json',
    'origin': 'https://x.com',
    'referer': 'https://x.com/compose/post',
    'sec-ch-ua': '"Not:A-Brand";v="99", "Google Chrome";v="145", "Chromium";v="145"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36',
    'x-twitter-active-user': 'yes',
    'x-twitter-auth-type': 'OAuth2Session',
    'x-twitter-client-language': 'en',
}

# Base URLs
BASE_URL = 'https://x.com'
API_V1_1 = f'{BASE_URL}/i/api/1.1'
API_V2 = f'{BASE_URL}/i/api/2'
API_GRAPHQL = f'{BASE_URL}/i/api/graphql'
UPLOAD_URL = 'https://upload.twitter.com/i/media/upload.json'

# Tweet URLs
TWEET_URL_WITH_USERNAME = f'{BASE_URL}/{{username}}/status/{{tweet_id}}'
TWEET_URL_WITHOUT_USERNAME = f'{BASE_URL}/i/status/{{tweet_id}}'

# GraphQL Query IDs
class GraphQLQueries:
    CREATE_TWEET = 'nk8sb5Uu0l6zePyGJI_uYQ'  # CreateTweet (from browser)
    DELETE_TWEET = 'VaenaVgh5q5ih7kvyVjgtg'
    LIKE_TWEET = 'lI07N6Otwv1PhnEgXILM7A'
    UNLIKE_TWEET = 'ZYKSe-w7KEslx3JhSIk5LA'
    RETWEET = 'ojPdsZsimiJrUGLR1sjUtA'
    UNRETWEET = 'iQtK4dl5hBmXewYZuEOKVw'
    REPLY = 'zIdRTsSqcD6R5uMtm_N0pw'
    QUOTE = 'UYy4T67XpYXgWKOafKXB_A'
    USER_BY_SCREEN_NAME = 'sLVLhk0bGj3MVFEKTdax1w'
    USER_BY_REST_ID = 't-BhnOrfR-Pjd2Lry6Gjug'  # UserByRestId
    USER_TWEETS = 'Yy5-VUhicYcDOv-9rHH0YA'
    USER_TWEETS_AND_REPLIES = 'j1YMo3_NlWIKf90W8bY5Lw'
    CREATE_DM = 'Zrnh_0gKnvG5J4xfIk5FRA'
    USER_MEDIA = 'o_6BmCDsN8-T9gzgOS1vxg'
    USER_LIKES = 'JQPMpwZZZWGzgKvYdJMDjA'
    TWEET_DETAIL = 'YCNdW_ZytXfV9YR3cJK9kw'  # TweetDetail (GET, query params)
    FOLLOWERS = 'Zrj9A3nNbQngtGNnGbvDKA'
    FOLLOWING = 'BKBmHL5327XHMHl3R-DKhg'
    SEARCH = 'NA567V_8AFwu0cZEkAAKcw'
    HOME_TIMELINE = 'BKPIhjmhqGsoPsQwfKrXew'

# API Endpoints
class Endpoints:
    """Twitter API endpoints"""
    BASE_URL = "https://x.com"  # Changed back to x.com from api.twitter.com
    API_V1_1 = f"{BASE_URL}/i/api/1.1"
    API_V2 = f"{BASE_URL}/i/api/2"
    API_GRAPHQL = f"{BASE_URL}/i/api/graphql"  # Changed back to x.com from api.twitter.com
    
    # User endpoints
    VERIFY_CREDENTIALS = f"{API_V1_1}/account/update_profile.json"
    USER_BY_SCREEN_NAME = f"{API_GRAPHQL}/{GraphQLQueries.USER_BY_SCREEN_NAME}"
    USER_BY_REST_ID = f"{API_GRAPHQL}/{GraphQLQueries.USER_BY_REST_ID}"
    USER_TWEETS = f"{API_GRAPHQL}/{GraphQLQueries.USER_TWEETS}"  # Will append /UserTweets in the method
    USER_TWEETS_AND_REPLIES = f"{API_GRAPHQL}/{GraphQLQueries.USER_TWEETS_AND_REPLIES}"  # Will append /UserTweetsAndReplies in the method
    USER_MEDIA = f"{API_GRAPHQL}/{GraphQLQueries.USER_MEDIA}"  # Will append /UserMedia in the method
    
    # Tweet URLs
    TWEET_URL_WITH_USERNAME = f'{BASE_URL}/{{username}}/status/{{tweet_id}}'
    TWEET_URL_WITHOUT_USERNAME = f'{BASE_URL}/i/status/{{tweet_id}}'
    
    # User-related endpoints
    UPDATE_PROFILE = f'{API_V1_1}/account/update_profile.json'
    UPDATE_PROFILE_IMAGE = f'{API_V1_1}/account/update_profile_image.json'
    UPDATE_PROFILE_BANNER = f'{API_V1_1}/account/update_profile_banner.json'
    UPDATE_PROFILE_SETTINGS = f'{API_V1_1}/account/settings.json'
    CHANGE_PASSWORD = f'{API_V1_1}/account/change_password.json'
    DELETE_PHONE = f'{API_V1_1}/account/delete_phone.json'
    CHECK_USERNAME = f'{API_V1_1}/users/username_available.json'
    NOTIFICATIONS = f'{API_V2}/notifications/all.json'
    
    # Tweet-related endpoints
    CREATE_TWEET = f'{API_GRAPHQL}/{GraphQLQueries.CREATE_TWEET}/CreateTweet'
    DELETE_TWEET = f'{API_GRAPHQL}/{GraphQLQueries.DELETE_TWEET}/DeleteTweet'
    LIKE_TWEET = f'{API_GRAPHQL}/{GraphQLQueries.LIKE_TWEET}/FavoriteTweet'
    UNLIKE_TWEET = f'{API_GRAPHQL}/{GraphQLQueries.UNLIKE_TWEET}/UnfavoriteTweet'
    RETWEET = f'{API_GRAPHQL}/{GraphQLQueries.RETWEET}/CreateRetweet'
    UNRETWEET = f'{API_GRAPHQL}/{GraphQLQueries.UNRETWEET}/DeleteRetweet'
    REPLY_TWEET = f'{API_GRAPHQL}/{GraphQLQueries.REPLY}/CreateTweet'
    QUOTE_TWEET = f'{API_GRAPHQL}/{GraphQLQueries.QUOTE}/CreateTweet'
    HOME_TIMELINE = f'{API_GRAPHQL}/{GraphQLQueries.HOME_TIMELINE}/HomeTimeline'
    TWEET_DETAIL = f'{API_GRAPHQL}/{GraphQLQueries.TWEET_DETAIL}/TweetDetail'
    STATUSES_SHOW = f'{API_V1_1}/statuses/show.json'
    
    # Relationship endpoints
    FOLLOW = f'{API_V1_1}/friendships/create.json'
    UNFOLLOW = "https://x.com/i/api/1.1/friendships/destroy.json"
    BLOCK = f'{API_V1_1}/blocks/create.json'
    UNBLOCK = f'{API_V1_1}/blocks/destroy.json'
    
    # Direct message endpoints
    CREATE_DM = f'{API_V1_1}/dm/new2.json'
    
    # Subscription endpoints
    VERIFY_SUBSCRIPTION = f'{API_GRAPHQL}/ZSf-h40cwVaFsNHK_PiHUw/PremiumHubQuery'
    CREATE_SUBSCRIPTION = f'{API_V1_1}/subscriptions/create_subscription.json'

# Common features for GraphQL requests
COMMON_FEATURES = {
    'hidden_profile_likes_enabled': True,
    'hidden_profile_subscriptions_enabled': True,
    'rweb_tipjar_consumption_enabled': True,
    'responsive_web_graphql_exclude_directive_enabled': True,
    'verified_phone_label_enabled': False,
    'subscriptions_verification_info_is_identity_verified_enabled': True,
    'subscriptions_verification_info_verified_since_enabled': True,
    'highlights_tweets_tab_ui_enabled': True,
    'responsive_web_twitter_article_notes_tab_enabled': True,
    'creator_subscriptions_tweet_preview_api_enabled': True,
    'responsive_web_graphql_skip_user_profile_image_extensions_enabled': False,
    'responsive_web_graphql_timeline_navigation_enabled': True,
    'blue_business_profile_image_shape_enabled': True,
    'responsive_web_jetfuel_frame': True,
    'responsive_web_grok_image_annotation_enabled': True,
    'responsive_web_grok_analysis_button_from_backend': True,
    'responsive_web_grok_analyze_post_followups_enabled': True,
    'premium_content_api_read_enabled': True,
    'profile_label_improvements_pcf_label_in_post_enabled': True,
    'responsive_web_grok_analyze_button_fetch_trends_enabled': True,
    'responsive_web_grok_share_attachment_enabled': True
}

# CreateTweet features (match browser compose request)
CREATE_TWEET_FEATURES = {
    "premium_content_api_read_enabled": False,
    "communities_web_enable_tweet_community_results_fetch": True,
    "c9s_tweet_anatomy_moderator_badge_enabled": True,
    "responsive_web_grok_analyze_button_fetch_trends_enabled": False,
    "responsive_web_grok_analyze_post_followups_enabled": True,
    "responsive_web_jetfuel_frame": True,
    "responsive_web_grok_share_attachment_enabled": True,
    "responsive_web_grok_annotations_enabled": True,
    "responsive_web_edit_tweet_api_enabled": True,
    "graphql_is_translatable_rweb_tweet_is_translatable_enabled": True,
    "view_counts_everywhere_api_enabled": True,
    "longform_notetweets_consumption_enabled": True,
    "responsive_web_twitter_article_tweet_consumption_enabled": True,
    "tweet_awards_web_tipping_enabled": False,
    "responsive_web_grok_show_grok_translated_post": True,
    "responsive_web_grok_analysis_button_from_backend": True,
    "post_ctas_fetch_enabled": True,
    "longform_notetweets_rich_text_read_enabled": True,
    "longform_notetweets_inline_media_enabled": True,
    "profile_label_improvements_pcf_label_in_post_enabled": True,
    "responsive_web_profile_redirect_enabled": False,
    "rweb_tipjar_consumption_enabled": False,
    "verified_phone_label_enabled": False,
    "articles_preview_enabled": True,
    "responsive_web_grok_community_note_auto_translation_is_enabled": False,
    "responsive_web_graphql_skip_user_profile_image_extensions_enabled": False,
    "freedom_of_speech_not_reach_fetch_enabled": True,
    "standardized_nudges_misinfo": True,
    "tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled": True,
    "responsive_web_grok_image_annotation_enabled": True,
    "responsive_web_grok_imagine_annotation_enabled": True,
    "responsive_web_graphql_timeline_navigation_enabled": True,
    "responsive_web_enhance_cards_enabled": False,
}

# Tweet creation features (legacy / other endpoints)
TWEET_FEATURES = {
    "c9s_tweet_anatomy_moderator_badge_enabled": True,
    "communities_web_enable_tweet_community_results_fetch": True,
    "freedom_of_speech_not_reach_fetch_enabled": True,
    "graphql_is_translatable_rweb_tweet_is_translatable_enabled": True,
    "longform_notetweets_consumption_enabled": True,
    "longform_notetweets_inline_media_enabled": True,
    "longform_notetweets_rich_text_read_enabled": True,
    "responsive_web_edit_tweet_api_enabled": True,
    "responsive_web_enhance_cards_enabled": False,
    "responsive_web_graphql_exclude_directive_enabled": True,
    "responsive_web_graphql_skip_user_profile_image_extensions_enabled": False,
    "responsive_web_graphql_timeline_navigation_enabled": True,
    "responsive_web_twitter_article_tweet_consumption_enabled": True,
    "rweb_video_timestamps_enabled": True,
    "standardized_nudges_misinfo": True,
    "tweet_awards_web_tipping_enabled": False,
    "tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled": True,
    "tweetypie_unmention_optimization_enabled": True,
    "verified_phone_label_enabled": False,
    "view_counts_everywhere_api_enabled": True,
    # Additional features for quote tweets
    "creator_subscriptions_quote_tweet_preview_enabled": False,
    "articles_preview_enabled": True,
    "rweb_tipjar_consumption_enabled": True,
    "tweet_with_visibility_results_prefer_gql_media_interstitial_enabled": True,
    "responsive_web_jetfuel_frame": True,
    "responsive_web_grok_image_annotation_enabled": True,
    "responsive_web_grok_analysis_button_from_backend": True,
    "responsive_web_grok_analyze_post_followups_enabled": True,
    "premium_content_api_read_enabled": True,
    "profile_label_improvements_pcf_label_in_post_enabled": True,
    "responsive_web_grok_analyze_button_fetch_trends_enabled": True,
    "responsive_web_grok_share_attachment_enabled": True
}

# User Timeline Features
USER_TWEETS_FEATURES = {
    "rweb_video_screen_enabled": False,
    "profile_label_improvements_pcf_label_in_post_enabled": True,
    "rweb_tipjar_consumption_enabled": True,
    "responsive_web_graphql_exclude_directive_enabled": True,
    "verified_phone_label_enabled": False,
    "creator_subscriptions_tweet_preview_api_enabled": True,
    "responsive_web_graphql_timeline_navigation_enabled": True,
    "responsive_web_graphql_skip_user_profile_image_extensions_enabled": False,
    "premium_content_api_read_enabled": False,
    "communities_web_enable_tweet_community_results_fetch": True,
    "c9s_tweet_anatomy_moderator_badge_enabled": True,
    "responsive_web_grok_analyze_button_fetch_trends_enabled": False,
    "responsive_web_grok_analyze_post_followups_enabled": True,
    "responsive_web_jetfuel_frame": False,
    "responsive_web_grok_share_attachment_enabled": True,
    "articles_preview_enabled": True,
    "responsive_web_edit_tweet_api_enabled": True,
    "graphql_is_translatable_rweb_tweet_is_translatable_enabled": True,
    "view_counts_everywhere_api_enabled": True,
    "longform_notetweets_consumption_enabled": True,
    "responsive_web_twitter_article_tweet_consumption_enabled": True,
    "tweet_awards_web_tipping_enabled": False,
    "responsive_web_grok_analysis_button_from_backend": True,
    "creator_subscriptions_quote_tweet_preview_enabled": False,
    "freedom_of_speech_not_reach_fetch_enabled": True,
    "standardized_nudges_misinfo": True,
    "tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled": True,
    "rweb_video_timestamps_enabled": True,
    "longform_notetweets_rich_text_read_enabled": True,
    "longform_notetweets_inline_media_enabled": True,
    "responsive_web_grok_image_annotation_enabled": False,
    "responsive_web_enhance_cards_enabled": False
}

# Field Toggles
USER_TWEETS_FIELD_TOGGLES = {
    "withArticlePlainText": False
} 
```

### twitter_api/utils/helpers.py

```python
import asyncio
import aiofiles
import os
import json
import base64
from typing import Dict, Any, List, Optional, Union, Tuple
from aiohttp import FormData

async def load_tokens(file_path: str) -> List[str]:
    """
    Load tokens from a file.
    
    Args:
        file_path (str): Path to the file containing tokens
        
    Returns:
        List[str]: List of tokens
    """
    tokens = []
    try:
        async with aiofiles.open(file_path, mode='r', encoding="latin-1") as f:
            async for line in f:
                line = line.strip()
                if line:
                    tokens.append(line)
        return tokens
    except Exception as e:
        print(f"Error loading tokens: {e}")
        return []

async def save_results(file_path: str, data: Union[str, List[str]]) -> bool:
    """
    Save results to a file.
    
    Args:
        file_path (str): Path to the file to save results
        data (Union[str, List[str]]): Data to save
        
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        async with aiofiles.open(file_path, mode='w', encoding="utf-8") as f:
            if isinstance(data, list):
                await f.write('\n'.join(data))
            else:
                await f.write(data)
        return True
    except Exception as e:
        print(f"Error saving results: {e}")
        return False

async def read_image_as_base64(file_path: str) -> Optional[str]:
    """
    Read an image file and convert it to base64.
    
    Args:
        file_path (str): Path to the image file
        
    Returns:
        Optional[str]: Base64-encoded image data or None if failed
    """
    try:
        async with aiofiles.open(file_path, mode='rb') as f:
            image_data = await f.read()
        return base64.b64encode(image_data).decode('utf-8')
    except Exception as e:
        print(f"Error reading image: {e}")
        return None

def create_form_data(data: Dict[str, Any]) -> FormData:
    """
    Create FormData from a dictionary.
    
    Args:
        data (Dict[str, Any]): Dictionary of form data
        
    Returns:
        FormData: FormData object
    """
    form = FormData()
    for key, value in data.items():
        if value is not None:
            form.add_field(key, str(value))
    return form

def create_graphql_payload(variables: Dict[str, Any], features: Dict[str, bool], query_id: str) -> Dict[str, Any]:
    """
    Create a GraphQL payload.
    
    Args:
        variables (Dict[str, Any]): GraphQL variables
        features (Dict[str, bool]): GraphQL features
        query_id (str): GraphQL query ID
        
    Returns:
        Dict[str, Any]: GraphQL payload
    """
    return {
        "variables": variables,
        "features": features,
        "queryId": query_id
    }

def parse_user_id_from_response(response: Dict[str, Any]) -> Optional[str]:
    """
    Parse user ID from a response.
    
    Args:
        response (Dict[str, Any]): Response from Twitter API
        
    Returns:
        Optional[str]: User ID or None if not found
    """
    try:
        if 'data' in response and 'user' in response['data'] and 'result' in response['data']['user']:
            return response['data']['user']['result']['rest_id']
        elif 'id_str' in response:
            return response['id_str']
        return None
    except Exception as e:
        print(f"Error parsing user ID: {e}")
        return None

def format_error_message(error: Exception) -> str:
    """
    Format an error message.
    
    Args:
        error (Exception): Exception object
        
    Returns:
        str: Formatted error message
    """
    return f"{type(error).__name__}: {str(error)}"

async def run_concurrent_tasks(tasks: List[asyncio.Task], max_concurrent: int = 10) -> List[Any]:
    """
    Run tasks concurrently with a limit on the number of concurrent tasks.
    
    Args:
        tasks (List[asyncio.Task]): List of tasks to run
        max_concurrent (int, optional): Maximum number of concurrent tasks. Defaults to 10.
        
    Returns:
        List[Any]: List of results
    """
    results = []
    for i in range(0, len(tasks), max_concurrent):
        batch = tasks[i:i + max_concurrent]
        batch_results = await asyncio.gather(*batch, return_exceptions=True)
        results.extend(batch_results)
    return results 
```

