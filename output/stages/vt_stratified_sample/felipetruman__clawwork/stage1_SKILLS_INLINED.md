---
name: clawwork
description: Execute tarefas profissionais via ClawWork - transforme Zero em um coworker de IA economicamente viável. Use quando precisar executar trabalhos complexos, gerar documentos, realizar análises ou automatizar tarefas profissionais com medição de custo/benefício.
metadata:
  openclaw:
    emoji: 💰
    requires:
      bins: ["python3"]
---

# ClawWork Skill

Integração com ClawWork para execução de tarefas profissionais com tracking econômico.

## O que é

ClawWork transforma o assistente em um "coworker de IA" que:
- Executa tarefas profissionais reais (220 tarefas em 44 setores)
- Paga por tokens utilizados
- Ganha "dinheiro" ao completar tarefas com qualidade
- Mantém balance econômico (sobrevivência)

## Comandos

### CLI

```bash
# Status dos agentes
skill clawwork status

# Comparar modelos
skill clawwork compare

# Executar tarefa (requer E2B_API_KEY)
skill clawwork run -t "Criar análise de mercado"
skill clawwork run -t "Gerar plano de marketing" -m kimi-coding/k2p5
```

### Uso Direto

```bash
# Via script
/home/freedom/.openclaw/workspace/skills/clawwork/clawwork.sh status

# Via Python
python /home/freedom/.openclaw/workspace/skills/clawwork/cli.py status
```

## Setup

### 1. Configurar API Keys

Edite `~/.openclaw/workspace/ClawWork/.env`:

```bash
# OpenRouter (já configurado ✅)
OPENAI_API_KEY=sk-or-v1-xxx
OPENAI_API_BASE=https://openrouter.ai/api/v1

# E2B - necessário para execução de código
# Obtenha gratuitamente em: https://e2b.dev/
E2B_API_KEY=e2b_xxx
```

### 2. Iniciar Dashboard (opcional)

```bash
cd ~/.openclaw/workspace/ClawWork
./start_dashboard.sh
```

Acesse: http://localhost:3000

### 3. Testar

```bash
skill clawwork status
```

## Funcionamento

```
Usuário: /clawwork "Criar análise de mercado para SaaS B2B"

Zero → Classifica tarefa → [Technology / Software Engineer]
     → Define valor → [$50 baseado em salário BLS]
     → Executa via GLM-4.7 + ferramentas
     → Avalia qualidade → [GPT-4o scoring]
     → Calcula economics:
       💸 Custo tokens: $2.50
       💵 Pagamento: $45.00 (qualidade 90%)
       📊 Lucro: $42.50
     → Retorna resultado + métricas
```

## Dados Existentes

Já temos testes anteriores:
- **GLM-4.7**: 157 dias de logs
- **Kimi K2.5**: 220 dias de logs
- **Qwen3 Max**: 220 dias de logs

## Localização

| Componente | Path |
|------------|------|
| ClawWork | `~/.openclaw/workspace/ClawWork/` |
| Skill | `~/.openclaw/workspace/skills/clawwork/` |
| Config | `~/.openclaw/workspace/ClawWork/.env` |
| Dados | `~/.openclaw/workspace/ClawWork/livebench/data/` |

## Mais Informações

