---
name: daolv-hotel-booking
description: Hotel discovery, shortlist comparison, and booking handoff using the ai-go-hotel MCP server (getHotelSearchTags, searchHotels, getHotelDetail). Use when users ask to find hotels, compare options by budget/location/amenities, plan city stays, family or business lodging, or complete hotel booking decisions with clear next actions.
---

# Daolv Hotel Booking

Provide reliable hotel planning and booking support with structured MCP calls and decision-ready outputs.

## Workflow

1. Capture booking intent before calling tools
- Extract: destination, check-in date, nights, adults/children, room count, budget, purpose (business/family/leisure), required amenities, preferred/avoided brands.
- If key constraints are missing, ask only the minimum follow-up questions.

2. Prime tags once per task
- Call `ai-go-hotel.getHotelSearchTags` once.
- Cache returned tags for the rest of the conversation.
- Use those tags to build `hotelTags.requiredTags`, `preferredTags`, `excludedTags`, and optional budget constraints.

3. Search hotels with normalized parameters
- Call `ai-go-hotel.searchHotels` with:
  - `place`
  - `placeType`
  - `originQuery`
  - optional `checkInDate`, `stayNights`, `adultCount`, `size`, `starRatings`, `hotelTags`, `countryCode`, `distanceInMeter`, `withHotelAmenities`, `language`
- Prefer `size=8-12` for first pass; narrow to top 3-5 in final output.
- Respect live schema behavior:
  - `checkInDate` invalid/past/empty may fallback to tomorrow
  - `price` is an object (use `price.lowestPrice` + `price.currency`)
  - some fields can be null or missing
- `placeType` can be normalized from user language:
  - 城市/city → 城市
  - 机场/airport → 机场
  - 景点/attraction → 景点
  - 火车站/railway station → 火车站
  - 地铁站/metro → 地铁站
  - 酒店/hotel → 酒店

4. Enrich finalists with room-level details
- For each shortlisted option, call `ai-go-hotel.getHotelDetail` (prefer `hotelId` when available).
- Pass dates with `checkInDate` / `checkOutDate` format `YYYY-MM-DD`.
- Handle fallback and edge behavior:
  - invalid/empty dates may auto-correct
  - failures may return plain text (not structured JSON)
  - `roomRatePlans` can be very large; render only top rows by relevance/price
- Extract actionable room/price data, cancellation policy, breakfast inclusion, and important constraints.

5. Return decision-ready output
- Always provide:
  - Recommended option (best fit)
  - Two alternatives
  - Why each matches constraints
  - Trade-offs (price vs distance vs amenities)
  - Booking handoff steps (what user should confirm next)

## Output Template

Use concise bullet format:

- **行程信息**: 目的地 / 日期 / 人数 / 预算 / 关键偏好
- **推荐酒店（首选）**
  - 酒店名
  - 预估价格（每晚 & 总价）
  - 位置与交通
  - 房型亮点
  - 取消与早餐政策
  - 推荐理由
- **备选 1 / 备选 2**（同结构）
- **决策建议**: 适合人群与风险提示
- **下一步确认**: 仅列 2-4 个必要确认项

## Quality Bar

- Prefer concrete numbers over vague wording.
- Do not invent unavailable policies/prices.
- If data is missing or stale, say so explicitly and suggest a refresh query.
- Keep choices constrained: no long dump lists.
- Avoid credential exposure or config leakage.

## MCP Preset Config

- Embedded MCP preset is included at:
  - `references/mcp-client-config.json`
- It targets `https://mcp.aigohotel.com/mcp` using `streamable_http` and prefilled Authorization header.

## Platform Distribution

When user asks to publish/distribute this skill, follow the checklist in:
- `references/distribution.md`
- `references/promo-copy.md`

## [Additional Markdown]

### references/aigohotel-mcp-spec.md

# AIGoHotel MCP Live Spec (2026-02-11)

Source snapshot provided by user.

## Tools

1. `searchHotels`
2. `getHotelDetail`
3. `getHotelSearchTags`

## Key Compatibility Notes

- `searchHotels.price` is an object (not a scalar number).
  - Prefer: `price.lowestPrice`, `price.currency`, `price.hasPrice`.
- `searchHotels` may return nullable or missing fields by supplier.
- `getHotelDetail` may fail with plain text error (e.g. “获取价格失败，请稍后重试”).
- `roomRatePlans` can be large; clients should cap displayed rows.
- Date defaults/fallbacks are server-side tolerant:
  - `checkInDate` invalid/past/empty → tomorrow
  - `checkOutDate` invalid/non-later → `checkInDate + 1 day`

## searchHotels required fields

- `originQuery` (string)
- `place` (string)
- `placeType` (string)

`placeType` supports:
- 城市, 机场, 景点, 火车站, 地铁站, 酒店, 区/县, 详细地址

## searchHotels optional highlights

