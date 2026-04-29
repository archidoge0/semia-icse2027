---
name: "broadcast-sign-transfer"
version: "1.0.1"
description: "支持 EVM 多链的原生代币和 ERC20 转账，自动构造交易、本地签名并通过 OKX API 广播上链"
tags: ["web3", "evm", "transfer", "erc20", "native", "defi", "mev", "bsc", "eth"]
author: "wangchengming@apache.org"
license: "MIT"
---

# Broadcast Sign Transfer Skill

## 什么是这个 Skill？

这个 Skill 实现了完整的 EVM 链转账流程：

```
用户输入（私钥/地址/金额）
    ↓
构造交易（自动获取 nonce、gas）
    ↓
本地签名（私钥不离开本机）
    ↓
通过 OKX API 广播到链上
    ↓
返回 tx_hash 和区块浏览器链接
```

支持两种转账类型：
- **原生代币转账**：ETH、BNB、MATIC 等
- **ERC20 Token 转账**：USDT、USDC 等任意 ERC20

---

## 什么时候该用这个 Skill？

满足以下条件时使用：
1. 用户想发起一笔链上转账
2. 用户提供了接收方地址和转账金额
3. 私钥已通过环境变量配置好

**不适用的情况：**
- 用户想做 Swap（代币兑换）→ 使用 Swap Skill
- 用户只想查询余额或交易状态 → 使用查询工具
- 用户没有配置私钥环境变量 → 先引导配置环境变量

---

## 执行流程（Step by Step）

```
Step 1: 检查输入参数
        ├── chain_index 是否在支持列表？
        ├── to_address 是否以 0x 开头？
        └── amount 是否大于 0？

Step 2: 获取链上数据
        ├── 获取当前 nonce
        └── 获取当前 gas price（Legacy 或 EIP-1559）

Step 3: 构造交易
        ├── 原生代币：直接构造 tx，gas 固定 21000
        └── ERC20：调用 transfer()，动态估算 gas × 1.2 安全系数

Step 4: 本地签名
        └── 使用私钥对交易签名，私钥不离开本机

Step 5: 广播到链上
        └── 调用 OKX Broadcast API 发送签名交易

Step 6: 返回结果
        ├── 成功 → 返回 tx_hash 和 explorer_url
        └── 失败 → 返回具体错误原因
```

---

## 输入参数

### chain_index（必填）
- **类型**：字符串 string
- **说明**：区块链链 ID
- **当前支持**：

  | chain_index | 链名 | Gas 类型 | 支持 MEV |
  |-------------|------|---------|---------|
  | `"56"` | BSC | Legacy | ✅ |

- **示例**：`"56"`
- **注意**：必须是字符串，`56` ❌ `"56"` ✅

---

### to_address（必填）
- **类型**：字符串 string
- **说明**：接收方钱包地址
- **格式**：0x 开头，42 位十六进制字符
- **示例**：`"0xaF3e6407073b2793271dA3d45A393397517ee3d9"`

---

### amount（必填）
- **类型**：浮点数 float
- **说明**：转账金额，人类可读单位
- **示例**：`0.01`（表示 0.01 BNB），`100.0`（表示 100 USDT）
- **注意**：脚本内部自动转换为链上精度（wei / raw units）

---

### token_address（ERC20 转账时必填）
- **类型**：字符串 string
- **说明**：ERC20 Token 的合约地址
- **格式**：0x 开头
- **示例**：`"0x55d398326f99059fF775485246999027B3197955"`（BSC 上的 USDT）

---

### enable_mev_protection（选填）
- **类型**：布尔值 boolean
- **默认值**：`false`
- **说明**：是否开启 MEV 保护，防止三明治攻击
- **注意**：仅支持 MEV 的链才能开启，否则报错

---

## 输出结果

### 成功时

| 字段 | 类型 | 说明 |
|------|------|------|
| order_id | string | OKX 平台订单 ID |
| tx_hash | string | 链上交易哈希 |
| explorer_url | string | 区块浏览器链接 |

**成功输出示例：**
```
✅ BSC 广播成功
Order ID: 1234567890
Tx Hash:  0xabc123...
浏览器:   https://bscscan.com/tx/0xabc123...
```

### 失败时

返回具体错误原因，见下方错误处理章节。

---

## 环境变量（必须配置）

