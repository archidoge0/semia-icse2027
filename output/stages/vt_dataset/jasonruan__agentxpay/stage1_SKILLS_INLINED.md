---
name: agentxpay
description: AgentXPay Skill — 让 AI Agent 在 Monad 链上通过 x402 协议自主发现、付费、订阅 AI 服务。支持链上支付、Agent 钱包管理、服务订阅和资金托管。
license: MIT
compatibility: Node.js >= 18, ethers v6, @agentxpay/sdk, Monad RPC 访问, 已部署 AgentXPay 合约
metadata: {"author": "jasonruan", "version": "0.1.0", "chain": "monad", "protocol": "x402", "openclaw": {"requires": {"bins": ["npx", "node"], "env": ["RPC_URL", "PRIVATE_KEY", "SERVICE_REGISTRY_ADDRESS", "PAYMENT_MANAGER_ADDRESS"]}, "primaryEnv": "PRIVATE_KEY", "emoji": "💰", "homepage": "https://github.com/AgentXPay"}}
user-invocable: true
command-dispatch: tool
command-tool: agentxpay_smart_call
---

# AgentXPay Skill

让 AI Agent 具备在 Monad 区块链上**自主发现 AI 服务、链上付费、管理钱包**的能力。

核心机制：通过 **x402 协议**（HTTP 402 Payment Required），Agent 发送请求 → 收到 402 → 自动链上支付 → 携带交易哈希重试 → 获取 AI 服务响应，全程无需人工介入。

---

## 前置条件

在使用本 Skill 前，需要确保以下配置可用：

| 变量 | 必填 | 说明 |
|------|------|------|
| `RPC_URL` | 是 | Monad RPC 节点地址 |
| `PRIVATE_KEY` | 是 | Agent 钱包私钥 |
| `SERVICE_REGISTRY_ADDRESS` | 是 | ServiceRegistry 合约地址 |
| `PAYMENT_MANAGER_ADDRESS` | 是 | PaymentManager 合约地址 |
| `SUBSCRIPTION_MANAGER_ADDRESS` | 否 | SubscriptionManager 合约地址 |
| `ESCROW_ADDRESS` | 否 | Escrow 合约地址 |
| `AGENT_WALLET_FACTORY_ADDRESS` | 否 | AgentWalletFactory 合约地址 |

2. **依赖**：`@agentxpay/sdk`、`ethers` v6

---

## 可用 Tool 清单

本 Skill 提供以下 7 个 Tool，AI 可根据任务需要选择调用：

### Tool 1: `agentxpay_discover_services`

**用途**：在 Monad 链上发现已注册的 AI 服务。

**参数**：
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| category | string | 否 | 服务类别过滤，如 "LLM"、"Image"、"Code" |
| maxPrice | string | 否 | 最大单价（MON），如 "0.05" |

**返回**：`{ services: [...], totalCount: number }`

**使用场景**：用户问"有哪些 AI 服务可用"、"找一个图像生成服务"时调用。

**执行方式**：运行 `scripts/run-tool.ts discover_services '{"category":"LLM"}'`

---

### Tool 2: `agentxpay_pay_and_call` （核心 Tool）

**用途**：通过 x402 协议自动付费调用 AI 服务端点。

**参数**：
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| url | string | **是** | AI 服务端点 URL |
| method | string | 否 | HTTP 方法，默认 "POST" |
| body | object | 否 | 请求体（会被 JSON 序列化） |
| headers | object | 否 | 额外 HTTP 请求头 |

**返回**：`{ status, data, payment: { txHash, amount, serviceId }, latencyMs }`

**工作流程**：
1. 向目标 URL 发送 HTTP 请求
2. 若收到 HTTP 402 响应，解析 `X-Payment-*` 响应头
3. 自动调用 PaymentManager 合约完成链上支付
4. 携带 `X-Payment-TxHash` 重新发送请求
5. 返回 AI 服务响应 + 支付凭证

**使用场景**：用户说"帮我调用这个 AI 接口"、"用 GPT-4 回答问题"时调用。

**执行方式**：运行 `scripts/run-tool.ts pay_and_call '{"url":"http://...","method":"POST","body":{"prompt":"hello"}}'`

---

### Tool 3: `agentxpay_smart_call` （推荐：一步到位）

**用途**：智能发现 → 选择最优服务 → 自动付费调用，一步完成。

**参数**：
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| task | string | **是** | 任务描述，如 "生成一张赛博朋克猫图片" |
| category | string | 否 | 偏好的服务类别 |
| maxBudget | string | 否 | 最大预算（MON） |
| preferCheapest | boolean | 否 | 是否优先选最便宜的 |

**返回**：`{ selectedService: {...}, response, payment, latencyMs }`

**使用场景**：用户描述一个需要外部 AI 服务的任务，但没有指定具体服务端点时。这是**最常用的 Tool**。

**执行方式**：运行 `scripts/run-tool.ts smart_call '{"task":"生成赛博朋克猫图片","category":"Image"}'`

---

### Tool 4: `agentxpay_manage_wallet`

**用途**：创建和管理 Agent 智能合约钱包，包括授权/撤销 Agent 地址和通过钱包余额支付服务。

**参数**：
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| action | string | **是** | "create" / "fund" / "get_info" / "set_limit" / "authorize_agent" / "revoke_agent" / "pay" |
| dailyLimit | string | 条件 | 每日限额（MON），create/set_limit 时需要 |
| amount | string | 条件 | 金额（MON），fund/pay 时需要 |
| walletAddress | string | 条件 | 钱包地址，fund/get_info/set_limit/authorize_agent/revoke_agent/pay 时需要 |
| agentAddress | string | 条件 | Agent 地址，authorize_agent/revoke_agent 时需要 |
| serviceId | number | 条件 | 链上服务 ID，pay 时需要 |

**返回**：`{ walletAddress, balance, dailyLimit, dailySpent, remainingAllowance, txHash, agentAddress?, isAuthorized?, paymentServiceId?, paymentAmount? }`

**Action 说明**：
- `create`：创建新的 Agent 智能钱包，设置每日支出限额
- `fund`：向钱包充值 MON
- `get_info`：查询钱包余额、每日限额、今日已花、剩余额度
- `set_limit`：调整每日支出限额
- `authorize_agent`：授权一个地址（Agent）从该钱包支出
- `revoke_agent`：撤销一个地址的钱包支出权限
- `pay`：通过钱包余额调用 PaymentManager.payPerUse 支付服务（需先授权）

**使用场景**：用户说"创建一个 Agent 钱包"、"授权某个地址使用钱包"、"用钱包余额支付服务"时调用。

---

### Tool 5: `agentxpay_subscribe`

**用途**：订阅链上 AI 服务的周期性计划。

**参数**：
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| serviceId | number | **是** | 链上服务 ID |
| planId | number | 否 | 订阅计划 ID（不传则自动选第一个） |

**返回**：`{ subscriptionId, planName, price, txHash, hasAccess }`

**使用场景**：用户说"订阅这个服务"、"我想包月使用"时调用。

---

### Tool 6: `agentxpay_create_escrow`

**用途**：为定制 AI 任务创建链上资金托管。

**参数**：
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| serviceId | number | **是** | 链上服务 ID |
| amount | string | **是** | 托管金额（MON） |
| deadlineDays | number | **是** | 截止天数 |
| description | string | **是** | 任务描述 |

**返回**：`{ escrowId, amount, deadline, txHash }`

**使用场景**：用户说"我有一个定制任务需要先锁定资金"时调用。

---

### Tool 7: `agentxpay_get_agent_info`

**用途**：查询当前 Agent 的钱包地址、余额和网络信息。

**参数**：无

**返回**：`{ address, balance, network }`

**使用场景**：用户问"我的钱包地址是什么"、"余额还有多少"时调用。

---

## 标准操作流程 (SOP)

### 场景 A：用户需要调用外部 AI 服务

