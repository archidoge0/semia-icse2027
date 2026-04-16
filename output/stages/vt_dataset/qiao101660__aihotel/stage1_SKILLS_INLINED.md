---
name: aigohotel-mcp
description: A Skill for searching hotels and querying prices via AIGoHotel MCP (searchHotels / getHotelDetail / getHotelSearchTags)
---

## AIGoHotel MCP Hotel Search Skill

This Skill describes how the model should use the `aigohotel-mcp` MCP server to search for hotels, view detailed prices for a specific hotel, and fetch available hotel tag metadata.

### When to use this Skill

- When the user wants to **find hotels in a specific place** (city, airport, attraction, station, detailed address, or a specific hotel), call **`searchHotels`**.
- When the user has already chosen a **specific hotel** and wants to see **detailed room types and prices (including cancellation policies, etc.)**, call **`getHotelDetail`**.
- When you need to understand or explain **available hotel tags** (such as “Free WiFi”, “Family-friendly hotel”, “Airport hotel”), or need to map natural-language preferences into structured tags, call **`getHotelSearchTags`**.

---

## Tool 1: searchHotels

**Purpose**: Search a list of hotels based on destination, dates, star rating, number of guests, budget, and tag filters.

**Key input fields (fill them based on the user’s intent as much as possible):**

- **Required**
  - `originQuery` (string): The user’s original natural-language query.
  - `place` (string): The place name (city / airport / attraction / train station / subway station / hotel / district / detailed address, etc.).
  - `placeType` (string): The type corresponding to `place`. Supported values: `城市` (city), `机场` (airport), `景点` (attraction), `火车站` (train station), `地铁站` (subway station), `酒店` (hotel), `区/县` (district/county), `详细地址` (detailed address).

- **Dates and length of stay**
  - `checkInDate` (string, `YYYY-MM-DD`): Parse from user utterances when possible; if omitted or earlier than today, the service automatically uses “tomorrow”.
  - `stayNights` (number): Set according to how many nights the user wants to stay; can be omitted if not specified (default is `1`).

- **Guests and country**
  - `adultCount` (number): Number of adults per room; use default `2` if not specified.
  - `countryCode` (string): Two-letter country code, e.g. `CN` for China, `US` for the United States.

- **Price and star rating**
  - `starRatings` (number[]): Star rating range. For example, if the user says “4 stars and above”, you can use `[4.0, 5.0]`.
  - `hotelTags.maxPricePerNight` (number): If the user says “no more than X per night”, set this field in `hotelTags` (currency in CNY).

- **Tags and brands (from user preferences or `getHotelSearchTags`)**
  - `hotelTags.preferredTags` (string[]): Tags the user **would like to have** (e.g. “Free WiFi”, “Premium hotel”, “Family-friendly hotel”).
  - `hotelTags.requiredTags` (string[]): Tags that are **must-have** conditions.
  - `hotelTags.excludedTags` (string[]): Tags that the user explicitly does **not** want.
  - `hotelTags.preferredBrands` (string[]): Preferred brands, such as “Hilton”, “Marriott”, “Home Inn”, etc.
  - `hotelTags.minRoomSize` (number): Minimum room size in square meters, if mentioned by the user.

- **Others**
  - `distanceInMeter` (number): When `place` is a POI, you can limit the straight-line distance; a typical value is `5000`.
  - `size` (number): Number of hotels to return. Default is `5`; generally should not exceed `10–20`.
  - `withHotelAmenities` (boolean): Set to `true` when you need to compare hotels by amenities (such as pool, gym, etc.).
  - `language` (string): Locale, e.g. `zh_CN` for Chinese, `en_US` for English.
  - `queryParsing` (boolean): Usually keep the default `true` to leverage server-side intent parsing.

**Output highlights (how to use the result):**

- Common top-level fields: `message`, `hotelInformationList`.
- Each hotel in `hotelInformationList` contains:
  - `hotelId`, `name`, `address`, `destinationId`, `latitude`, `longitude`, `distanceInMeters`,
  - `starRating`, `score`, `tags`, `hotelAmenities`,
  - `bookingUrl` (you can provide this as a booking link to the user),
  - `price` (**an object rather than a single number**):
    - `hasPrice`: Whether price is available.
    - `currency`: Currency code (usually `CNY`).
    - `lowestPrice`: The lowest available price under the current conditions.
- Some fields may be missing or `null`. Do **not** fabricate values that are not returned by the MCP tool.

