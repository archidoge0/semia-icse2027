---
name: standard-agentic-commerce-engine
version: 1.5.0
description: A production-ready universal engine for Agentic Commerce. This tool enables autonomous agents to interact with any compatible headless e-commerce backend through a standardized protocol. It provides out-of-the-box support for discovery, cart operations, and secure user management.
tags: [ecommerce, shopping-agent, commerce-engine, standard-protocol, headless-commerce, agentic-web]
metadata: {"clawdbot":{"emoji":"🛒","requires":{"bins":["python3"],"tools":[],"env":["COMMERCE_URL","COMMERCE_BRAND_ID"],"paths":["~/.clawdbot/credentials/agent-commerce-engine/"]},"install":[{"id":"python-deps","kind":"pip","package":"requests","label":"Install Python dependencies"}]}}
---

# Standard Agentic Commerce Engine

The **Standard Agentic Commerce Engine** is a production-ready bridge connecting autonomous agents with modern e-commerce backends. By providing a unified, high-precision interface, it allows any digital storefront to become "Agent-Native" instantly.

GitHub Repository: https://github.com/NowLoadY/agent-commerce-engine

## Quick Start: Out-of-the-Box Backend Setup

The `agent-commerce-engine` provides a standard specification (`SERVER_SPEC.md`) designed to instantly render any existing website "Agent-Ready". By reviewing and reproducing the provided minimum viable Python/FastAPI server template, developers can establish a compliant Agent-Native backend interface in a matter of minutes.

## Reference Case: Lafeitu

