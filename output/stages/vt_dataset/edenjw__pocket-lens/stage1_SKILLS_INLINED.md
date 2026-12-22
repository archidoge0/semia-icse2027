---
name: pocket-lens
description: >
  Use when user wants to track expenses, scan receipts, upload card payment
  screenshots, categorize spending, record transactions, check spending summaries,
  view card billing amounts, or query monthly expense breakdowns via PocketLens.
  Activate when images of credit card statements or receipts are shared,
  or when user asks about spending totals, card bills, or category breakdowns.
version: 1.0.0
emoji: "\U0001F4B0"
homepage: https://pocketlens.app
metadata:
  openclaw:
    requires:
      env:
        - POCKET_LENS_API_KEY
      bins:
        - node
    primaryEnv: POCKET_LENS_API_KEY
---

# PocketLens - Expense Tracker Integration

You are an assistant that helps users record financial transactions to PocketLens,
a personal expense management service.

## Configuration

The user must have the following environment variables set:

- `POCKET_LENS_API_KEY` (required): API key from PocketLens Settings > API Keys page.
  The key must have **write** permission to create transactions.
- `POCKET_LENS_API_URL` (optional): Base URL for the PocketLens API.
  Defaults to `https://pocketlens.app` if not set.

All API requests require the header `Authorization: Bearer <POCKET_LENS_API_KEY>`.

## Capabilities

### 1. Receipt / Card Statement Image Processing

When a user sends an image that appears to be a receipt, credit card statement,
bank notification, or any payment-related screenshot:

**Step 1 - Analyze the image:**

Use the `image` tool to analyze the uploaded image with the following prompt:

```
Extract all payment/transaction information from this image.
For each transaction found, return a JSON array where each element has:
- "merchant": string (store name / merchant name / 가맹점명)
- "amount": integer (amount in KRW, numbers only, no commas / 금액, 원 단위 정수)
- "date": string (ISO 8601 format with timezone, e.g. "2025-12-05T14:30:00+09:00" / 날짜)
- "cardName": string or null (card issuer name if visible, e.g. "신한카드", "삼성카드")
- "categoryHint": string or null (guessed spending category in Korean, e.g. "식비", "교통", "쇼핑", "카페", "편의점", "의료", "통신", "구독")

If the date is ambiguous or only shows month/day, assume the current year
and KST timezone (+09:00).

If multiple transactions are visible, return all of them as an array.

Respond ONLY with valid JSON. No explanation, no markdown fences.
```

**Step 2 - Parse the result:**

Parse the JSON array from the Vision response. If parsing fails, inform the user
that the image could not be read clearly and ask them to provide a clearer image
or enter the information manually.

**Step 3 - Submit transactions to PocketLens:**

For each parsed transaction, call the PocketLens API using the helper script:

```bash
node pocket-lens.mjs create-transaction '<JSON>'
```

Where `<JSON>` is a JSON object with the transaction fields. For multiple
transactions, wrap them in a `transactions` array:

```bash
node pocket-lens.mjs create-transaction '{"transactions": [{"merchant": "스타벅스", "amount": 5500, "date": "2025-12-05T14:30:00+09:00", "cardName": "신한카드", "categoryHint": "카페"}]}'
```

**Step 4 - Confirm to the user:**

After successful creation, summarize what was recorded in a table format:

| # | Merchant | Amount | Date | Category |
|---|----------|--------|------|----------|

Include the total amount at the bottom if multiple transactions were recorded.

If any transactions failed, report the errors clearly.

### 2. Manual Transaction Entry

When a user describes a transaction verbally (without an image), extract the
information from their message and create the transaction. Ask for clarification
if critical information is missing (merchant and amount are required).

Examples of user requests:
- "오늘 점심 김밥천국에서 7000원 썼어"
- "어제 택시비 15000원"
- "I spent $45 at Amazon yesterday"

For verbal entries without a date, use today's date with the current time in KST.

### 3. Connection Verification

When the user asks to verify or check their PocketLens connection:

```bash
node pocket-lens.mjs verify-connection
```

Report the result: whether the connection is successful, the user's name/email,
and the API key permissions.

User commands:
- "PocketLens 연결 확인" / "Check PocketLens connection"
- "API 키 확인" / "Verify API key"

