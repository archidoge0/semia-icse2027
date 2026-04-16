---
name: alicloud-compute-ecs
description: Manage Alibaba Cloud Elastic Compute Service (ECS) via OpenAPI/SDK. Use for listing or creating instances, starting/stopping/rebooting, managing disks/snapshots/images/security groups/key pairs/ENIs, querying status, and troubleshooting workflows for this product.
---

Category: service

# Elastic Compute Service (ECS)

Use Alibaba Cloud OpenAPI (RPC) with official SDKs or OpenAPI Explorer to manage ECS resources.
Prefer the Python SDK for all examples and execution.

## Prerequisites

- Prepare AccessKey (RAM user/role with least privilege).
- Choose the correct region and endpoint (public/VPC).
- ECS OpenAPI is RPC style; prefer SDK or OpenAPI Explorer to avoid manual signing.

## API behavior notes (from ECS docs)

- Most list/describe APIs support pagination via `PageNumber` + `PageSize` or `NextToken` + `MaxResults`.
- `DescribeInstances` returns an empty list if the RAM user/role lacks permissions; use `DryRun` to validate permissions.
- For `DescribeInstances`, `NextToken` + `MaxResults` is the recommended paged query pattern; use the returned `NextToken` to fetch subsequent pages.
- `DescribeInstances` requires `RegionId` in the request even if the client has a region set.
- Filters are ANDed; set only the filters you need.

## Workflow

1) Confirm region, resource identifiers, and desired action.
2) Find API group and exact operation name in `references/api_overview.md`.
3) Call API with Python SDK (preferred) or OpenAPI Explorer.
4) Verify results with describe/list APIs.
5) If you need repeatable inventory or summaries, use `scripts/` and write outputs under `output/alicloud-compute-ecs/`.

## SDK priority

1) Python SDK (preferred)
2) OpenAPI Explorer
3) Other SDKs (only if Python is not feasible)

### Python SDK quickstart (list instances)

推荐使用虚拟环境（避免 PEP 668 的系统安装限制）。

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install alibabacloud_ecs20140526 alibabacloud_tea_openapi alibabacloud_credentials
```

```python
from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        # Use env vars or shared config files per AccessKey priority.
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    return Ecs20140526Client(config)


def list_instances(region_id: str):
    client = create_client(region_id)
    resp = client.describe_instances(ecs_models.DescribeInstancesRequest(
        region_id=region_id,
        page_number=1,
        page_size=50,
    ))
    for inst in resp.body.instances.instance:
        print(inst.instance_id, inst.instance_name, inst.instance_type, inst.status)


if __name__ == "__main__":
    list_instances("cn-hangzhou")
```

### Python SDK scripts (recommended for inventory)

- List all instances across regions (TSV/JSON): `scripts/list_instances_all_regions.py`
- Summarize instance specs across regions: `scripts/summary_instance_specs.py`
- Summarize instance counts by region (optional status breakdown): `scripts/summary_instances_by_region.py`
- Summarize instance counts by status: `scripts/summary_instances_by_status.py`
- Summarize instance counts by instance type: `scripts/summary_instances_by_instance_type.py`
- Summarize instance counts by VPC: `scripts/summary_instances_by_vpc.py`
- Summarize instance counts by security group: `scripts/summary_instances_by_security_group.py`

### Python SDK: list instances for all regions

```python
from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    return Ecs20140526Client(config)


def list_regions() -> list[str]:
    client = create_client("cn-hangzhou")
    resp = client.describe_regions(ecs_models.DescribeRegionsRequest())
    return [r.region_id for r in resp.body.regions.region]


def list_instances_all_regions():
    for region_id in list_regions():
        client = create_client(region_id)
        req = ecs_models.DescribeInstancesRequest(
            region_id=region_id,
            page_number=1,
            page_size=100,
        )
        resp = client.describe_instances(req)
        print(f"== {region_id} ({resp.body.total_count}) ==")
        for inst in resp.body.instances.instance:
            print(inst.instance_id, inst.instance_name, inst.instance_type, inst.status)


if __name__ == "__main__":
    list_instances_all_regions()
```

### Python SDK: paginated instance listing

```python
from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    return Ecs20140526Client(config)


def list_instances_paged(region_id: str):
    client = create_client(region_id)
    page_number = 1
    page_size = 100
    while True:
        resp = client.describe_instances(ecs_models.DescribeInstancesRequest(
            region_id=region_id,
            page_number=page_number,
            page_size=page_size,
        ))
        for inst in resp.body.instances.instance:
            print(inst.instance_id, inst.instance_name, inst.instance_type, inst.status)
        total = resp.body.total_count
        if page_number * page_size >= total:
            break
        page_number += 1


if __name__ == "__main__":
    list_instances_paged("cn-hangzhou")
```

### Python SDK: list instance types and pricing inputs

```python
from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    return Ecs20140526Client(config)