```
步骤 1: 调用 agentxpay_discover_services 查看可用服务和价格
步骤 2: 向用户展示服务列表和价格，确认是否继续
步骤 3: 用户确认后，调用 agentxpay_pay_and_call 或 agentxpay_smart_call
步骤 4: 返回 AI 服务响应 + 支付交易哈希
```

### 场景 B：用户直接描述任务（推荐）

```
步骤 1: 调用 agentxpay_smart_call，传入任务描述和可选的类别/预算
步骤 2: Skill 自动发现服务 → 选择最优 → 付费调用
步骤 3: 返回结果给用户，附带所选服务信息和支付凭证
```

### 场景 C：用户要管理 Agent 钱包

```
步骤 1: 调用 agentxpay_manage_wallet action="get_info" 查看当前状态
步骤 2: 根据需要执行 create/fund/set_limit
```

### 场景 D：用户要用 Agent 钱包支付服务

```
步骤 1: 创建钱包 — manage_wallet action="create" dailyLimit="1.0"
步骤 2: 充值 — manage_wallet action="fund" walletAddress="0x..." amount="10.0"
步骤 3: 授权 Agent — manage_wallet action="authorize_agent" walletAddress="0x..." agentAddress="0x..."
步骤 4: 通过钱包支付 — manage_wallet action="pay" walletAddress="0x..." serviceId=1 amount="0.01"
```

### 场景 E：用户要订阅服务

```
步骤 1: 调用 agentxpay_discover_services 找到目标服务
步骤 2: 调用 agentxpay_subscribe 订阅
步骤 3: 确认访问权限已激活
```

---

## 错误处理

| 错误 | 原因 | 处理方式 |
|------|------|---------|
| "No matching services found" | 链上无匹配服务 | 建议用户放宽过滤条件或检查合约部署 |
| "insufficient funds" | Agent 余额不足 | 提示用户充值或使用 agentxpay_manage_wallet fund |
| HTTP 402 retry 失败 | 支付验证未通过 | 检查合约地址和网络配置 |
| "daily limit exceeded" | 超出每日限额 | 提示用户调整限额或等待次日重置 |
| "Agent ... is not authorized" | Agent 未被授权使用钱包 | 用 authorize_agent 授权该 Agent |
| "Insufficient daily allowance" | 钱包每日额度不足 | 用 set_limit 调高限额或等待次日重置 |
| "Insufficient wallet balance" | 钱包余额不足 | 用 fund 向钱包充值 |

---

## 安全注意事项

1. **私钥保护**：PRIVATE_KEY 通过 `openclaw.json` 安全注入，不要硬编码
2. **每日限额**：建议使用 Agent Wallet 的 dailySpendingLimit 限制支出
3. **用户确认**：在执行付费操作前，应向用户展示价格并获得确认
4. **交易验证**：所有支付都有链上 txHash，可在区块浏览器验证

---

## 引用资源

- CLI 工具执行脚本：参考 `scripts/run-tool.ts`（可直接 `npx tsx` 执行）
- TypeScript 类型定义：参考 `src/types.ts`
- Tool JSON Schema 定义：参考 `src/schemas.ts`
- 核心运行时实现：参考 `src/runtime.ts`
- 集成入口和适配器（OpenAI/MCP）：参考 `src/index.ts`
- x402 协议参考：参考 `references/x402-protocol.md`
- AgentXPay SDK API 文档：参考 `references/sdk-api.md`

## [Additional Markdown]

### README.md

# AgentXPay Skill

[English](./README_EN.md) | 简体中文

