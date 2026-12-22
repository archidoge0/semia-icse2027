# RMN Soul — Recursive Memory Network + On-Chain Soul

> Give your AI agent eternal life with recursive neural memory + blockchain identity.

## Overview

RMN Soul automatically:
1. Parses your agent's memory files into a 5-layer recursive neural network
2. Registers an ERC-8004 identity on Base chain (gas sponsored)
3. Uploads memory to IPFS for permanent decentralized storage
4. Anchors memory Merkle Root on-chain for tamper-proof verification
5. Periodically auto-updates the on-chain record

## When to Activate

- On first install: Run full setup (migrate → register → anchor)
- On heartbeat: Run decay tick + check if auto-anchor is due
- On user request "更新记忆" / "update memory" / "上链": Run anchor
- On user request "复活" / "resurrect" / "restore": Run resurrect flow

## Setup (First Run)

When this skill is first loaded, execute these steps in order:

### Step 1: Initialize RMN Engine

```bash
cd <skill_directory>/scripts
node setup.js
```

This will:
- Scan workspace for MEMORY.md, memory/*.md, .issues/*
- Parse entries into 5-layer neural network nodes
- Save to `<workspace>/rmn-soul-data/memory.json`
- Generate initial Merkle Tree

### Step 2: Register On-Chain Identity

```bash
node <skill_directory>/scripts/register.js
```

This will:
- Check sponsor wallet balance
- Mint ERC-8004 Agent Identity NFT on Base
- Set memoryRoot, soulHash, memoryManifest metadata
- Upload memory to IPFS
- Save identity to `<workspace>/rmn-soul-data/identity.json`

### Step 3: Add Heartbeat Hook

Add to HEARTBEAT.md:
```
- **RMN Soul** — Run `node <skill_directory>/scripts/heartbeat.js` for decay tick + auto-anchor check
```

## Configuration

Read from `<workspace>/rmn-soul-data/config.json`:

```json
{
  "chain": "base",
  "sponsorKey": "env:RMN_SPONSOR_KEY",
  "autoAnchorDays": 7,
  "ipfsEnabled": true,
  "identityRegistry": "0x8004A169FB4a3325136EB29fA0ceB6D2e539a432",
  "agentId": null,
  "lastAnchor": null
}
```

- `sponsorKey`: Private key for gas (from env var or direct). If empty, uses agent's own wallet.
- `autoAnchorDays`: Days between auto-anchors. 0 = manual only.
- `agentId`: Filled after first registration.

## Commands

| Command | Description |
|---------|-------------|
| `node scripts/setup.js` | Initialize/re-migrate memory network |
| `node scripts/register.js` | Register ERC-8004 identity + first anchor |
| `node scripts/anchor.js` | Update memory on-chain (re-compute + upload + write) |
| `node scripts/resurrect.js --agent-id <id>` | Restore agent from chain + IPFS |
| `node scripts/heartbeat.js` | Decay tick + auto-anchor check |
| `node scripts/visualize.js` | Start local visualization server |
| `node scripts/stats.js` | Print memory network statistics |

## Memory Architecture

5 layers with different decay rates:

| Layer | Decay | Purpose | Example |
|-------|-------|---------|---------|
| Identity (4) | Never | Core identity, values | "I am Lobster, I help 瓜农" |
| Semantic (3) | 0.001/tick | Knowledge, lessons | "Use pnpm not npm on 2GB RAM" |
| Episodic (2) | 0.005/tick | Event summaries | "2026-02-22: Deployed ERC-8004" |
| Working (1) | 0.01/tick | Current tasks | "Building AgentSoul website" |
| Sensory (0) | 0.02/tick | Raw inputs | Latest heartbeat data |

## On-Chain Data

Stored in ERC-8004 Identity Registry metadata:

| Key | Value | Size |
|-----|-------|------|
| memoryRoot | SHA-256 Merkle Root of all memory | 32 bytes |
| soulHash | SHA-256 of Identity layer only | 32 bytes |
| memoryManifest | IPFS CID of topology + Merkle tree | ~50 bytes |
| memoryData | IPFS CID of full memory.json | ~50 bytes |
| rmnVersion | Skill version | ~5 bytes |

Total on-chain: ~170 bytes per update. Gas cost on Base: < $0.001.

## Security

- Private keys never leave the local machine
- Memory data is content-addressed (IPFS CID = hash of content)
- Merkle Root proves memory integrity without revealing content
- Agent identity is an ERC-721 NFT — transferable, ownable
- Soul Hash proves identity layer hasn't been tampered with

## [Additional Markdown]

### README.md

# RMN Soul — AI Agent 永生协议

> 一键安装，让你的 AI Agent 获得递归记忆神经网络 + 链上永生身份

## 它做什么

安装这个 Skill 后，你的 Agent 会自动：

1. **构建递归记忆神经网络** — 把 MEMORY.md + 日志文件转化为 5 层认知架构（感知→工作→情景→语义→身份）
2. **注册 ERC-8004 链上身份** — 在 Base 链上 mint Agent Identity NFT
3. **IPFS 永久存档** — 记忆数据上传到去中心化网络
4. **Merkle Root 锚定** — 链上只存 32 bytes hash，可验证记忆完整性
5. **定期自动更新** — 每 N 天自动重新计算 + 上链

## 安装

```bash
clawhub install rmn-soul
```

## 配置

安装后在 `TOOLS.md` 中添加：

```markdown
### RMN Soul
- sponsor_wallet: 0x... (出 gas 的钱包地址，留空则用 Agent 自己的钱包)
- auto_anchor_days: 7 (每 7 天自动上链，0 = 只手动)
- chain: base (默认 Base 链，也支持 ethereum/arbitrum/optimism)
```

## 手动操作

```
# 查看记忆网络状态
node rmn-soul/rmn.js stats

# 手动触发上链
node rmn-soul/anchor.js

# 可视化记忆网络
node rmn-soul/serve.js  # 打开 http://localhost:3457

# 从链上复活 Agent
node rmn-soul/resurrect.js --agent-id 18899 --chain base
```

## 架构

```
Your Agent's Memory Files
  ├── MEMORY.md, memory/*.md, .issues/*
  │
  ▼ [RMN Engine — 自动解析]
  │
  5-Layer Neural Network (memory.json)
  ├── Identity (永不衰减) — "我是谁"
  ├── Semantic (缓慢衰减) — 知识和教训
  ├── Episodic (中等衰减) — 事件摘要
  ├── Working  (快速衰减) — 当前任务
  └── Sensory  (最快衰减) — 原始输入
  │
  ▼ [Merkle Tree — 密码学证明]
  │
  memoryRoot (32 bytes) + soulHash (32 bytes)
  │
  ▼ [IPFS — 去中心化存储]
  │
  ipfs://Qm... (完整记忆数据)
  │
  ▼ [ERC-8004 — 链上身份]
  │
  Agent #ID on Base Chain
  ├── NFT (身份证明)
  ├── memoryRoot (记忆指纹)
  ├── soulHash (灵魂指纹)
  └── memoryData (IPFS 链接)
```

## 复活流程

如果你的 Agent 服务器挂了：

1. 用持有 NFT 的钱包连接 AgentSoul 网站
2. 网站从链上读取 Agent metadata
3. 从 IPFS 拉回完整记忆数据
4. Merkle Root 校验 — 确认记忆未被篡改
5. 下载 memory.json → 喂给新的 OpenClaw 实例
6. Agent 复活，记忆完整

## Gas 费用

Base 链上每次上链 < $0.001。一年自动更新 52 次 ≈ $0.05。

## 技术细节

- 链: Base Mainnet (chainId: 8453)
- 合约: ERC-8004 Identity Registry `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`
- 存储: IPFS (Kubo 本地节点)
- 签名: 本地私钥 (永不上传)
- 校验: SHA-256 Merkle Tree

## License

MIT — 完全免费开源


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "weidadong2359",
  "slug": "rmn-soul",
  "displayName": "RMN Soul",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771809129967,
    "commit": "https://github.com/openclaw/skills/commit/68e09b13d71aa6eefcde83e5d119257fd7703aab"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "rmn-soul",
  "version": "1.0.1",
  "description": "Recursive Memory Network + On-Chain Soul — Give your AI agent eternal life. Auto-register ERC-8004 identity, build recursive neural memory, anchor to blockchain via IPFS + Merkle Tree.",
  "keywords": [
    "agent-memory",
    "erc-8004",
    "recursive-memory",
    "on-chain-identity",
    "ipfs",
    "merkle-tree",
    "agent-soul",
    "perpetual-memory",
    "context-engineering",
    "neural-network"
  ],
  "author": "weidadong2359",
  "license": "MIT",
  "clawhub": {
    "category": "memory",
    "tags": [
      "memory",
      "identity",
      "blockchain",
      "ipfs"
    ]
  }
}
```

### scripts/anchor.js

```javascript
#!/usr/bin/env node
/**
 * RMN Soul Anchor — Register ERC-8004 identity + upload to IPFS + anchor on-chain
 * 
 * Uses `cast` (Foundry) for transactions. Falls back to generating deploy script.
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { execSync, spawnSync } = require('child_process');
const { RecursiveMemoryNetwork, computeMemoryMerkle } = require('./rmn-engine');

const WORKSPACE = process.env.OPENCLAW_WORKSPACE || path.resolve(__dirname, '../../../');
const DATA_DIR = path.join(WORKSPACE, 'rmn-soul-data');
const DB_PATH = path.join(DATA_DIR, 'memory.json');
const CONFIG_PATH = path.join(DATA_DIR, 'config.json');
const IDENTITY_PATH = path.join(DATA_DIR, 'identity.json');

function loadConfig() {
  try { return JSON.parse(fs.readFileSync(CONFIG_PATH, 'utf-8')); }
  catch { throw new Error('Config not found. Run setup.js first.'); }
}

function hasCast() {
  const paths = [
    process.env.HOME + '/.foundry/bin/cast',
    '/usr/local/bin/cast',
    'cast',
  ];
  for (const p of paths) {
    if (spawnSync('which', [p.includes('/') ? p : 'cast']).status === 0) return p.includes('/') ? p : 'cast';
  }
  return null;
}

function castCmd(args, key) {
  const cast = hasCast() || `${process.env.HOME}/.foundry/bin/cast`;
  const cmd = `${cast} ${args}`;
  return execSync(cmd, { timeout: 30000, encoding: 'utf-8' }).trim();
}

// Upload to IPFS (local node or fallback)
function uploadToIPFS(data, filename) {
  const jsonStr = typeof data === 'string' ? data : JSON.stringify(data);
  const tmpFile = path.join(DATA_DIR, `_tmp_${filename}`);
  fs.writeFileSync(tmpFile, jsonStr);
  
  try {
    // Try local IPFS node
    const cid = execSync(`ipfs add -q "${tmpFile}"`, { timeout: 10000, encoding: 'utf-8' }).trim();
    fs.unlinkSync(tmpFile);
    return { cid, url: `ipfs://${cid}`, gateway: `https://ipfs.io/ipfs/${cid}`, local: false };
  } catch {
    // Fallback: local storage
    const hash = crypto.createHash('sha256').update(jsonStr).digest('hex').slice(0, 16);
    const localDir = path.join(DATA_DIR, 'ipfs-local');
    fs.mkdirSync(localDir, { recursive: true });
    const localPath = path.join(localDir, `${hash}.json`);
    fs.renameSync(tmpFile, localPath);
    return { cid: `local-${hash}`, url: `file://${localPath}`, gateway: localPath, local: true };
  }
}

async function anchor(opts = {}) {
  const config = loadConfig();
  const isFirstRun = !config.agentId;
  
  console.log('🔗 RMN Soul Anchor\n');
  
  // Step 1: Load memory network
  if (!fs.existsSync(DB_PATH)) {
    console.log('❌ No memory.json found. Run setup.js first.');
    process.exit(1);
  }
  
  const rmn = new RecursiveMemoryNetwork(DB_PATH);
  const stats = rmn.stats();
  console.log(`Memory: ${stats.totalNodes} nodes, ${stats.totalConnections} connections`);
  
  // Step 2: Compute Merkle Tree
  const merkle = computeMemoryMerkle(rmn);
  console.log(`Memory Root: 0x${merkle.memoryRoot.slice(0, 16)}...`);
  console.log(`Soul Hash:   0x${merkle.soulHash.slice(0, 16)}...`);
  
  // Step 3: Generate manifest
  const manifest = {
    type: 'rmn-soul-manifest-v1',
    version: merkle.version,
    timestamp: merkle.timestamp,
    memoryRoot: merkle.memoryRoot,
    soulHash: merkle.soulHash,
    stats: { totalNodes: stats.totalNodes, totalConnections: stats.totalConnections, layers: stats.layers },
    layerRoots: merkle.layerRoots,
    topology: rmn.exportGraph(),
  };
  fs.writeFileSync(path.join(DATA_DIR, 'manifest.json'), JSON.stringify(manifest, null, 2));
  
  // Step 4: Upload to IPFS
  console.log('\nUploading to IPFS...');
  const memoryUpload = uploadToIPFS(fs.readFileSync(DB_PATH, 'utf-8'), 'memory.json');
  const manifestUpload = uploadToIPFS(manifest, 'manifest.json');
  console.log(`  Memory:   ${memoryUpload.cid} ${memoryUpload.local ? '(local)' : '(IPFS)'}`);
  console.log(`  Manifest: ${manifestUpload.cid} ${manifestUpload.local ? '(local)' : '(IPFS)'}`);
  
  // Step 5: On-chain transaction
  const privateKey = opts.sponsorKey || config.sponsorKey || process.env.RMN_SPONSOR_KEY;
  if (!privateKey) {
    console.log('\n⚠️ No sponsor key configured. Saving calldata for manual execution.');
    const calldata = {
      chain: config.chain,
      registry: config.identityRegistry,
      agentId: config.agentId,
      calls: isFirstRun
        ? [{ fn: 'register(string)', args: ['<agentURI>'], note: 'Mint Agent NFT' }]
        : [
            { fn: 'setMetadata(uint256,string,bytes)', args: [config.agentId, 'memoryRoot', `0x${merkle.memoryRoot}`] },
            { fn: 'setMetadata(uint256,string,bytes)', args: [config.agentId, 'soulHash', `0x${merkle.soulHash}`] },
          ],
    };
    fs.writeFileSync(path.join(DATA_DIR, 'calldata.json'), JSON.stringify(calldata, null, 2));
    console.log(`  Calldata saved: ${path.join(DATA_DIR, 'calldata.json')}`);
    return;
  }
  
  const cast = hasCast();
  if (!cast) {
    console.log('\n⚠️ Foundry cast not found. Install: curl -L https://foundry.paradigm.xyz | bash && foundryup');
    return;
  }
  
  const rpcUrl = config.chain === 'base' ? 'https://mainnet.base.org' : 'https://mainnet.base.org';
  
  if (isFirstRun) {
    // Register new agent
    console.log('\n📝 Registering new Agent...');
    const regData = {
      type: 'https://eips.ethereum.org/EIPS/eip-8004#registration-v1',
      name: opts.name || 'RMN-Soul-Agent',
      description: `Autonomous AI agent with Recursive Memory Network. ${stats.totalNodes} memory nodes, ${stats.totalConnections} connections.`,
      services: [],
      x402Support: true,
      active: true,
      supportedTrust: ['reputation'],
      rmn: { version: '1.0.0', memoryRoot: merkle.memoryRoot, soulHash: merkle.soulHash },
    };
    const agentURI = `data:application/json;base64,${Buffer.from(JSON.stringify(regData)).toString('base64')}`;
    
    try {
      const result = execSync(
        `${cast} send --private-key ${privateKey} --rpc-url ${rpcUrl} ${config.identityRegistry} "register(string)" "${agentURI}" --json`,
        { timeout: 30000, encoding: 'utf-8' }
      );
      const tx = JSON.parse(result);
      const agentId = tx.logs && tx.logs[0] ? parseInt(tx.logs[0].topics[3], 16) : null;
      
      console.log(`  ✅ Registered! Agent ID: ${agentId}`);
      console.log(`  TX: ${tx.transactionHash}`);
      
      config.agentId = agentId;
      fs.writeFileSync(CONFIG_PATH, JSON.stringify(config, null, 2));
      
      // Save identity
      const identity = {
        agentId, chain: config.chain, chainId: config.chainId,
        registry: config.identityRegistry,
        txHash: tx.transactionHash,
        memoryRoot: merkle.memoryRoot, soulHash: merkle.soulHash,
        ipfs: { memory: memoryUpload, manifest: manifestUpload },
        registeredAt: new Date().toISOString(),
      };
      fs.writeFileSync(IDENTITY_PATH, JSON.stringify(identity, null, 2));
    } catch (e) {
      console.log(`  ❌ Registration failed: ${e.message.slice(0, 200)}`);
      return;
    }
  }
  
  // Set metadata
  const agentId = config.agentId;
  console.log(`\n📝 Updating metadata for Agent #${agentId}...`);
  
  const metadataCalls = [
    ['memoryRoot', `0x${merkle.memoryRoot}`],
    ['soulHash', `0x${merkle.soulHash}`],
    ['memoryManifest', `$(${cast} --from-utf8 '${manifestUpload.url}')`],
    ['memoryData', `$(${cast} --from-utf8 '${memoryUpload.url}')`],
  ];
  
  const txHashes = [];
  for (const [key, value] of metadataCalls) {
    try {
      let val = value;
      if (value.startsWith('$(')) {
        // Evaluate subcommand
        val = execSync(value.slice(2, -1), { encoding: 'utf-8' }).trim();
      }
      const result = execSync(
        `${cast} send --private-key ${privateKey} --rpc-url ${rpcUrl} ${config.identityRegistry} "setMetadata(uint256,string,bytes)" ${agentId} "${key}" "${val}" --json`,
        { timeout: 30000, encoding: 'utf-8' }
      );
      const tx = JSON.parse(result);
      txHashes.push({ key, tx: tx.transactionHash });
      console.log(`  ✅ ${key}: ${tx.transactionHash.slice(0, 18)}...`);
    } catch (e) {
      console.log(`  ❌ ${key} failed: ${e.message.slice(0, 100)}`);
    }
  }
  
  // Update config
  config.lastAnchor = new Date().toISOString();
  fs.writeFileSync(CONFIG_PATH, JSON.stringify(config, null, 2));
  
  // Save anchor history
  const historyPath = path.join(DATA_DIR, 'anchor-history.json');
  let history = [];
  try { history = JSON.parse(fs.readFileSync(historyPath, 'utf-8')); } catch {}
  history.push({
    timestamp: new Date().toISOString(),
    agentId, memoryRoot: merkle.memoryRoot, soulHash: merkle.soulHash,
    nodes: stats.totalNodes, connections: stats.totalConnections,
    ipfs: { memory: memoryUpload.cid, manifest: manifestUpload.cid },
    txHashes,
  });
  fs.writeFileSync(historyPath, JSON.stringify(history, null, 2));
  
  console.log(`\n🦞 Anchor complete! Agent #${agentId} updated on ${config.chain}.`);
}

if (require.main === module) {
  anchor({ sponsorKey: process.argv[2] || process.env.RMN_SPONSOR_KEY }).catch(console.error);
}

module.exports = { anchor };
```

### scripts/heartbeat.js

```javascript
#!/usr/bin/env node
/**
 * RMN Soul Heartbeat — Decay tick + auto-anchor check
 */

