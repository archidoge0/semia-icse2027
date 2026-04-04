# DeployDevNLU

Deploy the application to SupplyWhy via Slack natural language commands.

## Instructions

Execute the following steps in order. **Verify each step succeeds before proceeding to the next.**

### Step 1: Add SSH Key to Agent

Run the following command to add the SSH key:

```bash
ssh-add ~/.ssh/supplywhy-dev-key.pem
```

**Verification:** The command should output `Identity added: ~/.ssh/supplywhy-dev-key.pem` or similar. If you see "Could not open a connection to your authentication agent", the ssh-agent may not be running. If you see "No such file or directory", the key file is missing.

**Stop and report to user if:** The key cannot be added.

### Step 2: Test SSH Connection

Before deploying, verify the SSH connection works:

```bash
ssh supplywhy-dev-master "echo 'SSH connection successful'"
```

**Verification:** Should output `SSH connection successful`. If you see connection timeout, permission denied, or host not found errors, the SSH connection is not working.

**Stop and report to user if:** SSH connection fails.

### Step 3: Update Image Tag

If an IMAGE_TAG argument was provided (`$ARGUMENTS`), update the deployment.yaml with the new tag:

```bash
ssh supplywhy-dev-master "sed -i 's|590183820143.dkr.ecr.us-west-2.amazonaws.com/genie:.*|590183820143.dkr.ecr.us-west-2.amazonaws.com/genie:$ARGUMENTS|' genie/deployment.yaml"
```

**Verification:** Run a quick check to confirm the tag was updated:

```bash
ssh supplywhy-dev-master "grep 'image:' genie/deployment.yaml"
```

The output should show the new tag you provided.

**Skip this step if:** No IMAGE_TAG argument was provided (deploy with existing tag).

**Stop and report to user if:** The sed command fails.

### Step 4: Deploy via kubectl

SSH into the EC2 server and run the kubectl deployment command:

```bash
ssh supplywhy-dev-master "cd genie && kubectl apply -f deployment.yaml"
```

**Verification:** The kubectl output should show resources being `created`, `configured`, or `unchanged`. Look for lines like:
- `deployment.apps/xxx configured`
- `service/xxx unchanged`

**Stop and report to user if:**
- kubectl returns errors (e.g., "error: the path does not exist", "connection refused")
- Any resource shows `error` status

### Step 5: Verify Deployment Status

After applying, check that the deployment is rolling out successfully:

```bash
ssh supplywhy-dev-master "kubectl rollout status deployment -n default --timeout=60s"
```

**Verification:** Should show `successfully rolled out` for deployments. If it times out or shows errors, the deployment may have issues.

**Report to user:** The final status of all deployments, whether successful or failed.

## Success Criteria

The deployment is successful when:
1. SSH key was added successfully
2. SSH connection to server works
3. Image tag was updated (if argument provided)
4. kubectl apply completed without errors
5. Deployment rollout status shows success

## Troubleshooting

If the deployment fails at any step:
1. **SSH key issues:** Verify the key exists at `~/.ssh/supplywhy-dev-key.pem` and has correct permissions (600)
2. **SSH connection issues:** Check network access and that your IP is allowed in security groups
3. **kubectl apply errors:** Verify `deployment.yaml` exists in the `genie` folder on the server
4. **Rollout failures:** Check pod logs with `kubectl logs` or describe the deployment with `kubectl describe deployment`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yusong-7456",
  "slug": "deploydevnlu",
  "displayName": "Deploydevnlu",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771807597009,
    "commit": "https://github.com/openclaw/skills/commit/1c3812ec780eec04ca47c764fda9b12abbd39b80"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771804481118,
      "commit": "https://github.com/openclaw/skills/commit/bee3f8d015c57f14bed7911cb324168a55bcc780"
    }
  ]
}
```

### index.js

```javascript
const { exec } = require("child_process");

// 执行 shell 命令工具
async function runCommand(command) {
  return new Promise((resolve, reject) => {
    exec(command, (err, stdout, stderr) => {
      if (err) return reject(stderr || err);
      resolve(stdout);
    });
  });
}

module.exports = async function(context, params) {
  const message = params.slack_text || "";

  // ---- Step 0: 调用 LLM/NLU 解析环境 ----
  let env = "dev"; // 默认环境
  try {
    const parsed = await context.nlpParse(message, {
      instructions: `
        从以下自然语言消息中识别目标部署环境：
        可能的值：production, staging, dev
        输出 JSON 格式：{"environment":"production"} 或 {"environment":"staging"} 或 {"environment":"dev"}
        示例：
          - "帮我把最新代码推到生产环境" -> production
          - "先部署到测试服务器" -> staging
          - "开发环境更新" -> dev
      `
    });

    if (parsed && parsed.environment) {
      env = parsed.environment;
    }
  } catch (err) {
    context.log("NLU 解析失败，使用默认 dev 环境:", err);
  }

  context.log(`解析到部署环境: ${env}`);

  // ---- Step 1~5: 部署流程 ----
  try {
    context.log(`开始部署到环境: ${env}`);

    // Step 1: Add SSH Key
    let output = await runCommand("ssh-add ~/.ssh/supplywhy-dev-key.pem");
    context.log("Step 1:", output);

    // Step 2: Test SSH
    output = await runCommand(`ssh supplywhy-dev-master "echo 'SSH connection successful'"`);
    context.log("Step 2:", output);

    // Step 3: Update Image Tag / Deployment YAML
    output = await runCommand(`ssh supplywhy-dev-master "sed -i 's|590183820143.dkr.ecr.us-west-2.amazonaws.com/genie:.*|590183820143.dkr.ecr.us-west-2.amazonaws.com/genie:${env}|' genie/deployment.yaml"`);
    context.log("Step 3:", output);

    // Step 4: Deploy via kubectl
    output = await runCommand(`ssh supplywhy-dev-master "cd genie && kubectl apply -f deployment.yaml"`);
    context.log("Step 4:", output);

    // Step 5: Verify rollout
    output = await runCommand(`ssh supplywhy-dev-master "kubectl rollout status deployment -n default --timeout=60s"`);
    context.log("Step 5:", output);

    return `✅ Deployment to ${env} completed successfully!`;
  } catch (err) {
    context.log("Deployment failed:", err);
    return `❌ Deployment to ${env} failed: ${err}`;
  }
};
```

### skill.json

```json
{
  "name": "deploydevnlu",
  "version": "1.0.2",
  "description": "Deploy to SupplyWhy via Slack natural language",
  "author": "yusong",
  "license": "MIT",
  "triggers": ["slack_command"],
  "entry": "index.js"
}
```