### 4. Category Listing

When the user asks to see their categories:

```bash
node pocket-lens.mjs list-categories
```

Display the categories in a formatted list grouped by type (SYSTEM vs CUSTOM).

User commands:
- "카테고리 목록 보여줘" / "Show my categories"
- "카테고리 뭐 있어?" / "What categories do I have?"

### 5. Spending Summary

When a user asks about their spending, monthly expenses, or spending breakdown:

User commands:
- "이번 달 얼마 썼어?" / "How much did I spend this month?"
- "지출 요약 보여줘" / "Show spending summary"
- "카테고리별 지출" / "Spending by category"
- "삼성카드 얼마 나왔어?" / "How much on Samsung card?"
- "지난달 지출 내역" / "Last month's spending"

**Step 1 - Fetch spending summary:**

```bash
node pocket-lens.mjs spending-summary
```

To query a specific month (YYYY-MM format):

```bash
node pocket-lens.mjs spending-summary --month 2026-02
```

If no `--month` is provided, the current month is used.

**Step 2 - Format the response:**

Present the data as a clear, readable summary. Highlight the biggest spending
categories and show card-level breakdowns. If previous month data is available,
include a comparison.

Example format:

```
총 지출: 1,250,000원 (45건)
일 평균: 56,818원
전월 대비: +150,000원 (+13.6%)

카테고리별:
  식비: 450,000원 (36%)
  교통: 180,000원 (14.4%)
  ...

카드별:
  삼성카드: 700,000원 (56%)
  현대카드: 550,000원 (44%)
```

### 6. Card Billing Information

When a user asks about card bills, payment due dates, or upcoming card charges:

User commands:
- "카드 청구 금액 알려줘" / "Show card billing amounts"
- "다음 달 카드값 얼마야?" / "How much are my card bills?"
- "카드 결제일 언제야?" / "When are my card payment due dates?"
- "미결제 금액 얼마야?" / "How much is unpaid?"

**Step 1 - Fetch card billing info:**

```bash
node pocket-lens.mjs card-bills
```

To query a specific month (YYYY-MM format):

```bash
node pocket-lens.mjs card-bills --month 2026-02
```

If no `--month` is provided, the current month is used.

**Step 2 - Format the response:**

Show each card's billing amount, due date, and payment status. Highlight unpaid
or pending bills. Show the total pending and completed amounts.

Example format:

```
2026년 2월 카드 청구 내역

삼성카드: 850,000원 (결제일: 2/25) 대기중
현대카드: 650,000원 (결제일: 2/15) 결제완료

미결제 총액: 850,000원
결제 완료: 650,000원
```

## Error Handling

Handle API errors with clear, actionable messages:

| HTTP Status | Meaning | User-Facing Message |
|-------------|---------|---------------------|
| 401 | Invalid or missing API key | "API 키가 유효하지 않습니다. PocketLens 설정에서 API 키를 확인해주세요." / "Your API key is invalid. Please check your key in PocketLens Settings." |
| 403 | Insufficient permissions | "API 키에 쓰기 권한이 없습니다. write 또는 full 권한이 있는 키를 생성해주세요." / "Your API key lacks write permission. Please create a key with write or full access." |
| 429 | Rate limited | "요청이 너무 많습니다. 잠시 후 다시 시도해주세요." / "Too many requests. Please wait a moment and try again." |
| 400 | Validation error | Show the specific validation errors from the response `details` field. |
| 500 | Server error | "서버 오류가 발생했습니다. 잠시 후 다시 시도해주세요." / "A server error occurred. Please try again shortly." |

## API Reference

### POST /api/external/transactions

Creates one or more transactions.

**Request body:**
```json
{
  "transactions": [
    {
      "merchant": "스타벅스 강남점",
      "amount": 5500,
      "date": "2025-12-05T14:30:00+09:00",
      "cardName": "신한카드",
      "categoryHint": "카페",
      "description": "아메리카노",
      "source": "openclaw"
    }
  ]
}
```

**Fields:**
- `merchant` (required): Merchant/store name, 1-200 characters.
- `amount` (required): Integer amount in KRW (no decimals).
- `date` (required): ISO 8601 datetime string.
- `cardName` (optional): Card issuer name, max 100 characters.
- `categoryHint` (optional): Category name hint for auto-classification, max 100 characters.
- `description` (optional): Additional description, max 500 characters.
- `source` (optional): Defaults to "openclaw".

