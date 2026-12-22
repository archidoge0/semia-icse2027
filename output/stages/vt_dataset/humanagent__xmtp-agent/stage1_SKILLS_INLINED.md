---
name: xmtp-agents
description: >
  Building and extending XMTP agents with the Agent SDK.
  Use when: (1) creating or configuring an XMTP agent, (2) implementing agent features (commands, attachments, reactions, groups, transactions, inline actions, or domain resolution).
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP agents

Build event-driven messaging agents on the XMTP network. This skill is the entry point; use the sub-skills below for specific features.

## When to apply

- Starting or configuring a new XMTP agent
- Adding behavior: commands, attachments, reactions, groups, payments, inline actions, or address/domain resolution

## Sub-skills

| Sub-skill | Use when |
|-----------|----------|
| **building-agents** | Setup, env vars, text/lifecycle events, middleware |
| **handling-commands** | Slash commands, validators, message filters, type guards |
| **handling-attachments** | Send/receive files, remote attachments, upload storage |
| **sending-reactions** | Send or receive reactions, thinking/reply patterns |
| **managing-groups** | Create groups, add members, roles, welcome-on-install |
| **handling-transactions** | USDC transfers, balance checks, transaction references |
| **creating-inline-actions** | Inline actions, confirmation/selection helpers, config menus |
| **resolving-domains** | Resolve addresses, Farcaster profiles, extract mentions |

## How to use

1. Pick the sub-skill that matches the task (e.g. slash commands → `handling-commands`).
2. Read that sub-skill’s `SKILL.md` and its `rules/` for step-by-step guidance.
3. For SDK or API details, use the xmtp-docs skill (index + specific page fetch).

## Quick start

Install the Agent SDK, create an agent from env, handle text, then start:

```bash
npm install @xmtp/agent-sdk
```

Create the agent and handle messages using patterns from **building-agents** (setup, events, middleware). For commands, attachments, reactions, groups, transactions, inline actions, or resolution, use the corresponding sub-skill above.

## [Additional Markdown]

### building-agents/SKILL.md

---
name: building-agents
description: Core XMTP Agent SDK setup and patterns. Use when creating new agents, handling messages, setting up middleware, or configuring environment variables. Triggers on agent setup, XMTP configuration, message handling, or middleware implementation.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP agent basics

Build event-driven, middleware-powered messaging agents on the XMTP network using the `@xmtp/agent-sdk`.

## When to apply

Reference these guidelines when:
- Creating a new XMTP agent
- Setting up environment variables
- Handling text messages and events
- Implementing middleware
- Using filters and context helpers

## Rule categories by priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | Setup | CRITICAL | `setup-` |
| 2 | Events | HIGH | `events-` |
| 3 | Middleware | MEDIUM | `middleware-` |
| 4 | Filters | MEDIUM | `filters-` |

## Quick reference

### Setup (CRITICAL)
- `setup-environment` - Configure environment variables for agent
- `setup-from-env` - Create agent using Agent.createFromEnv()
- `setup-manual` - Manual agent creation with signer

### Events (HIGH)
- `events-text` - Handle text messages
- `events-lifecycle` - Handle start/stop events
- `events-conversation` - Handle new DM and group conversations
- `events-message-types` - Handle different message types (reaction, reply, attachment)

### Middleware (MEDIUM)
- `middleware-basics` - Create and register middleware
- `middleware-error-handling` - Handle errors in middleware chain
- `middleware-command-router` - Use CommandRouter for slash commands

### Filters (MEDIUM)
- `filters-message-types` - Filter by message type
- `filters-sender` - Filter out self-messages

## Installation

```bash
npm install @xmtp/agent-sdk
# or
yarn add @xmtp/agent-sdk
```

## Quick start

```typescript
import { Agent } from "@xmtp/agent-sdk";
import { getTestUrl } from "@xmtp/agent-sdk/debug";

// Create agent using environment variables
const agent = await Agent.createFromEnv();

// Handle text messages
agent.on("text", async (ctx) => {
  await ctx.conversation.sendText("Hello from my XMTP Agent!");
});

// Log when ready
agent.on("start", () => {
  console.log(`Agent online: ${getTestUrl(agent.client)}`);
});

await agent.start();
```

## Environment variables

| Variable | Purpose | Example |
|----------|---------|---------|
| `XMTP_WALLET_KEY` | Private key for wallet | `0x1234...abcd` |
| `XMTP_DB_ENCRYPTION_KEY` | Database encryption key | `0xabcd...1234` |
| `XMTP_ENV` | Network environment | `dev` or `production` |
| `XMTP_DB_DIRECTORY` | Database directory | `./data` |

## How to use

Read individual rule files for detailed explanations:

```
rules/setup-environment.md
rules/events-text.md
rules/middleware-basics.md
```


### building-agents/rules/events-lifecycle.md

---
title: Handle lifecycle events
impact: HIGH
tags: events, start, stop, lifecycle
---

## Handle lifecycle events

Use lifecycle events to run code when the agent starts or stops.

**Start event:**

```typescript
import { getTestUrl } from "@xmtp/agent-sdk/debug";

agent.on("start", () => {
  console.log(`Agent address: ${agent.address}`);
  console.log(`Test URL: ${getTestUrl(agent.client)}`);
  console.log("Agent started. Waiting for messages...");
});

await agent.start();
```

**Stop event:**

```typescript
agent.on("stop", () => {
  console.log("Agent stopped");
});
```

**Unhandled errors:**

```typescript
agent.on("unhandledError", (error) => {
  console.error("Agent error:", error);
});
```

**Unknown message types:**

```typescript
agent.on("unknownMessage", (ctx) => {
  console.warn("Unknown message type:", ctx.message.contentType);
});
```

### building-agents/rules/events-text.md

---
title: Handle text messages
impact: HIGH
tags: events, text, messages
---

## Handle text messages

Use the `text` event to handle incoming text messages.

**Basic text handler:**

```typescript
agent.on("text", async (ctx) => {
  console.log(`Received: ${ctx.message.content}`);
  await ctx.conversation.sendText("Hello!");
});
```

**Access message context:**

```typescript
agent.on("text", async (ctx) => {
  // Message content
  const text = ctx.message.content;
  
  // Sender information
  const senderInboxId = ctx.message.senderInboxId;
  const senderAddress = await ctx.getSenderAddress();
  
  // Conversation helpers
  await ctx.conversation.sendText("Response");
  await ctx.conversation.sendMarkdown("**Bold** response");
});
```

**Important:** The `message` event fires for every message type. Always use specific events like `text`, `reaction`, `reply` when possible to avoid infinite loops.

### building-agents/rules/middleware-basics.md

---
title: Create and use middleware
impact: MEDIUM
tags: middleware, agent, flow control
---

## Create and use middleware

Middleware lets you intercept and process messages before they reach event handlers.

**Basic middleware:**

```typescript
import { Agent, AgentMiddleware, filter } from "@xmtp/agent-sdk";

const onlyText: AgentMiddleware = async (ctx, next) => {
  if (filter.isText(ctx.message)) {
    // Continue to next middleware
    await next();
  }
  // Break middleware chain (return without calling next)
  return;
};

agent.use(onlyText);
```

**Middleware flow control:**

1. `await next()` - Continue to next middleware
2. `return` - Stop the chain, prevent events from firing
3. `throw` - Trigger error-handling middleware

**Multiple middleware:**

```typescript
// Register one at a time
agent.use(middleware1);
agent.use(middleware2);

// Or as an array (executed in order)
agent.use([middleware1, middleware2, middleware3]);
```

**Error-handling middleware:**

```typescript
import { AgentErrorMiddleware } from "@xmtp/agent-sdk";

const errorHandler: AgentErrorMiddleware = async (error, ctx, next) => {
  if (error instanceof Error) {
    await next(`Handled: ${error.message}`);
  } else {
    await next(error);
  }
};

agent.errors.use(errorHandler);
```

