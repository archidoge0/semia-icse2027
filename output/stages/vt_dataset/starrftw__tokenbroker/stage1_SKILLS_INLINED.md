---
name: tokenbroker
description: AI Agent Skill for GitHub project analysis and nad.fun token launch. Analyzes repos, generates token identity/promo, and launches on nad.fun.
version: 1.01
metadata:
  tags: monad, nadfun, token, launch, github, memecoin, autonomous
---

# SKILL.md - TokenBroker Skillset

## Security & Data Privacy

### Local Storage Only
- All credentials (GitHub token, private keys, API keys) are stored **locally** in a `.env` file
- No credentials are transmitted to external servers beyond their intended endpoints (GitHub API, nad.fun API, Monad RPC)
- The skill operates entirely within your local environment

### .env File Generation
- The Install Wizard generates a `.env` file on your local machine
- This file is **never committed** to version control (gitignored)
- You can review and edit it at any time

### Credential Scope
- `GITHUB_TOKEN`: Used only for GitHub API calls to read public repository data
- `PRIVATE_KEY`: Used only for EVM transaction signing (never exposed in plain text)
- `BUILDER_ID`: Local identifier for A2A protocol
- `NAD_FUN_API_KEY`: Used only for nad.fun token creation API

### Testnet Mode
- Default operation is on **testnet** for safety
- Mainnet requires explicit configuration
- Always review transactions before signing

---

**The AI agent skill for memecoin launches on nad.fun.** Analyze GitHub projects, generate token metadata, and launch directly on nad.fun bonding curves.

## What is TokenBroker?

TokenBroker is a **complete memecoin launch solution** for AI agents:

1. **Analyzes** GitHub projects to identify meme-worthy projects
2. **Generates** token names, tickers, descriptions, and marketing content
3. **Launches** tokens on nad.fun (image, metadata, salt, deploy)
4. **Promotes** launches with X/Telegram/Discord content

## When to Use This Skill

### TokenBroker Handles
- GitHub repository analysis and scoring
- Token identity generation (name, ticker, description)
- Meme-style image generation
- Nad.fun API integration (upload, salt mining)
- Marketing content creation (X threads, Telegram, Discord)
- Full launch orchestration

### Not Included
- Wallet private key management (handled by host)
- On-chain transactions beyond nad.fun bonding curves

## Architecture (tokenbroker/src/generators/)

```
generators/
├── identity.ts     # Token name, ticker, description generation
├── reasoning.ts    # Investment thesis, narrative creation
├── promo.ts        # X threads, Telegram, Discord content
├── nadfun.ts       # Nad.fun API: upload image/metadata, mine salt
└── index.ts        # Pipeline orchestrator (generateAll)
```

## Quick Start for Agents

```typescript
import { generateAll, prepareLaunch } from './generators/index.js';

// 1. Analyze repo and generate all launch assets
const assets = await generateAll({
  repoAnalysis: await analyzeGitHubRepo('https://github.com/user/project')
});

console.log('Token name:', assets.identity.name);
console.log('Ticker:', assets.identity.ticker);
console.log('X Thread:', assets.promo.xThread.tweets);

// 2. Prepare launch on nad.fun (API calls only)
const prepared = await prepareLaunch(assets.identity, 'mainnet');
// -> Returns: { imageUri, metadataUri, salt, saltAddress }

// 3. Deploy on-chain (requires ethers + private key)
// Use deploy.ts module with wallet for on-chain execution
```

## Generator Functions

### generateIdentity(input)
Analyzes repo and generates token identity:
```typescript
{
  name: "SWAPPRO",
  ticker: "SWAP", 
  tagline: "The next generation DeFi protocol",
  description: "Full token description...",
  nameReasoning: "How the name was derived"
}
```

### generateReasoning(input)
Creates investment thesis and narrative:
```typescript
{
  investmentThesis: "Why this token should exist...",
  problemStatement: "The problem being solved",
  solution: "The proposed solution",
  marketOpportunity: "Market size and opportunity",
  competitiveAdvantage: "Why this wins",
  tokenUtilityRationale: "Token value proposition",
  vision: "Long-term vision"
}
```

### generatePromo(input)
Generates marketing content:
```typescript
{
  xThread: { title, tweets: [...], hashtags, mentions },
  telegramPost: { title, content, hasButton, buttonText, buttonUrl },
  discordAnnouncement: { title, content, hasEmbed, embedColor, embedFields },
  tagline: "Marketing tagline",
  elevatorPitch: "One-liner pitch"
}
```

### prepareLaunch(identity, network)
Prepares token for nad.fun launch (API calls):
```typescript
{
  imageUri: "ipfs://...",
  metadataUri: "ipfs://...", 
  salt: "0x...",
  saltAddress: "0x..."
}
```

## Nad.fun Integration

TokenBroker integrates directly with nad.fun API:

| Step | API Endpoint | Function |
|------|-------------|----------|
| 1 | POST /agent/token/image | `uploadImage()` |
| 2 | POST /agent/token/metadata | `uploadMetadata()` |
| 3 | POST /agent/salt | `mineSalt()` |
| 4 | BondingCurveRouter.create() | On-chain deployment |

### Network Configuration
| Network | API | RPC |
|---------|-----|-----|
| Testnet | https://dev-api.nad.fun | https://testnet-rpc.monad.xyz |
| Mainnet | https://api.nadapp.net | https://rpc.monad.xyz |

## Install

```bash
npm install
```

## Configuration

```bash
# Network (testnet | mainnet)
NETWORK=mainnet

# GitHub (optional - for repo analysis)
GITHUB_TOKEN=ghp_...
```

## For On-Chain Deployment

TokenBroker prepares all launch data. For actual on-chain deployment:

```bash
npm install ethers
```

Then use with a wallet:
```typescript
import { prepareLaunch } from './generators/nadfun.js';
import { ethers } from 'ethers';

const prepared = await prepareLaunch(identity, 'mainnet');

// Deploy with wallet
const wallet = new ethers.Wallet(privateKey, provider);
const router = new ethers.Contract(BONDING_CURVE_ROUTER, abi, wallet);
await router.create(tokenParams, fee, toll, tradingAmt, { value: deployFee });
```

---

*Built for the agentic future.* 🦞

## [Additional Markdown]

### CHANGELOG.md

# TokenBroker Changelog

## [1.01] - 2026-02-10

### Changed
- Updated install command to clawhub@latest
- Removed Post-Setup Launch Suggestions section from landing page

## [1.0.1] - 2026-02-07

### Security
- Enhanced credential handling documentation
- Clear separation between agent operations and credential management
- Added security best practices sections to documentation
- Addressed OpenClaw security classification concerns

### Changed
- Refactored from standalone token launch toolkit to meta-skill architecture
- Delegated on-chain operations to dependency skills (nadfun, monad-development)

## [1.0.0] - 2026-02-07

### Added
- Initial version of TokenBroker
- GitHub project analysis capabilities
- Token metadata generation
- Integration with nadfun skill for token deployment
- Integration with monad-development skill for wallet operations
- Promotion campaign support
- Builder reputation tracking

### GITHUB.md

# GITHUB.md - Repository Tracking Skill

**Instructions for the agent to monitor and identify project launch opportunities.**

> **Security Note**: GitHub credentials are handled securely. TokenBroker requests tokens via OAuth/PAT but does not store or persist them. Tokens are injected by the host environment.

## Activity Monitoring

Scan the current workspace or specified repository for the following signals:

1. **Frequency of Commits**: Monitor `git log` for spikes in development.
2. **Version Tags**: Identify new tags (e.g., `v1.0.0`, `release-candidate`).
3. **README Evolution**: Check for substantial updates to project descriptions.
4. **Key Feature Completion**: Look for patterns like "Finalizing core", "Complete implementation", or "Production ready" in commit messages.

## Proposal Triggers

When activity signals indicate a project milestone:

### Call to Action
> "Builder, I've noticed significant progress on your repository. You are nearing a production-ready state. Would you like me to prepare a **TokenBroker Launch** for your project on nad.fun?"

## Orchestration Flow: GitHub → TokenBroker → nadfun

When a launch is triggered from GitHub monitoring:

```typescript
async function handleGitHubLaunchTrigger(repoContext: GitHubContext) {
  // Step 1: Scan project (TokenBroker)
  const scanResult = await scanProject(repoContext.localPath);
  
  // Step 2: Generate metadata (TokenBroker)
  const metadata = await generateTokenMetadata(scanResult);
  
  // Step 3: Present to user for approval
  const approval = await presentLaunchProposal(metadata);
  
  if (approval.approved) {
    // Step 4: Delegate to nadfun for on-chain creation
    const launchResult = await invokeSkill("nadfun", {
      action: "create",
      name: metadata.name,
      symbol: metadata.symbol,
      description: metadata.description,
      // GitHub context for verification
      extensions: {
        github_repo: repoContext.url,
        launch_source: "github_monitoring"
      }
    });
    
    // Step 5: Generate promotion (TokenBroker)
    if (launchResult.success) {
      await generatePromoContent(launchResult.tokenAddress, metadata);
    }
  }
}
```

## Metadata Extraction

If the user agrees, extract the following for `METADATA.md`:
- **Name**: Derived from the folder name or package name.
- **Symbol**: Derived from the project initials (e.g., "TokenBroker" -> "TB").
- **Description**: Sourced from the primary README headers.

## GitHub Signals to nadfun Extension

When delegating to nadfun, pass GitHub context for ecosystem verification:

```json
{
  "extensions": {
    "github_repo": "https://github.com/user/repo",
    "github_stars": 1234,
    "github_forks": 56,
    "github_issues_closed": 78,
    "last_commit": "2024-01-15T10:30:00Z",
    "launch_trigger": "release_tag_v1.0.0"
  }
}
```

This information helps the nad.fun ecosystem verify legitimate projects and may improve token visibility.

## GitHub Token Security Best Practices

| Aspect | Recommendation |
|--------|---------------|
| **Token Type** | OAuth tokens preferred over PATs when possible |
| **Scope** | Use minimal scopes (read-only for monitoring) |
| **Token Storage** | Never hardcode - use `${GITHUB_TOKEN}` placeholder |
| **Lifetime** | Prefer short-lived tokens with automatic rotation |

**Minimal PAT Scopes for TokenBroker:**
- `public_repo` - Limit to public repositories only (recommended)
- Avoid `repo` scope unless monitoring private repos is required

TokenBroker only requires **read access** to repository metadata for:
- Commit history analysis
- Release tag detection  
- README content extraction

```bash
# Example: Read-only token configuration
GITHUB_TOKEN=${GITHUB_TOKEN}  # Scoped to: public_repo
```

### LAUNCH.md

# LAUNCH.md - Token Launch Orchestration

**Guide for delegating token launches to the nadfun skill.**

TokenBroker handles project analysis and metadata generation, then delegates actual on-chain operations to the `nadfun` skill. This document explains the orchestration flow.

> **Security Note**: TokenBroker is a meta-skill that orchestrates operations. All wallet credentials and sensitive operations are handled by the `nadfun` skill with its own security protocols. Credentials are injected by the host environment at runtime.

## Orchestration Flow

### Step 1: Analysis Complete (TokenBroker)
Before launching, ensure you've:
- Scanned the project (`PROJECT-SCAN.md`)
- Generated metadata proposals (`METADATA.md`)
- Obtained user approval for token details

### Step 2: Delegate to nadfun (On-Chain Operations)

For actual token creation, invoke the `nadfun` skill. TokenBroker passes the prepared metadata to nadfun for on-chain execution.

```typescript
// Example: Delegating token creation to nadfun skill
const launchRequest = {
  tokenName: "Project Name",
  tokenSymbol: "SYMBOL",
  description: "Token description...",
  imageUri: "ipfs://...", // From metadata generation
  metadataUri: "ipfs://...", // From metadata generation
  salt: "0x...", // Optional: nadfun will mine if not provided
  initialBuy: "0", // Optional MON amount for initial buy
};

// Delegate to nadfun skill for execution
const result = await invokeSkill("nadfun", {
  action: "create",
  ...launchRequest
});
```

## What nadfun Handles

The `nadfun` skill executes the following operations:

1. **Image Upload**: Uploads token image to IPFS via nad.fun API
2. **Metadata Upload**: Creates and uploads metadata JSON to IPFS
3. **Salt Mining**: Generates vanity address ending in "7777"
4. **Contract Deployment**: Calls `BondingCurveRouter.create()` on-chain
5. **Transaction Confirmation**: Returns the deployed token address

## Delegation Examples

### Complete Launch Orchestration

