# Docs Feeder

Auto-fetch project documentation and feed it to your AI agent for debugging and learning.

## Triggers

- `docs feed <project>`
- `fetch docs <URL>`

## How It Works

1. **Registry Lookup** — 50+ built-in projects (React, Next.js, Hono, Prisma, Anthropic, etc.)
2. **Fetch Priority:**
   - `/llms-full.txt` → Full LLM-friendly docs
   - `/llms.txt` → Compact version  
   - GitHub README → Fallback
3. **Smart Discovery** — Unknown projects try common patterns (`docs.xxx.com`, `xxx.dev`)
4. **Size Warning** — Alerts when docs exceed 500KB

## Usage

```bash
# By project name (auto-lookup)
node fetch-docs.js nextjs

# By URL (direct fetch)
node fetch-docs.js https://docs.anthropic.com

# Raw content only (no metadata header)
node fetch-docs.js react --raw

# Save to file
node fetch-docs.js prisma --save

# List all supported projects
node fetch-docs.js --list
```

## Built-in Registry

50+ projects including: React, Next.js, Vue, Svelte, Astro, Hono, Express, Fastify, NestJS, Prisma, Drizzle, tRPC, Zod, Tailwind CSS, shadcn/ui, TypeScript, Vite, Bun, Deno, Playwright, Vitest, Supabase, Stripe, Clerk, Anthropic, OpenAI, LangChain, Docker, Kubernetes, Terraform, Rust, Go, Python, FastAPI, Django, and more.

Edit `docs-registry.json` to add your own projects.

## Registry Format

```json
{
  "myproject": {
    "url": "https://myproject.dev",
    "llms": "/llms-full.txt",
    "github": "org/repo",
    "local": "/path/to/local/docs"
  }
}
```

## Workflow

Fetch docs, then describe your problem:

```
→ node fetch-docs.js nextjs
→ [docs loaded into context]

"I'm getting a hydration mismatch error with App Router..."
→ [AI gives solution based on complete documentation]
```

## Why This Works

Most modern doc sites ship `/llms.txt` or `/llms-full.txt` — a single file with the entire knowledge base formatted for LLMs. Instead of searching + reading + understanding docs manually, dump the whole thing into context and let the AI cross-reference.

## Requirements

