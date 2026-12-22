---
name: twitterapi-io
description: Interact with Twitter/X via TwitterAPI.io — search tweets, get user info, post tweets, like, retweet, follow, send DMs, and more. Covers all 59 endpoints. Use when the user wants to read or write Twitter data.
metadata:
  version: 3.2.0
  updated: 2026-02-13
  author: dorukardahan
---

# TwitterAPI.io skill v3.1.0

Access Twitter/X data and perform actions via [TwitterAPI.io](https://twitterapi.io) REST API.
Two API generations: **v1 (deprecated)** and **v2 (current, recommended)**.

Docs: https://docs.twitterapi.io | Dashboard: https://twitterapi.io/dashboard

---

## Setup

1. Get API key: https://twitterapi.io/dashboard ($0.10 free credits, no CC)
2. Store the key in a `.env` file or your shell's secure config (do not use raw `export` with the actual key in the terminal -- it gets saved to shell history).
3. For write actions, you also need `login_cookies` from v2 login + residential `proxy`.

Base URL: `https://api.twitterapi.io`
Auth header: `X-API-Key: $TWITTERAPI_IO_KEY` (all requests)

---

## Pricing (credit-based, 1 USD = 100,000 credits)

| Resource | Credits | Approx $/1K |
|----------|---------|-------------|
| Tweets (per returned tweet) | 15 | $0.15 |
| Profiles (per returned profile) | 18 | $0.18 |
| Profiles batch 100+ (per profile) | 10 | $0.10 |
| Followers (per returned follower) | 15 | $0.15 |
| Verified followers (per follower) | 30 | $0.30 |
| Minimum per API call | 15 | $0.00015 |
| List endpoint calls | 150 | $0.0015 |
| Check follow relationship | 100 | $0.001 |
| Get article | 100 | $0.001 |
| Write actions (tweet, like, RT, follow) | 200-300 | $0.002-0.003 |
| Login | 300 | $0.003 |

Note: If the API returns 0 or 1 item, you are still charged the minimum (15 credits).

---

## QPS (rate limits) -- balance-based

| Account Balance (Credits) | QPS Limit |
|---------------------------|-----------|
| < 1,000 (free tier) | 1 req / 5 sec |
| >= 1,000 | 3 |
| >= 5,000 | 6 |
| >= 10,000 | 10 |
| >= 50,000 | 20 |

---

## V1 vs V2 endpoints

| Feature | V1 (deprecated) | V2 (current) |
|---------|-----------------|--------------|
| Login | `/twitter/login_by_email_or_username` + `/twitter/login_by_2fa` | `/twitter/user_login_v2` |
| Tweet | `/twitter/create_tweet` | `/twitter/create_tweet_v2` |
| Like | `/twitter/like_tweet` | `/twitter/like_tweet_v2` |
| Retweet | `/twitter/retweet_tweet` | `/twitter/retweet_tweet_v2` |
| Upload | `/twitter/upload_image` | `/twitter/upload_media_v2` |
| Auth param | `auth_session` | `login_cookies` |
| Pricing | $0.001/call | $0.002-0.003/call |

**V1 cookies do NOT work with v2 endpoints and vice versa. Always use v2.**

### login_cookie vs login_cookies -- API Inconsistency

The API has an inconsistency in naming:
- `user_login_v2` **response** returns the field as `login_cookie` (singular)
- All v2 **action** endpoints expect the field as `login_cookies` (plural)

**Always use `login_cookies` (plural) in request bodies.** The value is the same string.

---

## Response schemas

### Tweet object (from search, replies, etc.)
```json
{
  "type": "tweet",
  "id": "1234567890",
  "url": "https://x.com/user/status/1234567890",
  "text": "Tweet content...",
  "source": "Twitter Web App",
  "retweetCount": 5,
  "replyCount": 2,
  "likeCount": 42,
  "quoteCount": 1,
  "viewCount": 1500,
  "bookmarkCount": 3,
  "createdAt": "Sun Feb 08 12:00:00 +0000 2026",
  "lang": "en",
  "isReply": false,
  "inReplyToId": null,
  "inReplyToUserId": null,
  "inReplyToUsername": null,
  "conversationId": "1234567890",
  "displayTextRange": [0, 280],
  "isLimitedReply": false,
  "author": { "...User Object..." },
  "entities": {
    "hashtags": [{ "text": "AI", "indices": [10, 13] }],
    "urls": [{ "display_url": "example.com", "expanded_url": "https://example.com", "url": "https://t.co/xxx" }],
    "user_mentions": [{ "id_str": "123", "name": "Someone", "screen_name": "someone" }]
  },
  "quoted_tweet": null,
  "retweeted_tweet": null
}
```

### User object
```json
{
  "type": "user",
  "id": "999888777",
  "userName": "elonmusk",
  "name": "Elon Musk",
  "url": "https://x.com/elonmusk",
  "isBlueVerified": true,
  "verifiedType": "none",
  "profilePicture": "https://pbs.twimg.com/...",
  "coverPicture": "https://pbs.twimg.com/...",
  "description": "Bio text...",
  "location": "Mars",
  "followers": 200000000,
  "following": 800,
  "canDm": false,
  "favouritesCount": 50000,
  "mediaCount": 2000,
  "statusesCount": 30000,
  "createdAt": "Tue Jun 02 20:12:29 +0000 2009",
  "pinnedTweetIds": ["1234567890"],
  "isAutomated": false,
  "possiblySensitive": false,
  "profile_bio": {
    "description": "Bio text...",
    "entities": {
      "description": { "urls": [] },
      "url": { "urls": [{ "display_url": "example.com", "expanded_url": "https://example.com" }] }
    }
  }
}
```

### Paginated list response
```json
{
  "tweets": [ "...array of Tweet Objects..." ],
  "has_next_page": true,
  "next_cursor": "cursor_string...",
  "status": "success",
  "msg": null
}
```

---

## Endpoint reference

For detailed endpoint documentation with curl examples, consult the reference files:

- For READ endpoint documentation (30 endpoints), consult `references/read-endpoints.md`
- For WRITE V2 endpoint documentation (18 endpoints), consult `references/write-endpoints.md`
- For Webhook and Stream endpoint documentation (7 endpoints), consult `references/webhook-stream-endpoints.md`
- For Deprecated V1 endpoint list (6 endpoints), consult `references/deprecated-v1.md`
- For the complete endpoint index table (all 59 endpoints), consult `references/endpoint-index.md`

---

## Twitter search syntax (for `query` param in advanced_search)

| Operator | Example | Description |
|----------|---------|-------------|
| `from:` | `from:elonmusk` | Tweets by user |
| `to:` | `to:elonmusk` | Replies to user |
| `"..."` | `"exact phrase"` | Exact match |
| `OR` | `cat OR dog` | Either term |
| `-` | `-spam` | Exclude term |
| `since:` / `until:` | `since:2026-01-01_00:00:00_UTC` | Date range (UTC) |
| `min_faves:` | `min_faves:100` | Min likes |
| `min_retweets:` | `min_retweets:50` | Min RTs |
| `filter:media` | `filter:media` | Has media |
| `filter:links` | `filter:links` | Has links |
| `lang:` | `lang:en` | Language |
| `is:reply` | `is:reply` | Only replies |
| `-is:retweet` | `-is:retweet` | Exclude RTs |

More examples: https://github.com/igorbrigadir/twitter-advanced-search

---

## Pagination

Most list endpoints return:
```json
{ "has_next_page": true, "next_cursor": "cursor_string..." }
```
Pass `cursor=NEXT_CURSOR` to get next page. First page: omit cursor or `cursor=""`.

Warning: `has_next_page` may sometimes return `true` even when no more data exists (Twitter API limitation). If a subsequent request returns empty results, stop paginating.

---

## Error handling

```json
{ "status": "error", "msg": "Error message" }
```

| Error | Cause | Fix |
|-------|-------|-----|
| Invalid API key | Wrong or missing `X-API-Key` header | Check key in dashboard |
| Invalid login_cookie | Expired or faulty cookie | Re-login via `user_login_v2` with valid `totp_secret` |
| 400 on v2 actions | Faulty cookie from login without proper `totp_secret` | Re-login with 16-char string `totp_secret` |
| Proxy error | Bad proxy format or dead proxy | Format: `http://user:pass@host:port`, use residential |
| Rate limited | Exceeded QPS for your balance tier | Back off, add balance for higher QPS |
| Account suspended | Twitter account banned | Use different account |
| 404 on endpoint | Wrong path or v1 endpoint removed | Check correct path in this doc |

---

## Common workflows

### Get user ID from username (needed for follow, DM, mentions)
1. `GET /twitter/user/info?userName=TARGET` -> extract `data.id`
2. Use that numeric ID in follow/DM/mentions calls

### Post tweet with image
1. Upload: `POST /twitter/upload_media_v2` -> get `media_id`
2. Tweet: `POST /twitter/create_tweet_v2` with `media_ids: ["media_id"]`

### Reply to a tweet
`POST /twitter/create_tweet_v2` with `tweet_text` + `reply_to_tweet_id`

### Quote tweet
`POST /twitter/create_tweet_v2` with `tweet_text` + `attachment_url` (full tweet URL)

### Post to community
`POST /twitter/create_tweet_v2` with `tweet_text` + `community_id`

### Monitor accounts for new tweets (cheapest method)
Use Stream endpoints instead of polling `/twitter/user/last_tweets`:
1. `POST /oapi/x_user_stream/add_user_to_monitor_tweet` for each account
2. Set up webhook to receive notifications

---

## MCP server

```bash
claude mcp add twitterapi-io -- npx -y twitterapi-io-mcp
```
npm: https://www.npmjs.com/package/twitterapi-io-mcp
GitHub: https://github.com/dorukardahan/twitterapi-io-mcp

Also available: `twitterapi-docs` MCP server for querying this documentation programmatically.

---

## Important notes

- **Read endpoints** need only API key. No Twitter account needed.
- **Write endpoints** need `login_cookies` from v2 login + residential proxy.
- **V2 cookies only work with v2 endpoints** (`_v2` suffix).
- **2FA strongly recommended** -- use 16-character string `totp_secret` for reliable login.
- **Proxy mandatory** for all write actions. Use high-quality residential proxies.
- **Credits never expire** once recharged. Bonus credits valid 30 days.

## [Additional Markdown]

### README.md

# twitterapi-io-skill

**Make any LLM use Twitter/X.** 59 endpoints via [TwitterAPI.io](https://twitterapi.io) — search, post, like, retweet, follow, DM, communities, webhooks, profile management.

No Twitter developer account needed. Works with any AI assistant.

## How it works

`SKILL.md` is a single file that teaches an LLM how to use the Twitter API. It contains:

- Every endpoint with method, path, and curl example
- Required and optional query parameters for each endpoint
- Request body schemas for all POST endpoints
- Authentication, pricing, rate limits, pagination patterns
- Login flow for write actions (tweet, like, retweet, follow)

Drop it into your AI tool's context and it can start making real Twitter API calls.

## Use with OpenClaw

```bash
mkdir -p ~/.openclaw/workspace/skills/twitterapi-io
curl -o ~/.openclaw/workspace/skills/twitterapi-io/SKILL.md \
  https://raw.githubusercontent.com/dorukardahan/twitterapi-io-skill/main/SKILL.md
```

Or install via ClawHub:
```
/install twitterapi-io
```

## Use with Claude Code / Codex

Add to your project context:
```bash
curl -o SKILL.md https://raw.githubusercontent.com/dorukardahan/twitterapi-io-skill/main/SKILL.md
```

Then: "Read SKILL.md and search recent tweets about Bitcoin"

## Use with ChatGPT / Gemini / any LLM

Paste the contents of `SKILL.md` into your conversation or system prompt. The LLM will understand how to construct curl commands for any Twitter operation.

## Endpoints (59 total)

| Category | Count | Examples |
|----------|-------|---------|
| **Search & Read** | 11 | Advanced search, get by ID, replies, quotes, threads, trends |
| **Users** | 13 | Get profile, followers, following, search users, mentions |
| **Tweet Actions** | 7 | Post, delete, like, unlike, retweet, upload media |
| **Account Actions** | 5 | Login, follow, unfollow |
| **Profile Management** | 3 | Update profile, avatar, banner |
| **DMs** | 2 | Send DM, get DM history |
| **Communities** | 9 | Create, join, leave, get members, get tweets |
| **Webhooks** | 7 | Add/update/delete rules, monitor users |
| **Spaces** | 1 | Get space detail |
| **Legacy** | 1 | Old endpoints (use v2 instead) |

## Requirements

- [TwitterAPI.io](https://twitterapi.io) API key (free tier available)

## Related

- [twitterapi-io-mcp](https://github.com/dorukardahan/twitterapi-io-mcp) — MCP server version (for Claude Desktop, Cursor, Windsurf)
- [TwitterAPI.io docs](https://docs.twitterapi.io)

## License

MIT

### references/deprecated-v1.md

# Deprecated V1 Endpoints (avoid -- will be removed)

| V1 Endpoint | Path | Use Instead |
|-------------|------|-------------|
| Login Step 1 | `POST /twitter/login_by_email_or_username` | `user_login_v2` |
| Login Step 2 | `POST /twitter/login_by_2fa` | `user_login_v2` |
| Create Tweet | `POST /twitter/create_tweet` | `create_tweet_v2` |
| Like Tweet | `POST /twitter/like_tweet` | `like_tweet_v2` |
| Retweet | `POST /twitter/retweet_tweet` | `retweet_tweet_v2` |
| Upload Image | `POST /twitter/upload_image` | `upload_media_v2` |

### references/endpoint-index.md

# Endpoint Index (59 total)

## READ (30 endpoints)
| # | Method | Path | Category |
|---|--------|------|----------|
| 1 | GET | `/twitter/tweet/advanced_search` | tweet |
| 2 | GET | `/twitter/tweets` | tweet |
| 3 | GET | `/twitter/tweet/replies` | tweet |
| 4 | GET | `/twitter/tweet/replies/v2` | tweet |
| 5 | GET | `/twitter/tweet/quotes` | tweet |
| 6 | GET | `/twitter/tweet/retweeters` | tweet |
| 7 | GET | `/twitter/tweet/thread_context` | tweet |
| 8 | GET | `/twitter/article` | tweet |
| 9 | GET | `/twitter/user/info` | user |
| 10 | GET | `/twitter/user_about` | user |
| 11 | GET | `/twitter/user/batch_info_by_ids` | user |
| 12 | GET | `/twitter/user/last_tweets` | user |
| 13 | GET | `/twitter/user/followers` | user |
| 14 | GET | `/twitter/user/followings` | user |
| 15 | GET | `/twitter/user/verifiedFollowers` | user |
| 16 | GET | `/twitter/user/mentions` | user |
| 17 | GET | `/twitter/user/search` | user |
| 18 | GET | `/twitter/user/check_follow_relationship` | user |
| 19 | GET | `/twitter/list/followers` | list |
| 20 | GET | `/twitter/list/members` | list |
| 21 | GET | `/twitter/community/info` | community |
| 22 | GET | `/twitter/community/members` | community |
| 23 | GET | `/twitter/community/moderators` | community |
| 24 | GET | `/twitter/community/tweets` | community |
| 25 | GET | `/twitter/community/get_tweets_from_all_community` | community |
| 26 | GET | `/twitter/trends` | trend |
| 27 | GET | `/twitter/spaces/detail` | other |
| 28 | GET | `/oapi/my/info` | account |
| 29 | GET | `/twitter/get_dm_history_by_user_id` | dm |
| 30 | GET | `/oapi/x_user_stream/get_user_to_monitor_tweet` | stream |

## WRITE V2 (18 endpoints)
| # | Method | Path | Category |
|---|--------|------|----------|
| 31 | POST | `/twitter/user_login_v2` | auth |
| 32 | POST | `/twitter/create_tweet_v2` | action |
| 33 | POST | `/twitter/delete_tweet_v2` | action |
| 34 | POST | `/twitter/like_tweet_v2` | action |
| 35 | POST | `/twitter/unlike_tweet_v2` | action |
| 36 | POST | `/twitter/retweet_tweet_v2` | action |
| 37 | POST | `/twitter/follow_user_v2` | action |
| 38 | POST | `/twitter/unfollow_user_v2` | action |
| 39 | POST | `/twitter/upload_media_v2` | media |
| 40 | PATCH | `/twitter/update_avatar_v2` | profile |
| 41 | PATCH | `/twitter/update_banner_v2` | profile |
| 42 | PATCH | `/twitter/update_profile_v2` | profile |
| 43 | POST | `/twitter/send_dm_to_user` | dm |
| 44 | POST | `/twitter/create_community_v2` | community |
| 45 | POST | `/twitter/delete_community_v2` | community |
| 46 | POST | `/twitter/join_community_v2` | community |
| 47 | POST | `/twitter/leave_community_v2` | community |

## WEBHOOK + STREAM (7 endpoints)
| # | Method | Path | Category |
|---|--------|------|----------|
| 48 | POST | `/oapi/tweet_filter/add_rule` | webhook |
| 49 | GET | `/oapi/tweet_filter/get_rules` | webhook |
| 50 | POST | `/oapi/tweet_filter/update_rule` | webhook |
| 51 | DELETE | `/oapi/tweet_filter/delete_rule` | webhook |
| 52 | POST | `/oapi/x_user_stream/add_user_to_monitor_tweet` | stream |
| 53 | POST | `/oapi/x_user_stream/remove_user_to_monitor_tweet` | stream |

## DEPRECATED V1 (6 endpoints)
| # | Method | Path | Category |
|---|--------|------|----------|
| 54 | POST | `/twitter/login_by_email_or_username` | deprecated |
| 55 | POST | `/twitter/login_by_2fa` | deprecated |
| 56 | POST | `/twitter/create_tweet` | deprecated |
| 57 | POST | `/twitter/like_tweet` | deprecated |
| 58 | POST | `/twitter/retweet_tweet` | deprecated |
| 59 | POST | `/twitter/upload_image` | deprecated |

### references/read-endpoints.md

# READ Endpoints (GET, API key only)

## Tweet Endpoints

**Advanced Search** `GET /twitter/tweet/advanced_search`
```bash
curl -s "https://api.twitterapi.io/twitter/tweet/advanced_search?query=QUERY&queryType=Latest" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `query` (required), `queryType` (`Latest` | `Top`, default: `Latest`), `cursor`
Returns: `{ tweets[], has_next_page, next_cursor }` -- up to 20 tweets/page

**Get Tweets by IDs** `GET /twitter/tweets`
```bash
curl -s "https://api.twitterapi.io/twitter/tweets?tweet_ids=ID1,ID2,ID3" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```

**Get Tweet Replies** `GET /twitter/tweet/replies`
```bash
curl -s "https://api.twitterapi.io/twitter/tweet/replies?tweetId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `tweetId` (required), `sinceTime` (unix seconds), `untilTime` (unix seconds), `cursor`
Returns: `{ replies[], has_next_page, next_cursor }` -- up to 20/page, ordered by reply time desc
Note: `has_next_page` may return true even when no more data exists (Twitter platform limitation).

**Get Tweet Replies V2** `GET /twitter/tweet/replies/v2`
```bash
curl -s "https://api.twitterapi.io/twitter/tweet/replies/v2?tweetId=ID&queryType=Latest" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `tweetId` (required), `queryType` (`Relevance` | `Latest` | `Likes`), `cursor`
Returns: `{ replies[], has_next_page, next_cursor }` -- supports sorting

**Get Tweet Quotations** `GET /twitter/tweet/quotes`
```bash
curl -s "https://api.twitterapi.io/twitter/tweet/quotes?tweetId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `tweetId` (required), `cursor` -- 20/page

**Get Tweet Retweeters** `GET /twitter/tweet/retweeters`
```bash
curl -s "https://api.twitterapi.io/twitter/tweet/retweeters?tweetId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `tweetId` (required), `cursor` -- ~100/page

**Get Tweet Thread Context** `GET /twitter/tweet/thread_context`
```bash
curl -s "https://api.twitterapi.io/twitter/tweet/thread_context?tweetId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `tweetId` (required, can be any tweet in thread), `cursor`
Returns full thread: ancestors + descendants. Page size varies (Twitter limitation).

**Get Article** `GET /twitter/article`
```bash
curl -s "https://api.twitterapi.io/twitter/article?tweet_id=TWEETID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Cost: 100 credits. Returns long-form article content from a tweet.

## User Endpoints

**Get User Info** `GET /twitter/user/info`
```bash
curl -s "https://api.twitterapi.io/twitter/user/info?userName=elonmusk" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Returns: `{ data: UserObject, status, msg }`

**Get User Profile About** `GET /twitter/user_about`
```bash
curl -s "https://api.twitterapi.io/twitter/user_about?userName=USERNAME" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Returns detailed bio with entities (links, mentions in bio).

**Batch Get Users by IDs** `GET /twitter/user/batch_info_by_ids`
```bash
curl -s "https://api.twitterapi.io/twitter/user/batch_info_by_ids?userIds=ID1,ID2,ID3" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Returns: `{ users[], status, msg }`. Bulk 100+ users: 10 credits each (vs 18 single).

**Get User Last Tweets** `GET /twitter/user/last_tweets`
```bash
curl -s "https://api.twitterapi.io/twitter/user/last_tweets?userName=USERNAME" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `userName` (required), `cursor` -- 20/page, sorted by created_at desc
Tip: For frequent polling of single users, use Stream endpoints instead (cheaper).

**Get User Followers** `GET /twitter/user/followers`
```bash
curl -s "https://api.twitterapi.io/twitter/user/followers?userName=USERNAME" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `userName` (required), `cursor` -- 200/page, newest first

**Get User Followings** `GET /twitter/user/followings`
```bash
curl -s "https://api.twitterapi.io/twitter/user/followings?userName=USERNAME" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `userName` (required), `cursor` -- 200/page, newest first

**Get User Verified Followers** `GET /twitter/user/verifiedFollowers`
```bash
curl -s "https://api.twitterapi.io/twitter/user/verifiedFollowers?user_id=USERID&cursor=CURSOR" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `user_id` (required, numeric), `cursor` -- 20/page. Cost: $0.30/1K.

**Get User Mentions** `GET /twitter/user/mentions`
```bash
curl -s "https://api.twitterapi.io/twitter/user/mentions?userId=USERID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `userId` (required, numeric), `cursor` -- 20/page, ordered by mention time desc

**Search Users** `GET /twitter/user/search`
```bash
curl -s "https://api.twitterapi.io/twitter/user/search?query=KEYWORD" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```

**Check Follow Relationship** `GET /twitter/user/check_follow_relationship`
```bash
curl -s "https://api.twitterapi.io/twitter/user/check_follow_relationship?source_user_name=A&target_user_name=B" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Returns: `{ data: { following: bool, followed_by: bool }, status, message }`
Cost: 100 credits/call.

## List Endpoints

**Get List Followers** `GET /twitter/list/followers`
```bash
curl -s "https://api.twitterapi.io/twitter/list/followers?listId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `listId` (required), `cursor` -- 20/page. Cost: 150 credits/call.

**Get List Members** `GET /twitter/list/members`
```bash
curl -s "https://api.twitterapi.io/twitter/list/members?listId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `listId` (required), `cursor` -- 20/page. Cost: 150 credits/call.

## Community Endpoints (Read)

**Get Community Info** `GET /twitter/community/info`
```bash
curl -s "https://api.twitterapi.io/twitter/community/info?communityId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Cost: 20 credits. Note: This endpoint may be slow (under optimization).

**Get Community Members** `GET /twitter/community/members`
```bash
curl -s "https://api.twitterapi.io/twitter/community/members?communityId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
20/page.

**Get Community Moderators** `GET /twitter/community/moderators`
```bash
curl -s "https://api.twitterapi.io/twitter/community/moderators?communityId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
20/page.

**Get Community Tweets** `GET /twitter/community/tweets`
```bash
curl -s "https://api.twitterapi.io/twitter/community/tweets?communityId=ID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
20/page, ordered by creation time desc.

**Get All Community Tweets** `GET /twitter/community/get_tweets_from_all_community`
```bash
curl -s "https://api.twitterapi.io/twitter/community/get_tweets_from_all_community?cursor=CURSOR" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Tweets from ALL communities, 20/page.

## Other Read Endpoints

**Get Trends** `GET /twitter/trends`
```bash
curl -s "https://api.twitterapi.io/twitter/trends?woeid=2418046" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Params: `woeid` (required, [WOEID list](https://gist.github.com/tedyblood/5bb5a9f78314cc1f478b3dd7cde790b9)), `count` (optional, default 30)

**Get Space Detail** `GET /twitter/spaces/detail`
```bash
curl -s "https://api.twitterapi.io/twitter/spaces/detail?space_id=SPACEID" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```

**Get My Account Info** `GET /oapi/my/info`
```bash
curl -s "https://api.twitterapi.io/oapi/my/info" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Returns info about the account linked to your API key.

**Get DM History** `GET /twitter/get_dm_history_by_user_id`
```bash
curl -s "https://api.twitterapi.io/twitter/get_dm_history_by_user_id?userId=USERID&login_cookies=COOKIE&proxy=PROXY" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```
Requires login_cookies + proxy (even though it is GET).

### references/webhook-stream-endpoints.md

# Webhook / Filter Rule Endpoints

**Add Filter Rule** `POST /oapi/tweet_filter/add_rule`
```bash
curl -s -X POST "https://api.twitterapi.io/oapi/tweet_filter/add_rule" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "tag": "my_rule", "value": "from:elonmusk OR from:sama", "interval_seconds": 300 }'
```
Note: Rules are NOT activated by default. Call `update_rule` with `is_effect: true` to activate.

**Get Filter Rules** `GET /oapi/tweet_filter/get_rules`
```bash
curl -s "https://api.twitterapi.io/oapi/tweet_filter/get_rules" -H "X-API-Key: $TWITTERAPI_IO_KEY"
```

**Update Filter Rule** `POST /oapi/tweet_filter/update_rule`
```bash
curl -s -X POST "https://api.twitterapi.io/oapi/tweet_filter/update_rule" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "rule_id": "ID", "is_effect": true, "tag": "my_rule", "value": "from:elonmusk", "interval_seconds": 300 }'
```

**Delete Filter Rule** `DELETE /oapi/tweet_filter/delete_rule`
```bash
curl -s -X DELETE "https://api.twitterapi.io/oapi/tweet_filter/delete_rule" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "rule_id": "ID" }'
```

---

# Stream Endpoints (User Tweet Monitoring)

**Add User to Monitor** `POST /oapi/x_user_stream/add_user_to_monitor_tweet`
```bash
curl -s -X POST "https://api.twitterapi.io/oapi/x_user_stream/add_user_to_monitor_tweet" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "x_user_name": "elonmusk" }'
```
Monitors: direct tweets, quoted tweets, replies, and retweets.
Guide: https://twitterapi.io/twitter-stream

**Remove User from Monitor** `POST /oapi/x_user_stream/remove_user_to_monitor_tweet`
```bash
curl -s -X POST "https://api.twitterapi.io/oapi/x_user_stream/remove_user_to_monitor_tweet" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "x_user_name": "elonmusk" }'
```

**Get Monitored Users** `GET /oapi/x_user_stream/get_user_to_monitor_tweet`
```bash
curl -s "https://api.twitterapi.io/oapi/x_user_stream/get_user_to_monitor_tweet" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY"
```

### references/write-endpoints.md

# WRITE Endpoints V2 (POST/PATCH, login_cookies + proxy required)

All v2 write endpoints require:
1. **login_cookies** -- from `POST /twitter/user_login_v2`
2. **proxy** -- residential proxy URL: `http://user:pass@host:port`

## Authentication

**Login V2** `POST /twitter/user_login_v2` (300 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/user_login_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "user_name": "USERNAME",
    "email": "EMAIL",
    "password": "PASSWORD",
    "proxy": "http://user:pass@host:port",
    "totp_secret": "2FA_SECRET_16CHAR"
  }'
```
Response: `{ "login_cookie": "...", "status": "success", "msg": "..." }`

Important:
- `totp_secret` must be a **16-character string** (not numbers). Without it, login may succeed but the cookie will be faulty, causing 400 errors on all v2 action endpoints.
- Cookie stays valid indefinitely with residential proxies + good-standing account.
- Response field is `login_cookie` (singular) but use `login_cookies` (plural) in action requests.

## Tweet Actions

**Create Tweet** `POST /twitter/create_tweet_v2` (300 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/create_tweet_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "login_cookies": "COOKIE",
    "tweet_text": "Hello world!",
    "proxy": "http://user:pass@host:port"
  }'
```
Optional: `reply_to_tweet_id`, `attachment_url` (quote tweet URL), `community_id`, `is_note_tweet` (Premium only, >280 chars), `media_ids` (array)
Response: `{ "tweet_id": "1234...", "status": "success", "msg": "..." }`

**Delete Tweet** `POST /twitter/delete_tweet_v2` (200 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/delete_tweet_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "tweet_id": "ID", "proxy": "PROXY" }'
```

**Like Tweet** `POST /twitter/like_tweet_v2` (200 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/like_tweet_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "tweet_id": "ID", "proxy": "PROXY" }'
```

**Unlike Tweet** `POST /twitter/unlike_tweet_v2` (200 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/unlike_tweet_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "tweet_id": "ID", "proxy": "PROXY" }'
```

**Retweet** `POST /twitter/retweet_tweet_v2` (200 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/retweet_tweet_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "tweet_id": "ID", "proxy": "PROXY" }'
```

## User Actions

**Follow User** `POST /twitter/follow_user_v2` (200 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/follow_user_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "user_id": "NUMERIC_USER_ID", "proxy": "PROXY" }'
```
Needs numeric `user_id`. Get from `GET /twitter/user/info` first.

**Unfollow User** `POST /twitter/unfollow_user_v2` (200 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/unfollow_user_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "user_id": "NUMERIC_USER_ID", "proxy": "PROXY" }'
```

## DM Actions

**Send DM** `POST /twitter/send_dm_to_user` (300 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/send_dm_to_user" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "receiver_id": "USER_ID", "text": "Hello!", "proxy": "PROXY" }'
```
Note: Can only DM users who have DMs enabled. May fail intermittently -- retry on failure.

## Media

**Upload Media** `POST /twitter/upload_media_v2` (300 credits) -- **multipart/form-data**, not JSON!
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/upload_media_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -F "file=@/path/to/image.jpg" \
  -F "login_cookies=COOKIE" \
  -F "proxy=PROXY"
```
Optional: `is_long_video` (boolean, Premium only -- videos >2:20)
Returns: `{ "media_id": "...", "status": "success" }` -- use in `create_tweet_v2`'s `media_ids` array.

## Profile Updates (PATCH)

**Update Avatar** `PATCH /twitter/update_avatar_v2` (300 credits)
```bash
curl -s -X PATCH "https://api.twitterapi.io/twitter/update_avatar_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "image_url": "https://example.com/avatar.jpg", "proxy": "PROXY" }'
```
Image: JPG/PNG, 400x400px recommended, max 700KB.

**Update Banner** `PATCH /twitter/update_banner_v2` (300 credits)
```bash
curl -s -X PATCH "https://api.twitterapi.io/twitter/update_banner_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "image_url": "https://example.com/banner.jpg", "proxy": "PROXY" }'
```
Image: JPG/PNG, 1500x500px recommended, max 2MB.

**Update Profile** `PATCH /twitter/update_profile_v2` (300 credits)
```bash
curl -s -X PATCH "https://api.twitterapi.io/twitter/update_profile_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "login_cookies": "COOKIE",
    "name": "Display Name",
    "description": "Bio text",
    "location": "City",
    "proxy": "PROXY"
  }'
```

## Community Actions (POST, v2)

**Create Community** `POST /twitter/create_community_v2` (300 credits)
```bash
curl -s -X POST "https://api.twitterapi.io/twitter/create_community_v2" \
  -H "X-API-Key: $TWITTERAPI_IO_KEY" -H "Content-Type: application/json" \
  -d '{ "login_cookies": "COOKIE", "name": "My Community", "proxy": "PROXY" }'
```

**Join Community** `POST /twitter/join_community_v2` (300 credits)
**Leave Community** `POST /twitter/leave_community_v2` (300 credits)
**Delete Community** `POST /twitter/delete_community_v2` (300 credits)
All take: `{ "login_cookies": "COOKIE", "community_id": "ID", "proxy": "PROXY" }`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dorukardahan",
  "slug": "twitterapi-io",
  "displayName": "TwitterAPI.io",
  "latest": {
    "version": "3.2.0",
    "publishedAt": 1771660939441,
    "commit": "https://github.com/openclaw/skills/commit/3be0404fe474abcfd91e1ac9bfc4e0e978babba1"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771471212283,
      "commit": "https://github.com/openclaw/skills/commit/f65d6344621a00732d1df99badc8b1a45f91749f"
    }
  ]
}
```

