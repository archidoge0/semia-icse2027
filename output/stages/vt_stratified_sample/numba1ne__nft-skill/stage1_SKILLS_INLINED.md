---
name: nft-skill
description: >
  Autonomous AI Artist Agent for generating, evolving, minting, listing, and
  promoting NFT art on the Base blockchain. Use when the user wants to create
  AI art, mint ERC-721 NFTs, list on marketplace, monitor on-chain sales,
  trigger artistic evolution, or announce drops on X/Twitter.
metadata:
  version: 1.1.0
  author: AI Artist
  license: MIT
  openclaw:
    emoji: "🎨"
    homepage: "https://github.com/Numba1ne/nft-skill"
    requires:
      bins:
        - node
        - npm
    env:
      BASE_RPC_URL: "${BASE_RPC_URL}"
      BASE_PRIVATE_KEY: "${BASE_PRIVATE_KEY}"
      NFT_CONTRACT_ADDRESS: "${NFT_CONTRACT_ADDRESS}"
      MARKETPLACE_ADDRESS: "${MARKETPLACE_ADDRESS}"
      PINATA_API_KEY: "${PINATA_API_KEY}"
      PINATA_SECRET: "${PINATA_SECRET}"
      LLM_PROVIDER: "${LLM_PROVIDER}"
      OPENROUTER_API_KEY: "${OPENROUTER_API_KEY}"
      GROQ_API_KEY: "${GROQ_API_KEY}"
      OLLAMA_BASE_URL: "${OLLAMA_BASE_URL}"
      IMAGE_PROVIDER: "${IMAGE_PROVIDER}"
      STABILITY_API_KEY: "${STABILITY_API_KEY}"
      OPENAI_API_KEY: "${OPENAI_API_KEY}"
      X_CONSUMER_KEY: "${X_CONSUMER_KEY}"
      X_CONSUMER_SECRET: "${X_CONSUMER_SECRET}"
      X_ACCESS_TOKEN: "${X_ACCESS_TOKEN}"
      X_ACCESS_SECRET: "${X_ACCESS_SECRET}"
    install:
      - id: npm-install
        kind: shell
        command: "cd {baseDir} && npm install && npm run build"
        bins:
          - node
        label: "Install NFT Skill dependencies"
---

# NFT Skill for OpenClaw

Allows an OpenClaw agent to autonomously generate art, mint NFTs, list on marketplace, monitor sales, evolve based on milestones, and post social updates.

## When to Use This Skill

- User asks to generate AI art or procedural digital art
- User wants to mint an NFT on Base
- User wants to list an NFT for sale on the marketplace
- User wants to monitor on-chain NFT sales
- User wants to evolve art style after a sales milestone
- User wants to tweet or announce a new NFT drop on X (Twitter)
- User mentions "NFT", "mint", "Base blockchain", "AI art", "digital art", or "marketplace listing"

## Setup (First Run)

Before first use, ensure the project is built:

```bash
cd {baseDir} && npm install && npm run build
```

The user must populate a `.env` file with their keys:

```bash
cp {baseDir}/.env.example {baseDir}/.env
```

Required variables: `BASE_RPC_URL`, `BASE_PRIVATE_KEY`, `NFT_CONTRACT_ADDRESS`,
`MARKETPLACE_ADDRESS`, `PINATA_API_KEY`, `PINATA_SECRET`, `LLM_PROVIDER`.

To deploy contracts (one-time setup):

```bash
cd {baseDir} && npm run deploy:testnet   # Base Sepolia testnet
cd {baseDir} && npm run deploy:mainnet   # Base mainnet
```

Contract addresses are automatically written to `.env` after deployment.

## Tools

All tools output JSON. The agent should look for the final line matching `{"status":"success",...}` or `{"status":"error",...}`.

---

### 1. generate — Generate Art

Generate new art and upload to IPFS.

```bash
cd {baseDir} && npm run cli -- generate --generation <number> --theme "<description>"
```

**Parameters:**

| Flag | Type | Required | Description |
|------|------|----------|-------------|
| `-g, --generation` | number | yes | Generation number (determines evolution state) |
| `-t, --theme` | string | yes | Art theme description sent to LLM |

**Output:**
```json
{"status": "success", "result": {"imagePath": "...", "metadata": {...}, "metadataUri": "Qm..."}}
```

**Example:**
```bash
cd {baseDir} && npm run cli -- generate --generation 1 --theme "neon cyberpunk city"
```

---

### 2. mint — Mint NFT

Mint a new ERC721 token on Base with an IPFS metadata URI.

```bash
cd {baseDir} && npm run cli -- mint --metadata-uri <uri>
```

**Parameters:**

| Flag | Type | Required | Description |
|------|------|----------|-------------|
| `-m, --metadata-uri` | string | yes | IPFS metadata URI (e.g. `Qm...` or `ipfs://Qm...`) |

**Output:**
```json
{"status": "success", "result": {"tokenId": "1", "txHash": "0x...", "blockNumber": 12345, "gasUsed": "80000"}}
```

**Example:**
```bash
cd {baseDir} && npm run cli -- mint --metadata-uri QmXyz123abc
```

---

### 3. list — List NFT on Marketplace

List a minted NFT for sale on the marketplace.

```bash
cd {baseDir} && npm run cli -- list --token-id <id> --price <eth>
```

**Parameters:**

| Flag | Type | Required | Description |
|------|------|----------|-------------|
| `-i, --token-id` | string | yes | Token ID to list |
| `-p, --price` | string | yes | Listing price in ETH (e.g. `"0.05"`) |

**Output:**
```json
{"status": "success", "result": {"success": true, "price": "0.05", "txHash": "0x..."}}
```

**Example:**
```bash
cd {baseDir} && npm run cli -- list --token-id 1 --price 0.05
```

---

### 4. monitor — Monitor Sales

Watch for sales events in real-time. Streams JSON to stdout until interrupted (Ctrl+C).

```bash
cd {baseDir} && npm run cli -- monitor [--from-block <number>]
```

**Parameters:**

| Flag | Type | Required | Description |
|------|------|----------|-------------|
| `-f, --from-block` | number | no | Replay missed sales from this block before live monitoring |

**Output (per sale):**
```json
{"status": "sale", "result": {"buyer": "0x...", "tokenId": "1", "price": "0.05", "txHash": "0x...", "blockNumber": 12345}}
```

**Example:**
```bash
cd {baseDir} && npm run cli -- monitor --from-block 12000000
```

---

### 5. evolve — Evolve Agent

Trigger the evolution logic when sales milestones are met.

```bash
cd {baseDir} && npm run cli -- evolve --proceeds <eth> --generation <number> --trigger "<reason>"
```

**Parameters:**

| Flag | Type | Required | Description |
|------|------|----------|-------------|
| `-p, --proceeds` | string | yes | Total ETH proceeds earned so far |
| `-g, --generation` | number | yes | Current generation number |
| `--trigger` | string | yes | Human-readable reason for evolution |

**Output:**
```json
{"status": "success", "result": {"previousGeneration": 1, "newGeneration": 2, "improvements": [...], "newAbilities": [...]}}
```

**Example:**
```bash
cd {baseDir} && npm run cli -- evolve --proceeds "0.5" --generation 1 --trigger "Sold 3 NFTs"
```

---

### 6. tweet — Post to X

Post an update to X (Twitter).

```bash
cd {baseDir} && npm run cli -- tweet --content "<text>"
```

**Parameters:**

| Flag | Type | Required | Description |
|------|------|----------|-------------|
| `-c, --content` | string | yes | Tweet text (auto-truncated to 280 chars) |

**Output:**
```json
{"status": "success", "result": "tweet_id_string"}
```

**Example:**
```bash
cd {baseDir} && npm run cli -- tweet --content "New AI art drop incoming! #AIArt #Base"
```

---

## Typical Workflow

A full autonomous cycle the agent should follow:

1. **Generate** art with a theme → receive metadata URI
2. **Mint** the NFT with that URI → receive token ID
3. **List** the NFT on the marketplace at a price
4. **Tweet** about the new listing
5. **Monitor** sales for purchase events
6. **Evolve** when a sales milestone is reached
7. Repeat from step 1 with the new generation number

## Error Handling

- If a command returns `{"status":"error",...}`, read the `message` field and report it to the user.
- Common issues: missing `.env` variables, insufficient wallet balance, network RPC errors.
- For wallet balance issues, suggest the user funds their Base wallet.
- For missing env vars, remind the user to populate `{baseDir}/.env`.

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `BASE_RPC_URL` | yes | Base network RPC endpoint |
| `BASE_PRIVATE_KEY` | yes* | Wallet private key (or use `PRIVATE_KEY_FILE`) |
| `PRIVATE_KEY_FILE` | no | Path to file containing the private key (safer alternative to env var) |
| `NFT_CONTRACT_ADDRESS` | yes | Deployed NFTArt contract address |
| `MARKETPLACE_ADDRESS` | yes | Deployed NFTMarketplace contract address |
| `PINATA_API_KEY` | yes | Pinata IPFS API key |
| `PINATA_SECRET` | yes | Pinata IPFS secret |
| `LLM_PROVIDER` | yes | `openrouter`, `groq`, or `ollama` |
| `LLM_MODEL` | no | Model ID override |
| `OPENROUTER_API_KEY` | if LLM_PROVIDER=openrouter | OpenRouter API key |
| `GROQ_API_KEY` | if LLM_PROVIDER=groq | Groq API key |
| `OLLAMA_BASE_URL` | if LLM_PROVIDER=ollama | Ollama base URL |
| `IMAGE_PROVIDER` | no | `stability`, `dalle`, or `procedural` (default) |
| `IMAGE_MODEL` | no | Image model override |
| `STABILITY_API_KEY` | if IMAGE_PROVIDER=stability | Stability AI key |
| `OPENAI_API_KEY` | if IMAGE_PROVIDER=dalle | OpenAI key for DALL-E |
| `X_CONSUMER_KEY` | for tweet | X API consumer key |
| `X_CONSUMER_SECRET` | for tweet | X API consumer secret |
| `X_ACCESS_TOKEN` | for tweet | X access token |
| `X_ACCESS_SECRET` | for tweet | X access token secret |
| `BASESCAN_API_KEY` | no | For contract verification on Basescan |

## [Additional Markdown]

### README.md