def list_types(region_id: str, zone_id: str | None = None, instance_type_family: str | None = None):
    client = create_client(region_id)
    req = ecs_models.DescribeInstanceTypesRequest(
        zone_id=zone_id,
        instance_type_family=instance_type_family,
    )
    resp = client.describe_instance_types(req)
    for t in resp.body.instance_types.instance_type:
        print(t.instance_type_id, t.cpu_core_count, t.memory_size)


if __name__ == "__main__":
    list_types("cn-hangzhou", "cn-hangzhou-k")
```

## Common operation mapping

- Instance lifecycle: `RunInstances`, `CreateInstance`, `StartInstance(s)`, `StopInstance(s)`, `RebootInstance(s)`, `DeleteInstance(s)`
- Instance details: `DescribeInstances`, `DescribeInstanceStatus`, `DescribeInstanceAttribute`
- Spec changes: `ModifyInstanceSpec`, `ModifyPrepayInstanceSpec`, `DescribeResourcesModification`
- System disk changes: `ReplaceSystemDisk`, `ResetDisk`
- Data disks: `CreateDisk`, `AttachDisk`, `DetachDisk`, `ResizeDisk`, `DescribeDisks`
- Snapshots: `CreateSnapshot`, `CopySnapshot`, `DescribeSnapshots`, `DeleteSnapshot`
- Images: `CreateImage`, `CopyImage`, `DescribeImages`, `DeleteImage`, `ModifyImageAttribute`
- Security groups: `CreateSecurityGroup`, `AuthorizeSecurityGroup`, `RevokeSecurityGroup`, `DescribeSecurityGroupAttribute`
- Key pairs: `CreateKeyPair`, `ImportKeyPair`, `DescribeKeyPairs`, `DeleteKeyPairs`
- ENI: `CreateNetworkInterface`, `AttachNetworkInterface`, `DetachNetworkInterface`, `DescribeNetworkInterfaces`
- Tags: `TagResources`, `UntagResources`, `ListTagResources`
- Monitoring/events: `DescribeInstancesFullStatus`, `DescribeInstanceHistoryEvents`, `DescribeInstanceMonitorData`

## Query patterns

- List instances: `DescribeInstances` (supports filters such as `VpcId`, `VSwitchId`, `ZoneId`, `SecurityGroupId`, `InstanceIds`)
- Count instances: `DescribeInstances` with `PageSize=1` and read `TotalCount`
- Region discovery: `DescribeRegions` then loop all regions for inventory

## Cloud Assistant (RunCommand) tips

- Instances must be in `Running` state.
- Ensure the Cloud Assistant agent is installed and online.
- Use shell for Linux, PowerShell for Windows.
- Poll results via `DescribeInvocations` and `DescribeInvocationResults`.

See `references/command-assistant.md`.

## AccessKey priority (must follow, align with README)

1) Environment variables: `ALICLOUD_ACCESS_KEY_ID` / `ALICLOUD_ACCESS_KEY_SECRET` / `ALICLOUD_REGION_ID`
Region policy: `ALICLOUD_REGION_ID` is an optional default. If unset, decide the most reasonable region for the task; if unclear, ask the user.
2) Shared config file: `~/.alibabacloud/credentials` (region still from env)

### Auth setup (README-aligned)

Environment variables:

```bash
export ALICLOUD_ACCESS_KEY_ID="your-ak"
export ALICLOUD_ACCESS_KEY_SECRET="your-sk"
export ALICLOUD_REGION_ID="cn-hangzhou"
```

Also supported by the Alibaba Cloud SDKs:

```bash
export ALIBABA_CLOUD_ACCESS_KEY_ID="your-ak"
export ALIBABA_CLOUD_ACCESS_KEY_SECRET="your-sk"
```

Shared config file:

`~/.alibabacloud/credentials`

```ini
[default]
type = access_key
access_key_id = your-ak
access_key_secret = your-sk
```


## API discovery

- Product code: `Ecs`
- Default API version: `2014-05-26`
- Use OpenAPI metadata endpoints to list APIs and get schemas (see references).

## Output policy

If you need to save responses or generated artifacts, write them under:
`output/alicloud-compute-ecs/`

## References

- API overview: `references/api_overview.md`
- Endpoints: `references/endpoints.md`
- Cloud Assistant: `references/command-assistant.md`
- DescribeInstances: `references/describe-instances.md`
- Instances: `references/instances.md`
- Disks: `references/disks.md`
- Snapshots: `references/snapshots.md`
- Images: `references/images.md`
- Security groups: `references/security-groups.md`
- Network interfaces: `references/network-interfaces.md`
- Key pairs: `references/keypairs.md`
- Tags: `references/tags.md`
- Monitoring/events: `references/monitoring-events.md`
- Sources: `references/sources.md`

## [Additional Markdown]

### references/api_overview.md

# ECS OpenAPI overview (2014-05-26)

Use the official API overview to locate exact operation names and required parameters.
Keep this file as a quick index for common workflows; always verify details in the docs.

## Regions and resource discovery

- Regions/Zones/Capacity: `DescribeRegions`, `DescribeZones`, `DescribeAvailableResource`
- Quotas/limits: `DescribeAccountAttributes`
- Instance type changes: `DescribeResourcesModification`, `DescribeRecommendInstanceType`

## Pricing and renewal

- Price and renewal: `DescribePrice`, `DescribeRenewalPrice`, `DescribeInstanceModificationPrice`

## Instances (lifecycle and config)

- Create: `RunInstances`, `CreateInstance`
- Start/Stop/Reboot: `StartInstance(s)`, `StopInstance(s)`, `RebootInstance(s)`
- Delete: `DeleteInstance(s)`
- Query: `DescribeInstances`, `DescribeInstanceStatus`, `DescribeInstanceAttribute`
- Modify: `ModifyInstanceAttribute`, `ModifyInstanceSpec`, `ModifyPrepayInstanceSpec`
- Network/metadata: `ModifyInstanceNetworkOptions`, `ModifyInstanceMetadataOptions`
- RAM role: `AttachInstanceRamRole`, `DescribeInstanceRamRole`, `DetachInstanceRamRole`
- User data: `DescribeUserData`
- Auto renew: `DescribeInstanceAutoRenewAttribute`, `ModifyInstanceAutoRenewAttribute`
- Spot: `DescribeSpotPriceHistory`, `DescribeSpotAdvice`

## Images

- Create/delete/modify: `CreateImage`, `DeleteImage`, `ModifyImageAttribute`
- Query: `DescribeImages`, `DescribeImageFromFamily`, `DescribeImageSupportInstanceTypes`
- Share: `DescribeImageSharePermission`, `ModifyImageSharePermission`
- Import/export/copy: `ImportImage`, `ExportImage`, `CopyImage`, `CancelCopyImage`

## Disks (EBS)

- Create/attach/detach: `CreateDisk`, `AttachDisk`, `DetachDisk`
- Resize/modify: `ResizeDisk`, `ModifyDiskAttribute`, `ModifyDiskSpec`, `ModifyDiskChargeType`
- Replace/rollback: `ReplaceSystemDisk`, `ResetDisk`, `ReInitDisk`
- Query/delete: `DescribeDisks`, `DeleteDisk`

## Snapshots

- Create/copy/delete: `CreateSnapshot`, `CopySnapshot`, `DeleteSnapshot`
- Query/modify: `DescribeSnapshots`, `ModifySnapshotAttribute`
- Snapshot policy: `CreateAutoSnapshotPolicy`, `ApplyAutoSnapshotPolicy`, `CancelAutoSnapshotPolicy`, `DescribeAutoSnapshotPolicyEx`

## Security groups

- Create/delete/modify: `CreateSecurityGroup`, `DeleteSecurityGroup`, `ModifySecurityGroupPolicy`
- Rules: `AuthorizeSecurityGroup`, `RevokeSecurityGroup`, `DescribeSecurityGroupAttribute`
- Query: `DescribeSecurityGroups`

## Network interfaces (ENI)

- Create/delete: `CreateNetworkInterface`, `DeleteNetworkInterface`
- Attach/detach: `AttachNetworkInterface`, `DetachNetworkInterface`
- Query/modify: `DescribeNetworkInterfaces`, `ModifyNetworkInterfaceAttribute`

## Key pairs

- Create/import/delete: `CreateKeyPair`, `ImportKeyPair`, `DeleteKeyPairs`
- Query: `DescribeKeyPairs`

## Tags

- Tagging: `TagResources`, `UntagResources`, `ListTagResources`

## Cloud Assistant (commands)

- Run commands: `RunCommand`
- Query results: `DescribeInvocations`, `DescribeInvocationResults`
- Install agent: `InstallCloudAssistant`, check status with `DescribeCloudAssistantStatus`

## System events and monitoring

- Status/events: `DescribeInstancesFullStatus`, `DescribeInstanceHistoryEvents`, `DescribeDisksFullStatus`
- Monitoring: `DescribeInstanceMonitorData`, `DescribeDiskMonitorData`, `DescribeEniMonitorData`, `DescribeSnapshotMonitorData`

## References

- Official operation list: https://www.alibabacloud.com/help/en/ecs/developer-reference/api-ecs-2014-05-26-overview

### references/command-assistant.md

# ECS Cloud Assistant (RunCommand)

Use Cloud Assistant to execute shell or PowerShell scripts on ECS instances.

## Key requirements

- Instance must be in `Running` state.
- Cloud Assistant agent must be installed and online.
- Use the correct command type for OS (shell for Linux, PowerShell for Windows).

## Typical flow

1) (Optional) Install agent: `InstallCloudAssistant`.
2) Execute command: `RunCommand`.
3) Query execution: `DescribeInvocations` and `DescribeInvocationResults`.

## References

- RunCommand API: https://www.alibabacloud.com/help/en/ecs/developer-reference/runcommand

### references/describe-instances.md

# DescribeInstances (ECS)

Use this API to query ECS instances and inventory.

## Key fields

- `TotalCount`: total instances for the current query scope
- `Instances.Instance[]`: instance list

## Common filters

- `VpcId`, `VSwitchId`, `ZoneId`
- `SecurityGroupId`
- `InstanceIds` (JSON array string)

## Pagination

- `PageNumber` + `PageSize`
- Or `NextToken` + `MaxResults` for token-based pagination when available

## Permissions check

- If the RAM user/role lacks permissions, the API returns an empty list.
- `DryRun=True` validates permissions without executing the request.

## References

- https://www.alibabacloud.com/help/en/ecs/developer-reference/describeinstances

### references/disks.md

# ECS disks (EBS)

## Common operations

- Create/attach/detach: `CreateDisk`, `AttachDisk`, `DetachDisk`
- Resize/modify: `ResizeDisk`, `ModifyDiskAttribute`, `ModifyDiskSpec`
- Replace/rollback: `ReplaceSystemDisk`, `ResetDisk`, `ReInitDisk`
- Query/delete: `DescribeDisks`, `DeleteDisk`

## Attach/Detach notes

- The disk and instance must be in the same zone.
- The disk must be `Available` when attaching.
- The instance must be `Running` or `Stopped`.
- A system disk can only be attached to its original instance and the instance must be stopped.

## References

- API overview: `https://www.alibabacloud.com/help/en/ecs/developer-reference/api-ecs-2014-05-26-overview`
- AttachDisk: `https://www.alibabacloud.com/help/en/ecs/developer-reference/attachdisk`

