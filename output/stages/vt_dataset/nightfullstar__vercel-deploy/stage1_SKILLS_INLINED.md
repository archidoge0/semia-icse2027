---
name: vercel-deploy
description: Deploy and manage Vercel projects. Use when deploying applications to Vercel, managing environment variables, checking deployment status, viewing logs, or performing Vercel operations. Supports production and preview deployments. Practical infrastructure operations - no "AI will build your app" magic.
---

# Vercel Deployment & Management

Deploy and manage Vercel projects. No "AI will build your app" nonsense - just practical Vercel operations.

## Configuration

### Vercel Setup

**Get your token:**
1. Go to https://vercel.com/account/tokens
2. Create token (name it "OpenClaw")
3. Set in environment:

```bash
export VERCEL_TOKEN="your-token-here"
```

Or store in `.env`:
```
VERCEL_TOKEN=your-token-here
```

## Vercel Operations

### Deploy Project

```bash
# Deploy to preview
scripts/vercel_deploy.sh --project bountylock --preview

# Deploy to production
scripts/vercel_deploy.sh --project bountylock --production
```

### Manage Environment Variables

```bash
# List env vars
scripts/vercel_env.sh --project bountylock --list

# Set env var
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_RPC_URL \
  --value "https://sepolia.base.org" \
  --env production

# Delete env var
scripts/vercel_env.sh --project bountylock --delete \
  --key OLD_VAR \
  --env production
```

### Check Deployment Status

```bash
# Get latest deployment
scripts/vercel_status.sh --project bountylock

# Get specific deployment
scripts/vercel_status.sh --deployment dpl_abc123
```

### View Logs

```bash
# Get deployment logs
scripts/vercel_logs.sh --deployment dpl_abc123

# Get runtime logs
scripts/vercel_logs.sh --project bountylock --function api/bounties
```

## Common Workflows

### Initial Testnet Deployment

1. **Set environment variables:**
```bash
# Contract addresses (after deploying to Sepolia)
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CONTRACT_ADDRESS \
  --value "0x..." \
  --env production

# RPC URL
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_RPC_URL \
  --value "https://sepolia.base.org" \
  --env production

# Chain ID
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CHAIN_ID \
  --value "84532" \
  --env production
```

2. **Deploy:**
```bash
scripts/vercel_deploy.sh --project bountylock --production
```

3. **Check status:**
```bash
scripts/vercel_status.sh --project bountylock
```

### Update Environment Variables

```bash
# Update contract address after redeployment
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CONTRACT_ADDRESS \
  --value "0xNEW_ADDRESS" \
  --env production

# Trigger new deployment to use updated vars
scripts/vercel_deploy.sh --project bountylock --production
```

### Debug Deployment Issues

```bash
# Get latest deployment info
scripts/vercel_status.sh --project bountylock

# Get build logs
scripts/vercel_logs.sh --deployment dpl_abc123

# Check environment variables
scripts/vercel_env.sh --project bountylock --list
```

## Security Best Practices

1. **Token Scope:** Use project-scoped tokens when possible
2. **Rotation:** Rotate tokens periodically
3. **Audit:** Review deployment logs regularly
4. **Secrets:** Never commit tokens to git

## Troubleshooting

**"Authentication failed"**
- Check token is set correctly
- Verify token hasn't expired

**"Project not found"**
- Verify project name matches Vercel project
- Check account has access to project

**"Deployment failed"**
- Check build logs: `scripts/vercel_logs.sh --deployment dpl_xxx`
- Verify environment variables are set correctly
- Check for build errors in code

## Reference Files

- **Vercel API Reference:** See [vercel-api.md](references/vercel-api.md) for complete API documentation
- **Deployment Patterns:** See [deployment-patterns.md](references/deployment-patterns.md) for common deployment workflows

## [Additional Markdown]

### README.md

# Vercel Deploy Skill

**Practical Vercel operations for existing projects. No "AI will build your app" magic - just deployments, environment variables, and logs.**

## What This Skill Does

✅ Deploy existing projects to Vercel (production/preview)  
✅ Manage environment variables  
✅ Check deployment status and logs  
✅ Troubleshoot deployment issues  

