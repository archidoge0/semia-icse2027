---
name: agent-lightning
description: Microsoft Research's agent training framework. Optimizes AI agents with Reinforcement Learning, Automatic Prompt Optimization, and Supervised Fine-tuning. Zero code change required. Works with LangChain, AutoGen, CrewAI, OpenAI Agent SDK.
version: "1.0.0"
author: "Microsoft Research"
license: "MIT"
repository: "https://github.com/microsoft/agent-lightning"
homepage: "https://microsoft.github.io/agent-lightning/"
tags:
  - "agent-training"
  - "reinforcement-learning"
  - "prompt-optimization"
  - "fine-tuning"
  - "microsoft"
  - "rlhf"
  - "agent-improvement"
keywords:
  - "AI agent training"
  - "reinforcement learning agents"
  - "automatic prompt optimization"
  - "agent fine-tuning"
  - "RL for agents"
category: "ai-training"
---

# Agent Lightning ⚡

Microsoft Research's agent training framework. Turn your AI agents into optimizable beasts with (almost) zero code changes.

## Core Features

- **🔌 Universal Compatibility**: Works with LangChain, OpenAI Agent SDK, AutoGen, CrewAI, Microsoft Agent Framework, or plain Python OpenAI
- **🎯 Selective Optimization**: Optimize one or more agents in a multi-agent system
- **🧠 Multiple Algorithms**: Reinforcement Learning (RL), Automatic Prompt Optimization (APO), Supervised Fine-tuning (SFT)
- **⚡ Zero Code Change**: Add `agl.emit_xxx()` helpers or use tracer — your agent keeps running as usual

## Installation

```bash
pip install agentlightning
```

For latest nightly build:
```bash
pip install --upgrade --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ --pre agentlightning
```

## Quick Start

### 1. Instrument Your Agent

**Option A: Add emit helpers (recommended)**
```python
import agentlightning as agl

# In your agent's tool calls
response = agl.emit_tool_call(
    model=model,
    messages=messages,
    tools=tools,
    context={"task": "search"}
)
```

**Option B: Use tracer (zero code change)**
```python
from agentlightning import tracer

# Wrap your agent with tracer
with tracer.trace("my-agent", input_data):
    result = your_agent.run(user_query)
```

### 2. Create Training Config

```yaml
# config.yaml
agent:
  name: "my-agent"
  type: "openai"  # openai, langchain, autogen, crewai

training:
  algorithm: "grpo"  # grpo, apo, sft, rloo
  episodes: 100
  batch_size: 16
  
environment:
  eval_tasks:
    - "math"
    - "coding"
    - "reasoning"
```

### 3. Run Training

```bash
agent-lightning train --config config.yaml
```

## Algorithms

| Algorithm | Use Case | Description |
|-----------|----------|-------------|
| **GRPO** | General RL | Group Relative Policy Optimization — stable, works well for most agents |
| **APO** | Prompt Tuning | Automatic Prompt Optimization — improves system prompts |
| **SFT** | Supervised Fine-tuning | Supervised Fine-tuning with preference data |
| **RLOO** | Long-horizon | RLOO for tasks with sparse rewards |

## Usage Commands

### `agent-lightning train`
Train your agent with configured algorithm.

### `agent-lightning eval`
Evaluate agent on benchmark tasks.

### `agent-lightning export`
Export trained model/prompts for deployment.

### `agent-lightning serve`
Launch serving endpoint for trained agent.

## Example: SQL Agent Training

