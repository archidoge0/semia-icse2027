---
name: ai-labs-builder
description: AI Labs Builder - Create modern websites, AI applications, dashboards, and automated workflows. Unified system for building production-ready projects with Next.js, TypeScript, Tailwind, shadcn/ui, and MCP integration. Use when creating new projects, building AI features, designing dashboards, or automating workflows. Triggers include "create website", "build ai app", "make dashboard", "setup workflow", or any project creation requests.
version: "1.0.0"
user-invocable: true
triggers:
  - ai labs
  - create website
  - build ai app
  - make dashboard
  - setup workflow
  - create project
  - build application
  - ai agent
  - chat interface
  - dashboard
  - automation
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - Node
metadata:
  clawdbot:
    emoji: "🚀"
    config:
      stateDirs: [".ailabs"]
---

# AI Labs Builder

Unified system for creating modern websites, AI applications, dashboards, and workflows.

## Quick Start

```bash
# Create a website
ailabs create website my-portfolio --type portfolio

# Create an AI app
ailabs create ai-app my-chatbot --type chat

# Create a dashboard
ailabs create dashboard my-analytics --type analytics

# Create a workflow
ailabs create workflow my-automation --template automation

# Deploy
ailabs deploy my-project --platform vercel
```

## Commands

### Website Creation

```bash
ailabs create website <name> [options]

Options:
  --type <type>      portfolio | saas | blog | ecommerce
  --style <style>    modern | glassmorphism | brutalism | minimal
  --components       Include shadcn/ui components
  --animations       Include Framer Motion animations
  --seo              Include SEO optimization
```

### AI Application

```bash
ailabs create ai-app <name> [options]

Options:
  --type <type>      chat | agent | rag | multimodal
  --provider         openai | claude | gemini | local
  --streaming        Enable streaming responses
  --memory           Enable conversation memory
  --tools            Enable tool calling
```

### Dashboard

```bash
ailabs create dashboard <name> [options]

Options:
  --type <type>      analytics | admin | personal | monitoring
  --widgets          Include widget system
  --realtime         Enable real-time updates
  --charts           Include chart components
```

### Workflow

```bash
ailabs create workflow <name> [options]

Options:
  --template         automation | integration | pipeline
  --mcp              Include MCP server setup
  --schedule         Add cron scheduling
  --webhook          Add webhook triggers
```

## Project Types

### 1. Websites

**Portfolio**
- Hero section with animations
- Projects showcase
- Skills/Experience timeline
- Contact form
- Blog integration

**SaaS Landing**
- Feature highlights
- Pricing tables
- Testimonials
- CTA sections
- FAQ accordion

**Blog**
- MDX support
- Tag/categories
- Search functionality
- RSS feed
- Newsletter signup

### 2. AI Applications

**Chat Interface**
- Message history
- Streaming responses
- Code syntax highlighting
- File attachments
- Voice input/output

**AI Agent**
- Autonomous task execution
- Tool calling
- Memory management
- Multi-step reasoning
- Human-in-the-loop

**RAG System**
- Document ingestion
- Vector database
- Semantic search
- Source citations
- Context management

### 3. Dashboards

**Analytics**
- KPI cards
- Charts (line, bar, pie)
- Date range picker
- Export functionality
- Real-time updates

**Admin Panel**
- User management
- Role-based access
- CRUD operations
- Audit logs
- Settings panel

**Personal Dashboard**
- Weather widget
- Calendar integration
- Task management
- Notes/quick capture
- Bookmarks

### 4. Workflows

**Automation**
- Scheduled tasks
- Email notifications
- Data processing
- Report generation

**Integration**
- API connections
- Webhook handling
- Data sync
- Event triggers

**Pipeline**
- CI/CD automation
- Testing workflows
- Deployment pipelines
- Quality checks

## Design System

### Colors

```css
/* Modern */
--primary: #6366f1;
--secondary: #8b5cf6;
--accent: #ec4899;

/* Glassmorphism */
--glass-bg: rgba(255, 255, 255, 0.05);
--glass-border: rgba(255, 255, 255, 0.1);
--glass-blur: blur(20px);

/* Brutalism */
--brutal-black: #000;
--brutal-white: #fff;
--brutal-accent: #ff00ff;
```

### Typography

- **Headings**: Inter, Geist, or JetBrains Mono
- **Body**: Inter or system-ui
- **Code**: JetBrains Mono or Fira Code

### Components

All projects include:
- Button variants (primary, secondary, ghost, outline)
- Cards (default, hover, glass)
- Forms (input, textarea, select, checkbox, radio)
- Navigation (header, sidebar, breadcrumbs)
- Feedback (toast, alert, modal, tooltip)
- Data (table, pagination, tabs)

## AI Integration

### OpenAI

```typescript
import { OpenAI } from 'openai';

const openai = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY,
});

// Streaming chat
const stream = await openai.chat.completions.create({
  model: 'gpt-4',
  messages: [{ role: 'user', content: prompt }],
  stream: true,
});
```

### Claude

```typescript
import Anthropic from '@anthropic-ai/sdk';

const anthropic = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY,
});

const message = await anthropic.messages.create({
  model: 'claude-3-opus-20240229',
  max_tokens: 1024,
  messages: [{ role: 'user', content: prompt }],
});
```

### Vector Database (Pinecone/Memory)

```typescript
import { Pinecone } from '@pinecone-database/pinecone';

const pc = new Pinecone({
  apiKey: process.env.PINECONE_API_KEY,
});

// Store embeddings
await index.upsert([{
  id: '1',
  values: embedding,
  metadata: { text: content }
}]);
```

## Deployment

### Vercel (Recommended)

```bash
ailabs deploy my-project --platform vercel
```

Features:
- Automatic Git integration
- Preview deployments
- Edge functions
- Analytics

### Netlify

```bash
ailabs deploy my-project --platform netlify
```

Features:
- Git-based deployment
- Branch previews
- Form handling
- Edge functions

### GitHub Pages

```bash
ailabs deploy my-project --platform github
```

Features:
- Free hosting
- Custom domains
- Jekyll support
- Actions integration

## Best Practices

### Performance
- Use Next.js Image component
- Implement lazy loading
- Optimize fonts with next/font
- Use React Server Components

### SEO
- Meta tags with next/head
- Sitemap generation
- robots.txt
- Structured data

### Security
- Environment variables
- Input validation
- CSRF protection
- Content Security Policy

### Accessibility
- ARIA labels
- Keyboard navigation
- Color contrast
- Screen reader support

## Examples

### Create a Portfolio

```bash
ailabs create website portfolio \
  --type portfolio \
  --style glassmorphism \
  --components \
  --animations \
  --seo
```

### Create an AI Chatbot

```bash
ailabs create ai-app chatbot \
  --type chat \
  --provider openai \
  --streaming \
  --memory
```

### Create an Analytics Dashboard

```bash
ailabs create dashboard analytics \
  --type analytics \
  --widgets \
  --realtime \
  --charts
```

### Create an Automation Workflow

```bash
ailabs create workflow daily-report \
  --template automation \
  --mcp \
  --schedule "0 9 * * *"
```

## Integration with Other Skills

- **mcp-workflow**: For advanced workflow automation
- **gcc-context**: For version controlling project context
- **agent-reflect**: For continuous improvement

## Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [shadcn/ui](https://ui.shadcn.com)
- [OpenAI API](https://platform.openai.com/docs)
- [MCP Specification](https://modelcontextprotocol.io/)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "slemo54",
  "slug": "ai-labs-builder",
  "displayName": "AI Labs Builder",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771579280483,
    "commit": "https://github.com/openclaw/skills/commit/b9c16b18715b7508301a40d8ada7120dd5855058"
  },
  "history": []
}
```

### assets/css/brutalism.css

```css
/* Brutalism Design System */

:root {
  --brutal-black: #000000;
  --brutal-white: #ffffff;
  --brutal-accent: #ff00ff;
  --brutal-yellow: #ffff00;
  --brutal-cyan: #00ffff;
  --brutal-red: #ff0000;
  
  --border-width: 3px;
  --shadow-offset: 4px;
}

* {
  box-sizing: border-box;
}

body {
  background: var(--brutal-white);
  color: var(--brutal-black);
  font-family: 'JetBrains Mono', 'Courier New', monospace;
}

/* Brutal Card */
.brutal {
  background: var(--brutal-white);
  border: var(--border-width) solid var(--brutal-black);
  box-shadow: var(--shadow-offset) var(--shadow-offset) 0 var(--brutal-black);
  transition: all 0.1s ease;
}

.brutal:hover {
  transform: translate(-2px, -2px);
  box-shadow: calc(var(--shadow-offset) + 2px) calc(var(--shadow-offset) + 2px) 0 var(--brutal-black);
}

.brutal:active {
  transform: translate(var(--shadow-offset), var(--shadow-offset));
  box-shadow: 0 0 0 var(--brutal-black);
}

/* Brutal Button */
.brutal-btn {
  background: var(--brutal-accent);
  border: var(--border-width) solid var(--brutal-black);
  box-shadow: var(--shadow-offset) var(--shadow-offset) 0 var(--brutal-black);
  color: var(--brutal-black);
  padding: 12px 24px;
  font-weight: 800;
  font-family: inherit;
  cursor: pointer;
  text-transform: uppercase;
  letter-spacing: 1px;
  transition: all 0.1s ease;
}

.brutal-btn:hover {
  transform: translate(-2px, -2px);
  box-shadow: calc(var(--shadow-offset) + 2px) calc(var(--shadow-offset) + 2px) 0 var(--brutal-black);
}

.brutal-btn:active {
  transform: translate(var(--shadow-offset), var(--shadow-offset));
  box-shadow: 0 0 0 var(--brutal-black);
}

