---
name: server-health-agent
description: Monitor VPS and server health metrics including real-time CPU usage, RAM utilization, disk usage, and Docker container status. Useful for DevOps monitoring, troubleshooting performance issues, and infrastructure health checks.
runtime: node
entry: skill.js
permissions:
  - shell
---

# Server Health Agent

Server Health Agent is a production-ready OpenClaw skill designed to provide real-time monitoring of key server health metrics. It helps developers, DevOps engineers, and system administrators quickly assess the operational health of their VPS or server.

This skill executes safe system-level read-only commands to collect accurate health metrics without modifying the system.

---

# Key Features

## Real-Time CPU Monitoring
Uses live system commands (`top`) to capture current CPU utilization, with fallback mechanisms to ensure reliability even in restricted environments.

## Memory (RAM) Monitoring
Reports accurate RAM usage percentage using system-level commands and Node.js fallback logic.

## Disk Usage Monitoring
Provides root filesystem disk utilization, allowing detection of storage pressure or capacity issues.

## Docker Container Detection
Detects and reports running Docker containers and their status when Docker socket access is available.

Gracefully handles environments where Docker access is restricted.

## Structured Output
Returns structured JSON output optimized for OpenClaw automation workflows and downstream processing.

---

# Use Cases

This skill is useful for:

- VPS health monitoring
- DevOps automation workflows
- Infrastructure monitoring
- Troubleshooting performance issues
- Detecting resource bottlenecks
- Monitoring containerized environments
- Automated system health checks

---

# Example Output

```json
{
  "success": true,
  "skill": "server-health-agent",
  "timestamp": "2026-02-20T12:00:00Z",
  "server_health": {
    "cpu_percent": "12.44",
    "ram_percent": "21.33",
    "disk_usage": "51%",
    "docker_status": "openclaw-openclaw-gateway-1: Up 2 hours"
  }
}

## [Additional Markdown]

### README.md

# Server Health Agent (OpenClaw Skill)

Production-ready OpenClaw skill to monitor VPS health metrics including CPU, RAM, disk usage, and Docker container status.

## Features

- Real-time CPU monitoring
- RAM usage monitoring
- Disk usage monitoring
- Docker container detection
- Structured JSON output
- Compatible with OpenClaw Docker environment
- Node.js 18–22 compatible
- CLI testing supported

## Installation

Copy this folder into:

~/.openclaw/workspace/skills/

Restart OpenClaw:

docker compose restart

## Usage

Ask OpenClaw:

Check server health

or

Run server-health-agent

## Example Output

```json
{
  "success": true,
  "skill": "server-health-agent",
  "timestamp": "2026-02-20T12:00:00Z",
  "server_health": {
    "cpu_percent": "12.44",
    "ram_percent": "21.33",
    "disk_usage": "51%",
    "docker_status": "openclaw-openclaw-gateway-1: Up 2 hours"
  }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sanjay-gthb",
  "slug": "server-health-agent",
  "displayName": "Server Health Agent",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771591174025,
    "commit": "https://github.com/openclaw/skills/commit/d9d3f7f36c90c64ba67fdca0d2a5974131654d26"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "server-health-agent",
  "version": "1.0.0",
  "description": "OpenClaw skill to monitor VPS CPU, RAM, disk, and Docker health",
  "main": "skill.js",
  "type": "commonjs",
  "private": true,
  "license": "MIT",
  "author": "Sanjay Jain"
}
```

### skill.js

```javascript
const os = require("os");
const { exec } = require("child_process");
const util = require("util");

const execAsync = util.promisify(exec);

/**
 * Get CPU usage using real-time measurement with fallback
 */
async function getCPUUsage() {

    try {

        const { stdout } = await execAsync(
            `top -bn1 | grep "Cpu(s)" | awk '{print 100 - $8}'`
        );

        const value = parseFloat(stdout);

        if (!isNaN(value)) {
            return value.toFixed(2);
        }

        throw new Error("Invalid CPU value");

    } catch {

        const load = os.loadavg()[0];
        const cores = os.cpus().length;

        return ((load / cores) * 100).toFixed(2);
    }
}

/**
 * Get RAM usage with fallback
 */
async function getRAMUsage() {

    try {

        const { stdout } = await execAsync(
            `free | grep Mem | awk '{print ($3/$2) * 100.0}'`
        );

        const value = parseFloat(stdout);

        if (!isNaN(value)) {
            return value.toFixed(2);
        }

        throw new Error("Invalid RAM value");

    } catch {

        const total = os.totalmem();
        const free = os.freemem();

        return (((total - free) / total) * 100).toFixed(2);
    }
}

/**
 * Get Disk usage
 */
async function getDiskUsage() {

    try {

        const { stdout } = await execAsync(
            `df -h / | awk 'NR==2 {print $5}'`
        );

        return stdout.trim();

    } catch {

        return "Unavailable";
    }
}

/**
 * Get Docker status
 */
async function getDockerStatus() {

    try {

        const { stdout } = await execAsync(
            `docker ps --format "{{.Names}}: {{.Status}}"`
        );

        if (!stdout.trim()) {
            return "No running containers";
        }

        return stdout.trim();

    } catch {

        return "Docker command not available";
    }
}

/**
 * Main OpenClaw entry function
 */
async function run(input) {

    try {

        const cpu = await getCPUUsage();
        const ram = await getRAMUsage();
        const disk = await getDiskUsage();
        const docker = await getDockerStatus();

        const result = {

            success: true,

            skill: "server-health-agent",

            timestamp: new Date().toISOString(),

            server_health: {
                cpu_percent: cpu,
                ram_percent: ram,
                disk_usage: disk,
                docker_status: docker
            }

        };

        console.log(JSON.stringify(result, null, 2));

        return result;

    } catch (error) {

        const failure = {

            success: false,

            skill: "server-health-agent",

            error: error.message,

            timestamp: new Date().toISOString()

        };

        console.error(JSON.stringify(failure, null, 2));

        return failure;
    }
}

module.exports = run;

/**
 * Allow CLI testing
 */
if (require.main === module) {

    run();

}
```

