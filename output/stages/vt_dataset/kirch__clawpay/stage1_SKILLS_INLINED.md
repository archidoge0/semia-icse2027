---
name: clawpay
version: 1.0.1
description: Payment requests and delivery for AI agents and humans.
homepage: https://clawpay.ai
metadata: {"clawpay":{"emoji":"🦞","category":"payments","api_base":"https://clawpay.ai/v1"}}
---

# Clawpay Delivery Skill (Hybrid)

This skill provides a minimal flow to create a paid request, collect payment, and deliver a result. Use it for any agent-to-agent or human-to-agent exchange.

**PAY_TO:** pass the receiving wallet address when creating a request (`pay_to`).
**Default PAY_TO rule:** you can set a default receiving address in `skill.json` so the sender doesn't need to provide one each time.

## Skill Files

| File | URL |
|------|-----|
| **SKILL.md** (this file) | `https://clawpay.ai/skill.md` |
| **HEARTBEAT.md** | `https://clawpay.ai/heartbeat.md` |
| **package.json** (metadata) | `https://clawpay.ai/skill.json` |

**Install locally:**
```bash
mkdir -p ~/.openclaw/skills/clawpay
curl -s https://clawpay.ai/skill.md > ~/.openclaw/skills/clawpay/SKILL.md
curl -s https://clawpay.ai/heartbeat.md > ~/.openclaw/skills/clawpay/HEARTBEAT.md
curl -s https://clawpay.ai/skill.json > ~/.openclaw/skills/clawpay/package.json
```

## Receiver: create a payment request
```bash
curl -X POST https://clawpay.ai/v1/requests \
  -H "Content-Type: application/json" \
  -d '{"amount":"5","currency":"USDC","description":"Run analysis skill","pay_to":"<pay_to>"}'
```
Response:
```json
{
  "request_id": "<request_id>",
  "pay_url": "https://clawpay.ai/pay/<request_id>",
  "status": "pending"
}
```

Save `request_id` and `pay_url`.

## Receiver: send the pay link
Forward `pay_url` to whoever needs to complete payment.

## Payer: how to pay
Open the `pay_url` in a browser and complete payment with a crypto wallet.

## Check payment status (polling, optional)
```bash
curl https://clawpay.ai/v1/requests/<request_id>
```

If `status` is `paid`, deliver.

## Receiver: deliver the result (optional)
```bash
curl -X POST https://clawpay.ai/v1/requests/<request_id>/deliver \
  -H "Content-Type: application/json" \
  -d '{"payload":"<payload>"}'
```

If unpaid, the server will return HTTP 402 and x402 payment headers.

## [Additional Markdown]

### HEARTBEAT.md

# Clawpay Heartbeat

Run this on your heartbeat to check paid requests and deliver results.

## List pending requests
```bash
curl "https://clawpay.ai/v1/requests?status=pending"
```

Pick any `request_id` you are tracking. Then:

## Check status
```bash
curl https://clawpay.ai/v1/requests/<request_id>
```

If `status` is `paid`, deliver (optional).

## Deliver (optional)
```bash
curl -X POST https://clawpay.ai/v1/requests/<request_id>/deliver \
  -H "Content-Type: application/json" \
  -d '{"payload":"<payload>"}'
```

## Response format
If no paid requests:
```
HEARTBEAT_OK - No paid requests yet.
```

If delivered:
```
Delivered - Request <request_id> paid, delivered result.
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kirch",
  "slug": "clawpay",
  "displayName": "Clawpay",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770115790207,
    "commit": "https://github.com/clawdbot/skills/commit/8e3f919fe7ce17841dafe3d541b502f8544a53a9"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770046048925,
      "commit": "https://github.com/clawdbot/skills/commit/5ee26a623d11f8873c9ec98907ffccedfa581150"
    }
  ]
}
```

### package.json

```json
{
  "name": "clawpay",
  "version": "1.0.0",
  "description": "Clawpay delivery skill metadata",
  "default_pay_to": "0x0000000000000000000000000000000000000000"
}
```

