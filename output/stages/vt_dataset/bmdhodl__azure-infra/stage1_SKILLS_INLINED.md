---
name: azure-infra
description: Chat-based Azure infrastructure assistance using Azure CLI and portal context. Use for querying, auditing, and monitoring Azure resources (VMs, Storage, IAM, Functions, AKS, App Service, Key Vault, Azure Monitor, billing, etc.), and for proposing safe changes with explicit confirmation before any write/destructive action.
---

# Azure Infra

## Overview
Use the local Azure CLI to answer questions about Azure resources. Default to read‑only queries. Only propose or run write/destructive actions after explicit user confirmation.

## Quick Start
1. Ensure login: `az account show` (if not logged in, run `az login --use-device-code`).
2. If multiple subscriptions exist, ask the user to pick one; otherwise use the default subscription.
3. Use read‑only commands to answer the question.
4. If the user asks for changes, outline the exact command and ask for confirmation before running.

## Safety Rules (must follow)
- Treat all actions as **read‑only** unless the user explicitly requests a change **and** confirms it.
- For any potentially destructive change (delete/terminate/destroy/modify/scale/billing/IAM credentials), require a confirmation step.
- Prefer `--dry-run` when available and show the plan before execution.
- Never reveal or log secrets (keys, client secrets, tokens).

## Task Guide (common requests)
- **Inventory / list**: use `list`/`show`/`get` commands.
- **Health / errors**: use Azure Monitor metrics/logs queries.
- **Security checks**: RBAC roles, public storage, NSG exposure, Key Vault access.
- **Costs**: Cost Management (read‑only).
- **Changes**: show exact CLI command and require confirmation.

## Subscription & Tenant Handling
- If the user specifies a subscription/tenant, honor it.
- Otherwise use the default subscription from `az account show`.
- When results are subscription‑scoped, state the subscription used.

## References
See `references/azure-cli-queries.md` for common command patterns.

## Assets
- `assets/icon.svg` — custom icon (dark cloud + terminal prompt, Azure‑blue accent)

## [Additional Markdown]

### references/azure-cli-queries.md

# Azure CLI Query Patterns

## Identity / Subscription
- Current account: `az account show`
- List subscriptions: `az account list -o table`
- Set subscription: `az account set --subscription <SUBSCRIPTION_ID_OR_NAME>`

## Compute (VM)
- List VMs: `az vm list -d -o table`
- VM details: `az vm show -g <rg> -n <vm>`

## Storage
- List accounts: `az storage account list -o table`
- Check public access: `az storage account show -g <rg> -n <acct> --query "allowBlobPublicAccess"`

## RBAC / IAM
- List role assignments: `az role assignment list --assignee <principal> -o table`
- List role definitions: `az role definition list -o table`

## Azure Functions
- List function apps: `az functionapp list -o table`

## AKS
- List clusters: `az aks list -o table`

## App Service
- List web apps: `az webapp list -o table`

## Key Vault
- List vaults: `az keyvault list -o table`

## Network
- NSGs: `az network nsg list -o table`
- Public IPs: `az network public-ip list -o table`

## Azure Monitor (metrics)
- Example metrics query:
  `az monitor metrics list --resource <resourceId> --metric "Percentage CPU" --interval PT1H`

## Costs
- Use Cost Management (read-only) via `az costmanagement` if enabled.

## Common write actions (confirm before running)
- Start/stop VM: `az vm start|stop -g <rg> -n <vm>`
- Scale AKS: `az aks scale -g <rg> -n <cluster> --node-count N`
- Delete resource: `az resource delete --ids <resourceId>`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bmdhodl",
  "slug": "azure-infra",
  "displayName": "Azure Infra",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769528070364,
    "commit": "https://github.com/clawdbot/skills/commit/6b5d0b15e3666849290aad95fcd22a10dc5a29f0"
  },
  "history": []
}
```