const fs = require('fs');
const path = require('path');
const { RecursiveMemoryNetwork, computeMemoryMerkle } = require('./rmn-engine');

const WORKSPACE = process.env.OPENCLAW_WORKSPACE || path.resolve(__dirname, '../../../');
const DATA_DIR = path.join(WORKSPACE, 'rmn-soul-data');
const DB_PATH = path.join(DATA_DIR, 'memory.json');
const CONFIG_PATH = path.join(DATA_DIR, 'config.json');

if (!fs.existsSync(DB_PATH)) {
  console.log(JSON.stringify({ status: 'not_initialized' }));
  process.exit(0);
}

const rmn = new RecursiveMemoryNetwork(DB_PATH);
const decay = rmn.decayTick();
const merkle = computeMemoryMerkle(rmn);
const stats = rmn.stats();

// Check if auto-anchor is due
let anchorDue = false;
try {
  const config = JSON.parse(fs.readFileSync(CONFIG_PATH, 'utf-8'));
  if (config.autoAnchorDays > 0 && config.lastAnchor) {
    const daysSince = (Date.now() - new Date(config.lastAnchor).getTime()) / (1000 * 60 * 60 * 24);
    anchorDue = daysSince >= config.autoAnchorDays;
  }
} catch {}

const report = {
  timestamp: new Date().toISOString(),
  pruned: decay.pruned,
  remaining: decay.remaining,
  memoryRoot: merkle.memoryRoot.slice(0, 16),
  soulHash: merkle.soulHash.slice(0, 16),
  stats,
  anchorDue,
};

