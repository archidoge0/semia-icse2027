---
name: etherscan-api
description: Use when you need to query Etherscan API V2 for onchain activity, contract metadata, ABI/source retrieval, proxy implementation discovery, and transaction/log analysis across EVM chains.
---

# Etherscan API V2

## Overview
Use this skill to fetch onchain data from Etherscan-compatible explorers using the unified V2 API.

Core model:
- One base URL: `https://api.etherscan.io/v2/api`
- One API key
- Switch chains via `chainid`

Explorer URLs relevant to this workspace:
- Ethereum mainnet: `https://etherscan.io/`
- Ethereum hoodi: `https://hoodi.etherscan.io/`
- Taiko mainnet: `https://taikoscan.io/`
- Taiko hoodi: `https://hoodi.taikoscan.io/`

Read first:
- `references/network-map.md`
- `references/endpoint-cheatsheet.md`
- `references/rate-limits.md`
- `references/explorer-url-patterns.md`

## Required Inputs
Collect these before querying:
- `ETHERSCAN_API_KEY`
- Target `chainid`
- Address / tx hash / block range
- Endpoint intent (activity, logs, source, ABI, status)

## Deterministic Workflow
1. Pick `chainid` from `references/network-map.md`.
2. Choose endpoint by intent from `references/endpoint-cheatsheet.md`.
3. Build request on `https://api.etherscan.io/v2/api` with required params.
4. Parse `status`, `message`, `result`.
5. If contract endpoint returns proxy metadata (`Proxy == "1"`), follow `Implementation`.
6. For large history, paginate (`page`, `offset`) and/or narrow block ranges.

## Method Selection
| Goal | Module / Action |
| --- | --- |
| Address normal tx history | `account` / `txlist` |
| Address internal tx history | `account` / `txlistinternal` |
| ERC20 transfer history | `account` / `tokentx` |
| Event logs | `logs` / `getLogs` |
| Contract ABI | `contract` / `getabi` |
| Contract source + proxy fields | `contract` / `getsourcecode` |
| Contract deployer + creation tx | `contract` / `getcontractcreation` |
| Tx execution status | `transaction` / `getstatus` |
| Tx receipt status | `transaction` / `gettxreceiptstatus` |

## Quick Commands
Set key once:
```bash
export ETHERSCAN_API_KEY="<your_key>"
```

Get ABI (Taiko mainnet example):
```bash
curl -s "https://api.etherscan.io/v2/api?chainid=167000&module=contract&action=getabi&address=<contract>&apikey=$ETHERSCAN_API_KEY"
```

Get source + proxy metadata (Taiko hoodi example):
```bash
curl -s "https://api.etherscan.io/v2/api?chainid=167013&module=contract&action=getsourcecode&address=<contract>&apikey=$ETHERSCAN_API_KEY"
```

Get address activity in block window:
```bash
curl -s "https://api.etherscan.io/v2/api?chainid=1&module=account&action=txlist&address=<address>&startblock=<from>&endblock=<to>&page=1&offset=100&sort=desc&apikey=$ETHERSCAN_API_KEY"
```

Get logs for a contract in block window:
```bash
curl -s "https://api.etherscan.io/v2/api?chainid=560048&module=logs&action=getLogs&address=<contract>&fromBlock=<from>&toBlock=<to>&page=1&offset=1000&apikey=$ETHERSCAN_API_KEY"
```

## Proxy-Aware Contract Handling
When `getsourcecode` returns:
- `Proxy: "1"`
- non-empty `Implementation`

then:
1. Keep runtime call target as proxy address.
2. Fetch ABI/source from implementation address.
3. Decode selectors against implementation ABI.
4. Re-check implementation before privileged write analysis.

## Safety Rails
Never skip these checks:
- Always set correct `chainid`; wrong chain silently yields wrong context.
- Respect plan limits and add client-side throttling/retries.
- Treat `status: "0"` as non-success even with HTTP 200.
- For analytics windows, lock `startblock`/`endblock` explicitly.
- For logs, remember `offset` max is 1000 per query and paginate.
- Keep retries idempotent and resume scans from stored cursors/block checkpoints.

## Expected Output
Return:
- exact URL/query used (without exposing secret key)
- chain (`chainid` + explorer)
- endpoint (`module`/`action`)
- parsed status/result summary
- proxy follow-up decisions (`Proxy`, `Implementation`) when contract-related

## [Additional Markdown]

### references/endpoint-cheatsheet.md

# Endpoint Cheatsheet

Base:
- `GET https://api.etherscan.io/v2/api`

Common parameters:
- `apikey=<key>`
- `chainid=<network_chain_id>`
- `module=<module_name>`
- `action=<action_name>`