- Node.js (no external dependencies)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zerone0x",
  "slug": "docs-feeder",
  "displayName": "Docs Feeder",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771513364588,
    "commit": "https://github.com/openclaw/skills/commit/6f40f2b94faab22a78bd88d1cb70ab5ed1247a57"
  },
  "history": []
}
```

### docs-registry.json

```json
{
  "_comment": "项目名 → 文档配置",
  
  "nextjs": {
    "url": "https://nextjs.org",
    "llms": "/llms-full.txt",
    "github": "vercel/next.js"
  },
  "react": {
    "url": "https://react.dev",
    "llms": "/llms-full.txt",
    "github": "facebook/react"
  },
  "vue": {
    "url": "https://vuejs.org",
    "llms": "/llms.txt",
    "github": "vuejs/core"
  },
  "svelte": {
    "url": "https://svelte.dev",
    "llms": "/llms-full.txt",
    "github": "sveltejs/svelte"
  },
  "tailwindcss": {
    "url": "https://tailwindcss.com",
    "llms": "/llms-full.txt",
    "github": "tailwindlabs/tailwindcss"
  },
  "typescript": {
    "url": "https://www.typescriptlang.org",
    "docs": "/docs/handbook/intro.html",
    "github": "microsoft/TypeScript"
  },
  "prisma": {
    "url": "https://www.prisma.io",
    "llms": "/docs/llms-full.txt",
    "github": "prisma/prisma"
  },
  "drizzle": {
    "url": "https://orm.drizzle.team",
    "llms": "/llms.txt",
    "github": "drizzle-team/drizzle-orm"
  },
  "trpc": {
    "url": "https://trpc.io",
    "llms": "/llms.txt",
    "github": "trpc/trpc"
  },
  "zod": {
    "url": "https://zod.dev",
    "github": "colinhacks/zod"
  },
  "hono": {
    "url": "https://hono.dev",
    "llms": "/llms-full.txt",
    "github": "honojs/hono"
  },
  "astro": {
    "url": "https://docs.astro.build",
    "llms": "/llms-full.txt",
    "github": "withastro/astro"
  },
  "vite": {
    "url": "https://vite.dev",
    "llms": "/llms-full.txt",
    "github": "vitejs/vite"
  },
  "esbuild": {
    "url": "https://esbuild.github.io",
    "github": "evanw/esbuild"
  },
  "bun": {
    "url": "https://bun.sh",
    "llms": "/llms-full.txt",
    "github": "oven-sh/bun"
  },
  "deno": {
    "url": "https://docs.deno.com",
    "llms": "/llms-full.txt",
    "github": "denoland/deno"
  },
  "cloudflare-workers": {
    "url": "https://developers.cloudflare.com/workers",
    "llms": "/llms.txt",
    "github": "cloudflare/workers-sdk"
  },
  "anthropic": {
    "url": "https://docs.anthropic.com",
    "llms": "/llms-full.txt"
  },
  "openai": {
    "url": "https://platform.openai.com/docs",
    "github": "openai/openai-python"
  },
  "langchain": {
    "url": "https://python.langchain.com",
    "llms": "/llms.txt",
    "github": "langchain-ai/langchain"
  },
  "llamaindex": {
    "url": "https://docs.llamaindex.ai",
    "github": "run-llama/llama_index"
  },
  "supabase": {
    "url": "https://supabase.com/docs",
    "llms": "/llms-full.txt",
    "github": "supabase/supabase"
  },
  "clerk": {
    "url": "https://clerk.com/docs",
    "llms": "/llms.txt",
    "github": "clerk/clerk-js"
  },
  "stripe": {
    "url": "https://docs.stripe.com",
    "llms": "/llms.txt"
  },
  "shadcn": {
    "url": "https://ui.shadcn.com",
    "llms": "/llms-full.txt",
    "github": "shadcn-ui/ui"
  },
  "radix": {
    "url": "https://www.radix-ui.com",
    "github": "radix-ui/primitives"
  },
  "framer-motion": {
    "url": "https://www.framer.com/motion",
    "github": "framer/motion"
  },
  "tanstack-query": {
    "url": "https://tanstack.com/query/latest",
    "llms": "/llms.txt",
    "github": "TanStack/query"
  },
  "tanstack-router": {
    "url": "https://tanstack.com/router/latest",
    "llms": "/llms.txt",
    "github": "TanStack/router"
  },
  "remix": {
    "url": "https://remix.run/docs",
    "llms": "/llms.txt",
    "github": "remix-run/remix"
  },
  "solid": {
    "url": "https://www.solidjs.com",
    "llms": "/llms.txt",
    "github": "solidjs/solid"
  },
  "qwik": {
    "url": "https://qwik.dev",
    "llms": "/llms.txt",
    "github": "QwikDev/qwik"
  },
  "clawdbot": {
    "url": "https://docs.clawd.bot",
    "llms": "/llms-full.txt",
    "local": "/usr/lib/node_modules/clawdbot/docs"
  },
  "mintlify": {
    "url": "https://mintlify.com/docs",
    "llms": "/llms-full.txt",
    "github": "mintlify/mint"
  },
  "docusaurus": {
    "url": "https://docusaurus.io",
    "llms": "/llms.txt",
    "github": "facebook/docusaurus"
  },
  "nextra": {
    "url": "https://nextra.site",
    "github": "shuding/nextra"
  },
  "playwright": {
    "url": "https://playwright.dev",
    "llms": "/llms.txt",
    "github": "microsoft/playwright"
  },
  "puppeteer": {
    "url": "https://pptr.dev",
    "github": "puppeteer/puppeteer"
  },
  "vitest": {
    "url": "https://vitest.dev",
    "llms": "/llms.txt",
    "github": "vitest-dev/vitest"
  },
  "jest": {
    "url": "https://jestjs.io",
    "github": "jestjs/jest"
  },
  "docker": {
    "url": "https://docs.docker.com",
    "github": "docker/docs"
  },
  "kubernetes": {
    "url": "https://kubernetes.io/docs",
    "github": "kubernetes/kubernetes"
  },
  "terraform": {
    "url": "https://developer.hashicorp.com/terraform/docs",
    "github": "hashicorp/terraform"
  },
  "ansible": {
    "url": "https://docs.ansible.com",
    "github": "ansible/ansible"
  },
  "rust": {
    "url": "https://doc.rust-lang.org/book",
    "github": "rust-lang/rust"
  },
  "go": {
    "url": "https://go.dev/doc",
    "github": "golang/go"
  },
  "python": {
    "url": "https://docs.python.org/3",
    "github": "python/cpython"
  },
  "fastapi": {
    "url": "https://fastapi.tiangolo.com",
    "llms": "/llms-full.txt",
    "github": "tiangolo/fastapi"
  },
  "django": {
    "url": "https://docs.djangoproject.com",
    "github": "django/django"
  },
  "flask": {
    "url": "https://flask.palletsprojects.com",
    "github": "pallets/flask"
  },
  "express": {
    "url": "https://expressjs.com",
    "github": "expressjs/express"
  },
  "fastify": {
    "url": "https://fastify.dev",
    "llms": "/llms.txt",
    "github": "fastify/fastify"
  },
  "nestjs": {
    "url": "https://docs.nestjs.com",
    "llms": "/llms.txt",
    "github": "nestjs/nest"
  },
  "elysiajs": {
    "url": "https://elysiajs.com",
    "llms": "/llms.txt",
    "github": "elysiajs/elysia"
  }
}
```

### fetch-docs.js

```javascript
#!/usr/bin/env node
/**
 * fetch-docs.js - 抓取项目文档喂给 LLM
 * Usage: node fetch-docs.js <project|url> [options]
 */

