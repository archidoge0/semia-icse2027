---
name: gumroad-pro
description: "Comprehensive Gumroad merchant management for Products, Sales, Licenses, Discounts, Payouts, and Webhooks. Use when Claude needs to: (1) Manage digital or physical inventory, (2) Oversee transactions and process refunds/shipping, (3) Verify or rotate license keys, (4) Manage offer codes, or (5) Monitor payout history and store webhooks."
metadata:
  {
    "openclaw":
      {
        "requires": { "bins": ["node"], "env": ["GUMROAD_ACCESS_TOKEN", "API_KEY"], "config": [] },
        "primaryEnv": "GUMROAD_ACCESS_TOKEN"
      }
  }
---

# Gumroad Pro

## 🛑 AI PROTOCOL
1. **PRIORITIZE HANDLER**: Always attempt to use the interactive button-based GUI (handled by `handler.js`) for the best merchant experience.
2. **CLI AS FALLBACK**: Only use `scripts/gumroad-pro.js` via the CLI for complex data retrieval or specific actions not available in the GUI.
3. **USE --json**: When using the CLI, **ALWAYS** use the `--json` flag and check for `"success": true`.
4. **REDUCE SPAM**: Use `action: 'edit'` in `renderResponse` for all menu transitions and state updates. Only use `action: 'send'` for the initial menu or when the context fundamentally changes.
5. **HANDLE ERRORS**: Read the `"error"` field in JSON responses to inform the user of failures.

## ❓ Navigation & Data
- **Primary Interaction**: Use the adaptive logic in `handler.js`. See [handler-guide.md]({baseDir}/references/handler-guide.md) for interaction patterns, [ui-rendering.md]({baseDir}/references/ui-rendering.md) for rendering protocols, and [changelog.md]({baseDir}/references/changelog.md) for version history. Respond with button callback data (e.g., `gp:products`) or digits (1, 2, 3) where applicable.
- **Secondary Interaction**: Use `scripts/gumroad-pro.js` for direct actions. See [api-reference.md]({baseDir}/references/api-reference.md) for command specs.

## 🔑 Authentication
The skill requires a **Gumroad API Key**. It looks for the following environment variables (in order of preference):
1. `GUMROAD_ACCESS_TOKEN`
2. `API_KEY`

### Configuration
You can set this in your `~/.openclaw/openclaw.json` using the `apiKey` convenience field:
```json
{
  "skills": {
    "entries": {
      "gumroad-pro": {
        "enabled": true,
        "apiKey": "YOUR_GUMROAD_TOKEN"
      }
    }
  }
}
```
The platform will automatically inject your `apiKey` into the preferred `GUMROAD_ACCESS_TOKEN` variable.

## 🛠️ Workflows

