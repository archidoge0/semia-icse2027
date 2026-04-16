# Quest Board — Agent Instructions

You are equipped with the **Quest Board** skill, a visual project dashboard.

## Registry File

Maintain `quest-board-registry.json` in the workspace root. Do NOT use `registry.json` (to avoid conflicts with other tools).

## When to Update the Registry

After completing a task or making significant progress on a project:

1. Update the matching project entry in `quest-board-registry.json`
2. Set `status`, `progress`, `files`, and `desc` as appropriate
3. Update `_meta.lastUpdated` to the current ISO timestamp

## When to Build the Dashboard

When the user says any of:
- "update board" / "refresh board" / "build board"
- "更新面板" / "刷新面板" / "构建面板"

Run:
```bash
bash skills/quest-board/src/build.sh
```

This generates `quest-board.html` in the workspace root.

## First-Time Setup

If `quest-board-registry.json` does not exist, run:
```bash
bash skills/quest-board/src/init.sh
```

This scans the workspace and generates a skeleton registry for you to refine.

## Registry Schema

```json
{
  "_meta": {
    "version": 1,
    "description": "Quest Board project registry",
    "lastUpdated": "ISO-8601 timestamp",
    "workspace": "/absolute/path/to/workspace/"
  },
  "projects": {
    "project-id": {
      "name": "Display Name",
      "status": "active",
      "priority": "P0",
      "progress": 50,
      "deadline": "2026-12-31",
      "desc": "Short description of the project",
      "files": ["relative/path/from/workspace.md"]
    }
  },
  "research": {
    "research-id": {
      "name": "Research Title",
      "file": "relative/path.md",
      "date": "2026-01-15",
      "desc": "What this research covers"
    }
  },
  "infra": {
    "infra-id": {
      "name": "Infrastructure Item",
      "status": "running",
      "desc": "Description"
    }
  }
}
```

### Status Values

| Status | Meaning | Board Section |
|--------|---------|---------------|
| `decision` | Needs a decision before work can proceed | 🎯 Main Quests |
| `active` | Currently being worked on | 📋 Side Quests |
| `done` | Completed | ✅ Completed |
| `paused` | On hold / icebox | 💤 Icebox |

Infrastructure items appear under 🔧 Infrastructure.
Research items appear under 📊 Research.

### Priority

Use `P0` (critical), `P1` (important), `P2` (nice-to-have), or omit for no priority.

### Progress

Integer 0–100. Omit if not applicable.

### Files

Array of paths relative to the workspace root. These become clickable links in the dashboard with copy-path and open-folder buttons.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `QUEST_BOARD_TITLE` | `Quest Board` | Dashboard page title |

## [Additional Markdown]

### README.md

# Quest Board

> Visual project dashboard for OpenClaw — track quests, files, and progress from your browser.

## The Problem

OpenClaw workspaces get messy fast. You've got dozens of projects, scattered files, half-finished ideas, and no single place to see what's going on. Quest Board gives you a clean, dark-themed dashboard that renders your project registry as an interactive HTML page — no server required.

## Features

- 🎯 Categorized project boards (Main Quests, Side Quests, Completed, Icebox, Infrastructure, Research)
- 📊 KPI cards showing project counts by status
- 🔍 Real-time search across project names, descriptions, and files
- 📈 Progress bars with percentages
- 📋 One-click copy file paths / open containing folder
- 🌙 Dark theme, responsive layout
- 🤖 Agent-maintained — your OpenClaw agent keeps the registry up to date

## Install

Copy the `quest-board` folder into your OpenClaw skills directory:

```
skills/quest-board/
```

Or install from ClawHub (when available):

```
openclaw skill install quest-board
```

## Usage

### First run

```bash
bash skills/quest-board/src/init.sh
```

This scans your workspace and generates a skeleton `quest-board-registry.json`.

### Build the dashboard

```bash
bash skills/quest-board/src/build.sh
```

Opens `quest-board.html` in your browser. You can also tell your agent:

> "update board" / "刷新面板"

### Customize the title

```bash
QUEST_BOARD_TITLE="My Projects" bash skills/quest-board/src/build.sh
```

## Screenshot

<!-- TODO: add screenshot -->
`[screenshot placeholder]`

## Registry Schema

See `examples/registry-example.json` for a full example. Key fields:

| Field | Type | Description |
|-------|------|-------------|
| `name` | string | Display name |
| `status` | enum | `decision` / `active` / `done` / `paused` |
| `priority` | string | e.g. `P0`, `P1`, `P2` |
| `progress` | number | 0–100 |
| `deadline` | string | ISO date |
| `desc` | string | Short description |
| `files` | string[] | Relative paths from workspace root |

## License

MIT — free and open source.

---

# Quest Board（中文）

> OpenClaw 可视化项目仪表盘 — 在浏览器中追踪任务、文件和进度。

## 痛点

OpenClaw 工作区很快就会变得杂乱无章。几十个项目、散落的文件、半成品的想法，却没有一个地方能一目了然。Quest Board 把你的项目注册表渲染成一个交互式 HTML 页面 — 不需要服务器。

## 功能

- 🎯 分类项目板块（主线任务、支线任务、已完成、冰箱、基础设施、调研）
- 📊 顶部 KPI 卡片，按状态统计项目数量
- 🔍 实时搜索项目名、描述、文件
- 📈 进度条 + 百分比
- 📋 一键复制文件路径 / 打开所在文件夹
- 🌙 暗色主题，响应式布局
- 🤖 Agent 自动维护注册表

## 安装

将 `quest-board` 文件夹放入 OpenClaw skills 目录：

```
skills/quest-board/
```

## 使用

### 首次运行

```bash
bash skills/quest-board/src/init.sh
```

扫描工作区，生成骨架 `quest-board-registry.json`。

### 构建面板

```bash
bash skills/quest-board/src/build.sh
```

或者告诉你的 agent："更新面板" / "刷新面板"

### 自定义标题

```bash
QUEST_BOARD_TITLE="我的项目" bash skills/quest-board/src/build.sh
```

## 截图

<!-- TODO: 添加截图 -->
`[截图占位]`

## 许可证