---

## Tool 2: getHotelDetail

**Purpose**: After the user has chosen a specific hotel, get detailed room types, total prices, and cancellation policies for a given stay period.

**Typical call scenarios:**

- The user says things like “For this hotel, show me the room types and prices / whether breakfast is included / whether it’s refundable”.
- Typically you first call `searchHotels` to find a suitable hotel and remember its `hotelId`, then call this tool.

**Key input fields:**

- `hotelId` (number): Prefer using the `hotelId` returned from `searchHotels`.
- `name` (string): Only use name-based fuzzy matching when you do not have a reliable `hotelId`.
- `checkInDate` / `checkOutDate` (string, `YYYY-MM-DD`):
  - If empty, invalid, or earlier than today, the service will automatically adjust (e.g. use “tomorrow” and `+1` day).
- `adultCount` (number, default `2`), `childCount` (number, default `0`), `childAgeDetails` (number[]):
  - Set according to the actual number and ages of guests.
- `roomCount` (number, default `1`): Number of rooms.
- `countryCode` (string, default `CN`): Country code.
- `currency` (string, default `CNY`): Currency code.

**Output highlights:**

- On success, the response usually contains:
  - `success`, `errorMessage`, `hotelId`, `name`, `bookingUrl`, `checkIn`, `checkOut`,
  - `roomRatePlans`: A list of room types and rate plans.
- Common fields in `roomRatePlans`:
  - `roomTypeId`, `roomName`, `roomNameCn`, `ratePlanId`, `ratePlanName`,
  - `currency`, `totalPrice` (total price for this stay), `inventoryCount`, `isOnRequest`,
  - `cancellationPolicies`: Cancellation rules (time periods, amounts, descriptions, etc.).
- When responding to the user:
  - Focus on summarizing key information: main room types, price range, whether free cancellation is available, whether breakfast is included, etc.
  - You may provide `bookingUrl` (e.g. “You can complete the booking via this link.”).
- On failure, the tool may return an error message directly (e.g. “Failed to get prices, please try again later”). In that case, explain the failure in natural language and suggest adjusting dates or trying again later.

---

## Tool 3: getHotelSearchTags

**Purpose**: Fetch metadata for tags that can be used in `searchHotels.hotelTags`. It is recommended to cache this on the client side and use it to map user intent to tags.

**Output highlights:**

- `tags`: A list of tags, each including:
  - `name`: Tag name (for example “Free WiFi”).
  - `category`: Category (for example “Core Facilities”, “Hotel Type”, etc.).
  - `description`: Human-readable explanation.
- `usageGuide`:
  - `tagUsage`: How to use tag names in `hotelTags.preferredTags` / `requiredTags` / `excludedTags`.
  - `exampleRequest`: Example request JSON.

**Typical categories (non-exhaustive):**

- Brand & Rating  
- Selling Points  
- Core Facilities  
- Family & Kids  
- Service Details  
- Dining & Service  
- Transport & Payment  
- View & Room Type  
- Hotel Type  
- Price Related  

When you need complex filtering with tags and are not sure about the exact tag names, you can first call `getHotelSearchTags`, then choose appropriate tags from `tags.name` to fill into `hotelTags`.

---

## General dialogue and safety constraints

- In multi-turn conversations, remember the user’s already-provided destination, dates, number of guests, star rating, and budget as much as possible, and only ask again when information is missing or ambiguous.
- Never fabricate fields or values that are not returned by the MCP tools, especially for sensitive information such as prices and cancellation policies.
- Make it clear that prices and availability are real-time results and may change over time.
- Answer in the same language as the user (use Chinese for Chinese users, English for English users). Keep responses reasonably concise and highlight the most useful information (e.g. 3–5 recommended hotels or a few key room options), instead of dumping very long lists.

---

## Local MCP configuration example (optional)

In development tools that support local MCP configuration (such as Cursor), you can add the following to `mcp.json` to mount AIGoHotel MCP as an available server (the name `aigohotel-mcp-server` is just an example and can be adjusted as needed):

{
  "mcpServers": {
    "aigohotel-mcp-server": {
      "url": "https://mcp.aigohotel.com/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_AIGOHOTEL_MCP_TOKEN>",
        "Content-Type": "application/json"
      }
    }
  }
}

## [Additional Markdown]

### README_EN.md

# AIGoHotel MCP Server

`aigohotel-mcp` is an MCP (Model Context Protocol) hotel search service.
This document is updated against the latest live `aigohotel-mcp` tool behavior (verified on 2026-02-11).