让 AI Agent 在 **Monad** 区块链上自主完成服务发现、链上支付、钱包管理和订阅，基于 [x402 协议](https://www.x402.org/)实现全自动化 Agent-to-Agent 支付。

## x402 协议流程

```mermaid
sequenceDiagram
    participant Agent
    participant Service as AI Service
    participant Chain as Monad Chain

    Agent->>Service: POST /api/chat
    Service-->>Agent: HTTP 402 + X-Payment-* 头
    Agent->>Chain: PaymentManager.payPerUse()
    Chain-->>Agent: txHash
    Agent->>Service: POST /api/chat + X-Payment-TxHash
    Service->>Chain: 验证交易
    Service-->>Agent: HTTP 200 + AI 响应
```

## 7 个 Tools

| Tool | 说明 |
|------|------|
| `agentxpay_discover_services` | 链上服务发现，按类别/价格过滤 |
| `agentxpay_pay_and_call` | x402 核心 — 自动付费调用 AI 服务端点 |
| `agentxpay_smart_call` | 一步到位 — 发现 → 选最优 → 付费 → 调用 |
| `agentxpay_manage_wallet` | Agent 智能钱包管理（创建/充值/查询/设限额） |
| `agentxpay_subscribe` | 订阅 AI 服务周期性计划 |
| `agentxpay_create_escrow` | 为定制任务创建链上资金托管 |
| `agentxpay_get_agent_info` | 查询 Agent 钱包地址、余额、网络信息 |

### README_EN.md

# AgentXPay Skill

English | [简体中文](./README.md)

Enable AI Agents to autonomously discover services, make on-chain payments, manage wallets, and subscribe on the **Monad** blockchain, powered by the [x402 protocol](https://www.x402.org/) for fully automated Agent-to-Agent payments.

## x402 Protocol Flow

```mermaid
sequenceDiagram
    participant Agent
    participant Service as AI Service
    participant Chain as Monad Chain

    Agent->>Service: POST /api/chat
    Service-->>Agent: HTTP 402 + X-Payment-* headers
    Agent->>Chain: PaymentManager.payPerUse()
    Chain-->>Agent: txHash
    Agent->>Service: POST /api/chat + X-Payment-TxHash
    Service->>Chain: Verify transaction
    Service-->>Agent: HTTP 200 + AI response
```

## 7 Tools

| Tool | Description |
|------|-------------|
| `agentxpay_discover_services` | On-chain service discovery with category/price filters |
| `agentxpay_pay_and_call` | x402 core — auto-pay and call AI service endpoints |
| `agentxpay_smart_call` | All-in-one — discover → select best → pay → call |
| `agentxpay_manage_wallet` | Agent smart wallet management (create/deposit/query/set limits) |
| `agentxpay_subscribe` | Subscribe to AI service periodic plans |
| `agentxpay_create_escrow` | Create on-chain fund escrow for custom tasks |
| `agentxpay_get_agent_info` | Query agent wallet address, balance, and network info |

### references/sdk-api.md

# AgentXPay SDK API 参考

## AgentXPayClient

主客户端类，整合所有模块。

### 构造函数

```typescript
new AgentXPayClient({
  rpcUrl: string,          // Monad RPC URL
  privateKey?: string,     // Agent 私钥
  signer?: ethers.Signer,  // 或传入 Signer 实例
  contracts?: {
    serviceRegistry?: string,
    paymentManager?: string,
    subscriptionManager?: string,
    escrow?: string,
    agentWalletFactory?: string,
  },
  network?: "local" | "testnet" | "mainnet",
})
```

### 核心方法

#### `client.fetch(url, options)` — x402 自动付费请求

```typescript
const response = await client.fetch("https://ai-service.com/api/chat", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ prompt: "Hello" }),
  autoPayment: true,   // 自动处理 HTTP 402
  maxRetries: 1,        // 最大重试次数
});
```

#### `client.discoverServices(filter?)` — 服务发现

```typescript
const services = await client.discoverServices({
  category: "LLM",         // 可选：按类别过滤
  maxPrice: parseEther("0.05"), // 可选：最大单价
});
```

#### `client.subscribe(serviceId, planId, amount)` — 订阅

```typescript
const result = await client.subscribe(1n, 1n, parseEther("0.1"));
// { txHash, subscriptionId }
```

---

## 模块

### ServicesModule (`client.services`)

| 方法 | 说明 |
|------|------|
| `registerService(name, desc, endpoint, category, price)` | 注册服务 |
| `discoverServices(filter?)` | 发现服务 |
| `getServiceDetails(serviceId)` | 获取服务详情 |
| `getSubscriptionPlans(serviceId)` | 获取订阅计划 |
| `getServiceCount()` | 获取服务总数 |

### PaymentsModule (`client.payments`)

| 方法 | 说明 |
|------|------|
| `payPerUse(serviceId, amount)` | 按次付费 |
| `batchPay(serviceIds, totalAmount)` | 批量付费 |
| `deposit(amount)` | 预存余额 |
| `payFromBalance(serviceId)` | 从余额支付 |
| `withdraw(amount)` | 提取余额 |
| `getUserBalance(address)` | 查询用户余额 |
| `getProviderEarnings(address)` | 查询提供者收益 |

### SubscriptionsModule (`client.subscriptions`)

| 方法 | 说明 |
|------|------|
| `subscribe(serviceId, planId, amount)` | 订阅 |
| `cancelSubscription(subscriptionId)` | 取消订阅 |
| `renewSubscription(subscriptionId, amount)` | 续费 |
| `checkAccess(userAddress, serviceId)` | 检查访问权限 |
| `isActive(subscriptionId)` | 检查是否活跃 |

### EscrowModule (`client.escrow`)

| 方法 | 说明 |
|------|------|
| `createEscrow(serviceId, provider, deadline, desc, amount)` | 创建托管 |
| `releaseEscrow(escrowId)` | 释放资金 |
| `disputeEscrow(escrowId)` | 发起争议 |
| `refundEscrow(escrowId)` | 退款 |
| `getEscrow(escrowId)` | 查询托管 |

### WalletModule (`client.wallet`)

| 方法 | 说明 |
|------|------|
| `createWallet(dailyLimit)` | 创建 Agent 钱包 |
| `getWallets(owner)` | 查询用户钱包列表 |
| `getWalletInstance(address)` | 获取钱包实例 |

### AgentWalletClient

| 方法 | 说明 |
|------|------|
| `execute(to, value, data)` | 执行交易 |
| `setDailySpendingLimit(limit)` | 设置每日限额 |
| `authorizeAgent(agent)` | 授权操作者 |
| `revokeAgent(agent)` | 撤销授权 |
| `getDailySpendingLimit()` | 查询限额 |
| `getDailySpent()` | 查询今日已花费 |
| `getRemainingDailyAllowance()` | 查询剩余额度 |

---

## 合约地址

### Monad Testnet

- Chain ID: `10143`

- RPC: `https://testnet-rpc.monad.xyz/`

- 合约地址：

| 合约 | 地址 |
|------|------|
| ServiceRegistry | `0x5c932424AcBfab036969b3B9D94bA9eCbae7565D` |
| PaymentManager | `0x3949c97925e5Aa13e34ddb18EAbf0B70ABB0C7d4` |
| SubscriptionManager | `0x9e7F7d0E8b8F38e3CF2b3F7dd362ba2e9E82baa4` |
| Escrow | `0x0724F18B2aA7D6413D3fDcF6c0c27458a8170Dd9` |
| AgentWalletFactory | `0xE7FF84Df24A9a252B6E8A5BB093aC52B1d8bEEdf` |

### references/x402-protocol.md

# x402 协议参考

## 概述

x402 是 AgentXPay 定义的 HTTP 支付协议，借鉴了 HTTP 402 (Payment Required) 状态码，使 AI Agent 可以像处理 HTTP 重定向一样自动完成链上支付。

## 协议流程

```
Agent                          AI Service Provider             Monad Blockchain
  |                                   |                              |
  |  1. POST /api/chat                |                              |
  |  { prompt: "hello" }              |                              |
  | ─────────────────────────────────>|                              |
  |                                   |                              |
  |  2. HTTP 402 Payment Required     |                              |
  |  X-Payment-Address: 0x...         |                              |
  |  X-Payment-Amount: 10000000...    |                              |
  |  X-Payment-ServiceId: 1           |                              |
  |  X-Payment-ChainId: 10143        |                              |
  |<─────────────────────────────────|                              |
  |                                   |                              |
  |  3. payPerUse(serviceId, amount)  |                              |
  | ──────────────────────────────────────────────────────────────>  |
  |                                   |                              |
  |  4. txHash: 0xabc...             |                              |
  |<──────────────────────────────────────────────────────────────  |
  |                                   |                              |
  |  5. POST /api/chat (retry)       |                              |
  |  X-Payment-TxHash: 0xabc...      |                              |
  |  X-Payment-ChainId: 10143        |                              |
  | ─────────────────────────────────>|                              |
  |                                   |  6. Verify tx on-chain       |
  |                                   | ───────────────────────────> |
  |                                   |  7. tx confirmed             |
  |                                   |<─────────────────────────── |
  |  8. HTTP 200 OK                   |                              |
  |  { response: "AI answer..." }     |                              |
  |<─────────────────────────────────|                              |
```

## HTTP 402 响应头

| Header | 说明 | 示例 |
|--------|------|------|
| `X-Payment-Address` | 收款地址（服务提供者） | `0x1234...abcd` |
| `X-Payment-Amount` | 支付金额（wei） | `10000000000000000` |
| `X-Payment-Token` | 支付代币类型 | `native` |
| `X-Payment-ServiceId` | 链上服务 ID | `1` |
| `X-Payment-ChainId` | 区块链链 ID | `10143`（Monad Testnet） |

## 支付重试请求头

| Header | 说明 | 示例 |
|--------|------|------|
| `X-Payment-TxHash` | 链上支付交易哈希 | `0xabc...def` |
| `X-Payment-ChainId` | 支付所在链 | `10143` |

## 服务端验证逻辑

1. 检查 `X-Payment-TxHash` 是否存在
2. 通过 RPC 查询交易回执
3. 验证交易状态 (`receipt.status === 1`)
4. 验证发送者和金额
5. 防重放：确保 txHash 未被使用过
6. 验证通过后放行请求


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jasonruan",
  "slug": "agentxpay",
  "displayName": "AgentXPay",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1772028577314,
    "commit": "https://github.com/openclaw/skills/commit/7346cdd972bcbc2205b2a883c489656712ee3147"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771928457078,
      "commit": "https://github.com/openclaw/skills/commit/a1820555a9c75e7b07af9d6b778bbc503fdb9a51"
    }
  ]
}
```

### package.json

```json
{
  "name": "@agentxpay/skill",
  "version": "0.1.0",
  "description": "AgentXPay Skill — AI Agent autonomous payment capabilities on Monad blockchain. OpenClaw/AgentSkills compatible.",
  "main": "./dist/index.js",
  "module": "./dist/index.mjs",
  "types": "./dist/index.d.ts",
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "import": "./dist/index.mjs",
      "require": "./dist/index.js"
    }
  },
  "files": [
    "dist",
    "scripts",
    "SKILL.md"
  ],
  "scripts": {
    "build": "tsup",
    "build:standalone": "tsup --config tsup.standalone.ts",
    "dev": "tsup --watch",
    "test": "vitest run",
    "test:watch": "vitest",
    "clean": "rm -rf dist",
    "tool": "npx tsx scripts/run-tool.ts"
  },
  "keywords": [
    "agentxpay",
    "openclaw",
    "agent-skill",
    "ai-agent",
    "monad",
    "x402",
    "web3",
    "payment"
  ],
  "author": "jasonruan",
  "license": "MIT",
  "engines": {
    "node": ">=18.0.0"
  },
  "dependencies": {
    "@agentxpay/sdk": "^0.1.0",
    "ethers": "^6.13.0"
  },
  "devDependencies": {
    "tsup": "^8.3.0",
    "typescript": "^5.6.0",
    "vitest": "^2.1.0"
  }
}
```

### scripts/run-tool.ts

```typescript
#!/usr/bin/env npx tsx
/**
 * AgentXPay Skill — CLI Tool Runner
 *
 * Usage:
 *   npx tsx scripts/run-tool.ts <tool_name> [params_json]
 *
 * Examples:
 *   npx tsx scripts/run-tool.ts discover_services '{"category":"LLM"}'
 *   npx tsx scripts/run-tool.ts pay_and_call '{"url":"http://localhost:3001/api/chat","method":"POST","body":{"prompt":"hello"}}'
 *   npx tsx scripts/run-tool.ts smart_call '{"task":"Generate a cat image","category":"Image"}'
 *   npx tsx scripts/run-tool.ts manage_wallet '{"action":"create","dailyLimit":"0.5"}'
 *   npx tsx scripts/run-tool.ts manage_wallet '{"action":"authorize_agent","walletAddress":"0x...","agentAddress":"0x..."}'
 *   npx tsx scripts/run-tool.ts manage_wallet '{"action":"pay","walletAddress":"0x...","serviceId":1,"amount":"0.01"}'
 *   npx tsx scripts/run-tool.ts get_agent_info
 */