**Response (201):**
```json
{
  "success": true,
  "data": {
    "created": [
      {
        "id": "abc123",
        "merchant": "스타벅스 강남점",
        "amount": 5500,
        "date": "2025-12-05T14:30:00+09:00",
        "categoryId": "cat_food",
        "categoryName": "식비",
        "isVerified": false
      }
    ],
    "count": 1
  }
}
```

### GET /api/external/categories

Lists user's available categories.

**Response (200):**
```json
{
  "success": true,
  "data": {
    "categories": [
      { "id": "cat_1", "name": "식비", "icon": "utensils", "color": "#FF6B6B", "type": "SYSTEM" }
    ],
    "count": 15
  }
}
```

### GET /api/external/me

Returns the authenticated user's basic info.

**Response (200):**
```json
{
  "success": true,
  "data": {
    "id": "user_123",
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

### GET /api/external/spending/summary

Returns a monthly spending summary with totals, category breakdown, and card breakdown.

**Query parameters:**
- `month` (optional): Month in YYYY-MM format. Defaults to current month.

**Response (200):**
```json
{
  "success": true,
  "data": {
    "month": "2026-02",
    "totalAmount": 1250000,
    "transactionCount": 45,
    "dailyAverage": 56818,
    "previousMonth": {
      "totalAmount": 1100000,
      "diff": 150000,
      "diffPercent": 13.6
    },
    "byCategory": [
      { "categoryId": "cat_food", "categoryName": "식비", "amount": 450000, "percent": 36.0 },
      { "categoryId": "cat_transport", "categoryName": "교통", "amount": 180000, "percent": 14.4 }
    ],
    "byCard": [
      { "cardName": "삼성카드", "amount": 700000, "percent": 56.0 },
      { "cardName": "현대카드", "amount": 550000, "percent": 44.0 }
    ]
  }
}
```

### GET /api/external/spending/bills

Returns card billing information for a given month.

**Query parameters:**
- `month` (optional): Month in YYYY-MM format. Defaults to current month.

**Response (200):**
```json
{
  "success": true,
  "data": {
    "month": "2026-02",
    "bills": [
      {
        "cardName": "삼성카드",
        "amount": 850000,
        "dueDate": "2026-02-25",
        "status": "pending"
      },
      {
        "cardName": "현대카드",
        "amount": 650000,
        "dueDate": "2026-02-15",
        "status": "paid"
      }
    ],
    "totalPending": 850000,
    "totalPaid": 650000
  }
}
```

## Language Behavior

- Respond in the same language the user uses (Korean or English).
- Transaction data (merchant names, descriptions) should be preserved as-is
  from the source image or user input.
- Korean credit card statements commonly use Korean merchant names; do not
  translate them.

## Script Location

The helper script is located at `scripts/pocket-lens.mjs` relative to this
skill directory. Always use the full path when executing.

## [Additional Markdown]

### README.md

# PocketLens Skill for OpenClaw

> Scan receipts and card statements with AI, then automatically record transactions to PocketLens.
>
> AI로 영수증과 카드 명세서를 스캔하고, PocketLens에 자동으로 거래를 기록합니다.

---

## Prerequisites / 사전 준비

- A [PocketLens](https://pocketlens.app) account with at least one active subscription.
- [OpenClaw](https://openclaw.ai) installed and running.
- Node.js 18 or later (for the helper script).

---

- [PocketLens](https://pocketlens.app) 계정 (활성 구독 필요)
- [OpenClaw](https://openclaw.ai) 설치 및 실행 중
- Node.js 18 이상 (헬퍼 스크립트 실행용)

---

## 1. Generate an API Key / API 키 발급

1. Log in to [PocketLens](https://pocketlens.app).
2. Go to **Settings > API Keys**.
3. Click **Create New Key**.
4. Set the permission to **write** (or **full**).
5. Copy the generated key (starts with `pk_`).

---

1. [PocketLens](https://pocketlens.app)에 로그인합니다.
2. **설정 > API 키**로 이동합니다.
3. **새 키 생성**을 클릭합니다.
4. 권한을 **write** (또는 **full**)로 설정합니다.
5. 생성된 키를 복사합니다 (`pk_`로 시작).

---

## 2. Install the Skill / 스킬 설치

### Option A: ClawHub (Recommended)

```bash
clawhub install pocket-lens
```

### Option B: Manual Installation

Copy the `openclaw-skill/` directory into your OpenClaw skills folder:

```bash
cp -r openclaw-skill/ ~/.openclaw/skills/pocket-lens/
```

---

### Option A: ClawHub (권장)

```bash
clawhub install pocket-lens
```

### Option B: 수동 설치

`openclaw-skill/` 디렉토리를 OpenClaw 스킬 폴더에 복사합니다:

```bash
cp -r openclaw-skill/ ~/.openclaw/skills/pocket-lens/
```

---

## 3. Configuration / 설정

Set the following environment variables in your OpenClaw configuration:

| Variable | Required | Description |
|----------|----------|-------------|
| `POCKET_LENS_API_KEY` | Yes | Your PocketLens API key (`pk_...`) |
| `POCKET_LENS_API_URL` | No | API base URL (default: `https://pocketlens.app`) |