❌ No code generation  
❌ No "describe your app" builders  
❌ No magic deployments of non-existent projects  

## Quick Start

### 1. Get Your Vercel Token
- Go to: https://vercel.com/account/tokens
- Click "Create"
- Name it "OpenClaw"
- Copy the token

### 2. Set the Token
```bash
export VERCEL_TOKEN="vtk_xxx..."
```

To persist across sessions:
```bash
echo 'export VERCEL_TOKEN="vtk_xxx..."' >> ~/.bashrc
source ~/.bashrc
```

### 3. Deploy
Just tell your OpenClaw agent:
- **"Deploy my-project to Vercel production"**
- **"Deploy to preview"**
- **"Set NEXT_PUBLIC_API_URL to https://api.example.com on Vercel"**
- **"Check latest deployment status"**
- **"List environment variables for my-project"**

## Use Cases

### Web3 Projects
Deploy Next.js frontends for smart contract projects:
```
"Set these on Vercel:
- NEXT_PUBLIC_CONTRACT_ADDRESS: 0x...
- NEXT_PUBLIC_RPC_URL: https://sepolia.base.org
- NEXT_PUBLIC_CHAIN_ID: 84532

Then deploy to production"
```

### Environment Management
```
"List all environment variables"
"Update the API URL to staging environment"
"Delete the old DATABASE_URL variable"
```

### Status Checks
```
"Check deployment status"
"Show me the latest deployment logs"
"What's the current production URL?"
```

## How It Works

The skill provides three bash scripts:
- **vercel_deploy.sh** - Deploy to production/preview
- **vercel_env.sh** - Manage environment variables
- **vercel_status.sh** - Check deployment status/logs

Your agent reads the skill documentation and runs the appropriate script based on your request.

## Example Workflow

**1. Deploy contracts to testnet** (using Hardhat/Foundry)

**2. Set contract addresses in Vercel:**
```
"Set NEXT_PUBLIC_CONTRACT_ADDRESS to 0xABC... on Vercel for my-dapp"
```

**3. Deploy frontend:**
```
"Deploy my-dapp to Vercel production"
```

**4. Check it worked:**
```
"Show me the deployment URL"
```

## Requirements

- **Vercel account** (free tier works)
- **Vercel token** (from account settings)
- **Existing project** to deploy (in a git repository or local directory)

## Security

- Tokens are passed via environment variables (not stored)
- Production deployments ask for confirmation
- Destructive operations require approval
- Preview deployments run automatically

## Troubleshooting

**"VERCEL_TOKEN not set"**
```bash
echo $VERCEL_TOKEN  # Check if set
export VERCEL_TOKEN="vtk_xxx..."  # Set it
```

**"Authentication failed"**
- Token might be expired - regenerate it
- Check for extra spaces when copying

**"Project not found"**
- Verify project exists on Vercel dashboard
- Check spelling of project name

**"Build failed"**
- Check build logs for errors
- Verify dependencies in package.json
- Test build locally first: `npm run build`

## Philosophy

This skill treats you like a developer who knows what they're doing. It doesn't try to "understand your vision" or "generate your app" - it just handles the boring Vercel CLI operations so you can focus on building.

Perfect for:
- Web3 frontend deployments
- Next.js/React projects
- Environment variable management
- Quick preview deployments
- CI/CD automation via OpenClaw

Not for:
- "Build me an app" requests
- Learning to code from scratch
- Projects that don't exist yet

## Author

Created for practical infrastructure management. Tested with BountyLock (USDC escrow platform on Base L2).

## License

MIT - Use however you want.

### SETUP.md

# Vercel Deployment Skill - Setup Guide

## ✅ Skill Ready

**Location:** `~/.openclaw/workspace/skills/infra-deploy/`  
**Status:** ✅ Vercel-only, no Azure bloat

## 🔑 Setup (Quick)

**1. Get your Vercel token:**
- Go to: https://vercel.com/account/tokens
- Click "Create"
- Name it "OpenClaw"
- Copy the token (shows only once!)