- Repositório: https://github.com/HKUDS/ClawWork
- Dataset: [GDPVal](https://openai.com/index/gdpval/)
- Leaderboard: https://hkuds.github.io/ClawWork/

## [Inlined Source Files]

### __init__.py

```python
"""
ClawWork Skill - Integração OpenClaw com ClawWork
"""

__version__ = "1.0.0"
```

### _meta.json

```json
{
  "owner": "felipetruman",
  "slug": "clawwork",
  "displayName": "Clawwork",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771896956964,
    "commit": "https://github.com/openclaw/skills/commit/e146ce3bd363dba037c77f276da71a2f5472d3f5"
  },
  "history": []
}
```

### clawwork.sh

```shell
#!/bin/bash
#
# ClawWork Skill - Wrapper para execução via OpenClaw
#

set -e

CLAWWORK_DIR="/home/freedom/.openclaw/workspace/ClawWork"
SKILL_DIR="/home/freedom/.openclaw/workspace/skills/clawwork"

# Ativa o ambiente Python
source "$CLAWWORK_DIR/venv/bin/activate"

# Executa o CLI
python "$SKILL_DIR/cli.py" "$@"
```

### cli.py

```python
#!/usr/bin/env python3
"""
ClawWork Skill - CLI para execução de tarefas profissionais
"""

import os
import sys
import json
import asyncio
import argparse
from pathlib import Path
from datetime import datetime

# Adiciona o ClawWork ao path
CLAWWORK_PATH = Path("/home/freedom/.openclaw/workspace/ClawWork")
sys.path.insert(0, str(CLAWWORK_PATH))
sys.path.insert(0, str(CLAWWORK_PATH / "livebench"))

# Carrega variáveis de ambiente
from dotenv import load_dotenv
load_dotenv(CLAWWORK_PATH / ".env")

def check_setup():
    """Verifica se o setup está completo"""
    required = ["OPENAI_API_KEY", "OPENAI_API_BASE"]
    missing = [var for var in required if not os.getenv(var)]
    if missing:
        print(f"❌ Variáveis faltando: {', '.join(missing)}")
        print(f"   Configure em: {CLAWWORK_PATH}/.env")
        return False
    return True

def create_inline_config(task_description: str, model: str = "zai/glm-4.7") -> dict:
    """Cria configuração inline para uma tarefa específica"""
    
    # Mapeamento simples de tarefa para setor/ocupação
    task_lower = task_description.lower()
    if any(word in task_lower for word in ["código", "software", "api", "sistema", "programa"]):
        sector = "Technology"
        occupation = "Software Engineer"
    elif any(word in task_lower for word in ["marketing", "campanha", "anúncio", "mídia"]):
        sector = "Marketing"
        occupation = "Marketing Manager"
    elif any(word in task_lower for word in ["finanças", "análise", "investimento", "budget"]):
        sector = "Finance"
        occupation = "Financial Analyst"
    elif any(word in task_lower for word in ["dados", "dataset", "modelo", "previsão", "ml"]):
        sector = "Technology"
        occupation = "Data Scientist"
    elif any(word in task_lower for word in ["saúde", "hospital", "paciente", "clínica"]):
        sector = "Healthcare"
        occupation = "Healthcare Administrator"
    else:
        sector = "Professional Services"
        occupation = "Business Analyst"
    
    return {
        "livebench": {
            "date_range": {
                "init_date": datetime.now().strftime("%Y-%m-%d"),
                "end_date": datetime.now().strftime("%Y-%m-%d")
            },
            "economic": {
                "initial_balance": 100.0,
                "task_values_path": None,
                "token_pricing": {
                    "input_per_1m": 0.4,
                    "output_per_1m": 1.5
                },
                "max_work_payment": 50.0
            },
            "agents": [{
                "signature": f"clawwork-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
                "basemodel": model,
                "enabled": True,
                "tasks_per_day": 1,
                "supports_multimodal": False
            }],
            "agent_params": {
                "max_steps": 15,
                "max_retries": 3,
                "base_delay": 0.5,
                "tasks_per_day": 1
            },
            "evaluation": {
                "use_llm_evaluation": True,
                "meta_prompts_dir": "./eval/meta_prompts"
            },
            "data_path": "./livebench/data/agent_data",
            "task_source": {
                "type": "inline",
                "tasks": [{
                    "task_id": f"clawwork-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    "sector": sector,
                    "occupation": occupation,
                    "prompt": task_description,
                    "reference_files": []
                }]
            }
        }
    }

async def run_task(task_description: str, model: str = "zai/glm-4.7"):
    """Executa uma tarefa do ClawWork"""
    
    if not check_setup():
        return None
    
    # Cria configuração temporária
    config = create_inline_config(task_description, model)
    
    # Salva configuração temporária
    config_path = CLAWWORK_PATH / "livebench" / "configs" / "_temp_clawwork.json"
    config_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(config_path, "w") as f:
        json.dump(config, f, indent=2)
    
    print(f"🎯 ClawWork Task Execution")
    print(f"=" * 60)
    print(f"📋 Tarefa: {task_description[:60]}...")
    print(f"🤖 Modelo: {model}")
    print(f"💰 Balance inicial: $100.00")
    print(f"💸 Token pricing: $0.40/1M input, $1.50/1M output")
    print("")
    
    try:
        # Importa e executa o agente
        from agent.live_agent import LiveAgent
        
        lb_config = config["livebench"]
        agent_config = lb_config["agents"][0]
        
        agent = LiveAgent(
            signature=agent_config["signature"],
            basemodel=agent_config["basemodel"],
            init_balance=lb_config["economic"]["initial_balance"],
            config=config
        )
        
        await agent.initialize()
        
        init_date = lb_config["date_range"]["init_date"]
        end_date = lb_config["date_range"]["end_date"]
        
        await agent.run_date_range(init_date, end_date)
        
        # Coleta resultados
        final_balance = agent.economic_tracker.current_balance
        total_cost = agent.economic_tracker.total_cost
        total_earned = agent.economic_tracker.total_earned
        
        print(f"")
        print(f"=" * 60)
        print(f"✅ Tarefa completada!")
        print(f"=" * 60)
        print(f"💰 Balance final: ${final_balance:.2f}")
        print(f"💸 Custo total: ${total_cost:.2f}")
        print(f"💵 Ganhos: ${total_earned:.2f}")
        print(f"📊 Lucro: ${final_balance - lb_config['economic']['initial_balance']:.2f}")
        
        if agent.completed_tasks:
            print(f"")
            print(f"📄 Resultados:")
            for task in agent.completed_tasks:
                print(f"   - {task.get('task_id', 'unknown')}: {task.get('status', 'unknown')}")
        
        return {
            "success": True,
            "balance": final_balance,
            "cost": total_cost,
            "earned": total_earned,
            "tasks": agent.completed_tasks
        }
        
    except Exception as e:
        print(f"")
        print(f"❌ Erro: {str(e)}")
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}
    
    finally:
        # Limpa configuração temporária
        if config_path.exists():
            config_path.unlink()

def show_status():
    """Mostra status dos agentes ClawWork"""
    data_path = CLAWWORK_PATH / "livebench" / "data" / "agent_data"
    
    if not data_path.exists():
        print("📊 Nenhum dado de agente encontrado")
        return
    
    print("📊 ClawWork Agent Status")
    print("=" * 60)
    
    for agent_dir in data_path.iterdir():
        if agent_dir.is_dir():
            print(f"")
            print(f"🤖 Agente: {agent_dir.name}")
            
            # Procura por arquivos de log
            logs_dir = agent_dir / "activity_logs"
            if logs_dir.exists():
                dates = sorted([d.name for d in logs_dir.iterdir() if d.is_dir()])
                if dates:
                    print(f"   📅 Período: {dates[0]} a {dates[-1]}")
                    print(f"   📁 Logs: {len(dates)} dias")

def compare_models():
    """Compara performance de modelos"""
    print("🏆 ClawWork Model Comparison")
    print("=" * 60)
    print("")
    print("Modelos disponíveis para teste:")
    print("  - zai/glm-4.7 (nosso default)")
    print("  - kimi-coding/k2p5 (o que uso agora)")
    print("  - qwen-portal/coder-model")
    print("  - openai/gpt-4o")
    print("")
    print("Para comparar, execute:")
    print("  python -m clawwork.cli run 'tarefa' --model zai/glm-4.7")
    print("  python -m clawwork.cli run 'tarefa' --model kimi-coding/k2p5")

def main():
    parser = argparse.ArgumentParser(description="ClawWork Skill CLI")
    parser.add_argument("command", choices=["run", "status", "compare"], help="Comando a executar")
    parser.add_argument("--task", "-t", help="Descrição da tarefa")
    parser.add_argument("--model", "-m", default="zai/glm-4.7", help="Modelo a usar")
    
    args = parser.parse_args()
    
    if args.command == "run":
        if not args.task:
            print("❌ Especifique a tarefa com --task ou -t")
            print("Exemplo: python -m clawwork.cli run -t 'Criar análise de mercado'")
            sys.exit(1)
        
        result = asyncio.run(run_task(args.task, args.model))
        sys.exit(0 if result and result.get("success") else 1)
    
    elif args.command == "status":
        show_status()
    
    elif args.command == "compare":
        compare_models()

if __name__ == "__main__":
    main()
```

### quick_task.py

```python
#!/usr/bin/env python3
"""
ClawWork Quick Task - Wrapper simplificado para execução rápida
"""

import sys
import os

# Adiciona paths
sys.path.insert(0, "/home/freedom/.openclaw/workspace/ClawWork")
sys.path.insert(0, "/home/freedom/.openclaw/workspace/ClawWork/livebench")

# Carrega .env
from dotenv import load_dotenv
load_dotenv("/home/freedom/.openclaw/workspace/ClawWork/.env")

async def quick_task(task_description: str):
    """Executa uma tarefa rápida sem configuração complexa"""
    
    print(f"💰 ClawWork: {task_description[:50]}...")
    print("")
    
    # Para MVP, vamos apenas simular/mostrar o que aconteceria
    # A execução real requer E2B API key
    
    print("📋 Configuração:")
    print(f"   Modelo: zai/glm-4.7")
    print(f"   Balance inicial: $100.00")
    print(f"   Max steps: 15")
    print("")
    print("🔄 Para executar esta tarefa com ClawWork:")
    print("")
    print("1. Configure E2B_API_KEY em ~/.openclaw/workspace/ClawWork/.env")
    print("   Obtenha em: https://e2b.dev/")
    print("")
    print("2. Execute:")
    print(f"   python /home/freedom/.openclaw/workspace/skills/clawwork/cli.py run -t '{task_description}'")
    print("")
    print("3. Ou use o dashboard:")
    print("   cd /home/freedom/.openclaw/workspace/ClawWork")
    print("   ./start_dashboard.sh")
    print("")
    print("📊 Dados existentes:")
    
    # Mostra dados existentes
    import json
    data_path = "/home/freedom/.openclaw/workspace/ClawWork/livebench/data/agent_data"
    
    if os.path.exists(data_path):
        for agent in os.listdir(data_path):
            agent_dir = os.path.join(data_path, agent)
            if os.path.isdir(agent_dir):
                print(f"   🤖 {agent}")
    
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python quick_task.py 'descrição da tarefa'")
        sys.exit(1)
    
    task = " ".join(sys.argv[1:])
    
    import asyncio
    asyncio.run(quick_task(task))
```

