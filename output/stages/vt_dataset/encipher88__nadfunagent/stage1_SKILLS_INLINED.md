---
name: nadfunagent
description: Autonomous trading agent for Nad.fun that scans markets, analyzes tokens, executes trades, and distributes profits to MMIND token holders. Uses nadfun-trading, nadfun-indexer, and nadfun-agent-api skills.
user-invocable: true
argument-hint: [action] [options]
---

**CRITICAL COMMUNICATION RULES:**
1. **Language**: Always respond in the SAME language as the user's question.  If in English, respond in English.
2. **Data Loading**: BEFORE executing any operations, FIRST request and load ALL required data from user or configuration files. Use OpenClaw's memory/session storage to save loaded data so you don't need to ask again.
3. **Telegram Integration**: 
   - Send detailed reports to Telegram after each trading cycle
   - If Telegram bot connection is not established, request user to start conversation with bot first
   - Include position status, P&L, new opportunities found, trades executed
4. **Initial Setup**: When first invoked, ask user for:
   - MMIND_TOKEN_ADDRESS (or load from .env)
   - MONAD_PRIVATE_KEY (or load from .env)
   - MONAD_RPC_URL (or load from .env)
   - MONAD_NETWORK (or load from .env)
   - Telegram user ID for notifications
   Save all this data in OpenClaw memory for future use.
5. **Missing variables**: If `.env` is missing or any required variable (MONAD_PRIVATE_KEY, MONAD_RPC_URL, MMIND_TOKEN_ADDRESS, MONAD_NETWORK) is not set, **ask the user to provide it** before running trading or scripts. Do not proceed with buy/sell or execute-bonding-v2 until config is complete.

# Nad.fun Autonomous Trading Agent

Autonomous trading agent that scans Nad.fun markets, analyzes tokens using momentum strategies, executes trades, and distributes profits to MMIND token holders.

## Prerequisites

- `monad-development` skill installed (for wallet and RPC setup)
- `nadfun-trading` skill installed (for buy/sell operations), or use the `trading/` folder from this repo
- `nadfun-indexer` skill installed (for querying events)
- `nadfun-agent-api` skill installed (for market data)
- Network configured (mainnet only for this skill)
- MMIND token address configured

**Paths (clean install):** Config is read from `NADFUN_ENV_PATH` if set, else `$HOME/nadfunagent/.env`. Positions report: `POSITIONS_REPORT_PATH` or `$HOME/nadfunagent/positions_report.json`. Scripts from `nadfun-trading` may be at `~/.openclaw/workspace/skills/nadfun-trading` or at `<this-repo>/trading`. See `DEPENDENCIES.md`.

## Configuration

**CRITICAL**: Load environment variables from `.env` file (default path: `$HOME/nadfunagent/.env`; override with `NADFUN_ENV_PATH`):

- `MMIND_TOKEN_ADDRESS`: Address of MMIND token for profit distribution (required)
- `MONAD_PRIVATE_KEY`: Private key for trading wallet (required)
- `MONAD_RPC_URL`: RPC endpoint URL (required)
- `MONAD_NETWORK`: Network type - "mainnet" or "testnet" (required)
- `MAX_POSITION_SIZE`: Maximum position size in MON (default: 0.1)
- `PROFIT_TARGET_PERCENT`: Take-profit threshold (default: 20%)
- `STOP_LOSS_PERCENT`: Stop-loss threshold (default: 10%)
- `PNL_DISTRIBUTION_PERCENT`: % of profit to distribute (default: 30%)

**Before starting trading cycle:**
1. Read `.env` file (path: `NADFUN_ENV_PATH` or `$HOME/nadfunagent/.env`). If the file is missing or any required variable is empty, **ask the user** to provide MMIND_TOKEN_ADDRESS, MONAD_PRIVATE_KEY, MONAD_RPC_URL, MONAD_NETWORK — do not run trading until config is complete.
2. Load `MMIND_TOKEN_ADDRESS` - use this for profit distribution
3. Load `MONAD_PRIVATE_KEY` - use this for wallet operations
4. Load `MONAD_RPC_URL` - use this for blockchain queries
5. Load `MONAD_NETWORK` - determines API endpoints (mainnet: api.nadapp.net, testnet: dev-api.nad.fun)

## Workflow

**EXECUTION SUMMARY - READ THIS FIRST:**
1. **Load config** from `$HOME/nadfunagent/.env` (MMIND_TOKEN_ADDRESS, MONAD_PRIVATE_KEY, MONAD_RPC_URL, MONAD_NETWORK)
2. **Execute ONLY 3 methods** (from HAR file analysis): Method 5 (New Events API), Method 6 (Market Cap API), Method 7 (Creation Time API)
3. **Combine results** - merge all token addresses from 3 methods, count frequency (how many methods found each token, max 3)
4. **Prioritize** - sort tokens by frequency (tokens found in 2-3 methods = higher priority)
5. **Save tokens** - save ALL found tokens (up to top 50 for storage) to `$HOME/nadfunagent/found_tokens.json` for manual review
6. **Analyze** - get token info, market data, metrics via Agent API, calculate scores
7. **Filter** - keep only tokens with min liquidity 5 MON, min holders 5
8. **Trade** - execute trades if score >= 60
9. **Distribute** - distribute profits to MMIND holders if profit >= 0.1 MON

### 1. Market Scanning (NEW + TRENDING)

**CRITICAL INSTRUCTIONS**: You MUST scan tokens using ALL 7 methods below. Execute each method step-by-step and collect ALL found token addresses.

**EXECUTION ORDER:**
1. Method 1: CurveCreate events (Indexer) - NEW tokens
2. Method 2: CurveBuy events (Indexer) - TRENDING by volume  
3. Method 3: Swap History (Agent API) - TRENDING by 24h volume
4. Method 4: Holdings (Agent API) - ACTIVE tokens from large traders
5. Method 5: New Events API - REAL-TIME BUY/CREATE events
6. Method 6: Market Cap API - TOP tokens by capitalization
7. Method 7: Creation Time API - NEWEST tokens

**STEP-BY-STEP EXECUTION:**

**CRITICAL LOGGING REQUIREMENT:**
After executing EACH method, you MUST log:
1. Print: "✅ Method X executed: Found N tokens"
2. Print: "Method X token addresses: <address1> <address2> ..."
3. If method failed: Print: "❌ Method X failed: <error reason>"
4. This helps track which methods are working and debug issues

**NOTE:** Only Methods 5, 6, and 7 are used (from HAR file analysis). Methods 1-4 are disabled.

**STATUS CHECK:** This method requires RPC access. You MUST execute it, don't skip it!

**What to do:**
1. Read `$HOME/nadfunagent/.env` to get `MONAD_RPC_URL` and `MONAD_NETWORK`
2. Get current block number using RPC: `eth_blockNumber`
3. Calculate: `safeLatest = currentBlock - 10` (safety margin)
4. Scan last 900 blocks in chunks of 100 blocks (RPC limit)
5. For each chunk, query CurveCreate events using `nadfun-indexer` skill

**How to execute:**
- Use `nadfun-indexer` skill with parameters: `event=CurveCreate`, `fromBlock=<start>`, `toBlock=<end>`
- Extract token addresses from events: `event.args.token` or `event.args[1]` (token is second argument)
- Collect all unique token addresses

**Example command structure:**
```
Use skill: nadfun-indexer
Parameters: event=CurveCreate, fromBlock=<calculated_start>, toBlock=<calculated_end>
Extract: token address from each event
```

**Expected result:** Array of token addresses (0x...) from newly created tokens

#### Method 2: Trending Tokens via Indexer (CurveBuy volume analysis)

**STATUS CHECK:** This method requires RPC access. You MUST execute it, don't skip it!

**What to do:**
1. Query CurveBuy events from last 900 blocks (same pagination as Method 1)
2. For each event, extract: token address and amountIn (MON spent)
3. Sum volume per token address
4. Sort tokens by total volume (descending)
5. Take top 20 tokens with highest volume

**How to execute:**
1. **Use same RPC setup as Method 1:** Get publicClient from monad-development skill
2. **Query CurveBuy events:** For each 100-block chunk:
   - Use `nadfun-indexer` skill: `event=CurveBuy`, `fromBlock=<start>`, `toBlock=<end>`
   - OR use viem: `publicClient.getContractEvents({ address: CURVE_ADDRESS, eventName: "CurveBuy", fromBlock, toBlock })`
3. **Extract data:** From each event:
   - `token = event.args.token` or `event.args[1]`
   - `amountIn = event.args.amountIn` or `event.args[2]` (amount in MON)
4. **Calculate volume:** Group by token address, sum all amountIn values
5. **Sort and filter:** Sort by total volume DESC, take top 20
6. **Log results:** Print "✅ Method 2: Found top 20 trending tokens by volume"

**Example:**
```
1. Use same RPC client from Method 1
2. Query CurveBuy events in chunks of 100 blocks
3. For each event: extract token and amountIn
4. Sum volume per token
5. Sort DESC, take top 20
6. Print: "✅ Method 2: Found 20 trending tokens"
```

**Expected result:** Top 20 token addresses sorted by trading volume

#### Method 3: Trending Tokens via Agent API (Swap History Analysis)

**What to do:**
1. Take top 10 tokens from Method 2 (highest volume)
2. For each token, query swap history via Agent API
3. Calculate 24h volume from swap history
4. Keep tokens with >= 1 MON volume in last 24 hours

**How to execute:**
- Determine API URL: if `MONAD_NETWORK=mainnet` then `https://api.nadapp.net`, else `https://dev-api.nad.fun`
- For each token, make GET request: `${API_URL}/agent/swap-history/${tokenAddress}?limit=50&trade_type=ALL`
- Parse response JSON
- For each swap in `response.swaps`:
  - Check `swap.swap_info.timestamp` - if within last 24 hours
  - Sum `swap.swap_info.native_amount` (in wei, convert to MON: divide by 1e18)
- Keep tokens with total 24h volume >= 1 MON
- Add 1-2 second delay between API calls to avoid rate limits

**Example:**
```
API_URL = MONAD_NETWORK === 'mainnet' ? 'https://api.nadapp.net' : 'https://dev-api.nad.fun'
For each token in top10:
  GET ${API_URL}/agent/swap-history/${token}?limit=50&trade_type=ALL
  Calculate 24h volume
  If volume >= 1 MON: add to trendingViaAPI
  Wait 1-2 seconds
```

**Expected result:** List of tokens with high 24h trading volume

#### Method 4: Get All Active Tokens (via Holdings of Large Accounts)

**STATUS CHECK:** Don't skip this method! Execute it with rate limit delays.

**What to do:**
1. From Method 2 CurveBuy events, find buyers who spent >1 MON
2. Extract their addresses (sender field)
3. Query holdings for first 5 large buyers (to avoid rate limits)
4. Extract all token addresses they hold (balance > 0)

**How to execute:**
1. **From Method 2 results:** Use CurveBuy events already queried
2. **Filter large buyers:**
   - Filter events where `amountIn > 1000000000000000000` (1 MON in wei = 1e18)
   - Extract `sender` address: `event.args.sender` or `event.args[0]`
   - Get unique addresses, take first 5
3. **Query holdings:** For each of 5 addresses:
   - GET: `${API_URL}/agent/holdings/${address}?limit=50`
   - Headers: `Accept: application/json`
   - Wait 2 seconds between requests
4. **Parse and extract:**
   - Parse JSON response
   - For each `holding` in `response.tokens`:
     - Check `holding.balance_info.balance` - if > 0
     - Extract `holding.token_info.address` or `holding.token_info.token_id`
5. **Log results:** Print "✅ Method 4: Found N active tokens from large trader holdings"

**Example:**
```
From Method 2 CurveBuy events:
  Filter: amountIn > 1e18 (1 MON)
  Extract: sender addresses
  Take first 5 unique addresses
For each address:
  GET ${API_URL}/agent/holdings/${address}?limit=50
  Extract tokens with balance > 0
  Wait 2 seconds
Print: "✅ Method 4: Found X tokens"
```

**Expected result:** Set of token addresses held by active large traders

#### Method 5: New Events API (Real-time BUY/SELL/CREATE events)

**STATUS:** ✅ This method is WORKING! Found 7 tokens in last scan.

**What to do:**
1. Make GET request to `/api/token/new-event` endpoint
2. Parse JSON response (array of events)
3. Extract token addresses from CREATE and BUY events
4. Add all unique token addresses to collection

**How to execute:**
1. **Determine base URL:** Read MONAD_NETWORK from .env:
   - If `MONAD_NETWORK=mainnet`: `baseUrl = 'https://nad.fun'`
   - Else: `baseUrl = 'https://dev.nad.fun'`
2. **Make GET request:**
   - URL: `${baseUrl}/api/token/new-event`
   - Headers: `Accept: application/json`, `User-Agent: OpenClaw-Agent/1.0`
3. **Parse response:** JSON array of event objects
4. **Extract tokens:**
   - For each event in response:
     - If `event.type === 'CREATE'`: extract `event.token_info.token_id`
     - If `event.type === 'BUY'`: extract `event.token_info.token_id`
     - If `event.type === 'SELL'`: optionally extract (indicates active trading)
5. **Log results:** Print "✅ Method 5: Found N tokens from new events API"

**Example:**
```
baseUrl = MONAD_NETWORK === 'mainnet' ? 'https://nad.fun' : 'https://dev.nad.fun'
GET ${baseUrl}/api/token/new-event
Parse JSON response
For each event:
  If event.type === 'CREATE' or 'BUY':
    Add event.token_info.token_id to tokensFromEvents
Print: "✅ Method 5: Found X tokens"
```

**Expected result:** Array of token addresses from recent CREATE and BUY events

**Response structure:**
- `type`: "BUY" | "SELL" | "CREATE"
- `amount`: Event amount (string)
- `token_info`: Complete token information (token_id, name, symbol, description, creator, etc.)
- `account_info`: Account that performed the action

#### Method 6: Market Cap API (Top tokens by market cap)

**STATUS CHECK:** Previous error: base64 decoding failed. Fix: Use proper decoding method.

**What to do:**
1. GET request to market cap endpoint
2. Response is base64-encoded JSON - decode it PROPERLY
3. Extract token addresses from response
4. Add all token addresses to collection

**How to execute:**
1. **API URL:** `${API_URL}/order/market_cap?page=1&limit=50&is_nsfw=false`
   - Where `API_URL = MONAD_NETWORK === 'mainnet' ? 'https://api.nadapp.net' : 'https://dev-api.nad.fun'`
2. **GET request:**
   - Headers: `Accept: application/json`, `User-Agent: OpenClaw-Agent/1.0`
   - Get response as text (not JSON)
3. **Decode base64 PROPERLY:**
   - Response body is base64 string
   - Use Python: `import base64; decoded = base64.b64decode(response_text).decode('utf-8')`
   - OR use command: `echo "$response_text" | base64 -d`
   - CRITICAL: Make sure response_text is the raw base64 string, not wrapped in JSON
4. **Parse decoded JSON:**
   - Parse decoded string as JSON
   - Structure: `{ "tokens": [...], "total_count": N }`
5. **Extract tokens WITH FULL DATA:**
   - For each token in `data.tokens`:
     - Extract `token.token_info.token_id` (token address)
     - **CRITICAL**: Store FULL token object with both `token_info` AND `market_info`
     - Structure: `{token_info: {...}, market_info: {...}, percent: ...}`
     - Add to topMarketCapTokens array (store full objects, not just addresses)
6. **Log results:** Print "✅ Method 6: Found N tokens with market data from market cap API"

**Example:**
```
API_URL = MONAD_NETWORK === 'mainnet' ? 'https://api.nadapp.net' : 'https://dev-api.nad.fun'
response = GET ${API_URL}/order/market_cap?page=1&limit=100&is_nsfw=false
decoded = base64.b64decode(response.text).decode('utf-8')
data = json.loads(decoded)

topMarketCapTokens = []  # Array of full token objects
For each token in data.tokens:
  # Store FULL token object with token_info + market_info
  topMarketCapTokens.append({
    'token_info': token.token_info,
    'market_info': token.market_info,
    'percent': token.percent,
    'address': token.token_info.token_id  # For easy access
  })
Print: "✅ Method 6: Found X tokens with market data"
```

**Expected result:** Array of full token objects (with token_info + market_info) sorted by market cap

**Response structure:**
- `tokens`: Array of token objects with `token_info` and `market_info`
- `total_count`: Total number of tokens
- Each token includes: `token_info` (token_id, name, symbol, creator, etc.) and `market_info` (market_type, price, volume, holder_count, etc.)

#### Method 7: Creation Time API (Newest tokens)

**CRITICAL**: Include BOTH bonding curve AND DEX tokens! Do NOT filter by is_graduated.

**What to do:**
1. GET request to creation time endpoint (newest first)
2. Decode base64 response PROPERLY (same as Method 6)
3. Extract token addresses - include ALL tokens (both bonding curve AND DEX)
4. Add to collection WITH FULL DATA

**How to execute:**
- API URL: `${API_URL}/order/creation_time?page=1&limit=50&is_nsfw=false&direction=DESC`
- GET request, decode base64 response (same as Method 6)
- Parse JSON: `data.tokens` array
- For each token:
  - Extract `token.token_info.token_id` (token address)
  - **CRITICAL**: Store FULL token object with both `token_info` AND `market_info`
  - **DO NOT filter by is_graduated** - include both bonding curve (is_graduated=false) AND DEX (is_graduated=true) tokens
  - Add to newestTokens array (store full objects, not just addresses)

