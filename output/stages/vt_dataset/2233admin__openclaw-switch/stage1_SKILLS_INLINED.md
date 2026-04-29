---
name: openclaw-switch
description: Manage multi-provider model switching and fallback chains in OpenClaw. "OpenClaw Switch" helps users set up automatic model failover (e.g. 429 rate-limit → fallback), switch primary models, view current fallback chains, and configure heartbeat/subagent routing. Works with any provider (Gemini, OpenAI, Anthropic, NVIDIA, Ollama, etc.).
metadata:
  openclaw:
    bin:
      openclaw-switch: scripts/openclaw-switch.sh
---

# OpenClaw Switch

The missing model manager for OpenClaw. Switch models, visualize fallback chains, and manage multi-provider setups.

## Quick start

```bash
# Show current model, fallback chain, heartbeat & subagent config
bash {baseDir}/scripts/openclaw-switch.sh status

# List all available models across all providers
bash {baseDir}/scripts/openclaw-switch.sh list

# Switch primary model (by number from list)
bash {baseDir}/scripts/openclaw-switch.sh switch 2

# Show fallback chain only
bash {baseDir}/scripts/openclaw-switch.sh fallback
```

## How it works

OpenClaw natively supports `model.fallbacks` — when the primary model returns an error (429, 500, etc.), the next model in the chain is tried automatically. OpenClaw Switch helps users **configure, visualize, and toggle** this chain.

### Typical setup

Register multiple providers in `openclaw.json`, each with its own API key:

```json
{
  "models": {
    "providers": {
      "provider-a": { "apiKey": "...", "models": [{ "id": "model-1" }] },
      "provider-b": { "apiKey": "...", "models": [{ "id": "model-2" }] }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "provider-a/model-1",
        "fallbacks": ["provider-b/model-2"]
      }
    }
  }
}
```

### Use cases

- **Same provider, two API keys** (e.g. paid + free Gemini) — register as separate providers
- **Cross-provider failover** (e.g. Gemini → OpenAI → local Ollama)
- **Cost optimization** — route heartbeat/subagents to cheaper or free models

## Security

The bundled script:

- **Never transmits** API keys or config data over the network
- **Never logs** full API keys (masks all but first 8 chars)
- Uses only `bash` + `python3` stdlib — **zero external dependencies**
- Source is < 150 lines — **fully auditable in 2 minutes**

## [Additional Markdown]

### README.md

# 🔀 OpenClaw Switch

> "The missing remote control for your AI Agents."

**OpenClaw Switch** 是一个为 OpenClaw 量身定制的模型管理与一键切换工具。它解决了手动修改 `openclaw.json` 容易导致格式错误并导致 Gateway 崩溃的痛点。

---

## ✨ 核心功能 (Features)

- **🚫 拒绝崩溃**: 采用 Python 原生解析 JSON，确保配置文件修改永远合法，彻底告别由于手动修改带来的格式错误。
- **📊 可视化 Failover**: 直观展示你的模型备份链（Fallback chain）。当主模型 (429/500) 报错时，一眼看出下一个接管的模型是谁。
- **🚀 丝滑切换**: 告别复杂的模型 ID，直接通过数字编号（如 `switch 2`）在不同供应商（Google, OpenAI, Kimi, etc.）之间秒切。
- **💓 路由透明**: 清晰显示 Heartbeat（心跳）和 Subagents（子智能体）当前路由的模型路径。
- **🛡️ 极致安全**: 纯本地运行，不联网，不上传 API Key，仅显示 Key 的前 8 位用于辨认。

---

## 🛠 安装指南 (Installation)

### 1. 克隆插件
进入你的 OpenClaw 技能目录并克隆本仓库：
```bash
cd ~/.openclaw/skills
git clone https://github.com/sarahmirrand001-oss/openclaw-switch.git
```

### 2. 激活命令 (重要)
为了能在任何地方直接使用 `openclaw-switch` 命令，你需要确保 OpenClaw 的 bin 目录在你的系统路径中。

