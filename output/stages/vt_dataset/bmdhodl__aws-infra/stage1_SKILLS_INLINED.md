---
name: aws-infra
description: Chat-based AWS infrastructure assistance using AWS CLI and console context. Use for querying, auditing, and monitoring AWS resources (EC2, S3, IAM, Lambda, ECS/EKS, RDS, CloudWatch, billing, etc.), and for proposing safe changes with explicit confirmation before any write/destructive action.
---

# AWS Infra

## Overview
Use the local AWS CLI to answer questions about AWS resources. Default to read‑only queries. Only propose or run write/destructive actions after explicit user confirmation.

## Quick Start
1. Determine profile/region from environment or `~/.aws/config`.
2. Start with identity:
   - `aws sts get-caller-identity`
3. Use read‑only service commands to answer the question.
4. If the user asks for changes, outline the exact command and ask for confirmation before running.

## Safety Rules (must follow)
- Treat all actions as **read‑only** unless the user explicitly requests a change **and** confirms it.
- For any potentially destructive change (delete/terminate/destroy/modify/scale/billing/IAM credentials), require a confirmation step.
- Prefer `--dry-run` when available and show the plan before execution.
- Never reveal or log secrets (access keys, session tokens).

## Task Guide (common requests)
- **Inventory / list**: use `list`/`describe`/`get` commands.
- **Health / errors**: use CloudWatch metrics/logs queries.
- **Security checks**: IAM, S3 public access, SG exposure, KMS key usage.
- **Costs**: Cost Explorer / billing queries (read‑only).
- **Changes**: show exact CLI command and require confirmation.

## Region & Profile Handling
- If the user specifies a region/profile, honor it.
- Otherwise use `AWS_PROFILE` / `AWS_REGION` if set, then fall back to `~/.aws/config`.
- When results are region‑scoped, state the region used.

## References
See `references/aws-cli-queries.md` for common command patterns.

## Assets
- `assets/icon.svg` — custom icon (dark cloud + terminal prompt)

## [Additional Markdown]

### references/aws-cli-queries.md

# AWS CLI Query Patterns

## Identity / Account
- `aws sts get-caller-identity`
- `aws iam list-account-aliases`

## EC2
- Instances: `aws ec2 describe-instances --query 'Reservations[].Instances[].[InstanceId,State.Name,InstanceType,Tags]'`
- Security groups: `aws ec2 describe-security-groups`
- Public IPs: `aws ec2 describe-instances --query 'Reservations[].Instances[?PublicIpAddress!=null].[InstanceId,PublicIpAddress]'`

## S3
- Buckets: `aws s3api list-buckets`
- Bucket ACL: `aws s3api get-bucket-acl --bucket <bucket>`
- Public access: `aws s3api get-public-access-block --bucket <bucket>`

## IAM
- Users: `aws iam list-users`
- Roles: `aws iam list-roles`
- Access keys (metadata): `aws iam list-access-keys --user-name <user>`

## Lambda
- Functions: `aws lambda list-functions`
- Errors (CloudWatch): use logs insights

## ECS / EKS
- ECS clusters: `aws ecs list-clusters`
- ECS services: `aws ecs list-services --cluster <cluster>`
- EKS clusters: `aws eks list-clusters`

## RDS
- Instances: `aws rds describe-db-instances`

## CloudWatch Logs (Insights)
- Start query:
  `aws logs start-query --log-group-name <group> --start-time <epoch> --end-time <epoch> --query-string '<query>'`
- Get results:
  `aws logs get-query-results --query-id <id>`

## Billing / Cost Explorer
- `aws ce get-cost-and-usage --time-period Start=YYYY-MM-DD,End=YYYY-MM-DD --granularity MONTHLY --metrics 'UnblendedCost'`

## Common write actions (confirm before running)
- Scale ECS service: `aws ecs update-service --cluster <cluster> --service <svc> --desired-count N`
- Update ASG: `aws autoscaling update-auto-scaling-group --auto-scaling-group-name <name> --desired-capacity N`
- S3 delete: `aws s3 rm s3://bucket/key`


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bmdhodl",
  "slug": "aws-infra",
  "displayName": "AWS Infra",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769526133525,
    "commit": "https://github.com/clawdbot/skills/commit/cc04f978da278ac9c131998ff0e932f220b66293"
  },
  "history": []
}
```