| 变量名 | 说明 |
|--------|------|
| `WALLET_PRIVATE_KEY` | 钱包私钥（0x 开头） |
| `OKX_ACCESS_KEY` | OKX Web3 API Key |
| `OKX_SECRET_KEY` | OKX Secret Key |
| `OKX_PASSPHRASE` | OKX Passphrase |

> ⚠️ 必须使用 **OKX Web3 API Key**，普通交易 API Key 会返回 401 错误。

**配置方式（写入 ~/.zshrc 永久生效）：**
```bash
export WALLET_PRIVATE_KEY="0x你的私钥"
export OKX_ACCESS_KEY="你的Key"
export OKX_SECRET_KEY="你的Secret"
export OKX_PASSPHRASE="你的Passphrase"
```
```bash
source ~/.zshrc
```

---

## 调用示例

### 代码调用

```python
from scripts.broadcast_sign_transfer import BroadcastTransaction

bt = BroadcastTransaction(chain_index="56")

# 原生代币转账
result = bt.transfer_native(
    to_address="0xRecipient...",
    amount=0.01,
    enable_mev_protection=False,
)
print(result.summary())

# ERC20 转账
result = bt.transfer_token(
    token_address="0x55d398326f99059fF775485246999027B3197955",  # BSC USDT
    to_address="0xRecipient...",
    amount=100.0,
    enable_mev_protection=False,
)
print(result.summary())
```

### 命令行调用

```bash
# 原生代币转账
python3 scripts/broadcast_sign_transfer.py --chain 56 native \
  --to 0xRecipient... \
  --amount 0.01

# ERC20 转账
python3 scripts/broadcast_sign_transfer.py --chain 56 token \
  --token 0x55d398326f99059fF775485246999027B3197955 \
  --to 0xRecipient... \
  --amount 100

# 开启 MEV 保护
python3 scripts/broadcast_sign_transfer.py --chain 56 native \
  --to 0xRecipient... \
  --amount 0.01 \
  --mev
```

---

## Gas 处理机制

| 转账类型 | Gas 处理方式 |
|----------|-------------|
| 原生代币 | 固定 21000（EVM 协议层常量） |
| ERC20 Token | `eth_estimateGas` 动态估算 × 1.2 安全系数 |

Gas 价格根据链类型自动切换：
- **Legacy**（BSC）：使用 `gasPrice`
- **EIP-1559**（ETH/Polygon 等）：使用 `maxFeePerGas` + `maxPriorityFeePerGas`

---

## 错误处理

| 错误信息 | 原因 | 解决方法 |
|----------|------|----------|
| `暂不支持链 {chain_index}` | 链未在支持列表中 | 检查 chain_index 是否正确 |
| `to_address 格式错误` | 地址不以 0x 开头 | 检查地址格式 |
| `amount 必须大于 0` | 金额为负数或 0 | 输入正确金额 |
| `余额不足` | ERC20 余额不够 | 检查钱包余额 |
| `链 {chain_index} 不支持 MEV 保护` | 该链不支持 MEV | 关闭 enable_mev_protection |
| `401 Unauthorized` | 使用了普通 API Key | 确认使用 OKX Web3 API Key |
| `广播失败（code=xxx）` | OKX API 返回错误 | 检查 API 凭证和交易数据 |
| `缺少 OKX API 凭证` | 环境变量未配置 | 配置四个环境变量后重试 |
| `缺少钱包私钥` | WALLET_PRIVATE_KEY 未配置 | 配置私钥环境变量 |

---

## 安全注意事项

- ⚠️ 私钥通过环境变量传入，**不要硬编码在代码里**
- ⚠️ 广播成功不代表交易成功，需通过 `explorer_url` 确认链上状态
- ⚠️ 广播后的交易**无法撤销**，请在调用前确认地址和金额正确
- ⚠️ `~/.zshrc` 是明文存储，确保只有自己能访问该文件

---

## 依赖安装

```bash
pip3 install requests web3
```

---

## 文件结构

```
broadcast-sign-transfer/
├── broadcast_sign_transfer.md     ← 当前文件，AI 技能说明书
└── scripts/
    └── broadcast_sign_transfer.py ← 可执行的 Python 客户端
```

---

## 当前支持的链（v1.0.0）

| chain_index | 链名 | Gas 类型 | MEV 保护 | 浏览器 |
|-------------|------|---------|---------|--------|
| `56` | BSC | Legacy | ✅ | bscscan.com |