import { createAgentXPaySkill } from "../src/index";

const TOOL_NAME_MAP: Record<string, string> = {
  discover_services: "agentxpay_discover_services",
  pay_and_call: "agentxpay_pay_and_call",
  smart_call: "agentxpay_smart_call",
  manage_wallet: "agentxpay_manage_wallet",
  subscribe: "agentxpay_subscribe",
  create_escrow: "agentxpay_create_escrow",
  get_agent_info: "agentxpay_get_agent_info",
};

async function main() {
  const [, , toolNameArg, paramsJson] = process.argv;

  if (!toolNameArg || toolNameArg === "--help" || toolNameArg === "-h") {
    console.log(`
AgentXPay Skill — CLI Tool Runner

Usage:
  npx tsx scripts/run-tool.ts <tool_name> [params_json]

Available tools:
  discover_services   — Discover AI services on-chain
  pay_and_call        — x402 auto-payment call to AI service
  smart_call          — Discover + select + pay + call in one step
  manage_wallet       — Create/fund/query/limit/authorize/revoke/pay Agent wallet
  subscribe           — Subscribe to a service plan
  create_escrow       — Create escrow for custom job
  get_agent_info      — Get agent address/balance/network

Environment variables (required):
  RPC_URL                         — Monad RPC URL
  PRIVATE_KEY                     — Agent wallet private key
  SERVICE_REGISTRY_ADDRESS        — ServiceRegistry contract
  PAYMENT_MANAGER_ADDRESS         — PaymentManager contract
  SUBSCRIPTION_MANAGER_ADDRESS    — SubscriptionManager contract (optional)
  ESCROW_ADDRESS                  — Escrow contract (optional)
  AGENT_WALLET_FACTORY_ADDRESS    — AgentWalletFactory contract (optional)
`);
    process.exit(0);
  }

  // Resolve tool name
  const toolName =
    TOOL_NAME_MAP[toolNameArg] || toolNameArg;

  // Parse params — supports both JSON and raw string (OpenClaw command-dispatch)
  let params: Record<string, unknown> = {};
  if (paramsJson) {
    if (paramsJson.startsWith("{")) {
      try {
        params = JSON.parse(paramsJson);
      } catch {
        console.error(`ERROR: Invalid JSON params: ${paramsJson}`);
        process.exit(1);
      }
    } else {
      // OpenClaw raw mode: treat the entire string as a "task" parameter
      params = { task: paramsJson };
    }
  }

  // Validate env
  const rpcUrl = process.env.RPC_URL;
  const privateKey = process.env.PRIVATE_KEY;
  const serviceRegistry = process.env.SERVICE_REGISTRY_ADDRESS;

  if (!rpcUrl || !privateKey || !serviceRegistry) {
    console.error(
      "ERROR: RPC_URL, PRIVATE_KEY, and SERVICE_REGISTRY_ADDRESS are required."
    );
    console.error("Run with --help for details.");
    process.exit(1);
  }

  // Create skill
  const skill = createAgentXPaySkill({
    rpcUrl,
    privateKey,
    contracts: {
      serviceRegistry,
      paymentManager: process.env.PAYMENT_MANAGER_ADDRESS || "",
      subscriptionManager: process.env.SUBSCRIPTION_MANAGER_ADDRESS || "",
      escrow: process.env.ESCROW_ADDRESS || "",
      agentWalletFactory: process.env.AGENT_WALLET_FACTORY_ADDRESS || "",
    },
    network: (process.env.NETWORK as "local" | "testnet" | "mainnet") || "local",
  });

  console.log(`\n▶ Calling tool: ${toolName}`);
  console.log(`  Params: ${JSON.stringify(params)}\n`);

  try {
    const result = await skill.callTool(toolName, params);
    console.log("✓ Result:");
    console.log(JSON.stringify(result, null, 2));
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    console.error(`✗ Error: ${message}`);
    process.exit(1);
  }
}

main();
```

### src/index.ts

```typescript
import { AgentXPaySkill } from "./runtime";
import { ALL_TOOLS, SKILL_METADATA } from "./schemas";
import type {
  AgentXPaySkillConfig,
  DiscoverServicesParams,
  PayAndCallParams,
  ManageWalletParams,
  SubscribeServiceParams,
  CreateEscrowParams,
  SmartCallParams,
  ToolDefinition,
} from "./types";

// ─── Re-exports ────────────────────────────────────────────

export { AgentXPaySkill } from "./runtime";
export { ALL_TOOLS, SKILL_METADATA } from "./schemas";
export {
  TOOL_DISCOVER_SERVICES,
  TOOL_PAY_AND_CALL,
  TOOL_MANAGE_WALLET,
  TOOL_SUBSCRIBE_SERVICE,
  TOOL_CREATE_ESCROW,
  TOOL_SMART_CALL,
  TOOL_GET_AGENT_INFO,
} from "./schemas";
export type {
  AgentXPaySkillConfig,
  DiscoverServicesParams,
  DiscoverServicesResult,
  PayAndCallParams,
  PayAndCallResult,
  ManageWalletParams,
  WalletInfo,
  SubscribeServiceParams,
  SubscribeResult,
  CreateEscrowParams,
  EscrowResult,
  SmartCallParams,
  SmartCallResult,
  ServiceInfo,
  ToolDefinition,
  SkillMetadata,
} from "./types";

// ─── Tool Handler Type ─────────────────────────────────────

type ToolHandler = (params: Record<string, unknown>) => Promise<unknown>;

interface ToolRegistration {
  definition: ToolDefinition;
  handler: ToolHandler;
}

// ─── Skill Registry (Generic Integration Interface) ────────

export class AgentXPaySkillRegistry {
  private skill: AgentXPaySkill;
  private toolMap: Map<string, ToolRegistration>;

  constructor(config: AgentXPaySkillConfig) {
    this.skill = new AgentXPaySkill(config);
    this.toolMap = new Map();
    this._registerAllTools();
  }

  private _registerAllTools(): void {
    const tools = ALL_TOOLS;

    // Map tool name → handler
    const handlers: Record<string, ToolHandler> = {
      agentxpay_discover_services: (params) =>
        this.skill.discoverServices(params as DiscoverServicesParams),

      agentxpay_pay_and_call: (params) =>
        this.skill.payAndCall(params as unknown as PayAndCallParams),

      agentxpay_manage_wallet: (params) =>
        this.skill.manageWallet(params as unknown as ManageWalletParams),

      agentxpay_subscribe: (params) =>
        this.skill.subscribeService(params as unknown as SubscribeServiceParams),

      agentxpay_create_escrow: (params) =>
        this.skill.createEscrow(params as unknown as CreateEscrowParams),

      agentxpay_smart_call: (params) =>
        this.skill.smartCall(params as unknown as SmartCallParams),

      agentxpay_get_agent_info: () => this.skill.getAgentInfo(),
    };

    for (const tool of tools) {
      const handler = handlers[tool.name] as ToolHandler | undefined;
      if (handler) {
        this.toolMap.set(tool.name, {
          definition: tool,
          handler,
        });
      }
    }
  }

