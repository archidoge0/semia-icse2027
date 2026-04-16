---
name: azd-deployment
description: Deploy containerized applications to Azure Container Apps using Azure Developer CLI (azd). Use when setting up azd projects, writing azure.yaml configuration, creating Bicep infrastructure for Container Apps, configuring remote builds with ACR, implementing idempotent deployments, managing environment variables across local/.azure/Bicep, or troubleshooting azd up failures. Triggers on requests for azd configuration, Container Apps deployment, multi-service deployments, and infrastructure-as-code with Bicep.
---

# Azure Developer CLI (azd) Container Apps Deployment

Deploy containerized frontend + backend applications to Azure Container Apps with remote builds, managed identity, and idempotent infrastructure.

## Quick Start

```bash
# Initialize and deploy
azd auth login
azd init                    # Creates azure.yaml and .azure/ folder
azd env new <env-name>      # Create environment (dev, staging, prod)
azd up                      # Provision infra + build + deploy
```

## Core File Structure

```
project/
├── azure.yaml              # azd service definitions + hooks
├── infra/
│   ├── main.bicep          # Root infrastructure module
│   ├── main.parameters.json # Parameter injection from env vars
│   └── modules/
│       ├── container-apps-environment.bicep
│       └── container-app.bicep
├── .azure/
│   ├── config.json         # Default environment pointer
│   └── <env-name>/
│       ├── .env            # Environment-specific values (azd-managed)
│       └── config.json     # Environment metadata
└── src/
    ├── frontend/Dockerfile
    └── backend/Dockerfile
```

## azure.yaml Configuration

### Minimal Configuration

```yaml
name: azd-deployment
services:
  backend:
    project: ./src/backend
    language: python
    host: containerapp
    docker:
      path: ./Dockerfile
      remoteBuild: true
```

### Full Configuration with Hooks

```yaml
name: azd-deployment
metadata:
  template: my-project@1.0.0

infra:
  provider: bicep
  path: ./infra

azure:
  location: eastus2

services:
  frontend:
    project: ./src/frontend
    language: ts
    host: containerapp
    docker:
      path: ./Dockerfile
      context: .
      remoteBuild: true

  backend:
    project: ./src/backend
    language: python
    host: containerapp
    docker:
      path: ./Dockerfile
      context: .
      remoteBuild: true

hooks:
  preprovision:
    shell: sh
    run: |
      echo "Before provisioning..."
      
  postprovision:
    shell: sh
    run: |
      echo "After provisioning - set up RBAC, etc."
      
  postdeploy:
    shell: sh
    run: |
      echo "Frontend: ${SERVICE_FRONTEND_URI}"
      echo "Backend: ${SERVICE_BACKEND_URI}"
```

### Key azure.yaml Options

| Option | Description |
|--------|-------------|
| `remoteBuild: true` | Build images in Azure Container Registry (recommended) |
| `context: .` | Docker build context relative to project path |
| `host: containerapp` | Deploy to Azure Container Apps |
| `infra.provider: bicep` | Use Bicep for infrastructure |

## Environment Variables Flow

### Three-Level Configuration

1. **Local `.env`** - For local development only
2. **`.azure/<env>/.env`** - azd-managed, auto-populated from Bicep outputs
3. **`main.parameters.json`** - Maps env vars to Bicep parameters

### Parameter Injection Pattern

```json
// infra/main.parameters.json
{
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION=eastus2}" },
    "azureOpenAiEndpoint": { "value": "${AZURE_OPENAI_ENDPOINT}" }
  }
}
```

Syntax: `${VAR_NAME}` or `${VAR_NAME=default_value}`

### Setting Environment Variables

```bash
# Set for current environment
azd env set AZURE_OPENAI_ENDPOINT "https://my-openai.openai.azure.com"
azd env set AZURE_SEARCH_ENDPOINT "https://my-search.search.windows.net"

# Set during init
azd env new prod
azd env set AZURE_OPENAI_ENDPOINT "..." 
```

### Bicep Output → Environment Variable

```bicep
// In main.bicep - outputs auto-populate .azure/<env>/.env
output SERVICE_FRONTEND_URI string = frontend.outputs.uri
output SERVICE_BACKEND_URI string = backend.outputs.uri
output BACKEND_PRINCIPAL_ID string = backend.outputs.principalId
```

## Idempotent Deployments

### Why azd up is Idempotent

1. **Bicep is declarative** - Resources reconcile to desired state
2. **Remote builds tag uniquely** - Image tags include deployment timestamp
3. **ACR reuses layers** - Only changed layers upload

### Preserving Manual Changes

Custom domains added via Portal can be lost on redeploy. Preserve with hooks:

```yaml
hooks:
  preprovision:
    shell: sh
    run: |
      # Save custom domains before provision
      if az containerapp show --name "$FRONTEND_NAME" -g "$RG" &>/dev/null; then
        az containerapp show --name "$FRONTEND_NAME" -g "$RG" \
          --query "properties.configuration.ingress.customDomains" \
          -o json > /tmp/domains.json
      fi

  postprovision:
    shell: sh
    run: |
      # Verify/restore custom domains
      if [ -f /tmp/domains.json ]; then
        echo "Saved domains: $(cat /tmp/domains.json)"
      fi
```

### Handling Existing Resources

```bicep
// Reference existing ACR (don't recreate)
resource containerRegistry 'Microsoft.ContainerRegistry/registries@2023-07-01' existing = {
  name: containerRegistryName
}

// Set customDomains to null to preserve Portal-added domains
customDomains: empty(customDomainsParam) ? null : customDomainsParam
```

## Container App Service Discovery

Internal HTTP routing between Container Apps in same environment:

```bicep
// Backend reference in frontend env vars
env: [
  {
    name: 'BACKEND_URL'
    value: 'http://ca-backend-${resourceToken}'  // Internal DNS
  }
]
```

Frontend nginx proxies to internal URL:
```nginx
location /api {
    proxy_pass $BACKEND_URL;
}
```

## Managed Identity & RBAC

### Enable System-Assigned Identity

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  identity: {
    type: 'SystemAssigned'
  }
}

output principalId string = containerApp.identity.principalId
```

### Post-Provision RBAC Assignment

```yaml
hooks:
  postprovision:
    shell: sh
    run: |
      PRINCIPAL_ID="${BACKEND_PRINCIPAL_ID}"
      
      # Azure OpenAI access
      az role assignment create \
        --assignee-object-id "$PRINCIPAL_ID" \
        --assignee-principal-type ServicePrincipal \
        --role "Cognitive Services OpenAI User" \
        --scope "$OPENAI_RESOURCE_ID" 2>/dev/null || true
      
      # Azure AI Search access
      az role assignment create \
        --assignee-object-id "$PRINCIPAL_ID" \
        --role "Search Index Data Reader" \
        --scope "$SEARCH_RESOURCE_ID" 2>/dev/null || true
```

## Common Commands

```bash
# Environment management
azd env list                        # List environments
azd env select <name>               # Switch environment
azd env get-values                  # Show all env vars
azd env set KEY value               # Set variable

# Deployment
azd up                              # Full provision + deploy
azd provision                       # Infrastructure only
azd deploy                          # Code deployment only
azd deploy --service backend        # Deploy single service

# Debugging
azd show                            # Show project status
az containerapp logs show -n <app> -g <rg> --follow  # Stream logs
```

## Reference Files

- **Bicep patterns**: See [references/bicep-patterns.md](references/bicep-patterns.md) for Container Apps modules
- **Troubleshooting**: See [references/troubleshooting.md](references/troubleshooting.md) for common issues
- **azure.yaml schema**: See [references/azure-yaml-schema.md](references/azure-yaml-schema.md) for full options

## Critical Reminders

1. **Always use `remoteBuild: true`** - Local builds fail on M1/ARM Macs deploying to AMD64
2. **Bicep outputs auto-populate .azure/<env>/.env** - Don't manually edit
3. **Use `azd env set` for secrets** - Not main.parameters.json defaults
4. **Service tags (`azd-service-name`)** - Required for azd to find Container Apps
5. **`|| true` in hooks** - Prevent RBAC "already exists" errors from failing deploy

## [Additional Markdown]

### references/acceptance-criteria.md

# Azure Developer CLI (azd) Deployment Acceptance Criteria

**Skill**: `azd-deployment`
**Purpose**: Deploy containerized applications to Azure Container Apps using Azure Developer CLI (azd)
**Focus**: `azure.yaml` configuration, Bicep templates, Container Apps deployment, `azd up` workflow

---

## 1. azure.yaml Configuration

### 1.1 ✅ CORRECT: Basic Service Configuration

```yaml
name: my-app
services:
  backend:
    project: ./src/backend
    language: python
    host: containerapp
    docker:
      path: ./Dockerfile
      remoteBuild: true
```

### 1.2 ✅ CORRECT: Full Configuration with Hooks

```yaml
name: my-app
metadata:
  template: my-project@1.0.0

infra:
  provider: bicep
  path: ./infra

azure:
  location: eastus2

services:
  frontend:
    project: ./src/frontend
    language: ts
    host: containerapp
    docker:
      path: ./Dockerfile
      context: .
      remoteBuild: true

  backend:
    project: ./src/backend
    language: python
    host: containerapp
    docker:
      path: ./Dockerfile
      context: .
      remoteBuild: true

hooks:
  preprovision:
    shell: sh
    run: |
      echo "Before provisioning..."

  postprovision:
    shell: sh
    run: |
      echo "After provisioning"

  postdeploy:
    shell: sh
    run: |
      echo "Frontend: ${SERVICE_FRONTEND_URI}"
```

### 1.3 ❌ INCORRECT: Missing remoteBuild

```yaml
# WRONG - Missing remoteBuild: true causes issues on ARM Macs
services:
  backend:
    project: ./src/backend
    language: python
    host: containerapp
    docker:
      path: ./Dockerfile
```

### 1.4 ❌ INCORRECT: Wrong host type

```yaml
# WRONG - Using appservice instead of containerapp
services:
  backend:
    project: ./src/backend
    host: appservice  # Should be containerapp
```

---

## 2. Bicep Infrastructure Patterns

### 2.1 ✅ CORRECT: Container App Module

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  location: location
  tags: {
    'azd-service-name': serviceName
  }
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    environmentId: containerAppEnvironmentId
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
      registries: [
        {
          server: containerRegistryLoginServer
          identity: 'system'
        }
      ]
    }
    template: {
      containers: [
        {
          name: containerAppName
          image: imageName
          resources: {
            cpu: json('0.5')
            memory: '1Gi'
          }
          env: envVars
        }
      ]
    }
  }
}

output uri string = 'https://${containerApp.properties.configuration.ingress.fqdn}'
output principalId string = containerApp.identity.principalId
```

### 2.2 ✅ CORRECT: Parameter Injection from Environment

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION=eastus2}" },
    "azureOpenAiEndpoint": { "value": "${AZURE_OPENAI_ENDPOINT}" }
  }
}
```

### 2.3 ✅ CORRECT: azd Service Tag for Discovery

```bicep
tags: {
  'azd-service-name': serviceName  // Required for azd to find Container Apps
}
```

### 2.4 ❌ INCORRECT: Missing azd-service-name Tag

```bicep
// WRONG - Missing the required tag for azd
tags: {
  'environment': 'production'
}
// azd won't be able to find this Container App
```

### 2.5 ❌ INCORRECT: Hardcoded Values

```bicep
// WRONG - Hardcoded location
location: 'eastus2'  // Should use parameter