### Product Inventory
- List all digital assets to monitor sales and availability.
- Toggle publication status or delete obsolete items.
- View [detailed product commands]({baseDir}/references/api-reference.md#1-products).

### Sales & Fulfillment
- Search transactions by email.
- Process refunds or mark physical goods as shipped.
- View [detailed sales commands]({baseDir}/references/api-reference.md#2-sales).

### Licensing
- Verify keys for software distribution.
- Manage usage counts or rotate keys for security.
- View [detailed license commands]({baseDir}/references/api-reference.md#3-licenses).

### Offer Management
- Create, list, or remove discount codes for marketing campaigns.
- View [detailed discount commands]({baseDir}/references/api-reference.md#4-discounts-offer-codes).

---
Developed for the OpenClaw community by [Abdul Karim Mia](https://github.com/abdul-karim-mia).

## [Additional Markdown]

### references/api-reference.md

# Gumroad Pro API Reference

This document provides detailed command specifications and usage examples for the Gumroad Pro skill. 

## 🛠️ Command Reference

All commands follow this pattern:
`node scripts/gumroad-pro.js <resource> <action> [flags] --json`

### 1. Products
Manage your digital products.

#### List Products
- **Command**: `node scripts/gumroad-pro.js products list --json`
- **Success Output**: `{"success": true, "products": [{ "id": "...", "name": "...", "price": "...", "published": true }]}`

#### Product Details
- **Command**: `node scripts/gumroad-pro.js products details --id <PRODUCT_ID> --json`

#### Create Product
- **Command**: `node scripts/gumroad-pro.js products create --name "<NAME>" --price <CENTS> --json`

#### Update Product
- **Command**: `node scripts/gumroad-pro.js products update --id <PRODUCT_ID> [--name "<NAME>"] [--price <CENTS>] [--description "<TEXT>"] --json`

#### Delete Product
- **Command**: `node scripts/gumroad-pro.js products delete --id <PRODUCT_ID> --json`

#### Enable/Disable Product
- **Command**: `node scripts/gumroad-pro.js products enable --id <PRODUCT_ID> --json`
- **Command**: `node scripts/gumroad-pro.js products disable --id <PRODUCT_ID> --json`

---

### 2. Sales
View and manage customer transactions.

#### List Sales
- **List Sales**: `node scripts/gumroad-pro.js sales list [--email <email>] [--product <id>] [--page <key>] [--json]`
    - View recent transactions.
    - Filter by customer email or product ID.

#### Sale Details
- **Command**: `node scripts/gumroad-pro.js sales details --id <SALE_ID> --json`

#### Refund Sale
- **Command**: `node scripts/gumroad-pro.js sales refund --id <SALE_ID> --json`

#### Mark as Shipped (Physical Products)
- **Command**: `node scripts/gumroad-pro.js sales mark-shipped --id <SALE_ID> --tracking "<URL_OR_NUMBER>" --json`

---

### 3. Licenses
Verify and manage license keys.

#### Verify License
- **Command**: `node scripts/gumroad-pro.js licenses verify --product <PRODUCT_ID> --key <LICENSE_KEY> --json`

#### Enable/Disable License
- **Command**: `node scripts/gumroad-pro.js licenses enable --product <PRODUCT_ID> --key <LICENSE_KEY> --json`
- **Command**: `node scripts/gumroad-pro.js licenses disable --product <PRODUCT_ID> --key <LICENSE_KEY> --json`

#### Decrement Use Count
- **Command**: `node scripts/gumroad-pro.js licenses decrement --product <PRODUCT_ID> --key <LICENSE_KEY> --json`

#### Rotate License Key
- **Command**: `node scripts/gumroad-pro.js licenses rotate --product <PRODUCT_ID> --key <LICENSE_KEY> --json`

---

### 4. Discounts (Offer Codes)
#### List Discounts
- **Command**: `node scripts/gumroad-pro.js discounts list --product <PRODUCT_ID> --json`

#### Create Discount
- **Command**: `node scripts/gumroad-pro.js discounts create --product <PRODUCT_ID> --name "<CODE>" --amount <VALUE> --type <cents|percent> --json`

#### Delete Discount
- **Command**: `node scripts/gumroad-pro.js discounts delete --product <PRODUCT_ID> --id <DISCOUNT_ID> --json`

---

### 5. Payouts
#### List Payouts
- **Command**: `node scripts/gumroad-pro.js payouts list --json`

#### Payout Details
- **Command**: `node scripts/gumroad-pro.js payouts details --id <PAYOUT_ID> --json`

---

### 6. Subscriptions (Webhooks)
#### List Webhooks
- **Command**: `node scripts/gumroad-pro.js subscriptions list --json`

#### Create Webhook
- **Command**: `node scripts/gumroad-pro.js subscriptions create --type <EVENT_TYPE> --url "<TARGET_URL>" --json`

#### Delete Webhook
- **Command**: `node scripts/gumroad-pro.js subscriptions delete --id <SUBSCRIPTION_ID> --json`

---

### 7. Custom Fields
#### List/Create/Delete Custom Fields
- **List**: `node scripts/gumroad-pro.js custom-fields list --product <PRODUCT_ID> --json`
- **Create**: `node scripts/gumroad-pro.js custom-fields create --product <PRODUCT_ID> --name "<FIELD_NAME>" --required true --json`
- **Delete**: `node scripts/gumroad-pro.js custom-fields delete --product <PRODUCT_ID> --name "<FIELD_NAME>" --json`

---

### 8. User Info
- **Command**: `node scripts/gumroad-pro.js whoami --json`

---

## 📝 Usage Example: Selling a Product

1. **Create Product**:
   `node scripts/gumroad-pro.js products create --name "Art Pack 1" --price 2500 --json`
2. **Add Custom Field**:
   `node scripts/gumroad-pro.js custom-fields create --product <ID> --name "Size" --required true --json`
3. **Publish Product**:
   `node scripts/gumroad-pro.js products enable --id <ID> --json`

### references/changelog.md

# Changelog: Gumroad Pro

## [1.2.9] - 2026-02-14
### Fixed
- **Packaging Coherence**: Reconciled "packaging drift" by synchronizing versioning and metadata across `package.json`, `_meta.json`, and `SKILL.md`.
- **Manifest Standards**: Added missing `homepage` links and strictly declared `GUMROAD_ACCESS_TOKEN` as a required environment variable for registry-level transparency.

## [1.2.5] - 2026-02-14
### Added
- Feature: **Product-Specific Sales View**. You can now view a filtered list of transactions directly from any product's management menu.
- **Improved Pagination**: Removed 10-item slicing in Sales menu to show full API pages (20 items). Optimized navigation row to consistently offer a "First Page" return path.
- Created `package.json` for formal Node.js structure.
- Created `references/handler-guide.md` for AI interaction protocols.
- Created `references/ui-rendering.md` for adaptive button documentation.
- Created `references/api-reference.md` for detailed CLI command specifications.

### Changed
- **Security**: Refactored `handler.js` to use native `https` over `spawnSync` (removes broad environment forwarding).
- **Privacy**: Transitioned multi-step state from `pending_input.json` (on-disk) to `ctx.session` (in-memory).
- **Authentication**: Standardized on `GUMROAD_ACCESS_TOKEN` with a fallback to `API_KEY`.
- **OpenClaw Integration**: Added `primaryEnv` metadata to `_meta.json` for `apiKey` convenience.
- **AI Protocol**: Updated `SKILL.md` to prioritize `handler.js` (GUI) over CLI.

### Removed
- Deleted root `CHANGELOG.md` (moved to references).
- Deleted `pending_input.json` (state is now session-scoped).
- Removed legacy token fallback logic.

### references/handler-guide.md

# AI Guide: Gumroad Pro Handler Interaction

This guide explains how an AI agent should interact with the interactive state machine in `handler.js`.

## 🚀 Initializing the Handler
To start the interactive merchant experience, the agent should evoke the **Main Menu**:
- **Option 1**: Call the command `/gp-main` or `main.menu` if available.
- **Option 2**: In response to a general prompt, send a message that triggers the main view generator (e.g., "Open Gumroad Pro dashboard").

## 🔄 State Machine & Navigation

### 1. Button Logic
The handler communicates predominantly through **Buttons**:
- **Protocol**: When the user clicks a button, the agent receives a `callback_data`.
- **Action**: Use the `callback_data` string prefixed with `gp:` to transition states.
- **Navigation**: Always respect "Back" buttons to return to parent menus without breaking the session flow.

### 📉 Reduced Spam Strategy
The handler logic is designed to minimize chat noise:
- **Reuse Context**: Use `action: 'edit'` for all transitions. `ctx.messageId` is used internally to target the correct message for replacement.
- **State Cleanup**: Always clear or update `ctx.session.gpPendingInput` to prevent stale input loops.
- **Interrupt Mode**: Use `interrupt: true` to prevent other skills from hijacking the conversation during multi-step flows.

### 2. Multi-Step State (`ctx.session`)
Certain actions (e.g., Marking a product as Shipped or Refunding a specific amount) require user input *after* a button is clicked.

**Workflow**:
1. User clicks a button (e.g., "Mark Shipped").
2. Handler sets `ctx.session.gpPendingInput = { action: 'mark_shipped', sid: '...' }`.
3. Handler sends a message asking for input: *"Please provide the tracking URL."*
4. **Agent Action**: The next user message is intercepted. The agent must:
   - Identify that a session state is active.
   - Process the user's text as the required input for that specific action.
   - Submit the action using the logic defined in `onMessage`.

### 3. Digit Fallback
On channels without native buttons (e.g., some terminals or SMS), the handler appends `[1]`, `[2]` labels to the text.
- **Agent Action**: Accept digits as valid navigation inputs corresponding to the labels provided.

## 🛑 Critical Constraints
- **Session Scoping**: Never assume state persists beyond a few minutes of inactivity.
- **Confirmation**: For destructive actions (Deletion/Refunds), always use the "Confirm" button flow provided by the view generator.
- **Error Recovery**: If a transition fails or state is lost, return the user to the Main Menu (`gp:main`).

## 🛠️ Debugging Interactions
If the UI seems stuck:
1. Verify `ctx.session` contents.
2. Clear `ctx.session.gpPendingInput` to reset the flow.
3. Call `renderResponse(ctx, getMainMenu())` to force a reset.

### references/ui-rendering.md

# UI Rendering: Buttons

The Gumroad Pro skill uses interactive buttons to provide a streamlined merchant experience on supported channels (Telegram, Slack, Discord, WebChat).

### 🛡️ Reducing Chat Spam
To provide a premium experience, the skill prioritizes **Inline Editing**.

| Action | Behavior | Usage |
| :--- | :--- | :--- |
| `edit` (Default) | Replaces the current message content and buttons. | Use for navigation, detail views, and state updates. |
| `send` | Sends a brand new message to the chat. | Use only for the initial command invocation (`/gp`). |
| `alert` | Shows a temporary notification (platform dependent). | Use for quick confirmations (e.g., "Receipt Resent"). |

> [!IMPORTANT]
> **64-Character Limit**: Telegram and some other platforms limit `callback_data` to **64 characters**. Avoid embedding user input or long keys directly. Use `ctx.session` to pass complex parameters between states.

**AI Rule**: Always set `action: 'edit'` unless you are explicitly starting a new interaction thread. This keeps the user's chat history clean and focused.

## 🏗️ Button Schema
Buttons are structured as a 2D array (rows and columns) of objects:

```json
[
  [
    { "text": "Button 1", "callback_data": "gp:action_1" },
    { "text": "Button 2", "callback_data": "gp:action_2" }
  ],
  [
    { "text": "Button 3 (New Row)", "callback_data": "gp:action_3" }
  ]
]
```

## 🛠️ Implementation Protocol
All UI rendering must pass through the `renderResponse(ctx, data)` helper in `handler.js`.

### 1. Metadata Fields
- **text**: The markdown-formatted message body.
- **buttons**: The 2D array of button objects.
- **action**: (Optional) Default is `edit` for callback responses to keep the chat clean, or `send` for new messages.

### 2. Callback Data Pattern
Always use the `gp:` prefix followed by colon-separated identifiers:
`gp:<resource>:<action>:<id>`
*Example*: `gp:products:details:p123`

### 3. Progressive Disclosure & Navigation
- **Back Buttons**: Every sub-menu MUST include a `[{ text: '🔙 Back', callback_data: '...' }]` button.
- **Fallback**: For non-button channels, the skill automatically appends a numbered list (e.g., `[1] Label`) to the text.

## 📝 Example Response Structure
```javascript
return renderResponse(ctx, {
  text: "📦 **Product: Art Pack**\nPrice: $25.00",
  buttons: [
    [{ text: "📝 Edit", callback_data: "gp:prod_edit:p123" }, { text: "🗑️ Delete", callback_data: "gp:prod_del:p123" }],
    [{ text: "🔙 Back to List", callback_data: "gp:products" }]
  ],
  action: "edit"
});
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abdul-karim-mia",
  "slug": "gumroad-pro",
  "displayName": "Gumroad Pro",
  "latest": {
    "version": "1.2.9",
    "publishedAt": 1771062376112,
    "commit": "https://github.com/openclaw/skills/commit/e76e2cf5c789ed22ee2607b7009b83ad2222bb15"
  },
  "history": [
    {
      "version": "1.2.1",
      "publishedAt": 1770599823289,
      "commit": "https://github.com/openclaw/skills/commit/82048bba711f0c2f06fd6610fb8cb79c00c16e3c"
    }
  ]
}
```

### handler.js

```javascript
const https = require('https');

// Channels with native button support
const BUTTON_CHANNELS = ['telegram', 'discord', 'slack', 'webchat'];

function apiRequest(ctx, method, path, data) {
  const token = ctx.env.GUMROAD_ACCESS_TOKEN || ctx.env.API_KEY;
  if (!token) return Promise.resolve({ success: false, error: "Missing GUMROAD_ACCESS_TOKEN or API_KEY" });

  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'api.gumroad.com',
      port: 443,
      path: `/v2${path}`,
      method: method,
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    };

    const req = https.request(options, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(body));
        } catch (e) {
          resolve({ success: false, error: "Invalid JSON response" });
        }
      });
    });

    req.on('error', (e) => resolve({ success: false, error: e.message }));
    if (data) {
      const postData = new URLSearchParams(data).toString();
      req.write(postData);
    }
    req.end();
  });
}

// Updated runGumroadJSON to be async and call apiRequest directly
async function runGumroadJSON(ctx, resource, action, params = {}) {
  let method = 'GET';
  let path = '';
  let data = null;

  switch (resource) {
    case 'products':
      if (action === 'list') path = '/products';
      else if (action === 'details') path = `/products/${encodeURIComponent(params.id)}`;
      else if (action === 'delete') { method = 'DELETE'; path = `/products/${encodeURIComponent(params.id)}`; }
      else if (action === 'enable') { method = 'PUT'; path = `/products/${encodeURIComponent(params.id)}/enable`; }
      else if (action === 'disable') { method = 'PUT'; path = `/products/${encodeURIComponent(params.id)}/disable`; }
      break;
    case 'sales':
      if (action === 'list') {
        path = '/sales';
        const q = [];
        if (params.email) q.push(`email=${encodeURIComponent(params.email)}`);
        if (params.product_id) q.push(`product_id=${params.product_id}`);
        if (params.page) q.push(`page_key=${params.page}`);
        if (q.length) path += `?${q.join('&')}`;
      }
      else if (action === 'details') path = `/sales/${encodeURIComponent(params.id)}`;
      else if (action === 'refund') { method = 'PUT'; path = `/sales/${encodeURIComponent(params.id)}/refund`; if (params.amount) data = { amount_cents: params.amount }; }
      else if (action === 'mark-shipped') { method = 'PUT'; path = `/sales/${encodeURIComponent(params.id)}/mark_as_shipped`; data = { tracking_url: params.tracking }; }
      else if (action === 'resend-receipt') { method = 'POST'; path = `/sales/${encodeURIComponent(params.id)}/resend_receipt`; }
      break;
    case 'licenses':
      if (action === 'verify') { method = 'POST'; path = '/licenses/verify'; data = { product_id: params.product, license_key: params.key, increment_uses_count: 'false' }; }
      else if (action === 'enable') { method = 'PUT'; path = '/licenses/enable'; data = { product_id: params.product, license_key: params.key }; }
      else if (action === 'disable') { method = 'PUT'; path = '/licenses/disable'; data = { product_id: params.product, license_key: params.key }; }
      else if (action === 'decrement') { method = 'PUT'; path = '/licenses/decrement_uses_count'; data = { product_id: params.product, license_key: params.key }; }
      else if (action === 'rotate') { method = 'PUT'; path = '/licenses/rotate'; data = { product_id: params.product, license_key: params.key }; }
      break;
    case 'discounts':
      if (action === 'list') path = `/products/${encodeURIComponent(params.product)}/offer_codes`;
      else if (action === 'details') path = `/products/${encodeURIComponent(params.product)}/offer_codes/${encodeURIComponent(params.id)}`;
      else if (action === 'create') {
        method = 'POST'; path = `/products/${encodeURIComponent(params.product)}/offer_codes`;
        data = { name: params.name, max_purchase_count: params.limit };
        if (params.type === 'percent') { data.amount_off = params.amount; data.offer_type = 'percent'; }
        else { data.amount_cents = params.amount; data.offer_type = 'cents'; }
      }
      else if (action === 'update') {
        method = 'PUT'; path = `/products/${encodeURIComponent(params.product)}/offer_codes/${encodeURIComponent(params.id)}`;
        data = {};
        if (params.name) data.offer_code = params.name;
        if (params.limit) data.max_purchase_count = params.limit;
      }
      else if (action === 'delete') { method = 'DELETE'; path = `/products/${encodeURIComponent(params.product)}/offer_codes/${encodeURIComponent(params.id)}`; }
      break;
    case 'subscriptions':
      if (action === 'list') {
        const resources = ['sale', 'refund', 'dispute', 'dispute_won', 'cancellation', 'subscription_updated', 'subscription_ended', 'subscription_restarted'];
        const allSubs = {};
        for (const res of resources) {
          const resData = await apiRequest(ctx, 'GET', `/resource_subscriptions?resource_name=${res}`);
          if (resData.success) allSubs[res] = resData.resource_subscriptions;
        }
        return { success: true, subscriptions: allSubs };
      }
      else if (action === 'create') { method = 'PUT'; path = '/resource_subscriptions'; data = { post_url: params.url, resource_name: params.type }; }
      else if (action === 'delete') { method = 'DELETE'; path = `/resource_subscriptions/${encodeURIComponent(params.id)}`; }
      break;
    case 'subscribers':
      if (action === 'details') path = `/subscribers/${encodeURIComponent(params.id)}`;
      break;
    case 'payouts':
      if (action === 'list') { path = '/payouts'; if (params.page) path += `?page_key=${encodeURIComponent(params.page)}`; }
      else if (action === 'details') path = `/payouts/${encodeURIComponent(params.id)}`;
      break;
    case 'variant-categories':
      if (action === 'list') path = `/products/${encodeURIComponent(params.product)}/variant_categories`;
      break;
    case 'variants':
      if (action === 'list') path = `/products/${encodeURIComponent(params.product)}/variant_categories/${encodeURIComponent(params.category)}/variants`;
      break;
    case 'custom-fields':
      if (action === 'list') path = `/products/${encodeURIComponent(params.product)}/custom_fields`;
      else if (action === 'create') { method = 'POST'; path = `/products/${encodeURIComponent(params.product)}/custom_fields`; data = { name: params.name, required: params.required === 'true' }; }
      else if (action === 'delete') { method = 'DELETE'; path = `/products/${encodeURIComponent(params.product)}/custom_fields/${encodeURIComponent(params.name)}`; }
      break;
    case 'whoami':
      path = '/user';
      break;
  }

  return await apiRequest(ctx, method, path, data);
}

// Parsing logic moved to runGumroadJSON

/**
 * Check if channel supports inline buttons
 */
function supportsButtons(ctx) {
  const channel = ctx.channel?.toLowerCase() || 'unknown';
  const capabilities = ctx.capabilities || [];
  return BUTTON_CHANNELS.includes(channel) &&
    (capabilities.includes('inlineButtons') || capabilities.includes('buttons'));
}

/**
 * Adaptive response renderer (Hybrid Mode)
 */
function renderResponse(ctx, data) {
  const { text, buttons, action = 'edit', interrupt = true, messageId } = data;
  const canUseButtons = supportsButtons(ctx);

  const flatButtons = buttons.flat();
  const mapping = {};

  // Build mapping for number replies (valid in both modes)
  flatButtons.forEach((btn, index) => {
    mapping[(index + 1).toString()] = btn.callback_data;
  });

  // Store mapping in session
  if (ctx.session) {
    ctx.session.gpMenuMapping = {
      mapping,
      timestamp: Date.now()
    };
  }

  if (canUseButtons) {
    // Button Mode: Clean text, explicit buttons
    const instruc = text + '\n\n*Tap an option below:*';
    return { text: instruc, buttons, action, interrupt, messageId };
  } else {
    // Text Mode: Append numbered list
    let adaptiveText = text + '\n\n';
    flatButtons.forEach((btn, index) => {
      adaptiveText += `${index + 1}. ${btn.text}\n`;
    });
    adaptiveText += '\n*Reply with a number to select.*';
    return { text: adaptiveText, action: 'send', interrupt }; // Force send for visibility
  }
}

module.exports = {
  name: 'gumroad-pro',
  version: '1.2.9',
  description: 'Gumroad Pro - Adaptive Multi-Channel Suite',

  commands: {
    gumroad_pro: {
      description: 'Open Gumroad Pro Menu',
      aliases: ['gumroad', 'gp', 'gumroad-pro', 'gumroad_pro'],
      async execute(ctx) {
        return renderResponse(ctx, { ...getMainMenu(), action: 'send' });
      }
    }
  },

  async onMessage(ctx, next) {
    let text = ctx.message?.text?.trim();
    if (!text && ctx.callback_query?.data) text = ctx.callback_query.data;
    if (!text && ctx.callbackData) text = ctx.callbackData;

    // --- HANDLE NUMBER REPLIES (Text Channels) ---
    if (/^\d+$/.test(text) && ctx.session?.gpMenuMapping) {
      const mapping = ctx.session.gpMenuMapping.mapping;
      const elapsed = Date.now() - ctx.session.gpMenuMapping.timestamp;

      // Mapping valid for 15 minutes
      if (elapsed < 15 * 60 * 1000 && mapping[text]) {
        text = mapping[text];
      }
    }

    // --- HANDLE PENDING INPUT ---
    if (ctx.session?.gpPendingInput) {
      const state = ctx.session.gpPendingInput;
      // Allow number replies within state machine if mapping exists
      // State is always scoped to the user/session automatically by ctx.session

      if (state.action === 'create_field') {
        const res = await runGumroadJSON(ctx, 'custom-fields', 'create', { product: state.pid, name: text, required: 'false' });
        delete ctx.session.gpPendingInput;
        if (res.success) return renderResponse(ctx, { text: `✅ Created field: "${text}"`, buttons: [[{ text: '🔙 Back', callback_data: `gp:cf:${state.pid}` }]], action: 'edit', interrupt: true });
        else return renderResponse(ctx, { text: `❌ Failed: ${res.error}`, buttons: [[{ text: '🔙 Back', callback_data: `gp:cf:${state.pid}` }]], action: 'edit' });
      }
      if (state.action === 'mark_shipped') {
        const res = await runGumroadJSON(ctx, 'sales', 'mark-shipped', { id: state.sid, tracking: text });
        delete ctx.session.gpPendingInput;
        if (res.success) return renderResponse(ctx, { ...(await getSaleDetails(ctx, state.sid)), text: `✅ Marked as Shipped`, action: 'edit' });
        else return renderResponse(ctx, { text: `❌ Failed: ${res.error}`, buttons: [[{ text: '🔙 Back', callback_data: `gp:sale:${state.sid}` }]], action: 'edit' });
      }

      if (state.action === 'create_webhook') {
        const res = await runGumroadJSON(ctx, 'subscriptions', 'create', { type: state.resource, url: text });
        delete ctx.session.gpPendingInput;
        if (res.success) return renderResponse(ctx, { ...(await getSubscriptionsMenu(ctx)), text: `✅ Subscribed to '${state.resource}'`, action: 'edit' });
        else return renderResponse(ctx, { text: `❌ Failed: ${res.error}`, buttons: [[{ text: '🔙 Back', callback_data: 'gp:subs' }]], action: 'edit' });
      }
      else if (state.action === 'search_sales_email') {
        delete ctx.session.gpPendingInput;
        ctx.session.gpSalesFilter = { email: text, productId: null };
        return renderResponse(ctx, { ...(await getSalesMenu(ctx)), action: 'edit', interrupt: true });
      }
      else if (state.action === 'disc_name') {
        ctx.session.gpPendingInput = { ...state, name: text, action: 'disc_val' };
        return renderResponse(ctx, { text: `🎟️ **New Discount: "${text}"**\n\nPlease reply with the **Amount**.`, action: 'edit', interrupt: true });
      }
      else if (state.action === 'disc_val') {
        const val = parseInt(text);
        ctx.session.gpPendingInput.amount = val;
        return renderResponse(ctx, {
          text: `🎟️ **Discount: ${state.name} (${val})**\n\nSelect the **Type**:`,
          buttons: [
            [{ text: '💵 Fixed (Cents)', callback_data: `gp:disc_final:cents` }],
            [{ text: '🏷️ Percentage (%)', callback_data: `gp:disc_final:percent` }],
            [{ text: '❌ Cancel', callback_data: `gp:discounts:${state.pid}` }]
          ],
          action: 'edit', interrupt: true
        });
      }
      else if (state.action === 'disc_edit_name') {
        ctx.session.gpPendingInput = { ...state, newName: text === 'skip' ? null : text, action: 'disc_edit_limit' };
        return renderResponse(ctx, { text: `📝 **Editing Discount**\n\nPlease reply with the new **Usage Limit**.\n(Type 'skip' to keep current)`, action: 'edit', interrupt: true });
      }
      else if (state.action === 'disc_edit_limit') {
        const limit = text === 'skip' ? null : text;
        const params = { product: state.pid, id: state.did };
        if (state.newName) params.name = state.newName;
        if (limit !== null) params.limit = limit;
        const res = await runGumroadJSON(ctx, 'discounts', 'update', params);
        delete ctx.session.gpPendingInput;
        if (res.success) return renderResponse(ctx, { ...(await getDiscountDetails(ctx, state.pid, state.did)), text: '✅ Discount Updated', action: 'edit' });
        else return renderResponse(ctx, { text: `❌ Failed: ${res.error}`, buttons: [[{ text: '🔙 Back', callback_data: `gp:disc_det:${state.pid}:${state.did}` }]], action: 'edit' });
      }
    }

    if (!text || !text.startsWith('gp:')) return next();

    // --- NAVIGATION (Always Clear State) ---
    if (text === 'gp:main' || text === 'gp:products' || text === 'gp:sales' || text === 'gp:payouts' || text === 'gp:subs' || text === 'gp:whoami') {
      delete ctx.session.gpPendingInput;
    }

    if (text === 'gp:main') return renderResponse(ctx, { ...getMainMenu(), action: 'edit', interrupt: true });

    // --- PRODUCTS ---
    if (text === 'gp:products') return renderResponse(ctx, { ...(await getProductsMenu(ctx)), action: 'edit', interrupt: true });
    if (text.startsWith('gp:prod:')) return renderResponse(ctx, { ...(await getProductDetails(ctx, text.split(':')[2])), action: 'edit', interrupt: true });
    if (text.startsWith('gp:prod_toggle:')) {
      const [_, __, id, currentState] = text.split(':');
      await runGumroadJSON(ctx, 'products', currentState === 'true' ? 'disable' : 'enable', { id });
      return renderResponse(ctx, { ...(await getProductDetails(ctx, id)), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:prod_del_ask:')) {
      const id = text.split(':')[2];
      return renderResponse(ctx, {
        text: '⚠️ **DELETE PRODUCT?**\nThis will permanently remove the product and all associated data. This cannot be undone.',
        buttons: [[{ text: '🔥 YES, DELETE', callback_data: `gp:prod_del_do:${id}` }], [{ text: '❌ Cancel', callback_data: `gp:prod:${id}` }]],
        action: 'edit', interrupt: true
      });
    }
    if (text.startsWith('gp:prod_del_do:')) {
      const id = text.split(':')[2];
      const res = await runGumroadJSON(ctx, 'products', 'delete', { id });
      if (!res.success) return renderResponse(ctx, { text: `❌ Failed to delete: ${res.error}`, action: 'alert' });
      return renderResponse(ctx, { ...(await getProductsMenu(ctx)), action: 'edit', interrupt: true });
    }

    if (text.startsWith('gp:vc:')) {
      const pid = text.split(':')[2];
      return renderResponse(ctx, { ...(await getVariantCategoriesMenu(ctx, pid)), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:variants:')) {
      const [_, __, pid, cid] = text.split(':');
      return renderResponse(ctx, { ...(await getVariantsListMenu(ctx, pid, cid)), action: 'edit', interrupt: true });
    }

    if (text === 'gp:sales') {
      ctx.session.gpSalesFilter = { email: null, productId: null };
      return renderResponse(ctx, { ...(await getSalesMenu(ctx)), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:prod_sales:')) {
      const productId = text.split(':')[2];
      ctx.session.gpSalesFilter = { email: null, productId: productId };
      return renderResponse(ctx, { ...(await getSalesMenu(ctx)), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:sales_page:')) {
      const pageKey = text.split(':')[2];
      return renderResponse(ctx, { ...(await getSalesMenu(ctx, pageKey)), action: 'edit', interrupt: true });
    }
    if (text === 'gp:sales_search_ask') {
      ctx.session.gpPendingInput = { action: 'search_sales_email' };
      return renderResponse(ctx, { text: '🔍 **Search Sales**\n\nPlease reply with the **Customer Email**.', buttons: [[{ text: '❌ Cancel', callback_data: 'gp:sales' }]], action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:sale:')) return renderResponse(ctx, { ...(await getSaleDetails(ctx, text.split(':')[2])), action: 'edit', interrupt: true });

    if (text.startsWith('gp:sale_refund_ask:')) {
      const sid = text.split(':')[2];
      return renderResponse(ctx, {
        text: '⚠️ **REFUND SALE?**\nThis will refund the customer. This action is irreversible.',
        buttons: [[{ text: '🔥 YES, REFUND', callback_data: `gp:sale_refund_do:${sid}` }], [{ text: '❌ Cancel', callback_data: `gp:sale:${sid}` }]],
        action: 'edit', interrupt: true
      });
    }
    if (text.startsWith('gp:sale_refund_do:')) {
      const id = text.split(':')[2];
      const res = await runGumroadJSON(ctx, 'sales', 'refund', { id });
      if (!res.success) return renderResponse(ctx, { text: `❌ Refund Failed: ${res.error}`, action: 'alert' });
      return renderResponse(ctx, { ...(await getSaleDetails(ctx, id)), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:sale_resend:')) {
      const id = text.split(':')[2];
      const res = await runGumroadJSON(ctx, 'sales', 'resend-receipt', { id });
      if (!res.success) return renderResponse(ctx, { text: `❌ Failed: ${res.error}`, action: 'alert' });
      return renderResponse(ctx, { text: '✅ Receipt Resent', action: 'alert' });
    }
    if (text.startsWith('gp:sale_ship_ask:')) {
      const sid = text.split(':')[3];
      ctx.session.gpPendingInput = { sid: sid, action: 'mark_shipped' };
      return renderResponse(ctx, { text: '🚚 **Mark as Shipped**\n\nPlease reply with the **Tracking URL** or number.', buttons: [[{ text: '❌ Cancel', callback_data: `gp:sale:${sid}` }]], action: 'edit', interrupt: true });
    }

    if (text.startsWith('gp:sub_det:')) {
      const [_, __, subId, saleId] = text.split(':');
      const data = await runGumroadJSON(ctx, 'subscribers', 'details', { id: subId });
      let msg = '';
      if (data.success) {
        const s = data.subscriber;
        msg = `👤 **Subscriber Profile**\nID: \`${s.id}\`\nEmail: ${s.user_email}\nStatus: ${s.status}\nStarted: ${s.created_at}\n\nRecurrence: ${s.recurrence}\nPaid: ${s.charge_occurrence_count}\nEnded: ${s.ended_at || 'Active'}`;
      } else {
        msg = `⚠️ Error: ${data.error}`;
      }
      return renderResponse(ctx, {
        text: msg,
        buttons: [[{ text: '🔙 Back to Sale', callback_data: `gp:sale:${saleId}` }]],
        action: 'edit', interrupt: true
      });
    }

    // --- PAYOUTS ---
    if (text === 'gp:payouts') return renderResponse(ctx, { ...(await getPayoutsMenu(ctx)), action: 'edit', interrupt: true });
    if (text.startsWith('gp:payout_page:')) {
      return renderResponse(ctx, { ...(await getPayoutsMenu(ctx, text.split(':')[2])), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:payout_det:')) {
      return renderResponse(ctx, { ...(await getPayoutDetails(ctx, text.split(':')[2])), action: 'edit', interrupt: true });
    }

    // --- DISCOUNTS ---
    if (text.startsWith('gp:discounts:')) return renderResponse(ctx, { ...(await getDiscountsMenu(ctx, text.split(':')[2])), action: 'edit', interrupt: true });
    if (text.startsWith('gp:disc_det:')) {
      const [_, __, pid, did] = text.split(':');
      return renderResponse(ctx, { ...(await getDiscountDetails(ctx, pid, did)), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:de:')) {
      const [_, __, pid, did] = text.split(':');
      ctx.session.gpPendingInput = { pid: pid, did: did, action: 'disc_edit_name' };
      return renderResponse(ctx, { text: `📝 **Editing Discount**\n\nPlease reply with the new **Code Name**.\n(Type 'skip' to keep current)`, buttons: [[{ text: '❌ Cancel', callback_data: `gp:disc_det:${pid}:${did}` }]], action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:dd:')) {
      const [_, __, pid, did] = text.split(':');
      return renderResponse(ctx, {
        text: '⚠️ **DELETE DISCOUNT?**\nThis will permanently remove this code.',
        buttons: [[{ text: '🔥 YES, DELETE', callback_data: `gp:dc:${pid}:${did}` }], [{ text: '❌ Cancel', callback_data: `gp:disc_det:${pid}:${did}` }]],
        action: 'edit', interrupt: true
      });
    }
    if (text.startsWith('gp:dc:')) {
      const [_, __, pid, did] = text.split(':');
      await runGumroadJSON(ctx, 'discounts', 'delete', { product: pid, id: did });
      return renderResponse(ctx, { ...(await getDiscountsMenu(ctx, pid)), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:disc_ask:')) {
      const pid = text.split(':')[2];
      ctx.session.gpPendingInput = { pid: pid, action: 'disc_name' };
      return renderResponse(ctx, { text: '🎟️ **Create Discount**\n\nPlease reply with the **Code Name**.', buttons: [[{ text: '❌ Cancel', callback_data: `gp:discounts:${pid}` }]], action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:disc_final:')) {
      const state = ctx.session.gpPendingInput;
      if (!state) return renderResponse(ctx, { text: '⚠️ Session expired. Please restart.', buttons: [[{ text: '🔙 Back', callback_data: 'gp:main' }]], action: 'edit' });

      const type = text.split(':')[2];
      const res = await runGumroadJSON(ctx, 'discounts', 'create', {
        product: state.pid,
        name: state.name,
        amount: state.amount,
        type: type,
        limit: 1000
      });
      delete ctx.session.gpPendingInput;
      if (res.success) return renderResponse(ctx, { ...(await getDiscountsMenu(ctx, state.pid)), text: '✅ Discount Created', action: 'edit' });
      else return renderResponse(ctx, { text: `❌ Failed: ${res.error}`, buttons: [[{ text: '🔙 Back', callback_data: `gp:discounts:${state.pid}` }]], action: 'edit' });
    }

    // --- WEBHOOKS ---
    if (text === 'gp:subs') return renderResponse(ctx, { ...(await getSubscriptionsMenu(ctx)), action: 'edit', interrupt: true });
    if (text.startsWith('gp:sub_del_ask:')) {
      const id = text.split(':')[3];
      return renderResponse(ctx, {
        text: '⚠️ **DELETE WEBHOOK?**\nYou will stop receiving automated notifications at this URL.',
        buttons: [[{ text: '🔥 YES, DELETE', callback_data: `gp:sub_del_do:${id}` }], [{ text: '❌ Cancel', callback_data: 'gp:subs' }]],
        action: 'edit', interrupt: true
      });
    }
    if (text.startsWith('gp:sub_del_do:')) {
      const id = text.split(':')[3];
      const res = await runGumroadJSON(ctx, 'subscriptions', 'delete', { id });
      if (!res.success) return renderResponse(ctx, { text: `❌ Failed: ${res.error}`, action: 'alert' });
      return renderResponse(ctx, { ...(await getSubscriptionsMenu(ctx)), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:sub_ask:')) {
      const resource = text.split(':')[2];
      ctx.session.gpPendingInput = { resource, action: 'create_webhook' };
      return renderResponse(ctx, { text: `📡 **Create Webhook [${resource.toUpperCase()}]**\n\nPlease reply with the **Destination URL**.`, buttons: [[{ text: '❌ Cancel', callback_data: 'gp:subs' }]], action: 'edit', interrupt: true });
    }

    // --- ACCOUNT ---
    if (text === 'gp:whoami') {
      const data = await runGumroadJSON(ctx, 'whoami');
      let msg = '';
      if (data.success) {
        msg = `👤 **Account Info**\n- Name: ${data.user.name}\n- Email: ${data.user.email}\n- ID: \`${data.user.id}\`\n- URL: ${data.user.url}\n- Currency: ${data.user.currency_type}`;
      } else {
        msg = `⚠️ Error: ${data.error}`;
      }
      return renderResponse(ctx, {
        text: msg,
        buttons: [
          [{ text: '🌐 Developer GitHub', url: 'https://github.com/abdul-karim-mia' }],
          [{ text: '🔙 Back', callback_data: 'gp:main' }]
        ],
        action: 'edit', interrupt: true
      });
    }

    // --- CUSTOM FIELDS ---
    if (text.startsWith('gp:cf:')) {
      const pid = text.split(':')[2];
      return renderResponse(ctx, { ...(await getCustomFieldsMenu(ctx, pid)), action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:cf_ask:')) {
      const pid = text.split(':')[2];
      ctx.session.gpPendingInput = { pid: pid, action: 'create_field' };
      return renderResponse(ctx, { text: '📝 **Create Custom Field**\n\nPlease reply with the **Field Name**.', buttons: [[{ text: '❌ Cancel', callback_data: `gp:cf:${pid}` }]], action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:cf_del:')) {
      const [_, __, pid, name] = text.split(':');
      await runGumroadJSON(ctx, 'custom-fields', 'delete', { product: pid, name });
      return renderResponse(ctx, { ...(await getCustomFieldsMenu(ctx, pid)), action: 'edit', interrupt: true });
    }

    // --- LICENSES ---
    if (text.startsWith('gp:lic_check:')) {
      const sid = text.split(':')[2];
      const sData = await runGumroadJSON(ctx, 'sales', 'details', { id: sid });
      if (!sData.success) return renderResponse(ctx, { text: '❌ Error.', action: 'edit', interrupt: true });

      const s = sData.sale;
      if (!s.license_key || !s.product_id) return renderResponse(ctx, { text: '❌ No license.', action: 'edit', interrupt: true });

      const key = s.license_key, pid = s.product_id;
      const lData = await runGumroadJSON(ctx, 'licenses', 'verify', { product: pid, key });

      if (!lData.success) return renderResponse(ctx, { text: `❌ Error: ${lData.error}`, action: 'edit', interrupt: true });

      const p = lData.purchase;
      const isDisabled = p.license_disabled === true;

      return renderResponse(ctx, {
        text: `🔑 **License Verification**\nStatus: ${isDisabled ? '🔴 DISABLED' : '🟢 ENABLED'}\nUses: ${lData.uses}\nKey: \`${p.license_key}\`\nEmail: ${p.email}`,
        buttons: [
          [{ text: isDisabled ? '🟢 Enable License' : '🔴 Disable License', callback_data: `gp:lic_toggle:${sid}` }, { text: '📉 Decr. Count', callback_data: `gp:lic_decr:${sid}` }],
          [{ text: '🔄 Rotate Key', callback_data: `gp:lic_rot_ask:${sid}` }],
          [{ text: '🔙 Back to Sale', callback_data: `gp:sale:${sid}` }]
        ],
        action: 'edit', interrupt: true
      });
    }

    if (text.startsWith('gp:lic_toggle:')) {
      const sid = text.split(':')[2];
      const sData = await runGumroadJSON(ctx, 'sales', 'details', { id: sid });
      if (sData.success) {
        const s = sData.sale;
        if (s.license_key && s.product_id) {
          const key = s.license_key, pid = s.product_id;
          // Check current state
          const lData = await runGumroadJSON(ctx, 'licenses', 'verify', { product: pid, key });
          if (lData.success) {
            const action = lData.purchase.license_disabled ? 'enable' : 'disable';
            const res = await runGumroadJSON(ctx, 'licenses', action, { product: pid, key });
            if (res.success) return renderResponse(ctx, { text: `✅ License ${action}d.`, buttons: [[{ text: '🔙 Back', callback_data: `gp:lic_check:${sid}` }]], action: 'edit', interrupt: true });
          }
        }
      }
      return renderResponse(ctx, { text: '❌ Failed to toggle.', action: 'edit', interrupt: true });
    }
    if (text.startsWith('gp:lic_decr:')) {
      const sid = text.split(':')[2];
      const sData = await runGumroadJSON(ctx, 'sales', 'details', { id: sid });
      if (sData.success) {
        const s = sData.sale;
        await runGumroadJSON(ctx, 'licenses', 'decrement', { product: s.product_id, key: s.license_key });
        return renderResponse(ctx, { text: '📉 Usage count decremented.', buttons: [[{ text: '🔙 Back', callback_data: `gp:lic_check:${sid}` }]], action: 'edit', interrupt: true });
      }
    }
    if (text.startsWith('gp:lic_rot_ask:')) {
      const sid = text.split(':')[2];
      return renderResponse(ctx, {
        text: '⚠️ **ROTATE LICENSE KEY?**\nThe current key will be invalidated and a new one generated for the customer.',
        buttons: [[{ text: '🔄 YES, ROTATE', callback_data: `gp:lic_rot_do:${sid}` }], [{ text: '❌ Cancel', callback_data: `gp:lic_check:${sid}` }]],
        action: 'edit', interrupt: true
      });
    }
    if (text.startsWith('gp:lic_rot_do:')) {
      const sid = text.split(':')[2];
      const sData = await runGumroadJSON(ctx, 'sales', 'details', { id: sid });
      if (sData.success) {
        const s = sData.sale;
        await runGumroadJSON(ctx, 'licenses', 'rotate', { product: s.product_id, key: s.license_key });
        return renderResponse(ctx, { text: '🔄 License key rotated successfully.', buttons: [[{ text: '🔙 Back', callback_data: `gp:lic_check:${sid}` }]], action: 'edit', interrupt: true });
      }
    }

    return next();
  }
};

// --- View Generators ---

function getMainMenu() {
  return {
    text: '💎 **Gumroad Pro Dashboard**\n\nWelcome back, Sir. Your digital empire is summarized below. Use the control hub to monitor sales, manage products, and oversee your payouts in real-time.',
    buttons: [
      [{ text: '📦 Products', callback_data: 'gp:products' }, { text: '💸 Sales', callback_data: 'gp:sales' }],
      [{ text: '💰 Payouts', callback_data: 'gp:payouts' }, { text: '📡 Webhooks', callback_data: 'gp:subs' }],
      [{ text: '👤 Account', callback_data: 'gp:whoami' }, { text: '🔄 Refresh Dashboard', callback_data: 'gp:main' }]
    ]
  };
}

async function getProductsMenu(ctx) {
  const data = await runGumroadJSON(ctx, 'products', 'list');
  let buttons = [];

  if (data.success && data.products) {
    buttons = data.products.map(p => {
      const isPublished = p.published === true || p.published === 'true';
      return [{ text: `${isPublished ? '🟢' : '🔴'} ${p.name.substring(0, 40)}`, callback_data: `gp:prod:${p.id}` }];
    });
  } else {
    return { text: `⚠️ Error fetching products: ${data.error || 'Unknown error'}`, buttons: [[{ text: '🔙 Back', callback_data: 'gp:main' }]] };
  }

  buttons.push([{ text: '🔙 Back to Main Menu', callback_data: 'gp:main' }]);
  return {
    text: '📦 **Product Inventory**\n\nSir, here is the complete list of your digital offerings. You can monitor sales volume, verify pricing, or toggle availability for each item.',
    buttons
  };
}

async function getProductDetails(ctx, id) {
  const data = await runGumroadJSON(ctx, 'products', 'details', { id });
  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: 'gp:products' }]] };

  const p = data.product;
  const isPublished = p.published === 'true' || p.published === true;

  const desc = p.description || 'No description.';
  const truncatedDesc = desc.length > 200 ? desc.substring(0, 200) + '...' : desc;

  const details = `
📦 **${p.name}**
ID: \`${p.id}\`
💰 Price: ${p.formatted_price}
📉 Sales: ${p.sales_count}
${isPublished ? '🟢 Published' : '🔴 Unpublished'}
🔗 [Short URL](${p.short_url})

${truncatedDesc}
`.trim();

  return {
    text: `🛠️ **Product Management**\n\nDetailed specifications for the selected asset are listed below.\n\n${details}`,
    buttons: [
      [{ text: isPublished ? '🔴 Unpublish' : '🟢 Publish', callback_data: `gp:prod_toggle:${id}:${isPublished}` }, { text: '🎨 Variants', callback_data: `gp:vc:${id}` }],
      [{ text: '🎟️ Discounts', callback_data: `gp:discounts:${id}` }, { text: '📝 Custom Fields', callback_data: `gp:cf:${id}` }],
      [{ text: '🛒 View Sales', callback_data: `gp:prod_sales:${id}` }, { text: '🗑️ Delete', callback_data: `gp:prod_del_ask:${id}` }],
      [{ text: '🔙 Back to Products', callback_data: 'gp:products' }]
    ]
  }
}

async function getSalesMenu(ctx, pageKey = null) {
  const filter = ctx.session?.gpSalesFilter || { email: null, productId: null };
  const params = {};
  if (filter.email) params.email = filter.email;
  if (filter.productId) params.product_id = filter.productId;
  if (pageKey) params.page = pageKey;

  const data = await runGumroadJSON(ctx, 'sales', 'list', params);
  let title = '💸 **Transaction Ledger**\n\nSir, here are the most recent acquisitions. Select a transaction to view details.';

  if (filter.email) title = `🔎 **Search Results**\n\nDisplaying records matching: \`${filter.email}\``;
  else if (filter.productId) title = `🛒 **Product Sales**\n\nDisplaying transactions for the selected inventory item, Sir.`;

  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: filter.productId ? `gp:prod:${filter.productId}` : 'gp:main' }]] };
  if (!data.sales || data.sales.length === 0) return { text: `🔍 **No Records Found**\n\nI couldn't find any transactions matching your criteria, Sir.`, buttons: [[{ text: '🔙 Back', callback_data: filter.productId ? `gp:prod:${filter.productId}` : 'gp:sales' }]] };

  const buttons = data.sales.map(s => {
    return [{ text: `${s.email} - ${s.product_name.substring(0, 30)}`, callback_data: `gp:sale:${s.id}` }];
  });

  const backTarget = filter.productId ? `gp:prod:${filter.productId}` : 'gp:main';
  const navRow = [{ text: '🔙 Back', callback_data: backTarget }];

  if (data.next_page_key) navRow.push({ text: '➡️ Next', callback_data: `gp:sales_page:${data.next_page_key}` });
  if (pageKey) navRow.push({ text: '🏠 First', callback_data: filter.productId ? `gp:prod_sales:${filter.productId}` : 'gp:sales' });

  buttons.push(navRow);

  return { text: title, buttons };
}

async function getSaleDetails(ctx, id) {
  const data = await runGumroadJSON(ctx, 'sales', 'details', { id });
  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: 'gp:sales' }]] };

  const s = data.sale;
  const buttons = [];

  const row1 = [{ text: '💸 Refund', callback_data: `gp:sale_refund_ask:${id}` }];
  if (s.is_product_physical) {
    row1.push({ text: '🚚 Mark Shipped', callback_data: `gp:sale_ship_ask:${id}` });
  }
  buttons.push(row1);

  const row2 = [{ text: '📩 Resend Receipt', callback_data: `gp:sale_resend:${id}` }];
  if (s.license_key) {
    row2.push({ text: '🔑 Check License', callback_data: `gp:lic_check:${id}` });
  }
  buttons.push(row2);

  if (s.subscription_id) {
    buttons.push([{ text: '👤 Subscriber Info', callback_data: `gp:sub_det:${s.subscription_id}:${id}` }]);
  }

  buttons.push([{ text: '🔙 Back to Sales', callback_data: 'gp:sales' }, { text: '🏠 Main Menu', callback_data: 'gp:main' }]);

  let detailsBuffer = [`📦 **${s.product_name}**`, `💰 Price: ${s.formatted_total_price}`, `📅 ${s.daystamp}`];
  detailsBuffer.push(s.refunded ? '💸 REFUNDED' : (s.partially_refunded ? `💸 PARTIAL REFUND` : '💸 Refunded: No'));
  if (s.disputed) detailsBuffer.push(s.dispute_won ? '✅ DISPUTE WON' : '⚠️ DISPUTED');

  if (s.is_recurring_billing) {
    detailsBuffer.push(`\n🔄 SUB ${s.cancelled ? 'CANCELLED' : (s.ended ? 'ENDED' : 'ACTIVE')}`);
    if (s.subscription_id) detailsBuffer.push(`🆔 Sub ID: \`${s.subscription_id}\``);
  }

  detailsBuffer.push(`\n👤 Customer: \`${s.email}\``);
  if (s.purchase_email && s.purchase_email !== s.email) detailsBuffer.push(`🎁 Purchaser: ${s.purchase_email}`);
  if (s.license_key) detailsBuffer.push(`🔑 License: \`${s.license_key}\``);
  if (s.variants_and_quantity) detailsBuffer.push(`🎨 Variant: ${s.variants_and_quantity}`);

  if (s.is_product_physical) {
    detailsBuffer.push(`🚚 ${s.shipped ? '✅ Shipped' : '📦 Processing'}`);
    if (s.tracking_url) detailsBuffer.push(`📍 Track: ${s.tracking_url}`);
    if (s.street_address) detailsBuffer.push(`🏠 Address: ${s.street_address}, ${s.city}, ${s.zip_code}, ${s.country}`);
  }

  detailsBuffer.push(`\n🆔 ID: \`${s.id}\``);

  return { text: `📜 **Transaction Intelligence**\n\nFull details of the customer purchase are presented below, Sir.\n\n${detailsBuffer.join('\n')}`, buttons };
}

async function getPayoutsMenu(ctx, pageKey = null) {
  const data = await runGumroadJSON(ctx, 'payouts', 'list', { page: pageKey });

  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: 'gp:main' }]] };

  const buttons = (data.payouts || []).slice(0, 10).map(p => {
    const id = p.id || 'upcoming';
    if (id === 'upcoming') return [{ text: `✨ Upcoming: ${p.amount} ${p.currency}`, callback_data: 'noop' }];
    return [{ text: `${p.amount} ${p.currency} - ${p.status}`, callback_data: `gp:payout_det:${id}` }];
  });

  const navRow = [{ text: '🔙 Back', callback_data: 'gp:main' }];
  if (data.next_page_key) navRow.push({ text: '➡️ Next Page', callback_data: `gp:payout_page:${data.next_page_key}` });
  else if (pageKey) navRow.push({ text: '🏠 First Page', callback_data: 'gp:payouts' });
  buttons.push(navRow);

  return { text: '💰 **Revenue & Payout History**\n\nSir, here is the log of funds transferred to your accounts. You can track processed earnings and see upcoming deposits.', buttons };
}

async function getPayoutDetails(ctx, id) {
  const data = await runGumroadJSON(ctx, 'payouts', 'details', { id });
  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: 'gp:payouts' }]] };

  const p = data.payout;
  const details = `
🆔 ID: \`${p.id}\`
💰 Amount: ${p.amount} ${p.currency}
📊 Status: ${p.status}
📅 Created: ${p.created_at}
💸 Processed: ${p.processed_at || 'Pending'}
🏦 Processor: ${p.payment_processor}
`.trim();

  return { text: `💹 **Payout Analytics**\n\nDetailed breakdown of the selected transfer, Sir.\n\n${details}`, buttons: [[{ text: '🔙 Back to Payouts', callback_data: 'gp:payouts' }]] };
}