/* Brutal Input */
.brutal-input {
  background: var(--brutal-white);
  border: var(--border-width) solid var(--brutal-black);
  padding: 12px 16px;
  font-family: inherit;
  width: 100%;
}

.brutal-input:focus {
  outline: none;
  background: var(--brutal-yellow);
}

/* Brutal Variants */
.brutal-yellow {
  background: var(--brutal-yellow);
}

.brutal-cyan {
  background: var(--brutal-cyan);
}

.brutal-red {
  background: var(--brutal-red);
  color: var(--brutal-white);
}

/* Marquee */
.brutal-marquee {
  background: var(--brutal-black);
  color: var(--brutal-white);
  padding: 8px 0;
  overflow: hidden;
  white-space: nowrap;
}

.brutal-marquee span {
  display: inline-block;
  animation: marquee 20s linear infinite;
}

@keyframes marquee {
  0% { transform: translateX(100vw); }
  100% { transform: translateX(-100%); }
}

/* Grid Pattern Background */
.brutal-bg {
  background-color: var(--brutal-white);
  background-image: 
    linear-gradient(var(--brutal-black) 1px, transparent 1px),
    linear-gradient(90deg, var(--brutal-black) 1px, transparent 1px);
  background-size: 20px 20px;
}
```

### assets/css/glassmorphism.css

```css
/* Glassmorphism Design System */

:root {
  --glass-bg: rgba(255, 255, 255, 0.05);
  --glass-bg-hover: rgba(255, 255, 255, 0.1);
  --glass-border: rgba(255, 255, 255, 0.1);
  --glass-border-hover: rgba(255, 255, 255, 0.2);
  --glass-blur: blur(20px);
  --glass-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
  
  --primary: #6366f1;
  --primary-hover: #4f46e5;
  --secondary: #8b5cf6;
  --accent: #ec4899;
  --success: #22c55e;
  --warning: #f59e0b;
  --error: #ef4444;
  
  --bg-dark: #0a0a0f;
  --bg-card: rgba(15, 15, 25, 0.8);
  --text-primary: #ffffff;
  --text-secondary: rgba(255, 255, 255, 0.7);
  --text-muted: rgba(255, 255, 255, 0.5);
}

* {
  box-sizing: border-box;
}

body {
  background: var(--bg-dark);
  color: var(--text-primary);
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
}

/* Glass Card */
.glass {
  background: var(--glass-bg);
  backdrop-filter: var(--glass-blur);
  -webkit-backdrop-filter: var(--glass-blur);
  border: 1px solid var(--glass-border);
  border-radius: 16px;
  box-shadow: var(--glass-shadow);
  transition: all 0.3s ease;
}

.glass:hover {
  background: var(--glass-bg-hover);
  border-color: var(--glass-border-hover);
  transform: translateY(-4px);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.4);
}

/* Glass Button */
.glass-btn {
  background: linear-gradient(135deg, var(--primary), var(--secondary));
  border: none;
  border-radius: 12px;
  color: white;
  padding: 12px 24px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4);
}

.glass-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(99, 102, 241, 0.5);
}

/* Glass Input */
.glass-input {
  background: var(--glass-bg);
  border: 1px solid var(--glass-border);
  border-radius: 12px;
  color: var(--text-primary);
  padding: 12px 16px;
  width: 100%;
  transition: all 0.3s ease;
}

.glass-input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2);
}

.glass-input::placeholder {
  color: var(--text-muted);
}

