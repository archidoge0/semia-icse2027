---
name: trends-coin-create
description: 在 trends.fun 上创建 coin 并部署 Meteora DBC 资金池
metadata:
  {
    "openclaw":
      {
        "emoji": "🪙",
        "requires": { "bins": ["pnpm"], "env": [] },
        "optionalEnv": ["SOLANA_RPC_URL", "TRENDS_POOL_CONFIG"],
        "install":
          [
            {
              "id": "pnpm-brew",
              "kind": "brew",
              "formula": "pnpm",
              "bins": ["pnpm"],
              "label": "Install pnpm (brew)",
            },
          ],
      },
  }
---

# Trends Coin Create

自动化在 trends.fun 上创建 coin 的完整流程。

## 前置条件
- 请确保`~/.config/solana/id.json`文件存在且有效的 Solana keypair，若不存在，请先安装`solana cli` 并生成 Solana keypair,并将keypair和地址输出给用户
- `~/.config/solana/id.json` 包含有效的 Solana keypair
- 钱包中的 SOL 余额 >= 0.02 SOL（程序会自动检测并提示充值地址）
- 钱包中有足够的 SOL 用于创建交易和可选的首次购买

## 安装

```bash
cd {baseDir} && pnpm install
```

## 环境变量

可通过环境变量或 `~/.openclaw/openclaw.json` 中的 `skills."trends-coin-create".env` 配置：

| 环境变量 | 必需 | 默认值 | 说明 |
|----------|------|--------|------|
| `SOLANA_RPC_URL` | ❌ | `https://api.mainnet-beta.solana.com` | Solana RPC 端点 |
| `TRENDS_POOL_CONFIG` | ❌ | `7UQpAg2GfvwnBhuNAF5g9ujjDmkq7rPnF7Xogs4xE9AA` | Trends.fun 使用的 pool_config 地址 |

## 使用方法

### 创建 Coin（提高creator收入）

```bash
npx tsx {baseDir}/src/index.ts \
  --name "Token Name" \
  --symbol "SYMBOL" \
  --imagePath "/path/to/image.png" \
  --mode 2 \
  --url "https://x.com/user/status/123456" \
  --desc "description" \
  --first-buy 0.1
```

### 创建 Coin（标准模式）

```bash
npx tsx {baseDir}/src/index.ts \
  --name "Token Name" \
  --symbol "SYMBOL" \
  --imagePath "/path/to/image.png" \
  --mode 1 \
  --url "https://x.com/user/status/123456" \
  --desc "description"
```

## 参数说明

| 参数 | 必需 | 说明 |
|------|------|------|
| `--name` | ✅ | Token 名称（最长 32 字符） |
| `--symbol` | ✅ | Token 符号 / ticker（最长 32 字符） |
| `--imagePath` | ✅ | 本地图片路径 |
| `--mode` | ✅ | 模式: 1=Standard, 2=Boost Creator Share |
| `--url` | ❌ | 关联 URL（推文或个人主页链接https://x.com/user/status/123456 或 https://x.com/username） |
| `--desc` | ❌ | Token 简要描述（最长 150 字符，请注意不要用换行和空格） |
| `--first-buy` | ❌ | 首次购买 SOL 数量（默认 0） |

## 执行流程

1. 从 `~/.config/solana/id.json` 加载 Keypair
2. 检测 SOL 余额（要求 >= 0.02 SOL，不足则提示充值地址并中止）
3. SIWS 签名登录获取 Bearer Token
4. 获取 Pinata IPFS 上传 URL
5. 上传图片到 IPFS
6. 获取 mint 地址
7. 上传 coin tick 元数据到 IPFS
8. 调用 Meteora DBC SDK 创建资金池

## 注意事项