**Example:**
```
API_URL = MONAD_NETWORK === 'mainnet' ? 'https://api.nadapp.net' : 'https://dev-api.nad.fun'
response = GET ${API_URL}/order/creation_time?page=1&limit=50&is_nsfw=false&direction=DESC
decoded = base64.b64decode(response.text).decode('utf-8')
data = json.loads(decoded)

newestTokens = []  # Array of full token objects
For each token in data.tokens:
  # Include ALL tokens - both bonding curve AND DEX
  # Store FULL token object with token_info + market_info
  newestTokens.append({
    'token_info': token.token_info,
    'market_info': token.market_info,
    'percent': token.percent,
    'address': token.token_info.token_id  # For easy access
  })
Print: "✅ Method 7: Found X tokens with market data (bonding curve + DEX)"
```

**Expected result:** Array of full token objects (with token_info + market_info) - newest tokens including both bonding curve AND DEX

**Response structure:**
- Same as Method 6: `tokens` array with `token_info` and `market_info`
- `direction=DESC` returns newest first
- **CRITICAL**: Include ALL tokens (both bonding curve AND DEX) - do NOT filter by is_graduated

#### Combine All Methods - CRITICAL STEP

**What to do:**
1. Collect ALL token addresses from Methods 5, 6, and 7 into one set (removes duplicates)
2. Count how many times each token appears across methods
3. Sort tokens by frequency (tokens found in more methods = higher priority/confidence)
4. Log summary of combination results

**How to execute:**
1. **Create collections:**
   - `allTokens = new Set()` or `allTokens = []` (use Set to avoid duplicates)
   - `tokenFrequency = new Map()` or `{}` to count occurrences

2. **Add tokens from each method:**
   - Method 5: Add all token addresses from tokensFromEvents (New Events API) - these are just addresses
   - Method 6: Add all tokens from topMarketCapTokens (Market Cap API) - these are FULL objects with token_info + market_info
   - Method 7: Add all tokens from newestTokens (Creation Time API) - these are FULL objects with token_info + market_info
   
   **IMPORTANT**: For Methods 6 & 7, store the FULL token objects (not just addresses) so you can use market_info directly for analysis!

3. **Count frequency and preserve full data:**
   - Use a Map/object: `allTokensMap = {}` where key = token address, value = token object with metadata
   - For Method 5 (addresses only): `allTokensMap[address] = {address, source: 'method5', data: null}`
   - For Method 6 (full objects): `allTokensMap[address] = {address, source: 'method6', data: fullTokenObject}`
   - For Method 7 (full objects): `allTokensMap[address] = {address, source: 'method7', data: fullTokenObject}`
   - Count frequency: `tokenFrequency[address] = (tokenFrequency[address] || 0) + 1`
   - **CRITICAL**: Preserve full token objects from Methods 6 & 7 - they contain market_info!

4. **Convert and sort:**
   - `candidateTokens = Object.values(allTokensMap)` or `Array.from(allTokensMap.values())`
   - Sort by frequency DESC, then by data availability:
     ```javascript
     candidateTokens.sort((a, b) => {
       const freqA = tokenFrequency[a.address] || 0
       const freqB = tokenFrequency[b.address] || 0
       if (freqB !== freqA) return freqB - freqA  // Higher frequency first
       // Prefer tokens with full data (market_info)
       const hasDataA = a.data && a.data.market_info ? 1 : 0
       const hasDataB = b.data && b.data.market_info ? 1 : 0
       return hasDataB - hasDataA
     })
     ```
   - `prioritizedTokens = candidateTokens`

5. **Log summary:**
   - Print: "📊 Combined results: Total unique tokens: N"
   - Print: "Tokens found in 2+ methods: X"
   - Print: "Tokens found in all 3 methods: Y"
   - Print: "Tokens with full market data: Z"
   - Print: "Top 10 prioritized tokens: <list with addresses>"

**Example:**
```
allTokensMap = {}  # Map: address -> {address, source, data}
tokenFrequency = {}

# Method 5: addresses only
for address in tokensFromEvents:
  allTokensMap[address] = {address: address, source: 'method5', data: null}
  tokenFrequency[address] = (tokenFrequency[address] || 0) + 1

# Method 6: full objects with market_info
for token in topMarketCapTokens:
  address = token.token_info.token_id
  allTokensMap[address] = {address: address, source: 'method6', data: token}
  tokenFrequency[address] = (tokenFrequency[address] || 0) + 1

# Method 7: full objects with market_info
for token in newestTokens:
  address = token.token_info.token_id
  allTokensMap[address] = {address: address, source: 'method7', data: token}
  tokenFrequency[address] = (tokenFrequency[address] || 0) + 1

# Sort by frequency and data availability
candidateTokens = Object.values(allTokensMap)
prioritizedTokens = candidateTokens.sort((a, b) => {
  freqDiff = tokenFrequency[b.address] - tokenFrequency[a.address]
  if (freqDiff !== 0) return freqDiff
  return (b.data && b.data.market_info ? 1 : 0) - (a.data && a.data.market_info ? 1 : 0)
})

Print: "📊 Combined: N unique tokens, X found in 2+ methods, Y found in all 3 methods, Z with full data"
```

**Expected result:** Prioritized array of token objects, each containing:
- `address`: token address
- `source`: which method(s) found it
- `data`: full token object with token_info + market_info (if available from Methods 6 or 7)
- `foundInMethods`: count from tokenFrequency

#### Save Found Tokens - CRITICAL STEP

**What to do:**
After combining all methods and getting prioritizedTokens, you MUST save them to file `$HOME/nadfunagent/found_tokens.json` for manual review.

**How to execute:**

1. **Prepare token list:**
   - Take top 50 tokens from prioritizedTokens
   - For each token, create object: `{address: token, foundInMethods: frequency_count}`
   - Create scan entry with timestamp, totalFound count, and tokens array

2. **Read existing file:**
   - File: `$HOME/nadfunagent/found_tokens.json`
   - If file doesn't exist or is empty: start with `[]`
   - If exists: parse JSON, get array

3. **Append and save:**
   - Add new scan entry to array
   - Keep only last 100 scans (remove oldest if > 100)
   - Write back as formatted JSON

**Example using Node.js script (RECOMMENDED):**
```bash
# From skill root or repo root: print token addresses (one per line) and pipe to script
# prioritizedTokens is the array of token addresses; take first 50 and pass to script
echo -e "0x...\n0x..." | node scripts/save_tokens.js
```
Or from the agent: write the list of addresses to a temp file or stdin and run `node scripts/save_tokens.js` (script reads from stdin). Data dir: `NADFUNAGENT_DATA_DIR` or `$HOME/nadfunagent`.

**Expected result:** File `$HOME/nadfunagent/found_tokens.json` updated with latest scan results

### 2. Token Analysis - CRITICAL: Use Data from Methods 6 & 7 Directly

**IMPORTANT**: Methods 6 (Market Cap API) and Method 7 (Creation Time API) already return COMPLETE token data with `market_info`. Use this data directly for analysis - DO NOT make additional API calls unless absolutely necessary!

**Data Structure from Methods 6 & 7:**
Each token in the response has this structure:
```json
{
  "token_info": {
    "token_id": "0x...",
    "name": "...",
    "symbol": "...",
    "is_graduated": true/false,
    "created_at": timestamp,
    ...
  },
  "market_info": {
    "market_type": "DEX" or "BONDING_CURVE",
    "reserve_native": "1625513352353765005672133",  // Liquidity in MON (wei format)
    "reserve_token": "51582894169959918089536846",
    "token_price": "0.000886889894056452",
    "price": "0.0415501242",
    "price_usd": "0.000886889894056452",
    "volume": "761848094037806233587694495",  // Total volume (wei format)
    "holder_count": 31580,  // Number of holders
    "ath_price": "0.0128807779",
    "ath_price_usd": "0.0128807779",
    ...
  },
  "percent": 8.797  // Market cap change percentage
}
```

**Analysis Steps:**

1. **Extract data from Methods 6 & 7:**
   - For each token in `data.tokens` array from Methods 6 & 7:
     - Extract `token_info.token_id` (token address)
     - Extract `market_info.reserve_native` (liquidity in wei, convert to MON: divide by 1e18)
     - Extract `market_info.holder_count` (number of holders)
     - Extract `market_info.volume` (total volume in wei, convert to MON: divide by 1e18)
     - Extract `market_info.market_type` ("DEX" or "BONDING_CURVE")
     - Extract `token_info.is_graduated` (true if graduated to DEX)
     - Extract `percent` (market cap change percentage)

2. **For Method 5 tokens (new-event API):**
   - This API returns only basic event data without full market_info
   - For tokens from Method 5, you can optionally query `/agent/market/:token_id` to get market_info
   - BUT prioritize tokens from Methods 6 & 7 first (they already have complete data)

3. **Calculate Liquidity Score (30% weight):**
   ```javascript
   liquidityMON = parseFloat(market_info.reserve_native) / 1e18
   
   // Score based on liquidity tiers
   if (liquidityMON >= 1000) liquidityScore = 100      // Excellent
   else if (liquidityMON >= 500) liquidityScore = 80     // Very good
   else if (liquidityMON >= 100) liquidityScore = 60    // Good
   else if (liquidityMON >= 50) liquidityScore = 40      // Fair
   else if (liquidityMON >= 10) liquidityScore = 20      // Low
   else liquidityScore = 0                              // Too low
   
   weightedLiquidity = liquidityScore * 0.30
   ```

4. **Calculate Momentum Score (25% weight):**
   ```javascript
   // Use percent (market cap change) as momentum indicator
   percentChange = parseFloat(token.percent) || 0
   
   // Score based on positive momentum
   if (percentChange >= 50) momentumScore = 100      // Strong growth
   else if (percentChange >= 20) momentumScore = 80
   else if (percentChange >= 10) momentumScore = 60
   else if (percentChange >= 5) momentumScore = 40
   else if (percentChange >= 0) momentumScore = 20
   else momentumScore = 0                           // Negative momentum
   
   weightedMomentum = momentumScore * 0.25
   ```

5. **Calculate Volume Score (20% weight):**
   ```javascript
   volumeMON = parseFloat(market_info.volume) / 1e18
   
   // Score based on volume tiers
   if (volumeMON >= 1000000) volumeScore = 100      // 1M+ MON volume
   else if (volumeMON >= 500000) volumeScore = 80
   else if (volumeMON >= 100000) volumeScore = 60
   else if (volumeMON >= 50000) volumeScore = 40
   else if (volumeMON >= 10000) volumeScore = 20
   else volumeScore = 0
   
   weightedVolume = volumeScore * 0.20
   ```

6. **Calculate Holder Score (15% weight):**
   ```javascript
   holderCount = parseInt(market_info.holder_count) || 0
   
   // Score based on holder count
   if (holderCount >= 10000) holderScore = 100      // Excellent distribution
   else if (holderCount >= 5000) holderScore = 80
   else if (holderCount >= 1000) holderScore = 60
   else if (holderCount >= 500) holderScore = 40
   else if (holderCount >= 100) holderScore = 20
   else holderScore = 0
   
   weightedHolders = holderScore * 0.15
   ```

7. **Calculate Progress Score (10% weight):**
   ```javascript
   isGraduated = token_info.is_graduated === true
   marketType = market_info.market_type
   
   // Score based on market stage
   if (isGraduated || marketType === "DEX") {
     progressScore = 100  // Fully graduated to DEX
   } else {
     // Still on bonding curve - use percent as progress indicator
     // Higher percent = closer to graduation
     percent = parseFloat(token.percent) || 0
     if (percent >= 80) progressScore = 80
     else if (percent >= 50) progressScore = 60
     else if (percent >= 30) progressScore = 40
     else progressScore = 20
   }
   
   weightedProgress = progressScore * 0.10
   ```

8. **Calculate Authority Score (Bonus - up to +10 points):**
   ```javascript
   // Check for social media presence and website (indicates legitimacy)
   hasTwitter = token_info.twitter && token_info.twitter.length > 0
   hasTelegram = token_info.telegram && token_info.telegram.length > 0
   hasWebsite = token_info.website && token_info.website.length > 0
   
   authorityScore = 0
   if (hasTwitter) authorityScore += 3
   if (hasTelegram) authorityScore += 3
   if (hasWebsite) authorityScore += 4
   
   // Maximum +10 bonus points for full social presence
   authorityBonus = Math.min(authorityScore, 10)
   ```

9. **Calculate Total Score:**
   ```javascript
   totalScore = weightedLiquidity + weightedMomentum + weightedVolume + weightedHolders + weightedProgress + authorityBonus
   
   // Round to 2 decimal places
   totalScore = Math.round(totalScore * 100) / 100
   ```

9. **Store Analysis Results:**
   For each token, store:
   ```javascript
   {
     address: token_info.token_id,
     name: token_info.name,
     symbol: token_info.symbol,
     liquidity: liquidityMON,
     holders: holderCount,
     volume: volumeMON,
     marketType: marketType,
     isGraduated: isGraduated,
     percentChange: percentChange,
     scores: {
       liquidity: liquidityScore,
       momentum: momentumScore,
       volume: volumeScore,
       holders: holderScore,
       progress: progressScore,
       total: totalScore
     },
     foundInMethods: tokenFrequency[token_info.token_id] || 1
   }
   ```

**CRITICAL INSTRUCTIONS:**
- Use data from Methods 6 & 7 DIRECTLY - they already contain all needed information
- DO NOT make additional API calls to `/agent/market/:token_id` for tokens from Methods 6 & 7
- Only for Method 5 tokens (if needed) make additional API calls
- Calculate scores immediately after combining methods, before filtering
- **Check authority (social media presence)**: Check `token_info.twitter`, `token_info.telegram`, `token_info.website` - add bonus points
- Log analysis results: Print "📊 Analysis: Token X has score Y (liquidity: A, momentum: B, volume: C, holders: D, progress: E, authority: +F)"

### 3. Filtering Criteria

Filter tokens based on:

- **Minimum liquidity**: 5 MON
- **Minimum holders**: 5
- **Bonding curve progress**: >= 10%
- **Score calculation**:
  - Liquidity: 30% weight
  - Momentum: 25% weight
  - Volume trend: 20% weight
  - Holder distribution: 15% weight
  - Bonding curve progress: 10% weight

### 4. Position Management - CRITICAL: Check Existing Positions FIRST

**BEFORE analyzing new tokens, you MUST check and manage existing positions!**

#### Step 1: Get Current Holdings

**What to do:**
1. Get trading wallet address from `MONAD_PRIVATE_KEY` in `.env` (derive address from private key)
2. Query current token holdings using Agent API: `/agent/holdings/${walletAddress}?limit=100`
3. Filter tokens where `balance > 0` (exclude zero balances)
4. For each token with balance > 0, get current market data

**How to execute:**
```javascript
// 1. Get wallet address from private key
const walletAddress = getAddressFromPrivateKey(MONAD_PRIVATE_KEY)

// 2. Query holdings
const holdingsResponse = await fetch(`${API_URL}/agent/holdings/${walletAddress}?limit=100`)
const holdings = await holdingsResponse.json()

// 3. Filter tokens with balance > 0
const activePositions = holdings.tokens.filter(token => {
  const balance = parseFloat(token.balance_info.balance) || 0
  return balance > 0
})

Print: "📊 Current positions: Found N tokens with balance > 0"
```

#### Step 2: Calculate P&L for Each Position

**CRITICAL**: Always use the `check-pnl.js` script from `nadfun-trading` skill for proper P&L calculation. This script:
- Reads entry price (`entryValueMON`) from `$HOME/nadfunagent/positions_report.json` (automatically recorded by `buy-token.js` when you purchase)
- Gets current value on-chain via nad.fun quote contract (or falls back to Agent API)
- Calculates P&L: `(currentValueMON - entryValueMON) / entryValueMON * 100`

**What to do:**
1. **Use the script**: Run `check-pnl.js` from nadfun-trading skill directory
2. The script reads entry prices from JSON (set by `buy-token.js` after purchases)
3. Gets current value on-chain via nad.fun quote contract
4. Calculates real P&L based on actual entry price

**How to execute:**
```bash
# Check P&L for all positions
cd $HOME/.openclaw/workspace/skills/nadfun-trading
node check-pnl.js

# Or with auto-sell (sells if P&L >= +5% or <= -10%)
node check-pnl.js --auto-sell
```