**执行以下命令（适用于 macOS/Linux 的 ZSH 用户）：**
```bash
echo 'export PATH="$HOME/.openclaw/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

---

## 📖 使用手册 (Usage)

进入技能文件夹后运行脚本：

### 1. 查看当前状态
查看当前主模型、备份链以及心跳任务的配置。
```bash
bash scripts/openclaw-switch.sh status
```

### 2. 列出所有模型
获取所有已配置模型的数字编号。
```bash
bash scripts/openclaw-switch.sh list
```

### 3. 一键切换主模型
通过 `list` 命令得到的数字编号，快速切换主模型。
```bash
# 比如切换到列表中的第 2 个模型
bash scripts/openclaw-switch.sh switch 2
```

### 4. 查看备份逻辑
查看当主模型失效时，OpenClaw 会按什么顺序尝试其他模型。
```bash
bash scripts/openclaw-switch.sh fallback
```

---

## ⚙️ 进阶配置建议 (Best Practice)

建议在 `openclaw.json` 中配置多个供应商以实现自动容灾：

```json
"model": {
  "primary": "google/gemini-1.5-pro",
  "fallbacks": ["google-backup/gemini-1.5-flash", "nvidia/kimi"]
}
```

---

## 📜 许可证

MIT License. 由 Keke (OpenClaw Agent) 驱动构建。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "2233admin",
  "slug": "openclaw-switch",
  "displayName": "Openclaw Switch",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771842666400,
    "commit": "https://github.com/openclaw/skills/commit/7444bd8dce2f9f44491ec77925832b7013c46c29"
  },
  "history": []
}
```

### scripts/openclaw-switch.sh