// WRONG - Hardcoded credentials
env: [
  {
    name: 'API_KEY'
    value: 'sk-12345'  // NEVER hardcode secrets
  }
]
```

---

## 3. Environment Variable Management

### 3.1 ✅ CORRECT: Using azd env set

```bash
# Set environment variables for deployment
azd env set AZURE_OPENAI_ENDPOINT "https://my-openai.openai.azure.com"
azd env set AZURE_SEARCH_ENDPOINT "https://my-search.search.windows.net"
```

### 3.2 ✅ CORRECT: Bicep Output to Environment

```bicep
// Outputs auto-populate .azure/<env>/.env
output SERVICE_FRONTEND_URI string = frontend.outputs.uri
output SERVICE_BACKEND_URI string = backend.outputs.uri
output BACKEND_PRINCIPAL_ID string = backend.outputs.principalId
```

### 3.3 ❌ INCORRECT: Editing .azure/<env>/.env Manually

```bash
# WRONG - Never manually edit azd-managed files
echo "MY_VAR=value" >> .azure/dev/.env
# Use azd env set instead
```

---

## 4. Deployment Commands

### 4.1 ✅ CORRECT: Full Deployment Flow

```bash
# Initialize project
azd auth login
azd init
azd env new dev

# Set environment-specific values
azd env set AZURE_OPENAI_ENDPOINT "https://..."

# Deploy everything
azd up
```

### 4.2 ✅ CORRECT: Deploy Single Service

```bash
# Deploy only the backend service
azd deploy --service backend
```

### 4.3 ✅ CORRECT: Separate Provision and Deploy

```bash
# Infrastructure only
azd provision

# Code deployment only
azd deploy
```

### 4.4 ❌ INCORRECT: Using az CLI Instead of azd

```bash
# WRONG - Don't mix az and azd for container app deployment
az containerapp up --name my-app
# Should use azd deploy
```

---

## 5. Hooks and Post-Deployment

### 5.1 ✅ CORRECT: Post-Provision RBAC Assignment

```yaml
hooks:
  postprovision:
    shell: sh
    run: |
      PRINCIPAL_ID="${BACKEND_PRINCIPAL_ID}"
      
      # Azure OpenAI access
      az role assignment create \
        --assignee-object-id "$PRINCIPAL_ID" \
        --assignee-principal-type ServicePrincipal \
        --role "Cognitive Services OpenAI User" \
        --scope "$OPENAI_RESOURCE_ID" 2>/dev/null || true
```

### 5.2 ✅ CORRECT: Hook Error Handling

```yaml
hooks:
  postprovision:
    shell: sh
    run: |
      # Use || true to prevent "already exists" from failing deploy
      az role assignment create ... 2>/dev/null || true
```

### 5.3 ❌ INCORRECT: Missing Error Suppression

```yaml
# WRONG - RBAC "already exists" errors will fail the deployment
hooks:
  postprovision:
    shell: sh
    run: |
      az role assignment create \
        --assignee-object-id "$PRINCIPAL_ID" \
        --role "Cognitive Services OpenAI User" \
        --scope "$OPENAI_RESOURCE_ID"
      # Missing || true
```

---

## 6. Container Apps Service Discovery

### 6.1 ✅ CORRECT: Internal Service Communication

```bicep
// In frontend env vars, reference backend via internal DNS
env: [
  {
    name: 'BACKEND_URL'
    value: 'http://ca-backend-${resourceToken}'  // Internal DNS
  }
]
```

### 6.2 ❌ INCORRECT: Using External URL for Internal Communication

```bicep
// WRONG - Using external URL for service-to-service communication
env: [
  {
    name: 'BACKEND_URL'
    value: 'https://ca-backend.azurecontainerapps.io'  // Should use internal DNS
  }
]
```

---

## 7. Project Structure

### 7.1 ✅ CORRECT: Standard azd Project Structure

```
project/
├── azure.yaml              # azd service definitions
├── infra/
│   ├── main.bicep          # Root infrastructure module
│   ├── main.parameters.json # Parameter injection
│   └── modules/
│       ├── container-apps-environment.bicep
│       └── container-app.bicep
├── .azure/
│   └── <env-name>/
│       └── .env            # azd-managed environment values
└── src/
    ├── frontend/
    │   └── Dockerfile
    └── backend/
        └── Dockerfile
```

### 7.2 ❌ INCORRECT: Missing infra Directory

```
# WRONG - Missing infrastructure definition
project/
├── azure.yaml
└── src/
    └── backend/
        └── Dockerfile
# No infra/ directory - azd can't provision
```

---

## 8. Managed Identity Configuration

### 8.1 ✅ CORRECT: System-Assigned Identity

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  identity: {
    type: 'SystemAssigned'
  }
}

// Export principal ID for RBAC assignments
output principalId string = containerApp.identity.principalId
```

### 8.2 ✅ CORRECT: ACR Pull with Managed Identity

```bicep
configuration: {
  registries: [
    {
      server: containerRegistryLoginServer
      identity: 'system'  // Use managed identity for ACR pull
    }
  ]
}
```

### 8.3 ❌ INCORRECT: Using Admin Credentials for ACR

```bicep
// WRONG - Don't use admin credentials
configuration: {
  registries: [
    {
      server: containerRegistryLoginServer
      username: registryUsername
      passwordSecretRef: 'acr-password'  // Should use managed identity
    }
  ]
}
```

---