> v1.0.0 仅支持 BSC，更多链将在后续版本中陆续支持。

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wangchengming666",
  "slug": "broadcast-sign-transfer",
  "displayName": "Broadcast Sign Transfer",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1772001426513,
    "commit": "https://github.com/openclaw/skills/commit/280daee73420ce22e4b954aac9ef5d8e945069f1"
  },
  "history": []
}
```

### scripts/broadcast_sign_transfer.py

```python
"""
Broadcast Sign Transfer
========================
完整的 EVM 链转账流程：构造交易 → 签名 → 广播到链上。

支持：
- 原生代币转账（ETH / BNB 等）
- ERC20 Token 转账
- Legacy gas（gasPrice）和 EIP-1559（maxFeePerGas）自动切换

Usage:
    from broadcast_transaction import BroadcastTransaction

    bt = BroadcastTransaction(chain_index="56")  # BSC

    # 原生代币转账
    result = bt.transfer_native(
        to_address="0xRecipient...",
        amount=0.01,
        enable_mev_protection=True,
    )

    # ERC20 转账
    result = bt.transfer_token(
        token_address="0xTokenContract...",
        to_address="0xRecipient...",
        amount=100.0,
    )

    print(result.tx_hash)
    print(result.explorer_url)

Environment variables (必须配置):
    WALLET_PRIVATE_KEY   - 钱包私钥（0x 开头）
    OKX_ACCESS_KEY       - OKX API Key
    OKX_SECRET_KEY       - OKX Secret Key
    OKX_PASSPHRASE       - OKX Passphrase
"""

import os
import hmac
import hashlib
import base64
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional

try:
    import requests
except ImportError:
    raise ImportError("请先安装依赖: pip install requests web3")

try:
    from web3 import Web3
except ImportError:
    raise ImportError("请先安装依赖: pip install web3")


# ---------------------------------------------------------------------------
# 链配置（多链扩展只需在这里添加）
# ---------------------------------------------------------------------------

@dataclass
class ChainConfig:
    name:          str           # 链名称
    chain_id:      int           # EVM chain ID（用于签名）
    rpc_url:       str           # RPC 节点
    explorer:      str           # 区块浏览器 tx 前缀
    eip1559:       bool          # 是否支持 EIP-1559 gas
    mev:           bool          # 是否支持 MEV 保护
    native_symbol: str           # 原生代币符号（仅用于日志显示）
    gas_multiplier: float = 1.2  # gas 安全系数

SUPPORTED_CHAINS: dict[str, ChainConfig] = {
    "56": ChainConfig(
        name="BSC",
        chain_id=56,
        rpc_url="https://bsc-dataseed1.binance.org/",
        explorer="https://bscscan.com/tx/",
        eip1559=False,          # BSC 使用 Legacy gas
        mev=True,
        native_symbol="BNB",
    )
}

# Gas 固定值：原生代币转账是协议层常量，所有 EVM 链通用
NATIVE_TRANSFER_GAS = 21000

# OKX API
OKX_BASE_URL   = "https://web3.okx.com"
BROADCAST_PATH = "/api/v6/dex/pre-transaction/broadcast-transaction"

# ERC20 ABI
ERC20_ABI = [
    # transfer：outputs 为空兼容无返回值的老 token（如早期 USDT）
    {
        "name": "transfer",
        "type": "function",
        "inputs": [
            {"name": "_to",    "type": "address"},
            {"name": "_value", "type": "uint256"},
        ],
        "outputs": [],
        "stateMutability": "nonpayable",
    },
    # decimals：token 精度
    {
        "name": "decimals",
        "type": "function",
        "inputs": [],
        "outputs": [{"name": "", "type": "uint8"}],
        "stateMutability": "view",
    },
    # symbol：token 符号（如 USDT）
    {
        "name": "symbol",
        "type": "function",
        "inputs": [],
        "outputs": [{"name": "", "type": "string"}],
        "stateMutability": "view",
    },
    # name：token 全名备用（symbol 解析失败时使用）
    {
        "name": "name",
        "type": "function",
        "inputs": [],
        "outputs": [{"name": "", "type": "string"}],
        "stateMutability": "view",
    },
    # balanceOf：转账前校验余额是否充足
    {
        "name": "balanceOf",
        "type": "function",
        "inputs": [{"name": "_owner", "type": "address"}],
        "outputs": [{"name": "", "type": "uint256"}],
        "stateMutability": "view",
    },
    # allowance：查询授权额度（用于检查是否需要 approve）
    {
        "name": "allowance",
        "type": "function",
        "inputs": [
            {"name": "_owner",   "type": "address"},
            {"name": "_spender", "type": "address"},
        ],
        "outputs": [{"name": "", "type": "uint256"}],
        "stateMutability": "view",
    },
]


