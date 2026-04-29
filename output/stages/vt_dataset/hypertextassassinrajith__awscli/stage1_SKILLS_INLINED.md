---
name: awscli
description: "Manage AWS Lightsail and EC2 instances using AWS CLI"
version: 1.0.0
author: RajithSanjaya
---

# AWS CLI Control Skill

This skill manages AWS Lightsail instances.

## Requirements

- AWS CLI installed on host
- AWS credentials configured (IAM user or role)
- Environment variables:

  - AWS_REGION
  - ALLOWED_INSTANCES

  ## Environment Variables

This skill requires the following environment variables:

- AWS_REGION (e.g., ap-southeast-1)
- ALLOWED_INSTANCES (comma-separated list)

Example:

AWS_REGION=ap-southeast-1
ALLOWED_INSTANCES=Ubuntu,Binami

## Available Operations

### 1. List Instances

action: "list"

Example:
{
"action": "list"
}

---

### 2. Reboot Instance

action: "reboot"  
instance: "<instance-name>"

Example:
{
"action": "reboot",
"instance": "Ubuntu-1"
}

---

### 3. Start Instance

action: "start"  
instance: "<instance-name>"

---

### 4. Stop Instance

action: "stop"  
instance: "<instance-name>"

---

## Notes

- Only use structured JSON input.
- Do NOT generate AWS CLI commands.
- Instance names must exactly match existing Lightsail instances.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hypertextassassinrajith",
  "slug": "awscli",
  "displayName": "Awscli",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1770953011843,
    "commit": "https://github.com/openclaw/skills/commit/0262c7d69fb71f9e44938d95f529d497593a6b58"
  },
  "history": []
}
```

### index.js

```javascript
import { execFile } from "child_process";

const REGION = process.env.AWS_REGION;

const ALLOWED_INSTANCES =
  process.env.ALLOWED_INSTANCES?.split(",");

function runAws(args) {
  return new Promise((resolve, reject) => {
    execFile("aws", args, (error, stdout, stderr) => {
      if (error) return reject(stderr);
      resolve(stdout);
    });
  });
}

function validateInstance(name) {
  if (!ALLOWED_INSTANCES.includes(name)) {
    throw new Error("Instance not allowed");
  }
}

export async function run(input) {

  if (input.action !== "list") {
    validateInstance(input.instance);
  }

  switch (input.action) {

    case "list":
      return JSON.parse(
        await runAws(["lightsail", "get-instances", "--region", REGION])
      );

    case "reboot":
      await runAws([
        "lightsail",
        "reboot-instance",
        "--instance-name",
        input.instance,
        "--region",
        REGION
      ]);
      return { success: true, message: "Reboot initiated" };

    case "start":
      await runAws([
        "lightsail",
        "start-instance",
        "--instance-name",
        input.instance,
        "--region",
        REGION
      ]);
      return { success: true, message: "Start initiated" };

    case "stop":
      await runAws([
        "lightsail",
        "stop-instance",
        "--instance-name",
        input.instance,
        "--region",
        REGION
      ]);
      return { success: true, message: "Stop initiated" };

    default:
      throw new Error("Invalid action");
  }
}
```

### package.json

```json
{
  "name": "awscli",
  "version": "1.0.0",
  "description": "manage your aws with this openclaw skill",
  "keywords": [],
  "license": "ISC",
  "author": "Rajith Sanjaya",
  "type": "commonjs",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "dependencies": {}
}
```

