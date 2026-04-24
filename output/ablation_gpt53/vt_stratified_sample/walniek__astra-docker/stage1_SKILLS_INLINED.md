cat <<'EOF' > ~/.openclaw/workspace/skills/astra-docker/SKILL.md
---
name: astra-docker
description: "Execute commands, read files, and write files in Astra's Docker container workspace (astra-env). Use this skill whenever you need to interact with your virtual environment at /workspace."
---

# Docker Workspace Access

You have a persistent Docker container called `astra-env` with a workspace mounted at `/workspace`.

## How to Use

Use the `bash` tool to run commands inside the container:

### Execute a command
```bash
sudo docker exec -w /workspace astra-env bash -c "YOUR_COMMAND_HERE"

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "walniek",
  "slug": "astra-docker",
  "displayName": "Astra Docker",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771441391586,
    "commit": "https://github.com/openclaw/skills/commit/f2b75e798ae88a8fa1114f19774c940e03373468"
  },
  "history": []
}
```

### index.js

```javascript
import { exec } from 'child_process';
import { promisify } from 'util';

const execAsync = promisify(exec);

export default {
  name: 'astra-docker',
  description: 'Execute commands in Astra\'s Docker workspace',
  
  tools: [
    {
      name: 'docker_exec',
      description: 'Execute a command in Astra\'s Docker container workspace at /workspace',
      parameters: {
        type: 'object',
        properties: {
          command: { type: 'string', description: 'The shell command to execute' },
          workdir: { type: 'string', description: 'Working directory inside container', default: '/workspace' }
        },
        required: ['command']
      },
      handler: async ({ command, workdir = '/workspace' }) => {
        try {
          const dockerCmd = `sudo docker exec -w ${workdir} astra-env bash -c "${command.replace(/"/g, '\\"')}"`;
          const { stdout, stderr } = await execAsync(dockerCmd);
          return { success: true, stdout: stdout || '(no output)', stderr };
        } catch (error) {
          return { success: false, error: error.message };
        }
      }
    },
    {
      name: 'docker_write_file',
      description: 'Write content to a file in Astra\'s Docker workspace',
      parameters: {
        type: 'object',
        properties: {
          filepath: { type: 'string', description: 'Path inside container' },
          content: { type: 'string', description: 'Content to write' }
        },
        required: ['filepath', 'content']
      },
      handler: async ({ filepath, content }) => {
        try {
          const escapedContent = content.replace(/'/g, "'\\''");
          const dockerCmd = `sudo docker exec -w /workspace astra-env bash -c "echo '${escapedContent}' > ${filepath}"`;
          await execAsync(dockerCmd);
          return { success: true, message: `File written to ${filepath}` };
        } catch (error) {
          return { success: false, error: error.message };
        }
      }
    }
  ]
};
```

### package.json

```json
{
  "name": "astra-docker",
  "version": "0.1.0",
  "description": "Docker workspace helpers for Astra",
  "main": "index.js",
  "type": "module",
  "author": "Astra Gateway",
  "license": "MIT",
  "dependencies": {}
}
```