### references/endpoints.md

# ECS OpenAPI endpoints

ECS uses RPC-style OpenAPI. Prefer SDK or OpenAPI Explorer to avoid manual signing.

## Public endpoint pattern

- Regional endpoint: `ecs.<region-id>.aliyuncs.com`
- Example (China East 1): `ecs.cn-hangzhou.aliyuncs.com`

## VPC endpoint pattern

- VPC endpoint: `ecs-vpc.<region-id>.aliyuncs.com`

## Notes

- The API version for ECS is `2014-05-26`.
- Always use the endpoint matching your instance region.

## References

- Endpoint list and usage: https://www.alibabacloud.com/help/en/ecs/developer-reference/endpoints

### references/images.md

# ECS images

## Common operations

- Create/delete/modify: `CreateImage`, `DeleteImage`, `ModifyImageAttribute`
- Query: `DescribeImages`, `DescribeImageFromFamily`, `DescribeImageSupportInstanceTypes`
- Share: `DescribeImageSharePermission`, `ModifyImageSharePermission`
- Import/export/copy: `ImportImage`, `ExportImage`, `CopyImage`, `CancelCopyImage`

## Notes

- `CreateImage` creates a custom image from an instance or snapshot.
- Use `DescribeImages` to list public, custom, or shared images.

