---
name: manus
description: Agente de IA autónomo de Manus con capacidades de investigación, desarrollo, automatización y generación de medios.
homepage: https://manus.im
metadata: {"clawdbot":{"emoji":"🧠","requires":{"env":["MANUS_API_KEY"]},"primaryEnv":"MANUS_API_KEY"}}
---

# Manus AI Skill

Agente de IA autónomo con acceso a internet, capaz de ejecutar tareas complejas, investigar, desarrollar software, automatizar workflows y generar contenido multimedia.

## Configuración

### API Key

La API key se configura en la variable de entorno `MANUS_API_KEY`:

```bash
export MANUS_API_KEY="sk-..."
# O en ~/.clawdbot/clawdbot.json:
# "skills.manus.apiKey": "sk-..."
```

### Endpoints

| Endpoint | Descripción |
|----------|-------------|
| `https://api.manus.ai/v1/tasks` | Crear y gestionar tareas |
| `https://api.manus.ai/v1/projects` | Gestión de proyectos |
| `https://api.manus.ai/v1/files` | Subir archivos |
| `https://api.manus.ai/v1/webhooks` | Webhooks para notificaciones |

## Uso Básico

### Crear una tarea simple

```bash
cd /home/disier/clawd/skills/manus/scripts
python3 run_task.py "Investiga las últimas noticias de IA"
```

### Conectores integrados

```bash
# Gmail
python3 run_task.py "Revisa mis correos de hoy en Gmail y resumenlos"

# Notion
python3 run_task.py "Crea una página en Notion con el resumen de esta reunión"

# Google Calendar
python3 run_task.py "Agenda una reunión para mañana a las 3pm"

# Slack
python3 run_task.py "Envía un resumen al canal de #updates en Slack"
```

## Scripts Disponibles

| Script | Descripción |
|--------|-------------|
| `run_task.py` | Ejecuta una tarea básica |
| `create_project.py` | Crea un proyecto |
| `upload_file.py` | Sube archivos |
| `check_status.py` | Consulta estado de tarea |
| `get_result.py` | Obtiene resultado |
| `webhook_server.py` | Servidor de webhooks |

## Scripts Detallados

### run_task.py - Ejecutar tarea básica

```bash
python3 run_task.py "TU_PROMPT_AQUI" [--timeout SEGUNDOS]
```

**Ejemplo:**

```bash
# Investigación
python3 run_task.py "Investiga las regulaciones de IA en la UE 2026"

# Desarrollo
python3 run_task.py "Crea una web app de todo list con React"

# Escritura
python3 run_task.py "Escribe un artículo sobre automatización de workflows"

# Automatización
python3 run_task.py "Reserva un vuelo de NYC a LA para el 15 de marzo"
```

### create_project.py - Crear proyecto

```bash
python3 create_project.py "Nombre del proyecto" "Descripción"
```

### upload_file.py - Subir archivos

```bash
python3 upload_file.py /ruta/al/archivo.txt
```

**Útil para:**
- Contexto adicional
- Archivos de datos
- Documentos de referencia

### check_status.py - Ver estado

```bash
python3 check_status.py TASK_ID
```

**Estados posibles:**
- `pending` - En cola
- `running` - Ejecutando
- `completed` - Completado
- `failed` - Falló

### get_result.py - Obtener resultado

```bash
python3 get_result.py TASK_ID
```

Devuelve el resultado completo de la tarea.

## Conectores

Manus incluye conectores integrados:

### Gmail

```python
python3 run_task.py "Lee mis últimos 5 correos de Gmail y extrae los puntos importantes"
```

### Notion

```python
python3 run_task.py "Crea una base de datos en Notion para tracking de proyectos"
```

### Google Calendar

```python
python3 run_task.py "Lee mi agenda de hoy y muéstrame mis reuniones"
```

### Slack

```python
python3 run_task.py "Publica un mensaje en el canal #anuncios"
```

## Data Integrations

### Similarweb

```python
python3 run_task.py "Analiza el tráfico de disier.tech usando Similarweb"
```

## Webhooks

