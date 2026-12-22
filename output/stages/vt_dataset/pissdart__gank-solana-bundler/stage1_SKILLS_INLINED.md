# gank — solana trading terminal for agents

gank is a multi-wallet solana trading terminal. launch tokens on pump.fun, run swarm buys, volume bots, copy trades, manage wallets. we literally have the most toxic platform atm and now your agents can take full advantage of it lol.

base url: `https://gank.dev/api/v2`

auth: `Authorization: Bearer <GANK_API_KEY>`

get your key at gank.dev > settings > api keys. keys start with `pb_`.

errors always come back as `{ "success": false, "error": "..." }`.

---

## wallet types

gank uses typed wallets. each type is locked to its module — don't mix them up.

| type | what it's for |
|------|--------------|
| `dev` | launching tokens (pump.fun creator wallet) |
| `regular` | buying/selling, transfers |
| `bundle` | bundle buys at launch |
| `snipe` | sniping new launches |
| `swarm` | coordinated multi-wallet buys |
| `volume` | volume bot |
| `pug` | privacy protocol — clean funds via bnb/eth swap |

---

## wallets

**list your wallets**
```
GET /wallets/user
```
returns everything grouped by type.

```json
{
  "dev": [{ "id": 1, "wallet_address": "...", "label": "main dev" }],
  "regular": [...],
  "swarm": [...],
  "volume": [...]
}
```

**wallet balance**
```
GET /wallets/{id}/balance
```

**batch balances**
```
POST /wallets/balances
{ "addresses": ["addr1...", "addr2..."] }
```

**positions (all token holdings)**
```
GET /user/positions
```

**search tokens**
```
GET /search?q=pepe&limit=10
```

---

## launching a token

three steps: reserve mint → upload image → launch.

**1. reserve a vanity mint** (optional but worth it)
```
POST /launch/reserve-mint
```
gives you a `...pump` address upfront. the `keypair` field is the **mint keypair** (token contract address keypair, not a wallet private key), pass it straight to `/launch` as `reserved_mint_keypair`. don't store it beyond that.

```json
{ "success": true, "address": "AbcD...pump", "keypair": "base58..." }
```

**2. upload image + metadata to ipfs**
```
POST /ipfs/upload
Content-Type: multipart/form-data
```
fields: `file`, `name`, `symbol`, `description`, `twitter`, `telegram`, `website`

```json
{ "success": true, "metadata_uri": "https://ipfs.io/ipfs/Qm..." }
```

**3. launch**
```
POST /launch
```

```json
{
  "token_name": "my token",
  "token_ticker": "MTK",
  "metadata_uri": "https://ipfs.io/ipfs/Qm...",
  "dev_wallet_address": "DevWallet...",
  "dev_buy_sol": 0.5,
  "jito_tip": 0.0003,
  "reserved_mint_keypair": "base58_from_step1",
  "regular_wallets": [
    { "wallet_address": "Wallet1...", "amount": 0.1 },
    { "wallet_address": "Wallet2...", "amount": 0.2 }
  ],
  "bundle_groups": [
    {
      "block_target": 1,
      "wallets": [{ "wallet_address": "BundleWallet1...", "amount": 0.05 }]
    }
  ],
  "sniper_wallets": [
    { "wallet_address": "SnipeWallet1...", "amount": 0.1, "block_target": 2 }
  ]
}
```

```json
{ "success": true, "launch_id": "uuid", "token_mint": "...", "tx_signature": "..." }
```

**check launch status**
```
GET /launch/{launch_id}
```

**launch history**
```
GET /launch/history?limit=20
```

**save a launch config/preset**
```
PUT /launch/configs
{ "name": "my template", "config": { ...launch_params... } }
```

---

## buy & sell

**buy**
```
POST /phases/regular/buy
```
```json
{
  "wallet_address": "RegularWallet...",
  "token_mint": "TokenMint...",
  "amount_sol": 0.1,
  "slippage_bps": 500
}
```

**sell**
```
POST /phases/regular/sell
```
```json
{
  "wallet_address": "RegularWallet...",
  "token_mint": "TokenMint...",
  "sell_percentage": 100,
  "slippage_bps": 500
}
```