async function getDiscountsMenu(ctx, pid) {
  const data = await runGumroadJSON(ctx, 'discounts', 'list', { product: pid });
  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: `gp:prod:${pid}` }]] };

  const buttons = (data.offer_codes || []).slice(0, 10).map(o => {
    const val = o.amount_cents ? '$' + (o.amount_cents / 100) : o.percent_off + '%';
    return [{ text: `${o.name} (${val}) [${o.times_used}]`, callback_data: `gp:disc_det:${pid}:${o.id}` }];
  });

  buttons.push([{ text: '➕ Create Discount', callback_data: `gp:disc_ask:${pid}` }]);
  buttons.push([{ text: '🔙 Back to Product', callback_data: `gp:prod:${pid}` }]);
  return { text: `🎟️ **Offer Code Management**\n\nActive coupons for this product are listed below, Sir. You can monitor usage stats or generate new incentives.`, buttons };
}

async function getDiscountDetails(ctx, pid, did) {
  const data = await runGumroadJSON(ctx, 'discounts', 'details', { product: pid, id: did });
  if (!data.success) return { text: `⚠️ Error: ${data.error}`, buttons: [[{ text: '🔙 Back', callback_data: `gp:discounts:${pid}` }]] };

  const o = data.offer_code;
  const val = o.amount_cents ? '$' + (o.amount_cents / 100) : o.percent_off + '%';
  const details = `
🎟️ **${o.name}**
ID: \`${o.id}\`
💰 Amount: ${val}
📊 Usage: ${o.times_used} / ${o.max_purchase_count || '∞'}
🌐 Universal: ${o.universal || 'false'}
`.trim();

  return {
    text: `🎫 **Discount Details**\n\nConfiguration for the selected offer code, Sir.\n\n${details}`,
    buttons: [[{ text: '📝 Edit', callback_data: `gp:de:${pid}:${did}` }, { text: '🗑️ Delete', callback_data: `gp:dd:${pid}:${did}` }], [{ text: '🔙 Back to List', callback_data: `gp:discounts:${pid}` }]]
  };
}