## References

- CreateImage: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createimage`
- DescribeImages: `https://www.alibabacloud.com/help/id/ecs/developer-reference/describeimages`

### references/instances.md

# ECS instances

Use these APIs for instance lifecycle, configuration, and queries.

## Common operations

- Create: `RunInstances`, `CreateInstance`
- Start/Stop/Reboot: `StartInstance(s)`, `StopInstance(s)`, `RebootInstance(s)`
- Delete: `DeleteInstance(s)`
- Query: `DescribeInstances`, `DescribeInstanceStatus`, `DescribeInstanceAttribute`
- Modify: `ModifyInstanceSpec`, `ModifyInstanceAttribute`

## Behavioral notes

- Instance lifecycle operations are asynchronous; use `DescribeInstanceStatus` to verify state transitions.
- Stop behavior depends on billing; pay-as-you-go supports stop charging or keep charging.

## References

- API overview: `https://www.alibabacloud.com/help/en/ecs/developer-reference/api-ecs-2014-05-26-overview`
- StopInstance: `https://www.alibabacloud.com/help/en/ecs/developer-reference/stopinstance`
- StartInstance: `https://www.alibabacloud.com/help/en/ecs/developer-reference/startinstance`
- DescribeInstances: `https://www.alibabacloud.com/help/en/ecs/developer-reference/describeinstances`

### references/keypairs.md

# ECS key pairs

## Common operations

- Create/import/delete: `CreateKeyPair`, `ImportKeyPair`, `DeleteKeyPairs`
- Query: `DescribeKeyPairs`

## Notes

- `CreateKeyPair` returns the private key only once; store it securely.
- Maximum number of key pairs per region is limited by quota.

## References