### Recibir notificaciones

```bash
python3 webhook_server.py 8080
```

El servidor escucha en el puerto especificado y muestra notificaciones de tareas completadas.

## OpenAI Compatibilidad

Manus es compatible con el SDK de OpenAI:

```python
from openai import OpenAI

client = OpenAI(
    api_key="sk-...",  # Tu API key de Manus
    base_url="https://api.manus.ai/v1"
)

response = client.chat.completions.create(
    model="manus-1.6-adaptive",
    messages=[{"role": "user", "content": "Hello!"}]
)
```

## Uso desde Clawdbot

### En un agente:

```markdown
Cuando necesites investigación profunda o desarrollo:
1. Usa el script run_task.py de la skill manus
2. Especifica el prompt claro
3. Espera el resultado
4. Integra la respuesta
```

### Ejemplo completo:

```bash
# Investigar y crear contenido
python3 run_task.py "Investiga 5 tendencias de tecnología para 2026 y escribe un artículo de 1000 palabras"

# Con archivo de contexto
python3 upload_file.py contexto.md
python3 run_task.py "Basándote en el archivo subido, crea una presentación"
```

## Mejores Prácticas

### Prompts efectivos

**✅ Buenos:**
- "Investiga las regulaciones de IA en la UE y resume los puntos clave"
- "Crea una web app de clima con React y OpenWeatherMap"
- "Analiza los últimos 10 tweets de una cuenta y genera un reporte"

**❌ Evitar:**
- "Haz algo útil" (muy vago)
- "Mejora esto" (sin contexto)

### Con archivos

Para contexto adicional, sube archivos primero:

```bash
python3 upload_file.py datos.csv
python3 run_task.py "Analiza este CSV y genera un reporte de ventas"
```

### Tareas largas

Para tareas que pueden tomar tiempo:

```bash
python3 run_task.py "Investiga a profundidad el mercado de IA" --timeout 300
```

## Costo

Las tareas consumen créditos. Ver uso con:

```bash
curl "https://api.manus.ai/v1/usage" \
  -H "API_KEY: sk-..."
```

## Notas

- Las tareas ejecutan en sandbox aislado
- Tiene acceso a internet completo
- Puede instalar software
- Mantiene sesiones de servicios autenticados
- Tiempo de ejecución variable según complejidad

## [Additional Markdown]

### README.md

# Manus AI Skill for Clawdbot

🧠 **Autonomous AI agent skill with web access, research, development, and automation capabilities**