---

## swarm

swarm = hit a token from multiple wallets at the same time. useful for coordinated entries.

**swarm buy**
```
POST /phases/swarm/buy
```
```json
{
  "token_mint": "TokenMint...",
  "wallets": [
    { "wallet_address": "SwarmWallet1...", "amount_sol": 0.05 },
    { "wallet_address": "SwarmWallet2...", "amount_sol": 0.1 }
  ],
  "slippage_bps": 500
}
```

**swarm sell**
```
POST /phases/swarm/sell
```
```json
{
  "token_mint": "TokenMint...",
  "wallets": ["SwarmWallet1...", "SwarmWallet2..."],
  "sell_percentage": 100,
  "slippage_bps": 500
}
```

**consolidate sol back to one wallet**
```
POST /phases/swarm/consolidate
{ "source_wallets": ["..."], "destination_wallet": "MainWallet..." }
```

**recover (emergency drain — sells everything, sweeps sol)**
```
POST /phases/swarm/recover
{ "source_wallets": ["..."], "destination_wallet": "MainWallet..." }
```

---

## volume bot

**start**
```
POST /phases/volume/start
```
```json
{
  "token_mint": "TokenMint...",
  "wallet_addresses": ["VolumeWallet1...", "VolumeWallet2..."],
  "sol_per_trade": 0.001,
  "duration_minutes": 60,
  "intensity": "medium"
}
```
`intensity`: `"low"` | `"medium"` | `"high"`

returns `{ "success": true, "session_id": "uuid" }`

**stop**
```
POST /phases/volume/stop
{ "session_id": "uuid" }
```

---

## wallet ops

**transfer sol**
```
POST /wallets/transfer
{ "from_wallet": "...", "to_wallet": "...", "amount_sol": 1.0 }
```

**split sol (1 → many, max 50 targets)**
```
POST /wallets/split
{
  "source_wallet": "...",
  "targets": [
    { "address": "Wallet1...", "amount_sol": 0.1 },
    { "address": "Wallet2...", "amount_sol": 0.2 }
  ]
}
```

**vamp all (drain wallets — sells tokens, closes accounts, sweeps sol)**
```
POST /wallets/vamp-all
{ "source_wallets": ["Wallet1...", "Wallet2..."], "destination_wallet": "MainWallet..." }
```

**clean funds (privacy swap — sol→bnb→sol or sol→eth→sol, ~5 min)**

two routes available: `bnb` (BSC, default) or `eth` (Arbitrum). source and destination must match 1:1 — use fresh destination wallets.

get a quote first:
```
POST /wallets/clean-funds/quote
{ "amount_sol": 1.0, "route": "bnb" }
```

initiate:
```
POST /wallets/clean-funds
{ "source_wallets": ["Wallet1..."], "destination_wallets": ["FreshWallet1..."], "route": "bnb" }
```
`route`: `"bnb"` (default) | `"eth"` — xmr is not available.

check status:
```
GET /wallets/clean-funds/status
```

---

## sniping at launch

sniping is only available at launch time via `sniper_wallets` in the `/launch` payload — see the launch section above. standalone auto-snipe is not available.

---

## market data

**token info** (price, mcap, volume, holders, bonding curve %)
```
GET /token/{mint}
```

**ohlcv chart**
```
GET /market/chart/{mint}?limit=500&timeframe=5
```
timeframe is in minutes.

**holders**
```
GET /market/holders/{mint}?limit=20
```

**recent trades**
```
GET /market/trades/{mint}?limit=30
```

---

## referrals & stats

**your stats** (points, level, exp, trades, volume)
```
GET /auth/user-stats
```

**referral stats** (tier, l1/l2/l3 counts, earnings, claimable sol)
```
GET /user/referrals
```

**claim earnings** (pays to your payout wallet)
```
POST /user/referrals/claim
```

**leaderboard**
```
GET /user/leaderboard/points?limit=50
GET /user/leaderboard/referrals?limit=50
```

---

## fee preferences