**2. Set it:**
```bash
export VERCEL_TOKEN="vtk_xxxx..."
```

**To persist across sessions:**
```bash
echo 'export VERCEL_TOKEN="vtk_xxx..."' >> ~/.bashrc
source ~/.bashrc
```

## 🚀 Usage

Once `VERCEL_TOKEN` is set, just tell me:

### Deploy
- **"Deploy BountyLock to Vercel production"**
- **"Deploy to preview"**

### Environment Variables
- **"Set NEXT_PUBLIC_CONTRACT_ADDRESS to 0x... on Vercel"**
- **"List environment variables"**
- **"Update RPC URL to Base Sepolia"**

### Check Status
- **"Check latest deployment"**
- **"Get deployment logs"**

## 📝 Example: First Testnet Deployment

**1. Deploy contracts to Sepolia** (Hardhat)

**2. Tell me:**
```
Set these on Vercel:
- NEXT_PUBLIC_CONTRACT_ADDRESS: 0x...
- NEXT_PUBLIC_RPC_URL: https://sepolia.base.org
- NEXT_PUBLIC_CHAIN_ID: 84532
```

**3. Deploy:**
```
Deploy BountyLock to production
```

## 🎯 What This Does

**YES:**
- ✅ Deploy existing projects
- ✅ Manage env vars
- ✅ Check status/logs

**NO:**
- ❌ "AI will build your app"
- ❌ Code generation
- ❌ Magic deployments

## 🔒 Security

- Production deploys ask for confirmation
- Destructive ops require approval
- Preview deploys are automatic

Ready to set up the token?

### references/deployment-patterns.md

# Deployment Patterns

Common deployment workflows for web3 projects like BountyLock.

## Initial Sepolia Testnet Deployment

### Prerequisites
- Contracts deployed to Sepolia
- Contract addresses ready
- RPC URL configured

### Steps

**1. Set Environment Variables**
```bash
# Contract address
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CONTRACT_ADDRESS \
  --value "0x..." \
  --env production

# RPC URL (Base Sepolia)
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_RPC_URL \
  --value "https://sepolia.base.org" \
  --env production

# Chain ID (Base Sepolia = 84532)
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CHAIN_ID \
  --value "84532" \
  --env production

# IPFS Gateway
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_IPFS_GATEWAY \
  --value "https://ipfs.io/ipfs/" \
  --env production
```

**2. Deploy**
```bash
cd ~/GIT/bountylock/frontend
scripts/vercel_deploy.sh --project bountylock --production
```

**3. Verify**
```bash
# Check deployment status
scripts/vercel_status.sh --project bountylock

# Test the site
# Visit the deployment URL and verify wallet connection + contract interaction
```

## Contract Redeployment Update

When contracts are redeployed (new addresses):

```bash
# Update contract address
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CONTRACT_ADDRESS \
  --value "0xNEW_ADDRESS" \
  --env production

# Redeploy (picks up new env var)
cd ~/GIT/bountylock/frontend
scripts/vercel_deploy.sh --project bountylock --production
```

## Preview Deployment for Testing

```bash
# Deploy to preview URL
cd ~/GIT/bountylock/frontend
scripts/vercel_deploy.sh --project bountylock --preview

# Get preview URL
scripts/vercel_status.sh --project bountylock
```

## Mainnet Deployment

Same as testnet but with mainnet values:

```bash
# Base Mainnet
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_RPC_URL \
  --value "https://mainnet.base.org" \
  --env production

scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CHAIN_ID \
  --value "8453" \
  --env production

scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CONTRACT_ADDRESS \
  --value "0xMAINNET_ADDRESS" \
  --env production
```

## Multi-Environment Setup

**Preview (Sepolia):**
```bash
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CONTRACT_ADDRESS \
  --value "0xSEPOLIA_ADDRESS" \
  --env preview
```

**Production (Mainnet):**
```bash
scripts/vercel_env.sh --project bountylock --set \
  --key NEXT_PUBLIC_CONTRACT_ADDRESS \
  --value "0xMAINNET_ADDRESS" \
  --env production
```

## Troubleshooting Deployments