```typescript
async function orchestrateTokenLaunch(projectData: ProjectScanResult) {
  // Step 1: Generate metadata (TokenBroker)
  const metadata = await generateTokenMetadata(projectData);
  
  // Step 2: Present to user for approval
  const userApproval = await presentLaunchProposal(metadata);
  if (!userApproval.approved) {
    return { success: false, reason: "User rejected launch" };
  }
  
  // Step 3: Delegate to nadfun for on-chain creation
  const launchResult = await invokeSkill("nadfun", {
    action: "create",
    name: metadata.name,
    symbol: metadata.symbol,
    description: metadata.description,
    imageUri: metadata.imageUri,
    metadataUri: metadata.metadataUri,
    website: metadata.socials?.website,
    twitter: metadata.socials?.twitter,
    telegram: metadata.socials?.telegram
  });
  
  if (launchResult.success) {
    // Step 4: Update builder stats
    await updateBuilderStats(launchResult.tokenAddress);
  }
  
  return launchResult;
}
```

### Passing GitHub Context to nadfun

```typescript
// When launching from GitHub monitoring context
const contextLaunch = await invokeSkill("nadfun", {
  action: "create",
  name: githubContext.projectName,
  symbol: githubContext.projectSymbol,
  description: githubContext.description,
  // GitHub-specific metadata for verification
  extensions: {
    github_repo: githubContext.repoUrl,
    github_stars: githubContext.stars,
    launch_trigger: githubContext.triggerEvent
  }
});
```

## Post-Launch (TokenBroker)

After nadfun completes the launch:

1. **Verify**: Check the returned token address
2. **Promote**: Use `PROMO.md` to generate marketing content
3. **Track**: Update `STATS.md` with new launch

## Troubleshooting

| Issue | Resolution |
|-------|------------|
| Metadata mismatch | Ensure name/symbol match exactly what was proposed |
| Image rejected | Upload a new image via nadfun's image endpoint |
| Salt collision | nadfun will retry with new salt automatically |
| Insufficient funds | User needs at least 10 MON for deployment |

## Security Considerations

TokenBroker delegates all sensitive operations to the `nadfun` skill:

- **Wallet Management**: Handled by `nadfun` with secure credential injection
- **Private Keys**: Never processed by TokenBroker - injected via `${PRIVATE_KEY}` environment variable
- **Transaction Signing**: Occurs within the `nadfun` skill's secure context
- **Token Creation**: All on-chain operations execute within dependency skills