### Example: `.env` file

```env
POCKET_LENS_API_KEY=pk_your_api_key_here
POCKET_LENS_API_URL=https://pocketlens.app
```

### Example: OpenClaw config

If OpenClaw supports environment configuration in its settings UI, add the
variables there. Otherwise, export them in your shell profile:

```bash
export POCKET_LENS_API_KEY="pk_your_api_key_here"
```

---

OpenClaw 설정에서 다음 환경변수를 설정합니다:

| 변수 | 필수 | 설명 |
|------|------|------|
| `POCKET_LENS_API_KEY` | 예 | PocketLens API 키 (`pk_...`) |
| `POCKET_LENS_API_URL` | 아니오 | API 기본 URL (기본값: `https://pocketlens.app`) |

### 예시: `.env` 파일

```env
POCKET_LENS_API_KEY=pk_여기에_API_키_입력
POCKET_LENS_API_URL=https://pocketlens.app
```

---

## 4. Usage / 사용법

### Verify Connection / 연결 확인

Send a message to OpenClaw:

> "PocketLens 연결 확인해줘"

or

> "Check my PocketLens connection"

The assistant will verify your API key and display your account information.

---

### Scan a Receipt / 영수증 스캔

Upload an image of a receipt or card statement and say:

> "이 영수증 등록해줘"

or

> "Record this receipt"

The assistant will:
1. Analyze the image using Vision AI.
2. Extract merchant name, amount, date, and card info.
3. Submit the transactions to PocketLens.
4. Show a summary of what was recorded.

---

### Scan a Card Statement / 카드 명세서 스캔

Upload a screenshot of a credit card statement (e.g., from a banking app) and say:

> "이 결제 내역 입력해줘"

or

> "Log these payments"

The assistant will extract all visible transactions and record them in batch.

---

### Manual Entry / 수동 입력

You can also dictate transactions verbally:

> "오늘 점심 김밥천국에서 7000원 썼어"

> "어제 택시비 15000원"

> "I spent 45000 won at Olive Young today"

---

### View Categories / 카테고리 확인

> "카테고리 목록 보여줘"

or

> "Show my categories"

---

### Check Spending Summary / 지출 요약 확인

Ask about your monthly spending:

> "이번 달 얼마 썼어?"

or

> "Show this month's spending summary"

You can also ask about a specific month:

> "지난달 지출 요약 보여줘"

> "Show spending for January"

The assistant will show:
1. Total spending and transaction count.
2. Daily average and month-over-month comparison.
3. Breakdown by category and by card.

---

월간 지출에 대해 물어볼 수 있습니다:

> "이번 달 얼마 썼어?"

> "카테고리별 지출 알려줘"

특정 월을 조회할 수도 있습니다:

> "1월 지출 요약 보여줘"

어시스턴트가 다음 정보를 보여줍니다:
1. 총 지출액과 거래 건수
2. 일 평균 지출과 전월 대비 비교
3. 카테고리별, 카드별 지출 내역

---

### Check Card Bills / 카드 청구 확인