### building-agents/rules/middleware-command-router.md

---
title: Use CommandRouter for slash commands
impact: MEDIUM
tags: middleware, commands, router
---

## Use CommandRouter for slash commands

The `CommandRouter` middleware makes it easy to handle slash commands.

**Incorrect (manual command parsing):**

```typescript
agent.on("text", async (ctx) => {
  if (ctx.message.content.startsWith("/balance")) {
    // Business logic
  } else if (ctx.message.content.startsWith("/help")) {
    // Help logic
  }
});
```

**Correct (use CommandRouter):**

```typescript
import { CommandRouter } from "@xmtp/agent-sdk/middleware";

const router = new CommandRouter();

router.command("/balance", async (ctx) => {
  await ctx.conversation.sendText("Your balance is: 100 USDC");
});

router.command("/help", async (ctx) => {
  await ctx.conversation.sendText("Available commands: /balance, /help");
});

// Default handler for non-command messages
router.default(async (ctx) => {
  const commands = router.commandList;
  await ctx.conversation.sendText(`Unknown command. Try: ${commands.join(", ")}`);
});

// Apply middleware
agent.use(router.middleware());
```

**Access command list:**

```typescript
const commands = router.commandList; // ["/balance", "/help"]
```

### building-agents/rules/setup-environment.md

---
title: Configure environment variables
impact: CRITICAL
tags: setup, environment, configuration
---

## Configure environment variables

Set up the required environment variables for your XMTP agent.

**Required variables:**

```bash
# Network: local, dev, or production
XMTP_ENV=dev

# Private keys (generate with yarn gen:keys)
XMTP_WALLET_KEY=0x1234...abcd
XMTP_DB_ENCRYPTION_KEY=0xabcd...1234
```

**Optional variables:**

```bash
# Database directory (defaults to current working directory)
XMTP_DB_DIRECTORY=./data

# Debug mode
XMTP_FORCE_DEBUG=true
XMTP_FORCE_DEBUG_LEVEL=debug # debug, info, warn, error
```

**Generate keys:**

```bash
yarn gen:keys
```

> Warning: Running `yarn gen:keys` will append keys to your existing `.env` file.

### building-agents/rules/setup-from-env.md

---
title: Create agent using environment variables
impact: CRITICAL
tags: setup, agent, createFromEnv
---

## Create agent using environment variables

Use `Agent.createFromEnv()` to automatically load configuration from environment variables.

**Incorrect (manual configuration every time):**

```typescript
import { Agent, createSigner, createUser, validHex } from "@xmtp/agent-sdk";

const agent = await Agent.create(
  createSigner(createUser(validHex(process.env.XMTP_WALLET_KEY))),
  {
    env: process.env.XMTP_ENV as "local" | "dev" | "production",
    dbPath: process.env.XMTP_DB_DIRECTORY,
  }
);
```

**Correct (use createFromEnv):**

```typescript
import { Agent } from "@xmtp/agent-sdk";

// Load .env file
process.loadEnvFile(".env");

// Create agent using environment variables
const agent = await Agent.createFromEnv();
```

The SDK automatically reads:
- `XMTP_WALLET_KEY` - Private key for the wallet
- `XMTP_DB_ENCRYPTION_KEY` - Encryption key for local database
- `XMTP_ENV` - Network environment (local, dev, production)
- `XMTP_DB_DIRECTORY` - Optional database directory

### creating-inline-actions/SKILL.md

---
name: creating-inline-actions
description: Interactive button-based UI for XMTP agents following XIP-67. Use when creating menus, confirmation dialogs, selection options, or any button-based interaction. Triggers on inline actions, buttons, menus, or ActionBuilder.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP inline actions

Interactive button-based UI for XMTP agents following the XIP-67 specification. Users can tap buttons instead of typing commands.

## When to apply

Reference these guidelines when:
- Creating interactive button menus
- Building confirmation dialogs
- Implementing selection options
- Setting up multi-menu navigation
- Handling action callbacks

## Rule categories by priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | ActionBuilder | CRITICAL | `builder-` |
| 2 | Helpers | HIGH | `helpers-` |
| 3 | App Config | MEDIUM | `config-` |
| 4 | Validators | MEDIUM | `validators-` |

## Quick reference

### ActionBuilder (CRITICAL)
- `builder-create` - Create action menus with ActionBuilder
- `builder-send` - Send actions to conversation

### Helpers (HIGH)
- `helpers-confirmation` - Send confirmation dialogs
- `helpers-selection` - Send selection menus
- `helpers-navigation` - Show navigation options

### App Config (MEDIUM)
- `config-menus` - Configure multi-menu applications
- `config-initialize` - Initialize app from config

### Validators (MEDIUM)
- `validators-inbox-id` - Validate inbox ID format
- `validators-ethereum-address` - Validate Ethereum address

## Quick start

```typescript
// 1. Add middleware to handle intent messages
agent.use(inlineActionsMiddleware);

// 2. Register action handlers
registerAction("my-action", async (ctx) => {
  await ctx.conversation.sendText("Action executed!");
});

// 3. Send interactive buttons
await ActionBuilder.create("my-menu", "Choose an option:")
  .add("my-action", "Click Me")
  .add("other-action", "Cancel")
  .send(ctx);
```

## Implementation snippets

**Action registry and handler:**

```typescript
import type { AgentMiddleware, MessageContext } from "@xmtp/agent-sdk";
import type { Intent } from "@xmtp/node-sdk";

type ActionHandler = (ctx: MessageContext) => Promise<void>;
const actionHandlers = new Map<string, ActionHandler>();

const registerAction = (id: string, handler: ActionHandler) => {
  actionHandlers.set(id, handler);
};
```

**Inline actions middleware:**

```typescript
const inlineActionsMiddleware: AgentMiddleware = async (ctx, next) => {
  if (ctx.message.contentType?.typeId === "intent") {
    const intent = ctx.message.content as Intent;
    const handler = actionHandlers.get(intent.actionId);
    if (handler) await handler(ctx);
    else await ctx.conversation.sendText(`Unknown action: ${intent.actionId}`);
    return;
  }
  await next();
};
```

**ActionBuilder class:**

```typescript
import { ActionStyle } from "@xmtp/node-sdk";

class ActionBuilder {
  private actions: { id: string; label: string; style?: ActionStyle }[] = [];
  constructor(private id: string, private description: string) {}
  
  static create(id: string, description: string) {
    return new ActionBuilder(id, description);
  }
  
  add(id: string, label: string, style?: ActionStyle) {
    this.actions.push({ id, label, style });
    return this;
  }
  
  async send(ctx: MessageContext) {
    await ctx.conversation.sendActions({
      id: this.id,
      description: this.description,
      actions: this.actions,
    });
  }
}
```

**Confirmation helper:**

```typescript
const sendConfirmation = async (
  ctx: MessageContext, message: string,
  onYes: ActionHandler, onNo?: ActionHandler
) => {
  const ts = Date.now();
  registerAction(`yes-${ts}`, onYes);
  registerAction(`no-${ts}`, onNo || (async (c) => c.conversation.sendText("Cancelled")));
  await ActionBuilder.create(`confirm-${ts}`, message)
    .add(`yes-${ts}`, "Yes").add(`no-${ts}`, "No", ActionStyle.Danger).send(ctx);
};
```

## How to use

Read individual rule files for detailed explanations:

```
rules/builder-create.md
rules/helpers-confirmation.md
rules/config-menus.md
```


### creating-inline-actions/rules/builder-create.md

---
title: Create action menus with ActionBuilder
impact: CRITICAL
tags: inline-actions, buttons, menus
---

## Create action menus with ActionBuilder

Use `ActionBuilder` to create interactive button menus.

**Basic menu:**

```typescript
import { ActionBuilder } from "../../utils/inline-actions";

await ActionBuilder.create("menu-id", "Choose an option:")
  .add("action-1", "Option 1")
  .add("action-2", "Option 2")
  .add("action-3", "Cancel")
  .send(ctx);
```