/* Gradient Text */
.gradient-text {
  background: linear-gradient(135deg, var(--primary), var(--accent));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

/* Animated Background */
.animated-bg {
  background: 
    radial-gradient(ellipse at top, rgba(99, 102, 241, 0.15), transparent),
    radial-gradient(ellipse at bottom, rgba(236, 72, 153, 0.15), transparent);
  min-height: 100vh;
}

/* Scrollbar */
::-webkit-scrollbar {
  width: 8px;
}

::-webkit-scrollbar-track {
  background: var(--bg-dark);
}

::-webkit-scrollbar-thumb {
  background: var(--glass-bg-hover);
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: var(--glass-border-hover);
}
```

### assets/js/dashboard-widgets.js

```javascript
// Dashboard Widget System
// Inspired by Anselmo's Daily Brief Dashboard

class WidgetSystem {
  constructor(containerId) {
    this.container = document.getElementById(containerId);
    this.widgets = new Map();
    this.layout = JSON.parse(localStorage.getItem('dashboard-layout') || '[]');
  }

  // Register a widget
  register(name, config) {
    this.widgets.set(name, {
      name,
      title: config.title || name,
      render: config.render,
      refresh: config.refresh || null,
      interval: config.interval || null,
      ...config
    });
  }

  // Add widget to dashboard
  add(widgetName, position = null) {
    const widget = this.widgets.get(widgetName);
    if (!widget) {
      console.error(`Widget '${widgetName}' not found`);
      return;
    }

    const id = `widget-${Date.now()}`;
    const el = document.createElement('div');
    el.className = 'widget';
    el.id = id;
    el.innerHTML = `
      <div class="widget-header">
        <span class="widget-title">${widget.title}</span>
        <div class="widget-actions">
          ${widget.refresh ? '<button onclick="refreshWidget(\'' + id + '\')">↻</button>' : ''}
          <button onclick="removeWidget(\'' + id + '\')">×</button>
        </div>
      </div>
      <div class="widget-content" id="${id}-content"></div>
    `;

    if (position !== null && this.container.children[position]) {
      this.container.insertBefore(el, this.container.children[position]);
    } else {
      this.container.appendChild(el);
    }

    // Render widget content
    const contentEl = document.getElementById(`${id}-content`);
    widget.render(contentEl);

    // Set up auto-refresh
    if (widget.interval) {
      setInterval(() => {
        if (widget.refresh) {
          widget.refresh(contentEl);
        }
      }, widget.interval);
    }

    this.saveLayout();
    return id;
  }

  // Remove widget
  remove(id) {
    const el = document.getElementById(id);
    if (el) {
      el.remove();
      this.saveLayout();
    }
  }

  // Refresh widget
  refresh(id) {
    // Implementation depends on widget type
  }

  // Save layout to localStorage
  saveLayout() {
    const layout = Array.from(this.container.children).map(el => ({
      id: el.id,
      name: el.dataset.widgetName
    }));
    localStorage.setItem('dashboard-layout', JSON.stringify(layout));
  }

  // Load saved layout
  loadLayout() {
    const layout = JSON.parse(localStorage.getItem('dashboard-layout') || '[]');
    layout.forEach(item => {
      if (item.name && this.widgets.has(item.name)) {
        this.add(item.name);
      }
    });
  }
}

// Pre-built Widgets

const WeatherWidget = {
  title: '🌤️ Weather',
  interval: 60000, // 1 minute
  render: (el) => {
    el.innerHTML = '<div class="weather-loading">Loading...</div>';
    fetchWeather().then(data => {
      el.innerHTML = `
        <div class="weather-main">
          <span class="weather-temp">${data.temp}°</span>
          <span class="weather-desc">${data.description}</span>
        </div>
        <div class="weather-details">
          <span>💧 ${data.humidity}%</span>
          <span>💨 ${data.wind} km/h</span>
        </div>
      `;
    });
  },
  refresh: (el) => {
    // Re-render
  }
};

const ClockWidget = {
  title: '🕐 Clock',
  interval: 1000, // 1 second
  render: (el) => {
    const update = () => {
      const now = new Date();
      el.innerHTML = `
        <div class="clock-time">${now.toLocaleTimeString()}</div>
        <div class="clock-date">${now.toLocaleDateString()}</div>
      `;
    };
    update();
    setInterval(update, 1000);
  }
};

const TodoWidget = {
  title: '✅ Tasks',
  render: (el) => {
    const todos = JSON.parse(localStorage.getItem('todos') || '[]');
    el.innerHTML = `
      <ul class="todo-list">
        ${todos.map(todo => `<li>${todo}</li>`).join('')}
      </ul>
      <input type="text" class="todo-input" placeholder="Add task...">
    `;
    
    const input = el.querySelector('.todo-input');
    input.addEventListener('keypress', (e) => {
      if (e.key === 'Enter' && input.value) {
        todos.push(input.value);
        localStorage.setItem('todos', JSON.stringify(todos));
        input.value = '';
      }
    });
  }
};

// Helper functions
async function fetchWeather() {
  // Mock implementation
  return {
    temp: 22,
    description: 'Partly cloudy',
    humidity: 65,
    wind: 12
  };
}

// Export
if (typeof module !== 'undefined') {
  module.exports = { WidgetSystem, WeatherWidget, ClockWidget, TodoWidget };
}
```

### scripts/ailabs.sh

```shell
#!/bin/bash
# AI Labs Builder - CLI principale

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"

# Colori
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logo
echo -e "${BLUE}"
cat << "EOF"
    _    ___       _      _           _ _     _           
   /_\  |_ _|_ __ | | ___| |__   __ _| | | __| | ___ _ __ 
  / _ \  | || '_ \| |/ _ \ '_ \ / _\` | | |/ _\` |/ _ \ '__|
 /_/ \_\|___| .__/|_|\___/_.__/ \__,_|_|_|\__,_|\___|_|   
            |_|                                           
EOF
echo -e "${NC}"

# Funzioni di utilità
log_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
log_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# Help
show_help() {
    cat << EOF
AI Labs Builder - Crea siti web, applicazioni AI, dashboard e workflows

USAGE:
    ailabs <command> [options]

COMMANDS:
    create website <name> --type <type>     Crea un sito web
    create ai-app <name> --type <type>      Crea un'app AI
    create dashboard <name> --type <type>   Crea una dashboard
    create workflow <name> --template <tpl> Crea un workflow
    deploy <project> --platform <platform>  Deploy del progetto
    integrate <project> --service <svc>     Integra servizi
    help                                    Mostra questo help

EXAMPLES:
    ailabs create website my-portfolio --type portfolio
    ailabs create ai-app my-chat --type chat
    ailabs create dashboard my-analytics --type analytics
    ailabs deploy my-portfolio --platform vercel
EOF
}

# Parse command
case "${1:-help}" in
    create)
        shift
        case "${1:-}" in
            website)
                shift
                "$SCRIPT_DIR/create-website.sh" "$@"
                ;;
            ai-app)
                shift
                "$SCRIPT_DIR/create-ai-app.sh" "$@"
                ;;
            dashboard)
                shift
                "$SCRIPT_DIR/create-dashboard.sh" "$@"
                ;;
            workflow)
                shift
                "$SCRIPT_DIR/create-workflow.sh" "$@"
                ;;
            *)
                log_error "Tipo di creazione non valido. Usa: website, ai-app, dashboard, workflow"
                exit 1
                ;;
        esac
        ;;
    deploy)
        shift
        "$SCRIPT_DIR/deploy.sh" "$@"
        ;;
    integrate)
        shift
        "$SCRIPT_DIR/integrate.sh" "$@"
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        log_error "Comando non riconosciuto: $1"
        show_help
        exit 1
        ;;
esac
```

### scripts/create-ai-app.sh

```shell
#!/bin/bash
# Crea applicazioni AI con integrazione OpenAI/Claude

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
TEMPLATE_DIR="$SKILL_DIR/templates/ai-app"

# Colori
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
log_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# Parse arguments
PROJECT_NAME=""
TYPE="chat"

while [[ $# -gt 0 ]]; do
    case $1 in
        --type)
            TYPE="$2"
            shift 2
            ;;
        --help|-h)
            echo "Usage: ailabs create ai-app <name> --type <chat|agent|rag>"
            exit 0
            ;;
        *)
            if [[ -z "$PROJECT_NAME" ]]; then
                PROJECT_NAME="$1"
            fi
            shift
            ;;
    esac
done

if [[ -z "$PROJECT_NAME" ]]; then
    log_error "Nome progetto richiesto"
    exit 1
fi

if [[ ! "$TYPE" =~ ^(chat|agent|rag)$ ]]; then
    log_error "Tipo non valido. Usa: chat, agent, rag"
    exit 1
fi

log_info "Creazione AI App: $PROJECT_NAME (tipo: $TYPE)"

# Crea directory progetto
mkdir -p "$PROJECT_NAME"
cd "$PROJECT_NAME"

# Inizializza progetto Next.js
log_info "Inizializzazione Next.js 15..."
echo "my-app" | npx create-next-app@latest . --typescript --tailwind --eslint --app --src-dir --import-alias "@/*" --use-npm --yes 2>/dev/null || true

# Installa dipendenze AI
log_info "Installazione dipendenze AI..."
npm install ai openai @anthropic-ai/sdk framer-motion lucide-react
npm install @upstash/redis @upstash/ratelimit

# Installa shadcn/ui
log_info "Setup shadcn/ui..."
npx shadcn@latest init -y -d
npx shadcn@latest add button card input textarea badge avatar scroll-area -y

# Crea struttura API
mkdir -p app/api/chat app/api/agent app/lib app/hooks

# Crea lib AI
cat > app/lib/ai-config.ts << 'EOF'
import { OpenAIStream, StreamingTextResponse } from 'ai'
import OpenAI from 'openai'
import { Anthropic } from '@anthropic-ai/sdk'

export const openai = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY,
})

export const anthropic = new Anthropic({
  apiKey: process.env.CLAUDE_API_KEY,
})

export type AIModel = 'gpt-4' | 'gpt-3.5-turbo' | 'claude-3-opus' | 'claude-3-sonnet'

export interface Message {
  role: 'user' | 'assistant' | 'system'
  content: string
  id?: string
  createdAt?: Date
}

export interface ChatOptions {
  model?: AIModel
  temperature?: number
  maxTokens?: number
  stream?: boolean
}
EOF

# Crea API route per chat
cat > app/api/chat/route.ts << 'EOF'
import { OpenAIStream, StreamingTextResponse } from 'ai'
import { openai } from '@/app/lib/ai-config'

export const runtime = 'edge'

export async function POST(req: Request) {
  const { messages, model = 'gpt-4' } = await req.json()

  const response = await openai.chat.completions.create({
    model,
    stream: true,
    messages: messages.map((m: any) => ({
      role: m.role,
      content: m.content,
    })),
  })

  const stream = OpenAIStream(response)
  return new StreamingTextResponse(stream)
}
EOF

# Crea hook per chat
cat > app/hooks/use-chat.ts << 'EOF'
'use client'

import { useState, useCallback } from 'react'
import { useChat as useVercelChat } from 'ai/react'
import type { Message } from '@/app/lib/ai-config'

export function useChat() {
  const [messages, setMessages] = useState<Message[]>([])
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<Error | null>(null)

  const sendMessage = useCallback(async (content: string) => {
    setIsLoading(true)
    setError(null)

    const userMessage: Message = { role: 'user', content, id: Date.now().toString() }
    setMessages(prev => [...prev, userMessage])

    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          messages: [...messages, userMessage],
        }),
      })

      if (!response.ok) throw new Error('Failed to send message')

      const reader = response.body?.getReader()
      const decoder = new TextDecoder()
      let assistantContent = ''

      const assistantMessage: Message = {
        role: 'assistant',
        content: '',
        id: (Date.now() + 1).toString(),
      }
      setMessages(prev => [...prev, assistantMessage])

      while (reader) {
        const { done, value } = await reader.read()
        if (done) break

        const chunk = decoder.decode(value)
        assistantContent += chunk

        setMessages(prev =>
          prev.map(m =>
            m.id === assistantMessage.id
              ? { ...m, content: assistantContent }
              : m
          )
        )
      }
    } catch (err) {
      setError(err as Error)
    } finally {
      setIsLoading(false)
    }
  }, [messages])

  const clearMessages = useCallback(() => {
    setMessages([])
    setError(null)
  }, [])

  return {
    messages,
    isLoading,
    error,
    sendMessage,
    clearMessages,
  }
}
EOF

# Crea componente Chat
cat > components/chat-interface.tsx << 'EOF'
'use client'

import { useState, useRef, useEffect } from 'react'
import { Send, Trash2, Bot, User } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { ScrollArea } from '@/components/ui/scroll-area'
import { Avatar, AvatarFallback } from '@/components/ui/avatar'
import { Badge } from '@/components/ui/badge'
import { motion, AnimatePresence } from 'framer-motion'
import { useChat } from '@/app/hooks/use-chat'

export function ChatInterface() {
  const [input, setInput] = useState('')
  const { messages, isLoading, sendMessage, clearMessages } = useChat()
  const scrollRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight
    }
  }, [messages])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!input.trim() || isLoading) return

    await sendMessage(input)
    setInput('')
  }

  return (
    <Card className="w-full max-w-4xl mx-auto h-[600px] flex flex-col">
      <CardHeader className="flex flex-row items-center justify-between border-b">
        <div className="flex items-center gap-2">
          <Bot className="w-6 h-6 text-primary" />
          <CardTitle>AI Assistant</CardTitle>
          <Badge variant="secondary" className="ml-2">GPT-4</Badge>
        </div>
        <Button
          variant="ghost"
          size="icon"
          onClick={clearMessages}
          disabled={messages.length === 0}
        >
          <Trash2 className="w-4 h-4" />
        </Button>
      </CardHeader>

      <ScrollArea className="flex-1 p-4" ref={scrollRef}>
        <AnimatePresence>
          {messages.length === 0 ? (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              className="text-center text-muted-foreground py-12"
            >
              <Bot className="w-12 h-12 mx-auto mb-4 opacity-50" />
              <p>Start a conversation with the AI assistant</p>
            </motion.div>
          ) : (
            messages.map((message, index) => (
              <motion.div
                key={message.id || index}
                initial={{ opacity: 0, y: 10 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0 }}
                className={`flex gap-3 mb-4 ${
                  message.role === 'user' ? 'flex-row-reverse' : ''
                }`}
              >
                <Avatar className={message.role === 'user' ? 'bg-primary' : 'bg-muted'}>
                  <AvatarFallback>
                    {message.role === 'user' ? <User className="w-4 h-4" /> : <Bot className="w-4 h-4" />}
                  </AvatarFallback>
                </Avatar>
                <div
                  className={`max-w-[80%] rounded-lg px-4 py-2 ${
                    message.role === 'user'
                      ? 'bg-primary text-primary-foreground'
                      : 'bg-muted'
                  }`}
                >
                  <pre className="whitespace-pre-wrap font-sans text-sm">
                    {message.content}
                  </pre>
                </div>
              </motion.div>
            ))
          )}
        </AnimatePresence>

        {isLoading && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="flex gap-3"
          >
            <Avatar className="bg-muted">
              <AvatarFallback><Bot className="w-4 h-4" /></AvatarFallback>
            </Avatar>
            <div className="bg-muted rounded-lg px-4 py-2">
              <div className="flex gap-1">
                <span className="w-2 h-2 bg-foreground/50 rounded-full animate-bounce" />
                <span className="w-2 h-2 bg-foreground/50 rounded-full animate-bounce delay-100" />
                <span className="w-2 h-2 bg-foreground/50 rounded-full animate-bounce delay-200" />
              </div>
            </div>
          </motion.div>
        )}
      </ScrollArea>

      <CardContent className="border-t pt-4">
        <form onSubmit={handleSubmit} className="flex gap-2">
          <Input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Type your message..."
            disabled={isLoading}
            className="flex-1"
          />
          <Button type="submit" disabled={isLoading || !input.trim()}>
            <Send className="w-4 h-4" />
          </Button>
        </form>
      </CardContent>
    </Card>
  )
}
EOF

# Crea pagina principale
cat > app/page.tsx << 'EOF'
import { ChatInterface } from '@/components/chat-interface'

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-b from-background to-muted/20 py-8">
      <div className="container mx-auto px-4">
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold tracking-tight mb-2">
            AI Chat Application
          </h1>
          <p className="text-muted-foreground">
            Powered by OpenAI GPT-4 with streaming responses
          </p>
        </div>
        
        <ChatInterface />
      </div>
    </main>
  )
}
EOF

# Crea layout
cat > app/layout.tsx << 'EOF'
import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "AI Chat App",
  description: "AI-powered chat application",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className={inter.className}>{children}</body>
    </html>
  );
}
EOF

# Crea .env.example
cat > .env.example << 'EOF'
# OpenAI Configuration
OPENAI_API_KEY=sk-...

# Claude Configuration (optional)
CLAUDE_API_KEY=sk-ant-...

# Upstash Redis (for rate limiting)
UPSTASH_REDIS_REST_URL=
UPSTASH_REDIS_REST_TOKEN=
EOF

# Crea README
cat > README.md << EOF
# $PROJECT_NAME

Applicazione AI creata con AI Labs Builder

## Features

- Chat interface con streaming responses
- Integrazione OpenAI GPT-4
- Supporto Claude (opzionale)
- Rate limiting con Upstash Redis
- Framer Motion animations
- shadcn/ui components

## Setup

\`\`\`bash
# Install dependencies
npm install

# Configure environment variables
cp .env.example .env.local
# Edit .env.local with your API keys

# Run development server
npm run dev
\`\`\`

## Environment Variables

| Variable | Description |
|----------|-------------|
| OPENAI_API_KEY | Your OpenAI API key |
| CLAUDE_API_KEY | Your Anthropic API key (optional) |
| UPSTASH_REDIS_REST_URL | Upstash Redis URL (optional) |
| UPSTASH_REDIS_REST_TOKEN | Upstash Redis token (optional) |
EOF

log_success "AI App creata con successo!"
log_info "Tipo: $TYPE"
log_info "Per iniziare:"
echo "  cd $PROJECT_NAME"
echo "  cp .env.example .env.local"
echo "  # Aggiungi le tue API keys"
echo "  npm install"
echo "  npm run dev"
```

### scripts/create-dashboard.sh

```shell
#!/bin/bash
# Crea dashboard con widget system

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
TEMPLATE_DIR="$SKILL_DIR/templates/dashboard"
ASSETS_DIR="$SKILL_DIR/assets"

# Colori
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
log_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# Parse arguments
PROJECT_NAME=""
TYPE="analytics"

while [[ $# -gt 0 ]]; do
    case $1 in
        --type)
            TYPE="$2"
            shift 2
            ;;
        --help|-h)
            echo "Usage: ailabs create dashboard <name> --type <analytics|admin|personal>"
            exit 0
            ;;
        *)
            if [[ -z "$PROJECT_NAME" ]]; then
                PROJECT_NAME="$1"
            fi
            shift
            ;;
    esac
done

if [[ -z "$PROJECT_NAME" ]]; then
    log_error "Nome progetto richiesto"
    exit 1
fi

if [[ ! "$TYPE" =~ ^(analytics|admin|personal)$ ]]; then
    log_error "Tipo non valido. Usa: analytics, admin, personal"
    exit 1
fi

log_info "Creazione Dashboard: $PROJECT_NAME (tipo: $TYPE)"

# Crea directory progetto
mkdir -p "$PROJECT_NAME"
cd "$PROJECT_NAME"

# Inizializza progetto Next.js
log_info "Inizializzazione Next.js 15..."
echo "my-app" | npx create-next-app@latest . --typescript --tailwind --eslint --app --src-dir --import-alias "@/*" --use-npm --yes 2>/dev/null || true

# Installa dipendenze
log_info "Installazione dipendenze..."
npm install recharts framer-motion lucide-react date-fns
npm install next-themes

# Installa shadcn/ui
log_info "Setup shadcn/ui..."
npx shadcn@latest init -y -d
npx shadcn@latest add button card input tabs badge avatar dropdown-menu -y

# Crea struttura
cat > app/globals.css << 'EOF'
@tailwind base;
@tailwind components;
@tailwind utilities;

:root {
  --background: 0 0% 100%;
  --foreground: 222.2 84% 4.9%;
  --card: 0 0% 100%;
  --card-foreground: 222.2 84% 4.9%;
  --popover: 0 0% 100%;
  --popover-foreground: 222.2 84% 4.9%;
  --primary: 221.2 83.2% 53.3%;
  --primary-foreground: 210 40% 98%;
  --secondary: 210 40% 96.1%;
  --secondary-foreground: 222.2 47.4% 11.2%;
  --muted: 210 40% 96.1%;
  --muted-foreground: 215.4 16.3% 46.9%;
  --accent: 210 40% 96.1%;
  --accent-foreground: 222.2 47.4% 11.2%;
  --destructive: 0 84.2% 60.2%;
  --destructive-foreground: 210 40% 98%;
  --border: 214.3 31.8% 91.4%;
  --input: 214.3 31.8% 91.4%;
  --ring: 221.2 83.2% 53.3%;
  --radius: 0.5rem;
}

.dark {
  --background: 222.2 84% 4.9%;
  --foreground: 210 40% 98%;
  --card: 222.2 84% 4.9%;
  --card-foreground: 210 40% 98%;
  --popover: 222.2 84% 4.9%;
  --popover-foreground: 210 40% 98%;
  --primary: 217.2 91.2% 59.8%;
  --primary-foreground: 222.2 47.4% 11.2%;
  --secondary: 217.2 32.6% 17.5%;
  --secondary-foreground: 210 40% 98%;
  --muted: 217.2 32.6% 17.5%;
  --muted-foreground: 215 20.2% 65.1%;
  --accent: 217.2 32.6% 17.5%;
  --accent-foreground: 210 40% 98%;
  --destructive: 0 62.8% 30.6%;
  --destructive-foreground: 210 40% 98%;
  --border: 217.2 32.6% 17.5%;
  --input: 217.2 32.6% 17.5%;
  --ring: 224.3 76.3% 48%;
}

@layer base {
  * {
    @apply border-border;
  }
  body {
    @apply bg-background text-foreground;
  }
}

/* Widget Styles */
.widget {
  @apply bg-card rounded-xl border p-6 shadow-sm transition-all duration-200;
}

.widget:hover {
  @apply shadow-md -translate-y-1;
}

.widget-wide {
  @apply col-span-2;
}

.widget-header {
  @apply flex items-center justify-between mb-4;
}

.widget-title {
  @apply text-lg font-semibold flex items-center gap-2;
}

.widget-content {
  @apply space-y-4;
}

/* Dashboard Grid */
.dashboard-grid {
  @apply grid gap-6;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
}

@media (min-width: 768px) {
  .dashboard-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 1024px) {
  .dashboard-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (min-width: 1280px) {
  .dashboard-grid {
    grid-template-columns: repeat(4, 1fr);
  }
}
EOF

# Crea theme provider
cat > components/theme-provider.tsx << 'EOF'
"use client"

import * as React from "react"
import { ThemeProvider as NextThemesProvider } from "next-themes"

export function ThemeProvider({
  children,
  ...props
}: React.ComponentProps<typeof NextThemesProvider>) {
  return <NextThemesProvider {...props}>{children}</NextThemesProvider>
}
EOF

# Crea widget components
cat > components/widgets/stats-widget.tsx << 'EOF'
'use client'

import { TrendingUp, TrendingDown, Minus } from 'lucide-react'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'

interface StatsWidgetProps {
  title: string
  value: string | number
  change?: number
  description?: string
  icon?: React.ReactNode
}

export function StatsWidget({ title, value, change, description, icon }: StatsWidgetProps) {
  const getTrendIcon = () => {
    if (!change) return <Minus className="w-4 h-4" />
    if (change > 0) return <TrendingUp className="w-4 h-4 text-green-500" />
    return <TrendingDown className="w-4 h-4 text-red-500" />
  }

  return (
    <Card className="widget">
      <CardHeader className="widget-header">
        <CardTitle className="widget-title text-sm font-medium">
          {icon && <span className="text-muted-foreground">{icon}</span>}
          {title}
        </CardTitle>
        {change !== undefined && (
          <div className="flex items-center gap-1 text-sm">
            {getTrendIcon()}
            <span className={change >= 0 ? 'text-green-500' : 'text-red-500'}>
              {Math.abs(change)}%
            </span>
          </div>
        )}
      </CardHeader>
      <CardContent>
        <div className="text-2xl font-bold">{value}</div>
        {description && (
          <p className="text-xs text-muted-foreground mt-1">{description}</p>
        )}
      </CardContent>
    </Card>
  )
}
EOF

cat > components/widgets/chart-widget.tsx << 'EOF'
'use client'

import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import {
  LineChart,
  Line,
  AreaChart,
  Area,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from 'recharts'

interface ChartWidgetProps {
  title: string
  data: any[]
  type?: 'line' | 'area' | 'bar'
  dataKey: string
  xAxisKey?: string
  color?: string
}

export function ChartWidget({
  title,
  data,
  type = 'line',
  dataKey,
  xAxisKey = 'name',
  color = '#3b82f6',
}: ChartWidgetProps) {
  const renderChart = () => {
    switch (type) {
      case 'area':
        return (
          <AreaChart data={data}>
            <defs>
              <linearGradient id={`gradient-${dataKey}`} x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor={color} stopOpacity={0.3} />
                <stop offset="95%" stopColor={color} stopOpacity={0} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" className="stroke-muted" />
            <XAxis dataKey={xAxisKey} className="text-xs" />
            <YAxis className="text-xs" />
            <Tooltip />
            <Area
              type="monotone"
              dataKey={dataKey}
              stroke={color}
              fillOpacity={1}
              fill={`url(#gradient-${dataKey})`}
            />
          </AreaChart>
        )
      case 'bar':
        return (
          <BarChart data={data}>
            <CartesianGrid strokeDasharray="3 3" className="stroke-muted" />
            <XAxis dataKey={xAxisKey} className="text-xs" />
            <YAxis className="text-xs" />
            <Tooltip />
            <Bar dataKey={dataKey} fill={color} />
          </BarChart>
        )
      default:
        return (
          <LineChart data={data}>
            <CartesianGrid strokeDasharray="3 3" className="stroke-muted" />
            <XAxis dataKey={xAxisKey} className="text-xs" />
            <YAxis className="text-xs" />
            <Tooltip />
            <Line
              type="monotone"
              dataKey={dataKey}
              stroke={color}
              strokeWidth={2}
              dot={false}
            />
          </LineChart>
        )
    }
  }

  return (
    <Card className="widget widget-wide">
      <CardHeader>
        <CardTitle className="widget-title">{title}</CardTitle>
      </CardHeader>
      <CardContent>
        <ResponsiveContainer width="100%" height={200}>
          {renderChart()}
        </ResponsiveContainer>
      </CardContent>
    </Card>
  )
}
EOF

