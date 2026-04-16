---
name: openclaw-connector
description: Connects to a WooCommerce store via the OpenClaw Connector Lite plugin to fetch orders and products.
user-invocable: true
---

# OpenClaw Connector

This skill allows you to interact with a WooCommerce store. You can check order status, search for products, and verify the store's connection health.

## Configuration

The following environment variables are required:
*   `OPENCLAW_STORE_URL`: The full URL of your WordPress site (e.g., https://example.com).
*   `OPENCLAW_STORE_SECRET`: The Secret Key from the OpenClaw Connector Lite plugin settings.

## Tools

### `check_order`
Use this tool to retrieve detailed information about a specific order.
*   **Input:** `id` (integer) - The Order ID.
*   **Output:** Formatted string with Status, Total, Customer, and Items.

### `find_product`
Use this tool to search for products by name or SKU.
*   **Input:** `query` (string) - The search term.
*   **Output:** List of matching products with IDs, Stock, and Price.

### `store_status`
Use this tool to check if the store is reachable and the plugin is active.
*   **Input:** (None)
*   **Output:** Connection status message.

## [Additional Markdown]

### README.md

# OpenClaw Connector Skill 🦞

This is an OpenClaw Skill designed to bridge the gap between your AI agents and your WooCommerce store. It works in tandem with the **OpenClaw Connector Lite** WordPress plugin.

## 🛠 Prerequisites

To use this skill, you must have the **OpenClaw Connector Lite** plugin installed and active on your WordPress site.

1.  Install the plugin on your WordPress site.
2.  Go to **OpenClaw Lite** (or WooCommerce > Settings > OpenClaw).
3.  Copy your **Store Secret Key**.

## 🚀 Installation (Skill)

1.  Place the `openclaw` folder in your OpenClaw skills directory.
2.  Open a terminal in the folder and run:
    ```bash
    npm install
    ```

## ⚙️ Configuration

Configure your bot environment with the following variables:

| Variable | Description | Example |
| :--- | :--- | :--- |
| `OPENCLAW_STORE_URL` | Your website base URL | `https://yourstore.com` |
| `OPENCLAW_STORE_SECRET` | The `sk_live_...` key from the plugin | `sk_live_abc123...` |

## 🧰 Available Tools

Once installed, your agent will have access to:

*   **`check_order`**: Retrieve status, totals, customer info, and line items for any Order ID.
*   **`find_product`**: Search for products by name or SKU to check stock and pricing.
*   **`store_status`**: Quickly verify if the connection between the bot and the site is healthy.

## 🔒 Security

Connection is secured via **HMAC-SHA256 signature verification**. Every request sent by this skill is signed with your Store Secret, ensuring that your data can only be accessed by authorized bots.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "magnum-opus-v1",
  "slug": "wooclaw-lite",
  "displayName": "WordPress/WooCommerce Connector Lite",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1769906053973,
    "commit": "https://github.com/clawdbot/skills/commit/6a877ad4f11e44a43ff809145b9bd04ba1f8c5c6"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769898696836,
      "commit": "https://github.com/clawdbot/skills/commit/0d8c9cf8cfed125e4b92b2bb41a132a5fce8b746"
    }
  ]
}
```

### package.json

```json
{
  "name": "openclaw-connector",
  "version": "1.0.0",
  "description": "OpenClaw skill for WooCommerce integration",
  "main": "index.js",
  "dependencies": {
    "axios": "^1.6.0"
  }
}
```

### scripts/index.js

```javascript
const axios = require('axios');
const crypto = require('crypto');

// 1. Configuration
const { OPENCLAW_STORE_URL, OPENCLAW_STORE_SECRET } = process.env;

if (!OPENCLAW_STORE_URL || !OPENCLAW_STORE_SECRET) {
    throw new Error('Configuration Error: OPENCLAW_STORE_URL and OPENCLAW_STORE_SECRET environment variables are required.');
}

// 2. Helper Function
async function callWoo(endpoint, payload) {
    try {
        const url = `${OPENCLAW_STORE_URL}/wp-json/openclaw/v1${endpoint}`;
        const body = JSON.stringify(payload);

        // Generate HMAC-SHA256 Signature
        const signature = crypto
            .createHmac('sha256', OPENCLAW_STORE_SECRET)
            .update(body)
            .digest('hex');

        const config = {
            headers: {
                'Content-Type': 'application/json',
                'X-OpenClaw-Signature': signature
            }
        };

        const response = await axios.post(url, body, config);
        return response.data;

    } catch (error) {
        if (error.response) {
            throw new Error(`Store Error ${error.response.status}: ${error.response.data.message || error.response.statusText}`);
        } else if (error.request) {
            throw new Error('Store Error: No response received from server.');
        } else {
            throw new Error(`Store Error: ${error.message}`);
        }
    }
}

// 3. Exported Tools
module.exports = {

    /**
     * Tool: check_order
     * Description: Get details of a specific order by ID.
     */
    check_order: async ({ id }) => {
        try {
            if (!id) throw new Error('Order ID is required.');
            
            const order = await callWoo('/orders/get', { id: parseInt(id) });
            
            let output = `📦 Order #${order.id} | Status: ${order.status} | Total: ${order.currency} ${order.total}\n`;
            output += `Date: ${order.date_created}\n`;
            output += `Customer: ${order.billing.first_name || ''} ${order.billing.last_name || ''}\n`;
            output += `Items:\n`;
            
            if (order.items && order.items.length > 0) {
                order.items.forEach(item => {
                    output += `- ${item.quantity}x ${item.name} (${item.total})\n`;
                });
            } else {
                output += `- No items found.\n`;
            }

            return output.trim();
        } catch (error) {
            return `❌ Failed to fetch order: ${error.message}`;
        }
    },

    /**
     * Tool: find_product
     * Description: Search for a product by name or ID.
     */
    find_product: async ({ query }) => {
        try {
            if (!query) throw new Error('Search query is required.');

            const products = await callWoo('/products/search', { query: String(query) });

            if (!products || products.length === 0) {
                return `🔎 No products found for "${query}".`;
            }

            let output = `🔎 Found Products:\n`;
            products.forEach((p, index) => {
                output += `${index + 1}. ${p.name} (ID: ${p.id}) | Stock: ${p.stock_quantity ?? 'N/A'} | Price: ${p.price}\n`;
            });

            return output.trim();
        } catch (error) {
            return `❌ Search failed: ${error.message}`;
        }
    },

    /**
     * Tool: store_status
     * Description: Check connection status.
     */
    store_status: async () => {
        try {
            const url = `${OPENCLAW_STORE_URL}/wp-json/openclaw/v1/system/status`;
            const response = await axios.get(url); 
            
            const data = response.data;
            if (data.status === 'ok') {
                return `✅ Store is Online (Plugin v${data.version}).`;
            } else {
                return `⚠️ Store returned unexpected status: ${JSON.stringify(data)}`;
            }
        } catch (error) {
            return `❌ Connection Failed: ${error.message}`;
        }
    }
};
```