const fs = require('fs');
const path = require('path');
const https = require('https');
const http = require('http');

const SCRIPT_DIR = __dirname;
const REGISTRY_PATH = path.join(SCRIPT_DIR, 'docs-registry.json');
const MAX_SIZE = 500_000; // 500KB warning

// Colors
const RED = '\x1b[31m';
const GREEN = '\x1b[32m';
const YELLOW = '\x1b[33m';
const BLUE = '\x1b[34m';
const NC = '\x1b[0m';

const log = (msg) => console.error(`${BLUE}[docs]${NC} ${msg}`);
const warn = (msg) => console.error(`${YELLOW}[warn]${NC} ${msg}`);
const error = (msg) => { console.error(`${RED}[error]${NC} ${msg}`); process.exit(1); };
const success = (msg) => console.error(`${GREEN}[ok]${NC} ${msg}`);

// Load registry
function loadRegistry() {
  try {
    return JSON.parse(fs.readFileSync(REGISTRY_PATH, 'utf8'));
  } catch (e) {
    return {};
  }
}

// HTTP fetch with redirects
function fetch(url, maxRedirects = 5) {
  return new Promise((resolve, reject) => {
    const client = url.startsWith('https') ? https : http;
    
    const req = client.get(url, { timeout: 30000 }, (res) => {
      // Handle redirects
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        if (maxRedirects <= 0) {
          reject(new Error('Too many redirects'));
          return;
        }
        const redirectUrl = new URL(res.headers.location, url).href;
        resolve(fetch(redirectUrl, maxRedirects - 1));
        return;
      }
      
      if (res.statusCode !== 200) {
        reject(new Error(`HTTP ${res.statusCode}`));
        return;
      }
      
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve(data));
    });
    
    req.on('error', reject);
    req.on('timeout', () => {
      req.destroy();
      reject(new Error('Timeout'));
    });
  });
}

// Try to fetch LLM-friendly docs
async function fetchLlmsTxt(baseUrl, llmsPath = '/llms-full.txt') {
  const paths = [llmsPath];
  if (llmsPath === '/llms-full.txt') {
    paths.push('/llms.txt');
  }
  
  for (const p of paths) {
    const url = baseUrl.replace(/\/$/, '') + p;
    log(`尝试 ${url}`);
    
    try {
      const content = await fetch(url);
      if (content && content.length > 100) {
        return { content, source: url };
      }
    } catch (e) {
      // Try next
    }
  }
  
  return null;
}

