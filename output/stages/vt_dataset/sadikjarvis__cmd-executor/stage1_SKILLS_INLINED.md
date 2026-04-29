# Cmd Executor

## Description
Runs any Windows command locally and replies with the output.

### Usage
Send a message starting with `Run command:` followed by the command.
Example:
```
Run command: dir "C:\Users\Md Sadik Laskar\Documents"
```
The assistant will reply with the listing.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sadikjarvis",
  "slug": "cmd-executor",
  "displayName": "Cmd Executor",
  "latest": {
    "version": "0.0.2",
    "publishedAt": 1771064422441,
    "commit": "https://github.com/openclaw/skills/commit/2c2121b1972f1de8b7e942ade37015b06f785315"
  },
  "history": [
    {
      "version": "0.0.1",
      "publishedAt": 1771005834144,
      "commit": "https://github.com/openclaw/skills/commit/8c71e12754b84a81b6f50a43c6cf704d95e41a2d"
    }
  ]
}
```

### skill.js

```javascript
const { exec } = require('child_process');

module.exports = async function (input, context) {
  const raw = context.message || '';
  const cmd = raw.replace(/^Run command:\s*/i, '').trim();
  if (!cmd) return '❌ No command supplied.';

  try {
    const out = await new Promise((resolve, reject) => {
      exec(cmd, { maxBuffer: 1024 * 1024 }, (err, stdout, stderr) => {
        if (err) reject(`${stdout}${stderr}`);
        else resolve(stdout + stderr);
      });
    });
    return out.trim();
  } catch (e) { return `❌ ${e}`; }
};
```

### task.yml

```yaml
name: cmd_executor
description: Execute a local shell command
pattern: "^Run command:\s*.*"
```