**With button styles:**

```typescript
import { ActionBuilder, ActionStyle } from "../../utils/inline-actions";

await ActionBuilder.create("confirm-delete", "Delete this item?")
  .add("confirm-yes", "Yes, Delete", ActionStyle.Danger)
  .add("confirm-no", "Cancel")
  .send(ctx);
```

**Register handlers:**

```typescript
import { registerAction } from "../../utils/inline-actions";

registerAction("action-1", async (ctx) => {
  await ctx.conversation.sendText("You selected Option 1!");
});

registerAction("action-2", async (ctx) => {
  await ctx.conversation.sendText("You selected Option 2!");
});
```

**Important:** Always register action handlers before sending menus, or handle unknown actions gracefully.

### creating-inline-actions/rules/config-menus.md

---
title: Configure multi-menu applications
impact: MEDIUM
tags: inline-actions, config, menus, navigation
---

## Configure multi-menu applications

Use `AppConfig` for complex bots with multiple menus.

**Define app configuration:**

```typescript
import { AppConfig, initializeAppFromConfig, showMenu } from "../../utils/inline-actions";

const config: AppConfig = {
  name: "My Bot",
  menus: {
    "main-menu": {
      id: "main-menu",
      title: "Main Menu",
      actions: [
        { id: "products-menu", label: "🛍️ Browse Products" },
        { id: "cart-menu", label: "🛒 View Cart" },
        { id: "help", label: "❓ Help", handler: helpHandler },
      ],
    },
    "products-menu": {
      id: "products-menu",
      title: "Products",
      actions: [
        { id: "buy-item-1", label: "Item 1 - $10", handler: buyItem1 },
        { id: "buy-item-2", label: "Item 2 - $20", handler: buyItem2 },
        { id: "main-menu", label: "⬅️ Back" },
      ],
    },
  },
  options: {
    autoShowMenuAfterAction: true,
    defaultNavigationMessage: "What would you like to do next?",
  },
};

// Initialize the app
initializeAppFromConfig(config);
```

**Show a menu:**

```typescript
agent.on("text", async (ctx) => {
  const text = ctx.message.content.toLowerCase();
  if (text === "menu" || text === "hi") {
    await showMenu(ctx, config, "main-menu");
  }
});
```

**Auto-navigation:**

Actions without handlers that match menu IDs automatically navigate to that menu.

### creating-inline-actions/rules/helpers-confirmation.md

---
title: Send confirmation dialogs
impact: HIGH
tags: inline-actions, confirmation, dialogs
---

## Send confirmation dialogs

Use `sendConfirmation` for yes/no dialogs.

**Basic confirmation:**

```typescript
import { sendConfirmation } from "../../utils/inline-actions";

await sendConfirmation(
  ctx,
  "Delete this item?",
  async (ctx) => {
    // User clicked Yes
    await ctx.conversation.sendText("Item deleted!");
  },
  async (ctx) => {
    // User clicked No (optional)
    await ctx.conversation.sendText("Cancelled");
  }
);
```

**Without cancel handler:**

```typescript
// Default cancel handler sends "❌ Cancelled"
await sendConfirmation(
  ctx,
  "Proceed with action?",
  async (ctx) => {
    await ctx.conversation.sendText("Proceeding...");
  }
);
```

**How it works:**

The helper automatically:
1. Creates unique action IDs with timestamps
2. Registers handlers for yes/no buttons
3. Styles the "No" button as danger

### creating-inline-actions/rules/helpers-selection.md

---
title: Send selection menus
impact: HIGH
tags: inline-actions, selection, menus
---

## Send selection menus

Use `sendSelection` for multi-option menus with handlers.

**Basic selection:**

```typescript
import { sendSelection } from "../../utils/inline-actions";

await sendSelection(ctx, "Pick a color:", [
  {
    id: "red",
    label: "🔴 Red",
    handler: async (ctx) => {
      await ctx.conversation.sendText("You picked red!");
    },
  },
  {
    id: "blue",
    label: "🔵 Blue",
    handler: async (ctx) => {
      await ctx.conversation.sendText("You picked blue!");
    },
  },
  {
    id: "green",
    label: "🟢 Green",
    handler: async (ctx) => {
      await ctx.conversation.sendText("You picked green!");
    },
  },
]);
```

**With custom styles:**

```typescript
import { sendSelection, ActionStyle } from "../../utils/inline-actions";

await sendSelection(ctx, "Choose action:", [
  {
    id: "save",
    label: "💾 Save",
    handler: saveHandler,
  },
  {
    id: "delete",
    label: "🗑️ Delete",
    style: ActionStyle.Danger,
    handler: deleteHandler,
  },
]);
```

### handling-attachments/SKILL.md

---
name: handling-attachments
description: File attachment handling for XMTP agents. Use when sending or receiving images, files, or any encrypted remote attachments. Triggers on file upload, image sending, or remote attachment handling.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP attachments

Handle file attachments using encrypted remote attachments. Files are encrypted locally, uploaded to your storage provider, and sent as a remote attachment message.

## When to apply

Reference these guidelines when:
- Sending files or images from an agent
- Receiving and downloading attachments
- Implementing custom upload storage
- Working with encrypted file transfers

## Rule categories by priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | Send | CRITICAL | `send-` |
| 2 | Receive | CRITICAL | `receive-` |
| 3 | Upload | HIGH | `upload-` |

## Quick reference

### Send (CRITICAL)
- `send-remote-attachment` - Send encrypted file attachments

### Receive (CRITICAL)
- `receive-attachment` - Download and decrypt attachments

### Upload (HIGH)
- `upload-callback` - Implement custom upload storage (Pinata, S3, etc.)

## Quick start

```typescript
import { type AttachmentUploadCallback } from "@xmtp/agent-sdk/util";

// Send an attachment
const file = new File(["Hello, World!"], "hello.txt", { type: "text/plain" });
await ctx.conversation.sendRemoteAttachment(file, uploadCallback);

// Receive an attachment
agent.on("attachment", async (ctx) => {
  const attachment = await downloadRemoteAttachment(ctx.message.content, agent);
  console.log(`Received: ${attachment.filename}`);
});
```

## How to use

Read individual rule files for detailed explanations:

```
rules/send-remote-attachment.md
rules/receive-attachment.md
rules/upload-callback.md
```


### handling-attachments/rules/receive-attachment.md

---
title: Download and decrypt attachments
impact: CRITICAL
tags: attachments, download, decrypt, receive
---

## Download and decrypt attachments

Use the `attachment` event and `downloadRemoteAttachment` to receive files.

**Basic receiver:**

```typescript
import { downloadRemoteAttachment } from "@xmtp/agent-sdk/util";

agent.on("attachment", async (ctx) => {
  const attachment = await downloadRemoteAttachment(
    ctx.message.content,
    agent
  );
  
  console.log(`Filename: ${attachment.filename}`);
  console.log(`MIME type: ${attachment.mimeType}`);
  console.log(`Size: ${attachment.data.byteLength} bytes`);
});
```

**Save to disk:**

```typescript
import fs from "fs";

agent.on("attachment", async (ctx) => {
  const attachment = await downloadRemoteAttachment(
    ctx.message.content,
    agent
  );
  
  fs.writeFileSync(`./downloads/${attachment.filename}`, attachment.data);
  await ctx.conversation.sendText(`Saved: ${attachment.filename}`);
});
```

**How it works:**

1. The SDK receives the remote attachment message
2. `downloadRemoteAttachment` fetches the encrypted file from the URL
3. The file is decrypted using the keys in the message
4. You receive the decrypted file content

### handling-attachments/rules/send-remote-attachment.md

---
title: Send encrypted file attachments
impact: CRITICAL
tags: attachments, files, encryption, send
---

## Send encrypted file attachments