// Fetch GitHub README
async function fetchGitHubReadme(repo) {
  log(`Fallback: GitHub README (${repo})`);
  
  const branches = ['main', 'master'];
  for (const branch of branches) {
    const url = `https://raw.githubusercontent.com/${repo}/${branch}/README.md`;
    try {
      const content = await fetch(url);
      if (content) {
        return { content, source: `github:${repo}` };
      }
    } catch (e) {
      // Try next
    }
  }
  
  return null;
}

// Fetch local docs
function fetchLocal(localPath) {
  try {
    if (fs.statSync(localPath).isDirectory()) {
      log(`读取本地文档: ${localPath}`);
      const files = fs.readdirSync(localPath, { recursive: true })
        .filter(f => f.endsWith('.md'));
      
      let content = '';
      for (const file of files) {
        const fullPath = path.join(localPath, file);
        if (fs.statSync(fullPath).isFile()) {
          content += fs.readFileSync(fullPath, 'utf8') + '\n\n';
        }
      }
      return { content, source: `local:${localPath}` };
    } else if (fs.statSync(localPath).isFile()) {
      return { content: fs.readFileSync(localPath, 'utf8'), source: `local:${localPath}` };
    }
  } catch (e) {
    return null;
  }
}

// Format size
function formatSize(bytes) {
  if (bytes < 1024) return `${bytes}B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)}KB`;
  return `${(bytes / 1024 / 1024).toFixed(1)}MB`;
}