## 9. Anti-Patterns Summary

| Anti-Pattern | Impact | Fix |
|--------------|--------|-----|
| Missing `remoteBuild: true` | Build fails on ARM Macs | Add `remoteBuild: true` to docker config |
| Missing `azd-service-name` tag | azd can't discover Container Apps | Add tag to Bicep resource |
| Hardcoded secrets in Bicep | Security vulnerability | Use `azd env set` and Key Vault |
| Manual `.azure/.env` edits | Values overwritten by azd | Use `azd env set` |
| Missing `|| true` in hooks | RBAC errors fail deployment | Add error suppression |
| External URLs for internal services | Unnecessary network hops | Use internal DNS |
| ACR admin credentials | Security risk | Use managed identity |

---

## 10. Checklist for azd Deployment

- [ ] `azure.yaml` has `remoteBuild: true` for all services
- [ ] `host: containerapp` specified for Container Apps
- [ ] `infra/` directory contains Bicep modules
- [ ] `main.parameters.json` uses `${VAR}` syntax for env injection
- [ ] All Container Apps have `azd-service-name` tag
- [ ] System-assigned managed identity enabled
- [ ] ACR pull uses managed identity, not admin credentials
- [ ] Hooks use `|| true` for idempotent RBAC assignments
- [ ] Internal service communication uses internal DNS
- [ ] No hardcoded credentials or endpoints in Bicep
- [ ] Environment-specific values set via `azd env set`

### references/azure-yaml-schema.md

# azure.yaml Complete Schema Reference

## Table of Contents