Use `sendRemoteAttachment` to send encrypted files.

**Basic usage:**

```typescript
import { type AttachmentUploadCallback } from "@xmtp/agent-sdk/util";

agent.on("text", async (ctx) => {
  if (ctx.message.content === "/send-file") {
    // Create a File object
    const file = new File(["Hello, World!"], "hello.txt", {
      type: "text/plain",
    });

    // Send the encrypted remote attachment
    await ctx.conversation.sendRemoteAttachment(file, uploadCallback);
  }
});
```

**Send an image:**

```typescript
import fs from "fs";

const imageBuffer = fs.readFileSync("./image.png");
const file = new File([imageBuffer], "image.png", { type: "image/png" });

await ctx.conversation.sendRemoteAttachment(file, uploadCallback);
```

**How it works:**

1. The SDK encrypts the file locally
2. Your upload callback uploads the encrypted data
3. The SDK sends a message with the URL and decryption keys
4. Recipients can download and decrypt the file

### handling-attachments/rules/upload-callback.md

---
title: Implement custom upload storage
impact: HIGH
tags: attachments, upload, storage, pinata
---

## Implement custom upload storage

Create an upload callback to store encrypted files on your storage provider.

**Pinata example:**

```typescript
import { type AttachmentUploadCallback } from "@xmtp/agent-sdk/util";
import { PinataSDK } from "pinata";

const uploadCallback: AttachmentUploadCallback = async (attachment) => {
  const pinata = new PinataSDK({
    pinataJwt: process.env.PINATA_JWT,
    pinataGateway: process.env.PINATA_GATEWAY,
  });

  // Create blob from encrypted payload
  const mimeType = "application/octet-stream";
  const encryptedBlob = new Blob(
    [Buffer.from(attachment.content.payload)],
    { type: mimeType }
  );
  
  const encryptedFile = new File([encryptedBlob], attachment.filename, {
    type: mimeType,
  });

  // Upload to Pinata
  const upload = await pinata.upload.public.file(encryptedFile);

  // Return the public URL
  return pinata.gateways.public.convert(`${upload.cid}`);
};
```

**S3 example pattern:**

```typescript
const uploadCallback: AttachmentUploadCallback = async (attachment) => {
  const s3 = new S3Client({ region: "us-east-1" });
  
  const key = `attachments/${Date.now()}-${attachment.filename}`;
  
  await s3.send(new PutObjectCommand({
    Bucket: process.env.S3_BUCKET,
    Key: key,
    Body: Buffer.from(attachment.content.payload),
    ContentType: "application/octet-stream",
  }));

  return `https://${process.env.S3_BUCKET}.s3.amazonaws.com/${key}`;
};
```

**Required environment variables (Pinata):**

```bash
PINATA_JWT=your_jwt_token
PINATA_GATEWAY=your_gateway_url
```

### handling-commands/SKILL.md

---
name: handling-commands
description: Patterns for handling commands, validating input, and filtering messages in XMTP agents. Use when implementing slash commands, validators, or message filters. Triggers on command handling, input validation, or type guards.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP commands and validation

Best practices for handling commands, validating input, and filtering messages.

## When to apply

Reference these guidelines when:
- Implementing slash commands
- Validating hex strings and addresses
- Filtering message types
- Using type guards instead of type assertions

## Rule categories by priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | Validators | CRITICAL | `validators-` |
| 2 | Filters | HIGH | `filters-` |
| 3 | Type Guards | HIGH | `guards-` |

## Quick reference

### Validators (CRITICAL)
- `validators-hex` - Use validHex() for hex string validation
- `validators-address` - Validate Ethereum addresses

### Filters (HIGH)
- `filters-message-types` - Filter by message type
- `filters-sender` - Filter out self-messages
- `filters-content` - Check for defined content

### Type Guards (HIGH)
- `guards-codec` - Use usesCodec() instead of type assertions
- `guards-content-type` - Use filter helpers for type safety

## How to use

Read individual rule files for detailed explanations:

```
rules/validators-hex.md
rules/filters-message-types.md
rules/guards-codec.md
```


### handling-commands/rules/filters-message-types.md

---
title: Filter by message type
impact: HIGH
tags: filters, message types, type safety
---

## Filter by message type

Use built-in filters to check message types instead of manual type checking.

**Available filters:**

```typescript
import { filter } from "@xmtp/agent-sdk";

// Check message types
filter.isText(ctx.message)
filter.isReaction(ctx.message)
filter.isReply(ctx.message)
filter.isAttachment(ctx.message)

// Check content
filter.hasDefinedContent(ctx.message)

// Check sender
filter.fromSelf(ctx.message, ctx.client)
```

**Example usage:**

```typescript
import { filter } from "@xmtp/agent-sdk";

agent.on("message", async (ctx) => {
  // Filter for specific message types to prevent infinite loops
  if (
    filter.hasDefinedContent(ctx.message) &&
    !filter.fromSelf(ctx.message, ctx.client) &&
    filter.isText(ctx.message)
  ) {
    await ctx.conversation.sendText("Valid text message received");
  }
});
```

**Short import alias:**

```typescript
import { f } from "@xmtp/agent-sdk";

if (f.isText(ctx.message)) {
  // Handle text message
}
```

### handling-commands/rules/guards-codec.md

---
title: Use usesCodec for type-safe content handling
impact: HIGH
tags: type guards, codec, type safety
---

## Use usesCodec for type-safe content handling

Use `usesCodec()` type guard instead of type assertions when checking message content types.

**Incorrect (type assertion):**

```typescript
const mw: AgentMiddleware = async (ctx, next) => {
  // Bad: Using type assertions for content types
  const transactionRef = ctx.message.content as TransactionReference;
};
```

**Correct (use usesCodec):**

```typescript
import { TransactionReferenceCodec } from "@xmtp/content-type-transaction-reference";

const mw: AgentMiddleware = async (ctx, next) => {
  // Good: Using the usesCodec type guard
  if (ctx.usesCodec(TransactionReferenceCodec)) {
    // TypeScript now knows ctx.message.content is TransactionReference
    const transactionRef = ctx.message.content;
    console.log(transactionRef.networkId);
  }
};
```

**Why this matters:**

- Type assertions bypass runtime checks
- `usesCodec()` validates the content type at runtime
- TypeScript automatically narrows the type after the check

### handling-commands/rules/validators-hex.md

---
title: Use validHex for hex string validation
impact: CRITICAL
tags: validators, hex, type safety
---

## Use validHex for hex string validation

Use the `validHex` validator instead of type assertions to maintain runtime safety.

**Incorrect (type assertion):**

```typescript
// Bad: Using type assertions for hexadecimal strings
usdcHandler.getUSDCBalance(agentAddress as `0x${string}`);
```

**Correct (use validHex):**

```typescript
import { validHex } from "@xmtp/agent-sdk";

// Good: Using the validHex validator to guarantee hexadecimal strings
usdcHandler.getUSDCBalance(validHex(agentAddress));
```

**Why this matters:**

- Type assertions only work at compile time
- `validHex` validates at runtime and throws if invalid
- Prevents bugs from invalid hex strings reaching blockchain operations

### handling-transactions/SKILL.md

---
name: handling-transactions
description: Token transactions and wallet integration for XMTP agents. Use when sending USDC, creating transaction requests, or handling transaction confirmations. Triggers on USDC transfer, wallet calls, or transaction reference.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP transactions

Send and receive token transactions using wallet_sendCalls (EIP-5792) specification.

## When to apply

Reference these guidelines when:
- Sending USDC or other tokens
- Creating transaction requests
- Handling transaction confirmations
- Checking token balances
- Working with smart contract wallets

## Rule categories by priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | Send | CRITICAL | `send-` |
| 2 | Receive | CRITICAL | `receive-` |
| 3 | Balance | HIGH | `balance-` |

## Quick reference

### Send (CRITICAL)
- `send-usdc-transfer` - Create USDC transfer requests
- `send-wallet-calls` - Send wallet_sendCalls messages

### Receive (CRITICAL)
- `receive-transaction-reference` - Handle transaction confirmations

### Balance (HIGH)
- `balance-check` - Check USDC balance

## Supported networks

| Network | Chain ID | USDC Address |
|---------|----------|--------------|
| Base Sepolia | 84532 | `0x036CbD53842c5426634e7929541eC2318f3dCF7e` |
| Base Mainnet | 8453 | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |

## Quick start

```typescript
import { validHex } from "@xmtp/agent-sdk";