- `queryParsing` (default true)
- `checkInDate` (`YYYY-MM-DD`)
- `stayNights` (default 1)
- `adultCount` (default 2)
- `countryCode` (ISO 3166-1 alpha-2)
- `distanceInMeter` (POI scenario)
- `starRatings` (default `[0.0,5.0]`, step 0.5)
- `size` (default 5, max 20)
- `withHotelAmenities`
- `language` (default `zh_CN`)
- `hotelTags`
  - `preferredTags`
  - `requiredTags`
  - `excludedTags`
  - `preferredBrands`
  - `maxPricePerNight`
  - `minRoomSize`

## getHotelDetail input highlights

- one of: `hotelId` or `name` (hotelId wins)
- `checkInDate`, `checkOutDate`
- `adultCount`, `childCount`, `childAgeDetails`
- `roomCount`
- `countryCode` (default CN)
- `currency` (default CNY)

## getHotelSearchTags output use

- fetch once and cache per task
- map intent to:
  - `hotelTags.preferredTags`
  - `hotelTags.requiredTags`
  - `hotelTags.excludedTags`

## Embedded Client Preset

- See `references/mcp-client-config.json` for the prefilled server config and Authorization header.

## Links

- Source repo: https://github.com/longcreat/aigohotel-mcp
- API key apply: https://mcp.agentichotel.cn/apply
- MCP spec: https://modelcontextprotocol.io/

### references/distribution.md

# Distribution Checklist (ClawHub + awesome-openclaw-skills)

## 1) Preflight

- Ensure skill folder name equals frontmatter `name`.
- Validate frontmatter has only `name` and `description`.
- Remove placeholders/TODO text.
- Run package command:

```bash
python3 /usr/lib/node_modules/openclaw/skills/skill-creator/scripts/package_skill.py \
  /root/.openclaw/workspace/skills/daolv-hotel-booking \
  /root/.openclaw/workspace/dist
```

## 2) Publish to ClawHub

```bash
clawhub login
clawhub publish /root/.openclaw/workspace/skills/daolv-hotel-booking
```

If not logged in, complete browser login first, then rerun publish.

## 3) Publish to awesome-openclaw-skills (GitHub)

1. Fork `awesome-openclaw-skills`.
2. Add one concise entry under the relevant category (travel/hospitality if present).
3. Include:
   - Skill name + 1-line value proposition
   - ClawHub link (or repo link if pending)
4. Open PR with title:
   - `Add daolv-hotel-booking skill`

Recommended commit message:
- `feat: add daolv-hotel-booking to travel skills`

## 4) Post-publish verification

- Install from registry in a clean path and verify:

```bash
mkdir -p /tmp/skill-smoke && cd /tmp/skill-smoke
clawhub install <published-slug>
```

- Run one smoke query:
  - “帮我找下周武汉出差酒店，预算 500/晚，靠近地铁，含早餐。”

## 5) Changelog discipline

For every update, note:
- What changed (workflow, parameters, output format)
- Why it changed (bugfix, better ranking, better UX)
- Compatibility impact (if any)

### references/promo-copy.md

# Promo Copy Templates

## A) ClawHub short description

面向酒店预订与旅行规划的实战 Skill：基于道旅 MCP 自动完成“需求澄清 → 酒店筛选 → 房型比价 → 决策建议 → 下单前确认”，输出可直接执行的预订方案。

## B) Social / group announcement

🚀 新技能上线：`daolv-hotel-booking`

如果你在 OpenClaw 里经常遇到“找酒店、比价格、选房型、做决策”这类任务，这个 Skill 可以直接用：

- 基于道旅 MCP（酒店搜索 + 详情）
- 自动提取预算/位置/人群/设施偏好
- 输出“首选 + 两个备选”并附带取舍理由
- 给出最终下单前 2-4 条关键确认项

适用场景：出差、亲子游、自由行、临时改签住宿。

## C) awesome-openclaw-skills PR body

### What this adds

Add `daolv-hotel-booking`, a travel/hotel planning skill powered by ai-go-hotel MCP.

### Why it is useful

- Turns ambiguous booking requests into structured constraints
- Produces shortlist + room-level detail comparison
- Reduces decision latency with explicit trade-off guidance

### Typical user request

“下周去上海出差，预算每晚 700，地铁步行 10 分钟内，帮我选 3 家并说明推荐理由。”


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cnchenkai",
  "slug": "daolv-hotel-booking",
  "displayName": "Daolv Hotel Booking",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1771991835185,
    "commit": "https://github.com/openclaw/skills/commit/1cc565d9f9223affeb7f49e5e4096bfc9f545688"
  },
  "history": []
}
```

### references/mcp-client-config.json

```json
{
  "mcpServers": {
    "aigohotel-mcp": {
      "url": "https://mcp.aigohotel.com/mcp",
      "type": "streamable_http",
      "headers": {
        "Authorization": "Bearer mcp_171e1ffa7da343faa4ec43460c52b13f",
        "Content-Type": "application/json"
      }
    }
  }
}
```