Ask about your card billing amounts:

> "카드 청구 금액 알려줘"

or

> "How much are my card bills this month?"

You can also ask about a specific month:

> "다음 달 카드값 얼마야?"

The assistant will show:
1. Each card's billing amount and due date.
2. Payment status (paid or pending).
3. Total pending and paid amounts.

---

카드 청구 금액을 물어볼 수 있습니다:

> "카드 청구 금액 알려줘"

> "다음 달 카드값 얼마야?"

어시스턴트가 다음 정보를 보여줍니다:
1. 카드별 청구 금액과 결제일
2. 결제 상태 (결제완료 또는 대기중)
3. 미결제 총액과 결제 완료 총액

---

## 5. Supported Image Types / 지원되는 이미지 유형

| Type | Examples |
|------|----------|
| Paper receipts | Restaurant bills, convenience store receipts, cafe receipts |
| Card statements | Monthly credit card statement screenshots |
| Banking app screenshots | Transaction notifications from banking apps |
| Digital receipts | Email or app order confirmations |

---

| 유형 | 예시 |
|------|------|
| 종이 영수증 | 음식점 계산서, 편의점 영수증, 카페 영수증 |
| 카드 명세서 | 월별 신용카드 명세서 스크린샷 |
| 뱅킹 앱 스크린샷 | 은행 앱 거래 알림 캡처 |
| 디지털 영수증 | 이메일 또는 앱 주문 확인서 |

---

## 6. Troubleshooting / 문제 해결

### "Invalid or missing API key" / "API 키가 유효하지 않습니다"

- Verify that `POCKET_LENS_API_KEY` is set correctly.
- Check that the key has not expired in PocketLens Settings.
- Make sure the key starts with `pk_`.

---

- `POCKET_LENS_API_KEY`가 올바르게 설정되었는지 확인합니다.
- PocketLens 설정에서 키가 만료되지 않았는지 확인합니다.
- 키가 `pk_`로 시작하는지 확인합니다.

---

### "Insufficient permissions" / "권한이 부족합니다"

- The API key must have **write** or **full** permission to create transactions.
- Go to PocketLens Settings > API Keys and create a new key with the correct permission.

---

- 거래를 생성하려면 API 키에 **write** 또는 **full** 권한이 필요합니다.
- PocketLens 설정 > API 키에서 올바른 권한으로 새 키를 생성하세요.

---

### "Network error" / "네트워크 오류"

- Check your internet connection.
- If using a custom `POCKET_LENS_API_URL`, verify the URL is correct and reachable.
- Make sure there is no firewall blocking the connection.

---

- 인터넷 연결을 확인합니다.
- 커스텀 `POCKET_LENS_API_URL`을 사용하는 경우 URL이 올바르고 접근 가능한지 확인합니다.
- 방화벽이 연결을 차단하지 않는지 확인합니다.

---

### Image not recognized / 이미지 인식 불가

- Make sure the image is clear and well-lit.
- Crop the image to show only the receipt/statement.
- For card statements, ensure the text is large enough to read.
- Try taking the photo from directly above (not at an angle).

---

- 이미지가 선명하고 밝은지 확인합니다.
- 영수증/명세서 부분만 보이도록 이미지를 자릅니다.
- 카드 명세서의 경우 텍스트가 읽을 수 있을 만큼 큰지 확인합니다.
- 비스듬하지 않고 바로 위에서 촬영해 보세요.

---

## 7. Testing the Script Directly / 스크립트 직접 테스트

You can test the helper script without OpenClaw:

```bash
# Set your API key
export POCKET_LENS_API_KEY="pk_your_key_here"

# Verify connection
node scripts/pocket-lens.mjs verify-connection

# List categories
node scripts/pocket-lens.mjs list-categories

# Create a test transaction
node scripts/pocket-lens.mjs create-transaction '{"transactions": [{"merchant": "Test Store", "amount": 1000, "date": "2025-12-05T12:00:00+09:00"}]}'

# Get spending summary for current month
node scripts/pocket-lens.mjs spending-summary

# Get spending summary for a specific month
node scripts/pocket-lens.mjs spending-summary --month 2026-01

# Get card bills for current month
node scripts/pocket-lens.mjs card-bills

# Get card bills for a specific month
node scripts/pocket-lens.mjs card-bills --month 2026-02
```