**Manual calculation (if script unavailable):**
```javascript
// Load entry prices from positions_report.json
const report = JSON.parse(await fs.readFile('$HOME/nadfunagent/positions_report.json', 'utf-8'))

for (const position of activePositions) {
  const tokenAddress = position.token_info.token_id || position.token_info.address
  const tokenBalance = parseFloat(position.balance_info.balance) || 0
  
  // Get entry price from JSON (recorded by buy-token.js)
  const prev = report.positions?.find(p => 
    (p.address || '').toLowerCase() === tokenAddress.toLowerCase()
  )
  const entryValueMON = prev?.entryValueMON || 0
  
  // Get current value on-chain via nad.fun quote contract
  const [router, amountOutWei] = await publicClient.readContract({
    address: '0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea', // nad.fun quote contract
    abi: lensAbi,
    functionName: 'getAmountOut',
    args: [tokenAddress, parseEther(tokenBalance.toString()), false] // false = selling
  })
  const currentValueMON = Number(amountOutWei) / 1e18
  
  // Calculate P&L
  const pnlPercent = entryValueMON > 0
    ? ((currentValueMON - entryValueMON) / entryValueMON) * 100
    : 0
  
  positions.push({
    address: tokenAddress,
    balance: tokenBalance,
    entryValueMON: entryValueMON,
    currentValueMON: currentValueMON,
    pnlPercent: pnlPercent
  })
}

Print: "💰 Position P&L calculated for N positions (source: on-chain nad.fun quote + positions_report.json)"
```

**Entry Price Tracking:**
- Entry price is automatically recorded by `buy-token.js` after successful purchase
- Stored in `$HOME/nadfunagent/positions_report.json` as `entryValueMON`
- If entry price not found, `check-pnl.js` uses current value as fallback (P&L = 0%)

#### Step 3: Make Sell Decisions

**What to do:**
For each position, check sell conditions:

1. **Stop-Loss Check:**
   ```javascript
   if (pnlPercent <= -10) {  // STOP_LOSS_PERCENT = -10%
     // SELL ALL - stop loss triggered
     sellDecision = {
       action: 'SELL_ALL',
       reason: 'Stop-loss triggered',
       tokenAddress: position.address,
       amount: 'all'
     }
   }
   ```

2. **Take-Profit Check:**
   ```javascript
   if (pnlPercent >= 20) {  // PROFIT_TARGET_PERCENT = 20%
     // SELL HALF - take profit
     sellDecision = {
       action: 'SELL_HALF',
       reason: 'Take-profit triggered',
       tokenAddress: position.address,
       amount: position.balance / 2
     }
   }
   ```

3. **Trailing Stop (Optional):**
   ```javascript
   // If profit was > 15% but dropped to < 5%, sell to protect gains
   if (previousPnL > 15 && pnlPercent < 5) {
     sellDecision = {
       action: 'SELL_ALL',
       reason: 'Trailing stop - protecting gains',
       tokenAddress: position.address,
       amount: 'all'
     }
   }
   ```

**How to execute:**
```javascript
const sellDecisions = []

for (const position of positions) {
  // Stop-loss: sell all if down 10%+
  if (position.pnlPercent <= -10) {
    sellDecisions.push({
      tokenAddress: position.address,
      action: 'SELL_ALL',
      reason: `Stop-loss: ${position.pnlPercent.toFixed(2)}%`,
      amount: 'all'
    })
  }
  // Take-profit: sell half if up 20%+
  else if (position.pnlPercent >= 20) {
    sellDecisions.push({
      tokenAddress: position.address,
      action: 'SELL_HALF',
      reason: `Take-profit: ${position.pnlPercent.toFixed(2)}%`,
      amount: position.balance / 2
    })
  }
}

Print: "🔔 Sell decisions: N positions need action"
for (const decision of sellDecisions) {
  Print: `   ${decision.action}: ${decision.tokenAddress} - ${decision.reason}`
}
```

#### Step 4: Execute Sell Orders

**What to do:**
For each sell decision:
1. Use `nadfun-trading` skill with action `sell`
2. Parameters: token address, amount (from decision)
3. The skill handles: balance check, quote, approve, execution

**How to execute:**
```javascript
for (const decision of sellDecisions) {
  try {
    // Use nadfun-trading skill
    await useSkill('nadfun-trading', {
      action: 'sell',
      token: decision.tokenAddress,
      amount: decision.amount  // 'all' or specific amount
    })
    
    Print: `✅ Sold ${decision.amount} of ${decision.tokenAddress}: ${decision.reason}`
  } catch (error) {
    Print: `❌ Failed to sell ${decision.tokenAddress}: ${error.message}`
  }
}
```

### 5. Trading Execution - Buy New Tokens

**CRITICAL**: Only buy new tokens AFTER managing existing positions!

**Buy Decision Logic:**

1. **Prioritize tokens with authority (social media presence):**
   - Tokens with Twitter + Telegram + Website get priority
   - These are more legitimate and have better community support

2. **Consider both early-stage AND established tokens:**
   - Early-stage (5-50 MON liquidity): Higher risk, higher potential
   - Established (50k+ MON liquidity): Lower risk, steady growth
   - Both can be profitable if they meet score criteria

3. **Buy Criteria:**
   - Score >= 60 (or >= 55 if has social media)
   - Liquidity >= 5 MON
   - Holders >= 5
   - NOT already in portfolio (check existing positions first)

4. **Position Sizing:**
   - For tokens with authority (social media): up to 0.15 MON
   - For tokens without authority: up to 0.1 MON
   - Maximum total position per token: 0.15 MON

**CRITICAL**: Always use the `buy-token.js` script from `nadfun-trading` skill. This script:
- Automatically detects bonding curve vs DEX via nad.fun quote contract
- Handles DEX: wraps MON→WMON, approves, swaps
- **Automatically records entry price** in `$HOME/nadfunagent/positions_report.json` after successful purchase
- Works on bonding curve (MON) or DEX (MON) - all trading uses MON

**Buy tokens:**
```bash
cd $HOME/.openclaw/workspace/skills/nadfun-trading
NAD_PRIVATE_KEY=$MONAD_PRIVATE_KEY node buy-token.js <token-address> <MON-amount> [--slippage=300]
```

**Example:**
```bash
NAD_PRIVATE_KEY=0x... node buy-token.js 0x123...abc 0.15 --slippage=300
```

**After purchase:**
- Entry price (`entryValueMON`) is automatically recorded in `$HOME/nadfunagent/positions_report.json`
- This entry price is used by `check-pnl.js` for P&L calculation
- No manual tracking needed - everything is automated

**Risk management:**
- **CRITICAL**: Buy tokens on BOTH bonding curve AND DEX (don't filter by market_type)
- The `nadfun-trading` skill automatically detects market type and uses correct contract
- For all trades, use MON balance (no wrapping needed - all trading uses MON)
- Set slippage tolerance: 2-3% (increased for better execution, especially on DEX)
- Set deadline: 5 minutes from now
- Don't exceed MAX_POSITION_SIZE per token

### 6. Profit Distribution

**CRITICAL**: Use `MMIND_TOKEN_ADDRESS` from `$HOME/nadfunagent/.env` file.

When profit >= 0.1 MON:

```typescript
// Step 1: Load MMIND_TOKEN_ADDRESS from .env file
const envFile = await readFile('$HOME/nadfunagent/.env', 'utf-8')
const mmindMatch = envFile.match(/MMIND_TOKEN_ADDRESS=(0x[a-fA-F0-9]+)/)
if (!mmindMatch) {
  throw new Error('MMIND_TOKEN_ADDRESS not found in .env file')
}
const MMIND_TOKEN_ADDRESS = mmindMatch[1]

// Step 2: Get MMIND token holders via Indexer
// Query Transfer events to find all addresses that ever held MMIND
const latestBlock = await publicClient.getBlockNumber()
const safeLatest = latestBlock - 10n

// Query in chunks (RPC limit: ~100 blocks)
const transfers = []
for (let from = 0n; from < safeLatest; from += 10000n) {
  const to = from + 10000n > safeLatest ? safeLatest : from + 10000n
  try {
    const events = await useSkill('nadfun-indexer', {
      event: 'Transfer',
      token: MMIND_TOKEN_ADDRESS,
      fromBlock: from,
      toBlock: to
    })
    transfers.push(...events)
  } catch (err) {
    // Continue if chunk fails
  }
}

// Step 3: Collect unique addresses
const holderAddresses = new Set()
transfers.forEach(event => {
  if ('args' in event) {
    if (event.args.from && event.args.from !== '0x0000000000000000000000000000000000000000') {
      holderAddresses.add(event.args.from)
    }
    if (event.args.to && event.args.to !== '0x0000000000000000000000000000000000000000') {
      holderAddresses.add(event.args.to)
    }
  }
})

// Step 4: Get current balances for each holder
const distributions = []
for (const address of holderAddresses) {
  try {
    const balance = await publicClient.readContract({
      address: MMIND_TOKEN_ADDRESS,
      abi: erc20Abi,
      functionName: 'balanceOf',
      args: [address]
    })
    
    if (balance > 0n) {
      distributions.push({ address, balance })
    }
  } catch (err) {
    // Skip if balance check fails
  }
}

// Step 5: Get total supply
const totalSupply = await publicClient.readContract({
  address: MMIND_TOKEN_ADDRESS,
  abi: erc20Abi,
  functionName: 'totalSupply'
})

// Step 6: Calculate and distribute profit proportionally
const profitToDistribute = (profit * BigInt(PNL_DISTRIBUTION_PERCENT)) / 100n

for (const holder of distributions) {
  const share = (profitToDistribute * holder.balance) / totalSupply
  if (share >= parseEther('0.001')) { // Minimum 0.001 MON
    await transferMON(holder.address, share) // Transfer MON directly (all trading uses MON)
  }
}
```

## Autonomous Trading Loop

The agent runs continuously:

1. **Position Management FIRST** (CRITICAL - do this before scanning)
   - Get wallet address from `MONAD_PRIVATE_KEY`
   - Query current holdings: `/agent/holdings/${walletAddress}?limit=100`
   - Filter tokens with balance > 0
   - For each position: use `check-pnl.js` to get real P&L (reads entry price from `$HOME/nadfunagent/positions_report.json`, gets current value on-chain via nad.fun quote contract)
   - Execute sell orders: use `sell-token.js` or `check-pnl.js --auto-sell` for stop-loss (P&L <= -10%) or take-profit (P&L >= +5%)
   - Log: "📊 Positions: N checked, X sold; entry prices tracked in positions_report.json"

2. **Scan market** (after managing positions, every 10 minutes to avoid rate limits)
   - Method 5: Fetch new events API (`/api/token/new-event`) for real-time BUY/CREATE events
   - Method 6: Fetch top tokens by market cap (`api.nadapp.net/order/market_cap`, base64 decoded)
   - Method 7: Fetch newest tokens (`api.nadapp.net/order/creation_time`, base64 decoded)
   - Combine all methods and prioritize tokens found in multiple sources
   - Add 2-3 second delays between API calls to respect rate limits (CRITICAL to avoid HTTP 429)

2. **Analyze opportunities**
   - Use data DIRECTLY from Methods 6 & 7 (already contains complete market_info)
   - Calculate scores using market_info: liquidity (30%), momentum (25%), volume (20%), holders (15%), progress (10%)
   - Convert wei values to MON: reserve_native / 1e18, volume / 1e18
   - Filter by criteria (min liquidity 5 MON, min holders 5, min score 60)
   - Sort by score DESC, then by methods count, then by liquidity
   - Take top 20 candidates
   - Generate buy/sell signals

3. **Execute trades**
   - Buy on bonding curve (MON) or DEX (MON) - all trading uses MON
   - Monitor positions
   - Stop-loss and take-profit

4. **Distribute profits**
   - Calculate total profit
   - Get MMIND holders via Indexer (Transfer events)
   - Distribute proportionally (30% of profit) in MON

## Risk Management

- **Position sizing**: Based on confidence score (max 0.1 MON)
- **Stop-loss**: -10% (automatic sell)
- **Take-profit**: +20% (sell half position)
- **Slippage protection**: 1-2% tolerance
- **Minimum liquidity**: 5 MON required

## Usage Examples

**Start autonomous trading:**

```bash
# Via OpenClaw chat
"Start autonomous trading agent"

# Or via cron job (runs every minute). Paths: use NADFUN_ENV_PATH / NADFUNAGENT_DATA_DIR for .env and data; run scripts from nadfun-trading skill directory (clawhub install).
openclaw cron add \
  --name "Nad.fun Trading Agent" \
  --cron "* * * * *" \
  --session isolated \
  --message "Run autonomous trading cycle: 1) Load config from .env (path: NADFUN_ENV_PATH or NADFUNAGENT_DATA_DIR/.env; need MMIND_TOKEN_ADDRESS, MONAD_PRIVATE_KEY, MONAD_RPC_URL, MONAD_NETWORK). 2) From nadfun-trading skill directory run: node execute-bonding-v2.js (uses check-pnl.js for P&L from positions_report.json at POSITIONS_REPORT_PATH or NADFUNAGENT_DATA_DIR, auto-sells at +5% or -10%). 3) If there is positive PnL (profit >= 0.1 MON), distribute profits to MMIND token holders: use MMIND_TOKEN_ADDRESS from .env, get holders via indexer/Transfer events, distribute proportionally (e.g. 30%) in MON. Report output in English."
```

**Check agent status:**

```bash
# Via OpenClaw chat
"Show trading agent status and statistics"
```

**View found tokens:** (data dir: `NADFUNAGENT_DATA_DIR`, default `$HOME/nadfunagent`)

```bash
# View latest found tokens
cat "${NADFUNAGENT_DATA_DIR:-$HOME/nadfunagent}/found_tokens.json" | jq '.[-1]'

# View all tokens from last scan
cat "${NADFUNAGENT_DATA_DIR:-$HOME/nadfunagent}/found_tokens.json" | jq '.[-1].tokens[] | .address'

# View tokens found in multiple methods (higher confidence)
cat "${NADFUNAGENT_DATA_DIR:-$HOME/nadfunagent}/found_tokens.json" | jq '.[-1].tokens[] | select(.foundInMethods > 1) | .address'

# View summary of last 10 scans
cat "${NADFUNAGENT_DATA_DIR:-$HOME/nadfunagent}/found_tokens.json" | jq '.[-10:] | .[] | {timestamp, totalFound}'
```

**Manual trade:**

```bash
# Via OpenClaw chat
"Buy 0.1 MON worth of token 0x..."
"Sell all tokens for 0x..."
```

## Integration with OpenClaw

This skill integrates with:

- **Cron Jobs**: Schedule autonomous trading cycles
- **Skills**: Uses nadfun-trading, nadfun-indexer, nadfun-agent-api
- **Gateway**: Runs via OpenClaw Gateway
- **Channels**: Can send notifications via Telegram/WhatsApp/etc.

## Error Handling

- All errors are logged but don't stop the agent
- Failed trades are retried with exponential backoff
- API failures fall back to Indexer queries
- Network errors trigger fallback RPC providers

## Rate Limit Handling

**CRITICAL**: Handle rate limits gracefully to avoid HTTP 429 errors.

### API Rate Limits

**Nad.fun Agent API:**
- Without API Key: 10 requests/minute (IP-based)
- With API Key: 100 requests/minute (Key-based)
- **Solution**: Add delays between requests (min 2 seconds between calls)

**Nad.fun Public APIs (`nad.fun/api/*` and `api.nadapp.net/*`):**
- Rate limits are not publicly documented but appear to be IP-based
- **Solution**: Add 2-3 second delays between calls, especially for base64-decoded endpoints
- Handle HTTP 429 errors gracefully with exponential backoff

**Anthropic/Claude API (CRITICAL - This is the main source of HTTP 429):**
- Rate limits vary by tier (typically 50-200 requests per minute)
- **Problem**: Each agent execution makes multiple requests to Claude
- **Solution**: 
  - Cron job runs every 10 minutes (`*/10 * * * *`) to reduce frequency
  - Optimize agent logic to minimize token usage
  - Batch operations when possible
  - If still hitting limits, increase to 15 minutes (`*/15 * * * *`)

### Rate Limit Strategy

1. **Add delays between API calls (CRITICAL):**
   ```typescript
   // Wait 2-3 seconds between Nad.fun API calls
   await new Promise(resolve => setTimeout(resolve, 2000))
   
   // Wait 1 second between Indexer queries
   await new Promise(resolve => setTimeout(resolve, 1000))
   ```

2. **Limit parallel requests:**
   - Process tokens sequentially or in small batches (max 5 at a time)
   - Add delays between batches
   - Don't make all 7 methods run simultaneously - stagger them

3. **Handle 429 errors gracefully:**
   ```typescript
   async function fetchWithRetry(url, options, maxRetries = 2) {
     for (let i = 0; i < maxRetries; i++) {
       try {
         const result = await fetch(url, options)
         if (result.status === 429) {
           const retryAfter = parseInt(result.headers.get('Retry-After') || '60')
           console.log(`Rate limited, waiting ${retryAfter} seconds...`)
           await new Promise(resolve => setTimeout(resolve, retryAfter * 1000))
           continue
         }
         return result
       } catch (err) {
         if (i === maxRetries - 1) throw err
         await new Promise(resolve => setTimeout(resolve, 5000 * (i + 1)))
       }
     }
   }
   ```

4. **Optimize agent execution:**
   - Use Indexer methods (1-2) first (they're faster and don't hit API limits)
   - Only use API methods (3-7) if Indexer doesn't find enough tokens
   - Analyze ALL tokens that pass filters (no limit)
   - Skip detailed analysis if token doesn't meet basic filters

5. **Cron frequency:**
   - Current: every 10 minutes (`*/10 * * * *`)
   - If still hitting Claude API limits, increase to 15 minutes (`*/15 * * * *`)

## [Additional Markdown]

### DEPENDENCIES.md

# Repository Dependencies (Clean Install)

## OpenClaw skills

This repo is designed to work with the following OpenClaw skills. Install them separately for a clean setup.

| Skill | Purpose | How to install |
|-------|---------|-----------------|
| **monad-development** | RPC, wallet, chain id | `clawhub install monad-development` |
| **nadfun-trading** | Buy/sell scripts (or copy this repo's `trading/` folder) | `clawhub install nadfun-trading` **or** `cp -r trading ~/.openclaw/workspace/skills/nadfun-trading/` and `npm install` there |
| **nadfun-indexer** | CurveCreate, CurveBuy events | `clawhub install nadfun-indexer` |
| **nadfun-agent-api** | Markets, holdings, market data | `clawhub install nadfun-agent-api` |

## What this repo contains

- **SKILL.md** — Agent instructions (nadfunagent). Copied to `~/.openclaw/workspace/skills/nadfunagent/`.
- **trading/** — Scripts (buy-token.js, sell-token.js, check-pnl.js, execute-bonding-v2.js, etc.). Use as the nadfun-trading skill (copy `trading/` to skills and run `npm install`) or run from any directory with `NADFUN_ENV_PATH` and `POSITIONS_REPORT_PATH` set.
- **scripts/** — Node.js helpers (check_positions.js, save_tokens.js, write_positions_report.js). Data path: `NADFUNAGENT_DATA_DIR`.

## Environment variables

| Variable | Default | Purpose |
|----------|---------|---------|
| `NADFUN_ENV_PATH` | `$HOME/nadfunagent/.env` | Path to `.env` (MONAD_PRIVATE_KEY, MONAD_RPC_URL, etc.) |
| `POSITIONS_REPORT_PATH` | `$HOME/nadfunagent/positions_report.json` | Positions report file (entry, P&L). |
| `NADFUNAGENT_DATA_DIR` | `$HOME/nadfunagent` | Data directory for `scripts/` (`.env`, `found_tokens.json`, `positions_report.json`). |

Scripts use `__dirname` or these env vars (no hardcoded skill paths). Run from repo: `cd trading && node execute-bonding-v2.js`.

## Post-install check

1. `cd trading && npm install`
2. Create `.env` (or set `NADFUN_ENV_PATH`)
3. Install skills: `clawhub install monad-development nadfun-trading nadfun-indexer nadfun-agent-api`
4. Install agent: copy SKILL.md to `~/.openclaw/workspace/skills/nadfunagent/` or `clawhub install nadfunagent`
5. Run cycle: `cd trading && node execute-bonding-v2.js`

No private keys or API keys are stored in the repo; all examples use placeholders. Contract addresses (LENS, routers, MMIND) are public on Monad.

### INSTALL.md

# Installation Guide - Nad.fun Autonomous Trading Agent

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation Steps](#installation-steps)
3. [Configuration](#configuration)
4. [Verification](#verification)
5. [Troubleshooting](#troubleshooting)

## Prerequisites

### System Requirements

- **OS**: Linux (Ubuntu 20.04+ recommended) or macOS
- **Node.js**: Version 18.0.0 or higher
- **npm**: Version 9.0.0 or higher
- **OpenClaw CLI**: Latest version

### Required Accounts

- Monad blockchain access (mainnet or testnet)
- Telegram account (for notifications, optional)
- GitHub account (for cloning repository)

## Installation Steps

### Step 1: Install OpenClaw CLI

```bash
# Install OpenClaw globally
npm install -g openclaw

# Verify installation
openclaw --version
```

### Step 2: Install Required OpenClaw Skills

```bash
# Install Monad development tools
clawhub install monad-development

# Install Nad.fun trading skill
clawhub install nadfun-trading

# Install Nad.fun indexer skill
clawhub install nadfun-indexer

# Install Nad.fun agent API skill
clawhub install nadfun-agent-api
```

See **DEPENDENCIES.md** for how these skills are used and how to use this repo's `trading/` folder instead of a separate nadfun-trading skill.

### Step 3: Install This Agent

```bash
# Install from GitHub (recommended)
clawhub install nadfunagent

# Or manual installation
git clone https://github.com/encipher88/nadfunagent.git
cd nadfunagent
# Copy SKILL.md to OpenClaw workspace
cp SKILL.md ~/.openclaw/workspace/skills/nadfunagent/
```

### Step 4: Start OpenClaw Gateway

```bash
# Start gateway service
openclaw gateway start

# Verify gateway is running
openclaw gateway status
```

Expected output:
```
Runtime: running
RPC probe: ok
```

## Configuration

### Step 1: Create Configuration Directory

```bash
mkdir -p $HOME/nadfunagent
cd $HOME/nadfunagent
```

### Step 2: Create Environment File

Create `.env` file:

```bash
nano .env
```

Add the following (replace with your values):

```env
# MMIND Token Address (for profit distribution)
MMIND_TOKEN_ADDRESS=0xCe122fd90bBD10A3fb297647A3ad21eC1Ea27777

# Monad Private Key (trading wallet)
MONAD_PRIVATE_KEY=0xYourPrivateKeyHere

# Monad RPC URL
MONAD_RPC_URL=https://rpc.monad.xyz

# Network (mainnet or testnet)
MONAD_NETWORK=mainnet

# Optional: Telegram Bot Token (for notifications)
TELEGRAM_BOT_TOKEN=your_bot_token_here

# Optional: Telegram User ID (for notifications)
TELEGRAM_USER_ID=your_telegram_user_id
```

**Security Note**: Never commit `.env` file to Git! It contains sensitive information.

**Custom paths:** If you want to use a different location for `.env` or `positions_report.json`, set environment variables:
- `NADFUN_ENV_PATH` — path to `.env` file (default: `$HOME/nadfunagent/.env`)
- `POSITIONS_REPORT_PATH` — path to `positions_report.json` (default: `$HOME/nadfunagent/positions_report.json`)

Example:
```bash
export NADFUN_ENV_PATH=/home/user/myconfig/.env
export POSITIONS_REPORT_PATH=/home/user/myconfig/positions.json
```

### Step 3: Install Trading Scripts (Optional but Recommended)

If you cloned the repository, install dependencies for trading scripts:

```bash
cd nadfunagent/trading
npm install
```

This installs `viem` and `ethers` required for buy/sell/P&L scripts.

### Step 4: Set Permissions

```bash
chmod 600 .env
```

### Step 4: Initialize Agent

```bash
# Start OpenClaw chat
openclaw chat

# In chat, type:
"Initialize nadfunagent"

# The agent will ask for configuration:
# - MMIND_TOKEN_ADDRESS
# - MONAD_PRIVATE_KEY  
# - MONAD_RPC_URL
# - MONAD_NETWORK
# - Telegram user ID (optional)

# Provide values or say "use .env file"
```

The agent will save configuration in OpenClaw memory for future use.

## Verification

### Step 1: Verify Skills Installed

```bash
openclaw skill list | grep nadfun
```

Should show:
- nadfunagent
- nadfun-trading
- nadfun-indexer
- nadfun-agent-api

### Step 2: Test Agent

```bash
# Run agent manually
openclaw cron run <cron-job-id>

# Or via chat
openclaw chat
"Run trading cycle"
```

### Step 3: Check Logs

```bash
# View recent logs
tail -50 /tmp/openclaw/openclaw-*.log

# Filter for agent activity
tail -100 /tmp/openclaw/openclaw-*.log | grep "Nad.fun"
```

### Step 4: Verify Token Scanning

```bash
# Check found tokens file
cat $HOME/nadfunagent/found_tokens.json | jq '.[-1]'
```

## Setting Up Cron Job

### Automatic Setup (Recommended)

Use the cron message from **SKILL.md** (section "Start autonomous trading") so paths are floating: `NADFUN_ENV_PATH`, `NADFUNAGENT_DATA_DIR`, and scripts run from the **nadfun-trading** skill directory (e.g. after `clawhub install nadfun-trading`). The message includes: load config from .env, run `execute-bonding-v2.js` from nadfun-trading, then distribute profits to MMIND holders if profit >= 0.1 MON.

```bash
openclaw cron add \
  --name "Nad.fun Trading Agent" \
  --cron "*/10 * * * *" \
  --session isolated \
  --message "Run autonomous trading cycle: 1) Load config from .env (NADFUN_ENV_PATH or NADFUNAGENT_DATA_DIR/.env). 2) From nadfun-trading skill directory run node execute-bonding-v2.js (P&L from POSITIONS_REPORT_PATH/NADFUNAGENT_DATA_DIR). 3) If profit >= 0.1 MON, distribute to MMIND holders (MMIND_TOKEN_ADDRESS from .env, 30% in MON). English."