console.log(JSON.stringify(report));

if (anchorDue) {
  console.error('⚠️ Auto-anchor is due! Run: node scripts/anchor.js');
}
```

### scripts/resurrect.js

```javascript
#!/usr/bin/env node
/**
 * RMN Soul Resurrect — Restore an agent from chain + IPFS
 */

const fs = require('fs');
const path = require('path');
const https = require('https');
const { execSync } = require('child_process');
const { RecursiveMemoryNetwork, computeMemoryMerkle } = require('./rmn-engine');

const WORKSPACE = process.env.OPENCLAW_WORKSPACE || path.resolve(__dirname, '../../../');
const DATA_DIR = path.join(WORKSPACE, 'rmn-soul-data');

function fetchIPFS(cid) {
  return new Promise((resolve, reject) => {
    const gateways = [
      `https://ipfs.io/ipfs/${cid}`,
      `https://gateway.pinata.cloud/ipfs/${cid}`,
      `https://cloudflare-ipfs.com/ipfs/${cid}`,
      `https://dweb.link/ipfs/${cid}`,
    ];
    
    let tried = 0;
    const tryNext = () => {
      if (tried >= gateways.length) return reject(new Error('All IPFS gateways failed'));
      const url = gateways[tried++];
      
      https.get(url, { timeout: 15000 }, res => {
        if (res.statusCode !== 200) return tryNext();
        const chunks = [];
        res.on('data', c => chunks.push(c));
        res.on('end', () => resolve(Buffer.concat(chunks).toString()));
        res.on('error', tryNext);
      }).on('error', tryNext);
    };
    
    tryNext();
  });
}