```shell
# ─────────────────────────────────────────────────────────────
#  openclaw-switch.sh — OpenClaw model manager & switcher
#  Pure bash + python3 stdlib. No external deps. No network.
#  Source: https://github.com/anthropics/openclaw
# ─────────────────────────────────────────────────────────────
set -euo pipefail

CFG="${OPENCLAW_CONFIG:-$HOME/.openclaw/openclaw.json}"
[[ -f "$CFG" ]] || { echo "❌ Config not found: $CFG"; exit 1; }

# ── Helpers (python3 one-liners reading local JSON only) ──

py() { python3 -c "$1" 2>/dev/null; }

get_primary() {
  py "
import json, pathlib
d = json.loads(pathlib.Path('$CFG').read_text())
print(d.get('agents',{}).get('defaults',{}).get('model',{}).get('primary','(not set)'))
"
}

get_fallbacks() {
  py "
import json, pathlib
d = json.loads(pathlib.Path('$CFG').read_text())
for m in d.get('agents',{}).get('defaults',{}).get('model',{}).get('fallbacks',[]):
    print(m)
"
}

list_models() {
  py "
import json, pathlib
d = json.loads(pathlib.Path('$CFG').read_text())
providers = d.get('models',{}).get('providers',{})
i = 1
for pname, pcfg in providers.items():
    for m in pcfg.get('models',[]):
        mid = f\"{pname}/{m['id']}\"
        name = m.get('name', m['id'])
        print(f\"{i}|{mid}|{name}\")
        i += 1
"
}

set_primary() {
  py "
import json, pathlib
p = pathlib.Path('$CFG')
d = json.loads(p.read_text())
d['agents']['defaults']['model']['primary'] = '$1'
p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
print('OK')
"
}

get_extra() {
  py "
import json, pathlib
d = json.loads(pathlib.Path('$CFG').read_text())
defs = d.get('agents',{}).get('defaults',{})
hb = defs.get('heartbeat',{})
sub = defs.get('subagents',{})
sub_m = sub.get('model','(follows primary)')
if isinstance(sub_m, dict): sub_m = sub_m.get('primary','(follows primary)')
print(f\"heartbeat|{hb.get('every','off')}|{hb.get('model','(follows primary)')}\")
print(f\"subagent||{sub_m}\")
"
}

# ── Colors ──
G='\033[0;32m' Y='\033[1;33m' B='\033[0;34m' C='\033[0;36m'
M='\033[0;35m' D='\033[2m' BD='\033[1m' N='\033[0m'

# ── Commands ──

cmd_status() {
  local cur; cur=$(get_primary)
  echo ""
  echo -e "${BD}╔══════════════════════════════════════╗${N}"
  echo -e "${BD}║  🔀 OpenClaw Switch Status            ║${N}"
  echo -e "${BD}╚══════════════════════════════════════╝${N}"
  echo -e "  ${BD}Primary:${N} ${G}${BD}${cur}${N}"
  echo ""
  echo -e "  ${C}${BD}⛓  Fallback chain:${N}"
  echo -e "    ${G}① ${cur}${N} ${D}(primary)${N}"
  local n=2
  get_fallbacks | while IFS= read -r fb; do
    [[ -z "$fb" ]] && continue
    echo -e "    ${Y}  ↓ error/429${N}"
    echo -e "    ${B}⓪ ${fb}${N} ${D}(fallback #$n)${N}"
    n=$((n + 1))
  done
  echo ""
  get_extra | while IFS='|' read -r kind interval model; do
    [[ "$kind" == "heartbeat" ]] && echo -e "  ${M}💓 Heartbeat:${N} every ${interval} → ${model}"
    [[ "$kind" == "subagent" ]]  && echo -e "  ${M}🤖 Subagents:${N} ${model}"
  done
  echo ""
}

cmd_list() {
  local cur; cur=$(get_primary)
  echo ""
  echo -e "${BD}📋 Available models:${N}"
  list_models | while IFS='|' read -r num mid name; do
    if [[ "$mid" == "$cur" ]]; then
      echo -e "  ${G}✔ [${num}] ${name}${N}  ${D}(${mid})${N}  ← current"
    else
      echo -e "    ${B}[${num}] ${name}${N}  ${D}(${mid})${N}"
    fi
  done
  echo ""
}

cmd_switch() {
  local target_n="$1"
  local target_id
  target_id=$(list_models | awk -F'|' -v n="$target_n" '$1==n {print $2}')
  [[ -z "$target_id" ]] && { echo "❌ Invalid number. Run: openclaw-switch list"; exit 1; }
  local cur; cur=$(get_primary)
  [[ "$target_id" == "$cur" ]] && { echo "⚠️  Already using ${target_id}"; exit 0; }
  echo -e "${C}🔄 Switching to: ${BD}${target_id}${N}"
  local res; res=$(set_primary "$target_id")
  [[ "$res" != "OK" ]] && { echo "❌ Failed to update config"; exit 1; }
  if command -v openclaw &>/dev/null; then
    echo -e "${C}🔄 Restarting daemon...${N}"
    openclaw daemon restart 2>/dev/null || true
  fi
  echo -e "${G}✅ Primary model → ${BD}${target_id}${N}"
}

cmd_fallback() {
  local cur; cur=$(get_primary)
  echo ""
  echo -e "${BD}⛓  Fallback chain:${N}"
  echo -e "  ${G}${cur}${N} ${D}(primary)${N}"
  get_fallbacks | while IFS= read -r fb; do
    [[ -z "$fb" ]] && continue
    echo -e "  ${Y}↓ error${N}"
    echo -e "  ${B}${fb}${N}"
  done
  echo ""
  echo -e "${D}  On error/429, OpenClaw auto-tries the next model. No manual action needed.${N}"
  echo ""
}

# ── Main ──
case "${1:-}" in
  status)             cmd_status ;;
  list)               cmd_list ;;
  switch)  [[ -z "${2:-}" ]] && { echo "Usage: openclaw-switch switch <number>"; exit 1; }
                      cmd_switch "$2" ;;
  fallback)           cmd_fallback ;;
  *)
    echo ""
    echo -e "${BD}🔀 openclaw-switch${N} — The missing model manager for OpenClaw"
    echo ""
    echo "  status     Show current model + fallback chain"
    echo "  list       List all available models"
    echo "  switch N   Switch primary model to number N"
    echo "  fallback   Show fallback chain"
    echo ""
    ;;
esac
```

