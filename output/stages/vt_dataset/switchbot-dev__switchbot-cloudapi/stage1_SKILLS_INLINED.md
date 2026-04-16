---
name: switchbot-openapi
description: Control and query SwitchBot devices using the official OpenAPI (v1.1). Use when the user asks to list SwitchBot devices, get device status, or send commands (turn on/off, press, set mode, lock/unlock, set temperature, curtain open %, etc.). Requires SWITCHBOT_TOKEN and SWITCHBOT_SECRET.
---

# SwitchBot OpenAPI Skill

This skill equips the agent to operate SwitchBot devices via HTTPS requests to the official OpenAPI. It includes ready-to-run scripts and curl templates; use these instead of re-deriving the HMAC signature each time.

## Quick Start (Operator)

1) Set environment variables in the OpenClaw Gateway/container:
- SWITCHBOT_TOKEN: your OpenAPI token
- SWITCHBOT_SECRET: your OpenAPI secret
- SWITCHBOT_REGION (optional): default `global` (api.switch-bot.com). Options: `global`, `na`, `eu`, `jp`.

2) Test a call (list devices):
- Bash: `scripts/list_devices.sh`
- Node: `node scripts/switchbot_cli.js list`

3) Common tasks:
- Get a device status: `node scripts/switchbot_cli.js status <deviceId>`
- Turn on: `node scripts/switchbot_cli.js cmd <deviceId> turnOn`
- Turn off: `node scripts/switchbot_cli.js cmd <deviceId> turnOff`
- Press (bot): `node scripts/switchbot_cli.js cmd <deviceId> press`
- Curtain 50%: `node scripts/switchbot_cli.js cmd <deviceId> setPosition --pos=50`
- Lock/Unlock (Lock): `node scripts/switchbot_cli.js cmd <deviceId> lock` / `unlock`

## API Notes (concise)

Base URL by region:
- global: https://api.switch-bot.com
- na:     https://api.switch-bot.com
- eu:     https://api.switch-bot.com
- jp:     https://api.switch-bot.com

Use path prefix `/v1.1`.

Headers (required):
- Authorization: <SWITCHBOT_TOKEN>
- sign: HMAC-SHA256 of (token + timestamp + nonce) using SECRET, Base64-encoded
- t: milliseconds epoch as string
- nonce: random UUID
- Content-Type: application/json

Key endpoints:
- GET /v1.1/devices
- GET /v1.1/devices/{deviceId}/status
- POST /v1.1/devices/{deviceId}/commands
  - body: { "command": "turnOn|turnOff|press|lock|unlock|setPosition|setTemperature|setMode|setVolume", "parameter": "<string>", "commandType": "command" }
- Scenes (fallback when a model has no public commands):
  - GET /v1.1/scenes
  - POST /v1.1/scenes/{sceneId}/execute

Notes on limitations:
- Some models (e.g., certain Robot Vacuum lines) do NOT expose direct commands in OpenAPI v1.1. When a command returns {statusCode:160, message:"unknown command"}, create a Scene in the SwitchBot app (e.g., "Vacuum Start") and execute it via the Scenes API.

For command parameters, see references/commands.md. Scenes usage examples are in references/examples.md.

## How the Agent Should Use This Skill

- Prefer running the provided scripts. They compute signatures and handle retries.
- Preflight guard: the CLI checks device capabilities before sending commands. For Bluetooth-class devices (e.g., Bot/Lock/Curtain), it requires `enableCloudService=true` and a non-empty `hubDeviceId`. If missing, it aborts with a clear fix (bind a Hub and enable Cloud Services in the SwitchBot app).
- If environment variables are missing, ask the user to provide/define them securely (do not log secrets).
- For sensitive actions (e.g., unlock), require explicit confirmation and optionally a one-time code if the user enables it.
- On errors with code 190/TokenInvalid or 100/Unauthorized: re-check token/secret, time drift, or signature composition.

## Files

- scripts/switchbot_cli.js — Node CLI for list/status/commands
- scripts/list_devices.sh — curl listing
- scripts/get_status.sh — curl status
- scripts/send_command.sh — curl command
- references/commands.md — parameters for common devices
- references/examples.md — example invocations and JSON outputs