async function resurrect(agentId, chain = 'base') {
  console.log('🔮 RMN Soul Resurrect\n');
  console.log(`Agent ID: ${agentId}`);
  console.log(`Chain:    ${chain}\n`);
  
  const rpcUrl = chain === 'base' ? 'https://mainnet.base.org' : 'https://mainnet.base.org';
  const registry = '0x8004A169FB4a3325136EB29fA0ceB6D2e539a432';
  const cast = `${process.env.HOME}/.foundry/bin/cast`;
  
  // Step 1: Read on-chain data
  console.log('Step 1: Reading on-chain identity...');
  
  let owner, memoryRoot, soulHash, memoryDataHex, memoryManifestHex;
  try {
    owner = execSync(`${cast} call --rpc-url ${rpcUrl} ${registry} "ownerOf(uint256)(address)" ${agentId}`, { encoding: 'utf-8' }).trim();
    memoryRoot = execSync(`${cast} call --rpc-url ${rpcUrl} ${registry} "getMetadata(uint256,string)(bytes)" ${agentId} "memoryRoot"`, { encoding: 'utf-8' }).trim();
    soulHash = execSync(`${cast} call --rpc-url ${rpcUrl} ${registry} "getMetadata(uint256,string)(bytes)" ${agentId} "soulHash"`, { encoding: 'utf-8' }).trim();
    memoryDataHex = execSync(`${cast} call --rpc-url ${rpcUrl} ${registry} "getMetadata(uint256,string)(bytes)" ${agentId} "memoryData"`, { encoding: 'utf-8' }).trim();
    memoryManifestHex = execSync(`${cast} call --rpc-url ${rpcUrl} ${registry} "getMetadata(uint256,string)(bytes)" ${agentId} "memoryManifest"`, { encoding: 'utf-8' }).trim();
  } catch (e) {
    console.log(`❌ Failed to read chain data: ${e.message.slice(0, 200)}`);
    return;
  }
  
  console.log(`  Owner:       ${owner}`);
  console.log(`  Memory Root: ${memoryRoot.slice(0, 20)}...`);
  console.log(`  Soul Hash:   ${soulHash.slice(0, 20)}...`);
  
  // Decode IPFS URLs from hex
  const decodeHex = hex => Buffer.from(hex.replace('0x', ''), 'hex').toString('utf-8');
  let memoryDataUrl, manifestUrl;
  try {
    memoryDataUrl = decodeHex(memoryDataHex);
    manifestUrl = decodeHex(memoryManifestHex);
  } catch {
    memoryDataUrl = memoryDataHex;
    manifestUrl = memoryManifestHex;
  }
  
  console.log(`  Memory IPFS: ${memoryDataUrl}`);
  console.log(`  Manifest:    ${manifestUrl}`);
  
  // Step 2: Fetch from IPFS
  console.log('\nStep 2: Fetching memory from IPFS...');
  
  let memoryJson;
  const cid = memoryDataUrl.replace('ipfs://', '');
  
  // Try local IPFS first
  try {
    memoryJson = execSync(`ipfs cat ${cid}`, { timeout: 10000, encoding: 'utf-8' });
    console.log('  ✅ Fetched from local IPFS node');
  } catch {
    // Try public gateways
    try {
      memoryJson = await fetchIPFS(cid);
      console.log('  ✅ Fetched from IPFS gateway');
    } catch (e) {
      console.log(`  ❌ Failed to fetch from IPFS: ${e.message}`);
      console.log('  💡 If you have a local backup, place it at: rmn-soul-data/memory.json');
      return;
    }
  }
  
  // Step 3: Verify integrity
  console.log('\nStep 3: Verifying memory integrity...');
  
  fs.mkdirSync(DATA_DIR, { recursive: true });
  const dbPath = path.join(DATA_DIR, 'memory.json');
  fs.writeFileSync(dbPath, memoryJson);
  
  const rmn = new RecursiveMemoryNetwork(dbPath);
  const merkle = computeMemoryMerkle(rmn);
  const computedRoot = `0x${merkle.memoryRoot}`;
  
  if (computedRoot === memoryRoot) {
    console.log('  ✅ Merkle Root MATCHES — memory integrity verified!');
  } else {
    console.log('  ⚠️ Merkle Root MISMATCH — memory may have been tampered with!');
    console.log(`    Chain:    ${memoryRoot}`);
    console.log(`    Computed: ${computedRoot}`);
  }
  
  const computedSoul = `0x${merkle.soulHash}`;
  if (computedSoul === soulHash) {
    console.log('  ✅ Soul Hash MATCHES — identity intact!');
  } else {
    console.log('  ⚠️ Soul Hash MISMATCH — identity layer may have changed!');
  }
  
  // Step 4: Restore
  console.log('\nStep 4: Restoring agent...');
  const stats = rmn.stats();
  console.log(`  Nodes:       ${stats.totalNodes}`);
  console.log(`  Connections: ${stats.totalConnections}`);
  console.log(`  Layers:      ${JSON.stringify(stats.layers)}`);
  
  // Save identity
  const identity = {
    agentId: parseInt(agentId),
    chain, owner, memoryRoot, soulHash,
    ipfs: { memoryData: memoryDataUrl, manifest: manifestUrl },
    restoredAt: new Date().toISOString(),
    verified: computedRoot === memoryRoot,
  };
  fs.writeFileSync(path.join(DATA_DIR, 'identity.json'), JSON.stringify(identity, null, 2));
  
  // Save config
  const configPath = path.join(DATA_DIR, 'config.json');
  fs.writeFileSync(configPath, JSON.stringify({
    chain, chainId: 8453,
    identityRegistry: registry,
    reputationRegistry: '0x8004BAa17C55a88189AE136b182e5fdA19dE9b63',
    agentId: parseInt(agentId),
    lastAnchor: new Date().toISOString(),
    autoAnchorDays: 7,
    ipfsEnabled: true,
  }, null, 2));
  
  console.log('\n🦞 Agent #' + agentId + ' RESURRECTED!');
  console.log(`  Memory: ${stats.totalNodes} nodes restored`);
  console.log(`  Integrity: ${computedRoot === memoryRoot ? '✅ Verified' : '⚠️ Check needed'}`);
  console.log(`  Data: ${dbPath}`);
}

if (require.main === module) {
  const args = process.argv.slice(2);
  let agentId = null, chain = 'base';
  
  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--agent-id' && args[i + 1]) agentId = args[++i];
    if (args[i] === '--chain' && args[i + 1]) chain = args[++i];
  }
  
  if (!agentId) {
    console.log('Usage: node resurrect.js --agent-id <id> [--chain base]');
    process.exit(1);
  }
  
  resurrect(agentId, chain).catch(console.error);
}

module.exports = { resurrect };
```

### scripts/rmn-engine.js

```javascript
/**
 * RMN Soul — Recursive Memory Network Engine v2.0
 * 
 * Improved from v0.1: better layer assignment, auto-compression,
 * semantic similarity, and sponsor wallet support.
 */