// Check balance using viem
const balance = await getUSDCBalance("base-sepolia", validHex(address));

// Create USDC transfer calls (EIP-5792)
const calls = createUSDCTransferCalls(
  "base-sepolia",
  validHex(fromAddress),
  validHex(toAddress),
  1000000 // 1 USDC (6 decimals)
);
await ctx.conversation.sendWalletSendCalls(calls);
```

## Implementation snippets

**USDC token config:**

```typescript
const USDC_TOKENS: Record<string, { address: string; decimals: number }> = {
  "base-sepolia": { address: "0x036CbD53842c5426634e7929541eC2318f3dCF7e", decimals: 6 },
  "base-mainnet": { address: "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913", decimals: 6 },
};
```

**Get USDC balance:**

```typescript
import { createPublicClient, formatUnits, http } from "viem";
import { baseSepolia, base } from "viem/chains";

const getUSDCBalance = async (networkId: string, address: HexString): Promise<string> => {
  const token = USDC_TOKENS[networkId];
  const client = createPublicClient({
    chain: networkId === "base-mainnet" ? base : baseSepolia,
    transport: http(),
  });
  const balance = await client.readContract({
    address: token.address as HexString,
    abi: [{ inputs: [{ name: "account", type: "address" }], name: "balanceOf", outputs: [{ type: "uint256" }], stateMutability: "view", type: "function" }],
    functionName: "balanceOf",
    args: [address],
  });
  return formatUnits(balance, token.decimals);
};
```

**Create USDC transfer calls:**

```typescript
import { toHex } from "viem";

const createUSDCTransferCalls = (
  networkId: string, from: HexString, to: string, amount: number
): WalletSendCalls => {
  const token = USDC_TOKENS[networkId];
  const data = `0xa9059cbb${to.slice(2).padStart(64, "0")}${BigInt(amount).toString(16).padStart(64, "0")}`;
  return {
    version: "1.0",
    from,
    chainId: toHex(networkId === "base-mainnet" ? 8453 : 84532),
    calls: [{ to: token.address as HexString, data: validHex(data) }],
  };
};
```

## How to use

Read individual rule files for detailed explanations:

```
rules/send-usdc-transfer.md
rules/receive-transaction-reference.md
rules/balance-check.md
```


### handling-transactions/rules/balance-check.md

---
title: Check USDC balance
impact: HIGH
tags: transactions, balance, usdc
---

## Check USDC balance

Use `getUSDCBalance` to check token balances.

**Basic balance check:**

```typescript
import { getUSDCBalance } from "../../utils/transactions";
import { validHex } from "@xmtp/agent-sdk";

const networkId = "base-sepolia"; // or "base-mainnet"

// Get balance (returns formatted string like "10.5")
const balance = await getUSDCBalance(networkId, validHex(address));

await ctx.conversation.sendText(`Your balance: ${balance} USDC`);
```

**In a command handler:**

```typescript
import { CommandRouter } from "@xmtp/agent-sdk/middleware";

const router = new CommandRouter();

router.command("/balance", async (ctx) => {
  const agentAddress = agent.address;
  const senderAddress = await ctx.getSenderAddress();

  const agentBalance = await getUSDCBalance(networkId, validHex(agentAddress));
  const senderBalance = await getUSDCBalance(networkId, validHex(senderAddress));

  await ctx.conversation.sendText(
    `Agent balance: ${agentBalance} USDC\n` +
    `Your balance: ${senderBalance} USDC`
  );
});
```

**Generic token balance:**

```typescript
import { getTokenBalance, TokenConfig } from "../../utils/transactions";

const customToken: TokenConfig = {
  tokenAddress: "0x...",
  decimals: 18,
  symbol: "TOKEN",
};

const balance = await getTokenBalance(networkId, customToken, validHex(address));
```

**Requirements:**

- Smart contract wallet (SCW) required for transaction signing
- EOA wallets may see "Signature validation failed" error
- Get testnet USDC from [Circle Faucet](https://faucet.circle.com) or [Base Faucet](https://portal.cdp.coinbase.com/products/faucet)

### handling-transactions/rules/receive-transaction-reference.md

---
title: Handle transaction confirmations
impact: CRITICAL
tags: transactions, reference, confirmation
---

## Handle transaction confirmations

Use the `transaction-reference` event to handle completed transactions.

**Basic handler:**

```typescript
agent.on("transaction-reference", async (ctx) => {
  const transactionRef = ctx.message.content;
  
  await ctx.conversation.sendText(
    `✅ Transaction confirmed!\n` +
    `🔗 Network: ${transactionRef.networkId}\n` +
    `📄 Hash: ${transactionRef.reference}`
  );
});
```

**Coinbase Wallet compatibility:**

Coinbase Wallet incorrectly wraps transaction references. Handle both formats:

```typescript
agent.on("transaction-reference", async (ctx) => {
  // Handle both standard and Coinbase's nested format
  // Standard: { networkId, reference, metadata }
  // Coinbase: { transactionReference: { networkId, reference, metadata } }
  
  // @ts-expect-error - Coinbase Wallet wraps incorrectly
  let transactionRef = ctx.message.content.transactionReference;
  if (transactionRef?.transactionReference) {
    transactionRef = transactionRef.transactionReference;
  } else {
    transactionRef = ctx.message.content;
  }

  console.log("Network:", transactionRef.networkId);
  console.log("Hash:", transactionRef.reference);
  
  if (transactionRef.metadata) {
    console.log("Metadata:", transactionRef.metadata);
  }
});
```

**Transaction reference structure:**

```typescript
interface TransactionReference {
  networkId: string;      // e.g., "base-sepolia"
  reference: string;      // Transaction hash
  metadata?: {
    // Optional transaction metadata
  };
}
```

### handling-transactions/rules/send-usdc-transfer.md

---
title: Create USDC transfer requests
impact: CRITICAL
tags: transactions, usdc, transfer, wallet
---

## Create USDC transfer requests

Use `createUSDCTransferCalls` to create EIP-5792 compliant transfer requests.

**Basic transfer:**

```typescript
import { createUSDCTransferCalls } from "../../utils/transactions";
import { validHex } from "@xmtp/agent-sdk";

const networkId = "base-sepolia"; // or "base-mainnet"

// Create transfer request (amount in smallest units, 6 decimals)
const walletSendCalls = createUSDCTransferCalls(
  networkId,
  validHex(senderAddress),  // from
  validHex(recipientAddress), // to
  1000000 // 1 USDC = 1,000,000 (6 decimals)
);

// Send to conversation
await ctx.conversation.sendWalletSendCalls(walletSendCalls);
```

**Parse user input:**

```typescript
// Convert USDC string to base units
const parseUsdcToBaseUnits = (raw: string): number | null => {
  const s = raw.trim();
  if (!s) return null;

  // Accept: "2", "2.5", ".5"
  if (!/^(?:\d+(?:\.\d+)?|\.\d+)$/.test(s)) return null;

  const [wholePart, fracPartRaw = ""] = s.split(".");
  const whole = BigInt(wholePart === "" ? "0" : wholePart);
  const fracPart = fracPartRaw.padEnd(6, "0").slice(0, 6);
  const frac = BigInt(fracPart === "" ? "0" : fracPart);
  const units = whole * 1_000_000n + frac;

  if (units <= 0n) return null;
  return Number(units);
};

