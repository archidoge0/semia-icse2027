---
name: mongodb-atlas-admin
description: "Manage MongoDB Atlas clusters, projects, users, backups, and alerts via the Atlas Admin API v2. Use when: (1) Creating, scaling, or deleting Atlas clusters, (2) Managing database users and IP access lists, (3) Configuring backups, snapshots, and restore jobs, (4) Setting up alerts and monitoring, (5) Managing projects and organizations, (6) Viewing cluster metrics and logs. Requires Atlas API keys (public/private) or service account credentials."
metadata: {"clawdbot":{"emoji":"🍃","requires":{"bins":["curl","jq"]},"author":{"name":"Michael Lynn","github":"mrlynn","website":"https://mlynn.org","linkedin":"https://linkedin.com/in/mlynn"}}}
---

# MongoDB Atlas Admin

Manage MongoDB Atlas infrastructure programmatically via the Atlas Administration API v2.

## Authentication

Atlas API uses HTTP Digest Authentication with API keys or OAuth2 with service accounts.

### API Keys (Legacy but simpler)

```bash
# Set credentials
export ATLAS_PUBLIC_KEY="your-public-key"
export ATLAS_PRIVATE_KEY="your-private-key"

# All requests use digest auth
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" \
  --digest \
  --header "Accept: application/vnd.atlas.2025-03-12+json" \
  --header "Content-Type: application/json" \
  "https://cloud.mongodb.com/api/atlas/v2/..."
```

### Service Accounts (OAuth2 - Recommended)

```bash
# Get access token
TOKEN=$(curl -s --request POST \
  "https://cloud.mongodb.com/api/oauth/token" \
  --header "Content-Type: application/x-www-form-urlencoded" \
  --data "grant_type=client_credentials&client_id=${CLIENT_ID}&client_secret=${CLIENT_SECRET}" \
  | jq -r '.access_token')

# Use token (valid 1 hour)
curl --header "Authorization: Bearer ${TOKEN}" \
  --header "Accept: application/vnd.atlas.2025-03-12+json" \
  "https://cloud.mongodb.com/api/atlas/v2/..."
```

## Quick Reference

| Task | Endpoint | Method |
|------|----------|--------|
| List projects | `/groups` | GET |
| Create project | `/groups` | POST |
| List clusters | `/groups/{groupId}/clusters` | GET |
| Create cluster | `/groups/{groupId}/clusters` | POST |
| Get cluster | `/groups/{groupId}/clusters/{clusterName}` | GET |
| Update cluster | `/groups/{groupId}/clusters/{clusterName}` | PATCH |
| Delete cluster | `/groups/{groupId}/clusters/{clusterName}` | DELETE |
| List DB users | `/groups/{groupId}/databaseUsers` | GET |
| Create DB user | `/groups/{groupId}/databaseUsers` | POST |
| List IP access | `/groups/{groupId}/accessList` | GET |
| Add IP access | `/groups/{groupId}/accessList` | POST |

---

## Clusters

### List All Clusters in Project

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters"
```

### Get Cluster Details

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters/${CLUSTER_NAME}"
```

### Create Cluster (M10+)

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X POST "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters" \
  -d '{
    "name": "my-cluster",
    "clusterType": "REPLICASET",
    "replicationSpecs": [{
      "regionConfigs": [{
        "providerName": "AWS",
        "regionName": "US_EAST_1",
        "priority": 7,
        "electableSpecs": {
          "instanceSize": "M10",
          "nodeCount": 3
        }
      }]
    }]
  }'
```

### Create Free Tier Cluster (M0)

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X POST "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters" \
  -d '{
    "name": "free-cluster",
    "clusterType": "REPLICASET",
    "replicationSpecs": [{
      "regionConfigs": [{
        "providerName": "TENANT",
        "backingProviderName": "AWS",
        "regionName": "US_EAST_1",
        "priority": 7,
        "electableSpecs": {
          "instanceSize": "M0",
          "nodeCount": 3
        }
      }]
    }]
  }'
```

### Scale Cluster (Change Instance Size)

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X PATCH "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters/${CLUSTER_NAME}" \
  -d '{
    "replicationSpecs": [{
      "regionConfigs": [{
        "providerName": "AWS",
        "regionName": "US_EAST_1",
        "priority": 7,
        "electableSpecs": {
          "instanceSize": "M20",
          "nodeCount": 3
        }
      }]
    }]
  }'