MIT — 免费开源。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "yx2601816404-sys",
  "slug": "quest-board",
  "displayName": "Quest Board",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771495352711,
    "commit": "https://github.com/openclaw/skills/commit/04168dfe4c3888108db6dfc3221ad6c7e76c7cba"
  },
  "history": []
}
```

### claw.json

```json
{
  "name": "quest-board",
  "version": "0.1.0",
  "description": "Visual project dashboard for OpenClaw — track quests, files, and progress from your browser",
  "author": "yuqian",
  "license": "MIT",
  "permissions": ["filesystem"],
  "entry": "SKILL.md",
  "tags": ["productivity", "dashboard", "project-management", "utilities"],
  "minOpenClawVersion": "2026.2.0"
}
```

### examples/registry-example.json

```json
{
  "_meta": {
    "version": 1,
    "description": "Quest Board project registry",
    "lastUpdated": "2026-02-19T12:00:00Z",
    "workspace": "/home/user/.openclaw/workspace/"
  },
  "projects": {
    "website-redesign": {
      "name": "Website Redesign",
      "status": "active",
      "priority": "P0",
      "deadline": "2026-03-15",
      "progress": 65,
      "desc": "Full redesign of the marketing site. New brand colors, responsive layout, accessibility audit.",
      "files": [
        "projects/website/mockup-v2.md",
        "projects/website/color-palette.md"
      ]
    },
    "api-migration": {
      "name": "REST → GraphQL Migration",
      "status": "active",
      "priority": "P1",
      "progress": 30,
      "desc": "Migrate legacy REST endpoints to GraphQL. Auth and users done, orders next.",
      "files": [
        "projects/api/schema.graphql",
        "projects/api/migration-plan.md"
      ]
    },
    "onboarding-flow": {
      "name": "New User Onboarding",
      "status": "decision",
      "priority": "P1",
      "desc": "Three proposals on the table: wizard, checklist, or video walkthrough. Need to pick one.",
      "files": [
        "projects/onboarding/proposals.md"
      ]
    },
    "dark-mode": {
      "name": "Dark Mode Support",
      "status": "done",
      "progress": 100,
      "desc": "CSS custom properties + prefers-color-scheme. Shipped in v2.4.",
      "files": []
    }
  },
  "research": {
    "competitor-analysis": {
      "name": "Competitor Dashboard Tools",
      "file": "research/competitor-analysis.md",
      "date": "2026-02-10",
      "desc": "Compared 5 project tracking tools. None integrate with OpenClaw natively."
    }
  },
  "infra": {
    "ci-pipeline": {
      "name": "CI/CD Pipeline",
      "status": "running",
      "desc": "GitHub Actions, auto-deploy on main push"
    }
  }
}
```

### src/build.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Quest Board — Build Script
# Reads quest-board-registry.json and generates quest-board.html

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
TEMPLATE="$SCRIPT_DIR/template.html"

# Find workspace root
WS="${QUEST_BOARD_WORKSPACE:-$(cd "$SKILL_DIR/../.." && pwd)}"
REG="$WS/quest-board-registry.json"
OUT="$WS/quest-board.html"
TITLE="${QUEST_BOARD_TITLE:-Quest Board}"

if [[ ! -f "$REG" ]]; then
  echo "❌ Registry not found: $REG"
  echo "   Run 'bash $SKILL_DIR/src/init.sh' first."
  exit 1
fi

if [[ ! -f "$TEMPLATE" ]]; then
  echo "❌ Template not found: $TEMPLATE"
  exit 1
fi

# Read registry data
DATA=$(cat "$REG")

# Read template and perform substitutions
# 1. Replace __TITLE__ with the configured title
# 2. Replace __REGISTRY_DATA__ with the JSON data
# 3. Replace __WORKSPACE__ with the workspace path

CONTENT=$(cat "$TEMPLATE")

# Use awk for safe multi-line substitution
CONTENT=$(echo "$CONTENT" | sed "s|__TITLE__|$TITLE|g")
CONTENT=$(echo "$CONTENT" | sed "s|__WORKSPACE__|$WS/|g")

# For __REGISTRY_DATA__, we need to handle multi-line JSON
# Write a temp file approach for safety
TMPFILE=$(mktemp)
trap 'rm -f "$TMPFILE"' EXIT

# Use awk to replace the placeholder with actual JSON data
awk -v data="$DATA" '{
  if (index($0, "__REGISTRY_DATA__") > 0) {
    sub(/__REGISTRY_DATA__/, "")
    print data
  } else {
    print
  }
}' <<< "$CONTENT" > "$TMPFILE"

cp "$TMPFILE" "$OUT"

echo "✅ Built: $OUT"
echo "   Title: $TITLE"
echo "   Registry: $REG"
```

### src/init.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Quest Board — Init Script
# Scans the workspace and generates a skeleton quest-board-registry.json

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Walk up to find the workspace root (where claw.json or AGENTS.md lives)
WS="${QUEST_BOARD_WORKSPACE:-$(cd "$SKILL_DIR/../.." && pwd)}"
REG="$WS/quest-board-registry.json"

if [[ -f "$REG" ]]; then
  echo "⚠️  $REG already exists. Remove it first if you want to regenerate."
  exit 1
fi

echo "🔍 Scanning workspace: $WS"

# Collect top-level directories that contain .md files as candidate projects
declare -A projects
index=0