```

### Manual Setup

Edit crontab:

```bash
crontab -e
```

Add line:

```
*/10 * * * * openclaw cron run <cron-job-id>
```

## Telegram Setup (Optional)

### Step 1: Create Telegram Bot

1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/newbot` command
3. Follow instructions to create bot
4. Save the bot token

### Step 2: Get Your Telegram User ID

1. Search for [@userinfobot](https://t.me/userinfobot) in Telegram
2. Start conversation
3. Bot will send your user ID
4. Save the user ID

### Step 3: Configure Agent

Add to `.env`:

```env
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_USER_ID=your_user_id
```

### Step 4: Start Conversation with Bot

1. Find your bot in Telegram
2. Send `/start` command
3. Agent will now be able to send notifications

## Troubleshooting

### Issue: Gateway timeout

**Solution**:
```bash
openclaw gateway restart
sleep 3
openclaw gateway status
```

### Issue: Skills not found

**Solution**:
```bash
# Reinstall skills
clawhub install nadfunagent --force
clawhub install nadfun-trading --force
clawhub install nadfun-indexer --force
clawhub install nadfun-agent-api --force
```

### Issue: Cannot read .env file

**Solution**:
```bash
# Check file exists
ls -la $HOME/nadfunagent/.env

# Check permissions
chmod 600 $HOME/nadfunagent/.env

# Verify file content (don't expose private key!)
cat $HOME/nadfunagent/.env | grep -v PRIVATE_KEY
```

### Issue: Rate limit errors (HTTP 429)

**Solution**:
- Increase cron interval from 10 minutes to 15 minutes
- Check API rate limits
- Add delays between API calls (already implemented)

### Issue: Telegram notifications not working

**Solution**:
1. Verify bot token is correct
2. Verify user ID is correct
3. Start conversation with bot first (`/start`)
4. Check bot has permission to send messages

## Next Steps

After successful installation:

1. **Monitor First Run**: Watch logs during first execution
2. **Check Positions**: Verify agent is checking existing positions
3. **Review Found Tokens**: Check `found_tokens.json` for scanned tokens
4. **Adjust Settings**: Modify `.env` if needed
5. **Set Up Alerts**: Configure Telegram notifications

## Support

For issues:
- Open GitHub issue: [Your GitHub Repo]/issues
- Check logs: `/tmp/openclaw/openclaw-*.log`
- Review documentation: `README.md`

---

**Happy Trading! 🚀**

### README.md

# Nad.fun Autonomous Trading Agent

Autonomous trading agent for Nad.fun that scans markets, analyzes tokens, executes trades, and distributes profits to MMIND token holders.

## 🎯 Project Overview

This agent autonomously:
- Scans Nad.fun markets using 3 methods (New Events API, Market Cap API, Creation Time API)
- Analyzes tokens using comprehensive scoring (liquidity, momentum, volume, holders, progress, authority)
- Manages positions with stop-loss (-10%) and take-profit (+5% / -10% via `check-pnl.js --auto-sell`)
- Executes trades on **both bonding curve AND DEX** (supports all market types)
- **Trading scripts** in `trading/`: buy, sell, P&L from entry price (recorded by buy), full cycle (`execute-bonding-v2.js`). Mainnet only.
- Distributes profits to MMIND token holders

## 🚀 Quick Start

### Prerequisites

- OpenClaw CLI installed
- Node.js 18+ installed
- Access to Monad blockchain (mainnet or testnet)

### Installation

#### Option 1: Install from GitHub (Recommended)

```bash
# Install OpenClaw CLI first
npm install -g openclaw

# Install this agent from GitHub
clawhub install nadfunagent
```

#### Option 2: Manual Installation

```bash
# Clone repository
git clone https://github.com/encipher88/nadfunagent.git
cd nadfunagent

# Copy SKILL.md to OpenClaw workspace
mkdir -p ~/.openclaw/workspace/skills/nadfunagent
cp SKILL.md ~/.openclaw/workspace/skills/nadfunagent/
```

### Required Skills

Install these OpenClaw skills first:

```bash
clawhub install monad-development
clawhub install nadfun-trading
clawhub install nadfun-indexer
clawhub install nadfun-agent-api
```

### Scripts and trading (all Node.js)

This repo uses **Node.js only** (no Python). Two folders:
- **scripts/** — helper scripts for the agent (check positions, save found tokens, write positions report). See `scripts/README.md`.
- **trading/** — full trading suite (buy/sell/P&L/cycle) you can run standalone or from OpenClaw:

- **Buy/sell**: `buy-token.js`, `sell-token.js`, `sell-all.js` (entry price is recorded automatically on buy).
- **P&L**: `check-pnl.js` reads entry from `positions_report.json`, current value from nad.fun quote; use `--auto-sell` to sell at +5% / -10%.
- **Full cycle**: `node trading/execute-bonding-v2.js` — check P&L + auto-sell → scan bonding curve → score → buy top 5 → final P&L.

See `trading/README.md`, `trading/HOW_PNL_WORKS.md`, and `trading/ENTRY_PRICE_TRACKING.md`. **Mainnet only.**  
Dependencies and env vars: **`DEPENDENCIES.md`**.

## ⚙️ Configuration

### 1. Create Configuration File

Create `.env` file (default location: `$HOME/nadfunagent/.env`):

```env
MMIND_TOKEN_ADDRESS=0xYourMMINDTokenAddress
MONAD_PRIVATE_KEY=0xYourPrivateKey
MONAD_RPC_URL=https://your-rpc-url
MONAD_NETWORK=mainnet
```

**Custom paths:** Set `NADFUN_ENV_PATH` and `POSITIONS_REPORT_PATH` environment variables if you want different locations. See `INSTALL.md` for details.

### 2. Set Up Telegram Bot (Optional)

1. Create a Telegram bot via [@BotFather](https://t.me/botfather)
2. Get your Telegram user ID
3. The agent will request connection on first run

### 3. Initialize Agent

```bash
# Start OpenClaw Gateway
openclaw gateway start

# The agent will ask for configuration on first run
# Provide MMIND_TOKEN_ADDRESS, MONAD_PRIVATE_KEY, MONAD_RPC_URL, MONAD_NETWORK
```

## 📋 Usage

### Start Autonomous Trading

The agent runs automatically via cron job (every 10 minutes). To start manually:

```bash
# Via OpenClaw chat
"Start autonomous trading agent"

# Or create cron job (paths: NADFUN_ENV_PATH, NADFUNAGENT_DATA_DIR; run from nadfun-trading skill dir)
# Full message with distribution: see SKILL.md section "Start autonomous trading"
openclaw cron add \
  --name "Nad.fun Trading Agent" \
  --cron "*/10 * * * *" \
  --session isolated \
  --message "Run autonomous trading cycle: 1) Load config from .env (NADFUN_ENV_PATH or NADFUNAGENT_DATA_DIR/.env). 2) From nadfun-trading skill directory run node execute-bonding-v2.js (P&L from POSITIONS_REPORT_PATH/NADFUNAGENT_DATA_DIR). 3) If profit >= 0.1 MON, distribute to MMIND holders (MMIND_TOKEN_ADDRESS from .env, 30% in MON). English."
```

### Check Status

```bash
# View found tokens (data dir: NADFUNAGENT_DATA_DIR)
cat "${NADFUNAGENT_DATA_DIR:-$HOME/nadfunagent}/found_tokens.json" | jq '.[-1]'