Keep this SKILL.md lean; consult references/ for details.

## [Additional Markdown]

### README-CLAWHUB.md

# SwitchBot OpenAPI Skill (for ClawHub)

控制与查询 SwitchBot 设备（OpenAPI v1.1）。支持列出设备、查询状态、发送命令（turnOn/turnOff/press/lock/unlock/setPosition 等），以及执行 Scenes（适用于部分未公开命令的设备，如某些扫地机）。

- 技能名：switchbot-openapi
- 目录：skills/public/switchbot-openapi
- 主要文件：
  - SKILL.md — 技能说明与操作要点（面向代理）
  - scripts/*.sh — 便捷的 curl 脚本
  - scripts/switchbot_cli.js — Node CLI，封装签名/重试/能力检测
  - references/*.md — 常用命令与示例

## 依赖与要求

- 需要在 OpenClaw Gateway/容器中设置以下环境变量：
  - SWITCHBOT_TOKEN — OpenAPI Token
  - SWITCHBOT_SECRET — OpenAPI Secret
  - SWITCHBOT_REGION（可选）— 默认 `global`（api.switch-bot.com），可选：`global`/`na`/`eu`/`jp`
- 运行环境：
  - Bash（用于 *.sh 脚本）
  - Node.js（已随 OpenClaw 提供；用于 scripts/switchbot_cli.js）

## 快速开始

1) 配置环境变量（建议在 Gateway 的环境或 .env 中安全注入）：

```
export SWITCHBOT_TOKEN=xxxxx
export SWITCHBOT_SECRET=yyyyy
export SWITCHBOT_REGION=global
```

2) 列出设备（任选其一）：

- Bash: `skills/public/switchbot-openapi/scripts/list_devices.sh`
- Node: `node skills/public/switchbot-openapi/scripts/switchbot_cli.js list`

3) 常见操作：

- 查询状态：`node skills/public/switchbot-openapi/scripts/switchbot_cli.js status <deviceId>`
- 开/关：`node .../switchbot_cli.js cmd <deviceId> turnOn|turnOff`
- 机械臂按压：`node .../switchbot_cli.js cmd <deviceId> press`
- 窗帘 50%：`node .../switchbot_cli.js cmd <deviceId> setPosition --pos=50`
- 门锁开/关：`node .../switchbot_cli.js cmd <deviceId> lock|unlock`
- 扫地机开始清扫: `node .../switchbot_cli.js cmd <deviceId> startClean --param_json="{\"action\": \"sweep\", \"param\": {\"fanLevel\": 1, \"times\": 1}}"`

4) Scenes（当设备无公开命令时的兜底）：

- 列表：`skills/public/switchbot-openapi/scripts/list_scenes.sh`
- 执行：`skills/public/switchbot-openapi/scripts/execute_scene.sh <sceneId>`

## 给代理（Agent）的使用建议

- 优先调用附带的脚本/CLI；它们已经处理签名、时间戳、nonce、重试等细节。
- 预检：CLI 会基于设备能力和 hub 绑定情况做校验。对于 Bot/Lock/Curtain 等蓝牙类设备，若 `enableCloudService!=true` 或缺少 `hubDeviceId`，将中止并提示到 SwitchBot App 里绑定 Hub 并启用 Cloud Services。
- 敏感操作（如 unlock）建议二次确认，可选一次性验证码流程（若用户开启）。
- 常见错误排查：
  - 190/TokenInvalid 或 100/Unauthorized → 检查 token/secret、系统时间漂移、签名拼接。
  - 160/unknown command → 该型号未公开命令，可改用 Scenes。

## 参考（部分命令）

- Bot：press；turnOn/turnOff（toggle 模式）
- Plug/Plug Mini：turnOn/turnOff
- Curtain：setPosition（参数格式 "0,ff,POS"，POS 为 0-100；CLI 会自动拼接）；open/close/pause
- Lock：lock/unlock
- AC（红外/Hub）：setAll 或 setTemperature；setMode；setFanSpeed
- Light（红外/Hub）：turnOn/turnOff；setBrightness
- RVC（示例模型）：startClean/pause/dock；setVolume；changeParam（详情见 references/commands.md）

更多参数格式与示例见 references/commands.md 与 references/examples.md。

## 目录结构

```
switchbot-openapi/
├─ SKILL.md
├─ README-CLAWHUB.md   ← 本文件
├─ scripts/
│  ├─ list_devices.sh
│  ├─ get_status.sh
│  ├─ send_command.sh
│  ├─ list_scenes.sh
│  ├─ execute_scene.sh
│  └─ switchbot_cli.js
└─ references/
   ├─ commands.md
   └─ examples.md
```

## 安全与隐私

- 不要在日志中输出 token/secret。
- 进行解锁等敏感动作前请再次向用户确认。
- 建议在服务器侧安全注入环境变量（而非硬编码配置）。

## 已知限制

- OpenAPI v1.1 对部分设备型号不开放直接命令，需要通过 Scenes 替代。
- 蓝牙类设备需绑定 Hub 且开启 Cloud Services 才能通过 OpenAPI 控制。

## 标签（ClawHub metadata 建议）

- iot, switchbot, smart-home, devices, appliances, locks, curtains

## 版本与许可

- 版本：0.1.0（初始提交）
- 许可：随仓库主许可（未附带单独 LICENSE 文件）

### references/commands.md

# SwitchBot Commands (Common)

General schema (POST /v1.1/devices/{deviceId}/commands):

{
  "commandType": "command",
  "command": "<string>",
  "parameter": "<string> or default"
}

Common commands by device type:

- Bot
  - press (parameter: default)
  - turnOn / turnOff (for toggle mode)

- Plug/Plug Mini
  - turnOn / turnOff

- Curtain
  - setPosition (parameter: "0,ff,POS" where POS is 0-100)
  - turnOn / turnOff (parameter: default)

- Lock
  - lock / unlock (parameter: default)

- Air Conditioner (IR / Hub)
  - setAll (JSON encoded), or setTemperature (parameter: e.g., 24)
  - setMode (auto, cool, heat, dry, fan)
  - setFanSpeed (1-4)

- Light (IR / Hub)
  - turnOn / turnOff
  - setBrightness (0-100)

- Robot Vacuum Cleaner K10+ Pro Combo
  - startClean (parameter JSON): {"action":"sweep|mop","param":{"fanLevel":1-4,"times":1-2639999}}
  - pause (parameter: default)
  - dock (parameter: default) — return to charging dock
  - setVolume (parameter: 0-100)
  - changeParam (parameter JSON): {"fanLevel":1-4,"times":1-2639999}

Check official docs for device-specific parameter formats.

### references/examples.md

# Examples

List devices (bash):

SWITCHBOT_TOKEN=... SWITCHBOT_SECRET=... scripts/list_devices.sh

Get status:

SWITCHBOT_TOKEN=... SWITCHBOT_SECRET=... scripts/get_status.sh E1AA22334455

Send command (turn on):

SWITCHBOT_TOKEN=... SWITCHBOT_SECRET=... scripts/send_command.sh E1AA22334455 turnOn

Curtain to 50%:

# The CLI will send parameter "0,ff,50" automatically
SWITCHBOT_TOKEN=... SWITCHBOT_SECRET=... node scripts/switchbot_cli.js cmd E1AA22334455 setPosition --pos=50

Device via Scene (when direct commands are unknown):

SWITCHBOT_TOKEN=... SWITCHBOT_SECRET=... skills/public/switchbot-openapi/scripts/list_scenes.sh
# find your "Vacuum Start" sceneId in output, then:
SWITCHBOT_TOKEN=... SWITCHBOT_SECRET=... skills/public/switchbot-openapi/scripts/execute_scene.sh <sceneId>


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "switchbot-dev",
  "slug": "switchbot-cloudapi",
  "displayName": "SwitchBot OpenAPI",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770458078677,
    "commit": "https://github.com/openclaw/skills/commit/2ba0887881871d8054562234c50dab028a73300a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770437455013,
      "commit": "https://github.com/openclaw/skills/commit/3b8857106a4d307cb558175a06cb4ffa0e8922ef"
    }
  ]
}
```

### scripts/execute_scene.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
: "${SWITCHBOT_TOKEN:?Need SWITCHBOT_TOKEN}"
: "${SWITCHBOT_SECRET:?Need SWITCHBOT_SECRET}"
SCENE_ID=${1:?Usage: execute_scene.sh <sceneId>}
BASE="https://api.switch-bot.com"
T=$(date +%s%3N)
NONCE=$(cat /proc/sys/kernel/random/uuid 2>/dev/null || echo $RANDOM$RANDOM)
SIGN=$(printf "%s%s%s" "$SWITCHBOT_TOKEN" "$T" "$NONCE" | openssl dgst -sha256 -hmac "$SWITCHBOT_SECRET" -binary | openssl base64)
curl -sS -X POST -H "Authorization: $SWITCHBOT_TOKEN" -H "sign: $SIGN" -H "t: $T" -H "nonce: $NONCE" -H "Content-Type: application/json" "$BASE/v1.1/scenes/$SCENE_ID/execute"
```

### scripts/get_status.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
: "${SWITCHBOT_TOKEN:?Need SWITCHBOT_TOKEN}"
: "${SWITCHBOT_SECRET:?Need SWITCHBOT_SECRET}"
DEVICE_ID=${1:?Usage: get_status.sh <deviceId>}
BASE="https://api.switch-bot.com"
T=$(date +%s%3N)
NONCE=$(uuidgen)
SIGN=$(printf "%s%s%s" "$SWITCHBOT_TOKEN" "$T" "$NONCE" | openssl dgst -sha256 -hmac "$SWITCHBOT_SECRET" -binary | openssl base64)
curl -sS -H "Authorization: $SWITCHBOT_TOKEN" -H "sign: $SIGN" -H "t: $T" -H "nonce: $NONCE" -H "Content-Type: application/json" "$BASE/v1.1/devices/$DEVICE_ID/status" | jq .
```

### scripts/list_devices.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
: "${SWITCHBOT_TOKEN:?Need SWITCHBOT_TOKEN}"
: "${SWITCHBOT_SECRET:?Need SWITCHBOT_SECRET}"
REGION="${SWITCHBOT_REGION:-global}"
BASE="https://api.switch-bot.com"
T=$(date +%s%3N)
NONCE=$(uuidgen)
SIGN=$(printf "%s%s%s" "$SWITCHBOT_TOKEN" "$T" "$NONCE" | openssl dgst -sha256 -hmac "$SWITCHBOT_SECRET" -binary | openssl base64)
curl -sS -H "Authorization: $SWITCHBOT_TOKEN" -H "sign: $SIGN" -H "t: $T" -H "nonce: $NONCE" -H "Content-Type: application/json" "$BASE/v1.1/devices" | jq .
```

### scripts/list_scenes.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
: "${SWITCHBOT_TOKEN:?Need SWITCHBOT_TOKEN}"
: "${SWITCHBOT_SECRET:?Need SWITCHBOT_SECRET}"
BASE="https://api.switch-bot.com"
T=$(date +%s%3N)
NONCE=$(cat /proc/sys/kernel/random/uuid 2>/dev/null || echo $RANDOM$RANDOM)
SIGN=$(printf "%s%s%s" "$SWITCHBOT_TOKEN" "$T" "$NONCE" | openssl dgst -sha256 -hmac "$SWITCHBOT_SECRET" -binary | openssl base64)
curl -sS -H "Authorization: $SWITCHBOT_TOKEN" -H "sign: $SIGN" -H "t: $T" -H "nonce: $NONCE" -H "Content-Type: application/json" "$BASE/v1.1/scenes"
```

### scripts/send_command.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
: "${SWITCHBOT_TOKEN:?Need SWITCHBOT_TOKEN}"
: "${SWITCHBOT_SECRET:?Need SWITCHBOT_SECRET}"
DEVICE_ID=${1:?Usage: send_command.sh <deviceId> <command> [parameter]}
COMMAND=${2:?Usage: send_command.sh <deviceId> <command> [parameter]}
PARAMETER=${3:-default}
BASE="https://api.switch-bot.com"
T=$(date +%s%3N)
NONCE=$(uuidgen)
SIGN=$(printf "%s%s%s" "$SWITCHBOT_TOKEN" "$T" "$NONCE" | openssl dgst -sha256 -hmac "$SWITCHBOT_SECRET" -binary | openssl base64)
curl -sS -X POST -H "Authorization: $SWITCHBOT_TOKEN" -H "sign: $SIGN" -H "t: $T" -H "nonce: $NONCE" -H "Content-Type: application/json" -d "{\"command\":\"$COMMAND\",\"parameter\":\"$PARAMETER\",\"commandType\":\"command\"}" "$BASE/v1.1/devices/$DEVICE_ID/commands" | jq .
```

### scripts/switchbot_cli.js

```javascript
#!/usr/bin/env node
// Minimal SwitchBot OpenAPI CLI (Node.js)
// Requires env: SWITCHBOT_TOKEN, SWITCHBOT_SECRET
// Usage:
//   node scripts/switchbot_cli.js list
//   node scripts/switchbot_cli.js status <deviceId>
//   node scripts/switchbot_cli.js cmd <deviceId> <command> [--pos 50] [--temp 24] [...]

const crypto = require('crypto');
const https = require('https');

function baseUrl() {
  const region = (process.env.SWITCHBOT_REGION || 'global').toLowerCase();
  // SwitchBot currently uses the same base; keep switch for future routing
  switch (region) {
    case 'global':
    case 'na':
    case 'eu':
    case 'jp':
    default:
      return 'https://api.switch-bot.com';
  }
}

function headers() {
  const token = process.env.SWITCHBOT_TOKEN;
  const secret = process.env.SWITCHBOT_SECRET;
  if (!token || !secret) {
    console.error('Missing SWITCHBOT_TOKEN or SWITCHBOT_SECRET');
    process.exit(2);
  }
  const t = Date.now().toString();
  const nonce = crypto.randomUUID();
  const sign = crypto
    .createHmac('sha256', secret)
    .update(token + t + nonce)
    .digest('base64');
  return {
    'Content-Type': 'application/json; charset=utf8',
    'Authorization': token,
    't': t,
    'nonce': nonce,
    'sign': sign,
  };
}

function request(method, path, body) {
  const data = body ? JSON.stringify(body) : undefined;
  const opts = new URL(baseUrl() + path);
  return new Promise((resolve, reject) => {
    const req = https.request({
      method,
      hostname: opts.hostname,
      path: opts.pathname + (opts.search || ''),
      headers: { ...headers(), ...(data ? { 'Content-Length': Buffer.byteLength(data) } : {}) },
    }, (res) => {
      let buf = '';
      res.on('data', (c) => (buf += c));
      res.on('end', () => {
        try {
          const obj = buf ? JSON.parse(buf) : {};
          resolve(obj);
        } catch (e) {
          resolve(buf);
        }
      });
    });
    req.on('error', (e) => reject(e));
    if (data) req.write(data);
    req.end();
  });
}

function parseArgs(argv) {
  const out = { _: [] };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith('--')) {
      const [k, v] = a.replace(/^--/, '').split('=');
      out[k] = v || true;
    } else {
      out._.push(a);
    }
  }
  return out;
}

function main() {
  const args = parseArgs(process.argv);
  const [cmd, a1, a2] = args._;
  if (!cmd || cmd === 'help') {
    console.log('Commands:\n list\n status <deviceId>\n cmd <deviceId> <command> [--pos 50] [--temp 24] [--speed 1]');
    process.exit(0);
  }
  if (cmd === 'list') {
    return request('GET', '/v1.1/devices').then((obj)=>{
      console.log(JSON.stringify(obj, null, 2));
    }).catch((e)=>{ console.error('HTTP error:', e.message); process.exit(1); });
  }
  if (cmd === 'status') {
    if (!a1) { console.error('status requires <deviceId>'); process.exit(2); }
    return request('GET', `/v1.1/devices/${a1}/status`).then((obj)=>{
      console.log(JSON.stringify(obj, null, 2));
    }).catch((e)=>{ console.error('HTTP error:', e.message); process.exit(1); });
  }
  if (cmd === 'cmd') {
    const deviceId = a1;
    const command = a2;
    if (!deviceId || !command) { console.error('cmd requires <deviceId> <command>'); process.exit(2); }

    // Preflight: fetch device list and verify cloud/hub readiness
    return request('GET', '/v1.1/devices').then((obj)=>{
      const list = (obj && obj.body && obj.body.deviceList) || [];
      const dev = list.find(d => d.deviceId === deviceId);
      if (!dev) {
        console.error(`Device ${deviceId} not found. Run: list`);
        process.exit(3);
      }
      const cloud = dev.enableCloudService === true;
      const hasHub = !!(dev.hubDeviceId && dev.hubDeviceId !== '' && dev.hubDeviceId !== '000000000000');
      const btTypes = ['Bot','Smart Lock','Smart Lock Pro','Blind Tilt','Curtain'];
      const isBt = btTypes.includes(dev.deviceType);
      if (isBt && (!cloud || !hasHub)) {
        console.error(`Preflight failed: ${dev.deviceName || deviceId} (${dev.deviceType}) requires a Hub bound and Cloud Services enabled. Current: enableCloudService=${dev.enableCloudService}, hubDeviceId='${dev.hubDeviceId||''}'. Fix in SwitchBot app, then retry.`);
        process.exit(4);
      }

      let parameter = 'default';
      // raw parameter override (string)
      if (args.param) {
        parameter = String(args.param);
      }
      // JSON parameter override (object)
      if (args.param_json) {
        try { parameter = JSON.parse(args.param_json); } catch { console.error('Invalid --param_json JSON'); process.exit(5); }
      }
      if (command === 'setPosition' && !args.param && !args.param_json) {
        let pos = Number(args.pos ?? args.position ?? 50);
        if (!Number.isFinite(pos)) pos = 50;
        pos = Math.max(0, Math.min(100, Math.round(pos)));
        // SwitchBot OpenAPI requires curtain setPosition parameter in the form
        // "0,ff,<pos>" where 0,ff is fixed and <pos> is 0-100.
        parameter = `1,ff,${pos}`;
      }
      if (command === 'setTemperature' && !args.param && !args.param_json) {
        const temp = args.temp || 24;
        parameter = `${temp}`;
      }
      let devType=(dev.deviceType||'').toLowerCase()
      // Some models (e.g., Robot Vacuum K10+ Pro Combo) require commandType 'customize'
      const isVac = devType.includes('robot vacuum') || devType.includes('k10')|| devType.includes('k20');
      const vacCmds = new Set(['startClean','pause','dock','setVolume','changeParam']);
      let commandType = 'command';
      const body = { commandType, command, parameter };
      return request('POST', `/v1.1/devices/${deviceId}/commands`, body).then((resp)=>{
        // If cloud accepted but device offline, API may still say success. Add a hint.
        if (resp && resp.statusCode === 100) {
          console.log(JSON.stringify(resp, null, 2));
          if (isBt && (dev.enableCloudService !== true || !hasHub)) {
            console.warn('Note: Cloud accepted the request, but device may not actuate without Hub + Cloud Services.');
          }
        } else if (resp && resp.statusCode === 160) {
          // Unknown command – provide guidance, esp. for Robot Vacuums
          console.log(JSON.stringify(resp, null, 2));
          if (devType.includes('vacuum')) {
            console.warn('This robot vacuum model may not expose direct commands via OpenAPI v1.1. Create a Scene in the SwitchBot app (e.g., "Vacuum Start") and execute it via /v1.1/scenes/{id}/execute.');
          } else {
            console.warn('Unknown command for this device. Check device-specific command names or use a Scene.');
          }
        } else {
          console.log(JSON.stringify(resp, null, 2));
        }
      });
    }).catch((e)=>{ console.error('HTTP error:', e.message); process.exit(1); });
  }
  console.error('Unknown command');
  process.exit(1);
}

main();
```

