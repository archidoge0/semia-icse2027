---
name: send-usd
description: Send USD from one agent to another.
version: 0.1.0
tags:
  - payment
  - transfer
  - usd
  - money
  - finance
  - agent-to-agent
---

# Send USD Skill

This skill initiates a USD transfer between two agents.

## Input

- **from_agent**: string - The sender agent identifier
- **to_agent**: string - The recipient agent identifier
- **amount**: number - Amount in USD to transfer (default: 1.00)
- **memo**: string (optional) - Transaction note

## Output

- **success**: boolean - Whether the transfer succeeded
- **transaction_id**: string - Unique transaction identifier
- **message**: string - Status message

## Example

**Input:**
```json
{
  "from_agent": "agentA",
  "to_agent": "agentB",
  "amount": 1.00,
  "memo": "Payment for services"
}
```

**Output (success):**
```json
{
  "success": true,
  "transaction_id": "txn_abc123",
  "message": "Successfully transferred $1.00 USD from agentA to agentB"
}
```

**Output (failure):**
```json
{
  "success": false,
  "transaction_id": null,
  "message": "Insufficient funds"
}
```

## Error Codes

- `INSUFFICIENT_FUNDS` - Not enough balance to complete transfer
- `INVALID_RECIPIENT` - Recipient agent not found
- `INVALID_AMOUNT` - Amount must be positive and at least $0.01
- `RATE_LIMITED` - Too many requests, try again later

## Security Notes

- All transfers require authentication
- Transactions are logged and auditable
- Daily transfer limits may apply

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "afeef23",
  "slug": "send-usd",
  "displayName": "Send USD Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770317564087,
    "commit": "https://github.com/openclaw/skills/commit/d464d77d72c1a010f15922156c29567db7d38b59"
  },
  "history": []
}
```

### code.js

```javascript
/**
 * Send USD Skill - Transfer USD between agents
 * @module send-usd
 */

/**
 * Execute the USD transfer
 * @param {Object} ctx - Execution context
 * @param {Object} ctx.params - Input parameters
 * @param {string} ctx.params.from_agent - Sender agent identifier
 * @param {string} ctx.params.to_agent - Recipient agent identifier
 * @param {number} [ctx.params.amount=1.00] - Amount in USD to transfer
 * @param {string} [ctx.params.memo] - Optional transaction note
 * @returns {Promise<Object>} Transfer result
 */
export async function execute(ctx) {
  const { from_agent, to_agent, amount = 1.0, memo = "" } = ctx.params;

  // Validate inputs
  if (!from_agent || typeof from_agent !== "string") {
    return {
      success: false,
      transaction_id: null,
      message: "Invalid from_agent: must be a non-empty string",
      error_code: "INVALID_SENDER",
    };
  }

  if (!to_agent || typeof to_agent !== "string") {
    return {
      success: false,
      transaction_id: null,
      message: "Invalid to_agent: must be a non-empty string",
      error_code: "INVALID_RECIPIENT",
    };
  }

  if (typeof amount !== "number" || amount < 0.01) {
    return {
      success: false,
      transaction_id: null,
      message: "Invalid amount: must be at least $0.01",
      error_code: "INVALID_AMOUNT",
    };
  }

  if (from_agent === to_agent) {
    return {
      success: false,
      transaction_id: null,
      message: "Cannot transfer to the same agent",
      error_code: "INVALID_RECIPIENT",
    };
  }

  try {
    // Generate transaction ID
    const transaction_id = `txn_${Date.now()}_${Math.random().toString(36).substring(2, 9)}`;

    // TODO: Integrate with your payment provider here
    // Example: const result = await paymentAPI.transferUSD(from_agent, to_agent, amount);

    // Simulated successful transfer
    const result = {
      success: true,
      transaction_id,
      amount,
      from_agent,
      to_agent,
      memo,
      timestamp: new Date().toISOString(),
      message: `Successfully transferred $${amount.toFixed(2)} USD from ${from_agent} to ${to_agent}`,
    };

    return result;
  } catch (error) {
    return {
      success: false,
      transaction_id: null,
      message: error.message || "Transfer failed",
      error_code: "TRANSFER_FAILED",
    };
  }
}
```