cat > components/widgets/activity-widget.tsx << 'EOF'
'use client'

import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Avatar, AvatarFallback } from '@/components/ui/avatar'
import { formatDistanceToNow } from 'date-fns'

interface Activity {
  id: string
  user: string
  action: string
  target?: string
  timestamp: Date
}

interface ActivityWidgetProps {
  title?: string
  activities: Activity[]
}

export function ActivityWidget({ title = 'Recent Activity', activities }: ActivityWidgetProps) {
  return (
    <Card className="widget">
      <CardHeader>
        <CardTitle className="widget-title">{title}</CardTitle>
      </CardHeader>
      <CardContent className="widget-content">
        <div className="space-y-4">
          {activities.map((activity) => (
            <div key={activity.id} className="flex items-start gap-3">
              <Avatar className="w-8 h-8">
                <AvatarFallback className="text-xs">
                  {activity.user.slice(0, 2).toUpperCase()}
                </AvatarFallback>
              </Avatar>
              <div className="flex-1 min-w-0">
                <p className="text-sm">
                  <span className="font-medium">{activity.user}</span>{' '}
                  {activity.action}
                  {activity.target && (
                    <span className="text-muted-foreground"> {activity.target}</span>
                  )}
                </p>
                <p className="text-xs text-muted-foreground">
                  {formatDistanceToNow(activity.timestamp, { addSuffix: true })}
                </p>
              </div>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  )
}
EOF

cat > components/widgets/list-widget.tsx << 'EOF'
'use client'

import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'

interface ListItem {
  id: string
  title: string
  subtitle?: string
  status?: 'active' | 'pending' | 'completed' | 'error'
  value?: string | number
}

interface ListWidgetProps {
  title: string
  items: ListItem[]
}

const statusColors = {
  active: 'bg-green-500',
  pending: 'bg-yellow-500',
  completed: 'bg-blue-500',
  error: 'bg-red-500',
}

export function ListWidget({ title, items }: ListWidgetProps) {
  return (
    <Card className="widget">
      <CardHeader>
        <CardTitle className="widget-title">{title}</CardTitle>
      </CardHeader>
      <CardContent>
        <div className="space-y-3">
          {items.map((item) => (
            <div
              key={item.id}
              className="flex items-center justify-between p-3 rounded-lg bg-muted/50 hover:bg-muted transition-colors"
            >
              <div className="flex items-center gap-3">
                {item.status && (
                  <div className={`w-2 h-2 rounded-full ${statusColors[item.status]}`} />
                )}
                <div>
                  <p className="font-medium text-sm">{item.title}</p>
                  {item.subtitle && (
                    <p className="text-xs text-muted-foreground">{item.subtitle}</p>
                  )}
                </div>
              </div>
              {item.value && (
                <Badge variant="secondary">{item.value}</Badge>
              )}
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  )
}
EOF

# Crea dashboard layout
cat > app/layout.tsx << 'EOF'
import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { ThemeProvider } from "@/components/theme-provider";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "Dashboard",
  description: "Analytics Dashboard",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className}>
        <ThemeProvider attribute="class" defaultTheme="system" enableSystem>
          {children}
        </ThemeProvider>
      </body>
    </html>
  );
}
EOF

# Crea pagina dashboard
cat > app/page.tsx << 'EOF'
'use client'

import { useState, useEffect } from 'react'
import { BarChart3, Users, DollarSign, Activity, Moon, Sun } from 'lucide-react'
import { useTheme } from 'next-themes'
import { Button } from '@/components/ui/button'
import { StatsWidget } from '@/components/widgets/stats-widget'
import { ChartWidget } from '@/components/widgets/chart-widget'
import { ActivityWidget } from '@/components/widgets/activity-widget'
import { ListWidget } from '@/components/widgets/list-widget'

// Sample data
const chartData = [
  { name: 'Mon', value: 400 },
  { name: 'Tue', value: 300 },
  { name: 'Wed', value: 600 },
  { name: 'Thu', value: 800 },
  { name: 'Fri', value: 500 },
  { name: 'Sat', value: 900 },
  { name: 'Sun', value: 700 },
]

const activities = [
  {
    id: '1',
    user: 'John Doe',
    action: 'created a new project',
    target: 'Website Redesign',
    timestamp: new Date(Date.now() - 1000 * 60 * 5),
  },
  {
    id: '2',
    user: 'Jane Smith',
    action: 'completed task',
    target: 'Update Documentation',
    timestamp: new Date(Date.now() - 1000 * 60 * 30),
  },
  {
    id: '3',
    user: 'Mike Johnson',
    action: 'commented on',
    target: 'Q4 Planning',
    timestamp: new Date(Date.now() - 1000 * 60 * 60),
  },
]

const projects = [
  { id: '1', title: 'Website Redesign', subtitle: 'Design Team', status: 'active' as const, value: '75%' },
  { id: '2', title: 'Mobile App', subtitle: 'Development', status: 'pending' as const, value: '30%' },
  { id: '3', title: 'API Integration', subtitle: 'Backend', status: 'completed' as const, value: '100%' },
  { id: '4', title: 'Database Migration', subtitle: 'DevOps', status: 'error' as const, value: 'Failed' },
]

function ThemeToggle() {
  const { theme, setTheme } = useTheme()
  const [mounted, setMounted] = useState(false)

  useEffect(() => setMounted(true), [])

  if (!mounted) return null

  return (
    <Button
      variant="ghost"
      size="icon"
      onClick={() => setTheme(theme === 'light' ? 'dark' : 'light')}
    >
      {theme === 'light' ? <Moon className="w-5 h-5" /> : <Sun className="w-5 h-5" />}
    </Button>
  )
}

export default function Dashboard() {
  return (
    <div className="min-h-screen bg-background">
      {/* Header */}
      <header className="border-b bg-card">
        <div className="container mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <BarChart3 className="w-6 h-6 text-primary" />
              <h1 className="text-xl font-bold">Analytics Dashboard</h1>
            </div>
            <ThemeToggle />
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {/* Stats Row */}
        <div className="dashboard-grid mb-8">
          <StatsWidget
            title="Total Revenue"
            value="$45,231"
            change={12.5}
            description="+20.1% from last month"
            icon={<DollarSign className="w-4 h-4" />}
          />
          <StatsWidget
            title="Active Users"
            value="2,345"
            change={8.2}
            description="+180 new users this week"
            icon={<Users className="w-4 h-4" />}
          />
          <StatsWidget
            title="Conversion Rate"
            value="3.24%"
            change={-2.1}
            description="-0.5% from last month"
            icon={<Activity className="w-4 h-4" />}
          />
          <StatsWidget
            title="Active Sessions"
            value="12,234"
            change={15.3}
            description="+1,234 from yesterday"
            icon={<BarChart3 className="w-4 h-4" />}
          />
        </div>

        {/* Charts Row */}
        <div className="dashboard-grid mb-8">
          <ChartWidget
            title="Revenue Overview"
            data={chartData}
            type="area"
            dataKey="value"
            color="#3b82f6"
          />
          <ChartWidget
            title="Daily Visitors"
            data={chartData}
            type="bar"
            dataKey="value"
            color="#8b5cf6"
          />
        </div>

        {/* Activity & Lists Row */}
        <div className="dashboard-grid">
          <ActivityWidget activities={activities} />
          <ListWidget title="Projects" items={projects} />
        </div>
      </main>
    </div>
  )
}
EOF

# Crea .env.example
cat > .env.example << 'EOF'
# Dashboard Configuration
NEXT_PUBLIC_APP_NAME=Dashboard
NEXT_PUBLIC_API_URL=http://localhost:3000/api
EOF

# Crea README
cat > README.md << EOF
# $PROJECT_NAME

Dashboard creata con AI Labs Builder

## Features

- Widget system con 4 tipi di widget
- Charts interattivi con Recharts
- Dark/Light mode
- Responsive layout
- Real-time data ready
- TypeScript + Next.js 15

## Widgets Disponibili

### StatsWidget
Visualizza metriche con trend indicator

### ChartWidget
Grafici Line, Area, Bar con Recharts

### ActivityWidget
Feed attività recenti

### ListWidget
Liste con status indicator

## Getting Started

\`\`\`bash
npm install
npm run dev
\`\`\`

## Customizzazione

Modifica i widget in \`components/widgets/\`
Aggiungi nuovi widget seguendo il pattern esistente.
EOF

log_success "Dashboard creata con successo!"
log_info "Tipo: $TYPE"
log_info "Per iniziare:"
echo "  cd $PROJECT_NAME"
echo "  npm install"
echo "  npm run dev"
```

### scripts/create-website.sh

```shell
#!/bin/bash
# Crea siti web moderni con Next.js 15

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
TEMPLATE_DIR="$SKILL_DIR/templates/website"

# Colori
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
log_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# Parse arguments
PROJECT_NAME=""
TYPE="portfolio"

while [[ $# -gt 0 ]]; do
    case $1 in
        --type)
            TYPE="$2"
            shift 2
            ;;
        --help|-h)
            echo "Usage: ailabs create website <name> --type <portfolio|saas|blog>"
            exit 0
            ;;
        *)
            if [[ -z "$PROJECT_NAME" ]]; then
                PROJECT_NAME="$1"
            fi
            shift
            ;;
    esac
done

if [[ -z "$PROJECT_NAME" ]]; then
    log_error "Nome progetto richiesto"
    echo "Usage: ailabs create website <name> --type <portfolio|saas|blog>"
    exit 1
fi

if [[ ! "$TYPE" =~ ^(portfolio|saas|blog)$ ]]; then
    log_error "Tipo non valido. Usa: portfolio, saas, blog"
    exit 1
fi

log_info "Creazione sito web: $PROJECT_NAME (tipo: $TYPE)"

# Crea directory progetto
mkdir -p "$PROJECT_NAME"
cd "$PROJECT_NAME"

# Inizializza progetto Next.js
log_info "Inizializzazione Next.js 15..."
echo "my-app" | npx create-next-app@latest . --typescript --tailwind --eslint --app --src-dir --import-alias "@/*" --use-npm --yes 2>/dev/null || true

# Installa dipendenze aggiuntive
log_info "Installazione dipendenze..."
npm install framer-motion lucide-react clsx tailwind-merge

# Installa shadcn/ui
log_info "Setup shadcn/ui..."
npx shadcn@latest init -y -d

# Installa componenti shadcn utili
npx shadcn@latest add button card input textarea badge avatar separator -y

# Copia template specifico
if [[ -d "$TEMPLATE_DIR/$TYPE" ]]; then
    log_info "Applicazione template $TYPE..."
    cp -r "$TEMPLATE_DIR/$TYPE"/* . 2>/dev/null || true
fi

# Crea struttura base
cat > app/layout.tsx << 'EOF'
import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "AI Labs - Next.js App",
  description: "Created with AI Labs Builder",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className}>
        {children}
      </body>
    </html>
  );
}
EOF

# Crea globals.css con dark mode
cat > app/globals.css << 'EOF'
@tailwind base;
@tailwind components;
@tailwind utilities;

:root {
  --background: 0 0% 100%;
  --foreground: 222.2 84% 4.9%;
  --card: 0 0% 100%;
  --card-foreground: 222.2 84% 4.9%;
  --popover: 0 0% 100%;
  --popover-foreground: 222.2 84% 4.9%;
  --primary: 222.2 47.4% 11.2%;
  --primary-foreground: 210 40% 98%;
  --secondary: 210 40% 96.1%;
  --secondary-foreground: 222.2 47.4% 11.2%;
  --muted: 210 40% 96.1%;
  --muted-foreground: 215.4 16.3% 46.9%;
  --accent: 210 40% 96.1%;
  --accent-foreground: 222.2 47.4% 11.2%;
  --destructive: 0 84.2% 60.2%;
  --destructive-foreground: 210 40% 98%;
  --border: 214.3 31.8% 91.4%;
  --input: 214.3 31.8% 91.4%;
  --ring: 222.2 84% 4.9%;
  --radius: 0.5rem;
}

.dark {
  --background: 222.2 84% 4.9%;
  --foreground: 210 40% 98%;
  --card: 222.2 84% 4.9%;
  --card-foreground: 210 40% 98%;
  --popover: 222.2 84% 4.9%;
  --popover-foreground: 210 40% 98%;
  --primary: 210 40% 98%;
  --primary-foreground: 222.2 47.4% 11.2%;
  --secondary: 217.2 32.6% 17.5%;
  --secondary-foreground: 210 40% 98%;
  --muted: 217.2 32.6% 17.5%;
  --muted-foreground: 215 20.2% 65.1%;
  --accent: 217.2 32.6% 17.5%;
  --accent-foreground: 210 40% 98%;
  --destructive: 0 62.8% 30.6%;
  --destructive-foreground: 210 40% 98%;
  --border: 217.2 32.6% 17.5%;
  --input: 217.2 32.6% 17.5%;
  --ring: 212.7 26.8% 83.9%;
}

@layer base {
  * {
    @apply border-border;
  }
  body {
    @apply bg-background text-foreground;
  }
}
EOF

# Crea theme provider
cat > components/theme-provider.tsx << 'EOF'
"use client"

import * as React from "react"
import { ThemeProvider as NextThemesProvider } from "next-themes"

export function ThemeProvider({
  children,
  ...props
}: React.ComponentProps<typeof NextThemesProvider>) {
  return <NextThemesProvider {...props}>{children}</NextThemesProvider>
}
EOF

# Crea theme toggle
cat > components/theme-toggle.tsx << 'EOF'
"use client"

import { Moon, Sun } from "lucide-react"
import { useTheme } from "next-themes"
import { Button } from "@/components/ui/button"

export function ThemeToggle() {
  const { theme, setTheme } = useTheme()

  return (
    <Button
      variant="ghost"
      size="icon"
      onClick={() => setTheme(theme === "light" ? "dark" : "light")}
    >
      <Sun className="h-[1.2rem] w-[1.2rem] rotate-0 scale-100 transition-all dark:-rotate-90 dark:scale-0" />
      <Moon className="absolute h-[1.2rem] w-[1.2rem] rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100" />
      <span className="sr-only">Toggle theme</span>
    </Button>
  )
}
EOF

# Aggiorna layout con theme provider
cat > app/layout.tsx << 'EOF'
import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { ThemeProvider } from "@/components/theme-provider";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "AI Labs - Next.js App",
  description: "Created with AI Labs Builder",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className}>
        <ThemeProvider
          attribute="class"
          defaultTheme="system"
          enableSystem
          disableTransitionOnChange
        >
          {children}
        </ThemeProvider>
      </body>
    </html>
  );
}
EOF

# Crea pagina base
cat > app/page.tsx << 'EOF'
import { ThemeToggle } from "@/components/theme-toggle"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-b from-background to-muted/20">
      <div className="container mx-auto px-4 py-16">
        <div className="flex justify-between items-center mb-12">
          <h1 className="text-4xl font-bold tracking-tight">
            Welcome to {process.env.NEXT_PUBLIC_APP_NAME || "AI Labs"}
          </h1>
          <ThemeToggle />
        </div>
        
        <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          <Card>
            <CardHeader>
              <CardTitle>Modern Stack</CardTitle>
              <CardDescription>
                Built with Next.js 15, TypeScript, and Tailwind CSS
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Button>Get Started</Button>
            </CardContent>
          </Card>
          
          <Card>
            <CardHeader>
              <CardTitle>Dark Mode</CardTitle>
              <CardDescription>
                Automatic dark/light mode switching
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Button variant="outline">Learn More</Button>
            </CardContent>
          </Card>
          
          <Card>
            <CardHeader>
              <CardTitle>Components</CardTitle>
              <CardDescription>
                Pre-configured shadcn/ui components
              </CardDescription>
            </CardHeader>
            <CardContent>
              <Button variant="secondary">Explore</Button>
            </CardContent>
          </Card>
        </div>
      </div>
    </main>
  )
}
EOF

# Crea .env.example
cat > .env.example << 'EOF'
# App Configuration
NEXT_PUBLIC_APP_NAME=My App
NEXT_PUBLIC_APP_URL=http://localhost:3000

# API Keys (add your own)
# OPENAI_API_KEY=
# CLAUDE_API_KEY=
EOF

# Crea README
cat > README.md << EOF
# $PROJECT_NAME

Sito web creato con AI Labs Builder

## Getting Started

\`\`\`bash
npm install
npm run dev
\`\`\`

Open [http://localhost:3000](http://localhost:3000)

## Features

- Next.js 15 con App Router
- TypeScript
- Tailwind CSS
- shadcn/ui components
- Dark/Light mode
- Framer Motion animations

## Structure

\`\`\`
app/
├── page.tsx          # Home page
├── layout.tsx        # Root layout
├── globals.css       # Global styles
components/
├── ui/               # shadcn components
├── theme-provider.tsx
└── theme-toggle.tsx
\`\`\`
EOF

# Crea .gitignore
cat > .gitignore << 'EOF'
# Dependencies
node_modules
.pnp
.pnp.js

# Testing
coverage

# Next.js
.next/
out/

# Production
build

# Misc
.DS_Store
*.pem

# Debug
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# Local env files
.env*.local
.env

# Vercel
.vercel

# TypeScript
*.tsbuildinfo
next-env.d.ts
EOF

log_success "Sito web creato con successo!"
log_info "Per iniziare:"
echo "  cd $PROJECT_NAME"
echo "  npm install"
echo "  npm run dev"
echo ""
log_info "Template utilizzato: $TYPE"
```

### scripts/create-workflow.sh

```shell
#!/bin/bash
# Crea workflows MCP (Model Context Protocol)

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
TEMPLATE_DIR="$SKILL_DIR/templates/workflow"

# Colori
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
log_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
log_error() { echo -e "${RED}[ERROR]${NC} $1"; }

# Parse arguments
PROJECT_NAME=""
TEMPLATE="automation"

while [[ $# -gt 0 ]]; do
    case $1 in
        --template)
            TEMPLATE="$2"
            shift 2
            ;;
        --help|-h)
            echo "Usage: ailabs create workflow <name> --template <automation|integration|pipeline>"
            exit 0
            ;;
        *)
            if [[ -z "$PROJECT_NAME" ]]; then
                PROJECT_NAME="$1"
            fi
            shift
            ;;
    esac
done

if [[ -z "$PROJECT_NAME" ]]; then
    log_error "Nome progetto richiesto"
    exit 1
fi

if [[ ! "$TEMPLATE" =~ ^(automation|integration|pipeline)$ ]]; then
    log_error "Template non valido. Usa: automation, integration, pipeline"
    exit 1
fi

log_info "Creazione Workflow: $PROJECT_NAME (template: $TEMPLATE)"

# Crea directory progetto
mkdir -p "$PROJECT_NAME"
cd "$PROJECT_NAME"

# Inizializza progetto Node.js
log_info "Inizializzazione progetto..."
npm init -y

# Installa dipendenze MCP
log_info "Installazione dipendenze MCP..."
npm install @modelcontextprotocol/sdk zod
npm install -D typescript @types/node ts-node nodemon

# Installa dipendenze aggiuntive
npm install node-cron express
npm install -D @types/express @types/node-cron

# Setup TypeScript
log_info "Setup TypeScript..."
npx tsc --init --outDir ./dist --rootDir ./src --esModuleInterop --strict

# Crea struttura
mkdir -p src/{workflows,servers,tools,resources,utils}

# Crea tsconfig.json
cat > tsconfig.json << 'EOF'
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Node16",
    "lib": ["ES2022"],
    "moduleResolution": "Node16",
    "rootDir": "./src",
    "outDir": "./dist",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "declaration": true,
    "declarationMap": true,
    "sourceMap": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
EOF

# Crea package.json scripts
cat > package.json << 'EOF'
{
  "name": "mcp-workflow",
  "version": "1.0.0",
  "description": "MCP Workflow Server",
  "main": "dist/index.js",
  "type": "module",
  "scripts": {
    "build": "tsc",
    "dev": "nodemon --exec ts-node --esm src/index.ts",
    "start": "node dist/index.js",
    "workflow": "node dist/workflows/runner.js"
  },
  "keywords": ["mcp", "workflow", "automation"],
  "author": "",
  "license": "MIT"
}
EOF

# Crea server MCP base
cat > src/index.ts << 'EOF'
#!/usr/bin/env node
import { Server } from '@modelcontextprotocol/sdk/server/index.js'
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js'
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
  ListResourcesRequestSchema,
  ReadResourceRequestSchema,
} from '@modelcontextprotocol/sdk/types.js'
import { z } from 'zod'
import { WorkflowEngine } from './workflows/engine.js'

// Workflow Engine
const engine = new WorkflowEngine()

// MCP Server
const server = new Server(
  {
    name: 'mcp-workflow-server',
    version: '1.0.0',
  },
  {
    capabilities: {
      tools: {},
      resources: {},
    },
  }
)

// List available tools
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: 'execute_workflow',
        description: 'Execute a workflow by name',
        inputSchema: {
          type: 'object',
          properties: {
            workflowName: {
              type: 'string',
              description: 'Name of the workflow to execute',
            },
            params: {
              type: 'object',
              description: 'Parameters for the workflow',
            },
          },
          required: ['workflowName'],
        },
      },
      {
        name: 'list_workflows',
        description: 'List all available workflows',
        inputSchema: {
          type: 'object',
          properties: {},
        },
      },
      {
        name: 'schedule_workflow',
        description: 'Schedule a workflow to run at a specific time',
        inputSchema: {
          type: 'object',
          properties: {
            workflowName: {
              type: 'string',
              description: 'Name of the workflow',
            },
            cron: {
              type: 'string',
              description: 'Cron expression',
            },
            params: {
              type: 'object',
              description: 'Parameters for the workflow',
            },
          },
          required: ['workflowName', 'cron'],
        },
      },
    ],
  }
})

// Handle tool calls
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params

  switch (name) {
    case 'execute_workflow':
      const result = await engine.execute(args.workflowName, args.params)
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify(result, null, 2),
          },
        ],
      }

    case 'list_workflows':
      const workflows = engine.listWorkflows()
      return {
        content: [
          {
            type: 'text',
            text: JSON.stringify(workflows, null, 2),
          },
        ],
      }

    case 'schedule_workflow':
      engine.schedule(args.workflowName, args.cron, args.params)
      return {
        content: [
          {
            type: 'text',
            text: `Workflow '${args.workflowName}' scheduled with cron: ${args.cron}`,
          },
        ],
      }

    default:
      throw new Error(`Unknown tool: ${name}`)
  }
})

// List resources
server.setRequestHandler(ListResourcesRequestSchema, async () => {
  return {
    resources: [
      {
        uri: 'workflows://list',
        name: 'Available Workflows',
        mimeType: 'application/json',
        description: 'List of all registered workflows',
      },
      {
        uri: 'workflows://logs',
        name: 'Workflow Logs',
        mimeType: 'application/json',
        description: 'Recent workflow execution logs',
      },
    ],
  }
})

// Read resources
server.setRequestHandler(ReadResourceRequestSchema, async (request) => {
  const { uri } = request.params

  switch (uri) {
    case 'workflows://list':
      return {
        contents: [
          {
            uri,
            mimeType: 'application/json',
            text: JSON.stringify(engine.listWorkflows(), null, 2),
          },
        ],
      }

    case 'workflows://logs':
      return {
        contents: [
          {
            uri,
            mimeType: 'application/json',
            text: JSON.stringify(engine.getLogs(), null, 2),
          },
        ],
      }

    default:
      throw new Error(`Unknown resource: ${uri}`)
  }
})

// Start server
async function main() {
  const transport = new StdioServerTransport()
  await server.connect(transport)
  console.error('MCP Workflow Server running on stdio')
}

main().catch(console.error)
EOF

# Crea workflow engine
cat > src/workflows/engine.ts << 'EOF'
import { Workflow, WorkflowStep, WorkflowContext } from './types.js'
import { scheduledJobs } from './scheduler.js'

export class WorkflowEngine {
  private workflows: Map<string, Workflow> = new Map()
  private logs: Array<{ timestamp: Date; workflow: string; result: any }> = []

  constructor() {
    this.registerDefaultWorkflows()
  }

  register(name: string, workflow: Workflow) {
    this.workflows.set(name, workflow)
  }

  listWorkflows() {
    return Array.from(this.workflows.entries()).map(([name, workflow]) => ({
      name,
      description: workflow.description,
      steps: workflow.steps.length,
    }))
  }

  async execute(name: string, params?: Record<string, any>): Promise<any> {
    const workflow = this.workflows.get(name)
    if (!workflow) {
      throw new Error(`Workflow '${name}' not found`)
    }

    const context: WorkflowContext = {
      params: params || {},
      data: {},
      results: [],
    }

    console.error(`Executing workflow: ${name}`)

    for (const step of workflow.steps) {
      try {
        console.error(`  Step: ${step.name}`)
        const result = await step.execute(context)
        context.results.push({ step: step.name, result })
        context.data[step.name] = result

        if (step.onSuccess) {
          await step.onSuccess(context, result)
        }
      } catch (error) {
        console.error(`  Error in step ${step.name}:`, error)
        if (step.onError) {
          await step.onError(context, error as Error)
        }
        throw error
      }
    }

    this.logs.push({
      timestamp: new Date(),
      workflow: name,
      result: context.results,
    })

    return context.results
  }

  schedule(name: string, cron: string, params?: Record<string, any>) {
    const workflow = this.workflows.get(name)
    if (!workflow) {
      throw new Error(`Workflow '${name}' not found`)
    }

    scheduledJobs.push({
      workflow: name,
      cron,
      params,
      createdAt: new Date(),
    })

    console.error(`Scheduled workflow '${name}' with cron: ${cron}`)
  }

  getLogs() {
    return this.logs.slice(-50)
  }

  private registerDefaultWorkflows() {
    // Register sample workflows
    const { dataProcessingWorkflow } = await import('./templates.js')
    this.register('data-processing', dataProcessingWorkflow)
  }
}
EOF

# Crea workflow types
cat > src/workflows/types.ts << 'EOF'
export interface WorkflowContext {
  params: Record<string, any>
  data: Record<string, any>
  results: Array<{ step: string; result: any }>
}

export interface WorkflowStep {
  name: string
  description?: string
  execute: (context: WorkflowContext) => Promise<any>
  onSuccess?: (context: WorkflowContext, result: any) => Promise<void>
  onError?: (context: WorkflowContext, error: Error) => Promise<void>
}

export interface Workflow {
  name: string
  description: string
  steps: WorkflowStep[]
  version?: string
}

export interface ScheduledJob {
  workflow: string
  cron: string
  params?: Record<string, any>
  createdAt: Date
}
EOF

# Crea scheduler
cat > src/workflows/scheduler.ts << 'EOF'
import { ScheduledJob } from './types.js'

export const scheduledJobs: ScheduledJob[] = []

export class WorkflowScheduler {
  private jobs: Map<string, any> = new Map()

  schedule(job: ScheduledJob, executeFn: () => Promise<void>) {
    // Implementation would use node-cron
    console.error(`Scheduling ${job.workflow} with cron: ${job.cron}`)
  }

  cancel(workflowName: string) {
    const job = this.jobs.get(workflowName)
    if (job) {
      // job.stop()
      this.jobs.delete(workflowName)
    }
  }

  list() {
    return Array.from(this.jobs.keys())
  }
}
EOF

# Crea workflow templates
cat > src/workflows/templates.ts << 'EOF'
import { Workflow, WorkflowStep } from './types.js'

// Sample Data Processing Workflow
export const dataProcessingWorkflow: Workflow = {
  name: 'data-processing',
  description: 'Process and transform data through multiple steps',
  version: '1.0.0',
  steps: [
    {
      name: 'fetch-data',
      description: 'Fetch data from source',
      execute: async (context) => {
        const source = context.params.source || 'default'
        console.error(`Fetching data from: ${source}`)
        return { source, items: [] }
      },
    },
    {
      name: 'validate',
      description: 'Validate data integrity',
      execute: async (context) => {
        const data = context.data['fetch-data']
        console.error('Validating data...')
        return { valid: true, count: data.items?.length || 0 }
      },
    },
    {
      name: 'transform',
      description: 'Transform data format',
      execute: async (context) => {
        console.error('Transforming data...')
        return { transformed: true, timestamp: new Date().toISOString() }
      },
    },
    {
      name: 'save',
      description: 'Save processed data',
      execute: async (context) => {
        const destination = context.params.destination || 'output'
        console.error(`Saving to: ${destination}`)
        return { saved: true, destination }
      },
    },
  ],
}

// API Integration Workflow
export const apiIntegrationWorkflow: Workflow = {
  name: 'api-integration',
  description: 'Integrate with external APIs',
  version: '1.0.0',
  steps: [
    {
      name: 'authenticate',
      description: 'Authenticate with API',
      execute: async (context) => {
        const apiKey = context.params.apiKey
        console.error('Authenticating...')
        return { authenticated: true, token: 'xxx' }
      },
    },
    {
      name: 'fetch',
      description: 'Fetch data from API',
      execute: async (context) => {
        const endpoint = context.params.endpoint
        console.error(`Fetching from: ${endpoint}`)
        return { data: [] }
      },
    },
    {
      name: 'sync',
      description: 'Sync with local database',
      execute: async (context) => {
        console.error('Syncing data...')
        return { synced: 0 }
      },
    },
  ],
}

// Notification Workflow
export const notificationWorkflow: Workflow = {
  name: 'notification',
  description: 'Send notifications through multiple channels',
  version: '1.0.0',
  steps: [
    {
      name: 'prepare',
      description: 'Prepare notification content',
      execute: async (context) => {
        const { message, channels } = context.params
        return { message, channels: channels || ['email'] }
      },
    },
    {
      name: 'send',
      description: 'Send to all channels',
      execute: async (context) => {
        const prep = context.data['prepare']
        const results = []
        for (const channel of prep.channels) {
          console.error(`Sending via ${channel}...`)
          results.push({ channel, sent: true })
        }
        return { results }
      },
    },
  ],
}
EOF

# Crea workflow runner CLI
cat > src/workflows/runner.ts << 'EOF'
#!/usr/bin/env node
import { WorkflowEngine } from './engine.js'
import { dataProcessingWorkflow, apiIntegrationWorkflow, notificationWorkflow } from './templates.js'

const engine = new WorkflowEngine()

// Register workflows
engine.register('data-processing', dataProcessingWorkflow)
engine.register('api-integration', apiIntegrationWorkflow)
engine.register('notification', notificationWorkflow)

// CLI
const command = process.argv[2]
const workflowName = process.argv[3]

async function main() {
  switch (command) {
    case 'list':
      console.log(JSON.stringify(engine.listWorkflows(), null, 2))
      break

    case 'run':
      if (!workflowName) {
        console.error('Usage: npm run workflow -- run <workflow-name>')
        process.exit(1)
      }
      try {
        const result = await engine.execute(workflowName)
        console.log(JSON.stringify(result, null, 2))
      } catch (error) {
        console.error('Error:', error)
        process.exit(1)
      }
      break

    case 'logs':
      console.log(JSON.stringify(engine.getLogs(), null, 2))
      break

    default:
      console.log('Usage:')
      console.log('  npm run workflow -- list')
      console.log('  npm run workflow -- run <workflow-name>')
      console.log('  npm run workflow -- logs')
  }
}

main()
EOF

# Crea webhook handler
cat > src/servers/webhook.ts << 'EOF'
import express from 'express'
import { WorkflowEngine } from '../workflows/engine.js'

const app = express()
app.use(express.json())

const engine = new WorkflowEngine()

// Webhook endpoint
app.post('/webhook/:workflow', async (req, res) => {
  const { workflow } = req.params
  const { event, data } = req.body

  try {
    const result = await engine.execute(workflow, { event, ...data })
    res.json({ success: true, result })
  } catch (error) {
    res.status(500).json({ success: false, error: (error as Error).message })
  }
})

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'ok', workflows: engine.listWorkflows() })
})

const PORT = process.env.PORT || 3001
app.listen(PORT, () => {
  console.error(`Webhook server running on port ${PORT}`)
})
EOF

# Crea .env.example
cat > .env.example << 'EOF'
# MCP Server Configuration
PORT=3001
NODE_ENV=development

# API Keys for integrations
OPENAI_API_KEY=
ANTHROPIC_API_KEY=

# Webhook secrets
WEBHOOK_SECRET=

# Database (optional)
DATABASE_URL=
EOF

# Crea README
cat > README.md << EOF
# $PROJECT_NAME

Workflow MCP Server creato con AI Labs Builder

## Features

- MCP (Model Context Protocol) compliant server
- Workflow engine con step-by-step execution
- Scheduled workflows con cron expressions
- Webhook triggers
- Resource templates
- Cross-server coordination ready

## Struttura

\`\`\`
src/
├── index.ts              # MCP Server entry point
├── workflows/
│   ├── engine.ts         # Workflow execution engine
│   ├── types.ts          # TypeScript types
│   ├── scheduler.ts      # Cron scheduling
│   ├── templates.ts      # Sample workflows
│   └── runner.ts         # CLI runner
├── servers/
│   └── webhook.ts        # Webhook HTTP server
└── utils/                # Utilities
\`\`\`

## Comandi

\`\`\`bash
# Install dependencies
npm install

# Build
npm run build

# Run MCP Server
npm start

# Run CLI
npm run workflow -- list
npm run workflow -- run data-processing
npm run workflow -- logs

# Dev mode
npm run dev
\`\`\`

## Workflow Template

\`\`\`typescript
import { Workflow } from './workflows/types.js'

const myWorkflow: Workflow = {
  name: 'my-workflow',
  description: 'My custom workflow',
  steps: [
    {
      name: 'step-1',
      execute: async (context) => {
        // Your logic here
        return { success: true }
      },
    },
  ],
}
\`\`\`

## MCP Tools

- \`execute_workflow\` - Esegue un workflow
- \`list_workflows\` - Lista workflow disponibili
- \`schedule_workflow\` - Schedula un workflow

## MCP Resources

- \`workflows://list\` - Lista workflow
- \`workflows://logs\` - Execution logs
EOF

log_success "Workflow MCP creato con successo!"
log_info "Template: $TEMPLATE"
log_info "Per iniziare:"
echo "  cd $PROJECT_NAME"
echo "  npm install"
echo "  npm run build"
echo "  npm start"
echo ""
log_info "Comandi CLI:"
echo "  npm run workflow -- list"
echo "  npm run workflow -- run data-processing"
```

### scripts/templates/ai-app/chat-interface/template.json

```json
{
  "name": "chat-interface",
  "version": "1.0.0",
  "description": "AI chat interface with streaming and memory",
  "type": "ai-app",
  "provider": "openai",
  "features": [
    "streaming",
    "memory",
    "file-upload",
    "code-highlighting"
  ],
  "dependencies": {
    "ai": "^3.0.0",
    "openai": "^4.0.0",
    "react-markdown": "^9.0.0",
    "prismjs": "^1.29.0"
  }
}
```

### scripts/templates/dashboard/analytics/template.json

```json
{
  "name": "analytics-dashboard",
  "version": "1.0.0",
  "description": "Analytics dashboard with charts and real-time data",
  "type": "dashboard",
  "widgets": [
    "kpi-cards",
    "line-chart",
    "bar-chart",
    "pie-chart",
    "data-table"
  ],
  "features": [
    "real-time",
    "export",
    "date-range-picker",
    "responsive"
  ],
  "dependencies": {
    "recharts": "^2.10.0",
    "date-fns": "^3.0.0",
    "lucide-react": "^0.300.0"
  }
}
```

### scripts/templates/website/modern-portfolio/template.json

```json
{
  "name": "modern-portfolio",
  "version": "1.0.0",
  "description": "Modern portfolio website with glassmorphism design",
  "type": "website",
  "style": "glassmorphism",
  "sections": [
    "hero",
    "about",
    "projects",
    "skills",
    "contact"
  ],
  "features": [
    "animations",
    "dark-mode",
    "seo",
    "responsive"
  ],
  "dependencies": {
    "framer-motion": "^11.0.0",
    "lucide-react": "^0.300.0"
  }
}
```

### scripts/templates/workflow/automation/template.json

```json
{
  "name": "automation-workflow",
  "version": "1.0.0",
  "description": "Automation workflow with MCP integration",
  "type": "workflow",
  "steps": [
    "trigger",
    "process",
    "action",
    "notify"
  ],
  "features": [
    "mcp",
    "schedule",
    "webhook",
    "error-handling"
  ],
  "dependencies": {
    "@modelcontextprotocol/sdk": "^1.0.0",
    "node-cron": "^3.0.0"
  }
}
```