```

### Delete Cluster

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -X DELETE "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters/${CLUSTER_NAME}"
```

### Pause/Resume Cluster

```bash
# Pause (M10+ only)
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X PATCH "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters/${CLUSTER_NAME}" \
  -d '{"paused": true}'

# Resume
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X PATCH "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters/${CLUSTER_NAME}" \
  -d '{"paused": false}'
```

---

## Projects (Groups)

### List All Projects

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  "https://cloud.mongodb.com/api/atlas/v2/groups"
```

### Create Project

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X POST "https://cloud.mongodb.com/api/atlas/v2/groups" \
  -d '{
    "name": "my-project",
    "orgId": "YOUR_ORG_ID"
  }'
```

### Delete Project

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -X DELETE "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}"
```

---

## Database Users

### List Database Users

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/databaseUsers"
```

### Create Database User

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X POST "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/databaseUsers" \
  -d '{
    "databaseName": "admin",
    "username": "myuser",
    "password": "securePassword123!",
    "roles": [{
      "databaseName": "admin",
      "roleName": "readWriteAnyDatabase"
    }]
  }'
```

### Delete Database User

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -X DELETE "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/databaseUsers/admin/${USERNAME}"
```

---

## IP Access List

### List IP Access Entries

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/accessList"
```

### Add IP Address

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X POST "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/accessList" \
  -d '[{
    "ipAddress": "192.168.1.1",
    "comment": "Office IP"
  }]'
```

### Allow All IPs (Development Only!)

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X POST "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/accessList" \
  -d '[{
    "cidrBlock": "0.0.0.0/0",
    "comment": "Allow all - DEV ONLY"
  }]'
```

---

## Backups & Snapshots

### List Snapshots

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters/${CLUSTER_NAME}/backup/snapshots"
```

### Take On-Demand Snapshot

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X POST "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters/${CLUSTER_NAME}/backup/snapshots" \
  -d '{
    "description": "Pre-deployment snapshot",
    "retentionInDays": 7
  }'
```

### Restore From Snapshot

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  -H "Content-Type: application/json" \
  -X POST "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/clusters/${CLUSTER_NAME}/backup/restoreJobs" \
  -d '{
    "snapshotId": "SNAPSHOT_ID",
    "deliveryType": "automated",
    "targetClusterName": "restored-cluster",
    "targetGroupId": "${GROUP_ID}"
  }'
```

---

## Alerts

### List Alert Configurations

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/alertConfigs"
```

### Get Active Alerts

```bash
curl --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}" --digest \
  -H "Accept: application/vnd.atlas.2025-03-12+json" \
  "https://cloud.mongodb.com/api/atlas/v2/groups/${GROUP_ID}/alerts?status=OPEN"
```

---

## Instance Sizes

| Tier | vCPUs | RAM | Storage | Use Case |
|------|-------|-----|---------|----------|
| M0 | Shared | Shared | 512 MB | Free tier, dev/learning |
| M2 | Shared | Shared | 2 GB | Small dev projects |
| M5 | Shared | Shared | 5 GB | Larger dev projects |
| M10 | 2 | 2 GB | 10 GB | Dev/staging, low traffic |
| M20 | 2 | 4 GB | 20 GB | Light production |
| M30 | 2 | 8 GB | 40 GB | Production |
| M40 | 4 | 16 GB | 80 GB | High-traffic production |
| M50 | 8 | 32 GB | 160 GB | Large production |
| M60+ | 16+ | 64+ GB | 320+ GB | Enterprise |

---

## Helper Script

For convenience, use `scripts/atlas.sh` wrapper:

```bash
# Usage
./scripts/atlas.sh <command> [args]

# Examples
./scripts/atlas.sh projects list
./scripts/atlas.sh clusters list <project-id>
./scripts/atlas.sh clusters create <project-id> <name> <size> <region>
./scripts/atlas.sh clusters delete <project-id> <name>
./scripts/atlas.sh clusters pause <project-id> <name>
./scripts/atlas.sh users list <project-id>
./scripts/atlas.sh users create <project-id> <username> <password>
```

---

## Environment Variables

```bash
# Required
export ATLAS_PUBLIC_KEY="..."
export ATLAS_PRIVATE_KEY="..."