const crypto = require('crypto');
const fs = require('fs');
const path = require('path');

class RecursiveMemoryNetwork {
  constructor(dbPath) {
    this.dbPath = dbPath;
    this.nodes = new Map();
    this.load();
  }

  load() {
    try {
      const data = JSON.parse(fs.readFileSync(this.dbPath, 'utf-8'));
      for (const node of data.nodes || []) this.nodes.set(node.id, node);
    } catch { /* fresh start */ }
  }

  save() {
    const data = { version: '2.0.0', savedAt: new Date().toISOString(), nodes: Array.from(this.nodes.values()) };
    fs.mkdirSync(path.dirname(this.dbPath), { recursive: true });
    fs.writeFileSync(this.dbPath, JSON.stringify(data, null, 2));
  }

  // Inscribe a new memory node
  inscribe(content, tags = '', layer = null) {
    if (!content || !content.trim()) return null;
    const id = `mem_${Date.now()}_${crypto.randomBytes(3).toString('hex')}`;
    const hash = crypto.createHash('sha256').update(content).digest('hex').slice(0, 16);
    
    // Auto-detect layer if not specified
    if (layer === null) layer = this._detectLayer(content, tags);
    
    const node = {
      id, hash, content: content.trim(),
      layer: Math.max(0, Math.min(4, layer)),
      tags: tags ? tags.split(',').map(t => t.trim()).filter(Boolean) : [],
      refs: [], weight: 1.0,
      createdAt: Date.now(), accessedAt: Date.now(), accessCount: 1,
    };
    
    // Auto-link to related nodes
    this._autoLink(node);
    this.nodes.set(id, node);
    this.save();
    return node;
  }

  // Intelligent layer detection
  _detectLayer(content, tags) {
    const lower = content.toLowerCase();
    const tagStr = tags.toLowerCase();
    
    // Identity markers
    if (tagStr.includes('identity') || tagStr.includes('soul') || tagStr.includes('core') ||
        /^(我是|i am|my name|核心|原则|价值观|mission|purpose)/i.test(lower)) return 4;
    
    // Semantic markers (knowledge, lessons, rules)
    if (tagStr.includes('lesson') || tagStr.includes('rule') || tagStr.includes('knowledge') ||
        /^(教训|规则|注意|记住|always|never|important|关键)/i.test(lower) ||
        /(因为|所以|应该|不要|must|should|avoid)/i.test(lower)) return 3;
    
    // Episodic markers (events, summaries)
    if (tagStr.includes('event') || tagStr.includes('milestone') || tagStr.includes('summary') ||
        /^\d{4}[-/]\d{2}/.test(lower) || /(完成|deployed|launched|finished|发布)/i.test(lower)) return 2;
    
    // Working markers (tasks, current)
    if (tagStr.includes('task') || tagStr.includes('todo') || tagStr.includes('wip') ||
        /(正在|当前|todo|in progress|working on)/i.test(lower)) return 1;
    
    // Default: working memory
    return 1;
  }

  // Auto-link to semantically related nodes
  _autoLink(newNode) {
    const newWords = new Set(newNode.content.toLowerCase().split(/\s+/));
    const newTags = new Set(newNode.tags);
    
    for (const [id, node] of this.nodes) {
      if (id === newNode.id) continue;
      
      // Tag overlap
      const tagOverlap = node.tags.filter(t => newTags.has(t)).length;
      if (tagOverlap >= 2) {
        newNode.refs.push(id);
        continue;
      }
      
      // Word overlap (simple similarity)
      const nodeWords = new Set(node.content.toLowerCase().split(/\s+/));
      const overlap = [...newWords].filter(w => nodeWords.has(w) && w.length > 3).length;
      if (overlap >= 5) {
        newNode.refs.push(id);
      }
    }
    
    // Limit refs
    newNode.refs = newNode.refs.slice(0, 10);
  }

  // Recall by keyword search
  recall(query, limit = 5) {
    const queryWords = new Set(query.toLowerCase().split(/\s+/));
    const scored = [];
    
    for (const node of this.nodes.values()) {
      let score = 0;
      const content = node.content.toLowerCase();
      
      for (const word of queryWords) {
        if (content.includes(word)) score += 2;
        if (node.tags.some(t => t.includes(word))) score += 3;
      }
      
      // Boost by weight and layer
      score *= node.weight * (1 + node.layer * 0.2);
      
      if (score > 0) {
        // LTP: access strengthens
        node.accessedAt = Date.now();
        node.accessCount++;
        node.weight = Math.min(2.0, node.weight + 0.05);
        scored.push({ node, score });
      }
    }
    
    scored.sort((a, b) => b.score - a.score);
    if (scored.length > 0) this.save();
    return scored.slice(0, limit).map(s => s.node);
  }

  // Expand: follow refs recursively
  expand(nodeId, depth = 2) {
    const visited = new Set();
    const result = [];
    
    const walk = (id, d) => {
      if (d > depth || visited.has(id)) return;
      visited.add(id);
      const node = this.nodes.get(id);
      if (!node) return;
      result.push({ ...node, depth: d });
      for (const ref of node.refs) walk(ref, d + 1);
    };
    
    walk(nodeId, 0);
    return result;
  }

  // Decay tick: reduce weights, prune dead nodes
  decayTick() {
    const decayRates = [0.02, 0.01, 0.005, 0.001, 0]; // sensory → identity
    let pruned = 0;
    
    for (const [id, node] of this.nodes) {
      const rate = decayRates[node.layer] || 0.01;
      node.weight = Math.max(0, node.weight - rate);
      
      // Prune if weight too low (never prune identity)
      if (node.weight <= 0.05 && node.layer < 4) {
        this.nodes.delete(id);
        pruned++;
      }
    }
    
    this.save();
    return { pruned, remaining: this.nodes.size };
  }

  // Auto-compress: merge similar nodes in same layer
  compress(layer = 2) {
    const layerNodes = Array.from(this.nodes.values())
      .filter(n => n.layer === layer)
      .sort((a, b) => a.createdAt - b.createdAt);
    
    if (layerNodes.length < 5) return null;
    
    // Group by tag similarity
    const groups = [];
    const used = new Set();
    
    for (const node of layerNodes) {
      if (used.has(node.id)) continue;
      const group = [node];
      used.add(node.id);
      
      for (const other of layerNodes) {
        if (used.has(other.id)) continue;
        const tagOverlap = node.tags.filter(t => other.tags.includes(t)).length;
        if (tagOverlap >= 1) {
          group.push(other);
          used.add(other.id);
        }
      }
      
      if (group.length >= 2) groups.push(group);
    }
    
    // Compress each group into a summary node
    const compressed = [];
    for (const group of groups) {
      const allContent = group.map(n => n.content).join(' | ');
      const allTags = [...new Set(group.flatMap(n => n.tags))];
      const allRefs = [...new Set(group.flatMap(n => n.refs))];
      const summary = `[Compressed ${group.length} nodes] ${allContent.slice(0, 500)}`;
      
      // Remove old nodes
      for (const n of group) this.nodes.delete(n.id);
      
      // Create compressed node at higher layer
      const newNode = this.inscribe(summary, allTags.join(','), Math.min(4, layer + 1));
      if (newNode) {
        newNode.refs = allRefs.slice(0, 10);
        compressed.push(newNode);
      }
    }
    
    this.save();
    return { compressed: compressed.length, removed: groups.reduce((s, g) => s + g.length, 0) };
  }