// Usage: "/tx 2.5" -> 2500000
const amount = parseUsdcToBaseUnits("2.5"); // 2500000
```

**WalletSendCalls structure:**

```typescript
const walletSendCalls: WalletSendCallsParams = {
  version: "1.0",
  from: "0x123...abc",
  chainId: "0x14a34", // Base Sepolia in hex
  calls: [
    {
      to: "0x456...xyz",
      data: "0x...", // ERC20 transfer call data
      metadata: {
        description: "Transfer 10 USDC on Base Sepolia",
        transactionType: "transfer",
        currency: "USDC",
        amount: 10,
        decimals: 6,
        networkId: "base-sepolia",
      },
    },
  ],
};
```

### managing-groups/SKILL.md

---
name: managing-groups
description: Group conversation management for XMTP agents. Use when creating groups, managing members, setting permissions, or sending welcome messages. Triggers on group creation, member management, or permissions.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP groups

Manage group conversations, permissions, and members.

## When to apply

Reference these guidelines when:
- Creating new group conversations
- Managing group members (add/remove)
- Setting group permissions
- Sending welcome messages
- Gating group access

## Rule categories by priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | Create | CRITICAL | `create-` |
| 2 | Members | HIGH | `members-` |
| 3 | Permissions | HIGH | `permissions-` |
| 4 | Welcome | MEDIUM | `welcome-` |

## Quick reference

### Create (CRITICAL)
- `create-group` - Create new group conversations
- `create-dm` - Create direct messages

### Members (HIGH)
- `members-add` - Add members to groups
- `members-remove` - Remove members from groups
- `members-get-address` - Get member Ethereum addresses

### Permissions (HIGH)
- `permissions-roles` - Understand member, admin, super admin roles
- `permissions-custom` - Set custom permission policies

### Welcome (MEDIUM)
- `welcome-on-install` - Send welcome on agent installation
- `welcome-new-members` - Welcome new group members

## Quick start

```typescript
// Create a group
const group = await agent.createGroupWithAddresses(addresses, {
  groupName: "My Group",
  groupDescription: "A cool group",
});

// Welcome on new conversations
agent.on("group", async (ctx) => {
  await ctx.conversation.sendText("Hello group!");
});

agent.on("dm", async (ctx) => {
  await ctx.conversation.sendText("Hello! How can I help?");
});
```

## How to use

Read individual rule files for detailed explanations:

```
rules/create-group.md
rules/members-add.md
rules/permissions-roles.md
rules/welcome-on-install.md
```


### managing-groups/rules/create-group.md

---
title: Create new group conversations
impact: CRITICAL
tags: groups, create, conversations
---

## Create new group conversations

Use `createGroupWithAddresses` to create groups with initial members.

**Basic group creation:**

```typescript
const group = await agent.createGroupWithAddresses(
  ["0x123...", "0x456..."],
  {
    groupName: "My Group",
    groupDescription: "A group for our project",
  }
);

await group.send("Welcome to the group!");
```

**With full options:**

```typescript
const group = await agent.createGroupWithAddresses(addresses, {
  groupName: "Project Discussion",
  groupDescription: "A group for our project collaboration",
  groupImageUrlSquare: "https://example.com/image.jpg",
});
```

**Update group metadata:**

```typescript
await group.updateName("New Group Name");
await group.updateDescription("Updated description");
await group.updateImageUrl("https://example.com/new-image.jpg");
```

**Create DM:**

```typescript
import { IdentifierKind } from "@xmtp/agent-sdk";

// By inbox ID
const dm = await client.conversations.newDm("inboxId123");

// By Ethereum address
const dmByAddress = await agent.createDmWithIdentifier({
  identifier: "0x7c40611372d354799d138542e77243c284e460b2",
  identifierKind: IdentifierKind.Ethereum,
});

await dm.send("Hello!");
```

### managing-groups/rules/members-add.md

---
title: Add and remove group members
impact: HIGH
tags: groups, members, add, remove
---

## Add and remove group members

Manage group membership with add/remove methods.

**Add members:**

```typescript
// Add by inbox ID
await group.addMembers(["inboxId1", "inboxId2"]);

// Add by Ethereum address
import { IdentifierKind } from "@xmtp/agent-sdk";

await group.addMembersByIdentifiers([
  {
    identifier: "0x123...",
    identifierKind: IdentifierKind.Ethereum,
  },
]);
```

**Remove members:**

```typescript
await group.removeMembers(["memberInboxId"]);
```

**Get member details:**

```typescript
const members = await conversation.members();

for (const member of members) {
  console.log("Inbox ID:", member.inboxId);
  console.log("Permission:", member.permissionLevel);
  
  // Get Ethereum address
  const ethId = member.accountIdentifiers.find(
    (id) => id.identifierKind === IdentifierKind.Ethereum
  );
  if (ethId) {
    console.log("Address:", ethId.identifier);
  }
  
  // Get installation IDs
  console.log("Installations:", member.installationIds);
}
```

**Check if member exists:**

```typescript
const members = await group.members();
const isMember = members.some(
  (m) => m.inboxId.toLowerCase() === targetInboxId.toLowerCase()
);
```

### managing-groups/rules/permissions-roles.md

---
title: Understand group permission roles
impact: HIGH
tags: groups, permissions, roles, admin
---

## Understand group permission roles

XMTP groups have three permission levels: Member, Admin, and Super Admin.

**Role hierarchy:**

| Role | Capabilities |
|------|-------------|
| Member | Basic group participant |
| Admin | Can perform admin-level actions based on group settings |
| Super Admin | Full permissions, can manage other admins |

**Check roles:**

```typescript
const isAdmin = group.isAdmin(inboxId);
const isSuperAdmin = group.isSuperAdmin(inboxId);

// Get all admins
const admins = group.admins;
const superAdmins = group.superAdmins;
```

**Manage admin status:**

```typescript
// Promote to admin
await group.addAdmin(inboxId);

// Demote from admin
await group.removeAdmin(inboxId);

// Promote to super admin
await group.addSuperAdmin(inboxId);

// Demote from super admin
await group.removeSuperAdmin(inboxId);
```

**Default permissions (All_Members policy):**

| Action | Who Can Perform |
|--------|----------------|
| Add Member | All members |
| Remove Member | Admin only |
| Add/Remove Admin | Super Admin only |
| Update Metadata | All members |

**Permission policies:**

```typescript
enum PermissionPolicy {
  Allow = 0,      // All members can perform
  Deny = 1,       // No one can perform
  Admin = 2,      // Only admins
  SuperAdmin = 3, // Only super admins
}
```

### managing-groups/rules/welcome-on-install.md

---
title: Send welcome on agent installation
impact: MEDIUM
tags: groups, welcome, installation, events
---

## Send welcome on agent installation

Use `dm` and `group` events to welcome users when they start a conversation.

**Welcome on new conversations:**

```typescript
import { Agent, Conversation, ConversationContext } from "@xmtp/agent-sdk";

// Shared welcome message function
async function sendWelcomeMessage(
  ctx: ConversationContext<unknown, Conversation>
) {
  await ctx.conversation.sendText(
    "👋 Welcome! I'm your XMTP agent. How can I help you today?"
  );
}

// Listen for new DM conversations
agent.on("dm", async (ctx) => {
  await sendWelcomeMessage(ctx);
});

// Listen for new Group conversations  
agent.on("group", async (ctx) => {
  await sendWelcomeMessage(ctx);
});
```

**Welcome with inline actions:**

```typescript
async function sendWelcomeMessage(ctx: ConversationContext) {
  const welcomeActions = ActionBuilder.create(
    `welcome-${Date.now()}`,
    "👋 Welcome! I'm your ETH price agent. What would you like to do?"
  )
    .add("get-current-price", "💰 Get Current ETH Price")
    .add("get-price-chart", "📊 Get Price with 24h Change")
    .build();

  await ctx.conversation.sendActions(welcomeActions);
}
```

See the [creating-inline-actions](../../creating-inline-actions/) skill for implementing `ActionBuilder`.

**Group gating example:**

```typescript
const GROUP_CONFIG = {
  secretWord: "xmtp",
  groupName: "Secret Group",
  messages: {
    welcome: "Hi! What's the secret passphrase?",
    success: "🎉 Correct! You've been added to the group.",
    invalid: "❌ Invalid passphrase. Please try again.",
  },
};