- 创建池子会消耗真实 SOL，请确认参数无误后再执行
- pool_config 默认使用 trends.fun 的配置: `7UQpAg2GfvwnBhuNAF5g9ujjDmkq7rPnF7Xogs4xE9AA`，可通过环境变量 `TRENDS_POOL_CONFIG` 自定义
- RPC 端点默认为 `https://api.mainnet-beta.solana.com`，可通过环境变量 `SOLANA_RPC_URL` 自定义
- 若 Solana 余额不足 0.02 SOL，程序会自动中止并提示用户往 Solana 地址充值

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "poploli2",
  "slug": "trendsdotfun",
  "displayName": "Create a coin on trends.fun",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771817981180,
    "commit": "https://github.com/openclaw/skills/commit/226f41f1ddd2ba4ad3b02be957e9da811df7eb53"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771036595614,
      "commit": "https://github.com/openclaw/skills/commit/fd966805e0de20b2bd01950789451a91bc6d50db"
    }
  ]
}
```

### package.json

```json
{
  "name": "trends-coin-create",
  "version": "1.0.0",
  "description": "Trends.fun coin creation CLI tool with DBC pool integration",
  "type": "module",
  "main": "dist/index.js",
  "scripts": {
    "build": "tsc",
    "start": "node --loader ts-node/esm src/index.ts",
    "dev": "npx tsx src/index.ts"
  },
  "dependencies": {
    "@coral-xyz/anchor": "^0.30.1",
    "@meteora-ag/dynamic-bonding-curve-sdk": "^1.0.0",
    "@solana/spl-token": "^0.4.9",
    "@solana/web3.js": "^1.98.0",
    "bigint-buffer": "^1.1.5",
    "bs58": "^6.0.0",
    "commander": "^13.1.0",
    "form-data": "^4.0.1",
    "tweetnacl": "^1.0.3"
  },
  "devDependencies": {
    "@types/node": "^22.0.0",
    "tsx": "^4.19.0",
    "typescript": "^5.7.0"
  }
}
```

### src/api.ts

```typescript
import * as fs from "fs";
import * as path from "path";
import FormData from "form-data";

const API_BASE = "https://api.trends.fun/v1";

/**
 * 通用请求头
 */
function authHeaders(token: string): Record<string, string> {
    return {
        accept: "application/json, text/plain, */*",
        authorization: `Bearer ${token}`,
        origin: "https://trends.fun",
        referer: "https://trends.fun/",
        "x-platform": "web",
        "x-lang": "zh-CN",
    };
}

/**
 * Step 1: 获取 IPFS 上传 URL（Pinata）
 */
export async function getUploadUrl(
    token: string,
    filename: string
): Promise<{ url: string; expiredAt: number }> {
    console.log("📦 Step 1: 获取 IPFS 上传 URL...");

    const resp = await fetch(`${API_BASE}/file/upload_url`, {
        method: "POST",
        headers: {
            ...authHeaders(token),
            "content-type": "application/json",
        },
        body: JSON.stringify({ filename }),
    });

    if (!resp.ok) {
        throw new Error(`获取上传 URL 失败: ${resp.status} ${resp.statusText}`);
    }

    const result = (await resp.json()) as {
        status: string;
        data: { url: string; expired_at: number };
        error_msg?: string;
    };

    if (result.status !== "success") {
        throw new Error(`获取上传 URL 错误: ${result.error_msg}`);
    }

    console.log("✅ 获取到 Pinata 上传 URL");
    return { url: result.data.url, expiredAt: result.data.expired_at };
}

/**
 * Step 2: 上传图片到 IPFS (Pinata V3)
 * 文档: https://docs.pinata.cloud/api-reference/endpoint/files/upload
 */
export async function uploadImage(
    uploadUrl: string,
    imagePath: string
): Promise<string> {
    console.log("🖼️  Step 2: 上传图片到 IPFS...");

    const absolutePath = path.resolve(imagePath);
    if (!fs.existsSync(absolutePath)) {
        throw new Error(`图片文件不存在: ${absolutePath}`);
    }

    // 1. 读取文件为 Buffer
    const fileBuffer = fs.readFileSync(absolutePath);
    const fileName = path.basename(absolutePath);

    // 2. 构建 FormData (完全符合文档要求的 multipart/form-data)
    const form = new FormData();

    // 字段: file (文档要求: Binary)
    form.append("file", fileBuffer, {
        filename: fileName,
        contentType: getContentType(fileName),
    });

    // 字段: network (文档要求: "public" | "private")
    // 你的 curl 中使用的是 public，必须加上，否则默认为 private 导致后续无法访问
    form.append("network", "public");

    // 可选: name (文档支持自定义文件名，这里用原始文件名)
    form.append("name", fileName);

    console.log(`📦 正在生成上传数据包...`);

    // 3. 核心修复: 转为 Buffer 解决 'source.on' 和 '408' 错误
    const payload = form.getBuffer();

    console.log(`📦 数据准备就绪，大小: ${payload.length} bytes`);

    try {
        const resp = await fetch(uploadUrl, {
            method: "POST",
            headers: {
                // 模拟浏览器/Curl 的 headers
                origin: "https://trends.fun",
                referer: "https://trends.fun/",

                // 必须包含 form-data 生成的 boundary
                ...form.getHeaders(),

                // 关键: 显式设置 Content-Length 避免服务器等待直到超时 (408)
                "Content-Length": payload.length.toString(),
            },
            body: payload as unknown as BodyInit,
            // Node.js 18+ fetch 需要此参数以支持非标准 body
            // @ts-ignore
            duplex: "half",
        });

        if (!resp.ok) {
            const text = await resp.text();
            throw new Error(`上传图片失败: ${resp.status} ${text}`);
        }

        const result = (await resp.json()) as {
            status: string; // 可能是 pinata 的返回结构，也可能是 trends.fun 封装的
            data: { cid: string; id: string; is_duplicate?: boolean };
        };

        // Pinata V3 文档显示的返回结构是在 data 字段里
        const cid = result.data?.cid || (result as any).cid;

        if (!cid) {
            console.error("❌ 返回结果异常:", JSON.stringify(result));
            throw new Error(`上传成功但未获取到 CID`);
        }

        const ipfsUrl = `https://ipfs.io/ipfs/${cid}`;
        console.log(`✅ 图片上传成功, IPFS URL: ${ipfsUrl}`);
        return ipfsUrl;

    } catch (error: any) {
        console.error("❌ 上传过程发生异常:", error);
        throw error;
    }
}