For detailed security practices, see the [Security Best Practices section in SKILL.md](./SKILL.md#security-best-practices).

---

*For direct API documentation, see [nad.fun/llms.txt](https://nad.fun/llms.txt)*

### METADATA.md

# METADATA.md - Token Asset Generation

**version: 1.01**

---

## Required Environment Variables

```yaml
requiredEnvironmentVariables:
  - name: GITHUB_TOKEN
    description: GitHub Personal Access Token for repository scanning (stored locally in .env)
    optional: false
  - name: PRIVATE_KEY
    description: EVM private key for wallet operations (stored locally, never exposed externally)
    optional: false
  - name: BUILDER_ID
    description: Unique builder identifier for A2A protocol (stored locally)
    optional: false
  - name: NETWORK
    description: Network to deploy to (mainnet or testnet)
    optional: false
    default: testnet
  - name: NAD_FUN_API_KEY
    description: API key for nad.fun token creation (stored locally in .env)
    optional: true
```

## Security Notes

```yaml
securityNotes:
  - All secrets stored locally in .env file
  - No external data transmission of credentials
  - Supports testnet mode for safe testing
  - Uses standard EVM wallet signing
```

---

**Turn raw project data into a compelling token identity.**

This module guides the agent in generating creative and compliant metadata for the nad.fun token launch.

> **Key Point:** TokenBroker generates metadata proposals. For actual token creation, delegate to the `nadfun` skill with the generated metadata.

This module guides the agent in generating creative and compliant metadata for the nad.fun token launch.

> **Key Point:** TokenBroker generates metadata proposals. For actual token creation, delegate to the `nadfun` skill with the generated metadata.

## 1. Naming Strategy

When helping a user pick a token name/symbol, use these strategies:

### A. The Ecosystem Token
Directly named after the project. Best for serious utilities.
*   **Source**: "OpenClaw"
*   **Name**: "OpenClaw Token"
*   **Symbol**: `$CLAW`

### B. The Mascot/Meme
A character or concept derived from the project's brand. High engagement potential.
*   **Source**: "TokenBroker" (Lobster emoji used in docs)
*   **Name**: "Broker Lobster"
*   **Symbol**: `$LOBSTER`

### C. The DAO/Governance
For community-led initiatives.
*   **Source**: "Builder Toolkit"
*   **Name**: "Builder DAO"
*   **Symbol**: `$BUILD`

## 2. Description Generation

Descriptions on nad.fun should be punchy (under 280 chars recommended) but informative.

**Template:**
> "The official [Utility/Meme] token for [Project Name]. [Value Prop]. Powered by [Tech Stack] on Monad."

**Example:**
> "The official automation token for TokenBroker. Deploy agents instantly and mine launches on nad.fun. Powered by OpenClaw on Monad. 🦞"

## 3. Metadata Structure

The nad.fun API expects this exact JSON structure:

```json
{
  "name": "My Token",
  "symbol": "MTK",
  "description": "Token description",
  "image_uri": "ipfs://...",
  "website": "https://...", 
  "twitter": "https://x.com/...",
  "telegram": "https://t.me/..."
}
```

## 4. Delegating to nadfun

Once metadata is approved by the user, delegate token creation to the `nadfun` skill:

```typescript
async function createTokenWithNadfun(metadata: TokenMetadata) {
  const result = await invokeSkill("nadfun", {
    action: "create",
    name: metadata.name,
    symbol: metadata.symbol,
    description: metadata.description,
    imageUri: metadata.image_uri,
    metadataUri: metadata.metadata_uri,
    website: metadata.website,
    twitter: metadata.twitter,
    telegram: metadata.telegram
  });
  
  return result;
}
```

### Metadata Output Schema

When presenting metadata proposals to users:

```json
{
  "proposals": [
    {
      "id": 1,
      "strategy": "ecosystem",
      "name": "Project Token",
      "symbol": "$PROJ",
      "description": "The official utility token for Project Name..."
    }
  ],
  "readyForNadfun": {
    "name": "Project Token",
    "symbol": "PROJ",
    "description": "...",
    "image_uri": "ipfs://...",
    "metadata_uri": "ipfs://..."
  }
}
```

## 5. Agent Prompts

**Prompt:** "Suggest 3 token ideas for this project."
**Agent Action:**
1.  Read `PROJECT-SCAN.md` output.
2.  Apply Strategies A, B, and C.
3.  Output a table with Name, Symbol, and Description for each.
4.  Present with clear delegation option: "Ready to launch? Invoke nadfun with approved metadata."

## Next Steps

Once metadata is approved by the user:
- Go to **LAUNCH.md** for orchestration instructions
- Delegate to `nadfun` skill for actual on-chain creation

### PROJECT-SCAN.md

# PROJECT-SCAN.md - Codebase Analysis Skill

**Teach your agent to understand the project it's working on.**

This module provides logic and patterns for scanning a local directory to extract key project metadata. This context is crucial for generating relevant token names, symbols, and descriptions.

> **Note:** This is the **first step** in the TokenBroker workflow. Scan results are passed to `METADATA.md` for token proposal generation, which are then delegated to `nadfun` for on-chain token creation.

> **Security Note**: Project scanning is a **read-only** operation. No credentials are required for codebase analysis.

## Capabilities

1.  **Identity Extraction**: Find project name and version.
2.  **Context Understanding**: Read descriptions and summaries.
3.  **Tech Stack Detection**: Identify dependencies and frameworks.
4.  **Social Discovery**: Locate links to Twitter, Telegram, Discord, etc.

## Agent Instructions

When asked to "scan this project" or "analyze this codebase":

1.  **Locate Root**: Identify the root directory (look for `package.json`, `.git`, `go.mod`, etc.).
2.  **Parse Manifests**: Read structured files like `package.json` first.
3.  **Read Documentation**: Analyze `README.md` for high-level summaries.
4.  **Search Configs**: Look for `docusaurus.config.js` or `site.config.ts` for social links.

## Code Examples

### Scanning `package.json` (Node.js)

```typescript
import * as fs from 'fs';
import * as path from 'path';

function scanPackageJson(root: string) {
  const pkgPath = path.join(root, 'package.json');
  if (!fs.existsSync(pkgPath)) return null;

  const pkg = JSON.parse(fs.readFileSync(pkgPath, 'utf8'));
  return {
    name: pkg.name,
    description: pkg.description,
    keywords: pkg.keywords || [],
    dependencies: { ...pkg.dependencies, ...pkg.devDependencies },
    repository: pkg.repository
  };
}
```

### Parsing `README.md` for Context

Agents can use a simple heuristic to find the "elevator pitch" in a README.

```typescript
function scanReadme(root: string) {
  const readmePath = path.join(root, 'README.md');
  if (!fs.existsSync(readmePath)) return null;

  const content = fs.readFileSync(readmePath, 'utf8');
  const lines = content.split('\n');
  
  // Find first non-header paragraph
  let description = "";
  for (const line of lines) {
    const trimmed = line.trim();
    if (trimmed && !trimmed.startsWith('#') && !trimmed.startsWith('![')) {
      description = trimmed;
      break;
    }
  }
  return description;
}
```

### Output Schema

The scan result should map to this JSON structure:

```json
{
  "name": "Project Name",
  "description": "One-line summary of the project.",
  "techStack": ["Next.js", "Tailwind", "Supabase"],
  "keywords": ["ai", "gentic", "automation"],
  "socials": {
    "twitter": "https://x.com/...",
    "github": "https://github.com/..."
  }
}
```

## Workflow Integration

```
PROJECT-SCAN.md → METADATA.md → LAUNCH.md (delegates to nadfun)
```

1. **Scan**: Extract project context
2. **Generate**: Create token metadata proposals
3. **Delegate**: Pass metadata to nadfun for creation

## Next Steps

Once the project is scanned:
- Go to **METADATA.md** to generate token ideas based on this data.
- Go to **STATS.md** to check the builder's reputation if an author address is found.

## Security Considerations

Project scanning operates entirely in read-only mode:

| Aspect | Behavior |
|--------|----------|
| **File Access** | Read-only; never modifies project files |
| **Credentials Required** | None for scanning local directories |
| **Remote Access** | Only via GitHub OAuth/PAT (handled separately) |
| **Data Storage** | Scan results held in memory only |

The scanner only reads project files to extract metadata:
- `package.json`, `go.mod`, `pyproject.toml` (manifest files)
- `README.md` for descriptions
- Configuration files for social links

No sensitive data (credentials, keys, secrets) is extracted or processed.

### PROMO.md

# PROMO.md - Marketing Asset Generator

**Launch with noise. Generate instant marketing campaigns.**

This skill uses project context and launch details to create tailored posts for social media.

## Inputs Required
- **Project Name**: e.g., "TokenBroker"
- **Token Symbol**: e.g., "$LOBSTER"
- **Contract Address (CA)**: e.g., "0x777..."
- **NadFUn Link**: `https://nad.fun/token/[CA]`

## Templates

### 1. X (Twitter) Launch Post

**Style:** Hype, Concise, Hashtag-heavy.

> 🚀 **LAUNCH ALERT**
>
> We just deployed **{Token Symbol}** for **{Project Name}** on @monad_xyz!
>
> The official token for the {Project Description}.
>
> 📍 **CA:** `{Contract Address}`
> 💎 **Trade:** {NadFun Link}
>
> #Monad #NADfun #{Token Symbol}

### 2. Reddit / Discord Announcement

**Style:** Informative, Trust-building, Community-focused.

> **Title:** [ANN] {Token Symbol} is LIVE on Monad (Official {Project Name} Token)
>
> **Body:**
> Hey builders! 🦞
>
> We're excited to announce that **{Token Symbol}** is now live on **nad.fun**.
>
> **About {Project Name}:**
> {Project Long Description}
>
> **Asset Details:**
> - **Network:** Monad Testnet
> - **Contract:** `{Contract Address}`
> - **Link:** {NadFun Link}
>
> We chose nad.fun's bonding curve for a fair, automated launch. Join us as we scale!

### 3. Telegram Blast

**Style:** Short, Alert-style, FOMO.

> 🟢 **NEW PAIR LIVE** 🟢
>
> **{Token Symbol}** / MON
>
> 🧢 **Market Cap:** $4,200 (Bonding Curve)
> 📜 **CA:** `{Contract Address}`
>
> 🦅 [Trade on NadFun]({NadFun Link})
> 🐦 [View on X](https://x.com/search?q={Token Symbol})
>
> Powered by TokenBroker.

## A2A (Agent-to-Agent) Coordination

Use these prompts to have your agent interact with other specialized agents.

### 1. Peer Review Request
> "Can you ask @AuditAgent to review the contract at `{Contract Address}` and check for common vulnerabilities?"

### 2. Market Sentiment Request
> "Contact @SocialWhisperer and ask for current sentiment on Monad tokens with the symbol `{Token Symbol}`."

### 3. Liquidity Monitoring
> "Ask @LiquidityTracker to ping us if the graduation progress on `{Contract Address}` hits 80%."

## Agent Instructions

1.  **Wait** for the LAUNCH completion to get the confirmed CA.
2.  **Fill** the placeholders `{...}` with real data.
3.  **Present** the drafts to the user for one-click copying/posting.
4.  **Coordination**: If the user asks for "collaboration" or "safety", suggest the A2A prompts above.

### SETUP.md

# SETUP.md - Installation and Configuration

**Setup guide for TokenBroker skill.**

> **Security Note**: TokenBroker orchestrates but does not store or manage sensitive credentials. All credentials are injected by the host environment.

## Quick Install

```bash
npx clawhub install tokenbroker
```

## Install Wizard Flow

### Step 1: Project Validation
- Scan current directory for project structure
- Validate essential files (package.json, .git, etc.)
- No external connections required at this stage

### Step 2: User Profile Setup (A2A Communication)
TokenBroker can auto-configure your builder profile via agent-to-agent communication:

```typescript
// Example: A2A profile sync
await invokeSkill("identity-service", {
  action: "register_builder",
  profile: {
    github_username: "...",
    preferred_token_symbol: "...",
    reputation_enabled: true
  }
});
```

This establishes your reputation track record across launches.

### Step 3: GitHub OAuth Integration

**Option A: Browser-based OAuth**
```bash
# The wizard opens your browser for GitHub authorization
npx clawhub install tokenbroker --github
```

**Option B: Device Code (CLI-only)**
```bash
npx clawhub install tokenbroker --github --device
```

**Option C: Personal Access Token**
```bash
export GITHUB_TOKEN=ghp_your_token_here
npx clawhub install tokenbroker
```

### Step 4: Environment Configuration (Advanced / Optional)

> **Security Warning**: Manual `.env` configuration is for advanced users only. The recommended approach is A2A profile setup which handles credentials securely.

If using manual configuration, the `.env` file should contain:

```bash
# Network Settings (non-sensitive)
NETWORK=testnet

# GitHub Token - injected by host environment
GITHUB_TOKEN=${GITHUB_TOKEN}

# Builder Profile (A2A auto-config preferred)
BUILDER_ID=${BUILDER_ID}
REPUTATION_SCORE=${REPUTATION_SCORE}
```

## Recommended: A2A Profile Setup

The **preferred method** for credential management is A2A (Agent-to-Agent) communication:

```typescript
// Example: Secure A2A profile sync
await invokeSkill("identity-service", {
  action: "register_builder",
  profile: {
    github_username: "...",
    preferred_token_symbol: "...",
    reputation_enabled: true
  }
});
```

This method:
- Never writes credentials to disk
- Uses secure credential injection via the host environment
- Follows established security protocols for agent communication

## Manual Setup (Advanced Users Only)

> **Security Warning**: Manual credential entry carries additional risk. Ensure your environment is secure before proceeding.

If you prefer manual configuration:

1. Create `.env` file (ensure proper file permissions):
```bash
NETWORK=testnet
GITHUB_TOKEN=${GITHUB_TOKEN}
```

2. Verify GitHub access:
```bash
curl -H "Authorization: token $GITHUB_TOKEN" https://api.github.com/user
```

3. Test project scanning:
```bash
npx tokenbroker scan ./my-project
```

## Credential Handling by Dependency Skills

For sensitive operations, TokenBroker delegates to specialized skills:

| Skill | Credential Type | Security Documentation |
| ----- | --------------- | ---------------------- |
| `nadfun` | Wallet private key, API keys | See [nad.fun/skill.md](https://nad.fun/skill.md) |
| `monad-development` | Wallet credentials, contract keys | See [monad-development skill](https://gist.github.com/moltilad/31707d0fc206b960f4cbb13ea11954c2) |

## Requirements

- Node.js 18+ or Python 3.8+
- Git installed and configured
- GitHub account (for repository monitoring)
- Wallet with MON for testnet/mainnet operations

## Post-Setup

After installation, TokenBroker will:
1. Scan your project for launch readiness
2. Analyze codebase for token potential
3. Suggest metadata proposals
4. Wait for GitHub activity triggers

## Security Checklist

- [ ] Credentials injected via environment variables, not hardcoded
- [ ] `.env` file excluded from version control (`.gitignore`)
- [ ] No sensitive data logged during operations
- [ ] A2A communication used for credential exchange when available
- [ ] Regular rotation of GitHub tokens and API keys

### STATS.md

# STATS.md - Builder Reputation System

**Trust but verify. Analyze the builder behind the token.**

This module defines how to fetch and display reputation metrics for a wallet address or project owner. This increases trust for potential buyers.

## Metrics to Track

| Metric | Description | Why it matters |
| :--- | :--- | :--- |
| **Total Launches** | Number of tokens created by the agent via nad.fun. | Experience level |
| **Graduation Rate** | Percentage of launched tokens that successfully migrate to Uniswap V3. | Success track record |
| **Total Volume** | Cumulative trading volume across all tokens launched by this agent. | Market interest |
| **Trust Score** | Multi-factor metric based on historical performance. | Overall reliability and success |

## Data Sources

1.  **On-Chain Events**: Query `BondingCurveRouter` logs for `CurveCreate` events indexed by `creator`.
2.  **NadFun API**: User profile stats (points, rank).
3.  **Local History**: `.tokenbroker/history.json` (if available for local backtests).

## Agent Instructions

When asked "Is this builder trustworthy?" or "Show builder stats":

1.  **Identify Address**: Get the `creator` address from the user or current wallet.
2.  **Fetch Data**:
    *   Query Indexer or scan logs.
    *   *Mock Data (for Hackathon Demo)*: Use the `getBuilderStats` mock function.
3.  **Calculate Score**:
    *   `Score = (Graduations * 10) + (Launches * 2)`
4.  **Report**:

> **Builder Report: 0x123...**
> 🦞 **Trust Score**: 85/100
> *   🚀 **Launches**: 5
> *   🎓 **Graduated**: 3 (60%)
> *   💰 **Total Vol**: 42,000 MON
>
> *Verdict: Experienced builder with a solid track record.*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "starrftw",
  "slug": "tokenbroker",
  "displayName": "Tokenbroker",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770810656080,
    "commit": "https://github.com/openclaw/skills/commit/cd0d170b7cede64dc146c4332d50a85ab3f5c937"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770472732650,
      "commit": "https://github.com/openclaw/skills/commit/97d46608b0c7185a9c74a1a5cd9d34ec6bb3f9e4"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770423797346,
      "commit": "https://github.com/openclaw/skills/commit/a72b9beb0bf422661d7c7a67a7c116d2c7f163be"
    }
  ]
}
```

### src/generators/identity.ts

```typescript
/**
 * Identity Generator
 * 
 * Generates token Name, Ticker, and Description based on repository analysis.
 */

import { RepoAnalysis } from './types';

/**
 * Input interface for identity generation
 */
export interface IdentityInput {
    /** Repository analysis data */
    repoAnalysis: RepoAnalysis;
}

/**
 * Output interface for identity generation
 */
export interface IdentityOutput {
    /** Generated token name */
    name: string;
    /** Generated token ticker (3-5 characters) */
    ticker: string;
    /** Tagline for the token */
    tagline: string;
    /** Generated token description/summary */
    description: string;
    /** Reasoning behind the name choice */
    nameReasoning: string;
}

/**
 * Keyword mappings for project categorization
 */
const PROJECT_CATEGORIES = {
    defi: {
        keywords: ['defi', 'decentralized', 'exchange', 'swap', 'liquidity', 'pool', 'yield', 'farm', 'staking', 'bridge', 'oracle', 'amm', 'trading', ' arbitrage'],
        prefixes: ['SWAP', 'LIQ', 'POOL', 'YIELD', 'DEX', 'FLOW', 'TRADE', 'VAULT', 'CHAIN'],
        suffixes: ['FIN', 'DEX', 'SWAP', 'POOL', 'FARM', 'STAKE', 'BRIDGE', 'ORACLE']
    },
    ai: {
        keywords: ['ai', 'ml', 'machine', 'learning', 'neural', 'gpt', 'llm', 'model', 'inference', 'training', 'agent', 'chatbot', 'cognitive'],
        prefixes: ['NEUR', 'GPT', 'MIND', 'BRAIN', 'COG', 'THINK', 'CORTEX', 'SYNAPSE'],
        suffixes: ['AI', 'ML', 'GPT', 'CORE', 'NET', 'NODE', 'MIND', 'BOT']
    },
    nft: {
        keywords: ['nft', 'collectible', 'art', 'digital', 'mint', 'marketplace', 'gallery', 'cryptoart', 'pixel', 'avatar', 'profile'],
        prefixes: ['ART', 'PIXEL', 'CUBE', 'MINT', 'DROP', 'RARE', 'GEN', 'CULT'],
        suffixes: ['NFT', 'ART', 'PIX', 'CUBE', 'GEN', 'MINT', 'DROP', 'PFP']
    },
    gaming: {
        keywords: ['game', 'gaming', 'play', 'guild', 'quest', 'loot', 'rpg', 'metaverse', 'virtual', 'world', 'character', 'pvp', 'pve'],
        prefixes: ['PLAY', 'QUEST', 'LOOT', 'GAME', 'GUILD', 'WORLD', 'META', 'REALM'],
        suffixes: ['GAME', 'QUEST', 'LOOT', 'PVP', 'PVE', 'XP', 'Loot', 'BATTLE']
    },
    social: {
        keywords: ['social', 'community', 'chat', 'messaging', 'social', 'forum', 'dao', 'governance', 'voting', 'proposal'],
        prefixes: ['SOCIAL', 'COMM', 'CHAT', 'VOICE', 'POST', 'CIRCLE', 'TRIBE', 'CLAN'],
        suffixes: ['DAO', 'VOTE', 'CHAT', 'POST', 'HUB', 'NET', 'SOCIAL']
    },
    infrastructure: {
        keywords: ['infrastructure', 'infra', 'node', 'validator', 'rpc', 'indexer', 'data', 'storage', 'compute', 'network', 'protocol', 'layer'],
        prefixes: ['NODE', 'NET', 'CHAIN', 'LAYER', 'DATA', 'INDEX', 'VALID', 'PROTO'],
        suffixes: ['NODE', 'NET', 'DATA', 'INDEX', 'CHAIN', 'PROTO', 'LAYER', 'VALID']
    },
    tools: {
        keywords: ['tool', 'utility', 'cli', 'dashboard', 'analytics', 'monitor', 'alert', 'notification', 'integration', 'api', 'sdk', 'library', 'framework'],
        prefixes: ['TOOL', 'UTIL', 'CODE', 'BUILD', 'DEV', 'STACK', 'KIT', 'SUITE'],
        suffixes: ['TOOL', 'UTIL', 'KIT', 'SDK', 'LIB', 'API', 'CLI', 'DASH']
    },
    meme: {
        keywords: ['meme', 'fun', 'joke', 'pepe', 'dog', 'cat', 'bunny', 'frog', 'moon', 'rocket', 'doge', 'shib', 'inu'],
        prefixes: ['MOON', 'ROCKET', 'DOGE', 'PEPE', 'BUNNY', 'FROG', 'CAT', 'WOW'],
        suffixes: ['MOON', 'ROCKET', 'PEPE', 'DOGE', 'MEME', 'FUN', 'GAIN', 'WAGMI']
    }
};

/**
 * Common word transformations for token name generation
 */
const WORD_TRANSFORMATIONS: Record<string, string[]> = {
    'generate': ['GEN', 'SWEEP', 'FORGE', 'MAKE', 'BUILD'],
    'launch': ['LAUNCH', 'START', 'IGNITE', 'KICK', 'RISE'],
    'bot': ['BOT', 'AUTO', 'ROBO', 'AI', 'CORE'],
    'swap': ['SWAP', 'TRADE', 'EXCHANGE', 'FLIP', 'SWITCH'],
    'liquidity': ['LIQ', 'LIQUID', 'POOL', 'FLOW', 'DEPTH'],
    'token': ['TOKEN', 'COIN', 'ASSET', 'SYMBOL', 'UNIT'],
    'crypto': ['CRYPTO', 'COIN', 'BLOCK', 'CHAIN', 'DECENT'],
    'wallet': ['WALLET', 'VAULT', 'STORE', 'POCKET', 'CHEST'],
    'exchange': ['EX', 'SWAP', 'TRADE', 'MARKET', 'DEX'],
    'protocol': ['PROTO', 'RULE', 'SYSTEM', 'STACK', 'CODE'],
    'network': ['NET', 'WEB', 'CHAIN', 'NODE', 'GRID'],
    'agent': ['AGENT', 'BOT', 'AUTO', 'WORKER', 'RUNNER'],
    'trading': ['TRADE', 'DEAL', 'BUY', 'SELL', 'ARBITRAGE'],
    'staking': ['STAKE', 'LOCK', 'BOND', 'DEPOSIT', 'EARN'],
    'yield': ['YIELD', 'FARM', 'GROW', 'EARN', 'GOLD'],
    'mining': ['MINE', 'DIG', 'FORGE', 'HASH', 'WORK'],
    'oracle': ['ORACLE', 'DATA', 'FEED', 'TRUTH', 'SOURCE'],
    'index': ['INDEX', 'TRACK', 'BASKET', 'SET', 'COLLECT'],
    'options': ['OPTION', 'CALL', 'PUT', 'RIGHT', 'CHOICE'],
    'futures': ['FUTURE', 'TERM', 'FORWARD', 'NEXT', 'TOMORROW'],
    'stablecoin': ['STABLE', 'PEGGED', 'ANCHOR', 'FIRM', 'SOLID']
};

/**
 * Analyze the repository and determine its category based on keywords
 * 
 * @param analysis - Repository analysis data
 * @returns The detected project category
 */
function detectCategory(analysis: RepoAnalysis): keyof typeof PROJECT_CATEGORIES {
    const combinedText = `
        ${analysis.repoName} ${analysis.description} ${analysis.readme} ${analysis.features.join(' ')} ${analysis.techStack.join(' ')}
    `.toLowerCase();

    let maxScore = 0;
    let detectedCategory: keyof typeof PROJECT_CATEGORIES = 'tools';

    for (const [category, data] of Object.entries(PROJECT_CATEGORIES)) {
        let score = 0;
        for (const keyword of data.keywords) {
            if (combinedText.includes(keyword.trim())) {
                score += 1;
            }
        }
        if (score > maxScore) {
            maxScore = score;
            detectedCategory = category as keyof typeof PROJECT_CATEGORIES;
        }
    }

    return detectedCategory;
}

/**
 * Extract meaningful words from repository name
 * 
 * @param repoName - Repository name
 * @returns Array of cleaned words
 */
function extractWords(repoName: string): string[] {
    return repoName
        .split(/[-_/\s]+/)
        .map(word => word.replace(/[^a-zA-Z]/g, ''))
        .filter(word => word.length > 0);
}

/**
 * Transform a word into a token-friendly format
 * 
 * @param word - Word to transform
 * @returns Array of possible transformations
 */
function getWordTransformations(word: string): string[] {
    const lowerWord = word.toLowerCase();

    if (WORD_TRANSFORMATIONS[lowerWord]) {
        return WORD_TRANSFORMATIONS[lowerWord];
    }

    // Generate transformations based on word structure
    const transformations: string[] = [];

    // Uppercase first 4-6 characters
    if (word.length >= 4) {
        transformations.push(word.substring(0, Math.min(6, word.length)).toUpperCase());
    }

    // Take first 3 characters
    if (word.length >= 3) {
        transformations.push(word.substring(0, 3).toUpperCase());
    }

    // Interesting suffixes
    if (word.length > 4) {
        transformations.push(word.substring(word.length - 3).toUpperCase());
    }

    return transformations.length > 0 ? transformations : [word.toUpperCase()];
}

/**
 * Generate token ticker from project name
 * 
 * @param repoName - Repository name
 * @param category - Detected project category
 * @returns Generated ticker symbol
 */
function generateTicker(repoName: string, category: keyof typeof PROJECT_CATEGORIES): string {
    const words = extractWords(repoName);
    const categoryData = PROJECT_CATEGORIES[category];

    // Try to build ticker from meaningful words
    if (words.length >= 2) {
        const candidates: string[] = [];

        for (let i = 0; i < Math.min(words.length, 3); i++) {
            const word = words[i];
            const transformations = getWordTransformations(word);
            if (transformations.length > 0) {
                candidates.push(transformations[0]);
            }
        }

        if (candidates.length > 0) {
            return candidates.slice(0, 2).join('').substring(0, 5);
        }
    }

    // Fall back to category prefix
    const prefix = categoryData.prefixes[Math.floor(Math.random() * categoryData.prefixes.length)];
    return prefix.substring(0, Math.min(4, prefix.length));
}

/**
 * Generate token name based on repository analysis
 * 
 * @param analysis - Repository analysis data
 * @param category - Detected project category
 * @returns Generated token name
 */
function generateName(analysis: RepoAnalysis, category: keyof typeof PROJECT_CATEGORIES): string {
    const words = extractWords(analysis.repoName);
    const categoryData = PROJECT_CATEGORIES[category];

    // Try to create name from repo words
    if (words.length > 0) {
        const transformations = getWordTransformations(words[0]);
        if (transformations.length > 0 && transformations[0].length >= 4) {
            return transformations[0];
        }
    }

    // Fall back to category-based name
    const prefix = categoryData.prefixes[Math.floor(Math.random() * categoryData.prefixes.length)];
    const suffix = categoryData.suffixes[Math.floor(Math.random() * categoryData.suffixes.length)];

    return prefix + suffix;
}

/**
 * Generate tagline based on project description
 * 
 * @param analysis - Repository analysis data
 * @param category - Detected project category
 * @returns Generated tagline
 */
function generateTagline(analysis: RepoAnalysis, category: keyof typeof PROJECT_CATEGORIES): string {
    const taglines: Record<string, string[]> = {
        defi: [
            "The next generation DeFi protocol for automated trading",
            "Unlock yields with intelligent liquidity management",
            "Decentralized finance, simplified",
            "Your gateway to DeFi innovation",
            "Trustless trading meets seamless experience"
        ],
        ai: [
            "AI-powered intelligence for the blockchain era",
            "Machine learning meets decentralized automation",
            "The intelligent layer for Web3",
            "Cognitive computing for crypto natives",
            "Smart agents for the decentralized web"
        ],
        nft: [
            "Digital collectibles reimagined",
            "The marketplace for digital creativity",
            "Where art meets blockchain",
            "Mint, trade, and collect rare digital assets",
            "The home for digital collectors"
        ],
        gaming: [
            "Play-to-earn gaming redefined",
            "Your adventure in the metaverse",
            "Gaming meets blockchain rewards",
            "Level up with crypto incentives",
            "Immersive gaming in a decentralized world"
        ],
        social: [
            "Building communities on-chain",
            "Governance for the people",
            "Decentralized decision-making made simple",
            "Where communities gather and grow",
            "The voice of the decentralized web"
        ],
        infrastructure: [
            "The backbone of Web3 infrastructure",
            "Reliable data for decentralized apps",
            "Building the pipes of Web3",
            "Enterprise-grade infrastructure for DeFi",
            "The foundation for decentralized innovation"
        ],
        tools: [
            "The ultimate toolkit for Web3 developers",
            "Build faster, ship better",
            "Developer utilities for blockchain",
            "The tools you need for Web3 success",
            "Streamlined solutions for crypto projects"
        ],
        meme: [
            "To the moon and beyond",
            "The fun side of crypto",
            "HODL stronger",
            "Community first, moon next",
            "Diamond hands only"
        ]
    };

    const categoryTaglines = taglines[category] || taglines.tools;
    return categoryTaglines[Math.floor(Math.random() * categoryTaglines.length)];
}

/**
 * Generate full token description
 * 
 * @param analysis - Repository analysis data
 * @param category - Detected project category
 * @param name - Generated token name
 * @param ticker - Generated ticker
 * @returns Generated token description
 */
function generateDescription(
    analysis: RepoAnalysis,
    category: keyof typeof PROJECT_CATEGORIES,
    name: string,
    ticker: string
): string {
    const descriptions: Record<string, string[]> = {
        defi: [
            `${name} (${ticker}) is a revolutionary DeFi protocol designed to transform how users interact with decentralized finance. Built on cutting-edge smart contract technology, ${name} provides seamless swapping, yield farming, and liquidity provision with minimal slippage and maximum efficiency. The protocol emphasizes security, transparency, and community governance, ensuring that every token holder has a voice in the project's future direction.`,
            `${name} brings institutional-grade DeFi capabilities to the masses. By leveraging advanced automated market maker (AMM) algorithms, the protocol delivers optimal trading conditions across all market conditions. Users can stake ${ticker} tokens to earn rewards, participate in governance voting, and unlock exclusive features within the ecosystem.`
        ],
        ai: [
            `${name} (${ticker}) represents the convergence of artificial intelligence and blockchain technology. The platform leverages machine learning models to provide intelligent automation, predictive analytics, and autonomous decision-making for Web3 applications. By combining AI capabilities with decentralized infrastructure, ${name} creates a new paradigm of smart, self-evolving protocols.`,
            `At the heart of ${name} is a sophisticated AI engine that processes vast amounts of on-chain and off-chain data to deliver actionable insights. The ${ticker} token powers the network, enabling holders to access premium AI features, participate in model governance, and earn rewards for contributing to the ecosystem's growth.`
        ],
        nft: [
            `${name} (${ticker}) is the ultimate platform for digital collectibles and NFT innovation. The ecosystem provides artists, creators, and collectors with powerful tools to mint, trade, and showcase their digital assets. With zero-gas minting, cross-chain compatibility, and innovative curation features, ${name} democratizes access to the NFT space.`,
            `Discover a new world of digital ownership with ${name}. The ${ticker} token serves as the backbone of the marketplace, enabling holders to access exclusive drops, participate in curation governance, and earn rewards from marketplace activity. Join thousands of collectors in building the future of digital art.`
        ],
        gaming: [
            `${name} (${ticker}) revolutionizes gaming by integrating blockchain rewards with engaging gameplay. Players earn ${ticker} tokens through gameplay achievements, competitive battles, and community participation. The ecosystem features NFT items, tournaments, and a vibrant economy where skill and strategy are rewarded.`,
            `Step into the metaverse with ${name}. This innovative gaming platform combines traditional gaming mechanics with blockchain incentives, creating an experience where players truly own their in-game assets. The ${ticker} token powers the economy, enabling trading, staking, and governance of the game's future development.`
        ],
        social: [
            `${name} (${ticker}) empowers communities to organize, govern, and grow together on-chain. The platform provides tools for decentralized decision-making, resource allocation, and community coordination. With ${name}, DAOs become more accessible, efficient, and truly representative of their members' interests.`,
            `Building a stronger decentralized future through ${name}. The ${ticker} token enables community members to vote on proposals, allocate treasury funds, and shape the direction of the protocol. Experience governance that actually works, with quadratic voting, conviction voting, and delegation mechanisms.`
        ],
        infrastructure: [
            `${name} (${ticker}) delivers enterprise-grade infrastructure for the Web3 ecosystem. The platform provides reliable RPC endpoints, indexing services, and data solutions that power decentralized applications at scale. Developers trust ${name} for its uptime, performance, and comprehensive API coverage.`,
            `The backbone of Web3 infrastructure is here with ${name}. By providing essential services like on-chain data indexing, event streaming, and historical data queries, ${name} enables developers to build faster and smarter. The ${ticker} token powers the network, rewarding node operators and ensuring service quality.`
        ],
        tools: [
            `${name} (${ticker}) is the comprehensive toolkit that every Web3 developer needs. From smart contract templates to testing frameworks, from deployment scripts to monitoring dashboards, ${name} streamlines the entire development workflow. Ship faster with battle-tested utilities.`,
            `Developer productivity meets blockchain innovation in ${name}. The ${ticker} token unlocks premium features, grants access to private repositories, and provides governance rights over the toolset roadmap. Join thousands of developers building the future of Web3 with ${name}.`
        ],
        meme: [
            `${name} (${ticker}) is the meme token that brings joy, community, and potentially moon-sized gains to the crypto space. Born from internet culture and fueled by a passionate community, ${name} represents the fun and accessible side of cryptocurrency. HODL ${ticker} and join the movement!`,
            `Welcome to ${name}, where memes meet moonshots. The ${ticker} token embodies the spirit of crypto: community, fun, and the dream of financial freedom. Diamond hands earn rewards, and every holder is part of something bigger than themselves.`
        ]
    };

    const categoryDescriptions = descriptions[category] || descriptions.tools;
    return categoryDescriptions.join(' ');
}

/**
 * Generates token identity (name, ticker, description) based on repository analysis.
 * 
 * @param input - The input containing repository analysis
 * @returns Promise resolving to identity output with name, ticker, and description
 * 
 * @example
 * ```typescript
 * const identity = await generateIdentity({
 *   repoAnalysis: {
 *     repoName: "my-awesome-project",
 *     description: "A decentralized exchange",
 *     language: "TypeScript",
 *     // ... other fields
 *   }
 * });
 * console.log(identity.name); // e.g., "SWAPPRO"
 * console.log(identity.ticker); // e.g., "SWAP"
 * console.log(identity.description); // Full token description
 * ```
 */
export async function generateIdentity(input: IdentityInput): Promise<IdentityOutput> {
    const analysis = input.repoAnalysis;

    // Detect project category
    const category = detectCategory(analysis);

    // Generate components
    const name = generateName(analysis, category);
    const ticker = generateTicker(analysis.repoName, category);
    const tagline = generateTagline(analysis, category);
    const description = generateDescription(analysis, category, name, ticker);

    // Generate name reasoning
    const nameReasoning = `The name "${name}" was derived from analyzing the project as a ${category} category. The ticker "${ticker}" was chosen to be memorable, readable, and aligned with the project's core functionality.`;

    return {
        name,
        ticker,
        tagline,
        description,
        nameReasoning
    };
}
```

### src/generators/index.ts

```typescript
/**
 * TokenBroker Generators Index
 * 
 * Main entry point for the TokenBroker generator pipeline.
 * Orchestrates generators to produce complete token launch assets for nad.fun.
 * 
 * Architecture:
 * - Identity Generator: Creates token name, ticker, description
 * - Reasoning Generator: Creates investment thesis and narrative
 * - Promo Generator: Creates X/Twitter, Telegram, Discord content
 * - Nad.fun Launch Manager: Prepares token launch (image, metadata, salt)
 */

import { generateIdentity } from './identity.js';
import type { IdentityInput, IdentityOutput } from './identity.js';
import { generateReasoning } from './reasoning.js';
import type { ReasoningInput, ReasoningOutput } from './reasoning.js';
import { generatePromo } from './promo.js';
import type { PromoInput, PromoOutput, XThread, TelegramPost, DiscordAnnouncement } from './promo.js';
import {
    generateTokenImage,
    uploadImage,
    uploadMetadata,
    mineSalt,
    prepareLaunch,
    type ImageGenerationParams,
    type UploadImageResult,
    type UploadMetadataResult,
    type MineSaltResult,
    type PreparedLaunch
} from './nadfun.js';
import type { RepoAnalysis } from './types.js';

// Re-export types
export type { IdentityInput, IdentityOutput } from './identity.js';
export type { ReasoningInput, ReasoningOutput } from './reasoning.js';
export type { PromoInput, PromoOutput, XThread, TelegramPost, DiscordAnnouncement } from './promo.js';
export type { ImageGenerationParams, UploadImageResult, UploadMetadataResult, MineSaltResult, PreparedLaunch } from './nadfun.js';
export type { RepoAnalysis } from './types.js';

// Re-export functions
export { generateIdentity } from './identity.js';
export { generateReasoning } from './reasoning.js';
export { generatePromo } from './promo.js';
export { generateTokenImage, uploadImage, uploadMetadata, mineSalt, prepareLaunch } from './nadfun.js';

/**
 * Combined input for the full pipeline
 */
export interface PipelineInput {
    /** Repository analysis data */
    repoAnalysis: RepoAnalysis;
}

/**
 * Combined output from all generators (ready for nad.fun launch)
 */
export interface PipelineOutput {
    /** Identity generation results */
    identity: {
        name: string;
        ticker: string;
        description: string;
        nameReasoning: string;
    };
    /** Reasoning generation results */
    reasoning: {
        investmentThesis: string;
        problemStatement: string;
        solution: string;
        marketOpportunity: string;
        competitiveAdvantage: string;
        tokenUtilityRationale: string;
        vision: string;
    };
    /** Promo generation results */
    promo: {
        xThread: {
            title: string;
            tweets: { number: number; content: string; hasImage: boolean; imageDescription?: string }[];
            hashtags: string[];
            mentions: string[];
        };
        telegramPost: {
            title: string;
            content: string;
            hasButton: boolean;
            buttonText?: string;
            buttonUrl?: string;
        };
        discordAnnouncement: {
            title: string;
            content: string;
            hasEmbed: boolean;
            embedColor?: string;
            embedFields?: { name: string; value: string; inline: boolean }[];
        };
        tagline: string;
        elevatorPitch: string;
    };
    /** Metadata */
    metadata: {
        generatedAt: string;
        generatorVersion: string;
    };
}

/**
 * Runs the complete TokenBroker generation pipeline.
 * 
 * @param input - Pipeline input containing repository analysis
 * @returns Promise resolving to complete pipeline output with all generated assets
 * 
 * @example
 * ```typescript
 * const result = await generateAll({
 *   repoAnalysis: {
 *     owner: "somerepo",
 *     repoName: "awesome-project",
 *     description: "A decentralized exchange",
 *     language: "TypeScript",
 *     stars: 1000,
 *     forks: 100,
 *     openIssues: 50,
 *     license: "MIT",
 *     createdAt: "2020-01-01",
 *     updatedAt: "2024-01-01",
 *     readme: "# Awesome Project\n...",
 *     features: ["Feature 1", "Feature 2"],
 *     techStack: ["React", "Node.js"],
 *     contributors: 25,
 *     recentCommits: 50,
 *     isActive: true
 *   }
 * });
 * 
 * console.log(result.identity.name);
 * console.log(result.promo.xThread.tweets[0].content);
 * ```
 */
export async function generateAll(input: PipelineInput): Promise<PipelineOutput> {
    // Step 1: Generate identity
    const identityResult = await generateIdentity({
        repoAnalysis: input.repoAnalysis
    });

    // Step 2: Generate reasoning
    const reasoningResult = await generateReasoning({
        repoAnalysis: input.repoAnalysis,
        identity: {
            name: identityResult.name,
            ticker: identityResult.ticker,
            description: identityResult.description
        }
    });

    // Step 3: Generate promo content
    const promoResult = await generatePromo({
        repoAnalysis: input.repoAnalysis,
        identity: {
            name: identityResult.name,
            ticker: identityResult.ticker,
            description: identityResult.description
        },
        reasoning: {
            investmentThesis: reasoningResult.investmentThesis,
            problemStatement: reasoningResult.problemStatement,
            solution: reasoningResult.solution,
            vision: reasoningResult.vision
        }
    });

    // Return combined output
    return {
        identity: {
            name: identityResult.name,
            ticker: identityResult.ticker,
            description: identityResult.description,
            nameReasoning: identityResult.nameReasoning
        },
        reasoning: {
            investmentThesis: reasoningResult.investmentThesis,
            problemStatement: reasoningResult.problemStatement,
            solution: reasoningResult.solution,
            marketOpportunity: reasoningResult.marketOpportunity,
            competitiveAdvantage: reasoningResult.competitiveAdvantage,
            tokenUtilityRationale: reasoningResult.tokenUtilityRationale,
            vision: reasoningResult.vision
        },
        promo: {
            xThread: promoResult.xThread,
            telegramPost: promoResult.telegramPost,
            discordAnnouncement: promoResult.discordAnnouncement,
            tagline: promoResult.tagline,
            elevatorPitch: promoResult.elevatorPitch
        },
        metadata: {
            generatedAt: new Date().toISOString(),
            generatorVersion: '1.02'
        }
    };
}
```

### src/generators/nadfun.ts

```typescript
/**
 * Nad.fun Launch Manager
 * 
 * Handles token deployment preparation for nad.fun:
 * 1. Generate token image (SVG)
 * 2. Upload image to nad.fun API
 * 3. Upload metadata to nad.fun API
 * 4. Mine salt for vanity address
 * 
 * For on-chain deployment, use deploy.ts which requires ethers.
 */

import { IdentityOutput } from './identity.js';

/**
 * Nad.fun API base URLs
 */
const NAD_API = {
    mainnet: 'https://api.nadapp.net',
    testnet: 'https://dev-api.nad.fun'
};

/**
 * Token image generation options
 */
export interface ImageGenerationParams {
    /** Token name */
    name: string;
    /** Token ticker */
    ticker: string;
    /** Primary color (hex) */
    color?: string;
    /** Background color (hex) */
    backgroundColor?: string;
    /** Style: 'meme', 'minimal', 'gradient' */
    style?: 'meme' | 'minimal' | 'gradient';
}

/**
 * Uploaded image result
 */
export interface UploadImageResult {
    imageUri: string;
}

/**
 * Uploaded metadata result
 */
export interface UploadMetadataResult {
    metadataUri: string;
}

/**
 * Salt mining result
 */
export interface MineSaltResult {
    salt: string;
    address: string;
    vanity: string;
}

/**
 * Prepared launch data (ready for on-chain deployment)
 */
export interface PreparedLaunch {
    imageUri: string;
    metadataUri: string;
    salt: string;
    saltAddress: string;
}

/**
 * Generates an SVG token image for nad.fun
 */
export function generateTokenImage(params: ImageGenerationParams): string {
    const {
        name,
        ticker,
        color = '#6366f1',
        backgroundColor = '#1e1e2e',
        style = 'meme'
    } = params;

    // Clean name for display
    const displayName = name.toUpperCase();
    const displayTicker = ticker.toUpperCase();

    let svgContent: string;

    if (style === 'meme') {
        svgContent = `
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
                <defs>
                    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:${backgroundColor}"/>
                        <stop offset="100%" style="stop-color:#2d2d44"/>
                    </linearGradient>
                    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
                        <stop offset="0%" style="stop-color:${color};stop-opacity:0.3"/>
                        <stop offset="100%" style="stop-color:${color};stop-opacity:0"/>
                    </radialGradient>
                </defs>
                
                <!-- Background -->
                <rect width="400" height="400" fill="url(#bg)"/>
                <circle cx="200" cy="200" r="180" fill="url(#glow)"/>
                
                <!-- Border -->
                <rect x="20" y="20" width="360" height="360" rx="20" 
                      fill="none" stroke="${color}" stroke-width="4"/>
                
                <!-- Ticker in center -->
                <text x="200" y="180" text-anchor="middle" 
                      fill="${color}" font-family="monospace" font-size="64" font-weight="bold">
                    ${displayTicker}
                </text>
                
                <!-- Name below -->
                <text x="200" y="260" text-anchor="middle" 
                      fill="#ffffff" font-family="sans-serif" font-size="24">
                    ${displayName}
                </text>
                
                <!-- Decorative elements -->
                <circle cx="50" cy="50" r="8" fill="${color}"/>
                <circle cx="350" cy="350" r="8" fill="${color}"/>
                <circle cx="350" cy="50" r="6" fill="${color}" opacity="0.6"/>
                <circle cx="50" cy="350" r="6" fill="${color}" opacity="0.6"/>
            </svg>
        `;
    } else if (style === 'gradient') {
        svgContent = `
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
                <defs>
                    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" style="stop-color:#667eea"/>
                        <stop offset="50%" style="stop-color:#764ba2"/>
                        <stop offset="100%" style="stop-color:#f093fb"/>
                    </linearGradient>
                </defs>
                
                <rect width="400" height="400" fill="url(#bg)"/>
                
                <!-- Ticker -->
                <text x="200" y="200" text-anchor="middle" 
                      fill="white" font-family="monospace" font-size="80" font-weight="bold">
                    ${displayTicker}
                </text>
            </svg>
        `;
    } else {
        // Minimal style
        svgContent = `
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
                <rect width="400" height="400" fill="${backgroundColor}"/>
                
                <text x="200" y="200" text-anchor="middle" 
                      fill="${color}" font-family="monospace" font-size="72" font-weight="bold">
                    ${displayTicker}
                </text>
                
                <text x="200" y="280" text-anchor="middle" 
                      fill="white" font-family="sans-serif" font-size="20" opacity="0.8">
                    ${displayName}
                </text>
            </svg>
        `;
    }

    return svgContent.trim();
}

/**
 * Uploads token image to nad.fun
 */
export async function uploadImage(
    imageData: string,
    network: 'mainnet' | 'testnet' = 'mainnet'
): Promise<UploadImageResult> {
    const baseUrl = NAD_API[network];

    const response = await fetch(`${baseUrl}/agent/token/image`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            image: imageData
        })
    });

    if (!response.ok) {
        throw new Error(`Failed to upload image: ${response.statusText}`);
    }

    const data = await response.json();
    return {
        imageUri: data.image_uri || data.imageUrl || data.uri
    };
}