- CreateKeyPair: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createkeypair`

### references/monitoring-events.md

# ECS monitoring and events

## Common operations

- Instance status/events: `DescribeInstancesFullStatus`, `DescribeInstanceHistoryEvents`
- Disk status: `DescribeDisksFullStatus`
- Monitoring: `DescribeInstanceMonitorData`, `DescribeDiskMonitorData`, `DescribeEniMonitorData`, `DescribeSnapshotMonitorData`

## Notes

- Use status/events APIs to detect impaired or scheduled maintenance events.

## References

- API overview: `https://www.alibabacloud.com/help/en/ecs/developer-reference/api-ecs-2014-05-26-overview`

### references/network-interfaces.md

# ECS network interfaces (ENI)

## Common operations

- Create/delete: `CreateNetworkInterface`, `DeleteNetworkInterface`
- Attach/detach: `AttachNetworkInterface`, `DetachNetworkInterface`
- Query/modify: `DescribeNetworkInterfaces`, `ModifyNetworkInterfaceAttribute`

## Notes

- ENI and instance must be in the same VPC and zone.
- An ENI can be attached to only one instance at a time.
- A single ENI supports up to 49 secondary private IPs.

## References

- CreateNetworkInterface: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createnetworkinterface`

### references/security-groups.md

# ECS security groups

## Common operations

- Create/delete/modify: `CreateSecurityGroup`, `DeleteSecurityGroup`, `ModifySecurityGroupPolicy`
- Rules: `AuthorizeSecurityGroup`, `RevokeSecurityGroup`, `DescribeSecurityGroupAttribute`
- Query: `DescribeSecurityGroups`

## Rule notes

- Smaller `Priority` means higher priority.
- If a rule already exists, the API still returns success.
- A single ENI supports up to 1000 security group rules.

## References

- CreateSecurityGroup: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createsecuritygroup`
- AuthorizeSecurityGroup: `https://www.alibabacloud.com/help/en/ecs/developer-reference/authorizesecuritygroup`

### references/snapshots.md

# ECS snapshots

## Common operations

- Create/copy/delete: `CreateSnapshot`, `CopySnapshot`, `DeleteSnapshot`
- Query/modify: `DescribeSnapshots`, `ModifySnapshotAttribute`
- Policy: `CreateAutoSnapshotPolicy`, `ApplyAutoSnapshotPolicy`, `CancelAutoSnapshotPolicy`, `DescribeAutoSnapshotPolicyEx`

## Notes

- A disk must have been attached to an instance before you can create a snapshot.
- The disk must be in `In_use` or `Available` state.
- Snapshot creation is asynchronous; use `DescribeSnapshots` to check status.

## References

- CreateSnapshot: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createsnapshot`
- DescribeSnapshots: `https://www.alibabacloud.com/help/en/ecs/developer-reference/describesnapshots`

### references/sources.md

- OpenAPI product page: `https://api.aliyun.com/product/Ecs`
- API list (metadata): `https://api.aliyun.com/meta/v1/products/Ecs/versions/2014-05-26/api-docs.json`
- API overview: `https://www.alibabacloud.com/help/en/ecs/developer-reference/api-ecs-2014-05-26-overview`
- Endpoints: `https://www.alibabacloud.com/help/en/ecs/developer-reference/endpoints`
- DescribeInstances: `https://www.alibabacloud.com/help/en/ecs/developer-reference/describeinstances`
- StartInstance: `https://www.alibabacloud.com/help/en/ecs/developer-reference/startinstance`
- StopInstance: `https://www.alibabacloud.com/help/en/ecs/developer-reference/stopinstance`
- CreateSnapshot: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createsnapshot`
- DescribeSnapshots: `https://www.alibabacloud.com/help/en/ecs/developer-reference/describesnapshots`
- AttachDisk: `https://www.alibabacloud.com/help/en/ecs/developer-reference/attachdisk`
- CreateImage: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createimage`
- DescribeImages: `https://www.alibabacloud.com/help/id/ecs/developer-reference/describeimages`
- CreateSecurityGroup: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createsecuritygroup`
- AuthorizeSecurityGroup: `https://www.alibabacloud.com/help/en/ecs/developer-reference/authorizesecuritygroup`
- CreateNetworkInterface: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createnetworkinterface`
- CreateKeyPair: `https://www.alibabacloud.com/help/en/ecs/developer-reference/createkeypair`
- RunCommand: `https://www.alibabacloud.com/help/en/ecs/developer-reference/runcommand`

### references/tags.md

# ECS tags

## Common operations

- Tagging: `TagResources`, `UntagResources`, `ListTagResources`

## Notes

- Tag resources by instance, disk, snapshot, image, security group, ENI, and more.
- Use `ListTagResources` to query tag coverage.

## References