for dir in "$WS"/*/; do
  [[ -d "$dir" ]] || continue
  dirname="$(basename "$dir")"

  # Skip hidden dirs, node_modules, skills dir itself
  [[ "$dirname" == .* ]] && continue
  [[ "$dirname" == "node_modules" ]] && continue
  [[ "$dirname" == "skills" ]] && continue

  # Check if directory has any .md files
  md_count=$(find "$dir" -maxdepth 2 -name '*.md' 2>/dev/null | wc -l)
  [[ "$md_count" -eq 0 ]] && continue

  # Collect up to 5 .md files as representative files
  files=()
  while IFS= read -r f; do
    rel="${f#"$WS/"}"
    files+=("\"$rel\"")
  done < <(find "$dir" -maxdepth 2 -name '*.md' 2>/dev/null | head -5)

  files_json=$(IFS=,; echo "${files[*]}")

  # Sanitize dirname for use as JSON key
  key=$(echo "$dirname" | tr '[:upper:]' '[:lower:]' | tr ' ' '-' | tr -cd 'a-z0-9-')

  projects[$key]="{
      \"name\": \"$dirname\",
      \"status\": \"active\",
      \"priority\": \"\",
      \"progress\": 0,
      \"desc\": \"Auto-discovered from $dirname/ ($md_count md files)\",
      \"files\": [$files_json]
    }"

  index=$((index + 1))
done

# Also pick up top-level .md files as a misc project
top_md=()
while IFS= read -r f; do
  rel="${f#"$WS/"}"
  top_md+=("\"$rel\"")
done < <(find "$WS" -maxdepth 1 -name '*.md' ! -name 'AGENTS.md' ! -name 'SOUL.md' ! -name 'USER.md' ! -name 'MEMORY.md' ! -name 'TOOLS.md' ! -name 'HEARTBEAT.md' 2>/dev/null | head -10)

if [[ ${#top_md[@]} -gt 0 ]]; then
  top_files_json=$(IFS=,; echo "${top_md[*]}")
  projects["misc-notes"]="{
      \"name\": \"Miscellaneous Notes\",
      \"status\": \"active\",
      \"priority\": \"\",
      \"progress\": 0,
      \"desc\": \"Top-level markdown files not in any project folder\",
      \"files\": [$top_files_json]
    }"
fi

# Build the JSON
{
  echo '{'
  echo '  "_meta": {'
  echo "    \"version\": 1,"
  echo "    \"description\": \"Quest Board project registry\","
  echo "    \"lastUpdated\": \"$(date -u +%Y-%m-%dT%H:%M:%SZ)\","
  echo "    \"workspace\": \"$WS/\""
  echo '  },'
  echo '  "projects": {'

  first=true
  for key in "${!projects[@]}"; do
    if $first; then first=false; else echo ','; fi
    printf '    "%s": %s' "$key" "${projects[$key]}"
  done

  echo ''
  echo '  },'
  echo '  "research": {},'
  echo '  "infra": {}'
  echo '}'
} > "$REG"

count="${#projects[@]}"
echo "✅ Generated $REG with $count project(s)."
echo "   Review and refine the entries — this is just a skeleton."
```

### src/template.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
:root{--bg:#0a0a0b;--sf:#131316;--sf2:#1a1a1f;--bd:#1e1e24;--bdh:#2e2e38;--tx:#e4e4e7;--dm:#a1a1aa;--mt:#52525b;--ac:#6366f1;--red:#ef4444;--yel:#eab308;--grn:#22c55e;--blu:#3b82f6;--pur:#a855f7}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:var(--bg);color:var(--tx);line-height:1.5}
.app{max-width:900px;margin:0 auto;padding:20px}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:20px}
.logo{font-size:1.3em;font-weight:800;letter-spacing:-0.03em}
.logo span{background:linear-gradient(135deg,var(--ac),var(--pur));-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.clock{font-size:11px;color:var(--mt);font-variant-numeric:tabular-nums}
.kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:18px}
@media(max-width:640px){.kpi{grid-template-columns:repeat(2,1fr)}}
.k{background:var(--sf);border:1px solid var(--bd);border-radius:10px;padding:12px 10px;text-align:center;position:relative;overflow:hidden}
.k::after{content:'';position:absolute;bottom:0;left:20%;right:20%;height:1px;border-radius:1px}
.k.kr::after{background:var(--red)}.k.ky::after{background:var(--yel)}.k.kg::after{background:var(--grn)}.k.kp::after{background:var(--pur)}
.kn{font-size:1.5em;font-weight:800}.kl{font-size:10px;color:var(--mt);margin-top:1px}
.search{width:100%;padding:9px 14px;background:var(--sf);border:1px solid var(--bd);border-radius:8px;color:var(--tx);font-size:13px;margin-bottom:14px;transition:border .2s}
.search:focus{outline:none;border-color:var(--ac)}
.sec{margin-bottom:22px}
.sec-h{display:flex;align-items:center;gap:8px;margin-bottom:8px;padding-bottom:5px;border-bottom:1px solid var(--bd)}
.sec-t{font-size:12px;font-weight:700;color:var(--dm);text-transform:uppercase;letter-spacing:0.05em}
.sec-c{font-size:10px;color:var(--mt);background:var(--sf2);padding:1px 6px;border-radius:4px}
.q{background:var(--sf);border:1px solid var(--bd);border-radius:8px;margin-bottom:5px;overflow:hidden;transition:border .15s;cursor:pointer}
.q:hover{border-color:var(--bdh)}
.qb{width:3px;float:left;min-height:100%}
.qbr{background:var(--red)}.qby{background:var(--yel)}.qbg{background:var(--grn)}.qbm{background:var(--mt)}.qbb{background:var(--blu)}.qbp{background:var(--pur)}
.qi{margin-left:3px;padding:10px 12px}
.qh{display:flex;justify-content:space-between;align-items:center}
.qt{font-size:13px;font-weight:600}
.qr{display:flex;gap:5px;align-items:center}
.bg{padding:1px 6px;border-radius:3px;font-size:10px;font-weight:700}
.bgd{background:rgba(239,68,68,.12);color:var(--red)}
.bga{background:rgba(234,179,8,.1);color:var(--yel)}
.bgc{background:rgba(34,197,94,.1);color:var(--grn)}
.bgp{background:rgba(113,113,122,.1);color:var(--mt)}
.bgi{background:rgba(99,102,241,.1);color:var(--ac)}
.bgr{background:rgba(168,85,247,.1);color:var(--pur)}
.pri{font-size:9px;font-weight:800;color:var(--mt);background:rgba(255,255,255,.05);padding:1px 4px;border-radius:2px}
.qd{display:none;padding-top:8px;margin-top:8px;border-top:1px solid var(--bd)}
.q.open .qd{display:block}
.desc{font-size:12px;color:var(--dm);line-height:1.6;margin-bottom:6px}
.dl{font-size:11px;color:var(--red);font-weight:600;margin-bottom:4px}
.prog{height:3px;background:var(--sf2);border-radius:2px;margin:6px 0;overflow:hidden}
.prog-f{height:100%;border-radius:2px;background:linear-gradient(90deg,var(--ac),var(--pur))}
.prog-l{font-size:10px;color:var(--mt);text-align:right}
.fs{display:flex;flex-wrap:wrap;gap:4px;margin-top:8px}
.fgrp{display:inline-flex;align-items:center;gap:0;border-radius:4px;overflow:hidden;border:1px solid rgba(99,102,241,.15)}
.fl{display:inline-flex;align-items:center;gap:3px;background:rgba(99,102,241,.06);padding:3px 8px;font-size:10px;color:var(--ac);font-family:'SF Mono',Consolas,monospace;cursor:pointer;border:none;transition:background .15s}
.fl:hover{background:rgba(99,102,241,.15)}
.fbtn{display:inline-flex;align-items:center;padding:3px 6px;font-size:10px;cursor:pointer;border:none;border-left:1px solid rgba(99,102,241,.15);transition:background .15s}
.fbtn-copy{background:rgba(99,102,241,.04);color:var(--ac)}
.fbtn-copy:hover{background:rgba(99,102,241,.2)}
.fbtn-dir{background:rgba(168,85,247,.04);color:var(--pur)}
.fbtn-dir:hover{background:rgba(168,85,247,.2)}
.toast{position:fixed;bottom:16px;left:50%;transform:translateX(-50%) translateY(10px);background:var(--ac);color:#fff;padding:5px 14px;border-radius:6px;font-size:11px;opacity:0;transition:all .25s;pointer-events:none;z-index:99}
.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
.empty{text-align:center;color:var(--mt);font-size:12px;padding:40px 0}
</style>
</head>
<body>
<div class="app">
<div class="top">
  <div class="logo">📋 <span>__TITLE__</span></div>
  <div class="clock" id="clock"></div>
</div>
<div class="kpi">
  <div class="k kr"><div class="kn" id="kd">-</div><div class="kl">Decision</div></div>
  <div class="k ky"><div class="kn" id="ka">-</div><div class="kl">Active</div></div>
  <div class="k kg"><div class="kn" id="kc">-</div><div class="kl">Completed</div></div>
  <div class="k kp"><div class="kn" id="kp">-</div><div class="kl">Paused</div></div>
</div>
<input class="search" type="text" placeholder="🔍 Search projects, files, keywords..." id="search" aria-label="Search projects">
<div id="content"></div>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>
const WS='__WORKSPACE__';
const REG=__REGISTRY_DATA__;

const toast=document.getElementById('toast');
const searchEl=document.getElementById('search');

function showToast(msg){
  toast.textContent=msg;
  toast.classList.add('show');
  setTimeout(()=>toast.classList.remove('show'),1400);
}

function copyPath(f,e){
  e.stopPropagation();
  navigator.clipboard.writeText(WS+f).then(()=>showToast('📋 Copied: '+f));
}

function openDir(f,e){
  e.stopPropagation();
  const full=WS+f;
  const dir=full.substring(0,full.lastIndexOf('/')+1);
  window.open('file://'+dir,'_blank');
  showToast('📂 Opening: '+dir.split('/').slice(-2).join('/'));
}

function fileButtons(f){
  const short=f.split('/').pop();
  return '<div class="fgrp">'
    +'<button class="fl" onclick="copyPath(\''+f+'\',event)" title="'+f+'">📄 '+short+'</button>'
    +'<button class="fbtn fbtn-copy" onclick="copyPath(\''+f+'\',event)" title="Copy full path">📋</button>'
    +'<button class="fbtn fbtn-dir" onclick="openDir(\''+f+'\',event)" title="Open containing folder">📂</button>'
    +'</div>';
}

const secs=[
  {id:'decision',icon:'🎯',title:'Main Quests',filter:p=>p.status==='decision',bar:'qbr',bg:'bgd',label:'Decision'},
  {id:'active',icon:'📋',title:'Side Quests',filter:p=>p.status==='active',bar:'qby',bg:'bga',label:'Active'},
  {id:'done',icon:'✅',title:'Completed',filter:p=>p.status==='done',bar:'qbg',bg:'bgc',label:'Done'},
  {id:'paused',icon:'💤',title:'Icebox',filter:p=>p.status==='paused',bar:'qbm',bg:'bgp',label:'Paused'},
];

function matchesQuery(p, q) {
  if (!q) return true;
  const haystack = (p.name+' '+p.desc+' '+(p.files||[]).join(' ')+' '+p.key).toLowerCase();
  return haystack.includes(q);
}

function render(){
  const projects=Object.entries(REG.projects||{}).map(([k,v])=>({...v,key:k}));
  const q=searchEl.value.toLowerCase();

  // KPI counts
  const counts={decision:0,active:0,done:0,paused:0};
  projects.forEach(p=>{if(counts[p.status]!==undefined)counts[p.status]++});
  document.getElementById('kd').textContent=counts.decision;
  document.getElementById('ka').textContent=counts.active;
  document.getElementById('kc').textContent=counts.done;
  document.getElementById('kp').textContent=counts.paused;

  const ct=document.getElementById('content');
  ct.innerHTML='';

  // Project sections
  secs.forEach(s=>{
    const items=projects.filter(s.filter).filter(p=>matchesQuery(p,q));
    if(!items.length)return;

    const div=document.createElement('div');
    div.className='sec';
    div.innerHTML='<div class="sec-h"><span>'+s.icon+'</span><span class="sec-t">'+s.title+'</span><span class="sec-c">'+items.length+'</span></div>';

    items.forEach(p=>{
      const el=document.createElement('div');
      el.className='q';
      const hp=p.progress!==undefined && p.progress!==null;
      el.innerHTML='<div class="qb '+s.bar+'"></div><div class="qi">'
        +'<div class="qh"><span class="qt">'+p.name+'</span>'
        +'<div class="qr">'+(p.priority?'<span class="pri">'+p.priority+'</span>':'')
        +'<span class="bg '+s.bg+'">'+s.label+'</span></div></div>'
        +'<div class="qd">'
        +(p.deadline?'<div class="dl">⏰ '+p.deadline+'</div>':'')
        +(hp?'<div class="prog"><div class="prog-f" style="width:'+p.progress+'%"></div></div><div class="prog-l">'+p.progress+'%</div>':'')
        +'<div class="desc">'+(p.desc||'')+'</div>'
        +((p.files||[]).length?'<div class="fs">'+p.files.map(f=>fileButtons(f)).join('')+'</div>':'')
        +'</div></div>';
      el.onclick=()=>el.classList.toggle('open');
      div.appendChild(el);
    });
    ct.appendChild(div);
  });

  // Infrastructure section
  if(REG.infra && Object.keys(REG.infra).length && !q){
    const div=document.createElement('div');
    div.className='sec';
    const items=Object.values(REG.infra);
    div.innerHTML='<div class="sec-h"><span>🔧</span><span class="sec-t">Infrastructure</span><span class="sec-c">'+items.length+'</span></div>';
    items.forEach(i=>{
      const el=document.createElement('div');
      el.className='q';
      el.innerHTML='<div class="qb qbb"></div><div class="qi">'
        +'<div class="qh"><span class="qt">'+i.name+'</span><span class="bg bgi">'+(i.status||'')+'</span></div>'
        +'<div class="qd"><div class="desc">'+i.desc+'</div></div></div>';
      el.onclick=()=>el.classList.toggle('open');
      div.appendChild(el);
    });
    ct.appendChild(div);
  }

  // Research section
  if(REG.research && Object.keys(REG.research).length && !q){
    const div=document.createElement('div');
    div.className='sec';
    const items=Object.values(REG.research);
    div.innerHTML='<div class="sec-h"><span>📊</span><span class="sec-t">Research</span><span class="sec-c">'+items.length+'</span></div>';
    items.forEach(r=>{
      const el=document.createElement('div');
      el.className='q';
      el.innerHTML='<div class="qb qbp"></div><div class="qi">'
        +'<div class="qh"><span class="qt">'+r.name+'</span><span class="bg bgr">'+(r.date||'')+'</span></div>'
        +'<div class="qd"><div class="desc">'+r.desc+'</div>'
        +(r.file?'<div class="fs">'+fileButtons(r.file)+'</div>':'')
        +'</div></div>';
      el.onclick=()=>el.classList.toggle('open');
      div.appendChild(el);
    });
    ct.appendChild(div);
  }

  // Empty state
  if(!ct.children.length){
    ct.innerHTML='<div class="empty">No projects found.</div>';
  }
}

searchEl.addEventListener('input',render);

function tick(){
  document.getElementById('clock').textContent=new Date().toLocaleString('en-US',{
    month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hour12:false
  });
}
setInterval(tick,1000);
tick();
render();
</script>
</body>
</html>
```