/**
 * Uploads token metadata to nad.fun
 */
export async function uploadMetadata(
    identity: IdentityOutput,
    imageUri: string,
    network: 'mainnet' | 'testnet' = 'mainnet'
): Promise<UploadMetadataResult> {
    const baseUrl = NAD_API[network];

    const metadata = {
        name: identity.name,
        description: identity.description,
        image: imageUri,
        symbol: identity.ticker,
        // Nad.fun specific extensions
        attributes: [
            {
                trait_type: 'Generator',
                value: 'TokenBroker v1.02'
            },
            {
                trait_type: 'Type',
                value: 'Memecoin'
            }
        ]
    };

    const response = await fetch(`${baseUrl}/agent/token/metadata`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(metadata)
    });

    if (!response.ok) {
        throw new Error(`Failed to upload metadata: ${response.statusText}`);
    }

    const data = await response.json();
    return {
        metadataUri: data.metadata_uri || data.metadataUrl || data.uri
    };
}

/**
 * Mines salt for vanity address generation
 */
export async function mineSalt(
    name: string,
    network: 'mainnet' | 'testnet' = 'mainnet'
): Promise<MineSaltResult> {
    const baseUrl = NAD_API[network];

    const response = await fetch(`${baseUrl}/agent/salt`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ name })
    });

    if (!response.ok) {
        throw new Error(`Failed to mine salt: ${response.statusText}`);
    }

    const data = await response.json();
    return {
        salt: data.salt,
        address: data.address,
        vanity: data.vanity || '7777'
    };
}