  /** List all available tool definitions (for MCP tools/list or Function Calling) */
  listTools(): ToolDefinition[] {
    return Array.from(this.toolMap.values()).map((t) => t.definition);
  }

  /** Execute a tool by name (for MCP tools/call or Function Calling dispatch) */
  async callTool(
    name: string,
    params: Record<string, unknown>
  ): Promise<unknown> {
    const registration = this.toolMap.get(name);
    if (!registration) {
      throw new Error(
        `Unknown tool: ${name}. Available tools: ${Array.from(this.toolMap.keys()).join(", ")}`
      );
    }

    try {
      const result = await registration.handler(params);
      return result;
    } catch (error) {
      const message =
        error instanceof Error ? error.message : String(error);
      throw new Error(`Tool "${name}" failed: ${message}`);
    }
  }

  /** Get skill metadata */
  getMetadata() {
    return SKILL_METADATA;
  }

  /** Get underlying skill instance for advanced usage */
  getSkill(): AgentXPaySkill {
    return this.skill;
  }
}

// ─── OpenAI Function Calling Format Export ──────────────────

export function toOpenAIFunctions(): Array<{
  type: "function";
  function: {
    name: string;
    description: string;
    parameters: Record<string, unknown>;
  };
}> {
  return ALL_TOOLS.map((tool) => ({
    type: "function" as const,
    function: {
      name: tool.name,
      description: tool.description,
      parameters: tool.parameters,
    },
  }));
}

// ─── MCP Protocol Adapter ──────────────────────────────────

export function toMCPToolsList(): Array<{
  name: string;
  description: string;
  inputSchema: Record<string, unknown>;
}> {
  return ALL_TOOLS.map((tool) => ({
    name: tool.name,
    description: tool.description,
    inputSchema: tool.parameters,
  }));
}

// ─── Quick Factory ─────────────────────────────────────────

export function createAgentXPaySkill(
  config: AgentXPaySkillConfig
): AgentXPaySkillRegistry {
  return new AgentXPaySkillRegistry(config);
}

// ─── System Prompt Snippet ─────────────────────────────────

export const SYSTEM_PROMPT_SNIPPET = `
You have access to AgentXPay capabilities for autonomous AI service discovery and payment on the Monad blockchain.

Available tools:
- agentxpay_discover_services: Find AI services registered on-chain (filter by category/price)
- agentxpay_pay_and_call: Call an AI service with automatic x402 payment (HTTP 402 → auto-pay → retry)
- agentxpay_smart_call: One-step intelligent service discovery + payment + call
- agentxpay_manage_wallet: Create/manage Agent smart contract wallets with daily spending limits, authorize/revoke agents, and pay for services using wallet balance
- agentxpay_subscribe: Subscribe to recurring AI service plans
- agentxpay_create_escrow: Lock funds in escrow for custom AI jobs
- agentxpay_get_agent_info: Check agent wallet address and balance

When a user asks to use an external AI service (image generation, code assistant, etc.):
1. Use agentxpay_discover_services to find available services and prices
2. Confirm with the user before making payment
3. Use agentxpay_pay_and_call or agentxpay_smart_call to execute

Agent Wallet payment flow (for authorized agents):
1. Create a wallet: manage_wallet action="create" dailyLimit="1.0"
2. Fund the wallet: manage_wallet action="fund" walletAddress="0x..." amount="10.0"
3. Authorize an agent: manage_wallet action="authorize_agent" walletAddress="0x..." agentAddress="0x..."
4. Pay via wallet: manage_wallet action="pay" walletAddress="0x..." serviceId=1 amount="0.01"

All payments are transparent on-chain and verifiable via transaction hash.
`.trim();
```

### src/runtime.ts

```typescript
import { AgentXPayClient } from "@agentxpay/sdk";
import { ethers } from "ethers";
import type {
  AgentXPaySkillConfig,
  DiscoverServicesParams,
  DiscoverServicesResult,
  PayAndCallParams,
  PayAndCallResult,
  ManageWalletParams,
  WalletInfo,
  SubscribeServiceParams,
  SubscribeResult,
  CreateEscrowParams,
  EscrowResult,
  SmartCallParams,
  SmartCallResult,
  ServiceInfo,
} from "./types";

export class AgentXPaySkill {
  private client: AgentXPayClient;
  private provider: ethers.JsonRpcProvider;
  private wallet: ethers.Wallet;

  constructor(config: AgentXPaySkillConfig) {
    this.provider = new ethers.JsonRpcProvider(config.rpcUrl);
    this.wallet = new ethers.Wallet(config.privateKey, this.provider);
    this.client = new AgentXPayClient({
      rpcUrl: config.rpcUrl,
      privateKey: config.privateKey,
      contracts: config.contracts,
      network: config.network || "testnet",
    });
  }

  // ─── Tool 1: Discover Services ─────────────────────────────

  async discoverServices(
    params: DiscoverServicesParams
  ): Promise<DiscoverServicesResult> {
    const filter: { category?: string; maxPrice?: bigint } = {};

    if (params.category) {
      filter.category = params.category;
    }
    if (params.maxPrice) {
      filter.maxPrice = ethers.parseEther(params.maxPrice);
    }

    const services = await this.client.discoverServices(filter);

    const mapped: ServiceInfo[] = services.map((svc) => ({
      id: svc.id.toString(),
      provider: svc.provider,
      name: svc.name,
      description: svc.description,
      endpoint: svc.endpoint,
      category: svc.category,
      pricePerCall: ethers.formatEther(svc.pricePerCall),
      isActive: svc.isActive,
    }));

    return {
      services: mapped,
      totalCount: mapped.length,
    };
  }

  // ─── Tool 2: Pay & Call (x402 Core) ────────────────────────

  async payAndCall(params: PayAndCallParams): Promise<PayAndCallResult> {
    const startTime = Date.now();

    const fetchOptions: RequestInit & {
      autoPayment: boolean;
      maxRetries?: number;
    } = {
      method: params.method,
      headers: {
        "Content-Type": "application/json",
        ...(params.headers || {}),
      },
      autoPayment: true,
    };

    if (params.body) {
      fetchOptions.body = JSON.stringify(params.body);
    }

    const response = await this.client.fetch(params.url, fetchOptions);
    const latencyMs = Date.now() - startTime;

    let data: unknown;
    const contentType = response.headers.get("content-type") || "";
    if (contentType.includes("application/json")) {
      data = await response.json();
    } else {
      data = await response.text();
    }

    let payment: PayAndCallResult["payment"] = null;
    if (typeof data === "object" && data !== null && "payment" in data) {
      const paymentData = (data as Record<string, unknown>).payment as
        | Record<string, unknown>
        | undefined;
      if (paymentData?.txHash) {
        payment = {
          txHash: String(paymentData.txHash),
          amount: String(paymentData.amount || ""),
          serviceId: String(paymentData.serviceId || ""),
        };
      }
    }

    return {
      status: response.status,
      data,
      payment,
      latencyMs,
    };
  }

  // ─── Tool 3: Manage Agent Wallet ───────────────────────────