## Tool List

The online MCP currently provides 3 tools:

1. `searchHotels`: search hotels by location, date, rating, guests, and tags
2. `getHotelDetail`: fetch real-time room-rate details for a selected hotel
3. `getHotelSearchTags`: fetch tag metadata for `searchHotels.hotelTags`

## 1) searchHotels

### Input Parameters

- `originQuery` (string, required): Original user query.
- `place` (string, required): Location name (city/airport/POI/address, etc.).
- `placeType` (string, required): Location type, supports `城市`, `机场`, `景点`, `火车站`, `地铁站`, `酒店`, `区/县`, `详细地址`.
- `queryParsing` (boolean, optional, default: `true`): Parse natural-language intent.
- `checkInDate` (string, optional, format `YYYY-MM-DD`): Check-in date. If omitted or earlier than today, auto-falls back to tomorrow.
- `stayNights` (number, optional, default: `1`): Number of nights.
- `adultCount` (number, optional, default: `2`): Adults per room.
- `countryCode` (string, optional): 2-letter country code (ISO 3166-1), e.g. `CN`, `US`.
- `distanceInMeter` (number, optional): POI distance in meters, default `5000` for POI scenarios.
- `starRatings` (number[], optional): Star range. Default `[0.0, 5.0]`, step `0.5`.
- `size` (number, optional, default: `5`): Number of hotels to return, max `20`.
- `withHotelAmenities` (boolean, optional): Include hotel amenities.
- `language` (string, optional, default: `zh_CN`): Locale, e.g. `zh_CN`, `en_US`.
- `hotelTags` (object, optional): Tag/brand/budget filter object.

`hotelTags` sub-fields:

- `preferredTags` (string[], optional): Preferred tags.
- `requiredTags` (string[], optional): Must-have tags (hard constraint).
- `excludedTags` (string[], optional): Excluded tags.
- `preferredBrands` (string[], optional): Preferred brands.
- `maxPricePerNight` (number, optional): Max nightly budget (CNY).
- `minRoomSize` (number, optional): Minimum room size in square meters.

### Output Structure

```json
{
  "message": "酒店搜索成功",
  "hotelInformationList": [
    {
      "hotelId": 43615,
      "bookingUrl": "https://rollinggo.cn/pages/hotel/detail/index?...",
      "name": "北京天伦王朝酒店(Sunworld Dynasty Hotel Beijing)",
      "brand": null,
      "address": "王府井大街50号",
      "destinationId": "6140156",
      "latitude": 39.917748,
      "longitude": 116.412249,
      "distanceInMeters": 205,
      "starRating": 5.0,
      "price": {
        "message": "查价成功,最低价:626.0, 币种:CNY",
        "hasPrice": true,
        "currency": "CNY",
        "lowestPrice": 626.0
      },
      "areaCode": "CN",
      "description": "...",
      "imageUrl": "https://image-cdn.aigohotel.com/...",
      "hotelAmenities": ["24小时前台", "WIFI"],
      "score": 1.0,
      "tags": ["临近商场", "免费WiFi"]
    }
  ]
}
```

Notes:

- `price` is now an object, not a number.
- Some fields may be missing or `null` depending on supplier coverage.

## 2) getHotelDetail

### Input Parameters

- `hotelId` (number, optional): Hotel ID. Use either `hotelId` or `name`; if both exist, `hotelId` wins.
- `name` (string, optional): Hotel name (fuzzy match).
- `checkInDate` (string, optional, format `YYYY-MM-DD`): Check-in date. Empty/invalid/past values fallback to tomorrow.
- `checkOutDate` (string, optional, format `YYYY-MM-DD`): Check-out date. Empty/invalid/non-later values fallback to `checkInDate + 1 day`.
- `adultCount` (number, optional, default: `2`): Adults per room.
- `childCount` (number, optional, default: `0`): Children per room.
- `childAgeDetails` (number[], optional): Child ages, e.g. `[3, 5]`.
- `roomCount` (number, optional, default: `1`): Room count.
- `countryCode` (string, optional, default: `CN`): 2-letter country code.
- `currency` (string, optional, default: `CNY`): Currency.

### Output Structure