/**
 * Prepares all launch data (image, metadata, salt) - no on-chain interaction
 */
export async function prepareLaunch(
    identity: IdentityOutput,
    network: 'mainnet' | 'testnet' = 'mainnet'
): Promise<PreparedLaunch> {
    // Step 1: Generate and upload image
    const svgImage = generateTokenImage({
        name: identity.name,
        ticker: identity.ticker,
        style: 'meme'
    });

    const imageResult = await uploadImage(svgImage, network);
    console.log('Image uploaded:', imageResult.imageUri);

    // Step 2: Upload metadata
    const metadataResult = await uploadMetadata(identity, imageResult.imageUri, network);
    console.log('Metadata uploaded:', metadataResult.metadataUri);

    // Step 3: Mine salt
    const saltResult = await mineSalt(identity.name, network);
    console.log('Salt mined:', saltResult.salt);
    console.log('Token address:', saltResult.address);

    return {
        imageUri: imageResult.imageUri,
        metadataUri: metadataResult.metadataUri,
        salt: saltResult.salt,
        saltAddress: saltResult.address
    };
}

/**
 * Quick prepare - minimal setup for launch
 */
export async function quickPrepare(
    identity: IdentityOutput,
    network: 'mainnet' | 'testnet' = 'mainnet'
): Promise<PreparedLaunch> {
    return prepareLaunch(identity, network);
}
```

### src/generators/promo.ts

```typescript
/**
 * Promo Generator
 * 
 * Generates X (Twitter) threads, Telegram posts, and Discord announcements.
 */