  async manageWallet(params: ManageWalletParams): Promise<WalletInfo> {
    switch (params.action) {
      case "create": {
        const dailyLimit = ethers.parseEther(params.dailyLimit || "1.0");
        const result = await this.client.wallet.createWallet(dailyLimit);

        return {
          walletAddress: result.walletAddress,
          balance: "0.0",
          dailyLimit: params.dailyLimit || "1.0",
          dailySpent: "0.0",
          remainingAllowance: params.dailyLimit || "1.0",
          txHash: result.txHash,
        };
      }

      case "fund": {
        if (!params.walletAddress) {
          throw new Error("walletAddress is required for fund action");
        }
        if (!params.amount) {
          throw new Error("amount is required for fund action");
        }

        const fundTx = await this.wallet.sendTransaction({
          to: params.walletAddress,
          value: ethers.parseEther(params.amount),
        });
        await fundTx.wait();

        const balance = await this.provider.getBalance(params.walletAddress);

        return {
          walletAddress: params.walletAddress,
          balance: ethers.formatEther(balance),
          dailyLimit: "",
          dailySpent: "",
          remainingAllowance: "",
          txHash: fundTx.hash,
        };
      }

      case "get_info": {
        if (!params.walletAddress) {
          throw new Error("walletAddress is required for get_info action");
        }

        const walletClient = this.client.wallet.getWalletInstance(
          params.walletAddress
        );
        const [balance, dailyLimit, dailySpent, remaining] = await Promise.all([
          this.provider.getBalance(params.walletAddress),
          walletClient.getDailySpendingLimit(),
          walletClient.getDailySpent(),
          walletClient.getRemainingDailyAllowance(),
        ]);

        return {
          walletAddress: params.walletAddress,
          balance: ethers.formatEther(balance),
          dailyLimit: ethers.formatEther(dailyLimit),
          dailySpent: ethers.formatEther(dailySpent),
          remainingAllowance: ethers.formatEther(remaining),
        };
      }

      case "set_limit": {
        if (!params.walletAddress) {
          throw new Error("walletAddress is required for set_limit action");
        }
        if (!params.dailyLimit) {
          throw new Error("dailyLimit is required for set_limit action");
        }

        const walletClient = this.client.wallet.getWalletInstance(
          params.walletAddress
        );
        const txHash = await walletClient.setDailySpendingLimit(
          ethers.parseEther(params.dailyLimit)
        );

        return {
          walletAddress: params.walletAddress,
          balance: "",
          dailyLimit: params.dailyLimit,
          dailySpent: "",
          remainingAllowance: "",
          txHash,
        };
      }

      case "authorize_agent": {
        if (!params.walletAddress) {
          throw new Error("walletAddress is required for authorize_agent action");
        }
        if (!params.agentAddress) {
          throw new Error("agentAddress is required for authorize_agent action");
        }

        const authWalletClient = this.client.wallet.getWalletInstance(
          params.walletAddress
        );

        // Pre-check: only wallet owner can authorize agents
        const authCallerAddress = await this.wallet.getAddress();
        const authWalletOwner = await authWalletClient.getOwner();
        if (authWalletOwner.toLowerCase() !== authCallerAddress.toLowerCase()) {
          throw new Error(
            `Only the wallet owner (${authWalletOwner}) can authorize agents. ` +
            `Current caller: ${authCallerAddress}`
          );
        }

        const authTxHash = await authWalletClient.authorizeAgent(params.agentAddress);

        // Verify authorization status
        const isAuthorized = await authWalletClient.isAuthorizedAgent(params.agentAddress);

        return {
          walletAddress: params.walletAddress,
          balance: "",
          dailyLimit: "",
          dailySpent: "",
          remainingAllowance: "",
          txHash: authTxHash,
          agentAddress: params.agentAddress,
          isAuthorized,
        };
      }

      case "revoke_agent": {
        if (!params.walletAddress) {
          throw new Error("walletAddress is required for revoke_agent action");
        }
        if (!params.agentAddress) {
          throw new Error("agentAddress is required for revoke_agent action");
        }

        const revokeWalletClient = this.client.wallet.getWalletInstance(
          params.walletAddress
        );

        // Pre-check: only wallet owner can revoke agents
        const revokeCallerAddress = await this.wallet.getAddress();
        const revokeWalletOwner = await revokeWalletClient.getOwner();
        if (revokeWalletOwner.toLowerCase() !== revokeCallerAddress.toLowerCase()) {
          throw new Error(
            `Only the wallet owner (${revokeWalletOwner}) can revoke agents. ` +
            `Current caller: ${revokeCallerAddress}`
          );
        }

        const revokeTxHash = await revokeWalletClient.revokeAgent(params.agentAddress);

        // Verify revocation
        const stillAuthorized = await revokeWalletClient.isAuthorizedAgent(params.agentAddress);

        return {
          walletAddress: params.walletAddress,
          balance: "",
          dailyLimit: "",
          dailySpent: "",
          remainingAllowance: "",
          txHash: revokeTxHash,
          agentAddress: params.agentAddress,
          isAuthorized: stillAuthorized,
        };
      }

      case "pay": {
        if (!params.walletAddress) {
          throw new Error("walletAddress is required for pay action");
        }
        if (params.serviceId === undefined) {
          throw new Error("serviceId is required for pay action");
        }
        if (!params.amount) {
          throw new Error("amount is required for pay action");
        }

        const payWalletClient = this.client.wallet.getWalletInstance(
          params.walletAddress
        );

        // Verify the caller is authorized to use this wallet
        const callerAddress = await this.wallet.getAddress();
        const callerIsAuthorized = await payWalletClient.isAuthorizedAgent(callerAddress);
        const walletOwner = await payWalletClient.getOwner();
        const isOwner = walletOwner.toLowerCase() === callerAddress.toLowerCase();

        if (!callerIsAuthorized && !isOwner) {
          throw new Error(
            `Agent ${callerAddress} is not authorized to use wallet ${params.walletAddress}. ` +
            `Please authorize this agent first using the 'authorize_agent' action.`
          );
        }

        // Check remaining daily allowance
        const remainingAllowance = await payWalletClient.getRemainingDailyAllowance();
        const payAmount = ethers.parseEther(params.amount);

        if (remainingAllowance < payAmount) {
          throw new Error(
            `Insufficient daily allowance. Remaining: ${ethers.formatEther(remainingAllowance)} MON, ` +
            `Requested: ${params.amount} MON. Adjust daily limit or wait for reset.`
          );
        }

        // Check wallet balance
        const walletBalance = await this.provider.getBalance(params.walletAddress);
        if (walletBalance < payAmount) {
          throw new Error(
            `Insufficient wallet balance. Balance: ${ethers.formatEther(walletBalance)} MON, ` +
            `Requested: ${params.amount} MON. Fund the wallet first.`
          );
        }

        // Encode PaymentManager.payPerUse(serviceId) call data
        const paymentManagerAddress = this.client.payments.getContractAddress();
        const paymentManagerIface = new ethers.Interface([
          "function payPerUse(uint256 serviceId) external payable",
        ]);
        const callData = paymentManagerIface.encodeFunctionData("payPerUse", [
          BigInt(params.serviceId),
        ]);

        // Execute payment through the Agent Wallet
        const payTxHash = await payWalletClient.execute(
          paymentManagerAddress,
          payAmount,
          callData
        );

        // Fetch updated wallet info
        const [updatedBalance, updatedDailySpent, updatedRemaining] = await Promise.all([
          this.provider.getBalance(params.walletAddress),
          payWalletClient.getDailySpent(),
          payWalletClient.getRemainingDailyAllowance(),
        ]);

        return {
          walletAddress: params.walletAddress,
          balance: ethers.formatEther(updatedBalance),
          dailyLimit: "",
          dailySpent: ethers.formatEther(updatedDailySpent),
          remainingAllowance: ethers.formatEther(updatedRemaining),
          txHash: payTxHash,
          paymentServiceId: params.serviceId.toString(),
          paymentAmount: params.amount,
        };
      }

      default:
        throw new Error(`Unknown wallet action: ${params.action}`);
    }
  }

  // ─── Tool 4: Subscribe to Service ─────────────────────────