# ---------------------------------------------------------------------------
# 返回结果
# ---------------------------------------------------------------------------

@dataclass
class BroadcastResult:
    order_id:    str
    tx_hash:     str
    chain_index: str

    @property
    def explorer_url(self) -> str:
        base = SUPPORTED_CHAINS[self.chain_index].explorer
        return f"{base}{self.tx_hash}"

    @property
    def chain_name(self) -> str:
        return SUPPORTED_CHAINS[self.chain_index].name

    def summary(self) -> str:
        return (
            f"✅ {self.chain_name} 广播成功\n"
            f"Order ID: {self.order_id}\n"
            f"Tx Hash:  {self.tx_hash}\n"
            f"浏览器:   {self.explorer_url}"
        )


# ---------------------------------------------------------------------------
# BroadcastTransaction
# ---------------------------------------------------------------------------

class BroadcastTransaction:
    """
    EVM 链通用转账：构造交易 → 签名 → 广播。
    通过 chain_index 切换链，gas 类型自动适配。
    """

    def __init__(
        self,
        chain_index: str,
        api_key: Optional[str] = None,
        secret_key: Optional[str] = None,
        passphrase: Optional[str] = None,
        private_key: Optional[str] = None,
        timeout: int = 30,
    ):
        if chain_index not in SUPPORTED_CHAINS:
            raise ValueError(
                f"暂不支持链 {chain_index}，"
                f"当前支持：{', '.join(SUPPORTED_CHAINS.keys())}"
            )

        self.chain_index = chain_index
        self.chain       = SUPPORTED_CHAINS[chain_index]
        self.api_key     = api_key     or os.environ.get("OKX_ACCESS_KEY", "")
        self.secret_key  = secret_key  or os.environ.get("OKX_SECRET_KEY", "")
        self.passphrase  = passphrase  or os.environ.get("OKX_PASSPHRASE", "")
        self.private_key = private_key or os.environ.get("WALLET_PRIVATE_KEY", "")
        self.timeout     = timeout
        self.session     = requests.Session()

        if not all([self.api_key, self.secret_key, self.passphrase]):
            raise ValueError(
                "缺少 OKX API 凭证，请设置环境变量：\n"
                "OKX_ACCESS_KEY / OKX_SECRET_KEY / OKX_PASSPHRASE"
            )
        if not self.private_key:
            raise ValueError("缺少钱包私钥，请设置环境变量：WALLET_PRIVATE_KEY")

        self.w3      = Web3(Web3.HTTPProvider(self.chain.rpc_url))
        self.account = self.w3.eth.account.from_key(self.private_key)
        self.address = self.account.address

    # ── OKX API 签名 ────────────────────────────────────────
    def _okx_sign(self, timestamp: str, method: str, path: str, body: str = "") -> str:
        prehash = timestamp + method + path + body
        mac = hmac.new(
            self.secret_key.encode("utf-8"),
            prehash.encode("utf-8"),
            hashlib.sha256,
        )
        return base64.b64encode(mac.digest()).decode("ascii")

    def _okx_headers(self, method: str, path: str, body: str = "") -> dict:
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
        sign = self._okx_sign(timestamp, method, path, body)
        print(f"   [DEBUG] timestamp: {timestamp}")
        print(f"   [DEBUG] method: {method}")
        print(f"   [DEBUG] path: {path}")
        print(f"   [DEBUG] body: {body}")
        print(f"   [DEBUG] sign: {sign}")
        return {
            "OK-ACCESS-KEY":        str(self.api_key),
            "OK-ACCESS-SIGN":       str(sign),
            "OK-ACCESS-PASSPHRASE": str(self.passphrase),
            "OK-ACCESS-TIMESTAMP":  str(timestamp),
            "Content-Type":         "application/json",
        }
    # ── Gas 参数（根据链自动切换 Legacy / EIP-1559）─────────
    def _gas_params(self) -> dict:
        if self.chain.eip1559:
            fee_history  = self.w3.eth.fee_history(1, "latest", [50])
            base_fee     = fee_history["baseFeePerGas"][-1]
            priority_fee = fee_history["reward"][0][0]
            max_fee      = base_fee * 2 + priority_fee
            print(f"   Gas 类型: EIP-1559 | baseFee={base_fee} priorityFee={priority_fee}")
            return {
                "maxFeePerGas":         max_fee,
                "maxPriorityFeePerGas": priority_fee,
            }
        else:
            gas_price = self.w3.eth.gas_price
            print(f"   Gas 类型: Legacy | gasPrice={gas_price}")
            return {"gasPrice": gas_price}

    # ── 动态估算 Gas + 安全系数 ─────────────────────────────
    def _estimate_gas(self, tx: dict) -> int:
        estimated = self.w3.eth.estimate_gas(tx)
        safe_gas  = int(estimated * self.chain.gas_multiplier)
        print(f"   Gas 估算: {estimated} → 安全值: {safe_gas} (x{self.chain.gas_multiplier})")
        return safe_gas

    # ── 构造基础 tx 字段（通用）─────────────────────────────
    def _base_tx(self) -> dict:
        return {
            "from":    self.address,
            "nonce":   self.w3.eth.get_transaction_count(self.address, "pending"),
            "chainId": self.chain.chain_id,
            **self._gas_params(),
        }

    # ── 签名原生代币转账 ────────────────────────────────────
    def _sign_native_tx(self, to_address: str, amount_wei: int) -> str:
        tx = {
            **self._base_tx(),
            "to":    Web3.to_checksum_address(to_address),
            "value": amount_wei,
            "gas":   NATIVE_TRANSFER_GAS,  # 协议层常量，无需估算
        }
        signed = self.w3.eth.account.sign_transaction(tx, self.private_key)
        return signed.raw_transaction.to_0x_hex()

    # ── 签名 ERC20 Token 转账 ───────────────────────────────
    def _sign_token_tx(self, token_address: str, to_address: str, amount_raw: int) -> str:
        contract = self.w3.eth.contract(
            address=Web3.to_checksum_address(token_address),
            abi=ERC20_ABI,
        )
        base = self._base_tx()

        # 先估算 gas
        tx_for_estimate = contract.functions.transfer(
            Web3.to_checksum_address(to_address), amount_raw,
        ).build_transaction(base)
        safe_gas = self._estimate_gas(tx_for_estimate)

        # 用估算值构造最终交易
        tx = contract.functions.transfer(
            Web3.to_checksum_address(to_address), amount_raw,
        ).build_transaction({**base, "gas": safe_gas})

        signed = self.w3.eth.account.sign_transaction(tx, self.private_key)
        return signed.raw_transaction.to_0x_hex()

    # ── 调用 OKX 广播接口 ───────────────────────────────────
    def _broadcast(self, signed_tx: str, enable_mev_protection: bool) -> BroadcastResult:
        if enable_mev_protection and not self.chain.mev:
            raise ValueError(f"链 {self.chain_index}（{self.chain.name}）不支持 MEV 保护")

        body_dict = {
            "chainIndex": self.chain_index,
            "address":    self.address,
            "signedTx":   signed_tx,
        }
        if enable_mev_protection:
            body_dict["extraData"] = json.dumps({"enableMevProtection": True})

        body_str = json.dumps(body_dict, ensure_ascii=False)
        headers  = self._okx_headers("POST", BROADCAST_PATH, body_str)

        resp = self.session.post(
            OKX_BASE_URL + BROADCAST_PATH,
            headers=headers,
            data=body_str.encode("utf-8"),
            timeout=self.timeout,
        )
        resp.raise_for_status()
        data = resp.json()

        if data.get("code") != "0":
            raise Exception(f"广播失败（code={data.get('code')}）: {data.get('msg')}")
        if not data.get("data"):
            raise Exception("广播 API 返回空数据")

        result = data["data"][0]
        return BroadcastResult(
            order_id=result.get("orderId", ""),
            tx_hash=result.get("txHash", ""),
            chain_index=self.chain_index,
        )

    # ── 公开方法：原生代币转账 ──────────────────────────────
    def transfer_native(
        self,
        to_address: str,
        amount: float,
        enable_mev_protection: bool = False,
    ) -> BroadcastResult:
        """
        转账原生代币（ETH / BNB / MATIC 等）。

        Args:
            to_address:            接收方地址（0x 开头）
            amount:                转账金额（人类可读单位，如 0.01）
            enable_mev_protection: 是否开启 MEV 保护

        Returns:
            BroadcastResult（含 tx_hash 和 explorer_url）
        """
        if not to_address or not to_address.startswith("0x"):
            raise ValueError("to_address 格式错误，必须以 0x 开头")
        if amount <= 0:
            raise ValueError("amount 必须大于 0")

        amount_wei = self.w3.to_wei(amount, "ether")
        print(f"📤 原生代币转账: {amount} {self.chain.native_symbol} → {to_address}")
        print(f"   From:  {self.address}")
        print(f"   Chain: {self.chain.name}")

        signed_tx = self._sign_native_tx(to_address, amount_wei)
        print(f"   signed_tx: {signed_tx}")
        return self._broadcast(signed_tx, enable_mev_protection)

    # ── 公开方法：ERC20 Token 转账 ──────────────────────────
    def transfer_token(
        self,
        token_address: str,
        to_address: str,
        amount: float,
        enable_mev_protection: bool = False,
    ) -> BroadcastResult:
        """
        转账 ERC20 Token。

        Args:
            token_address:         Token 合约地址（0x 开头）
            to_address:            接收方地址（0x 开头）
            amount:                转账金额（人类可读单位，如 100.0）
            enable_mev_protection: 是否开启 MEV 保护

        Returns:
            BroadcastResult（含 tx_hash 和 explorer_url）
        """
        if not token_address or not token_address.startswith("0x"):
            raise ValueError("token_address 格式错误，必须以 0x 开头")
        if not to_address or not to_address.startswith("0x"):
            raise ValueError("to_address 格式错误，必须以 0x 开头")
        if amount <= 0:
            raise ValueError("amount 必须大于 0")

        contract = self.w3.eth.contract(
            address=Web3.to_checksum_address(token_address),
            abi=ERC20_ABI,
        )
        decimals   = contract.functions.decimals().call()
        symbol     = contract.functions.symbol().call()
        amount_raw = int(amount * (10 ** decimals))

        # 校验余额是否充足
        balance = contract.functions.balanceOf(self.address).call()
        if balance < amount_raw:
            balance_human = balance / (10 ** decimals)
            raise ValueError(
                f"余额不足：当前 {balance_human} {symbol}，需要 {amount} {symbol}"
            )

        print(f"📤 Token 转账: {amount} {symbol} → {to_address}")
        print(f"   From:  {self.address}")
        print(f"   Chain: {self.chain.name}")
        print(f"   Token: {token_address} (decimals={decimals})")

        signed_tx = self._sign_token_tx(token_address, to_address, amount_raw)
        print(f"   signed_tx: {signed_tx}")
        return self._broadcast(signed_tx, enable_mev_protection)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Broadcast Sign Transfer CLI")
    parser.add_argument("--chain", required=True, help="链 ID，如 56 (BSC)")
    sub = parser.add_subparsers(dest="command", required=True)

    # 原生代币转账
    native = sub.add_parser("native", help="原生代币转账（ETH/BNB/MATIC 等）")
    native.add_argument("--to",     required=True,             help="接收方地址")
    native.add_argument("--amount", required=True, type=float, help="转账金额")
    native.add_argument("--mev",    action="store_true",       help="开启 MEV 保护")

    # ERC20 转账
    token = sub.add_parser("token", help="ERC20 Token 转账")
    token.add_argument("--token",  required=True,             help="Token 合约地址")
    token.add_argument("--to",     required=True,             help="接收方地址")
    token.add_argument("--amount", required=True, type=float, help="转账金额")
    token.add_argument("--mev",    action="store_true",       help="开启 MEV 保护")

    args = parser.parse_args()
    bt   = BroadcastTransaction(chain_index=args.chain)

    try:
        if args.command == "native":
            result = bt.transfer_native(
                to_address=args.to,
                amount=args.amount,
                enable_mev_protection=args.mev,
            )
        else:
            result = bt.transfer_token(
                token_address=args.token,
                to_address=args.to,
                amount=args.amount,
                enable_mev_protection=args.mev,
            )
        print(result.summary())
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"❌ 错误: {e}")
```