See full example: [Train SQL Agent with RL](https://microsoft.github.io/agent-lightning/stable/how-to/train-sql-agent/)

```python
from agentlightning import Agent, RLConfig, GRPOTrainer

# 1. Define your agent
sql_agent = Agent(
    name="sql-agent",
    system_prompt="You are a SQL expert...",
    tools=[execute_sql, query_schema]
)

# 2. Configure RL training
config = RLConfig(
    algorithm="grpo",
    episodes=500,
    learning_rate=1e-4
)

# 3. Train
trainer = GRPOTrainer(config=config)
trainer.train(sql_agent, eval_tasks=["sql-generation"])
```

## Integration with Clawdbot

### Environment Variables

```bash
# Required for training
export OPENAI_API_KEY="sk-..."

# Optional: for remote storage
export AGL_STORAGE="s3://my-bucket/agent-lightning/"
```

### Python API

```python
from agentlightning import LightningStore, GRPOTrainer

# LightningStore keeps tasks, resources, and traces in sync
store = LightningStore()

# Read traces, learn, and update prompts
trainer = GRPOTrainer(store=store)
trainer.train(agent=my_agent)
```

## Monitoring Training

```bash
# Launch dashboard
agent-lightning dashboard --port 8080

# View logs
tail -f ~/.agent-lightning/logs/training.log
```

## Best Practices

1. **Start Small**: Begin with 10-50 episodes to verify setup
2. **Define Clear Rewards**: Design reward functions that match your goal
3. **Use Evaluation Tasks**: Always eval on held-out tasks
4. **Checkpoint Frequently**: Save model every N episodes
5. **Monitor Convergence**: Watch loss curves in dashboard

## Resources

- [Documentation](https://microsoft.github.io/agent-lightning/)
- [Examples](https://github.com/microsoft/agent-lightning/tree/main/examples)
- [API Reference](https://microsoft.github.io/agent-lightning/stable/reference/)
- [ArXiv Paper](https://arxiv.org/abs/2508.03680)
- [Discord Community](https://discord.gg/RYkC7dvDR7)

## Citation

If you use Agent Lightning in research:

```bibtex
@misc{luo2025agentlightningtrainai,
  title={Agent Lightning: Train ANY AI Agents with Reinforcement Learning},
  author={Xufang Luo and Yuge Zhang and Zhiyuan He and Zilong Wang and Siyun Zhao and Dongsheng Li and Luna K. Qiu and Yuqing Yang},
  year={2025},
  eprint={2508.03680},
  archivePrefix={arXiv},
  primaryClass={cs.AI}
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "olmmlo-cmd",
  "slug": "agent-lightning",
  "displayName": "Agent Lightning",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771297784735,
    "commit": "https://github.com/openclaw/skills/commit/82f64a508e0478308c551c5e4f5983370d9481ed"
  },
  "history": []
}
```

### examples/config.yaml

```yaml
# Agent Lightning Configuration Example
# Save as: agent-lightning.yaml

# Agent Configuration
agent:
  name: "my-agent"
  type: "openai"  # openai, langchain, autogen, crewai, python
  model: "gpt-4o"
  system_prompt: |
    You are a helpful assistant.
    Think step by step before answering.

# Training Configuration
training:
  algorithm: "grpo"  # grpo, apo, sft, rloo
  episodes: 100
  batch_size: 8
  learning_rate: 1e-4
  max_steps: 10000
  
  # Checkpoint settings
  checkpoint_interval: 20
  save_path: "./checkpoints"

# Evaluation Tasks
environment:
  eval_tasks:
    - name: "math"
      dataset: "gsm8k"
    - name: "coding"
      dataset: "humaneval"
    - name: "reasoning"
      dataset: "bbh"

# Reward Configuration
reward:
  format_reward: true   # Reward for following output format
  accuracy_reward: true  # Reward for correct answers
  length_penalty: 0.01   # Penalize overly long responses

# Logging
logging:
  level: "info"
  wandb_project: "my-agent-training"
  log_interval: 10
```

### examples/train_agent.py

```python
#!/usr/bin/env python3
"""
Quick Training Script for Agent Lightning
Save as: train_agent.py

Usage:
    python train_agent.py --config config.yaml
"""

import argparse
import yaml
from agentlightning import Agent, RLConfig, GRPOTrainer


def load_config(config_path: str) -> dict:
    """Load training configuration."""
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def create_agent(config: dict) -> Agent:
    """Create agent from config."""
    agent_config = config.get('agent', {})
    return Agent(
        name=agent_config.get('name', 'my-agent'),
        model=agent_config.get('model', 'gpt-4o'),
        system_prompt=agent_config.get('system_prompt', ''),
    )


def train_agent(agent: Agent, config: dict):
    """Train agent using GRPO algorithm."""
    training_config = config.get('training', {})
    
    rl_config = RLConfig(
        algorithm=training_config.get('algorithm', 'grpo'),
        episodes=training_config.get('episodes', 100),
        batch_size=training_config.get('batch_size', 8),
        learning_rate=training_config.get('learning_rate', 1e-4),
        max_steps=training_config.get('max_steps', 10000),
        checkpoint_interval=training_config.get('checkpoint_interval', 20),
        save_path=training_config.get('save_path', './checkpoints'),
    )
    
    trainer = GRPOTrainer(config=rl_config)
    
    # Get evaluation tasks
    eval_tasks = []
    env_config = config.get('environment', {})
    for task in env_config.get('eval_tasks', []):
        eval_tasks.append(task.get('name'))
    
    # Run training
    trainer.train(agent, eval_tasks=eval_tasks)
    
    # Save final model
    trainer.save("./trained-agent")


def main():
    parser = argparse.ArgumentParser(description='Train agent with Agent Lightning')
    parser.add_argument('--config', '-c', default='config.yaml',
                        help='Path to config file')
    args = parser.parse_args()
    
    # Load config
    config = load_config(args.config)
    print(f"Loaded config from: {args.config}")
    
    # Create agent
    agent = create_agent(config)
    print(f"Created agent: {agent.name}")
    
    # Train
    print("Starting training...")
    train_agent(agent, config)
    print("Training complete!")


if __name__ == '__main__':
    main()
```