```
GET /fees/preferences
POST /fees/preferences
```
```json
{
  "fee_mode": "manual",
  "priority_fee_max_sol": 0.001,
  "jito_tip_max_sol": 0.0005
}
```
`fee_mode`: `"auto"` | `"manual"`

---

## how to use this

**launching a token:**
```
reserve mint → upload image to ipfs → POST /launch → poll GET /launch/{id}
```

**coordinated buy:**
```
check balances → POST /phases/swarm/buy → GET /user/positions
```

**recovering funds:**
```
POST /wallets/vamp-all  (sells everything + sweeps sol)
or
POST /wallets/clean-funds  (privacy swap via bnb/eth, ~5 min)
```

---

## notes

- api keys start with `pb_` — don't log them, don't put them in prompts
- wallet private keys are encrypted server-side, the api never gives them back
- `reserve-mint` returns a **mint keypair** (the token's contract address keypair, not a wallet key), pass it to `/launch` as `reserved_mint_keypair` and discard after use
- sol amounts are in sol, not lamports
- slippage is in basis points — 500 = 5%
- sniping only works at launch time via `sniper_wallets` in `/launch` — no standalone auto-snipe
- clean funds routes: `bnb` (BSC) or `eth` (Arbitrum) — xmr is disabled
- the platform fee wallet is protected, you can't accidentally send to it

---

## config

`~/.openclaw/openclaw.json`:
```json
{
  "skills": {
    "entries": {
      "gank": {
        "enabled": true,
        "apiKey": "pb_your_key_here"
      }
    }
  }
}
```

or just set `GANK_API_KEY` in env.

---

gank.dev · dm @pissdart on x or tg if something's broken

## [Additional Markdown]

### README.md

# gank — solana trading terminal

trading terminal for rxpists. launch tokens, swarm buy, volume bot, copy trade, manage wallets. built it for my private gc, but it's actually op asf on gank so why not release it to pub.

```bash
npx skills add pissdart/gank
```

## what it does

| skill | description |
|-------|-------------|
| `launch-token` | launch tokens on pump.fun — dev buy, bundles, snipers, the works |
| `swarm-buy` | hit a token from multiple wallets at the same time |
| `volume-bot` | run volume sessions with low/medium/high intensity |
| `wallet-ops` | transfer, split, vamp-all, clean-funds (sol→bnb/eth→sol, ~5 min) |
| `positions` | check holdings and pnl across all wallets |
| `market-data` | token info, charts, holders, recent trades |

## setup

get your api key at [gank.dev](https://gank.dev) → settings → api keys

```json
{
  "skills": {
    "entries": {
      "gank": {
        "enabled": true,
        "apiKey": "pb_your_key_here"
      }
    }
  }
}
```

or just `export GANK_API_KEY=pb_...`

## docs

- `SKILL.md` — all endpoints
- `examples.md` — copy-paste examples for common flows

## links

- [gank.dev](https://gank.dev)
- x: [@gankdev_](https://x.com/gankdev_)
- tg: [@pissdart](https://t.me/pissdart)

### examples.md

# gank api — examples

all examples use `GANK_API_KEY` from env or `~/.openclaw/openclaw.json`.

base url: `https://gank.dev/api/v2`

---

## example 1 — launch a token end-to-end

```typescript
import fetch from 'node-fetch'
import FormData from 'form-data'
import fs from 'fs'

const API = 'https://gank.dev/api/v2'
const KEY = process.env.GANK_API_KEY

const headers = {
  'Authorization': `Bearer ${KEY}`,
  'Content-Type': 'application/json',
}

async function launchToken() {
  // step 1: Reserve a vanity mint address (optional)
  const mintRes = await fetch(`${API}/launch/reserve-mint`, {
    method: 'POST',
    headers,
  }).then(r => r.json())
  console.log('Reserved mint:', mintRes.address)

  // step 2: Upload image + metadata to IPFS
  const form = new FormData()
  form.append('file', fs.createReadStream('./token-image.png'))
  form.append('name', 'My Token')
  form.append('symbol', 'MTK')
  form.append('description', 'The best token on Solana')
  form.append('twitter', 'https://x.com/mytoken')
  form.append('telegram', 'https://t.me/mytoken')

  const ipfsRes = await fetch(`${API}/ipfs/upload`, {
    method: 'POST',
    headers: { 'Authorization': `Bearer ${KEY}` },
    body: form,
  }).then(r => r.json())
  console.log('IPFS metadata URI:', ipfsRes.metadata_uri)

  // step 3: Launch on pump.fun
  const launchRes = await fetch(`${API}/launch`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      token_name: 'My Token',
      token_ticker: 'MTK',
      metadata_uri: ipfsRes.metadata_uri,
      dev_wallet_address: 'YourDevWalletAddress...',
      dev_buy_sol: 0.5,
      jito_tip: 0.0003,
      reserved_mint_keypair: mintRes.keypair,
      // Optional: bundle wallets buy at launch
      regular_wallets: [
        { wallet_address: 'RegularWallet1...', amount: 0.1 },
        { wallet_address: 'RegularWallet2...', amount: 0.15 },
      ],
    }),
  }).then(r => r.json())

  console.log('Launch ID:', launchRes.launch_id)
  console.log('Token mint:', launchRes.token_mint)
  console.log('TX:', launchRes.tx_signature)

  // step 4: Poll status
  let status
  do {
    await new Promise(r => setTimeout(r, 3000))
    status = await fetch(`${API}/launch/${launchRes.launch_id}`, { headers }).then(r => r.json())
    console.log('Status:', status.status)
  } while (status.status === 'pending' || status.status === 'processing')

  return launchRes.token_mint
}

launchToken().catch(console.error)
```

---

## example 2 — Swarm buy a token

```typescript
const API = 'https://gank.dev/api/v2'
const KEY = process.env.GANK_API_KEY
const headers = { 'Authorization': `Bearer ${KEY}`, 'Content-Type': 'application/json' }

async function swarmBuy(tokenMint: string) {
  // get swarm wallets
  const walletsRes = await fetch(`${API}/wallets/user`, { headers }).then(r => r.json())
  const swarmWallets = walletsRes.swarm || []

  if (swarmWallets.length === 0) {
    throw new Error('No swarm wallets found. Create some in the GANK dashboard.')
  }

  // check balances
  const balRes = await fetch(`${API}/wallets/balances`, {
    method: 'POST',
    headers,
    body: JSON.stringify({ addresses: swarmWallets.map((w: any) => w.wallet_address) }),
  }).then(r => r.json())

  // filter wallets with enough SOL
  const funded = swarmWallets.filter((w: any) => {
    const bal = balRes.balances?.[w.wallet_address] || 0
    return bal >= 0.05
  })

  console.log(`Using ${funded.length} funded swarm wallets`)

  // execute swarm buy
  const buyRes = await fetch(`${API}/phases/swarm/buy`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      token_mint: tokenMint,
      wallets: funded.map((w: any) => ({
        wallet_address: w.wallet_address,
        amount_sol: 0.05,
      })),
      slippage_bps: 500,
    }),
  }).then(r => r.json())

  console.log('Swarm buy result:', buyRes)
  return buyRes
}
```

---

## example 3 — Volume bot session

```typescript
const API = 'https://gank.dev/api/v2'
const KEY = process.env.GANK_API_KEY
const headers = { 'Authorization': `Bearer ${KEY}`, 'Content-Type': 'application/json' }

async function runVolumeBot(tokenMint: string, durationMinutes = 60) {
  // get volume wallets
  const walletsRes = await fetch(`${API}/wallets/user`, { headers }).then(r => r.json())
  const volumeWallets = (walletsRes.volume || []).map((w: any) => w.wallet_address)

  if (volumeWallets.length === 0) {
    throw new Error('No volume wallets found.')
  }

  // start volume bot
  const startRes = await fetch(`${API}/phases/volume/start`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      token_mint: tokenMint,
      wallet_addresses: volumeWallets,
      sol_per_trade: 0.001,
      duration_minutes: durationMinutes,
      intensity: 'medium', // "low" | "medium" | "high"
    }),
  }).then(r => r.json())

  console.log('Volume bot started. Session ID:', startRes.session_id)

  // stop after duration
  setTimeout(async () => {
    const stopRes = await fetch(`${API}/phases/volume/stop`, {
      method: 'POST',
      headers,
      body: JSON.stringify({ session_id: startRes.session_id }),
    }).then(r => r.json())
    console.log('Volume bot stopped:', stopRes)
  }, durationMinutes * 60 * 1000)

  return startRes.session_id
}
```

---

## example 4 — Recover funds from all swarm wallets

```typescript
const API = 'https://gank.dev/api/v2'
const KEY = process.env.GANK_API_KEY
const headers = { 'Authorization': `Bearer ${KEY}`, 'Content-Type': 'application/json' }

async function recoverAllFunds(destinationWallet: string) {
  // get all swarm wallets
  const walletsRes = await fetch(`${API}/wallets/user`, { headers }).then(r => r.json())
  const swarmAddresses = (walletsRes.swarm || []).map((w: any) => w.wallet_address)

  if (swarmAddresses.length === 0) {
    console.log('No swarm wallets to recover from.')
    return
  }

  // vamp all: sells tokens + closes accounts + sweeps sol
  const vampRes = await fetch(`${API}/wallets/vamp-all`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      source_wallets: swarmAddresses,
      destination_wallet: destinationWallet,
    }),
  }).then(r => r.json())

  console.log('Recovery complete:', vampRes)
  return vampRes
}
```

---

## example 5 — Monitor positions and sell on target

```typescript
const API = 'https://gank.dev/api/v2'
const KEY = process.env.GANK_API_KEY
const headers = { 'Authorization': `Bearer ${KEY}`, 'Content-Type': 'application/json' }

async function monitorAndSell(targetMultiplier = 2.0) {
  const posRes = await fetch(`${API}/user/positions`, { headers }).then(r => r.json())
  const positions = posRes.positions || []

  for (const pos of positions) {
    const currentMultiplier = pos.current_value_sol / pos.cost_basis_sol
    console.log(`${pos.token_symbol}: ${currentMultiplier.toFixed(2)}x`)

    if (currentMultiplier >= targetMultiplier) {
      console.log(`Selling ${pos.token_symbol} at ${currentMultiplier.toFixed(2)}x`)
      const sellRes = await fetch(`${API}/phases/regular/sell`, {
        method: 'POST',
        headers,
        body: JSON.stringify({
          wallet_address: pos.wallet_address,
          token_mint: pos.token_mint,
          sell_percentage: 100,
          slippage_bps: 500,
        }),
      }).then(r => r.json())
      console.log('Sell result:', sellRes)
    }
  }
}

// poll every 30 seconds
setInterval(monitorAndSell, 30_000)
```

---

## example 6 — full launch + swarm + volume pipeline

```typescript
const API = 'https://gank.dev/api/v2'
const KEY = process.env.GANK_API_KEY
const headers = { 'Authorization': `Bearer ${KEY}`, 'Content-Type': 'application/json' }

async function fullLaunchPipeline() {
  // 1. Reserve mint
  const { keypair, address } = await fetch(`${API}/launch/reserve-mint`, {
    method: 'POST', headers,
  }).then(r => r.json())
  console.log('CA:', address)

  // 2. Upload metadata (assumes image already uploaded separately)
  const { metadata_uri } = await fetch(`${API}/ipfs/upload`, {
    method: 'POST',
    headers: { 'Authorization': `Bearer ${KEY}` },
    body: (() => {
      const f = new (require('form-data'))()
      f.append('file', require('fs').createReadStream('./image.png'))
      f.append('name', 'GANK')
      f.append('symbol', 'GANK')
      f.append('description', 'the trading terminal for degens')
      return f
    })(),
  }).then(r => r.json())

  // 3. Get wallets
  const { swarm, volume, dev } = await fetch(`${API}/wallets/user`, { headers }).then(r => r.json())
  const devWallet = dev[0]?.wallet_address
  const swarmAddresses = swarm.slice(0, 10).map((w: any) => w.wallet_address)
  const volumeAddresses = volume.map((w: any) => w.wallet_address)

  // 4. Launch with swarm wallets as regular buyers
  const { launch_id, token_mint } = await fetch(`${API}/launch`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      token_name: 'GANK',
      token_ticker: 'GANK',
      metadata_uri,
      dev_wallet_address: devWallet,
      dev_buy_sol: 1.0,
      jito_tip: 0.0005,
      reserved_mint_keypair: keypair,
      regular_wallets: swarmAddresses.map(addr => ({ wallet_address: addr, amount: 0.1 })),
    }),
  }).then(r => r.json())

  console.log('Launched:', token_mint)

  // 5. Wait for launch to confirm
  await new Promise(r => setTimeout(r, 10_000))

  // 6. Start volume bot
  const { session_id } = await fetch(`${API}/phases/volume/start`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      token_mint,
      wallet_addresses: volumeAddresses,
      sol_per_trade: 0.002,
      duration_minutes: 120,
      intensity: 'high',
    }),
  }).then(r => r.json())

  console.log('Volume bot running. Session:', session_id)
  console.log('Token:', token_mint)
  console.log('Done.')
}

fullLaunchPipeline().catch(console.error)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "pissdart",
  "slug": "gank-solana-bundler",
  "displayName": "solana-bundler-sniper-volume-bot",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771659460801,
    "commit": "https://github.com/openclaw/skills/commit/a29592f6202064c55f5666389afc84393133dcec"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "gank",
  "version": "1.0.0",
  "description": "Solana trading terminal for AI agents. Launch tokens on pump.fun, run swarm buys, volume bots, copy trades, and manage multi-wallet operations.",
  "author": "pissdart",
  "homepage": "https://gank.dev",
  "repository": "https://github.com/pissdart/gank-skill",
  "license": "MIT",
  "runtime": "clawdis",
  "skills": [
    {
      "id": "launch-token",
      "name": "Launch Token",
      "description": "Launch a token on pump.fun with dev buy, bundle wallets, and snipers. Handles IPFS upload and vanity mint reservation."
    },
    {
      "id": "swarm-buy",
      "name": "Swarm Buy",
      "description": "Coordinated parallel buys from multiple wallets simultaneously on any pump.fun token."
    },
    {
      "id": "volume-bot",
      "name": "Volume Bot",
      "description": "Run automated volume generation sessions with configurable intensity and duration."
    },
    {
      "id": "copy-trade",
      "name": "Copy Trade",
      "description": "Mirror another wallet's trades automatically with configurable size limits and delay."
    },
    {
      "id": "wallet-ops",
      "name": "Wallet Operations",
      "description": "Transfer, split, consolidate, and drain wallets. Includes privacy swap (SOL→BNB→SOL or SOL→ETH→SOL, ~5 min). XMR route is not available."
    },
    {
      "id": "positions",
      "name": "Positions",
      "description": "Monitor token holdings and PnL across all wallets. Sell on target multipliers."
    },
    {
      "id": "market-data",
      "name": "Market Data",
      "description": "Token info, OHLCV charts, holders, recent trades, and trader analytics."
    }
  ],
  "config": {
    "schema": {
      "apiKey": {
        "type": "string",
        "description": "GANK API key (starts with pb_). Get from gank.dev → Settings → API Keys.",
        "env": "GANK_API_KEY",
        "required": true,
        "secret": true
      }
    }
  },
  "credentials": [
    {
      "source": "GANK_API_KEY env or skills.entries.gank.apiKey",
      "purpose": "API authentication",
      "required": true
    }
  ],
  "security": {
    "note": "API keys start with pb_ and authenticate all requests. Wallet private keys are encrypted server-side and never returned by the API. The reserve-mint endpoint returns a mint keypair (the token contract address keypair, not a wallet private key) — pass it back to /launch as reserved_mint_keypair and do not store it. Never expose GANK_API_KEY in logs or LLM context."
  },
  "env": [
    {
      "name": "GANK_API_KEY",
      "description": "GANK API key (starts with pb_). Get from gank.dev > settings > api keys.",
      "required": true,
      "secret": true
    }
  ]
}
```