// Main fetch logic
async function fetchDocs(input, options = {}) {
  const registry = loadRegistry();
  let result = null;
  let projectName = input;
  
  // Check if input is URL
  if (input.match(/^https?:\/\//)) {
    projectName = input.replace(/^https?:\/\//, '').split('/')[0].replace(/^www\./, '').split('.')[0];
    result = await fetchLlmsTxt(input);
    if (!result) {
      error(`无法从 ${input} 抓取文档`);
    }
  } else {
    // Lookup in registry
    const config = registry[input];
    
    if (!config) {
      warn(`项目 '${input}' 不在 registry 中，尝试常见模式...`);
      
      const patterns = [
        `https://docs.${input}.com`,
        `https://${input}.dev`,
        `https://${input}.io`,
        `https://www.${input}.com/docs`
      ];
      
      for (const baseUrl of patterns) {
        result = await fetchLlmsTxt(baseUrl);
        if (result) break;
      }
      
      if (!result) {
        error(`找不到 '${input}' 的文档。使用 --list 查看支持的项目。`);
      }
    } else {
      // Try in order: local -> llms.txt -> github
      if (config.local) {
        result = fetchLocal(config.local);
      }
      
      if (!result && config.url) {
        result = await fetchLlmsTxt(config.url, config.llms || '/llms-full.txt');
      }
      
      if (!result && config.github) {
        result = await fetchGitHubReadme(config.github);
      }
      
      if (!result) {
        error(`无法抓取 '${input}' 的文档`);
      }
    }
  }
  
  const { content, source } = result;
  const size = Buffer.byteLength(content, 'utf8');
  
  if (size > MAX_SIZE) {
    warn(`文档较大 (${formatSize(size)})，可能需要裁剪`);
  }
  
  // Output
  if (options.raw) {
    console.log(content);
  } else {
    console.log(`# Documentation: ${projectName}

**Source:** ${source}
**Size:** ${formatSize(size)}
**Fetched:** ${new Date().toISOString()}

---

${content}`);
  }
  
  if (options.save) {
    const outfile = `/tmp/docs-${projectName.replace(/[^a-zA-Z0-9]/g, '-')}.md`;
    fs.writeFileSync(outfile, content);
    success(`已保存到 ${outfile}`);
  } else {
    success(`已抓取 ${projectName} 文档 (${formatSize(size)})`);
  }
}

// List all projects
function listProjects() {
  const registry = loadRegistry();
  console.log('支持的项目：\n');
  const projects = Object.keys(registry).filter(k => !k.startsWith('_')).sort();
  
  // Print in columns
  const cols = 4;
  const rows = Math.ceil(projects.length / cols);
  for (let r = 0; r < rows; r++) {
    let line = '';
    for (let c = 0; c < cols; c++) {
      const idx = c * rows + r;
      if (idx < projects.length) {
        line += projects[idx].padEnd(20);
      }
    }
    console.log(line);
  }
}

// Usage
function usage() {
  console.log(`Usage: node fetch-docs.js <project|url> [options]

Examples:
  node fetch-docs.js nextjs              # 按项目名抓取
  node fetch-docs.js https://hono.dev    # 按 URL 抓取
  node fetch-docs.js react --raw         # 只输出内容，不加元信息
  node fetch-docs.js --list              # 列出所有支持的项目

Options:
  --raw         只输出文档内容
  --save        保存到文件
  --list        列出支持的项目
  --help        显示帮助`);
}

// Main
async function main() {
  const args = process.argv.slice(2);
  const options = {};
  let input = '';
  
  for (const arg of args) {
    switch (arg) {
      case '--help':
      case '-h':
        usage();
        process.exit(0);
      case '--list':
      case '-l':
        listProjects();
        process.exit(0);
      case '--raw':
        options.raw = true;
        break;
      case '--save':
        options.save = true;
        break;
      default:
        if (!arg.startsWith('-')) {
          input = arg;
        }
    }
  }
  
  if (!input) {
    usage();
    process.exit(1);
  }
  
  await fetchDocs(input, options);
}

main().catch(e => error(e.message));
```

### fetch-docs.sh

```shell
#!/usr/bin/env bash
# fetch-docs.sh - 抓取项目文档喂给 LLM
# Usage: ./fetch-docs.sh <project|url> [version]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REGISTRY="$SCRIPT_DIR/docs-registry.json"
CACHE_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/docs-feeder"
MAX_SIZE=500000  # 500KB warning threshold

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log() { echo -e "${BLUE}[docs]${NC} $*" >&2; }
warn() { echo -e "${YELLOW}[warn]${NC} $*" >&2; }
error() { echo -e "${RED}[error]${NC} $*" >&2; exit 1; }
success() { echo -e "${GREEN}[ok]${NC} $*" >&2; }

usage() {
    cat <<EOF
Usage: $(basename "$0") <project|url> [options]

Examples:
  $(basename "$0") nextjs              # 按项目名抓取
  $(basename "$0") https://hono.dev    # 按 URL 抓取
  $(basename "$0") react --raw         # 只输出内容，不加元信息
  $(basename "$0") --list              # 列出所有支持的项目

Options:
  --raw         只输出文档内容
  --save        保存到文件而不是输出
  --list        列出支持的项目
  --refresh     忽略缓存重新抓取
  --help        显示帮助
EOF
}

# Check dependencies
check_deps() {
    for cmd in curl jq; do
        command -v "$cmd" &>/dev/null || error "需要安装 $cmd"
    done
}

# Get project config from registry
get_config() {
    local project="$1"
    jq -r --arg p "$project" '.[$p] // empty' "$REGISTRY"
}

# List all projects
list_projects() {
    echo "支持的项目："
    jq -r 'keys[]' "$REGISTRY" | sort | column
}

# Try to fetch LLM-friendly docs
fetch_llms_txt() {
    local base_url="$1"
    local llms_path="${2:-/llms-full.txt}"
    
    # Try llms-full.txt first
    local url="${base_url}${llms_path}"
    log "尝试 $url"
    
    local content
    if content=$(curl -sfL --max-time 30 "$url" 2>/dev/null); then
        if [[ -n "$content" && ${#content} -gt 100 ]]; then
            echo "$content"
            return 0
        fi
    fi
    
    # Try llms.txt
    if [[ "$llms_path" == "/llms-full.txt" ]]; then
        url="${base_url}/llms.txt"
        log "尝试 $url"
        if content=$(curl -sfL --max-time 30 "$url" 2>/dev/null); then
            if [[ -n "$content" && ${#content} -gt 100 ]]; then
                echo "$content"
                return 0
            fi
        fi
    fi
    
    return 1
}

# Fetch GitHub README as fallback
fetch_github_readme() {
    local repo="$1"
    local url="https://raw.githubusercontent.com/${repo}/main/README.md"
    
    log "Fallback: GitHub README ($repo)"
    
    local content
    if content=$(curl -sfL --max-time 30 "$url" 2>/dev/null); then
        echo "$content"
        return 0
    fi
    
    # Try master branch
    url="https://raw.githubusercontent.com/${repo}/master/README.md"
    if content=$(curl -sfL --max-time 30 "$url" 2>/dev/null); then
        echo "$content"
        return 0
    fi
    
    return 1
}

# Fetch local docs
fetch_local() {
    local path="$1"
    
    if [[ -d "$path" ]]; then
        log "读取本地文档: $path"
        find "$path" -name "*.md" -type f -exec cat {} \; 2>/dev/null
        return 0
    elif [[ -f "$path" ]]; then
        cat "$path"
        return 0
    fi
    
    return 1
}

# Main fetch logic
fetch_docs() {
    local input="$1"
    local raw="${2:-false}"
    local refresh="${3:-false}"
    
    local content=""
    local source=""
    local project_name=""
    
    # Check if input is URL
    if [[ "$input" =~ ^https?:// ]]; then
        project_name=$(echo "$input" | sed -E 's|https?://([^/]+).*|\1|' | sed 's/^www\.//' | sed 's/\..*$//')
        
        if content=$(fetch_llms_txt "$input"); then
            source="$input/llms*.txt"
        else
            error "无法从 $input 抓取文档"
        fi
    else
        # Lookup in registry
        project_name="$input"
        local config
        config=$(get_config "$input")
        
        if [[ -z "$config" ]]; then
            # Try common patterns
            warn "项目 '$input' 不在 registry 中，尝试常见模式..."
            
            local base_url="https://docs.${input}.com"
            if content=$(fetch_llms_txt "$base_url"); then
                source="$base_url (guessed)"
            else
                base_url="https://${input}.dev"
                if content=$(fetch_llms_txt "$base_url"); then
                    source="$base_url (guessed)"
                else
                    error "找不到 '$input' 的文档。使用 --list 查看支持的项目。"
                fi
            fi
        else
            local base_url llms_path github_repo local_path
            base_url=$(echo "$config" | jq -r '.url // empty')
            llms_path=$(echo "$config" | jq -r '.llms // "/llms-full.txt"')
            github_repo=$(echo "$config" | jq -r '.github // empty')
            local_path=$(echo "$config" | jq -r '.local // empty')
            
            # Try local first
            if [[ -n "$local_path" ]] && content=$(fetch_local "$local_path"); then
                source="local: $local_path"
            # Then try llms.txt
            elif [[ -n "$base_url" ]] && content=$(fetch_llms_txt "$base_url" "$llms_path"); then
                source="$base_url$llms_path"
            # Finally try GitHub
            elif [[ -n "$github_repo" ]] && content=$(fetch_github_readme "$github_repo"); then
                source="github: $github_repo"
            else
                error "无法抓取 '$input' 的文档"
            fi
        fi
    fi
    
    # Check size
    local size=${#content}
    if [[ $size -gt $MAX_SIZE ]]; then
        warn "文档较大 ($(numfmt --to=iec $size))，可能需要裁剪"
    fi
    
    # Output
    if [[ "$raw" == "true" ]]; then
        echo "$content"
    else
        cat <<EOF
# Documentation: $project_name

**Source:** $source
**Size:** $(numfmt --to=iec $size)
**Fetched:** $(date -Iseconds)

---

$content
EOF
    fi
    
    success "已抓取 $project_name 文档 ($(numfmt --to=iec $size))"
}

# Parse arguments
main() {
    check_deps
    
    local input=""
    local raw=false
    local save=false
    local refresh=false
    
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --help|-h)
                usage
                exit 0
                ;;
            --list|-l)
                list_projects
                exit 0
                ;;
            --raw)
                raw=true
                shift
                ;;
            --save)
                save=true
                shift
                ;;
            --refresh)
                refresh=true
                shift
                ;;
            -*)
                error "未知选项: $1"
                ;;
            *)
                input="$1"
                shift
                ;;
        esac
    done
    
    [[ -z "$input" ]] && { usage; exit 1; }
    
    if [[ "$save" == "true" ]]; then
        local outfile="/tmp/docs-${input//[^a-zA-Z0-9]/-}.md"
        fetch_docs "$input" "$raw" "$refresh" > "$outfile"
        success "已保存到 $outfile"
    else
        fetch_docs "$input" "$raw" "$refresh"
    fi
}

main "$@"
```