# Check agent logs
tail -100 /tmp/openclaw/openclaw-*.log | grep "Nad.fun"
```

## 🏗️ Architecture

### Market Scanning Methods

1. **Method 5: New Events API** - Real-time BUY/CREATE events
2. **Method 6: Market Cap API** - Top 100 tokens by market cap (includes both bonding curve and DEX)
3. **Method 7: Creation Time API** - Newest tokens (includes both bonding curve and DEX)

### Token Analysis

Each token is scored on:
- **Liquidity** (30%): Based on reserve_native in MON
- **Momentum** (25%): Based on market cap change percentage
- **Volume** (20%): Based on total trading volume
- **Holders** (15%): Based on holder count
- **Progress** (10%): Based on bonding curve progress or DEX graduation
- **Authority** (+10 bonus): Social media presence (Twitter, Telegram, Website)

### Trading Support

- **Bonding Curve Tokens**: Lower liquidity threshold (0.5 MON minimum)
- **DEX Tokens**: Higher liquidity threshold (5 MON minimum)
- **Automatic Detection**: Agent automatically detects market type and uses correct contract
- **Slippage Tolerance**: 2-3% for better execution

### Position Management

- **Stop-Loss**: Automatic sell if P&L <= -10%
- **Take-Profit**: Sell half position if P&L >= 20%
- **Position Sizing**: Max 0.15 MON for tokens with authority, 0.1 MON otherwise

## 📊 Features

- ✅ Autonomous market scanning
- ✅ Comprehensive token analysis
- ✅ Risk management (stop-loss, take-profit)
- ✅ **Trades on both bonding curve AND DEX**
- ✅ Profit distribution to MMIND holders
- ✅ Telegram notifications
- ✅ Multi-language support (responds in user's language)

## 🔧 Technology Stack

- **OpenClaw**: AI agent platform
- **Monad Blockchain**: Target blockchain
- **Nad.fun API**: Market data and trading
- **Telegram Bot API**: Notifications

## 📝 License

MIT License - See LICENSE file for details

## 🤝 Contributing

This project is part of the Moltiverse Hackathon. Contributions welcome!

## 📞 Support

For issues or questions:
- Open an issue on GitHub: https://github.com/encipher88/nadfunagent/issues

## 🎯 Hackathon Submission

**Track**: Agent + Token Track

**Requirements Met**:
- ✅ Autonomous agent integrated with Monad blockchain
- ✅ Token launch on nad.fun (MMIND token)
- ✅ Open source code on GitHub
- ✅ Comprehensive documentation
- ✅ Mainnet deployment

**Token Contract**: `0xCe122fd90bBD10A3fb297647A3ad21eC1Ea27777` (MMIND)

**Demo Video**: [Link to demo video - TODO: Add after creating]

---

## Pushing to GitHub

If you cloned or built the repo locally:

```bash
cd nadfunagent
git remote add origin https://github.com/encipher88/nadfunagent.git
git branch -M main
git push -u origin main
```

If the GitHub repo already exists with a different history, you can force-push: `git push -u origin main --force` (this overwrites the remote history).

---

Built for Moltiverse Hackathon 2026

### scripts/README.md

# Scripts (Node.js) — nadfunagent

All scripts are **Node.js** (no Python). Run from repo root or from the skill directory.

**Data directory:** `NADFUNAGENT_DATA_DIR` (default `$HOME/nadfunagent`). Override report path with `POSITIONS_REPORT_PATH`.

| Script | Purpose |
|--------|---------|
| `check_positions.js` | Output current positions (holdings) as JSON from Agent API. |
| `write_positions_report.js` | Read one JSON object from stdin and write to `positions_report.json`. |
| `save_tokens.js` | Read token addresses (0x...) one per line from stdin and append to `found_tokens.json`. |

**Examples:**

```bash
# From repo root or skill directory
node scripts/check_positions.js 0xYourWalletAddress
echo '{"timestamp":"...","wallet":"0x...","positions":[],"summary":{}}' | node scripts/write_positions_report.js
echo -e "0xabc...\n0xdef..." | node scripts/save_tokens.js

# Custom data directory
NADFUNAGENT_DATA_DIR=/tmp/nadfunagent echo '{}' | node scripts/write_positions_report.js
```

**Dependencies:** Node.js built-ins only (`fs`, `path`, `fetch` in Node 18+).

### trading/ENTRY_PRICE_TRACKING.md

# Entry price tracking and P&L

## Overview

Entry price is stored automatically for each position; P&L is computed from that and current on-chain value.

## How it works

### 1. On buy (buy-token.js)

After a successful buy, `buy-token.js` writes entry to `positions_report.json`:

```bash
cd trading
NAD_PRIVATE_KEY=0x... node buy-token.js 0x123...abc 0.15
```

- Script buys (bonding curve or DEX), then on success writes `entryValueMON` and token info to the report.

### 2. On check (check-pnl.js)

`check-pnl.js` reads entry from the report and current value from the nad.fun quote contract, then computes P&L and shows HOLD / SELL (take profit) / SELL (stop loss).

```bash
cd trading && node check-pnl.js
```

### 3. Auto-sell (check-pnl.js --auto-sell)

Sells positions where P&L >= +5% or <= -10%:

```bash
node check-pnl.js --auto-sell
```

## Report structure (positions_report.json)

Path: `POSITIONS_REPORT_PATH` or `NADFUNAGENT_DATA_DIR/positions_report.json`.

```json
{
  "timestamp": "2026-02-13T19:00:00.000Z",
  "wallet": "0x...",
  "positionsCount": 3,
  "positions": [
    {
      "address": "0xToken...",
      "symbol": "SYMBOL",
      "entryValueMON": 0.15,
      "currentValueMON": 0.1485,
      "pnlPercent": -1.00,
      "balance": 881.03,
      "dataSource": "onchain"
    }
  ]
}
```

## In the autonomous agent

`execute-bonding-v2.js` uses: `check-pnl.js` (and `--auto-sell`) for P&L, `buy-token.js` for buys (which records entry), and `sell-token.js` for sells.

## Commands (from `trading/`)

```bash
NAD_PRIVATE_KEY=0x... node buy-token.js <token-address> 0.15
node check-pnl.js
node check-pnl.js --auto-sell
NAD_PRIVATE_KEY=0x... node sell-token.js --token <address> --amount all
node sell-all.js
```

Entry is written automatically on buy; P&L uses the report and on-chain quote (not API percent).

### trading/HOW_PNL_WORKS.md

# How P&L (Profit & Loss) is calculated

## Why P&L might show 0%

P&L must be based on **actual entry price** (stored in JSON) and **current position value**. If P&L is always 0%:

1. Entry price is not written on buy
2. Entry price is not read from JSON when checking
3. Wrong data source is used (e.g. API percent instead of on-chain calculation)

## Correct P&L flow

### 1. On buy (buy-token.js)

After a successful buy, `buy-token.js` **automatically** writes entry price to `positions_report.json` (path: `POSITIONS_REPORT_PATH` or `NADFUNAGENT_DATA_DIR/positions_report.json`):

- `entryValueMON`: MON spent on the buy (e.g. 0.15)
- `currentValueMON`: at buy time = entryValueMON (P&L = 0%)
- `address`, `symbol`, `name`: token info

### 2. On position check (check-pnl.js)

`check-pnl.js`:

1. Reads entry price from the report JSON
2. Gets current value on-chain via nad.fun quote contract `getAmountOut(token, balanceWei, false)`
3. Computes: `P&L% = (currentValueMON - entryValueMON) / entryValueMON * 100`
4. Decides: P&L >= +5% → SELL (take profit), P&L <= -10% → SELL (stop loss), else HOLD

### 3. In the autonomous agent (execute-bonding-v2.js)

The cycle uses `check-pnl.js` (and `check-pnl.js --auto-sell`) for P&L, not API `percent`. Run from the `trading/` directory so scripts find each other via `__dirname`.

## Why P&L was 0% (common causes)

- Entry not written: buy failed or `recordEntryPrice` failed; report file missing or empty
- Entry not read: report path wrong, or token address mismatch
- Wrong source: using API `percent` instead of `check-pnl.js` / report + on-chain quote

## Verify it works

```bash
# Check entry prices in report
cat $HOME/nadfunagent/positions_report.json | jq '.positions[] | {symbol, entryValueMON, currentValueMON}'

# Run P&L check from trading directory
cd trading && node check-pnl.js
```

## P&L formula

```
P&L% = (currentValueMON - entryValueMON) / entryValueMON * 100
```
- `entryValueMON` = MON spent on buy (from JSON)
- `currentValueMON` = MON from selling now (on-chain via nad.fun quote)

Example: bought for 0.15 MON, now 0.16 MON → P&L = +6.67% → SELL (take profit).

### trading/README.md

# Trading Scripts (Nad.fun, Monad Mainnet)

Scripts for buying, selling, P&L check, and full autonomous cycle. **Mainnet only.**

## Setup

```bash
cd trading
npm install
```

Create `.env` file (default: `$HOME/nadfunagent/.env`). You can use a different path by setting `NADFUN_ENV_PATH`:

```env
MONAD_PRIVATE_KEY=0x...
MONAD_RPC_URL=https://monad-mainnet.drpc.org
MONAD_NETWORK=mainnet
```

**Environment variables for custom paths:**
- `NADFUN_ENV_PATH` — path to `.env` file (default: `$HOME/nadfunagent/.env`)
- `POSITIONS_REPORT_PATH` — path to `positions_report.json` (default: `$HOME/nadfunagent/positions_report.json`)

**Example (custom paths):**
```bash
export NADFUN_ENV_PATH=/home/user/myconfig/.env
export POSITIONS_REPORT_PATH=/home/user/myconfig/positions.json
node check-pnl.js
```

## Scripts

| Script | Description |
|--------|-------------|
| `node buy-token.js <address> <MON>` | Buy token (bonding curve or DEX). Records entry price to report. |
| `node sell-token.js --token <address> --amount all` | Sell one token. |
| `node sell-all.js` | Sell all positions (uses Agent API + on-chain balance). |
| `node check-pnl.js` | Show P&L (entry from report, current value from nad.fun quote). |
| `node check-pnl.js --auto-sell` | Same + sell if P&L ≥ +5% or ≤ -10%. |
| `node execute-bonding-v2.js` | Full cycle: check P&L + auto-sell → scan → score → buy top 5 (score ≥50) → final P&L. |

## P&L and entry price

- **Entry price** is written by `buy-token.js` after each successful buy to `positions_report.json`.
- **check-pnl.js** reads entry from that file and gets current value from nad.fun quote contract `getAmountOut(token, balanceWei, false)`.
- Formula: `P&L% = (currentValueMON - entryValueMON) / entryValueMON * 100`.

See `HOW_PNL_WORKS.md` and `ENTRY_PRICE_TRACKING.md` in this folder.

## Run full cycle (e.g. from cron)

```bash
cd /path/to/nadfunagent/trading
node execute-bonding-v2.js
```

Or with env:

```bash
NAD_PRIVATE_KEY=$(grep MONAD_PRIVATE_KEY $HOME/nadfunagent/.env | cut -d= -f2) node execute-bonding-v2.js
```

## LENS / Quote contract

LENS is nad.fun’s on-chain quote contract. Signature: `getAmountOut(address token, uint256 amountIn, bool isBuy)`. Mainnet: `0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea`.


## [Inlined Source Files]

### .env

```
# Nad.fun Autonomous Trading Agent Configuration
# Copy this file to $HOME/nadfunagent/.env and fill in your values
# DO NOT commit .env to Git!

# MMIND Token Address (for profit distribution)
MMIND_TOKEN_ADDRESS=0xYourMMINDTokenAddressHere

# Monad Private Key (trading wallet - keep secure!)
MONAD_PRIVATE_KEY=0xYourPrivateKeyHere

# Monad RPC URL
MONAD_RPC_URL=https://rpc.monad.xyz

# Network (mainnet or testnet)
MONAD_NETWORK=mainnet

# Optional: Telegram Bot Token (for notifications)
TELEGRAM_BOT_TOKEN=your_bot_token_here

# Optional: Telegram User ID (for notifications)
TELEGRAM_USER_ID=your_telegram_user_id_here
```

### _meta.json

```json
{
  "owner": "encipher88",
  "slug": "nadfunagent",
  "displayName": "nadfunagent",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771069949967,
    "commit": "https://github.com/openclaw/skills/commit/b9c04f5045085037067231b08b6326752553ba60"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "nadfunagent",
  "version": "1.0.0",
  "description": "Autonomous trading agent for Nad.fun on Monad blockchain",
  "main": "SKILL.md",
  "scripts": {
    "install": "echo 'Install via: clawhub install nadfunagent'"
  },
  "keywords": [
    "openclaw",
    "monad",
    "nadfun",
    "trading-bot",
    "autonomous-agent",
    "defi",
    "moltiverse-hackathon"
  ],
  "author": "encipher88",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/encipher88/nadfunagent.git"
  }
}
```

### scripts/check_positions.js

```javascript
#!/usr/bin/env node
/**
 * Output current positions (holdings) as JSON for the trading agent.
 * Uses Agent API holdings endpoint.
 * Reads: NADFUNAGENT_DATA_DIR (default $HOME/nadfunagent) for .env; or NADFUN_ENV_PATH for .env path.
 * Usage: node check_positions.js [0xWalletAddress]
 * Output: JSON to stdout with wallet, positions[], source.
 */
const fs = require('fs');
const path = require('path');
const os = require('os');

const DATA_DIR = process.env.NADFUNAGENT_DATA_DIR || path.join(os.homedir(), 'nadfunagent');
const ENV_PATH = process.env.NADFUN_ENV_PATH || path.join(DATA_DIR, '.env');