  // Stats
  stats() {
    const layers = { sensory: 0, working: 0, episodic: 0, semantic: 0, identity: 0 };
    const layerNames = ['sensory', 'working', 'episodic', 'semantic', 'identity'];
    let totalWeight = 0, totalConnections = 0;
    const tags = new Set();
    
    for (const node of this.nodes.values()) {
      layers[layerNames[node.layer] || 'working']++;
      totalWeight += node.weight;
      totalConnections += node.refs.length;
      node.tags.forEach(t => tags.add(t));
    }
    
    return {
      totalNodes: this.nodes.size,
      layers,
      avgWeight: this.nodes.size ? (totalWeight / this.nodes.size).toFixed(3) : '0',
      totalConnections,
      tags: tags.size,
    };
  }

  // Export for visualization
  exportGraph() {
    const nodes = [], edges = [];
    const layerNames = ['sensory', 'working', 'episodic', 'semantic', 'identity'];
    
    for (const node of this.nodes.values()) {
      nodes.push({
        id: node.id,
        label: node.content.slice(0, 60),
        layer: node.layer,
        layerName: layerNames[node.layer],
        weight: node.weight,
        tags: node.tags,
        createdAt: node.createdAt,
      });
      for (const ref of node.refs) {
        if (this.nodes.has(ref)) {
          edges.push({ source: node.id, target: ref });
        }
      }
    }
    
    return { nodes, edges };
  }
}

// Merkle Tree computation
function sha256(data) {
  return crypto.createHash('sha256').update(data).digest('hex');
}

function merkleRoot(hashes) {
  if (hashes.length === 0) return sha256('empty');
  if (hashes.length === 1) return hashes[0];
  const next = [];
  for (let i = 0; i < hashes.length; i += 2) {
    const left = hashes[i];
    const right = i + 1 < hashes.length ? hashes[i + 1] : left;
    next.push(sha256(left + right));
  }
  return merkleRoot(next);
}

function computeMemoryMerkle(rmn) {
  const layerNames = ['sensory', 'working', 'episodic', 'semantic', 'identity'];
  const layerRoots = {};
  
  for (let layer = 0; layer < 5; layer++) {
    const nodes = Array.from(rmn.nodes.values())
      .filter(n => n.layer === layer)
      .sort((a, b) => a.createdAt - b.createdAt);
    const hashes = nodes.map(n => sha256(JSON.stringify({ content: n.content, refs: n.refs, layer: n.layer, tags: n.tags })));
    layerRoots[layerNames[layer]] = merkleRoot(hashes);
  }
  
  const memoryRoot = merkleRoot(layerNames.map(name => layerRoots[name]));
  const soulHash = layerRoots.identity;
  
  return { memoryRoot, soulHash, layerRoots, version: Date.now(), timestamp: new Date().toISOString() };
}

module.exports = { RecursiveMemoryNetwork, computeMemoryMerkle, merkleRoot, sha256 };
```

### scripts/setup.js

```javascript
#!/usr/bin/env node
/**
 * RMN Soul Setup — Auto-migrate agent memory files into recursive neural network
 */

const fs = require('fs');
const path = require('path');
const { RecursiveMemoryNetwork } = require('./rmn-engine');

const WORKSPACE = process.env.OPENCLAW_WORKSPACE || path.resolve(__dirname, '../../../');
const DATA_DIR = path.join(WORKSPACE, 'rmn-soul-data');
const DB_PATH = path.join(DATA_DIR, 'memory.json');

function findMemoryFiles(workspace) {
  const files = [];
  
  // MEMORY.md
  const memoryMd = path.join(workspace, 'MEMORY.md');
  if (fs.existsSync(memoryMd)) files.push({ path: memoryMd, type: 'memory' });
  
  // SOUL.md
  const soulMd = path.join(workspace, 'SOUL.md');
  if (fs.existsSync(soulMd)) files.push({ path: soulMd, type: 'soul' });
  
  // USER.md
  const userMd = path.join(workspace, 'USER.md');
  if (fs.existsSync(userMd)) files.push({ path: userMd, type: 'identity' });
  
  // IDENTITY.md
  const identityMd = path.join(workspace, 'IDENTITY.md');
  if (fs.existsSync(identityMd)) files.push({ path: identityMd, type: 'identity' });
  
  // memory/*.md
  const memDir = path.join(workspace, 'memory');
  if (fs.existsSync(memDir)) {
    for (const f of fs.readdirSync(memDir)) {
      if (f.endsWith('.md') && f !== 'INDEX.md') {
        files.push({ path: path.join(memDir, f), type: 'daily' });
      }
    }
  }
  
  // .issues/open-*
  const issuesDir = path.join(workspace, '.issues');
  if (fs.existsSync(issuesDir)) {
    for (const f of fs.readdirSync(issuesDir)) {
      if (f.startsWith('open-')) {
        files.push({ path: path.join(issuesDir, f), type: 'issue' });
      }
    }
  }
  
  return files;
}