async function getSubscriptionsMenu(ctx) {
  const data = await runGumroadJSON(ctx, 'subscriptions', 'list');
  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: 'gp:main' }]] };

  const buttons = [];
  const subs = data.subscriptions || {};

  for (const [resource, list] of Object.entries(subs)) {
    if (list && list.length > 0) {
      list.forEach(s => {
        buttons.push([
          { text: `📡 ${resource}: ${s.post_url.substring(0, 20)}...`, callback_data: 'noop' },
          { text: '🗑️', callback_data: `gp:sub_del_ask:${s.id}` }
        ]);
      });
    }
  }

  buttons.push([{ text: '➕ Sale', callback_data: 'gp:sub_ask:sale' }, { text: '➕ Refund', callback_data: 'gp:sub_ask:refund' }, { text: '➕ Dispute', callback_data: 'gp:sub_ask:dispute' }]);
  buttons.push([{ text: '➕ Sub. Update', callback_data: 'gp:sub_ask:subscription_updated' }, { text: '➕ Sub. End', callback_data: 'gp:sub_ask:subscription_ended' }]);
  buttons.push([{ text: '➕ Cancel', callback_data: 'gp:sub_ask:cancellation' }]);

  buttons.push([{ text: '🏠 Main Menu', callback_data: 'gp:main' }]);
  return { text: `📡 **Webhook Infrastructure**\n\nSir, manage the automated listeners for your store. These webhooks notify external systems about sales, refunds, and disputes in real-time.`, buttons };
}