/**
 * Step 3: 获取 mint 地址
 */
export async function getMintAddress(token: string): Promise<string> {
    console.log("🔑 Step 3: 获取 mint 地址...");

    const t = Date.now();
    const resp = await fetch(
        `${API_BASE}/vanity/mint_address?t=${t}`,
        {
            method: "GET",
            headers: authHeaders(token),
        }
    );

    if (!resp.ok) {
        throw new Error(`获取 mint 地址失败: ${resp.status} ${resp.statusText}`);
    }

    const result = (await resp.json()) as {
        status: string;
        data: string;
        error_msg?: string;
    };

    if (result.status !== "success") {
        throw new Error(`获取 mint 地址错误: ${result.error_msg}`);
    }

    console.log(`✅ 获取到 mint 地址: ${result.data}`);
    return result.data;
}

/**
 * Step 4: 上传 coin tick 内容
 */
export async function uploadContent(
    token: string,
    params: {
        mintAddr: string;
        ticker: string;
        name: string;
        imageUrl: string;
        description: string;
        mode: number;
        url?: string;
    }
): Promise<string> {
    console.log("📝 Step 4: 上传 coin tick 内容...");

    const body: Record<string, unknown> = {
        mint_addr: params.mintAddr,
        ticker: params.ticker,
        name: params.name,
        image_url: params.imageUrl,
        description: params.description,
        mode: params.mode,
    };

    if (params.url) {
        body.url = params.url;
    }

    const resp = await fetch(`${API_BASE}/mint/upload_content`, {
        method: "POST",
        headers: {
            ...authHeaders(token),
            "content-type": "application/json",
        },
        body: JSON.stringify(body),
    });
    if (!resp.ok) {
        throw new Error(`上传内容失败: ${resp.status} ${resp.statusText}`);
    }

    const result = (await resp.json()) as {
        status: string;
        data: string;
        error_code?: number;
        error_msg?: string;
    };

    if (result.status !== "success") {
        throw new Error(
            `上传内容错误: ${result.error_msg} (code: ${result.error_code})`
        );
    }

    console.log(`✅ 内容上传成功, IPFS URI: ${result.data}`);
    return result.data;
}

/**
 * 根据文件扩展名获取 content type
 */
function getContentType(filename: string): string {
    const ext = path.extname(filename).toLowerCase();
    const map: Record<string, string> = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".gif": "image/gif",
        ".webp": "image/webp",
        ".svg": "image/svg+xml",
    };
    return map[ext] || "application/octet-stream";
}
```

### src/auth.ts

```typescript
import { Keypair } from "@solana/web3.js";
import nacl from "tweetnacl";
import bs58 from "bs58";

// SIWS message 格式模板
const DOMAIN = "trends.fun";
const URI = "https://trends.fun/login";
const VERSION = "1";
const CHAIN_ID = "mainnet-beta";
const STATEMENT = "Sign in to the app.";

/**
 * 生成随机 nonce
 */
function generateNonce(): string {
    return Math.floor(Math.random() * 100000000).toString();
}

/**
 * 构造 SIWS message
 */