[![Clawdbot Skill](https://img.shields.io/badge/Clawdbot-Skill-blue)](https://clawhub.com/skills/manus)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview

Manus AI is an autonomous AI agent capable of executing complex tasks, researching, developing software, automating workflows, and generating multimedia content.

This skill provides full integration with Manus API for Clawdbot/OpenClaw agents.

## Features

- 🧠 **Autonomous Tasks** - Complex task execution with progress tracking
- 🔍 **Research** - Web search, data analysis, and information synthesis
- 💻 **Development** - Build websites, apps, and software solutions
- 🎨 **Media Generation** - Images, videos, audio from text descriptions
- 🔄 **Workflow Automation** - Bookings, data collection, scheduled tasks
- 📊 **Data Integrations** - Similarweb, premium data sources
- 🔗 **Connectors** - Gmail, Notion, Google Calendar, Slack

## Installation

### Via Clawdbot (recommended)
```bash
clawdbot skills install manus
```

### Manual Installation
```bash
# Clone the repository
git clone https://github.com/disier/clawdbot-skill-manus.git
cd clawdbot-skill-manus

# Install dependencies
npm install
```

## Configuration

### API Key

Set your Manus API key:

```bash
export MANUS_API_KEY="sk-..."
```

Or in `~/.clawdbot/clawdbot.json`:
```json
{
  "skills": {
    "manus": {
      "apiKey": "sk-..."
    }
  }
}
```

Get your API key at: [manus.im/app](https://manus.im/app)

## Usage

### Basic Task

```bash
cd scripts
python3 run_task.py "Research the latest AI regulations in the EU"
```

### With Connectors

```bash
# Gmail
python3 run_task.py "Read my recent emails and summarize"

# Notion
python3 run_task.py "Create a project page in Notion"

# Google Calendar
python3 run_task.py "Schedule a meeting for tomorrow at 3pm"

# Slack
python3 run_task.py "Post an update to #announcements"
```

### File Upload

```bash
# Upload context file
python3 upload_file.py context.md

# Use with task
python3 run_task.py "Analyze this data and create a report"
```

### Check Status

```bash
python3 check_status.py TASK_ID
```

### Get Results

```bash
python3 get_result.py TASK_ID
```

### Webhook Server

```bash
# Start webhook server on port 8080
python3 webhook_server.py 8080

# Register webhook with Manus
python3 webhook_server.py 8080 --register --url https://your-domain.com/webhook/manus
```

## Scripts

| Script | Description |
|--------|-------------|
| `run_task.py` | Execute a task with progress tracking |
| `create_project.py` | Create a project |
| `upload_file.py` | Upload files for context |
| `check_status.py` | Check task status |
| `get_result.py` | Get task result |
| `webhook_server.py` | Real-time notifications server |

## Integration with Clawdbot

### In an Agent

```markdown
When deep research or development is needed:
1. Use the run_task.py script from manus skill
2. Provide clear prompt
3. Wait for completion
4. Integrate results
```

### Example

```bash
# Research and create content
python3 run_task.py "Research 5 tech trends for 2026 and write a 1000-word article"

# With context
python3 upload_file.py data.csv
python3 run_task.py "Analyze this CSV and generate a sales report"
```

## OpenAI Compatibility

Manus is compatible with the OpenAI SDK:

```python
from openai import OpenAI

client = OpenAI(
    api_key="sk-...",  # Your Manus API key
    base_url="https://api.manus.ai/v1"
)

response = client.chat.completions.create(
    model="manus-1.6-adaptive",
    messages=[{"role": "user", "content": "Hello!"}]
)
```

## API Reference

### Endpoints

| Endpoint | Description |
|----------|-------------|
| `POST /v1/tasks` | Create a new task |
| `GET /v1/tasks/{id}` | Get task status/result |
| `POST /v1/projects` | Create a project |
| `POST /v1/files` | Upload files |
| `POST /v1/webhooks` | Register webhooks |

### Models

- `manus-1.6-adaptive` (default)
- `manus-1.5-pro`

## Best Practices

### Effective Prompts

**✅ Good:**
- "Research AI regulations in the EU and summarize key points"
- "Create a weather web app with React and OpenWeatherMap"
- "Analyze the last 10 tweets from an account"

**❌ Avoid:**
- "Do something useful" (too vague)
- "Improve this" (no context)

### Large Tasks

For long-running tasks:
```bash
python3 run_task.py "Deep research on AI market" --timeout 300
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## License

MIT License - see [LICENSE](LICENSE) for details.

## Support

- [GitHub Issues](https://github.com/disier/clawdbot-skill-manus/issues)
- [ClawHub](https://clawhub.com/skills/manus)
- [Discord Community](https://discord.com/invite/clawd)

---

**Built with ❤️ by [DisierTECH](https://disier.tech)**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "disi3r",
  "slug": "openclaw-skill-manus",
  "displayName": "Manus AI Skill for OpenClaw",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769986180409,
    "commit": "https://github.com/clawdbot/skills/commit/7a4aca6c52e5cff33ccb6b90a7c4d6a69696d92c"
  },
  "history": []
}
```

### config.yaml

```yaml
config:
  apiUrl: "https://api.manus.ai/v1"
  defaultTimeout: 120
  connectors:
    - gmail
    - notion
    - google-calendar
    - slack
  dataIntegrations:
    - similarweb
  supportedModels:
    - manus-1.6-adaptive
    - manus-1.5-pro
```

### package.json

```json
{
  "name": "clawdbot-skill-manus",
  "version": "1.0.0",
  "description": "Manus AI autonomous agent skill for Clawdbot - Research, development, automation, and media generation",
  "main": "scripts/run_task.py",
  "scripts": {
    "test": "python3 scripts/run_task.py 'Test task' --timeout 30"
  },
  "keywords": [
    "clawdbot",
    "skill",
    "manus",
    "ai-agent",
    "autonomous",
    "research",
    "automation"
  ],
  "author": "DisierTECH",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/disier/clawdbot-skill-manus.git"
  },
  "bugs": {
    "url": "https://github.com/disier/clawdbot-skill-manus/issues"
  },
  "homepage": "https://github.com/disier/clawdbot-skill-manus#readme",
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/check_status.py

```python
#!/usr/bin/env python3
"""
Check Manus task status
Usage: python3 check_status.py TASK_ID
"""

import os
import sys
import json
import requests

API_BASE = "https://api.manus.ai/v1"

def get_api_key():
    api_key = os.environ.get("MANUS_API_KEY")
    config_path = os.path.expanduser("~/.clawdbot/clawdbot.json")
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                config = json.load(f)
            api_key = config.get("skills", {}).get("manus", {}).get("apiKey", api_key)
        except:
            pass
    return api_key

def get_task_status(api_key, task_id):
    url = f"{API_BASE}/tasks/{task_id}"
    headers = {
        "accept": "application/json",
        "API_KEY": api_key
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Error: {response.text}")
        sys.exit(1)
    
    return response.json()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 check_status.py TASK_ID")
        sys.exit(1)
    
    task_id = sys.argv[1]
    api_key = get_api_key()
    
    task = get_task_status(api_key, task_id)
    
    status = task.get("status", "unknown")
    status_icons = {
        "pending": "⏳ Pending",
        "running": "🔄 Running",
        "completed": "✅ Completed",
        "failed": "❌ Failed"
    }
    
    print("📋 Task Status")
    print("=" * 40)
    print(f"ID: {task_id}")
    print(f"Status: {status_icons.get(status, status)}")
    print(f"Model: {task.get('model', 'N/A')}")
    
    created_at = task.get("created_at", "")
    if created_at:
        print(f"Created: {created_at}")
    
    credit_usage = task.get("credit_usage", 0)
    if credit_usage:
        print(f"Credits: {credit_usage}")
    
    if status == "completed":
        print(f"\n🔗 URL: https://manus.im/app/{task_id}")

if __name__ == "__main__":
    main()
```

### scripts/create_project.py

```python
#!/usr/bin/env python3
"""
Create a Manus project
Usage: python3 create_project.py "Project Name" "Description"
"""

import os
import sys
import json
import requests

API_BASE = "https://api.manus.ai/v1"

def get_api_key():
    api_key = os.environ.get("MANUS_API_KEY")
    config_path = os.path.expanduser("~/.clawdbot/clawdbot.json")
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                config = json.load(f)
            api_key = config.get("skills", {}).get("manus", {}).get("apiKey", api_key)
        except:
            pass
    return api_key

def create_project(api_key, name, description=""):
    url = f"{API_BASE}/projects"
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "API_KEY": api_key
    }
    data = {
        "name": name,
        "description": description
    }
    
    response = requests.post(url, json=data, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Error: {response.text}")
        sys.exit(1)
    
    return response.json()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 create_project.py 'Project Name' [Description]")
        sys.exit(1)
    
    name = sys.argv[1]
    description = sys.argv[2] if len(sys.argv) > 2 else ""
    
    api_key = get_api_key()
    
    print("📁 Creating project...")
    project = create_project(api_key, name, description)
    
    print(f"✅ Project created!")
    print(f"   ID: {project.get('id')}")
    print(f"   Name: {project.get('name')}")

if __name__ == "__main__":
    main()
```

### scripts/get_result.py

```python
#!/usr/bin/env python3
"""
Get Manus task result
Usage: python3 get_result.py TASK_ID
"""

import os
import sys
import json
import requests

API_BASE = "https://api.manus.ai/v1"

def get_api_key():
    api_key = os.environ.get("MANUS_API_KEY")
    config_path = os.path.expanduser("~/.clawdbot/clawdbot.json")
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                config = json.load(f)
            api_key = config.get("skills", {}).get("manus", {}).get("apiKey", api_key)
        except:
            pass
    return api_key

def get_task_result(api_key, task_id):
    url = f"{API_BASE}/tasks/{task_id}"
    headers = {
        "accept": "application/json",
        "API_KEY": api_key
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Error: {response.text}")
        sys.exit(1)
    
    return response.json()

def extract_result(task):
    """Extract text result from task."""
    output = task.get("output", [])
    
    # Find assistant messages with results
    results = []
    for item in output:
        if item.get("role") == "assistant" and item.get("type") == "message":
            content = item.get("content", [])
            for c in content:
                if c.get("type") == "output_text":
                    results.append(c.get("text", ""))
    
    return "\n\n".join(results)

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 get_result.py TASK_ID")
        sys.exit(1)
    
    task_id = sys.argv[1]
    api_key = get_api_key()
    
    task = get_task_result(api_key, task_id)
    
    status = task.get("status", "unknown")
    if status != "completed":
        print(f"⚠️ Task not completed yet. Status: {status}")
        print(f"Check: https://manus.im/app/{task_id}")
        sys.exit(1)
    
    result = extract_result(task)
    
    print("📝 RESULT")
    print("=" * 60)
    print(result)
    print("=" * 60)
    
    credit_usage = task.get("credit_usage", 0)
    print(f"\n💰 Credit usage: {credit_usage}")
    print(f"🔗 Full result: https://manus.im/app/{task_id}")

if __name__ == "__main__":
    main()
```

### scripts/run_task.py

```python
#!/usr/bin/env python3
"""
Manus AI Task Runner
Usage: python3 run_task.py "Your task prompt" [--timeout SECONDS]
"""

import os
import sys
import json
import time
import argparse
import requests

API_BASE = "https://api.manus.ai/v1"
DEFAULT_TIMEOUT = 120  # seconds

def get_api_key():
    """Get API key from environment or config."""
    api_key = os.environ.get("MANUS_API_KEY")
    
    # Try to read from config file
    config_path = os.path.expanduser("~/.clawdbot/clawdbot.json")
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                config = json.load(f)
            api_key = config.get("skills", {}).get("manus", {}).get("apiKey", api_key)
        except:
            pass
    
    if not api_key:
        print("❌ Error: MANUS_API_KEY not found")
        print("Set it with: export MANUS_API_KEY='sk-...'")
        print("Or configure in ~/.clawdbot/clawdbot.json")
        sys.exit(1)
    
    return api_key

def create_task(api_key, prompt, title=None):
    """Create a new task."""
    url = f"{API_BASE}/tasks"
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "API_KEY": api_key
    }
    data = {
        "prompt": prompt
    }
    if title:
        data["title"] = title
    
    response = requests.post(url, json=data, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Error creating task: {response.text}")
        sys.exit(1)
    
    return response.json()

def get_task_status(api_key, task_id):
    """Get task status and details."""
    url = f"{API_BASE}/tasks/{task_id}"
    headers = {
        "accept": "application/json",
        "API_KEY": api_key
    }
    
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Error getting task: {response.text}")
        sys.exit(1)
    
    return response.json()

def wait_for_completion(api_key, task_id, timeout=DEFAULT_TIMEOUT):
    """Wait for task to complete."""
    start_time = time.time()
    
    print(f"⏳ Task started: {task_id}")
    print(f"   URL: https://manus.im/app/{task_id}")
    print()
    
    while time.time() - start_time < timeout:
        task = get_task_status(api_key, task_id)
        status = task.get("status", "unknown")
        
        # Show status
        status_icons = {
            "pending": "⏳ Pending",
            "running": "🔄 Running",
            "completed": "✅ Completed",
            "failed": "❌ Failed"
        }
        print(f"\r{status_icons.get(status, status)} ", end="", flush=True)
        
        if status == "completed":
            print("\n\n✅ Task completed!")
            return task
        
        elif status == "failed":
            print("\n\n❌ Task failed!")
            error = task.get("error", "Unknown error")
            print(f"   Error: {error}")
            return task
        
        time.sleep(2)
    
    print(f"\n\n⚠️ Timeout after {timeout}s - Task still running")
    print(f"   Check status: https://manus.im/app/{task_id}")
    return None

def extract_result(task):
    """Extract the result from a completed task."""
    output = task.get("output", [])
    
    # Find assistant messages with results
    for item in reversed(output):
        if item.get("role") == "assistant" and item.get("type") == "message":
            content = item.get("content", [])
            for c in content:
                if c.get("type") == "output_text":
                    return c.get("text", "")
    
    return "No result content found"

def main():
    parser = argparse.ArgumentParser(
        description="Run a task with Manus AI"
    )
    parser.add_argument(
        "prompt",
        help="The task prompt"
    )
    parser.add_argument(
        "--title",
        "-t",
        help="Task title (optional)"
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=DEFAULT_TIMEOUT,
        help=f"Timeout in seconds (default: {DEFAULT_TIMEOUT})"
    )
    parser.add_argument(
        "--no-wait",
        action="store_true",
        help="Don't wait for completion, just return task ID"
    )
    
    args = parser.parse_args()
    
    api_key = get_api_key()
    
    print("🧠 Manus AI Task Runner")
    print("=" * 40)
    print(f"Prompt: {args.prompt[:100]}...")
    print()
    
    # Create task
    task = create_task(api_key, args.prompt, args.title)
    task_id = task.get("task_id") or task.get("id")
    task_url = task.get("task_url", f"https://manus.im/app/{task_id}")
    
    print(f"📋 Task ID: {task_id}")
    print(f"🔗 URL: {task_url}")
    
    if args.no_wait:
        print("\n✅ Task created! Use check_status.py or get_result.py to track progress.")
        return
    
    # Wait for completion
    completed_task = wait_for_completion(api_key, task_id, args.timeout)
    
    if completed_task:
        # Extract and show result
        result = extract_result(completed_task)
        print("\n" + "=" * 40)
        print("📝 RESULT:")
        print("=" * 40)
        print(result)
        print()
        
        # Show credit usage
        credit_usage = completed_task.get("credit_usage", 0)
        print(f"💰 Credit usage: {credit_usage}")

if __name__ == "__main__":
    main()
```

### scripts/upload_file.py

```python
#!/usr/bin/env python3
"""
Upload a file to Manus
Usage: python3 upload_file.py /path/to/file.txt
"""

import os
import sys
import json
import requests

API_BASE = "https://api.manus.ai/v1"

def get_api_key():
    api_key = os.environ.get("MANUS_API_KEY")
    config_path = os.path.expanduser("~/.clawdbot/clawdbot.json")
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                config = json.load(f)
            api_key = config.get("skills", {}).get("manus", {}).get("apiKey", api_key)
        except:
            pass
    return api_key

def upload_file(api_key, file_path):
    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        sys.exit(1)
    
    url = f"{API_BASE}/files"
    headers = {
        "API_KEY": api_key
    }
    
    with open(file_path, "rb") as f:
        files = {"file": (os.path.basename(file_path), f)}
        response = requests.post(url, files=files, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Error uploading: {response.text}")
        sys.exit(1)
    
    return response.json()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 upload_file.py /path/to/file")
        sys.exit(1)
    
    file_path = sys.argv[1]
    api_key = get_api_key()
    
    print("📤 Uploading file...")
    result = upload_file(api_key, file_path)
    
    print(f"✅ File uploaded!")
    print(f"   ID: {result.get('id')}")
    print(f"   Filename: {result.get('filename')}")
    print(f"   Size: {result.get('size')} bytes")

if __name__ == "__main__":
    main()
```

### scripts/webhook_server.py

```python
#!/usr/bin/env python3
"""
Manus Webhook Server
Receive real-time notifications when tasks complete.

Usage: python3 webhook_server.py [PORT]
Default port: 8080
"""

import os
import sys
import json
import time
import argparse
from http.server import HTTPServer, BaseHTTPRequestHandler
import requests

API_BASE = "https://api.manus.ai/v1"

def get_api_key():
    api_key = os.environ.get("MANUS_API_KEY")
    config_path = os.path.expanduser("~/.clawdbot/clawdbot.json")
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                config = json.load(f)
            api_key = config.get("skills", {}).get("manus", {}).get("apiKey", api_key)
        except:
            pass
    return api_key

class WebhookHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        """Custom log format."""
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {args[0]}")
    
    def do_POST(self):
        """Handle webhook POST requests."""
        if self.path == "/webhook/manus":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length)
            
            try:
                data = json.loads(body.decode("utf-8"))
                self.handle_manus_webhook(data)
                
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(b'{"status": "ok"}')
                
            except Exception as e:
                print(f"❌ Error processing webhook: {e}")
                self.send_response(400)
                self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()
    
    def handle_manus_webhook(self, data):
        """Process Manus webhook data."""
        event_type = data.get("event", "unknown")
        
        print("\n" + "=" * 60)
        print(f"📢 Manus Webhook: {event_type}")
        print("=" * 60)
        
        if event_type == "task.completed":
            task = data.get("task", {})
            task_id = task.get("id", "N/A")
            title = task.get("metadata", {}).get("task_title", "N/A")
            
            print(f"✅ Task Completed!")
            print(f"   ID: {task_id}")
            print(f"   Title: {title}")
            print(f"   URL: https://manus.im/app/{task_id}")
            
            credit_usage = task.get("credit_usage", 0)
            if credit_usage:
                print(f"   Credits: {credit_usage}")
        
        elif event_type == "task.failed":
            task = data.get("task", {})
            task_id = task.get("id", "N/A")
            error = task.get("error", "Unknown error")
            
            print(f"❌ Task Failed!")
            print(f"   ID: {task_id}")
            print(f"   Error: {error}")
        
        elif event_type == "task.created":
            task = data.get("task", {})
            task_id = task.get("id", "N/A")
            title = task.get("metadata", {}).get("task_title", "N/A")
            
            print(f"📋 Task Created")
            print(f"   ID: {task_id}")
            print(f"   Title: {title}")
        
        print()

def register_webhook(api_key, webhook_url):
    """Register the webhook with Manus."""
    url = f"{API_BASE}/webhooks"
    headers = {
        "accept": "application/json",
        "content-type": "application/json",
        "API_KEY": api_key
    }
    data = {
        "url": webhook_url,
        "events": [
            "task.created",
            "task.completed",
            "task.failed"
        ]
    }
    
    response = requests.post(url, json=data, headers=headers)
    
    if response.status_code != 200:
        print(f"❌ Error registering webhook: {response.text}")
        return None
    
    result = response.json()
    print(f"✅ Webhook registered!")
    print(f"   ID: {result.get('id')}")
    return result.get("id")

def main():
    parser = argparse.ArgumentParser(
        description="Manus Webhook Server"
    )
    parser.add_argument(
        "port",
        type=int,
        nargs="?",
        default=8080,
        help="Port to listen on (default: 8080)"
    )
    parser.add_argument(
        "--register",
        action="store_true",
        help="Register webhook with Manus API"
    )
    parser.add_argument(
        "--url",
        help="Webhook URL for registration (required with --register)"
    )
    
    args = parser.parse_args()
    
    api_key = get_api_key()
    
    if args.register:
        if not args.url:
            print("❌ Error: --url required with --register")
            print("   Example: python3 webhook_server.py 8080 --register --url https://your-domain.com/webhook/manus")
            sys.exit(1)
        
        print("🔗 Registering webhook with Manus...")
        register_webhook(api_key, args.url)
        print()
    
    print("🧠 Manus Webhook Server")
    print("=" * 40)
    print(f"Listening on port: {args.port}")
    print(f"Webhook endpoint: /webhook/manus")
    print()
    print("Press Ctrl+C to stop")
    print("=" * 40)
    
    server = HTTPServer(("0.0.0.0", args.port), WebhookHandler)
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Server stopped")
        server.shutdown()

if __name__ == "__main__":
    main()
```