- API overview: `https://www.alibabacloud.com/help/en/ecs/developer-reference/api-ecs-2014-05-26-overview`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cinience",
  "slug": "alicloud-compute-ecs",
  "displayName": "Alicloud Compute Ecs",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770973206944,
    "commit": "https://github.com/openclaw/skills/commit/64fc66ede9f09d9de91f49692147526287e6c0ea"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1770768501918,
      "commit": "https://github.com/openclaw/skills/commit/96e8386bfc12bd6c78c916e7ac25e0731a6c1ebe"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Alibaba Cloud Compute ECS"
  short_description: "ECS lifecycle and inventory workflows"
  default_prompt: "Use $alicloud-compute-ecs to complete this compute/ecs task on Alibaba Cloud."
```

### scripts/list_instances_all_regions.py

```python
#!/usr/bin/env python3
"""List ECS instances across all regions.

Outputs TSV by default. Use --json for JSON output.
"""

from __future__ import annotations

import argparse
import json
import os
from typing import Iterable

from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    ak = os.getenv("ALICLOUD_ACCESS_KEY_ID") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_ID")
    sk = os.getenv("ALICLOUD_ACCESS_KEY_SECRET") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_SECRET")
    if ak and sk:
        config.access_key_id = ak
        config.access_key_secret = sk
    return Ecs20140526Client(config)


def list_regions() -> list[str]:
    client = create_client("cn-hangzhou")
    resp = client.describe_regions(ecs_models.DescribeRegionsRequest())
    return [r.region_id for r in resp.body.regions.region]


def iter_instances(client: Ecs20140526Client, region_id: str) -> Iterable[ecs_models.DescribeInstancesResponseBodyInstancesInstance]:
    page_number = 1
    page_size = 100
    while True:
        resp = client.describe_instances(ecs_models.DescribeInstancesRequest(
            region_id=region_id,
            page_number=page_number,
            page_size=page_size,
        ))
        for inst in resp.body.instances.instance:
            yield inst
        total = resp.body.total_count
        if page_number * page_size >= total:
            break
        page_number += 1