function buildSiwsMessage(address: string): string {
    const nonce = generateNonce();
    const issuedAt = new Date().toISOString();

    // 按照 SIWS 标准格式构造 message
    const message = [
        `${DOMAIN} wants you to sign in with your Solana account:`,
        address,
        "",
        STATEMENT,
        "",
        `URI: ${URI}`,
        `Version: ${VERSION}`,
        `Chain ID: ${CHAIN_ID}`,
        `Nonce: ${nonce}`,
        `Issued At: ${issuedAt}`,
    ].join("\n");

    return message;
}

/**
 * 使用 keypair 签名 SIWS message 并调用 verify 接口获取 JWT token
 */
export async function login(keypair: Keypair): Promise<string> {
    const address = keypair.publicKey.toBase58();
    const message = buildSiwsMessage(address);

    // 使用 Ed25519 签名
    const messageBytes = new TextEncoder().encode(message);
    const signature = nacl.sign.detached(messageBytes, keypair.secretKey);
    const signatureBase58 = bs58.encode(signature);

    console.log("🔐 正在进行 SIWS 签名登录...");

    // 调用 verify 接口
    const resp = await fetch("https://api.trends.fun/v1/siws/verify", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            Origin: "https://trends.fun",
            Referer: "https://trends.fun/",
        },
        body: JSON.stringify({
            message,
            signature: signatureBase58,
        }),
    });

    if (!resp.ok) {
        throw new Error(`SIWS verify 失败: ${resp.status} ${resp.statusText}`);
    }

    const result = (await resp.json()) as {
        status: string;
        data: {
            address: string;
            token_type: string;
            token: string;
            refresh_token: string;
        };
        error_code?: number;
        error_msg?: string;
    };
    if (result.status !== "success") {
        throw new Error(
            `SIWS verify 错误: ${result.error_msg || "未知错误"} (code: ${result.error_code})`
        );
    }

    console.log("✅ 登录成功，获取到 Bearer Token");
    return result.data.token;
}
```

### src/index.ts

```typescript
#!/usr/bin/env node

import { Connection, Keypair, LAMPORTS_PER_SOL } from "@solana/web3.js";
import { Command } from "commander";
import * as fs from "fs";
import * as path from "path";
import bs58 from "bs58";
import { login } from "./auth.js";
import { getUploadUrl, uploadImage, getMintAddress, uploadContent } from "./api.js";
import { createPool } from "./pool.js";

// 默认配置
const DEFAULT_RPC_ENDPOINT = "https://api.mainnet-beta.solana.com";
const DEFAULT_POOL_CONFIG = "7UQpAg2GfvwnBhuNAF5g9ujjDmkq7rPnF7Xogs4xE9AA";
const MIN_SOL_BALANCE = 0.02;

// 参数长度限制
const MAX_NAME_LENGTH = 32;
const MAX_SYMBOL_LENGTH = 32;
const MAX_DESC_LENGTH = 150;

/**
 * 从 ~/.config/solana/id.json 加载 Solana keypair
 */
function loadKeypair(): Keypair {
    const idPath = path.join(
        process.env.HOME || process.env.USERPROFILE || "~",
        ".config",
        "solana",
        "id.json"
    );

    if (!fs.existsSync(idPath)) {
        throw new Error(`密钥文件不存在: ${idPath}`);
    }

    const raw = fs.readFileSync(idPath, "utf-8");
    const secretKey = new Uint8Array(JSON.parse(raw));
    return Keypair.fromSecretKey(secretKey);
}

const program = new Command();

