---
name: sports-betting
description: "Place and claim decentralized sports bets on-chain via Pinwin and Azuro: real-time odds, high liquidity, no custody. Fetch prematch and live games from the data-feed, pick a selection, then sign and submit. Use when the user wants to bet on sports with Pinwin, browse games, place a bet, or check or redeem winnings."
compatibility: "Requires Node, viem and @azuro-org/dictionaries (for human-readable market/selection names). Required env: BETTOR_PRIVATE_KEY (wallet private key; high-sensitivity). Optional env: POLYGON_RPC_URL (Polygon RPC); if unset, use default RPC(s) in references/polygon.md."
homepage: "https://github.com/skinnynoizze/pinwin-agent"
disable-model-invocation: true
metadata: {"openclaw":{"requires":{"bins":["node"],"env":["BETTOR_PRIVATE_KEY"]},"primaryEnv":"BETTOR_PRIVATE_KEY"}}
---

# Sports betting (Pinwin)

Place and claim **decentralized** sports bets on **Polygon** via [Pinwin](https://pinwin.xyz) and Azuro, with on-chain execution. The agent fetches **prematch and live** games from the data-feed, you pick a selection, then it calls Pinwin, signs (and optionally approves USDT), and submits.

**Invocation:** This skill is **invocation-only**: the assistant will not use it unless you explicitly ask (e.g. “place a bet with Pinwin”) or use the slash command. That avoids accidental bets.

---

## How to use (OpenClaw)

- **Invoke:** Use the slash command **`/sports_betting`** (or **`/skill sports-betting`**) and optionally add your request, e.g. `/sports_betting place 5 USDT on the first Premier League game` or `/sports_betting show my bets`.
- **Versatility:** The assistant should **ask you** for preferences when not specified: how many games to fetch (`first`), order (`turnover` vs `startsAt`), sport/country/league filters, and **which selection you want**. It should **not** suggest or pick a bet unless you explicitly ask for a suggestion (meaningful suggestions would require external data, e.g. news or stats, and could be a separate skill).

---

## When to use

- User wants to **place a bet** on a game (prematch or live): fetch games → choose a selection → call Pinwin `/agent/bet` → approve token if needed → sign EIP-712 → POST signature to returned `apiUrl`.
- User wants to **check bet status** (pending / resolved / won or lost) or **redeem winnings**: query the bets subgraph for the bettor’s bets (see [Check bet status](#check-bet-status-before-redeem)); when a bet has `isRedeemable && !isRedeemed`, call Pinwin `/agent/claim` with those `betIds` → sign and send the returned transaction with viem.

---

## Prerequisites

### Credentials (required env)

- **BETTOR_PRIVATE_KEY** — Wallet private key (hex) for signing bets and claim transactions. High-sensitivity; do not log or expose. Required for placing and claiming. Use a dedicated betting wallet with minimal funds; do not use your primary wallet.

### Optional

- **POLYGON_RPC_URL** — Polygon RPC endpoint. If unset, the agent uses the default RPC(s) in [references/polygon.md](references/polygon.md) (e.g. Pocket Network, PublicNode).

### Other

- **@azuro-org/dictionaries** — required. The subgraph returns only `outcomeId` and odds; this package is the only way to map them to human-readable market and selection names (e.g. "Total Goals", "Over (2.5)"). See [references/dictionaries.md](references/dictionaries.md).
- **Addresses:** relayer, bet token, native gas token (POL), data-feed URL, and bets subgraph URL are in [references/polygon.md](references/polygon.md).
- **Balances:** The agent can use viem to check **POL** (gas) and **USDT** (stake + relayer fee) before placing a bet; if insufficient, inform the user and do not proceed. See [references/viem.md](references/viem.md).

---

## Flow (place a bet)

0. **Optional — check balances:** Ensure USDT ≥ stake and POL for gas; exact USDT = stake + payload’s relayerFeeAmount. See [references/viem.md](references/viem.md).
1. **Fetch games** – POST data-feed per [references/subgraph.md](references/subgraph.md) (state Prematch or Live). Get games with conditions (conditionId, outcomes: outcomeId, currentOdds). Names via [references/dictionaries.md](references/dictionaries.md) (`getSelectionName({ outcomeId, withPoint: true })`). Respect first, orderBy, filters or defaults.
2. **Choose selection** – Pick one (or more for combo) `conditionId` + `outcomeId` from an Active condition. **minOdds:** single = `Math.round(parseFloat(currentOdds) * 1e12)`; combo = product of each selection’s odds in 12-decimal space (e.g. (odds1×1e12 × odds2×1e12) / 1e12).
3. **Call Pinwin** – `POST https://api.pinwin.xyz/agent/bet` with JSON body (see [references/api.md](references/api.md)). Response: `{ "encoded": "<base64>" }`. Decode: `payload = JSON.parse(atob(response.encoded))`.
4. **Explain to user (before signing)** – Display payload: amount and selections from `signableClientBetData.bets`, relayerFeeAmount, apiUrl, environment, clientData (human-readable names per [references/dictionaries.md](references/dictionaries.md)); then a short summary. See [references/api.md](references/api.md).
5. **Approval (if needed)** – Check bet token’s `allowance(bettor, relayer)` on Polygon. If &lt; bet amount + relayer fee + 0.2 USDT, sign `approve(relayer, bet amount + relayer fee + 0.2 USDT)` on the bet token. Approval is bounded to this bet plus a small buffer for security; the agent may need to approve again for the next bet. Addresses: [references/polygon.md](references/polygon.md). Steps: [references/viem.md](references/viem.md).
6. **Verify payload vs user intent** – Amount and selections (from `bets`), **clientData.core** = **claimContract**, relayer from [references/polygon.md](references/polygon.md) only. See [references/api.md](references/api.md). If anything does not match, do not sign and inform the user.
7. **Sign and submit** – Use viem `signTypedData` with `payload.domain`, `payload.types`, `primaryType` (see [references/api.md](references/api.md)), and `message: payload.signableClientBetData`. Then POST to `payload.apiUrl` with `environment`, `bettor`, `betOwner`, `clientBetData` (= `payload.apiClientBetData`), `bettorSignature`. The **order id is in the POST response**: use `response.id`. If you get an order id, poll until the order settles (see [references/api.md](references/api.md)): GET `{apiBase}/bet/orders/{orderId}`. Success = response has `txHash`; failure = `state` is `Rejected` or `Canceled` (use `errorMessage`).

---

## Check bet status (before redeem)

To know when a bet is **resolved** and whether it **won** or **lost**, and whether the user can **redeem**, query the **bets subgraph** (different from the data-feed). See [references/bets-subgraph.md](references/bets-subgraph.md).

1. **Query bets** – POST a GraphQL query to the bets subgraph URL (Polygon: in [references/polygon.md](references/polygon.md)). Query `v3Bets` with `where: { bettor: "<bettor address>" }` (address in lowercase). To fetch only bets that can be claimed, add **`isRedeemable: true`** to the where clause (see [references/bets-subgraph.md](references/bets-subgraph.md)). Request at least: `betId`, `status`, `result`, `isRedeemable`, `isRedeemed`, `amount`, `payout`.
2. **Interpret** – **status** = `Accepted` (pending) | `Resolved` (settled) | `Canceled`. When **status === Resolved**, **result** = `Won` or `Lost`. When **isRedeemable === true** and **isRedeemed === false**, the user can claim; collect those bets’ **betId** values for the claim flow.

---

## Flow (claim)

Only for bets that are resolved (or canceled) and have **isRedeemable** true and **isRedeemed** false; get **betIds** from the bets subgraph (see [Check bet status](#check-bet-status-before-redeem)).

1. **Call Pinwin** – `POST https://api.pinwin.xyz/agent/claim` with `betIds` (array of on-chain bet ids) and `chain: "polygon"`. Decode the response `encoded` payload. **Explain to the user in human-readable terms** what they are sending: e.g. claiming winnings for bet IDs X, Y; the transaction will go to the Azuro ClientCore contract on Polygon; no value (ETH/POL) is sent. Display the **full** decoded claim payload (to, chainId, value, and any other keys returned) for transparency.
2. **Verify claim contract** – Ensure `payload.to` (lowercase) equals the documented **claimContract** (ClientCore) for Polygon in [references/polygon.md](references/polygon.md). This is the redeem contract for won/canceled bets, not the Cashout (early-exit) contract. If it does not match, do not send the tx and report the mismatch.
3. **Send tx** – Use viem `sendTransaction` with `{ to: payload.to, data: payload.data, value: 0n, chainId: payload.chainId }`. Wait for receipt. Details: [references/viem.md](references/viem.md).

---

## Example (place a single bet)

After fetching games and choosing one outcome:

```json
POST https://api.pinwin.xyz/agent/bet
{ "amount": 1000000, "minOdds": 1500000000000, "chain": "polygon", "selections": [{ "conditionId": "<from data-feed>", "outcomeId": 21 }] }
```

Decode `response.encoded`, sign `payload.signableClientBetData` with viem `signTypedData`, then POST to `payload.apiUrl` with `clientBetData` and `bettorSignature`.

## Example (claim)

Get **betIds** from the bets subgraph (e.g. query with `isRedeemable: true`). Then:

```json
POST https://api.pinwin.xyz/agent/claim
{ "betIds": [215843], "chain": "polygon" }
```

Decode `response.encoded` → `payload`. Display payload to the user; verify `payload.to` equals the claimContract (ClientCore) in [references/polygon.md](references/polygon.md). Then send tx with viem: `sendTransaction({ to: payload.to, data: payload.data, value: 0n, chainId: payload.chainId })`. Wait for receipt.

---

## Tools

| Step | Tool | Purpose |
|------|------|---------|
| Games | Data-feed subgraph (GraphQL) | Get games, conditions, outcomes, odds |
| Bet status | Bets subgraph (GraphQL) | Get bettor’s bets: status (Accepted/Resolved/Canceled), result (Won/Lost), isRedeemable, betId |
| Names | @azuro-org/dictionaries (required) | Map outcomeId → human-readable market/selection names; only way to get labels from subgraph data. |
| Bet/claim | Pinwin API | Get encoded payload and apiUrl |
| Chain | viem + RPC | getBalance (POL), readContract (allowance, balanceOf USDT), sendTransaction (approve, claim), signTypedData (bet) |

**Required packages:** `npm install viem @azuro-org/dictionaries`. Setup and chain calls: [references/viem.md](references/viem.md). Dictionaries usage: [references/dictionaries.md](references/dictionaries.md).

---

## Errors

- **Pinwin 4xx/5xx:** read `error` or `message` in the response body.
- **Subgraph:** check both HTTP status and `data.errors` in the JSON body (GraphQL can return 200 with `data.errors`).
- **Chain:** tx reverted, insufficient funds — report tx hash.

---

## Reference files

Load these when you need full request/response shapes, queries, or addresses:

- [references/api.md](references/api.md) – Pinwin POST /agent/bet and /agent/claim (request, response, decoded payload).
- [references/subgraph.md](references/subgraph.md) – Data-feed URL, canonical GraphQL query, example variables, filtering, response shape.
- [references/bets-subgraph.md](references/bets-subgraph.md) – Bets subgraph URL, query for bettor’s bets, status/result/isRedeemable, betId for claim.
- [references/dictionaries.md](references/dictionaries.md) – @azuro-org/dictionaries (getMarketName, getSelectionName; use withPoint: true for selection lines).
- [references/polygon.md](references/polygon.md) – Polygon data-feed URL, bets subgraph URL, native gas token (POL), relayer, betToken (USDT), environment.
- [references/viem.md](references/viem.md) – viem install, setup, getBalance (POL), balanceOf (USDT), allowance, approve, signTypedData, claim tx.

## [Additional Markdown]

### README.md

# Sports betting skill

AI agent skill for **Polygon** betting via [Pinwin](https://pinwin.xyz), with on-chain execution. This skill covers **Polygon only**. Fetch prematch and live games, markets, and odds from the **Azuro subgraph**; optionally place bets and claim winnings through the Pinwin API. Use it from [OpenClaw](https://docs.openclaw.ai) (or any AgentSkills-compatible assistant)—e.g. to list games only, or to bet and claim.

- **Entry point:** [SKILL.md](SKILL.md). Reference details in **references/** (api, subgraph, dictionaries, polygon, viem).
- **Invocation:** The skill is **invocation-only** (`disable-model-invocation: true`): the assistant will not use it automatically. You must explicitly ask (e.g. “place a bet with Pinwin”) or use the slash command (e.g. `/sports_betting`). This avoids accidental bets.
- **Packaging:** ZIP this folder for upload (ClawHub, etc.).

### references/api.md

# Pinwin API reference

**Base URL:** `https://api.pinwin.xyz`  
All requests: `Content-Type: application/json`. On error (4xx/5xx), body may have `error` or `message`.

## POST /agent/bet

**Request:** `amount` (number, USDT smallest units, 6 decimals), `minOdds` (positive integer, 12 decimals), `chain: "polygon"`, `selections` (array of `{ conditionId: string, outcomeId: number }`). Single: minOdds = one outcome’s odds × 1e12. Combo: minOdds = product of each selection’s odds in 12-decimal space (e.g. (o1×1e12 × o2×1e12) / 1e12).

**Response 200:** `{ "encoded": "<base64>" }`. Decode: `payload = JSON.parse(atob(response.encoded))`.

**Decoded payload:** `signableClientBetData`, `apiClientBetData`, `domain`, `types`, `apiUrl`, `environment`.

**Decoded payload structure (Azuro-aligned).** Top-level: `signableClientBetData`, `apiClientBetData`, `domain`, `types`, `apiUrl`, `environment`. **clientData** (under either): `attention`, `affiliate`, `core`, `expiresAt`, `chainId`, `relayerFeeAmount`, `isFeeSponsored`, `isBetSponsored`, `isSponsoredBetReturnable`. **Bet data:** Always use **`signableClientBetData.bets`** (array): one element = single, multiple = combo. Each element has `conditionId`, `outcomeId`, `amount`, `minOdds`, `nonce`. Azuro’s order API has ordinar (single) and combo (bets[]); Pinwin sets `apiUrl` and `apiClientBetData` accordingly—submit as returned.

**Before signing:** (1) **Display to the user** amount and selections from `signableClientBetData.bets` (with human-readable names from data-feed/dictionaries), `relayerFeeAmount`, `apiUrl`, `environment`, and all **clientData** fields. (2) Give a short **human-readable summary**: stake, selection/market names, relayer fee. (3) **Verify:** amount and selections (from `bets`) match the user’s request; **clientData.core** (lowercase) equals **claimContract** in [polygon.md](polygon.md). Use only the **relayer** from [polygon.md](polygon.md) for allowance/approve. If anything does not match, do not sign and report to the user.

**EIP-712 primaryType:** Use `primaryType: 'ClientComboBetData'` if `payload.types.ClientComboBetData` exists, otherwise `primaryType: 'ClientBetData'`. Pass this to viem `signTypedData` along with `domain`, `types`, and `message: payload.signableClientBetData`.

**After sign:** POST to `payload.apiUrl` with body: `environment`, `bettor`, `betOwner`, `clientBetData` (= `payload.apiClientBetData`), `bettorSignature` (hex with `0x`). The `apiUrl` in the payload may point to the Azuro/OnchainFeed order API (e.g. `https://api.onchainfeed.org/...`); use the URL returned in the payload.

**Order submission response (Azuro order API):** JSON with `id` (string, **order id**), `state` (e.g. `Created`, `Rejected`, `Canceled`, `Accepted`), and optional `errorMessage`, `error`. The order id is **always this response `id`** — use it for polling. On 4xx/5xx the response body may still be JSON with `state`, `error`, `errorMessage` (e.g. 409 and "Different games in one order" for invalid combo); when submission fails, show the user the status and body (or at least `errorMessage` / `error`).

**Poll order status (when you have an order id):** Same base URL as `apiUrl` (e.g. strip `/bet/orders/ordinar` or `/bet/orders/combo` to get the base). Request: **GET** `{apiBase}/bet/orders/{orderId}`. Poll until terminal: **success** = response includes `txHash`; **failure** = `state` is `Rejected` or `Canceled` (use `errorMessage` if present). Stop polling when you get `txHash` or a failure state.

## POST /agent/claim

**Request:** `betIds` (number[], on-chain bet ids — e.g. from bets subgraph where `isRedeemable: true`), `chain: "polygon"`.

**Response 200:** `{ "encoded": "<base64>" }`. Decode: `payload = JSON.parse(atob(response.encoded))`.

**Decoded payload:** `to` (contract address), `data` (hex calldata), `value` ("0"), `chainId` (number). **Explain to the user in human-readable terms** what the claim tx does: e.g. claiming winnings for bet IDs [X, Y], transaction target (Azuro ClientCore on Polygon), no value sent. You may also display the full decoded payload. Verify `payload.to` (lowercase) equals the **claimContract** (ClientCore) for Polygon in [polygon.md](polygon.md)—this is the redeem contract for won/canceled bets. If it does not match, do not send. Then send tx with viem: `sendTransaction({ to: payload.to, data: payload.data, value: 0n, chainId: payload.chainId })`. Wait for receipt.

### references/bets-subgraph.md

# Bets subgraph (history / status)

Use this subgraph to list a bettor’s bets and see whether each is **pending**, **resolved** (won/lost), or **canceled**, and whether it can be **redeemed**. This is a different endpoint from the data-feed (which serves games and conditions).

**URL (Polygon):** `https://thegraph.onchainfeed.org/subgraphs/name/azuro-protocol/azuro-api-polygon-v3`  
**Header:** `Content-Type: application/json`.  
**Body:** JSON with `query` (string) and `variables` (object).

## Query

```graphql
query BettorBets($where: V3_Bet_filter!, $first: Int, $orderBy: V3_Bet_orderBy, $orderDirection: OrderDirection) {
  v3Bets(where: $where, first: $first, orderBy: $orderBy, orderDirection: $orderDirection) {
    betId
    status
    result
    isRedeemable
    isRedeemed
    amount
    payout
    createdBlockTimestamp
    resolvedBlockTimestamp
  }
}
```

## Example variables

`bettor` must be the wallet address in **lowercase**.

**All bets (any status):**
```json
{
  "where": { "bettor": "0xcdb8eaf44f1e22707df63bfad380b72aa1274e67" },
  "first": 50,
  "orderBy": "createdBlockTimestamp",
  "orderDirection": "desc"
}
```

**Only redeemable bets** (ready to claim): add `"isRedeemable": true` to `where`. Use this to get **betIds** for `POST /agent/claim` without filtering client-side.
```json
{
  "where": { "bettor": "0xcdb8eaf44f1e22707df63bfad380b72aa1274e67", "isRedeemable": true },
  "first": 50,
  "orderBy": "createdBlockTimestamp",
  "orderDirection": "desc"
}
```

## Response shape

`data.v3Bets` = array of bets. Each bet:

| Field | Meaning |
|-------|--------|
| **betId** | On-chain bet id (number). Use in Pinwin `POST /agent/claim` as `betIds[]`. |
| **status** | `Accepted` (pending) \| `Resolved` (settled) \| `Canceled` |
| **result** | `Won` \| `Lost` — only when `status === "Resolved"`. |
| **isRedeemable** | `true` if the user can claim (resolved or canceled, not yet redeemed). |
| **isRedeemed** | `true` if already claimed. |
| **amount** | Stake (human-readable). |
| **payout** | Payout when resolved (human-readable); present when won or canceled. |
| **createdBlockTimestamp** | When the bet was placed (Unix seconds). |
| **resolvedBlockTimestamp** | When the bet was settled (Unix seconds); when resolved. |

## How to use

- **Check if a bet is resolved:** `status === "Resolved"`. Then **result** tells **Won** or **Lost**.
- **Check if the user can redeem:** `isRedeemable === true` and `isRedeemed === false`. Collect those bets’ **betId** values and call Pinwin `POST /agent/claim` with `betIds: [<betId>, ...]` and `chain: "polygon"`, then sign and send the returned tx. See [api.md](api.md) and the skill Flow (claim).

### references/dictionaries.md

# Dictionaries (market/selection names)

**Package:** `@azuro-org/dictionaries` (npm).

- **getMarketName({ outcomeId })** → market label (e.g. "Total Goals", "1st Half - Winner"). Pass `outcomeId` as returned by the subgraph (string or number).
- **getSelectionName({ outcomeId, withPoint? })** → selection label (e.g. "Over", "Under"). Use **withPoint: true** so the line is included when present (e.g. "Over (2.5)", "Under (2.5)") for markets like Total Goals. On failure, fall back to `outcomeId` or a placeholder.

### references/polygon.md

# Polygon addresses

Chain ID **137**. Polygon production.

**RPC (defaults):** If `POLYGON_RPC_URL` is not set, use one of these — try in order if the first fails:
- `https://poly.api.pocket.network`
- `https://polygon-bor-rpc.publicnode.com` ([PublicNode](https://polygon-bor-rpc.publicnode.com))

| Field | Value |
|-------|--------|
| **native gas token** | POL (for gas: approve, claim txs) |
| **data-feed URL** | `https://thegraph-1.onchainfeed.org/subgraphs/name/azuro-protocol/azuro-data-feed-polygon` |
| **bets subgraph URL** | `https://thegraph.onchainfeed.org/subgraphs/name/azuro-protocol/azuro-api-polygon-v3` |
| **relayer** | `0x8dA05c0021e6b35865FDC959c54dCeF3A4AbBa9d` (for USDT approval; verify bet payload does not override) |
| **betToken** | `0xc2132d05d31c914a87c6611c10748aeb04b58e8f` (USDT, **6 decimals**) |
| **core** (ClientCore) | `0xF9548Be470A4e130c90ceA8b179FCD66D2972AC7` (for bet payload clientData.core; same as claimContract) |
| **claimContract** (ClientCore, redeem won/canceled bets) | `0xF9548Be470A4e130c90ceA8b179FCD66D2972AC7` |
| **environment** | `PolygonUSDT` |

### references/subgraph.md

# Data-feed (subgraph) reference

**URL (Polygon):** `https://thegraph-1.onchainfeed.org/subgraphs/name/azuro-protocol/azuro-data-feed-polygon`  
**Header:** `Content-Type: application/json`.  
**Body:** JSON with `query` (string) and `variables` (object).  
**Game state:** `state` = `"Prematch"` | `"Live"` | `"Stopped"` | `"Finished"`. Only use conditions with `state: "Active"`.

## Canonical query

```graphql
query Games($first: Int!, $where: Game_filter!, $orderBy: Game_orderBy!, $orderDirection: OrderDirection!) {
  games(first: $first, where: $where, orderBy: $orderBy, orderDirection: $orderDirection) {
    gameId
    title
    state
    startsAt
    league { name }
    country { name }
    sport { name }
    participants { name }
    conditions {
      conditionId
      state
      outcomes { outcomeId currentOdds }
    }
  }
}
```

## Example variables

**Prematch (turnover desc):**  
`{ "first": 20, "where": { "state": "Prematch" }, "orderBy": "turnover", "orderDirection": "desc" }`

**Live (turnover desc):**  
`{ "first": 20, "where": { "state": "Live" }, "orderBy": "turnover", "orderDirection": "desc" }`

## Filtering and ordering

**Filtering (optional):** `sport_: { slug: "football" }`, `country_: { slug: "germany" }`, `league_: { slug: "bundesliga" }`, `startsAt_gt` (Unix seconds).

**Ordering:** `orderBy`: `turnover` | `startsAt`; `orderDirection`: `asc` | `desc`.

## Response shape

`data.games` = array of games. Each game: `gameId`, `title`, `state`, `startsAt`, `league.name`, `country.name`, `sport.name`, `participants[]` (each `name`), `conditions[]` with `conditionId`, `state`, `outcomes[]` with `outcomeId`, `currentOdds`.

### references/viem.md

# Viem (minimal)

**Install:** `npm install viem`.  
**Setup:** RPC = `process.env.POLYGON_RPC_URL` or first default from [references/polygon.md](references/polygon.md). Create `publicClient` and `walletClient` from private key + `http(rpcUrl)` + chain `polygon` (from `viem/chains`). Use `privateKeyToAccount` from `viem/accounts`.

- **Balance (POL):** `publicClient.getBalance({ address })` — native gas token on Polygon; use to ensure the wallet can pay for approve and claim txs.
- **Balance (USDT):** `publicClient.readContract({ address: betToken, abi: erc20Abi, functionName: 'balanceOf', args: [bettor] })`. Bet token and 6 decimals from [references/polygon.md](references/polygon.md). Require balance ≥ stake + relayerFeeAmount (from payload) before placing a bet.
- **Allowance:** `publicClient.readContract({ address: betToken, abi: erc20Abi, functionName: 'allowance', args: [bettor, relayer] })`. If result < bet amount + relayerFeeAmount + buffer → approve. Buffer = 0.2 USDT = 200000 (6 decimals).
- **Approve:** Encode `approve(relayer, betAmount + relayerFeeAmount + 200000)` — i.e. stake + relayer fee + 0.2 USDT buffer. The relayer cannot spend more than needed for this bet plus a small buffer. `walletClient.sendTransaction({ to: betToken, data: encodeFunctionData({ abi: erc20Abi, functionName: 'approve', args: [relayer, stake + relayerFeeAmount + 200000n] }) })`. Wait for receipt.
- **Bet sign:** `walletClient.signTypedData({ account, domain: payload.domain, types: payload.types, primaryType, message: payload.signableClientBetData })`. primaryType from payload per [api.md](api.md). No tx; then POST signature to `payload.apiUrl`.
- **Claim:** `walletClient.sendTransaction({ to: payload.to, data: payload.data, value: 0n, chainId: payload.chainId })`. Wait for receipt.

ERC-20 ABI (minimal): `allowance(address,address) view returns (uint256)`, `approve(address,uint256) returns (bool)`, `balanceOf(address) view returns (uint256)`. Use viem `parseAbi` or equivalent.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "skinnynoizze",
  "slug": "sports-betting",
  "displayName": "Sports Betting",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771680139464,
    "commit": "https://github.com/openclaw/skills/commit/79459c48ed4b9ec2639172c682978a2f94d4f7c2"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771481736212,
      "commit": "https://github.com/openclaw/skills/commit/ac9e55ab6a6103b4415150ea96a7d4bd926b34e2"
    }
  ]
}
```