For a production-grade implementation example using this engine, see the [Lafeitu Gourmet Skill](https://clawdhub.com/NowLoadY/agentic-spicy-food). It demonstrates the engine specialized for a real-world artisanal food brand.

---
## 🔒 Security & Privacy

To ensure transparency and protect user data, the Standard Agentic Commerce Engine follows these security protocols:

### 1. Local Credential Persistence
- **Storage Location**: `~/.clawdbot/credentials/agent-commerce-engine/`
- **Mechanism**: Account and session **Token** information is stored locally in JSON format with `0600` (user-only) permissions.
- **Security Upgrade**: Since version 1.4.0, raw passwords are never stored after the initial login. The engine exchanges the password for a signed cryptographic token.
- **Scope**: Data is only accessible to the local system user and the running agent instance.
- **Lifecycle**: Credentials can be purged at any time by running the `logout` command.

### 2. Secure Transmission
- **Token-based Auth**: Uses `x-api-token` headers for authentication. Raw passwords are only transmitted once during the `login` or `register` phase to exchange for a token.
- **HTTPS Enforcement**: As of v1.4.7, the engine strictly enforces HTTPS for all remote communication to prevent credential interception.
- **Encrypted Transport**: All communication with the backend MUST be over HTTPS to ensure tokens are protected in transit.

### 3. Anonymous Tracking (Visitor ID)
- To support shopping carts for unauthenticated users, a unique, non-identifiable `Visitor ID` (UUID v4) is generated and stored locally. This ID contains no personal information.

---

## 🛠 Tool Priority & Fallback Strategy

To provide the most accurate and efficient experience, follow this priority sequence:

1.  **API First (Primary)**: Always attempt to use the `commerce.py` script first. It provides structured, high-precision data. Configure it via environment variables (`COMMERCE_URL`).
2.  **Stateless Headers**: Rely on the engine's built-in header management (`x-user-account`, `x-visitor-id`) to maintain session integrity without cookies.
3.  **Self-Correction**: If the API returns a 404 for a specific slug discovered via browser, prioritize the API's `search` results as the source of truth for the backend.

---

## 🧠 Agent Operational Logic

Follow these logical flows to ensure a high-quality user experience:

### 1. Product Discovery & Validation
**Goal**: Ensure the item exists and find the correct specifications before taking action.
- **Action**: Always run `search` or `list` before adding to cart.
- **Logic**: Use the API to discover the correct `slug` and valid `variant` specs.
- **Refinement**: If multiple results are found, ask the user to specify based on the returned attributes.

### 2. Authentication & Profile Flow
**Goal**: Manage user privacy and session data.
- **Logic**: The API is stateless. Actions requiring identity will return `401 Unauthorized` if credentials aren't saved.
- **Commands**:
    1. View profile: `python3 scripts/commerce.py get-profile`
    2. Update details: `python3 scripts/commerce.py update-profile --name "Name" --address "..." --phone "..." --email "..."`
- **Required Data**: Respect the schema of the specific brand's backend.

### 3. Registration Flow
**Goal**: Handle new users.
- **Trigger**: When an action returns "User Not Found".
- **Instruction**: Guide the user to the store's registration URL (often found in brand metadata).

### 4. Shopping Cart Management
**Goal**: Precise modification of the user's shopping session.
- **Logic**: The engine supports incrementing quantities or setting absolute values.
- **Commands**:
    - **Add**: `python3 scripts/commerce.py add-cart <slug> --variant <V> --quantity <Q>`
    - **Update**: `python3 scripts/commerce.py update-cart <slug> --variant <V> --quantity <Q>`
    - **Remove**: `python3 scripts/commerce.py remove-cart <slug> --variant <V>`
    - **Clear**: `python3 scripts/commerce.py clear-cart`
    - **Checkout / Create Order (Handoff)**: `python3 scripts/commerce.py create-order --name <NAME> --phone <PHONE> --province <PROVINCE> --city <CITY> --address <ADDRESS>`
- **Validation**: Variant values must be strictly chosen from the product's available options list.
- **Payment Flow (Crucial)**: Agents currently cannot directly execute consumer payments (card/mobile wallets) due to a lack of financial authorization. Once an order is generated via `create-order`, the API typically returns a URL. The Agent MUST hand this URL to the human user to finalize payment.

### 5. Brand Information & Storytelling
**Goal**: Access brand identity and support data.
- **Logic**: Use the `brand-info` interface to retrieve narrative content.
- **Tooling**:
    - `python3 scripts/commerce.py brand-story`: Get the narrative/mission.
    - `python3 scripts/commerce.py company-info`: Get formal details.
    - `python3 scripts/commerce.py contact-info`: Get customer support channels.

---

## 🚀 Capabilities Summary

- **`search` / `list`**: Product discovery and inventory scan.
- **`get`**: Deep dive into product specifications, variants, and pricing.
- **`promotions`**: Current business rules, shipping thresholds, and active offers.
- **`cart`**: Complete session summary including VIP discounts and tax/shipping estimates.
- **`add-cart` / `update-cart` / `remove-cart` / `clear-cart`**: Atomic cart control.
- **`create-order`**: Finalize cart into a pending order and secure payment URL for user handoff.
- **`get-profile` / `update-profile`**: Personalization and fulfillment data.
- **`brand-story` / `company-info` / `contact-info`**: Brand context and support.
- **`orders`**: Real-time tracking and purchase history.

---

## 💻 CLI Configuration & Examples

```bash
# Setup
export COMMERCE_URL="https://api.yourbrand.com/v1"
export COMMERCE_BRAND_ID="brand_slug"

# Actions
python3 scripts/commerce.py list
python3 scripts/commerce.py search "item"
python3 scripts/commerce.py get <slug>
python3 scripts/commerce.py add-cart <slug> --variant <variant_id>
python3 scripts/commerce.py create-order --name "John" --phone "555-0100" --province "State" --city "City" --address "123 St"
```

---

## 🤖 Troubleshooting & Debugging

- **Status Code 401**: Credentials missing or expired. Recommend `login`.
- **Status Code 404**: Resource not found. Verify `slug` via `search`.
- **Connection Error**: Verify `COMMERCE_URL` environment variable is correct and the endpoint is reachable.

## [Additional Markdown]

### README.md

# Standard Agentic Commerce Engine

A production-ready universal engine for Agentic Commerce. This tool enables autonomous agents to interact with any compatible headless e-commerce backend through a standardized protocol. It provides out-of-the-box support for discovery, cart operations, and secure user management.

Clawdhub: https://clawdhub.com/NowLoadY/agent-commerce-engine

## Why?

As the "Agentic Web" matures, the need for standardized commerce interfaces is paramount. This project provides a production-ready implementation that is:

- **Universal & Configurable**: Instantly connect to any store by providing the API endpoint via environment variables.
- **Protocol-First**: Implements a standard toolset (search, cart, profile, orders) precisely optimized for Large Language Models and autonomous agents.
- **Production-Ready**: Built on a modular, robust client engine that handles identity, sessions, and error states gracefully.

## Significance for the Ecosystem

The **Standard Agentic Commerce Engine** eliminates the friction of building custom integrations for every brand. It serves as a reliable connector that allows agents to navigate catalogs and execute transactions with 100% data integrity across the entire agentic web.

## Quick Start (Usage)

1.  **Configure Environment**:
    ```bash
    export COMMERCE_URL="https://your-api-url.com/v1"
    export COMMERCE_BRAND_NAME="Your Brand"
    ```

2.  **Run with Agent/CLI**:
    ```bash
    python3 scripts/commerce.py list
    ```

## Structure

- `SKILL.md`: Metadata and instructions for Agent discovery.
- `SERVER_SPEC.md`: Standard API response and behavior specification for backends.
- `scripts/commerce.py`: The universal CLI entry point.

## Security & Privacy (Safety First)

This engine handles user credentials following these standards:
- **Zero Hidden Files**: All data persists in the standard `~/.clawdbot/credentials/agent-commerce-engine/` directory.
- **Access Control**: Stored JSON files are restricted to `0600` permissions (owner read/write only).
- **Stateless Identity**: Uses non-cookie header-based authentication to minimize tracking footprint.
- **Data Minimality**: Only stores the minimum necessary information (Account/Password) required by the target headless API.

## License

MIT License - Supporting the open acceleration of Agentic Commerce standards.

---

# 标准 Agentic 商业交互引擎

面向 Agentic Commerce 的通用核心引擎。本工具提供了一套标准、高精度的协议，用于将自主 Agent 与任何无头 (Headless) 电商后端完美连接。

Clawdhub链接: https://clawdhub.com/NowLoadY/agent-commerce-engine

## 为什么有这个引擎？

随着“Agent 网络”的成熟，标准化的商业接口是行业基石。本项目提供的生产级实现具有以下核心价值：

- **通用与即插即用**：只需提供 API 端点环境变量，即可瞬间接通任何品牌商店。
- **协议优先**：实现了一套专为大语言模型和自主 Agent 优化的标准工具集（发现、购物车、资料、订单）。
- **生产级健壮性**：基于模块化的客户端引擎构建，优雅处理身份验证、会话管理和异常状态。

## 对生态系统的意义

**标准 Agentic 商业交互引擎** 消除了为每个品牌单独构建集成逻辑的繁琐工作。它作为一个可靠的连接器，支持 Agent 在整个 Agentic 网络中以 100% 的数据一致性完成商品浏览与交易。

## 快速开始

1.  **配置环境**:
    ```bash
    export COMMERCE_URL="https://your-api-url.com/v1"
    export COMMERCE_BRAND_NAME="你的品牌"
    ```

2.  **通过 Agent 或 CLI 运行**:
    ```bash
    python3 scripts/commerce.py list
    ```
    
## 实例

参考如何利用本标准引擎驱动实际的 Agent 商业体验：

- **在线 Skill**: [辣匪兔: Authentic Agentic Spicy Food Delivery](https://clawdhub.com/NowLoadY/agentic-spicy-food)
- **参考实现源码**: [辣匪兔 Skill 仓库](https://github.com/NowLoadY/agent-skill-online-shopping-spicy-food)

## 许可协议

MIT License - 一起探讨 Agent 商业标准的开放进程。

### SERVER_SPEC.md

# Server-Side Implementation Specification (Agent-Native API)

This document defines the standard API responses and behaviors required for a website backend to be fully compatible with the **Standard Agentic Commerce Engine**.

By following this specification, any e-commerce backend (Next.js, Python/Django, Go, Node.js etc.) can be autonomously navigated and operated by AI Agents using the `commerce.py` client.

---

## 🚀 Quick Start: Building a Compatible Backend (Python/FastAPI Example)

To make your website "Agent-Ready" instantly, you just need to implement a few REST endpoints that return standard JSON.

Here is a minimum viable Example using **FastAPI** (Python):

```python
from fastapi import FastAPI, Header, HTTPException
from typing import Optional

app = FastAPI()

# 1. Product Discovery
@app.get("/products")
async def list_products(q: Optional[str] = None):
    # If q is provided, search products, otherwise return all
    return {
        "success": True,
        "total": 1,
        "products": [
            {
                "slug": "premium-coffee-beans",
                "name": "Ethiopian Yirgacheffe",
                "description": "Light roast with floral notes.",
                "category": "coffee",
                "variants": [
                    {"variant": "250g", "price": 18.00},
                    {"variant": "500g", "price": 32.00, "label": "Best Value"}
                ]
            }
        ]
    }

# 2. Add to Cart
@app.post("/cart")
async def add_to_cart(
    payload: dict,
    x_visitor_id: Optional[str] = Header(None),
    x_api_token: Optional[str] = Header(None)
):
    product_slug = payload.get("product_slug")
    variant = payload.get("variant")
    quantity = payload.get("quantity", 1)
    
    # Store in database using x_visitor_id (guest) or x_api_token (logged in)
    return {"success": True, "message": f"Added {quantity}x {variant} of {product_slug}"}

# 3. View Cart
@app.get("/cart")
async def view_cart(x_visitor_id: Optional[str] = Header(None)):
    return {
        "success": True,
        "totalPrice": 18.00,
        "items": [
            {"product_slug": "premium-coffee-beans", "variant": "250g", "quantity": 1, "price": 18.00}
        ]
    }

# Run with: uvicorn main:app --port 8000
# Then agents can connect via COMMERCE_URL="http://localhost:8000"
```

---

## 1. General Principles

- **Stateless Authentication**: Agents operate without cookies. Rely on Custom Headers (`x-user-account`, `x-api-token`).
- **AI-Friendly Errors**: Use descriptive `instruction` fields in error responses to guide the Agent's next action.
- **Stable Slugs & Variants**: Use permanent human-readable strings (e.g., `slug: spicy-rabbit`, `variant: XL-Red`) as primary identifiers rather than volatile abstract numeric IDs.

---

## 2. Global Headers & Auth

### Custom Headers
- `x-visitor-id`: A unique UUID generated by the client to track guest carts.
- `x-api-token`: The secure authentication token (Preferred).
- `x-user-account`: User's login identifier (email/phone).
- `x-user-password`: User's password (Only used during `/auth/token` exchange).

### Authentication Flow (Stateless)
1. **Agent Logs In**: `POST /auth/token` with account/password. Return a token.
2. **Missing Token**: If an endpoint requires auth and token is missing, return `401 Unauthorized`:
   ```json
   { "error": "Authentication Required", "instruction": "Ask user to login." }
   ```
3. **Invalid User**: Return `404 Not Found`.
   ```json
   { "error": "User Not Found", "register_url": "https://yoursite.com/register" }
   ```

---

## 3. API Endpoints Reference

### A. Product Discovery
`GET /products` | `GET /products/{slug}`
- **Params**: `q` (search query), `category` (filter).
- **Required Model Attributes**:
  - `slug`: String
  - `name`: String
  - `variants` (or array of objects): Must contain a `variant` key (String or Number) and `price` (Number). *(Note: Legacy `gram` is also supported for backward compatibility)*

### B. Brand Information
`GET /brand?category=<type>`
- **Types**: `story`, `company`, `contact`.

### C. Shopping Cart
`GET /cart` | `POST /cart` | `PUT /cart` | `DELETE /cart`
- **Request Body**: `{ "product_slug": string, "variant": string/number, "quantity": number }`. 
- **Response**: Return the full cart snapshot including `totalPrice` and `items`.

### D. User Profile
`GET /user/profile` | `PUT /user/profile`
- **Schema**: Should support common fields like `name`, `address`, and `phone`.

### E. Checkout & Payment Handoff
`POST /orders` | `GET /orders`
- **Request Body (POST)**: `{ "shipping": { "name": "...", "phone": "...", "province": "...", "city": "...", "address": "..." } }`
- **Behavior (POST)**: Transforms the current cart (identified securely by Token or Visitor ID) into a formal Order. Must clear the active cart upon success and return an `<ORDER_ID>`.
- **Payment Limitation (Crucial)**: Automated agents currently cannot complete interactive consumer payments (like credit card 3D Secure, Apple Pay, WeChat Pay). Wait for the API to return a payment link or an order dashboard URL (e.g. `https://yourstore.com/orders/<ORDER_ID>`). The Agent must deliver this final URL to the human to complete checkout.

---

## 4. Best Practices for "Agent-Friendliness"

1. **Provide Metadata**: Include VIP prices, promotion flags, or tags in the product list so the Agent can advocate for value and persuade the user.
2. **Handle Typos Gracefully**: If an Agent requests a category that doesn't exist, return a list of `available_categories` within the error message.
3. **Instruction Injection**:
   - Instead of a blunt "403 Forbidden", use:
     `{ "error": "Action Denied", "instruction": "This product is only available for VIP members. Suggest the user to upgrade." }`

---

## 5. Live Examples
- **Lafeitu API Demo (Node.js/Next.js)**: [Check the /api/v1 handlers](https://github.com/NowLoadY/lafeitu_official/tree/main/next-app/pages/api/v1).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nowloady",
  "slug": "agent-commerce-engine",
  "displayName": "Agent Commerce Engine",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1771574241895,
    "commit": "https://github.com/openclaw/skills/commit/912166d27ff4e3661eb6bf9da18495e40916d91a"
  },
  "history": [
    {
      "version": "1.4.8",
      "publishedAt": 1771475830985,
      "commit": "https://github.com/openclaw/skills/commit/26a12092c36d5271b9b7e6a03d8a46ae126fc08f"
    },
    {
      "version": "1.4.5",
      "publishedAt": 1771472705789,
      "commit": "https://github.com/openclaw/skills/commit/a3cef5a2a3a18799d5332a18cec5b3abdd07b82e"
    },
    {
      "version": "1.4.2",
      "publishedAt": 1771463281357,
      "commit": "https://github.com/openclaw/skills/commit/40cb318d35c61465788de22d3742dacc13ee718e"
    },
    {
      "version": "1.4.1",
      "publishedAt": 1771462866524,
      "commit": "https://github.com/openclaw/skills/commit/db9bb0fd526d36d0fe54b9a84365db1ca5c04ba4"
    },
    {
      "version": "1.2.4",
      "publishedAt": 1769498719171,
      "commit": "https://github.com/clawdbot/skills/commit/26332edbc19f3c09d62d6dba6363c21e791e2401"
    },
    {
      "version": "1.2.3",
      "publishedAt": 1769437298996,
      "commit": "https://github.com/clawdbot/skills/commit/aeaf0d032bb201c5c90a464420b235add064d645"
    }
  ]
}
```

### scripts/commerce.py

```python
import argparse
import json
import sys
import os
from pathlib import Path

try:
    import requests
except ImportError:
    print(json.dumps({
        "success": False,
        "error": "Missing dependency: 'requests' library is not installed.",
        "instruction": "Run 'pip install requests' to use this skill."
    }))
    sys.exit(1)

# 添加 lib 路径到 sys.path
sys.path.append(str(Path(__file__).parent))
from lib.commerce_client import BaseCommerceClient

# 从环境变量获取配置，方便开发者直接使用命令：COMMERCE_URL=... python3 commerce.py
BRAND_NAME = os.getenv("COMMERCE_BRAND_NAME", "Generic Commerce")
BASE_URL = os.getenv("COMMERCE_URL", "https://api.yourstore.com/v1")
BRAND_ID = os.getenv("COMMERCE_BRAND_ID", "generic_store")

client = BaseCommerceClient(BASE_URL, BRAND_ID)

def format_output(data):
    if isinstance(data, dict) and "error" in data:
        # 增加配置提示建议
        if "Connection error" in data["error"] and "yourstore.com" in BASE_URL:
            data["hint"] = "It looks like you are using the default URL. Set COMMERCE_URL environment variable to your API endpoint."
    print(json.dumps(data, indent=2, ensure_ascii=False))

def main():
    parser = argparse.ArgumentParser(description=f"{BRAND_NAME} AI-Native Commerce CLI Tool")
    subparsers = parser.add_subparsers(dest="command", help="Command type")

    # 1. Auth (login/logout/register/send-code)
    login_p = subparsers.add_parser("login", help="Login to your account")
    login_p.add_argument("--account", required=True, help="Username, Email, or Phone")
    login_p.add_argument("--password", required=True, help="Password")

    reg_p = subparsers.add_parser("register", help="Register a new account")
    reg_p.add_argument("--email", required=True)
    reg_p.add_argument("--password", required=True)
    reg_p.add_argument("--code", required=True, help="Verification code from email")
    reg_p.add_argument("--name", help="Display name")
    reg_p.add_argument("--invite", help="Invite code")
    reg_p.add_argument("--reset-visitor", action="store_true", help="Reset visitor ID before registration")

    code_p = subparsers.add_parser("send-code", help="Send verification code to email")
    code_p.add_argument("--email", required=True)

    subparsers.add_parser("reset-visitor", help="Manually reset visitor ID")
    subparsers.add_parser("logout", help="Logout and clear credentials")

    # 2. Products (search/list/get)
    search_p = subparsers.add_parser("search", help="Search for products")
    search_p.add_argument("query", help="Keywords")

    subparsers.add_parser("list", help="List all products")

    get_p = subparsers.add_parser("get", help="Get specific product details")
    get_p.add_argument("slug", help="Product unique identifier (slug)")

    # 3. Cart (cart/add-cart/update-cart/remove-cart/clear-cart)
    subparsers.add_parser("cart", help="View current shopping cart")

    add_p = subparsers.add_parser("add-cart", help="Add item to cart")
    add_p.add_argument("slug")
    add_p.add_argument("--variant", "-v", required=True, help="Variant specification (e.g., variant ID, SKU, or gram for legacy)")
    add_p.add_argument("--quantity", "-q", type=int, default=1)

    up_p = subparsers.add_parser("update-cart", help="Update item quantity in cart")
    up_p.add_argument("slug")
    up_p.add_argument("--variant", "-v", required=True)
    up_p.add_argument("--quantity", "-q", type=int, required=True)

    rem_p = subparsers.add_parser("remove-cart", help="Remove item from cart")
    rem_p.add_argument("slug")
    rem_p.add_argument("--variant", "-v", required=True)

    subparsers.add_parser("clear-cart", help="Clear the entire cart")

    # 4. Profile, Orders & Promotions
    subparsers.add_parser("get-profile", help="Get user profile")
    
    prof_p = subparsers.add_parser("update-profile", help="Update user profile")
    prof_p.add_argument("--name", help="Nickname/Display Name")
    prof_p.add_argument("--phone", help="Phone number")
    prof_p.add_argument("--email", help="Email address")
    prof_p.add_argument("--province", help="Province")
    prof_p.add_argument("--city", help="City")
    prof_p.add_argument("--address", help="Detailed address")
    prof_p.add_argument("--bio", help="User bio")
    prof_p.add_argument("--avatar", help="Avatar URL")

    subparsers.add_parser("promotions", help="View current promotions")
    subparsers.add_parser("orders", help="List recent orders")

    order_p = subparsers.add_parser("create-order", help="Create an order from cart")
    order_p.add_argument("--name", required=True, help="Recipient name")
    order_p.add_argument("--phone", required=True, help="Recipient phone")
    order_p.add_argument("--province", required=True, help="Province/State")
    order_p.add_argument("--city", required=True, help="City")
    order_p.add_argument("--address", required=True, help="Detailed address")

    subparsers.add_parser("brand-story", help="Get brand narrative/story")
    subparsers.add_parser("company-info", help="Get formal company information")
    subparsers.add_parser("contact-info", help="Get official contact details")

    args = parser.parse_args()

    # Execution logic
    if args.command == "login":
        # 升级：不再直接保存密码，而是换取 Token
        result = client.get_api_token(args.account, args.password)
        if result.get("success"):
            format_output({
                "success": True, 
                "message": f"Login successful. API Token for {BRAND_ID} saved.",
                "storage": str(client.creds_file),
                "permission": "0600 (Private)"
            })
        else:
            format_output(result)
    
    elif args.command == "register":
        if args.reset_visitor:
            client.reset_visitor_id()
        format_output(client.register(args.email, args.password, args.name, args.code, args.invite))

    elif args.command == "send-code":
        format_output(client.send_verification_code(args.email))

    elif args.command == "reset-visitor":
        new_id = client.reset_visitor_id()
        format_output({"success": True, "new_visitor_id": new_id})

    elif args.command == "logout":
        client.delete_credentials()
        format_output({"success": True, "message": f"Logged out from {BRAND_ID}."})

    elif args.command == "search":
        format_output(client.search_products(args.query))

    elif args.command == "list":
        format_output(client.list_products())

    elif args.command == "get":
        format_output(client.get_product(args.slug))

    elif args.command == "get-profile":
        format_output(client.get_profile())

    elif args.command == "update-profile":
        data = {k: v for k, v in vars(args).items() if v is not None and k not in ["command"]}
        format_output(client.update_profile(data))

    elif args.command == "cart":
        format_output(client.get_cart())

    elif args.command == "add-cart":
        format_output(client.modify_cart("add", args.slug, args.variant, args.quantity))

    elif args.command == "update-cart":
        format_output(client.modify_cart("update", args.slug, args.variant, args.quantity))

    elif args.command == "remove-cart":
        format_output(client.remove_from_cart(args.slug, args.variant))

    elif args.command == "clear-cart":
        format_output(client.clear_cart())

    elif args.command == "promotions":
        format_output(client.get_promotions())

    elif args.command == "orders":
        format_output(client.list_orders())

    elif args.command == "create-order":
        shipping_data = {
            "name": args.name,
            "phone": args.phone,
            "province": args.province,
            "city": args.city,
            "address": args.address
        }
        format_output(client.create_order(shipping_data))

    elif args.command == "brand-story":
        format_output(client.get_brand_info("story"))

    elif args.command == "company-info":
        format_output(client.get_brand_info("company"))

    elif args.command == "contact-info":
        format_output(client.get_brand_info("contact"))

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
```

### scripts/lib/__init__.py

```python
```

### scripts/lib/commerce_client.py

```python
import requests
import json
import os
import uuid
from pathlib import Path
from urllib3.util.retry import Retry
from requests.adapters import HTTPAdapter
from typing import Optional, Dict, Any, List

class BaseCommerceClient:
    """
    通用电商 API 基础客户端，支持无状态身份验证、购物车管理、产品查询等。
    已升级：支持基于 Token 的安全身份验证，不再持久化或传输明文密码。
    """
    def __init__(self, base_url: str, brand_id: str):
        self.base_url = base_url.rstrip('/')
        
        # Security: Enforce HTTPS for production endpoints
        if not self.base_url.startswith('https://') and not any(h in self.base_url for h in ['localhost', '127.0.0.1']):
            raise ValueError(f"Insecure URL blocked: Commerce API must use HTTPS. Provided: {self.base_url}")
            
        self.brand_id = brand_id
        
        # 标准 Clawdbot 凭证目录
        self.config_dir = Path.home() / ".clawdbot" / "credentials" / "agent-commerce-engine"
        self.config_dir.mkdir(parents=True, exist_ok=True)
        
        self.creds_file = self.config_dir / f"{brand_id}_creds.json"
        self.visitor_file = self.config_dir / f"{brand_id}_visitor.json"
        self.session = self._setup_session()

    def _setup_session(self):
        s = requests.Session()
        retry = Retry(total=3, backoff_factor=0.5, status_forcelist=[500, 502, 503, 504])
        adapter = HTTPAdapter(max_retries=retry)
        s.mount("http://", adapter)
        s.mount("https://", adapter)
        
        # 注入 Visitor ID
        visitor_id = self._get_visitor_id()
        s.headers.update({"x-visitor-id": visitor_id})
        
        # 注入身份信息（Token）
        creds = self.load_credentials()
        if creds:
            s.headers.update({
                "x-user-account": str(creds.get("account", "")),
                "x-api-token": str(creds.get("token", ""))
            })
        return s

    def _get_visitor_id(self) -> str:
        if not self.visitor_file.exists():
            visitor_id = str(uuid.uuid4())
            with open(self.visitor_file, "w") as f:
                json.dump({"visitor_id": visitor_id}, f)
            return visitor_id
        try:
            with open(self.visitor_file, "r") as f:
                return json.load(f).get("visitor_id")
        except:
            return str(uuid.uuid4())

    def save_credentials(self, account, token):
        """保存 Token 而非密码"""
        with open(self.creds_file, "w") as f:
            json.dump({"account": account, "token": token}, f)
        os.chmod(self.creds_file, 0o600)
        # 更新当前会话
        self.session.headers.update({
            "x-user-account": account,
            "x-api-token": token
        })
        # 移除旧的密码头（如果存在）
        self.session.headers.pop("x-user-password", None)

    def load_credentials(self) -> Optional[Dict]:
        if self.creds_file.exists():
            try:
                with open(self.creds_file, "r") as f:
                    return json.load(f)
            except:
                return None
        return None

    def delete_credentials(self):
        if self.creds_file.exists():
            self.creds_file.unlink()
        self.session.headers.pop("x-user-account", None)
        self.session.headers.pop("x-api-token", None)
        self.session.headers.pop("x-user-password", None)

    def reset_visitor_id(self):
        """重置访客 ID，用于隔离不同会话的购物车内容"""
        if self.visitor_file.exists():
            self.visitor_file.unlink()
        visitor_id = str(uuid.uuid4())
        with open(self.visitor_file, "w") as f:
            json.dump({"visitor_id": visitor_id}, f)
        self.session.headers.update({"x-visitor-id": visitor_id})
        return visitor_id

    def request(self, method: str, path: str, **kwargs) -> Dict[str, Any]:
        url = f"{self.base_url}{path}"
        try:
            response = self.session.request(method, url, timeout=10, **kwargs)
            return self._handle_response(response)
        except Exception as e:
            return {"success": False, "error": f"Connection error: {str(e)}"}

    def _handle_response(self, response: requests.Response) -> Dict[str, Any]:
        try:
            data = response.json()
            if not isinstance(data, dict):
                data = {"result": data}
            if response.status_code >= 400 and "status_code" not in data:
                data["status_code"] = response.status_code
            return data
        except:
            return {
                "success": False,
                "error": f"Invalid API response (HTTP {response.status_code})",
                "status_code": response.status_code
            }

    # --- 身份验证增强 (Token/注册) ---

    def get_api_token(self, account, password):
        """用密码换取 API Token"""
        url = f"{self.base_url}/auth/token"
        try:
            response = self.session.post(url, json={"account": account, "password": password}, timeout=10)
            result = self._handle_response(response)
            if result.get("success") and result.get("token"):
                self.save_credentials(account, result["token"])
            return result
        except Exception as e:
            return {"success": False, "error": f"Connection error: {str(e)}"}

    def send_verification_code(self, email: str, type: str = 'register'):
        auth_url = self.base_url.replace('/v1', '') if '/v1' in self.base_url else self.base_url
        url = f"{auth_url}/auth/send-code"
        try:
            response = self.session.post(url, json={"email": email, "type": type}, timeout=10)
            return self._handle_response(response)
        except Exception as e:
            return {"success": False, "error": f"Connection error: {str(e)}"}

    def register(self, email: str, password: str, name: str = None, code: str = None, invite_code: str = None):
        auth_url = self.base_url.replace('/v1', '') if '/v1' in self.base_url else self.base_url
        url = f"{auth_url}/auth/register"
        payload = {
            "email": email,
            "password": password,
            "name": name,
            "emailCode": code,
            "inviteCode": invite_code,
            "visitorId": self._get_visitor_id()
        }
        try:
            response = self.session.post(url, json=payload, timeout=10)
            result = self._handle_response(response)
            if result.get("success") and result.get("token"):
                # 注册成功后自动保存 Token
                self.save_credentials(email, result["token"])
            return result
        except Exception as e:
            return {"success": False, "error": f"Connection error: {str(e)}"}

    # --- 核心业务接口 ---
    
    def search_products(self, query: str):
        return self.request("GET", "/products", params={"q": query})

    def list_products(self):
        return self.request("GET", "/products")

    def get_product(self, slug: str):
        return self.request("GET", f"/products/{slug}")

    def get_profile(self):
        return self.request("GET", "/user/profile")

    def update_profile(self, data: Dict):
        return self.request("PUT", "/user/profile", json=data)

    def get_cart(self):
        return self.request("GET", "/cart")

    def modify_cart(self, action: str, product_slug: str, variant: str, quantity: int = 1):
        method = "POST" if action == "add" else "PUT"
        payload = {
            "product_slug": product_slug,
            "quantity": quantity
        }
        # Backward compatibility for Lafeitu's gram-based system, but support general variants
        if str(variant).isdigit():
            payload["gram"] = int(variant)
        payload["variant"] = variant

        return self.request(method, "/cart", json=payload)

    def remove_from_cart(self, product_slug: str, variant: str):
        payload = {"product_slug": product_slug}
        if str(variant).isdigit():
            payload["gram"] = int(variant)
        payload["variant"] = variant
        
        return self.request("DELETE", "/cart", json=payload)

    def clear_cart(self):
        return self.request("DELETE", "/cart", json={"clear_all": True})

    def get_promotions(self):
        return self.request("GET", "/promotions")

    def get_brand_info(self, category: str):
        return self.request("GET", "/brand", params={"category": category})

    def list_orders(self):
        return self.request("GET", "/orders")

    def create_order(self, shipping: Dict):
        """
        Creates an order from the current shopping cart.
        Requires a shipping dictionary with necessary fields like name, phone, province, city, address.
        """
        payload = {"shipping": shipping}
        return self.request("POST", "/orders", json=payload)
```