def to_record(region_id: str, inst) -> dict:
    return {
        "region_id": region_id,
        "instance_id": inst.instance_id,
        "instance_name": inst.instance_name,
        "status": inst.status,
        "instance_type": inst.instance_type,
        "cpu": inst.cpu,
        "memory_gib": inst.memory,
        "zone_id": inst.zone_id,
        "vpc_id": (inst.vpc_attributes.vpc_id if inst.vpc_attributes else None),
        "vswitch_id": (inst.vpc_attributes.v_switch_id if inst.vpc_attributes else None),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true", help="Output JSON array")
    parser.add_argument("--output", help="Write output to file")
    args = parser.parse_args()

    records = []
    for region_id in list_regions():
        client = create_client(region_id)
        for inst in iter_instances(client, region_id):
            records.append(to_record(region_id, inst))

    if args.json:
        output = json.dumps(records, ensure_ascii=False, indent=2)
    else:
        lines = [
            "region_id\tinstance_id\tinstance_name\tstatus\tinstance_type\tcpu\tmemory_gib\tzone_id\tvpc_id\tvswitch_id"
        ]
        for r in records:
            lines.append(
                "\t".join(
                    [
                        str(r.get("region_id") or ""),
                        str(r.get("instance_id") or ""),
                        str(r.get("instance_name") or ""),
                        str(r.get("status") or ""),
                        str(r.get("instance_type") or ""),
                        str(r.get("cpu") or ""),
                        str(r.get("memory_gib") or ""),
                        str(r.get("zone_id") or ""),
                        str(r.get("vpc_id") or ""),
                        str(r.get("vswitch_id") or ""),
                    ]
                )
            )
        output = "\n".join(lines)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/summary_instance_specs.py

```python
#!/usr/bin/env python3
"""Summarize ECS instance specs across all regions."""

from __future__ import annotations

import argparse
import os
from collections import Counter

from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    ak = os.getenv("ALICLOUD_ACCESS_KEY_ID") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_ID")
    sk = os.getenv("ALICLOUD_ACCESS_KEY_SECRET") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_SECRET")
    if ak and sk:
        config.access_key_id = ak
        config.access_key_secret = sk
    return Ecs20140526Client(config)


def list_regions() -> list[str]:
    client = create_client("cn-hangzhou")
    resp = client.describe_regions(ecs_models.DescribeRegionsRequest())
    return [r.region_id for r in resp.body.regions.region]


def iter_instances(client: Ecs20140526Client, region_id: str):
    page_number = 1
    page_size = 100
    while True:
        resp = client.describe_instances(ecs_models.DescribeInstancesRequest(
            region_id=region_id,
            page_number=page_number,
            page_size=page_size,
        ))
        for inst in resp.body.instances.instance:
            yield inst
        total = resp.body.total_count
        if page_number * page_size >= total:
            break
        page_number += 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", help="Write output to file")
    args = parser.parse_args()

    counter: Counter[str] = Counter()
    for region_id in list_regions():
        client = create_client(region_id)
        for inst in iter_instances(client, region_id):
            spec = f"{inst.instance_type} | {inst.cpu} vCPU | {inst.memory} GiB"
            counter[spec] += 1

    lines = []
    for spec, cnt in counter.most_common():
        lines.append(f"{cnt}\t{spec}")

    output = "\n".join(lines) if lines else "No ECS instances found."
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/summary_instances_by_instance_type.py

```python
#!/usr/bin/env python3
"""Summarize ECS instance counts by instance type across all regions."""

from __future__ import annotations

import argparse
import os
from collections import Counter

from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    ak = os.getenv("ALICLOUD_ACCESS_KEY_ID") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_ID")
    sk = os.getenv("ALICLOUD_ACCESS_KEY_SECRET") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_SECRET")
    if ak and sk:
        config.access_key_id = ak
        config.access_key_secret = sk
    return Ecs20140526Client(config)


def list_regions() -> list[str]:
    client = create_client("cn-hangzhou")
    resp = client.describe_regions(ecs_models.DescribeRegionsRequest())
    return [r.region_id for r in resp.body.regions.region]


def iter_instances(client: Ecs20140526Client, region_id: str):
    page_number = 1
    page_size = 100
    while True:
        resp = client.describe_instances(ecs_models.DescribeInstancesRequest(
            region_id=region_id,
            page_number=page_number,
            page_size=page_size,
        ))
        for inst in resp.body.instances.instance:
            yield inst
        total = resp.body.total_count
        if page_number * page_size >= total:
            break
        page_number += 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", help="Write output to file")
    args = parser.parse_args()

    counter: Counter[str] = Counter()
    for region_id in list_regions():
        client = create_client(region_id)
        for inst in iter_instances(client, region_id):
            counter[inst.instance_type] += 1

    lines = ["instance_type\tcount"]
    for itype, cnt in sorted(counter.items()):
        lines.append(f"{itype}\t{cnt}")

    output = "\n".join(lines) if len(lines) > 1 else "No ECS instances found."
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/summary_instances_by_region.py

```python
#!/usr/bin/env python3
"""Summarize ECS instance counts by region (and optionally by status)."""

from __future__ import annotations

import argparse
import os
from collections import Counter

from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    ak = os.getenv("ALICLOUD_ACCESS_KEY_ID") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_ID")
    sk = os.getenv("ALICLOUD_ACCESS_KEY_SECRET") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_SECRET")
    if ak and sk:
        config.access_key_id = ak
        config.access_key_secret = sk
    return Ecs20140526Client(config)


def list_regions() -> list[str]:
    client = create_client("cn-hangzhou")
    resp = client.describe_regions(ecs_models.DescribeRegionsRequest())
    return [r.region_id for r in resp.body.regions.region]


def iter_instances(client: Ecs20140526Client, region_id: str):
    page_number = 1
    page_size = 100
    while True:
        resp = client.describe_instances(ecs_models.DescribeInstancesRequest(
            region_id=region_id,
            page_number=page_number,
            page_size=page_size,
        ))
        for inst in resp.body.instances.instance:
            yield inst
        total = resp.body.total_count
        if page_number * page_size >= total:
            break
        page_number += 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--by-status", action="store_true", help="Break down by instance status")
    parser.add_argument("--output", help="Write output to file")
    args = parser.parse_args()

    counter: Counter[str] = Counter()
    for region_id in list_regions():
        client = create_client(region_id)
        for inst in iter_instances(client, region_id):
            key = f"{region_id}\t{inst.status}" if args.by_status else region_id
            counter[key] += 1

    lines = []
    if args.by_status:
        lines.append("region_id\tstatus\tcount")
        for key, cnt in sorted(counter.items()):
            region_id, status = key.split("\t", 1)
            lines.append(f"{region_id}\t{status}\t{cnt}")
    else:
        lines.append("region_id\tcount")
        for region_id, cnt in sorted(counter.items()):
            lines.append(f"{region_id}\t{cnt}")

    output = "\n".join(lines) if lines else "No ECS instances found."
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/summary_instances_by_security_group.py

```python
#!/usr/bin/env python3
"""Summarize ECS instance counts by security group across all regions."""

from __future__ import annotations

import argparse
import os
from collections import Counter

from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    ak = os.getenv("ALICLOUD_ACCESS_KEY_ID") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_ID")
    sk = os.getenv("ALICLOUD_ACCESS_KEY_SECRET") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_SECRET")
    if ak and sk:
        config.access_key_id = ak
        config.access_key_secret = sk
    return Ecs20140526Client(config)


def list_regions() -> list[str]:
    client = create_client("cn-hangzhou")
    resp = client.describe_regions(ecs_models.DescribeRegionsRequest())
    return [r.region_id for r in resp.body.regions.region]


def iter_instances(client: Ecs20140526Client, region_id: str):
    page_number = 1
    page_size = 100
    while True:
        resp = client.describe_instances(ecs_models.DescribeInstancesRequest(
            region_id=region_id,
            page_number=page_number,
            page_size=page_size,
        ))
        for inst in resp.body.instances.instance:
            yield inst
        total = resp.body.total_count
        if page_number * page_size >= total:
            break
        page_number += 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", help="Write output to file")
    args = parser.parse_args()

    counter: Counter[str] = Counter()
    for region_id in list_regions():
        client = create_client(region_id)
        for inst in iter_instances(client, region_id):
            group_ids = []
            if inst.security_group_ids and inst.security_group_ids.security_group_id:
                group_ids = inst.security_group_ids.security_group_id
            if not group_ids:
                counter["(none)"] += 1
                continue
            for sg in group_ids:
                counter[sg] += 1

    lines = ["security_group_id\tcount"]
    for sg_id, cnt in sorted(counter.items()):
        lines.append(f"{sg_id}\t{cnt}")

    output = "\n".join(lines) if len(lines) > 1 else "No ECS instances found."
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/summary_instances_by_status.py

```python
#!/usr/bin/env python3
"""Summarize ECS instance counts by status across all regions."""

from __future__ import annotations

import argparse
import os
from collections import Counter

from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    ak = os.getenv("ALICLOUD_ACCESS_KEY_ID") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_ID")
    sk = os.getenv("ALICLOUD_ACCESS_KEY_SECRET") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_SECRET")
    if ak and sk:
        config.access_key_id = ak
        config.access_key_secret = sk
    return Ecs20140526Client(config)


def list_regions() -> list[str]:
    client = create_client("cn-hangzhou")
    resp = client.describe_regions(ecs_models.DescribeRegionsRequest())
    return [r.region_id for r in resp.body.regions.region]


def iter_instances(client: Ecs20140526Client, region_id: str):
    page_number = 1
    page_size = 100
    while True:
        resp = client.describe_instances(ecs_models.DescribeInstancesRequest(
            region_id=region_id,
            page_number=page_number,
            page_size=page_size,
        ))
        for inst in resp.body.instances.instance:
            yield inst
        total = resp.body.total_count
        if page_number * page_size >= total:
            break
        page_number += 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", help="Write output to file")
    args = parser.parse_args()

    counter: Counter[str] = Counter()
    for region_id in list_regions():
        client = create_client(region_id)
        for inst in iter_instances(client, region_id):
            counter[inst.status] += 1

    lines = ["status\tcount"]
    for status, cnt in sorted(counter.items()):
        lines.append(f"{status}\t{cnt}")

    output = "\n".join(lines) if len(lines) > 1 else "No ECS instances found."
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

### scripts/summary_instances_by_vpc.py

```python
#!/usr/bin/env python3
"""Summarize ECS instance counts by VPC across all regions."""

from __future__ import annotations

import argparse
import os
from collections import Counter

from alibabacloud_ecs20140526.client import Client as Ecs20140526Client
from alibabacloud_ecs20140526 import models as ecs_models
from alibabacloud_tea_openapi import models as open_api_models


def create_client(region_id: str) -> Ecs20140526Client:
    config = open_api_models.Config(
        region_id=region_id,
        endpoint=f"ecs.{region_id}.aliyuncs.com",
    )
    ak = os.getenv("ALICLOUD_ACCESS_KEY_ID") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_ID")
    sk = os.getenv("ALICLOUD_ACCESS_KEY_SECRET") or os.getenv("ALIBABA_CLOUD_ACCESS_KEY_SECRET")
    if ak and sk:
        config.access_key_id = ak
        config.access_key_secret = sk
    return Ecs20140526Client(config)


def list_regions() -> list[str]:
    client = create_client("cn-hangzhou")
    resp = client.describe_regions(ecs_models.DescribeRegionsRequest())
    return [r.region_id for r in resp.body.regions.region]


def iter_instances(client: Ecs20140526Client, region_id: str):
    page_number = 1
    page_size = 100
    while True:
        resp = client.describe_instances(ecs_models.DescribeInstancesRequest(
            region_id=region_id,
            page_number=page_number,
            page_size=page_size,
        ))
        for inst in resp.body.instances.instance:
            yield inst
        total = resp.body.total_count
        if page_number * page_size >= total:
            break
        page_number += 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", help="Write output to file")
    args = parser.parse_args()

    counter: Counter[str] = Counter()
    for region_id in list_regions():
        client = create_client(region_id)
        for inst in iter_instances(client, region_id):
            vpc_id = None
            if inst.vpc_attributes:
                vpc_id = inst.vpc_attributes.vpc_id
            key = vpc_id or "(classic)"
            counter[key] += 1

    lines = ["vpc_id\tcount"]
    for vpc_id, cnt in sorted(counter.items()):
        lines.append(f"{vpc_id}\t{cnt}")

    output = "\n".join(lines) if len(lines) > 1 else "No ECS instances found."
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