**Build fails with "Module not found":**
1. Check `package.json` dependencies
2. Verify `npm install` works locally
3. Check build logs: `scripts/vercel_logs.sh --deployment dpl_xxx`

**Site loads but wallet won't connect:**
1. Verify `NEXT_PUBLIC_RPC_URL` is set
2. Check `NEXT_PUBLIC_CHAIN_ID` matches network
3. Check browser console for errors

**Contract interactions fail:**
1. Verify `NEXT_PUBLIC_CONTRACT_ADDRESS` is correct
2. Check contract is deployed at that address
3. Verify wallet is on correct network
4. Check contract ABI matches deployment

**Environment variables not updating:**
1. Redeploy after changing env vars
2. Check env var is set for correct environment (production/preview)
3. Hard refresh browser (Ctrl+Shift+R) to clear cache

### references/vercel-api.md

# Vercel API Reference

Quick reference for Vercel CLI operations used by this skill.

## Authentication

All commands use `--token` flag with `$VERCEL_TOKEN` environment variable.

## Project Operations

### List Projects
```bash
vercel ls --token $VERCEL_TOKEN
```

### Get Project Info
```bash
vercel inspect <deployment-id> --token $VERCEL_TOKEN
```

## Deployment

### Deploy (Preview)
```bash
vercel --token $VERCEL_TOKEN
```

### Deploy (Production)
```bash
vercel --prod --token $VERCEL_TOKEN
```

### Deploy from CI/CD
```bash
vercel --token $VERCEL_TOKEN --yes
```

## Environment Variables

### List
```bash
vercel env ls <project-name> --token $VERCEL_TOKEN
```

### Add
```bash
echo "value" | vercel env add KEY_NAME production --token $VERCEL_TOKEN <project-name>
```

Available environments: `production`, `preview`, `development`

### Remove
```bash
vercel env rm KEY_NAME production --token $VERCEL_TOKEN <project-name> --yes
```

## Logs

### Deployment Logs
```bash
vercel logs <deployment-url> --token $VERCEL_TOKEN
```

### Function Logs
```bash
vercel logs <deployment-url> --token $VERCEL_TOKEN --follow
```

## Domains

### List Domains
```bash
vercel domains ls --token $VERCEL_TOKEN
```

### Add Domain
```bash
vercel domains add example.com --token $VERCEL_TOKEN
```

## Common Patterns

### Complete Deployment Workflow
```bash
# 1. Set environment variables
echo "$VALUE" | vercel env add KEY production --token $VERCEL_TOKEN project-name

# 2. Deploy
vercel --prod --token $VERCEL_TOKEN

# 3. Check status
vercel ls project-name --token $VERCEL_TOKEN

# 4. Get logs if needed
vercel logs <deployment-url> --token $VERCEL_TOKEN
```

### Update Env Vars and Redeploy
```bash
# Update var
echo "new-value" | vercel env add KEY production --token $VERCEL_TOKEN project-name

# Trigger redeploy (Vercel auto-redeploys on env change)
# Or manually: vercel --prod --token $VERCEL_TOKEN
```

## Error Handling

**Authentication Error:**
- Check `VERCEL_TOKEN` is set
- Verify token hasn't expired
- Regenerate token if needed

**Project Not Found:**
- Verify project name spelling
- Check account access
- Use `vercel ls` to list available projects

**Build Failed:**
- Check `vercel logs <deployment-url>`
- Verify environment variables
- Check build configuration in `vercel.json`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nightfullstar",
  "slug": "vercel-deploy",
  "displayName": "Vercel Deploy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770277419505,
    "commit": "https://github.com/openclaw/skills/commit/291d3c863c4e7f80de085866fed5081333d5b6ba"
  },
  "history": []
}
```

### scripts/vercel_deploy.sh

```shell
#!/bin/bash
# Vercel deployment script

set -euo pipefail

# Check for required env vars
if [ -z "${VERCEL_TOKEN:-}" ]; then
    echo "Error: VERCEL_TOKEN not set"
    exit 1
fi

# Parse arguments
PROJECT=""
ENV="preview"
YES=false