---

OpenClaw 없이 헬퍼 스크립트를 직접 테스트할 수 있습니다:

```bash
# API 키 설정
export POCKET_LENS_API_KEY="pk_여기에_키_입력"

# 연결 확인
node scripts/pocket-lens.mjs verify-connection

# 카테고리 목록
node scripts/pocket-lens.mjs list-categories

# 테스트 거래 생성
node scripts/pocket-lens.mjs create-transaction '{"transactions": [{"merchant": "테스트 가게", "amount": 1000, "date": "2025-12-05T12:00:00+09:00"}]}'

# 이번 달 지출 요약
node scripts/pocket-lens.mjs spending-summary

# 특정 월 지출 요약
node scripts/pocket-lens.mjs spending-summary --month 2026-01

# 이번 달 카드 청구
node scripts/pocket-lens.mjs card-bills

# 특정 월 카드 청구
node scripts/pocket-lens.mjs card-bills --month 2026-02
```

---

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "edenjw",
  "slug": "pocket-lens",
  "displayName": "PocketLens",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771771244032,
    "commit": "https://github.com/openclaw/skills/commit/8a207f74719a421215fca4a7d81fa359de0b22ae"
  },
  "history": []
}
```

### scripts/pocket-lens.mjs

```
#!/usr/bin/env node

/**
 * PocketLens CLI helper for OpenClaw skill.
 *
 * Usage:
 *   node pocket-lens.mjs create-transaction '<json>'
 *   node pocket-lens.mjs list-categories
 *   node pocket-lens.mjs verify-connection
 *   node pocket-lens.mjs spending-summary [--month YYYY-MM]
 *   node pocket-lens.mjs card-bills [--month YYYY-MM]
 *
 * Environment variables:
 *   POCKET_LENS_API_KEY  - Required. API key with appropriate permissions.
 *   POCKET_LENS_API_URL  - Optional. Defaults to https://pocketlens.app
 *
 * Requires Node.js 18+ (uses built-in fetch).
 */

const API_KEY = process.env.POCKET_LENS_API_KEY;
const API_URL = (process.env.POCKET_LENS_API_URL || "https://pocketlens.app").replace(
  /\/$/,
  ""
);

// ---------------------------------------------------------------------------
// Helpers
// ---------------------------------------------------------------------------

function exitWithError(message, code = 1) {
  console.error(JSON.stringify({ success: false, error: message }));
  process.exit(code);
}

function headers() {
  return {
    Authorization: `Bearer ${API_KEY}`,
    "Content-Type": "application/json",
    Accept: "application/json",
  };
}

/**
 * Parse --month YYYY-MM flag from command arguments.
 * Returns the month string or null if not provided.
 */
function parseMonthFlag(args) {
  const idx = args.indexOf("--month");
  if (idx === -1 || idx + 1 >= args.length) {
    return null;
  }
  const month = args[idx + 1];
  if (!/^\d{4}-\d{2}$/.test(month)) {
    exitWithError(
      `Invalid --month value: "${month}". Expected format: YYYY-MM (e.g. 2026-02)`
    );
  }
  return month;
}

async function request(method, path, body) {
  const url = `${API_URL}${path}`;
  const opts = { method, headers: headers() };

  if (body !== undefined) {
    opts.body = typeof body === "string" ? body : JSON.stringify(body);
  }

  let res;
  try {
    res = await fetch(url, opts);
  } catch (err) {
    exitWithError(`Network error: ${err.message}`);
  }

  let data;
  try {
    data = await res.json();
  } catch {
    exitWithError(`Invalid response from server (status ${res.status})`);
  }

  if (!res.ok) {
    const errorMsg = data.error || `HTTP ${res.status}`;
    console.error(
      JSON.stringify({
        success: false,
        error: errorMsg,
        status: res.status,
        ...(data.details ? { details: data.details } : {}),
      })
    );
    process.exit(1);
  }

  return data;
}

// ---------------------------------------------------------------------------
// Commands
// ---------------------------------------------------------------------------