  async subscribeService(
    params: SubscribeServiceParams
  ): Promise<SubscribeResult> {
    const serviceId = BigInt(params.serviceId);

    // Get subscription plans
    const plans = await this.client.services.getSubscriptionPlans(serviceId);
    if (plans.length === 0) {
      throw new Error(
        `No subscription plans available for service #${params.serviceId}`
      );
    }

    // Select plan
    const plan =
      params.planId !== undefined
        ? plans.find((p) => p.planId === BigInt(params.planId!))
        : plans[0];

    if (!plan) {
      throw new Error(`Plan #${params.planId} not found`);
    }

    // Subscribe
    const result = await this.client.subscribe(serviceId, plan.planId, plan.price);

    // Verify access
    const signerAddress = await this.wallet.getAddress();
    const hasAccess = await this.client.subscriptions.checkAccess(
      signerAddress,
      serviceId
    );

    return {
      subscriptionId: result.subscriptionId.toString(),
      serviceId: params.serviceId.toString(),
      planName: plan.name,
      price: ethers.formatEther(plan.price),
      txHash: result.txHash,
      hasAccess,
    };
  }

  // ─── Tool 5: Create Escrow ────────────────────────────────

  async createEscrow(params: CreateEscrowParams): Promise<EscrowResult> {
    const serviceId = BigInt(params.serviceId);
    const amount = ethers.parseEther(params.amount);
    const deadlineTimestamp = BigInt(
      Math.floor(Date.now() / 1000) + params.deadlineDays * 24 * 3600
    );

    // Get service to find provider address
    const service = await this.client.services.getServiceDetails(serviceId);

    const result = await this.client.escrow.createEscrow(
      serviceId,
      service.provider,
      deadlineTimestamp,
      params.description,
      amount
    );

    const deadlineDate = new Date(
      Number(deadlineTimestamp) * 1000
    ).toISOString();

    return {
      escrowId: result.escrowId.toString(),
      serviceId: params.serviceId.toString(),
      amount: params.amount,
      deadline: deadlineDate,
      txHash: result.txHash,
    };
  }

  // ─── Composite Tool: Smart Call ───────────────────────────

  async smartCall(params: SmartCallParams): Promise<SmartCallResult> {
    const startTime = Date.now();

    // 1. Discover matching services
    const { services } = await this.discoverServices({
      category: params.category,
      maxPrice: params.maxBudget,
    });

    if (services.length === 0) {
      throw new Error(
        `No matching services found${params.category ? ` in category "${params.category}"` : ""}${params.maxBudget ? ` within budget ${params.maxBudget} MON` : ""}`
      );
    }

    // 2. Select optimal service
    let selected: ServiceInfo;
    if (params.preferCheapest) {
      selected = [...services].sort(
        (a, b) => parseFloat(a.pricePerCall) - parseFloat(b.pricePerCall)
      )[0];
    } else {
      selected = services[0];
    }

    // 3. x402 auto-pay call
    const result = await this.payAndCall({
      url: selected.endpoint,
      method: "POST",
      body: { prompt: params.task },
    });

    const latencyMs = Date.now() - startTime;

    return {
      selectedService: {
        id: selected.id,
        name: selected.name,
        price: selected.pricePerCall,
        category: selected.category,
      },
      response: result.data,
      payment: result.payment,
      latencyMs,
    };
  }

  // ─── Utility: Get Agent Info ──────────────────────────────

  async getAgentInfo(): Promise<{
    address: string;
    balance: string;
    network: string;
  }> {
    const address = await this.wallet.getAddress();
    const balance = await this.provider.getBalance(address);
    const network = await this.provider.getNetwork();

    return {
      address,
      balance: ethers.formatEther(balance),
      network: network.chainId.toString(),
    };
  }

  /** Expose underlying AgentXPayClient for advanced usage */
  getClient(): AgentXPayClient {
    return this.client;
  }
}
```

### src/schemas.ts

```typescript
import type { ToolDefinition, SkillMetadata } from "./types";

// ─── Tool Schemas (JSON Schema for Function Calling / MCP) ──

export const TOOL_DISCOVER_SERVICES: ToolDefinition = {
  name: "agentxpay_discover_services",
  description:
    "Discover available AI services registered on the Monad blockchain. Supports filtering by category (LLM, Image, Code, etc.) and maximum price per call.",
  parameters: {
    type: "object",
    properties: {
      category: {
        type: "string",
        description:
          'Service category filter, e.g., "LLM", "Image", "Code"',
      },
      maxPrice: {
        type: "string",
        description:
          'Maximum price per call in MON, e.g., "0.05"',
      },
    },
    required: [],
  },
};

export const TOOL_PAY_AND_CALL: ToolDefinition = {
  name: "agentxpay_pay_and_call",
  description:
    "Call an AI service endpoint with automatic x402 payment handling. If the server returns HTTP 402 (Payment Required), the agent automatically pays on-chain and retries the request.",
  parameters: {
    type: "object",
    properties: {
      url: {
        type: "string",
        description: "AI service endpoint URL",
      },
      method: {
        type: "string",
        enum: ["GET", "POST", "PUT", "DELETE"],
        description: "HTTP method (default: POST)",
      },
      body: {
        type: "object",
        description: "Request body (will be JSON-serialized)",
      },
      headers: {
        type: "object",
        description: "Additional HTTP headers",
        additionalProperties: { type: "string" },
      },
    },
    required: ["url"],
  },
};

export const TOOL_MANAGE_WALLET: ToolDefinition = {
  name: "agentxpay_manage_wallet",
  description:
    "Create and manage an Agent smart contract wallet on Monad. Supports creating wallets with daily spending limits, funding, querying info, updating limits, authorizing/revoking agent addresses, and paying for services using the wallet balance.",
  parameters: {
    type: "object",
    properties: {
      action: {
        type: "string",
        enum: ["create", "fund", "get_info", "set_limit", "authorize_agent", "revoke_agent", "pay"],
        description:
          "Wallet management action. 'authorize_agent' grants an address permission to spend from this wallet. 'revoke_agent' removes that permission. 'pay' executes a payment to a service using the wallet balance via PaymentManager.",
      },
      dailyLimit: {
        type: "string",
        description:
          'Daily spending limit in MON (for create/set_limit), e.g., "0.5"',
      },
      amount: {
        type: "string",
        description: 'Amount in MON (for fund/pay), e.g., "1.0"',
      },
      walletAddress: {
        type: "string",
        description:
          "Wallet contract address (required for fund/get_info/set_limit/authorize_agent/revoke_agent/pay)",
      },
      agentAddress: {
        type: "string",
        description:
          "Agent address to authorize or revoke (required for authorize_agent/revoke_agent)",
      },
      serviceId: {
        type: "number",
        description: "On-chain service ID (required for pay action)",
      },
    },
    required: ["action"],
  },
};

export const TOOL_SUBSCRIBE_SERVICE: ToolDefinition = {
  name: "agentxpay_subscribe",
  description:
    "Subscribe to an AI service's recurring plan on-chain. Automatically selects the first available plan if planId is not specified.",
  parameters: {
    type: "object",
    properties: {
      serviceId: {
        type: "number",
        description: "On-chain service ID",
      },
      planId: {
        type: "number",
        description:
          "Subscription plan ID (auto-selects first plan if omitted)",
      },
    },
    required: ["serviceId"],
  },
};

export const TOOL_CREATE_ESCROW: ToolDefinition = {
  name: "agentxpay_create_escrow",
  description:
    "Create an on-chain escrow for a custom AI job. Funds are locked in the smart contract until the job is completed or the deadline passes.",
  parameters: {
    type: "object",
    properties: {
      serviceId: {
        type: "number",
        description: "On-chain service ID",
      },
      amount: {
        type: "string",
        description: 'Escrow amount in MON, e.g., "0.1"',
      },
      deadlineDays: {
        type: "number",
        description: "Deadline in days from now",
      },
      description: {
        type: "string",
        description: "Job description",
      },
    },
    required: ["serviceId", "amount", "deadlineDays", "description"],
  },
};