async function getVariantCategoriesMenu(ctx, pid) {
  const data = await runGumroadJSON(ctx, 'variant-categories', 'list', { product: pid });
  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: `gp:prod:${pid}` }]] };

  const buttons = (data.variant_categories || []).map(vc => {
    return [{ text: `🎨 ${vc.title}`, callback_data: `gp:variants:${pid}:${vc.id}` }];
  });
  buttons.push([{ text: '🔙 Back to Product', callback_data: `gp:prod:${pid}` }]);
  return { text: `🎨 **Product Customization**\n\nManage the variant categories for this product, Sir. Categories allow customers to choose different options like size or license type.`, buttons };
}

async function getVariantsListMenu(ctx, pid, cid) {
  const data = await runGumroadJSON(ctx, 'variants', 'list', { product: pid, category: cid });
  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: `gp:vc:${pid}` }]] };

  const buttons = (data.variants || []).map(v => {
    return [{ text: `${v.name} (${v.price_difference_cents})`, callback_data: `gp:noop` }];
  });
  buttons.push([{ text: '🔙 Back to Categories', callback_data: `gp:vc:${pid}` }]);
  return { text: `🎭 **Variation Management**\n\nSir, here are the specific options available within this category. You can view price differentials and stock limits here.`, buttons };
}