# Optional (for service accounts)
export ATLAS_CLIENT_ID="..."
export ATLAS_CLIENT_SECRET="..."

# Common IDs
export ATLAS_ORG_ID="..."      # Organization ID
export ATLAS_GROUP_ID="..."    # Project/Group ID
```

---

## API Reference

- **Base URL:** `https://cloud.mongodb.com/api/atlas/v2`
- **Accept Header:** `application/vnd.atlas.2025-03-12+json`
- **Full Docs:** https://www.mongodb.com/docs/atlas/reference/api-resources-spec/v2/
- **OpenAPI Spec:** https://github.com/mongodb/atlas-sdk-go/blob/main/openapi/atlas-api.yaml

For detailed endpoint documentation, see `references/api-endpoints.md`.

---

## Author

**Michael Lynn** — Principal Staff Developer Advocate at MongoDB

- 🌐 Website: [mlynn.org](https://mlynn.org)
- 🐙 GitHub: [@mrlynn](https://github.com/mrlynn)
- 💼 LinkedIn: [linkedin.com/in/mlynn](https://linkedin.com/in/mlynn)

Issues & contributions welcome on GitHub!

## [Additional Markdown]

### references/api-endpoints.md

# Atlas Admin API v2 - Complete Endpoint Reference

Base URL: `https://cloud.mongodb.com/api/atlas/v2`

## Organizations

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/orgs` | List all organizations |
| GET | `/orgs/{orgId}` | Get organization by ID |
| PATCH | `/orgs/{orgId}` | Update organization |
| DELETE | `/orgs/{orgId}` | Delete organization |
| GET | `/orgs/{orgId}/users` | List organization users |
| GET | `/orgs/{orgId}/teams` | List organization teams |
| GET | `/orgs/{orgId}/apiKeys` | List organization API keys |
| POST | `/orgs/{orgId}/apiKeys` | Create organization API key |

## Projects (Groups)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups` | List all projects |
| POST | `/groups` | Create project |
| GET | `/groups/{groupId}` | Get project by ID |
| PATCH | `/groups/{groupId}` | Update project |
| DELETE | `/groups/{groupId}` | Delete project |
| GET | `/groups/{groupId}/users` | List project users |
| GET | `/groups/{groupId}/settings` | Get project settings |

## Clusters

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/clusters` | List all clusters |
| POST | `/groups/{groupId}/clusters` | Create cluster |
| GET | `/groups/{groupId}/clusters/{clusterName}` | Get cluster |
| PATCH | `/groups/{groupId}/clusters/{clusterName}` | Update cluster (scale, pause) |
| DELETE | `/groups/{groupId}/clusters/{clusterName}` | Delete cluster |
| GET | `/groups/{groupId}/clusters/{clusterName}/status` | Get cluster status |
| POST | `/groups/{groupId}/clusters/{clusterName}/restartPrimaries` | Restart primaries |

### Cluster Configuration Body

```json
{
  "name": "cluster-name",
  "clusterType": "REPLICASET|SHARDED|GEOSHARDED",
  "replicationSpecs": [{
    "numShards": 1,
    "regionConfigs": [{
      "providerName": "AWS|GCP|AZURE|TENANT",
      "backingProviderName": "AWS|GCP|AZURE",  // only for M0/M2/M5
      "regionName": "US_EAST_1",
      "priority": 7,
      "electableSpecs": {
        "instanceSize": "M10",
        "nodeCount": 3,
        "diskIOPS": 3000,
        "ebsVolumeType": "STANDARD|PROVISIONED"
      },
      "readOnlySpecs": {
        "instanceSize": "M10",
        "nodeCount": 0
      },
      "analyticsSpecs": {
        "instanceSize": "M10",
        "nodeCount": 0
      }
    }]
  }],
  "mongoDBMajorVersion": "7.0",
  "backupEnabled": true,
  "pitEnabled": true,
  "paused": false,
  "terminationProtectionEnabled": false,
  "diskSizeGB": 10,
  "labels": [{"key": "env", "value": "prod"}],
  "tags": [{"key": "team", "value": "platform"}]
}
```

## Database Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/databaseUsers` | List database users |
| POST | `/groups/{groupId}/databaseUsers` | Create database user |
| GET | `/groups/{groupId}/databaseUsers/{dbName}/{username}` | Get user |
| PATCH | `/groups/{groupId}/databaseUsers/{dbName}/{username}` | Update user |
| DELETE | `/groups/{groupId}/databaseUsers/{dbName}/{username}` | Delete user |

### User Roles

```json
{
  "databaseName": "admin",
  "username": "myuser",
  "password": "password123",
  "roles": [
    {"databaseName": "admin", "roleName": "readWriteAnyDatabase"},
    {"databaseName": "mydb", "roleName": "dbAdmin"}
  ],
  "scopes": [
    {"name": "cluster-name", "type": "CLUSTER"}
  ]
}
```

Common roles:
- `atlasAdmin` - Full access
- `readWriteAnyDatabase` - Read/write all DBs
- `readAnyDatabase` - Read-only all DBs
- `dbAdmin` - DB administration
- `read` - Read-only specific DB
- `readWrite` - Read/write specific DB

## IP Access List

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/accessList` | List IP access entries |
| POST | `/groups/{groupId}/accessList` | Add IP access entries |
| GET | `/groups/{groupId}/accessList/{entryValue}` | Get entry |
| DELETE | `/groups/{groupId}/accessList/{entryValue}` | Delete entry |

```json
[
  {"ipAddress": "192.168.1.1", "comment": "Office"},
  {"cidrBlock": "10.0.0.0/8", "comment": "VPC"},
  {"awsSecurityGroup": "sg-1234", "comment": "AWS SG"}
]
```

## Backups & Snapshots

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/clusters/{clusterName}/backup/snapshots` | List snapshots |
| POST | `/groups/{groupId}/clusters/{clusterName}/backup/snapshots` | Take snapshot |
| GET | `/groups/{groupId}/clusters/{clusterName}/backup/snapshots/{snapshotId}` | Get snapshot |
| DELETE | `/groups/{groupId}/clusters/{clusterName}/backup/snapshots/{snapshotId}` | Delete snapshot |
| GET | `/groups/{groupId}/clusters/{clusterName}/backup/schedule` | Get backup schedule |
| PATCH | `/groups/{groupId}/clusters/{clusterName}/backup/schedule` | Update schedule |
| GET | `/groups/{groupId}/clusters/{clusterName}/backup/restoreJobs` | List restore jobs |
| POST | `/groups/{groupId}/clusters/{clusterName}/backup/restoreJobs` | Create restore job |

## Alerts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/alertConfigs` | List alert configurations |
| POST | `/groups/{groupId}/alertConfigs` | Create alert config |
| GET | `/groups/{groupId}/alertConfigs/{alertConfigId}` | Get alert config |
| PUT | `/groups/{groupId}/alertConfigs/{alertConfigId}` | Update alert config |
| DELETE | `/groups/{groupId}/alertConfigs/{alertConfigId}` | Delete alert config |
| GET | `/groups/{groupId}/alerts` | List alerts |
| GET | `/groups/{groupId}/alerts/{alertId}` | Get alert |
| PATCH | `/groups/{groupId}/alerts/{alertId}` | Acknowledge alert |

## Metrics & Logs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/processes` | List MongoDB processes |
| GET | `/groups/{groupId}/processes/{processId}/measurements` | Get process metrics |
| GET | `/groups/{groupId}/clusters/{clusterName}/logs` | Get cluster logs |

## Network Peering

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/peers` | List peering connections |
| POST | `/groups/{groupId}/peers` | Create peering connection |
| GET | `/groups/{groupId}/containers` | List network containers |
| POST | `/groups/{groupId}/containers` | Create network container |

## Private Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/privateEndpoint/{cloudProvider}/endpointService` | List endpoint services |
| POST | `/groups/{groupId}/privateEndpoint/{cloudProvider}/endpointService` | Create endpoint service |
| GET | `/groups/{groupId}/privateEndpoint/{cloudProvider}/endpointService/{endpointServiceId}/endpoint` | List endpoints |
| POST | `/groups/{groupId}/privateEndpoint/{cloudProvider}/endpointService/{endpointServiceId}/endpoint` | Create endpoint |

## Search (Atlas Search)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/clusters/{clusterName}/fts/indexes` | List search indexes |
| POST | `/groups/{groupId}/clusters/{clusterName}/fts/indexes` | Create search index |
| GET | `/groups/{groupId}/clusters/{clusterName}/fts/indexes/{indexId}` | Get search index |
| PATCH | `/groups/{groupId}/clusters/{clusterName}/fts/indexes/{indexId}` | Update search index |
| DELETE | `/groups/{groupId}/clusters/{clusterName}/fts/indexes/{indexId}` | Delete search index |

## Data Federation

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/dataFederation` | List data federation instances |
| POST | `/groups/{groupId}/dataFederation` | Create data federation |
| GET | `/groups/{groupId}/dataFederation/{tenantName}` | Get data federation |
| PATCH | `/groups/{groupId}/dataFederation/{tenantName}` | Update data federation |
| DELETE | `/groups/{groupId}/dataFederation/{tenantName}` | Delete data federation |

## Serverless Instances

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/serverless` | List serverless instances |
| POST | `/groups/{groupId}/serverless` | Create serverless instance |
| GET | `/groups/{groupId}/serverless/{instanceName}` | Get serverless instance |
| PATCH | `/groups/{groupId}/serverless/{instanceName}` | Update serverless instance |
| DELETE | `/groups/{groupId}/serverless/{instanceName}` | Delete serverless instance |

## Flex Clusters (New 2024+)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/groups/{groupId}/flexClusters` | List flex clusters |
| POST | `/groups/{groupId}/flexClusters` | Create flex cluster |
| GET | `/groups/{groupId}/flexClusters/{name}` | Get flex cluster |
| PATCH | `/groups/{groupId}/flexClusters/{name}` | Update flex cluster |
| DELETE | `/groups/{groupId}/flexClusters/{name}` | Delete flex cluster |

## Region Codes

### AWS Regions
- `US_EAST_1`, `US_EAST_2`, `US_WEST_1`, `US_WEST_2`
- `EU_WEST_1`, `EU_WEST_2`, `EU_WEST_3`, `EU_CENTRAL_1`, `EU_NORTH_1`
- `AP_SOUTHEAST_1`, `AP_SOUTHEAST_2`, `AP_NORTHEAST_1`, `AP_NORTHEAST_2`
- `AP_SOUTH_1`, `SA_EAST_1`, `CA_CENTRAL_1`, `ME_SOUTH_1`, `AF_SOUTH_1`

### GCP Regions
- `CENTRAL_US`, `EASTERN_US`, `WESTERN_US`
- `WESTERN_EUROPE`, `EUROPE_WEST_2`, `EUROPE_WEST_3`, `EUROPE_WEST_4`
- `ASIA_EAST_1`, `ASIA_SOUTH_1`, `ASIA_NORTHEAST_1`

### Azure Regions
- `US_EAST`, `US_EAST_2`, `US_WEST`, `US_WEST_2`, `US_CENTRAL`
- `EUROPE_NORTH`, `EUROPE_WEST`, `UK_SOUTH`
- `ASIA_SOUTH_EAST`

## Error Codes

| Code | Meaning |
|------|---------|
| 400 | Bad Request - Invalid parameters |
| 401 | Unauthorized - Invalid credentials |
| 403 | Forbidden - Insufficient permissions |
| 404 | Not Found - Resource doesn't exist |
| 409 | Conflict - Resource already exists |
| 429 | Too Many Requests - Rate limited |
| 500 | Internal Server Error |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mrlynn",
  "slug": "mongodb-atlas-admin",
  "displayName": "MongoDB Atlas Admin",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769775264873,
    "commit": "https://github.com/clawdbot/skills/commit/f04a9906390797215d12da0ab8c7babed0867630"
  },
  "history": []
}
```

### scripts/atlas.sh

```shell
#!/bin/bash
# MongoDB Atlas Admin CLI Wrapper
# Requires: ATLAS_PUBLIC_KEY, ATLAS_PRIVATE_KEY

set -euo pipefail

BASE_URL="https://cloud.mongodb.com/api/atlas/v2"
ACCEPT_HEADER="application/vnd.atlas.2025-03-12+json"

# Check credentials
if [[ -z "${ATLAS_PUBLIC_KEY:-}" ]] || [[ -z "${ATLAS_PRIVATE_KEY:-}" ]]; then
    echo "Error: ATLAS_PUBLIC_KEY and ATLAS_PRIVATE_KEY must be set" >&2
    exit 1
fi

# API request helper
api() {
    local method="$1"
    local endpoint="$2"
    local data="${3:-}"
    
    local args=(
        --user "${ATLAS_PUBLIC_KEY}:${ATLAS_PRIVATE_KEY}"
        --digest
        --silent
        --header "Accept: ${ACCEPT_HEADER}"
        --header "Content-Type: application/json"
        -X "$method"
    )
    
    if [[ -n "$data" ]]; then
        args+=(--data "$data")
    fi
    
    curl "${args[@]}" "${BASE_URL}${endpoint}"
}

# Commands
case "${1:-help}" in
    projects)
        case "${2:-list}" in
            list)
                api GET "/groups" | jq '.results[] | {id, name, created}'
                ;;
            get)
                api GET "/groups/${3:?Project ID required}" | jq '.'
                ;;
            create)
                api POST "/groups" "{\"name\":\"${3:?Name required}\",\"orgId\":\"${4:?Org ID required}\"}" | jq '.'
                ;;
            delete)
                api DELETE "/groups/${3:?Project ID required}"
                echo "Project deleted"
                ;;
            *)
                echo "Usage: $0 projects [list|get|create|delete] [args]"
                ;;
        esac
        ;;
        
    clusters)
        case "${2:-list}" in
            list)
                api GET "/groups/${3:?Project ID required}/clusters" | jq '.results[] | {name, clusterType, stateName, mongoDBVersion}'
                ;;
            get)
                api GET "/groups/${3:?Project ID required}/clusters/${4:?Cluster name required}" | jq '.'
                ;;
            create)
                local project_id="${3:?Project ID required}"
                local name="${4:?Cluster name required}"
                local size="${5:-M10}"
                local region="${6:-US_EAST_1}"
                local provider="${7:-AWS}"
                
                local payload
                if [[ "$size" == "M0" ]]; then
                    payload=$(cat <<EOF
{
  "name": "$name",
  "clusterType": "REPLICASET",
  "replicationSpecs": [{
    "regionConfigs": [{
      "providerName": "TENANT",
      "backingProviderName": "$provider",
      "regionName": "$region",
      "priority": 7,
      "electableSpecs": {"instanceSize": "M0", "nodeCount": 3}
    }]
  }]
}
EOF
)
                else
                    payload=$(cat <<EOF
{
  "name": "$name",
  "clusterType": "REPLICASET",
  "replicationSpecs": [{
    "regionConfigs": [{
      "providerName": "$provider",
      "regionName": "$region",
      "priority": 7,
      "electableSpecs": {"instanceSize": "$size", "nodeCount": 3}
    }]
  }]
}
EOF
)
                fi
                api POST "/groups/${project_id}/clusters" "$payload" | jq '.'
                ;;
            delete)
                api DELETE "/groups/${3:?Project ID required}/clusters/${4:?Cluster name required}"
                echo "Cluster deletion initiated"
                ;;
            pause)
                api PATCH "/groups/${3:?Project ID required}/clusters/${4:?Cluster name required}" '{"paused":true}' | jq '.stateName'
                ;;
            resume)
                api PATCH "/groups/${3:?Project ID required}/clusters/${4:?Cluster name required}" '{"paused":false}' | jq '.stateName'
                ;;
            scale)
                local project_id="${3:?Project ID required}"
                local name="${4:?Cluster name required}"
                local new_size="${5:?New instance size required}"
                
                # Get current config
                local current=$(api GET "/groups/${project_id}/clusters/${name}")
                local region=$(echo "$current" | jq -r '.replicationSpecs[0].regionConfigs[0].regionName')
                local provider=$(echo "$current" | jq -r '.replicationSpecs[0].regionConfigs[0].providerName')
                
                local payload=$(cat <<EOF
{
  "replicationSpecs": [{
    "regionConfigs": [{
      "providerName": "$provider",
      "regionName": "$region",
      "priority": 7,
      "electableSpecs": {"instanceSize": "$new_size", "nodeCount": 3}
    }]
  }]
}
EOF
)
                api PATCH "/groups/${project_id}/clusters/${name}" "$payload" | jq '.stateName'
                ;;
            *)
                echo "Usage: $0 clusters [list|get|create|delete|pause|resume|scale] <project-id> [args]"
                ;;
        esac
        ;;
        
    users)
        case "${2:-list}" in
            list)
                api GET "/groups/${3:?Project ID required}/databaseUsers" | jq '.results[] | {username, databaseName, roles}'
                ;;
            create)
                local project_id="${3:?Project ID required}"
                local username="${4:?Username required}"
                local password="${5:?Password required}"
                local role="${6:-readWriteAnyDatabase}"
                
                local payload=$(cat <<EOF
{
  "databaseName": "admin",
  "username": "$username",
  "password": "$password",
  "roles": [{"databaseName": "admin", "roleName": "$role"}]
}
EOF
)
                api POST "/groups/${project_id}/databaseUsers" "$payload" | jq '.'
                ;;
            delete)
                api DELETE "/groups/${3:?Project ID required}/databaseUsers/admin/${4:?Username required}"
                echo "User deleted"
                ;;
            *)
                echo "Usage: $0 users [list|create|delete] <project-id> [args]"
                ;;
        esac
        ;;
        
    access)
        case "${2:-list}" in
            list)
                api GET "/groups/${3:?Project ID required}/accessList" | jq '.results[] | {ipAddress, cidrBlock, comment}'
                ;;
            add)
                local project_id="${3:?Project ID required}"
                local ip="${4:?IP address required}"
                local comment="${5:-Added via CLI}"
                
                api POST "/groups/${project_id}/accessList" "[{\"ipAddress\":\"$ip\",\"comment\":\"$comment\"}]" | jq '.'
                ;;
            allow-all)
                local project_id="${3:?Project ID required}"
                api POST "/groups/${project_id}/accessList" '[{"cidrBlock":"0.0.0.0/0","comment":"Allow all - DEV ONLY"}]' | jq '.'
                ;;
            *)
                echo "Usage: $0 access [list|add|allow-all] <project-id> [args]"
                ;;
        esac
        ;;
        
    snapshots)
        case "${2:-list}" in
            list)
                api GET "/groups/${3:?Project ID required}/clusters/${4:?Cluster name required}/backup/snapshots" | jq '.results[] | {id, snapshotType, status, createdAt}'
                ;;
            create)
                local project_id="${3:?Project ID required}"
                local cluster="${4:?Cluster name required}"
                local desc="${5:-Manual snapshot}"
                local retention="${6:-7}"
                
                api POST "/groups/${project_id}/clusters/${cluster}/backup/snapshots" \
                    "{\"description\":\"$desc\",\"retentionInDays\":$retention}" | jq '.'
                ;;
            *)
                echo "Usage: $0 snapshots [list|create] <project-id> <cluster-name> [args]"
                ;;
        esac
        ;;
        
    alerts)
        case "${2:-list}" in
            list)
                api GET "/groups/${3:?Project ID required}/alerts?status=OPEN" | jq '.results[] | {id, eventTypeName, status, created}'
                ;;
            configs)
                api GET "/groups/${3:?Project ID required}/alertConfigs" | jq '.results[] | {id, eventTypeName, enabled}'
                ;;
            *)
                echo "Usage: $0 alerts [list|configs] <project-id>"
                ;;
        esac
        ;;
        
    orgs)
        case "${2:-list}" in
            list)
                api GET "/orgs" | jq '.results[] | {id, name}'
                ;;
            *)
                echo "Usage: $0 orgs [list]"
                ;;
        esac
        ;;
        
    help|*)
        cat <<EOF
MongoDB Atlas Admin CLI

Usage: $0 <command> [subcommand] [args]

Commands:
  orgs      list                           List organizations
  projects  list|get|create|delete         Manage projects
  clusters  list|get|create|delete|pause   Manage clusters
            resume|scale
  users     list|create|delete             Manage database users
  access    list|add|allow-all             Manage IP access list
  snapshots list|create                    Manage backups
  alerts    list|configs                   View alerts

Environment:
  ATLAS_PUBLIC_KEY   API public key (required)
  ATLAS_PRIVATE_KEY  API private key (required)

Examples:
  $0 projects list
  $0 clusters list 60c4fd418ebe251047c50554
  $0 clusters create 60c4fd418ebe251047c50554 my-cluster M10 US_EAST_1
  $0 users create 60c4fd418ebe251047c50554 appuser secretPass123!
  $0 access add 60c4fd418ebe251047c50554 192.168.1.1 "Office"
EOF
        ;;
esac
```