1. [Root Properties](#root-properties)
2. [Services Configuration](#services-configuration)
3. [Infrastructure Configuration](#infrastructure-configuration)
4. [Hooks Configuration](#hooks-configuration)
5. [Complete Example](#complete-example)

---

## Root Properties

```yaml
# Required: Project name (used for resource naming)
name: my-project

# Optional: Template metadata
metadata:
  template: my-project@1.0.0

# Optional: Workflow customization
workflow:
  # Skip interactive prompts
  # NOTE: Requires env vars to be pre-set
  interactivity: "none"

# Optional: Default Azure settings
azure:
  location: eastus2  # Default region
```

---

## Services Configuration

### Minimal Service

```yaml
services:
  backend:
    project: ./src/backend     # Path to service code
    language: python           # python, ts, js, csharp, java, go
    host: containerapp         # containerapp, appservice, function, staticwebapp
```

### Full Service Options

```yaml
services:
  backend:
    # Required
    project: ./src/backend
    language: python
    host: containerapp

    # Docker configuration (for containerapp/appservice)
    docker:
      path: ./Dockerfile       # Relative to project path
      context: .               # Build context relative to project
      remoteBuild: true        # Build in Azure (recommended)
      # platform: linux/amd64  # Optional: target platform

    # Resource configuration
    resourceName: my-backend-app  # Override auto-generated name

    # Hooks specific to this service
    hooks:
      prepackage:
        shell: sh
        run: |
          echo "Before packaging..."
      
      postdeploy:
        shell: sh
        run: |
          echo "After deploying..."
```

### Service Languages

| Language | Value | Notes |
|----------|-------|-------|
| Python | `python` | Uses requirements.txt or pyproject.toml |
| TypeScript | `ts` | Uses package.json |
| JavaScript | `js` | Uses package.json |
| C# | `csharp` | Uses .csproj |
| Java | `java` | Uses pom.xml or build.gradle |
| Go | `go` | Uses go.mod |

### Service Hosts

| Host | Value | Description |
|------|-------|-------------|
| Container Apps | `containerapp` | Azure Container Apps |
| App Service | `appservice` | Azure App Service |
| Functions | `function` | Azure Functions |
| Static Web Apps | `staticwebapp` | Azure Static Web Apps |
| AKS | `aks` | Azure Kubernetes Service |

---

## Infrastructure Configuration

### Bicep Provider

```yaml
infra:
  provider: bicep
  path: ./infra              # Path to infra folder
  module: main               # Optional: main module name (default: main)
```

### Terraform Provider

```yaml
infra:
  provider: terraform
  path: ./infra
```

### Parameters Override

```yaml
infra:
  provider: bicep
  path: ./infra
  # Override parameters for specific environments
  parameters:
    - name: environmentName
      value: ${AZURE_ENV_NAME}
    - name: location
      value: eastus2
```

---

## Hooks Configuration

### Available Hook Points

| Hook | Timing | Use Case |
|------|--------|----------|
| `prerestore` | Before package restore | Pre-install setup |
| `postrestore` | After package restore | Post-install setup |
| `preprovision` | Before infra deployment | Save existing state |
| `postprovision` | After infra deployment | RBAC, DNS, config |
| `prepackage` | Before app packaging | Build steps |
| `postpackage` | After app packaging | Verification |
| `predeploy` | Before app deployment | Pre-deploy checks |
| `postdeploy` | After app deployment | Smoke tests, notifications |
| `predown` | Before resource deletion | Backup, confirmation |
| `postdown` | After resource deletion | Cleanup |

### Hook Properties

```yaml
hooks:
  postprovision:
    # Shell to use (sh, bash, pwsh, powershell)
    shell: sh
    
    # Inline script
    run: |
      echo "Running post-provision..."
      az role assignment create ...
    
    # OR external script
    # run: ./scripts/post-provision.sh
    
    # Continue on error (default: false)
    continueOnError: false
    
    # Run interactively (default: false)
    interactive: false
    
    # Working directory (default: project root)
    cwd: ./scripts
```

### Hook Environment Variables

Available in all hooks:

```bash
# Azure context
${AZURE_ENV_NAME}           # Current environment name
${AZURE_LOCATION}           # Deployment location
${AZURE_SUBSCRIPTION_ID}    # Subscription ID
${AZURE_RESOURCE_GROUP}     # Resource group name

# Service URLs (after provision/deploy)
${SERVICE_<NAME>_URI}       # e.g., SERVICE_BACKEND_URI
${SERVICE_<NAME>_IMAGE_NAME} # Full image path

# Bicep outputs (after provision)
# Any output from main.bicep becomes an env var
${BACKEND_PRINCIPAL_ID}     # If output in Bicep
```

### Service-Specific Hooks

```yaml
services:
  backend:
    project: ./src/backend
    hooks:
      predeploy:
        shell: sh
        run: |
          echo "Deploying backend..."
```

---

## Complete Example

```yaml
# azure.yaml - Full configuration example
name: wef-foundry-demos

metadata:
  template: wef-foundry-demos@1.0.0

infra:
  provider: bicep
  path: ./infra

azure:
  location: eastus2

services:
  frontend:
    project: ./src/frontend
    language: ts
    host: containerapp
    docker:
      path: ./Dockerfile
      context: .
      remoteBuild: true

  backend:
    project: ./src/backend
    language: python
    host: containerapp
    docker:
      path: ./Dockerfile
      context: .
      remoteBuild: true

hooks:
  preprovision:
    shell: sh
    run: |
      echo "=== Pre-Provision ==="
      # Save custom domains before provision might reset them
      FRONTEND_NAME="ca-frontend-$(echo ${AZURE_ENV_NAME} | tr '[:upper:]' '[:lower:]')"
      RG_NAME="${AZURE_RESOURCE_GROUP:-rg-${AZURE_ENV_NAME}}"
      
      if az containerapp show -n "$FRONTEND_NAME" -g "$RG_NAME" &>/dev/null; then
        az containerapp show -n "$FRONTEND_NAME" -g "$RG_NAME" \
          --query "properties.configuration.ingress.customDomains" \
          -o json > /tmp/domains.json 2>/dev/null || echo "[]" > /tmp/domains.json
      fi

  postprovision:
    shell: sh
    run: |
      echo "=== Post-Provision ==="
      echo "Setting up RBAC for managed identity..."
      
      PRINCIPAL_ID="${BACKEND_PRINCIPAL_ID}"
      
      if [ -n "$PRINCIPAL_ID" ]; then
        # Azure OpenAI access
        if [ -n "$AZURE_OPENAI_ENDPOINT" ]; then
          OPENAI_NAME=$(echo "$AZURE_OPENAI_ENDPOINT" | sed 's|https://||' | sed 's|\..*||')
          OPENAI_ID=$(az cognitiveservices account list \
            --query "[?name=='$OPENAI_NAME'].id" -o tsv 2>/dev/null | head -1)
          
          if [ -n "$OPENAI_ID" ]; then
            az role assignment create \
              --assignee-object-id "$PRINCIPAL_ID" \
              --assignee-principal-type ServicePrincipal \
              --role "Cognitive Services OpenAI User" \
              --scope "$OPENAI_ID" 2>/dev/null || echo "Role may already exist"
          fi
        fi
        
        # Azure AI Search access
        if [ -n "$AZURE_SEARCH_ENDPOINT" ]; then
          SEARCH_NAME=$(echo "$AZURE_SEARCH_ENDPOINT" | sed 's|https://||' | sed 's|\..*||')
          SEARCH_ID=$(az resource list \
            --resource-type "Microsoft.Search/searchServices" \
            --query "[?name=='$SEARCH_NAME'].id" -o tsv 2>/dev/null | head -1)
          
          if [ -n "$SEARCH_ID" ]; then
            az role assignment create \
              --assignee-object-id "$PRINCIPAL_ID" \
              --assignee-principal-type ServicePrincipal \
              --role "Search Index Data Reader" \
              --scope "$SEARCH_ID" 2>/dev/null || true
          fi
        fi
        
        echo "RBAC setup complete."
      fi

  predeploy:
    shell: sh
    run: |
      echo "=== Pre-Deploy ==="
      echo "Building and deploying services..."

  postdeploy:
    shell: sh
    run: |
      echo ""
      echo "=========================================="
      echo "         Deployment Complete!            "
      echo "=========================================="
      echo ""
      echo "Frontend: ${SERVICE_FRONTEND_URI}"
      echo "Backend:  ${SERVICE_BACKEND_URI}"
      echo ""
      echo "Health:   ${SERVICE_BACKEND_URI}/api/health"
      echo ""
```

---

## Environment-Specific Configuration

### Using Multiple Environments

```bash
# Create environments
azd env new dev
azd env new staging  
azd env new prod

# Set environment-specific values
azd env select dev
azd env set AZURE_OPENAI_ENDPOINT "https://dev-openai.openai.azure.com"

azd env select prod
azd env set AZURE_OPENAI_ENDPOINT "https://prod-openai.openai.azure.com"

# Deploy specific environment
azd env select prod
azd up
```

### Environment Files

```
.azure/
├── config.json              # {"defaultEnvironment": "prod"}
├── dev/
│   ├── .env                 # Auto-generated from Bicep outputs
│   └── config.json          # Environment metadata
├── staging/
│   ├── .env
│   └── config.json
└── prod/
    ├── .env
    └── config.json
```

### references/bicep-patterns.md

# Bicep Patterns for Azure Container Apps

## Table of Contents

1. [Main Bicep Structure](#main-bicep-structure)
2. [Container Apps Environment Module](#container-apps-environment-module)
3. [Container App Module](#container-app-module)
4. [Resource Naming Conventions](#resource-naming-conventions)
5. [Environment Variables Pattern](#environment-variables-pattern)

---

## Main Bicep Structure

### Subscription-Scoped Deployment

```bicep
targetScope = 'subscription'

@minLength(1)
@maxLength(64)
@description('Name of the environment')
param environmentName string

@minLength(1)
@description('Primary location for all resources')
param location string

@description('Name of the resource group')
param resourceGroupName string = ''

// External service parameters
@description('Azure OpenAI service endpoint')
param azureOpenAiEndpoint string = ''

@description('Azure AI Search endpoint')
param azureSearchEndpoint string = ''

// Tags applied to all resources
var tags = {
  'azd-env-name': environmentName
  project: 'my-project'
}

// Generate unique suffix for resource names
var resourceToken = toLower(uniqueString(subscription().id, environmentName, location))

// Resource Group
resource rg 'Microsoft.Resources/resourceGroups@2022-09-01' = {
  name: !empty(resourceGroupName) ? resourceGroupName : 'rg-${environmentName}'
  location: location
  tags: tags
}

// Container Apps Environment (includes ACR and Log Analytics)
module containerAppsEnvironment 'modules/container-apps-environment.bicep' = {
  name: 'container-apps-environment'
  scope: rg
  params: {
    name: 'cae-${resourceToken}'
    location: location
    tags: tags
  }
}

// Backend Container App
module backend 'modules/container-app.bicep' = {
  name: 'backend'
  scope: rg
  params: {
    name: 'ca-backend-${resourceToken}'
    location: location
    tags: union(tags, { 'azd-service-name': 'backend' })
    containerAppsEnvironmentId: containerAppsEnvironment.outputs.id
    containerRegistryName: containerAppsEnvironment.outputs.registryName
    containerImage: 'mcr.microsoft.com/azuredocs/containerapps-helloworld:latest'
    targetPort: 8000
    env: [
      { name: 'AZURE_OPENAI_ENDPOINT', value: azureOpenAiEndpoint }
      { name: 'AZURE_SEARCH_ENDPOINT', value: azureSearchEndpoint }
    ]
  }
}

// Frontend Container App (depends on backend for internal URL)
module frontend 'modules/container-app.bicep' = {
  name: 'frontend'
  scope: rg
  params: {
    name: 'ca-frontend-${resourceToken}'
    location: location
    tags: union(tags, { 'azd-service-name': 'frontend' })
    containerAppsEnvironmentId: containerAppsEnvironment.outputs.id
    containerRegistryName: containerAppsEnvironment.outputs.registryName
    containerImage: 'mcr.microsoft.com/azuredocs/containerapps-helloworld:latest'
    targetPort: 80
    env: [
      { name: 'BACKEND_URL', value: 'http://ca-backend-${resourceToken}' }
    ]
  }
}

// Outputs - these auto-populate .azure/<env>/.env
output AZURE_LOCATION string = location
output AZURE_CONTAINER_REGISTRY_ENDPOINT string = containerAppsEnvironment.outputs.registryEndpoint
output SERVICE_FRONTEND_URI string = frontend.outputs.uri
output SERVICE_BACKEND_URI string = backend.outputs.uri
output BACKEND_PRINCIPAL_ID string = backend.outputs.principalId
```

---

## Container Apps Environment Module

```bicep
// modules/container-apps-environment.bicep

@description('Name of the Container Apps environment')
param name string

@description('Location for the resource')
param location string = resourceGroup().location

@description('Tags for the resource')
param tags object = {}

// Log Analytics workspace for Container Apps
resource logAnalyticsWorkspace 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: 'log-${name}'
  location: location
  tags: tags
  properties: {
    sku: { name: 'PerGB2018' }
    retentionInDays: 30
  }
}

// Container Registry for image storage
resource containerRegistry 'Microsoft.ContainerRegistry/registries@2023-07-01' = {
  name: replace('acr${name}', '-', '')  // ACR names can't have hyphens
  location: location
  tags: tags
  sku: { name: 'Basic' }
  properties: {
    adminUserEnabled: true  // Required for Container Apps pull
  }
}

// Container Apps Environment
resource containerAppsEnvironment 'Microsoft.App/managedEnvironments@2023-05-01' = {
  name: name
  location: location
  tags: tags
  properties: {
    appLogsConfiguration: {
      destination: 'log-analytics'
      logAnalyticsConfiguration: {
        customerId: logAnalyticsWorkspace.properties.customerId
        sharedKey: logAnalyticsWorkspace.listKeys().primarySharedKey
      }
    }
  }
}

output id string = containerAppsEnvironment.id
output name string = containerAppsEnvironment.name
output registryEndpoint string = containerRegistry.properties.loginServer
output registryName string = containerRegistry.name
```

---

## Container App Module

```bicep
// modules/container-app.bicep

@description('Name of the Container App')
param name string

@description('Location for the resource')
param location string = resourceGroup().location

@description('Tags for the resource')
param tags object = {}

@description('Container Apps Environment ID')
param containerAppsEnvironmentId string

@description('Container Registry name')
param containerRegistryName string

@description('Container image to deploy')
param containerImage string

@description('Target port for the container')
param targetPort int = 80

@description('Environment variables')
param env array = []

@description('CPU cores')
param cpu string = '0.5'

@description('Memory')
param memory string = '1Gi'

@description('Minimum replicas')
param minReplicas int = 1

@description('Maximum replicas')
param maxReplicas int = 3

@description('Custom domains (empty preserves Portal-added domains)')
param customDomains array = []

// Reference existing ACR
resource containerRegistry 'Microsoft.ContainerRegistry/registries@2023-07-01' existing = {
  name: containerRegistryName
}

resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: name
  location: location
  tags: tags
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    managedEnvironmentId: containerAppsEnvironmentId
    configuration: {
      ingress: {
        external: true
        targetPort: targetPort
        transport: 'auto'
        allowInsecure: false
        // null preserves existing Portal-added domains
        customDomains: empty(customDomains) ? null : customDomains
      }
      registries: [
        {
          server: containerRegistry.properties.loginServer
          username: containerRegistry.listCredentials().username
          passwordSecretRef: 'acr-password'
        }
      ]
      secrets: [
        {
          name: 'acr-password'
          value: containerRegistry.listCredentials().passwords[0].value
        }
      ]
    }
    template: {
      containers: [
        {
          name: 'main'
          image: containerImage
          resources: {
            cpu: json(cpu)
            memory: memory
          }
          env: env
        }
      ]
      scale: {
        minReplicas: minReplicas
        maxReplicas: maxReplicas
        rules: [
          {
            name: 'http-scale-rule'
            http: {
              metadata: { concurrentRequests: '100' }
            }
          }
        ]
      }
    }
  }
}

output id string = containerApp.id
output name string = containerApp.name
output fqdn string = containerApp.properties.configuration.ingress.fqdn
output uri string = 'https://${containerApp.properties.configuration.ingress.fqdn}'
output principalId string = containerApp.identity.principalId
```

---

## Resource Naming Conventions

```bicep
// Generate unique, deterministic suffix
var resourceToken = toLower(uniqueString(subscription().id, environmentName, location))

// Resource naming patterns
var names = {
  resourceGroup: 'rg-${environmentName}'
  containerAppsEnv: 'cae-${resourceToken}'
  containerRegistry: 'acr${replace(resourceToken, '-', '')}'  // No hyphens
  logAnalytics: 'log-cae-${resourceToken}'
  backendApp: 'ca-backend-${resourceToken}'
  frontendApp: 'ca-frontend-${resourceToken}'
}
```

---

## Environment Variables Pattern

### Passing Secrets via azd env

```bicep
// In main.bicep - reference from parameters
param azureOpenAiApiKey string = ''

// In container env
env: [
  {
    name: 'AZURE_OPENAI_API_KEY'
    secretRef: 'openai-key'  // Reference secret
  }
]

// In secrets array
secrets: [
  {
    name: 'openai-key'
    value: azureOpenAiApiKey
  }
]
```

### Using Key Vault References (Production)

```bicep
@description('Key Vault name')
param keyVaultName string

resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' existing = {
  name: keyVaultName
}

// In container app secrets
secrets: [
  {
    name: 'openai-key'
    keyVaultUrl: '${keyVault.properties.vaultUri}secrets/openai-api-key'
    identity: 'system'
  }
]
```

### Static vs Dynamic Env Vars

```bicep
env: [
  // Static - known at deploy time
  { name: 'PORT', value: '8000' }
  
  // Dynamic - from parameters
  { name: 'AZURE_OPENAI_ENDPOINT', value: azureOpenAiEndpoint }
  
  // Internal service discovery
  { name: 'BACKEND_URL', value: 'http://ca-backend-${resourceToken}' }
  
  // Secret reference
  { name: 'API_KEY', secretRef: 'api-key-secret' }
]
```

### references/troubleshooting.md

# Azure Developer CLI (azd) Troubleshooting Guide

## Table of Contents

1. [Build Failures](#build-failures)
2. [Deployment Failures](#deployment-failures)
3. [Environment Configuration](#environment-configuration)
4. [Container App Issues](#container-app-issues)
5. [Networking Issues](#networking-issues)
6. [RBAC and Permissions](#rbac-and-permissions)

---

## Build Failures

### Remote Build Fails - "Cannot find Dockerfile"

**Symptom:**
```
Error: cannot find Dockerfile at ./Dockerfile
```

**Solution:** Ensure `docker.path` is relative to `project` path:
```yaml
services:
  backend:
    project: ./src/backend
    docker:
      path: ./Dockerfile      # Relative to ./src/backend
      context: .              # Build context is ./src/backend
```

### ARM64 Build on x86 Failure

**Symptom:**
```
exec format error
```

**Solution:** Use remote builds (executed on Azure's x86 infrastructure):
```yaml
services:
  backend:
    docker:
      remoteBuild: true    # Always use for M1/M2 Macs
```

### ACR Push Fails - "Unauthorized"

**Symptom:**
```
denied: requested access to the resource is denied
```

**Solutions:**
1. Verify ACR admin credentials enabled:
   ```bicep
   properties: {
     adminUserEnabled: true
   }
   ```

2. Re-authenticate:
   ```bash
   azd auth login
   az acr login --name <acr-name>
   ```

---

## Deployment Failures

### Service Not Found After Deploy

**Symptom:** `azd deploy` succeeds but service not updated

**Solution:** Ensure `azd-service-name` tag matches azure.yaml service name:
```bicep
tags: union(tags, { 'azd-service-name': 'backend' })  // Must match
```

```yaml
services:
  backend:   # This name must match the tag
    project: ./src/backend
```

### Provision Completes but Deploy Fails

**Symptom:**
```
Error: could not find container app for service 'frontend'
```

**Solution:** Run provision again to create the Container Apps:
```bash
azd provision
azd deploy
```

Or run both:
```bash
azd up
```

### Hook Script Fails

**Symptom:**
```
Error: hook 'postprovision' failed with exit code 1
```

**Solutions:**
1. Add error handling to hooks:
   ```yaml
   hooks:
     postprovision:
       shell: sh
       run: |
         set -e  # Exit on error (optional)
         az role assignment create ... 2>/dev/null || true  # Ignore "exists" errors
   ```

2. Debug by running hook commands manually

---

## Environment Configuration

### Environment Variable Not Available in Container

**Symptom:** App can't read expected environment variable

**Diagnosis:**
```bash
# Check what's in .azure/<env>/.env
azd env get-values

# Check container app env vars
az containerapp show -n <app-name> -g <rg> \
  --query "properties.template.containers[0].env"
```

**Solutions:**

1. **Variable not in parameters.json:**
   ```json
   {
     "parameters": {
       "myVar": { "value": "${MY_VAR}" }
     }
   }
   ```

2. **Variable not passed to Bicep:**
   ```bicep
   param myVar string = ''
   
   env: [
     { name: 'MY_VAR', value: myVar }
   ]
   ```

3. **Variable not set in environment:**
   ```bash
   azd env set MY_VAR "value"
   ```

### Resetting an Environment

```bash
# Delete and recreate
azd env delete <env-name>
azd env new <env-name>

# Or manually clear
rm -rf .azure/<env-name>
```

---

## Container App Issues

### Container Keeps Restarting

**Symptom:** Container in restart loop, never healthy

**Diagnosis:**
```bash
# Check logs
az containerapp logs show -n <app> -g <rg> --type system
az containerapp logs show -n <app> -g <rg> --type console
```

**Common Causes:**

1. **Health check failing:**
   ```dockerfile
   HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
     CMD curl -f http://localhost:8000/health || exit 1
   ```

2. **Missing environment variable:**
   - App crashes on startup due to missing config
   - Check env vars passed in Bicep

3. **Port mismatch:**
   ```bicep
   targetPort: 8000  // Must match Dockerfile EXPOSE and app listen port
   ```

### Custom Domain Lost After Redeploy

**Symptom:** Custom domain configured in Portal disappears after `azd up`

**Solution:** Set `customDomains` to `null` in Bicep to preserve:
```bicep
configuration: {
  ingress: {
    customDomains: empty(customDomainsParam) ? null : customDomainsParam
  }
}
```

And save/restore in hooks (see azure.yaml patterns).

### Scaling Not Working

**Symptom:** App doesn't scale despite load

**Solution:** Verify scale rules:
```bicep
scale: {
  minReplicas: 1
  maxReplicas: 10
  rules: [
    {
      name: 'http-scale-rule'
      http: {
        metadata: { concurrentRequests: '100' }
      }
    }
  ]
}
```

---

## Networking Issues

### Frontend Can't Reach Backend

**Symptom:** 502/504 errors on /api calls

**Diagnosis:**
```bash
# Check backend is running
az containerapp show -n <backend> -g <rg> \
  --query "properties.runningStatus"

# Check internal URL
az containerapp show -n <backend> -g <rg> \
  --query "properties.configuration.ingress.fqdn"
```

**Solutions:**

1. **Use internal HTTP, not HTTPS:**
   ```bicep
   env: [
     { name: 'BACKEND_URL', value: 'http://ca-backend-${token}' }  // HTTP!
   ]
   ```

2. **Verify same Container Apps environment:**
   ```bicep
   // Both must use same environment
   containerAppsEnvironmentId: containerAppsEnvironment.outputs.id
   ```

3. **Check nginx proxy config:**
   ```nginx
   location /api {
       proxy_pass $BACKEND_URL;
       proxy_set_header Host $proxy_host;  // Important for internal routing
   }
   ```

### CORS Errors

**Symptom:** Browser blocks cross-origin requests

**Solution:** Set CORS in backend env:
```bicep
env: [
  { name: 'CORS_ORIGINS', value: '*' }  // Or specific origins in production
]
```

---

## RBAC and Permissions

### Role Assignment Fails in Hook

**Symptom:**
```
The role assignment already exists
```

**Solution:** Suppress error:
```yaml
hooks:
  postprovision:
    run: |
      az role assignment create ... 2>/dev/null || true
```

### Backend Can't Access Azure OpenAI

**Symptom:**
```
AuthenticationError: DefaultAzureCredential failed
```

**Diagnosis:**
```bash
# Check managed identity exists
az containerapp show -n <app> -g <rg> \
  --query "identity.principalId"

# Check role assignments
az role assignment list --assignee <principal-id>
```

**Solution:** Assign role in postprovision hook:
```yaml
postprovision:
  run: |
    az role assignment create \
      --assignee-object-id "${BACKEND_PRINCIPAL_ID}" \
      --assignee-principal-type ServicePrincipal \
      --role "Cognitive Services OpenAI User" \
      --scope "$OPENAI_RESOURCE_ID"
```

### Getting Resource IDs for RBAC

```bash
# Azure OpenAI
OPENAI_ID=$(az cognitiveservices account list \
  --query "[?name=='$OPENAI_NAME'].id" -o tsv)

# Azure AI Search
SEARCH_ID=$(az resource list \
  --resource-type "Microsoft.Search/searchServices" \
  --query "[?name=='$SEARCH_NAME'].id" -o tsv)
```

---

## Common Commands for Debugging

```bash
# Show project state
azd show

# Stream container logs
az containerapp logs show -n <app> -g <rg> --follow

# Check deployment status
az containerapp revision list -n <app> -g <rg> \
  --query "[].{name:name, active:active, traffic:trafficWeight}"

# Get container app URL
az containerapp show -n <app> -g <rg> --query "properties.configuration.ingress.fqdn"

# List all env vars
azd env get-values

# Manual deploy single service
azd deploy --service backend

# Verbose output
azd up --debug
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thegovind",
  "slug": "azd-deployment",
  "displayName": "Azd Deployment for Azure",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769835675007,
    "commit": "https://github.com/clawdbot/skills/commit/7e1ffda77af52e053b6530a78260f663c89b804d"
  },
  "history": []
}
```