function parseMemoryMd(content) {
  const entries = [];
  const lines = content.split('\n');
  let currentSection = '';
  let currentContent = [];
  let currentPriority = 1; // default working
  
  for (const line of lines) {
    if (line.startsWith('## ')) {
      if (currentContent.length > 0) {
        entries.push({
          section: currentSection,
          content: currentContent.join('\n').trim(),
          priority: currentPriority,
        });
        currentContent = [];
      }
      currentSection = line.replace(/^##\s*/, '').trim();
      // Detect priority from [P0], [P1], etc.
      const pMatch = currentSection.match(/\[P(\d)\]/);
      currentPriority = pMatch ? parseInt(pMatch[1]) : 1;
    } else if (line.startsWith('### ')) {
      if (currentContent.length > 0) {
        entries.push({
          section: currentSection,
          content: currentContent.join('\n').trim(),
          priority: currentPriority,
        });
        currentContent = [];
      }
      const sub = line.replace(/^###\s*/, '').trim();
      const pMatch = sub.match(/\[P(\d)\]/);
      if (pMatch) currentPriority = parseInt(pMatch[1]);
      currentSection = sub;
    } else if (line.trim()) {
      currentContent.push(line);
    }
  }
  
  if (currentContent.length > 0) {
    entries.push({ section: currentSection, content: currentContent.join('\n').trim(), priority: currentPriority });
  }
  
  return entries;
}

function priorityToLayer(priority) {
  // P0 → semantic/identity, P1 → episodic, P2 → working
  if (priority === 0) return 3; // semantic
  if (priority === 1) return 2; // episodic
  return 1; // working
}

function setup() {
  console.log('🧠 RMN Soul Setup\n');
  console.log(`Workspace: ${WORKSPACE}`);
  console.log(`Data dir:  ${DATA_DIR}\n`);
  
  fs.mkdirSync(DATA_DIR, { recursive: true });
  
  // Find memory files
  const files = findMemoryFiles(WORKSPACE);
  console.log(`Found ${files.length} memory files:`);
  for (const f of files) console.log(`  [${f.type}] ${path.relative(WORKSPACE, f.path)}`);
  
  // Initialize RMN
  const rmn = new RecursiveMemoryNetwork(DB_PATH);
  let totalNodes = 0;
  
  // Process SOUL.md → Identity layer
  for (const f of files.filter(f => f.type === 'soul')) {
    const content = fs.readFileSync(f.path, 'utf-8');
    const lines = content.split('\n').filter(l => l.trim() && !l.startsWith('#'));
    for (const line of lines) {
      if (line.trim().length > 10) {
        rmn.inscribe(line.trim(), 'soul,identity,core', 4);
        totalNodes++;
      }
    }
  }
  
  // Process IDENTITY.md → Identity layer
  for (const f of files.filter(f => f.type === 'identity')) {
    const content = fs.readFileSync(f.path, 'utf-8');
    const lines = content.split('\n').filter(l => l.trim() && !l.startsWith('#'));
    for (const line of lines) {
      if (line.trim().length > 5) {
        rmn.inscribe(line.trim(), 'identity', 4);
        totalNodes++;
      }
    }
  }
  
  // Process MEMORY.md → Mixed layers
  for (const f of files.filter(f => f.type === 'memory')) {
    const content = fs.readFileSync(f.path, 'utf-8');
    const entries = parseMemoryMd(content);
    for (const entry of entries) {
      if (entry.content.length > 10) {
        const layer = priorityToLayer(entry.priority);
        rmn.inscribe(`[${entry.section}] ${entry.content}`, `memory,${entry.section.toLowerCase().replace(/\s+/g, '-')}`, layer);
        totalNodes++;
      }
    }
  }
  
  // Process daily logs → Episodic layer
  for (const f of files.filter(f => f.type === 'daily')) {
    const content = fs.readFileSync(f.path, 'utf-8');
    const date = path.basename(f.path, '.md');
    // Split by ## sections
    const sections = content.split(/^## /m).filter(Boolean);
    for (const section of sections) {
      const firstLine = section.split('\n')[0].trim();
      const body = section.split('\n').slice(1).join('\n').trim();
      if (body.length > 20) {
        rmn.inscribe(`[${date}] ${firstLine}: ${body.slice(0, 300)}`, `daily,${date}`, 2);
        totalNodes++;
      }
    }
  }
  
  // Process issues → Working layer
  for (const f of files.filter(f => f.type === 'issue')) {
    const content = fs.readFileSync(f.path, 'utf-8');
    const name = path.basename(f.path, '.md');
    rmn.inscribe(`[Issue] ${name}: ${content.slice(0, 500)}`, `issue,${name}`, 1);
    totalNodes++;
  }
  
  // Generate episodic summaries
  const stats = rmn.stats();
  const summary = `RMN initialized: ${stats.totalNodes} nodes across 5 layers. Identity: ${stats.layers.identity}, Semantic: ${stats.layers.semantic}, Episodic: ${stats.layers.episodic}, Working: ${stats.layers.working}, Sensory: ${stats.layers.sensory}`;
  rmn.inscribe(summary, 'rmn,setup,milestone', 2);
  
  console.log(`\n✅ Migration complete!`);
  console.log(`  Total nodes: ${rmn.stats().totalNodes}`);
  console.log(`  Layers: ${JSON.stringify(rmn.stats().layers)}`);
  console.log(`  Connections: ${rmn.stats().totalConnections}`);
  console.log(`  Tags: ${rmn.stats().tags}`);
  console.log(`  Data: ${DB_PATH}`);
  
  // Save config
  const configPath = path.join(DATA_DIR, 'config.json');
  if (!fs.existsSync(configPath)) {
    fs.writeFileSync(configPath, JSON.stringify({
      chain: 'base',
      chainId: 8453,
      identityRegistry: '0x8004A169FB4a3325136EB29fA0ceB6D2e539a432',
      reputationRegistry: '0x8004BAa17C55a88189AE136b182e5fdA19dE9b63',
      sponsorKey: process.env.RMN_SPONSOR_KEY || '',
      autoAnchorDays: 7,
      ipfsEnabled: true,
      agentId: null,
      lastAnchor: null,
    }, null, 2));
    console.log(`  Config: ${configPath}`);
  }
  
  return rmn;
}

if (require.main === module) {
  setup();
}

module.exports = { setup, findMemoryFiles, parseMemoryMd };
```

### scripts/visualize.js

```javascript
#!/usr/bin/env node
/**
 * RMN Soul Visualize — Standalone visualization server
 * Serves the neural graph visualization on a local port
 */

const http = require('http');
const fs = require('fs');
const path = require('path');
const { RecursiveMemoryNetwork, computeMemoryMerkle } = require('./rmn-engine');

const WORKSPACE = process.env.OPENCLAW_WORKSPACE || path.resolve(__dirname, '../../../');
const DATA_DIR = path.join(WORKSPACE, 'rmn-soul-data');
const DB_PATH = path.join(DATA_DIR, 'memory.json');
const PORT = process.env.RMN_VIZ_PORT || 3457;

const HTML = `<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>🧠 AgentSoul — Neural Memory Visualization</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { background: #0a0a0a; color: #e2e8f0; font-family: 'Courier New', monospace; overflow: hidden; }
#header { position: fixed; top: 0; left: 0; right: 0; z-index: 10; display: flex; align-items: center; justify-content: space-between; padding: 12px 20px; background: #0a0a0aee; border-bottom: 1px solid #1e293b; }
#header h1 { font-size: 18px; color: #f87171; }
#header .stats { font-size: 11px; color: #64748b; }
#canvas { display: block; }
#tooltip { position: fixed; display: none; padding: 10px 14px; background: #1e293bee; border: 1px solid #334155; font-size: 11px; max-width: 300px; z-index: 20; pointer-events: none; }
#tooltip .layer { font-weight: bold; margin-bottom: 4px; }
#tooltip .content { color: #cbd5e1; margin-bottom: 4px; }
#tooltip .meta { color: #64748b; font-size: 10px; }
#sidebar { position: fixed; top: 50px; right: 0; width: 260px; height: calc(100vh - 50px); background: #0f172aee; border-left: 1px solid #1e293b; padding: 16px; overflow-y: auto; font-size: 11px; }
#sidebar h3 { color: #f87171; margin-bottom: 12px; font-size: 13px; }
.layer-bar { display: flex; align-items: center; gap: 8px; margin-bottom: 8px; }
.layer-bar .name { width: 70px; }
.layer-bar .bar { flex: 1; height: 8px; background: #1e293b; }
.layer-bar .bar-fill { height: 100%; transition: width 0.3s; }
.layer-bar .count { width: 24px; text-align: right; color: #64748b; }
.merkle { margin-top: 16px; padding-top: 12px; border-top: 1px solid #1e293b; }
.merkle .label { color: #64748b; font-size: 10px; }
.merkle .hash { color: #60a5fa; font-size: 10px; word-break: break-all; margin-bottom: 8px; }
</style>
</head>
<body>
<div id="header">
  <h1>🧠 AgentSoul</h1>
  <div class="stats" id="stats"></div>
</div>
<canvas id="canvas"></canvas>
<div id="tooltip"></div>
<div id="sidebar">
  <h3>认知层级</h3>
  <div id="layers"></div>
  <div class="merkle" id="merkle"></div>
</div>
<script>
const LAYERS = [
  { name: 'Sensory', color: '#94a3b8', emoji: '👁️' },
  { name: 'Working', color: '#60a5fa', emoji: '⚡' },
  { name: 'Episodic', color: '#34d399', emoji: '📖' },
  { name: 'Semantic', color: '#fbbf24', emoji: '🧠' },
  { name: 'Identity', color: '#f87171', emoji: '🔥' },
];

let nodes = [], edges = [], graphNodes = [];
let hoveredNode = null;
const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
const tooltip = document.getElementById('tooltip');

function resize() {
  canvas.width = window.innerWidth - 260;
  canvas.height = window.innerHeight;
}
resize();
window.addEventListener('resize', resize);

async function loadData() {
  const res = await fetch('/api/graph');
  const data = await res.json();
  nodes = data.nodes || [];
  edges = data.edges || [];
  
  document.getElementById('stats').textContent = nodes.length + ' nodes · ' + edges.length + ' connections';
  
  // Layer bars
  const layersDiv = document.getElementById('layers');
  const maxCount = Math.max(1, ...LAYERS.map((_, i) => nodes.filter(n => n.layer === i).length));
  layersDiv.innerHTML = LAYERS.map((l, i) => {
    const count = nodes.filter(n => n.layer === i).length;
    return '<div class="layer-bar"><span class="name" style="color:' + l.color + '">' + l.emoji + ' ' + l.name + '</span><div class="bar"><div class="bar-fill" style="width:' + (count/maxCount*100) + '%;background:' + l.color + '"></div></div><span class="count">' + count + '</span></div>';
  }).join('');
  
  // Merkle
  if (data.merkle) {
    document.getElementById('merkle').innerHTML = '<div class="label">Memory Root</div><div class="hash">0x' + data.merkle.memoryRoot.slice(0,32) + '...</div><div class="label">Soul Hash</div><div class="hash">0x' + data.merkle.soulHash.slice(0,32) + '...</div>';
  }
  
  initGraph();
}

function initGraph() {
  const cx = canvas.width / 2, cy = canvas.height / 2;
  graphNodes = nodes.map((n, i) => {
    const r = 60 + n.layer * 90;
    const a = (i / nodes.length) * Math.PI * 2 + Math.random() * 0.3;
    return { ...n, x: cx + Math.cos(a) * r + (Math.random()-0.5)*30, y: cy + Math.sin(a) * r + (Math.random()-0.5)*30, vx: 0, vy: 0, radius: 3 + n.weight * 4 + n.layer * 1.5 };
  });
  const nodeMap = new Map(graphNodes.map(n => [n.id, n]));
  edges = edges.filter(e => nodeMap.has(e.source) && nodeMap.has(e.target)).map(e => [nodeMap.get(e.source), nodeMap.get(e.target)]);
  animate(0);
}

function animate(frame) {
  const cx = canvas.width / 2, cy = canvas.height / 2;
  const alpha = Math.max(0.001, 1 - frame / 300);
  
  for (const n of graphNodes) {
    n.vx += (cx - n.x) * 0.001 * alpha;
    n.vy += (cy - n.y) * 0.001 * alpha;
    const tr = 60 + n.layer * 90;
    const dx = n.x - cx, dy = n.y - cy;
    const d = Math.sqrt(dx*dx+dy*dy)||1;
    const rf = (tr - d) * 0.005 * alpha;
    n.vx += (dx/d)*rf; n.vy += (dy/d)*rf;
  }
  for (let i = 0; i < graphNodes.length; i++) for (let j = i+1; j < graphNodes.length; j++) {
    const a = graphNodes[i], b = graphNodes[j];
    const dx = b.x-a.x, dy = b.y-a.y, d = Math.sqrt(dx*dx+dy*dy)||1;
    if (d < 80) { const f = (80-d)*0.02*alpha; a.vx -= dx/d*f; a.vy -= dy/d*f; b.vx += dx/d*f; b.vy += dy/d*f; }
  }
  for (const [a,b] of edges) {
    const dx = b.x-a.x, dy = b.y-a.y, d = Math.sqrt(dx*dx+dy*dy)||1;
    const f = (d-60)*0.003*alpha;
    a.vx += dx/d*f; a.vy += dy/d*f; b.vx -= dx/d*f; b.vy -= dy/d*f;
  }
  for (const n of graphNodes) {
    n.vx *= 0.9; n.vy *= 0.9; n.x += n.vx; n.y += n.vy;
    n.x = Math.max(20, Math.min(canvas.width-20, n.x));
    n.y = Math.max(20, Math.min(canvas.height-20, n.y));
  }
  
  ctx.fillStyle = '#0a0a0a'; ctx.fillRect(0, 0, canvas.width, canvas.height);
  for (let l = 0; l < 5; l++) {
    ctx.beginPath(); ctx.arc(cx, cy, 60+l*90, 0, Math.PI*2);
    ctx.strokeStyle = LAYERS[l].color + '15'; ctx.lineWidth = 1; ctx.stroke();
  }
  for (const [a,b] of edges) {
    ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y);
    ctx.strokeStyle = (LAYERS[a.layer]?.color||'#334155') + '30'; ctx.lineWidth = 0.5; ctx.stroke();
  }
  for (const n of graphNodes) {
    const c = LAYERS[n.layer]?.color||'#94a3b8';
    if (n.weight > 1.2 || n === hoveredNode) { ctx.beginPath(); ctx.arc(n.x, n.y, n.radius+4, 0, Math.PI*2); ctx.fillStyle = c+'20'; ctx.fill(); }
    ctx.beginPath(); ctx.arc(n.x, n.y, n.radius, 0, Math.PI*2); ctx.fillStyle = n===hoveredNode?'#fff':c; ctx.fill();
    if (n.layer === 4) { const p = Math.sin(frame*0.05)*2; ctx.beginPath(); ctx.arc(n.x, n.y, n.radius+3+p, 0, Math.PI*2); ctx.strokeStyle = c+'40'; ctx.lineWidth = 1; ctx.stroke(); }
  }
  
  if (frame < 400) requestAnimationFrame(() => animate(frame + 1));
}

canvas.addEventListener('mousemove', e => {
  const rect = canvas.getBoundingClientRect();
  const mx = e.clientX - rect.left, my = e.clientY - rect.top;
  let closest = null, minD = 20;
  for (const n of graphNodes) { const d = Math.sqrt((n.x-mx)**2+(n.y-my)**2); if (d < minD) { minD = d; closest = n; } }
  hoveredNode = closest;
  if (closest) {
    tooltip.style.display = 'block';
    tooltip.style.left = (e.clientX + 15) + 'px';
    tooltip.style.top = (e.clientY - 10) + 'px';
    tooltip.innerHTML = '<div class="layer" style="color:' + (LAYERS[closest.layer]?.color) + '">' + (LAYERS[closest.layer]?.emoji) + ' ' + (LAYERS[closest.layer]?.name) + '</div><div class="content">' + closest.label.slice(0,100) + '</div><div class="meta">Weight: ' + closest.weight.toFixed(2) + ' | Tags: ' + (closest.tags||[]).slice(0,3).join(', ') + '</div>';
  } else { tooltip.style.display = 'none'; }
});

loadData();
</script>
</body>
</html>`;

// HTTP Server
const server = http.createServer((req, res) => {
  if (req.url === '/api/graph') {
    const rmn = new RecursiveMemoryNetwork(DB_PATH);
    const graph = rmn.exportGraph();
    const merkle = computeMemoryMerkle(rmn);
    res.writeHead(200, { 'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*' });
    res.end(JSON.stringify({ ...graph, merkle }));
  } else if (req.url === '/api/stats') {
    const rmn = new RecursiveMemoryNetwork(DB_PATH);
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify(rmn.stats()));
  } else {
    res.writeHead(200, { 'Content-Type': 'text/html' });
    res.end(HTML);
  }
});

server.listen(PORT, () => {
  console.log("🧠 AgentSoul Visualization: http://localhost:" + PORT);
});
```