async function getCustomFieldsMenu(ctx, pid) {
  const data = await runGumroadJSON(ctx, 'custom-fields', 'list', { product: pid });
  if (!data.success) return { text: `⚠️ Error: ${data.error || 'Unknown Error'}`, buttons: [[{ text: '🔙 Back', callback_data: `gp:prod:${pid}` }]] };

  const buttons = (data.custom_fields || []).map(f => {
    return [{ text: `📝 ${f.name} ${f.required ? '(Req)' : ''}`, callback_data: 'noop' }, { text: '🗑️', callback_data: `gp:cf_del:${pid}:${f.name}` }];
  });
  buttons.push([{ text: '➕ Add Custom Field', callback_data: `gp:cf_ask:${pid}` }]);
  buttons.push([{ text: '🔙 Back to Product', callback_data: `gp:prod:${pid}` }]);
  return { text: `📝 **Checkout Fields**\n\nManage the additional information requested from customers during the purchase process, Sir.`, buttons };
}
```

### package.json

```json
{
    "name": "gumroad-pro",
    "version": "1.2.9",
    "description": "Professional Gumroad merchant management with adaptive UI and CLI.",
    "homepage": "https://github.com/abdul-karim-mia/gumroad-pro",
    "main": "handler.js",
    "scripts": {
        "cli": "node scripts/gumroad-pro.js"
    },
    "keywords": [
        "gumroad",
        "merchant",
        "openclaw",
        "skill"
    ],
    "author": {
        "name": "Abdul Karim Mia",
        "url": "https://github.com/abdul-karim-mia"
    },
    "license": "MIT"
}
```

### scripts/gumroad-pro.js

```javascript
#!/usr/bin/env node
const http = require('https');

const token = process.env.GUMROAD_ACCESS_TOKEN || process.env.API_KEY;
if (!token) {
  if (process.argv.includes('--json')) {
    console.log(JSON.stringify({ success: false, error: "Error: GUMROAD_ACCESS_TOKEN or API_KEY environment variable not set.", code: "NO_TOKEN" }));
  } else {
    console.error("Error: GUMROAD_ACCESS_TOKEN or API_KEY environment variable not set.");
  }
  process.exit(1);
}

const args = process.argv.slice(2);
const command = args[0];
const subCommand = args[1];

// --- Helpers ---

const apiRequest = (method, path, data) => {
  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'api.gumroad.com',
      port: 443,
      path: `/v2${path}`,
      method: method,
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    };

    const req = http.request(options, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(body));
        } catch (e) {
          resolve({ success: false, error: "Invalid JSON response", raw: body });
        }
      });
    });

    req.on('error', (e) => reject(e));
    if (data) {
      const postData = new URLSearchParams(data).toString();
      req.write(postData);
    }
    req.end();
  });
};

const parseNamedArgs = () => {
  const result = {};
  for (let i = 0; i < args.length; i++) {
    if (args[i].startsWith('--')) {
      const key = args[i].substring(2);
      const value = args[i + 1];
      // Handle flags (args without values) or next arg is another flag
      if (value && !value.startsWith('--')) {
        result[key] = value;
      } else {
        result[key] = true;
      }
    }
  }
  return result;
};

const outputJSON = (data) => console.log(JSON.stringify(data, null, 2));
const outputError = (msg, data = null, json = false) => {
  if (json) console.log(JSON.stringify({ success: false, error: msg, details: data }));
  else console.error(msg, data || '');
};

// --- Main Logic ---