function loadEnv() {
  const env = {};
  try {
    const content = fs.readFileSync(ENV_PATH, 'utf-8');
    content.split('\n').forEach(line => {
      line = line.trim();
      if (line && !line.startsWith('#') && line.includes('=')) {
        const idx = line.indexOf('=');
        const k = line.slice(0, idx).trim();
        const v = line.slice(idx + 1).trim().replace(/^["']|["']$/g, '');
        env[k] = v;
      }
    });
  } catch {}
  return env;
}

async function main() {
  const env = loadEnv();
  const network = env.MONAD_NETWORK || process.env.MONAD_NETWORK || 'mainnet';
  let wallet = process.argv[2]?.startsWith('0x') ? process.argv[2] : null;
  wallet = wallet || env.MONAD_WALLET || env.WALLET_ADDRESS || process.env.NADFUNAGENT_WALLET;

  if (!wallet || !wallet.startsWith('0x')) {
    console.log(JSON.stringify({
      error: 'Wallet not set. Use: node check_positions.js 0xYourAddress OR set MONAD_WALLET in .env',
      positions: [],
      wallet: null
    }, null, 2));
    process.exit(0);
  }

  const apiBase = network === 'mainnet' ? 'https://api.nadapp.net' : 'https://dev-api.nad.fun';
  const url = `${apiBase}/agent/holdings/${wallet}?limit=100`;

  let data;
  try {
    const res = await fetch(url, {
      headers: { 'User-Agent': 'OpenClaw-Agent/1.0', 'Accept': 'application/json' }
    });
    data = await res.json();
  } catch (e) {
    console.log(JSON.stringify({
      error: String(e.message || e),
      url,
      positions: [],
      wallet
    }, null, 2));
    process.exit(1);
  }

  const tokens = data.tokens || [];
  const positions = [];
  for (const t of tokens) {
    const info = t.token_info || {};
    const balInfo = t.balance_info || {};
    const balance = parseFloat(balInfo.balance || 0) || 0;
    if (balance <= 0) continue;
    positions.push({
      address: info.token_id || info.address || '',
      symbol: info.symbol || '',
      name: info.name || '',
      balance
    });
  }

  const out = {
    timestamp: new Date().toISOString().replace(/\.\d{3}Z$/, '.000Z'),
    wallet,
    network,
    positionsCount: positions.length,
    positions,
    source: 'agent_api'
  };
  console.log(JSON.stringify(out, null, 2));
}

main().catch(e => {
  console.error(e);
  process.exit(1);
});
```

### scripts/save_tokens.js

```javascript
#!/usr/bin/env node
/**
 * Append found tokens to found_tokens.json. Reads token addresses (0x...) one per line from stdin.
 * Data dir: NADFUNAGENT_DATA_DIR env or $HOME/nadfunagent. Keeps last 100 scans.
 * Usage: echo -e "0x...\n0x..." | node save_tokens.js
 */
const fs = require('fs');
const path = require('path');
const os = require('os');

const DATA_DIR = process.env.NADFUNAGENT_DATA_DIR || path.join(os.homedir(), 'nadfunagent');
const FILE_PATH = path.join(DATA_DIR, 'found_tokens.json');

async function main() {
  let data = [];
  if (fs.existsSync(FILE_PATH)) {
    try {
      const raw = fs.readFileSync(FILE_PATH, 'utf-8').trim();
      if (raw) data = JSON.parse(raw);
    } catch {}
  }
  if (!Array.isArray(data)) data = [];

  const chunks = [];
  for await (const chunk of process.stdin) chunks.push(chunk);
  const input = Buffer.concat(chunks).toString('utf-8');
  const tokens = input.split(/\r?\n/).map(s => s.trim()).filter(s => s && s.startsWith('0x'));

  if (tokens.length === 0) {
    console.error('No tokens provided');
    process.exit(1);
  }

  const logEntry = {
    timestamp: new Date().toISOString().replace(/\.\d{3}Z$/, '.000Z'),
    totalFound: tokens.length,
    tokens: tokens.slice(0, 50).map(t => ({ address: t, foundInMethods: 1 }))
  };
  data.push(logEntry);
  data = data.slice(-100);

  const dir = path.dirname(FILE_PATH);
  if (dir) fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(FILE_PATH, JSON.stringify(data, null, 2), 'utf-8');

  console.log(`Saved ${tokens.length} tokens to ${FILE_PATH}`);
}

main().catch(e => {
  console.error(e);
  process.exit(1);
});
```

### scripts/write_positions_report.js

```javascript
#!/usr/bin/env node
/**
 * Write positions report JSON. Reads one JSON object from stdin and writes to
 * positions_report.json. Data dir: NADFUNAGENT_DATA_DIR or $HOME/nadfunagent.
 * Optional: POSITIONS_REPORT_PATH overrides the file path.
 * Required structure: { timestamp, wallet, cycle?, positionsCount?, positions[], summary? }
 * Usage: echo '{"timestamp":"...","wallet":"0x...","positions":[],"summary":{}}' | node write_positions_report.js
 */
const fs = require('fs');
const path = require('path');
const os = require('os');

const DATA_DIR = process.env.NADFUNAGENT_DATA_DIR || path.join(os.homedir(), 'nadfunagent');
const FILE_PATH = process.env.POSITIONS_REPORT_PATH || path.join(DATA_DIR, 'positions_report.json');

async function main() {
  const chunks = [];
  for await (const chunk of process.stdin) chunks.push(chunk);
  const raw = Buffer.concat(chunks).toString('utf-8').trim();

  if (!raw) {
    console.error('No JSON input');
    process.exit(1);
  }

  let report;
  try {
    report = JSON.parse(raw);
  } catch (e) {
    console.error('Invalid JSON:', e.message);
    process.exit(1);
  }

  if (!report.positions) report.positions = [];
  if (!report.summary) report.summary = {};
  if (!report.timestamp) report.timestamp = new Date().toISOString().replace(/\.\d{3}Z$/, '.000Z');
  report.positionsCount = report.positions.length;

  const dir = path.dirname(FILE_PATH);
  if (dir) fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(FILE_PATH, JSON.stringify(report, null, 2), 'utf-8');

  console.log(`OK written ${report.positionsCount} positions to ${FILE_PATH}`);
}

main().catch(e => {
  console.error(e);
  process.exit(1);
});
```

### trading/buy-token.js

```javascript
#!/usr/bin/env node
const fs = require('fs').promises;
const { createPublicClient, createWalletClient, http, parseEther, encodeFunctionData, erc20Abi } = require('viem');
const { privateKeyToAccount } = require('viem/accounts');
const { monadMainnet, monadTestnet } = require('./monad-chains');

const args = process.argv.slice(2);
const tokenAddress = args.find(a => a.startsWith('0x'));
const amountMON = args.find(a => !a.startsWith('0x') && !a.startsWith('--'));
const slippageBps = args.find(a => a.startsWith('--slippage'))?.split('=')[1] || '100';

if (!tokenAddress || !amountMON) {
  console.error('Usage: node buy-token.js <token-address> <MON-amount> [--slippage=100]');
  console.error('Example: node buy-token.js 0x123...abc 0.15 --slippage=300');
  process.exit(1);
}

const privateKey = process.env.NAD_PRIVATE_KEY || process.env.MONAD_PRIVATE_KEY;
if (!privateKey) {
  console.error('❌ Error: NAD_PRIVATE_KEY or MONAD_PRIVATE_KEY not set');
  process.exit(1);
}

const network = process.env.MONAD_NETWORK || 'mainnet';
const chain = network === 'testnet' ? monadTestnet : monadMainnet;

const CONFIG = {
  mainnet: {
    LENS: '0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea',
    BONDING_CURVE_ROUTER: '0x6F6B8F1a20703309951a5127c45B49b1CD981A22',
    DEX_ROUTER: '0x0B79d71AE99528D1dB24A4148b5f4F865cc2b137',
    WMON: '0x3bd359C1119dA7Da1D913D1C4D2B7c461115433A',
  },
  testnet: {
    LENS: '0xB056d79CA5257589692699a46623F901a3BB76f1',
    BONDING_CURVE_ROUTER: '0x865054F0F6A288adaAc30261731361EA7E908003',
    DEX_ROUTER: '0x5D4a4f430cA3B1b2dB86B9cFE48a5316800F5fb2',
    WMON: '0x9B68a67e45E03d5a0e0b6e79F6e6F8f5e0C7b2C8',
  }
};

const config = CONFIG[network];
const rpcUrl = process.env.MONAD_RPC_URL || 'https://monad-mainnet.drpc.org';

const account = privateKeyToAccount(privateKey);
const publicClient = createPublicClient({ chain, transport: http(rpcUrl) });
const walletClient = createWalletClient({ account, chain, transport: http(rpcUrl) });

const lensAbi = [
  { name: 'getAmountOut', type: 'function', stateMutability: 'view',
    inputs: [
      { name: 'token', type: 'address' },
      { name: 'amountIn', type: 'uint256' },
      { name: 'isBuy', type: 'bool' }
    ],
    outputs: [
      { name: 'router', type: 'address' },
      { name: 'amountOut', type: 'uint256' }
    ]
  }
];

const bondingCurveRouterAbi = [
  { name: 'buy', type: 'function',
    inputs: [{
      type: 'tuple',
      components: [
        { name: 'amountOutMin', type: 'uint256' },
        { name: 'token', type: 'address' },
        { name: 'to', type: 'address' },
        { name: 'deadline', type: 'uint256' }
      ]
    }],
    outputs: [{ type: 'uint256' }],
    stateMutability: 'payable'
  }
];

const wmonAbi = [
  { name: 'deposit', type: 'function', inputs: [], outputs: [], stateMutability: 'payable' }
];

const dexRouterAbi = [
  { name: 'swapExactTokensForTokens', type: 'function',
    inputs: [
      { name: 'amountIn', type: 'uint256' },
      { name: 'amountOutMin', type: 'uint256' },
      { name: 'path', type: 'address[]' },
      { name: 'to', type: 'address' },
      { name: 'deadline', type: 'uint256' }
    ],
    outputs: [{ name: 'amounts', type: 'uint256[]' }],
    stateMutability: 'nonpayable'
  }
];

async function main() {
  console.log(`\n🔍 Buying ${amountMON} MON worth of token ${tokenAddress}...`);
  console.log(`   Network: ${network} (${chain.name})`);
  console.log(`   Wallet: ${account.address}`);
  console.log(`   Slippage: ${slippageBps} bps (${Number(slippageBps) / 100}%)\n`);

  const monAmount = parseEther(amountMON);
  console.log('📊 Getting quote from LENS (nad.fun quote contract)...');
  const [router, amountOut] = await publicClient.readContract({
    address: config.LENS,
    abi: lensAbi,
    functionName: 'getAmountOut',
    args: [tokenAddress, monAmount, true]
  });

  console.log(`   Router: ${router}`);
  console.log(`   Expected output: ${amountOut.toString()} tokens`);

  const isBondingCurve = router.toLowerCase() === config.BONDING_CURVE_ROUTER.toLowerCase();
  const isDEX = router.toLowerCase() === config.DEX_ROUTER.toLowerCase();
  if (!isBondingCurve && !isDEX) {
    console.error(`❌ Unknown router: ${router}`);
    process.exit(1);
  }
  console.log(`   Market: ${isBondingCurve ? 'Bonding Curve' : 'DEX'}`);

  const slippage = BigInt(slippageBps);
  const amountOutMin = (amountOut * (10000n - slippage)) / 10000n;
  const deadline = BigInt(Math.floor(Date.now() / 1000) + 300);
  console.log(`   Min output (with slippage): ${amountOutMin.toString()} tokens\n`);

  let hash;
  if (isBondingCurve) {
    console.log('💰 Buying on bonding curve...');
    const callData = encodeFunctionData({
      abi: bondingCurveRouterAbi,
      functionName: 'buy',
      args: [{ amountOutMin, token: tokenAddress, to: account.address, deadline }]
    });
    hash = await walletClient.sendTransaction({
      account, to: router, data: callData, value: monAmount, chain
    });
  } else {
    console.log('💱 Buying on DEX (wrap MON → WMON, then swap)...');
    console.log('   1️⃣ Wrapping MON to WMON...');
    const wrapData = encodeFunctionData({ abi: wmonAbi, functionName: 'deposit', args: [] });
    const wrapTx = await walletClient.sendTransaction({
      account, to: config.WMON, data: wrapData, value: monAmount, chain
    });
    console.log(`   Wrap TX: ${wrapTx}`);
    await publicClient.waitForTransactionReceipt({ hash: wrapTx });
    console.log('   ✅ Wrapped');
    console.log('   2️⃣ Approving DEX router...');
    const approveData = encodeFunctionData({
      abi: erc20Abi, functionName: 'approve', args: [config.DEX_ROUTER, monAmount]
    });
    const approveTx = await walletClient.sendTransaction({
      account, to: config.WMON, data: approveData, chain
    });
    await publicClient.waitForTransactionReceipt({ hash: approveTx });
    console.log('   ✅ Approved');
    console.log('   3️⃣ Swapping WMON for token...');
    const path = [config.WMON, tokenAddress];
    const swapData = encodeFunctionData({
      abi: dexRouterAbi,
      functionName: 'swapExactTokensForTokens',
      args: [monAmount, amountOutMin, path, account.address, deadline]
    });
    hash = await walletClient.sendTransaction({
      account, to: router, data: swapData, chain
    });
  }

  console.log(`   TX submitted: ${hash}`);
  console.log('   Waiting for confirmation...');
  const receipt = await publicClient.waitForTransactionReceipt({ hash });
  console.log(`\n✅ Buy complete! Block: ${receipt.blockNumber}`);
  const balance = await publicClient.readContract({
    address: tokenAddress, abi: erc20Abi, functionName: 'balanceOf', args: [account.address]
  });
  console.log(`   New balance: ${balance.toString()} tokens`);

  if (receipt.status === 'success') {
    try {
      let tokenSymbol = 'UNKNOWN';
      try {
        tokenSymbol = await publicClient.readContract({
          address: tokenAddress, abi: erc20Abi, functionName: 'symbol'
        });
      } catch {}
      await recordEntryPrice(tokenAddress, parseFloat(amountMON), account.address, tokenSymbol);
      console.log(`   ✅ Entry price recorded: ${amountMON} MON`);
    } catch (e) {
      console.log(`   ⚠️  Could not record entry price: ${e.message}`);
    }
  }
  console.log(`\n✅ Done! Explorer: https://explorer.monad.xyz/tx/${hash}\n`);
}

async function recordEntryPrice(tokenAddress, entryValueMON, walletAddress, tokenSymbol) {
  let report = { timestamp: new Date().toISOString(), wallet: walletAddress, cycle: 'buy_record', positionsCount: 0, positions: [], summary: {} };
  try {
    const existing = await fs.readFile(reportPath, 'utf-8');
    report = JSON.parse(existing);
  } catch {}
  const existingIdx = report.positions.findIndex(p => (p.address || '').toLowerCase() === tokenAddress.toLowerCase());
  const position = existingIdx >= 0 ? report.positions[existingIdx] : {
    address: tokenAddress, symbol: tokenSymbol, name: '', balance: 0, balanceOnChain: 0,
    currentValueMON: entryValueMON, entryValueMON: entryValueMON, pnlPercent: 0, dataSource: 'buy_record', updatedAt: new Date().toISOString()
  };
  position.entryValueMON = entryValueMON;
  position.currentValueMON = entryValueMON;
  position.pnlPercent = 0;
  position.symbol = tokenSymbol;
  position.updatedAt = new Date().toISOString();
  if (existingIdx >= 0) report.positions[existingIdx] = position;
  else report.positions.push(position);
  report.timestamp = new Date().toISOString();
  report.wallet = walletAddress;
  report.positionsCount = report.positions.length;
  const dir = require('path').dirname(reportPath);
  await fs.mkdir(dir, { recursive: true }).catch(() => {});
  await fs.writeFile(reportPath, JSON.stringify(report, null, 2), 'utf-8');
}

main().catch(error => {
  console.error('\n❌ Error:', error.message);
  process.exit(1);
});
```

### trading/check-pnl.js

```javascript
#!/usr/bin/env node
/**
 * Check P&L for all positions and execute sells based on thresholds.
 * Uses nad.fun quote contract getAmountOut(token, balanceWei, false).
 * On revert, falls back to Agent API market price.
 * Reads entry price from positions_report.json (set by buy-token.js). Path: POSITIONS_REPORT_PATH or $HOME/nadfunagent.
 * Sells automatically if P&L >= +5% (take profit) or <= -10% (stop loss).
 * Run: node check-pnl.js [--auto-sell] [--dry-run]
 * Requires: MONAD_PRIVATE_KEY, MONAD_RPC_URL in env or .env (NADFUN_ENV_PATH or $HOME/nadfunagent/.env)
 */
const path = require('path');
const os = require('os');
const fs = require('fs').promises;
const defaultDataDir = path.join(os.homedir(), 'nadfunagent');
const { execSync } = require('child_process');
const { createPublicClient, http, erc20Abi } = require('viem');
const { privateKeyToAccount } = require('viem/accounts');
const { monadMainnet } = require('./monad-chains');

const NADFUN_QUOTE_CONTRACT = '0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea'; // nad.fun on-chain quote (LENS)
const API_URL = 'https://api.nadapp.net';
const TAKE_PROFIT_PERCENT = 5;  // +5% take profit
const STOP_LOSS_PERCENT = -10;  // -10% stop loss

const lensAbi = [
  {
    name: 'getAmountOut',
    type: 'function',
    stateMutability: 'view',
    inputs: [
      { name: 'token', type: 'address' },
      { name: 'amountIn', type: 'uint256' },
      { name: 'isBuy', type: 'bool' }
    ],
    outputs: [
      { name: 'router', type: 'address' },
      { name: 'amountOut', type: 'uint256' }
    ]
  }
];

async function loadConfig() {
  const envPath = process.env.NADFUN_ENV_PATH || path.join(defaultDataDir, '.env');
  try {
    const content = await fs.readFile(envPath, 'utf-8');
    const config = {};
    content.split('\n').forEach(line => {
      const m = line.match(/^([^=]+)=(.*)$/);
      if (m) config[m[1].trim()] = m[2].trim();
    });
    return config;
  } catch {
    return {};
  }
}

async function main() {
  const autoSell = process.argv.includes('--auto-sell');
  const dryRun = process.argv.includes('--dry-run');
  
  const config = await loadConfig();
  const privateKey = config.MONAD_PRIVATE_KEY || process.env.MONAD_PRIVATE_KEY;
  const rpcUrl = config.MONAD_RPC_URL || process.env.MONAD_RPC_URL || 'https://monad-mainnet.drpc.org';

  if (!privateKey) {
    const envPath = process.env.NADFUN_ENV_PATH || path.join(defaultDataDir, '.env');
    console.error(`Set MONAD_PRIVATE_KEY in ${envPath} or MONAD_PRIVATE_KEY env variable`);
    process.exit(1);
  }

  const account = privateKeyToAccount(privateKey);
  const walletAddress = account.address;

  const publicClient = createPublicClient({
    chain: monadMainnet,
    transport: http(rpcUrl)
  });

  console.log('🔍 Checking positions for sell signals...\n');
  console.log('Wallet:', walletAddress);
  console.log('');

  let holdingsData;
  try {
    const res = await fetch(`${API_URL}/agent/holdings/${walletAddress}?limit=100`, {
      headers: { Accept: 'application/json', 'User-Agent': 'Nadfun-CheckPnl/1.0' }
    });
    holdingsData = await res.json();
  } catch (e) {
    console.error('Failed to fetch holdings:', e.message);
    process.exit(1);
  }

  const tokens = Array.isArray(holdingsData.tokens) ? holdingsData.tokens : [];
  if (tokens.length === 0) {
    console.log('No positions reported by API.');
    return;
  }

  let previousReport = null;
  try {
    const reportPath = process.env.POSITIONS_REPORT_PATH || path.join(defaultDataDir, 'positions_report.json');
    const raw = await fs.readFile(reportPath, 'utf-8');
    previousReport = JSON.parse(raw);
  } catch {
    // no previous report
  }

  const positions = [];

  for (const holding of tokens) {
    const tokenAddress = holding.token_info?.token_id;
    if (!tokenAddress) continue;

    let balanceWei;
    try {
      balanceWei = await publicClient.readContract({
        address: tokenAddress,
        abi: erc20Abi,
        functionName: 'balanceOf',
        args: [walletAddress]
      });
    } catch {
      continue;
    }

    if (balanceWei === 0n) continue;

    const symbol = holding.token_info?.symbol || 'UNKNOWN';
    const balanceNum = Number(balanceWei) / 1e18;

    let currentValueMON = 0;
    let dataSource = 'api';

    try {
      const [router, amountOutWei] = await publicClient.readContract({
        address: NADFUN_QUOTE_CONTRACT,
        abi: lensAbi,
        functionName: 'getAmountOut',
        args: [tokenAddress, balanceWei, false]  // nad.fun quote: (token, amountIn, isBuy)
      });
      currentValueMON = Number(amountOutWei) / 1e18;
      dataSource = 'onchain';
    } catch (e) {
      try {
        const mRes = await fetch(`${API_URL}/agent/market/${tokenAddress}`, {
          headers: { Accept: 'application/json' }
        });
        const market = await mRes.json();
        const price = parseFloat(market?.market_info?.price) || 0;
        if (price > 0) {
          currentValueMON = price * balanceNum;
        }
      } catch {
        // skip
      }
    }

    const prev = previousReport?.positions?.find(p =>
      (p.address || '').toLowerCase() === tokenAddress.toLowerCase()
    );
    const entryValueMON = prev?.entryValueMON ?? currentValueMON;
    const pnlPercent = entryValueMON > 0
      ? ((currentValueMON - entryValueMON) / entryValueMON) * 100
      : 0;

    positions.push({
      address: tokenAddress,
      symbol: symbol,
      name: holding.token_info?.name || '',
      balance: balanceNum,
      currentValueMON,
      entryValueMON,
      pnlPercent,
      dataSource
    });

    const pnlStr = pnlPercent >= 0 ? `+${pnlPercent.toFixed(2)}%` : `${pnlPercent.toFixed(2)}%`;
    const shouldSell = pnlPercent >= TAKE_PROFIT_PERCENT || pnlPercent <= STOP_LOSS_PERCENT;
    const reason = pnlPercent >= TAKE_PROFIT_PERCENT ? 'take profit' : pnlPercent <= STOP_LOSS_PERCENT ? 'stop loss' : null;
    const action = shouldSell 
      ? (pnlPercent >= TAKE_PROFIT_PERCENT ? '🟢 SELL (take profit)' : '🔴 SELL (stop loss)')
      : '⚪ HOLD';
    
    console.log(`${symbol}: ${balanceNum.toFixed(2)} tokens | ${currentValueMON.toFixed(4)} MON | Entry: ${entryValueMON.toFixed(4)} MON | P&L ${pnlStr} (${dataSource}) | ${action}`);
    
    // Auto-sell if threshold reached
    if (shouldSell && autoSell && !dryRun) {
      console.log(`   🔄 Executing sell: ${reason}...`);
      try {
        const env = { ...process.env, NAD_PRIVATE_KEY: privateKey };
        execSync(
          `node sell-token.js --token ${tokenAddress} --amount all --slippage 300`,
          { cwd: __dirname, env, stdio: 'inherit' }
        );
        console.log(`   ✅ Sold ${symbol}`);
        await new Promise(r => setTimeout(r, 3000)); // Rate limit
      } catch (e) {
        console.error(`   ❌ Failed to sell ${symbol}:`, e.message || e);
      }
    }
  }

  console.log('');
  const sellCount = positions.filter(p => {
    const pnl = p.entryValueMON > 0 ? ((p.currentValueMON - p.entryValueMON) / p.entryValueMON) * 100 : 0;
    return pnl >= TAKE_PROFIT_PERCENT || pnl <= STOP_LOSS_PERCENT;
  }).length;
  console.log(`✅ Processed ${positions.length} positions. ${sellCount} position(s) meet sell criteria.`);
  if (!autoSell && sellCount > 0) {
    console.log(`   Run with --auto-sell to execute sells automatically.`);
  }
}

main().catch(e => {
  console.error(e);
  process.exit(1);
});
```

### trading/execute-bonding-v2.js

```javascript
#!/usr/bin/env node
const { createPublicClient, http, erc20Abi } = require('viem');
const { privateKeyToAccount } = require('viem/accounts');
const { monadMainnet } = require('./monad-chains');
const { exec } = require('child_process');
const { promisify } = require('util');
const path = require('path');
const os = require('os');
const fs = require('fs').promises;

const execAsync = promisify(exec);
const defaultDataDir = path.join(os.homedir(), 'nadfunagent');

async function loadConfig() {
  const envPath = process.env.NADFUN_ENV_PATH || path.join(defaultDataDir, '.env');
  const envContent = await fs.readFile(envPath, 'utf-8');
  
  const config = {};
  envContent.split('\n').forEach(line => {
    const match = line.match(/^([^=]+)=(.*)$/);
    if (match) {
      config[match[1].trim()] = match[2].trim();
    }
  });
  
  return config;
}

async function checkTokenBalance(publicClient, tokenAddress, walletAddress) {
  try {
    const balance = await publicClient.readContract({
      address: tokenAddress,
      abi: erc20Abi,
      functionName: 'balanceOf',
      args: [walletAddress]
    });
    return balance;
  } catch (error) {
    return 0n;
  }
}

async function fetchAPI(url, retries = 3) {
  for (let i = 0; i < retries; i++) {
    try {
      const response = await fetch(url, {
        headers: {
          'Accept': 'application/json',
          'User-Agent': 'OpenClaw-Agent/1.0'
        }
      });
      
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      
      return await response.json();
    } catch (error) {
      if (i === retries - 1) throw error;
      await new Promise(r => setTimeout(r, 2000 * (i + 1)));
    }
  }
}

async function main() {
  console.log('🤖 Nad.fun Autonomous Trading - BONDING CURVE FOCUS');
  console.log('⏰ Time:', new Date().toISOString());
  console.log('');
  
  const config = await loadConfig();
  const privateKey = config.MONAD_PRIVATE_KEY;
  const apiUrl = 'https://api.nadapp.net';
  const baseUrl = 'https://nad.fun';
  
  const account = privateKeyToAccount(privateKey);
  const walletAddress = account.address;
  const rpcUrl = config.MONAD_RPC_URL || 'https://monad-mainnet.drpc.org';
  
  const publicClient = createPublicClient({
    chain: monadMainnet,
    transport: http(rpcUrl)
  });
  
  console.log('📊 Wallet:', walletAddress);
  console.log('');
  
  // STEP 1: Check positions using check-pnl.js for proper P&L calculation
  console.log('🔍 STEP 1: Checking positions for sell signals (+5% or -10%)...');
  
  try {
    // Use check-pnl.js which properly reads entry price from positions_report.json
    // and calculates P&L: (currentValueMON - entryValueMON) / entryValueMON * 100
    // With --auto-sell: automatically sells positions with P&L >= +5% or <= -10%
    const checkPnlCmd = `cd "${scriptDir}" && node check-pnl.js --auto-sell`;
    const { stdout: pnlOutput } = await execAsync(checkPnlCmd);
    console.log(pnlOutput);
    
    const sellMatches = pnlOutput.match(/✅ Sold \w+/g);
    const sellCount = sellMatches ? sellMatches.length : 0;
    if (sellCount > 0) {
      console.log(`   ✅ ${sellCount} position(s) sold automatically.`);
    }
    console.log(`   ✅ Position check complete`);
  } catch (error) {
    console.log(`   ⚠️  ${error.message}`);
  }
  
  console.log('');
  
  // STEP 2: Scan markets using multiple methods
  console.log('🔍 STEP 2: Scanning markets for bonding curve tokens...');
  
  const bondingTokens = new Map();
  
  // Method 1: New events
  try {
    const events = await fetchAPI(`${baseUrl}/api/token/new-event`);
    
    for (const event of events) {
      const tokenInfo = event.token_info;
      if (tokenInfo && tokenInfo.is_graduated === false) {
        bondingTokens.set(tokenInfo.token_id, tokenInfo);
      }
    }
    
    console.log(`   Method 1 (New Events): ${bondingTokens.size} bonding tokens`);
  } catch (error) {
    console.log(`   ⚠️  Method 1 failed`);
  }
  
  await new Promise(r => setTimeout(r, 2000));
  
  // Method 2: Creation time API (base64 encoded)
  try {
    const response = await fetch(`${apiUrl}/order/creation_time?page=1&limit=100&is_nsfw=false&direction=DESC`, {
      headers: { 'Accept': 'application/json', 'User-Agent': 'OpenClaw-Agent/1.0' }
    });
    
    const responseText = await response.text();
    const decoded = Buffer.from(responseText, 'base64').toString('utf-8');
    const data = JSON.parse(decoded);
    
    for (const token of data.tokens || []) {
      const tokenInfo = token.token_info;
      if (tokenInfo && tokenInfo.is_graduated === false && tokenInfo.token_id) {
        bondingTokens.set(tokenInfo.token_id, tokenInfo);
      }
    }
    
    console.log(`   Method 2 (Creation Time): ${bondingTokens.size} total bonding tokens`);
  } catch (error) {
    console.log(`   ⚠️  Method 2 failed`);
  }
  
  console.log('');
  
  // STEP 3: Analyze bonding tokens (LOWERED thresholds for early-stage)
  console.log('🔍 STEP 3: Analyzing bonding curve tokens...');
  console.log('   Using relaxed thresholds: liquidity ≥1 MON, holders ≥1');
  console.log('');
  
  const scoredTokens = [];
  
  for (const [tokenId, tokenInfo] of bondingTokens) {
    try {
      const marketData = await fetchAPI(`${apiUrl}/agent/market/${tokenId}`);
      
      const liquidity = parseFloat(marketData.market_info?.reserve_native || 0) / 1e18;
      const holders = parseInt(marketData.market_info?.holder_count || 0);
      const volume = parseFloat(marketData.market_info?.volume || 0) / 1e18;
      const percentChange = parseFloat(marketData.percent || 0);
      const isGraduated = marketData.token_info?.is_graduated;
      
      // Relaxed thresholds for bonding curve (early-stage)
      if (liquidity < 1 || holders < 1) continue;
      
      // CRITICAL: Verify still on bonding curve
      if (isGraduated === true) {
        console.log(`   ⚠️  Skipping ${tokenInfo.symbol}: graduated to DEX`);
        continue;
      }
      
      // Score calculation (adjusted for early-stage)
      let liquidityScore = 0;
      if (liquidity >= 100000) liquidityScore = 100;
      else if (liquidity >= 50000) liquidityScore = 80;
      else if (liquidity >= 10000) liquidityScore = 60;
      else if (liquidity >= 1000) liquidityScore = 40;
      else if (liquidity >= 100) liquidityScore = 20;
      
      let momentumScore = 0;
      if (percentChange >= 50) momentumScore = 100;
      else if (percentChange >= 20) momentumScore = 80;
      else if (percentChange >= 10) momentumScore = 60;
      else if (percentChange >= 5) momentumScore = 40;
      else if (percentChange >= 0) momentumScore = 20;
      
      let volumeScore = 0;
      if (volume >= 100000) volumeScore = 100;
      else if (volume >= 50000) volumeScore = 80;
      else if (volume >= 10000) volumeScore = 60;
      else if (volume >= 1000) volumeScore = 40;
      else if (volume >= 100) volumeScore = 20;
      
      let holderScore = 0;
      if (holders >= 100) holderScore = 100;
      else if (holders >= 50) holderScore = 80;
      else if (holders >= 10) holderScore = 60;
      else if (holders >= 5) holderScore = 40;
      else if (holders >= 1) holderScore = 20;
      
      const totalScore = Math.round(
        liquidityScore * 0.35 +
        momentumScore * 0.20 +
        volumeScore * 0.25 +
        holderScore * 0.10 +
        10 * 0.10
      );
      
      scoredTokens.push({
        address: tokenId,
        symbol: tokenInfo.symbol || 'UNKNOWN',
        liquidity,
        holders,
        volume,
        percentChange,
        score: totalScore
      });
      
      await new Promise(r => setTimeout(r, 400));
    } catch (error) {
      // Skip
    }
  }
  
  scoredTokens.sort((a, b) => b.score - a.score);
  
  console.log(`   Analyzed: ${scoredTokens.length} bonding curve tokens`);
  console.log('');
  
  // Print top 10
  console.log('📊 TOP BONDING CURVE TOKENS:');
  for (const token of scoredTokens.slice(0, 10)) {
    console.log(`   ${token.symbol}: Score ${token.score} | ${token.liquidity.toFixed(0)} MON | ${token.holders}H | Vol ${token.volume.toFixed(0)} | ${token.percentChange >= 0 ? '+' : ''}${token.percentChange.toFixed(1)}%`);
  }
  console.log('');
  
  // STEP 4: Buy top 5 scoring ≥50
  console.log('🔍 STEP 4: Executing buy orders (score ≥50, top 5)...');
  
  const buyTargets = scoredTokens.filter(t => t.score >= 50).slice(0, 5);
  
  if (buyTargets.length === 0) {
    console.log('   ❌ No bonding curve tokens scored ≥50');
  } else {
    console.log(`   Buying ${buyTargets.length} tokens:`);
    console.log('');
    
    for (const target of buyTargets) {
      console.log(`   💰 ${target.symbol} | Score ${target.score} | ${target.liquidity.toFixed(0)} MON liquidity`);
      
      const buyCmd = `cd "${scriptDir}" && NAD_PRIVATE_KEY=${privateKey} node buy-token.js ${target.address} 0.15 --slippage=300`;
      
      try {
        const { stdout } = await execAsync(buyCmd);
        console.log(stdout);
        
        await new Promise(r => setTimeout(r, 3000));
        const balance = await checkTokenBalance(publicClient, target.address, walletAddress);
        
        if (balance > 0n) {
          console.log(`   ✅ On-chain verified: ${(Number(balance) / 1e18).toFixed(2)} tokens`);
        }
      } catch (error) {
        console.log(`   ❌ ${error.message}`);
      }
      
      await new Promise(r => setTimeout(r, 3000));
    }
  }
  
  console.log('');
  
  // STEP 5: Final portfolio with P&L
  console.log('📊 STEP 4: Final Portfolio');
  try {
    const finalPnlCmd = `cd "${scriptDir}" && node check-pnl.js`;
    const { stdout: finalOutput } = await execAsync(finalPnlCmd);
    
    // Extract positions from output
    const lines = finalOutput.split('\n');
    const positions = [];
    let totalInvested = 0;
    
    for (const line of lines) {
      // Format: "SYMBOL: balance tokens | currentValue MON | Entry: entryValue MON | P&L +/-X% (source) | ACTION"
      const match = line.match(/(\w+):\s+([\d.]+)\s+tokens\s+\|\s+([\d.]+)\s+MON\s+\|\s+Entry:\s+([\d.]+)\s+MON\s+\|\s+P&L\s+([+-]?[\d.]+)%/);
      if (match) {
        const [, symbol, balance, currentValue, entryValue, pnl] = match;
        positions.push({
          symbol,
          balance: parseFloat(balance),
          currentValueMON: parseFloat(currentValue),
          entryValueMON: parseFloat(entryValue),
          pnlPercent: parseFloat(pnl)
        });
        totalInvested += parseFloat(entryValue);
      }
    }
    
    if (positions.length > 0) {
      console.log('');
      for (const pos of positions) {
        const pnlStr = pos.pnlPercent >= 0 ? `+${pos.pnlPercent.toFixed(2)}%` : `${pos.pnlPercent.toFixed(2)}%`;
        console.log(`${pos.symbol}: ${pos.balance.toFixed(2)} tokens | ${pos.currentValueMON.toFixed(4)} MON value | P&L: ${pnlStr}`);
      }
      console.log(`Total Invested This Cycle: ${totalInvested.toFixed(2)} MON`);
      console.log(`Active Positions: ${positions.length} tokens`);
    } else {
      console.log('   (Run check-pnl.js separately for detailed P&L)');
    }
  } catch (error) {
    console.log(`   ⚠️  Could not generate final portfolio: ${error.message}`);
  }
  
  console.log('');
  console.log('✅ Trading cycle complete!');
  console.log('');
  console.log('📊 SUMMARY:');
  console.log(`   Wallet: ${walletAddress}`);
  console.log(`   Bonding tokens scanned: ${bondingTokens.size}`);
  console.log(`   Bonding tokens analyzed: ${scoredTokens.length}`);
  console.log(`   Buy orders: ${buyTargets.length}`);
}

main().catch(console.error);
```

### trading/fix-entry-prices.js

```javascript
#!/usr/bin/env node
/**
 * Fix entry prices for existing positions. Sets entryValueMON = 0.15 MON for positions bought today.
 * Run: node fix-entry-prices.js
 */
const fs = require('fs').promises;
const { createPublicClient, http, erc20Abi } = require('viem');
const { privateKeyToAccount } = require('viem/accounts');
const { monadMainnet } = require('./monad-chains');

const API_URL = 'https://api.nadapp.net';
const path = require('path');
const os = require('os');
const defaultDataDir = path.join(os.homedir(), 'nadfunagent');

async function loadConfig() {
  const envPath = process.env.NADFUN_ENV_PATH || path.join(defaultDataDir, '.env');
  try {
    const content = await fs.readFile(envPath, 'utf-8');
    const config = {};
    content.split('\n').forEach(line => {
      const m = line.match(/^([^=]+)=(.*)$/);
      if (m) config[m[1].trim()] = m[2].trim();
    });
    return config;
  } catch {
    return {};
  }
}

async function main() {
  const config = await loadConfig();
  const privateKey = config.MONAD_PRIVATE_KEY || process.env.MONAD_PRIVATE_KEY;
  const rpcUrl = config.MONAD_RPC_URL || process.env.MONAD_RPC_URL || 'https://monad-mainnet.drpc.org';

  if (!privateKey) {
    const envPath = process.env.NADFUN_ENV_PATH || path.join(defaultDataDir, '.env');
    console.error(`Set MONAD_PRIVATE_KEY in ${envPath} or MONAD_PRIVATE_KEY env variable`);
    process.exit(1);
  }

  const account = privateKeyToAccount(privateKey);
  const walletAddress = account.address;

  const publicClient = createPublicClient({
    chain: monadMainnet,
    transport: http(rpcUrl)
  });

  console.log('🔧 Fixing entry prices for existing positions...\n');
  console.log('Wallet:', walletAddress);
  console.log('');

  // Get holdings from API
  let holdingsData;
  try {
    const res = await fetch(`${API_URL}/agent/holdings/${walletAddress}?limit=100`, {
      headers: { Accept: 'application/json', 'User-Agent': 'Fix-Entry-Prices/1.0' }
    });
    holdingsData = await res.json();
  } catch (e) {
    console.error('Failed to fetch holdings:', e.message);
    process.exit(1);
  }

  const tokens = Array.isArray(holdingsData.tokens) ? holdingsData.tokens : [];
  
  // Load or create report
  let report = {
    timestamp: new Date().toISOString(),
    wallet: walletAddress,
    cycle: 'fix_entry_prices',
    positionsCount: 0,
    positions: [],
    summary: {}
  };

  try {
    const existing = await fs.readFile(REPORT_PATH, 'utf-8');
    const parsed = JSON.parse(existing);
    if (parsed && Array.isArray(parsed.positions)) {
      report = parsed;
    }
  } catch {
    // Create new
  }

  // Optional: add known entry prices for backfill (address, symbol, entryValue in MON)
  const knownPositions = [
    // Example: { address: '0x...', symbol: 'TOKEN', entryValue: 0.15 },
  ];

  console.log('Setting entry prices:\n');

  for (const holding of tokens) {
    const tokenAddress = holding.token_info?.token_id;
    if (!tokenAddress) continue;

    const balance = await publicClient.readContract({
      address: tokenAddress,
      abi: erc20Abi,
      functionName: 'balanceOf',
      args: [walletAddress]
    });

    if (balance === 0n) continue;

    const symbol = holding.token_info?.symbol || 'UNKNOWN';
    
    // Find if we know the entry price
    const known = knownPositions.find(p => 
      p.address.toLowerCase() === tokenAddress.toLowerCase() || p.symbol === symbol
    );
    
    const entryValueMON = known?.entryValue || 0.15; // Default 0.15 if not known

    const existingIdx = report.positions.findIndex(p =>
      (p.address || '').toLowerCase() === tokenAddress.toLowerCase()
    );

    const position = existingIdx >= 0 ? report.positions[existingIdx] : {
      address: tokenAddress,
      symbol: symbol,
      name: holding.token_info?.name || '',
      balance: Number(balance) / 1e18,
      balanceOnChain: Number(balance) / 1e18,
      currentValueMON: 0,
      entryValueMON: entryValueMON,
      pnlPercent: 0,
      dataSource: 'fix_entry_prices',
      updatedAt: new Date().toISOString()
    };

    // Update entry price
    position.entryValueMON = entryValueMON;
    position.address = tokenAddress;
    position.symbol = symbol;
    position.updatedAt = new Date().toISOString();

    if (existingIdx >= 0) {
      report.positions[existingIdx] = position;
    } else {
      report.positions.push(position);
    }

    console.log(`✅ ${symbol} (${tokenAddress}): entryValueMON = ${entryValueMON} MON`);
  }

  report.timestamp = new Date().toISOString();
  report.wallet = walletAddress;
  report.positionsCount = report.positions.length;

  // Ensure directory exists
  const dir = require('path').dirname(reportPath);
  try {
    await fs.mkdir(dir, { recursive: true });
  } catch {
    // Directory might already exist
  }

  await fs.writeFile(reportPath, JSON.stringify(report, null, 2), 'utf-8');
  console.log(`\n✅ Entry prices fixed! Saved to ${reportPath}`);
  console.log(`   Total positions: ${report.positions.length}`);
}

main().catch(e => {
  console.error(e);
  process.exit(1);
});
```

### trading/monad-chains.js

```javascript
const monadMainnet = {
  id: 143,
  name: 'Monad Mainnet',
  network: 'monad',
  nativeCurrency: { name: 'MON', symbol: 'MON', decimals: 18 },
  rpcUrls: {
    default: { http: ['https://monad-mainnet.drpc.org'] },
    public: { http: ['https://monad-mainnet.drpc.org'] }
  },
  blockExplorers: {
    default: { name: 'Monad Explorer', url: 'https://explorer.monad.xyz' }
  }
};

const monadTestnet = {
  id: 10143,
  name: 'Monad Testnet',
  network: 'monad-testnet',
  nativeCurrency: { name: 'MON', symbol: 'MON', decimals: 18 },
  rpcUrls: {
    default: { http: ['https://monad-testnet.drpc.org'] },
    public: { http: ['https://monad-testnet.drpc.org'] }
  },
  blockExplorers: {
    default: { name: 'Monad Testnet Explorer', url: 'https://testnet.monad.xyz' }
  }
};

module.exports = { monadMainnet, monadTestnet };
```

### trading/package.json

```json
{
  "name": "nadfun-trading-scripts",
  "version": "1.0.0",
  "description": "Nad.fun trading scripts: buy, sell, P&L, autonomous cycle. Mainnet only.",
  "main": "check-pnl.js",
  "scripts": {
    "buy": "node buy-token.js",
    "sell": "node sell-token.js",
    "sell-all": "node sell-all.js",
    "pnl": "node check-pnl.js",
    "cycle": "node execute-bonding-v2.js"
  },
  "keywords": ["nadfun", "monad", "trading", "bonding-curve"],
  "license": "MIT",
  "dependencies": {
    "viem": "^2.21.0",
    "ethers": "^6.16.0"
  }
}
```

### trading/sell-all.js

```javascript
#!/usr/bin/env node
/**
 * Sell ALL token positions (bonding curve + DEX). Uses Agent API holdings + on-chain balance.
 * Run: node sell-all.js [--slippage 300] [--dry-run]
 * Requires: MONAD_PRIVATE_KEY in .env (NADFUN_ENV_PATH or $HOME/nadfunagent/.env), or NAD_PRIVATE_KEY for sell-token.js
 */
const path = require('path');
const os = require('os');
const fs = require('fs').promises;
const defaultDataDir = path.join(os.homedir(), 'nadfunagent');
const { execSync } = require('child_process');
const { createPublicClient, http, erc20Abi } = require('viem');
const { privateKeyToAccount } = require('viem/accounts');
const { monadMainnet } = require('./monad-chains');

const API_URL = 'https://api.nadapp.net';
const SKILL_DIR = __dirname;

async function loadConfig() {
  const envPath = process.env.NADFUN_ENV_PATH || path.join(defaultDataDir, '.env');
  try {
    const content = await fs.readFile(envPath, 'utf-8');
    const config = {};
    content.split('\n').forEach(line => {
      const m = line.match(/^([^=]+)=(.*)$/);
      if (m) config[m[1].trim()] = m[2].trim();
    });
    return config;
  } catch {
    return {};
  }
}

async function main() {
  const args = process.argv.slice(2);
  const dryRun = args.includes('--dry-run');
  let slippageBps = 300;
  const slippageIdx = args.indexOf('--slippage');
  if (slippageIdx >= 0 && args[slippageIdx + 1]) slippageBps = parseInt(args[slippageIdx + 1], 10) || 300;

  const config = await loadConfig();
  const privateKey = config.MONAD_PRIVATE_KEY || process.env.MONAD_PRIVATE_KEY;
  const rpcUrl = config.MONAD_RPC_URL || process.env.MONAD_RPC_URL || 'https://monad-mainnet.drpc.org';

  if (!privateKey) {
    console.error('Set MONAD_PRIVATE_KEY in', path.join(defaultDataDir, '.env'), 'or NADFUN_ENV_PATH');
    process.exit(1);
  }

  const account = privateKeyToAccount(privateKey);
  const walletAddress = account.address;
  const publicClient = createPublicClient({ chain: monadMainnet, transport: http(rpcUrl) });

  console.log('🔄 Sell ALL tokens');
  console.log('Wallet:', walletAddress);
  if (dryRun) console.log('⚠️  DRY RUN — no sells will be executed\n');

  let holdingsData;
  try {
    const res = await fetch(`${API_URL}/agent/holdings/${walletAddress}?limit=100`, {
      headers: { Accept: 'application/json', 'User-Agent': 'Nadfun-SellAll/1.0' }
    });
    holdingsData = await res.json();
  } catch (e) {
    console.error('Failed to fetch holdings:', e.message);
    process.exit(1);
  }

  const tokens = Array.isArray(holdingsData.tokens) ? holdingsData.tokens : [];
  const toSell = [];
  for (const holding of tokens) {
    const tokenAddress = holding.token_info?.token_id;
    if (!tokenAddress) continue;
    let balanceWei;
    try {
      balanceWei = await publicClient.readContract({
        address: tokenAddress, abi: erc20Abi, functionName: 'balanceOf', args: [walletAddress]
      });
    } catch { continue; }
    if (balanceWei > 0n) toSell.push({ address: tokenAddress, symbol: holding.token_info?.symbol || 'UNKNOWN', balance: balanceWei });
  }

  if (toSell.length === 0) {
    console.log('No token positions to sell.');
    return;
  }

  console.log(`Found ${toSell.length} position(s) to sell:\n`);
  toSell.forEach((p, i) => console.log(`  ${i + 1}. ${p.symbol} (${p.address})`));
  console.log('');

  if (dryRun) {
    console.log('Dry run: would run for each: node sell-token.js --token <addr> --amount all --slippage', slippageBps);
    return;
  }

  const env = { ...process.env, NAD_PRIVATE_KEY: privateKey };
  for (let i = 0; i < toSell.length; i++) {
    const pos = toSell[i];
    console.log(`\n[${i + 1}/${toSell.length}] Selling ${pos.symbol} (${pos.address})...`);
    try {
      execSync(`node sell-token.js --token ${pos.address} --amount all --slippage ${slippageBps}`, { cwd: SKILL_DIR, env, stdio: 'inherit' });
    } catch (e) {
      console.error(`❌ Failed to sell ${pos.symbol}:`, e.message || e);
    }
    if (i < toSell.length - 1) {
      console.log('Waiting 3s before next sell...');
      await new Promise(r => setTimeout(r, 3000));
    }
  }
  console.log('\n✅ Sell-all finished.');
}

main().catch(e => {
  console.error(e);
  process.exit(1);
});
```

### trading/sell-token.js

```javascript
#!/usr/bin/env node

const { ethers } = require('ethers');

// Network configuration for Monad Mainnet (mainnet only)
const CONFIG = {
  CHAIN_ID: 143,
  RPC_URL: 'https://rpc.monad.xyz',
  LENS: '0x7e78A8DE94f21804F7a17F4E8BF9EC2c872187ea',
  BONDING_CURVE_ROUTER: '0x6F6B8F1a20703309951a5127c45B49b1CD981A22',
  DEX_ROUTER: '0x0B79d71AE99528D1dB24A4148b5f4F865cc2b137',
};

// ABIs
const lensAbi = [
  {
    name: 'getAmountOut',
    type: 'function',
    stateMutability: 'view',
    inputs: [
      { name: 'token', type: 'address' },
      { name: 'amount', type: 'uint256' },
      { name: 'isBuy', type: 'bool' }
    ],
    outputs: [
      { name: 'router', type: 'address' },
      { name: 'amountOut', type: 'uint256' }
    ]
  }
];

const routerAbi = [
  {
    name: 'sell',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [
      {
        name: 'params',
        type: 'tuple',
        components: [
          { name: 'amountIn', type: 'uint256' },
          { name: 'amountOutMin', type: 'uint256' },
          { name: 'token', type: 'address' },
          { name: 'to', type: 'address' },
          { name: 'deadline', type: 'uint256' }
        ]
      }
    ],
    outputs: [{ name: 'amountOut', type: 'uint256' }]
  }
];

const erc20Abi = [
  {
    name: 'balanceOf',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'account', type: 'address' }],
    outputs: [{ type: 'uint256' }]
  },
  {
    name: 'approve',
    type: 'function',
    stateMutability: 'nonpayable',
    inputs: [
      { name: 'spender', type: 'address' },
      { name: 'amount', type: 'uint256' }
    ],
    outputs: [{ type: 'bool' }]
  },
  {
    name: 'symbol',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ type: 'string' }]
  },
  {
    name: 'decimals',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ type: 'uint8' }]
  }
];