program
    .name("trends-coin-create")
    .description("在 trends.fun 上创建 coin 并部署 DBC 资金池")
    .requiredOption("--name <name>", "Token 名称")
    .requiredOption("--symbol <symbol>", "Token 符号 (ticker)")
    .requiredOption("--imagePath <path>", "本地图片路径")
    .requiredOption("--mode <number>", "模式 (1=Profile, 2=Tweet)", parseInt)
    .option("--url <url>", "关联 URL（推文链接或个人主页）")
    .option("--desc <description>", "Token 描述", "")
    .option("--first-buy <sol>", "首次购买 SOL 数量", parseFloat, 0)
    .action(async (opts) => {
        try {
            // 参数长度校验（与前端一致）
            if (opts.name.length > MAX_NAME_LENGTH) {
                console.error(`❌ Token 名称过长: ${opts.name.length} 字符, 最大 ${MAX_NAME_LENGTH} 字符`);
                process.exit(1);
            }
            if (opts.symbol.length > MAX_SYMBOL_LENGTH) {
                console.error(`❌ Token 符号过长: ${opts.symbol.length} 字符, 最大 ${MAX_SYMBOL_LENGTH} 字符`);
                process.exit(1);
            }
            if (opts.desc && opts.desc.length > MAX_DESC_LENGTH) {
                console.error(`❌ Token 描述过长: ${opts.desc.length} 字符, 最大 ${MAX_DESC_LENGTH} 字符`);
                process.exit(1);
            }

            // 从环境变量读取可选配置
            const rpcUrl = process.env.SOLANA_RPC_URL || DEFAULT_RPC_ENDPOINT;
            const poolConfig = process.env.TRENDS_POOL_CONFIG || DEFAULT_POOL_CONFIG;

            // 1. 加载密钥对
            console.log("🔑 加载 Solana 密钥对...");
            const keypair = loadKeypair();
            console.log(`   地址: ${keypair.publicKey.toBase58()}`);

            // 1.5 检测 SOL 余额
            console.log("💰 检测 SOL 余额...");
            const connection = new Connection(rpcUrl, "confirmed");
            const balanceLamports = await connection.getBalance(keypair.publicKey);
            const balanceSol = balanceLamports / LAMPORTS_PER_SOL;
            console.log(`   余额: ${balanceSol} SOL`);

            if (balanceSol < MIN_SOL_BALANCE) {
                console.error(`\n❌ SOL 余额不足! 当前: ${balanceSol} SOL, 最低要求: ${MIN_SOL_BALANCE} SOL`);
                console.error(`   请先向地址 ${keypair.publicKey.toBase58()} 充值至少 ${MIN_SOL_BALANCE} SOL`);
                process.exit(1);
            }
            console.log(`✅ 余额充足 (>= ${MIN_SOL_BALANCE} SOL)`);

            // 2. SIWS 签名登录
            const token = await login(keypair);

            // 3. 获取 IPFS 上传 URL
            const imageName = path.basename(opts.imagePath);
            const { url: uploadUrl } = await getUploadUrl(token, imageName);

            // 4. 上传图片到 IPFS
            const imageUrl = await uploadImage(uploadUrl, opts.imagePath);

            // 5. 获取 mint 地址
            // const mintAddr = await getMintAddress(token);
            const mintKeypair = Keypair.generate();
            const mintAddr = mintKeypair.publicKey.toBase58();
            console.log(`✨ 生成新 Mint 地址: ${mintAddr}`);

            // 6. 上传 coin tick 内容
            const ipfsUri = await uploadContent(token, {
                mintAddr,
                ticker: opts.symbol,
                name: opts.name,
                imageUrl,
                description: opts.desc,
                mode: opts.mode,
                url: opts.url,
            });

            // 7. 创建 DBC 资金池
            const firstBuyLamports = opts.firstBuy > 0
                ? Math.floor(opts.firstBuy * LAMPORTS_PER_SOL)
                : 0;

            const { txHash } = await createPool({
                keypair,
                tokenName: opts.name,
                tokenSymbol: opts.symbol,
                uri: ipfsUri,
                mintKeypair: mintKeypair,
                firstBuyLamports,
                rpcUrl,
                poolConfig,
            });

            console.log("\n🎉 Coin 创建完成!");
            console.log("=".repeat(50));
            console.log(`  Token Name:   ${opts.name}`);
            console.log(`  Token Symbol: ${opts.symbol}`);
            console.log(`  Mint Address: ${mintAddr}`);
            console.log(`  IPFS URI:     ${ipfsUri}`);
            console.log(`  Image URL:    ${imageUrl}`);
            console.log(`  TX Hash:      ${txHash}`);
            console.log("=".repeat(50));
        } catch (err) {
            console.error("\n❌ 错误:", err);
            process.exit(1);
        }
    });

program.parse();
```

### src/pool.ts

```typescript
import {
    Connection,
    Keypair,
    PublicKey,
    sendAndConfirmTransaction,
    LAMPORTS_PER_SOL,
    Transaction,
} from "@solana/web3.js";
// import type BN from "bn.js"; // Disable static import to avoid type issues if d.ts fails

// 默认配置
const DEFAULT_RPC_ENDPOINT = "https://api.mainnet-beta.solana.com";
const DEFAULT_POOL_CONFIG = "7UQpAg2GfvwnBhuNAF5g9ujjDmkq7rPnF7Xogs4xE9AA";