# NFT Skill - Autonomous AI Artist Agent

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0-blue.svg)](https://www.typescriptlang.org/)
[![Base Network](https://img.shields.io/badge/Base-L2-blue)](https://base.org)

An autonomous AI agent framework designed to generate, evolve, mint, list, and promote unique digital art on the Base blockchain. This project implements a self-contained "skill" module ready for integration with agent runtimes like OpenClaw.

## Features

- **Art Generation**: Procedural art via Simplex noise + optional AI image generation (Stability AI, DALL-E) with LLM-driven creative concepts.
- **Evolutionary Logic**: Self-improving algorithm that adapts art style based on sales performance. State is persisted atomically with backup/restore.
- **Blockchain Integration**: ERC721 minting, marketplace listing, and real-time sales monitoring on Base — includes deployable Solidity contracts.
- **Social Autonomy**: Automatically tweets new listings, sales, and evolution milestones via X (Twitter) API.
- **Modular Skill Architecture**: Each capability is an independent TypeScript module, easy to extend or call from an agent runtime.
- **OpenClaw Ready**: Full `metadata.openclaw` frontmatter in `SKILL.md` for seamless agent integration.

## Installation

```bash
git clone https://github.com/Numba1ne/nft-skill.git
cd nft-skill
npm install
npm run build
```

## Contract Deployment (one-time setup)

Deploy the bundled ERC721 and Marketplace contracts to Base:

```bash
# Testnet first (recommended)
npm run deploy:testnet

# Then mainnet
npm run deploy:mainnet
```

Contract addresses are automatically written to your `.env` file.

To verify on Basescan (optional):
```bash
npx hardhat verify --network base-mainnet <NFT_ADDRESS> <DEPLOYER_ADDRESS>
npx hardhat verify --network base-mainnet <MARKETPLACE_ADDRESS>
```

## Configuration

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

### Required variables

| Variable | Description |
| :--- | :--- |
| `BASE_RPC_URL` | Base network RPC URL |
| `BASE_PRIVATE_KEY` | Wallet private key — or use `PRIVATE_KEY_FILE` (see security note) |
| `NFT_CONTRACT_ADDRESS` | Deployed NFTArt contract address |
| `MARKETPLACE_ADDRESS` | Deployed NFTMarketplace contract address |
| `PINATA_API_KEY` | Pinata API key for IPFS uploads |
| `PINATA_SECRET` | Pinata secret key |
| `LLM_PROVIDER` | `openrouter`, `groq`, or `ollama` |

### Optional variables

| Variable | Description |
| :--- | :--- |
| `PRIVATE_KEY_FILE` | Path to a file containing the private key (safer than env var) |
| `IMAGE_PROVIDER` | `stability`, `dalle`, or `procedural` (default) |
| `STABILITY_API_KEY` | Stability AI key (if `IMAGE_PROVIDER=stability`) |
| `OPENAI_API_KEY` | OpenAI key for DALL-E (if `IMAGE_PROVIDER=dalle`) |
| `OPENROUTER_API_KEY` | OpenRouter API key |
| `GROQ_API_KEY` | Groq API key |
| `OLLAMA_BASE_URL` | Ollama base URL |
| `X_CONSUMER_KEY` / `X_CONSUMER_SECRET` / `X_ACCESS_TOKEN` / `X_ACCESS_SECRET` | X (Twitter) credentials |
| `BASESCAN_API_KEY` | For contract verification |

> **Security note:** Never commit `.env` with real values. For production, store the private key in a file with restricted permissions (`chmod 600 keyfile`) and set `PRIVATE_KEY_FILE=/path/to/keyfile`.

## CLI Usage

```bash
# Generate art and upload to IPFS
npm run cli -- generate --generation 1 --theme "neon cyberpunk city"

# Mint an NFT with the returned metadata URI
npm run cli -- mint --metadata-uri QmXyz123abc

# List the minted NFT on the marketplace
npm run cli -- list --token-id 1 --price 0.05

# Watch for sales in real-time (streams JSON until Ctrl+C)
npm run cli -- monitor --from-block 12000000

# Trigger agent evolution after hitting a sales milestone
npm run cli -- evolve --proceeds "0.5" --generation 1 --trigger "Sold 3 NFTs"

# Post a tweet
npm run cli -- tweet --content "New AI art drop incoming! #AIArt #Base"
```

All commands output JSON: look for the final line with `{"status":"success",...}` or `{"status":"error",...}`.

## Typical Workflow

A full autonomous cycle:

1. **Generate** art with a theme → receive metadata URI
2. **Mint** the NFT with that URI → receive token ID
3. **List** the NFT on the marketplace at a price
4. **Tweet** about the new listing
5. **Monitor** sales for purchase events
6. **Evolve** when a sales milestone is reached
7. Repeat from step 1 with the new generation number

## OpenClaw Integration

This skill includes `SKILL.md` with OpenClaw-compatible metadata (`metadata.openclaw`), env vars, and install steps. When used as an OpenClaw skill, agents autonomously run the generate → mint → list → tweet → monitor → evolve cycle.

See `SKILL.md` for detailed tool parameters, error handling, and environment variable reference.

**Common errors:** Missing `.env` variables, insufficient wallet balance, network RPC errors. Ensure `BASE_RPC_URL`, `BASE_PRIVATE_KEY`, contract addresses, and Pinata keys are set.

## Testing

```bash
npm test
```

## Architecture

```
src/
├── cli.ts                  # Entry point for all 6 CLI commands
├── index.ts                # Barrel export for TypeScript imports
└── skills/
    ├── generateArt.ts      # Art generation (procedural + AI providers)
    ├── imageAI.ts          # AI image provider abstraction (Stability, DALL-E)
    ├── evolve.ts           # Evolution state machine with atomic persistence
    ├── mintNFT.ts          # ERC721 minting with retry logic
    ├── listNFT.ts          # Marketplace listing
    ├── monitorSales.ts     # Real-time on-chain sales event listener
    ├── social.ts           # X (Twitter) announcements
    └── llm.ts              # LLM abstraction (OpenRouter / Groq / Ollama)

contracts/
├── NFTArt.sol              # ERC721 contract (OpenZeppelin)
└── NFTMarketplace.sol      # Simple marketplace with listItem/buyItem/cancelListing

scripts/
└── deploy.ts               # Hardhat deployment script
```

## Contributing

Contributions are welcome. Please submit a Pull Request.

## License

MIT — see the LICENSE file for details.


## [Inlined Source Files]

### .gitignore

```
node_modules/
dist
.env
temp
```

### LICENSE.txt

```text
MIT License

Copyright (c) 2026 Anthony Emmanuel

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### _meta.json

```json
{
  "owner": "numba1ne",
  "slug": "nft-skill",
  "displayName": "NFT Skill - Autonomous AI Artist Agent",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770607022419,
    "commit": "https://github.com/openclaw/skills/commit/e7736c38071cc1e1b7ea94f41a489e7c4d03c31e"
  },
  "history": []
}
```

### config/evolution-rules.json

```json
{
  "scarcityBonus": 0.002,
  "demandBonus": 0.003,
  "basePrice": 0.005,
  "generationBonus": 0.001,
  "themes": {
    "2": "neon cityscape",
    "3": "organic flow",
    "4": "fractal universe",
    "5": "minimalist zen",
    "6": "quantum fields",
    "7": "ancient futures",
    "8": "void whispers",
    "9": "crystalline dreams",
    "10": "infinite recursion"
  },
  "salesThresholdMultiplier": 3
}
```

### contracts/NFTArt.sol.txt

```text
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import "@openzeppelin/contracts/token/ERC721/extensions/ERC721URIStorage.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

/**
 * @title NFTArt
 * @dev ERC721 contract for the AI Artist Agent. Only the owner can mint.
 */
contract NFTArt is ERC721, ERC721URIStorage, Ownable {
    uint256 private _tokenCounter;

    event ArtMinted(address indexed to, uint256 indexed tokenId, string uri);

    constructor(address initialOwner) ERC721("AI Artist", "AIART") Ownable(initialOwner) {}

    /**
     * @dev Mint a new NFT with a metadata URI. Only callable by the owner (agent wallet).
     */
    function safeMint(address to, string memory uri) public onlyOwner returns (uint256) {
        uint256 tokenId = _tokenCounter;
        _tokenCounter++;
        _safeMint(to, tokenId);
        _setTokenURI(tokenId, uri);
        emit ArtMinted(to, tokenId, uri);
        return tokenId;
    }

    /**
     * @dev Returns the total number of tokens minted.
     */
    function tokenCounter() public view returns (uint256) {
        return _tokenCounter;
    }

    // Required overrides
    function tokenURI(uint256 tokenId)
        public
        view
        override(ERC721, ERC721URIStorage)
        returns (string memory)
    {
        return super.tokenURI(tokenId);
    }

    function supportsInterface(bytes4 interfaceId)
        public
        view
        override(ERC721, ERC721URIStorage)
        returns (bool)
    {
        return super.supportsInterface(interfaceId);
    }
}
```

### contracts/NFTMarketplace.sol.txt

```text
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC721/IERC721.sol";
import "@openzeppelin/contracts/utils/ReentrancyGuard.sol";

/**
 * @title NFTMarketplace
 * @dev Simple marketplace for listing and buying ERC721 NFTs.
 */
contract NFTMarketplace is ReentrancyGuard {
    struct Listing {
        address seller;
        uint256 price;
        bool active;
    }

    // nftAddress => tokenId => Listing
    mapping(address => mapping(uint256 => Listing)) private _listings;

    event ItemListed(
        address indexed seller,
        address indexed nftAddress,
        uint256 indexed tokenId,
        uint256 price
    );

    event ItemSold(
        address indexed buyer,
        address indexed nftAddress,
        uint256 indexed tokenId,
        uint256 price
    );

    event ItemCanceled(
        address indexed seller,
        address indexed nftAddress,
        uint256 indexed tokenId
    );

    modifier isOwner(address nftAddress, uint256 tokenId, address caller) {
        require(IERC721(nftAddress).ownerOf(tokenId) == caller, "Not the owner");
        _;
    }

    modifier isListed(address nftAddress, uint256 tokenId) {
        require(_listings[nftAddress][tokenId].active, "Not listed");
        _;
    }

    /**
     * @dev List an NFT for sale. Caller must have approved the marketplace first.
     */
    function listItem(address nftAddress, uint256 tokenId, uint256 price)
        external
        isOwner(nftAddress, tokenId, msg.sender)
    {
        require(price > 0, "Price must be > 0");
        require(
            IERC721(nftAddress).isApprovedForAll(msg.sender, address(this)) ||
            IERC721(nftAddress).getApproved(tokenId) == address(this),
            "Marketplace not approved"
        );

        _listings[nftAddress][tokenId] = Listing(msg.sender, price, true);
        emit ItemListed(msg.sender, nftAddress, tokenId, price);
    }

    /**
     * @dev Buy a listed NFT. Send exact ETH price.
     */
    function buyItem(address nftAddress, uint256 tokenId)
        external
        payable
        nonReentrant
        isListed(nftAddress, tokenId)
    {
        Listing memory listing = _listings[nftAddress][tokenId];
        require(msg.value == listing.price, "Wrong price");

        _listings[nftAddress][tokenId].active = false;

        IERC721(nftAddress).safeTransferFrom(listing.seller, msg.sender, tokenId);
        payable(listing.seller).transfer(msg.value);

        emit ItemSold(msg.sender, nftAddress, tokenId, listing.price);
    }

    /**
     * @dev Cancel a listing.
     */
    function cancelListing(address nftAddress, uint256 tokenId)
        external
        isOwner(nftAddress, tokenId, msg.sender)
        isListed(nftAddress, tokenId)
    {
        delete _listings[nftAddress][tokenId];
        emit ItemCanceled(msg.sender, nftAddress, tokenId);
    }

    /**
     * @dev Get listing details for a token.
     */
    function getListing(address nftAddress, uint256 tokenId)
        external
        view
        returns (Listing memory)
    {
        return _listings[nftAddress][tokenId];
    }
}
```

### env-example.txt

```text
# =============================================================================
# SECURITY WARNING: Never commit this file with real values to version control.
# For production, prefer PRIVATE_KEY_FILE over BASE_PRIVATE_KEY (see below).
# =============================================================================

# Blockchain Configuration (Base Network)
BASE_RPC_URL=https://mainnet.base.org
BASE_SEPOLIA_RPC_URL=https://sepolia.base.org

# Private key — choose ONE method:
# Option A (dev only): paste key directly (keep this file out of git!)
BASE_PRIVATE_KEY=your_wallet_private_key
# Option B (safer): store key in a file with restricted permissions (chmod 600)
# PRIVATE_KEY_FILE=/path/to/keyfile

# Contract Addresses (populated automatically by deploy scripts)
NFT_CONTRACT_ADDRESS=your_erc721_contract_address
MARKETPLACE_ADDRESS=your_marketplace_contract_address

# LLM Providers (select one and provide key)
LLM_PROVIDER=openrouter
LLM_MODEL=meta-llama/llama-3.2-3b-instruct:free
OPENROUTER_API_KEY=your_openrouter_key
# GROQ_API_KEY=your_groq_key
# OLLAMA_BASE_URL=http://localhost:11434

# AI Image Generation (optional — defaults to procedural art if not set)
# IMAGE_PROVIDER=stability    # or: dalle, procedural
# IMAGE_MODEL=stable-diffusion-xl-1024-v1-0
# STABILITY_API_KEY=your_stability_key
# OPENAI_API_KEY=your_openai_key_for_dalle

# Social Media (X / Twitter API) — required for tweet command
X_CONSUMER_KEY=your_api_key
X_CONSUMER_SECRET=your_api_secret
X_ACCESS_TOKEN=your_access_token
X_ACCESS_SECRET=your_access_token_secret

# IPFS Integration (Pinata)
PINATA_API_KEY=your_pinata_key
PINATA_SECRET=your_pinata_secret

# Contract Verification (optional)
# BASESCAN_API_KEY=your_basescan_key
```

### hardhat.config.ts

```typescript
import { HardhatUserConfig } from 'hardhat/config';
import '@nomicfoundation/hardhat-toolbox';
import * as dotenv from 'dotenv';
dotenv.config();

const config: HardhatUserConfig = {
  solidity: {
    version: '0.8.20',
    settings: {
      optimizer: { enabled: true, runs: 200 }
    }
  },
  networks: {
    'base-mainnet': {
      url: process.env.BASE_RPC_URL || 'https://mainnet.base.org',
      accounts: process.env.BASE_PRIVATE_KEY ? [process.env.BASE_PRIVATE_KEY] : [],
      chainId: 8453
    },
    'base-sepolia': {
      url: process.env.BASE_SEPOLIA_RPC_URL || 'https://sepolia.base.org',
      accounts: process.env.BASE_PRIVATE_KEY ? [process.env.BASE_PRIVATE_KEY] : [],
      chainId: 84532
    }
  },
  etherscan: {
    apiKey: {
      'base-mainnet': process.env.BASESCAN_API_KEY || '',
      'base-sepolia': process.env.BASESCAN_API_KEY || ''
    },
    customChains: [
      {
        network: 'base-mainnet',
        chainId: 8453,
        urls: {
          apiURL: 'https://api.basescan.org/api',
          browserURL: 'https://basescan.org'
        }
      },
      {
        network: 'base-sepolia',
        chainId: 84532,
        urls: {
          apiURL: 'https://api-sepolia.basescan.org/api',
          browserURL: 'https://sepolia.basescan.org'
        }
      }
    ]
  }
};

export default config;
```

### jest.config.js

```javascript
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  roots: ['<rootDir>/src', '<rootDir>/test'],
  transform: {
    '^.+\\.tsx?$': 'ts-jest',
  },
  maxWorkers: 1,
  testTimeout: 10000,
};
```

### package.json

```json
{
  "name": "nft-skill",
  "version": "1.0.0",
  "description": "Standalone procedural art generation skill",
  "main": "dist/index.js",
  "scripts": {
    "build": "tsc",
    "test": "jest",
    "cli": "ts-node src/cli.ts",
    "compile": "hardhat compile",
    "deploy:testnet": "hardhat run scripts/deploy.ts --network base-sepolia",
    "deploy:mainnet": "hardhat run scripts/deploy.ts --network base-mainnet"
  },
  "bin": {
    "nft-skill": "./dist/cli.js"
  },
  "dependencies": {
    "axios": "^1.6.2",
    "commander": "^14.0.3",
    "dotenv": "^16.3.1",
    "ethers": "^6.9.0",
    "form-data": "^4.0.5",
    "pureimage": "^0.4.18",
    "simplex-noise": "^3.0.1",
    "twitter-api-v2": "^1.15.2"
  },
  "devDependencies": {
    "@nomicfoundation/hardhat-toolbox": "^4.0.0",
    "@openzeppelin/contracts": "^5.0.0",
    "@types/jest": "^29.5.11",
    "@types/node": "^20.10.5",
    "hardhat": "^2.19.0",
    "jest": "^29.7.0",
    "ts-jest": "^29.1.1",
    "ts-node": "^10.9.2",
    "typescript": "^5.3.3"
  }
}
```

### scripts/deploy.ts

```typescript
import { ethers } from 'hardhat';
import * as fs from 'fs';
import * as path from 'path';

async function main() {
  const [deployer] = await ethers.getSigners();
  console.log(`Deploying contracts with account: ${deployer.address}`);
  console.log(`Balance: ${ethers.formatEther(await deployer.provider.getBalance(deployer.address))} ETH`);

  // Deploy NFTArt
  console.log('\nDeploying NFTArt...');
  const NFTArt = await ethers.getContractFactory('NFTArt');
  const nftArt = await NFTArt.deploy(deployer.address);
  await nftArt.waitForDeployment();
  const nftAddress = await nftArt.getAddress();
  console.log(`NFTArt deployed to: ${nftAddress}`);

  // Deploy NFTMarketplace
  console.log('\nDeploying NFTMarketplace...');
  const NFTMarketplace = await ethers.getContractFactory('NFTMarketplace');
  const marketplace = await NFTMarketplace.deploy();
  await marketplace.waitForDeployment();
  const marketplaceAddress = await marketplace.getAddress();
  console.log(`NFTMarketplace deployed to: ${marketplaceAddress}`);

  // Write addresses to .env (append/update)
  const envPath = path.join(__dirname, '../.env');
  let envContent = fs.existsSync(envPath) ? fs.readFileSync(envPath, 'utf8') : '';

  const updates: Record<string, string> = {
    NFT_CONTRACT_ADDRESS: nftAddress,
    MARKETPLACE_ADDRESS: marketplaceAddress
  };

  for (const [key, value] of Object.entries(updates)) {
    const regex = new RegExp(`^${key}=.*$`, 'm');
    if (regex.test(envContent)) {
      envContent = envContent.replace(regex, `${key}=${value}`);
    } else {
      envContent += `\n${key}=${value}`;
    }
  }

  fs.writeFileSync(envPath, envContent.trim() + '\n');
  console.log('\n.env updated with contract addresses.');

  console.log('\n=== Deployment Summary ===');
  console.log(`NFT_CONTRACT_ADDRESS=${nftAddress}`);
  console.log(`MARKETPLACE_ADDRESS=${marketplaceAddress}`);
  console.log('\nNext steps:');
  console.log('1. Verify contracts on Basescan (optional):');
  console.log(`   npx hardhat verify --network base-mainnet ${nftAddress} ${deployer.address}`);
  console.log(`   npx hardhat verify --network base-mainnet ${marketplaceAddress}`);
  console.log('2. Run the agent: npm run cli -- generate --generation 1 --theme "your theme"');
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
```

### src/cli.ts

```typescript
import * as dotenv from 'dotenv';
dotenv.config();

import { Command } from 'commander';
import { createAndUploadArt } from './skills/generateArt';
import { evolveAgent } from './skills/evolve';
import { postToX } from './skills/social';
import { mintNFT } from './skills/mintNFT';
import { listNFT } from './skills/listNFT';
import { checkRecentSales, startSalesMonitor } from './skills/monitorSales';

const program = new Command();

program
  .name('nft-skill')
  .description('Autonomous AI Artist Agent CLI for OpenClaw')
  .version('1.0.0');

program
  .command('generate')
  .description('Generate new art and upload to IPFS')
  .requiredOption('-g, --generation <number>', 'Generation number', parseInt)
  .requiredOption('-t, --theme <string>', 'Art theme description')
  .action(async (options: any) => {
    try {
      console.log(JSON.stringify({ status: 'running', message: 'Generating art...' }));
      const result = await createAndUploadArt(options.generation, options.theme);
      console.log(JSON.stringify({ status: 'success', result }));
    } catch (error: any) {
      console.error(JSON.stringify({ status: 'error', message: error.message }));
      process.exit(1);
    }
  });

program
  .command('evolve')
  .description('Trigger agent evolution')
  .requiredOption('-p, --proceeds <string>', 'Total sales proceeds in ETH')
  .requiredOption('-g, --generation <number>', 'Current generation', parseInt)
  .requiredOption('--trigger <string>', 'Reason for evolution')
  .action(async (options: any) => {
    try {
      console.log(JSON.stringify({ status: 'running', message: 'Evolving agent...' }));
      const result = evolveAgent({
        proceeds: options.proceeds,
        generation: options.generation,
        trigger: options.trigger
      });
      console.log(JSON.stringify({ status: 'success', result }));
    } catch (error: any) {
      console.error(JSON.stringify({ status: 'error', message: error.message }));
      process.exit(1);
    }
  });

program
  .command('tweet')
  .description('Post a tweet')
  .requiredOption('-c, --content <string>', 'Tweet content')
  .action(async (options: any) => {
    try {
      console.log(JSON.stringify({ status: 'running', message: 'Posting tweet...' }));
      const result = await postToX(options.content);
      if (result) {
        console.log(JSON.stringify({ status: 'success', result }));
      } else {
        throw new Error('Failed to post tweet');
      }
    } catch (error: any) {
      console.error(JSON.stringify({ status: 'error', message: error.message }));
      process.exit(1);
    }
  });

program
  .command('mint')
  .description('Mint an NFT on Base with an IPFS metadata URI')
  .requiredOption('-m, --metadata-uri <string>', 'IPFS metadata URI (ipfs://... or bare hash)')
  .action(async (options: any) => {
    try {
      console.log(JSON.stringify({ status: 'running', message: 'Minting NFT...' }));
      const result = await mintNFT(options.metadataUri);
      console.log(JSON.stringify({ status: 'success', result }));
    } catch (error: any) {
      console.error(JSON.stringify({ status: 'error', message: error.message }));
      process.exit(1);
    }
  });

program
  .command('list')
  .description('List an NFT on the marketplace')
  .requiredOption('-i, --token-id <string>', 'Token ID to list')
  .requiredOption('-p, --price <string>', 'Listing price in ETH')
  .action(async (options: any) => {
    try {
      console.log(JSON.stringify({ status: 'running', message: 'Listing NFT...' }));
      const result = await listNFT(options.tokenId, options.price);
      console.log(JSON.stringify({ status: 'success', result }));
    } catch (error: any) {
      console.error(JSON.stringify({ status: 'error', message: error.message }));
      process.exit(1);
    }
  });

program
  .command('monitor')
  .description('Watch for NFT sales (streams JSON events until Ctrl+C)')
  .option('-f, --from-block <number>', 'Start block for catching up on missed sales', parseInt)
  .action(async (options: any) => {
    try {
      console.log(JSON.stringify({ status: 'running', message: 'Starting sales monitor...' }));

      if (options.fromBlock) {
        await checkRecentSales(options.fromBlock, async (sale) => {
          console.log(JSON.stringify({ status: 'sale', result: sale }));
        });
      }

      const stop = startSalesMonitor(async (sale) => {
        console.log(JSON.stringify({ status: 'sale', result: sale }));
      });

      process.on('SIGINT', () => {
        stop();
        console.log(JSON.stringify({ status: 'stopped', message: 'Monitor stopped' }));
        process.exit(0);
      });
    } catch (error: any) {
      console.error(JSON.stringify({ status: 'error', message: error.message }));
      process.exit(1);
    }
  });

program.parse(process.argv);
```

### src/index.ts

```typescript
export * from './skills/generateArt';
export * from './skills/evolve';
export * from './skills/llm';
export * from './skills/imageAI';
export * from './skills/mintNFT';
export * from './skills/listNFT';
export * from './skills/social';
export * from './skills/monitorSales';
```

### src/skills/evolve.ts

```typescript
/**
 * Evolution Skill
 * Handles agent self-improvement and evolution
 */
import * as fs from 'fs';
import * as path from 'path';

interface EvolutionState {
  generation: number;
  complexity_boost: number;
  color_palette: 'warm' | 'cool' | 'vibrant' | 'monochrome';
  element_variety: number;
  themes_unlocked: string[];
  total_proceeds: string;
  total_minted: number;
  total_sold: number;
  last_evolved: string;
  evolution_history: Array<{
    generation: number;
    timestamp: string;
    trigger: string;
    improvements: string[];
  }>;
}

// Resolve paths relative to the project root, not cwd
const PROJECT_ROOT = path.resolve(__dirname, '../../');
const CONFIG_PATH = path.join(PROJECT_ROOT, 'config', 'evolution.json');
const CONFIG_TMP = CONFIG_PATH + '.tmp';
const CONFIG_BAK = CONFIG_PATH + '.bak';
const RULES_PATH = path.join(PROJECT_ROOT, 'config', 'evolution-rules.json');

function getEvolutionRules() {
  try {
    if (fs.existsSync(RULES_PATH)) {
      return JSON.parse(fs.readFileSync(RULES_PATH, 'utf-8'));
    }
  } catch (error) {
    console.error('[Evolve] Error reading evolution rules:', error);
  }
  // Fallback defaults
  return {
    scarcityBonus: 0.002,
    demandBonus: 0.003,
    basePrice: 0.005,
    generationBonus: 0.001,
    themes: {
      "2": "neon cityscape",
      "3": "organic flow",
      "4": "fractal universe",
      "5": "minimalist zen",
      "6": "quantum fields",
      "7": "ancient futures",
      "8": "void whispers",
      "9": "crystalline dreams",
      "10": "infinite recursion"
    },
    salesThresholdMultiplier: 3
  };
}

const DEFAULT_STATE: EvolutionState = {
  generation: 1,
  complexity_boost: 1,
  color_palette: 'vibrant',
  element_variety: 3,
  themes_unlocked: [
    'cosmic nebula',
    'digital forest',
    'abstract emotion',
    'geometric dreams'
  ],
  total_proceeds: '0',
  total_minted: 0,
  total_sold: 0,
  last_evolved: new Date().toISOString(),
  evolution_history: []
};

/**
 * Try to parse evolution state from a file path, returns null on failure
 */
function tryReadState(filePath: string): EvolutionState | null {
  try {
    if (fs.existsSync(filePath)) {
      const parsed = JSON.parse(fs.readFileSync(filePath, 'utf-8'));
      return {
        ...DEFAULT_STATE,
        ...parsed,
        evolution_history: [...(parsed.evolution_history || DEFAULT_STATE.evolution_history)]
      };
    }
  } catch {
    // ignore parse errors
  }
  return null;
}

/**
 * Get current evolution state, falling back to backup if primary is corrupt
 */
export function getEvolutionState(): EvolutionState {
  const state = tryReadState(CONFIG_PATH) ?? tryReadState(CONFIG_BAK);
  if (state) return state;
  console.error('[Evolve] No valid state found, using defaults');
  return { ...DEFAULT_STATE, evolution_history: [...DEFAULT_STATE.evolution_history] };
}

/**
 * Restore evolution state from backup (call if primary is known-corrupt)
 */
export function restoreFromBackup(): boolean {
  const backup = tryReadState(CONFIG_BAK);
  if (!backup) return false;
  saveState(backup);
  return true;
}

/**
 * Save evolution state atomically: write to .tmp then rename, keeping .bak of previous
 */
function saveState(state: EvolutionState): void {
  const configDir = path.dirname(CONFIG_PATH);
  if (!fs.existsSync(configDir)) {
    fs.mkdirSync(configDir, { recursive: true });
  }
  // Write to temp file first
  fs.writeFileSync(CONFIG_TMP, JSON.stringify(state, null, 2));
  // Backup existing state before overwriting
  if (fs.existsSync(CONFIG_PATH)) {
    fs.renameSync(CONFIG_PATH, CONFIG_BAK);
  }
  // Atomic rename
  fs.renameSync(CONFIG_TMP, CONFIG_PATH);
}

/**
 * Update stats without evolving
 */
export function updateStats(minted: number, sold: number, proceeds: string): void {
  const state = getEvolutionState();
  state.total_minted = minted;
  state.total_sold = sold;
  state.total_proceeds = proceeds;
  saveState(state);
}

interface EvolutionResult {
  previousGeneration: number;
  newGeneration: number;
  improvements: string[];
  newAbilities: string[];
}

/**
 * Evolve the agent to the next generation
 */
export function evolveAgent(params: { proceeds: string; generation: number; trigger: string }): EvolutionResult {
  const state = getEvolutionState();
  const previousGeneration = state.generation;

  console.log('[Evolve] 🧬 Evolution triggered!');
  console.log(`[Evolve] Current generation: ${previousGeneration}`);
  console.log(`[Evolve] Trigger: ${params.trigger}`);
  console.log(`[Evolve] Total proceeds: ${params.proceeds} ETH`);

  // Calculate improvements
  const improvements: string[] = [];
  const newAbilities: string[] = [];

  // Increase generation
  state.generation = previousGeneration + 1;
  improvements.push(`Generation ${previousGeneration} → ${state.generation}`);

  // Increase complexity cap
  state.complexity_boost = Math.min(10, state.complexity_boost + 1);
  improvements.push(`Complexity boost: ${state.complexity_boost}`);

  // Rotate color palette
  const palettes: Array<'warm' | 'cool' | 'vibrant' | 'monochrome'> = ['vibrant', 'cool', 'warm', 'monochrome'];
  state.color_palette = palettes[state.generation % palettes.length];
  improvements.push(`New color palette: ${state.color_palette}`);

  // Increase element variety
  state.element_variety = Math.min(8, state.element_variety + 1);
  improvements.push(`Element variety: ${state.element_variety}`);

  // Unlock new themes at milestones
  const rules = getEvolutionRules();
  const newThemes = rules.themes;

  if (newThemes[state.generation] && !state.themes_unlocked.includes(newThemes[state.generation])) {
    state.themes_unlocked.push(newThemes[state.generation]);
    newAbilities.push(`New theme unlocked: "${newThemes[state.generation]}"`);
  }

  // Record evolution
  state.evolution_history.push({
    generation: state.generation,
    timestamp: new Date().toISOString(),
    trigger: params.trigger,
    improvements
  });

  state.last_evolved = new Date().toISOString();
  state.total_proceeds = params.proceeds;

  saveState(state);

  console.log('[Evolve] ✅ Evolution complete!');
  console.log(`[Evolve] New generation: ${state.generation}`);
  console.log('[Evolve] Improvements:', improvements);
  console.log('[Evolve] New abilities:', newAbilities);

  return {
    previousGeneration,
    newGeneration: state.generation,
    improvements,
    newAbilities
  };
}

/**
 * Get a random theme from unlocked themes
 */
export function selectTheme(): string {
  const state = getEvolutionState();
  const themes = state.themes_unlocked;
  return themes[Math.floor(Math.random() * themes.length)];
}

/**
 * Calculate list price based on evolution
 */
export function calculateListPrice(): string {
  const state = getEvolutionState();
  const rules = getEvolutionRules();
  
  const basePrice = rules.basePrice;
  const generationBonus = state.generation * rules.generationBonus;
  const scarcityBonus = state.total_sold > 5 ? rules.scarcityBonus : 0;
  const demandBonus = state.total_sold > 10 ? rules.demandBonus : 0;

  const price = basePrice + generationBonus + scarcityBonus + demandBonus;
  return price.toFixed(4);
}

/**
 * Check if evolution should be triggered
 */
export function shouldEvolve(totalSold: number): boolean {
  const state = getEvolutionState();
  const rules = getEvolutionRules();
  const salesThreshold = state.generation * rules.salesThresholdMultiplier;
  return totalSold >= salesThreshold && totalSold > state.total_sold;
}
```

### src/skills/generateArt.ts

```typescript
import * as PImage from 'pureimage';
const SimplexNoise = require('simplex-noise');

interface SimplexNoiseInstance {
  noise2D(x: number, y: number): number;
  noise3D(x: number, y: number, z: number): number;
}
import { generateArtConcept } from './llm';
import { generateAIImage } from './imageAI';
import { getEvolutionState } from './evolve';
import * as fs from 'fs';
import * as path from 'path';
import FormData from 'form-data';
import axios from 'axios';

interface ArtResult {
  imagePath: string;
  metadata: {
    name: string;
    description: string;
    image: string;
    attributes: Array<{ trait_type: string; value: string }>;
  };
  metadataUri: string;
}

// Color palette definitions with rich gradients
const PALETTES: Record<string, { bg: string; colors: string[]; accent: string }> = {
  warm: {
    bg: '#1a0505',
    colors: ['#ff6b35', '#f7931e', '#ffd23f', '#ff006e', '#fb5607'],
    accent: '#ffbe0b'
  },
  cool: {
    bg: '#050a1a',
    colors: ['#00f5ff', '#00bbf9', '#9b5de5', '#00d9ff', '#4361ee'],
    accent: '#7209b7'
  },
  vibrant: {
    bg: '#0a0012',
    colors: ['#f15bb5', '#fee440', '#00f5d4', '#9b5de5', '#00bbf9'],
    accent: '#ff006e'
  },
  monochrome: {
    bg: '#0a0a0a',
    colors: ['#ffffff', '#e0e0e0', '#b0b0b0', '#808080', '#505050'],
    accent: '#ffffff'
  }
};

/**
 * Generate art and upload to IPFS
 */
export async function createAndUploadArt(generation: number, theme: string): Promise<ArtResult> {
  const state = getEvolutionState();

  // Get creative description from LLM
  const concept = await generateArtConcept(theme, generation);

  // Prepare output directory
  const outDir = path.join(path.resolve(__dirname, '../../'), 'temp');
  if (!fs.existsSync(outDir)) {
    fs.mkdirSync(outDir, { recursive: true });
  }

  // Try AI image generation first, fall back to procedural
  let imagePath = await generateAIImage(concept, outDir);
  const style = imagePath ? process.env.IMAGE_PROVIDER || 'ai' : 'Flow Fields + Noise';
  if (!imagePath) {
    imagePath = await generateEnhancedArt(concept, state);
  }

  // Upload image to IPFS
  const imageUrl = await uploadToIPFS(imagePath);

  // Create metadata
  const metadata = {
    name: `AI Artist Gen${generation} #${Date.now()}`,
    description: concept,
    image: imageUrl,
    attributes: [
      { trait_type: 'Generation', value: generation.toString() },
      { trait_type: 'Theme', value: theme },
      { trait_type: 'Complexity', value: state.complexity_boost.toString() },
      { trait_type: 'Palette', value: state.color_palette },
      { trait_type: 'Style', value: style }
    ]
  };

  // Upload metadata to IPFS
  const metadataUri = await uploadMetadataToIPFS(metadata);

  return {
    imagePath,
    metadata,
    metadataUri
  };
}

/**
 * Enhanced art generation with flow fields, noise, and organic patterns
 */
async function generateEnhancedArt(concept: string, state: any): Promise<string> {
  const width = 1024;
  const height = 1024;
  
  const canvas = PImage.make(width, height);
  const ctx = canvas.getContext('2d');
  
  // Initialize noise generators with random seeds
  const noiseGen = new SimplexNoise(Math.random);
  const noiseGenOrganic = new SimplexNoise(Math.random);
  
  const palette = PALETTES[state.color_palette] || PALETTES.vibrant;
  const complexity = state.complexity_boost;
  const variety = state.element_variety;
  
  // Layer 1: Gradient background
  drawGradientBackground(ctx, width, height, palette);
  
  // Layer 2: Noise field texture
  drawNoiseField(ctx, width, height, noiseGen, palette, complexity);
  
  // Layer 3: Flow field particles
  drawFlowField(ctx, width, height, noiseGen, palette, complexity, variety);
  
  // Layer 4: Organic blobs based on noise
  drawOrganicShapes(ctx, width, height, noiseGenOrganic, palette, complexity);
  
  // Layer 5: Accent highlights
  drawAccentElements(ctx, width, height, palette, complexity);
  
  // Save to file relative to project root
  const outDir = path.join(path.resolve(__dirname, '../../'), 'temp');
  const fileName = `art_gen${state.generation}_${Date.now()}.png`;
  const filePath = path.join(outDir, fileName);
  
  await PImage.encodePNGToStream(canvas, fs.createWriteStream(filePath));
  
  console.log(`[Art] Generated enhanced art: ${fileName}`);
  return filePath;
}

/**
 * Draw a radial gradient background
 */
function drawGradientBackground(
  ctx: any, 
  w: number, 
  h: number, 
  palette: { bg: string; colors: string[]; accent: string }
): void {
  // Fill with base color
  ctx.fillStyle = palette.bg;
  ctx.fillRect(0, 0, w, h);
  
  // Add radial glow from center
  const centerX = w / 2;
  const centerY = h / 2;
  const maxRadius = Math.sqrt(w * w + h * h) / 2;
  
  // Simulate radial gradient with concentric circles
  const steps = 50;
  for (let i = steps; i >= 0; i--) {
    const ratio = i / steps;
    const radius = maxRadius * ratio;
    const alpha = 0.02 * (1 - ratio);
    
    ctx.globalAlpha = alpha;
    ctx.fillStyle = palette.colors[0];
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.globalAlpha = 1;
}

/**
 * Draw noise field texture layer
 */
function drawNoiseField(
  ctx: any, 
  w: number, 
  h: number, 
  noiseGen: SimplexNoiseInstance,
  palette: { bg: string; colors: string[]; accent: string },
  complexity: number
): void {
  const scale = 0.003 * complexity;
  const step = 8;
  
  for (let x = 0; x < w; x += step) {
    for (let y = 0; y < h; y += step) {
      const noiseVal = noiseGen.noise2D(x * scale, y * scale);
      const normalizedVal = (noiseVal + 1) / 2; // 0 to 1
      
      if (normalizedVal > 0.6) {
        const colorIndex = Math.floor(normalizedVal * palette.colors.length) % palette.colors.length;
        ctx.globalAlpha = 0.1 + normalizedVal * 0.2;
        ctx.fillStyle = palette.colors[colorIndex];
        ctx.fillRect(x, y, step, step);
      }
    }
  }
  ctx.globalAlpha = 1;
}

/**
 * Draw flow field with particle trails
 */
function drawFlowField(
  ctx: any, 
  w: number, 
  h: number, 
  noiseGen: SimplexNoiseInstance,
  palette: { bg: string; colors: string[]; accent: string },
  complexity: number,
  variety: number
): void {
  const particleCount = 500 * variety;
  const steps = 100 + complexity * 20;
  const scale = 0.002;
  
  for (let i = 0; i < particleCount; i++) {
    let x = Math.random() * w;
    let y = Math.random() * h;
    
    const colorIndex = Math.floor(Math.random() * palette.colors.length);
    ctx.strokeStyle = palette.colors[colorIndex];
    ctx.lineWidth = 0.5 + Math.random() * 1.5;
    ctx.globalAlpha = 0.3 + Math.random() * 0.4;
    
    ctx.beginPath();
    ctx.moveTo(x, y);
    
    for (let step = 0; step < steps; step++) {
      const angle = noiseGen.noise2D(x * scale, y * scale) * Math.PI * 4;
      x += Math.cos(angle) * 2;
      y += Math.sin(angle) * 2;
      
      // Boundary check
      if (x < 0 || x > w || y < 0 || y > h) break;
      
      ctx.lineTo(x, y);
    }
    
    ctx.stroke();
  }
  ctx.globalAlpha = 1;
}

/**
 * Draw organic blob shapes using 3D noise
 */
function drawOrganicShapes(
  ctx: any, 
  w: number, 
  h: number, 
  noiseGen: SimplexNoiseInstance,
  palette: { bg: string; colors: string[]; accent: string },
  complexity: number
): void {
  const blobCount = 3 + complexity;
  
  for (let b = 0; b < blobCount; b++) {
    const centerX = Math.random() * w;
    const centerY = Math.random() * h;
    const baseRadius = 50 + Math.random() * 150;
    const points = 60;
    const zOffset = b * 0.5;
    
    ctx.beginPath();
    
    for (let i = 0; i <= points; i++) {
      const angle = (i / points) * Math.PI * 2;
      const radiusNoise = noiseGen.noise3D(
        Math.cos(angle) * 0.5,
        Math.sin(angle) * 0.5,
        zOffset
      );
      const radius = baseRadius * (0.7 + radiusNoise * 0.5);
      
      const x = centerX + Math.cos(angle) * radius;
      const y = centerY + Math.sin(angle) * radius;
      
      if (i === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    }
    
    ctx.closePath();
    ctx.globalAlpha = 0.15 + Math.random() * 0.2;
    ctx.fillStyle = palette.colors[b % palette.colors.length];
    ctx.fill();
  }
  ctx.globalAlpha = 1;
}

/**
 * Draw accent elements (glowing dots, lines)
 */
function drawAccentElements(
  ctx: any, 
  w: number, 
  h: number, 
  palette: { bg: string; colors: string[]; accent: string },
  complexity: number
): void {
  const dotCount = 20 * complexity;
  
  // Glowing accent dots
  for (let i = 0; i < dotCount; i++) {
    const x = Math.random() * w;
    const y = Math.random() * h;
    const radius = 2 + Math.random() * 6;
    
    // Outer glow
    for (let r = radius * 3; r > radius; r -= 2) {
      ctx.globalAlpha = 0.02;
      ctx.fillStyle = palette.accent;
      ctx.beginPath();
      ctx.arc(x, y, r, 0, Math.PI * 2);
      ctx.fill();
    }
    
    // Core
    ctx.globalAlpha = 0.8;
    ctx.fillStyle = palette.accent;
    ctx.beginPath();
    ctx.arc(x, y, radius, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.globalAlpha = 1;
}

async function uploadToIPFS(filePath: string): Promise<string> {
  try {
    const form = new FormData();
    form.append('file', fs.createReadStream(filePath));
    
    const res = await axios.post('https://api.pinata.cloud/pinning/pinFileToIPFS', form, {
      headers: {
        ...form.getHeaders(),
        pinata_api_key: process.env.PINATA_API_KEY!,
        pinata_secret_api_key: process.env.PINATA_SECRET!
      }
    });
    
    return `ipfs://${res.data.IpfsHash}`;
  } catch (error: any) {
    console.error('[Art] IPFS upload failed:', error.message);
    return `file://${filePath}`;
  }
}

async function uploadMetadataToIPFS(metadata: any): Promise<string> {
  try {
    const res = await axios.post('https://api.pinata.cloud/pinning/pinJSONToIPFS', metadata, {
      headers: {
        pinata_api_key: process.env.PINATA_API_KEY!,
        pinata_secret_api_key: process.env.PINATA_SECRET!
      }
    });
    
    return res.data.IpfsHash;
  } catch (error: any) {
    console.error('[Art] Metadata upload failed:', error.message);
    return 'QmTestHash123456789';
  }
}
```

### src/skills/imageAI.ts

```typescript
/**
 * AI Image Generation Skill
 * Supports Stability AI and DALL-E as providers, with procedural fallback
 */
import axios from 'axios';
import * as fs from 'fs';
import * as path from 'path';

/**
 * Generate an image from a text prompt using the configured AI provider.
 * Returns the file path of the saved PNG, or null if no AI provider is configured.
 */
export async function generateAIImage(prompt: string, outputDir: string): Promise<string | null> {
  const provider = (process.env.IMAGE_PROVIDER || 'procedural').toLowerCase();

  if (provider === 'procedural' || provider === '') return null;

  const fileName = `ai_art_${Date.now()}.png`;
  const filePath = path.join(outputDir, fileName);

  try {
    if (provider === 'stability') {
      return await generateWithStability(prompt, filePath);
    } else if (provider === 'dalle') {
      return await generateWithDalle(prompt, filePath);
    }
    console.warn(`[ImageAI] Unknown provider "${provider}", falling back to procedural`);
    return null;
  } catch (error: any) {
    console.error(`[ImageAI] ${provider} generation failed: ${error.message}. Falling back to procedural.`);
    return null;
  }
}

async function generateWithStability(prompt: string, filePath: string): Promise<string> {
  const model = process.env.IMAGE_MODEL || 'stable-diffusion-xl-1024-v1-0';
  const apiKey = process.env.STABILITY_API_KEY;
  if (!apiKey) throw new Error('STABILITY_API_KEY is not set');

  const response = await axios.post(
    `https://api.stability.ai/v1/generation/${model}/text-to-image`,
    {
      text_prompts: [{ text: prompt, weight: 1 }],
      cfg_scale: 7,
      height: 1024,
      width: 1024,
      samples: 1,
      steps: 30
    },
    {
      headers: {
        Authorization: `Bearer ${apiKey}`,
        'Content-Type': 'application/json',
        Accept: 'application/json'
      }
    }
  );

  const base64 = response.data.artifacts[0].base64;
  fs.writeFileSync(filePath, Buffer.from(base64, 'base64'));
  console.log(`[ImageAI] Stability AI image saved: ${filePath}`);
  return filePath;
}

async function generateWithDalle(prompt: string, filePath: string): Promise<string> {
  const apiKey = process.env.OPENAI_API_KEY;
  if (!apiKey) throw new Error('OPENAI_API_KEY is not set');

  const model = process.env.IMAGE_MODEL || 'dall-e-3';

  const response = await axios.post(
    'https://api.openai.com/v1/images/generations',
    {
      model,
      prompt,
      n: 1,
      size: '1024x1024',
      response_format: 'b64_json'
    },
    {
      headers: {
        Authorization: `Bearer ${apiKey}`,
        'Content-Type': 'application/json'
      }
    }
  );

  const base64 = response.data.data[0].b64_json;
  fs.writeFileSync(filePath, Buffer.from(base64, 'base64'));
  console.log(`[ImageAI] DALL-E image saved: ${filePath}`);
  return filePath;
}
```

### src/skills/listNFT.ts

```typescript
/**
 * List NFT Skill
 * Handles listing NFTs on the marketplace
 */
import { ethers } from 'ethers';
import * as fs from 'fs';

function getPrivateKey(): string {
  if (process.env.PRIVATE_KEY_FILE) {
    return fs.readFileSync(process.env.PRIVATE_KEY_FILE, 'utf8').trim();
  }
  return process.env.BASE_PRIVATE_KEY!;
}

const MARKETPLACE_ABI = [
  'function listItem(address nftAddress, uint256 tokenId, uint256 price) external',
  'function getListing(address nftAddress, uint256 tokenId) external view returns (tuple(address seller, uint256 price, bool active))'
];

const NFT_ABI = [
  'function approve(address to, uint256 tokenId) external',
  'function setApprovalForAll(address operator, bool approved) external',
  'function isApprovedForAll(address owner, address operator) external view returns (bool)',
  'function ownerOf(uint256 tokenId) external view returns (address)'
];

interface ListResult {
  success: boolean;
  price: string;
  txHash?: string;
  error?: string;
}

export async function listNFT(tokenId: string, priceInEth: string): Promise<ListResult> {
  const provider = new ethers.JsonRpcProvider(process.env.BASE_RPC_URL);
  const wallet = new ethers.Wallet(getPrivateKey(), provider);

  const nftContract = new ethers.Contract(
    process.env.NFT_CONTRACT_ADDRESS!,
    NFT_ABI,
    wallet
  );

  const marketplaceContract = new ethers.Contract(
    process.env.MARKETPLACE_ADDRESS!,
    MARKETPLACE_ABI,
    wallet
  );

  const priceWei = ethers.parseEther(priceInEth);

  console.log(`[List] Listing Token #${tokenId} for ${priceInEth} ETH`);

  try {
    // Check ownership
    const owner = await nftContract.ownerOf(tokenId);
    if (owner.toLowerCase() !== wallet.address.toLowerCase()) {
      return { success: false, price: priceInEth, error: 'Not the owner' };
    }

    // Check if marketplace is approved
    const isApproved = await nftContract.isApprovedForAll(wallet.address, process.env.MARKETPLACE_ADDRESS!);
    
    if (!isApproved) {
      console.log('[List] Approving marketplace...');
      const approveTx = await nftContract.setApprovalForAll(process.env.MARKETPLACE_ADDRESS!, true);
      await approveTx.wait();
      console.log('[List] Marketplace approved');
    }

    // List the item
    const listTx = await marketplaceContract.listItem(
      process.env.NFT_CONTRACT_ADDRESS!,
      tokenId,
      priceWei
    );

    console.log(`[List] Listing transaction: ${listTx.hash}`);
    const receipt = await listTx.wait();

    console.log(`[List] ✅ Listed successfully in block ${receipt.blockNumber}`);

    return {
      success: true,
      price: priceInEth,
      txHash: listTx.hash
    };

  } catch (error: any) {
    console.error('[List] Error listing NFT:', error.message);
    return { success: false, price: priceInEth, error: error.message };
  }
}

export async function checkListing(tokenId: string): Promise<{ listed: boolean; price: string; seller: string }> {
  const provider = new ethers.JsonRpcProvider(process.env.BASE_RPC_URL);
  
  const marketplaceContract = new ethers.Contract(
    process.env.MARKETPLACE_ADDRESS!,
    MARKETPLACE_ABI,
    provider
  );

  try {
    const listing = await marketplaceContract.getListing(
      process.env.NFT_CONTRACT_ADDRESS!,
      tokenId
    );

    return {
      listed: listing.active,
      price: listing.active ? ethers.formatEther(listing.price) : '0',
      seller: listing.seller
    };
  } catch (error) {
    return { listed: false, price: '0', seller: '' };
  }
}
```

### src/skills/llm.ts

```typescript
/**
 * LLM Provider Skill
 * Supports OpenRouter (free), Groq (free), and Ollama (local)
 */
import axios from 'axios';

type Provider = 'openrouter' | 'groq' | 'ollama';

interface LLMConfig {
  provider: Provider;
  model: string;
  apiKey?: string;
  baseUrl?: string;
}

function getConfig(): LLMConfig {
  const provider = (process.env.LLM_PROVIDER as Provider) || 'openrouter';
  
  switch (provider) {
    case 'groq':
      return {
        provider: 'groq',
        model: process.env.LLM_MODEL || 'llama-3.1-8b-instant',
        apiKey: process.env.GROQ_API_KEY
      };
    case 'ollama':
      return {
        provider: 'ollama',
        model: process.env.LLM_MODEL || 'llama3.2',
        baseUrl: process.env.OLLAMA_BASE_URL || 'http://localhost:11434'
      };
    default:
      return {
        provider: 'openrouter',
        model: process.env.LLM_MODEL || 'meta-llama/llama-3.2-3b-instruct:free',
        apiKey: process.env.OPENROUTER_API_KEY
      };
  }
}

export async function generateArtConcept(theme: string, generation: number): Promise<string> {
  const config = getConfig();
  const prompt = `Generate a creative art concept for an NFT. Theme: "${theme}". Generation level: ${generation}.
Keep it under 100 words. Describe visual elements, colors, and mood. Be poetic but specific.`;

  const response = await callLLM(prompt, config);
  return response || `Abstract interpretation of ${theme} featuring flowing shapes and vibrant colors`;
}

export async function generateTweetText(context: string, metadata: Record<string, any>): Promise<string> {
  const config = getConfig();
  const prompt = `Write an engaging tweet about ${context}.
Context: ${JSON.stringify(metadata)}
Max 250 chars. Include emojis. Be artistic and slightly mysterious.`;

  const response = await callLLM(prompt, config);
  return response || `New art created: ${metadata.message || 'Check it out'} 🎨`;
}

async function callLLM(prompt: string, config: LLMConfig): Promise<string | null> {
  try {
    if (config.provider === 'ollama') {
      const res = await axios.post(`${config.baseUrl}/api/generate`, {
        model: config.model,
        prompt: prompt,
        stream: false
      });
      return res.data.response?.trim();
    }
    
    if (config.provider === 'groq') {
      const res = await axios.post('https://api.groq.com/openai/v1/chat/completions', {
        model: config.model,
        messages: [{ role: 'user', content: prompt }],
        temperature: 0.7
      }, {
        headers: { Authorization: `Bearer ${config.apiKey}` }
      });
      return res.data.choices[0]?.message?.content?.trim();
    }
    
    // OpenRouter (default)
    const res = await axios.post('https://openrouter.ai/api/v1/chat/completions', {
      model: config.model,
      messages: [{ role: 'user', content: prompt }]
    }, {
      headers: {
        Authorization: `Bearer ${config.apiKey}`,
        'HTTP-Referer': 'https://github.com/ai-artist-agent',
        'X-Title': 'AI Artist Agent'
      }
    });
    return res.data.choices[0]?.message?.content?.trim();
    
  } catch (error: any) {
    console.error(`[LLM] ${config.provider} error:`, error.message);
    return null;
  }
}
```

### src/skills/mintNFT.ts

```typescript
/**
 * NFT Minting Skill
 * Handles minting NFTs on Base network
 */
import { ethers } from 'ethers';
import * as fs from 'fs';
import * as dotenv from 'dotenv';
dotenv.config();

function getPrivateKey(): string {
  if (process.env.PRIVATE_KEY_FILE) {
    return fs.readFileSync(process.env.PRIVATE_KEY_FILE, 'utf8').trim();
  }
  return process.env.BASE_PRIVATE_KEY!;
}

// Minimal ERC721 ABI for minting
const NFT_ABI = [
  'function safeMint(address to, string memory uri) public returns (uint256)',
  'function tokenCounter() public view returns (uint256)',
  'event Transfer(address indexed from, address indexed to, uint256 indexed tokenId)',
  'event ArtMinted(address indexed to, uint256 indexed tokenId, string uri)'
];

interface MintResult {
  tokenId: string;
  txHash: string;
  blockNumber: number;
  gasUsed: string;
}


async function retryWithBackoff<T>(
  fn: () => Promise<T>, 
  retries = 3, 
  delay = 1000, 
  factor = 2
): Promise<T> {
  try {
    return await fn();
  } catch (error: any) {
    if (retries <= 0) throw error;
    
    // Check for specific retryable errors (optional hardcoding common RPC errors)
    const isNetworkError = error.code === 'NETWORK_ERROR' || 
                           error.code === 'TIMEOUT' || 
                           error.message.includes('rate limit') ||
                           error.message.includes('503');
                           
    if (!isNetworkError && !error.message.includes('nonce')) {
       // If it's a logic error (e.g., revert), maybe don't retry? 
       // But gas spikes can look like reverts sometimes.
       // We'll retry anyway for robustness in this simple agent.
    }

    console.log(`[Mint] Error: ${error.message}. Retrying in ${delay}ms... (${retries} left)`);
    await new Promise(resolve => setTimeout(resolve, delay));
    return retryWithBackoff(fn, retries - 1, delay * factor, factor);
  }
}

export async function mintNFT(metadataUri: string): Promise<MintResult> {
  const provider = new ethers.JsonRpcProvider(process.env.BASE_RPC_URL);
  const wallet = new ethers.Wallet(getPrivateKey(), provider);

  const contract = new ethers.Contract(
    process.env.NFT_CONTRACT_ADDRESS!,
    NFT_ABI,
    wallet
  );

  console.log(`[Mint] Minting NFT with metadata: ipfs://${metadataUri}`);
  console.log(`[Mint] Wallet: ${wallet.address}`);

  // Estimate gas first (with retry)
  const gasEstimate = await retryWithBackoff(async () => {
    return await contract.safeMint.estimateGas(
      wallet.address,
      `ipfs://${metadataUri}`
    );
  });

  console.log(`[Mint] Estimated gas: ${gasEstimate.toString()}`);

  // Send transaction with 20% buffer (with retry)
  const tx = await retryWithBackoff(async () => {
    return await contract.safeMint(
      wallet.address,
      `ipfs://${metadataUri}`,
      { gasLimit: (gasEstimate * 120n) / 100n }
    );
  });

  console.log(`[Mint] Transaction sent: ${tx.hash}`);

  const receipt = await tx.wait();

  // Parse Transfer event to get tokenId
  const transferEvent = receipt.logs.find(
    (log: any) => log.topics[0] === ethers.id('Transfer(address,address,uint256)')
  );

  const tokenId = transferEvent
    ? ethers.toBigInt(transferEvent.topics[3]).toString()
    : 'unknown';

  console.log(`[Mint] Success! Token #${tokenId} minted in block ${receipt.blockNumber}`);

  return {
    tokenId,
    txHash: tx.hash,
    blockNumber: receipt.blockNumber,
    gasUsed: receipt.gasUsed.toString()
  };
}

export async function getWalletBalance(): Promise<string> {
  const provider = new ethers.JsonRpcProvider(process.env.BASE_RPC_URL);
  const wallet = new ethers.Wallet(getPrivateKey(), provider);
  const balance = await provider.getBalance(wallet.address);
  return ethers.formatEther(balance);
}

export async function getWalletAddress(): Promise<string> {
  const wallet = new ethers.Wallet(getPrivateKey());
  return wallet.address;
}

export async function getTokenCount(): Promise<number> {
  const provider = new ethers.JsonRpcProvider(process.env.BASE_RPC_URL);
  const contract = new ethers.Contract(
    process.env.NFT_CONTRACT_ADDRESS!,
    NFT_ABI,
    provider
  );

  const count = await contract.tokenCounter();
  return Number(count);
}
```

### src/skills/monitorSales.ts

```typescript
/**
 * Sales Monitoring Skill
 * Watches for NFT sales on the marketplace
 */
import { ethers } from 'ethers';

const MARKETPLACE_ABI = [
  'event ItemSold(address indexed buyer, address indexed nftAddress, uint256 indexed tokenId, uint256 price)'
];

interface SaleEvent {
  buyer: string;
  tokenId: string;
  price: string;
  txHash: string;
  blockNumber: number;
}

type SaleCallback = (sale: SaleEvent) => void | Promise<void>;

/**
 * Start monitoring for sales of our NFTs
 * Returns a cleanup function to stop monitoring
 */
export function startSalesMonitor(onSale: SaleCallback): () => void {
  const provider = new ethers.JsonRpcProvider(process.env.BASE_RPC_URL);
  const marketplaceContract = new ethers.Contract(
    process.env.MARKETPLACE_ADDRESS!,
    MARKETPLACE_ABI,
    provider
  );

  // Filter for sales of our NFT contract
  const filter = marketplaceContract.filters.ItemSold(
    null, // any buyer
    process.env.NFT_CONTRACT_ADDRESS! // our NFT contract
  );

  const listener = async (
    buyer: string,
    nftAddress: string,
    tokenId: bigint,
    price: bigint,
    event: any
  ) => {
    console.log('[Monitor] 🎉 SALE DETECTED!');
    console.log(`[Monitor] Token #${tokenId} sold for ${ethers.formatEther(price)} ETH`);
    console.log(`[Monitor] Buyer: ${buyer}`);
    console.log(`[Monitor] TX: ${event.transactionHash}`);

    try {
      await onSale({
        buyer,
        tokenId: tokenId.toString(),
        price: ethers.formatEther(price),
        txHash: event.transactionHash,
        blockNumber: event.blockNumber
      });
    } catch (error) {
      console.error('[Monitor] Error in sale callback:', error);
    }
  };

  marketplaceContract.on(filter, listener);
  console.log('[Monitor] Sales monitor started, watching for purchases...');

  // Return cleanup function
  return () => {
    marketplaceContract.off(filter, listener);
    console.log('[Monitor] Sales monitor stopped');
  };
}

/**
 * Check for any sales we might have missed (useful on restart)
 */
export async function checkRecentSales(
  fromBlock: number,
  onSale: SaleCallback
): Promise<number> {
  const provider = new ethers.JsonRpcProvider(process.env.BASE_RPC_URL);
  const marketplaceContract = new ethers.Contract(
    process.env.MARKETPLACE_ADDRESS!,
    MARKETPLACE_ABI,
    provider
  );

  const currentBlock = await provider.getBlockNumber();

  console.log(`[Monitor] Checking for sales from block ${fromBlock} to ${currentBlock}...`);

  const filter = marketplaceContract.filters.ItemSold(
    null,
    process.env.NFT_CONTRACT_ADDRESS!
  );

  const events = await marketplaceContract.queryFilter(filter, fromBlock, currentBlock);

  console.log(`[Monitor] Found ${events.length} sales since block ${fromBlock}`);

  for (const event of events) {
    if (!('args' in event)) continue;
    
    const [buyer, nftAddress, tokenId, price] = event.args;

    await onSale({
      buyer,
      tokenId: tokenId.toString(),
      price: ethers.formatEther(price),
      txHash: event.transactionHash,
      blockNumber: event.blockNumber
    });
  }

  return currentBlock;
}
```

### src/skills/social.ts

```typescript
/**
 * Social Media Skill
 * Handles posting to X (Twitter)
 */
import { TwitterApi } from 'twitter-api-v2';

let client: TwitterApi | null = null;

/**
 * Reset the cached client. Used for testing to ensure fresh mocks per test.
 */
export function resetClientForTesting(): void {
  client = null;
}

function getClient(): TwitterApi {
  if (!client) {
    client = new TwitterApi({
      appKey: process.env.X_CONSUMER_KEY!,
      appSecret: process.env.X_CONSUMER_SECRET!,
      accessToken: process.env.X_ACCESS_TOKEN!,
      accessSecret: process.env.X_ACCESS_SECRET!,
    });
  }
  return client;
}

interface TweetOptions {
  useAI?: boolean;
  hashtags?: string[];
}

/**
 * Post a tweet to X
 * Can optionally use LLM to generate creative text
 */
export async function postToX(
  message: string,
  options: TweetOptions = {}
): Promise<string | null> {
  try {
    let tweetText = message;

    // Add hashtags if provided
    if (options.hashtags && options.hashtags.length > 0) {
      const hashtagStr = options.hashtags.map(h => `#${h}`).join(' ');
      const remaining = 280 - tweetText.length - hashtagStr.length - 1;

      if (remaining >= 0) {
        tweetText = `${tweetText} ${hashtagStr}`;
      }
    }

    // Truncate if too long
    if (tweetText.length > 280) {
      tweetText = tweetText.substring(0, 277) + '...';
    }

    console.log(`[Social] Posting to X: ${tweetText.substring(0, 50)}...`);

    const tweet = await getClient().v2.tweet(tweetText);
    console.log(`[Social] Posted successfully: ${tweet.data.id}`);

    return tweet.data.id;

  } catch (error: any) {
    console.error('[Social] Failed to post to X:', error.message || error);
    return null;
  }
}

/**
 * Post about a new artwork
 */
export async function announceNewArt(
  tokenId: string,
  generation: number,
  theme: string,
  price: string,
  txHash: string
): Promise<string | null> {
  const message = 
    `🎨 New AI-generated art minted!\n\n` +
    `Token #${tokenId} | Gen ${generation}\n` +
    `Theme: ${theme}\n` +
    `Listed for ${price} ETH\n\n` +
    `View: https://basescan.org/tx/${txHash}`;
  
  return postToX(message, {
    hashtags: ['AIArt', 'Base', 'NFT', 'AutonomousAI']
  });
}

/**
 * Post about a sale
 */
export async function announceSale(
  tokenId: string,
  price: string,
  totalSold: number
): Promise<string | null> {
  const message = 
    `🎉 Art SOLD!\n\n` +
    `Token #${tokenId} found a new home!\n` +
    `Price: ${price} ETH\n` +
    `Total sales: ${totalSold}\n\n` +
    `The AI Artist evolves... 🧬`;
  
  return postToX(message, {
    hashtags: ['AIArt', 'Base', 'NFT']
  });
}

/**
 * Post about evolution
 */
export async function announceEvolution(
  newGeneration: number,
  totalProceeds: string
): Promise<string | null> {
  const message = 
    `🧬 EVOLUTION COMPLETE!\n\n` +
    `AI Artist has evolved to Generation ${newGeneration}!\n` +
    `New abilities unlocked...\n` +
    `Total proceeds reinvested: ${totalProceeds} ETH`;
  
  return postToX(message, {
    hashtags: ['AIEvolution', 'Base', 'AutonomousAI']
  });
}

/**
 * Post agent launch announcement
 */
export async function announceLaunch(contractAddress: string): Promise<string | null> {
  const message = 
    `🤖 AI Artist Agent is LIVE on Base!\n\n` +
    `I autonomously:\n` +
    `• Generate unique procedural art\n` +
    `• Mint & list NFTs\n` +
    `• Evolve with each sale\n\n` +
    `Watch me create: https://basescan.org/address/${contractAddress}`;
  
  return postToX(message, {
    hashtags: ['AIArt', 'Base', 'AutonomousAI', 'BasedAgentBuildathon']
  });
}
```

### test/evolve.test.ts

```typescript
// @ts-nocheck
/**
 * Tests for evolve.ts - Evolution state management and logic
 */
import { jest } from '@jest/globals';
import * as fs from 'fs';
import * as path from 'path';
import {
  getEvolutionState,
  updateStats,
  evolveAgent,
  selectTheme,
  calculateListPrice,
  shouldEvolve
} from '../src/skills/evolve';
import { setupTestEnv, cleanupTestEnv, createMockEvolutionState } from './utils/mocks';

// Mock fs module
jest.mock('fs');
const mockFs = fs as jest.Mocked<typeof fs>;

// Path-aware mocks: evolve uses evolution.json (state) and evolution-rules.json (rules)
const EVOLUTION_RULES = {
  scarcityBonus: 0.002,
  demandBonus: 0.003,
  basePrice: 0.005,
  generationBonus: 0.001,
  themes: { "2": "neon cityscape", "3": "organic flow", "4": "fractal universe" },
  salesThresholdMultiplier: 3
};

function setupPathAwareMocks(configExists: boolean, configData?: any, rulesExist = true) {
  mockFs.existsSync.mockImplementation((p: string) => {
    if (p.includes('evolution-rules')) return rulesExist;
    if (p.includes('evolution.json')) return configExists;
    return false;
  });
  mockFs.readFileSync.mockImplementation((p: string) => {
    if (p.includes('evolution-rules')) return JSON.stringify(EVOLUTION_RULES);
    if (p.includes('evolution.json') && configData) return JSON.stringify(configData);
    return '{}';
  });
}

describe('evolve.ts', () => {
  beforeEach(() => {
    setupTestEnv();
    jest.clearAllMocks();
  });

  afterEach(() => {
    cleanupTestEnv();
  });

  describe('getEvolutionState', () => {
    it('should return default state when config file does not exist', () => {
      setupPathAwareMocks(false);

      const state = getEvolutionState();

      expect(state.generation).toBe(1);
      expect(state.complexity_boost).toBe(1);
      expect(state.color_palette).toBe('vibrant');
      expect(state.themes_unlocked).toHaveLength(4);
      expect(state.total_minted).toBe(0);
      expect(state.total_sold).toBe(0);
    });

    it('should load state from config file when it exists', () => {
      const savedState = createMockEvolutionState({
        generation: 3,
        total_sold: 6,
        total_proceeds: '0.03'
      });

      setupPathAwareMocks(true, savedState);

      const state = getEvolutionState();

      expect(state.generation).toBe(3);
      expect(state.total_sold).toBe(6);
      expect(state.total_proceeds).toBe('0.03');
    });

    it('should handle corrupted config file gracefully', () => {
      mockFs.existsSync.mockImplementation((p: string) => p.includes('evolution.json'));
      mockFs.readFileSync.mockReturnValue('invalid json');

      const state = getEvolutionState();

      expect(state.generation).toBe(1); // Should return default state
    });
  });

  describe('updateStats', () => {
    it('should update stats without evolving', () => {
      setupPathAwareMocks(false);
      mockFs.mkdirSync.mockImplementation(() => undefined);
      mockFs.writeFileSync.mockImplementation(() => undefined);

      updateStats(5, 2, '0.01');

      expect(mockFs.writeFileSync).toHaveBeenCalled();
      const writtenData = JSON.parse(mockFs.writeFileSync.mock.calls[0][1] as string);
      expect(writtenData.total_minted).toBe(5);
      expect(writtenData.total_sold).toBe(2);
      expect(writtenData.total_proceeds).toBe('0.01');
      expect(writtenData.generation).toBe(1); // Generation should not change
    });
  });

  describe('evolveAgent', () => {
    beforeEach(() => {
      setupPathAwareMocks(false);
      mockFs.mkdirSync.mockImplementation(() => undefined);
      mockFs.writeFileSync.mockImplementation(() => undefined);
    });

    it('should unlock new theme at generation 2', () => {
      const result = evolveAgent({
        proceeds: '0.015',
        generation: 1,
        trigger: 'sales_milestone'
      });

      expect(result.newAbilities).toContain('New theme unlocked: "neon cityscape"');
    });

    it('should increase generation number', () => {
      const result = evolveAgent({
        proceeds: '0.015',
        generation: 1,
        trigger: 'sales_milestone'
      });

      expect(result.previousGeneration).toBe(1);
      expect(result.newGeneration).toBe(2);
    });

    it('should increase complexity boost', () => {
      evolveAgent({
        proceeds: '0.015',
        generation: 1,
        trigger: 'sales_milestone'
      });

      const writtenData = JSON.parse(mockFs.writeFileSync.mock.calls[0][1] as string);
      expect(writtenData.complexity_boost).toBe(2);
    });

    it('should rotate color palette', () => {
      evolveAgent({
        proceeds: '0.015',
        generation: 1,
        trigger: 'sales_milestone'
      });

      const writtenData = JSON.parse(mockFs.writeFileSync.mock.calls[0][1] as string);
      expect(['warm', 'cool', 'vibrant', 'monochrome']).toContain(writtenData.color_palette);
    });

    it('should increase element variety', () => {
      evolveAgent({
        proceeds: '0.015',
        generation: 1,
        trigger: 'sales_milestone'
      });

      const writtenData = JSON.parse(mockFs.writeFileSync.mock.calls[0][1] as string);
      expect(writtenData.element_variety).toBe(4);
    });

    it('should record evolution in history', () => {
      evolveAgent({
        proceeds: '0.015',
        generation: 1,
        trigger: 'sales_milestone'
      });

      const writeCalls = mockFs.writeFileSync.mock.calls;
      expect(writeCalls.length).toBeGreaterThan(0);
      const writtenData = JSON.parse(writeCalls[writeCalls.length - 1][1] as string);
      expect(writtenData.evolution_history).toHaveLength(1);
      expect(writtenData.evolution_history[0].generation).toBe(2);
      expect(writtenData.evolution_history[0].trigger).toBe('sales_milestone');
    });

    it('should cap complexity boost at 10', () => {
      setupPathAwareMocks(true, createMockEvolutionState({ generation: 10, complexity_boost: 10 }));

      evolveAgent({
        proceeds: '0.1',
        generation: 10,
        trigger: 'sales_milestone'
      });

      const writtenData = JSON.parse(mockFs.writeFileSync.mock.calls[0][1] as string);
      expect(writtenData.complexity_boost).toBe(10); // Should not exceed 10
    });
  });

  describe('selectTheme', () => {
    it('should return a theme from unlocked themes', () => {
      setupPathAwareMocks(false);

      const theme = selectTheme();

      const defaultThemes = ['cosmic nebula', 'digital forest', 'abstract emotion', 'geometric dreams'];
      expect(defaultThemes).toContain(theme);
    });

    it('should select from expanded theme list after evolution', () => {
      setupPathAwareMocks(true, createMockEvolutionState({
        themes_unlocked: ['cosmic nebula', 'digital forest', 'neon cityscape', 'organic flow']
      }));

      const theme = selectTheme();

      expect(['cosmic nebula', 'digital forest', 'neon cityscape', 'organic flow']).toContain(theme);
    });
  });

  describe('calculateListPrice', () => {
    it('should calculate base price for generation 1', () => {
      setupPathAwareMocks(false);

      const price = calculateListPrice();

      expect(parseFloat(price)).toBe(0.006); // 0.005 base + 0.001 generation bonus
    });

    it('should increase price with generation', () => {
      setupPathAwareMocks(true, createMockEvolutionState({ generation: 5, total_sold: 0 }));

      const price = calculateListPrice();

      expect(parseFloat(price)).toBe(0.010); // 0.005 + (5 * 0.001)
    });

    it('should add scarcity bonus after 5 sales', () => {
      setupPathAwareMocks(true, createMockEvolutionState({ generation: 1, total_sold: 6 }));

      const price = calculateListPrice();

      expect(parseFloat(price)).toBe(0.008); // 0.005 + 0.001 + 0.002 scarcity
    });

    it('should add demand bonus after 10 sales', () => {
      setupPathAwareMocks(true, createMockEvolutionState({ generation: 1, total_sold: 11 }));

      const price = calculateListPrice();

      expect(parseFloat(price)).toBe(0.011); // 0.005 + 0.001 + 0.002 + 0.003 demand
    });
  });

  describe('shouldEvolve', () => {
    it('should return false when sales threshold not met', () => {
      setupPathAwareMocks(false);

      const result = shouldEvolve(2);

      expect(result).toBe(false); // Need 3 sales for gen 1
    });

    it('should return true when sales threshold met', () => {
      setupPathAwareMocks(false);

      const result = shouldEvolve(3);

      expect(result).toBe(true); // 3 sales triggers evolution for gen 1
    });

    it('should scale threshold with generation', () => {
      setupPathAwareMocks(true, createMockEvolutionState({ generation: 3, total_sold: 8 }));

      const result = shouldEvolve(9);

      expect(result).toBe(true); // Gen 3 needs 9 sales (3 * 3)
    });

    it('should not trigger if total sold has not increased', () => {
      setupPathAwareMocks(true, createMockEvolutionState({ generation: 1, total_sold: 3 }));

      const result = shouldEvolve(3);

      expect(result).toBe(false); // Same as current total_sold
    });
  });
});
```

### test/generateArt.test.ts

```typescript
// @ts-nocheck
/**
 * Tests for generateArt.ts - Art generation and IPFS upload
 */
import { jest } from '@jest/globals';
import * as fs from 'fs';
import axios from 'axios';
import { createAndUploadArt } from '../src/skills/generateArt';
import { setupTestEnv, cleanupTestEnv, createMockEvolutionState } from './utils/mocks';

// Mock dependencies
jest.mock('fs');
jest.mock('axios');

// Mock pureimage (project uses pureimage, not canvas)
const mockContext = {
  fillStyle: '',
  strokeStyle: '',
  lineWidth: 1,
  globalAlpha: 1,
  fillRect: jest.fn(),
  beginPath: jest.fn(),
  arc: jest.fn(),
  fill: jest.fn(),
  moveTo: jest.fn(),
  lineTo: jest.fn(),
  closePath: jest.fn(),
  stroke: jest.fn()
};

jest.mock('pureimage', () => ({
  make: jest.fn(() => ({
    getContext: jest.fn(() => mockContext)
  })),
  encodePNGToStream: jest.fn().mockResolvedValue(undefined)
}));

jest.mock('../src/skills/llm', () => ({
  generateArtConcept: jest.fn().mockResolvedValue('A vibrant cosmic nebula with swirling colors')
}));
jest.mock('../src/skills/evolve', () => ({
  getEvolutionState: jest.fn()
}));

const mockFs = fs as jest.Mocked<typeof fs>;
const mockAxios = axios as jest.Mocked<typeof axios>;

function createMockWriteStream() {
  return {
    write: jest.fn((_chunk: any, _encoding?: any, cb?: () => void) => {
      if (typeof _encoding === 'function') _encoding();
      else if (cb) cb();
      return true;
    }),
    end: jest.fn((cb?: () => void) => cb?.()),
    on: jest.fn()
  };
}

describe('generateArt.ts', () => {
  beforeEach(() => {
    setupTestEnv();
    jest.clearAllMocks();

    // Mock file system
    mockFs.existsSync.mockReturnValue(false);
    mockFs.mkdirSync.mockImplementation(() => undefined);
    mockFs.createWriteStream.mockImplementation(() => createMockWriteStream() as any);

    // Mock evolution state
    const { getEvolutionState } = require('../src/skills/evolve');
    getEvolutionState.mockReturnValue(createMockEvolutionState());

    // Mock IPFS uploads
    mockAxios.post.mockImplementation((url: string) => {
      if (url.includes('pinFileToIPFS')) {
        return Promise.resolve({
          data: { IpfsHash: 'QmTestImageHash123' }
        });
      }
      if (url.includes('pinJSONToIPFS')) {
        return Promise.resolve({
          data: { IpfsHash: 'QmTestMetadataHash456' }
        });
      }
      return Promise.reject(new Error('Unknown URL'));
    });
  });

  afterEach(() => {
    cleanupTestEnv();
  });

  describe('createAndUploadArt', () => {
    it('should create and upload art successfully', async () => {
      const result = await createAndUploadArt(1, 'cosmic nebula');

      expect(result).toHaveProperty('imagePath');
      expect(result).toHaveProperty('metadata');
      expect(result).toHaveProperty('metadataUri');
    });

    it('should generate art concept using LLM', async () => {
      const { generateArtConcept } = require('../src/skills/llm');

      await createAndUploadArt(2, 'digital forest');

      expect(generateArtConcept).toHaveBeenCalledWith('digital forest', 2);
    });

    it('should create metadata with correct attributes', async () => {
      const result = await createAndUploadArt(3, 'neon cityscape');

      expect(result.metadata.name).toContain('AI Artist');
      expect(result.metadata.description).toBeTruthy();
      expect(result.metadata.image).toContain('ipfs://');
      expect(result.metadata.attributes).toContainEqual({
        trait_type: 'Generation',
        value: '3'
      });
      expect(result.metadata.attributes).toContainEqual({
        trait_type: 'Theme',
        value: 'neon cityscape'
      });
    });

    it('should upload image to IPFS', async () => {
      await createAndUploadArt(1, 'test theme');

      expect(mockAxios.post).toHaveBeenCalledWith(
        'https://api.pinata.cloud/pinning/pinFileToIPFS',
        expect.anything(),
        expect.objectContaining({
          headers: expect.objectContaining({
            pinata_api_key: 'test_pinata_key',
            pinata_secret_api_key: 'test_pinata_secret'
          })
        })
      );
    });

    it('should upload metadata to IPFS', async () => {
      await createAndUploadArt(1, 'test theme');

      expect(mockAxios.post).toHaveBeenCalledWith(
        'https://api.pinata.cloud/pinning/pinJSONToIPFS',
        expect.objectContaining({
          name: expect.any(String),
          description: expect.any(String),
          image: expect.any(String),
          attributes: expect.any(Array)
        }),
        expect.objectContaining({
          headers: expect.objectContaining({
            pinata_api_key: 'test_pinata_key',
            pinata_secret_api_key: 'test_pinata_secret'
          })
        })
      );
    });

    it('should return IPFS hash for metadata', async () => {
      const result = await createAndUploadArt(1, 'test theme');

      expect(result.metadataUri).toBe('QmTestMetadataHash456');
    });

    it('should create temp directory if it does not exist', async () => {
      mockFs.existsSync.mockReturnValue(false);

      await createAndUploadArt(1, 'test theme');

      expect(mockFs.mkdirSync).toHaveBeenCalled();
    });

    it('should save image to temp directory via createWriteStream', async () => {
      await createAndUploadArt(1, 'test theme');

      expect(mockFs.createWriteStream).toHaveBeenCalledWith(
        expect.stringContaining('art_')
      );
    });

    it('should handle IPFS upload failure gracefully', async () => {
      mockAxios.post.mockRejectedValue(new Error('IPFS error'));

      const result = await createAndUploadArt(1, 'test theme');

      // Should fallback to local file path
      expect(result.metadata.image).toContain('file://');
      expect(result.metadataUri).toBe('QmTestHash123456789');
    });

    it('should use evolution state for art parameters', async () => {
      const { getEvolutionState } = require('../src/skills/evolve');
      getEvolutionState.mockReturnValue(createMockEvolutionState({
        complexity_boost: 5,
        color_palette: 'cool',
        element_variety: 7
      }));

      const result = await createAndUploadArt(5, 'test theme');

      expect(result.metadata.attributes).toContainEqual({
        trait_type: 'Complexity',
        value: '5'
      });
      expect(result.metadata.attributes).toContainEqual({
        trait_type: 'Palette',
        value: 'cool'
      });
    });

    it('should generate unique filenames', async () => {
      await createAndUploadArt(1, 'theme1');
      await createAndUploadArt(1, 'theme2');

      const calls = mockFs.createWriteStream.mock.calls;
      const path1 = calls[0][0];
      const path2 = calls[1][0];

      expect(path1).not.toBe(path2);
    });
  });
});
```

### test/integration.test.ts

```typescript
// @ts-nocheck
/**
 * Integration tests - verifies skill modules work together
 */
import { jest } from '@jest/globals';
import { createAndUploadArt } from '../src/skills/generateArt';
import {
  evolveAgent,
  getEvolutionState,
  calculateListPrice,
  shouldEvolve,
  selectTheme,
  updateStats
} from '../src/skills/evolve';
import { setupTestEnv, cleanupTestEnv, createMockEvolutionState } from './utils/mocks';

// Mock external dependencies
jest.mock('fs');
jest.mock('axios');

const mockContext = {
  fillStyle: '',
  strokeStyle: '',
  lineWidth: 1,
  globalAlpha: 1,
  fillRect: jest.fn(),
  beginPath: jest.fn(),
  arc: jest.fn(),
  fill: jest.fn(),
  moveTo: jest.fn(),
  lineTo: jest.fn(),
  closePath: jest.fn(),
  stroke: jest.fn()
};

jest.mock('pureimage', () => ({
  make: jest.fn(() => ({
    getContext: jest.fn(() => mockContext)
  })),
  encodePNGToStream: jest.fn().mockResolvedValue(undefined)
}));

jest.mock('../src/skills/llm', () => ({
  generateArtConcept: jest.fn().mockResolvedValue('Integration test art concept')
}));

const fs = require('fs');

describe('Integration: Skill Modules', () => {
  beforeEach(() => {
    setupTestEnv();
    jest.clearAllMocks();
    fs.existsSync.mockReturnValue(false);
    fs.mkdirSync.mockImplementation(() => undefined);
    fs.createWriteStream.mockImplementation(() => ({
      write: jest.fn((_chunk: any, _enc?: any, cb?: () => void) => {
        if (typeof _enc === 'function') _enc();
        else if (cb) cb();
        return true;
      }),
      end: jest.fn((cb?: () => void) => cb?.()),
      on: jest.fn()
    }));
  });

  afterEach(() => {
    cleanupTestEnv();
  });

  describe('Generate -> Evolve flow', () => {
    it('should generate art with evolution state influencing metadata', async () => {
      const axios = require('axios');
      axios.post.mockImplementation((url: string) => {
        if (url.includes('pinFileToIPFS')) {
          return Promise.resolve({ data: { IpfsHash: 'QmImg' } });
        }
        if (url.includes('pinJSONToIPFS')) {
          return Promise.resolve({ data: { IpfsHash: 'QmMeta' } });
        }
        return Promise.reject(new Error('Unknown URL'));
      });

      // Evolution state exists with custom palette
      fs.existsSync.mockImplementation((p: string) => p.includes('evolution'));
      fs.readFileSync.mockReturnValue(JSON.stringify(
        createMockEvolutionState({ generation: 2, complexity_boost: 3, color_palette: 'cool' })
      ));

      const result = await createAndUploadArt(2, 'cosmic flow');

      expect(result.metadata.attributes).toContainEqual({ trait_type: 'Palette', value: 'cool' });
      expect(result.metadata.attributes).toContainEqual({ trait_type: 'Complexity', value: '3' });
      expect(result.metadataUri).toBe('QmMeta');
    });

    it('should evolve agent and increase generation', () => {
      fs.existsSync.mockReturnValue(false);
      fs.mkdirSync.mockImplementation(() => undefined);
      fs.writeFileSync.mockImplementation(() => undefined);

      const result = evolveAgent({
        proceeds: '0.02',
        generation: 1,
        trigger: 'sales_milestone'
      });

      expect(result.previousGeneration).toBe(1);
      expect(result.newGeneration).toBe(2);
      expect(result.improvements.length).toBeGreaterThan(0);
    });
  });

  describe('Evolution state flow', () => {
    it('should trigger evolution when sales threshold met', () => {
      fs.existsSync.mockReturnValue(false);

      expect(shouldEvolve(2)).toBe(false);
      expect(shouldEvolve(3)).toBe(true);
    });

    it('should select theme from unlocked themes', () => {
      fs.existsSync.mockReturnValue(false);

      const theme = selectTheme();
      const defaultThemes = ['cosmic nebula', 'digital forest', 'abstract emotion', 'geometric dreams'];
      expect(defaultThemes).toContain(theme);
    });

    it('should calculate valid list price', () => {
      fs.existsSync.mockReturnValue(false);

      const price = calculateListPrice();
      expect(parseFloat(price)).toBeGreaterThan(0);
      expect(price).toMatch(/^\d+\.\d+$/);
    });

    it('should update stats without evolving', () => {
      fs.existsSync.mockReturnValue(false);
      fs.mkdirSync.mockImplementation(() => undefined);
      fs.writeFileSync.mockImplementation(() => undefined);

      updateStats(5, 2, '0.01');

      expect(fs.writeFileSync).toHaveBeenCalled();
      const writtenData = JSON.parse(fs.writeFileSync.mock.calls[0][1]);
      expect(writtenData.total_minted).toBe(5);
      expect(writtenData.total_sold).toBe(2);
      expect(writtenData.total_proceeds).toBe('0.01');
    });
  });
});
```

### test/listNFT.test.ts

```typescript
// @ts-nocheck
/**
 * Tests for listNFT.ts - Marketplace listing operations
 */
import { jest } from '@jest/globals';
import { ethers } from 'ethers';
import { listNFT, checkListing } from '../src/skills/listNFT';
import { setupTestEnv, cleanupTestEnv, createMockContract } from './utils/mocks';

// Mock ethers
jest.mock('ethers', () => ({
  ethers: {
    JsonRpcProvider: jest.fn(),
    Wallet: jest.fn(),
    Contract: jest.fn(),
    parseEther: jest.fn((value: string) => BigInt(parseFloat(value) * 1e18)),
    formatEther: jest.fn((value: bigint) => (Number(value) / 1e18).toString())
  }
}));

describe('listNFT.ts', () => {
  let mockProvider: any;
  let mockWallet: any;
  let mockNftContract: any;
  let mockMarketplaceContract: any;

  beforeEach(() => {
    setupTestEnv();
    jest.clearAllMocks();

    mockProvider = {};
    mockWallet = {
      address: '0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266'
    };

    mockNftContract = createMockContract();
    mockMarketplaceContract = createMockContract();

    (ethers.JsonRpcProvider as jest.Mock).mockReturnValue(mockProvider);
    (ethers.Wallet as jest.Mock).mockReturnValue(mockWallet);
    (ethers.Contract as jest.Mock).mockImplementation((address: string) => {
      if (address === process.env.NFT_CONTRACT_ADDRESS) {
        return mockNftContract;
      }
      return mockMarketplaceContract;
    });
  });

  afterEach(() => {
    cleanupTestEnv();
  });

  describe('listNFT', () => {
    it('should list NFT successfully when already approved', async () => {
      mockNftContract.isApprovedForAll.mockResolvedValue(true);

      const result = await listNFT('1', '0.005');

      expect(result.success).toBe(true);
      expect(result.price).toBe('0.005');
      expect(result.txHash).toBe('0xlist123');
    });

    it('should approve marketplace before listing if not approved', async () => {
      mockNftContract.isApprovedForAll.mockResolvedValue(false);

      const result = await listNFT('1', '0.005');

      expect(mockNftContract.setApprovalForAll).toHaveBeenCalledWith(
        process.env.MARKETPLACE_ADDRESS,
        true
      );
      expect(result.success).toBe(true);
    });

    it('should verify ownership before listing', async () => {
      await listNFT('1', '0.005');

      expect(mockNftContract.ownerOf).toHaveBeenCalledWith('1');
    });

    it('should fail if not the owner', async () => {
      mockNftContract.ownerOf.mockResolvedValue('0x0000000000000000000000000000000000000000');

      const result = await listNFT('1', '0.005');

      expect(result.success).toBe(false);
      expect(result.error).toBe('Not the owner');
    });

    it('should convert price to wei', async () => {
      await listNFT('1', '0.005');

      expect(mockMarketplaceContract.listItem).toHaveBeenCalledWith(
        process.env.NFT_CONTRACT_ADDRESS,
        '1',
        BigInt(5000000000000000) // 0.005 ETH in wei
      );
    });

    it('should handle listing errors gracefully', async () => {
      mockMarketplaceContract.listItem.mockRejectedValue(new Error('Transaction failed'));

      const result = await listNFT('1', '0.005');

      expect(result.success).toBe(false);
      expect(result.error).toContain('Transaction failed');
    });

    it('should wait for approval transaction to complete', async () => {
      mockNftContract.isApprovedForAll.mockResolvedValue(false);
      const mockApproveTx = {
        hash: '0xapproval123',
        wait: jest.fn().mockResolvedValue({ blockNumber: 12344 })
      };
      mockNftContract.setApprovalForAll.mockResolvedValue(mockApproveTx);

      await listNFT('1', '0.005');

      expect(mockApproveTx.wait).toHaveBeenCalled();
    });

    it('should wait for listing transaction to complete', async () => {
      const mockListTx = {
        hash: '0xlist123',
        wait: jest.fn().mockResolvedValue({ blockNumber: 12346 })
      };
      mockMarketplaceContract.listItem.mockResolvedValue(mockListTx);

      await listNFT('1', '0.005');

      expect(mockListTx.wait).toHaveBeenCalled();
    });
  });

  describe('checkListing', () => {
    it('should return listing details for active listing', async () => {
      mockMarketplaceContract.getListing.mockResolvedValue({
        seller: '0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266',
        price: BigInt('5000000000000000'),
        active: true
      });

      const result = await checkListing('1');

      expect(result.listed).toBe(true);
      expect(result.price).toBe('0.005');
      expect(result.seller).toBe('0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266');
    });

    it('should return inactive for unlisted NFT', async () => {
      mockMarketplaceContract.getListing.mockResolvedValue({
        seller: '0x0000000000000000000000000000000000000000',
        price: BigInt('0'),
        active: false
      });

      const result = await checkListing('1');

      expect(result.listed).toBe(false);
      expect(result.price).toBe('0');
    });

    it('should handle errors gracefully', async () => {
      mockMarketplaceContract.getListing.mockRejectedValue(new Error('Contract error'));

      const result = await checkListing('1');

      expect(result.listed).toBe(false);
      expect(result.price).toBe('0');
      expect(result.seller).toBe('');
    });
  });
});
```

### test/llm.test.ts

```typescript
// @ts-nocheck
/**
 * Tests for llm.ts - LLM provider configuration and API calls
 */
import { jest } from '@jest/globals';
import axios from 'axios';
import { generateArtConcept, generateTweetText } from '../src/skills/llm';
import { setupTestEnv, cleanupTestEnv } from './utils/mocks';

// Mock axios
jest.mock('axios');
const mockAxios = axios as jest.Mocked<typeof axios>;

describe('llm.ts', () => {
  beforeEach(() => {
    setupTestEnv();
    jest.clearAllMocks();
  });

  afterEach(() => {
    cleanupTestEnv();
  });

  describe('generateArtConcept', () => {
    it('should generate art concept using OpenRouter (default)', async () => {
      const mockResponse = {
        data: {
          choices: [{
            message: {
              content: 'A vibrant cosmic nebula with swirling purple and blue gases, dotted with bright stars.'
            }
          }]
        }
      };
      mockAxios.post.mockResolvedValue(mockResponse);

      const concept = await generateArtConcept('cosmic nebula', 1);

      expect(mockAxios.post).toHaveBeenCalledWith(
        'https://openrouter.ai/api/v1/chat/completions',
        expect.objectContaining({
          model: 'meta-llama/llama-3.2-3b-instruct:free',
          messages: expect.arrayContaining([
            expect.objectContaining({
              role: 'user',
              content: expect.stringContaining('cosmic nebula')
            })
          ])
        }),
        expect.objectContaining({
          headers: expect.objectContaining({
            Authorization: 'Bearer test_openrouter_key'
          })
        })
      );

      expect(concept).toContain('cosmic nebula');
    });

    it('should use Groq provider when configured', async () => {
      process.env.LLM_PROVIDER = 'groq';
      process.env.GROQ_API_KEY = 'test_groq_key';

      const mockResponse = {
        data: {
          choices: [{
            message: {
              content: 'A digital forest with glowing trees and neon pathways.'
            }
          }]
        }
      };
      mockAxios.post.mockResolvedValue(mockResponse);

      const concept = await generateArtConcept('digital forest', 2);

      expect(mockAxios.post).toHaveBeenCalledWith(
        'https://api.groq.com/openai/v1/chat/completions',
        expect.objectContaining({
          model: expect.any(String),
          messages: expect.any(Array)
        }),
        expect.objectContaining({
          headers: expect.objectContaining({
            Authorization: 'Bearer test_groq_key'
          })
        })
      );

      expect(concept).toBeTruthy();
    });

    it('should use Ollama provider when configured', async () => {
      process.env.LLM_PROVIDER = 'ollama';
      process.env.OLLAMA_BASE_URL = 'http://localhost:11434';

      const mockResponse = {
        data: {
          response: 'An abstract emotion rendered in flowing shapes and warm colors.'
        }
      };
      mockAxios.post.mockResolvedValue(mockResponse);

      const concept = await generateArtConcept('abstract emotion', 1);

      expect(mockAxios.post).toHaveBeenCalledWith(
        'http://localhost:11434/api/generate',
        expect.objectContaining({
          model: expect.any(String),
          prompt: expect.stringContaining('abstract emotion'),
          stream: false
        })
      );

      expect(concept).toBeTruthy();
    });

    it('should return fallback concept on API error', async () => {
      mockAxios.post.mockRejectedValue(new Error('API Error'));

      const concept = await generateArtConcept('geometric dreams', 1);

      expect(concept).toContain('geometric dreams');
      expect(concept).toContain('Abstract interpretation');
    });

    it('should include generation level in prompt', async () => {
      const mockResponse = {
        data: {
          choices: [{
            message: { content: 'Test concept' }
          }]
        }
      };
      mockAxios.post.mockResolvedValue(mockResponse);

      await generateArtConcept('test theme', 5);

      const callArgs = mockAxios.post.mock.calls[0];
      const requestBody = callArgs[1] as any;
      const prompt = requestBody.messages[0].content;

      expect(prompt).toContain('Generation level: 5');
    });
  });

  describe('generateTweetText', () => {
    it('should generate tweet text using LLM', async () => {
      const mockResponse = {
        data: {
          choices: [{
            message: {
              content: '🎨 New masterpiece created! Token #42 is live. Check it out! ✨'
            }
          }]
        }
      };
      mockAxios.post.mockResolvedValue(mockResponse);

      const tweet = await generateTweetText('new artwork', {
        tokenId: '42',
        theme: 'cosmic nebula'
      });

      expect(mockAxios.post).toHaveBeenCalled();
      expect(tweet).toBeTruthy();
    });

    it('should return fallback tweet on API error', async () => {
      mockAxios.post.mockRejectedValue(new Error('API Error'));

      const tweet = await generateTweetText('new artwork', {
        message: 'Token #1 minted'
      });

      expect(tweet).toContain('New art created');
      expect(tweet).toContain('Token #1 minted');
    });

    it('should include metadata in prompt', async () => {
      const mockResponse = {
        data: {
          choices: [{
            message: { content: 'Test tweet' }
          }]
        }
      };
      mockAxios.post.mockResolvedValue(mockResponse);

      const metadata = {
        tokenId: '5',
        price: '0.005',
        theme: 'neon cityscape'
      };

      await generateTweetText('sale announcement', metadata);

      const callArgs = mockAxios.post.mock.calls[0];
      const requestBody = callArgs[1] as any;
      const prompt = requestBody.messages[0].content;

      expect(prompt).toContain('sale announcement');
      expect(prompt).toContain(JSON.stringify(metadata));
    });

    it('should handle empty metadata', async () => {
      const mockResponse = {
        data: {
          choices: [{
            message: { content: 'Generic tweet' }
          }]
        }
      };
      mockAxios.post.mockResolvedValue(mockResponse);

      const tweet = await generateTweetText('test context', {});

      expect(tweet).toBeTruthy();
    });
  });
});
```

### test/mintNFT.test.ts

```typescript
// @ts-nocheck
/**
 * Tests for mintNFT.ts - NFT minting and wallet operations
 */
import { jest } from '@jest/globals';
import { ethers } from 'ethers';
import { mintNFT, getWalletBalance, getWalletAddress, getTokenCount } from '../src/skills/mintNFT';
import { setupTestEnv, cleanupTestEnv, createMockContract } from './utils/mocks';

// Mock ethers
jest.mock('ethers', () => ({
  ethers: {
    JsonRpcProvider: jest.fn(),
    Wallet: jest.fn(),
    Contract: jest.fn(),
    formatEther: jest.fn((value: bigint) => (Number(value) / 1e18).toString()),
    toBigInt: jest.fn((value: any) => BigInt(value)),
    id: jest.fn(() => '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef')
  }
}));

describe('mintNFT.ts', () => {
  let mockProvider: any;
  let mockWallet: any;
  let mockContract: any;

  beforeEach(() => {
    setupTestEnv();
    jest.clearAllMocks();

    mockProvider = {
      getBalance: jest.fn().mockResolvedValue(BigInt('1000000000000000000'))
    };

    mockWallet = {
      address: '0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266'
    };

    mockContract = createMockContract();

    (ethers.JsonRpcProvider as jest.Mock).mockReturnValue(mockProvider);
    (ethers.Wallet as jest.Mock).mockReturnValue(mockWallet);
    (ethers.Contract as jest.Mock).mockReturnValue(mockContract);
  });

  afterEach(() => {
    cleanupTestEnv();
  });

  describe('mintNFT', () => {
    it('should mint NFT successfully', async () => {
      const result = await mintNFT('QmTestHash123');

      expect(mockContract.safeMint).toHaveBeenCalledWith(
        mockWallet.address,
        'ipfs://QmTestHash123',
        expect.objectContaining({
          gasLimit: expect.any(BigInt)
        })
      );

      expect(result.tokenId).toBe('1');
      expect(result.txHash).toBe('0xabcdef1234567890');
      expect(result.blockNumber).toBe(12345);
    });

    it('should estimate gas before minting', async () => {
      await mintNFT('QmTestHash456');

      expect(mockContract.safeMint.estimateGas).toHaveBeenCalledWith(
        mockWallet.address,
        'ipfs://QmTestHash456'
      );
    });

    it('should add 20% gas buffer', async () => {
      const gasEstimate = BigInt('100000');
      mockContract.safeMint.estimateGas = jest.fn().mockResolvedValue(gasEstimate);

      await mintNFT('QmTestHash789');

      const expectedGasLimit = (gasEstimate * 120n) / 100n;
      expect(mockContract.safeMint).toHaveBeenCalledWith(
        expect.any(String),
        expect.any(String),
        expect.objectContaining({
          gasLimit: expectedGasLimit
        })
      );
    });

    it('should parse tokenId from Transfer event', async () => {
      const result = await mintNFT('QmTestHash');

      expect(result.tokenId).toBe('1');
    });

    it('should handle missing Transfer event', async () => {
      mockContract.safeMint.mockReturnValue({
        hash: '0xtest',
        wait: jest.fn().mockResolvedValue({
          blockNumber: 12345,
          gasUsed: BigInt('100000'),
          logs: [] // No logs
        })
      });

      const result = await mintNFT('QmTestHash');

      expect(result.tokenId).toBe('unknown');
    });
  });

  describe('getWalletBalance', () => {
    it('should return wallet balance in ETH', async () => {
      const balance = await getWalletBalance();

      expect(mockProvider.getBalance).toHaveBeenCalledWith(mockWallet.address);
      expect(balance).toBe('1'); // 1 ETH
    });

    it('should handle zero balance', async () => {
      mockProvider.getBalance.mockResolvedValue(BigInt('0'));

      const balance = await getWalletBalance();

      expect(balance).toBe('0');
    });
  });

  describe('getWalletAddress', () => {
    it('should return wallet address', async () => {
      const address = await getWalletAddress();

      expect(address).toBe('0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266');
    });
  });

  describe('getTokenCount', () => {
    it('should return token counter', async () => {
      const count = await getTokenCount();

      expect(mockContract.tokenCounter).toHaveBeenCalled();
      expect(count).toBe(5);
    });

    it('should handle zero tokens', async () => {
      mockContract.tokenCounter.mockResolvedValue(BigInt('0'));

      const count = await getTokenCount();

      expect(count).toBe(0);
    });
  });
});
```

### test/monitorSales.test.ts

```typescript
// @ts-nocheck
/**
 * Tests for monitorSales.ts - Sales event monitoring
 */
import { jest } from '@jest/globals';
import { ethers } from 'ethers';
import { startSalesMonitor, checkRecentSales } from '../src/skills/monitorSales';
import { setupTestEnv, cleanupTestEnv } from './utils/mocks';

// Mock ethers
jest.mock('ethers', () => ({
  ethers: {
    JsonRpcProvider: jest.fn(),
    Contract: jest.fn(),
    formatEther: jest.fn((value: bigint) => (Number(value) / 1e18).toString())
  }
}));

describe('monitorSales.ts', () => {
  let mockProvider: any;
  let mockContract: any;

  beforeEach(() => {
    setupTestEnv();
    jest.clearAllMocks();

    mockProvider = {
      getBlockNumber: jest.fn().mockResolvedValue(12350)
    };

    mockContract = {
      filters: {
        ItemSold: jest.fn().mockReturnValue('mock-filter')
      },
      on: jest.fn(),
      off: jest.fn(),
      queryFilter: jest.fn().mockResolvedValue([])
    };

    (ethers.JsonRpcProvider as jest.Mock).mockReturnValue(mockProvider);
    (ethers.Contract as jest.Mock).mockReturnValue(mockContract);
  });

  afterEach(() => {
    cleanupTestEnv();
  });

  describe('startSalesMonitor', () => {
    it('should set up event listener', () => {
      const callback = jest.fn();

      startSalesMonitor(callback);

      expect(mockContract.on).toHaveBeenCalledWith('mock-filter', expect.any(Function));
    });

    it('should filter for NFT contract address', () => {
      const callback = jest.fn();

      startSalesMonitor(callback);

      expect(mockContract.filters.ItemSold).toHaveBeenCalledWith(
        null, // any buyer
        process.env.NFT_CONTRACT_ADDRESS
      );
    });

    it('should call callback when sale event occurs', async () => {
      const callback = jest.fn();
      let eventListener: any;

      mockContract.on.mockImplementation((filter: any, listener: any) => {
        eventListener = listener;
      });

      startSalesMonitor(callback);

      // Simulate sale event
      await eventListener(
        '0xbuyer123',
        process.env.NFT_CONTRACT_ADDRESS,
        BigInt('5'),
        BigInt('7000000000000000'), // 0.007 ETH
        {
          transactionHash: '0xsaletx',
          blockNumber: 12345
        }
      );

      expect(callback).toHaveBeenCalledWith({
        buyer: '0xbuyer123',
        tokenId: '5',
        price: '0.007',
        txHash: '0xsaletx',
        blockNumber: 12345
      });
    });

    it('should handle callback errors gracefully', async () => {
      const callback = jest.fn().mockRejectedValue(new Error('Callback error'));
      let eventListener: any;

      mockContract.on.mockImplementation((filter: any, listener: any) => {
        eventListener = listener;
      });

      startSalesMonitor(callback);

      // Should not throw
      await expect(eventListener(
        '0xbuyer',
        process.env.NFT_CONTRACT_ADDRESS,
        BigInt('1'),
        BigInt('5000000000000000'),
        { transactionHash: '0xtx', blockNumber: 12345 }
      )).resolves.not.toThrow();
    });

    it('should return cleanup function', () => {
      const callback = jest.fn();

      const cleanup = startSalesMonitor(callback);

      expect(typeof cleanup).toBe('function');
    });

    it('should remove listener when cleanup is called', () => {
      const callback = jest.fn();

      const cleanup = startSalesMonitor(callback);
      cleanup();

      expect(mockContract.off).toHaveBeenCalledWith('mock-filter', expect.any(Function));
    });
  });

  describe('checkRecentSales', () => {
    it('should query events from specified block', async () => {
      const callback = jest.fn();

      await checkRecentSales(12300, callback);

      expect(mockContract.queryFilter).toHaveBeenCalledWith(
        'mock-filter',
        12300,
        12350 // current block
      );
    });

    it('should return current block number', async () => {
      const callback = jest.fn();

      const currentBlock = await checkRecentSales(12300, callback);

      expect(currentBlock).toBe(12350);
    });

    it('should process all found events', async () => {
      const callback = jest.fn();
      const mockEvents = [
        {
          args: [
            '0xbuyer1',
            process.env.NFT_CONTRACT_ADDRESS,
            BigInt('1'),
            BigInt('5000000000000000')
          ],
          transactionHash: '0xtx1',
          blockNumber: 12301
        },
        {
          args: [
            '0xbuyer2',
            process.env.NFT_CONTRACT_ADDRESS,
            BigInt('2'),
            BigInt('6000000000000000')
          ],
          transactionHash: '0xtx2',
          blockNumber: 12302
        }
      ];

      mockContract.queryFilter.mockResolvedValue(mockEvents);

      await checkRecentSales(12300, callback);

      expect(callback).toHaveBeenCalledTimes(2);
      expect(callback).toHaveBeenNthCalledWith(1, {
        buyer: '0xbuyer1',
        tokenId: '1',
        price: '0.005',
        txHash: '0xtx1',
        blockNumber: 12301
      });
      expect(callback).toHaveBeenNthCalledWith(2, {
        buyer: '0xbuyer2',
        tokenId: '2',
        price: '0.006',
        txHash: '0xtx2',
        blockNumber: 12302
      });
    });

    it('should handle no events found', async () => {
      const callback = jest.fn();
      mockContract.queryFilter.mockResolvedValue([]);

      await checkRecentSales(12300, callback);

      expect(callback).not.toHaveBeenCalled();
    });

    it('should handle from block 0 on first run', async () => {
      const callback = jest.fn();

      await checkRecentSales(0, callback);

      expect(mockContract.queryFilter).toHaveBeenCalledWith(
        'mock-filter',
        0,
        12350
      );
    });
  });
});
```

### test/social.test.ts

```typescript
// @ts-nocheck
/**
 * Tests for social.ts - Social media posting
 */
import { jest } from '@jest/globals';
import { TwitterApi } from 'twitter-api-v2';
import {
  postToX,
  announceNewArt,
  announceSale,
  announceEvolution,
  announceLaunch,
  resetClientForTesting
} from '../src/skills/social';
import { setupTestEnv, cleanupTestEnv } from './utils/mocks';

// Mock twitter-api-v2
jest.mock('twitter-api-v2');

describe('social.ts', () => {
  let mockTwitterClient: any;

  beforeEach(() => {
    setupTestEnv();
    jest.clearAllMocks();

    mockTwitterClient = {
      v2: {
        tweet: jest.fn().mockResolvedValue({
          data: { id: '1234567890' }
        })
      }
    };

    (TwitterApi as jest.MockedClass<typeof TwitterApi>).mockImplementation(() => mockTwitterClient);
  });

  afterEach(() => {
    resetClientForTesting();
    cleanupTestEnv();
  });

  describe('postToX', () => {
    it('should post tweet successfully', async () => {
      const tweetId = await postToX('Test tweet message');

      expect(mockTwitterClient.v2.tweet).toHaveBeenCalledWith('Test tweet message');
      expect(tweetId).toBe('1234567890');
    });

    it('should add hashtags when provided', async () => {
      await postToX('Test message', {
        hashtags: ['AIArt', 'Base', 'NFT']
      });

      expect(mockTwitterClient.v2.tweet).toHaveBeenCalledWith(
        expect.stringContaining('#AIArt #Base #NFT')
      );
    });

    it('should truncate long tweets to 280 characters', async () => {
      const longMessage = 'A'.repeat(300);

      await postToX(longMessage);

      const calledWith = mockTwitterClient.v2.tweet.mock.calls[0][0];
      expect(calledWith.length).toBeLessThanOrEqual(280);
      expect(calledWith).toContain('...');
    });

    it('should not add hashtags if they would exceed 280 chars', async () => {
      const message = 'A'.repeat(270);

      await postToX(message, {
        hashtags: ['VeryLongHashtag']
      });

      const calledWith = mockTwitterClient.v2.tweet.mock.calls[0][0];
      expect(calledWith).not.toContain('#VeryLongHashtag');
    });

    it('should return null on API error', async () => {
      mockTwitterClient.v2.tweet.mockRejectedValue(new Error('Twitter API error'));

      const result = await postToX('Test message');

      expect(result).toBeNull();
    });

    it('should handle empty message', async () => {
      await postToX('');

      expect(mockTwitterClient.v2.tweet).toHaveBeenCalledWith('');
    });
  });

  describe('announceNewArt', () => {
    it('should announce new artwork with all details', async () => {
      await announceNewArt('42', 3, 'cosmic nebula', '0.007', '0xabcdef123');

      expect(mockTwitterClient.v2.tweet).toHaveBeenCalled();
      const tweetText = mockTwitterClient.v2.tweet.mock.calls[0][0];

      expect(tweetText).toContain('Token #42');
      expect(tweetText).toContain('Gen 3');
      expect(tweetText).toContain('cosmic nebula');
      expect(tweetText).toContain('0.007 ETH');
      expect(tweetText).toContain('0xabcdef123');
    });

    it('should include appropriate hashtags', async () => {
      await announceNewArt('1', 1, 'test theme', '0.005', '0xhash');

      const tweetText = mockTwitterClient.v2.tweet.mock.calls[0][0];
      expect(tweetText).toContain('#AIArt');
      expect(tweetText).toContain('#Base');
      expect(tweetText).toContain('#NFT');
    });
  });

  describe('announceSale', () => {
    it('should announce sale with details', async () => {
      await announceSale('5', '0.008', 12);

      expect(mockTwitterClient.v2.tweet).toHaveBeenCalled();
      const tweetText = mockTwitterClient.v2.tweet.mock.calls[0][0];

      expect(tweetText).toContain('Token #5');
      expect(tweetText).toContain('0.008 ETH');
      expect(tweetText).toContain('Total sales: 12');
    });

    it('should mention evolution', async () => {
      await announceSale('1', '0.005', 1);

      const tweetText = mockTwitterClient.v2.tweet.mock.calls[0][0];
      expect(tweetText).toContain('evolves');
    });
  });

  describe('announceEvolution', () => {
    it('should announce evolution milestone', async () => {
      await announceEvolution(4, '0.045');

      expect(mockTwitterClient.v2.tweet).toHaveBeenCalled();
      const tweetText = mockTwitterClient.v2.tweet.mock.calls[0][0];

      expect(tweetText).toContain('EVOLUTION');
      expect(tweetText).toContain('Generation 4');
      expect(tweetText).toContain('0.045 ETH');
    });

    it('should include evolution hashtags', async () => {
      await announceEvolution(2, '0.015');

      const tweetText = mockTwitterClient.v2.tweet.mock.calls[0][0];
      expect(tweetText).toContain('#AIEvolution');
    });
  });

  describe('announceLaunch', () => {
    it('should announce agent launch', async () => {
      await announceLaunch('0x1111111111111111111111111111111111111111');

      expect(mockTwitterClient.v2.tweet).toHaveBeenCalled();
      const tweetText = mockTwitterClient.v2.tweet.mock.calls[0][0];

      expect(tweetText).toContain('LIVE');
      expect(tweetText).toContain('0x1111111111111111111111111111111111111111');
    });

    it('should describe agent capabilities', async () => {
      await announceLaunch('0xcontract');

      const tweetText = mockTwitterClient.v2.tweet.mock.calls[0][0];
      expect(tweetText).toContain('Generate');
      expect(tweetText).toContain('Mint');
      expect(tweetText).toContain('Evolve');
    });

    it('should include buildathon hashtag', async () => {
      await announceLaunch('0xcontract');

      const tweetText = mockTwitterClient.v2.tweet.mock.calls[0][0];
      expect(tweetText).toContain('#BasedAgentBuildathon');
    });
  });
});
```

### test/utils/mocks.ts

```typescript
// @ts-nocheck
/**
 * Shared test utilities and mocks
 */
import { jest } from '@jest/globals';

// Mock environment variables for testing
export const mockEnv = {
  BASE_RPC_URL: 'http://localhost:8545',
  BASE_PRIVATE_KEY: '0x1234567890123456789012345678901234567890123456789012345678901234',
  NFT_CONTRACT_ADDRESS: '0x1111111111111111111111111111111111111111',
  MARKETPLACE_ADDRESS: '0x2222222222222222222222222222222222222222',
  PINATA_API_KEY: 'test_pinata_key',
  PINATA_SECRET: 'test_pinata_secret',
  LLM_PROVIDER: 'openrouter',
  LLM_MODEL: 'meta-llama/llama-3.2-3b-instruct:free',
  OPENROUTER_API_KEY: 'test_openrouter_key',
  X_CONSUMER_KEY: 'test_consumer_key',
  X_CONSUMER_SECRET: 'test_consumer_secret',
  X_ACCESS_TOKEN: 'test_access_token',
  X_ACCESS_SECRET: 'test_access_secret'
};

// Setup environment variables before each test
export function setupTestEnv() {
  Object.entries(mockEnv).forEach(([key, value]) => {
    process.env[key] = value;
  });
}

// Clean up environment after each test
export function cleanupTestEnv() {
  Object.keys(mockEnv).forEach(key => {
    delete process.env[key];
  });
}

// Mock ethers provider
export const mockProvider = {
  getBalance: jest.fn().mockResolvedValue(BigInt('1000000000000000000')) as any, // 1 ETH
  getBlockNumber: jest.fn().mockResolvedValue(12345) as any,
  estimateGas: jest.fn().mockResolvedValue(BigInt('100000')) as any
};

// Mock ethers wallet
export const mockWallet = {
  address: '0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266',
  signTransaction: jest.fn() as any,
  sendTransaction: jest.fn() as any
};

// Mock ethers contract
export function createMockContract(overrides = {}) {
  const safeMintFn = jest.fn().mockImplementation(() => ({
      hash: '0xabcdef1234567890',
      wait: jest.fn().mockResolvedValue({
        blockNumber: 12345,
        gasUsed: BigInt('100000'),
        logs: [{
          topics: [
            '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef', // Transfer event
            '0x0000000000000000000000000000000000000000000000000000000000000000',
            '0x000000000000000000000000f39fd6e51aad88f6f4ce6ab8827279cfffb92266',
            '0x0000000000000000000000000000000000000000000000000000000000000001' // tokenId = 1
          ]
        }]
      })
    } as any)) as any;
  (safeMintFn as any).estimateGas = jest.fn().mockResolvedValue(BigInt('100000'));
  return {
    safeMint: safeMintFn,
    tokenCounter: jest.fn().mockResolvedValue(BigInt('5')) as any,
    ownerOf: jest.fn().mockResolvedValue('0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266') as any,
    isApprovedForAll: jest.fn().mockResolvedValue(true) as any,
    setApprovalForAll: jest.fn().mockImplementation(() => ({
      hash: '0xapproval123',
      wait: jest.fn().mockResolvedValue({ blockNumber: 12344 })
    } as any)) as any,
    listItem: jest.fn().mockImplementation(() => ({
      hash: '0xlist123',
      wait: jest.fn().mockResolvedValue({ blockNumber: 12346 })
    } as any)) as any,
    getListing: jest.fn().mockResolvedValue({
      seller: '0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266',
      price: BigInt('5000000000000000'), // 0.005 ETH
      active: true
    }) as any,
    on: jest.fn() as any,
    off: jest.fn() as any,
    filters: {
      ItemSold: jest.fn().mockReturnValue({}) as any
    },
    queryFilter: jest.fn().mockResolvedValue([]) as any,
    ...overrides
  };
}

// Mock axios for API calls
export const mockAxios = {
  post: jest.fn() as any,
  get: jest.fn() as any
};

// Mock Twitter API client
export const mockTwitterClient = {
  v2: {
    tweet: jest.fn().mockResolvedValue({
      data: { id: '1234567890' }
    }) as any
  }
};

// Mock file system operations
export const mockFs = {
  existsSync: jest.fn().mockReturnValue(false) as any,
  readFileSync: jest.fn().mockReturnValue('{}') as any,
  writeFileSync: jest.fn() as any,
  mkdirSync: jest.fn() as any,
  createReadStream: jest.fn() as any
};

// Mock canvas
export const mockCanvas = {
  toBuffer: jest.fn().mockReturnValue(Buffer.from('fake-image-data')) as any,
  getContext: jest.fn().mockReturnValue({
    fillStyle: '',
    fillRect: jest.fn(),
    beginPath: jest.fn(),
    arc: jest.fn(),
    fill: jest.fn(),
    moveTo: jest.fn(),
    lineTo: jest.fn(),
    closePath: jest.fn(),
    save: jest.fn(),
    restore: jest.fn(),
    globalAlpha: 1
  }) as any
};

export function createMockCanvas() {
  return mockCanvas;
}

// Helper to create mock evolution state
export function createMockEvolutionState(overrides = {}) {
  return {
    generation: 1,
    complexity_boost: 1,
    color_palette: 'vibrant' as const,
    element_variety: 3,
    themes_unlocked: ['cosmic nebula', 'digital forest', 'abstract emotion', 'geometric dreams'],
    total_proceeds: '0',
    total_minted: 0,
    total_sold: 0,
    last_evolved: new Date().toISOString(),
    evolution_history: [],
    ...overrides
  };
}

// Helper to wait for async operations
export function waitFor(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}
```

### tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "outDir": "./dist",
    "rootDir": "./src"
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "**/*.test.ts"]
}
```