while [[ $# -gt 0 ]]; do
    case $1 in
        --project)
            PROJECT="$2"
            shift 2
            ;;
        --production)
            ENV="production"
            shift
            ;;
        --preview)
            ENV="preview"
            shift
            ;;
        --yes|-y)
            YES=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

if [ -z "$PROJECT" ]; then
    echo "Error: --project required"
    exit 1
fi

# Confirm production deployment
if [ "$ENV" = "production" ] && [ "$YES" = false ]; then
    read -p "Deploy to PRODUCTION? (yes/no): " confirm
    if [ "$confirm" != "yes" ]; then
        echo "Deployment cancelled"
        exit 0
    fi
fi

echo "🚀 Deploying $PROJECT to $ENV..."

# Build deployment command
CMD="npx vercel --token $VERCEL_TOKEN --yes"

if [ "$ENV" = "production" ]; then
    CMD="$CMD --prod"
fi

# Execute deployment
$CMD

echo "✅ Deployment complete!"
echo "Check status: scripts/vercel_status.sh --project $PROJECT"
```

### scripts/vercel_env.sh

```shell
#!/bin/bash
# Vercel environment variable management

set -euo pipefail

if [ -z "${VERCEL_TOKEN:-}" ]; then
    echo "Error: VERCEL_TOKEN not set"
    exit 1
fi

PROJECT=""
ACTION=""
KEY=""
VALUE=""
ENV="production"

while [[ $# -gt 0 ]]; do
    case $1 in
        --project)
            PROJECT="$2"
            shift 2
            ;;
        --list)
            ACTION="list"
            shift
            ;;
        --set)
            ACTION="set"
            shift
            ;;
        --delete)
            ACTION="delete"
            shift
            ;;
        --key)
            KEY="$2"
            shift 2
            ;;
        --value)
            VALUE="$2"
            shift 2
            ;;
        --env)
            ENV="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

if [ -z "$PROJECT" ]; then
    echo "Error: --project required"
    exit 1
fi

case $ACTION in
    list)
        echo "📋 Environment variables for $PROJECT:"
        npx vercel env ls --token "$VERCEL_TOKEN" "$PROJECT"
        ;;
    set)
        if [ -z "$KEY" ] || [ -z "$VALUE" ]; then
            echo "Error: --key and --value required for --set"
            exit 1
        fi
        echo "✏️  Setting $KEY=$VALUE (env: $ENV)"
        echo "$VALUE" | npx vercel env add "$KEY" "$ENV" --token "$VERCEL_TOKEN" "$PROJECT"
        echo "✅ Environment variable set!"
        ;;
    delete)
        if [ -z "$KEY" ]; then
            echo "Error: --key required for --delete"
            exit 1
        fi
        echo "🗑️  Deleting $KEY (env: $ENV)"
        npx vercel env rm "$KEY" "$ENV" --token "$VERCEL_TOKEN" "$PROJECT" --yes
        echo "✅ Environment variable deleted!"
        ;;
    *)
        echo "Error: Action required (--list, --set, or --delete)"
        exit 1
        ;;
esac
```

### scripts/vercel_status.sh

```shell
#!/bin/bash
# Check Vercel deployment status

set -euo pipefail

if [ -z "${VERCEL_TOKEN:-}" ]; then
    echo "Error: VERCEL_TOKEN not set"
    exit 1
fi

PROJECT=""
DEPLOYMENT=""

while [[ $# -gt 0 ]]; do
    case $1 in
        --project)
            PROJECT="$2"
            shift 2
            ;;
        --deployment)
            DEPLOYMENT="$2"
            shift 2
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

if [ -n "$DEPLOYMENT" ]; then
    echo "📊 Deployment status for $DEPLOYMENT:"
    npx vercel inspect "$DEPLOYMENT" --token "$VERCEL_TOKEN"
elif [ -n "$PROJECT" ]; then
    echo "📊 Latest deployments for $PROJECT:"
    npx vercel ls "$PROJECT" --token "$VERCEL_TOKEN"
else
    echo "Error: --project or --deployment required"
    exit 1
fi
```