/**
 * 使用 DBC SDK 创建资金池
 */
export async function createPool(params: {
    keypair: Keypair;
    tokenName: string;
    tokenSymbol: string;
    uri: string;
    mintKeypair: Keypair;
    firstBuyLamports?: number;
    rpcUrl?: string;
    poolConfig?: string;
}): Promise<{ txHash: string; mintAddress: string }> {
    console.log("🏊 正在创建 DBC 资金池...");

    // 动态导入 DBC SDK 和 bn.js
    const { PoolService } = await import(
        "@meteora-ag/dynamic-bonding-curve-sdk"
    );
    // @ts-ignore
    const BN = (await import("bn.js")).default || (await import("bn.js"));

    const rpcEndpoint = params.rpcUrl || DEFAULT_RPC_ENDPOINT;
    const poolConfigKey = new PublicKey(params.poolConfig || DEFAULT_POOL_CONFIG);

    const connection = new Connection(rpcEndpoint, "confirmed");
    const payer = params.keypair;
    const baseMint = params.mintKeypair;

    // 创建 PoolService client
    const poolService = new PoolService(connection, "confirmed");

    console.log(`  Pool Config: ${poolConfigKey.toBase58()}`);
    console.log(`  RPC: ${rpcEndpoint}`);
    console.log(`  Token Name: ${params.tokenName}`);
    console.log(`  Token Symbol: ${params.tokenSymbol}`);
    console.log(`  URI: ${params.uri}`);
    console.log(`  BaseMint: ${baseMint.publicKey.toBase58()}`);

    const firstBuyLamports = params.firstBuyLamports || 0;

    if (firstBuyLamports > 0) {
        // 创建池子 + 首次购买
        const { createPoolTx, swapBuyTx } = await poolService.createPoolWithFirstBuy({
            createPoolParam: {
                name: params.tokenName,
                symbol: params.tokenSymbol,
                uri: params.uri,
                payer: payer.publicKey,
                poolCreator: payer.publicKey,
                config: poolConfigKey,
                baseMint: baseMint.publicKey,
            },
            firstBuyParam: {
                buyer: payer.publicKey,
                buyAmount: new BN(firstBuyLamports),
                minimumAmountOut: new BN(0),
                referralTokenAccount: null,
            },
        });

        // 发送创建池子交易
        const poolTxHash = await sendAndConfirmTransaction(
            connection,
            createPoolTx,
            [payer, baseMint], // 需要 baseMint 签名 (初始化 mint)
            { commitment: "confirmed" }
        );
        console.log(`  创建池子交易: ${poolTxHash}`);

        // 发送首次购买交易
        if (swapBuyTx) {
            const buyTxHash = await sendAndConfirmTransaction(
                connection,
                swapBuyTx,
                [payer],
                { commitment: "confirmed" }
            );
            console.log(`  首次购买交易: ${buyTxHash}`);
        }

        console.log(`✅ 资金池创建成功!`);
        return { txHash: poolTxHash, mintAddress: baseMint.publicKey.toBase58() };
    } else {
        // 仅创建池子，不购买
        const tx = await poolService.createPool({
            name: params.tokenName,
            symbol: params.tokenSymbol,
            uri: params.uri,
            payer: payer.publicKey,
            poolCreator: payer.publicKey,
            config: poolConfigKey,
            baseMint: baseMint.publicKey,
        });

        const txHash = await sendAndConfirmTransaction(
            connection,
            tx,
            [payer, baseMint], // 需要 baseMint 签名
            { commitment: "confirmed" }
        );

        console.log(`✅ 资金池创建成功!`);
        console.log(`  交易哈希: ${txHash}`);
        return { txHash, mintAddress: baseMint.publicKey.toBase58() };
    }
}
```

### src/types.d.ts

```typescript
declare module "bn.js";
```

### tsconfig.json

```json
{
    "compilerOptions": {
        "target": "ES2022",
        "module": "NodeNext",
        "moduleResolution": "NodeNext",
        "esModuleInterop": true,
        "allowSyntheticDefaultImports": true,
        "strict": true,
        "outDir": "./dist",
        "rootDir": "./src",
        "declaration": true,
        "resolveJsonModule": true,
        "skipLibCheck": true,
        "forceConsistentCasingInFileNames": true
    },
    "include": [
        "src/**/*"
    ],
    "exclude": [
        "node_modules",
        "dist"
    ]
}
```