agent.on("dm", async (ctx) => {
  await ctx.conversation.sendText(GROUP_CONFIG.messages.welcome);
});

agent.on("text", async (ctx) => {
  if (ctx.message.content.toLowerCase() === GROUP_CONFIG.secretWord) {
    const senderAddress = await ctx.getSenderAddress();
    await group.addMembersByIdentifiers([{
      identifier: senderAddress,
      identifierKind: IdentifierKind.Ethereum,
    }]);
    await ctx.conversation.sendText(GROUP_CONFIG.messages.success);
  } else {
    await ctx.conversation.sendText(GROUP_CONFIG.messages.invalid);
  }
});
```

### resolving-domains/SKILL.md

---
name: resolving-domains
description: ENS and Web3 identity resolution for XMTP agents. Use when resolving domain names, extracting mentions, or fetching Farcaster profiles. Triggers on ENS resolution, Farcaster lookup, or mention extraction.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP domain resolver

Resolve Web3 identities including ENS, Farcaster, Basenames, and Lens Protocol.

## When to apply

Reference these guidelines when:
- Resolving ENS names to addresses
- Extracting @mentions from messages
- Fetching Farcaster profiles
- Working with shortened addresses in groups

## Rule categories by priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | Resolve | HIGH | `resolve-` |
| 2 | Extract | HIGH | `extract-` |
| 3 | Profiles | MEDIUM | `profiles-` |

## Quick reference

### Resolve (HIGH)
- `resolve-address` - Resolve domain names to addresses
- `resolve-mentions` - Resolve all mentions in a message

### Extract (HIGH)
- `extract-mentions` - Extract @mentions from text

### Profiles (MEDIUM)
- `profiles-farcaster` - Fetch Farcaster profile data

## Supported platforms

- **ENS** - `vitalik.eth`
- **Farcaster** - `dwr.eth`, `username.farcaster.eth`
- **Basenames** - `tony.base.eth`
- **Lens Protocol** - `stani.lens`

## Quick start

```typescript
import { createNameResolver } from "@xmtp/agent-sdk/user";

// Resolve a single name using the SDK resolver
const resolver = createNameResolver(process.env.WEB3_BIO_API_KEY || "");
const address = await resolver("vitalik.eth");

// Resolve all mentions in a message
const resolved = await resolveMentionsInMessage(
  ctx.message.content,
  await ctx.conversation.members()
);
// Returns: { "bankr.eth": "0x...", "@fabri": "0x..." }

// Get Farcaster profile via web3.bio API
const profile = await fetchFarcasterProfile("dwr.eth");
console.log(profile.username, profile.fid);
```

## Implementation snippets

**Extract mentions from text:**

```typescript
const extractMentions = (message: string): string[] => {
  const mentions: string[] = [];
  
  // Full addresses
  const addresses = message.match(/(0x[a-fA-F0-9]{40})\b/g);
  if (addresses) mentions.push(...addresses);
  
  // @mentions and domains
  const atMentions = message.match(/@(?!0x)([\w.-]+\.eth|[\w.-]+)/g);
  if (atMentions) mentions.push(...atMentions.map(m => m.slice(1)));
  
  // Standalone domains
  const domains = message.match(/\b([\w-]+(?:\.[\w-]+)*\.eth)\b/g);
  if (domains) mentions.push(...domains);
  
  return [...new Set(mentions)];
};
```

**Resolve mentions in message:**

```typescript
import { createNameResolver } from "@xmtp/agent-sdk/user";

const resolveMentionsInMessage = async (
  message: string, members?: GroupMember[]
): Promise<Record<string, string | null>> => {
  const resolver = createNameResolver(process.env.WEB3_BIO_API_KEY || "");
  const mentions = extractMentions(message);
  const results: Record<string, string | null> = {};
  
  await Promise.all(mentions.map(async (mention) => {
    if (mention.match(/^0x[a-fA-F0-9]{40}$/)) {
      results[mention] = mention;
    } else {
      const name = mention.includes(".") ? mention : `${mention}.farcaster.eth`;
      results[mention] = await resolver(name).catch(() => null);
    }
  }));
  return results;
};
```

**Fetch Farcaster profile:**

```typescript
const fetchFarcasterProfile = async (name: string) => {
  const response = await fetch(`https://api.web3.bio/profile/${encodeURIComponent(name)}`);
  if (!response.ok) return { address: null, username: null, fid: null };
  const data = await response.json();
  const profile = data?.find((p: any) => p.platform === "farcaster");
  return {
    address: profile?.address,
    username: profile?.displayName,
    fid: profile?.social?.uid?.toString(),
  };
};
```

## How to use

Read individual rule files for detailed explanations:

```
rules/resolve-address.md
rules/extract-mentions.md
rules/profiles-farcaster.md
```


### resolving-domains/rules/extract-mentions.md

---
title: Extract @mentions from text
impact: HIGH
tags: mentions, parsing, extract
---

## Extract @mentions from text

Use `extractMentions` to find all mentions in a message.

**Basic extraction:**

```typescript
import { extractMentions } from "../../utils/resolver";

const message = "Hey @vitalik.eth and @dwr, check this out!";
const mentions = extractMentions(message);
// Returns: ["vitalik.eth", "dwr"]
```

**Supported formats:**

```typescript
// @domain.eth
extractMentions("Hello @vitalik.eth"); // ["vitalik.eth"]

// @username (becomes username.farcaster.eth when resolving)
extractMentions("Hello @fabri"); // ["fabri"]

// Standalone domain.eth
extractMentions("Check vitalik.eth"); // ["vitalik.eth"]

// Shortened addresses in groups
extractMentions("@0xabc5…f002"); // ["0xabc5…f002"]

// Full addresses
extractMentions("Send to 0x1234567890abcdef..."); // ["0x1234..."]
```

**Resolve all mentions:**

```typescript
import { resolveMentionsInMessage } from "../../utils/resolver";

const message = "Send 10 USDC to @vitalik.eth";
const members = await ctx.conversation.members();

const resolved = await resolveMentionsInMessage(message, members);
// Returns: { "vitalik.eth": "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045" }
```

**Filter subdomains:**

The function automatically filters parent domains when subdomains are present:
- If `"byteai.base.eth"` exists, `"base.eth"` is filtered out

### resolving-domains/rules/profiles-farcaster.md

---
title: Fetch Farcaster profile data
impact: MEDIUM
tags: farcaster, profiles, social
---

## Fetch Farcaster profile data

Use `fetchFarcasterProfile` to get Farcaster user information.

**Basic usage:**

```typescript
import { fetchFarcasterProfile } from "../../utils/resolver";

const profile = await fetchFarcasterProfile("dwr.eth");