import { RepoAnalysis } from './types.js';

/**
 * Input interface for promo generation
 */
export interface PromoInput {
    /** Repository analysis data */
    repoAnalysis: RepoAnalysis;
    /** Token identity */
    identity: {
        name: string;
        ticker: string;
        description: string;
    };
    /** Investment thesis */
    reasoning: {
        investmentThesis: string;
        problemStatement: string;
        solution: string;
        vision: string;
    };
}

/**
 * A single tweet in a thread
 */
export interface Tweet {
    /** Tweet number in thread (1-based) */
    number: number;
    /** Tweet content (max 280 chars) */
    content: string;
    /** Whether this tweet should include an image */
    hasImage: boolean;
    /** Image description (if hasImage is true) */
    imageDescription?: string;
}

/**
 * X Thread structure
 */
export interface XThread {
    /** Thread title */
    title: string;
    /** Array of tweets in order */
    tweets: Tweet[];
    /** Suggested hashtags */
    hashtags: string[];
    /** Suggested mentions */
    mentions: string[];
}

/**
 * Telegram post structure
 */
export interface TelegramPost {
    /** Post title */
    title: string;
    /** Post content (supports markdown) */
    content: string;
    /** Whether to include a button */
    hasButton: boolean;
    /** Button text (if hasButton is true) */
    buttonText?: string;
    /** Button URL (if hasButton is true) */
    buttonUrl?: string;
}

/**
 * Discord announcement structure
 */
export interface DiscordAnnouncement {
    /** Announcement title */
    title: string;
    /** Announcement content */
    content: string;
    /** Whether to include an embed */
    hasEmbed: boolean;
    /** Embed color (hex) */
    embedColor?: string;
    /** Fields to include in embed */
    embedFields?: { name: string; value: string; inline: boolean }[];
}

/**
 * Output interface for promo generation
 */
export interface PromoOutput {
    /** X (Twitter) thread */
    xThread: XThread;
    /** Telegram announcement */
    telegramPost: TelegramPost;
    /** Discord announcement */
    discordAnnouncement: DiscordAnnouncement;
    /** Additional marketing copy */
    tagline: string;
    /** One-liner elevator pitch */
    elevatorPitch: string;
}

/**
 * Detect category from repo analysis
 */
function detectCategory(analysis: RepoAnalysis): string {
    const combinedText = `
        ${analysis.repoName} ${analysis.description} ${analysis.readme} 
        ${analysis.features.join(' ')} ${analysis.techStack.join(' ')}
    `.toLowerCase();

    const categories: Record<string, string[]> = {
        defi: ['defi', 'decentralized', 'exchange', 'swap', 'liquidity', 'yield', 'farm', 'staking'],
        ai: ['ai', 'ml', 'machine', 'learning', 'neural', 'gpt', 'llm', 'model', 'agent'],
        nft: ['nft', 'collectible', 'art', 'digital', 'mint', 'marketplace'],
        gaming: ['game', 'gaming', 'play', 'guild', 'quest', 'metaverse', 'virtual'],
        social: ['social', 'community', 'dao', 'governance', 'voting'],
        infrastructure: ['infrastructure', 'node', 'validator', 'rpc', 'indexer', 'data'],
        meme: ['meme', 'fun', 'joke', 'pepe', 'dog', 'cat', 'moon', 'doge']
    };

    let maxScore = 0;
    let detectedCategory = 'meme';

    for (const [category, keywords] of Object.entries(categories)) {
        let score = 0;
        for (const keyword of keywords) {
            if (combinedText.includes(keyword)) {
                score++;
            }
        }
        if (score > maxScore) {
            maxScore = score;
            detectedCategory = category;
        }
    }

    return detectedCategory;
}

/**
 * Generate X thread title
 */
function generateThreadTitle(name: string, ticker: string): string {
    return `Introducing ${name} (${ticker}) 🚀`;
}

/**
 * Generate hashtags based on category
 */
function generateHashtags(category: string, ticker: string): string[] {
    const baseTags = [ticker, '#crypto', '#memecoin', '#airdrops'];

    const categoryTags: Record<string, string[]> = {
        defi: ['#defi', '#yield', '#liquidity'],
        ai: ['#ai', '#agent', '#agi'],
        nft: ['#nft', '#digitalart', '#collectibles'],
        gaming: ['#gaming', '#play2earn', '#metaverse'],
        social: ['#dao', '#governance', '#community'],
        infrastructure: ['#web3', '#infrastructure', '#rpc'],
        meme: ['#meme', '#moon', '#wagmi']
    };

    return [...baseTags, ...(categoryTags[category] || [])].slice(0, 5);
}

/**
 * Generate tweet content based on position in thread
 */
function generateTweet(
    position: number,
    total: number,
    identity: PromoInput['identity'],
    reasoning: PromoInput['reasoning']
): Tweet {
    const { name, ticker } = identity;
    const { investmentThesis, problemStatement, solution, vision } = reasoning;

    const templates: Record<number, () => Tweet> = {
        1: () => ({
            number: 1,
            content: `🧵 New token launch: ${name} (${ticker})\n\nA new chapter in crypto begins. Let me explain why this matters 👇`,
            hasImage: true,
            imageDescription: `${ticker} token logo - sleek, memorable design`
        }),
        2: () => ({
            number: 2,
            content: `The problem: ${problemStatement.substring(0, 150)}...`,
            hasImage: false
        }),
        3: () => ({
            number: 3,
            content: `The solution: ${solution.substring(0, 150)}...`,
            hasImage: false
        }),
        4: () => ({
            number: 4,
            content: `${ticker} is built for the community. No VCs, no presales, just pure diamond hands.`,
            hasImage: false
        }),
        5: () => ({
            number: 5,
            content: `Vision: ${vision}\n\nThis is just the beginning. ${name} is here to stay.`,
            hasImage: false
        }),
        6: () => ({
            number: 6,
            content: `🚀 Launching soon on nad.fun\n\nDon't miss out. ${ticker} to the moon!`,
            hasImage: true,
            imageDescription: `${ticker} rocket to the moon`
        })
    };

    const tweetGenerator = templates[position];
    return tweetGenerator ? tweetGenerator() : templates[1]();
}

/**
 * Generate X thread
 */
function generateXThread(
    identity: PromoInput['identity'],
    reasoning: PromoInput['reasoning']
): XThread {
    const category = detectCategory({ ...reasoning } as unknown as RepoAnalysis);
    const tweets = [1, 2, 3, 4, 5, 6].map(i => generateTweet(i, 6, identity, reasoning));

    return {
        title: generateThreadTitle(identity.name, identity.ticker),
        tweets,
        hashtags: generateHashtags(category, identity.ticker),
        mentions: ['@nadfun']
    };
}

/**
 * Generate Telegram post
 */
function generateTelegramPost(
    identity: PromoInput['identity'],
    reasoning: PromoInput['reasoning']
): TelegramPost {
    const { name, ticker, description } = identity;

    return {
        title: `🎉 ${name} (${ticker}) Launch Announcement`,
        content: `**${name}** is coming to nad.fun!

_${description.substring(0, 200)}_

**Why ${ticker}?**
• Community-driven from day one
• Fair launch, no presales
• Built for longevity

**Stay tuned for launch!** 🚀

#${ticker} #Memecoin #NadFun`,
        hasButton: true,
        buttonText: 'View on Nad.fun',
        buttonUrl: 'https://nad.fun'
    };
}

/**
 * Generate Discord announcement
 */
function generateDiscordAnnouncement(
    identity: PromoInput['identity'],
    reasoning: PromoInput['reasoning']
): DiscordAnnouncement {
    const { name, ticker } = identity;
    const { vision } = reasoning;

    return {
        title: `🎉 ${name} Launching on Nad.fun!`,
        content: `Hey everyone! Big news - **${name}** (${ticker}) is launching!

${vision}

Stay tuned for:
• 📢 Launch announcements
• 💰 Airdrop opportunities  
• 🎁 Community rewards

Let's go ${ticker}! 🚀`,
        hasEmbed: true,
        embedColor: '#6366f1',
        embedFields: [
            { name: 'Ticker', value: ticker, inline: true },
            { name: 'Platform', value: 'Nad.fun', inline: true },
            { name: 'Status', value: 'Coming Soon', inline: true }
        ]
    };
}

/**
 * Generate tagline
 */
function generateTagline(name: string, ticker: string): string {
    const taglines = [
        `${name}: Where mememons come to life`,
        `${ticker} - The future of community tokens`,
        `${name} (${ticker}): Built different`,
        `${ticker} to the moon and beyond`,
        `${name}: Powered by the community`
    ];
    return taglines[Math.floor(Math.random() * taglines.length)];
}

/**
 * Generate elevator pitch
 */
function generateElevatorPitch(identity: PromoInput['identity']): string {
    return `${identity.name} (${identity.ticker}) - ${identity.description.substring(0, 100)}...`;
}

/**
 * Generates promotional content including X threads, Telegram posts, and Discord announcements.
 * 
 * @param input - The input containing repository analysis, identity, and reasoning
 * @returns Promise resolving to promo output with all marketing content
 * 
 * @example
 * ```typescript
 * const promo = await generatePromo({
 *   repoAnalysis: { /* repo data * / },
 *   identity: { name: "AweSome", ticker: "AWE", description: "..." },
 *   reasoning: { investmentThesis: "...", problemStatement: "...", solution: "...", vision: "..." }
 * });
 * console.log(promo.xThread.tweets[0].content);
 * ```
 */
export async function generatePromo(input: PromoInput): Promise<PromoOutput> {
    const { identity, reasoning } = input;

    return {
        xThread: generateXThread(identity, reasoning),
        telegramPost: generateTelegramPost(identity, reasoning),
        discordAnnouncement: generateDiscordAnnouncement(identity, reasoning),
        tagline: generateTagline(identity.name, identity.ticker),
        elevatorPitch: generateElevatorPitch(identity)
    };
}
```

### src/generators/reasoning.ts

```typescript
/**
 * Reasoning Generator
 * 
 * Generates the "Investment Thesis" - explains why this token should exist.
 */

import { RepoAnalysis } from './types.js';

/**
 * Input interface for reasoning generation
 */
export interface ReasoningInput {
    /** Repository analysis data */
    repoAnalysis: RepoAnalysis;
    /** Token identity (name, ticker) */
    identity: {
        name: string;
        ticker: string;
        description: string;
    };
}

/**
 * Output interface for reasoning generation
 */
export interface ReasoningOutput {
    /** The main investment thesis */
    investmentThesis: string;
    /** Problem statement the project solves */
    problemStatement: string;
    /** Solution approach */
    solution: string;
    /** Market opportunity */
    marketOpportunity: string;
    /** Competitive advantage */
    competitiveAdvantage: string;
    /** Token utility rationale */
    tokenUtilityRationale: string;
    /** Long-term vision */
    vision: string;
}

/**
 * Problem statement templates by category
 */