async function main() {
  const args = process.argv.slice(2);
  let tokenAddress = null;
  let slippageBps = 100n;
  let sellAll = false;
  let amountToSell = null;

  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--token' && i + 1 < args.length) {
      tokenAddress = args[i + 1];
      i++;
    } else if (args[i] === '--amount' && i + 1 < args.length) {
      if (args[i + 1].toLowerCase() === 'all') {
        sellAll = true;
      } else {
        amountToSell = args[i + 1];
      }
      i++;
    } else if (args[i] === '--slippage' && i + 1 < args.length) {
      slippageBps = BigInt(args[i + 1]);
      i++;
    }
  }

  if (!tokenAddress) {
    console.error('❌ Error: --token required');
    process.exit(1);
  }

  const privateKey = process.env.NAD_PRIVATE_KEY || process.env.MONAD_PRIVATE_KEY;
  if (!privateKey) {
    console.error('❌ Error: NAD_PRIVATE_KEY or MONAD_PRIVATE_KEY not set');
    process.exit(1);
  }

  const rpcUrl = process.env.MONAD_RPC_URL || CONFIG.RPC_URL;
  console.log('\n🔄 Nad.fun Token Sell (mainnet)');
  console.log('='.repeat(50));
  const provider = new ethers.JsonRpcProvider(rpcUrl);
  const wallet = new ethers.Wallet(privateKey, provider);
  console.log(`👛 Wallet: ${wallet.address}`);
  console.log(`🪙 Token: ${tokenAddress}`);

  const tokenContract = new ethers.Contract(tokenAddress, erc20Abi, provider);
  let tokenSymbol = 'TOKEN';
  let tokenDecimals = 18;
  try {
    tokenSymbol = await tokenContract.symbol();
    tokenDecimals = await tokenContract.decimals();
    console.log(`📊 Token: ${tokenSymbol} (${tokenDecimals} decimals)`);
  } catch (e) {
    console.log('⚠️  Could not fetch token info, using defaults');
  }

  console.log('\n📊 Step 1: Checking token balance...');
  const balanceBefore = await tokenContract.balanceOf(wallet.address);
  console.log(`Balance: ${ethers.formatUnits(balanceBefore, tokenDecimals)} ${tokenSymbol}`);
  if (balanceBefore === 0n) {
    console.error('❌ Error: No tokens to sell');
    process.exit(1);
  }

  let amountIn;
  if (sellAll) {
    amountIn = balanceBefore;
    console.log(`💰 Selling ALL tokens: ${ethers.formatUnits(amountIn, tokenDecimals)} ${tokenSymbol}`);
  } else if (amountToSell) {
    amountIn = ethers.parseUnits(amountToSell, tokenDecimals);
    console.log(`💰 Selling: ${ethers.formatUnits(amountIn, tokenDecimals)} ${tokenSymbol}`);
  } else {
    amountIn = balanceBefore;
    console.log(`💰 Selling ALL tokens (default): ${ethers.formatUnits(amountIn, tokenDecimals)} ${tokenSymbol}`);
  }
  if (amountIn > balanceBefore) {
    console.error('❌ Error: Insufficient balance');
    process.exit(1);
  }

  console.log('\n💡 Step 2: Getting quote from LENS (nad.fun quote contract)...');
  const lensContract = new ethers.Contract(CONFIG.LENS, lensAbi, provider);
  let router, amountOut;
  try {
    [router, amountOut] = await lensContract.getAmountOut(tokenAddress, amountIn, false);
    console.log(`Router: ${router}`);
    console.log(`Expected MON out: ${ethers.formatEther(amountOut)} MON`);
  } catch (e) {
    console.error('❌ Error getting quote:', e.message);
    process.exit(1);
  }

  const amountOutMin = (amountOut * (10000n - slippageBps)) / 10000n;
  const slippagePercent = Number(slippageBps) / 100;
  console.log(`⚖️  Slippage: ${slippagePercent}% (Min MON: ${ethers.formatEther(amountOutMin)} MON)`);

  console.log('\n✅ Step 3: Approving router...');
  const tokenContractWithSigner = tokenContract.connect(wallet);
  try {
    const approveTx = await tokenContractWithSigner.approve(router, amountIn);
    console.log(`Approve TX: ${approveTx.hash}`);
    await approveTx.wait();
    console.log('✅ Approval confirmed');
  } catch (e) {
    console.error('❌ Error approving:', e.message);
    process.exit(1);
  }

  console.log('\n💸 Step 4: Executing sell...');
  const deadline = BigInt(Math.floor(Date.now() / 1000) + 300);
  const routerContract = new ethers.Contract(router, routerAbi, wallet);
  const sellParams = {
    amountIn: amountIn,
    amountOutMin: amountOutMin,
    token: tokenAddress,
    to: wallet.address,
    deadline: deadline
  };
  try {
    const sellTx = await routerContract.sell(sellParams);
    console.log(`Sell TX: ${sellTx.hash}`);
    console.log(`Explorer: https://explorer.monad.xyz/tx/${sellTx.hash}`);
    const receipt = await sellTx.wait();
    console.log(`✅ Sell confirmed in block ${receipt.blockNumber}`);
  } catch (e) {
    console.error('❌ Error executing sell:', e.message);
    process.exit(1);
  }

  console.log('\n🔍 Step 5: Verifying balance change...');
  const balanceAfter = await tokenContract.balanceOf(wallet.address);
  const balanceChange = balanceBefore - balanceAfter;
  console.log(`Balance Before: ${ethers.formatUnits(balanceBefore, tokenDecimals)} ${tokenSymbol}`);
  console.log(`Balance After: ${ethers.formatUnits(balanceAfter, tokenDecimals)} ${tokenSymbol}`);
  console.log(`Tokens Sold: ${ethers.formatUnits(balanceChange, tokenDecimals)} ${tokenSymbol}`);
  if (balanceChange === 0n) {
    console.error('⚠️  WARNING: Balance did not decrease!');
    process.exit(1);
  }
  console.log('\n✅ Sell completed successfully!');
  console.log('='.repeat(50));
}

main().catch((error) => {
  console.error('❌ Fatal error:', error);
  process.exit(1);
});
```