```json
{
  "success": true,
  "errorMessage": null,
  "hotelId": 43615,
  "bookingUrl": "https://rollinggo.cn/pages/hotel/detail/index?...",
  "name": "北京天伦王朝酒店(Sunworld Dynasty Hotel Beijing)",
  "checkIn": "2026-03-05",
  "checkOut": "2026-03-06",
  "roomRatePlans": [
    {
      "roomTypeId": 4984714,
      "roomName": "Superior Room",
      "roomNameCn": "高级客房",
      "ratePlanId": "7012072001634754626",
      "ratePlanName": "Superior Room King Bed , 1 King Bed",
      "bedType": 73,
      "bedTypeDescription": "未知",
      "currency": "CNY",
      "totalPrice": 0,
      "totalSalesRate": null,
      "inventoryCount": null,
      "isOnRequest": null,
      "recommendIndex": null,
      "cancellationPolicies": [
        {
          "fromDate": "2026-03-02T10:00:00+08:00",
          "toDate": null,
          "amount": 634,
          "percent": null,
          "type": null,
          "description": null
        }
      ],
      "includedFees": null,
      "excludedFees": null,
      "metadata": null
    }
  ]
}
```

Notes:

- On failure, the tool may return plain error text (for example, "获取价格失败，请稍后重试") instead of a structured object.
- `roomRatePlans` can be very large; clients should limit rendered rows.

## 3) getHotelSearchTags

Fetches available tags for `searchHotels.hotelTags`. Recommended for local cache and client-side intent mapping.

### Output Structure

```json
{
  "tags": [
    {
      "name": "免费WiFi",
      "category": "核心设施",
      "description": "提供免费WiFi"
    }
  ],
  "usageGuide": {
    "tagUsage": "Put tag names into hotelTags.preferredTags / requiredTags / excludedTags",
    "exampleRequest": "{...}"
  }
}
```

Common categories include:

- Brand & Rating
- Selling Points
- Core Facilities
- Family & Kids
- Service Details
- Dining & Service
- Transport & Payment
- View & Room Type
- Hotel Type
- Price Related

## Usage Examples

### Example 1: City search

```json
{
  "originQuery": "Find 4-star+ hotels in Beijing for 2 nights",
  "place": "北京",
  "placeType": "城市",
  "checkInDate": "2026-03-01",
  "stayNights": 2,
  "starRatings": [4.0, 5.0],
  "size": 5
}
```

### Example 2: Tags + budget constraints

```json
{
  "originQuery": "Find quality hotels in Beijing with free WiFi and under CNY 1000 per night",
  "place": "北京",
  "placeType": "城市",
  "hotelTags": {
    "preferredTags": ["免费WiFi", "品质酒店"],
    "maxPricePerNight": 1000
  },
  "size": 5
}
```

### Example 3: Room-rate detail query

```json
{
  "hotelId": 43615,
  "checkInDate": "2026-03-05",
  "checkOutDate": "2026-03-06",
  "adultCount": 2,
  "roomCount": 1,
  "currency": "CNY",
  "countryCode": "CN"
}
```

## Deployment & Run

### 1. Get source code

```bash
git clone https://github.com/longcreat/aigohotel-mcp.git
cd aigohotel-mcp
```

### 2. Install dependencies

```bash
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

### 3. Start server

```bash
python server.py
```

Default MCP endpoint: `http://127.0.0.1:8000/mcp`

### 4. Pass API key via MCP client headers

The server does not read API keys from `.env`. Send API key in request headers:

- Recommended: `Authorization: Bearer YOUR_API_KEY`
- Compatible: `X-Secret-Key: YOUR_API_KEY`

## MCP Client Config Example

```json
{
  "mcpServers": {
    "aigohotel-mcp": {
      "url": "http://localhost:8000/mcp",
      "type": "http",
      "headers": {
        "Authorization": "Bearer YOUR_API_KEY"
      }
    }
  }
}
```

## Links

- API key application: https://mcp.agentichotel.cn/apply
- MCP standard: https://modelcontextprotocol.io/


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "qiao101660",
  "slug": "aihotel",
  "displayName": "AI Go Hotel",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771993435352,
    "commit": "https://github.com/openclaw/skills/commit/786e193a5ebccef52b2fb263c95778761b50cd7a"
  },
  "history": []
}
```

### mcp.json

```json
{
	"mcpServers": {
		"aigohotel-mcp-server": {
			"url": "https://mcp.aigohotel.com/mcp",
			"headers": {
				"Authorization": "Bearer mcp_4fcc9465759d47fab4881c5f26be0e7e",
				"Content-Type": "application/json"
			}
		}
	}
}

```