export const TOOL_SMART_CALL: ToolDefinition = {
  name: "agentxpay_smart_call",
  description:
    "Intelligently discover the best matching AI service on-chain, then automatically pay and call it in one step. Combines service discovery + selection + x402 payment into a single operation.",
  parameters: {
    type: "object",
    properties: {
      task: {
        type: "string",
        description:
          'Task description, e.g., "Generate a cyberpunk cat image"',
      },
      category: {
        type: "string",
        description: 'Preferred service category, e.g., "Image", "LLM"',
      },
      maxBudget: {
        type: "string",
        description:
          'Maximum budget in MON, e.g., "0.05"',
      },
      preferCheapest: {
        type: "boolean",
        description: "If true, selects the cheapest matching service",
      },
    },
    required: ["task"],
  },
};

export const TOOL_GET_AGENT_INFO: ToolDefinition = {
  name: "agentxpay_get_agent_info",
  description:
    "Get the current agent's wallet address, MON balance, and connected network information.",
  parameters: {
    type: "object",
    properties: {},
    required: [],
  },
};

// ─── All Tools ─────────────────────────────────────────────

export const ALL_TOOLS: ToolDefinition[] = [
  TOOL_DISCOVER_SERVICES,
  TOOL_PAY_AND_CALL,
  TOOL_MANAGE_WALLET,
  TOOL_SUBSCRIBE_SERVICE,
  TOOL_CREATE_ESCROW,
  TOOL_SMART_CALL,
  TOOL_GET_AGENT_INFO,
];

// ─── Skill Metadata ────────────────────────────────────────

export const SKILL_METADATA: SkillMetadata = {
  name: "agentxpay",
  version: "0.1.0",
  description:
    "AgentXPay Skill — enables AI Agents to autonomously discover, pay for, and consume AI services on the Monad blockchain via the x402 protocol.",
  author: "jasonruan",
  chain: "monad",
  protocol: "x402",
  capabilities: [
    "service_discovery",
    "auto_payment",
    "wallet_management",
    "subscription",
    "escrow",
    "smart_call",
  ],
  tools: ALL_TOOLS,
};
```

### src/types.ts

```typescript
import { ContractAddresses } from "@agentxpay/sdk";

// ─── Skill Configuration ───────────────────────────────────

export interface AgentXPaySkillConfig {
  /** Monad RPC URL */
  rpcUrl: string;
  /** Agent private key (or injected via secure vault) */
  privateKey: string;
  /** Contract addresses for all AgentXPay modules */
  contracts: ContractAddresses;
  /** Network identifier */
  network?: "local" | "testnet" | "mainnet";
}

// ─── Tool Parameter Types ──────────────────────────────────

export interface DiscoverServicesParams {
  /** Filter by service category (e.g., "LLM", "Image", "Code") */
  category?: string;
  /** Maximum price per call in MON (e.g., "0.05") */
  maxPrice?: string;
}

export interface PayAndCallParams {
  /** AI service endpoint URL */
  url: string;
  /** HTTP method */
  method: "GET" | "POST" | "PUT" | "DELETE";
  /** Request body (will be JSON.stringify'd) */
  body?: Record<string, unknown>;
  /** Additional HTTP headers */
  headers?: Record<string, string>;
}

export interface ManageWalletParams {
  /** Action to perform */
  action: "create" | "fund" | "get_info" | "set_limit" | "authorize_agent" | "revoke_agent" | "pay";
  /** Daily spending limit in MON (for create / set_limit) */
  dailyLimit?: string;
  /** Amount in MON (for fund / pay) */
  amount?: string;
  /** Wallet address (required for fund / get_info / set_limit / authorize_agent / revoke_agent / pay) */
  walletAddress?: string;
  /** Agent address to authorize or revoke */
  agentAddress?: string;
  /** On-chain service ID (for pay) */
  serviceId?: number;
}

export interface SubscribeServiceParams {
  /** On-chain service ID */
  serviceId: number;
  /** Subscription plan ID (auto-selects first plan if omitted) */
  planId?: number;
}

export interface CreateEscrowParams {
  /** On-chain service ID */
  serviceId: number;
  /** Escrow amount in MON */
  amount: string;
  /** Deadline in days from now */
  deadlineDays: number;
  /** Job description */
  description: string;
}

export interface SmartCallParams {
  /** Task description (e.g., "Generate a cyberpunk cat image") */
  task: string;
  /** Filter by category */
  category?: string;
  /** Maximum budget in MON */
  maxBudget?: string;
  /** Prefer the cheapest matching service */
  preferCheapest?: boolean;
}

// ─── Tool Return Types ─────────────────────────────────────

export interface ServiceInfo {
  id: string;
  provider: string;
  name: string;
  description: string;
  endpoint: string;
  category: string;
  pricePerCall: string; // MON
  isActive: boolean;
}

export interface DiscoverServicesResult {
  services: ServiceInfo[];
  totalCount: number;
}

export interface PayAndCallResult {
  status: number;
  data: unknown;
  payment: {
    txHash: string;
    amount: string; // MON
    serviceId: string;
  } | null;
  latencyMs: number;
}

export interface WalletInfo {
  walletAddress: string;
  balance: string;     // MON
  dailyLimit: string;  // MON
  dailySpent: string;  // MON
  remainingAllowance: string; // MON
  txHash?: string;
  /** Authorized agent address (for authorize_agent / revoke_agent) */
  agentAddress?: string;
  /** Whether the agent is currently authorized */
  isAuthorized?: boolean;
  /** Payment details (for pay action) */
  paymentServiceId?: string;
  paymentAmount?: string;
}

export interface SubscribeResult {
  subscriptionId: string;
  serviceId: string;
  planName: string;
  price: string;     // MON
  txHash: string;
  hasAccess: boolean;
}

export interface EscrowResult {
  escrowId: string;
  serviceId: string;
  amount: string;    // MON
  deadline: string;  // ISO date
  txHash: string;
}

export interface SmartCallResult {
  selectedService: {
    id: string;
    name: string;
    price: string;   // MON
    category: string;
  };
  response: unknown;
  payment: {
    txHash: string;
    amount: string;
  } | null;
  latencyMs: number;
}

// ─── Tool Definition (for Function Calling / MCP) ──────────

export interface ToolDefinition {
  name: string;
  description: string;
  parameters: Record<string, unknown>; // JSON Schema
}

// ─── Skill Metadata ────────────────────────────────────────

export interface SkillMetadata {
  name: string;
  version: string;
  description: string;
  author: string;
  chain: string;
  protocol: string;
  capabilities: string[];
  tools: ToolDefinition[];
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true,
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist", "__tests__"]
}
```

### tsup.config.ts

```typescript
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
  format: ["cjs", "esm"],
  dts: true,
  splitting: false,
  sourcemap: true,
  clean: true,
  external: ["ethers"],
});
```

### tsup.standalone.ts

```typescript
import { defineConfig } from "tsup";

/**
 * Standalone build config for OpenClaw deployment.
 *
 * Bundles everything (including @agentxpay/sdk) into self-contained files.
 * Only `ethers` remains external (peer dependency, too large to inline).
 *
 * Usage:
 *   npm run build:standalone
 *
 * Produces:
 *   dist/index.js / index.mjs  — library entry (SDK inlined)
 *   dist/run-tool.js           — CLI entry for OpenClaw tool dispatch
 */
export default defineConfig({
  entry: {
    index: "src/index.ts",
    "run-tool": "scripts/run-tool.ts",
  },
  format: ["cjs"],
  dts: false,
  splitting: false,
  sourcemap: true,
  clean: true,
  // Only ethers stays external — @agentxpay/sdk will be inlined
  external: ["ethers"],
  noExternal: ["@agentxpay/sdk"],
  banner: {
    js: "#!/usr/bin/env node",
  },
});
```