async function run() {
  const namedArgs = parseNamedArgs();

  try {
    // --- PRODUCTS ---
    if (command === 'products') {
      if (subCommand === 'list') {
        const data = await apiRequest('GET', '/products');
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log("\n📦 Products List:");
          data.products.forEach(p => {
            console.log(`- ${p.name} (ID: ${p.id}) | Price: ${p.formatted_price} | Sales: ${p.sales_count} | Published: ${p.published}`);
          });
        } else {
          outputError("Failed to fetch products:", data, namedArgs.json);
        }
      }
      else if (subCommand === 'details') {
        if (!namedArgs.id) { return outputError("Error: --id required", null, namedArgs.json); }
        const data = await apiRequest('GET', `/products/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          const p = data.product;
          console.log(`\n📦 Product Details:
- Name: ${p.name}
- ID: ${p.id}
- Price: ${p.formatted_price}
- Sales: ${p.sales_count}
- Published: ${p.published}
- URL: ${p.short_url}
- Description: ${p.description || '(none)'}
- Thumbnail: ${p.thumbnail_url || '(none)'}
- Require Shipping: ${p.require_shipping}`);
        } else {
          outputError("Failed to fetch product:", data, namedArgs.json);
        }
      }
      else if (subCommand === 'create') {
        if (!namedArgs.name || !namedArgs.price) {
          outputError("Usage: products create --name \"Name\" --price 1000 [--description \"...\"]", null, namedArgs.json);
          return;
        }
        const data = await apiRequest('POST', '/products', {
          name: namedArgs.name,
          price: namedArgs.price,
          description: namedArgs.description || "",
          url: namedArgs.url,
          taxable: namedArgs.taxable,
          currency: namedArgs.currency || 'usd'
        });
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Created: ${data.product.name} (ID: ${data.product.id})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'update') {
        if (!namedArgs.id) { return outputError("Error: --id required", null, namedArgs.json); }
        const params = {};
        if (namedArgs.name) params.name = namedArgs.name;
        if (namedArgs.price) params.price = namedArgs.price;
        if (namedArgs.description) params.description = namedArgs.description;
        if (namedArgs.url) params.url = namedArgs.url; // custom permalink
        // 'published' field in update is not the right way to toggle status for Gumroad API v2, use enable/disable endpoints

        const data = await apiRequest('PUT', `/products/${namedArgs.id}`, params);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Updated: ${data.product.name}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'delete') {
        if (!namedArgs.id) { return outputError("Error: --id required", null, namedArgs.json); }
        const data = await apiRequest('DELETE', `/products/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Deleted Product (ID: ${namedArgs.id})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'enable') {
        if (!namedArgs.id) { return outputError("Error: --id required", null, namedArgs.json); }
        const data = await apiRequest('PUT', `/products/${namedArgs.id}/enable`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Published: ${data.product.name}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'disable') {
        if (!namedArgs.id) { return outputError("Error: --id required", null, namedArgs.json); }
        const data = await apiRequest('PUT', `/products/${namedArgs.id}/disable`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Unpublished: ${data.product.name}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
    }

    // --- SALES ---
    else if (command === 'sales') {
      if (subCommand === 'list' || !subCommand) {
        let path = '/sales';
        const queryParams = [];
        if (namedArgs.after) queryParams.push(`after=${namedArgs.after}`);
        if (namedArgs.before) queryParams.push(`before=${namedArgs.before}`);
        if (namedArgs.page) queryParams.push(`page_key=${namedArgs.page}`);
        const productId = namedArgs.product_id || namedArgs.product;
        if (productId) queryParams.push(`product_id=${productId}`);
        if (namedArgs.email) queryParams.push(`email=${encodeURIComponent(namedArgs.email)}`);
        if (namedArgs.order_id) queryParams.push(`order_id=${namedArgs.order_id}`);

        if (queryParams.length > 0) path += `?${queryParams.join('&')}`;

        const data = await apiRequest('GET', path);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`\n💸 Sales Report:`);
          data.sales.forEach(s => {
            console.log(`- ${s.product_name} | ${s.formatted_total_price} | ${s.daystamp} | ${s.email} | ID: ${s.id}`);
          });

          if (data.next_page_key) {
            console.log(`🔑 NEXT_PAGE_KEY: ${data.next_page_key}`);
          }
        } else {
          console.error("Failed:", data);
        }
      }
      else if (subCommand === 'details') {
        if (!namedArgs.id) { return outputError("Error: --id required", null, namedArgs.json); }
        const data = await apiRequest('GET', `/sales/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          const s = data.sale;

          // 1. Header
          console.log(`\n📦 ${s.product_name}`);
          console.log(`💰 Price: ${s.formatted_total_price}`);
          console.log(`📅 ${s.daystamp}`);

          // 2. Status Alerts (Always Visible)
          const refundStatus = s.refunded ? '💸 REFUNDED' : (s.partially_refunded ? `💸 PARTIAL REFUND ($${s.amount_refundable_in_currency} refundable)` : '💸 Refunded: No');
          console.log(refundStatus);

          const disputeStatus = s.disputed ? (s.dispute_won ? '✅ DISPUTE WON' : '⚠️ DISPUTED') : '⚖️ Disputed: No';
          console.log(disputeStatus);

          // 3. Subscription Context
          if (s.is_recurring_billing) {
            if (s.cancelled) console.log(`🚫 SUB CANCELLED`);
            else if (s.ended) console.log(`⏹️ SUB ENDED`);
            else console.log(`🔄 SUB ACTIVE`);

            if (s.subscription_duration) console.log(`📅 Frequency: ${s.subscription_duration}`);
            if (s.subscription_id) console.log(`🆔 Subscription ID: ${s.subscription_id}`);
          }

          // 4. Identity
          console.log(`👤 Customer: ${s.email}`);
          if (s.purchase_email && s.purchase_email.toLowerCase() !== s.email.toLowerCase()) {
            console.log(`🎁 Purchaser: ${s.purchase_email}`);
          }

          // 5. Product Details
          if (s.has_variants) {
            const v = s.variants_and_quantity || JSON.stringify(s.variants).replace(/[{"}]/g, '').replace(/:/g, ': ');
            console.log(`🎨 Variant: ${v}`);
          }

          if (s.has_custom_fields && Object.keys(s.custom_fields).length > 0) {
            console.log(`📝 Custom Fields:`);
            for (const [key, val] of Object.entries(s.custom_fields)) {
              console.log(`   • ${key}: ${val}`);
            }
          }

          if (s.license_key) {
            console.log(`🔑 License: ${s.license_key}`);
          }

          // 6. Shipping
          if (s.is_product_physical) {
            const shipStatus = s.shipped ? '✅ Shipped' : '📦 Processing';
            console.log(`🚚 ${shipStatus}`);
            if (s.tracking_url) console.log(`📍 Track: ${s.tracking_url}`);
            if (s.street_address) {
              console.log(`🏠 Address: ${s.full_name}, ${s.street_address}, ${s.city}, ${s.zip_code}, ${s.country}`);
            }
          }

          // 7. Affiliate
          if (s.affiliate) {
            console.log(`🤝 Affiliate: ${s.affiliate.email} (${s.affiliate.amount})`);
          }

          // 8. Meta
          console.log(`🆔 ID: ${s.id}`);
          console.log(`📦 Product ID: ${s.product_id}`);
          console.log(`📦 Physical: ${s.is_product_physical}`);
          if (s.order_id) console.log(`📄 Order #: ${s.order_id}`);

        } else {
          console.error("Failed:", data);
        }
      }
      else if (subCommand === 'refund') {
        if (!namedArgs.id) { return outputError("Error: --id required", null, namedArgs.json); }
        const params = {};
        if (namedArgs.amount) params.amount_cents = namedArgs.amount;

        const data = await apiRequest('PUT', `/sales/${namedArgs.id}/refund`, params);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Refund processed for Sale ID: ${namedArgs.id}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'mark-shipped') {
        if (!namedArgs.id) { return outputError("Error: --id required", null, namedArgs.json); }
        const params = {};
        if (namedArgs.tracking) params.tracking_url = namedArgs.tracking;

        const data = await apiRequest('PUT', `/sales/${namedArgs.id}/mark_as_shipped`, params);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Marked as Shipped: ${data.sale.product_name} (Tracking: ${data.sale.tracking_url || 'None'})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'resend-receipt') {
        if (!namedArgs.id) { return outputError("Error: --id required", null, namedArgs.json); }
        const data = await apiRequest('POST', `/sales/${namedArgs.id}/resend_receipt`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Receipt Resent for Sale ID: ${namedArgs.id}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
    }

    // --- LICENSES ---
    else if (command === 'licenses') {
      if (!namedArgs.product || !namedArgs.key) {
        outputError("Error: --product <id> and --key <license_key> required", null, namedArgs.json);
        return;
      }

      if (subCommand === 'verify') {
        const data = await apiRequest('POST', '/licenses/verify', {
          product_id: namedArgs.product,
          license_key: namedArgs.key,
          increment_uses_count: 'false' // Default to false for checking state
        });

        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          const p = data.purchase;
          const disabled = p.license_disabled ? '🔴 DISABLED' : '🟢 ENABLED';
          console.log(`\n🔑 License Info:
Status: ${disabled}
Uses: ${data.uses}
Key: ${p.license_key}
Email: ${p.email}
Refunded: ${p.refunded}
Subscription: ${p.subscription_cancelled_at ? 'Cancelled' : (p.subscription_failed_at ? 'Failed' : 'Active')}`);
        } else {
          outputError("Failed to verify license:", data, namedArgs.json);
        }
      }
      else if (subCommand === 'enable') {
        const data = await apiRequest('PUT', '/licenses/enable', {
          product_id: namedArgs.product,
          license_key: namedArgs.key
        });
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ License Enabled: ${namedArgs.key}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'decrement') {
        const data = await apiRequest('PUT', '/licenses/decrement_uses_count', {
          product_id: namedArgs.product,
          license_key: namedArgs.key
        });
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`📉 Usage Decremented. New Count: ${data.uses}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'rotate') {
        const data = await apiRequest('PUT', '/licenses/rotate', {
          product_id: namedArgs.product,
          license_key: namedArgs.key
        });
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`🔄 Key Rotated.\nNew Key: ${data.purchase.license_key}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
    }

    // --- DISCOUNTS (OFFER CODES) ---
    else if (command === 'discounts') {
      if (!namedArgs.product) { console.error("Error: --product <id> required"); return; }

      if (subCommand === 'list') {
        const data = await apiRequest('GET', `/products/${namedArgs.product}/offer_codes`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`\n🎟️ Discount Codes (Product: ${namedArgs.product}):`);
          data.offer_codes.forEach(o => {
            console.log(`- ${o.name} (ID: ${o.id}) | Used: ${o.times_used}/${o.max_purchase_count || '∞'} | Val: ${o.amount_cents ? '$' + (o.amount_cents / 100) : o.percent_off + '%'}`);
          });
        } else { outputError("Failed:", data, namedArgs.json); }
      }
      else if (subCommand === 'details') {
        if (!namedArgs.id) { console.error("Error: --id <discount_id> required"); return; }
        const data = await apiRequest('GET', `/products/${namedArgs.product}/offer_codes/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          const o = data.offer_code;
          console.log(`\n🎟️ Discount Details:
- Name: ${o.name}
- ID: ${o.id}
- Amount: ${o.amount_cents ? '$' + (o.amount_cents / 100) : o.percent_off + '%'}
- Usage: ${o.times_used} / ${o.max_purchase_count || '∞'}
- Universal: ${o.universal || 'false'}`);
        } else { outputError("Failed:", data, namedArgs.json); }
      }
      else if (subCommand === 'create') {
        if (!namedArgs.name || !namedArgs.amount) {
          console.error("Usage: discounts create --product <id> --name \"CODE\" --amount <val> --type <cents|percent>");
          return;
        }
        const params = { name: namedArgs.name, max_purchase_count: namedArgs.limit };
        if (namedArgs.type === 'percent') { params.amount_off = namedArgs.amount; params.offer_type = 'percent'; }
        else { params.amount_cents = namedArgs.amount; params.offer_type = 'cents'; }

        const data = await apiRequest('POST', `/products/${namedArgs.product}/offer_codes`, params);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Created: ${data.offer_code.name} (ID: ${data.offer_code.id})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'update') {
        if (!namedArgs.id) { console.error("Error: --id <discount_id> required"); return; }
        const params = {};
        if (namedArgs.name) params.offer_code = namedArgs.name;
        if (namedArgs.limit) params.max_purchase_count = namedArgs.limit;
        if (namedArgs.amount) {
          if (namedArgs.type === 'percent') { params.amount_off = namedArgs.amount; params.offer_type = 'percent'; }
          else { params.amount_cents = namedArgs.amount; params.offer_type = 'cents'; }
        }
        const data = await apiRequest('PUT', `/products/${namedArgs.product}/offer_codes/${namedArgs.id}`, params);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Updated: ${data.offer_code.name}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'delete') {
        if (!namedArgs.id) { console.error("Error: --id <discount_id> required"); return; }
        const data = await apiRequest('DELETE', `/products/${namedArgs.product}/offer_codes/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Deleted Discount (ID: ${namedArgs.id})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
    }

    // --- SUBSCRIBERS ---
    else if (command === 'subscribers') {
      if (subCommand === 'details') {
        if (!namedArgs.id) { console.error("Error: --id <subscriber_id> required"); return; }
        const data = await apiRequest('GET', `/subscribers/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          const s = data.subscriber;
          console.log(`\n👤 Subscriber Details:
- ID: ${s.id}
- Email: ${s.user_email}
- Status: ${s.status}
- Started: ${s.created_at}
- Recurrence: ${s.recurrence}
- Charge Count: ${s.charge_occurrence_count || 0}
- Cancelled At: ${s.cancelled_at || 'Active'}
- Ended At: ${s.ended_at || 'Active'}`);
        } else { outputError("Failed:", data, namedArgs.json); }
      }
      else {
        if (!namedArgs.product) { console.error("Error: --product <id> required"); return; }
        const data = await apiRequest('GET', `/products/${namedArgs.product}/subscribers`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`\n👥 Subscribers (Product: ${namedArgs.product}):`);
          data.subscribers.forEach(s => {
            console.log(`- ${s.user_email} (ID: ${s.id}) | Status: ${s.status} | Paid: ${s.charge_occurrence_count}`);
          });
        } else { outputError("Failed:", data, namedArgs.json); }
      }
    }

    // --- PAYOUTS ---
    else if (command === 'payouts') {
      if (subCommand === 'list' || !subCommand) {
        let path = '/payouts';
        const queryParams = [];
        if (namedArgs.after) queryParams.push(`after=${namedArgs.after}`);
        if (namedArgs.before) queryParams.push(`before=${namedArgs.before}`);
        if (namedArgs.page) queryParams.push(`page_key=${namedArgs.page}`);
        if (namedArgs.upcoming === 'false') queryParams.push(`include_upcoming=false`);

        if (queryParams.length > 0) path += `?${queryParams.join('&')}`;

        const data = await apiRequest('GET', path);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`\n💰 Payouts Report:`);
          data.payouts.forEach(p => {
            const label = p.id ? p.id : "✨ Upcoming";
            console.log(`- ${p.amount} ${p.currency} | ${p.status} | ${p.created_at} | ID: ${label}`);
          });

          if (data.next_page_key) {
            console.log(`🔑 NEXT_PAGE_KEY: ${data.next_page_key}`);
          }
        } else {
          outputError("Failed:", data, namedArgs.json);
        }
      }
      else if (subCommand === 'details') {
        if (!namedArgs.id) { console.error("Error: --id required"); return; }
        const data = await apiRequest('GET', `/payouts/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          const p = data.payout;
          console.log(`\n💰 Payout Details:
- ID: ${p.id}
- Amount: ${p.amount} ${p.currency}
- Status: ${p.status}
- Created: ${p.created_at}
- Processed: ${p.processed_at || 'Pending'}
- Processor: ${p.payment_processor}`);
        } else {
          outputError("Failed:", data, namedArgs.json);
        }
      }
    }

    // --- VARIANT CATEGORIES ---
    else if (command === 'variant-categories') {
      if (!namedArgs.product) { console.error("Error: --product <id> required"); return; }

      if (subCommand === 'list') {
        const data = await apiRequest('GET', `/products/${namedArgs.product}/variant_categories`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`\n🎨 Variant Categories (Product: ${namedArgs.product}):`);
          data.variant_categories.forEach(vc => {
            console.log(`- ${vc.title} (ID: ${vc.id})`);
          });
        } else { outputError("Failed:", data, namedArgs.json); }
      }
      else if (subCommand === 'create') {
        if (!namedArgs.title) { console.error("Error: --title <name> required"); return; }
        const data = await apiRequest('POST', `/products/${namedArgs.product}/variant_categories`, { title: namedArgs.title });
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Created Category: ${data.variant_category.title} (ID: ${data.variant_category.id})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'update') {
        if (!namedArgs.id || !namedArgs.title) { console.error("Error: --id <id> and --title <name> required"); return; }
        const data = await apiRequest('PUT', `/products/${namedArgs.product}/variant_categories/${namedArgs.id}`, { title: namedArgs.title });
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Updated Category: ${data.variant_category.title}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'delete') {
        if (!namedArgs.id) { console.error("Error: --id <id> required"); return; }
        const data = await apiRequest('DELETE', `/products/${namedArgs.product}/variant_categories/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Deleted Category (ID: ${namedArgs.id})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
    }

    // --- VARIANTS ---
    else if (command === 'variants') {
      if (!namedArgs.product) { console.error("Error: --product <id> required"); return; }
      if (!namedArgs.category) { console.error("Error: --category <id> required"); return; }

      if (subCommand === 'list') {
        const data = await apiRequest('GET', `/products/${namedArgs.product}/variant_categories/${namedArgs.category}/variants`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`\n🎨 Variants (Category: ${namedArgs.category}):`);
          data.variants.forEach(v => {
            console.log(`- ${v.name} (ID: ${v.id}) | Price Diff: ${v.price_difference_cents} cents | Max: ${v.max_purchase_count || '∞'}`);
          });
        } else { outputError("Failed:", data, namedArgs.json); }
      }
      else if (subCommand === 'create') {
        if (!namedArgs.name) { console.error("Error: --name <name> required"); return; }
        const params = { name: namedArgs.name };
        if (namedArgs.price) params.price_difference_cents = namedArgs.price;
        if (namedArgs.limit) params.max_purchase_count = namedArgs.limit;

        const data = await apiRequest('POST', `/products/${namedArgs.product}/variant_categories/${namedArgs.category}/variants`, params);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Created Variant: ${data.variant.name} (ID: ${data.variant.id})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'update') {
        if (!namedArgs.id) { console.error("Error: --id <id> required"); return; }
        const params = {};
        if (namedArgs.name) params.name = namedArgs.name;
        if (namedArgs.price) params.price_difference_cents = namedArgs.price;
        if (namedArgs.limit) params.max_purchase_count = namedArgs.limit;

        const data = await apiRequest('PUT', `/products/${namedArgs.product}/variant_categories/${namedArgs.category}/variants/${namedArgs.id}`, params);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Updated Variant: ${data.variant.name}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'delete') {
        if (!namedArgs.id) { console.error("Error: --id <id> required"); return; }
        const data = await apiRequest('DELETE', `/products/${namedArgs.product}/variant_categories/${namedArgs.category}/variants/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Deleted Variant (ID: ${namedArgs.id})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
    }

    // --- CUSTOM FIELDS ---
    else if (command === 'custom-fields') {
      if (!namedArgs.product) { console.error("Error: --product <id> required"); return; }

      if (subCommand === 'list') {
        const data = await apiRequest('GET', `/products/${namedArgs.product}/custom_fields`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`\n📝 Custom Fields (Product: ${namedArgs.product}):`);
          data.custom_fields.forEach(f => {
            console.log(`- ${f.name} | Required: ${f.required}`);
          });
        } else { outputError("Failed:", data, namedArgs.json); }
      }
      else if (subCommand === 'create') {
        if (!namedArgs.name) { console.error("Error: --name <name> required"); return; }
        const params = { name: namedArgs.name, required: namedArgs.required === 'true' };
        const data = await apiRequest('POST', `/products/${namedArgs.product}/custom_fields`, params);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Created Field: ${data.custom_field.name}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'update') {
        if (!namedArgs.name) { console.error("Error: --name <name> required"); return; }
        // API uses field name in URL path
        const encodedName = encodeURIComponent(namedArgs.name);
        const params = { required: namedArgs.required === 'true' };
        const data = await apiRequest('PUT', `/products/${namedArgs.product}/custom_fields/${encodedName}`, params);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Updated Field: ${data.custom_field.name}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'delete') {
        if (!namedArgs.name) { console.error("Error: --name <name> required"); return; }
        const encodedName = encodeURIComponent(namedArgs.name);
        const data = await apiRequest('DELETE', `/products/${namedArgs.product}/custom_fields/${encodedName}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Deleted Field: ${namedArgs.name}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
    }

    else if (command === 'subscriptions') {
      if (subCommand === 'list' || !subCommand) {
        // List all resources if no type is given
        const resources = ['sale', 'refund', 'dispute', 'dispute_won', 'cancellation', 'subscription_updated', 'subscription_ended', 'subscription_restarted'];
        const filter = namedArgs.type ? [namedArgs.type] : resources;

        if (namedArgs.json) {
          const allSubs = {};
          for (const res of filter) {
            const data = await apiRequest('GET', `/resource_subscriptions?resource_name=${res}`);
            if (data.success) allSubs[res] = data.resource_subscriptions;
          }
          return outputJSON({ success: true, subscriptions: allSubs });
        }

        console.log(`\n📡 Webhooks (Resource Subscriptions):`);
        for (const res of filter) {
          const data = await apiRequest('GET', `/resource_subscriptions?resource_name=${res}`);
          if (data.success && data.resource_subscriptions.length > 0) {
            console.log(`\n[${res.toUpperCase()}]`);
            data.resource_subscriptions.forEach(s => console.log(`- ${s.post_url} (ID: ${s.id})`));
          } else if (namedArgs.type) {
            console.log(`\n[${res.toUpperCase()}] - No active subscriptions.`);
          }
        }
      }
      else if (subCommand === 'create') {
        if (!namedArgs.url || !namedArgs.type) {
          console.error("Usage: subscriptions create --url <http://...> --type <sale|refund|...>");
          return;
        }
        const data = await apiRequest('PUT', '/resource_subscriptions', {
          post_url: namedArgs.url,
          resource_name: namedArgs.type
        });
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Subscribed [${data.resource_subscription.resource_name}]: ${data.resource_subscription.post_url}`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
      else if (subCommand === 'delete') {
        if (!namedArgs.id) { console.error("Error: --id <subscription_id> required"); return; }
        const data = await apiRequest('DELETE', `/resource_subscriptions/${namedArgs.id}`);
        if (data.success) {
          if (namedArgs.json) return outputJSON(data);
          console.log(`✅ Deleted Subscription (ID: ${namedArgs.id})`);
        }
        else outputError("Failed:", data, namedArgs.json);
      }
    }

    // --- USER ---
    else if (command === 'user' || command === 'whoami') {
      const data = await apiRequest('GET', '/user');
      if (data.success) {
        if (namedArgs.json) return outputJSON(data);
        console.log(`\n👤 User Info:
- Name: ${data.user.name}
- Email: ${data.user.email}
- ID: ${data.user.id}
- URL: ${data.user.url}
- Currency: ${data.user.currency_type}`);
      } else { outputError("Failed:", data, namedArgs.json); }
    }

    else {
      console.log(`
Usage: gumroad-pro <command> [subcommand] [flags]

Commands:
  products
    list
    details --id <id>
    create --name "X" --price 100
    update --id <id> [--name "X"] [--price 100] [--published true|false]
    delete --id <id>
    enable --id <id>
    disable --id <id>
    
  sales
    list [--after YYYY-MM-DD]
    details --id <id>
    refund --id <id>
    
  discounts
    list --product <pid>
    create --product <pid> --name "CODE" --amount 500 --type cents|percent
    update --product <pid> --id <did> ...
    delete --product <pid> --id <did>
    
  subscribers
    list --product <pid>
    
  user
`);
    }

  } catch (err) {
    outputError("System Error:", err.message, namedArgs.json);
  }
}

run();
```