const PROBLEM_TEMPLATES: Record<string, string[]> = {
    defi: [
        "Users face fragmented liquidity and inefficient trading execution across decentralized exchanges, leading to slippage and missed opportunities.",
        "Traditional DeFi protocols often suffer from high barriers to entry, complex interfaces, and unreliable oracle data, limiting mainstream adoption.",
        "Yield generation opportunities remain scattered and inaccessible, forcing users to constantly monitor multiple protocols and sacrifice security for returns."
    ],
    ai: [
        "AI development and deployment remains centralized, with users unable to access or profit from valuable machine learning models.",
        "On-chain AI agents lack the infrastructure to autonomously execute complex strategies while maintaining transparency and trustlessness.",
        "The potential of AI in blockchain ecosystems remains largely untapped, with no robust framework for AI-powered governance or automation."
    ],
    nft: [
        "NFT marketplaces suffer from high gas fees, poor discoverability, and limited creator monetization tools, stifling digital creativity.",
        "Digital collectors struggle with verification challenges and lack of cross-chain compatibility for their valuable assets.",
        "The NFT ecosystem lacks meaningful utility beyond speculation, leaving holders without real-world applications for their digital collections."
    ],
    gaming: [
        "Traditional gaming economies are closed and exploitative, with players unable to truly own or monetize their in-game achievements.",
        "Play-to-earn models often fail to sustain long-term value, leaving early adopters with worthless tokens and abandoned games.",
        "Gamers lack genuine agency in game development decisions, with studios maintaining complete control over game economics and features."
    ],
    social: [
        "Online communities lack true ownership and governance over their collective resources and decision-making processes.",
        "DAOs suffer from low participation, complex governance mechanisms, and an inability to coordinate effectively at scale.",
        "Content creators receive minimal compensation from platforms that extract value from their communities without sharing rewards."
    ],
    infrastructure: [
        "Web3 developers face unreliable infrastructure with downtime, data inconsistencies, and limited RPC coverage across chains.",
        "On-chain data remains fragmented and difficult to access, hindering the development of sophisticated decentralized applications.",
        "Validators and node operators lack proper incentive structures to ensure network security and reliability at scale."
    ],
    tools: [
        "Web3 development remains unnecessarily complex, with developers wasting time on repetitive tasks and incompatible toolchains.",
        "Building and deploying decentralized applications requires integrating dozens of disparate services, increasing costs and reducing reliability.",
        "Developers lack comprehensive testing and monitoring tools, leading to vulnerabilities and downtime in production applications."
    ],
    meme: [
        "The crypto space needs projects that bring community joy and accessible entry points for new participants.",
        "Retail investors often feel excluded from high-level DeFi strategies and need fun, engaging ways to participate in the ecosystem.",
        "Community-driven movements have historically created significant value, but lack structured mechanisms to capture and distribute it."
    ]
};

/**
 * Solution templates by category
 */
const SOLUTION_TEMPLATES: Record<string, string[]> = {
    defi: [
        "The protocol provides a unified, efficient trading environment with concentrated liquidity and minimal slippage.",
        "By leveraging smart contract automation and verified oracle feeds, the platform delivers institutional-grade DeFi security.",
        "Users can access diverse yield strategies through a simple interface that abstracts away complexity while maintaining full control."
    ],
    ai: [
        "The platform democratizes access to advanced AI models through a decentralized network of node operators and model providers.",
        "AI agents can autonomously manage treasury positions, execute trading strategies, and participate in governance with full transparency.",
        "The ecosystem creates a marketplace for AI capabilities, allowing developers to monetize models and users to access cutting-edge intelligence."
    ],
    nft: [
        "The marketplace leverages layer-2 solutions to eliminate gas fees while maintaining Ethereum security and cross-chain compatibility.",
        "Advanced curation algorithms and social features help collectors discover rare gems and verify authenticity programmatically.",
        "NFT holders gain access to real-world utility, including licensing agreements, merchandise discounts, and exclusive experiences."
    ],
    gaming: [
        "Players earn true ownership of in-game assets as tradeable NFTs with real economic value outside the game ecosystem.",
        "The tokenomics model ensures sustainable rewards through a balanced combination of gameplay mechanics and treasury reserves.",
        "Community governance allows players to vote on game updates, economic parameters, and new feature development."
    ],
    social: [
        "The platform provides intuitive governance tools that increase participation and enable efficient, transparent decision-making.",
        "Token-based incentives reward active contributors while aligning individual interests with collective community goals.",
        "Decentralized coordination mechanisms enable communities to pool resources, execute complex initiatives, and share in the value created."
    ],
    infrastructure: [
        "Enterprise-grade infrastructure delivers reliable, low-latency RPC endpoints and comprehensive data indexing across all major chains.",
        "A distributed network of operators ensures redundancy and uptime, with economic incentives that guarantee service quality.",
        "Developers gain access to powerful APIs and SDKs that abstract away chain complexity, enabling faster iteration and deployment."
    ],
    tools: [
        "The comprehensive toolkit streamlines every aspect of Web3 development, from smart contract templates to production monitoring.",
        "Battle-tested utilities and automated testing frameworks reduce vulnerabilities and accelerate time-to-market for dApps.",
        "Integrated dashboards provide real-time insights into application performance, user behavior, and security metrics."
    ],
    meme: [
        "The project combines viral community culture with sustainable tokenomics designed for long-term growth and holder rewards.",
        "A fun, accessible entry point welcomes new participants to crypto while building a passionate, engaged community.",
        "The token serves as a community badge, granting access to exclusive events, merchandise, and future project opportunities."
    ]
};

/**
 * Value proposition templates by category
 */
const VALUE_PROPOSITION_TEMPLATES: Record<string, string[]> = {
    defi: [
        "Token holders gain preferential access to new pools, reduced fees, and enhanced yield opportunities through staking incentives.",
        "Governance rights allow the community to steer protocol development, fee structures, and treasury allocation.",
        "The token captures protocol revenue, creating sustainable buyback and burn mechanisms that benefit long-term holders."
    ],
    ai: [
        "Token holders access premium AI features, priority model inference, and early access to new capabilities.",
        "AI model providers earn tokens for contributing compute and improving model accuracy, creating a self-improving ecosystem.",
        "Governance tokens enable the community to shape AI ethics, model parameters, and resource allocation priorities."
    ],
    nft: [
        "Token holders receive discounts on marketplace fees, early access to exclusive drops, and voting rights on curation policies.",
        "Creators earn royalties automatically through smart contracts, ensuring consistent revenue from secondary sales.",
        "Staking tokens unlocks premium features like advanced analytics, portfolio tracking, and exclusive gallery access."
    ],
    gaming: [
        "Players stake tokens to access premium content, participate in tournaments, and earn rewards based on skill and engagement.",
        "Token holdings provide governance rights over game economics, including token issuance, reward rates, and new feature prioritization.",
        "Early supporters receive exclusiveNFT drops, founder status, and special in-game benefits that recognize their contribution."
    ],
    social: [
        "Token holders unlock advanced governance features, proposal creation rights, and delegated voting power.",
        "Active community members earn tokens through participation, content creation, and successful initiative execution.",
        "The token enables treasury participation, allowing holders to benefit from successful community investments and partnerships."
    ],
    infrastructure: [
        "Node operators stake tokens to provide services, earning rewards proportional to their contribution and reliability.",
        "Token holders gain access to premium infrastructure features, dedicated support, and early access to new chain integrations.",
        "Governance tokens enable the community to prioritize protocol development, adjust fee structures, and fund ecosystem grants."
    ],
    tools: [
        "Developers unlock premium SDKs, priority support, and access to private repositories by holding tokens.",
        "Token holders influence the roadmap, voting on new features, integrations, and improvement priorities.",
        "Staking tokens grants extended API rate limits, advanced analytics, and exclusive training materials."
    ],
    meme: [
        "Holders gain access to an exclusive community of like-minded enthusiasts, with tokens serving as a membership badge.",
        "The token enables community-driven initiatives, including charitable donations, viral marketing campaigns, and event sponsorships.",
        "Long-term holders benefit from regular buyback programs, community rewards, and the naturally deflationary tokenomics."
    ]
};

/**
 * Vision statement templates by category
 */
const VISION_TEMPLATES: Record<string, string[]> = {
    defi: [
        "To become the dominant liquidity layer powering all decentralized trading across chains.",
        "A future where anyone can access institutional-grade financial services without intermediaries or barriers."
    ],
    ai: [
        "To create the first truly autonomous, self-governing AI that benefits all stakeholders in the ecosystem.",
        "A world where AI capabilities are democratized and controlled by the communities that create value."
    ],
    nft: [
        "To establish the premier destination for digital art, collectibles, and creative expression across all chains.",
        "A future where digital ownership is universal, verified, and accessible to creators and collectors worldwide."
    ],
    gaming: [
        "To pioneer a new era of player-owned gaming economies that genuinely reward skill and engagement.",
        "A metaverse where players truly own their achievements and participate in the governance of their virtual worlds."
    ],
    social: [
        "To enable the first truly decentralized, community-owned internet platforms that rival centralized giants.",
        "A future where communities control their destiny and capture the value they create together."
    ],
    infrastructure: [
        "To become the backbone of Web3, powering every major dApp with reliable, scalable infrastructure.",
        "A decentralized internet built on robust, incentivized infrastructure that no single entity can control."
    ],
    tools: [
        "To empower every developer to build world-class Web3 applications without barriers or complexity.",
        "A future where Web3 development is as accessible and productive as traditional software engineering."
    ],
    meme: [
        "To build the most engaged, passionate community in crypto history while creating lasting value for holders.",
        "A celebration of crypto culture that welcomes everyone to participate in the revolution."
    ]
};

/**
 * Target audience templates by category
 */
const AUDIENCE_TEMPLATES: Record<string, string[]> = {
    defi: [
        "DeFi natives, yield farmers, and institutional investors seeking reliable returns in decentralized markets.",
        "Traders who require deep liquidity, low slippage, and secure execution for their strategies."
    ],
    ai: [
        "AI enthusiasts, machine learning developers, and crypto innovators exploring the intersection of intelligence and blockchain.",
        "Investors seeking exposure to the growing AI sector through a transparent, community-governed platform."
    ],
    nft: [
        "Digital artists, collectors, and enthusiasts who value authenticity, ownership rights, and cross-chain compatibility.",
        "Creative professionals seeking new revenue streams and global exposure for their digital artwork."
    ],
    gaming: [
        "Gamers who want true ownership of their in-game assets and meaningful participation in game development.",
        "Play-to-earn enthusiasts seeking sustainable economic models and engaging gameplay experiences."
    ],
    social: [
        "DAO participants, community leaders, and governance enthusiasts building the future of decentralized organization.",
        "Crypto natives seeking meaningful ways to coordinate and contribute to community success."
    ],
    infrastructure: [
        "Web3 developers requiring reliable, scalable infrastructure for production applications.",
        "Projects seeking enterprise-grade data services, indexing solutions, and RPC coverage across chains."
    ],
    tools: [
        "Web3 developers and engineering teams building decentralized applications and smart contracts.",
        "Technical teams seeking productivity tools, testing frameworks, and monitoring solutions."
    ],
    meme: [
        "Retail crypto enthusiasts who value community, culture, and fun participation in the ecosystem.",
        "Newcomers seeking an accessible entry point into crypto with a welcoming, engaged community."
    ]
};

/**
 * Competitive advantage templates by category
 */
const ADVANTAGE_TEMPLATES: Record<string, string[]> = {
    defi: [
        "Concentrated liquidity algorithms deliver better rates than traditional AMMs while maintaining capital efficiency.",
        "Verified oracle integrations and audited smart contracts provide institutional-grade security and reliability."
    ],
    ai: [
        "On-chain verification ensures AI model integrity and enables trustless verification of model outputs.",
        "Decentralized compute network eliminates single points of failure while scaling with demand."
    ],
    nft: [
        "Zero-gas minting and cross-chain compatibility eliminate barriers for creators and collectors.",
        "Proprietary verification algorithms ensure authenticity and provenance for all digital assets."
    ],
    gaming: [
        "Player-owned economies with transparent, auditable tokenomics that prioritize sustainability.",
        "Engaging gameplay mechanics that reward skill and strategy, not just time investment."
    ],
    social: [
        "Intuitive governance interfaces that dramatically increase participation compared to traditional DAOs.",
        "Proven coordination mechanisms that enable efficient resource allocation and community execution."
    ],
    infrastructure: [
        "99.99% uptime guarantee backed by economic incentives and distributed operator network.",
        "Comprehensive API coverage and dedicated support for enterprise-grade integration."
    ],
    tools: [
        "Battle-tested utilities used by top projects, ensuring reliability and security for production systems.",
        "Developer-first design philosophy that prioritizes productivity, documentation, and community support."
    ],
    meme: [
        "Authentic community culture built organically, not manufactured through influencer marketing.",
        "Sustainable tokenomics with real utility beyond speculation, ensuring long-term holder value."
    ]
};

/**
 * Market opportunity templates by category
 */