## Onchain Activities

Normal tx by address:
- `module=account&action=txlist`
- key params: `address,startblock,endblock,page,offset,sort`

Internal tx by address:
- `module=account&action=txlistinternal`
- key params: `address,startblock,endblock,page,offset,sort`

ERC20 transfers:
- `module=account&action=tokentx`
- key params: `address,contractaddress,startblock,endblock,page,offset,sort`

Event logs:
- `module=logs&action=getLogs`
- key params: `address,fromBlock,toBlock,page,offset`
- note: `offset` max is `1000` per query

## Contracts / Source / ABI

Get ABI:
- `module=contract&action=getabi`
- key params: `address`

Get source code metadata:
- `module=contract&action=getsourcecode`
- key params: `address`
- important response fields: `ABI,ContractName,ContractFileName,Proxy,Implementation`

Get deployer + creation tx:
- `module=contract&action=getcontractcreation`
- key params: `contractaddresses` (up to 5, comma-separated)

## Transaction Health

Execution status:
- `module=transaction&action=getstatus`
- key params: `txhash`

Receipt status:
- `module=transaction&action=gettxreceiptstatus`
- key params: `txhash`

## Parsing Rules

Response envelope:
- `status`: success flag (`"1"` usually success)
- `message`: summary string
- `result`: payload (object/array/string depending on endpoint)

If contract is proxy:
1. query source for proxy address
2. read `Implementation`
3. query ABI/source from implementation
4. decode runtime interactions using implementation ABI

### references/explorer-url-patterns.md

# Explorer URL Patterns

Use these when you want human-readable pages alongside API results.

## Explorer Roots
- Ethereum mainnet: `https://etherscan.io/`
- Ethereum hoodi: `https://hoodi.etherscan.io/`
- Taiko mainnet: `https://taikoscan.io/`
- Taiko hoodi: `https://hoodi.taikoscan.io/`

## Common Paths
Address page:
- `<explorer>/address/<0xaddress>`

Transaction page:
- `<explorer>/tx/<0xtxhash>`

Token page:
- `<explorer>/token/<0xtoken>`

Block page:
- `<explorer>/block/<blockNumber>`

Verified contract code tab (from address page):
- open `<explorer>/address/<0xaddress>#code`

Operational pattern:
1. Query API first for machine-readable data.
2. Open explorer URL for quick manual validation/debugging.
3. If proxy, inspect runtime address page and implementation metadata together.

### references/network-map.md

# Network Map (Etherscan V2)

Unified API base URL:
- `https://api.etherscan.io/v2/api`

Use `chainid` to select network:

| Network | chainid | Explorer URL |
| --- | ---: | --- |
| Ethereum mainnet | `1` | `https://etherscan.io/` |
| Ethereum hoodi | `560048` | `https://hoodi.etherscan.io/` |
| Taiko mainnet | `167000` | `https://taikoscan.io/` |
| Taiko hoodi | `167013` | `https://hoodi.taikoscan.io/` |

Notes:
- Etherscan V2 supports multichain access through one API key.
- Contract ABI/source endpoints are available on supported chains.
- Refresh chain support reference: `https://docs.etherscan.io/introduction`
- Full supported list reference: `https://docs.etherscan.io/supported-chains`

### references/rate-limits.md

# Rate Limits (Etherscan V2)

Source:
- `https://docs.etherscan.io/resources/rate-limits`

Current headline limits from official docs:

| Tier | Calls / second | Daily cap |
| --- | ---: | ---: |
| Free | `5` | `100,000` |
| Standard | `10` | `200,000` |
| Advanced | `20` | `500,000` |
| Professional | `30` | `1,000,000` |
| Pro Plus | `30` | `1,500,000` |

Historical endpoints:
- Historical endpoints are capped at `2` calls/second regardless of paid tier.

Operational guidance:
- Implement global token-bucket throttling per API key.
- Add jittered exponential backoff for transient failures.
- Keep scans resumable by persisting the latest processed block/page.
- For long windows, split by block ranges and run sequentially.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "davidtaikocha",
  "slug": "etherscan-api",
  "displayName": "Etherscan",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771815016650,
    "commit": "https://github.com/openclaw/skills/commit/b312df45e5136018fe14f87c918fc7fd4f86d4bb"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Etherscan API V2"
  short_description: "Use Etherscan V2 for onchain activity, logs, ABI/source, and proxy-aware contract metadata"
  default_prompt: "Use $etherscan-api to query Etherscan API V2 across Ethereum/Taiko networks, including activity endpoints, logs, ABI/source retrieval, and proxy-to-implementation handling."
```