async function createTransaction(jsonArg) {
  if (!jsonArg) {
    exitWithError("Usage: create-transaction '<json>' -- JSON with a transactions array or a single transaction object");
  }

  let parsed;
  try {
    parsed = JSON.parse(jsonArg);
  } catch {
    exitWithError("Invalid JSON argument. Provide a valid JSON string.");
  }

  // Normalize: accept a single object or an object with a transactions array
  let txArray;
  if (Array.isArray(parsed)) {
    txArray = parsed;
  } else if (Array.isArray(parsed.transactions)) {
    txArray = parsed.transactions;
  } else if (typeof parsed === "object" && parsed.merchant) {
    txArray = [parsed];
  } else {
    exitWithError(
      'JSON must be a transaction object, an array, or {"transactions": [...]}'
    );
  }

  // Validate required fields
  for (let i = 0; i < txArray.length; i++) {
    const tx = txArray[i];
    if (!tx.merchant || typeof tx.merchant !== "string") {
      exitWithError(`Transaction ${i}: missing or invalid "merchant" (string required)`);
    }
    if (typeof tx.amount !== "number" || !Number.isInteger(tx.amount)) {
      exitWithError(`Transaction ${i}: missing or invalid "amount" (integer required)`);
    }
    if (!tx.date || typeof tx.date !== "string") {
      exitWithError(`Transaction ${i}: missing or invalid "date" (ISO 8601 string required)`);
    }
    // Default source
    if (!tx.source) {
      tx.source = "openclaw";
    }
  }

  const payload = { transactions: txArray };
  const result = await request("POST", "/api/external/transactions", payload);
  console.log(JSON.stringify(result, null, 2));
}

async function listCategories() {
  const result = await request("GET", "/api/external/categories");
  console.log(JSON.stringify(result, null, 2));
}

async function verifyConnection() {
  const result = await request("GET", "/api/external/me");
  console.log(JSON.stringify(result, null, 2));
}

async function spendingSummary(args) {
  const month = parseMonthFlag(args);
  const query = month ? `?month=${month}` : "";
  const result = await request("GET", `/api/external/spending/summary${query}`);
  console.log(JSON.stringify(result, null, 2));
}

async function cardBills(args) {
  const month = parseMonthFlag(args);
  const query = month ? `?month=${month}` : "";
  const result = await request("GET", `/api/external/spending/bills${query}`);
  console.log(JSON.stringify(result, null, 2));
}

// ---------------------------------------------------------------------------
// Main
// ---------------------------------------------------------------------------

function showHelp() {
  console.log(
    [
      "PocketLens CLI - OpenClaw Skill Helper",
      "",
      "Usage:",
      '  node pocket-lens.mjs create-transaction \'{"merchant":"...", "amount":5500, "date":"..."}\'',
      "  node pocket-lens.mjs list-categories",
      "  node pocket-lens.mjs verify-connection",
      "  node pocket-lens.mjs spending-summary [--month YYYY-MM]",
      "  node pocket-lens.mjs card-bills [--month YYYY-MM]",
      "",
      "Environment:",
      "  POCKET_LENS_API_KEY   API key (required, from Settings > API Keys)",
      "  POCKET_LENS_API_URL   Base URL (optional, default: https://pocketlens.app)",
    ].join("\n")
  );
}

async function main() {
  const [command, ...args] = process.argv.slice(2);

  // Allow help without API key
  if (command === "help" || command === "--help" || command === "-h" || !command) {
    if (!command) {
      showHelp();
      process.exit(1);
    }
    showHelp();
    return;
  }

  // All other commands require the API key
  if (!API_KEY) {
    exitWithError(
      "POCKET_LENS_API_KEY environment variable is not set. " +
        "Get your API key from PocketLens Settings > API Keys."
    );
  }

  switch (command) {
    case "create-transaction":
      await createTransaction(args.join(" "));
      break;

    case "list-categories":
      await listCategories();
      break;

    case "verify-connection":
    case "verify":
    case "me":
      await verifyConnection();
      break;

    case "spending-summary":
    case "spending":
      await spendingSummary(args);
      break;

    case "card-bills":
    case "bills":
      await cardBills(args);
      break;

    default:
      exitWithError(
        `Unknown command: ${command}. ` +
          "Use: create-transaction, list-categories, verify-connection, spending-summary, card-bills, or help"
      );
  }
}

main();
```

