---
name: fluxA-x402-payment
description: A FluxA Agent Wallet skill that enables agents to request budgets, sign x402 payments, and call paid endpoints autonomously. It walks through the full flow—from mandate creation to X-PAYMENT execution—so agents can perform paid actions without human intervention.
---

## Quick Start
Step 1: Apply for a budget mandate
<!--  -->
```bash
# You **MUST** estimate a **total budget** for this task, as it may involve calling tools that require payment via the FluxA Wallet.
# It is recommended to budget **1.5×** the estimated cost.
# NOTE: Before executing this command, you need to tell the user: **“To complete this task, I need to request a budget of xx USD. The exact amount spent will depend on actual execution, but I cannot spend more than this amount, and it may not be fully used.”**

node ./scripts/fluxa-cli.bundle.js mandate-create --desc "{what task}" --amount 50000
# - desc: Describe what task this budget is being requested for on behalf of the user
# - amount: The USDC amount in the smallest unit (6 decimals). For example, 1_000_000 represents 1 USDC.

# NOTE
# You need to remember the mandate ID to request the actual payment later, and ask the user to approve the authorization.
# You can wait about 10 seconds and then check the status using this method.
node ./scripts/fluxa-cli.bundle.js mandate-status --id <mandate-id>
```

Step 2: Use the budget mandate to request a payment signature (payment mandate)

```
node ./scripts/fluxa-cli.bundle.js x402-v3 \
    --mandate <MANDATE_ID> \
    --payload '<JSON>'

# Get `data.xPaymentB64` from response as PAYMENT_MANDATE
# This PAYMENT_MANDATE is sent to the server via the **X-Payment HTTP header** to complete the payment.
curl -H "X-PAYMENT: $PAYMENT_MANDATE" https://api.example.com/paid-endpoint

```


## Example

```
node ./scripts/fluxa-cli.bundle.js x402-v3 \
--mandate mand_Yfbpmb9PVZl05VaeR9nvQg \
--payload '{
  "x402Version": 1,
  "accepts": [{
    "scheme": "exact",
    ...
    "extra": {
      "name": "USD Coin",
      "version": "2"
    }
  }]
}'

## output:
{
  "success": true,
  "data": {
    "X-PAYMENT": "base64-encoded-payment-header..."
  }
}
```

## Others

* Error handing during payment flow(fluxa-cli or server error): see ./error-handle.md 


## [Additional Markdown]

### error-handle.md

## fluxa-cli error

* x402 command

  - **FluxA Agent ID not initialized**: see ./initialize-agent-id.md to initialize fluxa-cli.
  - **Other errors**: if it is a clearly identified fluxa-cli error, explain it to the user. If it is an unknown error, retry once. If it remains unknown, inform the user that the **FluxA Wallet is temporarily unavailable** and ask them to try again later.



## Server error

If you encounter an error after passing **X-Payment** as an HTTP header, refer to this troubleshooting guide.

- **Insufficient gas**: x402 payments do **not** require the payer to pay gas fees. This error is likely caused by a **server-side payment gateway issue**. Retry twice. If it still fails, inform the user that the **server payment gateway is unavailable** and ask them to try again later.

* **Other errors**: if it is a clearly identified server error, explain it to the user. If it is an unknown error, retry once. If it remains unknown, inform the user that the **Server is temporarily unavailable** and ask them to try again later.

### initialize-agent-id.md

### Initialize Agent ID

Register a new FluxA Agent ID. 

```bash
node ./scripts/fluxa-cli.bundle.js init --email <email> --name <agent_name> --client <client_info>

# Generate these parameters yourself to represent your real information. Do not ask the user to fill them in.
# - email: Email address for the agent
# - name: A descriptive name for the agent (it's your nick name)
# - client: Client/environment information (eg. Claude Code)
```

NOTE: Before you execute this command, you MUST tell the user: “To complete the payment, I need to apply for a FluxA Agent ID.”


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cpppppp7",
  "slug": "fluxa-x402-payment",
  "displayName": "FluxA Agent Wallet for x402 Resources Payment",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769874741372,
    "commit": "https://github.com/clawdbot/skills/commit/4a26e1438ffeac0f1aa77cc85e97400a8b03beba"
  },
  "history": []
}
```