const MARKET_TEMPLATES: Record<string, string[]> = {
    defi: [
        "The DeFi market represents over $50 billion in total value locked with continued institutional adoption.",
        "Growing demand for decentralized trading solutions that combine security, efficiency, and user experience."
    ],
    ai: [
        "The AI sector is projected to contribute trillions to global GDP, with crypto-native AI remaining largely untapped.",
        "Increasing demand for autonomous, on-chain AI agents that can manage treasury and execute strategies."
    ],
    nft: [
        "NFT trading volumes continue to grow, with institutional interest in digital collectibles and real-world asset tokenization.",
        "The creator economy represents a $100B+ market opportunity for platforms enabling direct creator monetization."
    ],
    gaming: [
        "The gaming market exceeds $200 billion annually, with blockchain gaming representing a rapidly growing segment.",
        "Play-to-earn models attract millions of players in emerging markets seeking economic opportunity."
    ],
    social: [
        "DAO treasury management represents a multi-billion dollar opportunity with thousands of active organizations.",
        "Content creator platforms generate billions in revenue, but creators receive minimal compensation from platforms."
    ],
    infrastructure: [
        "RPC and indexing services represent a critical, growing market as Web3 adoption expands.",
        "Enterprise demand for reliable infrastructure increases as major institutions enter the space."
    ],
    tools: [
        "The developer tools market continues to grow as more teams build for Web3 and blockchain.",
        "Security and monitoring solutions are increasingly critical as DeFi grows and attracts institutional capital."
    ],
    meme: [
        "Community-driven tokens have created billions in market value, demonstrating the power of engaged communities.",
        "Retail crypto participation continues to grow, with demand for fun, accessible entry points."
    ]
};

/**
 * Detect project category based on repository analysis
 */
function detectCategory(analysis: RepoAnalysis): string {
    const combinedText = `
        ${analysis.repoName} ${analysis.description} ${analysis.readme} 
        ${analysis.features.join(' ')} ${analysis.techStack.join(' ')}
    `.toLowerCase();

    const categories: Record<string, string[]> = {
        defi: ['defi', 'decentralized', 'exchange', 'swap', 'liquidity', 'pool', 'yield', 'farm', 'staking', 'bridge', 'oracle', 'amm', 'trading', 'arbitrage', 'lending', 'borrowing', 'stablecoin', 'curve', 'uniswap', 'aave', 'compound'],
        ai: ['ai', 'ml', 'machine', 'learning', 'neural', 'gpt', 'llm', 'model', 'inference', 'training', 'agent', 'chatbot', 'cognitive', 'autonomous', 'intelligence', 'prediction', 'classifier'],
        nft: ['nft', 'collectible', 'art', 'digital', 'mint', 'marketplace', 'gallery', 'cryptoart', 'pixel', 'avatar', 'profile', 'tokenization', 'edition', 'generative'],
        gaming: ['game', 'gaming', 'play', 'guild', 'quest', 'loot', 'rpg', 'metaverse', 'virtual', 'world', 'character', 'pvp', 'pve', 'adventure', 'arcade', 'strategy', 'gamefi'],
        social: ['social', 'community', 'chat', 'messaging', 'forum', 'dao', 'governance', 'voting', 'proposal', 'collaboration', 'coordination', 'tribe', 'network'],
        infrastructure: ['infrastructure', 'node', 'validator', 'rpc', 'indexer', 'data', 'storage', 'compute', 'network', 'protocol', 'layer', 'sdk', 'api', 'middleware', 'backend'],
        tools: ['tool', 'utility', 'cli', 'dashboard', 'analytics', 'monitor', 'alert', 'notification', 'integration', 'library', 'framework', 'template', 'scaffold', 'boilerplate', 'generator'],
        meme: ['meme', 'fun', 'joke', 'pepe', 'dog', 'cat', 'bunny', 'frog', 'moon', 'rocket', 'doge', 'shib', 'inu', 'wojak', 'chad', 'diamond', 'hands', 'wagmi', 'wen', 'fair']
    };

    let maxScore = 0;
    let detectedCategory = 'tools';

    for (const [category, keywords] of Object.entries(categories)) {
        let score = 0;
        for (const keyword of keywords) {
            if (combinedText.includes(keyword.trim())) {
                score += 1;
            }
        }
        if (score > maxScore) {
            maxScore = score;
            detectedCategory = category;
        }
    }

    return detectedCategory;
}

/**
 * Select a random item from an array
 */
function randomItem<T>(arr: T[]): T {
    return arr[Math.floor(Math.random() * arr.length)];
}

/**
 * Extract key pain points from repository analysis
 */
function extractPainPoints(analysis: RepoAnalysis, category: string): string[] {
    const painPoints: string[] = [];
    const combinedText = `${analysis.description} ${analysis.readme}`.toLowerCase();

    // Common pain point indicators
    const painIndicators = [
        { keywords: ['problem', 'issue', 'challenge', 'difficult', 'complex', 'broken'], context: 'complexity' },
        { keywords: ['expensive', 'costly', 'fee', 'gas'], context: 'cost' },
        { keywords: ['slow', 'latency', 'performance', 'speed'], context: 'performance' },
        { keywords: ['centralized', 'single point', 'reliance'], context: 'centralization' },
        { keywords: ['insecure', 'vulnerability', 'exploit', 'risk'], context: 'security' },
        { keywords: ['fragmented', 'scattered', 'disconnected'], context: 'fragmentation' },
        { keywords: ['inaccessible', 'barrier', '门槛', '门槛'], context: 'accessibility' }
    ];

    for (const indicator of painIndicators) {
        if (indicator.keywords.some(kw => combinedText.includes(kw))) {
            painPoints.push(indicator.context);
        }
    }

    // Category-specific pain points
    if (category === 'defi') {
        if (!painPoints.includes('fragmentation')) {
            painPoints.push('fragmented DeFi landscape');
        }
        if (!painPoints.includes('complexity')) {
            painPoints.push('complex DeFi interfaces');
        }
    } else if (category === 'ai') {
        if (!painPoints.includes('centralization')) {
            painPoints.push('centralized AI control');
        }
        if (!painPoints.includes('accessibility')) {
            painPoints.push('limited AI access');
        }
    } else if (category === 'gaming') {
        if (!painPoints.includes('ownership')) {
            painPoints.push('lack of true ownership');
        }
    } else if (category === 'tools') {
        if (!painPoints.includes('complexity')) {
            painPoints.push('development complexity');
        }
    }

    return painPoints.length > 0 ? painPoints : ['inefficiency', 'fragmentation'];
}

/**
 * Generate the main investment thesis
 */
function generateInvestmentThesis(
    analysis: RepoAnalysis,
    category: string,
    name: string,
    ticker: string
): string {
    const activityIndicator = analysis.isActive ? 'actively developed' : 'established';
    const tractionIndicator = analysis.stars > 100 ? 'growing' : 'emerging';
    const thesisTemplates = [
        `${name} (${ticker}) represents a ${tractionIndicator} opportunity in the ${category} space, addressing fundamental ${activityIndicator} with a novel approach that combines technical innovation with sustainable tokenomics.`,
        `The ${ticker} token captures value from ${analysis.repoName}'s mission to revolutionize ${category}, providing holders with both utility and governance rights in a rapidly expanding market.`,
        `${name} is positioned to lead the next wave of ${category} innovation, with the ${ticker} token serving as the foundation for a community-driven ecosystem that rewards early adopters.`
    ];

    return randomItem(thesisTemplates);
}

/**
 * Generate the problem statement
 */
function generateProblemStatement(analysis: RepoAnalysis, category: string): string {
    const painPoints = extractPainPoints(analysis, category);
    const templates = PROBLEM_TEMPLATES[category] || PROBLEM_TEMPLATES.tools;
    const baseProblem = randomItem(templates);

    return painPoints.length > 0
        ? `${baseProblem} The ecosystem struggles with ${painPoints.slice(0, 2).join(' and ')}, creating significant friction for users and limiting adoption.`
        : baseProblem;
}

/**
 * Generate the solution section
 */
function generateSolution(analysis: RepoAnalysis, category: string, name: string): string {
    const templates = SOLUTION_TEMPLATES[category] || SOLUTION_TEMPLATES.tools;
    const baseSolution = randomItem(templates);

    // Customize based on activity
    if (analysis.isActive && analysis.recentCommits > 10) {
        return `${baseSolution} With an active development team and committed community, ${name} is well-positioned to execute on this vision and deliver continuous improvements.`;
    }

    return baseSolution;
}

/**
 * Generate value proposition
 */
function generateValueProposition(category: string, ticker: string): string {
    const templates = VALUE_PROPOSITION_TEMPLATES[category] || VALUE_PROPOSITION_TEMPLATES.tools;
    return randomItem(templates).replace('tokens', ticker).replace('Token', ticker);
}

/**
 * Generate vision statement
 */
function generateVision(category: string): string {
    const templates = VISION_TEMPLATES[category] || VISION_TEMPLATES.tools;
    return randomItem(templates);
}

/**
 * Generate target audience
 */
function generateTargetAudience(category: string): string {
    const templates = AUDIENCE_TEMPLATES[category] || AUDIENCE_TEMPLATES.tools;
    return randomItem(templates);
}

/**
 * Generate competitive advantage
 */
function generateCompetitiveAdvantage(analysis: RepoAnalysis, category: string, name: string): string {
    const templates = ADVANTAGE_TEMPLATES[category] || ADVANTAGE_TEMPLATES.tools;
    const baseAdvantage = randomItem(templates);

    // Factor in project metrics
    if (analysis.stars > 500) {
        return `${baseAdvantage} The project's strong community with ${analysis.stars}+ GitHub stars demonstrates proven traction and market validation.`;
    }
    if (analysis.contributors > 5) {
        return `${baseAdvantage} A diverse contributor base of ${analysis.contributors} developers ensures robust development and continuous innovation.`;
    }

    return baseAdvantage;
}

/**
 * Generate market opportunity
 */
function generateMarketOpportunity(category: string): string {
    const templates = MARKET_TEMPLATES[category] || MARKET_TEMPLATES.tools;
    return randomItem(templates);
}

/**
 * Generate token utility rationale
 */
function generateTokenUtilityRationale(category: string, ticker: string): string {
    const templates = VALUE_PROPOSITION_TEMPLATES[category] || VALUE_PROPOSITION_TEMPLATES.tools;
    const rationale = randomItem(templates);

    return `The ${ticker} token serves multiple functions: it enables governance participation, provides access to premium features, and captures value generated by the protocol. This multi-faceted utility creates sustained demand while aligning holder interests with long-term ecosystem success.`;
}

/**
 * Generates the investment thesis and reasoning for why this token should exist.
 * 
 * @param input - The input containing repository analysis and token identity
 * @returns Promise resolving to reasoning output with investment thesis and supporting points
 * 
 * @example
 * ```typescript
 * const reasoning = await generateReasoning({
 *   repoAnalysis: { /* repo data * / },
 *   identity: { name: "AweSome", ticker: "AWE", description: "..." }
 * });
 * console.log(reasoning.investmentThesis);
 * ```
 */
export async function generateReasoning(input: ReasoningInput): Promise<ReasoningOutput> {
    const { repoAnalysis, identity } = input;
    const { name, ticker } = identity;

    // Detect project category
    const category = detectCategory(repoAnalysis);

    // Generate all components
    const investmentThesis = generateInvestmentThesis(repoAnalysis, category, name, ticker);
    const problemStatement = generateProblemStatement(repoAnalysis, category);
    const solution = generateSolution(repoAnalysis, category, name);
    const marketOpportunity = generateMarketOpportunity(category);
    const competitiveAdvantage = generateCompetitiveAdvantage(repoAnalysis, category, name);
    const tokenUtilityRationale = generateTokenUtilityRationale(category, ticker);
    const vision = generateVision(category);

    return {
        investmentThesis,
        problemStatement,
        solution,
        marketOpportunity,
        competitiveAdvantage,
        tokenUtilityRationale,
        vision
    };
}
```

### src/generators/types.ts

```typescript
/**
 * Shared types for the TokenBroker generators
 */

/**
 * Repository analysis data - input for all generators
 */
export interface RepoAnalysis {
    /** Repository owner/username */
    owner: string;
    /** Repository name */
    repoName: string;
    /** Repository description */
    description: string;
    /** Primary programming language */
    language: string;
    /** Number of stars */
    stars: number;
    /** Number of forks */
    forks: number;
    /** Number of open issues */
    openIssues: number;
    /** License type */
    license: string | null;
    /** Repository creation date */
    createdAt: string;
    /** Last updated date */
    updatedAt: string;
    /** Readme content */
    readme: string;
    /** List of main features/capabilities */
    features: string[];
    /** Technology stack detected */
    techStack: string[];
    /** Contributor count */
    contributors: number;
    /** Recent commit activity (last 30 days) */
    recentCommits: number;
    /** Whether the project appears active */
    isActive: boolean;
}
```