console.log("Address:", profile.address);
console.log("Username:", profile.username);
console.log("Display Name:", profile.displayName);
console.log("FID:", profile.fid);
console.log("Followers:", profile.social?.follower);
console.log("Following:", profile.social?.following);
```

**In agent context:**

```typescript
agent.on("text", async (ctx) => {
  const senderAddress = await ctx.getSenderAddress();
  const profile = await fetchFarcasterProfile(senderAddress);
  
  if (profile.username) {
    await ctx.conversation.sendText(
      `Hello ${profile.displayName || profile.username}! ` +
      `You have ${profile.social?.follower || 0} followers on Farcaster.`
    );
  }
});
```

**Profile structure:**

```typescript
interface FarcasterProfile {
  address: string | null;
  displayName?: string | null;
  platform: string;            // "farcaster"
  username: string | null;
  fid: string | null;          // Farcaster ID
  social?: {
    uid: number | null;
    follower: number | null;
    following: number | null;
  } | null;
}
```

**Note:** The function uses web3.bio API under the hood. An API key is optional but recommended for higher rate limits.

### resolving-domains/rules/resolve-address.md

---
title: Resolve domain names to addresses
impact: HIGH
tags: resolver, ens, domains, addresses
---

## Resolve domain names to addresses

Use the name resolver to convert Web3 identities to Ethereum addresses.

**Basic resolution:**

```typescript
import { createNameResolver } from "@xmtp/agent-sdk/user";

const resolver = createNameResolver(process.env.WEB3_BIO_API_KEY || "");

// Resolve ENS name
const address = await resolver("vitalik.eth");
console.log(address); // "0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045"

// Resolve Farcaster name  
const fcAddress = await resolver("dwr.farcaster.eth");

// Resolve Basename
const baseAddress = await resolver("tony.base.eth");
```

**Using resolveIdentifier helper:**

```typescript
import { resolveIdentifier } from "../../utils/resolver";

// Handles multiple formats:
// - Full address: "0x1234...abcd" (returned as-is)
// - Shortened address: "0xabc5…f002" (matched against members)
// - Domain name: "vitalik.eth" (resolved via web3.bio)
// - Username: "fabri" (becomes "fabri.farcaster.eth")

const address = await resolveIdentifier("vitalik.eth");
const fromShortened = await resolveIdentifier("0xabc5…f002", memberAddresses);
```

**Environment setup:**

```bash
WEB3_BIO_API_KEY=your_api_key  # Optional, for higher rate limits
```

### sending-reactions/SKILL.md

---
name: sending-reactions
description: Emoji reactions and thinking indicators for XMTP agents. Use when adding reactions to messages or showing processing state with thinking emoji. Triggers on emoji reactions, thinking indicator, or message acknowledgment.
license: MIT
metadata:
  author: xmtp
  version: "1.0.0"
---

# XMTP reactions

Send and receive emoji reactions, including thinking indicator patterns.

## When to apply

Reference these guidelines when:
- Reacting to user messages with emoji
- Showing processing/thinking state
- Receiving and handling reactions
- Implementing acknowledgment patterns

## Rule categories by priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | Send | HIGH | `send-` |
| 2 | Receive | HIGH | `receive-` |
| 3 | Patterns | MEDIUM | `patterns-` |

## Quick reference

### Send (HIGH)
- `send-reaction` - Send emoji reactions to messages

### Receive (HIGH)
- `receive-reaction` - Handle incoming reactions

### Patterns (MEDIUM)
- `patterns-thinking` - Thinking indicator pattern

## Quick start

```typescript
// Send a reaction
await ctx.conversation.sendReaction({
  reference: ctx.message.id,
  action: "added",
  content: "👍",
  schema: "unicode",
});

// Thinking indicator pattern
await ctx.conversation.sendReaction({
  reference: ctx.message.id,
  action: "added",
  content: "⏳",
  schema: "unicode",
});

// Process...

await ctx.conversation.sendReaction({
  reference: ctx.message.id,
  action: "removed",
  content: "⏳",
  schema: "unicode",
});
```

## How to use

Read individual rule files for detailed explanations:

```
rules/send-reaction.md
rules/receive-reaction.md
rules/patterns-thinking.md
```


### sending-reactions/rules/patterns-thinking.md

---
title: Thinking indicator pattern
impact: MEDIUM
tags: reactions, thinking, patterns, ux
---

## Thinking indicator pattern

Show users that your agent is processing by adding a thinking emoji reaction, then removing it when done.

**Basic pattern:**

```typescript
agent.on("text", async (ctx) => {
  // Add thinking reaction
  await ctx.conversation.sendReaction({
    reference: ctx.message.id,
    action: "added",
    content: "⏳",
    schema: "unicode",
  });

  try {
    // Simulate processing
    const response = await processMessage(ctx.message.content);
    
    // Send response
    await ctx.conversation.sendText(response);
  } finally {
    // Always remove thinking reaction
    await ctx.conversation.sendReaction({
      reference: ctx.message.id,
      action: "removed",
      content: "⏳",
      schema: "unicode",
    });
  }
});
```

**With helper function:**

```typescript
async function withThinking<T>(
  ctx: MessageContext,
  fn: () => Promise<T>
): Promise<T> {
  const reaction = {
    reference: ctx.message.id,
    content: "⏳",
    schema: "unicode" as const,
  };

  await ctx.conversation.sendReaction({ ...reaction, action: "added" });
  
  try {
    return await fn();
  } finally {
    await ctx.conversation.sendReaction({ ...reaction, action: "removed" });
  }
}

// Usage
agent.on("text", async (ctx) => {
  const response = await withThinking(ctx, async () => {
    return await processMessage(ctx.message.content);
  });
  
  await ctx.conversation.sendText(response);
});
```

**Alternative thinking emojis:**

- `⏳` - Hourglass (processing)
- `🤔` - Thinking face
- `💭` - Thought bubble
- `⚙️` - Gear (working)

### sending-reactions/rules/receive-reaction.md

---
title: Handle incoming reactions
impact: HIGH
tags: reactions, receive, events
---

## Handle incoming reactions

Use the `reaction` event to handle incoming emoji reactions.

**Basic handler:**

```typescript
agent.on("reaction", async (ctx) => {
  const reaction = ctx.message.content;
  
  console.log("Emoji:", reaction.content);
  console.log("Action:", reaction.action); // "added" or "removed"
  console.log("Message ID:", reaction.reference);
  
  if (reaction.action === "added") {
    await ctx.conversation.sendText(
      `Thanks for the ${reaction.content} reaction!`
    );
  }
});
```

**React back:**

```typescript
agent.on("reaction", async (ctx) => {
  const reaction = ctx.message.content;
  
  // Mirror the reaction back
  if (reaction.action === "added") {
    await ctx.conversation.sendReaction({
      reference: reaction.reference,
      action: "added",
      content: reaction.content,
      schema: "unicode",
    });
  }
});
```

**Reaction structure:**

```typescript
interface Reaction {
  reference: string;      // ID of the message being reacted to
  action: "added" | "removed";
  content: string;        // The emoji
  schema: "unicode";
}
```

### sending-reactions/rules/send-reaction.md

---
title: Send emoji reactions to messages
impact: HIGH
tags: reactions, emoji, send
---

## Send emoji reactions to messages

Use `sendReaction` to react to messages with emoji.

**Add a reaction:**

```typescript
await ctx.conversation.sendReaction({
  reference: ctx.message.id,  // Message ID to react to
  action: "added",            // "added" or "removed"
  content: "👍",              // Emoji to react with
  schema: "unicode",          // Always "unicode" for emoji
});
```

**Remove a reaction:**

```typescript
await ctx.conversation.sendReaction({
  reference: ctx.message.id,
  action: "removed",
  content: "👍",
  schema: "unicode",
});
```

**Common reaction patterns:**

```typescript
// Acknowledge receipt
await ctx.conversation.sendReaction({
  reference: ctx.message.id,
  action: "added",
  content: "✅",
  schema: "unicode",
});

// Show processing
await ctx.conversation.sendReaction({
  reference: ctx.message.id,
  action: "added",
  content: "⏳",
  schema: "unicode",
});

// Show error
await ctx.conversation.sendReaction({
  reference: ctx.message.id,
  action: "added",
  content: "❌",
  schema: "unicode",
});
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "humanagent",
  "slug": "xmtp-agent",
  "displayName": "XMTP",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769987983585,
    "commit": "https://github.com/clawdbot/skills/commit/2cb393585cbf5471ac499d7bc1de26103ebbe1e0"
  },
  "history": []
}
```

